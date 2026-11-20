# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 16.
testsuite qa_i18n_dialog_japanese_ch16:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/16/script-ch16_1.rpy:172 んっ……。"
        $ qa_reset_state()
        run Jump("ch16_1_scene_660")
        advance until "んっ……。" timeout 60.0
        assert "んっ……。"
    testcase d_0001:
        description "chapters/16/script-ch16_1.rpy:202 ……。"
        $ qa_reset_state()
        run Jump("ch16_1_scene_660")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0002:
        description "chapters/16/script-ch16_1.rpy:580 キュルケ！"
        $ qa_reset_state()
        run Jump("ch16_1_scene_665")
        advance until "キュルケ！" timeout 60.0
        assert "キュルケ！"
    testcase d_0003:
        description "chapters/16/script-ch16_1.rpy:604 ……。"
        $ qa_reset_state()
        run Jump("ch16_1_scene_665")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0004:
        description "chapters/16/script-ch16_1.rpy:646 ……。"
        $ qa_reset_state()
        run Jump("ch16_1_scene_665")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0005:
        description "chapters/16/script-ch16_1.rpy:658 な……！"
        $ qa_reset_state()
        run Jump("ch16_1_scene_665")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0006:
        description "chapters/16/script-ch16_1.rpy:662 ……。"
        $ qa_reset_state()
        run Jump("ch16_1_scene_665")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0007:
        description "chapters/16/script-ch16_1.rpy:750 ……。"
        $ qa_reset_state()
        run Jump("ch16_1_scene_665")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0008:
        description "chapters/16/script-ch16_1.rpy:875 へ?"
        $ qa_reset_state()
        run Jump("ch16_1_scene_669")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0009:
        description "chapters/16/script-ch16_1.rpy:883 ……えっ？"
        $ qa_reset_state()
        run Jump("ch16_1_scene_669")
        advance until "……えっ？" timeout 60.0
        assert "……えっ？"
    testcase d_0010:
        description "chapters/16/script-ch16_1.rpy:899 えっ!?"
        $ qa_reset_state()
        run Jump("ch16_1_scene_669")
        advance until "えっ!?" timeout 60.0
        assert "えっ!?"
