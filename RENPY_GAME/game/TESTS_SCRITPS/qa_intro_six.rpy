init python:
    def qa_six_tick():
        import time
        stamp = int((time.perf_counter() - store.qa_six_start) * 1000)
        if stamp < 12000 and stamp // 200 != store.qa_six_last:
            store.qa_six_last = stamp // 200
            qa_art_capture("six_%05d" % stamp)

testsuite qa_intro_six:
    testcase title_order:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        run Jump("ch6")
        advance until "How long is this going to go on" timeout 30.0
        pause 0.6
        assert eval (store._fx_bg_name == "sky")
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t4)
        $ store.qa_six_start = __import__("time").perf_counter()
        $ store.qa_six_last = -1
        $ config.periodic_callbacks.append(qa_six_tick)
        pause 0.4
        keysym "K_SPACE"
        pause 10.0
        $ config.periodic_callbacks.remove(qa_six_tick)
        assert eval (store._fx_bg_name == "room_bed" and renpy.music.get_playing(channel="music") == store.audio.t18)
        assert eval (len(store._sprite_slots) == 1 and store._window)
