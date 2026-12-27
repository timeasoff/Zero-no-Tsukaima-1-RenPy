init python:
    def qa_edge_frame():
        import time, os
        if not os.getenv("ZNT_SHOTS"):
            return
        elapsed = int((time.monotonic() - store.qa_edge_start) * 1000)
        if elapsed > 12000:
            config.periodic_callbacks.remove(qa_edge_frame)
            return
        if elapsed >= store.qa_edge_next:
            store.qa_edge_next = elapsed + 180
            qa_art_capture("edge_%s_%05d" % (store.qa_edge_id, elapsed))

    def qa_edge_begin(scene):
        import time
        store.qa_edge_id = scene
        store.qa_edge_next = 0
        store.qa_edge_start = time.monotonic()
        if qa_edge_frame not in config.periodic_callbacks:
            config.periodic_callbacks.append(qa_edge_frame)

testsuite qa_edge_frames:
    testcase playback:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        $ qa_old_cps = _preferences.text_cps
        $ _preferences.text_cps = 0
        run Jump("ch4_6")
        advance until "O-of course, obviously." timeout 45.0
        pause 0.5
        $ qa_edge_begin("261")
        keysym "K_SPACE"
        pause 3.0
        $ config.periodic_callbacks.remove(qa_edge_frame)
        assert eval (store._fx_bg_name == "town_square_evening")
        assert eval (len(store._sprite_slots) == 2)
        run Jump("ch5_7_r1_louise")
        advance until "Then I will announce the rest of the casting" timeout 45.0
        pause 0.5
        $ qa_edge_begin("1134")
        keysym "K_SPACE"
        pause 4.5
        $ config.periodic_callbacks.remove(qa_edge_frame)
        assert eval (store._fx_bg_name == "sky_night")
        assert eval (not store._sprite_slots)
        run Jump("ch5_7_r4_siesta")
        advance until "Then I will announce the rest of the casting" timeout 45.0
        pause 0.5
        $ qa_edge_begin("1139")
        keysym "K_SPACE"
        pause 4.5
        $ config.periodic_callbacks.remove(qa_edge_frame)
        assert eval (store._fx_bg_name == "sky_night")
        assert eval (not store._sprite_slots)
        run Jump("ch5")
        skip until screen "choice" timeout 45.0
        click "It's nothing, nothing at all."
        skip until screen "choice" timeout 45.0
        click "Is Haruna all right?"
        advance until "What do I do" timeout 45.0
        pause 0.5
        $ qa_edge_begin("279")
        keysym "K_SPACE"
        pause 5.0
        $ config.periodic_callbacks.remove(qa_edge_frame)
        assert eval (store._fx_bg_name == "l_s_sylphid_2")
        assert eval (not store._sprite_slots)
        pause 0.5
        $ qa_edge_begin("279b")
        keysym "K_SPACE"
        pause 5.0
        $ config.periodic_callbacks.remove(qa_edge_frame)
        assert eval (store._fx_bg_name == "l_s_sylphid")
        assert eval (not store._sprite_slots)
        run Jump("ch8_3_425")
        advance until "Good luck in battle" timeout 45.0
        advance until "Yeah" timeout 15.0
        pause 0.5
        $ qa_edge_begin("426")
        keysym "K_SPACE"
        pause 3.0
        $ config.periodic_callbacks.remove(qa_edge_frame)
        assert eval (store._fx_bg_name == "sky_night")
        assert eval (not store._sprite_slots)
        pause 0.5
        $ qa_edge_begin("426b")
        keysym "K_SPACE"
        pause 11.5
        $ config.periodic_callbacks.remove(qa_edge_frame)
        assert eval (store._fx_bg_name == "town_square_ruined")
        assert eval (len(store._sprite_slots) == 1)
        $ _preferences.text_cps = qa_old_cps
