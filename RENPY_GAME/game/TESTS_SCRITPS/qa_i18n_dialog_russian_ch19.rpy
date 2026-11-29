# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 19.
testsuite qa_i18n_dialog_russian_ch19:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/19/script-ch19_1.rpy:56 Да."
        $ qa_reset_state()
        run Jump("ch19_1_scene_739")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0001:
        description "chapters/19/script-ch19_1.rpy:81 Да."
        $ qa_reset_state()
        run Jump("ch19_1_scene_739")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0002:
        description "chapters/19/script-ch19_1.rpy:89 Да."
        $ qa_reset_state()
        run Jump("ch19_1_scene_739")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0003:
        description "chapters/19/script-ch19_1.rpy:99 …"
        $ qa_reset_state()
        run Jump("ch19_1_scene_739")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0004:
        description "chapters/19/script-ch19_1.rpy:323 Договорились."
        $ qa_reset_state()
        run Jump("ch19_1_scene_743")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0005:
        description "chapters/19/script-ch19_1.rpy:434 Угу…"
        $ qa_reset_state()
        run Jump("ch19_1_scene_746")
        advance until "Угу…" timeout 60.0
        assert "Угу…"
    testcase d_0006:
        description "chapters/19/script-ch19_1.rpy:463 …"
        $ qa_reset_state()
        run Jump("ch19_1_scene_747")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0007:
        description "chapters/19/script-ch19_1.rpy:488 …"
        $ qa_reset_state()
        run Jump("ch19_1_scene_748")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0008:
        description "chapters/19/script-ch19_1.rpy:507 …"
        $ qa_reset_state()
        run Jump("ch19_1_scene_748")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0009:
        description "chapters/19/script-ch19_1.rpy:526 Э…?"
        $ qa_reset_state()
        run Jump("ch19_1_scene_748")
        advance until "Э…?" timeout 60.0
        assert "Э…?"
    testcase d_0010:
        description "chapters/19/script-ch19_1.rpy:577 …"
        $ qa_reset_state()
        run Jump("ch19_1_scene_748")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0011:
        description "chapters/19/script-ch19_1.rpy:580 …"
        $ qa_reset_state()
        run Jump("ch19_1_scene_748")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0012:
        description "chapters/19/script-ch19_1.rpy:758 …"
        $ qa_reset_state()
        run Jump("ch19_1_scene_749")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0013:
        description "chapters/19/script-ch19_1.rpy:763 А? Что такое, Табита?"
        $ qa_reset_state()
        run Jump("ch19_1_scene_749")
        advance until "А? Что такое, Табита?" timeout 60.0
        assert "А? Что такое, Табита?"
    testcase d_0014:
        description "chapters/19/script-ch19_1.rpy:814 Спасибо."
        $ qa_reset_state()
        run Jump("ch19_1_scene_749")
        advance until "Спасибо." timeout 60.0
        assert "Спасибо."
    testcase d_0015:
        description "chapters/19/script-ch19_2.rpy:121 Ха?"
        $ qa_reset_state()
        run Jump("ch19_2_scene_751")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0016:
        description "chapters/19/script-ch19_2.rpy:337 О боже."
        $ qa_reset_state()
        run Jump("ch19_2_scene_756")
        advance until "О боже." timeout 60.0
        assert "О боже."
    testcase d_0017:
        description "chapters/19/script-ch19_2.rpy:340 …"
        $ qa_reset_state()
        run Jump("ch19_2_scene_756")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0018:
        description "chapters/19/script-ch19_2.rpy:347 Мм…"
        $ qa_reset_state()
        run Jump("ch19_2_scene_756")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0019:
        description "chapters/19/script-ch19_2.rpy:405 …"
        $ qa_reset_state()
        run Jump("ch19_2_scene_756")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0020:
        description "chapters/19/script-ch19_2.rpy:607 У-у."
        $ qa_reset_state()
        run Jump("ch19_2_scene_760")
        advance until "У-у." timeout 60.0
        assert "У-у."
    testcase d_0021:
        description "chapters/19/script-ch19_2.rpy:722 …"
        $ qa_reset_state()
        run Jump("ch19_2_scene_762")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0022:
        description "chapters/19/script-ch19_2.rpy:774 Я знаю."
        $ qa_reset_state()
        run Jump("ch19_2_scene_763")
        advance until "Я знаю." timeout 60.0
        assert "Я знаю."
    testcase d_0023:
        description "chapters/19/script-ch19_3.rpy:36 …"
        $ qa_reset_state()
        run Jump("ch19_3_scene_764")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0024:
        description "chapters/19/script-ch19_3.rpy:267 …"
        $ qa_reset_state()
        run Jump("ch19_3_scene_765")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0025:
        description "chapters/19/script-ch19_3.rpy:286 Честно?"
        $ qa_reset_state()
        run Jump("ch19_3_scene_765")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0026:
        description "chapters/19/script-ch19_3.rpy:348 …"
        $ qa_reset_state()
        run Jump("ch19_3_scene_765")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0027:
        description "chapters/19/script-ch19_3.rpy:462 Мм…"
        $ qa_reset_state()
        run Jump("ch19_3_scene_765")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0028:
        description "chapters/19/script-ch19_3.rpy:502 …"
        $ qa_reset_state()
        run Jump("ch19_3_scene_766")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0029:
        description "chapters/19/script-ch19_3.rpy:547 …"
        $ qa_reset_state()
        run Jump("ch19_3_scene_766")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0030:
        description "chapters/19/script-ch19_3.rpy:553 …"
        $ qa_reset_state()
        run Jump("ch19_3_scene_766")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0031:
        description "chapters/19/script-ch19_3.rpy:575 …"
        $ qa_reset_state()
        run Jump("ch19_3_scene_766")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0032:
        description "chapters/19/script-ch19_3.rpy:631 …"
        $ qa_reset_state()
        run Jump("ch19_3_scene_767")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0033:
        description "chapters/19/script-ch19_3.rpy:664 Да."
        $ qa_reset_state()
        run Jump("ch19_3_scene_768")
        advance until "Да." timeout 60.0
        assert "Да."
