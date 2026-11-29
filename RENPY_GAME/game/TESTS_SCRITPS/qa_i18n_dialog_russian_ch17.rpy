# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 17.
testsuite qa_i18n_dialog_russian_ch17:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/17/script-ch17_1.rpy:167 …"
        $ qa_reset_state()
        run Jump("ch17_1_scene_673")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0001:
        description "chapters/17/script-ch17_1.rpy:186 Сайто!"
        $ qa_reset_state()
        run Jump("ch17_1_scene_674")
        advance until "Сайто!" timeout 60.0
        assert "Сайто!"
    testcase d_0002:
        description "chapters/17/script-ch17_1.rpy:331 …"
        $ qa_reset_state()
        run Jump("ch17_1_scene_674")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0003:
        description "chapters/17/script-ch17_1.rpy:490 …"
        $ qa_reset_state()
        run Jump("ch17_1_scene_675")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0004:
        description "chapters/17/script-ch17_1.rpy:524 …"
        $ qa_reset_state()
        run Jump("ch17_1_scene_675")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0005:
        description "chapters/17/script-ch17_1.rpy:540 Да."
        $ qa_reset_state()
        run Jump("ch17_1_scene_675")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0006:
        description "chapters/17/script-ch17_1.rpy:591 Ты…"
        $ qa_reset_state()
        run Jump("ch17_1_scene_675")
        advance until "Ты…" timeout 60.0
        assert "Ты…"
    testcase d_0007:
        description "chapters/17/script-ch17_1.rpy:611 …"
        $ qa_reset_state()
        run Jump("ch17_1_scene_675")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0008:
        description "chapters/17/script-ch17_1.rpy:928 …"
        $ qa_reset_state()
        run Jump("ch17_1_scene_680")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0009:
        description "chapters/17/script-ch17_2.rpy:56 Да."
        $ qa_reset_state()
        run Jump("ch17_2_scene_685")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0010:
        description "chapters/17/script-ch17_2.rpy:103 …"
        $ qa_reset_state()
        run Jump("ch17_2_scene_685")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0011:
        description "chapters/17/script-ch17_2.rpy:240 …"
        $ qa_reset_state()
        run Jump("ch17_2_scene_689")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0012:
        description "chapters/17/script-ch17_2.rpy:293 …?"
        $ qa_reset_state()
        run Jump("ch17_2_scene_689")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0013:
        description "chapters/17/script-ch17_2.rpy:358 Луиза?"
        $ qa_reset_state()
        run Jump("ch17_2_scene_690")
        advance until "Луиза?" timeout 60.0
        assert "Луиза?"
    testcase d_0014:
        description "chapters/17/script-ch17_2.rpy:388 Что?"
        $ qa_reset_state()
        run Jump("ch17_2_scene_690")
        advance until "Что?" timeout 60.0
        assert "Что?"
    testcase d_0015:
        description "chapters/17/script-ch17_2.rpy:535 Луиза…"
        $ qa_reset_state()
        run Jump("ch17_2_scene_694")
        advance until "Луиза…" timeout 60.0
        assert "Луиза…"
    testcase d_0016:
        description "chapters/17/script-ch17_2.rpy:557 …"
        $ qa_reset_state()
        run Jump("ch17_2_scene_694")
        advance until "…" timeout 60.0
        assert "…"
