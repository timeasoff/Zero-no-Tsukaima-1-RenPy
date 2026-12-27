testsuite qa_ps2_endings:
    testcase direct:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        run Jump("ps2_exit_428")
        pause 4.5
        $ qa_art_capture("exit_428")
        advance until "Huh? What do you mean by 'become independent'?" timeout 12.0
        pause 0.3
        assert eval (store._fx_bg_name == "sky" and not store._sprite_slots)
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("entry_430")
        run Jump("ps2_exit_659")
        pause 4.5
        $ qa_art_capture("exit_659")
        advance until "Eh? What do you mean, 'becoming independent'?" timeout 12.0
        pause 0.3
        assert eval (store._fx_bg_name == "sky_evening" and not store._sprite_slots)
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("entry_665")
        run Jump("ps2_exit_768")
        pause 4.5
        $ qa_art_capture("exit_768")
        advance until "Eh? What do you mean, becoming independent?" timeout 12.0
        pause 0.3
        assert eval (store._fx_bg_name == "sky" and not store._sprite_slots)
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("entry_770")
        run Jump("ps2_exit_893")
        pause 4.5
        $ qa_art_capture("exit_893")
        advance until "Eh? What do you mean, becoming independent?" timeout 12.0
        pause 0.3
        assert eval (store._fx_bg_name == "sky" and not store._sprite_slots)
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("entry_899")
        run Jump("ps2_exit_998")
        pause 4.5
        $ qa_art_capture("exit_998")
        advance until "Eh? What do you mean, becoming independent?" timeout 12.0
        pause 0.3
        assert eval (store._fx_bg_name == "sky" and not store._sprite_slots)
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("entry_1008")
