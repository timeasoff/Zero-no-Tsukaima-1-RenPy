# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 5.
testsuite qa_i18n_dialog_russian_ch5:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/5/script-ch5_1.rpy:74 Мм, мм～! Хорошая погода!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Мм, мм～! Хорошая погода!" timeout 60.0
        assert "Мм, мм～! Хорошая погода!"
    testcase d_0001:
        description "chapters/5/script-ch5_1.rpy:77 Пусть сегодня тоже всё сложится удачно… Вот "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Пусть сегодня тоже всё сложится удачно… Вот так я и думала, но… …У-у, в итоге мы втроём спим вместе…" timeout 60.0
        assert "Пусть сегодня тоже всё сложится удачно… Вот так я и думала, но… …У-у, в итоге мы втроём спим вместе…"
    testcase d_0002:
        description "chapters/5/script-ch5_1.rpy:87 Луиза и Сиеста с самого утра тоже прилипают "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Луиза и Сиеста с самого утра тоже прилипают к Хирага-куну!" timeout 60.0
        assert "Луиза и Сиеста с самого утра тоже прилипают к Хирага-куну!"
    testcase d_0003:
        description "chapters/5/script-ch5_1.rpy:90 ……."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0004:
        description "chapters/5/script-ch5_1.rpy:93 Как завидую… Может, мне тоже попробовать?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Как завидую… Может, мне тоже попробовать?" timeout 60.0
        assert "Как завидую… Может, мне тоже попробовать?"
    testcase d_0005:
        description "chapters/5/script-ch5_1.rpy:96 Для начала сдвину Сиесту в сторону."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Для начала сдвину Сиесту в сторону." timeout 60.0
        assert "Для начала сдвину Сиесту в сторону."
    testcase d_0006:
        description "chapters/5/script-ch5_1.rpy:102 О-о, Сиеста-сан. Вы не спали?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "О-о, Сиеста-сан. Вы не спали?" timeout 60.0
        assert "О-о, Сиеста-сан. Вы не спали?"
    testcase d_0007:
        description "chapters/5/script-ch5_1.rpy:108 Угх. Тогда Луизу…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Угх. Тогда Луизу…" timeout 60.0
        assert "Угх. Тогда Луизу…"
    testcase d_0008:
        description "chapters/5/script-ch5_1.rpy:114 Э-э, Луиза тоже не спала?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Э-э, Луиза тоже не спала?" timeout 60.0
        assert "Э-э, Луиза тоже не спала?"
    testcase d_0009:
        description "chapters/5/script-ch5_1.rpy:132 Я-Я не сдамся! Завтра я точно усну рядом с Х"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Я-Я не сдамся! Завтра я точно усну рядом с Хирага-куном! …если хватит смелости." timeout 60.0
        assert "Я-Я не сдамся! Завтра я точно усну рядом с Хирага-куном! …если хватит смелости."
    testcase d_0010:
        description "chapters/5/script-ch5_1.rpy:150 Расследование начинается сегодня! Я поймаю э"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Расследование начинается сегодня! Я поймаю этого ненавистного бомбиста и покажу вам!" timeout 60.0
        assert "Расследование начинается сегодня! Я поймаю этого ненавистного бомбиста и покажу вам!"
    testcase d_0011:
        description "chapters/5/script-ch5_1.rpy:155 И отплачу за все унижения, которые мне пришл"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "И отплачу за все унижения, которые мне пришлось вынести, — вдвое больше! Хи-хи, хи-хи-хи-хи…" timeout 60.0
        assert "И отплачу за все унижения, которые мне пришлось вынести, — вдвое больше! Хи-хи, хи-хи-хи-хи…"
    testcase d_0012:
        description "chapters/5/script-ch5_1.rpy:161 …Да ладно, ты всё берёшься за грязную работу"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Да ладно, ты всё берёшься за грязную работу." timeout 60.0
        assert "…Да ладно, ты всё берёшься за грязную работу."
    testcase d_0013:
        description "chapters/5/script-ch5_1.rpy:166 Ч-чего?! Какое у тебя недовольное лицо!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ч-чего?! Какое у тебя недовольное лицо!" timeout 60.0
        assert "Ч-чего?! Какое у тебя недовольное лицо!"
    testcase d_0014:
        description "chapters/5/script-ch5_1.rpy:191 Ты всё увиливаешь. Если ты мальчик — говори "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ты всё увиливаешь. Если ты мальчик — говори прямо!" timeout 60.0
        assert "Ты всё увиливаешь. Если ты мальчик — говори прямо!"
    testcase d_0015:
        description "chapters/5/script-ch5_1.rpy:242 Как же это может быть? Говори прямо. Ты ведь"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Как же это может быть? Говори прямо. Ты ведь мальчик, правда?" timeout 60.0
        assert "Как же это может быть? Говори прямо. Ты ведь мальчик, правда?"
    testcase d_0016:
        description "chapters/5/script-ch5_1.rpy:269 Н-ну… э-э… Само собой, мы отправимся ловить "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Н-ну… э-э… Само собой, мы отправимся ловить их в момент взрыва, правда?" timeout 60.0
        assert "Н-ну… э-э… Само собой, мы отправимся ловить их в момент взрыва, правда?"
    testcase d_0017:
        description "chapters/5/script-ch5_1.rpy:274 …Ха-а, ты что, правда ни о чём не подумала?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Ха-а, ты что, правда ни о чём не подумала?" timeout 60.0
        assert "…Ха-а, ты что, правда ни о чём не подумала?"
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
        advance until "Никто ведь не поймает их, если неизвестно, когда будет взрыв, верно? Подумай хоть немного." timeout 60.0
        assert "Никто ведь не поймает их, если неизвестно, когда будет взрыв, верно? Подумай хоть немного."
    testcase d_0020:
        description "chapters/5/script-ch5_1.rpy:287 Ч-чего ты говоришь?! А сам сначала подумай, "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ч-чего ты говоришь?! А сам сначала подумай, прежде чем упрекать!" timeout 60.0
        assert "Ч-чего ты говоришь?! А сам сначала подумай, прежде чем упрекать!"
    testcase d_0021:
        description "chapters/5/script-ch5_1.rpy:290 В чём дело?! Грязную работу взяла на себя Лу"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "В чём дело?! Грязную работу взяла на себя Луиза!" timeout 60.0
        assert "В чём дело?! Грязную работу взяла на себя Луиза!"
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
        description "chapters/5/script-ch5_1.rpy:314 Я знаю, но… ведь это из-за Саито…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Я знаю, но… ведь это из-за Саито…" timeout 60.0
        assert "Я знаю, но… ведь это из-за Саито…"
    testcase d_0026:
        description "chapters/5/script-ch5_1.rpy:321 Смотри вокруг. Здешние дамы совершенно споко"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Смотри вокруг. Здешние дамы совершенно спокойны, верно? А наша мастерица-то…" timeout 60.0
        assert "Смотри вокруг. Здешние дамы совершенно спокойны, верно? А наша мастерица-то…"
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
        advance until "…Фух. Что со мной будет… И Хирага-кун в таком же состоянии…" timeout 60.0
        assert "…Фух. Что со мной будет… И Хирага-кун в таком же состоянии…"
    testcase d_0029:
        description "chapters/5/script-ch5_1.rpy:338 Э-э, та сумка!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Э-э, та сумка!" timeout 60.0
        assert "Э-э, та сумка!"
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
        description "chapters/5/script-ch5_1.rpy:368 Да. Харуна-сан вдруг куда-то убежала…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Да. Харуна-сан вдруг куда-то убежала…" timeout 60.0
        assert "Да. Харуна-сан вдруг куда-то убежала…"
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
        advance until "С чего это вдруг…? Ладно, побегу за ней. Сиеста, возвращайся в гостиницу." timeout 60.0
        assert "С чего это вдруг…? Ладно, побегу за ней. Сиеста, возвращайся в гостиницу."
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
        advance until "Наконец догнал… …Ха-а, ха-а, что случилось, Харуна?" timeout 60.0
        assert "Наконец догнал… …Ха-а, ха-а, что случилось, Харуна?"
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
        advance until "Так, выкладывай! В какую сторону ушёл человек с твоей сумкой?!" timeout 60.0
        assert "Так, выкладывай! В какую сторону ушёл человек с твоей сумкой?!"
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
        description "chapters/5/script-ch5_1.rpy:463 Ч-чёрт! Куда же делся человек?!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ч-чёрт! Куда же делся человек?!" timeout 60.0
        assert "Ч-чёрт! Куда же делся человек?!"
    testcase d_0046:
        description "chapters/5/script-ch5_1.rpy:469 …Подожди-ка. Саито. Что-то тут не так."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Подожди-ка. Саито. Что-то тут не так." timeout 60.0
        assert "…Подожди-ка. Саито. Что-то тут не так."
    testcase d_0047:
        description "chapters/5/script-ch5_1.rpy:474 …Слушай, партнёр. Похоже, мы его окружили."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Слушай, партнёр. Похоже, мы его окружили." timeout 60.0
        assert "…Слушай, партнёр. Похоже, мы его окружили."
    testcase d_0048:
        description "chapters/5/script-ch5_1.rpy:486 Кто вы такие…? Полагаю, на такой вопрос вы и"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Кто вы такие…? Полагаю, на такой вопрос вы и не ответите." timeout 60.0
        assert "Кто вы такие…? Полагаю, на такой вопрос вы и не ответите."
    testcase d_0049:
        description "chapters/5/script-ch5_1.rpy:489 Чёрт! Именно сейчас…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Чёрт! Именно сейчас…" timeout 60.0
        assert "Чёрт! Именно сейчас…"
    testcase d_0050:
        description "chapters/5/script-ch5_1.rpy:563 Партнёр, их слишком много. Может, лучше отст"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Партнёр, их слишком много. Может, лучше отступить?" timeout 60.0
        assert "Партнёр, их слишком много. Может, лучше отступить?"
    testcase d_0051:
        description "chapters/5/script-ch5_1.rpy:566 И это ещё город. Яркой магией здесь нельзя."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "И это ещё город. Яркой магией здесь нельзя." timeout 60.0
        assert "И это ещё город. Яркой магией здесь нельзя."
    testcase d_0052:
        description "chapters/5/script-ch5_1.rpy:569 Разве это возможно?! Вдруг Харуну прямо сейч"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Разве это возможно?! Вдруг Харуну прямо сейчас атакуют!" timeout 60.0
        assert "Разве это возможно?! Вдруг Харуну прямо сейчас атакуют!"
    testcase d_0053:
        description "chapters/5/script-ch5_1.rpy:597 О-о. Видно, дело и правда вышло интересным, "
        $ qa_reset_state()
        run Jump("ch5")
        advance until "О-о. Видно, дело и правда вышло интересным, а?" timeout 60.0
        assert "О-о. Видно, дело и правда вышло интересным, а?"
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
        description "chapters/5/script-ch5_1.rpy:606 …А, Гиш тоже здесь?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…А, Гиш тоже здесь?" timeout 60.0
        assert "…А, Гиш тоже здесь?"
    testcase d_0057:
        description "chapters/5/script-ch5_1.rpy:609 Такое… отношение…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Такое… отношение…" timeout 60.0
        assert "Такое… отношение…"
    testcase d_0058:
        description "chapters/5/script-ch5_1.rpy:623 Раз вы всё не возвращались в Академию, я под"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Раз вы всё не возвращались в Академию, я подумала, что вас, видимо, втянули во что-нибудь интересное." timeout 60.0
        assert "Раз вы всё не возвращались в Академию, я подумала, что вас, видимо, втянули во что-нибудь интересное."
    testcase d_0059:
        description "chapters/5/script-ch5_1.rpy:626 Похоже, я угадала."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Похоже, я угадала." timeout 60.0
        assert "Похоже, я угадала."
    testcase d_0060:
        description "chapters/5/script-ch5_1.rpy:633 Джекпот."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Джекпот." timeout 60.0
        assert "Джекпот."
    testcase d_0061:
        description "chapters/5/script-ch5_1.rpy:638 О-о, это значит «интересное»?! Не говорите т"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "О-о, это значит «интересное»?! Не говорите так, будто это вас не касается!" timeout 60.0
        assert "О-о, это значит «интересное»?! Не говорите так, будто это вас не касается!"
    testcase d_0062:
        description "chapters/5/script-ch5_1.rpy:645 Да-да, не ворчу, не ворчу. Я ведь не предлаг"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Да-да, не ворчу, не ворчу. Я ведь не предлагаю, чтобы Кирхе Обжигающая помогла тебе, а?" timeout 60.0
        assert "Да-да, не ворчу, не ворчу. Я ведь не предлагаю, чтобы Кирхе Обжигающая помогла тебе, а?"
    testcase d_0063:
        description "chapters/5/script-ch5_1.rpy:650 …Табита!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Табита!" timeout 60.0
        assert "…Табита!"
    testcase d_0064:
        description "chapters/5/script-ch5_1.rpy:657 Смотри. Сильфида."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Смотри. Сильфида." timeout 60.0
        assert "Смотри. Сильфида."
    testcase d_0065:
        description "chapters/5/script-ch5_1.rpy:685 И что это за люди?! Все до одной!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "И что это за люди?! Все до одной!" timeout 60.0
        assert "И что это за люди?! Все до одной!"
    testcase d_0066:
        description "chapters/5/script-ch5_1.rpy:692 Что случилось, дорогой? Похоже, дело обернул"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Что случилось, дорогой? Похоже, дело обернулось куда серьёзнее?" timeout 60.0
        assert "Что случилось, дорогой? Похоже, дело обернулось куда серьёзнее?"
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
        advance until "Хорошо, дорогой. Но тогда ты мне всё расскажешь — и подробно." timeout 60.0
        assert "Хорошо, дорогой. Но тогда ты мне всё расскажешь — и подробно."
    testcase d_0070:
        description "chapters/5/script-ch5_1.rpy:723 О, у театра. Это городская опера. Здесь част"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "О, у театра. Это городская опера. Здесь часто выступают гастрольные труппы." timeout 60.0
        assert "О, у театра. Это городская опера. Здесь часто выступают гастрольные труппы."
    testcase d_0071:
        description "chapters/5/script-ch5_1.rpy:730 ……."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0072:
        description "chapters/5/script-ch5_1.rpy:736 Вот ты где. Харуна! С тобой всё в порядке."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Вот ты где. Харуна! С тобой всё в порядке." timeout 60.0
        assert "Вот ты где. Харуна! С тобой всё в порядке."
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
        advance until "Ну и напугала ты всех. Важное я уже поняла, так что не сбегай сразу без предупреждения." timeout 60.0
        assert "Ну и напугала ты всех. Важное я уже поняла, так что не сбегай сразу без предупреждения."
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
        advance until "Так куда же делся? Человек, который нёс твою сумку." timeout 60.0
        assert "Так куда же делся? Человек, который нёс твою сумку."
    testcase d_0077:
        description "chapters/5/script-ch5_1.rpy:760 Человек с моей сумкой зашёл внутрь и не выхо"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Человек с моей сумкой зашёл внутрь и не выходит…" timeout 60.0
        assert "Человек с моей сумкой зашёл внутрь и не выходит…"
    testcase d_0078:
        description "chapters/5/script-ch5_1.rpy:767 …То есть он действительно зашёл внутрь?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…То есть он действительно зашёл внутрь?" timeout 60.0
        assert "…То есть он действительно зашёл внутрь?"
    testcase d_0079:
        description "chapters/5/script-ch5_1.rpy:770 …глоток."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…глоток." timeout 60.0
        assert "…глоток."
    testcase d_0080:
        description "chapters/5/script-ch5_1.rpy:779 …О, что случилось? Сегодня театр закрыт, но…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…О, что случилось? Сегодня театр закрыт, но…" timeout 60.0
        assert "…О, что случилось? Сегодня театр закрыт, но…"
    testcase d_0081:
        description "chapters/5/script-ch5_1.rpy:785 Кто вы?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Кто вы?" timeout 60.0
        assert "Кто вы?"
    testcase d_0082:
        description "chapters/5/script-ch5_1.rpy:788 Прошу прощения за вторжение."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Прошу прощения за вторжение." timeout 60.0
        assert "Прошу прощения за вторжение."
    testcase d_0083:
        description "chapters/5/script-ch5_1.rpy:791 Я имею честь ставить здесь спектакли. Я — гл"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Я имею честь ставить здесь спектакли. Я — глава бродячей труппы. Меня зовут Уэзерби." timeout 60.0
        assert "Я имею честь ставить здесь спектакли. Я — глава бродячей труппы. Меня зовут Уэзерби."
    testcase d_0084:
        description "chapters/5/script-ch5_1.rpy:798 Эта сумка! Это моя сумка!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Эта сумка! Это моя сумка!" timeout 60.0
        assert "Эта сумка! Это моя сумка!"
    testcase d_0085:
        description "chapters/5/script-ch5_1.rpy:805 С этой дамой что-то не так?"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "С этой дамой что-то не так?" timeout 60.0
        assert "С этой дамой что-то не так?"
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
        advance until "Моя дорогая сумка! Пожалуйста, верните её мне!" timeout 60.0
        assert "Моя дорогая сумка! Пожалуйста, верните её мне!"
    testcase d_0089:
        description "chapters/5/script-ch5_1.rpy:827 …Как же неучтиво вы заговорили. Словно это я"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Как же неучтиво вы заговорили. Словно это я отняла у вас сумку." timeout 60.0
        assert "…Как же неучтиво вы заговорили. Словно это я отняла у вас сумку."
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
        advance until "Это я подобрала в дороге. Вы говорите, что она ваша, — а какие у вас доказательства?" timeout 60.0
        assert "Это я подобрала в дороге. Вы говорите, что она ваша, — а какие у вас доказательства?"
    testcase d_0092:
        description "chapters/5/script-ch5_1.rpy:838 П-что?.."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "П-что?.." timeout 60.0
        assert "П-что?.."
    testcase d_0093:
        description "chapters/5/script-ch5_1.rpy:865 …Сайто. На что ты так рассеянно смотришь? По"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Сайто. На что ты так рассеянно смотришь? Помог бы ей, а то." timeout 60.0
        assert "…Сайто. На что ты так рассеянно смотришь? Помог бы ей, а то."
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
        advance until "Но ведь и доказательств, что это твоя сумка, нет…" timeout 60.0
        assert "Но ведь и доказательств, что это твоя сумка, нет…"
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
        description "chapters/5/script-ch5_1.rpy:934 …Харуна… давай сдадимся."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "…Харуна… давай сдадимся." timeout 60.0
        assert "…Харуна… давай сдадимся."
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
        advance until "Э-э… простите, глава труппы… Эта сумка для неё очень дорога. Не могли бы вы её вернуть?" timeout 60.0
        assert "Э-э… простите, глава труппы… Эта сумка для неё очень дорога. Не могли бы вы её вернуть?"
    testcase d_0101:
        description "chapters/5/script-ch5_1.rpy:964 Мне она тоже по нраву. Даже если она действи"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Мне она тоже по нраву. Даже если она действительно ваша, так просто я её не отдам." timeout 60.0
        assert "Мне она тоже по нраву. Даже если она действительно ваша, так просто я её не отдам."
    testcase d_0102:
        description "chapters/5/script-ch5_1.rpy:967 Н-но ведь…!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Н-но ведь…!" timeout 60.0
        assert "Н-но ведь…!"
    testcase d_0103:
        description "chapters/5/script-ch5_1.rpy:972 Пока что — нет так нет!"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Пока что — нет так нет!" timeout 60.0
        assert "Пока что — нет так нет!"
    testcase d_0104:
        description "chapters/5/script-ch5_1.rpy:981 Ладно, пока отступим."
        $ qa_reset_state()
        run Jump("ch5")
        advance until "Ладно, пока отступим." timeout 60.0
        assert "Ладно, пока отступим."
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
        advance until "Ну, примерно так. Только держи в секрете, ладно? В общем, это считается секретным заданием." timeout 60.0
        assert "Ну, примерно так. Только держи в секрете, ладно? В общем, это считается секретным заданием."
    testcase d_0132:
        description "chapters/5/script-ch5_2.rpy:62 Хм… Если просит мой дорогой, я, пожалуй, выс"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Хм… Если просит мой дорогой, я, пожалуй, выслушаю?" timeout 60.0
        assert "Хм… Если просит мой дорогой, я, пожалуй, выслушаю?"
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
        advance until "И всё же — Луиза, оказывается, детская подруга королевы… По обложке о человеке ведь не судят, верно?" timeout 60.0
        assert "И всё же — Луиза, оказывается, детская подруга королевы… По обложке о человеке ведь не судят, верно?"
    testcase d_0135:
        description "chapters/5/script-ch5_2.rpy:79 И это тоже секрет, учти."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "И это тоже секрет, учти." timeout 60.0
        assert "И это тоже секрет, учти."
    testcase d_0136:
        description "chapters/5/script-ch5_2.rpy:82 Да-да, да-да…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Да-да, да-да…" timeout 60.0
        assert "Да-да, да-да…"
    testcase d_0137:
        description "chapters/5/script-ch5_2.rpy:89 Значит, остаётся вопрос с сумкой, верно? Сум"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Значит, остаётся вопрос с сумкой, верно? Сумка и правда была Харуниной?" timeout 60.0
        assert "Значит, остаётся вопрос с сумкой, верно? Сумка и правда была Харуниной?"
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
        advance until "Ха… Всё же, даже если это назвать доказательством, я в это не верю…" timeout 60.0
        assert "Ха… Всё же, даже если это назвать доказательством, я в это не верю…"
    testcase d_0140:
        description "chapters/5/script-ch5_2.rpy:106 Может, сходить и попросить ещё раз? Внутри с"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Может, сходить и попросить ещё раз? Внутри сумки есть скрытый карман." timeout 60.0
        assert "Может, сходить и попросить ещё раз? Внутри сумки есть скрытый карман."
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
        advance until "Понятно… Действительно, скрытый карман не выдадут, если только не случилось чего-то совсем невероятного." timeout 60.0
        assert "Понятно… Действительно, скрытый карман не выдадут, если только не случилось чего-то совсем невероятного."
    testcase d_0143:
        description "chapters/5/script-ch5_2.rpy:121 Ты уверен, что это безопасно? Встречаться с "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ты уверен, что это безопасно? Встречаться с бродячими артистами опасно." timeout 60.0
        assert "Ты уверен, что это безопасно? Встречаться с бродячими артистами опасно."
    testcase d_0144:
        description "chapters/5/script-ch5_2.rpy:126 А что тут опасного в бродячих артистах? Они "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "А что тут опасного в бродячих артистах? Они же артисты! Разве не так?" timeout 60.0
        assert "А что тут опасного в бродячих артистах? Они же артисты! Разве не так?"
    testcase d_0145:
        description "chapters/5/script-ch5_2.rpy:133 …Нет, так нельзя. У такого скользящего бродя"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Нет, так нельзя. У такого скользящего бродяги наверняка что-нибудь есть." timeout 60.0
        assert "…Нет, так нельзя. У такого скользящего бродяги наверняка что-нибудь есть."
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
        advance until "Говорят, такие бродячие люди опасны. Они уносят с собой красивых детей, так что будь осторожен… Нас этим часто пугали." timeout 60.0
        assert "Говорят, такие бродячие люди опасны. Они уносят с собой красивых детей, так что будь осторожен… Нас этим часто пугали."
    testcase d_0148:
        description "chapters/5/script-ch5_2.rpy:150 Ну, это же здравый смысл."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ну, это же здравый смысл." timeout 60.0
        assert "Ну, это же здравый смысл."
    testcase d_0149:
        description "chapters/5/script-ch5_2.rpy:159 Хватит уже! Ни сумки, ни бродячих артистов!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Хватит уже! Ни сумки, ни бродячих артистов!" timeout 60.0
        assert "Хватит уже! Ни сумки, ни бродячих артистов!"
    testcase d_0150:
        description "chapters/5/script-ch5_2.rpy:166 Нет, нет! Для меня это не так…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Нет, нет! Для меня это не так…" timeout 60.0
        assert "Нет, нет! Для меня это не так…"
    testcase d_0151:
        description "chapters/5/script-ch5_2.rpy:171 Это, это единственная связь с прежним миром…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Это, это единственная связь с прежним миром… с Японией… …Я сейчас пойду и попрошу ещё раз." timeout 60.0
        assert "Это, это единственная связь с прежним миром… с Японией… …Я сейчас пойду и попрошу ещё раз."
    testcase d_0152:
        description "chapters/5/script-ch5_2.rpy:178 Прежний мир… связь с Японией… …Да, точно."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Прежний мир… связь с Японией… …Да, точно." timeout 60.0
        assert "Прежний мир… связь с Японией… …Да, точно."
    testcase d_0153:
        description "chapters/5/script-ch5_2.rpy:199 …Я тоже пойду. Ночью опасностей и без того х"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Я тоже пойду. Ночью опасностей и без того хватает. Не могу же я дать тебе одной идти?" timeout 60.0
        assert "…Я тоже пойду. Ночью опасностей и без того хватает. Не могу же я дать тебе одной идти?"
    testcase d_0154:
        description "chapters/5/script-ch5_2.rpy:204 Хирага-кун…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Хирага-кун…" timeout 60.0
        assert "Хирага-кун…"
    testcase d_0155:
        description "chapters/5/script-ch5_2.rpy:224 Будь осторожен там."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Будь осторожен там." timeout 60.0
        assert "Будь осторожен там."
    testcase d_0156:
        description "chapters/5/script-ch5_2.rpy:231 Сайто-сан. Разве вы не будете охранять Харун"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Сайто-сан. Разве вы не будете охранять Харуну-сан?" timeout 60.0
        assert "Сайто-сан. Разве вы не будете охранять Харуну-сан?"
    testcase d_0157:
        description "chapters/5/script-ch5_2.rpy:236 А? А… Поправка, поправка! Я тоже пойду."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "А? А… Поправка, поправка! Я тоже пойду." timeout 60.0
        assert "А? А… Поправка, поправка! Я тоже пойду."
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
        advance until "Она такая же девочка, правда? А если с нами пойдёт Сиеста?" timeout 60.0
        assert "Она такая же девочка, правда? А если с нами пойдёт Сиеста?"
    testcase d_0160:
        description "chapters/5/script-ch5_2.rpy:269 Я, я не смогу защитить Харуну-сан, если вдру"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Я, я не смогу защитить Харуну-сан, если вдруг что. Поэтому, Сайто-сан…" timeout 60.0
        assert "Я, я не смогу защитить Харуну-сан, если вдруг что. Поэтому, Сайто-сан…"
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
        description "chapters/5/script-ch5_2.rpy:324 …А мы тогда что? Гиш?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…А мы тогда что? Гиш?" timeout 60.0
        assert "…А мы тогда что? Гиш?"
    testcase d_0167:
        description "chapters/5/script-ch5_2.rpy:329 …Я, я иду. Ну как же иначе? Монморанси."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Я, я иду. Ну как же иначе? Монморанси." timeout 60.0
        assert "…Я, я иду. Ну как же иначе? Монморанси."
    testcase d_0168:
        description "chapters/5/script-ch5_2.rpy:338 А, а мне что делать?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "А, а мне что делать?" timeout 60.0
        assert "А, а мне что делать?"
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
        advance until "Ну, в-всё-таки, не ради Харуны же. Просто хочу, чтобы вся эта морока закончилась поскорее." timeout 60.0
        assert "Ну, в-всё-таки, не ради Харуны же. Просто хочу, чтобы вся эта морока закончилась поскорее."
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
        advance until "Пойдём через парадный вход. Ты ведь не собираешься ничего дурного делать?" timeout 60.0
        assert "Пойдём через парадный вход. Ты ведь не собираешься ничего дурного делать?"
    testcase d_0175:
        description "chapters/5/script-ch5_2.rpy:416 Кирхе, а с замком что? Он, конечно, заперт, "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Кирхе, а с замком что? Он, конечно, заперт, да?" timeout 60.0
        assert "Кирхе, а с замком что? Он, конечно, заперт, да?"
    testcase d_0176:
        description "chapters/5/script-ch5_2.rpy:421 Конечно, откроем магией отмычки."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Конечно, откроем магией отмычки." timeout 60.0
        assert "Конечно, откроем магией отмычки."
    testcase d_0177:
        description "chapters/5/script-ch5_2.rpy:428 ……."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0178:
        description "chapters/5/script-ch5_2.rpy:435 Но это же считается вторжением, нет?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Но это же считается вторжением, нет?" timeout 60.0
        assert "Но это же считается вторжением, нет?"
    testcase d_0179:
        description "chapters/5/script-ch5_2.rpy:440 Мы же не за чужим добром идём, так что не пр"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Мы же не за чужим добром идём, так что не придирайся к мелочам." timeout 60.0
        assert "Мы же не за чужим добром идём, так что не придирайся к мелочам."
    testcase d_0180:
        description "chapters/5/script-ch5_2.rpy:447 Ну, в некотором смысле — да, мы и правда при"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ну, в некотором смысле — да, мы и правда пришли за вещами." timeout 60.0
        assert "Ну, в некотором смысле — да, мы и правда пришли за вещами."
    testcase d_0181:
        description "chapters/5/script-ch5_2.rpy:469 Харуна. Как думаешь, на сегодня сдаться?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Харуна. Как думаешь, на сегодня сдаться?" timeout 60.0
        assert "Харуна. Как думаешь, на сегодня сдаться?"
    testcase d_0182:
        description "chapters/5/script-ch5_2.rpy:476 Хирага-кун, жестоко. Я понимаю, что это опас"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Хирага-кун, жестоко. Я понимаю, что это опасно, но так просто сдаться нельзя…" timeout 60.0
        assert "Хирага-кун, жестоко. Я понимаю, что это опасно, но так просто сдаться нельзя…"
    testcase d_0183:
        description "chapters/5/script-ch5_2.rpy:485 Ну, дорогой. Открою тебе магией отмычки."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ну, дорогой. Открою тебе магией отмычки." timeout 60.0
        assert "Ну, дорогой. Открою тебе магией отмычки."
    testcase d_0184:
        description "chapters/5/script-ch5_2.rpy:490 Нет, это же незаконно…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Нет, это же незаконно…" timeout 60.0
        assert "Нет, это же незаконно…"
    testcase d_0185:
        description "chapters/5/script-ch5_2.rpy:495 Всё как-нибудь устроится."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Всё как-нибудь устроится." timeout 60.0
        assert "Всё как-нибудь устроится."
    testcase d_0186:
        description "chapters/5/script-ch5_2.rpy:516 Дельф. Ту дверь можно вышибить?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Дельф. Ту дверь можно вышибить?" timeout 60.0
        assert "Дельф. Ту дверь можно вышибить?"
    testcase d_0187:
        description "chapters/5/script-ch5_2.rpy:521 Ну, думаю, как-нибудь обойдётся. Всё зависит"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ну, думаю, как-нибудь обойдётся. Всё зависит от напарника, конечно." timeout 60.0
        assert "Ну, думаю, как-нибудь обойдётся. Всё зависит от напарника, конечно."
    testcase d_0188:
        description "chapters/5/script-ch5_2.rpy:532 …Зачем это делать. Можно же открыть магией о"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Зачем это делать. Можно же открыть магией отмычки, правда?" timeout 60.0
        assert "…Зачем это делать. Можно же открыть магией отмычки, правда?"
    testcase d_0189:
        description "chapters/5/script-ch5_2.rpy:538 О? То есть Луиза умеет пользоваться магией о"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "О? То есть Луиза умеет пользоваться магией отмычки?" timeout 60.0
        assert "О? То есть Луиза умеет пользоваться магией отмычки?"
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
        advance until "Ну-ну. С Луизой-Нулизой ты бы дверь разнесла, так что я открою." timeout 60.0
        assert "Ну-ну. С Луизой-Нулизой ты бы дверь разнесла, так что я открою."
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
        description "chapters/5/script-ch5_2.rpy:579 Да-да. Отмычка."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Да-да. Отмычка." timeout 60.0
        assert "Да-да. Отмычка."
    testcase d_0195:
        description "chapters/5/script-ch5_2.rpy:585 Спасибо! Кирхе…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Спасибо! Кирхе…" timeout 60.0
        assert "Спасибо! Кирхе…"
    testcase d_0196:
        description "chapters/5/script-ch5_2.rpy:594 М-м, я тоже кое-что подобное могу…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "М-м, я тоже кое-что подобное могу…" timeout 60.0
        assert "М-м, я тоже кое-что подобное могу…"
    testcase d_0197:
        description "chapters/5/script-ch5_2.rpy:613 На сцене ещё горит свет. И голоса слышны."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "На сцене ещё горит свет. И голоса слышны." timeout 60.0
        assert "На сцене ещё горит свет. И голоса слышны."
    testcase d_0198:
        description "chapters/5/script-ch5_2.rpy:616 …Ах, любимая. Как же сильно я тебя любил."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Ах, любимая. Как же сильно я тебя любил." timeout 60.0
        assert "…Ах, любимая. Как же сильно я тебя любил."
    testcase d_0199:
        description "chapters/5/script-ch5_2.rpy:636 …Любовь ослепляет и обуревает всех. Те благо"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Любовь ослепляет и обуревает всех. Те благородные юноши, что шептали тебе о любви, все пытались разгадать твою загадку — и все разорились." timeout 60.0
        assert "…Любовь ослепляет и обуревает всех. Те благородные юноши, что шептали тебе о любви, все пытались разгадать твою загадку — и все разорились."
    testcase d_0200:
        description "chapters/5/script-ch5_2.rpy:639 Но я больше никогда не стану смеяться над эт"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Но я больше никогда не стану смеяться над этой глупостью. …Ведь и сам я поставил это королевство на кон ради тебя — и погубил его!" timeout 60.0
        assert "Но я больше никогда не стану смеяться над этой глупостью. …Ведь и сам я поставил это королевство на кон ради тебя — и погубил его!"
    testcase d_0201:
        description "chapters/5/script-ch5_2.rpy:642 …Что ж, крепость падает. Прощай."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Что ж, крепость падает. Прощай." timeout 60.0
        assert "…Что ж, крепость падает. Прощай."
    testcase d_0202:
        description "chapters/5/script-ch5_2.rpy:645 Те самые мятежники встретят тебя, новую коро"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Те самые мятежники встретят тебя, новую королеву, криками радости!" timeout 60.0
        assert "Те самые мятежники встретят тебя, новую королеву, криками радости!"
    testcase d_0203:
        description "chapters/5/script-ch5_2.rpy:648 …Ах, любимая. Но сожаления не будет."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Ах, любимая. Но сожаления не будет." timeout 60.0
        assert "…Ах, любимая. Но сожаления не будет."
    testcase d_0204:
        description "chapters/5/script-ch5_2.rpy:651 Моя любовь к тебе стоила того. Только… если "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Моя любовь к тебе стоила того. Только… если бы можно было… хотя бы раз…" timeout 60.0
        assert "Моя любовь к тебе стоила того. Только… если бы можно было… хотя бы раз…"
    testcase d_0205:
        description "chapters/5/script-ch5_2.rpy:654 Слова любви на твоих устах…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Слова любви на твоих устах…" timeout 60.0
        assert "Слова любви на твоих устах…"
    testcase d_0206:
        description "chapters/5/script-ch5_2.rpy:658 …Ой, попались."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Ой, попались." timeout 60.0
        assert "…Ой, попались."
    testcase d_0207:
        description "chapters/5/script-ch5_2.rpy:663 Кто там! — О, это вы, те, кто приходил днём…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Кто там! — О, это вы, те, кто приходил днём…" timeout 60.0
        assert "Кто там! — О, это вы, те, кто приходил днём…"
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
        advance until "Похоже, подсматривать ты и не собиралась, но как ты собираешься извиниться за то, что влезла?" timeout 60.0
        assert "Похоже, подсматривать ты и не собиралась, но как ты собираешься извиниться за то, что влезла?"
    testcase d_0210:
        description "chapters/5/script-ch5_2.rpy:686 А, Луиза-сан и остальные ни при чём. Я сама "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "А, Луиза-сан и остальные ни при чём. Я сама настаивала. У меня было дело к Уэзерби-сан…" timeout 60.0
        assert "А, Луиза-сан и остальные ни при чём. Я сама настаивала. У меня было дело к Уэзерби-сан…"
    testcase d_0211:
        description "chapters/5/script-ch5_2.rpy:689 Понятно. Не похоже, что у вас дело настолько"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Понятно. Не похоже, что у вас дело настолько срочное, чтобы разыгрывать театр воровки, но что вам нужно в такой поздний час?" timeout 60.0
        assert "Понятно. Не похоже, что у вас дело настолько срочное, чтобы разыгрывать театр воровки, но что вам нужно в такой поздний час?"
    testcase d_0212:
        description "chapters/5/script-ch5_2.rpy:712 Мы пришли снова поговорить о сумке."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Мы пришли снова поговорить о сумке." timeout 60.0
        assert "Мы пришли снова поговорить о сумке."
    testcase d_0213:
        description "chapters/5/script-ch5_2.rpy:717 И вы ничему не научились."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "И вы ничему не научились." timeout 60.0
        assert "И вы ничему не научились."
    testcase d_0214:
        description "chapters/5/script-ch5_2.rpy:742 …Потерянная вещь…?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Потерянная вещь…?" timeout 60.0
        assert "…Потерянная вещь…?"
    testcase d_0215:
        description "chapters/5/script-ch5_2.rpy:747 Если уж ты про ту сумку, то ты совсем не по "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Если уж ты про ту сумку, то ты совсем не по адресу…" timeout 60.0
        assert "Если уж ты про ту сумку, то ты совсем не по адресу…"
    testcase d_0216:
        description "chapters/5/script-ch5_2.rpy:767 …М, молчать!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…М, молчать!" timeout 60.0
        assert "…М, молчать!"
    testcase d_0217:
        description "chapters/5/script-ch5_2.rpy:771 Понятно. Значит, заточение."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Понятно. Значит, заточение." timeout 60.0
        assert "Понятно. Значит, заточение."
    testcase d_0218:
        description "chapters/5/script-ch5_2.rpy:776 З-заточение? Разве в театрах бывает такое?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "З-заточение? Разве в театрах бывает такое?" timeout 60.0
        assert "З-заточение? Разве в театрах бывает такое?"
    testcase d_0219:
        description "chapters/5/script-ch5_2.rpy:781 …Я пошутила."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Я пошутила." timeout 60.0
        assert "…Я пошутила."
    testcase d_0220:
        description "chapters/5/script-ch5_2.rpy:798 Я ведь говорила и днём. Эта сумка — моя."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Я ведь говорила и днём. Эта сумка — моя." timeout 60.0
        assert "Я ведь говорила и днём. Эта сумка — моя."
    testcase d_0221:
        description "chapters/5/script-ch5_2.rpy:805 Уэзерби-сан. Не покажете ли вы сумку ненадол"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Уэзерби-сан. Не покажете ли вы сумку ненадолго? Так можно будет доказать, что она моя." timeout 60.0
        assert "Уэзерби-сан. Не покажете ли вы сумку ненадолго? Так можно будет доказать, что она моя."
    testcase d_0222:
        description "chapters/5/script-ch5_2.rpy:810 Хм? Любопытно. Раз ты так уверен, могу и пок"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Хм? Любопытно. Раз ты так уверен, могу и показать." timeout 60.0
        assert "Хм? Любопытно. Раз ты так уверен, могу и показать."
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
        advance until "Бесплатно, знаешь ли, не бывает. В этом и смысл торга." timeout 60.0
        assert "Бесплатно, знаешь ли, не бывает. В этом и смысл торга."
    testcase d_0225:
        description "chapters/5/script-ch5_2.rpy:834 Да ведь только показать! И чего ты так важни"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Да ведь только показать! И чего ты так важничаешь? Как будто ты сумку отдаёшь." timeout 60.0
        assert "Да ведь только показать! И чего ты так важничаешь? Как будто ты сумку отдаёшь."
    testcase d_0226:
        description "chapters/5/script-ch5_2.rpy:839 Д-дурак, не кипиши. Луиза, здесь надо склони"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Д-дурак, не кипиши. Луиза, здесь надо склонить голову, понимаешь?" timeout 60.0
        assert "Д-дурак, не кипиши. Луиза, здесь надо склонить голову, понимаешь?"
    testcase d_0227:
        description "chapters/5/script-ch5_2.rpy:851 Тогда давай так. Одно условие!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Тогда давай так. Одно условие!" timeout 60.0
        assert "Тогда давай так. Одно условие!"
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
        advance until "Простое дело. Прошу вас помочь мне на сцене. Содержание — та пьеса, что вы видели." timeout 60.0
        assert "Простое дело. Прошу вас помочь мне на сцене. Содержание — та пьеса, что вы видели."
    testcase d_0230:
        description "chapters/5/script-ch5_2.rpy:862 Глядя на вас, я ощутила вдохновение. Так что"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Глядя на вас, я ощутила вдохновение. Так что могу показать сумку." timeout 60.0
        assert "Глядя на вас, я ощутила вдохновение. Так что могу показать сумку."
    testcase d_0231:
        description "chapters/5/script-ch5_2.rpy:869 Ч-что ты говоришь? Мы же дворяне. Как такое "
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Ч-что ты говоришь? Мы же дворяне. Как такое возможно?" timeout 60.0
        assert "Ч-что ты говоришь? Мы же дворяне. Как такое возможно?"
    testcase d_0232:
        description "chapters/5/script-ch5_2.rpy:876 Я сделаю."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Я сделаю." timeout 60.0
        assert "Я сделаю."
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
        advance until "Значит, если мы поможем, вы покажете сумку. Я сделаю. Позвольте мне." timeout 60.0
        assert "Значит, если мы поможем, вы покажете сумку. Я сделаю. Позвольте мне."
    testcase d_0235:
        description "chapters/5/script-ch5_2.rpy:889 Харуна…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Харуна…" timeout 60.0
        assert "Харуна…"
    testcase d_0236:
        description "chapters/5/script-ch5_2.rpy:896 Постой, не втягивай людей в это без спроса!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Постой, не втягивай людей в это без спроса!" timeout 60.0
        assert "Постой, не втягивай людей в это без спроса!"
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
        advance until "Ну, если мой дорогой так говорит, мне, пожалуй, всё равно…" timeout 60.0
        assert "Ну, если мой дорогой так говорит, мне, пожалуй, всё равно…"
    testcase d_0239:
        description "chapters/5/script-ch5_2.rpy:915 Как и справа."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Как и справа." timeout 60.0
        assert "Как и справа."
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
        advance until "Кстати, у меня в прошлом было дворянское имя. Не позволю сказать, что это невозможно." timeout 60.0
        assert "Кстати, у меня в прошлом было дворянское имя. Не позволю сказать, что это невозможно."
    testcase d_0243:
        description "chapters/5/script-ch5_2.rpy:942 Та пьеса, что была раньше…"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Та пьеса, что была раньше…" timeout 60.0
        assert "Та пьеса, что была раньше…"
    testcase d_0244:
        description "chapters/5/script-ch5_2.rpy:947 Я сложила это под названием «Девушка Луны-Бл"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Я сложила это под названием «Девушка Луны-Близнецы» — как сюжет следующей пьесы." timeout 60.0
        assert "Я сложила это под названием «Девушка Луны-Близнецы» — как сюжет следующей пьесы."
    testcase d_0245:
        description "chapters/5/script-ch5_2.rpy:950 …История о стране, о принцессе, которую лома"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…История о стране, о принцессе, которую ломает судьба, и о благородных юношах, что влюбились в неё и разорились." timeout 60.0
        assert "…История о стране, о принцессе, которую ломает судьба, и о благородных юношах, что влюбились в неё и разорились."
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
        advance until "…Недопустимо? Дворяне бросают своё положение и живут ради собственной любви. Нет темы, что заинтересует публику сильнее!" timeout 60.0
        assert "…Недопустимо? Дворяне бросают своё положение и живут ради собственной любви. Нет темы, что заинтересует публику сильнее!"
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
        advance until "Нет, я хочу, чтобы вы вышли на сцену и как актёры." timeout 60.0
        assert "Нет, я хочу, чтобы вы вышли на сцену и как актёры."
    testcase d_0251:
        description "chapters/5/script-ch5_2.rpy:982 …Что!"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "…Что!" timeout 60.0
        assert "…Что!"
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
        advance until "Вот это работа актёра. Возможно, вы меня где-то видели?" timeout 60.0
        assert "Вот это работа актёра. Возможно, вы меня где-то видели?"
    testcase d_0256:
        description "chapters/5/script-ch5_2.rpy:1010 Так… значит."
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "Так… значит." timeout 60.0
        assert "Так… значит."
    testcase d_0257:
        description "chapters/5/script-ch5_3.rpy:39 Уф-ф…! Ты, дурацкий пёс…."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Уф-ф…! Ты, дурацкий пёс…." timeout 60.0
        assert "Уф-ф…! Ты, дурацкий пёс…."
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
        advance until "«Да ладно, ты всё берёшься за грязную работу» — кто это, собственно?" timeout 60.0
        assert "«Да ладно, ты всё берёшься за грязную работу» — кто это, собственно?"
    testcase d_0260:
        description "chapters/5/script-ch5_3.rpy:59 Ч-чего?! И зачем у тебя такая недовольная мо"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ч-чего?! И зачем у тебя такая недовольная морда?!" timeout 60.0
        assert "Ч-чего?! И зачем у тебя такая недовольная морда?!"
    testcase d_0261:
        description "chapters/5/script-ch5_3.rpy:64 П-почему? Просто я подумала: неужели нам при"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "П-почему? Просто я подумала: неужели нам придётся притворяться бродячими артистами? Вот и всё." timeout 60.0
        assert "П-почему? Просто я подумала: неужели нам придётся притворяться бродячими артистами? Вот и всё."
    testcase d_0262:
        description "chapters/5/script-ch5_3.rpy:69 ……Угх, простите."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……Угх, простите." timeout 60.0
        assert "……Угх, простите."
    testcase d_0263:
        description "chapters/5/script-ch5_3.rpy:76 Ну, если семья узнает, меня же из родного до"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ну, если семья узнает, меня же из родного дома выгонят…." timeout 60.0
        assert "Ну, если семья узнает, меня же из родного дома выгонят…."
    testcase d_0264:
        description "chapters/5/script-ch5_3.rpy:82 ……."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0265:
        description "chapters/5/script-ch5_3.rpy:89 М-мне, в общем, всё равно, Сайто-сан."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "М-мне, в общем, всё равно, Сайто-сан." timeout 60.0
        assert "М-мне, в общем, всё равно, Сайто-сан."
    testcase d_0266:
        description "chapters/5/script-ch5_3.rpy:96 Ч-что же делать?! Вдруг отец узнает!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ч-что же делать?! Вдруг отец узнает!" timeout 60.0
        assert "Ч-что же делать?! Вдруг отец узнает!"
    testcase d_0267:
        description "chapters/5/script-ch5_3.rpy:103 Погоди, Гиш… Хватит плакать."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Погоди, Гиш… Хватит плакать." timeout 60.0
        assert "Погоди, Гиш… Хватит плакать."
    testcase d_0268:
        description "chapters/5/script-ch5_3.rpy:110 С-так уж преувеличено… Чего ты так расстроил"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "С-так уж преувеличено… Чего ты так расстроился?" timeout 60.0
        assert "С-так уж преувеличено… Чего ты так расстроился?"
    testcase d_0269:
        description "chapters/5/script-ch5_3.rpy:117 Мой дорогой, может, и не понимает, но… играт"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Мой дорогой, может, и не понимает, но… играть спектакль ради простолюдинов — это задевает авторитет дворян." timeout 60.0
        assert "Мой дорогой, может, и не понимает, но… играть спектакль ради простолюдинов — это задевает авторитет дворян."
    testcase d_0270:
        description "chapters/5/script-ch5_3.rpy:122 Серьёзно…."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Серьёзно…." timeout 60.0
        assert "Серьёзно…."
    testcase d_0271:
        description "chapters/5/script-ch5_3.rpy:129 Это реальность."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Это реальность." timeout 60.0
        assert "Это реальность."
    testcase d_0272:
        description "chapters/5/script-ch5_3.rpy:136 Простите. Я ещё и всем доставляю хлопоты…."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Простите. Я ещё и всем доставляю хлопоты…." timeout 60.0
        assert "Простите. Я ещё и всем доставляю хлопоты…."
    testcase d_0273:
        description "chapters/5/script-ch5_3.rpy:158 Уговорить Сиесту"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Уговорить Сиесту" timeout 60.0
        assert "Уговорить Сиесту"
    testcase d_0274:
        description "chapters/5/script-ch5_3.rpy:163 А Сиеста как?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "А Сиеста как?" timeout 60.0
        assert "А Сиеста как?"
    testcase d_0275:
        description "chapters/5/script-ch5_3.rpy:170 Сайто-сан. Как я и сказала, со мной всё в по"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Сайто-сан. Как я и сказала, со мной всё в порядке." timeout 60.0
        assert "Сайто-сан. Как я и сказала, со мной всё в порядке."
    testcase d_0276:
        description "chapters/5/script-ch5_3.rpy:175 А, правда?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "А, правда?" timeout 60.0
        assert "А, правда?"
    testcase d_0277:
        description "chapters/5/script-ch5_3.rpy:180 Сайто-сан, послушайте меня внимательно."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Сайто-сан, послушайте меня внимательно." timeout 60.0
        assert "Сайто-сан, послушайте меня внимательно."
    testcase d_0278:
        description "chapters/5/script-ch5_3.rpy:198 Уговорить Луизу"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Уговорить Луизу" timeout 60.0
        assert "Уговорить Луизу"
    testcase d_0279:
        description "chapters/5/script-ch5_3.rpy:203 Э-э, наша мастерица…."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Э-э, наша мастерица…." timeout 60.0
        assert "Э-э, наша мастерица…."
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
        description "chapters/5/script-ch5_3.rpy:220 Что невозможно — то невозможно!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Что невозможно — то невозможно!" timeout 60.0
        assert "Что невозможно — то невозможно!"
    testcase d_0283:
        description "chapters/5/script-ch5_3.rpy:237 Уговорить Кирхе"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Уговорить Кирхе" timeout 60.0
        assert "Уговорить Кирхе"
    testcase d_0284:
        description "chapters/5/script-ch5_3.rpy:242 А Кирхе как? Не кажется, что ей весело?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "А Кирхе как? Не кажется, что ей весело?" timeout 60.0
        assert "А Кирхе как? Не кажется, что ей весело?"
    testcase d_0285:
        description "chapters/5/script-ch5_3.rpy:249 Хм… ну, если это сцена, на которой мы с моим"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Хм… ну, если это сцена, на которой мы с моим дорогим вместе… можно и подумать…." timeout 60.0
        assert "Хм… ну, если это сцена, на которой мы с моим дорогим вместе… можно и подумать…."
    testcase d_0286:
        description "chapters/5/script-ch5_3.rpy:254 Ну и зачем ты всё усложняешь. Это уж точно н"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ну и зачем ты всё усложняешь. Это уж точно невозможно." timeout 60.0
        assert "Ну и зачем ты всё усложняешь. Это уж точно невозможно."
    testcase d_0287:
        description "chapters/5/script-ch5_3.rpy:257 Тогда, наверное, будет неинтересно…."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Тогда, наверное, будет неинтересно…." timeout 60.0
        assert "Тогда, наверное, будет неинтересно…."
    testcase d_0288:
        description "chapters/5/script-ch5_3.rpy:276 Ну да…."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ну да…." timeout 60.0
        assert "Ну да…."
    testcase d_0289:
        description "chapters/5/script-ch5_3.rpy:282 Что сделано — то сделано. Нам же надо просто"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Что сделано — то сделано. Нам же надо просто сотрудничать, верно?" timeout 60.0
        assert "Что сделано — то сделано. Нам же надо просто сотрудничать, верно?"
    testcase d_0290:
        description "chapters/5/script-ch5_3.rpy:287 Ты правда так думаешь?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ты правда так думаешь?" timeout 60.0
        assert "Ты правда так думаешь?"
    testcase d_0291:
        description "chapters/5/script-ch5_3.rpy:292 Т-только не подумай, что я… Театр — это же м"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Т-только не подумай, что я… Театр — это же место, где много простолюдинов собирается, разве нет?" timeout 60.0
        assert "Т-только не подумай, что я… Театр — это же место, где много простолюдинов собирается, разве нет?"
    testcase d_0292:
        description "chapters/5/script-ch5_3.rpy:297 Значит, и сведения о бомбисте там собираются"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Значит, и сведения о бомбисте там собираются. Если причина в этом, ну, как-нибудь всё устроится." timeout 60.0
        assert "Значит, и сведения о бомбисте там собираются. Если причина в этом, ну, как-нибудь всё устроится."
    testcase d_0293:
        description "chapters/5/script-ch5_3.rpy:302 Вот это да, наша мастерица. Когда я берусь —"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Вот это да, наша мастерица. Когда я берусь — берусь как следует." timeout 60.0
        assert "Вот это да, наша мастерица. Когда я берусь — берусь как следует."
    testcase d_0294:
        description "chapters/5/script-ch5_3.rpy:307 Хм. Похвалы всё равно ничего не дают. Ну что"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Хм. Похвалы всё равно ничего не дают. Ну что, все согласны?" timeout 60.0
        assert "Хм. Похвалы всё равно ничего не дают. Ну что, все согласны?"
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
        description "chapters/5/script-ch5_3.rpy:328 Только не дай себя узнать, ладно?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Только не дай себя узнать, ладно?" timeout 60.0
        assert "Только не дай себя узнать, ладно?"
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
        advance until "С такой красотою, как у Гиша-сама, простые девчонки, может, и побегут к нему, знаешь?" timeout 60.0
        assert "С такой красотою, как у Гиша-сама, простые девчонки, может, и побегут к нему, знаешь?"
    testcase d_0300:
        description "chapters/5/script-ch5_3.rpy:351 А, правда? Нет-нет, простые девчонки меня со"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "А, правда? Нет-нет, простые девчонки меня совсем не интересуют." timeout 60.0
        assert "А, правда? Нет-нет, простые девчонки меня совсем не интересуют."
    testcase d_0301:
        description "chapters/5/script-ch5_3.rpy:356 Ахахахаха!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ахахахаха!" timeout 60.0
        assert "Ахахахаха!"
    testcase d_0302:
        description "chapters/5/script-ch5_3.rpy:363 Ну-у… Гиш же…."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ну-у… Гиш же…." timeout 60.0
        assert "Ну-у… Гиш же…."
    testcase d_0303:
        description "chapters/5/script-ch5_3.rpy:372 Все. Спасибо вам. Теперь-то всё и получится."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Все. Спасибо вам. Теперь-то всё и получится." timeout 60.0
        assert "Все. Спасибо вам. Теперь-то всё и получится."
    testcase d_0304:
        description "chapters/5/script-ch5_3.rpy:378 Хорошо, все. С завтрашнего дня — работаем, д"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Хорошо, все. С завтрашнего дня — работаем, договорились!" timeout 60.0
        assert "Хорошо, все. С завтрашнего дня — работаем, договорились!"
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
        advance until "Прежде чем объяснять репетиции, позвольте рассказать подробнее о содержании «Девушки Луны-Близнецы»." timeout 60.0
        assert "Прежде чем объяснять репетиции, позвольте рассказать подробнее о содержании «Девушки Луны-Близнецы»."
    testcase d_0307:
        description "chapters/5/script-ch5_3.rpy:413 Это история давно минувших дней. В некоей ст"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Это история давно минувших дней. В некоей стране пожилой аристократ во время охоты в лесу подобрал маленькую девочку." timeout 60.0
        assert "Это история давно минувших дней. В некоей стране пожилой аристократ во время охоты в лесу подобрал маленькую девочку."
    testcase d_0308:
        description "chapters/5/script-ch5_3.rpy:416 Пожилая аристократическая чета, которой не д"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Пожилая аристократическая чета, которой не довелось иметь детей, решила взять ту девочку, Ноэль, и растить как свою." timeout 60.0
        assert "Пожилая аристократическая чета, которой не довелось иметь детей, решила взять ту девочку, Ноэль, и растить как свою."
    testcase d_0309:
        description "chapters/5/script-ch5_3.rpy:419 И десять лет спустя… Ноэль выросла в прекрас"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "И десять лет спустя… Ноэль выросла в прекрасную даму, и у неё появилось множество женихов." timeout 60.0
        assert "И десять лет спустя… Ноэль выросла в прекрасную даму, и у неё появилось множество женихов."
    testcase d_0310:
        description "chapters/5/script-ch5_3.rpy:422 Однако она отклоняла эти предложения по самы"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Однако она отклоняла эти предложения по самым разным причинам и не становилась чьей-либо женой." timeout 60.0
        assert "Однако она отклоняла эти предложения по самым разным причинам и не становилась чьей-либо женой."
    testcase d_0311:
        description "chapters/5/script-ch5_3.rpy:425 Ибо она обрела память о детстве. И тогда она"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ибо она обрела память о детстве. И тогда она узнала правду." timeout 60.0
        assert "Ибо она обрела память о детстве. И тогда она узнала правду."
    testcase d_0312:
        description "chapters/5/script-ch5_3.rpy:428 О том, что она — тайная дочь короля враждебн"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "О том, что она — тайная дочь короля враждебной страны…" timeout 60.0
        assert "О том, что она — тайная дочь короля враждебной страны…"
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
        advance until "Пока готово вот столько. С концовкой, кажется, мы ещё не определились?" timeout 60.0
        assert "Пока готово вот столько. С концовкой, кажется, мы ещё не определились?"
    testcase d_0315:
        description "chapters/5/script-ch5_3.rpy:440 Сцена кульминации, которую мы вчера показыва"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Сцена кульминации, которую мы вчера показывали, есть лишь один из вариантов." timeout 60.0
        assert "Сцена кульминации, которую мы вчера показывали, есть лишь один из вариантов."
    testcase d_0316:
        description "chapters/5/script-ch5_3.rpy:443 Так, значит…?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Так, значит…?" timeout 60.0
        assert "Так, значит…?"
    testcase d_0317:
        description "chapters/5/script-ch5_3.rpy:446 Пока начнём с основной подготовки. К полноце"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Пока начнём с основной подготовки. К полноценным репетициям я допишу пьесу, так что подождите." timeout 60.0
        assert "Пока начнём с основной подготовки. К полноценным репетициям я допишу пьесу, так что подождите."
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
        advance until "Почему я должна отрабатывать ходьбу, эти чрезмерные жесты и движения?!" timeout 60.0
        assert "Почему я должна отрабатывать ходьбу, эти чрезмерные жесты и движения?!"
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
        advance until "У преувеличенных движений и чётких перепадов есть вполне определённая причина." timeout 60.0
        assert "У преувеличенных движений и чётких перепадов есть вполне определённая причина."
    testcase d_0323:
        description "chapters/5/script-ch5_3.rpy:494 Когда вы смотрите на сцену из зрительного за"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Когда вы смотрите на сцену из зрительного зала, она довольно далеко и довольно тёмная, верно? Слишком мелкие движения зритель не увидит." timeout 60.0
        assert "Когда вы смотрите на сцену из зрительного зала, она довольно далеко и довольно тёмная, верно? Слишком мелкие движения зритель не увидит."
    testcase d_0324:
        description "chapters/5/script-ch5_3.rpy:497 Кстати, пышные костюмы и грим — по той же пр"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Кстати, пышные костюмы и грим — по той же причине." timeout 60.0
        assert "Кстати, пышные костюмы и грим — по той же причине."
    testcase d_0325:
        description "chapters/5/script-ch5_3.rpy:504 Фу-уун. Действительно, вдали мелочи не разгл"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Фу-уун. Действительно, вдали мелочи не разглядеть. Так ведь, Луиза?" timeout 60.0
        assert "Фу-уун. Действительно, вдали мелочи не разглядеть. Так ведь, Луиза?"
    testcase d_0326:
        description "chapters/5/script-ch5_3.rpy:509 Ты на что смотришь вообще?!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ты на что смотришь вообще?!" timeout 60.0
        assert "Ты на что смотришь вообще?!"
    testcase d_0327:
        description "chapters/5/script-ch5_3.rpy:516 И театр, к тому же, велик. Чтобы голос был с"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "И театр, к тому же, велик. Чтобы голос был слышен всему залу, нужен чудовищный объём." timeout 60.0
        assert "И театр, к тому же, велик. Чтобы голос был слышен всему залу, нужен чудовищный объём."
    testcase d_0328:
        description "chapters/5/script-ch5_3.rpy:521 Попробуйте давать спектакли каждый день. Есл"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Попробуйте давать спектакли каждый день. Если всё время давить голосом, горло сядет моментально!" timeout 60.0
        assert "Попробуйте давать спектакли каждый день. Если всё время давить голосом, горло сядет моментально!"
    testcase d_0329:
        description "chapters/5/script-ch5_3.rpy:528 Понимаю, но…."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Понимаю, но…." timeout 60.0
        assert "Понимаю, но…."
    testcase d_0330:
        description "chapters/5/script-ch5_3.rpy:535 П-почему ради каких-то простолюдинов…."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "П-почему ради каких-то простолюдинов…." timeout 60.0
        assert "П-почему ради каких-то простолюдинов…."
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
        advance until "Опять! Это ещё какие-то занятия по актёрскому мастерству?!" timeout 60.0
        assert "Опять! Это ещё какие-то занятия по актёрскому мастерству?!"
    testcase d_0333:
        description "chapters/5/script-ch5_3.rpy:550 Нет, скорее — знакомая мадемуазель Вальер по"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Нет, скорее — знакомая мадемуазель Вальер пожелала присоединиться к спектаклю без приглашения…" timeout 60.0
        assert "Нет, скорее — знакомая мадемуазель Вальер пожелала присоединиться к спектаклю без приглашения…"
    testcase d_0334:
        description "chapters/5/script-ch5_3.rpy:555 …Знакомая? Кто?"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Знакомая? Кто?" timeout 60.0
        assert "…Знакомая? Кто?"
    testcase d_0335:
        description "chapters/5/script-ch5_3.rpy:567 Это я. Луиза."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Это я. Луиза." timeout 60.0
        assert "Это я. Луиза."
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
        advance until "«Подруга» — встретились мы в неожиданном месте, так что тебе не обязательно так изумляться…." timeout 60.0
        assert "«Подруга» — встретились мы в неожиданном месте, так что тебе не обязательно так изумляться…."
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
        advance until "Вы тоже ученица магической академии? Кажется, я вас где-то видела?" timeout 60.0
        assert "Вы тоже ученица магической академии? Кажется, я вас где-то видела?"
    testcase d_0340:
        description "chapters/5/script-ch5_3.rpy:588 Д-да. Она не ученица академии, но… моя детск"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Д-да. Она не ученица академии, но… моя детская подруга… точнее, лучшая подруга." timeout 60.0
        assert "Д-да. Она не ученица академии, но… моя детская подруга… точнее, лучшая подруга."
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
        advance until "Имя, стало быть, «Риэтта», как я слышала? Так ведь?" timeout 60.0
        assert "Имя, стало быть, «Риэтта», как я слышала? Так ведь?"
    testcase d_0343:
        description "chapters/5/script-ch5_3.rpy:597 Да. Прошу звать меня Риэттой."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Да. Прошу звать меня Риэттой." timeout 60.0
        assert "Да. Прошу звать меня Риэттой."
    testcase d_0344:
        description "chapters/5/script-ch5_3.rpy:602 Фамильяр-сан."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Фамильяр-сан." timeout 60.0
        assert "Фамильяр-сан."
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
        advance until "…Даже если моё лицо кому-то знакомо, меня узнают куда реже, чем кажется. Хе-хе-хе." timeout 60.0
        assert "…Даже если моё лицо кому-то знакомо, меня узнают куда реже, чем кажется. Хе-хе-хе."
    testcase d_0347:
        description "chapters/5/script-ch5_3.rpy:623 …С-совершенно верно."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…С-совершенно верно." timeout 60.0
        assert "…С-совершенно верно."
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
        advance until "…В этом-то и дело. Никто и подумать не может, что вы окажетесь в таком месте." timeout 60.0
        assert "…В этом-то и дело. Никто и подумать не может, что вы окажетесь в таком месте."
    testcase d_0351:
        description "chapters/5/script-ch5_3.rpy:654 И потом: увидеть вас так близко могли только"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "И потом: увидеть вас так близко могли только люди самого высокого положения, верно?" timeout 60.0
        assert "И потом: увидеть вас так близко могли только люди самого высокого положения, верно?"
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
        advance until "Всё прекрасно. В замке я получила разрешение. Только, конечно, от самых верхов." timeout 60.0
        assert "Всё прекрасно. В замке я получила разрешение. Только, конечно, от самых верхов."
    testcase d_0355:
        description "chapters/5/script-ch5_3.rpy:687 Это — т-а-й-н-а. Так что имей в виду!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Это — т-а-й-н-а. Так что имей в виду!" timeout 60.0
        assert "Это — т-а-й-н-а. Так что имей в виду!"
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
        advance until "Маленькую принцессу Ноэль, вовлечённую в борьбу за власть в соседнем королевстве, тайно вывезли с помощью верного слуги." timeout 60.0
        assert "Маленькую принцессу Ноэль, вовлечённую в борьбу за власть в соседнем королевстве, тайно вывезли с помощью верного слуги."
    testcase d_0358:
        description "chapters/5/script-ch5_3.rpy:717 Однако, потерявшись в глубоком лесу, она, ут"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Однако, потерявшись в глубоком лесу, она, утратив память и словно осиротев, была подобрана старым аристократом." timeout 60.0
        assert "Однако, потерявшись в глубоком лесу, она, утратив память и словно осиротев, была подобрана старым аристократом."
    testcase d_0359:
        description "chapters/5/script-ch5_3.rpy:720 …Девочка, что каждую ночь вздыхала, глядя на"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Девочка, что каждую ночь вздыхала, глядя на две луны в небе." timeout 60.0
        assert "…Девочка, что каждую ночь вздыхала, глядя на две луны в небе."
    testcase d_0360:
        description "chapters/5/script-ch5_3.rpy:723 Что если она вмешается — выйдет худшее. В св"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Что если она вмешается — выйдет худшее. В своей утраченной памяти девочка это понимала." timeout 60.0
        assert "Что если она вмешается — выйдет худшее. В своей утраченной памяти девочка это понимала."
    testcase d_0361:
        description "chapters/5/script-ch5_3.rpy:726 Ноэль, отклонявшая предложения, задавая нево"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Ноэль, отклонявшая предложения, задавая невозможные вопросы. Однако встреча с принцем Кейном, услышавшим слухи, стала началом трагедии." timeout 60.0
        assert "Ноэль, отклонявшая предложения, задавая невозможные вопросы. Однако встреча с принцем Кейном, услышавшим слухи, стала началом трагедии."
    testcase d_0362:
        description "chapters/5/script-ch5_3.rpy:729 Да, двое влюбились. На этом прошлый раз и за"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Да, двое влюбились. На этом прошлый раз и закончили." timeout 60.0
        assert "Да, двое влюбились. На этом прошлый раз и закончили."
    testcase d_0363:
        description "chapters/5/script-ch5_3.rpy:735 Всё это прекрасно, но голосовые упражнения м"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Всё это прекрасно, но голосовые упражнения мне уже надоели." timeout 60.0
        assert "Всё это прекрасно, но голосовые упражнения мне уже надоели."
    testcase d_0364:
        description "chapters/5/script-ch5_3.rpy:742 Прыгать и летать по сцене… Я и не думала, чт"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Прыгать и летать по сцене… Я и не думала, что столько сил потребуется…" timeout 60.0
        assert "Прыгать и летать по сцене… Я и не думала, что столько сил потребуется…"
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
        description "chapters/5/script-ch5_3.rpy:762 Давай-давай! Не болтать лишнего!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Давай-давай! Не болтать лишнего!" timeout 60.0
        assert "Давай-давай! Не болтать лишнего!"
    testcase d_0368:
        description "chapters/5/script-ch5_3.rpy:765 Если есть время ныть, лучше впитайте основы!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Если есть время ныть, лучше впитайте основы!" timeout 60.0
        assert "Если есть время ныть, лучше впитайте основы!"
    testcase d_0369:
        description "chapters/5/script-ch5_3.rpy:768 На сцене такие титулы, как «дворянин» или «п"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "На сцене такие титулы, как «дворянин» или «простолюдин», не значат ничего!" timeout 60.0
        assert "На сцене такие титулы, как «дворянин» или «простолюдин», не значат ничего!"
    testcase d_0370:
        description "chapters/5/script-ch5_3.rpy:775 Сегодня у меня нет настроения. Я пойду навер"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Сегодня у меня нет настроения. Я пойду наверх." timeout 60.0
        assert "Сегодня у меня нет настроения. Я пойду наверх."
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
        advance until "Если мне и нужно заложить основу, так необязательно же заниматься здесь. Самостоятельные занятия, самостоятельные занятия." timeout 60.0
        assert "Если мне и нужно заложить основу, так необязательно же заниматься здесь. Самостоятельные занятия, самостоятельные занятия."
    testcase d_0373:
        description "chapters/5/script-ch5_3.rpy:792 Хорошо, идите. Кто не хочет заниматься, тот "
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Хорошо, идите. Кто не хочет заниматься, тот и не нужен." timeout 60.0
        assert "Хорошо, идите. Кто не хочет заниматься, тот и не нужен."
    testcase d_0374:
        description "chapters/5/script-ch5_3.rpy:799 Тогда я тоже…."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Тогда я тоже…." timeout 60.0
        assert "Тогда я тоже…."
    testcase d_0375:
        description "chapters/5/script-ch5_3.rpy:806 …Подождите! Гиш!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Подождите! Гиш!" timeout 60.0
        assert "…Подождите! Гиш!"
    testcase d_0376:
        description "chapters/5/script-ch5_3.rpy:813 В-все, успокойтесь! Мы же столько перенесли,"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "В-все, успокойтесь! Мы же столько перенесли, чтобы сюда добраться." timeout 60.0
        assert "В-все, успокойтесь! Мы же столько перенесли, чтобы сюда добраться."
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
        description "chapters/5/script-ch5_3.rpy:850 Т-Табита! Если не остановить Кирхе…"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Т-Табита! Если не остановить Кирхе…" timeout 60.0
        assert "Т-Табита! Если не остановить Кирхе…"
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
        description "chapters/5/script-ch5_3.rpy:883 М-Монморанси!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "М-Монморанси!" timeout 60.0
        assert "М-Монморанси!"
    testcase d_0383:
        description "chapters/5/script-ch5_3.rpy:888 Я понимаю, что срочно, но не могли бы вы нак"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "Я понимаю, что срочно, но не могли бы вы наконец перестать называть меня так?" timeout 60.0
        assert "Я понимаю, что срочно, но не могли бы вы наконец перестать называть меня так?"
    testcase d_0384:
        description "chapters/5/script-ch5_3.rpy:893 П-простите!"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "П-простите!" timeout 60.0
        assert "П-простите!"
    testcase d_0385:
        description "chapters/5/script-ch5_3.rpy:898 …Я знаю, что ты хочешь сказать. Не волнуйся."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Я знаю, что ты хочешь сказать. Не волнуйся." timeout 60.0
        assert "…Я знаю, что ты хочешь сказать. Не волнуйся."
    testcase d_0386:
        description "chapters/5/script-ch5_3.rpy:903 …Д-да. П-про-шу."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Д-да. П-про-шу." timeout 60.0
        assert "…Д-да. П-про-шу."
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
        advance until "…Мне не нравится, когда ты посреди дела сдаёшься. Это похоже на побег." timeout 60.0
        assert "…Мне не нравится, когда ты посреди дела сдаёшься. Это похоже на побег."
    testcase d_0389:
        description "chapters/5/script-ch5_3.rpy:956 …Фу, да. Ну, тогда старайтесь изо всех сил."
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "…Фу, да. Ну, тогда старайтесь изо всех сил." timeout 60.0
        assert "…Фу, да. Ну, тогда старайтесь изо всех сил."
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
        advance until "Ха… сегодня снова репетиция. Завтра тоже репетиция… И всё же что-то не отпускает." timeout 60.0
        assert "Ха… сегодня снова репетиция. Завтра тоже репетиция… И всё же что-то не отпускает."
    testcase d_0518:
        description "chapters/5/script-ch5_5.rpy:55 …А? Харуна, ты тут была?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…А? Харуна, ты тут была?" timeout 60.0
        assert "…А? Харуна, ты тут была?"
    testcase d_0519:
        description "chapters/5/script-ch5_5.rpy:58 К-кья-а!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "К-кья-а!" timeout 60.0
        assert "К-кья-а!"
    testcase d_0520:
        description "chapters/5/script-ch5_5.rpy:61 Ч-Что! Это я! Я!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ч-Что! Это я! Я!" timeout 60.0
        assert "Ч-Что! Это я! Я!"
    testcase d_0521:
        description "chapters/5/script-ch5_5.rpy:64 …Погоди! А? Почему у тебя нет груди?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Погоди! А? Почему у тебя нет груди?" timeout 60.0
        assert "…Погоди! А? Почему у тебя нет груди?"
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
        advance until "…Ч-Что это! У Харуны грудь оказалась накладной?!" timeout 60.0
        assert "…Ч-Что это! У Харуны грудь оказалась накладной?!"
    testcase d_0524:
        description "chapters/5/script-ch5_5.rpy:73 П-простите!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "П-простите!" timeout 60.0
        assert "П-простите!"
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
        advance until "Из-за этой набивки, представляешь, как мне маленькая грудь болела…, точнее, как мне неловко было!" timeout 60.0
        assert "Из-за этой набивки, представляешь, как мне маленькая грудь болела…, точнее, как мне неловко было!"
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
        advance until "…Вот уж, что с тобой поделаешь. Ладно. Я никому не скажу." timeout 60.0
        assert "…Вот уж, что с тобой поделаешь. Ладно. Я никому не скажу."
    testcase d_0531:
        description "chapters/5/script-ch5_5.rpy:94 …С-спасибо…."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…С-спасибо…." timeout 60.0
        assert "…С-спасибо…."
    testcase d_0532:
        description "chapters/5/script-ch5_5.rpy:97 …Когда-то, ради бравады, вкладывала по одной"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Когда-то, ради бравады, вкладывала по одной прокладке, потом ещё — и уже не смогла вернуться назад… и вот наконец…." timeout 60.0
        assert "…Когда-то, ради бравады, вкладывала по одной прокладке, потом ещё — и уже не смогла вернуться назад… и вот наконец…."
    testcase d_0533:
        description "chapters/5/script-ch5_5.rpy:100 …Гм. Прокладка — это вот что?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Гм. Прокладка — это вот что?" timeout 60.0
        assert "…Гм. Прокладка — это вот что?"
    testcase d_0534:
        description "chapters/5/script-ch5_5.rpy:103 …Да. Их так одеваешь…, скорее, это подделка…"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Да. Их так одеваешь…, скорее, это подделка…." timeout 60.0
        assert "…Да. Их так одеваешь…, скорее, это подделка…."
    testcase d_0535:
        description "chapters/5/script-ch5_5.rpy:106 …Это секретная штучка девушки из нашего мира"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Это секретная штучка девушки из нашего мира." timeout 60.0
        assert "…Это секретная штучка девушки из нашего мира."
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
        description "chapters/5/script-ch5_5.rpy:115 …Н-но. Просто чудесно."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Н-но. Просто чудесно." timeout 60.0
        assert "…Н-но. Просто чудесно."
    testcase d_0539:
        description "chapters/5/script-ch5_5.rpy:118 Теперь впервые я почувствовала интерес и ува"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Теперь впервые я почувствовала интерес и уважение к миру, где Сайто был прежде." timeout 60.0
        assert "Теперь впервые я почувствовала интерес и уважение к миру, где Сайто был прежде."
    testcase d_0540:
        description "chapters/5/script-ch5_5.rpy:121 Я думала, уже не обязательно, но Хирага-кун,"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Я думала, уже не обязательно, но Хирага-кун, похоже, любит девиц с большой грудью, так что…." timeout 60.0
        assert "Я думала, уже не обязательно, но Хирага-кун, похоже, любит девиц с большой грудью, так что…."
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
        advance until "Нет, всё хорошо, Харуна. Во всём виноват этот дурацкий пёс. Он не понимает чувства девушек." timeout 60.0
        assert "Нет, всё хорошо, Харуна. Во всём виноват этот дурацкий пёс. Он не понимает чувства девушек."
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
        description "chapters/5/script-ch5_5.rpy:139 Аха, ахахаха…."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Аха, ахахаха…." timeout 60.0
        assert "Аха, ахахаха…."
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
        advance until "Партнёр. Ну, как говорится: не стоит спрашивать." timeout 60.0
        assert "Партнёр. Ну, как говорится: не стоит спрашивать."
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
        advance until "Сценарий готов, и с основами у всех уже неплохо получается, так что давайте перейдём к полноценным репетициям." timeout 60.0
        assert "Сценарий готов, и с основами у всех уже неплохо получается, так что давайте перейдём к полноценным репетициям."
    testcase d_0552:
        description "chapters/5/script-ch5_5.rpy:206 А, наконец-то…?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "А, наконец-то…?" timeout 60.0
        assert "А, наконец-то…?"
    testcase d_0553:
        description "chapters/5/script-ch5_5.rpy:213 Мы справились, все!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Мы справились, все!" timeout 60.0
        assert "Мы справились, все!"
    testcase d_0554:
        description "chapters/5/script-ch5_5.rpy:216 …Ну, раз кого-то нет, объявлю главные роли —"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Ну, раз кого-то нет, объявлю главные роли — как я их вижу сейчас." timeout 60.0
        assert "…Ну, раз кого-то нет, объявлю главные роли — как я их вижу сейчас."
    testcase d_0555:
        description "chapters/5/script-ch5_5.rpy:219 Ох, но прежде — сюжет второй половины…."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ох, но прежде — сюжет второй половины…." timeout 60.0
        assert "Ох, но прежде — сюжет второй половины…."
    testcase d_0556:
        description "chapters/5/script-ch5_5.rpy:225 Когда любовь двоих дошла до предложения руки"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Когда любовь двоих дошла до предложения руки, в родной стране девушки — вражеском королевстве — вспыхивает мор, и вся королевская семья вымирает." timeout 60.0
        assert "Когда любовь двоих дошла до предложения руки, в родной стране девушки — вражеском королевстве — вспыхивает мор, и вся королевская семья вымирает."
    testcase d_0557:
        description "chapters/5/script-ch5_5.rpy:228 В панике вражеское королевство ищет наследни"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "В панике вражеское королевство ищет наследника и наконец находит Ноэль. Оно сразу же давит на девушку, чтобы та вернулась домой." timeout 60.0
        assert "В панике вражеское королевство ищет наследника и наконец находит Ноэль. Оно сразу же давит на девушку, чтобы та вернулась домой."
    testcase d_0558:
        description "chapters/5/script-ch5_5.rpy:231 Оно также настаивало: брак с принцем из коро"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Оно также настаивало: брак с принцем из королевской семьи врага не будет разрешён." timeout 60.0
        assert "Оно также настаивало: брак с принцем из королевской семьи врага не будет разрешён."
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
        advance until "Королевство и принц Кейн продолжают отвергать требования, но разгневанное вражеское королевство в итоге бросает армию, чтобы забрать Ноэль." timeout 60.0
        assert "Королевство и принц Кейн продолжают отвергать требования, но разгневанное вражеское королевство в итоге бросает армию, чтобы забрать Ноэль."
    testcase d_0561:
        description "chapters/5/script-ch5_5.rpy:240 Подавляющая сила врага. Королевский замок на"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Подавляющая сила врага. Королевский замок наконец пал…." timeout 60.0
        assert "Подавляющая сила врага. Королевский замок наконец пал…."
    testcase d_0562:
        description "chapters/5/script-ch5_5.rpy:243 Сдерживая напор вражеских солдат, рыцари кри"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Сдерживая напор вражеских солдат, рыцари кричат: «Да здравствует королевство!» и гибнут один за другим." timeout 60.0
        assert "Сдерживая напор вражеских солдат, рыцари кричат: «Да здравствует королевство!» и гибнут один за другим."
    testcase d_0563:
        description "chapters/5/script-ch5_5.rpy:246 Раненый в бою принц Кейн уводит Ноэль и подн"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Раненый в бою принц Кейн уводит Ноэль и поднимается в башню, чтобы сделать последнее признание… И одновременно велит ей покинуть замок." timeout 60.0
        assert "Раненый в бою принц Кейн уводит Ноэль и поднимается в башню, чтобы сделать последнее признание… И одновременно велит ей покинуть замок."
    testcase d_0564:
        description "chapters/5/script-ch5_5.rpy:249 Но девушка качает головой. Даже отказавшись "
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Но девушка качает головой. Даже отказавшись от трона и жизни, она ответила на признание принца." timeout 60.0
        assert "Но девушка качает головой. Даже отказавшись от трона и жизни, она ответила на признание принца."
    testcase d_0565:
        description "chapters/5/script-ch5_5.rpy:252 Затем, окружённые вражескими солдатами, двое"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Затем, окружённые вражескими солдатами, двое бросаются с башни и лишают себя жизни." timeout 60.0
        assert "Затем, окружённые вражескими солдатами, двое бросаются с башни и лишают себя жизни."
    testcase d_0566:
        description "chapters/5/script-ch5_5.rpy:255 На месте, где двое упали, стали цвести прекр"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "На месте, где двое упали, стали цвести прекрасные белые цветы. …Вот такая история." timeout 60.0
        assert "На месте, где двое упали, стали цвести прекрасные белые цветы. …Вот такая история."
    testcase d_0567:
        description "chapters/5/script-ch5_5.rpy:261 В-Всё? И это бэд-энд?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "В-Всё? И это бэд-энд?" timeout 60.0
        assert "В-Всё? И это бэд-энд?"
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
        advance until "Но это же трагедия! Истории нужны только хэппи-энды!" timeout 60.0
        assert "Но это же трагедия! Истории нужны только хэппи-энды!"
    testcase d_0573:
        description "chapters/5/script-ch5_5.rpy:316 Хэппи-энд без причины — разве это не комедия"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Хэппи-энд без причины — разве это не комедия?!" timeout 60.0
        assert "Хэппи-энд без причины — разве это не комедия?!"
    testcase d_0574:
        description "chapters/5/script-ch5_5.rpy:323 Я понимаю, что Сайто любит комедийные хэппи-"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Я понимаю, что Сайто любит комедийные хэппи-энды." timeout 60.0
        assert "Я понимаю, что Сайто любит комедийные хэппи-энды."
    testcase d_0575:
        description "chapters/5/script-ch5_5.rpy:326 Но это, пожалуй, я бы оставила для другого п"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Но это, пожалуй, я бы оставила для другого представления. Эта пьеса — «трагедия»." timeout 60.0
        assert "Но это, пожалуй, я бы оставила для другого представления. Эта пьеса — «трагедия»."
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
        advance until "Ой? Сайто, ты отличаешь хорошую историю от плохой?" timeout 60.0
        assert "Ой? Сайто, ты отличаешь хорошую историю от плохой?"
    testcase d_0578:
        description "chapters/5/script-ch5_5.rpy:356 Я довольно много читаю. Н-ну, так что, мне к"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Я довольно много читаю. Н-ну, так что, мне кажется, глаз у меня неплохой!" timeout 60.0
        assert "Я довольно много читаю. Н-ну, так что, мне кажется, глаз у меня неплохой!"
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
        description "chapters/5/script-ch5_5.rpy:389 Ой-ой. Сайто, так не пойдёт."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ой-ой. Сайто, так не пойдёт." timeout 60.0
        assert "Ой-ой. Сайто, так не пойдёт."
    testcase d_0582:
        description "chapters/5/script-ch5_5.rpy:392 Ну, в следующий раз придётся заставить тебя "
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ну, в следующий раз придётся заставить тебя читать, пока тебе не надоест?" timeout 60.0
        assert "Ну, в следующий раз придётся заставить тебя читать, пока тебе не надоест?"
    testcase d_0583:
        description "chapters/5/script-ch5_5.rpy:397 Н-нет… Ну, это…."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Н-нет… Ну, это…." timeout 60.0
        assert "Н-нет… Ну, это…."
    testcase d_0584:
        description "chapters/5/script-ch5_5.rpy:415 Итак, о ролях…."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Итак, о ролях…." timeout 60.0
        assert "Итак, о ролях…."
    testcase d_0585:
        description "chapters/5/script-ch5_5.rpy:417 ……."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……." timeout 60.0
        assert "……."
    testcase d_0586:
        description "chapters/5/script-ch5_5.rpy:420 Начнём с нашего принца Кейна — Сайто!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Начнём с нашего принца Кейна — Сайто!" timeout 60.0
        assert "Начнём с нашего принца Кейна — Сайто!"
    testcase d_0587:
        description "chapters/5/script-ch5_5.rpy:426 …Чтоо!? Это я?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Чтоо!? Это я?" timeout 60.0
        assert "…Чтоо!? Это я?"
    testcase d_0588:
        description "chapters/5/script-ch5_5.rpy:429 Героиню, девушку Ноэль, — Луизу!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Героиню, девушку Ноэль, — Луизу!" timeout 60.0
        assert "Героиню, девушку Ноэль, — Луизу!"
    testcase d_0589:
        description "chapters/5/script-ch5_5.rpy:436 …Уфуфу, конечно!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Уфуфу, конечно!" timeout 60.0
        assert "…Уфуфу, конечно!"
    testcase d_0590:
        description "chapters/5/script-ch5_5.rpy:441 Но это предварительно!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Но это предварительно!" timeout 60.0
        assert "Но это предварительно!"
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
        advance until "Все пока грубоваты, но задатки хорошие. Возможно, заменю — если другие выйдут лучше." timeout 60.0
        assert "Все пока грубоваты, но задатки хорошие. Возможно, заменю — если другие выйдут лучше."
    testcase d_0593:
        description "chapters/5/script-ch5_5.rpy:454 Мне нужно ещё немного времени перед окончате"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Мне нужно ещё немного времени перед окончательным решением." timeout 60.0
        assert "Мне нужно ещё немного времени перед окончательным решением."
    testcase d_0594:
        description "chapters/5/script-ch5_5.rpy:463 Ой? Значит, я всё ещё могу претендовать на г"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ой? Значит, я всё ещё могу претендовать на главную?" timeout 60.0
        assert "Ой? Значит, я всё ещё могу претендовать на главную?"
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
        advance until "Не бывает, чтобы Луизу выбрали на главную в обход меня!" timeout 60.0
        assert "Не бывает, чтобы Луизу выбрали на главную в обход меня!"
    testcase d_0597:
        description "chapters/5/script-ch5_5.rpy:485 Т-ты — главная… Н-недопустимо!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Т-ты — главная… Н-недопустимо!" timeout 60.0
        assert "Т-ты — главная… Н-недопустимо!"
    testcase d_0598:
        description "chapters/5/script-ch5_5.rpy:492 Все!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Все!" timeout 60.0
        assert "Все!"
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
        description "chapters/5/script-ch5_5.rpy:531 Рад за вас. Кирхе, Монмон!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Рад за вас. Кирхе, Монмон!" timeout 60.0
        assert "Рад за вас. Кирхе, Монмон!"
    testcase d_0602:
        description "chapters/5/script-ch5_5.rpy:536 Ой, спасибо. Мой дорогой."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ой, спасибо. Мой дорогой." timeout 60.0
        assert "Ой, спасибо. Мой дорогой."
    testcase d_0603:
        description "chapters/5/script-ch5_5.rpy:544 Правда, навёрстывать упущенное — трудно."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Правда, навёрстывать упущенное — трудно." timeout 60.0
        assert "Правда, навёрстывать упущенное — трудно."
    testcase d_0604:
        description "chapters/5/script-ch5_5.rpy:551 …Постой, Сайто. Это значит, что тебе не нрав"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Постой, Сайто. Это значит, что тебе не нравлюсь я в роли героини?" timeout 60.0
        assert "…Постой, Сайто. Это значит, что тебе не нравлюсь я в роли героини?"
    testcase d_0605:
        description "chapters/5/script-ch5_5.rpy:560 Н-нет, дело совсем не в этом…."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Н-нет, дело совсем не в этом…." timeout 60.0
        assert "Н-нет, дело совсем не в этом…."
    testcase d_0606:
        description "chapters/5/script-ch5_5.rpy:586 Не недооценивай нас — вечно заставляли делат"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Не недооценивай нас — вечно заставляли делать только тяжёлые основы!" timeout 60.0
        assert "Не недооценивай нас — вечно заставляли делать только тяжёлые основы!"
    testcase d_0607:
        description "chapters/5/script-ch5_5.rpy:592 Неплохая самоуверенность. Мой дорогой."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Неплохая самоуверенность. Мой дорогой." timeout 60.0
        assert "Неплохая самоуверенность. Мой дорогой."
    testcase d_0608:
        description "chapters/5/script-ch5_5.rpy:618 Э-эм. Мою роль тоже могут поменять?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Э-эм. Мою роль тоже могут поменять?" timeout 60.0
        assert "Э-эм. Мою роль тоже могут поменять?"
    testcase d_0609:
        description "chapters/5/script-ch5_5.rpy:623 Конечно, возможно. Как я уже говорила — это "
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Конечно, возможно. Как я уже говорила — это всё предварительно." timeout 60.0
        assert "Конечно, возможно. Как я уже говорила — это всё предварительно."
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
        advance until "…Окончательный состав, с остальными ролями, объявлю в другой раз." timeout 60.0
        assert "…Окончательный состав, с остальными ролями, объявлю в другой раз."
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
        advance until "…Что с тобой, Кирхе. Ты столько ворчала, а теперь прям рьяная?" timeout 60.0
        assert "…Что с тобой, Кирхе. Ты столько ворчала, а теперь прям рьяная?"
    testcase d_0615:
        description "chapters/5/script-ch5_5.rpy:684 …Ой, я и не брезгую таким с самого начала."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Ой, я и не брезгую таким с самого начала." timeout 60.0
        assert "…Ой, я и не брезгую таким с самого начала."
    testcase d_0616:
        description "chapters/5/script-ch5_5.rpy:689 Легко тебе говорить. Ты ведь сама сбежала на"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Легко тебе говорить. Ты ведь сама сбежала на середине…." timeout 60.0
        assert "Легко тебе говорить. Ты ведь сама сбежала на середине…."
    testcase d_0617:
        description "chapters/5/script-ch5_5.rpy:694 Это…!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Это…!" timeout 60.0
        assert "Это…!"
    testcase d_0618:
        description "chapters/5/script-ch5_5.rpy:699 Куй-куй."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Куй-куй." timeout 60.0
        assert "Куй-куй."
    testcase d_0619:
        description "chapters/5/script-ch5_5.rpy:706 Это верно."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Это верно." timeout 60.0
        assert "Это верно."
    testcase d_0620:
        description "chapters/5/script-ch5_5.rpy:709 …Кстати. Мой дорогой."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "…Кстати. Мой дорогой." timeout 60.0
        assert "…Кстати. Мой дорогой."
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
        description "chapters/5/script-ch5_5.rpy:724 А? Забыл что?"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "А? Забыл что?" timeout 60.0
        assert "А? Забыл что?"
    testcase d_0624:
        description "chapters/5/script-ch5_5.rpy:745 Ты имеешь в виду поиск «бомбиста», о котором"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ты имеешь в виду поиск «бомбиста», о котором просила королева?" timeout 60.0
        assert "Ты имеешь в виду поиск «бомбиста», о котором просила королева?"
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
        advance until "Это, случайно, не значит, что сегодня день рождения Кирхе?" timeout 60.0
        assert "Это, случайно, не значит, что сегодня день рождения Кирхе?"
    testcase d_0627:
        description "chapters/5/script-ch5_5.rpy:775 Прости. Сегодня не тот день."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Прости. Сегодня не тот день." timeout 60.0
        assert "Прости. Сегодня не тот день."
    testcase d_0628:
        description "chapters/5/script-ch5_5.rpy:799 Может, сегодня моя работа ног в танце была н"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Может, сегодня моя работа ног в танце была не на высоте?" timeout 60.0
        assert "Может, сегодня моя работа ног в танце была не на высоте?"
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
        advance until "Чёрт. Я так занят репетициями в последнее время, что совсем не ходил смотреть." timeout 60.0
        assert "Чёрт. Я так занят репетициями в последнее время, что совсем не ходил смотреть."
    testcase d_0631:
        description "chapters/5/script-ch5_5.rpy:830 М-мне нужно сообщить Луизе об этом…."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "М-мне нужно сообщить Луизе об этом…." timeout 60.0
        assert "М-мне нужно сообщить Луизе об этом…."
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
        advance until "…Ах, не надо было так сразу выдавать. Я хотела ещё понаблюдать, как мой дорогой волнуется…." timeout 60.0
        assert "…Ах, не надо было так сразу выдавать. Я хотела ещё понаблюдать, как мой дорогой волнуется…."
    testcase d_0635:
        description "chapters/5/script-ch5_5.rpy:856 Кирхе. Если так — лучше бы просто сказала."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Кирхе. Если так — лучше бы просто сказала." timeout 60.0
        assert "Кирхе. Если так — лучше бы просто сказала."
    testcase d_0636:
        description "chapters/5/script-ch5_5.rpy:861 Ну, ты же знаешь Луизу: взялась — и только в"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Ну, ты же знаешь Луизу: взялась — и только вперёд, верно?" timeout 60.0
        assert "Ну, ты же знаешь Луизу: взялась — и только вперёд, верно?"
    testcase d_0637:
        description "chapters/5/script-ch5_5.rpy:864 К тому же, кажется, ей трудно просить других"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "К тому же, кажется, ей трудно просить других о помощи, поэтому мы промолчали." timeout 60.0
        assert "К тому же, кажется, ей трудно просить других о помощи, поэтому мы промолчали."
    testcase d_0638:
        description "chapters/5/script-ch5_5.rpy:869 Просто стеснение прикрываешь."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Просто стеснение прикрываешь." timeout 60.0
        assert "Просто стеснение прикрываешь."
    testcase d_0639:
        description "chapters/5/script-ch5_5.rpy:876 Э-Это не так!"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Э-Это не так!" timeout 60.0
        assert "Э-Это не так!"
    testcase d_0640:
        description "chapters/5/script-ch5_5.rpy:882 Кирхе, спасибо. Скажу за Луизу."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Кирхе, спасибо. Скажу за Луизу." timeout 60.0
        assert "Кирхе, спасибо. Скажу за Луизу."
    testcase d_0641:
        description "chapters/5/script-ch5_5.rpy:887 Уж ты, мой дорогой."
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "Уж ты, мой дорогой." timeout 60.0
        assert "Уж ты, мой дорогой."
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
