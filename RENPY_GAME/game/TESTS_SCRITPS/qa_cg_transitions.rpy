testsuite qa_cg_transitions:
    testcase chapter_17_flash:
        run Language(None)
        run Jump("ch17_2_scene_689")
        advance until "SAAAI TOOOO!" timeout 30.0
        assert eval (len(store._sprite_slots) == 2)
        advance until "Gyah!" timeout 15.0
        assert eval (store._fx_bg_name == "ready_to_blow")
        assert eval (not store._sprite_slots)
        assert eval (not store._sprite_full_replace_pending)
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t29)

    testcase chapter_11_keep_location:
        run Language(None)
        run Jump("ch11_3_scene_484")
        advance until "N-Nooooooo!" timeout 30.0
        assert eval (store._fx_bg_name == "cafe_entrance")
        advance until "Still, you did well—to run this far through the pursuit." timeout 15.0
        assert eval (store._fx_bg_name == "cafe_entrance")
        assert eval (len(store._sprite_slots) == 1)

    testcase chapter_5_theatre:
        run Language(None)
        run Jump("ch5_7_r1_louise")
        advance until "And so the two of them threw themselves from the tower…" timeout 45.0
        assert eval (store._fx_bg_name == "theatre_inside_2")
        assert eval (not store._sprite_slots)
