# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 13.
testsuite qa_i18n_dialog_japanese_ch13:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/13/script-ch13_1.rpy:78 ただいまー。"
        $ qa_reset_state()
        run Jump("ch13_1_scene_549")
        advance until "ただいまー。" timeout 60.0
        assert "ただいまー。"
    testcase d_0001:
        description "chapters/13/script-ch13_1.rpy:148 いいっ！？"
        $ qa_reset_state()
        run Jump("ch13_1_scene_549")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0002:
        description "chapters/13/script-ch13_1.rpy:179 な……！"
        $ qa_reset_state()
        run Jump("ch13_1_scene_549")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0003:
        description "chapters/13/script-ch13_1.rpy:417 ……。"
        $ qa_reset_state()
        run Jump("ch13_1_scene_553")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0004:
        description "chapters/13/script-ch13_1.rpy:436 ……。"
        $ qa_reset_state()
        run Jump("ch13_1_scene_553")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0005:
        description "chapters/13/script-ch13_1.rpy:511 へ?"
        $ qa_reset_state()
        run Jump("ch13_1_scene_555")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0006:
        description "chapters/13/script-ch13_1.rpy:902 分かったわ。"
        $ qa_reset_state()
        run Jump("ch13_1_scene_563")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0007:
        description "chapters/13/script-ch13_2.rpy:96 ……。"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1469")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0008:
        description "chapters/13/script-ch13_2.rpy:177 ……。"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1471")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0009:
        description "chapters/13/script-ch13_2.rpy:231 へ?"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1472")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0010:
        description "chapters/13/script-ch13_2.rpy:306 な……！"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1473")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0011:
        description "chapters/13/script-ch13_2.rpy:321 な……！"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1473")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0012:
        description "chapters/13/script-ch13_2.rpy:342 ホント?"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1474")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0013:
        description "chapters/13/script-ch13_2.rpy:375 うわっ！"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1475")
        advance until "うわっ！" timeout 60.0
        assert "うわっ！"
    testcase d_0014:
        description "chapters/13/script-ch13_2.rpy:403 そういうもん?"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1475")
        advance until "そういうもん?" timeout 60.0
        assert "そういうもん?"
    testcase d_0015:
        description "chapters/13/script-ch13_2.rpy:611 そうなんだ......。"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1481")
        advance until "そうなんだ......。" timeout 60.0
        assert "そうなんだ......。"
    testcase d_0016:
        description "chapters/13/script-ch13_3.rpy:184 ？？？"
        $ qa_reset_state()
        run Jump("ch13_3_scene_571")
        advance until "？？？" timeout 60.0
        assert "？？？"
    testcase d_0017:
        description "chapters/13/script-ch13_3.rpy:215 ……。"
        $ qa_reset_state()
        run Jump("ch13_3_scene_572")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0018:
        description "chapters/13/script-ch13_3.rpy:239 な……！"
        $ qa_reset_state()
        run Jump("ch13_3_scene_572")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0019:
        description "chapters/13/script-ch13_3.rpy:277 そう、そう。"
        $ qa_reset_state()
        run Jump("ch13_3_scene_572")
        advance until "そう、そう。" timeout 60.0
        assert "そう、そう。"
    testcase d_0020:
        description "chapters/13/script-ch13_3.rpy:324 ……。"
        $ qa_reset_state()
        run Jump("ch13_3_scene_573")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0021:
        description "chapters/13/script-ch13_4.rpy:53 へ?"
        $ qa_reset_state()
        run Jump("ch13_4_scene_1184")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0022:
        description "chapters/13/script-ch13_4.rpy:102 へえ。"
        $ qa_reset_state()
        run Jump("ch13_4_scene_1184")
        advance until "へえ。" timeout 60.0
        assert "へえ。"
    testcase d_0023:
        description "chapters/13/script-ch13_4.rpy:192 ホント?"
        $ qa_reset_state()
        run Jump("ch13_4_scene_1184")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0024:
        description "chapters/13/script-ch13_4.rpy:425 ……。"
        $ qa_reset_state()
        run Jump("ch13_4_scene_1187")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0025:
        description "chapters/13/script-ch13_4.rpy:451 分からない"
        $ qa_reset_state()
        run Jump("ch13_4_scene_1187")
        advance until "分からない" timeout 60.0
        assert "分からない"
