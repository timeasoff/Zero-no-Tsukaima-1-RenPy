# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 28.
testsuite qa_i18n_dialog_japanese_ch28:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/28/script-ch28.rpy:209 ……。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_999")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0001:
        description "chapters/28/script-ch28.rpy:221 ……。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_999")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0002:
        description "chapters/28/script-ch28.rpy:230 駄目。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_999")
        advance until "駄目。" timeout 60.0
        assert "駄目。"
    testcase d_0003:
        description "chapters/28/script-ch28.rpy:321 え？なんのこと？"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1001")
        advance until "え？なんのこと？" timeout 60.0
        assert "え？なんのこと？"
    testcase d_0004:
        description "chapters/28/script-ch28.rpy:341 ……。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1002")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0005:
        description "chapters/28/script-ch28.rpy:351 ……。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1002")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0006:
        description "chapters/28/script-ch28.rpy:369 ……。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1003")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0007:
        description "chapters/28/script-ch28.rpy:373 ……。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1003")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0008:
        description "chapters/28/script-ch28.rpy:386 何か言った？"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1003")
        advance until "何か言った？" timeout 60.0
        assert "何か言った？"
    testcase d_0009:
        description "chapters/28/script-ch28.rpy:390 ……。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1003")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0010:
        description "chapters/28/script-ch28.rpy:419 ……。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1003")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0011:
        description "chapters/28/script-ch28.rpy:523 ……。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1003")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0012:
        description "chapters/28/script-ch28.rpy:591 ……。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1004")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0013:
        description "chapters/28/script-ch28.rpy:659 駄目。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1006")
        advance until "駄目。" timeout 60.0
        assert "駄目。"
    testcase d_0014:
        description "chapters/28/script-ch28.rpy:689 ……。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1006")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0015:
        description "chapters/28/script-ch28.rpy:718 ……。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1007")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0016:
        description "chapters/28/script-ch28.rpy:728 おいしい?"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1007")
        advance until "おいしい?" timeout 60.0
        assert "おいしい?"
    testcase d_0017:
        description "chapters/28/script-ch28.rpy:752 シエスタ。"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1007")
        advance until "シエスタ。" timeout 60.0
        assert "シエスタ。"
    testcase d_0018:
        description "chapters/28/script-ch28_1.rpy:218 へ?"
        $ qa_reset_state()
        run Jump("ch28_2_scene_1008")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0019:
        description "chapters/28/script-ch28_1.rpy:335 駄目。"
        $ qa_reset_state()
        run Jump("ch28_2_scene_1008")
        advance until "駄目。" timeout 60.0
        assert "駄目。"
    testcase d_0020:
        description "chapters/28/script-ch28_1.rpy:384 ……。"
        $ qa_reset_state()
        run Jump("ch28_2_scene_1008")
        advance until "……。" timeout 60.0
        assert "……。"
