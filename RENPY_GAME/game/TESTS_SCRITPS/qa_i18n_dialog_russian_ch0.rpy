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
        advance until "Докладываю! На улице, выходящей на главный проспект, несколько раз сработала взрывчатка." timeout 60.0
        assert "Докладываю! На улице, выходящей на главный проспект, несколько раз сработала взрывчатка."
    testcase d_0002:
        description "chapters/0/script-ch0.rpy:19 Поторопись и отправь пожарный расчёт. Нельзя"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Скорее отправь туда пожарный расчёт! Не допусти, чтобы огонь причинил ещё больше вреда!" timeout 60.0
        assert "Скорее отправь туда пожарный расчёт! Не допусти, чтобы огонь причинил ещё больше вреда!"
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
        description "chapters/0/script-ch0.rpy:37 Командир! Он на крыше вон того особняка!"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Командир! Он на крыше вон того особняка!" timeout 60.0
        assert "Командир! Он на крыше вон того особняка!"
    testcase d_0007:
        description "chapters/0/script-ch0.rpy:43 На сегодня хватит. Поторопитесь потушить пож"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "На сегодня хватит. А вы бы поторопились пожар потушить." timeout 60.0
        assert "На сегодня хватит. А вы бы поторопились пожар потушить."
    testcase d_0008:
        description "chapters/0/script-ch0.rpy:46 Эй, ты! Чего ты добиваешься?!"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Эй, ты! Чего ты добиваешься?!" timeout 60.0
        assert "Эй, ты! Чего ты добиваешься?!"
    testcase d_0009:
        description "chapters/0/script-ch0.rpy:49 Цель? Разрушить все устои, на которых держит"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Чего я добиваюсь? Хочу разрушить все устои этой страны!" timeout 60.0
        assert "Чего я добиваюсь? Хочу разрушить все устои этой страны!"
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
        advance until "Наслаждайтесь своей привычной жизнью, пока можете. Ну, бывайте!" timeout 60.0
        assert "Наслаждайтесь своей привычной жизнью, пока можете. Ну, бывайте!"
    testcase d_0012:
        description "chapters/0/script-ch0.rpy:60 И-исчез!"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "И-исчез!" timeout 60.0
        assert "И-исчез!"
    testcase d_0013:
        description "chapters/0/script-ch0.rpy:63 З-за ним! Немедленно схватите его!"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "З-за ним! Немедленно схватите его!" timeout 60.0
        assert "З-за ним! Немедленно схватите его!"
    testcase d_0014:
        description "chapters/0/script-ch0.rpy:66 Так точно!"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Так точно!" timeout 60.0
        assert "Так точно!"
