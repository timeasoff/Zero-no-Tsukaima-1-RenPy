# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 15.
testsuite qa_i18n_dialog_japanese_ch15:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/15/script-ch15_1.rpy:208 ？？？"
        $ qa_reset_state()
        run Jump("ch15_1_scene_622")
        advance until "？？？" timeout 60.0
        assert "？？？"
    testcase d_0001:
        description "chapters/15/script-ch15_1.rpy:303 ……。"
        $ qa_reset_state()
        run Jump("ch15_1_scene_623")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0002:
        description "chapters/15/script-ch15_1.rpy:792 ……。"
        $ qa_reset_state()
        run Jump("ch15_1_scene_630")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0003:
        description "chapters/15/script-ch15_2.rpy:265 いいっ！？"
        $ qa_reset_state()
        run Jump("ch15_2_scene_635")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0004:
        description "chapters/15/script-ch15_2.rpy:334 ......そう。"
        $ qa_reset_state()
        run Jump("ch15_2_scene_635")
        advance until "......そう。" timeout 60.0
        assert "......そう。"
    testcase d_0005:
        description "chapters/15/script-ch15_2.rpy:377 はい。"
        $ qa_reset_state()
        run Jump("ch15_2_scene_636")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0006:
        description "chapters/15/script-ch15_2.rpy:411 ……。"
        $ qa_reset_state()
        run Jump("ch15_2_scene_636")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0007:
        description "chapters/15/script-ch15_2.rpy:620 いいっ！？"
        $ qa_reset_state()
        run Jump("ch15_2_scene_640")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0008:
        description "chapters/15/script-ch15_2.rpy:646 ……。"
        $ qa_reset_state()
        run Jump("ch15_2_scene_640")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0009:
        description "chapters/15/script-ch15_2.rpy:717 ……。"
        $ qa_reset_state()
        run Jump("ch15_2_scene_641")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0010:
        description "chapters/15/script-ch15_2.rpy:770 うー。"
        $ qa_reset_state()
        run Jump("ch15_2_scene_641")
        advance until "うー。" timeout 60.0
        assert "うー。"
    testcase d_0011:
        description "chapters/15/script-ch15_3.rpy:311 ホント?"
        $ qa_reset_state()
        run Jump("ch15_3_scene_649")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0012:
        description "chapters/15/script-ch15_3.rpy:401 ……。"
        $ qa_reset_state()
        run Jump("ch15_3_scene_651")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0013:
        description "chapters/15/script-ch15_3.rpy:405 ……。"
        $ qa_reset_state()
        run Jump("ch15_3_scene_651")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0014:
        description "chapters/15/script-ch15_3.rpy:482 ……。"
        $ qa_reset_state()
        run Jump("ch15_3_scene_652")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0015:
        description "chapters/15/script-ch15_3.rpy:616 いいっ！？"
        $ qa_reset_state()
        run Jump("ch15_3_scene_653")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0016:
        description "chapters/15/script-ch15_4.rpy:94 うわっ！"
        $ qa_reset_state()
        run Jump("ch15_4_scene_654")
        advance until "うわっ！" timeout 60.0
        assert "うわっ！"
    testcase d_0017:
        description "chapters/15/script-ch15_4.rpy:134 ……。"
        $ qa_reset_state()
        run Jump("ch15_4_scene_654")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0018:
        description "chapters/15/script-ch15_4.rpy:380 なによ。"
        $ qa_reset_state()
        run Jump("ch15_4_scene_657")
        advance until "なによ。" timeout 60.0
        assert "なによ。"
    testcase d_0019:
        description "chapters/15/script-ch15_4.rpy:482 うん。そうだね。"
        $ qa_reset_state()
        run Jump("ch15_4_scene_659")
        advance until "うん。そうだね。" timeout 60.0
        assert "うん。そうだね。"
    testcase d_0020:
        description "chapters/15/script-ch15_4.rpy:492 んっ……。"
        $ qa_reset_state()
        run Jump("ch15_4_scene_659")
        advance until "んっ……。" timeout 60.0
        assert "んっ……。"
