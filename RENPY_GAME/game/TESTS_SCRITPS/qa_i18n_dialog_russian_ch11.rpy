# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 11.
testsuite qa_i18n_dialog_russian_ch11:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/11/script-ch11_1.rpy:126 Ха?"
        $ qa_reset_state()
        run Jump("ch11")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0001:
        description "chapters/11/script-ch11_1.rpy:212 …"
        $ qa_reset_state()
        run Jump("ch11")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0002:
        description "chapters/11/script-ch11_2.rpy:109 Ага."
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_0003:
        description "chapters/11/script-ch11_2.rpy:161 …Да."
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "…Да." timeout 60.0
        assert "…Да."
    testcase d_0004:
        description "chapters/11/script-ch11_2.rpy:187 …"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0005:
        description "chapters/11/script-ch11_2.rpy:205 Ага."
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_0006:
        description "chapters/11/script-ch11_2.rpy:209 …"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0007:
        description "chapters/11/script-ch11_2.rpy:246 Всё в порядке."
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "Всё в порядке." timeout 60.0
        assert "Всё в порядке."
    testcase d_0008:
        description "chapters/11/script-ch11_2.rpy:319 …"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0009:
        description "chapters/11/script-ch11_2.rpy:325 Харуна…"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "Харуна…" timeout 60.0
        assert "Харуна…"
    testcase d_0010:
        description "chapters/11/script-ch11_2.rpy:339 …"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0011:
        description "chapters/11/script-ch11_2.rpy:378 Д-да."
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "Д-да." timeout 60.0
        assert "Д-да."
    testcase d_0012:
        description "chapters/11/script-ch11_2.rpy:417 Ну что ж, постарайся."
        $ qa_reset_state()
        run Jump("ch11_2_scene_474")
        advance until "Ну что ж, постарайся." timeout 60.0
        assert "Ну что ж, постарайся."
    testcase d_0013:
        description "chapters/11/script-ch11_2.rpy:440 Я буду писать письма."
        $ qa_reset_state()
        run Jump("ch11_2_scene_475")
        advance until "Я буду писать письма." timeout 60.0
        assert "Я буду писать письма."
    testcase d_0014:
        description "chapters/11/script-ch11_2.rpy:528 Харуна…"
        $ qa_reset_state()
        run Jump("ch11_2_scene_477")
        advance until "Харуна…" timeout 60.0
        assert "Харуна…"
    testcase d_0015:
        description "chapters/11/script-ch11_3.rpy:42 …"
        $ qa_reset_state()
        run Jump("ch11_3_scene_478")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0016:
        description "chapters/11/script-ch11_3.rpy:62 Ха?"
        $ qa_reset_state()
        run Jump("ch11_3_scene_478")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0017:
        description "chapters/11/script-ch11_3.rpy:95 …"
        $ qa_reset_state()
        run Jump("ch11_3_scene_478")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0018:
        description "chapters/11/script-ch11_3.rpy:277 …"
        $ qa_reset_state()
        run Jump("ch11_3_scene_483")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0019:
        description "chapters/11/script-ch11_3.rpy:342 …"
        $ qa_reset_state()
        run Jump("ch11_3_scene_483")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0020:
        description "chapters/11/script-ch11_3.rpy:460 …"
        $ qa_reset_state()
        run Jump("ch11_3_scene_484")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0021:
        description "chapters/11/script-ch11_3.rpy:463 …"
        $ qa_reset_state()
        run Jump("ch11_3_scene_484")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0022:
        description "chapters/11/script-ch11_3.rpy:621 А? Что это?"
        $ qa_reset_state()
        run Jump("ch11_3_scene_486")
        advance until "А? Что это?" timeout 60.0
        assert "А? Что это?"
    testcase d_0023:
        description "chapters/11/script-ch11_3.rpy:652 А? Что это?"
        $ qa_reset_state()
        run Jump("ch11_3_scene_487")
        advance until "А? Что это?" timeout 60.0
        assert "А? Что это?"
    testcase d_0024:
        description "chapters/11/script-ch11_3.rpy:801 …"
        $ qa_reset_state()
        run Jump("ch11_3_scene_490")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0025:
        description "chapters/11/script-ch11_3.rpy:926 Я и так знаю, но…"
        $ qa_reset_state()
        run Jump("ch11_3_scene_495")
        advance until "Я и так знаю, но…" timeout 60.0
        assert "Я и так знаю, но…"
    testcase d_0026:
        description "chapters/11/script-ch11_4.rpy:63 …"
        $ qa_reset_state()
        run Jump("ch11_4_scene_500")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0027:
        description "chapters/11/script-ch11_4.rpy:68 Харуна?"
        $ qa_reset_state()
        run Jump("ch11_4_scene_500")
        advance until "Харуна?" timeout 60.0
        assert "Харуна?"
    testcase d_0028:
        description "chapters/11/script-ch11_4.rpy:94 …"
        $ qa_reset_state()
        run Jump("ch11_4_scene_500")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0029:
        description "chapters/11/script-ch11_4.rpy:108 …?"
        $ qa_reset_state()
        run Jump("ch11_4_scene_500")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0030:
        description "chapters/11/script-ch11_4.rpy:151 …"
        $ qa_reset_state()
        run Jump("ch11_4_scene_500")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0031:
        description "chapters/11/script-ch11_4.rpy:210 Сайто!"
        $ qa_reset_state()
        run Jump("ch11_4_scene_502")
        advance until "Сайто!" timeout 60.0
        assert "Сайто!"
    testcase d_0032:
        description "chapters/11/script-ch11_4.rpy:306 …"
        $ qa_reset_state()
        run Jump("ch11_4_scene_504")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0033:
        description "chapters/11/script-ch11_4.rpy:354 …"
        $ qa_reset_state()
        run Jump("ch11_4_scene_504")
        advance until "…" timeout 60.0
        assert "…"
