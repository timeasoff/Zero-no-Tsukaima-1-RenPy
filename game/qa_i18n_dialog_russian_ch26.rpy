# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 26.
testsuite qa_i18n_dialog_russian_ch26:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/26/script-ch26.rpy:37 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_934")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0001:
        description "chapters/26/script-ch26.rpy:116 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_934")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0002:
        description "chapters/26/script-ch26.rpy:119 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_934")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0003:
        description "chapters/26/script-ch26.rpy:165 А-а, понятно…"
        $ qa_reset_state()
        run Jump("ch26_1_scene_934")
        advance until "А-а, понятно…" timeout 60.0
        assert "А-а, понятно…"
    testcase d_0004:
        description "chapters/26/script-ch26.rpy:176 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_934")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0005:
        description "chapters/26/script-ch26.rpy:183 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_934")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0006:
        description "chapters/26/script-ch26.rpy:190 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_934")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0007:
        description "chapters/26/script-ch26.rpy:228 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_934")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0008:
        description "chapters/26/script-ch26.rpy:264 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_935")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0009:
        description "chapters/26/script-ch26.rpy:276 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_935")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0010:
        description "chapters/26/script-ch26.rpy:320 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_936")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0011:
        description "chapters/26/script-ch26.rpy:331 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_936")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0012:
        description "chapters/26/script-ch26.rpy:358 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_937")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0013:
        description "chapters/26/script-ch26.rpy:383 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_937")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0014:
        description "chapters/26/script-ch26.rpy:434 Сайто-сан!"
        $ qa_reset_state()
        run Jump("ch26_1_scene_939")
        advance until "Сайто-сан!" timeout 60.0
        assert "Сайто-сан!"
    testcase d_0015:
        description "chapters/26/script-ch26.rpy:459 …!?"
        $ qa_reset_state()
        run Jump("ch26_1_scene_939")
        advance until "…!?" timeout 60.0
        assert "…!?"
    testcase d_0016:
        description "chapters/26/script-ch26.rpy:527 …!?"
        $ qa_reset_state()
        run Jump("ch26_1_scene_939")
        advance until "…!?" timeout 60.0
        assert "…!?"
    testcase d_0017:
        description "chapters/26/script-ch26.rpy:828 …"
        $ qa_reset_state()
        run Jump("ch26_1_scene_940")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0018:
        description "chapters/26/script-ch26.rpy:904 Да-да."
        $ qa_reset_state()
        run Jump("ch26_1_scene_941")
        advance until "Да-да." timeout 60.0
        assert "Да-да."
    testcase d_0019:
        description "chapters/26/script-ch26.rpy:941 Да-да."
        $ qa_reset_state()
        run Jump("ch26_1_scene_942")
        advance until "Да-да." timeout 60.0
        assert "Да-да."
    testcase d_0020:
        description "chapters/26/script-ch26.rpy:985 Да-да."
        $ qa_reset_state()
        run Jump("ch26_1_scene_943")
        advance until "Да-да." timeout 60.0
        assert "Да-да."
    testcase d_0021:
        description "chapters/26/script-ch26_2.rpy:41 Спасибо."
        $ qa_reset_state()
        run Jump("ch26_2_scene_944")
        advance until "Спасибо." timeout 60.0
        assert "Спасибо."
    testcase d_0022:
        description "chapters/26/script-ch26_2.rpy:126 …"
        $ qa_reset_state()
        run Jump("ch26_2_scene_945")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0023:
        description "chapters/26/script-ch26_2.rpy:199 Вот как…"
        $ qa_reset_state()
        run Jump("ch26_2_scene_945")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0024:
        description "chapters/26/script-ch26_2.rpy:316 …"
        $ qa_reset_state()
        run Jump("ch26_2_scene_946")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0025:
        description "chapters/26/script-ch26_2.rpy:483 Вот как…"
        $ qa_reset_state()
        run Jump("ch26_2_scene_950")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0026:
        description "chapters/26/script-ch26_2.rpy:508 …"
        $ qa_reset_state()
        run Jump("ch26_2_scene_950")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0027:
        description "chapters/26/script-ch26_2.rpy:555 …"
        $ qa_reset_state()
        run Jump("ch26_2_scene_951")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0028:
        description "chapters/26/script-ch26_2.rpy:566 Мм…"
        $ qa_reset_state()
        run Jump("ch26_2_scene_951")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0029:
        description "chapters/26/script-ch26_2.rpy:596 Кирхе!"
        $ qa_reset_state()
        run Jump("ch26_2_scene_951")
        advance until "Кирхе!" timeout 60.0
        assert "Кирхе!"
    testcase d_0030:
        description "chapters/26/script-ch26_2.rpy:612 У-у."
        $ qa_reset_state()
        run Jump("ch26_2_scene_951")
        advance until "У-у." timeout 60.0
        assert "У-у."
    testcase d_0031:
        description "chapters/26/script-ch26_2.rpy:634 Вот как…"
        $ qa_reset_state()
        run Jump("ch26_2_scene_951")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0032:
        description "chapters/26/script-ch26_2.rpy:731 …"
        $ qa_reset_state()
        run Jump("ch26_2_scene_951")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0033:
        description "chapters/26/script-ch26_2.rpy:745 Ммм…"
        $ qa_reset_state()
        run Jump("ch26_2_scene_951")
        advance until "Ммм…" timeout 60.0
        assert "Ммм…"
    testcase d_0034:
        description "chapters/26/script-ch26_3.rpy:29 Простите."
        $ qa_reset_state()
        run Jump("ch26_3_scene_955")
        advance until "Простите." timeout 60.0
        assert "Простите."
    testcase d_0035:
        description "chapters/26/script-ch26_3.rpy:46 …"
        $ qa_reset_state()
        run Jump("ch26_3_scene_955")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0036:
        description "chapters/26/script-ch26_3.rpy:79 А-а!?"
        $ qa_reset_state()
        run Jump("ch26_3_scene_955")
        advance until "А-а!?" timeout 60.0
        assert "А-а!?"
    testcase d_0037:
        description "chapters/26/script-ch26_3.rpy:84 …"
        $ qa_reset_state()
        run Jump("ch26_3_scene_955")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0038:
        description "chapters/26/script-ch26_3.rpy:176 …!?"
        $ qa_reset_state()
        run Jump("ch26_3_scene_956")
        advance until "…!?" timeout 60.0
        assert "…!?"
    testcase d_0039:
        description "chapters/26/script-ch26_3.rpy:198 …"
        $ qa_reset_state()
        run Jump("ch26_3_scene_956")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0040:
        description "chapters/26/script-ch26_3.rpy:225 …"
        $ qa_reset_state()
        run Jump("ch26_3_scene_956")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0041:
        description "chapters/26/script-ch26_3.rpy:313 …"
        $ qa_reset_state()
        run Jump("ch26_3_scene_956")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0042:
        description "chapters/26/script-ch26_3.rpy:431 Мм…"
        $ qa_reset_state()
        run Jump("ch26_3_scene_959")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0043:
        description "chapters/26/script-ch26_3.rpy:542 …!?"
        $ qa_reset_state()
        run Jump("ch26_3_scene_961")
        advance until "…!?" timeout 60.0
        assert "…!?"
    testcase d_0044:
        description "chapters/26/script-ch26_4.rpy:35 …"
        $ qa_reset_state()
        run Jump("ch26_4_scene_965")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0045:
        description "chapters/26/script-ch26_4.rpy:47 …"
        $ qa_reset_state()
        run Jump("ch26_4_scene_965")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0046:
        description "chapters/26/script-ch26_4.rpy:279 …"
        $ qa_reset_state()
        run Jump("ch26_4_scene_966")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0047:
        description "chapters/26/script-ch26_4.rpy:310 …"
        $ qa_reset_state()
        run Jump("ch26_4_scene_966")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0048:
        description "chapters/26/script-ch26_4.rpy:314 …"
        $ qa_reset_state()
        run Jump("ch26_4_scene_966")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0049:
        description "chapters/26/script-ch26_4.rpy:334 Понятно. Спасибо."
        $ qa_reset_state()
        run Jump("ch26_4_scene_966")
        advance until "Понятно. Спасибо." timeout 60.0
        assert "Понятно. Спасибо."
    testcase d_0050:
        description "chapters/26/script-ch26_4.rpy:403 …"
        $ qa_reset_state()
        run Jump("ch26_4_scene_966")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0051:
        description "chapters/26/script-ch26_4.rpy:412 Нет, ничего."
        $ qa_reset_state()
        run Jump("ch26_4_scene_966")
        advance until "Нет, ничего." timeout 60.0
        assert "Нет, ничего."
    testcase d_0052:
        description "chapters/26/script-ch26_4.rpy:422 Мм…"
        $ qa_reset_state()
        run Jump("ch26_4_scene_966")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0053:
        description "chapters/26/script-ch26_4.rpy:552 Вот как?"
        $ qa_reset_state()
        run Jump("ch26_4_scene_966")
        advance until "Вот как?" timeout 60.0
        assert "Вот как?"
    testcase d_0054:
        description "chapters/26/script-ch26_4.rpy:588 Вот как…"
        $ qa_reset_state()
        run Jump("ch26_4_scene_966")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0055:
        description "chapters/26/script-ch26_4b.rpy:31 Как ваше самочувствие?"
        $ qa_reset_state()
        run Jump("ch26_4b_scene_967")
        advance until "Как ваше самочувствие?" timeout 60.0
        assert "Как ваше самочувствие?"
    testcase d_0056:
        description "chapters/26/script-ch26_4b.rpy:43 Ага."
        $ qa_reset_state()
        run Jump("ch26_4b_scene_967")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_0057:
        description "chapters/26/script-ch26_4b.rpy:51 Ага."
        $ qa_reset_state()
        run Jump("ch26_4b_scene_967")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_0058:
        description "chapters/26/script-ch26_4b.rpy:239 Ч-чего?"
        $ qa_reset_state()
        run Jump("ch26_4b_scene_969")
        advance until "Ч-чего?" timeout 60.0
        assert "Ч-чего?"
    testcase d_0059:
        description "chapters/26/script-ch26_5.rpy:31 …"
        $ qa_reset_state()
        run Jump("ch26_5_scene_1219")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0060:
        description "chapters/26/script-ch26_5.rpy:223 …"
        $ qa_reset_state()
        run Jump("ch26_5_scene_1223")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0061:
        description "chapters/26/script-ch26_5.rpy:240 …"
        $ qa_reset_state()
        run Jump("ch26_5_scene_1223")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0062:
        description "chapters/26/script-ch26_5.rpy:259 …"
        $ qa_reset_state()
        run Jump("ch26_5_scene_1223")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0063:
        description "chapters/26/script-ch26_5.rpy:267 …"
        $ qa_reset_state()
        run Jump("ch26_5_scene_1223")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0064:
        description "chapters/26/script-ch26_5.rpy:298 …"
        $ qa_reset_state()
        run Jump("ch26_5_scene_1223")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0065:
        description "chapters/26/script-ch26_5.rpy:319 …"
        $ qa_reset_state()
        run Jump("ch26_5_scene_1223")
        advance until "…" timeout 60.0
        assert "…"
