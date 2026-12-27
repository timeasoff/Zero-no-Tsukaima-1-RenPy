# Run only through tools/qa_persistence.py, with a disposable gamedir and savedir.
init python:
    def qa_profile_snapshot(tag, write=False):
        state = (renpy.call_stack_depth(), zero_route, zero_tundele_count, zero_kiss,
                 sorted(ch5_4_seen), sorted(ch5_6_seen), sorted(known_characters),
                 list(zero_tun_event), list(zero_dele_event), zero_extra_rng.getstate(),
                 louise_sympathy, zero_tundele, choise_result)
        path = os.path.join(os.environ["ZNT_PROFILE"], tag + ".txt")
        with open(path, "w" if write else "r", encoding="utf8") as f:
            if write:
                f.write(repr(state))
            else:
                return repr(state) == f.read()

    def qa_mixer_settings():
        return all(abs(_preferences.get_volume(k) - v) < .001
                   for k, v in (("music", .37), ("sfx", .42), ("voice", .64)))

testsuite qa_persistence:
    testcase roundtrip:
        if eval (os.getenv("ZNT_PERSIST_TEST") == "write"):
            run Language(None)
            skip until screen "main_menu" timeout 30.0
            assert eval (not persistent.ps2_art and not renpy.seen_label("ch1"))
            click "Options"
            skip until screen "preferences" timeout 10.0
            click "PS2 original"
            assert eval (persistent.ps2_art)
            run Preference("text speed", 51)
            run Preference("music volume", 0.37)
            run Preference("sound volume", 0.42)
            run Preference("voice volume", 0.64)
            run Preference("auto-forward time", 13)
            run Preference("transitions", "none")
            run Preference("display", "window")
            keysym "K_ESCAPE"
            skip until screen "main_menu" timeout 15.0
            click "New Game"
            skip fast until screen "choice" timeout 45.0
            assert eval (choise_result is None and zero_tundele == 127)
            assert eval (louise_sympathy == 0 and not known_characters)
            $ qa_profile_snapshot("quick", True)
            run QuickSave()
            pause 0.5
            assert eval (renpy.can_load("quick-1"))
            click "I think it's good!"
            advance until "But why do girls take so long just picking out clothes? I just don't get it at all…" timeout 20.0
            assert eval (choise_result == "good" and zero_tundele == 157)
            assert eval (louise_sympathy == 10)
            $ qa_before_pick = zero_extra_rng.getstate()
            $ qa_pick_index = tndl_pick(zero_dele_event)
            assert eval (qa_pick_index in range(6) and qa_before_pick != zero_extra_rng.getstate())
            run Rollback(checkpoints=3)
            pause 0.5
            assert screen "choice"
            assert eval (choise_result is None and zero_tundele == 127)
            assert eval (qa_profile_snapshot("quick"))
            click "It's terrible!"
            advance until "Ugh, what is it, what is it?! You've done nothing but complain this whole time! Hello? You're my familiar, aren't you? So stop whining and get to work!" timeout 20.0
            assert eval (choise_result == "bad" and zero_tundele == 97)
            assert eval (louise_sympathy == -10)
            $ qa_profile_snapshot("auto", True)
            run Function(renpy.force_autosave, block=True)
            assert eval (renpy.can_load("auto-1"))
            run QuickLoad(confirm=False)
            pause 0.5
            assert screen "choice"
            assert eval (choise_result is None and zero_tundele == 127)
            assert eval (qa_profile_snapshot("quick"))
            run Preference("after choices", "skip")
            run Preference("skip", "all")
            run Preference("all mute", "enable")
            run Language("russian")
            pause 0.5
            $ renpy.save_persistent()
        if eval (os.getenv("ZNT_PERSIST_TEST") == "read"):
            skip until screen "main_menu" timeout 30.0
            assert eval (persistent.ps2_art and renpy.seen_label("ch1"))
            assert eval (_preferences.language == "russian" and _preferences.text_cps == 51)
            assert eval (_preferences.skip_after_choices and abs(_preferences.get_volume("music") - 0.37) < 0.001)
            assert eval (renpy.can_load("quick-1") and renpy.can_load("auto-1"))
            assert eval (_preferences.skip_unseen and _preferences.afm_time == 13 and _preferences.transitions == 0)
            assert eval (not _preferences.fullscreen and all(_preferences.get_mute(k) for k in ("music","sfx","voice")))
            run Preference("all mute", "disable")
            assert eval (qa_mixer_settings())
            run Function(renpy.load, "auto-1")
            pause 0.5
            assert eval (choise_result == "bad" and zero_tundele == 97)
            assert eval (qa_profile_snapshot("auto"))
            assert eval (persistent.ps2_art and _preferences.language == "russian")
            run QuickLoad(confirm=False)
            pause 0.5
            assert screen "choice"
            assert eval (choise_result is None and zero_tundele == 127)
            assert eval (qa_profile_snapshot("quick"))
            run SetField(persistent, "ps2_art", False)
            run Language("japanese")
            pause 0.5
            $ renpy.save_persistent()
        if eval (os.getenv("ZNT_PERSIST_TEST") in ("ja", "en")):
            skip until screen "main_menu" timeout 30.0
            assert eval (_preferences.language == ("japanese" if os.environ["ZNT_PERSIST_TEST"] == "ja" else None))
            assert eval (not persistent.ps2_art and renpy.seen_label("ch1"))
            assert eval (qa_mixer_settings() and _preferences.text_cps == 51)
            assert eval (_preferences.skip_unseen and _preferences.skip_after_choices)
            assert eval (_preferences.afm_time == 13 and _preferences.transitions == 0)
            assert eval (not any(_preferences.get_mute(k) for k in ("music","sfx","voice")))
            if eval (os.environ["ZNT_PERSIST_TEST"] == "ja"):
                run Function(renpy.load, "qa-louise-map")
                pause 0.5
                assert screen "sprite_choice_screen"
                assert eval (_preferences.language == "japanese" and not persistent.ps2_art)
                assert eval (qa_mixer_settings() and _preferences.text_cps == 51 and _preferences.afm_time == 13)
                assert eval (_preferences.skip_unseen and _preferences.skip_after_choices and _preferences.transitions == 0)
                assert eval (ch5_4_seen == {"a"} and len(known_characters) == 6)
            run Language(None)
            pause 0.5
            $ renpy.save_persistent()
            if eval (os.environ["ZNT_PERSIST_TEST"] == "en"):
                assert eval (not _preferences.fullscreen)
                click "New Game"
                skip fast until screen "choice" timeout 45.0
                assert eval (not known_characters and not ch5_4_seen and not ch5_6_seen)
                assert eval (not any(zero_tun_event + zero_dele_event) and zero_tundele_count == 0)
                assert eval (louise_sympathy == 0 and zero_tundele == 127 and choise_result is None)
                run Function(renpy.load, "qa-louise-map")
                pause 0.5
                assert screen "sprite_choice_screen"
                assert eval (ch5_4_seen == {"a"} and tabitha_sympathy == 60 and renpy.call_stack_depth() == 0)
                $ qa_profile_snapshot("map", True)
                assert eval (choices[0]["target"] == "ch5_4_visit_b")
                click "Theatre"
                advance until eval (tabitha_sympathy == 90 and renpy.get_screen("say") is not None) timeout 15.0
                assert eval (ch5_4_seen == {"a","b"} and tabitha_sympathy == 90 and renpy.call_stack_depth() == 1)
                run Rollback(checkpoints=3)
                pause 0.5
                assert screen "sprite_choice_screen"
                assert eval (qa_profile_snapshot("map") and tabitha_sympathy == 60)
