# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 4.
testsuite qa_i18n_dialog_russian_ch4:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/4/script-ch4_1.rpy:39 Не просто так я собрал вас всех с самого утр"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Не просто так я собрал вас всех с самого утра." timeout 60.0
        assert "Не просто так я собрал вас всех с самого утра."
    testcase d_0001:
        description "chapters/4/script-ch4_1.rpy:42 Я хотел бы попросить мадемуазель Вальер объя"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Я хотел бы попросить мадемуазель Вальер объяснить, как вышло, что она без разрешения поселила в академии одну девушку." timeout 60.0
        assert "Я хотел бы попросить мадемуазель Вальер объяснить, как вышло, что она без разрешения поселила в академии одну девушку."
    testcase d_0002:
        description "chapters/4/script-ch4_1.rpy:48 Прежде чем я стану объясняться, позвольте мн"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Прежде чем я стану объясняться, позвольте мне сказать. Эта девушка — Харуна — не причинила академии никакого вреда." timeout 60.0
        assert "Прежде чем я стану объясняться, позвольте мне сказать. Эта девушка — Харуна — не причинила академии никакого вреда."
    testcase d_0003:
        description "chapters/4/script-ch4_1.rpy:51 Вред причинила я. Если наказывать — накажите"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Вред причинила я. Если наказывать — накажите только меня." timeout 60.0
        assert "Вред причинила я. Если наказывать — накажите только меня."
    testcase d_0004:
        description "chapters/4/script-ch4_1.rpy:54 Не то чтобы я предлагала сделку, но я надеюс"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Не то чтобы я предлагала сделку, но я надеюсь на мягкое обращение с Харуной." timeout 60.0
        assert "Не то чтобы я предлагала сделку, но я надеюсь на мягкое обращение с Харуной."
    testcase d_0005:
        description "chapters/4/script-ch4_1.rpy:60 Луиза…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Луиза…" timeout 60.0
        assert "Луиза…"
    testcase d_0006:
        description "chapters/4/script-ch4_1.rpy:63 Луиза…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Луиза…" timeout 60.0
        assert "Луиза…"
    testcase d_0007:
        description "chapters/4/script-ch4_1.rpy:69 Мадемуазель Вальер. Я хорошо понимаю ваши чу"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Мадемуазель Вальер. Я хорошо понимаю ваши чувства." timeout 60.0
        assert "Мадемуазель Вальер. Я хорошо понимаю ваши чувства."
    testcase d_0008:
        description "chapters/4/script-ch4_1.rpy:72 Но в академии есть правила. Академическая жи"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Но в академии есть правила. Академическая жизнь — это следование этим правилам…" timeout 60.0
        assert "Но в академии есть правила. Академическая жизнь — это следование этим правилам…"
    testcase d_0009:
        description "chapters/4/script-ch4_1.rpy:78 Профессор Кольбер, прошу вас, оставьте это."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Профессор Кольбер, прошу вас, оставьте это." timeout 60.0
        assert "Профессор Кольбер, прошу вас, оставьте это."
    testcase d_0010:
        description "chapters/4/script-ch4_1.rpy:81 И мадемуазель Вальер, и все остальные не нар"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "И мадемуазель Вальер, и все остальные не нарушили правила нарочно." timeout 60.0
        assert "И мадемуазель Вальер, и все остальные не нарушили правила нарочно."
    testcase d_0011:
        description "chapters/4/script-ch4_1.rpy:84 У них были причины. Это очевидно."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "У них были причины. Это очевидно." timeout 60.0
        assert "У них были причины. Это очевидно."
    testcase d_0012:
        description "chapters/4/script-ch4_1.rpy:90 Нет, но, ректор…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Нет, но, ректор…" timeout 60.0
        assert "Нет, но, ректор…"
    testcase d_0013:
        description "chapters/4/script-ch4_1.rpy:96 Э-э, а вы, молодая леди. Можно узнать ваше и"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Э-э, а вы, молодая леди. Можно узнать ваше имя ещё раз?" timeout 60.0
        assert "Э-э, а вы, молодая леди. Можно узнать ваше имя ещё раз?"
    testcase d_0014:
        description "chapters/4/script-ch4_1.rpy:102 Да… С удовольствием познакомиться. Я — Такан"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Да… С удовольствием познакомиться. Я — Таканаги Харуна." timeout 60.0
        assert "Да… С удовольствием познакомиться. Я — Таканаги Харуна."
    testcase d_0015:
        description "chapters/4/script-ch4_1.rpy:108 Таканаги Харуна… Могу я называть вас мадемуа"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Таканаги Харуна… Могу я называть вас мадемуазель Харуна?" timeout 60.0
        assert "Таканаги Харуна… Могу я называть вас мадемуазель Харуна?"
    testcase d_0016:
        description "chapters/4/script-ch4_1.rpy:114 Нет, я… Зовите меня просто Харуна. «Мадемуаз"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Нет, я… Зовите меня просто Харуна. «Мадемуазель Харуна» — это… я не такого положения…" timeout 60.0
        assert "Нет, я… Зовите меня просто Харуна. «Мадемуазель Харуна» — это… я не такого положения…"
    testcase d_0017:
        description "chapters/4/script-ch4_1.rpy:117 …Понятно. Тогда я буду звать вас так… Кхм."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "…Понятно. Тогда я буду звать вас так… Кхм." timeout 60.0
        assert "…Понятно. Тогда я буду звать вас так… Кхм."
    testcase d_0018:
        description "chapters/4/script-ch4_1.rpy:120 Как сказала мадемуазель Вальер, Харуна пришл"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Как сказала мадемуазель Вальер, Харуна пришла из другого мира… так ли это?" timeout 60.0
        assert "Как сказала мадемуазель Вальер, Харуна пришла из другого мира… так ли это?"
    testcase d_0019:
        description "chapters/4/script-ch4_1.rpy:126 Да… Мир, в котором я жила, — другой мир, не "
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Да… Мир, в котором я жила, — другой мир, не этот." timeout 60.0
        assert "Да… Мир, в котором я жила, — другой мир, не этот."
    testcase d_0020:
        description "chapters/4/script-ch4_1.rpy:129 О-о… Как любопытно."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "О-о… Как любопытно." timeout 60.0
        assert "О-о… Как любопытно."
    testcase d_0021:
        description "chapters/4/script-ch4_1.rpy:135 Харуна была моей одноклассницей. Она была ст"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Харуна была моей одноклассницей. Она была старостой в той школе, где я учился." timeout 60.0
        assert "Харуна была моей одноклассницей. Она была старостой в той школе, где я учился."
    testcase d_0022:
        description "chapters/4/script-ch4_1.rpy:138 Одноклассницей, говоришь?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Одноклассницей, говоришь?" timeout 60.0
        assert "Одноклассницей, говоришь?"
    testcase d_0023:
        description "chapters/4/script-ch4_1.rpy:141 Да. Так что я её знал, или, вернее, мы были "
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Да. Так что я её знал, или, вернее, мы были знакомы…" timeout 60.0
        assert "Да. Так что я её знал, или, вернее, мы были знакомы…"
    testcase d_0024:
        description "chapters/4/script-ch4_1.rpy:144 И я попросил Луизу, и она разрешила мне здес"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "И я попросил Луизу, и она разрешила мне здесь жить." timeout 60.0
        assert "И я попросил Луизу, и она разрешила мне здесь жить."
    testcase d_0025:
        description "chapters/4/script-ch4_1.rpy:150 Что? Из того же мира, что и ты, Сайто?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Что? Из того же мира, что и ты, Сайто?" timeout 60.0
        assert "Что? Из того же мира, что и ты, Сайто?"
    testcase d_0026:
        description "chapters/4/script-ch4_1.rpy:156 Тогда, возможно, Харуна — тоже фамильяр, при"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Тогда, возможно, Харуна — тоже фамильяр, призванный в этот мир." timeout 60.0
        assert "Тогда, возможно, Харуна — тоже фамильяр, призванный в этот мир."
    testcase d_0027:
        description "chapters/4/script-ch4_1.rpy:162 Фамильяр!?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Фамильяр!?" timeout 60.0
        assert "Фамильяр!?"
    testcase d_0028:
        description "chapters/4/script-ch4_1.rpy:168 Ну, в твоём случае тоже не было прецедента, "
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Ну, в твоём случае тоже не было прецедента, Сайто, так что я не могу сказать точно…" timeout 60.0
        assert "Ну, в твоём случае тоже не было прецедента, Сайто, так что я не могу сказать точно…"
    testcase d_0029:
        description "chapters/4/script-ch4_1.rpy:174 Мы не знаем, является ли причиной того, что "
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Мы не знаем, является ли причиной того, что люди и вещи из других миров попадают сюда, природное явление или нечто искусственное." timeout 60.0
        assert "Мы не знаем, является ли причиной того, что люди и вещи из других миров попадают сюда, природное явление или нечто искусственное."
    testcase d_0030:
        description "chapters/4/script-ch4_1.rpy:177 К слову, твой случай, Сайто, — это, несомнен"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "К слову, твой случай, Сайто, — это, несомненно, магия призыва мадемуазель Вальер." timeout 60.0
        assert "К слову, твой случай, Сайто, — это, несомненно, магия призыва мадемуазель Вальер."
    testcase d_0031:
        description "chapters/4/script-ch4_1.rpy:183 Тогда, Харуна. Можешь ли ты объяснить, как т"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Тогда, Харуна. Можешь ли ты объяснить, как ты попала в этот мир?" timeout 60.0
        assert "Тогда, Харуна. Можешь ли ты объяснить, как ты попала в этот мир?"
    testcase d_0032:
        description "chapters/4/script-ch4_1.rpy:189 Нет… Я шла домой из школы, и вдруг стало осл"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Нет… Я шла домой из школы, и вдруг стало ослепительно ярко, а потом я уже была здесь. Так что подробностей я не знаю." timeout 60.0
        assert "Нет… Я шла домой из школы, и вдруг стало ослепительно ярко, а потом я уже была здесь. Так что подробностей я не знаю."
    testcase d_0033:
        description "chapters/4/script-ch4_1.rpy:195 После этого меня хватали незнакомцы, я убега"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "После этого меня хватали незнакомцы, я убегала…" timeout 60.0
        assert "После этого меня хватали незнакомцы, я убегала…"
    testcase d_0034:
        description "chapters/4/script-ch4_1.rpy:201 И когда я уже не знала, что будет дальше, Хи"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "И когда я уже не знала, что будет дальше, Хирага-кун, Луиза и Сиеста спасли меня." timeout 60.0
        assert "И когда я уже не знала, что будет дальше, Хирага-кун, Луиза и Сиеста спасли меня."
    testcase d_0035:
        description "chapters/4/script-ch4_1.rpy:204 О-о… Как загадочно. Что же привело вас обоих"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "О-о… Как загадочно. Что же привело вас обоих в этот мир?" timeout 60.0
        assert "О-о… Как загадочно. Что же привело вас обоих в этот мир?"
    testcase d_0036:
        description "chapters/4/script-ch4_1.rpy:210 Что касается знака — как подтвердить Договор"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Что касается знака — как подтвердить Договор с подручным?.. Старый Осман." timeout 60.0
        assert "Что касается знака — как подтвердить Договор с подручным?.. Старый Осман."
    testcase d_0037:
        description "chapters/4/script-ch4_1.rpy:216 …Мм? Кон-тракт Сер-вант? Что это, Хирага-кун"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "…Мм? Кон-тракт Сер-вант? Что это, Хирага-кун?" timeout 60.0
        assert "…Мм? Кон-тракт Сер-вант? Что это, Хирага-кун?"
    testcase d_0038:
        description "chapters/4/script-ch4_1.rpy:222 Ну… Это…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Ну… Это…" timeout 60.0
        assert "Ну… Это…"
    testcase d_0039:
        description "chapters/4/script-ch4_1.rpy:228 Контракт — это договор. Сервант — это фамиль"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Контракт — это договор. Сервант — это фамильяр." timeout 60.0
        assert "Контракт — это договор. Сервант — это фамильяр."
    testcase d_0040:
        description "chapters/4/script-ch4_1.rpy:234 Именно. Контракт Сервант — это договор, кото"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Именно. Контракт Сервант — это договор, которым маг признаёт фамильяра." timeout 60.0
        assert "Именно. Контракт Сервант — это договор, которым маг признаёт фамильяра."
    testcase d_0041:
        description "chapters/4/script-ch4_1.rpy:240 Не то чтобы я сомневаюсь…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Не то чтобы я сомневаюсь…" timeout 60.0
        assert "Не то чтобы я сомневаюсь…"
    testcase d_0042:
        description "chapters/4/script-ch4_1.rpy:246 Но если Харуна заключила договор, где-то на "
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Но если Харуна заключила договор, где-то на ней должен появиться знак." timeout 60.0
        assert "Но если Харуна заключила договор, где-то на ней должен появиться знак."
    testcase d_0043:
        description "chapters/4/script-ch4_1.rpy:249 Я хочу это проверить. Вы согласны помочь?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Я хочу это проверить. Вы согласны помочь?" timeout 60.0
        assert "Я хочу это проверить. Вы согласны помочь?"
    testcase d_0044:
        description "chapters/4/script-ch4_1.rpy:254 Знак?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Знак?" timeout 60.0
        assert "Знак?"
    testcase d_0045:
        description "chapters/4/script-ch4_1.rpy:260 Харуна. Думаю, она говорит о знаке на моей л"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Харуна. Думаю, она говорит о знаке на моей левой руке." timeout 60.0
        assert "Харуна. Думаю, она говорит о знаке на моей левой руке."
    testcase d_0046:
        description "chapters/4/script-ch4_1.rpy:266 А, правда… Я не заметила."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "А, правда… Я не заметила." timeout 60.0
        assert "А, правда… Я не заметила."
    testcase d_0047:
        description "chapters/4/script-ch4_1.rpy:272 Знак — это доказательство договора с подручн"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Знак — это доказательство договора с подручным." timeout 60.0
        assert "Знак — это доказательство договора с подручным."
    testcase d_0048:
        description "chapters/4/script-ch4_1.rpy:275 Знак, выгравированный на тыльной стороне тво"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Знак, выгравированный на тыльной стороне твоей левой руки, Сайто, — доказательство договора, заключённого с мадемуазель Вальер." timeout 60.0
        assert "Знак, выгравированный на тыльной стороне твоей левой руки, Сайто, — доказательство договора, заключённого с мадемуазель Вальер."
    testcase d_0049:
        description "chapters/4/script-ch4_1.rpy:281 Ты клянёшься Пентагону, владыке пяти сил. Да"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Ты клянёшься Пентагону, владыке пяти сил. Даруй благословение сему существу и сделай его моим подручным… Ну, вроде того." timeout 60.0
        assert "Ты клянёшься Пентагону, владыке пяти сил. Даруй благословение сему существу и сделай его моим подручным… Ну, вроде того."
    testcase d_0050:
        description "chapters/4/script-ch4_1.rpy:287 И затем ты даруешь фамильяру поцелуй клятвы…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "И затем ты даруешь фамильяру поцелуй клятвы…" timeout 60.0
        assert "И затем ты даруешь фамильяру поцелуй клятвы…"
    testcase d_0051:
        description "chapters/4/script-ch4_1.rpy:293 П-поцелуй!?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "П-поцелуй!?" timeout 60.0
        assert "П-поцелуй!?"
    testcase d_0052:
        description "chapters/4/script-ch4_1.rpy:299 Тьфу… Заткнись, Гиш!! Тебе обязательно вспом"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Тьфу… Заткнись, Гиш!! Тебе обязательно вспомнить эту чушь!!" timeout 60.0
        assert "Тьфу… Заткнись, Гиш!! Тебе обязательно вспомнить эту чушь!!"
    testcase d_0053:
        description "chapters/4/script-ch4_1.rpy:305 Что значит «эта чушь»!!"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Что значит «эта чушь»!!" timeout 60.0
        assert "Что значит «эта чушь»!!"
    testcase d_0054:
        description "chapters/4/script-ch4_1.rpy:308 Ничего это не значит!!"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Ничего это не значит!!" timeout 60.0
        assert "Ничего это не значит!!"
    testcase d_0055:
        description "chapters/4/script-ch4_1.rpy:314 Я-я никого не целовала!! И вообще… выходит, "
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Я-я никого не целовала!! И вообще… выходит, Хирага-кун… что-что!?" timeout 60.0
        assert "Я-я никого не целовала!! И вообще… выходит, Хирага-кун… что-что!?"
    testcase d_0056:
        description "chapters/4/script-ch4_1.rpy:320 А, нет, это, ну…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "А, нет, это, ну…" timeout 60.0
        assert "А, нет, это, ну…"
    testcase d_0057:
        description "chapters/4/script-ch4_1.rpy:340 Это был несчастный случай. Так было нужно дл"
        $ qa_reset_state()
        run Jump("ch4_1_220")
        advance until "Это был несчастный случай. Так было нужно для ритуала фамильяра." timeout 60.0
        assert "Это был несчастный случай. Так было нужно для ритуала фамильяра."
    testcase d_0058:
        description "chapters/4/script-ch4_1.rpy:346 В-верно. Я поцеловала тебя только потому, чт"
        $ qa_reset_state()
        run Jump("ch4_1_220")
        advance until "В-верно. Я поцеловала тебя только потому, что ритуал этого требовал. Ничего больше." timeout 60.0
        assert "В-верно. Я поцеловала тебя только потому, что ритуал этого требовал. Ничего больше."
    testcase d_0059:
        description "chapters/4/script-ch4_1.rpy:361 Это Луиза сама пожелала…"
        $ qa_reset_state()
        run Jump("ch4_1_221")
        advance until "Это Луиза сама пожелала…" timeout 60.0
        assert "Это Луиза сама пожелала…"
    testcase d_0060:
        description "chapters/4/script-ch4_1.rpy:367 Д-дурак. Это же, очевидно, было для ритуала,"
        $ qa_reset_state()
        run Jump("ch4_1_221")
        advance until "Д-дурак. Это же, очевидно, было для ритуала, не так ли? Ничего больше." timeout 60.0
        assert "Д-дурак. Это же, очевидно, было для ритуала, не так ли? Ничего больше."
    testcase d_0061:
        description "chapters/4/script-ch4_1.rpy:373 И где ещё найдёшь человека, который потребуе"
        $ qa_reset_state()
        run Jump("ch4_1_221")
        advance until "И где ещё найдёшь человека, который потребует поцелуя у неожиданно появившегося простолюдина." timeout 60.0
        assert "И где ещё найдёшь человека, который потребует поцелуя у неожиданно появившегося простолюдина."
    testcase d_0062:
        description "chapters/4/script-ch4_1.rpy:384 С-собственно, это был я…"
        $ qa_reset_state()
        run Jump("ch4_1_222")
        advance until "С-собственно, это был я…" timeout 60.0
        assert "С-собственно, это был я…"
    testcase d_0063:
        description "chapters/4/script-ch4_1.rpy:388 Э-э!"
        $ qa_reset_state()
        run Jump("ch4_1_222")
        advance until "Э-э!" timeout 60.0
        assert "Э-э!"
    testcase d_0064:
        description "chapters/4/script-ch4_1.rpy:397 Д-дурак, что ты такое говоришь. Это же, очев"
        $ qa_reset_state()
        run Jump("ch4_1_222")
        advance until "Д-дурак, что ты такое говоришь. Это же, очевидно, было для ритуала, не так ли? Ничего больше." timeout 60.0
        assert "Д-дурак, что ты такое говоришь. Это же, очевидно, было для ритуала, не так ли? Ничего больше."
    testcase d_0065:
        description "chapters/4/script-ch4_1.rpy:412 Т-так вот оно что…"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Т-так вот оно что…" timeout 60.0
        assert "Т-так вот оно что…"
    testcase d_0066:
        description "chapters/4/script-ch4_1.rpy:418 Именно. Это был акт, совершённый в священном"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Именно. Это был акт, совершённый в священном ритуале. Успокойся, Харуна." timeout 60.0
        assert "Именно. Это был акт, совершённый в священном ритуале. Успокойся, Харуна."
    testcase d_0067:
        description "chapters/4/script-ch4_1.rpy:421 Простите."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Простите." timeout 60.0
        assert "Простите."
    testcase d_0068:
        description "chapters/4/script-ch4_1.rpy:427 Итак, профессор Кольбер."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Итак, профессор Кольбер." timeout 60.0
        assert "Итак, профессор Кольбер."
    testcase d_0069:
        description "chapters/4/script-ch4_1.rpy:430 Думаю, необходимо проверить, есть ли на Хару"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Думаю, необходимо проверить, есть ли на Харуне знак, верно?" timeout 60.0
        assert "Думаю, необходимо проверить, есть ли на Харуне знак, верно?"
    testcase d_0070:
        description "chapters/4/script-ch4_1.rpy:436 …Действительно, это так."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "…Действительно, это так." timeout 60.0
        assert "…Действительно, это так."
    testcase d_0071:
        description "chapters/4/script-ch4_1.rpy:445 Пришла ли она из другого мира как фамильяр, "
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Пришла ли она из другого мира как фамильяр, или просто случайно забрела в этот мир." timeout 60.0
        assert "Пришла ли она из другого мира как фамильяр, или просто случайно забрела в этот мир."
    testcase d_0072:
        description "chapters/4/script-ch4_1.rpy:448 Разница велика, и это важнее всего."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Разница велика, и это важнее всего." timeout 60.0
        assert "Разница велика, и это важнее всего."
    testcase d_0073:
        description "chapters/4/script-ch4_1.rpy:454 Проверка знака…?"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Проверка знака…?" timeout 60.0
        assert "Проверка знака…?"
    testcase d_0074:
        description "chapters/4/script-ch4_1.rpy:460 Если знак ещё не проверен, я мог бы осмотрет"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Если знак ещё не проверен, я мог бы осмотреть её сам…" timeout 60.0
        assert "Если знак ещё не проверен, я мог бы осмотреть её сам…"
    testcase d_0075:
        description "chapters/4/script-ch4_1.rpy:466 Кхм."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Кхм." timeout 60.0
        assert "Кхм."
    testcase d_0076:
        description "chapters/4/script-ch4_1.rpy:472 Нет-нет, это была шутка. Мы поручим это одно"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Нет-нет, это была шутка. Мы поручим это одной из женщин-преподавателей." timeout 60.0
        assert "Нет-нет, это была шутка. Мы поручим это одной из женщин-преподавателей."
    testcase d_0077:
        description "chapters/4/script-ch4_1.rpy:478 Слушайте, Старый Осман. Когда я ухаживала за"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Слушайте, Старый Осман. Когда я ухаживала за Таканаги Харуной…" timeout 60.0
        assert "Слушайте, Старый Осман. Когда я ухаживала за Таканаги Харуной…"
    testcase d_0078:
        description "chapters/4/script-ch4_1.rpy:484 Я осматривала её тело, но никакого такого зн"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Я осматривала её тело, но никакого такого знака не обнаружила." timeout 60.0
        assert "Я осматривала её тело, но никакого такого знака не обнаружила."
    testcase d_0079:
        description "chapters/4/script-ch4_1.rpy:490 Понятно, мадемуазель Монморанси. Вы не ошиба"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Понятно, мадемуазель Монморанси. Вы не ошибаетесь?" timeout 60.0
        assert "Понятно, мадемуазель Монморанси. Вы не ошибаетесь?"
    testcase d_0080:
        description "chapters/4/script-ch4_1.rpy:496 …Да. Я не ошибаюсь, профессор Кольбер."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "…Да. Я не ошибаюсь, профессор Кольбер." timeout 60.0
        assert "…Да. Я не ошибаюсь, профессор Кольбер."
    testcase d_0081:
        description "chapters/4/script-ch4_1.rpy:502 Хм, вот как."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Хм, вот как." timeout 60.0
        assert "Хм, вот как."
    testcase d_0082:
        description "chapters/4/script-ch4_1.rpy:505 …Мм. Ладно. Я поверю мадемуазель Монморанси."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "…Мм. Ладно. Я поверю мадемуазель Монморанси." timeout 60.0
        assert "…Мм. Ладно. Я поверю мадемуазель Монморанси."
    testcase d_0083:
        description "chapters/4/script-ch4_1.rpy:517 ………………"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "………………" timeout 60.0
        assert "………………"
    testcase d_0084:
        description "chapters/4/script-ch4_1.rpy:526 Тогда объявляю заседание закрытым. Отныне ка"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Тогда объявляю заседание закрытым. Отныне каждый из вас должен помнить и действовать так, чтобы не опозорить имя дворянства." timeout 60.0
        assert "Тогда объявляю заседание закрытым. Отныне каждый из вас должен помнить и действовать так, чтобы не опозорить имя дворянства."
    testcase d_0085:
        description "chapters/4/script-ch4_1.rpy:529 Особенно ты, мадемуазель Вальер. И ты, мадем"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Особенно ты, мадемуазель Вальер. И ты, мадемуазель Цербст. Обе будьте особенно осторожны." timeout 60.0
        assert "Особенно ты, мадемуазель Вальер. И ты, мадемуазель Цербст. Обе будьте особенно осторожны."
    testcase d_0086:
        description "chapters/4/script-ch4_1.rpy:535 Да."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0087:
        description "chapters/4/script-ch4_1.rpy:541 Договорились."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0088:
        description "chapters/4/script-ch4_1.rpy:547 К тому же судьбу Харуны мы обсудим внутри ак"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "К тому же судьбу Харуны мы обсудим внутри академии. Воздержитесь от опрометчивых действий." timeout 60.0
        assert "К тому же судьбу Харуны мы обсудим внутри академии. Воздержитесь от опрометчивых действий."
    testcase d_0089:
        description "chapters/4/script-ch4_1.rpy:553 Хорошо… Простите."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Хорошо… Простите." timeout 60.0
        assert "Хорошо… Простите."
    testcase d_0090:
        description "chapters/4/script-ch4_1.rpy:559 Хо-хо-хо, не надо так бояться. Я не причиню "
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Хо-хо-хо, не надо так бояться. Я не причиню тебе зла. Можешь не волноваться." timeout 60.0
        assert "Хо-хо-хо, не надо так бояться. Я не причиню тебе зла. Можешь не волноваться."
    testcase d_0091:
        description "chapters/4/script-ch4_1.rpy:565 Спасибо, ректор."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Спасибо, ректор." timeout 60.0
        assert "Спасибо, ректор."
    testcase d_0092:
        description "chapters/4/script-ch4_1.rpy:571 До тех пор, пока мы не свяжемся с вами, Хару"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "До тех пор, пока мы не свяжемся с вами, Харуна остаётся на попечении мадемуазель Вальер." timeout 60.0
        assert "До тех пор, пока мы не свяжемся с вами, Харуна остаётся на попечении мадемуазель Вальер."
    testcase d_0093:
        description "chapters/4/script-ch4_1.rpy:577 Договорились."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0094:
        description "chapters/4/script-ch4_1.rpy:583 Всё будет хорошо, Харуна. Мы с тобой."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Всё будет хорошо, Харуна. Мы с тобой." timeout 60.0
        assert "Всё будет хорошо, Харуна. Мы с тобой."
    testcase d_0095:
        description "chapters/4/script-ch4_1.rpy:589 Мм, спасибо. Хирага-кун."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Мм, спасибо. Хирага-кун." timeout 60.0
        assert "Мм, спасибо. Хирага-кун."
    testcase d_0096:
        description "chapters/4/script-ch4_1.rpy:595 А-а где же благодарность мне!"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "А-а где же благодарность мне!" timeout 60.0
        assert "А-а где же благодарность мне!"
    testcase d_0097:
        description "chapters/4/script-ch4_1.rpy:601 Ну, Луиза — приятно познакомиться и с тобой,"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Ну, Луиза — приятно познакомиться и с тобой, по-настоящему." timeout 60.0
        assert "Ну, Луиза — приятно познакомиться и с тобой, по-настоящему."
    testcase d_0098:
        description "chapters/4/script-ch4_1.rpy:607 П-приятно познакомиться, Харуна."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "П-приятно познакомиться, Харуна." timeout 60.0
        assert "П-приятно познакомиться, Харуна."
    testcase d_0099:
        description "chapters/4/script-ch4_1.rpy:613 Ну, вот и полегчало, не так ли?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Ну, вот и полегчало, не так ли?" timeout 60.0
        assert "Ну, вот и полегчало, не так ли?"
    testcase d_0100:
        description "chapters/4/script-ch4_1.rpy:616 …"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0101:
        description "chapters/4/script-ch4_1.rpy:622 На этом заседание закрыто… Хотел бы я так ск"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "На этом заседание закрыто… Хотел бы я так сказать, но…" timeout 60.0
        assert "На этом заседание закрыто… Хотел бы я так сказать, но…"
    testcase d_0102:
        description "chapters/4/script-ch4_1.rpy:625 Мадемуазель Вальер, Сайто, Харуна. Не могли "
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Мадемуазель Вальер, Сайто, Харуна. Не могли бы остаться втроём?" timeout 60.0
        assert "Мадемуазель Вальер, Сайто, Харуна. Не могли бы остаться втроём?"
    testcase d_0103:
        description "chapters/4/script-ch4_1.rpy:631 Нас троих…?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Нас троих…?" timeout 60.0
        assert "Нас троих…?"
    testcase d_0104:
        description "chapters/4/script-ch4_1.rpy:634 Будьте добры."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Будьте добры." timeout 60.0
        assert "Будьте добры."
    testcase d_0105:
        description "chapters/4/script-ch4_1.rpy:640 Ну, тогда я пойду первой."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Ну, тогда я пойду первой." timeout 60.0
        assert "Ну, тогда я пойду первой."
    testcase d_0106:
        description "chapters/4/script-ch4_1.rpy:646 Прошу прощения."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Прошу прощения." timeout 60.0
        assert "Прошу прощения."
    testcase d_0107:
        description "chapters/4/script-ch4_1.rpy:652 Уже ухожу."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Уже ухожу." timeout 60.0
        assert "Уже ухожу."
    testcase d_0108:
        description "chapters/4/script-ch4_1.rpy:658 Профессор Кольбер. Закроешь дверь?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Профессор Кольбер. Закроешь дверь?" timeout 60.0
        assert "Профессор Кольбер. Закроешь дверь?"
    testcase d_0109:
        description "chapters/4/script-ch4_1.rpy:664 Д-да."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Д-да." timeout 60.0
        assert "Д-да."
    testcase d_0110:
        description "chapters/4/script-ch4_1.rpy:670 Вот в чём дело."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Вот в чём дело." timeout 60.0
        assert "Вот в чём дело."
    testcase d_0111:
        description "chapters/4/script-ch4_1.rpy:673 Её Величество Королева повелела отправить ма"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Её Величество Королева повелела отправить мадемуазель Вальер и её фамильяра в королевский дворец." timeout 60.0
        assert "Её Величество Королева повелела отправить мадемуазель Вальер и её фамильяра в королевский дворец."
    testcase d_0112:
        description "chapters/4/script-ch4_1.rpy:679 Её Величество — меня и Сайто?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Её Величество — меня и Сайто?" timeout 60.0
        assert "Её Величество — меня и Сайто?"
    testcase d_0113:
        description "chapters/4/script-ch4_1.rpy:685 Принцесса?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Принцесса?" timeout 60.0
        assert "Принцесса?"
    testcase d_0114:
        description "chapters/4/script-ch4_1.rpy:691 Королева?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Королева?" timeout 60.0
        assert "Королева?"
    testcase d_0115:
        description "chapters/4/script-ch4_1.rpy:697 Неужели… Слухи о Харуне дошли до дворца?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Неужели… Слухи о Харуне дошли до дворца?" timeout 60.0
        assert "Неужели… Слухи о Харуне дошли до дворца?"
    testcase d_0116:
        description "chapters/4/script-ch4_1.rpy:700 Кто знает — подробностей я тоже не знаю."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Кто знает — подробностей я тоже не знаю." timeout 60.0
        assert "Кто знает — подробностей я тоже не знаю."
    testcase d_0117:
        description "chapters/4/script-ch4_1.rpy:703 Но я подумал, что это хорошая возможность со"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Но я подумал, что это хорошая возможность сообщить, что прибыли люди из другого мира, и уже доложил Её Величеству." timeout 60.0
        assert "Но я подумал, что это хорошая возможность сообщить, что прибыли люди из другого мира, и уже доложил Её Величеству."
    testcase d_0118:
        description "chapters/4/script-ch4_1.rpy:706 Заодно — простите за назойливость — не могу "
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Заодно — простите за назойливость — не могу ли я попросить представить Харуну Её Величеству?" timeout 60.0
        assert "Заодно — простите за назойливость — не могу ли я попросить представить Харуну Её Величеству?"
    testcase d_0119:
        description "chapters/4/script-ch4_1.rpy:712 Договорились."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0120:
        description "chapters/4/script-ch4_1.rpy:718 Хорошо."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Хорошо." timeout 60.0
        assert "Хорошо."
    testcase d_0121:
        description "chapters/4/script-ch4_1.rpy:724 Чем раньше вы отправитесь, тем лучше. Я уже "
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Чем раньше вы отправитесь, тем лучше. Я уже выставил экипаж перед академией. Отправляйтесь, как только соберётесь." timeout 60.0
        assert "Чем раньше вы отправитесь, тем лучше. Я уже выставил экипаж перед академией. Отправляйтесь, как только соберётесь."
    testcase d_0122:
        description "chapters/4/script-ch4_1.rpy:727 Да, поняла."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Да, поняла." timeout 60.0
        assert "Да, поняла."
    testcase d_0123:
        description "chapters/4/script-ch4_1.rpy:733 Тогда, мадемуазель Вальер. Смотрите, чтобы п"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Тогда, мадемуазель Вальер. Смотрите, чтобы перед Её Величеством не оплошать." timeout 60.0
        assert "Тогда, мадемуазель Вальер. Смотрите, чтобы перед Её Величеством не оплошать."
    testcase d_0124:
        description "chapters/4/script-ch4_1.rpy:736 Да, профессор Кольбер. Мне понятно."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Да, профессор Кольбер. Мне понятно." timeout 60.0
        assert "Да, профессор Кольбер. Мне понятно."
    testcase d_0125:
        description "chapters/4/script-ch4_1.rpy:739 Тогда я вернусь в комнату и соберу вещи для "
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Тогда я вернусь в комнату и соберу вещи для поездки. Прошу прощения." timeout 60.0
        assert "Тогда я вернусь в комнату и соберу вещи для поездки. Прошу прощения."
    testcase d_0126:
        description "chapters/4/script-ch4_2.rpy:28 Как-то тяжело на душе. Вдруг вызвали именно "
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Как-то тяжело на душе. Вдруг вызвали именно меня. Что бы это могло быть?" timeout 60.0
        assert "Как-то тяжело на душе. Вдруг вызвали именно меня. Что бы это могло быть?"
    testcase d_0127:
        description "chapters/4/script-ch4_2.rpy:34 Если даже ректор не знает, может, она хочет "
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Если даже ректор не знает, может, она хочет обсудить что-то личное?" timeout 60.0
        assert "Если даже ректор не знает, может, она хочет обсудить что-то личное?"
    testcase d_0128:
        description "chapters/4/script-ch4_2.rpy:40 Не может быть. Её Высочество не стала бы выз"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Не может быть. Её Высочество не стала бы вызывать меня ради чего-то личного." timeout 60.0
        assert "Не может быть. Её Высочество не стала бы вызывать меня ради чего-то личного."
    testcase d_0129:
        description "chapters/4/script-ch4_2.rpy:46 Э-э… Господа, о чём вообще был тот разговор?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Э-э… Господа, о чём вообще был тот разговор?" timeout 60.0
        assert "Э-э… Господа, о чём вообще был тот разговор?"
    testcase d_0130:
        description "chapters/4/script-ch4_2.rpy:52 А, Луиза, можно рассказать Сиесте то, о чём "
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "А, Луиза, можно рассказать Сиесте то, о чём мы говорили?" timeout 60.0
        assert "А, Луиза, можно рассказать Сиесте то, о чём мы говорили?"
    testcase d_0131:
        description "chapters/4/script-ch4_2.rpy:55 Почему бы и нет? Она всё равно скоро узнает."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Почему бы и нет? Она всё равно скоро узнает." timeout 60.0
        assert "Почему бы и нет? Она всё равно скоро узнает."
    testcase d_0132:
        description "chapters/4/script-ch4_2.rpy:61 Понимаешь, Её Высочество вызвала меня и Луиз"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Понимаешь, Её Высочество вызвала меня и Луизу. И мы отправляемся в Тристанию." timeout 60.0
        assert "Понимаешь, Её Высочество вызвала меня и Луизу. И мы отправляемся в Тристанию."
    testcase d_0133:
        description "chapters/4/script-ch4_2.rpy:67 Что, к Её Величеству королеве!?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Что, к Её Величеству королеве!?" timeout 60.0
        assert "Что, к Её Величеству королеве!?"
    testcase d_0134:
        description "chapters/4/script-ch4_2.rpy:73 Э-эй, слишком громко. Слушай, это секрет, то"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Э-эй, слишком громко. Слушай, это секрет, только между нами." timeout 60.0
        assert "Э-эй, слишком громко. Слушай, это секрет, только между нами."
    testcase d_0135:
        description "chapters/4/script-ch4_2.rpy:79 Да, поняла."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Да, поняла." timeout 60.0
        assert "Да, поняла."
    testcase d_0136:
        description "chapters/4/script-ch4_2.rpy:85 И ещё, ректор попросил представить Харуну Её"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "И ещё, ректор попросил представить Харуну Её Высочеству, так что Харуна едет с нами." timeout 60.0
        assert "И ещё, ректор попросил представить Харуну Её Высочеству, так что Харуна едет с нами."
    testcase d_0137:
        description "chapters/4/script-ch4_2.rpy:91 Вот как…"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0138:
        description "chapters/4/script-ch4_2.rpy:97 Э-э… Луиза-сан."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Э-э… Луиза-сан." timeout 60.0
        assert "Э-э… Луиза-сан."
    testcase d_0139:
        description "chapters/4/script-ch4_2.rpy:103 Что такое, Харуна?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Что такое, Харуна?" timeout 60.0
        assert "Что такое, Харуна?"
    testcase d_0140:
        description "chapters/4/script-ch4_2.rpy:109 Луиза-сан, вы знакомы с Её Величеством корол"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Луиза-сан, вы знакомы с Её Величеством королевой?" timeout 60.0
        assert "Луиза-сан, вы знакомы с Её Величеством королевой?"
    testcase d_0141:
        description "chapters/4/script-ch4_2.rpy:115 Да. В детстве я была у Её Высочества партнёр"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Да. В детстве я была у Её Высочества партнёром по играм." timeout 60.0
        assert "Да. В детстве я была у Её Высочества партнёром по играм."
    testcase d_0142:
        description "chapters/4/script-ch4_2.rpy:121 Иначе говоря, вы с Её Высочеством подруги де"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Иначе говоря, вы с Её Высочеством подруги детства?" timeout 60.0
        assert "Иначе говоря, вы с Её Высочеством подруги детства?"
    testcase d_0143:
        description "chapters/4/script-ch4_2.rpy:127 Ну, выходит, что так. Но не болтай об этом п"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Ну, выходит, что так. Но не болтай об этом попусту." timeout 60.0
        assert "Ну, выходит, что так. Но не болтай об этом попусту."
    testcase d_0144:
        description "chapters/4/script-ch4_2.rpy:130 Её Высочество теперь королева, которая держи"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Её Высочество теперь королева, которая держит на себе целую страну." timeout 60.0
        assert "Её Высочество теперь королева, которая держит на себе целую страну."
    testcase d_0145:
        description "chapters/4/script-ch4_2.rpy:136 Простому дворянину или простолюдину не позво"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Простому дворянину или простолюдину не позволено обращаться к ней так запросто." timeout 60.0
        assert "Простому дворянину или простолюдину не позволено обращаться к ней так запросто."
    testcase d_0146:
        description "chapters/4/script-ch4_2.rpy:142 Но настоящая проблема — зачем нас вызвали."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Но настоящая проблема — зачем нас вызвали." timeout 60.0
        assert "Но настоящая проблема — зачем нас вызвали."
    testcase d_0147:
        description "chapters/4/script-ch4_2.rpy:148 Думаешь, всё-таки из-за Харуны?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Думаешь, всё-таки из-за Харуны?" timeout 60.0
        assert "Думаешь, всё-таки из-за Харуны?"
    testcase d_0148:
        description "chapters/4/script-ch4_2.rpy:154 Ч-что, из-за меня…?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Ч-что, из-за меня…?" timeout 60.0
        assert "Ч-что, из-за меня…?"
    testcase d_0149:
        description "chapters/4/script-ch4_2.rpy:157 Хм, пока не знаю. Но, похоже, распоряжения р"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Хм, пока не знаю. Но, похоже, распоряжения ректора уладят это мирно…" timeout 60.0
        assert "Хм, пока не знаю. Но, похоже, распоряжения ректора уладят это мирно…"
    testcase d_0150:
        description "chapters/4/script-ch4_2.rpy:160 …"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0151:
        description "chapters/4/script-ch4_2.rpy:166 Всё будет хорошо, Харуна. Если что, я тебя з"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Всё будет хорошо, Харуна. Если что, я тебя защищу." timeout 60.0
        assert "Всё будет хорошо, Харуна. Если что, я тебя защищу."
    testcase d_0152:
        description "chapters/4/script-ch4_2.rpy:172 О-хо, как и ожидалось от моего напарника. Ну"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "О-хо, как и ожидалось от моего напарника. Ну и крут же ты." timeout 60.0
        assert "О-хо, как и ожидалось от моего напарника. Ну и крут же ты."
    testcase d_0153:
        description "chapters/4/script-ch4_2.rpy:178 П-погоди. Нельзя устраивать беспорядок в кор"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "П-погоди. Нельзя устраивать беспорядок в королевском дворце." timeout 60.0
        assert "П-погоди. Нельзя устраивать беспорядок в королевском дворце."
    testcase d_0154:
        description "chapters/4/script-ch4_2.rpy:184 Да говорю же, всё будет хорошо. Это был прос"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Да говорю же, всё будет хорошо. Это был просто пример." timeout 60.0
        assert "Да говорю же, всё будет хорошо. Это был просто пример."
    testcase d_0155:
        description "chapters/4/script-ch4_2.rpy:190 Ох уж…"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Ох уж…" timeout 60.0
        assert "Ох уж…"
    testcase d_0156:
        description "chapters/4/script-ch4_2.rpy:196 Э-э… мадемуазель Вальер."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Э-э… мадемуазель Вальер." timeout 60.0
        assert "Э-э… мадемуазель Вальер."
    testcase d_0157:
        description "chapters/4/script-ch4_2.rpy:199 Сиеста, что такое?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Сиеста, что такое?" timeout 60.0
        assert "Сиеста, что такое?"
    testcase d_0158:
        description "chapters/4/script-ch4_2.rpy:205 А что будет со мной?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "А что будет со мной?" timeout 60.0
        assert "А что будет со мной?"
    testcase d_0159:
        description "chapters/4/script-ch4_2.rpy:211 Ах, об этом. Сиеста, я попрошу тебя остаться"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Ах, об этом. Сиеста, я попрошу тебя остаться и присмотреть за комнатой." timeout 60.0
        assert "Ах, об этом. Сиеста, я попрошу тебя остаться и присмотреть за комнатой."
    testcase d_0160:
        description "chapters/4/script-ch4_2.rpy:217 Что!? Значит, мне нельзя поехать?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Что!? Значит, мне нельзя поехать?" timeout 60.0
        assert "Что!? Значит, мне нельзя поехать?"
    testcase d_0161:
        description "chapters/4/script-ch4_2.rpy:223 Нельзя. Те, кого вызвало Её Величество, — эт"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Нельзя. Те, кого вызвало Её Величество, — это я и Сайто. Харуна едет по делам ректора." timeout 60.0
        assert "Нельзя. Те, кого вызвало Её Величество, — это я и Сайто. Харуна едет по делам ректора."
    testcase d_0162:
        description "chapters/4/script-ch4_2.rpy:226 У тебя ведь нет там дел, Сиеста? Мы не можем"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "У тебя ведь нет там дел, Сиеста? Мы не можем раздувать свиту без причины." timeout 60.0
        assert "У тебя ведь нет там дел, Сиеста? Мы не можем раздувать свиту без причины."
    testcase d_0163:
        description "chapters/4/script-ch4_2.rpy:232 Это…"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Это…" timeout 60.0
        assert "Это…"
    testcase d_0164:
        description "chapters/4/script-ch4_2.rpy:238 Может, возьмём хотя бы Сиесту? Ну, чтобы за "
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Может, возьмём хотя бы Сиесту? Ну, чтобы за нами присматривала…" timeout 60.0
        assert "Может, возьмём хотя бы Сиесту? Ну, чтобы за нами присматривала…"
    testcase d_0165:
        description "chapters/4/script-ch4_2.rpy:241 Нет."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_0166:
        description "chapters/4/script-ch4_2.rpy:247 Сайто-сан, спасибо. Но мадемуазель Вальер пр"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Сайто-сан, спасибо. Но мадемуазель Вальер права. Тогда я останусь." timeout 60.0
        assert "Сайто-сан, спасибо. Но мадемуазель Вальер права. Тогда я останусь."
    testcase d_0167:
        description "chapters/4/script-ch4_2.rpy:253 Сиеста…"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Сиеста…" timeout 60.0
        assert "Сиеста…"
    testcase d_0168:
        description "chapters/4/script-ch4_2.rpy:259 Что ж, у меня ведь тоже есть работа. Позволь"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Что ж, у меня ведь тоже есть работа. Позвольте откланяться." timeout 60.0
        assert "Что ж, у меня ведь тоже есть работа. Позвольте откланяться."
    testcase d_0169:
        description "chapters/4/script-ch4_2.rpy:265 Тогда давайте на этом разойдёмся. Собираемся"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Тогда давайте на этом разойдёмся. Собираемся у кареты." timeout 60.0
        assert "Тогда давайте на этом разойдёмся. Собираемся у кареты."
    testcase d_0170:
        description "chapters/4/script-ch4_2.rpy:271 Договорились."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0171:
        description "chapters/4/script-ch4_2.rpy:277 Да."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0172:
        description "chapters/4/script-ch4_2.rpy:282 И что теперь делать…"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "И что теперь делать…" timeout 60.0
        assert "И что теперь делать…"
    testcase d_0173:
        description "chapters/4/script-ch4_2.rpy:327 Эй, чего ты всё разбросала? Пол в одежде."
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "Эй, чего ты всё разбросала? Пол в одежде." timeout 60.0
        assert "Эй, чего ты всё разбросала? Пол в одежде."
    testcase d_0174:
        description "chapters/4/script-ch4_2.rpy:333 Погоди, Сайто! Если у тебя есть время стоять"
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "Погоди, Сайто! Если у тебя есть время стоять и глазеть, помоги!" timeout 60.0
        assert "Погоди, Сайто! Если у тебя есть время стоять и глазеть, помоги!"
    testcase d_0175:
        description "chapters/4/script-ch4_2.rpy:342 Луиза, чем ты только что занималась? Я свои "
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "Луиза, чем ты только что занималась? Я свои сборы давно закончил." timeout 60.0
        assert "Луиза, чем ты только что занималась? Я свои сборы давно закончил."
    testcase d_0176:
        description "chapters/4/script-ch4_2.rpy:348 Девушке нужно много всего, чтобы собраться."
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "Девушке нужно много всего, чтобы собраться." timeout 60.0
        assert "Девушке нужно много всего, чтобы собраться."
    testcase d_0177:
        description "chapters/4/script-ch4_2.rpy:354 К тому же в последнее время я всё оставляла "
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "К тому же в последнее время я всё оставляла на тебя, так что уже не знаю, где что лежит…" timeout 60.0
        assert "К тому же в последнее время я всё оставляла на тебя, так что уже не знаю, где что лежит…"
    testcase d_0178:
        description "chapters/4/script-ch4_2.rpy:356 Вот что получается, когда всё на меня свалив"
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "Вот что получается, когда всё на меня сваливают." timeout 60.0
        assert "Вот что получается, когда всё на меня сваливают."
    testcase d_0179:
        description "chapters/4/script-ch4_2.rpy:378 Ладно, помогу."
        $ qa_reset_state()
        run Jump("ch4_2_l_1343")
        advance until "Ладно, помогу." timeout 60.0
        assert "Ладно, помогу."
    testcase d_0180:
        description "chapters/4/script-ch4_2.rpy:384 Честно?"
        $ qa_reset_state()
        run Jump("ch4_2_l_1343")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0181:
        description "chapters/4/script-ch4_2.rpy:394 Так это никогда не закончится."
        $ qa_reset_state()
        run Jump("ch4_2_l_1343")
        advance until "Так это никогда не закончится." timeout 60.0
        assert "Так это никогда не закончится."
    testcase d_0182:
        description "chapters/4/script-ch4_2.rpy:400 Раз уж у меня хорошее настроение, помогай мо"
        $ qa_reset_state()
        run Jump("ch4_2_l_1343")
        advance until "Раз уж у меня хорошее настроение, помогай молча!" timeout 60.0
        assert "Раз уж у меня хорошее настроение, помогай молча!"
    testcase d_0183:
        description "chapters/4/script-ch4_2.rpy:414 А-а, значит, помогаю я."
        $ qa_reset_state()
        run Jump("ch4_2_l_1344")
        advance until "А-а, значит, помогаю я." timeout 60.0
        assert "А-а, значит, помогаю я."
    testcase d_0184:
        description "chapters/4/script-ch4_2.rpy:420 Это приказ твоей госпожи. Без возражений."
        $ qa_reset_state()
        run Jump("ch4_2_l_1344")
        advance until "Это приказ твоей госпожи. Без возражений." timeout 60.0
        assert "Это приказ твоей госпожи. Без возражений."
    testcase d_0185:
        description "chapters/4/script-ch4_2.rpy:431 Я не против помочь, но… у меня есть одно усл"
        $ qa_reset_state()
        run Jump("ch4_2_l_1345")
        advance until "Я не против помочь, но… у меня есть одно условие." timeout 60.0
        assert "Я не против помочь, но… у меня есть одно условие."
    testcase d_0186:
        description "chapters/4/script-ch4_2.rpy:437 Условие? Ну-ка скажи, на всякий случай."
        $ qa_reset_state()
        run Jump("ch4_2_l_1345")
        advance until "Условие? Ну-ка скажи, на всякий случай." timeout 60.0
        assert "Условие? Ну-ка скажи, на всякий случай."
    testcase d_0187:
        description "chapters/4/script-ch4_2.rpy:443 Хочу, чтобы к ужину добавили одно блюдо… вот"
        $ qa_reset_state()
        run Jump("ch4_2_l_1345")
        advance until "Хочу, чтобы к ужину добавили одно блюдо… вот так. Нельзя?" timeout 60.0
        assert "Хочу, чтобы к ужину добавили одно блюдо… вот так. Нельзя?"
    testcase d_0188:
        description "chapters/4/script-ch4_2.rpy:449 Отказано. Будешь молоть чепуху — вовсе остав"
        $ qa_reset_state()
        run Jump("ch4_2_l_1345")
        advance until "Отказано. Будешь молоть чепуху — вовсе оставлю без ужина!" timeout 60.0
        assert "Отказано. Будешь молоть чепуху — вовсе оставлю без ужина!"
    testcase d_0189:
        description "chapters/4/script-ch4_2.rpy:464 Да-да, понял. Так что осталось?"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Да-да, понял. Так что осталось?" timeout 60.0
        assert "Да-да, понял. Так что осталось?"
    testcase d_0190:
        description "chapters/4/script-ch4_2.rpy:470 Смена одежды…"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Смена одежды…" timeout 60.0
        assert "Смена одежды…"
    testcase d_0191:
        description "chapters/4/script-ch4_2.rpy:473 Понятно. Раз ты никогда не убираешь, не знае"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Понятно. Раз ты никогда не убираешь, не знаешь, где что лежит." timeout 60.0
        assert "Понятно. Раз ты никогда не убираешь, не знаешь, где что лежит."
    testcase d_0192:
        description "chapters/4/script-ch4_2.rpy:479 У-у."
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "У-у." timeout 60.0
        assert "У-у."
    testcase d_0193:
        description "chapters/4/script-ch4_2.rpy:485 Э-э, на сколько дней тебе нужно?"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Э-э, на сколько дней тебе нужно?" timeout 60.0
        assert "Э-э, на сколько дней тебе нужно?"
    testcase d_0194:
        description "chapters/4/script-ch4_2.rpy:491 …Э-это. Дней на два-три, самое большее… хват"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "…Э-это. Дней на два-три, самое большее… хватит… наверное…" timeout 60.0
        assert "…Э-это. Дней на два-три, самое большее… хватит… наверное…"
    testcase d_0195:
        description "chapters/4/script-ch4_2.rpy:497 Да-да, дня на три. Кроме школьной формы, дру"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Да-да, дня на три. Кроме школьной формы, другая одежда нужна?" timeout 60.0
        assert "Да-да, дня на три. Кроме школьной формы, другая одежда нужна?"
    testcase d_0196:
        description "chapters/4/script-ch4_2.rpy:503 М-может, и нужна…"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "М-может, и нужна…" timeout 60.0
        assert "М-может, и нужна…"
    testcase d_0197:
        description "chapters/4/script-ch4_2.rpy:509 У тебя жар? Лицо ведь красное, знаешь?"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "У тебя жар? Лицо ведь красное, знаешь?" timeout 60.0
        assert "У тебя жар? Лицо ведь красное, знаешь?"
    testcase d_0198:
        description "chapters/4/script-ch4_2.rpy:515 Да помолчи! П-просто поскорее уложи!"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Да помолчи! П-просто поскорее уложи!" timeout 60.0
        assert "Да помолчи! П-просто поскорее уложи!"
    testcase d_0199:
        description "chapters/4/script-ch4_2.rpy:521 Я и без указаний уложу как следует."
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Я и без указаний уложу как следует." timeout 60.0
        assert "Я и без указаний уложу как следует."
    testcase d_0200:
        description "chapters/4/script-ch4_2.rpy:527 Хотя, странно говорить это парню, в последне"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Хотя, странно говорить это парню, в последнее время я неплохо наловчился складывать одежду." timeout 60.0
        assert "Хотя, странно говорить это парню, в последнее время я неплохо наловчился складывать одежду."
    testcase d_0201:
        description "chapters/4/script-ch4_2.rpy:530 Смотри, Луиза. Вот так складываю, вот так ра"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Смотри, Луиза. Вот так складываю, вот так разглаживаю." timeout 60.0
        assert "Смотри, Луиза. Вот так складываю, вот так разглаживаю."
    testcase d_0202:
        description "chapters/4/script-ch4_2.rpy:536 Даже если бы я сказал, что это сделала девуш"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Даже если бы я сказал, что это сделала девушка, сошло бы." timeout 60.0
        assert "Даже если бы я сказал, что это сделала девушка, сошло бы."
    testcase d_0203:
        description "chapters/4/script-ch4_2.rpy:542 А эта белизна ткани. Можно сказать — шедевр "
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "А эта белизна ткани. Можно сказать — шедевр ручной стирки." timeout 60.0
        assert "А эта белизна ткани. Можно сказать — шедевр ручной стирки."
    testcase d_0204:
        description "chapters/4/script-ch4_2.rpy:548 Хватит уже! Я-я, ах, дальше я сама! Выйди из"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Хватит уже! Я-я, ах, дальше я сама! Выйди из этой комнаты немедленно!" timeout 60.0
        assert "Хватит уже! Я-я, ах, дальше я сама! Выйди из этой комнаты немедленно!"
    testcase d_0205:
        description "chapters/4/script-ch4_2.rpy:554 Что с тобой, Луиза? Я чем-то тебя обидел?"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Что с тобой, Луиза? Я чем-то тебя обидел?" timeout 60.0
        assert "Что с тобой, Луиза? Я чем-то тебя обидел?"
    testcase d_0206:
        description "chapters/4/script-ch4_2.rpy:560 Н-ничем. Говорю же, я сама в конце концов сд"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Н-ничем. Говорю же, я сама в конце концов сделаю." timeout 60.0
        assert "Н-ничем. Говорю же, я сама в конце концов сделаю."
    testcase d_0207:
        description "chapters/4/script-ch4_2.rpy:562 Что же с ней такое творится?"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Что же с ней такое творится?" timeout 60.0
        assert "Что же с ней такое творится?"
    testcase d_0208:
        description "chapters/4/script-ch4_2.rpy:578 Итак, мадемуазель Вальер. Будьте осторожны в"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Итак, мадемуазель Вальер. Будьте осторожны в пути." timeout 60.0
        assert "Итак, мадемуазель Вальер. Будьте осторожны в пути."
    testcase d_0209:
        description "chapters/4/script-ch4_2.rpy:584 Да. Благодарю вас, профессор Кольбер."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Да. Благодарю вас, профессор Кольбер." timeout 60.0
        assert "Да. Благодарю вас, профессор Кольбер."
    testcase d_0210:
        description "chapters/4/script-ch4_2.rpy:590 Будьте внимательны в пути. Если что-то случи"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Будьте внимательны в пути. Если что-то случится — сразу посылайте весть." timeout 60.0
        assert "Будьте внимательны в пути. Если что-то случится — сразу посылайте весть."
    testcase d_0211:
        description "chapters/4/script-ch4_2.rpy:596 Поняла. Благодарю за то, что приготовили для"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Поняла. Благодарю за то, что приготовили для нас такую прекрасную карету." timeout 60.0
        assert "Поняла. Благодарю за то, что приготовили для нас такую прекрасную карету."
    testcase d_0212:
        description "chapters/4/script-ch4_2.rpy:599 Хм, благодарности не нужны."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Хм, благодарности не нужны." timeout 60.0
        assert "Хм, благодарности не нужны."
    testcase d_0213:
        description "chapters/4/script-ch4_2.rpy:605 Ну же, Её Величество наверняка ждёт вас с не"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Ну же, Её Величество наверняка ждёт вас с нетерпением. Поезжайте и будьте осторожны." timeout 60.0
        assert "Ну же, Её Величество наверняка ждёт вас с нетерпением. Поезжайте и будьте осторожны."
    testcase d_0214:
        description "chapters/4/script-ch4_2.rpy:608 Да, тогда мы отправимся."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Да, тогда мы отправимся." timeout 60.0
        assert "Да, тогда мы отправимся."
    testcase d_0215:
        description "chapters/4/script-ch4_2.rpy:614 Сайто-кун, прошу тебя позаботиться об этих д"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Сайто-кун, прошу тебя позаботиться об этих двоих." timeout 60.0
        assert "Сайто-кун, прошу тебя позаботиться об этих двоих."
    testcase d_0216:
        description "chapters/4/script-ch4_2.rpy:620 Да, постараюсь."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Да, постараюсь." timeout 60.0
        assert "Да, постараюсь."
    testcase d_0217:
        description "chapters/4/script-ch4_2.rpy:623 Харуна-кун, на месте следуйте указаниям маде"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Харуна-кун, на месте следуйте указаниям мадемуазель Вальер и Сайто-куна." timeout 60.0
        assert "Харуна-кун, на месте следуйте указаниям мадемуазель Вальер и Сайто-куна."
    testcase d_0218:
        description "chapters/4/script-ch4_2.rpy:629 Да, поняла."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Да, поняла." timeout 60.0
        assert "Да, поняла."
    testcase d_0219:
        description "chapters/4/script-ch4_2.rpy:635 Ну, давайте садиться в карету."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Ну, давайте садиться в карету." timeout 60.0
        assert "Ну, давайте садиться в карету."
    testcase d_0220:
        description "chapters/4/script-ch4_2.rpy:640 Так, об этой карете — сиденья там двухместны"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Так, об этой карете — сиденья там двухместные, друг напротив друга…" timeout 60.0
        assert "Так, об этой карете — сиденья там двухместные, друг напротив друга…"
    testcase d_0221:
        description "chapters/4/script-ch4_2.rpy:645 Луиза и Харуна сидят друг напротив друга. Та"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Луиза и Харуна сидят друг напротив друга. Так, с чьей стороны мне сесть…" timeout 60.0
        assert "Луиза и Харуна сидят друг напротив друга. Так, с чьей стороны мне сесть…"
    testcase d_0222:
        description "chapters/4/script-ch4_2.rpy:651 Чего ты встал? Ну же, садись скорее рядом со"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Чего ты встал? Ну же, садись скорее рядом со мной!" timeout 60.0
        assert "Чего ты встал? Ну же, садись скорее рядом со мной!"
    testcase d_0223:
        description "chapters/4/script-ch4_2.rpy:654 Хирага-кун, рядом со мной тоже можно? Нехоро"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Хирага-кун, рядом со мной тоже можно? Нехорошо, что Луиза-сан там теснится." timeout 60.0
        assert "Хирага-кун, рядом со мной тоже можно? Нехорошо, что Луиза-сан там теснится."
    testcase d_0224:
        description "chapters/4/script-ch4_2.rpy:660 А, что же мне делать…"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "А, что же мне делать…" timeout 60.0
        assert "А, что же мне делать…"
    testcase d_0225:
        description "chapters/4/script-ch4_2.rpy:680 Ну что ж, тогда, пожалуй, сяду рядом с Луизо"
        $ qa_reset_state()
        run Jump("ch4_2_232")
        advance until "Ну что ж, тогда, пожалуй, сяду рядом с Луизой?" timeout 60.0
        assert "Ну что ж, тогда, пожалуй, сяду рядом с Луизой?"
    testcase d_0226:
        description "chapters/4/script-ch4_2.rpy:686 Т-точно!? Т-так и есть… Э-это… это же соверш"
        $ qa_reset_state()
        run Jump("ch4_2_232")
        advance until "Т-точно!? Т-так и есть… Э-это… это же совершенно нормально, да." timeout 60.0
        assert "Т-точно!? Т-так и есть… Э-это… это же совершенно нормально, да."
    testcase d_0227:
        description "chapters/4/script-ch4_2.rpy:696 Мм…"
        $ qa_reset_state()
        run Jump("ch4_2_232")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0228:
        description "chapters/4/script-ch4_2.rpy:704 А-а… Харуна, почему ты так печально отводишь"
        $ qa_reset_state()
        run Jump("ch4_2_232")
        advance until "А-а… Харуна, почему ты так печально отводишь взгляд…" timeout 60.0
        assert "А-а… Харуна, почему ты так печально отводишь взгляд…"
    testcase d_0229:
        description "chapters/4/script-ch4_2.rpy:717 Хорошо, тогда сяду рядом с Харуной."
        $ qa_reset_state()
        run Jump("ch4_2_233")
        advance until "Хорошо, тогда сяду рядом с Харуной." timeout 60.0
        assert "Хорошо, тогда сяду рядом с Харуной."
    testcase d_0230:
        description "chapters/4/script-ch4_2.rpy:726 Что-что! Всё равно… всё равно! Делай как хоч"
        $ qa_reset_state()
        run Jump("ch4_2_233")
        advance until "Что-что! Всё равно… всё равно! Делай как хочешь, Сайто, вот и всё!" timeout 60.0
        assert "Что-что! Всё равно… всё равно! Делай как хочешь, Сайто, вот и всё!"
    testcase d_0231:
        description "chapters/4/script-ch4_2.rpy:736 А? Чего ты злишься?"
        $ qa_reset_state()
        run Jump("ch4_2_233")
        advance until "А? Чего ты злишься?" timeout 60.0
        assert "А? Чего ты злишься?"
    testcase d_0232:
        description "chapters/4/script-ch4_2.rpy:739 Тебя это не касается, Сайто."
        $ qa_reset_state()
        run Jump("ch4_2_233")
        advance until "Тебя это не касается, Сайто." timeout 60.0
        assert "Тебя это не касается, Сайто."
    testcase d_0233:
        description "chapters/4/script-ch4_2.rpy:751 С чьей стороны сесть… Похоже, с кем бы я ни "
        $ qa_reset_state()
        run Jump("ch4_2_234")
        advance until "С чьей стороны сесть… Похоже, с кем бы я ни сел, кого-то задену." timeout 60.0
        assert "С чьей стороны сесть… Похоже, с кем бы я ни сел, кого-то задену."
    testcase d_0234:
        description "chapters/4/script-ch4_2.rpy:757 Да определись уже наконец! Или тебя лучше по"
        $ qa_reset_state()
        run Jump("ch4_2_234")
        advance until "Да определись уже наконец! Или тебя лучше погрузить вместе с остальным багажом?" timeout 60.0
        assert "Да определись уже наконец! Или тебя лучше погрузить вместе с остальным багажом?"
    testcase d_0235:
        description "chapters/4/script-ch4_2.rpy:763 Только не это, прошу."
        $ qa_reset_state()
        run Jump("ch4_2_234")
        advance until "Только не это, прошу." timeout 60.0
        assert "Только не это, прошу."
    testcase d_0236:
        description "chapters/4/script-ch4_2.rpy:777 Кровопролитие."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Кровопролитие." timeout 60.0
        assert "Кровопролитие."
    testcase d_0237:
        description "chapters/4/script-ch4_2.rpy:783 А-а. Дорогой, скрываться вот так — как холод"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "А-а. Дорогой, скрываться вот так — как холодно с твоей стороны." timeout 60.0
        assert "А-а. Дорогой, скрываться вот так — как холодно с твоей стороны."
    testcase d_0238:
        description "chapters/4/script-ch4_2.rpy:789 Кирхе, Табита."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Кирхе, Табита." timeout 60.0
        assert "Кирхе, Табита."
    testcase d_0239:
        description "chapters/4/script-ch4_2.rpy:795 Эй, про нас тоже не забывай."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Эй, про нас тоже не забывай." timeout 60.0
        assert "Эй, про нас тоже не забывай."
    testcase d_0240:
        description "chapters/4/script-ch4_2.rpy:798 Гиш, Монмон."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Гиш, Монмон." timeout 60.0
        assert "Гиш, Монмон."
    testcase d_0241:
        description "chapters/4/script-ch4_2.rpy:804 Говорю же, не Монмон. Ты ведь это назло?"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Говорю же, не Монмон. Ты ведь это назло?" timeout 60.0
        assert "Говорю же, не Монмон. Ты ведь это назло?"
    testcase d_0242:
        description "chapters/4/script-ch4_2.rpy:810 Н-нет, прости. Но почему вы все здесь?"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Н-нет, прости. Но почему вы все здесь?" timeout 60.0
        assert "Н-нет, прости. Но почему вы все здесь?"
    testcase d_0243:
        description "chapters/4/script-ch4_2.rpy:816 Пришли тебя проводить. Думаю, посмотрю на ва"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Пришли тебя проводить. Думаю, посмотрю на ваше отправление." timeout 60.0
        assert "Пришли тебя проводить. Думаю, посмотрю на ваше отправление."
    testcase d_0244:
        description "chapters/4/script-ch4_2.rpy:822 Понятно. Спасибо."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Понятно. Спасибо." timeout 60.0
        assert "Понятно. Спасибо."
    testcase d_0245:
        description "chapters/4/script-ch4_2.rpy:828 Дёрг-дёрг."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Дёрг-дёрг." timeout 60.0
        assert "Дёрг-дёрг."
    testcase d_0246:
        description "chapters/4/script-ch4_2.rpy:834 А? Что такое, Табита?"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "А? Что такое, Табита?" timeout 60.0
        assert "А? Что такое, Табита?"
    testcase d_0247:
        description "chapters/4/script-ch4_2.rpy:840 Ты, сюда."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Ты, сюда." timeout 60.0
        assert "Ты, сюда."
    testcase d_0248:
        description "chapters/4/script-ch4_2.rpy:852 Ты и ты, сюда."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Ты и ты, сюда." timeout 60.0
        assert "Ты и ты, сюда."
    testcase d_0249:
        description "chapters/4/script-ch4_2.rpy:864 Табита говорит, что Луизе и Харуне лучше сес"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Табита говорит, что Луизе и Харуне лучше сесть вместе, а ты, дорогой, напротив." timeout 60.0
        assert "Табита говорит, что Луизе и Харуне лучше сесть вместе, а ты, дорогой, напротив."
    testcase d_0250:
        description "chapters/4/script-ch4_2.rpy:867 Так они будут на равных."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Так они будут на равных." timeout 60.0
        assert "Так они будут на равных."
    testcase d_0251:
        description "chapters/4/script-ch4_2.rpy:873 А, вот оно что. Спасибо, Табита. Надо же, вс"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "А, вот оно что. Спасибо, Табита. Надо же, всё оказалось просто." timeout 60.0
        assert "А, вот оно что. Спасибо, Табита. Надо же, всё оказалось просто."
    testcase d_0252:
        description "chapters/4/script-ch4_2.rpy:888 Тогда, все, мы поехали."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Тогда, все, мы поехали." timeout 60.0
        assert "Тогда, все, мы поехали."
    testcase d_0253:
        description "chapters/4/script-ch4_2.rpy:894 Постарайтесь там."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Постарайтесь там." timeout 60.0
        assert "Постарайтесь там."
    testcase d_0254:
        description "chapters/4/script-ch4_2.rpy:896 И вот так мы наконец отправились из Академии"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "И вот так мы наконец отправились из Академии магии." timeout 60.0
        assert "И вот так мы наконец отправились из Академии магии."
    testcase d_0255:
        description "chapters/4/script-ch4_2b.rpy:31 Сиеста выглядела совсем подавленной. Всё ли "
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "Сиеста выглядела совсем подавленной. Всё ли с ней в порядке…" timeout 60.0
        assert "Сиеста выглядела совсем подавленной. Всё ли с ней в порядке…"
    testcase d_0256:
        description "chapters/4/script-ch4_2b.rpy:32 И правда — она столько с ней возилась, а тут"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "И правда — она столько с ней возилась, а тут вдруг велели остаться дома…" timeout 60.0
        assert "И правда — она столько с ней возилась, а тут вдруг велели остаться дома…"
    testcase d_0257:
        description "chapters/4/script-ch4_2b.rpy:33 И ведь действительно сидит сгорбившись в кух"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "И ведь действительно сидит сгорбившись в кухне." timeout 60.0
        assert "И ведь действительно сидит сгорбившись в кухне."
    testcase d_0258:
        description "chapters/4/script-ch4_2b.rpy:39 Только я остаюсь… Только я остаюсь… Только я"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "Только я остаюсь… Только я остаюсь… Только я остаюсь…" timeout 60.0
        assert "Только я остаюсь… Только я остаюсь… Только я остаюсь…"
    testcase d_0259:
        description "chapters/4/script-ch4_2b.rpy:48 Напарник, у этой девицы совсем тяжёлый случа"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "Напарник, у этой девицы совсем тяжёлый случай." timeout 60.0
        assert "Напарник, у этой девицы совсем тяжёлый случай."
    testcase d_0260:
        description "chapters/4/script-ch4_2b.rpy:50 Хм. И как её только утешить…"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "Хм. И как её только утешить…" timeout 60.0
        assert "Хм. И как её только утешить…"
    testcase d_0261:
        description "chapters/4/script-ch4_2b.rpy:71 Сиеста. Это опасное задание. Взять тебя с со"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "Сиеста. Это опасное задание. Взять тебя с собой никак нельзя, понимаешь?" timeout 60.0
        assert "Сиеста. Это опасное задание. Взять тебя с собой никак нельзя, понимаешь?"
    testcase d_0262:
        description "chapters/4/script-ch4_2b.rpy:74 …Опас…ное… задание."
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "…Опас…ное… задание." timeout 60.0
        assert "…Опас…ное… задание."
    testcase d_0263:
        description "chapters/4/script-ch4_2b.rpy:80 Потому Луиза и не берёт тебя с собой, Сиеста"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "Потому Луиза и не берёт тебя с собой, Сиеста. Войди и ты в её положение, ладно?" timeout 60.0
        assert "Потому Луиза и не берёт тебя с собой, Сиеста. Войди и ты в её положение, ладно?"
    testcase d_0264:
        description "chapters/4/script-ch4_2b.rpy:86 Нет!"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "Нет!" timeout 60.0
        assert "Нет!"
    testcase d_0265:
        description "chapters/4/script-ch4_2b.rpy:92 Ой-ой…"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "Ой-ой…" timeout 60.0
        assert "Ой-ой…"
    testcase d_0266:
        description "chapters/4/script-ch4_2b.rpy:98 Если задание опасное, тем более. Подвергнуть"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "Если задание опасное, тем более. Подвергнуть вас одного опасности — я такого… я такого не вынесу." timeout 60.0
        assert "Если задание опасное, тем более. Подвергнуть вас одного опасности — я такого… я такого не вынесу."
    testcase d_0267:
        description "chapters/4/script-ch4_2b.rpy:108 Сиеста…"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "Сиеста…" timeout 60.0
        assert "Сиеста…"
    testcase d_0268:
        description "chapters/4/script-ch4_2b.rpy:119 Сиеста. Я обязательно привезу тебе сувенир, "
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "Сиеста. Я обязательно привезу тебе сувенир, так что на этот раз смирись." timeout 60.0
        assert "Сиеста. Я обязательно привезу тебе сувенир, так что на этот раз смирись."
    testcase d_0269:
        description "chapters/4/script-ch4_2b.rpy:122 Сувенир… Не нужен он мне."
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "Сувенир… Не нужен он мне." timeout 60.0
        assert "Сувенир… Не нужен он мне."
    testcase d_0270:
        description "chapters/4/script-ch4_2b.rpy:128 Хм. Даже сувенир не помог…"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "Хм. Даже сувенир не помог…" timeout 60.0
        assert "Хм. Даже сувенир не помог…"
    testcase d_0271:
        description "chapters/4/script-ch4_2b.rpy:134 То… тогда… Сайто-сан, а когда вернётесь, вы "
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "То… тогда… Сайто-сан, а когда вернётесь, вы сходите со мной на свидание?" timeout 60.0
        assert "То… тогда… Сайто-сан, а когда вернётесь, вы сходите со мной на свидание?"
    testcase d_0272:
        description "chapters/4/script-ch4_2b.rpy:144 На свидание?! П-почему?"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "На свидание?! П-почему?" timeout 60.0
        assert "На свидание?! П-почему?"
    testcase d_0273:
        description "chapters/4/script-ch4_2b.rpy:155 Сиеста."
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1350")
        advance until "Сиеста." timeout 60.0
        assert "Сиеста."
    testcase d_0274:
        description "chapters/4/script-ch4_2b.rpy:161 А… Сайто-сан…"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1350")
        advance until "А… Сайто-сан…" timeout 60.0
        assert "А… Сайто-сан…"
    testcase d_0275:
        description "chapters/4/script-ch4_2b.rpy:167 Нельзя — значит нельзя. Ты уже взрослая, не "
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1350")
        advance until "Нельзя — значит нельзя. Ты уже взрослая, не стоит капризничать." timeout 60.0
        assert "Нельзя — значит нельзя. Ты уже взрослая, не стоит капризничать."
    testcase d_0276:
        description "chapters/4/script-ch4_2b.rpy:179 А-а!! И правда!"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1351")
        advance until "А-а!! И правда!" timeout 60.0
        assert "А-а!! И правда!"
    testcase d_0277:
        description "chapters/4/script-ch4_2b.rpy:185 Сиеста, что с тобой?"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1351")
        advance until "Сиеста, что с тобой?" timeout 60.0
        assert "Сиеста, что с тобой?"
    testcase d_0278:
        description "chapters/4/script-ch4_2b.rpy:191 Ну что это я, право. Простите, Сайто-сан. Сп"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1351")
        advance until "Ну что это я, право. Простите, Сайто-сан. Спасибо, что вы за меня волновались." timeout 60.0
        assert "Ну что это я, право. Простите, Сайто-сан. Спасибо, что вы за меня волновались."
    testcase d_0279:
        description "chapters/4/script-ch4_2b.rpy:197 Со мной уже всё хорошо, так что не волнуйтес"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1351")
        advance until "Со мной уже всё хорошо, так что не волнуйтесь." timeout 60.0
        assert "Со мной уже всё хорошо, так что не волнуйтесь."
    testcase d_0280:
        description "chapters/4/script-ch4_2b.rpy:203 Ну, если так, то ладно…"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1351")
        advance until "Ну, если так, то ладно…" timeout 60.0
        assert "Ну, если так, то ладно…"
    testcase d_0281:
        description "chapters/4/script-ch4_2b.rpy:218 Дорогой, вот ты где."
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "Дорогой, вот ты где." timeout 60.0
        assert "Дорогой, вот ты где."
    testcase d_0282:
        description "chapters/4/script-ch4_2b.rpy:227 А, Кирхе."
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "А, Кирхе." timeout 60.0
        assert "А, Кирхе."
    testcase d_0283:
        description "chapters/4/script-ch4_2b.rpy:233 Я слышала — ты собрался в Тристанию?"
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "Я слышала — ты собрался в Тристанию?" timeout 60.0
        assert "Я слышала — ты собрался в Тристанию?"
    testcase d_0284:
        description "chapters/4/script-ch4_2b.rpy:239 Ох. Вообще-то это должно было быть секретом."
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "Ох. Вообще-то это должно было быть секретом. Откуда ты узнала?" timeout 60.0
        assert "Ох. Вообще-то это должно было быть секретом. Откуда ты узнала?"
    testcase d_0285:
        description "chapters/4/script-ch4_2b.rpy:242 М-м, секрет."
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "М-м, секрет." timeout 60.0
        assert "М-м, секрет."
    testcase d_0286:
        description "chapters/4/script-ch4_2b.rpy:248 Цк."
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "Цк." timeout 60.0
        assert "Цк."
    testcase d_0287:
        description "chapters/4/script-ch4_2b.rpy:254 Но причину я не слышала. Зачем ты вообще туд"
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "Но причину я не слышала. Зачем ты вообще туда едешь?" timeout 60.0
        assert "Но причину я не слышала. Зачем ты вообще туда едешь?"
    testcase d_0288:
        description "chapters/4/script-ch4_2b.rpy:260 Э-э…"
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "Э-э…" timeout 60.0
        assert "Э-э…"
    testcase d_0289:
        description "chapters/4/script-ch4_2b.rpy:281 Это, э-э, обстоятельства, о которых не скаже"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1353")
        advance until "Это, э-э, обстоятельства, о которых не скажешь…" timeout 60.0
        assert "Это, э-э, обстоятельства, о которых не скажешь…"
    testcase d_0290:
        description "chapters/4/script-ch4_2b.rpy:287 А-а. Скукотища."
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1353")
        advance until "А-а. Скукотища." timeout 60.0
        assert "А-а. Скукотища."
    testcase d_0291:
        description "chapters/4/script-ch4_2b.rpy:293 Ну, скучно тебе или нет… Короче, это секрет."
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1353")
        advance until "Ну, скучно тебе или нет… Короче, это секрет." timeout 60.0
        assert "Ну, скучно тебе или нет… Короче, это секрет."
    testcase d_0292:
        description "chapters/4/script-ch4_2b.rpy:304 Харуна всё-таки попала в другой мир, вот я и"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1354")
        advance until "Харуна всё-таки попала в другой мир, вот я и решил устроить ей небольшую экскурсию…" timeout 60.0
        assert "Харуна всё-таки попала в другой мир, вот я и решил устроить ей небольшую экскурсию…"
    testcase d_0293:
        description "chapters/4/script-ch4_2b.rpy:310 Честно?"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1354")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0294:
        description "chapters/4/script-ch4_2b.rpy:320 Н-нет, правда. Честно-честно."
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1354")
        advance until "Н-нет, правда. Честно-честно." timeout 60.0
        assert "Н-нет, правда. Честно-честно."
    testcase d_0295:
        description "chapters/4/script-ch4_2b.rpy:331 Ректор попросил меня сходить за покупками. В"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1355")
        advance until "Ректор попросил меня сходить за покупками. Вот незадача." timeout 60.0
        assert "Ректор попросил меня сходить за покупками. Вот незадача."
    testcase d_0296:
        description "chapters/4/script-ch4_2b.rpy:337 Честно?"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1355")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0297:
        description "chapters/4/script-ch4_2b.rpy:347 П-правда же. Ну, у него зрение испортилось, "
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1355")
        advance until "П-правда же. Ну, у него зрение испортилось, он новые очки заказал — и всё такое." timeout 60.0
        assert "П-правда же. Ну, у него зрение испортилось, он новые очки заказал — и всё такое."
    testcase d_0298:
        description "chapters/4/script-ch4_2b.rpy:359 Ммм…"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "Ммм…" timeout 60.0
        assert "Ммм…"
    testcase d_0299:
        description "chapters/4/script-ch4_2b.rpy:362 Ну, вид у тебя такой, будто ты влип, пусть б"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "Ну, вид у тебя такой, будто ты влип, пусть будет так." timeout 60.0
        assert "Ну, вид у тебя такой, будто ты влип, пусть будет так."
    testcase d_0300:
        description "chapters/4/script-ch4_2b.rpy:368 Но-но. Как подумаю, что мы какое-то время не"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "Но-но. Как подумаю, что мы какое-то время не увидимся, так сразу одиноко." timeout 60.0
        assert "Но-но. Как подумаю, что мы какое-то время не увидимся, так сразу одиноко."
    testcase d_0301:
        description "chapters/4/script-ch4_2b.rpy:374 Ну всё, сейчас как обниму покрепче."
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "Ну всё, сейчас как обниму покрепче." timeout 60.0
        assert "Ну всё, сейчас как обниму покрепче."
    testcase d_0302:
        description "chapters/4/script-ch4_2b.rpy:377 Эй, Кирхе! Перестань, на нас же все смотрят!"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "Эй, Кирхе! Перестань, на нас же все смотрят!" timeout 60.0
        assert "Эй, Кирхе! Перестань, на нас же все смотрят!"
    testcase d_0303:
        description "chapters/4/script-ch4_2b.rpy:380 Почему? Ничего страшного. Коплю на то время,"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "Почему? Ничего страшного. Коплю на то время, пока мы не увидимся!" timeout 60.0
        assert "Почему? Ничего страшного. Коплю на то время, пока мы не увидимся!"
    testcase d_0304:
        description "chapters/4/script-ch4_2b.rpy:383 Давай-давай."
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "Давай-давай." timeout 60.0
        assert "Давай-давай."
    testcase d_0305:
        description "chapters/4/script-ch4_2b.rpy:386 П-пощади…"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "П-пощади…" timeout 60.0
        assert "П-пощади…"
    testcase d_0306:
        description "chapters/4/script-ch4_2b.rpy:399 Ой, Табита."
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "Ой, Табита." timeout 60.0
        assert "Ой, Табита."
    testcase d_0307:
        description "chapters/4/script-ch4_2b.rpy:402 Искала."
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "Искала." timeout 60.0
        assert "Искала."
    testcase d_0308:
        description "chapters/4/script-ch4_2b.rpy:411 Меня искала? Для тебя это редкость… Что-то с"
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "Меня искала? Для тебя это редкость… Что-то случилось?" timeout 60.0
        assert "Меня искала? Для тебя это редкость… Что-то случилось?"
    testcase d_0309:
        description "chapters/4/script-ch4_2b.rpy:417 Это."
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "Это." timeout 60.0
        assert "Это."
    testcase d_0310:
        description "chapters/4/script-ch4_2b.rpy:420 Эту книгу… мне?"
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "Эту книгу… мне?" timeout 60.0
        assert "Эту книгу… мне?"
    testcase d_0311:
        description "chapters/4/script-ch4_2b.rpy:426 Дам почитать."
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "Дам почитать." timeout 60.0
        assert "Дам почитать."
    testcase d_0312:
        description "chapters/4/script-ch4_2b.rpy:429 Пролистав страницы, я увидел картинки из жиз"
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "Пролистав страницы, я увидел картинки из жизни знатного человека — с утра до ночи." timeout 60.0
        assert "Пролистав страницы, я увидел картинки из жизни знатного человека — с утра до ночи."
    testcase d_0313:
        description "chapters/4/script-ch4_2b.rpy:430 Там ещё что-то написано, но… что это за книг"
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "Там ещё что-то написано, но… что это за книга?" timeout 60.0
        assert "Там ещё что-то написано, но… что это за книга?"
    testcase d_0314:
        description "chapters/4/script-ch4_2b.rpy:451 Это, может, книга о жизни знати?"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1358")
        advance until "Это, может, книга о жизни знати?" timeout 60.0
        assert "Это, может, книга о жизни знати?"
    testcase d_0315:
        description "chapters/4/script-ch4_2b.rpy:457 Думала, пригодится…"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1358")
        advance until "Думала, пригодится…" timeout 60.0
        assert "Думала, пригодится…"
    testcase d_0316:
        description "chapters/4/script-ch4_2b.rpy:467 Хм, вот если бы ещё буквы читать…"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1358")
        advance until "Хм, вот если бы ещё буквы читать…" timeout 60.0
        assert "Хм, вот если бы ещё буквы читать…"
    testcase d_0317:
        description "chapters/4/script-ch4_2b.rpy:481 Это, может, книга об обычаях семьи Табиты?"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1359")
        advance until "Это, может, книга об обычаях семьи Табиты?" timeout 60.0
        assert "Это, может, книга об обычаях семьи Табиты?"
    testcase d_0318:
        description "chapters/4/script-ch4_2b.rpy:487 Совсем нет."
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1359")
        advance until "Совсем нет." timeout 60.0
        assert "Совсем нет."
    testcase d_0319:
        description "chapters/4/script-ch4_2b.rpy:497 Эй, напарник. Это книга о том, как полагаетс"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1359")
        advance until "Эй, напарник. Это книга о том, как полагается вести себя знати." timeout 60.0
        assert "Эй, напарник. Это книга о том, как полагается вести себя знати."
    testcase d_0320:
        description "chapters/4/script-ch4_2b.rpy:517 Это, может, книга с какой-нибудь историей?"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1360")
        advance until "Это, может, книга с какой-нибудь историей?" timeout 60.0
        assert "Это, может, книга с какой-нибудь историей?"
    testcase d_0321:
        description "chapters/4/script-ch4_2b.rpy:520 Нет."
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1360")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_0322:
        description "chapters/4/script-ch4_2b.rpy:529 Эй, напарник. Это книга о том, как полагаетс"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1360")
        advance until "Эй, напарник. Это книга о том, как полагается вести себя знати." timeout 60.0
        assert "Эй, напарник. Это книга о том, как полагается вести себя знати."
    testcase d_0323:
        description "chapters/4/script-ch4_2b.rpy:549 Жалко-то как. Напарник, пора бы тебе уже нау"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "Жалко-то как. Напарник, пора бы тебе уже научиться читать." timeout 60.0
        assert "Жалко-то как. Напарник, пора бы тебе уже научиться читать."
    testcase d_0324:
        description "chapters/4/script-ch4_2b.rpy:555 Ничего не поделаешь. Я ведь не навсегда в эт"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "Ничего не поделаешь. Я ведь не навсегда в этом мире." timeout 60.0
        assert "Ничего не поделаешь. Я ведь не навсегда в этом мире."
    testcase d_0325:
        description "chapters/4/script-ch4_2b.rpy:564 Читать — это я умею. Потом почитаю тебе вслу"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "Читать — это я умею. Потом почитаю тебе вслух." timeout 60.0
        assert "Читать — это я умею. Потом почитаю тебе вслух."
    testcase d_0326:
        description "chapters/4/script-ch4_2b.rpy:570 С-серьёзно?"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "С-серьёзно?" timeout 60.0
        assert "С-серьёзно?"
    testcase d_0327:
        description "chapters/4/script-ch4_2b.rpy:576 Ну, когда говорят «манеры», я напрягаюсь, но"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "Ну, когда говорят «манеры», я напрягаюсь, но знать всё-таки лучше." timeout 60.0
        assert "Ну, когда говорят «манеры», я напрягаюсь, но знать всё-таки лучше."
    testcase d_0328:
        description "chapters/4/script-ch4_2b.rpy:580 Вот именно. Она специально выбрала книгу, гд"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "Вот именно. Она специально выбрала книгу, где много картинок. Поблагодари вон ту девицу." timeout 60.0
        assert "Вот именно. Она специально выбрала книгу, где много картинок. Поблагодари вон ту девицу."
    testcase d_0329:
        description "chapters/4/script-ch4_2b.rpy:586 Э, для меня… И специально?"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "Э, для меня… И специально?" timeout 60.0
        assert "Э, для меня… И специально?"
    testcase d_0330:
        description "chapters/4/script-ch4_2b.rpy:597 Спасибо, Табита. Я у тебя в долгу."
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "Спасибо, Табита. Я у тебя в долгу." timeout 60.0
        assert "Спасибо, Табита. Я у тебя в долгу."
    testcase d_0331:
        description "chapters/4/script-ch4_2b.rpy:603 Угу…"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "Угу…" timeout 60.0
        assert "Угу…"
    testcase d_0332:
        description "chapters/4/script-ch4_2b.rpy:608 Хм, а когда это я успел рассказать Табите, ч"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "Хм, а когда это я успел рассказать Табите, что познакомлюсь со знатью?" timeout 60.0
        assert "Хм, а когда это я успел рассказать Табите, что познакомлюсь со знатью?"
    testcase d_0333:
        description "chapters/4/script-ch4_2b.rpy:623 А, Хирага-кун?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "А, Хирага-кун?" timeout 60.0
        assert "А, Хирага-кун?"
    testcase d_0334:
        description "chapters/4/script-ch4_2b.rpy:632 Э-э, вы кто?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "Э-э, вы кто?" timeout 60.0
        assert "Э-э, вы кто?"
    testcase d_0335:
        description "chapters/4/script-ch4_2b.rpy:635 Хирага-кун, ну ты и льстец. Это же я, я. Хар"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "Хирага-кун, ну ты и льстец. Это же я, я. Харуна." timeout 60.0
        assert "Хирага-кун, ну ты и льстец. Это же я, я. Харуна."
    testcase d_0336:
        description "chapters/4/script-ch4_2b.rpy:641 А, так это Харуна? Я тебя сразу и не узнал. "
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "А, так это Харуна? Я тебя сразу и не узнал. А что это за одежда?" timeout 60.0
        assert "А, так это Харуна? Я тебя сразу и не узнал. А что это за одежда?"
    testcase d_0337:
        description "chapters/4/script-ch4_2b.rpy:647 Луиза-сан сказала, что всё время в одном и т"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "Луиза-сан сказала, что всё время в одном и том же скучно, вот и дала мне это." timeout 60.0
        assert "Луиза-сан сказала, что всё время в одном и том же скучно, вот и дала мне это."
    testcase d_0338:
        description "chapters/4/script-ch4_2b.rpy:653 Ого, эта самая Луиза…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "Ого, эта самая Луиза…" timeout 60.0
        assert "Ого, эта самая Луиза…"
    testcase d_0339:
        description "chapters/4/script-ch4_2b.rpy:659 Хирага-кун, как тебе? Я так давно не носила "
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "Хирага-кун, как тебе? Я так давно не носила ничего, кроме формы, что даже стесняюсь." timeout 60.0
        assert "Хирага-кун, как тебе? Я так давно не носила ничего, кроме формы, что даже стесняюсь."
    testcase d_0340:
        description "chapters/4/script-ch4_2b.rpy:664 Ну-у…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "Ну-у…" timeout 60.0
        assert "Ну-у…"
    testcase d_0341:
        description "chapters/4/script-ch4_2b.rpy:685 Тебе очень идёт, разве нет?"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1363")
        advance until "Тебе очень идёт, разве нет?" timeout 60.0
        assert "Тебе очень идёт, разве нет?"
    testcase d_0342:
        description "chapters/4/script-ch4_2b.rpy:691 П-правда?"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1363")
        advance until "П-правда?" timeout 60.0
        assert "П-правда?"
    testcase d_0343:
        description "chapters/4/script-ch4_2b.rpy:701 Я, кажется, уже говорила: в последнее время "
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1363")
        advance until "Я, кажется, уже говорила: в последнее время я всё время в форме, да?" timeout 60.0
        assert "Я, кажется, уже говорила: в последнее время я всё время в форме, да?"
    testcase d_0344:
        description "chapters/4/script-ch4_2b.rpy:707 В другой одежде и настроение становится радо"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1363")
        advance until "В другой одежде и настроение становится радостнее. Одежда всё-таки важна." timeout 60.0
        assert "В другой одежде и настроение становится радостнее. Одежда всё-таки важна."
    testcase d_0345:
        description "chapters/4/script-ch4_2b.rpy:718 Я бы тоже хотел новую одежду. С тех пор как "
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1364")
        advance until "Я бы тоже хотел новую одежду. С тех пор как я тут, я почти всё время в этом." timeout 60.0
        assert "Я бы тоже хотел новую одежду. С тех пор как я тут, я почти всё время в этом."
    testcase d_0346:
        description "chapters/4/script-ch4_2b.rpy:724 Были бы у меня деньги, я бы тебе купила…"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1364")
        advance until "Были бы у меня деньги, я бы тебе купила…" timeout 60.0
        assert "Были бы у меня деньги, я бы тебе купила…"
    testcase d_0347:
        description "chapters/4/script-ch4_2b.rpy:730 Нет, мне и от одной мысли приятно. Вот бы у "
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1364")
        advance until "Нет, мне и от одной мысли приятно. Вот бы у Луизы была хоть капелька этого…" timeout 60.0
        assert "Нет, мне и от одной мысли приятно. Вот бы у Луизы была хоть капелька этого…"
    testcase d_0348:
        description "chapters/4/script-ch4_2b.rpy:736 Ой, Луиза-сан не такая ужасная, как ты думае"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1364")
        advance until "Ой, Луиза-сан не такая ужасная, как ты думаешь." timeout 60.0
        assert "Ой, Луиза-сан не такая ужасная, как ты думаешь."
    testcase d_0349:
        description "chapters/4/script-ch4_2b.rpy:742 Честно?"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1364")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0350:
        description "chapters/4/script-ch4_2b.rpy:753 Одежда красит человека — верно говорят…"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1365")
        advance until "Одежда красит человека — верно говорят…" timeout 60.0
        assert "Одежда красит человека — верно говорят…"
    testcase d_0351:
        description "chapters/4/script-ch4_2b.rpy:759 Хирага-кун, ну ты и жестокий."
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1365")
        advance until "Хирага-кун, ну ты и жестокий." timeout 60.0
        assert "Хирага-кун, ну ты и жестокий."
    testcase d_0352:
        description "chapters/4/script-ch4_2b.rpy:768 Да нет, шучу, шучу. По-моему, тебе очень идё"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1365")
        advance until "Да нет, шучу, шучу. По-моему, тебе очень идёт." timeout 60.0
        assert "Да нет, шучу, шучу. По-моему, тебе очень идёт."
    testcase d_0353:
        description "chapters/4/script-ch4_2b.rpy:774 П-правда? Спасибо, Хирага-кун."
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1365")
        advance until "П-правда? Спасибо, Хирага-кун." timeout 60.0
        assert "П-правда? Спасибо, Хирага-кун."
    testcase d_0354:
        description "chapters/4/script-ch4_2b.rpy:780 Д-да нет, ничего."
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1365")
        advance until "Д-да нет, ничего." timeout 60.0
        assert "Д-да нет, ничего."
    testcase d_0355:
        description "chapters/4/script-ch4_2b.rpy:791 Кстати, не в обиду будет сказано, а одежда Л"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "Кстати, не в обиду будет сказано, а одежда Луизы не была маловата?" timeout 60.0
        assert "Кстати, не в обиду будет сказано, а одежда Луизы не была маловата?"
    testcase d_0356:
        description "chapters/4/script-ch4_2b.rpy:797 Ик."
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "Ик." timeout 60.0
        assert "Ик."
    testcase d_0357:
        description "chapters/4/script-ch4_2b.rpy:803 Ну, Луиза же миниатюрная, да? Я и подумал, п"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "Ну, Луиза же миниатюрная, да? Я и подумал, подойдёт ли тебе." timeout 60.0
        assert "Ну, Луиза же миниатюрная, да? Я и подумал, подойдёт ли тебе."
    testcase d_0358:
        description "chapters/4/script-ch4_2b.rpy:809 Вообще-то я и сама думала, что немного жмёт."
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "Вообще-то я и сама думала, что немного жмёт." timeout 60.0
        assert "Вообще-то я и сама думала, что немного жмёт."
    testcase d_0359:
        description "chapters/4/script-ch4_2b.rpy:815 А, так и есть?"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "А, так и есть?" timeout 60.0
        assert "А, так и есть?"
    testcase d_0360:
        description "chapters/4/script-ch4_2b.rpy:833 Хирага-кун, извращенец."
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "Хирага-кун, извращенец." timeout 60.0
        assert "Хирага-кун, извращенец."
    testcase d_0361:
        description "chapters/4/script-ch4_2b.rpy:839 Будешь такое спрашивать у девушек — и я тебя"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "Будешь такое спрашивать у девушек — и я тебя накажу, хоть я и не Луиза-сан." timeout 60.0
        assert "Будешь такое спрашивать у девушек — и я тебя накажу, хоть я и не Луиза-сан."
    testcase d_0362:
        description "chapters/4/script-ch4_2b.rpy:845 Н-нет, пощади…"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "Н-нет, пощади…" timeout 60.0
        assert "Н-нет, пощади…"
    testcase d_0363:
        description "chapters/4/script-ch4_3.rpy:36 Сколько же мы уже трясёмся в карете с тех по"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Сколько же мы уже трясёмся в карете с тех пор, как выехали из академии?" timeout 60.0
        assert "Сколько же мы уже трясёмся в карете с тех пор, как выехали из академии?"
    testcase d_0364:
        description "chapters/4/script-ch4_3.rpy:38 Небо ещё светлое. Пожалуй, прибудем к вечеру"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Небо ещё светлое. Пожалуй, прибудем к вечеру?" timeout 60.0
        assert "Небо ещё светлое. Пожалуй, прибудем к вечеру?"
    testcase d_0365:
        description "chapters/4/script-ch4_3.rpy:41 …Суу… суу…"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "…Суу… суу…" timeout 60.0
        assert "…Суу… суу…"
    testcase d_0366:
        description "chapters/4/script-ch4_3.rpy:44 …Мм… мм…"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "…Мм… мм…" timeout 60.0
        assert "…Мм… мм…"
    testcase d_0367:
        description "chapters/4/script-ch4_3.rpy:46 А они вдвоём прижались друг к другу и сладко"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "А они вдвоём прижались друг к другу и сладко спят." timeout 60.0
        assert "А они вдвоём прижались друг к другу и сладко спят."
    testcase d_0368:
        description "chapters/4/script-ch4_3.rpy:48 Ну да, с самого утра всё сидим в карете. Лад"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Ну да, с самого утра всё сидим в карете. Ладно, неудивительно… Может, и мне вздремнуть?" timeout 60.0
        assert "Ну да, с самого утра всё сидим в карете. Ладно, неудивительно… Может, и мне вздремнуть?"
    testcase d_0369:
        description "chapters/4/script-ch4_3.rpy:60 Угх… что ж это за дорога такая паршивая!!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Угх… что ж это за дорога такая паршивая!!" timeout 60.0
        assert "Угх… что ж это за дорога такая паршивая!!"
    testcase d_0370:
        description "chapters/4/script-ch4_3.rpy:66 И тут поклажа, что была навалена, валилась н"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "И тут поклажа, что была навалена, валилась на меня… Ох…" timeout 60.0
        assert "И тут поклажа, что была навалена, валилась на меня… Ох…"
    testcase d_0371:
        description "chapters/4/script-ch4_3.rpy:72 Гахах… тяжело же… Да он неподъёмно тяжёлый… "
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Гахах… тяжело же… Да он неподъёмно тяжёлый… Что вообще тут навалено-то?" timeout 60.0
        assert "Гахах… тяжело же… Да он неподъёмно тяжёлый… Что вообще тут навалено-то?"
    testcase d_0372:
        description "chapters/4/script-ch4_3.rpy:78 Что с тобой, напарник? И чего ты там так сто"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Что с тобой, напарник? И чего ты там так стонал?" timeout 60.0
        assert "Что с тобой, напарник? И чего ты там так стонал?"
    testcase d_0373:
        description "chapters/4/script-ch4_3.rpy:84 Как карету качнуло, так эта наваленная покла"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Как карету качнуло, так эта наваленная поклажа свалилась прямо на меня." timeout 60.0
        assert "Как карету качнуло, так эта наваленная поклажа свалилась прямо на меня."
    testcase d_0374:
        description "chapters/4/script-ch4_3.rpy:87 …Ммх…"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "…Ммх…" timeout 60.0
        assert "…Ммх…"
    testcase d_0375:
        description "chapters/4/script-ch4_3.rpy:93 Ува-ва-ва! П-поклажа заговорила!!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Ува-ва-ва! П-поклажа заговорила!!" timeout 60.0
        assert "Ува-ва-ва! П-поклажа заговорила!!"
    testcase d_0376:
        description "chapters/4/script-ch4_3.rpy:99 Поклажа разговаривает? Ты со сна рехнулся уж"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Поклажа разговаривает? Ты со сна рехнулся уже, напарник?" timeout 60.0
        assert "Поклажа разговаривает? Ты со сна рехнулся уже, напарник?"
    testcase d_0377:
        description "chapters/4/script-ch4_3.rpy:105 Эй, вот уж от кого-кого, а от тебя это слыша"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Эй, вот уж от кого-кого, а от тебя это слышать… Или это мир, где разговаривает вообще всё?" timeout 60.0
        assert "Эй, вот уж от кого-кого, а от тебя это слышать… Или это мир, где разговаривает вообще всё?"
    testcase d_0378:
        description "chapters/4/script-ch4_3.rpy:112 …Ну и шумишь. Мне даже поспать нельзя."
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "…Ну и шумишь. Мне даже поспать нельзя." timeout 60.0
        assert "…Ну и шумишь. Мне даже поспать нельзя."
    testcase d_0379:
        description "chapters/4/script-ch4_3.rpy:115 Наваленная поклажа посыпалась на меня. Потом"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Наваленная поклажа посыпалась на меня. Потом она заговорила. И ещё какая-то мягкая…" timeout 60.0
        assert "Наваленная поклажа посыпалась на меня. Потом она заговорила. И ещё какая-то мягкая…"
    testcase d_0380:
        description "chapters/4/script-ch4_3.rpy:118 Сайто, что ты вообще такое говоришь?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Сайто, что ты вообще такое говоришь?" timeout 60.0
        assert "Сайто, что ты вообще такое говоришь?"
    testcase d_0381:
        description "chapters/4/script-ch4_3.rpy:121 К-как бы там ни было, откроем и посмотрим, ч"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "К-как бы там ни было, откроем и посмотрим, что внутри." timeout 60.0
        assert "К-как бы там ни было, откроем и посмотрим, что внутри."
    testcase d_0382:
        description "chapters/4/script-ch4_3.rpy:127 Аха, а я к вам тоже забралась!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Аха, а я к вам тоже забралась!" timeout 60.0
        assert "Аха, а я к вам тоже забралась!"
    testcase d_0383:
        description "chapters/4/script-ch4_3.rpy:144 …Тэ-хэ."
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "…Тэ-хэ." timeout 60.0
        assert "…Тэ-хэ."
    testcase d_0384:
        description "chapters/4/script-ch4_3.rpy:147 П-почему тут Сиеста, которая должна была ост"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "П-почему тут Сиеста, которая должна была остаться дома?" timeout 60.0
        assert "П-почему тут Сиеста, которая должна была остаться дома?"
    testcase d_0385:
        description "chapters/4/script-ch4_3.rpy:153 Сейчас же затяни мешок с поклажей!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Сейчас же затяни мешок с поклажей!" timeout 60.0
        assert "Сейчас же затяни мешок с поклажей!"
    testcase d_0386:
        description "chapters/4/script-ch4_3.rpy:156 Э-э!?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Э-э!?" timeout 60.0
        assert "Э-э!?"
    testcase d_0387:
        description "chapters/4/script-ch4_3.rpy:159 Ну зачем же так!?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Ну зачем же так!?" timeout 60.0
        assert "Ну зачем же так!?"
    testcase d_0388:
        description "chapters/4/script-ch4_3.rpy:162 Выбросим. Если повезёт, её подберут бродячие"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Выбросим. Если повезёт, её подберут бродячие артисты." timeout 60.0
        assert "Выбросим. Если повезёт, её подберут бродячие артисты."
    testcase d_0389:
        description "chapters/4/script-ch4_3.rpy:167 …Да постой, Луиза!! Ты же всерьёз затягиваеш"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "…Да постой, Луиза!! Ты же всерьёз затягиваешь мешок!!" timeout 60.0
        assert "…Да постой, Луиза!! Ты же всерьёз затягиваешь мешок!!"
    testcase d_0390:
        description "chapters/4/script-ch4_3.rpy:175 П-простите, мадемуазель Вальер!! Простите ме"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "П-простите, мадемуазель Вальер!! Простите меня, пожалуйста… Уааааа!?" timeout 60.0
        assert "П-простите, мадемуазель Вальер!! Простите меня, пожалуйста… Уааааа!?"
    testcase d_0391:
        description "chapters/4/script-ch4_3.rpy:181 Эй, ты всерьёз!? Успокойся, Луиза!!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Эй, ты всерьёз!? Успокойся, Луиза!!" timeout 60.0
        assert "Эй, ты всерьёз!? Успокойся, Луиза!!"
    testcase d_0392:
        description "chapters/4/script-ch4_3.rpy:187 В-ведь я всем пригожусь! Буду стараться изо "
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "В-ведь я всем пригожусь! Буду стараться изо всех сил, так что п-пожалуйста, возьмите меня с собой!!" timeout 60.0
        assert "В-ведь я всем пригожусь! Буду стараться изо всех сил, так что п-пожалуйста, возьмите меня с собой!!"
    testcase d_0393:
        description "chapters/4/script-ch4_3.rpy:193 Я же велела Сиесте остаться дома! Неужели эт"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Я же велела Сиесте остаться дома! Неужели это ты всё подстроил, Сайто…!" timeout 60.0
        assert "Я же велела Сиесте остаться дома! Неужели это ты всё подстроил, Сайто…!"
    testcase d_0394:
        description "chapters/4/script-ch4_3.rpy:199 Н-ну, погоди-ка. Разве я мог такое провернут"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Н-ну, погоди-ка. Разве я мог такое провернуть?" timeout 60.0
        assert "Н-ну, погоди-ка. Разве я мог такое провернуть?"
    testcase d_0395:
        description "chapters/4/script-ch4_3.rpy:206 Простите, мадемуазель Вальер. Сайто-сан сове"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Простите, мадемуазель Вальер. Сайто-сан совершенно не виноват. Всё это было моим собственным решением." timeout 60.0
        assert "Простите, мадемуазель Вальер. Сайто-сан совершенно не виноват. Всё это было моим собственным решением."
    testcase d_0396:
        description "chapters/4/script-ch4_3.rpy:212 Сиеста…"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Сиеста…" timeout 60.0
        assert "Сиеста…"
    testcase d_0397:
        description "chapters/4/script-ch4_3.rpy:215 Я волновалась за Харуну-сан и Сайто-сана, и "
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Я волновалась за Харуну-сан и Сайто-сана, и вот, не удержавшись, увязалась тайком, как безбилетница." timeout 60.0
        assert "Я волновалась за Харуну-сан и Сайто-сана, и вот, не удержавшись, увязалась тайком, как безбилетница."
    testcase d_0398:
        description "chapters/4/script-ch4_3.rpy:221 Что ж, немного обидно, что меня не позвали… "
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Что ж, немного обидно, что меня не позвали… Но Сайто, что ты собираешься с этим делать?" timeout 60.0
        assert "Что ж, немного обидно, что меня не позвали… Но Сайто, что ты собираешься с этим делать?"
    testcase d_0399:
        description "chapters/4/script-ch4_3.rpy:227 А что тут скажешь… Но и возвращаться в акаде"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "А что тут скажешь… Но и возвращаться в академию теперь нельзя, разве нет?" timeout 60.0
        assert "А что тут скажешь… Но и возвращаться в академию теперь нельзя, разве нет?"
    testcase d_0400:
        description "chapters/4/script-ch4_3.rpy:233 Как есть, поедем во дворец! Без причины же е"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Как есть, поедем во дворец! Без причины же её с собой не возьмёшь, разве нет?" timeout 60.0
        assert "Как есть, поедем во дворец! Без причины же её с собой не возьмёшь, разве нет?"
    testcase d_0401:
        description "chapters/4/script-ch4_3.rpy:246 Сайто. И как ты собираешься объяснить, кто т"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Сайто. И как ты собираешься объяснить, кто такая Сиеста?" timeout 60.0
        assert "Сайто. И как ты собираешься объяснить, кто такая Сиеста?"
    testcase d_0402:
        description "chapters/4/script-ch4_3.rpy:252 Насчёт Сиесты-то…"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Насчёт Сиесты-то…" timeout 60.0
        assert "Насчёт Сиесты-то…"
    testcase d_0403:
        description "chapters/4/script-ch4_3.rpy:274 Что, сказать, будто она моя родная сестра?"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Что, сказать, будто она моя родная сестра?" timeout 60.0
        assert "Что, сказать, будто она моя родная сестра?"
    testcase d_0404:
        description "chapters/4/script-ch4_3.rpy:280 …Что-о!?"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "…Что-о!?" timeout 60.0
        assert "…Что-о!?"
    testcase d_0405:
        description "chapters/4/script-ch4_3.rpy:289 Э-э!?"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Э-э!?" timeout 60.0
        assert "Э-э!?"
    testcase d_0406:
        description "chapters/4/script-ch4_3.rpy:295 Ну а Сиеста — у неё чёрные волосы и чёрные г"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Ну а Сиеста — у неё чёрные волосы и чёрные глаза, так? Думаю, сойдёт, если назвать её моей сестрой." timeout 60.0
        assert "Ну а Сиеста — у неё чёрные волосы и чёрные глаза, так? Думаю, сойдёт, если назвать её моей сестрой."
    testcase d_0407:
        description "chapters/4/script-ch4_3.rpy:298 Э-э… И как мне вас звать? Братиком? Или соли"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Э-э… И как мне вас звать? Братиком? Или солиднее — братцем?" timeout 60.0
        assert "Э-э… И как мне вас звать? Братиком? Или солиднее — братцем?"
    testcase d_0408:
        description "chapters/4/script-ch4_3.rpy:304 А-ах, что выбрать! Я никак не решусь…"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "А-ах, что выбрать! Я никак не решусь…" timeout 60.0
        assert "А-ах, что выбрать! Я никак не решусь…"
    testcase d_0409:
        description "chapters/4/script-ch4_3.rpy:313 Что тут размышлять! Есть варианты получше?"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Что тут размышлять! Есть варианты получше?" timeout 60.0
        assert "Что тут размышлять! Есть варианты получше?"
    testcase d_0410:
        description "chapters/4/script-ch4_3.rpy:319 Тогда как насчёт сказать, что она служанка Л"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Тогда как насчёт сказать, что она служанка Луизы?" timeout 60.0
        assert "Тогда как насчёт сказать, что она служанка Луизы?"
    testcase d_0411:
        description "chapters/4/script-ch4_3.rpy:325 Н-ну… Похоже, разумная идея. Пусть будет так"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Н-ну… Похоже, разумная идея. Пусть будет так." timeout 60.0
        assert "Н-ну… Похоже, разумная идея. Пусть будет так."
    testcase d_0412:
        description "chapters/4/script-ch4_3.rpy:340 Ну а вариант со служанкой Луизы как?"
        $ qa_reset_state()
        run Jump("ch4_3_238")
        advance until "Ну а вариант со служанкой Луизы как?" timeout 60.0
        assert "Ну а вариант со служанкой Луизы как?"
    testcase d_0413:
        description "chapters/4/script-ch4_3.rpy:353 Есть! Вместо Сайто-сана возьму на себя все з"
        $ qa_reset_state()
        run Jump("ch4_3_238")
        advance until "Есть! Вместо Сайто-сана возьму на себя все заботы о вашем быте." timeout 60.0
        assert "Есть! Вместо Сайто-сана возьму на себя все заботы о вашем быте."
    testcase d_0414:
        description "chapters/4/script-ch4_3.rpy:359 Что-то в твоих словах настораживает… Но и ла"
        $ qa_reset_state()
        run Jump("ch4_3_238")
        advance until "Что-то в твоих словах настораживает… Но и ладно, пусть так." timeout 60.0
        assert "Что-то в твоих словах настораживает… Но и ладно, пусть так."
    testcase d_0415:
        description "chapters/4/script-ch4_3.rpy:374 Так и сказать как есть. Принцесса ведь — она"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "Так и сказать как есть. Принцесса ведь — она поймёт." timeout 60.0
        assert "Так и сказать как есть. Принцесса ведь — она поймёт."
    testcase d_0416:
        description "chapters/4/script-ch4_3.rpy:380 …Я прекрасно знаю, что пути нет… А врать всё"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "…Я прекрасно знаю, что пути нет… А врать всё равно бессмысленно…" timeout 60.0
        assert "…Я прекрасно знаю, что пути нет… А врать всё равно бессмысленно…"
    testcase d_0417:
        description "chapters/4/script-ch4_3.rpy:389 Верно… Ну и славно, Сиеста."
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "Верно… Ну и славно, Сиеста." timeout 60.0
        assert "Верно… Ну и славно, Сиеста."
    testcase d_0418:
        description "chapters/4/script-ch4_3.rpy:395 Но нет."
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "Но нет." timeout 60.0
        assert "Но нет."
    testcase d_0419:
        description "chapters/4/script-ch4_3.rpy:401 Э-э!?"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "Э-э!?" timeout 60.0
        assert "Э-э!?"
    testcase d_0420:
        description "chapters/4/script-ch4_3.rpy:407 Пусть пока считается, что она моя служанка. "
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "Пусть пока считается, что она моя служанка. А то больших проблем не оберёмся…" timeout 60.0
        assert "Пусть пока считается, что она моя служанка. А то больших проблем не оберёмся…"
    testcase d_0421:
        description "chapters/4/script-ch4_3.rpy:413 Есть, всё поняла!"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "Есть, всё поняла!" timeout 60.0
        assert "Есть, всё поняла!"
    testcase d_0422:
        description "chapters/4/script-ch4_3.rpy:424 Ну, таково дело… В итоге во дворец поехали м"
        $ qa_reset_state()
        run Jump("ch4_3_240")
        advance until "Ну, таково дело… В итоге во дворец поехали мы втроём: с Луизой, Харуной и Сиестой." timeout 60.0
        assert "Ну, таково дело… В итоге во дворец поехали мы втроём: с Луизой, Харуной и Сиестой."
    testcase d_0423:
        description "chapters/4/script-ch4_3.rpy:440 …Хирага-кун."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "…Хирага-кун." timeout 60.0
        assert "…Хирага-кун."
    testcase d_0424:
        description "chapters/4/script-ch4_3.rpy:443 Ммх…?"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Ммх…?" timeout 60.0
        assert "Ммх…?"
    testcase d_0425:
        description "chapters/4/script-ch4_3.rpy:446 Хирага-кун, ты чего."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Хирага-кун, ты чего." timeout 60.0
        assert "Хирага-кун, ты чего."
    testcase d_0426:
        description "chapters/4/script-ch4_3.rpy:449 Ах, извини… Так мы доехали до Тристании?"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Ах, извини… Так мы доехали до Тристании?" timeout 60.0
        assert "Ах, извини… Так мы доехали до Тристании?"
    testcase d_0427:
        description "chapters/4/script-ch4_3.rpy:455 Вот безобразие… Чего расселся? Уже пора домо"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Вот безобразие… Чего расселся? Уже пора домой!" timeout 60.0
        assert "Вот безобразие… Чего расселся? Уже пора домой!"
    testcase d_0428:
        description "chapters/4/script-ch4_3.rpy:458 …!?"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "…!?" timeout 60.0
        assert "…!?"
    testcase d_0429:
        description "chapters/4/script-ch4_3.rpy:461 А…? Подожди, это же школа, разве нет?"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "А…? Подожди, это же школа, разве нет?" timeout 60.0
        assert "А…? Подожди, это же школа, разве нет?"
    testcase d_0430:
        description "chapters/4/script-ch4_3.rpy:463 Окидываю взглядом окрестности — и нахожу кое"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Окидываю взглядом окрестности — и нахожу кое-кого из знакомых одноклассников." timeout 60.0
        assert "Окидываю взглядом окрестности — и нахожу кое-кого из знакомых одноклассников."
    testcase d_0431:
        description "chapters/4/script-ch4_3.rpy:466 После уроков ты продолжал дремать, Хирага-ку"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "После уроков ты продолжал дремать, Хирага-кун. Неужели спал на всех занятиях подряд?" timeout 60.0
        assert "После уроков ты продолжал дремать, Хирага-кун. Неужели спал на всех занятиях подряд?"
    testcase d_0432:
        description "chapters/4/script-ch4_3.rpy:469 Что, правда все? Вот попал."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Что, правда все? Вот попал." timeout 60.0
        assert "Что, правда все? Вот попал."
    testcase d_0433:
        description "chapters/4/script-ch4_3.rpy:472 И помни, Хирага-кун: сегодня ты дежурный. По"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "И помни, Хирага-кун: сегодня ты дежурный. Поскорее пиши классный журнал." timeout 60.0
        assert "И помни, Хирага-кун: сегодня ты дежурный. Поскорее пиши классный журнал."
    testcase d_0434:
        description "chapters/4/script-ch4_3.rpy:475 А, точно?"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "А, точно?" timeout 60.0
        assert "А, точно?"
    testcase d_0435:
        description "chapters/4/script-ch4_3.rpy:481 «Точно», говоришь?! Сегодня же мы оба были д"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "«Точно», говоришь?! Сегодня же мы оба были дежурными! И почти всю работу делала я, между прочим!" timeout 60.0
        assert "«Точно», говоришь?! Сегодня же мы оба были дежурными! И почти всю работу делала я, между прочим!"
    testcase d_0436:
        description "chapters/4/script-ch4_3.rpy:484 Да, верно… извиняюсь. Просто самочувствие пл"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Да, верно… извиняюсь. Просто самочувствие плохое." timeout 60.0
        assert "Да, верно… извиняюсь. Просто самочувствие плохое."
    testcase d_0437:
        description "chapters/4/script-ch4_3.rpy:490 Вот же балбес… Я тут посмотрю за тобой."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Вот же балбес… Я тут посмотрю за тобой." timeout 60.0
        assert "Вот же балбес… Я тут посмотрю за тобой."
    testcase d_0438:
        description "chapters/4/script-ch4_3.rpy:493 Вот только классный журнал придётся написать"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Вот только классный журнал придётся написать как следует, понял?" timeout 60.0
        assert "Вот только классный журнал придётся написать как следует, понял?"
    testcase d_0439:
        description "chapters/4/script-ch4_3.rpy:496 У-у."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "У-у." timeout 60.0
        assert "У-у."
    testcase d_0440:
        description "chapters/4/script-ch4_3.rpy:499 Ну-у же, не витай в облаках. Пиши скорей, Хи"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Ну-у же, не витай в облаках. Пиши скорей, Хирага-кун. Ведь домой нам идти вместе, не так ли?" timeout 60.0
        assert "Ну-у же, не витай в облаках. Пиши скорей, Хирага-кун. Ведь домой нам идти вместе, не так ли?"
    testcase d_0441:
        description "chapters/4/script-ch4_3.rpy:518 Слушай, уж с таким рвением и классный журнал"
        $ qa_reset_state()
        run Jump("ch4_3_242")
        advance until "Слушай, уж с таким рвением и классный журнал за меня напишешь!" timeout 60.0
        assert "Слушай, уж с таким рвением и классный журнал за меня напишешь!"
    testcase d_0442:
        description "chapters/4/script-ch4_3.rpy:524 Ну уж нет! Это нечестно — почему одна я всё "
        $ qa_reset_state()
        run Jump("ch4_3_242")
        advance until "Ну уж нет! Это нечестно — почему одна я всё тянуть должна!?" timeout 60.0
        assert "Ну уж нет! Это нечестно — почему одна я всё тянуть должна!?"
    testcase d_0443:
        description "chapters/4/script-ch4_3.rpy:538 Я, тут сказать, не в полном порядке… В медпу"
        $ qa_reset_state()
        run Jump("ch4_3_243")
        advance until "Я, тут сказать, не в полном порядке… В медпункт отпустите?" timeout 60.0
        assert "Я, тут сказать, не в полном порядке… В медпункт отпустите?"
    testcase d_0444:
        description "chapters/4/script-ch4_3.rpy:541 Хм-м, но во сне ты бормотал довольно бодро. "
        $ qa_reset_state()
        run Jump("ch4_3_243")
        advance until "Хм-м, но во сне ты бормотал довольно бодро. К тому же, вроде, тебе снились девчонки вокруг." timeout 60.0
        assert "Хм-м, но во сне ты бормотал довольно бодро. К тому же, вроде, тебе снились девчонки вокруг."
    testcase d_0445:
        description "chapters/4/script-ch4_3.rpy:544 С-серьёзно?!"
        $ qa_reset_state()
        run Jump("ch4_3_243")
        advance until "С-серьёзно?!" timeout 60.0
        assert "С-серьёзно?!"
    testcase d_0446:
        description "chapters/4/script-ch4_3.rpy:547 Угу, так что… Просьба отклонена."
        $ qa_reset_state()
        run Jump("ch4_3_243")
        advance until "Угу, так что… Просьба отклонена." timeout 60.0
        assert "Угу, так что… Просьба отклонена."
    testcase d_0447:
        description "chapters/4/script-ch4_3.rpy:555 Кстати, какой нынче день? Вроде бы пятница?"
        $ qa_reset_state()
        run Jump("ch4_3_244")
        advance until "Кстати, какой нынче день? Вроде бы пятница?" timeout 60.0
        assert "Кстати, какой нынче день? Вроде бы пятница?"
    testcase d_0448:
        description "chapters/4/script-ch4_3.rpy:558 Понедельник, конечно же. Неужели всё так пло"
        $ qa_reset_state()
        run Jump("ch4_3_244")
        advance until "Понедельник, конечно же. Неужели всё так плохо, Хирага-кун?" timeout 60.0
        assert "Понедельник, конечно же. Неужели всё так плохо, Хирага-кун?"
    testcase d_0449:
        description "chapters/4/script-ch4_3.rpy:568 ………………"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "………………" timeout 60.0
        assert "………………"
    testcase d_0450:
        description "chapters/4/script-ch4_3.rpy:574 Ну вот, так ведь можно?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Ну вот, так ведь можно?" timeout 60.0
        assert "Ну вот, так ведь можно?"
    testcase d_0451:
        description "chapters/4/script-ch4_3.rpy:577 Ну, посмотрим… Хм, так сойдёт? Хотя в журнал"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Ну, посмотрим… Хм, так сойдёт? Хотя в журнале у тебя всё враньё." timeout 60.0
        assert "Ну, посмотрим… Хм, так сойдёт? Хотя в журнале у тебя всё враньё."
    testcase d_0452:
        description "chapters/4/script-ch4_3.rpy:580 Так то оно так — весь день-то проспал."
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Так то оно так — весь день-то проспал." timeout 60.0
        assert "Так то оно так — весь день-то проспал."
    testcase d_0453:
        description "chapters/4/script-ch4_3.rpy:583 А завтра будь поосторожнее. Учитель и так по"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "А завтра будь поосторожнее. Учитель и так постоянно тебя предупреждает." timeout 60.0
        assert "А завтра будь поосторожнее. Учитель и так постоянно тебя предупреждает."
    testcase d_0454:
        description "chapters/4/script-ch4_3.rpy:586 Так точно."
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Так точно." timeout 60.0
        assert "Так точно."
    testcase d_0455:
        description "chapters/4/script-ch4_3.rpy:589 А вот такого Хирагу-куна ждёт наказание!"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "А вот такого Хирагу-куна ждёт наказание!" timeout 60.0
        assert "А вот такого Хирагу-куна ждёт наказание!"
    testcase d_0456:
        description "chapters/4/script-ch4_3.rpy:597 Н-наказание!? …Стоп, а это что?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Н-наказание!? …Стоп, а это что?" timeout 60.0
        assert "Н-наказание!? …Стоп, а это что?"
    testcase d_0457:
        description "chapters/4/script-ch4_3.rpy:600 Ну разве самому не нравится? Наказание."
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Ну разве самому не нравится? Наказание." timeout 60.0
        assert "Ну разве самому не нравится? Наказание."
    testcase d_0458:
        description "chapters/4/script-ch4_3.rpy:603 Так ведь Луиза-сан говорила: от наказаний ты"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Так ведь Луиза-сан говорила: от наказаний ты, мол, в восторге." timeout 60.0
        assert "Так ведь Луиза-сан говорила: от наказаний ты, мол, в восторге."
    testcase d_0459:
        description "chapters/4/script-ch4_3.rpy:606 Луиза-сан? Кто это?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Луиза-сан? Кто это?" timeout 60.0
        assert "Луиза-сан? Кто это?"
    testcase d_0460:
        description "chapters/4/script-ch4_3.rpy:609 А, кто бы это мог быть?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "А, кто бы это мог быть?" timeout 60.0
        assert "А, кто бы это мог быть?"
    testcase d_0461:
        description "chapters/4/script-ch4_3.rpy:612 Т-т-так это что за сфера из света?!"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Т-т-так это что за сфера из света?!" timeout 60.0
        assert "Т-т-так это что за сфера из света?!"
    testcase d_0462:
        description "chapters/4/script-ch4_3.rpy:615 Ну-у… магия?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Ну-у… магия?" timeout 60.0
        assert "Ну-у… магия?"
    testcase d_0463:
        description "chapters/4/script-ch4_3.rpy:618 М-магия?! Погоди, Харуна!! Прекрати!!!"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "М-магия?! Погоди, Харуна!! Прекрати!!!" timeout 60.0
        assert "М-магия?! Погоди, Харуна!! Прекрати!!!"
    testcase d_0464:
        description "chapters/4/script-ch4_3.rpy:624 Оговорки не принимаются!"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Оговорки не принимаются!" timeout 60.0
        assert "Оговорки не принимаются!"
    testcase d_0465:
        description "chapters/4/script-ch4_3.rpy:627 Уааааааа."
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Уааааааа." timeout 60.0
        assert "Уааааааа."
    testcase d_0466:
        description "chapters/4/script-ch4_3.rpy:643 Сайто? Что случилось? Дремала себе, а тут вд"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Сайто? Что случилось? Дремала себе, а тут вдруг как закричишь." timeout 60.0
        assert "Сайто? Что случилось? Дремала себе, а тут вдруг как закричишь."
    testcase d_0467:
        description "chapters/4/script-ch4_3.rpy:649 Где это я?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Где это я?" timeout 60.0
        assert "Где это я?"
    testcase d_0468:
        description "chapters/4/script-ch4_3.rpy:652 Мы ещё на тракте. А что за дело?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Мы ещё на тракте. А что за дело?" timeout 60.0
        assert "Мы ещё на тракте. А что за дело?"
    testcase d_0469:
        description "chapters/4/script-ch4_3.rpy:658 Сайто-сан, вы попрели! Какой же вам снился к"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Сайто-сан, вы попрели! Какой же вам снился кошмар?" timeout 60.0
        assert "Сайто-сан, вы попрели! Какой же вам снился кошмар?"
    testcase d_0470:
        description "chapters/4/script-ch4_3.rpy:664 Н-ни-ничего не случилось…"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Н-ни-ничего не случилось…" timeout 60.0
        assert "Н-ни-ничего не случилось…"
    testcase d_0471:
        description "chapters/4/script-ch4_3.rpy:669 И чего ж мне снилось такое? А Харуна — маг? "
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "И чего ж мне снилось такое? А Харуна — маг? Да такого быть не может…" timeout 60.0
        assert "И чего ж мне снилось такое? А Харуна — маг? Да такого быть не может…"
    testcase d_0472:
        description "chapters/4/script-ch4_3.rpy:671 Наверное, это всё просто спуталось в башке с"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Наверное, это всё просто спуталось в башке с привычными наказаниями Луизы." timeout 60.0
        assert "Наверное, это всё просто спуталось в башке с привычными наказаниями Луизы."
    testcase d_0473:
        description "chapters/4/script-ch4_3.rpy:677 …?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0474:
        description "chapters/4/script-ch4_3.rpy:679 Ладно, посплю ещё разок…"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Ладно, посплю ещё разок…" timeout 60.0
        assert "Ладно, посплю ещё разок…"
    testcase d_0475:
        description "chapters/4/script-ch4_3.rpy:684 ………………"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "………………" timeout 60.0
        assert "………………"
    testcase d_0476:
        description "chapters/4/script-ch4_4.rpy:53 Х-Харуна-сан. Пос-посмотрите на улицу."
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "Х-Харуна-сан. Пос-посмотрите на улицу." timeout 60.0
        assert "Х-Харуна-сан. Пос-посмотрите на улицу."
    testcase d_0477:
        description "chapters/4/script-ch4_4.rpy:59 Что случилось, Сиеста-сан?"
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "Что случилось, Сиеста-сан?" timeout 60.0
        assert "Что случилось, Сиеста-сан?"
    testcase d_0478:
        description "chapters/4/script-ch4_4.rpy:65 Уаа… Какая красота. Это и есть то самое…"
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "Уаа… Какая красота. Это и есть то самое…" timeout 60.0
        assert "Уаа… Какая красота. Это и есть то самое…"
    testcase d_0479:
        description "chapters/4/script-ch4_4.rpy:71 Да. Королевская столица, Тристания."
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "Да. Королевская столица, Тристания." timeout 60.0
        assert "Да. Королевская столица, Тристания."
    testcase d_0480:
        description "chapters/4/script-ch4_4.rpy:74 …Вот-вот, скоро и дворец."
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "…Вот-вот, скоро и дворец." timeout 60.0
        assert "…Вот-вот, скоро и дворец."
    testcase d_0481:
        description "chapters/4/script-ch4_4.rpy:76 Итак, мы благополучно прибыли в Тристанию."
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "Итак, мы благополучно прибыли в Тристанию." timeout 60.0
        assert "Итак, мы благополучно прибыли в Тристанию."
    testcase d_0482:
        description "chapters/4/script-ch4_4.rpy:99 Смотрите — до горизонта всё в сплошных здани"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Смотрите — до горизонта всё в сплошных зданиях и людях." timeout 60.0
        assert "Смотрите — до горизонта всё в сплошных зданиях и людях."
    testcase d_0483:
        description "chapters/4/script-ch4_4.rpy:105 Кажется, мы забрели прямо в мир из кино. Что"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Кажется, мы забрели прямо в мир из кино. Что улица такой сказочной красоты существует на самом деле… это как во сне." timeout 60.0
        assert "Кажется, мы забрели прямо в мир из кино. Что улица такой сказочной красоты существует на самом деле… это как во сне."
    testcase d_0484:
        description "chapters/4/script-ch4_4.rpy:111 Ну, когда я её впервые увидел, я ведь принял"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Ну, когда я её впервые увидел, я ведь принял её за какой-то тематический парк." timeout 60.0
        assert "Ну, когда я её впервые увидел, я ведь принял её за какой-то тематический парк."
    testcase d_0485:
        description "chapters/4/script-ch4_4.rpy:117 Тематический парк?"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Тематический парк?" timeout 60.0
        assert "Тематический парк?"
    testcase d_0486:
        description "chapters/4/script-ch4_4.rpy:123 Мм. Что-то вроде… парка, где пейзажи другого"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Мм. Что-то вроде… парка, где пейзажи другого мира сымитированы, что ли." timeout 60.0
        assert "Мм. Что-то вроде… парка, где пейзажи другого мира сымитированы, что ли."
    testcase d_0487:
        description "chapters/4/script-ch4_4.rpy:126 Вот как. Ваш мир, Сайто-сан, звучит довольно"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Вот как. Ваш мир, Сайто-сан, звучит довольно странным местом." timeout 60.0
        assert "Вот как. Ваш мир, Сайто-сан, звучит довольно странным местом."
    testcase d_0488:
        description "chapters/4/script-ch4_4.rpy:132 …Но всё же."
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "…Но всё же." timeout 60.0
        assert "…Но всё же."
    testcase d_0489:
        description "chapters/4/script-ch4_4.rpy:138 Но что?"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Но что?" timeout 60.0
        assert "Но что?"
    testcase d_0490:
        description "chapters/4/script-ch4_4.rpy:144 Я ведь и правда попала в другой мир… Вот так"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Я ведь и правда попала в другой мир… Вот так вот." timeout 60.0
        assert "Я ведь и правда попала в другой мир… Вот так вот."
    testcase d_0491:
        description "chapters/4/script-ch4_4.rpy:164 Всё хорошо, Харуна. Мы же рядом с тобой?"
        $ qa_reset_state()
        run Jump("ch4_4_248")
        advance until "Всё хорошо, Харуна. Мы же рядом с тобой?" timeout 60.0
        assert "Всё хорошо, Харуна. Мы же рядом с тобой?"
    testcase d_0492:
        description "chapters/4/script-ch4_4.rpy:170 Ты уж приди в себя. Какой позор, а?"
        $ qa_reset_state()
        run Jump("ch4_4_248")
        advance until "Ты уж приди в себя. Какой позор, а?" timeout 60.0
        assert "Ты уж приди в себя. Какой позор, а?"
    testcase d_0493:
        description "chapters/4/script-ch4_4.rpy:176 Не унывайте, Харуна-сан!"
        $ qa_reset_state()
        run Jump("ch4_4_248")
        advance until "Не унывайте, Харуна-сан!" timeout 60.0
        assert "Не унывайте, Харуна-сан!"
    testcase d_0494:
        description "chapters/4/script-ch4_4.rpy:182 Да… Спасибо."
        $ qa_reset_state()
        run Jump("ch4_4_248")
        advance until "Да… Спасибо." timeout 60.0
        assert "Да… Спасибо."
    testcase d_0495:
        description "chapters/4/script-ch4_4.rpy:195 Не переживай. Способ вернуться в мой мир Луи"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "Не переживай. Способ вернуться в мой мир Луиза для нас найдёт." timeout 60.0
        assert "Не переживай. Способ вернуться в мой мир Луиза для нас найдёт."
    testcase d_0496:
        description "chapters/4/script-ch4_4.rpy:201 Я-я?"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "Я-я?" timeout 60.0
        assert "Я-я?"
    testcase d_0497:
        description "chapters/4/script-ch4_4.rpy:207 Ты ведь не станешь искать?"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "Ты ведь не станешь искать?" timeout 60.0
        assert "Ты ведь не станешь искать?"
    testcase d_0498:
        description "chapters/4/script-ch4_4.rpy:213 Мм…"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0499:
        description "chapters/4/script-ch4_4.rpy:219 Я… я отыщу! С силами дома Вальер его обязате"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "Я… я отыщу! С силами дома Вальер его обязательно удастся найти." timeout 60.0
        assert "Я… я отыщу! С силами дома Вальер его обязательно удастся найти."
    testcase d_0500:
        description "chapters/4/script-ch4_4.rpy:225 Ну вот и славно, Харуна."
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "Ну вот и славно, Харуна." timeout 60.0
        assert "Ну вот и славно, Харуна."
    testcase d_0501:
        description "chapters/4/script-ch4_4.rpy:231 Да."
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0502:
        description "chapters/4/script-ch4_4.rpy:237 У-у."
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "У-у." timeout 60.0
        assert "У-у."
    testcase d_0503:
        description "chapters/4/script-ch4_4.rpy:249 Ничего, Харуна. Однажды всё обязательно устр"
        $ qa_reset_state()
        run Jump("ch4_4_250")
        advance until "Ничего, Харуна. Однажды всё обязательно устроится." timeout 60.0
        assert "Ничего, Харуна. Однажды всё обязательно устроится."
    testcase d_0504:
        description "chapters/4/script-ch4_4.rpy:255 А если не устроится?"
        $ qa_reset_state()
        run Jump("ch4_4_250")
        advance until "А если не устроится?" timeout 60.0
        assert "А если не устроится?"
    testcase d_0505:
        description "chapters/4/script-ch4_4.rpy:261 Устроится. Ты ведь удачлива настолько, что в"
        $ qa_reset_state()
        run Jump("ch4_4_250")
        advance until "Устроится. Ты ведь удачлива настолько, что встретила меня? Значит, и способ вернуться отыщется." timeout 60.0
        assert "Устроится. Ты ведь удачлива настолько, что встретила меня? Значит, и способ вернуться отыщется."
    testcase d_0506:
        description "chapters/4/script-ch4_4.rpy:267 Да… наверное…"
        $ qa_reset_state()
        run Jump("ch4_4_250")
        advance until "Да… наверное…" timeout 60.0
        assert "Да… наверное…"
    testcase d_0507:
        description "chapters/4/script-ch4_4.rpy:282 Ну да, что и говорить. Пока не вернёмся в св"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Ну да, что и говорить. Пока не вернёмся в свой мир, придётся жить в этом." timeout 60.0
        assert "Ну да, что и говорить. Пока не вернёмся в свой мир, придётся жить в этом."
    testcase d_0508:
        description "chapters/4/script-ch4_4.rpy:285 Не падай духом так сильно. Для начала нужно "
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Не падай духом так сильно. Для начала нужно привыкнуть к этому миру." timeout 60.0
        assert "Не падай духом так сильно. Для начала нужно привыкнуть к этому миру."
    testcase d_0509:
        description "chapters/4/script-ch4_4.rpy:291 Да…"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Да…" timeout 60.0
        assert "Да…"
    testcase d_0510:
        description "chapters/4/script-ch4_4.rpy:295 Приободрись, Харуна."
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Приободрись, Харуна." timeout 60.0
        assert "Приободрись, Харуна."
    testcase d_0511:
        description "chapters/4/script-ch4_4.rpy:301 Мы ведь не оставим Харуну-сан одну! Так что "
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Мы ведь не оставим Харуну-сан одну! Так что вам не о чем беспокоиться!" timeout 60.0
        assert "Мы ведь не оставим Харуну-сан одну! Так что вам не о чем беспокоиться!"
    testcase d_0512:
        description "chapters/4/script-ch4_4.rpy:307 Ну вот, раз уж вы выбрались в город, надо ос"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Ну вот, раз уж вы выбрались в город, надо осмотреть разные места… Иначе и вправду жалко будет." timeout 60.0
        assert "Ну вот, раз уж вы выбрались в город, надо осмотреть разные места… Иначе и вправду жалко будет."
    testcase d_0513:
        description "chapters/4/script-ch4_4.rpy:313 Да… Спасибо вам всем."
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Да… Спасибо вам всем." timeout 60.0
        assert "Да… Спасибо вам всем."
    testcase d_0514:
        description "chapters/4/script-ch4_4.rpy:318 До аудиенции с принцессой ещё есть время…"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "До аудиенции с принцессой ещё есть время…" timeout 60.0
        assert "До аудиенции с принцессой ещё есть время…"
    testcase d_0515:
        description "chapters/4/script-ch4_4.rpy:320 И мы решили немного погулять по Тристании."
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "И мы решили немного погулять по Тристании." timeout 60.0
        assert "И мы решили немного погулять по Тристании."
    testcase d_0516:
        description "chapters/4/script-ch4_4.rpy:325 Ну и что теперь делать, а?"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Ну и что теперь делать, а?" timeout 60.0
        assert "Ну и что теперь делать, а?"
    testcase d_0517:
        description "chapters/4/script-ch4_4.rpy:367 О-о, вот и Харуна. Она с головой ушла в витр"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "О-о, вот и Харуна. Она с головой ушла в витрину лавки." timeout 60.0
        assert "О-о, вот и Харуна. Она с головой ушла в витрину лавки."
    testcase d_0518:
        description "chapters/4/script-ch4_4.rpy:370 Как много тут всякого…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Как много тут всякого…" timeout 60.0
        assert "Как много тут всякого…"
    testcase d_0519:
        description "chapters/4/script-ch4_4.rpy:376 Добро пожаловать, барышня! Что-нибудь возьмё"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Добро пожаловать, барышня! Что-нибудь возьмёте?" timeout 60.0
        assert "Добро пожаловать, барышня! Что-нибудь возьмёте?"
    testcase d_0520:
        description "chapters/4/script-ch4_4.rpy:382 А-э… э-э-то… Ну… интересно, что там за красн"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "А-э… э-э-то… Ну… интересно, что там за красный плод." timeout 60.0
        assert "А-э… э-э-то… Ну… интересно, что там за красный плод."
    testcase d_0521:
        description "chapters/4/script-ch4_4.rpy:385 Мисси, это никакой не плод. Это пряность!"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Мисси, это никакой не плод. Это пряность!" timeout 60.0
        assert "Мисси, это никакой не плод. Это пряность!"
    testcase d_0522:
        description "chapters/4/script-ch4_4.rpy:391 Э-э, разве это не плод?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Э-э, разве это не плод?" timeout 60.0
        assert "Э-э, разве это не плод?"
    testcase d_0523:
        description "chapters/4/script-ch4_4.rpy:394 Только не говорите глупостей. Откусите хоть "
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Только не говорите глупостей. Откусите хоть разочек — из ушей дым пойдёт, до того острая пряность!" timeout 60.0
        assert "Только не говорите глупостей. Откусите хоть разочек — из ушей дым пойдёт, до того острая пряность!"
    testcase d_0524:
        description "chapters/4/script-ch4_4.rpy:400 А… значит, и правда не плод…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "А… значит, и правда не плод…" timeout 60.0
        assert "А… значит, и правда не плод…"
    testcase d_0525:
        description "chapters/4/script-ch4_4.rpy:406 Харуна. На что ты смотрела?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Харуна. На что ты смотрела?" timeout 60.0
        assert "Харуна. На что ты смотрела?"
    testcase d_0526:
        description "chapters/4/script-ch4_4.rpy:412 А, Хирага-кун! Смотри. Тут столько еды, како"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "А, Хирага-кун! Смотри. Тут столько еды, какой я ни разу не видела." timeout 60.0
        assert "А, Хирага-кун! Смотри. Тут столько еды, какой я ни разу не видела."
    testcase d_0527:
        description "chapters/4/script-ch4_4.rpy:415 Угу."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Угу." timeout 60.0
        assert "Угу."
    testcase d_0528:
        description "chapters/4/script-ch4_4.rpy:418 Раз вы этой пряности не знаете… не издалека "
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Раз вы этой пряности не знаете… не издалека ли к нам пожаловали, вы двое?" timeout 60.0
        assert "Раз вы этой пряности не знаете… не издалека ли к нам пожаловали, вы двое?"
    testcase d_0529:
        description "chapters/4/script-ch4_4.rpy:424 А-а, это…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "А-а, это…" timeout 60.0
        assert "А-а, это…"
    testcase d_0530:
        description "chapters/4/script-ch4_4.rpy:430 Да нет, мы просто с краёв чуть восточнее."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Да нет, мы просто с краёв чуть восточнее." timeout 60.0
        assert "Да нет, мы просто с краёв чуть восточнее."
    testcase d_0531:
        description "chapters/4/script-ch4_4.rpy:433 Ого, вот как. Далековато вам пришлось добира"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Ого, вот как. Далековато вам пришлось добираться. Что ж, спрашивайте о чём угодно." timeout 60.0
        assert "Ого, вот как. Далековато вам пришлось добираться. Что ж, спрашивайте о чём угодно."
    testcase d_0532:
        description "chapters/4/script-ch4_4.rpy:439 Хирага-кун, тут столько всего интересного."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Хирага-кун, тут столько всего интересного." timeout 60.0
        assert "Хирага-кун, тут столько всего интересного."
    testcase d_0533:
        description "chapters/4/script-ch4_4.rpy:445 Ты про разглядывание овощей?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Ты про разглядывание овощей?" timeout 60.0
        assert "Ты про разглядывание овощей?"
    testcase d_0534:
        description "chapters/4/script-ch4_4.rpy:448 Да. Даже просто представлять, что это за еда"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Да. Даже просто представлять, что это за еда и какой у неё вкус, уже забавно." timeout 60.0
        assert "Да. Даже просто представлять, что это за еда и какой у неё вкус, уже забавно."
    testcase d_0535:
        description "chapters/4/script-ch4_4.rpy:454 Ну что, попробуем чего-нибудь съесть?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Ну что, попробуем чего-нибудь съесть?" timeout 60.0
        assert "Ну что, попробуем чего-нибудь съесть?"
    testcase d_0536:
        description "chapters/4/script-ch4_4.rpy:460 Э, можно? Но у меня же нет денег."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Э, можно? Но у меня же нет денег." timeout 60.0
        assert "Э, можно? Но у меня же нет денег."
    testcase d_0537:
        description "chapters/4/script-ch4_4.rpy:466 А у меня, вообще-то, немного есть. Дядюшка, "
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "А у меня, вообще-то, немного есть. Дядюшка, какой из этих плодов посоветуешь?" timeout 60.0
        assert "А у меня, вообще-то, немного есть. Дядюшка, какой из этих плодов посоветуешь?"
    testcase d_0538:
        description "chapters/4/script-ch4_4.rpy:472 Ну что ж… из этих трёх…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Ну что ж… из этих трёх…" timeout 60.0
        assert "Ну что ж… из этих трёх…"
    testcase d_0539:
        description "chapters/4/script-ch4_4.rpy:474 Сказав это, дед вытащил три плода. И который"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Сказав это, дед вытащил три плода. И который же выбрать?" timeout 60.0
        assert "Сказав это, дед вытащил три плода. И который же выбрать?"
    testcase d_0540:
        description "chapters/4/script-ch4_4.rpy:494 Дядюшка, я возьму вон тот красный плод."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "Дядюшка, я возьму вон тот красный плод." timeout 60.0
        assert "Дядюшка, я возьму вон тот красный плод."
    testcase d_0541:
        description "chapters/4/script-ch4_4.rpy:498 Вот, держи."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "Вот, держи." timeout 60.0
        assert "Вот, держи."
    testcase d_0542:
        description "chapters/4/script-ch4_4.rpy:502 Спасибо, Хирага-кун. Ну, попробуем."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "Спасибо, Хирага-кун. Ну, попробуем." timeout 60.0
        assert "Спасибо, Хирага-кун. Ну, попробуем."
    testcase d_0543:
        description "chapters/4/script-ch4_4.rpy:504 Интересно, какой он на вкус…"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "Интересно, какой он на вкус…" timeout 60.0
        assert "Интересно, какой он на вкус…"
    testcase d_0544:
        description "chapters/4/script-ch4_4.rpy:510 Хм, а он кислый."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "Хм, а он кислый." timeout 60.0
        assert "Хм, а он кислый."
    testcase d_0545:
        description "chapters/4/script-ch4_4.rpy:516 Уа, и верно. Совсем не то, что я себе предст"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "Уа, и верно. Совсем не то, что я себе представлял." timeout 60.0
        assert "Уа, и верно. Совсем не то, что я себе представлял."
    testcase d_0546:
        description "chapters/4/script-ch4_4.rpy:522 Да, чудеса да и только…"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "Да, чудеса да и только…" timeout 60.0
        assert "Да, чудеса да и только…"
    testcase d_0547:
        description "chapters/4/script-ch4_4.rpy:532 Дядюшка, я возьму вон тот зелёный плод."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "Дядюшка, я возьму вон тот зелёный плод." timeout 60.0
        assert "Дядюшка, я возьму вон тот зелёный плод."
    testcase d_0548:
        description "chapters/4/script-ch4_4.rpy:536 Вот, держи."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "Вот, держи." timeout 60.0
        assert "Вот, держи."
    testcase d_0549:
        description "chapters/4/script-ch4_4.rpy:540 Спасибо, Хирага-кун. Ну, попробуем."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "Спасибо, Хирага-кун. Ну, попробуем." timeout 60.0
        assert "Спасибо, Хирага-кун. Ну, попробуем."
    testcase d_0550:
        description "chapters/4/script-ch4_4.rpy:542 Интересно, какой он на вкус…"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "Интересно, какой он на вкус…" timeout 60.0
        assert "Интересно, какой он на вкус…"
    testcase d_0551:
        description "chapters/4/script-ch4_4.rpy:548 Хм, а он сладкий."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "Хм, а он сладкий." timeout 60.0
        assert "Хм, а он сладкий."
    testcase d_0552:
        description "chapters/4/script-ch4_4.rpy:554 Уа, и верно. Совсем не то, что я себе предст"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "Уа, и верно. Совсем не то, что я себе представлял." timeout 60.0
        assert "Уа, и верно. Совсем не то, что я себе представлял."
    testcase d_0553:
        description "chapters/4/script-ch4_4.rpy:560 Да, чудеса да и только…"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "Да, чудеса да и только…" timeout 60.0
        assert "Да, чудеса да и только…"
    testcase d_0554:
        description "chapters/4/script-ch4_4.rpy:570 Дядюшка, я возьму вон тот жёлтый плод."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "Дядюшка, я возьму вон тот жёлтый плод." timeout 60.0
        assert "Дядюшка, я возьму вон тот жёлтый плод."
    testcase d_0555:
        description "chapters/4/script-ch4_4.rpy:574 Вот, держи."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "Вот, держи." timeout 60.0
        assert "Вот, держи."
    testcase d_0556:
        description "chapters/4/script-ch4_4.rpy:578 Спасибо, Хирага-кун. Ну, попробуем."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "Спасибо, Хирага-кун. Ну, попробуем." timeout 60.0
        assert "Спасибо, Хирага-кун. Ну, попробуем."
    testcase d_0557:
        description "chapters/4/script-ch4_4.rpy:580 Интересно, какой он на вкус…"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "Интересно, какой он на вкус…" timeout 60.0
        assert "Интересно, какой он на вкус…"
    testcase d_0558:
        description "chapters/4/script-ch4_4.rpy:586 Хм, что-то серединка сделалась как желе."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "Хм, что-то серединка сделалась как желе." timeout 60.0
        assert "Хм, что-то серединка сделалась как желе."
    testcase d_0559:
        description "chapters/4/script-ch4_4.rpy:592 Уа, и верно. Совсем не то, что я себе предст"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "Уа, и верно. Совсем не то, что я себе представлял." timeout 60.0
        assert "Уа, и верно. Совсем не то, что я себе представлял."
    testcase d_0560:
        description "chapters/4/script-ch4_4.rpy:598 Да, чудеса да и только…"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "Да, чудеса да и только…" timeout 60.0
        assert "Да, чудеса да и только…"
    testcase d_0561:
        description "chapters/4/script-ch4_4.rpy:609 Но и это, пожалуй, по-своему вкусно."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "Но и это, пожалуй, по-своему вкусно." timeout 60.0
        assert "Но и это, пожалуй, по-своему вкусно."
    testcase d_0562:
        description "chapters/4/script-ch4_4.rpy:615 Правда?"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "Правда?" timeout 60.0
        assert "Правда?"
    testcase d_0563:
        description "chapters/4/script-ch4_4.rpy:621 Да."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0564:
        description "chapters/4/script-ch4_4.rpy:627 Ну и славно."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "Ну и славно." timeout 60.0
        assert "Ну и славно."
    testcase d_0565:
        description "chapters/4/script-ch4_4.rpy:633 Спасибо, Хирага-кун!"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "Спасибо, Хирага-кун!" timeout 60.0
        assert "Спасибо, Хирага-кун!"
    testcase d_0566:
        description "chapters/4/script-ch4_4.rpy:636 Кстати, вы двое, похоже, сильно дружите… Вы "
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "Кстати, вы двое, похоже, сильно дружите… Вы не муж с женой?" timeout 60.0
        assert "Кстати, вы двое, похоже, сильно дружите… Вы не муж с женой?"
    testcase d_0567:
        description "chapters/4/script-ch4_4.rpy:642 Э-э!? Н-нет, ничего подобного, совсем!!"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "Э-э!? Н-нет, ничего подобного, совсем!!" timeout 60.0
        assert "Э-э!? Н-нет, ничего подобного, совсем!!"
    testcase d_0568:
        description "chapters/4/script-ch4_4.rpy:648 Ну, хватит, дядюшка!!"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "Ну, хватит, дядюшка!!" timeout 60.0
        assert "Ну, хватит, дядюшка!!"
    testcase d_0569:
        description "chapters/4/script-ch4_4.rpy:651 Ха-ха-ха… Молодость — хорошая штука, ничего "
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "Ха-ха-ха… Молодость — хорошая штука, ничего не скажешь!" timeout 60.0
        assert "Ха-ха-ха… Молодость — хорошая штука, ничего не скажешь!"
    testcase d_0570:
        description "chapters/4/script-ch4_4.rpy:657 Хе-хе-хе-хе…"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "Хе-хе-хе-хе…" timeout 60.0
        assert "Хе-хе-хе-хе…"
    testcase d_0571:
        description "chapters/4/script-ch4_4.rpy:671 Вон и Луиза… И, кажется, она изо всех сил за"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "Вон и Луиза… И, кажется, она изо всех сил заглядывает в витрину лавки." timeout 60.0
        assert "Вон и Луиза… И, кажется, она изо всех сил заглядывает в витрину лавки."
    testcase d_0572:
        description "chapters/4/script-ch4_4.rpy:677 Пя-ялюсь…"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "Пя-ялюсь…" timeout 60.0
        assert "Пя-ялюсь…"
    testcase d_0573:
        description "chapters/4/script-ch4_4.rpy:682 Что она там так сосредоточенно рассматривает"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "Что она там так сосредоточенно рассматривает? Надо бы незаметно подглядеть." timeout 60.0
        assert "Что она там так сосредоточенно рассматривает? Надо бы незаметно подглядеть."
    testcase d_0574:
        description "chapters/4/script-ch4_4.rpy:685 Пя-ялюсь…"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "Пя-ялюсь…" timeout 60.0
        assert "Пя-ялюсь…"
    testcase d_0575:
        description "chapters/4/script-ch4_4.rpy:687 Сама лавка… обычная лавка. В витрине расстав"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "Сама лавка… обычная лавка. В витрине расставлены бутыли с жидкостью." timeout 60.0
        assert "Сама лавка… обычная лавка. В витрине расставлены бутыли с жидкостью."
    testcase d_0576:
        description "chapters/4/script-ch4_4.rpy:689 М-м. Что там за жидкость…"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "М-м. Что там за жидкость…" timeout 60.0
        assert "М-м. Что там за жидкость…"
    testcase d_0577:
        description "chapters/4/script-ch4_4.rpy:691 По размеру тех бутылей — это не пряность и н"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "По размеру тех бутылей — это не пряность и не приправа, а без сомнения… лекарство. Точно." timeout 60.0
        assert "По размеру тех бутылей — это не пряность и не приправа, а без сомнения… лекарство. Точно."
    testcase d_0578:
        description "chapters/4/script-ch4_4.rpy:708 Приворотное зелье? Да нет, постой. На кого е"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1373")
        advance until "Приворотное зелье? Да нет, постой. На кого его использовать, спрашивается?" timeout 60.0
        assert "Приворотное зелье? Да нет, постой. На кого его использовать, спрашивается?"
    testcase d_0579:
        description "chapters/4/script-ch4_4.rpy:710 Э? Может быть, — на меня? Не может быть тако"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1373")
        advance until "Э? Может быть, — на меня? Не может быть такого. Возьми себя в руки, я." timeout 60.0
        assert "Э? Может быть, — на меня? Не может быть такого. Возьми себя в руки, я."
    testcase d_0580:
        description "chapters/4/script-ch4_4.rpy:717 Лекарство от простуды? А Луиза что, сейчас б"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1374")
        advance until "Лекарство от простуды? А Луиза что, сейчас болеет?" timeout 60.0
        assert "Лекарство от простуды? А Луиза что, сейчас болеет?"
    testcase d_0581:
        description "chapters/4/script-ch4_4.rpy:719 Неужели, она больна, но молчит, так как на н"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1374")
        advance until "Неужели, она больна, но молчит, так как на ней лежит важная миссия?" timeout 60.0
        assert "Неужели, она больна, но молчит, так как на ней лежит важная миссия?"
    testcase d_0582:
        description "chapters/4/script-ch4_4.rpy:721 Уа, это плохо. Держись, Луиза!"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1374")
        advance until "Уа, это плохо. Держись, Луиза!" timeout 60.0
        assert "Уа, это плохо. Держись, Луиза!"
    testcase d_0583:
        description "chapters/4/script-ch4_4.rpy:728 Лекарство для горла? Неужели у неё так болел"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1375")
        advance until "Лекарство для горла? Неужели у неё так болело горло?" timeout 60.0
        assert "Лекарство для горла? Неужели у неё так болело горло?"
    testcase d_0584:
        description "chapters/4/script-ch4_4.rpy:730 Ведь она каждый день только и делает, что ру"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1375")
        advance until "Ведь она каждый день только и делает, что ругается на меня. Может, горло и вправду болит…" timeout 60.0
        assert "Ведь она каждый день только и делает, что ругается на меня. Может, горло и вправду болит…"
    testcase d_0585:
        description "chapters/4/script-ch4_4.rpy:732 Если так подумать, совесть начинает грызть…"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1375")
        advance until "Если так подумать, совесть начинает грызть…" timeout 60.0
        assert "Если так подумать, совесть начинает грызть…"
    testcase d_0586:
        description "chapters/4/script-ch4_4.rpy:743 …Сайто."
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "…Сайто." timeout 60.0
        assert "…Сайто."
    testcase d_0587:
        description "chapters/4/script-ch4_4.rpy:745 Луиза…"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Луиза…" timeout 60.0
        assert "Луиза…"
    testcase d_0588:
        description "chapters/4/script-ch4_4.rpy:751 Сайто!"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Сайто!" timeout 60.0
        assert "Сайто!"
    testcase d_0589:
        description "chapters/4/script-ch4_4.rpy:757 Д-да-да!! Ч-что вдруг орешь? Меня вон напуга"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Д-да-да!! Ч-что вдруг орешь? Меня вон напугала!" timeout 60.0
        assert "Д-да-да!! Ч-что вдруг орешь? Меня вон напугала!"
    testcase d_0590:
        description "chapters/4/script-ch4_4.rpy:763 Это я тут перепугалась. Чего это ты у меня з"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Это я тут перепугалась. Чего это ты у меня за спиной бормочешь?" timeout 60.0
        assert "Это я тут перепугалась. Чего это ты у меня за спиной бормочешь?"
    testcase d_0591:
        description "chapters/4/script-ch4_4.rpy:769 Сайто, неужели у тебя тоже такая привычка?"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Сайто, неужели у тебя тоже такая привычка?" timeout 60.0
        assert "Сайто, неужели у тебя тоже такая привычка?"
    testcase d_0592:
        description "chapters/4/script-ch4_4.rpy:775 Н-нет, просто… ты так пристально смотрела на"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Н-нет, просто… ты так пристально смотрела на то зелье, что я задумался, что это за зелье." timeout 60.0
        assert "Н-нет, просто… ты так пристально смотрела на то зелье, что я задумался, что это за зелье."
    testcase d_0593:
        description "chapters/4/script-ch4_4.rpy:781 Л-лекарство? Д-да что там за лекарство, всё "
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Л-лекарство? Д-да что там за лекарство, всё равно!" timeout 60.0
        assert "Л-лекарство? Д-да что там за лекарство, всё равно!"
    testcase d_0594:
        description "chapters/4/script-ch4_4.rpy:787 Да нет, интересно же, чего это тебе хочется."
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Да нет, интересно же, чего это тебе хочется." timeout 60.0
        assert "Да нет, интересно же, чего это тебе хочется."
    testcase d_0595:
        description "chapters/4/script-ch4_4.rpy:793 Не хочу. Совершенно не нужно."
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Не хочу. Совершенно не нужно." timeout 60.0
        assert "Не хочу. Совершенно не нужно."
    testcase d_0596:
        description "chapters/4/script-ch4_4.rpy:799 …Такое ощущение, что всему конец, да."
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "…Такое ощущение, что всему конец, да." timeout 60.0
        assert "…Такое ощущение, что всему конец, да."
    testcase d_0597:
        description "chapters/4/script-ch4_4.rpy:805 Ха?"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0598:
        description "chapters/4/script-ch4_4.rpy:811 Да вот, просто прочёл надпись на той бутыли…"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Да вот, просто прочёл надпись на той бутыли… Фу-у… Такие дела — сплошная трата сил." timeout 60.0
        assert "Да вот, просто прочёл надпись на той бутыли… Фу-у… Такие дела — сплошная трата сил."
    testcase d_0599:
        description "chapters/4/script-ch4_4.rpy:817 Ч-что!?"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Ч-что!?" timeout 60.0
        assert "Ч-что!?"
    testcase d_0600:
        description "chapters/4/script-ch4_4.rpy:823 Эй, Дельф. Ты разве понимаешь, что там за ле"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Эй, Дельф. Ты разве понимаешь, что там за лекарство?" timeout 60.0
        assert "Эй, Дельф. Ты разве понимаешь, что там за лекарство?"
    testcase d_0601:
        description "chapters/4/script-ch4_4.rpy:829 Дерфлингер…"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Дерфлингер…" timeout 60.0
        assert "Дерфлингер…"
    testcase d_0602:
        description "chapters/4/script-ch4_4.rpy:835 Ха?"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0603:
        description "chapters/4/script-ch4_4.rpy:842 Какое наказание тебе больше по нраву? Превра"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Какое наказание тебе больше по нраву? Превратиться в кусок железа? Или, может, дно морское?" timeout 60.0
        assert "Какое наказание тебе больше по нраву? Превратиться в кусок железа? Или, может, дно морское?"
    testcase d_0604:
        description "chapters/4/script-ch4_4.rpy:848 А-а, я, я ничего не видел и ничего не знаю. "
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "А-а, я, я ничего не видел и ничего не знаю. Виноват я, напарник." timeout 60.0
        assert "А-а, я, я ничего не видел и ничего не знаю. Виноват я, напарник."
    testcase d_0605:
        description "chapters/4/script-ch4_4.rpy:854 Да, вот так-то и надо."
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Да, вот так-то и надо." timeout 60.0
        assert "Да, вот так-то и надо."
    testcase d_0606:
        description "chapters/4/script-ch4_4.rpy:860 Вот уж чудные вы люди. Кто знает, кто не зна"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Вот уж чудные вы люди. Кто знает, кто не знает… А в итоге, что это за лекарство?" timeout 60.0
        assert "Вот уж чудные вы люди. Кто знает, кто не знает… А в итоге, что это за лекарство?"
    testcase d_0607:
        description "chapters/4/script-ch4_4.rpy:866 Сайто! Ты можешь и не знать!"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Сайто! Ты можешь и не знать!" timeout 60.0
        assert "Сайто! Ты можешь и не знать!"
    testcase d_0608:
        description "chapters/4/script-ch4_4.rpy:872 Само собой, не рассказишь напарнику, что это"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Само собой, не рассказишь напарнику, что это зелье для увеличения груди." timeout 60.0
        assert "Само собой, не рассказишь напарнику, что это зелье для увеличения груди."
    testcase d_0609:
        description "chapters/4/script-ch4_4.rpy:878 Ты что-то сказал!?"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Ты что-то сказал!?" timeout 60.0
        assert "Ты что-то сказал!?"
    testcase d_0610:
        description "chapters/4/script-ch4_4.rpy:884 Нет-нет, совершенно ничего."
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Нет-нет, совершенно ничего." timeout 60.0
        assert "Нет-нет, совершенно ничего."
    testcase d_0611:
        description "chapters/4/script-ch4_4.rpy:900 А… Сайто-сан!!"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "А… Сайто-сан!!" timeout 60.0
        assert "А… Сайто-сан!!"
    testcase d_0612:
        description "chapters/4/script-ch4_4.rpy:909 О, Сиеста. И как ты меня так быстро нашла?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "О, Сиеста. И как ты меня так быстро нашла?" timeout 60.0
        assert "О, Сиеста. И как ты меня так быстро нашла?"
    testcase d_0613:
        description "chapters/4/script-ch4_4.rpy:915 Просто. Ваша одежда, Сайто-сан, невероятно з"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Просто. Ваша одежда, Сайто-сан, невероятно заметная." timeout 60.0
        assert "Просто. Ваша одежда, Сайто-сан, невероятно заметная."
    testcase d_0614:
        description "chapters/4/script-ch4_4.rpy:921 А… точно. Других-то в таком облачении и впра"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "А… точно. Других-то в таком облачении и вправду не найти." timeout 60.0
        assert "А… точно. Других-то в таком облачении и вправду не найти."
    testcase d_0615:
        description "chapters/4/script-ch4_4.rpy:927 Вот именно! Я где бы ни была, уверенно найду"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Вот именно! Я где бы ни была, уверенно найду Сайто-сана сразу же." timeout 60.0
        assert "Вот именно! Я где бы ни была, уверенно найду Сайто-сана сразу же."
    testcase d_0616:
        description "chapters/4/script-ch4_4.rpy:933 П-правда?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "П-правда?" timeout 60.0
        assert "П-правда?"
    testcase d_0617:
        description "chapters/4/script-ch4_4.rpy:939 Сайто-сан. Вообще-то это у меня не первый ви"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Сайто-сан. Вообще-то это у меня не первый визит в Тристанию." timeout 60.0
        assert "Сайто-сан. Вообще-то это у меня не первый визит в Тристанию."
    testcase d_0618:
        description "chapters/4/script-ch4_4.rpy:945 Э, правда?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Э, правда?" timeout 60.0
        assert "Э, правда?"
    testcase d_0619:
        description "chapters/4/script-ch4_4.rpy:949 Да, у моего дяди здесь, в Тристании, есть та"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Да, у моего дяди здесь, в Тристании, есть таверна, так что я несколько раз бывала у него в гостях." timeout 60.0
        assert "Да, у моего дяди здесь, в Тристании, есть таверна, так что я несколько раз бывала у него в гостях."
    testcase d_0620:
        description "chapters/4/script-ch4_4.rpy:952 Угу."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Угу." timeout 60.0
        assert "Угу."
    testcase d_0621:
        description "chapters/4/script-ch4_4.rpy:958 Если представится случай, туда бы хотелось с"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Если представится случай, туда бы хотелось сходить, но в этот раз, похоже, не будет времени." timeout 60.0
        assert "Если представится случай, туда бы хотелось сходить, но в этот раз, похоже, не будет времени."
    testcase d_0622:
        description "chapters/4/script-ch4_4.rpy:964 Прости. Пришлось затащить тебя в такое горяч"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Прости. Пришлось затащить тебя в такое горячее время." timeout 60.0
        assert "Прости. Пришлось затащить тебя в такое горячее время."
    testcase d_0623:
        description "chapters/4/script-ch4_4.rpy:970 Ни в коем случае. Это я сама по своей воле с"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Ни в коем случае. Это я сама по своей воле сюда увязалась. Меня это ничуть не смущает." timeout 60.0
        assert "Ни в коем случае. Это я сама по своей воле сюда увязалась. Меня это ничуть не смущает."
    testcase d_0624:
        description "chapters/4/script-ch4_4.rpy:976 А теперь лучше — Сайто-сан, как вам эта Трис"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "А теперь лучше — Сайто-сан, как вам эта Тристания?" timeout 60.0
        assert "А теперь лучше — Сайто-сан, как вам эта Тристания?"
    testcase d_0625:
        description "chapters/4/script-ch4_4.rpy:996 Честно: просто думаю — какой большой город."
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "Честно: просто думаю — какой большой город." timeout 60.0
        assert "Честно: просто думаю — какой большой город."
    testcase d_0626:
        description "chapters/4/script-ch4_4.rpy:1002 Не правда ли? В первый раз, когда я сюда при"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "Не правда ли? В первый раз, когда я сюда приехала, я совсем потерялась." timeout 60.0
        assert "Не правда ли? В первый раз, когда я сюда приехала, я совсем потерялась."
    testcase d_0627:
        description "chapters/4/script-ch4_4.rpy:1005 Теперь я уже могу гулять без ошибок, но до т"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "Теперь я уже могу гулять без ошибок, но до того было трудно." timeout 60.0
        assert "Теперь я уже могу гулять без ошибок, но до того было трудно."
    testcase d_0628:
        description "chapters/4/script-ch4_4.rpy:1011 Уа, если даже ты заплутаешь, Сиеста, лучше м"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "Уа, если даже ты заплутаешь, Сиеста, лучше мне не отлучаться слишком далеко." timeout 60.0
        assert "Уа, если даже ты заплутаешь, Сиеста, лучше мне не отлучаться слишком далеко."
    testcase d_0629:
        description "chapters/4/script-ch4_4.rpy:1017 Не грустите. Сайто-сана я как-нибудь всегда "
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "Не грустите. Сайто-сана я как-нибудь всегда найду." timeout 60.0
        assert "Не грустите. Сайто-сана я как-нибудь всегда найду."
    testcase d_0630:
        description "chapters/4/script-ch4_4.rpy:1030 Меньше, чем я думал."
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1379")
        advance until "Меньше, чем я думал." timeout 60.0
        assert "Меньше, чем я думал."
    testcase d_0631:
        description "chapters/4/script-ch4_4.rpy:1036 Правда? Я слышала, что это третий или четвёр"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1379")
        advance until "Правда? Я слышала, что это третий или четвёртый по величине город в Халкегинии." timeout 60.0
        assert "Правда? Я слышала, что это третий или четвёртый по величине город в Халкегинии."
    testcase d_0632:
        description "chapters/4/script-ch4_4.rpy:1042 А, нет, я о том, что в городах моего мира ма"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1379")
        advance until "А, нет, я о том, что в городах моего мира масштаб куда грандиознее." timeout 60.0
        assert "А, нет, я о том, что в городах моего мира масштаб куда грандиознее."
    testcase d_0633:
        description "chapters/4/script-ch4_4.rpy:1048 Так оно и есть… Я даже представить не могу г"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1379")
        advance until "Так оно и есть… Я даже представить не могу город больше Тристании." timeout 60.0
        assert "Так оно и есть… Я даже представить не могу город больше Тристании."
    testcase d_0634:
        description "chapters/4/script-ch4_4.rpy:1061 А наоборот — как тебе, Сиеста?"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1380")
        advance until "А наоборот — как тебе, Сиеста?" timeout 60.0
        assert "А наоборот — как тебе, Сиеста?"
    testcase d_0635:
        description "chapters/4/script-ch4_4.rpy:1067 Я… насчёт меня? Что ж…"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1380")
        advance until "Я… насчёт меня? Что ж…" timeout 60.0
        assert "Я… насчёт меня? Что ж…"
    testcase d_0636:
        description "chapters/4/script-ch4_4.rpy:1073 Он живой, шумный, и я его люблю. Даже как-то"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1380")
        advance until "Он живой, шумный, и я его люблю. Даже как-то самому становится весело." timeout 60.0
        assert "Он живой, шумный, и я его люблю. Даже как-то самому становится весело."
    testcase d_0637:
        description "chapters/4/script-ch4_4.rpy:1079 Ага, так и есть."
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1380")
        advance until "Ага, так и есть." timeout 60.0
        assert "Ага, так и есть."
    testcase d_0638:
        description "chapters/4/script-ch4_4.rpy:1090 Кстати, вот недалеко есть место, где продают"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1381")
        advance until "Кстати, вот недалеко есть место, где продают замечательные фрукты." timeout 60.0
        assert "Кстати, вот недалеко есть место, где продают замечательные фрукты."
    testcase d_0639:
        description "chapters/4/script-ch4_4.rpy:1096 Сайто-сан, не хотите пройти вместе?"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1381")
        advance until "Сайто-сан, не хотите пройти вместе?" timeout 60.0
        assert "Сайто-сан, не хотите пройти вместе?"
    testcase d_0640:
        description "chapters/4/script-ch4_4.rpy:1102 А, это хорошо."
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1381")
        advance until "А, это хорошо." timeout 60.0
        assert "А, это хорошо."
    testcase d_0641:
        description "chapters/4/script-ch4_4.rpy:1108 Тогда пойдём вместе."
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1381")
        advance until "Тогда пойдём вместе." timeout 60.0
        assert "Тогда пойдём вместе."
    testcase d_0642:
        description "chapters/4/script-ch4_4.rpy:1114 Да."
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1381")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0643:
        description "chapters/4/script-ch4_4.rpy:1129 Похоже, здесь никого нет."
        $ qa_reset_state()
        run Jump("date_street_ch4_4")
        advance until "Похоже, здесь никого нет." timeout 60.0
        assert "Похоже, здесь никого нет."
    testcase d_0644:
        description "chapters/4/script-ch4_4.rpy:1134 Ну, делать тут всё равно нечего, так что пок"
        $ qa_reset_state()
        run Jump("date_street_ch4_4")
        advance until "Ну, делать тут всё равно нечего, так что пока — двинемся дальше." timeout 60.0
        assert "Ну, делать тут всё равно нечего, так что пока — двинемся дальше."
    testcase d_0645:
        description "chapters/4/script-ch4_5.rpy:41 Настало назначенное время — и мы ступили во "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Настало назначенное время — и мы ступили во дворец, где нас ждала принцесса." timeout 60.0
        assert "Настало назначенное время — и мы ступили во дворец, где нас ждала принцесса."
    testcase d_0646:
        description "chapters/4/script-ch4_5.rpy:46 Надеюсь, принцесса в порядке. Луиза, как дав"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Надеюсь, принцесса в порядке. Луиза, как давно мы так не виделись, а?" timeout 60.0
        assert "Надеюсь, принцесса в порядке. Луиза, как давно мы так не виделись, а?"
    testcase d_0647:
        description "chapters/4/script-ch4_5.rpy:48 Если подумать, в последний раз мы виделись, "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Если подумать, в последний раз мы виделись, когда закончилась война…" timeout 60.0
        assert "Если подумать, в последний раз мы виделись, когда закончилась война…"
    testcase d_0648:
        description "chapters/4/script-ch4_5.rpy:50 В итоге так и не удалось проверить, настоящи"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "В итоге так и не удалось проверить, настоящий ли это способ вернуться в наш мир." timeout 60.0
        assert "В итоге так и не удалось проверить, настоящий ли это способ вернуться в наш мир."
    testcase d_0649:
        description "chapters/4/script-ch4_5.rpy:52 Ну, другой способ со временем тоже найдётся."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ну, другой способ со временем тоже найдётся." timeout 60.0
        assert "Ну, другой способ со временем тоже найдётся."
    testcase d_0650:
        description "chapters/4/script-ch4_5.rpy:57 Сайто, тише будь. И не называй её запросто «"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Сайто, тише будь. И не называй её запросто «принцессой»!" timeout 60.0
        assert "Сайто, тише будь. И не называй её запросто «принцессой»!"
    testcase d_0651:
        description "chapters/4/script-ch4_5.rpy:62 Ну, с принцессой мы уже как знакомые, вроде "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ну, с принцессой мы уже как знакомые, вроде того." timeout 60.0
        assert "Ну, с принцессой мы уже как знакомые, вроде того."
    testcase d_0652:
        description "chapters/4/script-ch4_5.rpy:67 Дурак, ты безмерно невежлив! Её Высочество т"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Дурак, ты безмерно невежлив! Её Высочество теперь королева, на которой держится целая страна!" timeout 60.0
        assert "Дурак, ты безмерно невежлив! Её Высочество теперь королева, на которой держится целая страна!"
    testcase d_0653:
        description "chapters/4/script-ch4_5.rpy:72 Ты мой фамильяр, но для всех остальных ты — "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ты мой фамильяр, но для всех остальных ты — простолюдин! Так что веди себя приличнее!" timeout 60.0
        assert "Ты мой фамильяр, но для всех остальных ты — простолюдин! Так что веди себя приличнее!"
    testcase d_0654:
        description "chapters/4/script-ch4_5.rpy:77 Иначе тебя за оскорбление королевы ждёт боль"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Иначе тебя за оскорбление королевы ждёт большая беда!" timeout 60.0
        assert "Иначе тебя за оскорбление королевы ждёт большая беда!"
    testcase d_0655:
        description "chapters/4/script-ch4_5.rpy:82 Ага, знаю я."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ага, знаю я." timeout 60.0
        assert "Ага, знаю я."
    testcase d_0656:
        description "chapters/4/script-ch4_5.rpy:92 Ну здравствуй, как же давно мы не виделись! "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ну здравствуй, как же давно мы не виделись! Луиза Франсуаза!" timeout 60.0
        assert "Ну здравствуй, как же давно мы не виделись! Луиза Франсуаза!"
    testcase d_0657:
        description "chapters/4/script-ch4_5.rpy:99 Желаю Вашему Величеству здравия!"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Желаю Вашему Величеству здравия!" timeout 60.0
        assert "Желаю Вашему Величеству здравия!"
    testcase d_0658:
        description "chapters/4/script-ch4_5.rpy:102 Луиза. Ты, как всегда, выглядишь бодро. Подн"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Луиза. Ты, как всегда, выглядишь бодро. Подними голову." timeout 60.0
        assert "Луиза. Ты, как всегда, выглядишь бодро. Подними голову."
    testcase d_0659:
        description "chapters/4/script-ch4_5.rpy:105 И хватит тут церемониться. Обращайся ко мне,"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "И хватит тут церемониться. Обращайся ко мне, как в старые добрые времена, хорошо?" timeout 60.0
        assert "И хватит тут церемониться. Обращайся ко мне, как в старые добрые времена, хорошо?"
    testcase d_0660:
        description "chapters/4/script-ch4_5.rpy:111 Да…"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Да…" timeout 60.0
        assert "Да…"
    testcase d_0661:
        description "chapters/4/script-ch4_5.rpy:114 И ваш фамильяр, кажется, тоже не изменился?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "И ваш фамильяр, кажется, тоже не изменился?" timeout 60.0
        assert "И ваш фамильяр, кажется, тоже не изменился?"
    testcase d_0662:
        description "chapters/4/script-ch4_5.rpy:122 А… да. Мне очень приятно снова вас видеть."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "А… да. Мне очень приятно снова вас видеть." timeout 60.0
        assert "А… да. Мне очень приятно снова вас видеть."
    testcase d_0663:
        description "chapters/4/script-ch4_5.rpy:127 И кто эта девушка?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "И кто эта девушка?" timeout 60.0
        assert "И кто эта девушка?"
    testcase d_0664:
        description "chapters/4/script-ch4_5.rpy:132 Да, это я. Меня зовут Сиеста — я служу горни"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Да, это я. Меня зовут Сиеста — я служу горничной в Академии." timeout 60.0
        assert "Да, это я. Меня зовут Сиеста — я служу горничной в Академии."
    testcase d_0665:
        description "chapters/4/script-ch4_5.rpy:137 А-а, ну… на этот раз я привела её в замок ка"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "А-а, ну… на этот раз я привела её в замок как свою прислугу." timeout 60.0
        assert "А-а, ну… на этот раз я привела её в замок как свою прислугу."
    testcase d_0666:
        description "chapters/4/script-ch4_5.rpy:142 Значит, вы Сиеста. Очень приятно."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Значит, вы Сиеста. Очень приятно." timeout 60.0
        assert "Значит, вы Сиеста. Очень приятно."
    testcase d_0667:
        description "chapters/4/script-ch4_5.rpy:147 И ещё та девушка, что поодаль… Видеть её зде"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "И ещё та девушка, что поодаль… Видеть её здесь — редкость, не так ли?" timeout 60.0
        assert "И ещё та девушка, что поодаль… Видеть её здесь — редкость, не так ли?"
    testcase d_0668:
        description "chapters/4/script-ch4_5.rpy:152 А-а, ну, она…"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "А-а, ну, она…" timeout 60.0
        assert "А-а, ну, она…"
    testcase d_0669:
        description "chapters/4/script-ch4_5.rpy:157 Ну… Приятно познакомиться. Меня зовут Харуна"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ну… Приятно познакомиться. Меня зовут Харуна Таканаги." timeout 60.0
        assert "Ну… Приятно познакомиться. Меня зовут Харуна Таканаги."
    testcase d_0670:
        description "chapters/4/script-ch4_5.rpy:162 Так вы Харуна Таканаги? Не вы ли та особа из"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Так вы Харуна Таканаги? Не вы ли та особа из иного мира, о которой доносил ректор?" timeout 60.0
        assert "Так вы Харуна Таканаги? Не вы ли та особа из иного мира, о которой доносил ректор?"
    testcase d_0671:
        description "chapters/4/script-ch4_5.rpy:167 Что касается этого — сейчас я расскажу всё."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Что касается этого — сейчас я расскажу всё." timeout 60.0
        assert "Что касается этого — сейчас я расскажу всё."
    testcase d_0672:
        description "chapters/4/script-ch4_5.rpy:170 Её Высочество, прошу вас, не волнуйтесь и вы"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Её Высочество, прошу вас, не волнуйтесь и выслушайте меня." timeout 60.0
        assert "Её Высочество, прошу вас, не волнуйтесь и выслушайте меня."
    testcase d_0673:
        description "chapters/4/script-ch4_5.rpy:175 Хорошо, Луиза. Я приму твою исповедь без пре"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Хорошо, Луиза. Я приму твою исповедь без предубеждений." timeout 60.0
        assert "Хорошо, Луиза. Я приму твою исповедь без предубеждений."
    testcase d_0674:
        description "chapters/4/script-ch4_5.rpy:180 ………………"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "………………" timeout 60.0
        assert "………………"
    testcase d_0675:
        description "chapters/4/script-ch4_5.rpy:186 Понятно. В общих чертах мне всё ясно."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Понятно. В общих чертах мне всё ясно." timeout 60.0
        assert "Понятно. В общих чертах мне всё ясно."
    testcase d_0676:
        description "chapters/4/script-ch4_5.rpy:189 Как и говорил ректор, Харуна Таканаги не был"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Как и говорил ректор, Харуна Таканаги не была призвана в качестве фамильяра…" timeout 60.0
        assert "Как и говорил ректор, Харуна Таканаги не была призвана в качестве фамильяра…"
    testcase d_0677:
        description "chapters/4/script-ch4_5.rpy:192 И причина этого до сих пор остаётся неизвест"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "И причина этого до сих пор остаётся неизвестной, верно?" timeout 60.0
        assert "И причина этого до сих пор остаётся неизвестной, верно?"
    testcase d_0678:
        description "chapters/4/script-ch4_5.rpy:195 Да."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0679:
        description "chapters/4/script-ch4_5.rpy:200 Понятно. Заботу о Харуне Таканаги я по-прежн"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Понятно. Заботу о Харуне Таканаги я по-прежнему полностью поручаю тебе, Луиза Франсуаза." timeout 60.0
        assert "Понятно. Заботу о Харуне Таканаги я по-прежнему полностью поручаю тебе, Луиза Франсуаза."
    testcase d_0680:
        description "chapters/4/script-ch4_5.rpy:205 Однако при таких обстоятельствах я запрещаю "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Однако при таких обстоятельствах я запрещаю разглашать, что она пришла из иного мира." timeout 60.0
        assert "Однако при таких обстоятельствах я запрещаю разглашать, что она пришла из иного мира."
    testcase d_0681:
        description "chapters/4/script-ch4_5.rpy:210 Её могут использовать те, кто вынашивает нед"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Её могут использовать те, кто вынашивает недобрые козни." timeout 60.0
        assert "Её могут использовать те, кто вынашивает недобрые козни."
    testcase d_0682:
        description "chapters/4/script-ch4_5.rpy:215 Глубоко благодарю Ваше Высочество за пониман"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Глубоко благодарю Ваше Высочество за понимание." timeout 60.0
        assert "Глубоко благодарю Ваше Высочество за понимание."
    testcase d_0683:
        description "chapters/4/script-ch4_5.rpy:220 Спасибо вам, Ваше Величество."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Спасибо вам, Ваше Величество." timeout 60.0
        assert "Спасибо вам, Ваше Величество."
    testcase d_0684:
        description "chapters/4/script-ch4_5.rpy:225 Харуна."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Харуна." timeout 60.0
        assert "Харуна."
    testcase d_0685:
        description "chapters/4/script-ch4_5.rpy:228 Да."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0686:
        description "chapters/4/script-ch4_5.rpy:233 Сразу жизнь в чужом мире — наверное, непрост"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Сразу жизнь в чужом мире — наверное, непросто. Но постарайся." timeout 60.0
        assert "Сразу жизнь в чужом мире — наверное, непросто. Но постарайся."
    testcase d_0687:
        description "chapters/4/script-ch4_5.rpy:238 Как и этот фамильяр — однажды настанет день,"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Как и этот фамильяр — однажды настанет день, когда ты сможешь вернуться." timeout 60.0
        assert "Как и этот фамильяр — однажды настанет день, когда ты сможешь вернуться."
    testcase d_0688:
        description "chapters/4/script-ch4_5.rpy:248 Как же хорошо. Значит, всё наконец уладилось"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Как же хорошо. Значит, всё наконец уладилось?" timeout 60.0
        assert "Как же хорошо. Значит, всё наконец уладилось?"
    testcase d_0689:
        description "chapters/4/script-ch4_5.rpy:263 Кстати, я вызвала тебя, Луиза, неспроста — у"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Кстати, я вызвала тебя, Луиза, неспроста — у этого есть и другая причина." timeout 60.0
        assert "Кстати, я вызвала тебя, Луиза, неспроста — у этого есть и другая причина."
    testcase d_0690:
        description "chapters/4/script-ch4_5.rpy:268 Ээ…? Неужели?!"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ээ…? Неужели?!" timeout 60.0
        assert "Ээ…? Неужели?!"
    testcase d_0691:
        description "chapters/4/script-ch4_5.rpy:273 Я-то думала, что вы вызываете меня из-за Хар"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Я-то думала, что вы вызываете меня из-за Харуны…" timeout 60.0
        assert "Я-то думала, что вы вызываете меня из-за Харуны…"
    testcase d_0692:
        description "chapters/4/script-ch4_5.rpy:278 Нет. О Харуне я услышала впервые, только сег"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Нет. О Харуне я услышала впервые, только сегодня." timeout 60.0
        assert "Нет. О Харуне я услышала впервые, только сегодня."
    testcase d_0693:
        description "chapters/4/script-ch4_5.rpy:283 То, о чём я собираюсь рассказать, — во много"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "То, о чём я собираюсь рассказать, — во многом серьёзная проблема." timeout 60.0
        assert "То, о чём я собираюсь рассказать, — во многом серьёзная проблема."
    testcase d_0694:
        description "chapters/4/script-ch4_5.rpy:288 И что это за серьёзная проблема?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "И что это за серьёзная проблема?" timeout 60.0
        assert "И что это за серьёзная проблема?"
    testcase d_0695:
        description "chapters/4/script-ch4_5.rpy:293 Вот опять ты, Сайто!! Я же только что говори"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Вот опять ты, Сайто!! Я же только что говорила — не обращайся к ней так запросто!" timeout 60.0
        assert "Вот опять ты, Сайто!! Я же только что говорила — не обращайся к ней так запросто!"
    testcase d_0696:
        description "chapters/4/script-ch4_5.rpy:296 Простите, Ваше Величество. За проделки моего"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Простите, Ваше Величество. За проделки моего фамильяра отвечаю я…" timeout 60.0
        assert "Простите, Ваше Величество. За проделки моего фамильяра отвечаю я…"
    testcase d_0697:
        description "chapters/4/script-ch4_5.rpy:301 Луиза, всё в порядке. Итак, давайте поговори"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Луиза, всё в порядке. Итак, давайте поговорим." timeout 60.0
        assert "Луиза, всё в порядке. Итак, давайте поговорим."
    testcase d_0698:
        description "chapters/4/script-ch4_5.rpy:304 Харуна, Сиеста. Простите, но не могли бы вы "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Харуна, Сиеста. Простите, но не могли бы вы нас оставить ненадолго?" timeout 60.0
        assert "Харуна, Сиеста. Простите, но не могли бы вы нас оставить ненадолго?"
    testcase d_0699:
        description "chapters/4/script-ch4_5.rpy:309 Да, конечно."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Да, конечно." timeout 60.0
        assert "Да, конечно."
    testcase d_0700:
        description "chapters/4/script-ch4_5.rpy:314 Тогда мы не будем мешать."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Тогда мы не будем мешать." timeout 60.0
        assert "Тогда мы не будем мешать."
    testcase d_0701:
        description "chapters/4/script-ch4_5.rpy:317 Харуна выглядела немного встревоженной, но о"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Харуна выглядела немного встревоженной, но обе поклонились в пояс и под конвоем придворных покинули зал аудиенции." timeout 60.0
        assert "Харуна выглядела немного встревоженной, но обе поклонились в пояс и под конвоем придворных покинули зал аудиенции."
    testcase d_0702:
        description "chapters/4/script-ch4_5.rpy:327 Итак, перейдём к главному."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Итак, перейдём к главному." timeout 60.0
        assert "Итак, перейдём к главному."
    testcase d_0703:
        description "chapters/4/script-ch4_5.rpy:332 В последнее время ходят слухи о некоем челов"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "В последнее время ходят слухи о некоем человеке по кличке «бомбист», действующем в тени. Луиза, ты и твой фамильяр — вы, должно быть, уже слышали о нём?" timeout 60.0
        assert "В последнее время ходят слухи о некоем человеке по кличке «бомбист», действующем в тени. Луиза, ты и твой фамильяр — вы, должно быть, уже слышали о нём?"
    testcase d_0704:
        description "chapters/4/script-ch4_5.rpy:338 Да. На днях Академия тоже пострадала от како"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Да. На днях Академия тоже пострадала от какого-то похожего на бомбиста." timeout 60.0
        assert "Да. На днях Академия тоже пострадала от какого-то похожего на бомбиста."
    testcase d_0705:
        description "chapters/4/script-ch4_5.rpy:344 Вот как… Луиза, ты видела, кто это был?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Вот как… Луиза, ты видела, кто это был?" timeout 60.0
        assert "Вот как… Луиза, ты видела, кто это был?"
    testcase d_0706:
        description "chapters/4/script-ch4_5.rpy:349 Да… Но лицо мне разглядеть не удалось."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Да… Но лицо мне разглядеть не удалось." timeout 60.0
        assert "Да… Но лицо мне разглядеть не удалось."
    testcase d_0707:
        description "chapters/4/script-ch4_5.rpy:354 Жаль. Мы сами провели расследование, чтобы в"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Жаль. Мы сами провели расследование, чтобы выйти на подозреваемого." timeout 60.0
        assert "Жаль. Мы сами провели расследование, чтобы выйти на подозреваемого."
    testcase d_0708:
        description "chapters/4/script-ch4_5.rpy:359 В результате, опираясь на описание преступни"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "В результате, опираясь на описание преступника и районы, где происходили нападения, удалось сузить круг подозреваемых." timeout 60.0
        assert "В результате, опираясь на описание преступника и районы, где происходили нападения, удалось сузить круг подозреваемых."
    testcase d_0709:
        description "chapters/4/script-ch4_5.rpy:364 Ну, тогда всё просто. Значит, надо отыскать "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ну, тогда всё просто. Значит, надо отыскать этого преступника и привести к вам, верно, принцесса?" timeout 60.0
        assert "Ну, тогда всё просто. Значит, надо отыскать этого преступника и привести к вам, верно, принцесса?"
    testcase d_0710:
        description "chapters/4/script-ch4_5.rpy:369 Эй, не подводи итоги самовольно!"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Эй, не подводи итоги самовольно!" timeout 60.0
        assert "Эй, не подводи итоги самовольно!"
    testcase d_0711:
        description "chapters/4/script-ch4_5.rpy:374 Да, в общих чертах фамильяр прав, однако…"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Да, в общих чертах фамильяр прав, однако…" timeout 60.0
        assert "Да, в общих чертах фамильяр прав, однако…"
    testcase d_0712:
        description "chapters/4/script-ch4_5.rpy:379 Преступник невысокого роста, ловкий, и был ц"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Преступник невысокого роста, ловкий, и был целиком укутан в робу с головы." timeout 60.0
        assert "Преступник невысокого роста, ловкий, и был целиком укутан в робу с головы."
    testcase d_0713:
        description "chapters/4/script-ch4_5.rpy:384 Поэтому разведка полагает, что это маленький"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Поэтому разведка полагает, что это маленький мальчик." timeout 60.0
        assert "Поэтому разведка полагает, что это маленький мальчик."
    testcase d_0714:
        description "chapters/4/script-ch4_5.rpy:389 Мальчик… вы говорите?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Мальчик… вы говорите?" timeout 60.0
        assert "Мальчик… вы говорите?"
    testcase d_0715:
        description "chapters/4/script-ch4_5.rpy:394 Это лишь моё личное предположение, но, судя "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Это лишь моё личное предположение, но, судя по описанию, это может быть и женщина." timeout 60.0
        assert "Это лишь моё личное предположение, но, судя по описанию, это может быть и женщина."
    testcase d_0716:
        description "chapters/4/script-ch4_5.rpy:399 Тогда, сопоставив описание преступника с жен"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Тогда, сопоставив описание преступника с женщинами, мы вышли на одного человека." timeout 60.0
        assert "Тогда, сопоставив описание преступника с женщинами, мы вышли на одного человека."
    testcase d_0717:
        description "chapters/4/script-ch4_5.rpy:404 Угу-угу."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Угу-угу." timeout 60.0
        assert "Угу-угу."
    testcase d_0718:
        description "chapters/4/script-ch4_5.rpy:409 Есть две приметы, по которым можно опознать "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Есть две приметы, по которым можно опознать преступника. Первая — «взрывы». Вторая, если это женщина, — «девушка без груди»." timeout 60.0
        assert "Есть две приметы, по которым можно опознать преступника. Первая — «взрывы». Вторая, если это женщина, — «девушка без груди»."
    testcase d_0719:
        description "chapters/4/script-ch4_5.rpy:419 Н-нет. Я ещё ни слова не сказала про Луизу…"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Н-нет. Я ещё ни слова не сказала про Луизу…" timeout 60.0
        assert "Н-нет. Я ещё ни слова не сказала про Луизу…"
    testcase d_0720:
        description "chapters/4/script-ch4_5.rpy:424 Ахахахаха!! Да уж, это точно не может быть н"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ахахахаха!! Да уж, это точно не может быть никто, кроме Луизы!" timeout 60.0
        assert "Ахахахаха!! Да уж, это точно не может быть никто, кроме Луизы!"
    testcase d_0721:
        description "chapters/4/script-ch4_5.rpy:429 Г-г-господина моего назвать преступником… Ка"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Г-г-господина моего назвать преступником… Какой же это неприличный пёс!" timeout 60.0
        assert "Г-г-господина моего назвать преступником… Какой же это неприличный пёс!"
    testcase d_0722:
        description "chapters/4/script-ch4_5.rpy:434 Н-нет, Луиза. Успокойся. Давай ещё немного п"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Н-нет, Луиза. Успокойся. Давай ещё немного подумаем." timeout 60.0
        assert "Н-нет, Луиза. Успокойся. Давай ещё немного подумаем."
    testcase d_0723:
        description "chapters/4/script-ch4_5.rpy:451 Луиза — не преступница."
        $ qa_reset_state()
        run Jump("ch4_5_257")
        advance until "Луиза — не преступница." timeout 60.0
        assert "Луиза — не преступница."
    testcase d_0724:
        description "chapters/4/script-ch4_5.rpy:456 Когда бомбист появился в Академии, Луиза был"
        $ qa_reset_state()
        run Jump("ch4_5_257")
        advance until "Когда бомбист появился в Академии, Луиза была со мной. У неё есть алиби." timeout 60.0
        assert "Когда бомбист появился в Академии, Луиза была со мной. У неё есть алиби."
    testcase d_0725:
        description "chapters/4/script-ch4_5.rpy:465 Понятно. Это важные показания."
        $ qa_reset_state()
        run Jump("ch4_5_257")
        advance until "Понятно. Это важные показания." timeout 60.0
        assert "Понятно. Это важные показания."
    testcase d_0726:
        description "chapters/4/script-ch4_5.rpy:478 Бомбист — это Луиза. Ошибки быть не может."
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "Бомбист — это Луиза. Ошибки быть не может." timeout 60.0
        assert "Бомбист — это Луиза. Ошибки быть не может."
    testcase d_0727:
        description "chapters/4/script-ch4_5.rpy:483 Что вы сказали!? Фамильяр, хватит шутить."
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "Что вы сказали!? Фамильяр, хватит шутить." timeout 60.0
        assert "Что вы сказали!? Фамильяр, хватит шутить."
    testcase d_0728:
        description "chapters/4/script-ch4_5.rpy:491 Взрывы и грудь. Если искать по всей Тристани"
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "Взрывы и грудь. Если искать по всей Тристании, обоими условиями обладает только Луиза." timeout 60.0
        assert "Взрывы и грудь. Если искать по всей Тристании, обоими условиями обладает только Луиза."
    testcase d_0729:
        description "chapters/4/script-ch4_5.rpy:499 У-ух… Я тут серьёзно вляпался."
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "У-ух… Я тут серьёзно вляпался." timeout 60.0
        assert "У-ух… Я тут серьёзно вляпался."
    testcase d_0730:
        description "chapters/4/script-ch4_5.rpy:504 Х-хватит нести чушь! При Её Величестве!"
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "Х-хватит нести чушь! При Её Величестве!" timeout 60.0
        assert "Х-хватит нести чушь! При Её Величестве!"
    testcase d_0731:
        description "chapters/4/script-ch4_5.rpy:513 Луиза, успокойся. Я тебе верю."
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "Луиза, успокойся. Я тебе верю." timeout 60.0
        assert "Луиза, успокойся. Я тебе верю."
    testcase d_0732:
        description "chapters/4/script-ch4_5.rpy:524 Нет ли больше сведений? С этого одного не по"
        $ qa_reset_state()
        run Jump("ch4_5_259")
        advance until "Нет ли больше сведений? С этого одного не понять — Луиза это или кто-то другой." timeout 60.0
        assert "Нет ли больше сведений? С этого одного не понять — Луиза это или кто-то другой."
    testcase d_0733:
        description "chapters/4/script-ch4_5.rpy:529 Это не я!"
        $ qa_reset_state()
        run Jump("ch4_5_259")
        advance until "Это не я!" timeout 60.0
        assert "Это не я!"
    testcase d_0734:
        description "chapters/4/script-ch4_5.rpy:539 Именно так. Фамильяр говорит верно."
        $ qa_reset_state()
        run Jump("ch4_5_259")
        advance until "Именно так. Фамильяр говорит верно." timeout 60.0
        assert "Именно так. Фамильяр говорит верно."
    testcase d_0735:
        description "chapters/4/script-ch4_5.rpy:550 Луиза, и ты, фамильяр. Я прошу вас двоих раз"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Луиза, и ты, фамильяр. Я прошу вас двоих разыскать и захватить бомбиста." timeout 60.0
        assert "Луиза, и ты, фамильяр. Я прошу вас двоих разыскать и захватить бомбиста."
    testcase d_0736:
        description "chapters/4/script-ch4_5.rpy:555 Какая просьба! Это просто смешно!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Какая просьба! Это просто смешно!" timeout 60.0
        assert "Какая просьба! Это просто смешно!"
    testcase d_0737:
        description "chapters/4/script-ch4_5.rpy:560 Третья дочь герцогского дома де ла Вальер, Л"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Третья дочь герцогского дома де ла Вальер, Луиза Франсуаза, клянусь честью дворянства привести бомбиста к Вашему Высочеству!" timeout 60.0
        assert "Третья дочь герцогского дома де ла Вальер, Луиза Франсуаза, клянусь честью дворянства привести бомбиста к Вашему Высочеству!"
    testcase d_0738:
        description "chapters/4/script-ch4_5.rpy:565 Если бы это было правдой, я бы не стала пору"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Если бы это было правдой, я бы не стала поручать столь опасное дело подруге Луизе…" timeout 60.0
        assert "Если бы это было правдой, я бы не стала поручать столь опасное дело подруге Луизе…"
    testcase d_0739:
        description "chapters/4/script-ch4_5.rpy:570 Вы слишком добры. Я непременно оправдаю ожид"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Вы слишком добры. Я непременно оправдаю ожидания Вашего Высочества." timeout 60.0
        assert "Вы слишком добры. Я непременно оправдаю ожидания Вашего Высочества."
    testcase d_0740:
        description "chapters/4/script-ch4_5.rpy:575 Принцесса, только жди от нас добрых вестей!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Принцесса, только жди от нас добрых вестей!" timeout 60.0
        assert "Принцесса, только жди от нас добрых вестей!"
    testcase d_0741:
        description "chapters/4/script-ch4_5.rpy:580 Как приятно. Я верю в старания Луизы и её фа"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Как приятно. Я верю в старания Луизы и её фамильяра." timeout 60.0
        assert "Как приятно. Я верю в старания Луизы и её фамильяра."
    testcase d_0742:
        description "chapters/4/script-ch4_5.rpy:591 Нн…!!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Нн…!!" timeout 60.0
        assert "Нн…!!"
    testcase d_0743:
        description "chapters/4/script-ch4_5.rpy:596 А-а!!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "А-а!!" timeout 60.0
        assert "А-а!!"
    testcase d_0744:
        description "chapters/4/script-ch4_5.rpy:601 Что!?"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0745:
        description "chapters/4/script-ch4_5.rpy:603 Вдруг раздался оглушительный взрыв."
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Вдруг раздался оглушительный взрыв." timeout 60.0
        assert "Вдруг раздался оглушительный взрыв."
    testcase d_0746:
        description "chapters/4/script-ch4_5.rpy:606 Стоит заговорить о чёрте — как он тут как ту"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Стоит заговорить о чёрте — как он тут как тут!" timeout 60.0
        assert "Стоит заговорить о чёрте — как он тут как тут!"
    testcase d_0747:
        description "chapters/4/script-ch4_5.rpy:611 Хех, превосходно. Пойдём, Сайто!! Её Высочес"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Хех, превосходно. Пойдём, Сайто!! Её Высочество, бегите в безопасное место!!" timeout 60.0
        assert "Хех, превосходно. Пойдём, Сайто!! Её Высочество, бегите в безопасное место!!"
    testcase d_0748:
        description "chapters/4/script-ch4_5.rpy:621 ……!?"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "……!?" timeout 60.0
        assert "……!?"
    testcase d_0749:
        description "chapters/4/script-ch4_5.rpy:626 Луиза. Пообещай мне, что не будешь форсирова"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Луиза. Пообещай мне, что не будешь форсировать." timeout 60.0
        assert "Луиза. Пообещай мне, что не будешь форсировать."
    testcase d_0750:
        description "chapters/4/script-ch4_5.rpy:631 Разумеется! Быстрее, внутрь!!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Разумеется! Быстрее, внутрь!!" timeout 60.0
        assert "Разумеется! Быстрее, внутрь!!"
    testcase d_0751:
        description "chapters/4/script-ch4_5.rpy:636 Дельф, дальше наша очередь."
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Дельф, дальше наша очередь." timeout 60.0
        assert "Дельф, дальше наша очередь."
    testcase d_0752:
        description "chapters/4/script-ch4_5.rpy:642 Ну и полезли, партнёр! Только не расслабляйс"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Ну и полезли, партнёр! Только не расслабляйся, а?" timeout 60.0
        assert "Ну и полезли, партнёр! Только не расслабляйся, а?"
    testcase d_0753:
        description "chapters/4/script-ch4_5.rpy:647 Луиза, сюда!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Луиза, сюда!" timeout 60.0
        assert "Луиза, сюда!"
    testcase d_0754:
        description "chapters/4/script-ch4_5.rpy:652 Э… Эй, постой-ка!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Э… Эй, постой-ка!" timeout 60.0
        assert "Э… Эй, постой-ка!"
    testcase d_0755:
        description "chapters/4/script-ch4_5.rpy:657 Кхх… Этот бомбист… ещё пожалеет! Я его обяза"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Кхх… Этот бомбист… ещё пожалеет! Я его обязательно поймаю!!" timeout 60.0
        assert "Кхх… Этот бомбист… ещё пожалеет! Я его обязательно поймаю!!"
    testcase d_0756:
        description "chapters/4/script-ch4_6.rpy:56 Чёрт… Где ты? Нигде тебя нет."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Чёрт… Где ты? Нигде тебя нет." timeout 60.0
        assert "Чёрт… Где ты? Нигде тебя нет."
    testcase d_0757:
        description "chapters/4/script-ch4_6.rpy:62 Сначала надо к месту взрыва, верно?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Сначала надо к месту взрыва, верно?" timeout 60.0
        assert "Сначала надо к месту взрыва, верно?"
    testcase d_0758:
        description "chapters/4/script-ch4_6.rpy:69 …Сайто, не туда! Не кидайся в случайную стор"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Сайто, не туда! Не кидайся в случайную сторону! Ха… ха…" timeout 60.0
        assert "…Сайто, не туда! Не кидайся в случайную сторону! Ха… ха…"
    testcase d_0759:
        description "chapters/4/script-ch4_6.rpy:74 Думал, она убежала в эту сторону."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Думал, она убежала в эту сторону." timeout 60.0
        assert "Думал, она убежала в эту сторону."
    testcase d_0760:
        description "chapters/4/script-ch4_6.rpy:79 Ха-ха-ха… Серьёзно, не могу не восхищаться т"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Ха-ха-ха… Серьёзно, не могу не восхищаться тем, как усердно вы двое работаете." timeout 60.0
        assert "Ха-ха-ха… Серьёзно, не могу не восхищаться тем, как усердно вы двое работаете."
    testcase d_0761:
        description "chapters/4/script-ch4_6.rpy:84 Партнёр, она на крыше."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Партнёр, она на крыше." timeout 60.0
        assert "Партнёр, она на крыше."
    testcase d_0762:
        description "chapters/4/script-ch4_6.rpy:98 Что!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Что!" timeout 60.0
        assert "Что!"
    testcase d_0763:
        description "chapters/4/script-ch4_6.rpy:101 Вот она!! Из-за этого гада я… я…!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Вот она!! Из-за этого гада я… я…!!" timeout 60.0
        assert "Вот она!! Из-за этого гада я… я…!!"
    testcase d_0764:
        description "chapters/4/script-ch4_6.rpy:104 Берегитесь, вы двое. Она куда опытнее, чем к"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Берегитесь, вы двое. Она куда опытнее, чем кажется. Недооцените — и жизни не сбережёте." timeout 60.0
        assert "Берегитесь, вы двое. Она куда опытнее, чем кажется. Недооцените — и жизни не сбережёте."
    testcase d_0765:
        description "chapters/4/script-ch4_6.rpy:107 Да, это я как-то понимаю."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да, это я как-то понимаю." timeout 60.0
        assert "Да, это я как-то понимаю."
    testcase d_0766:
        description "chapters/4/script-ch4_6.rpy:110 К-конечно, разумеется."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "К-конечно, разумеется." timeout 60.0
        assert "К-конечно, разумеется."
    testcase d_0767:
        description "chapters/4/script-ch4_6.rpy:126 …Ты боишься, Луиза?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Ты боишься, Луиза?" timeout 60.0
        assert "…Ты боишься, Луиза?"
    testcase d_0768:
        description "chapters/4/script-ch4_6.rpy:129 …Угу.…Всё в порядке."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Угу.…Всё в порядке." timeout 60.0
        assert "…Угу.…Всё в порядке."
    testcase d_0769:
        description "chapters/4/script-ch4_6.rpy:134 Пока Сайто… Пока он меня защищает, я в поряд"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Пока Сайто… Пока он меня защищает, я в порядке." timeout 60.0
        assert "Пока Сайто… Пока он меня защищает, я в порядке."
    testcase d_0770:
        description "chapters/4/script-ch4_6.rpy:138 Понял. Тогда начинаем."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Понял. Тогда начинаем." timeout 60.0
        assert "Понял. Тогда начинаем."
    testcase d_0771:
        description "chapters/4/script-ch4_6.rpy:143 Ага."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_0772:
        description "chapters/4/script-ch4_6.rpy:148 Эй, партнёр, и она идёт!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Эй, партнёр, и она идёт!" timeout 60.0
        assert "Эй, партнёр, и она идёт!"
    testcase d_0773:
        description "chapters/4/script-ch4_6.rpy:153 Её бомбы — не магия, так? Против них я ничег"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Её бомбы — не магия, так? Против них я ничего не могу? Но ведь моё обычное поглощение магии тут не сработает?" timeout 60.0
        assert "Её бомбы — не магия, так? Против них я ничего не могу? Но ведь моё обычное поглощение магии тут не сработает?"
    testcase d_0774:
        description "chapters/4/script-ch4_6.rpy:156 Пока ты сбиваешь её скоростью, благородная б"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Пока ты сбиваешь её скоростью, благородная барышня тем временем атакует магией. Больше нам нечего предпринять." timeout 60.0
        assert "Пока ты сбиваешь её скоростью, благородная барышня тем временем атакует магией. Больше нам нечего предпринять."
    testcase d_0775:
        description "chapters/4/script-ch4_6.rpy:163 Понял. Похоже, другого выхода нет. Луиза, де"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Понял. Похоже, другого выхода нет. Луиза, действуем так!" timeout 60.0
        assert "Понял. Похоже, другого выхода нет. Луиза, действуем так!"
    testcase d_0776:
        description "chapters/4/script-ch4_6.rpy:168 Не указывай мне. Я и так всё прекрасно поним"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Не указывай мне. Я и так всё прекрасно понимаю." timeout 60.0
        assert "Не указывай мне. Я и так всё прекрасно понимаю."
    testcase d_0777:
        description "chapters/4/script-ch4_6.rpy:171 …Поехали!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Поехали!!" timeout 60.0
        assert "…Поехали!!"
    testcase d_0778:
        description "chapters/4/script-ch4_6.rpy:179 …Хех."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Хех." timeout 60.0
        assert "…Хех."
    testcase d_0779:
        description "chapters/4/script-ch4_6.rpy:198 …Кх!! С таким противником…"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Кх!! С таким противником…" timeout 60.0
        assert "…Кх!! С таким противником…"
    testcase d_0780:
        description "chapters/4/script-ch4_6.rpy:204 Не лучше ли… сдаться? Если так пойдёт дальше"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Не лучше ли… сдаться? Если так пойдёт дальше, победы тебе не видать." timeout 60.0
        assert "Не лучше ли… сдаться? Если так пойдёт дальше, победы тебе не видать."
    testcase d_0781:
        description "chapters/4/script-ch4_6.rpy:207 …Ну, подходи!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Ну, подходи!" timeout 60.0
        assert "…Ну, подходи!"
    testcase d_0782:
        description "chapters/4/script-ch4_6.rpy:210 Луиза! Бомбы! Ложись!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Луиза! Бомбы! Ложись!!" timeout 60.0
        assert "Луиза! Бомбы! Ложись!!"
    testcase d_0783:
        description "chapters/4/script-ch4_6.rpy:226 Хия-а!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Хия-а!!" timeout 60.0
        assert "Хия-а!!"
    testcase d_0784:
        description "chapters/4/script-ch4_6.rpy:229 Гуа…!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Гуа…!!" timeout 60.0
        assert "Гуа…!!"
    testcase d_0785:
        description "chapters/4/script-ch4_6.rpy:232 …! Ослепили?! Партнёр, она удирает!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…! Ослепили?! Партнёр, она удирает!" timeout 60.0
        assert "…! Ослепили?! Партнёр, она удирает!"
    testcase d_0786:
        description "chapters/4/script-ch4_6.rpy:235 Ничего не вижу… Всё в мутной пелене!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Ничего не вижу… Всё в мутной пелене!!" timeout 60.0
        assert "Ничего не вижу… Всё в мутной пелене!!"
    testcase d_0787:
        description "chapters/4/script-ch4_6.rpy:238 У-а… ку-ух!!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "У-а… ку-ух!!!" timeout 60.0
        assert "У-а… ку-ух!!!"
    testcase d_0788:
        description "chapters/4/script-ch4_6.rpy:262 У-у-у! Она сбежала, когда я её почти поймала"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "У-у-у! Она сбежала, когда я её почти поймала!! В следующий раз не уйдёт!" timeout 60.0
        assert "У-у-у! Она сбежала, когда я её почти поймала!! В следующий раз не уйдёт!"
    testcase d_0789:
        description "chapters/4/script-ch4_6.rpy:269 Смотри!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Смотри!" timeout 60.0
        assert "Смотри!"
    testcase d_0790:
        description "chapters/4/script-ch4_6.rpy:272 Когда я её поймаю, верну всё унижение, котор"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Когда я её поймаю, верну всё унижение, которое мне пришлось вытерпеть, в несколько сотен раз больше!!!" timeout 60.0
        assert "Когда я её поймаю, верну всё унижение, которое мне пришлось вытерпеть, в несколько сотен раз больше!!!"
    testcase d_0791:
        description "chapters/4/script-ch4_6.rpy:281 Луиза, ты не ранена?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Луиза, ты не ранена?" timeout 60.0
        assert "Луиза, ты не ранена?"
    testcase d_0792:
        description "chapters/4/script-ch4_6.rpy:286 Э…!? …Да, всё в порядке."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Э…!? …Да, всё в порядке." timeout 60.0
        assert "Э…!? …Да, всё в порядке."
    testcase d_0793:
        description "chapters/4/script-ch4_6.rpy:291 Понятно… Тогда возвращаемся во дворец и докл"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Понятно… Тогда возвращаемся во дворец и докладываем принцессе." timeout 60.0
        assert "Понятно… Тогда возвращаемся во дворец и докладываем принцессе."
    testcase d_0794:
        description "chapters/4/script-ch4_6.rpy:296 Да, именно так."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да, именно так." timeout 60.0
        assert "Да, именно так."
    testcase d_0795:
        description "chapters/4/script-ch4_6.rpy:301 Похоже, мы благополучно вернёмся. Молодцы, о"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Похоже, мы благополучно вернёмся. Молодцы, оба: и партнёр, и барышня." timeout 60.0
        assert "Похоже, мы благополучно вернёмся. Молодцы, оба: и партнёр, и барышня."
    testcase d_0796:
        description "chapters/4/script-ch4_6.rpy:306 Да… ты снова выручил, Дерф."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да… ты снова выручил, Дерф." timeout 60.0
        assert "Да… ты снова выручил, Дерф."
    testcase d_0797:
        description "chapters/4/script-ch4_6.rpy:309 Полагайся на меня."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Полагайся на меня." timeout 60.0
        assert "Полагайся на меня."
    testcase d_0798:
        description "chapters/4/script-ch4_6.rpy:316 Сайто…"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Сайто…" timeout 60.0
        assert "Сайто…"
    testcase d_0799:
        description "chapters/4/script-ch4_6.rpy:321 Что такое, Луиза?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Что такое, Луиза?" timeout 60.0
        assert "Что такое, Луиза?"
    testcase d_0800:
        description "chapters/4/script-ch4_6.rpy:330 …Ум… нет, я… …Я иду обратно во дворец."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Ум… нет, я… …Я иду обратно во дворец." timeout 60.0
        assert "…Ум… нет, я… …Я иду обратно во дворец."
    testcase d_0801:
        description "chapters/4/script-ch4_6.rpy:335 Что ж, пойдём обратно."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Что ж, пойдём обратно." timeout 60.0
        assert "Что ж, пойдём обратно."
    testcase d_0802:
        description "chapters/4/script-ch4_6.rpy:360 Понятно. И всё же благодаря вашим стараниям "
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Понятно. И всё же благодаря вашим стараниям на этот раз удалось отбиться без потерь." timeout 60.0
        assert "Понятно. И всё же благодаря вашим стараниям на этот раз удалось отбиться без потерь."
    testcase d_0803:
        description "chapters/4/script-ch4_6.rpy:363 Позвольте передать благодарность от жителей "
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Позвольте передать благодарность от жителей города." timeout 60.0
        assert "Позвольте передать благодарность от жителей города."
    testcase d_0804:
        description "chapters/4/script-ch4_6.rpy:369 Что вы, это слишком щедрые слова."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Что вы, это слишком щедрые слова." timeout 60.0
        assert "Что вы, это слишком щедрые слова."
    testcase d_0805:
        description "chapters/4/script-ch4_6.rpy:374 Останьтесь сегодня во дворце и спокойно отдо"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Останьтесь сегодня во дворце и спокойно отдохните от дороги." timeout 60.0
        assert "Останьтесь сегодня во дворце и спокойно отдохните от дороги."
    testcase d_0806:
        description "chapters/4/script-ch4_6.rpy:381 Благодарю, принцесса."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Благодарю, принцесса." timeout 60.0
        assert "Благодарю, принцесса."
    testcase d_0807:
        description "chapters/4/script-ch4_6.rpy:388 Спасибо вам, Ваше Величество."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Спасибо вам, Ваше Величество." timeout 60.0
        assert "Спасибо вам, Ваше Величество."
    testcase d_0808:
        description "chapters/4/script-ch4_6.rpy:393 Нет-нет, всё в порядке, Луиза."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Нет-нет, всё в порядке, Луиза." timeout 60.0
        assert "Нет-нет, всё в порядке, Луиза."
    testcase d_0809:
        description "chapters/4/script-ch4_6.rpy:398 Хотелось бы хоть частично возместить свою гл"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Хотелось бы хоть частично возместить свою глупость, из-за которой я чуть не подставила даже моих дорогих друзей." timeout 60.0
        assert "Хотелось бы хоть частично возместить свою глупость, из-за которой я чуть не подставила даже моих дорогих друзей."
    testcase d_0810:
        description "chapters/4/script-ch4_6.rpy:403 Мы действовали по собственной воле. Ни разу "
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Мы действовали по собственной воле. Ни разу я не подумала, что виновата принцесса." timeout 60.0
        assert "Мы действовали по собственной воле. Ни разу я не подумала, что виновата принцесса."
    testcase d_0811:
        description "chapters/4/script-ch4_6.rpy:408 Мм… Спасибо, Луиза."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Мм… Спасибо, Луиза." timeout 60.0
        assert "Мм… Спасибо, Луиза."
    testcase d_0812:
        description "chapters/4/script-ch4_6.rpy:411 Что ж, у меня теперь множество дел, которые "
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Что ж, у меня теперь множество дел, которые нужно привести в порядок. Позвольте откланяться." timeout 60.0
        assert "Что ж, у меня теперь множество дел, которые нужно привести в порядок. Позвольте откланяться."
    testcase d_0813:
        description "chapters/4/script-ch4_6.rpy:425 Сайто-сан!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Сайто-сан!!" timeout 60.0
        assert "Сайто-сан!!"
    testcase d_0814:
        description "chapters/4/script-ch4_6.rpy:431 Хирага-кун!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Хирага-кун!!" timeout 60.0
        assert "Хирага-кун!!"
    testcase d_0815:
        description "chapters/4/script-ch4_6.rpy:440 Эй, вы двое — оба целы?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Эй, вы двое — оба целы?" timeout 60.0
        assert "Эй, вы двое — оба целы?"
    testcase d_0816:
        description "chapters/4/script-ch4_6.rpy:446 Да. Солдаты замка надлежащим образом позабот"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да. Солдаты замка надлежащим образом позаботились о нашей безопасности." timeout 60.0
        assert "Да. Солдаты замка надлежащим образом позаботились о нашей безопасности."
    testcase d_0817:
        description "chapters/4/script-ch4_6.rpy:453 Хирага-кун, ты в порядке?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Хирага-кун, ты в порядке?" timeout 60.0
        assert "Хирага-кун, ты в порядке?"
    testcase d_0818:
        description "chapters/4/script-ch4_6.rpy:458 Я в порядке. Даже если и ранен, то царапина "
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Я в порядке. Даже если и ранен, то царапина и ничего больше." timeout 60.0
        assert "Я в порядке. Даже если и ранен, то царапина и ничего больше."
    testcase d_0819:
        description "chapters/4/script-ch4_6.rpy:467 Но я рада, что пострадала не ты, Харуна."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Но я рада, что пострадала не ты, Харуна." timeout 60.0
        assert "Но я рада, что пострадала не ты, Харуна."
    testcase d_0820:
        description "chapters/4/script-ch4_6.rpy:473 Спасибо, Луиза-сан. Позвольте мне хотя бы по"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Спасибо, Луиза-сан. Позвольте мне хотя бы поблагодарить." timeout 60.0
        assert "Спасибо, Луиза-сан. Позвольте мне хотя бы поблагодарить."
    testcase d_0821:
        description "chapters/4/script-ch4_6.rpy:478 Ничего, не стоит внимания. Тем самым вопрос "
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Ничего, не стоит внимания. Тем самым вопрос с Харуной между Академией и дворцом закрыт." timeout 60.0
        assert "Ничего, не стоит внимания. Тем самым вопрос с Харуной между Академией и дворцом закрыт."
    testcase d_0822:
        description "chapters/4/script-ch4_6.rpy:483 Но проблема ещё не решена."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Но проблема ещё не решена." timeout 60.0
        assert "Но проблема ещё не решена."
    testcase d_0823:
        description "chapters/4/script-ch4_6.rpy:490 Что? Разве что-то ещё осталось?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Что? Разве что-то ещё осталось?" timeout 60.0
        assert "Что? Разве что-то ещё осталось?"
    testcase d_0824:
        description "chapters/4/script-ch4_6.rpy:495 Да, именно так. Это очень серьёзная проблема"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да, именно так. Это очень серьёзная проблема." timeout 60.0
        assert "Да, именно так. Это очень серьёзная проблема."
    testcase d_0825:
        description "chapters/4/script-ch4_6.rpy:502 Что же это за проблема?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Что же это за проблема?" timeout 60.0
        assert "Что же это за проблема?"
    testcase d_0826:
        description "chapters/4/script-ch4_6.rpy:507 Если сказать прямо — деньги. Хотя она и прос"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Если сказать прямо — деньги. Хотя она и простолюдинка, но ведь к ней прибавилась ещё и девушка, так? Текущей суммы на её содержание будет совсем недостаточно." timeout 60.0
        assert "Если сказать прямо — деньги. Хотя она и простолюдинка, но ведь к ней прибавилась ещё и девушка, так? Текущей суммы на её содержание будет совсем недостаточно."
    testcase d_0827:
        description "chapters/4/script-ch4_6.rpy:514 Хех~. Вот какая разница в отношении к нам по"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Хех~. Вот какая разница в отношении к нам по сравнению со мной, моя госпожа." timeout 60.0
        assert "Хех~. Вот какая разница в отношении к нам по сравнению со мной, моя госпожа."
    testcase d_0828:
        description "chapters/4/script-ch4_6.rpy:519 Простите, у вас в голове что-то перепуталось"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Простите, у вас в голове что-то перепуталось? Вы же фамильяр. Это само собой разумеется." timeout 60.0
        assert "Простите, у вас в голове что-то перепуталось? Вы же фамильяр. Это само собой разумеется."
    testcase d_0829:
        description "chapters/4/script-ch4_6.rpy:529 Содержать фамильяра — долг хозяина. В этом в"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Содержать фамильяра — долг хозяина. В этом всё в порядке. Но вот Харуна…" timeout 60.0
        assert "Содержать фамильяра — долг хозяина. В этом всё в порядке. Но вот Харуна…"
    testcase d_0830:
        description "chapters/4/script-ch4_6.rpy:536 Верно. Если бы мы поскорее нашли способ верн"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Верно. Если бы мы поскорее нашли способ вернуться в Японию…" timeout 60.0
        assert "Верно. Если бы мы поскорее нашли способ вернуться в Японию…"
    testcase d_0831:
        description "chapters/4/script-ch4_6.rpy:543 Да… верно…"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да… верно…" timeout 60.0
        assert "Да… верно…"
    testcase d_0832:
        description "chapters/4/script-ch4_6.rpy:552 О! Отличная мысль! Харуна-сан, не хотите ли "
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "О! Отличная мысль! Харуна-сан, не хотите ли вы помочь нам с кухонной работой в Академии?" timeout 60.0
        assert "О! Отличная мысль! Харуна-сан, не хотите ли вы помочь нам с кухонной работой в Академии?"
    testcase d_0833:
        description "chapters/4/script-ch4_6.rpy:558 О…! Точно! Хорошая же мысль!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "О…! Точно! Хорошая же мысль!" timeout 60.0
        assert "О…! Точно! Хорошая же мысль!"
    testcase d_0834:
        description "chapters/4/script-ch4_6.rpy:582 Харуна! Я тоже считаю, что отличная идея!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Харуна! Я тоже считаю, что отличная идея!" timeout 60.0
        assert "Харуна! Я тоже считаю, что отличная идея!"
    testcase d_0835:
        description "chapters/4/script-ch4_6.rpy:588 И почему Сайто так этому радуется?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "И почему Сайто так этому радуется?" timeout 60.0
        assert "И почему Сайто так этому радуется?"
    testcase d_0836:
        description "chapters/4/script-ch4_6.rpy:593 Да нет, я вовсе не радуюсь."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да нет, я вовсе не радуюсь." timeout 60.0
        assert "Да нет, я вовсе не радуюсь."
    testcase d_0837:
        description "chapters/4/script-ch4_6.rpy:598 …Хм."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Хм." timeout 60.0
        assert "…Хм."
    testcase d_0838:
        description "chapters/4/script-ch4_6.rpy:607 Хм, но я всю жизнь поручала все домашние дел"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Хм, но я всю жизнь поручала все домашние дела родителям… Право же, не знаю, смогу ли я чем-то помочь…" timeout 60.0
        assert "Хм, но я всю жизнь поручала все домашние дела родителям… Право же, не знаю, смогу ли я чем-то помочь…"
    testcase d_0839:
        description "chapters/4/script-ch4_6.rpy:613 Не стоит беспокоиться. Все здесь добры и при"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Не стоит беспокоиться. Все здесь добры и приветливы. Они научат тебя всему — шаг за шагом, обстоятельно." timeout 60.0
        assert "Не стоит беспокоиться. Все здесь добры и приветливы. Они научат тебя всему — шаг за шагом, обстоятельно."
    testcase d_0840:
        description "chapters/4/script-ch4_6.rpy:618 Если у Харуна-сан будет желание, пусть не ст"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Если у Харуна-сан будет желание, пусть не стесняется обращаться к любому из нас." timeout 60.0
        assert "Если у Харуна-сан будет желание, пусть не стесняется обращаться к любому из нас."
    testcase d_0841:
        description "chapters/4/script-ch4_6.rpy:623 Да… Спасибо."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да… Спасибо." timeout 60.0
        assert "Да… Спасибо."
    testcase d_0842:
        description "chapters/4/script-ch4_6.rpy:705 Сиеста сказала, что Луиза здесь. А книг-то ц"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Сиеста сказала, что Луиза здесь. А книг-то целая гора." timeout 60.0
        assert "Сиеста сказала, что Луиза здесь. А книг-то целая гора."
    testcase d_0843:
        description "chapters/4/script-ch4_6.rpy:710 Луиза! Ты тут?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Луиза! Ты тут?" timeout 60.0
        assert "Луиза! Ты тут?"
    testcase d_0844:
        description "chapters/4/script-ch4_6.rpy:719 Сайто, в библиотеке нужно соблюдать тишину. "
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Сайто, в библиотеке нужно соблюдать тишину. Манеры, помнишь?" timeout 60.0
        assert "Сайто, в библиотеке нужно соблюдать тишину. Манеры, помнишь?"
    testcase d_0845:
        description "chapters/4/script-ch4_6.rpy:725 А, извини. Ого, а это целая гора книг. Ты вс"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "А, извини. Ого, а это целая гора книг. Ты все их прочитала?" timeout 60.0
        assert "А, извини. Ого, а это целая гора книг. Ты все их прочитала?"
    testcase d_0846:
        description "chapters/4/script-ch4_6.rpy:729 Это книги по магии. Среди них есть ценные тр"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Это книги по магии. Среди них есть ценные труды, написанные по легендам об Основателе Бримире Варитори, дошедшие до нас из глубокой старины." timeout 60.0
        assert "Это книги по магии. Среди них есть ценные труды, написанные по легендам об Основателе Бримире Варитори, дошедшие до нас из глубокой старины."
    testcase d_0847:
        description "chapters/4/script-ch4_6.rpy:732 По сути, читать эти книги без разрешения дво"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "По сути, читать эти книги без разрешения дворца нельзя, но я получила его от принцессы." timeout 60.0
        assert "По сути, читать эти книги без разрешения дворца нельзя, но я получила его от принцессы."
    testcase d_0848:
        description "chapters/4/script-ch4_6.rpy:735 Хм, я совсем ничего не понял. Что ты изучаеш"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Хм, я совсем ничего не понял. Что ты изучаешь?" timeout 60.0
        assert "Хм, я совсем ничего не понял. Что ты изучаешь?"
    testcase d_0849:
        description "chapters/4/script-ch4_6.rpy:738 …Магию Пустоты."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "…Магию Пустоты." timeout 60.0
        assert "…Магию Пустоты."
    testcase d_0850:
        description "chapters/4/script-ch4_6.rpy:744 Сила, слишком великая для человеческих рук."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Сила, слишком великая для человеческих рук." timeout 60.0
        assert "Сила, слишком великая для человеческих рук."
    testcase d_0851:
        description "chapters/4/script-ch4_6.rpy:749 Это… немного беспокоит, знаешь. Когда я оста"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Это… немного беспокоит, знаешь. Когда я остаюсь одна… меня всё время томит тревога." timeout 60.0
        assert "Это… немного беспокоит, знаешь. Когда я остаюсь одна… меня всё время томит тревога."
    testcase d_0852:
        description "chapters/4/script-ch4_6.rpy:752 Всё-таки… жутковато же. У меня магия пока не"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Всё-таки… жутковато же. У меня магия пока несовершенна и по сути непознаваема." timeout 60.0
        assert "Всё-таки… жутковато же. У меня магия пока несовершенна и по сути непознаваема."
    testcase d_0853:
        description "chapters/4/script-ch4_6.rpy:757 Я читала, надеясь узнать хоть что-нибудь нов"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Я читала, надеясь узнать хоть что-нибудь новое… но я не поняла ровно ничего." timeout 60.0
        assert "Я читала, надеясь узнать хоть что-нибудь новое… но я не поняла ровно ничего."
    testcase d_0854:
        description "chapters/4/script-ch4_6.rpy:772 Луиза ужасно серьёзная, да?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Луиза ужасно серьёзная, да?" timeout 60.0
        assert "Луиза ужасно серьёзная, да?"
    testcase d_0855:
        description "chapters/4/script-ch4_6.rpy:777 О? Это плохо?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "О? Это плохо?" timeout 60.0
        assert "О? Это плохо?"
    testcase d_0856:
        description "chapters/4/script-ch4_6.rpy:780 Нет, я бы никогда не дотянул до неё. Э-э, не"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Нет, я бы никогда не дотянул до неё. Э-э, нет, я не то имел в виду—" timeout 60.0
        assert "Нет, я бы никогда не дотянул до неё. Э-э, нет, я не то имел в виду—"
    testcase d_0857:
        description "chapters/4/script-ch4_6.rpy:783 Когда она занята делом, она кажется… совсем "
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Когда она занята делом, она кажется… совсем другой, чем когда она со мной." timeout 60.0
        assert "Когда она занята делом, она кажется… совсем другой, чем когда она со мной."
    testcase d_0858:
        description "chapters/4/script-ch4_6.rpy:786 Честно?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0859:
        description "chapters/4/script-ch4_6.rpy:804 Если бы это сработало, я бы успокоилась, но…"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Если бы это сработало, я бы успокоилась, но… нет, так тоже не выйдет." timeout 60.0
        assert "Если бы это сработало, я бы успокоилась, но… нет, так тоже не выйдет."
    testcase d_0860:
        description "chapters/4/script-ch4_6.rpy:807 В конце концов, откуда эта сила и куда она н"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "В конце концов, откуда эта сила и куда она направлена… я никак не могу понять это в одиночку." timeout 60.0
        assert "В конце концов, откуда эта сила и куда она направлена… я никак не могу понять это в одиночку."
    testcase d_0861:
        description "chapters/4/script-ch4_6.rpy:810 Если так подумать… я даже не носитель Пустот"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Если так подумать… я даже не носитель Пустоты, я всего лишь—" timeout 60.0
        assert "Если так подумать… я даже не носитель Пустоты, я всего лишь—"
    testcase d_0862:
        description "chapters/4/script-ch4_6.rpy:815 —может, человек, которого тянет к Пустоте."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "—может, человек, которого тянет к Пустоте." timeout 60.0
        assert "—может, человек, которого тянет к Пустоте."
    testcase d_0863:
        description "chapters/4/script-ch4_6.rpy:827 Если уж речь о книгах, может, стоит посовето"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Если уж речь о книгах, может, стоит посоветоваться с Табитой?" timeout 60.0
        assert "Если уж речь о книгах, может, стоит посоветоваться с Табитой?"
    testcase d_0864:
        description "chapters/4/script-ch4_6.rpy:832 Понятно, Табита. Если я скажу, что ищу книги"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Понятно, Табита. Если я скажу, что ищу книги об Основателе Бримире, она, может быть, что-то знает." timeout 60.0
        assert "Понятно, Табита. Если я скажу, что ищу книги об Основателе Бримире, она, может быть, что-то знает."
    testcase d_0865:
        description "chapters/4/script-ch4_6.rpy:836 Ну, я же не могу сказать Табите, что изучаю "
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Ну, я же не могу сказать Табите, что изучаю силу Пустоты, верно?" timeout 60.0
        assert "Ну, я же не могу сказать Табите, что изучаю силу Пустоты, верно?"
    testcase d_0866:
        description "chapters/4/script-ch4_6.rpy:841 Верно, но ладно. Когда вернёмся в Академию, "
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Верно, но ладно. Когда вернёмся в Академию, попрошу у неё совета." timeout 60.0
        assert "Верно, но ладно. Когда вернёмся в Академию, попрошу у неё совета."
    testcase d_0867:
        description "chapters/4/script-ch4_6.rpy:849 С завтрашнего дня ты начнёшь расследование б"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "С завтрашнего дня ты начнёшь расследование бомбиста, верно?" timeout 60.0
        assert "С завтрашнего дня ты начнёшь расследование бомбиста, верно?"
    testcase d_0868:
        description "chapters/4/script-ch4_6.rpy:852 Следи, чтобы из-за магии ты себя не надорвал"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Следи, чтобы из-за магии ты себя не надорвал, а то долго не протянешь." timeout 60.0
        assert "Следи, чтобы из-за магии ты себя не надорвал, а то долго не протянешь."
    testcase d_0869:
        description "chapters/4/script-ch4_6.rpy:857 Знаю, знаю."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Знаю, знаю." timeout 60.0
        assert "Знаю, знаю."
    testcase d_0870:
        description "chapters/4/script-ch4_6.rpy:860 Но, может, мне тоже стоит перенять её серьёз"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Но, может, мне тоже стоит перенять её серьёзность и преданность. Только вот мечом-то махать мне никак нельзя." timeout 60.0
        assert "Но, может, мне тоже стоит перенять её серьёзность и преданность. Только вот мечом-то махать мне никак нельзя."
    testcase d_0871:
        description "chapters/4/script-ch4_6.rpy:863 Тебе не обязательно меня копировать. Это был"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Тебе не обязательно меня копировать. Это было бы совсем не в твоём духе." timeout 60.0
        assert "Тебе не обязательно меня копировать. Это было бы совсем не в твоём духе."
    testcase d_0872:
        description "chapters/4/script-ch4_6.rpy:866 Тогда и я пойду к себе в комнату."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Тогда и я пойду к себе в комнату." timeout 60.0
        assert "Тогда и я пойду к себе в комнату."
    testcase d_0873:
        description "chapters/4/script-ch4_6.rpy:884 Сайто."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Сайто." timeout 60.0
        assert "Сайто."
    testcase d_0874:
        description "chapters/4/script-ch4_6.rpy:889 Ч-чего?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Ч-чего?" timeout 60.0
        assert "Ч-чего?"
    testcase d_0875:
        description "chapters/4/script-ch4_6.rpy:894 Спасибо."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Спасибо." timeout 60.0
        assert "Спасибо."
    testcase d_0876:
        description "chapters/4/script-ch4_6.rpy:923 Добрый вечер, Сиеста."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Добрый вечер, Сиеста." timeout 60.0
        assert "Добрый вечер, Сиеста."
    testcase d_0877:
        description "chapters/4/script-ch4_6.rpy:926 Э…? Сайто-сан?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Э…? Сайто-сан?" timeout 60.0
        assert "Э…? Сайто-сан?"
    testcase d_0878:
        description "chapters/4/script-ch4_6.rpy:932 …Ва-а! Сайто-сан! Пожалуйста, заходите смело"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "…Ва-а! Сайто-сан! Пожалуйста, заходите смело!" timeout 60.0
        assert "…Ва-а! Сайто-сан! Пожалуйста, заходите смело!"
    testcase d_0879:
        description "chapters/4/script-ch4_6.rpy:947 Э-э, Сайто-сан, простите! Я сегодня пришла б"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Э-э, Сайто-сан, простите! Я сегодня пришла без предупреждения, сама по себе…" timeout 60.0
        assert "Э-э, Сайто-сан, простите! Я сегодня пришла без предупреждения, сама по себе…"
    testcase d_0880:
        description "chapters/4/script-ch4_6.rpy:953 Н-нет, всё уже уладилось. Не волнуйся. Я про"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Н-нет, всё уже уладилось. Не волнуйся. Я просто… был ошеломлён, вот и всё." timeout 60.0
        assert "Н-нет, всё уже уладилось. Не волнуйся. Я просто… был ошеломлён, вот и всё."
    testcase d_0881:
        description "chapters/4/script-ch4_6.rpy:958 Некоторое время был бомбист, и я подумала… я"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Некоторое время был бомбист, и я подумала… я не знала, чем всё кончится." timeout 60.0
        assert "Некоторое время был бомбист, и я подумала… я не знала, чем всё кончится."
    testcase d_0882:
        description "chapters/4/script-ch4_6.rpy:963 Я так рада, что Сайто-сан победил бомбиста и"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Я так рада, что Сайто-сан победил бомбиста и остался цел." timeout 60.0
        assert "Я так рада, что Сайто-сан победил бомбиста и остался цел."
    testcase d_0883:
        description "chapters/4/script-ch4_6.rpy:968 Даже после того, как мы эвакуировались, я вс"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Даже после того, как мы эвакуировались, я всё молилась, чтобы Сайто-сан был в безопасности. Знаете?" timeout 60.0
        assert "Даже после того, как мы эвакуировались, я всё молилась, чтобы Сайто-сан был в безопасности. Знаете?"
    testcase d_0884:
        description "chapters/4/script-ch4_6.rpy:973 А-а, это… немного смущает…"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "А-а, это… немного смущает…" timeout 60.0
        assert "А-а, это… немного смущает…"
    testcase d_0885:
        description "chapters/4/script-ch4_6.rpy:978 Но мадемуазель Вальер и правда лично знакома"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Но мадемуазель Вальер и правда лично знакома с Её Величеством, не так ли?" timeout 60.0
        assert "Но мадемуазель Вальер и правда лично знакома с Её Величеством, не так ли?"
    testcase d_0886:
        description "chapters/4/script-ch4_6.rpy:983 Да, я тоже сначала удивился. Оказалось, в де"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Да, я тоже сначала удивился. Оказалось, в детстве мы с ней вместе играли." timeout 60.0
        assert "Да, я тоже сначала удивился. Оказалось, в детстве мы с ней вместе играли."
    testcase d_0887:
        description "chapters/4/script-ch4_6.rpy:988 Знаете, я всё думаю. Почему же я родилась пр"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Знаете, я всё думаю. Почему же я родилась простолюдинкой?" timeout 60.0
        assert "Знаете, я всё думаю. Почему же я родилась простолюдинкой?"
    testcase d_0888:
        description "chapters/4/script-ch4_6.rpy:998 Разве не странно, что положение определяется"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Разве не странно, что положение определяется в момент рождения?" timeout 60.0
        assert "Разве не странно, что положение определяется в момент рождения?"
    testcase d_0889:
        description "chapters/4/script-ch4_6.rpy:1003 Нет, я понимаю, что мне не полагается говори"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Нет, я понимаю, что мне не полагается говорить такое." timeout 60.0
        assert "Нет, я понимаю, что мне не полагается говорить такое."
    testcase d_0890:
        description "chapters/4/script-ch4_6.rpy:1008 Но, может, именно потому, что я такая — прос"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Но, может, именно потому, что я такая — простолюдинка, — я и влечусь к вам, Сайто-сан." timeout 60.0
        assert "Но, может, именно потому, что я такая — простолюдинка, — я и влечусь к вам, Сайто-сан."
    testcase d_0891:
        description "chapters/4/script-ch4_6.rpy:1013 Ко мне?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Ко мне?" timeout 60.0
        assert "Ко мне?"
    testcase d_0892:
        description "chapters/4/script-ch4_6.rpy:1018 Вы свободный человек, Сайто-сан. Вас ничто н"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Вы свободный человек, Сайто-сан. Вас ничто не связывает." timeout 60.0
        assert "Вы свободный человек, Сайто-сан. Вас ничто не связывает."
    testcase d_0893:
        description "chapters/4/script-ch4_6.rpy:1021 Вы преодолеваете всё то, что мы, считая это "
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Вы преодолеваете всё то, что мы, считая это обычным делом, не замечаем вовсе. Вы невероятный человек." timeout 60.0
        assert "Вы преодолеваете всё то, что мы, считая это обычным делом, не замечаем вовсе. Вы невероятный человек."
    testcase d_0894:
        description "chapters/4/script-ch4_6.rpy:1031 Да. Конечно, так и есть."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Да. Конечно, так и есть." timeout 60.0
        assert "Да. Конечно, так и есть."
    testcase d_0895:
        description "chapters/4/script-ch4_6.rpy:1051 Ничего подобного. Ты преувеличиваешь, Сиеста"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Ничего подобного. Ты преувеличиваешь, Сиеста." timeout 60.0
        assert "Ничего подобного. Ты преувеличиваешь, Сиеста."
    testcase d_0896:
        description "chapters/4/script-ch4_6.rpy:1056 Честно?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0897:
        description "chapters/4/script-ch4_6.rpy:1059 Именно. Я не супергерой и не маг."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Именно. Я не супергерой и не маг." timeout 60.0
        assert "Именно. Я не супергерой и не маг."
    testcase d_0898:
        description "chapters/4/script-ch4_6.rpy:1064 Наверное. Просто человек без здравого смысла"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Наверное. Просто человек без здравого смысла?" timeout 60.0
        assert "Наверное. Просто человек без здравого смысла?"
    testcase d_0899:
        description "chapters/4/script-ch4_6.rpy:1069 Без здравого смысла… что ли?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Без здравого смысла… что ли?" timeout 60.0
        assert "Без здравого смысла… что ли?"
    testcase d_0900:
        description "chapters/4/script-ch4_6.rpy:1084 В моём мире? Пожалуй, обычное дело. Кое-где "
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "В моём мире? Пожалуй, обычное дело. Кое-где сословные порядки ещё сохранились, но в целом ничего особенного." timeout 60.0
        assert "В моём мире? Пожалуй, обычное дело. Кое-где сословные порядки ещё сохранились, но в целом ничего особенного."
    testcase d_0901:
        description "chapters/4/script-ch4_6.rpy:1089 Неужели…? Хотелось бы мне родиться в вашем м"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Неужели…? Хотелось бы мне родиться в вашем мире. Должно быть, это чудесное место, правда?" timeout 60.0
        assert "Неужели…? Хотелось бы мне родиться в вашем мире. Должно быть, это чудесное место, правда?"
    testcase d_0902:
        description "chapters/4/script-ch4_6.rpy:1095 Не знаю. У моего мира свои проблемы. Думаю, "
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Не знаю. У моего мира свои проблемы. Думаю, проблемы везде одинаковые." timeout 60.0
        assert "Не знаю. У моего мира свои проблемы. Думаю, проблемы везде одинаковые."
    testcase d_0903:
        description "chapters/4/script-ch4_6.rpy:1100 Везде одинаковые…?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Везде одинаковые…?" timeout 60.0
        assert "Везде одинаковые…?"
    testcase d_0904:
        description "chapters/4/script-ch4_6.rpy:1115 Думаю, всё благодаря силе Луизы. Честно гово"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Думаю, всё благодаря силе Луизы. Честно говоря, я до сих пор жив лишь потому, что у Луизы есть сила." timeout 60.0
        assert "Думаю, всё благодаря силе Луизы. Честно говоря, я до сих пор жив лишь потому, что у Луизы есть сила."
    testcase d_0905:
        description "chapters/4/script-ch4_6.rpy:1120 Сила мадемуазель Вальер…?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Сила мадемуазель Вальер…?" timeout 60.0
        assert "Сила мадемуазель Вальер…?"
    testcase d_0906:
        description "chapters/4/script-ch4_6.rpy:1134 Но у тебя тоже есть замечательная сила, Сиес"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Но у тебя тоже есть замечательная сила, Сиеста." timeout 60.0
        assert "Но у тебя тоже есть замечательная сила, Сиеста."
    testcase d_0907:
        description "chapters/4/script-ch4_6.rpy:1139 Честно?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0908:
        description "chapters/4/script-ch4_6.rpy:1144 Твоя улыбка. В ней уже столько обаяния."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Твоя улыбка. В ней уже столько обаяния." timeout 60.0
        assert "Твоя улыбка. В ней уже столько обаяния."
    testcase d_0909:
        description "chapters/4/script-ch4_6.rpy:1147 Вот как?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Вот как?" timeout 60.0
        assert "Вот как?"
    testcase d_0910:
        description "chapters/4/script-ch4_6.rpy:1152 Можешь не сомневаться. Я гарантирую. Улыбка "
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Можешь не сомневаться. Я гарантирую. Улыбка Сиесты — лучшая в мире." timeout 60.0
        assert "Можешь не сомневаться. Я гарантирую. Улыбка Сиесты — лучшая в мире."
    testcase d_0911:
        description "chapters/4/script-ch4_6.rpy:1157 Ну… что вы, Сайто-сан."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Ну… что вы, Сайто-сан." timeout 60.0
        assert "Ну… что вы, Сайто-сан."
    testcase d_0912:
        description "chapters/4/script-ch4_6.rpy:1162 Тебе не нужно считаться с положением. У Сиес"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Тебе не нужно считаться с положением. У Сиесты есть кое-что замечательное, так что можешь не волноваться." timeout 60.0
        assert "Тебе не нужно считаться с положением. У Сиесты есть кое-что замечательное, так что можешь не волноваться."
    testcase d_0913:
        description "chapters/4/script-ch4_6.rpy:1167 Ты точно сможешь быть счастливой."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Ты точно сможешь быть счастливой." timeout 60.0
        assert "Ты точно сможешь быть счастливой."
    testcase d_0914:
        description "chapters/4/script-ch4_6.rpy:1172 Да, я поняла. Спасибо."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Да, я поняла. Спасибо." timeout 60.0
        assert "Да, я поняла. Спасибо."
    testcase d_0915:
        description "chapters/4/script-ch4_6.rpy:1198 А-а-а-а-а-а. А-а-а-а."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "А-а-а-а-а-а. А-а-а-а." timeout 60.0
        assert "А-а-а-а-а-а. А-а-а-а."
    testcase d_0916:
        description "chapters/4/script-ch4_6.rpy:1203 Харуна?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Харуна?" timeout 60.0
        assert "Харуна?"
    testcase d_0917:
        description "chapters/4/script-ch4_6.rpy:1215 Кя-я! Хирага-кун! Ты тут был…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Кя-я! Хирага-кун! Ты тут был…" timeout 60.0
        assert "Кя-я! Хирага-кун! Ты тут был…"
    testcase d_0918:
        description "chapters/4/script-ch4_6.rpy:1223 Я просто… зашёл посмотреть, как ты. …Я тебе "
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Я просто… зашёл посмотреть, как ты. …Я тебе помешал?" timeout 60.0
        assert "Я просто… зашёл посмотреть, как ты. …Я тебе помешал?"
    testcase d_0919:
        description "chapters/4/script-ch4_6.rpy:1226 Нет-нет. Всё в порядке."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Нет-нет. Всё в порядке." timeout 60.0
        assert "Нет-нет. Всё в порядке."
    testcase d_0920:
        description "chapters/4/script-ch4_6.rpy:1229 Так что за песню ты пела?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Так что за песню ты пела?" timeout 60.0
        assert "Так что за песню ты пела?"
    testcase d_0921:
        description "chapters/4/script-ch4_6.rpy:1232 Песню, которую мы должны спеть на следующей "
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Песню, которую мы должны спеть на следующей встрече хора." timeout 60.0
        assert "Песню, которую мы должны спеть на следующей встрече хора."
    testcase d_0922:
        description "chapters/4/script-ch4_6.rpy:1237 Но я не думала, что ты услышишь… Немного нел"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Но я не думала, что ты услышишь… Немного неловко." timeout 60.0
        assert "Но я не думала, что ты услышишь… Немного неловко."
    testcase d_0923:
        description "chapters/4/script-ch4_6.rpy:1242 Нет, ты хорошо спела. Ну же, я совсем петь н"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Нет, ты хорошо спела. Ну же, я совсем петь не умею." timeout 60.0
        assert "Нет, ты хорошо спела. Ну же, я совсем петь не умею."
    testcase d_0924:
        description "chapters/4/script-ch4_6.rpy:1245 Ничего подобного… У-у, так неловко."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Ничего подобного… У-у, так неловко." timeout 60.0
        assert "Ничего подобного… У-у, так неловко."
    testcase d_0925:
        description "chapters/4/script-ch4_6.rpy:1250 Харуна, ты состояла в хоре?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Харуна, ты состояла в хоре?" timeout 60.0
        assert "Харуна, ты состояла в хоре?"
    testcase d_0926:
        description "chapters/4/script-ch4_6.rpy:1255 Да, точно так. Но в основной состав я, навер"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Да, точно так. Но в основной состав я, наверное, не потяну…" timeout 60.0
        assert "Да, точно так. Но в основной состав я, наверное, не потяну…"
    testcase d_0927:
        description "chapters/4/script-ch4_6.rpy:1260 Не знаю. Я бы, кажется, точно попал в основн"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Не знаю. Я бы, кажется, точно попал в основной состав." timeout 60.0
        assert "Не знаю. Я бы, кажется, точно попал в основной состав."
    testcase d_0928:
        description "chapters/4/script-ch4_6.rpy:1265 Спасибо, Хирага-кун."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Спасибо, Хирага-кун." timeout 60.0
        assert "Спасибо, Хирага-кун."
    testcase d_0929:
        description "chapters/4/script-ch4_6.rpy:1270 А у хора бывают состязания?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "А у хора бывают состязания?" timeout 60.0
        assert "А у хора бывают состязания?"
    testcase d_0930:
        description "chapters/4/script-ch4_6.rpy:1275 Да, несколько. В больших сначала отборочные "
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Да, несколько. В больших сначала отборочные на уровне района, потом на уровне области, а потом уже общегосударственные." timeout 60.0
        assert "Да, несколько. В больших сначала отборочные на уровне района, потом на уровне области, а потом уже общегосударственные."
    testcase d_0931:
        description "chapters/4/script-ch4_6.rpy:1278 Хех, как у спортивной секции."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Хех, как у спортивной секции." timeout 60.0
        assert "Хех, как у спортивной секции."
    testcase d_0932:
        description "chapters/4/script-ch4_6.rpy:1281 Конечно, есть и маленькие, но все обычно стр"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Конечно, есть и маленькие, но все обычно стремятся к большим состязаниям, понимаешь?" timeout 60.0
        assert "Конечно, есть и маленькие, но все обычно стремятся к большим состязаниям, понимаешь?"
    testcase d_0933:
        description "chapters/4/script-ch4_6.rpy:1286 Но в этом году на состязания… никак не попас"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Но в этом году на состязания… никак не попасть, правда…" timeout 60.0
        assert "Но в этом году на состязания… никак не попасть, правда…"
    testcase d_0934:
        description "chapters/4/script-ch4_6.rpy:1296 Д-да. Харуна, ты ходишь в караоке?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Д-да. Харуна, ты ходишь в караоке?" timeout 60.0
        assert "Д-да. Харуна, ты ходишь в караоке?"
    testcase d_0935:
        description "chapters/4/script-ch4_6.rpy:1301 Караоке? Хм, иногда… наверное. А ты, Хирага-"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Караоке? Хм, иногда… наверное. А ты, Хирага-кун?" timeout 60.0
        assert "Караоке? Хм, иногда… наверное. А ты, Хирага-кун?"
    testcase d_0936:
        description "chapters/4/script-ch4_6.rpy:1306 Я тоже, иногда…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Я тоже, иногда…" timeout 60.0
        assert "Я тоже, иногда…"
    testcase d_0937:
        description "chapters/4/script-ch4_6.rpy:1309 Какие песни ты поёшь, Хирага-кун?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Какие песни ты поёшь, Хирага-кун?" timeout 60.0
        assert "Какие песни ты поёшь, Хирага-кун?"
    testcase d_0938:
        description "chapters/4/script-ch4_6.rpy:1314 Хм… дай подумать…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Хм… дай подумать…" timeout 60.0
        assert "Хм… дай подумать…"
    testcase d_0939:
        description "chapters/4/script-ch4_6.rpy:1330 Наверное, японские. Ведь есть песни, под кот"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Наверное, японские. Ведь есть песни, под которые все вместе могут завестись." timeout 60.0
        assert "Наверное, японские. Ведь есть песни, под которые все вместе могут завестись."
    testcase d_0940:
        description "chapters/4/script-ch4_6.rpy:1335 Хм, понятно. Модные песни мне никак не даютс"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Хм, понятно. Модные песни мне никак не даются." timeout 60.0
        assert "Хм, понятно. Модные песни мне никак не даются."
    testcase d_0941:
        description "chapters/4/script-ch4_6.rpy:1340 В магазине у дороги по внутреннему радио игр"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "В магазине у дороги по внутреннему радио играют песни, и если слушать, то они сами запоминаются." timeout 60.0
        assert "В магазине у дороги по внутреннему радио играют песни, и если слушать, то они сами запоминаются."
    testcase d_0942:
        description "chapters/4/script-ch4_6.rpy:1345 Хех. Это тебе мудрость житейская, можно сказ"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Хех. Это тебе мудрость житейская, можно сказать." timeout 60.0
        assert "Хех. Это тебе мудрость житейская, можно сказать."
    testcase d_0943:
        description "chapters/4/script-ch4_6.rpy:1350 Ха-ха."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Ха-ха." timeout 60.0
        assert "Ха-ха."
    testcase d_0944:
        description "chapters/4/script-ch4_6.rpy:1365 На самом деле я пою западную музыку."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "На самом деле я пою западную музыку." timeout 60.0
        assert "На самом деле я пою западную музыку."
    testcase d_0945:
        description "chapters/4/script-ch4_6.rpy:1370 Э, ты поёшь по-английски? Ты хорошо знаешь а"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Э, ты поёшь по-английски? Ты хорошо знаешь английский, Хирага-кун?" timeout 60.0
        assert "Э, ты поёшь по-английски? Ты хорошо знаешь английский, Хирага-кун?"
    testcase d_0946:
        description "chapters/4/script-ch4_6.rpy:1376 Н-ну, не то чтобы. Ну, в смысле, примерно по"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Н-ну, не то чтобы. Ну, в смысле, примерно понимаю, о чём там…" timeout 60.0
        assert "Н-ну, не то чтобы. Ну, в смысле, примерно понимаю, о чём там…"
    testcase d_0947:
        description "chapters/4/script-ch4_6.rpy:1381 По сути, я просто повторяю интонацию и пою т"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "По сути, я просто повторяю интонацию и пою так, будто понимаю, что делаю, да?" timeout 60.0
        assert "По сути, я просто повторяю интонацию и пою так, будто понимаю, что делаю, да?"
    testcase d_0948:
        description "chapters/4/script-ch4_6.rpy:1386 И всё равно это здорово."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "И всё равно это здорово." timeout 60.0
        assert "И всё равно это здорово."
    testcase d_0949:
        description "chapters/4/script-ch4_6.rpy:1400 На самом деле я в основном слушаю. Пою мало…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "На самом деле я в основном слушаю. Пою мало…" timeout 60.0
        assert "На самом деле я в основном слушаю. Пою мало…"
    testcase d_0950:
        description "chapters/4/script-ch4_6.rpy:1405 И зря. Ты же пришёл петь."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "И зря. Ты же пришёл петь." timeout 60.0
        assert "И зря. Ты же пришёл петь."
    testcase d_0951:
        description "chapters/4/script-ch4_6.rpy:1411 Просто не чувствую себя уверенно, когда пою."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Просто не чувствую себя уверенно, когда пою." timeout 60.0
        assert "Просто не чувствую себя уверенно, когда пою."
    testcase d_0952:
        description "chapters/4/script-ch4_6.rpy:1416 Говорят, если начать петь вместе с другими, "
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Говорят, если начать петь вместе с другими, слух развивается. Как-нибудь попробуем спеть вместе?" timeout 60.0
        assert "Говорят, если начать петь вместе с другими, слух развивается. Как-нибудь попробуем спеть вместе?"
    testcase d_0953:
        description "chapters/4/script-ch4_6.rpy:1435 Хирага-кун."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Хирага-кун." timeout 60.0
        assert "Хирага-кун."
    testcase d_0954:
        description "chapters/4/script-ch4_6.rpy:1440 А?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "А?" timeout 60.0
        assert "А?"
    testcase d_0955:
        description "chapters/4/script-ch4_6.rpy:1445 Когда вернёмся в Японию, давай сходим в кара"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Когда вернёмся в Японию, давай сходим в караоке вместе, ладно?" timeout 60.0
        assert "Когда вернёмся в Японию, давай сходим в караоке вместе, ладно?"
    testcase d_0956:
        description "chapters/4/script-ch4_6.rpy:1450 Договорились. Обязательно сходим."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Договорились. Обязательно сходим." timeout 60.0
        assert "Договорились. Обязательно сходим."
    testcase d_0957:
        description "chapters/4/script-ch4_6.rpy:1453 Да. Обещаю."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Да. Обещаю." timeout 60.0
        assert "Да. Обещаю."
    testcase d_0958:
        description "chapters/4/script-ch4_6.rpy:1481 …Хм-м."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "…Хм-м." timeout 60.0
        assert "…Хм-м."
    testcase d_0959:
        description "chapters/4/script-ch4_6.rpy:1487 Что с тобой, партнёр? Ходишь кругами по одно"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Что с тобой, партнёр? Ходишь кругами по одному месту." timeout 60.0
        assert "Что с тобой, партнёр? Ходишь кругами по одному месту."
    testcase d_0960:
        description "chapters/4/script-ch4_6.rpy:1492 Не могу найти дорогу к своей комнате…"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Не могу найти дорогу к своей комнате…" timeout 60.0
        assert "Не могу найти дорогу к своей комнате…"
    testcase d_0961:
        description "chapters/4/script-ch4_6.rpy:1497 Эй, эй, эй! Партнёр, это уж совсем жалко."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Эй, эй, эй! Партнёр, это уж совсем жалко." timeout 60.0
        assert "Эй, эй, эй! Партнёр, это уж совсем жалко."
    testcase d_0962:
        description "chapters/4/script-ch4_6.rpy:1502 Так давай переночуем где-нибудь под открытым"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Так давай переночуем где-нибудь под открытым небом? К утру кто-нибудь нас подберёт, а?" timeout 60.0
        assert "Так давай переночуем где-нибудь под открытым небом? К утру кто-нибудь нас подберёт, а?"
    testcase d_0963:
        description "chapters/4/script-ch4_6.rpy:1507 Серьёзно? Мне ведь приготовили кровать, а ты"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Серьёзно? Мне ведь приготовили кровать, а ты предлагаешь ночевать под открытым небом? Нет уж." timeout 60.0
        assert "Серьёзно? Мне ведь приготовили кровать, а ты предлагаешь ночевать под открытым небом? Нет уж."
    testcase d_0964:
        description "chapters/4/script-ch4_6.rpy:1516 О…? Этот голос…"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "О…? Этот голос…" timeout 60.0
        assert "О…? Этот голос…"
    testcase d_0965:
        description "chapters/4/script-ch4_6.rpy:1521 Э?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0966:
        description "chapters/4/script-ch4_6.rpy:1527 Ну, как я и предполагала! Добрый вечер, фами"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Ну, как я и предполагала! Добрый вечер, фамильяр." timeout 60.0
        assert "Ну, как я и предполагала! Добрый вечер, фамильяр."
    testcase d_0967:
        description "chapters/4/script-ch4_6.rpy:1533 Добрый вечер, принцесса."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Добрый вечер, принцесса." timeout 60.0
        assert "Добрый вечер, принцесса."
    testcase d_0968:
        description "chapters/4/script-ch4_6.rpy:1538 Что случилось? Гуляешь по замку среди ночи, "
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Что случилось? Гуляешь по замку среди ночи, да ещё так…" timeout 60.0
        assert "Что случилось? Гуляешь по замку среди ночи, да ещё так…"
    testcase d_0969:
        description "chapters/4/script-ch4_6.rpy:1543 Н-нет, я, это…"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Н-нет, я, это…" timeout 60.0
        assert "Н-нет, я, это…"
    testcase d_0970:
        description "chapters/4/script-ch4_6.rpy:1548 Слушайте, Ваше Величество. Похоже, мой бедны"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Слушайте, Ваше Величество. Похоже, мой бедный партнёр заблудился в замке." timeout 60.0
        assert "Слушайте, Ваше Величество. Похоже, мой бедный партнёр заблудился в замке."
    testcase d_0971:
        description "chapters/4/script-ch4_6.rpy:1553 Ох ты. Этот меч разговаривает?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Ох ты. Этот меч разговаривает?" timeout 60.0
        assert "Ох ты. Этот меч разговаривает?"
    testcase d_0972:
        description "chapters/4/script-ch4_6.rpy:1558 Какая честь для такого ничтожества, как я, з"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Какая честь для такого ничтожества, как я, заслужить ваше внимание. Меня зовут Дерфлингер." timeout 60.0
        assert "Какая честь для такого ничтожества, как я, заслужить ваше внимание. Меня зовут Дерфлингер."
    testcase d_0973:
        description "chapters/4/script-ch4_6.rpy:1565 Эй! Дерф, не говори лишнего!"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Эй! Дерф, не говори лишнего!" timeout 60.0
        assert "Эй! Дерф, не говори лишнего!"
    testcase d_0974:
        description "chapters/4/script-ch4_6.rpy:1570 Ну, у Луизы, похоже, всегда собирается интер"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Ну, у Луизы, похоже, всегда собирается интересное окружение. Завидую." timeout 60.0
        assert "Ну, у Луизы, похоже, всегда собирается интересное окружение. Завидую."
    testcase d_0975:
        description "chapters/4/script-ch4_6.rpy:1575 Хорошо. Тогда я покажу вам дорогу. Только ид"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Хорошо. Тогда я покажу вам дорогу. Только идите за мной, договорились?" timeout 60.0
        assert "Хорошо. Тогда я покажу вам дорогу. Только идите за мной, договорились?"
    testcase d_0976:
        description "chapters/4/script-ch4_6.rpy:1580 Д-да. Благодарю."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Д-да. Благодарю." timeout 60.0
        assert "Д-да. Благодарю."
    testcase d_0977:
        description "chapters/4/script-ch4_6.rpy:1603 Фамильяр. Луиза кажется крепкой, но на деле "
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Фамильяр. Луиза кажется крепкой, но на деле она хрупкая девочка, которой нужен кто-то, кто её поддержит." timeout 60.0
        assert "Фамильяр. Луиза кажется крепкой, но на деле она хрупкая девочка, которой нужен кто-то, кто её поддержит."
    testcase d_0978:
        description "chapters/4/script-ch4_6.rpy:1608 Будь и дальше добр к Луизе, договорились?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Будь и дальше добр к Луизе, договорились?" timeout 60.0
        assert "Будь и дальше добр к Луизе, договорились?"
    testcase d_0979:
        description "chapters/4/script-ch4_6.rpy:1613 …Эта Луиза? Хм. Как ни посмотри, совсем не х"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "…Эта Луиза? Хм. Как ни посмотри, совсем не хрупкая." timeout 60.0
        assert "…Эта Луиза? Хм. Как ни посмотри, совсем не хрупкая."
    testcase d_0980:
        description "chapters/4/script-ch4_6.rpy:1618 Это правда. По ней видно, как она смущена си"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Это правда. По ней видно, как она смущена силой Пустоты, которой владеет." timeout 60.0
        assert "Это правда. По ней видно, как она смущена силой Пустоты, которой владеет."
    testcase d_0981:
        description "chapters/4/script-ch4_6.rpy:1623 Луиза сама о том не говорит, но каждый день,"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Луиза сама о том не говорит, но каждый день, должно быть, борется со своим страхом." timeout 60.0
        assert "Луиза сама о том не говорит, но каждый день, должно быть, борется со своим страхом."
    testcase d_0982:
        description "chapters/4/script-ch4_6.rpy:1628 Понял. Если принцесса так говорит, я хочу в "
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Понял. Если принцесса так говорит, я хочу в это верить… хочу…" timeout 60.0
        assert "Понял. Если принцесса так говорит, я хочу в это верить… хочу…"
    testcase d_0983:
        description "chapters/4/script-ch4_6.rpy:1633 Ну, ты честен, это точно, фамильяр."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Ну, ты честен, это точно, фамильяр." timeout 60.0
        assert "Ну, ты честен, это точно, фамильяр."
    testcase d_0984:
        description "chapters/4/script-ch4_6.rpy:1638 А-а…"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "А-а…" timeout 60.0
        assert "А-а…"
    testcase d_0985:
        description "chapters/4/script-ch4_6.rpy:1643 Я завидую Луизе. У неё есть такой добрый фам"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Я завидую Луизе. У неё есть такой добрый фамильяр, как ты. А я всегда одна…" timeout 60.0
        assert "Я завидую Луизе. У неё есть такой добрый фамильяр, как ты. А я всегда одна…"
    testcase d_0986:
        description "chapters/4/script-ch4_6.rpy:1648 А? У тебя нет других друзей?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "А? У тебя нет других друзей?" timeout 60.0
        assert "А? У тебя нет других друзей?"
    testcase d_0987:
        description "chapters/4/script-ch4_6.rpy:1653 Нет. Когда ты королева, даже подданные — всё"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Нет. Когда ты королева, даже подданные — всё вокруг тебя как враги." timeout 60.0
        assert "Нет. Когда ты королева, даже подданные — всё вокруг тебя как враги."
    testcase d_0988:
        description "chapters/4/script-ch4_6.rpy:1656 Если бы был хоть кто-то, кому можно открыть "
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Если бы был хоть кто-то, кому можно открыть душу, я бы столько отвлеклась…" timeout 60.0
        assert "Если бы был хоть кто-то, кому можно открыть душу, я бы столько отвлеклась…"
    testcase d_0989:
        description "chapters/4/script-ch4_6.rpy:1661 Всё — враги… Хм. Почему-то от этого кажется,"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Всё — враги… Хм. Почему-то от этого кажется, что и принцессе не так-то просто." timeout 60.0
        assert "Всё — враги… Хм. Почему-то от этого кажется, что и принцессе не так-то просто."
    testcase d_0990:
        description "chapters/4/script-ch4_6.rpy:1666 Дни меняются так стремительно, что даже восп"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Дни меняются так стремительно, что даже воспоминания о детских играх уже поблёкли." timeout 60.0
        assert "Дни меняются так стремительно, что даже воспоминания о детских играх уже поблёкли."
    testcase d_0991:
        description "chapters/4/script-ch4_6.rpy:1671 Всё это, сказанное тебе, ничего не меняет, в"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Всё это, сказанное тебе, ничего не меняет, верно. Прости. Похоже, я нытьём занялась." timeout 60.0
        assert "Всё это, сказанное тебе, ничего не меняет, верно. Прости. Похоже, я нытьём занялась."
    testcase d_0992:
        description "chapters/4/script-ch4_6.rpy:1689 По крайней мере, я на стороне принцессы. Есл"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "По крайней мере, я на стороне принцессы. Если будет что-то затруднительное, я смогу помочь?" timeout 60.0
        assert "По крайней мере, я на стороне принцессы. Если будет что-то затруднительное, я смогу помочь?"
    testcase d_0993:
        description "chapters/4/script-ch4_6.rpy:1694 Луиза, наверное, тоже так думает. По крайней"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Луиза, наверное, тоже так думает. По крайней мере, я в это верю." timeout 60.0
        assert "Луиза, наверное, тоже так думает. По крайней мере, я в это верю."
    testcase d_0994:
        description "chapters/4/script-ch4_6.rpy:1699 Ну, большое тебе спасибо!"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Ну, большое тебе спасибо!" timeout 60.0
        assert "Ну, большое тебе спасибо!"
    testcase d_0995:
        description "chapters/4/script-ch4_6.rpy:1705 Но уже одно то, что ты, фамильяр, выслушал м"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Но уже одно то, что ты, фамильяр, выслушал мои пустые жалобы, заметно облегчило мою душу." timeout 60.0
        assert "Но уже одно то, что ты, фамильяр, выслушал мои пустые жалобы, заметно облегчило мою душу."
    testcase d_0996:
        description "chapters/4/script-ch4_6.rpy:1710 Понятно… Но если принцесса обрадовалась — эт"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Понятно… Но если принцесса обрадовалась — этого мне достаточно." timeout 60.0
        assert "Понятно… Но если принцесса обрадовалась — этого мне достаточно."
    testcase d_0997:
        description "chapters/4/script-ch4_6.rpy:1724 Может, лучше всё-таки взять Луизу к себе в п"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Может, лучше всё-таки взять Луизу к себе в приближённые?" timeout 60.0
        assert "Может, лучше всё-таки взять Луизу к себе в приближённые?"
    testcase d_0998:
        description "chapters/4/script-ch4_6.rpy:1729 …На самом деле я больше всего на свете этого"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "…На самом деле я больше всего на свете этого хочу. Но это было бы слишком эгоистично с моей стороны." timeout 60.0
        assert "…На самом деле я больше всего на свете этого хочу. Но это было бы слишком эгоистично с моей стороны."
    testcase d_0999:
        description "chapters/4/script-ch4_6.rpy:1734 Я хочу, чтобы Луиза жила свободно."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Я хочу, чтобы Луиза жила свободно." timeout 60.0
        assert "Я хочу, чтобы Луиза жила свободно."
    testcase d_1000:
        description "chapters/4/script-ch4_6.rpy:1739 Я никогда не смогу заставить Луизу день за д"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Я никогда не смогу заставить Луизу день за днём жить в каменных стенах и зачарованной клетке, как живу я." timeout 60.0
        assert "Я никогда не смогу заставить Луизу день за днём жить в каменных стенах и зачарованной клетке, как живу я."
    testcase d_1001:
        description "chapters/4/script-ch4_6.rpy:1744 Понятно."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Понятно." timeout 60.0
        assert "Понятно."
    testcase d_1002:
        description "chapters/4/script-ch4_6.rpy:1759 Мне не стоит это говорить, но разве это не з"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Мне не стоит это говорить, но разве это не зависит от того, как вы это видите, принцесса?" timeout 60.0
        assert "Мне не стоит это говорить, но разве это не зависит от того, как вы это видите, принцесса?"
    testcase d_1003:
        description "chapters/4/script-ch4_6.rpy:1763 От того, как это вижу я…?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "От того, как это вижу я…?" timeout 60.0
        assert "От того, как это вижу я…?"
    testcase d_1004:
        description "chapters/4/script-ch4_6.rpy:1768 Если не пойти им навстречу самой, они, по-мо"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Если не пойти им навстречу самой, они, по-моему, так и останутся врагами." timeout 60.0
        assert "Если не пойти им навстречу самой, они, по-моему, так и останутся врагами."
    testcase d_1005:
        description "chapters/4/script-ch4_6.rpy:1779 Ну, я ведь не принцесса, так что причины не "
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Ну, я ведь не принцесса, так что причины не знаю." timeout 60.0
        assert "Ну, я ведь не принцесса, так что причины не знаю."
    testcase d_1006:
        description "chapters/4/script-ch4_6.rpy:1784 Но те, кто сражался в прошлой войне, наверня"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Но те, кто сражался в прошлой войне, наверняка сражались за вас." timeout 60.0
        assert "Но те, кто сражался в прошлой войне, наверняка сражались за вас."
    testcase d_1007:
        description "chapters/4/script-ch4_6.rpy:1789 Прости. Я сам не понимаю, что говорю."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Прости. Я сам не понимаю, что говорю." timeout 60.0
        assert "Прости. Я сам не понимаю, что говорю."
    testcase d_1008:
        description "chapters/4/script-ch4_6.rpy:1794 Нет. Я приняла это к сердцу. Мне тоже нужно "
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Нет. Я приняла это к сердцу. Мне тоже нужно стараться." timeout 60.0
        assert "Нет. Я приняла это к сердцу. Мне тоже нужно стараться."
    testcase d_1009:
        description "chapters/4/script-ch4_6.rpy:1805 А, пришли. Вот твоя комната, фамильяр."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "А, пришли. Вот твоя комната, фамильяр." timeout 60.0
        assert "А, пришли. Вот твоя комната, фамильяр."
    testcase d_1010:
        description "chapters/4/script-ch4_6.rpy:1810 Чего? Уже пришли? …И почему же я так метался"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Чего? Уже пришли? …И почему же я так метался?" timeout 60.0
        assert "Чего? Уже пришли? …И почему же я так метался?"
    testcase d_1011:
        description "chapters/4/script-ch4_6.rpy:1815 Ха-а… жалко же."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Ха-а… жалко же." timeout 60.0
        assert "Ха-а… жалко же."
    testcase d_1012:
        description "chapters/4/script-ch4_6.rpy:1822 Хе-хе, в замке слишком много похожих мест. Т"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Хе-хе, в замке слишком много похожих мест. Тут ничего не поделаешь." timeout 60.0
        assert "Хе-хе, в замке слишком много похожих мест. Тут ничего не поделаешь."
    testcase d_1013:
        description "chapters/4/script-ch4_6.rpy:1827 Тогда доброй ночи, фамильяр."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Тогда доброй ночи, фамильяр." timeout 60.0
        assert "Тогда доброй ночи, фамильяр."
    testcase d_1014:
        description "chapters/4/script-ch4_6.rpy:1832 Большое спасибо. Доброй ночи, принцесса."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Большое спасибо. Доброй ночи, принцесса." timeout 60.0
        assert "Большое спасибо. Доброй ночи, принцесса."
