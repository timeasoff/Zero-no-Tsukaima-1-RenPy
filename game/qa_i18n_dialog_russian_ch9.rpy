# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 9.
testsuite qa_i18n_dialog_russian_ch9:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/9/script-ch9_1.rpy:96 …"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0001:
        description "chapters/9/script-ch9_1.rpy:160 Вот как?"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "Вот как?" timeout 60.0
        assert "Вот как?"
    testcase d_0002:
        description "chapters/9/script-ch9_1.rpy:216 Д-да."
        $ qa_reset_state()
        run Jump("ch9")
        advance until "Д-да." timeout 60.0
        assert "Д-да."
    testcase d_0003:
        description "chapters/9/script-ch9_1.rpy:257 А-а!?"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "А-а!?" timeout 60.0
        assert "А-а!?"
    testcase d_0004:
        description "chapters/9/script-ch9_1.rpy:291 Ха?"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0005:
        description "chapters/9/script-ch9_1.rpy:341 Ха?"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0006:
        description "chapters/9/script-ch9_1.rpy:351 Да, пожалуй."
        $ qa_reset_state()
        run Jump("ch9")
        advance until "Да, пожалуй." timeout 60.0
        assert "Да, пожалуй."
    testcase d_0007:
        description "chapters/9/script-ch9_1.rpy:640 Ха?"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
