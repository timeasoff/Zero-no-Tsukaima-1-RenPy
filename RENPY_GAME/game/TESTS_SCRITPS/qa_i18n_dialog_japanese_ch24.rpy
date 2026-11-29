# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 24.
testsuite qa_i18n_dialog_japanese_ch24:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/24/script-ch24.rpy:284 何か言ったかい？"
        $ qa_reset_state()
        run Jump("ch24_1_scene_895")
        advance until "何か言ったかい？" timeout 60.0
        assert "何か言ったかい？"
    testcase d_0001:
        description "chapters/24/script-ch24.rpy:465 ……えっ？"
        $ qa_reset_state()
        run Jump("ch24_1_scene_898")
        advance until "……えっ？" timeout 60.0
        assert "……えっ？"
    testcase d_0002:
        description "chapters/24/script-ch24.rpy:722 えっ!?"
        $ qa_reset_state()
        run Jump("ch24_1_scene_899")
        advance until "えっ!?" timeout 60.0
        assert "えっ!?"
