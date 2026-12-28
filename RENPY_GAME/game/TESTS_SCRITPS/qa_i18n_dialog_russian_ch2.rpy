# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 2.
testsuite qa_i18n_dialog_russian_ch2:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/2/script-ch2_1.rpy:15 М-м-м… Уа-а-ах…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "М-м-м… Уа-а-ах…" timeout 60.0
        assert "М-м-м… Уа-а-ах…"
    testcase d_0001:
        description "chapters/2/script-ch2_1.rpy:21 Утро, значит… Давно не спал на соломе — всё "
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Утро, значит… Давно не спал на соломе — всё тело ноет…" timeout 60.0
        assert "Утро, значит… Давно не спал на соломе — всё тело ноет…"
    testcase d_0002:
        description "chapters/2/script-ch2_1.rpy:23 Ничего не поделать… Перенесли кровать Сиесты"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ничего не поделать… Перенесли кровать Сиесты в комнату Луизы — получилось две, и это хорошо, но…" timeout 60.0
        assert "Ничего не поделать… Перенесли кровать Сиесты в комнату Луизы — получилось две, и это хорошо, но…"
    testcase d_0003:
        description "chapters/2/script-ch2_1.rpy:25 С Харуной всё понятно: ей нездоровится, так "
        $ qa_reset_state()
        run Jump("ch2")
        advance until "С Харуной всё понятно: ей нездоровится, так что кровать для неё нужна своя…" timeout 60.0
        assert "С Харуной всё понятно: ей нездоровится, так что кровать для неё нужна своя…"
    testcase d_0004:
        description "chapters/2/script-ch2_1.rpy:27 Значит, вторая — на двоих: Луиза и Сиеста… В"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Тогда на второй спят Луиза и Сиеста, да? Не ложиться же нам втроём в одну кровать…" timeout 60.0
        assert "Тогда на второй спят Луиза и Сиеста, да? Не ложиться же нам втроём в одну кровать…"
    testcase d_0005:
        description "chapters/2/script-ch2_1.rpy:29 Ладно, я ведь сам вернулся на солому… но как"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ладно, я ведь сам вернулся на солому… но как-то одиноко…" timeout 60.0
        assert "Ладно, я ведь сам вернулся на солому… но как-то одиноко…"
    testcase d_0006:
        description "chapters/2/script-ch2_1.rpy:34 А, доброе утро, Сайто-сан."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А, доброе утро, Сайто-сан." timeout 60.0
        assert "А, доброе утро, Сайто-сан."
    testcase d_0007:
        description "chapters/2/script-ch2_1.rpy:38 Доброе утро, Сиеста. Как всегда, встаёшь пор"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Доброе утро, Сиеста. Как всегда, встаёшь пораньше." timeout 60.0
        assert "Доброе утро, Сиеста. Как всегда, встаёшь пораньше."
    testcase d_0008:
        description "chapters/2/script-ch2_1.rpy:41 По утрам у меня всегда есть работа, потому и"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "По утрам у меня всегда есть работа, потому и встаю в это время." timeout 60.0
        assert "По утрам у меня всегда есть работа, потому и встаю в это время."
    testcase d_0009:
        description "chapters/2/script-ch2_1.rpy:44 Как всегда, Сиеста. Правда восхищаюсь тобой."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ну и молодец ты, Сиеста! Прямо восхищаюсь тобой." timeout 60.0
        assert "Ну и молодец ты, Сиеста! Прямо восхищаюсь тобой."
    testcase d_0010:
        description "chapters/2/script-ch2_1.rpy:48 А, ну, это слишком лестно… Мне ещё далеко…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Н-ну что вы… Мне ещё учиться и учиться…" timeout 60.0
        assert "Н-ну что вы… Мне ещё учиться и учиться…"
    testcase d_0011:
        description "chapters/2/script-ch2_1.rpy:52 А, кстати — Луиза ещё спит? Пока есть время,"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Да, кстати, Луиза ещё спит? Надо всё приготовить, пока она не проснулась…" timeout 60.0
        assert "Да, кстати, Луиза ещё спит? Надо всё приготовить, пока она не проснулась…"
    testcase d_0012:
        description "chapters/2/script-ch2_1.rpy:56 А, мадемуазель Вальер…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А, мадемуазель Вальер…" timeout 60.0
        assert "А, мадемуазель Вальер…"
    testcase d_0013:
        description "chapters/2/script-ch2_1.rpy:61 Я уже встала."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Я уже встала." timeout 60.0
        assert "Я уже встала."
    testcase d_0014:
        description "chapters/2/script-ch2_1.rpy:65 Ч-что?!"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ч-что?!" timeout 60.0
        assert "Ч-что?!"
    testcase d_0015:
        description "chapters/2/script-ch2_1.rpy:69 Вот это да: оставил госпожу одну и храпишь с"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ну и ну! Бросил хозяйку на произвол судьбы, а сам храпишь себе! Ты кем себя возомнил?" timeout 60.0
        assert "Ну и ну! Бросил хозяйку на произвол судьбы, а сам храпишь себе! Ты кем себя возомнил?"
    testcase d_0016:
        description "chapters/2/script-ch2_1.rpy:72 Блин, почему сегодня изо всех дней ты встала"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "И надо же было тебе именно сегодня встать в такую рань… Ты же в это время обычно ещё спишь!" timeout 60.0
        assert "И надо же было тебе именно сегодня встать в такую рань… Ты же в это время обычно ещё спишь!"
    testcase d_0017:
        description "chapters/2/script-ch2_1.rpy:75 Н-ну тебя! Я и правда встаю в это время."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Д-да замолчи ты! Я всегда в это время встаю!" timeout 60.0
        assert "Д-да замолчи ты! Я всегда в это время встаю!"
    testcase d_0018:
        description "chapters/2/script-ch2_1.rpy:78 Точно ли…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ну да, как же…" timeout 60.0
        assert "Ну да, как же…"
    testcase d_0019:
        description "chapters/2/script-ch2_1.rpy:82 Мадемуазель Вальер проснулась даже раньше ме"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Мадемуазель Вальер проснулась даже раньше меня." timeout 60.0
        assert "Мадемуазель Вальер проснулась даже раньше меня."
    testcase d_0020:
        description "chapters/2/script-ch2_1.rpy:85 Ч-что?! Это совсем рано! Что происходит?!"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ч-что?! Это ж ни свет ни заря! Что на неё нашло?" timeout 60.0
        assert "Ч-что?! Это ж ни свет ни заря! Что на неё нашло?"
    testcase d_0021:
        description "chapters/2/script-ch2_1.rpy:92 Ты ведь не провела всю ночь без сна?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ты что, всю ночь не спала?" timeout 60.0
        assert "Ты что, всю ночь не спала?"
    testcase d_0022:
        description "chapters/2/script-ch2_1.rpy:96 Н-нет, вовсе нет. Я нормально выспалась."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "С чего ты взял?! Я нормально выспалась!" timeout 60.0
        assert "С чего ты взял?! Я нормально выспалась!"
    testcase d_0023:
        description "chapters/2/script-ch2_1.rpy:100 Спать на уроке — позор для фамильяра, так чт"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ты уж высыпайся как следует, ладно? Уснёшь на уроке — мне же стыдно будет, я ведь твой фамильяр!" timeout 60.0
        assert "Ты уж высыпайся как следует, ладно? Уснёшь на уроке — мне же стыдно будет, я ведь твой фамильяр!"
    testcase d_0024:
        description "chapters/2/script-ch2_1.rpy:104 Я же говорю, что выспалась! А ты и так всё в"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Сказала же, я высыпаюсь! И кто у нас вечно на уроках спит? Уж не ты ли?" timeout 60.0
        assert "Сказала же, я высыпаюсь! И кто у нас вечно на уроках спит? Уж не ты ли?"
    testcase d_0025:
        description "chapters/2/script-ch2_1.rpy:108 Э? Сайто-сан, вы спите на уроках?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Как, Сайто-сан, вы спите на уроках?" timeout 60.0
        assert "Как, Сайто-сан, вы спите на уроках?"
    testcase d_0026:
        description "chapters/2/script-ch2_1.rpy:112 Н-ну, то есть… Я ведь не умею читать письмен"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Д-да нет, просто… Я по-здешнему читать не умею, вот и не получается заниматься вместе со всеми…" timeout 60.0
        assert "Д-да нет, просто… Я по-здешнему читать не умею, вот и не получается заниматься вместе со всеми…"
    testcase d_0027:
        description "chapters/2/script-ch2_1.rpy:116 Фу, тебе просто не хватает воли."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Хм! Ты просто не стараешься." timeout 60.0
        assert "Хм! Ты просто не стараешься."
    testcase d_0028:
        description "chapters/2/script-ch2_1.rpy:122 Ты не уснула из-за того, что думала о той го"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Тебе из-за нашей гостьи не спалось?" timeout 60.0
        assert "Тебе из-за нашей гостьи не спалось?"
    testcase d_0029:
        description "chapters/2/script-ch2_1.rpy:126 А, я помешала?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ой… Это я вам помешала?" timeout 60.0
        assert "Ой… Это я вам помешала?"
    testcase d_0030:
        description "chapters/2/script-ch2_1.rpy:131 У… нет, вовсе не это. Просто в комнате народ"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "У… нет, вовсе не это. Просто в комнате народу было многовато, и спалось не очень." timeout 60.0
        assert "У… нет, вовсе не это. Просто в комнате народу было многовато, и спалось не очень."
    testcase d_0031:
        description "chapters/2/script-ch2_1.rpy:138 Раз так — то и хорошо…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ну, если дело только в этом…" timeout 60.0
        assert "Ну, если дело только в этом…"
    testcase d_0032:
        description "chapters/2/script-ch2_1.rpy:141 Если из-за меня вы встали так рано… я и не з"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Если из-за меня вы встали так рано… я и не знаю, как за это извиниться…" timeout 60.0
        assert "Если из-за меня вы встали так рано… я и не знаю, как за это извиниться…"
    testcase d_0033:
        description "chapters/2/script-ch2_1.rpy:146 А, да ладно, Сиеста. Луиза не такая уж чувст"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Да не переживай ты, Сиеста. Луиза не такая уж неженка." timeout 60.0
        assert "Да не переживай ты, Сиеста. Луиза не такая уж неженка."
    testcase d_0034:
        description "chapters/2/script-ch2_1.rpy:150 А это что значит?!"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А это что значит?!" timeout 60.0
        assert "А это что значит?!"
    testcase d_0035:
        description "chapters/2/script-ch2_1.rpy:154 А, нет, я хотел сказать, что её ничто не выб"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Да нет, я хотел сказать, что тебя ничем не проймёшь! Правда ведь, Сиеста?" timeout 60.0
        assert "Да нет, я хотел сказать, что тебя ничем не проймёшь! Правда ведь, Сиеста?"
    testcase d_0036:
        description "chapters/2/script-ch2_1.rpy:158 Д-да. Как и говорит Сайто-сан."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Д-да, всё так, как говорит Сайто-сан." timeout 60.0
        assert "Д-да, всё так, как говорит Сайто-сан."
    testcase d_0037:
        description "chapters/2/script-ch2_1.rpy:162 Точно? Ну, раз так — хорошо."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Точно? Ну, раз так — хорошо." timeout 60.0
        assert "Точно? Ну, раз так — хорошо."
    testcase d_0038:
        description "chapters/2/script-ch2_1.rpy:168 Ты за мной следила, что ли?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ты за мной следила, что ли?" timeout 60.0
        assert "Ты за мной следила, что ли?"
    testcase d_0039:
        description "chapters/2/script-ch2_1.rpy:172 А? Почему?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А? Почему?" timeout 60.0
        assert "А? Почему?"
    testcase d_0040:
        description "chapters/2/script-ch2_1.rpy:176 Я подумал, ты следишь за ними из беспокойств"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Я думал, ты за Сиесту и Харуну беспокоишься, вот и следишь за мной." timeout 60.0
        assert "Я думал, ты за Сиесту и Харуну беспокоишься, вот и следишь за мной."
    testcase d_0041:
        description "chapters/2/script-ch2_1.rpy:180 Почему мне вообще нужно следить за каждым ша"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "С какой стати мне следить за каждым шагом своего фамильяра?! Погоди-ка, Сайто… А ты что, и вправду что-то замышлял?" timeout 60.0
        assert "С какой стати мне следить за каждым шагом своего фамильяра?! Погоди-ка, Сайто… А ты что, и вправду что-то замышлял?"
    testcase d_0042:
        description "chapters/2/script-ch2_1.rpy:187 Нет, вовсе не так… Я бы не стал делать ничег"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Никак нет… Я бы в жизни не позволил себе ничего подобного. Клянусь небесами!" timeout 60.0
        assert "Никак нет… Я бы в жизни не позволил себе ничего подобного. Клянусь небесами!"
    testcase d_0043:
        description "chapters/2/script-ch2_1.rpy:191 Правда? Ну, раз так — ладно."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Правда? Ну, раз так — ладно." timeout 60.0
        assert "Правда? Ну, раз так — ладно."
    testcase d_0044:
        description "chapters/2/script-ch2_1.rpy:195 Если ты что-то выкидывал — получишь наказани"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А то, если ты к кому-нибудь из них приставал, я уж тебя накажу как следует." timeout 60.0
        assert "А то, если ты к кому-нибудь из них приставал, я уж тебя накажу как следует."
    testcase d_0045:
        description "chapters/2/script-ch2_1.rpy:200 А, кстати — как там Харуна?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Кстати, а как там Харуна?" timeout 60.0
        assert "Кстати, а как там Харуна?"
    testcase d_0046:
        description "chapters/2/script-ch2_1.rpy:204 Похоже, она ещё не проснулась."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Похоже, она ещё не проснулась." timeout 60.0
        assert "Похоже, она ещё не проснулась."
    testcase d_0047:
        description "chapters/2/script-ch2_1.rpy:208 Ишь ты, оказывается, есть соня и похуже меня"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Вот так-то! Оказывается, кто-то любит поспать ещё больше меня!" timeout 60.0
        assert "Вот так-то! Оказывается, кто-то любит поспать ещё больше меня!"
    testcase d_0048:
        description "chapters/2/script-ch2_1.rpy:212 Это ж совсем не повод для гордости, да?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Нашла чем гордиться!" timeout 60.0
        assert "Нашла чем гордиться!"
    testcase d_0049:
        description "chapters/2/script-ch2_1.rpy:217 А, Харуна-сан… …О?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Харуна-сан… Ой…" timeout 60.0
        assert "Харуна-сан… Ой…"
    testcase d_0050:
        description "chapters/2/script-ch2_1.rpy:221 …Что случилось, Сиеста?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "…Что случилось, Сиеста?" timeout 60.0
        assert "…Что случилось, Сиеста?"
    testcase d_0051:
        description "chapters/2/script-ch2_1.rpy:227 Харуна-сан, у вас бледное лицо. И температур"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Харуна-сан совсем бледная. И у неё, кажется, жар…" timeout 60.0
        assert "Харуна-сан совсем бледная. И у неё, кажется, жар…"
    testcase d_0052:
        description "chapters/2/script-ch2_1.rpy:230 …Хирага-кун… Луиза-сан, Сиеста-сан… Простите"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "…Хирага-кун… Луиза-сан, Сиеста-сан… Простите." timeout 60.0
        assert "…Хирага-кун… Луиза-сан, Сиеста-сан… Простите."
    testcase d_0053:
        description "chapters/2/script-ch2_1.rpy:233 П-почему ты извиняешься! Соберись!"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Д-да за что ты извиняешься?! Держись!" timeout 60.0
        assert "Д-да за что ты извиняешься?! Держись!"
    testcase d_0054:
        description "chapters/2/script-ch2_1.rpy:236 Тело тяжёлое, и силы совсем нет…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Такая слабость… Совсем сил нет…" timeout 60.0
        assert "Такая слабость… Совсем сил нет…"
    testcase d_0055:
        description "chapters/2/script-ch2_1.rpy:239 Понял, больше не говори. Прости, Сиеста — ра"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Понял, не надо больше ничего говорить. Извини, Сиеста, можешь разбудить Монморанси?" timeout 60.0
        assert "Понял, не надо больше ничего говорить. Извини, Сиеста, можешь разбудить Монморанси?"
    testcase d_0056:
        description "chapters/2/script-ch2_1.rpy:242 Да, поняла."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Да, поняла." timeout 60.0
        assert "Да, поняла."
    testcase d_0057:
        description "chapters/2/script-ch2_1.rpy:246 Совсем вы спать людям не даёте — с самого ут"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ну и народ! Подняли меня ни свет ни заря… Сколько же с вами хлопот. Хотя я, конечно, обещала помочь…" timeout 60.0
        assert "Ну и народ! Подняли меня ни свет ни заря… Сколько же с вами хлопот. Хотя я, конечно, обещала помочь…"
    testcase d_0058:
        description "chapters/2/script-ch2_1.rpy:249 Прости, Монморанси. Ну как там Харуна?!"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Прости, Монморанси. Ну как там Харуна?!" timeout 60.0
        assert "Прости, Монморанси. Ну как там Харуна?!"
    testcase d_0059:
        description "chapters/2/script-ch2_1.rpy:253 Хм. Похоже, она ещё не привыкла к смене обст"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Хм. Похоже, она ещё не привыкла к смене обстановки — отсюда и температура." timeout 60.0
        assert "Хм. Похоже, она ещё не привыкла к смене обстановки — отсюда и температура."
    testcase d_0060:
        description "chapters/2/script-ch2_1.rpy:256 Вчера ей стало лучше, так что я расслабилась"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Вчера ей вроде полегчало, вот я и успокоилась раньше времени. Пусть пока полежит." timeout 60.0
        assert "Вчера ей вроде полегчало, вот я и успокоилась раньше времени. Пусть пока полежит."
    testcase d_0061:
        description "chapters/2/script-ch2_1.rpy:259 Простите, что доставляю хлопоты."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Простите, что доставляю хлопоты." timeout 60.0
        assert "Простите, что доставляю хлопоты."
    testcase d_0062:
        description "chapters/2/script-ch2_1.rpy:262 Раз так считаешь — скорее выздоравливай."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Раз так считаешь — скорее выздоравливай." timeout 60.0
        assert "Раз так считаешь — скорее выздоравливай."
    testcase d_0063:
        description "chapters/2/script-ch2_1.rpy:265 Да…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Да…" timeout 60.0
        assert "Да…"
    testcase d_0064:
        description "chapters/2/script-ch2_1.rpy:269 К тому же пора идти на урок."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А нам, между прочим, уже пора на урок." timeout 60.0
        assert "А нам, между прочим, уже пора на урок."
    testcase d_0065:
        description "chapters/2/script-ch2_1.rpy:272 Ой, надо поспешить в комнату и собраться."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ой, надо поспешить в комнату и собраться." timeout 60.0
        assert "Ой, надо поспешить в комнату и собраться."
    testcase d_0066:
        description "chapters/2/script-ch2_1.rpy:276 Раз сегодня Луиза встала пораньше, я думал, "
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Раз сегодня Луиза встала пораньше, я думал, у нас ещё будет время…" timeout 60.0
        assert "Раз сегодня Луиза встала пораньше, я думал, у нас ещё будет время…"
    testcase d_0067:
        description "chapters/2/script-ch2_1.rpy:280 Да хватит! Пойдём уже на урок."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Да хватит! Пойдём уже на урок." timeout 60.0
        assert "Да хватит! Пойдём уже на урок."
    testcase d_0068:
        description "chapters/2/script-ch2_1.rpy:284 Э-э? Ай, ай! Я же сказал — хватит тянуть! А "
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Чего? Ай-ай-ай, да не тяни ты меня! Ты же ещё не переоделась!" timeout 60.0
        assert "Чего? Ай-ай-ай, да не тяни ты меня! Ты же ещё не переоделась!"
    testcase d_0069:
        description "chapters/2/script-ch2_1.rpy:288 А…!! Сейчас переоденусь, так что выйди из ко"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ой!.. Сейчас переоденусь. А ты выйди!" timeout 60.0
        assert "Ой!.. Сейчас переоденусь. А ты выйди!"
    testcase d_0070:
        description "chapters/2/script-ch2_1.rpy:292 Что? Я должен её переодевать?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А? Разве не я должен помогать тебе одеваться?" timeout 60.0
        assert "А? Разве не я должен помогать тебе одеваться?"
    testcase d_0071:
        description "chapters/2/script-ch2_1.rpy:297 Сайто-сан…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Сайто-сан…" timeout 60.0
        assert "Сайто-сан…"
    testcase d_0072:
        description "chapters/2/script-ch2_1.rpy:303 Хирага-кун…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Хирага-кун…" timeout 60.0
        assert "Хирага-кун…"
    testcase d_0073:
        description "chapters/2/script-ch2_1.rpy:308 Ты просто ниже некуда…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ну и мерзавец…" timeout 60.0
        assert "Ну и мерзавец…"
    testcase d_0074:
        description "chapters/2/script-ch2_1.rpy:313 Что…? Что…?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Что…? Что…?" timeout 60.0
        assert "Что…? Что…?"
    testcase d_0075:
        description "chapters/2/script-ch2_1.rpy:318 Поскорее выходи из комнаты! Сиеста меня пере"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Да выйди ты наконец! Сиеста поможет мне одеться." timeout 60.0
        assert "Да выйди ты наконец! Сиеста поможет мне одеться."
    testcase d_0076:
        description "chapters/2/script-ch2_1.rpy:321 Да, поняла. Сайто-сан, простите, но побудьте"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Конечно. Сайто-сан, простите, не могли бы вы немного подождать в коридоре?" timeout 60.0
        assert "Конечно. Сайто-сан, простите, не могли бы вы немного подождать в коридоре?"
    testcase d_0077:
        description "chapters/2/script-ch2_1.rpy:324 Не тяни — выходи!"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Не тяни — выходи!" timeout 60.0
        assert "Не тяни — выходи!"
    testcase d_0078:
        description "chapters/2/script-ch2_1.rpy:329 Д-да."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Д-да." timeout 60.0
        assert "Д-да."
    testcase d_0079:
        description "chapters/2/script-ch2_1.rpy:334 Совсем она волнуется из-за чужого взгляда… Ч"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "С каких это пор Луизу волнует, что подумают другие? Что на неё сегодня нашло?" timeout 60.0
        assert "С каких это пор Луизу волнует, что подумают другие? Что на неё сегодня нашло?"
    testcase d_0080:
        description "chapters/2/script-ch2_1.rpy:339 В итоге всё равно опоздали!"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "В итоге всё равно опоздали!" timeout 60.0
        assert "В итоге всё равно опоздали!"
    testcase d_0081:
        description "chapters/2/script-ch2_1.rpy:342 Ну, опоздали же из-за того, что Сайто не вых"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А если бы ты, Сайто, сразу вышел из комнаты, мы бы и не опоздали!" timeout 60.0
        assert "А если бы ты, Сайто, сразу вышел из комнаты, мы бы и не опоздали!"
    testcase d_0082:
        description "chapters/2/script-ch2_1.rpy:346 И это моя вина, что ли?!"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "И это моя вина, что ли?!" timeout 60.0
        assert "И это моя вина, что ли?!"
    testcase d_0083:
        description "chapters/2/script-ch2_1.rpy:350 Мадемуазель Вальер. Что случилось этим утром"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Мадемуазель Вальер, что за шум с утра пораньше?" timeout 60.0
        assert "Мадемуазель Вальер, что за шум с утра пораньше?"
    testcase d_0084:
        description "chapters/2/script-ch2_1.rpy:354 Э… ээ!? А, нет, ну, ничего. Профессор Кольбе"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ч-что?! А, нет, ничего, профессор Кольбер." timeout 60.0
        assert "Ч-что?! А, нет, ничего, профессор Кольбер."
    testcase d_0085:
        description "chapters/2/script-ch2_1.rpy:357 Понятно. Так-то хорошо, но урок скоро начнёт"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Что ж, хорошо. Урок вот-вот начнётся, так что отложите, пожалуйста, разговоры на потом." timeout 60.0
        assert "Что ж, хорошо. Урок вот-вот начнётся, так что отложите, пожалуйста, разговоры на потом."
    testcase d_0086:
        description "chapters/2/script-ch2_1.rpy:360 Да."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0087:
        description "chapters/2/script-ch2_1.rpy:364 Кхм. Прежде чем начать урок, есть кое-что, о"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Кхм. Прежде чем начать урок, я хочу вас кое о чём предупредить." timeout 60.0
        assert "Кхм. Прежде чем начать урок, я хочу вас кое о чём предупредить."
    testcase d_0088:
        description "chapters/2/script-ch2_1.rpy:367 В последнее время некоторые из вас, должно б"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Думаю, кое-кто из вас уже слышал о {i}«бомбисте»{/i}…" timeout 60.0
        assert "Думаю, кое-кто из вас уже слышал о {i}«бомбисте»{/i}…"
    testcase d_0089:
        description "chapters/2/script-ch2_1.rpy:371 Профессор Кольбер? А, вы про того, кто устра"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Профессор Кольбер? А, вы про того, кто устраивает взрывы в Тристании?" timeout 60.0
        assert "Профессор Кольбер? А, вы про того, кто устраивает взрывы в Тристании?"
    testcase d_0090:
        description "chapters/2/script-ch2_1.rpy:375 Именно… Речь о том бомбисте."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Именно… Речь о том бомбисте." timeout 60.0
        assert "Именно… Речь о том бомбисте."
    testcase d_0091:
        description "chapters/2/script-ch2_1.rpy:378 За последние несколько месяцев в Тристании в"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "За последние месяцы в Тристании взорвано несколько зданий. Кто за этим стоит, до сих пор неизвестно." timeout 60.0
        assert "За последние месяцы в Тристании взорвано несколько зданий. Кто за этим стоит, до сих пор неизвестно."
    testcase d_0092:
        description "chapters/2/script-ch2_1.rpy:381 Не думаю, что ущерб дойдёт до академии, но м"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Не думаю, что Академии что-то угрожает. Однако нам предписано соблюдать особую осторожность во время поездок в Тристанию." timeout 60.0
        assert "Не думаю, что Академии что-то угрожает. Однако нам предписано соблюдать особую осторожность во время поездок в Тристанию."
    testcase d_0093:
        description "chapters/2/script-ch2_1.rpy:385 Ни в коем случае не пытайтесь поймать его са"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ни в коем случае не пытайтесь поймать его сами и не делайте ничего опрометчивого. Понятно?" timeout 60.0
        assert "Ни в коем случае не пытайтесь поймать его сами и не делайте ничего опрометчивого. Понятно?"
    testcase d_0094:
        description "chapters/2/script-ch2_1.rpy:389 Ух ты, и такие люди на свете есть."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Вот ведь какие опасные типы бывают…" timeout 60.0
        assert "Вот ведь какие опасные типы бывают…"
    testcase d_0095:
        description "chapters/2/script-ch2_1.rpy:393 Ну, это нас в общем-то не касается."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ну, нас-то это не касается." timeout 60.0
        assert "Ну, нас-то это не касается."
    testcase d_0096:
        description "chapters/2/script-ch2_1.rpy:396 Ну да…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ну да…" timeout 60.0
        assert "Ну да…"
    testcase d_0097:
        description "chapters/2/script-ch2_1.rpy:404 Мы тоже пойдём его ловить?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Мы тоже пойдём его ловить?" timeout 60.0
        assert "Мы тоже пойдём его ловить?"
    testcase d_0098:
        description "chapters/2/script-ch2_1.rpy:408 Слушай, что тебе говорят. Профессор Кольбер "
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ты вообще слушал? Профессор Кольбер же только что сказал, чтобы мы и думать не смели о таких глупостях!" timeout 60.0
        assert "Ты вообще слушал? Профессор Кольбер же только что сказал, чтобы мы и думать не смели о таких глупостях!"
    testcase d_0099:
        description "chapters/2/script-ch2_1.rpy:415 Я и так знаю, но…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Я и так знаю, но…" timeout 60.0
        assert "Я и так знаю, но…"
    testcase d_0100:
        description "chapters/2/script-ch2_1.rpy:419 Тогда не говори лишнего. Понятно?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Вот и не предлагай всяких глупостей. Ясно?" timeout 60.0
        assert "Вот и не предлагай всяких глупостей. Ясно?"
    testcase d_0101:
        description "chapters/2/script-ch2_1.rpy:423 Д-да."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Д-да." timeout 60.0
        assert "Д-да."
    testcase d_0102:
        description "chapters/2/script-ch2_1.rpy:431 Впрочем, я бы позавтракал."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А я бы сейчас лучше позавтракал." timeout 60.0
        assert "А я бы сейчас лучше позавтракал."
    testcase d_0103:
        description "chapters/2/script-ch2_1.rpy:435 Ха?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0104:
        description "chapters/2/script-ch2_1.rpy:439 Да просто всё время что-то было, и после под"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Да с утра то одно, то другое, так и не успел позавтракать. Есть хочется!" timeout 60.0
        assert "Да с утра то одно, то другое, так и не успел позавтракать. Есть хочется!"
    testcase d_0105:
        description "chapters/2/script-ch2_1.rpy:443 Терпи до обеда."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Терпи до обеда." timeout 60.0
        assert "Терпи до обеда."
    testcase d_0106:
        description "chapters/2/script-ch2_1.rpy:447 У-у, я ничего плохого не сделал — мне без ед"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ну вот, я даже не провинился, а меня уже без еды оставили!" timeout 60.0
        assert "Ну вот, я даже не провинился, а меня уже без еды оставили!"
    testcase d_0107:
        description "chapters/2/script-ch2_1.rpy:450 Раз так, надо было сразу попросить Сиесту пр"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Раз так, надо было сразу попросить Сиесту принести мне что-нибудь." timeout 60.0
        assert "Раз так, надо было сразу попросить Сиесту принести мне что-нибудь."
    testcase d_0108:
        description "chapters/2/script-ch2_1.rpy:454 Ладно уж. Только веди себя хорошо, а то и об"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Да угомонись ты! Будешь ныть — и без обеда останешься!" timeout 60.0
        assert "Да угомонись ты! Будешь ныть — и без обеда останешься!"
    testcase d_0109:
        description "chapters/2/script-ch2_1.rpy:458 Д-да."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Д-да." timeout 60.0
        assert "Д-да."
    testcase d_0110:
        description "chapters/2/script-ch2_2.rpy:10 Что ж, тогда начнём сегодняшний урок. Хм, на"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Что ж, тогда начнём сегодняшний урок. Хм, на чём же мы остановились в прошлый раз?" timeout 60.0
        assert "Что ж, тогда начнём сегодняшний урок. Хм, на чём же мы остановились в прошлый раз?"
    testcase d_0111:
        description "chapters/2/script-ch2_2.rpy:14 Ах да, это был повтор общей теории четырёх с"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Ах да, мы с вами повторяли основы учения о четырёх стихиях…" timeout 60.0
        assert "Ах да, мы с вами повторяли основы учения о четырёх стихиях…"
    testcase d_0112:
        description "chapters/2/script-ch2_2.rpy:16 Тогда сегодня я расскажу о каждой стихии чут"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Тогда сегодня я расскажу о каждой стихии чуть подробнее." timeout 60.0
        assert "Тогда сегодня я расскажу о каждой стихии чуть подробнее."
    testcase d_0113:
        description "chapters/2/script-ch2_2.rpy:18 Вы, конечно, и сами знаете свою стихию по оп"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Вы, конечно, уже многое знаете о своей стихии из собственного опыта, но важно хорошо разбираться во всех четырёх." timeout 60.0
        assert "Вы, конечно, уже многое знаете о своей стихии из собственного опыта, но важно хорошо разбираться во всех четырёх."
    testcase d_0114:
        description "chapters/2/script-ch2_2.rpy:22 Всё-таки все усердно слушают урок. Не видно,"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "До чего же внимательно все слушают! Никто даже не отвлекается." timeout 60.0
        assert "До чего же внимательно все слушают! Никто даже не отвлекается."
    testcase d_0115:
        description "chapters/2/script-ch2_2.rpy:24 Но для меня этот урок скучный. Даже если пос"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "А мне-то скука смертная. Сколько ни слушай, колдовать от этого не научишься." timeout 60.0
        assert "А мне-то скука смертная. Сколько ни слушай, колдовать от этого не научишься."
    testcase d_0116:
        description "chapters/2/script-ch2_2.rpy:25 Кстати, как там Харуна?"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Кстати, как там Харуна?" timeout 60.0
        assert "Кстати, как там Харуна?"
    testcase d_0117:
        description "chapters/2/script-ch2_2.rpy:26 Я оставил заботу о ней Сиесте, но и Сиеста, "
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Я, конечно, попросил Сиесту за ней приглядеть, но пока она на работе, Харуна ведь одна…" timeout 60.0
        assert "Я, конечно, попросил Сиесту за ней приглядеть, но пока она на работе, Харуна ведь одна…"
    testcase d_0118:
        description "chapters/2/script-ch2_2.rpy:27 Хм…"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Хм…" timeout 60.0
        assert "Хм…"
    testcase d_0119:
        description "chapters/2/script-ch2_2.rpy:33 Так, раз решено, то сразу же…"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Ну, решено. Чего тянуть…" timeout 60.0
        assert "Ну, решено. Чего тянуть…"
    testcase d_0120:
        description "chapters/2/script-ch2_2.rpy:37 М? Что такое?"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "М? Что такое?" timeout 60.0
        assert "М? Что такое?"
    testcase d_0121:
        description "chapters/2/script-ch2_2.rpy:41 Слушай, извини, но я ненадолго сбегу с урока"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Слушай, извини, но я ненадолго сбегу с урока." timeout 60.0
        assert "Слушай, извини, но я ненадолго сбегу с урока."
    testcase d_0122:
        description "chapters/2/script-ch2_2.rpy:45 Погоди, что ты говоришь? Думаешь, фамильяру "
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Ты что такое говоришь? С каких это пор фамильяру можно уходить с урока, пока его хозяйка занимается?" timeout 60.0
        assert "Ты что такое говоришь? С каких это пор фамильяру можно уходить с урока, пока его хозяйка занимается?"
    testcase d_0123:
        description "chapters/2/script-ch2_2.rpy:51 Ну и что? Если присмотреться, есть же фамиль"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "А что такого? Ты оглянись, тут же не все фамильяры." timeout 60.0
        assert "А что такого? Ты оглянись, тут же не все фамильяры."
    testcase d_0124:
        description "chapters/2/script-ch2_2.rpy:55 Это про фамильяров, которые вообще не могут "
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Так это те, что в класс не помещаются! А ты человек, вот и сиди тихо." timeout 60.0
        assert "Так это те, что в класс не помещаются! А ты человек, вот и сиди тихо."
    testcase d_0125:
        description "chapters/2/script-ch2_2.rpy:59 Ладно-о."
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Ладно-о." timeout 60.0
        assert "Ладно-о."
    testcase d_0126:
        description "chapters/2/script-ch2_2.rpy:62 Хотя сказал, но всё же волнуюсь. Может, сход"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Сказать-то я сказал… А всё-таки тревожно за Харуну. Может, всё же сходить проведать её?.." timeout 60.0
        assert "Сказать-то я сказал… А всё-таки тревожно за Харуну. Может, всё же сходить проведать её?.."
    testcase d_0127:
        description "chapters/2/script-ch2_2.rpy:68 Раз уж решил оставить всё Сиесте, буду споко"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Раз уж решил оставить всё Сиесте, буду спокойно слушать урок." timeout 60.0
        assert "Раз уж решил оставить всё Сиесте, буду спокойно слушать урок."
    testcase d_0128:
        description "chapters/2/script-ch2_2.rpy:74 …"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0129:
        description "chapters/2/script-ch2_2.rpy:78 Да, чаще всего люди попадают в ловушку образ"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Понимаете, зачастую мы судим о стихии по одному лишь её названию. И тем самым упускаем из виду многие её возможности…" timeout 60.0
        assert "Понимаете, зачастую мы судим о стихии по одному лишь её названию. И тем самым упускаем из виду многие её возможности…"
    testcase d_0130:
        description "chapters/2/script-ch2_2.rpy:81 Нет, всё равно ничего не понимаю. Если не мо"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Нет, всё равно ни слова не понимаю. Как тут заинтересуешься магией, если сам колдовать не можешь?" timeout 60.0
        assert "Нет, всё равно ни слова не понимаю. Как тут заинтересуешься магией, если сам колдовать не можешь?"
    testcase d_0131:
        description "chapters/2/script-ch2_2.rpy:84 Всё-таки волнуюсь. Может, сходить проведать "
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Всё-таки волнуюсь. Может, сходить проведать Харуну…" timeout 60.0
        assert "Всё-таки волнуюсь. Может, сходить проведать Харуну…"
    testcase d_0132:
        description "chapters/2/script-ch2_2.rpy:90 Я волнуюсь за Харуну, но решил оставить всё "
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Я волнуюсь за Харуну, но решил оставить всё Сиесте, и прогуливать урок нельзя…" timeout 60.0
        assert "Я волнуюсь за Харуну, но решил оставить всё Сиесте, и прогуливать урок нельзя…"
    testcase d_0133:
        description "chapters/2/script-ch2_2.rpy:94 Хм, хм…"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Хм, хм…" timeout 60.0
        assert "Хм, хм…"
    testcase d_0134:
        description "chapters/2/script-ch2_2.rpy:98 Эй, что с тобой? Ты всё это время только мыч"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Эй, что с тобой? Ты всё это время только мычишь…" timeout 60.0
        assert "Эй, что с тобой? Ты всё это время только мычишь…"
    testcase d_0135:
        description "chapters/2/script-ch2_2.rpy:101 Слушай, извини, но я ненадолго сбегу с урока"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Слушай, извини, но я ненадолго сбегу с урока." timeout 60.0
        assert "Слушай, извини, но я ненадолго сбегу с урока."
    testcase d_0136:
        description "chapters/2/script-ch2_2.rpy:105 Погоди, что ты говоришь? Думаешь, фамильяру "
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Ты что такое говоришь? С каких это пор фамильяру можно уходить с урока, пока его хозяйка занимается?" timeout 60.0
        assert "Ты что такое говоришь? С каких это пор фамильяру можно уходить с урока, пока его хозяйка занимается?"
    testcase d_0137:
        description "chapters/2/script-ch2_2.rpy:108 Ну и что? Если присмотреться, есть же фамиль"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "А что такого? Ты оглянись, тут же не все фамильяры." timeout 60.0
        assert "А что такого? Ты оглянись, тут же не все фамильяры."
    testcase d_0138:
        description "chapters/2/script-ch2_2.rpy:112 Это про фамильяров, которые вообще не могут "
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Так это те, что в класс не помещаются! А ты человек, вот и сиди тихо." timeout 60.0
        assert "Так это те, что в класс не помещаются! А ты человек, вот и сиди тихо."
    testcase d_0139:
        description "chapters/2/script-ch2_2.rpy:116 Ладно-о."
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Ладно-о." timeout 60.0
        assert "Ладно-о."
    testcase d_0140:
        description "chapters/2/script-ch2_2.rpy:119 Хотя сказал, но всё же волнуюсь. Может, сход"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Сказать-то я сказал… А всё-таки тревожно за Харуну. Может, всё же сходить проведать её?.." timeout 60.0
        assert "Сказать-то я сказал… А всё-таки тревожно за Харуну. Может, всё же сходить проведать её?.."
    testcase d_0141:
        description "chapters/2/script-ch2_2.rpy:128 Ну, раз так, дальше я на тебя полагаюсь."
        $ qa_reset_state()
        run Jump("hallway_ch2_2")
        advance until "Ладно, я пошёл. Прикрой меня, хорошо?" timeout 60.0
        assert "Ладно, я пошёл. Прикрой меня, хорошо?"
    testcase d_0142:
        description "chapters/2/script-ch2_2.rpy:136 Никаких «полагаюсь»! Ах, постой!"
        $ qa_reset_state()
        run Jump("hallway_ch2_2")
        advance until "Что значит «прикрой»?! Эй, а ну вернись!" timeout 60.0
        assert "Что значит «прикрой»?! Эй, а ну вернись!"
    testcase d_0143:
        description "chapters/2/script-ch2_2.rpy:138 М? Что-то случилось, мадемуазель Вальер?"
        $ qa_reset_state()
        run Jump("hallway_ch2_2")
        advance until "М? Что-то случилось, мадемуазель Вальер?" timeout 60.0
        assert "М? Что-то случилось, мадемуазель Вальер?"
    testcase d_0144:
        description "chapters/2/script-ch2_2.rpy:140 А, нет, ничего. П-просто мой глупый фамильяр"
        $ qa_reset_state()
        run Jump("hallway_ch2_2")
        advance until "А, нет, ничего! П-просто мой бестолковый фамильяр сказал, что ему надо в туалет. О-хо-хо-хо!" timeout 60.0
        assert "А, нет, ничего! П-просто мой бестолковый фамильяр сказал, что ему надо в туалет. О-хо-хо-хо!"
    testcase d_0145:
        description "chapters/2/script-ch2_2.rpy:146 Ох, по возвращении мне, похоже, здорово влет"
        $ qa_reset_state()
        run Jump("hallway_ch2_2")
        advance until "Ох, по возвращении мне, похоже, здорово влетит…" timeout 60.0
        assert "Ох, по возвращении мне, похоже, здорово влетит…"
    testcase d_0146:
        description "chapters/2/script-ch2_2.rpy:158 Харуна? Это я, Сайто…"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Харуна? Это я, Сайто…" timeout 60.0
        assert "Харуна? Это я, Сайто…"
    testcase d_0147:
        description "chapters/2/script-ch2_2.rpy:160 А, Хирага-кун!? П-погоди минутку. Сейчас отк"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Ой, Хирага-кун?! П-погоди минутку! Сейчас открою." timeout 60.0
        assert "Ой, Хирага-кун?! П-погоди минутку! Сейчас открою."
    testcase d_0148:
        description "chapters/2/script-ch2_2.rpy:167 Ч-что такое? Разве у тебя не урок?"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Ч-что такое? Разве у тебя не урок?" timeout 60.0
        assert "Ч-что такое? Разве у тебя не урок?"
    testcase d_0149:
        description "chapters/2/script-ch2_2.rpy:171 Я пришёл проведать тебя… Ты в порядке? У теб"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Я пришёл проведать тебя… Ты в порядке? У тебя всё ещё лицо красное." timeout 60.0
        assert "Я пришёл проведать тебя… Ты в порядке? У тебя всё ещё лицо красное."
    testcase d_0150:
        description "chapters/2/script-ch2_2.rpy:173 А, а-а… угу. Прости. Мне всё ещё как-то нехо"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "А, а-а… угу. Прости. Мне всё ещё как-то нехорошо." timeout 60.0
        assert "А, а-а… угу. Прости. Мне всё ещё как-то нехорошо."
    testcase d_0151:
        description "chapters/2/script-ch2_2.rpy:175 Плохо дело, надо тебе как следует выспаться."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Так тебе же лежать надо! Хотя это я тебя и разбудил… Прости." timeout 60.0
        assert "Так тебе же лежать надо! Хотя это я тебя и разбудил… Прости."
    testcase d_0152:
        description "chapters/2/script-ch2_2.rpy:177 А, нет. Всё не так."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Да нет, ты меня не разбудил." timeout 60.0
        assert "Да нет, ты меня не разбудил."
    testcase d_0153:
        description "chapters/2/script-ch2_2.rpy:179 Ладно, возвращайся в постель. Тебе надо спок"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Давай-ка обратно в постель. Тебе нужен покой." timeout 60.0
        assert "Давай-ка обратно в постель. Тебе нужен покой."
    testcase d_0154:
        description "chapters/2/script-ch2_2.rpy:181 У-угу."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "У-угу." timeout 60.0
        assert "У-угу."
    testcase d_0155:
        description "chapters/2/script-ch2_2.rpy:187 Э-э… вода в тазике. Полотенце, полотенце…"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Э-э… вода в тазике. Полотенце, полотенце…" timeout 60.0
        assert "Э-э… вода в тазике. Полотенце, полотенце…"
    testcase d_0156:
        description "chapters/2/script-ch2_2.rpy:188 …"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0157:
        description "chapters/2/script-ch2_2.rpy:190 Вот, если приложить полотенце ко лбу, станет"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Вот, приложи ко лбу холодное полотенце. Так полегче?" timeout 60.0
        assert "Вот, приложи ко лбу холодное полотенце. Так полегче?"
    testcase d_0158:
        description "chapters/2/script-ch2_2.rpy:194 Угу… спасибо, Хирага-кун."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Угу… спасибо, Хирага-кун." timeout 60.0
        assert "Угу… спасибо, Хирага-кун."
    testcase d_0159:
        description "chapters/2/script-ch2_2.rpy:196 Да ничего. Хотя больше я и не умею."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Да не за что. Больше я всё равно ничем помочь не могу." timeout 60.0
        assert "Да не за что. Больше я всё равно ничем помочь не могу."
    testcase d_0160:
        description "chapters/2/script-ch2_2.rpy:200 Слушай, Хирага-кун…"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Слушай, Хирага-кун…" timeout 60.0
        assert "Слушай, Хирага-кун…"
    testcase d_0161:
        description "chapters/2/script-ch2_2.rpy:202 Ха?"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0162:
        description "chapters/2/script-ch2_2.rpy:204 Хирага-кун, ты правда фамильяр? Такой же, ка"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Хирага-кун, ты правда фамильяр? Такой же, как то чудовище, похожее на дракона?" timeout 60.0
        assert "Хирага-кун, ты правда фамильяр? Такой же, как то чудовище, похожее на дракона?"
    testcase d_0163:
        description "chapters/2/script-ch2_2.rpy:206 Хм. Ну, если об этом, то рассказывать долго,"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Ну… Это долгая история. В общем, сейчас я фамильяр Луизы." timeout 60.0
        assert "Ну… Это долгая история. В общем, сейчас я фамильяр Луизы."
    testcase d_0164:
        description "chapters/2/script-ch2_2.rpy:208 Ну, хоть я и фамильяр, но стираю, убираю… в "
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Ну, хоть я и фамильяр, но стираю, убираю… в общем, что-то вроде горничной?" timeout 60.0
        assert "Ну, хоть я и фамильяр, но стираю, убираю… в общем, что-то вроде горничной?"
    testcase d_0165:
        description "chapters/2/script-ch2_2.rpy:210 Горничная… Луизы-сан?"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Горничная… Луизы-сан?" timeout 60.0
        assert "Горничная… Луизы-сан?"
    testcase d_0166:
        description "chapters/2/script-ch2_2.rpy:212 Н-нет… Я и с мечом иногда сражаюсь. Правда, "
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Н-нет, погоди! Я ведь иногда и на мечах дерусь! Правда… очень редко." timeout 60.0
        assert "Н-нет, погоди! Я ведь иногда и на мечах дерусь! Правда… очень редко."
    testcase d_0167:
        description "chapters/2/script-ch2_2.rpy:214 Сражаешься…"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Сражаешься…" timeout 60.0
        assert "Сражаешься…"
    testcase d_0168:
        description "chapters/2/script-ch2_2.rpy:216 Опасные моменты, правда, бывали…"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Опасные моменты, правда, бывали…" timeout 60.0
        assert "Опасные моменты, правда, бывали…"
    testcase d_0169:
        description "chapters/2/script-ch2_2.rpy:218 Но всё же в этом незнакомом мире она меня со"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Но в этом чужом мире она меня и кормит, и под крышей своей приютила. Так что она и правда моя хозяйка." timeout 60.0
        assert "Но в этом чужом мире она меня и кормит, и под крышей своей приютила. Так что она и правда моя хозяйка."
    testcase d_0170:
        description "chapters/2/script-ch2_2.rpy:220 Слушай… Хирага-кун."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Слушай… Хирага-кун." timeout 60.0
        assert "Слушай… Хирага-кун."
    testcase d_0171:
        description "chapters/2/script-ch2_2.rpy:222 Ха?"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0172:
        description "chapters/2/script-ch2_2.rpy:226 Можно я скажу тебе одну странную вещь?"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Можно я скажу тебе одну странную вещь?" timeout 60.0
        assert "Можно я скажу тебе одну странную вещь?"
    testcase d_0173:
        description "chapters/2/script-ch2_2.rpy:228 Странную вещь? Ну, давай…"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Странную вещь? Ну, давай…" timeout 60.0
        assert "Странную вещь? Ну, давай…"
    testcase d_0174:
        description "chapters/2/script-ch2_2.rpy:230 Знаешь, в этом мире ты, похоже, весело прово"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Тебе тут, похоже, так весело, Хирага-кун… Столько девушек вокруг. Мне от этого немного… одиноко." timeout 60.0
        assert "Тебе тут, похоже, так весело, Хирага-кун… Столько девушек вокруг. Мне от этого немного… одиноко."
    testcase d_0175:
        description "chapters/2/script-ch2_2.rpy:232 Что!?"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Чего?!" timeout 60.0
        assert "Чего?!"
    testcase d_0176:
        description "chapters/2/script-ch2_2.rpy:234 Да нет же, вовсе не так весело. Правда."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Да нет же, совсем мне не весело! Честное-пречестное слово!" timeout 60.0
        assert "Да нет же, совсем мне не весело! Честное-пречестное слово!"
    testcase d_0177:
        description "chapters/2/script-ch2_2.rpy:238 Вот как?"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Вот как?" timeout 60.0
        assert "Вот как?"
    testcase d_0178:
        description "chapters/2/script-ch2_2.rpy:240 С Луизой-сан ты, похоже, совсем не против, д"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "А мне показалось, что тебе нравится Луиза-сан. Да и с Сиестой-сан вы, похоже, очень близки." timeout 60.0
        assert "А мне показалось, что тебе нравится Луиза-сан. Да и с Сиестой-сан вы, похоже, очень близки."
    testcase d_0179:
        description "chapters/2/script-ch2_2.rpy:242 Мне почему-то стало одиноко — вдруг ты совсе"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Я подумала, а вдруг ты, Хирага-кун, совсем тут своим станешь? И мне так одиноко стало…" timeout 60.0
        assert "Я подумала, а вдруг ты, Хирага-кун, совсем тут своим станешь? И мне так одиноко стало…"
    testcase d_0180:
        description "chapters/2/script-ch2_2.rpy:244 Н-нет, всё не так. Просто так вышло. Да, про"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Н-нет, всё не так. Просто так вышло. Да, просто так показалось." timeout 60.0
        assert "Н-нет, всё не так. Просто так вышло. Да, просто так показалось."
    testcase d_0181:
        description "chapters/2/script-ch2_2.rpy:246 Хм, правда?"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Хм, правда?" timeout 60.0
        assert "Хм, правда?"
    testcase d_0182:
        description "chapters/2/script-ch2_2.rpy:252 Прошу прощения."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Прошу прощения." timeout 60.0
        assert "Прошу прощения."
    testcase d_0183:
        description "chapters/2/script-ch2_2.rpy:258 Харуна-сан, как вы себя чувствуете? Ой, п-по"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Харуна-сан, как вы себя чувствуете? Ой… С-Сайто-сан?! Что вы здесь делаете?" timeout 60.0
        assert "Харуна-сан, как вы себя чувствуете? Ой… С-Сайто-сан?! Что вы здесь делаете?"
    testcase d_0184:
        description "chapters/2/script-ch2_2.rpy:262 А, неужели ты пробрался на ночное свидание, "
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Неужели вы воспользовались тем, что нас с мадемуазель Вальер нет, и прокрались сюда на ночное свидание?!" timeout 60.0
        assert "Неужели вы воспользовались тем, что нас с мадемуазель Вальер нет, и прокрались сюда на ночное свидание?!"
    testcase d_0185:
        description "chapters/2/script-ch2_2.rpy:266 Да я ничего такого не делал! К тому же ещё д"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Да я ничего такого не делал! К тому же ещё даже не ночь…" timeout 60.0
        assert "Да я ничего такого не делал! К тому же ещё даже не ночь…"
    testcase d_0186:
        description "chapters/2/script-ch2_2.rpy:270 Да, верно… Это дурной сон… или наваждение. П"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Да, верно… Это дурной сон… или наваждение. Просто кошмар, вот! Так и есть!" timeout 60.0
        assert "Да, верно… Это дурной сон… или наваждение. Просто кошмар, вот! Так и есть!"
    testcase d_0187:
        description "chapters/2/script-ch2_2.rpy:272 Да я, э-это…"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Да я, э-это…" timeout 60.0
        assert "Да я, э-это…"
    testcase d_0188:
        description "chapters/2/script-ch2_2.rpy:279 Я беспокоился о Харуне… и просто забрёл сюда"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Я беспокоился о Харуне… и просто забрёл сюда." timeout 60.0
        assert "Я беспокоился о Харуне… и просто забрёл сюда."
    testcase d_0189:
        description "chapters/2/script-ch2_2.rpy:283 Хм… вот как."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Хм… вот как." timeout 60.0
        assert "Хм… вот как."
    testcase d_0190:
        description "chapters/2/script-ch2_2.rpy:291 …"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0191:
        description "chapters/2/script-ch2_2.rpy:297 Прогуляли урок, и вдвоём…"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Сбежали с урока… И теперь вы с ней наедине…" timeout 60.0
        assert "Сбежали с урока… И теперь вы с ней наедине…"
    testcase d_0192:
        description "chapters/2/script-ch2_2.rpy:299 Н-ну, э-э, Сиеста?"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Н-ну, э-э, Сиеста?" timeout 60.0
        assert "Н-ну, э-э, Сиеста?"
    testcase d_0193:
        description "chapters/2/script-ch2_2.rpy:303 Хирага-кун пришёл, потому что беспокоился об"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Хирага-кун пришёл, потому что беспокоился обо мне. Ничего плохого ведь…" timeout 60.0
        assert "Хирага-кун пришёл, потому что беспокоился обо мне. Ничего плохого ведь…"
    testcase d_0194:
        description "chapters/2/script-ch2_2.rpy:307 Вдвоём… В комнате, где никто не видит, вдвоё"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Наедине… В комнате, где вас никто не видит… Только вы двое…" timeout 60.0
        assert "Наедине… В комнате, где вас никто не видит… Только вы двое…"
    testcase d_0195:
        description "chapters/2/script-ch2_2.rpy:311 Сиеста? Слушай, я правда ничего постыдного н"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Сиеста? Слушай, я правда ничего постыдного не делал, ладно? И свидетель есть." timeout 60.0
        assert "Сиеста? Слушай, я правда ничего постыдного не делал, ладно? И свидетель есть."
    testcase d_0196:
        description "chapters/2/script-ch2_2.rpy:315 Свидетель? Кто же? Не говори, что Харуна-сан"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Свидетель? И кто же? Только не говорите, что Харуна-сан…" timeout 60.0
        assert "Свидетель? И кто же? Только не говорите, что Харуна-сан…"
    testcase d_0197:
        description "chapters/2/script-ch2_2.rpy:319 Нет, вот этот."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Нет, вот этот." timeout 60.0
        assert "Нет, вот этот."
    testcase d_0198:
        description "chapters/2/script-ch2_2.rpy:327 Я забыл кое-что и пришёл за этим."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Я тут кое-что забыл. Вот и вернулся." timeout 60.0
        assert "Я тут кое-что забыл. Вот и вернулся."
    testcase d_0199:
        description "chapters/2/script-ch2_2.rpy:331 Забыли? Разве мадемуазель Вальер что-то забы"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Забыли? А что забыла мадемуазель Вальер?" timeout 60.0
        assert "Забыли? А что забыла мадемуазель Вальер?"
    testcase d_0200:
        description "chapters/2/script-ch2_2.rpy:333 А, нет, это я забыл."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "А, нет, это я забыл." timeout 60.0
        assert "А, нет, это я забыл."
    testcase d_0201:
        description "chapters/2/script-ch2_2.rpy:335 Вы, Сайто-сан? И что же именно?"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Вы, Сайто-сан? И что же именно?" timeout 60.0
        assert "Вы, Сайто-сан? И что же именно?"
    testcase d_0202:
        description "chapters/2/script-ch2_2.rpy:339 Э-э… вот это."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Э-э… вот это." timeout 60.0
        assert "Э-э… вот это."
    testcase d_0203:
        description "chapters/2/script-ch2_2.rpy:348 Эй, эй, эй, ты что, сразу сваливаешь это на "
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Эй-эй-эй, а меня-то ты чего вдруг сюда приплёл?!" timeout 60.0
        assert "Эй-эй-эй, а меня-то ты чего вдруг сюда приплёл?!"
    testcase d_0204:
        description "chapters/2/script-ch2_2.rpy:351 Слушай, Дерфлингер. Я ведь просто вернулся в"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Слушай, Дерфлингер. Я ведь просто вернулся в комнату и разговаривал с Харуной, так?" timeout 60.0
        assert "Слушай, Дерфлингер. Я ведь просто вернулся в комнату и разговаривал с Харуной, так?"
    testcase d_0205:
        description "chapters/2/script-ch2_2.rpy:355 Успокойся, напарник и правда просто разговар"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Да ты не волнуйся. Мой напарник и вправду только болтал. Ничего такого он не делал." timeout 60.0
        assert "Да ты не волнуйся. Мой напарник и вправду только болтал. Ничего такого он не делал."
    testcase d_0206:
        description "chapters/2/script-ch2_2.rpy:359 Правда? Я успокоилась…"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Правда? Какое облегчение…" timeout 60.0
        assert "Правда? Какое облегчение…"
    testcase d_0207:
        description "chapters/2/script-ch2_2.rpy:361 Серьёзно, серьёзно. Вам ведь впервые достала"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Ну а как же! Подумать только, остались вдвоём в комнате, девчонка уже в постели…" timeout 60.0
        assert "Ну а как же! Подумать только, остались вдвоём в комнате, девчонка уже в постели…"
    testcase d_0208:
        description "chapters/2/script-ch2_2.rpy:365 Казалось бы, мог хоть немного войти в настро"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Казалось бы, тут уж хоть немного, да потянет к ней… Эх, напарник, никакой в тебе хватки!" timeout 60.0
        assert "Казалось бы, тут уж хоть немного, да потянет к ней… Эх, напарник, никакой в тебе хватки!"
    testcase d_0209:
        description "chapters/2/script-ch2_2.rpy:369 «Нет хватки» — это лишнее. …В общем, вот так"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Про хватку мог бы и промолчать. …В общем, вот так всё и было. Теперь ты мне веришь?" timeout 60.0
        assert "Про хватку мог бы и промолчать. …В общем, вот так всё и было. Теперь ты мне веришь?"
    testcase d_0210:
        description "chapters/2/script-ch2_2.rpy:373 Да. Простите, что сомневалась."
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Да. Простите, что сомневалась." timeout 60.0
        assert "Да. Простите, что сомневалась."
    testcase d_0211:
        description "chapters/2/script-ch2_2.rpy:377 А, нет-нет, раз уж поняла."
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Да ладно, главное, что ты мне веришь." timeout 60.0
        assert "Да ладно, главное, что ты мне веришь."
    testcase d_0212:
        description "chapters/2/script-ch2_2.rpy:381 Но если ты поскорее не вернёшься на урок, ма"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Только возвращайтесь скорее на урок, а то мадемуазель Вальер рассердится." timeout 60.0
        assert "Только возвращайтесь скорее на урок, а то мадемуазель Вальер рассердится."
    testcase d_0213:
        description "chapters/2/script-ch2_2.rpy:385 Угх. Т-ты права."
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Ой. И-и правда." timeout 60.0
        assert "Ой. И-и правда."
    testcase d_0214:
        description "chapters/2/script-ch2_2.rpy:387 За Харуной-сан я присмотрю, так что, Сайто-с"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "За Харуной-сан я присмотрю, так что, Сайто-сан, возвращайтесь на урок." timeout 60.0
        assert "За Харуной-сан я присмотрю, так что, Сайто-сан, возвращайтесь на урок."
    testcase d_0215:
        description "chapters/2/script-ch2_2.rpy:391 Л-ладно. Что ж, мне пора."
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Л-ладно. Что ж, мне пора." timeout 60.0
        assert "Л-ладно. Что ж, мне пора."
    testcase d_0216:
        description "chapters/2/script-ch2_2.rpy:395 Хирага-кун, спасибо."
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Хирага-кун, спасибо." timeout 60.0
        assert "Хирага-кун, спасибо."
    testcase d_0217:
        description "chapters/2/script-ch2_2.rpy:397 Да ничего. Ну, Сиеста, я на тебя полагаюсь!"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Да ничего. Ну, Сиеста, я на тебя полагаюсь!" timeout 60.0
        assert "Да ничего. Ну, Сиеста, я на тебя полагаюсь!"
    testcase d_0218:
        description "chapters/2/script-ch2_2.rpy:401 Да, Сайто-сан."
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Да, Сайто-сан." timeout 60.0
        assert "Да, Сайто-сан."
    testcase d_0219:
        description "chapters/2/script-ch2_2.rpy:407 Я потратил довольно много времени. Похоже, о"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Что-то я задержался. Боюсь, одним пропущенным обедом не отделаюсь…" timeout 60.0
        assert "Что-то я задержался. Боюсь, одним пропущенным обедом не отделаюсь…"
    testcase d_0220:
        description "chapters/2/script-ch2_2.rpy:417 Кажется, урок профессора Кольбера ещё идёт. "
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Кажется, урок профессора Кольбера ещё идёт. Проберусь потихоньку…" timeout 60.0
        assert "Кажется, урок профессора Кольбера ещё идёт. Проберусь потихоньку…"
    testcase d_0221:
        description "chapters/2/script-ch2_2.rpy:418 Потихоньку… потихоньку…"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Потихоньку… потихоньку…" timeout 60.0
        assert "Потихоньку… потихоньку…"
    testcase d_0222:
        description "chapters/2/script-ch2_2.rpy:422 Ара, как рано ты вернулся!"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Надо же, как быстро ты вернулся!" timeout 60.0
        assert "Надо же, как быстро ты вернулся!"
    testcase d_0223:
        description "chapters/2/script-ch2_2.rpy:424 …А, угу."
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "…А, угу." timeout 60.0
        assert "…А, угу."
    testcase d_0224:
        description "chapters/2/script-ch2_2.rpy:426 И по какому же делу ты ходил?"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "И куда же это ты отлучался?" timeout 60.0
        assert "И куда же это ты отлучался?"
    testcase d_0225:
        description "chapters/2/script-ch2_2.rpy:430 Раз уж ты оставил свою госпожу и самовольно "
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Дело, видно, страшно важное, раз ты сбежал с урока и бросил свою хозяйку одну?" timeout 60.0
        assert "Дело, видно, страшно важное, раз ты сбежал с урока и бросил свою хозяйку одну?"
    testcase d_0226:
        description "chapters/2/script-ch2_2.rpy:432 Ахаха, ну, это…"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Ахаха, ну, это…" timeout 60.0
        assert "Ахаха, ну, это…"
    testcase d_0227:
        description "chapters/2/script-ch2_2.rpy:440 Я ходил проведать Харуну."
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Я ходил проведать Харуну." timeout 60.0
        assert "Я ходил проведать Харуну."
    testcase d_0228:
        description "chapters/2/script-ch2_2.rpy:444 …Что?"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "…Что?" timeout 60.0
        assert "…Что?"
    testcase d_0229:
        description "chapters/2/script-ch2_2.rpy:451 Заболеть и лежать одному в постели — тяжело "
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Заболеть и лежать одному в постели — тяжело ведь?" timeout 60.0
        assert "Заболеть и лежать одному в постели — тяжело ведь?"
    testcase d_0230:
        description "chapters/2/script-ch2_2.rpy:453 Ну, ухаживать-то я толком не умею, но думал,"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Я, конечно, сиделка никудышная, но подумал, что со мной ей будет хоть немного спокойнее." timeout 60.0
        assert "Я, конечно, сиделка никудышная, но подумал, что со мной ей будет хоть немного спокойнее."
    testcase d_0231:
        description "chapters/2/script-ch2_2.rpy:455 Хм… Вот как ты о ней беспокоился."
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Хм… Вот как ты о ней беспокоился." timeout 60.0
        assert "Хм… Вот как ты о ней беспокоился."
    testcase d_0232:
        description "chapters/2/script-ch2_2.rpy:459 И потом, пока мы немного поболтали, Сиеста т"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Мы с ней только немного поболтали, а тут и Сиеста пришла её проведать. Ну, я решил, что могу уже возвращаться." timeout 60.0
        assert "Мы с ней только немного поболтали, а тут и Сиеста пришла её проведать. Ну, я решил, что могу уже возвращаться."
    testcase d_0233:
        description "chapters/2/script-ch2_2.rpy:463 …"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0234:
        description "chapters/2/script-ch2_2.rpy:465 М, что с тобой, Луиза? Вдруг замолчала."
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Что с тобой, Луиза? Ты чего вдруг замолчала?" timeout 60.0
        assert "Что с тобой, Луиза? Ты чего вдруг замолчала?"
    testcase d_0235:
        description "chapters/2/script-ch2_2.rpy:469 Ты… ты ловелас!"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Ах ты… позёр!" timeout 60.0
        assert "Ах ты… позёр!"
    testcase d_0236:
        description "chapters/2/script-ch2_2.rpy:473 Гуооо! Голова раскалывается!"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Ой-ой-ой! Голова раскалывается!" timeout 60.0
        assert "Ой-ой-ой! Голова раскалывается!"
    testcase d_0237:
        description "chapters/2/script-ch2_2.rpy:475 Ты с любой девушкой сразу заигрываешь — имей"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Ты с любой девушкой сразу заигрываешь — имей же совесть! Совесть!" timeout 60.0
        assert "Ты с любой девушкой сразу заигрываешь — имей же совесть! Совесть!"
    testcase d_0238:
        description "chapters/2/script-ch2_2.rpy:477 Угх… Госпожа, помилосердствуй…"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Ох… Смилуйся, госпожа…" timeout 60.0
        assert "Ох… Смилуйся, госпожа…"
    testcase d_0239:
        description "chapters/2/script-ch2_2.rpy:481 Ах, мадемуазель Вальер. Воспитывать фамильяр"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Кхм, мадемуазель Вальер. Воспитывать фамильяра, конечно, дело хорошее, но сейчас идёт урок. Прошу вас, потише." timeout 60.0
        assert "Кхм, мадемуазель Вальер. Воспитывать фамильяра, конечно, дело хорошее, но сейчас идёт урок. Прошу вас, потише."
    testcase d_0240:
        description "chapters/2/script-ch2_2.rpy:485 Да, извините…"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Да, извините…" timeout 60.0
        assert "Да, извините…"
    testcase d_0241:
        description "chapters/2/script-ch2_2.rpy:493 Я ходил за Дерфлингером."
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Я ходил за Дерфлингером." timeout 60.0
        assert "Я ходил за Дерфлингером."
    testcase d_0242:
        description "chapters/2/script-ch2_2.rpy:497 А? За Дерфлингером?"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "А? За Дерфлингером?" timeout 60.0
        assert "А? За Дерфлингером?"
    testcase d_0243:
        description "chapters/2/script-ch2_2.rpy:499 Угу, именно. Вот."
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Угу, именно. Вот." timeout 60.0
        assert "Угу, именно. Вот."
    testcase d_0244:
        description "chapters/2/script-ch2_2.rpy:503 Напарник-то меня всё бросил валяться, ага. М"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Бросил меня напарник одного, понимаешь? Я уж с тоски чуть было песни петь не начал!" timeout 60.0
        assert "Бросил меня напарник одного, понимаешь? Я уж с тоски чуть было песни петь не начал!"
    testcase d_0245:
        description "chapters/2/script-ch2_2.rpy:507 Нет, не надо. Не хочу слухов, что из моей ко"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Только этого не хватало! Ещё пойдут слухи, будто у меня в комнате кто-то распевает странные песни." timeout 60.0
        assert "Только этого не хватало! Ещё пойдут слухи, будто у меня в комнате кто-то распевает странные песни."
    testcase d_0246:
        description "chapters/2/script-ch2_2.rpy:511 Но почему? Дерфлингер ведь к уроку отношения"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Но почему? Дерфлингер ведь к уроку отношения не имеет." timeout 60.0
        assert "Но почему? Дерфлингер ведь к уроку отношения не имеет."
    testcase d_0247:
        description "chapters/2/script-ch2_2.rpy:513 Кто знает, имеет он отношение или нет, верно"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "А ты почём знаешь, пригодится он или нет?" timeout 60.0
        assert "А ты почём знаешь, пригодится он или нет?"
    testcase d_0248:
        description "chapters/2/script-ch2_2.rpy:515 Враг может появиться в любой момент. А если "
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "А вдруг враг объявится? Какой от меня прок, если я без оружия?" timeout 60.0
        assert "А вдруг враг объявится? Какой от меня прок, если я без оружия?"
    testcase d_0249:
        description "chapters/2/script-ch2_2.rpy:519 Х-хех. Для тебя это, пожалуй, похвальное нам"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Н-ну, для тебя это на редкость предусмотрительно. Так уж и быть, похвалю." timeout 60.0
        assert "Н-ну, для тебя это на редкость предусмотрительно. Так уж и быть, похвалю."
    testcase d_0250:
        description "chapters/2/script-ch2_2.rpy:526 Вот поэтому расслабься и спокойно занимайся "
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Так что ни о чём не беспокойся и слушай урок." timeout 60.0
        assert "Так что ни о чём не беспокойся и слушай урок."
    testcase d_0251:
        description "chapters/2/script-ch2_2.rpy:530 Да-да. Я и без напоминаний буду прилежно слу"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Да-да, я и без тебя знаю, что надо слушать!" timeout 60.0
        assert "Да-да, я и без тебя знаю, что надо слушать!"
    testcase d_0252:
        description "chapters/2/script-ch2_2.rpy:534 Мадемуазель Вальер? Ты слушаешь меня?"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Мадемуазель Вальер, вы меня слушаете?" timeout 60.0
        assert "Мадемуазель Вальер, вы меня слушаете?"
    testcase d_0253:
        description "chapters/2/script-ch2_2.rpy:538 А, да. Слушаю."
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "А, да. Слушаю." timeout 60.0
        assert "А, да. Слушаю."
    testcase d_0254:
        description "chapters/2/script-ch2_2.rpy:540 Хм. Тогда хорошо."
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Хм. Тогда хорошо." timeout 60.0
        assert "Хм. Тогда хорошо."
    testcase d_0255:
        description "chapters/2/script-ch2_2.rpy:548 Я был в туалете."
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Я в туалет ходил." timeout 60.0
        assert "Я в туалет ходил."
    testcase d_0256:
        description "chapters/2/script-ch2_2.rpy:552 А? В туалете… ну и ну! Так бы и сказал, дура"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "А? В туалете… ну и ну! Так бы и сказал, дурак!" timeout 60.0
        assert "А? В туалете… ну и ну! Так бы и сказал, дурак!"
    testcase d_0257:
        description "chapters/2/script-ch2_2.rpy:556 Э-э. Разве о таком надо каждый раз докладыва"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Э-э. Разве о таком надо каждый раз докладывать?" timeout 60.0
        assert "Э-э. Разве о таком надо каждый раз докладывать?"
    testcase d_0258:
        description "chapters/2/script-ch2_2.rpy:558 Я говорю, что проблема — исчезать молча!"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Я о том, что нельзя вот так исчезать, ни слова не сказав!" timeout 60.0
        assert "Я о том, что нельзя вот так исчезать, ни слова не сказав!"
    testcase d_0259:
        description "chapters/2/script-ch2_2.rpy:560 Т-так или иначе, ты уже сделал свои дела, ве"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "В-в общем, ты уже сделал свои дела, да?" timeout 60.0
        assert "В-в общем, ты уже сделал свои дела, да?"
    testcase d_0260:
        description "chapters/2/script-ch2_2.rpy:562 Ага."
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_0261:
        description "chapters/2/script-ch2_2.rpy:566 Тогда веди себя прилежно до конца урока. Пон"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Тогда до конца урока сиди смирно. Понял?" timeout 60.0
        assert "Тогда до конца урока сиди смирно. Понял?"
    testcase d_0262:
        description "chapters/2/script-ch2_2.rpy:570 Ах, мадемуазель Вальер. Воспитывать фамильяр"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Кхм, мадемуазель Вальер. Воспитывать фамильяра, конечно, дело хорошее, но сейчас идёт урок. Прошу вас, потише." timeout 60.0
        assert "Кхм, мадемуазель Вальер. Воспитывать фамильяра, конечно, дело хорошее, но сейчас идёт урок. Прошу вас, потише."
    testcase d_0263:
        description "chapters/2/script-ch2_2.rpy:574 Да, извините…"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Да, извините…" timeout 60.0
        assert "Да, извините…"
    testcase d_0264:
        description "chapters/2/script-ch2_3.rpy:11 Итак, вернёмся к нашему разговору."
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Итак, вернёмся к нашему разговору." timeout 60.0
        assert "Итак, вернёмся к нашему разговору."
    testcase d_0265:
        description "chapters/2/script-ch2_3.rpy:14 Стихия Огня считается самой агрессивной сред"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Из четырёх стихий именно Огонь принято считать особенно грозной силой. Но это вовсе не значит, что он годится лишь для боя или что он сильнее других стихий." timeout 60.0
        assert "Из четырёх стихий именно Огонь принято считать особенно грозной силой. Но это вовсе не значит, что он годится лишь для боя или что он сильнее других стихий."
    testcase d_0266:
        description "chapters/2/script-ch2_3.rpy:17 Среди четырёх стихий Огонь и вправду легче в"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Огонь и впрямь легко приспособить для нападения. Но в руках искусных магов все четыре стихии равны — и Огонь, и Вода, и Ветер, и Земля." timeout 60.0
        assert "Огонь и впрямь легко приспособить для нападения. Но в руках искусных магов все четыре стихии равны — и Огонь, и Вода, и Ветер, и Земля."
    testcase d_0267:
        description "chapters/2/script-ch2_3.rpy:21 С вашего позволения, профессор Кольбер. Но в"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "При всём уважении, профессор Кольбер, Огонь явно превосходит остальные три стихии." timeout 60.0
        assert "При всём уважении, профессор Кольбер, Огонь явно превосходит остальные три стихии."
    testcase d_0268:
        description "chapters/2/script-ch2_3.rpy:24 Хм, мадемуазель Цербст. Я знаю, что вы горди"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Хм, мадемуазель Цербст. Я знаю, что вы гордитесь своей стихией, но…" timeout 60.0
        assert "Хм, мадемуазель Цербст. Я знаю, что вы гордитесь своей стихией, но…"
    testcase d_0269:
        description "chapters/2/script-ch2_3.rpy:27 Не кажется ли вам это мнение чересчур крайни"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "…не кажется ли вам, что вы несколько преувеличиваете?" timeout 60.0
        assert "…не кажется ли вам, что вы несколько преувеличиваете?"
    testcase d_0270:
        description "chapters/2/script-ch2_3.rpy:30 Ах, но это факт. Индивидуальные различия сущ"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Но это же правда! Разумеется, многое зависит от самого мага, так что я не стану утверждать, будто так бывает всегда…" timeout 60.0
        assert "Но это же правда! Разумеется, многое зависит от самого мага, так что я не стану утверждать, будто так бывает всегда…"
    testcase d_0271:
        description "chapters/2/script-ch2_3.rpy:33 Именно стихия Огня позволяет творить самую к"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Именно стихия Огня позволяет творить самую красивую и самую сильную магию." timeout 60.0
        assert "Именно стихия Огня позволяет творить самую красивую и самую сильную магию."
    testcase d_0272:
        description "chapters/2/script-ch2_3.rpy:37 Разумеется, это не значит, что другие стихии"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Разумеется, это не значит, что другие стихии некрасивы или слабы. Просто стихия Огня — лучшая." timeout 60.0
        assert "Разумеется, это не значит, что другие стихии некрасивы или слабы. Просто стихия Огня — лучшая."
    testcase d_0273:
        description "chapters/2/script-ch2_3.rpy:40 Но есть и такие, кто не дотягивает даже до с"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Хотя кое-кому о стихиях и говорить-то рановато. Правда, Луиза-Нулиза?" timeout 60.0
        assert "Хотя кое-кому о стихиях и говорить-то рановато. Правда, Луиза-Нулиза?"
    testcase d_0274:
        description "chapters/2/script-ch2_3.rpy:45 …Давно я не слышала столь глупых речей. Инте"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "…Давно я такой глупости не слышала. И что за дурочка это сказала, интересно?" timeout 60.0
        assert "…Давно я такой глупости не слышала. И что за дурочка это сказала, интересно?"
    testcase d_0275:
        description "chapters/2/script-ch2_3.rpy:48 Ах, и магия, и рост, и женское обаяние — всё"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Ах, уж не о той ли особе речь, у которой что магия, что фигура, что женское обаяние — всё на нуле?" timeout 60.0
        assert "Ах, уж не о той ли особе речь, у которой что магия, что фигура, что женское обаяние — всё на нуле?"
    testcase d_0276:
        description "chapters/2/script-ch2_3.rpy:52 Кто здесь нулиза?! Я давно уже отказалась от"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Кто здесь нулиза?! Я давно уже отказалась от этого позорного прозвища…!" timeout 60.0
        assert "Кто здесь нулиза?! Я давно уже отказалась от этого позорного прозвища…!"
    testcase d_0277:
        description "chapters/2/script-ch2_3.rpy:54 Эта Луиза забыла, что королева запретила ей "
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Эта Луиза забыла, что королева запретила ей кому-либо рассказывать о «Пустоте»!" timeout 60.0
        assert "Эта Луиза забыла, что королева запретила ей кому-либо рассказывать о «Пустоте»!"
    testcase d_0278:
        description "chapters/2/script-ch2_3.rpy:57 Луиза, тс-с, тс-с!"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Луиза, тс-с, тс-с!" timeout 60.0
        assert "Луиза, тс-с, тс-с!"
    testcase d_0279:
        description "chapters/2/script-ch2_3.rpy:61 А, что? …Ах!"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "А, что? …Ах!" timeout 60.0
        assert "А, что? …Ах!"
    testcase d_0280:
        description "chapters/2/script-ch2_3.rpy:64 Что такое? Состроила такое странное лицо. Уж"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Что это у тебя за лицо? Уж не сбежать ли собралась?" timeout 60.0
        assert "Что это у тебя за лицо? Уж не сбежать ли собралась?"
    testcase d_0281:
        description "chapters/2/script-ch2_3.rpy:67 Фу… фу-фу-фу… Как раз кстати. Я со вчерашнег"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Хе… хе-хе-хе… Как раз кстати. У меня со вчерашнего дня всё внутри кипит." timeout 60.0
        assert "Хе… хе-хе-хе… Как раз кстати. У меня со вчерашнего дня всё внутри кипит."
    testcase d_0282:
        description "chapters/2/script-ch2_3.rpy:71 Мадемуазель Цербст. Сегодня мы наконец покон"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Мадемуазель Цербст. Сегодня мы наконец покончим с этим." timeout 60.0
        assert "Мадемуазель Цербст. Сегодня мы наконец покончим с этим."
    testcase d_0283:
        description "chapters/2/script-ch2_3.rpy:74 Сможешь ли? Тебе ли, нулиза?"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Сможешь ли? Тебе ли, нулиза?" timeout 60.0
        assert "Сможешь ли? Тебе ли, нулиза?"
    testcase d_0284:
        description "chapters/2/script-ch2_3.rpy:77 Ты сказала это уже дважды. Больше я тебе это"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Ты сказала это уже дважды. Больше я тебе этого не прощу…" timeout 60.0
        assert "Ты сказала это уже дважды. Больше я тебе этого не прощу…"
    testcase d_0285:
        description "chapters/2/script-ch2_3.rpy:80 Э-эй, погоди…"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Э-эй, погоди…" timeout 60.0
        assert "Э-эй, погоди…"
    testcase d_0286:
        description "chapters/2/script-ch2_3.rpy:87 Перестань, Луиза."
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Перестань, Луиза." timeout 60.0
        assert "Перестань, Луиза."
    testcase d_0287:
        description "chapters/2/script-ch2_3.rpy:90 Почему ты меня останавливаешь?!"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Почему ты меня останавливаешь?!" timeout 60.0
        assert "Почему ты меня останавливаешь?!"
    testcase d_0288:
        description "chapters/2/script-ch2_3.rpy:93 Потому что ты собираешься колдовать, разве н"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Потому что ты собираешься колдовать, разве нет?" timeout 60.0
        assert "Потому что ты собираешься колдовать, разве нет?"
    testcase d_0289:
        description "chapters/2/script-ch2_3.rpy:96 Ещё бы. Это дуэль аристократов, дуэль."
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "А как же! У нас дуэль, понимаешь? Дуэль между аристократами!" timeout 60.0
        assert "А как же! У нас дуэль, понимаешь? Дуэль между аристократами!"
    testcase d_0290:
        description "chapters/2/script-ch2_3.rpy:99 Вот в том-то и беда. Твою магию нельзя вот т"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Вот в том-то и беда. Твою магию нельзя вот так запросто применять на людях." timeout 60.0
        assert "Вот в том-то и беда. Твою магию нельзя вот так запросто применять на людях."
    testcase d_0291:
        description "chapters/2/script-ch2_3.rpy:103 Угх. Это-то так, но…"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Уф… Это-то так, но…" timeout 60.0
        assert "Уф… Это-то так, но…"
    testcase d_0292:
        description "chapters/2/script-ch2_3.rpy:109 Тогда разве не здесь стоит потерпеть?"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Тогда разве не здесь стоит потерпеть?" timeout 60.0
        assert "Тогда разве не здесь стоит потерпеть?"
    testcase d_0293:
        description "chapters/2/script-ch2_3.rpy:112 Угх, угх…"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "У-у…" timeout 60.0
        assert "У-у…"
    testcase d_0294:
        description "chapters/2/script-ch2_3.rpy:115 Что такое? Наговорила громких слов, а в итог"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Что такое? Наговорила громких слов, а в итоге сбегаешь?" timeout 60.0
        assert "Что такое? Наговорила громких слов, а в итоге сбегаешь?"
    testcase d_0295:
        description "chapters/2/script-ch2_3.rpy:119 Что ты сказала?! Я не сбегаю!"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Что ты сказала?! Я не сбегаю!" timeout 60.0
        assert "Что ты сказала?! Я не сбегаю!"
    testcase d_0296:
        description "chapters/2/script-ch2_3.rpy:121 А-ах, Кирхе вечно ляпнет что-нибудь лишнее…!"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Ну вот, и надо же было Кирхе ляпнуть такое!" timeout 60.0
        assert "Ну вот, и надо же было Кирхе ляпнуть такое!"
    testcase d_0297:
        description "chapters/2/script-ch2_3.rpy:128 Перестань, Кирхе."
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Перестань, Кирхе." timeout 60.0
        assert "Перестань, Кирхе."
    testcase d_0298:
        description "chapters/2/script-ch2_3.rpy:131 Ах, это ведь не я вызвала на дуэль, дорогой."
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Ах, это ведь не я вызвала на дуэль, дорогой." timeout 60.0
        assert "Ах, это ведь не я вызвала на дуэль, дорогой."
    testcase d_0299:
        description "chapters/2/script-ch2_3.rpy:135 Вызвала-то тебя твоя госпожа."
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Вызвала-то тебя твоя госпожа." timeout 60.0
        assert "Вызвала-то тебя твоя госпожа."
    testcase d_0300:
        description "chapters/2/script-ch2_3.rpy:138 Прошу, перестань дразнить Луизу."
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Прошу, перестань дразнить Луизу." timeout 60.0
        assert "Прошу, перестань дразнить Луизу."
    testcase d_0301:
        description "chapters/2/script-ch2_3.rpy:141 И к тому же она сегодня, похоже, не в духе."
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "И к тому же она сегодня, похоже, не в духе." timeout 60.0
        assert "И к тому же она сегодня, похоже, не в духе."
    testcase d_0302:
        description "chapters/2/script-ch2_3.rpy:144 Настроение?"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Не в духе?" timeout 60.0
        assert "Не в духе?"
    testcase d_0303:
        description "chapters/2/script-ch2_3.rpy:148 Мне вообще-то всё равно, в каком настроении "
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Мне-то всё равно, в каком настроении Луиза. А вот тебе, Дорогой, мне совсем не хочется доставлять хлопоты." timeout 60.0
        assert "Мне-то всё равно, в каком настроении Луиза. А вот тебе, Дорогой, мне совсем не хочется доставлять хлопоты."
    testcase d_0304:
        description "chapters/2/script-ch2_3.rpy:154 Ну, спасибо и на том."
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Ну, спасибо и на том." timeout 60.0
        assert "Ну, спасибо и на том."
    testcase d_0305:
        description "chapters/2/script-ch2_3.rpy:158 Нечего нашёптывать лишнее чужому фамильяру. "
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Не забивай моему фамильяру голову всякой чепухой! И что же, столько хвасталась, а теперь бежать вздумала?" timeout 60.0
        assert "Не забивай моему фамильяру голову всякой чепухой! И что же, столько хвасталась, а теперь бежать вздумала?"
    testcase d_0306:
        description "chapters/2/script-ch2_3.rpy:162 Это кто тут, по-твоему, собирается сбежать?"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Это кто тут, по-твоему, собирается сбежать?" timeout 60.0
        assert "Это кто тут, по-твоему, собирается сбежать?"
    testcase d_0307:
        description "chapters/2/script-ch2_3.rpy:164 А-ах, они всё сильнее распаляются…!"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Ой, да они ещё пуще разошлись!" timeout 60.0
        assert "Ой, да они ещё пуще разошлись!"
    testcase d_0308:
        description "chapters/2/script-ch2_3.rpy:171 Профессор, остановите их, пожалуйста."
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Профессор, остановите их, пожалуйста." timeout 60.0
        assert "Профессор, остановите их, пожалуйста."
    testcase d_0309:
        description "chapters/2/script-ch2_3.rpy:175 Э? Я?"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Э? Я?" timeout 60.0
        assert "Э? Я?"
    testcase d_0310:
        description "chapters/2/script-ch2_3.rpy:178 А кто ещё? Прошу, остановите этих двоих."
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "А кто ещё? Прошу, остановите этих двоих." timeout 60.0
        assert "А кто ещё? Прошу, остановите этих двоих."
    testcase d_0311:
        description "chapters/2/script-ch2_3.rpy:182 Частные дуэли в академии строго запрещены. М"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Частные дуэли в академии строго запрещены. Мадемуазель Вальер, мадемуазель Цербст! Немедленно прекратите дуэль!" timeout 60.0
        assert "Частные дуэли в академии строго запрещены. Мадемуазель Вальер, мадемуазель Цербст! Немедленно прекратите дуэль!"
    testcase d_0312:
        description "chapters/2/script-ch2_3.rpy:185 Я не позволю устраивать дуэль прямо у меня н"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Я не позволю устраивать дуэль прямо у меня на глазах. Во-первых, это мешает уроку." timeout 60.0
        assert "Я не позволю устраивать дуэль прямо у меня на глазах. Во-первых, это мешает уроку."
    testcase d_0313:
        description "chapters/2/script-ch2_3.rpy:190 …Я не собираюсь мешать уроку."
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "…Я не собираюсь мешать уроку." timeout 60.0
        assert "…Я не собираюсь мешать уроку."
    testcase d_0314:
        description "chapters/2/script-ch2_3.rpy:193 Выйдем на улицу. Тогда мы никому не помешаем"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Выйдем на улицу. Тогда мы никому не помешаем." timeout 60.0
        assert "Выйдем на улицу. Тогда мы никому не помешаем."
    testcase d_0315:
        description "chapters/2/script-ch2_3.rpy:196 Хорошо. Давай выясним всё один на один."
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Хорошо. Давай выясним всё один на один." timeout 60.0
        assert "Хорошо. Давай выясним всё один на один."
    testcase d_0316:
        description "chapters/2/script-ch2_3.rpy:199 Э-эй, подождите! Мадемуазель Вальер, мадемуа"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Э-эй, подождите! Мадемуазель Вальер, мадемуазель Цербст!" timeout 60.0
        assert "Э-эй, подождите! Мадемуазель Вальер, мадемуазель Цербст!"
    testcase d_0317:
        description "chapters/2/script-ch2_3.rpy:202 Не вышло…?!"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Не вышло…?!" timeout 60.0
        assert "Не вышло…?!"
    testcase d_0318:
        description "chapters/2/script-ch2_3.rpy:210 Нет, нет, вы двое! Частные дуэли запрещены ш"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Нельзя, девушки, ни в коем случае! Устав Академии запрещает самовольные поединки!" timeout 60.0
        assert "Нельзя, девушки, ни в коем случае! Устав Академии запрещает самовольные поединки!"
    testcase d_0319:
        description "chapters/2/script-ch2_3.rpy:213 В таком случае будем считать, что профессор "
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Тогда, профессор Кольбер, будем считать, что вы ничего не знали." timeout 60.0
        assert "Тогда, профессор Кольбер, будем считать, что вы ничего не знали."
    testcase d_0320:
        description "chapters/2/script-ch2_3.rpy:216 Верно. Просто двоих учеников не было на урок"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Вот именно. Просто на уроке недосчитались двух учениц, только и всего. Не беспокойтесь." timeout 60.0
        assert "Вот именно. Просто на уроке недосчитались двух учениц, только и всего. Не беспокойтесь."
    testcase d_0321:
        description "chapters/2/script-ch2_3.rpy:219 Пойдём."
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Пойдём." timeout 60.0
        assert "Пойдём."
    testcase d_0322:
        description "chapters/2/script-ch2_3.rpy:222 Можешь не говорить."
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Могла бы и не напоминать." timeout 60.0
        assert "Могла бы и не напоминать."
    testcase d_0323:
        description "chapters/2/script-ch2_3.rpy:226 Ах, ладно, ничего не поделаешь. Простите, пр"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Ну вот, придётся мне вмешаться. Простите, профессор, я пойду попробую их остановить." timeout 60.0
        assert "Ну вот, придётся мне вмешаться. Простите, профессор, я пойду попробую их остановить."
    testcase d_0324:
        description "chapters/2/script-ch2_3.rpy:229 А-ага. Постарайся."
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Д-да, попробуй, пожалуйста." timeout 60.0
        assert "Д-да, попробуй, пожалуйста."
    testcase d_0325:
        description "chapters/2/script-ch2_3.rpy:231 Вот напасть, неужели и это входит в обязанно"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Вот напасть, неужели и это входит в обязанности фамильяра? …Нет, точно нет." timeout 60.0
        assert "Вот напасть, неужели и это входит в обязанности фамильяра? …Нет, точно нет."
    testcase d_0326:
        description "chapters/2/script-ch2_3.rpy:235 Хм, с утра у тебя что-то уж очень боевой нас"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Хм, с утра у тебя что-то уж очень боевой настрой, а?" timeout 60.0
        assert "Хм, с утра у тебя что-то уж очень боевой настрой, а?"
    testcase d_0327:
        description "chapters/2/script-ch2_3.rpy:238 Прости, но сегодня я вряд ли смогу тебя щади"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Прости, но сегодня я вряд ли смогу тебя щадить. Точнее, я и не собираюсь. Готовься." timeout 60.0
        assert "Прости, но сегодня я вряд ли смогу тебя щадить. Точнее, я и не собираюсь. Готовься."
    testcase d_0328:
        description "chapters/2/script-ch2_3.rpy:241 Фу-фу-фу. Твоя похвальба, когда заходит так "
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Хи-хи! Знаешь, с таким размахом хвастаться — это даже по-своему очаровательно." timeout 60.0
        assert "Хи-хи! Знаешь, с таким размахом хвастаться — это даже по-своему очаровательно."
    testcase d_0329:
        description "chapters/2/script-ch2_3.rpy:245 Эй, Луиза, Кирхе! Хватит вам обеим!"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Эй, Луиза, Кирхе! Хватит вам обеим!" timeout 60.0
        assert "Эй, Луиза, Кирхе! Хватит вам обеим!"
    testcase d_0330:
        description "chapters/2/script-ch2_3.rpy:249 Помолчи. И без того у меня с самого утра нас"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Помолчи. И без того у меня с самого утра настроение неважное." timeout 60.0
        assert "Помолчи. И без того у меня с самого утра настроение неважное."
    testcase d_0331:
        description "chapters/2/script-ch2_3.rpy:253 О-о. Дело в Харуне? И чего это ты так ревнуе"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "О-о. Дело в Харуне? И чего это ты так ревнуешь?" timeout 60.0
        assert "О-о. Дело в Харуне? И чего это ты так ревнуешь?"
    testcase d_0332:
        description "chapters/2/script-ch2_3.rpy:257 Что ты сказала?!"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Что ты сказала?!" timeout 60.0
        assert "Что ты сказала?!"
    testcase d_0333:
        description "chapters/2/script-ch2_3.rpy:259 А-а-а, что же мне делать…!"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "А-а-а, что же мне делать…!" timeout 60.0
        assert "А-а-а, что же мне делать…!"
    testcase d_0334:
        description "chapters/2/script-ch2_3.rpy:266 Ч-что это было!?"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Ч-что это было?!" timeout 60.0
        assert "Ч-что это было?!"
    testcase d_0335:
        description "chapters/2/script-ch2_3.rpy:270 Хм, слышал, что это Магическая академия, но "
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Хм, слышал, что это Магическая академия, но защита-то у неё никудышная." timeout 60.0
        assert "Хм, слышал, что это Магическая академия, но защита-то у неё никудышная."
    testcase d_0336:
        description "chapters/2/script-ch2_3.rpy:274 Что… тот самый маг… Неужели он последовал за"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Это же тот маг… Неужели он гнался за нами до самой Академии?" timeout 60.0
        assert "Это же тот маг… Неужели он гнался за нами до самой Академии?"
    testcase d_0337:
        description "chapters/2/script-ch2_3.rpy:277 Что? Он пробрался в академию?"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Что? Он пробрался в Академию?!" timeout 60.0
        assert "Что? Он пробрался в Академию?!"
    testcase d_0338:
        description "chapters/2/script-ch2_3.rpy:281 Тихо отдайте мне ту девчонку. Иначе вам не п"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Отдайте девчонку по-хорошему, иначе вам не поздоровится." timeout 60.0
        assert "Отдайте девчонку по-хорошему, иначе вам не поздоровится."
    testcase d_0339:
        description "chapters/2/script-ch2_3.rpy:284 Хех, разве не ты в прошлый раз сбежал, получ"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Ха! А кому в прошлый раз так досталось, что он аж ноги унёс?" timeout 60.0
        assert "Ха! А кому в прошлый раз так досталось, что он аж ноги унёс?"
    testcase d_0340:
        description "chapters/2/script-ch2_3.rpy:287 Ну и ладно. Раз не отдаёте, я выбью ответ си"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Что ж, не хотите отдавать — силой выпытаю, где она." timeout 60.0
        assert "Что ж, не хотите отдавать — силой выпытаю, где она."
    testcase d_0341:
        description "chapters/2/script-ch2_3.rpy:291 Кирхе. Подожди здесь немного. Похоже, мне пр"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Кирхе, с дуэлью придётся повременить. Похоже, сперва надо разобраться с этими типами." timeout 60.0
        assert "Кирхе, с дуэлью придётся повременить. Похоже, сперва надо разобраться с этими типами."
    testcase d_0342:
        description "chapters/2/script-ch2_3.rpy:294 Ах, тогда я помогу. Уж очень я не люблю подо"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Тогда я помогу. Терпеть не могу таких грубиянов!" timeout 60.0
        assert "Тогда я помогу. Терпеть не могу таких грубиянов!"
    testcase d_0343:
        description "chapters/2/script-ch2_3.rpy:297 Хм. Как хочешь."
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Хм. Как хочешь." timeout 60.0
        assert "Хм. Как хочешь."
    testcase d_0344:
        description "chapters/2/script-ch2_3.rpy:302 Хе-хе, вот это уже становится забавно, а? Ну"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Хе-хе, а дело-то принимает занятный оборот! Да им уже за то спасибо, что девчонки ссориться перестали!" timeout 60.0
        assert "Хе-хе, а дело-то принимает занятный оборот! Да им уже за то спасибо, что девчонки ссориться перестали!"
    testcase d_0345:
        description "chapters/2/script-ch2_3.rpy:306 Вот именно. Я так рад, что готов расплакатьс"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Вот именно. Я так рад, что готов расплакаться." timeout 60.0
        assert "Вот именно. Я так рад, что готов расплакаться."
    testcase d_0346:
        description "chapters/2/script-ch2_3.rpy:310 На этот раз всё будет не как в прошлый раз. "
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "На этот раз всё будет иначе. Все в атаку!" timeout 60.0
        assert "На этот раз всё будет иначе. Все в атаку!"
    testcase d_0347:
        description "chapters/2/script-ch2_3.rpy:330 Что такое, уже сдаёшься?!"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Что такое, уже сдаёшься?!" timeout 60.0
        assert "Что такое, уже сдаёшься?!"
    testcase d_0348:
        description "chapters/2/script-ch2_3.rpy:333 Фу-фун, было даже веселее, чем я ожидала, но"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Ха! А было даже забавнее, чем я думала… Но на этом всё." timeout 60.0
        assert "Ха! А было даже забавнее, чем я думала… Но на этом всё."
    testcase d_0349:
        description "chapters/2/script-ch2_3.rpy:337 Хех, сколько бы раз мы ни дрались, я не прои"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Хех, сколько бы раз мы ни дрались, я не проиграю." timeout 60.0
        assert "Хех, сколько бы раз мы ни дрались, я не проиграю."
    testcase d_0350:
        description "chapters/2/script-ch2_3.rpy:341 Угх. Каким-то детям…"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Проклятье… Проиграть каким-то детям…" timeout 60.0
        assert "Проклятье… Проиграть каким-то детям…"
    testcase d_0351:
        description "chapters/2/script-ch2_3.rpy:345 Хм, «дети»? Есть же предел тому, насколько м"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Хм, дети? Зря ты так недооцениваешь учеников Магической академии." timeout 60.0
        assert "Хм, дети? Зря ты так недооцениваешь учеников Магической академии."
    testcase d_0352:
        description "chapters/2/script-ch2_3.rpy:348 Верно. Некоторые ученики и выглядят детьми, "
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Вот именно. Кое-кто из нас, может, и выглядит как ребёнок, но вообще-то мы уже взрослые." timeout 60.0
        assert "Вот именно. Кое-кто из нас, может, и выглядит как ребёнок, но вообще-то мы уже взрослые."
    testcase d_0353:
        description "chapters/2/script-ch2_3.rpy:352 К-кто это выглядит ребёнком?!"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "К-кто это выглядит ребёнком?!" timeout 60.0
        assert "К-кто это выглядит ребёнком?!"
    testcase d_0354:
        description "chapters/2/script-ch2_3.rpy:355 Ах? Я вовсе не о тебе, Луиза."
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Ах? Я вовсе не о тебе, Луиза." timeout 60.0
        assert "Ах? Я вовсе не о тебе, Луиза."
    testcase d_0355:
        description "chapters/2/script-ch2_3.rpy:358 Угх… С этим разберусь позже."
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "У-у… Об этом мы ещё поговорим." timeout 60.0
        assert "У-у… Об этом мы ещё поговорим."
    testcase d_0356:
        description "chapters/2/script-ch2_3.rpy:362 Итак, с чего начнём? По крайней мере, кто ты"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Ну, с чего бы начать? Для начала скажи-ка, кто ты и зачем тебе эта девушка. И отвечай немедленно!" timeout 60.0
        assert "Ну, с чего бы начать? Для начала скажи-ка, кто ты и зачем тебе эта девушка. И отвечай немедленно!"
    testcase d_0357:
        description "chapters/2/script-ch2_3.rpy:366 Ага, ага. Может, расскажешь, зачем тебе Хару"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Ага, ага. Может, расскажешь, зачем тебе Харуна?" timeout 60.0
        assert "Ага, ага. Может, расскажешь, зачем тебе Харуна?"
    testcase d_0358:
        description "chapters/2/script-ch2_3.rpy:370 Угх…"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Тьфу…" timeout 60.0
        assert "Тьфу…"
    testcase d_0359:
        description "chapters/2/script-ch2_3.rpy:377 Ч-что?! Что вообще произошло?!"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Ч-что?! Что вообще произошло?!" timeout 60.0
        assert "Ч-что?! Что вообще произошло?!"
    testcase d_0360:
        description "chapters/2/script-ch2_3.rpy:381 Эй, напарник. …Похоже, у нас новый гость."
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Эй, напарник. …Похоже, у нас новый гость." timeout 60.0
        assert "Эй, напарник. …Похоже, у нас новый гость."
    testcase d_0361:
        description "chapters/2/script-ch2_3.rpy:385 Ха?"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0362:
        description "chapters/2/script-ch2_3.rpy:388 Что?"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Что?" timeout 60.0
        assert "Что?"
    testcase d_0363:
        description "chapters/2/script-ch2_3.rpy:394 Похоже, взрыв, который только что прогремел,"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Похоже, это наш новый гость устроил взрыв." timeout 60.0
        assert "Похоже, это наш новый гость устроил взрыв."
    testcase d_0364:
        description "chapters/2/script-ch2_3.rpy:398 Не похоже, что она такая же, как Луиза, — ск"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Вряд ли найдётся вторая Луиза. Думаю, тут поработал маг Огня." timeout 60.0
        assert "Вряд ли найдётся вторая Луиза. Думаю, тут поработал маг Огня."
    testcase d_0365:
        description "chapters/2/script-ch2_3.rpy:401 Если она пришла спасать товарища, то немного"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Если ты за своим приятелем, то поздновато." timeout 60.0
        assert "Если ты за своим приятелем, то поздновато."
    testcase d_0366:
        description "chapters/2/script-ch2_3.rpy:405 Берегись! Отойдите, мадемуазель Цербст!"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Берегись! Отойдите, мадемуазель Цербст!" timeout 60.0
        assert "Берегись! Отойдите, мадемуазель Цербст!"
    testcase d_0367:
        description "chapters/2/script-ch2_3.rpy:408 Ха?"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0368:
        description "chapters/2/script-ch2_3.rpy:411 Профессор?"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Профессор?" timeout 60.0
        assert "Профессор?"
    testcase d_0369:
        description "chapters/2/script-ch2_3.rpy:418 Кья-а!"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Кья-а!" timeout 60.0
        assert "Кья-а!"
    testcase d_0370:
        description "chapters/2/script-ch2_3.rpy:421 Уо-о!"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "А-а!" timeout 60.0
        assert "А-а!"
    testcase d_0371:
        description "chapters/2/script-ch2_3.rpy:425 Ч-что?! В земле дыра…"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Ч-что?! В земле дыра…" timeout 60.0
        assert "Ч-что?! В земле дыра…"
    testcase d_0372:
        description "chapters/2/script-ch2_3.rpy:429 Такова сила бомбы… Должно быть, это тот самы"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Такую воронку могла оставить только бомба… Это наверняка тот самый {i}«бомбист»{/i}, о котором столько разговоров." timeout 60.0
        assert "Такую воронку могла оставить только бомба… Это наверняка тот самый {i}«бомбист»{/i}, о котором столько разговоров."
    testcase d_0373:
        description "chapters/2/script-ch2_3.rpy:433 Значит, это тот, о ком профессор говорил утр"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Значит, это тот, о ком профессор говорил утром!" timeout 60.0
        assert "Значит, это тот, о ком профессор говорил утром!"
    testcase d_0374:
        description "chapters/2/script-ch2_3.rpy:441 Кья-а-а-а!"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Кья-а-а-а!" timeout 60.0
        assert "Кья-а-а-а!"
    testcase d_0375:
        description "chapters/2/script-ch2_3.rpy:444 Угх! Все целы?!"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Ух! Все целы?!" timeout 60.0
        assert "Ух! Все целы?!"
    testcase d_0376:
        description "chapters/2/script-ch2_3.rpy:455 Н-не надо тебе обо мне беспокоиться. Всё хор"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Н-не надо тебе обо мне беспокоиться. Всё хорошо, я не ранена." timeout 60.0
        assert "Н-не надо тебе обо мне беспокоиться. Всё хорошо, я не ранена."
    testcase d_0377:
        description "chapters/2/script-ch2_3.rpy:462 В-вот как, тогда хорошо."
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "А-а, ну и хорошо." timeout 60.0
        assert "А-а, ну и хорошо."
    testcase d_0378:
        description "chapters/2/script-ch2_3.rpy:465 Значит, ты обо мне беспокоился."
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Значит, ты обо мне беспокоился." timeout 60.0
        assert "Значит, ты обо мне беспокоился."
    testcase d_0379:
        description "chapters/2/script-ch2_3.rpy:468 Ну а как же. Ты моя госпожа."
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Ну а как же. Ты моя госпожа." timeout 60.0
        assert "Ну а как же. Ты моя госпожа."
    testcase d_0380:
        description "chapters/2/script-ch2_3.rpy:484 А-а-ан, дорогой обо мне побеспокоился — я та"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "А-а-ан, дорогой обо мне побеспокоился — я так растрогана!" timeout 60.0
        assert "А-а-ан, дорогой обо мне побеспокоился — я так растрогана!"
    testcase d_0381:
        description "chapters/2/script-ch2_3.rpy:491 Э-эй, не прижимайся ко мне."
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Э-эй, не прижимайся ко мне." timeout 60.0
        assert "Э-эй, не прижимайся ко мне."
    testcase d_0382:
        description "chapters/2/script-ch2_3.rpy:495 Что это ты делаешь, прижимаешься к нему в та"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Что это ты делаешь, прижимаешься к нему в такой сумятице?! Враги ещё здесь!" timeout 60.0
        assert "Что это ты делаешь, прижимаешься к нему в такой сумятице?! Враги ещё здесь!"
    testcase d_0383:
        description "chapters/2/script-ch2_3.rpy:499 Да-да."
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Да-да." timeout 60.0
        assert "Да-да."
    testcase d_0384:
        description "chapters/2/script-ch2_3.rpy:512 Да, я в порядке, но…"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Да, я в порядке, но…" timeout 60.0
        assert "Да, я в порядке, но…"
    testcase d_0385:
        description "chapters/2/script-ch2_3.rpy:515 Сайто?"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Сайто?" timeout 60.0
        assert "Сайто?"
    testcase d_0386:
        description "chapters/2/script-ch2_3.rpy:518 Ха?"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0387:
        description "chapters/2/script-ch2_3.rpy:524 Значит, я для тебя ничего не значу?"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Значит, я для тебя ничего не значу?" timeout 60.0
        assert "Значит, я для тебя ничего не значу?"
    testcase d_0388:
        description "chapters/2/script-ch2_3.rpy:527 Да нет, не в этом дело, но старших ведь надо"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Да нет, не в этом дело, но старших ведь надо уважать, верно?" timeout 60.0
        assert "Да нет, не в этом дело, но старших ведь надо уважать, верно?"
    testcase d_0389:
        description "chapters/2/script-ch2_3.rpy:531 …Похоже, тебя придётся как следует проучить."
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "…Похоже, потом придётся как следует заняться твоим воспитанием." timeout 60.0
        assert "…Похоже, потом придётся как следует заняться твоим воспитанием."
    testcase d_0390:
        description "chapters/2/script-ch2_3.rpy:535 А? Почему?"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "А? Почему?" timeout 60.0
        assert "А? Почему?"
    testcase d_0391:
        description "chapters/2/script-ch2_4.rpy:18 Чёрт! Бомбист скрылся…!? Нигде не видно."
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Чёрт! Неужели бомбист удрал?! Нигде его не видно…" timeout 60.0
        assert "Чёрт! Неужели бомбист удрал?! Нигде его не видно…"
    testcase d_0392:
        description "chapters/2/script-ch2_4.rpy:21 Партнёр, дело не только в бомбисте. Оглянись"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Похоже, не один бомбист, напарник. Оглянись-ка." timeout 60.0
        assert "Похоже, не один бомбист, напарник. Оглянись-ка."
    testcase d_0393:
        description "chapters/2/script-ch2_4.rpy:24 А… Аа! Эти тоже исчезли!?"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "А… Эй! Эти тоже исчезли?!" timeout 60.0
        assert "А… Эй! Эти тоже исчезли?!"
    testcase d_0394:
        description "chapters/2/script-ch2_4.rpy:28 Что? Когда они…!"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Что? Когда они…!" timeout 60.0
        assert "Что? Когда они…!"
    testcase d_0395:
        description "chapters/2/script-ch2_4.rpy:31 Они скрылись в этом взрыве? Значит, бомбист "
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Они улизнули под шумок, пока тут всё взрывалось? Так бомбист и правда с ними заодно?" timeout 60.0
        assert "Они улизнули под шумок, пока тут всё взрывалось? Так бомбист и правда с ними заодно?"
    testcase d_0396:
        description "chapters/2/script-ch2_4.rpy:35 Очень вероятно. Тот, кому любопытно проникну"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Скорее всего. Суди сам, много найдётся охотников пробраться в Академию? И надо же было им всем случайно здесь встретиться!" timeout 60.0
        assert "Скорее всего. Суди сам, много найдётся охотников пробраться в Академию? И надо же было им всем случайно здесь встретиться!"
    testcase d_0397:
        description "chapters/2/script-ch2_4.rpy:39 Но этот взрыв — что, вообще…?"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "И всё же… Что это был за взрыв?.." timeout 60.0
        assert "И всё же… Что это был за взрыв?.."
    testcase d_0398:
        description "chapters/2/script-ch2_4.rpy:43 Профессор? Что-то случилось?"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Профессор? Что-то случилось?" timeout 60.0
        assert "Профессор? Что-то случилось?"
    testcase d_0399:
        description "chapters/2/script-ch2_4.rpy:47 А, нет, просто кое-что беспокоит… Важнее дру"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Да нет, просто мне кое-что не даёт покоя… Ладно, о случившемся я сам доложу руководству Академии. А вы возвращайтесь в класс." timeout 60.0
        assert "Да нет, просто мне кое-что не даёт покоя… Ладно, о случившемся я сам доложу руководству Академии. А вы возвращайтесь в класс."
    testcase d_0400:
        description "chapters/2/script-ch2_4.rpy:51 Поняла, профессор Кольбер."
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Поняла, профессор Кольбер." timeout 60.0
        assert "Поняла, профессор Кольбер."
    testcase d_0401:
        description "chapters/2/script-ch2_4.rpy:55 Я совсем не удовлетворена. Как будто не нажг"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "А я так и не отвела душу. Даже спалить толком ничего не успела…" timeout 60.0
        assert "А я так и не отвела душу. Даже спалить толком ничего не успела…"
    testcase d_0402:
        description "chapters/2/script-ch2_4.rpy:59 Неполное сгорание, что ли?"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Неполное сгорание, что ли?" timeout 60.0
        assert "Неполное сгорание, что ли?"
    testcase d_0403:
        description "chapters/2/script-ch2_4.rpy:63 А, да, именно. Как и подобает тебе, дорогой "
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Да-да, именно! Дорогой, до чего же ты у меня догадливый!" timeout 60.0
        assert "Да-да, именно! Дорогой, до чего же ты у меня догадливый!"
    testcase d_0404:
        description "chapters/2/script-ch2_4.rpy:67 …Почему ты замечаешь только это?"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "…И почему ты только в таких вещах и догадливый?" timeout 60.0
        assert "…И почему ты только в таких вещах и догадливый?"
    testcase d_0405:
        description "chapters/2/script-ch2_4.rpy:71 А? Ты что-то сказала?"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "А? Ты что-то сказала?" timeout 60.0
        assert "А? Ты что-то сказала?"
    testcase d_0406:
        description "chapters/2/script-ch2_4.rpy:75 Ничего! Давай, пора возвращаться!"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Ничего! Давай, пора возвращаться!" timeout 60.0
        assert "Ничего! Давай, пора возвращаться!"
    testcase d_0407:
        description "chapters/2/script-ch2_4.rpy:80 В итоге мы не нашли ни одной улики о вторгши"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "В конце концов мы так и не нашли ни единой зацепки, которая вывела бы нас на незваных гостей." timeout 60.0
        assert "В конце концов мы так и не нашли ни единой зацепки, которая вывела бы нас на незваных гостей."
    testcase d_0408:
        description "chapters/2/script-ch2_4.rpy:81 Лёгкость, с которой в академию проникли, каж"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Лёгкость, с которой в академию проникли, кажется, стала проблемой — учителя начали совещание." timeout 60.0
        assert "Лёгкость, с которой в академию проникли, кажется, стала проблемой — учителя начали совещание."
    testcase d_0409:
        description "chapters/2/script-ch2_4.rpy:82 Так что мы остались, не зная деталей. Я прос"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Так ничего толком и не выяснили. Ну и паршиво же на душе." timeout 60.0
        assert "Так ничего толком и не выяснили. Ну и паршиво же на душе."
    testcase d_0410:
        description "chapters/2/script-ch2_4.rpy:83 Больше всего меня беспокоит, как настойчиво "
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "И всё же больше всего меня тревожит, с каким упорством эти типы охотятся за Харуной… Не думаю, что после сегодняшней неудачи они отступятся." timeout 60.0
        assert "И всё же больше всего меня тревожит, с каким упорством эти типы охотятся за Харуной… Не думаю, что после сегодняшней неудачи они отступятся."
    testcase d_0411:
        description "chapters/2/script-ch2_4.rpy:87 Сайто? Что случилось, почему молчишь?"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Сайто? Что случилось, почему молчишь?" timeout 60.0
        assert "Сайто? Что случилось, почему молчишь?"
    testcase d_0412:
        description "chapters/2/script-ch2_4.rpy:89 И если этот бомбист вернётся снова, это уже "
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "А уж если бомбист вернётся, нам точно будет не до смеха." timeout 60.0
        assert "А уж если бомбист вернётся, нам точно будет не до смеха."
    testcase d_0413:
        description "chapters/2/script-ch2_4.rpy:93 Сайто, я сказала, ответь. Тебя что-то беспок"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Сайто, ну ответь же! Тебя что-то беспокоит?" timeout 60.0
        assert "Сайто, ну ответь же! Тебя что-то беспокоит?"
    testcase d_0414:
        description "chapters/2/script-ch2_4.rpy:97 Луиза."
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Луиза." timeout 60.0
        assert "Луиза."
    testcase d_0415:
        description "chapters/2/script-ch2_4.rpy:100 Ч-что?"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Ч-что?" timeout 60.0
        assert "Ч-что?"
    testcase d_0416:
        description "chapters/2/script-ch2_4.rpy:103 Я пойду, немного осмотрюсь в академии."
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Пойду-ка я в обход. Проверю, всё ли в Академии спокойно." timeout 60.0
        assert "Пойду-ка я в обход. Проверю, всё ли в Академии спокойно."
    testcase d_0417:
        description "chapters/2/script-ch2_4.rpy:107 Что!? Подожди, патрулирование, что?"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Что?! Погоди, в какой ещё обход?!" timeout 60.0
        assert "Что?! Погоди, в какой ещё обход?!"
    testcase d_0418:
        description "chapters/2/script-ch2_4.rpy:110 Теперь. Даже если я патрулирую, с чего начат"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Так, в обход-то я пошёл. А с чего начать?" timeout 60.0
        assert "Так, в обход-то я пошёл. А с чего начать?"
    testcase d_0419:
        description "chapters/2/script-ch2_4.rpy:145 Вот блин, уже так поздно. Уже глубокая ночь."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Вот чёрт, сколько времени-то! Уж ночь на дворе." timeout 60.0
        assert "Вот чёрт, сколько времени-то! Уж ночь на дворе."
    testcase d_0420:
        description "chapters/2/script-ch2_4.rpy:148 Партнёр, давай на сегодня закончим. Похоже, "
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Напарник, на сегодня хватит. Не похоже, чтобы они прятались в Академии." timeout 60.0
        assert "Напарник, на сегодня хватит. Не похоже, чтобы они прятались в Академии."
    testcase d_0421:
        description "chapters/2/script-ch2_4.rpy:151 Да. Тогда вернёмся в комнату."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Да. Тогда вернёмся в комнату." timeout 60.0
        assert "Да. Тогда вернёмся в комнату."
    testcase d_0422:
        description "chapters/2/script-ch2_4.rpy:160 Я дома."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Я дома." timeout 60.0
        assert "Я дома."
    testcase d_0423:
        description "chapters/2/script-ch2_4.rpy:164 Значит, вернулся."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Значит, вернулся." timeout 60.0
        assert "Значит, вернулся."
    testcase d_0424:
        description "chapters/2/script-ch2_4.rpy:168 Молодец, Сайто-сан. Тебе не было опасно?"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Спасибо вам, Сайто-сан. Надеюсь, ничего опасного не случилось?" timeout 60.0
        assert "Спасибо вам, Сайто-сан. Надеюсь, ничего опасного не случилось?"
    testcase d_0425:
        description "chapters/2/script-ch2_4.rpy:172 С возвращением. Как патрулирование?"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "С возвращением! Ну как обход?" timeout 60.0
        assert "С возвращением! Ну как обход?"
    testcase d_0426:
        description "chapters/2/script-ch2_4.rpy:174 Ах… когда девушки встречают меня дома, я мог"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Эх, до чего же приятно, когда тебя дома вот так встречают девушки…" timeout 60.0
        assert "Эх, до чего же приятно, когда тебя дома вот так встречают девушки…"
    testcase d_0427:
        description "chapters/2/script-ch2_4.rpy:178 Да. Я осматривал академию весь день, но нигд"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Да я за вторую половину дня всю Академию обошёл. Ничего подозрительного не заметил." timeout 60.0
        assert "Да я за вторую половину дня всю Академию обошёл. Ничего подозрительного не заметил."
    testcase d_0428:
        description "chapters/2/script-ch2_4.rpy:182 Хм…"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Хм…" timeout 60.0
        assert "Хм…"
    testcase d_0429:
        description "chapters/2/script-ch2_4.rpy:185 И это ответ, полностью лишённый интереса."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Да уж, сразу видно, как тебе интересно." timeout 60.0
        assert "Да уж, сразу видно, как тебе интересно."
    testcase d_0430:
        description "chapters/2/script-ch2_4.rpy:188 Разве это плохо, все были в безопасности. Ни"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Ну и хорошо, все ведь целы. Вот и всё." timeout 60.0
        assert "Ну и хорошо, все ведь целы. Вот и всё."
    testcase d_0431:
        description "chapters/2/script-ch2_4.rpy:191 Ну, если так выразиться, ты права."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Ну, с этой стороны ты, конечно, права…" timeout 60.0
        assert "Ну, с этой стороны ты, конечно, права…"
    testcase d_0432:
        description "chapters/2/script-ch2_4.rpy:195 Эй, сейчас! Я не думаю, что помешает сказать"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Ну и ну! А ведь язык бы у тебя не отсох, скажи ты парню хоть одно доброе слово за труды." timeout 60.0
        assert "Ну и ну! А ведь язык бы у тебя не отсох, скажи ты парню хоть одно доброе слово за труды."
    testcase d_0433:
        description "chapters/2/script-ch2_4.rpy:199 Да-да. Молодец."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Да-да. Молодец." timeout 60.0
        assert "Да-да. Молодец."
    testcase d_0434:
        description "chapters/2/script-ch2_4.rpy:209 Э-э, мадемуазель Вальер выглядит уставшей, т"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Э-э, мадемуазель Вальер выглядит уставшей, так что…" timeout 60.0
        assert "Э-э, мадемуазель Вальер выглядит уставшей, так что…"
    testcase d_0435:
        description "chapters/2/script-ch2_4.rpy:211 П-правда?"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "П-правда?" timeout 60.0
        assert "П-правда?"
    testcase d_0436:
        description "chapters/2/script-ch2_4.rpy:222 А? Что это вдруг?"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "А? Что это вдруг?" timeout 60.0
        assert "А? Что это вдруг?"
    testcase d_0437:
        description "chapters/2/script-ch2_4.rpy:225 Ну, ты казалась рассеянной. Я подумал, может"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Ну, ты казалась рассеянной. Я подумал, может, тебя что-то беспокоит." timeout 60.0
        assert "Ну, ты казалась рассеянной. Я подумал, может, тебя что-то беспокоит."
    testcase d_0438:
        description "chapters/2/script-ch2_4.rpy:229 Н-ничего особенного."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Н-ничего особенного." timeout 60.0
        assert "Н-ничего особенного."
    testcase d_0439:
        description "chapters/2/script-ch2_4.rpy:232 Неужели? Хм… тогда, наверное, всё в порядке."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Да? Хм… Ну, тогда ладно." timeout 60.0
        assert "Да? Хм… Ну, тогда ладно."
    testcase d_0440:
        description "chapters/2/script-ch2_4.rpy:236 …Правда, ничего. Не нужно беспокоиться."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "…Правда, ничего. Не нужно беспокоиться." timeout 60.0
        assert "…Правда, ничего. Не нужно беспокоиться."
    testcase d_0441:
        description "chapters/2/script-ch2_4.rpy:243 Хм. Если так, то, полагаю, всё в порядке, но"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Ну, раз ты так говоришь… Ты только себя побереги, ладно?" timeout 60.0
        assert "Ну, раз ты так говоришь… Ты только себя побереги, ладно?"
    testcase d_0442:
        description "chapters/2/script-ch2_4.rpy:246 Я не переусердствую. …Честное слово."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Да берегу я себя… Вот ещё!" timeout 60.0
        assert "Да берегу я себя… Вот ещё!"
    testcase d_0443:
        description "chapters/2/script-ch2_4.rpy:257 А, я…?"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "А, я…?" timeout 60.0
        assert "А, я…?"
    testcase d_0444:
        description "chapters/2/script-ch2_4.rpy:260 Ну, ты казалась слишком напуганной, чтобы сп"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Да как-то боязно было спрашивать у самой Луизы…" timeout 60.0
        assert "Да как-то боязно было спрашивать у самой Луизы…"
    testcase d_0445:
        description "chapters/2/script-ch2_4.rpy:278 А, да. По сравнению с утром, я думаю, мне на"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Да вроде уже куда лучше, чем утром." timeout 60.0
        assert "Да вроде уже куда лучше, чем утром."
    testcase d_0446:
        description "chapters/2/script-ch2_4.rpy:283 Вот это облегчение."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Ну и хорошо. А то я волновался." timeout 60.0
        assert "Ну и хорошо. А то я волновался."
    testcase d_0447:
        description "chapters/2/script-ch2_4.rpy:292 Я всё ещё чувствую некоторую вялость, но… Но"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Слабость ещё немного чувствуется… Но, кажется, я уже в порядке." timeout 60.0
        assert "Слабость ещё немного чувствуется… Но, кажется, я уже в порядке."
    testcase d_0448:
        description "chapters/2/script-ch2_4.rpy:295 Тебе лучше не переусердствовать. Отдыхай как"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Ты только не перенапрягайся. Отлежись как следует, пока совсем не поправишься." timeout 60.0
        assert "Ты только не перенапрягайся. Отлежись как следует, пока совсем не поправишься."
    testcase d_0449:
        description "chapters/2/script-ch2_4.rpy:299 Спасибо, Хирага-кун."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Спасибо, Хирага-кун." timeout 60.0
        assert "Спасибо, Хирага-кун."
    testcase d_0450:
        description "chapters/2/script-ch2_4.rpy:308 А, точно. Сиеста, есть что-нибудь поесть?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "А, точно. Сиеста, есть что-нибудь поесть?" timeout 60.0
        assert "А, точно. Сиеста, есть что-нибудь поесть?"
    testcase d_0451:
        description "chapters/2/script-ch2_4.rpy:311 А? Не скажи, что ты ещё не ужинал?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Ой! Неужели вы ещё не ужинали?" timeout 60.0
        assert "Ой! Неужели вы ещё не ужинали?"
    testcase d_0452:
        description "chapters/2/script-ch2_4.rpy:314 Да. Я патрулировал и упустил возможность пое"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Нет, пока ходил в обход, весь ужин и пропустил. Если найдётся хоть что-нибудь, буду очень рад." timeout 60.0
        assert "Нет, пока ходил в обход, весь ужин и пропустил. Если найдётся хоть что-нибудь, буду очень рад."
    testcase d_0453:
        description "chapters/2/script-ch2_4.rpy:318 Если бы ты сказал, я бы приготовила. Сейчас "
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Сказали бы мне, я бы вам что-нибудь приготовила. Сейчас принесу!" timeout 60.0
        assert "Сказали бы мне, я бы вам что-нибудь приготовила. Сейчас принесу!"
    testcase d_0454:
        description "chapters/2/script-ch2_4.rpy:322 Мне как-то неловко."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Мне как-то неловко." timeout 60.0
        assert "Мне как-то неловко."
    testcase d_0455:
        description "chapters/2/script-ch2_4.rpy:326 Это пустяк. Тогда я пойду на кухню и принесу"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да что вы, какие пустяки! Схожу на кухню, принесу вам ужин." timeout 60.0
        assert "Да что вы, какие пустяки! Схожу на кухню, принесу вам ужин."
    testcase d_0456:
        description "chapters/2/script-ch2_4.rpy:330 Кстати, Харуна, ты ужинала?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Кстати, Харуна, ты ужинала?" timeout 60.0
        assert "Кстати, Харуна, ты ужинала?"
    testcase d_0457:
        description "chapters/2/script-ch2_4.rpy:334 Да… У меня не было аппетита, так что ещё нет"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Пока нет… Аппетита не было. А вот за компанию с тобой, Хирага-кун, я бы, может, и поела." timeout 60.0
        assert "Пока нет… Аппетита не было. А вот за компанию с тобой, Хирага-кун, я бы, может, и поела."
    testcase d_0458:
        description "chapters/2/script-ch2_4.rpy:338 Кха!? Что это?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Чего?! Это ещё что такое?" timeout 60.0
        assert "Чего?! Это ещё что такое?"
    testcase d_0459:
        description "chapters/2/script-ch2_4.rpy:342 Ты её слишком балуешь. Она может поесть сама"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Ну и балуешь же ты её! Уж поесть-то она и сама может." timeout 60.0
        assert "Ну и балуешь же ты её! Уж поесть-то она и сама может."
    testcase d_0460:
        description "chapters/2/script-ch2_4.rpy:346 Луиза, успокойся. Есть в одиночестве, когда "
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Ну чего ты, Луиза? Ты же знаешь, как тоскливо есть в одиночку, когда болеешь и лежишь в постели." timeout 60.0
        assert "Ну чего ты, Луиза? Ты же знаешь, как тоскливо есть в одиночку, когда болеешь и лежишь в постели."
    testcase d_0461:
        description "chapters/2/script-ch2_4.rpy:349 Не только тело, но и дух должны поправиться."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Ей ведь и настроение надо поднять, чтобы она скорее поправилась. А я и сам голодный. Что странного, если мы поужинаем вместе?" timeout 60.0
        assert "Ей ведь и настроение надо поднять, чтобы она скорее поправилась. А я и сам голодный. Что странного, если мы поужинаем вместе?"
    testcase d_0462:
        description "chapters/2/script-ch2_4.rpy:352 Это странно."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "А то и странно!" timeout 60.0
        assert "А то и странно!"
    testcase d_0463:
        description "chapters/2/script-ch2_4.rpy:356 Как это!?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да что тут странного?!" timeout 60.0
        assert "Да что тут странного?!"
    testcase d_0464:
        description "chapters/2/script-ch2_4.rpy:359 Ты никогда не проявлял такого внимательного "
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Давно ли ты стал таким заботливым?" timeout 60.0
        assert "Давно ли ты стал таким заботливым?"
    testcase d_0465:
        description "chapters/2/script-ch2_4.rpy:362 И всё же ты добр к этой девушке. Ты бы подум"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "А тут вдруг так и вьёшься вокруг этой девицы! И это, по-твоему, не странно?" timeout 60.0
        assert "А тут вдруг так и вьёшься вокруг этой девицы! И это, по-твоему, не странно?"
    testcase d_0466:
        description "chapters/2/script-ch2_4.rpy:366 Ну, даже если ты так говоришь… Харуна из тог"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да пойми ты… Харуна из моего мира, к тому же она больна. Что плохого в том, что я о ней забочусь?" timeout 60.0
        assert "Да пойми ты… Харуна из моего мира, к тому же она больна. Что плохого в том, что я о ней забочусь?"
    testcase d_0467:
        description "chapters/2/script-ch2_4.rpy:370 Это…"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Это…" timeout 60.0
        assert "Это…"
    testcase d_0468:
        description "chapters/2/script-ch2_4.rpy:375 Я принесла тебе ужин. Суп немного остыл, но…"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "А вот и ужин! Правда, суп уже немного остыл…" timeout 60.0
        assert "А вот и ужин! Правда, суп уже немного остыл…"
    testcase d_0469:
        description "chapters/2/script-ch2_4.rpy:379 А, Сиеста, спасибо."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "А, Сиеста, спасибо." timeout 60.0
        assert "А, Сиеста, спасибо."
    testcase d_0470:
        description "chapters/2/script-ch2_4.rpy:387 Извини, Сиеста-сан."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Простите за хлопоты, Сиеста-сан." timeout 60.0
        assert "Простите за хлопоты, Сиеста-сан."
    testcase d_0471:
        description "chapters/2/script-ch2_4.rpy:390 Нет-нет. Я привыкла готовить для тебя, Сайто"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да что вы! Мне не привыкать готовить для Сайто-сана." timeout 60.0
        assert "Да что вы! Мне не привыкать готовить для Сайто-сана."
    testcase d_0472:
        description "chapters/2/script-ch2_4.rpy:393 О, неужели?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "О, неужели?" timeout 60.0
        assert "О, неужели?"
    testcase d_0473:
        description "chapters/2/script-ch2_4.rpy:396 Да, это так."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да, это так." timeout 60.0
        assert "Да, это так."
    testcase d_0474:
        description "chapters/2/script-ch2_4.rpy:398 …Это должна быть тёплая атмосфера, но почему"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "…Вроде бы так мило беседуют, а у меня аж мурашки по коже." timeout 60.0
        assert "…Вроде бы так мило беседуют, а у меня аж мурашки по коже."
    testcase d_0475:
        description "chapters/2/script-ch2_4.rpy:401 Тогда, спасибо за еду."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Ну что ж, спасибо за угощение." timeout 60.0
        assert "Ну что ж, спасибо за угощение."
    testcase d_0476:
        description "chapters/2/script-ch2_4.rpy:404 Да, не переусердствуй."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Эй, не надо через силу вставать." timeout 60.0
        assert "Эй, не надо через силу вставать."
    testcase d_0477:
        description "chapters/2/script-ch2_4.rpy:407 Нет, это нормально."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Всё хорошо, уж с этим я справлюсь." timeout 60.0
        assert "Всё хорошо, уж с этим я справлюсь."
    testcase d_0478:
        description "chapters/2/script-ch2_4.rpy:410 И всё же… Тогда, может, я тебя накормлю? Дав"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "И всё-таки… Давай-ка я тебя покормлю. Ну-ка, открой ротик!" timeout 60.0
        assert "И всё-таки… Давай-ка я тебя покормлю. Ну-ка, открой ротик!"
    testcase d_0479:
        description "chapters/2/script-ch2_4.rpy:414 Э…"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Э…" timeout 60.0
        assert "Э…"
    testcase d_0480:
        description "chapters/2/script-ch2_4.rpy:417 …!?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "…!?" timeout 60.0
        assert "…!?"
    testcase d_0481:
        description "chapters/2/script-ch2_4.rpy:421 П-подожди минутку!? Сайто! Что ты делаешь!?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Э-эй, погоди! Сайто, ты что творишь?!" timeout 60.0
        assert "Э-эй, погоди! Сайто, ты что творишь?!"
    testcase d_0482:
        description "chapters/2/script-ch2_4.rpy:425 Что ты имеешь в виду — ужин."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Как что? Ужинаем." timeout 60.0
        assert "Как что? Ужинаем."
    testcase d_0483:
        description "chapters/2/script-ch2_4.rpy:428 Я не об этом! Что за «открой ротик»!?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да я не об этом! Что ещё за «открой ротик»?!" timeout 60.0
        assert "Да я не об этом! Что ещё за «открой ротик»?!"
    testcase d_0484:
        description "chapters/2/script-ch2_4.rpy:431 А? Что-то странное?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "А? А что тут такого?" timeout 60.0
        assert "А? А что тут такого?"
    testcase d_0485:
        description "chapters/2/script-ch2_4.rpy:435 Я говорю тебе, это странно!"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да странно же это!" timeout 60.0
        assert "Да странно же это!"
    testcase d_0486:
        description "chapters/2/script-ch2_4.rpy:439 Хирага-кун, ты так добр…"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Хирага-кун, ты так добр…" timeout 60.0
        assert "Хирага-кун, ты так добр…"
    testcase d_0487:
        description "chapters/2/script-ch2_4.rpy:443 Что за липкое, балующее отношение!? Ты никог"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Чего ты с ней так носишься?! Со мной ты ни разу так не нянчился!" timeout 60.0
        assert "Чего ты с ней так носишься?! Со мной ты ни разу так не нянчился!"
    testcase d_0488:
        description "chapters/2/script-ch2_4.rpy:447 Но ты всегда в полном порядке, не так ли?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Так ты же у нас всегда здорова как бык!" timeout 60.0
        assert "Так ты же у нас всегда здорова как бык!"
    testcase d_0489:
        description "chapters/2/script-ch2_4.rpy:451 Эм, я не думаю, что это действительно пробле"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Простите, но, по-моему, дело совсем не в этом…" timeout 60.0
        assert "Простите, но, по-моему, дело совсем не в этом…"
    testcase d_0490:
        description "chapters/2/script-ch2_4.rpy:455 Эм, Луиза?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Эм, Луиза?" timeout 60.0
        assert "Эм, Луиза?"
    testcase d_0491:
        description "chapters/2/script-ch2_4.rpy:465 Ха!? К чему это!?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Что?! С чего ты это взял?!" timeout 60.0
        assert "Что?! С чего ты это взял?!"
    testcase d_0492:
        description "chapters/2/script-ch2_4.rpy:469 Ну, ты была раздражена всё это время. Я дума"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да ты весь вечер злишься. Я-то думал, ты уже поужинала. А вдруг ты просто с голоду такая сердитая?" timeout 60.0
        assert "Да ты весь вечер злишься. Я-то думал, ты уже поужинала. А вдруг ты просто с голоду такая сердитая?"
    testcase d_0493:
        description "chapters/2/script-ch2_4.rpy:472 Я поужинала давно!"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да я давным-давно поужинала!" timeout 60.0
        assert "Да я давным-давно поужинала!"
    testcase d_0494:
        description "chapters/2/script-ch2_4.rpy:475 Неужели? Но если ты так раздражена, то… ты н"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да? А всё равно злишься… Ты что, на диету села?" timeout 60.0
        assert "Да? А всё равно злишься… Ты что, на диету села?"
    testcase d_0495:
        description "chapters/2/script-ch2_4.rpy:479 А? Диета?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "А? Диета?" timeout 60.0
        assert "А? Диета?"
    testcase d_0496:
        description "chapters/2/script-ch2_4.rpy:482 Тебе лучше прекратить."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Брось ты это дело." timeout 60.0
        assert "Брось ты это дело."
    testcase d_0497:
        description "chapters/2/script-ch2_4.rpy:485 Пропускать приёмы пищи силой только разрушит"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Будешь морить себя голодом — только здоровье испортишь да нервы расшатаешь. Ничего хорошего из этого не выйдет." timeout 60.0
        assert "Будешь морить себя голодом — только здоровье испортишь да нервы расшатаешь. Ничего хорошего из этого не выйдет."
    testcase d_0498:
        description "chapters/2/script-ch2_4.rpy:489 Неправда! Я этого не делаю!"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да не сижу я ни на какой диете!" timeout 60.0
        assert "Да не сижу я ни на какой диете!"
    testcase d_0499:
        description "chapters/2/script-ch2_4.rpy:493 Тогда всё в порядке. К тому же ты достаточно"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Ну и хорошо. Ты и так отлично выглядишь. А то намучаешься зря, потом опять вес наберёшь — вот будет обидно." timeout 60.0
        assert "Ну и хорошо. Ты и так отлично выглядишь. А то намучаешься зря, потом опять вес наберёшь — вот будет обидно."
    testcase d_0500:
        description "chapters/2/script-ch2_4.rpy:497 Эм… Я говорю тебе, о чём мы вообще говорим?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Э-э… Да о чём ты вообще толкуешь, скажи на милость?!" timeout 60.0
        assert "Э-э… Да о чём ты вообще толкуешь, скажи на милость?!"
    testcase d_0501:
        description "chapters/2/script-ch2_4.rpy:508 Ха!? К-к-к чему это!?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Что?! С-с чего ты это взял?!" timeout 60.0
        assert "Что?! С-с чего ты это взял?!"
    testcase d_0502:
        description "chapters/2/script-ch2_4.rpy:515 А, значит, это не так. Ты просто казалась за"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "А, нет? Просто ты всё про этот «ротик»…" timeout 60.0
        assert "А, нет? Просто ты всё про этот «ротик»…"
    testcase d_0503:
        description "chapters/2/script-ch2_4.rpy:519 Это и то — разные вещи! Почему я должна позв"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да это же совсем другое дело! С какой стати тебе меня кормить?!" timeout 60.0
        assert "Да это же совсем другое дело! С какой стати тебе меня кормить?!"
    testcase d_0504:
        description "chapters/2/script-ch2_4.rpy:523 Да, ты права. Я тоже так думаю."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да, ты права. Я тоже так думаю." timeout 60.0
        assert "Да, ты права. Я тоже так думаю."
    testcase d_0505:
        description "chapters/2/script-ch2_4.rpy:526 …Пока ты понимаешь."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "…Вот и хорошо, что понял." timeout 60.0
        assert "…Вот и хорошо, что понял."
    testcase d_0506:
        description "chapters/2/script-ch2_4.rpy:537 Ха!? К чему это!?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Что?! С чего ты это взял?!" timeout 60.0
        assert "Что?! С чего ты это взял?!"
    testcase d_0507:
        description "chapters/2/script-ch2_4.rpy:543 Ну, ты была раздражена всё это время. Я поду"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да ты весь вечер злишься. Вот я и подумал, может, тебе тоже в постели поваляться хочется." timeout 60.0
        assert "Да ты весь вечер злишься. Вот я и подумал, может, тебе тоже в постели поваляться хочется."
    testcase d_0508:
        description "chapters/2/script-ch2_4.rpy:547 …Правда, разговор с тобой вызывает у меня го"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "…От разговоров с тобой у меня и правда голова болеть начинает. Но уж я-то не стану прикидываться больной, лишь бы в постели поваляться." timeout 60.0
        assert "…От разговоров с тобой у меня и правда голова болеть начинает. Но уж я-то не стану прикидываться больной, лишь бы в постели поваляться."
    testcase d_0509:
        description "chapters/2/script-ch2_4.rpy:551 …О, неужели?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "…О, неужели?" timeout 60.0
        assert "…О, неужели?"
    testcase d_0510:
        description "chapters/2/script-ch2_4.rpy:555 Это так. Я, из всех людей."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Вот именно. Я-то не стану." timeout 60.0
        assert "Вот именно. Я-то не стану."
    testcase d_0511:
        description "chapters/2/script-ch2_4.rpy:563 Никакого странного смысла в этом нет, ладно?"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "Да нет тут никакой подоплёки. Харуна больна. Что особенного в том, что я за ней ухаживаю?" timeout 60.0
        assert "Да нет тут никакой подоплёки. Харуна больна. Что особенного в том, что я за ней ухаживаю?"
    testcase d_0512:
        description "chapters/2/script-ch2_4.rpy:567 Значит, если она больна, ты сделаешь для неё"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "Значит, если она больна, ты сделаешь для неё всё?" timeout 60.0
        assert "Значит, если она больна, ты сделаешь для неё всё?"
    testcase d_0513:
        description "chapters/2/script-ch2_4.rpy:571 Я не зашёл так далеко. Почему ты злишься на "
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "Ну, этого я не говорил. Только почему ты злишься, когда я помогаю больной девушке?" timeout 60.0
        assert "Ну, этого я не говорил. Только почему ты злишься, когда я помогаю больной девушке?"
    testcase d_0514:
        description "chapters/2/script-ch2_4.rpy:575 …П-потому что!"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "…П-потому что!" timeout 60.0
        assert "…П-потому что!"
    testcase d_0515:
        description "chapters/2/script-ch2_4.rpy:579 Пожалуйста, достаточно."
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "Прошу вас, хватит." timeout 60.0
        assert "Прошу вас, хватит."
    testcase d_0516:
        description "chapters/2/script-ch2_4.rpy:585 Харуна…"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "Харуна…" timeout 60.0
        assert "Харуна…"
    testcase d_0517:
        description "chapters/2/script-ch2_4.rpy:588 Хирага-кун — не инструмент мадемуазель Луизы"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "Хирага-кун не ваша собственность, Луиза-сан. Уж вы-то должны знать это лучше всех." timeout 60.0
        assert "Хирага-кун не ваша собственность, Луиза-сан. Уж вы-то должны знать это лучше всех."
    testcase d_0518:
        description "chapters/2/script-ch2_4.rpy:592 Я… У меня нет причин слушать это от тебя!"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "Д-да кто ты такая, чтобы меня поучать?!" timeout 60.0
        assert "Д-да кто ты такая, чтобы меня поучать?!"
    testcase d_0519:
        description "chapters/2/script-ch2_4.rpy:595 И что ещё! Больная, больная, больная — неуже"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "И вообще! Только и слышу, что ты больна да больна! Что, тебе теперь за это кланяться?! Да ну его, этого Сайто!" timeout 60.0
        assert "И вообще! Только и слышу, что ты больна да больна! Что, тебе теперь за это кланяться?! Да ну его, этого Сайто!"
    testcase d_0520:
        description "chapters/2/script-ch2_4.rpy:598 А, эй, Луиза!"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "А, эй, Луиза!" timeout 60.0
        assert "А, эй, Луиза!"
    testcase d_0521:
        description "chapters/2/script-ch2_4.rpy:602 Глупая собака! Глупый фамильяр! Глупый Сайто"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "Глупый пёс! Глупый фамильяр! Глупый Сайто!" timeout 60.0
        assert "Глупый пёс! Глупый фамильяр! Глупый Сайто!"
    testcase d_0522:
        description "chapters/2/script-ch2_4.rpy:606 Честно говоря, мне уже всё равно!"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "Всё, знать тебя не хочу!" timeout 60.0
        assert "Всё, знать тебя не хочу!"
    testcase d_0523:
        description "chapters/2/script-ch2_4b.rpy:11 Из-за переполоха раньше вся академия будто в"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "После такой суматохи вся Академия как на иголках." timeout 60.0
        assert "После такой суматохи вся Академия как на иголках."
    testcase d_0524:
        description "chapters/2/script-ch2_4b.rpy:14 Что поделать. При таком шумном переполохе ег"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "А ты чего ждал? Такой грохот стоял, что уж кто не видел, тот наверняка слышал." timeout 60.0
        assert "А ты чего ждал? Такой грохот стоял, что уж кто не видел, тот наверняка слышал."
    testcase d_0525:
        description "chapters/2/script-ch2_4b.rpy:18 Сайто!"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Сайто!" timeout 60.0
        assert "Сайто!"
    testcase d_0526:
        description "chapters/2/script-ch2_4b.rpy:23 А?"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "А?" timeout 60.0
        assert "А?"
    testcase d_0527:
        description "chapters/2/script-ch2_4b.rpy:26 Я думала, куда ты бродишь, а вот ты где."
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Так вот ты где! А я-то думала, куда ты запропастился." timeout 60.0
        assert "Так вот ты где! А я-то думала, куда ты запропастился."
    testcase d_0528:
        description "chapters/2/script-ch2_4b.rpy:29 Господи, бродишь сам по себе вдали от своей "
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Вот скажи, о чём ты думал, когда бросил хозяйку и пошёл шляться где вздумается?" timeout 60.0
        assert "Вот скажи, о чём ты думал, когда бросил хозяйку и пошёл шляться где вздумается?"
    testcase d_0529:
        description "chapters/2/script-ch2_4b.rpy:33 Потому что я не знаю, когда этот бомбист мож"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Да ведь этот бомбист в любой момент может вернуться." timeout 60.0
        assert "Да ведь этот бомбист в любой момент может вернуться."
    testcase d_0530:
        description "chapters/2/script-ch2_4b.rpy:36 Поэтому я подумал, что кто-то должен патрули"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Вот я и подумал, что кому-то надо на всякий случай всё тут обойти." timeout 60.0
        assert "Вот я и подумал, что кому-то надо на всякий случай всё тут обойти."
    testcase d_0531:
        description "chapters/2/script-ch2_4b.rpy:40 Я понимаю это, но… тогда хотя бы посоветуйся"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Я понимаю это, но… тогда хотя бы посоветуйся со мной заранее. Я бы волновалась, куда ты пошёл, понимаешь?" timeout 60.0
        assert "Я понимаю это, но… тогда хотя бы посоветуйся со мной заранее. Я бы волновалась, куда ты пошёл, понимаешь?"
    testcase d_0532:
        description "chapters/2/script-ch2_4b.rpy:44 Это было бездумно с моей стороны. Прости."
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Ну да, тут я виноват. Прости." timeout 60.0
        assert "Ну да, тут я виноват. Прости."
    testcase d_0533:
        description "chapters/2/script-ch2_4b.rpy:48 На самом деле я бы тех подозрительных типов "
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Будь моя воля, я бы этих типов одним заклинанием разметала, а потом переловила!" timeout 60.0
        assert "Будь моя воля, я бы этих типов одним заклинанием разметала, а потом переловила!"
    testcase d_0534:
        description "chapters/2/script-ch2_4b.rpy:51 Нет-нет, если ты снесёшь их магией, их жизни"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Эй, полегче! Они ж после твоего заклинания могут и не выжить!" timeout 60.0
        assert "Эй, полегче! Они ж после твоего заклинания могут и не выжить!"
    testcase d_0535:
        description "chapters/2/script-ch2_4b.rpy:55 Во-первых, твоя магия — это то, что другие н"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "И потом, про твою магию ведь никто не должен знать? Нельзя же колдовать направо и налево." timeout 60.0
        assert "И потом, про твою магию ведь никто не должен знать? Нельзя же колдовать направо и налево."
    testcase d_0536:
        description "chapters/2/script-ch2_4b.rpy:59 Я знаю это и без твоих слов, Сайто. Что «Пус"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Я и без тебя знаю, Сайто, что о Пустоте никому говорить нельзя." timeout 60.0
        assert "Я и без тебя знаю, Сайто, что о Пустоте никому говорить нельзя."
    testcase d_0537:
        description "chapters/2/script-ch2_4b.rpy:63 Но все думают, что я не умею хорошо использо"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Но все думают, что я никудышная волшебница. Для них я всё та же Луиза-Нулиза." timeout 60.0
        assert "Но все думают, что я никудышная волшебница. Для них я всё та же Луиза-Нулиза."
    testcase d_0538:
        description "chapters/2/script-ch2_4b.rpy:67 Луиза…"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Луиза…" timeout 60.0
        assert "Луиза…"
    testcase d_0539:
        description "chapters/2/script-ch2_4b.rpy:74 Я знаю."
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "А я-то знаю правду." timeout 60.0
        assert "А я-то знаю правду."
    testcase d_0540:
        description "chapters/2/script-ch2_4b.rpy:77 Ч-что, вдруг?"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Т-ты это к чему вдруг?" timeout 60.0
        assert "Т-ты это к чему вдруг?"
    testcase d_0541:
        description "chapters/2/script-ch2_4b.rpy:83 Даже если больше никто в этом мире не знает,"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Пусть хоть весь мир об этом не знает, я-то знаю, верно? Так что не вешай нос." timeout 60.0
        assert "Пусть хоть весь мир об этом не знает, я-то знаю, верно? Так что не вешай нос."
    testcase d_0542:
        description "chapters/2/script-ch2_4b.rpy:87 Са… Сайто?"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Са… Сайто?" timeout 60.0
        assert "Са… Сайто?"
    testcase d_0543:
        description "chapters/2/script-ch2_4b.rpy:91 Я сказал, не делай такое плачущее лицо. Это "
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Ну же, не надо так, а то сейчас расплачешься. Не похоже это на тебя, Луиза." timeout 60.0
        assert "Ну же, не надо так, а то сейчас расплачешься. Не похоже это на тебя, Луиза."
    testcase d_0544:
        description "chapters/2/script-ch2_4b.rpy:95 К-кто делает плачущее лицо! Я не такая!"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "К-кто тут собрался плакать?! Я и не думала!" timeout 60.0
        assert "К-кто тут собрался плакать?! Я и не думала!"
    testcase d_0545:
        description "chapters/2/script-ch2_4b.rpy:101 Не беспокойся об этом."
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Не беспокойся об этом." timeout 60.0
        assert "Не беспокойся об этом."
    testcase d_0546:
        description "chapters/2/script-ch2_4b.rpy:104 …Ты говоришь это уже слишком легкомысленно."
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "…Легко тебе говорить." timeout 60.0
        assert "…Легко тебе говорить."
    testcase d_0547:
        description "chapters/2/script-ch2_4b.rpy:111 Это не легкомысленно. Ну, я не понимаю дворя"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Да я серьёзно. Конечно, что я понимаю в вашей дворянской чести…" timeout 60.0
        assert "Да я серьёзно. Конечно, что я понимаю в вашей дворянской чести…"
    testcase d_0548:
        description "chapters/2/script-ch2_4b.rpy:115 Ты сама знаешь, что ты не «Луиза-Нулиза». Чт"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Но ты-то сама знаешь, что никакая ты не Луиза-Нулиза. И что бы там ни болтали остальные, этого не изменить, правда?" timeout 60.0
        assert "Но ты-то сама знаешь, что никакая ты не Луиза-Нулиза. И что бы там ни болтали остальные, этого не изменить, правда?"
    testcase d_0549:
        description "chapters/2/script-ch2_4b.rpy:119 Да… это так. Это правда."
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Ну да… Тут ты прав." timeout 60.0
        assert "Ну да… Тут ты прав."
    testcase d_0550:
        description "chapters/2/script-ch2_4b.rpy:125 Когда-нибудь настанет день, когда ты сможешь"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Когда-нибудь ты сможешь всем рассказать." timeout 60.0
        assert "Когда-нибудь ты сможешь всем рассказать."
    testcase d_0551:
        description "chapters/2/script-ch2_4b.rpy:128 Э…?"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Э…?" timeout 60.0
        assert "Э…?"
    testcase d_0552:
        description "chapters/2/script-ch2_4b.rpy:132 Сейчас ты единственный носитель «Пустоты» в "
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Пока что во всей стране ты одна владеешь магией Пустоты…" timeout 60.0
        assert "Пока что во всей стране ты одна владеешь магией Пустоты…"
    testcase d_0553:
        description "chapters/2/script-ch2_4b.rpy:135 Если бы это стало известно, тобой могли бы в"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Если об этом узнают, кто-нибудь может использовать твою силу во зло. Вот почему ты должна молчать, так?" timeout 60.0
        assert "Если об этом узнают, кто-нибудь может использовать твою силу во зло. Вот почему ты должна молчать, так?"
    testcase d_0554:
        description "chapters/2/script-ch2_4b.rpy:138 Д-да. Её Высочество говорила это, но…"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Д-да, так и сказала Её Высочество, но…" timeout 60.0
        assert "Д-да, так и сказала Её Высочество, но…"
    testcase d_0555:
        description "chapters/2/script-ch2_4b.rpy:142 То есть, другими словами, когда люди, которы"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Выходит, как только не останется желающих тобой воспользоваться, ты сможешь во всеуслышание заявить, кто ты такая?" timeout 60.0
        assert "Выходит, как только не останется желающих тобой воспользоваться, ты сможешь во всеуслышание заявить, кто ты такая?"
    testcase d_0556:
        description "chapters/2/script-ch2_4b.rpy:145 Д-да. Теоретически так и есть."
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Д-да. Теоретически так и есть." timeout 60.0
        assert "Д-да. Теоретически так и есть."
    testcase d_0557:
        description "chapters/2/script-ch2_4b.rpy:149 Тогда то, что тебе следует делать, — оттачив"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Так, может, тебе стоит побольше упражняться в магии, чтобы стать сильнее? Поможешь принцессе — и всё в порядке!" timeout 60.0
        assert "Так, может, тебе стоит побольше упражняться в магии, чтобы стать сильнее? Поможешь принцессе — и всё в порядке!"
    testcase d_0558:
        description "chapters/2/script-ch2_4b.rpy:152 …Когда я тебя слушаю, мир кажется ужасно про"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "…Послушать тебя, так всё на свете проще простого." timeout 60.0
        assert "…Послушать тебя, так всё на свете проще простого."
    testcase d_0559:
        description "chapters/2/script-ch2_4b.rpy:156 Что, это плохо?"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Это ты к чему?" timeout 60.0
        assert "Это ты к чему?"
    testcase d_0560:
        description "chapters/2/script-ch2_4b.rpy:159 Если бы всё шло так легко, никому не пришлос"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "К тому, что будь всё так просто, мы бы и горя не знали." timeout 60.0
        assert "К тому, что будь всё так просто, мы бы и горя не знали."
    testcase d_0561:
        description "chapters/2/script-ch2_4b.rpy:163 Мне кажется, меня гладко обвели вокруг пальц"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Мне кажется, меня гладко обвели вокруг пальца, но с этого раза разговаривай со мной как следует." timeout 60.0
        assert "Мне кажется, меня гладко обвели вокруг пальца, но с этого раза разговаривай со мной как следует."
    testcase d_0562:
        description "chapters/2/script-ch2_4b.rpy:166 Да, понял."
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Да, понял." timeout 60.0
        assert "Да, понял."
    testcase d_0563:
        description "chapters/2/script-ch2_4b.rpy:169 Тогда я вернусь в комнату. Ты постарайся на "
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Ладно, я к себе. А ты тут смотри в оба." timeout 60.0
        assert "Ладно, я к себе. А ты тут смотри в оба."
    testcase d_0564:
        description "chapters/2/script-ch2_4b.rpy:172 Понял. Я тщательно патрулирую."
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Есть! Всё как следует проверю." timeout 60.0
        assert "Есть! Всё как следует проверю."
    testcase d_0565:
        description "chapters/2/script-ch2_4b.rpy:182 Похоже, здесь ничего особенно плохого нет…"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Здесь вроде всё спокойно…" timeout 60.0
        assert "Здесь вроде всё спокойно…"
    testcase d_0566:
        description "chapters/2/script-ch2_4b.rpy:186 А, Сайто-сан!"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "А, Сайто-сан!" timeout 60.0
        assert "А, Сайто-сан!"
    testcase d_0567:
        description "chapters/2/script-ch2_4b.rpy:191 А, привет, Сиеста."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "А, привет, Сиеста." timeout 60.0
        assert "А, привет, Сиеста."
    testcase d_0568:
        description "chapters/2/script-ch2_4b.rpy:194 Слава богу, Сайто-сан, ты в безопасности."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Слава богу, Сайто-сан, с вами всё в порядке!" timeout 60.0
        assert "Слава богу, Сайто-сан, с вами всё в порядке!"
    testcase d_0569:
        description "chapters/2/script-ch2_4b.rpy:198 А? В безопасности?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "А? А что со мной могло случиться?" timeout 60.0
        assert "А? А что со мной могло случиться?"
    testcase d_0570:
        description "chapters/2/script-ch2_4b.rpy:202 Раньше снаружи был громкий взрыв, не так ли?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Вы ведь слышали, как недавно на улице что-то взорвалось?" timeout 60.0
        assert "Вы ведь слышали, как недавно на улице что-то взорвалось?"
    testcase d_0571:
        description "chapters/2/script-ch2_4b.rpy:205 Потом учителя академии сказали: «Простолюдин"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "А потом преподаватели велели всем простолюдинам оставаться в здании…" timeout 60.0
        assert "А потом преподаватели велели всем простолюдинам оставаться в здании…"
    testcase d_0572:
        description "chapters/2/script-ch2_4b.rpy:208 Поэтому я понятия не имела, что произошло сн"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Поэтому я понятия не имела, что произошло снаружи." timeout 60.0
        assert "Поэтому я понятия не имела, что произошло снаружи."
    testcase d_0573:
        description "chapters/2/script-ch2_4b.rpy:211 Я так волновалась, думая, а вдруг с тобой чт"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Я места себе не находила. Вдруг с вами что-нибудь случилось, Сайто-сан?.." timeout 60.0
        assert "Я места себе не находила. Вдруг с вами что-нибудь случилось, Сайто-сан?.."
    testcase d_0574:
        description "chapters/2/script-ch2_4b.rpy:215 Я в порядке, как видишь. Сейчас я патрулирую"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Как видишь, я цел и невредим. Вот, делаю обход, проверяю, всё ли спокойно." timeout 60.0
        assert "Как видишь, я цел и невредим. Вот, делаю обход, проверяю, всё ли спокойно."
    testcase d_0575:
        description "chapters/2/script-ch2_4b.rpy:219 Неужели. Сайто-сан, ты правда надёжный."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Вот оно что. На вас всегда можно положиться, Сайто-сан." timeout 60.0
        assert "Вот оно что. На вас всегда можно положиться, Сайто-сан."
    testcase d_0576:
        description "chapters/2/script-ch2_4b.rpy:222 П-правда? Аха-ха…"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "П-правда? Аха-ха…" timeout 60.0
        assert "П-правда? Аха-ха…"
    testcase d_0577:
        description "chapters/2/script-ch2_4b.rpy:226 Но что, чёрт возьми, произошло?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Но что же всё-таки случилось?" timeout 60.0
        assert "Но что же всё-таки случилось?"
    testcase d_0578:
        description "chapters/2/script-ch2_4b.rpy:229 А, это…"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "А, это…" timeout 60.0
        assert "А, это…"
    testcase d_0579:
        description "chapters/2/script-ch2_4b.rpy:236 Подозрительный человек проник внутрь."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "В Академию пробрался какой-то подозрительный тип." timeout 60.0
        assert "В Академию пробрался какой-то подозрительный тип."
    testcase d_0580:
        description "chapters/2/script-ch2_4b.rpy:239 Подозрительный человек?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Подозрительный тип?" timeout 60.0
        assert "Подозрительный тип?"
    testcase d_0581:
        description "chapters/2/script-ch2_4b.rpy:243 Да. Парень, который вчера пытался забрать Ха"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Ага. Тот, что вчера пытался увести Харуну, и его сообщник, бомбист." timeout 60.0
        assert "Ага. Тот, что вчера пытался увести Харуну, и его сообщник, бомбист."
    testcase d_0582:
        description "chapters/2/script-ch2_4b.rpy:247 Эти люди проникли на территорию академии!?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Они пробрались на территорию Академии?!" timeout 60.0
        assert "Они пробрались на территорию Академии?!"
    testcase d_0583:
        description "chapters/2/script-ch2_4b.rpy:250 А, да. Я, Луиза и остальные побили их, но он"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Да. Мы с Луизой и остальными их одолели, да они улизнули." timeout 60.0
        assert "Да. Мы с Луизой и остальными их одолели, да они улизнули."
    testcase d_0584:
        description "chapters/2/script-ch2_4b.rpy:253 Поэтому я патрулирую, чтобы проверить, не ве"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Вот и проверяю, не вернулись ли они." timeout 60.0
        assert "Вот и проверяю, не вернулись ли они."
    testcase d_0585:
        description "chapters/2/script-ch2_4b.rpy:257 Неужели. Как и подобает тебе, Сайто-сан."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Так вот в чём дело! Я знала, что на вас можно положиться, Сайто-сан." timeout 60.0
        assert "Так вот в чём дело! Я знала, что на вас можно положиться, Сайто-сан."
    testcase d_0586:
        description "chapters/2/script-ch2_4b.rpy:260 Нет, это не так уж важно. Я могу только стол"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Да что ты, пустяки. Я ведь больше ничем и помочь не могу." timeout 60.0
        assert "Да что ты, пустяки. Я ведь больше ничем и помочь не могу."
    testcase d_0587:
        description "chapters/2/script-ch2_4b.rpy:264 Нет, это ВАЖНО. И всё же ты не хвастаешься э"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Ну что вы, какие же это пустяки! А вы ещё и не хвастаетесь… Какой вы скромный, Сайто-сан." timeout 60.0
        assert "Ну что вы, какие же это пустяки! А вы ещё и не хвастаетесь… Какой вы скромный, Сайто-сан."
    testcase d_0588:
        description "chapters/2/script-ch2_4b.rpy:268 А, нет, ха-ха-ха…"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "А, нет, ха-ха-ха…" timeout 60.0
        assert "А, нет, ха-ха-ха…"
    testcase d_0589:
        description "chapters/2/script-ch2_4b.rpy:270 Если меня так открыто хвалят, я смущусь."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Она меня так нахваливает, что я уже краснею." timeout 60.0
        assert "Она меня так нахваливает, что я уже краснею."
    testcase d_0590:
        description "chapters/2/script-ch2_4b.rpy:276 Эта Луиза снова натворила."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Луиза опять дел натворила." timeout 60.0
        assert "Луиза опять дел натворила."
    testcase d_0591:
        description "chapters/2/script-ch2_4b.rpy:279 О боже, мадемуазель Вальер?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Ах, мадемуазель Вальер?" timeout 60.0
        assert "Ах, мадемуазель Вальер?"
    testcase d_0592:
        description "chapters/2/script-ch2_4b.rpy:283 Именно, она снова позволила магии выйти из-п"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Ага, у неё опять магия из-под контроля вышла. Во дворе теперь воронка — будь здоров!" timeout 60.0
        assert "Ага, у неё опять магия из-под контроля вышла. Во дворе теперь воронка — будь здоров!"
    testcase d_0593:
        description "chapters/2/script-ch2_4b.rpy:287 О боже."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "О боже." timeout 60.0
        assert "О боже."
    testcase d_0594:
        description "chapters/2/script-ch2_4b.rpy:290 Поэтому сейчас они как раз восстанавливают д"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Вот двор сейчас и приводят в порядок." timeout 60.0
        assert "Вот двор сейчас и приводят в порядок."
    testcase d_0595:
        description "chapters/2/script-ch2_4b.rpy:293 Думаю, они говорят людям не выходить наружу,"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Наверное, потому и велели не выходить, чтобы никто туда не свалился." timeout 60.0
        assert "Наверное, потому и велели не выходить, чтобы никто туда не свалился."
    testcase d_0596:
        description "chapters/2/script-ch2_4b.rpy:297 Это ложь, не так ли?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Вы ведь всё это придумали, да?" timeout 60.0
        assert "Вы ведь всё это придумали, да?"
    testcase d_0597:
        description "chapters/2/script-ch2_4b.rpy:300 Ч-что? Почему ты так думаешь?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Ч-что? Почему ты так думаешь?" timeout 60.0
        assert "Ч-что? Почему ты так думаешь?"
    testcase d_0598:
        description "chapters/2/script-ch2_4b.rpy:304 Потому что если тот недавний взрыв был делом"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Если это мадемуазель Вальер устроила взрыв, зачем же вам тогда делать обход, Сайто-сан?" timeout 60.0
        assert "Если это мадемуазель Вальер устроила взрыв, зачем же вам тогда делать обход, Сайто-сан?"
    testcase d_0599:
        description "chapters/2/script-ch2_4b.rpy:307 Ты соврал специально, чтобы я не волновалась"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Вы ведь нарочно так сказали, чтобы я не волновалась, правда, Сайто-сан?" timeout 60.0
        assert "Вы ведь нарочно так сказали, чтобы я не волновалась, правда, Сайто-сан?"
    testcase d_0600:
        description "chapters/2/script-ch2_4b.rpy:311 Хм, ты меня раскусила. Прости, Сиеста. Ты пр"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Хм, ты меня раскусила. Прости, Сиеста. Ты права, это была сплошная ложь." timeout 60.0
        assert "Хм, ты меня раскусила. Прости, Сиеста. Ты права, это была сплошная ложь."
    testcase d_0601:
        description "chapters/2/script-ch2_4b.rpy:315 У-фу-фу… Сайто-сан, ты так добр."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Хи-хи… Какой же вы добрый, Сайто-сан." timeout 60.0
        assert "Хи-хи… Какой же вы добрый, Сайто-сан."
    testcase d_0602:
        description "chapters/2/script-ch2_4b.rpy:320 А, нет. Это не так уж важно."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Да ну, что ты. Пустяки." timeout 60.0
        assert "Да ну, что ты. Пустяки."
    testcase d_0603:
        description "chapters/2/script-ch2_4b.rpy:326 Я тоже не знаю."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Я тоже не знаю." timeout 60.0
        assert "Я тоже не знаю."
    testcase d_0604:
        description "chapters/2/script-ch2_4b.rpy:329 Вот как?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Вот как?" timeout 60.0
        assert "Вот как?"
    testcase d_0605:
        description "chapters/2/script-ch2_4b.rpy:335 Я знаю, что снаружи произошёл огромный взрыв"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Знаю только, что на улице здорово рвануло. А что именно случилось, я, к сожалению, не видел…" timeout 60.0
        assert "Знаю только, что на улице здорово рвануло. А что именно случилось, я, к сожалению, не видел…"
    testcase d_0606:
        description "chapters/2/script-ch2_4b.rpy:338 Неужели. Интересно, что, чёрт возьми, произо"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Вот как… Что же там всё-таки случилось?" timeout 60.0
        assert "Вот как… Что же там всё-таки случилось?"
    testcase d_0607:
        description "chapters/2/script-ch2_4b.rpy:341 Я не знаю, но если это был не несчастный слу"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Не знаю. А вдруг это не случайность? Если к нам кто-то пробрался, жди беды." timeout 60.0
        assert "Не знаю. А вдруг это не случайность? Если к нам кто-то пробрался, жди беды."
    testcase d_0608:
        description "chapters/2/script-ch2_4b.rpy:344 Поэтому я вот так патрулирую."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Вот я и решил всё тут обойти." timeout 60.0
        assert "Вот я и решил всё тут обойти."
    testcase d_0609:
        description "chapters/2/script-ch2_4b.rpy:347 Неужели. Тебе тоже должно быть нелегко, Сайт"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Неужели. Тебе тоже должно быть нелегко, Сайто-сан." timeout 60.0
        assert "Неужели. Тебе тоже должно быть нелегко, Сайто-сан."
    testcase d_0610:
        description "chapters/2/script-ch2_4b.rpy:351 Нет, я могу только столько."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Нет, я могу только столько." timeout 60.0
        assert "Нет, я могу только столько."
    testcase d_0611:
        description "chapters/2/script-ch2_4b.rpy:355 Всё в порядке. Люди здесь, чтобы делать то, "
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Ну и что же? По-моему, каждый для того и живёт, чтобы делать то, что ему по силам." timeout 60.0
        assert "Ну и что же? По-моему, каждый для того и живёт, чтобы делать то, что ему по силам."
    testcase d_0612:
        description "chapters/2/script-ch2_4b.rpy:359 Да, ты права. Как и подобает Сиесте. Ты гово"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "А ведь ты права. До чего же хорошо ты это сказала, Сиеста!" timeout 60.0
        assert "А ведь ты права. До чего же хорошо ты это сказала, Сиеста!"
    testcase d_0613:
        description "chapters/2/script-ch2_4b.rpy:363 О, перестань. Это не так уж важно."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Ну что вы, ничего особенного я не сказала." timeout 60.0
        assert "Ну что вы, ничего особенного я не сказала."
    testcase d_0614:
        description "chapters/2/script-ch2_4b.rpy:368 Тогда, если увидишь кого-то незнакомого или "
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Если увидишь незнакомца или заметишь, что кто-то ведёт себя подозрительно, скажешь мне или кому-нибудь из преподавателей?" timeout 60.0
        assert "Если увидишь незнакомца или заметишь, что кто-то ведёт себя подозрительно, скажешь мне или кому-нибудь из преподавателей?"
    testcase d_0615:
        description "chapters/2/script-ch2_4b.rpy:371 Да, поняла. Ты тоже береги себя, Сайто-сан."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Хорошо. Вы тоже берегите себя, Сайто-сан." timeout 60.0
        assert "Хорошо. Вы тоже берегите себя, Сайто-сан."
    testcase d_0616:
        description "chapters/2/script-ch2_4b.rpy:374 Спасибо."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Спасибо." timeout 60.0
        assert "Спасибо."
    testcase d_0617:
        description "chapters/2/script-ch2_4c.rpy:12 Из-за той суматохи тут почти никого и нет."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Из-за той суматохи тут почти никого и нет." timeout 60.0
        assert "Из-за той суматохи тут почти никого и нет."
    testcase d_0618:
        description "chapters/2/script-ch2_4c.rpy:15 Любой обычный человек и думать не станет сов"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Нормальный человек сам на рожон не полезет." timeout 60.0
        assert "Нормальный человек сам на рожон не полезет."
    testcase d_0619:
        description "chapters/2/script-ch2_4c.rpy:18 Ну, это тоже верно."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Ну, это тоже верно." timeout 60.0
        assert "Ну, это тоже верно."
    testcase d_0620:
        description "chapters/2/script-ch2_4c.rpy:21 Только вот редкое исключение — это ты, напар"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Хотя вот ты, напарник, у нас редкое исключение." timeout 60.0
        assert "Хотя вот ты, напарник, у нас редкое исключение."
    testcase d_0621:
        description "chapters/2/script-ch2_4c.rpy:25 Заткнись."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Заткнись." timeout 60.0
        assert "Заткнись."
    testcase d_0622:
        description "chapters/2/script-ch2_4c.rpy:29 Ох, это же Дорогой. Что ты делаешь в таком м"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Какая встреча, Дорогой! Ты какими судьбами здесь?" timeout 60.0
        assert "Какая встреча, Дорогой! Ты какими судьбами здесь?"
    testcase d_0623:
        description "chapters/2/script-ch2_4c.rpy:35 Кирхе? Что ты тут делаешь?"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Кирхе? Что ты тут делаешь?" timeout 60.0
        assert "Кирхе? Что ты тут делаешь?"
    testcase d_0624:
        description "chapters/2/script-ch2_4c.rpy:38 А ты что здесь делаешь, Дорогой?"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "А ты что здесь делаешь, Дорогой?" timeout 60.0
        assert "А ты что здесь делаешь, Дорогой?"
    testcase d_0625:
        description "chapters/2/script-ch2_4c.rpy:41 Я переживал, что те снова вернутся, так что "
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Боюсь, как бы они не вернулись. Вот и решил всё тут обойти." timeout 60.0
        assert "Боюсь, как бы они не вернулись. Вот и решил всё тут обойти."
    testcase d_0626:
        description "chapters/2/script-ch2_4c.rpy:45 Ну и, само собой, Дорогой! И смелая твоя сто"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Узнаю своего Дорогого! А как мне нравится твоя отвага!" timeout 60.0
        assert "Узнаю своего Дорогого! А как мне нравится твоя отвага!"
    testcase d_0627:
        description "chapters/2/script-ch2_4c.rpy:48 А что насчёт тебя, Кирхе — почему ты вернула"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "А ты-то зачем вернулась, Кирхе? Вдруг они ещё здесь?" timeout 60.0
        assert "А ты-то зачем вернулась, Кирхе? Вдруг они ещё здесь?"
    testcase d_0628:
        description "chapters/2/script-ch2_4c.rpy:52 Ох, ты обо мне переживаешь? Как приятно, Дор"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Ох, ты обо мне переживаешь? Как приятно, Дорогой." timeout 60.0
        assert "Ох, ты обо мне переживаешь? Как приятно, Дорогой."
    testcase d_0629:
        description "chapters/2/script-ch2_4c.rpy:56 Слушай-ка…"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Слушай-ка…" timeout 60.0
        assert "Слушай-ка…"
    testcase d_0630:
        description "chapters/2/script-ch2_4c.rpy:63 Побеспокоился бы о любом."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Я бы за любого волновался." timeout 60.0
        assert "Я бы за любого волновался."
    testcase d_0631:
        description "chapters/2/script-ch2_4c.rpy:66 Ох, как жаль. Я-то надеялась, что ты будешь "
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Ох, как жаль. Я-то надеялась, что ты будешь переживать только обо мне…" timeout 60.0
        assert "Ох, как жаль. Я-то надеялась, что ты будешь переживать только обо мне…"
    testcase d_0632:
        description "chapters/2/script-ch2_4c.rpy:69 Как я мог бы? По крайней мере, если это кто-"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Ну как я могу? Увидел бы здесь кого-нибудь из знакомых — конечно, стал бы волноваться." timeout 60.0
        assert "Ну как я могу? Увидел бы здесь кого-нибудь из знакомых — конечно, стал бы волноваться."
    testcase d_0633:
        description "chapters/2/script-ch2_4c.rpy:73 Хм. Дорогой, у тебя действительно широкие вз"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Какое же у тебя большое сердце, Дорогой." timeout 60.0
        assert "Какое же у тебя большое сердце, Дорогой."
    testcase d_0634:
        description "chapters/2/script-ch2_4c.rpy:77 Вот как?"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Вот как?" timeout 60.0
        assert "Вот как?"
    testcase d_0635:
        description "chapters/2/script-ch2_4c.rpy:81 Именно так."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Именно так." timeout 60.0
        assert "Именно так."
    testcase d_0636:
        description "chapters/2/script-ch2_4c.rpy:87 Потому что это ты, Кирхе, я и волнуюсь."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Вот за тебя-то я и волнуюсь, Кирхе." timeout 60.0
        assert "Вот за тебя-то я и волнуюсь, Кирхе."
    testcase d_0637:
        description "chapters/2/script-ch2_4c.rpy:90 Ах, какой же ты неоткровенный."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Надо же, какая откровенность!" timeout 60.0
        assert "Надо же, какая откровенность!"
    testcase d_0638:
        description "chapters/2/script-ch2_4c.rpy:95 Хоть бы серьёзно отнёсся. Я знаю, что ты сил"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Да послушай ты, я серьёзно! Знаю, Кирхе, ты сильная, но мы ведь даже не знаем, с кем имеем дело!" timeout 60.0
        assert "Да послушай ты, я серьёзно! Знаю, Кирхе, ты сильная, но мы ведь даже не знаем, с кем имеем дело!"
    testcase d_0639:
        description "chapters/2/script-ch2_4c.rpy:99 Я не расслабляюсь. Бой может случиться в люб"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Я всегда начеку. Бой может начаться в любую минуту. Но мне приятно, что ты так откровенен со мной, Дорогой." timeout 60.0
        assert "Я всегда начеку. Бой может начаться в любую минуту. Но мне приятно, что ты так откровенен со мной, Дорогой."
    testcase d_0640:
        description "chapters/2/script-ch2_4c.rpy:105 Фух."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Фух." timeout 60.0
        assert "Фух."
    testcase d_0641:
        description "chapters/2/script-ch2_4c.rpy:109 Нет девчонки, которая не обрадовалась бы рыц"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Какая же девушка не обрадуется, если рыцарь так о ней заботится?" timeout 60.0
        assert "Какая же девушка не обрадуется, если рыцарь так о ней заботится?"
    testcase d_0642:
        description "chapters/2/script-ch2_4c.rpy:115 Это не то чтобы я волновался за тебя."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Да я за тебя и не волнуюсь." timeout 60.0
        assert "Да я за тебя и не волнуюсь."
    testcase d_0643:
        description "chapters/2/script-ch2_4c.rpy:119 Что это значит?"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Что это значит?" timeout 60.0
        assert "Что это значит?"
    testcase d_0644:
        description "chapters/2/script-ch2_4c.rpy:125 Ну, из встреченных мной магов ты довольно си"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Ты же одна из самых сильных волшебниц, каких я встречал, Кирхе. Разве ты не обиделась бы, если бы я за тебя волновался?" timeout 60.0
        assert "Ты же одна из самых сильных волшебниц, каких я встречал, Кирхе. Разве ты не обиделась бы, если бы я за тебя волновался?"
    testcase d_0645:
        description "chapters/2/script-ch2_4c.rpy:128 Оценка в целом верна, но выражаться так неуч"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Насчёт моих сил ты прав, а вот так говорить и правда обидно." timeout 60.0
        assert "Насчёт моих сил ты прав, а вот так говорить и правда обидно."
    testcase d_0646:
        description "chapters/2/script-ch2_4c.rpy:132 Ух. П-правда. Прости."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Ой. Д-да? Прости." timeout 60.0
        assert "Ой. Д-да? Прости."
    testcase d_0647:
        description "chapters/2/script-ch2_4c.rpy:136 Ничего. Только впредь будь осторожнее."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Да ладно. Только впредь думай, что говоришь." timeout 60.0
        assert "Да ладно. Только впредь думай, что говоришь."
    testcase d_0648:
        description "chapters/2/script-ch2_4c.rpy:139 Да."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0649:
        description "chapters/2/script-ch2_4c.rpy:144 В конце концов, что ты тут делаешь, Кирхе?"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Так что же ты здесь делаешь, Кирхе?" timeout 60.0
        assert "Так что же ты здесь делаешь, Кирхе?"
    testcase d_0650:
        description "chapters/2/script-ch2_4c.rpy:147 Я подумала, не осталось ли следов тех людей,"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Вот, осматриваюсь. Вдруг эти типы оставили хоть какой-нибудь след?" timeout 60.0
        assert "Вот, осматриваюсь. Вдруг эти типы оставили хоть какой-нибудь след?"
    testcase d_0651:
        description "chapters/2/script-ch2_4c.rpy:150 И что-нибудь поняла, Кирхе?"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Ну и как, Кирхе? Удалось что-нибудь выяснить?" timeout 60.0
        assert "Ну и как, Кирхе? Удалось что-нибудь выяснить?"
    testcase d_0652:
        description "chapters/2/script-ch2_4c.rpy:153 Насчёт взрыва — следов применения бомбы или "
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Пока могу сказать только одно. Взорвалась бомба, а следов магии нет." timeout 60.0
        assert "Пока могу сказать только одно. Взорвалась бомба, а следов магии нет."
    testcase d_0653:
        description "chapters/2/script-ch2_4c.rpy:156 Правда, профессор Кольбер забрал землю вокру"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Правда, профессор Кольбер взял отсюда немного земли и унёс к себе в лабораторию. Наверное, тоже хочет кое-что проверить." timeout 60.0
        assert "Правда, профессор Кольбер взял отсюда немного земли и унёс к себе в лабораторию. Наверное, тоже хочет кое-что проверить."
    testcase d_0654:
        description "chapters/2/script-ch2_4c.rpy:159 Понятно. Если узнаешь что-нибудь — скажи и м"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Понятно. Если узнаешь что-нибудь — скажи и мне." timeout 60.0
        assert "Понятно. Если узнаешь что-нибудь — скажи и мне."
    testcase d_0655:
        description "chapters/2/script-ch2_4c.rpy:163 Поняла. И тебе удачи в патруле, Дорогой."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Конечно. Удачного обхода, Дорогой!" timeout 60.0
        assert "Конечно. Удачного обхода, Дорогой!"
    testcase d_0656:
        description "chapters/2/script-ch2_4c.rpy:173 Похоже, здесь особого ущерба нет. …Эй, тут Т"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Здесь вроде ничего не пострадало. О, Табита!" timeout 60.0
        assert "Здесь вроде ничего не пострадало. О, Табита!"
    testcase d_0657:
        description "chapters/2/script-ch2_4c.rpy:180 Она просто читает книгу, как ни в чём не быв"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Сидит себе читает, будто и не было всей этой суматохи." timeout 60.0
        assert "Сидит себе читает, будто и не было всей этой суматохи."
    testcase d_0658:
        description "chapters/2/script-ch2_4c.rpy:183 Эй, Табита. В классе всё в порядке?"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Эй, Табита. В классе всё в порядке?" timeout 60.0
        assert "Эй, Табита. В классе всё в порядке?"
    testcase d_0659:
        description "chapters/2/script-ch2_4c.rpy:186 …В порядке?"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…В порядке?" timeout 60.0
        assert "…В порядке?"
    testcase d_0660:
        description "chapters/2/script-ch2_4c.rpy:189 Тот взрыв только что. Слышен был сильный шум"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Я про взрыв. Слышала, как там снаружи грохнуло?" timeout 60.0
        assert "Я про взрыв. Слышала, как там снаружи грохнуло?"
    testcase d_0661:
        description "chapters/2/script-ch2_4c.rpy:192 …Угу."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…(Кивает.)" timeout 60.0
        assert "…(Кивает.)"
    testcase d_0662:
        description "chapters/2/script-ch2_4c.rpy:195 Табита, с тобой всё в порядке?"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Табита, с тобой всё в порядке?" timeout 60.0
        assert "Табита, с тобой всё в порядке?"
    testcase d_0663:
        description "chapters/2/script-ch2_4c.rpy:198 …Да. Почему?"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Да. Почему?" timeout 60.0
        assert "…Да. Почему?"
    testcase d_0664:
        description "chapters/2/script-ch2_4c.rpy:201 Почему, спрашиваешь…?"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Почему, спрашиваешь…?" timeout 60.0
        assert "Почему, спрашиваешь…?"
    testcase d_0665:
        description "chapters/2/script-ch2_4c.rpy:204 …Почему ты это спрашиваешь?"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Почему ты это спрашиваешь?" timeout 60.0
        assert "…Почему ты это спрашиваешь?"
    testcase d_0666:
        description "chapters/2/script-ch2_4c.rpy:207 Потому что…"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Потому что…" timeout 60.0
        assert "Потому что…"
    testcase d_0667:
        description "chapters/2/script-ch2_4c.rpy:214 Потому что я переживал за Табиту."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Потому что я за тебя волновался, Табита." timeout 60.0
        assert "Потому что я за тебя волновался, Табита."
    testcase d_0668:
        description "chapters/2/script-ch2_4c.rpy:217 …Вот как."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Вот как." timeout 60.0
        assert "…Вот как."
    testcase d_0669:
        description "chapters/2/script-ch2_4c.rpy:224 …Да."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Да." timeout 60.0
        assert "…Да."
    testcase d_0670:
        description "chapters/2/script-ch2_4c.rpy:226 Когда тебя так мастерски игнорируют, это даж"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Ну и ну… Так ловко от меня отмахнулась, что даже приятно." timeout 60.0
        assert "Ну и ну… Так ловко от меня отмахнулась, что даже приятно."
    testcase d_0671:
        description "chapters/2/script-ch2_4c.rpy:229 …Почему?"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Почему?" timeout 60.0
        assert "…Почему?"
    testcase d_0672:
        description "chapters/2/script-ch2_4c.rpy:232 Ха?"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0673:
        description "chapters/2/script-ch2_4c.rpy:236 Эм… это, кажется, не моё воображение, да?"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Так… Мне ведь не послышалось?" timeout 60.0
        assert "Так… Мне ведь не послышалось?"
    testcase d_0674:
        description "chapters/2/script-ch2_4c.rpy:240 Спросишь «почему»… наверное, просто стало лю"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Почему?.. Наверное, просто хотел убедиться, что с тобой всё в порядке." timeout 60.0
        assert "Почему?.. Наверное, просто хотел убедиться, что с тобой всё в порядке."
    testcase d_0675:
        description "chapters/2/script-ch2_4c.rpy:243 …Вот как."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Вот как." timeout 60.0
        assert "…Вот как."
    testcase d_0676:
        description "chapters/2/script-ch2_4c.rpy:246 Ага."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_0677:
        description "chapters/2/script-ch2_4c.rpy:251 Эм, эм… я понятия не имею, как на это реагир"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Э-э… Ну… И что мне теперь говорить?!" timeout 60.0
        assert "Э-э… Ну… И что мне теперь говорить?!"
    testcase d_0678:
        description "chapters/2/script-ch2_4c.rpy:253 Кажется, она меня не ненавидит, но…"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Вроде я ей не так уж противен, но…" timeout 60.0
        assert "Вроде я ей не так уж противен, но…"
    testcase d_0679:
        description "chapters/2/script-ch2_4c.rpy:259 Потому что я переживал за всех, кто был в кл"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Потому что я переживал за всех, кто был в классе." timeout 60.0
        assert "Потому что я переживал за всех, кто был в классе."
    testcase d_0680:
        description "chapters/2/script-ch2_4c.rpy:262 …Все целы."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Все целы." timeout 60.0
        assert "…Все целы."
    testcase d_0681:
        description "chapters/2/script-ch2_4c.rpy:273 Уф, такую паузу я не выдерживаю."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Ух, и о чём теперь говорить?" timeout 60.0
        assert "Ух, и о чём теперь говорить?"
    testcase d_0682:
        description "chapters/2/script-ch2_4c.rpy:279 Без особой причины."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Без особой причины." timeout 60.0
        assert "Без особой причины."
    testcase d_0683:
        description "chapters/2/script-ch2_4c.rpy:282 …Вот как."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Вот как." timeout 60.0
        assert "…Вот как."
    testcase d_0684:
        description "chapters/2/script-ch2_4c.rpy:288 Н-да…"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "А-ага." timeout 60.0
        assert "А-ага."
    testcase d_0685:
        description "chapters/2/script-ch2_4c.rpy:296 …Чего?"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Чего?" timeout 60.0
        assert "…Чего?"
    testcase d_0686:
        description "chapters/2/script-ch2_4c.rpy:300 Н-нет, ничего такого… просто ничего."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Да так… Ничего особенного." timeout 60.0
        assert "Да так… Ничего особенного."
    testcase d_0687:
        description "chapters/2/script-ch2_4c.rpy:302 Не знаю почему, но, может, она не в духе. Ил"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Может, она не в духе? Или я просто мешаю ей читать?" timeout 60.0
        assert "Может, она не в духе? Или я просто мешаю ей читать?"
    testcase d_0688:
        description "chapters/2/script-ch2_4c.rpy:305 Э-это, я не помешал? Извини."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Слушай, я тебе, наверное, помешал. Извини." timeout 60.0
        assert "Слушай, я тебе, наверное, помешал. Извини."
    testcase d_0689:
        description "chapters/2/script-ch2_4c.rpy:309 …И что ты тут делаешь?"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…И что ты тут делаешь?" timeout 60.0
        assert "…И что ты тут делаешь?"
    testcase d_0690:
        description "chapters/2/script-ch2_4c.rpy:313 А? А, э-э, я патрулирую академию."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "А? Да я тут… Обхожу Академию, смотрю, всё ли в порядке." timeout 60.0
        assert "А? Да я тут… Обхожу Академию, смотрю, всё ли в порядке."
    testcase d_0691:
        description "chapters/2/script-ch2_4c.rpy:316 …Так. Удачи."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Ясно. Удачи." timeout 60.0
        assert "…Ясно. Удачи."
    testcase d_0692:
        description "chapters/2/script-ch2_4c.rpy:319 П-понятно."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "П-понятно." timeout 60.0
        assert "П-понятно."
    testcase d_0693:
        description "chapters/2/script-ch2_4c.rpy:323 Хмм. Ничего не понятно, но то, что здесь всё"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "М-да… Так я ничего и не понял. Одно ясно — здесь всё в порядке." timeout 60.0
        assert "М-да… Так я ничего и не понял. Одно ясно — здесь всё в порядке."
    testcase d_0694:
        description "chapters/2/script-ch2_4c.rpy:327 Скорее всего, та просто не заметила, а?"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "А может, девчонка просто ничего не заметила, а?" timeout 60.0
        assert "А может, девчонка просто ничего не заметила, а?"
    testcase d_0695:
        description "chapters/2/script-ch2_4c.rpy:331 …Я верю в Табиту."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Я верю Табите." timeout 60.0
        assert "…Я верю Табите."
    testcase d_0696:
        description "chapters/2/script-ch2_4c.rpy:335 Глаза у тебя метутся, напарник."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Что-то у тебя глаза бегают, напарник." timeout 60.0
        assert "Что-то у тебя глаза бегают, напарник."
    testcase d_0697:
        description "chapters/2/script-ch2_4c.rpy:346 Так, идём дальше."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Так, идём дальше." timeout 60.0
        assert "Так, идём дальше."
    testcase d_0698:
        description "chapters/2/script-ch2_4c.rpy:357 А-а!?"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Ай!" timeout 60.0
        assert "Ай!"
    testcase d_0699:
        description "chapters/2/script-ch2_4c.rpy:360 Ого!?"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Ого!?" timeout 60.0
        assert "Ого!?"
    testcase d_0700:
        description "chapters/2/script-ch2_4c.rpy:363 А, Хирага-кун."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "А, Хирага-кун." timeout 60.0
        assert "А, Хирага-кун."
    testcase d_0701:
        description "chapters/2/script-ch2_4c.rpy:368 Прости. Напугал тебя."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Прости. Напугал тебя." timeout 60.0
        assert "Прости. Напугал тебя."
    testcase d_0702:
        description "chapters/2/script-ch2_4c.rpy:371 А, нет. Дверь вдруг открылась, я просто немн"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Да нет, просто дверь так неожиданно открылась… Я и вздрогнула. Что-то случилось?" timeout 60.0
        assert "Да нет, просто дверь так неожиданно открылась… Я и вздрогнула. Что-то случилось?"
    testcase d_0703:
        description "chapters/2/script-ch2_4c.rpy:374 Да, сейчас был сильный шум, верно?"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Ты ведь слышала, как недавно грохнуло?" timeout 60.0
        assert "Ты ведь слышала, как недавно грохнуло?"
    testcase d_0704:
        description "chapters/2/script-ch2_4c.rpy:377 Да. Сильный шум, как от фейерверка."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Да. Как будто фейерверк запустили." timeout 60.0
        assert "Да. Как будто фейерверк запустили."
    testcase d_0705:
        description "chapters/2/script-ch2_4c.rpy:380 На самом деле, во дворе произошёл взрыв."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Так это во внутреннем дворе что-то взорвалось." timeout 60.0
        assert "Так это во внутреннем дворе что-то взорвалось."
    testcase d_0706:
        description "chapters/2/script-ch2_4c.rpy:383 Взрыв!?"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Взрыв?!" timeout 60.0
        assert "Взрыв?!"
    testcase d_0707:
        description "chapters/2/script-ch2_4c.rpy:386 Да. …Те, кто преследовал тебя вчера, проникл"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Да… Помнишь тех, кто вчера за тобой охотился? Они пробрались в Академию." timeout 60.0
        assert "Да… Помнишь тех, кто вчера за тобой охотился? Они пробрались в Академию."
    testcase d_0708:
        description "chapters/2/script-ch2_4c.rpy:389 Понятно… вот что это было."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Понятно… вот что это было." timeout 60.0
        assert "Понятно… вот что это было."
    testcase d_0709:
        description "chapters/2/script-ch2_4c.rpy:392 Мы их отогнали, но… они могут вернуться, так"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Пока мы их прогнали, но вдруг они вернутся? Вот я и обхожу Академию." timeout 60.0
        assert "Пока мы их прогнали, но вдруг они вернутся? Вот я и обхожу Академию."
    testcase d_0710:
        description "chapters/2/script-ch2_4c.rpy:395 А…… Да, поняла. Хирага-кун, есть ли что-то, "
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "А… Да, поняла. Хирага-кун, мне стоит чего-нибудь опасаться?.." timeout 60.0
        assert "А… Да, поняла. Хирага-кун, мне стоит чего-нибудь опасаться?.."
    testcase d_0711:
        description "chapters/2/script-ch2_4c.rpy:398 Ну-у…"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Ну-у…" timeout 60.0
        assert "Ну-у…"
    testcase d_0712:
        description "chapters/2/script-ch2_4c.rpy:404 Как бы то ни было, я рад, что ты в порядке, "
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Главное, что ты цела, Харуна." timeout 60.0
        assert "Главное, что ты цела, Харуна."
    testcase d_0713:
        description "chapters/2/script-ch2_4c.rpy:408 Э?"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0714:
        description "chapters/2/script-ch2_4c.rpy:414 Те охотились на тебя, правда? Мне показалось"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Они ведь за тобой охотились. Я всё думал, что будет, если они тебя найдут." timeout 60.0
        assert "Они ведь за тобой охотились. Я всё думал, что будет, если они тебя найдут."
    testcase d_0715:
        description "chapters/2/script-ch2_4c.rpy:417 Хирага-кун… ты обо мне переживал."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Хирага-кун… ты обо мне переживал." timeout 60.0
        assert "Хирага-кун… ты обо мне переживал."
    testcase d_0716:
        description "chapters/2/script-ch2_4c.rpy:420 Конечно. Это же очевидно, верно?"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "А как же! Как тут не волноваться?" timeout 60.0
        assert "А как же! Как тут не волноваться?"
    testcase d_0717:
        description "chapters/2/script-ch2_4c.rpy:423 …Спасибо."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "…Спасибо." timeout 60.0
        assert "…Спасибо."
    testcase d_0718:
        description "chapters/2/script-ch2_4c.rpy:430 Только не попадайся другим на глаза."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Только не попадайся другим на глаза." timeout 60.0
        assert "Только не попадайся другим на глаза."
    testcase d_0719:
        description "chapters/2/script-ch2_4c.rpy:433 Да, я буду осторожна. Сиеста-сан тоже предуп"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Да, буду осторожна. Сиеста-сан тоже меня предупредила, чтобы я никому в Академии на глаза не попадалась." timeout 60.0
        assert "Да, буду осторожна. Сиеста-сан тоже меня предупредила, чтобы я никому в Академии на глаза не попадалась."
    testcase d_0720:
        description "chapters/2/script-ch2_4c.rpy:436 Это хорошо, но… все здесь используют магию, "
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Это хорошо, но… все здесь используют магию, так что нельзя судить по внешности." timeout 60.0
        assert "Это хорошо, но… все здесь используют магию, так что нельзя судить по внешности."
    testcase d_0721:
        description "chapters/2/script-ch2_4c.rpy:440 Да… я буду осторожна."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Да… я буду осторожна." timeout 60.0
        assert "Да… я буду осторожна."
    testcase d_0722:
        description "chapters/2/script-ch2_4c.rpy:447 Просто сиди тихо, ладно?"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Просто сиди тихо, ладно?" timeout 60.0
        assert "Просто сиди тихо, ладно?"
    testcase d_0723:
        description "chapters/2/script-ch2_4c.rpy:450 Да. Я, как мне сказали, не собираюсь выходит"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "А, да. Мне ведь велели оставаться здесь. Я и не собиралась выходить." timeout 60.0
        assert "А, да. Мне ведь велели оставаться здесь. Я и не собиралась выходить."
    testcase d_0724:
        description "chapters/2/script-ch2_4c.rpy:453 Хорошо, тогда всё будет хорошо."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Ну, тогда всё в порядке." timeout 60.0
        assert "Ну, тогда всё в порядке."
    testcase d_0725:
        description "chapters/2/script-ch2_4c.rpy:456 Просто… девушки вокруг меня в основном рвутс"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Просто большинство моих знакомых девчонок сперва что-нибудь сделают, а потом уже думают. Вот я и забеспокоился." timeout 60.0
        assert "Просто большинство моих знакомых девчонок сперва что-нибудь сделают, а потом уже думают. Вот я и забеспокоился."
    testcase d_0726:
        description "chapters/2/script-ch2_4c.rpy:459 Хирага-кун… ты действительно встречаешься со"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Хирага-кун… Ты что, встречаешься сразу со столькими девушками?" timeout 60.0
        assert "Хирага-кун… Ты что, встречаешься сразу со столькими девушками?"
    testcase d_0727:
        description "chapters/2/script-ch2_4c.rpy:464 Н-нет… я ни с кем не встречаюсь. Впрочем, Лу"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Н-нет… Ни с кем я не встречаюсь! Вот взять хоть Луизу. Я для неё вообще-то просто фамильяр." timeout 60.0
        assert "Н-нет… Ни с кем я не встречаюсь! Вот взять хоть Луизу. Я для неё вообще-то просто фамильяр."
    testcase d_0728:
        description "chapters/2/script-ch2_4c.rpy:467 Но… вроде ты ладишь со всеми девушками…"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Но… Ты ведь со многими девушками так близок…" timeout 60.0
        assert "Но… Ты ведь со многими девушками так близок…"
    testcase d_0729:
        description "chapters/2/script-ch2_4c.rpy:470 П-правда…? Ха-ха-ха-ха."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "П-правда…? Ха-ха-ха-ха." timeout 60.0
        assert "П-правда…? Ха-ха-ха-ха."
    testcase d_0730:
        description "chapters/2/script-ch2_4c.rpy:473 Хм…"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Хм…" timeout 60.0
        assert "Хм…"
    testcase d_0731:
        description "chapters/2/script-ch2_4c.rpy:477 В общем, не выходи из этой комнаты. Если кто"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "В общем, не выходи из этой комнаты. Если кто-то незнакомый окликнет — не отвечай." timeout 60.0
        assert "В общем, не выходи из этой комнаты. Если кто-то незнакомый окликнет — не отвечай."
    testcase d_0732:
        description "chapters/2/script-ch2_4c.rpy:480 Да, поняла."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Да, поняла." timeout 60.0
        assert "Да, поняла."
    testcase d_0733:
        description "chapters/2/script-ch2_4c.rpy:483 Ладно, я пойду, патрулирую остальное."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Ладно, пойду посмотрю, что там в других местах." timeout 60.0
        assert "Ладно, пойду посмотрю, что там в других местах."
    testcase d_0734:
        description "chapters/2/script-ch2_4c.rpy:486 Ты тоже берегись, Хирага-кун."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Ты тоже будь осторожен, Хирага-кун." timeout 60.0
        assert "Ты тоже будь осторожен, Хирага-кун."
    testcase d_0735:
        description "chapters/2/script-ch2_4c.rpy:489 Ага."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_0736:
        description "chapters/2/script-ch2_5.rpy:16 Луиза… Что вообще случилось?"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "Луиза… Что вообще случилось?" timeout 60.0
        assert "Луиза… Что вообще случилось?"
    testcase d_0737:
        description "chapters/2/script-ch2_5.rpy:27 Э-ээ… Кажется, я что-то натворил?"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "Э-ээ… Кажется, я что-то натворил?" timeout 60.0
        assert "Э-ээ… Кажется, я что-то натворил?"
    testcase d_0738:
        description "chapters/2/script-ch2_5.rpy:31 Я пойду."
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "Я схожу." timeout 60.0
        assert "Я схожу."
    testcase d_0739:
        description "chapters/2/script-ch2_5.rpy:35 Пойти…?"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "Куда?.." timeout 60.0
        assert "Куда?.."
    testcase d_0740:
        description "chapters/2/script-ch2_5.rpy:38 Чтобы разыскать мадемуазель Вальер… Наверное"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "Поищу мадемуазель Вальер… Думаю, Сайто-сан, сейчас лучше мне с ней поговорить, а не вам." timeout 60.0
        assert "Поищу мадемуазель Вальер… Думаю, Сайто-сан, сейчас лучше мне с ней поговорить, а не вам."
    testcase d_0741:
        description "chapters/2/script-ch2_5.rpy:41 Я её найду и приведу. Подождите здесь, Сайто"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "Я её найду и приведу. Подождите здесь, Сайто-сан." timeout 60.0
        assert "Я её найду и приведу. Подождите здесь, Сайто-сан."
    testcase d_0742:
        description "chapters/2/script-ch2_5.rpy:45 А, Сиеста…"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "А, Сиеста…" timeout 60.0
        assert "А, Сиеста…"
    testcase d_0743:
        description "chapters/2/script-ch2_5.rpy:51 Что ж, тогда и мне, наверное, стоит отправит"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "Может, и мне пойти поискать Луизу?.. Сиеста, конечно, велела ждать здесь, но сдаётся мне, это всё из-за меня…" timeout 60.0
        assert "Может, и мне пойти поискать Луизу?.. Сиеста, конечно, велела ждать здесь, но сдаётся мне, это всё из-за меня…"
    testcase d_0744:
        description "chapters/2/script-ch2_5.rpy:55 Подожди!"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "Подожди!" timeout 60.0
        assert "Подожди!"
    testcase d_0745:
        description "chapters/2/script-ch2_5.rpy:58 Харуна?"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "Харуна?" timeout 60.0
        assert "Харуна?"
    testcase d_0746:
        description "chapters/2/script-ch2_5.rpy:61 Не уходи, Хирага-кун. Не оставляй меня одну…"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "Не уходи, Хирага-кун. Не оставляй меня одну…" timeout 60.0
        assert "Не уходи, Хирага-кун. Не оставляй меня одну…"
    testcase d_0747:
        description "chapters/2/script-ch2_5.rpy:64 Харуна…"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "Харуна…" timeout 60.0
        assert "Харуна…"
    testcase d_0748:
        description "chapters/2/script-ch2_5.rpy:75 Ты собираешься меня оставить…? Опять одна…"
        $ qa_reset_state()
        run Jump("ch2_5_chase")
        advance until "Ты меня бросишь?.. И я опять останусь одна…" timeout 60.0
        assert "Ты меня бросишь?.. И я опять останусь одна…"
    testcase d_0749:
        description "chapters/2/script-ch2_5.rpy:80 Харуна…"
        $ qa_reset_state()
        run Jump("ch2_5_chase")
        advance until "Харуна…" timeout 60.0
        assert "Харуна…"
    testcase d_0750:
        description "chapters/2/script-ch2_5.rpy:82 Переживаю за Луизу. Она точно что-то не так "
        $ qa_reset_state()
        run Jump("ch2_5_chase")
        advance until "Переживаю за Луизу. Она точно что-то не так поняла, надулась и взорвалась." timeout 60.0
        assert "Переживаю за Луизу. Она точно что-то не так поняла, надулась и взорвалась."
    testcase d_0751:
        description "chapters/2/script-ch2_5.rpy:85 Но ведь нельзя оставить Харуну сейчас совсем"
        $ qa_reset_state()
        run Jump("ch2_5_chase")
        advance until "Но ведь нельзя оставить Харуну сейчас совсем одну…" timeout 60.0
        assert "Но ведь нельзя оставить Харуну сейчас совсем одну…"
    testcase d_0752:
        description "chapters/2/script-ch2_5.rpy:92 Хирага-кун, ты же не пойдёшь? Ты больше нику"
        $ qa_reset_state()
        run Jump("ch2_5_stay")
        advance until "Хирага-кун, ты же не пойдёшь? Ты больше никуда не пропадёшь?" timeout 60.0
        assert "Хирага-кун, ты же не пойдёшь? Ты больше никуда не пропадёшь?"
    testcase d_0753:
        description "chapters/2/script-ch2_5.rpy:95 Я же говорю — не пропаду. Не волнуйся, успок"
        $ qa_reset_state()
        run Jump("ch2_5_stay")
        advance until "Я же говорю — не пропаду. Не волнуйся, успокойся." timeout 60.0
        assert "Я же говорю — не пропаду. Не волнуйся, успокойся."
    testcase d_0754:
        description "chapters/2/script-ch2_5.rpy:100 Как хорошо…"
        $ qa_reset_state()
        run Jump("ch2_5_stay")
        advance until "Как хорошо…" timeout 60.0
        assert "Как хорошо…"
    testcase d_0755:
        description "chapters/2/script-ch2_5.rpy:105 С тех пор как я попал в этот мир, у меня не "
        $ qa_reset_state()
        run Jump("ch2_5_stay")
        advance until "Ведь когда Харуна попала в этот мир, она тут никого не знала. И помочь ей было некому." timeout 60.0
        assert "Ведь когда Харуна попала в этот мир, она тут никого не знала. И помочь ей было некому."
    testcase d_0756:
        description "chapters/2/script-ch2_5.rpy:107 Значит, очень важно, чтобы рядом был я — уже"
        $ qa_reset_state()
        run Jump("ch2_5_stay")
        advance until "Вот почему ей так важно, чтобы рядом был хоть кто-то знакомый. То есть я." timeout 60.0
        assert "Вот почему ей так важно, чтобы рядом был хоть кто-то знакомый. То есть я."
    testcase d_0757:
        description "chapters/2/script-ch2_5.rpy:116 Ладно. Я никуда не денусь. Лучше быстрее дое"
        $ qa_reset_state()
        run Jump("ch2_5_dinner")
        advance until "Ладно, никуда я не уйду. Давай лучше доедим ужин." timeout 60.0
        assert "Ладно, никуда я не уйду. Давай лучше доедим ужин."
    testcase d_0758:
        description "chapters/2/script-ch2_5.rpy:119 А, да. Верно…"
        $ qa_reset_state()
        run Jump("ch2_5_dinner")
        advance until "А, да. Верно…" timeout 60.0
        assert "А, да. Верно…"
    testcase d_0759:
        description "chapters/2/script-ch2_5.rpy:121 Луизу пока оставлю Сиесте — наверное, она сп"
        $ qa_reset_state()
        run Jump("ch2_5_dinner")
        advance until "Пусть пока Сиеста разберётся с Луизой. Думаю, всё обойдётся." timeout 60.0
        assert "Пусть пока Сиеста разберётся с Луизой. Думаю, всё обойдётся."
    testcase d_0760:
        description "chapters/2/script-ch2_5.rpy:124 Хирага-кун, что такое?"
        $ qa_reset_state()
        run Jump("ch2_5_dinner")
        advance until "Хирага-кун, что такое?" timeout 60.0
        assert "Хирага-кун, что такое?"
    testcase d_0761:
        description "chapters/2/script-ch2_5.rpy:127 А? Да ничего."
        $ qa_reset_state()
        run Jump("ch2_5_dinner")
        advance until "А? Да ничего." timeout 60.0
        assert "А? Да ничего."
    testcase d_0762:
        description "chapters/2/script-ch2_5.rpy:136 …О чём я только думаю? Сама не понимаю."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "…О чём я только думаю? Сама не понимаю." timeout 60.0
        assert "…О чём я только думаю? Сама не понимаю."
    testcase d_0763:
        description "chapters/2/script-ch2_5.rpy:139 Сайто ведь ничего и не сделал… а я всё равно"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Сайто ведь ни в чём не виноват… А я ему такого наговорила. Какая же я дрянь…" timeout 60.0
        assert "Сайто ведь ни в чём не виноват… А я ему такого наговорила. Какая же я дрянь…"
    testcase d_0764:
        description "chapters/2/script-ch2_5.rpy:143 И всё же тон этой Харуны меня раздражал."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "И всё-таки как же меня злит этот тон Харуны!" timeout 60.0
        assert "И всё-таки как же меня злит этот тон Харуны!"
    testcase d_0765:
        description "chapters/2/script-ch2_5.rpy:146 Раз она из того же мира, что и Сайто, значит"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Раз она из того же мира, что и Сайто, значит, она простолюдинка." timeout 60.0
        assert "Раз она из того же мира, что и Сайто, значит, она простолюдинка."
    testcase d_0766:
        description "chapters/2/script-ch2_5.rpy:149 Я не могла простить, что простолюдинка так с"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Я же не могла позволить простолюдинке так со мной разговаривать…" timeout 60.0
        assert "Я же не могла позволить простолюдинке так со мной разговаривать…"
    testcase d_0767:
        description "chapters/2/script-ch2_5.rpy:153 Но ведь из-за этого не стоит так позориться…"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Но зачем было так позориться?.. Как я им теперь в глаза посмотрю?.." timeout 60.0
        assert "Но зачем было так позориться?.. Как я им теперь в глаза посмотрю?.."
    testcase d_0768:
        description "chapters/2/script-ch2_5.rpy:164 Мадемуазель Вальер. Вот вы где. Я вас искала"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Вот вы где, мадемуазель Вальер! А я вас ищу." timeout 60.0
        assert "Вот вы где, мадемуазель Вальер! А я вас ищу."
    testcase d_0769:
        description "chapters/2/script-ch2_5.rpy:168 Сиеста… Ч-чего тебе нужно, простолюдинка?"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Сиеста… Ч-чего тебе нужно, простолюдинка?" timeout 60.0
        assert "Сиеста… Ч-чего тебе нужно, простолюдинка?"
    testcase d_0770:
        description "chapters/2/script-ch2_5.rpy:171 Я оставила Сайто-сан в комнате. Здесь только"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Я попросила Сайто-сана остаться в комнате. Здесь только мы с вами, мадемуазель Вальер. Никто нас не услышит." timeout 60.0
        assert "Я попросила Сайто-сана остаться в комнате. Здесь только мы с вами, мадемуазель Вальер. Никто нас не услышит."
    testcase d_0771:
        description "chapters/2/script-ch2_5.rpy:175 Э…?"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Э…?" timeout 60.0
        assert "Э…?"
    testcase d_0772:
        description "chapters/2/script-ch2_5.rpy:178 Мадемуазель Вальер. Я хорошо понимаю ваши чу"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Я прекрасно понимаю, что вы чувствуете, мадемуазель Вальер." timeout 60.0
        assert "Я прекрасно понимаю, что вы чувствуете, мадемуазель Вальер."
    testcase d_0773:
        description "chapters/2/script-ch2_5.rpy:182 О-о чём ты?"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "О-о чём ты?" timeout 60.0
        assert "О-о чём ты?"
    testcase d_0774:
        description "chapters/2/script-ch2_5.rpy:186 Сейчас Сайто-сан, с тех пор как появилась Ха"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "С тех пор как появилась Харуна-сан, Сайто-сан только о ней и думает…" timeout 60.0
        assert "С тех пор как появилась Харуна-сан, Сайто-сан только о ней и думает…"
    testcase d_0775:
        description "chapters/2/script-ch2_5.rpy:190 Нет, это, быть может, преувеличение, но сейч"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Нет, пожалуй, я преувеличиваю. Но сейчас для него на первом месте Харуна-сан." timeout 60.0
        assert "Нет, пожалуй, я преувеличиваю. Но сейчас для него на первом месте Харуна-сан."
    testcase d_0776:
        description "chapters/2/script-ch2_5.rpy:194 Разумеется, я понимаю, что это просто доброт"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Я, конечно, понимаю, что Сайто-сан просто по природе своей очень добрый." timeout 60.0
        assert "Я, конечно, понимаю, что Сайто-сан просто по природе своей очень добрый."
    testcase d_0777:
        description "chapters/2/script-ch2_5.rpy:202 Как ни посмотри, у Харуны определённо есть ч"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "По-моему, тут и сомневаться нечего. Харуна-сан к Сайто-сану явно неравнодушна." timeout 60.0
        assert "По-моему, тут и сомневаться нечего. Харуна-сан к Сайто-сану явно неравнодушна."
    testcase d_0778:
        description "chapters/2/script-ch2_5.rpy:205 Если так пойдёт, Харуна заберёт у нас Сайто-"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Так Харуна-сан у нас Сайто-сана уведёт. Но если бы только в этом было дело…" timeout 60.0
        assert "Так Харуна-сан у нас Сайто-сана уведёт. Но если бы только в этом было дело…"
    testcase d_0779:
        description "chapters/2/script-ch2_5.rpy:209 В худшем случае он может уйти из академии вм"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "А что, если он вместе с Харуной-сан уйдёт из Академии искать дорогу в свой мир? Вот чего я больше всего боюсь." timeout 60.0
        assert "А что, если он вместе с Харуной-сан уйдёт из Академии искать дорогу в свой мир? Вот чего я больше всего боюсь."
    testcase d_0780:
        description "chapters/2/script-ch2_5.rpy:213 Мадемуазель Вальер, говорю прямо: не объедин"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Мадемуазель Вальер, скажу прямо. Может, нам с вами на время объединиться?" timeout 60.0
        assert "Мадемуазель Вальер, скажу прямо. Может, нам с вами на время объединиться?"
    testcase d_0781:
        description "chapters/2/script-ch2_5.rpy:217 Твои доводы я поняла. Но чтобы простолюдинка"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Я тебя поняла. Но с каких это пор простолюдинка указывает мне, что делать?" timeout 60.0
        assert "Я тебя поняла. Но с каких это пор простолюдинка указывает мне, что делать?"
    testcase d_0782:
        description "chapters/2/script-ch2_5.rpy:221 Мадемуазель Вальер. Я не собираюсь вмешивать"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Мадемуазель Вальер, я не смею оспаривать ваши принципы. Но боюсь, всё куда серьёзнее, чем вам кажется." timeout 60.0
        assert "Мадемуазель Вальер, я не смею оспаривать ваши принципы. Но боюсь, всё куда серьёзнее, чем вам кажется."
    testcase d_0783:
        description "chapters/2/script-ch2_5.rpy:228 Харуна из того же мира, что и Сайто-сан."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Харуна-сан родом из того же мира, что и Сайто-сан." timeout 60.0
        assert "Харуна-сан родом из того же мира, что и Сайто-сан."
    testcase d_0784:
        description "chapters/2/script-ch2_5.rpy:231 Э-это так, но…"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Э-это так, но…" timeout 60.0
        assert "Э-это так, но…"
    testcase d_0785:
        description "chapters/2/script-ch2_5.rpy:234 Сайто-сан и словом не обмолвится, но, должно"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Сайто-сан об этом молчит, но я уверена, что он до сих пор скучает по дому." timeout 60.0
        assert "Сайто-сан об этом молчит, но я уверена, что он до сих пор скучает по дому."
    testcase d_0786:
        description "chapters/2/script-ch2_5.rpy:237 А для такого Сайто-сан Харуна и есть родина."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "А Харуна-сан для Сайто-сана — частичка родного дома." timeout 60.0
        assert "А Харуна-сан для Сайто-сана — частичка родного дома."
    testcase d_0787:
        description "chapters/2/script-ch2_5.rpy:240 Наверняка Сайто-сан испытывает к Харуне особ"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Уверена, у Сайто-сана к Харуне-сан особые чувства." timeout 60.0
        assert "Уверена, у Сайто-сана к Харуне-сан особые чувства."
    testcase d_0788:
        description "chapters/2/script-ch2_5.rpy:244 Мало того — Харуна тоже чувствует в Сайто-са"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Хуже того, Харуне-сан Сайто-сан тоже напоминает о доме. И она пытается этим воспользоваться." timeout 60.0
        assert "Хуже того, Харуне-сан Сайто-сан тоже напоминает о доме. И она пытается этим воспользоваться."
    testcase d_0789:
        description "chapters/2/script-ch2_5.rpy:248 В-воспользоваться?!"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "В-воспользоваться?!" timeout 60.0
        assert "В-воспользоваться?!"
    testcase d_0790:
        description "chapters/2/script-ch2_5.rpy:252 К примеру, болезнь Харуны. К ночи она уже, д"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Возьмём хотя бы болезнь Харуны-сан. К вечеру она уже должна была поправиться." timeout 60.0
        assert "Возьмём хотя бы болезнь Харуны-сан. К вечеру она уже должна была поправиться."
    testcase d_0791:
        description "chapters/2/script-ch2_5.rpy:256 Честно?"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0792:
        description "chapters/2/script-ch2_5.rpy:259 Да, правда. Утром ей и впрямь было плохо — э"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Да. Утром ей, по-моему, и правда было очень плохо." timeout 60.0
        assert "Да. Утром ей, по-моему, и правда было очень плохо."
    testcase d_0793:
        description "chapters/2/script-ch2_5.rpy:262 Но я наблюдала за ней. Настолько тяжело, что"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Но я за ней наблюдала. А вот насчёт того, что она даже с постели встать не может, она точно врёт." timeout 60.0
        assert "Но я за ней наблюдала. А вот насчёт того, что она даже с постели встать не может, она точно врёт."
    testcase d_0794:
        description "chapters/2/script-ch2_5.rpy:266 …Тогда что получается? Что она притворяется "
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "…Хочешь сказать, она притворяется больной и пользуется добротой Сайто?" timeout 60.0
        assert "…Хочешь сказать, она притворяется больной и пользуется добротой Сайто?"
    testcase d_0795:
        description "chapters/2/script-ch2_5.rpy:269 Именно. Сайто-сан — честный, добрый и легков"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Именно. Сайто-сан такой честный, добрый и доверчивый, что ничего не замечает." timeout 60.0
        assert "Именно. Сайто-сан такой честный, добрый и доверчивый, что ничего не замечает."
    testcase d_0796:
        description "chapters/2/script-ch2_5.rpy:273 Какая-то колкая вышла формулировка…"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "А ведь это ты его сейчас поддела…" timeout 60.0
        assert "А ведь это ты его сейчас поддела…"
    testcase d_0797:
        description "chapters/2/script-ch2_5.rpy:276 Харуна пользовалась притворной болезнью, что"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Харуна-сан притворяется больной, чтобы Сайто-сан всё время проводил с ней одной." timeout 60.0
        assert "Харуна-сан притворяется больной, чтобы Сайто-сан всё время проводил с ней одной."
    testcase d_0798:
        description "chapters/2/script-ch2_5.rpy:279 Должно быть, она увидела наши отношения с Са"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Думаю, она заметила, как мы с вами относимся к Сайто-сану, и решила бросить нам вызов." timeout 60.0
        assert "Думаю, она заметила, как мы с вами относимся к Сайто-сану, и решила бросить нам вызов."
    testcase d_0799:
        description "chapters/2/script-ch2_5.rpy:282 Если оставить как есть — Харуна добьётся сво"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Если мы ничего не предпримем, Харуна-сан добьётся своего." timeout 60.0
        assert "Если мы ничего не предпримем, Харуна-сан добьётся своего."
    testcase d_0800:
        description "chapters/2/script-ch2_5.rpy:286 Ф-фуфу… Как она могла думать, что такое в мо"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Ха… И она думала, я позволю ей такое в собственной комнате?.." timeout 60.0
        assert "Ха… И она думала, я позволю ей такое в собственной комнате?.."
    testcase d_0801:
        description "chapters/2/script-ch2_5.rpy:290 Слишком уж она меня недооценивает."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Она что, совсем за дуру меня держит?" timeout 60.0
        assert "Она что, совсем за дуру меня держит?"
    testcase d_0802:
        description "chapters/2/script-ch2_5.rpy:295 Хорошо. Договоримся о перемирии — только пок"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Ладно. Объявим перемирие. Но только пока не поставим эту дрянь на место." timeout 60.0
        assert "Ладно. Объявим перемирие. Но только пока не поставим эту дрянь на место."
    testcase d_0803:
        description "chapters/2/script-ch2_5.rpy:298 Значит, союз состоялся."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Значит, мы союзницы." timeout 60.0
        assert "Значит, мы союзницы."
    testcase d_0804:
        description "chapters/2/script-ch2_5.rpy:301 Как всегда — занимаетесь чем-то забавным."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Смотрю, вы опять затеяли что-то интересное." timeout 60.0
        assert "Смотрю, вы опять затеяли что-то интересное."
    testcase d_0805:
        description "chapters/2/script-ch2_5.rpy:305 Кирхе! Почему ты здесь!?"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Кирхе! Ты-то что здесь делаешь?!" timeout 60.0
        assert "Кирхе! Ты-то что здесь делаешь?!"
    testcase d_0806:
        description "chapters/2/script-ch2_5.rpy:308 Ой, я тут не одна."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Ой, я тут не одна." timeout 60.0
        assert "Ой, я тут не одна."
    testcase d_0807:
        description "chapters/2/script-ch2_5.rpy:312 …Просто случайно заглянула."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "…Просто случайно заглянула." timeout 60.0
        assert "…Просто случайно заглянула."
    testcase d_0808:
        description "chapters/2/script-ch2_5.rpy:316 Т-Табита!"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Т-Табита!" timeout 60.0
        assert "Т-Табита!"
    testcase d_0809:
        description "chapters/2/script-ch2_5.rpy:320 Правда, я просто мимо проходила. Но раз тут "
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Правда, я просто мимо проходила. Но раз тут замешан Дорогой, я дослушала до конца." timeout 60.0
        assert "Правда, я просто мимо проходила. Но раз тут замешан Дорогой, я дослушала до конца."
    testcase d_0810:
        description "chapters/2/script-ch2_5.rpy:323 О-ох, ты не хочешь сказать…"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Т-ты же не собираешься…" timeout 60.0
        assert "Т-ты же не собираешься…"
    testcase d_0811:
        description "chapters/2/script-ch2_5.rpy:327 Не путай. Я же говорю — буду помогать."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Ты не так поняла. Я же хочу вам помочь." timeout 60.0
        assert "Ты не так поняла. Я же хочу вам помочь."
    testcase d_0812:
        description "chapters/2/script-ch2_5.rpy:331 Мадемуазель Цербст?"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Мадемуазель Цербст?" timeout 60.0
        assert "Мадемуазель Цербст?"
    testcase d_0813:
        description "chapters/2/script-ch2_5.rpy:334 Я не буду вам мешать. И, разумеется, промолч"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Мешать вам я не стану. И, конечно, ни слова ни Дорогому, ни Харуне." timeout 60.0
        assert "Мешать вам я не стану. И, конечно, ни слова ни Дорогому, ни Харуне."
    testcase d_0814:
        description "chapters/2/script-ch2_5.rpy:338 Но за это я буду наблюдать. Как вам такое?"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Только взамен дайте мне посмотреть, как у вас всё пройдёт. По рукам?" timeout 60.0
        assert "Только взамен дайте мне посмотреть, как у вас всё пройдёт. По рукам?"
    testcase d_0815:
        description "chapters/2/script-ch2_5.rpy:342 Сильно сомневаюсь, насколько ты меня защитиш"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Сильно сомневаюсь, что ты сдержишь слово… Ладно, по рукам." timeout 60.0
        assert "Сильно сомневаюсь, что ты сдержишь слово… Ладно, по рукам."
    testcase d_0816:
        description "chapters/2/script-ch2_5.rpy:345 Ну что ж, постарайся и за меня. Спокойной но"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Ну, постарайтесь там и ради меня тоже. Спокойной ночи!" timeout 60.0
        assert "Ну, постарайтесь там и ради меня тоже. Спокойной ночи!"
    testcase d_0817:
        description "chapters/2/script-ch2_5.rpy:349 …Спокойной ночи."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "…Спокойной ночи." timeout 60.0
        assert "…Спокойной ночи."
    testcase d_0818:
        description "chapters/2/script-ch2_5.rpy:354 Стратегическое совещание — попозже. Не дам я"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "План обсудим потом. Хватит уже Харуне вести себя так, будто она тут хозяйка." timeout 60.0
        assert "План обсудим потом. Хватит уже Харуне вести себя так, будто она тут хозяйка."
    testcase d_0819:
        description "chapters/2/script-ch2_5.rpy:357 Да, мадемуазель Вальер! И ради Сайто-сан тож"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Да, мадемуазель Вальер! И ради Сайто-сана тоже!" timeout 60.0
        assert "Да, мадемуазель Вальер! И ради Сайто-сана тоже!"
    testcase d_0820:
        description "chapters/2/script-ch2_5.rpy:360 С-Сайто вообще неважен! Он совсем не думает "
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Д-да плевать мне на Сайто! Он о своей хозяйке и не вспоминает. Очень он мне нужен, этот глупый фамильяр…" timeout 60.0
        assert "Д-да плевать мне на Сайто! Он о своей хозяйке и не вспоминает. Очень он мне нужен, этот глупый фамильяр…"
    testcase d_0821:
        description "chapters/2/script-ch2_5.rpy:363 Д-да…"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Д-да…" timeout 60.0
        assert "Д-да…"
    testcase d_0822:
        description "chapters/2/script-ch2_5.rpy:372 Спасибо за ужин."
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Спасибо за ужин." timeout 60.0
        assert "Спасибо за ужин."
    testcase d_0823:
        description "chapters/2/script-ch2_5.rpy:375 Я унесу посуду. Харуна, отдыхай."
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Я унесу посуду. Харуна, отдыхай." timeout 60.0
        assert "Я унесу посуду. Харуна, отдыхай."
    testcase d_0824:
        description "chapters/2/script-ch2_5.rpy:378 А, да. Спасибо, Хирага-кун."
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "А, да. Спасибо, Хирага-кун." timeout 60.0
        assert "А, да. Спасибо, Хирага-кун."
    testcase d_0825:
        description "chapters/2/script-ch2_5.rpy:381 Да ерунда."
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Да ерунда." timeout 60.0
        assert "Да ерунда."
    testcase d_0826:
        description "chapters/2/script-ch2_5.rpy:383 И всё же они вдвоём не возвращаются…"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "И где они обе так долго ходят?.." timeout 60.0
        assert "И где они обе так долго ходят?.."
    testcase d_0827:
        description "chapters/2/script-ch2_5.rpy:385 Может, Сиеста так и не нашла Луизу?"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Может, Сиеста так и не нашла Луизу?" timeout 60.0
        assert "Может, Сиеста так и не нашла Луизу?"
    testcase d_0828:
        description "chapters/2/script-ch2_5.rpy:387 Или Луиза на редкость упрямая… Может, она уж"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "А может, дело в Луизе? Она ведь порой из-за такой ерунды упрётся… Небось и сама уже хочет вернуться, да гордость не позволяет." timeout 60.0
        assert "А может, дело в Луизе? Она ведь порой из-за такой ерунды упрётся… Небось и сама уже хочет вернуться, да гордость не позволяет."
    testcase d_0829:
        description "chapters/2/script-ch2_5.rpy:390 Хирага-кун, что такое? Ты отвлёкся."
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Хирага-кун, ты чего задумался?" timeout 60.0
        assert "Хирага-кун, ты чего задумался?"
    testcase d_0830:
        description "chapters/2/script-ch2_5.rpy:393 …Ничего не поделаешь."
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "…Ничего не поделаешь." timeout 60.0
        assert "…Ничего не поделаешь."
    testcase d_0831:
        description "chapters/2/script-ch2_5.rpy:396 Хирага-кун?"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Хирага-кун?" timeout 60.0
        assert "Хирага-кун?"
    testcase d_0832:
        description "chapters/2/script-ch2_5.rpy:399 Прости. Я ненадолго выйду."
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Прости. Я ненадолго выйду." timeout 60.0
        assert "Прости. Я ненадолго выйду."
    testcase d_0833:
        description "chapters/2/script-ch2_5.rpy:402 Куда ты пойдёшь?"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Куда ты пойдёшь?" timeout 60.0
        assert "Куда ты пойдёшь?"
    testcase d_0834:
        description "chapters/2/script-ch2_5.rpy:405 Разыскать Луизу."
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Пойду поищу Луизу." timeout 60.0
        assert "Пойду поищу Луизу."
    testcase d_0835:
        description "chapters/2/script-ch2_5.rpy:408 Даже если ты и не пойдёшь, Хирага-кун — Луиз"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "А тебе обязательно идти, Хирага-кун? Луиза-сан ведь и так скоро вернётся. За ней, кажется, уже Сиеста-сан пошла." timeout 60.0
        assert "А тебе обязательно идти, Хирага-кун? Луиза-сан ведь и так скоро вернётся. За ней, кажется, уже Сиеста-сан пошла."
    testcase d_0836:
        description "chapters/2/script-ch2_5.rpy:411 Нет, не вернётся. Моя госпожа — упрямица."
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Как бы не так. Ты мою хозяйку не знаешь, она та ещё упрямица." timeout 60.0
        assert "Как бы не так. Ты мою хозяйку не знаешь, она та ещё упрямица."
    testcase d_0837:
        description "chapters/2/script-ch2_5.rpy:414 Если я сам не пойду ей навстречу, она не смо"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Пока сам за ней не схожу, ни за что не вернётся. Вот ведь морока с ней!" timeout 60.0
        assert "Пока сам за ней не схожу, ни за что не вернётся. Вот ведь морока с ней!"
    testcase d_0838:
        description "chapters/2/script-ch2_5.rpy:417 Я скоро вернусь, всё будет хорошо. Ну, отдых"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Я скоро вернусь, всё будет хорошо. Ну, отдыхай." timeout 60.0
        assert "Я скоро вернусь, всё будет хорошо. Ну, отдыхай."
    testcase d_0839:
        description "chapters/2/script-ch2_5.rpy:423 …Ох. Почему Хирага-кун так добр ко всем?"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "…Ох. Почему Хирага-кун так добр ко всем?" timeout 60.0
        assert "…Ох. Почему Хирага-кун так добр ко всем?"
    testcase d_0840:
        description "chapters/2/script-ch2_5.rpy:427 Ну что ж. Хоть я и наговорил, а куда это Луи"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Так… Сказать-то я сказал, а где теперь искать Луизу?" timeout 60.0
        assert "Так… Сказать-то я сказал, а где теперь искать Луизу?"
    testcase d_0841:
        description "chapters/2/script-ch2_5b.rpy:13 А…"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "А…" timeout 60.0
        assert "А…"
    testcase d_0842:
        description "chapters/2/script-ch2_5b.rpy:20 Ты вернулся?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Ты вернулся?" timeout 60.0
        assert "Ты вернулся?"
    testcase d_0843:
        description "chapters/2/script-ch2_5b.rpy:23 А, нет. Луиза ещё не возвращалась?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Да я только спросить. Луиза не возвращалась?" timeout 60.0
        assert "Да я только спросить. Луиза не возвращалась?"
    testcase d_0844:
        description "chapters/2/script-ch2_5b.rpy:28 …Ещё нет."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "…Ещё нет." timeout 60.0
        assert "…Ещё нет."
    testcase d_0845:
        description "chapters/2/script-ch2_5b.rpy:31 А-а…"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "А-а…" timeout 60.0
        assert "А-а…"
    testcase d_0846:
        description "chapters/2/script-ch2_5b.rpy:33 А куда это ушла?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "И куда же она запропастилась?" timeout 60.0
        assert "И куда же она запропастилась?"
    testcase d_0847:
        description "chapters/2/script-ch2_5b.rpy:39 Слушай, Харуна…"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Слушай, Харуна…" timeout 60.0
        assert "Слушай, Харуна…"
    testcase d_0848:
        description "chapters/2/script-ch2_5b.rpy:44 Что это с ней? Совсем не в духе."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Что это с ней? Совсем не в духе." timeout 60.0
        assert "Что это с ней? Совсем не в духе."
    testcase d_0849:
        description "chapters/2/script-ch2_5b.rpy:50 Я что-то не так сказал?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Я что-то не так сказал?" timeout 60.0
        assert "Я что-то не так сказал?"
    testcase d_0850:
        description "chapters/2/script-ch2_5b.rpy:53 …Да нет, ничего такого не сказал."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "…Да нет, ничего такого не сказал." timeout 60.0
        assert "…Да нет, ничего такого не сказал."
    testcase d_0851:
        description "chapters/2/script-ch2_5b.rpy:59 Д-да? Ну, тогда ладно."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Д-да? Ну, тогда ладно." timeout 60.0
        assert "Д-да? Ну, тогда ладно."
    testcase d_0852:
        description "chapters/2/script-ch2_5b.rpy:61 Тогда почему она вообще такая кислая?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Тогда почему она вообще такая кислая?" timeout 60.0
        assert "Тогда почему она вообще такая кислая?"
    testcase d_0853:
        description "chapters/2/script-ch2_5b.rpy:66 Неужели я и правда что-то не то сказал?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Неужели я и правда что-то не то сказал?" timeout 60.0
        assert "Неужели я и правда что-то не то сказал?"
    testcase d_0854:
        description "chapters/2/script-ch2_5b.rpy:71 Тебе страшно оставаться одной?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Тебе страшно оставаться одной?" timeout 60.0
        assert "Тебе страшно оставаться одной?"
    testcase d_0855:
        description "chapters/2/script-ch2_5b.rpy:74 С-страшно? Ну… разве что немного."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "С-страшно? Ну… разве что немного." timeout 60.0
        assert "С-страшно? Ну… разве что немного."
    testcase d_0856:
        description "chapters/2/script-ch2_5b.rpy:77 Понимаю… Ещё бы."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Понимаю… Ещё бы." timeout 60.0
        assert "Понимаю… Ещё бы."
    testcase d_0857:
        description "chapters/2/script-ch2_5b.rpy:80 Вдруг те, кто охотится за Харуной, всё ещё ш"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Те, кто за тобой охотится, могут до сих пор где-то рядом крутиться." timeout 60.0
        assert "Те, кто за тобой охотится, могут до сих пор где-то рядом крутиться."
    testcase d_0858:
        description "chapters/2/script-ch2_5b.rpy:83 Я так за Луизу переживал, что совсем об этом забыл. Прости."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Я так за Луизу переживал, что совсем об этом забыл. Прости." timeout 60.0
        assert "Я так за Луизу переживал, что совсем об этом забыл. Прости."
    testcase d_0859:
        description "chapters/2/script-ch2_5b.rpy:86 …Л-ладно уж. Если это Хирага-кун волнуется з"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "…Н-ничего. Ты ведь не можешь не волноваться за Луизу-сан, Хирага-кун. Я понимаю." timeout 60.0
        assert "…Н-ничего. Ты ведь не можешь не волноваться за Луизу-сан, Хирага-кун. Я понимаю."
    testcase d_0860:
        description "chapters/2/script-ch2_5b.rpy:89 Надеюсь, ты понимаешь…"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Надеюсь, ты понимаешь…" timeout 60.0
        assert "Надеюсь, ты понимаешь…"
    testcase d_0861:
        description "chapters/2/script-ch2_5b.rpy:94 Мм… Я что-то странное сказал?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Мм… Я что-то странное сказал?" timeout 60.0
        assert "Мм… Я что-то странное сказал?"
    testcase d_0862:
        description "chapters/2/script-ch2_5b.rpy:99 Где-нибудь болит?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Где-нибудь болит?" timeout 60.0
        assert "Где-нибудь болит?"
    testcase d_0863:
        description "chapters/2/script-ch2_5b.rpy:102 Нет… дело не в этом."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Нет… дело не в этом." timeout 60.0
        assert "Нет… дело не в этом."
    testcase d_0864:
        description "chapters/2/script-ch2_5b.rpy:105 Да? Только не перетруждайся. Если тяжело — с"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Да? Ты только не геройствуй, ладно? Если тебе плохо, так и скажи." timeout 60.0
        assert "Да? Ты только не геройствуй, ладно? Если тебе плохо, так и скажи."
    testcase d_0865:
        description "chapters/2/script-ch2_5b.rpy:108 А то я такие вещи сам редко замечаю."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "А то я такие вещи сам редко замечаю." timeout 60.0
        assert "А то я такие вещи сам редко замечаю."
    testcase d_0866:
        description "chapters/2/script-ch2_5b.rpy:111 …Уж это точно."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "…Уж это точно." timeout 60.0
        assert "…Уж это точно."
    testcase d_0867:
        description "chapters/2/script-ch2_5b.rpy:117 Н-ничего. Но спасибо, что беспокоишься. Сейч"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Н-ничего. Но спасибо, что беспокоишься. Сейчас всё хорошо." timeout 60.0
        assert "Н-ничего. Но спасибо, что беспокоишься. Сейчас всё хорошо."
    testcase d_0868:
        description "chapters/2/script-ch2_5b.rpy:119 То есть дело не в болезни. Тогда почему она "
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Значит, с самочувствием у неё всё в порядке. Тогда с чего она вдруг так надулась?" timeout 60.0
        assert "Значит, с самочувствием у неё всё в порядке. Тогда с чего она вдруг так надулась?"
    testcase d_0869:
        description "chapters/2/script-ch2_5b.rpy:123 Ну что, напарник? Пойдём поищем в другом мес"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Ну что, напарник? Пойдём поищем в другом месте?" timeout 60.0
        assert "Ну что, напарник? Пойдём поищем в другом месте?"
    testcase d_0870:
        description "chapters/2/script-ch2_5b.rpy:126 …Да нет. Раз уж так — подождём здесь, пока Л"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "…Да нет. Раз уж так — подождём здесь, пока Луиза и остальные не вернутся." timeout 60.0
        assert "…Да нет. Раз уж так — подождём здесь, пока Луиза и остальные не вернутся."
    testcase d_0871:
        description "chapters/2/script-ch2_5b.rpy:129 Понял."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Понял." timeout 60.0
        assert "Понял."
    testcase d_0872:
        description "chapters/2/script-ch2_5b.rpy:134 Хорошо бы, чтобы Харуна поправила настроение"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Хоть бы Харуна повеселела к тому времени, как Луиза вернётся…" timeout 60.0
        assert "Хоть бы Харуна повеселела к тому времени, как Луиза вернётся…"
    testcase d_0873:
        description "chapters/2/script-ch2_5b.rpy:145 Эй, Кирхе, ты дома?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Эй, Кирхе, ты дома?" timeout 60.0
        assert "Эй, Кирхе, ты дома?"
    testcase d_0874:
        description "chapters/2/script-ch2_5b.rpy:148 А, Дорогой? Секундочку."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "А, Дорогой? Секундочку." timeout 60.0
        assert "А, Дорогой? Секундочку."
    testcase d_0875:
        description "chapters/2/script-ch2_5b.rpy:151 Заходи, я уже отперла."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Заходи, я уже отперла." timeout 60.0
        assert "Заходи, я уже отперла."
    testcase d_0876:
        description "chapters/2/script-ch2_5b.rpy:154 С вашего позволения!"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "С вашего позволения!" timeout 60.0
        assert "С вашего позволения!"
    testcase d_0877:
        description "chapters/2/script-ch2_5b.rpy:163 Что такое, Дорогой?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Что такое, Дорогой?" timeout 60.0
        assert "Что такое, Дорогой?"
    testcase d_0878:
        description "chapters/2/script-ch2_5b.rpy:170 Слушай, Кирхе, Луиза к тебе не заходила?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Слушай, Кирхе, Луиза к тебе не заходила?" timeout 60.0
        assert "Слушай, Кирхе, Луиза к тебе не заходила?"
    testcase d_0879:
        description "chapters/2/script-ch2_5b.rpy:175 Луиза? Нет, ко мне она не заходила."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Луиза? Нет, ко мне она не заходила." timeout 60.0
        assert "Луиза? Нет, ко мне она не заходила."
    testcase d_0880:
        description "chapters/2/script-ch2_5b.rpy:180 Понятно… Куда она ушла-то?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Понятно… Куда она ушла-то?" timeout 60.0
        assert "Понятно… Куда она ушла-то?"
    testcase d_0881:
        description "chapters/2/script-ch2_5b.rpy:185 …Слушай, Дорогой."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "…Слушай, Дорогой." timeout 60.0
        assert "…Слушай, Дорогой."
    testcase d_0882:
        description "chapters/2/script-ch2_5b.rpy:188 А?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "А?" timeout 60.0
        assert "А?"
    testcase d_0883:
        description "chapters/2/script-ch2_5b.rpy:191 Чем ты на этот раз насолил Луизе?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Чем ты на этот раз насолил Луизе?" timeout 60.0
        assert "Чем ты на этот раз насолил Луизе?"
    testcase d_0884:
        description "chapters/2/script-ch2_5b.rpy:194 А? Э-э…"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "А? Э-э…" timeout 60.0
        assert "А? Э-э…"
    testcase d_0885:
        description "chapters/2/script-ch2_5b.rpy:200 Похоже, я разозлил её из-за Харуны."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Похоже, я разозлил её из-за Харуны." timeout 60.0
        assert "Похоже, я разозлил её из-за Харуны."
    testcase d_0886:
        description "chapters/2/script-ch2_5b.rpy:203 Но почему её так бесит, что я ухаживаю за Ха"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Только почему её так злит, что я ухаживаю за Харуной… Может, всё-таки потому, что я её фамильяр?" timeout 60.0
        assert "Только почему её так злит, что я ухаживаю за Харуной… Может, всё-таки потому, что я её фамильяр?"
    testcase d_0887:
        description "chapters/2/script-ch2_5b.rpy:208 Ох… Ты правда ничего не понимаешь."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Ох… Ты правда ничего не понимаешь." timeout 60.0
        assert "Ох… Ты правда ничего не понимаешь."
    testcase d_0888:
        description "chapters/2/script-ch2_5b.rpy:213 Я не понимаю?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Я не понимаю?" timeout 60.0
        assert "Я не понимаю?"
    testcase d_0889:
        description "chapters/2/script-ch2_5b.rpy:218 Мне самой это неловко произносить. Почему бы"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Не мне тебе об этом говорить. Почему бы тебе самому не спросить у Луизы, в чём дело?" timeout 60.0
        assert "Не мне тебе об этом говорить. Почему бы тебе самому не спросить у Луизы, в чём дело?"
    testcase d_0890:
        description "chapters/2/script-ch2_5b.rpy:223 Т-ты что! Она же меня за такое накажет!"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Т-ты что! Она же меня за такое накажет!" timeout 60.0
        assert "Т-ты что! Она же меня за такое накажет!"
    testcase d_0891:
        description "chapters/2/script-ch2_5b.rpy:228 Ну и ну… Впрочем, Луиза, наверное, сама на э"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Ох уж мне… Хотя, пожалуй, Луиза и сама в этом виновата." timeout 60.0
        assert "Ох уж мне… Хотя, пожалуй, Луиза и сама в этом виновата."
    testcase d_0892:
        description "chapters/2/script-ch2_5b.rpy:235 Луиза опять вспылила."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Луиза опять вспылила." timeout 60.0
        assert "Луиза опять вспылила."
    testcase d_0893:
        description "chapters/2/script-ch2_5b.rpy:240 Хм… Вот как ты думаешь, Дорогой."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Хм… Вот как ты думаешь, Дорогой." timeout 60.0
        assert "Хм… Вот как ты думаешь, Дорогой."
    testcase d_0894:
        description "chapters/2/script-ch2_5b.rpy:244 Но ведь Луиза же всегда ни с того ни с сего "
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Да она же вечно взрывается ни с того ни с сего, разве нет?" timeout 60.0
        assert "Да она же вечно взрывается ни с того ни с сего, разве нет?"
    testcase d_0895:
        description "chapters/2/script-ch2_5b.rpy:249 С твоей точки зрения, может, и так… Ох, похо"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Может, тебе так и кажется, Дорогой… Ох, вы оба хороши." timeout 60.0
        assert "Может, тебе так и кажется, Дорогой… Ох, вы оба хороши."
    testcase d_0896:
        description "chapters/2/script-ch2_5b.rpy:254 Я молчу, потому что от моих слов тут толку н"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Что бы я сейчас ни сказала, толку не будет, так что промолчу. Но ты хоть немного подумай и о Луизе." timeout 60.0
        assert "Что бы я сейчас ни сказала, толку не будет, так что промолчу. Но ты хоть немного подумай и о Луизе."
    testcase d_0897:
        description "chapters/2/script-ch2_5b.rpy:259 Я и сам не очень понимаю."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Я и сам не очень понимаю." timeout 60.0
        assert "Я и сам не очень понимаю."
    testcase d_0898:
        description "chapters/2/script-ch2_5b.rpy:264 Честно?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0899:
        description "chapters/2/script-ch2_5b.rpy:269 Нет, правда не понимаю! Луиза вдруг взорвала"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Да правда не понимаю! Луиза вдруг вспылила и тут же ушла… Я даже спросить не успел, в чём дело." timeout 60.0
        assert "Да правда не понимаю! Луиза вдруг вспылила и тут же ушла… Я даже спросить не успел, в чём дело."
    testcase d_0900:
        description "chapters/2/script-ch2_5b.rpy:272 Кажется, она и с утра была не в духе. Может,"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Кажется, она и с утра была не в духе. Может, она себя плохо чувствовала?" timeout 60.0
        assert "Кажется, она и с утра была не в духе. Может, она себя плохо чувствовала?"
    testcase d_0901:
        description "chapters/2/script-ch2_5b.rpy:278 Хм… Ну, ты ведь по-своему думаешь о Луизе. П"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Хм… А ты ведь по-своему заботишься о Луизе, Дорогой. Только, по-моему, ты немного не так всё понял." timeout 60.0
        assert "Хм… А ты ведь по-своему заботишься о Луизе, Дорогой. Только, по-моему, ты немного не так всё понял."
    testcase d_0902:
        description "chapters/2/script-ch2_5b.rpy:283 А? Не так понял?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "А? Не так понял?" timeout 60.0
        assert "А? Не так понял?"
    testcase d_0903:
        description "chapters/2/script-ch2_5b.rpy:286 Мм… Мне лучше, чтобы ты и дальше ошибался. С"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "М-м… С одной стороны, мне бы хотелось, чтобы ты так и не догадался. Ох, сама не знаю, чего хочу…" timeout 60.0
        assert "М-м… С одной стороны, мне бы хотелось, чтобы ты так и не догадался. Ох, сама не знаю, чего хочу…"
    testcase d_0904:
        description "chapters/2/script-ch2_5b.rpy:292 Слушай… Кирхе, ты же знаешь, почему Луиза ра"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Слушай… Кирхе, ты же знаешь, почему Луиза рассердилась?" timeout 60.0
        assert "Слушай… Кирхе, ты же знаешь, почему Луиза рассердилась?"
    testcase d_0905:
        description "chapters/2/script-ch2_5b.rpy:295 Ну-у, в общем да."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Ну-у, в общем да." timeout 60.0
        assert "Ну-у, в общем да."
    testcase d_0906:
        description "chapters/2/script-ch2_5b.rpy:300 Т-ты не подскажешь?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Т-ты не подскажешь?" timeout 60.0
        assert "Т-ты не подскажешь?"
    testcase d_0907:
        description "chapters/2/script-ch2_5b.rpy:303 Не-а. Думай сам."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Не-а. Думай сам." timeout 60.0
        assert "Не-а. Думай сам."
    testcase d_0908:
        description "chapters/2/script-ch2_5b.rpy:306 Угу…"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Угу…" timeout 60.0
        assert "Угу…"
    testcase d_0909:
        description "chapters/2/script-ch2_5b.rpy:309 Ну, та ведь рано или поздно вернётся в комна"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Луиза рано или поздно вернётся к себе. Может, пойдёшь и подождёшь её там?" timeout 60.0
        assert "Луиза рано или поздно вернётся к себе. Может, пойдёшь и подождёшь её там?"
    testcase d_0910:
        description "chapters/2/script-ch2_5b.rpy:312 И ещё… Может, вам стоит побольше разговаривать друг с другом?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "И ещё… Может, вам стоит побольше разговаривать друг с другом?" timeout 60.0
        assert "И ещё… Может, вам стоит побольше разговаривать друг с другом?"
    testcase d_0911:
        description "chapters/2/script-ch2_5b.rpy:315 Да… Попробую. Спасибо, Кирхе."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Да… Попробую. Спасибо, Кирхе." timeout 60.0
        assert "Да… Попробую. Спасибо, Кирхе."
    testcase d_0912:
        description "chapters/2/script-ch2_5b.rpy:329 Ладно, пожалуй, вернусь пока в комнату."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Ладно, пожалуй, вернусь пока в комнату." timeout 60.0
        assert "Ладно, пожалуй, вернусь пока в комнату."
    testcase d_0913:
        description "chapters/2/script-ch2_5b.rpy:340 Эй, Табита, ты дома?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Эй, Табита, ты дома?" timeout 60.0
        assert "Эй, Табита, ты дома?"
    testcase d_0914:
        description "chapters/2/script-ch2_5b.rpy:346 Может, её нет?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Может, её нет?" timeout 60.0
        assert "Может, её нет?"
    testcase d_0915:
        description "chapters/2/script-ch2_5b.rpy:349 …Отперла."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "…Отперла." timeout 60.0
        assert "…Отперла."
    testcase d_0916:
        description "chapters/2/script-ch2_5b.rpy:352 Извини, я войду."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Извини, я войду." timeout 60.0
        assert "Извини, я войду."
    testcase d_0917:
        description "chapters/2/script-ch2_5b.rpy:367 Отлично, ты здесь. Скажи, Луиза сюда не захо"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Отлично, ты здесь. Скажи, Луиза сюда не заходила?" timeout 60.0
        assert "Отлично, ты здесь. Скажи, Луиза сюда не заходила?"
    testcase d_0918:
        description "chapters/2/script-ch2_5b.rpy:370 ……Да."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "……Да." timeout 60.0
        assert "……Да."
    testcase d_0919:
        description "chapters/2/script-ch2_5b.rpy:377 Уф, с этим её бесстрастным лицом не разобрат"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Эх, у неё на лице, как всегда, ничего не прочтёшь. Поди пойми, врёт она или нет…" timeout 60.0
        assert "Эх, у неё на лице, как всегда, ничего не прочтёшь. Поди пойми, врёт она или нет…"
    testcase d_0920:
        description "chapters/2/script-ch2_5b.rpy:380 …Чего?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "…Чего?" timeout 60.0
        assert "…Чего?"
    testcase d_0921:
        description "chapters/2/script-ch2_5b.rpy:393 Что ты делала?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Что ты делала?" timeout 60.0
        assert "Что ты делала?"
    testcase d_0922:
        description "chapters/2/script-ch2_5b.rpy:396 …Смотрела на звёзды."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "…Смотрела на звёзды." timeout 60.0
        assert "…Смотрела на звёзды."
    testcase d_0923:
        description "chapters/2/script-ch2_5b.rpy:399 Звёзды?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Звёзды?" timeout 60.0
        assert "Звёзды?"
    testcase d_0924:
        description "chapters/2/script-ch2_5b.rpy:405 …Это Северный охотник. Запомни — и не заблуд"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "…Вон та звезда — Северный охотник. Запомни её и не заблудишься." timeout 60.0
        assert "…Вон та звезда — Северный охотник. Запомни её и не заблудишься."
    testcase d_0925:
        description "chapters/2/script-ch2_5b.rpy:410 Э-э… А куда хоть смотреть?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Э-э… А куда хоть смотреть?" timeout 60.0
        assert "Э-э… А куда хоть смотреть?"
    testcase d_0926:
        description "chapters/2/script-ch2_5b.rpy:415 Звёздное небо тут совсем не как в Японии. Ну"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Звёздное небо тут совсем не как в Японии. Ну, это и так понятно." timeout 60.0
        assert "Звёздное небо тут совсем не как в Японии. Ну, это и так понятно."
    testcase d_0927:
        description "chapters/2/script-ch2_5b.rpy:420 …Ах да!"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "…Ах да!" timeout 60.0
        assert "…Ах да!"
    testcase d_0928:
        description "chapters/2/script-ch2_5b.rpy:425 Звёзды красивые, но мне пора идти искать Луи"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Звёзды красивые, но мне пора идти искать Луизу." timeout 60.0
        assert "Звёзды красивые, но мне пора идти искать Луизу."
    testcase d_0929:
        description "chapters/2/script-ch2_5b.rpy:428 Спасибо, что показала мне эту звезду."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Спасибо, что показала мне эту звезду." timeout 60.0
        assert "Спасибо, что показала мне эту звезду."
    testcase d_0930:
        description "chapters/2/script-ch2_5b.rpy:442 Почему ты открыла мне дверь?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Почему ты открыла мне дверь?" timeout 60.0
        assert "Почему ты открыла мне дверь?"
    testcase d_0931:
        description "chapters/2/script-ch2_5b.rpy:445 …Потому что ты искал Луизу."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "…Потому что ты искал Луизу." timeout 60.0
        assert "…Потому что ты искал Луизу."
    testcase d_0932:
        description "chapters/2/script-ch2_5b.rpy:450 А? Ну да, я её искал. И только поэтому?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "А? Ну да, я её искал. И только поэтому?" timeout 60.0
        assert "А? Ну да, я её искал. И только поэтому?"
    testcase d_0933:
        description "chapters/2/script-ch2_5b.rpy:453 …Да. Но это главное."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "…Да. Но это главное." timeout 60.0
        assert "…Да. Но это главное."
    testcase d_0934:
        description "chapters/2/script-ch2_5b.rpy:458 А? Прости, я правда не понимаю."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "А? Прости, я правда не понимаю." timeout 60.0
        assert "А? Прости, я правда не понимаю."
    testcase d_0935:
        description "chapters/2/script-ch2_5b.rpy:463 …Раз не понимаешь — и ладно."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "…Раз не понимаешь — и ладно." timeout 60.0
        assert "…Раз не понимаешь — и ладно."
    testcase d_0936:
        description "chapters/2/script-ch2_5b.rpy:468 Э-эм, да, понял. Не очень понял, но понял."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Э-эм, да, понял. Не очень понял, но понял." timeout 60.0
        assert "Э-эм, да, понял. Не очень понял, но понял."
    testcase d_0937:
        description "chapters/2/script-ch2_5b.rpy:473 Тогда мне уже пора."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Тогда мне уже пора." timeout 60.0
        assert "Тогда мне уже пора."
    testcase d_0938:
        description "chapters/2/script-ch2_5b.rpy:480 Ты правда не знаешь, где Луиза?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Ты правда не знаешь, где Луиза?" timeout 60.0
        assert "Ты правда не знаешь, где Луиза?"
    testcase d_0939:
        description "chapters/2/script-ch2_5b.rpy:491 Понятно. Ладно, извини, что вломился."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Понятно. Ладно, извини, что вломился." timeout 60.0
        assert "Понятно. Ладно, извини, что вломился."
    testcase d_0940:
        description "chapters/2/script-ch2_5b.rpy:498 Э-э… Похоже, я тебе мешаю. Пойду я."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Э-э… Похоже, я тебе мешаю. Пойду я." timeout 60.0
        assert "Э-э… Похоже, я тебе мешаю. Пойду я."
    testcase d_0941:
        description "chapters/2/script-ch2_5b.rpy:504 …Будь повнимательнее к другим."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "…Будь повнимательнее к другим." timeout 60.0
        assert "…Будь повнимательнее к другим."
    testcase d_0942:
        description "chapters/2/script-ch2_5b.rpy:509 А? Может, ты хотела сказать «будь осторожнее»?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "А? Может, ты хотела сказать «будь осторожнее»?" timeout 60.0
        assert "А? Может, ты хотела сказать «будь осторожнее»?"
    testcase d_0943:
        description "chapters/2/script-ch2_5b.rpy:521 Хм… Что она имела в виду?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Хм… Что она имела в виду?" timeout 60.0
        assert "Хм… Что она имела в виду?"
    testcase d_0944:
        description "chapters/2/script-ch2_5b.rpy:524 Некогда об этом думать. Вернусь пока в комна"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Некогда об этом думать. Вернусь пока в комнату Луизы." timeout 60.0
        assert "Некогда об этом думать. Вернусь пока в комнату Луизы."
    testcase d_0945:
        description "chapters/2/script-ch2_5b.rpy:534 Надо же, ни души."
        $ qa_reset_state()
        run Jump("corridor_ch2_5")
        advance until "Надо же, ни души." timeout 60.0
        assert "Надо же, ни души."
    testcase d_0946:
        description "chapters/2/script-ch2_5b.rpy:537 После того, что случилось днём, вряд ли кто-"
        $ qa_reset_state()
        run Jump("corridor_ch2_5")
        advance until "После того, что днём стряслось, мало кто захочет вылезать из комнаты и слоняться без дела." timeout 60.0
        assert "После того, что днём стряслось, мало кто захочет вылезать из комнаты и слоняться без дела."
    testcase d_0947:
        description "chapters/2/script-ch2_5b.rpy:540 Напарник, может, вернёмся в комнату? Вдруг м"
        $ qa_reset_state()
        run Jump("corridor_ch2_5")
        advance until "Напарник, может, вернёмся в комнату? Вдруг мы разминулись — те двое уже могли вернуться." timeout 60.0
        assert "Напарник, может, вернёмся в комнату? Вдруг мы разминулись — те двое уже могли вернуться."
    testcase d_0948:
        description "chapters/2/script-ch2_5b.rpy:545 Ладно, возвращаемся. Луиза и Сиеста ведь не "
        $ qa_reset_state()
        run Jump("corridor_ch2_5")
        advance until "Давай вернёмся. Не будут же Луиза с Сиестой вечно бродить… Наверное." timeout 60.0
        assert "Давай вернёмся. Не будут же Луиза с Сиестой вечно бродить… Наверное."
    testcase d_0949:
        description "chapters/2/script-ch2_6.rpy:14 Фух…"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Фух…" timeout 60.0
        assert "Фух…"
    testcase d_0950:
        description "chapters/2/script-ch2_6.rpy:16 Хирага-кун… Луиза ещё не вернулась, да?"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Хирага-кун… Луиза-сан всё ещё не вернулась?" timeout 60.0
        assert "Хирага-кун… Луиза-сан всё ещё не вернулась?"
    testcase d_0951:
        description "chapters/2/script-ch2_6.rpy:18 ……Да."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "……Да." timeout 60.0
        assert "……Да."
    testcase d_0952:
        description "chapters/2/script-ch2_6.rpy:20 Волнуешься?"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Волнуешься?" timeout 60.0
        assert "Волнуешься?"
    testcase d_0953:
        description "chapters/2/script-ch2_6.rpy:22 ……Немного, да."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "…Ну да." timeout 60.0
        assert "…Ну да."
    testcase d_0954:
        description "chapters/2/script-ch2_6.rpy:23 Куда это подевались обе? С Луизой ещё ладно,"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Куда это подевались обе? С Луизой ещё ладно, но чтобы и Сиеста не вернулась…" timeout 60.0
        assert "Куда это подевались обе? С Луизой ещё ладно, но чтобы и Сиеста не вернулась…"
    testcase d_0955:
        description "chapters/2/script-ch2_6.rpy:24 Сходить поискать ещё раз? На этот раз заглян"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Может, ещё раз сходить поискать? Теперь и снаружи всё обойду…" timeout 60.0
        assert "Может, ещё раз сходить поискать? Теперь и снаружи всё обойду…"
    testcase d_0956:
        description "chapters/2/script-ch2_6.rpy:30 Только что вернулись."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "А вот и мы." timeout 60.0
        assert "А вот и мы."
    testcase d_0957:
        description "chapters/2/script-ch2_6.rpy:32 Простите, Сайто-сан. Я вернулась."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Простите, Сайто-сан. Я вернулась." timeout 60.0
        assert "Простите, Сайто-сан. Я вернулась."
    testcase d_0958:
        description "chapters/2/script-ch2_6.rpy:35 Луиза! Сиеста!"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Луиза! Сиеста!" timeout 60.0
        assert "Луиза! Сиеста!"
    testcase d_0959:
        description "chapters/2/script-ch2_6.rpy:38 Ну и выражение лица! Ничего себе, удивился…"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Ты чего так удивился?.." timeout 60.0
        assert "Ты чего так удивился?.."
    testcase d_0960:
        description "chapters/2/script-ch2_6.rpy:41 Да ты ж… Так долго тебя не было, я ж перепуг"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Ну ты даёшь… Я же волновался, тебя так долго не было!" timeout 60.0
        assert "Ну ты даёшь… Я же волновался, тебя так долго не было!"
    testcase d_0961:
        description "chapters/2/script-ch2_6.rpy:43 Волновался…? Ладно, я немного задержалась, н"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Волновался?.. Ну, задержалась я немного. Ещё же не глубокая ночь." timeout 60.0
        assert "Волновался?.. Ну, задержалась я немного. Ещё же не глубокая ночь."
    testcase d_0962:
        description "chapters/2/script-ch2_6.rpy:46 Ты днём-то забыла, что было? Никто не поручи"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Ты что, забыла, что днём случилось? А вдруг они опять заявятся?!" timeout 60.0
        assert "Ты что, забыла, что днём случилось? А вдруг они опять заявятся?!"
    testcase d_0963:
        description "chapters/2/script-ch2_6.rpy:49 Не злитесь так, Сайто-сан. В том, что мы зад"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Не злитесь так, Сайто-сан. В том, что мы задержались, виновата и я." timeout 60.0
        assert "Не злитесь так, Сайто-сан. В том, что мы задержались, виновата и я."
    testcase d_0964:
        description "chapters/2/script-ch2_6.rpy:52 Сиеста?"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Сиеста?" timeout 60.0
        assert "Сиеста?"
    testcase d_0965:
        description "chapters/2/script-ch2_6.rpy:54 Мадемуазель Вальер и я какое-то время поболт"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Мы с мадемуазель Вальер немного разговорились." timeout 60.0
        assert "Мы с мадемуазель Вальер немного разговорились."
    testcase d_0966:
        description "chapters/2/script-ch2_6.rpy:56 Болтали? О чём, собственно…"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Разговорились? О чём это?.." timeout 60.0
        assert "Разговорились? О чём это?.."
    testcase d_0967:
        description "chapters/2/script-ch2_6.rpy:59 Это дамский разговор, так что, разумеется, о"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "О своём, о девичьем. А от вас, Сайто-сан, это, конечно, секрет." timeout 60.0
        assert "О своём, о девичьем. А от вас, Сайто-сан, это, конечно, секрет."
    testcase d_0968:
        description "chapters/2/script-ch2_6.rpy:62 А-а, понятно."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "А-а, понятно." timeout 60.0
        assert "А-а, понятно."
    testcase d_0969:
        description "chapters/2/script-ch2_6.rpy:63 Важный разговор между женщинами…? Звучит даж"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Важный разговор, да ещё и о девичьем… Звучит как-то волнующе." timeout 60.0
        assert "Важный разговор, да ещё и о девичьем… Звучит как-то волнующе."
    testcase d_0970:
        description "chapters/2/script-ch2_6.rpy:66 Я должна извиниться перед Харуной."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Я должна извиниться перед Харуной." timeout 60.0
        assert "Я должна извиниться перед Харуной."
    testcase d_0971:
        description "chapters/2/script-ch2_6.rpy:69 Луиза?"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Луиза?" timeout 60.0
        assert "Луиза?"
    testcase d_0972:
        description "chapters/2/script-ch2_6.rpy:72 В комнате внезапно стало больше народу, и я "
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Наверное, я просто распереживалась из-за того, что в комнате вдруг стало столько народу, вот и сорвалась. Извини." timeout 60.0
        assert "Наверное, я просто распереживалась из-за того, что в комнате вдруг стало столько народу, вот и сорвалась. Извини."
    testcase d_0973:
        description "chapters/2/script-ch2_6.rpy:74 Д-да… н-нет…"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "А… Д-да что ты…" timeout 60.0
        assert "А… Д-да что ты…"
    testcase d_0974:
        description "chapters/2/script-ch2_6.rpy:76 Не думайте о том, что я говорила раньше. Ост"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Забудь, что я тебе наговорила. Завтра тоже отдыхай, сколько захочешь." timeout 60.0
        assert "Забудь, что я тебе наговорила. Завтра тоже отдыхай, сколько захочешь."
    testcase d_0975:
        description "chapters/2/script-ch2_6.rpy:78 Да… Большое спасибо."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Да… Большое спасибо." timeout 60.0
        assert "Да… Большое спасибо."
    testcase d_0976:
        description "chapters/2/script-ch2_6.rpy:80 Луиза ни с того ни с сего стала доброй… Это "
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "С чего это Луиза вдруг так ласково заговорила? Даже не по себе как-то… Да что там, страшно!" timeout 60.0
        assert "С чего это Луиза вдруг так ласково заговорила? Даже не по себе как-то… Да что там, страшно!"
    testcase d_0977:
        description "chapters/2/script-ch2_6.rpy:82 Эй, Сиеста."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Эй, Сиеста." timeout 60.0
        assert "Эй, Сиеста."
    testcase d_0978:
        description "chapters/2/script-ch2_6.rpy:85 Да?"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Да?" timeout 60.0
        assert "Да?"
    testcase d_0979:
        description "chapters/2/script-ch2_6.rpy:87 Слушай…"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Слушай…" timeout 60.0
        assert "Слушай…"
    testcase d_0980:
        description "chapters/2/script-ch2_6.rpy:92 Что-нибудь случилось с Луизой?"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Что-нибудь случилось с Луизой?" timeout 60.0
        assert "Что-нибудь случилось с Луизой?"
    testcase d_0981:
        description "chapters/2/script-ch2_6.rpy:95 Что именно?"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Что именно?" timeout 60.0
        assert "Что именно?"
    testcase d_0982:
        description "chapters/2/script-ch2_6.rpy:98 Да нет… Может, мне показалось, но она вдруг "
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Да нет… Может, мне показалось, но она вдруг стала такой доброй — как-то это не вяжется." timeout 60.0
        assert "Да нет… Может, мне показалось, но она вдруг стала такой доброй — как-то это не вяжется."
    testcase d_0983:
        description "chapters/2/script-ch2_6.rpy:101 Правда? Ничего такого."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Правда? Ничего такого." timeout 60.0
        assert "Правда? Ничего такого."
    testcase d_0984:
        description "chapters/2/script-ch2_6.rpy:106 Понятно. Раз ты ничего не заметила, значит, "
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Ясно. Раз и ты ничего не заметила, может, мне и правда показалось." timeout 60.0
        assert "Ясно. Раз и ты ничего не заметила, может, мне и правда показалось."
    testcase d_0985:
        description "chapters/2/script-ch2_6.rpy:111 О чём вы разговаривали?"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "О чём вы разговаривали?" timeout 60.0
        assert "О чём вы разговаривали?"
    testcase d_0986:
        description "chapters/2/script-ch2_6.rpy:113 Так я же говорю. Это секрет, так что сказать"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Так я же говорю. Это секрет, так что сказать не могу." timeout 60.0
        assert "Так я же говорю. Это секрет, так что сказать не могу."
    testcase d_0987:
        description "chapters/2/script-ch2_6.rpy:116 Ну пожалуйста, умоляю."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Ну скажи, пожалуйста!" timeout 60.0
        assert "Ну скажи, пожалуйста!"
    testcase d_0988:
        description "chapters/2/script-ch2_6.rpy:120 Пытаться силой выведать у девушки секрет — э"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Между прочим, выпытывать у девушки её секреты невежливо." timeout 60.0
        assert "Между прочим, выпытывать у девушки её секреты невежливо."
    testcase d_0989:
        description "chapters/2/script-ch2_6.rpy:123 Угх. Когда так говоришь — мне нечем возразит"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Ух… Ну, тут не поспоришь." timeout 60.0
        assert "Ух… Ну, тут не поспоришь."
    testcase d_0990:
        description "chapters/2/script-ch2_6.rpy:126 Так что дальше я рассказывать не буду."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Так что дальше я рассказывать не буду." timeout 60.0
        assert "Так что дальше я рассказывать не буду."
    testcase d_0991:
        description "chapters/2/script-ch2_6.rpy:128 Хм… что ж, не поспоришь."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "М-да… Придётся смириться." timeout 60.0
        assert "М-да… Придётся смириться."
    testcase d_0992:
        description "chapters/2/script-ch2_6.rpy:134 Сможешь отнести посуду в столовую?"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Сможешь отнести посуду в столовую?" timeout 60.0
        assert "Сможешь отнести посуду в столовую?"
    testcase d_0993:
        description "chapters/2/script-ch2_6.rpy:136 А, да. Поняла. Потом отнесу всё на кухню раз"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "А, да, конечно. Я потом всё разом отнесу на кухню." timeout 60.0
        assert "А, да, конечно. Я потом всё разом отнесу на кухню."
    testcase d_0994:
        description "chapters/2/script-ch2_6.rpy:138 Прости, что добавляю хлопот."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Прости, что добавляю хлопот." timeout 60.0
        assert "Прости, что добавляю хлопот."
    testcase d_0995:
        description "chapters/2/script-ch2_6.rpy:140 Да это ничего. Кстати, ужин вкусный получилс"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Да это ничего. Кстати, ужин вкусный получился?" timeout 60.0
        assert "Да это ничего. Кстати, ужин вкусный получился?"
    testcase d_0996:
        description "chapters/2/script-ch2_6.rpy:143 Да, превосходный. Спасибо, Сиеста."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Да, превосходный. Спасибо, Сиеста." timeout 60.0
        assert "Да, превосходный. Спасибо, Сиеста."
    testcase d_0997:
        description "chapters/2/script-ch2_6.rpy:146 Хе-хе, не за что."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Хе-хе, не за что." timeout 60.0
        assert "Хе-хе, не за что."
    testcase d_0998:
        description "chapters/2/script-ch2_6.rpy:151 Впрочем, это не столько хорошее расположение"
        $ qa_reset_state()
        run Jump("ch2_6_night")
        advance until "А ведь Луиза, похоже, вовсе не в таком уж хорошем настроении… Просто уж очень она любезна." timeout 60.0
        assert "А ведь Луиза, похоже, вовсе не в таком уж хорошем настроении… Просто уж очень она любезна."
    testcase d_0999:
        description "chapters/2/script-ch2_6.rpy:152 Раз уж она наладит отношения с Харуной, лучш"
        $ qa_reset_state()
        run Jump("ch2_6_night")
        advance until "Если они с Харуной поладят, лучшего и не пожелаешь, но…" timeout 60.0
        assert "Если они с Харуной поладят, лучшего и не пожелаешь, но…"
    testcase d_1000:
        description "chapters/2/script-ch2_6.rpy:153 Лишь бы больше ничего странного не случилось"
        $ qa_reset_state()
        run Jump("ch2_6_night")
        advance until "Лишь бы больше ничего странного не случилось." timeout 60.0
        assert "Лишь бы больше ничего странного не случилось."
    testcase d_1001:
        description "chapters/2/script-ch2_6.rpy:160 Ну как, что вышло? На месте взрыва нашли хот"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Ну, что удалось выяснить? На месте взрыва нашли какие-нибудь улики?" timeout 60.0
        assert "Ну, что удалось выяснить? На месте взрыва нашли какие-нибудь улики?"
    testcase d_1002:
        description "chapters/2/script-ch2_6.rpy:163 Да. Осмотрев место взрыва, мы нашли то, что "
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Да. На месте взрыва мы нашли то, что, по всей видимости, осталось от бомбы." timeout 60.0
        assert "Да. На месте взрыва мы нашли то, что, по всей видимости, осталось от бомбы."
    testcase d_1003:
        description "chapters/2/script-ch2_6.rpy:165 Хм."
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Хм." timeout 60.0
        assert "Хм."
    testcase d_1004:
        description "chapters/2/script-ch2_6.rpy:167 Полный анализ займёт время, но предварительн"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Полный анализ займёт время, но предварительный осмотр уже кое-что выявил." timeout 60.0
        assert "Полный анализ займёт время, но предварительный осмотр уже кое-что выявил."
    testcase d_1005:
        description "chapters/2/script-ch2_6.rpy:170 Например?"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Например?" timeout 60.0
        assert "Например?"
    testcase d_1006:
        description "chapters/2/script-ch2_6.rpy:172 Что способ изготовления той бомбы отличается"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Состав взрывчатой смеси в этой бомбе отличается от тех, что обычно в ходу." timeout 60.0
        assert "Состав взрывчатой смеси в этой бомбе отличается от тех, что обычно в ходу."
    testcase d_1007:
        description "chapters/2/script-ch2_6.rpy:174 И разрушительная сила, и радиус — всё другое"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "И мощность взрыва, и радиус поражения совсем другие. Полагаю, сомнений нет. Бомба военного образца." timeout 60.0
        assert "И мощность взрыва, и радиус поражения совсем другие. Полагаю, сомнений нет. Бомба военного образца."
    testcase d_1008:
        description "chapters/2/script-ch2_6.rpy:176 ……Хм. Вы уверены?"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "…Хм. Вы уверены?" timeout 60.0
        assert "…Хм. Вы уверены?"
    testcase d_1009:
        description "chapters/2/script-ch2_6.rpy:179 Да, ни малейших сомнений."
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Да, ни малейших сомнений." timeout 60.0
        assert "Да, ни малейших сомнений."
    testcase d_1010:
        description "chapters/2/script-ch2_6.rpy:182 То есть вы хотите сказать… что за этим инцид"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "То есть вы хотите сказать… что за этим инцидентом стоит государство или армия?" timeout 60.0
        assert "То есть вы хотите сказать… что за этим инцидентом стоит государство или армия?"
    testcase d_1011:
        description "chapters/2/script-ch2_6.rpy:185 Нет, пока утверждать рано…"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Нет, пока утверждать рано…" timeout 60.0
        assert "Нет, пока утверждать рано…"
    testcase d_1012:
        description "chapters/2/script-ch2_6.rpy:188 Но если вывести конструкцию бомбы и сопостав"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Но если восстановить конструкцию бомбы и сравнить её с образцами из разных стран, в том числе и нашей…" timeout 60.0
        assert "Но если восстановить конструкцию бомбы и сравнить её с образцами из разных стран, в том числе и нашей…"
    testcase d_1013:
        description "chapters/2/script-ch2_6.rpy:191 Тогда можно сузить круг: из какой страны пре"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "…то станет яснее, из какой страны преступник или к какой организации он принадлежит." timeout 60.0
        assert "…то станет яснее, из какой страны преступник или к какой организации он принадлежит."
    testcase d_1014:
        description "chapters/2/script-ch2_6.rpy:193 Да. Это займёт некоторое время, но…"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Да. Это займёт некоторое время, но…" timeout 60.0
        assert "Да. Это займёт некоторое время, но…"
    testcase d_1015:
        description "chapters/2/script-ch2_6.rpy:195 Понятно. На вас надеюсь."
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Понятно. Рассчитываю на вас." timeout 60.0
        assert "Понятно. Рассчитываю на вас."
    testcase d_1016:
        description "chapters/2/script-ch2_6.rpy:197 Если б было время, я бы велел вам расследова"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Если б было время, я бы велел вам расследовать это не спеша — но, увы, нельзя." timeout 60.0
        assert "Если б было время, я бы велел вам расследовать это не спеша — но, увы, нельзя."
    testcase d_1017:
        description "chapters/2/script-ch2_6.rpy:200 Но… что вообще происходит?"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Но… что вообще происходит?" timeout 60.0
        assert "Но… что вообще происходит?"
    testcase d_1018:
        description "chapters/2/script-ch2_6.rpy:202 И война с армией Реконкисты на днях — вообще"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "То война с Реконкистой, то вот это… Неспокойные настали времена." timeout 60.0
        assert "То война с Реконкистой, то вот это… Неспокойные настали времена."
    testcase d_1019:
        description "chapters/2/script-ch2_6.rpy:205 Это выходит за рамки наших домыслов. Прежде "
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Не нам об этом гадать. Наш первый долг — сделать всё, чтобы ученики были в безопасности." timeout 60.0
        assert "Не нам об этом гадать. Наш первый долг — сделать всё, чтобы ученики были в безопасности."
    testcase d_1020:
        description "chapters/2/script-ch2_6.rpy:208 Д-да, точно. Я немедленно займусь расследова"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Д-да, точно. Я немедленно займусь расследованием." timeout 60.0
        assert "Д-да, точно. Я немедленно займусь расследованием."
    testcase d_1021:
        description "chapters/2/script-ch2_6.rpy:211 Лишь бы всё не разрослось… Сейчас остаётся т"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Лишь бы дело не приняло ещё более серьёзный оборот… Пока нам остаётся только молиться." timeout 60.0
        assert "Лишь бы дело не приняло ещё более серьёзный оборот… Пока нам остаётся только молиться."
    testcase d_1022:
        description "chapters/2/script-ch2_6.rpy:217 Ух, ну и ну… Уже утро?"
        $ qa_reset_state()
        run Jump("ch2_6_morning")
        advance until "Ох… Уже утро?" timeout 60.0
        assert "Ох… Уже утро?"
    testcase d_1023:
        description "chapters/2/script-ch2_6.rpy:218 Кажется, в последнее время я только и делаю,"
        $ qa_reset_state()
        run Jump("ch2_6_morning")
        advance until "Что-то я в последнее время вечно усталый…" timeout 60.0
        assert "Что-то я в последнее время вечно усталый…"
    testcase d_1024:
        description "chapters/2/script-ch2_6.rpy:219 Что ж… что теперь? Может, кого-нибудь позват"
        $ qa_reset_state()
        run Jump("ch2_6_morning")
        advance until "Ну, чем займёмся?.. Может, позвать кого-нибудь прогуляться?" timeout 60.0
        assert "Ну, чем займёмся?.. Может, позвать кого-нибудь прогуляться?"
    testcase d_1025:
        description "chapters/2/script-ch2_6.rpy:256 Эй, Луиза— да ты чего, собираешься выходить?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Эй, Луиза! Ты что, куда-то собираешься?" timeout 60.0
        assert "Эй, Луиза! Ты что, куда-то собираешься?"
    testcase d_1026:
        description "chapters/2/script-ch2_6.rpy:260 А, Сайто. Как раз кстати. Я иду на ферму!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "А, Сайто! Как раз вовремя. Отправляемся на ферму!" timeout 60.0
        assert "А, Сайто! Как раз вовремя. Отправляемся на ферму!"
    testcase d_1027:
        description "chapters/2/script-ch2_6.rpy:263 А? Почему на ферму?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "А? Почему на ферму?" timeout 60.0
        assert "А? Почему на ферму?"
    testcase d_1028:
        description "chapters/2/script-ch2_6.rpy:266 Не придирайся! Пойдём!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Без разговоров! Идём!" timeout 60.0
        assert "Без разговоров! Идём!"
    testcase d_1029:
        description "chapters/2/script-ch2_6.rpy:269 Погоди, откуда такой внезапный поворот!?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Эй, погоди! Это ещё с чего вдруг?!" timeout 60.0
        assert "Эй, погоди! Это ещё с чего вдруг?!"
    testcase d_1030:
        description "chapters/2/script-ch2_6.rpy:272 Смотри — голубое небо, белые облака, свежий "
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Смотри — голубое небо, белые облака, свежий утренний воздух! Душа радуется!" timeout 60.0
        assert "Смотри — голубое небо, белые облака, свежий утренний воздух! Душа радуется!"
    testcase d_1031:
        description "chapters/2/script-ch2_6.rpy:274 Ага, верно. Действительно приятно."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Ага, верно. Действительно приятно." timeout 60.0
        assert "Ага, верно. Действительно приятно."
    testcase d_1032:
        description "chapters/2/script-ch2_6.rpy:277 Так… эй? А куда это она делась?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Так… эй? А куда это она делась?" timeout 60.0
        assert "Так… эй? А куда это она делась?"
    testcase d_1033:
        description "chapters/2/script-ch2_6.rpy:280 Прости, что заставила ждать!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Прости, что заставила ждать!" timeout 60.0
        assert "Прости, что заставила ждать!"
    testcase d_1034:
        description "chapters/2/script-ch2_6.rpy:282 Где ты была? И что это у тебя в руке?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Где ты была? И что это у тебя в руке?" timeout 60.0
        assert "Где ты была? И что это у тебя в руке?"
    testcase d_1035:
        description "chapters/2/script-ch2_6.rpy:284 Ой, разве не видел? Это молоко."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "А что, никогда не видел? Молоко." timeout 60.0
        assert "А что, никогда не видел? Молоко."
    testcase d_1036:
        description "chapters/2/script-ch2_6.rpy:286 Нет, ну вроде бы понятно, я же знаю, что это"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Да вижу я… Знаю, как молоко выглядит." timeout 60.0
        assert "Да вижу я… Знаю, как молоко выглядит."
    testcase d_1037:
        description "chapters/2/script-ch2_6.rpy:288 Фуфуфу. Только что взяла у хозяев фермы — св"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Хи-хи! Меня тут на ферме угостили. Парное, только что надоили!" timeout 60.0
        assert "Хи-хи! Меня тут на ферме угостили. Парное, только что надоили!"
    testcase d_1038:
        description "chapters/2/script-ch2_6.rpy:290 Звучит вкусно… Ты что, так любишь молоко?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "М-м, вкусно, наверное… Погоди, а ты с каких пор так любишь молоко?" timeout 60.0
        assert "М-м, вкусно, наверное… Погоди, а ты с каких пор так любишь молоко?"
    testcase d_1039:
        description "chapters/2/script-ch2_6.rpy:292 Это вызов."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Это вызов." timeout 60.0
        assert "Это вызов."
    testcase d_1040:
        description "chapters/2/script-ch2_6.rpy:294 Вызов? Госпожа, что вы, собственно, собирает"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Вызов? И что же, позвольте узнать, задумала моя госпожа?" timeout 60.0
        assert "Вызов? И что же, позвольте узнать, задумала моя госпожа?"
    testcase d_1041:
        description "chapters/2/script-ch2_6.rpy:296 Тебе-то ничего. Скорее, практика мудрости — "
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Да ничего я с тобой делать не собираюсь, Сайто. Я, можно сказать, применяю мудрость на деле! Проверяю теорию!" timeout 60.0
        assert "Да ничего я с тобой делать не собираюсь, Сайто. Я, можно сказать, применяю мудрость на деле! Проверяю теорию!"
    testcase d_1042:
        description "chapters/2/script-ch2_6.rpy:298 Прости, ничего не понимаю."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Прости, ничего не понимаю." timeout 60.0
        assert "Прости, ничего не понимаю."
    testcase d_1043:
        description "chapters/2/script-ch2_6.rpy:300 Все ж говорят: пей молоко — будешь выше."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Говорят же, от молока всё растёт, правда?" timeout 60.0
        assert "Говорят же, от молока всё растёт, правда?"
    testcase d_1044:
        description "chapters/2/script-ch2_6.rpy:302 Будешь что?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Что растёт?" timeout 60.0
        assert "Что растёт?"
    testcase d_1045:
        description "chapters/2/script-ch2_6.rpy:304 ……Всему подряд!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "…Да много чего!" timeout 60.0
        assert "…Да много чего!"
    testcase d_1046:
        description "chapters/2/script-ch2_6.rpy:306 Конечно, благородной особе пить коровье моло"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Согласна, такой аристократке, как я, пить молоко прямо из-под коровы не слишком-то пристало." timeout 60.0
        assert "Согласна, такой аристократке, как я, пить молоко прямо из-под коровы не слишком-то пристало."
    testcase d_1047:
        description "chapters/2/script-ch2_6.rpy:308 Но если не пить молоко сейчас, я так и остан"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Но если я сейчас не выпью молока, то так и не вырасту! Точно тебе говорю! Иначе и быть не может!" timeout 60.0
        assert "Но если я сейчас не выпью молока, то так и не вырасту! Точно тебе говорю! Иначе и быть не может!"
    testcase d_1048:
        description "chapters/2/script-ch2_6.rpy:310 Значит! Ставка на старое поверье — тоже выхо"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "А раз так, почему бы не проверить старое поверье?" timeout 60.0
        assert "А раз так, почему бы не проверить старое поверье?"
    testcase d_1049:
        description "chapters/2/script-ch2_6.rpy:312 Фуфуфуфуфуфу… Выпью это — и Кирхе останется "
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Хе-хе-хе… Вот выпью молока и в два счёта обгоню Кирхе…" timeout 60.0
        assert "Хе-хе-хе… Вот выпью молока и в два счёта обгоню Кирхе…"
    testcase d_1050:
        description "chapters/2/script-ch2_6.rpy:314 Фух. Ну, как хочешь…"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Ну… Дело твоё…" timeout 60.0
        assert "Ну… Дело твоё…"
    testcase d_1051:
        description "chapters/2/script-ch2_6.rpy:320 Где именно стало больше?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "И что именно у тебя должно вырасти?" timeout 60.0
        assert "И что именно у тебя должно вырасти?"
    testcase d_1052:
        description "chapters/2/script-ch2_6.rpy:325 К-куда именно…?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Ч-что?.." timeout 60.0
        assert "Ч-что?.."
    testcase d_1053:
        description "chapters/2/script-ch2_6.rpy:327 Да это неважно!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Да это неважно!" timeout 60.0
        assert "Да это неважно!"
    testcase d_1054:
        description "chapters/2/script-ch2_6.rpy:330 Хм? Ага, понял."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Хм? Ага, понял." timeout 60.0
        assert "Хм? Ага, понял."
    testcase d_1055:
        description "chapters/2/script-ch2_6.rpy:333 Хочешь, чтобы грудь подросла, так? Увы, от о"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Хочешь, чтобы грудь выросла, да? От одного стакана молока она у тебя враз не вырастет." timeout 60.0
        assert "Хочешь, чтобы грудь выросла, да? От одного стакана молока она у тебя враз не вырастет."
    testcase d_1056:
        description "chapters/2/script-ch2_6.rpy:336 Заткнись! Твоё дело-то какое!!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Замолчи! Не твоё дело!" timeout 60.0
        assert "Замолчи! Не твоё дело!"
    testcase d_1057:
        description "chapters/2/script-ch2_6.rpy:341 Гух! Больно! Всё, конец мне—!!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Ух! Ай! А-а-а!" timeout 60.0
        assert "Ух! Ай! А-а-а!"
    testcase d_1058:
        description "chapters/2/script-ch2_6.rpy:343 Ха, ха, ха…"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Ха-а… Ха-а… Ха-а…" timeout 60.0
        assert "Ха-а… Ха-а… Ха-а…"
    testcase d_1059:
        description "chapters/2/script-ch2_6.rpy:349 Не нужно так себя напрягать."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Да зачем так стараться?" timeout 60.0
        assert "Да зачем так стараться?"
    testcase d_1060:
        description "chapters/2/script-ch2_6.rpy:354 Что? Да с чего это я напрягаюсь!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Что?! В смысле — стараться?!" timeout 60.0
        assert "Что?! В смысле — стараться?!"
    testcase d_1061:
        description "chapters/2/script-ch2_6.rpy:357 Успокойся. Внимательно выслушай меня."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Успокойся ты. Да выслушай меня сначала." timeout 60.0
        assert "Успокойся ты. Да выслушай меня сначала."
    testcase d_1062:
        description "chapters/2/script-ch2_6.rpy:359 Даже если не форсировать, можно просто подож"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Да не надо так стараться, чтобы вырасти. Подожди немного, само всё вырастет." timeout 60.0
        assert "Да не надо так стараться, чтобы вырасти. Подожди немного, само всё вырастет."
    testcase d_1063:
        description "chapters/2/script-ch2_6.rpy:361 Я не говорю, что стремиться плохо — но и без"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Я же не говорю, что стараться плохо. Просто зачем из кожи вон лезть? Ты и так хороша." timeout 60.0
        assert "Я же не говорю, что стараться плохо. Просто зачем из кожи вон лезть? Ты и так хороша."
    testcase d_1064:
        description "chapters/2/script-ch2_6.rpy:364 Э… э-эм, Сайто?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "А… Сайто, ты это…" timeout 60.0
        assert "А… Сайто, ты это…"
    testcase d_1065:
        description "chapters/2/script-ch2_6.rpy:368 Если из-за лишнего напряжения повредишь себе"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "А ну как перестараешься и заболеешь? И какой тогда во всём этом смысл? Ты уж полегче, ладно?" timeout 60.0
        assert "А ну как перестараешься и заболеешь? И какой тогда во всём этом смысл? Ты уж полегче, ладно?"
    testcase d_1066:
        description "chapters/2/script-ch2_6.rpy:370 А… да. Я и не собиралась напрягаться…"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "А… Ну да. Я и не собиралась так уж стараться…" timeout 60.0
        assert "А… Ну да. Я и не собиралась так уж стараться…"
    testcase d_1067:
        description "chapters/2/script-ch2_6.rpy:372 То есть, э-э… я всего лишь хотела попробоват"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "То есть, э-э… я всего лишь хотела попробовать." timeout 60.0
        assert "То есть, э-э… я всего лишь хотела попробовать."
    testcase d_1068:
        description "chapters/2/script-ch2_6.rpy:374 И ещё… ты… то есть, мужчины же говорят, что "
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "И потом, ты же… То есть говорят, мужчинам больше нравятся те, у кого побольше, правда?" timeout 60.0
        assert "И потом, ты же… То есть говорят, мужчинам больше нравятся те, у кого побольше, правда?"
    testcase d_1069:
        description "chapters/2/script-ch2_6.rpy:376 Правда? Кажется, тут у всех вкусы разные."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Правда? Кажется, тут у всех вкусы разные." timeout 60.0
        assert "Правда? Кажется, тут у всех вкусы разные."
    testcase d_1070:
        description "chapters/2/script-ch2_6.rpy:378 А? Но ты ведь говорил, что тебе нравится поб"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "А? Но ты ведь говорил, что тебе нравится побольше…" timeout 60.0
        assert "А? Но ты ведь говорил, что тебе нравится побольше…"
    testcase d_1071:
        description "chapters/2/script-ch2_6.rpy:381 А? Я так говорил?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "А? Мне нравится, когда побольше?" timeout 60.0
        assert "А? Мне нравится, когда побольше?"
    testcase d_1072:
        description "chapters/2/script-ch2_6.rpy:384 Н-ничего! Не задавай странных вопросов!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Н-ничего! Не задавай странных вопросов!" timeout 60.0
        assert "Н-ничего! Не задавай странных вопросов!"
    testcase d_1073:
        description "chapters/2/script-ch2_6.rpy:390 Дай и мне."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Дай и мне." timeout 60.0
        assert "Дай и мне."
    testcase d_1074:
        description "chapters/2/script-ch2_6.rpy:395 Ха?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_1075:
        description "chapters/2/script-ch2_6.rpy:398 Нет, ну я же говорю: налей мне тоже молока."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Молока, говорю, мне тоже налей." timeout 60.0
        assert "Молока, говорю, мне тоже налей."
    testcase d_1076:
        description "chapters/2/script-ch2_6.rpy:401 П-почему?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "П-почему?" timeout 60.0
        assert "П-почему?"
    testcase d_1077:
        description "chapters/2/script-ch2_6.rpy:404 Да просто кажется свежим и вкусным… А какая "
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Да просто молоко парное, вкусное, наверное… А что ещё?" timeout 60.0
        assert "Да просто молоко парное, вкусное, наверное… А что ещё?"
    testcase d_1078:
        description "chapters/2/script-ch2_6.rpy:407 Нет."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_1079:
        description "chapters/2/script-ch2_6.rpy:410 Почему нельзя!?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Почему нельзя!?" timeout 60.0
        assert "Почему нельзя!?"
    testcase d_1080:
        description "chapters/2/script-ch2_6.rpy:412 Тебе-то не отолью. Я же у хозяев фермы специ"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Мне и самой-то в самый раз. Я ведь за этим молоком специально к хозяевам фермы ходила, просила!" timeout 60.0
        assert "Мне и самой-то в самый раз. Я ведь за этим молоком специально к хозяевам фермы ходила, просила!"
    testcase d_1081:
        description "chapters/2/script-ch2_6.rpy:415 Чё… ну ладно, понятно."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Эх… Ну ладно, ничего не поделаешь." timeout 60.0
        assert "Эх… Ну ладно, ничего не поделаешь."
    testcase d_1082:
        description "chapters/2/script-ch2_7.rpy:12 В любом случае! Я пью. Только смотрите!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "Так или иначе, я это молоко выпью! Вот увидишь, выпью!" timeout 60.0
        assert "Так или иначе, я это молоко выпью! Вот увидишь, выпью!"
    testcase d_1083:
        description "chapters/2/script-ch2_7.rpy:14 Увидите! Я вырасту так, что Кирхе и Сиеста н"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "Вот увидишь, я ещё так вырасту, что и Кирхе, и Сиесте до меня будет далеко!" timeout 60.0
        assert "Вот увидишь, я ещё так вырасту, что и Кирхе, и Сиесте до меня будет далеко!"
    testcase d_1084:
        description "chapters/2/script-ch2_7.rpy:15 Фух… И у Луизы трудности. За такое упрямство"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "Эх, и Луизе ведь тоже несладко… Вот за упорство я её уважаю, честное слово." timeout 60.0
        assert "Эх, и Луизе ведь тоже несладко… Вот за упорство я её уважаю, честное слово."
    testcase d_1085:
        description "chapters/2/script-ch2_7.rpy:17 Ладно, только не пей слишком много, а то рас"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "Ладно, только не переборщи, а то живот заболит." timeout 60.0
        assert "Ладно, только не переборщи, а то живот заболит."
    testcase d_1086:
        description "chapters/2/script-ch2_7.rpy:19 Нет! Раз решила — только вперёд!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "Нет! Раз решила — только вперёд!" timeout 60.0
        assert "Нет! Раз решила — только вперёд!"
    testcase d_1087:
        description "chapters/2/script-ch2_7.rpy:21 Даже если упаду — то лицом вперёд! Таков обы"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "А если и упаду, то только вперёд! Так уж заведено в доме Ла Вальер!" timeout 60.0
        assert "А если и упаду, то только вперёд! Так уж заведено в доме Ла Вальер!"
    testcase d_1088:
        description "chapters/2/script-ch2_7.rpy:22 Уже образ жизни в кредо превратила, слушай."
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "Ничего себе, уже и до семейных традиций дошло…" timeout 60.0
        assert "Ничего себе, уже и до семейных традиций дошло…"
    testcase d_1089:
        description "chapters/2/script-ch2_7.rpy:32 А, доброе утро, Сайто-сан."
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "А, доброе утро, Сайто-сан." timeout 60.0
        assert "А, доброе утро, Сайто-сан."
    testcase d_1090:
        description "chapters/2/script-ch2_7.rpy:35 Привет, Сиеста. Вот где ты."
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "Привет, Сиеста. Вот где ты." timeout 60.0
        assert "Привет, Сиеста. Вот где ты."
    testcase d_1091:
        description "chapters/2/script-ch2_7.rpy:37 Сегодня на работе много дела?"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "У тебя сегодня много работы?" timeout 60.0
        assert "У тебя сегодня много работы?"
    testcase d_1092:
        description "chapters/2/script-ch2_7.rpy:39 Нет. Сегодня у меня выходной, я подумала поп"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "Нет, мне дали выходной. Вот я и решила испечь что-нибудь сладкое." timeout 60.0
        assert "Нет, мне дали выходной. Вот я и решила испечь что-нибудь сладкое."
    testcase d_1093:
        description "chapters/2/script-ch2_7.rpy:42 Ишь ты, в духе Сиесты. Ну и что печёшь?"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "Ха, узнаю тебя, Сиеста! Ну и что испечёшь?" timeout 60.0
        assert "Ха, узнаю тебя, Сиеста! Ну и что испечёшь?"
    testcase d_1094:
        description "chapters/2/script-ch2_7.rpy:44 Сегодня, пожалуй, испеку печенье."
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "Сегодня, пожалуй, испеку печенье." timeout 60.0
        assert "Сегодня, пожалуй, испеку печенье."
    testcase d_1095:
        description "chapters/2/script-ch2_7.rpy:47 Печенье, ага. Угу-угу — из печи свежее арома"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "Печенье? М-м, как же оно пахнет, когда только из печи! А вкусное-то какое!" timeout 60.0
        assert "Печенье? М-м, как же оно пахнет, когда только из печи! А вкусное-то какое!"
    testcase d_1096:
        description "chapters/2/script-ch2_7.rpy:50 А, точно. Сайто-сан, не хотите ли вместе исп"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "А, точно. Сайто-сан, не хотите ли вместе испечь печенье?" timeout 60.0
        assert "А, точно. Сайто-сан, не хотите ли вместе испечь печенье?"
    testcase d_1097:
        description "chapters/2/script-ch2_7.rpy:53 А? Мне тоже?"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "А? И я?" timeout 60.0
        assert "А? И я?"
    testcase d_1098:
        description "chapters/2/script-ch2_7.rpy:55 Да. Забавно будет точно."
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "Да! Вот увидите, будет весело!" timeout 60.0
        assert "Да! Вот увидите, будет весело!"
    testcase d_1099:
        description "chapters/2/script-ch2_7.rpy:57 Ну, пожалуй…"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "Ну, пожалуй…" timeout 60.0
        assert "Ну, пожалуй…"
    testcase d_1100:
        description "chapters/2/script-ch2_7.rpy:70 Не, я лучше воздержусь."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "Не, я лучше воздержусь." timeout 60.0
        assert "Не, я лучше воздержусь."
    testcase d_1101:
        description "chapters/2/script-ch2_7.rpy:73 Неужели нельзя…?"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "Вы… не хотите?" timeout 60.0
        assert "Вы… не хотите?"
    testcase d_1102:
        description "chapters/2/script-ch2_7.rpy:77 Ценю предложение, но я тебе только помехой б"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "Спасибо, конечно, но я тебе только мешать буду, Сиеста." timeout 60.0
        assert "Спасибо, конечно, но я тебе только мешать буду, Сиеста."
    testcase d_1103:
        description "chapters/2/script-ch2_7.rpy:80 Э-эм, я ведь ничего особенного не умею, а вы"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "Ну… Я ведь ничего сложного не готовлю. Уверена, и для вас найдётся дело, Сайто-сан!" timeout 60.0
        assert "Ну… Я ведь ничего сложного не готовлю. Уверена, и для вас найдётся дело, Сайто-сан!"
    testcase d_1104:
        description "chapters/2/script-ch2_7.rpy:83 Хм… верно-то. Ладно, попробуем."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "М-м… Ну да, пожалуй. Ладно, давай попробуем." timeout 60.0
        assert "М-м… Ну да, пожалуй. Ладно, давай попробуем."
    testcase d_1105:
        description "chapters/2/script-ch2_7.rpy:86 Вот именно. Давайте вместе."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "Вот именно. Давайте вместе." timeout 60.0
        assert "Вот именно. Давайте вместе."
    testcase d_1106:
        description "chapters/2/script-ch2_7.rpy:93 Звучит занятно — давай."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_join")
        advance until "Давай, будет весело!" timeout 60.0
        assert "Давай, будет весело!"
    testcase d_1107:
        description "chapters/2/script-ch2_7.rpy:96 Правда?!"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_join")
        advance until "Правда?!" timeout 60.0
        assert "Правда?!"
    testcase d_1108:
        description "chapters/2/script-ch2_7.rpy:99 Ну, я на кухне ни бельмеса, так что, возможн"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_join")
        advance until "Только я в готовке ни бельмеса. Как бы от меня одних помех не вышло." timeout 60.0
        assert "Только я в готовке ни бельмеса. Как бы от меня одних помех не вышло."
    testcase d_1109:
        description "chapters/2/script-ch2_7.rpy:101 Ни в коем случае. Давайте стараться вместе, "
        $ qa_reset_state()
        run Jump("ch2_7_siesta_join")
        advance until "Да что вы! Мы с вами вдвоём справимся!" timeout 60.0
        assert "Да что вы! Мы с вами вдвоём справимся!"
    testcase d_1110:
        description "chapters/2/script-ch2_7.rpy:104 Ага."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_join")
        advance until "Ага." timeout 60.0
        assert "Ага."
    testcase d_1111:
        description "chapters/2/script-ch2_7.rpy:111 Э-э… Значит, я отвечаю за дегустацию."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "Э-э… Значит, я отвечаю за дегустацию." timeout 60.0
        assert "Э-э… Значит, я отвечаю за дегустацию."
    testcase d_1112:
        description "chapters/2/script-ch2_7.rpy:114 Так…? Как жаль."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "Вот… как? Жаль." timeout 60.0
        assert "Вот… как? Жаль."
    testcase d_1113:
        description "chapters/2/script-ch2_7.rpy:117 А я думала, мы с Сайто-саном будем печь пече"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "А я-то думала, мы с вами вместе испечём печенье, Сайто-сан…" timeout 60.0
        assert "А я-то думала, мы с вами вместе испечём печенье, Сайто-сан…"
    testcase d_1114:
        description "chapters/2/script-ch2_7.rpy:120 Н-нет, ну, я же готовить не умею и всё такое"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "Н-нет, ну, я же готовить не умею и всё такое…" timeout 60.0
        assert "Н-нет, ну, я же готовить не умею и всё такое…"
    testcase d_1115:
        description "chapters/2/script-ch2_7.rpy:122 Тянет-потянет…"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "(Дуется…)" timeout 60.0
        assert "(Дуется…)"
    testcase d_1116:
        description "chapters/2/script-ch2_7.rpy:125 …"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1117:
        description "chapters/2/script-ch2_7.rpy:127 Тянет-потянет…"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "(Дуется…)" timeout 60.0
        assert "(Дуется…)"
    testcase d_1118:
        description "chapters/2/script-ch2_7.rpy:130 Ладно. Я тоже помогу."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "Ладно. Я тоже помогу." timeout 60.0
        assert "Ладно. Я тоже помогу."
    testcase d_1119:
        description "chapters/2/script-ch2_7.rpy:133 Правда? Тогда давайте вместе!"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "Правда? Тогда давайте вместе!" timeout 60.0
        assert "Правда? Тогда давайте вместе!"
    testcase d_1120:
        description "chapters/2/script-ch2_7.rpy:135 Блин — Сиеста меня только что подставила?"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "Стоп… Сиеста меня что, вокруг пальца обвела?" timeout 60.0
        assert "Стоп… Сиеста меня что, вокруг пальца обвела?"
    testcase d_1121:
        description "chapters/2/script-ch2_7.rpy:142 Тогда, пожалуйста, разотрите это масло до мя"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Тогда разотрите, пожалуйста, масло, чтобы оно стало мягким, как крем. А я пока подготовлю муку." timeout 60.0
        assert "Тогда разотрите, пожалуйста, масло, чтобы оно стало мягким, как крем. А я пока подготовлю муку."
    testcase d_1122:
        description "chapters/2/script-ch2_7.rpy:144 Мм, понял."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Мм, понял." timeout 60.0
        assert "Мм, понял."
    testcase d_1123:
        description "chapters/2/script-ch2_7.rpy:147 …Мм. Дело непростое."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "…Мм. Дело непростое." timeout 60.0
        assert "…Мм. Дело непростое."
    testcase d_1124:
        description "chapters/2/script-ch2_7.rpy:150 Готово?"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Готово?" timeout 60.0
        assert "Готово?"
    testcase d_1125:
        description "chapters/2/script-ch2_7.rpy:153 А, да. В общем, да."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "А, да. В общем, да." timeout 60.0
        assert "А, да. В общем, да."
    testcase d_1126:
        description "chapters/2/script-ch2_7.rpy:155 Дальше добавьте сахар и желток и снова хорош"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Теперь добавим сахар и яичный желток. Снова всё хорошенько перемешайте." timeout 60.0
        assert "Теперь добавим сахар и яичный желток. Снова всё хорошенько перемешайте."
    testcase d_1127:
        description "chapters/2/script-ch2_7.rpy:157 Сначала сахар, а когда хорошо перемешается —"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Сначала сахар. А когда хорошенько размешаете, добавьте желток." timeout 60.0
        assert "Сначала сахар. А когда хорошенько размешаете, добавьте желток."
    testcase d_1128:
        description "chapters/2/script-ch2_7.rpy:160 Принято!"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Принято!" timeout 60.0
        assert "Принято!"
    testcase d_1129:
        description "chapters/2/script-ch2_7.rpy:162 Ещё не печётся, а уже неплохо пахнет."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Ещё и в печь не ставили, а уже вкусно пахнет." timeout 60.0
        assert "Ещё и в печь не ставили, а уже вкусно пахнет."
    testcase d_1130:
        description "chapters/2/script-ch2_7.rpy:165 Как?"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Ну, как там?" timeout 60.0
        assert "Ну, как там?"
    testcase d_1131:
        description "chapters/2/script-ch2_7.rpy:167 Кажется, размешал."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Кажется, размешал." timeout 60.0
        assert "Кажется, размешал."
    testcase d_1132:
        description "chapters/2/script-ch2_7.rpy:169 Ну-ка, ну-ка."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Ну-ка, ну-ка." timeout 60.0
        assert "Ну-ка, ну-ка."
    testcase d_1133:
        description "chapters/2/script-ch2_7.rpy:171 …Да, так сойдёт."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "…Да, вот так в самый раз." timeout 60.0
        assert "…Да, вот так в самый раз."
    testcase d_1134:
        description "chapters/2/script-ch2_7.rpy:173 Тогда я сама всыплю муку и перемешаю."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Тогда я сама всыплю муку и перемешаю." timeout 60.0
        assert "Тогда я сама всыплю муку и перемешаю."
    testcase d_1135:
        description "chapters/2/script-ch2_7.rpy:175 Ага, на тебя."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Ага, дальше ты." timeout 60.0
        assert "Ага, дальше ты."
    testcase d_1136:
        description "chapters/2/script-ch2_7.rpy:177 Хорошо."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Хорошо." timeout 60.0
        assert "Хорошо."
    testcase d_1137:
        description "chapters/2/script-ch2_7.rpy:178 Мм-мм-мм. Как она проворно и ловко всё делае"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Вот это да… Как же у неё всё легко и ловко получается!" timeout 60.0
        assert "Вот это да… Как же у неё всё легко и ловко получается!"
    testcase d_1138:
        description "chapters/2/script-ch2_7.rpy:180 Теперь раскладываю тесто… и в духовку…"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Теперь раскладываю тесто… и в духовку…" timeout 60.0
        assert "Теперь раскладываю тесто… и в духовку…"
    testcase d_1139:
        description "chapters/2/script-ch2_7.rpy:182 Осталось дождаться, пока хорошо испечётся."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Осталось только подождать, пока печенье испечётся." timeout 60.0
        assert "Осталось только подождать, пока печенье испечётся."
    testcase d_1140:
        description "chapters/2/script-ch2_7.rpy:185 Не терпится дождаться готового."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Скорей бы уже попробовать!" timeout 60.0
        assert "Скорей бы уже попробовать!"
    testcase d_1141:
        description "chapters/2/script-ch2_7.rpy:187 Да."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_1142:
        description "chapters/2/script-ch2_7.rpy:190 Кажется, пора."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Кажется, пора." timeout 60.0
        assert "Кажется, пора."
    testcase d_1143:
        description "chapters/2/script-ch2_7.rpy:192 Ну-ка… Отлично!"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Ну-ка… Отлично!" timeout 60.0
        assert "Ну-ка… Отлично!"
    testcase d_1144:
        description "chapters/2/script-ch2_7.rpy:195 Дай гляну… Ишь ты… хорошо пахнет."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Дай гляну… Ишь ты… хорошо пахнет." timeout 60.0
        assert "Дай гляну… Ишь ты… хорошо пахнет."
    testcase d_1145:
        description "chapters/2/script-ch2_7.rpy:197 Сайто-сан, пробуйте."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Сайто-сан, пробуйте." timeout 60.0
        assert "Сайто-сан, пробуйте."
    testcase d_1146:
        description "chapters/2/script-ch2_7.rpy:199 Что ж, без церемоний."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Ну, уговаривать меня не надо!" timeout 60.0
        assert "Ну, уговаривать меня не надо!"
    testcase d_1147:
        description "chapters/2/script-ch2_7.rpy:202 Мм! Вкусно! Как и ожидалось от Сиесты — прав"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "М-м, вкуснотища! Сиеста, я так и знал, что у тебя получится!" timeout 60.0
        assert "М-м, вкуснотища! Сиеста, я так и знал, что у тебя получится!"
    testcase d_1148:
        description "chapters/2/script-ch2_7.rpy:205 Спасибо… Уверена, всё вышло потому, что вы б"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Спасибо… Уверена, всё вышло потому, что вы были рядом, Сайто-сан." timeout 60.0
        assert "Спасибо… Уверена, всё вышло потому, что вы были рядом, Сайто-сан."
    testcase d_1149:
        description "chapters/2/script-ch2_7.rpy:208 Да нет, по сути я тут ничего полезного не сд"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Да какой там, от меня и толку-то не было. А печенье и правда вкусное!" timeout 60.0
        assert "Да какой там, от меня и толку-то не было. А печенье и правда вкусное!"
    testcase d_1150:
        description "chapters/2/script-ch2_7.rpy:210 Уфуфу, ешьте сколько угодно."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Хи-хи, угощайтесь, не стесняйтесь!" timeout 60.0
        assert "Хи-хи, угощайтесь, не стесняйтесь!"
    testcase d_1151:
        description "chapters/2/script-ch2_7.rpy:212 Жалко, если съем один. Давай вместе, Сиеста."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Что ж я один-то всё съем? Давай и ты, Сиеста!" timeout 60.0
        assert "Что ж я один-то всё съем? Давай и ты, Сиеста!"
    testcase d_1152:
        description "chapters/2/script-ch2_7.rpy:214 А, да!"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "А, да!" timeout 60.0
        assert "А, да!"
    testcase d_1153:
        description "chapters/2/script-ch2_7.rpy:223 Эй, Табита — сегодня хорошая погода. Не пойт"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Слушай, Табита, погода-то какая! Может, выберемся куда-нибудь для разнообразия?" timeout 60.0
        assert "Слушай, Табита, погода-то какая! Может, выберемся куда-нибудь для разнообразия?"
    testcase d_1154:
        description "chapters/2/script-ch2_7.rpy:226 …У меня уже в планах."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…Я и собиралась." timeout 60.0
        assert "…Я и собиралась."
    testcase d_1155:
        description "chapters/2/script-ch2_7.rpy:229 …Что?! Табита выходит на улицу!?"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…Что?! Табита, ты сама собралась куда-то пойти?!" timeout 60.0
        assert "…Что?! Табита, ты сама собралась куда-то пойти?!"
    testcase d_1156:
        description "chapters/2/script-ch2_7.rpy:231 …"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1157:
        description "chapters/2/script-ch2_7.rpy:234 А, нет, я не говорю, что странно выходить. П"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Да нет, я же не говорю, что это странно! Просто я сам пришёл тебя позвать, а ты меня уже опередила…" timeout 60.0
        assert "Да нет, я же не говорю, что это странно! Просто я сам пришёл тебя позвать, а ты меня уже опередила…"
    testcase d_1158:
        description "chapters/2/script-ch2_7.rpy:237 Да ладно. И куда идёшь? Могу составить компа"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Да ладно. И куда идёшь? Могу составить компанию." timeout 60.0
        assert "Да ладно. И куда идёшь? Могу составить компанию."
    testcase d_1159:
        description "chapters/2/script-ch2_7.rpy:240 …В город, купить книги."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…В город, купить книги." timeout 60.0
        assert "…В город, купить книги."
    testcase d_1160:
        description "chapters/2/script-ch2_7.rpy:243 А… прости, всё как раз объяснилось."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "А… Прости, теперь всё понятно." timeout 60.0
        assert "А… Прости, теперь всё понятно."
    testcase d_1161:
        description "chapters/2/script-ch2_7.rpy:245 …Поэтому сегодня я не могу пойти."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…Так что сегодня я с тобой не смогу." timeout 60.0
        assert "…Так что сегодня я с тобой не смогу."
    testcase d_1162:
        description "chapters/2/script-ch2_7.rpy:248 Ха-ха-ха. Ну, раз так — я хоть сумки подержу"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Ха-ха! Тогда давай я тебе хоть книги помогу донести." timeout 60.0
        assert "Ха-ха! Тогда давай я тебе хоть книги помогу донести."
    testcase d_1163:
        description "chapters/2/script-ch2_7.rpy:250 …Ты не против?"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…Ты не против?" timeout 60.0
        assert "…Ты не против?"
    testcase d_1164:
        description "chapters/2/script-ch2_7.rpy:252 Конечно, это ерунда."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Конечно, это ерунда." timeout 60.0
        assert "Конечно, это ерунда."
    testcase d_1165:
        description "chapters/2/script-ch2_7.rpy:254 …Только их станет довольно тяжело носить."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…Только будет довольно тяжело." timeout 60.0
        assert "…Только будет довольно тяжело."
    testcase d_1166:
        description "chapters/2/script-ch2_7.rpy:257 Э-э… насколько?"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Э-э… насколько?" timeout 60.0
        assert "Э-э… насколько?"
    testcase d_1167:
        description "chapters/2/script-ch2_7.rpy:259 …Обычно я беру столько, сколько влезет в сум"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…Обычно я беру столько, сколько влезет в сумку." timeout 60.0
        assert "…Обычно я беру столько, сколько влезет в сумку."
    testcase d_1168:
        description "chapters/2/script-ch2_7.rpy:262 А, такое я уж точно потащу. Не переживай, по"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Да столько даже я унесу! Не волнуйся, положись на меня!" timeout 60.0
        assert "Да столько даже я унесу! Не волнуйся, положись на меня!"
    testcase d_1169:
        description "chapters/2/script-ch2_7.rpy:264 …Ладно. Прошу."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…Ладно. Рассчитываю на тебя." timeout 60.0
        assert "…Ладно. Рассчитываю на тебя."
    testcase d_1170:
        description "chapters/2/script-ch2_7.rpy:266 Принято-принято."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Принято-принято." timeout 60.0
        assert "Принято-принято."
    testcase d_1171:
        description "chapters/2/script-ch2_7.rpy:269 Фух, как всегда шумно. Итак, в какую сторону"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Уф, шумно тут, как всегда. А где книжная лавка?" timeout 60.0
        assert "Уф, шумно тут, как всегда. А где книжная лавка?"
    testcase d_1172:
        description "chapters/2/script-ch2_7.rpy:271 …Сюда."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…Сюда." timeout 60.0
        assert "…Сюда."
    testcase d_1173:
        description "chapters/2/script-ch2_7.rpy:273 Ок. Поехали."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Ладно, идём!" timeout 60.0
        assert "Ладно, идём!"
    testcase d_1174:
        description "chapters/2/script-ch2_7.rpy:276 …За этим углом."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…За этим углом." timeout 60.0
        assert "…За этим углом."
    testcase d_1175:
        description "chapters/2/script-ch2_7.rpy:278 Ну-ка."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Ну-ка." timeout 60.0
        assert "Ну-ка."
    testcase d_1176:
        description "chapters/2/script-ch2_7.rpy:280 Вот это, где вывеска висит?"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Вот эта лавка, с табличкой у входа?" timeout 60.0
        assert "Вот эта лавка, с табличкой у входа?"
    testcase d_1177:
        description "chapters/2/script-ch2_7.rpy:282 …Вывеска?"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…С табличкой?" timeout 60.0
        assert "…С табличкой?"
    testcase d_1178:
        description "chapters/2/script-ch2_7.rpy:285 Там что-то написано. Только прочитать не мог"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Там что-то написано. Только прочитать не могу." timeout 60.0
        assert "Там что-то написано. Только прочитать не могу."
    testcase d_1179:
        description "chapters/2/script-ch2_7.rpy:286 …"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1180:
        description "chapters/2/script-ch2_7.rpy:289 Что там написано?"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Что там написано?" timeout 60.0
        assert "Что там написано?"
    testcase d_1181:
        description "chapters/2/script-ch2_7.rpy:292 …«Сегодня закрыто»."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…«Сегодня закрыто»." timeout 60.0
        assert "…«Сегодня закрыто»."
    testcase d_1182:
        description "chapters/2/script-ch2_7.rpy:297 …Магазин закрыт."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…Магазин закрыт." timeout 60.0
        assert "…Магазин закрыт."
    testcase d_1183:
        description "chapters/2/script-ch2_7.rpy:299 Здорово. Везёт же."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Вот не повезло-то…" timeout 60.0
        assert "Вот не повезло-то…"
    testcase d_1184:
        description "chapters/2/script-ch2_7.rpy:300 …"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1185:
        description "chapters/2/script-ch2_7.rpy:301 Ваа, Табита расстроена так, что видно невоор"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Надо же, у Табиты прямо на лице написано, как она расстроилась. До чего же она, видно, ждала этой поездки…" timeout 60.0
        assert "Надо же, у Табиты прямо на лице написано, как она расстроилась. До чего же она, видно, ждала этой поездки…"
    testcase d_1186:
        description "chapters/2/script-ch2_7.rpy:314 Бывает и так."
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "Бывает и такое." timeout 60.0
        assert "Бывает и такое."
    testcase d_1187:
        description "chapters/2/script-ch2_7.rpy:315 …"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1188:
        description "chapters/2/script-ch2_7.rpy:317 Ну, не будешь же ты покупать книги только се"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "Ну, за книгами ведь необязательно именно сегодня идти. Придёшь в другой раз." timeout 60.0
        assert "Ну, за книгами ведь необязательно именно сегодня идти. Придёшь в другой раз."
    testcase d_1189:
        description "chapters/2/script-ch2_7.rpy:319 …Нет гарантии, что нужная книга дождётся до "
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "…К тому времени книгу, которая мне нужна, уже могут раскупить." timeout 60.0
        assert "…К тому времени книгу, которая мне нужна, уже могут раскупить."
    testcase d_1190:
        description "chapters/2/script-ch2_7.rpy:322 Угх. Верно, но…"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "М-да. Оно, конечно, так, но…" timeout 60.0
        assert "М-да. Оно, конечно, так, но…"
    testcase d_1191:
        description "chapters/2/script-ch2_7.rpy:324 …"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1192:
        description "chapters/2/script-ch2_7.rpy:325 …"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1193:
        description "chapters/2/script-ch2_7.rpy:328 А, вот что: в следующий раз я тихонько сбега"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "Слушай, давай я как-нибудь тайком сюда сбегаю. Ты только скажи, как книга называется, а я её тебе куплю." timeout 60.0
        assert "Слушай, давай я как-нибудь тайком сюда сбегаю. Ты только скажи, как книга называется, а я её тебе куплю."
    testcase d_1194:
        description "chapters/2/script-ch2_7.rpy:331 …Ты правда не против?"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "…Ты правда не против?" timeout 60.0
        assert "…Ты правда не против?"
    testcase d_1195:
        description "chapters/2/script-ch2_7.rpy:333 А, да. Как-нибудь устрою."
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "А, да. Как-нибудь устрою." timeout 60.0
        assert "А, да. Как-нибудь устрою."
    testcase d_1196:
        description "chapters/2/script-ch2_7.rpy:336 …Спасибо."
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "…Спасибо." timeout 60.0
        assert "…Спасибо."
    testcase d_1197:
        description "chapters/2/script-ch2_7.rpy:343 Я тебя угощу."
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "Я тебя угощу." timeout 60.0
        assert "Я тебя угощу."
    testcase d_1198:
        description "chapters/2/script-ch2_7.rpy:348 Э-э, ну, погода-то отличная, и наверняка пер"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "Ну, это… В такой-то погожий денёк тебе небось уже пить хочется?" timeout 60.0
        assert "Ну, это… В такой-то погожий денёк тебе небось уже пить хочется?"
    testcase d_1199:
        description "chapters/2/script-ch2_7.rpy:350 Там у лотка продают сок, сбегаю принесу."
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "Вон там с лотка сок продают. Я сбегаю куплю." timeout 60.0
        assert "Вон там с лотка сок продают. Я сбегаю куплю."
    testcase d_1200:
        description "chapters/2/script-ch2_7.rpy:353 А…"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "А…" timeout 60.0
        assert "А…"
    testcase d_1201:
        description "chapters/2/script-ch2_7.rpy:356 На, извини, что заставил ждать. Это твоё, Та"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "На, извини, что заставил ждать. Это твоё, Табита." timeout 60.0
        assert "На, извини, что заставил ждать. Это твоё, Табита."
    testcase d_1202:
        description "chapters/2/script-ch2_7.rpy:357 …"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1203:
        description "chapters/2/script-ch2_7.rpy:360 А, кстати, это какой сок? Меню прочитать не "
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "Кстати, а что это за сок? Я же меню прочитать не смог, вот и взял наугад. Надеюсь, ничего?.." timeout 60.0
        assert "Кстати, а что это за сок? Я же меню прочитать не смог, вот и взял наугад. Надеюсь, ничего?.."
    testcase d_1204:
        description "chapters/2/script-ch2_7.rpy:362 …Это сок дикого винограда."
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "…Это сок дикого винограда." timeout 60.0
        assert "…Это сок дикого винограда."
    testcase d_1205:
        description "chapters/2/script-ch2_7.rpy:365 Дикий виноград, ага. А что у тебя?"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "Дикий виноград, ага. А что у тебя?" timeout 60.0
        assert "Дикий виноград, ага. А что у тебя?"
    testcase d_1206:
        description "chapters/2/script-ch2_7.rpy:367 …А это сок брусники."
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "…А у меня брусничный." timeout 60.0
        assert "…А у меня брусничный."
    testcase d_1207:
        description "chapters/2/script-ch2_7.rpy:369 Ишь ты… Не знаю я, что за брусника такая… Да"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "Надо же… Понятия не имею, что это за брусника такая… Ну да ладно, попробуем!" timeout 60.0
        assert "Надо же… Понятия не имею, что это за брусника такая… Ну да ладно, попробуем!"
    testcase d_1208:
        description "chapters/2/script-ch2_7.rpy:372 Пф — кислый, но вкусный."
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "Ух! Кисло, зато вкусно!" timeout 60.0
        assert "Ух! Кисло, зато вкусно!"
    testcase d_1209:
        description "chapters/2/script-ch2_7.rpy:376 …"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1210:
        description "chapters/2/script-ch2_7.rpy:380 Мм? Что такое?"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "Мм? Что такое?" timeout 60.0
        assert "Мм? Что такое?"
    testcase d_1211:
        description "chapters/2/script-ch2_7.rpy:383 …Ничего."
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "…Ничего." timeout 60.0
        assert "…Ничего."
    testcase d_1212:
        description "chapters/2/script-ch2_8.rpy:14 Давай обойдём и другие места."
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "Давай и в другие лавки заглянем, не только в книжную." timeout 60.0
        assert "Давай и в другие лавки заглянем, не только в книжную."
    testcase d_1213:
        description "chapters/2/script-ch2_8.rpy:16 …Меня интересует только книжный."
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "…Меня интересует только книжный." timeout 60.0
        assert "…Меня интересует только книжный."
    testcase d_1214:
        description "chapters/2/script-ch2_8.rpy:19 Да ладно. В такой день можно и по витринам п"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "Я так и думал. Но раз уж мы здесь, как насчёт небольшого шопинга? Можно ведь и просто поглазеть." timeout 60.0
        assert "Я так и думал. Но раз уж мы здесь, как насчёт небольшого шопинга? Можно ведь и просто поглазеть."
    testcase d_1215:
        description "chapters/2/script-ch2_8.rpy:22 …Вин-дау… что?"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "…Шо… чего?" timeout 60.0
        assert "…Шо… чего?"
    testcase d_1216:
        description "chapters/2/script-ch2_8.rpy:25 А? Э-э…"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "А? Э-э…" timeout 60.0
        assert "А? Э-э…"
    testcase d_1217:
        description "chapters/2/script-ch2_8.rpy:28 Это слово из моей страны — значит, пройтись "
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "У нас так называют поход по магазинам. Вот ходишь, смотришь, что продают… А покупать вовсе не обязательно." timeout 60.0
        assert "У нас так называют поход по магазинам. Вот ходишь, смотришь, что продают… А покупать вовсе не обязательно."
    testcase d_1218:
        description "chapters/2/script-ch2_8.rpy:30 …Мне всё равно."
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "…Я не против." timeout 60.0
        assert "…Я не против."
    testcase d_1219:
        description "chapters/2/script-ch2_8.rpy:32 Хорошо, тогда погуляем."
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "Хорошо, тогда погуляем." timeout 60.0
        assert "Хорошо, тогда погуляем."
    testcase d_1220:
        description "chapters/2/script-ch2_8.rpy:39 Ну как? Настроение поднялось?"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "Ну как? Настроение поднялось?" timeout 60.0
        assert "Ну как? Настроение поднялось?"
    testcase d_1221:
        description "chapters/2/script-ch2_8.rpy:41 …"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_1222:
        description "chapters/2/script-ch2_8.rpy:43 Понятно. Рад."
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "Вот и хорошо." timeout 60.0
        assert "Вот и хорошо."
    testcase d_1223:
        description "chapters/2/script-ch2_8.rpy:45 И что дальше? Ещё погуляем?"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "И что дальше? Ещё погуляем?" timeout 60.0
        assert "И что дальше? Ещё погуляем?"
    testcase d_1224:
        description "chapters/2/script-ch2_8.rpy:48 …Я сегодня домой."
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "…На сегодня хватит. Я возвращаюсь." timeout 60.0
        assert "…На сегодня хватит. Я возвращаюсь."
    testcase d_1225:
        description "chapters/2/script-ch2_8.rpy:50 Понятно… Ну, дело в том."
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "Ясно… Слушай, я вот что хотел сказать…" timeout 60.0
        assert "Ясно… Слушай, я вот что хотел сказать…"
    testcase d_1226:
        description "chapters/2/script-ch2_8.rpy:53 Жаль, что с книгой не вышло, но не стоит сли"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "Жаль, что с книгой не вышло, но не стоит слишком уж горевать." timeout 60.0
        assert "Жаль, что с книгой не вышло, но не стоит слишком уж горевать."
    testcase d_1227:
        description "chapters/2/script-ch2_8.rpy:56 …Понимаю. И вообще, сегодня было весело."
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "…Понимаю. И вообще, сегодня было весело." timeout 60.0
        assert "…Понимаю. И вообще, сегодня было весело."
    testcase d_1228:
        description "chapters/2/script-ch2_8.rpy:59 А? Рад. Ну что ж, вернёмся в академию."
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "Да? Ну и здорово. Тогда пошли обратно в Академию." timeout 60.0
        assert "Да? Ну и здорово. Тогда пошли обратно в Академию."
    testcase d_1229:
        description "chapters/2/script-ch2_8.rpy:62 …Да."
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "…Да." timeout 60.0
        assert "…Да."
    testcase d_1230:
        description "chapters/2/script-ch2_8.rpy:72 Кирхе, ты тут?"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Кирхе, ты тут?" timeout 60.0
        assert "Кирхе, ты тут?"
    testcase d_1231:
        description "chapters/2/script-ch2_8.rpy:76 Тууут. И что такое?"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Ту-ут. Тебе чего?" timeout 60.0
        assert "Ту-ут. Тебе чего?"
    testcase d_1232:
        description "chapters/2/script-ch2_8.rpy:79 …Кажется, ты как-то не в духе. Что случилось"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "…Кажется, ты как-то не в духе. Что случилось?" timeout 60.0
        assert "…Кажется, ты как-то не в духе. Что случилось?"
    testcase d_1233:
        description "chapters/2/script-ch2_8.rpy:81 Жааарко! Ну и жара. И ветра совсем нет…"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Жа-а-арко! Что за пекло такое? Хоть бы ветерок подул…" timeout 60.0
        assert "Жа-а-арко! Что за пекло такое? Хоть бы ветерок подул…"
    testcase d_1234:
        description "chapters/2/script-ch2_8.rpy:83 Кирхе, тебе жара не по нраву? Кирхе Обжигающ"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Ты не выносишь жару? А как же «Кирхе Обжигающая»?" timeout 60.0
        assert "Ты не выносишь жару? А как же «Кирхе Обжигающая»?"
    testcase d_1235:
        description "chapters/2/script-ch2_8.rpy:86 Совсем не могу. Ах, разве нет какого-нибудь "
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Терпеть не могу. Ах, где бы нам найти местечко попрохладнее?" timeout 60.0
        assert "Терпеть не могу. Ах, где бы нам найти местечко попрохладнее?"
    testcase d_1236:
        description "chapters/2/script-ch2_8.rpy:89 Хм. Было ли где-нибудь…?"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Хм… Где же у нас прохладно?.." timeout 60.0
        assert "Хм… Где же у нас прохладно?.."
    testcase d_1237:
        description "chapters/2/script-ch2_8.rpy:92 …Точно, решила!!"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "…Точно! Решено!" timeout 60.0
        assert "…Точно! Решено!"
    testcase d_1238:
        description "chapters/2/script-ch2_8.rpy:94 А? Значит, есть?"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "А? Значит, есть?" timeout 60.0
        assert "А? Значит, есть?"
    testcase d_1239:
        description "chapters/2/script-ch2_8.rpy:96 Если хочешь прохлады — озеро. Дорогой, поеде"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Где же ещё освежиться, как не на озере? Дорогой, пойдём на озеро!" timeout 60.0
        assert "Где же ещё освежиться, как не на озере? Дорогой, пойдём на озеро!"
    testcase d_1240:
        description "chapters/2/script-ch2_8.rpy:100 Озеро? Рядом что ли?"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Озеро? А что, здесь поблизости есть озеро?" timeout 60.0
        assert "Озеро? А что, здесь поблизости есть озеро?"
    testcase d_1241:
        description "chapters/2/script-ch2_8.rpy:102 Вот и договорились. Раз решили — поторопимся"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Да, так и поступим! Раз решили, надо спешить. Ну же, ну же, ну же!" timeout 60.0
        assert "Да, так и поступим! Раз решили, надо спешить. Ну же, ну же, ну же!"
    testcase d_1242:
        description "chapters/2/script-ch2_8.rpy:105 Погоди. И что мы будем на озере делать?"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Погоди. И что мы будем на озере делать?" timeout 60.0
        assert "Погоди. И что мы будем на озере делать?"
    testcase d_1243:
        description "chapters/2/script-ch2_8.rpy:108 Ну а что? Раз едем на озеро — дело только од"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Что за вопрос? На озеро ходят только за одним!" timeout 60.0
        assert "Что за вопрос? На озеро ходят только за одним!"
    testcase d_1244:
        description "chapters/2/script-ch2_8.rpy:110 А именно…?"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "А именно…?" timeout 60.0
        assert "А именно…?"
    testcase d_1245:
        description "chapters/2/script-ch2_8.rpy:124 Рыбалка!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "Рыбалка!" timeout 60.0
        assert "Рыбалка!"
    testcase d_1246:
        description "chapters/2/script-ch2_8.rpy:127 Почему сразу рыбалка?!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "Почему сразу рыбалка?!" timeout 60.0
        assert "Почему сразу рыбалка?!"
    testcase d_1247:
        description "chapters/2/script-ch2_8.rpy:131 А, не так?"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "А, не так?" timeout 60.0
        assert "А, не так?"
    testcase d_1248:
        description "chapters/2/script-ch2_8.rpy:133 В такой прекрасный день просидеть на солнце,"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "Хочешь, чтобы я в такую погоду сидела на самом солнцепёке и ждала, пока клюнет? Ещё чего!" timeout 60.0
        assert "Хочешь, чтобы я в такую погоду сидела на самом солнцепёке и ждала, пока клюнет? Ещё чего!"
    testcase d_1249:
        description "chapters/2/script-ch2_8.rpy:136 А, точно. Действительно жарко."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "А, точно. Жарковато будет." timeout 60.0
        assert "А, точно. Жарковато будет."
    testcase d_1250:
        description "chapters/2/script-ch2_8.rpy:139 И во-первых, ни у тебя, ни у меня нет снасте"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "Да и потом, Дорогой, ни у тебя, ни у меня даже снастей нет." timeout 60.0
        assert "Да и потом, Дорогой, ни у тебя, ни у меня даже снастей нет."
    testcase d_1251:
        description "chapters/2/script-ch2_8.rpy:142 Ха, точно подмечено!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "Ах да! А ведь и правда!" timeout 60.0
        assert "Ах да! А ведь и правда!"
    testcase d_1252:
        description "chapters/2/script-ch2_8.rpy:145 Раз едем на озеро — только и дела, что купат"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "Что ещё делать на озере? Купаться, конечно!" timeout 60.0
        assert "Что ещё делать на озере? Купаться, конечно!"
    testcase d_1253:
        description "chapters/2/script-ch2_8.rpy:147 О, это уже интересно."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "О, это уже интересно." timeout 60.0
        assert "О, это уже интересно."
    testcase d_1254:
        description "chapters/2/script-ch2_8.rpy:149 А, для порядка: ты ведь умеешь плавать, Доро"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "На всякий случай спрошу, Дорогой… Ты ведь умеешь плавать?" timeout 60.0
        assert "На всякий случай спрошу, Дорогой… Ты ведь умеешь плавать?"
    testcase d_1255:
        description "chapters/2/script-ch2_8.rpy:151 Думаю, плаваю как все."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "Думаю, плаваю как все." timeout 60.0
        assert "Думаю, плаваю как все."
    testcase d_1256:
        description "chapters/2/script-ch2_8.rpy:153 Хорошо. Скучно бы было, если бы ты остался о"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "Вот и хорошо, Дорогой. А то было бы скучно, если бы тебе пришлось одному сидеть на берегу." timeout 60.0
        assert "Вот и хорошо, Дорогой. А то было бы скучно, если бы тебе пришлось одному сидеть на берегу."
    testcase d_1257:
        description "chapters/2/script-ch2_8.rpy:161 Пошли купаться!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1051")
        advance until "Пошли купаться!" timeout 60.0
        assert "Пошли купаться!"
    testcase d_1258:
        description "chapters/2/script-ch2_8.rpy:164 Сразу к делу, как всегда."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1051")
        advance until "Вот и славно! Ты меня с полуслова понимаешь." timeout 60.0
        assert "Вот и славно! Ты меня с полуслова понимаешь."
    testcase d_1259:
        description "chapters/2/script-ch2_8.rpy:168 В том-то и дело. В жару лучше всего искупать"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1051")
        advance until "Ага. В жару лучше всего искупаться в море или в бассейне." timeout 60.0
        assert "Ага. В жару лучше всего искупаться в море или в бассейне."
    testcase d_1260:
        description "chapters/2/script-ch2_8.rpy:176 Приключение в тени!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "Романтика в тени деревьев!" timeout 60.0
        assert "Романтика в тени деревьев!"
    testcase d_1261:
        description "chapters/2/script-ch2_8.rpy:178 Ишь ты, это тоже может быть неплохо."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "А что, и это неплохая мысль." timeout 60.0
        assert "А что, и это неплохая мысль."
    testcase d_1262:
        description "chapters/2/script-ch2_8.rpy:181 А, правда?"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "А, правда?" timeout 60.0
        assert "А, правда?"
    testcase d_1263:
        description "chapters/2/script-ch2_8.rpy:182 Серьёзно ли она это…? Или со мной просто раз"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "Интересно, насколько она сейчас всерьёз?.. Или просто дразнит меня?" timeout 60.0
        assert "Интересно, насколько она сейчас всерьёз?.. Или просто дразнит меня?"
    testcase d_1264:
        description "chapters/2/script-ch2_8.rpy:185 Но раз уж едем на озеро — сначала надо искуп"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "Но раз уж идём на озеро, сперва надо искупаться!" timeout 60.0
        assert "Но раз уж идём на озеро, сперва надо искупаться!"
    testcase d_1265:
        description "chapters/2/script-ch2_8.rpy:187 …Ну да, верно."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "…Ну да, верно." timeout 60.0
        assert "…Ну да, верно."
    testcase d_1266:
        description "chapters/2/script-ch2_8.rpy:194 Ладно, идём на озеро купаться. А вот с приго"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Ладно, идём купаться на озеро. А собраться не надо?.." timeout 60.0
        assert "Ладно, идём купаться на озеро. А собраться не надо?.."
    testcase d_1267:
        description "chapters/2/script-ch2_8.rpy:196 Ни к чему. Идём как есть! Ну же, пошли!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Ни к чему. Идём как есть! Ну же, пошли!" timeout 60.0
        assert "Ни к чему. Идём как есть! Ну же, пошли!"
    testcase d_1268:
        description "chapters/2/script-ch2_8.rpy:199 Чтооо!?"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Что-о-о?!" timeout 60.0
        assert "Что-о-о?!"
    testcase d_1269:
        description "chapters/2/script-ch2_8.rpy:202 Ну же, ещё немного."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Ну же, ещё немного." timeout 60.0
        assert "Ну же, ещё немного."
    testcase d_1270:
        description "chapters/2/script-ch2_8.rpy:204 Прости, передохну. Ноги уже не несут."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Прости, передохну. Ноги уже не несут." timeout 60.0
        assert "Прости, передохну. Ноги уже не несут."
    testcase d_1271:
        description "chapters/2/script-ch2_8.rpy:207 Ну ты и растяпа, Дорогой. Я вперёд."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Ну и слабак же ты, Дорогой! Я пошла вперёд." timeout 60.0
        assert "Ну и слабак же ты, Дорогой! Я пошла вперёд."
    testcase d_1272:
        description "chapters/2/script-ch2_8.rpy:210 И правда ушла. Уж очень хотела поплавать."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "И правда ушла. Вот уж не терпелось ей искупаться." timeout 60.0
        assert "И правда ушла. Вот уж не терпелось ей искупаться."
    testcase d_1273:
        description "chapters/2/script-ch2_8.rpy:213 Вооот я!!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Эх, была не была!" timeout 60.0
        assert "Эх, была не была!"
    testcase d_1274:
        description "chapters/2/script-ch2_8.rpy:215 Ну же, Дорогой! Быстрее сюда!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Ну же, Дорогой! Быстрее сюда!" timeout 60.0
        assert "Ну же, Дорогой! Быстрее сюда!"
    testcase d_1275:
        description "chapters/2/script-ch2_8.rpy:217 Я-я не могу вот так «сейчас приду»! Кирхе, н"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Д-да как я к тебе подойду?! Кирхе, на тебе же ничего нет!" timeout 60.0
        assert "Д-да как я к тебе подойду?! Кирхе, на тебе же ничего нет!"
    testcase d_1276:
        description "chapters/2/script-ch2_8.rpy:219 Конечно нет — в одежде не купаются."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Конечно нет — в одежде не купаются." timeout 60.0
        assert "Конечно нет — в одежде не купаются."
    testcase d_1277:
        description "chapters/2/script-ch2_8.rpy:221 Д-да, вы правы, но…"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Д-да, вы правы, но…" timeout 60.0
        assert "Д-да, вы правы, но…"
    testcase d_1278:
        description "chapters/2/script-ch2_8.rpy:223 Ну-у, Дорогой…"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Ну-у, Дорогой…" timeout 60.0
        assert "Ну-у, Дорогой…"
    testcase d_1279:
        description "chapters/2/script-ch2_8.rpy:225 Ааа! Перестань так на меня наваливаться!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "А-а-а! Стой! Не подходи ко мне в таком виде!" timeout 60.0
        assert "А-а-а! Стой! Не подходи ко мне в таком виде!"
    testcase d_1280:
        description "chapters/2/script-ch2_8.rpy:227 А? Что такое? Вдруг присел на корточки."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "А? Что случилось? Ты чего это вдруг на корточки присел?" timeout 60.0
        assert "А? Что случилось? Ты чего это вдруг на корточки присел?"
    testcase d_1281:
        description "chapters/2/script-ch2_8.rpy:229 Ну это, случилось то, что бывает только с му"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Дело в том, что… произошло одно сугубо мужское явление." timeout 60.0
        assert "Дело в том, что… произошло одно сугубо мужское явление."
    testcase d_1282:
        description "chapters/2/script-ch2_8.rpy:231 А, это? Уфуфу, Дорогой, какой ты наивный. Ми"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "А, вот оно что! Хи-хи… До чего же ты неопытный, Дорогой. Какой милашка!" timeout 60.0
        assert "А, вот оно что! Хи-хи… До чего же ты неопытный, Дорогой. Какой милашка!"
    testcase d_1283:
        description "chapters/2/script-ch2_8.rpy:233 М-м-милый… Понятно."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "М-милашка… говорите?" timeout 60.0
        assert "М-милашка… говорите?"
    testcase d_1284:
        description "chapters/2/script-ch2_8.rpy:235 Совсем покраснел. Прямо съем!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Весь покраснел! Так бы тебя и съела!" timeout 60.0
        assert "Весь покраснел! Так бы тебя и съела!"
    testcase d_1285:
        description "chapters/2/script-ch2_8.rpy:237 Только не ешьте…"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Только не ешьте…" timeout 60.0
        assert "Только не ешьте…"
    testcase d_1286:
        description "chapters/2/script-ch2_8.rpy:246 А… Хирага-кун."
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until "А… Хирага-кун." timeout 60.0
        assert "А… Хирага-кун."
    testcase d_1287:
        description "chapters/2/script-ch2_8.rpy:250 Привет, Харуна… Похоже, ты что-то читала. Чт"
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until "Привет, Харуна… Ты что-то читала? А что, если не секрет?" timeout 60.0
        assert "Привет, Харуна… Ты что-то читала? А что, если не секрет?"
    testcase d_1288:
        description "chapters/2/script-ch2_8.rpy:253 Эм…"
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until "Эм…" timeout 60.0
        assert "Эм…"
    testcase d_1289:
        description "chapters/2/script-ch2_8.rpy:256 А, стой, дай я угадаю?"
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until "Погоди, дай угадаю!" timeout 60.0
        assert "Погоди, дай угадаю!"
    testcase d_1290:
        description "chapters/2/script-ch2_8.rpy:258 А-а…?"
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until "А-а…?" timeout 60.0
        assert "А-а…?"
    testcase d_1291:
        description "chapters/2/script-ch2_8.rpy:260 Итак, по-моему…"
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until "Так, дай подумать…" timeout 60.0
        assert "Так, дай подумать…"
    testcase d_1292:
        description "chapters/2/script-ch2_8.rpy:273 Дневник, разумеется."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "Держу пари, дневник!" timeout 60.0
        assert "Держу пари, дневник!"
    testcase d_1293:
        description "chapters/2/script-ch2_8.rpy:276 Нет, не то."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "Нет, не то." timeout 60.0
        assert "Нет, не то."
    testcase d_1294:
        description "chapters/2/script-ch2_8.rpy:279 Сумка у меня была, но я её потеряла, когда б"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "У меня ещё сумка была, но я её потеряла, когда убегала." timeout 60.0
        assert "У меня ещё сумка была, но я её потеряла, когда убегала."
    testcase d_1295:
        description "chapters/2/script-ch2_8.rpy:282 А-а так…"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "А-а… Понятно…" timeout 60.0
        assert "А-а… Понятно…"
    testcase d_1296:
        description "chapters/2/script-ch2_8.rpy:284 Кое-что осталось со мной, но теперь моё сокр"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "У меня ещё кое-какие вещи остались, но вот эта мне теперь дороже всего." timeout 60.0
        assert "У меня ещё кое-какие вещи остались, но вот эта мне теперь дороже всего."
    testcase d_1297:
        description "chapters/2/script-ch2_8.rpy:286 Это ученический справочник?"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "Это ученический справочник?" timeout 60.0
        assert "Это ученический справочник?"
    testcase d_1298:
        description "chapters/2/script-ch2_8.rpy:288 Мгм."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "Мгм." timeout 60.0
        assert "Мгм."
    testcase d_1299:
        description "chapters/2/script-ch2_8.rpy:295 Ученический справочник, разумеется."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1056")
        advance until "Знаю! Ученический справочник!" timeout 60.0
        assert "Знаю! Ученический справочник!"
    testcase d_1300:
        description "chapters/2/script-ch2_8.rpy:298 Точно. Он был в кармане формы, поэтому едва "
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1056")
        advance until "Угадал. Только потому и не потеряла, что он лежал в кармане школьной формы." timeout 60.0
        assert "Угадал. Только потому и не потеряла, что он лежал в кармане школьной формы."
    testcase d_1301:
        description "chapters/2/script-ch2_8.rpy:302 Сумка у меня была, но я её потеряла, когда б"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1056")
        advance until "У меня ещё сумка была, но я её потеряла, когда убегала." timeout 60.0
        assert "У меня ещё сумка была, но я её потеряла, когда убегала."
    testcase d_1302:
        description "chapters/2/script-ch2_8.rpy:305 А-а так…"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1056")
        advance until "А-а… Понятно…" timeout 60.0
        assert "А-а… Понятно…"
    testcase d_1303:
        description "chapters/2/script-ch2_8.rpy:312 Письмо от кого-нибудь, разумеется?"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "Тебе кто-то написал письмо?" timeout 60.0
        assert "Тебе кто-то написал письмо?"
    testcase d_1304:
        description "chapters/2/script-ch2_8.rpy:315 А-аа!? Н-нет, совсем не то!"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "Ч-что?! Н-нет, ты совсем не то подумал!" timeout 60.0
        assert "Ч-что?! Н-нет, ты совсем не то подумал!"
    testcase d_1305:
        description "chapters/2/script-ch2_8.rpy:317 А, не так? Я-то думал, любовное письмо от ко"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "Нет? А я-то думал, кто-то прислал тебе любовное письмо." timeout 60.0
        assert "Нет? А я-то думал, кто-то прислал тебе любовное письмо."
    testcase d_1306:
        description "chapters/2/script-ch2_8.rpy:320 Да нет же! Вот, вот он. Узнаёшь?"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "Да нет же! Вот, смотри. Узнаёшь?" timeout 60.0
        assert "Да нет же! Вот, смотри. Узнаёшь?"
    testcase d_1307:
        description "chapters/2/script-ch2_8.rpy:324 Ученический справочник? Ты его читала? И тут"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "Ученический справочник? Ты что, его читала? Даже здесь ты всё такая же прилежная ученица." timeout 60.0
        assert "Ученический справочник? Ты что, его читала? Даже здесь ты всё такая же прилежная ученица."
    testcase d_1308:
        description "chapters/2/script-ch2_8.rpy:327 Только дело не в этом."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "Только дело не в этом." timeout 60.0
        assert "Только дело не в этом."
    testcase d_1309:
        description "chapters/2/script-ch2_8.rpy:329 Сумка у меня была, но я её потеряла, когда б"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "У меня ещё сумка была, но я её потеряла, когда убегала." timeout 60.0
        assert "У меня ещё сумка была, но я её потеряла, когда убегала."
    testcase d_1310:
        description "chapters/2/script-ch2_8.rpy:332 Это моё единственное имущество… наверное?"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "Наверное, это всё, что у меня осталось…" timeout 60.0
        assert "Наверное, это всё, что у меня осталось…"
    testcase d_1311:
        description "chapters/2/script-ch2_8.rpy:334 Харуна…"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "Харуна…" timeout 60.0
        assert "Харуна…"
    testcase d_1312:
        description "chapters/2/script-ch2_8.rpy:341 Слова здесь понятны, но буквы я совсем не чи"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Здесь я со всеми могу спокойно разговаривать, а прочитать не могу ни слова." timeout 60.0
        assert "Здесь я со всеми могу спокойно разговаривать, а прочитать не могу ни слова."
    testcase d_1313:
        description "chapters/2/script-ch2_8.rpy:343 Как и я…"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Как и я…" timeout 60.0
        assert "Как и я…"
    testcase d_1314:
        description "chapters/2/script-ch2_8.rpy:345 Раньше я его не читала. А теперь — если не ч"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Раньше я в этот справочник и не заглядывала. А теперь, когда не читаю, мне страшно… Вдруг я со временем забуду японский?" timeout 60.0
        assert "Раньше я в этот справочник и не заглядывала. А теперь, когда не читаю, мне страшно… Вдруг я со временем забуду японский?"
    testcase d_1315:
        description "chapters/2/script-ch2_8.rpy:347 Понятно… Кстати, я и сам толком его не читал"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Понятно… Кстати, я и сам толком его не читал." timeout 60.0
        assert "Понятно… Кстати, я и сам толком его не читал."
    testcase d_1316:
        description "chapters/2/script-ch2_8.rpy:350 Ну-ка, тут было что-то смешное… Э-э… «Не нос"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Ну-ка, что тут у нас интересного? Так… «Не носить слишком броскую одежду»?" timeout 60.0
        assert "Ну-ка, что тут у нас интересного? Так… «Не носить слишком броскую одежду»?"
    testcase d_1317:
        description "chapters/2/script-ch2_8.rpy:352 Хи-хи. «По дороге в школу и из школы не отвл"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Хи-хи! «По дороге в школу и обратно никуда не заходить»!" timeout 60.0
        assert "Хи-хи! «По дороге в школу и обратно никуда не заходить»!"
    testcase d_1318:
        description "chapters/2/script-ch2_8.rpy:354 Тут и такое есть: «Учиться усердно и вести п"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "«Учитесь прилежно и соблюдайте режим дня». Надо же, и такое тут есть!" timeout 60.0
        assert "«Учитесь прилежно и соблюдайте режим дня». Надо же, и такое тут есть!"
    testcase d_1319:
        description "chapters/2/script-ch2_8.rpy:356 Тут и гимн школы, и болельщицкая песня."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Тут даже гимн школы и песня, которой мы поддерживали нашу команду." timeout 60.0
        assert "Тут даже гимн школы и песня, которой мы поддерживали нашу команду."
    testcase d_1320:
        description "chapters/2/script-ch2_8.rpy:358 Ой, я совсем не умею их петь."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Ой, да я ни одну из них не спою!" timeout 60.0
        assert "Ой, да я ни одну из них не спою!"
    testcase d_1321:
        description "chapters/2/script-ch2_8.rpy:360 Уфуфу."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Хи-хи." timeout 60.0
        assert "Хи-хи."
    testcase d_1322:
        description "chapters/2/script-ch2_8.rpy:362 Кстати, в школьном автомате кнопка справа вс"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Кстати, помнишь автомат в школе? Там же над крайней правой кнопкой вечно горело «Распродано», да?" timeout 60.0
        assert "Кстати, помнишь автомат в школе? Там же над крайней правой кнопкой вечно горело «Распродано», да?"
    testcase d_1323:
        description "chapters/2/script-ch2_8.rpy:364 Да-да! Всегда!"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Да-да! Всегда!" timeout 60.0
        assert "Да-да! Всегда!"
    testcase d_1324:
        description "chapters/2/script-ch2_8.rpy:366 И почему поставщик её не чинит?"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Интересно, они когда-нибудь его починят?" timeout 60.0
        assert "Интересно, они когда-нибудь его починят?"
    testcase d_1325:
        description "chapters/2/script-ch2_8.rpy:368 На самом деле этой кнопкой можно купить сок."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "А знаешь, если всё-таки нажать на эту кнопку, автомат как ни в чём не бывало выдаст сок." timeout 60.0
        assert "А знаешь, если всё-таки нажать на эту кнопку, автомат как ни в чём не бывало выдаст сок."
    testcase d_1326:
        description "chapters/2/script-ch2_8.rpy:370 Гах! Не знал, что есть такая потайная кнопка"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Да ладно! А я и не знал про такую хитрость!" timeout 60.0
        assert "Да ладно! А я и не знал про такую хитрость!"
    testcase d_1327:
        description "chapters/2/script-ch2_8.rpy:372 Правда! Хи-хи, ахаха!"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Правда! Хи-хи, ахаха!" timeout 60.0
        assert "Правда! Хи-хи, ахаха!"
    testcase d_1328:
        description "chapters/2/script-ch2_8.rpy:374 Ха-ха, ахаха!"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Ха-ха, ахаха!" timeout 60.0
        assert "Ха-ха, ахаха!"
    testcase d_1329:
        description "chapters/2/script-ch2_8.rpy:375 Она рассмеялась… Видно, рассказы о Японии — "
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "А вот и рассмеялась. Может, Харуна больше всего любит, когда мы вместе вспоминаем Японию?" timeout 60.0
        assert "А вот и рассмеялась. Может, Харуна больше всего любит, когда мы вместе вспоминаем Японию?"
