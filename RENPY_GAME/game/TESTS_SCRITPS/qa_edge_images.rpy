testsuite qa_edge_images:
    testcase choices:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        run Jump("ch6_2_s365")
        advance until screen "choice" timeout 30.0
        assert eval (store._fx_bg_name == "h_table" and not store._sprite_slots)
        click "A world without kings"
        advance until "Who rules your world" timeout 20.0
        pause 0.3
        assert eval (store._fx_bg_name == "h_table" and not store._sprite_slots)
        assert eval (renpy.music.get_playing(channel="sound") == "audio/sfx/sfx_0043.ogg")
        $ qa_art_capture("edge_1")
        run Jump("ch6_2_s365")
        advance until screen "choice" timeout 30.0
        assert eval (store._fx_bg_name == "h_table" and not store._sprite_slots)
        click "A world without magic"
        advance until "Who rules your world" timeout 20.0
        pause 0.3
        assert eval (store._fx_bg_name == "h_table" and not store._sprite_slots)
        assert eval (renpy.music.get_playing(channel="sound") == "audio/sfx/sfx_0043.ogg")
        $ qa_art_capture("edge_2")
        run Jump("ch6_2_s365")
        advance until screen "choice" timeout 30.0
        assert eval (store._fx_bg_name == "h_table" and not store._sprite_slots)
        click "A world without night"
        advance until "Who rules your world" timeout 20.0
        pause 0.3
        assert eval (store._fx_bg_name == "h_table" and not store._sprite_slots)
        assert eval (renpy.music.get_playing(channel="sound") == "audio/sfx/sfx_0043.ogg")
        $ qa_art_capture("edge_3")
        advance until "This was supposed to be a morning walk" timeout 20.0
        pause 0.3
        assert eval (not renpy.music.get_playing(channel="sound"))
        run Jump("sp91_scene_1850")
        advance until "K-Kyaaaaah" timeout 20.0
        assert eval (store._fx_bg_name == "ready_to_blow_2" and not store._sprite_slots)
        run Jump("ch10_456")
        advance until "The two of them moved" timeout 20.0
        assert eval (store._fx_bg_name == "sky_night")
        advance until "beautiful moonlit night" timeout 20.0
        assert eval (store._fx_bg_name == "yard_night")
        run Jump("ch10_462")
        advance until "Troupe scout!?" timeout 20.0
        assert eval (store._fx_bg_name == "louise_room_evening")
        pause 0.3
        $ qa_art_capture("edge_462")
        run Jump("ch10_463")
        advance until "I also think it's a good offer." timeout 20.0
        assert eval (store._fx_bg_name == "louise_room_evening")
        run Jump("ch10_464")
        advance until "I wonder?" timeout 20.0
        assert eval (store._fx_bg_name == "louise_room_evening")
        run Jump("ch10_465")
        advance until "If Haruna joins troupe." timeout 20.0
        assert eval (store._fx_bg_name == "louise_room_evening")
        run Jump("ch10_466")
        advance until "Wesley scouted Hannah" timeout 20.0
        assert eval (store._fx_bg_name == "louise_room_evening")
        run Jump("ch21_1_scene_777")
        advance until "Before Siesta came, I did the laundry" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty")
        pause 0.3
        $ qa_art_capture("edge_777")
        run Jump("ch21_1_scene_778")
        advance until "Could it be that Louise actually likes doin" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty")
        run Jump("ch21_1_scene_779")
        advance until "Once Siesta goes back to her old job, I'll" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty")
        run Jump("ch21_2_scene_781")
        advance until "Now that I think about it, Siesta seemed a" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty")
        run Jump("ch21_2_scene_782")
        advance until "Just what do you intend to do, Kirche?" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty")
        run Jump("ch21_2_scene_783")
        advance until "Just calm down a little, Louise. Siesta is" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty")
        run Jump("ch21_2_scene_784")
        advance until "Please, Tabitha! Help me talk some sense in" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty")
        run Jump("ch21_2_scene_785")
        advance until "Looks like this is going to get really ugly" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty")
        run Jump("ch21_4_scene_1494")
        advance until "All right, time to change tactics. I'll tea" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty")
        run Jump("ch21_4_scene_1495")
        advance until "If that's how it is, I'll go with force. I'" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty")
        run Jump("ch21_4_scene_1496")
        advance until "Hmph, I suppose I'm just not good enough" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty")
        run Jump("ch21_4_scene_1497")
        advance until "Levitation." timeout 20.0
        assert eval (store._fx_bg_name == "room_empty")
        run Jump("ch28_1_scene_1000")
        advance until "You don't want to tell me that badly?" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty_night")
        pause 0.3
        $ qa_art_capture("edge_1000")
        run Jump("ch28_1_scene_1001")
        advance until "Are you doing something you can't tell anyo" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty_night")
        run Jump("ch28_1_scene_1002")
        advance until "Could it be" timeout 20.0
        assert eval (store._fx_bg_name == "room_empty_night")
        run Jump("ch28_1_scene_1003")
        advance until "I'm going home now." timeout 20.0
        assert eval (store._fx_bg_name == "room_empty_night")
        run Jump("ch5_7_r1_louise")
        advance until screen "choice" timeout 40.0
        click "I meant it…"
        pause 0.4
        assert eval (store._fx_bg_name == "theatre_inside" and len(store._sprite_slots) == 1)
        advance until "N-no, it was nothing!" timeout 20.0
        pause 0.5
        $ store.qa_exit_start = __import__("time").perf_counter()
        $ store.qa_exit_last = -1
        $ config.periodic_callbacks.append(qa_exit_tick)
        keysym "K_SPACE"
        pause 5.2
        $ config.periodic_callbacks.remove(qa_exit_tick)
        assert eval (store._fx_bg_name == "room_table_night")
        run Jump("ch5_7_r1_louise")
        advance until screen "choice" timeout 40.0
        click "It was only a play!"
        pause 0.4
        assert eval (store._fx_bg_name == "theatre_inside" and len(store._sprite_slots) == 1)
        advance until "It is a relief that it worked out" timeout 20.0
        assert eval (store._fx_bg_name == "room_table_night")
        run Jump("ch5_7_r1_louise")
        advance until screen "choice" timeout 40.0
        click "Dodge the question"
        pause 0.4
        assert eval (store._fx_bg_name == "theatre_inside" and len(store._sprite_slots) == 1)
        advance until "It is a relief that it worked out" timeout 20.0
        assert eval (store._fx_bg_name == "room_table_night")
        run Jump("ch5_7_r4_siesta")
        advance until screen "choice" timeout 40.0
        click "Maybe I was serious?"
        pause 0.4
        assert eval (store._fx_bg_name == "theatre_inside" and len(store._sprite_slots) == 1)
        advance until "It is a relief that it worked out" timeout 20.0
        assert eval (store._fx_bg_name == "room_table_night")
        run Jump("ch5_7_r4_siesta")
        advance until screen "choice" timeout 40.0
        click "It was only acting!"
        pause 0.4
        assert eval (store._fx_bg_name == "theatre_inside" and len(store._sprite_slots) == 1)
        advance until "It is a relief that it worked out" timeout 20.0
        assert eval (store._fx_bg_name == "room_table_night")
        run Jump("ch5_7_r4_siesta")
        advance until screen "choice" timeout 40.0
        click "Laugh it off"
        pause 0.4
        assert eval (store._fx_bg_name == "theatre_inside" and len(store._sprite_slots) == 1)
        advance until "It is a relief that it worked out" timeout 20.0
        assert eval (store._fx_bg_name == "room_table_night")
        run Jump("date_haruna_ch3_9")
        advance until screen "choice" timeout 30.0
        click "That can't be helped"
        advance until "The chance of getting home" timeout 20.0
        assert eval (store._fx_bg_name == "ha_zero" and not store._sprite_slots)
        run Jump("date_haruna_ch3_9")
        advance until screen "choice" timeout 30.0
        click "Maybe we just don't know"
        advance until "The chance of getting home" timeout 20.0
        assert eval (store._fx_bg_name == "ha_zero" and not store._sprite_slots)
        run Jump("date_haruna_ch3_9")
        advance until screen "choice" timeout 30.0
        click "We'll be the first to return"
        advance until "The chance of getting home" timeout 20.0
        assert eval (store._fx_bg_name == "ha_zero" and not store._sprite_slots)
        run Jump("ch5_8_r2_kirche")
        advance until screen "choice" timeout 40.0
        click "I really meant it…"
        advance until "It is a relief that it worked out" timeout 30.0
        assert eval (store._fx_bg_name == "room_table_night" and len(store._sprite_slots) == 1)
        run Jump("ch5_8_r2_kirche")
        advance until screen "choice" timeout 40.0
        click "It was only a play!"
        advance until "It is a relief that it worked out" timeout 30.0
        assert eval (store._fx_bg_name == "room_table_night" and len(store._sprite_slots) == 1)
        run Jump("ch5_8_r2_kirche")
        advance until screen "choice" timeout 40.0
        click "Laugh it off"
        advance until "It is a relief that it worked out" timeout 30.0
        assert eval (store._fx_bg_name == "room_table_night" and len(store._sprite_slots) == 1)
        run Jump("ch5_8_r3_tabitha")
        advance until screen "choice" timeout 40.0
        click "Maybe I really meant it?"
        advance until "It is a relief that it worked out" timeout 30.0
        assert eval (store._fx_bg_name == "room_table_night" and len(store._sprite_slots) == 1)
        run Jump("ch5_8_r3_tabitha")
        advance until screen "choice" timeout 40.0
        click "It was only a play!"
        advance until "It is a relief that it worked out" timeout 30.0
        assert eval (store._fx_bg_name == "room_table_night" and len(store._sprite_slots) == 1)
        run Jump("ch5_8_r3_tabitha")
        advance until screen "choice" timeout 40.0
        click "Dodge the question"
        advance until "It is a relief that it worked out" timeout 30.0
        assert eval (store._fx_bg_name == "room_table_night" and len(store._sprite_slots) == 1)
        run Jump("ch5_9_r6_haruna")
        advance until screen "choice" timeout 40.0
        click "I really meant it."
        advance until "It is a relief that it worked out" timeout 30.0
        assert eval (store._fx_bg_name == "room_table_night" and len(store._sprite_slots) == 1)
        run Jump("ch5_9_r6_haruna")
        advance until screen "choice" timeout 40.0
        click "Of course I was acting!"
        advance until "It is a relief that it worked out" timeout 30.0
        assert eval (store._fx_bg_name == "room_table_night" and len(store._sprite_slots) == 1)
        run Jump("ch5_9_r6_haruna")
        advance until screen "choice" timeout 40.0
        click "Laugh it off"
        advance until "It is a relief that it worked out" timeout 30.0
        assert eval (store._fx_bg_name == "room_table_night" and len(store._sprite_slots) == 1)
        run Jump("ch5_9_r5_henrietta")
        advance until screen "choice" timeout 40.0
        click "I really meant it."
        advance until "It is a relief that it worked out" timeout 30.0
        assert eval (store._fx_bg_name == "room_table_night" and len(store._sprite_slots) == 1)
        run Jump("ch5_9_r5_henrietta")
        advance until screen "choice" timeout 40.0
        click "I'm sorry."
        advance until "It is a relief that it worked out" timeout 30.0
        assert eval (store._fx_bg_name == "room_table_night" and len(store._sprite_slots) == 1)
        run Jump("ch5_9_r5_henrietta")
        advance until screen "choice" timeout 40.0
        click "Dodge the question"
        advance until "It is a relief that it worked out" timeout 30.0
        assert eval (store._fx_bg_name == "room_table_night" and len(store._sprite_slots) == 1)

init python:
    def qa_exit_tick():
        import time
        stamp = int((time.perf_counter() - store.qa_exit_start) * 1000)
        if stamp < 5500 and stamp // 200 != store.qa_exit_last:
            store.qa_exit_last = stamp // 200
            qa_art_capture("exit_%05d" % stamp)
