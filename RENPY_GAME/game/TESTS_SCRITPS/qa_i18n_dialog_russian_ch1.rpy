# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 1.
testsuite qa_i18n_dialog_russian_ch1:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/1/script-ch1_1.rpy:34 …"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0001:
        description "chapters/1/script-ch1_1.rpy:36 …Эй, Луиза-сан, ты меня слышишь?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…Эй, Луиза-сан, ты меня слышишь?" timeout 60.0
        assert "…Эй, Луиза-сан, ты меня слышишь?"
    testcase d_0002:
        description "chapters/1/script-ch1_1.rpy:39 Что?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Что?" timeout 60.0
        assert "Что?"
    testcase d_0003:
        description "chapters/1/script-ch1_1.rpy:42 Я тут хотел поинтересоваться…"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Я тут хотел поинтересоваться…" timeout 60.0
        assert "Я тут хотел поинтересоваться…"
    testcase d_0004:
        description "chapters/1/script-ch1_1.rpy:47 …пожалуйста, говори."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…пожалуйста, говори." timeout 60.0
        assert "…пожалуйста, говори."
    testcase d_0005:
        description "chapters/1/script-ch1_1.rpy:50 Если память не изменяет, сегодня утром прозв"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Если память не изменяет, сегодня утром прозвучало: {i}«Я так давно не выбиралась за покупками в город в выходной!»{/i}" timeout 60.0
        assert "Если память не изменяет, сегодня утром прозвучало: {i}«Я так давно не выбиралась за покупками в город в выходной!»{/i}"
    testcase d_0006:
        description "chapters/1/script-ch1_1.rpy:53 …или что-то в этом роде, разве нет? Мне запо"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…или что-то в этом роде, разве нет? Мне запомнилось, потому что ты выглядела довольной." timeout 60.0
        assert "…или что-то в этом роде, разве нет? Мне запомнилось, потому что ты выглядела довольной."
    testcase d_0007:
        description "chapters/1/script-ch1_1.rpy:58 Может, и случалось нечто подобное…"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Может, и случалось нечто подобное…" timeout 60.0
        assert "Может, и случалось нечто подобное…"
    testcase d_0008:
        description "chapters/1/script-ch1_1.rpy:63 Нет-нет-нет, ещё бы меня это не интересовало"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Нет-нет-нет, ещё бы меня это не интересовало! Ты тогда выглядела такой довольной — почему же сейчас ты не в духе?" timeout 60.0
        assert "Нет-нет-нет, ещё бы меня это не интересовало! Ты тогда выглядела такой довольной — почему же сейчас ты не в духе?"
    testcase d_0009:
        description "chapters/1/script-ch1_1.rpy:66 Ну конечно, тебе-то было весело. Ты же вокру"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ну конечно, тебе-то было весело. Ты же вокруг каждой встречной девушки вилял хвостом…" timeout 60.0
        assert "Ну конечно, тебе-то было весело. Ты же вокруг каждой встречной девушки вилял хвостом…"
    testcase d_0010:
        description "chapters/1/script-ch1_1.rpy:69 Что за позор — слов нет!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Что за позор — слов нет!" timeout 60.0
        assert "Что за позор — слов нет!"
    testcase d_0011:
        description "chapters/1/script-ch1_1.rpy:74 Да не вилял я хвостом ни перед кем! Постой… "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Да не вилял я хвостом ни перед кем! Постой… неужели ты ревнуешь?" timeout 60.0
        assert "Да не вилял я хвостом ни перед кем! Постой… неужели ты ревнуешь?"
    testcase d_0012:
        description "chapters/1/script-ch1_1.rpy:79 Ч-ч-что за ерунда, конечно же нет!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ч-ч-что за ерунда, конечно же нет!" timeout 60.0
        assert "Ч-ч-что за ерунда, конечно же нет!"
    testcase d_0013:
        description "chapters/1/script-ch1_1.rpy:82 Если этот придурковатый фамильяр начнёт твор"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Если этот придурковатый фамильяр начнёт творить беспредел повсюду, то и хозяйке достанется — вот и всё! И вовсе я не ревную, ясно?!" timeout 60.0
        assert "Если этот придурковатый фамильяр начнёт творить беспредел повсюду, то и хозяйке достанется — вот и всё! И вовсе я не ревную, ясно?!"
    testcase d_0014:
        description "chapters/1/script-ch1_1.rpy:87 Вот как, значит?!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Вот как, значит?!" timeout 60.0
        assert "Вот как, значит?!"
    testcase d_0015:
        description "chapters/1/script-ch1_1.rpy:90 Именно так!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Именно так!" timeout 60.0
        assert "Именно так!"
    testcase d_0016:
        description "chapters/1/script-ch1_1.rpy:96 Моё имя — Хирага Сайто. Я был самым обычным "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Моё имя — Хирага Сайто. Я был самым обычным старшеклассником… или, по крайней мере, должен был быть." timeout 60.0
        assert "Моё имя — Хирага Сайто. Я был самым обычным старшеклассником… или, по крайней мере, должен был быть."
    testcase d_0017:
        description "chapters/1/script-ch1_1.rpy:98 А теперь я при этой капризной хозяйке — Луиз"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "А теперь я при этой капризной хозяйке — Луизе Франсуазе Ле Блан де ла Вальер…" timeout 60.0
        assert "А теперь я при этой капризной хозяйке — Луизе Франсуазе Ле Блан де ла Вальер…"
    testcase d_0018:
        description "chapters/1/script-ch1_1.rpy:99 Если коротко: из-за призывного заклинания Лу"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Если коротко: из-за призывного заклинания Луизы я, которого вызвали в качестве фамильяра, теперь живу в её комнате." timeout 60.0
        assert "Если коротко: из-за призывного заклинания Луизы я, которого вызвали в качестве фамильяра, теперь живу в её комнате."
    testcase d_0019:
        description "chapters/1/script-ch1_1.rpy:105 После столь серьёзных потерь Реконкиста вряд"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "После столь серьёзных потерь Реконкиста вряд ли скоро предпримет новое вторжение." timeout 60.0
        assert "После столь серьёзных потерь Реконкиста вряд ли скоро предпримет новое вторжение."
    testcase d_0020:
        description "chapters/1/script-ch1_1.rpy:106 Ну что ж, наверное, это и есть то, что назыв"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ну что ж, наверное, это и есть то, что называют «недолгим затишьем»…" timeout 60.0
        assert "Ну что ж, наверное, это и есть то, что называют «недолгим затишьем»…"
    testcase d_0021:
        description "chapters/1/script-ch1_1.rpy:107 Но когда же я смогу вернуться в Японию…"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Но когда же я смогу вернуться в Японию…" timeout 60.0
        assert "Но когда же я смогу вернуться в Японию…"
    testcase d_0022:
        description "chapters/1/script-ch1_1.rpy:108 Ну что ж, как-нибудь всё уладится… В конце к"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ну что ж, как-нибудь всё уладится… В конце концов, так было всегда…" timeout 60.0
        assert "Ну что ж, как-нибудь всё уладится… В конце концов, так было всегда…"
    testcase d_0023:
        description "chapters/1/script-ch1_1.rpy:109 И всё-таки, поясница просто ноет… Так и не п"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "И всё-таки, поясница просто ноет… Так и не привык я ездить верхом…" timeout 60.0
        assert "И всё-таки, поясница просто ноет… Так и не привык я ездить верхом…"
    testcase d_0024:
        description "chapters/1/script-ch1_1.rpy:114 И всё же, на этот раз она как-то странно мно"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "И всё же, на этот раз она как-то странно много одежды накупила. Да ещё и выбирает так долго… Честно, я просто изнывал от скуки…" timeout 60.0
        assert "И всё же, на этот раз она как-то странно много одежды накупила. Да ещё и выбирает так долго… Честно, я просто изнывал от скуки…"
    testcase d_0025:
        description "chapters/1/script-ch1_1.rpy:119 Н-ну, в этом же нет ничего плохого! Разве пл"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Н-ну, в этом же нет ничего плохого! Разве плохо, что я решила нарядиться!?" timeout 60.0
        assert "Н-ну, в этом же нет ничего плохого! Разве плохо, что я решила нарядиться!?"
    testcase d_0026:
        description "chapters/1/script-ch1_1.rpy:121 Луиза-то какая нарядная…"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Луиза-то какая нарядная…" timeout 60.0
        assert "Луиза-то какая нарядная…"
    testcase d_0027:
        description "chapters/1/script-ch1_1.rpy:136 По-моему, отлично! У тебя и так хорошая внеш"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "По-моему, отлично! У тебя и так хорошая внешность от природы. Так что уделять больше внимания своему виду — это вполне нормально." timeout 60.0
        assert "По-моему, отлично! У тебя и так хорошая внешность от природы. Так что уделять больше внимания своему виду — это вполне нормально."
    testcase d_0028:
        description "chapters/1/script-ch1_1.rpy:141 Д-да неужели…?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Д-да неужели…?" timeout 60.0
        assert "Д-да неужели…?"
    testcase d_0029:
        description "chapters/1/script-ch1_1.rpy:147 Но почему девушки тратят уйму времени только"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Но почему девушки тратят уйму времени только на то, чтобы выбрать одежду? Никак не пойму…" timeout 60.0
        assert "Но почему девушки тратят уйму времени только на то, чтобы выбрать одежду? Никак не пойму…"
    testcase d_0030:
        description "chapters/1/script-ch1_1.rpy:153 Мне без разницы, любой вариант подойдёт. Мен"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Мне без разницы, любой вариант подойдёт. Меня это всё равно не касается." timeout 60.0
        assert "Мне без разницы, любой вариант подойдёт. Меня это всё равно не касается."
    testcase d_0031:
        description "chapters/1/script-ch1_1.rpy:156 Только вот что я хочу сказать: не вздумай вз"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Только вот что я хочу сказать: не вздумай взваливать на меня лишние хлопоты, ладно?" timeout 60.0
        assert "Только вот что я хочу сказать: не вздумай взваливать на меня лишние хлопоты, ладно?"
    testcase d_0032:
        description "chapters/1/script-ch1_1.rpy:161 Это же очевидно плохо, разве нет? Неужели ты"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Это же очевидно плохо, разве нет? Неужели ты так хочешь нарядиться, что готова доставить мне столько хлопот, а?" timeout 60.0
        assert "Это же очевидно плохо, разве нет? Неужели ты так хочешь нарядиться, что готова доставить мне столько хлопот, а?"
    testcase d_0033:
        description "chapters/1/script-ch1_1.rpy:175 Ухх, что ещё, что ещё?! Ты только и делаешь,"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ухх, что ещё, что ещё?! Ты только и делаешь, что ноешь с самого начала! Эй, ты же мой фамильяр, верно? Так что хватит возражать — бери и работай." timeout 60.0
        assert "Ухх, что ещё, что ещё?! Ты только и делаешь, что ноешь с самого начала! Эй, ты же мой фамильяр, верно? Так что хватит возражать — бери и работай."
    testcase d_0034:
        description "chapters/1/script-ch1_1.rpy:178 Во-первых, я, можно сказать, из кожи вон лез"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Во-первых, я, можно сказать, из кожи вон лезу — платья примеряю, а ты даже нормально не глянешь и мнения своего не выскажешь." timeout 60.0
        assert "Во-первых, я, можно сказать, из кожи вон лезу — платья примеряю, а ты даже нормально не глянешь и мнения своего не выскажешь."
    testcase d_0035:
        description "chapters/1/script-ch1_1.rpy:181 М? Что ты сказала?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "М? Что ты сказала?" timeout 60.0
        assert "М? Что ты сказала?"
    testcase d_0036:
        description "chapters/1/script-ch1_1.rpy:184 Неважно! Я, между прочим, тебя в последнее в"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Неважно! Я, между прочим, тебя в последнее время регулярно кормлю, так что изволь слушаться свою хозяйку когда она тебе что-то говорит!" timeout 60.0
        assert "Неважно! Я, между прочим, тебя в последнее время регулярно кормлю, так что изволь слушаться свою хозяйку когда она тебе что-то говорит!"
    testcase d_0037:
        description "chapters/1/script-ch1_1.rpy:187 Да-да, слушаюсь-слушаюсь~"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Да-да, слушаюсь-слушаюсь~" timeout 60.0
        assert "Да-да, слушаюсь-слушаюсь~"
    testcase d_0038:
        description "chapters/1/script-ch1_1.rpy:189 Эх… У нее такая милая внешность. Если бы ещё"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Эх… У нее такая милая внешность. Если бы ещё характер хоть чуточку был помягче да поуютнее — цены бы ей не было…" timeout 60.0
        assert "Эх… У нее такая милая внешность. Если бы ещё характер хоть чуточку был помягче да поуютнее — цены бы ей не было…"
    testcase d_0039:
        description "chapters/1/script-ch1_1.rpy:193 Ты что-то сказал!?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ты что-то сказал!?" timeout 60.0
        assert "Ты что-то сказал!?"
    testcase d_0040:
        description "chapters/1/script-ch1_1.rpy:196 Н-нет, ничего!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Н-нет, ничего!" timeout 60.0
        assert "Н-нет, ничего!"
    testcase d_0041:
        description "chapters/1/script-ch1_1.rpy:203 Ха-ха-хаа! Всё ещё под каблуком, а, приятель"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ха-ха-хаа! Всё ещё под каблуком, а, приятель?" timeout 60.0
        assert "Ха-ха-хаа! Всё ещё под каблуком, а, приятель?"
    testcase d_0042:
        description "chapters/1/script-ch1_1.rpy:207 Не под каблуком он!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Не под каблуком он!" timeout 60.0
        assert "Не под каблуком он!"
    testcase d_0043:
        description "chapters/1/script-ch1_1.rpy:211 Да не под каблуком я, ясно?!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Да не под каблуком я, ясно?!" timeout 60.0
        assert "Да не под каблуком я, ясно?!"
    testcase d_0044:
        description "chapters/1/script-ch1_1.rpy:215 Это Дерфлингер. Как видишь, это говорящий ме"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Это Дерфлингер. Как видишь, это говорящий меч. Ну, можно сказать, он мой напарник." timeout 60.0
        assert "Это Дерфлингер. Как видишь, это говорящий меч. Ну, можно сказать, он мой напарник."
    testcase d_0045:
        description "chapters/1/script-ch1_1.rpy:216 Конечно, хорошо, что он прояснил, что я леге"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Конечно, хорошо, что он прояснил, что я легендарный фамильяр „Гандальв“, но вот полной картины это всё равно не рисует." timeout 60.0
        assert "Конечно, хорошо, что он прояснил, что я легендарный фамильяр „Гандальв“, но вот полной картины это всё равно не рисует."
    testcase d_0046:
        description "chapters/1/script-ch1_1.rpy:217 Напарник говорит, что просто все забыл, но… "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Напарник говорит, что просто все забыл, но… интересно, вспомнит ли он хоть что-нибудь…" timeout 60.0
        assert "Напарник говорит, что просто все забыл, но… интересно, вспомнит ли он хоть что-нибудь…"
    testcase d_0047:
        description "chapters/1/script-ch1_1.rpy:221 О-о-о, да вы тут уже душа в душу, а? Я уж за"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "О-о-о, да вы тут уже душа в душу, а? Я уж забеспокоился — когда, думаю, моя очередь говорить наступит… аж вспотел от напряжения!" timeout 60.0
        assert "О-о-о, да вы тут уже душа в душу, а? Я уж забеспокоился — когда, думаю, моя очередь говорить наступит… аж вспотел от напряжения!"
    testcase d_0048:
        description "chapters/1/script-ch1_1.rpy:225 Понимаете, маг и фамильяр — они, знаете ли, "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Понимаете, маг и фамильяр — они, знаете ли, партнёры единственные в своём роде. Так что когда вы ладите друг с другом — это только к лучшему, вот что я вам скажу!" timeout 60.0
        assert "Понимаете, маг и фамильяр — они, знаете ли, партнёры единственные в своём роде. Так что когда вы ладите друг с другом — это только к лучшему, вот что я вам скажу!"
    testcase d_0049:
        description "chapters/1/script-ch1_1.rpy:228 Да и потом, сама благородная девица говорит,"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Да и потом, сама благородная девица говорит, что хочет принарядиться ради своего напарника — это ж дорогого стоит, понимаешь!" timeout 60.0
        assert "Да и потом, сама благородная девица говорит, что хочет принарядиться ради своего напарника — это ж дорогого стоит, понимаешь!"
    testcase d_0050:
        description "chapters/1/script-ch1_1.rpy:235 Видишь? Настоящий мужик знает, когда тёплое "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Видишь? Настоящий мужик знает, когда тёплое слово обронить — в этом и есть мужская суть!" timeout 60.0
        assert "Видишь? Настоящий мужик знает, когда тёплое слово обронить — в этом и есть мужская суть!"
    testcase d_0051:
        description "chapters/1/script-ch1_1.rpy:237 Эй, партнёр — настоящий мужик хоть тёплое сл"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Эй, партнёр — настоящий мужик хоть тёплое слово обронит, когда надо, разве нет?" timeout 60.0
        assert "Эй, партнёр — настоящий мужик хоть тёплое слово обронит, когда надо, разве нет?"
    testcase d_0052:
        description "chapters/1/script-ch1_1.rpy:241 Ещё хоть слово скажешь — расплавлю, превращу"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ещё хоть слово скажешь — расплавлю, превращу в железный лом и зарою в заднем дворе академии, ясно?!" timeout 60.0
        assert "Ещё хоть слово скажешь — расплавлю, превращу в железный лом и зарою в заднем дворе академии, ясно?!"
    testcase d_0053:
        description "chapters/1/script-ch1_1.rpy:245 Ого, страшно-то как! Напарник, я пока немног"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ого, страшно-то как! Напарник, я пока немного вздремну — так что когда понадоблюсь, позови, ладно?" timeout 60.0
        assert "Ого, страшно-то как! Напарник, я пока немного вздремну — так что когда понадоблюсь, позови, ладно?"
    testcase d_0054:
        description "chapters/1/script-ch1_1.rpy:250 Эх…"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Эх…" timeout 60.0
        assert "Эх…"
    testcase d_0055:
        description "chapters/1/script-ch1_1.rpy:253 Моя хозяйка Луиза… она упрямая, гордая до не"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Моя хозяйка Луиза… она упрямая, гордая до невозможности и вспыльчивая…" timeout 60.0
        assert "Моя хозяйка Луиза… она упрямая, гордая до невозможности и вспыльчивая…"
    testcase d_0056:
        description "chapters/1/script-ch1_1.rpy:254 Ну, касательно того факта, что у неё… кхм, н"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ну, касательно того факта, что у неё… кхм, нет груди… поскольку она сильно загоняется из-за этого, лучше промолчу…" timeout 60.0
        assert "Ну, касательно того факта, что у неё… кхм, нет груди… поскольку она сильно загоняется из-за этого, лучше промолчу…"
    testcase d_0057:
        description "chapters/1/script-ch1_1.rpy:255 Но иногда она бывает неожиданно нежной… и че"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Но иногда она бывает неожиданно нежной… и честно, порой она выглядит правда мило." timeout 60.0
        assert "Но иногда она бывает неожиданно нежной… и честно, порой она выглядит правда мило."
    testcase d_0058:
        description "chapters/1/script-ch1_1.rpy:256 В любом случае, не могу я её бросить… Должно"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "В любом случае, не могу я её бросить… Должно быть, классическое проклятие влюблённого мужика." timeout 60.0
        assert "В любом случае, не могу я её бросить… Должно быть, классическое проклятие влюблённого мужика."
    testcase d_0059:
        description "chapters/1/script-ch1_1.rpy:261 Хм…? Кто-то лежит…"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Хм…? Кто-то лежит…" timeout 60.0
        assert "Хм…? Кто-то лежит…"
    testcase d_0060:
        description "chapters/1/script-ch1_1.rpy:264 Эй, Сайто? Что с тобой?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Эй, Сайто? Что с тобой?" timeout 60.0
        assert "Эй, Сайто? Что с тобой?"
    testcase d_0061:
        description "chapters/1/script-ch1_1.rpy:267 Там… У подножия того дерева не лежит ли кто-"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Там… У подножия того дерева не лежит ли кто-то?" timeout 60.0
        assert "Там… У подножия того дерева не лежит ли кто-то?"
    testcase d_0062:
        description "chapters/1/script-ch1_1.rpy:272 А? Где?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "А? Где?" timeout 60.0
        assert "А? Где?"
    testcase d_0063:
        description "chapters/1/script-ch1_1.rpy:275 Эй, вон там… ладно, лучше сам посмотрю. Изви"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Эй, вон там… ладно, лучше сам посмотрю. Извини, Луиза. Я побегу вперёд!" timeout 60.0
        assert "Эй, вон там… ладно, лучше сам посмотрю. Извини, Луиза. Я побегу вперёд!"
    testcase d_0064:
        description "chapters/1/script-ch1_1.rpy:280 А, постой, Сайто! Блин, да, что с тобой тако"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "А, постой, Сайто! Блин, да, что с тобой такое?!" timeout 60.0
        assert "А, постой, Сайто! Блин, да, что с тобой такое?!"
    testcase d_0065:
        description "chapters/1/script-ch1_1.rpy:285 Как я и думал… Тут в самом деле кто-то лежит"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Как я и думал… Тут в самом деле кто-то лежит… Надеюсь, с ней всё в порядке… хотя, э, постой!?" timeout 60.0
        assert "Как я и думал… Тут в самом деле кто-то лежит… Надеюсь, с ней всё в порядке… хотя, э, постой!?"
    testcase d_0066:
        description "chapters/1/script-ch1_1.rpy:288 Боже, Сайто! Как можно бросить свою госпожу "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Боже, Сайто! Как можно бросить свою госпожу позади?! Хотя постой… тут и правда лежит человек…" timeout 60.0
        assert "Боже, Сайто! Как можно бросить свою госпожу позади?! Хотя постой… тут и правда лежит человек…"
    testcase d_0067:
        description "chapters/1/script-ch1_1.rpy:291 Эта девушка одета в нечто совершенно незнако"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Эта девушка одета в нечто совершенно незнакомое… Из какой же она страны, интересно?" timeout 60.0
        assert "Эта девушка одета в нечто совершенно незнакомое… Из какой же она страны, интересно?"
    testcase d_0068:
        description "chapters/1/script-ch1_1.rpy:293 Пиджак, который одет на ней… если присмотрет"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Пиджак, который одет на ней… если присмотреться, это же форма из моей школы!" timeout 60.0
        assert "Пиджак, который одет на ней… если присмотреться, это же форма из моей школы!"
    testcase d_0069:
        description "chapters/1/script-ch1_1.rpy:294 Почему на ней эта одежда? Неужели она, как и"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Почему на ней эта одежда? Неужели она, как и я, из Японии…?" timeout 60.0
        assert "Почему на ней эта одежда? Неужели она, как и я, из Японии…?"
    testcase d_0070:
        description "chapters/1/script-ch1_1.rpy:295 Нет, нет… эта девушка… Такое чувство, будто "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Нет, нет… эта девушка… Такое чувство, будто где-то я уже видел её…" timeout 60.0
        assert "Нет, нет… эта девушка… Такое чувство, будто где-то я уже видел её…"
    testcase d_0071:
        description "chapters/1/script-ch1_1.rpy:296 Где именно? Неужели в школе… в Японии?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Где именно? Неужели в школе… в Японии?" timeout 60.0
        assert "Где именно? Неужели в школе… в Японии?"
    testcase d_0072:
        description "chapters/1/script-ch1_1.rpy:298 Стоп, нет… Возьми себя в руки. Какого чёрта "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Стоп, нет… Возьми себя в руки. Какого чёрта Такана-сан оказалась в этом мире?" timeout 60.0
        assert "Стоп, нет… Возьми себя в руки. Какого чёрта Такана-сан оказалась в этом мире?"
    testcase d_0073:
        description "chapters/1/script-ch1_1.rpy:301 Эй, Сайто. Чего это ты так уставился на эту "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Эй, Сайто. Чего это ты так уставился на эту девушку?" timeout 60.0
        assert "Эй, Сайто. Чего это ты так уставился на эту девушку?"
    testcase d_0074:
        description "chapters/1/script-ch1_1.rpy:304 Ох, э-э… виноват, виноват. Для начала стоит "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ох, э-э… виноват, виноват. Для начала стоит привести её в чувство…" timeout 60.0
        assert "Ох, э-э… виноват, виноват. Для начала стоит привести её в чувство…"
    testcase d_0075:
        description "chapters/1/script-ch1_1.rpy:307 Для начала проверю пульс и сердцебиение…, ос"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Для начала проверю пульс и сердцебиение…, ослаблю одежду, чтобы дыхательные пути были свободны…" timeout 60.0
        assert "Для начала проверю пульс и сердцебиение…, ослаблю одежду, чтобы дыхательные пути были свободны…"
    testcase d_0076:
        description "chapters/1/script-ch1_1.rpy:313 Сайто, ты что творишь?! Ты что, пытаешься ра"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Сайто, ты что творишь?! Ты что, пытаешься раздеть девушку?!" timeout 60.0
        assert "Сайто, ты что творишь?! Ты что, пытаешься раздеть девушку?!"
    testcase d_0077:
        description "chapters/1/script-ch1_1.rpy:316 Э!? Э-это недоразумение! Я просто пытался ей"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Э!? Э-это недоразумение! Я просто пытался ей помочь!" timeout 60.0
        assert "Э!? Э-это недоразумение! Я просто пытался ей помочь!"
    testcase d_0078:
        description "chapters/1/script-ch1_1.rpy:319 Совсем не похоже! Я сама её осмотрю, а ты ид"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Совсем не похоже! Я сама её осмотрю, а ты иди отсюда!" timeout 60.0
        assert "Совсем не похоже! Я сама её осмотрю, а ты иди отсюда!"
    testcase d_0079:
        description "chapters/1/script-ch1_1.rpy:322 …Ладно-ладно."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…Ладно-ладно." timeout 60.0
        assert "…Ладно-ладно."
    testcase d_0080:
        description "chapters/1/script-ch1_1.rpy:325 Похоже, она просто без сознания. Повреждений"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Похоже, она просто без сознания. Повреждений головы нет… Сайто, срочно направляйся в академию!" timeout 60.0
        assert "Похоже, она просто без сознания. Повреждений головы нет… Сайто, срочно направляйся в академию!"
    testcase d_0081:
        description "chapters/1/script-ch1_1.rpy:328 Э?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0082:
        description "chapters/1/script-ch1_1.rpy:331 Какой ещё «э?»! Мы не сможем унести её сами,"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Какой ещё «э?»! Мы не сможем унести её сами, в конце концов!" timeout 60.0
        assert "Какой ещё «э?»! Мы не сможем унести её сами, в конце концов!"
    testcase d_0083:
        description "chapters/1/script-ch1_1.rpy:334 Я имела в виду — нужно позвать подмогу! Неуж"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Я имела в виду — нужно позвать подмогу! Неужели ты не поймёшь, пока я не разжую всё до самого конца?" timeout 60.0
        assert "Я имела в виду — нужно позвать подмогу! Неужели ты не поймёшь, пока я не разжую всё до самого конца?"
    testcase d_0084:
        description "chapters/1/script-ch1_1.rpy:337 А, ага… Точно."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "А, ага… Точно." timeout 60.0
        assert "А, ага… Точно."
    testcase d_0085:
        description "chapters/1/script-ch1_1.rpy:339 Хоть вопросов у меня куча… но сначала нужно "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Хоть вопросов у меня куча… но сначала нужно узнать её состояние." timeout 60.0
        assert "Хоть вопросов у меня куча… но сначала нужно узнать её состояние."
    testcase d_0086:
        description "chapters/1/script-ch1_1.rpy:347 Так вот ты где."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Так вот ты где." timeout 60.0
        assert "Так вот ты где."
    testcase d_0087:
        description "chapters/1/script-ch1_1.rpy:352 А?!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "А?!" timeout 60.0
        assert "А?!"
    testcase d_0088:
        description "chapters/1/script-ch1_1.rpy:357 Что?! Кто вы такие?!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Что?! Кто вы такие?!" timeout 60.0
        assert "Что?! Кто вы такие?!"
    testcase d_0089:
        description "chapters/1/script-ch1_1.rpy:360 Отдайте нам эту девушку."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Отдайте нам эту девушку." timeout 60.0
        assert "Отдайте нам эту девушку."
    testcase d_0090:
        description "chapters/1/script-ch1_1.rpy:364 Кто вы такие? Вы знакомы с этой девушкой?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Кто вы такие? Вы знакомы с этой девушкой?" timeout 60.0
        assert "Кто вы такие? Вы знакомы с этой девушкой?"
    testcase d_0091:
        description "chapters/1/script-ch1_1.rpy:367 Вам не нужно этого знать. Если тихо уберётес"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Вам не нужно этого знать. Если тихо уберётесь отсюда — оставим вас в живых." timeout 60.0
        assert "Вам не нужно этого знать. Если тихо уберётесь отсюда — оставим вас в живых."
    testcase d_0092:
        description "chapters/1/script-ch1_1.rpy:385 Как бы не так! Вы вдруг появляетесь из ниотк"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Как бы не так! Вы вдруг появляетесь из ниоткуда, в каких-то странных одеждах — неужели вы думали, что я вот так просто отдам вам девушку?!" timeout 60.0
        assert "Как бы не так! Вы вдруг появляетесь из ниоткуда, в каких-то странных одеждах — неужели вы думали, что я вот так просто отдам вам девушку?!"
    testcase d_0093:
        description "chapters/1/script-ch1_1.rpy:390 Сайто…"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Сайто…" timeout 60.0
        assert "Сайто…"
    testcase d_0094:
        description "chapters/1/script-ch1_1.rpy:399 П-подожди… дай мне немного подумать."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "П-подожди… дай мне немного подумать." timeout 60.0
        assert "П-подожди… дай мне немного подумать."
    testcase d_0095:
        description "chapters/1/script-ch1_1.rpy:405 О чём ты вообще думаешь?! В такой ситуации н"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "О чём ты вообще думаешь?! В такой ситуации нужен решительный отказ, ясно?!" timeout 60.0
        assert "О чём ты вообще думаешь?! В такой ситуации нужен решительный отказ, ясно?!"
    testcase d_0096:
        description "chapters/1/script-ch1_1.rpy:410 А, ага… Точно."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "А, ага… Точно." timeout 60.0
        assert "А, ага… Точно."
    testcase d_0097:
        description "chapters/1/script-ch1_1.rpy:416 Понял… я отдам вам эту девушку."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Понял… я отдам вам эту девушку." timeout 60.0
        assert "Понял… я отдам вам эту девушку."
    testcase d_0098:
        description "chapters/1/script-ch1_1.rpy:421 Подожди, Сайто! Ты правда собираешься довери"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Подожди, Сайто! Ты правда собираешься доверить эту девушку каким-то непонятным типам, которых мы даже не знаем?!" timeout 60.0
        assert "Подожди, Сайто! Ты правда собираешься доверить эту девушку каким-то непонятным типам, которых мы даже не знаем?!"
    testcase d_0099:
        description "chapters/1/script-ch1_1.rpy:429 Э? А, нет… Понимаешь, это… Я просто хотел их"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Э? А, нет… Понимаешь, это… Я просто хотел их прощупать, вот и всё!" timeout 60.0
        assert "Э? А, нет… Понимаешь, это… Я просто хотел их прощупать, вот и всё!"
    testcase d_0100:
        description "chapters/1/script-ch1_1.rpy:434 Да ну?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Да ну?" timeout 60.0
        assert "Да ну?"
    testcase d_0101:
        description "chapters/1/script-ch1_1.rpy:439 Эй, вы! Слушайте внимательно."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Эй, вы! Слушайте внимательно." timeout 60.0
        assert "Эй, вы! Слушайте внимательно."
    testcase d_0102:
        description "chapters/1/script-ch1_1.rpy:442 Я не отдам вам эту девушку. Убирайтесь отсюд"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Я не отдам вам эту девушку. Убирайтесь отсюда немедленно!" timeout 60.0
        assert "Я не отдам вам эту девушку. Убирайтесь отсюда немедленно!"
    testcase d_0103:
        description "chapters/1/script-ch1_1.rpy:446 Хе-хе-хе… Вот это настрой, приятель! А я уж "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Хе-хе-хе… Вот это настрой, приятель! А я уж думал, от скуки мое лезвие совсем затупится." timeout 60.0
        assert "Хе-хе-хе… Вот это настрой, приятель! А я уж думал, от скуки мое лезвие совсем затупится."
    testcase d_0104:
        description "chapters/1/script-ch1_1.rpy:450 Хм… Какая глупость. Неужто простолюдин вроде"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Хм… Какая глупость. Неужто простолюдин вроде тебя смеет преграждать нам путь? Что ж, тогда ты получишь по заслугам." timeout 60.0
        assert "Хм… Какая глупость. Неужто простолюдин вроде тебя смеет преграждать нам путь? Что ж, тогда ты получишь по заслугам."
    testcase d_0105:
        description "chapters/1/script-ch1_1.rpy:455 Луиза! Рассчитываю на тебя!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Луиза! Рассчитываю на тебя!" timeout 60.0
        assert "Луиза! Рассчитываю на тебя!"
    testcase d_0106:
        description "chapters/1/script-ch1_1.rpy:459 Я знаю! Вляпаться во всё это… Сайто, ты мне "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Я знаю! Вляпаться во всё это… Сайто, ты мне за это ответишь!" timeout 60.0
        assert "Я знаю! Вляпаться во всё это… Сайто, ты мне за это ответишь!"
    testcase d_0107:
        description "chapters/1/script-ch1_1.rpy:461 Как будто я отдам эту важную зацепку для воз"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Как будто я отдам эту важную зацепку для возвращения в Японию таким мутным типам!" timeout 60.0
        assert "Как будто я отдам эту важную зацепку для возвращения в Японию таким мутным типам!"
    testcase d_0108:
        description "chapters/1/script-ch1_1.rpy:464 Чую, противник вот-вот начнёт, напарник."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Чую, противник вот-вот начнёт, напарник." timeout 60.0
        assert "Чую, противник вот-вот начнёт, напарник."
    testcase d_0109:
        description "chapters/1/script-ch1_1.rpy:478 Подумать только, что я буду испытывать трудн"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Подумать только, что я буду испытывать трудности с мелкой девчонкой и простолюдином… Отступаем!" timeout 60.0
        assert "Подумать только, что я буду испытывать трудности с мелкой девчонкой и простолюдином… Отступаем!"
    testcase d_0110:
        description "chapters/1/script-ch1_1.rpy:481 Эй, постой! Не смей бежать!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Эй, постой! Не смей бежать!" timeout 60.0
        assert "Эй, постой! Не смей бежать!"
    testcase d_0111:
        description "chapters/1/script-ch1_1.rpy:486 Э!?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Э!?" timeout 60.0
        assert "Э!?"
    testcase d_0112:
        description "chapters/1/script-ch1_1.rpy:490 Ну вот. Они от нас улизнули."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ну вот. Они от нас улизнули." timeout 60.0
        assert "Ну вот. Они от нас улизнули."
    testcase d_0113:
        description "chapters/1/script-ch1_1.rpy:495 Ещё чего! Не позволю им уйти! В погоню, Сайт"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ещё чего! Не позволю им уйти! В погоню, Сайто!" timeout 60.0
        assert "Ещё чего! Не позволю им уйти! В погоню, Сайто!"
    testcase d_0114:
        description "chapters/1/script-ch1_1.rpy:499 Эй, подожди, остынь."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Эй, подожди, остынь." timeout 60.0
        assert "Эй, подожди, остынь."
    testcase d_0115:
        description "chapters/1/script-ch1_1.rpy:503 Эй, ты что, собираешься просто оставить их в"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Эй, ты что, собираешься просто оставить их в покое?" timeout 60.0
        assert "Эй, ты что, собираешься просто оставить их в покое?"
    testcase d_0116:
        description "chapters/1/script-ch1_1.rpy:507 Если рванём за ними сломя голову, а у них та"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Если рванём за ними сломя голову, а у них там ещё подмога — сами нарвёмся на ответный удар. Ладно, считай, что мы их отогнали, и на том спасибо. Оставим как есть." timeout 60.0
        assert "Если рванём за ними сломя голову, а у них там ещё подмога — сами нарвёмся на ответный удар. Ладно, считай, что мы их отогнали, и на том спасибо. Оставим как есть."
    testcase d_0117:
        description "chapters/1/script-ch1_1.rpy:512 …Ну, может, ты и прав. Но всё равно как-то н"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…Ну, может, ты и прав. Но всё равно как-то неприятно на душе. Не нравится мне, что они просто так ушли." timeout 60.0
        assert "…Ну, может, ты и прав. Но всё равно как-то неприятно на душе. Не нравится мне, что они просто так ушли."
    testcase d_0118:
        description "chapters/1/script-ch1_1.rpy:518 Ну-ну, успокойся. А вообще, знаешь, тут, пож"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ну-ну, успокойся. А вообще, знаешь, тут, пожалуй, всё-таки стоит прибегнуть к искусственному дыханию…" timeout 60.0
        assert "Ну-ну, успокойся. А вообще, знаешь, тут, пожалуй, всё-таки стоит прибегнуть к искусственному дыханию…"
    testcase d_0119:
        description "chapters/1/script-ch1_1.rpy:521 Какой назойливый!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Какой назойливый!" timeout 60.0
        assert "Какой назойливый!"
    testcase d_0120:
        description "chapters/1/script-ch1_1.rpy:525 У-у-ух! Голова вот-вот лопнет от боли!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "У-у-ух! Голова вот-вот лопнет от боли!" timeout 60.0
        assert "У-у-ух! Голова вот-вот лопнет от боли!"
    testcase d_0121:
        description "chapters/1/script-ch1_1.rpy:528 Если ещё раз такое повторится, я тебе голову"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Если ещё раз такое повторится, я тебе голову действительно расколю. Но ладно, Сайто. Что будем делать дальше?" timeout 60.0
        assert "Если ещё раз такое повторится, я тебе голову действительно расколю. Но ладно, Сайто. Что будем делать дальше?"
    testcase d_0122:
        description "chapters/1/script-ch1_1.rpy:533 А? Что значит {i}«что делать?»{/i}… В смысле"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "А? Что значит {i}«что делать?»{/i}… В смысле, что именно?" timeout 60.0
        assert "А? Что значит {i}«что делать?»{/i}… В смысле, что именно?"
    testcase d_0123:
        description "chapters/1/script-ch1_1.rpy:536 Если те ребята целенаправленно охотились за "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Если те ребята целенаправленно охотились за ней, значит, она не такая уж и простая девчонка, верно? Вполне возможно, что нам с этим не справиться." timeout 60.0
        assert "Если те ребята целенаправленно охотились за ней, значит, она не такая уж и простая девчонка, верно? Вполне возможно, что нам с этим не справиться."
    testcase d_0124:
        description "chapters/1/script-ch1_1.rpy:540 Есть же вариант вернуться в город и попросит"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Есть же вариант вернуться в город и попросить, чтобы её взяли под охрану, верно?" timeout 60.0
        assert "Есть же вариант вернуться в город и попросить, чтобы её взяли под охрану, верно?"
    testcase d_0125:
        description "chapters/1/script-ch1_1.rpy:544 Ну, это, пожалуй, самое разумное решение."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ну, это, пожалуй, самое разумное решение." timeout 60.0
        assert "Ну, это, пожалуй, самое разумное решение."
    testcase d_0126:
        description "chapters/1/script-ch1_1.rpy:548 Н-нет, нельзя! Мы не можем просто бросить эт"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Н-нет, нельзя! Мы не можем просто бросить эту девочку на полпути!" timeout 60.0
        assert "Н-нет, нельзя! Мы не можем просто бросить эту девочку на полпути!"
    testcase d_0127:
        description "chapters/1/script-ch1_1.rpy:551 …С чего ты так за неё переживаешь?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…С чего ты так за неё переживаешь?" timeout 60.0
        assert "…С чего ты так за неё переживаешь?"
    testcase d_0128:
        description "chapters/1/script-ch1_1.rpy:557 Н-ну, это… Раз уж мы в это ввязались, то по-"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Н-ну, это… Раз уж мы в это ввязались, то по-человечески правильно — довести дело до конца и позаботиться о ней до самого финала, разве нет?" timeout 60.0
        assert "Н-ну, это… Раз уж мы в это ввязались, то по-человечески правильно — довести дело до конца и позаботиться о ней до самого финала, разве нет?"
    testcase d_0129:
        description "chapters/1/script-ch1_1.rpy:559 К тому же, кто знает… вдруг это даст мне зац"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "К тому же, кто знает… вдруг это даст мне зацепку, как вернуться в Японию?" timeout 60.0
        assert "К тому же, кто знает… вдруг это даст мне зацепку, как вернуться в Японию?"
    testcase d_0130:
        description "chapters/1/script-ch1_1.rpy:563 Подозрительно! Сайто, живо рассказывай, что "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Подозрительно! Сайто, живо рассказывай, что ты с ней натворил!" timeout 60.0
        assert "Подозрительно! Сайто, живо рассказывай, что ты с ней натворил!"
    testcase d_0131:
        description "chapters/1/script-ch1_1.rpy:567 Н-нет, погоди-погоди! С чего ты взяла, что я"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Н-нет, погоди-погоди! С чего ты взяла, что я что-то сделал этой девочке, которую мы только что нашли?!" timeout 60.0
        assert "Н-нет, погоди-погоди! С чего ты взяла, что я что-то сделал этой девочке, которую мы только что нашли?!"
    testcase d_0132:
        description "chapters/1/script-ch1_1.rpy:571 Ты с ней пять минут знаком, а уже глаза не о"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ты с ней пять минут знаком, а уже глаза не отводишь! Грудь пышная — прям твоя слабость, да ещё и волосы чёрные, как у Сиесты! Совпадение? Не думаю!" timeout 60.0
        assert "Ты с ней пять минут знаком, а уже глаза не отводишь! Грудь пышная — прям твоя слабость, да ещё и волосы чёрные, как у Сиесты! Совпадение? Не думаю!"
    testcase d_0133:
        description "chapters/1/script-ch1_1.rpy:574 Ух! Если так сказать… то, пожалуй, ты права."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ух! Если так сказать… то, пожалуй, ты права." timeout 60.0
        assert "Ух! Если так сказать… то, пожалуй, ты права."
    testcase d_0134:
        description "chapters/1/script-ch1_1.rpy:578 Давай-давай, выкладывай всю правду! Что имен"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Давай-давай, выкладывай всю правду! Что именно ты с ней натворил, а?!" timeout 60.0
        assert "Давай-давай, выкладывай всю правду! Что именно ты с ней натворил, а?!"
    testcase d_0135:
        description "chapters/1/script-ch1_1.rpy:591 Память не сохранила. Нет, правда. Честное сл"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Память не сохранила. Нет, правда. Честное слово." timeout 60.0
        assert "Память не сохранила. Нет, правда. Честное слово."
    testcase d_0136:
        description "chapters/1/script-ch1_1.rpy:594 …Вот именно такая манера говорить и не вызыв"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…Вот именно такая манера говорить и не вызывает доверия. Ты, похоже, даже не собираешься отвечать серьёзно. Так ведь?" timeout 60.0
        assert "…Вот именно такая манера говорить и не вызывает доверия. Ты, похоже, даже не собираешься отвечать серьёзно. Так ведь?"
    testcase d_0137:
        description "chapters/1/script-ch1_1.rpy:600 Нет, погоди, правда! Я же говорю, это не лож"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Нет, погоди, правда! Я же говорю, это не ложь! Пожалуйста, успокойтесь, Луиза-сан." timeout 60.0
        assert "Нет, погоди, правда! Я же говорю, это не ложь! Пожалуйста, успокойтесь, Луиза-сан."
    testcase d_0138:
        description "chapters/1/script-ch1_1.rpy:603 Никаких возражений!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Никаких возражений!" timeout 60.0
        assert "Никаких возражений!"
    testcase d_0139:
        description "chapters/1/script-ch1_1.rpy:606 Нееееет-о-о-о-!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Нееееет-о-о-о-!" timeout 60.0
        assert "Нееееет-о-о-о-!"
    testcase d_0140:
        description "chapters/1/script-ch1_1.rpy:609 Ха-а… ха-а… ха-а…"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ха-а… ха-а… ха-а…" timeout 60.0
        assert "Ха-а… ха-а… ха-а…"
    testcase d_0141:
        description "chapters/1/script-ch1_1.rpy:612 …Ха-а. Эй, ты жив ещё, приятель?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…Ха-а. Эй, ты жив ещё, приятель?" timeout 60.0
        assert "…Ха-а. Эй, ты жив ещё, приятель?"
    testcase d_0142:
        description "chapters/1/script-ch1_1.rpy:616 …Мёртв."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…Мёртв." timeout 60.0
        assert "…Мёртв."
    testcase d_0143:
        description "chapters/1/script-ch1_1.rpy:620 Ну, ладно. Я всё равно собиралась так поступ"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ну, ладно. Я всё равно собиралась так поступить, так что давай пока отвезём её в академию." timeout 60.0
        assert "Ну, ладно. Я всё равно собиралась так поступить, так что давай пока отвезём её в академию."
    testcase d_0144:
        description "chapters/1/script-ch1_1.rpy:623 …Прошу тебя."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…Прошу тебя." timeout 60.0
        assert "…Прошу тебя."
    testcase d_0145:
        description "chapters/1/script-ch1_1.rpy:627 Не думай, что я ради тебя стараюсь, ясно? Ес"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Не думай, что я ради тебя стараюсь, ясно? Если хоть пальцем тронешь эту девушку — в следующий раз пощады не жди." timeout 60.0
        assert "Не думай, что я ради тебя стараюсь, ясно? Если хоть пальцем тронешь эту девушку — в следующий раз пощады не жди."
    testcase d_0146:
        description "chapters/1/script-ch1_1.rpy:632 Да говорю же тебе — это недоразумение!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Да говорю же тебе — это недоразумение!" timeout 60.0
        assert "Да говорю же тебе — это недоразумение!"
    testcase d_0147:
        description "chapters/1/script-ch1_1.rpy:637 Я ничего не делал! С этой девушкой я правда "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Я ничего не делал! С этой девушкой я правда впервые встретился, честное слово!" timeout 60.0
        assert "Я ничего не делал! С этой девушкой я правда впервые встретился, честное слово!"
    testcase d_0148:
        description "chapters/1/script-ch1_1.rpy:641 …Правда? Тогда почему ты так стараешься ради"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…Правда? Тогда почему ты так стараешься ради неё, а?" timeout 60.0
        assert "…Правда? Тогда почему ты так стараешься ради неё, а?"
    testcase d_0149:
        description "chapters/1/script-ch1_1.rpy:645 Эта девушка… она очень похожа на одну мою од"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Эта девушка… она очень похожа на одну мою одноклассницу из родного города." timeout 60.0
        assert "Эта девушка… она очень похожа на одну мою одноклассницу из родного города."
    testcase d_0150:
        description "chapters/1/script-ch1_1.rpy:647 То есть… если это не чья-то безумная шутка, "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "То есть… если это не чья-то безумная шутка, тогда…" timeout 60.0
        assert "То есть… если это не чья-то безумная шутка, тогда…"
    testcase d_0151:
        description "chapters/1/script-ch1_1.rpy:651 Она может знать зацепку… ключ к моему миру, "
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Она может знать зацепку… ключ к моему миру, понимаешь?" timeout 60.0
        assert "Она может знать зацепку… ключ к моему миру, понимаешь?"
    testcase d_0152:
        description "chapters/1/script-ch1_1.rpy:656 А…"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "А…" timeout 60.0
        assert "А…"
    testcase d_0153:
        description "chapters/1/script-ch1_1.rpy:663 Мне нужны любые зацепки, чтобы вернуться в с"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Мне нужны любые зацепки, чтобы вернуться в свой мир. …А, ну конечно, я и вправду хочу ей помочь. Она ведь потеряла сознание — это чистая правда, честное слово." timeout 60.0
        assert "Мне нужны любые зацепки, чтобы вернуться в свой мир. …А, ну конечно, я и вправду хочу ей помочь. Она ведь потеряла сознание — это чистая правда, честное слово."
    testcase d_0154:
        description "chapters/1/script-ch1_1.rpy:666 …"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0155:
        description "chapters/1/script-ch1_1.rpy:670 Честно-пречестно, ни капли не вру!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Честно-пречестно, ни капли не вру!" timeout 60.0
        assert "Честно-пречестно, ни капли не вру!"
    testcase d_0156:
        description "chapters/1/script-ch1_1.rpy:674 Ну ладно, ладно, поняла я! Я и так собиралас"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ну ладно, ладно, поняла я! Я и так собиралась это сделать, так что давай пока отвезём её в Академию." timeout 60.0
        assert "Ну ладно, ладно, поняла я! Я и так собиралась это сделать, так что давай пока отвезём её в Академию."
    testcase d_0157:
        description "chapters/1/script-ch1_1.rpy:677 Извини, что нагружаю, но… очень прошу."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Извини, что нагружаю, но… очень прошу." timeout 60.0
        assert "Извини, что нагружаю, но… очень прошу."
    testcase d_0158:
        description "chapters/1/script-ch1_1.rpy:682 Те люди могут снова напасть, так что эта дев"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Те люди могут снова напасть, так что эта девушка поедет на моей лошади. А груз, что закреплён здесь, я переложу на твою, хорошо?" timeout 60.0
        assert "Те люди могут снова напасть, так что эта девушка поедет на моей лошади. А груз, что закреплён здесь, я переложу на твою, хорошо?"
    testcase d_0159:
        description "chapters/1/script-ch1_1.rpy:686 Ага."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_0160:
        description "chapters/1/script-ch1_1.rpy:689 …Хорошо-о…"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "…Хорошо-о…" timeout 60.0
        assert "…Хорошо-о…"
    testcase d_0161:
        description "chapters/1/script-ch1_1.rpy:692 Но, я понимаю, обстоятельства есть обстоятел"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Но, я понимаю, обстоятельства есть обстоятельства… И всё же, если мы самовольно приведём простолюдинку в Академию и об этом узнают преподаватели — это, пожалуй, ни к чему хорошему не приведёт." timeout 60.0
        assert "Но, я понимаю, обстоятельства есть обстоятельства… И всё же, если мы самовольно приведём простолюдинку в Академию и об этом узнают преподаватели — это, пожалуй, ни к чему хорошему не приведёт."
    testcase d_0162:
        description "chapters/1/script-ch1_1.rpy:695 Ей, конечно, нужно оказать помощь, но вот ка"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Ей, конечно, нужно оказать помощь, но вот как лучше поступить — не знаю…" timeout 60.0
        assert "Ей, конечно, нужно оказать помощь, но вот как лучше поступить — не знаю…"
    testcase d_0163:
        description "chapters/1/script-ch1_1.rpy:698 Это… давай решим, когда вернёмся."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Это… давай решим, когда вернёмся." timeout 60.0
        assert "Это… давай решим, когда вернёмся."
    testcase d_0164:
        description "chapters/1/script-ch1_1.rpy:701 Вот зачем… зачем мне всё это…"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "Вот зачем… зачем мне всё это…" timeout 60.0
        assert "Вот зачем… зачем мне всё это…"
    testcase d_0165:
        description "chapters/1/script-ch1_10.rpy:5 А-а-ах… М-м-м, какое чудесное утро."
        $ qa_reset_state()
        run Jump("ch1_10")
        advance until "А-а-ах… М-м-м, какое чудесное утро." timeout 60.0
        assert "А-а-ах… М-м-м, какое чудесное утро."
    testcase d_0166:
        description "chapters/1/script-ch1_10.rpy:6 Луиза тоже закончила утренние сборы и куда-т"
        $ qa_reset_state()
        run Jump("ch1_10")
        advance until "Луиза тоже закончила утренние сборы и куда-то ушла… Хм-м, какое же приятное утро." timeout 60.0
        assert "Луиза тоже закончила утренние сборы и куда-то ушла… Хм-м, какое же приятное утро."
    testcase d_0167:
        description "chapters/1/script-ch1_10.rpy:7 Ну что ж… что теперь делать?"
        $ qa_reset_state()
        run Jump("ch1_10")
        advance until "Ну что ж… что теперь делать?" timeout 60.0
        assert "Ну что ж… что теперь делать?"
    testcase d_0168:
        description "chapters/1/script-ch1_10.rpy:47 Эй, Луиза! Ты тут?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Эй, Луиза! Ты тут?" timeout 60.0
        assert "Эй, Луиза! Ты тут?"
    testcase d_0169:
        description "chapters/1/script-ch1_10.rpy:51 Что? Дело есть?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Что? Дело есть?" timeout 60.0
        assert "Что? Дело есть?"
    testcase d_0170:
        description "chapters/1/script-ch1_10.rpy:57 Э? Ой…"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Э? Ой…" timeout 60.0
        assert "Э? Ой…"
    testcase d_0171:
        description "chapters/1/script-ch1_10.rpy:60 Что? Что с тобой? Стоишь как вкопанный."
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Что? Что с тобой? Стоишь как вкопанный." timeout 60.0
        assert "Что? Что с тобой? Стоишь как вкопанный."
    testcase d_0172:
        description "chapters/1/script-ch1_10.rpy:64 Не-не, неважно… ну, хотя…"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Не-не, неважно… ну, хотя…" timeout 60.0
        assert "Не-не, неважно… ну, хотя…"
    testcase d_0173:
        description "chapters/1/script-ch1_10.rpy:67 На ней совсем не то, что обычно. Такое чувст"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "На ней совсем не то, что обычно. Такое чувство, будто я впервые вижу Луизу в домашней одежде.." timeout 60.0
        assert "На ней совсем не то, что обычно. Такое чувство, будто я впервые вижу Луизу в домашней одежде.."
    testcase d_0174:
        description "chapters/1/script-ch1_10.rpy:68 Надо же… стоит сменить наряд, как она словно"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Надо же… стоит сменить наряд, как она словно совсем другим человеком выглядит." timeout 60.0
        assert "Надо же… стоит сменить наряд, как она словно совсем другим человеком выглядит."
    testcase d_0175:
        description "chapters/1/script-ch1_10.rpy:72 Эй, Сайто!"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Эй, Сайто!" timeout 60.0
        assert "Эй, Сайто!"
    testcase d_0176:
        description "chapters/1/script-ch1_10.rpy:76 А? Э-э, что?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "А? Э-э, что?" timeout 60.0
        assert "А? Э-э, что?"
    testcase d_0177:
        description "chapters/1/script-ch1_10.rpy:79 «Что» — это не ответ! У тебя нет никаких сло"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "«Что» — это не ответ! У тебя нет никаких слов?" timeout 60.0
        assert "«Что» — это не ответ! У тебя нет никаких слов?"
    testcase d_0178:
        description "chapters/1/script-ch1_10.rpy:83 Что именно сказать-то…?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Что именно сказать-то…?" timeout 60.0
        assert "Что именно сказать-то…?"
    testcase d_0179:
        description "chapters/1/script-ch1_10.rpy:86 Ох, ну что ж ты такой!"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Ох, ну что ж ты такой!" timeout 60.0
        assert "Ох, ну что ж ты такой!"
    testcase d_0180:
        description "chapters/1/script-ch1_10.rpy:89 Ты же мой фамильяр! Если видишь, что я одета"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Ты же мой фамильяр! Если видишь, что я одета по-другому, не мог бы хоть слово молвить?" timeout 60.0
        assert "Ты же мой фамильяр! Если видишь, что я одета по-другому, не мог бы хоть слово молвить?"
    testcase d_0181:
        description "chapters/1/script-ch1_10.rpy:92 Мнение, говоришь…"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Мнение, говоришь…" timeout 60.0
        assert "Мнение, говоришь…"
    testcase d_0182:
        description "chapters/1/script-ch1_10.rpy:97 Ты очень красивая."
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Ты очень красивая." timeout 60.0
        assert "Ты очень красивая."
    testcase d_0183:
        description "chapters/1/script-ch1_10.rpy:101 А? Ч-чего это ты вдруг…?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "А? Ч-чего это ты вдруг…?" timeout 60.0
        assert "А? Ч-чего это ты вдруг…?"
    testcase d_0184:
        description "chapters/1/script-ch1_10.rpy:106 Ты сама потребовала высказать мнение ни с то"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Ты сама потребовала высказать мнение ни с того ни с сего, вот я и сказал честно, что думаю." timeout 60.0
        assert "Ты сама потребовала высказать мнение ни с того ни с сего, вот я и сказал честно, что думаю."
    testcase d_0185:
        description "chapters/1/script-ch1_10.rpy:109 Ч-честно…? П-правда. С…спасибо."
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Ч-честно…? П-правда. С…спасибо." timeout 60.0
        assert "Ч-честно…? П-правда. С…спасибо."
    testcase d_0186:
        description "chapters/1/script-ch1_10.rpy:112 Нет, не думаю, что за это нужно благодарить."
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Нет, не думаю, что за это нужно благодарить." timeout 60.0
        assert "Нет, не думаю, что за это нужно благодарить."
    testcase d_0187:
        description "chapters/1/script-ch1_10.rpy:116 Уф… Всё нормально! Просто помолчи!"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Уф… Всё нормально! Просто помолчи!" timeout 60.0
        assert "Уф… Всё нормально! Просто помолчи!"
    testcase d_0188:
        description "chapters/1/script-ch1_10.rpy:121 Не очень понимаю."
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Не очень понимаю." timeout 60.0
        assert "Не очень понимаю."
    testcase d_0189:
        description "chapters/1/script-ch1_10.rpy:130 Ну понимаешь, я вообще не разбираюсь в женск"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Ну понимаешь, я вообще не разбираюсь в женской одежде, поэтому, когда ты спрашиваешь, что я думаю или как мне, я не знаю, что тебе сказать." timeout 60.0
        assert "Ну понимаешь, я вообще не разбираюсь в женской одежде, поэтому, когда ты спрашиваешь, что я думаю или как мне, я не знаю, что тебе сказать."
    testcase d_0190:
        description "chapters/1/script-ch1_10.rpy:133 Н-ну должна же быть хоть какая-нибудь реакци"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Н-ну должна же быть хоть какая-нибудь реакция! Что-нибудь вроде «миленько», «красиво», «тебе идёт» или что-то в этом духе." timeout 60.0
        assert "Н-ну должна же быть хоть какая-нибудь реакция! Что-нибудь вроде «миленько», «красиво», «тебе идёт» или что-то в этом духе."
    testcase d_0191:
        description "chapters/1/script-ch1_10.rpy:137 Ну а что я могу сказать…"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Ну а что я могу сказать…" timeout 60.0
        assert "Ну а что я могу сказать…"
    testcase d_0192:
        description "chapters/1/script-ch1_10.rpy:141 Ну-у… ладно, всё! Какой же ты нечуткий!"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Ну-у… ладно, всё! Какой же ты нечуткий!" timeout 60.0
        assert "Ну-у… ладно, всё! Какой же ты нечуткий!"
    testcase d_0193:
        description "chapters/1/script-ch1_10.rpy:146 Как-то даже не верится, что это Луиза."
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Как-то даже не верится, что это Луиза." timeout 60.0
        assert "Как-то даже не верится, что это Луиза."
    testcase d_0194:
        description "chapters/1/script-ch1_10.rpy:149 Это ещё что значит?! Ты хочешь сказать, что "
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Это ещё что значит?! Ты хочешь сказать, что мне не идёт такая одежда?!" timeout 60.0
        assert "Это ещё что значит?! Ты хочешь сказать, что мне не идёт такая одежда?!"
    testcase d_0195:
        description "chapters/1/script-ch1_10.rpy:152 Нет, я думаю, тебе идёт. Просто я совсем не "
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Нет, я думаю, тебе идёт. Просто я совсем не привык видеть тебя в такой одежде…" timeout 60.0
        assert "Нет, я думаю, тебе идёт. Просто я совсем не привык видеть тебя в такой одежде…"
    testcase d_0196:
        description "chapters/1/script-ch1_10.rpy:156 Как-то даже не ощущается, что передо мной вс"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Как-то даже не ощущается, что передо мной всё та же Луиза." timeout 60.0
        assert "Как-то даже не ощущается, что передо мной всё та же Луиза."
    testcase d_0197:
        description "chapters/1/script-ch1_10.rpy:160 Э-э-э…?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Э-э-э…?" timeout 60.0
        assert "Э-э-э…?"
    testcase d_0198:
        description "chapters/1/script-ch1_10.rpy:164 То есть ты хочешь сказать, что я совсем на с"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "То есть ты хочешь сказать, что я совсем на себя не похожа?!" timeout 60.0
        assert "То есть ты хочешь сказать, что я совсем на себя не похожа?!"
    testcase d_0199:
        description "chapters/1/script-ch1_10.rpy:167 Если так подумать, может, и правда. Хотя, во"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Если так подумать, может, и правда. Хотя, возможно, я просто не привык видеть тебя в таком виде… Ну, наверное, твоя обычная одежда всё-таки лучше всего." timeout 60.0
        assert "Если так подумать, может, и правда. Хотя, возможно, я просто не привык видеть тебя в таком виде… Ну, наверное, твоя обычная одежда всё-таки лучше всего."
    testcase d_0200:
        description "chapters/1/script-ch1_10.rpy:170 Я ведь специально показала тебе свою новую о"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Я ведь специально показала тебе свою новую одежду, а ты только это и можешь сказать?!" timeout 60.0
        assert "Я ведь специально показала тебе свою новую одежду, а ты только это и можешь сказать?!"
    testcase d_0201:
        description "chapters/1/script-ch1_10.rpy:174 ..? Эй, ты чего вдруг разозлилась?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "..? Эй, ты чего вдруг разозлилась?" timeout 60.0
        assert "..? Эй, ты чего вдруг разозлилась?"
    testcase d_0202:
        description "chapters/1/script-ch1_10.rpy:177 Откуда мне знать! Ладно тебе, иди лучше на у"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Откуда мне знать! Ладно тебе, иди лучше на улицу!" timeout 60.0
        assert "Откуда мне знать! Ладно тебе, иди лучше на улицу!"
    testcase d_0203:
        description "chapters/1/script-ch1_10.rpy:180 А-а… ну ладно."
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "А-а… ну ладно." timeout 60.0
        assert "А-а… ну ладно."
    testcase d_0204:
        description "chapters/1/script-ch1_10.rpy:185 Наверное, я сказал что-то не то…"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "Наверное, я сказал что-то не то…" timeout 60.0
        assert "Наверное, я сказал что-то не то…"
    testcase d_0205:
        description "chapters/1/script-ch1_10.rpy:192 Извините, Сайто-сан, что вам пришлось пойти "
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Извините, Сайто-сан, что вам пришлось пойти со мной даже сюда." timeout 60.0
        assert "Извините, Сайто-сан, что вам пришлось пойти со мной даже сюда."
    testcase d_0206:
        description "chapters/1/script-ch1_10.rpy:198 Да ничего страшного. Это ведь я сам решил по"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Да ничего страшного. Это ведь я сам решил пойти с тобой, хотя ты занята работой." timeout 60.0
        assert "Да ничего страшного. Это ведь я сам решил пойти с тобой, хотя ты занята работой."
    testcase d_0207:
        description "chapters/1/script-ch1_10.rpy:202 Но ты что, всегда одна сюда, в этот лес, ход"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Но ты что, всегда одна сюда, в этот лес, ходишь?" timeout 60.0
        assert "Но ты что, всегда одна сюда, в этот лес, ходишь?"
    testcase d_0208:
        description "chapters/1/script-ch1_10.rpy:205 Да. Здесь недалеко от Академии, поэтому особ"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Да. Здесь недалеко от Академии, поэтому особой опасности нет." timeout 60.0
        assert "Да. Здесь недалеко от Академии, поэтому особой опасности нет."
    testcase d_0209:
        description "chapters/1/script-ch1_10.rpy:208 Хм. А ты, Сиеста, похоже, вообще всё время р"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Хм. А ты, Сиеста, похоже, вообще всё время работаешь." timeout 60.0
        assert "Хм. А ты, Сиеста, похоже, вообще всё время работаешь."
    testcase d_0210:
        description "chapters/1/script-ch1_10.rpy:212 Ну, это же моя работа. К тому же, я довольно"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Ну, это же моя работа. К тому же, я довольно часто как следует отдыхаю в перерывах между работой." timeout 60.0
        assert "Ну, это же моя работа. К тому же, я довольно часто как следует отдыхаю в перерывах между работой."
    testcase d_0211:
        description "chapters/1/script-ch1_10.rpy:215 Так что всё нормально. К тому же, Сайто-сан,"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Так что всё нормально. К тому же, Сайто-сан, вы ведь тоже работаете не покладая рук." timeout 60.0
        assert "Так что всё нормально. К тому же, Сайто-сан, вы ведь тоже работаете не покладая рук."
    testcase d_0212:
        description "chapters/1/script-ch1_10.rpy:219 А-а, ну, я ведь вроде как домохозяин, так чт"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "А-а, ну, я ведь вроде как домохозяин, так что меня это особо не напрягает." timeout 60.0
        assert "А-а, ну, я ведь вроде как домохозяин, так что меня это особо не напрягает."
    testcase d_0213:
        description "chapters/1/script-ch1_10.rpy:223 {i}Вздохнула{/i}… А, вот оно. Сайто-сан, я н"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "{i}Вздохнула{/i}… А, вот оно. Сайто-сан, я нашла." timeout 60.0
        assert "{i}Вздохнула{/i}… А, вот оно. Сайто-сан, я нашла."
    testcase d_0214:
        description "chapters/1/script-ch1_10.rpy:227 О, дикорастущая зелень."
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "О, дикорастущая зелень." timeout 60.0
        assert "О, дикорастущая зелень."
    testcase d_0215:
        description "chapters/1/script-ch1_10.rpy:230 Да. В зависимости от сезона виды, которые мо"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Да. В зависимости от сезона виды, которые можно собирать, отличаются, но я часто прихожу сюда вот так собирать дикорастущую зелень." timeout 60.0
        assert "Да. В зависимости от сезона виды, которые можно собирать, отличаются, но я часто прихожу сюда вот так собирать дикорастущую зелень."
    testcase d_0216:
        description "chapters/1/script-ch1_10.rpy:234 Похоже, дворянам они не по вкусу, но мы част"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Похоже, дворянам они не по вкусу, но мы часто используем их в своих блюдах. Если правильно приготовить, их вполне можно есть." timeout 60.0
        assert "Похоже, дворянам они не по вкусу, но мы часто используем их в своих блюдах. Если правильно приготовить, их вполне можно есть."
    testcase d_0217:
        description "chapters/1/script-ch1_10.rpy:237 А-а…"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "А-а…" timeout 60.0
        assert "А-а…"
    testcase d_0218:
        description "chapters/1/script-ch1_10.rpy:243 Что-то я даже восхищаюсь. Сиеста, из тебя вы"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Что-то я даже восхищаюсь. Сиеста, из тебя выйдет хорошая жена." timeout 60.0
        assert "Что-то я даже восхищаюсь. Сиеста, из тебя выйдет хорошая жена."
    testcase d_0219:
        description "chapters/1/script-ch1_10.rpy:247 Ха?"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0220:
        description "chapters/1/script-ch1_10.rpy:253 Мм? Что случилось?"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Мм? Что случилось?" timeout 60.0
        assert "Мм? Что случилось?"
    testcase d_0221:
        description "chapters/1/script-ch1_10.rpy:257 Э-э… С-Сайто-сан, что вы сейчас сказали…?"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Э-э… С-Сайто-сан, что вы сейчас сказали…?" timeout 60.0
        assert "Э-э… С-Сайто-сан, что вы сейчас сказали…?"
    testcase d_0222:
        description "chapters/1/script-ch1_10.rpy:260 Я просто сказал, что ты будешь хорошей женой"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Я просто сказал, что ты будешь хорошей женой. Ты ведь хорошо готовишь, по дому всё умеешь, да и вообще ты такая надёжная…" timeout 60.0
        assert "Я просто сказал, что ты будешь хорошей женой. Ты ведь хорошо готовишь, по дому всё умеешь, да и вообще ты такая надёжная…"
    testcase d_0223:
        description "chapters/1/script-ch1_10.rpy:263 Думаю, тому, кто возьмёт Сиесту в жёны, точн"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Думаю, тому, кто возьмёт Сиесту в жёны, точно повезёт." timeout 60.0
        assert "Думаю, тому, кто возьмёт Сиесту в жёны, точно повезёт."
    testcase d_0224:
        description "chapters/1/script-ch1_10.rpy:267 Н-ну что вы… Сайто-сан…"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Н-ну что вы… Сайто-сан…" timeout 60.0
        assert "Н-ну что вы… Сайто-сан…"
    testcase d_0225:
        description "chapters/1/script-ch1_10.rpy:271 Что с тобой, Сиеста? Что-то ты покраснела."
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Что с тобой, Сиеста? Что-то ты покраснела." timeout 60.0
        assert "Что с тобой, Сиеста? Что-то ты покраснела."
    testcase d_0226:
        description "chapters/1/script-ch1_10.rpy:274 Я-я… ну… В-в следующий раз я приготовлю и дл"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Я-я… ну… В-в следующий раз я приготовлю и для вас, Сайто-сан, блюда из дикорастущей зелени!" timeout 60.0
        assert "Я-я… ну… В-в следующий раз я приготовлю и для вас, Сайто-сан, блюда из дикорастущей зелени!"
    testcase d_0227:
        description "chapters/1/script-ch1_10.rpy:278 А? Ага, буду ждать."
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "А? Ага, буду ждать." timeout 60.0
        assert "А? Ага, буду ждать."
    testcase d_0228:
        description "chapters/1/script-ch1_10.rpy:282 Это вкусно?"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Это вкусно?" timeout 60.0
        assert "Это вкусно?"
    testcase d_0229:
        description "chapters/1/script-ch1_10.rpy:285 Да, очень. Как раз то, что нужно. В следующи"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Да, очень. Как раз то, что нужно. В следующий раз я приготовлю для вас." timeout 60.0
        assert "Да, очень. Как раз то, что нужно. В следующий раз я приготовлю для вас."
    testcase d_0230:
        description "chapters/1/script-ch1_10.rpy:288 Правда? Можно?"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Правда? Можно?" timeout 60.0
        assert "Правда? Можно?"
    testcase d_0231:
        description "chapters/1/script-ch1_10.rpy:292 Конечно. Похоже, вам нравятся блюда из моего"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Конечно. Похоже, вам нравятся блюда из моего родного края, Сайто-сан." timeout 60.0
        assert "Конечно. Похоже, вам нравятся блюда из моего родного края, Сайто-сан."
    testcase d_0232:
        description "chapters/1/script-ch1_10.rpy:296 Я знаю довольно много рецептов блюд из дикор"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Я знаю довольно много рецептов блюд из дикорастущей зелени, которым меня научили мама и другие, так что могу приготовить самые разные блюда." timeout 60.0
        assert "Я знаю довольно много рецептов блюд из дикорастущей зелени, которым меня научили мама и другие, так что могу приготовить самые разные блюда."
    testcase d_0233:
        description "chapters/1/script-ch1_10.rpy:299 Ого. Тогда буду ждать с нетерпением."
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Ого. Тогда буду ждать с нетерпением." timeout 60.0
        assert "Ого. Тогда буду ждать с нетерпением."
    testcase d_0234:
        description "chapters/1/script-ch1_10.rpy:303 Сиеста, ты, оказывается, очень экономная."
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Сиеста, ты, оказывается, очень экономная." timeout 60.0
        assert "Сиеста, ты, оказывается, очень экономная."
    testcase d_0235:
        description "chapters/1/script-ch1_10.rpy:308 Дело не совсем в экономии… Просто как-то жал"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Дело не совсем в экономии… Просто как-то жалко выбрасывать то, что вполне можно съесть." timeout 60.0
        assert "Дело не совсем в экономии… Просто как-то жалко выбрасывать то, что вполне можно съесть."
    testcase d_0236:
        description "chapters/1/script-ch1_10.rpy:314 По-моему, это и называется экономностью."
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "По-моему, это и называется экономностью." timeout 60.0
        assert "По-моему, это и называется экономностью."
    testcase d_0237:
        description "chapters/1/script-ch1_10.rpy:317 П-правда?"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "П-правда?" timeout 60.0
        assert "П-правда?"
    testcase d_0238:
        description "chapters/1/script-ch1_10.rpy:321 Ага."
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_0239:
        description "chapters/1/script-ch1_10.rpy:325 Понятно… А я думала, что это совершенно норм"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Понятно… А я думала, что это совершенно нормально." timeout 60.0
        assert "Понятно… А я думала, что это совершенно нормально."
    testcase d_0240:
        description "chapters/1/script-ch1_10.rpy:329 Ну же, давайте соберём побольше и отнесём вс"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Ну же, давайте соберём побольше и отнесём всё домой!" timeout 60.0
        assert "Ну же, давайте соберём побольше и отнесём всё домой!"
    testcase d_0241:
        description "chapters/1/script-ch1_10.rpy:333 Хорошо. Я понесу собранную зелень, так что н"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Хорошо. Я понесу собранную зелень, так что не стесняйся и собирай сколько хочешь." timeout 60.0
        assert "Хорошо. Я понесу собранную зелень, так что не стесняйся и собирай сколько хочешь."
    testcase d_0242:
        description "chapters/1/script-ch1_10.rpy:337 Спасибо. Уфуфу… Сегодня я соберу их очень мн"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "Спасибо. Уфуфу… Сегодня я соберу их очень много." timeout 60.0
        assert "Спасибо. Уфуфу… Сегодня я соберу их очень много."
    testcase d_0243:
        description "chapters/1/script-ch1_10.rpy:345 Йо, Табита."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Йо, Табита." timeout 60.0
        assert "Йо, Табита."
    testcase d_0244:
        description "chapters/1/script-ch1_10.rpy:349 …Чего тебе?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Чего тебе?" timeout 60.0
        assert "…Чего тебе?"
    testcase d_0245:
        description "chapters/1/script-ch1_10.rpy:354 Хм-м, ну, вообще-то ничего особенного. Но ра"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Хм-м, ну, вообще-то ничего особенного. Но раз уж представилась возможность, может, куда-нибудь сходим?" timeout 60.0
        assert "Хм-м, ну, вообще-то ничего особенного. Но раз уж представилась возможность, может, куда-нибудь сходим?"
    testcase d_0246:
        description "chapters/1/script-ch1_10.rpy:357 …Лучше почитать книгу."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Лучше почитать книгу." timeout 60.0
        assert "…Лучше почитать книгу."
    testcase d_0247:
        description "chapters/1/script-ch1_10.rpy:360 А-а… понятно."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "А-а… понятно." timeout 60.0
        assert "А-а… понятно."
    testcase d_0248:
        description "chapters/1/script-ch1_10.rpy:362 Книги, значит… Я всё ещё не умею читать здеш"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Книги, значит… Я всё ещё не умею читать здешние письмена." timeout 60.0
        assert "Книги, значит… Я всё ещё не умею читать здешние письмена."
    testcase d_0249:
        description "chapters/1/script-ch1_10.rpy:365 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0250:
        description "chapters/1/script-ch1_10.rpy:367 Эй, так разговор уже закончился, а она уже ч"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Эй, так разговор уже закончился, а она уже читает книгу!" timeout 60.0
        assert "Эй, так разговор уже закончился, а она уже читает книгу!"
    testcase d_0251:
        description "chapters/1/script-ch1_10.rpy:370 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0252:
        description "chapters/1/script-ch1_10.rpy:373 …Слушай. Может, есть что-нибудь, чем я могу "
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Слушай. Может, есть что-нибудь, чем я могу тебе помочь?" timeout 60.0
        assert "…Слушай. Может, есть что-нибудь, чем я могу тебе помочь?"
    testcase d_0253:
        description "chapters/1/script-ch1_10.rpy:376 …Всё необходимое можно сделать с помощью маг"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Всё необходимое можно сделать с помощью магии. Так что, особо нечем." timeout 60.0
        assert "…Всё необходимое можно сделать с помощью магии. Так что, особо нечем."
    testcase d_0254:
        description "chapters/1/script-ch1_10.rpy:379 Вот как?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Вот как?" timeout 60.0
        assert "Вот как?"
    testcase d_0255:
        description "chapters/1/script-ch1_10.rpy:384 …Да."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Да." timeout 60.0
        assert "…Да."
    testcase d_0256:
        description "chapters/1/script-ch1_10.rpy:386 Всё же… Если я просто уйду домой вот так, бу"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Всё же… Если я просто уйду домой вот так, буду чувствовать себя идиотом." timeout 60.0
        assert "Всё же… Если я просто уйду домой вот так, буду чувствовать себя идиотом."
    testcase d_0257:
        description "chapters/1/script-ch1_10.rpy:389 А, точно."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "А, точно." timeout 60.0
        assert "А, точно."
    testcase d_0258:
        description "chapters/1/script-ch1_10.rpy:394 Мне переворачивать тебе страницы?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Мне переворачивать тебе страницы?" timeout 60.0
        assert "Мне переворачивать тебе страницы?"
    testcase d_0259:
        description "chapters/1/script-ch1_10.rpy:397 …Нет."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Нет." timeout 60.0
        assert "…Нет."
    testcase d_0260:
        description "chapters/1/script-ch1_10.rpy:400 Не стесняйся."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Не стесняйся." timeout 60.0
        assert "Не стесняйся."
    testcase d_0261:
        description "chapters/1/script-ch1_10.rpy:405 …Не думаю, что ты сможешь переворачивать стр"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Не думаю, что ты сможешь переворачивать страницы с той же скоростью, с какой я читаю." timeout 60.0
        assert "…Не думаю, что ты сможешь переворачивать страницы с той же скоростью, с какой я читаю."
    testcase d_0262:
        description "chapters/1/script-ch1_10.rpy:408 Хм. Если так подумать, я и правда не уверен,"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Хм. Если так подумать, я и правда не уверен, что смогу." timeout 60.0
        assert "Хм. Если так подумать, я и правда не уверен, что смогу."
    testcase d_0263:
        description "chapters/1/script-ch1_10.rpy:411 Тогда я немного за тобой понаблюдаю, чтобы п"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Тогда я немного за тобой понаблюдаю, чтобы понять твой темп, Табита." timeout 60.0
        assert "Тогда я немного за тобой понаблюдаю, чтобы понять твой темп, Табита."
    testcase d_0264:
        description "chapters/1/script-ch1_10.rpy:415 …Да."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Да." timeout 60.0
        assert "…Да."
    testcase d_0265:
        description "chapters/1/script-ch1_10.rpy:419 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0266:
        description "chapters/1/script-ch1_10.rpy:422 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0267:
        description "chapters/1/script-ch1_10.rpy:424 Хм-м. Не совсем понимаю, но читает она довол"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Хм-м. Не совсем понимаю, но читает она довольно быстро." timeout 60.0
        assert "Хм-м. Не совсем понимаю, но читает она довольно быстро."
    testcase d_0268:
        description "chapters/1/script-ch1_10.rpy:427 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0269:
        description "chapters/1/script-ch1_10.rpy:430 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0270:
        description "chapters/1/script-ch1_10.rpy:433 Кстати, а что это за книга?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Кстати, а что это за книга?" timeout 60.0
        assert "Кстати, а что это за книга?"
    testcase d_0271:
        description "chapters/1/script-ch1_10.rpy:436 …Книга заклинаний."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Книга заклинаний." timeout 60.0
        assert "…Книга заклинаний."
    testcase d_0272:
        description "chapters/1/script-ch1_10.rpy:439 Понятно."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Понятно." timeout 60.0
        assert "Понятно."
    testcase d_0273:
        description "chapters/1/script-ch1_10.rpy:442 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0274:
        description "chapters/1/script-ch1_10.rpy:444 Почему-то мне кажется, что просто смотреть, "
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Почему-то мне кажется, что просто смотреть, как Табита вот так читает, тоже не так уж плохо." timeout 60.0
        assert "Почему-то мне кажется, что просто смотреть, как Табита вот так читает, тоже не так уж плохо."
    testcase d_0275:
        description "chapters/1/script-ch1_10.rpy:447 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0276:
        description "chapters/1/script-ch1_10.rpy:451 Давай я разомну тебе плечи."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Давай я разомну тебе плечи." timeout 60.0
        assert "Давай я разомну тебе плечи."
    testcase d_0277:
        description "chapters/1/script-ch1_10.rpy:454 …Нет."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Нет." timeout 60.0
        assert "…Нет."
    testcase d_0278:
        description "chapters/1/script-ch1_10.rpy:457 Не стесняйся. Я не буду мешать тебе читать."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Не стесняйся. Я не буду мешать тебе читать." timeout 60.0
        assert "Не стесняйся. Я не буду мешать тебе читать."
    testcase d_0279:
        description "chapters/1/script-ch1_10.rpy:459 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0280:
        description "chapters/1/script-ch1_10.rpy:463 Ну вот. Пожалуй, начну вот здесь."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Ну вот. Пожалуй, начну вот здесь." timeout 60.0
        assert "Ну вот. Пожалуй, начну вот здесь."
    testcase d_0281:
        description "chapters/1/script-ch1_10.rpy:465 Мну-мну-мну…"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Мну-мну-мну…" timeout 60.0
        assert "Мну-мну-мну…"
    testcase d_0282:
        description "chapters/1/script-ch1_10.rpy:468 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0283:
        description "chapters/1/script-ch1_10.rpy:471 Ого, у тебя плечи довольно сильно напряжены!"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Ого, у тебя плечи довольно сильно напряжены! Ты обычно не очень хорошо держишь осанку?" timeout 60.0
        assert "Ого, у тебя плечи довольно сильно напряжены! Ты обычно не очень хорошо держишь осанку?"
    testcase d_0284:
        description "chapters/1/script-ch1_10.rpy:474 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0285:
        description "chapters/1/script-ch1_10.rpy:476 Мну-мну-мну-мну…"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Мну-мну-мну-мну…" timeout 60.0
        assert "Мну-мну-мну-мну…"
    testcase d_0286:
        description "chapters/1/script-ch1_10.rpy:479 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0287:
        description "chapters/1/script-ch1_10.rpy:482 Хм-м, может, вот здесь…"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Хм-м, может, вот здесь…" timeout 60.0
        assert "Хм-м, может, вот здесь…"
    testcase d_0288:
        description "chapters/1/script-ch1_10.rpy:485 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0289:
        description "chapters/1/script-ch1_10.rpy:487 Мну-мну-мну-мну-мну…"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Мну-мну-мну-мну-мну…" timeout 60.0
        assert "Мну-мну-мну-мну-мну…"
    testcase d_0290:
        description "chapters/1/script-ch1_10.rpy:491 …Немного выше."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Немного выше." timeout 60.0
        assert "…Немного выше."
    testcase d_0291:
        description "chapters/1/script-ch1_10.rpy:496 Э?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0292:
        description "chapters/1/script-ch1_10.rpy:499 А, немного выше. Понял."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "А, немного выше. Понял." timeout 60.0
        assert "А, немного выше. Понял."
    testcase d_0293:
        description "chapters/1/script-ch1_10.rpy:501 Мну-мну-мну-мну-мну-мну…"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Мну-мну-мну-мну-мну-мну…" timeout 60.0
        assert "Мну-мну-мну-мну-мну-мну…"
    testcase d_0294:
        description "chapters/1/script-ch1_10.rpy:505 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0295:
        description "chapters/1/script-ch1_10.rpy:508 Вот так?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Вот так?" timeout 60.0
        assert "Вот так?"
    testcase d_0296:
        description "chapters/1/script-ch1_10.rpy:511 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0297:
        description "chapters/1/script-ch1_10.rpy:517 Давай я тебя на руки возьму?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Давай я тебя на руки возьму?" timeout 60.0
        assert "Давай я тебя на руки возьму?"
    testcase d_0298:
        description "chapters/1/script-ch1_10.rpy:520 …Нет."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Нет." timeout 60.0
        assert "…Нет."
    testcase d_0299:
        description "chapters/1/script-ch1_10.rpy:525 Не стесняйся."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Не стесняйся." timeout 60.0
        assert "Не стесняйся."
    testcase d_0300:
        description "chapters/1/script-ch1_10.rpy:528 …Я не стесняюсь."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Я не стесняюсь." timeout 60.0
        assert "…Я не стесняюсь."
    testcase d_0301:
        description "chapters/1/script-ch1_10.rpy:531 Ну давай! Иди сюда."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Ну давай! Иди сюда." timeout 60.0
        assert "Ну давай! Иди сюда."
    testcase d_0302:
        description "chapters/1/script-ch1_10.rpy:534 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0303:
        description "chapters/1/script-ch1_10.rpy:537 Ну как?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Ну как?" timeout 60.0
        assert "Ну как?"
    testcase d_0304:
        description "chapters/1/script-ch1_10.rpy:540 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0305:
        description "chapters/1/script-ch1_10.rpy:542 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0306:
        description "chapters/1/script-ch1_10.rpy:545 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0307:
        description "chapters/1/script-ch1_10.rpy:547 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0308:
        description "chapters/1/script-ch1_10.rpy:550 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0309:
        description "chapters/1/script-ch1_10.rpy:552 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0310:
        description "chapters/1/script-ch1_10.rpy:555 …Так читать неудобно."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Так читать неудобно." timeout 60.0
        assert "…Так читать неудобно."
    testcase d_0311:
        description "chapters/1/script-ch1_10.rpy:558 Понятно."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Понятно." timeout 60.0
        assert "Понятно."
    testcase d_0312:
        description "chapters/1/script-ch1_10.rpy:561 …Опусти меня."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…Опусти меня." timeout 60.0
        assert "…Опусти меня."
    testcase d_0313:
        description "chapters/1/script-ch1_10.rpy:564 Хорошо."
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "Хорошо." timeout 60.0
        assert "Хорошо."
    testcase d_0314:
        description "chapters/1/script-ch1_10.rpy:569 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0315:
        description "chapters/1/script-ch1_10.rpy:572 …"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0316:
        description "chapters/1/script-ch1_10.rpy:573 В итоге я только и делал, что смотрел, как Т"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "В итоге я только и делал, что смотрел, как Табита читает свою книгу. Ну, видимо, и такие дни бывают." timeout 60.0
        assert "В итоге я только и делал, что смотрел, как Табита читает свою книгу. Ну, видимо, и такие дни бывают."
    testcase d_0317:
        description "chapters/1/script-ch1_10.rpy:579 Эй, Кирхе, ты здесь?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Эй, Кирхе, ты здесь?" timeout 60.0
        assert "Эй, Кирхе, ты здесь?"
    testcase d_0318:
        description "chapters/1/script-ch1_10.rpy:583 О, а это мой Дорогой! Что такое? Приглашаешь"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "О, а это мой Дорогой! Что такое? Приглашаешь меня на свидание?" timeout 60.0
        assert "О, а это мой Дорогой! Что такое? Приглашаешь меня на свидание?"
    testcase d_0319:
        description "chapters/1/script-ch1_10.rpy:588 Э-э, не совсем, но что-то вроде того. Я поду"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Э-э, не совсем, но что-то вроде того. Я подумал, может, вместе в город сходим." timeout 60.0
        assert "Э-э, не совсем, но что-то вроде того. Я подумал, может, вместе в город сходим."
    testcase d_0320:
        description "chapters/1/script-ch1_10.rpy:592 Ох, какой же ты нерешительный, Дорогой, но м"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Ох, какой же ты нерешительный, Дорогой, но мне это даже нравится. Хорошо! Давай прямо сейчас!" timeout 60.0
        assert "Ох, какой же ты нерешительный, Дорогой, но мне это даже нравится. Хорошо! Давай прямо сейчас!"
    testcase d_0321:
        description "chapters/1/script-ch1_10.rpy:596 А, подожди! Не тяни меня так сильно…"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "А, подожди! Не тяни меня так сильно…" timeout 60.0
        assert "А, подожди! Не тяни меня так сильно…"
    testcase d_0322:
        description "chapters/1/script-ch1_10.rpy:602 Так, куда же нам пойти?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Так, куда же нам пойти?" timeout 60.0
        assert "Так, куда же нам пойти?"
    testcase d_0323:
        description "chapters/1/script-ch1_10.rpy:605 Куда скажешь… Просто я до сих пор не очень х"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Куда скажешь… Просто я до сих пор не очень хорошо знаю магазины в городе." timeout 60.0
        assert "Куда скажешь… Просто я до сих пор не очень хорошо знаю магазины в городе."
    testcase d_0324:
        description "chapters/1/script-ch1_10.rpy:608 О, правда?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "О, правда?" timeout 60.0
        assert "О, правда?"
    testcase d_0325:
        description "chapters/1/script-ch1_10.rpy:611 Ага. Я разве что хожу в город вместе с Луизо"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Ага. Я разве что хожу в город вместе с Луизой, когда она отправляется за покупками в выходные." timeout 60.0
        assert "Ага. Я разве что хожу в город вместе с Луизой, когда она отправляется за покупками в выходные."
    testcase d_0326:
        description "chapters/1/script-ch1_10.rpy:614 Ох, бедняжка. Тогда, пожалуй, сегодня я сама"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Ох, бедняжка. Тогда, пожалуй, сегодня я сама покажу тебе город." timeout 60.0
        assert "Ох, бедняжка. Тогда, пожалуй, сегодня я сама покажу тебе город."
    testcase d_0327:
        description "chapters/1/script-ch1_10.rpy:617 Эй, девушка, какая красавица. Как насчёт тог"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Эй, девушка, какая красавица. Как насчёт того, чтобы нам с тобой зайти вон в ту чайную…" timeout 60.0
        assert "Эй, девушка, какая красавица. Как насчёт того, чтобы нам с тобой зайти вон в ту чайную…"
    testcase d_0328:
        description "chapters/1/script-ch1_10.rpy:620 Жаль. Сегодня я не одна. Может, в другой раз"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Жаль. Сегодня я не одна. Может, в другой раз." timeout 60.0
        assert "Жаль. Сегодня я не одна. Может, в другой раз."
    testcase d_0329:
        description "chapters/1/script-ch1_10.rpy:623 Э… А, подожди…"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Э… А, подожди…" timeout 60.0
        assert "Э… А, подожди…"
    testcase d_0330:
        description "chapters/1/script-ch1_10.rpy:626 Пойдём."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Пойдём." timeout 60.0
        assert "Пойдём."
    testcase d_0331:
        description "chapters/1/script-ch1_10.rpy:629 А, ага."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "А, ага." timeout 60.0
        assert "А, ага."
    testcase d_0332:
        description "chapters/1/script-ch1_10.rpy:635 Смотри, у уличных торговцев здесь довольно х"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Смотри, у уличных торговцев здесь довольно хорошие украшения." timeout 60.0
        assert "Смотри, у уличных торговцев здесь довольно хорошие украшения."
    testcase d_0333:
        description "chapters/1/script-ch1_10.rpy:638 Ого."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Ого." timeout 60.0
        assert "Ого."
    testcase d_0334:
        description "chapters/1/script-ch1_10.rpy:640 Неудивительно, что они и стоят недёшево… Мне"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Неудивительно, что они и стоят недёшево… Мне такое не по карману." timeout 60.0
        assert "Неудивительно, что они и стоят недёшево… Мне такое не по карману."
    testcase d_0335:
        description "chapters/1/script-ch1_10.rpy:643 Ох, юная леди. Моё кольцо шепчет, что хочет "
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Ох, юная леди. Моё кольцо шепчет, что хочет быть с тобой." timeout 60.0
        assert "Ох, юная леди. Моё кольцо шепчет, что хочет быть с тобой."
    testcase d_0336:
        description "chapters/1/script-ch1_10.rpy:646 Ох, какая честь. Может быть, когда мы встрет"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Ох, какая честь. Может быть, когда мы встретимся снова, нам удастся побыть вместе." timeout 60.0
        assert "Ох, какая честь. Может быть, когда мы встретимся снова, нам удастся побыть вместе."
    testcase d_0337:
        description "chapters/1/script-ch1_10.rpy:649 Ах, как же вы холодны…"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Ах, как же вы холодны…" timeout 60.0
        assert "Ах, как же вы холодны…"
    testcase d_0338:
        description "chapters/1/script-ch1_10.rpy:652 Пойдём."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Пойдём." timeout 60.0
        assert "Пойдём."
    testcase d_0339:
        description "chapters/1/script-ch1_10.rpy:656 А, ага."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "А, ага." timeout 60.0
        assert "А, ага."
    testcase d_0340:
        description "chapters/1/script-ch1_10.rpy:662 Вон там таверна. В здешних заведениях днём п"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Вон там таверна. В здешних заведениях днём подают обычные напитки. Есть довольно приятные места." timeout 60.0
        assert "Вон там таверна. В здешних заведениях днём подают обычные напитки. Есть довольно приятные места."
    testcase d_0341:
        description "chapters/1/script-ch1_10.rpy:665 Ага. То есть вроде кафе?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Ага. То есть вроде кафе?" timeout 60.0
        assert "Ага. То есть вроде кафе?"
    testcase d_0342:
        description "chapters/1/script-ch1_10.rpy:668 Эй, красавица. Как насчёт пропустить со мной"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Эй, красавица. Как насчёт пропустить со мной стаканчик вон там? Я угощаю, милая." timeout 60.0
        assert "Эй, красавица. Как насчёт пропустить со мной стаканчик вон там? Я угощаю, милая."
    testcase d_0343:
        description "chapters/1/script-ch1_10.rpy:671 О, спасибо. Но пока солнце ещё высоко, я ста"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "О, спасибо. Но пока солнце ещё высоко, я стараюсь не пить. Ну, до встречи." timeout 60.0
        assert "О, спасибо. Но пока солнце ещё высоко, я стараюсь не пить. Ну, до встречи."
    testcase d_0344:
        description "chapters/1/script-ch1_10.rpy:674 Э-эй…"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Э-эй…" timeout 60.0
        assert "Э-эй…"
    testcase d_0345:
        description "chapters/1/script-ch1_10.rpy:677 Пойдём."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Пойдём." timeout 60.0
        assert "Пойдём."
    testcase d_0346:
        description "chapters/1/script-ch1_10.rpy:681 А, ага."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "А, ага." timeout 60.0
        assert "А, ага."
    testcase d_0347:
        description "chapters/1/script-ch1_10.rpy:687 Вроде ничего нового, но Кирхе, ты и правда п"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Вроде ничего нового, но Кирхе, ты и правда популярна." timeout 60.0
        assert "Вроде ничего нового, но Кирхе, ты и правда популярна."
    testcase d_0348:
        description "chapters/1/script-ch1_10.rpy:690 Хи-хи, буду считать это комплиментом."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Хи-хи, буду считать это комплиментом." timeout 60.0
        assert "Хи-хи, буду считать это комплиментом."
    testcase d_0349:
        description "chapters/1/script-ch1_10.rpy:693 Я хотел кое о чём спросить…"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Я хотел кое о чём спросить…" timeout 60.0
        assert "Я хотел кое о чём спросить…"
    testcase d_0350:
        description "chapters/1/script-ch1_10.rpy:698 Кирхе, какие мужчины тебе нравятся?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Кирхе, какие мужчины тебе нравятся?" timeout 60.0
        assert "Кирхе, какие мужчины тебе нравятся?"
    testcase d_0351:
        description "chapters/1/script-ch1_10.rpy:702 О, Дорогой. Ты наконец решил за мной приудар"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "О, Дорогой. Ты наконец решил за мной приударить?" timeout 60.0
        assert "О, Дорогой. Ты наконец решил за мной приударить?"
    testcase d_0352:
        description "chapters/1/script-ch1_10.rpy:706 Н-нет, ничего такого… Просто мне стало интер"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Н-нет, ничего такого… Просто мне стало интересно." timeout 60.0
        assert "Н-нет, ничего такого… Просто мне стало интересно."
    testcase d_0353:
        description "chapters/1/script-ch1_10.rpy:710 Ох, жаль. Но, пожалуй, всё-таки расскажу теб"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Ох, жаль. Но, пожалуй, всё-таки расскажу тебе." timeout 60.0
        assert "Ох, жаль. Но, пожалуй, всё-таки расскажу тебе."
    testcase d_0354:
        description "chapters/1/script-ch1_10.rpy:714 Не то чтобы у меня был какой-то определённый"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Не то чтобы у меня был какой-то определённый типаж… Но если назвать, то что-то одно." timeout 60.0
        assert "Не то чтобы у меня был какой-то определённый типаж… Но если назвать, то что-то одно."
    testcase d_0355:
        description "chapters/1/script-ch1_10.rpy:718 Одно? Что именно?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Одно? Что именно?" timeout 60.0
        assert "Одно? Что именно?"
    testcase d_0356:
        description "chapters/1/script-ch1_10.rpy:722 Мужчина, который сможет заставить меня в нег"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Мужчина, который сможет заставить меня в него влюбиться. Всё, что меньше этого, меня не интересует." timeout 60.0
        assert "Мужчина, который сможет заставить меня в него влюбиться. Всё, что меньше этого, меня не интересует."
    testcase d_0357:
        description "chapters/1/script-ch1_10.rpy:725 П-понятно."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "П-понятно." timeout 60.0
        assert "П-понятно."
    testcase d_0358:
        description "chapters/1/script-ch1_10.rpy:731 Что ты обо мне думаешь?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Что ты обо мне думаешь?" timeout 60.0
        assert "Что ты обо мне думаешь?"
    testcase d_0359:
        description "chapters/1/script-ch1_10.rpy:735 О, тебе интересно?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "О, тебе интересно?" timeout 60.0
        assert "О, тебе интересно?"
    testcase d_0360:
        description "chapters/1/script-ch1_10.rpy:740 Хм-м, наверное."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Хм-м, наверное." timeout 60.0
        assert "Хм-м, наверное."
    testcase d_0361:
        description "chapters/1/script-ch1_10.rpy:744 Ну, ты мне нравишься. Очень нравишься."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Ну, ты мне нравишься. Очень нравишься." timeout 60.0
        assert "Ну, ты мне нравишься. Очень нравишься."
    testcase d_0362:
        description "chapters/1/script-ch1_10.rpy:748 Серьёзно?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Серьёзно?" timeout 60.0
        assert "Серьёзно?"
    testcase d_0363:
        description "chapters/1/script-ch1_10.rpy:752 Ох, ну какой же ты. Я всегда говорю серьёзно"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Ох, ну какой же ты. Я всегда говорю серьёзно. Конечно, всё зависит от твоих чувств, Дорогой." timeout 60.0
        assert "Ох, ну какой же ты. Я всегда говорю серьёзно. Конечно, всё зависит от твоих чувств, Дорогой."
    testcase d_0364:
        description "chapters/1/script-ch1_10.rpy:758 Кирхе, ты когда-нибудь по-настоящему влюблял"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Кирхе, ты когда-нибудь по-настоящему влюблялась в кого-нибудь?" timeout 60.0
        assert "Кирхе, ты когда-нибудь по-настоящему влюблялась в кого-нибудь?"
    testcase d_0365:
        description "chapters/1/script-ch1_10.rpy:762 Что это ещё за вопрос? Думаешь, я никогда по"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Что это ещё за вопрос? Думаешь, я никогда по-настоящему ни в кого не влюбляюсь?" timeout 60.0
        assert "Что это ещё за вопрос? Думаешь, я никогда по-настоящему ни в кого не влюбляюсь?"
    testcase d_0366:
        description "chapters/1/script-ch1_10.rpy:768 А, нет, я неудачно спросил. Извини."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "А, нет, я неудачно спросил. Извини." timeout 60.0
        assert "А, нет, я неудачно спросил. Извини."
    testcase d_0367:
        description "chapters/1/script-ch1_10.rpy:772 Когда я общаюсь с кавалером, который говорит"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Когда я общаюсь с кавалером, который говорит, что любит меня, я всегда отношусь к этому серьёзно." timeout 60.0
        assert "Когда я общаюсь с кавалером, который говорит, что любит меня, я всегда отношусь к этому серьёзно."
    testcase d_0368:
        description "chapters/1/script-ch1_10.rpy:776 Но некоторых ты всё-таки игнорируешь и отшив"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Но некоторых ты всё-таки игнорируешь и отшиваешь, как тех парней раньше." timeout 60.0
        assert "Но некоторых ты всё-таки игнорируешь и отшиваешь, как тех парней раньше."
    testcase d_0369:
        description "chapters/1/script-ch1_10.rpy:779 Конечно. Если это не тот мужчина, в которого"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Конечно. Если это не тот мужчина, в которого я могла бы влюбиться, то с самого начала у него не было никаких шансов." timeout 60.0
        assert "Конечно. Если это не тот мужчина, в которого я могла бы влюбиться, то с самого начала у него не было никаких шансов."
    testcase d_0370:
        description "chapters/1/script-ch1_10.rpy:782 Вот как это работает?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Вот как это работает?" timeout 60.0
        assert "Вот как это работает?"
    testcase d_0371:
        description "chapters/1/script-ch1_10.rpy:785 Именно так."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Именно так." timeout 60.0
        assert "Именно так."
    testcase d_0372:
        description "chapters/1/script-ch1_10.rpy:791 Ладно, давай теперь заглянем вон в тот магаз"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "Ладно, давай теперь заглянем вон в тот магазин. Там есть довольно неплохой магазин одежды." timeout 60.0
        assert "Ладно, давай теперь заглянем вон в тот магазин. Там есть довольно неплохой магазин одежды."
    testcase d_0373:
        description "chapters/1/script-ch1_10.rpy:795 А, Кирхе. Подожди меня."
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "А, Кирхе. Подожди меня." timeout 60.0
        assert "А, Кирхе. Подожди меня."
    testcase d_0374:
        description "chapters/1/script-ch1_10.rpy:803 Да, пожалуй, стоит пригласить Харуну…"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Да, пожалуй, стоит пригласить Харуну…" timeout 60.0
        assert "Да, пожалуй, стоит пригласить Харуну…"
    testcase d_0375:
        description "chapters/1/script-ch1_10.rpy:806 Хотя днём вокруг слишком много людей, так чт"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Хотя днём вокруг слишком много людей, так что, наверное, нам не стоит выходить." timeout 60.0
        assert "Хотя днём вокруг слишком много людей, так что, наверное, нам не стоит выходить."
    testcase d_0376:
        description "chapters/1/script-ch1_10.rpy:810 Эй, Сайто! Чего ты там задумался? Ты ведь ещ"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Эй, Сайто! Чего ты там задумался? Ты ведь ещё не закончил убирать комнату, да?" timeout 60.0
        assert "Эй, Сайто! Чего ты там задумался? Ты ведь ещё не закончил убирать комнату, да?"
    testcase d_0377:
        description "chapters/1/script-ch1_10.rpy:814 Что?! Но мне ещё надо кое-куда…"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Что?! Но мне ещё надо кое-куда…" timeout 60.0
        assert "Что?! Но мне ещё надо кое-куда…"
    testcase d_0378:
        description "chapters/1/script-ch1_10.rpy:817 Хватит препираться и живо сюда!"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Хватит препираться и живо сюда!" timeout 60.0
        assert "Хватит препираться и живо сюда!"
    testcase d_0379:
        description "chapters/1/script-ch1_10.rpy:820 Чегооо?! Подожди, эй!"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Чегооо?! Подожди, эй!" timeout 60.0
        assert "Чегооо?! Подожди, эй!"
    testcase d_0380:
        description "chapters/1/script-ch1_10.rpy:826 Фух, фух, фух… Ну и досталось же мне."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Фух, фух, фух… Ну и досталось же мне." timeout 60.0
        assert "Фух, фух, фух… Ну и досталось же мне."
    testcase d_0381:
        description "chapters/1/script-ch1_10.rpy:829 Могла бы Луиза хотя бы в выходной не заставл"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Могла бы Луиза хотя бы в выходной не заставлять меня так вкалывать." timeout 60.0
        assert "Могла бы Луиза хотя бы в выходной не заставлять меня так вкалывать."
    testcase d_0382:
        description "chapters/1/script-ch1_10.rpy:832 А, Харуна."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "А, Харуна." timeout 60.0
        assert "А, Харуна."
    testcase d_0383:
        description "chapters/1/script-ch1_10.rpy:836 Фух…"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Фух…" timeout 60.0
        assert "Фух…"
    testcase d_0384:
        description "chapters/1/script-ch1_10.rpy:839 Так вот где ты была."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Так вот где ты была." timeout 60.0
        assert "Так вот где ты была."
    testcase d_0385:
        description "chapters/1/script-ch1_10.rpy:843 А… Хирага-кун."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "А… Хирага-кун." timeout 60.0
        assert "А… Хирага-кун."
    testcase d_0386:
        description "chapters/1/script-ch1_10.rpy:848 Если ты будешь здесь, тебя заметят ученики А"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Если ты будешь здесь, тебя заметят ученики Академии. Давай скорее вернёмся в комнату." timeout 60.0
        assert "Если ты будешь здесь, тебя заметят ученики Академии. Давай скорее вернёмся в комнату."
    testcase d_0387:
        description "chapters/1/script-ch1_10.rpy:851 К тому же ты ещё не до конца поправилась, да"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "К тому же ты ещё не до конца поправилась, да? Простудишься." timeout 60.0
        assert "К тому же ты ещё не до конца поправилась, да? Простудишься."
    testcase d_0388:
        description "chapters/1/script-ch1_10.rpy:855 Слушай, Хирага-кун."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Слушай, Хирага-кун." timeout 60.0
        assert "Слушай, Хирага-кун."
    testcase d_0389:
        description "chapters/1/script-ch1_10.rpy:858 М-м?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "М-м?" timeout 60.0
        assert "М-м?"
    testcase d_0390:
        description "chapters/1/script-ch1_10.rpy:861 Ты знаешь, чем я занималась?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Ты знаешь, чем я занималась?" timeout 60.0
        assert "Ты знаешь, чем я занималась?"
    testcase d_0391:
        description "chapters/1/script-ch1_10.rpy:864 Это…"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Это…" timeout 60.0
        assert "Это…"
    testcase d_0392:
        description "chapters/1/script-ch1_10.rpy:869 Ты гуляла на улице… наверное?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Ты гуляла на улице… наверное?" timeout 60.0
        assert "Ты гуляла на улице… наверное?"
    testcase d_0393:
        description "chapters/1/script-ch1_10.rpy:872 Да… Не совсем ошибся…"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Да… Не совсем ошибся…" timeout 60.0
        assert "Да… Не совсем ошибся…"
    testcase d_0394:
        description "chapters/1/script-ch1_10.rpy:877 Знаешь, я смотрела на небо."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Знаешь, я смотрела на небо." timeout 60.0
        assert "Знаешь, я смотрела на небо."
    testcase d_0395:
        description "chapters/1/script-ch1_10.rpy:881 На небо?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "На небо?" timeout 60.0
        assert "На небо?"
    testcase d_0396:
        description "chapters/1/script-ch1_10.rpy:885 Не знаю."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Не знаю." timeout 60.0
        assert "Не знаю."
    testcase d_0397:
        description "chapters/1/script-ch1_10.rpy:890 Понятно, не знаешь."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Понятно, не знаешь." timeout 60.0
        assert "Понятно, не знаешь."
    testcase d_0398:
        description "chapters/1/script-ch1_10.rpy:895 Знаешь, я смотрела на небо."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Знаешь, я смотрела на небо." timeout 60.0
        assert "Знаешь, я смотрела на небо."
    testcase d_0399:
        description "chapters/1/script-ch1_10.rpy:899 На небо?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "На небо?" timeout 60.0
        assert "На небо?"
    testcase d_0400:
        description "chapters/1/script-ch1_10.rpy:903 Да. Я смотрела на луну в ночном небе."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Да. Я смотрела на луну в ночном небе." timeout 60.0
        assert "Да. Я смотрела на луну в ночном небе."
    testcase d_0401:
        description "chapters/1/script-ch1_10.rpy:907 Ты смотрела на ночное небо."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Ты смотрела на ночное небо." timeout 60.0
        assert "Ты смотрела на ночное небо."
    testcase d_0402:
        description "chapters/1/script-ch1_10.rpy:911 Ничего себе, Хирага-кун, как ты догадался?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Ничего себе, Хирага-кун, как ты догадался?" timeout 60.0
        assert "Ничего себе, Хирага-кун, как ты догадался?"
    testcase d_0403:
        description "chapters/1/script-ch1_10.rpy:916 Знаю это чувство. Когда я только попал в это"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Знаю это чувство. Когда я только попал в этот мир, я тоже каждый день так делал." timeout 60.0
        assert "Знаю это чувство. Когда я только попал в этот мир, я тоже каждый день так делал."
    testcase d_0404:
        description "chapters/1/script-ch1_10.rpy:919 А-а… понятно."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "А-а… понятно." timeout 60.0
        assert "А-а… понятно."
    testcase d_0405:
        description "chapters/1/script-ch1_10.rpy:924 Слушай, Хирага-кун. В этом мире две луны."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Слушай, Хирага-кун. В этом мире две луны." timeout 60.0
        assert "Слушай, Хирага-кун. В этом мире две луны."
    testcase d_0406:
        description "chapters/1/script-ch1_10.rpy:927 …Ага. Точно."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "…Ага. Точно." timeout 60.0
        assert "…Ага. Точно."
    testcase d_0407:
        description "chapters/1/script-ch1_10.rpy:930 Когда я посмотрела на луну и поняла это, я п"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Когда я посмотрела на луну и поняла это, я подумала: {i}«Ага, это и правда не Земля. Это другой мир»{/i}." timeout 60.0
        assert "Когда я посмотрела на луну и поняла это, я подумала: {i}«Ага, это и правда не Земля. Это другой мир»{/i}."
    testcase d_0408:
        description "chapters/1/script-ch1_10.rpy:933 Ага… Я тоже подумал об этом, когда только сю"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Ага… Я тоже подумал об этом, когда только сюда попал." timeout 60.0
        assert "Ага… Я тоже подумал об этом, когда только сюда попал."
    testcase d_0409:
        description "chapters/1/script-ch1_10.rpy:936 Вот как…"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0410:
        description "chapters/1/script-ch1_10.rpy:940 Ну, думаю, уже хватит, да?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Ну, думаю, уже хватит, да?" timeout 60.0
        assert "Ну, думаю, уже хватит, да?"
    testcase d_0411:
        description "chapters/1/script-ch1_10.rpy:943 Луиза и Сиеста тоже будут переживать, так чт"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Луиза и Сиеста тоже будут переживать, так что давай вернёмся в комнату." timeout 60.0
        assert "Луиза и Сиеста тоже будут переживать, так что давай вернёмся в комнату."
    testcase d_0412:
        description "chapters/1/script-ch1_10.rpy:947 Ага. Ты прав."
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "Ага. Ты прав." timeout 60.0
        assert "Ага. Ты прав."
    testcase d_0413:
        description "chapters/1/script-ch1_2.rpy:7 В итоге Сиеста любезно согласилась приютить "
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "В итоге Сиеста любезно согласилась приютить привезённую нами девушку у себя в комнате." timeout 60.0
        assert "В итоге Сиеста любезно согласилась приютить привезённую нами девушку у себя в комнате."
    testcase d_0414:
        description "chapters/1/script-ch1_2.rpy:8 Поскольку обратиться к врачу было невозможно"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Поскольку обратиться к врачу было невозможно, мы решили доверить её осмотр Монморанси." timeout 60.0
        assert "Поскольку обратиться к врачу было невозможно, мы решили доверить её осмотр Монморанси."
    testcase d_0415:
        description "chapters/1/script-ch1_2.rpy:14 Эй, ну как? У неё есть где-нибудь травмы? Мо"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Эй, ну как? У неё есть где-нибудь травмы? Может, какая-то болезнь? Ведь ничего серьёзного, да?" timeout 60.0
        assert "Эй, ну как? У неё есть где-нибудь травмы? Может, какая-то болезнь? Ведь ничего серьёзного, да?"
    testcase d_0416:
        description "chapters/1/script-ch1_2.rpy:17 Сайто, успокойся. Я бегло осмотрела её — ник"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Сайто, успокойся. Я бегло осмотрела её — никаких особых отклонений нет. Думаю, она просто сильно устала." timeout 60.0
        assert "Сайто, успокойся. Я бегло осмотрела её — никаких особых отклонений нет. Думаю, она просто сильно устала."
    testcase d_0417:
        description "chapters/1/script-ch1_2.rpy:20 Может, просто оставим её спать вот так?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Может, просто оставим её спать вот так?" timeout 60.0
        assert "Может, просто оставим её спать вот так?"
    testcase d_0418:
        description "chapters/1/script-ch1_2.rpy:23 Понятно… Ну и хорошо. Спасибо, Монмон."
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Понятно… Ну и хорошо. Спасибо, Монмон." timeout 60.0
        assert "Понятно… Ну и хорошо. Спасибо, Монмон."
    testcase d_0419:
        description "chapters/1/script-ch1_2.rpy:27 Мое имя — Монморанси! Я же говорила, не смей"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Мое имя — Монморанси! Я же говорила, не смей придумывать мне дурацкие сокращения!" timeout 60.0
        assert "Мое имя — Монморанси! Я же говорила, не смей придумывать мне дурацкие сокращения!"
    testcase d_0420:
        description "chapters/1/script-ch1_2.rpy:32 Я зову её Монмон, но, похоже, ей такое обращ"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Я зову её Монмон, но, похоже, ей такое обращение совсем не по душе." timeout 60.0
        assert "Я зову её Монмон, но, похоже, ей такое обращение совсем не по душе."
    testcase d_0421:
        description "chapters/1/script-ch1_2.rpy:37 А, да. Но всё равно, правда, спасибо."
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "А, да. Но всё равно, правда, спасибо." timeout 60.0
        assert "А, да. Но всё равно, правда, спасибо."
    testcase d_0422:
        description "chapters/1/script-ch1_2.rpy:40 Пожалуйста. Я, конечно, не обязана была брат"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Пожалуйста. Я, конечно, не обязана была брать это на себя, но бросить больного человека я просто не могу." timeout 60.0
        assert "Пожалуйста. Я, конечно, не обязана была брать это на себя, но бросить больного человека я просто не могу."
    testcase d_0423:
        description "chapters/1/script-ch1_2.rpy:44 Кстати, Сиеста, прости, что мы так внезапно "
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Кстати, Сиеста, прости, что мы так внезапно притащили больного прямо в комнату." timeout 60.0
        assert "Кстати, Сиеста, прости, что мы так внезапно притащили больного прямо в комнату."
    testcase d_0424:
        description "chapters/1/script-ch1_2.rpy:49 Ах, что вы, всё в порядке. Не беспокойтесь о"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Ах, что вы, всё в порядке. Не беспокойтесь об этом, мадемуазель Вальер. Ведь это же ради того, чтобы помочь человеку в беде." timeout 60.0
        assert "Ах, что вы, всё в порядке. Не беспокойтесь об этом, мадемуазель Вальер. Ведь это же ради того, чтобы помочь человеку в беде."
    testcase d_0425:
        description "chapters/1/script-ch1_2.rpy:53 Сиеста — горничная, прислуживающая в этой ак"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Сиеста — горничная, прислуживающая в этой академии. Она чувствует ко мне особую близость, ведь мы с ней оба простолюдины." timeout 60.0
        assert "Сиеста — горничная, прислуживающая в этой академии. Она чувствует ко мне особую близость, ведь мы с ней оба простолюдины."
    testcase d_0426:
        description "chapters/1/script-ch1_2.rpy:54 Она такая добрая и прекрасно готовит… Вот бы"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Она такая добрая и прекрасно готовит… Вот бы моей госпоже взять с неё пример, хоть чуточку." timeout 60.0
        assert "Она такая добрая и прекрасно готовит… Вот бы моей госпоже взять с неё пример, хоть чуточку."
    testcase d_0427:
        description "chapters/1/script-ch1_2.rpy:60 К тому же… это же просьба Сайто."
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "К тому же… это же просьба Сайто." timeout 60.0
        assert "К тому же… это же просьба Сайто."
    testcase d_0428:
        description "chapters/1/script-ch1_2.rpy:64 …Вот как."
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "…Вот как." timeout 60.0
        assert "…Вот как."
    testcase d_0429:
        description "chapters/1/script-ch1_2.rpy:68 Но эта девушка… Я не припомню, чтобы видела "
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Но эта девушка… Я не припомню, чтобы видела её в академии. И где это вы подобрали эту простолюдинку?" timeout 60.0
        assert "Но эта девушка… Я не припомню, чтобы видела её в академии. И где это вы подобрали эту простолюдинку?"
    testcase d_0430:
        description "chapters/1/script-ch1_2.rpy:72 Э?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0431:
        description "chapters/1/script-ch1_2.rpy:76 И нечего мне тут «э»кать. Я всё-таки помню в"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "И нечего мне тут «э»кать. Я всё-таки помню в лицо почти всех простолюдинов, что работают в академии." timeout 60.0
        assert "И нечего мне тут «э»кать. Я всё-таки помню в лицо почти всех простолюдинов, что работают в академии."
    testcase d_0432:
        description "chapters/1/script-ch1_2.rpy:78 Эй… Сайто. Откуда ты её вообще притащил?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Эй… Сайто. Откуда ты её вообще притащил?" timeout 60.0
        assert "Эй… Сайто. Откуда ты её вообще притащил?"
    testcase d_0433:
        description "chapters/1/script-ch1_2.rpy:82 Э, это…"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Э, это…" timeout 60.0
        assert "Э, это…"
    testcase d_0434:
        description "chapters/1/script-ch1_2.rpy:89 Э-э… Луиза, как там всё было?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Э-э… Луиза, как там всё было?" timeout 60.0
        assert "Э-э… Луиза, как там всё было?"
    testcase d_0435:
        description "chapters/1/script-ch1_2.rpy:93 Эм, т-точно! Я встретила её сегодня, когда в"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Эм, т-точно! Я встретила её сегодня, когда выходила в город. И оказалось, что эта простолюдинка из моего родного города!" timeout 60.0
        assert "Эм, т-точно! Я встретила её сегодня, когда выходила в город. И оказалось, что эта простолюдинка из моего родного города!"
    testcase d_0436:
        description "chapters/1/script-ch1_2.rpy:99 Она сказала, что по дороге у неё украли коше"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Она сказала, что по дороге у неё украли кошелёк и ей некуда идти, так что я решила приютить её на время." timeout 60.0
        assert "Она сказала, что по дороге у неё украли кошелёк и ей некуда идти, так что я решила приютить её на время."
    testcase d_0437:
        description "chapters/1/script-ch1_2.rpy:104 Хм… Что ж, она и вправду выглядит ужасно уст"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Хм… Что ж, она и вправду выглядит ужасно уставшей. Если так, то ничего не поделаешь." timeout 60.0
        assert "Хм… Что ж, она и вправду выглядит ужасно уставшей. Если так, то ничего не поделаешь."
    testcase d_0438:
        description "chapters/1/script-ch1_2.rpy:106 Луиза, умничка!"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Луиза, умничка!" timeout 60.0
        assert "Луиза, умничка!"
    testcase d_0439:
        description "chapters/1/script-ch1_2.rpy:111 Э-э, э-э, т-точно! Я увидел её в городе, и, "
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Э-э, э-э, т-точно! Я увидел её в городе, и, похоже, у неё там были какие-то трудности, вот я и привёл её с собой!" timeout 60.0
        assert "Э-э, э-э, т-точно! Я увидел её в городе, и, похоже, у неё там были какие-то трудности, вот я и привёл её с собой!"
    testcase d_0440:
        description "chapters/1/script-ch1_2.rpy:117 Правда? Но приводить простолюдина так внезап"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Правда? Но приводить простолюдина так внезапно — это очень невоспитанно, знаешь ли." timeout 60.0
        assert "Правда? Но приводить простолюдина так внезапно — это очень невоспитанно, знаешь ли."
    testcase d_0441:
        description "chapters/1/script-ch1_2.rpy:121 Ха-ха-ха. Я ведь плохой мальчик…"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Ха-ха-ха. Я ведь плохой мальчик…" timeout 60.0
        assert "Ха-ха-ха. Я ведь плохой мальчик…"
    testcase d_0442:
        description "chapters/1/script-ch1_2.rpy:125 …Ну, так и быть, окажу тебе услугу и оставлю"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "…Ну, так и быть, окажу тебе услугу и оставлю всё как есть." timeout 60.0
        assert "…Ну, так и быть, окажу тебе услугу и оставлю всё как есть."
    testcase d_0443:
        description "chapters/1/script-ch1_2.rpy:131 Э-э… Сиеста, как там всё было?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Э-э… Сиеста, как там всё было?" timeout 60.0
        assert "Э-э… Сиеста, как там всё было?"
    testcase d_0444:
        description "chapters/1/script-ch1_2.rpy:135 Э-э, д-да, точно! Это моя дальняя родственни"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Э-э, д-да, точно! Это моя дальняя родственница из деревни, откуда я родом!" timeout 60.0
        assert "Э-э, д-да, точно! Это моя дальняя родственница из деревни, откуда я родом!"
    testcase d_0445:
        description "chapters/1/script-ch1_2.rpy:140 Она сбежала из дома, так что я решила приюти"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Она сбежала из дома, так что я решила приютить её на несколько дней." timeout 60.0
        assert "Она сбежала из дома, так что я решила приютить её на несколько дней."
    testcase d_0446:
        description "chapters/1/script-ch1_2.rpy:145 Хм-м… Что ж, пожалуй, ты права. У вас и впра"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Хм-м… Что ж, пожалуй, ты права. У вас и вправду одинаковый цвет глаз и всё такое. Если она и вправду родственница, то тут ничего не поделаешь." timeout 60.0
        assert "Хм-м… Что ж, пожалуй, ты права. У вас и вправду одинаковый цвет глаз и всё такое. Если она и вправду родственница, то тут ничего не поделаешь."
    testcase d_0447:
        description "chapters/1/script-ch1_2.rpy:149 Спасибо, Сиеста!"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Спасибо, Сиеста!" timeout 60.0
        assert "Спасибо, Сиеста!"
    testcase d_0448:
        description "chapters/1/script-ch1_2.rpy:152 Пока пусть просто поспит. Вряд ли её состоян"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Пока пусть просто поспит. Вряд ли её состояние изменится, но если что-то случится — дайте мне знать." timeout 60.0
        assert "Пока пусть просто поспит. Вряд ли её состояние изменится, но если что-то случится — дайте мне знать."
    testcase d_0449:
        description "chapters/1/script-ch1_2.rpy:157 Угу. Ты мне очень помогла, Монмон."
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Угу. Ты мне очень помогла, Монмон." timeout 60.0
        assert "Угу. Ты мне очень помогла, Монмон."
    testcase d_0450:
        description "chapters/1/script-ch1_2.rpy:161 Я же говорила, я Монморанси!"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Я же говорила, я Монморанси!" timeout 60.0
        assert "Я же говорила, я Монморанси!"
    testcase d_0451:
        description "chapters/1/script-ch1_2.rpy:165 Так… у меня к тебе одна просьба."
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Так… у меня к тебе одна просьба." timeout 60.0
        assert "Так… у меня к тебе одна просьба."
    testcase d_0452:
        description "chapters/1/script-ch1_2.rpy:168 Что такое?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Что такое?" timeout 60.0
        assert "Что такое?"
    testcase d_0453:
        description "chapters/1/script-ch1_2.rpy:172 Вообще-то, мне бы хотелось, чтобы её присутс"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Вообще-то, мне бы хотелось, чтобы её присутствие держалось в секрете от остальных в академии." timeout 60.0
        assert "Вообще-то, мне бы хотелось, чтобы её присутствие держалось в секрете от остальных в академии."
    testcase d_0454:
        description "chapters/1/script-ch1_2.rpy:176 Секрет? И почему это я должна что-то тебе об"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Секрет? И почему это я должна что-то тебе обещать?!" timeout 60.0
        assert "Секрет? И почему это я должна что-то тебе обещать?!"
    testcase d_0455:
        description "chapters/1/script-ch1_2.rpy:180 Монморанси, я тоже тебя прошу… не могла бы т"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Монморанси, я тоже тебя прошу… не могла бы ты сохранить это в тайне?" timeout 60.0
        assert "Монморанси, я тоже тебя прошу… не могла бы ты сохранить это в тайне?"
    testcase d_0456:
        description "chapters/1/script-ch1_2.rpy:185 …Ну ладно, так и быть. Даю тебе слово. Ну, я"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "…Ну ладно, так и быть. Даю тебе слово. Ну, я пошла к себе." timeout 60.0
        assert "…Ну ладно, так и быть. Даю тебе слово. Ну, я пошла к себе."
    testcase d_0457:
        description "chapters/1/script-ch1_2.rpy:189 Слава богу. Сайто-сан, мадемуазель Вальер."
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Слава богу. Сайто-сан, мадемуазель Вальер." timeout 60.0
        assert "Слава богу. Сайто-сан, мадемуазель Вальер."
    testcase d_0458:
        description "chapters/1/script-ch1_2.rpy:193 Ну, по крайней мере, её жизни ничего не угро"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Ну, по крайней мере, её жизни ничего не угрожает, да? Фух, я немного выдохнул." timeout 60.0
        assert "Ну, по крайней мере, её жизни ничего не угрожает, да? Фух, я немного выдохнул."
    testcase d_0459:
        description "chapters/1/script-ch1_2.rpy:195 Но неужели она и вправду Таканаги-сан? Если "
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Но неужели она и вправду Таканаги-сан? Если это так… каким образом она попала в этот мир…" timeout 60.0
        assert "Но неужели она и вправду Таканаги-сан? Если это так… каким образом она попала в этот мир…"
    testcase d_0460:
        description "chapters/1/script-ch1_2.rpy:196 Ну, когда она очнётся, я всё выясню…"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Ну, когда она очнётся, я всё выясню…" timeout 60.0
        assert "Ну, когда она очнётся, я всё выясню…"
    testcase d_0461:
        description "chapters/1/script-ch1_2.rpy:200 Осталось только надеяться, что она очнётся… "
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Осталось только надеяться, что она очнётся… Что же теперь делать, интересно?" timeout 60.0
        assert "Осталось только надеяться, что она очнётся… Что же теперь делать, интересно?"
    testcase d_0462:
        description "chapters/1/script-ch1_2.rpy:204 Я останусь здесь и буду ухаживать за ней. А "
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Я останусь здесь и буду ухаживать за ней. А вам двоим уже пора бы отдохнуть." timeout 60.0
        assert "Я останусь здесь и буду ухаживать за ней. А вам двоим уже пора бы отдохнуть."
    testcase d_0463:
        description "chapters/1/script-ch1_2.rpy:207 Правда? Прости, Сиеста. Мне жаль, что достав"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Правда? Прости, Сиеста. Мне жаль, что доставляю тебе столько хлопот." timeout 60.0
        assert "Правда? Прости, Сиеста. Мне жаль, что доставляю тебе столько хлопот."
    testcase d_0464:
        description "chapters/1/script-ch1_2.rpy:211 Правда, из-за Сайто я доставляю тебе лишние "
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Правда, из-за Сайто я доставляю тебе лишние хлопоты, но рассчитываю на тебя." timeout 60.0
        assert "Правда, из-за Сайто я доставляю тебе лишние хлопоты, но рассчитываю на тебя."
    testcase d_0465:
        description "chapters/1/script-ch1_2.rpy:215 Да что вы, это совсем не хлопотно. Лишь бы я"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Да что вы, это совсем не хлопотно. Лишь бы я могла быть чем-то полезна Сайто-сану." timeout 60.0
        assert "Да что вы, это совсем не хлопотно. Лишь бы я могла быть чем-то полезна Сайто-сану."
    testcase d_0466:
        description "chapters/1/script-ch1_2.rpy:219 А? С-спасибо…"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "А? С-спасибо…" timeout 60.0
        assert "А? С-спасибо…"
    testcase d_0467:
        description "chapters/1/script-ch1_2.rpy:223 Ну же, Сайто! Раз Сиеста так любезно вызвала"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Ну же, Сайто! Раз Сиеста так любезно вызвалась, пошли обратно в комнату!" timeout 60.0
        assert "Ну же, Сайто! Раз Сиеста так любезно вызвалась, пошли обратно в комнату!"
    testcase d_0468:
        description "chapters/1/script-ch1_2.rpy:230 Эй, да подожди ты! Не тяни меня так сильно! "
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "Эй, да подожди ты! Не тяни меня так сильно! Ой, больно, больно! Я же сказал, что больно!" timeout 60.0
        assert "Эй, да подожди ты! Не тяни меня так сильно! Ой, больно, больно! Я же сказал, что больно!"
    testcase d_0469:
        description "chapters/1/script-ch1_3.rpy:4 Фух… Ну и денёк выдался…"
        $ qa_reset_state()
        run Jump("ch1_3")
        advance until "Фух… Ну и денёк выдался…" timeout 60.0
        assert "Фух… Ну и денёк выдался…"
    testcase d_0470:
        description "chapters/1/script-ch1_3.rpy:8 Может, сходить куда-нибудь перед сном?"
        $ qa_reset_state()
        run Jump("ch1_3")
        advance until "Может, сходить куда-нибудь перед сном?" timeout 60.0
        assert "Может, сходить куда-нибудь перед сном?"
    testcase d_0471:
        description "chapters/1/script-ch1_3.rpy:26 Да?"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Да?" timeout 60.0
        assert "Да?"
    testcase d_0472:
        description "chapters/1/script-ch1_3.rpy:29 А, Сиеста? Это я… Можно войти?"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "А, Сиеста? Это я… Можно войти?" timeout 60.0
        assert "А, Сиеста? Это я… Можно войти?"
    testcase d_0473:
        description "chapters/1/script-ch1_3.rpy:32 А, Сайто-сан? Проходите."
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "А, Сайто-сан? Проходите." timeout 60.0
        assert "А, Сайто-сан? Проходите."
    testcase d_0474:
        description "chapters/1/script-ch1_3.rpy:38 Что привело вас, Сайто-сан? Может быть, вы к"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Что привело вас, Сайто-сан? Может быть, вы какую-то вещь забыли?" timeout 60.0
        assert "Что привело вас, Сайто-сан? Может быть, вы какую-то вещь забыли?"
    testcase d_0475:
        description "chapters/1/script-ch1_3.rpy:41 Неа, просто… как-то захотелось зайти, и всё…"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Неа, просто… как-то захотелось зайти, и всё…" timeout 60.0
        assert "Неа, просто… как-то захотелось зайти, и всё…"
    testcase d_0476:
        description "chapters/1/script-ch1_3.rpy:45 Просто хотел зайти к тебе ещё раз перед сном"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Просто хотел зайти к тебе ещё раз перед сном, вот и всё. Надеюсь, я не помешал?" timeout 60.0
        assert "Просто хотел зайти к тебе ещё раз перед сном, вот и всё. Надеюсь, я не помешал?"
    testcase d_0477:
        description "chapters/1/script-ch1_3.rpy:49 Ох, что вы, помешали? Ни за что. Я… э-э… нао"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Ох, что вы, помешали? Ни за что. Я… э-э… наоборот, очень вам рада." timeout 60.0
        assert "Ох, что вы, помешали? Ни за что. Я… э-э… наоборот, очень вам рада."
    testcase d_0478:
        description "chapters/1/script-ch1_3.rpy:54 П-правда? Но прости меня. Что я так внезапно"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "П-правда? Но прости меня. Что я так внезапно притащил к тебе больного человека…" timeout 60.0
        assert "П-правда? Но прости меня. Что я так внезапно притащил к тебе больного человека…"
    testcase d_0479:
        description "chapters/1/script-ch1_3.rpy:58 Ох, что вы, это вовсе не проблема. В трудную"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Ох, что вы, это вовсе не проблема. В трудную минуту мы ведь выручаем друг друга. К тому же, меня саму беспокоит, что она всё ещё не приходит в себя." timeout 60.0
        assert "Ох, что вы, это вовсе не проблема. В трудную минуту мы ведь выручаем друг друга. К тому же, меня саму беспокоит, что она всё ещё не приходит в себя."
    testcase d_0480:
        description "chapters/1/script-ch1_3.rpy:61 Я смогу присматривать за ней только в свобод"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Я смогу присматривать за ней только в свободное от работы время, но я возьму это на себя. Так что, пожалуйста, ложитесь спать и не переживайте, Сайто-сан." timeout 60.0
        assert "Я смогу присматривать за ней только в свободное от работы время, но я возьму это на себя. Так что, пожалуйста, ложитесь спать и не переживайте, Сайто-сан."
    testcase d_0481:
        description "chapters/1/script-ch1_3.rpy:65 Понял. Сиеста, спасибо тебе."
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Понял. Сиеста, спасибо тебе." timeout 60.0
        assert "Понял. Сиеста, спасибо тебе."
    testcase d_0482:
        description "chapters/1/script-ch1_3.rpy:68 Да ну что вы… Я же уже сколько раз повторяла"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Да ну что вы… Я же уже сколько раз повторяла, пожалуйста, даже не думайте об этом, хорошо?" timeout 60.0
        assert "Да ну что вы… Я же уже сколько раз повторяла, пожалуйста, даже не думайте об этом, хорошо?"
    testcase d_0483:
        description "chapters/1/script-ch1_3.rpy:71 Ага. Просто мне очень захотелось сказать теб"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Ага. Просто мне очень захотелось сказать тебе спасибо, понимаешь?" timeout 60.0
        assert "Ага. Просто мне очень захотелось сказать тебе спасибо, понимаешь?"
    testcase d_0484:
        description "chapters/1/script-ch1_3.rpy:75 …Хи-хи."
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "…Хи-хи." timeout 60.0
        assert "…Хи-хи."
    testcase d_0485:
        description "chapters/1/script-ch1_3.rpy:79 Но… Цвет волос и кожи… У этой девушки такие "
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Но… Цвет волос и кожи… У этой девушки такие же, как у Сайто-сана и у меня, ведь так?" timeout 60.0
        assert "Но… Цвет волос и кожи… У этой девушки такие же, как у Сайто-сана и у меня, ведь так?"
    testcase d_0486:
        description "chapters/1/script-ch1_3.rpy:82 Угу…"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Угу…" timeout 60.0
        assert "Угу…"
    testcase d_0487:
        description "chapters/1/script-ch1_3.rpy:85 Это, конечно, лишь мои догадки… Но не из той"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Это, конечно, лишь мои догадки… Но не из той ли эта девушка страны, что и Сайто-сан, и мой прадедушка?" timeout 60.0
        assert "Это, конечно, лишь мои догадки… Но не из той ли эта девушка страны, что и Сайто-сан, и мой прадедушка?"
    testcase d_0488:
        description "chapters/1/script-ch1_3.rpy:88 Это…"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Это…" timeout 60.0
        assert "Это…"
    testcase d_0489:
        description "chapters/1/script-ch1_3.rpy:93 Наверное, так и есть. Но точно узнать можно "
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Наверное, так и есть. Но точно узнать можно только спросив у неё самой." timeout 60.0
        assert "Наверное, так и есть. Но точно узнать можно только спросив у неё самой."
    testcase d_0490:
        description "chapters/1/script-ch1_3.rpy:96 Вот как… Человек из той же страны, что и Сай"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Вот как… Человек из той же страны, что и Сайто-сан… Тогда, наверное, и Сайто-сану тоже интересно, да?" timeout 60.0
        assert "Вот как… Человек из той же страны, что и Сайто-сан… Тогда, наверное, и Сайто-сану тоже интересно, да?"
    testcase d_0491:
        description "chapters/1/script-ch1_3.rpy:103 Э? Н-ну, да."
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Э? Н-ну, да." timeout 60.0
        assert "Э? Н-ну, да."
    testcase d_0492:
        description "chapters/1/script-ch1_3.rpy:106 Но пока что я вообще не понимаю, что тут про"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Но пока что я вообще не понимаю, что тут происходит." timeout 60.0
        assert "Но пока что я вообще не понимаю, что тут происходит."
    testcase d_0493:
        description "chapters/1/script-ch1_3.rpy:109 Да, пожалуй."
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Да, пожалуй." timeout 60.0
        assert "Да, пожалуй."
    testcase d_0494:
        description "chapters/1/script-ch1_3.rpy:114 Думаю, это не совпадение. Вряд ли найдётся м"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Думаю, это не совпадение. Вряд ли найдётся много людей в таком же положении, как у меня." timeout 60.0
        assert "Думаю, это не совпадение. Вряд ли найдётся много людей в таком же положении, как у меня."
    testcase d_0495:
        description "chapters/1/script-ch1_3.rpy:117 Да, пожалуй."
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Да, пожалуй." timeout 60.0
        assert "Да, пожалуй."
    testcase d_0496:
        description "chapters/1/script-ch1_3.rpy:120 Кто его знает. Я и сам толком не понимаю."
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Кто его знает. Я и сам толком не понимаю." timeout 60.0
        assert "Кто его знает. Я и сам толком не понимаю."
    testcase d_0497:
        description "chapters/1/script-ch1_3.rpy:124 Вот как?"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Вот как?" timeout 60.0
        assert "Вот как?"
    testcase d_0498:
        description "chapters/1/script-ch1_3.rpy:131 Как и у Сиесты, есть вероятность, что её дед"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Как и у Сиесты, есть вероятность, что её дедушка или отец были из той же страны, что и я. Но не спросишь — не узнаешь." timeout 60.0
        assert "Как и у Сиесты, есть вероятность, что её дедушка или отец были из той же страны, что и я. Но не спросишь — не узнаешь."
    testcase d_0499:
        description "chapters/1/script-ch1_3.rpy:135 Ах, верно."
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Ах, верно." timeout 60.0
        assert "Ах, верно."
    testcase d_0500:
        description "chapters/1/script-ch1_3.rpy:139 Этот цвет волос и цвет кожи. А также одежда "
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Этот цвет волос и цвет кожи. А также одежда с родины Сайто-сана…" timeout 60.0
        assert "Этот цвет волос и цвет кожи. А также одежда с родины Сайто-сана…"
    testcase d_0501:
        description "chapters/1/script-ch1_3.rpy:143  …Слишком уж много всего совпало для простог"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until " …Слишком уж много всего совпало для простого совпадения, не находите?" timeout 60.0
        assert " …Слишком уж много всего совпало для простого совпадения, не находите?"
    testcase d_0502:
        description "chapters/1/script-ch1_3.rpy:147 Ага. Возможно. Но не хочется зря тешить себя"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Ага. Возможно. Но не хочется зря тешить себя надеждами, чтобы потом не было так обидно." timeout 60.0
        assert "Ага. Возможно. Но не хочется зря тешить себя надеждами, чтобы потом не было так обидно."
    testcase d_0503:
        description "chapters/1/script-ch1_3.rpy:150 Так я и думала… Тебе всё-таки хочется сохран"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Так я и думала… Тебе всё-таки хочется сохранить надежду, да?" timeout 60.0
        assert "Так я и думала… Тебе всё-таки хочется сохранить надежду, да?"
    testcase d_0504:
        description "chapters/1/script-ch1_3.rpy:153 Н-ну, в общем, да. Вдруг это та самая зацепк"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Н-ну, в общем, да. Вдруг это та самая зацепка, что поможет мне вернуться в свой мир." timeout 60.0
        assert "Н-ну, в общем, да. Вдруг это та самая зацепка, что поможет мне вернуться в свой мир."
    testcase d_0505:
        description "chapters/1/script-ch1_3.rpy:156 Твой изначальный мир… так вот оно что?"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Твой изначальный мир… так вот оно что?" timeout 60.0
        assert "Твой изначальный мир… так вот оно что?"
    testcase d_0506:
        description "chapters/1/script-ch1_3.rpy:161 Ох, совсем из головы вылетело. Неужели уже т"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Ох, совсем из головы вылетело. Неужели уже так поздно?" timeout 60.0
        assert "Ох, совсем из головы вылетело. Неужели уже так поздно?"
    testcase d_0507:
        description "chapters/1/script-ch1_3.rpy:165 Извини, что пришел так поздно. Ну ладно, до "
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "Извини, что пришел так поздно. Ну ладно, до завтра." timeout 60.0
        assert "Извини, что пришел так поздно. Ну ладно, до завтра."
    testcase d_0508:
        description "chapters/1/script-ch1_3.rpy:169 А, хорошо. Спокойной ночи, Сайто-сан."
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "А, хорошо. Спокойной ночи, Сайто-сан." timeout 60.0
        assert "А, хорошо. Спокойной ночи, Сайто-сан."
    testcase d_0509:
        description "chapters/1/script-ch1_3.rpy:172 А, спокойной ночи, Сиеста."
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "А, спокойной ночи, Сиеста." timeout 60.0
        assert "А, спокойной ночи, Сиеста."
    testcase d_0510:
        description "chapters/1/script-ch1_3.rpy:182 Фух, ну и ну."
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Фух, ну и ну." timeout 60.0
        assert "Фух, ну и ну."
    testcase d_0511:
        description "chapters/1/script-ch1_3.rpy:188 Никаких «ну и дела». Отдыхать будешь, когда "
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Никаких «ну и дела». Отдыхать будешь, когда закончишь работу!" timeout 60.0
        assert "Никаких «ну и дела». Отдыхать будешь, когда закончишь работу!"
    testcase d_0512:
        description "chapters/1/script-ch1_3.rpy:192 Эээ!? Ну это уже перебор, хозяюшка!?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Эээ!? Ну это уже перебор, хозяюшка!?" timeout 60.0
        assert "Эээ!? Ну это уже перебор, хозяюшка!?"
    testcase d_0513:
        description "chapters/1/script-ch1_3.rpy:195 Какая ещё хозяюшка!"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Какая ещё хозяюшка!" timeout 60.0
        assert "Какая ещё хозяюшка!"
    testcase d_0514:
        description "chapters/1/script-ch1_3.rpy:198 Одежду постирал? В комнате убрал? Покупки на"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Одежду постирал? В комнате убрал? Покупки на место убрал?" timeout 60.0
        assert "Одежду постирал? В комнате убрал? Покупки на место убрал?"
    testcase d_0515:
        description "chapters/1/script-ch1_3.rpy:202 А, блин, не вываливай всё сразу! Я же не мог"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "А, блин, не вываливай всё сразу! Я же не могу столько дел за раз переделать." timeout 60.0
        assert "А, блин, не вываливай всё сразу! Я же не могу столько дел за раз переделать."
    testcase d_0516:
        description "chapters/1/script-ch1_3.rpy:206 Тогда нечего болтать — за работу! Пока не уп"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Тогда нечего болтать — за работу! Пока не управишься, отдыха не будет!" timeout 60.0
        assert "Тогда нечего болтать — за работу! Пока не управишься, отдыха не будет!"
    testcase d_0517:
        description "chapters/1/script-ch1_3.rpy:210 Ха?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0518:
        description "chapters/1/script-ch1_3.rpy:213 Что, есть возражения!?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Что, есть возражения!?" timeout 60.0
        assert "Что, есть возражения!?"
    testcase d_0519:
        description "chapters/1/script-ch1_3.rpy:217 …Ладно-ладно."
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "…Ладно-ладно." timeout 60.0
        assert "…Ладно-ладно."
    testcase d_0520:
        description "chapters/1/script-ch1_3.rpy:221 …"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0521:
        description "chapters/1/script-ch1_3.rpy:224 …Луиза? Ты чего?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "…Луиза? Ты чего?" timeout 60.0
        assert "…Луиза? Ты чего?"
    testcase d_0522:
        description "chapters/1/script-ch1_3.rpy:227 Э-эм… эм, знаешь… Я тут подумала, не спросит"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Э-эм… эм, знаешь… Я тут подумала, не спросить ли мне тебя кое о чем?" timeout 60.0
        assert "Э-эм… эм, знаешь… Я тут подумала, не спросить ли мне тебя кое о чем?"
    testcase d_0523:
        description "chapters/1/script-ch1_3.rpy:231 Что такое?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Что такое?" timeout 60.0
        assert "Что такое?"
    testcase d_0524:
        description "chapters/1/script-ch1_3.rpy:234 Сайто… Ты хочешь вернуться назад… в свой мир"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Сайто… Ты хочешь вернуться назад… в свой мир?" timeout 60.0
        assert "Сайто… Ты хочешь вернуться назад… в свой мир?"
    testcase d_0525:
        description "chapters/1/script-ch1_3.rpy:237 Э…?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Э…?" timeout 60.0
        assert "Э…?"
    testcase d_0526:
        description "chapters/1/script-ch1_3.rpy:243 Эх, хочу домой. Не знаю, когда это случится,"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Эх, хочу домой. Не знаю, когда это случится, но я обязательно вернусь. Это моя главная цель сейчас." timeout 60.0
        assert "Эх, хочу домой. Не знаю, когда это случится, но я обязательно вернусь. Это моя главная цель сейчас."
    testcase d_0527:
        description "chapters/1/script-ch1_3.rpy:250 Что в этом не так?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Что в этом не так?" timeout 60.0
        assert "Что в этом не так?"
    testcase d_0528:
        description "chapters/1/script-ch1_3.rpy:253 Ничего!"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Ничего!" timeout 60.0
        assert "Ничего!"
    testcase d_0529:
        description "chapters/1/script-ch1_3.rpy:258 Я уже забыл про свой прежний мир. Теперь это"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Я уже забыл про свой прежний мир. Теперь это место стало моим домом." timeout 60.0
        assert "Я уже забыл про свой прежний мир. Теперь это место стало моим домом."
    testcase d_0530:
        description "chapters/1/script-ch1_3.rpy:262 …Лжец."
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "…Лжец." timeout 60.0
        assert "…Лжец."
    testcase d_0531:
        description "chapters/1/script-ch1_3.rpy:268 Эй, ну что такое? Я уж подумал, ты о чем-то "
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Эй, ну что такое? Я уж подумал, ты о чем-то спросить собралась, так нет — лжецом обзываешь." timeout 60.0
        assert "Эй, ну что такое? Я уж подумал, ты о чем-то спросить собралась, так нет — лжецом обзываешь."
    testcase d_0532:
        description "chapters/1/script-ch1_3.rpy:271 То, что ты не хочешь возвращаться в свой мир"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "То, что ты не хочешь возвращаться в свой мир — это, безусловно, ложь." timeout 60.0
        assert "То, что ты не хочешь возвращаться в свой мир — это, безусловно, ложь."
    testcase d_0533:
        description "chapters/1/script-ch1_3.rpy:274 …Это… ну…"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "…Это… ну…" timeout 60.0
        assert "…Это… ну…"
    testcase d_0534:
        description "chapters/1/script-ch1_3.rpy:277 Не надо говорить такую очевидную ложь. Ты же"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Не надо говорить такую очевидную ложь. Ты же понимаешь, какое это неуважение?" timeout 60.0
        assert "Не надо говорить такую очевидную ложь. Ты же понимаешь, какое это неуважение?"
    testcase d_0535:
        description "chapters/1/script-ch1_3.rpy:281 …Прости."
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "…Прости." timeout 60.0
        assert "…Прости."
    testcase d_0536:
        description "chapters/1/script-ch1_3.rpy:285 Ну, довольно."
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Ну, довольно." timeout 60.0
        assert "Ну, довольно."
    testcase d_0537:
        description "chapters/1/script-ch1_3.rpy:289 Я сейчас и сам толком не понимаю. Конечно, м"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Я сейчас и сам толком не понимаю. Конечно, мне хочется вернуться, но…" timeout 60.0
        assert "Я сейчас и сам толком не понимаю. Конечно, мне хочется вернуться, но…"
    testcase d_0538:
        description "chapters/1/script-ch1_3.rpy:292 Но?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Но?" timeout 60.0
        assert "Но?"
    testcase d_0539:
        description "chapters/1/script-ch1_3.rpy:296 Видимо, я уже выполнил всё, что должен был с"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Видимо, я уже выполнил всё, что должен был сделать в этом мире." timeout 60.0
        assert "Видимо, я уже выполнил всё, что должен был сделать в этом мире."
    testcase d_0540:
        description "chapters/1/script-ch1_3.rpy:300 И, честно говоря, я не знаю, правильным ли б"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "И, честно говоря, я не знаю, правильным ли будет отказаться от всего, что тут есть и вернуться домой." timeout 60.0
        assert "И, честно говоря, я не знаю, правильным ли будет отказаться от всего, что тут есть и вернуться домой."
    testcase d_0541:
        description "chapters/1/script-ch1_3.rpy:304 Хм-м…"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Хм-м…" timeout 60.0
        assert "Хм-м…"
    testcase d_0542:
        description "chapters/1/script-ch1_3.rpy:312 Ну, тогда за работу. Ты ещё не закончил свои"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Ну, тогда за работу. Ты ещё не закончил свои дела, так что давай, начинай побыстрее!" timeout 60.0
        assert "Ну, тогда за работу. Ты ещё не закончил свои дела, так что давай, начинай побыстрее!"
    testcase d_0543:
        description "chapters/1/script-ch1_3.rpy:316 Ч-что?! Тогда не лезь ко мне с разговорами!"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Ч-что?! Тогда не лезь ко мне с разговорами!" timeout 60.0
        assert "Ч-что?! Тогда не лезь ко мне с разговорами!"
    testcase d_0544:
        description "chapters/1/script-ch1_3.rpy:320 Да заткнись уже! Быстрее за работу!"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Да заткнись уже! Быстрее за работу!" timeout 60.0
        assert "Да заткнись уже! Быстрее за работу!"
    testcase d_0545:
        description "chapters/1/script-ch1_3.rpy:324 Да-да."
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "Да-да." timeout 60.0
        assert "Да-да."
    testcase d_0546:
        description "chapters/1/script-ch1_3.rpy:333 О? Что ты тут делаешь?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "О? Что ты тут делаешь?" timeout 60.0
        assert "О? Что ты тут делаешь?"
    testcase d_0547:
        description "chapters/1/script-ch1_3.rpy:337 А? Монмо… ранси."
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "А? Монмо… ранси." timeout 60.0
        assert "А? Монмо… ранси."
    testcase d_0548:
        description "chapters/1/script-ch1_3.rpy:341 Меня эта неловкая пауза немного смущает, но…"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Меня эта неловкая пауза немного смущает, но… ладно. Что ты делаешь в такое время? Луиза снова поднимет шум." timeout 60.0
        assert "Меня эта неловкая пауза немного смущает, но… ладно. Что ты делаешь в такое время? Луиза снова поднимет шум."
    testcase d_0549:
        description "chapters/1/script-ch1_3.rpy:344 Хм, ну, просто решил немного прогуляться, во"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Хм, ну, просто решил немного прогуляться, вот и всё." timeout 60.0
        assert "Хм, ну, просто решил немного прогуляться, вот и всё."
    testcase d_0550:
        description "chapters/1/script-ch1_3.rpy:348 Хм-м…"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Хм-м…" timeout 60.0
        assert "Хм-м…"
    testcase d_0551:
        description "chapters/1/script-ch1_3.rpy:352 Впрочем, ещё раз огромное спасибо за недавне"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Впрочем, ещё раз огромное спасибо за недавнее." timeout 60.0
        assert "Впрочем, ещё раз огромное спасибо за недавнее."
    testcase d_0552:
        description "chapters/1/script-ch1_3.rpy:355 Да ерунда. Нечего так расшаркиваться."
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Да ерунда. Нечего так расшаркиваться." timeout 60.0
        assert "Да ерунда. Нечего так расшаркиваться."
    testcase d_0553:
        description "chapters/1/script-ch1_3.rpy:358 Простолюдин или дворянин — неважно. Я никогд"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Простолюдин или дворянин — неважно. Я никогда не брошу больного." timeout 60.0
        assert "Простолюдин или дворянин — неважно. Я никогда не брошу больного."
    testcase d_0554:
        description "chapters/1/script-ch1_3.rpy:362 Ну, в принципе, это так, но…"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Ну, в принципе, это так, но…" timeout 60.0
        assert "Ну, в принципе, это так, но…"
    testcase d_0555:
        description "chapters/1/script-ch1_3.rpy:366 Надо же?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Надо же?" timeout 60.0
        assert "Надо же?"
    testcase d_0556:
        description "chapters/1/script-ch1_3.rpy:370 Ч-что такое…? Это что за странно весёлый взг"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Ч-что такое…? Это что за странно весёлый взгляд?" timeout 60.0
        assert "Ч-что такое…? Это что за странно весёлый взгляд?"
    testcase d_0557:
        description "chapters/1/script-ch1_3.rpy:373 Сайто. Только не говори, что влюбился в неё?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Сайто. Только не говори, что влюбился в неё?" timeout 60.0
        assert "Сайто. Только не говори, что влюбился в неё?"
    testcase d_0558:
        description "chapters/1/script-ch1_3.rpy:377 Э-э!?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Э-э!?" timeout 60.0
        assert "Э-э!?"
    testcase d_0559:
        description "chapters/1/script-ch1_3.rpy:382 Откуда ты узнала!?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Откуда ты узнала!?" timeout 60.0
        assert "Откуда ты узнала!?"
    testcase d_0560:
        description "chapters/1/script-ch1_3.rpy:386 О-о? Значит, это правда? Я лишь хотела немно"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "О-о? Значит, это правда? Я лишь хотела немного тебя поддразнить…" timeout 60.0
        assert "О-о? Значит, это правда? Я лишь хотела немного тебя поддразнить…"
    testcase d_0561:
        description "chapters/1/script-ch1_3.rpy:391 Да ладно, это просто шутка. Мы же сегодня то"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Да ладно, это просто шутка. Мы же сегодня только познакомились, так что этого просто не может быть, да?" timeout 60.0
        assert "Да ладно, это просто шутка. Мы же сегодня только познакомились, так что этого просто не может быть, да?"
    testcase d_0562:
        description "chapters/1/script-ch1_3.rpy:395 Ах, ах, ах, неужели это правда?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Ах, ах, ах, неужели это правда?" timeout 60.0
        assert "Ах, ах, ах, неужели это правда?"
    testcase d_0563:
        description "chapters/1/script-ch1_3.rpy:399 Ага, это вообще ни при чём."
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Ага, это вообще ни при чём." timeout 60.0
        assert "Ага, это вообще ни при чём."
    testcase d_0564:
        description "chapters/1/script-ch1_3.rpy:404 С чего ты взяла? Я же просто случайно помог "
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "С чего ты взяла? Я же просто случайно помог девушке, что упала на дороге, и всё, разве нет?" timeout 60.0
        assert "С чего ты взяла? Я же просто случайно помог девушке, что упала на дороге, и всё, разве нет?"
    testcase d_0565:
        description "chapters/1/script-ch1_3.rpy:408 Интересно, а это и вправду была случайность?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Интересно, а это и вправду была случайность? А может, вы заранее всё подстроили и разыграли целый спектакль, чтобы пристроить её в академию… или что-то в этом роде?" timeout 60.0
        assert "Интересно, а это и вправду была случайность? А может, вы заранее всё подстроили и разыграли целый спектакль, чтобы пристроить её в академию… или что-то в этом роде?"
    testcase d_0566:
        description "chapters/1/script-ch1_3.rpy:411 Зачем мне такие сложности? Да и Луиза же буд"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Зачем мне такие сложности? Да и Луиза же будет против, разве нет?" timeout 60.0
        assert "Зачем мне такие сложности? Да и Луиза же будет против, разве нет?"
    testcase d_0567:
        description "chapters/1/script-ch1_3.rpy:415 Хм-м-м?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Хм-м-м?" timeout 60.0
        assert "Хм-м-м?"
    testcase d_0568:
        description "chapters/1/script-ch1_3.rpy:419 Да поверь ты мне!"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Да поверь ты мне!" timeout 60.0
        assert "Да поверь ты мне!"
    testcase d_0569:
        description "chapters/1/script-ch1_3.rpy:423 Д-да ладно, такого просто не может быть, да?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Д-да ладно, такого просто не может быть, да?" timeout 60.0
        assert "Д-да ладно, такого просто не может быть, да?"
    testcase d_0570:
        description "chapters/1/script-ch1_3.rpy:427 О-о? Неужели я не права? А ведь моё чутьё об"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "О-о? Неужели я не права? А ведь моё чутьё обычно не врёт… Или, может, ты влюблён в Луизу или что-то вроде?" timeout 60.0
        assert "О-о? Неужели я не права? А ведь моё чутьё обычно не врёт… Или, может, ты влюблён в Луизу или что-то вроде?"
    testcase d_0571:
        description "chapters/1/script-ch1_3.rpy:432 Д-да нет же, я же говорю, это не так! И с Лу"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Д-да нет же, я же говорю, это не так! И с Луизой тоже ничего подобного нет, честное слово!" timeout 60.0
        assert "Д-да нет же, я же говорю, это не так! И с Луизой тоже ничего подобного нет, честное слово!"
    testcase d_0572:
        description "chapters/1/script-ch1_3.rpy:436 Ах, так это та горничная?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Ах, так это та горничная?" timeout 60.0
        assert "Ах, так это та горничная?"
    testcase d_0573:
        description "chapters/1/script-ch1_3.rpy:440 Э-э-то то-о-же не-е-пра-а-вда!"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Э-э-то то-о-же не-е-пра-а-вда!" timeout 60.0
        assert "Э-э-то то-о-же не-е-пра-а-вда!"
    testcase d_0574:
        description "chapters/1/script-ch1_3.rpy:444 Хмф. Так и быть, сегодня не буду больше допы"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Хмф. Так и быть, сегодня не буду больше допытываться." timeout 60.0
        assert "Хмф. Так и быть, сегодня не буду больше допытываться."
    testcase d_0575:
        description "chapters/1/script-ch1_3.rpy:448 Больше всего пугает именно это «сегодня…»"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Больше всего пугает именно это «сегодня…»" timeout 60.0
        assert "Больше всего пугает именно это «сегодня…»"
    testcase d_0576:
        description "chapters/1/script-ch1_3.rpy:452 Не переживай из-за мелочей. Как бы это ни бы"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Не переживай из-за мелочей. Как бы это ни было странно с виду, но я умею хранить секреты, между прочим." timeout 60.0
        assert "Не переживай из-за мелочей. Как бы это ни было странно с виду, но я умею хранить секреты, между прочим."
    testcase d_0577:
        description "chapters/1/script-ch1_3.rpy:455 Насчёт той девушки я тоже буду молчать. Так "
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Насчёт той девушки я тоже буду молчать. Так что можешь не волноваться." timeout 60.0
        assert "Насчёт той девушки я тоже буду молчать. Так что можешь не волноваться."
    testcase d_0578:
        description "chapters/1/script-ch1_3.rpy:459 Я на тебя рассчитываю! Очень тебя прошу!"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Я на тебя рассчитываю! Очень тебя прошу!" timeout 60.0
        assert "Я на тебя рассчитываю! Очень тебя прошу!"
    testcase d_0579:
        description "chapters/1/script-ch1_3.rpy:462 Да-да. Ну, тогда я пойду к себе. Спокойной н"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Да-да. Ну, тогда я пойду к себе. Спокойной ночи, сладких снов." timeout 60.0
        assert "Да-да. Ну, тогда я пойду к себе. Спокойной ночи, сладких снов."
    testcase d_0580:
        description "chapters/1/script-ch1_3.rpy:466 Фух, ну и ну. Но… правда ли всё будет в поря"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "Фух, ну и ну. Но… правда ли всё будет в порядке…?" timeout 60.0
        assert "Фух, ну и ну. Но… правда ли всё будет в порядке…?"
    testcase d_0581:
        description "chapters/1/script-ch1_4.rpy:5 Ну что ж, пожалуй, пора и спать."
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Ну что ж, пожалуй, пора и спать." timeout 60.0
        assert "Ну что ж, пожалуй, пора и спать."
    testcase d_0582:
        description "chapters/1/script-ch1_4.rpy:9 Эй, Сайто. Ты чего в угол комнаты забрался?"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Эй, Сайто. Ты чего в угол комнаты забрался?" timeout 60.0
        assert "Эй, Сайто. Ты чего в угол комнаты забрался?"
    testcase d_0583:
        description "chapters/1/script-ch1_4.rpy:12 Э? Ну так я сплю на соломе, прямо на полу…"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Э? Ну так я сплю на соломе, прямо на полу…" timeout 60.0
        assert "Э? Ну так я сплю на соломе, прямо на полу…"
    testcase d_0584:
        description "chapters/1/script-ch1_4.rpy:16 Е-если тебе хватит места с краю, так и быть,"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Е-если тебе хватит места с краю, так и быть, пущу тебя в свою кровать!" timeout 60.0
        assert "Е-если тебе хватит места с краю, так и быть, пущу тебя в свою кровать!"
    testcase d_0585:
        description "chapters/1/script-ch1_4.rpy:19 Э… ты серьёзно?"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Э… ты серьёзно?" timeout 60.0
        assert "Э… ты серьёзно?"
    testcase d_0586:
        description "chapters/1/script-ch1_4.rpy:23 Да! Раз я так говорю, живо в постель!"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Да! Раз я так говорю, живо в постель!" timeout 60.0
        assert "Да! Раз я так говорю, живо в постель!"
    testcase d_0587:
        description "chapters/1/script-ch1_4.rpy:27 А… а-а… угу."
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "А… а-а… угу." timeout 60.0
        assert "А… а-а… угу."
    testcase d_0588:
        description "chapters/1/script-ch1_4.rpy:30 Когда меня только призвали, мне сказали: «Ты"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Когда меня только призвали, мне сказали: «Ты же всего лишь фамильяр», и я спал на соломе на полу… а теперь вот…" timeout 60.0
        assert "Когда меня только призвали, мне сказали: «Ты же всего лишь фамильяр», и я спал на соломе на полу… а теперь вот…"
    testcase d_0589:
        description "chapters/1/script-ch1_4.rpy:31 Подумать только, я в одной постели с Луизой!"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Подумать только, я в одной постели с Луизой!" timeout 60.0
        assert "Подумать только, я в одной постели с Луизой!"
    testcase d_0590:
        description "chapters/1/script-ch1_4.rpy:32 Это что, значит, я ей хоть немного, но симпа"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Это что, значит, я ей хоть немного, но симпатичен? Или наоборот… я вообще не рассматриваюсь как вариант?" timeout 60.0
        assert "Это что, значит, я ей хоть немного, но симпатичен? Или наоборот… я вообще не рассматриваюсь как вариант?"
    testcase d_0591:
        description "chapters/1/script-ch1_4.rpy:33 … Да и неважно. Главное — я сплю в тёплой по"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "… Да и неважно. Главное — я сплю в тёплой постели, и это просто блаженство, ей-богу." timeout 60.0
        assert "… Да и неважно. Главное — я сплю в тёплой постели, и это просто блаженство, ей-богу."
    testcase d_0592:
        description "chapters/1/script-ch1_4.rpy:36 Ты чего там бормочешь? Ну же, живо спать!"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Ты чего там бормочешь? Ну же, живо спать!" timeout 60.0
        assert "Ты чего там бормочешь? Ну же, живо спать!"
    testcase d_0593:
        description "chapters/1/script-ch1_4.rpy:39 У-угу."
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "У-угу." timeout 60.0
        assert "У-угу."
    testcase d_0594:
        description "chapters/1/script-ch1_4.rpy:46 Эй… не ерзай так сильно."
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Эй… не ерзай так сильно." timeout 60.0
        assert "Эй… не ерзай так сильно."
    testcase d_0595:
        description "chapters/1/script-ch1_4.rpy:49 А, извини."
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "А, извини." timeout 60.0
        assert "А, извини."
    testcase d_0596:
        description "chapters/1/script-ch1_4.rpy:52 Да ерунда… Немного можно, так и быть."
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Да ерунда… Немного можно, так и быть." timeout 60.0
        assert "Да ерунда… Немного можно, так и быть."
    testcase d_0597:
        description "chapters/1/script-ch1_4.rpy:55 Просто если так повернуться, луну отлично ви"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Просто если так повернуться, луну отлично видно… Вот и не удержался." timeout 60.0
        assert "Просто если так повернуться, луну отлично видно… Вот и не удержался."
    testcase d_0598:
        description "chapters/1/script-ch1_4.rpy:58 Ч-что такое… С чего это ты вдруг начал говор"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Ч-что такое… С чего это ты вдруг начал говорить всякие странности?" timeout 60.0
        assert "Ч-что такое… С чего это ты вдруг начал говорить всякие странности?"
    testcase d_0599:
        description "chapters/1/script-ch1_4.rpy:62 Луиза. В этом мире ведь две луны, да?"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Луиза. В этом мире ведь две луны, да?" timeout 60.0
        assert "Луиза. В этом мире ведь две луны, да?"
    testcase d_0600:
        description "chapters/1/script-ch1_4.rpy:65 Конечно. Не надо объяснять очевидное."
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Конечно. Не надо объяснять очевидное." timeout 60.0
        assert "Конечно. Не надо объяснять очевидное."
    testcase d_0601:
        description "chapters/1/script-ch1_4.rpy:68 Да, наверное. Тебе-то это кажется совершенно"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Да, наверное. Тебе-то это кажется совершенно очевидным, да." timeout 60.0
        assert "Да, наверное. Тебе-то это кажется совершенно очевидным, да."
    testcase d_0602:
        description "chapters/1/script-ch1_4.rpy:71 Эх… чудак ты."
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Эх… чудак ты." timeout 60.0
        assert "Эх… чудак ты."
    testcase d_0603:
        description "chapters/1/script-ch1_4.rpy:73 Да. Для Луизы это само собой разумеется, но "
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Да. Для Луизы это само собой разумеется, но для меня… две луны — это далеко не обыденность." timeout 60.0
        assert "Да. Для Луизы это само собой разумеется, но для меня… две луны — это далеко не обыденность."
    testcase d_0604:
        description "chapters/1/script-ch1_4.rpy:74 И снова осознаёшь… это ведь и правда другой "
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "И снова осознаёшь… это ведь и правда другой мир." timeout 60.0
        assert "И снова осознаёшь… это ведь и правда другой мир."
    testcase d_0605:
        description "chapters/1/script-ch1_4.rpy:75 А тут еще и одноклассница объявилась в этом "
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "А тут еще и одноклассница объявилась в этом другом мире… Что бы это всё значило…?" timeout 60.0
        assert "А тут еще и одноклассница объявилась в этом другом мире… Что бы это всё значило…?"
    testcase d_0606:
        description "chapters/1/script-ch1_4.rpy:78 …"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0607:
        description "chapters/1/script-ch1_4.rpy:81 …Эй, Сайто? Ты не спишь?"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "…Эй, Сайто? Ты не спишь?" timeout 60.0
        assert "…Эй, Сайто? Ты не спишь?"
    testcase d_0608:
        description "chapters/1/script-ch1_4.rpy:84 Хр-р-р…"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Хр-р-р…" timeout 60.0
        assert "Хр-р-р…"
    testcase d_0609:
        description "chapters/1/script-ch1_4.rpy:87 Уснул уже…?"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "Уснул уже…?" timeout 60.0
        assert "Уснул уже…?"
    testcase d_0610:
        description "chapters/1/script-ch1_4.rpy:90 …Ну! Ладно! Я тоже спать!"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "…Ну! Ладно! Я тоже спать!" timeout 60.0
        assert "…Ну! Ладно! Я тоже спать!"
    testcase d_0611:
        description "chapters/1/script-ch1_5.rpy:5 М-м-м… {i}зевает{/i}. Уже утро, значит… Кото"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "М-м-м… {i}зевает{/i}. Уже утро, значит… Который сейчас час?" timeout 60.0
        assert "М-м-м… {i}зевает{/i}. Уже утро, значит… Который сейчас час?"
    testcase d_0612:
        description "chapters/1/script-ch1_5.rpy:8 Пока Луиза не проснулась, надо хотя бы всё д"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Пока Луиза не проснулась, надо хотя бы всё для умывания приготовить… {i}зевает{/i}." timeout 60.0
        assert "Пока Луиза не проснулась, надо хотя бы всё для умывания приготовить… {i}зевает{/i}."
    testcase d_0613:
        description "chapters/1/script-ch1_5.rpy:11 Ах… Но я так давно не спал в нормальной кров"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Ах… Но я так давно не спал в нормальной кровати, она такая уютная… что просто не могу заставить себя встать…" timeout 60.0
        assert "Ах… Но я так давно не спал в нормальной кровати, она такая уютная… что просто не могу заставить себя встать…"
    testcase d_0614:
        description "chapters/1/script-ch1_5.rpy:20 Э…?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Э…?" timeout 60.0
        assert "Э…?"
    testcase d_0615:
        description "chapters/1/script-ch1_5.rpy:23 Доброе утро, Сайто-сан. Доброе утро, мадемуа"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Доброе утро, Сайто-сан. Доброе утро, мадемуазель Вальер." timeout 60.0
        assert "Доброе утро, Сайто-сан. Доброе утро, мадемуазель Вальер."
    testcase d_0616:
        description "chapters/1/script-ch1_5.rpy:26 А, Сиеста?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "А, Сиеста?" timeout 60.0
        assert "А, Сиеста?"
    testcase d_0617:
        description "chapters/1/script-ch1_5.rpy:28 Погодите, я ведь всё ещё сплю в одной кроват"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Погодите, я ведь всё ещё сплю в одной кровати с Луизой!!" timeout 60.0
        assert "Погодите, я ведь всё ещё сплю в одной кровати с Луизой!!"
    testcase d_0618:
        description "chapters/1/script-ch1_5.rpy:31 Простите, что беспокою так рано, но, собстве"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Простите, что беспокою так рано, но, собственно, насчет вчерашнего…" timeout 60.0
        assert "Простите, что беспокою так рано, но, собственно, насчет вчерашнего…"
    testcase d_0619:
        description "chapters/1/script-ch1_5.rpy:36 …"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0620:
        description "chapters/1/script-ch1_5.rpy:39 А… Д-доброе утро… Сиеста…"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "А… Д-доброе утро… Сиеста…" timeout 60.0
        assert "А… Д-доброе утро… Сиеста…"
    testcase d_0621:
        description "chapters/1/script-ch1_5.rpy:42 Вы двое… в одной кровати…"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Вы двое… в одной кровати…" timeout 60.0
        assert "Вы двое… в одной кровати…"
    testcase d_0622:
        description "chapters/1/script-ch1_5.rpy:45 А-а, нет, погоди!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "А-а, нет, погоди!" timeout 60.0
        assert "А-а, нет, погоди!"
    testcase d_0623:
        description "chapters/1/script-ch1_5.rpy:48 Не знаю, какое недоразумение у тебя в голове"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Не знаю, какое недоразумение у тебя в голове, но никакой романтики, никакого {i}«моэ»{/i} и всего того, что ты там себе напридумала, тут и в помине нет." timeout 60.0
        assert "Не знаю, какое недоразумение у тебя в голове, но никакой романтики, никакого {i}«моэ»{/i} и всего того, что ты там себе напридумала, тут и в помине нет."
    testcase d_0624:
        description "chapters/1/script-ch1_5.rpy:51 Спать на соломе, которая по сути служит мне "
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Спать на соломе, которая по сути служит мне кроватью, жутко неудобно, согласись?" timeout 60.0
        assert "Спать на соломе, которая по сути служит мне кроватью, жутко неудобно, согласись?"
    testcase d_0625:
        description "chapters/1/script-ch1_5.rpy:54 И тут моя госпожа вдруг как велит: {i}«А ну-"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "И тут моя госпожа вдруг как велит: {i}«А ну-ка лезь в уголок кровати!»{/i} — вот я и полез…" timeout 60.0
        assert "И тут моя госпожа вдруг как велит: {i}«А ну-ка лезь в уголок кровати!»{/i} — вот я и полез…"
    testcase d_0626:
        description "chapters/1/script-ch1_5.rpy:57 А я… Если не буду слушаться, меня же накажут"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "А я… Если не буду слушаться, меня же накажут." timeout 60.0
        assert "А я… Если не буду слушаться, меня же накажут."
    testcase d_0627:
        description "chapters/1/script-ch1_5.rpy:60 Так что, хоть мне и не очень хотелось, я всё"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Так что, хоть мне и не очень хотелось, я всё-таки полез с ней в одну кровать. Мол, {i}«эх, ну и проблемка…»{/i} и всё такое." timeout 60.0
        assert "Так что, хоть мне и не очень хотелось, я всё-таки полез с ней в одну кровать. Мол, {i}«эх, ну и проблемка…»{/i} и всё такое."
    testcase d_0628:
        description "chapters/1/script-ch1_5.rpy:66 …Вот как?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "…Вот как?" timeout 60.0
        assert "…Вот как?"
    testcase d_0629:
        description "chapters/1/script-ch1_5.rpy:68 С-страшно… Жутко от того, что она при этом в"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "С-страшно… Жутко от того, что она при этом всё ещё улыбается…" timeout 60.0
        assert "С-страшно… Жутко от того, что она при этом всё ещё улыбается…"
    testcase d_0630:
        description "chapters/1/script-ch1_5.rpy:71 С этим всё ясно. Но тогда что это за рука, ч"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "С этим всё ясно. Но тогда что это за рука, что так крепко сжимает вашу одежду, Сайто-сан?" timeout 60.0
        assert "С этим всё ясно. Но тогда что это за рука, что так крепко сжимает вашу одежду, Сайто-сан?"
    testcase d_0631:
        description "chapters/1/script-ch1_5.rpy:74 Э-э!?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Э-э!?" timeout 60.0
        assert "Э-э!?"
    testcase d_0632:
        description "chapters/1/script-ch1_5.rpy:76 К-к-какого чёрта эта Луиза спит, вцепившись "
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "К-к-какого чёрта эта Луиза спит, вцепившись в меня!?" timeout 60.0
        assert "К-к-какого чёрта эта Луиза спит, вцепившись в меня!?"
    testcase d_0633:
        description "chapters/1/script-ch1_5.rpy:79 Э-э-это!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Э-э-это!" timeout 60.0
        assert "Э-э-это!"
    testcase d_0634:
        description "chapters/1/script-ch1_5.rpy:83 Да?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Да?" timeout 60.0
        assert "Да?"
    testcase d_0635:
        description "chapters/1/script-ch1_5.rpy:86 Ну, это…"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Ну, это…" timeout 60.0
        assert "Ну, это…"
    testcase d_0636:
        description "chapters/1/script-ch1_5.rpy:92 Это Луиза просто спросонья…"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Это Луиза просто спросонья…" timeout 60.0
        assert "Это Луиза просто спросонья…"
    testcase d_0637:
        description "chapters/1/script-ch1_5.rpy:95 Если так пойдет и дальше, я, пожалуй, так и "
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Если так пойдет и дальше, я, пожалуй, так и не смогу выбраться из кровати до конца жизни, хе-хе… Или что-то в этом роде… Ну как, звучит?" timeout 60.0
        assert "Если так пойдет и дальше, я, пожалуй, так и не смогу выбраться из кровати до конца жизни, хе-хе… Или что-то в этом роде… Ну как, звучит?"
    testcase d_0638:
        description "chapters/1/script-ch1_5.rpy:98 Звучит как весьма незавидное положение."
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Звучит как весьма незавидное положение." timeout 60.0
        assert "Звучит как весьма незавидное положение."
    testcase d_0639:
        description "chapters/1/script-ch1_5.rpy:101 Как же он умудрился привлечь внимание мадему"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Как же он умудрился привлечь внимание мадемуазель Вальер… Мне очень интересно." timeout 60.0
        assert "Как же он умудрился привлечь внимание мадемуазель Вальер… Мне очень интересно."
    testcase d_0640:
        description "chapters/1/script-ch1_5.rpy:104 С-Сиеста…"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "С-Сиеста…" timeout 60.0
        assert "С-Сиеста…"
    testcase d_0641:
        description "chapters/1/script-ch1_5.rpy:107 М-м-м…"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "М-м-м…" timeout 60.0
        assert "М-м-м…"
    testcase d_0642:
        description "chapters/1/script-ch1_5.rpy:110 О, похоже, Луиза просыпается."
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "О, похоже, Луиза просыпается." timeout 60.0
        assert "О, похоже, Луиза просыпается."
    testcase d_0643:
        description "chapters/1/script-ch1_5.rpy:113 М-м-м… {i}зевает{/i}… А, Сайто…?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "М-м-м… {i}зевает{/i}… А, Сайто…?" timeout 60.0
        assert "М-м-м… {i}зевает{/i}… А, Сайто…?"
    testcase d_0644:
        description "chapters/1/script-ch1_5.rpy:119 В данной ситуации я намерен доказать свою не"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "В данной ситуации я намерен доказать свою невиновность посредством показаний третьего лица!" timeout 60.0
        assert "В данной ситуации я намерен доказать свою невиновность посредством показаний третьего лица!"
    testcase d_0645:
        description "chapters/1/script-ch1_5.rpy:122 Третье лицо…? Но в данный момент в этой комн"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Третье лицо…? Но в данный момент в этой комнате нет никого, кроме Сайто-сана, меня и мадемуазель Вальер." timeout 60.0
        assert "Третье лицо…? Но в данный момент в этой комнате нет никого, кроме Сайто-сана, меня и мадемуазель Вальер."
    testcase d_0646:
        description "chapters/1/script-ch1_5.rpy:125 Мой напарник прямо здесь! Эй, Дерф!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Мой напарник прямо здесь! Эй, Дерф!" timeout 60.0
        assert "Мой напарник прямо здесь! Эй, Дерф!"
    testcase d_0647:
        description "chapters/1/script-ch1_5.rpy:128 В чём дело, напарник? Что тебе от меня нужно"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "В чём дело, напарник? Что тебе от меня нужно в такую рань?" timeout 60.0
        assert "В чём дело, напарник? Что тебе от меня нужно в такую рань?"
    testcase d_0648:
        description "chapters/1/script-ch1_5.rpy:131 Погоди, а это ещё что? Крутишь тайный роман "
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Погоди, а это ещё что? Крутишь тайный роман с деревенской девчонкой прямо в покоях аристократки? Ну ты и сорвиголова, напарник, как всегда не дорожишь своей головой." timeout 60.0
        assert "Погоди, а это ещё что? Крутишь тайный роман с деревенской девчонкой прямо в покоях аристократки? Ну ты и сорвиголова, напарник, как всегда не дорожишь своей головой."
    testcase d_0649:
        description "chapters/1/script-ch1_5.rpy:134 Э-э-э!? Нет, я еще морально не готова к тако"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Э-э-э!? Нет, я еще морально не готова к такому!" timeout 60.0
        assert "Э-э-э!? Нет, я еще морально не готова к такому!"
    testcase d_0650:
        description "chapters/1/script-ch1_5.rpy:140 Неправда! Не говори вещи, которые можно так "
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Неправда! Не говори вещи, которые можно так превратно понять!" timeout 60.0
        assert "Неправда! Не говори вещи, которые можно так превратно понять!"
    testcase d_0651:
        description "chapters/1/script-ch1_5.rpy:143 Тьфу, неинтересно. Ладно, и чего ты от меня "
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Тьфу, неинтересно. Ладно, и чего ты от меня на самом деле хочешь?" timeout 60.0
        assert "Тьфу, неинтересно. Ладно, и чего ты от меня на самом деле хочешь?"
    testcase d_0652:
        description "chapters/1/script-ch1_5.rpy:146 Ты ведь всё это время следил за тем, что тво"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Ты ведь всё это время следил за тем, что творилось в этой комнате, да?" timeout 60.0
        assert "Ты ведь всё это время следил за тем, что творилось в этой комнате, да?"
    testcase d_0653:
        description "chapters/1/script-ch1_5.rpy:149 Ну, пожалуй, что так."
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Ну, пожалуй, что так." timeout 60.0
        assert "Ну, пожалуй, что так."
    testcase d_0654:
        description "chapters/1/script-ch1_5.rpy:152 Прости, но не мог бы ты поручиться за мою не"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Прости, но не мог бы ты поручиться за мою невиновность перед Сиестой?" timeout 60.0
        assert "Прости, но не мог бы ты поручиться за мою невиновность перед Сиестой?"
    testcase d_0655:
        description "chapters/1/script-ch1_5.rpy:155 Э?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0656:
        description "chapters/1/script-ch1_5.rpy:158 Прошу тебя. На кону стоит моя честь."
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Прошу тебя. На кону стоит моя честь." timeout 60.0
        assert "Прошу тебя. На кону стоит моя честь."
    testcase d_0657:
        description "chapters/1/script-ch1_5.rpy:161 Ну надо же. Всё такой же принципиальный, нап"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Ну надо же. Всё такой же принципиальный, напарник. Ну, ладно уж." timeout 60.0
        assert "Ну надо же. Всё такой же принципиальный, напарник. Ну, ладно уж."
    testcase d_0658:
        description "chapters/1/script-ch1_5.rpy:164 Знатная барышня разрешила моему напарнику во"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Знатная барышня разрешила моему напарнику воспользоваться кроватью." timeout 60.0
        assert "Знатная барышня разрешила моему напарнику воспользоваться кроватью."
    testcase d_0659:
        description "chapters/1/script-ch1_5.rpy:167 Мол, если он не против ютиться в самом уголк"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Мол, если он не против ютиться в самом уголке, она позволит ему делить с ней кровать. Чтоб мне заржаветь, не вру." timeout 60.0
        assert "Мол, если он не против ютиться в самом уголке, она позволит ему делить с ней кровать. Чтоб мне заржаветь, не вру."
    testcase d_0660:
        description "chapters/1/script-ch1_5.rpy:170 …Неужели это правда?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "…Неужели это правда?" timeout 60.0
        assert "…Неужели это правда?"
    testcase d_0661:
        description "chapters/1/script-ch1_5.rpy:173 Да-да! Это сущая правда, умоляю, поверь мне!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Да-да! Это сущая правда, умоляю, поверь мне!" timeout 60.0
        assert "Да-да! Это сущая правда, умоляю, поверь мне!"
    testcase d_0662:
        description "chapters/1/script-ch1_5.rpy:176 Ну, само собой. Хотя с какими именно нечисты"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Ну, само собой. Хотя с какими именно нечистыми помыслами мой напарник забрался в эту кровать — это уже не моя забота." timeout 60.0
        assert "Ну, само собой. Хотя с какими именно нечистыми помыслами мой напарник забрался в эту кровать — это уже не моя забота."
    testcase d_0663:
        description "chapters/1/script-ch1_5.rpy:179 Я же говорил! Не добавляй лишних подробносте"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Я же говорил! Не добавляй лишних подробностей!" timeout 60.0
        assert "Я же говорил! Не добавляй лишних подробностей!"
    testcase d_0664:
        description "chapters/1/script-ch1_5.rpy:182 М-м-м…"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "М-м-м…" timeout 60.0
        assert "М-м-м…"
    testcase d_0665:
        description "chapters/1/script-ch1_5.rpy:185 А? Луиза, ты уже проснулась?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "А? Луиза, ты уже проснулась?" timeout 60.0
        assert "А? Луиза, ты уже проснулась?"
    testcase d_0666:
        description "chapters/1/script-ch1_5.rpy:188 {i}зевает{/i}… Ну что ты такой шумный с само"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "{i}зевает{/i}… Ну что ты такой шумный с самого утра, Сайто. Теперь, благодаря тебе, я окончательно проснулась…" timeout 60.0
        assert "{i}зевает{/i}… Ну что ты такой шумный с самого утра, Сайто. Теперь, благодаря тебе, я окончательно проснулась…"
    testcase d_0667:
        description "chapters/1/script-ch1_5.rpy:194 Э-э, ну… В такой ситуации, пожалуй, лучше, е"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Э-э, ну… В такой ситуации, пожалуй, лучше, если всё объяснит сама Луиза, а не я. Угу." timeout 60.0
        assert "Э-э, ну… В такой ситуации, пожалуй, лучше, если всё объяснит сама Луиза, а не я. Угу."
    testcase d_0668:
        description "chapters/1/script-ch1_5.rpy:197 Эй, Луиза, Луиза! Умоляю, проснись и растолк"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Эй, Луиза, Луиза! Умоляю, проснись и растолкуй эту ситуацию! Точнее, докажи мою невиновность!" timeout 60.0
        assert "Эй, Луиза, Луиза! Умоляю, проснись и растолкуй эту ситуацию! Точнее, докажи мою невиновность!"
    testcase d_0669:
        description "chapters/1/script-ch1_5.rpy:200 Мм… м-м…"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Мм… м-м…" timeout 60.0
        assert "Мм… м-м…"
    testcase d_0670:
        description "chapters/1/script-ch1_5.rpy:203 Луиза! Ну же, просыпайся уже!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Луиза! Ну же, просыпайся уже!" timeout 60.0
        assert "Луиза! Ну же, просыпайся уже!"
    testcase d_0671:
        description "chapters/1/script-ch1_5.rpy:206 М-м-м…"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "М-м-м…" timeout 60.0
        assert "М-м-м…"
    testcase d_0672:
        description "chapters/1/script-ch1_5.rpy:209 !!!!!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "!!!!!" timeout 60.0
        assert "!!!!!"
    testcase d_0673:
        description "chapters/1/script-ch1_5.rpy:215 Лу-, Луиза!? Погоди, у всего есть предел, да"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Лу-, Луиза!? Погоди, у всего есть предел, даже у сонного бреда! Не вцепляйся в меня, не сжимай меня так!" timeout 60.0
        assert "Лу-, Луиза!? Погоди, у всего есть предел, даже у сонного бреда! Не вцепляйся в меня, не сжимай меня так!"
    testcase d_0674:
        description "chapters/1/script-ch1_5.rpy:218 Са… Сайто-сан…"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Са… Сайто-сан…" timeout 60.0
        assert "Са… Сайто-сан…"
    testcase d_0675:
        description "chapters/1/script-ch1_5.rpy:221 !!!!! Постой, Сиеста, клянусь, это недоразум"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "!!!!! Постой, Сиеста, клянусь, это недоразумение!" timeout 60.0
        assert "!!!!! Постой, Сиеста, клянусь, это недоразумение!"
    testcase d_0676:
        description "chapters/1/script-ch1_5.rpy:224 Подумать только, что вы и мадемуазель Вальер"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Подумать только, что вы и мадемуазель Вальер стали так близки… Я совершенно об этом не знала." timeout 60.0
        assert "Подумать только, что вы и мадемуазель Вальер стали так близки… Я совершенно об этом не знала."
    testcase d_0677:
        description "chapters/1/script-ch1_5.rpy:226 И что мне теперь делать!?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "И что мне теперь делать!?" timeout 60.0
        assert "И что мне теперь делать!?"
    testcase d_0678:
        description "chapters/1/script-ch1_5.rpy:229 Мм… {i}Зевает{/i}… А, Сайто…?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Мм… {i}Зевает{/i}… А, Сайто…?" timeout 60.0
        assert "Мм… {i}Зевает{/i}… А, Сайто…?"
    testcase d_0679:
        description "chapters/1/script-ch1_5.rpy:237 …Погоди, эээ!? Почему ты ко мне прижался!?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "…Погоди, эээ!? Почему ты ко мне прижался!?" timeout 60.0
        assert "…Погоди, эээ!? Почему ты ко мне прижался!?"
    testcase d_0680:
        description "chapters/1/script-ch1_5.rpy:240 Ээээ!? Н-Нет, это не…"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Ээээ!? Н-Нет, это не…" timeout 60.0
        assert "Ээээ!? Н-Нет, это не…"
    testcase d_0681:
        description "chapters/1/script-ch1_5.rpy:246 В-В любом случае, с меня хотя бы сняли ложны"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "В-В любом случае, с меня хотя бы сняли ложные обвинения, да?" timeout 60.0
        assert "В-В любом случае, с меня хотя бы сняли ложные обвинения, да?"
    testcase d_0682:
        description "chapters/1/script-ch1_5.rpy:249 Д-Да… Приношу свои искренние извинения за то"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Д-Да… Приношу свои искренние извинения за то, что усомнилась в вас." timeout 60.0
        assert "Д-Да… Приношу свои искренние извинения за то, что усомнилась в вас."
    testcase d_0683:
        description "chapters/1/script-ch1_5.rpy:253 Да ладно, с этим уже всё ясно, неважно! Важн"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Да ладно, с этим уже всё ясно, неважно! Важнее другое: почему Сиеста в моей комнате!?" timeout 60.0
        assert "Да ладно, с этим уже всё ясно, неважно! Важнее другое: почему Сиеста в моей комнате!?"
    testcase d_0684:
        description "chapters/1/script-ch1_5.rpy:262 Постой… а-а!? Почему Сиеста в моей комнате!?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Постой… а-а!? Почему Сиеста в моей комнате!?" timeout 60.0
        assert "Постой… а-а!? Почему Сиеста в моей комнате!?"
    testcase d_0685:
        description "chapters/1/script-ch1_5.rpy:264 Теперь, когда я задумался, почему Сиеста яви"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Теперь, когда я задумался, почему Сиеста явилась в такой час?" timeout 60.0
        assert "Теперь, когда я задумался, почему Сиеста явилась в такой час?"
    testcase d_0686:
        description "chapters/1/script-ch1_5.rpy:268 Точно. Я пришла по поводу той девушки."
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Точно. Я пришла по поводу той девушки." timeout 60.0
        assert "Точно. Я пришла по поводу той девушки."
    testcase d_0687:
        description "chapters/1/script-ch1_5.rpy:272 Э?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0688:
        description "chapters/1/script-ch1_5.rpy:275 Та девушка только что проснулась. Поэтому я "
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Та девушка только что проснулась. Поэтому я решила прийти и сообщить об этом Сайто-сану и мадемуазель Вальер…" timeout 60.0
        assert "Та девушка только что проснулась. Поэтому я решила прийти и сообщить об этом Сайто-сану и мадемуазель Вальер…"
    testcase d_0689:
        description "chapters/1/script-ch1_5.rpy:279 Правда!? Понял, сейчас же иду!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Правда!? Понял, сейчас же иду!" timeout 60.0
        assert "Правда!? Понял, сейчас же иду!"
    testcase d_0690:
        description "chapters/1/script-ch1_5.rpy:283 Э, а, постой, Сайто!? Подожди, пока я переод"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "Э, а, постой, Сайто!? Подожди, пока я переоденусь!!" timeout 60.0
        assert "Э, а, постой, Сайто!? Подожди, пока я переоденусь!!"
    testcase d_0691:
        description "chapters/1/script-ch1_5.rpy:287 А, Сайто-сан. Подождите, пожалуйста!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "А, Сайто-сан. Подождите, пожалуйста!" timeout 60.0
        assert "А, Сайто-сан. Подождите, пожалуйста!"
    testcase d_0692:
        description "chapters/1/script-ch1_6.rpy:6 Э-э, послушай… откуда ты? И как тебя зовут?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Э-э, послушай… откуда ты? И как тебя зовут?" timeout 60.0
        assert "Э-э, послушай… откуда ты? И как тебя зовут?"
    testcase d_0693:
        description "chapters/1/script-ch1_6.rpy:9 А?!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "А?!" timeout 60.0
        assert "А?!"
    testcase d_0694:
        description "chapters/1/script-ch1_6.rpy:12 Ты из того же мира, что и я? Ты тоже из Япон"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ты из того же мира, что и я? Ты тоже из Японии? Может быть, ты даже моя одноклассница?" timeout 60.0
        assert "Ты из того же мира, что и я? Ты тоже из Японии? Может быть, ты даже моя одноклассница?"
    testcase d_0695:
        description "chapters/1/script-ch1_6.rpy:15 А, э-э, подожди немного…"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "А, э-э, подожди немного…" timeout 60.0
        assert "А, э-э, подожди немного…"
    testcase d_0696:
        description "chapters/1/script-ch1_6.rpy:18 Ох, Дорогой. Засыпать женщину вопросами подр"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ох, Дорогой. Засыпать женщину вопросами подряд — это никуда не годится." timeout 60.0
        assert "Ох, Дорогой. Засыпать женщину вопросами подряд — это никуда не годится."
    testcase d_0697:
        description "chapters/1/script-ch1_6.rpy:22 Э?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0698:
        description "chapters/1/script-ch1_6.rpy:26 Будь нежнее. Мужчина должен с изяществом вес"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Будь нежнее. Мужчина должен с изяществом вести женщину за собой, знаешь ли." timeout 60.0
        assert "Будь нежнее. Мужчина должен с изяществом вести женщину за собой, знаешь ли."
    testcase d_0699:
        description "chapters/1/script-ch1_6.rpy:30 А-а, вот как… Буду иметь это в виду."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "А-а, вот как… Буду иметь это в виду." timeout 60.0
        assert "А-а, вот как… Буду иметь это в виду."
    testcase d_0700:
        description "chapters/1/script-ch1_6.rpy:34 Постой-ка! Эй, Кирхе. Что ты здесь делаешь?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Постой-ка! Эй, Кирхе. Что ты здесь делаешь?" timeout 60.0
        assert "Постой-ка! Эй, Кирхе. Что ты здесь делаешь?"
    testcase d_0701:
        description "chapters/1/script-ch1_6.rpy:37 Ой, да брось, я ведь не единственная здесь. "
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ой, да брось, я ведь не единственная здесь. Смотри." timeout 60.0
        assert "Ой, да брось, я ведь не единственная здесь. Смотри."
    testcase d_0702:
        description "chapters/1/script-ch1_6.rpy:40 Э?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0703:
        description "chapters/1/script-ch1_6.rpy:43 …"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0704:
        description "chapters/1/script-ch1_6.rpy:46 Э-э… Ах, да, точно. Кажется, ей уже лучше."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Э-э… Ах, да, точно. Кажется, ей уже лучше." timeout 60.0
        assert "Э-э… Ах, да, точно. Кажется, ей уже лучше."
    testcase d_0705:
        description "chapters/1/script-ch1_6.rpy:50 Почему с самого утра здесь собралось так мно"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Почему с самого утра здесь собралось так много людей!" timeout 60.0
        assert "Почему с самого утра здесь собралось так много людей!"
    testcase d_0706:
        description "chapters/1/script-ch1_6.rpy:54 Кирхе и Табита — одноклассницы Луизы, прибыв"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Кирхе и Табита — одноклассницы Луизы, прибывшие по обмену из Германии и Галлии соответственно." timeout 60.0
        assert "Кирхе и Табита — одноклассницы Луизы, прибывшие по обмену из Германии и Галлии соответственно."
    testcase d_0707:
        description "chapters/1/script-ch1_6.rpy:57 Кирхе искусна в магии огня. Её прозвище — «К"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Кирхе искусна в магии огня. Её прозвище — «Кирхе Тлеющая»." timeout 60.0
        assert "Кирхе искусна в магии огня. Её прозвище — «Кирхе Тлеющая»."
    testcase d_0708:
        description "chapters/1/script-ch1_6.rpy:58 С Луизой у них вечно возникают трения из-за "
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "С Луизой у них вечно возникают трения из-за происхождения или знатности рода." timeout 60.0
        assert "С Луизой у них вечно возникают трения из-за происхождения или знатности рода."
    testcase d_0709:
        description "chapters/1/script-ch1_6.rpy:60 Табита искусна в магии ветра. Её прозвище — "
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Табита искусна в магии ветра. Её прозвище — «Табита Вьюга»." timeout 60.0
        assert "Табита искусна в магии ветра. Её прозвище — «Табита Вьюга»."
    testcase d_0710:
        description "chapters/1/script-ch1_6.rpy:61 Всегда безмолвна и беспристрастна. Неизвестн"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Всегда безмолвна и беспристрастна. Неизвестно, какие мысли таятся в её голове. Тем не менее, с Кирхе у них на удивление хорошие отношения…" timeout 60.0
        assert "Всегда безмолвна и беспристрастна. Неизвестно, какие мысли таятся в её голове. Тем не менее, с Кирхе у них на удивление хорошие отношения…"
    testcase d_0711:
        description "chapters/1/script-ch1_6.rpy:64 Любопытство Кирхе ещё можно понять, но вот п"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Любопытство Кирхе ещё можно понять, но вот появление Табиты, которая вечно молча сидит с книгой, — это уже большая редкость." timeout 60.0
        assert "Любопытство Кирхе ещё можно понять, но вот появление Табиты, которая вечно молча сидит с книгой, — это уже большая редкость."
    testcase d_0712:
        description "chapters/1/script-ch1_6.rpy:65 Интересно, зачем они вообще сюда пришли…"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Интересно, зачем они вообще сюда пришли…" timeout 60.0
        assert "Интересно, зачем они вообще сюда пришли…"
    testcase d_0713:
        description "chapters/1/script-ch1_6.rpy:71 Слушай, Табита. Почему ты здесь?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Слушай, Табита. Почему ты здесь?" timeout 60.0
        assert "Слушай, Табита. Почему ты здесь?"
    testcase d_0714:
        description "chapters/1/script-ch1_6.rpy:74 …Я спросила у Монморанси, и Кирхе привела ме"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "…Я спросила у Монморанси, и Кирхе привела меня сюда." timeout 60.0
        assert "…Я спросила у Монморанси, и Кирхе привела меня сюда."
    testcase d_0715:
        description "chapters/1/script-ch1_6.rpy:80 Спасибо за четкий ответ."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Спасибо за четкий ответ." timeout 60.0
        assert "Спасибо за четкий ответ."
    testcase d_0716:
        description "chapters/1/script-ch1_6.rpy:83 …Но интерес у меня есть."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "…Но интерес у меня есть." timeout 60.0
        assert "…Но интерес у меня есть."
    testcase d_0717:
        description "chapters/1/script-ch1_6.rpy:86 Э, правда?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Э, правда?" timeout 60.0
        assert "Э, правда?"
    testcase d_0718:
        description "chapters/1/script-ch1_6.rpy:91 Слушай, Сиеста. Почему здесь так много людей"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Слушай, Сиеста. Почему здесь так много людей?" timeout 60.0
        assert "Слушай, Сиеста. Почему здесь так много людей?"
    testcase d_0719:
        description "chapters/1/script-ch1_6.rpy:94 Я-я и сама не понимаю."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Я-я и сама не понимаю." timeout 60.0
        assert "Я-я и сама не понимаю."
    testcase d_0720:
        description "chapters/1/script-ch1_6.rpy:100 Э? Тебя не было там, когда мы пришли за тобо"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Э? Тебя не было там, когда мы пришли за тобой?" timeout 60.0
        assert "Э? Тебя не было там, когда мы пришли за тобой?"
    testcase d_0721:
        description "chapters/1/script-ch1_6.rpy:103 Да. Мисс Монморанси в курсе, а вот насчет ос"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Да. Мисс Монморанси в курсе, а вот насчет остальных — ничегошеньки…" timeout 60.0
        assert "Да. Мисс Монморанси в курсе, а вот насчет остальных — ничегошеньки…"
    testcase d_0722:
        description "chapters/1/script-ch1_6.rpy:107 Выходит, ответ может быть только один, не та"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Выходит, ответ может быть только один, не так ли? Монморанси?" timeout 60.0
        assert "Выходит, ответ может быть только один, не так ли? Монморанси?"
    testcase d_0723:
        description "chapters/1/script-ch1_6.rpy:111 …Хо-хо-хо."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "…Хо-хо-хо." timeout 60.0
        assert "…Хо-хо-хо."
    testcase d_0724:
        description "chapters/1/script-ch1_6.rpy:115 Успокойтесь. Я не в курсе всех деталей, но я"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Успокойтесь. Я не в курсе всех деталей, но явно происходит что-то интересное, верно?" timeout 60.0
        assert "Успокойтесь. Я не в курсе всех деталей, но явно происходит что-то интересное, верно?"
    testcase d_0725:
        description "chapters/1/script-ch1_6.rpy:118 Да нет тут ничего веселого."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Да нет тут ничего веселого." timeout 60.0
        assert "Да нет тут ничего веселого."
    testcase d_0726:
        description "chapters/1/script-ch1_6.rpy:122 …Но интерес у меня есть."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "…Но интерес у меня есть." timeout 60.0
        assert "…Но интерес у меня есть."
    testcase d_0727:
        description "chapters/1/script-ch1_6.rpy:126 Э, правда?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Э, правда?" timeout 60.0
        assert "Э, правда?"
    testcase d_0728:
        description "chapters/1/script-ch1_6.rpy:131 Слушай, Луиза. Почему здесь так много людей?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Слушай, Луиза. Почему здесь так много людей?" timeout 60.0
        assert "Слушай, Луиза. Почему здесь так много людей?"
    testcase d_0729:
        description "chapters/1/script-ch1_6.rpy:134 С чего бы мне это знать, раз я пришла сюда в"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "С чего бы мне это знать, раз я пришла сюда вместе с тобой!" timeout 60.0
        assert "С чего бы мне это знать, раз я пришла сюда вместе с тобой!"
    testcase d_0730:
        description "chapters/1/script-ch1_6.rpy:137 Да, это вполне справедливое замечание, но я "
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Да, это вполне справедливое замечание, но я подумал, что, пожалуй, только с Луизой можно разделить эту растерянность." timeout 60.0
        assert "Да, это вполне справедливое замечание, но я подумал, что, пожалуй, только с Луизой можно разделить эту растерянность."
    testcase d_0731:
        description "chapters/1/script-ch1_6.rpy:140 Ну, это верно. Но я знаю, в чём причина."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ну, это верно. Но я знаю, в чём причина." timeout 60.0
        assert "Ну, это верно. Но я знаю, в чём причина."
    testcase d_0732:
        description "chapters/1/script-ch1_6.rpy:146 Э?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0733:
        description "chapters/1/script-ch1_6.rpy:150 Скажи-ка, Сиеста. До того как ты пришла нас "
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Скажи-ка, Сиеста. До того как ты пришла нас звать, здесь ведь не было такой суеты?" timeout 60.0
        assert "Скажи-ка, Сиеста. До того как ты пришла нас звать, здесь ведь не было такой суеты?"
    testcase d_0734:
        description "chapters/1/script-ch1_6.rpy:154 Да. Мисс Монморанси в курсе, а вот насчет ос"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Да. Мисс Монморанси в курсе, а вот насчет остальных — ничегошеньки…" timeout 60.0
        assert "Да. Мисс Монморанси в курсе, а вот насчет остальных — ничегошеньки…"
    testcase d_0735:
        description "chapters/1/script-ch1_6.rpy:158 Выходит, ответ может быть только один, не та"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Выходит, ответ может быть только один, не так ли? Монморанси?" timeout 60.0
        assert "Выходит, ответ может быть только один, не так ли? Монморанси?"
    testcase d_0736:
        description "chapters/1/script-ch1_6.rpy:162 …Хо-хо-хо."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "…Хо-хо-хо." timeout 60.0
        assert "…Хо-хо-хо."
    testcase d_0737:
        description "chapters/1/script-ch1_6.rpy:166 Ну, разве это плохо? В зависимости от ситуац"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ну, разве это плохо? В зависимости от ситуации, мы тоже можем подсобить." timeout 60.0
        assert "Ну, разве это плохо? В зависимости от ситуации, мы тоже можем подсобить."
    testcase d_0738:
        description "chapters/1/script-ch1_6.rpy:168 …"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0739:
        description "chapters/1/script-ch1_6.rpy:174 Слушай, Кирхе. Почему ты здесь?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Слушай, Кирхе. Почему ты здесь?" timeout 60.0
        assert "Слушай, Кирхе. Почему ты здесь?"
    testcase d_0740:
        description "chapters/1/script-ch1_6.rpy:177 О, да нет у меня никакой особенной причины."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "О, да нет у меня никакой особенной причины." timeout 60.0
        assert "О, да нет у меня никакой особенной причины."
    testcase d_0741:
        description "chapters/1/script-ch1_6.rpy:183 Я услышала, что вы с Луизой затеяли что-то и"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Я услышала, что вы с Луизой затеяли что-то интересное, так что просто зашла посмотреть." timeout 60.0
        assert "Я услышала, что вы с Луизой затеяли что-то интересное, так что просто зашла посмотреть."
    testcase d_0742:
        description "chapters/1/script-ch1_6.rpy:186 Услышала…? От кого?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Услышала…? От кого?" timeout 60.0
        assert "Услышала…? От кого?"
    testcase d_0743:
        description "chapters/1/script-ch1_6.rpy:190 Ну, это ясно как день, правда? Ну же, Монмор"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ну, это ясно как день, правда? Ну же, Монморанси?" timeout 60.0
        assert "Ну, это ясно как день, правда? Ну же, Монморанси?"
    testcase d_0744:
        description "chapters/1/script-ch1_6.rpy:194 ..О-хо-хо-хо."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "..О-хо-хо-хо." timeout 60.0
        assert "..О-хо-хо-хо."
    testcase d_0745:
        description "chapters/1/script-ch1_6.rpy:198 Успокойтесь. Я не в курсе всех деталей, но я"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Успокойтесь. Я не в курсе всех деталей, но явно происходит что-то интересное, верно?" timeout 60.0
        assert "Успокойтесь. Я не в курсе всех деталей, но явно происходит что-то интересное, верно?"
    testcase d_0746:
        description "chapters/1/script-ch1_6.rpy:201 Да нет тут ничего веселого."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Да нет тут ничего веселого." timeout 60.0
        assert "Да нет тут ничего веселого."
    testcase d_0747:
        description "chapters/1/script-ch1_6.rpy:207 Ну, ладно. Всё равно что ни говори — как об "
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ну, ладно. Всё равно что ни говори — как об стену горох. Вы же всё равно не уйдёте." timeout 60.0
        assert "Ну, ладно. Всё равно что ни говори — как об стену горох. Вы же всё равно не уйдёте."
    testcase d_0748:
        description "chapters/1/script-ch1_6.rpy:210 Но более насущный вопрос: кто она такая?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Но более насущный вопрос: кто она такая?" timeout 60.0
        assert "Но более насущный вопрос: кто она такая?"
    testcase d_0749:
        description "chapters/1/script-ch1_6.rpy:214 Эм…? Простите, что я вообще здесь делаю…?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Эм…? Простите, что я вообще здесь делаю…?" timeout 60.0
        assert "Эм…? Простите, что я вообще здесь делаю…?"
    testcase d_0750:
        description "chapters/1/script-ch1_6.rpy:216 Кажется, она в замешательстве от непонимания"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Кажется, она в замешательстве от непонимания происходящего. Что ж, неудивительно" timeout 60.0
        assert "Кажется, она в замешательстве от непонимания происходящего. Что ж, неудивительно"
    testcase d_0751:
        description "chapters/1/script-ch1_6.rpy:220 Эм, ну… Если объяснять, то вчера мы с Луизой"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Эм, ну… Если объяснять, то вчера мы с Луизой нашли тебя без сознания на окраине города и привели сюда." timeout 60.0
        assert "Эм, ну… Если объяснять, то вчера мы с Луизой нашли тебя без сознания на окраине города и привели сюда."
    testcase d_0752:
        description "chapters/1/script-ch1_6.rpy:223 Между прочим, в кровать тебя уложила Сиеста,"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Между прочим, в кровать тебя уложила Сиеста, а состояние проверила Монморанси." timeout 60.0
        assert "Между прочим, в кровать тебя уложила Сиеста, а состояние проверила Монморанси."
    testcase d_0753:
        description "chapters/1/script-ch1_6.rpy:227 Ох, я-ясно… Так вот как всё было. Прошу прощ"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ох, я-ясно… Так вот как всё было. Прошу прощения, и спасибо вам большое." timeout 60.0
        assert "Ох, я-ясно… Так вот как всё было. Прошу прощения, и спасибо вам большое."
    testcase d_0754:
        description "chapters/1/script-ch1_6.rpy:231 А, нет, я ничего особенного не сделала…"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "А, нет, я ничего особенного не сделала…" timeout 60.0
        assert "А, нет, я ничего особенного не сделала…"
    testcase d_0755:
        description "chapters/1/script-ch1_6.rpy:235 Ты казалась изможденной, вот я и наказала да"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ты казалась изможденной, вот я и наказала дать тебе покой. Я более ничего не делала." timeout 60.0
        assert "Ты казалась изможденной, вот я и наказала дать тебе покой. Я более ничего не делала."
    testcase d_0756:
        description "chapters/1/script-ch1_6.rpy:239 Теперь моя очередь задавать вопросы. Откуда "
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Теперь моя очередь задавать вопросы. Откуда ты родом? Твое имя?" timeout 60.0
        assert "Теперь моя очередь задавать вопросы. Откуда ты родом? Твое имя?"
    testcase d_0757:
        description "chapters/1/script-ch1_6.rpy:243 Д-да. Меня зовут Харуна… Таканаги Харуна."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Д-да. Меня зовут Харуна… Таканаги Харуна." timeout 60.0
        assert "Д-да. Меня зовут Харуна… Таканаги Харуна."
    testcase d_0758:
        description "chapters/1/script-ch1_6.rpy:247 Я так и думал, Таканаги-сан…"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Я так и думал, Таканаги-сан…" timeout 60.0
        assert "Я так и думал, Таканаги-сан…"
    testcase d_0759:
        description "chapters/1/script-ch1_6.rpy:250 Ты знаешь обо мне? Сайто… ты случайно не Хир"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ты знаешь обо мне? Сайто… ты случайно не Хирага Сайто-кун?" timeout 60.0
        assert "Ты знаешь обо мне? Сайто… ты случайно не Хирага Сайто-кун?"
    testcase d_0760:
        description "chapters/1/script-ch1_6.rpy:253 А, точно, я Хирага Сайто. Сколько лет, сколь"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "А, точно, я Хирага Сайто. Сколько лет, сколько зим, Таканаги-сан." timeout 60.0
        assert "А, точно, я Хирага Сайто. Сколько лет, сколько зим, Таканаги-сан."
    testcase d_0761:
        description "chapters/1/script-ch1_6.rpy:257 Такое счастье… Кто бы мог подумать, что мы у"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Такое счастье… Кто бы мог подумать, что мы увидимся в таком месте!!" timeout 60.0
        assert "Такое счастье… Кто бы мог подумать, что мы увидимся в таком месте!!"
    testcase d_0762:
        description "chapters/1/script-ch1_6.rpy:261 Я так и знала! Значит, ты все-таки уже знако"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Я так и знала! Значит, ты все-таки уже знакома с Сайто!" timeout 60.0
        assert "Я так и знала! Значит, ты все-таки уже знакома с Сайто!"
    testcase d_0763:
        description "chapters/1/script-ch1_6.rpy:264 Да. Я училась с Хирагой-куном в одном классе"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Да. Я училась с Хирагой-куном в одном классе и была старостой." timeout 60.0
        assert "Да. Я училась с Хирагой-куном в одном классе и была старостой."
    testcase d_0764:
        description "chapters/1/script-ch1_6.rpy:267 Ох, неважно. Так расскажи, каким образом ты "
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ох, неважно. Так расскажи, каким образом ты здесь оказалась?" timeout 60.0
        assert "Ох, неважно. Так расскажи, каким образом ты здесь оказалась?"
    testcase d_0765:
        description "chapters/1/script-ch1_6.rpy:271 Как… ну, не знаю, как и объяснить… В один со"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Как… ну, не знаю, как и объяснить… В один совершенно обычный день вдруг прямо у меня перед глазами возникла какая-то круглая штуковина, похожая на зеркало…" timeout 60.0
        assert "Как… ну, не знаю, как и объяснить… В один совершенно обычный день вдруг прямо у меня перед глазами возникла какая-то круглая штуковина, похожая на зеркало…"
    testcase d_0766:
        description "chapters/1/script-ch1_6.rpy:274 Как только я коснулась её, то каким-то образ"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Как только я коснулась её, то каким-то образом оказалась в этом мире." timeout 60.0
        assert "Как только я коснулась её, то каким-то образом оказалась в этом мире."
    testcase d_0767:
        description "chapters/1/script-ch1_6.rpy:276 Круглое зеркало… Прямо как было и со мной!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Круглое зеркало… Прямо как было и со мной!" timeout 60.0
        assert "Круглое зеркало… Прямо как было и со мной!"
    testcase d_0768:
        description "chapters/1/script-ch1_6.rpy:279 Я понятия не имела, где я, и уже совсем отча"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Я понятия не имела, где я, и уже совсем отчаялась, как вдруг мне на помощь пришла какая-то незнакомая женщина, проходившая мимо…" timeout 60.0
        assert "Я понятия не имела, где я, и уже совсем отчаялась, как вдруг мне на помощь пришла какая-то незнакомая женщина, проходившая мимо…"
    testcase d_0769:
        description "chapters/1/script-ch1_6.rpy:282 Но…?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Но…?" timeout 60.0
        assert "Но…?"
    testcase d_0770:
        description "chapters/1/script-ch1_6.rpy:285 Меня заперли в комнате с замком и просто ост"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Меня заперли в комнате с замком и просто оставили там…" timeout 60.0
        assert "Меня заперли в комнате с замком и просто оставили там…"
    testcase d_0771:
        description "chapters/1/script-ch1_6.rpy:289 Ну надо же. Довольно мрачная история…"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ну надо же. Довольно мрачная история…" timeout 60.0
        assert "Ну надо же. Довольно мрачная история…"
    testcase d_0772:
        description "chapters/1/script-ch1_6.rpy:293 В принципе, логично было бы предположить, чт"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "В принципе, логично было бы предположить, что та женщина — маг, призвавший эту девушку. Но я не то чтобы я была полностью уверена." timeout 60.0
        assert "В принципе, логично было бы предположить, что та женщина — маг, призвавший эту девушку. Но я не то чтобы я была полностью уверена."
    testcase d_0773:
        description "chapters/1/script-ch1_6.rpy:296 Пока меня держали взаперти, я ждала подходящ"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Пока меня держали взаперти, я ждала подходящего случая и в итоге смогла сбежать. Однако…" timeout 60.0
        assert "Пока меня держали взаперти, я ждала подходящего случая и в итоге смогла сбежать. Однако…"
    testcase d_0774:
        description "chapters/1/script-ch1_6.rpy:300 Ни знакомых, ни пристанища… Ты просто скитал"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ни знакомых, ни пристанища… Ты просто скиталась наугад, и, наверное, в конце концов просто рухнула от бессилия." timeout 60.0
        assert "Ни знакомых, ни пристанища… Ты просто скиталась наугад, и, наверное, в конце концов просто рухнула от бессилия."
    testcase d_0775:
        description "chapters/1/script-ch1_6.rpy:303 Д-да."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Д-да." timeout 60.0
        assert "Д-да."
    testcase d_0776:
        description "chapters/1/script-ch1_6.rpy:307 Выходит, это вы двое выручили её в тот момен"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Выходит, это вы двое выручили её в тот момент. Какая же ей удача выпала, честное слово." timeout 60.0
        assert "Выходит, это вы двое выручили её в тот момент. Какая же ей удача выпала, честное слово."
    testcase d_0777:
        description "chapters/1/script-ch1_6.rpy:316 Угх… Хирага-кун!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Угх… Хирага-кун!" timeout 60.0
        assert "Угх… Хирага-кун!"
    testcase d_0778:
        description "chapters/1/script-ch1_6.rpy:319 Ого!?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ого!?" timeout 60.0
        assert "Ого!?"
    testcase d_0779:
        description "chapters/1/script-ch1_6.rpy:323 Ва!?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ва!?" timeout 60.0
        assert "Ва!?"
    testcase d_0780:
        description "chapters/1/script-ch1_6.rpy:329 Ч-что это значит?! Почему ты внезапно вцепил"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ч-что это значит?! Почему ты внезапно вцепилась в моего фамильяра?! Отстань от него!" timeout 60.0
        assert "Ч-что это значит?! Почему ты внезапно вцепилась в моего фамильяра?! Отстань от него!"
    testcase d_0781:
        description "chapters/1/script-ch1_6.rpy:332 Фамильяр? Какой еще фамильяр? Хирага-кун — с"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Фамильяр? Какой еще фамильяр? Хирага-кун — самый настоящий человек!" timeout 60.0
        assert "Фамильяр? Какой еще фамильяр? Хирага-кун — самый настоящий человек!"
    testcase d_0782:
        description "chapters/1/script-ch1_6.rpy:335 Как вы смеете обзывать его каким-то там фами"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Как вы смеете обзывать его каким-то там фамильяром?! Вы сами-то кто такая?!" timeout 60.0
        assert "Как вы смеете обзывать его каким-то там фамильяром?! Вы сами-то кто такая?!"
    testcase d_0783:
        description "chapters/1/script-ch1_6.rpy:339 Угх!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Угх!" timeout 60.0
        assert "Угх!"
    testcase d_0784:
        description "chapters/1/script-ch1_6.rpy:343 Ну, обычно никто и не подумает, что человека"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ну, обычно никто и не подумает, что человека используют в качестве фамильяра." timeout 60.0
        assert "Ну, обычно никто и не подумает, что человека используют в качестве фамильяра."
    testcase d_0785:
        description "chapters/1/script-ch1_6.rpy:347 Посторонним молчать!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Посторонним молчать!" timeout 60.0
        assert "Посторонним молчать!"
    testcase d_0786:
        description "chapters/1/script-ch1_6.rpy:351 Ну, это очень особый случай, но… я призвала "
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ну, это очень особый случай, но… я призвала Сайто заклинанием призыва фамильяра и заключила с ним контракт." timeout 60.0
        assert "Ну, это очень особый случай, но… я призвала Сайто заклинанием призыва фамильяра и заключила с ним контракт."
    testcase d_0787:
        description "chapters/1/script-ch1_6.rpy:354 Вот почему, несмотря на то что Сайто — челов"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Вот почему, несмотря на то что Сайто — человек, он является моим фамильяром. Видишь? На его левой руке стоит метка фамильяра." timeout 60.0
        assert "Вот почему, несмотря на то что Сайто — человек, он является моим фамильяром. Видишь? На его левой руке стоит метка фамильяра."
    testcase d_0788:
        description "chapters/1/script-ch1_6.rpy:358 …Это-то я понимаю."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "…Это-то я понимаю." timeout 60.0
        assert "…Это-то я понимаю."
    testcase d_0789:
        description "chapters/1/script-ch1_6.rpy:362 Я это понимаю, но… У вас нет права мешать мн"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Я это понимаю, но… У вас нет права мешать мне обнимать Хирагу-куна!" timeout 60.0
        assert "Я это понимаю, но… У вас нет права мешать мне обнимать Хирагу-куна!"
    testcase d_0790:
        description "chapters/1/script-ch1_6.rpy:369 Хирага-кун — это единственный знакомый, кото"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Хирага-кун — это единственный знакомый, которого я встретила с тех пор, как попала в этот мир! Что плохого в том, чтобы радоваться встрече?!" timeout 60.0
        assert "Хирага-кун — это единственный знакомый, которого я встретила с тех пор, как попала в этот мир! Что плохого в том, чтобы радоваться встрече?!"
    testcase d_0791:
        description "chapters/1/script-ch1_6.rpy:373 Н-ну, это не то чтобы плохо. Проблема именно"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Н-ну, это не то чтобы плохо. Проблема именно в том, как ты это выражаешь…" timeout 60.0
        assert "Н-ну, это не то чтобы плохо. Проблема именно в том, как ты это выражаешь…"
    testcase d_0792:
        description "chapters/1/script-ch1_6.rpy:376 Что плохого в объятиях?! Это просто ненормал"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Что плохого в объятиях?! Это просто ненормально — так вспыхивать гневом лишь от того, что кто-то обнял твоего фамильяра!" timeout 60.0
        assert "Что плохого в объятиях?! Это просто ненормально — так вспыхивать гневом лишь от того, что кто-то обнял твоего фамильяра!"
    testcase d_0793:
        description "chapters/1/script-ch1_6.rpy:380 Кстати, ты можешь звать меня Харуной, Хирага"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Кстати, ты можешь звать меня Харуной, Хирага-кун." timeout 60.0
        assert "Кстати, ты можешь звать меня Харуной, Хирага-кун."
    testcase d_0794:
        description "chapters/1/script-ch1_6.rpy:384 Ох, да… Харуна, понятно…"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ох, да… Харуна, понятно…" timeout 60.0
        assert "Ох, да… Харуна, понятно…"
    testcase d_0795:
        description "chapters/1/script-ch1_6.rpy:388 Что—?!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Что—?!" timeout 60.0
        assert "Что—?!"
    testcase d_0796:
        description "chapters/1/script-ch1_6.rpy:392 Ну да, в этом есть резон. В конце концов, не"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ну да, в этом есть резон. В конце концов, неважно, кто обнимет Дорогого, ведь это в этом нет ничего плохого!" timeout 60.0
        assert "Ну да, в этом есть резон. В конце концов, неважно, кто обнимет Дорогого, ведь это в этом нет ничего плохого!"
    testcase d_0797:
        description "chapters/1/script-ch1_6.rpy:400 А?!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "А?!" timeout 60.0
        assert "А?!"
    testcase d_0798:
        description "chapters/1/script-ch1_6.rpy:403 Во-о-от, вот так."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Во-о-от, вот так." timeout 60.0
        assert "Во-о-от, вот так."
    testcase d_0799:
        description "chapters/1/script-ch1_6.rpy:406 К-к-как это—?!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "К-к-как это—?!" timeout 60.0
        assert "К-к-как это—?!"
    testcase d_0800:
        description "chapters/1/script-ch1_6.rpy:409 Я-я тоже не проиграю!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Я-я тоже не проиграю!" timeout 60.0
        assert "Я-я тоже не проиграю!"
    testcase d_0801:
        description "chapters/1/script-ch1_6.rpy:418 Оха!?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Оха!?" timeout 60.0
        assert "Оха!?"
    testcase d_0802:
        description "chapters/1/script-ch1_6.rpy:420 Ч-что это за ситуация!? Меня окружило что-то"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ч-что это за ситуация!? Меня окружило что-то мягкое и тёплое… Да что же это такое…!" timeout 60.0
        assert "Ч-что это за ситуация!? Меня окружило что-то мягкое и тёплое… Да что же это такое…!"
    testcase d_0803:
        description "chapters/1/script-ch1_6.rpy:423 …Картина ада."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "…Картина ада." timeout 60.0
        assert "…Картина ада."
    testcase d_0804:
        description "chapters/1/script-ch1_6.rpy:426 Ах! Табита, когда ты успела оказаться в углу"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ах! Табита, когда ты успела оказаться в углу комнаты!?" timeout 60.0
        assert "Ах! Табита, когда ты успела оказаться в углу комнаты!?"
    testcase d_0805:
        description "chapters/1/script-ch1_6.rpy:429 …Сайто. Прошу тебя, отойди от этих женщин не"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "…Сайто. Прошу тебя, отойди от этих женщин немедленно." timeout 60.0
        assert "…Сайто. Прошу тебя, отойди от этих женщин немедленно."
    testcase d_0806:
        description "chapters/1/script-ch1_6.rpy:432 Велит отойти…"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Велит отойти…" timeout 60.0
        assert "Велит отойти…"
    testcase d_0807:
        description "chapters/1/script-ch1_6.rpy:437 Да, уже иду."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Да, уже иду." timeout 60.0
        assert "Да, уже иду."
    testcase d_0808:
        description "chapters/1/script-ch1_6.rpy:441 Нет! Я так рада, что наконец-то встретилась "
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Нет! Я так рада, что наконец-то встретилась с Хирагой-куном, и вот…!" timeout 60.0
        assert "Нет! Я так рада, что наконец-то встретилась с Хирагой-куном, и вот…!"
    testcase d_0809:
        description "chapters/1/script-ch1_6.rpy:447 Отойти сейчас — значит проиграть!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Отойти сейчас — значит проиграть!" timeout 60.0
        assert "Отойти сейчас — значит проиграть!"
    testcase d_0810:
        description "chapters/1/script-ch1_6.rpy:453 О-хо-хо! Попробуй вырваться, если сможешь! Н"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "О-хо-хо! Попробуй вырваться, если сможешь! Ну же, гляди!" timeout 60.0
        assert "О-хо-хо! Попробуй вырваться, если сможешь! Ну же, гляди!"
    testcase d_0811:
        description "chapters/1/script-ch1_6.rpy:459 Ого! Моё лицо и тело окутаны чем-то мягким, "
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ого! Моё лицо и тело окутаны чем-то мягким, как маршмеллоу, и это никак не проходит!" timeout 60.0
        assert "Ого! Моё лицо и тело окутаны чем-то мягким, как маршмеллоу, и это никак не проходит!"
    testcase d_0812:
        description "chapters/1/script-ch1_6.rpy:463 Фу-фу-фу, фу-фу-фу… Понятно. Значит, ты соби"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Фу-фу-фу, фу-фу-фу… Понятно. Значит, ты собираешься бесстыдно принять это как есть, Сайто?" timeout 60.0
        assert "Фу-фу-фу, фу-фу-фу… Понятно. Значит, ты собираешься бесстыдно принять это как есть, Сайто?"
    testcase d_0813:
        description "chapters/1/script-ch1_6.rpy:467 Нет, это невозможно, хозяйка."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Нет, это невозможно, хозяйка." timeout 60.0
        assert "Нет, это невозможно, хозяйка."
    testcase d_0814:
        description "chapters/1/script-ch1_6.rpy:474 Да нет же, присмотрись! Я бы и рад отойти, д"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Да нет же, присмотрись! Я бы и рад отойти, да вот только пошевелиться не могу!" timeout 60.0
        assert "Да нет же, присмотрись! Я бы и рад отойти, да вот только пошевелиться не могу!"
    testcase d_0815:
        description "chapters/1/script-ch1_6.rpy:477 Хирага-кун…~"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Хирага-кун…~" timeout 60.0
        assert "Хирага-кун…~"
    testcase d_0816:
        description "chapters/1/script-ch1_6.rpy:481 Сайто-сан!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Сайто-сан!" timeout 60.0
        assert "Сайто-сан!"
    testcase d_0817:
        description "chapters/1/script-ch1_6.rpy:485 Вальер. Ты проиграла. Теперь тут нет ни мале"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Вальер. Ты проиграла. Теперь тут нет ни малейшего пространства, чтобы к нему прижаться." timeout 60.0
        assert "Вальер. Ты проиграла. Теперь тут нет ни малейшего пространства, чтобы к нему прижаться."
    testcase d_0818:
        description "chapters/1/script-ch1_6.rpy:490 Ф-фуфуфу, фуфуфу… Ах, вот оно что. Так Сайто"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ф-фуфуфу, фуфуфу… Ах, вот оно что. Так Сайто, значит, вовсе не собирается вырываться?" timeout 60.0
        assert "Ф-фуфуфу, фуфуфу… Ах, вот оно что. Так Сайто, значит, вовсе не собирается вырываться?"
    testcase d_0819:
        description "chapters/1/script-ch1_6.rpy:493 Да нет же, дело не в том, что я не вырываюсь"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Да нет же, дело не в том, что я не вырываюсь, а в том, что меня не отпускают!" timeout 60.0
        assert "Да нет же, дело не в том, что я не вырываюсь, а в том, что меня не отпускают!"
    testcase d_0820:
        description "chapters/1/script-ch1_6.rpy:496 Все с тобой ясно!!! Силой оторву от них!!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Все с тобой ясно!!! Силой оторву от них!!" timeout 60.0
        assert "Все с тобой ясно!!! Силой оторву от них!!"
    testcase d_0821:
        description "chapters/1/script-ch1_6.rpy:499 Эй, погоди! Если ты применишь здесь магию…!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Эй, погоди! Если ты применишь здесь магию…!" timeout 60.0
        assert "Эй, погоди! Если ты применишь здесь магию…!"
    testcase d_0822:
        description "chapters/1/script-ch1_6.rpy:502 Отговорки не принимаются!!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Отговорки не принимаются!!" timeout 60.0
        assert "Отговорки не принимаются!!"
    testcase d_0823:
        description "chapters/1/script-ch1_6.rpy:510 Гвааах!!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Гвааах!!" timeout 60.0
        assert "Гвааах!!"
    testcase d_0824:
        description "chapters/1/script-ch1_6.rpy:516 Ущерб колоссальный…"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "Ущерб колоссальный…" timeout 60.0
        assert "Ущерб колоссальный…"
    testcase d_0825:
        description "chapters/1/script-ch1_7.rpy:5 Ну так? Что, собственно, здесь произошло?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ну так? Что, собственно, здесь произошло?" timeout 60.0
        assert "Ну так? Что, собственно, здесь произошло?"
    testcase d_0826:
        description "chapters/1/script-ch1_7.rpy:9 Пусть это и всего лишь флигель, но полное ра"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Пусть это и всего лишь флигель, но полное разрушение одной из комнат — дело и впрямь серьезное." timeout 60.0
        assert "Пусть это и всего лишь флигель, но полное разрушение одной из комнат — дело и впрямь серьезное."
    testcase d_0827:
        description "chapters/1/script-ch1_7.rpy:13 …"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0828:
        description "chapters/1/script-ch1_7.rpy:16 …"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0829:
        description "chapters/1/script-ch1_7.rpy:20 …"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0830:
        description "chapters/1/script-ch1_7.rpy:23 …"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0831:
        description "chapters/1/script-ch1_7.rpy:26 …"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0832:
        description "chapters/1/script-ch1_7.rpy:30 …"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0833:
        description "chapters/1/script-ch1_7.rpy:34 Если вы будете молчать, я так ничего и не уз"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Если вы будете молчать, я так ничего и не узнаю." timeout 60.0
        assert "Если вы будете молчать, я так ничего и не узнаю."
    testcase d_0834:
        description "chapters/1/script-ch1_7.rpy:36 Даже если Вы так говорите…"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Даже если Вы так говорите…" timeout 60.0
        assert "Даже если Вы так говорите…"
    testcase d_0835:
        description "chapters/1/script-ch1_7.rpy:37 Если я попытаюсь сказать правду, то выдам Ха"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Если я попытаюсь сказать правду, то выдам Харуну, так что мне просто нечего сказать…" timeout 60.0
        assert "Если я попытаюсь сказать правду, то выдам Харуну, так что мне просто нечего сказать…"
    testcase d_0836:
        description "chapters/1/script-ch1_7.rpy:40 Судя по разгрому в комнате… Да, так оно и ес"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Судя по разгрому в комнате… Да, так оно и есть… Что же всё-таки случилось, мадемуазель Вальер?" timeout 60.0
        assert "Судя по разгрому в комнате… Да, так оно и есть… Что же всё-таки случилось, мадемуазель Вальер?"
    testcase d_0837:
        description "chapters/1/script-ch1_7.rpy:44 Да! Эм, ну…"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Да! Эм, ну…" timeout 60.0
        assert "Да! Эм, ну…"
    testcase d_0838:
        description "chapters/1/script-ch1_7.rpy:46 Хм, как и следовало ожидать от директора."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Хм, как и следовало ожидать от директора." timeout 60.0
        assert "Хм, как и следовало ожидать от директора."
    testcase d_0839:
        description "chapters/1/script-ch1_7.rpy:47 Вы с первого взгляда догадались, что магия, "
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Вы с первого взгляда догадались, что магия, разрушившая комнату Сиесты, принадлежала Луизе, и теперь пытаетесь получить от неё объяснение или признание!" timeout 60.0
        assert "Вы с первого взгляда догадались, что магия, разрушившая комнату Сиесты, принадлежала Луизе, и теперь пытаетесь получить от неё объяснение или признание!"
    testcase d_0840:
        description "chapters/1/script-ch1_7.rpy:50 Во время магического эксперимента магия случ"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Во время магического эксперимента магия случайно вышла из-под контроля, и произошел взрыв." timeout 60.0
        assert "Во время магического эксперимента магия случайно вышла из-под контроля, и произошел взрыв."
    testcase d_0841:
        description "chapters/1/script-ch1_7.rpy:54 Ха?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0842:
        description "chapters/1/script-ch1_7.rpy:58 Сайто!? Что-то не так?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Сайто!? Что-то не так?" timeout 60.0
        assert "Сайто!? Что-то не так?"
    testcase d_0843:
        description "chapters/1/script-ch1_7.rpy:62 Нет, ничего."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Нет, ничего." timeout 60.0
        assert "Нет, ничего."
    testcase d_0844:
        description "chapters/1/script-ch1_7.rpy:64 Ну, это верно. Она ведь не может заявить: «Я"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ну, это верно. Она ведь не может заявить: «Я из-за какой-то необъяснимой ревности позволила магии выйти из-под контроля»." timeout 60.0
        assert "Ну, это верно. Она ведь не может заявить: «Я из-за какой-то необъяснимой ревности позволила магии выйти из-под контроля»."
    testcase d_0845:
        description "chapters/1/script-ch1_7.rpy:68 Хм… эксперимент, да? И вы все тоже в нём уча"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Хм… эксперимент, да? И вы все тоже в нём участвовали?" timeout 60.0
        assert "Хм… эксперимент, да? И вы все тоже в нём участвовали?"
    testcase d_0846:
        description "chapters/1/script-ch1_7.rpy:72 Д-да."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Д-да." timeout 60.0
        assert "Д-да."
    testcase d_0847:
        description "chapters/1/script-ch1_7.rpy:76 А, я просто была наблюдателем."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "А, я просто была наблюдателем." timeout 60.0
        assert "А, я просто была наблюдателем."
    testcase d_0848:
        description "chapters/1/script-ch1_7.rpy:79 Тоже самое."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Тоже самое." timeout 60.0
        assert "Тоже самое."
    testcase d_0849:
        description "chapters/1/script-ch1_7.rpy:83 Ну, я…"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ну, я…" timeout 60.0
        assert "Ну, я…"
    testcase d_0850:
        description "chapters/1/script-ch1_7.rpy:87 Ах… Тебе не обязательно мучиться, придумывая"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ах… Тебе не обязательно мучиться, придумывая оправдания тому, почему ты предоставила это помещение." timeout 60.0
        assert "Ах… Тебе не обязательно мучиться, придумывая оправдания тому, почему ты предоставила это помещение."
    testcase d_0851:
        description "chapters/1/script-ch1_7.rpy:89 Мне почему-то кажется, что директор в курсе "
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Мне почему-то кажется, что директор в курсе всего и притворяется, будто ничего не знает… Впрочем, так даже лучше." timeout 60.0
        assert "Мне почему-то кажется, что директор в курсе всего и притворяется, будто ничего не знает… Впрочем, так даже лучше."
    testcase d_0852:
        description "chapters/1/script-ch1_7.rpy:92 Мне и впрямь весьма любопытно, какого рода э"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Мне и впрямь весьма любопытно, какого рода эксперимент проводился…" timeout 60.0
        assert "Мне и впрямь весьма любопытно, какого рода эксперимент проводился…"
    testcase d_0853:
        description "chapters/1/script-ch1_7.rpy:95 Впрочем, если бы это был учебный корпус, это"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Впрочем, если бы это был учебный корпус, это еще куда ни шло, но крушить частную комнату простолюдина — дело не похвальное." timeout 60.0
        assert "Впрочем, если бы это был учебный корпус, это еще куда ни шло, но крушить частную комнату простолюдина — дело не похвальное."
    testcase d_0854:
        description "chapters/1/script-ch1_7.rpy:99 И-извините."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "И-извините." timeout 60.0
        assert "И-извините."
    testcase d_0855:
        description "chapters/1/script-ch1_7.rpy:103 Ну, бог с ним. Коль речь о магических экспер"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ну, бог с ним. Коль речь о магических экспериментах — это ведь прямой долг ученика." timeout 60.0
        assert "Ну, бог с ним. Коль речь о магических экспериментах — это ведь прямой долг ученика."
    testcase d_0856:
        description "chapters/1/script-ch1_7.rpy:106 Академия возьмет на себя расходы по ремонту "
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Академия возьмет на себя расходы по ремонту комнаты. Впредь будь внимательнее." timeout 60.0
        assert "Академия возьмет на себя расходы по ремонту комнаты. Впредь будь внимательнее."
    testcase d_0857:
        description "chapters/1/script-ch1_7.rpy:110 Д-да! Большое спасибо!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Д-да! Большое спасибо!" timeout 60.0
        assert "Д-да! Большое спасибо!"
    testcase d_0858:
        description "chapters/1/script-ch1_7.rpy:112 Ну и слава богу…"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ну и слава богу…" timeout 60.0
        assert "Ну и слава богу…"
    testcase d_0859:
        description "chapters/1/script-ch1_7.rpy:115 Эм… господин директор. Как мне поступить, по"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Эм… господин директор. Как мне поступить, пока идет ремонт?" timeout 60.0
        assert "Эм… господин директор. Как мне поступить, пока идет ремонт?"
    testcase d_0860:
        description "chapters/1/script-ch1_7.rpy:119 Хм? И то верно… Я как-то не подумал об этом."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Хм? И то верно… Я как-то не подумал об этом." timeout 60.0
        assert "Хм? И то верно… Я как-то не подумал об этом."
    testcase d_0861:
        description "chapters/1/script-ch1_7.rpy:121 В таком случае…"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "В таком случае…" timeout 60.0
        assert "В таком случае…"
    testcase d_0862:
        description "chapters/1/script-ch1_7.rpy:127 Нельзя ли как-то решить этот вопрос, господи"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Нельзя ли как-то решить этот вопрос, господин директор?" timeout 60.0
        assert "Нельзя ли как-то решить этот вопрос, господин директор?"
    testcase d_0863:
        description "chapters/1/script-ch1_7.rpy:130 Хм. Посмотрим…"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Хм. Посмотрим…" timeout 60.0
        assert "Хм. Посмотрим…"
    testcase d_0864:
        description "chapters/1/script-ch1_7.rpy:134 Могу ли я принять это решение?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Могу ли я принять это решение?" timeout 60.0
        assert "Могу ли я принять это решение?"
    testcase d_0865:
        description "chapters/1/script-ch1_7.rpy:138 Ах, да. Прошу вас."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ах, да. Прошу вас." timeout 60.0
        assert "Ах, да. Прошу вас."
    testcase d_0866:
        description "chapters/1/script-ch1_7.rpy:141 Мадемуазель Вальер. До окончания ремонтных р"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Мадемуазель Вальер. До окончания ремонтных работ извольте заботиться о ней в своей комнате." timeout 60.0
        assert "Мадемуазель Вальер. До окончания ремонтных работ извольте заботиться о ней в своей комнате."
    testcase d_0867:
        description "chapters/1/script-ch1_7.rpy:145 Ха?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0868:
        description "chapters/1/script-ch1_7.rpy:149 П-постойте, Старый Осман! Это уж слишком, эт"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "П-постойте, Старый Осман! Это уж слишком, это просто…!" timeout 60.0
        assert "П-постойте, Старый Осман! Это уж слишком, это просто…!"
    testcase d_0869:
        description "chapters/1/script-ch1_7.rpy:152 Хм? Разве в этом есть какая-то проблема?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Хм? Разве в этом есть какая-то проблема?" timeout 60.0
        assert "Хм? Разве в этом есть какая-то проблема?"
    testcase d_0870:
        description "chapters/1/script-ch1_7.rpy:156 Э, это…"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Э, это…" timeout 60.0
        assert "Э, это…"
    testcase d_0871:
        description "chapters/1/script-ch1_7.rpy:159 Что ж, рассматривай это как дополнительные у"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Что ж, рассматривай это как дополнительные уроки до завершения ремонтных работ." timeout 60.0
        assert "Что ж, рассматривай это как дополнительные уроки до завершения ремонтных работ."
    testcase d_0872:
        description "chapters/1/script-ch1_7.rpy:162 …Поняла."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "…Поняла." timeout 60.0
        assert "…Поняла."
    testcase d_0873:
        description "chapters/1/script-ch1_7.rpy:167 А не подойдет ли комната Кирхе?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "А не подойдет ли комната Кирхе?" timeout 60.0
        assert "А не подойдет ли комната Кирхе?"
    testcase d_0874:
        description "chapters/1/script-ch1_7.rpy:172 А, моя комната?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "А, моя комната?" timeout 60.0
        assert "А, моя комната?"
    testcase d_0875:
        description "chapters/1/script-ch1_7.rpy:176 Хм, вариант неплохой, но не слишком ли сильн"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Хм, вариант неплохой, но не слишком ли сильное испытание неё?" timeout 60.0
        assert "Хм, вариант неплохой, но не слишком ли сильное испытание неё?"
    testcase d_0876:
        description "chapters/1/script-ch1_7.rpy:180 Э? Э? Э-э?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Э? Э? Э-э?" timeout 60.0
        assert "Э? Э? Э-э?"
    testcase d_0877:
        description "chapters/1/script-ch1_7.rpy:184 …Кирхе."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "…Кирхе." timeout 60.0
        assert "…Кирхе."
    testcase d_0878:
        description "chapters/1/script-ch1_7.rpy:188 А? Что не так, Табита?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "А? Что не так, Табита?" timeout 60.0
        assert "А? Что не так, Табита?"
    testcase d_0879:
        description "chapters/1/script-ch1_7.rpy:191 …"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0880:
        description "chapters/1/script-ch1_7.rpy:194 Ой, да. Извините. Моя комната — это определе"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ой, да. Извините. Моя комната — это определенно не лучшая идея." timeout 60.0
        assert "Ой, да. Извините. Моя комната — это определенно не лучшая идея."
    testcase d_0881:
        description "chapters/1/script-ch1_7.rpy:198 Э, неужели?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Э, неужели?" timeout 60.0
        assert "Э, неужели?"
    testcase d_0882:
        description "chapters/1/script-ch1_7.rpy:201 Полагаю, этой девушке будет куда приятнее в "
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Полагаю, этой девушке будет куда приятнее в комнате Луизы, чем в моей, верно?" timeout 60.0
        assert "Полагаю, этой девушке будет куда приятнее в комнате Луизы, чем в моей, верно?"
    testcase d_0883:
        description "chapters/1/script-ch1_7.rpy:205 Ха?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0884:
        description "chapters/1/script-ch1_7.rpy:208 Эй, Кирхе! О чём ты говоришь?!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Эй, Кирхе! О чём ты говоришь?!" timeout 60.0
        assert "Эй, Кирхе! О чём ты говоришь?!"
    testcase d_0885:
        description "chapters/1/script-ch1_7.rpy:212 Д-д-да, верно, Кирхе! В комнате Луизы ведь е"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Д-д-да, верно, Кирхе! В комнате Луизы ведь есть и я!?" timeout 60.0
        assert "Д-д-да, верно, Кирхе! В комнате Луизы ведь есть и я!?"
    testcase d_0886:
        description "chapters/1/script-ch1_7.rpy:215 А, я совершенно не против, скорее, это именн"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "А, я совершенно не против, скорее, это именно то, чего я желаю! Но действительно ли это допустимо?" timeout 60.0
        assert "А, я совершенно не против, скорее, это именно то, чего я желаю! Но действительно ли это допустимо?"
    testcase d_0887:
        description "chapters/1/script-ch1_7.rpy:219 Ничего, ничего. Ведь это Луиза разрушила тво"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ничего, ничего. Ведь это Луиза разрушила твою комнату. Ей полагается взять на себя ответственность." timeout 60.0
        assert "Ничего, ничего. Ведь это Луиза разрушила твою комнату. Ей полагается взять на себя ответственность."
    testcase d_0888:
        description "chapters/1/script-ch1_7.rpy:223 Это совершенно другой вопрос!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Это совершенно другой вопрос!" timeout 60.0
        assert "Это совершенно другой вопрос!"
    testcase d_0889:
        description "chapters/1/script-ch1_7.rpy:227 Фу-фу-фу, как же ты наивна, Луиза. Неужели т"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Фу-фу-фу, как же ты наивна, Луиза. Неужели ты всерьез полагаешь, что я остановлюсь лишь из-за того, что это тебе не по нраву?" timeout 60.0
        assert "Фу-фу-фу, как же ты наивна, Луиза. Неужели ты всерьез полагаешь, что я остановлюсь лишь из-за того, что это тебе не по нраву?"
    testcase d_0890:
        description "chapters/1/script-ch1_7.rpy:231 Что ж, аргумент весомый."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Что ж, аргумент весомый." timeout 60.0
        assert "Что ж, аргумент весомый."
    testcase d_0891:
        description "chapters/1/script-ch1_7.rpy:235 Аргумент весомый, но именно поэтому я отказы"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Аргумент весомый, но именно поэтому я отказываюсь наотрез!" timeout 60.0
        assert "Аргумент весомый, но именно поэтому я отказываюсь наотрез!"
    testcase d_0892:
        description "chapters/1/script-ch1_7.rpy:239 Достаточно, мадемуазель Вальер."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Достаточно, мадемуазель Вальер." timeout 60.0
        assert "Достаточно, мадемуазель Вальер."
    testcase d_0893:
        description "chapters/1/script-ch1_7.rpy:242 Ей просто некуда идти, и она в весьма затруд"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ей просто некуда идти, и она в весьма затруднительном положении. Пока не завершится ремонт, тебе надлежит о ней позаботиться." timeout 60.0
        assert "Ей просто некуда идти, и она в весьма затруднительном положении. Пока не завершится ремонт, тебе надлежит о ней позаботиться."
    testcase d_0894:
        description "chapters/1/script-ch1_7.rpy:246 Но…!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Но…!" timeout 60.0
        assert "Но…!"
    testcase d_0895:
        description "chapters/1/script-ch1_7.rpy:249 Что ж, рассматривай это как дополнительные у"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Что ж, рассматривай это как дополнительные уроки до завершения ремонтных работ." timeout 60.0
        assert "Что ж, рассматривай это как дополнительные уроки до завершения ремонтных работ."
    testcase d_0896:
        description "chapters/1/script-ch1_7.rpy:253 Ну вот и всё, так что постарайся."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ну вот и всё, так что постарайся." timeout 60.0
        assert "Ну вот и всё, так что постарайся."
    testcase d_0897:
        description "chapters/1/script-ch1_7.rpy:256 Да! Я буду стараться!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Да! Я буду стараться!" timeout 60.0
        assert "Да! Я буду стараться!"
    testcase d_0898:
        description "chapters/1/script-ch1_7.rpy:259 О чем вы говорите…?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "О чем вы говорите…?" timeout 60.0
        assert "О чем вы говорите…?"
    testcase d_0899:
        description "chapters/1/script-ch1_7.rpy:264 В таком случае, можешь остановиться в моей к"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "В таком случае, можешь остановиться в моей комнате." timeout 60.0
        assert "В таком случае, можешь остановиться в моей комнате."
    testcase d_0900:
        description "chapters/1/script-ch1_7.rpy:268 Ха?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0901:
        description "chapters/1/script-ch1_7.rpy:275 Эй, Сайто! О чём ты говоришь?!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Эй, Сайто! О чём ты говоришь?!" timeout 60.0
        assert "Эй, Сайто! О чём ты говоришь?!"
    testcase d_0902:
        description "chapters/1/script-ch1_7.rpy:280 Но всё действительно нормально?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Но всё действительно нормально?" timeout 60.0
        assert "Но всё действительно нормально?"
    testcase d_0903:
        description "chapters/1/script-ch1_7.rpy:284 Да успокойся, успокойся. Ведь это моя госпож"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Да успокойся, успокойся. Ведь это моя госпожа разнесла комнату Сиесты, правда ведь?" timeout 60.0
        assert "Да успокойся, успокойся. Ведь это моя госпожа разнесла комнату Сиесты, правда ведь?"
    testcase d_0904:
        description "chapters/1/script-ch1_7.rpy:288 Это совсем другое дело! И потом, речь идет о"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Это совсем другое дело! И потом, речь идет о моей комнате, а не о твоей!" timeout 60.0
        assert "Это совсем другое дело! И потом, речь идет о моей комнате, а не о твоей!"
    testcase d_0905:
        description "chapters/1/script-ch1_7.rpy:291 Ну, можно и так сказать."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ну, можно и так сказать." timeout 60.0
        assert "Ну, можно и так сказать."
    testcase d_0906:
        description "chapters/1/script-ch1_7.rpy:295 И с чего это ты так спокойно рассуждаешь! Хо"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "И с чего это ты так спокойно рассуждаешь! Хозяйка этой комнаты — я! А ты всего лишь фамильяр!" timeout 60.0
        assert "И с чего это ты так спокойно рассуждаешь! Хозяйка этой комнаты — я! А ты всего лишь фамильяр!"
    testcase d_0907:
        description "chapters/1/script-ch1_7.rpy:298 Мой фамильяр не должен приводить в комнату д"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Мой фамильяр не должен приводить в комнату других людей без моего разрешения!" timeout 60.0
        assert "Мой фамильяр не должен приводить в комнату других людей без моего разрешения!"
    testcase d_0908:
        description "chapters/1/script-ch1_7.rpy:302 Достаточно, мадемуазель Вальер."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Достаточно, мадемуазель Вальер." timeout 60.0
        assert "Достаточно, мадемуазель Вальер."
    testcase d_0909:
        description "chapters/1/script-ch1_7.rpy:305 Ей просто некуда идти, и она в весьма затруд"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Ей просто некуда идти, и она в весьма затруднительном положении. Пока не завершится ремонт, тебе надлежит о ней позаботиться." timeout 60.0
        assert "Ей просто некуда идти, и она в весьма затруднительном положении. Пока не завершится ремонт, тебе надлежит о ней позаботиться."
    testcase d_0910:
        description "chapters/1/script-ch1_7.rpy:309 Но…!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Но…!" timeout 60.0
        assert "Но…!"
    testcase d_0911:
        description "chapters/1/script-ch1_7.rpy:312 Что ж, рассматривай это как дополнительные у"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Что ж, рассматривай это как дополнительные уроки до завершения ремонтных работ." timeout 60.0
        assert "Что ж, рассматривай это как дополнительные уроки до завершения ремонтных работ."
    testcase d_0912:
        description "chapters/1/script-ch1_7.rpy:314 …Поняла."
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "…Поняла." timeout 60.0
        assert "…Поняла."
    testcase d_0913:
        description "chapters/1/script-ch1_7.rpy:319 Э-эм, простите! Знаю, что веду себя непрошен"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Э-эм, простите! Знаю, что веду себя непрошено, но прошу вашей поддержки. Сайто-сан! Мадемуазель Вальер!" timeout 60.0
        assert "Э-эм, простите! Знаю, что веду себя непрошено, но прошу вашей поддержки. Сайто-сан! Мадемуазель Вальер!"
    testcase d_0914:
        description "chapters/1/script-ch1_7.rpy:323 О, а… взаимно…"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "О, а… взаимно…" timeout 60.0
        assert "О, а… взаимно…"
    testcase d_0915:
        description "chapters/1/script-ch1_7.rpy:326 …"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0916:
        description "chapters/1/script-ch1_7.rpy:328 Надеюсь, обойдется без происшествий…"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "Надеюсь, обойдется без происшествий…" timeout 60.0
        assert "Надеюсь, обойдется без происшествий…"
    testcase d_0917:
        description "chapters/1/script-ch1_8.rpy:6 Оя? Говорят, вас четверых вызвал директор ак"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Оя? Говорят, вас четверых вызвал директор академии. Что же у вас стряслось?" timeout 60.0
        assert "Оя? Говорят, вас четверых вызвал директор академии. Что же у вас стряслось?"
    testcase d_0918:
        description "chapters/1/script-ch1_8.rpy:9 Гиш — одноклассник Луизы. Специалист по маги"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Гиш — одноклассник Луизы. Специалист по магии земли. Его прозвище — «Бронзовый Гиш" timeout 60.0
        assert "Гиш — одноклассник Луизы. Специалист по магии земли. Его прозвище — «Бронзовый Гиш"
    testcase d_0919:
        description "chapters/1/script-ch1_8.rpy:10 Он типичный плейбой и позёр, но как-то не вы"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Он типичный плейбой и позёр, но как-то не выходит его ненавидеть." timeout 60.0
        assert "Он типичный плейбой и позёр, но как-то не выходит его ненавидеть."
    testcase d_0920:
        description "chapters/1/script-ch1_8.rpy:14 Слушай… Произошел несчастный случай."
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Слушай… Произошел несчастный случай." timeout 60.0
        assert "Слушай… Произошел несчастный случай."
    testcase d_0921:
        description "chapters/1/script-ch1_8.rpy:18 Ах да, точно. Луиза просто по неосторожности"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Ах да, точно. Луиза просто по неосторожности разрушила комнату простолюдина своей магией." timeout 60.0
        assert "Ах да, точно. Луиза просто по неосторожности разрушила комнату простолюдина своей магией."
    testcase d_0922:
        description "chapters/1/script-ch1_8.rpy:22 Ха-ха-ха. Луиза ничуть не изменилась."
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Ха-ха-ха. Луиза ничуть не изменилась." timeout 60.0
        assert "Ха-ха-ха. Луиза ничуть не изменилась."
    testcase d_0923:
        description "chapters/1/script-ch1_8.rpy:26 Чёрт…!"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Чёрт…!" timeout 60.0
        assert "Чёрт…!"
    testcase d_0924:
        description "chapters/1/script-ch1_8.rpy:28 Не может ответить и копит злость внутри. Над"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Не может ответить и копит злость внутри. Надо уносить ноги, пока её не прорвало." timeout 60.0
        assert "Не может ответить и копит злость внутри. Надо уносить ноги, пока её не прорвало."
    testcase d_0925:
        description "chapters/1/script-ch1_8.rpy:31 Кстати, где тот самый простолюдин? Я, Гиш, х"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Кстати, где тот самый простолюдин? Я, Гиш, хотел бы взглянуть на него хоть раз." timeout 60.0
        assert "Кстати, где тот самый простолюдин? Я, Гиш, хотел бы взглянуть на него хоть раз."
    testcase d_0926:
        description "chapters/1/script-ch1_8.rpy:35 …"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0927:
        description "chapters/1/script-ch1_8.rpy:39 Кстати, Монморанси… У меня есть к тебе вопро"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Кстати, Монморанси… У меня есть к тебе вопрос, который я хотела бы задать повторно." timeout 60.0
        assert "Кстати, Монморанси… У меня есть к тебе вопрос, который я хотела бы задать повторно."
    testcase d_0928:
        description "chapters/1/script-ch1_8.rpy:42 Ч-что такое?"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Ч-что такое?" timeout 60.0
        assert "Ч-что такое?"
    testcase d_0929:
        description "chapters/1/script-ch1_8.rpy:46 Отчего же ты избегаешь моего взгляда?"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Отчего же ты избегаешь моего взгляда?" timeout 60.0
        assert "Отчего же ты избегаешь моего взгляда?"
    testcase d_0930:
        description "chapters/1/script-ch1_8.rpy:49 Да нет, так… Просто делаю гимнастику для шеи"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Да нет, так… Просто делаю гимнастику для шеи, вот и всё." timeout 60.0
        assert "Да нет, так… Просто делаю гимнастику для шеи, вот и всё."
    testcase d_0931:
        description "chapters/1/script-ch1_8.rpy:53 Я же велела тебе молчать как следует! Почему"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Я же велела тебе молчать как следует! Почему всё так быстро раскрывается!" timeout 60.0
        assert "Я же велела тебе молчать как следует! Почему всё так быстро раскрывается!"
    testcase d_0932:
        description "chapters/1/script-ch1_8.rpy:57 А-аха-ха… Прости, не сдержалась."
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "А-аха-ха… Прости, не сдержалась." timeout 60.0
        assert "А-аха-ха… Прости, не сдержалась."
    testcase d_0933:
        description "chapters/1/script-ch1_8.rpy:60 Не оправдывайся! Я велела хранить тайну. Есл"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Не оправдывайся! Я велела хранить тайну. Если так пойдет и дальше, добра это не сулит." timeout 60.0
        assert "Не оправдывайся! Я велела хранить тайну. Если так пойдет и дальше, добра это не сулит."
    testcase d_0934:
        description "chapters/1/script-ch1_8.rpy:64 Э, а почему это секрет? Не может быть, чтобы"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Э, а почему это секрет? Не может быть, чтобы прекрасная Монморанси что-то скрывала от меня!" timeout 60.0
        assert "Э, а почему это секрет? Не может быть, чтобы прекрасная Монморанси что-то скрывала от меня!"
    testcase d_0935:
        description "chapters/1/script-ch1_8.rpy:68 Прости меня, Луиза. Я уже жалею, что открыла"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Прости меня, Луиза. Я уже жалею, что открыла рот." timeout 60.0
        assert "Прости меня, Луиза. Я уже жалею, что открыла рот."
    testcase d_0936:
        description "chapters/1/script-ch1_8.rpy:72 А? Разве я сделал тебе что-то плохое!?"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "А? Разве я сделал тебе что-то плохое!?" timeout 60.0
        assert "А? Разве я сделал тебе что-то плохое!?"
    testcase d_0937:
        description "chapters/1/script-ch1_8.rpy:76 Монморанси. Сочувствую тебе."
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Монморанси. Сочувствую тебе." timeout 60.0
        assert "Монморанси. Сочувствую тебе."
    testcase d_0938:
        description "chapters/1/script-ch1_8.rpy:80 И я тоже."
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "И я тоже." timeout 60.0
        assert "И я тоже."
    testcase d_0939:
        description "chapters/1/script-ch1_8.rpy:84 Чтоооо!? Почему вы все ополчились на меня!?"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Чтоооо!? Почему вы все ополчились на меня!?" timeout 60.0
        assert "Чтоооо!? Почему вы все ополчились на меня!?"
    testcase d_0940:
        description "chapters/1/script-ch1_8.rpy:88 Ладно, не будем об этом. Давай потом сходим "
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Ладно, не будем об этом. Давай потом сходим проведать её. Как раз скоро нужно будет проверить её состояние." timeout 60.0
        assert "Ладно, не будем об этом. Давай потом сходим проведать её. Как раз скоро нужно будет проверить её состояние."
    testcase d_0941:
        description "chapters/1/script-ch1_8.rpy:92 Верно. Ну, у меня занятия, так что давайте в"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Верно. Ну, у меня занятия, так что давайте встретимся все вместе, когда они закончатся. Договорились?" timeout 60.0
        assert "Верно. Ну, у меня занятия, так что давайте встретимся все вместе, когда они закончатся. Договорились?"
    testcase d_0942:
        description "chapters/1/script-ch1_8.rpy:95 Меня это устраивает."
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Меня это устраивает." timeout 60.0
        assert "Меня это устраивает."
    testcase d_0943:
        description "chapters/1/script-ch1_8.rpy:99 Меня тоже устраивает."
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Меня тоже устраивает." timeout 60.0
        assert "Меня тоже устраивает."
    testcase d_0944:
        description "chapters/1/script-ch1_8.rpy:103 Договорились."
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Договорились." timeout 60.0
        assert "Договорились."
    testcase d_0945:
        description "chapters/1/script-ch1_8.rpy:104 …"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0946:
        description "chapters/1/script-ch1_8.rpy:108 Меня тоже устраивает… пожалуй."
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Меня тоже устраивает… пожалуй." timeout 60.0
        assert "Меня тоже устраивает… пожалуй."
    testcase d_0947:
        description "chapters/1/script-ch1_8.rpy:110 Эти лекции мне ни к чему. Всё время только п"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Эти лекции мне ни к чему. Всё время только про местную магию и историю." timeout 60.0
        assert "Эти лекции мне ни к чему. Всё время только про местную магию и историю."
    testcase d_0948:
        description "chapters/1/script-ch1_8.rpy:111 Хоть и неудобно перед Луизой, думаю, прогуля"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "Хоть и неудобно перед Луизой, думаю, прогуляюсь немного." timeout 60.0
        assert "Хоть и неудобно перед Луизой, думаю, прогуляюсь немного."
    testcase d_0949:
        description "chapters/1/script-ch1_8.rpy:130 Ни звука… Библиотеки тихие в любом мире."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Ни звука… Библиотеки тихие в любом мире." timeout 60.0
        assert "Ни звука… Библиотеки тихие в любом мире."
    testcase d_0950:
        description "chapters/1/script-ch1_8.rpy:133 О, что это?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "О, что это?" timeout 60.0
        assert "О, что это?"
    testcase d_0951:
        description "chapters/1/script-ch1_8.rpy:137 Йо, Табита."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Йо, Табита." timeout 60.0
        assert "Йо, Табита."
    testcase d_0952:
        description "chapters/1/script-ch1_8.rpy:138 …"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0953:
        description "chapters/1/script-ch1_8.rpy:141 Странно, может, она не расслышала?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Странно, может, она не расслышала?" timeout 60.0
        assert "Странно, может, она не расслышала?"
    testcase d_0954:
        description "chapters/1/script-ch1_8.rpy:144 Эй, Табита!"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Эй, Табита!" timeout 60.0
        assert "Эй, Табита!"
    testcase d_0955:
        description "chapters/1/script-ch1_8.rpy:148 …Молчу."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…Молчу." timeout 60.0
        assert "…Молчу."
    testcase d_0956:
        description "chapters/1/script-ch1_8.rpy:151 А, извини."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "А, извини." timeout 60.0
        assert "А, извини."
    testcase d_0957:
        description "chapters/1/script-ch1_8.rpy:156 …"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0958:
        description "chapters/1/script-ch1_8.rpy:157 Кажется, она снова погрузилась в книгу."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Кажется, она снова погрузилась в книгу." timeout 60.0
        assert "Кажется, она снова погрузилась в книгу."
    testcase d_0959:
        description "chapters/1/script-ch1_8.rpy:160 Табита? Табита-саан, аууу?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Табита? Табита-саан, аууу?" timeout 60.0
        assert "Табита? Табита-саан, аууу?"
    testcase d_0960:
        description "chapters/1/script-ch1_8.rpy:164 …"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0961:
        description "chapters/1/script-ch1_8.rpy:165 Угу. Не реагировать до такой степени — это н"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Угу. Не реагировать до такой степени — это надо уметь." timeout 60.0
        assert "Угу. Не реагировать до такой степени — это надо уметь."
    testcase d_0962:
        description "chapters/1/script-ch1_8.rpy:166 Хотя, что это вообще за книга, раз она так с"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Хотя, что это вообще за книга, раз она так сильно погружена в чтение?" timeout 60.0
        assert "Хотя, что это вообще за книга, раз она так сильно погружена в чтение?"
    testcase d_0963:
        description "chapters/1/script-ch1_8.rpy:170 Интересно, что там написано… Может, заглянут"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Интересно, что там написано… Может, заглянуть ей через плечо?" timeout 60.0
        assert "Интересно, что там написано… Может, заглянуть ей через плечо?"
    testcase d_0964:
        description "chapters/1/script-ch1_8.rpy:173 Ну-ка, ну-ка…?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Ну-ка, ну-ка…?" timeout 60.0
        assert "Ну-ка, ну-ка…?"
    testcase d_0965:
        description "chapters/1/script-ch1_8.rpy:176 …?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0966:
        description "chapters/1/script-ch1_8.rpy:179 Ни слова не могу прочитать."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Ни слова не могу прочитать." timeout 60.0
        assert "Ни слова не могу прочитать."
    testcase d_0967:
        description "chapters/1/script-ch1_8.rpy:180 Точно, я понимаю разговорную речь, но читать"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Точно, я понимаю разговорную речь, но читать текст вообще не умею." timeout 60.0
        assert "Точно, я понимаю разговорную речь, но читать текст вообще не умею."
    testcase d_0968:
        description "chapters/1/script-ch1_8.rpy:184 …Обзор современных теорий и международных ди"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…Обзор современных теорий и международных дискуссий о специальных эффектах, возникающих при сочетании магических систем «ветра» и «огня»." timeout 60.0
        assert "…Обзор современных теорий и международных дискуссий о специальных эффектах, возникающих при сочетании магических систем «ветра» и «огня»."
    testcase d_0969:
        description "chapters/1/script-ch1_8.rpy:187 Э?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0970:
        description "chapters/1/script-ch1_8.rpy:190 …Поэтому тебе бессмысленно это читать."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…Поэтому тебе бессмысленно это читать." timeout 60.0
        assert "…Поэтому тебе бессмысленно это читать."
    testcase d_0971:
        description "chapters/1/script-ch1_8.rpy:193 А-а… Понятно."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "А-а… Понятно." timeout 60.0
        assert "А-а… Понятно."
    testcase d_0972:
        description "chapters/1/script-ch1_8.rpy:194 Мало того что я не умею читать, так это ещё "
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Мало того что я не умею читать, так это ещё и научный труд по магии… Да уж, мне от него точно никакого толку." timeout 60.0
        assert "Мало того что я не умею читать, так это ещё и научный труд по магии… Да уж, мне от него точно никакого толку."
    testcase d_0973:
        description "chapters/1/script-ch1_8.rpy:197 Прости, не хотел мешать."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Прости, не хотел мешать." timeout 60.0
        assert "Прости, не хотел мешать."
    testcase d_0974:
        description "chapters/1/script-ch1_8.rpy:200 …Всё в порядке."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…Всё в порядке." timeout 60.0
        assert "…Всё в порядке."
    testcase d_0975:
        description "chapters/1/script-ch1_8.rpy:203 Что же тут написано… Пожалуй, одолжу-ка это "
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Что же тут написано… Пожалуй, одолжу-ка это на минутку." timeout 60.0
        assert "Что же тут написано… Пожалуй, одолжу-ка это на минутку."
    testcase d_0976:
        description "chapters/1/script-ch1_8.rpy:206 Ну-ка, ну-ка…?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Ну-ка, ну-ка…?" timeout 60.0
        assert "Ну-ка, ну-ка…?"
    testcase d_0977:
        description "chapters/1/script-ch1_8.rpy:209 …"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0978:
        description "chapters/1/script-ch1_8.rpy:215 …?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0979:
        description "chapters/1/script-ch1_8.rpy:218 Что это? Вообще ничего не могу прочитать."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Что это? Вообще ничего не могу прочитать." timeout 60.0
        assert "Что это? Вообще ничего не могу прочитать."
    testcase d_0980:
        description "chapters/1/script-ch1_8.rpy:220 Точно, я понимаю разговорную речь, но читать"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Точно, я понимаю разговорную речь, но читать текст вообще не умею." timeout 60.0
        assert "Точно, я понимаю разговорную речь, но читать текст вообще не умею."
    testcase d_0981:
        description "chapters/1/script-ch1_8.rpy:224 …Обзор современных теорий и международных ди"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…Обзор современных теорий и международных дискуссий о специальных эффектах, возникающих при сочетании магических систем «ветра» и «огня»." timeout 60.0
        assert "…Обзор современных теорий и международных дискуссий о специальных эффектах, возникающих при сочетании магических систем «ветра» и «огня»."
    testcase d_0982:
        description "chapters/1/script-ch1_8.rpy:227 Э?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0983:
        description "chapters/1/script-ch1_8.rpy:230 …Это то, что тебе не обязательно понимать."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…Это то, что тебе не обязательно понимать." timeout 60.0
        assert "…Это то, что тебе не обязательно понимать."
    testcase d_0984:
        description "chapters/1/script-ch1_8.rpy:233 А-а… Понятно."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "А-а… Понятно." timeout 60.0
        assert "А-а… Понятно."
    testcase d_0985:
        description "chapters/1/script-ch1_8.rpy:234 Мало того что я не умею читать, так это ещё "
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Мало того что я не умею читать, так это ещё и научный труд по магии… Да уж, мне от него точно никакого толку." timeout 60.0
        assert "Мало того что я не умею читать, так это ещё и научный труд по магии… Да уж, мне от него точно никакого толку."
    testcase d_0986:
        description "chapters/1/script-ch1_8.rpy:237 Извини, что помешал. Держи, твоя книга."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Извини, что помешал. Держи, твоя книга." timeout 60.0
        assert "Извини, что помешал. Держи, твоя книга."
    testcase d_0987:
        description "chapters/1/script-ch1_8.rpy:240 …"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0988:
        description "chapters/1/script-ch1_8.rpy:241 По её бесстрастному лицу ничего не понять, н"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "По её бесстрастному лицу ничего не понять, но вдруг она злится?" timeout 60.0
        assert "По её бесстрастному лицу ничего не понять, но вдруг она злится?"
    testcase d_0989:
        description "chapters/1/script-ch1_8.rpy:242 Если подумать, выхватить книгу у читающего ч"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Если подумать, выхватить книгу у читающего человека — это ж надо быть грубияном. Неужели я так накосячил?" timeout 60.0
        assert "Если подумать, выхватить книгу у читающего человека — это ж надо быть грубияном. Неужели я так накосячил?"
    testcase d_0990:
        description "chapters/1/script-ch1_8.rpy:245 Может, спросить у Табиты, что там написано?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Может, спросить у Табиты, что там написано?" timeout 60.0
        assert "Может, спросить у Табиты, что там написано?"
    testcase d_0991:
        description "chapters/1/script-ch1_8.rpy:248 Слушай, что же там всё-таки написано?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Слушай, что же там всё-таки написано?" timeout 60.0
        assert "Слушай, что же там всё-таки написано?"
    testcase d_0992:
        description "chapters/1/script-ch1_8.rpy:251 …Это то, что тебе не нужно знать."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…Это то, что тебе не нужно знать." timeout 60.0
        assert "…Это то, что тебе не нужно знать."
    testcase d_0993:
        description "chapters/1/script-ch1_8.rpy:257 ..Эх, пожалуй, ты права. Хотя…"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "..Эх, пожалуй, ты права. Хотя…" timeout 60.0
        assert "..Эх, пожалуй, ты права. Хотя…"
    testcase d_0994:
        description "chapters/1/script-ch1_8.rpy:258 Если подумать, я всё равно не умею читать."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Если подумать, я всё равно не умею читать." timeout 60.0
        assert "Если подумать, я всё равно не умею читать."
    testcase d_0995:
        description "chapters/1/script-ch1_8.rpy:261 Э-э… ты могла бы хотя бы объяснить мне?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Э-э… ты могла бы хотя бы объяснить мне?" timeout 60.0
        assert "Э-э… ты могла бы хотя бы объяснить мне?"
    testcase d_0996:
        description "chapters/1/script-ch1_8.rpy:263 …"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0997:
        description "chapters/1/script-ch1_8.rpy:266 Нельзя?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Нельзя?" timeout 60.0
        assert "Нельзя?"
    testcase d_0998:
        description "chapters/1/script-ch1_8.rpy:270 …Обзор современных теорий и международных ди"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…Обзор современных теорий и международных дискуссий о специальных эффектах, возникающих при сочетании магических систем «ветра» и «огня»." timeout 60.0
        assert "…Обзор современных теорий и международных дискуссий о специальных эффектах, возникающих при сочетании магических систем «ветра» и «огня»."
    testcase d_0999:
        description "chapters/1/script-ch1_8.rpy:273 Э?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_1000:
        description "chapters/1/script-ch1_8.rpy:276 …Поэтому тебе бессмысленно это читать."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…Поэтому тебе бессмысленно это читать." timeout 60.0
        assert "…Поэтому тебе бессмысленно это читать."
    testcase d_1001:
        description "chapters/1/script-ch1_8.rpy:279 А-а… Понятно."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "А-а… Понятно." timeout 60.0
        assert "А-а… Понятно."
    testcase d_1002:
        description "chapters/1/script-ch1_8.rpy:280 Мало того что я не умею читать, так это ещё "
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Мало того что я не умею читать, так это ещё и научный труд по магии… Да уж, мне от него точно никакого толку." timeout 60.0
        assert "Мало того что я не умею читать, так это ещё и научный труд по магии… Да уж, мне от него точно никакого толку."
    testcase d_1003:
        description "chapters/1/script-ch1_8.rpy:283 Прости, не хотел мешать."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Прости, не хотел мешать." timeout 60.0
        assert "Прости, не хотел мешать."
    testcase d_1004:
        description "chapters/1/script-ch1_8.rpy:287 …Ничего страшного."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…Ничего страшного." timeout 60.0
        assert "…Ничего страшного."
    testcase d_1005:
        description "chapters/1/script-ch1_8.rpy:288 Наверное, зря я так настаивал… Хотя вроде не"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Наверное, зря я так настаивал… Хотя вроде не очень-то она и злится." timeout 60.0
        assert "Наверное, зря я так настаивал… Хотя вроде не очень-то она и злится."
    testcase d_1006:
        description "chapters/1/script-ch1_8.rpy:291 Тогда я удаляюсь."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Тогда я удаляюсь." timeout 60.0
        assert "Тогда я удаляюсь."
    testcase d_1007:
        description "chapters/1/script-ch1_8.rpy:293 …"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1008:
        description "chapters/1/script-ch1_8.rpy:294 Она только что чуть-чуть кивнула?… Значит, о"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Она только что чуть-чуть кивнула?… Значит, она это подтвердила?" timeout 60.0
        assert "Она только что чуть-чуть кивнула?… Значит, она это подтвердила?"
    testcase d_1009:
        description "chapters/1/script-ch1_8.rpy:297 Ну да ладно."
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "Ну да ладно." timeout 60.0
        assert "Ну да ладно."
    testcase d_1010:
        description "chapters/1/script-ch1_8.rpy:309 Кирхе, ты тут?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Кирхе, ты тут?" timeout 60.0
        assert "Кирхе, ты тут?"
    testcase d_1011:
        description "chapters/1/script-ch1_8.rpy:312 Ой, Дорогой? Дверь не на ключе. Заходи, если"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ой, Дорогой? Дверь не на ключе. Заходи, если хочешь." timeout 60.0
        assert "Ой, Дорогой? Дверь не на ключе. Заходи, если хочешь."
    testcase d_1012:
        description "chapters/1/script-ch1_8.rpy:315 Ну тогда, с вашего позволения!"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ну тогда, с вашего позволения!" timeout 60.0
        assert "Ну тогда, с вашего позволения!"
    testcase d_1013:
        description "chapters/1/script-ch1_8.rpy:322 Проходи! Какой сюрприз. Чем обязана?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Проходи! Какой сюрприз. Чем обязана?" timeout 60.0
        assert "Проходи! Какой сюрприз. Чем обязана?"
    testcase d_1014:
        description "chapters/1/script-ch1_8.rpy:327 Нет, я не то чтобы по делу… просто… ну…"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Нет, я не то чтобы по делу… просто… ну…" timeout 60.0
        assert "Нет, я не то чтобы по делу… просто… ну…"
    testcase d_1015:
        description "chapters/1/script-ch1_8.rpy:331 Э-э-эй, ч-ч-чего!?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Э-э-эй, ч-ч-чего!?" timeout 60.0
        assert "Э-э-эй, ч-ч-чего!?"
    testcase d_1016:
        description "chapters/1/script-ch1_8.rpy:335 Э? Что такое!?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Э? Что такое!?" timeout 60.0
        assert "Э? Что такое!?"
    testcase d_1017:
        description "chapters/1/script-ch1_8.rpy:338 Ты в чём вообще ходишь-!?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ты в чём вообще ходишь-!?" timeout 60.0
        assert "Ты в чём вообще ходишь-!?"
    testcase d_1018:
        description "chapters/1/script-ch1_8.rpy:342 А? Разве с моим видом что-то не так?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "А? Разве с моим видом что-то не так?" timeout 60.0
        assert "А? Разве с моим видом что-то не так?"
    testcase d_1019:
        description "chapters/1/script-ch1_8.rpy:345 Не прикидывайся дурочкой—!"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Не прикидывайся дурочкой—!" timeout 60.0
        assert "Не прикидывайся дурочкой—!"
    testcase d_1020:
        description "chapters/1/script-ch1_8.rpy:349 Э-эх, когда такое происходит, джентльмен обя"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Э-эх, когда такое происходит, джентльмен обязан отвести взгляд. Таковы правила хорошего тона. Во имя джентльменства!" timeout 60.0
        assert "Э-эх, когда такое происходит, джентльмен обязан отвести взгляд. Таковы правила хорошего тона. Во имя джентльменства!"
    testcase d_1021:
        description "chapters/1/script-ch1_8.rpy:353 Ах, что с тобой, Дорогой? Вдруг закрыл глаза"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ах, что с тобой, Дорогой? Вдруг закрыл глаза." timeout 60.0
        assert "Ах, что с тобой, Дорогой? Вдруг закрыл глаза."
    testcase d_1022:
        description "chapters/1/script-ch1_8.rpy:356 Ладно, лучше быстрее одевайся. Я глаза закры"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ладно, лучше быстрее одевайся. Я глаза закрыл. Если хочешь, могу вообще выйти." timeout 60.0
        assert "Ладно, лучше быстрее одевайся. Я глаза закрыл. Если хочешь, могу вообще выйти."
    testcase d_1023:
        description "chapters/1/script-ch1_8.rpy:359 Ах, не стоит так беспокоиться. Я всё равно х"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ах, не стоит так беспокоиться. Я всё равно хожу так, пока нахожусь в своей комнате." timeout 60.0
        assert "Ах, не стоит так беспокоиться. Я всё равно хожу так, пока нахожусь в своей комнате."
    testcase d_1024:
        description "chapters/1/script-ch1_8.rpy:362 Ну, я согласен, что у себя дома ты можешь хо"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ну, я согласен, что у себя дома ты можешь ходить в чём угодно, но… я всё-таки парень, знаешь ли." timeout 60.0
        assert "Ну, я согласен, что у себя дома ты можешь ходить в чём угодно, но… я всё-таки парень, знаешь ли."
    testcase d_1025:
        description "chapters/1/script-ch1_8.rpy:365 А, ты что, возбудился?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "А, ты что, возбудился?" timeout 60.0
        assert "А, ты что, возбудился?"
    testcase d_1026:
        description "chapters/1/script-ch1_8.rpy:368 Если честно, боюсь последствий, поэтому наме"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Если честно, боюсь последствий, поэтому намеренно храню молчание!" timeout 60.0
        assert "Если честно, боюсь последствий, поэтому намеренно храню молчание!"
    testcase d_1027:
        description "chapters/1/script-ch1_8.rpy:371 Последствия…? Ах, ты боишься, что Луиза узна"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Последствия…? Ах, ты боишься, что Луиза узнает, да?" timeout 60.0
        assert "Последствия…? Ах, ты боишься, что Луиза узнает, да?"
    testcase d_1028:
        description "chapters/1/script-ch1_8.rpy:374 …Я ничего не говорил, между прочим."
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "…Я ничего не говорил, между прочим." timeout 60.0
        assert "…Я ничего не говорил, между прочим."
    testcase d_1029:
        description "chapters/1/script-ch1_8.rpy:377 Ну ладно, неважно. Кстати, сколько ещё ты бу"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ну ладно, неважно. Кстати, сколько ещё ты будешь стоять с закрытыми глазами?" timeout 60.0
        assert "Ну ладно, неважно. Кстати, сколько ещё ты будешь стоять с закрытыми глазами?"
    testcase d_1030:
        description "chapters/1/script-ch1_8.rpy:380 До каких пор? Ну пока ты не оденешься, естес"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "До каких пор? Ну пока ты не оденешься, естественно…" timeout 60.0
        assert "До каких пор? Ну пока ты не оденешься, естественно…"
    testcase d_1031:
        description "chapters/1/script-ch1_8.rpy:383 Хоп!"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Хоп!" timeout 60.0
        assert "Хоп!"
    testcase d_1032:
        description "chapters/1/script-ch1_8.rpy:387 А-а!? Эти два мягких, тёплых и просто божест"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "А-а!? Эти два мягких, тёплых и просто божественных ощущения, прижавшихся к моей груди… это…!?" timeout 60.0
        assert "А-а!? Эти два мягких, тёплых и просто божественных ощущения, прижавшихся к моей груди… это…!?"
    testcase d_1033:
        description "chapters/1/script-ch1_8.rpy:390 Хе-хе… Неужели ты всё ещё намерен не открыва"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Хе-хе… Неужели ты всё ещё намерен не открывать глаза, даже сейчас?" timeout 60.0
        assert "Хе-хе… Неужели ты всё ещё намерен не открывать глаза, даже сейчас?"
    testcase d_1034:
        description "chapters/1/script-ch1_8.rpy:393 У-у-ух!? Всё, больше не могу терпеть!"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "У-у-ух!? Всё, больше не могу терпеть!" timeout 60.0
        assert "У-у-ух!? Всё, больше не могу терпеть!"
    testcase d_1035:
        description "chapters/1/script-ch1_8.rpy:398 Э-это возможность! Грех не воспользоваться м"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Э-это возможность! Грех не воспользоваться моментом и как следует полюбоваться… Нет, я имею в виду — понаблюдать!" timeout 60.0
        assert "Э-это возможность! Грех не воспользоваться моментом и как следует полюбоваться… Нет, я имею в виду — понаблюдать!"
    testcase d_1036:
        description "chapters/1/script-ch1_8.rpy:399 …уставился без отрыва."
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "…уставился без отрыва." timeout 60.0
        assert "…уставился без отрыва."
    testcase d_1037:
        description "chapters/1/script-ch1_8.rpy:404 …Ну-ну?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "…Ну-ну?" timeout 60.0
        assert "…Ну-ну?"
    testcase d_1038:
        description "chapters/1/script-ch1_8.rpy:409 Если смотреть в упор, то… блин, ничего себе…"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Если смотреть в упор, то… блин, ничего себе… Фигура просто „пышно, узко, пышно!" timeout 60.0
        assert "Если смотреть в упор, то… блин, ничего себе… Фигура просто „пышно, узко, пышно!"
    testcase d_1039:
        description "chapters/1/script-ch1_8.rpy:412 Хе-хе, что скажешь? Возбуждаешься?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Хе-хе, что скажешь? Возбуждаешься?" timeout 60.0
        assert "Хе-хе, что скажешь? Возбуждаешься?"
    testcase d_1040:
        description "chapters/1/script-ch1_8.rpy:417 Ещё как…"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ещё как…" timeout 60.0
        assert "Ещё как…"
    testcase d_1041:
        description "chapters/1/script-ch1_8.rpy:420 Ну надо же, какой ты честный."
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ну надо же, какой ты честный." timeout 60.0
        assert "Ну надо же, какой ты честный."
    testcase d_1042:
        description "chapters/1/script-ch1_8.rpy:425 Ну тогда, не хочешь рассмотреть поближе?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ну тогда, не хочешь рассмотреть поближе?" timeout 60.0
        assert "Ну тогда, не хочешь рассмотреть поближе?"
    testcase d_1043:
        description "chapters/1/script-ch1_8.rpy:432 Е-ещё ближе… Чего?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Е-ещё ближе… Чего?" timeout 60.0
        assert "Е-ещё ближе… Чего?"
    testcase d_1044:
        description "chapters/1/script-ch1_8.rpy:437 Да нет же, я шучу, Дорогой. Давай сегодня пр"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Да нет же, я шучу, Дорогой. Давай сегодня просто подогреем чувства друг к другу, а?" timeout 60.0
        assert "Да нет же, я шучу, Дорогой. Давай сегодня просто подогреем чувства друг к другу, а?"
    testcase d_1045:
        description "chapters/1/script-ch1_8.rpy:441 Э-э… ага…"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Э-э… ага…" timeout 60.0
        assert "Э-э… ага…"
    testcase d_1046:
        description "chapters/1/script-ch1_8.rpy:447 Нельзя появляться перед людьми в таком неряш"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Нельзя появляться перед людьми в таком неряшливом виде! В конце концов, девушке твоих лет совершенно не пристало вести себя так неприлично!" timeout 60.0
        assert "Нельзя появляться перед людьми в таком неряшливом виде! В конце концов, девушке твоих лет совершенно не пристало вести себя так неприлично!"
    testcase d_1047:
        description "chapters/1/script-ch1_8.rpy:451 Да ладно тебе, в этом нет ничего плохого!"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Да ладно тебе, в этом нет ничего плохого!" timeout 60.0
        assert "Да ладно тебе, в этом нет ничего плохого!"
    testcase d_1048:
        description "chapters/1/script-ch1_8.rpy:457 Это никуда не годится! Надень просто форму и"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Это никуда не годится! Надень просто форму или что-то приличное!" timeout 60.0
        assert "Это никуда не годится! Надень просто форму или что-то приличное!"
    testcase d_1049:
        description "chapters/1/script-ch1_8.rpy:460 Ни за что! Просто жарко очень, вот и всё."
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ни за что! Просто жарко очень, вот и всё." timeout 60.0
        assert "Ни за что! Просто жарко очень, вот и всё."
    testcase d_1050:
        description "chapters/1/script-ch1_8.rpy:464 Разве это нормально?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Разве это нормально?" timeout 60.0
        assert "Разве это нормально?"
    testcase d_1051:
        description "chapters/1/script-ch1_8.rpy:467 Просто так устроен мир!"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Просто так устроен мир!" timeout 60.0
        assert "Просто так устроен мир!"
    testcase d_1052:
        description "chapters/1/script-ch1_8.rpy:470 Ну ладно, ничего не поделаешь…"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ну ладно, ничего не поделаешь…" timeout 60.0
        assert "Ну ладно, ничего не поделаешь…"
    testcase d_1053:
        description "chapters/1/script-ch1_8.rpy:473 Н-ну ладно… Пойду-ка я домой на сегодня."
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Н-ну ладно… Пойду-ка я домой на сегодня." timeout 60.0
        assert "Н-ну ладно… Пойду-ка я домой на сегодня."
    testcase d_1054:
        description "chapters/1/script-ch1_8.rpy:478 Ох, Дорогой, в твоей наивности тоже есть сво"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ох, Дорогой, в твоей наивности тоже есть свой шарм <3. Приходи ещё." timeout 60.0
        assert "Ох, Дорогой, в твоей наивности тоже есть свой шарм <3. Приходи ещё."
    testcase d_1055:
        description "chapters/1/script-ch1_8.rpy:485 Ф-фух… ф-фух… ф-фух… Ох, это было близко."
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Ф-фух… ф-фух… ф-фух… Ох, это было близко." timeout 60.0
        assert "Ф-фух… ф-фух… ф-фух… Ох, это было близко."
    testcase d_1056:
        description "chapters/1/script-ch1_8.rpy:487 Мой разум едва не был сметён волной юношески"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "Мой разум едва не был сметён волной юношеских страстей, вышедших за все пределы…" timeout 60.0
        assert "Мой разум едва не был сметён волной юношеских страстей, вышедших за все пределы…"
    testcase d_1057:
        description "chapters/1/script-ch1_8.rpy:491 …Лучше спокойно вернуться восвояси."
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "…Лучше спокойно вернуться восвояси." timeout 60.0
        assert "…Лучше спокойно вернуться восвояси."
    testcase d_1058:
        description "chapters/1/script-ch1_8.rpy:498 А…"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "А…" timeout 60.0
        assert "А…"
    testcase d_1059:
        description "chapters/1/script-ch1_8.rpy:505 П-привет."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "П-привет." timeout 60.0
        assert "П-привет."
    testcase d_1060:
        description "chapters/1/script-ch1_8.rpy:508 Не слишком ли ты бодрствуешь? Если чувствуеш"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Не слишком ли ты бодрствуешь? Если чувствуешь утомление, полагаю, тебе стоит прилечь." timeout 60.0
        assert "Не слишком ли ты бодрствуешь? Если чувствуешь утомление, полагаю, тебе стоит прилечь."
    testcase d_1061:
        description "chapters/1/script-ch1_8.rpy:512 Нет, я в порядке. Ничего страшного, вроде бы"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Нет, я в порядке. Ничего страшного, вроде бы особых проблем нет." timeout 60.0
        assert "Нет, я в порядке. Ничего страшного, вроде бы особых проблем нет."
    testcase d_1062:
        description "chapters/1/script-ch1_8.rpy:515 П-понятно."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "П-понятно." timeout 60.0
        assert "П-понятно."
    testcase d_1063:
        description "chapters/1/script-ch1_8.rpy:518 Ага."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_1064:
        description "chapters/1/script-ch1_8.rpy:522 …"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1065:
        description "chapters/1/script-ch1_8.rpy:525 …"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1066:
        description "chapters/1/script-ch1_8.rpy:529 Ууух, как же неловко… Вернее, паузы в разгов"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Ууух, как же неловко… Вернее, паузы в разговоре просто невыносимы!" timeout 60.0
        assert "Ууух, как же неловко… Вернее, паузы в разговоре просто невыносимы!"
    testcase d_1067:
        description "chapters/1/script-ch1_8.rpy:530 Хотя спросить хочется о многом, я даже не зн"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Хотя спросить хочется о многом, я даже не знаю, с чего начать…" timeout 60.0
        assert "Хотя спросить хочется о многом, я даже не знаю, с чего начать…"
    testcase d_1068:
        description "chapters/1/script-ch1_8.rpy:533 Э-эм…"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Э-эм…" timeout 60.0
        assert "Э-эм…"
    testcase d_1069:
        description "chapters/1/script-ch1_8.rpy:537 А-а, эм…"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "А-а, эм…" timeout 60.0
        assert "А-а, эм…"
    testcase d_1070:
        description "chapters/1/script-ch1_8.rpy:541 А, извини."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "А, извини." timeout 60.0
        assert "А, извини."
    testcase d_1071:
        description "chapters/1/script-ch1_8.rpy:545 А, нет, п-прошу."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "А, нет, п-прошу." timeout 60.0
        assert "А, нет, п-прошу."
    testcase d_1072:
        description "chapters/1/script-ch1_8.rpy:549 Ну-у, нет, пусть сначала Хирага-кун."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Ну-у, нет, пусть сначала Хирага-кун." timeout 60.0
        assert "Ну-у, нет, пусть сначала Хирага-кун."
    testcase d_1073:
        description "chapters/1/script-ch1_8.rpy:553 Да нет же… Давай ты сначала."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Да нет же… Давай ты сначала." timeout 60.0
        assert "Да нет же… Давай ты сначала."
    testcase d_1074:
        description "chapters/1/script-ch1_8.rpy:555 Уа-а-а! Чертовски неловко!"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Уа-а-а! Чертовски неловко!" timeout 60.0
        assert "Уа-а-а! Чертовски неловко!"
    testcase d_1075:
        description "chapters/1/script-ch1_8.rpy:558 А… с-слушай… Да так, ерунда, ничего серьезно"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "А… с-слушай… Да так, ерунда, ничего серьезного…" timeout 60.0
        assert "А… с-слушай… Да так, ерунда, ничего серьезного…"
    testcase d_1076:
        description "chapters/1/script-ch1_8.rpy:561 Не, у меня тоже самое… да."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Не, у меня тоже самое… да." timeout 60.0
        assert "Не, у меня тоже самое… да."
    testcase d_1077:
        description "chapters/1/script-ch1_8.rpy:563 …"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1078:
        description "chapters/1/script-ch1_8.rpy:566 …"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1079:
        description "chapters/1/script-ch1_8.rpy:569 Слушай, э-э… Я, вообще-то, спросить кое-что "
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Слушай, э-э… Я, вообще-то, спросить кое-что хотел." timeout 60.0
        assert "Слушай, э-э… Я, вообще-то, спросить кое-что хотел."
    testcase d_1080:
        description "chapters/1/script-ch1_8.rpy:575 Что такое? О чем спросить?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Что такое? О чем спросить?" timeout 60.0
        assert "Что такое? О чем спросить?"
    testcase d_1081:
        description "chapters/1/script-ch1_8.rpy:579 Твою ж… ого!?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Твою ж… ого!?" timeout 60.0
        assert "Твою ж… ого!?"
    testcase d_1082:
        description "chapters/1/script-ch1_8.rpy:583 Луиза, ты откуда вылезла!? Ты же вроде на за"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Луиза, ты откуда вылезла!? Ты же вроде на занятия шла?" timeout 60.0
        assert "Луиза, ты откуда вылезла!? Ты же вроде на занятия шла?"
    testcase d_1083:
        description "chapters/1/script-ch1_8.rpy:587 Кто-то кое-где вел себя подозрительно, вот я"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Кто-то кое-где вел себя подозрительно, вот я и заволновалась, решила вернуться в комнату. Кажется, не зря вернулась!" timeout 60.0
        assert "Кто-то кое-где вел себя подозрительно, вот я и заволновалась, решила вернуться в комнату. Кажется, не зря вернулась!"
    testcase d_1084:
        description "chapters/1/script-ch1_8.rpy:592 Интересно, что же ты пытался сделать, пока т"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Интересно, что же ты пытался сделать, пока твоя госпожа была на занятиях?" timeout 60.0
        assert "Интересно, что же ты пытался сделать, пока твоя госпожа была на занятиях?"
    testcase d_1085:
        description "chapters/1/script-ch1_8.rpy:596 Э, это…"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Э, это…" timeout 60.0
        assert "Э, это…"
    testcase d_1086:
        description "chapters/1/script-ch1_8.rpy:601 Да нет, я тут подумал, что сегодня ещё совсе"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Да нет, я тут подумал, что сегодня ещё совсем не занимался уборкой комнаты." timeout 60.0
        assert "Да нет, я тут подумал, что сегодня ещё совсем не занимался уборкой комнаты."
    testcase d_1087:
        description "chapters/1/script-ch1_8.rpy:605 Подумал, что пока моя госпожа усердно учится"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Подумал, что пока моя госпожа усердно учится, займусь этим, ну или что-то вроде того." timeout 60.0
        assert "Подумал, что пока моя госпожа усердно учится, займусь этим, ну или что-то вроде того."
    testcase d_1088:
        description "chapters/1/script-ch1_8.rpy:609 Э, правда?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Э, правда?" timeout 60.0
        assert "Э, правда?"
    testcase d_1089:
        description "chapters/1/script-ch1_8.rpy:613 Да-да."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Да-да." timeout 60.0
        assert "Да-да."
    testcase d_1090:
        description "chapters/1/script-ch1_8.rpy:616 Неплохое отношение к делу для фамильяра, над"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Неплохое отношение к делу для фамильяра, надо сказать." timeout 60.0
        assert "Неплохое отношение к делу для фамильяра, надо сказать."
    testcase d_1091:
        description "chapters/1/script-ch1_8.rpy:619 Хе-хе, может быть."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Хе-хе, может быть." timeout 60.0
        assert "Хе-хе, может быть."
    testcase d_1092:
        description "chapters/1/script-ch1_8.rpy:622 Но всё-таки не стоило делать это втайне от м"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Но всё-таки не стоило делать это втайне от меня, согласись…" timeout 60.0
        assert "Но всё-таки не стоило делать это втайне от меня, согласись…"
    testcase d_1093:
        description "chapters/1/script-ch1_8.rpy:626 Да нет, смотри. Хороший фамильяр — это тот, "
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Да нет, смотри. Хороший фамильяр — это тот, кто делает всё до того, как госпожа попросит, верно?" timeout 60.0
        assert "Да нет, смотри. Хороший фамильяр — это тот, кто делает всё до того, как госпожа попросит, верно?"
    testcase d_1094:
        description "chapters/1/script-ch1_8.rpy:630 Хм-м. Что ж, сегодня я закрою на это глаза."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Хм-м. Что ж, сегодня я закрою на это глаза." timeout 60.0
        assert "Хм-м. Что ж, сегодня я закрою на это глаза."
    testcase d_1095:
        description "chapters/1/script-ch1_8.rpy:634 Хирага-кун… Совсем под каблуком…"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Хирага-кун… Совсем под каблуком…" timeout 60.0
        assert "Хирага-кун… Совсем под каблуком…"
    testcase d_1096:
        description "chapters/1/script-ch1_8.rpy:638 Ч-что!? А, нет, это не так… хотелось бы так "
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Ч-что!? А, нет, это не так… хотелось бы так думать." timeout 60.0
        assert "Ч-что!? А, нет, это не так… хотелось бы так думать."
    testcase d_1097:
        description "chapters/1/script-ch1_8.rpy:642 Э-эм… Ничего."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Э-эм… Ничего." timeout 60.0
        assert "Э-эм… Ничего."
    testcase d_1098:
        description "chapters/1/script-ch1_8.rpy:645 Ха?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_1099:
        description "chapters/1/script-ch1_8.rpy:649 Э?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_1100:
        description "chapters/1/script-ch1_8.rpy:653 Нет, правда. Просто захотелось, вот и пришёл"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Нет, правда. Просто захотелось, вот и пришёл сюда. Особой причины нет, вот так вот." timeout 60.0
        assert "Нет, правда. Просто захотелось, вот и пришёл сюда. Особой причины нет, вот так вот."
    testcase d_1101:
        description "chapters/1/script-ch1_8.rpy:657 Хирага-кун…"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Хирага-кун…" timeout 60.0
        assert "Хирага-кун…"
    testcase d_1102:
        description "chapters/1/script-ch1_8.rpy:663 Это ещё что. Придумал бы хоть какую-то норма"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Это ещё что. Придумал бы хоть какую-то нормальную причину!" timeout 60.0
        assert "Это ещё что. Придумал бы хоть какую-то нормальную причину!"
    testcase d_1103:
        description "chapters/1/script-ch1_8.rpy:667 Ну вот говоришь «придумай», а что тут придум"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Ну вот говоришь «придумай», а что тут придумаешь…" timeout 60.0
        assert "Ну вот говоришь «придумай», а что тут придумаешь…"
    testcase d_1104:
        description "chapters/1/script-ch1_8.rpy:671 Ха-а… Сердиться всерьёз на такую ерунду… это"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Ха-а… Сердиться всерьёз на такую ерунду… это просто смешно." timeout 60.0
        assert "Ха-а… Сердиться всерьёз на такую ерунду… это просто смешно."
    testcase d_1105:
        description "chapters/1/script-ch1_8.rpy:675 Именно. Луиза-сан абсолютно права."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Именно. Луиза-сан абсолютно права." timeout 60.0
        assert "Именно. Луиза-сан абсолютно права."
    testcase d_1106:
        description "chapters/1/script-ch1_8.rpy:678 Правда же?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Правда же?" timeout 60.0
        assert "Правда же?"
    testcase d_1107:
        description "chapters/1/script-ch1_8.rpy:681 Да."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_1108:
        description "chapters/1/script-ch1_8.rpy:684 Э-э, и чего вы вдруг сговорились?!"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Э-э, и чего вы вдруг сговорились?!" timeout 60.0
        assert "Э-э, и чего вы вдруг сговорились?!"
    testcase d_1109:
        description "chapters/1/script-ch1_8.rpy:689 Мне нужно было срочно кое-что спросить у Хар"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Мне нужно было срочно кое-что спросить у Харуны. Не мог же я ждать до конца занятий." timeout 60.0
        assert "Мне нужно было срочно кое-что спросить у Харуны. Не мог же я ждать до конца занятий."
    testcase d_1110:
        description "chapters/1/script-ch1_8.rpy:693 Хирага-кун…"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Хирага-кун…" timeout 60.0
        assert "Хирага-кун…"
    testcase d_1111:
        description "chapters/1/script-ch1_8.rpy:700 Хм-м. И что именно ты хочешь спросить? Давай"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Хм-м. И что именно ты хочешь спросить? Давай, спроси прямо сейчас, при мне." timeout 60.0
        assert "Хм-м. И что именно ты хочешь спросить? Давай, спроси прямо сейчас, при мне."
    testcase d_1112:
        description "chapters/1/script-ch1_8.rpy:704 Н-нет, ну вот… Совсем ничего не приходит в г"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Н-нет, ну вот… Совсем ничего не приходит в голову. Поэтому, знаешь, в тупике." timeout 60.0
        assert "Н-нет, ну вот… Совсем ничего не приходит в голову. Поэтому, знаешь, в тупике."
    testcase d_1113:
        description "chapters/1/script-ch1_8.rpy:708 Ты же хотел спросить что-то, о чём не хотел,"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Ты же хотел спросить что-то, о чём не хотел, чтобы я узнала, верно?" timeout 60.0
        assert "Ты же хотел спросить что-то, о чём не хотел, чтобы я узнала, верно?"
    testcase d_1114:
        description "chapters/1/script-ch1_8.rpy:711 Э-э, чего!? П-подожди секунду…"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Э-э, чего!? П-подожди секунду…" timeout 60.0
        assert "Э-э, чего!? П-подожди секунду…"
    testcase d_1115:
        description "chapters/1/script-ch1_8.rpy:715 Отговорки не принимаются!!"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Отговорки не принимаются!!" timeout 60.0
        assert "Отговорки не принимаются!!"
    testcase d_1116:
        description "chapters/1/script-ch1_8.rpy:726 Ладно, неважно. На урок всё равно уже не поп"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Ладно, неважно. На урок всё равно уже не попасть, так что подождём здесь остальных." timeout 60.0
        assert "Ладно, неважно. На урок всё равно уже не попасть, так что подождём здесь остальных."
    testcase d_1117:
        description "chapters/1/script-ch1_8.rpy:730 Ха?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_1118:
        description "chapters/1/script-ch1_8.rpy:734 Есть какие-то претензии?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "Есть какие-то претензии?" timeout 60.0
        assert "Есть какие-то претензии?"
    testcase d_1119:
        description "chapters/1/script-ch1_8.rpy:738 …н-никаких."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "…н-никаких." timeout 60.0
        assert "…н-никаких."
    testcase d_1120:
        description "chapters/1/script-ch1_8.rpy:748 …"
        $ qa_reset_state()
        run Jump("hallway_ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1121:
        description "chapters/1/script-ch1_8.rpy:749 Похоже, знакомых тут нет."
        $ qa_reset_state()
        run Jump("hallway_ch1_8")
        advance until "Похоже, знакомых тут нет." timeout 60.0
        assert "Похоже, знакомых тут нет."
    testcase d_1122:
        description "chapters/1/script-ch1_8.rpy:751 …"
        $ qa_reset_state()
        run Jump("hallway_ch1_8")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1123:
        description "chapters/1/script-ch1_8.rpy:752 Впрочем, делать мне тут нечего. Пожалуй, пой"
        $ qa_reset_state()
        run Jump("hallway_ch1_8")
        advance until "Впрочем, делать мне тут нечего. Пожалуй, пойду-ка обратно." timeout 60.0
        assert "Впрочем, делать мне тут нечего. Пожалуй, пойду-ка обратно."
    testcase d_1124:
        description "chapters/1/script-ch1_9.rpy:5 Итак, все в сборе."
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Итак, все в сборе." timeout 60.0
        assert "Итак, все в сборе."
    testcase d_1125:
        description "chapters/1/script-ch1_9.rpy:9 Да, все в сборе."
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Да, все в сборе." timeout 60.0
        assert "Да, все в сборе."
    testcase d_1126:
        description "chapters/1/script-ch1_9.rpy:11 …"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1127:
        description "chapters/1/script-ch1_9.rpy:15 Ох, прелестная барышня. Не согласишься ли ты"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ох, прелестная барышня. Не согласишься ли ты стать моей личной служанкой?" timeout 60.0
        assert "Ох, прелестная барышня. Не согласишься ли ты стать моей личной служанкой?"
    testcase d_1128:
        description "chapters/1/script-ch1_9.rpy:19 А, эм-м…"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "А, эм-м…" timeout 60.0
        assert "А, эм-м…"
    testcase d_1129:
        description "chapters/1/script-ch1_9.rpy:23 Гиш! Опять ты пускаешь слюни на каждую встре"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Гиш! Опять ты пускаешь слюни на каждую встречную!" timeout 60.0
        assert "Гиш! Опять ты пускаешь слюни на каждую встречную!"
    testcase d_1130:
        description "chapters/1/script-ch1_9.rpy:27 Фу-фу, неужели ты ревнуешь? Моя дорогая Монм"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Фу-фу, неужели ты ревнуешь? Моя дорогая Монморанси." timeout 60.0
        assert "Фу-фу, неужели ты ревнуешь? Моя дорогая Монморанси."
    testcase d_1131:
        description "chapters/1/script-ch1_9.rpy:30 Но можешь не волноваться. Мое сердце никогда"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Но можешь не волноваться. Мое сердце никогда тебя не забудет." timeout 60.0
        assert "Но можешь не волноваться. Мое сердце никогда тебя не забудет."
    testcase d_1132:
        description "chapters/1/script-ch1_9.rpy:34 Только и делаешь, что не забываешь меня, а с"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Только и делаешь, что не забываешь меня, а сам тут же заглядываешься на других! И как после этого не волноваться?" timeout 60.0
        assert "Только и делаешь, что не забываешь меня, а сам тут же заглядываешься на других! И как после этого не волноваться?"
    testcase d_1133:
        description "chapters/1/script-ch1_9.rpy:38 Слушай, а тебе вообще нужно было приходить? "
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Слушай, а тебе вообще нужно было приходить? Глянул одним глазком и давай, до свидания." timeout 60.0
        assert "Слушай, а тебе вообще нужно было приходить? Глянул одним глазком и давай, до свидания."
    testcase d_1134:
        description "chapters/1/script-ch1_9.rpy:42 Какой невежливый тон. Я ведь предлагаю тебе "
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Какой невежливый тон. Я ведь предлагаю тебе свою помощь, так что не стоит так разговаривать." timeout 60.0
        assert "Какой невежливый тон. Я ведь предлагаю тебе свою помощь, так что не стоит так разговаривать."
    testcase d_1135:
        description "chapters/1/script-ch1_9.rpy:46 Ничего не поделаешь. Монморанси ведь всё раз"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ничего не поделаешь. Монморанси ведь всё разболтала. В таком случае мне придётся воспользоваться твоей помощью." timeout 60.0
        assert "Ничего не поделаешь. Монморанси ведь всё разболтала. В таком случае мне придётся воспользоваться твоей помощью."
    testcase d_1136:
        description "chapters/1/script-ch1_9.rpy:50 М-м-м-м-м… Что-то в этой формулировке унизит"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "М-м-м-м-м… Что-то в этой формулировке унизительное, но… ладно…" timeout 60.0
        assert "М-м-м-м-м… Что-то в этой формулировке унизительное, но… ладно…"
    testcase d_1137:
        description "chapters/1/script-ch1_9.rpy:54 Да-да, хватит уже этого переполоха."
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Да-да, хватит уже этого переполоха." timeout 60.0
        assert "Да-да, хватит уже этого переполоха."
    testcase d_1138:
        description "chapters/1/script-ch1_9.rpy:57 Сперва нужно решить, где её расположить… Это"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Сперва нужно решить, где её расположить… Это самая главная проблема." timeout 60.0
        assert "Сперва нужно решить, где её расположить… Это самая главная проблема."
    testcase d_1139:
        description "chapters/1/script-ch1_9.rpy:61 Где расположить… Неужели здесь нельзя?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Где расположить… Неужели здесь нельзя?" timeout 60.0
        assert "Где расположить… Неужели здесь нельзя?"
    testcase d_1140:
        description "chapters/1/script-ch1_9.rpy:65 Тайно укрывать простолюдинку — это серьёзно."
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Тайно укрывать простолюдинку — это серьёзно. Во всяком случае, мне кажется, ситуация нам не по зубам." timeout 60.0
        assert "Тайно укрывать простолюдинку — это серьёзно. Во всяком случае, мне кажется, ситуация нам не по зубам."
    testcase d_1141:
        description "chapters/1/script-ch1_9.rpy:70 О, ничего страшного. Эта девушка сейчас же у"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "О, ничего страшного. Эта девушка сейчас же уйдёт." timeout 60.0
        assert "О, ничего страшного. Эта девушка сейчас же уйдёт."
    testcase d_1142:
        description "chapters/1/script-ch1_9.rpy:74 Что!? Погоди, Луиза!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Что!? Погоди, Луиза!" timeout 60.0
        assert "Что!? Погоди, Луиза!"
    testcase d_1143:
        description "chapters/1/script-ch1_9.rpy:78 Что?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Что?" timeout 60.0
        assert "Что?"
    testcase d_1144:
        description "chapters/1/script-ch1_9.rpy:81 Ты…"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ты…" timeout 60.0
        assert "Ты…"
    testcase d_1145:
        description "chapters/1/script-ch1_9.rpy:87 Ну нельзя ли как-нибудь это уладить?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ну нельзя ли как-нибудь это уладить?" timeout 60.0
        assert "Ну нельзя ли как-нибудь это уладить?"
    testcase d_1146:
        description "chapters/1/script-ch1_9.rpy:90 Что еще за «как-нибудь»?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Что еще за «как-нибудь»?" timeout 60.0
        assert "Что еще за «как-нибудь»?"
    testcase d_1147:
        description "chapters/1/script-ch1_9.rpy:93 Ты всерьез думаешь, что нам по силам укрыват"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ты всерьез думаешь, что нам по силам укрывать простолюдинку? Это же нереально." timeout 60.0
        assert "Ты всерьез думаешь, что нам по силам укрывать простолюдинку? Это же нереально."
    testcase d_1148:
        description "chapters/1/script-ch1_9.rpy:96 Н-но разве её не жалко?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Н-но разве её не жалко?" timeout 60.0
        assert "Н-но разве её не жалко?"
    testcase d_1149:
        description "chapters/1/script-ch1_9.rpy:104 Не говори таких ужасных вещей!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Не говори таких ужасных вещей!" timeout 60.0
        assert "Не говори таких ужасных вещей!"
    testcase d_1150:
        description "chapters/1/script-ch1_9.rpy:107 Что тут ужасного? Я говорю совершенно очевид"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Что тут ужасного? Я говорю совершенно очевидные вещи." timeout 60.0
        assert "Что тут ужасного? Я говорю совершенно очевидные вещи."
    testcase d_1151:
        description "chapters/1/script-ch1_9.rpy:114 Ты хочешь бросить её одну в этом мире! Именн"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ты хочешь бросить её одну в этом мире! Именно это я и имею в виду, когда говорю «ужасно»!" timeout 60.0
        assert "Ты хочешь бросить её одну в этом мире! Именно это я и имею в виду, когда говорю «ужасно»!"
    testcase d_1152:
        description "chapters/1/script-ch1_9.rpy:118 Вообще-то мы принесли эту девушку в академию"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Вообще-то мы принесли эту девушку в академию, чтобы позаботиться о ней, потому что она потеряла сознание на дороге." timeout 60.0
        assert "Вообще-то мы принесли эту девушку в академию, чтобы позаботиться о ней, потому что она потеряла сознание на дороге."
    testcase d_1153:
        description "chapters/1/script-ch1_9.rpy:122 Н-ну да. Это верно, но…"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Н-ну да. Это верно, но…" timeout 60.0
        assert "Н-ну да. Это верно, но…"
    testcase d_1154:
        description "chapters/1/script-ch1_9.rpy:125 Раз за ночь она отдохнула и силы восстановил"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Раз за ночь она отдохнула и силы восстановились, то посторонним находиться в академии не подобает." timeout 60.0
        assert "Раз за ночь она отдохнула и силы восстановились, то посторонним находиться в академии не подобает."
    testcase d_1155:
        description "chapters/1/script-ch1_9.rpy:128 Разве я говорю что-то неправильное?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Разве я говорю что-то неправильное?" timeout 60.0
        assert "Разве я говорю что-то неправильное?"
    testcase d_1156:
        description "chapters/1/script-ch1_9.rpy:131 Э-это… В твоих словах есть логика, но… но эт"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Э-это… В твоих словах есть логика, но… но это слишком жестоко!" timeout 60.0
        assert "Э-это… В твоих словах есть логика, но… но это слишком жестоко!"
    testcase d_1157:
        description "chapters/1/script-ch1_9.rpy:135 И как мы тогда будем заботиться о ней дальше"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "И как мы тогда будем заботиться о ней дальше?" timeout 60.0
        assert "И как мы тогда будем заботиться о ней дальше?"
    testcase d_1158:
        description "chapters/1/script-ch1_9.rpy:138 Она тебе не собака и не кошка. Такую ношу мы"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Она тебе не собака и не кошка. Такую ношу мы точно не потянем." timeout 60.0
        assert "Она тебе не собака и не кошка. Такую ношу мы точно не потянем."
    testcase d_1159:
        description "chapters/1/script-ch1_9.rpy:142 Что ты сказала…?!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Что ты сказала…?!" timeout 60.0
        assert "Что ты сказала…?!"
    testcase d_1160:
        description "chapters/1/script-ch1_9.rpy:146 П-пожалуйста, Сайто-сан, мадемуазель Вальер,"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "П-пожалуйста, Сайто-сан, мадемуазель Вальер, успокойтесь." timeout 60.0
        assert "П-пожалуйста, Сайто-сан, мадемуазель Вальер, успокойтесь."
    testcase d_1161:
        description "chapters/1/script-ch1_9.rpy:150 Хм…"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Хм…" timeout 60.0
        assert "Хм…"
    testcase d_1162:
        description "chapters/1/script-ch1_9.rpy:154 Слушай, Луиза? Неужели ты… ревнуешь?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Слушай, Луиза? Неужели ты… ревнуешь?" timeout 60.0
        assert "Слушай, Луиза? Неужели ты… ревнуешь?"
    testcase d_1163:
        description "chapters/1/script-ch1_9.rpy:157 Ха?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_1164:
        description "chapters/1/script-ch1_9.rpy:161 Поскольку Сайто так увлечён ею, ты пытаешься"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Поскольку Сайто так увлечён ею, ты пытаешься просто выставить её за дверь?" timeout 60.0
        assert "Поскольку Сайто так увлечён ею, ты пытаешься просто выставить её за дверь?"
    testcase d_1165:
        description "chapters/1/script-ch1_9.rpy:165 Что…! Я, я, я совсем не это имела в виду!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Что…! Я, я, я совсем не это имела в виду!" timeout 60.0
        assert "Что…! Я, я, я совсем не это имела в виду!"
    testcase d_1166:
        description "chapters/1/script-ch1_9.rpy:169 Но ведь укрывать её — это не значит, что она"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Но ведь укрывать её — это не значит, что она останется здесь навсегда, верно?" timeout 60.0
        assert "Но ведь укрывать её — это не значит, что она останется здесь навсегда, верно?"
    testcase d_1167:
        description "chapters/1/script-ch1_9.rpy:172 И всё-таки, подобная настойчивость — это чис"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "И всё-таки, подобная настойчивость — это чистая ревность!" timeout 60.0
        assert "И всё-таки, подобная настойчивость — это чистая ревность!"
    testcase d_1168:
        description "chapters/1/script-ch1_9.rpy:176 Не может быть! С чего бы мне ревновать к это"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Не может быть! С чего бы мне ревновать к этому Сайто!" timeout 60.0
        assert "Не может быть! С чего бы мне ревновать к этому Сайто!"
    testcase d_1169:
        description "chapters/1/script-ch1_9.rpy:180 Тогда в чём проблема? Даже если это ненадолг"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Тогда в чём проблема? Даже если это ненадолго, мы можем её приютить?" timeout 60.0
        assert "Тогда в чём проблема? Даже если это ненадолго, мы можем её приютить?"
    testcase d_1170:
        description "chapters/1/script-ch1_9.rpy:184 Угх…"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Угх…" timeout 60.0
        assert "Угх…"
    testcase d_1171:
        description "chapters/1/script-ch1_9.rpy:188 Луиза, прошу тебя. Позволь ей остаться, хотя"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Луиза, прошу тебя. Позволь ей остаться, хотя бы ненадолго." timeout 60.0
        assert "Луиза, прошу тебя. Позволь ей остаться, хотя бы ненадолго."
    testcase d_1172:
        description "chapters/1/script-ch1_9.rpy:192 Ладно! Просто спрячем её на время, и всё!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ладно! Просто спрячем её на время, и всё!" timeout 60.0
        assert "Ладно! Просто спрячем её на время, и всё!"
    testcase d_1173:
        description "chapters/1/script-ch1_9.rpy:196 На том и порешили."
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "На том и порешили." timeout 60.0
        assert "На том и порешили."
    testcase d_1174:
        description "chapters/1/script-ch1_9.rpy:200 …Спасибо, Луиза."
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "…Спасибо, Луиза." timeout 60.0
        assert "…Спасибо, Луиза."
    testcase d_1175:
        description "chapters/1/script-ch1_9.rpy:204 Спасибо, Хирага-кун."
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Спасибо, Хирага-кун." timeout 60.0
        assert "Спасибо, Хирага-кун."
    testcase d_1176:
        description "chapters/1/script-ch1_9.rpy:208 А? Д-да нет, я ничего такого не сделал…"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "А? Д-да нет, я ничего такого не сделал…" timeout 60.0
        assert "А? Д-да нет, я ничего такого не сделал…"
    testcase d_1177:
        description "chapters/1/script-ch1_9.rpy:212 Всё-таки, когда тебя забрасывает в этот мир "
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Всё-таки, когда тебя забрасывает в этот мир и ты остаёшься совсем один, это тяжело." timeout 60.0
        assert "Всё-таки, когда тебя забрасывает в этот мир и ты остаёшься совсем один, это тяжело."
    testcase d_1178:
        description "chapters/1/script-ch1_9.rpy:216 Но если она из того же места, что и Сайто, и"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Но если она из того же места, что и Сайто, из этой {i}«Японии»{/i}, то разве у неё нет хозяина, который её призвал?" timeout 60.0
        assert "Но если она из того же места, что и Сайто, из этой {i}«Японии»{/i}, то разве у неё нет хозяина, который её призвал?"
    testcase d_1179:
        description "chapters/1/script-ch1_9.rpy:220 Э?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_1180:
        description "chapters/1/script-ch1_9.rpy:223 Я к тому, что, возможно, у неё тоже есть хоз"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Я к тому, что, возможно, у неё тоже есть хозяин, призвавший её, прямо как в случае с Луизой." timeout 60.0
        assert "Я к тому, что, возможно, у неё тоже есть хозяин, призвавший её, прямо как в случае с Луизой."
    testcase d_1181:
        description "chapters/1/script-ch1_9.rpy:227 Ах… Точно. Такое ведь тоже вполне может быть"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ах… Точно. Такое ведь тоже вполне может быть." timeout 60.0
        assert "Ах… Точно. Такое ведь тоже вполне может быть."
    testcase d_1182:
        description "chapters/1/script-ch1_9.rpy:231 То есть те, кто на нас напал, на самом деле "
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "То есть те, кто на нас напал, на самом деле маги, призвавшие её, или их подчиненные?" timeout 60.0
        assert "То есть те, кто на нас напал, на самом деле маги, призвавшие её, или их подчиненные?"
    testcase d_1183:
        description "chapters/1/script-ch1_9.rpy:235 Те, кто напал?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Те, кто напал?" timeout 60.0
        assert "Те, кто напал?"
    testcase d_1184:
        description "chapters/1/script-ch1_9.rpy:239 Ну, вам не обязательно об этом знать."
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ну, вам не обязательно об этом знать." timeout 60.0
        assert "Ну, вам не обязательно об этом знать."
    testcase d_1185:
        description "chapters/1/script-ch1_9.rpy:243 Что ж, это звучит логично. Если так, то у не"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Что ж, это звучит логично. Если так, то у неё может быть особая способность, прямо как у Дорогого." timeout 60.0
        assert "Что ж, это звучит логично. Если так, то у неё может быть особая способность, прямо как у Дорогого."
    testcase d_1186:
        description "chapters/1/script-ch1_9.rpy:247 Особая способность… как у меня?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Особая способность… как у меня?" timeout 60.0
        assert "Особая способность… как у меня?"
    testcase d_1187:
        description "chapters/1/script-ch1_9.rpy:249 Моя особая способность как фамильяра — умени"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Моя особая способность как фамильяра — умение в совершенстве владеть любым оружием… Неужели у Харуны тоже есть такая способность…?" timeout 60.0
        assert "Моя особая способность как фамильяра — умение в совершенстве владеть любым оружием… Неужели у Харуны тоже есть такая способность…?"
    testcase d_1188:
        description "chapters/1/script-ch1_9.rpy:253 О, я вообще-то это проверила. На её теле нет"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "О, я вообще-то это проверила. На её теле нет никаких рун, подтверждающих контракт фамильяра." timeout 60.0
        assert "О, я вообще-то это проверила. На её теле нет никаких рун, подтверждающих контракт фамильяра."
    testcase d_1189:
        description "chapters/1/script-ch1_9.rpy:257 О, правда?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "О, правда?" timeout 60.0
        assert "О, правда?"
    testcase d_1190:
        description "chapters/1/script-ch1_9.rpy:261 Да. В этом я уверена."
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Да. В этом я уверена." timeout 60.0
        assert "Да. В этом я уверена."
    testcase d_1191:
        description "chapters/1/script-ch1_9.rpy:265 Значит…"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Значит…" timeout 60.0
        assert "Значит…"
    testcase d_1192:
        description "chapters/1/script-ch1_9.rpy:271 Возможно, Мон-мон просто проглядела?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Возможно, Мон-мон просто проглядела?" timeout 60.0
        assert "Возможно, Мон-мон просто проглядела?"
    testcase d_1193:
        description "chapters/1/script-ch1_9.rpy:275 Какая грубость. Я внимательно осмотрела всё "
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Какая грубость. Я внимательно осмотрела всё её тело. Но клейма нигде не было." timeout 60.0
        assert "Какая грубость. Я внимательно осмотрела всё её тело. Но клейма нигде не было."
    testcase d_1194:
        description "chapters/1/script-ch1_9.rpy:279 Ч-что, в-всё тело?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ч-что, в-всё тело?" timeout 60.0
        assert "Ч-что, в-всё тело?"
    testcase d_1195:
        description "chapters/1/script-ch1_9.rpy:282 Т-то есть, Монморанси, ты осмотрела каждый у"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Т-то есть, Монморанси, ты осмотрела каждый уголок тела этой девушки?" timeout 60.0
        assert "Т-то есть, Монморанси, ты осмотрела каждый уголок тела этой девушки?"
    testcase d_1196:
        description "chapters/1/script-ch1_9.rpy:285 Этими самыми глазами, не оставив ничего без "
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Этими самыми глазами, не оставив ничего без внимания!" timeout 60.0
        assert "Этими самыми глазами, не оставив ничего без внимания!"
    testcase d_1197:
        description "chapters/1/script-ch1_9.rpy:289 Э-эм, да…"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Э-эм, да…" timeout 60.0
        assert "Э-эм, да…"
    testcase d_1198:
        description "chapters/1/script-ch1_9.rpy:293 Ааах. Какой чудесный расклад! Ах, почему же "
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ааах. Какой чудесный расклад! Ах, почему же меня не оказалось рядом!" timeout 60.0
        assert "Ааах. Какой чудесный расклад! Ах, почему же меня не оказалось рядом!"
    testcase d_1199:
        description "chapters/1/script-ch1_9.rpy:297 Будь ты там, я бы выгнала тебя взашей!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Будь ты там, я бы выгнала тебя взашей!" timeout 60.0
        assert "Будь ты там, я бы выгнала тебя взашей!"
    testcase d_1200:
        description "chapters/1/script-ch1_9.rpy:300 Так вот оно что… пока я торчал снаружи, Монм"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Так вот оно что… пока я торчал снаружи, Монморанси делала такие вещи… Ох, сейчас из носа закапает." timeout 60.0
        assert "Так вот оно что… пока я торчал снаружи, Монморанси делала такие вещи… Ох, сейчас из носа закапает."
    testcase d_1201:
        description "chapters/1/script-ch1_9.rpy:304 Сайто? Ты только что подумал о всяких неприс"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Сайто? Ты только что подумал о всяких непристойностях?" timeout 60.0
        assert "Сайто? Ты только что подумал о всяких непристойностях?"
    testcase d_1202:
        description "chapters/1/script-ch1_9.rpy:308 Нет, упаси боже!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Нет, упаси боже!" timeout 60.0
        assert "Нет, упаси боже!"
    testcase d_1203:
        description "chapters/1/script-ch1_9.rpy:312 Но это значит, что она не была призвана как "
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Но это значит, что она не была призвана как фамильяр, как я?" timeout 60.0
        assert "Но это значит, что она не была призвана как фамильяр, как я?"
    testcase d_1204:
        description "chapters/1/script-ch1_9.rpy:316 Не могу утверждать наверняка, но, похоже, та"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Не могу утверждать наверняка, но, похоже, так и есть." timeout 60.0
        assert "Не могу утверждать наверняка, но, похоже, так и есть."
    testcase d_1205:
        description "chapters/1/script-ch1_9.rpy:321 То есть она оказалась в этом мире случайно? "
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "То есть она оказалась в этом мире случайно? Её не призывали, как меня, она просто так сюда попала?" timeout 60.0
        assert "То есть она оказалась в этом мире случайно? Её не призывали, как меня, она просто так сюда попала?"
    testcase d_1206:
        description "chapters/1/script-ch1_9.rpy:324 Я к тому, что такая вероятность существует. "
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Я к тому, что такая вероятность существует. По крайней мере, она не является фамильяром, связанным контрактом." timeout 60.0
        assert "Я к тому, что такая вероятность существует. По крайней мере, она не является фамильяром, связанным контрактом."
    testcase d_1207:
        description "chapters/1/script-ch1_9.rpy:328 К примеру, её могли призвать, но она сбежала"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "К примеру, её могли призвать, но она сбежала, не успев заключить контракт. Такая возможность ведь тоже есть." timeout 60.0
        assert "К примеру, её могли призвать, но она сбежала, не успев заключить контракт. Такая возможность ведь тоже есть."
    testcase d_1208:
        description "chapters/1/script-ch1_9.rpy:331 Хм…"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Хм…" timeout 60.0
        assert "Хм…"
    testcase d_1209:
        description "chapters/1/script-ch1_9.rpy:334 Ну, но если мы выслушаем её историю, это мож"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ну, но если мы выслушаем её историю, это может дать зацепку, как вернуться в Японию." timeout 60.0
        assert "Ну, но если мы выслушаем её историю, это может дать зацепку, как вернуться в Японию."
    testcase d_1210:
        description "chapters/1/script-ch1_9.rpy:338 Короче, я помогу тебе чем смогу. Так что не "
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Короче, я помогу тебе чем смогу. Так что не вешай нос." timeout 60.0
        assert "Короче, я помогу тебе чем смогу. Так что не вешай нос."
    testcase d_1211:
        description "chapters/1/script-ch1_9.rpy:342 Да… Спасибо, Хирага-кун. От одного твоего пр"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Да… Спасибо, Хирага-кун. От одного твоего присутствия мне становится намного спокойнее." timeout 60.0
        assert "Да… Спасибо, Хирага-кун. От одного твоего присутствия мне становится намного спокойнее."
    testcase d_1212:
        description "chapters/1/script-ch1_9.rpy:346 В-вот как?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "В-вот как?" timeout 60.0
        assert "В-вот как?"
    testcase d_1213:
        description "chapters/1/script-ch1_9.rpy:350 …"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1214:
        description "chapters/1/script-ch1_9.rpy:354 …"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1215:
        description "chapters/1/script-ch1_9.rpy:358 Ого. Кажется, впереди нас ждёт нечто весьма "
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ого. Кажется, впереди нас ждёт нечто весьма занятное." timeout 60.0
        assert "Ого. Кажется, впереди нас ждёт нечто весьма занятное."
    testcase d_1216:
        description "chapters/1/script-ch1_9.rpy:362 А? Что именно?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "А? Что именно?" timeout 60.0
        assert "А? Что именно?"
    testcase d_1217:
        description "chapters/1/script-ch1_9.rpy:366 Нет, это я так, про себя."
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Нет, это я так, про себя." timeout 60.0
        assert "Нет, это я так, про себя."
    testcase d_1218:
        description "chapters/1/script-ch1_9.rpy:370 Что там с той самой девушкой?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Что там с той самой девушкой?" timeout 60.0
        assert "Что там с той самой девушкой?"
    testcase d_1219:
        description "chapters/1/script-ch1_9.rpy:373 Мы обнаружили её без сознания на дороге, но "
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Мы обнаружили её без сознания на дороге, но прежде чем мы успели к ней приблизиться, нас опередили двое. Завязался бой, и мы потерпели поражение." timeout 60.0
        assert "Мы обнаружили её без сознания на дороге, но прежде чем мы успели к ней приблизиться, нас опередили двое. Завязался бой, и мы потерпели поражение."
    testcase d_1220:
        description "chapters/1/script-ch1_9.rpy:376 Двое?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Двое?" timeout 60.0
        assert "Двое?"
    testcase d_1221:
        description "chapters/1/script-ch1_9.rpy:379 Так точно. Молодая дворянка и простолюдин, в"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Так точно. Молодая дворянка и простолюдин, вооружённый разумным мечом." timeout 60.0
        assert "Так точно. Молодая дворянка и простолюдин, вооружённый разумным мечом."
    testcase d_1222:
        description "chapters/1/script-ch1_9.rpy:382 Судя по всему, они забрали эту девушку в Маг"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Судя по всему, они забрали эту девушку в Магическую академию Тристейна." timeout 60.0
        assert "Судя по всему, они забрали эту девушку в Магическую академию Тристейна."
    testcase d_1223:
        description "chapters/1/script-ch1_9.rpy:385 Ясно. Продолжайте наблюдение. Как только пре"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Ясно. Продолжайте наблюдение. Как только представится случай, перейдём к действиям." timeout 60.0
        assert "Ясно. Продолжайте наблюдение. Как только представится случай, перейдём к действиям."
    testcase d_1224:
        description "chapters/1/script-ch1_9.rpy:388 Слушаюсь!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "Слушаюсь!" timeout 60.0
        assert "Слушаюсь!"
