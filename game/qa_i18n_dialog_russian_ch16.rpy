# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 16.
testsuite qa_i18n_dialog_russian_ch16:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/16/script-ch16_1.rpy:172 Мм…"
        $ qa_reset_state()
        run Jump("ch16_1_scene_660")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0001:
        description "chapters/16/script-ch16_1.rpy:202 …"
        $ qa_reset_state()
        run Jump("ch16_1_scene_660")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0002:
        description "chapters/16/script-ch16_1.rpy:580 Кирхе!"
        $ qa_reset_state()
        run Jump("ch16_1_scene_665")
        advance until "Кирхе!" timeout 60.0
        assert "Кирхе!"
    testcase d_0003:
        description "chapters/16/script-ch16_1.rpy:604 …"
        $ qa_reset_state()
        run Jump("ch16_1_scene_665")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0004:
        description "chapters/16/script-ch16_1.rpy:646 …"
        $ qa_reset_state()
        run Jump("ch16_1_scene_665")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0005:
        description "chapters/16/script-ch16_1.rpy:658 Ха?"
        $ qa_reset_state()
        run Jump("ch16_1_scene_665")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0006:
        description "chapters/16/script-ch16_1.rpy:662 …"
        $ qa_reset_state()
        run Jump("ch16_1_scene_665")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0007:
        description "chapters/16/script-ch16_1.rpy:750 …"
        $ qa_reset_state()
        run Jump("ch16_1_scene_665")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0008:
        description "chapters/16/script-ch16_1.rpy:875 Э?"
        $ qa_reset_state()
        run Jump("ch16_1_scene_669")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0009:
        description "chapters/16/script-ch16_1.rpy:883 …А?"
        $ qa_reset_state()
        run Jump("ch16_1_scene_669")
        advance until "…А?" timeout 60.0
        assert "…А?"
    testcase d_0010:
        description "chapters/16/script-ch16_1.rpy:899 Э-э!?"
        $ qa_reset_state()
        run Jump("ch16_1_scene_669")
        advance until "Э-э!?" timeout 60.0
        assert "Э-э!?"
