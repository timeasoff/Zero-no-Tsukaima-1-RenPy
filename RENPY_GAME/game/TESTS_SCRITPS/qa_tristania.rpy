label qa_tristania_card:
    call overlay_screen("town_square_ruined", ps2_location=True) from _call_qa_tristania_card
    pause
    return

testsuite qa_tristania:
    testcase card:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        assert eval (renpy.loadable("images/bg/ps2_1150.webp"))
        assert eval (renpy.loadable("images/bg/ps2_1141.webp"))
        $ store.qa_saved_art = persistent.ps2_art
        $ persistent.ps2_art = False
        run Jump("qa_tristania_card")
        pause 1.4
        assert eval (renpy.showing("ps2_card"))
        $ qa_art_capture("tristania_remaster")
        pause 5.2
        assert eval (not renpy.showing("ps2_card"))
        $ persistent.ps2_art = True
        run Jump("qa_tristania_card")
        pause 1.4
        assert eval (renpy.showing("ps2_card"))
        $ qa_art_capture("tristania_original")
        pause 5.2
        assert eval (not renpy.showing("ps2_card"))
        $ persistent.ps2_art = store.qa_saved_art
