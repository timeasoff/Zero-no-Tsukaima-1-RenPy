# Direct-entry probes are separate from qa_natural. They prove playability only.
testsuite qa_scene309:
    testcase theatre_rejoin:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        run Jump("ch5_3_sc309")
        advance until "When young Princess Noelle was caught up in a power struggle in a neighboring kingdom, a loyal retainer spirited her away." timeout 30.0
        assert eval (store._fx_bg_name == "theatre_inside")
        skip fast until screen "choice" timeout 30.0
        assert eval (renpy.get_filename_line()[0].endswith("script-ch5_3.rpy"))

testsuite qa_ps2_access:
    testcase optional_chapters:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        run Jump("ch9")
        advance until "Huh? What do you mean by 'become independent'?" timeout 45.0
        assert eval (store._fx_bg_name == "sky")
        run Jump("ch16")
        skip fast until screen "choice" timeout 45.0
        click "Pray to heaven"
        advance until "Eh? What do you mean, 'becoming independent'?" timeout 45.0
        assert eval (store._fx_bg_name == "sky_evening")
        run Jump("ch20")
        advance until screen "chapter_title_overlay" timeout 20.0
        advance until "Eh? What do you mean, becoming independent?" timeout 45.0
        assert eval (renpy.get_filename_line()[0].endswith("script-ch20.rpy"))
        run Jump("ch24")
        skip fast until screen "choice" timeout 45.0
        click "Louise, you wear it"
        advance until "Eh? What do you mean, becoming independent?" timeout 45.0
        assert eval (renpy.get_filename_line()[0].endswith("script-ch24.rpy"))
        run Jump("ch28")
        skip fast until screen "choice" timeout 45.0
        click "You don't want to tell me?"
        skip fast until screen "choice" timeout 45.0
        click "Have you taken up baking cakes?"
        advance until "Eh? What do you mean, becoming independent?" timeout 45.0
        assert eval (renpy.get_filename_line()[0].endswith("script-ch28_1.rpy"))
        skip fast until "Return to the main menu" timeout 30.0
        click "Return to the main menu"
        skip until screen "main_menu" timeout 15.0

    testcase forest_transition:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        click "I think it's great!"
        advance until screen "choice" timeout 45.0
        click "Like hell I'd do that!"
        advance until "Looks like they're about to make their move, partner." timeout 30.0
        $ print("BATTLE_API", renpy.has_screen("battle_menu"), renpy.has_screen("battle_screen"), hasattr(store, "init_battle"), hasattr(store, "characters"), hasattr(store, "battle"))
        $ store.qa_forest_depth = renpy.call_stack_depth()
        advance until "To think I'd struggle against such a little girl and a commoner" timeout 20.0
        assert eval (store._fx_bg_name == "forest")
        pause 0.5
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t24)
        assert eval (renpy.call_stack_depth() == store.qa_forest_depth)
