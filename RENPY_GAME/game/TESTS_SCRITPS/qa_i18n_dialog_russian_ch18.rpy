# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 18.
testsuite qa_i18n_dialog_russian_ch18:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/18/script-ch18_1.rpy:86 У-у."
        $ qa_reset_state()
        run Jump("ch18_1_scene_696")
        advance until "У-у." timeout 60.0
        assert "У-у."
    testcase d_0001:
        description "chapters/18/script-ch18_1.rpy:96 …"
        $ qa_reset_state()
        run Jump("ch18_1_scene_696")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0002:
        description "chapters/18/script-ch18_1.rpy:100 Сайто?"
        $ qa_reset_state()
        run Jump("ch18_1_scene_696")
        advance until "Сайто?" timeout 60.0
        assert "Сайто?"
    testcase d_0003:
        description "chapters/18/script-ch18_1.rpy:116 …"
        $ qa_reset_state()
        run Jump("ch18_1_scene_696")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0004:
        description "chapters/18/script-ch18_1.rpy:136 Луиза…"
        $ qa_reset_state()
        run Jump("ch18_1_scene_696")
        advance until "Луиза…" timeout 60.0
        assert "Луиза…"
    testcase d_0005:
        description "chapters/18/script-ch18_1.rpy:460 Кирхе!"
        $ qa_reset_state()
        run Jump("ch18_1_scene_701")
        advance until "Кирхе!" timeout 60.0
        assert "Кирхе!"
    testcase d_0006:
        description "chapters/18/script-ch18_1.rpy:501 Э?"
        $ qa_reset_state()
        run Jump("ch18_1_scene_701")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0007:
        description "chapters/18/script-ch18_1.rpy:526 Что!"
        $ qa_reset_state()
        run Jump("ch18_1_scene_701")
        advance until "Что!" timeout 60.0
        assert "Что!"
    testcase d_0008:
        description "chapters/18/script-ch18_1.rpy:589 …"
        $ qa_reset_state()
        run Jump("ch18_1_scene_701")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0009:
        description "chapters/18/script-ch18_2.rpy:58 …"
        $ qa_reset_state()
        run Jump("ch18_2_scene_706")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0010:
        description "chapters/18/script-ch18_2.rpy:146 Ну, это…"
        $ qa_reset_state()
        run Jump("ch18_2_scene_706")
        advance until "Ну, это…" timeout 60.0
        assert "Ну, это…"
    testcase d_0011:
        description "chapters/18/script-ch18_2.rpy:167 …"
        $ qa_reset_state()
        run Jump("ch18_2_scene_706")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0012:
        description "chapters/18/script-ch18_2.rpy:217 …"
        $ qa_reset_state()
        run Jump("ch18_2_scene_706")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0013:
        description "chapters/18/script-ch18_2.rpy:265 …"
        $ qa_reset_state()
        run Jump("ch18_2_scene_706")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0014:
        description "chapters/18/script-ch18_2.rpy:471 …"
        $ qa_reset_state()
        run Jump("ch18_2_scene_707")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0015:
        description "chapters/18/script-ch18_2.rpy:481 Да."
        $ qa_reset_state()
        run Jump("ch18_2_scene_707")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0016:
        description "chapters/18/script-ch18_2.rpy:548 …"
        $ qa_reset_state()
        run Jump("ch18_2_scene_707")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0017:
        description "chapters/18/script-ch18_2.rpy:664 Что!?"
        $ qa_reset_state()
        run Jump("ch18_2_scene_708")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0018:
        description "chapters/18/script-ch18_2.rpy:675 …"
        $ qa_reset_state()
        run Jump("ch18_2_scene_708")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0019:
        description "chapters/18/script-ch18_2.rpy:987 Фух."
        $ qa_reset_state()
        run Jump("ch18_2_scene_712")
        advance until "Фух." timeout 60.0
        assert "Фух."
    testcase d_0020:
        description "chapters/18/script-ch18_2.rpy:1028 Э?"
        $ qa_reset_state()
        run Jump("ch18_2_scene_712")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0021:
        description "chapters/18/script-ch18_2.rpy:1132 Понял."
        $ qa_reset_state()
        run Jump("ch18_2_scene_713")
        advance until "Понял." timeout 60.0
        assert "Понял."
    testcase d_0022:
        description "chapters/18/script-ch18_3.rpy:117 …"
        $ qa_reset_state()
        run Jump("ch18_3_scene_717")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0023:
        description "chapters/18/script-ch18_3.rpy:139 …"
        $ qa_reset_state()
        run Jump("ch18_3_scene_717")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0024:
        description "chapters/18/script-ch18_4.rpy:191 Сайто…"
        $ qa_reset_state()
        run Jump("ch18_4_scene_727")
        advance until "Сайто…" timeout 60.0
        assert "Сайто…"
    testcase d_0025:
        description "chapters/18/script-ch18_4.rpy:213 Луиза?"
        $ qa_reset_state()
        run Jump("ch18_4_scene_727")
        advance until "Луиза?" timeout 60.0
        assert "Луиза?"
    testcase d_0026:
        description "chapters/18/script-ch18_4.rpy:229 …"
        $ qa_reset_state()
        run Jump("ch18_4_scene_727")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0027:
        description "chapters/18/script-ch18_4.rpy:269 Луиза…"
        $ qa_reset_state()
        run Jump("ch18_4_scene_727")
        advance until "Луиза…" timeout 60.0
        assert "Луиза…"
    testcase d_0028:
        description "chapters/18/script-ch18_4.rpy:285 …"
        $ qa_reset_state()
        run Jump("ch18_4_scene_727")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0029:
        description "chapters/18/script-ch18_4.rpy:383 Вот как…"
        $ qa_reset_state()
        run Jump("ch18_4_scene_728")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0030:
        description "chapters/18/script-ch18_4.rpy:794 Мм…"
        $ qa_reset_state()
        run Jump("ch18_4_scene_733")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0031:
        description "chapters/18/script-ch18_4.rpy:805 Я сделаю."
        $ qa_reset_state()
        run Jump("ch18_4_scene_733")
        advance until "Я сделаю." timeout 60.0
        assert "Я сделаю."
    testcase d_0032:
        description "chapters/18/script-ch18_4.rpy:1069 Вот как…"
        $ qa_reset_state()
        run Jump("ch18_4_scene_737")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
