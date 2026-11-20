# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 27.
testsuite qa_i18n_dialog_russian_ch27:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/27/script-ch27.rpy:107 …"
        $ qa_reset_state()
        run Jump("ch27_1_scene_972")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0001:
        description "chapters/27/script-ch27.rpy:184 …"
        $ qa_reset_state()
        run Jump("ch27_1_scene_972")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0002:
        description "chapters/27/script-ch27.rpy:298 …"
        $ qa_reset_state()
        run Jump("ch27_1_scene_974")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0003:
        description "chapters/27/script-ch27.rpy:303 …"
        $ qa_reset_state()
        run Jump("ch27_1_scene_974")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0004:
        description "chapters/27/script-ch27.rpy:450 Кирхе!"
        $ qa_reset_state()
        run Jump("ch27_1_scene_976")
        advance until "Кирхе!" timeout 60.0
        assert "Кирхе!"
    testcase d_0005:
        description "chapters/27/script-ch27.rpy:472 …"
        $ qa_reset_state()
        run Jump("ch27_1_scene_976")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0006:
        description "chapters/27/script-ch27.rpy:508 …"
        $ qa_reset_state()
        run Jump("ch27_1_scene_977")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0007:
        description "chapters/27/script-ch27.rpy:606 …"
        $ qa_reset_state()
        run Jump("ch27_1_scene_979")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0008:
        description "chapters/27/script-ch27.rpy:660 …"
        $ qa_reset_state()
        run Jump("ch27_1_scene_980")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0009:
        description "chapters/27/script-ch27.rpy:692 …"
        $ qa_reset_state()
        run Jump("ch27_1_scene_980")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0010:
        description "chapters/27/script-ch27.rpy:815 Нет."
        $ qa_reset_state()
        run Jump("ch27_1_scene_981")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_0011:
        description "chapters/27/script-ch27.rpy:827 …"
        $ qa_reset_state()
        run Jump("ch27_1_scene_981")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0012:
        description "chapters/27/script-ch27.rpy:834 Вот как…"
        $ qa_reset_state()
        run Jump("ch27_1_scene_981")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0013:
        description "chapters/27/script-ch27.rpy:959 Вот как?"
        $ qa_reset_state()
        run Jump("ch27_1_scene_983")
        advance until "Вот как?" timeout 60.0
        assert "Вот как?"
    testcase d_0014:
        description "chapters/27/script-ch27_2.rpy:237 …"
        $ qa_reset_state()
        run Jump("ch27_2_scene_986")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0015:
        description "chapters/27/script-ch27_2.rpy:250 Ммм…"
        $ qa_reset_state()
        run Jump("ch27_2_scene_986")
        advance until "Ммм…" timeout 60.0
        assert "Ммм…"
    testcase d_0016:
        description "chapters/27/script-ch27_2.rpy:325 …"
        $ qa_reset_state()
        run Jump("ch27_2_scene_988")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0017:
        description "chapters/27/script-ch27_2.rpy:355 …"
        $ qa_reset_state()
        run Jump("ch27_2_scene_988")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0018:
        description "chapters/27/script-ch27_2.rpy:416 …"
        $ qa_reset_state()
        run Jump("ch27_2_scene_989")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0019:
        description "chapters/27/script-ch27_2.rpy:492 …"
        $ qa_reset_state()
        run Jump("ch27_2_scene_990")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0020:
        description "chapters/27/script-ch27_2.rpy:508 …"
        $ qa_reset_state()
        run Jump("ch27_2_scene_990")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0021:
        description "chapters/27/script-ch27_2.rpy:530 Мм? Что такое?"
        $ qa_reset_state()
        run Jump("ch27_2_scene_991")
        advance until "Мм? Что такое?" timeout 60.0
        assert "Мм? Что такое?"
    testcase d_0022:
        description "chapters/27/script-ch27_2.rpy:571 …"
        $ qa_reset_state()
        run Jump("ch27_2_scene_991")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0023:
        description "chapters/27/script-ch27_2.rpy:607 …"
        $ qa_reset_state()
        run Jump("ch27_2_scene_991")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0024:
        description "chapters/27/script-ch27_2.rpy:615 …"
        $ qa_reset_state()
        run Jump("ch27_2_scene_991")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0025:
        description "chapters/27/script-ch27_2.rpy:732 …"
        $ qa_reset_state()
        run Jump("ch27_2_scene_993")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0026:
        description "chapters/27/script-ch27_2.rpy:742 Э?"
        $ qa_reset_state()
        run Jump("ch27_2_scene_993")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0027:
        description "chapters/27/script-ch27_3.rpy:28 Вот как…"
        $ qa_reset_state()
        run Jump("ch27_3_scene_994")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0028:
        description "chapters/27/script-ch27_3.rpy:49 …"
        $ qa_reset_state()
        run Jump("ch27_3_scene_994")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0029:
        description "chapters/27/script-ch27_3.rpy:84 …"
        $ qa_reset_state()
        run Jump("ch27_3_scene_994")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0030:
        description "chapters/27/script-ch27_3.rpy:189 …"
        $ qa_reset_state()
        run Jump("ch27_3_scene_994")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0031:
        description "chapters/27/script-ch27_3.rpy:219 …"
        $ qa_reset_state()
        run Jump("ch27_3_scene_995")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0032:
        description "chapters/27/script-ch27_3.rpy:321 Мм? Что такое?"
        $ qa_reset_state()
        run Jump("ch27_3_scene_998")
        advance until "Мм? Что такое?" timeout 60.0
        assert "Мм? Что такое?"
