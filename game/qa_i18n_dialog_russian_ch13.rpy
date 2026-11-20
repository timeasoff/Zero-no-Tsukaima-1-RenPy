# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 13.
testsuite qa_i18n_dialog_russian_ch13:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/13/script-ch13_1.rpy:78 Я дома."
        $ qa_reset_state()
        run Jump("ch13_1_scene_549")
        advance until "Я дома." timeout 60.0
        assert "Я дома."
    testcase d_0001:
        description "chapters/13/script-ch13_1.rpy:148 Что!?"
        $ qa_reset_state()
        run Jump("ch13_1_scene_549")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0002:
        description "chapters/13/script-ch13_1.rpy:179 Ха?"
        $ qa_reset_state()
        run Jump("ch13_1_scene_549")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0003:
        description "chapters/13/script-ch13_1.rpy:417 …"
        $ qa_reset_state()
        run Jump("ch13_1_scene_553")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0004:
        description "chapters/13/script-ch13_1.rpy:436 …"
        $ qa_reset_state()
        run Jump("ch13_1_scene_553")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0005:
        description "chapters/13/script-ch13_1.rpy:511 Э?"
        $ qa_reset_state()
        run Jump("ch13_1_scene_555")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0006:
        description "chapters/13/script-ch13_1.rpy:902 Договорились."
        $ qa_reset_state()
        run Jump("ch13_1_scene_563")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0007:
        description "chapters/13/script-ch13_2.rpy:96 …"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1469")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0008:
        description "chapters/13/script-ch13_2.rpy:177 …"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1471")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0009:
        description "chapters/13/script-ch13_2.rpy:231 Э?"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1472")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0010:
        description "chapters/13/script-ch13_2.rpy:306 Ха?"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1473")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0011:
        description "chapters/13/script-ch13_2.rpy:321 Ха?"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1473")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0012:
        description "chapters/13/script-ch13_2.rpy:342 Честно?"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1474")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0013:
        description "chapters/13/script-ch13_2.rpy:375 Уо-о!"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1475")
        advance until "Уо-о!" timeout 60.0
        assert "Уо-о!"
    testcase d_0014:
        description "chapters/13/script-ch13_2.rpy:403 Вот как это работает?"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1475")
        advance until "Вот как это работает?" timeout 60.0
        assert "Вот как это работает?"
    testcase d_0015:
        description "chapters/13/script-ch13_2.rpy:611 Вот как…"
        $ qa_reset_state()
        run Jump("ch13_2_scene_1481")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0016:
        description "chapters/13/script-ch13_3.rpy:184 ???"
        $ qa_reset_state()
        run Jump("ch13_3_scene_571")
        advance until "???" timeout 60.0
        assert "???"
    testcase d_0017:
        description "chapters/13/script-ch13_3.rpy:215 …"
        $ qa_reset_state()
        run Jump("ch13_3_scene_572")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0018:
        description "chapters/13/script-ch13_3.rpy:239 Ха?"
        $ qa_reset_state()
        run Jump("ch13_3_scene_572")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0019:
        description "chapters/13/script-ch13_3.rpy:277 Да-да."
        $ qa_reset_state()
        run Jump("ch13_3_scene_572")
        advance until "Да-да." timeout 60.0
        assert "Да-да."
    testcase d_0020:
        description "chapters/13/script-ch13_3.rpy:324 …"
        $ qa_reset_state()
        run Jump("ch13_3_scene_573")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0021:
        description "chapters/13/script-ch13_4.rpy:53 Э?"
        $ qa_reset_state()
        run Jump("ch13_4_scene_1184")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0022:
        description "chapters/13/script-ch13_4.rpy:102 Ого."
        $ qa_reset_state()
        run Jump("ch13_4_scene_1184")
        advance until "Ого." timeout 60.0
        assert "Ого."
    testcase d_0023:
        description "chapters/13/script-ch13_4.rpy:192 Честно?"
        $ qa_reset_state()
        run Jump("ch13_4_scene_1184")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0024:
        description "chapters/13/script-ch13_4.rpy:425 …"
        $ qa_reset_state()
        run Jump("ch13_4_scene_1187")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0025:
        description "chapters/13/script-ch13_4.rpy:451 Не знаю."
        $ qa_reset_state()
        run Jump("ch13_4_scene_1187")
        advance until "Не знаю." timeout 60.0
        assert "Не знаю."
