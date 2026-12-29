testsuite qa_cg_transitions:
    testcase in_game:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0

        # Chapter 17: shake and flash into CG.
        run Jump("ch17_2_scene_689")
        advance until "SAAAI TOOOO!" timeout 30.0
        assert eval (len(store._sprite_slots) == 2)
        advance until "Gyah!" timeout 15.0
        assert eval (store._fx_bg_name == "ready_to_blow" and store._window)
        assert eval (not store._sprite_slots)
        assert eval (not store._sprite_full_replace_pending)
        # The audio thread may still report t27 on the first frame after the flash.
        pause 0.3
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t29)

        # chapter_11_keep_location
        run Jump("ch11_3_scene_484")
        advance until "N-Nooooooo!" timeout 30.0
        assert eval (store._fx_bg_name == "cafe_entrance")
        advance until "Still, I'm impressed. You made it all this way with my people on your heels." timeout 15.0
        assert eval (store._fx_bg_name == "cafe_entrance")
        assert eval (len(store._sprite_slots) == 1)

        # chapter_5_theatre
        run Jump("ch5_7_r1_louise")
        advance until "And so the two of them threw themselves from the tower…" timeout 45.0
        assert eval (store._fx_bg_name == "theatre_inside_2")
        assert eval (not store._sprite_slots)

        # Chapter 23: both CG holds must be unobstructed.
        run Jump("ch23_1_scene_865")
        pause 1.25
        assert eval (store._fx_bg_name == "si_amulet" and not store._window)
        pause 2.5
        assert eval (store._fx_bg_name == "si_kiss" and not store._window)

        # Enter an extra directly from a scene with two active character layers.
        run Jump("ch17_2_scene_689")
        advance until "SAAAI TOOOO!" timeout 30.0
        assert eval (len(store._sprite_slots) == 2)
        run Jump("sp90_scene_1538")
        advance until "Honestly, my stupid dog has no shame at all" timeout 15.0
        assert eval (store._fx_bg_name == "ready_to_blow" and not store._sprite_slots)
