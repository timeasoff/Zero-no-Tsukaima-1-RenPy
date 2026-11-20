# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 23.
testsuite qa_i18n_dialog_russian_ch23:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/23/script-ch23.rpy:37 …"
        $ qa_reset_state()
        run Jump("ch23_1_scene_849")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0001:
        description "chapters/23/script-ch23.rpy:41 Сайто!"
        $ qa_reset_state()
        run Jump("ch23_1_scene_849")
        advance until "Сайто!" timeout 60.0
        assert "Сайто!"
    testcase d_0002:
        description "chapters/23/script-ch23.rpy:58 …!?"
        $ qa_reset_state()
        run Jump("ch23_1_scene_849")
        advance until "…!?" timeout 60.0
        assert "…!?"
    testcase d_0003:
        description "chapters/23/script-ch23.rpy:108 …А?"
        $ qa_reset_state()
        run Jump("ch23_1_scene_850")
        advance until "…А?" timeout 60.0
        assert "…А?"
    testcase d_0004:
        description "chapters/23/script-ch23.rpy:200 Почему нельзя!?"
        $ qa_reset_state()
        run Jump("ch23_1_scene_853")
        advance until "Почему нельзя!?" timeout 60.0
        assert "Почему нельзя!?"
    testcase d_0005:
        description "chapters/23/script-ch23.rpy:246 Сайто-сан!"
        $ qa_reset_state()
        run Jump("ch23_1_scene_854")
        advance until "Сайто-сан!" timeout 60.0
        assert "Сайто-сан!"
    testcase d_0006:
        description "chapters/23/script-ch23.rpy:306 Сиеста…"
        $ qa_reset_state()
        run Jump("ch23_1_scene_854")
        advance until "Сиеста…" timeout 60.0
        assert "Сиеста…"
    testcase d_0007:
        description "chapters/23/script-ch23.rpy:349 Э…?"
        $ qa_reset_state()
        run Jump("ch23_1_scene_855")
        advance until "Э…?" timeout 60.0
        assert "Э…?"
    testcase d_0008:
        description "chapters/23/script-ch23.rpy:501 Ага, знаю я."
        $ qa_reset_state()
        run Jump("ch23_1_scene_861")
        advance until "Ага, знаю я." timeout 60.0
        assert "Ага, знаю я."
    testcase d_0009:
        description "chapters/23/script-ch23.rpy:609 …Что-о!?"
        $ qa_reset_state()
        run Jump("ch23_1_scene_864")
        advance until "…Что-о!?" timeout 60.0
        assert "…Что-о!?"
    testcase d_0010:
        description "chapters/23/script-ch23.rpy:616 Мм…"
        $ qa_reset_state()
        run Jump("ch23_1_scene_864")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0011:
        description "chapters/23/script-ch23.rpy:624 …"
        $ qa_reset_state()
        run Jump("ch23_1_scene_864")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0012:
        description "chapters/23/script-ch23.rpy:836 Сайто-сан!!"
        $ qa_reset_state()
        run Jump("ch23_1_scene_867")
        advance until "Сайто-сан!!" timeout 60.0
        assert "Сайто-сан!!"
    testcase d_0013:
        description "chapters/23/script-ch23_2.rpy:41 Договорились."
        $ qa_reset_state()
        run Jump("ch23_2_scene_868")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0014:
        description "chapters/23/script-ch23_2.rpy:56 М-м?"
        $ qa_reset_state()
        run Jump("ch23_2_scene_868")
        advance until "М-м?" timeout 60.0
        assert "М-м?"
    testcase d_0015:
        description "chapters/23/script-ch23_2.rpy:380 …"
        $ qa_reset_state()
        run Jump("ch23_2_scene_873")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0016:
        description "chapters/23/script-ch23_2.rpy:490 Договорились."
        $ qa_reset_state()
        run Jump("ch23_2_scene_873")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0017:
        description "chapters/23/script-ch23_2.rpy:560 …"
        $ qa_reset_state()
        run Jump("ch23_2_scene_874")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0018:
        description "chapters/23/script-ch23_2.rpy:609 Ммм…"
        $ qa_reset_state()
        run Jump("ch23_2_scene_876")
        advance until "Ммм…" timeout 60.0
        assert "Ммм…"
    testcase d_0019:
        description "chapters/23/script-ch23_2.rpy:631 Сайто!"
        $ qa_reset_state()
        run Jump("ch23_2_scene_877")
        advance until "Сайто!" timeout 60.0
        assert "Сайто!"
    testcase d_0020:
        description "chapters/23/script-ch23_3.rpy:141 Что это значит?"
        $ qa_reset_state()
        run Jump("ch23_3_scene_882")
        advance until "Что это значит?" timeout 60.0
        assert "Что это значит?"
    testcase d_0021:
        description "chapters/23/script-ch23_3.rpy:220 Договорились."
        $ qa_reset_state()
        run Jump("ch23_3_scene_884")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0022:
        description "chapters/23/script-ch23_3.rpy:268 Гвааах!!"
        $ qa_reset_state()
        run Jump("ch23_3_scene_884")
        advance until "Гвааах!!" timeout 60.0
        assert "Гвааах!!"
    testcase d_0023:
        description "chapters/23/script-ch23_3.rpy:449 Что?"
        $ qa_reset_state()
        run Jump("ch23_3_scene_885")
        advance until "Что?" timeout 60.0
        assert "Что?"
    testcase d_0024:
        description "chapters/23/script-ch23_3.rpy:541 Да, поняла."
        $ qa_reset_state()
        run Jump("ch23_3_scene_888")
        advance until "Да, поняла." timeout 60.0
        assert "Да, поняла."
    testcase d_0025:
        description "chapters/23/script-ch23_3.rpy:607 …"
        $ qa_reset_state()
        run Jump("ch23_3_scene_889")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0026:
        description "chapters/23/script-ch23_3.rpy:818 Наверное."
        $ qa_reset_state()
        run Jump("ch23_3_scene_892")
        advance until "Наверное." timeout 60.0
        assert "Наверное."
