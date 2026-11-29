# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 7.
testsuite qa_i18n_dialog_russian_ch7:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/7/script-ch7_1.rpy:163 Да, это так."
        $ qa_reset_state()
        run Jump("ch7")
        advance until "Да, это так." timeout 60.0
        assert "Да, это так."
    testcase d_0001:
        description "chapters/7/script-ch7_1.rpy:316 Без особой причины."
        $ qa_reset_state()
        run Jump("ch7")
        advance until "Без особой причины." timeout 60.0
        assert "Без особой причины."
    testcase d_0002:
        description "chapters/7/script-ch7_1.rpy:481 Луиза…"
        $ qa_reset_state()
        run Jump("ch7")
        advance until "Луиза…" timeout 60.0
        assert "Луиза…"
    testcase d_0003:
        description "chapters/7/script-ch7_1.rpy:551 Договорились."
        $ qa_reset_state()
        run Jump("ch7")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0004:
        description "chapters/7/script-ch7_1.rpy:614 Д-да."
        $ qa_reset_state()
        run Jump("ch7")
        advance until "Д-да." timeout 60.0
        assert "Д-да."
    testcase d_0005:
        description "chapters/7/script-ch7_1.rpy:1018 Это…"
        $ qa_reset_state()
        run Jump("ch7")
        advance until "Это…" timeout 60.0
        assert "Это…"
    testcase d_0006:
        description "chapters/7/script-ch7_2.rpy:369 Договорились."
        $ qa_reset_state()
        run Jump("ch7_2")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0007:
        description "chapters/7/script-ch7_2.rpy:692 Что ты сказала?!"
        $ qa_reset_state()
        run Jump("ch7_2")
        advance until "Что ты сказала?!" timeout 60.0
        assert "Что ты сказала?!"
    testcase d_0008:
        description "chapters/7/script-ch7_3.rpy:513 Да…"
        $ qa_reset_state()
        run Jump("ch7_3_s1169")
        advance until "Да…" timeout 60.0
        assert "Да…"
    testcase d_0009:
        description "chapters/7/script-ch7_3.rpy:559 Это…"
        $ qa_reset_state()
        run Jump("ch7_3_s1169")
        advance until "Это…" timeout 60.0
        assert "Это…"
    testcase d_0010:
        description "chapters/7/script-ch7_3.rpy:692 …Да."
        $ qa_reset_state()
        run Jump("ch7_3_s1169")
        advance until "…Да." timeout 60.0
        assert "…Да."
    testcase d_0011:
        description "chapters/7/script-ch7_3.rpy:706 Хр-р-р… хр-р-р…"
        $ qa_reset_state()
        run Jump("ch7_3_s1169")
        advance until "Хр-р-р… хр-р-р…" timeout 60.0
        assert "Хр-р-р… хр-р-р…"
