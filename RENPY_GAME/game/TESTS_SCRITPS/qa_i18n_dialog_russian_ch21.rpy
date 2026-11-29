# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 21.
testsuite qa_i18n_dialog_russian_ch21:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/21/script-ch21_1.rpy:140 …"
        $ qa_reset_state()
        run Jump("ch21_1_scene_771")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0001:
        description "chapters/21/script-ch21_1.rpy:211 …"
        $ qa_reset_state()
        run Jump("ch21_1_scene_771")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0002:
        description "chapters/21/script-ch21_1.rpy:326 Да…"
        $ qa_reset_state()
        run Jump("ch21_1_scene_771")
        advance until "Да…" timeout 60.0
        assert "Да…"
    testcase d_0003:
        description "chapters/21/script-ch21_1.rpy:374 …"
        $ qa_reset_state()
        run Jump("ch21_1_scene_771")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0004:
        description "chapters/21/script-ch21_1.rpy:378 ???"
        $ qa_reset_state()
        run Jump("ch21_1_scene_771")
        advance until "???" timeout 60.0
        assert "???"
    testcase d_0005:
        description "chapters/21/script-ch21_1.rpy:428 Э?"
        $ qa_reset_state()
        run Jump("ch21_1_scene_771")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0006:
        description "chapters/21/script-ch21_1.rpy:626 Луиза…"
        $ qa_reset_state()
        run Jump("ch21_1_scene_775")
        advance until "Луиза…" timeout 60.0
        assert "Луиза…"
    testcase d_0007:
        description "chapters/21/script-ch21_2.rpy:570 …"
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0008:
        description "chapters/21/script-ch21_2.rpy:575 Э?"
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0009:
        description "chapters/21/script-ch21_2.rpy:581 …"
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0010:
        description "chapters/21/script-ch21_2.rpy:585 Э?"
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0011:
        description "chapters/21/script-ch21_2.rpy:591 …"
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0012:
        description "chapters/21/script-ch21_2.rpy:596 Э?"
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0013:
        description "chapters/21/script-ch21_2.rpy:629 У-у."
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "У-у." timeout 60.0
        assert "У-у."
    testcase d_0014:
        description "chapters/21/script-ch21_2.rpy:935 А-а, понятно…"
        $ qa_reset_state()
        run Jump("ch21_2_scene_786")
        advance until "А-а, понятно…" timeout 60.0
        assert "А-а, понятно…"
    testcase d_0015:
        description "chapters/21/script-ch21_2.rpy:988 Э?"
        $ qa_reset_state()
        run Jump("ch21_2_scene_786")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0016:
        description "chapters/21/script-ch21_2.rpy:1155 …"
        $ qa_reset_state()
        run Jump("ch21_2_scene_789")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0017:
        description "chapters/21/script-ch21_3.rpy:28 Я знаю."
        $ qa_reset_state()
        run Jump("ch21_3_scene_790")
        advance until "Я знаю." timeout 60.0
        assert "Я знаю."
    testcase d_0018:
        description "chapters/21/script-ch21_3.rpy:106 …"
        $ qa_reset_state()
        run Jump("ch21_3_scene_791")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0019:
        description "chapters/21/script-ch21_3.rpy:115 Ммм…"
        $ qa_reset_state()
        run Jump("ch21_3_scene_791")
        advance until "Ммм…" timeout 60.0
        assert "Ммм…"
    testcase d_0020:
        description "chapters/21/script-ch21_3.rpy:401 М-м?"
        $ qa_reset_state()
        run Jump("ch21_3_scene_800")
        advance until "М-м?" timeout 60.0
        assert "М-м?"
    testcase d_0021:
        description "chapters/21/script-ch21_3.rpy:834 Мм? Что такое?"
        $ qa_reset_state()
        run Jump("ch21_3_scene_1204")
        advance until "Мм? Что такое?" timeout 60.0
        assert "Мм? Что такое?"
    testcase d_0022:
        description "chapters/21/script-ch21_3.rpy:844 Э?"
        $ qa_reset_state()
        run Jump("ch21_3_scene_1204")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0023:
        description "chapters/21/script-ch21_3.rpy:924 Да, именно так."
        $ qa_reset_state()
        run Jump("ch21_3_scene_1206")
        advance until "Да, именно так." timeout 60.0
        assert "Да, именно так."
    testcase d_0024:
        description "chapters/21/script-ch21_3.rpy:985 Да."
        $ qa_reset_state()
        run Jump("ch21_3_scene_1207")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0025:
        description "chapters/21/script-ch21_4.rpy:74 Нет."
        $ qa_reset_state()
        run Jump("ch21_4_scene_1493")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_0026:
        description "chapters/21/script-ch21_4.rpy:107 …"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1494")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0027:
        description "chapters/21/script-ch21_4.rpy:116 …"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1494")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0028:
        description "chapters/21/script-ch21_4.rpy:126 Нет."
        $ qa_reset_state()
        run Jump("ch21_4_scene_1494")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_0029:
        description "chapters/21/script-ch21_4.rpy:202 …"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1496")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0030:
        description "chapters/21/script-ch21_4.rpy:210 …"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1496")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0031:
        description "chapters/21/script-ch21_4.rpy:220 Нет."
        $ qa_reset_state()
        run Jump("ch21_4_scene_1496")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_0032:
        description "chapters/21/script-ch21_4.rpy:498 Понятно."
        $ qa_reset_state()
        run Jump("ch21_4_scene_1501")
        advance until "Понятно." timeout 60.0
        assert "Понятно."
    testcase d_0033:
        description "chapters/21/script-ch21_4.rpy:704 …"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1507")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0034:
        description "chapters/21/script-ch21_4.rpy:708 …"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1507")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0035:
        description "chapters/21/script-ch21_4.rpy:835 Э?"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1510")
        advance until "Э?" timeout 60.0
        assert "Э?"
