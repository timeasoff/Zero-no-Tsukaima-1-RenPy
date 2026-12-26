testsuite qa_stage_routes:
    testcase scene_order:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        run Jump("ch2_6_night")
        advance until "Was there anything at the blast site" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "yard_night")
        $ qa_art_capture("route_1")
        advance until "Examining the blast site" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "osman_cabinet_night")
        $ qa_art_capture("route_2")
        run Jump("ch2_7_siesta_kitchen")
        advance until "I wonder if they're about ready" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "kitchen")
        $ qa_art_capture("route_3")
        run Jump("ch11_5_s1179")
        advance until "She didn't seem embarrassed" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "sky_night")
        $ qa_art_capture("route_4")
        keysym "K_SPACE"
        pause 2.0
        pause 0.4
        assert eval (store._fx_bg_name == "town_night")
        $ qa_art_capture("route_5")
        advance until "Was that outside the window" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "room_bed_night")
        $ qa_art_capture("route_6")
        advance until "you found me" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "town_night")
        $ qa_art_capture("route_7")
        run Jump("ch11_x_1910")
        advance until "Where should I run" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "town")
        $ qa_art_capture("route_8")
        advance until "I ended up here after all" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "theatre_entrance")
        $ qa_art_capture("route_9")
        run Jump("ch11_x_1900")
        advance until screen "choice" timeout 25.0
        click "Leave this place"
        advance until "There she is! This way" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "cafe_entrance")
        $ qa_art_capture("route_10")
        run Jump("ch11_x_1900")
        advance until screen "choice" timeout 25.0
        click "Somewhere to hide"
        advance until "Did you see the size" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "cafe_entrance")
        $ qa_art_capture("route_11")
        run Jump("l_room_ch2_2")
        advance until "Weren't you in class" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "bg louise_room")
        $ qa_art_capture("route_12")
        run Jump("ch2_4_room")
        advance until "I'm home" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "louise_room_night")
        $ qa_art_capture("route_13")
        run Jump("ch2_6")
        advance until "We just got back" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "louise_room_night")
        $ qa_art_capture("route_14")
        run Jump("date_kirche_ch2_8")
        advance until "What do you want" timeout 25.0
        pause 0.4
        assert eval (store._fx_bg_name == "room")
        $ qa_art_capture("route_15")
        run Jump("ch11")
        skip until screen "choice" timeout 35.0
        assert eval (store._fx_bg_name == "louise_room" and renpy.music.get_playing(channel="music") == store.audio.t29)
        $ qa_art_capture("route_16")
        click "You don't need to panic"
        advance until "As I thought, Haruna was worrying" timeout 25.0
        assert eval (store._fx_bg_name == "louise_room" and renpy.music.get_playing(channel="music") == store.audio.t29)
        $ qa_art_capture("route_17")
        run Jump("ch11")
        skip until screen "choice" timeout 35.0
        click "Let's look right away"
        advance until "As I thought, Haruna was worrying" timeout 25.0
        assert eval (store._fx_bg_name == "louise_room" and renpy.music.get_playing(channel="music") == store.audio.t29)
        run Jump("ch11")
        skip until screen "choice" timeout 35.0
        click "Let's wait a little"
        advance until "As I thought, Haruna was worrying" timeout 25.0
        assert eval (store._fx_bg_name == "louise_room" and renpy.music.get_playing(channel="music") == store.audio.t29)

        advance until screen "sprite_choice_screen" timeout 20.0
        pause 1.2
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t26)
        $ qa_art_capture("route_18")
        run Jump("ch11_3_scene_483")
        advance until screen "sprite_choice_screen" timeout 30.0
        pause 1.2
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t26)
        $ qa_art_capture("route_19")
        run Jump("ch2_4_map")
        advance until screen "sprite_choice_screen" timeout 20.0
        pause 1.2
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("route_20")
        run Jump("ch2_5_after")
        advance until screen "sprite_choice_screen" timeout 30.0
        pause 1.2
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("route_21")
        # Cross the real chapter-part boundary via the third choice.
        run Jump("ch2_3_after")
        advance until screen "choice" timeout 30.0
        click "Professor, are you all right"
        advance until "Huh, why?" timeout 20.0
        pause 0.5
        $ store.qa_yard_start = __import__("time").perf_counter()
        $ store.qa_yard_last = -1
        $ config.periodic_callbacks.append(qa_yard_tick)
        keysym "K_SPACE"
        pause 10.5
        $ config.periodic_callbacks.remove(qa_yard_tick)
        assert eval (store._fx_bg_name == "yard" and len(store._sprite_slots) == 1)
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t26)

        advance until screen "sprite_choice_screen" timeout 30.0
        pause 1.2
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("route_22")

init python:
    def qa_yard_tick():
        import time
        stamp = int((time.perf_counter() - store.qa_yard_start) * 1000)
        if stamp < 11000 and stamp // 200 != store.qa_yard_last:
            store.qa_yard_last = stamp // 200
            qa_art_capture("yard_%05d" % stamp)
