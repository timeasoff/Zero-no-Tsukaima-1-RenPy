testsuite qa_ps2_films:
    testcase playback:
        run Language(None)
        pause 12.0
        $ qa_art_capture("opening")
        $ print("OP", renpy.music.get_playing("movie"), renpy.music.get_playing("music"), renpy.music.get_pos("movie"), renpy.music.get_pos("music"))
        assert screen "ps2_film_frame"
        assert eval (renpy.music.get_playing("music") == store.audio.t1)
        assert eval ((renpy.music.get_playing("movie") or "").endswith("video/ZERO.webm"))
        keysym "K_SPACE"
        skip until screen "main_menu" timeout 15.0
        assert eval (not renpy.get_screen("ps2_film_frame") and not renpy.music.get_playing("movie"))
        click "New Game"
        skip until screen "choice" timeout 45.0
        run Jump("ch9_scene_430")
        pause 16.0
        $ qa_art_capture("ending")
        $ print("ED", renpy.music.get_playing("movie"), renpy.music.get_playing("music"), renpy.music.get_pos("movie"), renpy.music.get_pos("music"))
        assert screen "ps2_film_frame"
        assert eval (renpy.music.get_playing("music") == store.audio.t32)
        assert eval ((renpy.music.get_playing("movie") or "").endswith("video/ZEROED.webm"))
        keysym "K_SPACE"
        advance until "Huh? What do you mean by 'become independent'?" timeout 15.0
        # Allow the audio thread to retire the previous decoder.
        pause 0.5
        assert eval (not renpy.get_screen("ps2_film_frame") and not renpy.music.get_playing("movie"))
        assert eval (renpy.music.get_playing("music") == store.audio.t3)

        run Jump("qa_ps2_film_tails")
        pause 0.3
        $ qa_art_capture("fade_in")
        pause 1.0
        $ qa_art_capture("fade_full")
        pause 2.2
        $ qa_art_capture("fade_out")
        pause 1.5
        assert eval ((renpy.music.get_playing("movie") or "").endswith("video/ZEROED.webm"))
        pause 3.9
        assert eval (not renpy.get_screen("ps2_film_frame") and not renpy.music.get_playing("movie"))

label qa_ps2_film_tails:
    $ play_ps2_film("video/ZERO.webm", "<from 86.535>" + audio.t1, 87.535, 91.535)
    $ play_ps2_film("video/ZEROED.webm", "<from 125.5>" + audio.t32, 125.5, 129.5)
    pause
    return
