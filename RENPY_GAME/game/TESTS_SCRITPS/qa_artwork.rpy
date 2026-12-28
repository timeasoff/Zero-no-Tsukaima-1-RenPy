init python:
    def qa_art_capture(name):
        import os
        if os.getenv("ZNT_SHOTS"):
            with open(os.path.join(os.environ["ZNT_SHOTS"], name + ".png"), "wb") as target:
                target.write(renpy.screenshot_to_bytes((768, 432)))

testsuite qa_artwork:
    testcase compare:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        $ store.qa_prior_art = persistent.ps2_art
        click "Options"
        skip until screen "preferences" timeout 10.0
        click "PS2 original"
        assert eval (persistent.ps2_art)
        pause 0.5
        $ qa_art_capture("prefs")
        run Language("russian")
        pause 0.5
        $ qa_art_capture("pref_ru")
        run Language(None)
        click "AI upscale"
        assert eval (not persistent.ps2_art)
        keysym "K_ESCAPE"
        skip until screen "main_menu" timeout 10.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        $ qa_art_capture("up")
        run ShowMenu("preferences")
        skip until screen "preferences" timeout 10.0
        click "PS2 original"
        click "Return"
        skip until screen "choice" timeout 10.0
        assert eval (persistent.ps2_art)
        pause 0.6
        $ qa_art_capture("raw")
        click "I think it's great!"
        skip until screen "choice" timeout 45.0
        pause 0.6
        $ qa_art_capture("raw2")
        run ShowMenu("preferences")
        skip until screen "preferences" timeout 10.0
        click "AI upscale"
        click "Return"
        skip until screen "choice" timeout 10.0
        assert eval (not persistent.ps2_art)
        pause 0.6
        $ qa_art_capture("up2")
        $ persistent.ps2_art = True
        click "Let me think for a moment."
        skip until screen "choice" timeout 30.0
        click "I don't recall."
        skip until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        skip until screen "sprite_choice_screen" timeout 30.0
        pause 0.6
        $ qa_art_capture("map")
        run Show("qa_art_pairs")
        pause 0.6
        $ qa_art_capture("pairs")
        run Hide("qa_art_pairs")
        run Show("qa_art_pairs", keys=("s 1 happy", "s 1 angry", "s 1 shy", "s 5 happy", "s 5 sad", "s 5 angry"))
        pause 0.6
        $ qa_art_capture("saito")
        run Hide("qa_art_pairs")
        $ persistent.ps2_art = store.qa_prior_art
        exit

screen qa_art_pairs(keys=("m 1", "m 1 sad", "d 1", "d 1 shy", "s 7", "s 7 sad")):
    zorder 250
    add Solid("#aaa")
    grid 4 3:
        for key in keys:
            for path in _art_index[key]:
                add ("images/" + path) xysize (480,360) fit "contain"
