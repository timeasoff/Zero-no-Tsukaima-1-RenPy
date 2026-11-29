# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 8.
testsuite qa_i18n_dialog_russian_ch8:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/8/script-ch8_1.rpy:124 …"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0001:
        description "chapters/8/script-ch8_1.rpy:157 …"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0002:
        description "chapters/8/script-ch8_1.rpy:186 Э…?"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "Э…?" timeout 60.0
        assert "Э…?"
    testcase d_0003:
        description "chapters/8/script-ch8_1.rpy:272 …"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0004:
        description "chapters/8/script-ch8_1.rpy:423 Кья-а!"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "Кья-а!" timeout 60.0
        assert "Кья-а!"
    testcase d_0005:
        description "chapters/8/script-ch8_1.rpy:565 Ха?"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0006:
        description "chapters/8/script-ch8_1.rpy:578 Сиеста?"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "Сиеста?" timeout 60.0
        assert "Сиеста?"
    testcase d_0007:
        description "chapters/8/script-ch8_1.rpy:684 Мм…"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0008:
        description "chapters/8/script-ch8_1.rpy:790 Что такое?"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "Что такое?" timeout 60.0
        assert "Что такое?"
    testcase d_0009:
        description "chapters/8/script-ch8_1.rpy:916 Спасибо."
        $ qa_reset_state()
        run Jump("ch8")
        advance until "Спасибо." timeout 60.0
        assert "Спасибо."
    testcase d_0010:
        description "chapters/8/script-ch8_1.rpy:971 Честно?"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0011:
        description "chapters/8/script-ch8_2.rpy:31 Э?"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0012:
        description "chapters/8/script-ch8_2.rpy:39 _Сейчас, когда я только что был атакован ею,"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "_Сейчас, когда я только что был атакован ею, тёплое мягкое чувство… Её губы…!?_" timeout 60.0
        assert "_Сейчас, когда я только что был атакован ею, тёплое мягкое чувство… Её губы…!?_"
    testcase d_0013:
        description "chapters/8/script-ch8_2.rpy:57 …"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0014:
        description "chapters/8/script-ch8_2.rpy:327 Нет!"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "Нет!" timeout 60.0
        assert "Нет!"
    testcase d_0015:
        description "chapters/8/script-ch8_2.rpy:446 Спасибо."
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "Спасибо." timeout 60.0
        assert "Спасибо."
    testcase d_0016:
        description "chapters/8/script-ch8_2.rpy:461 Сиеста…"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "Сиеста…" timeout 60.0
        assert "Сиеста…"
    testcase d_0017:
        description "chapters/8/script-ch8_2.rpy:520 _Я не могу никому рассказывать о Магии Пусто"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "_Я не могу никому рассказывать о Магии Пустоты…_" timeout 60.0
        assert "_Я не могу никому рассказывать о Магии Пустоты…_"
    testcase d_0018:
        description "chapters/8/script-ch8_2.rpy:650 …"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0019:
        description "chapters/8/script-ch8_2.rpy:691 …"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0020:
        description "chapters/8/script-ch8_3.rpy:252 Угу…"
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "Угу…" timeout 60.0
        assert "Угу…"
    testcase d_0021:
        description "chapters/8/script-ch8_3.rpy:264 Договорились."
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0022:
        description "chapters/8/script-ch8_3.rpy:415 Что!?"
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0023:
        description "chapters/8/script-ch8_3.rpy:439 Что!?"
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0024:
        description "chapters/8/script-ch8_3.rpy:463 Харуна…"
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "Харуна…" timeout 60.0
        assert "Харуна…"
    testcase d_0025:
        description "chapters/8/script-ch8_3.rpy:495 Что!?"
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0026:
        description "chapters/8/script-ch8_3.rpy:761 Что?"
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "Что?" timeout 60.0
        assert "Что?"
