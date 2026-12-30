testsuite qa_ps2_audio:
    testcase routes:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        run Jump("ch14_4_scene_1490")
        pause 2.5
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t27)
        $ qa_art_capture("bgm_1490")
        run Jump("ch14_4_scene_1491")
        pause 2.5
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t27)
        $ qa_art_capture("bgm_1491")
        run Jump("ch14_4_scene_1492")
        pause 2.5
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t27)
        $ qa_art_capture("bgm_1492")
        run Jump("ch2_8_kirche_1053")
        advance until "Come on, Darling! Hurry up and get here!" timeout 30.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0045.ogg")
        $ qa_art_capture("se1_1053")
        run Jump("date_siesta_ch4_2")
        skip until screen "choice" timeout 30.0
        click "Tell her it's a dangerous mission."
        advance until "You're right!" timeout 30.0
        assert eval (store._fx_bg_name == "kitchen")
        assert eval (renpy.music.get_playing(channel="se1") == store.audio.sfx_0044)
        $ qa_art_capture("se1_1351")
        run Jump("date_louise_ch18_4")
        advance until "No way" timeout 30.0
        assert eval (renpy.music.get_playing(channel="se1") == store.audio.sfx_0042)
        $ qa_art_capture("se1_1199")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch8_3_425")
        advance until "And yet I have. I know you give orders" timeout 60.0
        assert eval (store._last_voice_play == "audio/voices/ch8_h_077_full.ogg")
        advance until "I simply use magic to block that sound." timeout 15.0
        assert eval (store._last_voice_play == "audio/voices/ch8_h_078_full.ogg")
        run Jump("ch17_1_scene_675")
        advance until "A map of the capital" timeout 30.0
        advance until "Yes." timeout 10.0
        assert eval (store._last_voice_play == "audio/voices/ch17_soldier_002.ogg")
        run Jump("ch10_1455")
        advance until "We managed to find it" timeout 30.0
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t31)
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch4_3")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0036.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch4_4_247")
        advance until "As far as the eye can see" timeout 30.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0037.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch6_2")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0037.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch6_2_s365")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0043.ogg")
        run Jump("ch6_2_s369")
        advance until "We set out for a morning walk" timeout 30.0
        assert eval (renpy.music.get_playing(channel="se1") is None)
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch6_s1429")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0037.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch6_s1444")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0037.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch10_1459")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0044.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch11_4_scene_500")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0037.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch13_2_scene_1480")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0037.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch14_2_scene_1486")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0037.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch22_1_scene_812")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0039.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch25_2_scene_927")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0037.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch25_4_scene_1518")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0037.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch3_5_1337")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0044.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("kitchen_ch2_4")
        pause 2.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0044.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("date_tabitha_ch2_7")
        advance until "as lively as ever" timeout 30.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0037.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch6_3_s1164")
        advance until "Is something the matter?" timeout 30.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0037.ogg")
        $ renpy.music.stop(channel="se1", fadeout=0)
        run Jump("ch12_3_scene_539")
        advance until "I can never relax in a castle." timeout 30.0
        assert eval (renpy.music.get_playing(channel="se1") == "audio/sfx/sfx_0037.ogg")
        advance until "a ponytail" timeout 30.0
        assert eval (renpy.music.get_playing(channel="se1") is None)

        run Jump("qa_channel_wait")
        pause 2.0
        assert eval (0.4 < store.qa_wait_elapsed < 1.0)
        assert eval (renpy.music.get_playing(channel="se1") == store.audio.sfx_0044)

label qa_channel_wait:
    $ ps2_ambience(audio.sfx_0044)
    play sound sfx_0082
    $ qa_wait_start = __import__("time").monotonic()
    $ ps2_wait_se0()
    $ qa_wait_elapsed = __import__("time").monotonic() - qa_wait_start
    $ print("PS2 wait elapsed", qa_wait_elapsed)
    "Wait complete"
    stop se1
    return
