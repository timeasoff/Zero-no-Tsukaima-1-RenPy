# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 5.
testsuite qa_i18n_dialog_russian_ch5:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/5/script-ch5_1.rpy:74 М-м-м… Какая чудесная погода!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "М-м-м… Какая чудесная погода!" timeout 60.0
        assert "М-м-м… Какая чудесная погода!"
    testcase d_0001:
        description "chapters/5/script-ch5_1.rpy:77 Пусть сегодня тоже всё сложится удачно… Вот "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "А я-то только успела пожелать, чтобы и этот день удался… У-у, всё-таки они спят втроём…" timeout 60.0
        assert "А я-то только успела пожелать, чтобы и этот день удался… У-у, всё-таки они спят втроём…"
    testcase d_0002:
        description "chapters/5/script-ch5_1.rpy:87 Луиза и Сиеста с самого утра тоже прилипают "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Луиза-сан и Сиеста-сан с самого утра так и льнут к Хирага-куну!" timeout 60.0
        assert "Луиза-сан и Сиеста-сан с самого утра так и льнут к Хирага-куну!"
    testcase d_0003:
        description "chapters/5/script-ch5_1.rpy:90 ……."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0004:
        description "chapters/5/script-ch5_1.rpy:93 Вот бы и мне так… Может, тоже к ним забраться?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Вот бы и мне так… Может, тоже к ним забраться?" timeout 60.0
        assert "Вот бы и мне так… Может, тоже к ним забраться?"
    testcase d_0005:
        description "chapters/5/script-ch5_1.rpy:96 Так, для начала подвинем Сиесту-сан немного в сторону…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Так, для начала подвинем Сиесту-сан немного в сторону…" timeout 60.0
        assert "Так, для начала подвинем Сиесту-сан немного в сторону…"
    testcase d_0006:
        description "chapters/5/script-ch5_1.rpy:102 О-о, Сиеста-сан. Вы не спали?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "О-о, Сиеста-сан. Вы не спали?" timeout 60.0
        assert "О-о, Сиеста-сан. Вы не спали?"
    testcase d_0007:
        description "chapters/5/script-ch5_1.rpy:108 Ух… Тогда попробую подвинуть Луизу-сан…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ух… Тогда попробую подвинуть Луизу-сан…" timeout 60.0
        assert "Ух… Тогда попробую подвинуть Луизу-сан…"
    testcase d_0008:
        description "chapters/5/script-ch5_1.rpy:114 Ой, Луиза-сан, вы тоже не спите?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ой, Луиза-сан, вы тоже не спите?" timeout 60.0
        assert "Ой, Луиза-сан, вы тоже не спите?"
    testcase d_0009:
        description "chapters/5/script-ch5_1.rpy:132 Я-Я не сдамся! Завтра я точно усну рядом с Х"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Я-я не сдамся! Завтра уж точно лягу рядом с Хирагой-куном! …Если решусь." timeout 60.0
        assert "Я-я не сдамся! Завтра уж точно лягу рядом с Хирагой-куном! …Если решусь."
    testcase d_0010:
        description "chapters/5/script-ch5_1.rpy:150 Расследование начинается сегодня! Я поймаю э"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Сегодня начинаем расследование! Уж я-то поймаю этого проклятого бомбиста!" timeout 60.0
        assert "Сегодня начинаем расследование! Уж я-то поймаю этого проклятого бомбиста!"
    testcase d_0011:
        description "chapters/5/script-ch5_1.rpy:155 И отплачу за все унижения, которые мне пришл"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "И вдвойне отплачу ему за своё унижение! Хи-хи, хи-хи-хи…" timeout 60.0
        assert "И вдвойне отплачу ему за своё унижение! Хи-хи, хи-хи-хи…"
    testcase d_0012:
        description "chapters/5/script-ch5_1.rpy:161 …Да ладно, ты всё берёшься за грязную работу"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Вот ведь, взялась за дело, даже не подумав." timeout 60.0
        assert "…Вот ведь, взялась за дело, даже не подумав."
    testcase d_0013:
        description "chapters/5/script-ch5_1.rpy:166 Ч-что ты так недовольно на меня смотришь?!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ч-что ты так недовольно на меня смотришь?!" timeout 60.0
        assert "Ч-что ты так недовольно на меня смотришь?!"
    testcase d_0014:
        description "chapters/5/script-ch5_1.rpy:191 Ты всё увиливаешь. Если ты мальчик — говори "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ну что ты всё мямлишь? Будь мужчиной, говори прямо!" timeout 60.0
        assert "Ну что ты всё мямлишь? Будь мужчиной, говори прямо!"
    testcase d_0015:
        description "chapters/5/script-ch5_1.rpy:242 Как же это может быть? Говори прямо. Ты ведь"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Да ладно тебе! Говори прямо, ты же мужчина!" timeout 60.0
        assert "Да ладно тебе! Говори прямо, ты же мужчина!"
    testcase d_0016:
        description "chapters/5/script-ch5_1.rpy:269 Н-ну… э-э… Само собой, мы отправимся ловить "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Н-ну… э-э… Как только что-нибудь взорвётся, сразу и побежим его ловить! А как же ещё?" timeout 60.0
        assert "Н-ну… э-э… Как только что-нибудь взорвётся, сразу и побежим его ловить! А как же ещё?"
    testcase d_0017:
        description "chapters/5/script-ch5_1.rpy:274 …Эх, ты что, и правда ничего не продумала?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Эх, ты что, и правда ничего не продумала?" timeout 60.0
        assert "…Эх, ты что, и правда ничего не продумала?"
    testcase d_0018:
        description "chapters/5/script-ch5_1.rpy:279 Ч-чего?! Не смей меня дразнить!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ч-чего?! Не смей меня дразнить!" timeout 60.0
        assert "Ч-чего?! Не смей меня дразнить!"
    testcase d_0019:
        description "chapters/5/script-ch5_1.rpy:284 Никто ведь не поймает их, если неизвестно, к"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Да его потому и поймать не могут, что никто не знает, когда в следующий раз рванёт! Подумай хоть немного!" timeout 60.0
        assert "Да его потому и поймать не могут, что никто не знает, когда в следующий раз рванёт! Подумай хоть немного!"
    testcase d_0020:
        description "chapters/5/script-ch5_1.rpy:287 Ч-чего ты говоришь?! А сам сначала подумай, "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ч-что ты сказал?! Прежде чем возмущаться, сам бы что-нибудь придумал!" timeout 60.0
        assert "Ч-что ты сказал?! Прежде чем возмущаться, сам бы что-нибудь придумал!"
    testcase d_0021:
        description "chapters/5/script-ch5_1.rpy:290 В чём дело?! Грязную работу взяла на себя Лу"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Э-эй! Ты же сама, не подумав, за это взялась, Луиза!" timeout 60.0
        assert "Э-эй! Ты же сама, не подумав, за это взялась, Луиза!"
    testcase d_0022:
        description "chapters/5/script-ch5_1.rpy:293 Заткнись, заткнись!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Заткнись, заткнись!" timeout 60.0
        assert "Заткнись, заткнись!"
    testcase d_0023:
        description "chapters/5/script-ch5_1.rpy:300 П-подождите, вы двое!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "П-подождите, вы двое!" timeout 60.0
        assert "П-подождите, вы двое!"
    testcase d_0024:
        description "chapters/5/script-ch5_1.rpy:307 Ссориться здесь бесполезно."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ссориться здесь бесполезно." timeout 60.0
        assert "Ссориться здесь бесполезно."
    testcase d_0025:
        description "chapters/5/script-ch5_1.rpy:314 Я понимаю, но… Сайто же…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Я понимаю, но… Сайто же…" timeout 60.0
        assert "Я понимаю, но… Сайто же…"
    testcase d_0026:
        description "chapters/5/script-ch5_1.rpy:321 Смотри вокруг. Здешние дамы совершенно споко"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Вот видишь? Остальные дамы совершенно спокойны. А вот моя госпожа…" timeout 60.0
        assert "Вот видишь? Остальные дамы совершенно спокойны. А вот моя госпожа…"
    testcase d_0027:
        description "chapters/5/script-ch5_1.rpy:326 Замолчи! Ладно, поняла. Надо же просто подум"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Замолчи! Ладно, поняла. Надо же просто подумать получше, да?" timeout 60.0
        assert "Замолчи! Ладно, поняла. Надо же просто подумать получше, да?"
    testcase d_0028:
        description "chapters/5/script-ch5_1.rpy:333 …Фух. Что со мной будет… И Хирага-кун в тако"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Эх, что же со мной будет… Даже Хирага-кун и тот туда же…" timeout 60.0
        assert "…Эх, что же со мной будет… Даже Хирага-кун и тот туда же…"
    testcase d_0029:
        description "chapters/5/script-ch5_1.rpy:338 Т-та сумка!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Т-та сумка!" timeout 60.0
        assert "Т-та сумка!"
    testcase d_0030:
        description "chapters/5/script-ch5_1.rpy:345 …Э-э? Куда вы, Харуна-сан?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Э-э? Куда вы, Харуна-сан?" timeout 60.0
        assert "…Э-э? Куда вы, Харуна-сан?"
    testcase d_0031:
        description "chapters/5/script-ch5_1.rpy:350 П-подожди! Харуна, что случилось?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "П-подожди! Харуна, что случилось?" timeout 60.0
        assert "П-подожди! Харуна, что случилось?"
    testcase d_0032:
        description "chapters/5/script-ch5_1.rpy:353 Простите. Я скоро вернусь!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Простите. Я скоро вернусь!" timeout 60.0
        assert "Простите. Я скоро вернусь!"
    testcase d_0033:
        description "chapters/5/script-ch5_1.rpy:362 Что случилось?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Что случилось?" timeout 60.0
        assert "Что случилось?"
    testcase d_0034:
        description "chapters/5/script-ch5_1.rpy:368 Харуна-сан вдруг куда-то побежала…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Харуна-сан вдруг куда-то побежала…" timeout 60.0
        assert "Харуна-сан вдруг куда-то побежала…"
    testcase d_0035:
        description "chapters/5/script-ch5_1.rpy:375 Дезертирство? Побег с поля боя — тяжкое прес"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Дезертирство? Побег с поля боя — тяжкое преступление, знаешь ли." timeout 60.0
        assert "Дезертирство? Побег с поля боя — тяжкое преступление, знаешь ли."
    testcase d_0036:
        description "chapters/5/script-ch5_1.rpy:380 С чего это вдруг…? Ладно, побегу за ней. Сие"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "С чего ты взяла?.. Ладно, за ней! Сиеста, возвращайся в гостиницу." timeout 60.0
        assert "С чего ты взяла?.. Ладно, за ней! Сиеста, возвращайся в гостиницу."
    testcase d_0037:
        description "chapters/5/script-ch5_1.rpy:389 Д-да… Поняла."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Д-да… Поняла." timeout 60.0
        assert "Д-да… Поняла."
    testcase d_0038:
        description "chapters/5/script-ch5_1.rpy:410 Наконец догнал… …Ха-а, ха-а, что случилось, "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Наконец-то догнал… Фух… Что случилось, Харуна?" timeout 60.0
        assert "Наконец-то догнал… Фух… Что случилось, Харуна?"
    testcase d_0039:
        description "chapters/5/script-ch5_1.rpy:413 Кто-то нёс мою сумку!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Кто-то нёс мою сумку!" timeout 60.0
        assert "Кто-то нёс мою сумку!"
    testcase d_0040:
        description "chapters/5/script-ch5_1.rpy:420 Сумка? Что такого?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Сумка? Что такого?" timeout 60.0
        assert "Сумка? Что такого?"
    testcase d_0041:
        description "chapters/5/script-ch5_1.rpy:425 Это не просто сумка. …Это единственная сумка"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Это не просто сумка. …Это единственная сумка, которую я взяла с собой, когда попала в этот мир!" timeout 60.0
        assert "Это не просто сумка. …Это единственная сумка, которую я взяла с собой, когда попала в этот мир!"
    testcase d_0042:
        description "chapters/5/script-ch5_1.rpy:432 Так, выкладывай! В какую сторону ушёл челове"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Т-так бы сразу и сказала! Куда направился тот, кто нёс твою сумку?!" timeout 60.0
        assert "Т-так бы сразу и сказала! Куда направился тот, кто нёс твою сумку?!"
    testcase d_0043:
        description "chapters/5/script-ch5_1.rpy:437 Э-э… В-в ту сторону!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Э-э… В-в ту сторону!" timeout 60.0
        assert "Э-э… В-в ту сторону!"
    testcase d_0044:
        description "chapters/5/script-ch5_1.rpy:443 П-подожди! Харуна!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "П-подожди! Харуна!" timeout 60.0
        assert "П-подожди! Харуна!"
    testcase d_0045:
        description "chapters/5/script-ch5_1.rpy:463 Ч-чёрт! Куда же он делся?!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ч-чёрт! Куда же он делся?!" timeout 60.0
        assert "Ч-чёрт! Куда же он делся?!"
    testcase d_0046:
        description "chapters/5/script-ch5_1.rpy:469 …Постой, Сайто. Что-то тут не так."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Постой, Сайто. Что-то тут не так." timeout 60.0
        assert "…Постой, Сайто. Что-то тут не так."
    testcase d_0047:
        description "chapters/5/script-ch5_1.rpy:474 …Эй, напарник. Похоже, нас окружили."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Эй, напарник. Похоже, нас окружили." timeout 60.0
        assert "…Эй, напарник. Похоже, нас окружили."
    testcase d_0048:
        description "chapters/5/script-ch5_1.rpy:486 Кто вы такие…? Полагаю, на такой вопрос вы и"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Кто вы такие… Хотя вряд ли вы мне ответите, даже если я спрошу." timeout 60.0
        assert "Кто вы такие… Хотя вряд ли вы мне ответите, даже если я спрошу."
    testcase d_0049:
        description "chapters/5/script-ch5_1.rpy:489 Чёрт! И надо же было именно сейчас…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Чёрт! И надо же было именно сейчас…" timeout 60.0
        assert "Чёрт! И надо же было именно сейчас…"
    testcase d_0050:
        description "chapters/5/script-ch5_1.rpy:563 Партнёр, их слишком много. Может, лучше отст"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Напарник, их слишком много. Может, нам пока отступить?" timeout 60.0
        assert "Напарник, их слишком много. Может, нам пока отступить?"
    testcase d_0051:
        description "chapters/5/script-ch5_1.rpy:566 Да и город кругом. С магией тут особо не развернёшься."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Да и город кругом. С магией тут особо не развернёшься." timeout 60.0
        assert "Да и город кругом. С магией тут особо не развернёшься."
    testcase d_0052:
        description "chapters/5/script-ch5_1.rpy:569 Разве это возможно?! Вдруг Харуну прямо сейч"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Как я могу отступить?! Вдруг на Харуну напали!" timeout 60.0
        assert "Как я могу отступить?! Вдруг на Харуну напали!"
    testcase d_0053:
        description "chapters/5/script-ch5_1.rpy:597 О-о. Видно, дело и правда вышло интересным, "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ого! А я так и знала, что тут творится что-то интересное!" timeout 60.0
        assert "Ого! А я так и знала, что тут творится что-то интересное!"
    testcase d_0054:
        description "chapters/5/script-ch5_1.rpy:600 Кирхе! Табита! Монморанси!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Кирхе! Табита! Монморанси!" timeout 60.0
        assert "Кирхе! Табита! Монморанси!"
    testcase d_0055:
        description "chapters/5/script-ch5_1.rpy:603 Я-я тоже здесь!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Я-я тоже здесь!" timeout 60.0
        assert "Я-я тоже здесь!"
    testcase d_0056:
        description "chapters/5/script-ch5_1.rpy:606 …А, Гиш, ты тоже здесь?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…А, Гиш, ты тоже здесь?" timeout 60.0
        assert "…А, Гиш, ты тоже здесь?"
    testcase d_0057:
        description "chapters/5/script-ch5_1.rpy:609 И-и это всё, что я заслужил…?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "И-и это всё, что я заслужил…?" timeout 60.0
        assert "И-и это всё, что я заслужил…?"
    testcase d_0058:
        description "chapters/5/script-ch5_1.rpy:623 Раз вы всё не возвращались в Академию, я под"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Вы всё не возвращались в Академию, вот я и подумала, что вы наверняка влипли в какую-нибудь интересную историю." timeout 60.0
        assert "Вы всё не возвращались в Академию, вот я и подумала, что вы наверняка влипли в какую-нибудь интересную историю."
    testcase d_0059:
        description "chapters/5/script-ch5_1.rpy:626 Похоже, я угадала."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Похоже, я угадала." timeout 60.0
        assert "Похоже, я угадала."
    testcase d_0060:
        description "chapters/5/script-ch5_1.rpy:633 В точку."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "В точку." timeout 60.0
        assert "В точку."
    testcase d_0061:
        description "chapters/5/script-ch5_1.rpy:638 О-о, это значит «интересное»?! Не говорите т"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ч-что тут интересного?! Тебе-то легко говорить, не ты же в беде!" timeout 60.0
        assert "Ч-что тут интересного?! Тебе-то легко говорить, не ты же в беде!"
    testcase d_0062:
        description "chapters/5/script-ch5_1.rpy:645 Да-да, не ворчу, не ворчу. Я ведь не предлаг"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ну-ну, не ворчи. Сама Кирхе Обжигающая пришла тебе на помощь!" timeout 60.0
        assert "Ну-ну, не ворчи. Сама Кирхе Обжигающая пришла тебе на помощь!"
    testcase d_0063:
        description "chapters/5/script-ch5_1.rpy:650 …Табита!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Табита!" timeout 60.0
        assert "…Табита!"
    testcase d_0064:
        description "chapters/5/script-ch5_1.rpy:657 Вперёд, Сильфида."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Вперёд, Сильфида." timeout 60.0
        assert "Вперёд, Сильфида."
    testcase d_0065:
        description "chapters/5/script-ch5_1.rpy:685 Да что с ними такое, в конце концов?!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Да что с ними такое, в конце концов?!" timeout 60.0
        assert "Да что с ними такое, в конце концов?!"
    testcase d_0066:
        description "chapters/5/script-ch5_1.rpy:692 Что случилось, дорогой? Похоже, дело обернул"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Что случилось, Дорогой? Похоже, вы здорово влипли." timeout 60.0
        assert "Что случилось, Дорогой? Похоже, вы здорово влипли."
    testcase d_0067:
        description "chapters/5/script-ch5_1.rpy:698 Я бы с удовольствием всё объяснил, но… у нас"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Я бы с удовольствием всё объяснил, но… у нас нет времени." timeout 60.0
        assert "Я бы с удовольствием всё объяснил, но… у нас нет времени."
    testcase d_0068:
        description "chapters/5/script-ch5_1.rpy:701 Поторопимся."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Поторопимся." timeout 60.0
        assert "Поторопимся."
    testcase d_0069:
        description "chapters/5/script-ch5_1.rpy:706 Хорошо, дорогой. Но тогда ты мне всё расскаж"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Хорошо, Дорогой. Но потом ты мне всё расскажешь в подробностях." timeout 60.0
        assert "Хорошо, Дорогой. Но потом ты мне всё расскажешь в подробностях."
    testcase d_0070:
        description "chapters/5/script-ch5_1.rpy:723 О, у театра. Это городская опера. Здесь част"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "О, мы у театра. Это городской оперный театр. Здесь часто дают представления бродячие труппы." timeout 60.0
        assert "О, мы у театра. Это городской оперный театр. Здесь часто дают представления бродячие труппы."
    testcase d_0071:
        description "chapters/5/script-ch5_1.rpy:730 ……."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0072:
        description "chapters/5/script-ch5_1.rpy:736 Вот ты где, Харуна! С тобой всё в порядке!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Вот ты где, Харуна! С тобой всё в порядке!" timeout 60.0
        assert "Вот ты где, Харуна! С тобой всё в порядке!"
    testcase d_0073:
        description "chapters/5/script-ch5_1.rpy:740 Х-Хирага-кун…!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Х-Хирага-кун…!" timeout 60.0
        assert "Х-Хирага-кун…!"
    testcase d_0074:
        description "chapters/5/script-ch5_1.rpy:747 Ну и напугала ты всех. Важное я уже поняла, "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ну и напугала же ты нас! Я понимаю, что тебе дорога эта сумка, но нельзя же вот так срываться с места!" timeout 60.0
        assert "Ну и напугала же ты нас! Я понимаю, что тебе дорога эта сумка, но нельзя же вот так срываться с места!"
    testcase d_0075:
        description "chapters/5/script-ch5_1.rpy:750 П-простите…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "П-простите…" timeout 60.0
        assert "П-простите…"
    testcase d_0076:
        description "chapters/5/script-ch5_1.rpy:757 Так куда же делся? Человек, который нёс твою"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Так куда делся тот, кто нёс твою сумку?" timeout 60.0
        assert "Так куда делся тот, кто нёс твою сумку?"
    testcase d_0077:
        description "chapters/5/script-ch5_1.rpy:760 Человек с моей сумкой зашёл внутрь и не выхо"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Он зашёл туда с моей сумкой и так и не вышел…" timeout 60.0
        assert "Он зашёл туда с моей сумкой и так и не вышел…"
    testcase d_0078:
        description "chapters/5/script-ch5_1.rpy:767 …То есть он действительно зашёл внутрь?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…То есть он действительно зашёл внутрь?" timeout 60.0
        assert "…То есть он действительно зашёл внутрь?"
    testcase d_0079:
        description "chapters/5/script-ch5_1.rpy:770 *кивает*"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "*кивает*" timeout 60.0
        assert "*кивает*"
    testcase d_0080:
        description "chapters/5/script-ch5_1.rpy:779 …О, что-то случилось? Сегодня у нас нет спектакля…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…О, что-то случилось? Сегодня у нас нет спектакля…" timeout 60.0
        assert "…О, что-то случилось? Сегодня у нас нет спектакля…"
    testcase d_0081:
        description "chapters/5/script-ch5_1.rpy:785 Кто вы?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Кто вы?" timeout 60.0
        assert "Кто вы?"
    testcase d_0082:
        description "chapters/5/script-ch5_1.rpy:788 Ах, прошу прощения, я ведь не представилась."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ах, прошу прощения, я ведь не представилась." timeout 60.0
        assert "Ах, прошу прощения, я ведь не представилась."
    testcase d_0083:
        description "chapters/5/script-ch5_1.rpy:791 Я имею честь ставить здесь спектакли. Я — гл"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Меня зовут Уэзерби. Я руковожу бродячей труппой, которой выпала честь выступать в этом театре." timeout 60.0
        assert "Меня зовут Уэзерби. Я руковожу бродячей труппой, которой выпала честь выступать в этом театре."
    testcase d_0084:
        description "chapters/5/script-ch5_1.rpy:798 Эта сумка! Это моя сумка!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Эта сумка! Это моя сумка!" timeout 60.0
        assert "Эта сумка! Это моя сумка!"
    testcase d_0085:
        description "chapters/5/script-ch5_1.rpy:805 Что с этой девушкой?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Что с этой девушкой?" timeout 60.0
        assert "Что с этой девушкой?"
    testcase d_0086:
        description "chapters/5/script-ch5_1.rpy:812 А, простите. Я Луиза. А это — Харуна."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "А, простите. Я Луиза. А это — Харуна." timeout 60.0
        assert "А, простите. Я Луиза. А это — Харуна."
    testcase d_0087:
        description "chapters/5/script-ch5_1.rpy:815 Она говорит, что сумка, которую вы держите, "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Она говорит, что сумка, которую вы держите, — её." timeout 60.0
        assert "Она говорит, что сумка, которую вы держите, — её."
    testcase d_0088:
        description "chapters/5/script-ch5_1.rpy:822 Моя дорогая сумка! Пожалуйста, верните её мн"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "М-мне очень дорога эта сумка! Пожалуйста, верните её!" timeout 60.0
        assert "М-мне очень дорога эта сумка! Пожалуйста, верните её!"
    testcase d_0089:
        description "chapters/5/script-ch5_1.rpy:827 …Как же неучтиво вы заговорили. Словно это я"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Что за тон? Можно подумать, я у вас эту сумку отняла." timeout 60.0
        assert "…Что за тон? Можно подумать, я у вас эту сумку отняла."
    testcase d_0090:
        description "chapters/5/script-ch5_1.rpy:832 Н-ну, это не то…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Н-ну, это не то…" timeout 60.0
        assert "Н-ну, это не то…"
    testcase d_0091:
        description "chapters/5/script-ch5_1.rpy:835 Это я подобрала в дороге. Вы говорите, что о"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Я нашла её в дороге. Вы говорите, что она ваша. А доказать можете?" timeout 60.0
        assert "Я нашла её в дороге. Вы говорите, что она ваша. А доказать можете?"
    testcase d_0092:
        description "chapters/5/script-ch5_1.rpy:838 Н-но как же…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Н-но как же…" timeout 60.0
        assert "Н-но как же…"
    testcase d_0093:
        description "chapters/5/script-ch5_1.rpy:865 …Сайто. На что ты так рассеянно смотришь? По"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Эй, Сайто, чего ты стоишь и смотришь? Помог бы ей лучше!" timeout 60.0
        assert "…Эй, Сайто, чего ты стоишь и смотришь? Помог бы ей лучше!"
    testcase d_0094:
        description "chapters/5/script-ch5_1.rpy:875 Нет, я как раз думал, как бы ей помочь…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Нет, я как раз думал, как бы ей помочь…" timeout 60.0
        assert "Нет, я как раз думал, как бы ей помочь…"
    testcase d_0095:
        description "chapters/5/script-ch5_1.rpy:903 Но ведь и доказательств, что это твоя сумка,"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Но ведь и у вас нет доказательств, что сумка ваша…" timeout 60.0
        assert "Но ведь и у вас нет доказательств, что сумка ваша…"
    testcase d_0096:
        description "chapters/5/script-ch5_1.rpy:909 Я подобрала её очень давно. Свидетели? В тру"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Я подобрала её очень давно. Свидетели? В труппе их сколько угодно." timeout 60.0
        assert "Я подобрала её очень давно. Свидетели? В труппе их сколько угодно."
    testcase d_0097:
        description "chapters/5/script-ch5_1.rpy:914 Ну, это…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ну, это…" timeout 60.0
        assert "Ну, это…"
    testcase d_0098:
        description "chapters/5/script-ch5_1.rpy:934 …Харуна… Давай оставим эту затею."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Харуна… Давай оставим эту затею." timeout 60.0
        assert "…Харуна… Давай оставим эту затею."
    testcase d_0099:
        description "chapters/5/script-ch5_1.rpy:939 Н-нет! Ни за что! Пожалуйста, Хирага-кун, по"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Н-нет! Ни за что! Пожалуйста, Хирага-кун, попроси её тоже!" timeout 60.0
        assert "Н-нет! Ни за что! Пожалуйста, Хирага-кун, попроси её тоже!"
    testcase d_0100:
        description "chapters/5/script-ch5_1.rpy:961 Э-э… простите, глава труппы… Эта сумка для н"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "П-простите, госпожа… Ей очень дорога эта сумка. Может, вы всё-таки её вернёте?" timeout 60.0
        assert "П-простите, госпожа… Ей очень дорога эта сумка. Может, вы всё-таки её вернёте?"
    testcase d_0101:
        description "chapters/5/script-ch5_1.rpy:964 Мне она тоже по нраву. Даже если она действи"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Мне она тоже по нраву. Даже если она действительно ваша, так просто я её не отдам." timeout 60.0
        assert "Мне она тоже по нраву. Даже если она действительно ваша, так просто я её не отдам."
    testcase d_0102:
        description "chapters/5/script-ch5_1.rpy:967 Н-но как же так?!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Н-но как же так?!" timeout 60.0
        assert "Н-но как же так?!"
    testcase d_0103:
        description "chapters/5/script-ch5_1.rpy:972 Я сказала нет, значит нет!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Я сказала нет, значит нет!" timeout 60.0
        assert "Я сказала нет, значит нет!"
    testcase d_0104:
        description "chapters/5/script-ch5_1.rpy:981 Давай пока вернёмся."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Давай пока вернёмся." timeout 60.0
        assert "Давай пока вернёмся."
    testcase d_0105:
        description "chapters/5/script-ch5_1.rpy:984 Д-да…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Д-да…" timeout 60.0
        assert "Д-да…"
    testcase d_0106:
        description "chapters/5/script-ch5_10.rpy:94 Угу…"
        $ qa_reset_state()
        run Jump("ch5_10_date_louise")
        advance until "Угу…" timeout 60.0
        assert "Угу…"
    testcase d_0107:
        description "chapters/5/script-ch5_10.rpy:113 Сайто?"
        $ qa_reset_state()
        run Jump("ch5_10_date_louise")
        advance until "Сайто?" timeout 60.0
        assert "Сайто?"
    testcase d_0108:
        description "chapters/5/script-ch5_10.rpy:115 А?"
        $ qa_reset_state()
        run Jump("ch5_10_date_louise")
        advance until "А?" timeout 60.0
        assert "А?"
    testcase d_0109:
        description "chapters/5/script-ch5_10.rpy:156 Уо-о!"
        $ qa_reset_state()
        run Jump("ch5_10_date_siesta")
        advance until "Уо-о!" timeout 60.0
        assert "Уо-о!"
    testcase d_0110:
        description "chapters/5/script-ch5_10.rpy:216 Ага."
        $ qa_reset_state()
        run Jump("ch5_10_date_kirche")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_0111:
        description "chapters/5/script-ch5_10.rpy:222 Честно?"
        $ qa_reset_state()
        run Jump("ch5_10_date_kirche")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0112:
        description "chapters/5/script-ch5_11.rpy:44 Да."
        $ qa_reset_state()
        run Jump("ch5_11_date_tabitha")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0113:
        description "chapters/5/script-ch5_11.rpy:50 А?"
        $ qa_reset_state()
        run Jump("ch5_11_date_tabitha")
        advance until "А?" timeout 60.0
        assert "А?"
    testcase d_0114:
        description "chapters/5/script-ch5_11.rpy:93 Понятно."
        $ qa_reset_state()
        run Jump("ch5_11_date_tabitha_1120")
        advance until "Понятно." timeout 60.0
        assert "Понятно."
    testcase d_0115:
        description "chapters/5/script-ch5_11.rpy:116 Честно?"
        $ qa_reset_state()
        run Jump("ch5_11_date_tabitha_1121")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0116:
        description "chapters/5/script-ch5_11.rpy:133 Угу."
        $ qa_reset_state()
        run Jump("ch5_11_date_tabitha_1122")
        advance until "Угу." timeout 60.0
        assert "Угу."
    testcase d_0117:
        description "chapters/5/script-ch5_11.rpy:166 …Да."
        $ qa_reset_state()
        run Jump("ch5_11_date_haruna")
        advance until "…Да." timeout 60.0
        assert "…Да."
    testcase d_0118:
        description "chapters/5/script-ch5_11.rpy:204 …Нет."
        $ qa_reset_state()
        run Jump("ch5_11_date_haruna_1125")
        advance until "…Нет." timeout 60.0
        assert "…Нет."
    testcase d_0119:
        description "chapters/5/script-ch5_11.rpy:284 Что такое?"
        $ qa_reset_state()
        run Jump("ch5_11_date_henrietta")
        advance until "Что такое?" timeout 60.0
        assert "Что такое?"
    testcase d_0120:
        description "chapters/5/script-ch5_11.rpy:305 …"
        $ qa_reset_state()
        run Jump("ch5_11_date_henrietta_1130")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0121:
        description "chapters/5/script-ch5_11.rpy:318 …"
        $ qa_reset_state()
        run Jump("ch5_11_date_henrietta_1131")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0122:
        description "chapters/5/script-ch5_11.rpy:333 …"
        $ qa_reset_state()
        run Jump("ch5_11_date_henrietta_1132")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0123:
        description "chapters/5/script-ch5_11.rpy:350 Договорились."
        $ qa_reset_state()
        run Jump("ch5_11_date_henrietta_1133")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0124:
        description "chapters/5/script-ch5_11.rpy:383 Честно?"
        $ qa_reset_state()
        run Jump("ch5_11_date_louise_1105")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0125:
        description "chapters/5/script-ch5_11.rpy:393 Честно?"
        $ qa_reset_state()
        run Jump("ch5_11_date_louise_1106")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0126:
        description "chapters/5/script-ch5_11.rpy:451 Честно?"
        $ qa_reset_state()
        run Jump("ch5_11_date_siesta_1111")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0127:
        description "chapters/5/script-ch5_11.rpy:494 Д-да."
        $ qa_reset_state()
        run Jump("ch5_11_date_kirche_1116")
        advance until "Д-да." timeout 60.0
        assert "Д-да."
    testcase d_0128:
        description "chapters/5/script-ch5_11.rpy:496 Честно?"
        $ qa_reset_state()
        run Jump("ch5_11_date_kirche_1116")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0129:
        description "chapters/5/script-ch5_11.rpy:506 Нет."
        $ qa_reset_state()
        run Jump("ch5_11_date_kirche_1117")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_0130:
        description "chapters/5/script-ch5_2.rpy:39 Хм. Значит, дело было так."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Хм. Значит, дело было так." timeout 60.0
        assert "Хм. Значит, дело было так."
    testcase d_0131:
        description "chapters/5/script-ch5_2.rpy:57 Ну, примерно так. Только держи в секрете, ла"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Вот такие дела. Только вы никому ни слова, ладно? Задание у нас вроде как секретное." timeout 60.0
        assert "Вот такие дела. Только вы никому ни слова, ладно? Задание у нас вроде как секретное."
    testcase d_0132:
        description "chapters/5/script-ch5_2.rpy:62 Хм… Если просит мой дорогой, я, пожалуй, выс"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Хм… Ну, раз уж ты просишь, Дорогой, пожалуй, я промолчу." timeout 60.0
        assert "Хм… Ну, раз уж ты просишь, Дорогой, пожалуй, я промолчу."
    testcase d_0133:
        description "chapters/5/script-ch5_2.rpy:69 ……."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0134:
        description "chapters/5/script-ch5_2.rpy:74 И всё же — Луиза, оказывается, детская подру"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "И кто бы мог подумать, что Луиза и королева — подруги детства… Внешность обманчива, да?" timeout 60.0
        assert "И кто бы мог подумать, что Луиза и королева — подруги детства… Внешность обманчива, да?"
    testcase d_0135:
        description "chapters/5/script-ch5_2.rpy:79 И это тоже секрет, учти."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "И это тоже секрет, учти." timeout 60.0
        assert "И это тоже секрет, учти."
    testcase d_0136:
        description "chapters/5/script-ch5_2.rpy:82 Да-да…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Да-да…" timeout 60.0
        assert "Да-да…"
    testcase d_0137:
        description "chapters/5/script-ch5_2.rpy:89 Значит, остаётся вопрос с сумкой, верно? Сум"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Остаётся сумка, да? Вы уверены, что она и правда принадлежит Харуне?" timeout 60.0
        assert "Остаётся сумка, да? Вы уверены, что она и правда принадлежит Харуне?"
    testcase d_0138:
        description "chapters/5/script-ch5_2.rpy:96 Да, это так."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Да, это так." timeout 60.0
        assert "Да, это так."
    testcase d_0139:
        description "chapters/5/script-ch5_2.rpy:103 Ха… Всё же, даже если это назвать доказатель"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Эх… А как тут докажешь, что сумка твоя…" timeout 60.0
        assert "Эх… А как тут докажешь, что сумка твоя…"
    testcase d_0140:
        description "chapters/5/script-ch5_2.rpy:106 Может, сходить и попросить ещё раз? Внутри с"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Может, сходим и попросим ещё раз? В сумке есть потайной карман." timeout 60.0
        assert "Может, сходим и попросим ещё раз? В сумке есть потайной карман."
    testcase d_0141:
        description "chapters/5/script-ch5_2.rpy:109 Если внутри лежат мои вещи, это, по-моему, б"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Если внутри лежат мои вещи, это, по-моему, будет доказательством." timeout 60.0
        assert "Если внутри лежат мои вещи, это, по-моему, будет доказательством."
    testcase d_0142:
        description "chapters/5/script-ch5_2.rpy:114 Понятно… Действительно, скрытый карман не вы"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Понятно… Если карман потайной, его и правда вряд ли заметили." timeout 60.0
        assert "Понятно… Если карман потайной, его и правда вряд ли заметили."
    testcase d_0143:
        description "chapters/5/script-ch5_2.rpy:121 Ты уверен, что это безопасно? Встречаться с "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "А это не опасно? С бродячими артистами лучше не связываться." timeout 60.0
        assert "А это не опасно? С бродячими артистами лучше не связываться."
    testcase d_0144:
        description "chapters/5/script-ch5_2.rpy:126 А что тут опасного в бродячих артистах? Они "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "А чем они опасны-то? Они же артисты! Круто ведь, правда?" timeout 60.0
        assert "А чем они опасны-то? Они же артисты! Круто ведь, правда?"
    testcase d_0145:
        description "chapters/5/script-ch5_2.rpy:133 …Нет, так нельзя. У такого скользящего бродя"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Нет уж. От таких бродяг, о которых ничего не известно, можно ждать чего угодно." timeout 60.0
        assert "…Нет уж. От таких бродяг, о которых ничего не известно, можно ждать чего угодно."
    testcase d_0146:
        description "chapters/5/script-ch5_2.rpy:140 В детстве… Я с нетерпением ждала, когда на п"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "В детстве… Я с нетерпением ждала, когда на праздник в нашу деревню приедет труппа… но…" timeout 60.0
        assert "В детстве… Я с нетерпением ждала, когда на праздник в нашу деревню приедет труппа… но…"
    testcase d_0147:
        description "chapters/5/script-ch5_2.rpy:143 Говорят, такие бродячие люди опасны. Они уно"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Но нас часто пугали, что такие странники опасны. Мол, берегитесь, они похищают хорошеньких детей…" timeout 60.0
        assert "Но нас часто пугали, что такие странники опасны. Мол, берегитесь, они похищают хорошеньких детей…"
    testcase d_0148:
        description "chapters/5/script-ch5_2.rpy:150 Ну, это всем известно."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ну, это всем известно." timeout 60.0
        assert "Ну, это всем известно."
    testcase d_0149:
        description "chapters/5/script-ch5_2.rpy:159 Да забудьте вы уже и про сумку, и про этих артистов!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Да забудьте вы уже и про сумку, и про этих артистов!" timeout 60.0
        assert "Да забудьте вы уже и про сумку, и про этих артистов!"
    testcase d_0150:
        description "chapters/5/script-ch5_2.rpy:166 Н-не могу я! Для меня эта сумка…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Н-не могу я! Для меня эта сумка…" timeout 60.0
        assert "Н-не могу я! Для меня эта сумка…"
    testcase d_0151:
        description "chapters/5/script-ch5_2.rpy:171 Это, это единственная связь с прежним миром…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Э-это всё, что связывает меня с моим миром… с Японией… Я сейчас же пойду и попрошу её ещё раз." timeout 60.0
        assert "Э-это всё, что связывает меня с моим миром… с Японией… Я сейчас же пойду и попрошу её ещё раз."
    testcase d_0152:
        description "chapters/5/script-ch5_2.rpy:178 Связь с нашим миром… с Японией… Ну да, понимаю."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Связь с нашим миром… с Японией… Ну да, понимаю." timeout 60.0
        assert "Связь с нашим миром… с Японией… Ну да, понимаю."
    testcase d_0153:
        description "chapters/5/script-ch5_2.rpy:199 …Я тоже пойду. Ночью опасностей и без того х"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Я пойду с тобой. Ночью опасно. Не могу же я отпустить тебя одну?" timeout 60.0
        assert "…Я пойду с тобой. Ночью опасно. Не могу же я отпустить тебя одну?"
    testcase d_0154:
        description "chapters/5/script-ch5_2.rpy:204 Хирага-кун…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Хирага-кун…" timeout 60.0
        assert "Хирага-кун…"
    testcase d_0155:
        description "chapters/5/script-ch5_2.rpy:224 Смотри там, будь осторожна."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Смотри там, будь осторожна." timeout 60.0
        assert "Смотри там, будь осторожна."
    testcase d_0156:
        description "chapters/5/script-ch5_2.rpy:231 Сайто-сан. Разве вы не будете охранять Харун"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Сайто-сан, а как же Харуна-сан? Разве вы не пойдёте её защищать?" timeout 60.0
        assert "Сайто-сан, а как же Харуна-сан? Разве вы не пойдёте её защищать?"
    testcase d_0157:
        description "chapters/5/script-ch5_2.rpy:236 А? Ой… Беру свои слова обратно! Позвольте и мне вас проводить."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "А? Ой… Беру свои слова обратно! Позвольте и мне вас проводить." timeout 60.0
        assert "А? Ой… Беру свои слова обратно! Позвольте и мне вас проводить."
    testcase d_0158:
        description "chapters/5/script-ch5_2.rpy:243 Хирага-кун!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Хирага-кун!" timeout 60.0
        assert "Хирага-кун!"
    testcase d_0159:
        description "chapters/5/script-ch5_2.rpy:262 Она такая же девочка, правда? А если с нами "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Вы же обе девушки. Может, ты с ней сходишь, Сиеста?" timeout 60.0
        assert "Вы же обе девушки. Может, ты с ней сходишь, Сиеста?"
    testcase d_0160:
        description "chapters/5/script-ch5_2.rpy:269 Я, я не смогу защитить Харуну-сан, если вдру"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Н-но если что-то случится, я не смогу защитить Харуну-сан. Поэтому, Сайто-сан…" timeout 60.0
        assert "Н-но если что-то случится, я не смогу защитить Харуну-сан. Поэтому, Сайто-сан…"
    testcase d_0161:
        description "chapters/5/script-ch5_2.rpy:274 Д-да, точно. Ночью на дорогах опасно, так чт"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Д-да, точно. Ночью на дорогах опасно, так что я пойду с тобой." timeout 60.0
        assert "Д-да, точно. Ночью на дорогах опасно, так что я пойду с тобой."
    testcase d_0162:
        description "chapters/5/script-ch5_2.rpy:281 Хирага-кун…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Хирага-кун…" timeout 60.0
        assert "Хирага-кун…"
    testcase d_0163:
        description "chapters/5/script-ch5_2.rpy:300 Ну, всё, деваться некуда. Я тоже пойду."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ну, всё, деваться некуда. Я тоже пойду." timeout 60.0
        assert "Ну, всё, деваться некуда. Я тоже пойду."
    testcase d_0164:
        description "chapters/5/script-ch5_2.rpy:307 Если Луиза идёт, то и мне придётся."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Если Луиза идёт, то и мне придётся." timeout 60.0
        assert "Если Луиза идёт, то и мне придётся."
    testcase d_0165:
        description "chapters/5/script-ch5_2.rpy:313 ……."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0166:
        description "chapters/5/script-ch5_2.rpy:324 …А мы что будем делать, Гиш?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…А мы что будем делать, Гиш?" timeout 60.0
        assert "…А мы что будем делать, Гиш?"
    testcase d_0167:
        description "chapters/5/script-ch5_2.rpy:329 …И-идём, конечно! А как же иначе, Монморанси?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…И-идём, конечно! А как же иначе, Монморанси?" timeout 60.0
        assert "…И-идём, конечно! А как же иначе, Монморанси?"
    testcase d_0168:
        description "chapters/5/script-ch5_2.rpy:338 А-а мне что делать?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "А-а мне что делать?" timeout 60.0
        assert "А-а мне что делать?"
    testcase d_0169:
        description "chapters/5/script-ch5_2.rpy:344 Хм, нельзя же оставить тебя одну в комнате. "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Хм, нельзя же оставить тебя одну в комнате. Пойдём все вместе." timeout 60.0
        assert "Хм, нельзя же оставить тебя одну в комнате. Пойдём все вместе."
    testcase d_0170:
        description "chapters/5/script-ch5_2.rpy:349 Да, Сайто-сан."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Да, Сайто-сан." timeout 60.0
        assert "Да, Сайто-сан."
    testcase d_0171:
        description "chapters/5/script-ch5_2.rpy:358 Спасибо вам всем."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Спасибо вам всем." timeout 60.0
        assert "Спасибо вам всем."
    testcase d_0172:
        description "chapters/5/script-ch5_2.rpy:367 Ну, в-всё-таки, не ради Харуны же. Просто хо"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Я-я вовсе не ради тебя иду, Харуна! Просто хочу поскорее со всем этим покончить." timeout 60.0
        assert "Я-я вовсе не ради тебя иду, Харуна! Просто хочу поскорее со всем этим покончить."
    testcase d_0173:
        description "chapters/5/script-ch5_2.rpy:387 Итак, мы у театра. Что будем делать?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Итак, мы у театра. Что будем делать?" timeout 60.0
        assert "Итак, мы у театра. Что будем делать?"
    testcase d_0174:
        description "chapters/5/script-ch5_2.rpy:393 Пойдём через парадный вход. Ты ведь не собир"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Пойдём через главный вход. Мы же ничего дурного не задумали, правда?" timeout 60.0
        assert "Пойдём через главный вход. Мы же ничего дурного не задумали, правда?"
    testcase d_0175:
        description "chapters/5/script-ch5_2.rpy:416 Кирхе, а с замком что? Он, конечно, заперт, "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Кирхе, а как мы войдём? Дверь-то наверняка заперта." timeout 60.0
        assert "Кирхе, а как мы войдём? Дверь-то наверняка заперта."
    testcase d_0176:
        description "chapters/5/script-ch5_2.rpy:421 Откроем заклинанием, разумеется."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Откроем заклинанием, разумеется." timeout 60.0
        assert "Откроем заклинанием, разумеется."
    testcase d_0177:
        description "chapters/5/script-ch5_2.rpy:428 ……."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0178:
        description "chapters/5/script-ch5_2.rpy:435 А это уже не незаконное проникновение?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "А это уже не незаконное проникновение?" timeout 60.0
        assert "А это уже не незаконное проникновение?"
    testcase d_0179:
        description "chapters/5/script-ch5_2.rpy:440 Мы же не за чужим добром идём, так что не пр"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Мы же не воровать пришли. Не придирайся к мелочам." timeout 60.0
        assert "Мы же не воровать пришли. Не придирайся к мелочам."
    testcase d_0180:
        description "chapters/5/script-ch5_2.rpy:447 Ну, в некотором смысле — да, мы и правда при"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ну, вообще-то мы как раз и пришли кое-что забрать." timeout 60.0
        assert "Ну, вообще-то мы как раз и пришли кое-что забрать."
    testcase d_0181:
        description "chapters/5/script-ch5_2.rpy:469 Харуна, может, на сегодня хватит?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Харуна, может, на сегодня хватит?" timeout 60.0
        assert "Харуна, может, на сегодня хватит?"
    testcase d_0182:
        description "chapters/5/script-ch5_2.rpy:476 Хирага-кун, жестоко. Я понимаю, что это опас"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Хирага-кун, как ты можешь? Я понимаю, что это опасно, но не могу же я так просто сдаться…" timeout 60.0
        assert "Хирага-кун, как ты можешь? Я понимаю, что это опасно, но не могу же я так просто сдаться…"
    testcase d_0183:
        description "chapters/5/script-ch5_2.rpy:485 Ну что ты, Дорогой. Я открою дверь заклинанием."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ну что ты, Дорогой. Я открою дверь заклинанием." timeout 60.0
        assert "Ну что ты, Дорогой. Я открою дверь заклинанием."
    testcase d_0184:
        description "chapters/5/script-ch5_2.rpy:490 Нет, это же незаконно…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Нет, это же незаконно…" timeout 60.0
        assert "Нет, это же незаконно…"
    testcase d_0185:
        description "chapters/5/script-ch5_2.rpy:495 Как-нибудь обойдётся."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Как-нибудь обойдётся." timeout 60.0
        assert "Как-нибудь обойдётся."
    testcase d_0186:
        description "chapters/5/script-ch5_2.rpy:516 Дельф, сможешь вышибить вон ту дверь?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Дельф, сможешь вышибить вон ту дверь?" timeout 60.0
        assert "Дельф, сможешь вышибить вон ту дверь?"
    testcase d_0187:
        description "chapters/5/script-ch5_2.rpy:521 Ну, думаю, как-нибудь обойдётся. Всё зависит"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Думаю, справимся. Смотря как ты размахнёшься, напарник." timeout 60.0
        assert "Думаю, справимся. Смотря как ты размахнёшься, напарник."
    testcase d_0188:
        description "chapters/5/script-ch5_2.rpy:532 …Зачем это делать. Можно же открыть магией о"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Зачем такие крайности? Можно же открыть дверь заклинанием, правда?" timeout 60.0
        assert "…Зачем такие крайности? Можно же открыть дверь заклинанием, правда?"
    testcase d_0189:
        description "chapters/5/script-ch5_2.rpy:538 О? То есть Луиза умеет пользоваться магией о"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ой, Луиза, а ты с каких пор умеешь открывать замки магией?" timeout 60.0
        assert "Ой, Луиза, а ты с каких пор умеешь открывать замки магией?"
    testcase d_0190:
        description "chapters/5/script-ch5_2.rpy:543 Я теперь умею!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Я теперь умею!" timeout 60.0
        assert "Я теперь умею!"
    testcase d_0191:
        description "chapters/5/script-ch5_2.rpy:550 Ну-ну. С Луизой-Нулизой ты бы дверь разнесла"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ну-ну, Луиза-Нулиза, ты ведь так всю дверь разнесёшь. Давай уж я открою." timeout 60.0
        assert "Ну-ну, Луиза-Нулиза, ты ведь так всю дверь разнесёшь. Давай уж я открою."
    testcase d_0192:
        description "chapters/5/script-ch5_2.rpy:555 ……."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0193:
        description "chapters/5/script-ch5_2.rpy:572 …Тихо."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Тихо." timeout 60.0
        assert "…Тихо."
    testcase d_0194:
        description "chapters/5/script-ch5_2.rpy:579 Да-да. Отомкнись!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Да-да. Отомкнись!" timeout 60.0
        assert "Да-да. Отомкнись!"
    testcase d_0195:
        description "chapters/5/script-ch5_2.rpy:585 Спасибо, Кирхе…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Спасибо, Кирхе…" timeout 60.0
        assert "Спасибо, Кирхе…"
    testcase d_0196:
        description "chapters/5/script-ch5_2.rpy:594 У-у… Уж это-то я и сама смогла бы…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "У-у… Уж это-то я и сама смогла бы…" timeout 60.0
        assert "У-у… Уж это-то я и сама смогла бы…"
    testcase d_0197:
        description "chapters/5/script-ch5_2.rpy:613 На сцене ещё горит свет. И голоса слышны."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "На сцене ещё горит свет. И голоса слышны." timeout 60.0
        assert "На сцене ещё горит свет. И голоса слышны."
    testcase d_0198:
        description "chapters/5/script-ch5_2.rpy:616 …Ах, возлюбленная моя, как же сильно я любил тебя!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Ах, возлюбленная моя, как же сильно я любил тебя!" timeout 60.0
        assert "…Ах, возлюбленная моя, как же сильно я любил тебя!"
    testcase d_0199:
        description "chapters/5/script-ch5_2.rpy:636 …Любовь ослепляет и обуревает всех. Те благо"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Любовь слепит и сводит с ума. Все знатные юноши, что шептали тебе слова любви, погибли, пытаясь разгадать твою загадку." timeout 60.0
        assert "…Любовь слепит и сводит с ума. Все знатные юноши, что шептали тебе слова любви, погибли, пытаясь разгадать твою загадку."
    testcase d_0200:
        description "chapters/5/script-ch5_2.rpy:639 Но я больше никогда не стану смеяться над эт"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Но больше я не стану смеяться над их безрассудством… Ведь я и сам ради тебя поставил на кон целое королевство и погубил его!" timeout 60.0
        assert "Но больше я не стану смеяться над их безрассудством… Ведь я и сам ради тебя поставил на кон целое королевство и погубил его!"
    testcase d_0201:
        description "chapters/5/script-ch5_2.rpy:642 …Вот-вот падёт замок. Ступай."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Вот-вот падёт замок. Ступай." timeout 60.0
        assert "…Вот-вот падёт замок. Ступай."
    testcase d_0202:
        description "chapters/5/script-ch5_2.rpy:645 Те самые мятежники встретят тебя, новую коро"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Осаждающие встретят тебя ликующими криками, как свою новую королеву!" timeout 60.0
        assert "Осаждающие встретят тебя ликующими криками, как свою новую королеву!"
    testcase d_0203:
        description "chapters/5/script-ch5_2.rpy:648 …Ах, любимая моя, ни о чём я не пожалею."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Ах, любимая моя, ни о чём я не пожалею." timeout 60.0
        assert "…Ах, любимая моя, ни о чём я не пожалею."
    testcase d_0204:
        description "chapters/5/script-ch5_2.rpy:651 Моя любовь к тебе стоила того. Только… если "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Любовь к тебе стоила этой цены. Ах, если бы только… хоть раз…" timeout 60.0
        assert "Любовь к тебе стоила этой цены. Ах, если бы только… хоть раз…"
    testcase d_0205:
        description "chapters/5/script-ch5_2.rpy:654 услышать из твоих уст слова любви…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "услышать из твоих уст слова любви…" timeout 60.0
        assert "услышать из твоих уст слова любви…"
    testcase d_0206:
        description "chapters/5/script-ch5_2.rpy:658 …Ой, попались."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Ой, попались." timeout 60.0
        assert "…Ой, попались."
    testcase d_0207:
        description "chapters/5/script-ch5_2.rpy:663 Кто здесь?! А, это вы, те, что приходили днём…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Кто здесь?! А, это вы, те, что приходили днём…" timeout 60.0
        assert "Кто здесь?! А, это вы, те, что приходили днём…"
    testcase d_0208:
        description "chapters/5/script-ch5_2.rpy:666 П-простите. Мы не хотели подсматривать…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "П-простите. Мы не хотели подсматривать…" timeout 60.0
        assert "П-простите. Мы не хотели подсматривать…"
    testcase d_0209:
        description "chapters/5/script-ch5_2.rpy:680 Похоже, подсматривать ты и не собиралась, но"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Допустим, вы не собирались подглядывать. А за то, что тайком сюда пробрались, как извиняться будете?" timeout 60.0
        assert "Допустим, вы не собирались подглядывать. А за то, что тайком сюда пробрались, как извиняться будете?"
    testcase d_0210:
        description "chapters/5/script-ch5_2.rpy:686 А, Луиза-сан и остальные ни при чём. Я сама "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "П-простите, Луиза-сан и остальные ни при чём. Это я их упросила. Мне нужно было поговорить с Уэзерби-сан…" timeout 60.0
        assert "П-простите, Луиза-сан и остальные ни при чём. Это я их упросила. Мне нужно было поговорить с Уэзерби-сан…"
    testcase d_0211:
        description "chapters/5/script-ch5_2.rpy:689 Понятно. Не похоже, что у вас дело настолько"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Понятно. Сомневаюсь, что дело было настолько срочным, чтобы красться сюда, как воры. И что же вам понадобилось в столь поздний час?" timeout 60.0
        assert "Понятно. Сомневаюсь, что дело было настолько срочным, чтобы красться сюда, как воры. И что же вам понадобилось в столь поздний час?"
    testcase d_0212:
        description "chapters/5/script-ch5_2.rpy:712 Мы пришли снова поговорить о сумке."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Мы пришли снова поговорить о сумке." timeout 60.0
        assert "Мы пришли снова поговорить о сумке."
    testcase d_0213:
        description "chapters/5/script-ch5_2.rpy:717 А вы, я смотрю, не унимаетесь."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "А вы, я смотрю, не унимаетесь." timeout 60.0
        assert "А вы, я смотрю, не унимаетесь."
    testcase d_0214:
        description "chapters/5/script-ch5_2.rpy:742 …Кое-что забыли, значит?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Кое-что забыли, значит?" timeout 60.0
        assert "…Кое-что забыли, значит?"
    testcase d_0215:
        description "chapters/5/script-ch5_2.rpy:747 Если уж ты про ту сумку, то ты совсем не по "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Если вы про ту сумку, то вы явно не по адресу…" timeout 60.0
        assert "Если вы про ту сумку, то вы явно не по адресу…"
    testcase d_0216:
        description "chapters/5/script-ch5_2.rpy:767 …Я-я отказываюсь отвечать!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Я-я отказываюсь отвечать!" timeout 60.0
        assert "…Я-я отказываюсь отвечать!"
    testcase d_0217:
        description "chapters/5/script-ch5_2.rpy:771 Вот как. Тогда придётся посадить вас под замок."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Вот как. Тогда придётся посадить вас под замок." timeout 60.0
        assert "Вот как. Тогда придётся посадить вас под замок."
    testcase d_0218:
        description "chapters/5/script-ch5_2.rpy:776 П-под замок?! У вас тут в театре что, темница есть?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "П-под замок?! У вас тут в театре что, темница есть?" timeout 60.0
        assert "П-под замок?! У вас тут в театре что, темница есть?"
    testcase d_0219:
        description "chapters/5/script-ch5_2.rpy:781 …Я пошутила."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Я пошутила." timeout 60.0
        assert "…Я пошутила."
    testcase d_0220:
        description "chapters/5/script-ch5_2.rpy:798 Я же ещё днём сказала, что эта сумка моя."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Я же ещё днём сказала, что эта сумка моя." timeout 60.0
        assert "Я же ещё днём сказала, что эта сумка моя."
    testcase d_0221:
        description "chapters/5/script-ch5_2.rpy:805 Уэзерби-сан. Не покажете ли вы сумку ненадол"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Уэзерби-сан, покажите мне сумку хотя бы на минутку. Я могу доказать, что она моя." timeout 60.0
        assert "Уэзерби-сан, покажите мне сумку хотя бы на минутку. Я могу доказать, что она моя."
    testcase d_0222:
        description "chapters/5/script-ch5_2.rpy:810 Хм? Любопытно. Раз ты так уверен, могу и пок"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Хм, любопытно. Раз ты так уверена, пожалуй, покажу." timeout 60.0
        assert "Хм, любопытно. Раз ты так уверена, пожалуй, покажу."
    testcase d_0223:
        description "chapters/5/script-ch5_2.rpy:822 Но?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Но?" timeout 60.0
        assert "Но?"
    testcase d_0224:
        description "chapters/5/script-ch5_2.rpy:827 Бесплатно, знаешь ли, не бывает. В этом и см"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Не задаром же, верно? На то и торг." timeout 60.0
        assert "Не задаром же, верно? На то и торг."
    testcase d_0225:
        description "chapters/5/script-ch5_2.rpy:834 Да ведь только показать! И чего ты так важни"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "И чего ты так важничаешь? Тебя же всего-то просят показать сумку!" timeout 60.0
        assert "И чего ты так важничаешь? Тебя же всего-то просят показать сумку!"
    testcase d_0226:
        description "chapters/5/script-ch5_2.rpy:839 Д-дурак, не кипиши. Луиза, здесь надо склони"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Д-дура, не кипятись! Луиза, мы же просить пришли, по-хорошему надо!" timeout 60.0
        assert "Д-дура, не кипятись! Луиза, мы же просить пришли, по-хорошему надо!"
    testcase d_0227:
        description "chapters/5/script-ch5_2.rpy:851 Тогда вот моё предложение. Одно условие!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Тогда вот моё предложение. Одно условие!" timeout 60.0
        assert "Тогда вот моё предложение. Одно условие!"
    testcase d_0228:
        description "chapters/5/script-ch5_2.rpy:856 Условие?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Условие?" timeout 60.0
        assert "Условие?"
    testcase d_0229:
        description "chapters/5/script-ch5_2.rpy:859 Простое дело. Прошу вас помочь мне на сцене."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Всё просто. Помогите мне поставить пьесу, которую я только что репетировала." timeout 60.0
        assert "Всё просто. Помогите мне поставить пьесу, которую я только что репетировала."
    testcase d_0230:
        description "chapters/5/script-ch5_2.rpy:862 Глядя на вас, я ощутила вдохновение. Так что"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Как только я вас увидела, меня осенило. Поможете мне — покажу сумку." timeout 60.0
        assert "Как только я вас увидела, меня осенило. Поможете мне — покажу сумку."
    testcase d_0231:
        description "chapters/5/script-ch5_2.rpy:869 Ч-что ты говоришь? Мы же дворяне. Как такое "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ч-что ты такое говоришь? Мы же дворяне! Разве мы можем на такое пойти?" timeout 60.0
        assert "Ч-что ты такое говоришь? Мы же дворяне! Разве мы можем на такое пойти?"
    testcase d_0232:
        description "chapters/5/script-ch5_2.rpy:876 Я согласна."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Я согласна." timeout 60.0
        assert "Я согласна."
    testcase d_0233:
        description "chapters/5/script-ch5_2.rpy:879 Ого."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ого." timeout 60.0
        assert "Ого."
    testcase d_0234:
        description "chapters/5/script-ch5_2.rpy:882 Значит, если мы поможем, вы покажете сумку. "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Если мы поможем, вы покажете мне сумку, да? Я согласна. Пожалуйста, позвольте мне помочь." timeout 60.0
        assert "Если мы поможем, вы покажете мне сумку, да? Я согласна. Пожалуйста, позвольте мне помочь."
    testcase d_0235:
        description "chapters/5/script-ch5_2.rpy:889 Харуна…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Харуна…" timeout 60.0
        assert "Харуна…"
    testcase d_0236:
        description "chapters/5/script-ch5_2.rpy:896 Эй, не втягивай нас в это без спроса!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Эй, не втягивай нас в это без спроса!" timeout 60.0
        assert "Эй, не втягивай нас в это без спроса!"
    testcase d_0237:
        description "chapters/5/script-ch5_2.rpy:901 Луиза, я тоже прошу. Иначе никак."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Луиза, я тоже прошу. Иначе никак." timeout 60.0
        assert "Луиза, я тоже прошу. Иначе никак."
    testcase d_0238:
        description "chapters/5/script-ch5_2.rpy:908 Ну, если мой дорогой так говорит, мне, пожал"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ну, раз ты так просишь, Дорогой, я не против…" timeout 60.0
        assert "Ну, раз ты так просишь, Дорогой, я не против…"
    testcase d_0239:
        description "chapters/5/script-ch5_2.rpy:915 Я тоже."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Я тоже." timeout 60.0
        assert "Я тоже."
    testcase d_0240:
        description "chapters/5/script-ch5_2.rpy:924 Ну, делайте как хотите!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ну, делайте как хотите!" timeout 60.0
        assert "Ну, делайте как хотите!"
    testcase d_0241:
        description "chapters/5/script-ch5_2.rpy:931 Тогда сделка заключена."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Тогда сделка заключена." timeout 60.0
        assert "Тогда сделка заключена."
    testcase d_0242:
        description "chapters/5/script-ch5_2.rpy:936 Кстати, у меня в прошлом было дворянское имя"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Между прочим, я сама когда-то носила дворянский титул. Так что не говорите мне, будто это невозможно." timeout 60.0
        assert "Между прочим, я сама когда-то носила дворянский титул. Так что не говорите мне, будто это невозможно."
    testcase d_0243:
        description "chapters/5/script-ch5_2.rpy:942 Та пьеса, которую вы репетировали…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Та пьеса, которую вы репетировали…" timeout 60.0
        assert "Та пьеса, которую вы репетировали…"
    testcase d_0244:
        description "chapters/5/script-ch5_2.rpy:947 Я сложила это под названием «Девушка Луны-Бл"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Это наш следующий спектакль. Я назвала его «Дева Лун-Близнецов»." timeout 60.0
        assert "Это наш следующий спектакль. Я назвала его «Дева Лун-Близнецов»."
    testcase d_0245:
        description "chapters/5/script-ch5_2.rpy:950 …История о стране, о принцессе, которую лома"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Это история об одном королевстве, о принцессе, ставшей игрушкой судьбы, и о знатных юношах, которых любовь к ней привела к гибели." timeout 60.0
        assert "…Это история об одном королевстве, о принцессе, ставшей игрушкой судьбы, и о знатных юношах, которых любовь к ней привела к гибели."
    testcase d_0246:
        description "chapters/5/script-ch5_2.rpy:953 Разве не к месту в наше время?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Разве не к месту в наше время?" timeout 60.0
        assert "Разве не к месту в наше время?"
    testcase d_0247:
        description "chapters/5/script-ch5_2.rpy:960 Недопустимо."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Недопустимо." timeout 60.0
        assert "Недопустимо."
    testcase d_0248:
        description "chapters/5/script-ch5_2.rpy:965 …Недопустимо? Дворяне бросают своё положение"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Недопустимо? Дворяне отрекаются от своих титулов ради любви. Что ещё так увлечёт публику?" timeout 60.0
        assert "…Недопустимо? Дворяне отрекаются от своих титулов ради любви. Что ещё так увлечёт публику?"
    testcase d_0249:
        description "chapters/5/script-ch5_2.rpy:972 …Слушай, а «помочь на сцене» — это вроде дек"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Слушай, а «помочь на сцене» — это вроде декорации таскать?" timeout 60.0
        assert "…Слушай, а «помочь на сцене» — это вроде декорации таскать?"
    testcase d_0250:
        description "chapters/5/script-ch5_2.rpy:977 Нет, я хочу, чтобы вы вышли на сцену и как а"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Нет, я хочу, чтобы вы ещё и сыграли в спектакле." timeout 60.0
        assert "Нет, я хочу, чтобы вы ещё и сыграли в спектакле."
    testcase d_0251:
        description "chapters/5/script-ch5_2.rpy:982 …Что?!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Что?!" timeout 60.0
        assert "…Что?!"
    testcase d_0252:
        description "chapters/5/script-ch5_2.rpy:989 …Эй, подожди!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Эй, подожди!" timeout 60.0
        assert "…Эй, подожди!"
    testcase d_0253:
        description "chapters/5/script-ch5_2.rpy:997 ……."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0254:
        description "chapters/5/script-ch5_2.rpy:1002 …Простите, Уэзерби-сан? Мы где-то встречалис"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Простите, Уэзерби-сан? Мы где-то встречались?" timeout 60.0
        assert "…Простите, Уэзерби-сан? Мы где-то встречались?"
    testcase d_0255:
        description "chapters/5/script-ch5_2.rpy:1005 Вот это работа актёра. Возможно, вы меня где"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Я ведь актриса. Вполне возможно, вы где-нибудь меня видели." timeout 60.0
        assert "Я ведь актриса. Вполне возможно, вы где-нибудь меня видели."
    testcase d_0256:
        description "chapters/5/script-ch5_2.rpy:1010 А… понятно."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "А… понятно." timeout 60.0
        assert "А… понятно."
    testcase d_0257:
        description "chapters/5/script-ch5_3.rpy:39 Уф-ф! Ну и глупый же ты пёс…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Уф-ф! Ну и глупый же ты пёс…" timeout 60.0
        assert "Уф-ф! Ну и глупый же ты пёс…"
    testcase d_0258:
        description "chapters/5/script-ch5_3.rpy:42 ……."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0259:
        description "chapters/5/script-ch5_3.rpy:54 «Да ладно, ты всё берёшься за грязную работу"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "«И надо же было так сгоряча соглашаться!» Интересно, кто это сказал?" timeout 60.0
        assert "«И надо же было так сгоряча соглашаться!» Интересно, кто это сказал?"
    testcase d_0260:
        description "chapters/5/script-ch5_3.rpy:59 Ч-чего?! И зачем у тебя такая недовольная мо"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ч-чего ты так недовольно на меня смотришь?!" timeout 60.0
        assert "Ч-чего ты так недовольно на меня смотришь?!"
    testcase d_0261:
        description "chapters/5/script-ch5_3.rpy:64 П-почему? Просто я подумала: неужели нам при"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Да я вот думаю, с какой это стати мы должны изображать бродячих артистов? Только и всего." timeout 60.0
        assert "Да я вот думаю, с какой это стати мы должны изображать бродячих артистов? Только и всего."
    testcase d_0262:
        description "chapters/5/script-ch5_3.rpy:69 …У-у, плости…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…У-у, плости…" timeout 60.0
        assert "…У-у, плости…"
    testcase d_0263:
        description "chapters/5/script-ch5_3.rpy:76 Ну, если семья узнает, меня же из родного до"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Если дома узнают, семья от меня отречётся…" timeout 60.0
        assert "Если дома узнают, семья от меня отречётся…"
    testcase d_0264:
        description "chapters/5/script-ch5_3.rpy:82 ……."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0265:
        description "chapters/5/script-ch5_3.rpy:89 А я-я вовсе не против, Сайто-сан."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "А я-я вовсе не против, Сайто-сан." timeout 60.0
        assert "А я-я вовсе не против, Сайто-сан."
    testcase d_0266:
        description "chapters/5/script-ch5_3.rpy:96 Ч-что же делать?! Вдруг отец узнает!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ч-что же делать?! Вдруг отец узнает!" timeout 60.0
        assert "Ч-что же делать?! Вдруг отец узнает!"
    testcase d_0267:
        description "chapters/5/script-ch5_3.rpy:103 Ну же, Гиш… Хватит плакать."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ну же, Гиш… Хватит плакать." timeout 60.0
        assert "Ну же, Гиш… Хватит плакать."
    testcase d_0268:
        description "chapters/5/script-ch5_3.rpy:110 С-так уж преувеличено… Чего ты так расстроил"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Н-ну ты и преувеличиваешь… Чего ты так расстроился?" timeout 60.0
        assert "Н-ну ты и преувеличиваешь… Чего ты так расстроился?"
    testcase d_0269:
        description "chapters/5/script-ch5_3.rpy:117 Мой дорогой, может, и не понимает, но… играт"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Может, тебе этого и не понять, Дорогой, но играть на потеху простолюдинам — значит ронять дворянское достоинство." timeout 60.0
        assert "Может, тебе этого и не понять, Дорогой, но играть на потеху простолюдинам — значит ронять дворянское достоинство."
    testcase d_0270:
        description "chapters/5/script-ch5_3.rpy:122 Серьёзно…?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Серьёзно…?" timeout 60.0
        assert "Серьёзно…?"
    testcase d_0271:
        description "chapters/5/script-ch5_3.rpy:129 Вот так-то."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Вот так-то." timeout 60.0
        assert "Вот так-то."
    testcase d_0272:
        description "chapters/5/script-ch5_3.rpy:136 Простите, что доставила вам столько хлопот…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Простите, что доставила вам столько хлопот…" timeout 60.0
        assert "Простите, что доставила вам столько хлопот…"
    testcase d_0273:
        description "chapters/5/script-ch5_3.rpy:158 Попробую уговорить Сиесту."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Попробую уговорить Сиесту." timeout 60.0
        assert "Попробую уговорить Сиесту."
    testcase d_0274:
        description "chapters/5/script-ch5_3.rpy:163 А ты что скажешь, Сиеста?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "А ты что скажешь, Сиеста?" timeout 60.0
        assert "А ты что скажешь, Сиеста?"
    testcase d_0275:
        description "chapters/5/script-ch5_3.rpy:170 Сайто-сан. Как я и сказала, со мной всё в по"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Сайто-сан, я же уже сказала, что совсем не против." timeout 60.0
        assert "Сайто-сан, я же уже сказала, что совсем не против."
    testcase d_0276:
        description "chapters/5/script-ch5_3.rpy:175 А, правда?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "А, правда?" timeout 60.0
        assert "А, правда?"
    testcase d_0277:
        description "chapters/5/script-ch5_3.rpy:180 Сайто-сан, вы хоть слушайте, что я говорю."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Сайто-сан, вы хоть слушайте, что я говорю." timeout 60.0
        assert "Сайто-сан, вы хоть слушайте, что я говорю."
    testcase d_0278:
        description "chapters/5/script-ch5_3.rpy:198 Попробую уговорить Луизу."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Попробую уговорить Луизу." timeout 60.0
        assert "Попробую уговорить Луизу."
    testcase d_0279:
        description "chapters/5/script-ch5_3.rpy:203 Э-э… Госпожа…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Э-э… Госпожа…" timeout 60.0
        assert "Э-э… Госпожа…"
    testcase d_0280:
        description "chapters/5/script-ch5_3.rpy:210 Нет!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Нет!" timeout 60.0
        assert "Нет!"
    testcase d_0281:
        description "chapters/5/script-ch5_3.rpy:217 Я же ещё ничего не сказал!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Я же ещё ничего не сказал!" timeout 60.0
        assert "Я же ещё ничего не сказал!"
    testcase d_0282:
        description "chapters/5/script-ch5_3.rpy:220 Нет, значит нет!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Нет, значит нет!" timeout 60.0
        assert "Нет, значит нет!"
    testcase d_0283:
        description "chapters/5/script-ch5_3.rpy:237 Попробую уговорить Кирхе."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Попробую уговорить Кирхе." timeout 60.0
        assert "Попробую уговорить Кирхе."
    testcase d_0284:
        description "chapters/5/script-ch5_3.rpy:242 А ты что скажешь, Кирхе? По-моему, будет весело, нет?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "А ты что скажешь, Кирхе? По-моему, будет весело, нет?" timeout 60.0
        assert "А ты что скажешь, Кирхе? По-моему, будет весело, нет?"
    testcase d_0285:
        description "chapters/5/script-ch5_3.rpy:249 Хм… ну, если это сцена, на которой мы с моим"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Хм… Ну, если мы с тобой будем играть вместе, Дорогой, я ещё подумаю…" timeout 60.0
        assert "Хм… Ну, если мы с тобой будем играть вместе, Дорогой, я ещё подумаю…"
    testcase d_0286:
        description "chapters/5/script-ch5_3.rpy:254 Ну и зачем ты всё усложняешь. Это уж точно н"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ну зачем ты всё усложняешь? Это уж точно не получится." timeout 60.0
        assert "Ну зачем ты всё усложняешь? Это уж точно не получится."
    testcase d_0287:
        description "chapters/5/script-ch5_3.rpy:257 Тогда, пожалуй, будет скучно…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Тогда, пожалуй, будет скучно…" timeout 60.0
        assert "Тогда, пожалуй, будет скучно…"
    testcase d_0288:
        description "chapters/5/script-ch5_3.rpy:276 Эх, ну вот…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Эх, ну вот…" timeout 60.0
        assert "Эх, ну вот…"
    testcase d_0289:
        description "chapters/5/script-ch5_3.rpy:282 Что сделано — то сделано. Нам же надо просто"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ладно, что сделано, то сделано. От нас ведь только и требуется, что помочь, да?" timeout 60.0
        assert "Ладно, что сделано, то сделано. От нас ведь только и требуется, что помочь, да?"
    testcase d_0290:
        description "chapters/5/script-ch5_3.rpy:287 Ты правда согласна?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ты правда согласна?" timeout 60.0
        assert "Ты правда согласна?"
    testcase d_0291:
        description "chapters/5/script-ch5_3.rpy:292 Т-только не подумай, что я… Театр — это же м"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Т-только не пойми меня превратно! В театре ведь собирается много простолюдинов, верно?" timeout 60.0
        assert "Т-только не пойми меня превратно! В театре ведь собирается много простолюдинов, верно?"
    testcase d_0292:
        description "chapters/5/script-ch5_3.rpy:297 Значит, и сведения о бомбисте там собираются"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Значит, там можно и о бомбисте что-нибудь разузнать. Ради такого дела я, пожалуй, соглашусь." timeout 60.0
        assert "Значит, там можно и о бомбисте что-нибудь разузнать. Ради такого дела я, пожалуй, соглашусь."
    testcase d_0293:
        description "chapters/5/script-ch5_3.rpy:302 Вот это да, наша мастерица. Когда я берусь —"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Вот это моя госпожа! Умеешь же ты, когда захочешь!" timeout 60.0
        assert "Вот это моя госпожа! Умеешь же ты, когда захочешь!"
    testcase d_0294:
        description "chapters/5/script-ch5_3.rpy:307 Хм. Похвалы всё равно ничего не дают. Ну что"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Хм! Не думай, что тебе за лесть что-нибудь перепадёт. Ну что, остальные согласны?" timeout 60.0
        assert "Хм! Не думай, что тебе за лесть что-нибудь перепадёт. Ну что, остальные согласны?"
    testcase d_0295:
        description "chapters/5/script-ch5_3.rpy:314 Что ж, ничего не поделать. Ну, как-нибудь вс"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Что ж, ничего не поделать. Ну, как-нибудь всё наладится." timeout 60.0
        assert "Что ж, ничего не поделать. Ну, как-нибудь всё наладится."
    testcase d_0296:
        description "chapters/5/script-ch5_3.rpy:321 …Понятно."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Понятно." timeout 60.0
        assert "…Понятно."
    testcase d_0297:
        description "chapters/5/script-ch5_3.rpy:328 Только смотрите, чтобы никто не узнал."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Только смотрите, чтобы никто не узнал." timeout 60.0
        assert "Только смотрите, чтобы никто не узнал."
    testcase d_0298:
        description "chapters/5/script-ch5_3.rpy:335 Э-э, что? Неужели я один против?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Э-э, что? Неужели я один против?" timeout 60.0
        assert "Э-э, что? Неужели я один против?"
    testcase d_0299:
        description "chapters/5/script-ch5_3.rpy:346 С такой красотою, как у Гиша-сама, простые д"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Да к такому красавцу, как вы, господин Гиш, глядишь, все девчонки из простонародья сбегутся!" timeout 60.0
        assert "Да к такому красавцу, как вы, господин Гиш, глядишь, все девчонки из простонародья сбегутся!"
    testcase d_0300:
        description "chapters/5/script-ch5_3.rpy:351 А, правда? Нет-нет, простые девчонки меня со"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "А, ты думаешь? Нет, не то чтобы меня особенно интересовали простолюдинки…" timeout 60.0
        assert "А, ты думаешь? Нет, не то чтобы меня особенно интересовали простолюдинки…"
    testcase d_0301:
        description "chapters/5/script-ch5_3.rpy:356 Ахахахаха!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ахахахаха!" timeout 60.0
        assert "Ахахахаха!"
    testcase d_0302:
        description "chapters/5/script-ch5_3.rpy:363 Ну вот, опять ты за своё, Гиш…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ну вот, опять ты за своё, Гиш…" timeout 60.0
        assert "Ну вот, опять ты за своё, Гиш…"
    testcase d_0303:
        description "chapters/5/script-ch5_3.rpy:372 Спасибо вам всем. Теперь уж мы как-нибудь справимся."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Спасибо вам всем. Теперь уж мы как-нибудь справимся." timeout 60.0
        assert "Спасибо вам всем. Теперь уж мы как-нибудь справимся."
    testcase d_0304:
        description "chapters/5/script-ch5_3.rpy:378 Хорошо, все. С завтрашнего дня — работаем, д"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Слушайте все! С завтрашнего дня выкладываемся по полной!" timeout 60.0
        assert "Слушайте все! С завтрашнего дня выкладываемся по полной!"
    testcase d_0305:
        description "chapters/5/script-ch5_3.rpy:407 Итак, все, собираемся."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Итак, все, собираемся." timeout 60.0
        assert "Итак, все, собираемся."
    testcase d_0306:
        description "chapters/5/script-ch5_3.rpy:410 Прежде чем объяснять репетиции, позвольте ра"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Прежде чем объяснять, как будут проходить репетиции, я расскажу вам немного подробнее о «Деве Лун-Близнецов»." timeout 60.0
        assert "Прежде чем объяснять, как будут проходить репетиции, я расскажу вам немного подробнее о «Деве Лун-Близнецов»."
    testcase d_0307:
        description "chapters/5/script-ch5_3.rpy:413 Это история давно минувших дней. В некоей ст"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Давным-давно в одном королевстве старый дворянин отправился на охоту и нашёл в лесу маленькую девочку." timeout 60.0
        assert "Давным-давно в одном королевстве старый дворянин отправился на охоту и нашёл в лесу маленькую девочку."
    testcase d_0308:
        description "chapters/5/script-ch5_3.rpy:416 Пожилая аристократическая чета, которой не д"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "У них с женой не было детей, и они решили воспитать девочку, Ноэль, как родную дочь." timeout 60.0
        assert "У них с женой не было детей, и они решили воспитать девочку, Ноэль, как родную дочь."
    testcase d_0309:
        description "chapters/5/script-ch5_3.rpy:419 И десять лет спустя… Ноэль выросла в прекрас"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Прошло десять лет… Ноэль выросла красавицей, и от женихов у неё не было отбоя." timeout 60.0
        assert "Прошло десять лет… Ноэль выросла красавицей, и от женихов у неё не было отбоя."
    testcase d_0310:
        description "chapters/5/script-ch5_3.rpy:422 Однако она отклоняла эти предложения по самы"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Но каждый раз она находила причину для отказа. Ни за кого не желала выходить замуж." timeout 60.0
        assert "Но каждый раз она находила причину для отказа. Ни за кого не желала выходить замуж."
    testcase d_0311:
        description "chapters/5/script-ch5_3.rpy:425 Ибо она обрела память о детстве. И тогда она"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Дело в том, что к ней вернулись воспоминания о детстве. И она узнала правду." timeout 60.0
        assert "Дело в том, что к ней вернулись воспоминания о детстве. И она узнала правду."
    testcase d_0312:
        description "chapters/5/script-ch5_3.rpy:428 О том, что она — тайная дочь короля враждебн"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Она была тайной дочерью короля вражеской страны…" timeout 60.0
        assert "Она была тайной дочерью короля вражеской страны…"
    testcase d_0313:
        description "chapters/5/script-ch5_3.rpy:434 И-и что с ней дальше?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "И-и что с ней дальше?" timeout 60.0
        assert "И-и что с ней дальше?"
    testcase d_0314:
        description "chapters/5/script-ch5_3.rpy:437 Пока готово вот столько. С концовкой, кажетс"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Пока я дошла только до этого места. Над концовкой ещё думаю." timeout 60.0
        assert "Пока я дошла только до этого места. Над концовкой ещё думаю."
    testcase d_0315:
        description "chapters/5/script-ch5_3.rpy:440 Сцена кульминации, которую мы вчера показыва"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Кульминация, которую я вчера разыграла, — лишь один из вариантов." timeout 60.0
        assert "Кульминация, которую я вчера разыграла, — лишь один из вариантов."
    testcase d_0316:
        description "chapters/5/script-ch5_3.rpy:443 Вот как…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0317:
        description "chapters/5/script-ch5_3.rpy:446 Пока начнём с основной подготовки. К полноце"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Для начала займёмся основами. Потерпите немного, к началу репетиций я допишу пьесу." timeout 60.0
        assert "Для начала займёмся основами. Потерпите немного, к началу репетиций я допишу пьесу."
    testcase d_0318:
        description "chapters/5/script-ch5_3.rpy:472 …Что это такое?!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Что это такое?!" timeout 60.0
        assert "…Что это такое?!"
    testcase d_0319:
        description "chapters/5/script-ch5_3.rpy:475 Почему я должна отрабатывать ходьбу, эти чре"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Зачем нам учиться ходить и так нелепо размахивать руками?!" timeout 60.0
        assert "Зачем нам учиться ходить и так нелепо размахивать руками?!"
    testcase d_0320:
        description "chapters/5/script-ch5_3.rpy:478 И ещё диафрагмальное дыхание и постановка го"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "И ещё диафрагмальное дыхание и постановка голоса!" timeout 60.0
        assert "И ещё диафрагмальное дыхание и постановка голоса!"
    testcase d_0321:
        description "chapters/5/script-ch5_3.rpy:484 Постановка голоса — не моё."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Постановка голоса — не моё." timeout 60.0
        assert "Постановка голоса — не моё."
    testcase d_0322:
        description "chapters/5/script-ch5_3.rpy:491 У преувеличенных движений и чётких перепадов"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Мы не зря делаем движения такими широкими и выразительными." timeout 60.0
        assert "Мы не зря делаем движения такими широкими и выразительными."
    testcase d_0323:
        description "chapters/5/script-ch5_3.rpy:494 Когда вы смотрите на сцену из зрительного за"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Из зала до сцены бывает далеко, да и освещение порой тусклое. Мелких жестов зритель просто не заметит." timeout 60.0
        assert "Из зала до сцены бывает далеко, да и освещение порой тусклое. Мелких жестов зритель просто не заметит."
    testcase d_0324:
        description "chapters/5/script-ch5_3.rpy:497 Кстати, пышные костюмы и грим — по той же пр"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "По той же причине у актёров такие яркие костюмы и грим." timeout 60.0
        assert "По той же причине у актёров такие яркие костюмы и грим."
    testcase d_0325:
        description "chapters/5/script-ch5_3.rpy:504 Фу-уун. Действительно, вдали мелочи не разгл"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Хм… Ну да, если что-то совсем маленькое, издалека и не разглядишь. Правда, Луиза?" timeout 60.0
        assert "Хм… Ну да, если что-то совсем маленькое, издалека и не разглядишь. Правда, Луиза?"
    testcase d_0326:
        description "chapters/5/script-ch5_3.rpy:509 Т-ты куда это смотришь?!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Т-ты куда это смотришь?!" timeout 60.0
        assert "Т-ты куда это смотришь?!"
    testcase d_0327:
        description "chapters/5/script-ch5_3.rpy:516 И театр, к тому же, велик. Чтобы голос был с"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "К тому же театр большой. Чтобы тебя было слышно даже в последнем ряду, нужен сильный голос." timeout 60.0
        assert "К тому же театр большой. Чтобы тебя было слышно даже в последнем ряду, нужен сильный голос."
    testcase d_0328:
        description "chapters/5/script-ch5_3.rpy:521 Попробуйте давать спектакли каждый день. Есл"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "А теперь представьте, что вы играете каждый день. Если говорить на связках, мигом сорвёте голос!" timeout 60.0
        assert "А теперь представьте, что вы играете каждый день. Если говорить на связках, мигом сорвёте голос!"
    testcase d_0329:
        description "chapters/5/script-ch5_3.rpy:528 Это я понимаю, но…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Это я понимаю, но…" timeout 60.0
        assert "Это я понимаю, но…"
    testcase d_0330:
        description "chapters/5/script-ch5_3.rpy:535 И-и всё это ради каких-то простолюдинов…?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "И-и всё это ради каких-то простолюдинов…?" timeout 60.0
        assert "И-и всё это ради каких-то простолюдинов…?"
    testcase d_0331:
        description "chapters/5/script-ch5_3.rpy:540 Перед перерывом у меня к вам разговор. Мадем"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Перед перерывом у меня к вам разговор. Мадемуазель Вальер!" timeout 60.0
        assert "Перед перерывом у меня к вам разговор. Мадемуазель Вальер!"
    testcase d_0332:
        description "chapters/5/script-ch5_3.rpy:547 Опять! Это ещё какие-то занятия по актёрском"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ну что ещё? Опять будете учить меня играть?!" timeout 60.0
        assert "Ну что ещё? Опять будете учить меня играть?!"
    testcase d_0333:
        description "chapters/5/script-ch5_3.rpy:550 Нет, скорее — знакомая мадемуазель Вальер по"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Нет, тут одна ваша знакомая тоже хочет сыграть в спектакле, хоть и спохватилась в последний момент…" timeout 60.0
        assert "Нет, тут одна ваша знакомая тоже хочет сыграть в спектакле, хоть и спохватилась в последний момент…"
    testcase d_0334:
        description "chapters/5/script-ch5_3.rpy:555 …Знакомая? Кто?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Знакомая? Кто?" timeout 60.0
        assert "…Знакомая? Кто?"
    testcase d_0335:
        description "chapters/5/script-ch5_3.rpy:567 Это я, Луиза."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Это я, Луиза." timeout 60.0
        assert "Это я, Луиза."
    testcase d_0336:
        description "chapters/5/script-ch5_3.rpy:570 …Что?! А-ааа!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Что?! А-ааа!" timeout 60.0
        assert "…Что?! А-ааа!"
    testcase d_0337:
        description "chapters/5/script-ch5_3.rpy:575 «Подруга» — встретились мы в неожиданном мес"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ну и что, что ты встретила «подругу» в неожиданном месте? Не стоит так удивляться…" timeout 60.0
        assert "Ну и что, что ты встретила «подругу» в неожиданном месте? Не стоит так удивляться…"
    testcase d_0338:
        description "chapters/5/script-ch5_3.rpy:578 Н-ну…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Н-ну…" timeout 60.0
        assert "Н-ну…"
    testcase d_0339:
        description "chapters/5/script-ch5_3.rpy:585 Вы тоже ученица магической академии? Кажется"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Вы тоже учитесь в Магической академии? Мне кажется, я вас где-то видела." timeout 60.0
        assert "Вы тоже учитесь в Магической академии? Мне кажется, я вас где-то видела."
    testcase d_0340:
        description "chapters/5/script-ch5_3.rpy:588 Д-да. Она не ученица академии, но… моя детск"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Н-ну, она не из Академии. Мы с ней подруги детства… Точнее, лучшие подруги." timeout 60.0
        assert "Н-ну, она не из Академии. Мы с ней подруги детства… Точнее, лучшие подруги."
    testcase d_0341:
        description "chapters/5/script-ch5_3.rpy:591 Угу."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Угу." timeout 60.0
        assert "Угу."
    testcase d_0342:
        description "chapters/5/script-ch5_3.rpy:594 Имя, стало быть, «Риэтта», как я слышала? Та"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Я правильно расслышала? Вас зовут Риэтта?" timeout 60.0
        assert "Я правильно расслышала? Вас зовут Риэтта?"
    testcase d_0343:
        description "chapters/5/script-ch5_3.rpy:597 Да. Прошу звать меня Риэттой."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Да. Прошу звать меня Риэттой." timeout 60.0
        assert "Да. Прошу звать меня Риэттой."
    testcase d_0344:
        description "chapters/5/script-ch5_3.rpy:602 Господин фамильяр?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Господин фамильяр?" timeout 60.0
        assert "Господин фамильяр?"
    testcase d_0345:
        description "chapters/5/script-ch5_3.rpy:605 Д-да!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Д-да!" timeout 60.0
        assert "Д-да!"
    testcase d_0346:
        description "chapters/5/script-ch5_3.rpy:608 …Даже если моё лицо кому-то знакомо, меня уз"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Моё лицо многим знакомо, а узнают меня на удивление редко. Хи-хи." timeout 60.0
        assert "…Моё лицо многим знакомо, а узнают меня на удивление редко. Хи-хи."
    testcase d_0347:
        description "chapters/5/script-ch5_3.rpy:623 …Д-да, это верно."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Д-да, это верно." timeout 60.0
        assert "…Д-да, это верно."
    testcase d_0348:
        description "chapters/5/script-ch5_3.rpy:626 Или это из-за платья?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Или это из-за платья?" timeout 60.0
        assert "Или это из-за платья?"
    testcase d_0349:
        description "chapters/5/script-ch5_3.rpy:629 Д-да…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Д-да…" timeout 60.0
        assert "Д-да…"
    testcase d_0350:
        description "chapters/5/script-ch5_3.rpy:651 …В этом-то и дело. Никто и подумать не может"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Ну так ещё бы. Никому и в голову не придёт, что вы можете оказаться здесь." timeout 60.0
        assert "…Ну так ещё бы. Никому и в голову не придёт, что вы можете оказаться здесь."
    testcase d_0351:
        description "chapters/5/script-ch5_3.rpy:654 И потом: увидеть вас так близко могли только"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Да и вблизи вас видели только очень знатные люди, верно?" timeout 60.0
        assert "Да и вблизи вас видели только очень знатные люди, верно?"
    testcase d_0352:
        description "chapters/5/script-ch5_3.rpy:657 Уфуфуфу…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Уфуфуфу…" timeout 60.0
        assert "Уфуфуфу…"
    testcase d_0353:
        description "chapters/5/script-ch5_3.rpy:681 В-всё в порядке?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "В-всё в порядке?" timeout 60.0
        assert "В-всё в порядке?"
    testcase d_0354:
        description "chapters/5/script-ch5_3.rpy:684 Всё прекрасно. В замке я получила разрешение"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Всё в порядке. Во дворце мне дали разрешение. Разумеется, об этом знают только высшие чины." timeout 60.0
        assert "Всё в порядке. Во дворце мне дали разрешение. Разумеется, об этом знают только высшие чины."
    testcase d_0355:
        description "chapters/5/script-ch5_3.rpy:687 Только это се-крет, договорились?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Только это се-крет, договорились?" timeout 60.0
        assert "Только это се-крет, договорились?"
    testcase d_0356:
        description "chapters/5/script-ch5_3.rpy:692 Д-да!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Д-да!" timeout 60.0
        assert "Д-да!"
    testcase d_0357:
        description "chapters/5/script-ch5_3.rpy:714 Маленькую принцессу Ноэль, вовлечённую в бор"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "В соседнем королевстве разгорелась борьба за власть. Верный слуга тайно вывез оттуда юную принцессу Ноэль, оказавшуюся в самой гуще событий." timeout 60.0
        assert "В соседнем королевстве разгорелась борьба за власть. Верный слуга тайно вывез оттуда юную принцессу Ноэль, оказавшуюся в самой гуще событий."
    testcase d_0358:
        description "chapters/5/script-ch5_3.rpy:717 Однако, потерявшись в глубоком лесу, она, ут"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Но в лесной чаще она заблудилась и потеряла память. Там её, словно подкидыша, и подобрал старый дворянин." timeout 60.0
        assert "Но в лесной чаще она заблудилась и потеряла память. Там её, словно подкидыша, и подобрал старый дворянин."
    testcase d_0359:
        description "chapters/5/script-ch5_3.rpy:720 …Девочка, что каждую ночь вздыхала, глядя на"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Каждую ночь девочка со вздохом смотрела на две луны в небе." timeout 60.0
        assert "…Каждую ночь девочка со вздохом смотрела на две луны в небе."
    testcase d_0360:
        description "chapters/5/script-ch5_3.rpy:723 Что если она вмешается — выйдет худшее. В св"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Где-то в глубине утраченных воспоминаний таилось знание. Того, кто свяжет с ней свою судьбу, ждёт беда." timeout 60.0
        assert "Где-то в глубине утраченных воспоминаний таилось знание. Того, кто свяжет с ней свою судьбу, ждёт беда."
    testcase d_0361:
        description "chapters/5/script-ch5_3.rpy:726 Ноэль, отклонявшая предложения, задавая нево"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ноэль задавала женихам невыполнимые задачи и одного за другим отвергала их. Но слухи дошли до принца Кейна. С их встречи и началась трагедия." timeout 60.0
        assert "Ноэль задавала женихам невыполнимые задачи и одного за другим отвергала их. Но слухи дошли до принца Кейна. С их встречи и началась трагедия."
    testcase d_0362:
        description "chapters/5/script-ch5_3.rpy:729 Да, двое влюбились. На этом прошлый раз и за"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Да, они полюбили друг друга. Вот вам и продолжение вчерашнего рассказа." timeout 60.0
        assert "Да, они полюбили друг друга. Вот вам и продолжение вчерашнего рассказа."
    testcase d_0363:
        description "chapters/5/script-ch5_3.rpy:735 Всё это прекрасно, но голосовые упражнения м"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Это всё прекрасно, но мне уже до смерти надоели упражнения для голоса." timeout 60.0
        assert "Это всё прекрасно, но мне уже до смерти надоели упражнения для голоса."
    testcase d_0364:
        description "chapters/5/script-ch5_3.rpy:742 Прыгать и летать по сцене… Я и не думала, чт"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Столько скакать по сцене… Я и не думала, что это так выматывает…" timeout 60.0
        assert "Столько скакать по сцене… Я и не думала, что это так выматывает…"
    testcase d_0365:
        description "chapters/5/script-ch5_3.rpy:748 ……."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0366:
        description "chapters/5/script-ch5_3.rpy:755 …Играть на сцене, оказывается, непросто."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Играть на сцене, оказывается, непросто." timeout 60.0
        assert "…Играть на сцене, оказывается, непросто."
    testcase d_0367:
        description "chapters/5/script-ch5_3.rpy:762 Ну-ка, хватит болтать!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ну-ка, хватит болтать!" timeout 60.0
        assert "Ну-ка, хватит болтать!"
    testcase d_0368:
        description "chapters/5/script-ch5_3.rpy:765 Вместо того чтобы ныть, лучше как следует отработайте основы!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Вместо того чтобы ныть, лучше как следует отработайте основы!" timeout 60.0
        assert "Вместо того чтобы ныть, лучше как следует отработайте основы!"
    testcase d_0369:
        description "chapters/5/script-ch5_3.rpy:768 На сцене такие титулы, как «дворянин» или «п"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "На сцене неважно, дворянин ты или простолюдин!" timeout 60.0
        assert "На сцене неважно, дворянин ты или простолюдин!"
    testcase d_0370:
        description "chapters/5/script-ch5_3.rpy:775 Сегодня у меня нет настроения. Я пойду навер"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Сегодня я не в настроении. Пожалуй, на сегодня хватит." timeout 60.0
        assert "Сегодня я не в настроении. Пожалуй, на сегодня хватит."
    testcase d_0371:
        description "chapters/5/script-ch5_3.rpy:782 П-подожди!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "П-подожди!" timeout 60.0
        assert "П-подожди!"
    testcase d_0372:
        description "chapters/5/script-ch5_3.rpy:787 Если мне и нужно заложить основу, так необяз"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Чтобы отработать основы, мне необязательно торчать здесь. Сама позанимаюсь. Сама!" timeout 60.0
        assert "Чтобы отработать основы, мне необязательно торчать здесь. Сама позанимаюсь. Сама!"
    testcase d_0373:
        description "chapters/5/script-ch5_3.rpy:792 Хорошо, идите. Кто не хочет заниматься, тот "
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ну и уходи. Не хочешь заниматься — обойдёмся без тебя." timeout 60.0
        assert "Ну и уходи. Не хочешь заниматься — обойдёмся без тебя."
    testcase d_0374:
        description "chapters/5/script-ch5_3.rpy:799 Тогда и я…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Тогда и я…" timeout 60.0
        assert "Тогда и я…"
    testcase d_0375:
        description "chapters/5/script-ch5_3.rpy:806 …Эй, постой! Гиш!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Эй, постой! Гиш!" timeout 60.0
        assert "…Эй, постой! Гиш!"
    testcase d_0376:
        description "chapters/5/script-ch5_3.rpy:813 В-все, успокойтесь! Мы же столько перенесли,"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "П-прошу вас, успокойтесь! Мы ведь все так старались!" timeout 60.0
        assert "П-прошу вас, успокойтесь! Мы ведь все так старались!"
    testcase d_0377:
        description "chapters/5/script-ch5_3.rpy:840 Кирхе! П-подожди…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Кирхе! П-подожди…" timeout 60.0
        assert "Кирхе! П-подожди…"
    testcase d_0378:
        description "chapters/5/script-ch5_3.rpy:845 ……."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0379:
        description "chapters/5/script-ch5_3.rpy:850 Т-Табита! Надо остановить Кирхе…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Т-Табита! Надо остановить Кирхе…" timeout 60.0
        assert "Т-Табита! Надо остановить Кирхе…"
    testcase d_0380:
        description "chapters/5/script-ch5_3.rpy:855 Всё в порядке."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Всё в порядке." timeout 60.0
        assert "Всё в порядке."
    testcase d_0381:
        description "chapters/5/script-ch5_3.rpy:859 Н-но!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Н-но!" timeout 60.0
        assert "Н-но!"
    testcase d_0382:
        description "chapters/5/script-ch5_3.rpy:883 М-Монмон!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "М-Монмон!" timeout 60.0
        assert "М-Монмон!"
    testcase d_0383:
        description "chapters/5/script-ch5_3.rpy:888 Я понимаю, что срочно, но не могли бы вы нак"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Я понимаю, дело срочное, но ты не мог бы наконец перестать меня так называть?" timeout 60.0
        assert "Я понимаю, дело срочное, но ты не мог бы наконец перестать меня так называть?"
    testcase d_0384:
        description "chapters/5/script-ch5_3.rpy:893 П-прости!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "П-прости!" timeout 60.0
        assert "П-прости!"
    testcase d_0385:
        description "chapters/5/script-ch5_3.rpy:898 …Я знаю, что ты хочешь сказать. Не волнуйся."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Я знаю, что ты хочешь сказать. Не волнуйся." timeout 60.0
        assert "…Я знаю, что ты хочешь сказать. Не волнуйся."
    testcase d_0386:
        description "chapters/5/script-ch5_3.rpy:903 …Д-да. П-пожалуйшта…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Д-да. П-пожалуйшта…" timeout 60.0
        assert "…Д-да. П-пожалуйшта…"
    testcase d_0387:
        description "chapters/5/script-ch5_3.rpy:945 …О? Луиза остаётся? Неожиданно."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…О? Луиза остаётся? Неожиданно." timeout 60.0
        assert "…О? Луиза остаётся? Неожиданно."
    testcase d_0388:
        description "chapters/5/script-ch5_3.rpy:951 …Мне не нравится, когда ты посреди дела сдаё"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Не хочу, как ты, сдаваться на полпути. Это всё равно что сбежать." timeout 60.0
        assert "…Не хочу, как ты, сдаваться на полпути. Это всё равно что сбежать."
    testcase d_0389:
        description "chapters/5/script-ch5_3.rpy:956 …Хмф. Ну, тогда уж постарайся."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Хмф. Ну, тогда уж постарайся." timeout 60.0
        assert "…Хмф. Ну, тогда уж постарайся."
    testcase d_0390:
        description "chapters/5/script-ch5_4.rpy:134 Как же все нынешние молодые люди такие! А ве"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "Как же все нынешние молодые люди такие! А ведь талант у них прекрасный — жалко же его растрачивать." timeout 60.0
        assert "Как же все нынешние молодые люди такие! А ведь талант у них прекрасный — жалко же его растрачивать."
    testcase d_0391:
        description "chapters/5/script-ch5_4.rpy:143 Сайто-сан… Я всё это время в том же духе выс"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "Сайто-сан… Я всё это время в том же духе выслушивала жалобы всех…." timeout 60.0
        assert "Сайто-сан… Я всё это время в том же духе выслушивала жалобы всех…."
    testcase d_0392:
        description "chapters/5/script-ch5_4.rpy:159 Подождите-ка, я же слушаю! Право же, нынешни"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "Подождите-ка, я же слушаю! Право же, нынешние молодые люди!" timeout 60.0
        assert "Подождите-ка, я же слушаю! Право же, нынешние молодые люди!"
    testcase d_0393:
        description "chapters/5/script-ch5_4.rpy:185 Они — лучшие товарищи. Ну, конечно, избалова"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "Они — лучшие товарищи. Ну, конечно, избалованы, и некоторые из них невыносимы…." timeout 60.0
        assert "Они — лучшие товарищи. Ну, конечно, избалованы, и некоторые из них невыносимы…."
    testcase d_0394:
        description "chapters/5/script-ch5_4.rpy:188 Но они не из тех, кто действует небрежно."
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "Но они не из тех, кто действует небрежно." timeout 60.0
        assert "Но они не из тех, кто действует небрежно."
    testcase d_0395:
        description "chapters/5/script-ch5_4.rpy:208 Н-нет, на этот раз я тоже считаю, что винова"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "Н-нет, на этот раз я тоже считаю, что виновата тут и их избалованность." timeout 60.0
        assert "Н-нет, на этот раз я тоже считаю, что виновата тут и их избалованность."
    testcase d_0396:
        description "chapters/5/script-ch5_4.rpy:211 Думаю, они слишком задумываются о всяких сло"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "Думаю, они слишком задумываются о всяких сложных вещах: о репутации семьи и о прочем." timeout 60.0
        assert "Думаю, они слишком задумываются о всяких сложных вещах: о репутации семьи и о прочем."
    testcase d_0397:
        description "chapters/5/script-ch5_4.rpy:214 Ну, дворяне — такой народ."
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "Ну, дворяне — такой народ." timeout 60.0
        assert "Ну, дворяне — такой народ."
    testcase d_0398:
        description "chapters/5/script-ch5_4.rpy:234 Что ж, пожалуй, да. И правда — избалованы, ч"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "Что ж, пожалуй, да. И правда — избалованы, чужих слов не слушают. Тотчас же заведут речь о простолюдинах." timeout 60.0
        assert "Что ж, пожалуй, да. И правда — избалованы, чужих слов не слушают. Тотчас же заведут речь о простолюдинах."
    testcase d_0399:
        description "chapters/5/script-ch5_4.rpy:237 Но они не те, кто бросает всё на полпути. Хо"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "Но они не те, кто бросает всё на полпути. Хоть это мне поверьте?" timeout 60.0
        assert "Но они не те, кто бросает всё на полпути. Хоть это мне поверьте?"
    testcase d_0400:
        description "chapters/5/script-ch5_4.rpy:271 О-о, мне это говорить неудобно. Ведь именно "
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "О-о, мне это говорить неудобно. Ведь именно я всё время таскаю на себе их избалованность!" timeout 60.0
        assert "О-о, мне это говорить неудобно. Ведь именно я всё время таскаю на себе их избалованность!"
    testcase d_0401:
        description "chapters/5/script-ch5_4.rpy:277 Похоже, Сайто тоже немало настрадался."
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "Похоже, Сайто тоже немало настрадался." timeout 60.0
        assert "Похоже, Сайто тоже немало настрадался."
    testcase d_0402:
        description "chapters/5/script-ch5_4.rpy:296 Кстати. А что с другими актёрами? Их что-то "
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "Кстати. А что с другими актёрами? Их что-то не видно." timeout 60.0
        assert "Кстати. А что с другими актёрами? Их что-то не видно."
    testcase d_0403:
        description "chapters/5/script-ch5_4.rpy:308 В этот раз не нашлось актёра, подходящего по"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "В этот раз не нашлось актёра, подходящего по образу." timeout 60.0
        assert "В этот раз не нашлось актёра, подходящего по образу."
    testcase d_0404:
        description "chapters/5/script-ch5_4.rpy:313 Вы, хоть и любители, как нельзя лучше подход"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "Вы, хоть и любители, как нельзя лучше подходите под образ этой пьесы… поэтому я и позвала вас — непременно хочу вас использовать." timeout 60.0
        assert "Вы, хоть и любители, как нельзя лучше подходите под образ этой пьесы… поэтому я и позвала вас — непременно хочу вас использовать."
    testcase d_0405:
        description "chapters/5/script-ch5_4.rpy:319 С-со так это было!"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "С-со так это было!" timeout 60.0
        assert "С-со так это было!"
    testcase d_0406:
        description "chapters/5/script-ch5_4.rpy:351 ……."
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0407:
        description "chapters/5/script-ch5_4.rpy:379 У-ух, вах! Она заметила!"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "У-ух, вах! Она заметила!" timeout 60.0
        assert "У-ух, вах! Она заметила!"
    testcase d_0408:
        description "chapters/5/script-ch5_4.rpy:403 У-ух! Она заметила!"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "У-ух! Она заметила!" timeout 60.0
        assert "У-ух! Она заметила!"
    testcase d_0409:
        description "chapters/5/script-ch5_4.rpy:433 У-у-ух! Я-испугался!"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "У-у-ух! Я-испугался!" timeout 60.0
        assert "У-у-ух! Я-испугался!"
    testcase d_0410:
        description "chapters/5/script-ch5_4.rpy:450 Книга по магии управления?"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "Книга по магии управления?" timeout 60.0
        assert "Книга по магии управления?"
    testcase d_0411:
        description "chapters/5/script-ch5_4.rpy:453 Название — «Книга о том, как стать идеальным"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "Название — «Книга о том, как стать идеальным начальником»." timeout 60.0
        assert "Название — «Книга о том, как стать идеальным начальником»."
    testcase d_0412:
        description "chapters/5/script-ch5_4.rpy:458 С-со так вот как."
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "С-со так вот как." timeout 60.0
        assert "С-со так вот как."
    testcase d_0413:
        description "chapters/5/script-ch5_4.rpy:463 Не волнуйся, ты-то сможешь."
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "Не волнуйся, ты-то сможешь." timeout 60.0
        assert "Не волнуйся, ты-то сможешь."
    testcase d_0414:
        description "chapters/5/script-ch5_4.rpy:466 Ха?"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0415:
        description "chapters/5/script-ch5_4.rpy:471 Верь в себя."
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "Верь в себя." timeout 60.0
        assert "Верь в себя."
    testcase d_0416:
        description "chapters/5/script-ch5_4.rpy:476 А, а-а! Понял!"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "А, а-а! Понял!" timeout 60.0
        assert "А, а-а! Понял!"
    testcase d_0417:
        description "chapters/5/script-ch5_4.rpy:479 Спасибо, Табита! Я постараюсь!"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "Спасибо, Табита! Я постараюсь!" timeout 60.0
        assert "Спасибо, Табита! Я постараюсь!"
    testcase d_0418:
        description "chapters/5/script-ch5_4.rpy:487 И правда подействовало."
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "И правда подействовало." timeout 60.0
        assert "И правда подействовало."
    testcase d_0419:
        description "chapters/5/script-ch5_4.rpy:499 Неужели Табита так меня ободряет… Надо стара"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "Неужели Табита так меня ободряет… Надо стараться." timeout 60.0
        assert "Неужели Табита так меня ободряет… Надо стараться."
    testcase d_0420:
        description "chapters/5/script-ch5_4.rpy:506 …Эй, напарник. Не слишком ли ты простодушен?"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "…Эй, напарник. Не слишком ли ты простодушен?" timeout 60.0
        assert "…Эй, напарник. Не слишком ли ты простодушен?"
    testcase d_0421:
        description "chapters/5/script-ch5_4.rpy:535 Почему же вы вступили в такую труппу?!"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Почему же вы вступили в такую труппу?!" timeout 60.0
        assert "Почему же вы вступили в такую труппу?!"
    testcase d_0422:
        description "chapters/5/script-ch5_4.rpy:538 О, но и мне ведь интересна труппа."
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "О, но и мне ведь интересна труппа." timeout 60.0
        assert "О, но и мне ведь интересна труппа."
    testcase d_0423:
        description "chapters/5/script-ch5_4.rpy:541 Но это же не значит, что нужно выходить на с"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Но это же не значит, что нужно выходить на сцену!" timeout 60.0
        assert "Но это же не значит, что нужно выходить на сцену!"
    testcase d_0424:
        description "chapters/5/script-ch5_4.rpy:552 А, Хирага-кун!"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "А, Хирага-кун!" timeout 60.0
        assert "А, Хирага-кун!"
    testcase d_0425:
        description "chapters/5/script-ch5_4.rpy:558 …З-здрасте."
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "…З-здрасте." timeout 60.0
        assert "…З-здрасте."
    testcase d_0426:
        description "chapters/5/script-ch5_4.rpy:565 Спасибо за труд. Фамильяр-сан."
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Спасибо за труд. Фамильяр-сан." timeout 60.0
        assert "Спасибо за труд. Фамильяр-сан."
    testcase d_0427:
        description "chapters/5/script-ch5_4.rpy:571 Вы точно в порядке? Занимаясь такими вещами."
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Вы точно в порядке? Занимаясь такими вещами." timeout 60.0
        assert "Вы точно в порядке? Занимаясь такими вещами."
    testcase d_0428:
        description "chapters/5/script-ch5_4.rpy:578 Д-да, конечно, я не в порядке!"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Д-да, конечно, я не в порядке!" timeout 60.0
        assert "Д-да, конечно, я не в порядке!"
    testcase d_0429:
        description "chapters/5/script-ch5_4.rpy:583 Всё в порядке… Пока простолюдины не узнают."
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Всё в порядке… Пока простолюдины не узнают." timeout 60.0
        assert "Всё в порядке… Пока простолюдины не узнают."
    testcase d_0430:
        description "chapters/5/script-ch5_4.rpy:588 Т-такое небрежное!"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Т-такое небрежное!" timeout 60.0
        assert "Т-такое небрежное!"
    testcase d_0431:
        description "chapters/5/script-ch5_4.rpy:595 А, н-но… Ведь все так хорошо танцуют и играю"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "А, н-но… Ведь все так хорошо танцуют и играют, правда?" timeout 60.0
        assert "А, н-но… Ведь все так хорошо танцуют и играют, правда?"
    testcase d_0432:
        description "chapters/5/script-ch5_4.rpy:598 Н-ну, танцы ведь это аристократическое занят"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Н-ну, танцы ведь это аристократическое занятие…." timeout 60.0
        assert "Н-ну, танцы ведь это аристократическое занятие…."
    testcase d_0433:
        description "chapters/5/script-ch5_4.rpy:603 Ах… аристократическое занятие, значит… А я-т"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Ах… аристократическое занятие, значит… А я-то по сравнению с этим…." timeout 60.0
        assert "Ах… аристократическое занятие, значит… А я-то по сравнению с этим…."
    testcase d_0434:
        description "chapters/5/script-ch5_4.rpy:608 Напарник, скажи ей что-нибудь… Она ведь и пр"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Напарник, скажи ей что-нибудь… Она ведь и правда расстроилась?" timeout 60.0
        assert "Напарник, скажи ей что-нибудь… Она ведь и правда расстроилась?"
    testcase d_0435:
        description "chapters/5/script-ch5_4.rpy:621 Ну, даже если они такое говорят."
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Ну, даже если они такое говорят." timeout 60.0
        assert "Ну, даже если они такое говорят."
    testcase d_0436:
        description "chapters/5/script-ch5_4.rpy:641 Ценность девушки не в танцах и прочем!"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Ценность девушки не в танцах и прочем!" timeout 60.0
        assert "Ценность девушки не в танцах и прочем!"
    testcase d_0437:
        description "chapters/5/script-ch5_4.rpy:647 Э, правда?"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Э, правда?" timeout 60.0
        assert "Э, правда?"
    testcase d_0438:
        description "chapters/5/script-ch5_4.rpy:650 Даже если она немного умеет танцевать, что э"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Даже если она немного умеет танцевать, что это доказывает! У Харуны есть то, чего нет у Луизы!" timeout 60.0
        assert "Даже если она немного умеет танцевать, что это доказывает! У Харуны есть то, чего нет у Луизы!"
    testcase d_0439:
        description "chapters/5/script-ch5_4.rpy:657 Сайто, спрошу для сравнения. Что такого есть"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Сайто, спрошу для сравнения. Что такого есть у Харуны, чего нет у меня?" timeout 60.0
        assert "Сайто, спрошу для сравнения. Что такого есть у Харуны, чего нет у меня?"
    testcase d_0440:
        description "chapters/5/script-ch5_4.rpy:664 Ну, в-вот… что же такого, наверное."
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Ну, в-вот… что же такого, наверное." timeout 60.0
        assert "Ну, в-вот… что же такого, наверное."
    testcase d_0441:
        description "chapters/5/script-ch5_4.rpy:671 Хирага-кун…"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Хирага-кун…" timeout 60.0
        assert "Хирага-кун…"
    testcase d_0442:
        description "chapters/5/script-ch5_4.rpy:687 А не лучше ли спросить у Луизы? У Луизы… про"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "А не лучше ли спросить у Луизы? У Луизы… про танцы и всё такое…" timeout 60.0
        assert "А не лучше ли спросить у Луизы? У Луизы… про танцы и всё такое…"
    testcase d_0443:
        description "chapters/5/script-ch5_4.rpy:693 Э?"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0444:
        description "chapters/5/script-ch5_4.rpy:696 Раз уж представилась такая возможность, стои"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Раз уж представилась такая возможность, стоит же поучиться аристократическому занятию!" timeout 60.0
        assert "Раз уж представилась такая возможность, стоит же поучиться аристократическому занятию!"
    testcase d_0445:
        description "chapters/5/script-ch5_4.rpy:701 С-со, ты прав. Надо это считать хорошей возм"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "С-со, ты прав. Надо это считать хорошей возможностью." timeout 60.0
        assert "С-со, ты прав. Надо это считать хорошей возможностью."
    testcase d_0446:
        description "chapters/5/script-ch5_4.rpy:717 У Харуны есть свои достоинства, говорю же!"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "У Харуны есть свои достоинства, говорю же!" timeout 60.0
        assert "У Харуны есть свои достоинства, говорю же!"
    testcase d_0447:
        description "chapters/5/script-ch5_4.rpy:723 …С-со, может быть?"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "…С-со, может быть?" timeout 60.0
        assert "…С-со, может быть?"
    testcase d_0448:
        description "chapters/5/script-ch5_4.rpy:728 Н-наверное."
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Н-наверное." timeout 60.0
        assert "Н-наверное."
    testcase d_0449:
        description "chapters/5/script-ch5_4.rpy:733 Хе-хе-хе… Спасибо, Хирага-кун. За то, что по"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Хе-хе-хе… Спасибо, Хирага-кун. За то, что подбодрил меня." timeout 60.0
        assert "Хе-хе-хе… Спасибо, Хирага-кун. За то, что подбодрил меня."
    testcase d_0450:
        description "chapters/5/script-ch5_4.rpy:754 Для начала и Сайто надо помочь с танцем. А т"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Для начала и Сайто надо помочь с танцем. А то он совсем безнадёжен." timeout 60.0
        assert "Для начала и Сайто надо помочь с танцем. А то он совсем безнадёжен."
    testcase d_0451:
        description "chapters/5/script-ch5_4.rpy:759 Г-ге! Неужели всё так и выйдет?"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Г-ге! Неужели всё так и выйдет?" timeout 60.0
        assert "Г-ге! Неужели всё так и выйдет?"
    testcase d_0452:
        description "chapters/5/script-ch5_4.rpy:766 С-со, да. И Хирага-кун надо заставить старат"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "С-со, да. И Хирага-кун надо заставить стараться!" timeout 60.0
        assert "С-со, да. И Хирага-кун надо заставить стараться!"
    testcase d_0453:
        description "chapters/5/script-ch5_4.rpy:773 Тогда и я помогу."
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "Тогда и я помогу." timeout 60.0
        assert "Тогда и я помогу."
    testcase d_0454:
        description "chapters/5/script-ch5_4.rpy:785 П-помогитееее!"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "П-помогитееее!" timeout 60.0
        assert "П-помогитееее!"
    testcase d_0455:
        description "chapters/5/script-ch5_4.rpy:808 Йо, Кирхе."
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Йо, Кирхе." timeout 60.0
        assert "Йо, Кирхе."
    testcase d_0456:
        description "chapters/5/script-ch5_4.rpy:814 …Ай! Ой, что случилось? Мой дорогой?"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "…Ай! Ой, что случилось? Мой дорогой?" timeout 60.0
        assert "…Ай! Ой, что случилось? Мой дорогой?"
    testcase d_0457:
        description "chapters/5/script-ch5_4.rpy:820 Э-э, ну, это…"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Э-э, ну, это…" timeout 60.0
        assert "Э-э, ну, это…"
    testcase d_0458:
        description "chapters/5/script-ch5_4.rpy:825 …Ты ведь не вернёшься к репетиции, верно?"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "…Ты ведь не вернёшься к репетиции, верно?" timeout 60.0
        assert "…Ты ведь не вернёшься к репетиции, верно?"
    testcase d_0459:
        description "chapters/5/script-ch5_4.rpy:828 У-ум… нет, ну… …Да."
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "У-ум… нет, ну… …Да." timeout 60.0
        assert "У-ум… нет, ну… …Да."
    testcase d_0460:
        description "chapters/5/script-ch5_4.rpy:833 Э-э-э… Ну ведь это морока, понимаешь…"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Э-э-э… Ну ведь это морока, понимаешь…" timeout 60.0
        assert "Э-э-э… Ну ведь это морока, понимаешь…"
    testcase d_0461:
        description "chapters/5/script-ch5_4.rpy:854 М-морока, говоришь…? Ну и что за небрежность"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "М-морока, говоришь…? Ну и что за небрежность!" timeout 60.0
        assert "М-морока, говоришь…? Ну и что за небрежность!"
    testcase d_0462:
        description "chapters/5/script-ch5_4.rpy:859 Ну-ну, хватит. Оставь… Тебе же и так надоело"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Ну-ну, хватит. Оставь… Тебе же и так надоело." timeout 60.0
        assert "Ну-ну, хватит. Оставь… Тебе же и так надоело."
    testcase d_0463:
        description "chapters/5/script-ch5_4.rpy:862 Ты так говоришь, но!"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Ты так говоришь, но!" timeout 60.0
        assert "Ты так говоришь, но!"
    testcase d_0464:
        description "chapters/5/script-ch5_4.rpy:865 Уфуфуфу…"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Уфуфуфу…" timeout 60.0
        assert "Уфуфуфу…"
    testcase d_0465:
        description "chapters/5/script-ch5_4.rpy:882 Ну, возвращайся…."
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Ну, возвращайся…." timeout 60.0
        assert "Ну, возвращайся…."
    testcase d_0466:
        description "chapters/5/script-ch5_4.rpy:887 Как бы мне поступить~?"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Как бы мне поступить~?" timeout 60.0
        assert "Как бы мне поступить~?"
    testcase d_0467:
        description "chapters/5/script-ch5_4.rpy:892 Всё-таки на сцене блестеть может только Кирх"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Всё-таки на сцене блестеть может только Кирхе!" timeout 60.0
        assert "Всё-таки на сцене блестеть может только Кирхе!"
    testcase d_0468:
        description "chapters/5/script-ch5_4.rpy:897 …О-о, мой дорогой тоже так думает?"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "…О-о, мой дорогой тоже так думает?" timeout 60.0
        assert "…О-о, мой дорогой тоже так думает?"
    testcase d_0469:
        description "chapters/5/script-ch5_4.rpy:904 Думаю! Думаю!"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Думаю! Думаю!" timeout 60.0
        assert "Думаю! Думаю!"
    testcase d_0470:
        description "chapters/5/script-ch5_4.rpy:921 Ну, я бы тоже бездельничал, но…."
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Ну, я бы тоже бездельничал, но…." timeout 60.0
        assert "Ну, я бы тоже бездельничал, но…."
    testcase d_0471:
        description "chapters/5/script-ch5_4.rpy:926 Хм, я-то вовсе не бездельничаю."
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Хм, я-то вовсе не бездельничаю." timeout 60.0
        assert "Хм, я-то вовсе не бездельничаю."
    testcase d_0472:
        description "chapters/5/script-ch5_4.rpy:938 А! Н-нет, всё в порядке! Не обращай внимания"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "А! Н-нет, всё в порядке! Не обращай внимания!" timeout 60.0
        assert "А! Н-нет, всё в порядке! Не обращай внимания!"
    testcase d_0473:
        description "chapters/5/script-ch5_4.rpy:955 Мой дорогой, не волнуйся. У меня есть причин"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Мой дорогой, не волнуйся. У меня есть причина не возвращаться. Просто я сейчас немного занята." timeout 60.0
        assert "Мой дорогой, не волнуйся. У меня есть причина не возвращаться. Просто я сейчас немного занята."
    testcase d_0474:
        description "chapters/5/script-ch5_4.rpy:963 Да-да! Продолжение — в следующий раз!"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Да-да! Продолжение — в следующий раз!" timeout 60.0
        assert "Да-да! Продолжение — в следующий раз!"
    testcase d_0475:
        description "chapters/5/script-ch5_4.rpy:968 П-подожди! Кирхе!"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "П-подожди! Кирхе!" timeout 60.0
        assert "П-подожди! Кирхе!"
    testcase d_0476:
        description "chapters/5/script-ch5_4.rpy:973 Пока~. Мой дорогой~."
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Пока~. Мой дорогой~." timeout 60.0
        assert "Пока~. Мой дорогой~."
    testcase d_0477:
        description "chapters/5/script-ch5_4.rpy:979 О-ой!"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "О-ой!" timeout 60.0
        assert "О-ой!"
    testcase d_0478:
        description "chapters/5/script-ch5_4.rpy:984 Ах-ах… Похоже, я как будто оказался в дыму."
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "Ах-ах… Похоже, я как будто оказался в дыму." timeout 60.0
        assert "Ах-ах… Похоже, я как будто оказался в дыму."
    testcase d_0479:
        description "chapters/5/script-ch5_4.rpy:1013 Йо, Монмон."
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Йо, Монмон." timeout 60.0
        assert "Йо, Монмон."
    testcase d_0480:
        description "chapters/5/script-ch5_4.rpy:1018 О, Сайто. Какая неожиданная встреча."
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "О, Сайто. Какая неожиданная встреча." timeout 60.0
        assert "О, Сайто. Какая неожиданная встреча."
    testcase d_0481:
        description "chapters/5/script-ch5_4.rpy:1025 Эй, ты меня игнорируешь?!"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Эй, ты меня игнорируешь?!" timeout 60.0
        assert "Эй, ты меня игнорируешь?!"
    testcase d_0482:
        description "chapters/5/script-ch5_4.rpy:1030 А, Гиш тоже здесь…."
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "А, Гиш тоже здесь…." timeout 60.0
        assert "А, Гиш тоже здесь…."
    testcase d_0483:
        description "chapters/5/script-ch5_4.rpy:1033 И чего это за отношение — такая явная грубос"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "И чего это за отношение — такая явная грубость?!" timeout 60.0
        assert "И чего это за отношение — такая явная грубость?!"
    testcase d_0484:
        description "chapters/5/script-ch5_4.rpy:1054 Это всё выдумки."
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Это всё выдумки." timeout 60.0
        assert "Это всё выдумки."
    testcase d_0485:
        description "chapters/5/script-ch5_4.rpy:1059 И правда так?"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "И правда так?" timeout 60.0
        assert "И правда так?"
    testcase d_0486:
        description "chapters/5/script-ch5_4.rpy:1064 Ты ведь не покушаешься на мою Монморанси?"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Ты ведь не покушаешься на мою Монморанси?" timeout 60.0
        assert "Ты ведь не покушаешься на мою Монморанси?"
    testcase d_0487:
        description "chapters/5/script-ch5_4.rpy:1071 Э-э!"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Э-э!" timeout 60.0
        assert "Э-э!"
    testcase d_0488:
        description "chapters/5/script-ch5_4.rpy:1077 Ч-чего ты так краснеешь? Монморанси?"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Ч-чего ты так краснеешь? Монморанси?" timeout 60.0
        assert "Ч-чего ты так краснеешь? Монморанси?"
    testcase d_0489:
        description "chapters/5/script-ch5_4.rpy:1082 П-что?.."
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "П-что?.." timeout 60.0
        assert "П-что?.."
    testcase d_0490:
        description "chapters/5/script-ch5_4.rpy:1089 Ну, это важнее!"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Ну, это важнее!" timeout 60.0
        assert "Ну, это важнее!"
    testcase d_0491:
        description "chapters/5/script-ch5_4.rpy:1107 …Не беспокойся!"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "…Не беспокойся!" timeout 60.0
        assert "…Не беспокойся!"
    testcase d_0492:
        description "chapters/5/script-ch5_4.rpy:1112 Отрицай же!"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Отрицай же!" timeout 60.0
        assert "Отрицай же!"
    testcase d_0493:
        description "chapters/5/script-ch5_4.rpy:1119 Всё-таки это обращение кажется мне вполне за"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Всё-таки это обращение кажется мне вполне заслуженным." timeout 60.0
        assert "Всё-таки это обращение кажется мне вполне заслуженным."
    testcase d_0494:
        description "chapters/5/script-ch5_4.rpy:1124 Монморанси!"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Монморанси!" timeout 60.0
        assert "Монморанси!"
    testcase d_0495:
        description "chapters/5/script-ch5_4.rpy:1131 Важнее-то этого!"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Важнее-то этого!" timeout 60.0
        assert "Важнее-то этого!"
    testcase d_0496:
        description "chapters/5/script-ch5_4.rpy:1153 Ты ведь не сказал сейчас ничего невероятного"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Ты ведь не сказал сейчас ничего невероятного?" timeout 60.0
        assert "Ты ведь не сказал сейчас ничего невероятного?"
    testcase d_0497:
        description "chapters/5/script-ch5_4.rpy:1158 А, нет. Я ничего не говорил."
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "А, нет. Я ничего не говорил." timeout 60.0
        assert "А, нет. Я ничего не говорил."
    testcase d_0498:
        description "chapters/5/script-ch5_4.rpy:1163 Понял. Ослышался, значит. Ха-ха-ха, отлично."
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Понял. Ослышался, значит. Ха-ха-ха, отлично." timeout 60.0
        assert "Понял. Ослышался, значит. Ха-ха-ха, отлично."
    testcase d_0499:
        description "chapters/5/script-ch5_4.rpy:1170 Важнее этого… Ты ведь не по делу пришёл?"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Важнее этого… Ты ведь не по делу пришёл?" timeout 60.0
        assert "Важнее этого… Ты ведь не по делу пришёл?"
    testcase d_0500:
        description "chapters/5/script-ch5_4.rpy:1177 Ага."
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_0501:
        description "chapters/5/script-ch5_4.rpy:1192 Слушай, ты не вернёшься репетировать на сцен"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Слушай, ты не вернёшься репетировать на сцене?" timeout 60.0
        assert "Слушай, ты не вернёшься репетировать на сцене?"
    testcase d_0502:
        description "chapters/5/script-ch5_4.rpy:1197 Вот и всё, речь об этом. Прости. Пока что не"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Вот и всё, речь об этом. Прости. Пока что нельзя." timeout 60.0
        assert "Вот и всё, речь об этом. Прости. Пока что нельзя."
    testcase d_0503:
        description "chapters/5/script-ch5_4.rpy:1202 Ну, мне кажется, дворянам во многом тяжело…."
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Ну, мне кажется, дворянам во многом тяжело…." timeout 60.0
        assert "Ну, мне кажется, дворянам во многом тяжело…."
    testcase d_0504:
        description "chapters/5/script-ch5_4.rpy:1209 А, нет! Это другое дело, всё в порядке."
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "А, нет! Это другое дело, всё в порядке." timeout 60.0
        assert "А, нет! Это другое дело, всё в порядке."
    testcase d_0505:
        description "chapters/5/script-ch5_4.rpy:1214 Т-тогда… Почему…!"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Т-тогда… Почему…!" timeout 60.0
        assert "Т-тогда… Почему…!"
    testcase d_0506:
        description "chapters/5/script-ch5_4.rpy:1219 Н-ну, это… К-кирхе…"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Н-ну, это… К-кирхе…" timeout 60.0
        assert "Н-ну, это… К-кирхе…"
    testcase d_0507:
        description "chapters/5/script-ch5_4.rpy:1224 Чего? Кирхе?"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Чего? Кирхе?" timeout 60.0
        assert "Чего? Кирхе?"
    testcase d_0508:
        description "chapters/5/script-ch5_4.rpy:1231 Дурак!"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Дурак!" timeout 60.0
        assert "Дурак!"
    testcase d_0509:
        description "chapters/5/script-ch5_4.rpy:1240 Гвах!"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Гвах!" timeout 60.0
        assert "Гвах!"
    testcase d_0510:
        description "chapters/5/script-ch5_4.rpy:1243 Ну вы оба! Язык-то свой не держите!"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Ну вы оба! Язык-то свой не держите!" timeout 60.0
        assert "Ну вы оба! Язык-то свой не держите!"
    testcase d_0511:
        description "chapters/5/script-ch5_4.rpy:1250 М-монморанси?!"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "М-монморанси?!" timeout 60.0
        assert "М-монморанси?!"
    testcase d_0512:
        description "chapters/5/script-ch5_4.rpy:1255 Как только у меня всё уладится, я вернусь в "
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Как только у меня всё уладится, я вернусь в театр, так что не волнуйтесь." timeout 60.0
        assert "Как только у меня всё уладится, я вернусь в театр, так что не волнуйтесь."
    testcase d_0513:
        description "chapters/5/script-ch5_4.rpy:1260 Д-да…"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Д-да…" timeout 60.0
        assert "Д-да…"
    testcase d_0514:
        description "chapters/5/script-ch5_4.rpy:1267 Ну что ж, нам пора, так что — д-до свидания~"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Ну что ж, нам пора, так что — д-до свидания~." timeout 60.0
        assert "Ну что ж, нам пора, так что — д-до свидания~."
    testcase d_0515:
        description "chapters/5/script-ch5_4.rpy:1274 Н-не тяни! Монморанси~~~."
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Н-не тяни! Монморанси~~~." timeout 60.0
        assert "Н-не тяни! Монморанси~~~."
    testcase d_0516:
        description "chapters/5/script-ch5_4.rpy:1281 Аа-а! Сбежали."
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "Аа-а! Сбежали." timeout 60.0
        assert "Аа-а! Сбежали."
    testcase d_0517:
        description "chapters/5/script-ch5_5.rpy:43 Ха… сегодня снова репетиция. Завтра тоже реп"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Эх, сегодня репетиция, завтра опять репетиция… И всё-таки что-то не даёт мне покоя." timeout 60.0
        assert "Эх, сегодня репетиция, завтра опять репетиция… И всё-таки что-то не даёт мне покоя."
    testcase d_0518:
        description "chapters/5/script-ch5_5.rpy:55 …А? Харуна, ты тут была?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…А? Харуна, ты тут была?" timeout 60.0
        assert "…А? Харуна, ты тут была?"
    testcase d_0519:
        description "chapters/5/script-ch5_5.rpy:58 А-а-ай!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "А-а-ай!" timeout 60.0
        assert "А-а-ай!"
    testcase d_0520:
        description "chapters/5/script-ch5_5.rpy:61 Д-да ты что?! Это же я! Я!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Д-да ты что?! Это же я! Я!" timeout 60.0
        assert "Д-да ты что?! Это же я! Я!"
    testcase d_0521:
        description "chapters/5/script-ch5_5.rpy:64 …Погоди! А грудь-то у тебя куда делась?!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Погоди! А грудь-то у тебя куда делась?!" timeout 60.0
        assert "…Погоди! А грудь-то у тебя куда делась?!"
    testcase d_0522:
        description "chapters/5/script-ch5_5.rpy:67 Н-нет! Не смотрите!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Н-нет! Не смотрите!" timeout 60.0
        assert "Н-нет! Не смотрите!"
    testcase d_0523:
        description "chapters/5/script-ch5_5.rpy:70 …Ч-Что это! У Харуны грудь оказалась накладн"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Ч-что это?! Харуна, так ты подкладывала себе что-то?!" timeout 60.0
        assert "…Ч-что это?! Харуна, так ты подкладывала себе что-то?!"
    testcase d_0524:
        description "chapters/5/script-ch5_5.rpy:73 П-прости!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "П-прости!" timeout 60.0
        assert "П-прости!"
    testcase d_0525:
        description "chapters/5/script-ch5_5.rpy:76 Одним «простите» не отделаешься!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Одним «простите» не отделаешься!" timeout 60.0
        assert "Одним «простите» не отделаешься!"
    testcase d_0526:
        description "chapters/5/script-ch5_5.rpy:79 Из-за этой набивки, представляешь, как мне м"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Д-да ты хоть представляешь, сколько из-за этих подкладок натерпелась моя маленькая грудь… то есть как я из-за них стеснялась своей груди?!" timeout 60.0
        assert "Д-да ты хоть представляешь, сколько из-за этих подкладок натерпелась моя маленькая грудь… то есть как я из-за них стеснялась своей груди?!"
    testcase d_0527:
        description "chapters/5/script-ch5_5.rpy:82 Умоляю! Только никому ни слова!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Умоляю! Только никому ни слова!" timeout 60.0
        assert "Умоляю! Только никому ни слова!"
    testcase d_0528:
        description "chapters/5/script-ch5_5.rpy:85 ……."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0529:
        description "chapters/5/script-ch5_5.rpy:88 ……."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0530:
        description "chapters/5/script-ch5_5.rpy:91 …Вот уж, что с тобой поделаешь. Ладно. Я ник"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Ну и что с тобой делать? Ладно уж, никому не скажу." timeout 60.0
        assert "…Ну и что с тобой делать? Ладно уж, никому не скажу."
    testcase d_0531:
        description "chapters/5/script-ch5_5.rpy:94 …С-спасибо…"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…С-спасибо…" timeout 60.0
        assert "…С-спасибо…"
    testcase d_0532:
        description "chapters/5/script-ch5_5.rpy:97 …Когда-то, ради бравады, вкладывала по одной"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Поначалу мне просто хотелось казаться попышнее… Подложила один вкладыш, потом ещё один… А когда спохватилась, отступать было уже поздно… Вот и…" timeout 60.0
        assert "…Поначалу мне просто хотелось казаться попышнее… Подложила один вкладыш, потом ещё один… А когда спохватилась, отступать было уже поздно… Вот и…"
    testcase d_0533:
        description "chapters/5/script-ch5_5.rpy:100 …А-а… Вот это и есть вкладыш?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…А-а… Вот это и есть вкладыш?" timeout 60.0
        assert "…А-а… Вот это и есть вкладыш?"
    testcase d_0534:
        description "chapters/5/script-ch5_5.rpy:103 …Да. Их так одеваешь…, скорее, это подделка…"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Д-да. Его вот так подкладываешь… Для объёма…" timeout 60.0
        assert "…Д-да. Его вот так подкладываешь… Для объёма…"
    testcase d_0535:
        description "chapters/5/script-ch5_5.rpy:106 …Это секретная штучка девушки из нашего мира"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…У нас в мире есть такая девичья хитрость." timeout 60.0
        assert "…У нас в мире есть такая девичья хитрость."
    testcase d_0536:
        description "chapters/5/script-ch5_5.rpy:109 …М-м. Странная форма."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…М-м. Странная форма." timeout 60.0
        assert "…М-м. Странная форма."
    testcase d_0537:
        description "chapters/5/script-ch5_5.rpy:112 ……."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0538:
        description "chapters/5/script-ch5_5.rpy:115 …Н-но это же гениально!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Н-но это же гениально!" timeout 60.0
        assert "…Н-но это же гениально!"
    testcase d_0539:
        description "chapters/5/script-ch5_5.rpy:118 Теперь впервые я почувствовала интерес и ува"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Впервые в жизни мне стало интересно, что там за мир у Сайто. Уважаю!" timeout 60.0
        assert "Впервые в жизни мне стало интересно, что там за мир у Сайто. Уважаю!"
    testcase d_0540:
        description "chapters/5/script-ch5_5.rpy:121 Я думала, уже не обязательно, но Хирага-кун,"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Я уже думала, что могу обойтись без них, но Хирага-кун, похоже, любит девушек с большой грудью…" timeout 60.0
        assert "Я уже думала, что могу обойтись без них, но Хирага-кун, похоже, любит девушек с большой грудью…"
    testcase d_0541:
        description "chapters/5/script-ch5_5.rpy:124 Верно. Он притворяется, будто ему всё равно,"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Верно. Он притворяется, будто ему всё равно, но видно же." timeout 60.0
        assert "Верно. Он притворяется, будто ему всё равно, но видно же."
    testcase d_0542:
        description "chapters/5/script-ch5_5.rpy:127 Луиза-сан, простите."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Луиза-сан, простите." timeout 60.0
        assert "Луиза-сан, простите."
    testcase d_0543:
        description "chapters/5/script-ch5_5.rpy:130 Нет, всё хорошо, Харуна. Во всём виноват это"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Да ладно, Харуна. Во всём виноват этот глупый пёс. Ничего-то он не понимает в девичьих чувствах." timeout 60.0
        assert "Да ладно, Харуна. Во всём виноват этот глупый пёс. Ничего-то он не понимает в девичьих чувствах."
    testcase d_0544:
        description "chapters/5/script-ch5_5.rpy:133 Именно так."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Именно так." timeout 60.0
        assert "Именно так."
    testcase d_0545:
        description "chapters/5/script-ch5_5.rpy:136 …Пф, хи-хи-хи."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Пф, хи-хи-хи." timeout 60.0
        assert "…Пф, хи-хи-хи."
    testcase d_0546:
        description "chapters/5/script-ch5_5.rpy:139 Аха, ха-ха-ха…"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Аха, ха-ха-ха…" timeout 60.0
        assert "Аха, ха-ха-ха…"
    testcase d_0547:
        description "chapters/5/script-ch5_5.rpy:154 Похоже, они веселятся, а? …О чём они там гов"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Похоже, они веселятся, а? …О чём они там говорили?" timeout 60.0
        assert "Похоже, они веселятся, а? …О чём они там говорили?"
    testcase d_0548:
        description "chapters/5/script-ch5_5.rpy:159 Партнёр. Ну, как говорится: не стоит спрашив"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Знаешь, напарник, иногда лучше не спрашивать." timeout 60.0
        assert "Знаешь, напарник, иногда лучше не спрашивать."
    testcase d_0549:
        description "chapters/5/script-ch5_5.rpy:164 Что это значит?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Что это значит?" timeout 60.0
        assert "Что это значит?"
    testcase d_0550:
        description "chapters/5/script-ch5_5.rpy:197 Внимание всем!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Внимание всем!" timeout 60.0
        assert "Внимание всем!"
    testcase d_0551:
        description "chapters/5/script-ch5_5.rpy:200 Сценарий готов, и с основами у всех уже непл"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Пьеса готова, основы вы уже неплохо освоили. Пора переходить к репетициям на сцене." timeout 60.0
        assert "Пьеса готова, основы вы уже неплохо освоили. Пора переходить к репетициям на сцене."
    testcase d_0552:
        description "chapters/5/script-ch5_5.rpy:206 А, наконец-то…?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "А, наконец-то…?" timeout 60.0
        assert "А, наконец-то…?"
    testcase d_0553:
        description "chapters/5/script-ch5_5.rpy:213 Ура, у нас получилось!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ура, у нас получилось!" timeout 60.0
        assert "Ура, у нас получилось!"
    testcase d_0554:
        description "chapters/5/script-ch5_5.rpy:216 …Ну, раз кого-то нет, объявлю главные роли —"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Ну что ж, кого нет, того нет. Объявлю, кого я пока что вижу в главных ролях." timeout 60.0
        assert "…Ну что ж, кого нет, того нет. Объявлю, кого я пока что вижу в главных ролях."
    testcase d_0555:
        description "chapters/5/script-ch5_5.rpy:219 Ах да, сначала расскажу, что происходит во второй половине пьесы…"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ах да, сначала расскажу, что происходит во второй половине пьесы…" timeout 60.0
        assert "Ах да, сначала расскажу, что происходит во второй половине пьесы…"
    testcase d_0556:
        description "chapters/5/script-ch5_5.rpy:225 Когда любовь двоих дошла до предложения руки"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Как раз когда принц делает девушке предложение, на её родине, во вражеском королевстве, вспыхивает мор. Он уносит всю королевскую семью." timeout 60.0
        assert "Как раз когда принц делает девушке предложение, на её родине, во вражеском королевстве, вспыхивает мор. Он уносит всю королевскую семью."
    testcase d_0557:
        description "chapters/5/script-ch5_5.rpy:228 В панике вражеское королевство ищет наследни"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "В отчаянных поисках наследника там наконец находят Ноэль и требуют немедленно вернуть её на родину." timeout 60.0
        assert "В отчаянных поисках наследника там наконец находят Ноэль и требуют немедленно вернуть её на родину."
    testcase d_0558:
        description "chapters/5/script-ch5_5.rpy:231 Оно также настаивало: брак с принцем из коро"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "А уж о браке с принцем вражеской державы, заявляют они, и речи быть не может." timeout 60.0
        assert "А уж о браке с принцем вражеской державы, заявляют они, и речи быть не может."
    testcase d_0559:
        description "chapters/5/script-ch5_5.rpy:234 И что же дальше?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "И что же дальше?" timeout 60.0
        assert "И что же дальше?"
    testcase d_0560:
        description "chapters/5/script-ch5_5.rpy:237 Королевство и принц Кейн продолжают отвергат"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Королевство и принц Кейн раз за разом отвечают отказом. Наконец разъярённый враг посылает за Ноэль целую армию." timeout 60.0
        assert "Королевство и принц Кейн раз за разом отвечают отказом. Наконец разъярённый враг посылает за Ноэль целую армию."
    testcase d_0561:
        description "chapters/5/script-ch5_5.rpy:240 Подавляющая сила врага. Королевский замок на"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Силы врага слишком велики. Наконец королевский замок падает…" timeout 60.0
        assert "Силы врага слишком велики. Наконец королевский замок падает…"
    testcase d_0562:
        description "chapters/5/script-ch5_5.rpy:243 Сдерживая напор вражеских солдат, рыцари кри"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Сдерживая натиск врага, рыцари один за другим гибнут с криком «Да здравствует королевство!»" timeout 60.0
        assert "Сдерживая натиск врага, рыцари один за другим гибнут с криком «Да здравствует королевство!»"
    testcase d_0563:
        description "chapters/5/script-ch5_5.rpy:246 Раненый в бою принц Кейн уводит Ноэль и подн"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Раненый в бою принц Кейн поднимается с Ноэль на башню. Там он в последний раз признаётся ей в любви… и велит бежать из замка." timeout 60.0
        assert "Раненый в бою принц Кейн поднимается с Ноэль на башню. Там он в последний раз признаётся ей в любви… и велит бежать из замка."
    testcase d_0564:
        description "chapters/5/script-ch5_5.rpy:249 Но девушка качает головой. Даже отказавшись "
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Но девушка качает головой. Она отвечает принцу взаимностью, пусть даже ценой трона и собственной жизни." timeout 60.0
        assert "Но девушка качает головой. Она отвечает принцу взаимностью, пусть даже ценой трона и собственной жизни."
    testcase d_0565:
        description "chapters/5/script-ch5_5.rpy:252 Затем, окружённые вражескими солдатами, двое"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Окружённые врагами, влюблённые бросаются с башни и разбиваются насмерть." timeout 60.0
        assert "Окружённые врагами, влюблённые бросаются с башни и разбиваются насмерть."
    testcase d_0566:
        description "chapters/5/script-ch5_5.rpy:255 На месте, где двое упали, стали цвести прекр"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "С тех пор там, где они упали, цветут прекрасные белые цветы… Вот такая история." timeout 60.0
        assert "С тех пор там, где они упали, цветут прекрасные белые цветы… Вот такая история."
    testcase d_0567:
        description "chapters/5/script-ch5_5.rpy:261 В-всё? И что, плохая концовка?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "В-всё? И что, плохая концовка?" timeout 60.0
        assert "В-всё? И что, плохая концовка?"
    testcase d_0568:
        description "chapters/5/script-ch5_5.rpy:266 Какие-нибудь претензии?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Какие-нибудь претензии?" timeout 60.0
        assert "Какие-нибудь претензии?"
    testcase d_0569:
        description "chapters/5/script-ch5_5.rpy:287 Ужасная история."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ужасная история." timeout 60.0
        assert "Ужасная история."
    testcase d_0570:
        description "chapters/5/script-ch5_5.rpy:294 Что ты? Это хорошая история!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Что ты? Это хорошая история!" timeout 60.0
        assert "Что ты? Это хорошая история!"
    testcase d_0571:
        description "chapters/5/script-ch5_5.rpy:303 Верно, Сайто-сан!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Верно, Сайто-сан!" timeout 60.0
        assert "Верно, Сайто-сан!"
    testcase d_0572:
        description "chapters/5/script-ch5_5.rpy:311 Но это же трагедия! Истории нужны только хэп"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Но это же трагедия! По мне, у любой истории должен быть счастливый конец!" timeout 60.0
        assert "Но это же трагедия! По мне, у любой истории должен быть счастливый конец!"
    testcase d_0573:
        description "chapters/5/script-ch5_5.rpy:316 Хэппи-энд без причины — разве это не комедия"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Да если ни с того ни с сего всё кончится хорошо, получится просто комедия!" timeout 60.0
        assert "Да если ни с того ни с сего всё кончится хорошо, получится просто комедия!"
    testcase d_0574:
        description "chapters/5/script-ch5_5.rpy:323 Я понимаю, что Сайто любит комедийные хэппи-"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ну, Сайто, я понимаю, что тебе по душе счастливые концовки, как в комедиях." timeout 60.0
        assert "Ну, Сайто, я понимаю, что тебе по душе счастливые концовки, как в комедиях."
    testcase d_0575:
        description "chapters/5/script-ch5_5.rpy:326 Но это, пожалуй, я бы оставила для другого п"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Но давай оставим это для другой постановки. На этот раз мы играем трагедию." timeout 60.0
        assert "Но давай оставим это для другой постановки. На этот раз мы играем трагедию."
    testcase d_0576:
        description "chapters/5/script-ch5_5.rpy:344 Нет, по-моему, история хорошая."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Нет, по-моему, история хорошая." timeout 60.0
        assert "Нет, по-моему, история хорошая."
    testcase d_0577:
        description "chapters/5/script-ch5_5.rpy:351 Ой? Сайто, ты отличаешь хорошую историю от п"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Надо же! Сайто, а ты умеешь отличить хорошую историю от плохой?" timeout 60.0
        assert "Надо же! Сайто, а ты умеешь отличить хорошую историю от плохой?"
    testcase d_0578:
        description "chapters/5/script-ch5_5.rpy:356 Я довольно много читаю. Н-ну, так что, мне к"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Я вообще-то много читаю. Т-так что кое-какой вкус у меня есть!" timeout 60.0
        assert "Я вообще-то много читаю. Т-так что кое-какой вкус у меня есть!"
    testcase d_0579:
        description "chapters/5/script-ch5_5.rpy:366 Неужели."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Неужели." timeout 60.0
        assert "Неужели."
    testcase d_0580:
        description "chapters/5/script-ch5_5.rpy:384 Нет, не очень понимаю."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Нет, не очень понимаю." timeout 60.0
        assert "Нет, не очень понимаю."
    testcase d_0581:
        description "chapters/5/script-ch5_5.rpy:389 Ну, Сайто, так дело не пойдёт."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ну, Сайто, так дело не пойдёт." timeout 60.0
        assert "Ну, Сайто, так дело не пойдёт."
    testcase d_0582:
        description "chapters/5/script-ch5_5.rpy:392 Ну, в следующий раз придётся заставить тебя "
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Пожалуй, придётся завалить тебя книгами, чтобы ты начитался на всю жизнь." timeout 60.0
        assert "Пожалуй, придётся завалить тебя книгами, чтобы ты начитался на всю жизнь."
    testcase d_0583:
        description "chapters/5/script-ch5_5.rpy:397 Н-нет… Ну, это…"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Н-нет… Ну, это…" timeout 60.0
        assert "Н-нет… Ну, это…"
    testcase d_0584:
        description "chapters/5/script-ch5_5.rpy:415 Итак, о ролях…"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Итак, о ролях…" timeout 60.0
        assert "Итак, о ролях…"
    testcase d_0585:
        description "chapters/5/script-ch5_5.rpy:417 ……."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0586:
        description "chapters/5/script-ch5_5.rpy:420 Итак, нашего принца Кейна сыграет… Сайто!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Итак, нашего принца Кейна сыграет… Сайто!" timeout 60.0
        assert "Итак, нашего принца Кейна сыграет… Сайто!"
    testcase d_0587:
        description "chapters/5/script-ch5_5.rpy:426 …Что-о?! Я?!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Что-о?! Я?!" timeout 60.0
        assert "…Что-о?! Я?!"
    testcase d_0588:
        description "chapters/5/script-ch5_5.rpy:429 А главную героиню, Ноэль, сыграет… Луиза!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "А главную героиню, Ноэль, сыграет… Луиза!" timeout 60.0
        assert "А главную героиню, Ноэль, сыграет… Луиза!"
    testcase d_0589:
        description "chapters/5/script-ch5_5.rpy:436 …Хи-хи, а как же!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Хи-хи, а как же!" timeout 60.0
        assert "…Хи-хи, а как же!"
    testcase d_0590:
        description "chapters/5/script-ch5_5.rpy:441 Но пока это предварительное решение!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Но пока это предварительное решение!" timeout 60.0
        assert "Но пока это предварительное решение!"
    testcase d_0591:
        description "chapters/5/script-ch5_5.rpy:446 …А? П-погоди! Что значит «предварительно»?!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…А? П-погоди! Что значит «предварительно»?!" timeout 60.0
        assert "…А? П-погоди! Что значит «предварительно»?!"
    testcase d_0592:
        description "chapters/5/script-ch5_5.rpy:451 Все пока грубоваты, но задатки хорошие. Возм"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Мастерства вам всем пока недостаёт, но задатки хорошие. Если другие кандидаты проявят себя лучше, роль может достаться кому-то из них." timeout 60.0
        assert "Мастерства вам всем пока недостаёт, но задатки хорошие. Если другие кандидаты проявят себя лучше, роль может достаться кому-то из них."
    testcase d_0593:
        description "chapters/5/script-ch5_5.rpy:454 Мне нужно ещё немного времени перед окончате"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Мне нужно ещё немного времени, чтобы принять окончательное решение." timeout 60.0
        assert "Мне нужно ещё немного времени, чтобы принять окончательное решение."
    testcase d_0594:
        description "chapters/5/script-ch5_5.rpy:463 Ой? Значит, я всё ещё могу претендовать на г"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ой, так у меня ещё есть шанс получить главную роль?" timeout 60.0
        assert "Ой, так у меня ещё есть шанс получить главную роль?"
    testcase d_0595:
        description "chapters/5/script-ch5_5.rpy:471 Кирхе!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Кирхе!" timeout 60.0
        assert "Кирхе!"
    testcase d_0596:
        description "chapters/5/script-ch5_5.rpy:478 Не бывает, чтобы Луизу выбрали на главную в "
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Чтобы Луиза получила главную роль, когда есть я? Да ни за что!" timeout 60.0
        assert "Чтобы Луиза получила главную роль, когда есть я? Да ни за что!"
    testcase d_0597:
        description "chapters/5/script-ch5_5.rpy:485 Т-тебе дали главную роль?! Н-не потерплю!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Т-тебе дали главную роль?! Н-не потерплю!" timeout 60.0
        assert "Т-тебе дали главную роль?! Н-не потерплю!"
    testcase d_0598:
        description "chapters/5/script-ch5_5.rpy:492 Вы все здесь!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Вы все здесь!" timeout 60.0
        assert "Вы все здесь!"
    testcase d_0599:
        description "chapters/5/script-ch5_5.rpy:499 …Ладно. Всё решит мастерство. У вас тоже ест"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Ладно. Всё решит мастерство. У вас тоже есть шанс." timeout 60.0
        assert "…Ладно. Всё решит мастерство. У вас тоже есть шанс."
    testcase d_0600:
        description "chapters/5/script-ch5_5.rpy:506 Какое великодушное решение."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Какое великодушное решение." timeout 60.0
        assert "Какое великодушное решение."
    testcase d_0601:
        description "chapters/5/script-ch5_5.rpy:531 Рад за вас, Кирхе, Монмон!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Рад за вас, Кирхе, Монмон!" timeout 60.0
        assert "Рад за вас, Кирхе, Монмон!"
    testcase d_0602:
        description "chapters/5/script-ch5_5.rpy:536 О, спасибо, Дорогой."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "О, спасибо, Дорогой." timeout 60.0
        assert "О, спасибо, Дорогой."
    testcase d_0603:
        description "chapters/5/script-ch5_5.rpy:544 Правда, нам придётся попотеть, чтобы наверстать упущенное."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Правда, нам придётся попотеть, чтобы наверстать упущенное." timeout 60.0
        assert "Правда, нам придётся попотеть, чтобы наверстать упущенное."
    testcase d_0604:
        description "chapters/5/script-ch5_5.rpy:551 …Постой, Сайто. Это значит, что тебе не нрав"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Постой-ка, Сайто. Тебя что, не устраивает, что главную роль играю я?" timeout 60.0
        assert "…Постой-ка, Сайто. Тебя что, не устраивает, что главную роль играю я?"
    testcase d_0605:
        description "chapters/5/script-ch5_5.rpy:560 Н-нет, я совсем не это имел в виду…"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Н-нет, я совсем не это имел в виду…" timeout 60.0
        assert "Н-нет, я совсем не это имел в виду…"
    testcase d_0606:
        description "chapters/5/script-ch5_5.rpy:586 Не недооценивай нас — вечно заставляли делат"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Не думайте, что нас так легко обойти! Мы всё это время до седьмого пота отрабатывали основы!" timeout 60.0
        assert "Не думайте, что нас так легко обойти! Мы всё это время до седьмого пота отрабатывали основы!"
    testcase d_0607:
        description "chapters/5/script-ch5_5.rpy:592 А ты в себе уверен, Дорогой!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "А ты в себе уверен, Дорогой!" timeout 60.0
        assert "А ты в себе уверен, Дорогой!"
    testcase d_0608:
        description "chapters/5/script-ch5_5.rpy:618 Э-э… А мою роль тоже могут отдать кому-нибудь другому?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Э-э… А мою роль тоже могут отдать кому-нибудь другому?" timeout 60.0
        assert "Э-э… А мою роль тоже могут отдать кому-нибудь другому?"
    testcase d_0609:
        description "chapters/5/script-ch5_5.rpy:623 Конечно, возможно. Как я уже говорила — это "
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Разумеется. Я же говорю, пока ничего не решено." timeout 60.0
        assert "Разумеется. Я же говорю, пока ничего не решено."
    testcase d_0610:
        description "chapters/5/script-ch5_5.rpy:626 К тому же иногда такие роли играют женщины. "
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "К тому же иногда такие роли играют женщины. Так что не расслабляйся." timeout 60.0
        assert "К тому же иногда такие роли играют женщины. Так что не расслабляйся."
    testcase d_0611:
        description "chapters/5/script-ch5_5.rpy:642 …Окончательный состав, с остальными ролями, "
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Окончательный состав труппы и распределение всех остальных ролей я объявлю позже." timeout 60.0
        assert "…Окончательный состав труппы и распределение всех остальных ролей я объявлю позже."
    testcase d_0612:
        description "chapters/5/script-ch5_5.rpy:647 Так что усердно репетируйте. Расходимся!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Так что усердно репетируйте. Расходимся!" timeout 60.0
        assert "Так что усердно репетируйте. Расходимся!"
    testcase d_0613:
        description "chapters/5/script-ch5_5.rpy:673 Ну что ж, хорошая работа!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ну что ж, хорошая работа!" timeout 60.0
        assert "Ну что ж, хорошая работа!"
    testcase d_0614:
        description "chapters/5/script-ch5_5.rpy:679 …Что с тобой, Кирхе. Ты столько ворчала, а т"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Что это с тобой, Кирхе? То только и делала, что ворчала, а теперь за дело взялась с таким рвением!" timeout 60.0
        assert "…Что это с тобой, Кирхе? То только и делала, что ворчала, а теперь за дело взялась с таким рвением!"
    testcase d_0615:
        description "chapters/5/script-ch5_5.rpy:684 …Да мне такое всегда было по душе."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Да мне такое всегда было по душе." timeout 60.0
        assert "…Да мне такое всегда было по душе."
    testcase d_0616:
        description "chapters/5/script-ch5_5.rpy:689 Легко тебе говорить. Ты ведь сама сбежала на"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Хмф. И это говорит та, что сама сбежала на полпути…" timeout 60.0
        assert "Хмф. И это говорит та, что сама сбежала на полпути…"
    testcase d_0617:
        description "chapters/5/script-ch5_5.rpy:694 Это…!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Это…!" timeout 60.0
        assert "Это…!"
    testcase d_0618:
        description "chapters/5/script-ch5_5.rpy:699 *слегка тянет за рукав*"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "*слегка тянет за рукав*" timeout 60.0
        assert "*слегка тянет за рукав*"
    testcase d_0619:
        description "chapters/5/script-ch5_5.rpy:706 Это верно."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Это верно." timeout 60.0
        assert "Это верно."
    testcase d_0620:
        description "chapters/5/script-ch5_5.rpy:709 …Кстати, Дорогой…"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Кстати, Дорогой…" timeout 60.0
        assert "…Кстати, Дорогой…"
    testcase d_0621:
        description "chapters/5/script-ch5_5.rpy:716 Что такое, Кирхе?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Что такое, Кирхе?" timeout 60.0
        assert "Что такое, Кирхе?"
    testcase d_0622:
        description "chapters/5/script-ch5_5.rpy:719 Ты не забыл что-нибудь? Кое-что очень важное"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ты не забыл что-нибудь? Кое-что очень важное." timeout 60.0
        assert "Ты не забыл что-нибудь? Кое-что очень важное."
    testcase d_0623:
        description "chapters/5/script-ch5_5.rpy:724 А? Что я забыл?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "А? Что я забыл?" timeout 60.0
        assert "А? Что я забыл?"
    testcase d_0624:
        description "chapters/5/script-ch5_5.rpy:745 Ты имеешь в виду поиск «бомбиста», о котором"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ты про то, что королева просила нас найти бомбиста?" timeout 60.0
        assert "Ты про то, что королева просила нас найти бомбиста?"
    testcase d_0625:
        description "chapters/5/script-ch5_5.rpy:750 Совершенно верно."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Совершенно верно." timeout 60.0
        assert "Совершенно верно."
    testcase d_0626:
        description "chapters/5/script-ch5_5.rpy:770 Это, случайно, не значит, что сегодня день р"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "У тебя что, сегодня день рождения, Кирхе?" timeout 60.0
        assert "У тебя что, сегодня день рождения, Кирхе?"
    testcase d_0627:
        description "chapters/5/script-ch5_5.rpy:775 Увы, сегодня не мой день рождения."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Увы, сегодня не мой день рождения." timeout 60.0
        assert "Увы, сегодня не мой день рождения."
    testcase d_0628:
        description "chapters/5/script-ch5_5.rpy:799 Может, сегодня моя работа ног в танце была н"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Я что, сегодня в танце не так ногами двигал?" timeout 60.0
        assert "Я что, сегодня в танце не так ногами двигал?"
    testcase d_0629:
        description "chapters/5/script-ch5_5.rpy:804 М-м. Не то."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "М-м. Не то." timeout 60.0
        assert "М-м. Не то."
    testcase d_0630:
        description "chapters/5/script-ch5_5.rpy:825 Чёрт. Я так занят репетициями в последнее вр"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Чёрт! Я в последнее время так занят репетициями, что даже ни разу не вышел на поиски!" timeout 60.0
        assert "Чёрт! Я в последнее время так занят репетициями, что даже ни разу не вышел на поиски!"
    testcase d_0631:
        description "chapters/5/script-ch5_5.rpy:830 Н-надо же сказать Луизе…"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Н-надо же сказать Луизе…" timeout 60.0
        assert "Н-надо же сказать Луизе…"
    testcase d_0632:
        description "chapters/5/script-ch5_5.rpy:837 …Всё в порядке."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Всё в порядке." timeout 60.0
        assert "…Всё в порядке."
    testcase d_0633:
        description "chapters/5/script-ch5_5.rpy:842 …А?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…А?" timeout 60.0
        assert "…А?"
    testcase d_0634:
        description "chapters/5/script-ch5_5.rpy:851 …Ах, не надо было так сразу выдавать. Я хоте"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Ну зачем ты так быстро всё выболтала? Я хотела ещё немного полюбоваться, как мой Дорогой паникует…" timeout 60.0
        assert "…Ну зачем ты так быстро всё выболтала? Я хотела ещё немного полюбоваться, как мой Дорогой паникует…"
    testcase d_0635:
        description "chapters/5/script-ch5_5.rpy:856 Кирхе, ну почему ты сразу не сказала?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Кирхе, ну почему ты сразу не сказала?" timeout 60.0
        assert "Кирхе, ну почему ты сразу не сказала?"
    testcase d_0636:
        description "chapters/5/script-ch5_5.rpy:861 Ну, ты же знаешь Луизу: взялась — и только в"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ну, ты же знаешь Луизу. Стоит ей чем-то увлечься, и она обо всём на свете забывает." timeout 60.0
        assert "Ну, ты же знаешь Луизу. Стоит ей чем-то увлечься, и она обо всём на свете забывает."
    testcase d_0637:
        description "chapters/5/script-ch5_5.rpy:864 К тому же, кажется, ей трудно просить других"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "К тому же ей, похоже, трудно просить других о помощи. Вот мы и промолчали." timeout 60.0
        assert "К тому же ей, похоже, трудно просить других о помощи. Вот мы и промолчали."
    testcase d_0638:
        description "chapters/5/script-ch5_5.rpy:869 Просто смущаешься."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Просто смущаешься." timeout 60.0
        assert "Просто смущаешься."
    testcase d_0639:
        description "chapters/5/script-ch5_5.rpy:876 Н-ничего подобного!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Н-ничего подобного!" timeout 60.0
        assert "Н-ничего подобного!"
    testcase d_0640:
        description "chapters/5/script-ch5_5.rpy:882 Спасибо, Кирхе. И за Луизу тоже спасибо."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Спасибо, Кирхе. И за Луизу тоже спасибо." timeout 60.0
        assert "Спасибо, Кирхе. И за Луизу тоже спасибо."
    testcase d_0641:
        description "chapters/5/script-ch5_5.rpy:887 Ну что ты, Дорогой…"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ну что ты, Дорогой…" timeout 60.0
        assert "Ну что ты, Дорогой…"
    testcase d_0642:
        description "chapters/5/script-ch5_6.rpy:248 Простите."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "Простите." timeout 60.0
        assert "Простите."
    testcase d_0643:
        description "chapters/5/script-ch5_6.rpy:305 Да…"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "Да…" timeout 60.0
        assert "Да…"
    testcase d_0644:
        description "chapters/5/script-ch5_6.rpy:580 А, Сайто-сан!"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "А, Сайто-сан!" timeout 60.0
        assert "А, Сайто-сан!"
    testcase d_0645:
        description "chapters/5/script-ch5_6.rpy:750 Именно так."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "Именно так." timeout 60.0
        assert "Именно так."
    testcase d_0646:
        description "chapters/5/script-ch5_6.rpy:783 Да."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0647:
        description "chapters/5/script-ch5_6.rpy:792 ……."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0648:
        description "chapters/5/script-ch5_6.rpy:794 ……."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0649:
        description "chapters/5/script-ch5_6.rpy:827 ……."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0650:
        description "chapters/5/script-ch5_6.rpy:855 Не знаю."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "Не знаю." timeout 60.0
        assert "Не знаю."
    testcase d_0651:
        description "chapters/5/script-ch5_6.rpy:868 ……."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0652:
        description "chapters/5/script-ch5_6.rpy:875 ……."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0653:
        description "chapters/5/script-ch5_6.rpy:931 ……."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0654:
        description "chapters/5/script-ch5_6.rpy:1009 Да."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0655:
        description "chapters/5/script-ch5_6.rpy:1024 ……."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0656:
        description "chapters/5/script-ch5_6.rpy:1056 В-вот как?"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "В-вот как?" timeout 60.0
        assert "В-вот как?"
    testcase d_0657:
        description "chapters/5/script-ch5_6.rpy:1063 Простите."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "Простите." timeout 60.0
        assert "Простите."
    testcase d_0658:
        description "chapters/5/script-ch5_6.rpy:1073 Да."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0659:
        description "chapters/5/script-ch5_6.rpy:1130 И-извините."
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "И-извините." timeout 60.0
        assert "И-извините."
    testcase d_0660:
        description "chapters/5/script-ch5_7.rpy:37 ……."
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0661:
        description "chapters/5/script-ch5_7.rpy:41 ……."
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0662:
        description "chapters/5/script-ch5_7.rpy:45 ……."
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0663:
        description "chapters/5/script-ch5_7.rpy:48 ……."
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0664:
        description "chapters/5/script-ch5_7.rpy:51 ……."
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0665:
        description "chapters/5/script-ch5_7.rpy:55 ……."
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0666:
        description "chapters/5/script-ch5_7.rpy:59 ……."
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0667:
        description "chapters/5/script-ch5_7.rpy:170 ……."
        $ qa_reset_state()
        run Jump("ch5_7_r1_louise")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0668:
        description "chapters/5/script-ch5_7.rpy:214 Ха?"
        $ qa_reset_state()
        run Jump("ch5_7_r1_louise")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0669:
        description "chapters/5/script-ch5_7.rpy:345 ……."
        $ qa_reset_state()
        run Jump("ch5_7_r4_siesta")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0670:
        description "chapters/5/script-ch5_8.rpy:87 ……."
        $ qa_reset_state()
        run Jump("ch5_8_kirche_play")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0671:
        description "chapters/5/script-ch5_8.rpy:147 ……."
        $ qa_reset_state()
        run Jump("ch5_8_r3_tabitha")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0672:
        description "chapters/5/script-ch5_8.rpy:156 Правда?!"
        $ qa_reset_state()
        run Jump("ch5_8_r3_tabitha")
        advance until "Правда?!" timeout 60.0
        assert "Правда?!"
    testcase d_0673:
        description "chapters/5/script-ch5_8.rpy:198 ……."
        $ qa_reset_state()
        run Jump("ch5_8_tabitha_play")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0674:
        description "chapters/5/script-ch5_8.rpy:232 ……."
        $ qa_reset_state()
        run Jump("ch5_8_tabitha_play")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0675:
        description "chapters/5/script-ch5_8.rpy:247 Да."
        $ qa_reset_state()
        run Jump("ch5_8_tabitha_play")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0676:
        description "chapters/5/script-ch5_8.rpy:262 ……."
        $ qa_reset_state()
        run Jump("ch5_8_tabitha_play")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0677:
        description "chapters/5/script-ch5_9.rpy:80 …"
        $ qa_reset_state()
        run Jump("ch5_9_r6_haruna")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0678:
        description "chapters/5/script-ch5_9.rpy:111 Ха?"
        $ qa_reset_state()
        run Jump("ch5_9_r6_haruna_1155")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0679:
        description "chapters/5/script-ch5_9.rpy:220 …"
        $ qa_reset_state()
        run Jump("ch5_9_r5_henrietta")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0680:
        description "chapters/5/script-ch5_9.rpy:229 …"
        $ qa_reset_state()
        run Jump("ch5_9_r5_henrietta")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0681:
        description "chapters/5/script-ch5_9.rpy:235 …"
        $ qa_reset_state()
        run Jump("ch5_9_r5_henrietta")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0682:
        description "chapters/5/script-ch5_9.rpy:241 Ха?"
        $ qa_reset_state()
        run Jump("ch5_9_r5_henrietta")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0683:
        description "chapters/5/script-ch5_9.rpy:259 Ха?"
        $ qa_reset_state()
        run Jump("ch5_9_r5_henrietta_1160")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
