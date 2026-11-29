# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 23.
testsuite qa_i18n_dialog_japanese_ch23:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/23/script-ch23.rpy:37 ……。"
        $ qa_reset_state()
        run Jump("ch23_1_scene_849")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0001:
        description "chapters/23/script-ch23.rpy:41 サイト！"
        $ qa_reset_state()
        run Jump("ch23_1_scene_849")
        advance until "サイト！" timeout 60.0
        assert "サイト！"
    testcase d_0002:
        description "chapters/23/script-ch23.rpy:58 ……！？"
        $ qa_reset_state()
        run Jump("ch23_1_scene_849")
        advance until "……！？" timeout 60.0
        assert "……！？"
    testcase d_0003:
        description "chapters/23/script-ch23.rpy:108 ……えっ？"
        $ qa_reset_state()
        run Jump("ch23_1_scene_850")
        advance until "……えっ？" timeout 60.0
        assert "……えっ？"
    testcase d_0004:
        description "chapters/23/script-ch23.rpy:200 なんでっ！？"
        $ qa_reset_state()
        run Jump("ch23_1_scene_853")
        advance until "なんでっ！？" timeout 60.0
        assert "なんでっ！？"
    testcase d_0005:
        description "chapters/23/script-ch23.rpy:246 サイトさんっ。"
        $ qa_reset_state()
        run Jump("ch23_1_scene_854")
        advance until "サイトさんっ。" timeout 60.0
        assert "サイトさんっ。"
    testcase d_0006:
        description "chapters/23/script-ch23.rpy:306 シエスタ……。"
        $ qa_reset_state()
        run Jump("ch23_1_scene_854")
        advance until "シエスタ……。" timeout 60.0
        assert "シエスタ……。"
    testcase d_0007:
        description "chapters/23/script-ch23.rpy:349 えっ……？"
        $ qa_reset_state()
        run Jump("ch23_1_scene_855")
        advance until "えっ……？" timeout 60.0
        assert "えっ……？"
    testcase d_0008:
        description "chapters/23/script-ch23.rpy:501 ああ、分かってるって。"
        $ qa_reset_state()
        run Jump("ch23_1_scene_861")
        advance until "ああ、分かってるって。" timeout 60.0
        assert "ああ、分かってるって。"
    testcase d_0009:
        description "chapters/23/script-ch23.rpy:609 ……はあっ！？"
        $ qa_reset_state()
        run Jump("ch23_1_scene_864")
        advance until "……はあっ！？" timeout 60.0
        assert "……はあっ！？"
    testcase d_0010:
        description "chapters/23/script-ch23.rpy:616 んっ……。"
        $ qa_reset_state()
        run Jump("ch23_1_scene_864")
        advance until "んっ……。" timeout 60.0
        assert "んっ……。"
    testcase d_0011:
        description "chapters/23/script-ch23.rpy:624 ……。"
        $ qa_reset_state()
        run Jump("ch23_1_scene_864")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0012:
        description "chapters/23/script-ch23.rpy:836 サイトさんっ！！"
        $ qa_reset_state()
        run Jump("ch23_1_scene_867")
        advance until "サイトさんっ！！" timeout 60.0
        assert "サイトさんっ！！"
    testcase d_0013:
        description "chapters/23/script-ch23_2.rpy:41 分かったわ。"
        $ qa_reset_state()
        run Jump("ch23_2_scene_868")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0014:
        description "chapters/23/script-ch23_2.rpy:56 ん?"
        $ qa_reset_state()
        run Jump("ch23_2_scene_868")
        advance until "ん?" timeout 60.0
        assert "ん?"
    testcase d_0015:
        description "chapters/23/script-ch23_2.rpy:380 ……。"
        $ qa_reset_state()
        run Jump("ch23_2_scene_873")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0016:
        description "chapters/23/script-ch23_2.rpy:490 分かったわ。"
        $ qa_reset_state()
        run Jump("ch23_2_scene_873")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0017:
        description "chapters/23/script-ch23_2.rpy:560 ……。"
        $ qa_reset_state()
        run Jump("ch23_2_scene_874")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0018:
        description "chapters/23/script-ch23_2.rpy:609 うーん……。"
        $ qa_reset_state()
        run Jump("ch23_2_scene_876")
        advance until "うーん……。" timeout 60.0
        assert "うーん……。"
    testcase d_0019:
        description "chapters/23/script-ch23_2.rpy:631 サイト！"
        $ qa_reset_state()
        run Jump("ch23_2_scene_877")
        advance until "サイト！" timeout 60.0
        assert "サイト！"
    testcase d_0020:
        description "chapters/23/script-ch23_3.rpy:141 なによ、それ。"
        $ qa_reset_state()
        run Jump("ch23_3_scene_882")
        advance until "なによ、それ。" timeout 60.0
        assert "なによ、それ。"
    testcase d_0021:
        description "chapters/23/script-ch23_3.rpy:220 分かったわ。"
        $ qa_reset_state()
        run Jump("ch23_3_scene_884")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0022:
        description "chapters/23/script-ch23_3.rpy:268 どわああっ!!"
        $ qa_reset_state()
        run Jump("ch23_3_scene_884")
        advance until "どわああっ!!" timeout 60.0
        assert "どわああっ!!"
    testcase d_0023:
        description "chapters/23/script-ch23_3.rpy:449 なによ。"
        $ qa_reset_state()
        run Jump("ch23_3_scene_885")
        advance until "なによ。" timeout 60.0
        assert "なによ。"
    testcase d_0024:
        description "chapters/23/script-ch23_3.rpy:541 はい、分かりました。"
        $ qa_reset_state()
        run Jump("ch23_3_scene_888")
        advance until "はい、分かりました。" timeout 60.0
        assert "はい、分かりました。"
    testcase d_0025:
        description "chapters/23/script-ch23_3.rpy:607 ……。"
        $ qa_reset_state()
        run Jump("ch23_3_scene_889")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0026:
        description "chapters/23/script-ch23_3.rpy:818 たぶん。"
        $ qa_reset_state()
        run Jump("ch23_3_scene_892")
        advance until "たぶん。" timeout 60.0
        assert "たぶん。"
