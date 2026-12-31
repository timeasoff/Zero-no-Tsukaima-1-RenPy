init 999 python:
    import os
    qa_goal = os.getenv("ZNT_ROUTE")
    if qa_goal and os.getenv("ZNT_TRACE"):
        qa_explore = os.getenv("ZNT_EXPLORE") == "1"
        qa_visited = set()
        qa_log = open(os.environ["ZNT_TRACE"], "w", encoding="utf8", buffering=1)
        qa_names = "louise kirche tabitha siesta henrietta haruna".split()
        def qa_position():
            path, line = renpy.get_filename_line()
            if "/game/chapters/" in path:
                path = "game/chapters/" + path.rsplit("/game/chapters/", 1)[1]
            return (path.removesuffix("c") if path.endswith(".rpyc") else path, line)
        def qa_values():
            return [get_sympathy(c) for c in qa_names]
        def qa_seen(name, abnormal):
            if name == "ch5_7":
                # Extra events can change the count after the route has been locked.
                store.qa_route_at_choice = 1 if zero_tundele_count >= 4 else max(
                    [6,4,5,3,2,1], key=lambda n: qa_values()[n-1])
            if name == "start" and os.getenv("ZNT_QA_SEED"):
                renpy.random.seed(int(os.environ["ZNT_QA_SEED"]))
                zero_extra_rng.seed(int(os.environ["ZNT_QA_SEED"]))
            if name == "game_end":
                print("END", zero_route, qa_goal, file=qa_log)
                assert zero_route == qa_names.index(qa_goal)+1 or qa_explore
                assert renpy.call_stack_depth() == 0
            if not name.startswith("_"):
                print("LABEL", name, qa_values(), zero_tundele_count, renpy.call_stack_depth(), file=qa_log)
        config.label_callbacks.append(qa_seen)
        # A repeat clear returns immediately and resets the story variables.
        qa_original_complete = _complete_route
        def qa_complete(route):
            first = qa_original_complete(route)
            assert route in persistent.completed_routes
            if os.getenv("ZNT_CLEAR_BEFORE") is not None:
                assert persistent.completed_routes == set(map(int, os.environ["ZNT_CLEAR_BEFORE"])) | {route}
            assert route == getattr(store, "qa_route_at_choice", 1 if zero_tundele_count >= 4 else max([6,4,5,3,2,1], key=lambda n: qa_values()[n-1]))
            assert os.getenv("ZNT_SAVE_TEST") != "roundtrip" or qa_roundtrip.state["count"] == 2
            assert os.getenv("ZNT_SAVE_TEST") != "restart" or qa_roundtrip.state["count"] == 1
            qa_complete.reached = True
            return first
        qa_complete.reached = False
        _complete_route = qa_complete
        qa_original_update = update_sympathy
        def qa_update(value, char_key="louise", **kwargs):
            old = get_sympathy(char_key)
            result = qa_original_update(value, char_key, **kwargs)
            new = get_sympathy(char_key)
            print("LIKE", char_key, old, value, new, renpy.get_filename_line(), file=qa_log)
            assert new == old + value
            return result
        update_sympathy = qa_update
        qa_original_sprites = show_sprites
        def qa_check_sprites(chars=None, *args, **kwargs):
            result = qa_original_sprites(chars, *args, **kwargs)
            for name in ("g 2 angry", "g 2 sad", "h 1 angry", "h 1 sad", "si 2", "si 2 sad", "h 4 happy", "t 4 shy"):
                if name in ([chars] if isinstance(chars, str) else chars or []):
                    assert name in renpy.list_images(), name
                    assert any(slot[1] == name for slot in store._sprite_slots.values()), name
                    print("SPRITE", name, renpy.get_filename_line(), file=qa_log)
            if chars == "si 2" and qa_goal == "siesta" and os.getenv("ZNT_SHOTS") and renpy.get_filename_line()[0].endswith("/script-ch5_7.rpy"):
                renpy.call_screen("qa_sprite_frame")
                qa_art_capture("siesta_original" if persistent.ps2_art else "siesta_upscale")
            return result
        show_sprites = qa_check_sprites
        config.always_shown_screens.append("qa_natural_buttons")
        # Test-only slots in an isolated --savedir. Keep the driver outside rollback.
        def qa_roundtrip(name, sc):
            mode = os.getenv("ZNT_SAVE_TEST")
            if mode not in ("roundtrip", "restart"):
                return
            checkpoint = qa_roundtrip.state
            options = ([str(i.caption) for i in sc.scope["items"]] if name == "choice"
                       else [o["target"] for o in sc.scope["choices"]])
            snapshot = (qa_position(), name, options, list(qa_values()),
                        zero_route, zero_tundele_count, renpy.call_stack_depth(),
                        sorted(ch5_4_seen), sorted(ch5_6_seen), zero_tundele,
                        list(zero_tun_event), list(zero_dele_event), zero_kiss,
                        sorted(known_characters), zero_extra_rng.getstate())
            if mode == "restart":
                if checkpoint["count"] == 0:
                    import ast
                    slot = "qa-" + qa_goal + "-" + os.getenv("ZNT_LEGACY_SLOT", "route")
                    prefix = "SAVE " + slot + " "
                    with open(os.environ["ZNT_SAVED_TRACE"], encoding="utf8") as source:
                        expected = next(line[len(prefix):] for line in source if line.startswith(prefix))
                    print("RESTART", slot, snapshot, file=qa_log)
                    original = ast.literal_eval(expected)
                    if os.getenv("ZNT_LEGACY_SLOT"):
                        assert len(original) == len(snapshot) - 1
                        # The third caption changed in translation QA. Its index and branch are unchanged.
                        if original[:3] == (("game/chapters/6/script-ch6_1.rpy", 135), "choice",
                                ["The princess!?", "The innkeeper's voice changed!?", "Who is Miss ‘It-is-I’!?"]):
                            original[2][2] = "Who's Miss 'It Is I'?!"
                        assert snapshot[:-1] == original, (snapshot[:-1], original)
                        assert type(zero_extra_rng) is type(renpy.random.Random()) and snapshot[-1] is not None
                    else:
                        assert snapshot == original
                    checkpoint["count"] = 1
                return
            if checkpoint["phase"] == "resume":
                print("RESUME", checkpoint["slot"], snapshot, file=qa_log)
                assert snapshot == checkpoint["snapshot"], (snapshot, checkpoint["snapshot"])
                checkpoint.update(phase="ready", count=checkpoint["count"]+1)
            elif checkpoint["phase"] == "saved" and snapshot[0] != checkpoint["snapshot"][0]:
                checkpoint["phase"] = "resume"
                renpy.load(checkpoint["slot"])
            elif checkpoint["phase"] == "ready":
                if checkpoint["count"] == 0 and name == "sprite_choice_screen" and len(ch5_4_seen) == 1:
                    slot = "map"
                elif (checkpoint["count"] == 1 and name == "choice"
                      and "/chapters/%s/" % [17,13,25,21,6,10][qa_names.index(qa_goal)] in snapshot[0][0]):
                    assert zero_route == qa_names.index(qa_goal)+1
                    slot = "route"
                else:
                    return
                slot = "qa-" + qa_goal + "-" + slot
                checkpoint.update(phase="saved", slot=slot, snapshot=snapshot)
                print("SAVE", slot, snapshot, file=qa_log)
                renpy.save(slot, include_screenshot=False)
                assert renpy.can_load(slot)
        qa_roundtrip.state = dict(phase="ready", count=0)
        def qa_pick():
            for name in ("choice","sprite_choice_screen","portrait_choice_screen"):
                sc = renpy.get_screen(name)
                if not sc:
                    continue
                qa_roundtrip(name, sc)
                if name == "choice":
                    opts = list(sc.scope["items"])
                    texts = [i.caption for i in opts]
                    idx = 0
                    file, line = qa_position()
                    if file.endswith("attention.rpy"):
                        return
                    if qa_goal == "louise" and (file.split("/")[-1], line) in [
                        ("script-ch1_1.rpy",375),("script-ch1_1.rpy",582),
                        ("script-ch2_2.rpy",30),("script-ch2_2.rpy",435),
                        ("script-ch5_1.rpy",170),("script-ch5_4.rpy",625),
                        ("script-ch5_5.rpy",270),("script-ch5_5.rpy",512)]:
                        idx = 1
                    # Preserve the baseline answers after restoring PS2 menu order.
                    if "/chapters/1/" in "/" + file and not qa_explore:
                        legacy_order = {
                            ("script-ch1_1.rpy", 375): (2, 0, 1),
                            ("script-ch1_1.rpy", 584): (1, 0),
                            ("script-ch1_3.rpy", 380): (2, 1, 0),
                            ("script-ch1_6.rpy", 67): (1, 2, 3, 0),
                            ("script-ch1_7.rpy", 123): (2, 1, 0),
                            ("script-ch1_9.rpy", 83): (1, 0),
                            ("script-ch1_9.rpy", 267): (1, 0),
                        }
                        idx = legacy_order.get((file.split("/")[-1], line), range(len(opts)))[idx]
                    if qa_explore:
                        idx = len(opts)-1
                    print("MENU",file,line,idx,texts,qa_values(),file=qa_log)
                    return renpy.run(opts[idx].action)
                opts = sc.scope["choices"]
                pick = next((o for o in opts if o.get("char")==qa_goal),None)
                if not pick:
                    pick = next((o for o in opts if o.get("jump")),opts[0])
                if qa_explore or pick["target"] == "ch10_446_leave":
                    pick = next((o for o in opts if not o.get("jump") and o["target"] not in qa_visited),pick)
                    qa_visited.add(pick["target"])
                print("MAP",pick["target"],file=qa_log)
                return pick["target"]

screen qa_sprite_frame():
    timer 0.7 action Return(True)

screen qa_natural_buttons():
    # Old QA slots include this screen even when loaded without the route driver.
    if os.getenv("ZNT_ROUTE") and os.getenv("ZNT_TRACE") and (renpy.get_screen("choice") or renpy.get_screen("sprite_choice_screen") or renpy.get_screen("portrait_choice_screen")):
        timer 0.02 repeat True action Function(qa_pick)

testsuite qa_natural:
    testcase story:
        if eval (qa_goal and os.getenv("ZNT_TRACE")):
            $ persistent.ps2_art = os.getenv("ZNT_ART") == "original"
            run Language(None)
            skip until screen "main_menu" timeout 30.0
            if eval (os.getenv("ZNT_CLEAR_BEFORE") is not None):
                assert eval (persistent.completed_routes == set(map(int, os.environ["ZNT_CLEAR_BEFORE"])))
            if eval (os.getenv("ZNT_SAVE_TEST") == "restart"):
                run Function(renpy.load, "qa-" + qa_goal + "-" + os.getenv("ZNT_LEGACY_SLOT", "route"))
            else:
                click "New Game"
            if eval (persistent.completed_routes):
                skip fast until screen "main_menu" timeout 180.0
            else:
                skip fast until "Return to the main menu" timeout 180.0
                click "Return to the main menu"
            skip until screen "main_menu" timeout 15.0
            assert eval (qa_complete.reached)
            assert screen "main_menu"
