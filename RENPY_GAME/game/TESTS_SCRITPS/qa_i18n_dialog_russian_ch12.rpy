# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 12.
testsuite qa_i18n_dialog_russian_ch12:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/12/script-ch12_1.rpy:115 …"
        $ qa_reset_state()
        run Jump("ch12_1_scene_510")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0001:
        description "chapters/12/script-ch12_1.rpy:289 …"
        $ qa_reset_state()
        run Jump("ch12_1_scene_515")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0002:
        description "chapters/12/script-ch12_1.rpy:538 Харуна?"
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "Харуна?" timeout 60.0
        assert "Харуна?"
    testcase d_0003:
        description "chapters/12/script-ch12_1.rpy:542 Да."
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0004:
        description "chapters/12/script-ch12_1.rpy:566 Так точно."
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "Так точно." timeout 60.0
        assert "Так точно."
    testcase d_0005:
        description "chapters/12/script-ch12_1.rpy:598 Что!?"
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0006:
        description "chapters/12/script-ch12_1.rpy:608 …"
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0007:
        description "chapters/12/script-ch12_1.rpy:629 …"
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0008:
        description "chapters/12/script-ch12_1.rpy:669 …"
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0009:
        description "chapters/12/script-ch12_1.rpy:778 Кто вы?"
        $ qa_reset_state()
        run Jump("ch12_1_scene_519")
        advance until "Кто вы?" timeout 60.0
        assert "Кто вы?"
    testcase d_0010:
        description "chapters/12/script-ch12_2.rpy:48 Харуна…"
        $ qa_reset_state()
        run Jump("ch12_2_scene_525")
        advance until "Харуна…" timeout 60.0
        assert "Харуна…"
    testcase d_0011:
        description "chapters/12/script-ch12_2.rpy:169 Заткнись, заткнись!"
        $ qa_reset_state()
        run Jump("ch12_2_scene_526")
        advance until "Заткнись, заткнись!" timeout 60.0
        assert "Заткнись, заткнись!"
    testcase d_0012:
        description "chapters/12/script-ch12_2.rpy:222 Уо-о!"
        $ qa_reset_state()
        run Jump("ch12_2_scene_526")
        advance until "Уо-о!" timeout 60.0
        assert "Уо-о!"
    testcase d_0013:
        description "chapters/12/script-ch12_2.rpy:633 Заткнись, заткнись!"
        $ qa_reset_state()
        run Jump("ch12_2_scene_532")
        advance until "Заткнись, заткнись!" timeout 60.0
        assert "Заткнись, заткнись!"
    testcase d_0014:
        description "chapters/12/script-ch12_2.rpy:830 …"
        $ qa_reset_state()
        run Jump("ch12_2_scene_533")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0015:
        description "chapters/12/script-ch12_3.rpy:53 Что!?"
        $ qa_reset_state()
        run Jump("ch12_3_scene_536")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0016:
        description "chapters/12/script-ch12_3.rpy:208 …"
        $ qa_reset_state()
        run Jump("ch12_3_scene_538")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0017:
        description "chapters/12/script-ch12_3.rpy:255 …"
        $ qa_reset_state()
        run Jump("ch12_3_scene_538")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0018:
        description "chapters/12/script-ch12_3.rpy:404 …"
        $ qa_reset_state()
        run Jump("ch12_3_scene_539")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0019:
        description "chapters/12/script-ch12_3.rpy:478 …"
        $ qa_reset_state()
        run Jump("ch12_3_scene_539")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0020:
        description "chapters/12/script-ch12_3.rpy:482 …"
        $ qa_reset_state()
        run Jump("ch12_3_scene_539")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0021:
        description "chapters/12/script-ch12_3.rpy:510 …"
        $ qa_reset_state()
        run Jump("ch12_3_scene_539")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0022:
        description "chapters/12/script-ch12_3.rpy:637 …А?"
        $ qa_reset_state()
        run Jump("ch12_3_scene_540")
        advance until "…А?" timeout 60.0
        assert "…А?"
    testcase d_0023:
        description "chapters/12/script-ch12_3.rpy:641 …"
        $ qa_reset_state()
        run Jump("ch12_3_scene_540")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0024:
        description "chapters/12/script-ch12_3.rpy:699 …"
        $ qa_reset_state()
        run Jump("ch12_3_scene_541")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0025:
        description "chapters/12/script-ch12_4.rpy:46 Да, это так."
        $ qa_reset_state()
        run Jump("ch12_4_scene_544")
        advance until "Да, это так." timeout 60.0
        assert "Да, это так."
    testcase d_0026:
        description "chapters/12/script-ch12_4.rpy:123 …"
        $ qa_reset_state()
        run Jump("ch12_4_scene_544")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0027:
        description "chapters/12/script-ch12_4.rpy:152 Понятно."
        $ qa_reset_state()
        run Jump("ch12_4_scene_544")
        advance until "Понятно." timeout 60.0
        assert "Понятно."
    testcase d_0028:
        description "chapters/12/script-ch12_4.rpy:281 Понятно."
        $ qa_reset_state()
        run Jump("ch12_4_scene_548")
        advance until "Понятно." timeout 60.0
        assert "Понятно."
    testcase d_0029:
        description "chapters/12/script-ch12_4.rpy:376 Э?"
        $ qa_reset_state()
        run Jump("ch12_4_scene_548")
        advance until "Э?" timeout 60.0
        assert "Э?"
