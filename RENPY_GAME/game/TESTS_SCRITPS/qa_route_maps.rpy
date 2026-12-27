testsuite qa_route_maps:
    testcase returns:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        run Jump("ch13_1_map563")
        advance until screen "sprite_choice_screen" timeout 35.0
        pause 0.6
        $ qa_art_capture("ch13_1_map563")
        click "In front of the castle"
        advance until screen "sprite_choice_screen" timeout 60.0
        assert eval (store.ch13_1_map563_seen == {"ch13_2_scene_1469"})
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 3)
        run Jump("ch14_1_map588")
        advance until screen "sprite_choice_screen" timeout 35.0
        pause 0.6
        $ qa_art_capture("ch14_1_map588")
        click "In front of the castle"
        advance until screen "sprite_choice_screen" timeout 60.0
        assert eval (store.ch14_1_map588_seen == {"ch14_2_scene_1485"})
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 3)
        run Jump("ch14_3_map599")
        advance until screen "sprite_choice_screen" timeout 35.0
        pause 0.6
        $ qa_art_capture("ch14_3_map599")
        click "Corridor"
        advance until screen "sprite_choice_screen" timeout 60.0
        assert eval (store.ch14_3_map599_seen == {"ch14_4_scene_1489"})
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 3)
        run Jump("ch21_3_map795")
        advance until screen "sprite_choice_screen" timeout 35.0
        pause 0.6
        $ qa_art_capture("ch21_3_map795")
        click "Tabitha's room"
        advance until screen "choice" timeout 60.0
        click "Tease her"
        advance until screen "sprite_choice_screen" timeout 60.0
        assert eval (store.ch21_3_map795_seen == {"ch21_4_scene_1493"})
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 3)
        run Jump("ch25_2_map922")
        advance until screen "sprite_choice_screen" timeout 35.0
        pause 0.6
        $ qa_art_capture("ch25_2_map922")
        click "Theater"
        advance until screen "choice" timeout 60.0
        click "It was a good break"
        advance until screen "sprite_choice_screen" timeout 60.0
        assert eval (store.ch25_2_map922_seen == {"ch25_4_scene_1513"})
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 3)
        run Jump("ch3_map178")
        advance until screen "sprite_choice_screen" timeout 35.0
        pause 0.6
        $ qa_art_capture("ch3_map178")
        click "Louise's room"
        advance until screen "choice" timeout 60.0
        click "Was it because Haruna took over your room?"
        advance until screen "sprite_choice_screen" timeout 60.0
        assert eval (store.ch3_map178_seen == {"ch3_5_1322"})
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 3)
        run Jump("ch11_map483")
        advance until screen "sprite_choice_screen" timeout 35.0
        pause 0.6
        $ qa_art_capture("ch11_map483")
        click "Main street"
        advance until screen "choice" timeout 60.0
        click "I'm being chased by the bomber."
        advance until screen "sprite_choice_screen" timeout 60.0
        assert eval (store.ch11_map483_seen == {"ch11_x_1895"})
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 3)
