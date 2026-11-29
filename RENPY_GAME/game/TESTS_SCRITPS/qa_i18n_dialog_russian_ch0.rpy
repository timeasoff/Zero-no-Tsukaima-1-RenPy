# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 0.
testsuite qa_i18n_dialog_russian_ch0:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/0/script-ch0.rpy:11 Где произошёл взрыв?"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Где произошёл взрыв?" timeout 60.0
        assert "Где произошёл взрыв?"
    testcase d_0001:
        description "chapters/0/script-ch0.rpy:16 Докладываю! На улице, выходящей на главный п"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Докладываю! На улице, выходящей на главный проспект, зафиксировано несколько взрывов с применением взрывчатки." timeout 60.0
        assert "Докладываю! На улице, выходящей на главный проспект, зафиксировано несколько взрывов с применением взрывчатки."
    testcase d_0002:
        description "chapters/0/script-ch0.rpy:19 Поторопись и отправь пожарный расчёт. Нельзя"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Поторопись и отправь пожарный расчёт. Нельзя допустить дальнейший ущерб." timeout 60.0
        assert "Поторопись и отправь пожарный расчёт. Нельзя допустить дальнейший ущерб."
    testcase d_0003:
        description "chapters/0/script-ch0.rpy:22 Так точно!"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Так точно!" timeout 60.0
        assert "Так точно!"
    testcase d_0004:
        description "chapters/0/script-ch0.rpy:28 Ха-ха-ха. Вы всегда так усердно трудитесь."
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Ха-ха-ха. Вы всегда так усердно трудитесь." timeout 60.0
        assert "Ха-ха-ха. Вы всегда так усердно трудитесь."
    testcase d_0005:
        description "chapters/0/script-ch0.rpy:33 Где он?"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Где он?" timeout 60.0
        assert "Где он?"
    testcase d_0006:
        description "chapters/0/script-ch0.rpy:37 Командир! Он в том особняке."
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Командир! Он в том особняке." timeout 60.0
        assert "Командир! Он в том особняке."
    testcase d_0007:
        description "chapters/0/script-ch0.rpy:43 На сегодня хватит. Поторопитесь потушить пож"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "На сегодня хватит. Поторопитесь потушить пожар." timeout 60.0
        assert "На сегодня хватит. Поторопитесь потушить пожар."
    testcase d_0008:
        description "chapters/0/script-ch0.rpy:46 Ты… Какова твоя цель?"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Ты… Какова твоя цель?" timeout 60.0
        assert "Ты… Какова твоя цель?"
    testcase d_0009:
        description "chapters/0/script-ch0.rpy:49 Цель? Разрушить все устои, на которых держит"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Цель? Разрушить все устои, на которых держится эта страна." timeout 60.0
        assert "Цель? Разрушить все устои, на которых держится эта страна."
    testcase d_0010:
        description "chapters/0/script-ch0.rpy:52 Ха?"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0011:
        description "chapters/0/script-ch0.rpy:55 А до тех пор вам остаётся лишь ценить свою о"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "А до тех пор вам остаётся лишь ценить свою обыденную жизнь, верно?" timeout 60.0
        assert "А до тех пор вам остаётся лишь ценить свою обыденную жизнь, верно?"
    testcase d_0012:
        description "chapters/0/script-ch0.rpy:60 Он… только что исчез?"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Он… только что исчез?" timeout 60.0
        assert "Он… только что исчез?"
    testcase d_0013:
        description "chapters/0/script-ch0.rpy:63 Эй! Немедленно задержите его!"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Эй! Немедленно задержите его!" timeout 60.0
        assert "Эй! Немедленно задержите его!"
    testcase d_0014:
        description "chapters/0/script-ch0.rpy:66 Так точно!"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Так точно!" timeout 60.0
        assert "Так точно!"
