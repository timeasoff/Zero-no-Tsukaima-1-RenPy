# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 24.
testsuite qa_i18n_dialog_russian_ch24:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/24/script-ch24.rpy:284 Что-то говорил?"
        $ qa_reset_state()
        run Jump("ch24_1_scene_895")
        advance until "Что-то говорил?" timeout 60.0
        assert "Что-то говорил?"
    testcase d_0001:
        description "chapters/24/script-ch24.rpy:465 …А?"
        $ qa_reset_state()
        run Jump("ch24_1_scene_898")
        advance until "…А?" timeout 60.0
        assert "…А?"
    testcase d_0002:
        description "chapters/24/script-ch24.rpy:722 Э-э!?"
        $ qa_reset_state()
        run Jump("ch24_1_scene_899")
        advance until "Э-э!?" timeout 60.0
        assert "Э-э!?"
