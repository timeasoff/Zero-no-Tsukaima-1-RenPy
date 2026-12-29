# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 3.
testsuite qa_i18n_dialog_russian_ch3:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/3/script-ch3_1.rpy:16 М-м… Ух, как ярко…"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "М-м… Ух, как ярко…" timeout 60.0
        assert "М-м… Ух, как ярко…"
    testcase d_0001:
        description "chapters/3/script-ch3_1.rpy:22 Эх… Вот и опять утро…"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Эх… Вот и опять утро…" timeout 60.0
        assert "Эх… Вот и опять утро…"
    testcase d_0002:
        description "chapters/3/script-ch3_1.rpy:26 Утренний свет ничем не отличается от японско"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "А ведь солнце по утрам светит совсем как в Японии…" timeout 60.0
        assert "А ведь солнце по утрам светит совсем как в Японии…"
    testcase d_0003:
        description "chapters/3/script-ch3_1.rpy:29 Когда же я привыкну к жизни в этом мире…"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Когда же я привыкну к жизни в этом мире…" timeout 60.0
        assert "Когда же я привыкну к жизни в этом мире…"
    testcase d_0004:
        description "chapters/3/script-ch3_1.rpy:33 Но всё в порядке. Сейчас рядом со мной Хираг"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Но ничего. Ведь теперь со мной рядом Хирага-кун…!?" timeout 60.0
        assert "Но ничего. Ведь теперь со мной рядом Хирага-кун…!?"
    testcase d_0005:
        description "chapters/3/script-ch3_1.rpy:37 Э…?"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Э…?" timeout 60.0
        assert "Э…?"
    testcase d_0006:
        description "chapters/3/script-ch3_1.rpy:44 Почему Хирага-кун спит между Луиза-сан и Сие"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Почему Хирага-кун спит между Луизой-сан и Сиестой-сан!? Он же вроде на полу спал?" timeout 60.0
        assert "Почему Хирага-кун спит между Луизой-сан и Сиестой-сан!? Он же вроде на полу спал?"
    testcase d_0007:
        description "chapters/3/script-ch3_1.rpy:47 Просыпайся, просыпайся! Хирага-кун, просыпай"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Просыпайся, просыпайся! Хирага-кун, просыпайся!" timeout 60.0
        assert "Просыпайся, просыпайся! Хирага-кун, просыпайся!"
    testcase d_0008:
        description "chapters/3/script-ch3_1.rpy:56 А-а! А-а-а!? Что происходит!?"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "А-а! А-а-а!? Что происходит!?" timeout 60.0
        assert "А-а! А-а-а!? Что происходит!?"
    testcase d_0009:
        description "chapters/3/script-ch3_1.rpy:60 Ну что ещё? Чего так шуметь-то…"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Ну что ещё? Чего так шуметь-то…" timeout 60.0
        assert "Ну что ещё? Чего так шуметь-то…"
    testcase d_0010:
        description "chapters/3/script-ch3_1.rpy:64 …А, доброе утро."
        $ qa_reset_state()
        run Jump("ch3")
        advance until "…А, доброе утро." timeout 60.0
        assert "…А, доброе утро."
    testcase d_0011:
        description "chapters/3/script-ch3_1.rpy:69 Ах вы! Почему вы спите рядом с Хирага-кун!?"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Ах вы! Почему вы спите рядом с Хирага-кун!?" timeout 60.0
        assert "Ах вы! Почему вы спите рядом с Хирага-кун!?"
    testcase d_0012:
        description "chapters/3/script-ch3_1.rpy:73 Почему? Да это же очевидно. Сайто — мой фами"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Почему? А сама-то как думаешь? Сайто — мой фамильяр. Конечно, мы спим вместе." timeout 60.0
        assert "Почему? А сама-то как думаешь? Сайто — мой фамильяр. Конечно, мы спим вместе."
    testcase d_0013:
        description "chapters/3/script-ch3_1.rpy:75 О чём это Луиза говорит… Вчера-то она сама с"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Чего это Луиза несёт? Сама же вчера силком затащила меня в постель…" timeout 60.0
        assert "Чего это Луиза несёт? Сама же вчера силком затащила меня в постель…"
    testcase d_0014:
        description "chapters/3/script-ch3_1.rpy:77 Хуже того — и Луиза, и Сиеста требуют, чтобы"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Да ещё и Луиза с Сиестой обе потребовали, чтобы я подставил им руки вместо подушек…" timeout 60.0
        assert "Да ещё и Луиза с Сиестой обе потребовали, чтобы я подставил им руки вместо подушек…"
    testcase d_0015:
        description "chapters/3/script-ch3_1.rpy:79 Теперь у меня руки просто отваливаются…"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Теперь у меня руки просто отваливаются…" timeout 60.0
        assert "Теперь у меня руки просто отваливаются…"
    testcase d_0016:
        description "chapters/3/script-ch3_1.rpy:82 Т-тогда почему Сиеста-сан здесь!?"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Т-тогда почему Сиеста-сан здесь!?" timeout 60.0
        assert "Т-тогда почему Сиеста-сан здесь!?"
    testcase d_0017:
        description "chapters/3/script-ch3_1.rpy:86 Я изначально решила спать на одной кровати с"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Я с самого начала собиралась спать в одной постели с мадемуазель Вальер. По-моему, всё в порядке." timeout 60.0
        assert "Я с самого начала собиралась спать в одной постели с мадемуазель Вальер. По-моему, всё в порядке."
    testcase d_0018:
        description "chapters/3/script-ch3_1.rpy:90 Даже если кровать большая, если спать втроём"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Какой бы большой ни была кровать, втроём ведь тесно. Тебе же тоже было неудобно, Хирага-кун?" timeout 60.0
        assert "Какой бы большой ни была кровать, втроём ведь тесно. Тебе же тоже было неудобно, Хирага-кун?"
    testcase d_0019:
        description "chapters/3/script-ch3_1.rpy:94 А? Я…"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "А? Я…" timeout 60.0
        assert "А? Я…"
    testcase d_0020:
        description "chapters/3/script-ch3_1.rpy:101 А мне было нормально."
        $ qa_reset_state()
        run Jump("ch3")
        advance until "А мне было нормально." timeout 60.0
        assert "А мне было нормально."
    testcase d_0021:
        description "chapters/3/script-ch3_1.rpy:105 Даже если втроём — сам факт, что можно спать"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Да хоть и втроём! Я уже счастлив, что сплю на кровати." timeout 60.0
        assert "Да хоть и втроём! Я уже счастлив, что сплю на кровати."
    testcase d_0022:
        description "chapters/3/script-ch3_1.rpy:110 Сайто-сан…"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Сайто-сан…" timeout 60.0
        assert "Сайто-сан…"
    testcase d_0023:
        description "chapters/3/script-ch3_1.rpy:114 Сайто…"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Сайто…" timeout 60.0
        assert "Сайто…"
    testcase d_0024:
        description "chapters/3/script-ch3_1.rpy:119 Хирага-кун…"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Хирага-кун…" timeout 60.0
        assert "Хирага-кун…"
    testcase d_0025:
        description "chapters/3/script-ch3_1.rpy:121 А? Чего это все смотрят на меня с такой жалостью…"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "А? Чего это все смотрят на меня с такой жалостью…" timeout 60.0
        assert "А? Чего это все смотрят на меня с такой жалостью…"
    testcase d_0026:
        description "chapters/3/script-ch3_1.rpy:129 Теперь, когда так сказали — пожалуй, тесно б"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Хотя да, пожалуй, было тесновато." timeout 60.0
        assert "Хотя да, пожалуй, было тесновато."
    testcase d_0027:
        description "chapters/3/script-ch3_1.rpy:132 Вот видишь! Тебе же было неудобно!"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Вот видишь! Тебе же было неудобно!" timeout 60.0
        assert "Вот видишь! Тебе же было неудобно!"
    testcase d_0028:
        description "chapters/3/script-ch3_1.rpy:136 Но это не моя кровать, так что тесно или про"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Но кровать-то не моя, куда уж мне жаловаться, что места мало." timeout 60.0
        assert "Но кровать-то не моя, куда уж мне жаловаться, что места мало."
    testcase d_0029:
        description "chapters/3/script-ch3_1.rpy:140 Ну, я спал на соломе, так что, наверное, мог"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Ну, я спал на соломе, так что, наверное, могу спать где угодно. Аха-ха-ха…" timeout 60.0
        assert "Ну, я спал на соломе, так что, наверное, могу спать где угодно. Аха-ха-ха…"
    testcase d_0030:
        description "chapters/3/script-ch3_1.rpy:144 А-а, вот как…"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "А-а, вот как…" timeout 60.0
        assert "А-а, вот как…"
    testcase d_0031:
        description "chapters/3/script-ch3_1.rpy:153 А давайте попробуем спать вчетвером?"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "А давайте попробуем спать вчетвером?" timeout 60.0
        assert "А давайте попробуем спать вчетвером?"
    testcase d_0032:
        description "chapters/3/script-ch3_1.rpy:157 Ха?"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0033:
        description "chapters/3/script-ch3_1.rpy:163 Мадемуазель Вальер! Сайто-сан… Сайто-сан!!"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Мадемуазель Вальер! Сайто-сан… Сайто-сан!!" timeout 60.0
        assert "Мадемуазель Вальер! Сайто-сан… Сайто-сан!!"
    testcase d_0034:
        description "chapters/3/script-ch3_1.rpy:169 Погоди-ка. Мы же ещё втроём помещались на кр"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Да погодите вы! Мы же втроём легли, а места ещё сколько осталось!" timeout 60.0
        assert "Да погодите вы! Мы же втроём легли, а места ещё сколько осталось!"
    testcase d_0035:
        description "chapters/3/script-ch3_1.rpy:173 Я и подумал, может, и вчетвером поместимся…"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Я и подумал, может, и вчетвером поместимся…" timeout 60.0
        assert "Я и подумал, может, и вчетвером поместимся…"
    testcase d_0036:
        description "chapters/3/script-ch3_1.rpy:177 Хирага-кун, ну ты и гад!"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Хирага-кун, ну ты и гад!" timeout 60.0
        assert "Хирага-кун, ну ты и гад!"
    testcase d_0037:
        description "chapters/3/script-ch3_1.rpy:182 Ч-что!? …А?"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Ч-что!? …А?" timeout 60.0
        assert "Ч-что!? …А?"
    testcase d_0038:
        description "chapters/3/script-ch3_1.rpy:193 Вот видишь? Я же говорила. Скажу, что можно "
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Вот видишь? Я же говорила. Раз я сказала, что можно, значит, можно." timeout 60.0
        assert "Вот видишь? Я же говорила. Раз я сказала, что можно, значит, можно."
    testcase d_0039:
        description "chapters/3/script-ch3_1.rpy:197 Именно, Харуна-сан. Мы ведь живём в комнате "
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Именно, Харуна-сан. Мадемуазель Вальер и так приютила нас у себя." timeout 60.0
        assert "Именно, Харуна-сан. Мадемуазель Вальер и так приютила нас у себя."
    testcase d_0040:
        description "chapters/3/script-ch3_1.rpy:200 Не стоит слишком много себе позволять, верно"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Нам ли ещё привередничать?" timeout 60.0
        assert "Нам ли ещё привередничать?"
    testcase d_0041:
        description "chapters/3/script-ch3_1.rpy:205 И это называется привередничать?"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "И это называется привередничать?" timeout 60.0
        assert "И это называется привередничать?"
    testcase d_0042:
        description "chapters/3/script-ch3_1.rpy:209 А как же! Ещё как!"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "А как же! Ещё как!" timeout 60.0
        assert "А как же! Ещё как!"
    testcase d_0043:
        description "chapters/3/script-ch3_1.rpy:214 Ладно, хватит об этом! Харуна!"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Ладно, хватит об этом! Харуна!" timeout 60.0
        assert "Ладно, хватит об этом! Харуна!"
    testcase d_0044:
        description "chapters/3/script-ch3_1.rpy:218 Д-да."
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Д-да." timeout 60.0
        assert "Д-да."
    testcase d_0045:
        description "chapters/3/script-ch3_1.rpy:221 Ты же больна, да?"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Ты же больна, да?" timeout 60.0
        assert "Ты же больна, да?"
    testcase d_0046:
        description "chapters/3/script-ch3_1.rpy:224 Да, но…"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Да, но…" timeout 60.0
        assert "Да, но…"
    testcase d_0047:
        description "chapters/3/script-ch3_1.rpy:227 Так почему ты не в постели?"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Так почему ты не в постели?" timeout 60.0
        assert "Так почему ты не в постели?"
    testcase d_0048:
        description "chapters/3/script-ch3_1.rpy:231 Именно, Харуна-сан. Без полноценного сна даж"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Верно, Харуна-сан. Если не отлежитесь как следует, даже лёгкая болезнь может затянуться." timeout 60.0
        assert "Верно, Харуна-сан. Если не отлежитесь как следует, даже лёгкая болезнь может затянуться."
    testcase d_0049:
        description "chapters/3/script-ch3_1.rpy:235 Ой. Д-да, вы правы… Буду лежать смирно."
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Ой. Д-да, вы правы… Буду лежать смирно." timeout 60.0
        assert "Ой. Д-да, вы правы… Буду лежать смирно."
    testcase d_0050:
        description "chapters/3/script-ch3_1.rpy:240 Ну же, не стесняйся! Ложись, ложись!"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Ну же, не стесняйся! Ложись, ложись!" timeout 60.0
        assert "Ну же, не стесняйся! Ложись, ложись!"
    testcase d_0051:
        description "chapters/3/script-ch3_1.rpy:244 Вот именно. Вам лучше прилечь, а то ещё хуже станет."
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Вот именно. Вам лучше прилечь, а то ещё хуже станет." timeout 60.0
        assert "Вот именно. Вам лучше прилечь, а то ещё хуже станет."
    testcase d_0052:
        description "chapters/3/script-ch3_1.rpy:246 …Почему это? Обе улыбаются, а мне становится"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "…И чего мне так не по себе? Обе ведь улыбаются…" timeout 60.0
        assert "…И чего мне так не по себе? Обе ведь улыбаются…"
    testcase d_0053:
        description "chapters/3/script-ch3_1.rpy:250 Да уж, женщины — страшная сила…"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Да уж, женщины — страшная сила…" timeout 60.0
        assert "Да уж, женщины — страшная сила…"
    testcase d_0054:
        description "chapters/3/script-ch3_1.rpy:254 Ты что-то сказал?"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Ты что-то сказал?" timeout 60.0
        assert "Ты что-то сказал?"
    testcase d_0055:
        description "chapters/3/script-ch3_1.rpy:257 Д-да нет… Ничего особенного…"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Д-да нет… Ничего особенного…" timeout 60.0
        assert "Д-да нет… Ничего особенного…"
    testcase d_0056:
        description "chapters/3/script-ch3_1.rpy:266 С тех пор как Сиеста и Харуна стали приходит"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "С тех пор как Сиеста и Харуна поселились у Луизы, я каждый день жду в коридоре, пока они переоденутся." timeout 60.0
        assert "С тех пор как Сиеста и Харуна поселились у Луизы, я каждый день жду в коридоре, пока они переоденутся."
    testcase d_0057:
        description "chapters/3/script-ch3_1.rpy:269 А в чём же была моя роль всё это время, пока"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "А ведь раньше я сам помогал Луизе одеваться… За кого она меня тогда принимала?" timeout 60.0
        assert "А ведь раньше я сам помогал Луизе одеваться… За кого она меня тогда принимала?"
    testcase d_0058:
        description "chapters/3/script-ch3_1.rpy:272 Приветствую! А ты что здесь делаешь?"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Приветствую! А ты что здесь делаешь?" timeout 60.0
        assert "Приветствую! А ты что здесь делаешь?"
    testcase d_0059:
        description "chapters/3/script-ch3_1.rpy:276 М? А, это ты, Гиш."
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "М? А, это ты, Гиш." timeout 60.0
        assert "М? А, это ты, Гиш."
    testcase d_0060:
        description "chapters/3/script-ch3_1.rpy:280 «А, это ты»? Что за невежливое приветствие!"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "«А, это ты»? Что за невежливое приветствие!" timeout 60.0
        assert "«А, это ты»? Что за невежливое приветствие!"
    testcase d_0061:
        description "chapters/3/script-ch3_1.rpy:284 …Ладно. Аристократ не вспыхивает по пустякам"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "…Впрочем, ладно. Аристократ не станет сердиться по пустякам. Будь благодарен мне за великодушие." timeout 60.0
        assert "…Впрочем, ладно. Аристократ не станет сердиться по пустякам. Будь благодарен мне за великодушие."
    testcase d_0062:
        description "chapters/3/script-ch3_1.rpy:288 Да-да, спасибо-спасибо… Кстати, а что Гиш ту"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Да-да, спасибо, спасибо… Ты-то что здесь делаешь, Гиш? Это же женское общежитие." timeout 60.0
        assert "Да-да, спасибо, спасибо… Ты-то что здесь делаешь, Гиш? Это же женское общежитие."
    testcase d_0063:
        description "chapters/3/script-ch3_1.rpy:292 Меня позвала Монморанси. Ах, быть таким попу"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Меня позвала Монморанси. Ах, как же нелегко быть любимцем дам!" timeout 60.0
        assert "Меня позвала Монморанси. Ах, как же нелегко быть любимцем дам!"
    testcase d_0064:
        description "chapters/3/script-ch3_1.rpy:294 Ну, наверное, Монмон уличила его в измене ил"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Небось Монмон опять поймала его на измене, вот и вызвала к себе…" timeout 60.0
        assert "Небось Монмон опять поймала его на измене, вот и вызвала к себе…"
    testcase d_0065:
        description "chapters/3/script-ch3_1.rpy:298 Что-то говорил?"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Что-то говорил?" timeout 60.0
        assert "Что-то говорил?"
    testcase d_0066:
        description "chapters/3/script-ch3_1.rpy:302 Да нет, ничего я не сказал."
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Да нет, ничего я не сказал." timeout 60.0
        assert "Да нет, ничего я не сказал."
    testcase d_0067:
        description "chapters/3/script-ch3_1.rpy:305 Кстати, а почему тебя выгнали из комнаты? Оп"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Кстати, а почему тебя выгнали из комнаты? Опять разозлил Луизу, что ли?" timeout 60.0
        assert "Кстати, а почему тебя выгнали из комнаты? Опять разозлил Луизу, что ли?"
    testcase d_0068:
        description "chapters/3/script-ch3_1.rpy:309 Я её совсем не злил. Просто они переодеваютс"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Да не злил я её. Просто Луиза с девчонками переодеваются, вот меня и выставили за дверь." timeout 60.0
        assert "Да не злил я её. Просто Луиза с девчонками переодеваются, вот меня и выставили за дверь."
    testcase d_0069:
        description "chapters/3/script-ch3_1.rpy:313 Хм, неприятная история…"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Хм, неприятная история…" timeout 60.0
        assert "Хм, неприятная история…"
    testcase d_0070:
        description "chapters/3/script-ch3_1.rpy:317 Ну да."
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Ну да." timeout 60.0
        assert "Ну да."
    testcase d_0071:
        description "chapters/3/script-ch3_1.rpy:321 Говоришь так, а сам-то внутрь попасть хочешь"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Говоришь так, а сам-то внутрь попасть хочешь, напарник?" timeout 60.0
        assert "Говоришь так, а сам-то внутрь попасть хочешь, напарник?"
    testcase d_0072:
        description "chapters/3/script-ch3_1.rpy:326 Н-не неси чушь. Я бы на такое страшное дело "
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Н-не говори ерунды! Да я в жизни на такое не решусь!" timeout 60.0
        assert "Н-не говори ерунды! Да я в жизни на такое не решусь!"
    testcase d_0073:
        description "chapters/3/script-ch3_1.rpy:330 Почему это страшно? Говорят же, ты помогал Л"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Почему это страшно? Говорят же, ты помогал Луизе переодеваться?" timeout 60.0
        assert "Почему это страшно? Говорят же, ты помогал Луизе переодеваться?"
    testcase d_0074:
        description "chapters/3/script-ch3_1.rpy:334 Это совсем другое дело."
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Это совсем другое дело." timeout 60.0
        assert "Это совсем другое дело."
    testcase d_0075:
        description "chapters/3/script-ch3_1.rpy:338 Ну, от души восхищаюсь твоей выдержкой, напа"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Ну, от души восхищаюсь твоей выдержкой, напарник." timeout 60.0
        assert "Ну, от души восхищаюсь твоей выдержкой, напарник."
    testcase d_0076:
        description "chapters/3/script-ch3_1.rpy:343 Кстати, а кто тебе нравится, Сайто?"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Кстати, а кто тебе нравится, Сайто?" timeout 60.0
        assert "Кстати, а кто тебе нравится, Сайто?"
    testcase d_0077:
        description "chapters/3/script-ch3_1.rpy:347 С чего ты вдруг об этом?"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "С чего ты вдруг об этом?" timeout 60.0
        assert "С чего ты вдруг об этом?"
    testcase d_0078:
        description "chapters/3/script-ch3_1.rpy:351 Просто из любопытства. Хотелось узнать, како"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Просто из любопытства. Хотелось узнать, каково это — жить с тремя девушками." timeout 60.0
        assert "Просто из любопытства. Хотелось узнать, каково это — жить с тремя девушками."
    testcase d_0079:
        description "chapters/3/script-ch3_1.rpy:354 Ты же всегда держишь рядом несколько девушек"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "И это говорит тот, вокруг кого вечно вьются девчонки." timeout 60.0
        assert "И это говорит тот, вокруг кого вечно вьются девчонки."
    testcase d_0080:
        description "chapters/3/script-ch3_1.rpy:358 А? Ты что-то сказала?"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "А? Ты что-то сказала?" timeout 60.0
        assert "А? Ты что-то сказала?"
    testcase d_0081:
        description "chapters/3/script-ch3_1.rpy:362 Да нет. А вообще — с чего бы мне такое нелов"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Не-е-ет. Да и как я тебе такое скажу? Стыдно же!" timeout 60.0
        assert "Не-е-ет. Да и как я тебе такое скажу? Стыдно же!"
    testcase d_0082:
        description "chapters/3/script-ch3_1.rpy:366 Мы же с тобой друзья. Скажешь мне по секрету?"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Мы же с тобой друзья. Скажешь мне по секрету?" timeout 60.0
        assert "Мы же с тобой друзья. Скажешь мне по секрету?"
    testcase d_0083:
        description "chapters/3/script-ch3_1.rpy:370 Н-ну да…"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Н-ну да…" timeout 60.0
        assert "Н-ну да…"
    testcase d_0084:
        description "chapters/3/script-ch3_1.rpy:378 Наверное, всё-таки Луиза. Хотя просто потому"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Наверное, всё-таки Луиза. Но только потому, что она моя хозяйка! Ты там ничего такого не подумай, я в неё не влюблён." timeout 60.0
        assert "Наверное, всё-таки Луиза. Но только потому, что она моя хозяйка! Ты там ничего такого не подумай, я в неё не влюблён."
    testcase d_0085:
        description "chapters/3/script-ch3_1.rpy:382 Понятно. Значит, как фамильяр, ты поставил х"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Понимаю. Как и подобает фамильяру, ты отдал предпочтение хозяйке." timeout 60.0
        assert "Понимаю. Как и подобает фамильяру, ты отдал предпочтение хозяйке."
    testcase d_0086:
        description "chapters/3/script-ch3_1.rpy:387 Ну да, верно. Не думаю, чтобы простолюдин вр"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Впрочем, вряд ли у такого простолюдина, как ты, есть хоть какие-то шансы с аристократкой вроде Луизы." timeout 60.0
        assert "Впрочем, вряд ли у такого простолюдина, как ты, есть хоть какие-то шансы с аристократкой вроде Луизы."
    testcase d_0087:
        description "chapters/3/script-ch3_1.rpy:391 Да-да, простите-простите."
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Да-да, простите-простите." timeout 60.0
        assert "Да-да, простите-простите."
    testcase d_0088:
        description "chapters/3/script-ch3_1.rpy:399 Даже если Сиеста занимает мои мысли… это про"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Пожалуй, меня интересует Сиеста. Только интересует, и всё! Между нами ничего нет." timeout 60.0
        assert "Пожалуй, меня интересует Сиеста. Только интересует, и всё! Между нами ничего нет."
    testcase d_0089:
        description "chapters/3/script-ch3_1.rpy:402 Понятно, значит, горничная. Кажется, она чес"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "А, та горничная. Похоже, она честная и порядочная. Чем тебе не пара?" timeout 60.0
        assert "А, та горничная. Похоже, она честная и порядочная. Чем тебе не пара?"
    testcase d_0090:
        description "chapters/3/script-ch3_1.rpy:406 Кстати, а у тебя в комнате нет горничной или"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Кстати, а у тебя разве нет своей горничной? Ты ведь тоже вроде как аристократ?" timeout 60.0
        assert "Кстати, а у тебя разве нет своей горничной? Ты ведь тоже вроде как аристократ?"
    testcase d_0091:
        description "chapters/3/script-ch3_1.rpy:410 Я не настолько богат, чтобы тащить с собой с"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Видишь ли, я не настолько богат, чтобы повсюду возить с собой слугу. Вот и в академию приехал без него." timeout 60.0
        assert "Видишь ли, я не настолько богат, чтобы повсюду возить с собой слугу. Вот и в академию приехал без него."
    testcase d_0092:
        description "chapters/3/script-ch3_1.rpy:414 А-а…"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "А-а…" timeout 60.0
        assert "А-а…"
    testcase d_0093:
        description "chapters/3/script-ch3_1.rpy:422 Может, Харуна? Мы ведь учились в одном класс"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Может, Харуна? Мы ведь учились в одном классе — сказать, что мне всё равно, было бы враньём." timeout 60.0
        assert "Может, Харуна? Мы ведь учились в одном классе — сказать, что мне всё равно, было бы враньём."
    testcase d_0094:
        description "chapters/3/script-ch3_1.rpy:426 Хотя всё лишь в мыслях — между нами ничего н"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Но она мне просто небезразлична, и всё! Между нами ничего нет." timeout 60.0
        assert "Но она мне просто небезразлична, и всё! Между нами ничего нет."
    testcase d_0095:
        description "chapters/3/script-ch3_1.rpy:430 Харуна? А, та самая девушка. В ней есть что-"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Харуна? А, та самая девушка. В ней есть что-то загадочное." timeout 60.0
        assert "Харуна? А, та самая девушка. В ней есть что-то загадочное."
    testcase d_0096:
        description "chapters/3/script-ch3_1.rpy:434 В-вот как?"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "В-вот как?" timeout 60.0
        assert "В-вот как?"
    testcase d_0097:
        description "chapters/3/script-ch3_1.rpy:437 Да. Девушки вроде её обычно многое скрывают "
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Да. Такие девушки часто многое о себе скрывают. Будь осторожен, Сайто." timeout 60.0
        assert "Да. Такие девушки часто многое о себе скрывают. Будь осторожен, Сайто."
    testcase d_0098:
        description "chapters/3/script-ch3_1.rpy:441 Ладно, учту."
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "Ладно, учту." timeout 60.0
        assert "Ладно, учту."
    testcase d_0099:
        description "chapters/3/script-ch3_1.rpy:450 Сайто-о-о! Мы уже переоделись, заходи!"
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "Сайто-о-о! Мы уже переоделись, заходи!" timeout 60.0
        assert "Сайто-о-о! Мы уже переоделись, заходи!"
    testcase d_0100:
        description "chapters/3/script-ch3_1.rpy:454 Ох, хозяйка зовёт тебя, Сайто."
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "Ох, хозяйка зовёт тебя, Сайто." timeout 60.0
        assert "Ох, хозяйка зовёт тебя, Сайто."
    testcase d_0101:
        description "chapters/3/script-ch3_1.rpy:458 Да-да. Что ж, вернусь-ка в комнату."
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "Да-да. Что ж, вернусь-ка в комнату." timeout 60.0
        assert "Да-да. Что ж, вернусь-ка в комнату."
    testcase d_0102:
        description "chapters/3/script-ch3_1.rpy:462 Кстати, о том, что было только что — никому "
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "И смотри, о нашем разговоре никому ни слова!" timeout 60.0
        assert "И смотри, о нашем разговоре никому ни слова!"
    testcase d_0103:
        description "chapters/3/script-ch3_1.rpy:466 Понял, понял. Я ведь тоже из тех, кто держит"
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "Знаю, знаю. Представь себе, я умею хранить секреты." timeout 60.0
        assert "Знаю, знаю. Представь себе, я умею хранить секреты."
    testcase d_0104:
        description "chapters/3/script-ch3_1.rpy:469 Монмон тоже говорила то же самое, а потом бо"
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "Монмон тоже так говорила, а потом всё разболтала…" timeout 60.0
        assert "Монмон тоже так говорила, а потом всё разболтала…"
    testcase d_0105:
        description "chapters/3/script-ch3_1.rpy:473 Ну, рассчитываю на тебя. Пока."
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "Ну, рассчитываю на тебя. Пока." timeout 60.0
        assert "Ну, рассчитываю на тебя. Пока."
    testcase d_0106:
        description "chapters/3/script-ch3_2.rpy:21 Ну что ж, мадемуазель Вальер. Харуна-сан, у "
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Что ж, мадемуазель Вальер, Харуна-сан, с вашего позволения, я пойду. Мне пора на работу." timeout 60.0
        assert "Что ж, мадемуазель Вальер, Харуна-сан, с вашего позволения, я пойду. Мне пора на работу."
    testcase d_0107:
        description "chapters/3/script-ch3_2.rpy:26 Хорошо. Работай усердно."
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Хорошо. Работай усердно." timeout 60.0
        assert "Хорошо. Работай усердно."
    testcase d_0108:
        description "chapters/3/script-ch3_2.rpy:29 Тогда разрешите откланяться."
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Тогда разрешите откланяться." timeout 60.0
        assert "Тогда разрешите откланяться."
    testcase d_0109:
        description "chapters/3/script-ch3_2.rpy:36 А, Сиеста — ты на работу?"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "А, Сиеста — ты на работу?" timeout 60.0
        assert "А, Сиеста — ты на работу?"
    testcase d_0110:
        description "chapters/3/script-ch3_2.rpy:39 А, Сайто-сан. Позвольте пройти."
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "А, Сайто-сан. Позвольте пройти." timeout 60.0
        assert "А, Сайто-сан. Позвольте пройти."
    testcase d_0111:
        description "chapters/3/script-ch3_2.rpy:42 Удачи на работе!"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Удачи на работе!" timeout 60.0
        assert "Удачи на работе!"
    testcase d_0112:
        description "chapters/3/script-ch3_2.rpy:47 Спасибо, я постараюсь. До встречи."
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Спасибо, я постараюсь. До встречи." timeout 60.0
        assert "Спасибо, я постараюсь. До встречи."
    testcase d_0113:
        description "chapters/3/script-ch3_2.rpy:54 Сайто, прости, что я тебя выставила за дверь."
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Сайто, прости, что я тебя выставила за дверь." timeout 60.0
        assert "Сайто, прости, что я тебя выставила за дверь."
    testcase d_0114:
        description "chapters/3/script-ch3_2.rpy:57 Луиза, не переживай."
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Луиза, не переживай." timeout 60.0
        assert "Луиза, не переживай."
    testcase d_0115:
        description "chapters/3/script-ch3_2.rpy:62 Я даже немного рад — думал, ты понемногу нач"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Я даже немного рад. Может, ты наконец-то начинаешь видеть во мне мужчину." timeout 60.0
        assert "Я даже немного рад. Может, ты наконец-то начинаешь видеть во мне мужчину."
    testcase d_0116:
        description "chapters/3/script-ch3_2.rpy:67 Я ничего такого не думала. Дело в приличиях "
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Я ничего такого не думала. Дело в приличиях — в приличиях!" timeout 60.0
        assert "Я ничего такого не думала. Дело в приличиях — в приличиях!"
    testcase d_0117:
        description "chapters/3/script-ch3_2.rpy:72 Угу, угу. Вот как…"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Угу, угу. Вот как…" timeout 60.0
        assert "Угу, угу. Вот как…"
    testcase d_0118:
        description "chapters/3/script-ch3_2.rpy:77 Кстати, Харуна, как ты себя чувствуешь?"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Кстати, Харуна, как ты себя чувствуешь?" timeout 60.0
        assert "Кстати, Харуна, как ты себя чувствуешь?"
    testcase d_0119:
        description "chapters/3/script-ch3_2.rpy:82 Да, в порядке. Хирага-кун, прости, что из-за"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Да, всё хорошо. Прости, что заставила тебя волноваться, Хирага-кун." timeout 60.0
        assert "Да, всё хорошо. Прости, что заставила тебя волноваться, Хирага-кун."
    testcase d_0120:
        description "chapters/3/script-ch3_2.rpy:85 Раз так хорошо… Не перенапрягайся. Занятий-т"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Ну и хорошо… Только не перенапрягайся. Тебе ведь на занятия не надо, так что отдыхай." timeout 60.0
        assert "Ну и хорошо… Только не перенапрягайся. Тебе ведь на занятия не надо, так что отдыхай."
    testcase d_0121:
        description "chapters/3/script-ch3_2.rpy:90 Да… Спасибо."
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Да… Спасибо." timeout 60.0
        assert "Да… Спасибо."
    testcase d_0122:
        description "chapters/3/script-ch3_2.rpy:95 У-у-у…"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "У-у-у…" timeout 60.0
        assert "У-у-у…"
    testcase d_0123:
        description "chapters/3/script-ch3_2.rpy:98 Что такое, Луиза?"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Что такое, Луиза?" timeout 60.0
        assert "Что такое, Луиза?"
    testcase d_0124:
        description "chapters/3/script-ch3_2.rpy:108 Может, тебе нездоровится?"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Может, тебе нездоровится?" timeout 60.0
        assert "Может, тебе нездоровится?"
    testcase d_0125:
        description "chapters/3/script-ch3_2.rpy:113 К-конечно нет! Просто поворчала немного."
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "К-конечно нет! Просто поворчала немного." timeout 60.0
        assert "К-конечно нет! Просто поворчала немного."
    testcase d_0126:
        description "chapters/3/script-ch3_2.rpy:118 Но ты же не станешь ворчать просто так?"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Но ты же не станешь ворчать просто так?" timeout 60.0
        assert "Но ты же не станешь ворчать просто так?"
    testcase d_0127:
        description "chapters/3/script-ch3_2.rpy:123 Всё в порядке, не переживай."
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Всё в порядке, не переживай." timeout 60.0
        assert "Всё в порядке, не переживай."
    testcase d_0128:
        description "chapters/3/script-ch3_2.rpy:126 Ну, ладно… Если нездорова — сразу говори, ла"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Ну ладно… Только если тебе станет плохо, сразу скажи." timeout 60.0
        assert "Ну ладно… Только если тебе станет плохо, сразу скажи."
    testcase d_0129:
        description "chapters/3/script-ch3_2.rpy:131 Понятно!"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Понятно!" timeout 60.0
        assert "Понятно!"
    testcase d_0130:
        description "chapters/3/script-ch3_2.rpy:143 Спать хочешь?"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Спать хочешь?" timeout 60.0
        assert "Спать хочешь?"
    testcase d_0131:
        description "chapters/3/script-ch3_2.rpy:148 Откуда ты это взял?"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Откуда ты это взял?" timeout 60.0
        assert "Откуда ты это взял?"
    testcase d_0132:
        description "chapters/3/script-ch3_2.rpy:153 Да так, показалось."
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Да так, показалось." timeout 60.0
        assert "Да так, показалось."
    testcase d_0133:
        description "chapters/3/script-ch3_2.rpy:158 Не решай за других, как они себя чувствуют, "
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Тебе показалось, а ты уже за меня решил, как я себя чувствую!" timeout 60.0
        assert "Тебе показалось, а ты уже за меня решил, как я себя чувствую!"
    testcase d_0134:
        description "chapters/3/script-ch3_2.rpy:166 Да-да."
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Да-да." timeout 60.0
        assert "Да-да."
    testcase d_0135:
        description "chapters/3/script-ch3_2.rpy:175 Может, проголодалась? До обеда ещё далеко."
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Может, проголодалась? До обеда ещё далеко." timeout 60.0
        assert "Может, проголодалась? До обеда ещё далеко."
    testcase d_0136:
        description "chapters/3/script-ch3_2.rpy:180 Я не такая прожорливая, как ты! Не сравнивай"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Я не такая прожорливая, как ты! Не сравнивай меня с собой!" timeout 60.0
        assert "Я не такая прожорливая, как ты! Не сравнивай меня с собой!"
    testcase d_0137:
        description "chapters/3/script-ch3_2.rpy:188 Понятненько."
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "Понятненько." timeout 60.0
        assert "Понятненько."
    testcase d_0138:
        description "chapters/3/script-ch3_2.rpy:198 Ну а у меня дела, так что пойду вперёд. Сайт"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "Ну, у меня ещё дела, так что я пойду. Сайто, ты приходи в класс попозже." timeout 60.0
        assert "Ну, у меня ещё дела, так что я пойду. Сайто, ты приходи в класс попозже."
    testcase d_0139:
        description "chapters/3/script-ch3_2.rpy:203 А? Почему?"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "А? Почему?" timeout 60.0
        assert "А? Почему?"
    testcase d_0140:
        description "chapters/3/script-ch3_2.rpy:208 …В-в общем, со мной ты не пойдёшь, Сайто!"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "…В-в общем, со мной ты не пойдёшь, Сайто!" timeout 60.0
        assert "…В-в общем, со мной ты не пойдёшь, Сайто!"
    testcase d_0141:
        description "chapters/3/script-ch3_2.rpy:213 Ничего ты так и не объяснила."
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "Ничего ты так и не объяснила." timeout 60.0
        assert "Ничего ты так и не объяснила."
    testcase d_0142:
        description "chapters/3/script-ch3_2.rpy:218 И ты, Харуна! Ты больная — так что лежи смир"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "А ты, Харуна! Ты ведь болеешь, так что лежи смирно и отдыхай, ясно!?" timeout 60.0
        assert "А ты, Харуна! Ты ведь болеешь, так что лежи смирно и отдыхай, ясно!?"
    testcase d_0143:
        description "chapters/3/script-ch3_2.rpy:226 Д-да…"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "Д-да…" timeout 60.0
        assert "Д-да…"
    testcase d_0144:
        description "chapters/3/script-ch3_2.rpy:231 Видно, Луиза по-своему волнуется за Харуну."
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "Видно, Луиза по-своему волнуется за Харуну." timeout 60.0
        assert "Видно, Луиза по-своему волнуется за Харуну."
    testcase d_0145:
        description "chapters/3/script-ch3_2.rpy:234 Ты так думаешь…"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "Ты так думаешь…" timeout 60.0
        assert "Ты так думаешь…"
    testcase d_0146:
        description "chapters/3/script-ch3_2.rpy:239 А? Ты что-то сказала?"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "А? Ты что-то сказала?" timeout 60.0
        assert "А? Ты что-то сказала?"
    testcase d_0147:
        description "chapters/3/script-ch3_2.rpy:244 Нет, ничего."
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "Нет, ничего." timeout 60.0
        assert "Нет, ничего."
    testcase d_0148:
        description "chapters/3/script-ch3_2.rpy:249 Интересно всё-таки, что там у Луизы за дела…"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "Интересно всё-таки, что там у Луизы за дела…" timeout 60.0
        assert "Интересно всё-таки, что там у Луизы за дела…"
    testcase d_0149:
        description "chapters/3/script-ch3_2.rpy:261 Фу, неинтересно! Мой фамильяр, а заботится л"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "Ну вот, как же обидно! Он же мой фамильяр, а только и делает, что носится с Харуной!!" timeout 60.0
        assert "Ну вот, как же обидно! Он же мой фамильяр, а только и делает, что носится с Харуной!!"
    testcase d_0150:
        description "chapters/3/script-ch3_2.rpy:264 Сиеста, ты ведь тоже так думаешь?"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "Сиеста, ты ведь тоже так думаешь?" timeout 60.0
        assert "Сиеста, ты ведь тоже так думаешь?"
    testcase d_0151:
        description "chapters/3/script-ch3_2.rpy:269 Д-да… Это нечестно со стороны Харуна-сан — с"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "Д-да… Нечестно со стороны Харуны-сан притворяться больной, чтобы Сайто-сан за ней ухаживал." timeout 60.0
        assert "Д-да… Нечестно со стороны Харуны-сан притворяться больной, чтобы Сайто-сан за ней ухаживал."
    testcase d_0152:
        description "chapters/3/script-ch3_2.rpy:274 Но мне, может, даже немного радостно — благо"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "Хотя я, пожалуй, даже немного рада. Зато мне удалось поспать рядом с Сайто-сан… Хи-хи…" timeout 60.0
        assert "Хотя я, пожалуй, даже немного рада. Зато мне удалось поспать рядом с Сайто-сан… Хи-хи…"
    testcase d_0153:
        description "chapters/3/script-ch3_2.rpy:279 А? Что-то сказала?"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "А? Что-то сказала?" timeout 60.0
        assert "А? Что-то сказала?"
    testcase d_0154:
        description "chapters/3/script-ch3_2.rpy:284 Нет, ничего…"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "Нет, ничего…" timeout 60.0
        assert "Нет, ничего…"
    testcase d_0155:
        description "chapters/3/script-ch3_2.rpy:289 Непростимо-о! Сайто ведь мог и не вестись на"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "Ну как тут не злиться! И как только Сайто мог купиться на этот спектакль!? Сразу же видно, что Харуна притворяется!" timeout 60.0
        assert "Ну как тут не злиться! И как только Сайто мог купиться на этот спектакль!? Сразу же видно, что Харуна притворяется!"
    testcase d_0156:
        description "chapters/3/script-ch3_2.rpy:292 Мадемуазель Вальер. Я бы хотела, чтобы Харун"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "Мадемуазель Вальер, я бы хотела, чтобы Харуна-сан сама призналась, что притворяется больной." timeout 60.0
        assert "Мадемуазель Вальер, я бы хотела, чтобы Харуна-сан сама призналась, что притворяется больной."
    testcase d_0157:
        description "chapters/3/script-ch3_2.rpy:297 А не проще ли нам самим всё рассказать Сайто?"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "А не проще ли нам самим всё рассказать Сайто?" timeout 60.0
        assert "А не проще ли нам самим всё рассказать Сайто?"
    testcase d_0158:
        description "chapters/3/script-ch3_2.rpy:302 Вы уверены? Это всё-таки болезнь другого чел"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "Вы думаете? Ведь только она сама знает, как себя чувствует. Откуда это знать нам?" timeout 60.0
        assert "Вы думаете? Ведь только она сама знает, как себя чувствует. Откуда это знать нам?"
    testcase d_0159:
        description "chapters/3/script-ch3_2.rpy:307 Тогда просто используем магию. Наверняка най"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "Тогда просто используем магию. Наверняка найдётся подходящее заклинание." timeout 60.0
        assert "Тогда просто используем магию. Наверняка найдётся подходящее заклинание."
    testcase d_0160:
        description "chapters/3/script-ch3_2.rpy:312 Мадемуазель Вальер, если позволите — у меня "
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "Мадемуазель Вальер, если позволите — у меня есть хорошая идея…" timeout 60.0
        assert "Мадемуазель Вальер, если позволите — у меня есть хорошая идея…"
    testcase d_0161:
        description "chapters/3/script-ch3_2.rpy:317 А? Какая, какая!?"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "А? Какая, какая!?" timeout 60.0
        assert "А? Какая, какая!?"
    testcase d_0162:
        description "chapters/3/script-ch3_2.rpy:322 А что, если мы… … … Как вам такая идея?"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "А что, если мы… … … Как вам такая идея?" timeout 60.0
        assert "А что, если мы… … … Как вам такая идея?"
    testcase d_0163:
        description "chapters/3/script-ch3_2.rpy:327 …Мне нравится! Хорошо, приступим!"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "…Мне нравится! Хорошо, приступим!" timeout 60.0
        assert "…Мне нравится! Хорошо, приступим!"
    testcase d_0164:
        description "chapters/3/script-ch3_2.rpy:330 Тогда позже всё подготовлю…"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "Тогда позже всё подготовлю…" timeout 60.0
        assert "Тогда позже всё подготовлю…"
    testcase d_0165:
        description "chapters/3/script-ch3_2.rpy:335 Нфуфуфуфу… Погляди-ка, Харуна! Я непременно "
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "Хи-хи-хи… Ну погоди, Харуна! Уж я-то докажу, что ты только притворяешься больной!" timeout 60.0
        assert "Хи-хи-хи… Ну погоди, Харуна! Уж я-то докажу, что ты только притворяешься больной!"
    testcase d_0166:
        description "chapters/3/script-ch3_2.rpy:345 Как обычно, я понятия не имею, о чём этот ур"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Как обычно, я понятия не имею, о чём этот урок." timeout 60.0
        assert "Как обычно, я понятия не имею, о чём этот урок."
    testcase d_0167:
        description "chapters/3/script-ch3_2.rpy:347 Аристократам, что каждый день ходят на такие"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Тяжело же аристократам каждый день сидеть на таких уроках. Я-то почти всё время сплю…" timeout 60.0
        assert "Тяжело же аристократам каждый день сидеть на таких уроках. Я-то почти всё время сплю…"
    testcase d_0168:
        description "chapters/3/script-ch3_2.rpy:349 Но Луиза сегодня на уроке какая-то слишком в"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "А Луиза сегодня прямо сияет на уроке. Случилось у неё что-нибудь хорошее, что ли?" timeout 60.0
        assert "А Луиза сегодня прямо сияет на уроке. Случилось у неё что-нибудь хорошее, что ли?"
    testcase d_0169:
        description "chapters/3/script-ch3_2.rpy:354 …А? Чего мне в лицо уставился? У меня что-то"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "…М? Ты чего так на меня уставился? У меня что-то на лице?" timeout 60.0
        assert "…М? Ты чего так на меня уставился? У меня что-то на лице?"
    testcase d_0170:
        description "chapters/3/script-ch3_2.rpy:359 Нет, просто ты сегодня на уроке веселишься б"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Да нет, просто ты сегодня на уроке веселее обычного. Случилось что-нибудь хорошее?" timeout 60.0
        assert "Да нет, просто ты сегодня на уроке веселее обычного. Случилось что-нибудь хорошее?"
    testcase d_0171:
        description "chapters/3/script-ch3_2.rpy:364 Ой! Д-да ничего такого!"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Ой! Д-да ничего такого!" timeout 60.0
        assert "Ой! Д-да ничего такого!"
    testcase d_0172:
        description "chapters/3/script-ch3_2.rpy:369 Правда? Ты правда ничего от меня не скрываеш"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Правда? Ты правда ничего от меня не скрываешь?" timeout 60.0
        assert "Правда? Ты правда ничего от меня не скрываешь?"
    testcase d_0173:
        description "chapters/3/script-ch3_2.rpy:374 Я-я ничего не скрываю."
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Я-я ничего не скрываю." timeout 60.0
        assert "Я-я ничего не скрываю."
    testcase d_0174:
        description "chapters/3/script-ch3_2.rpy:379 И вообще, Сайто — сам ты не можешь не думать"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Лучше скажи, Сайто, ты же сам места себе не находишь, всё думаешь, как там Харуна!?" timeout 60.0
        assert "Лучше скажи, Сайто, ты же сам места себе не находишь, всё думаешь, как там Харуна!?"
    testcase d_0175:
        description "chapters/3/script-ch3_2.rpy:382 Что с тобой, Луиза? Вдруг ни с чего про Хару"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Ты чего, Луиза? С чего это ты вдруг про Харуну…" timeout 60.0
        assert "Ты чего, Луиза? С чего это ты вдруг про Харуну…"
    testcase d_0176:
        description "chapters/3/script-ch3_2.rpy:392 Да не особо… Думаю, с ней всё в порядке."
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Да не особо… Думаю, с ней всё в порядке." timeout 60.0
        assert "Да не особо… Думаю, с ней всё в порядке."
    testcase d_0177:
        description "chapters/3/script-ch3_2.rpy:397 Что? Сайто, ты это серьёзно?"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Что? Сайто, ты это серьёзно?" timeout 60.0
        assert "Что? Сайто, ты это серьёзно?"
    testcase d_0178:
        description "chapters/3/script-ch3_2.rpy:405 Не о чём тут волноваться — она же в твоей ко"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "А что такого? Она же спит у тебя в комнате. Что с ней станется?" timeout 60.0
        assert "А что такого? Она же спит у тебя в комнате. Что с ней станется?"
    testcase d_0179:
        description "chapters/3/script-ch3_2.rpy:408 К тому же Сиеста говорила, что будет навещат"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "К тому же Сиеста говорила, что будет навещать её, когда освободится…" timeout 60.0
        assert "К тому же Сиеста говорила, что будет навещать её, когда освободится…"
    testcase d_0180:
        description "chapters/3/script-ch3_2.rpy:413 Н-ну да, ты прав. Может, с ней и правда всё в порядке."
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Н-ну да, ты прав. Может, с ней и правда всё в порядке." timeout 60.0
        assert "Н-ну да, ты прав. Может, с ней и правда всё в порядке."
    testcase d_0181:
        description "chapters/3/script-ch3_2.rpy:422 Ну да, немного волнуюсь. Она же болеет и леж"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Ну да, немного волнуюсь. Она ведь слегла." timeout 60.0
        assert "Ну да, немного волнуюсь. Она ведь слегла."
    testcase d_0182:
        description "chapters/3/script-ch3_2.rpy:427 У-у…"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "У-у…" timeout 60.0
        assert "У-у…"
    testcase d_0183:
        description "chapters/3/script-ch3_2.rpy:432 Но это, похоже, не болезнь, угрожающая жизни"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Но её жизни вроде ничего не угрожает. Думаю, отлежится и поправится, так что я не особо переживаю." timeout 60.0
        assert "Но её жизни вроде ничего не угрожает. Думаю, отлежится и поправится, так что я не особо переживаю."
    testcase d_0184:
        description "chapters/3/script-ch3_2.rpy:437 Э, неужели?"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Э, неужели?" timeout 60.0
        assert "Э, неужели?"
    testcase d_0185:
        description "chapters/3/script-ch3_2.rpy:440 Ага, я ведь волнованием не ускорю её выздоро"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Ага. Сколько ни волнуйся, быстрее она от этого не поправится." timeout 60.0
        assert "Ага. Сколько ни волнуйся, быстрее она от этого не поправится."
    testcase d_0186:
        description "chapters/3/script-ch3_2.rpy:445 Но всё равно хочется, чтобы она скорее попра"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Но всё равно хочется, чтобы она скорее поправилась." timeout 60.0
        assert "Но всё равно хочется, чтобы она скорее поправилась."
    testcase d_0187:
        description "chapters/3/script-ch3_2.rpy:450 …"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0188:
        description "chapters/3/script-ch3_2.rpy:455 Что такое? Чего ты так на меня зыркаешь?"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Что такое? Чего ты так на меня зыркаешь?" timeout 60.0
        assert "Что такое? Чего ты так на меня зыркаешь?"
    testcase d_0189:
        description "chapters/3/script-ch3_2.rpy:460 Ничего я не зыркаю…"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Ничего я не зыркаю…" timeout 60.0
        assert "Ничего я не зыркаю…"
    testcase d_0190:
        description "chapters/3/script-ch3_2.rpy:472 Да, ты права. Я и правда за неё волнуюсь."
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Да, ты права. Я и правда за неё волнуюсь." timeout 60.0
        assert "Да, ты права. Я и правда за неё волнуюсь."
    testcase d_0191:
        description "chapters/3/script-ch3_2.rpy:477 Ммм…"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Ммм…" timeout 60.0
        assert "Ммм…"
    testcase d_0192:
        description "chapters/3/script-ch3_2.rpy:482 Для Харуны я единственный знакомый в этом ми"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Харуна в этом мире только меня и знает. Я же должен о ней позаботиться." timeout 60.0
        assert "Харуна в этом мире только меня и знает. Я же должен о ней позаботиться."
    testcase d_0193:
        description "chapters/3/script-ch3_2.rpy:487 Но я доставляю немало хлопот тебе и Сиесте —"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Но из-за меня у вас с Сиестой и правда прибавилось хлопот. Прости." timeout 60.0
        assert "Но из-за меня у вас с Сиестой и правда прибавилось хлопот. Прости."
    testcase d_0194:
        description "chapters/3/script-ch3_2.rpy:492 Д-да… Да я вообще-то не против…"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "Д-да… Да я вообще-то не против…" timeout 60.0
        assert "Д-да… Да я вообще-то не против…"
    testcase d_0195:
        description "chapters/3/script-ch3_2.rpy:502 Что такое? Я что-то не то сказал?"
        $ qa_reset_state()
        run Jump("ch3_157")
        advance until "Что такое? Я что-то не то сказал?" timeout 60.0
        assert "Что такое? Я что-то не то сказал?"
    testcase d_0196:
        description "chapters/3/script-ch3_2.rpy:507 Нет, ничего такого ты не сказал."
        $ qa_reset_state()
        run Jump("ch3_157")
        advance until "Нет, ничего такого ты не сказал." timeout 60.0
        assert "Нет, ничего такого ты не сказал."
    testcase d_0197:
        description "chapters/3/script-ch3_2.rpy:517 О, урок окончен. Ну что ж, Луиза… мм?"
        $ qa_reset_state()
        run Jump("ch3_157")
        advance until "О, урок окончен. Ну что ж, Луиза… мм?" timeout 60.0
        assert "О, урок окончен. Ну что ж, Луиза… мм?"
    testcase d_0198:
        description "chapters/3/script-ch3_2.rpy:522 Э? Куда это Луиза делась? И вот так ушла, ос"
        $ qa_reset_state()
        run Jump("ch3_157")
        advance until "А? Куда это Луиза подевалась? Взяла и ушла без меня…" timeout 60.0
        assert "А? Куда это Луиза подевалась? Взяла и ушла без меня…"
    testcase d_0199:
        description "chapters/3/script-ch3_2.rpy:524 И что теперь делать…"
        $ qa_reset_state()
        run Jump("ch3_157")
        advance until "И что теперь делать…" timeout 60.0
        assert "И что теперь делать…"
    testcase d_0200:
        description "chapters/3/script-ch3_3.rpy:19 Всё же, Луиза — могла бы хоть не уходить мол"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Могла бы Луиза хоть слово сказать, прежде чем уйти… А?" timeout 60.0
        assert "Могла бы Луиза хоть слово сказать, прежде чем уйти… А?"
    testcase d_0201:
        description "chapters/3/script-ch3_3.rpy:25 А, вот она. Луиза."
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "А, вот она. Луиза." timeout 60.0
        assert "А, вот она. Луиза."
    testcase d_0202:
        description "chapters/3/script-ch3_3.rpy:31 …А!?"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "…А!?" timeout 60.0
        assert "…А!?"
    testcase d_0203:
        description "chapters/3/script-ch3_3.rpy:37 Эй, Луиза-а!"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Эй, Луиза-а!" timeout 60.0
        assert "Эй, Луиза-а!"
    testcase d_0204:
        description "chapters/3/script-ch3_3.rpy:43 Почему убегаешь!? Тьфу — не заставляй меня г"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Ты чего убегаешь?! Вот ведь… Ещё и бегай за тобой…" timeout 60.0
        assert "Ты чего убегаешь?! Вот ведь… Ещё и бегай за тобой…"
    testcase d_0205:
        description "chapters/3/script-ch3_3.rpy:50 Да что ж такое! Ну зачем ты за мной увязался?!"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Да что ж такое! Ну зачем ты за мной увязался?!" timeout 60.0
        assert "Да что ж такое! Ну зачем ты за мной увязался?!"
    testcase d_0206:
        description "chapters/3/script-ch3_3.rpy:56 Когда от меня убегают, как только увидят — я"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Ты меня увидела и тут же бросилась наутёк! Конечно, я побежал за тобой узнать, в чём дело!" timeout 60.0
        assert "Ты меня увидела и тут же бросилась наутёк! Конечно, я побежал за тобой узнать, в чём дело!"
    testcase d_0207:
        description "chapters/3/script-ch3_3.rpy:59 Я убежала, потому что не хотела, чтобы ты шё"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Я убежала, потому что не хотела, чтобы ты шёл за мной! Ты мой фамильяр, Сайто — сообрази уже!!" timeout 60.0
        assert "Я убежала, потому что не хотела, чтобы ты шёл за мной! Ты мой фамильяр, Сайто — сообрази уже!!"
    testcase d_0208:
        description "chapters/3/script-ch3_3.rpy:65 Так почему же… А, может быть…"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Так почему же… А, может быть…" timeout 60.0
        assert "Так почему же… А, может быть…"
    testcase d_0209:
        description "chapters/3/script-ch3_3.rpy:74 Я что-то натворил? Кажется, я не делал ничег"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Я что-то натворил? Не помню, чтобы я тебя чем-то разозлил… Вроде бы." timeout 60.0
        assert "Я что-то натворил? Не помню, чтобы я тебя чем-то разозлил… Вроде бы."
    testcase d_0210:
        description "chapters/3/script-ch3_3.rpy:77 Мне всё равно что — я говорю, чтобы ты сейча"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Да какая разница! Говорю тебе, не ходи сейчас за мной! Понял?" timeout 60.0
        assert "Да какая разница! Говорю тебе, не ходи сейчас за мной! Понял?"
    testcase d_0211:
        description "chapters/3/script-ch3_3.rpy:86 Ладно, ладно. Я ж понял — не злись так…"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Ладно, ладно. Я ж понял — не злись так…" timeout 60.0
        assert "Ладно, ладно. Я ж понял — не злись так…"
    testcase d_0212:
        description "chapters/3/script-ch3_3.rpy:92 Если пойдёшь за мной… я правда рассержусь, л"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Пойдёшь за мной… я на тебя по-настоящему разозлюсь, Сайто!" timeout 60.0
        assert "Пойдёшь за мной… я на тебя по-настоящему разозлюсь, Сайто!"
    testcase d_0213:
        description "chapters/3/script-ch3_3.rpy:100 Я мешаюсь?"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Я мешаюсь?" timeout 60.0
        assert "Я мешаюсь?"
    testcase d_0214:
        description "chapters/3/script-ch3_3.rpy:106 Д-да не мешаешь ты мне…"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Д-да не мешаешь ты мне…" timeout 60.0
        assert "Д-да не мешаешь ты мне…"
    testcase d_0215:
        description "chapters/3/script-ch3_3.rpy:112 Хорошо, хорошо. И куда ты собираешься?"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Хорошо, хорошо. И куда ты собираешься?" timeout 60.0
        assert "Хорошо, хорошо. И куда ты собираешься?"
    testcase d_0216:
        description "chapters/3/script-ch3_3.rpy:118 Ты ничего не понимаешь! Я сказала не идти — "
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Ты ничего не понимаешь! Я сказала не идти — так что не ходи за мной!" timeout 60.0
        assert "Ты ничего не понимаешь! Я сказала не идти — так что не ходи за мной!"
    testcase d_0217:
        description "chapters/3/script-ch3_3.rpy:129 Собралась в ванну?"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Собралась в ванну?" timeout 60.0
        assert "Собралась в ванну?"
    testcase d_0218:
        description "chapters/3/script-ch3_3.rpy:135 Н-ну да… Сегодня ведь жарко. …Ч-что за взгля"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Н-ну да… Сегодня ведь жарко. …Ч-что за взгляд?" timeout 60.0
        assert "Н-ну да… Сегодня ведь жарко. …Ч-что за взгляд?"
    testcase d_0219:
        description "chapters/3/script-ch3_3.rpy:141 Честно?"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0220:
        description "chapters/3/script-ch3_3.rpy:147 Мне это не важно! В любом случае не ходи за "
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "Да какая разница! Просто не ходи сейчас за мной! Пока!" timeout 60.0
        assert "Да какая разница! Просто не ходи сейчас за мной! Пока!"
    testcase d_0221:
        description "chapters/3/script-ch3_3.rpy:158 Ну и дела… Может, я чем-то обидел Луизу…?"
        $ qa_reset_state()
        run Jump("ch3_1301")
        advance until "Ну и дела… Может, я чем-то обидел Луизу…?" timeout 60.0
        assert "Ну и дела… Может, я чем-то обидел Луизу…?"
    testcase d_0222:
        description "chapters/3/script-ch3_3.rpy:172 Куда это Луиза удрала…"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Куда это Луиза удрала…" timeout 60.0
        assert "Куда это Луиза удрала…"
    testcase d_0223:
        description "chapters/3/script-ch3_3.rpy:175 …А? Это же Сиеста? Похоже, тащит огромную но"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "…А? Это не Сиеста там? Уж больно много всего она тащит…" timeout 60.0
        assert "…А? Это не Сиеста там? Уж больно много всего она тащит…"
    testcase d_0224:
        description "chapters/3/script-ch3_3.rpy:181 Эй, Сиеста-а!"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Эй, Сиеста-а!" timeout 60.0
        assert "Эй, Сиеста-а!"
    testcase d_0225:
        description "chapters/3/script-ch3_3.rpy:188 …!? С-Сайто-сан!!"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "…!? С-Сайто-сан!!" timeout 60.0
        assert "…!? С-Сайто-сан!!"
    testcase d_0226:
        description "chapters/3/script-ch3_3.rpy:194 Тяжело, наверное? Давай помогу?"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Тяжело, наверное? Давай помогу?" timeout 60.0
        assert "Тяжело, наверное? Давай помогу?"
    testcase d_0227:
        description "chapters/3/script-ch3_3.rpy:200 Ну, это, собственно…"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Ну, это, собственно…" timeout 60.0
        assert "Ну, это, собственно…"
    testcase d_0228:
        description "chapters/3/script-ch3_3.rpy:203 Что такое? Не нужно стесняться."
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Что такое? Не нужно стесняться." timeout 60.0
        assert "Что такое? Не нужно стесняться."
    testcase d_0229:
        description "chapters/3/script-ch3_3.rpy:209 Нет, лучше не надо…"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Нет, лучше не надо…" timeout 60.0
        assert "Нет, лучше не надо…"
    testcase d_0230:
        description "chapters/3/script-ch3_3.rpy:212 А? Почему? А, может быть…"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "А? Почему? А, может быть…" timeout 60.0
        assert "А? Почему? А, может быть…"
    testcase d_0231:
        description "chapters/3/script-ch3_3.rpy:221 Там что-то такое, что мне трогать нельзя?"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Там что-то такое, что мне трогать нельзя?" timeout 60.0
        assert "Там что-то такое, что мне трогать нельзя?"
    testcase d_0232:
        description "chapters/3/script-ch3_3.rpy:224 Н-нет, ничего подобного~"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Н-нет, ничего подобного~" timeout 60.0
        assert "Н-нет, ничего подобного~"
    testcase d_0233:
        description "chapters/3/script-ch3_3.rpy:227 Тогда я…"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Тогда я…" timeout 60.0
        assert "Тогда я…"
    testcase d_0234:
        description "chapters/3/script-ch3_3.rpy:235 Н-нет! Сказала же, нельзя! Не на-а-адо!"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Н-нет! Сказала же, нельзя! Не на-а-адо!" timeout 60.0
        assert "Н-нет! Сказала же, нельзя! Не на-а-адо!"
    testcase d_0235:
        description "chapters/3/script-ch3_3.rpy:241 П-подожди, Сиеста… Ч-что такое?"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "П-подожди, Сиеста… Ч-что такое?" timeout 60.0
        assert "П-подожди, Сиеста… Ч-что такое?"
    testcase d_0236:
        description "chapters/3/script-ch3_3.rpy:244 Просто помолчи и поверь мне. Я ведь никогда "
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Прошу вас, пока ни о чём не спрашивайте. Просто доверьтесь мне, Сайто-сан. Обещаю, вы не пожалеете." timeout 60.0
        assert "Прошу вас, пока ни о чём не спрашивайте. Просто доверьтесь мне, Сайто-сан. Обещаю, вы не пожалеете."
    testcase d_0237:
        description "chapters/3/script-ch3_3.rpy:252 Я тебя чем-то обидел?"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Я тебя чем-то обидел?" timeout 60.0
        assert "Я тебя чем-то обидел?"
    testcase d_0238:
        description "chapters/3/script-ch3_3.rpy:258 Н-нет, что вы! Ничуть не обидели!"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Н-нет, что вы! Ничуть не обидели!" timeout 60.0
        assert "Н-нет, что вы! Ничуть не обидели!"
    testcase d_0239:
        description "chapters/3/script-ch3_3.rpy:264 Тогда давай я понесу…"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Тогда давай я понесу…" timeout 60.0
        assert "Тогда давай я понесу…"
    testcase d_0240:
        description "chapters/3/script-ch3_3.rpy:267 В-вот поэтому нельзя! Это же порученная мне "
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Н-ну я же говорю, нельзя! Это мне поручили…" timeout 60.0
        assert "Н-ну я же говорю, нельзя! Это мне поручили…"
    testcase d_0241:
        description "chapters/3/script-ch3_3.rpy:270 Если узнают, что я попросила Сайто-сана помо"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Если узнают, что я позволила вам мне помочь, Сайто-сан, меня отругают." timeout 60.0
        assert "Если узнают, что я позволила вам мне помочь, Сайто-сан, меня отругают."
    testcase d_0242:
        description "chapters/3/script-ch3_3.rpy:273 Т-так вот как…"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Т-так вот как…" timeout 60.0
        assert "Т-так вот как…"
    testcase d_0243:
        description "chapters/3/script-ch3_3.rpy:281 Ты что, тренируешься?"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Ты что, тренируешься?" timeout 60.0
        assert "Ты что, тренируешься?"
    testcase d_0244:
        description "chapters/3/script-ch3_3.rpy:284 Ну, можно сказать… Работа горничной — дело с"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Ну да, в общем-то… Горничной без выносливости никуда, вот я и тренируюсь каждый день…" timeout 60.0
        assert "Ну да, в общем-то… Горничной без выносливости никуда, вот я и тренируюсь каждый день…"
    testcase d_0245:
        description "chapters/3/script-ch3_3.rpy:287 Шутишь, да?"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Шутишь, да?" timeout 60.0
        assert "Шутишь, да?"
    testcase d_0246:
        description "chapters/3/script-ch3_3.rpy:293 Да."
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0247:
        description "chapters/3/script-ch3_3.rpy:296 Не знаю, отчего ты так стесняешься, но я пом"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Не знаю, отчего ты так стесняешься, но я помогу." timeout 60.0
        assert "Не знаю, отчего ты так стесняешься, но я помогу."
    testcase d_0248:
        description "chapters/3/script-ch3_3.rpy:299 Э-это, Сайто-сан. Помощь вовсе не обязательн"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "Э-э, Сайто-сан, спасибо, я сама…" timeout 60.0
        assert "Э-э, Сайто-сан, спасибо, я сама…"
    testcase d_0249:
        description "chapters/3/script-ch3_3.rpy:310 В-в любом случае! С такой ношей я и одна спр"
        $ qa_reset_state()
        run Jump("ch3_1306")
        advance until "В-в общем, уж это я и сама донесу!" timeout 60.0
        assert "В-в общем, уж это я и сама донесу!"
    testcase d_0250:
        description "chapters/3/script-ch3_3.rpy:313 Раз Сиеста так настаивает, я вмешиваться не "
        $ qa_reset_state()
        run Jump("ch3_1306")
        advance until "Ну, раз ты так настаиваешь, Сиеста, не буду вмешиваться…" timeout 60.0
        assert "Ну, раз ты так настаиваешь, Сиеста, не буду вмешиваться…"
    testcase d_0251:
        description "chapters/3/script-ch3_3.rpy:316 Ну что ж, я пойду, Сайто-сан."
        $ qa_reset_state()
        run Jump("ch3_1306")
        advance until "Ну что ж, я пойду, Сайто-сан." timeout 60.0
        assert "Ну что ж, я пойду, Сайто-сан."
    testcase d_0252:
        description "chapters/3/script-ch3_3.rpy:319 А, да…"
        $ qa_reset_state()
        run Jump("ch3_1306")
        advance until "А, да…" timeout 60.0
        assert "А, да…"
    testcase d_0253:
        description "chapters/3/script-ch3_3.rpy:326 Как ни говори, а шаги у неё шатаются… Надеюс"
        $ qa_reset_state()
        run Jump("ch3_1306")
        advance until "Что бы она там ни говорила, а её так и шатает… Она точно справится?" timeout 60.0
        assert "Что бы она там ни говорила, а её так и шатает… Она точно справится?"
    testcase d_0254:
        description "chapters/3/script-ch3_3.rpy:340 И что теперь делать…"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "И что теперь делать…" timeout 60.0
        assert "И что теперь делать…"
    testcase d_0255:
        description "chapters/3/script-ch3_3.rpy:346 Ох, Дорогой. Ты сейчас один?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Ох, Дорогой. Ты сейчас один?" timeout 60.0
        assert "Ох, Дорогой. Ты сейчас один?"
    testcase d_0256:
        description "chapters/3/script-ch3_3.rpy:352 А, Кирхе… Луиза исчезла, как только кончился"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "А, Кирхе… Луиза исчезла, как только кончился урок…" timeout 60.0
        assert "А, Кирхе… Луиза исчезла, как только кончился урок…"
    testcase d_0257:
        description "chapters/3/script-ch3_3.rpy:358 Понятно-понятно. …Значит, мой Дорогой сейчас"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Понятно-понятно. …Значит, мой Дорогой сейчас свободен, да?" timeout 60.0
        assert "Понятно-понятно. …Значит, мой Дорогой сейчас свободен, да?"
    testcase d_0258:
        description "chapters/3/script-ch3_3.rpy:364 Ну, наверное, да."
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Ну, наверное, да." timeout 60.0
        assert "Ну, наверное, да."
    testcase d_0259:
        description "chapters/3/script-ch3_3.rpy:370 Тогда самое время нам с тобой… Мм?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Тогда самое время нам с тобой… Мм?" timeout 60.0
        assert "Тогда самое время нам с тобой… Мм?"
    testcase d_0260:
        description "chapters/3/script-ch3_3.rpy:376 Что такое, Кирхе? Ты чего это вдруг на меня так смотришь…?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Что такое, Кирхе? Ты чего это вдруг на меня так смотришь…?" timeout 60.0
        assert "Что такое, Кирхе? Ты чего это вдруг на меня так смотришь…?"
    testcase d_0261:
        description "chapters/3/script-ch3_3.rpy:382 Постой. Можно я тебе погадаю, Дорогой?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Постой. Можно я тебе погадаю, Дорогой?" timeout 60.0
        assert "Постой. Можно я тебе погадаю, Дорогой?"
    testcase d_0262:
        description "chapters/3/script-ch3_3.rpy:388 Д-да… Я не против…"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Д-да… Я не против…" timeout 60.0
        assert "Д-да… Я не против…"
    testcase d_0263:
        description "chapters/3/script-ch3_3.rpy:390 …"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0264:
        description "chapters/3/script-ch3_3.rpy:396 …Вижу. Сайто, у тебя прямо на лице написано, что тебя ждут неприятности из-за женщин."
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "…Вижу. Сайто, у тебя прямо на лице написано, что тебя ждут неприятности из-за женщин." timeout 60.0
        assert "…Вижу. Сайто, у тебя прямо на лице написано, что тебя ждут неприятности из-за женщин."
    testcase d_0265:
        description "chapters/3/script-ch3_3.rpy:402 Неприятности из-за женщин? Да со мной такого"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Неприятности из-за женщин? Да со мной такого и быть не… Хотя нет, бывает…" timeout 60.0
        assert "Неприятности из-за женщин? Да со мной такого и быть не… Хотя нет, бывает…"
    testcase d_0266:
        description "chapters/3/script-ch3_3.rpy:408 Хм… Похоже, на этот раз всё ещё серьёзнее, ч"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Хм… Похоже, на этот раз всё ещё серьёзнее, чем обычно?" timeout 60.0
        assert "Хм… Похоже, на этот раз всё ещё серьёзнее, чем обычно?"
    testcase d_0267:
        description "chapters/3/script-ch3_3.rpy:414 Что, серьёзно? В каком смысле ещё серьёзнее?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Что, серьёзно? В каком смысле ещё серьёзнее?" timeout 60.0
        assert "Что, серьёзно? В каком смысле ещё серьёзнее?"
    testcase d_0268:
        description "chapters/3/script-ch3_3.rpy:420 Подробностей даже я не знаю. Но на твоём месте я бы поостереглась девушек, с которыми ты общаешься."
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Подробностей даже я не знаю. Но на твоём месте я бы поостереглась девушек, с которыми ты общаешься." timeout 60.0
        assert "Подробностей даже я не знаю. Но на твоём месте я бы поостереглась девушек, с которыми ты общаешься."
    testcase d_0269:
        description "chapters/3/script-ch3_3.rpy:423 Наверняка дело в одной из них. Догадываешься, в ком, Дорогой?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Наверняка дело в одной из них. Догадываешься, в ком, Дорогой?" timeout 60.0
        assert "Наверняка дело в одной из них. Догадываешься, в ком, Дорогой?"
    testcase d_0270:
        description "chapters/3/script-ch3_3.rpy:429 В ком бы это… Дай подумать…"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "В ком бы это… Дай подумать…" timeout 60.0
        assert "В ком бы это… Дай подумать…"
    testcase d_0271:
        description "chapters/3/script-ch3_3.rpy:441 Выходит, всё-таки Луиза?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Выходит, всё-таки Луиза?" timeout 60.0
        assert "Выходит, всё-таки Луиза?"
    testcase d_0272:
        description "chapters/3/script-ch3_3.rpy:447 О, Дорогой, так ты тоже так думаешь?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "О, Дорогой, так ты тоже так думаешь?" timeout 60.0
        assert "О, Дорогой, так ты тоже так думаешь?"
    testcase d_0273:
        description "chapters/3/script-ch3_3.rpy:456 Ну, она же вечно обзывает меня глупым псом и наказывает…"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Ну, она же вечно обзывает меня глупым псом и наказывает…" timeout 60.0
        assert "Ну, она же вечно обзывает меня глупым псом и наказывает…"
    testcase d_0274:
        description "chapters/3/script-ch3_3.rpy:462 Это ж что за наказание она мне придумает, если всё будет ещё хуже…"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Это ж что за наказание она мне придумает, если всё будет ещё хуже…" timeout 60.0
        assert "Это ж что за наказание она мне придумает, если всё будет ещё хуже…"
    testcase d_0275:
        description "chapters/3/script-ch3_3.rpy:468 Бр-р-р… Что-то я начинаю бояться."
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Бр-р-р… Что-то я начинаю бояться." timeout 60.0
        assert "Бр-р-р… Что-то я начинаю бояться."
    testcase d_0276:
        description "chapters/3/script-ch3_3.rpy:479 Может, всё начинается с Сиесты?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Может, всё начинается с Сиесты?" timeout 60.0
        assert "Может, всё начинается с Сиесты?"
    testcase d_0277:
        description "chapters/3/script-ch3_3.rpy:485 Ой, неожиданно… А что с горничной?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Ой, неожиданно… А что с горничной?" timeout 60.0
        assert "Ой, неожиданно… А что с горничной?"
    testcase d_0278:
        description "chapters/3/script-ch3_3.rpy:491 Да нет, Сиеста-то ни в чём не виновата…"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Да нет, Сиеста-то ни в чём не виновата…" timeout 60.0
        assert "Да нет, Сиеста-то ни в чём не виновата…"
    testcase d_0279:
        description "chapters/3/script-ch3_3.rpy:497 Просто когда Луиза и Сиеста в одной комнате,"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Просто когда Луиза и Сиеста в одной комнате, мне почему-то не по себе." timeout 60.0
        assert "Просто когда Луиза и Сиеста в одной комнате, мне почему-то не по себе."
    testcase d_0280:
        description "chapters/3/script-ch3_3.rpy:503 Ещё бы! Тут есть от чего разволноваться… И не по одной причине…"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Ещё бы! Тут есть от чего разволноваться… И не по одной причине…" timeout 60.0
        assert "Ещё бы! Тут есть от чего разволноваться… И не по одной причине…"
    testcase d_0281:
        description "chapters/3/script-ch3_3.rpy:509 А? Ты что-то сказала?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "А? Ты что-то сказала?" timeout 60.0
        assert "А? Ты что-то сказала?"
    testcase d_0282:
        description "chapters/3/script-ch3_3.rpy:515 Мм-мм, ничего."
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Мм-мм, ничего." timeout 60.0
        assert "Мм-мм, ничего."
    testcase d_0283:
        description "chapters/3/script-ch3_3.rpy:526 Может, это ты, Кирхе?"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Может, это ты, Кирхе?" timeout 60.0
        assert "Может, это ты, Кирхе?"
    testcase d_0284:
        description "chapters/3/script-ch3_3.rpy:532 А я-то тут при чём? Дорогой, я ведь и на тебя могу рассердиться!"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "А я-то тут при чём? Дорогой, я ведь и на тебя могу рассердиться!" timeout 60.0
        assert "А я-то тут при чём? Дорогой, я ведь и на тебя могу рассердиться!"
    testcase d_0285:
        description "chapters/3/script-ch3_3.rpy:541 Я шучу, шучу."
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Я шучу, шучу." timeout 60.0
        assert "Я шучу, шучу."
    testcase d_0286:
        description "chapters/3/script-ch3_3.rpy:547 Будешь так шутить, я тебе устрою такие неприятности, что мало не покажется!"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Будешь так шутить, я тебе устрою такие неприятности, что мало не покажется!" timeout 60.0
        assert "Будешь так шутить, я тебе устрою такие неприятности, что мало не покажется!"
    testcase d_0287:
        description "chapters/3/script-ch3_3.rpy:553 Ой, вот этого мне не надо… Наверное."
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "Ой, вот этого мне не надо… Наверное." timeout 60.0
        assert "Ой, вот этого мне не надо… Наверное."
    testcase d_0288:
        description "chapters/3/script-ch3_3.rpy:566 В лю-бом слу-ча-е! Из-за кого бы всё ни началось, будь с девушками поосторожнее, ладно?"
        $ qa_reset_state()
        run Jump("ch3_1311")
        advance until "В лю-бом слу-ча-е! Из-за кого бы всё ни началось, будь с девушками поосторожнее, ладно?" timeout 60.0
        assert "В лю-бом слу-ча-е! Из-за кого бы всё ни началось, будь с девушками поосторожнее, ладно?"
    testcase d_0289:
        description "chapters/3/script-ch3_3.rpy:569 Думаешь, и правда стоит?"
        $ qa_reset_state()
        run Jump("ch3_1311")
        advance until "Думаешь, и правда стоит?" timeout 60.0
        assert "Думаешь, и правда стоит?"
    testcase d_0290:
        description "chapters/3/script-ch3_3.rpy:575 Раз я и без гадания это вижу, дело, похоже, совсем плохо."
        $ qa_reset_state()
        run Jump("ch3_1311")
        advance until "Раз я и без гадания это вижу, дело, похоже, совсем плохо." timeout 60.0
        assert "Раз я и без гадания это вижу, дело, похоже, совсем плохо."
    testcase d_0291:
        description "chapters/3/script-ch3_3.rpy:581 Ага, поберегусь…"
        $ qa_reset_state()
        run Jump("ch3_1311")
        advance until "Ага, поберегусь…" timeout 60.0
        assert "Ага, поберегусь…"
    testcase d_0292:
        description "chapters/3/script-ch3_3.rpy:583 Только вот как мне уберечься?"
        $ qa_reset_state()
        run Jump("ch3_1311")
        advance until "Только вот как мне уберечься?" timeout 60.0
        assert "Только вот как мне уберечься?"
    testcase d_0293:
        description "chapters/3/script-ch3_3.rpy:596 Вышел во двор… А Луизы нигде нет."
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "Вышел во двор… А Луизы нигде нет." timeout 60.0
        assert "Вышел во двор… А Луизы нигде нет."
    testcase d_0294:
        description "chapters/3/script-ch3_3.rpy:599 …А? Это там не Табита случайно?"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "…А? Это там не Табита случайно?" timeout 60.0
        assert "…А? Это там не Табита случайно?"
    testcase d_0295:
        description "chapters/3/script-ch3_3.rpy:604 …"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0296:
        description "chapters/3/script-ch3_3.rpy:613 П-привет…"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "П-привет…" timeout 60.0
        assert "П-привет…"
    testcase d_0297:
        description "chapters/3/script-ch3_3.rpy:615 …"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0298:
        description "chapters/3/script-ch3_3.rpy:620 Ноль реакции… Ладно, сейчас не время трусить."
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "Ноль реакции… Ладно, сейчас не время трусить." timeout 60.0
        assert "Ноль реакции… Ладно, сейчас не время трусить."
    testcase d_0299:
        description "chapters/3/script-ch3_3.rpy:626 Может, подскажешь… Ты тут случайно Луизу не видела?"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "Может, подскажешь… Ты тут случайно Луизу не видела?" timeout 60.0
        assert "Может, подскажешь… Ты тут случайно Луизу не видела?"
    testcase d_0300:
        description "chapters/3/script-ch3_3.rpy:631 …"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0301:
        description "chapters/3/script-ch3_3.rpy:637 Э-э, Табита-сан? Может…"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "Э-э, Табита-сан? Может…" timeout 60.0
        assert "Э-э, Табита-сан? Может…"
    testcase d_0302:
        description "chapters/3/script-ch3_3.rpy:646 Я вам так неприятен?"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "Я вам так неприятен?" timeout 60.0
        assert "Я вам так неприятен?"
    testcase d_0303:
        description "chapters/3/script-ch3_3.rpy:651 …"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0304:
        description "chapters/3/script-ch3_3.rpy:665 Ты правда не видела Луизу?"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "Ты правда не видела Луизу?" timeout 60.0
        assert "Ты правда не видела Луизу?"
    testcase d_0305:
        description "chapters/3/script-ch3_3.rpy:671 …Не видела."
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "…Не видела." timeout 60.0
        assert "…Не видела."
    testcase d_0306:
        description "chapters/3/script-ch3_3.rpy:680 А-а, понятно…"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "А-а, понятно…" timeout 60.0
        assert "А-а, понятно…"
    testcase d_0307:
        description "chapters/3/script-ch3_3.rpy:691 Вы очень заняты чтением?"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "Вы очень заняты чтением?" timeout 60.0
        assert "Вы очень заняты чтением?"
    testcase d_0308:
        description "chapters/3/script-ch3_3.rpy:694 …Очень."
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "…Очень." timeout 60.0
        assert "…Очень."
    testcase d_0309:
        description "chapters/3/script-ch3_3.rpy:700 Понятно. Простите, что помешал."
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "Понятно. Простите, что помешал." timeout 60.0
        assert "Понятно. Простите, что помешал."
    testcase d_0310:
        description "chapters/3/script-ch3_3.rpy:713 Ладно, не буду мешать тебе читать — я пойду."
        $ qa_reset_state()
        run Jump("ch3_1316")
        advance until "Ладно, не буду мешать тебе читать — я пойду." timeout 60.0
        assert "Ладно, не буду мешать тебе читать — я пойду."
    testcase d_0311:
        description "chapters/3/script-ch3_3.rpy:716 …Луиза сюда не приходила."
        $ qa_reset_state()
        run Jump("ch3_1316")
        advance until "…Луиза сюда не приходила." timeout 60.0
        assert "…Луиза сюда не приходила."
    testcase d_0312:
        description "chapters/3/script-ch3_3.rpy:722 Н-не приходила? Спасибо, что сказала."
        $ qa_reset_state()
        run Jump("ch3_1316")
        advance until "Н-не приходила? Спасибо, что сказала." timeout 60.0
        assert "Н-не приходила? Спасибо, что сказала."
    testcase d_0313:
        description "chapters/3/script-ch3_3.rpy:727 Табита, похоже, не в духе… Я её чем-то задел?"
        $ qa_reset_state()
        run Jump("ch3_1316")
        advance until "Табита, похоже, не в духе… Я её чем-то задел?" timeout 60.0
        assert "Табита, похоже, не в духе… Я её чем-то задел?"
    testcase d_0314:
        description "chapters/3/script-ch3_3.rpy:741 Может, она сюда вернулась… Нет, как я и думал."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Может, она сюда вернулась… Нет, как я и думал." timeout 60.0
        assert "Может, она сюда вернулась… Нет, как я и думал."
    testcase d_0315:
        description "chapters/3/script-ch3_3.rpy:747 А, Хирага-кун!"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "А, Хирага-кун!" timeout 60.0
        assert "А, Хирага-кун!"
    testcase d_0316:
        description "chapters/3/script-ch3_3.rpy:756 Прости, Харуна. Я тебя, кажется, разбудил."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Прости, Харуна. Я тебя, кажется, разбудил." timeout 60.0
        assert "Прости, Харуна. Я тебя, кажется, разбудил."
    testcase d_0317:
        description "chapters/3/script-ch3_3.rpy:762 Нет, я не спала. Как раз думала, что мне уже, наверное, можно встать."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Нет, я не спала. Как раз думала, что мне уже, наверное, можно встать." timeout 60.0
        assert "Нет, я не спала. Как раз думала, что мне уже, наверное, можно встать."
    testcase d_0318:
        description "chapters/3/script-ch3_3.rpy:768 Нельзя. Пока не поправишься, лежи в постели."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Нельзя. Пока не поправишься, лежи в постели." timeout 60.0
        assert "Нельзя. Пока не поправишься, лежи в постели."
    testcase d_0319:
        description "chapters/3/script-ch3_3.rpy:780 Здесь ведь не получится просто сходить к вра"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Здесь ведь не получится просто сходить к врачу, выпить лекарство — и всё, ты здоров." timeout 60.0
        assert "Здесь ведь не получится просто сходить к врачу, выпить лекарство — и всё, ты здоров."
    testcase d_0320:
        description "chapters/3/script-ch3_3.rpy:789 Меня как-то раз на дуэли здорово ранили."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Меня как-то раз на дуэли здорово ранили." timeout 60.0
        assert "Меня как-то раз на дуэли здорово ранили."
    testcase d_0321:
        description "chapters/3/script-ch3_3.rpy:795 Ой, Хирага-кун, ты дерёшься на дуэлях? Вот уж не ожидала…"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Ой, Хирага-кун, ты дерёшься на дуэлях? Вот уж не ожидала…" timeout 60.0
        assert "Ой, Хирага-кун, ты дерёшься на дуэлях? Вот уж не ожидала…"
    testcase d_0322:
        description "chapters/3/script-ch3_3.rpy:801 Не буду называть соперника, пощажу его самолюбие. Я-то выиграл, но досталось мне здорово."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Не буду называть соперника, пощажу его самолюбие. Я-то выиграл, но досталось мне здорово." timeout 60.0
        assert "Не буду называть соперника, пощажу его самолюбие. Я-то выиграл, но досталось мне здорово."
    testcase d_0323:
        description "chapters/3/script-ch3_3.rpy:804 Луизе тогда пришлось купить особое снадобье для исцеляющего заклинания. Сколько же я ей хлопот доставил!"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Луизе тогда пришлось купить особое снадобье для исцеляющего заклинания. Сколько же я ей хлопот доставил!" timeout 60.0
        assert "Луизе тогда пришлось купить особое снадобье для исцеляющего заклинания. Сколько же я ей хлопот доставил!"
    testcase d_0324:
        description "chapters/3/script-ch3_3.rpy:810 А стоило это снадобье, говорят, целое состояние…"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "А стоило это снадобье, говорят, целое состояние…" timeout 60.0
        assert "А стоило это снадобье, говорят, целое состояние…"
    testcase d_0325:
        description "chapters/3/script-ch3_3.rpy:812 …"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0326:
        description "chapters/3/script-ch3_3.rpy:818 А? Что такое, Харуна?"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "А? Что такое, Харуна?" timeout 60.0
        assert "А? Что такое, Харуна?"
    testcase d_0327:
        description "chapters/3/script-ch3_3.rpy:821 …Да нет, ничего. Ничего, просто…"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "…Да нет, ничего. Ничего, просто…" timeout 60.0
        assert "…Да нет, ничего. Ничего, просто…"
    testcase d_0328:
        description "chapters/3/script-ch3_3.rpy:827 Может быть… Ты хочешь мне что-то сказать?"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Может быть… Ты хочешь мне что-то сказать?" timeout 60.0
        assert "Может быть… Ты хочешь мне что-то сказать?"
    testcase d_0329:
        description "chapters/3/script-ch3_3.rpy:830 …Нет."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "…Нет." timeout 60.0
        assert "…Нет."
    testcase d_0330:
        description "chapters/3/script-ch3_3.rpy:832 Видно же, что она хочет что-то сказать… Как "
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Видно же, что она хочет что-то сказать… Как бы мне её разговорить?" timeout 60.0
        assert "Видно же, что она хочет что-то сказать… Как бы мне её разговорить?"
    testcase d_0331:
        description "chapters/3/script-ch3_3.rpy:838 Слушай, Харуна…"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Слушай, Харуна…" timeout 60.0
        assert "Слушай, Харуна…"
    testcase d_0332:
        description "chapters/3/script-ch3_3.rpy:849 Не стесняйся меня."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Не стесняйся меня." timeout 60.0
        assert "Не стесняйся меня."
    testcase d_0333:
        description "chapters/3/script-ch3_3.rpy:854 …"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0334:
        description "chapters/3/script-ch3_3.rpy:860 Мы же с тобой из одного мира."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Мы же с тобой из одного мира." timeout 60.0
        assert "Мы же с тобой из одного мира."
    testcase d_0335:
        description "chapters/3/script-ch3_3.rpy:865 …"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0336:
        description "chapters/3/script-ch3_3.rpy:875 Тебе сейчас надо как следует отдохнуть."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Тебе сейчас надо как следует отдохнуть." timeout 60.0
        assert "Тебе сейчас надо как следует отдохнуть."
    testcase d_0337:
        description "chapters/3/script-ch3_3.rpy:877 …"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0338:
        description "chapters/3/script-ch3_3.rpy:880 Здесь даже с такой болезнью справиться нелегко. В этом мире нет ничего дороже здоровья."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Здесь даже с такой болезнью справиться нелегко. В этом мире нет ничего дороже здоровья." timeout 60.0
        assert "Здесь даже с такой болезнью справиться нелегко. В этом мире нет ничего дороже здоровья."
    testcase d_0339:
        description "chapters/3/script-ch3_3.rpy:882 …"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0340:
        description "chapters/3/script-ch3_3.rpy:892 Если есть что сказать — говори."
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Если есть что сказать — говори." timeout 60.0
        assert "Если есть что сказать — говори."
    testcase d_0341:
        description "chapters/3/script-ch3_3.rpy:894 …"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0342:
        description "chapters/3/script-ch3_3.rpy:903 Когда всё держишь в себе, только лишний раз нервничаешь. А это вредно для здоровья, знаешь?"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "Когда всё держишь в себе, только лишний раз нервничаешь. А это вредно для здоровья, знаешь?" timeout 60.0
        assert "Когда всё держишь в себе, только лишний раз нервничаешь. А это вредно для здоровья, знаешь?"
    testcase d_0343:
        description "chapters/3/script-ch3_3.rpy:905 …"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0344:
        description "chapters/3/script-ch3_3.rpy:918 Я спать…"
        $ qa_reset_state()
        run Jump("ch3_1321")
        advance until "Я спать…" timeout 60.0
        assert "Я спать…"
    testcase d_0345:
        description "chapters/3/script-ch3_3.rpy:921 …А, ну ладно. Тогда до встречи."
        $ qa_reset_state()
        run Jump("ch3_1321")
        advance until "…А, ну ладно. Тогда до встречи." timeout 60.0
        assert "…А, ну ладно. Тогда до встречи."
    testcase d_0346:
        description "chapters/3/script-ch3_4.rpy:15 Харуна-сан, можно к вам?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Харуна-сан, можно к вам?" timeout 60.0
        assert "Харуна-сан, можно к вам?"
    testcase d_0347:
        description "chapters/3/script-ch3_4.rpy:22 Сиеста-сан… Что это вы принесли…?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Сиеста-сан… Что это вы принесли…?" timeout 60.0
        assert "Сиеста-сан… Что это вы принесли…?"
    testcase d_0348:
        description "chapters/3/script-ch3_4.rpy:25 Как ваше самочувствие?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Как ваше самочувствие?" timeout 60.0
        assert "Как ваше самочувствие?"
    testcase d_0349:
        description "chapters/3/script-ch3_4.rpy:28 Да вот, держусь пока…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Да вот, держусь пока…" timeout 60.0
        assert "Да вот, держусь пока…"
    testcase d_0350:
        description "chapters/3/script-ch3_4.rpy:31 …Но цвет лица у вас всё ещё не очень. Может,"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "…Но вы всё ещё бледная. Может, простудились?" timeout 60.0
        assert "…Но вы всё ещё бледная. Может, простудились?"
    testcase d_0351:
        description "chapters/3/script-ch3_4.rpy:34 Наверное… что-то вроде того?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Наверное… что-то вроде того?" timeout 60.0
        assert "Наверное… что-то вроде того?"
    testcase d_0352:
        description "chapters/3/script-ch3_4.rpy:37 …"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0353:
        description "chapters/3/script-ch3_4.rpy:40 …"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0354:
        description "chapters/3/script-ch3_4.rpy:43 Я тут для вас много чего приготовила, Харуна-сан."
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Я тут для вас много чего приготовила, Харуна-сан." timeout 60.0
        assert "Я тут для вас много чего приготовила, Харуна-сан."
    testcase d_0355:
        description "chapters/3/script-ch3_4.rpy:46 Э…?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Э…?" timeout 60.0
        assert "Э…?"
    testcase d_0356:
        description "chapters/3/script-ch3_4.rpy:52 Сначала укрою Харуна-сан этим плотным одеяло"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Для начала я укрою вас вот этим толстым одеялом, Харуна-сан." timeout 60.0
        assert "Для начала я укрою вас вот этим толстым одеялом, Харуна-сан."
    testcase d_0357:
        description "chapters/3/script-ch3_4.rpy:58 Ой, но если вы меня укроете…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ой, но если вы меня укроете…" timeout 60.0
        assert "Ой, но если вы меня укроете…"
    testcase d_0358:
        description "chapters/3/script-ch3_4.rpy:64 Говорят, при простуде лучше пропотеть. Это и"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Говорят, при простуде полезно пропотеть. Я же для вашего блага." timeout 60.0
        assert "Говорят, при простуде полезно пропотеть. Я же для вашего блага."
    testcase d_0359:
        description "chapters/3/script-ch3_4.rpy:67 А-ага. Ка-как раз нормально, ну, так мне каж"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "А, ну да. Те-теперь мне в самый раз… кажется." timeout 60.0
        assert "А, ну да. Те-теперь мне в самый раз… кажется."
    testcase d_0360:
        description "chapters/3/script-ch3_4.rpy:70 Как хорошо! Я хотела вас согреть и приготови"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Как хорошо! Я хотела вас согреть и приготовила очень горячее блюдо!" timeout 60.0
        assert "Как хорошо! Я хотела вас согреть и приготовила очень горячее блюдо!"
    testcase d_0361:
        description "chapters/3/script-ch3_4.rpy:73 Ну, у меня сейчас нет аппетита…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ну, у меня сейчас нет аппетита…" timeout 60.0
        assert "Ну, у меня сейчас нет аппетита…"
    testcase d_0362:
        description "chapters/3/script-ch3_4.rpy:78 Так нельзя, Харуна-сан. Как раз при простуде"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Так нельзя, Харуна-сан. При простуде особенно важно хорошо питаться." timeout 60.0
        assert "Так нельзя, Харуна-сан. При простуде особенно важно хорошо питаться."
    testcase d_0363:
        description "chapters/3/script-ch3_4.rpy:83 Простуда не пройдёт, пока как следует не под"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Пока вы как следует не подкрепитесь, простуда так и не пройдёт." timeout 60.0
        assert "Пока вы как следует не подкрепитесь, простуда так и не пройдёт."
    testcase d_0364:
        description "chapters/3/script-ch3_4.rpy:86 Уж не хочешь ли ты во что бы то ни стало зас"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Вы что… во что бы то ни стало хотите заставить меня это съесть?" timeout 60.0
        assert "Вы что… во что бы то ни стало хотите заставить меня это съесть?"
    testcase d_0365:
        description "chapters/3/script-ch3_4.rpy:89 Во что бы то ни стало — да как жестоко. Я пр"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Заставить? Ну что вы… Я так старалась, когда готовила для вас, Харуна-сан. Мне очень хотелось, чтобы вы попробовали." timeout 60.0
        assert "Заставить? Ну что вы… Я так старалась, когда готовила для вас, Харуна-сан. Мне очень хотелось, чтобы вы попробовали."
    testcase d_0366:
        description "chapters/3/script-ch3_4.rpy:94 Если бы болезнь уже прошла, может, есть и не"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Хотя, если вы уже поправились, можно, пожалуй, и не есть…" timeout 60.0
        assert "Хотя, если вы уже поправились, можно, пожалуй, и не есть…"
    testcase d_0367:
        description "chapters/3/script-ch3_4.rpy:97 …"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0368:
        description "chapters/3/script-ch3_4.rpy:102 Она пытается вырвать у меня признание, что я"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Так вот она чего добивается… Хочет, чтобы я призналась, что вовсе не больна…" timeout 60.0
        assert "Так вот она чего добивается… Хочет, чтобы я призналась, что вовсе не больна…"
    testcase d_0369:
        description "chapters/3/script-ch3_4.rpy:105 Ей не нравится, что за мной ухаживает Хирага"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ей наверняка не нравится, что за мной ухаживает Хирага-кун… Но я тоже не собираюсь уступать…" timeout 60.0
        assert "Ей наверняка не нравится, что за мной ухаживает Хирага-кун… Но я тоже не собираюсь уступать…"
    testcase d_0370:
        description "chapters/3/script-ch3_4.rpy:108 …Я не сдамся."
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "…Я не сдамся." timeout 60.0
        assert "…Я не сдамся."
    testcase d_0371:
        description "chapters/3/script-ch3_4.rpy:111 А? Вы что-то сказали?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "А? Вы что-то сказали?" timeout 60.0
        assert "А? Вы что-то сказали?"
    testcase d_0372:
        description "chapters/3/script-ch3_4.rpy:114 Не-ет, ничего…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Не-ет, ничего…" timeout 60.0
        assert "Не-ет, ничего…"
    testcase d_0373:
        description "chapters/3/script-ch3_4.rpy:117 Ну-с, всё готово."
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ну-с, всё готово." timeout 60.0
        assert "Ну-с, всё готово."
    testcase d_0374:
        description "chapters/3/script-ch3_4.rpy:120 Ой, какое горячее… Да оно же чуть ли не кипит."
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ой, какое горячее… Да оно же чуть ли не кипит." timeout 60.0
        assert "Ой, какое горячее… Да оно же чуть ли не кипит."
    testcase d_0375:
        description "chapters/3/script-ch3_4.rpy:123 Но всё же это, пожалуй, слишком горячо, чтоб"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Боюсь, такое горячее я не смогу съесть…" timeout 60.0
        assert "Боюсь, такое горячее я не смогу съесть…"
    testcase d_0376:
        description "chapters/3/script-ch3_4.rpy:126 Нет-нет, больному нужно съесть хотя бы столь"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Нет-нет, когда болеешь, надо есть именно такое горячее…" timeout 60.0
        assert "Нет-нет, когда болеешь, надо есть именно такое горячее…"
    testcase d_0377:
        description "chapters/3/script-ch3_4.rpy:131 Ах да, я ещё заготовила дрова — позже разожг"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ах да, я ещё и дров принесла. Потом разожгу камин." timeout 60.0
        assert "Ах да, я ещё и дров принесла. Потом разожгу камин."
    testcase d_0378:
        description "chapters/3/script-ch3_4.rpy:134 Э…!!"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Э…!!" timeout 60.0
        assert "Э…!!"
    testcase d_0379:
        description "chapters/3/script-ch3_4.rpy:139 Хи-хи… Хи-хи-хи…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Хи-хи… Хи-хи-хи…" timeout 60.0
        assert "Хи-хи… Хи-хи-хи…"
    testcase d_0380:
        description "chapters/3/script-ch3_4.rpy:142 Хе-хе… Хе-хе-хе…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Хе-хе… Хе-хе-хе…" timeout 60.0
        assert "Хе-хе… Хе-хе-хе…"
    testcase d_0381:
        description "chapters/3/script-ch3_4.rpy:153 Ну и куда запропастилась Луиза…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ну и куда запропастилась Луиза…" timeout 60.0
        assert "Ну и куда запропастилась Луиза…"
    testcase d_0382:
        description "chapters/3/script-ch3_4.rpy:160 Ух ты! Ч-что за…?!"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ух ты! Ч-что за…?!" timeout 60.0
        assert "Ух ты! Ч-что за…?!"
    testcase d_0383:
        description "chapters/3/script-ch3_4.rpy:163 Да что тут за пекло такое?!"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Да что тут за пекло такое?!" timeout 60.0
        assert "Да что тут за пекло такое?!"
    testcase d_0384:
        description "chapters/3/script-ch3_4.rpy:169 Хи-хи-хи… Хи-хи-хи-хи…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Хи-хи-хи… Хи-хи-хи-хи…" timeout 60.0
        assert "Хи-хи-хи… Хи-хи-хи-хи…"
    testcase d_0385:
        description "chapters/3/script-ch3_4.rpy:172 Хе-хе-хе… Хе-хе-хе-хе…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Хе-хе-хе… Хе-хе-хе-хе…" timeout 60.0
        assert "Хе-хе-хе… Хе-хе-хе-хе…"
    testcase d_0386:
        description "chapters/3/script-ch3_4.rpy:177 Ч-что вы делаете? Ещё и улыбаетесь друг друг"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "В-вы чего это в такую жару сидите и улыбаетесь друг другу?" timeout 60.0
        assert "В-вы чего это в такую жару сидите и улыбаетесь друг другу?"
    testcase d_0387:
        description "chapters/3/script-ch3_4.rpy:182 Н-ну…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Н-ну…" timeout 60.0
        assert "Н-ну…"
    testcase d_0388:
        description "chapters/3/script-ch3_4.rpy:191 Ты в порядке, Харуна?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ты в порядке, Харуна?" timeout 60.0
        assert "Ты в порядке, Харуна?"
    testcase d_0389:
        description "chapters/3/script-ch3_4.rpy:196 А, Хирага-кун… Со мной всё в порядке…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "А, Хирага-кун… Со мной всё в порядке…" timeout 60.0
        assert "А, Хирага-кун… Со мной всё в порядке…"
    testcase d_0390:
        description "chapters/3/script-ch3_4.rpy:203 Да нет, нет — что ты говоришь? Это совсем не"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Да ты что! По тебе совсем не скажешь, что всё в порядке!" timeout 60.0
        assert "Да ты что! По тебе совсем не скажешь, что всё в порядке!"
    testcase d_0391:
        description "chapters/3/script-ch3_4.rpy:208 Ты вся в поту — сколько на тебе одеял?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ты вся в поту — сколько на тебе одеял?" timeout 60.0
        assert "Ты вся в поту — сколько на тебе одеял?"
    testcase d_0392:
        description "chapters/3/script-ch3_4.rpy:213 Э-это…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Э-это…" timeout 60.0
        assert "Э-это…"
    testcase d_0393:
        description "chapters/3/script-ch3_4.rpy:218 Что «это»?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Что «это»?" timeout 60.0
        assert "Что «это»?"
    testcase d_0394:
        description "chapters/3/script-ch3_4.rpy:223 Ничего…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ничего…" timeout 60.0
        assert "Ничего…"
    testcase d_0395:
        description "chapters/3/script-ch3_4.rpy:228 Вот о чём я — в такой ситуации «ничего» не б"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ну как это «ничего»? Ты на себя посмотри!" timeout 60.0
        assert "Ну как это «ничего»? Ты на себя посмотри!"
    testcase d_0396:
        description "chapters/3/script-ch3_4.rpy:237 Сиеста, ты в порядке?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Сиеста, ты в порядке?" timeout 60.0
        assert "Сиеста, ты в порядке?"
    testcase d_0397:
        description "chapters/3/script-ch3_4.rpy:242 Ой, Сайто-сан… Хи-хи-хи…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ой, Сайто-сан… Хи-хи-хи…" timeout 60.0
        assert "Ой, Сайто-сан… Хи-хи-хи…"
    testcase d_0398:
        description "chapters/3/script-ch3_4.rpy:249 Да при чём тут Сайто-сан? Я про тебя спрашиваю."
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Да при чём тут Сайто-сан? Я про тебя спрашиваю." timeout 60.0
        assert "Да при чём тут Сайто-сан? Я про тебя спрашиваю."
    testcase d_0399:
        description "chapters/3/script-ch3_4.rpy:254 Да-а. Всё хорошо-о."
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Да-а. Всё хорошо-о." timeout 60.0
        assert "Да-а. Всё хорошо-о."
    testcase d_0400:
        description "chapters/3/script-ch3_4.rpy:259 Совсем не выглядишь хорошо… Скажи лучше, что"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Что-то по тебе не скажешь… Вы тут вообще чем вдвоём занимаетесь?" timeout 60.0
        assert "Что-то по тебе не скажешь… Вы тут вообще чем вдвоём занимаетесь?"
    testcase d_0401:
        description "chapters/3/script-ch3_4.rpy:264 А, ну, это… Я просто немного прогревала комн"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Н-ну, понимаете… Я хотела немного согреть комнату, и вот…" timeout 60.0
        assert "Н-ну, понимаете… Я хотела немного согреть комнату, и вот…"
    testcase d_0402:
        description "chapters/3/script-ch3_4.rpy:269 Согреть комнату? Зачем?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Согреть комнату? Зачем?" timeout 60.0
        assert "Согреть комнату? Зачем?"
    testcase d_0403:
        description "chapters/3/script-ch3_4.rpy:272 Ну, это… как бы вам сказать…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ну, это… как бы вам сказать…" timeout 60.0
        assert "Ну, это… как бы вам сказать…"
    testcase d_0404:
        description "chapters/3/script-ch3_4.rpy:277 Как бы сказать?"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Как бы сказать?" timeout 60.0
        assert "Как бы сказать?"
    testcase d_0405:
        description "chapters/3/script-ch3_4.rpy:280 Хи-хи-хи-хи…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Хи-хи-хи-хи…" timeout 60.0
        assert "Хи-хи-хи-хи…"
    testcase d_0406:
        description "chapters/3/script-ch3_4.rpy:285 Ну вот, опять хихикаешь…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ну вот, опять хихикаешь…" timeout 60.0
        assert "Ну вот, опять хихикаешь…"
    testcase d_0407:
        description "chapters/3/script-ch3_4.rpy:294 …А Луиза?!"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "…А Луиза?!" timeout 60.0
        assert "…А Луиза?!"
    testcase d_0408:
        description "chapters/3/script-ch3_4.rpy:300 Если вы о мадемуазель Вальер, то её здесь нет."
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Если вы о мадемуазель Вальер, то её здесь нет." timeout 60.0
        assert "Если вы о мадемуазель Вальер, то её здесь нет."
    testcase d_0409:
        description "chapters/3/script-ch3_4.rpy:303 Да, нас только двое…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Да, нас только двое…" timeout 60.0
        assert "Да, нас только двое…"
    testcase d_0410:
        description "chapters/3/script-ch3_4.rpy:308 Понятно… И что вы делаете вдвоём? Комната ра"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Ясно… И чем это вы тут вдвоём занимаетесь? Зачем такую жару устроили?" timeout 60.0
        assert "Ясно… И чем это вы тут вдвоём занимаетесь? Зачем такую жару устроили?"
    testcase d_0411:
        description "chapters/3/script-ch3_4.rpy:313 …"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0412:
        description "chapters/3/script-ch3_4.rpy:316 …"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0413:
        description "chapters/3/script-ch3_4.rpy:321 Хи-хи-хи… Хи-хи-хи-хи…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Хи-хи-хи… Хи-хи-хи-хи…" timeout 60.0
        assert "Хи-хи-хи… Хи-хи-хи-хи…"
    testcase d_0414:
        description "chapters/3/script-ch3_4.rpy:326 Хе-хе-хе… Хе-хе-хе-хе…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Хе-хе-хе… Хе-хе-хе-хе…" timeout 60.0
        assert "Хе-хе-хе… Хе-хе-хе-хе…"
    testcase d_0415:
        description "chapters/3/script-ch3_4.rpy:331 Я уже ничего не понимаю…"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "Я уже ничего не понимаю…" timeout 60.0
        assert "Я уже ничего не понимаю…"
    testcase d_0416:
        description "chapters/3/script-ch3_4.rpy:340 Что вообще здесь происходит?"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Что вообще здесь происходит?" timeout 60.0
        assert "Что вообще здесь происходит?"
    testcase d_0417:
        description "chapters/3/script-ch3_4.rpy:345 Ух, а тут и правда жарко… Ой, Сайто…"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Ух, а тут и правда жарко… Ой, Сайто…" timeout 60.0
        assert "Ух, а тут и правда жарко… Ой, Сайто…"
    testcase d_0418:
        description "chapters/3/script-ch3_4.rpy:350 Эй, Луиза. Ты же видела моё лицо — я посмотр"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Эй, Луиза. Ты ведь как меня увидела, у тебя прямо на лице было написано «Ой, попалась!», да?" timeout 60.0
        assert "Эй, Луиза. Ты ведь как меня увидела, у тебя прямо на лице было написано «Ой, попалась!», да?"
    testcase d_0419:
        description "chapters/3/script-ch3_4.rpy:355 А? О чём ты?"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "А? О чём ты?" timeout 60.0
        assert "А? О чём ты?"
    testcase d_0420:
        description "chapters/3/script-ch3_4.rpy:360 Ты как-то не слишком удивлена, как тут жарко"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "И жара в комнате тебя, я смотрю, не особо удивляет." timeout 60.0
        assert "И жара в комнате тебя, я смотрю, не особо удивляет."
    testcase d_0421:
        description "chapters/3/script-ch3_4.rpy:365 М-может, тебе показалось?"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "М-может, тебе показалось?" timeout 60.0
        assert "М-может, тебе показалось?"
    testcase d_0422:
        description "chapters/3/script-ch3_4.rpy:370 И вообще, у тебя самой комната в таком состо"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Это же твоя комната! Могла бы хоть немного удивиться, что тут такое творится…" timeout 60.0
        assert "Это же твоя комната! Могла бы хоть немного удивиться, что тут такое творится…"
    testcase d_0423:
        description "chapters/3/script-ch3_4.rpy:375 …Ва-а, Сиеста, ты в порядке-? Как так вышло-"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "…Ой-ой-ой! Сиеста, ты в поря-а-адке? Да ка-а-ак же так вышло?!" timeout 60.0
        assert "…Ой-ой-ой! Сиеста, ты в поря-а-адке? Да ка-а-ак же так вышло?!"
    testcase d_0424:
        description "chapters/3/script-ch3_4.rpy:379 Ну и притворщица…"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Ну и притворщица…" timeout 60.0
        assert "Ну и притворщица…"
    testcase d_0425:
        description "chapters/3/script-ch3_4.rpy:384 М-мадемуазель Вальер… Я больше не могу."
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "М-мадемуазель Вальер… Я больше не могу." timeout 60.0
        assert "М-мадемуазель Вальер… Я больше не могу."
    testcase d_0426:
        description "chapters/3/script-ch3_4.rpy:389 П-подожди, Сиеста!?"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "П-подожди, Сиеста!?" timeout 60.0
        assert "П-подожди, Сиеста!?"
    testcase d_0427:
        description "chapters/3/script-ch3_4.rpy:392 А дальше уж вы… сами… Ах!"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "А дальше уж вы… сами… Ах!" timeout 60.0
        assert "А дальше уж вы… сами… Ах!"
    testcase d_0428:
        description "chapters/3/script-ch3_4.rpy:400 Ой! Сиеста?!"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Ой! Сиеста?!" timeout 60.0
        assert "Ой! Сиеста?!"
    testcase d_0429:
        description "chapters/3/script-ch3_4.rpy:405 Приди в себя, Сиеста! Сиеста, ты слышишь?!"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Приди в себя, Сиеста! Сиеста, ты слышишь?!" timeout 60.0
        assert "Приди в себя, Сиеста! Сиеста, ты слышишь?!"
    testcase d_0430:
        description "chapters/3/script-ch3_4.rpy:412 ………………"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "………………" timeout 60.0
        assert "………………"
    testcase d_0431:
        description "chapters/3/script-ch3_4.rpy:419 П-простите. Я правда потеряла сознание…"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "П-простите. Я правда потеряла сознание…" timeout 60.0
        assert "П-простите. Я правда потеряла сознание…"
    testcase d_0432:
        description "chapters/3/script-ch3_4.rpy:424 А, всё в порядке. Ну и слава богам…"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "А, всё в порядке. Ну и слава богам…" timeout 60.0
        assert "А, всё в порядке. Ну и слава богам…"
    testcase d_0433:
        description "chapters/3/script-ch3_4.rpy:429 Луиза…"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Луиза…" timeout 60.0
        assert "Луиза…"
    testcase d_0434:
        description "chapters/3/script-ch3_4.rpy:434 Ч-что…"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Ч-что…" timeout 60.0
        assert "Ч-что…"
    testcase d_0435:
        description "chapters/3/script-ch3_4.rpy:437 И ты, Сиеста…"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "И ты, Сиеста…" timeout 60.0
        assert "И ты, Сиеста…"
    testcase d_0436:
        description "chapters/3/script-ch3_4.rpy:442 Д-да!"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Д-да!" timeout 60.0
        assert "Д-да!"
    testcase d_0437:
        description "chapters/3/script-ch3_4.rpy:445 Что вы тут вдвоём натворили?"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Что вы тут вдвоём натворили?" timeout 60.0
        assert "Что вы тут вдвоём натворили?"
    testcase d_0438:
        description "chapters/3/script-ch3_4.rpy:450 Я ничего не…"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Я ничего не…" timeout 60.0
        assert "Я ничего не…"
    testcase d_0439:
        description "chapters/3/script-ch3_4.rpy:453 Как это «ничего»! Сиеста с тобой нагрели ком"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Как это «ничего»?! Вы с Сиестой тут настоящую баню устроили! Вы вообще о чём думали?!" timeout 60.0
        assert "Как это «ничего»?! Вы с Сиестой тут настоящую баню устроили! Вы вообще о чём думали?!"
    testcase d_0440:
        description "chapters/3/script-ch3_4.rpy:458 Харуна ведь больна! Даже если бы не она — от"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Харуна же больна! Да от такого и здоровый свалится!" timeout 60.0
        assert "Харуна же больна! Да от такого и здоровый свалится!"
    testcase d_0441:
        description "chapters/3/script-ch3_4.rpy:460 Но кто тут устроил весь этот сыр-бор?"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "Но кто тут устроил весь этот сыр-бор?" timeout 60.0
        assert "Но кто тут устроил весь этот сыр-бор?"
    testcase d_0442:
        description "chapters/3/script-ch3_5.rpy:20 Это же Луиза затеяла, да?"
        $ qa_reset_state()
        run Jump("ch3_5_169")
        advance until "Это же Луиза затеяла, да?" timeout 60.0
        assert "Это же Луиза затеяла, да?"
    testcase d_0443:
        description "chapters/3/script-ch3_5.rpy:25 …"
        $ qa_reset_state()
        run Jump("ch3_5_169")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0444:
        description "chapters/3/script-ch3_5.rpy:28 Почему молчишь? Значит, я прав?"
        $ qa_reset_state()
        run Jump("ch3_5_169")
        advance until "Почему молчишь? Значит, я прав?" timeout 60.0
        assert "Почему молчишь? Значит, я прав?"
    testcase d_0445:
        description "chapters/3/script-ch3_5.rpy:33 …"
        $ qa_reset_state()
        run Jump("ch3_5_169")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0446:
        description "chapters/3/script-ch3_5.rpy:41 Н-нет, это не так, Сайто-сан! Это я всё зате"
        $ qa_reset_state()
        run Jump("ch3_5_169")
        advance until "Н-нет, Сайто-сан! Это я всё затеяла…" timeout 60.0
        assert "Н-нет, Сайто-сан! Это я всё затеяла…"
    testcase d_0447:
        description "chapters/3/script-ch3_5.rpy:44 Прости, Сиеста, но можешь помолчать?"
        $ qa_reset_state()
        run Jump("ch3_5_169")
        advance until "Прости, Сиеста, но можешь помолчать?" timeout 60.0
        assert "Прости, Сиеста, но можешь помолчать?"
    testcase d_0448:
        description "chapters/3/script-ch3_5.rpy:57 Сиеста, это на тебя совсем не похоже."
        $ qa_reset_state()
        run Jump("ch3_5_170")
        advance until "Сиеста, это на тебя совсем не похоже." timeout 60.0
        assert "Сиеста, это на тебя совсем не похоже."
    testcase d_0449:
        description "chapters/3/script-ch3_5.rpy:62 Простите…"
        $ qa_reset_state()
        run Jump("ch3_5_170")
        advance until "Простите…" timeout 60.0
        assert "Простите…"
    testcase d_0450:
        description "chapters/3/script-ch3_5.rpy:67 Никогда бы не подумал, что Сиеста на такое с"
        $ qa_reset_state()
        run Jump("ch3_5_170")
        advance until "Сиеста, я и не думал, что ты на такое способна… Ты меня разочаровала." timeout 60.0
        assert "Сиеста, я и не думал, что ты на такое способна… Ты меня разочаровала."
    testcase d_0451:
        description "chapters/3/script-ch3_5.rpy:72 Я… разочаровала?!"
        $ qa_reset_state()
        run Jump("ch3_5_170")
        advance until "Я… разочаровала?!" timeout 60.0
        assert "Я… разочаровала?!"
    testcase d_0452:
        description "chapters/3/script-ch3_5.rpy:79 Сайто! Ну это уж чересчур!"
        $ qa_reset_state()
        run Jump("ch3_5_170")
        advance until "Сайто! Ну это уж чересчур!" timeout 60.0
        assert "Сайто! Ну это уж чересчур!"
    testcase d_0453:
        description "chapters/3/script-ch3_5.rpy:84 Не думаю."
        $ qa_reset_state()
        run Jump("ch3_5_170")
        advance until "Не думаю." timeout 60.0
        assert "Не думаю."
    testcase d_0454:
        description "chapters/3/script-ch3_5.rpy:95 Вы двое что, недолюбливаете Харуну?"
        $ qa_reset_state()
        run Jump("ch3_5_171")
        advance until "Вы двое что, недолюбливаете Харуну?" timeout 60.0
        assert "Вы двое что, недолюбливаете Харуну?"
    testcase d_0455:
        description "chapters/3/script-ch3_5.rpy:101 Что вы, вовсе нет… Просто…"
        $ qa_reset_state()
        run Jump("ch3_5_171")
        advance until "Что вы, вовсе нет… Просто…" timeout 60.0
        assert "Что вы, вовсе нет… Просто…"
    testcase d_0456:
        description "chapters/3/script-ch3_5.rpy:104 Потому что Сайто всё время хлопочет только о"
        $ qa_reset_state()
        run Jump("ch3_5_171")
        advance until "Потому что Сайто всё время хлопочет только о Харуне…" timeout 60.0
        assert "Потому что Сайто всё время хлопочет только о Харуне…"
    testcase d_0457:
        description "chapters/3/script-ch3_5.rpy:109 И ради этого вы устроили такую проделку? Это"
        $ qa_reset_state()
        run Jump("ch3_5_171")
        advance until "И поэтому вы решили ей насолить? Не слишком ли вы далеко зашли?" timeout 60.0
        assert "И поэтому вы решили ей насолить? Не слишком ли вы далеко зашли?"
    testcase d_0458:
        description "chapters/3/script-ch3_5.rpy:119 Я на вас всерьёз разозлился!"
        $ qa_reset_state()
        run Jump("ch3_5_172")
        advance until "Я на вас всерьёз разозлился!" timeout 60.0
        assert "Я на вас всерьёз разозлился!"
    testcase d_0459:
        description "chapters/3/script-ch3_5.rpy:124 …Простите."
        $ qa_reset_state()
        run Jump("ch3_5_172")
        advance until "…Простите." timeout 60.0
        assert "…Простите."
    testcase d_0460:
        description "chapters/3/script-ch3_5.rpy:127 …"
        $ qa_reset_state()
        run Jump("ch3_5_172")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0461:
        description "chapters/3/script-ch3_5.rpy:140 Я попросил Сиесту убрать постель, открыл окн"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Я велел Сиесте убрать одеяла и открыл окна, чтобы проветрить комнату. Наконец в комнате стало прохладнее." timeout 60.0
        assert "Я велел Сиесте убрать одеяла и открыл окна, чтобы проветрить комнату. Наконец в комнате стало прохладнее."
    testcase d_0462:
        description "chapters/3/script-ch3_5.rpy:145 Харуна, ты в порядке? Тебе не дурно?"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Харуна, ты в порядке? Тебе не дурно?" timeout 60.0
        assert "Харуна, ты в порядке? Тебе не дурно?"
    testcase d_0463:
        description "chapters/3/script-ch3_5.rpy:150 Да, уже всё в порядке…"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Да, уже всё в порядке…" timeout 60.0
        assert "Да, уже всё в порядке…"
    testcase d_0464:
        description "chapters/3/script-ch3_5.rpy:155 Это хорошо…"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Это хорошо…" timeout 60.0
        assert "Это хорошо…"
    testcase d_0465:
        description "chapters/3/script-ch3_5.rpy:160 Ну да, конечно, это мы во всём виноваты…"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Ну да, конечно, это мы во всём виноваты…" timeout 60.0
        assert "Ну да, конечно, это мы во всём виноваты…"
    testcase d_0466:
        description "chapters/3/script-ch3_5.rpy:163 Да… Похоже, Сайто-сан нас больше не любит…"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Да… Похоже, Сайто-сан нас больше не любит…" timeout 60.0
        assert "Да… Похоже, Сайто-сан нас больше не любит…"
    testcase d_0467:
        description "chapters/3/script-ch3_5.rpy:168 Нет, я не говорю, что вы плохие или что вы м"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Нет, я не говорю, что вы плохие или что вы мне неприятны. Я говорю, что вы зашли слишком далеко." timeout 60.0
        assert "Нет, я не говорю, что вы плохие или что вы мне неприятны. Я говорю, что вы зашли слишком далеко."
    testcase d_0468:
        description "chapters/3/script-ch3_5.rpy:173 Но ведь… Правда, Сиеста?"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Но ведь… Правда, Сиеста?" timeout 60.0
        assert "Но ведь… Правда, Сиеста?"
    testcase d_0469:
        description "chapters/3/script-ch3_5.rpy:176 Да… Сайто-сан не поймёт."
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Да… Сайто-сан не поймёт." timeout 60.0
        assert "Да… Сайто-сан не поймёт."
    testcase d_0470:
        description "chapters/3/script-ch3_5.rpy:181 …Ну и ну."
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "…Ну и ну." timeout 60.0
        assert "…Ну и ну."
    testcase d_0471:
        description "chapters/3/script-ch3_5.rpy:188 Тогда, Сайто-сан… У меня есть работа, так чт"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Что ж, Сайто-сан… Мне пора за работу…" timeout 60.0
        assert "Что ж, Сайто-сан… Мне пора за работу…"
    testcase d_0472:
        description "chapters/3/script-ch3_5.rpy:193 Понятно. Ну, удачи тебе, Сиеста…"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Понятно. Ну, удачи тебе, Сиеста…" timeout 60.0
        assert "Понятно. Ну, удачи тебе, Сиеста…"
    testcase d_0473:
        description "chapters/3/script-ch3_5.rpy:196 Ладно…"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Ладно…" timeout 60.0
        assert "Ладно…"
    testcase d_0474:
        description "chapters/3/script-ch3_5.rpy:201 Я, наверное, расстроил Сиесту…"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Я, наверное, расстроил Сиесту…" timeout 60.0
        assert "Я, наверное, расстроил Сиесту…"
    testcase d_0475:
        description "chapters/3/script-ch3_5.rpy:206 …Неудивительно, что она расстроена. Даже я…"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "…Неудивительно, что она расстроена. Даже я…" timeout 60.0
        assert "…Неудивительно, что она расстроена. Даже я…"
    testcase d_0476:
        description "chapters/3/script-ch3_5.rpy:211 Но ведь всему есть предел, разве нет?"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Но ведь всему есть предел, разве нет?" timeout 60.0
        assert "Но ведь всему есть предел, разве нет?"
    testcase d_0477:
        description "chapters/3/script-ch3_5.rpy:216 Эх… Ладно, проехали. Я ненадолго выйду."
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Эх… Ладно, проехали. Я ненадолго выйду." timeout 60.0
        assert "Эх… Ладно, проехали. Я ненадолго выйду."
    testcase d_0478:
        description "chapters/3/script-ch3_5.rpy:221 Пойти с тобой?"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Пойти с тобой?" timeout 60.0
        assert "Пойти с тобой?"
    testcase d_0479:
        description "chapters/3/script-ch3_5.rpy:226 Тебе не обязательно идти, Сайто. Только иди "
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Не надо, Сайто. Ухаживай за своей ненаглядной Харуной сколько душе угодно." timeout 60.0
        assert "Не надо, Сайто. Ухаживай за своей ненаглядной Харуной сколько душе угодно."
    testcase d_0480:
        description "chapters/3/script-ch3_5.rpy:231 Что за тон…"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "Что за тон…" timeout 60.0
        assert "Что за тон…"
    testcase d_0481:
        description "chapters/3/script-ch3_5.rpy:249 Разве ухаживать за Харуной такое плохое дело"
        $ qa_reset_state()
        run Jump("ch3_5_174")
        advance until "А что такого в том, что я ухаживаю за Харуной?" timeout 60.0
        assert "А что такого в том, что я ухаживаю за Харуной?"
    testcase d_0482:
        description "chapters/3/script-ch3_5.rpy:254 Никто такого не говорил!"
        $ qa_reset_state()
        run Jump("ch3_5_174")
        advance until "Никто такого не говорил!" timeout 60.0
        assert "Никто такого не говорил!"
    testcase d_0483:
        description "chapters/3/script-ch3_5.rpy:262 Тогда зачем ты так поступила?"
        $ qa_reset_state()
        run Jump("ch3_5_174")
        advance until "Тогда зачем ты так поступила?" timeout 60.0
        assert "Тогда зачем ты так поступила?"
    testcase d_0484:
        description "chapters/3/script-ch3_5.rpy:265 …"
        $ qa_reset_state()
        run Jump("ch3_5_174")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0485:
        description "chapters/3/script-ch3_5.rpy:274 Я волновался за тебя…"
        $ qa_reset_state()
        run Jump("ch3_5_175")
        advance until "Я волновался за тебя…" timeout 60.0
        assert "Я волновался за тебя…"
    testcase d_0486:
        description "chapters/3/script-ch3_5.rpy:279 В-волновался за меня?! Правда?"
        $ qa_reset_state()
        run Jump("ch3_5_175")
        advance until "В-волновался за меня?! Правда?" timeout 60.0
        assert "В-волновался за меня?! Правда?"
    testcase d_0487:
        description "chapters/3/script-ch3_5.rpy:287 Ну… это…"
        $ qa_reset_state()
        run Jump("ch3_5_175")
        advance until "Ну… это…" timeout 60.0
        assert "Ну… это…"
    testcase d_0488:
        description "chapters/3/script-ch3_5.rpy:292 Хватит! Если это просто пустые слова, лучше бы ты вообще промолчал!"
        $ qa_reset_state()
        run Jump("ch3_5_175")
        advance until "Хватит! Если это просто пустые слова, лучше бы ты вообще промолчал!" timeout 60.0
        assert "Хватит! Если это просто пустые слова, лучше бы ты вообще промолчал!"
    testcase d_0489:
        description "chapters/3/script-ch3_5.rpy:295 Да я же правда…"
        $ qa_reset_state()
        run Jump("ch3_5_175")
        advance until "Да я же правда…" timeout 60.0
        assert "Да я же правда…"
    testcase d_0490:
        description "chapters/3/script-ch3_5.rpy:304 Я просто стараюсь быть объективным."
        $ qa_reset_state()
        run Jump("ch3_5_176")
        advance until "Я просто стараюсь быть объективным." timeout 60.0
        assert "Я просто стараюсь быть объективным."
    testcase d_0491:
        description "chapters/3/script-ch3_5.rpy:309 Так ли…? И тебе правда кажется, что ты объек"
        $ qa_reset_state()
        run Jump("ch3_5_176")
        advance until "Да ну… И ты считаешь, что смотришь на всё объективно, Сайто?" timeout 60.0
        assert "Да ну… И ты считаешь, что смотришь на всё объективно, Сайто?"
    testcase d_0492:
        description "chapters/3/script-ch3_5.rpy:314 Да, я так и считаю."
        $ qa_reset_state()
        run Jump("ch3_5_176")
        advance until "Да, я так и считаю." timeout 60.0
        assert "Да, я так и считаю."
    testcase d_0493:
        description "chapters/3/script-ch3_5.rpy:317 …"
        $ qa_reset_state()
        run Jump("ch3_5_176")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0494:
        description "chapters/3/script-ch3_5.rpy:327 В-во-об-ще-то! Я одна выхожу, а ты оставайся"
        $ qa_reset_state()
        run Jump("ch3_5_177")
        advance until "Всё, ре-ше-но! Я пойду одна, а ты, Сайто, оставайся здесь." timeout 60.0
        assert "Всё, ре-ше-но! Я пойду одна, а ты, Сайто, оставайся здесь."
    testcase d_0495:
        description "chapters/3/script-ch3_5.rpy:332 Ладно. Делай, что хочешь."
        $ qa_reset_state()
        run Jump("ch3_5_177")
        advance until "Ладно. Делай, что хочешь." timeout 60.0
        assert "Ладно. Делай, что хочешь."
    testcase d_0496:
        description "chapters/3/script-ch3_5.rpy:337 А я так и сделаю."
        $ qa_reset_state()
        run Jump("ch3_5_177")
        advance until "А я так и сделаю." timeout 60.0
        assert "А я так и сделаю."
    testcase d_0497:
        description "chapters/3/script-ch3_5.rpy:345 Чёрт, эта Луиза… Что её так бесит… Я уже нич"
        $ qa_reset_state()
        run Jump("ch3_5_177")
        advance until "Чёрт, эта Луиза… Что её так бесит… Я уже ничего не понимаю." timeout 60.0
        assert "Чёрт, эта Луиза… Что её так бесит… Я уже ничего не понимаю."
    testcase d_0498:
        description "chapters/3/script-ch3_5.rpy:359 Ну и Сайто… Как же он меня бесит!"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Ну и Сайто… Как же он меня бесит!" timeout 60.0
        assert "Ну и Сайто… Как же он меня бесит!"
    testcase d_0499:
        description "chapters/3/script-ch3_5.rpy:362 …Кирхе, это я, Луиза!!"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "…Кирхе, это я, Луиза!!" timeout 60.0
        assert "…Кирхе, это я, Луиза!!"
    testcase d_0500:
        description "chapters/3/script-ch3_5.rpy:366 Луиза, ну кто же так стучит?"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Луиза, ну кто же так стучит?" timeout 60.0
        assert "Луиза, ну кто же так стучит?"
    testcase d_0501:
        description "chapters/3/script-ch3_5.rpy:369 Понимаю, что ты злишься, но срывать злость н"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Понимаю, что ты злишься, но срывать злость на вещах — не выход." timeout 60.0
        assert "Понимаю, что ты злишься, но срывать злость на вещах — не выход."
    testcase d_0502:
        description "chapters/3/script-ch3_5.rpy:372 Заткнись! Я вхожу!"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Заткнись! Я вхожу!" timeout 60.0
        assert "Заткнись! Я вхожу!"
    testcase d_0503:
        description "chapters/3/script-ch3_5.rpy:379 Мадемуазель Вальер, как поживают Сайто-сан и"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Мадемуазель Вальер, ну как там Сайто-сан и остальные?" timeout 60.0
        assert "Мадемуазель Вальер, ну как там Сайто-сан и остальные?"
    testcase d_0504:
        description "chapters/3/script-ch3_5.rpy:382 Ах, безнадёжно, безнадёжно. Этот идиот хоть "
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Да всё без толку. Этот идиот даже не подозревает, что Харуна притворяется больной." timeout 60.0
        assert "Да всё без толку. Этот идиот даже не подозревает, что Харуна притворяется больной."
    testcase d_0505:
        description "chapters/3/script-ch3_5.rpy:387 Понятно… Выходит, всё, что мы сделали, было "
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Понятно… Выходит, всё, что мы сделали, было зря…" timeout 60.0
        assert "Понятно… Выходит, всё, что мы сделали, было зря…"
    testcase d_0506:
        description "chapters/3/script-ch3_5.rpy:392 Не просто зря — оно дало самый настоящий обр"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Если бы просто зря! Вышло только хуже." timeout 60.0
        assert "Если бы просто зря! Вышло только хуже."
    testcase d_0507:
        description "chapters/3/script-ch3_5.rpy:397 Ну что, Табита? Я же говорила, что ничего не выйдет."
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Ну что, Табита? Я же говорила, что ничего не выйдет." timeout 60.0
        assert "Ну что, Табита? Я же говорила, что ничего не выйдет."
    testcase d_0508:
        description "chapters/3/script-ch3_5.rpy:399 …"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0509:
        description "chapters/3/script-ch3_5.rpy:404 Вообще-то вы слишком мягкие. Эта Харуна тоже"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Какие же вы наивные! Эта Харуна ведь тоже на Дорогого глаз положила, правда?" timeout 60.0
        assert "Какие же вы наивные! Эта Харуна ведь тоже на Дорогого глаз положила, правда?"
    testcase d_0510:
        description "chapters/3/script-ch3_5.rpy:409 Наверное."
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Наверное." timeout 60.0
        assert "Наверное."
    testcase d_0511:
        description "chapters/3/script-ch3_5.rpy:412 Я бы на её месте, пожалуй, тоже не сдалась."
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Я бы на её месте, пожалуй, тоже не сдалась." timeout 60.0
        assert "Я бы на её месте, пожалуй, тоже не сдалась."
    testcase d_0512:
        description "chapters/3/script-ch3_5.rpy:417 Потому что даже если жара перетомила бы её, "
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Да хоть бы я и слегла от такой жары! Стоит представить, как Дорогой будет за мной ухаживать, и я всё вытерплю…" timeout 60.0
        assert "Да хоть бы я и слегла от такой жары! Стоит представить, как Дорогой будет за мной ухаживать, и я всё вытерплю…"
    testcase d_0513:
        description "chapters/3/script-ch3_5.rpy:422 В сказке, которую рассказывал мой прадедушка"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "А вот в сказке, которую мне рассказывал прадедушка, всё получилось…" timeout 60.0
        assert "А вот в сказке, которую мне рассказывал прадедушка, всё получилось…"
    testcase d_0514:
        description "chapters/3/script-ch3_5.rpy:427 Что за история?"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Что за история?" timeout 60.0
        assert "Что за история?"
    testcase d_0515:
        description "chapters/3/script-ch3_5.rpy:430 Да, мадемуазель Цербст. Это сказка о Северно"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "В этой сказке, мадемуазель Цербст, Северный ветер и Солнце поспорили, кто заставит путника снять плащ." timeout 60.0
        assert "В этой сказке, мадемуазель Цербст, Северный ветер и Солнце поспорили, кто заставит путника снять плащ."
    testcase d_0516:
        description "chapters/3/script-ch3_5.rpy:433 В истории Северный ветер пытается сдуть плащ"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Северный ветер попытался сорвать с путника плащ, но у него ничего не вышло…" timeout 60.0
        assert "Северный ветер попытался сорвать с путника плащ, но у него ничего не вышло…"
    testcase d_0517:
        description "chapters/3/script-ch3_5.rpy:438 а Солнце, заливая путника тёплым светом, поб"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "А Солнце пригрело путника, и он сам снял плащ." timeout 60.0
        assert "А Солнце пригрело путника, и он сам снял плащ."
    testcase d_0518:
        description "chapters/3/script-ch3_5.rpy:443 Понятно. Значит, лучше уговорить человека ра"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Ясно. Чем силой срывать с человека одежду, лучше сделать так, чтобы он сам захотел раздеться." timeout 60.0
        assert "Ясно. Чем силой срывать с человека одежду, лучше сделать так, чтобы он сам захотел раздеться."
    testcase d_0519:
        description "chapters/3/script-ch3_5.rpy:448 Но я не думала, что Харуна-сан такая терпели"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Я и не думала, что Харуна-сан столько вытерпит…" timeout 60.0
        assert "Я и не думала, что Харуна-сан столько вытерпит…"
    testcase d_0520:
        description "chapters/3/script-ch3_5.rpy:453 Сами себя перехитрили."
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Сами себя перехитрили." timeout 60.0
        assert "Сами себя перехитрили."
    testcase d_0521:
        description "chapters/3/script-ch3_5.rpy:458 Я же говорю, Сиеста. Я думала, тот же план р"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Да ладно тебе, Сиеста. Я ведь тоже думала, что так мы выведем Харуну на чистую воду." timeout 60.0
        assert "Да ладно тебе, Сиеста. Я ведь тоже думала, что так мы выведем Харуну на чистую воду."
    testcase d_0522:
        description "chapters/3/script-ch3_5.rpy:463 Тогда уж ничего не поделаешь. На этот раз я "
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Тогда уж ничего не поделаешь. На этот раз я сама пойду спасать Дорогого!" timeout 60.0
        assert "Тогда уж ничего не поделаешь. На этот раз я сама пойду спасать Дорогого!"
    testcase d_0523:
        description "chapters/3/script-ch3_5.rpy:468 …Погоди, что ты замыслила?"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "…Погоди, что ты замыслила?" timeout 60.0
        assert "…Погоди, что ты замыслила?"
    testcase d_0524:
        description "chapters/3/script-ch3_5.rpy:473 Доверься мне. Я заставлю саму Харуну признат"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Доверьтесь мне. Я уж устрою так, что Харуна сама признается, что притворялась больной!" timeout 60.0
        assert "Доверьтесь мне. Я уж устрою так, что Харуна сама признается, что притворялась больной!"
    testcase d_0525:
        description "chapters/3/script-ch3_5.rpy:478 Эм, мадемуазель Вальер… Вы уверены, что всё "
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Эм, мадемуазель Вальер… Вы уверены, что всё можно доверить мадемуазель Цербст?" timeout 60.0
        assert "Эм, мадемуазель Вальер… Вы уверены, что всё можно доверить мадемуазель Цербст?"
    testcase d_0526:
        description "chapters/3/script-ch3_5.rpy:483 Честно говоря, я тоже волнуюсь…"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Честно говоря, я тоже волнуюсь…" timeout 60.0
        assert "Честно говоря, я тоже волнуюсь…"
    testcase d_0527:
        description "chapters/3/script-ch3_5.rpy:489 Не верю, что Луиза так легко сдастся. Наверн"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Не верю, что Луиза так легко сдастся. Наверное, надо немного последить за ней." timeout 60.0
        assert "Не верю, что Луиза так легко сдастся. Наверное, надо немного последить за ней."
    testcase d_0528:
        description "chapters/3/script-ch3_5.rpy:490 Куда же подевалась Луиза…?"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "Куда же подевалась Луиза…?" timeout 60.0
        assert "Куда же подевалась Луиза…?"
    testcase d_0529:
        description "chapters/3/script-ch3_5.rpy:518 А, Хирага-кун…"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "А, Хирага-кун…" timeout 60.0
        assert "А, Хирага-кун…"
    testcase d_0530:
        description "chapters/3/script-ch3_5.rpy:525 Я искал Луизу и остальных… Кажется, их здесь"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "Я искал Луизу и остальных… Кажется, их здесь нет." timeout 60.0
        assert "Я искал Луизу и остальных… Кажется, их здесь нет."
    testcase d_0531:
        description "chapters/3/script-ch3_5.rpy:530 Да. С тех пор их здесь не было."
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "Да. С тех пор их здесь не было." timeout 60.0
        assert "Да. С тех пор их здесь не было."
    testcase d_0532:
        description "chapters/3/script-ch3_5.rpy:551 Понятно… Прости за то, что тогда случилось. Это ж надо было так издеваться над больной…"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "Понятно… Прости за то, что тогда случилось. Это ж надо было так издеваться над больной…" timeout 60.0
        assert "Понятно… Прости за то, что тогда случилось. Это ж надо было так издеваться над больной…"
    testcase d_0533:
        description "chapters/3/script-ch3_5.rpy:554 Да ладно, забудь. Ты же ни в чём не виноват, Хирага-кун."
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "Да ладно, забудь. Ты же ни в чём не виноват, Хирага-кун." timeout 60.0
        assert "Да ладно, забудь. Ты же ни в чём не виноват, Хирага-кун."
    testcase d_0534:
        description "chapters/3/script-ch3_5.rpy:543 Хотя… зачем Луиза и Сиеста такое затеяли?"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "Хотя… зачем Луиза и Сиеста такое затеяли?" timeout 60.0
        assert "Хотя… зачем Луиза и Сиеста такое затеяли?"
    testcase d_0535:
        description "chapters/3/script-ch3_5.rpy:548 Хирага-кун, ты правда не понимаешь?"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "Хирага-кун, ты правда не понимаешь?" timeout 60.0
        assert "Хирага-кун, ты правда не понимаешь?"
    testcase d_0536:
        description "chapters/3/script-ch3_5.rpy:553 А? Чего?"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "А? Чего?" timeout 60.0
        assert "А? Чего?"
    testcase d_0537:
        description "chapters/3/script-ch3_5.rpy:574 Почему Луиза-сан и остальные сговорились и всё это устроили…"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "Почему Луиза-сан и остальные сговорились и всё это устроили…" timeout 60.0
        assert "Почему Луиза-сан и остальные сговорились и всё это устроили…"
    testcase d_0538:
        description "chapters/3/script-ch3_5.rpy:577 Зачем…?"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "Зачем…?" timeout 60.0
        assert "Зачем…?"
    testcase d_0539:
        description "chapters/3/script-ch3_5.rpy:595 Может, потому что ты заняла комнату Луизы?"
        $ qa_reset_state()
        run Jump("ch3_5_1323")
        advance until "Может, потому что ты заняла комнату Луизы?" timeout 60.0
        assert "Может, потому что ты заняла комнату Луизы?"
    testcase d_0540:
        description "chapters/3/script-ch3_5.rpy:584 Но если так, я не понимаю, зачем в это ввяза"
        $ qa_reset_state()
        run Jump("ch3_5_1323")
        advance until "Но если так, я не понимаю, зачем в это ввязалась Сиеста." timeout 60.0
        assert "Но если так, я не понимаю, зачем в это ввязалась Сиеста."
    testcase d_0541:
        description "chapters/3/script-ch3_5.rpy:603 Скорее уж Луиза захотела бы выставить за дверь и тебя, и Сиесту."
        $ qa_reset_state()
        run Jump("ch3_5_1323")
        advance until "Скорее уж Луиза захотела бы выставить за дверь и тебя, и Сиесту." timeout 60.0
        assert "Скорее уж Луиза захотела бы выставить за дверь и тебя, и Сиесту."
    testcase d_0542:
        description "chapters/3/script-ch3_5.rpy:592 Слушай, Хирага-кун, ты сейчас серьёзно?"
        $ qa_reset_state()
        run Jump("ch3_5_1323")
        advance until "Слушай, Хирага-кун, ты сейчас серьёзно?" timeout 60.0
        assert "Слушай, Хирага-кун, ты сейчас серьёзно?"
    testcase d_0543:
        description "chapters/3/script-ch3_5.rpy:615 Вполне серьёзно."
        $ qa_reset_state()
        run Jump("ch3_5_1323")
        advance until "Вполне серьёзно." timeout 60.0
        assert "Вполне серьёзно."
    testcase d_0544:
        description "chapters/3/script-ch3_5.rpy:624 Может, Луиза и остальные так пытались тебя вылечить?"
        $ qa_reset_state()
        run Jump("ch3_5_1324")
        advance until "Может, Луиза и остальные так пытались тебя вылечить?" timeout 60.0
        assert "Может, Луиза и остальные так пытались тебя вылечить?"
    testcase d_0545:
        description "chapters/3/script-ch3_5.rpy:629 Может, есть такой способ сбить жар жарой?"
        $ qa_reset_state()
        run Jump("ch3_5_1324")
        advance until "Может, есть такой способ сбить жар жарой?" timeout 60.0
        assert "Может, есть такой способ сбить жар жарой?"
    testcase d_0546:
        description "chapters/3/script-ch3_5.rpy:634 Если так, я нехорошо поступил с Луизой и остальными…"
        $ qa_reset_state()
        run Jump("ch3_5_1324")
        advance until "Если так, я нехорошо поступил с Луизой и остальными…" timeout 60.0
        assert "Если так, я нехорошо поступил с Луизой и остальными…"
    testcase d_0547:
        description "chapters/3/script-ch3_5.rpy:623 Ты действительно добрый, Хирага-кун."
        $ qa_reset_state()
        run Jump("ch3_5_1324")
        advance until "Ты действительно добрый, Хирага-кун." timeout 60.0
        assert "Ты действительно добрый, Хирага-кун."
    testcase d_0548:
        description "chapters/3/script-ch3_5.rpy:628 А? Почему?"
        $ qa_reset_state()
        run Jump("ch3_5_1324")
        advance until "А? Почему?" timeout 60.0
        assert "А? Почему?"
    testcase d_0549:
        description "chapters/3/script-ch3_5.rpy:637 Хм, не знаю."
        $ qa_reset_state()
        run Jump("ch3_5_1325")
        advance until "Хм, не знаю." timeout 60.0
        assert "Хм, не знаю."
    testcase d_0550:
        description "chapters/3/script-ch3_5.rpy:658 Как ни ломаю голову, не могу понять, зачем Луиза и остальные так с тобой поступили."
        $ qa_reset_state()
        run Jump("ch3_5_1325")
        advance until "Как ни ломаю голову, не могу понять, зачем Луиза и остальные так с тобой поступили." timeout 60.0
        assert "Как ни ломаю голову, не могу понять, зачем Луиза и остальные так с тобой поступили."
    testcase d_0551:
        description "chapters/3/script-ch3_5.rpy:663 До чего же ты непонятливый…"
        $ qa_reset_state()
        run Jump("ch3_5_1325")
        advance until "До чего же ты непонятливый…" timeout 60.0
        assert "До чего же ты непонятливый…"
    testcase d_0552:
        description "chapters/3/script-ch3_5.rpy:652 Э?"
        $ qa_reset_state()
        run Jump("ch3_5_1325")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0553:
        description "chapters/3/script-ch3_5.rpy:657 Ничего."
        $ qa_reset_state()
        run Jump("ch3_5_1325")
        advance until "Ничего." timeout 60.0
        assert "Ничего."
    testcase d_0554:
        description "chapters/3/script-ch3_5.rpy:678 Эх…"
        $ qa_reset_state()
        run Jump("ch3_5_1325")
        advance until "Эх…" timeout 60.0
        assert "Эх…"
    testcase d_0555:
        description "chapters/3/script-ch3_5.rpy:687 А ты знаешь почему, Харуна?"
        $ qa_reset_state()
        run Jump("ch3_5_1326")
        advance until "А ты знаешь почему, Харуна?" timeout 60.0
        assert "А ты знаешь почему, Харуна?"
    testcase d_0556:
        description "chapters/3/script-ch3_5.rpy:690 А, да… Прости. Нет, я всё-таки не знаю…"
        $ qa_reset_state()
        run Jump("ch3_5_1326")
        advance until "А, да… Прости. Нет, я всё-таки не знаю…" timeout 60.0
        assert "А, да… Прости. Нет, я всё-таки не знаю…"
    testcase d_0557:
        description "chapters/3/script-ch3_5.rpy:679 Не знаешь? Я так и думал…"
        $ qa_reset_state()
        run Jump("ch3_5_1326")
        advance until "Не знаешь? Я так и думал…" timeout 60.0
        assert "Не знаешь? Я так и думал…"
    testcase d_0558:
        description "chapters/3/script-ch3_5.rpy:684 Ладно, мне пора. Отдыхай, хорошо?"
        $ qa_reset_state()
        run Jump("ch3_5_1326")
        advance until "Ладно, мне пора. Отдыхай, хорошо?" timeout 60.0
        assert "Ладно, мне пора. Отдыхай, хорошо?"
    testcase d_0559:
        description "chapters/3/script-ch3_5.rpy:689 …Дурак ты, Хирага-кун."
        $ qa_reset_state()
        run Jump("ch3_5_1326")
        advance until "…Дурак ты, Хирага-кун." timeout 60.0
        assert "…Дурак ты, Хирага-кун."
    testcase d_0560:
        description "chapters/3/script-ch3_5.rpy:732 О, Сайто! Что это вы застыли посреди коридора? Что-то случилось?"
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until "О, Сайто! Что это вы застыли посреди коридора? Что-то случилось?" timeout 60.0
        assert "О, Сайто! Что это вы застыли посреди коридора? Что-то случилось?"
    testcase d_0561:
        description "chapters/3/script-ch3_5.rpy:717 Я искал Луизу, но нигде не могу её найти…"
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until "Я искал Луизу, но нигде не могу её найти…" timeout 60.0
        assert "Я искал Луизу, но нигде не могу её найти…"
    testcase d_0562:
        description "chapters/3/script-ch3_5.rpy:722 Понятно. Жаль."
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until "Понятно. Жаль." timeout 60.0
        assert "Понятно. Жаль."
    testcase d_0563:
        description "chapters/3/script-ch3_5.rpy:747 Ах да, Сайто. Непременно загляните как-нибудь ко мне в лабораторию."
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until "Ах да, Сайто. Непременно загляните как-нибудь ко мне в лабораторию." timeout 60.0
        assert "Ах да, Сайто. Непременно загляните как-нибудь ко мне в лабораторию."
    testcase d_0564:
        description "chapters/3/script-ch3_5.rpy:745 Да, с удовольствием."
        $ qa_reset_state()
        run Jump("ch3_5_1328")
        advance until "Да, с удовольствием." timeout 60.0
        assert "Да, с удовольствием."
    testcase d_0565:
        description "chapters/3/script-ch3_5.rpy:770 Прекрасно. Заходите в любое удобное для вас время, Сайто."
        $ qa_reset_state()
        run Jump("ch3_5_1328")
        advance until "Прекрасно. Заходите в любое удобное для вас время, Сайто." timeout 60.0
        assert "Прекрасно. Заходите в любое удобное для вас время, Сайто."
    testcase d_0566:
        description "chapters/3/script-ch3_5.rpy:759 Как всё утихнет — обязательно."
        $ qa_reset_state()
        run Jump("ch3_5_1329")
        advance until "Как всё утихнет — обязательно." timeout 60.0
        assert "Как всё утихнет — обязательно."
    testcase d_0567:
        description "chapters/3/script-ch3_5.rpy:784 Когда всё утихнет, говорите… Вы в последнее время чем-то заняты?"
        $ qa_reset_state()
        run Jump("ch3_5_1329")
        advance until "Когда всё утихнет, говорите… Вы в последнее время чем-то заняты?" timeout 60.0
        assert "Когда всё утихнет, говорите… Вы в последнее время чем-то заняты?"
    testcase d_0568:
        description "chapters/3/script-ch3_5.rpy:789 Да, навалилось всякого… Но я обязательно зайду."
        $ qa_reset_state()
        run Jump("ch3_5_1329")
        advance until "Да, навалилось всякого… Но я обязательно зайду." timeout 60.0
        assert "Да, навалилось всякого… Но я обязательно зайду."
    testcase d_0569:
        description "chapters/3/script-ch3_5.rpy:792 Понятно. Тогда заходите, когда всё уляжется."
        $ qa_reset_state()
        run Jump("ch3_5_1329")
        advance until "Понятно. Тогда заходите, когда всё уляжется." timeout 60.0
        assert "Понятно. Тогда заходите, когда всё уляжется."
    testcase d_0570:
        description "chapters/3/script-ch3_5.rpy:801 Постараюсь найти время и зайти."
        $ qa_reset_state()
        run Jump("ch3_5_1330")
        advance until "Постараюсь найти время и зайти." timeout 60.0
        assert "Постараюсь найти время и зайти."
    testcase d_0571:
        description "chapters/3/script-ch3_5.rpy:806 Найдёте время, говорите… У вас много дел?"
        $ qa_reset_state()
        run Jump("ch3_5_1330")
        advance until "Найдёте время, говорите… У вас много дел?" timeout 60.0
        assert "Найдёте время, говорите… У вас много дел?"
    testcase d_0572:
        description "chapters/3/script-ch3_5.rpy:791 Ну, немного…"
        $ qa_reset_state()
        run Jump("ch3_5_1330")
        advance until "Ну, немного…" timeout 60.0
        assert "Ну, немного…"
    testcase d_0573:
        description "chapters/3/script-ch3_5.rpy:814 Обычно вы за словом в карман не лезете, Сайто. Что же случилось?"
        $ qa_reset_state()
        run Jump("ch3_5_1330")
        advance until "Обычно вы за словом в карман не лезете, Сайто. Что же случилось?" timeout 60.0
        assert "Обычно вы за словом в карман не лезете, Сайто. Что же случилось?"
    testcase d_0574:
        description "chapters/3/script-ch3_5.rpy:819 Видите ли, профессор… Я кое с кем не поладил…"
        $ qa_reset_state()
        run Jump("ch3_5_1330")
        advance until "Видите ли, профессор… Я кое с кем не поладил…" timeout 60.0
        assert "Видите ли, профессор… Я кое с кем не поладил…"
    testcase d_0575:
        description "chapters/3/script-ch3_5.rpy:823 Понятно. И вам, вижу, нелегко."
        $ qa_reset_state()
        run Jump("ch3_5_1330")
        advance until "Понятно. И вам, вижу, нелегко." timeout 60.0
        assert "Понятно. И вам, вижу, нелегко."
    testcase d_0576:
        description "chapters/3/script-ch3_5.rpy:832 Что ж, буду ждать вас с нетерпением, Сайто."
        $ qa_reset_state()
        run Jump("ch3_5_1331")
        advance until "Что ж, буду ждать вас с нетерпением, Сайто." timeout 60.0
        assert "Что ж, буду ждать вас с нетерпением, Сайто."
    testcase d_0577:
        description "chapters/3/script-ch3_5.rpy:817 Да, профессор."
        $ qa_reset_state()
        run Jump("ch3_5_1331")
        advance until "Да, профессор." timeout 60.0
        assert "Да, профессор."
    testcase d_0578:
        description "chapters/3/script-ch3_5.rpy:835 Ты… Что ты тут делаешь? Уж не обчистить ли к"
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until "Ты… Что ты тут делаешь? Уж не обчистить ли комнату собрался?" timeout 60.0
        assert "Ты… Что ты тут делаешь? Уж не обчистить ли комнату собрался?"
    testcase d_0579:
        description "chapters/3/script-ch3_5.rpy:840 Я — вор? Да нет-нет! Я просто ищу Луизу."
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until "Я — вор? Да нет-нет! Я просто ищу Луизу." timeout 60.0
        assert "Я — вор? Да нет-нет! Я просто ищу Луизу."
    testcase d_0580:
        description "chapters/3/script-ch3_5.rpy:865 Ах, вот как? Я Луизу не видела. А ведь и правда, где же она?"
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until "Ах, вот как? Я Луизу не видела. А ведь и правда, где же она?" timeout 60.0
        assert "Ах, вот как? Я Луизу не видела. А ведь и правда, где же она?"
    testcase d_0581:
        description "chapters/3/script-ch3_5.rpy:848 Понятно. Спасибо."
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until "Понятно. Спасибо." timeout 60.0
        assert "Понятно. Спасибо."
    testcase d_0582:
        description "chapters/3/script-ch3_5.rpy:853 А кстати… Зачем тебе Луиза?"
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until "А кстати… Зачем тебе Луиза?" timeout 60.0
        assert "А кстати… Зачем тебе Луиза?"
    testcase d_0583:
        description "chapters/3/script-ch3_5.rpy:858 Зачем мне Луиза…"
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until "Зачем мне Луиза…" timeout 60.0
        assert "Зачем мне Луиза…"
    testcase d_0584:
        description "chapters/3/script-ch3_5.rpy:896 Да у меня вроде бы и дела к ней нет."
        $ qa_reset_state()
        run Jump("ch3_5_1333")
        advance until "Да у меня вроде бы и дела к ней нет." timeout 60.0
        assert "Да у меня вроде бы и дела к ней нет."
    testcase d_0585:
        description "chapters/3/script-ch3_5.rpy:899 Просто стало интересно, где она, вот я и пошёл её искать."
        $ qa_reset_state()
        run Jump("ch3_5_1333")
        advance until "Просто стало интересно, где она, вот я и пошёл её искать." timeout 60.0
        assert "Просто стало интересно, где она, вот я и пошёл её искать."
    testcase d_0586:
        description "chapters/3/script-ch3_5.rpy:884 Ах, вот как."
        $ qa_reset_state()
        run Jump("ch3_5_1333")
        advance until "Ах, вот как." timeout 60.0
        assert "Ах, вот как."
    testcase d_0587:
        description "chapters/3/script-ch3_5.rpy:893 Я хотел посоветоваться с ней насчёт Харуны."
        $ qa_reset_state()
        run Jump("ch3_5_1334")
        advance until "Я хотел посоветоваться с ней насчёт Харуны." timeout 60.0
        assert "Я хотел посоветоваться с ней насчёт Харуны."
    testcase d_0588:
        description "chapters/3/script-ch3_5.rpy:899 Ах, вот как. Может, мне и не стоит этого гов"
        $ qa_reset_state()
        run Jump("ch3_5_1334")
        advance until "Ах, вот как. Может, мне и не стоит этого говорить, но…" timeout 60.0
        assert "Ах, вот как. Может, мне и не стоит этого говорить, но…"
    testcase d_0589:
        description "chapters/3/script-ch3_5.rpy:904 Тебе ведь тоже нелегко. Вы же теперь живёте "
        $ qa_reset_state()
        run Jump("ch3_5_1334")
        advance until "Тебе ведь тоже нелегко. Вы же теперь живёте вчетвером с горничной, Луизой и Харуной?" timeout 60.0
        assert "Тебе ведь тоже нелегко. Вы же теперь живёте вчетвером с горничной, Луизой и Харуной?"
    testcase d_0590:
        description "chapters/3/script-ch3_5.rpy:909 Ха-ха-ха, ха…"
        $ qa_reset_state()
        run Jump("ch3_5_1334")
        advance until "Ха-ха-ха, ха…" timeout 60.0
        assert "Ха-ха-ха, ха…"
    testcase d_0591:
        description "chapters/3/script-ch3_5.rpy:913 Знала бы она, что тут недавно творилось, вот"
        $ qa_reset_state()
        run Jump("ch3_5_1334")
        advance until "Знала бы она, что тут недавно творилось, вот бы удивилась." timeout 60.0
        assert "Знала бы она, что тут недавно творилось, вот бы удивилась."
    testcase d_0592:
        description "chapters/3/script-ch3_5.rpy:922 Прости. Не могу тебе сказать, Монмон."
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "Прости. Не могу тебе сказать, Монмон." timeout 60.0
        assert "Прости. Не могу тебе сказать, Монмон."
    testcase d_0593:
        description "chapters/3/script-ch3_5.rpy:927 Кто тут Монмон?! Я Монморанси!"
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "Кто тут Монмон?! Я Монморанси!" timeout 60.0
        assert "Кто тут Монмон?! Я Монморанси!"
    testcase d_0594:
        description "chapters/3/script-ch3_5.rpy:932 Да брось, какие мелочи."
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "Да брось, какие мелочи." timeout 60.0
        assert "Да брось, какие мелочи."
    testcase d_0595:
        description "chapters/3/script-ch3_5.rpy:955 Ничего себе мелочи! И скажи уже толком, зачем тебе Луиза."
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "Ничего себе мелочи! И скажи уже толком, зачем тебе Луиза." timeout 60.0
        assert "Ничего себе мелочи! И скажи уже толком, зачем тебе Луиза."
    testcase d_0596:
        description "chapters/3/script-ch3_5.rpy:960 Ну и ну, Монмон, что с тобой поделаешь."
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "Ну и ну, Монмон, что с тобой поделаешь." timeout 60.0
        assert "Ну и ну, Монмон, что с тобой поделаешь."
    testcase d_0597:
        description "chapters/3/script-ch3_5.rpy:965 Я же сказала, не называй меня Монмон! А если меня так вся академия звать начнёт, как ты за это ответишь?"
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "Я же сказала, не называй меня Монмон! А если меня так вся академия звать начнёт, как ты за это ответишь?" timeout 60.0
        assert "Я же сказала, не называй меня Монмон! А если меня так вся академия звать начнёт, как ты за это ответишь?"
    testcase d_0598:
        description "chapters/3/script-ch3_5.rpy:948 Отвечу?.. Ладно, проехали."
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "Отвечу?.. Ладно, проехали." timeout 60.0
        assert "Отвечу?.. Ладно, проехали."
    testcase d_0599:
        description "chapters/3/script-ch3_5.rpy:973 Просто стало интересно, где Луиза, вот я и пошёл её искать."
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "Просто стало интересно, где Луиза, вот я и пошёл её искать." timeout 60.0
        assert "Просто стало интересно, где Луиза, вот я и пошёл её искать."
    testcase d_0600:
        description "chapters/3/script-ch3_5.rpy:979 Ах, вот как? Так бы сразу и сказал."
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "Ах, вот как? Так бы сразу и сказал." timeout 60.0
        assert "Ах, вот как? Так бы сразу и сказал."
    testcase d_0601:
        description "chapters/3/script-ch3_5.rpy:968 Ладно, мне пора искать Луизу, так что я пойд"
        $ qa_reset_state()
        run Jump("ch3_5_1336")
        advance until "Ладно, мне пора искать Луизу, так что я пойду…" timeout 60.0
        assert "Ладно, мне пора искать Луизу, так что я пойду…"
    testcase d_0602:
        description "chapters/3/script-ch3_5.rpy:973 Прости, что не смогла помочь."
        $ qa_reset_state()
        run Jump("ch3_5_1336")
        advance until "Прости, что не смогла помочь." timeout 60.0
        assert "Прости, что не смогла помочь."
    testcase d_0603:
        description "chapters/3/script-ch3_5.rpy:1012 Здравствуй, Сайто. Что это ты такой мрачный?"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "Здравствуй, Сайто. Что это ты такой мрачный?" timeout 60.0
        assert "Здравствуй, Сайто. Что это ты такой мрачный?"
    testcase d_0604:
        description "chapters/3/script-ch3_5.rpy:997 Я правда так мрачно выгляжу?"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "Я правда так мрачно выгляжу?" timeout 60.0
        assert "Я правда так мрачно выгляжу?"
    testcase d_0605:
        description "chapters/3/script-ch3_5.rpy:1022 М-м… Что случилось? Если хочешь, я тебя выслушаю."
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "М-м… Что случилось? Если хочешь, я тебя выслушаю." timeout 60.0
        assert "М-м… Что случилось? Если хочешь, я тебя выслушаю."
    testcase d_0606:
        description "chapters/3/script-ch3_5.rpy:1007 Да я просто хотел узнать, не видел ли ты где-нибудь Луизу."
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "Да я просто хотел узнать, не видел ли ты где-нибудь Луизу." timeout 60.0
        assert "Да я просто хотел узнать, не видел ли ты где-нибудь Луизу."
    testcase d_0607:
        description "chapters/3/script-ch3_5.rpy:1032 Луизу? С тех пор как я здесь, я её не видел…"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "Луизу? С тех пор как я здесь, я её не видел…" timeout 60.0
        assert "Луизу? С тех пор как я здесь, я её не видел…"
    testcase d_0608:
        description "chapters/3/script-ch3_5.rpy:1015 Кстати, что-нибудь случилось с Луизой?"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "Кстати, что-нибудь случилось с Луизой?" timeout 60.0
        assert "Кстати, что-нибудь случилось с Луизой?"
    testcase d_0609:
        description "chapters/3/script-ch3_5.rpy:1018 По правде говоря…"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "По правде говоря…" timeout 60.0
        assert "По правде говоря…"
    testcase d_0610:
        description "chapters/3/script-ch3_5.rpy:1036 Это насчёт Харуны — хотел спросить совета…"
        $ qa_reset_state()
        run Jump("ch3_5_1338")
        advance until "Это насчёт Харуны — хотел спросить совета…" timeout 60.0
        assert "Это насчёт Харуны — хотел спросить совета…"
    testcase d_0611:
        description "chapters/3/script-ch3_5.rpy:1042 Совета? Что, собственно, произошло?"
        $ qa_reset_state()
        run Jump("ch3_5_1338")
        advance until "Совета? Что, собственно, произошло?" timeout 60.0
        assert "Совета? Что, собственно, произошло?"
    testcase d_0612:
        description "chapters/3/script-ch3_5.rpy:1047 Н-нет, ничего не произошло. Да это ерунда."
        $ qa_reset_state()
        run Jump("ch3_5_1338")
        advance until "Н-нет, ничего не произошло. Да это ерунда." timeout 60.0
        assert "Н-нет, ничего не произошло. Да это ерунда."
    testcase d_0613:
        description "chapters/3/script-ch3_5.rpy:1052 Ах, вот как? Что ж, хорошо."
        $ qa_reset_state()
        run Jump("ch3_5_1338")
        advance until "Ах, вот как? Что ж, хорошо." timeout 60.0
        assert "Ах, вот как? Что ж, хорошо."
    testcase d_0614:
        description "chapters/3/script-ch3_5.rpy:1065 Да нет, неважно."
        $ qa_reset_state()
        run Jump("ch3_5_1339")
        advance until "Да нет, неважно." timeout 60.0
        assert "Да нет, неважно."
    testcase d_0615:
        description "chapters/3/script-ch3_5.rpy:1092 Ну что ты такой скрытный! Давай же, расскажи и мне."
        $ qa_reset_state()
        run Jump("ch3_5_1339")
        advance until "Ну что ты такой скрытный! Давай же, расскажи и мне." timeout 60.0
        assert "Ну что ты такой скрытный! Давай же, расскажи и мне."
    testcase d_0616:
        description "chapters/3/script-ch3_5.rpy:1097 Извини, извини. Да это не так уж серьёзно. Расскажу как-нибудь в другой раз."
        $ qa_reset_state()
        run Jump("ch3_5_1339")
        advance until "Извини, извини. Да это не так уж серьёзно. Расскажу как-нибудь в другой раз." timeout 60.0
        assert "Извини, извини. Да это не так уж серьёзно. Расскажу как-нибудь в другой раз."
    testcase d_0617:
        description "chapters/3/script-ch3_5.rpy:1080 Ах, вот как? Что ж, хорошо."
        $ qa_reset_state()
        run Jump("ch3_5_1339")
        advance until "Ах, вот как? Что ж, хорошо." timeout 60.0
        assert "Ах, вот как? Что ж, хорошо."
    testcase d_0618:
        description "chapters/3/script-ch3_5.rpy:1093 Да, мне просто кое-что от неё нужно."
        $ qa_reset_state()
        run Jump("ch3_5_1340")
        advance until "Да, мне просто кое-что от неё нужно." timeout 60.0
        assert "Да, мне просто кое-что от неё нужно."
    testcase d_0619:
        description "chapters/3/script-ch3_5.rpy:1099 Понятно. Не похоже на кризис, требующий моег"
        $ qa_reset_state()
        run Jump("ch3_5_1340")
        advance until "Понятно. Не похоже на кризис, требующий моего вмешательства." timeout 60.0
        assert "Понятно. Не похоже на кризис, требующий моего вмешательства."
    testcase d_0620:
        description "chapters/3/script-ch3_5.rpy:1104 Примерно так."
        $ qa_reset_state()
        run Jump("ch3_5_1340")
        advance until "Примерно так." timeout 60.0
        assert "Примерно так."
    testcase d_0621:
        description "chapters/3/script-ch3_5.rpy:1108 Замучаюсь я всё это Гишу объяснять. Лучше пр"
        $ qa_reset_state()
        run Jump("ch3_5_1340")
        advance until "Замучаюсь я всё это Гишу объяснять. Лучше промолчу." timeout 60.0
        assert "Замучаюсь я всё это Гишу объяснять. Лучше промолчу."
    testcase d_0622:
        description "chapters/3/script-ch3_5.rpy:1142 Кстати, Гиш, ты тут вообще что делал?"
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "Кстати, Гиш, ты тут вообще что делал?" timeout 60.0
        assert "Кстати, Гиш, ты тут вообще что делал?"
    testcase d_0623:
        description "chapters/3/script-ch3_5.rpy:1147 Я? Я изучал устройство общества. С этой целью я посетил кухню, куда обычно и не заглядываю."
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "Я? Я изучал устройство общества. С этой целью я посетил кухню, куда обычно и не заглядываю." timeout 60.0
        assert "Я? Я изучал устройство общества. С этой целью я посетил кухню, куда обычно и не заглядываю."
    testcase d_0624:
        description "chapters/3/script-ch3_5.rpy:1150 Вот оно как… Ой, у тебя рот в соусе."
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "Вот оно как… Ой, у тебя рот в соусе." timeout 60.0
        assert "Вот оно как… Ой, у тебя рот в соусе."
    testcase d_0625:
        description "chapters/3/script-ch3_5.rpy:1155 Ч-что за вздор?! …Да у меня же ничего нет!"
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "Ч-что за вздор?! …Да у меня же ничего нет!" timeout 60.0
        assert "Ч-что за вздор?! …Да у меня же ничего нет!"
    testcase d_0626:
        description "chapters/3/script-ch3_5.rpy:1160 Шучу я, шу-чу. Экскурсия на кухню, конечно, дело хорошее, только не таскай там слишком много со стола."
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "Шучу я, шу-чу. Экскурсия на кухню, конечно, дело хорошее, только не таскай там слишком много со стола." timeout 60.0
        assert "Шучу я, шу-чу. Экскурсия на кухню, конечно, дело хорошее, только не таскай там слишком много со стола."
    testcase d_0627:
        description "chapters/3/script-ch3_5.rpy:1163 Что ты такое говоришь?! Я-я ничего со стола не таскал!"
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "Что ты такое говоришь?! Я-я ничего со стола не таскал!" timeout 60.0
        assert "Что ты такое говоришь?! Я-я ничего со стола не таскал!"
    testcase d_0628:
        description "chapters/3/script-ch3_5.rpy:1144 Конечно, конечно. Раз уж так говоришь."
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "Конечно, конечно. Раз уж так говоришь." timeout 60.0
        assert "Конечно, конечно. Раз уж так говоришь."
    testcase d_0629:
        description "chapters/3/script-ch3_5.rpy:1149 Ну, пока."
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "Ну, пока." timeout 60.0
        assert "Ну, пока."
    testcase d_0630:
        description "chapters/3/script-ch3_6.rpy:25 Ой? Луиза, ты уже вернулась."
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Ой? Луиза, ты уже вернулась." timeout 60.0
        assert "Ой? Луиза, ты уже вернулась."
    testcase d_0631:
        description "chapters/3/script-ch3_6.rpy:31 Вернулась. А что, нельзя?"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Вернулась. А что, нельзя?" timeout 60.0
        assert "Вернулась. А что, нельзя?"
    testcase d_0632:
        description "chapters/3/script-ch3_6.rpy:34 Н-нет, я не это имел в виду…!? А, и Сиеста т"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Н-нет, я не о том… Ого! Сиеста, и ты здесь? А как же работа?" timeout 60.0
        assert "Н-нет, я не о том… Ого! Сиеста, и ты здесь? А как же работа?"
    testcase d_0633:
        description "chapters/3/script-ch3_6.rpy:40 У меня сейчас перерыв."
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "У меня сейчас перерыв." timeout 60.0
        assert "У меня сейчас перерыв."
    testcase d_0634:
        description "chapters/3/script-ch3_6.rpy:46 И Кирхе здесь? Даже Табита?"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "И Кирхе здесь? Даже Табита?" timeout 60.0
        assert "И Кирхе здесь? Даже Табита?"
    testcase d_0635:
        description "chapters/3/script-ch3_6.rpy:52 Ах, Дорогой! Надеюсь, мы не помешали?"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Ах, Дорогой! Надеюсь, мы не помешали?" timeout 60.0
        assert "Ах, Дорогой! Надеюсь, мы не помешали?"
    testcase d_0636:
        description "chapters/3/script-ch3_6.rpy:54 …"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0637:
        description "chapters/3/script-ch3_6.rpy:60 Слушай, Харуна, они тебе ничего не сделали?"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Слушай, Харуна, они тебе ничего не сделали?" timeout 60.0
        assert "Слушай, Харуна, они тебе ничего не сделали?"
    testcase d_0638:
        description "chapters/3/script-ch3_6.rpy:66 Н-нет, ничего особенного."
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Н-нет, ничего особенного." timeout 60.0
        assert "Н-нет, ничего особенного."
    testcase d_0639:
        description "chapters/3/script-ch3_6.rpy:69 Правда? Тебе не нужно тут ни с кем считаться"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Точно? Ты не стесняйся, говори как есть." timeout 60.0
        assert "Точно? Ты не стесняйся, говори как есть."
    testcase d_0640:
        description "chapters/3/script-ch3_6.rpy:75 Вот ещё! Мы ничего не делали!"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Вот ещё! Мы ничего не делали!" timeout 60.0
        assert "Вот ещё! Мы ничего не делали!"
    testcase d_0641:
        description "chapters/3/script-ch3_6.rpy:81 Ну, тогда ладно… А что это вы все тут задумали?"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Ну, тогда ладно… А что это вы все тут задумали?" timeout 60.0
        assert "Ну, тогда ладно… А что это вы все тут задумали?"
    testcase d_0642:
        description "chapters/3/script-ch3_6.rpy:87 Ах, Дорогой, так тебя интересую именно я?"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Ах, Дорогой, так тебя интересую именно я?" timeout 60.0
        assert "Ах, Дорогой, так тебя интересую именно я?"
    testcase d_0643:
        description "chapters/3/script-ch3_6.rpy:90 Ну, не то чтобы интересуешь…"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Ну, не то чтобы интересуешь…" timeout 60.0
        assert "Ну, не то чтобы интересуешь…"
    testcase d_0644:
        description "chapters/3/script-ch3_6.rpy:99 Тебе что-то нужно от Луизы?"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Тебе что-то нужно от Луизы?" timeout 60.0
        assert "Тебе что-то нужно от Луизы?"
    testcase d_0645:
        description "chapters/3/script-ch3_6.rpy:105 Да что ты! Мне от Луизы ничего не нужно."
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Да что ты! Мне от Луизы ничего не нужно." timeout 60.0
        assert "Да что ты! Мне от Луизы ничего не нужно."
    testcase d_0646:
        description "chapters/3/script-ch3_6.rpy:111 Тогда почему?"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Тогда почему?" timeout 60.0
        assert "Тогда почему?"
    testcase d_0647:
        description "chapters/3/script-ch3_6.rpy:117 Ну, это…"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Ну, это…" timeout 60.0
        assert "Ну, это…"
    testcase d_0648:
        description "chapters/3/script-ch3_6.rpy:127 Может, ты пришла навестить Харуну?"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Может, ты пришла навестить Харуну?" timeout 60.0
        assert "Может, ты пришла навестить Харуну?"
    testcase d_0649:
        description "chapters/3/script-ch3_6.rpy:133 Наверное, наполовину. Но нет. Настоящая цель"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Ну, наполовину ты угадал. Но вообще-то я пришла сюда, чтобы…" timeout 60.0
        assert "Ну, наполовину ты угадал. Но вообще-то я пришла сюда, чтобы…"
    testcase d_0650:
        description "chapters/3/script-ch3_6.rpy:143 Ты что, ко мне пришла? Да нет, вряд ли."
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Ты что, ко мне пришла? Да нет, вряд ли." timeout 60.0
        assert "Ты что, ко мне пришла? Да нет, вряд ли."
    testcase d_0651:
        description "chapters/3/script-ch3_6.rpy:149 А если да?"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "А если да?" timeout 60.0
        assert "А если да?"
    testcase d_0652:
        description "chapters/3/script-ch3_6.rpy:158 Э-э… Что бы я тогда сделал…?"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Э-э… Что бы я тогда сделал…?" timeout 60.0
        assert "Э-э… Что бы я тогда сделал…?"
    testcase d_0653:
        description "chapters/3/script-ch3_6.rpy:164 …"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0654:
        description "chapters/3/script-ch3_6.rpy:170 Ладно, скажу. На самом деле я пришла…"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "Ладно, скажу. На самом деле я пришла…" timeout 60.0
        assert "Ладно, скажу. На самом деле я пришла…"
    testcase d_0655:
        description "chapters/3/script-ch3_6.rpy:183 Я пришла, потому что хотела увидеть Дорогого"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Чтобы увидеть тебя, Дорогой!" timeout 60.0
        assert "Чтобы увидеть тебя, Дорогой!"
    testcase d_0656:
        description "chapters/3/script-ch3_6.rpy:186 Э-э!?"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Э-э!?" timeout 60.0
        assert "Э-э!?"
    testcase d_0657:
        description "chapters/3/script-ch3_6.rpy:189 Э-эй! Ты чего это вдруг обниматься лезешь?!"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Э-эй! Ты чего это вдруг обниматься лезешь?!" timeout 60.0
        assert "Э-эй! Ты чего это вдруг обниматься лезешь?!"
    testcase d_0658:
        description "chapters/3/script-ch3_6.rpy:195 Э-эй! А ну отойди от неё, Сайто!"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Э-эй! А ну отойди от неё, Сайто!" timeout 60.0
        assert "Э-эй! А ну отойди от неё, Сайто!"
    testcase d_0659:
        description "chapters/3/script-ch3_6.rpy:198 М-моя вина!? Ты же только что видела всё сво"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "А я-то тут при чём?! Ты же сама всё видела!" timeout 60.0
        assert "А я-то тут при чём?! Ты же сама всё видела!"
    testcase d_0660:
        description "chapters/3/script-ch3_6.rpy:201 …Н-да, точно. Кирхе! Что это вообще означает"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "А… Ну да. Кирхе! Ты что себе позволяешь?!" timeout 60.0
        assert "А… Ну да. Кирхе! Ты что себе позволяешь?!"
    testcase d_0661:
        description "chapters/3/script-ch3_6.rpy:204 А тут нечего понимать — я и собиралась это с"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "А что такого? Я с самого начала так и задумала." timeout 60.0
        assert "А что такого? Я с самого начала так и задумала."
    testcase d_0662:
        description "chapters/3/script-ch3_6.rpy:207 …Что-о-о?!"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "…Что-о-о?!" timeout 60.0
        assert "…Что-о-о?!"
    testcase d_0663:
        description "chapters/3/script-ch3_6.rpy:210 Скажи, Харуна, а ты как?"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Скажи, Харуна, а ты как?" timeout 60.0
        assert "Скажи, Харуна, а ты как?"
    testcase d_0664:
        description "chapters/3/script-ch3_6.rpy:213 Я-я?"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Я-я?" timeout 60.0
        assert "Я-я?"
    testcase d_0665:
        description "chapters/3/script-ch3_6.rpy:216 Не хочешь попробовать сделать такое с Дороги"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Тебе разве не хочется вот так же обнять Дорогого?" timeout 60.0
        assert "Тебе разве не хочется вот так же обнять Дорогого?"
    testcase d_0666:
        description "chapters/3/script-ch3_6.rpy:219 Я-я… не то чтобы…"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Я-я… не то чтобы…" timeout 60.0
        assert "Я-я… не то чтобы…"
    testcase d_0667:
        description "chapters/3/script-ch3_6.rpy:222 Ну конечно. Ты не можешь — можешь передать б"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Ну да, куда тебе. Вдруг ещё его заразишь." timeout 60.0
        assert "Ну да, куда тебе. Вдруг ещё его заразишь."
    testcase d_0668:
        description "chapters/3/script-ch3_6.rpy:225 …"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0669:
        description "chapters/3/script-ch3_6.rpy:228 Чувствовать любимого своей кожей — это здоро"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Как же приятно прижиматься к любимому… Скажи, Сайто… а тебе нравится?" timeout 60.0
        assert "Как же приятно прижиматься к любимому… Скажи, Сайто… а тебе нравится?"
    testcase d_0670:
        description "chapters/3/script-ch3_6.rpy:234 М-мф, фгх… Д-дышать… не могу…"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "М-мф, фгх… Д-дышать… не могу…" timeout 60.0
        assert "М-мф, фгх… Д-дышать… не могу…"
    testcase d_0671:
        description "chapters/3/script-ch3_6.rpy:237 Дорогой… зачем сидеть здесь? Не хочешь зайти"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Дорогой… зачем сидеть здесь? Не хочешь зайти ко мне?" timeout 60.0
        assert "Дорогой… зачем сидеть здесь? Не хочешь зайти ко мне?"
    testcase d_0672:
        description "chapters/3/script-ch3_6.rpy:240 Нет, не могу…"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Нет, не могу…" timeout 60.0
        assert "Нет, не могу…"
    testcase d_0673:
        description "chapters/3/script-ch3_6.rpy:243 …"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0674:
        description "chapters/3/script-ch3_6.rpy:246 Это вредно для Харуны. Столько народу — и бо"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Харуне это только во вред. Разве тут поправишься, когда вокруг столько народу?" timeout 60.0
        assert "Харуне это только во вред. Разве тут поправишься, когда вокруг столько народу?"
    testcase d_0675:
        description "chapters/3/script-ch3_6.rpy:249 Так что пока Харуна болеет, Дорогому стоит х"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Так что, пока Харуна болеет, хотя бы ты, Дорогой, мог бы составить мне компанию у меня в комнате…" timeout 60.0
        assert "Так что, пока Харуна болеет, хотя бы ты, Дорогой, мог бы составить мне компанию у меня в комнате…"
    testcase d_0676:
        description "chapters/3/script-ch3_6.rpy:252 Но я ведь фамильяр Луизы…"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Но я ведь фамильяр Луизы…" timeout 60.0
        assert "Но я ведь фамильяр Луизы…"
    testcase d_0677:
        description "chapters/3/script-ch3_6.rpy:255 Если днём ты исправно служишь Луизе — ей тог"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Будешь днём исправно служить Луизе. Разве этого мало?" timeout 60.0
        assert "Будешь днём исправно служить Луизе. Разве этого мало?"
    testcase d_0678:
        description "chapters/3/script-ch3_6.rpy:258 …"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0679:
        description "chapters/3/script-ch3_6.rpy:261 Она даже не отвечает…"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Она даже не отвечает…" timeout 60.0
        assert "Она даже не отвечает…"
    testcase d_0680:
        description "chapters/3/script-ch3_6.rpy:264 То, что Луиза молчит, значит, она согласна. "
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Раз Луиза молчит, значит, она наверняка не против." timeout 60.0
        assert "Раз Луиза молчит, значит, она наверняка не против."
    testcase d_0681:
        description "chapters/3/script-ch3_6.rpy:267 Ха, а-ха-ха… И что мне теперь делать…?"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Ха, а-ха-ха… И что мне теперь делать…?" timeout 60.0
        assert "Ха, а-ха-ха… И что мне теперь делать…?"
    testcase d_0682:
        description "chapters/3/script-ch3_6.rpy:270 Дорогой, ты, случаем, из тех, кому такое не "
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Дорогой, неужели тебе такое не нравится? Скажи прямо, здесь и сейчас." timeout 60.0
        assert "Дорогой, неужели тебе такое не нравится? Скажи прямо, здесь и сейчас."
    testcase d_0683:
        description "chapters/3/script-ch3_6.rpy:273 Э-ээ…"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Э-ээ…" timeout 60.0
        assert "Э-ээ…"
    testcase d_0684:
        description "chapters/3/script-ch3_6.rpy:279 Не нравится? Да что ты, ничего подобного!"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Не нравится? Да что ты, ничего подобного!" timeout 60.0
        assert "Не нравится? Да что ты, ничего подобного!"
    testcase d_0685:
        description "chapters/3/script-ch3_6.rpy:282 Са-а-айто…"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Са-а-айто…" timeout 60.0
        assert "Са-а-айто…"
    testcase d_0686:
        description "chapters/3/script-ch3_6.rpy:288 Н-нет, Луиза. Я просто объективно ответил от"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Н-нет, Луиза. Я просто объективно ответил от имени всех мужчин. Это не моё личное мнение." timeout 60.0
        assert "Н-нет, Луиза. Я просто объективно ответил от имени всех мужчин. Это не моё личное мнение."
    testcase d_0687:
        description "chapters/3/script-ch3_6.rpy:291 Понятно. Значит, Сайто может перестать быть "
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "А-а, значит, ты не против перестать быть мужчиной, Сайто? Ясно." timeout 60.0
        assert "А-а, значит, ты не против перестать быть мужчиной, Сайто? Ясно."
    testcase d_0688:
        description "chapters/3/script-ch3_6.rpy:294 Н-нет, погоди! Тайм-аут!"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Н-нет, погоди! Тайм-аут!" timeout 60.0
        assert "Н-нет, погоди! Тайм-аут!"
    testcase d_0689:
        description "chapters/3/script-ch3_6.rpy:301 Дело не в груди, скорее… в другом, ну, как б"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Дело не в груди, скорее… в другом, ну, как бы, это…" timeout 60.0
        assert "Дело не в груди, скорее… в другом, ну, как бы, это…"
    testcase d_0690:
        description "chapters/3/script-ch3_6.rpy:304 Ну, Дорогой. Будь честнее — я бы многому теб"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Ну что ты, Дорогой, можешь говорить откровенно. Я бы тебя столькому научила…" timeout 60.0
        assert "Ну что ты, Дорогой, можешь говорить откровенно. Я бы тебя столькому научила…"
    testcase d_0691:
        description "chapters/3/script-ch3_6.rpy:310 А-а, понятно…"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "А-а, понятно…" timeout 60.0
        assert "А-а, понятно…"
    testcase d_0692:
        description "chapters/3/script-ch3_6.rpy:313 Грр…"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Грр…" timeout 60.0
        assert "Грр…"
    testcase d_0693:
        description "chapters/3/script-ch3_6.rpy:319 …"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0694:
        description "chapters/3/script-ch3_6.rpy:325 …"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0695:
        description "chapters/3/script-ch3_6.rpy:331 …Ой! Как же они все на меня зыркают…"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "…Ой! Как же они все на меня зыркают…" timeout 60.0
        assert "…Ой! Как же они все на меня зыркают…"
    testcase d_0696:
        description "chapters/3/script-ch3_6.rpy:334 …Извращенец."
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "…Извращенец." timeout 60.0
        assert "…Извращенец."
    testcase d_0697:
        description "chapters/3/script-ch3_6.rpy:341 Я не смотрю на людей по груди, честное слово"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Я же не сужу о людях по размеру груди." timeout 60.0
        assert "Я же не сужу о людях по размеру груди."
    testcase d_0698:
        description "chapters/3/script-ch3_6.rpy:344 Сайто…"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Сайто…" timeout 60.0
        assert "Сайто…"
    testcase d_0699:
        description "chapters/3/script-ch3_6.rpy:347 Хирага-кун…"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Хирага-кун…" timeout 60.0
        assert "Хирага-кун…"
    testcase d_0700:
        description "chapters/3/script-ch3_6.rpy:352 …Я рада. Ты первый, кто так сказал мне, Доро"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "…Как приятно. Ты первый, кто мне такое сказал, Дорогой…" timeout 60.0
        assert "…Как приятно. Ты первый, кто мне такое сказал, Дорогой…"
    testcase d_0701:
        description "chapters/3/script-ch3_6.rpy:358 Все парни, что пристают ко мне, смотрят в пе"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "А то всем, кто за мной ухаживал, по-моему, в первую очередь нужна была моя грудь." timeout 60.0
        assert "А то всем, кто за мной ухаживал, по-моему, в первую очередь нужна была моя грудь."
    testcase d_0702:
        description "chapters/3/script-ch3_6.rpy:361 Ну, это…"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "Ну, это…" timeout 60.0
        assert "Ну, это…"
    testcase d_0703:
        description "chapters/3/script-ch3_6.rpy:370 Неважно. Раз уж так — я буду любить тебя ещё"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "Неважно. Раз уж так — я буду любить тебя ещё больше, Дорогой." timeout 60.0
        assert "Неважно. Раз уж так — я буду любить тебя ещё больше, Дорогой."
    testcase d_0704:
        description "chapters/3/script-ch3_6.rpy:376 М-мф, фгх… Я же з-задыхаюсь… Воздуха…"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "М-мф, фгх… Я же з-задыхаюсь… Воздуха…" timeout 60.0
        assert "М-мф, фгх… Я же з-задыхаюсь… Воздуха…"
    testcase d_0705:
        description "chapters/3/script-ch3_6.rpy:379 Н-ну…"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "Н-ну…" timeout 60.0
        assert "Н-ну…"
    testcase d_0706:
        description "chapters/3/script-ch3_6.rpy:382 Кирхе, хватит! Я замолкаю — и вы тут флиртуе"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "Кирхе, да хватит уже! Я молчу, а ты всё с ним милуешься!" timeout 60.0
        assert "Кирхе, да хватит уже! Я молчу, а ты всё с ним милуешься!"
    testcase d_0707:
        description "chapters/3/script-ch3_6.rpy:385 Ой, да неужели ты завидуешь?"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "Ой, да неужели ты завидуешь?" timeout 60.0
        assert "Ой, да неужели ты завидуешь?"
    testcase d_0708:
        description "chapters/3/script-ch3_6.rpy:388 К-кто это тут кому завидует…?!"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "К-кто это тут кому завидует…?!" timeout 60.0
        assert "К-кто это тут кому завидует…?!"
    testcase d_0709:
        description "chapters/3/script-ch3_6.rpy:391 Дорогой любит большую грудь. У тебя её, разу"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "Дорогой любит большую грудь. А у тебя её, понятное дело, нет. Вот ты и завидуешь, да?" timeout 60.0
        assert "Дорогой любит большую грудь. А у тебя её, понятное дело, нет. Вот ты и завидуешь, да?"
    testcase d_0710:
        description "chapters/3/script-ch3_6.rpy:394 Чтооо…!"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "Чтооо…!" timeout 60.0
        assert "Чтооо…!"
    testcase d_0711:
        description "chapters/3/script-ch3_6.rpy:412 Са-а-айто… Сколько ещё это будет продолжатьс"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "Са-а-айто… И долго ты ещё так собираешься стоять?" timeout 60.0
        assert "Са-а-айто… И долго ты ещё так собираешься стоять?"
    testcase d_0712:
        description "chapters/3/script-ch3_6.rpy:415 И-и-и! Теперь она на меня переключилась!"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "И-и-и! Теперь она на меня переключилась!" timeout 60.0
        assert "И-и-и! Теперь она на меня переключилась!"
    testcase d_0713:
        description "chapters/3/script-ch3_6.rpy:418 П-прости, Кирхе. Отпусти уже!"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "П-прости, Кирхе. Отпусти уже!" timeout 60.0
        assert "П-прости, Кирхе. Отпусти уже!"
    testcase d_0714:
        description "chapters/3/script-ch3_6.rpy:424 Ну вот… А я так хотела ещё немного пообнимать тебя, Дорогой…"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "Ну вот… А я так хотела ещё немного пообнимать тебя, Дорогой…" timeout 60.0
        assert "Ну вот… А я так хотела ещё немного пообнимать тебя, Дорогой…"
    testcase d_0715:
        description "chapters/3/script-ch3_6.rpy:430 Кирхе сказала, что это стратегия, я терпела "
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "Ты сказала, что это часть плана, Кирхе. Я терпела, терпела… Но с меня хватит!" timeout 60.0
        assert "Ты сказала, что это часть плана, Кирхе. Я терпела, терпела… Но с меня хватит!"
    testcase d_0716:
        description "chapters/3/script-ch3_6.rpy:436 Та дуэль — мы её замяли, но, кажется, пришло"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "Мы так и не закончили ту дуэль. Похоже, пора выяснить, кто из нас сильнее!" timeout 60.0
        assert "Мы так и не закончили ту дуэль. Похоже, пора выяснить, кто из нас сильнее!"
    testcase d_0717:
        description "chapters/3/script-ch3_6.rpy:442 Ой? Дуэль — я всегда не против. Что, прямо с"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "Ах, дуэль? Я всегда готова. Хочешь, прямо сейчас?" timeout 60.0
        assert "Ах, дуэль? Я всегда готова. Хочешь, прямо сейчас?"
    testcase d_0718:
        description "chapters/3/script-ch3_6.rpy:448 Только этого и ждала!"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "Только этого и ждала!" timeout 60.0
        assert "Только этого и ждала!"
    testcase d_0719:
        description "chapters/3/script-ch3_6.rpy:454 Вам обоим нельзя! Дуэли между дворянами запр"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "Остановитесь, прошу вас обеих! Дуэли между дворянами запрещены!" timeout 60.0
        assert "Остановитесь, прошу вас обеих! Дуэли между дворянами запрещены!"
    testcase d_0720:
        description "chapters/3/script-ch3_6.rpy:460 Это не поединок дворян. Я дерусь за честь де"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "А мы и не собираемся драться как дворянки! Мы защищаем свою девичью честь, так что нам можно!" timeout 60.0
        assert "А мы и не собираемся драться как дворянки! Мы защищаем свою девичью честь, так что нам можно!"
    testcase d_0721:
        description "chapters/3/script-ch3_6.rpy:463 Да что вы такое говорите, мадемуазель Вальер?!"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "Да что вы такое говорите, мадемуазель Вальер?!" timeout 60.0
        assert "Да что вы такое говорите, мадемуазель Вальер?!"
    testcase d_0722:
        description "chapters/3/script-ch3_6.rpy:469 Сайто-сан, вы тоже уговорите их отменить дуэ"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "Сайто-сан, хоть вы скажите им, чтобы они не дрались!" timeout 60.0
        assert "Сайто-сан, хоть вы скажите им, чтобы они не дрались!"
    testcase d_0723:
        description "chapters/3/script-ch3_6.rpy:475 М-да…"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "М-да…" timeout 60.0
        assert "М-да…"
    testcase d_0724:
        description "chapters/3/script-ch3_7.rpy:23 Но они всё равно меня не слушают."
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "Но они всё равно меня не слушают." timeout 60.0
        assert "Но они всё равно меня не слушают."
    testcase d_0725:
        description "chapters/3/script-ch3_7.rpy:29 Но вы же не узнаете, пока не попробуете!"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "Но вы же не узнаете, пока не попробуете!" timeout 60.0
        assert "Но вы же не узнаете, пока не попробуете!"
    testcase d_0726:
        description "chapters/3/script-ch3_7.rpy:35 Ладно уж…"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "Ладно уж…" timeout 60.0
        assert "Ладно уж…"
    testcase d_0727:
        description "chapters/3/script-ch3_7.rpy:41 Луиза, откажись от дуэли! А если тебя ранят?"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "Луиза, откажись от дуэли! А если тебя ранят?" timeout 60.0
        assert "Луиза, откажись от дуэли! А если тебя ранят?"
    testcase d_0728:
        description "chapters/3/script-ch3_7.rpy:47 Ранюсь? Ты, мой-то фамильяр, думаешь, что я "
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "Меня ранят? Ты же мой фамильяр! Неужели ты думаешь, что я проиграю?" timeout 60.0
        assert "Меня ранят? Ты же мой фамильяр! Неужели ты думаешь, что я проиграю?"
    testcase d_0729:
        description "chapters/3/script-ch3_7.rpy:53 Н-нет, я не это имел в виду…"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "Н-нет, я не это имел в виду…" timeout 60.0
        assert "Н-нет, я не это имел в виду…"
    testcase d_0730:
        description "chapters/3/script-ch3_7.rpy:56 И вообще — ты хоть понимаешь, из-за чего всё"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "И вообще, ты хоть понимаешь, из-за чего всё это началось?" timeout 60.0
        assert "И вообще, ты хоть понимаешь, из-за чего всё это началось?"
    testcase d_0731:
        description "chapters/3/script-ch3_7.rpy:62 Э-ээ… размер груди?"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "Э-ээ… размер груди?" timeout 60.0
        assert "Э-ээ… размер груди?"
    testcase d_0732:
        description "chapters/3/script-ch3_7.rpy:68 Идиот! Не лезь, Сайто!"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "Идиот! Не лезь, Сайто!" timeout 60.0
        assert "Идиот! Не лезь, Сайто!"
    testcase d_0733:
        description "chapters/3/script-ch3_7.rpy:77 Д-да…"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "Д-да…" timeout 60.0
        assert "Д-да…"
    testcase d_0734:
        description "chapters/3/script-ch3_7.rpy:83 Сайто-сан, дурак…"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "Сайто-сан, дурак…" timeout 60.0
        assert "Сайто-сан, дурак…"
    testcase d_0735:
        description "chapters/3/script-ch3_7.rpy:92 Чего-о?!"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "Чего-о?!" timeout 60.0
        assert "Чего-о?!"
    testcase d_0736:
        description "chapters/3/script-ch3_7.rpy:103 Девушкам не пристало драться на дуэли."
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "Девушкам не пристало драться на дуэли." timeout 60.0
        assert "Девушкам не пристало драться на дуэли."
    testcase d_0737:
        description "chapters/3/script-ch3_7.rpy:109 Верно! Дуэли — это плохо."
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "Верно! Дуэли — это плохо." timeout 60.0
        assert "Верно! Дуэли — это плохо."
    testcase d_0738:
        description "chapters/3/script-ch3_7.rpy:118 Луиза, прекрати дуэль! Хорошего от неё не бу"
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "Луиза, откажись от дуэли! Ну что тебе это даст?" timeout 60.0
        assert "Луиза, откажись от дуэли! Ну что тебе это даст?"
    testcase d_0739:
        description "chapters/3/script-ch3_7.rpy:124 Знаешь, если уж на то пошло, во всём виноват…"
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "Знаешь, если уж на то пошло, во всём виноват…" timeout 60.0
        assert "Знаешь, если уж на то пошло, во всём виноват…"
    testcase d_0740:
        description "chapters/3/script-ch3_7.rpy:133 …Нет. Дело не только в этом."
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "…Нет. Дело не только в этом." timeout 60.0
        assert "…Нет. Дело не только в этом."
    testcase d_0741:
        description "chapters/3/script-ch3_7.rpy:139 Ещё до твоего прихода, Сайто, я знала: с Кир"
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "Ещё до твоего прихода, Сайто, я знала: с Кирхе надо разобраться раз и навсегда. Так что помолчи." timeout 60.0
        assert "Ещё до твоего прихода, Сайто, я знала: с Кирхе надо разобраться раз и навсегда. Так что помолчи."
    testcase d_0742:
        description "chapters/3/script-ch3_7.rpy:145 …Не выходит. Значит, их ссора уходила корням"
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "…Не вышло. Кто бы мог подумать, что они так давно враждуют." timeout 60.0
        assert "…Не вышло. Кто бы мог подумать, что они так давно враждуют."
    testcase d_0743:
        description "chapters/3/script-ch3_7.rpy:156 А если дать им сразиться, пока обе не будут "
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "А что, если дать им выяснить отношения?" timeout 60.0
        assert "А что, если дать им выяснить отношения?"
    testcase d_0744:
        description "chapters/3/script-ch3_7.rpy:162 Сайто-сан, как вы можете…"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "Сайто-сан, как вы можете…" timeout 60.0
        assert "Сайто-сан, как вы можете…"
    testcase d_0745:
        description "chapters/3/script-ch3_7.rpy:168 Пока обе не будут довольны, дурные чувства н"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "Пока они как следует не выяснят отношения, так и будут друг на друга зуб точить, разве нет?" timeout 60.0
        assert "Пока они как следует не выяснят отношения, так и будут друг на друга зуб точить, разве нет?"
    testcase d_0746:
        description "chapters/3/script-ch3_7.rpy:174 Но это же дуэль между дворянами. Можно серьё"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "Но это же дуэль между дворянами! Тут одними ранами дело не обойдётся…" timeout 60.0
        assert "Но это же дуэль между дворянами! Тут одними ранами дело не обойдётся…"
    testcase d_0747:
        description "chapters/3/script-ch3_7.rpy:180 Ммм…"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "Ммм…" timeout 60.0
        assert "Ммм…"
    testcase d_0748:
        description "chapters/3/script-ch3_7.rpy:186 Слушайте, вы двое — всё-таки, может, не стои"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "Эй, вы двое… Может, всё-таки обойдётесь без дуэли…" timeout 60.0
        assert "Эй, вы двое… Может, всё-таки обойдётесь без дуэли…"
    testcase d_0749:
        description "chapters/3/script-ch3_7.rpy:192 Помолчи, Сайто! Мы уже решили драться!"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "Помолчи, Сайто! Мы уже решили драться!" timeout 60.0
        assert "Помолчи, Сайто! Мы уже решили драться!"
    testcase d_0750:
        description "chapters/3/script-ch3_7.rpy:198 Ну что ж, всё. Унять их я явно не смогу."
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "Ну что ж, всё. Унять их я явно не смогу." timeout 60.0
        assert "Ну что ж, всё. Унять их я явно не смогу."
    testcase d_0751:
        description "chapters/3/script-ch3_7.rpy:209 Слушай, Кирхе. Зеваки орут — не выйдем наруж"
        $ qa_reset_state()
        run Jump("ch3_7_196")
        advance until "Слушай, Кирхе, тут нам покоя не дадут. Может, выйдем?" timeout 60.0
        assert "Слушай, Кирхе, тут нам покоя не дадут. Может, выйдем?"
    testcase d_0752:
        description "chapters/3/script-ch3_7.rpy:212 Конечно. Жалко ведь комнату разнести."
        $ qa_reset_state()
        run Jump("ch3_7_196")
        advance until "Конечно. Жалко ведь комнату разнести." timeout 60.0
        assert "Конечно. Жалко ведь комнату разнести."
    testcase d_0753:
        description "chapters/3/script-ch3_7.rpy:218 Хмф! Наговорись, пока можешь!"
        $ qa_reset_state()
        run Jump("ch3_7_196")
        advance until "Хмф! Наговорись, пока можешь!" timeout 60.0
        assert "Хмф! Наговорись, пока можешь!"
    testcase d_0754:
        description "chapters/3/script-ch3_7.rpy:225 Постойте! Ну подожди-и-ите же!"
        $ qa_reset_state()
        run Jump("ch3_7_196")
        advance until "Постойте! Ну подожди-и-ите же!" timeout 60.0
        assert "Постойте! Ну подожди-и-ите же!"
    testcase d_0755:
        description "chapters/3/script-ch3_7.rpy:242 Слушай, Хирага-кун… Они собирались драться —"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Слушай, Хирага-кун… Они ведь сказали, что будут драться на дуэли. С ними всё будет в порядке?" timeout 60.0
        assert "Слушай, Хирага-кун… Они ведь сказали, что будут драться на дуэли. С ними всё будет в порядке?"
    testcase d_0756:
        description "chapters/3/script-ch3_7.rpy:248 Нет, не нормально. Только вот как их останов"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Вряд ли. И как мне их остановить…" timeout 60.0
        assert "Вряд ли. И как мне их остановить…"
    testcase d_0757:
        description "chapters/3/script-ch3_7.rpy:254 И всё же — не верится, что они всерьёз собир"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "И всё-таки не верится, что они и правда решили драться на дуэли…" timeout 60.0
        assert "И всё-таки не верится, что они и правда решили драться на дуэли…"
    testcase d_0758:
        description "chapters/3/script-ch3_7.rpy:257 Они и до моего прихода не ладили — может, вс"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Они и до моего прихода не ладили — может, всё просто накопилось." timeout 60.0
        assert "Они и до моего прихода не ладили — может, всё просто накопилось."
    testcase d_0759:
        description "chapters/3/script-ch3_7.rpy:260 Т-так вот как…"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Т-так вот как…" timeout 60.0
        assert "Т-так вот как…"
    testcase d_0760:
        description "chapters/3/script-ch3_7.rpy:266 …Нет."
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "…Нет." timeout 60.0
        assert "…Нет."
    testcase d_0761:
        description "chapters/3/script-ch3_7.rpy:272 Ха?"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0762:
        description "chapters/3/script-ch3_7.rpy:278 Это всё из-за тебя."
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Это всё из-за тебя." timeout 60.0
        assert "Это всё из-за тебя."
    testcase d_0763:
        description "chapters/3/script-ch3_7.rpy:284 А? Почему я!?"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "А? Почему я!?" timeout 60.0
        assert "А? Почему я!?"
    testcase d_0764:
        description "chapters/3/script-ch3_7.rpy:289 …"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0765:
        description "chapters/3/script-ch3_7.rpy:295 Да скажи ты хоть что-нибудь!"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Да скажи ты хоть что-нибудь!" timeout 60.0
        assert "Да скажи ты хоть что-нибудь!"
    testcase d_0766:
        description "chapters/3/script-ch3_7.rpy:298 И ещё…"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "И ещё…" timeout 60.0
        assert "И ещё…"
    testcase d_0767:
        description "chapters/3/script-ch3_7.rpy:304 Я-я?"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Я-я?" timeout 60.0
        assert "Я-я?"
    testcase d_0768:
        description "chapters/3/script-ch3_7.rpy:310 Ты… слишком упрямая."
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Ты… слишком упрямая." timeout 60.0
        assert "Ты… слишком упрямая."
    testcase d_0769:
        description "chapters/3/script-ch3_7.rpy:316 …"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0770:
        description "chapters/3/script-ch3_7.rpy:322 Погоди, Табита, что значит «слишком упрямая»? Ты о чём?"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Погоди, Табита, что значит «слишком упрямая»? Ты о чём?" timeout 60.0
        assert "Погоди, Табита, что значит «слишком упрямая»? Ты о чём?"
    testcase d_0771:
        description "chapters/3/script-ch3_7.rpy:327 …"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0772:
        description "chapters/3/script-ch3_7.rpy:333 Слушай, Хирага-кун… Мне надо кое за что изви"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Слушай, Хирага-кун… Мне надо кое за что извиниться." timeout 60.0
        assert "Слушай, Хирага-кун… Мне надо кое за что извиниться."
    testcase d_0773:
        description "chapters/3/script-ch3_7.rpy:339 С чего это ты вдруг…"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "С чего это ты вдруг…" timeout 60.0
        assert "С чего это ты вдруг…"
    testcase d_0774:
        description "chapters/3/script-ch3_7.rpy:345 Ты всё это время меня выхаживал… но на самом"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Ты всё это время за мной ухаживал… А я ведь соврала, что болею." timeout 60.0
        assert "Ты всё это время за мной ухаживал… А я ведь соврала, что болею."
    testcase d_0775:
        description "chapters/3/script-ch3_7.rpy:351 А? Ты притворялась? …Правда?"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "А? Ты притворялась? …Правда?" timeout 60.0
        assert "А? Ты притворялась? …Правда?"
    testcase d_0776:
        description "chapters/3/script-ch3_7.rpy:354 Да, правда… В первый день мне и впрямь было "
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Да, правда… В первый день мне и впрямь было плохо…" timeout 60.0
        assert "Да, правда… В первый день мне и впрямь было плохо…"
    testcase d_0777:
        description "chapters/3/script-ch3_7.rpy:357 А уже на следующий день стало удивительно ле"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "А уже на следующий день мне стало так хорошо, что я сама удивилась…" timeout 60.0
        assert "А уже на следующий день мне стало так хорошо, что я сама удивилась…"
    testcase d_0778:
        description "chapters/3/script-ch3_7.rpy:360 Но ты был ко мне такой добрый, Хирага-кун… И"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Но ты так заботился обо мне, Хирага-кун… А я этим воспользовалась…" timeout 60.0
        assert "Но ты так заботился обо мне, Хирага-кун… А я этим воспользовалась…"
    testcase d_0779:
        description "chapters/3/script-ch3_7.rpy:366 Вот как…"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0780:
        description "chapters/3/script-ch3_7.rpy:369 Прости, Хирага-кун."
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Прости, Хирага-кун." timeout 60.0
        assert "Прости, Хирага-кун."
    testcase d_0781:
        description "chapters/3/script-ch3_7.rpy:378 Прости, я немного в шоке…"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Прости, я немного в шоке…" timeout 60.0
        assert "Прости, я немного в шоке…"
    testcase d_0782:
        description "chapters/3/script-ch3_7.rpy:382 Хирага-кун, прости…"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Хирага-кун, прости…" timeout 60.0
        assert "Хирага-кун, прости…"
    testcase d_0783:
        description "chapters/3/script-ch3_7.rpy:388 Да я и сам виноват. Мог бы и заметить."
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Да я и сам виноват. Мог бы и заметить." timeout 60.0
        assert "Да я и сам виноват. Мог бы и заметить."
    testcase d_0784:
        description "chapters/3/script-ch3_7.rpy:391 Прости меня, пожалуйста."
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Прости меня, пожалуйста." timeout 60.0
        assert "Прости меня, пожалуйста."
    testcase d_0785:
        description "chapters/3/script-ch3_7.rpy:402 Всё равно я рад, что ты не была больна."
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Всё равно я рад, что ты не была больна." timeout 60.0
        assert "Всё равно я рад, что ты не была больна."
    testcase d_0786:
        description "chapters/3/script-ch3_7.rpy:406 …Ты не злишься?"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "…Ты не злишься?" timeout 60.0
        assert "…Ты не злишься?"
    testcase d_0787:
        description "chapters/3/script-ch3_7.rpy:409 Мм, немного. Но мне всё равно приятнее, что "
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Ну, немного. Но я куда больше рад тому, что ты здорова, Харуна." timeout 60.0
        assert "Ну, немного. Но я куда больше рад тому, что ты здорова, Харуна."
    testcase d_0788:
        description "chapters/3/script-ch3_7.rpy:415 В конце концов, здоровье лучше болезни — все"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Как ни крути, а быть здоровым лучше, чем болеть." timeout 60.0
        assert "Как ни крути, а быть здоровым лучше, чем болеть."
    testcase d_0789:
        description "chapters/3/script-ch3_7.rpy:421 Хирага-кун…"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Хирага-кун…" timeout 60.0
        assert "Хирага-кун…"
    testcase d_0790:
        description "chapters/3/script-ch3_7.rpy:434 Не переживай из-за меня."
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Не переживай из-за меня." timeout 60.0
        assert "Не переживай из-за меня."
    testcase d_0791:
        description "chapters/3/script-ch3_7.rpy:437 Я ведь ухаживал за тобой и приглядывал не то"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Я ведь заботился о тебе не только потому, что ты болела." timeout 60.0
        assert "Я ведь заботился о тебе не только потому, что ты болела."
    testcase d_0792:
        description "chapters/3/script-ch3_7.rpy:443 Ты мне не чужая. Я бы приглядывал за тобой, "
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Ты мне не чужая. Думаю, я бы и так о тебе позаботился." timeout 60.0
        assert "Ты мне не чужая. Думаю, я бы и так о тебе позаботился."
    testcase d_0793:
        description "chapters/3/script-ch3_7.rpy:449 Хирага-кун…"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "Хирага-кун…" timeout 60.0
        assert "Хирага-кун…"
    testcase d_0794:
        description "chapters/3/script-ch3_7.rpy:459 Так вот… Случайно ли Сиеста нагревала комнат"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "Так вот почему Сиеста устроила в комнате такую жарищу, а Кирхе тебя подначивала…?" timeout 60.0
        assert "Так вот почему Сиеста устроила в комнате такую жарищу, а Кирхе тебя подначивала…?"
    testcase d_0795:
        description "chapters/3/script-ch3_7.rpy:463 Наверное, чтобы я призналась, что притворяла"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "Думаю, они хотели, чтобы я призналась, что притворяюсь. Но я упёрлась…" timeout 60.0
        assert "Думаю, они хотели, чтобы я призналась, что притворяюсь. Но я упёрлась…"
    testcase d_0796:
        description "chapters/3/script-ch3_7.rpy:469 Вот как… Тогда, как сказала Табита, виноват "
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "Понятно… Значит, Табита права. Сам виноват, что не заметил, как ты притворяешься." timeout 60.0
        assert "Понятно… Значит, Табита права. Сам виноват, что не заметил, как ты притворяешься."
    testcase d_0797:
        description "chapters/3/script-ch3_7.rpy:475 Нет, Хирага-кун, тут не ты виноват. Виновата"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "Нет, Хирага-кун, тут не ты виноват. Виновата я — пользовалась твоей добротой, притворяясь больной…" timeout 60.0
        assert "Нет, Хирага-кун, тут не ты виноват. Виновата я — пользовалась твоей добротой, притворяясь больной…"
    testcase d_0798:
        description "chapters/3/script-ch3_7.rpy:481 Слушай, Табита — я единственный, кто не поня"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "Слушай, Табита — я единственный, кто не понял, что Харуна притворяется?" timeout 60.0
        assert "Слушай, Табита — я единственный, кто не понял, что Харуна притворяется?"
    testcase d_0799:
        description "chapters/3/script-ch3_7.rpy:487 …Только ты."
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "…Только ты." timeout 60.0
        assert "…Только ты."
    testcase d_0800:
        description "chapters/3/script-ch3_7.rpy:493 Вот оно что…"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "Вот оно что…" timeout 60.0
        assert "Вот оно что…"
    testcase d_0801:
        description "chapters/3/script-ch3_7.rpy:499 Торопись."
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "Торопись." timeout 60.0
        assert "Торопись."
    testcase d_0802:
        description "chapters/3/script-ch3_7.rpy:505 Торопись, это… А, точно! Надо немедленно ост"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "Куда торопиться… А, точно! Надо скорее остановить Луизу и Кирхе!" timeout 60.0
        assert "Куда торопиться… А, точно! Надо скорее остановить Луизу и Кирхе!"
    testcase d_0803:
        description "chapters/3/script-ch3_7.rpy:519 Слушай, идти останавливать Луизу и остальных"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Слушай, остановить дуэль — это хорошо. А ты хоть знаешь, где Луиза-сан и Кирхе будут драться?" timeout 60.0
        assert "Слушай, остановить дуэль — это хорошо. А ты хоть знаешь, где Луиза-сан и Кирхе будут драться?"
    testcase d_0804:
        description "chapters/3/script-ch3_7.rpy:525 Наверное, во дворе."
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Наверное, во дворе." timeout 60.0
        assert "Наверное, во дворе."
    testcase d_0805:
        description "chapters/3/script-ch3_7.rpy:531 Наверное… Ладно, как их остановим?"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Наверное… Ладно, как их остановим?" timeout 60.0
        assert "Наверное… Ладно, как их остановим?"
    testcase d_0806:
        description "chapters/3/script-ch3_7.rpy:537 Не волнуйся. Магию остановлю я. Вы — объясня"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Не волнуйтесь. Я остановлю заклинания. А вы всё объясните." timeout 60.0
        assert "Не волнуйтесь. Я остановлю заклинания. А вы всё объясните."
    testcase d_0807:
        description "chapters/3/script-ch3_7.rpy:543 Понял."
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Понял." timeout 60.0
        assert "Понял."
    testcase d_0808:
        description "chapters/3/script-ch3_7.rpy:549 Слушай, Хирага-кун."
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Слушай, Хирага-кун." timeout 60.0
        assert "Слушай, Хирага-кун."
    testcase d_0809:
        description "chapters/3/script-ch3_7.rpy:552 Что такое, Харуна?"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Что такое, Харуна?" timeout 60.0
        assert "Что такое, Харуна?"
    testcase d_0810:
        description "chapters/3/script-ch3_7.rpy:558 В конце концов, я причинила неприятности Луи"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Я доставила Луизе-сан и Сиесте-сан столько хлопот… Как думаешь, как мне теперь перед ними извиниться?" timeout 60.0
        assert "Я доставила Луизе-сан и Сиесте-сан столько хлопот… Как думаешь, как мне теперь перед ними извиниться?"
    testcase d_0811:
        description "chapters/3/script-ch3_7.rpy:567 Может, просто честно извиниться? Ты ведь не "
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Может, просто попросишь у них прощения? Ты ведь не хотела зла, Харуна. Уверен, они поймут." timeout 60.0
        assert "Может, просто попросишь у них прощения? Ты ведь не хотела зла, Харуна. Уверен, они поймут."
    testcase d_0812:
        description "chapters/3/script-ch3_7.rpy:573 Т-ты так думаешь…"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Т-ты так думаешь…" timeout 60.0
        assert "Т-ты так думаешь…"
    testcase d_0813:
        description "chapters/3/script-ch3_7.rpy:586 Не нужно извиняться."
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Не нужно извиняться." timeout 60.0
        assert "Не нужно извиняться."
    testcase d_0814:
        description "chapters/3/script-ch3_7.rpy:592 Ха?"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0815:
        description "chapters/3/script-ch3_7.rpy:598 Ты же не сделала ничего такого ужасного, вер"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Ты же не сделала ничего такого ужасного, верно? Может, и не надо?" timeout 60.0
        assert "Ты же не сделала ничего такого ужасного, верно? Может, и не надо?"
    testcase d_0816:
        description "chapters/3/script-ch3_7.rpy:604 Нет… Так нельзя. Я просто попрошу у них прощения."
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Нет… Так нельзя. Я просто попрошу у них прощения." timeout 60.0
        assert "Нет… Так нельзя. Я просто попрошу у них прощения."
    testcase d_0817:
        description "chapters/3/script-ch3_7.rpy:617 Может, угостить их чем-нибудь сладким?"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Может, угостить их чем-нибудь сладким?" timeout 60.0
        assert "Может, угостить их чем-нибудь сладким?"
    testcase d_0818:
        description "chapters/3/script-ch3_7.rpy:621 Но… У меня же нет здешних денег…"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Но… У меня же нет здешних денег…" timeout 60.0
        assert "Но… У меня же нет здешних денег…"
    testcase d_0819:
        description "chapters/3/script-ch3_7.rpy:627 А, точно…"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "А, точно…" timeout 60.0
        assert "А, точно…"
    testcase d_0820:
        description "chapters/3/script-ch3_7.rpy:633 Во-первых, не думаю, что этим передаётся иск"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "Да и как они поймут, что я правда раскаиваюсь? Лучше просто попрошу прощения." timeout 60.0
        assert "Да и как они поймут, что я правда раскаиваюсь? Лучше просто попрошу прощения."
    testcase d_0821:
        description "chapters/3/script-ch3_7.rpy:643 Ну, пока не попробуешь — не узнаешь."
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "Ну, пока не попробуешь — не узнаешь." timeout 60.0
        assert "Ну, пока не попробуешь — не узнаешь."
    testcase d_0822:
        description "chapters/3/script-ch3_7.rpy:647 …Да."
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "…Да." timeout 60.0
        assert "…Да."
    testcase d_0823:
        description "chapters/3/script-ch3_7.rpy:657 Сайто-сан, вы опоздали. Ой? Это же Харуна? В"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "Сайто-сан, что же вы так долго? Ой, Харуна-сан! А вам разве можно выходить?" timeout 60.0
        assert "Сайто-сан, что же вы так долго? Ой, Харуна-сан! А вам разве можно выходить?"
    testcase d_0824:
        description "chapters/3/script-ch3_7.rpy:663 Прости, Сиеста. Я притворялась. Поэтому я хо"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "Простите, Сиеста-сан. Я только притворялась больной. Я и у Луизы-сан хотела попросить прощения…" timeout 60.0
        assert "Простите, Сиеста-сан. Я только притворялась больной. Я и у Луизы-сан хотела попросить прощения…"
    testcase d_0825:
        description "chapters/3/script-ch3_7.rpy:669 …"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0826:
        description "chapters/3/script-ch3_7.rpy:675 Сиеста. И я тоже прошу прощения. Так что — н"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "Сиеста, я тоже виноват. Может, ты её простишь?" timeout 60.0
        assert "Сиеста, я тоже виноват. Может, ты её простишь?"
    testcase d_0827:
        description "chapters/3/script-ch3_7.rpy:681 Да что вы… Это вы меня простите за то, что я с вами так нехорошо обошлась."
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "Да что вы… Это вы меня простите за то, что я с вами так нехорошо обошлась." timeout 60.0
        assert "Да что вы… Это вы меня простите за то, что я с вами так нехорошо обошлась."
    testcase d_0828:
        description "chapters/3/script-ch3_7.rpy:687 Сиеста-сан…"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "Сиеста-сан…" timeout 60.0
        assert "Сиеста-сан…"
    testcase d_0829:
        description "chapters/3/script-ch3_7.rpy:693 …А, Сайто?! Что ты так долго?! Где пропадал?!"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "…А, Сайто?! Что ты так долго?! Где пропадал?!" timeout 60.0
        assert "…А, Сайто?! Что ты так долго?! Где пропадал?!"
    testcase d_0830:
        description "chapters/3/script-ch3_7.rpy:699 Ну… Я пришёл остановить дуэль Кирхе с тобой…"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "Как это где… Я вообще-то пришёл помешать вам с Кирхе драться. А ещё Харуна хотела извиниться…" timeout 60.0
        assert "Как это где… Я вообще-то пришёл помешать вам с Кирхе драться. А ещё Харуна хотела извиниться…"
    testcase d_0831:
        description "chapters/3/script-ch3_7.rpy:705 С Харуной потом разберёмся. Сейчас мне надо сразиться с Кирхе!"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "С Харуной потом разберёмся. Сейчас мне надо сразиться с Кирхе!" timeout 60.0
        assert "С Харуной потом разберёмся. Сейчас мне надо сразиться с Кирхе!"
    testcase d_0832:
        description "chapters/3/script-ch3_7.rpy:711 Да это же безумие."
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "Да это же безумие." timeout 60.0
        assert "Да это же безумие."
    testcase d_0833:
        description "chapters/3/script-ch3_7.rpy:717 Уже поздно."
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "Уже поздно." timeout 60.0
        assert "Уже поздно."
    testcase d_0834:
        description "chapters/3/script-ch3_7.rpy:723 И раз я, твоя хозяйка, дуэлью занята, фамиль"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "И вообще, Сайто, раз уж я, твоя хозяйка, дерусь на дуэли, ты как мой фамильяр тоже должен сражаться! Это приказ!" timeout 60.0
        assert "И вообще, Сайто, раз уж я, твоя хозяйка, дерусь на дуэли, ты как мой фамильяр тоже должен сражаться! Это приказ!"
    testcase d_0835:
        description "chapters/3/script-ch3_7.rpy:729 Серьёзно?!"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "Серьёзно?!" timeout 60.0
        assert "Серьёзно?!"
    testcase d_0836:
        description "chapters/3/script-ch3_7.rpy:735 …Ты ведь не против, Кирхе?"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "…Ты ведь не против, Кирхе?" timeout 60.0
        assert "…Ты ведь не против, Кирхе?"
    testcase d_0837:
        description "chapters/3/script-ch3_7.rpy:741 Конечно. Я даже дам вам фору. Покажите, на что способны!"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "Конечно. Я даже дам вам фору. Покажите, на что способны!" timeout 60.0
        assert "Конечно. Я даже дам вам фору. Покажите, на что способны!"
    testcase d_0838:
        description "chapters/3/script-ch3_8.rpy:27 Ха-а… ха-а… ха-а… Ну и ну — ты уже неплохо д"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Ха-а… ха-а… ха-а… Ну и ну — ты уже неплохо дерёшься, да?" timeout 60.0
        assert "Ха-а… ха-а… ха-а… Ну и ну — ты уже неплохо дерёшься, да?"
    testcase d_0839:
        description "chapters/3/script-ch3_8.rpy:30 Кирхе, ты тоже… Ха-а… ха-а… ха-а…"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Кирхе, ты тоже… Ха-а… ха-а… ха-а…" timeout 60.0
        assert "Кирхе, ты тоже… Ха-а… ха-а… ха-а…"
    testcase d_0840:
        description "chapters/3/script-ch3_8.rpy:36 Ну, как бы это сказать… Главное — дуэль конч"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Ну, как бы это сказать… Главное — дуэль кончилась, и никто не покалечился." timeout 60.0
        assert "Ну, как бы это сказать… Главное — дуэль кончилась, и никто не покалечился."
    testcase d_0841:
        description "chapters/3/script-ch3_8.rpy:42 Луиза-сан!"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Луиза-сан!" timeout 60.0
        assert "Луиза-сан!"
    testcase d_0842:
        description "chapters/3/script-ch3_8.rpy:48 Харуна! Что ты тут делаешь?"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Харуна! Что ты тут делаешь?" timeout 60.0
        assert "Харуна! Что ты тут делаешь?"
    testcase d_0843:
        description "chapters/3/script-ch3_8.rpy:54 Да она уже давно здесь."
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Да она уже давно здесь." timeout 60.0
        assert "Да она уже давно здесь."
    testcase d_0844:
        description "chapters/3/script-ch3_8.rpy:64 Из-за меня всё раздулось — я притворилась, а"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Это я во всём виновата! Я притворилась больной, и вот до чего дошло! Простите меня, пожалуйста!" timeout 60.0
        assert "Это я во всём виновата! Я притворилась больной, и вот до чего дошло! Простите меня, пожалуйста!"
    testcase d_0845:
        description "chapters/3/script-ch3_8.rpy:67 Я притворилась больной… только чтобы Хирага-"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Я притворилась больной… только потому, что хотела, чтобы Хирага-кун уделял мне побольше внимания…" timeout 60.0
        assert "Я притворилась больной… только потому, что хотела, чтобы Хирага-кун уделял мне побольше внимания…"
    testcase d_0846:
        description "chapters/3/script-ch3_8.rpy:70 Я правда… правда невозможная — делаю только "
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Я такая… такая подлая… Только и делаю, что обманываю всех…" timeout 60.0
        assert "Я такая… такая подлая… Только и делаю, что обманываю всех…"
    testcase d_0847:
        description "chapters/3/script-ch3_8.rpy:73 Хнык… Шмыг, хнык…"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Хнык… Шмыг, хнык…" timeout 60.0
        assert "Хнык… Шмыг, хнык…"
    testcase d_0848:
        description "chapters/3/script-ch3_8.rpy:76 Н-ну и что! Даже если притворно плачешь — я "
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Ч-что ещё?! Думаешь, пустила слезу и я тебе поверю?! Не на ту напала!" timeout 60.0
        assert "Ч-что ещё?! Думаешь, пустила слезу и я тебе поверю?! Не на ту напала!"
    testcase d_0849:
        description "chapters/3/script-ch3_8.rpy:79 Эй, «притворный плач» — это уже перебор… Так"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Ну уж нет, Луиза… Зря ты так. С чего ты взяла, что она притворяется?" timeout 60.0
        assert "Ну уж нет, Луиза… Зря ты так. С чего ты взяла, что она притворяется?"
    testcase d_0850:
        description "chapters/3/script-ch3_8.rpy:82 И вообще, Сайто — ты слишком легко ведёшься!"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "И вообще, Сайто — ты слишком легко ведёшься!" timeout 60.0
        assert "И вообще, Сайто — ты слишком легко ведёшься!"
    testcase d_0851:
        description "chapters/3/script-ch3_8.rpy:85 Может и так. Похоже, только ты, Дорогой, не "
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Может, и так. Похоже, только ты, Дорогой, не заметил, что она притворялась." timeout 60.0
        assert "Может, и так. Похоже, только ты, Дорогой, не заметил, что она притворялась."
    testcase d_0852:
        description "chapters/3/script-ch3_8.rpy:89 Я обожаю тебя за это, Дорогой… но слишком до"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Я за это тебя и обожаю, Дорогой… Но знаешь, быть таким добрым ко всем девушкам — в своём роде преступление." timeout 60.0
        assert "Я за это тебя и обожаю, Дорогой… Но знаешь, быть таким добрым ко всем девушкам — в своём роде преступление."
    testcase d_0853:
        description "chapters/3/script-ch3_8.rpy:92 Верно. Сайто-сан слишком добр…"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Верно. Сайто-сан слишком добр…" timeout 60.0
        assert "Верно. Сайто-сан слишком добр…"
    testcase d_0854:
        description "chapters/3/script-ch3_8.rpy:95 Хнык, шмыг… Хнык…"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Хнык, шмыг… Хнык…" timeout 60.0
        assert "Хнык, шмыг… Хнык…"
    testcase d_0855:
        description "chapters/3/script-ch3_8.rpy:104 Ничего не могу с собой поделать. Когда я вижу, что девушка плачет…"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "Ничего не могу с собой поделать. Когда я вижу, что девушка плачет…" timeout 60.0
        assert "Ничего не могу с собой поделать. Когда я вижу, что девушка плачет…"
    testcase d_0856:
        description "chapters/3/script-ch3_8.rpy:124 …мне сразу хочется её защитить."
        $ qa_reset_state()
        run Jump("ch3_8_208")
        advance until "…мне сразу хочется её защитить." timeout 60.0
        assert "…мне сразу хочется её защитить."
    testcase d_0857:
        description "chapters/3/script-ch3_8.rpy:130 Вот именно это и называется «ведёшься»! Защи"
        $ qa_reset_state()
        run Jump("ch3_8_208")
        advance until "Вот так тебя и водят за нос! Будешь заступаться за каждую, кто пустит слезу, — надолго тебя не хватит!" timeout 60.0
        assert "Вот так тебя и водят за нос! Будешь заступаться за каждую, кто пустит слезу, — надолго тебя не хватит!"
    testcase d_0858:
        description "chapters/3/script-ch3_8.rpy:136 Да я понимаю… Просто само собой выходит."
        $ qa_reset_state()
        run Jump("ch3_8_208")
        advance until "Да я понимаю… Просто само собой выходит." timeout 60.0
        assert "Да я понимаю… Просто само собой выходит."
    testcase d_0859:
        description "chapters/3/script-ch3_8.rpy:147 …мне хочется верить ей без оговорок."
        $ qa_reset_state()
        run Jump("ch3_8_209")
        advance until "…мне хочется верить ей без оговорок." timeout 60.0
        assert "…мне хочется верить ей без оговорок."
    testcase d_0860:
        description "chapters/3/script-ch3_8.rpy:153 Тогда тебя опять обманут. Можешь не сомневаться."
        $ qa_reset_state()
        run Jump("ch3_8_209")
        advance until "Тогда тебя опять обманут. Можешь не сомневаться." timeout 60.0
        assert "Тогда тебя опять обманут. Можешь не сомневаться."
    testcase d_0861:
        description "chapters/3/script-ch3_8.rpy:162 Не, думаю, очевидную фальшивку я всё-таки от"
        $ qa_reset_state()
        run Jump("ch3_8_209")
        advance until "Ну, если она явно притворяется, я-то уж, наверное, замечу." timeout 60.0
        assert "Ну, если она явно притворяется, я-то уж, наверное, замечу."
    testcase d_0862:
        description "chapters/3/script-ch3_8.rpy:165 Не заметишь."
        $ qa_reset_state()
        run Jump("ch3_8_209")
        advance until "Не заметишь." timeout 60.0
        assert "Не заметишь."
    testcase d_0863:
        description "chapters/3/script-ch3_8.rpy:176 …меня аж дрожь пробирает."
        $ qa_reset_state()
        run Jump("ch3_8_210")
        advance until "…меня аж дрожь пробирает." timeout 60.0
        assert "…меня аж дрожь пробирает."
    testcase d_0864:
        description "chapters/3/script-ch3_8.rpy:182 Э-эм… ты это серьёзно?"
        $ qa_reset_state()
        run Jump("ch3_8_210")
        advance until "Э-эм… ты это серьёзно?" timeout 60.0
        assert "Э-эм… ты это серьёзно?"
    testcase d_0865:
        description "chapters/3/script-ch3_8.rpy:191 Шучу! Это шутка!! Не принимай всерьёз!"
        $ qa_reset_state()
        run Jump("ch3_8_210")
        advance until "Шучу! Это шутка!! Не принимай всерьёз!" timeout 60.0
        assert "Шучу! Это шутка!! Не принимай всерьёз!"
    testcase d_0866:
        description "chapters/3/script-ch3_8.rpy:197 …Извращенец."
        $ qa_reset_state()
        run Jump("ch3_8_210")
        advance until "…Извращенец." timeout 60.0
        assert "…Извращенец."
    testcase d_0867:
        description "chapters/3/script-ch3_8.rpy:212 Это из-за тебя, Сайто — я так и не поняла, ч"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Вот поэтому ты до самого конца и не понимал, что Харуна притворяется, Сайто!" timeout 60.0
        assert "Вот поэтому ты до самого конца и не понимал, что Харуна притворяется, Сайто!"
    testcase d_0868:
        description "chapters/3/script-ch3_8.rpy:218 Харуна хотела обмануть всех нас… только чтоб"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Харуна пыталась всех нас обмануть, лишь бы ты достался ей одной!" timeout 60.0
        assert "Харуна пыталась всех нас обмануть, лишь бы ты достался ей одной!"
    testcase d_0869:
        description "chapters/3/script-ch3_8.rpy:221 Ну почему до тебя такие простые вещи не доходят?!"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Ну почему до тебя такие простые вещи не доходят?!" timeout 60.0
        assert "Ну почему до тебя такие простые вещи не доходят?!"
    testcase d_0870:
        description "chapters/3/script-ch3_8.rpy:227 Понимаю, ты злишься, Луиза. Но выслушай меня"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Понимаю, ты злишься, Луиза. Но выслушай меня." timeout 60.0
        assert "Понимаю, ты злишься, Луиза. Но выслушай меня."
    testcase d_0871:
        description "chapters/3/script-ch3_8.rpy:233 Н-ну и что… Вдруг такую серьёзную рожу нажил"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Ч-что такое… Ты чего это вдруг такой серьёзный?!" timeout 60.0
        assert "Ч-что такое… Ты чего это вдруг такой серьёзный?!"
    testcase d_0872:
        description "chapters/3/script-ch3_8.rpy:236 Я тоже пришёл в этот незнакомый мир из своег"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Я ведь тоже попал из нашего мира в совершенно незнакомый. Так что я хорошо понимаю Харуну." timeout 60.0
        assert "Я ведь тоже попал из нашего мира в совершенно незнакомый. Так что я хорошо понимаю Харуну."
    testcase d_0873:
        description "chapters/3/script-ch3_8.rpy:239 Когда меня призвали в этот мир, я тоже очень"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Когда меня призвали в этот мир, я тоже очень нервничал." timeout 60.0
        assert "Когда меня призвали в этот мир, я тоже очень нервничал."
    testcase d_0874:
        description "chapters/3/script-ch3_8.rpy:242 Вокруг — пейзажи, которых я никогда не видел"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Всё вокруг чужое, и ни одна душа меня не знает." timeout 60.0
        assert "Всё вокруг чужое, и ни одна душа меня не знает."
    testcase d_0875:
        description "chapters/3/script-ch3_8.rpy:248 Можете представить, каково это, правда?"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Можете представить, каково это, правда?" timeout 60.0
        assert "Можете представить, каково это, правда?"
    testcase d_0876:
        description "chapters/3/script-ch3_8.rpy:251 В такой ситуации, если есть хоть кто-то знак"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "А встретишь вдруг кого-то из знакомых — как тут не потянуться к нему за поддержкой?" timeout 60.0
        assert "А встретишь вдруг кого-то из знакомых — как тут не потянуться к нему за поддержкой?"
    testcase d_0877:
        description "chapters/3/script-ch3_8.rpy:257 Я понимаю, Харуна поступила нехорошо."
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Я понимаю, Харуна поступила нехорошо." timeout 60.0
        assert "Я понимаю, Харуна поступила нехорошо."
    testcase d_0878:
        description "chapters/3/script-ch3_8.rpy:263 Поэтому Харуна и извиняется. Она просит тебя"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Поэтому она и просит прощения. А я прошу тебя её простить." timeout 60.0
        assert "Поэтому она и просит прощения. А я прошу тебя её простить."
    testcase d_0879:
        description "chapters/3/script-ch3_8.rpy:266 Но я тебе очень благодарен, Луиза."
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Но я тебе очень благодарен, Луиза." timeout 60.0
        assert "Но я тебе очень благодарен, Луиза."
    testcase d_0880:
        description "chapters/3/script-ch3_8.rpy:272 П-правда…?"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "П-правда…?" timeout 60.0
        assert "П-правда…?"
    testcase d_0881:
        description "chapters/3/script-ch3_8.rpy:278 Ну, вначале ты, может, и не считала меня чел"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Ну, вначале ты, может, и не считала меня человеком… но всё-таки…" timeout 60.0
        assert "Ну, вначале ты, может, и не считала меня человеком… но всё-таки…"
    testcase d_0882:
        description "chapters/3/script-ch3_8.rpy:284 Ты признала, что мне здесь место — вот у мен"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Но именно ты дала мне понять, что мне здесь есть место. Если бы не ты, у меня бы сейчас всего этого не было. Поэтому…" timeout 60.0
        assert "Но именно ты дала мне понять, что мне здесь есть место. Если бы не ты, у меня бы сейчас всего этого не было. Поэтому…"
    testcase d_0883:
        description "chapters/3/script-ch3_8.rpy:290 Л-ладно, хватит! Просто надо её простить, да"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Л-ладно, хватит! Просто надо её простить, да?" timeout 60.0
        assert "Л-ладно, хватит! Просто надо её простить, да?"
    testcase d_0884:
        description "chapters/3/script-ch3_8.rpy:296 Я в целом понимаю, зачем Харуна притворялась"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Да и я уже примерно поняла, почему Харуна притворялась больной…" timeout 60.0
        assert "Да и я уже примерно поняла, почему Харуна притворялась больной…"
    testcase d_0885:
        description "chapters/3/script-ch3_8.rpy:302 Я тоже прощаю Харуну-сан."
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Я тоже прощаю Харуну-сан." timeout 60.0
        assert "Я тоже прощаю Харуну-сан."
    testcase d_0886:
        description "chapters/3/script-ch3_8.rpy:308 Если Дорогой так говорит — мне незачем злить"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Ну, раз ты так говоришь, Дорогой, мне и сердиться незачем." timeout 60.0
        assert "Ну, раз ты так говоришь, Дорогой, мне и сердиться незачем."
    testcase d_0887:
        description "chapters/3/script-ch3_8.rpy:314 Я и не злилась."
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Я и не злилась." timeout 60.0
        assert "Я и не злилась."
    testcase d_0888:
        description "chapters/3/script-ch3_8.rpy:320 Простите меня за всё. И… спасибо вам всем."
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "Простите меня за всё. И… спасибо вам всем." timeout 60.0
        assert "Простите меня за всё. И… спасибо вам всем."
    testcase d_0889:
        description "chapters/3/script-ch3_8.rpy:333 Хирага-кун, Хирага-кун!"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "Хирага-кун, Хирага-кун!" timeout 60.0
        assert "Хирага-кун, Хирага-кун!"
    testcase d_0890:
        description "chapters/3/script-ch3_8.rpy:340 Что такое?"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "Что такое?" timeout 60.0
        assert "Что такое?"
    testcase d_0891:
        description "chapters/3/script-ch3_8.rpy:346 Луиза попросила меня навести тут порядок, но"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "Луиза-сан попросила меня навести порядок на этой полке, а я никак не разберусь, что куда поставить." timeout 60.0
        assert "Луиза-сан попросила меня навести порядок на этой полке, а я никак не разберусь, что куда поставить."
    testcase d_0892:
        description "chapters/3/script-ch3_8.rpy:352 Дай гляну… Если я могу помочь — скажи, что д"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "Дай гляну… Если я могу помочь — скажи, что делать." timeout 60.0
        assert "Дай гляну… Если я могу помочь — скажи, что делать."
    testcase d_0893:
        description "chapters/3/script-ch3_8.rpy:358 Спасибо! Ну, тогда…"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "Спасибо! Ну, тогда…" timeout 60.0
        assert "Спасибо! Ну, тогда…"
    testcase d_0894:
        description "chapters/3/script-ch3_8.rpy:364 Ну и Сайто-то! Всё время только Харуной и за"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "Ну и Сайто! Только и знает, что возиться с Харуной! Не знала она, как пользоваться полкой, так спросила бы меня!" timeout 60.0
        assert "Ну и Сайто! Только и знает, что возиться с Харуной! Не знала она, как пользоваться полкой, так спросила бы меня!"
    testcase d_0895:
        description "chapters/3/script-ch3_8.rpy:367 Собака! Собака! Хвостом виляет всякому — точ"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "Пёс он, вот кто! Перед каждым встречным хвостом виляет!" timeout 60.0
        assert "Пёс он, вот кто! Перед каждым встречным хвостом виляет!"
    testcase d_0896:
        description "chapters/3/script-ch3_8.rpy:373 Верно-о… Может, и мне заболеть…"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "Верно-о… Может, и мне заболеть…" timeout 60.0
        assert "Верно-о… Может, и мне заболеть…"
    testcase d_0897:
        description "chapters/3/script-ch3_8.rpy:379 А? Сиеста? Ты что-то сказала?!"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "А? Сиеста? Ты что-то сказала?!" timeout 60.0
        assert "А? Сиеста? Ты что-то сказала?!"
    testcase d_0898:
        description "chapters/3/script-ch3_8.rpy:385 Н-нет! Ничего, мадемуазель Вальер!"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "Н-нет! Ничего, мадемуазель Вальер!" timeout 60.0
        assert "Н-нет! Ничего, мадемуазель Вальер!"
    testcase d_0899:
        description "chapters/3/script-ch3_8.rpy:445 А, Луиза, вот ты где… Разве никуда не собира"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "А, Луиза, вот ты где… Ты никуда не собираешься?" timeout 60.0
        assert "А, Луиза, вот ты где… Ты никуда не собираешься?"
    testcase d_0900:
        description "chapters/3/script-ch3_8.rpy:451 Сайто, где ты пропадал? Мне уже жарко и плох"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Сайто, где ты пропадал? У меня, кажется, жар… Мне так плохо…" timeout 60.0
        assert "Сайто, где ты пропадал? У меня, кажется, жар… Мне так плохо…"
    testcase d_0901:
        description "chapters/3/script-ch3_8.rpy:460 Ого, да ты вся горишь! Простыла, что ли?"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Ого, да ты вся горишь! Простыла, что ли?" timeout 60.0
        assert "Ого, да ты вся горишь! Простыла, что ли?"
    testcase d_0902:
        description "chapters/3/script-ch3_8.rpy:463 Может, простыла…"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Может, простыла…" timeout 60.0
        assert "Может, простыла…"
    testcase d_0903:
        description "chapters/3/script-ch3_8.rpy:466 Почему не сказала?"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Почему не сказала?" timeout 60.0
        assert "Почему не сказала?"
    testcase d_0904:
        description "chapters/3/script-ch3_8.rpy:472 Потому что… я же сделала Харуне гадость, вер"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Я же… я так ужасно поступила с Харуной. Как я могла после этого жаловаться, что у меня жар?" timeout 60.0
        assert "Я же… я так ужасно поступила с Харуной. Как я могла после этого жаловаться, что у меня жар?"
    testcase d_0905:
        description "chapters/3/script-ch3_8.rpy:478 Дура! Не будь такой упрямой. Ну-ка ложись и "
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Дура! Не будь такой упрямой. Ну-ка ложись и не спорь." timeout 60.0
        assert "Дура! Не будь такой упрямой. Ну-ка ложись и не спорь."
    testcase d_0906:
        description "chapters/3/script-ch3_8.rpy:484 Сам ты дурак, Сайто… Приказывать своей госпо"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Не командуй своей госпожой, дурак Сайто…" timeout 60.0
        assert "Не командуй своей госпожой, дурак Сайто…"
    testcase d_0907:
        description "chapters/3/script-ch3_8.rpy:490 Это не приказ — это просьба. Бегом в постель"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Это не приказ — это просьба. Бегом в постель!" timeout 60.0
        assert "Это не приказ — это просьба. Бегом в постель!"
    testcase d_0908:
        description "chapters/3/script-ch3_8.rpy:493 …Хорошо."
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "…Хорошо." timeout 60.0
        assert "…Хорошо."
    testcase d_0909:
        description "chapters/3/script-ch3_8.rpy:498 ………………"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "………………" timeout 60.0
        assert "………………"
    testcase d_0910:
        description "chapters/3/script-ch3_8.rpy:505 Ну как, Луиза?"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Ну как, Луиза?" timeout 60.0
        assert "Ну как, Луиза?"
    testcase d_0911:
        description "chapters/3/script-ch3_8.rpy:508 Мм. Полотенце холодное — так приятно."
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Мм. Полотенце холодное — так приятно." timeout 60.0
        assert "Мм. Полотенце холодное — так приятно."
    testcase d_0912:
        description "chapters/3/script-ch3_8.rpy:511 Да? Ну и хорошо."
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Да? Ну и хорошо." timeout 60.0
        assert "Да? Ну и хорошо."
    testcase d_0913:
        description "chapters/3/script-ch3_8.rpy:514 Тебе что-нибудь нужно?"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Тебе что-нибудь нужно?" timeout 60.0
        assert "Тебе что-нибудь нужно?"
    testcase d_0914:
        description "chapters/3/script-ch3_8.rpy:520 Ммм…"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Ммм…" timeout 60.0
        assert "Ммм…"
    testcase d_0915:
        description "chapters/3/script-ch3_8.rpy:523 А?"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "А?" timeout 60.0
        assert "А?"
    testcase d_0916:
        description "chapters/3/script-ch3_8.rpy:526 Хочется, чтобы ты для меня кое-что сделал…"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Хочется, чтобы ты для меня кое-что сделал…" timeout 60.0
        assert "Хочется, чтобы ты для меня кое-что сделал…"
    testcase d_0917:
        description "chapters/3/script-ch3_8.rpy:529 Кое-что, говоришь…"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "Кое-что, говоришь…" timeout 60.0
        assert "Кое-что, говоришь…"
    testcase d_0918:
        description "chapters/3/script-ch3_8.rpy:545 Давай я тебе яблоко почищу."
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "Давай я тебе яблоко почищу." timeout 60.0
        assert "Давай я тебе яблоко почищу."
    testcase d_0919:
        description "chapters/3/script-ch3_8.rpy:548 Яблоко?"
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "Яблоко?" timeout 60.0
        assert "Яблоко?"
    testcase d_0920:
        description "chapters/3/script-ch3_8.rpy:551 Угу, яблоко. От простуды очень помогает, меж"
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "Угу, яблоко. От простуды очень помогает, между прочим." timeout 60.0
        assert "Угу, яблоко. От простуды очень помогает, между прочим."
    testcase d_0921:
        description "chapters/3/script-ch3_8.rpy:554 Подожди, я сейчас кожуру срежу."
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "Подожди, я сейчас кожуру срежу." timeout 60.0
        assert "Подожди, я сейчас кожуру срежу."
    testcase d_0922:
        description "chapters/3/script-ch3_8.rpy:557 …Хорошо."
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "…Хорошо." timeout 60.0
        assert "…Хорошо."
    testcase d_0923:
        description "chapters/3/script-ch3_8.rpy:563 Какой ты неловкий."
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "Какой ты неловкий." timeout 60.0
        assert "Какой ты неловкий."
    testcase d_0924:
        description "chapters/3/script-ch3_8.rpy:566 Ну не придирайся. Там на кухне нож здоровенный!"
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "Ну не придирайся. Там на кухне нож здоровенный!" timeout 60.0
        assert "Ну не придирайся. Там на кухне нож здоровенный!"
    testcase d_0925:
        description "chapters/3/script-ch3_8.rpy:572 Но вкусно."
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "Но вкусно." timeout 60.0
        assert "Но вкусно."
    testcase d_0926:
        description "chapters/3/script-ch3_8.rpy:578 А?"
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "А?" timeout 60.0
        assert "А?"
    testcase d_0927:
        description "chapters/3/script-ch3_8.rpy:589 Может, тебя обтереть? Ты же вся вспотела, да?"
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "Может, тебя обтереть? Ты же вся вспотела, да?" timeout 60.0
        assert "Может, тебя обтереть? Ты же вся вспотела, да?"
    testcase d_0928:
        description "chapters/3/script-ch3_8.rpy:595 Нет."
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_0929:
        description "chapters/3/script-ch3_8.rpy:601 Ну да, верно. Прости."
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "Ну да, верно. Прости." timeout 60.0
        assert "Ну да, верно. Прости."
    testcase d_0930:
        description "chapters/3/script-ch3_8.rpy:607 Но… если завтра я ещё буду лежать… могу разр"
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "Но… если я и завтра не встану с постели, может, и разрешу." timeout 60.0
        assert "Но… если я и завтра не встану с постели, может, и разрешу."
    testcase d_0931:
        description "chapters/3/script-ch3_8.rpy:610 Н-ну, э-э… Правда?!"
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "Н-ну, э-э… Правда?!" timeout 60.0
        assert "Н-ну, э-э… Правда?!"
    testcase d_0932:
        description "chapters/3/script-ch3_8.rpy:616 Дурак! Не придумывай! Только лицо — ты прост"
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "Дурак! Ты там себе ничего не воображай! Я только про лицо говорила!" timeout 60.0
        assert "Дурак! Ты там себе ничего не воображай! Я только про лицо говорила!"
    testcase d_0933:
        description "chapters/3/script-ch3_8.rpy:619 Т-так вот как…"
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "Т-так вот как…" timeout 60.0
        assert "Т-так вот как…"
    testcase d_0934:
        description "chapters/3/script-ch3_8.rpy:630 Что ж, рассказать тебе сказку? …Только вот н"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "Может, почитать тебе сказку? Хотя о чём это я… Я же тут ни буквы не разберу…" timeout 60.0
        assert "Может, почитать тебе сказку? Хотя о чём это я… Я же тут ни буквы не разберу…"
    testcase d_0935:
        description "chapters/3/script-ch3_8.rpy:633 Тогда расскажи то, что сам знаешь."
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "Тогда расскажи то, что сам знаешь." timeout 60.0
        assert "Тогда расскажи то, что сам знаешь."
    testcase d_0936:
        description "chapters/3/script-ch3_8.rpy:636 Да? Тогда…"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "Да? Тогда…" timeout 60.0
        assert "Да? Тогда…"
    testcase d_0937:
        description "chapters/3/script-ch3_8.rpy:642 Угу… Спать хочется…"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "Угу… Спать хочется…" timeout 60.0
        assert "Угу… Спать хочется…"
    testcase d_0938:
        description "chapters/3/script-ch3_8.rpy:645 А-а? Тогда лучше поспи."
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "А-а? Тогда лучше поспи." timeout 60.0
        assert "А-а? Тогда лучше поспи."
    testcase d_0939:
        description "chapters/3/script-ch3_8.rpy:648 Соп… Соп…"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "Соп… Соп…" timeout 60.0
        assert "Соп… Соп…"
    testcase d_0940:
        description "chapters/3/script-ch3_8.rpy:651 Вот и уснула. Осталось, чтобы она поправилас"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "Наконец-то уснула. Хоть бы ей полегчало…" timeout 60.0
        assert "Наконец-то уснула. Хоть бы ей полегчало…"
    testcase d_0941:
        description "chapters/3/script-ch3_8.rpy:654 Что ж, сегодня я, пожалуй, побуду присмотром"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "Ну что ж, побуду пока рядом с моей принцессой." timeout 60.0
        assert "Ну что ж, побуду пока рядом с моей принцессой."
    testcase d_0942:
        description "chapters/3/script-ch3_9.rpy:27 А, Сиеста — вот ты где."
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "А, Сиеста — вот ты где." timeout 60.0
        assert "А, Сиеста — вот ты где."
    testcase d_0943:
        description "chapters/3/script-ch3_9.rpy:33 Сайто-сан! Как раз кстати!"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "Сайто-сан! Как раз кстати!" timeout 60.0
        assert "Сайто-сан! Как раз кстати!"
    testcase d_0944:
        description "chapters/3/script-ch3_9.rpy:39 У тебя ко мне дело?"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "У тебя ко мне дело?" timeout 60.0
        assert "У тебя ко мне дело?"
    testcase d_0945:
        description "chapters/3/script-ch3_9.rpy:45 Да! Есть кое-что, что я очень хочу тебе пока"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "Да! Сайто-сан, я так хочу вам кое-что показать!" timeout 60.0
        assert "Да! Сайто-сан, я так хочу вам кое-что показать!"
    testcase d_0946:
        description "chapters/3/script-ch3_9.rpy:51 А? И что же? Уже любопытно."
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "А? И что же? Уже любопытно." timeout 60.0
        assert "А? И что же? Уже любопытно."
    testcase d_0947:
        description "chapters/3/script-ch3_9.rpy:58 Пожалуйста, примите этот шарф!"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "Пожалуйста, примите этот шарф!" timeout 60.0
        assert "Пожалуйста, примите этот шарф!"
    testcase d_0948:
        description "chapters/3/script-ch3_9.rpy:61 Мне? Шарф ручной вязки… ты уверена? Хм… как-"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "Мне? Ты сама связала? И правда мне даришь? Вот это да… Как же приятно!" timeout 60.0
        assert "Мне? Ты сама связала? И правда мне даришь? Вот это да… Как же приятно!"
    testcase d_0949:
        description "chapters/3/script-ch3_9.rpy:67 Как я рада это слышать…"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "Как я рада это слышать…" timeout 60.0
        assert "Как я рада это слышать…"
    testcase d_0950:
        description "chapters/3/script-ch3_9.rpy:70 А? Ты же только что подарила мне шарф — так "
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "А? Ты же только что подарила мне шарф — так почему ты ещё вяжешь?" timeout 60.0
        assert "А? Ты же только что подарила мне шарф — так почему ты ещё вяжешь?"
    testcase d_0951:
        description "chapters/3/script-ch3_9.rpy:76 Тот, что на спицах, — второй."
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "Тот, что на спицах, — второй." timeout 60.0
        assert "Тот, что на спицах, — второй."
    testcase d_0952:
        description "chapters/3/script-ch3_9.rpy:79 Второй!? Только не говори — оба с одинаковым"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "Второй?! Погоди, а узор у них, случайно, не одинаковый?" timeout 60.0
        assert "Второй?! Погоди, а узор у них, случайно, не одинаковый?"
    testcase d_0953:
        description "chapters/3/script-ch3_9.rpy:82 Да…"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "Да…" timeout 60.0
        assert "Да…"
    testcase d_0954:
        description "chapters/3/script-ch3_9.rpy:104 А что значит «парные»?"
        $ qa_reset_state()
        run Jump("ch3_9_si_1065")
        advance until "А что значит «парные»?" timeout 60.0
        assert "А что значит «парные»?"
    testcase d_0955:
        description "chapters/3/script-ch3_9.rpy:107 Когда двое носят одинаковую одежду — с одним"
        $ qa_reset_state()
        run Jump("ch3_9_si_1065")
        advance until "Ну, это когда двое вместе куда-нибудь идут и надевают вещи с одинаковым рисунком." timeout 60.0
        assert "Ну, это когда двое вместе куда-нибудь идут и надевают вещи с одинаковым рисунком."
    testcase d_0956:
        description "chapters/3/script-ch3_9.rpy:110 Как у всех учеников — форма одинаковая, прав"
        $ qa_reset_state()
        run Jump("ch3_9_si_1065")
        advance until "Как у учеников в академии? У них ведь у всех одинаковая форма." timeout 60.0
        assert "Как у учеников в академии? У них ведь у всех одинаковая форма."
    testcase d_0957:
        description "chapters/3/script-ch3_9.rpy:113 Нет-нет. Когда все носят одно и то же — это "
        $ qa_reset_state()
        run Jump("ch3_9_si_1065")
        advance until "Нет-нет, если все ходят в одинаковой форме, это не считается." timeout 60.0
        assert "Нет-нет, если все ходят в одинаковой форме, это не считается."
    testcase d_0958:
        description "chapters/3/script-ch3_9.rpy:116 Наверное, главное, чтобы таких было только двое."
        $ qa_reset_state()
        run Jump("ch3_9_si_1065")
        advance until "Наверное, главное, чтобы таких было только двое." timeout 60.0
        assert "Наверное, главное, чтобы таких было только двое."
    testcase d_0959:
        description "chapters/3/script-ch3_9.rpy:122 Только вдвоём…"
        $ qa_reset_state()
        run Jump("ch3_9_si_1065")
        advance until "Только вдвоём…" timeout 60.0
        assert "Только вдвоём…"
    testcase d_0960:
        description "chapters/3/script-ch3_9.rpy:132 Это уже настоящее мастерство. Луиза тоже вяж"
        $ qa_reset_state()
        run Jump("ch3_9_si_1066")
        advance until "Это уже настоящее мастерство. Луиза тоже вяжет, но у неё так не выходило." timeout 60.0
        assert "Это уже настоящее мастерство. Луиза тоже вяжет, но у неё так не выходило."
    testcase d_0961:
        description "chapters/3/script-ch3_9.rpy:135 Однажды она подарила мне очень маленький сви"
        $ qa_reset_state()
        run Jump("ch3_9_si_1066")
        advance until "Однажды она подарила мне очень маленький свитер." timeout 60.0
        assert "Однажды она подарила мне очень маленький свитер."
    testcase d_0962:
        description "chapters/3/script-ch3_9.rpy:138 Я ей не уступлю…"
        $ qa_reset_state()
        run Jump("ch3_9_si_1066")
        advance until "Я ей не уступлю…" timeout 60.0
        assert "Я ей не уступлю…"
    testcase d_0963:
        description "chapters/3/script-ch3_9.rpy:144 А? Что такое, Сиеста?"
        $ qa_reset_state()
        run Jump("ch3_9_si_1066")
        advance until "А? Что такое, Сиеста?" timeout 60.0
        assert "А? Что такое, Сиеста?"
    testcase d_0964:
        description "chapters/3/script-ch3_9.rpy:150 Да нет, ничего. Совсем ничего~"
        $ qa_reset_state()
        run Jump("ch3_9_si_1066")
        advance until "Да нет, ничего. Совсем ничего~" timeout 60.0
        assert "Да нет, ничего. Совсем ничего~"
    testcase d_0965:
        description "chapters/3/script-ch3_9.rpy:157 А-а, может, другой узор? Ну, как-то неловко "
        $ qa_reset_state()
        run Jump("ch3_9_si_1067")
        advance until "А-а, может, другой узор? Ну, как-то неловко же…" timeout 60.0
        assert "А-а, может, другой узор? Ну, как-то неловко же…"
    testcase d_0966:
        description "chapters/3/script-ch3_9.rpy:160 Почему неловко?"
        $ qa_reset_state()
        run Jump("ch3_9_si_1067")
        advance until "Почему неловко?" timeout 60.0
        assert "Почему неловко?"
    testcase d_0967:
        description "chapters/3/script-ch3_9.rpy:166 С одинаковым узором — это, э-э… ну, неловко,"
        $ qa_reset_state()
        run Jump("ch3_9_si_1067")
        advance until "С одинаковым узором — это, э-э… ну, неловко, но… мне нравится." timeout 60.0
        assert "С одинаковым узором — это, э-э… ну, неловко, но… мне нравится."
    testcase d_0968:
        description "chapters/3/script-ch3_9.rpy:169 Раз тебе нравится — ладно. Только вот… годюс"
        $ qa_reset_state()
        run Jump("ch3_9_si_1067")
        advance until "Раз тебе так нравится, я не против. Просто… ты точно хочешь носить парные шарфы именно со мной?" timeout 60.0
        assert "Раз тебе так нравится, я не против. Просто… ты точно хочешь носить парные шарфы именно со мной?"
    testcase d_0969:
        description "chapters/3/script-ch3_9.rpy:172 Конечно! …Я сама этого хочу."
        $ qa_reset_state()
        run Jump("ch3_9_si_1067")
        advance until "Конечно! …Я сама этого хочу." timeout 60.0
        assert "Конечно! …Я сама этого хочу."
    testcase d_0970:
        description "chapters/3/script-ch3_9.rpy:180 В общем, спасибо за шарф. Теперь зима обещае"
        $ qa_reset_state()
        run Jump("ch3_9_si_1068")
        advance until "В общем, спасибо за шарф. Теперь и зимы не дождусь!" timeout 60.0
        assert "В общем, спасибо за шарф. Теперь и зимы не дождусь!"
    testcase d_0971:
        description "chapters/3/script-ch3_9.rpy:186 Правда? Тогда я свяжу ещё кучу всего! Обязат"
        $ qa_reset_state()
        run Jump("ch3_9_si_1068")
        advance until "Правда? Тогда я вам ещё много всего свяжу! Вы ведь не откажетесь?" timeout 60.0
        assert "Правда? Тогда я вам ещё много всего свяжу! Вы ведь не откажетесь?"
    testcase d_0972:
        description "chapters/3/script-ch3_9.rpy:189 Ладно, договорились. Буду ждать."
        $ qa_reset_state()
        run Jump("ch3_9_si_1068")
        advance until "Ладно, договорились. Буду ждать." timeout 60.0
        assert "Ладно, договорились. Буду ждать."
    testcase d_0973:
        description "chapters/3/script-ch3_9.rpy:192 Тогда я постараюсь изо всех сил!"
        $ qa_reset_state()
        run Jump("ch3_9_si_1068")
        advance until "Тогда я постараюсь изо всех сил!" timeout 60.0
        assert "Тогда я постараюсь изо всех сил!"
    testcase d_0974:
        description "chapters/3/script-ch3_9.rpy:206 Интересно, Табита тут…?"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "Интересно, Табита тут…?" timeout 60.0
        assert "Интересно, Табита тут…?"
    testcase d_0975:
        description "chapters/3/script-ch3_9.rpy:213 А, вот она. С фамильяром Сильфидой."
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "А, вот она. С фамильяром Сильфидой." timeout 60.0
        assert "А, вот она. С фамильяром Сильфидой."
    testcase d_0976:
        description "chapters/3/script-ch3_9.rpy:216 Выходит, Табита с удовольствием заботится о "
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "Как же Табите нравится ухаживать за Сильфидой…" timeout 60.0
        assert "Как же Табите нравится ухаживать за Сильфидой…"
    testcase d_0977:
        description "chapters/3/script-ch3_9.rpy:219 Значит, вот что называют идеальной связью ме"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "Вот какими, наверное, и должны быть отношения между хозяином и фамильяром…" timeout 60.0
        assert "Вот какими, наверное, и должны быть отношения между хозяином и фамильяром…"
    testcase d_0978:
        description "chapters/3/script-ch3_9.rpy:228 …Ты тут был?"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "…Ты тут был?" timeout 60.0
        assert "…Ты тут был?"
    testcase d_0979:
        description "chapters/3/script-ch3_9.rpy:234 А, Табита!? Прости-прости. Просто наблюдал н"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "А, Табита?! Прости-прости, я тут немного за вами понаблюдал." timeout 60.0
        assert "А, Табита?! Прости-прости, я тут немного за вами понаблюдал."
    testcase d_0980:
        description "chapters/3/script-ch3_9.rpy:237 Некрасиво."
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "Некрасиво." timeout 60.0
        assert "Некрасиво."
    testcase d_0981:
        description "chapters/3/script-ch3_9.rpy:240 Табита да Сильфида так весело проводили врем"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "Вам с Сильфидой было так весело, что я не решался вас окликнуть." timeout 60.0
        assert "Вам с Сильфидой было так весело, что я не решался вас окликнуть."
    testcase d_0982:
        description "chapters/3/script-ch3_9.rpy:246 Ты заметил?"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "Ты заметил?" timeout 60.0
        assert "Ты заметил?"
    testcase d_0983:
        description "chapters/3/script-ch3_9.rpy:249 Заметил, что вам весело?"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "Заметил, что вам весело?" timeout 60.0
        assert "Заметил, что вам весело?"
    testcase d_0984:
        description "chapters/3/script-ch3_9.rpy:252 Ага."
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_0985:
        description "chapters/3/script-ch3_9.rpy:255 Ну, да…"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "Ну, да…" timeout 60.0
        assert "Ну, да…"
    testcase d_0986:
        description "chapters/3/script-ch3_9.rpy:271 Я ведь тоже фамильяр — тут и понять не трудн"
        $ qa_reset_state()
        run Jump("ch3_9_t_1070")
        advance until "Я и сам фамильяр. Конечно, заметил!" timeout 60.0
        assert "Я и сам фамильяр. Конечно, заметил!"
    testcase d_0987:
        description "chapters/3/script-ch3_9.rpy:277 Угадал наобум."
        $ qa_reset_state()
        run Jump("ch3_9_t_1070")
        advance until "Угадал наобум." timeout 60.0
        assert "Угадал наобум."
    testcase d_0988:
        description "chapters/3/script-ch3_9.rpy:280 Ага, раскусила…"
        $ qa_reset_state()
        run Jump("ch3_9_t_1070")
        advance until "Ага, раскусила…" timeout 60.0
        assert "Ага, раскусила…"
    testcase d_0989:
        description "chapters/3/script-ch3_9.rpy:286 Но то, что Табита и Сильфида ладят, — это ви"
        $ qa_reset_state()
        run Jump("ch3_9_t_1070")
        advance until "Но то, что вы с Сильфидой отлично ладите, по-моему, и так всем видно." timeout 60.0
        assert "Но то, что вы с Сильфидой отлично ладите, по-моему, и так всем видно."
    testcase d_0990:
        description "chapters/3/script-ch3_9.rpy:299 Неубедительно."
        $ qa_reset_state()
        run Jump("ch3_9_t_1071")
        advance until "Неубедительно." timeout 60.0
        assert "Неубедительно."
    testcase d_0991:
        description "chapters/3/script-ch3_9.rpy:305 Ну, тут мне и возразить нечего."
        $ qa_reset_state()
        run Jump("ch3_9_t_1071")
        advance until "Ну, тут мне и возразить нечего." timeout 60.0
        assert "Ну, тут мне и возразить нечего."
    testcase d_0992:
        description "chapters/3/script-ch3_9.rpy:311 Но, глядя на Табиту с Сильфидой, я всё же чу"
        $ qa_reset_state()
        run Jump("ch3_9_t_1071")
        advance until "Но я смотрел на вас с Сильфидой и прямо чувствовал, как вам весело." timeout 60.0
        assert "Но я смотрел на вас с Сильфидой и прямо чувствовал, как вам весело."
    testcase d_0993:
        description "chapters/3/script-ch3_9.rpy:324 …Врёшь."
        $ qa_reset_state()
        run Jump("ch3_9_t_1072")
        advance until "…Врёшь." timeout 60.0
        assert "…Врёшь."
    testcase d_0994:
        description "chapters/3/script-ch3_9.rpy:330 Ничего я не вру!"
        $ qa_reset_state()
        run Jump("ch3_9_t_1072")
        advance until "Ничего я не вру!" timeout 60.0
        assert "Ничего я не вру!"
    testcase d_0995:
        description "chapters/3/script-ch3_9.rpy:336 Я подумал — Сильфида, кажется, та, рядом с к"
        $ qa_reset_state()
        run Jump("ch3_9_t_1072")
        advance until "Я подумал, что рядом с Сильфидой ты можешь быть самой собой." timeout 60.0
        assert "Я подумал, что рядом с Сильфидой ты можешь быть самой собой."
    testcase d_0996:
        description "chapters/3/script-ch3_9.rpy:347 Но… подглядывать — дурно."
        $ qa_reset_state()
        run Jump("ch3_9_t_1073")
        advance until "Но… подглядывать — дурно." timeout 60.0
        assert "Но… подглядывать — дурно."
    testcase d_0997:
        description "chapters/3/script-ch3_9.rpy:350 Прости-прости. Не буду мешать — можно ещё не"
        $ qa_reset_state()
        run Jump("ch3_9_t_1073")
        advance until "Прости-прости. Не буду мешать — можно ещё немного понаблюдать?" timeout 60.0
        assert "Прости-прости. Не буду мешать — можно ещё немного понаблюдать?"
    testcase d_0998:
        description "chapters/3/script-ch3_9.rpy:356 …"
        $ qa_reset_state()
        run Jump("ch3_9_t_1073")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0999:
        description "chapters/3/script-ch3_9.rpy:359 Всё-таки нельзя? Вижу — Табите весело, и я с"
        $ qa_reset_state()
        run Jump("ch3_9_t_1073")
        advance until "Всё-таки нельзя? Просто когда я вижу, как тебе весело, у меня и у самого настроение поднимается." timeout 60.0
        assert "Всё-таки нельзя? Просто когда я вижу, как тебе весело, у меня и у самого настроение поднимается."
    testcase d_1000:
        description "chapters/3/script-ch3_9.rpy:365 …Ладно."
        $ qa_reset_state()
        run Jump("ch3_9_t_1073")
        advance until "…Ладно." timeout 60.0
        assert "…Ладно."
    testcase d_1001:
        description "chapters/3/script-ch3_9.rpy:368 Понял. Спасибо."
        $ qa_reset_state()
        run Jump("ch3_9_t_1073")
        advance until "Понял. Спасибо." timeout 60.0
        assert "Понял. Спасибо."
    testcase d_1002:
        description "chapters/3/script-ch3_9.rpy:384 Кирхе, ты здесь?"
        $ qa_reset_state()
        run Jump("date_kirche_ch3_9")
        advance until "Кирхе, ты здесь?" timeout 60.0
        assert "Кирхе, ты здесь?"
    testcase d_1003:
        description "chapters/3/script-ch3_9.rpy:391 А, Дорогой! Как раз кстати пришёл."
        $ qa_reset_state()
        run Jump("date_kirche_ch3_9")
        advance until "А, Дорогой! Как раз кстати пришёл." timeout 60.0
        assert "А, Дорогой! Как раз кстати пришёл."
    testcase d_1004:
        description "chapters/3/script-ch3_9.rpy:400 А, ты не в форме. Кирхе без формы — совсем д"
        $ qa_reset_state()
        run Jump("date_kirche_ch3_9")
        advance until "О, ты не в форме. А без формы ты совсем по-другому выглядишь, Кирхе!" timeout 60.0
        assert "О, ты не в форме. А без формы ты совсем по-другому выглядишь, Кирхе!"
    testcase d_1005:
        description "chapters/3/script-ch3_9.rpy:406 Ну и ну, какие приятные слова. Хвалить плать"
        $ qa_reset_state()
        run Jump("date_kirche_ch3_9")
        advance until "Какие приятные слова! Первое правило ухаживания за девушкой — похвалить её наряд." timeout 60.0
        assert "Какие приятные слова! Первое правило ухаживания за девушкой — похвалить её наряд."
    testcase d_1006:
        description "chapters/3/script-ch3_9.rpy:412 Кстати — угадай, почему я так нарядилась?"
        $ qa_reset_state()
        run Jump("date_kirche_ch3_9")
        advance until "Кстати — угадай, почему я так нарядилась?" timeout 60.0
        assert "Кстати — угадай, почему я так нарядилась?"
    testcase d_1007:
        description "chapters/3/script-ch3_9.rpy:417 Почему? Ну, это же…"
        $ qa_reset_state()
        run Jump("date_kirche_ch3_9")
        advance until "Почему? Ну, это же…" timeout 60.0
        assert "Почему? Ну, это же…"
    testcase d_1008:
        description "chapters/3/script-ch3_9.rpy:441 Эксгибиционистка — как невежливо. Но-но — ра"
        $ qa_reset_state()
        run Jump("ch3_9_k_1075")
        advance until "Наряды пооткровеннее? Ну и грубиян! Хотя для тебя, Дорогой, я хоть сейчас могу надеть что-нибудь пооткровеннее." timeout 60.0
        assert "Наряды пооткровеннее? Ну и грубиян! Хотя для тебя, Дорогой, я хоть сейчас могу надеть что-нибудь пооткровеннее."
    testcase d_1009:
        description "chapters/3/script-ch3_9.rpy:450 Н-нет, не надо."
        $ qa_reset_state()
        run Jump("ch3_9_k_1075")
        advance until "Н-нет, не надо." timeout 60.0
        assert "Н-нет, не надо."
    testcase d_1010:
        description "chapters/3/script-ch3_9.rpy:456 Ну и скучный же ты!"
        $ qa_reset_state()
        run Jump("ch3_9_k_1075")
        advance until "Ну и скучный же ты!" timeout 60.0
        assert "Ну и скучный же ты!"
    testcase d_1011:
        description "chapters/3/script-ch3_9.rpy:462 Правильный ответ — снять стресс. Униформа вс"
        $ qa_reset_state()
        run Jump("ch3_9_k_1075")
        advance until "Просто хочу снять стресс. Форма ведь такая строгая, правда? Она мне уже до того надоела…" timeout 60.0
        assert "Просто хочу снять стресс. Форма ведь такая строгая, правда? Она мне уже до того надоела…"
    testcase d_1012:
        description "chapters/3/script-ch3_9.rpy:479 Именно так, Дорогой! Академическая униформа "
        $ qa_reset_state()
        run Jump("ch3_9_k_1076")
        advance until "Именно так, Дорогой! Форма в нашей академии такая тесная, что я в неё едва втискиваюсь…" timeout 60.0
        assert "Именно так, Дорогой! Форма в нашей академии такая тесная, что я в неё едва втискиваюсь…"
    testcase d_1013:
        description "chapters/3/script-ch3_9.rpy:488 …Да, пожалуй, тебе в ней тесновато."
        $ qa_reset_state()
        run Jump("ch3_9_k_1076")
        advance until "…Да, пожалуй, тебе в ней тесновато." timeout 60.0
        assert "…Да, пожалуй, тебе в ней тесновато."
    testcase d_1014:
        description "chapters/3/script-ch3_9.rpy:494 А носить её нужно постоянно — и стресс копит"
        $ qa_reset_state()
        run Jump("ch3_9_k_1076")
        advance until "А мне приходится ходить в ней постоянно. Знал бы ты, как мне это надоело…" timeout 60.0
        assert "А мне приходится ходить в ней постоянно. Знал бы ты, как мне это надоело…"
    testcase d_1015:
        description "chapters/3/script-ch3_9.rpy:511 Мм~ Не мимо, но и не в точку?"
        $ qa_reset_state()
        run Jump("ch3_9_k_1077")
        advance until "Мм~ Не мимо, но и не в точку?" timeout 60.0
        assert "Мм~ Не мимо, но и не в точку?"
    testcase d_1016:
        description "chapters/3/script-ch3_9.rpy:517 Ну, я сдаюсь."
        $ qa_reset_state()
        run Jump("ch3_9_k_1077")
        advance until "Ну, я сдаюсь." timeout 60.0
        assert "Ну, я сдаюсь."
    testcase d_1017:
        description "chapters/3/script-ch3_9.rpy:523 Правильный ответ — снять стресс. Униформа вс"
        $ qa_reset_state()
        run Jump("ch3_9_k_1077")
        advance until "Просто хочу снять стресс. Форма ведь такая строгая, правда? Она мне уже до того надоела…" timeout 60.0
        assert "Просто хочу снять стресс. Форма ведь такая строгая, правда? Она мне уже до того надоела…"
    testcase d_1018:
        description "chapters/3/script-ch3_9.rpy:535 Вот изредка я и надеваю что-то другое… А Луи"
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "Вот изредка я и надеваю что-то другое… А Луиза такого не делает?" timeout 60.0
        assert "Вот изредка я и надеваю что-то другое… А Луиза такого не делает?"
    testcase d_1019:
        description "chapters/3/script-ch3_9.rpy:541 Луиза? У неё в комнате одежды хватает."
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "Луиза? У неё в комнате одежды хватает." timeout 60.0
        assert "Луиза? У неё в комнате одежды хватает."
    testcase d_1020:
        description "chapters/3/script-ch3_9.rpy:547 В академии я вижу её почти всегда либо в фор"
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "Здесь, в академии, я её почти всегда вижу либо в форме, либо в ночной рубашке." timeout 60.0
        assert "Здесь, в академии, я её почти всегда вижу либо в форме, либо в ночной рубашке."
    testcase d_1021:
        description "chapters/3/script-ch3_9.rpy:553 Эх… Понятно. Тебе тоже нелегко, Сайто."
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "Эх… Понятно. Тебе тоже нелегко, Сайто." timeout 60.0
        assert "Эх… Понятно. Тебе тоже нелегко, Сайто."
    testcase d_1022:
        description "chapters/3/script-ch3_9.rpy:559 В-вот как?"
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "В-вот как?" timeout 60.0
        assert "В-вот как?"
    testcase d_1023:
        description "chapters/3/script-ch3_9.rpy:565 Как надоест Луиза — сразу ко мне. Я всегда ж"
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "Как только Луиза надоест, сразу приходи ко мне. Я тебя всегда жду!" timeout 60.0
        assert "Как только Луиза надоест, сразу приходи ко мне. Я тебя всегда жду!"
    testcase d_1024:
        description "chapters/3/script-ch3_9.rpy:571 Ха-ха-ха-ха…"
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "Ха-ха-ха-ха…" timeout 60.0
        assert "Ха-ха-ха-ха…"
    testcase d_1025:
        description "chapters/3/script-ch3_9.rpy:585 Слушай, Харуна, может, выйдем ненадолго во внутренний двор?"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "Слушай, Харуна, может, выйдем ненадолго во внутренний двор?" timeout 60.0
        assert "Слушай, Харуна, может, выйдем ненадолго во внутренний двор?"
    testcase d_1026:
        description "chapters/3/script-ch3_9.rpy:591 Ладно, почему нет."
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "Ладно, почему нет." timeout 60.0
        assert "Ладно, почему нет."
    testcase d_1027:
        description "chapters/3/script-ch3_9.rpy:594 У меня есть кое-что, что я хотел тебе показа"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "Я хотел тебе кое-что показать." timeout 60.0
        assert "Я хотел тебе кое-что показать."
    testcase d_1028:
        description "chapters/3/script-ch3_9.rpy:600 Ого, что же это? Уже не терпится~"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "Ого, что же это? Уже не терпится~" timeout 60.0
        assert "Ого, что же это? Уже не терпится~"
    testcase d_1029:
        description "chapters/3/script-ch3_9.rpy:612 Вот что я хотел тебе показать, Харуна."
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "Вот что я хотел тебе показать, Харуна." timeout 60.0
        assert "Вот что я хотел тебе показать, Харуна."
    testcase d_1030:
        description "chapters/3/script-ch3_9.rpy:615 Это самолёт? Похож на нулевой истребитель… Э"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "Это… самолёт? Похож на истребитель «Зеро»… Неужели настоящий?" timeout 60.0
        assert "Это… самолёт? Похож на истребитель «Зеро»… Неужели настоящий?"
    testcase d_1031:
        description "chapters/3/script-ch3_9.rpy:618 Настоящий. Этот нулевой истребитель прибыл в"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "Настоящий. Этот «Зеро» попал сюда из Японии." timeout 60.0
        assert "Настоящий. Этот «Зеро» попал сюда из Японии."
    testcase d_1032:
        description "chapters/3/script-ch3_9.rpy:621 Правда?! Из Японии — сюда?"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "Правда?! Из Японии — сюда?" timeout 60.0
        assert "Правда?! Из Японии — сюда?"
    testcase d_1033:
        description "chapters/3/script-ch3_9.rpy:624 Ага. Он принадлежит прадеду Сиесты — говорят"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "Ага. Он принадлежал прадеду Сиесты. Говорят, на этом «Зеро» он и попал в этот мир." timeout 60.0
        assert "Ага. Он принадлежал прадеду Сиесты. Говорят, на этом «Зеро» он и попал в этот мир."
    testcase d_1034:
        description "chapters/3/script-ch3_9.rpy:627 Значит, мы не единственные, кто оказался в э"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "Значит, мы не единственные, кто оказался в этом мире…" timeout 60.0
        assert "Значит, мы не единственные, кто оказался в этом мире…"
    testcase d_1035:
        description "chapters/3/script-ch3_9.rpy:630 Но чтобы кто-то вернулся — такого я ещё не с"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "А о том, чтобы кто-нибудь вернулся обратно, ты ведь не слышал… да?" timeout 60.0
        assert "А о том, чтобы кто-нибудь вернулся обратно, ты ведь не слышал… да?"
    testcase d_1036:
        description "chapters/3/script-ch3_9.rpy:633 Это…"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "Это…" timeout 60.0
        assert "Это…"
    testcase d_1037:
        description "chapters/3/script-ch3_9.rpy:652 А почему это?"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1080")
        advance until "А почему это?" timeout 60.0
        assert "А почему это?"
    testcase d_1038:
        description "chapters/3/script-ch3_9.rpy:655 Если вернуться в родной мир, то, может, и не"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1080")
        advance until "Может, те, кто вернулся домой, просто никак не могут сообщить об этом тем, кто остался здесь? Вот мы и не слышали." timeout 60.0
        assert "Может, те, кто вернулся домой, просто никак не могут сообщить об этом тем, кто остался здесь? Вот мы и не слышали."
    testcase d_1039:
        description "chapters/3/script-ch3_9.rpy:658 Разве это не слишком оптимистично?"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1080")
        advance until "Разве это не слишком оптимистично?" timeout 60.0
        assert "Разве это не слишком оптимистично?"
    testcase d_1040:
        description "chapters/3/script-ch3_9.rpy:664 Но всё равно гораздо лучше, чем просто сдать"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1080")
        advance until "Но всё равно гораздо лучше, чем просто сдаться, нет?" timeout 60.0
        assert "Но всё равно гораздо лучше, чем просто сдаться, нет?"
    testcase d_1041:
        description "chapters/3/script-ch3_9.rpy:671 Может, мы просто этого не знаем?"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1081")
        advance until "Может, мы просто этого не знаем?" timeout 60.0
        assert "Может, мы просто этого не знаем?"
    testcase d_1042:
        description "chapters/3/script-ch3_9.rpy:674 Но, может, у нас и не получится вернуться."
        $ qa_reset_state()
        run Jump("ch3_9_ha_1081")
        advance until "Но, может, у нас и не получится вернуться." timeout 60.0
        assert "Но, может, у нас и не получится вернуться."
    testcase d_1043:
        description "chapters/3/script-ch3_9.rpy:677 Поэтому, если уж представится случай — я хоч"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1081")
        advance until "Поэтому я и стараюсь при любой возможности увидеть как можно больше." timeout 60.0
        assert "Поэтому я и стараюсь при любой возможности увидеть как можно больше."
    testcase d_1044:
        description "chapters/3/script-ch3_9.rpy:684 Тогда давай вернёмся первыми!"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1082")
        advance until "Тогда давай вернёмся первыми!" timeout 60.0
        assert "Тогда давай вернёмся первыми!"
    testcase d_1045:
        description "chapters/3/script-ch3_9.rpy:687 Да. Здорово бы, если получится… только получ"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1082")
        advance until "Да… Было бы здорово. Только получится ли у нас?" timeout 60.0
        assert "Да… Было бы здорово. Только получится ли у нас?"
    testcase d_1046:
        description "chapters/3/script-ch3_9.rpy:693 Судя по всему, в этот мир попадает кое-что и"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1082")
        advance until "Похоже, сюда попадает немало вещей из нашего мира." timeout 60.0
        assert "Похоже, сюда попадает немало вещей из нашего мира."
    testcase d_1047:
        description "chapters/3/script-ch3_9.rpy:696 Быть может, когда-нибудь мы найдём кое-что п"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1082")
        advance until "Может, мы когда-нибудь найдём что-нибудь, что поможет нам вернуться домой." timeout 60.0
        assert "Может, мы когда-нибудь найдём что-нибудь, что поможет нам вернуться домой."
    testcase d_1048:
        description "chapters/3/script-ch3_9.rpy:703 Верно. Шанс вернуться не равен нулю — так чт"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1083")
        advance until "Ты прав. Шанс вернуться всё-таки есть. Рано ещё сдаваться…" timeout 60.0
        assert "Ты прав. Шанс вернуться всё-таки есть. Рано ещё сдаваться…"
    testcase d_1049:
        description "chapters/3/script-ch3_9.rpy:706 …Ага. Точно."
        $ qa_reset_state()
        run Jump("ch3_9_ha_1083")
        advance until "…Ага. Точно." timeout 60.0
        assert "…Ага. Точно."
