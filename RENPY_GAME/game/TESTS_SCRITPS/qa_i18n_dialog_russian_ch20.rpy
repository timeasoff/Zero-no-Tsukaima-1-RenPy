# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 20.
testsuite qa_i18n_dialog_russian_ch20:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/20/script-ch20.rpy:713 Что такое?"
        $ qa_reset_state()
        run Jump("ch20_scene_770")
        advance until "Что такое?" timeout 60.0
        assert "Что такое?"
    testcase d_0001:
        description "chapters/20/script-ch20.rpy:745 …"
        $ qa_reset_state()
        run Jump("ch20_scene_770")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0002:
        description "chapters/20/script-ch20.rpy:749 Сайто…"
        $ qa_reset_state()
        run Jump("ch20_scene_770")
        advance until "Сайто…" timeout 60.0
        assert "Сайто…"
    testcase d_0003:
        description "chapters/20/script-ch20.rpy:754 А?"
        $ qa_reset_state()
        run Jump("ch20_scene_770")
        advance until "А?" timeout 60.0
        assert "А?"
