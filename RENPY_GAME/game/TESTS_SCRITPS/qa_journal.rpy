# Only use with a dedicated --savedir.
label qa_journal_scene:
    scene expression Transform("images/bg/yard.webp", xysize=(1920,1080))
    $ show_sprites("l 1")
    $ qa_prior_routes = set(persistent.completed_routes)
    $ journal_test_routes = set()
    $ journal_last_chapter = 3
    $ update_sympathy(0, "haruna")
    $ assert not journal_visible()
    $ update_sympathy(10, "louise")
    l "Where have you been?"
    menu:
        "Answer":
            $ update_sympathy(-5, "kirche")
            $ update_sympathy(10, "siesta")
            $ update_sympathy(-10, "tabitha")
            $ update_sympathy(15, "louise")
        "Stay silent":
            pass
    l "Well?"
    menu:
        "Yes":
            pass
        "No":
            $ update_sympathy(-5, "tabitha")
            l "Oh."
            $ [update_sympathy(10 if i % 2 else -15, k) for i, k in enumerate(journal_faces)]
            l "All six."
            window hide None
            $ _overlay_screens = False
            pause
            $ _overlay_screens = None
    return

label qa_journal_rollback:
    $ journal_last_chapter = 1
    l "First line."
    l "Second line."
    jump qa_journal_finish

label qa_journal_finish:
    $ zero_route = 1 if not persistent.completed_routes else 5
    jump game_end

testsuite qa_journal:
    testcase endings:
        if eval (os.getenv("ZNT_TEST_ENDINGS") == "1"):
            skip until screen "main_menu" timeout 30.0
            assert eval (not persistent.completed_routes)
            run Language("russian")
            run Preference("text speed", 0)
            run Start("qa_journal_rollback")
            pause 0.8
            click
            pause 0.4
            assert "Second line."
            assert eval (not config.rollback_enabled and not renpy.can_rollback())
            keysym "K_PAGEUP"
            pause 0.4
            assert "Second line."
            $ qa_art_capture("journal_locked")
            click
            pause 2.0
            assert "Спасибо за игру!"
            $ qa_art_capture("journal_thanks")
            click
            pause 0.5
            assert eval (first_game_clear and persistent.route_clear_order == (1,))
            assert screen "journal_unlock_notice"
            $ qa_art_capture("journal_unlock")
            click
            pause 0.4
            if eval (remark_available):
                $ qa_art_capture("journal_invite")
                click
                pause 0.4
                assert "Как я делал ремастер"
                assert screen "journal_ending_choice"
                $ qa_art_capture("journal_choice")
            click "Вернуться в главное меню"
            skip until screen "main_menu" timeout 15.0
            run Start("qa_journal_rollback")
            pause 0.8
            click
            pause 0.4
            assert "Second line."
            assert eval (config.rollback_enabled and renpy.can_rollback())
            $ qa_art_capture("journal_unlocked")
            if eval (renpy.variant("touch")):
                click pos (0.954, 0.333)
            else:
                keysym "K_PAGEUP"
            pause 0.4
            assert "First line."
            click pos (0.50, 0.85)
            pause 0.4
            assert "Second line."
            click pos (0.50, 0.85)
            pause 2.0
            assert screen "main_menu"
            assert eval (not first_game_clear and persistent.route_clear_order == (1, 5))
            assert eval ([row[0] for row in journal_progress(13)[1]] == ["louise", "henrietta", "kirche"])
            assert eval (not _complete_route(1) and persistent.route_clear_order == (1, 5))
            run Start("qa_journal_finish")
            pause 2.0
            assert screen "main_menu"
            assert eval (persistent.route_clear_order == (1, 5))

    testcase discovery:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
        run Start("qa_journal_scene")
        pause 0.6
        $ store.journal_last_chapter = 1
        assert eval (journal_progress(1) == (1, []))
        run Show("journal_panel")
        pause 0.5
        click "Карта прохождения"
        pause 0.5
        $ qa_art_capture("journal_first")
        $ store.journal_last_chapter = 18
        assert eval (journal_progress(18) == (5, [("louise", 17, 18, False)]))
        run Function(renpy.restart_interaction)
        pause 0.5
        $ qa_art_capture("journal_partial")
        $ store.journal_test_routes = set(range(1, 7))
        $ [set_sympathy(k, v) for k, v in zip(journal_faces, (30, 5, 15, 20, -5, 10))]
        assert eval (len(journal_visible()) == 6)
        assert eval (len(journal_progress(18)[1]) == 6)
        run Function(renpy.restart_interaction)
        pause 0.5
        $ qa_art_capture("journal_all")
        if eval (renpy.variant("touch")):
            click "Симпатии"
            pause 0.5
            $ qa_art_capture("journal_scores")
        click "Закрыть"

    testcase panel:
        skip until screen "main_menu" timeout 30.0
        run Language(None)
        run Start("qa_journal_scene")
        pause 0.9
        assert eval (journal_last_chapter == 3 and renpy.get_screen("say"))
        assert eval (not journal_unlocked() and not renpy.get_screen("journal_notice"))
        assert eval (bool(renpy.get_widget("journal_access", "touch_skip")) == renpy.variant("touch"))
        keysym "shift_K_j"
        pause 0.3
        assert eval (journal_unlocked() and not journal_completed())
        assert eval (journal_visible() == ("louise",))
        keysym "shift_K_j"
        pause 0.3
        assert eval (not journal_unlocked())
        $ store.journal_test_routes = {2}
        run Language("russian")
        pause 0.5
        click pos (0.50, 0.90)
        pause 0.25
        $ qa_art_capture("journal_answer")
        assert eval (renpy.get_screen("choice"))
        click "Answer"
        pause 0.6
        $ qa_art_capture("journal_notice")
        assert eval (renpy.get_screen("journal_notice").scope["changes"] == {"kirche": -5, "siesta": 10, "tabitha": -10, "louise": 15})
        assert eval (renpy.music.get_playing(channel="journal_fx") == "audio/sfx/sfx_0048.ogg")
        pause 2.4
        $ qa_art_capture("journal_fade")
        pause 0.6
        assert eval (not renpy.get_screen("journal_notice"))
        if eval (renpy.variant("touch")):
            click pos (0.046, 0.333)
        else:
            click "♥"
        pause 0.5
        $ qa_art_capture("journal_panel")
        assert eval (journal_visible() == ("kirche", "louise", "siesta", "tabitha"))
        click pos (0.82, 0.32)
        click pos (0.01, 0.50)
        keysym "K_ESCAPE"
        assert eval (renpy.get_screen("journal_panel") and not renpy.get_screen("journal_panel").scope["expanded"])
        click "Карта прохождения"
        pause 0.5
        $ qa_art_capture("journal_map")
        click pos (0.35, 0.55)
        click pos (0.01, 0.50)
        keysym "K_ESCAPE"
        assert eval (renpy.get_screen("journal_panel").scope["expanded"])
        $ store.journal_last_chapter = 18
        run Language("japanese")
        pause 0.5
        $ qa_art_capture("journal_ja")
        run Language(None)
        pause 0.5
        $ qa_art_capture("journal_en")
        if eval (renpy.variant("touch")):
            click "Affection"
        click "Alerts"
        assert eval (not persistent.journal_alerts)
        $ update_sympathy(5, "siesta")
        assert eval (not renpy.get_screen("journal_notice"))
        click "Alerts"
        click "Close"
        click
        skip until screen "choice" timeout 5.0
        if eval (renpy.variant("touch")):
            click pos (0.046, 0.333)
        else:
            click "♥"
        pause 0.5
        $ qa_art_capture("journal_choice")
        keysym "K_ESCAPE"
        assert eval (renpy.get_screen("journal_panel"))
        click "Close"
        assert eval (renpy.get_screen("choice") and not renpy.get_screen("journal_panel"))
        click "No"
        pause 0.35
        assert eval (renpy.music.get_playing(channel="journal_fx") == "audio/sfx/sfx_0049.ogg")
        $ qa_art_capture("journal_single")
        pause 3.2
        click
        pause 0.5
        assert eval (len(renpy.get_screen("journal_notice").scope["changes"]) == 6)
        $ qa_art_capture("journal_six")
        assert eval (journal_visible() == ("henrietta", "haruna", "kirche", "louise", "siesta", "tabitha"))
        $ set_sympathy("henrietta", 0)
        assert eval ("henrietta" in journal_visible())
        pause 3.0
        click pos (0.50, 0.90)
        pause 0.4
        assert eval (not renpy.get_screen("say") and _overlay_screens is False)
        $ qa_art_capture("journal_no_dialogue")
        assert eval (bool(renpy.get_widget("journal_access", "touch_skip")) == renpy.variant("touch"))
        if eval (renpy.variant("touch")):
            click pos (0.955, 0.207)
            pause 0.3
            assert eval (_windows_hidden and not renpy.get_widget("journal_access", "touch_skip"))
            click pos (0.5, 0.5)
            pause 0.3
            assert eval (not _windows_hidden and renpy.get_widget("journal_access", "touch_skip"))
            click pos (0.046, 0.333)
        else:
            click pos (0.96, 0.055)
        assert eval (renpy.get_screen("journal_panel"))
        pause 0.4
        $ qa_art_capture("journal_full_panel")
        click "Route map"
        pause 0.4
        $ qa_art_capture("journal_full_map")
        click "Close"
        assert eval (persistent.completed_routes == qa_prior_routes)

