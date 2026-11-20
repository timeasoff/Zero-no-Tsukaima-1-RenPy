# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 28.
testsuite qa_i18n_dialog_russian_ch28:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/28/script-ch28.rpy:209 …"
        $ qa_reset_state()
        run Jump("ch28_1_scene_999")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0001:
        description "chapters/28/script-ch28.rpy:221 …"
        $ qa_reset_state()
        run Jump("ch28_1_scene_999")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0002:
        description "chapters/28/script-ch28.rpy:230 Нет."
        $ qa_reset_state()
        run Jump("ch28_1_scene_999")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_0003:
        description "chapters/28/script-ch28.rpy:321 А? О чём ты?"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1001")
        advance until "А? О чём ты?" timeout 60.0
        assert "А? О чём ты?"
    testcase d_0004:
        description "chapters/28/script-ch28.rpy:341 …"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1002")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0005:
        description "chapters/28/script-ch28.rpy:351 …"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1002")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0006:
        description "chapters/28/script-ch28.rpy:369 …"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1003")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0007:
        description "chapters/28/script-ch28.rpy:373 …"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1003")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0008:
        description "chapters/28/script-ch28.rpy:386 Ты что-то сказал?"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1003")
        advance until "Ты что-то сказал?" timeout 60.0
        assert "Ты что-то сказал?"
    testcase d_0009:
        description "chapters/28/script-ch28.rpy:390 …"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1003")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0010:
        description "chapters/28/script-ch28.rpy:419 …"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1003")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0011:
        description "chapters/28/script-ch28.rpy:523 …"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1003")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0012:
        description "chapters/28/script-ch28.rpy:591 …"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1004")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0013:
        description "chapters/28/script-ch28.rpy:659 Нет."
        $ qa_reset_state()
        run Jump("ch28_1_scene_1006")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_0014:
        description "chapters/28/script-ch28.rpy:689 …"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1006")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0015:
        description "chapters/28/script-ch28.rpy:718 …"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1007")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0016:
        description "chapters/28/script-ch28.rpy:728 Вкусно?"
        $ qa_reset_state()
        run Jump("ch28_1_scene_1007")
        advance until "Вкусно?" timeout 60.0
        assert "Вкусно?"
    testcase d_0017:
        description "chapters/28/script-ch28.rpy:752 Сиеста."
        $ qa_reset_state()
        run Jump("ch28_1_scene_1007")
        advance until "Сиеста." timeout 60.0
        assert "Сиеста."
    testcase d_0018:
        description "chapters/28/script-ch28_1.rpy:218 Э?"
        $ qa_reset_state()
        run Jump("ch28_2_scene_1008")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0019:
        description "chapters/28/script-ch28_1.rpy:335 Нет."
        $ qa_reset_state()
        run Jump("ch28_2_scene_1008")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_0020:
        description "chapters/28/script-ch28_1.rpy:384 …"
        $ qa_reset_state()
        run Jump("ch28_2_scene_1008")
        advance until "…" timeout 60.0
        assert "…"
