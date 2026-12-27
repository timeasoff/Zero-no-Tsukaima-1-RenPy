testsuite qa_ps2_titles:
    testcase chapters:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        run Jump("ch2")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_02")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch3")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_03")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch4")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_04")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch5")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_05")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch6")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_06")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch7")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_07")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch8")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_08")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch9")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_09")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch10")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_10")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch11")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_11")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch12")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_12")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch13")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_13")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch14")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_14")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch15")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_15")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch16")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_16")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch17")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_17")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch18")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_18")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch19")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_19")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch20")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_20")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch21")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_21")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch22")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_22")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch23")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_23")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch24")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_24")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch25")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_25")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch26")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_26")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch27")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_27")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch28")
        advance until screen "chapter_title_overlay" timeout 35.0
        pause 0.3
        assert eval (store._fx_bg_name == "overlay" and not store._sprite_slots)
        $ qa_art_capture("title_28")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch1_2")
        advance until screen "chapter_title_overlay" timeout 10.0
        pause 0.3
        $ qa_art_capture("location_20")
        assert eval (renpy.get_screen("chapter_title_overlay").scope["title_text"] == "Tristain Academy of Magic")
        advance until not screen "chapter_title_overlay" timeout 10.0
        run Jump("ch4_4_247")
        advance until screen "chapter_title_overlay" timeout 10.0
        pause 0.3
        $ qa_art_capture("location_247")
        assert eval (renpy.get_screen("chapter_title_overlay").scope["title_text"] == "Tristania")
        advance until not screen "chapter_title_overlay" timeout 10.0
