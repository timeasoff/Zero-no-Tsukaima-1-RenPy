# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 10.
testsuite qa_i18n_dialog_russian_ch10:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/10/script-ch10_1.rpy:79 Хорошо."
        $ qa_reset_state()
        run Jump("ch10")
        advance until "Хорошо." timeout 60.0
        assert "Хорошо."
    testcase d_0001:
        description "chapters/10/script-ch10_1.rpy:95 …"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0002:
        description "chapters/10/script-ch10_1.rpy:105 …"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0003:
        description "chapters/10/script-ch10_1.rpy:125 А, Хирага-кун!"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "А, Хирага-кун!" timeout 60.0
        assert "А, Хирага-кун!"
    testcase d_0004:
        description "chapters/10/script-ch10_1.rpy:266 …"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0005:
        description "chapters/10/script-ch10_1.rpy:270 Слушай, Хирага-кун."
        $ qa_reset_state()
        run Jump("ch10")
        advance until "Слушай, Хирага-кун." timeout 60.0
        assert "Слушай, Хирага-кун."
    testcase d_0006:
        description "chapters/10/script-ch10_1.rpy:274 А?"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "А?" timeout 60.0
        assert "А?"
    testcase d_0007:
        description "chapters/10/script-ch10_1.rpy:317 А?"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "А?" timeout 60.0
        assert "А?"
    testcase d_0008:
        description "chapters/10/script-ch10_1.rpy:372 У-угу."
        $ qa_reset_state()
        run Jump("ch10")
        advance until "У-угу." timeout 60.0
        assert "У-угу."
    testcase d_0009:
        description "chapters/10/script-ch10_1.rpy:393 Д-да!"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "Д-да!" timeout 60.0
        assert "Д-да!"
    testcase d_0010:
        description "chapters/10/script-ch10_1.rpy:457 …"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0011:
        description "chapters/10/script-ch10_1.rpy:460 …"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0012:
        description "chapters/10/script-ch10_1.rpy:527 …"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0013:
        description "chapters/10/script-ch10_1.rpy:850 Э, неужели?"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "Э, неужели?" timeout 60.0
        assert "Э, неужели?"
    testcase d_0014:
        description "chapters/10/script-ch10_1.rpy:866 А-а, понятно…"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "А-а, понятно…" timeout 60.0
        assert "А-а, понятно…"
    testcase d_0015:
        description "chapters/10/script-ch10_1.rpy:1090 Н-да…"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "Н-да…" timeout 60.0
        assert "Н-да…"
    testcase d_0016:
        description "chapters/10/script-ch10_1.rpy:1133 Простите."
        $ qa_reset_state()
        run Jump("ch10")
        advance until "Простите." timeout 60.0
        assert "Простите."
    testcase d_0017:
        description "chapters/10/script-ch10_1.rpy:1145 Вот как?"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "Вот как?" timeout 60.0
        assert "Вот как?"
    testcase d_0018:
        description "chapters/10/script-ch10_1.rpy:1217 …"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0019:
        description "chapters/10/script-ch10_2.rpy:88 И-извините."
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "И-извините." timeout 60.0
        assert "И-извините."
    testcase d_0020:
        description "chapters/10/script-ch10_2.rpy:156 И-извините."
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "И-извините." timeout 60.0
        assert "И-извините."
    testcase d_0021:
        description "chapters/10/script-ch10_2.rpy:233 Да, поняла."
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "Да, поняла." timeout 60.0
        assert "Да, поняла."
    testcase d_0022:
        description "chapters/10/script-ch10_2.rpy:291 А, Хирага-кун!"
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "А, Хирага-кун!" timeout 60.0
        assert "А, Хирага-кун!"
    testcase d_0023:
        description "chapters/10/script-ch10_2.rpy:462 Ну, это правда."
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "Ну, это правда." timeout 60.0
        assert "Ну, это правда."
    testcase d_0024:
        description "chapters/10/script-ch10_2.rpy:490 А-а…"
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "А-а…" timeout 60.0
        assert "А-а…"
    testcase d_0025:
        description "chapters/10/script-ch10_2.rpy:494 Да."
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0026:
        description "chapters/10/script-ch10_2.rpy:559 Да."
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0027:
        description "chapters/10/script-ch10_2.rpy:653 Да."
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "Да." timeout 60.0
        assert "Да."
