# Сгенерировано tools/qa_generate_i18n_tests.py — russian: перевод варианта обязан отображаться.
testsuite qa_i18n_russian:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase i18n_0000:
        description "chapters/1/script-ch1_1.rpy:125 [russian] Думаю, неплохо!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        assert "По-моему, здорово!"
        click "По-моему, здорово!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0001:
        description "chapters/1/script-ch1_1.rpy:125 [russian] Мне всё равно."
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        assert "Мне всё равно."
        click "Мне всё равно."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0002:
        description "chapters/1/script-ch1_1.rpy:125 [russian] Ужасно!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        assert "А то, что я мучаюсь!"
        click "А то, что я мучаюсь!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0003:
        description "chapters/1/script-ch1_1.rpy:375 [russian] Дай мне немного подумать."
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Дай мне немного подумать."
        click "Дай мне немного подумать."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0004:
        description "chapters/1/script-ch1_1.rpy:375 [russian] Как бы не так!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Как бы не так!"
        click "Как бы не так!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0005:
        description "chapters/1/script-ch1_1.rpy:375 [russian] Понял… отдам её."
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Ладно, отдам её."
        click "Ладно, отдам её."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0006:
        description "chapters/1/script-ch1_1.rpy:582 [russian] Не припоминаю."
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Не припоминаю."
        click "Не припоминаю."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0007:
        description "chapters/1/script-ch1_1.rpy:582 [russian] Я ничего не делал!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Я ничего не делал!"
        click "Я ничего не делал!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0008:
        description "chapters/1/script-ch1_10.rpy:93 [russian] Ты очень красивая."
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until screen "choice" timeout 30.0
        assert "Ты очень красивая."
        click "Ты очень красивая."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0009:
        description "chapters/1/script-ch1_10.rpy:93 [russian] Не очень понимаю."
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until screen "choice" timeout 30.0
        assert "Не очень понимаю."
        click "Не очень понимаю."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0010:
        description "chapters/1/script-ch1_10.rpy:93 [russian] Ты не похожа на Луизу."
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until screen "choice" timeout 30.0
        assert "Ты не похожа на Луизу."
        click "Ты не похожа на Луизу."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0011:
        description "chapters/1/script-ch1_10.rpy:239 [russian] Из тебя получится отличная жена."
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until screen "choice" timeout 30.0
        assert "Из тебя получится отличная жена."
        click "Из тебя получится отличная жена."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0012:
        description "chapters/1/script-ch1_10.rpy:239 [russian] Это вкусно?"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until screen "choice" timeout 30.0
        assert "Это вкусно?"
        click "Это вкусно?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0013:
        description "chapters/1/script-ch1_10.rpy:239 [russian] Значит, ты экономная."
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until screen "choice" timeout 30.0
        assert "А ты экономная."
        click "А ты экономная."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0014:
        description "chapters/1/script-ch1_10.rpy:391 [russian] Давай я буду переворачивать страницы."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until screen "choice" timeout 30.0
        assert "Давай я буду переворачивать страницы."
        click "Давай я буду переворачивать страницы."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0015:
        description "chapters/1/script-ch1_10.rpy:391 [russian] Давай я помассирую тебе плечи."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until screen "choice" timeout 30.0
        assert "Давай я помассирую тебе плечи."
        click "Давай я помассирую тебе плечи."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0016:
        description "chapters/1/script-ch1_10.rpy:391 [russian] Давай я возьму тебя на руки."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until screen "choice" timeout 30.0
        assert "Давай я возьму тебя на руки."
        click "Давай я возьму тебя на руки."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0017:
        description "chapters/1/script-ch1_10.rpy:695 [russian] Какие мужчины тебе нравятся?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until screen "choice" timeout 30.0
        assert "Какие мужчины тебе нравятся?"
        click "Какие мужчины тебе нравятся?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0018:
        description "chapters/1/script-ch1_10.rpy:695 [russian] Что ты обо мне думаешь?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until screen "choice" timeout 30.0
        assert "Что ты обо мне думаешь?"
        click "Что ты обо мне думаешь?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0019:
        description "chapters/1/script-ch1_10.rpy:695 [russian] Ты когда-нибудь по-настоящему влюблялась"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until screen "choice" timeout 30.0
        assert "Ты хоть раз влюблялась по-настоящему?"
        click "Ты хоть раз влюблялась по-настоящему?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0020:
        description "chapters/1/script-ch1_10.rpy:866 [russian] Ты гуляла на улице."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until screen "choice" timeout 30.0
        assert "Ты гуляла на улице."
        click "Ты гуляла на улице."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0021:
        description "chapters/1/script-ch1_10.rpy:866 [russian] Не знаю."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until screen "choice" timeout 30.0
        assert "Не знаю."
        click "Не знаю."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0022:
        description "chapters/1/script-ch1_10.rpy:866 [russian] Ты смотрела на ночное небо."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until screen "choice" timeout 30.0
        assert "Ты смотрела на ночное небо."
        click "Ты смотрела на ночное небо."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0023:
        description "chapters/1/script-ch1_2.rpy:85 [russian] Свалить на Луизу"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until screen "choice" timeout 30.0
        assert "Пусть объяснит Луиза"
        click "Пусть объяснит Луиза"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0024:
        description "chapters/1/script-ch1_2.rpy:85 [russian] Попытаться выкрутиться самому"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until screen "choice" timeout 30.0
        assert "Попытаться выкрутиться самому"
        click "Попытаться выкрутиться самому"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0025:
        description "chapters/1/script-ch1_2.rpy:85 [russian] Свалить на Сиесту"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until screen "choice" timeout 30.0
        assert "Пусть объяснит Сиеста"
        click "Пусть объяснит Сиеста"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0026:
        description "chapters/1/script-ch1_3.rpy:90 [russian] Наверное, так и есть."
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "Наверное, так и есть."
        click "Наверное, так и есть."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0027:
        description "chapters/1/script-ch1_3.rpy:90 [russian] Вряд ли это просто совпадение."
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "Может, это просто совпадение."
        click "Может, это просто совпадение."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0028:
        description "chapters/1/script-ch1_3.rpy:90 [russian] Не знаю точно."
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "Не знаю точно."
        click "Не знаю точно."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0029:
        description "chapters/1/script-ch1_3.rpy:239 [russian] Ага, хочу вернуться."
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "Ага, хочу вернуться."
        click "Ага, хочу вернуться."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0030:
        description "chapters/1/script-ch1_3.rpy:239 [russian] Я уже забыл про свой мир."
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "Я уже забыл про свой мир."
        click "Я уже забыл про свой мир."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0031:
        description "chapters/1/script-ch1_3.rpy:239 [russian] Не знаю точно."
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "Не знаю точно."
        click "Не знаю точно."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0032:
        description "chapters/1/script-ch1_3.rpy:379 [russian] Откуда ты узнала!?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "Откуда ты узнала!?"
        click "Откуда ты узнала!?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0033:
        description "chapters/1/script-ch1_3.rpy:379 [russian] Почему ты так думаешь?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "Почему ты так думаешь?"
        click "Почему ты так думаешь?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0034:
        description "chapters/1/script-ch1_3.rpy:379 [russian] Н-нет, не может этого быть, не правда ли"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "Д-да ты что?!"
        click "Д-да ты что?!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0035:
        description "chapters/1/script-ch1_5.rpy:89 [russian] Луиза просто спросонья!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until screen "choice" timeout 30.0
        assert "Луиза просто спросонья!"
        click "Луиза просто спросонья!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0036:
        description "chapters/1/script-ch1_5.rpy:89 [russian] Тут нужны показания свидетеля!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until screen "choice" timeout 30.0
        assert "Тут нужны показания свидетеля!"
        click "Тут нужны показания свидетеля!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0037:
        description "chapters/1/script-ch1_5.rpy:89 [russian] Разбужу-ка я Луизу, пусть сама все объяс"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until screen "choice" timeout 30.0
        assert "Разбужу-ка я Луизу, пусть сама всё объяснит."
        click "Разбужу-ка я Луизу, пусть сама всё объяснит."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0038:
        description "chapters/1/script-ch1_6.rpy:67 [russian] Спросить у Табиты"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until screen "choice" timeout 30.0
        assert "Спросить у Табиты"
        click "Спросить у Табиты"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0039:
        description "chapters/1/script-ch1_6.rpy:67 [russian] Спросить у Сиесты"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until screen "choice" timeout 30.0
        assert "Спросить у Сиесты"
        click "Спросить у Сиесты"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0040:
        description "chapters/1/script-ch1_6.rpy:67 [russian] Спросить у Луизы"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until screen "choice" timeout 30.0
        assert "Спросить у Луизы"
        click "Спросить у Луизы"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0041:
        description "chapters/1/script-ch1_6.rpy:67 [russian] Спросить у Кирхе"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until screen "choice" timeout 30.0
        assert "Спросить у Кирхе"
        click "Спросить у Кирхе"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0042:
        description "chapters/1/script-ch1_6.rpy:434 [russian] Ага."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Ага."
        click "Ага."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0043:
        description "chapters/1/script-ch1_6.rpy:434 [russian] Не-а."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Не-а."
        click "Не-а."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0044:
        description "chapters/1/script-ch1_7.rpy:123 [russian] Нельзя ли что-нибудь предпринять, директ"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until screen "choice" timeout 30.0
        assert "Может, вы что-нибудь придумаете, господин ректор?"
        click "Может, вы что-нибудь придумаете, господин ректор?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0045:
        description "chapters/1/script-ch1_7.rpy:123 [russian] А как насчет комнаты Кирхе?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until screen "choice" timeout 30.0
        assert "А как насчёт комнаты Кирхе?"
        click "А как насчёт комнаты Кирхе?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0046:
        description "chapters/1/script-ch1_7.rpy:123 [russian] Можешь прийти в мою комнату."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until screen "choice" timeout 30.0
        assert "Поживи у меня в комнате."
        click "Поживи у меня в комнате."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0047:
        description "chapters/1/script-ch1_8.rpy:168 [russian] Посмотреть, что в книге"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "Посмотреть, что в книге"
        click "Посмотреть, что в книге"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0048:
        description "chapters/1/script-ch1_8.rpy:168 [russian] Выхватить книгу"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "Выхватить книгу"
        click "Выхватить книгу"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0049:
        description "chapters/1/script-ch1_8.rpy:168 [russian] Расспросить о книге"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "Расспросить о книге"
        click "Расспросить о книге"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0050:
        description "chapters/1/script-ch1_8.rpy:347 [russian] Поступить по-джентльменски и закрыть гла"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "Поступить по-джентльменски и закрыть глаза."
        click "Поступить по-джентльменски и закрыть глаза."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0051:
        description "chapters/1/script-ch1_8.rpy:347 [russian] Использовать момент и изучить всё как сл"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "Улучить момент и как следует всё рассмотреть."
        click "Улучить момент и как следует всё рассмотреть."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0052:
        description "chapters/1/script-ch1_8.rpy:347 [russian] Отчитать её."
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "Отчитать её."
        click "Отчитать её."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0053:
        description "chapters/1/script-ch1_8.rpy:598 [russian] Думал, может, немного прибрать в комнате"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "Думал, может, немного прибрать в комнате…"
        click "Думал, может, немного прибрать в комнате…"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0054:
        description "chapters/1/script-ch1_8.rpy:598 [russian] Да просто так."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "Да просто так."
        click "Да просто так."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0055:
        description "chapters/1/script-ch1_8.rpy:598 [russian] Мне нужно кое-что спросить у Харуны, и п"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "Мне нужно кое-что спросить у Харуны, и поскорее…"
        click "Мне нужно кое-что спросить у Харуны, и поскорее…"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0056:
        description "chapters/1/script-ch1_9.rpy:83 [russian] Ну нельзя ли как-нибудь это уладить?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until screen "choice" timeout 30.0
        assert "Ну нельзя ли как-нибудь это уладить?"
        click "Ну нельзя ли как-нибудь это уладить?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0057:
        description "chapters/1/script-ch1_9.rpy:83 [russian] Не говори таких ужасных вещей!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until screen "choice" timeout 30.0
        assert "Не говори таких ужасных вещей!"
        click "Не говори таких ужасных вещей!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0058:
        description "chapters/1/script-ch1_9.rpy:267 [russian] А не упустили ли мы что-то из виду?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "А не упустили ли мы что-то из виду?"
        click "А не упустили ли мы что-то из виду?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0059:
        description "chapters/1/script-ch1_9.rpy:267 [russian] Неужели она попала в этот мир случайно?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Неужели она попала в этот мир случайно?"
        click "Неужели она попала в этот мир случайно?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0060:
        description "chapters/11/script-ch11_2.rpy:397 [russian] Ну что ж, постарайся."
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until screen "choice" timeout 30.0
        assert "Ну что ж, постарайся."
        click "Ну что ж, постарайся."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0061:
        description "chapters/11/script-ch11_2.rpy:397 [russian] Я буду писать письма."
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until screen "choice" timeout 30.0
        assert "Я буду писать письма."
        click "Я буду писать письма."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0062:
        description "chapters/11/script-ch11_2.rpy:397 [russian] Всё хорошо, мы ещё встретимся."
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until screen "choice" timeout 30.0
        assert "Всё хорошо, мы ещё встретимся."
        click "Всё хорошо, мы ещё встретимся."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0063:
        description "chapters/13/script-ch13_1.rpy:954 [russian] Перед замком"
        $ qa_reset_state()
        run Jump("ch13_1_scene_563")
        advance until screen "choice" timeout 30.0
        assert "Перед замком"
        click "Перед замком"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0064:
        description "chapters/14/script-ch14_1.rpy:562 [russian] Перед замком"
        $ qa_reset_state()
        run Jump("ch14_1_scene_588")
        advance until screen "choice" timeout 30.0
        assert "Перед замком"
        click "Перед замком"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0065:
        description "chapters/2/script-ch2_1.rpy:88 [russian] Не уснула из-за бессонной ночи или чего-"
        $ qa_reset_state()
        run Jump("ch2")
        advance until screen "choice" timeout 30.0
        assert "Ты что, всю ночь не спала?"
        click "Ты что, всю ночь не спала?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0066:
        description "chapters/2/script-ch2_1.rpy:88 [russian] Не спалось из-за нашей гостьи?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until screen "choice" timeout 30.0
        assert "Не спалось из-за нашей гостьи?"
        click "Не спалось из-за нашей гостьи?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0067:
        description "chapters/2/script-ch2_1.rpy:88 [russian] Не уснула из-за того, что следила за мно"
        $ qa_reset_state()
        run Jump("ch2")
        advance until screen "choice" timeout 30.0
        assert "Всю ночь за мной следила?"
        click "Всю ночь за мной следила?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0068:
        description "chapters/2/script-ch2_1.rpy:399 [russian] Мы тоже пойдём его ловить?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Мы тоже пойдём его ловить?"
        click "Мы тоже пойдём его ловить?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0069:
        description "chapters/2/script-ch2_1.rpy:399 [russian] Я бы позавтракал"
        $ qa_reset_state()
        run Jump("ch2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Я бы позавтракал"
        click "Я бы позавтракал"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0070:
        description "chapters/2/script-ch2_2.rpy:30 [russian] Вернуться в комнату"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until screen "choice" timeout 30.0
        assert "Вернуться в комнату"
        click "Вернуться в комнату"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0071:
        description "chapters/2/script-ch2_2.rpy:30 [russian] Остаться на занятиях"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until screen "choice" timeout 30.0
        assert "Остаться на занятиях"
        click "Остаться на занятиях"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0072:
        description "chapters/2/script-ch2_2.rpy:30 [russian] Как же поступить…"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until screen "choice" timeout 30.0
        assert "Как же поступить…"
        click "Как же поступить…"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0073:
        description "chapters/2/script-ch2_2.rpy:275 [russian] Я беспокоился о Харуне"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until screen "choice" timeout 30.0
        assert "Я беспокоился о Харуне"
        click "Я беспокоился о Харуне"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0074:
        description "chapters/2/script-ch2_2.rpy:275 [russian] Я пришёл за забытой вещью"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until screen "choice" timeout 30.0
        assert "Я пришёл за забытой вещью"
        click "Я пришёл за забытой вещью"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0075:
        description "chapters/2/script-ch2_2.rpy:435 [russian] Я ходил проведать Харуну"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until screen "choice" timeout 30.0
        assert "Я ходил проведать Харуну"
        click "Я ходил проведать Харуну"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0076:
        description "chapters/2/script-ch2_2.rpy:435 [russian] Я ходил за Дерфлингером"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until screen "choice" timeout 30.0
        assert "Я ходил за Дерфлингером"
        click "Я ходил за Дерфлингером"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0077:
        description "chapters/2/script-ch2_2.rpy:435 [russian] Я ходил в туалет"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until screen "choice" timeout 30.0
        assert "Я ходил в туалет"
        click "Я ходил в туалет"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0078:
        description "chapters/2/script-ch2_3.rpy:82 [russian] Перестань, Луиза"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until screen "choice" timeout 30.0
        assert "Перестань, Луиза"
        click "Перестань, Луиза"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0079:
        description "chapters/2/script-ch2_3.rpy:82 [russian] Перестань, Кирхе"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until screen "choice" timeout 30.0
        assert "Перестань, Кирхе"
        click "Перестань, Кирхе"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0080:
        description "chapters/2/script-ch2_3.rpy:82 [russian] Профессор, остановите их"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until screen "choice" timeout 30.0
        assert "Профессор, остановите их"
        click "Профессор, остановите их"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0081:
        description "chapters/2/script-ch2_4b.rpy:69 [russian] А я-то знаю."
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "А я-то знаю."
        click "А я-то знаю."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0082:
        description "chapters/2/script-ch2_4b.rpy:69 [russian] Не беспокойся об этом."
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "Не беспокойся об этом."
        click "Не беспокойся об этом."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0083:
        description "chapters/2/script-ch2_4b.rpy:231 [russian] К нам кто-то пробрался."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "К нам кто-то пробрался."
        click "К нам кто-то пробрался."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0084:
        description "chapters/2/script-ch2_4b.rpy:231 [russian] Луиза опять дел натворила."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "Луиза опять дел натворила."
        click "Луиза опять дел натворила."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0085:
        description "chapters/2/script-ch2_4b.rpy:231 [russian] Я тоже не знаю."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "Я тоже не знаю."
        click "Я тоже не знаю."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0086:
        description "chapters/2/script-ch2_4c.rpy:58 [russian] Я бы за любого волновался."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "Я бы за любого волновался."
        click "Я бы за любого волновался."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0087:
        description "chapters/2/script-ch2_4c.rpy:58 [russian] Да я за тебя и не волнуюсь."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "Да я за тебя и не волнуюсь."
        click "Да я за тебя и не волнуюсь."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0088:
        description "chapters/2/script-ch2_4c.rpy:209 [russian] Без особой причины."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "Без особой причины."
        click "Без особой причины."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0089:
        description "chapters/2/script-ch2_4c.rpy:400 [russian] Только не попадайся другим на глаза."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "Только не попадайся другим на глаза."
        click "Только не попадайся другим на глаза."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0090:
        description "chapters/2/script-ch2_4c.rpy:400 [russian] Просто сиди тихо, ладно?"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "Просто сиди тихо, ладно?"
        click "Просто сиди тихо, ладно?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0091:
        description "chapters/2/script-ch2_5b.rpy:46 [russian] Я что-то не так сказал?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "Я что-то не так сказал?"
        click "Я что-то не так сказал?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0092:
        description "chapters/2/script-ch2_5b.rpy:46 [russian] Тебе страшно оставаться одной?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "Тебе страшно оставаться одной?"
        click "Тебе страшно оставаться одной?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0093:
        description "chapters/2/script-ch2_5b.rpy:46 [russian] Где-нибудь болит?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "Где-нибудь болит?"
        click "Где-нибудь болит?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0094:
        description "chapters/2/script-ch2_5b.rpy:196 [russian] Похоже, я разозлил её из-за Харуны."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "Похоже, я разозлил её из-за Харуны."
        click "Похоже, я разозлил её из-за Харуны."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0095:
        description "chapters/2/script-ch2_5b.rpy:196 [russian] Луиза опять вспылила."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "Луиза опять вспылила."
        click "Луиза опять вспылила."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0096:
        description "chapters/2/script-ch2_5b.rpy:196 [russian] Я и сам не очень понимаю."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "Я и сам не очень понимаю."
        click "Я и сам не очень понимаю."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0097:
        description "chapters/2/script-ch2_5b.rpy:387 [russian] Что ты делала?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "Что ты делала?"
        click "Что ты делала?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0098:
        description "chapters/2/script-ch2_5b.rpy:387 [russian] Почему ты открыла мне дверь?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "Почему ты открыла мне дверь?"
        click "Почему ты открыла мне дверь?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0099:
        description "chapters/2/script-ch2_5b.rpy:387 [russian] Ты правда не знаешь, где Луиза?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "Ты правда не знаешь, где Луиза?"
        click "Ты правда не знаешь, где Луиза?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0100:
        description "chapters/2/script-ch2_6.rpy:88 [russian] Что-нибудь случилось с Луизой?"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until screen "choice" timeout 30.0
        assert "Что-нибудь случилось с Луизой?"
        click "Что-нибудь случилось с Луизой?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0101:
        description "chapters/2/script-ch2_6.rpy:88 [russian] О чём вы разговаривали?"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until screen "choice" timeout 30.0
        assert "О чём вы разговаривали?"
        click "О чём вы разговаривали?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0102:
        description "chapters/2/script-ch2_6.rpy:88 [russian] Отнесёшь посуду обратно?"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until screen "choice" timeout 30.0
        assert "Отнесёшь посуду обратно?"
        click "Отнесёшь посуду обратно?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0103:
        description "chapters/2/script-ch2_6.rpy:315 [russian] И что именно должно вырасти?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until screen "choice" timeout 30.0
        assert "И что именно должно вырасти?"
        click "И что именно должно вырасти?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0104:
        description "chapters/2/script-ch2_6.rpy:315 [russian] Дай и мне."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until screen "choice" timeout 30.0
        assert "Дай и мне."
        click "Дай и мне."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0105:
        description "chapters/2/script-ch2_7.rpy:58 [russian] Не, я лучше воздержусь."
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until screen "choice" timeout 30.0
        assert "Не, я лучше воздержусь."
        click "Не, я лучше воздержусь."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0106:
        description "chapters/2/script-ch2_7.rpy:58 [russian] Давай, будет весело!"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until screen "choice" timeout 30.0
        assert "Давай, будет весело!"
        click "Давай, будет весело!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0107:
        description "chapters/2/script-ch2_7.rpy:302 [russian] Я тебя угощу."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until screen "choice" timeout 30.0
        assert "Я тебя угощу."
        click "Я тебя угощу."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0108:
        description "chapters/2/script-ch2_8.rpy:111 [russian] Рыбалка!"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until screen "choice" timeout 30.0
        assert "Рыбалка!"
        click "Рыбалка!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0109:
        description "chapters/2/script-ch2_8.rpy:111 [russian] Пошли купаться!"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until screen "choice" timeout 30.0
        assert "Пошли купаться!"
        click "Пошли купаться!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0110:
        description "chapters/2/script-ch2_8.rpy:111 [russian] Романтика в тени деревьев!"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until screen "choice" timeout 30.0
        assert "Романтика в тени деревьев!"
        click "Романтика в тени деревьев!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0111:
        description "chapters/2/script-ch2_8.rpy:261 [russian] Дневник, разумеется."
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until screen "choice" timeout 30.0
        assert "Дневник, разумеется."
        click "Дневник, разумеется."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0112:
        description "chapters/28/script-ch28.rpy:256 [russian] Ты меня не выносишь?"
        $ qa_reset_state()
        run Jump("ch28_1_scene_999")
        advance until screen "choice" timeout 30.0
        assert "Ты меня не выносишь?"
        click "Ты меня не выносишь?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0113:
        description "chapters/3/script-ch3_1.rpy:97 [russian] А мне было нормально."
        $ qa_reset_state()
        run Jump("ch3")
        advance until screen "choice" timeout 30.0
        assert "А мне было нормально."
        click "А мне было нормально."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0114:
        description "chapters/3/script-ch3_2.rpy:102 [russian] Может, тебе нездоровится?"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until screen "choice" timeout 30.0
        assert "Может, тебе нездоровится?"
        click "Может, тебе нездоровится?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0115:
        description "chapters/3/script-ch3_2.rpy:102 [russian] Спать хочешь?"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until screen "choice" timeout 30.0
        assert "Спать хочешь?"
        click "Спать хочешь?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0116:
        description "chapters/3/script-ch3_3.rpy:69 [russian] Я мешаюсь?"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Я мешаюсь?"
        click "Я мешаюсь?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0117:
        description "chapters/3/script-ch3_3.rpy:69 [russian] Собралась в ванну?"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Собралась в ванну?"
        click "Собралась в ванну?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0118:
        description "chapters/3/script-ch3_3.rpy:216 [russian] Там что-то такое, что мне трогать нельзя?"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Там что-то такое, что мне трогать нельзя?"
        click "Там что-то такое, что мне трогать нельзя?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0119:
        description "chapters/3/script-ch3_3.rpy:216 [russian] Я тебя чем-то обидел?"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Я тебя чем-то обидел?"
        click "Я тебя чем-то обидел?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0120:
        description "chapters/3/script-ch3_3.rpy:216 [russian] Ты что, тренируешься?"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Ты что, тренируешься?"
        click "Ты что, тренируешься?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0121:
        description "chapters/3/script-ch3_3.rpy:433 [russian] Выходит, всё-таки Луиза?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Выходит, всё-таки Луиза?"
        click "Выходит, всё-таки Луиза?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0122:
        description "chapters/3/script-ch3_3.rpy:433 [russian] Может, всё начинается с Сиесты?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Может, всё начинается с Сиесты?"
        click "Может, всё начинается с Сиесты?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0123:
        description "chapters/3/script-ch3_3.rpy:433 [russian] Может, Кирхе?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Может, Кирхе?"
        click "Может, Кирхе?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0124:
        description "chapters/3/script-ch3_3.rpy:641 [russian] Я вам так неприятен?"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Я вам так неприятен?"
        click "Я вам так неприятен?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0125:
        description "chapters/3/script-ch3_3.rpy:641 [russian] Ты правда не видела Луизу?"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Ты правда не видела Луизу?"
        click "Ты правда не видела Луизу?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0126:
        description "chapters/3/script-ch3_3.rpy:641 [russian] Вы очень заняты чтением?"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Вы очень заняты чтением?"
        click "Вы очень заняты чтением?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0127:
        description "chapters/3/script-ch3_3.rpy:842 [russian] Не стесняйся меня."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Не стесняйся меня."
        click "Не стесняйся меня."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0128:
        description "chapters/3/script-ch3_3.rpy:842 [russian] Тебе сейчас надо как следует отдохнуть."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Тебе сейчас надо как следует отдохнуть."
        click "Тебе сейчас надо как следует отдохнуть."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0129:
        description "chapters/3/script-ch3_3.rpy:842 [russian] Если есть что сказать — говори."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "Если есть что сказать — говори."
        click "Если есть что сказать — говори."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0130:
        description "chapters/3/script-ch3_4.rpy:185 [russian] Ты в порядке, Харуна?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until screen "choice" timeout 30.0
        assert "Ты в порядке, Харуна?"
        click "Ты в порядке, Харуна?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0131:
        description "chapters/3/script-ch3_4.rpy:185 [russian] Сиеста, ты в порядке?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until screen "choice" timeout 30.0
        assert "Сиеста, ты в порядке?"
        click "Сиеста, ты в порядке?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0132:
        description "chapters/3/script-ch3_4.rpy:185 [russian] …А Луиза?!"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until screen "choice" timeout 30.0
        assert "…А Луиза?!"
        click "…А Луиза?!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0133:
        description "chapters/3/script-ch3_4.rpy:463 [russian] Сиеста, это на тебя совсем не похоже."
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until screen "choice" timeout 30.0
        assert "Сиеста, это на тебя совсем не похоже."
        click "Сиеста, это на тебя совсем не похоже."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0134:
        description "chapters/3/script-ch3_5.rpy:580 [russian] Может, потому что ты заняла комнату Луизы?"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until screen "choice" timeout 30.0
        assert "Может, потому что ты заняла комнату Луизы?"
        click "Может, потому что ты заняла комнату Луизы?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0135:
        description "chapters/3/script-ch3_5.rpy:580 [russian] Может, Луиза и остальные так пытались тебя вылечить?"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until screen "choice" timeout 30.0
        assert "Может, Луиза и остальные так пытались тебя вылечить?"
        click "Может, Луиза и остальные так пытались тебя вылечить?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0136:
        description "chapters/3/script-ch3_5.rpy:564 [russian] Хм, не знаю."
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until screen "choice" timeout 30.0
        assert "Хм, не знаю."
        click "Хм, не знаю."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0137:
        description "chapters/3/script-ch3_5.rpy:730 [russian] Да, с удовольствием."
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until screen "choice" timeout 30.0
        assert "Да, с удовольствием."
        click "Да, с удовольствием."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0138:
        description "chapters/3/script-ch3_5.rpy:730 [russian] Как всё утихнет — обязательно."
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until screen "choice" timeout 30.0
        assert "Как всё утихнет — обязательно."
        click "Как всё утихнет — обязательно."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0139:
        description "chapters/3/script-ch3_5.rpy:730 [russian] Я найду время и зайду."
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until screen "choice" timeout 30.0
        assert "Я найду время и зайду."
        click "Я найду время и зайду."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0140:
        description "chapters/3/script-ch3_5.rpy:861 [russian] Прости. Не могу тебе сказать, Монмон."
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until screen "choice" timeout 30.0
        assert "Прости. Не могу тебе сказать, Монмон."
        click "Прости. Не могу тебе сказать, Монмон."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0141:
        description "chapters/3/script-ch3_5.rpy:1021 [russian] Да нет, неважно."
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until screen "choice" timeout 30.0
        assert "Да нет, неважно."
        click "Да нет, неважно."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0142:
        description "chapters/3/script-ch3_5.rpy:1021 [russian] Да, мне просто кое-что от неё нужно."
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until screen "choice" timeout 30.0
        assert "Да, мне просто кое-что от неё нужно."
        click "Да, мне просто кое-что от неё нужно."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0143:
        description "chapters/3/script-ch3_6.rpy:477 [russian] Девушкам не стоит драться на дуэли."
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until screen "choice" timeout 30.0
        assert "Девушкам не стоит драться на дуэли."
        click "Девушкам не стоит драться на дуэли."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0144:
        description "chapters/3/script-ch3_7.rpy:371 [russian] Прости, я немного в шоке…"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until screen "choice" timeout 30.0
        assert "Прости, я немного в шоке…"
        click "Прости, я немного в шоке…"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0145:
        description "chapters/3/script-ch3_7.rpy:560 [russian] Может, угостить их чем-нибудь сладким?"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until screen "choice" timeout 30.0
        assert "Может, угостить их чем-нибудь сладким?"
        click "Может, угостить их чем-нибудь сладким?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0146:
        description "chapters/3/script-ch3_8.rpy:106 [russian] …мне сразу хочется её защитить."
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until screen "choice" timeout 30.0
        assert "…мне сразу хочется её защитить."
        click "…мне сразу хочется её защитить."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0147:
        description "chapters/3/script-ch3_8.rpy:106 [russian] …мне хочется верить ей без оговорок."
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until screen "choice" timeout 30.0
        assert "…мне хочется верить ей без оговорок."
        click "…мне хочется верить ей без оговорок."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0148:
        description "chapters/4/script-ch4_6.rpy:768 [russian] Луиза, ты такая старательная."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "Луиза, ты такая старательная."
        click "Луиза, ты такая старательная."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0149:
        description "chapters/4/script-ch4_6.rpy:764 [russian] Может, посоветоваться с Табитой?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "Может, посоветоваться с Табитой?"
        click "Может, посоветоваться с Табитой?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0150:
        description "chapters/4/script-ch4_6.rpy:1039 [russian] Ничего подобного."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "Ничего подобного."
        click "Ничего подобного."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0151:
        description "chapters/4/script-ch4_6.rpy:1044 [russian] В моём мире это, пожалуй, обычное дело."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "В моём мире это, пожалуй, обычное дело."
        click "В моём мире это, пожалуй, обычное дело."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0152:
        description "chapters/4/script-ch4_6.rpy:1044 [russian] Всё благодаря силе Луизы."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "Всё благодаря силе Луизы."
        click "Всё благодаря силе Луизы."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0153:
        description "chapters/4/script-ch4_6.rpy:1318 [russian] Наверное, японские."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "Наверное, японские."
        click "Наверное, японские."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0154:
        description "chapters/4/script-ch4_6.rpy:1318 [russian] Наверное, западные."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "Наверное, западные."
        click "Наверное, западные."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0155:
        description "chapters/4/script-ch4_6.rpy:1318 [russian] На самом деле я в основном слушаю."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "На самом деле я в основном слушаю."
        click "На самом деле я в основном слушаю."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0156:
        description "chapters/4/script-ch4_6.rpy:1683 [russian] Я на вашей стороне, принцесса."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "Я на вашей стороне, принцесса."
        click "Я на вашей стороне, принцесса."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0157:
        description "chapters/4/script-ch4_6.rpy:1683 [russian] Почему бы не сделать Луизу своей приближённой?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "Почему бы не сделать Луизу своей приближённой?"
        click "Почему бы не сделать Луизу своей приближённой?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0158:
        description "chapters/4/script-ch4_6.rpy:1677 [russian] Надо уметь за себя постоять."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "Надо уметь за себя постоять."
        click "Надо уметь за себя постоять."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0159:
        description "chapters/5/script-ch5_1.rpy:493 [russian] С Харуной всё в порядке?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "С Харуной всё в порядке?"
        click "С Харуной всё в порядке?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0160:
        description "chapters/5/script-ch5_1.rpy:493 [russian] С Луизой всё в порядке?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "С Луизой всё в порядке?"
        click "С Луизой всё в порядке?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0161:
        description "chapters/5/script-ch5_1.rpy:493 [russian] С Сиестой всё в порядке?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "С Сиестой всё в порядке?"
        click "С Сиестой всё в порядке?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0162:
        description "chapters/5/script-ch5_1.rpy:842 [russian] Пока не вмешиваться."
        $ qa_reset_state()
        run Jump("ch5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Пока не вмешиваться."
        click "Пока не вмешиваться."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0163:
        description "chapters/5/script-ch5_1.rpy:842 [russian] Выручить её."
        $ qa_reset_state()
        run Jump("ch5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Выручить её."
        click "Выручить её."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0164:
        description "chapters/5/script-ch5_1.rpy:842 [russian] Убедить Харуну отступиться."
        $ qa_reset_state()
        run Jump("ch5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Убедить Харуну отступиться."
        click "Убедить Харуну отступиться."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0165:
        description "chapters/5/script-ch5_10.rpy:252 [russian] Да."
        $ qa_reset_state()
        run Jump("ch5_10_date_kirche")
        advance until screen "choice" timeout 30.0
        assert "Да."
        click "Да."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0166:
        description "chapters/5/script-ch5_10.rpy:252 [russian] Нет."
        $ qa_reset_state()
        run Jump("ch5_10_date_kirche")
        advance until screen "choice" timeout 30.0
        assert "Нет."
        click "Нет."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0167:
        description "chapters/5/script-ch5_2.rpy:182 [russian] Я тоже пойду."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        assert "Я тоже пойду."
        click "Я тоже пойду."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0168:
        description "chapters/5/script-ch5_2.rpy:182 [russian] Будь осторожна."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        assert "Будь осторожна."
        click "Будь осторожна."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0169:
        description "chapters/5/script-ch5_2.rpy:182 [russian] Может, ты с ней сходишь, Сиеста?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        assert "Может, ты с ней сходишь, Сиеста?"
        click "Может, ты с ней сходишь, Сиеста?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0170:
        description "chapters/5/script-ch5_2.rpy:399 [russian] Посоветоваться с Кирхе."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Посоветоваться с Кирхе."
        click "Посоветоваться с Кирхе."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0171:
        description "chapters/5/script-ch5_2.rpy:399 [russian] Махнуть на всё рукой."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Махнуть на всё рукой."
        click "Махнуть на всё рукой."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0172:
        description "chapters/5/script-ch5_2.rpy:399 [russian] Вышибить дверь."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Вышибить дверь."
        click "Вышибить дверь."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0173:
        description "chapters/5/script-ch5_2.rpy:693 [russian] Мы снова пришли поговорить."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Мы снова пришли поговорить."
        click "Мы снова пришли поговорить."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0174:
        description "chapters/5/script-ch5_2.rpy:693 [russian] Я-я отказываюсь отвечать!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Я-я отказываюсь отвечать!"
        click "Я-я отказываюсь отвечать!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0175:
        description "chapters/5/script-ch5_3.rpy:144 [russian] Уговорить Сиесту"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        assert "Уговорить Сиесту"
        click "Уговорить Сиесту"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0176:
        description "chapters/5/script-ch5_3.rpy:144 [russian] Уговорить Луизу"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        assert "Уговорить Луизу"
        click "Уговорить Луизу"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0177:
        description "chapters/5/script-ch5_3.rpy:144 [russian] Уговорить Кирхе"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        assert "Уговорить Кирхе"
        click "Уговорить Кирхе"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0178:
        description "chapters/5/script-ch5_3.rpy:612 [russian] Д-да, это верно."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Д-да, это верно."
        click "Д-да, это верно."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0179:
        description "chapters/5/script-ch5_3.rpy:612 [russian] Ну так ещё бы…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Ну так ещё бы…"
        click "Ну так ещё бы…"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0180:
        description "chapters/5/script-ch5_3.rpy:612 [russian] Всё в порядке?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Всё в порядке?"
        click "Всё в порядке?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0181:
        description "chapters/5/script-ch5_3.rpy:819 [russian] Остановить Кирхе"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Остановить Кирхе"
        click "Остановить Кирхе"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0182:
        description "chapters/5/script-ch5_3.rpy:819 [russian] Остановить Монмон"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Остановить Монмон"
        click "Остановить Монмон"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0183:
        description "chapters/5/script-ch5_3.rpy:819 [russian] Не удерживать тех, кто хочет уйти"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Не удерживать тех, кто хочет уйти"
        click "Не удерживать тех, кто хочет уйти"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0184:
        description "chapters/5/script-ch5_4.rpy:163 [russian] Что ж, пожалуй, да."
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until screen "choice" timeout 30.0
        assert "Что ж, пожалуй, да."
        click "Что ж, пожалуй, да."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0185:
        description "chapters/5/script-ch5_4.rpy:163 [russian] А я-то тут при чём?!"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until screen "choice" timeout 30.0
        assert "А я-то тут при чём?!"
        click "А я-то тут при чём?!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0186:
        description "chapters/5/script-ch5_4.rpy:358 [russian] Какую же книгу она читает?"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until screen "choice" timeout 30.0
        assert "Какую же книгу она читает?"
        click "Какую же книгу она читает?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0187:
        description "chapters/5/script-ch5_4.rpy:358 [russian] Не буду мешать ей читать."
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until screen "choice" timeout 30.0
        assert "Не буду мешать ей читать."
        click "Не буду мешать ей читать."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0188:
        description "chapters/5/script-ch5_4.rpy:358 [russian] Подшутить над ней"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until screen "choice" timeout 30.0
        assert "Подшутить над ней"
        click "Подшутить над ней"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0189:
        description "chapters/5/script-ch5_4.rpy:625 [russian] Разве в девушке главное то, как она танцует?!"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until screen "choice" timeout 30.0
        assert "Разве в девушке главное то, как она танцует?!"
        click "Разве в девушке главное то, как она танцует?!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0190:
        description "chapters/5/script-ch5_4.rpy:625 [russian] Может, попросишь Луизу научить тебя?"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until screen "choice" timeout 30.0
        assert "Может, попросишь Луизу научить тебя?"
        click "Может, попросишь Луизу научить тебя?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0191:
        description "chapters/5/script-ch5_4.rpy:625 [russian] У тебя свои достоинства, Харуна!"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until screen "choice" timeout 30.0
        assert "У тебя свои достоинства, Харуна!"
        click "У тебя свои достоинства, Харуна!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0192:
        description "chapters/5/script-ch5_4.rpy:837 [russian] М-морока?!"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until screen "choice" timeout 30.0
        assert "М-морока?!"
        click "М-морока?!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0193:
        description "chapters/5/script-ch5_4.rpy:837 [russian] Ну, возвращайся на репетицию."
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until screen "choice" timeout 30.0
        assert "Ну, возвращайся на репетицию."
        click "Ну, возвращайся на репетицию."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0194:
        description "chapters/5/script-ch5_4.rpy:837 [russian] Я бы тоже прогулял репетицию, но…"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until screen "choice" timeout 30.0
        assert "Я бы тоже прогулял репетицию, но…"
        click "Я бы тоже прогулял репетицию, но…"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0195:
        description "chapters/5/script-ch5_4.rpy:1037 [russian] Тебе показалось."
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until screen "choice" timeout 30.0
        assert "Тебе показалось."
        click "Тебе показалось."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0196:
        description "chapters/5/script-ch5_4.rpy:1037 [russian] Не беспокойся!"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until screen "choice" timeout 30.0
        assert "Не беспокойся!"
        click "Не беспокойся!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0197:
        description "chapters/5/script-ch5_5.rpy:270 [russian] Ужасная история."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        assert "Ужасная история."
        click "Ужасная история."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0198:
        description "chapters/5/script-ch5_5.rpy:270 [russian] Хорошая история."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        assert "Хорошая история."
        click "Хорошая история."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0199:
        description "chapters/5/script-ch5_5.rpy:270 [russian] Не понимаю."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        assert "Не понимаю."
        click "Не понимаю."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0200:
        description "chapters/5/script-ch5_5.rpy:512 [russian] Рад за вас!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Рад за вас!"
        click "Рад за вас!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0201:
        description "chapters/5/script-ch5_5.rpy:512 [russian] Не думайте, что нас так легко обойти!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Не думайте, что нас так легко обойти!"
        click "Не думайте, что нас так легко обойти!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0202:
        description "chapters/5/script-ch5_5.rpy:512 [russian] Мою роль тоже могут отдать другому?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Мою роль тоже могут отдать другому?"
        click "Мою роль тоже могут отдать другому?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0203:
        description "chapters/5/script-ch5_5.rpy:728 [russian] Поиски бомбиста?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Поиски бомбиста?"
        click "Поиски бомбиста?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0204:
        description "chapters/5/script-ch5_5.rpy:728 [russian] День рождения Кирхе?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "День рождения Кирхе?"
        click "День рождения Кирхе?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0205:
        description "chapters/5/script-ch5_5.rpy:728 [russian] Как я двигался в танце?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Как я двигался в танце?"
        click "Как я двигался в танце?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0206:
        description "chapters/6/script-ch6_1.rpy:102 [russian] Принцесса!?"
        $ qa_reset_state()
        run Jump("ch6")
        advance until screen "choice" timeout 30.0
        assert "Принцесса!?"
        click "Принцесса!?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0207:
        description "chapters/6/script-ch6_1.rpy:102 [russian] У трактирщика голос изменился!?"
        $ qa_reset_state()
        run Jump("ch6")
        advance until screen "choice" timeout 30.0
        assert "У трактирщика голос изменился!?"
        click "У трактирщика голос изменился!?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0208:
        description "chapters/6/script-ch6_1.rpy:102 [russian] Кто такая мадемуазель «Это я»?!"
        $ qa_reset_state()
        run Jump("ch6")
        advance until screen "choice" timeout 30.0
        assert "Кто такая мадемуазель «Это я»?!"
        click "Кто такая мадемуазель «Это я»?!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0209:
        description "chapters/6/script-ch6_1.rpy:262 [russian] Преступник был ремесленником и устроил в"
        $ qa_reset_state()
        run Jump("ch6_s349")
        advance until screen "choice" timeout 30.0
        assert "Бомбисту нужна была работа?"
        click "Бомбисту нужна была работа?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0210:
        description "chapters/6/script-ch6_1.rpy:262 [russian] Взрывы устроили, чтобы заманить сюда вра"
        $ qa_reset_state()
        run Jump("ch6_s349")
        advance until screen "choice" timeout 30.0
        assert "Чтобы переправить в страну шпионов?"
        click "Чтобы переправить в страну шпионов?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0211:
        description "chapters/6/script-ch6_1.rpy:262 [russian] Может, ему просто нравится всё взрывать."
        $ qa_reset_state()
        run Jump("ch6_s349")
        advance until screen "choice" timeout 30.0
        assert "Может, ему просто нравится всё взрывать."
        click "Может, ему просто нравится всё взрывать."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0212:
        description "chapters/6/script-ch6_1.rpy:482 [russian] Перед замком"
        $ qa_reset_state()
        run Jump("ch6_s355")
        advance until screen "choice" timeout 30.0
        assert "Перед замком"
        click "Перед замком"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0213:
        description "chapters/6/script-ch6_1.rpy:482 [russian] По переулку"
        $ qa_reset_state()
        run Jump("ch6_s355")
        advance until screen "choice" timeout 30.0
        assert "По переулку"
        click "По переулку"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0214:
        description "chapters/6/script-ch6_1.rpy:482 [russian] По тракту"
        $ qa_reset_state()
        run Jump("ch6_s355")
        advance until screen "choice" timeout 30.0
        assert "По тракту"
        click "По тракту"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0215:
        description "chapters/6/script-ch6_1.rpy:482 [russian] По главной улице"
        $ qa_reset_state()
        run Jump("ch6_s355")
        advance until screen "choice" timeout 30.0
        assert "По главной улице"
        click "По главной улице"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0216:
        description "chapters/6/script-ch6_1.rpy:524 [russian] Что-то не так с моей двоюродной сестрой?"
        $ qa_reset_state()
        run Jump("ch6_s1429")
        advance until screen "choice" timeout 30.0
        assert "Что-то не так с моей двоюродной сестрой?"
        click "Что-то не так с моей двоюродной сестрой?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0217:
        description "chapters/6/script-ch6_1.rpy:524 [russian] Что-то не так с женой моего брата?"
        $ qa_reset_state()
        run Jump("ch6_s1429")
        advance until screen "choice" timeout 30.0
        assert "Что-то не так с женой моего брата?"
        click "Что-то не так с женой моего брата?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0218:
        description "chapters/6/script-ch6_1.rpy:524 [russian] Что-то не так с моей невестой?"
        $ qa_reset_state()
        run Jump("ch6_s1429")
        advance until screen "choice" timeout 30.0
        assert "Что-то не так с моей невестой?"
        click "Что-то не так с моей невестой?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0219:
        description "chapters/6/script-ch6_1.rpy:631 [russian] Девушка вроде Кирхе"
        $ qa_reset_state()
        run Jump("ch6_s1434")
        advance until screen "choice" timeout 30.0
        assert "Девушка вроде Кирхе"
        click "Девушка вроде Кирхе"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0220:
        description "chapters/6/script-ch6_1.rpy:631 [russian] Кто-нибудь вроде меня"
        $ qa_reset_state()
        run Jump("ch6_s1434")
        advance until screen "choice" timeout 30.0
        assert "Кто-нибудь вроде меня"
        click "Кто-нибудь вроде меня"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0221:
        description "chapters/6/script-ch6_1.rpy:631 [russian] Сюда не стоит приходить ни одной девушке"
        $ qa_reset_state()
        run Jump("ch6_s1434")
        advance until screen "choice" timeout 30.0
        assert "Сюда не стоит приходить ни одной девушке"
        click "Сюда не стоит приходить ни одной девушке"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0222:
        description "chapters/6/script-ch6_1.rpy:738 [russian] Когда-нибудь вы сможете отправиться куда"
        $ qa_reset_state()
        run Jump("ch6_s1439")
        advance until screen "choice" timeout 30.0
        assert "Когда-нибудь вы сможете отправиться куда угодно"
        click "Когда-нибудь вы сможете отправиться куда угодно"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0223:
        description "chapters/6/script-ch6_1.rpy:738 [russian] Не убегайте"
        $ qa_reset_state()
        run Jump("ch6_s1439")
        advance until screen "choice" timeout 30.0
        assert "Не убегайте"
        click "Не убегайте"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0224:
        description "chapters/6/script-ch6_1.rpy:738 [russian] А если вы заблудитесь?"
        $ qa_reset_state()
        run Jump("ch6_s1439")
        advance until screen "choice" timeout 30.0
        assert "А если вы заблудитесь?"
        click "А если вы заблудитесь?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0225:
        description "chapters/6/script-ch6_1.rpy:842 [russian] Даже если это случайность, разве не дост"
        $ qa_reset_state()
        run Jump("ch6_s1444")
        advance until screen "choice" timeout 30.0
        assert "Ну и пусть случайность. Главное, что всё хорошо закончилось, правда?"
        click "Ну и пусть случайность. Главное, что всё хорошо закончилось, правда?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0226:
        description "chapters/6/script-ch6_1.rpy:842 [russian] Но уж старались-то мы не случайно"
        $ qa_reset_state()
        run Jump("ch6_s1444")
        advance until screen "choice" timeout 30.0
        assert "Но уж старались-то мы не случайно"
        click "Но уж старались-то мы не случайно"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0227:
        description "chapters/6/script-ch6_1.rpy:842 [russian] В следующий раз всё будет хорошо"
        $ qa_reset_state()
        run Jump("ch6_s1444")
        advance until screen "choice" timeout 30.0
        assert "В следующий раз всё будет хорошо"
        click "В следующий раз всё будет хорошо"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0228:
        description "chapters/6/script-ch6_2.rpy:59 [russian] Не принимайте это близко к сердцу"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until screen "choice" timeout 30.0
        assert "Не принимайте это близко к сердцу"
        click "Не принимайте это близко к сердцу"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0229:
        description "chapters/6/script-ch6_2.rpy:59 [russian] Важно то, что вы будете делать дальше"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until screen "choice" timeout 30.0
        assert "Важно то, что вы будете делать дальше"
        click "Важно то, что вы будете делать дальше"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0230:
        description "chapters/6/script-ch6_2.rpy:59 [russian] Люди бывают самые разные"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until screen "choice" timeout 30.0
        assert "Люди бывают самые разные"
        click "Люди бывают самые разные"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0231:
        description "chapters/6/script-ch6_2.rpy:186 [russian] Мир без королей"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until screen "choice" timeout 30.0
        assert "Мир без королей"
        click "Мир без королей"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0232:
        description "chapters/6/script-ch6_2.rpy:186 [russian] Мир без магии"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until screen "choice" timeout 30.0
        assert "Мир без магии"
        click "Мир без магии"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0233:
        description "chapters/6/script-ch6_2.rpy:186 [russian] Мир без ночи"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until screen "choice" timeout 30.0
        assert "Мир без ночи"
        click "Мир без ночи"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0234:
        description "chapters/6/script-ch6_2.rpy:311 [russian] Я не виноват!"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until screen "choice" timeout 30.0
        assert "Я не виноват!"
        click "Я не виноват!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0235:
        description "chapters/6/script-ch6_2.rpy:311 [russian] Я ни о чём не жалею после свидания с при"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until screen "choice" timeout 30.0
        assert "Я не жалею, что сходил на свидание с принцессой!"
        click "Я не жалею, что сходил на свидание с принцессой!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0236:
        description "chapters/6/script-ch6_2.rpy:311 [russian] Я ходил посмотреть, как там в городе…"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until screen "choice" timeout 30.0
        assert "Я ходил посмотреть, как там в городе…"
        click "Я ходил посмотреть, как там в городе…"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0237:
        description "chapters/6/script-ch6_3.rpy:115 [russian] Я куплю вам его"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until screen "choice" timeout 30.0
        assert "Я куплю вам его"
        click "Я куплю вам его"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0238:
        description "chapters/6/script-ch6_3.rpy:115 [russian] У вас есть и получше, да?"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until screen "choice" timeout 30.0
        assert "У вас есть и получше, да?"
        click "У вас есть и получше, да?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0239:
        description "chapters/6/script-ch6_3.rpy:115 [russian] Может, стоит заглянуть и в другие лавки?"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until screen "choice" timeout 30.0
        assert "Может, стоит заглянуть и в другие лавки?"
        click "Может, стоит заглянуть и в другие лавки?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0240:
        description "chapters/attention.rpy:15 [russian] Вернуться в главное меню"
        $ qa_reset_state()
        run Jump("attention")
        advance until screen "choice" timeout 30.0
        assert "Вернуться в главное меню"
        click "Вернуться в главное меню"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0241:
        description "chapters/attention.rpy:15 [russian] Интерактивный рассказ о ремастере ⬅️⬅️⬅️"
        $ qa_reset_state()
        run Jump("attention")
        advance until screen "choice" timeout 30.0
        assert "Интерактивный рассказ о ремастере ⬅️⬅️⬅️"
        click "Интерактивный рассказ о ремастере ⬅️⬅️⬅️"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0242:
        description "chapters/extra/sp_l1.rpy:17 [russian] Похоже, я и правда проголодался…"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until screen "choice" timeout 30.0
        assert "Похоже, я и правда проголодался…"
        click "Похоже, я и правда проголодался…"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0243:
        description "chapters/extra/sp_l1.rpy:17 [russian] Угу! Голоден, очень голоден!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until screen "choice" timeout 30.0
        assert "Угу! Голоден, очень голоден!!"
        click "Угу! Голоден, очень голоден!!"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0244:
        description "chapters/extra/sp_l1.rpy:17 [russian] Ни капельки не голоден."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until screen "choice" timeout 30.0
        assert "Ни капельки не голоден."
        click "Ни капельки не голоден."
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0245:
        description "chapters/extra/sp_l1.rpy:160 [russian] Это что, какое-то наказание?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Это что, какое-то наказание?"
        click "Это что, какое-то наказание?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0246:
        description "chapters/extra/sp_l1.rpy:160 [russian] А-а-а…"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "А-а-а…"
        click "А-а-а…"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0247:
        description "chapters/extra/sp_l1.rpy:160 [russian] Там внутри, часом, не отрава?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "Там внутри, часом, не отрава?"
        click "Там внутри, часом, не отрава?"
        assert eval (not renpy.get_screen("choice"))
