# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 2.
testsuite qa_i18n_dialog_russian_ch2:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/2/script-ch2_1.rpy:15 М-м… А-а, вот это растянулся…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "М-м… А-а, вот это растянулся…" timeout 60.0
        assert "М-м… А-а, вот это растянулся…"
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
        advance until "Значит, вторая — на двоих: Луиза и Сиеста… Втроём на одной кровати — уж точно нет…" timeout 60.0
        assert "Значит, вторая — на двоих: Луиза и Сиеста… Втроём на одной кровати — уж точно нет…"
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
        advance until "Как всегда, Сиеста. Правда восхищаюсь тобой." timeout 60.0
        assert "Как всегда, Сиеста. Правда восхищаюсь тобой."
    testcase d_0010:
        description "chapters/2/script-ch2_1.rpy:48 А, ну, это слишком лестно… Мне ещё далеко…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А, ну, это слишком лестно… Мне ещё далеко…" timeout 60.0
        assert "А, ну, это слишком лестно… Мне ещё далеко…"
    testcase d_0011:
        description "chapters/2/script-ch2_1.rpy:52 А, кстати — Луиза ещё спит? Пока есть время,"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А, кстати — Луиза ещё спит? Пока есть время, надо помочь ей с утренними сборами…" timeout 60.0
        assert "А, кстати — Луиза ещё спит? Пока есть время, надо помочь ей с утренними сборами…"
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
        advance until "Вот это да: оставил госпожу одну и храпишь себе… Ты вообще за кого себя держишь?" timeout 60.0
        assert "Вот это да: оставил госпожу одну и храпишь себе… Ты вообще за кого себя держишь?"
    testcase d_0016:
        description "chapters/2/script-ch2_1.rpy:72 Блин, почему сегодня изо всех дней ты встала"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Блин, почему сегодня изо всех дней ты встала пораньше… Обычно в это время ты спишь!" timeout 60.0
        assert "Блин, почему сегодня изо всех дней ты встала пораньше… Обычно в это время ты спишь!"
    testcase d_0017:
        description "chapters/2/script-ch2_1.rpy:75 Н-ну тебя! Я и правда встаю в это время."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Н-ну тебя! Я и правда встаю в это время." timeout 60.0
        assert "Н-ну тебя! Я и правда встаю в это время."
    testcase d_0018:
        description "chapters/2/script-ch2_1.rpy:78 Точно ли…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Точно ли…" timeout 60.0
        assert "Точно ли…"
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
        advance until "Ч-что?! Это совсем рано! Что происходит?!" timeout 60.0
        assert "Ч-что?! Это совсем рано! Что происходит?!"
    testcase d_0021:
        description "chapters/2/script-ch2_1.rpy:92 Ты ведь не провела всю ночь без сна?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ты ведь не провела всю ночь без сна?" timeout 60.0
        assert "Ты ведь не провела всю ночь без сна?"
    testcase d_0022:
        description "chapters/2/script-ch2_1.rpy:96 Н-нет, вовсе нет. Я нормально выспалась."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Н-нет, вовсе нет. Я нормально выспалась." timeout 60.0
        assert "Н-нет, вовсе нет. Я нормально выспалась."
    testcase d_0023:
        description "chapters/2/script-ch2_1.rpy:100 Спать на уроке — позор для фамильяра, так чт"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Спать на уроке — позор для фамильяра, так что нормально высыпайся." timeout 60.0
        assert "Спать на уроке — позор для фамильяра, так что нормально высыпайся."
    testcase d_0024:
        description "chapters/2/script-ch2_1.rpy:104 Я же говорю, что выспалась! А ты и так всё в"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Я же говорю, что выспалась! А ты и так всё время спишь!" timeout 60.0
        assert "Я же говорю, что выспалась! А ты и так всё время спишь!"
    testcase d_0025:
        description "chapters/2/script-ch2_1.rpy:108 Э? Сайто-сан, вы спите на уроках?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Э? Сайто-сан, вы спите на уроках?" timeout 60.0
        assert "Э? Сайто-сан, вы спите на уроках?"
    testcase d_0026:
        description "chapters/2/script-ch2_1.rpy:112 Н-ну, то есть… Я ведь не умею читать письмен"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Н-ну, то есть… Я ведь не умею читать письмена этого мира, поэтому участвовать в уроках не могу…" timeout 60.0
        assert "Н-ну, то есть… Я ведь не умею читать письмена этого мира, поэтому участвовать в уроках не могу…"
    testcase d_0027:
        description "chapters/2/script-ch2_1.rpy:116 Фу, тебе просто не хватает воли."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Фу, тебе просто не хватает воли." timeout 60.0
        assert "Фу, тебе просто не хватает воли."
    testcase d_0028:
        description "chapters/2/script-ch2_1.rpy:122 Ты не уснула из-за того, что думала о той го"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ты не уснула из-за того, что думала о той гостье?" timeout 60.0
        assert "Ты не уснула из-за того, что думала о той гостье?"
    testcase d_0029:
        description "chapters/2/script-ch2_1.rpy:126 А, я помешала?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А, я помешала?" timeout 60.0
        assert "А, я помешала?"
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
        advance until "Раз так — то и хорошо…" timeout 60.0
        assert "Раз так — то и хорошо…"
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
        advance until "А, да ладно, Сиеста. Луиза не такая уж чувствительная." timeout 60.0
        assert "А, да ладно, Сиеста. Луиза не такая уж чувствительная."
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
        advance until "А, нет, я хотел сказать, что её ничто не выбивает из колеи. Эй, Сиеста!" timeout 60.0
        assert "А, нет, я хотел сказать, что её ничто не выбивает из колеи. Эй, Сиеста!"
    testcase d_0036:
        description "chapters/2/script-ch2_1.rpy:158 Д-да. Как и говорит Сайто-сан."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Д-да. Как и говорит Сайто-сан." timeout 60.0
        assert "Д-да. Как и говорит Сайто-сан."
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
        advance until "Я подумал, ты следишь за ними из беспокойства за Сиесту и Харуну." timeout 60.0
        assert "Я подумал, ты следишь за ними из беспокойства за Сиесту и Харуну."
    testcase d_0041:
        description "chapters/2/script-ch2_1.rpy:180 Почему мне вообще нужно следить за каждым ша"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Почему мне вообще нужно следить за каждым шагом фамильяра! И вообще — Сайто, ты что-то замышлял?" timeout 60.0
        assert "Почему мне вообще нужно следить за каждым шагом фамильяра! И вообще — Сайто, ты что-то замышлял?"
    testcase d_0042:
        description "chapters/2/script-ch2_1.rpy:187 Нет, вовсе не так… Я бы не стал делать ничег"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Нет, вовсе не так… Я бы не стал делать ничего подобного. Да, клянусь своей судьбой." timeout 60.0
        assert "Нет, вовсе не так… Я бы не стал делать ничего подобного. Да, клянусь своей судьбой."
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
        advance until "Если ты что-то выкидывал — получишь наказание по заслугам." timeout 60.0
        assert "Если ты что-то выкидывал — получишь наказание по заслугам."
    testcase d_0045:
        description "chapters/2/script-ch2_1.rpy:200 А, кстати — как там Харуна?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А, кстати — как там Харуна?" timeout 60.0
        assert "А, кстати — как там Харуна?"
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
        advance until "Ишь ты, оказывается, есть соня и похуже меня." timeout 60.0
        assert "Ишь ты, оказывается, есть соня и похуже меня."
    testcase d_0048:
        description "chapters/2/script-ch2_1.rpy:212 Это ж совсем не повод для гордости, да?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Это ж совсем не повод для гордости, да?" timeout 60.0
        assert "Это ж совсем не повод для гордости, да?"
    testcase d_0049:
        description "chapters/2/script-ch2_1.rpy:217 А, Харуна-сан… …О?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А, Харуна-сан… …О?" timeout 60.0
        assert "А, Харуна-сан… …О?"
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
        advance until "Харуна-сан, у вас бледное лицо. И температура, кажется, есть…" timeout 60.0
        assert "Харуна-сан, у вас бледное лицо. И температура, кажется, есть…"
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
        advance until "П-почему ты извиняешься! Соберись!" timeout 60.0
        assert "П-почему ты извиняешься! Соберись!"
    testcase d_0054:
        description "chapters/2/script-ch2_1.rpy:236 Тело тяжёлое, и силы совсем нет…"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Тело тяжёлое, и силы совсем нет…" timeout 60.0
        assert "Тело тяжёлое, и силы совсем нет…"
    testcase d_0055:
        description "chapters/2/script-ch2_1.rpy:239 Понял, больше не говори. Прости, Сиеста — ра"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Понял, больше не говори. Прости, Сиеста — разбудишь Монморанси?" timeout 60.0
        assert "Понял, больше не говори. Прости, Сиеста — разбудишь Монморанси?"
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
        advance until "Совсем вы спать людям не даёте — с самого утра будите. Вы невозможные. Хотя я ведь и сказала, что помогу…" timeout 60.0
        assert "Совсем вы спать людям не даёте — с самого утра будите. Вы невозможные. Хотя я ведь и сказала, что помогу…"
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
        advance until "Вчера ей стало лучше, так что я расслабилась. Ей лучше ещё немного полежать." timeout 60.0
        assert "Вчера ей стало лучше, так что я расслабилась. Ей лучше ещё немного полежать."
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
        advance until "К тому же пора идти на урок." timeout 60.0
        assert "К тому же пора идти на урок."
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
        advance until "Э-э? Ай, ай! Я же сказал — хватит тянуть! А ты ещё и не переоделась!" timeout 60.0
        assert "Э-э? Ай, ай! Я же сказал — хватит тянуть! А ты ещё и не переоделась!"
    testcase d_0069:
        description "chapters/2/script-ch2_1.rpy:288 А…!! Сейчас переоденусь, так что выйди из ко"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "А…!! Сейчас переоденусь, так что выйди из комнаты!" timeout 60.0
        assert "А…!! Сейчас переоденусь, так что выйди из комнаты!"
    testcase d_0070:
        description "chapters/2/script-ch2_1.rpy:292 Что? Я должен её переодевать?"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Что? Я должен её переодевать?" timeout 60.0
        assert "Что? Я должен её переодевать?"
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
        advance until "Ты просто ниже некуда…" timeout 60.0
        assert "Ты просто ниже некуда…"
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
        advance until "Поскорее выходи из комнаты! Сиеста меня переоденет." timeout 60.0
        assert "Поскорее выходи из комнаты! Сиеста меня переоденет."
    testcase d_0076:
        description "chapters/2/script-ch2_1.rpy:321 Да, поняла. Сайто-сан, простите, но побудьте"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Да, поняла. Сайто-сан, простите, но побудьте немного в коридоре?" timeout 60.0
        assert "Да, поняла. Сайто-сан, простите, но побудьте немного в коридоре?"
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
        advance until "Совсем она волнуется из-за чужого взгляда… Что сегодня с Луизой не так?" timeout 60.0
        assert "Совсем она волнуется из-за чужого взгляда… Что сегодня с Луизой не так?"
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
        advance until "Ну, опоздали же из-за того, что Сайто не выходил из комнаты, верно?" timeout 60.0
        assert "Ну, опоздали же из-за того, что Сайто не выходил из комнаты, верно?"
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
        advance until "Мадемуазель Вальер. Что случилось этим утром?" timeout 60.0
        assert "Мадемуазель Вальер. Что случилось этим утром?"
    testcase d_0084:
        description "chapters/2/script-ch2_1.rpy:354 Э… ээ!? А, нет, ну, ничего. Профессор Кольбе"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Э… ээ!? А, нет, ну, ничего. Профессор Кольбер." timeout 60.0
        assert "Э… ээ!? А, нет, ну, ничего. Профессор Кольбер."
    testcase d_0085:
        description "chapters/2/script-ch2_1.rpy:357 Понятно. Так-то хорошо, но урок скоро начнёт"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Понятно. Так-то хорошо, но урок скоро начнётся — воздержитесь от посторонних разговоров." timeout 60.0
        assert "Понятно. Так-то хорошо, но урок скоро начнётся — воздержитесь от посторонних разговоров."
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
        advance until "Кхм. Прежде чем начать урок, есть кое-что, о чём я хочу предупредить всех." timeout 60.0
        assert "Кхм. Прежде чем начать урок, есть кое-что, о чём я хочу предупредить всех."
    testcase d_0088:
        description "chapters/2/script-ch2_1.rpy:367 В последнее время некоторые из вас, должно б"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "В последнее время некоторые из вас, должно быть, слышали о {i}«бомбисте»{/i}…" timeout 60.0
        assert "В последнее время некоторые из вас, должно быть, слышали о {i}«бомбисте»{/i}…"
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
        advance until "За последние несколько месяцев в Тристании взорвано несколько зданий. Личность преступника до сих пор не установлена." timeout 60.0
        assert "За последние несколько месяцев в Тристании взорвано несколько зданий. Личность преступника до сих пор не установлена."
    testcase d_0092:
        description "chapters/2/script-ch2_1.rpy:381 Не думаю, что ущерб дойдёт до академии, но м"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Не думаю, что ущерб дойдёт до академии, но мне велено соблюдать предельную осторожность при выезде в Тристанию." timeout 60.0
        assert "Не думаю, что ущерб дойдёт до академии, но мне велено соблюдать предельную осторожность при выезде в Тристанию."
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
        advance until "Ух ты, и такие люди на свете есть." timeout 60.0
        assert "Ух ты, и такие люди на свете есть."
    testcase d_0095:
        description "chapters/2/script-ch2_1.rpy:393 Ну, это нас в общем-то не касается."
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Ну, это нас в общем-то не касается." timeout 60.0
        assert "Ну, это нас в общем-то не касается."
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
        advance until "Слушай, что тебе говорят. Профессор Кольбер только что запретил делать что-либо подобное." timeout 60.0
        assert "Слушай, что тебе говорят. Профессор Кольбер только что запретил делать что-либо подобное."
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
        advance until "Тогда не говори лишнего. Понятно?" timeout 60.0
        assert "Тогда не говори лишнего. Понятно?"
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
        advance until "Впрочем, я бы позавтракал." timeout 60.0
        assert "Впрочем, я бы позавтракал."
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
        advance until "Да просто всё время что-то было, и после подъёма я так и не успел позавтракать. Я голодный." timeout 60.0
        assert "Да просто всё время что-то было, и после подъёма я так и не успел позавтракать. Я голодный."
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
        advance until "У-у, я ничего плохого не сделал — мне без еды что ли?" timeout 60.0
        assert "У-у, я ничего плохого не сделал — мне без еды что ли?"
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
        advance until "Ладно уж. Только веди себя хорошо, а то и обед пропущу!" timeout 60.0
        assert "Ладно уж. Только веди себя хорошо, а то и обед пропущу!"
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
        advance until "Ах да, это был повтор общей теории четырёх стихий…" timeout 60.0
        assert "Ах да, это был повтор общей теории четырёх стихий…"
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
        advance until "Вы, конечно, и сами знаете свою стихию по опыту, но важно правильно понимать каждую из них." timeout 60.0
        assert "Вы, конечно, и сами знаете свою стихию по опыту, но важно правильно понимать каждую из них."
    testcase d_0114:
        description "chapters/2/script-ch2_2.rpy:22 Всё-таки все усердно слушают урок. Не видно,"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Всё-таки все усердно слушают урок. Не видно, чтобы кто-то бездельничал." timeout 60.0
        assert "Всё-таки все усердно слушают урок. Не видно, чтобы кто-то бездельничал."
    testcase d_0115:
        description "chapters/2/script-ch2_2.rpy:24 Но для меня этот урок скучный. Даже если пос"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Но для меня этот урок скучный. Даже если послушаю, магию всё равно не освою." timeout 60.0
        assert "Но для меня этот урок скучный. Даже если послушаю, магию всё равно не освою."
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
        advance until "Я оставил заботу о ней Сиесте, но и Сиеста, пока на работе, не может за ней присмотреть…" timeout 60.0
        assert "Я оставил заботу о ней Сиесте, но и Сиеста, пока на работе, не может за ней присмотреть…"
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
        advance until "Так, раз решено, то сразу же…" timeout 60.0
        assert "Так, раз решено, то сразу же…"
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
        advance until "Погоди, что ты говоришь? Думаешь, фамильяру позволено пропускать урок своей госпожи?" timeout 60.0
        assert "Погоди, что ты говоришь? Думаешь, фамильяру позволено пропускать урок своей госпожи?"
    testcase d_0123:
        description "chapters/2/script-ch2_2.rpy:51 Ну и что? Если присмотреться, есть же фамиль"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Ну и что? Если присмотреться, есть же фамильяры, которые вообще не ходят." timeout 60.0
        assert "Ну и что? Если присмотреться, есть же фамильяры, которые вообще не ходят."
    testcase d_0124:
        description "chapters/2/script-ch2_2.rpy:55 Это про фамильяров, которые вообще не могут "
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Это про фамильяров, которые вообще не могут войти в класс. Ты человек, так что сиди тихо." timeout 60.0
        assert "Это про фамильяров, которые вообще не могут войти в класс. Ты человек, так что сиди тихо."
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
        advance until "Хотя сказал, но всё же волнуюсь. Может, сходить проведать Харуну…" timeout 60.0
        assert "Хотя сказал, но всё же волнуюсь. Может, сходить проведать Харуну…"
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
        advance until "Да, чаще всего люди попадают в ловушку образа, который слово несёт, и сами сужают многообразие стихии…" timeout 60.0
        assert "Да, чаще всего люди попадают в ловушку образа, который слово несёт, и сами сужают многообразие стихии…"
    testcase d_0130:
        description "chapters/2/script-ch2_2.rpy:81 Нет, всё равно ничего не понимаю. Если не мо"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Нет, всё равно ничего не понимаю. Если не могу колдовать, интерес не появляется." timeout 60.0
        assert "Нет, всё равно ничего не понимаю. Если не могу колдовать, интерес не появляется."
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
        advance until "Погоди, что ты говоришь? Думаешь, фамильяру позволено пропускать урок своей госпожи?" timeout 60.0
        assert "Погоди, что ты говоришь? Думаешь, фамильяру позволено пропускать урок своей госпожи?"
    testcase d_0137:
        description "chapters/2/script-ch2_2.rpy:108 Ну и что? Если присмотреться, есть же фамиль"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Ну и что? Если присмотреться, есть же фамильяры, которые вообще не ходят." timeout 60.0
        assert "Ну и что? Если присмотреться, есть же фамильяры, которые вообще не ходят."
    testcase d_0138:
        description "chapters/2/script-ch2_2.rpy:112 Это про фамильяров, которые вообще не могут "
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "Это про фамильяров, которые вообще не могут войти в класс. Ты человек, так что сиди тихо." timeout 60.0
        assert "Это про фамильяров, которые вообще не могут войти в класс. Ты человек, так что сиди тихо."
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
        advance until "Хотя сказал, но всё же волнуюсь. Может, сходить проведать Харуну…" timeout 60.0
        assert "Хотя сказал, но всё же волнуюсь. Может, сходить проведать Харуну…"
    testcase d_0141:
        description "chapters/2/script-ch2_2.rpy:128 Ну, раз так, дальше я на тебя полагаюсь."
        $ qa_reset_state()
        run Jump("hallway_ch2_2")
        advance until "Ну, раз так, дальше я на тебя полагаюсь." timeout 60.0
        assert "Ну, раз так, дальше я на тебя полагаюсь."
    testcase d_0142:
        description "chapters/2/script-ch2_2.rpy:136 Никаких «полагаюсь»! Ах, постой!"
        $ qa_reset_state()
        run Jump("hallway_ch2_2")
        advance until "Никаких «полагаюсь»! Ах, постой!" timeout 60.0
        assert "Никаких «полагаюсь»! Ах, постой!"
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
        advance until "А, нет, ничего. П-просто мой глупый фамильяр сказал, что ему в туалет, охохохо." timeout 60.0
        assert "А, нет, ничего. П-просто мой глупый фамильяр сказал, что ему в туалет, охохохо."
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
        advance until "А, Хирага-кун!? П-погоди минутку. Сейчас открою дверь." timeout 60.0
        assert "А, Хирага-кун!? П-погоди минутку. Сейчас открою дверь."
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
        advance until "Плохо дело, надо тебе как следует выспаться. Хотя это я тебя разбудил. Прости." timeout 60.0
        assert "Плохо дело, надо тебе как следует выспаться. Хотя это я тебя разбудил. Прости."
    testcase d_0152:
        description "chapters/2/script-ch2_2.rpy:177 А, нет. Всё не так."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "А, нет. Всё не так." timeout 60.0
        assert "А, нет. Всё не так."
    testcase d_0153:
        description "chapters/2/script-ch2_2.rpy:179 Ладно, возвращайся в постель. Тебе надо спок"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Ладно, возвращайся в постель. Тебе надо спокойно поспать." timeout 60.0
        assert "Ладно, возвращайся в постель. Тебе надо спокойно поспать."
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
        advance until "Вот, если приложить полотенце ко лбу, станет чуть легче?" timeout 60.0
        assert "Вот, если приложить полотенце ко лбу, станет чуть легче?"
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
        advance until "Да ничего. Хотя больше я и не умею." timeout 60.0
        assert "Да ничего. Хотя больше я и не умею."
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
        advance until "Хирага-кун, ты правда фамильяр? Такой же, как тот драконоподобный монстр." timeout 60.0
        assert "Хирага-кун, ты правда фамильяр? Такой же, как тот драконоподобный монстр."
    testcase d_0163:
        description "chapters/2/script-ch2_2.rpy:206 Хм. Ну, если об этом, то рассказывать долго,"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Хм. Ну, если об этом, то рассказывать долго, но сейчас я фамильяр Луизы." timeout 60.0
        assert "Хм. Ну, если об этом, то рассказывать долго, но сейчас я фамильяр Луизы."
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
        advance until "Н-нет… Я и с мечом иногда сражаюсь. Правда, совсем иногда…" timeout 60.0
        assert "Н-нет… Я и с мечом иногда сражаюсь. Правда, совсем иногда…"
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
        advance until "Но всё же в этом незнакомом мире она меня содержит, так что… пожалуй, она и вправду моя госпожа." timeout 60.0
        assert "Но всё же в этом незнакомом мире она меня содержит, так что… пожалуй, она и вправду моя госпожа."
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
        advance until "Знаешь, в этом мире ты, похоже, весело проводишь время в окружении девушек. Мне даже немного… одиноко." timeout 60.0
        assert "Знаешь, в этом мире ты, похоже, весело проводишь время в окружении девушек. Мне даже немного… одиноко."
    testcase d_0175:
        description "chapters/2/script-ch2_2.rpy:232 Что!?"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0176:
        description "chapters/2/script-ch2_2.rpy:234 Да нет же, вовсе не так весело. Правда."
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Да нет же, вовсе не так весело. Правда." timeout 60.0
        assert "Да нет же, вовсе не так весело. Правда."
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
        advance until "С Луизой-сан ты, похоже, совсем не против, да и с той Сиестой-сан вы выглядели довольно близко." timeout 60.0
        assert "С Луизой-сан ты, похоже, совсем не против, да и с той Сиестой-сан вы выглядели довольно близко."
    testcase d_0179:
        description "chapters/2/script-ch2_2.rpy:242 Мне почему-то стало одиноко — вдруг ты совсе"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Мне почему-то стало одиноко — вдруг ты совсем станешь человеком этого мира." timeout 60.0
        assert "Мне почему-то стало одиноко — вдруг ты совсем станешь человеком этого мира."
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
        advance until "Харуна-сан, как вы себя чувствуете? Ой, п-почему Сайто-сан здесь!?" timeout 60.0
        assert "Харуна-сан, как вы себя чувствуете? Ой, п-почему Сайто-сан здесь!?"
    testcase d_0184:
        description "chapters/2/script-ch2_2.rpy:262 А, неужели ты пробрался на ночное свидание, "
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "А, неужели ты пробрался на ночное свидание, пока меня и мадемуазель Вальер не было!?" timeout 60.0
        assert "А, неужели ты пробрался на ночное свидание, пока меня и мадемуазель Вальер не было!?"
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
        advance until "Прогуляли урок, и вдвоём…" timeout 60.0
        assert "Прогуляли урок, и вдвоём…"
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
        advance until "Вдвоём… В комнате, где никто не видит, вдвоём…" timeout 60.0
        assert "Вдвоём… В комнате, где никто не видит, вдвоём…"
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
        advance until "Свидетель? Кто же? Не говори, что Харуна-сан…" timeout 60.0
        assert "Свидетель? Кто же? Не говори, что Харуна-сан…"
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
        advance until "Я забыл кое-что и пришёл за этим." timeout 60.0
        assert "Я забыл кое-что и пришёл за этим."
    testcase d_0199:
        description "chapters/2/script-ch2_2.rpy:331 Забыли? Разве мадемуазель Вальер что-то забы"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "Забыли? Разве мадемуазель Вальер что-то забыла?" timeout 60.0
        assert "Забыли? Разве мадемуазель Вальер что-то забыла?"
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
        advance until "Эй, эй, эй, ты что, сразу сваливаешь это на меня!?" timeout 60.0
        assert "Эй, эй, эй, ты что, сразу сваливаешь это на меня!?"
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
        advance until "Успокойся, напарник и правда просто разговаривал. Ничего постыдного он не делал." timeout 60.0
        assert "Успокойся, напарник и правда просто разговаривал. Ничего постыдного он не делал."
    testcase d_0206:
        description "chapters/2/script-ch2_2.rpy:359 Правда? Я успокоилась…"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Правда? Я успокоилась…" timeout 60.0
        assert "Правда? Я успокоилась…"
    testcase d_0207:
        description "chapters/2/script-ch2_2.rpy:361 Серьёзно, серьёзно. Вам ведь впервые достала"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Серьёзно, серьёзно. Вам ведь впервые досталась комната наедине, да ещё одна из вас в постели." timeout 60.0
        assert "Серьёзно, серьёзно. Вам ведь впервые досталась комната наедине, да ещё одна из вас в постели."
    testcase d_0208:
        description "chapters/2/script-ch2_2.rpy:365 Казалось бы, мог хоть немного войти в настро"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Казалось бы, мог хоть немного войти в настроение… Честное слово, нет в тебе хватки, напарник." timeout 60.0
        assert "Казалось бы, мог хоть немного войти в настроение… Честное слово, нет в тебе хватки, напарник."
    testcase d_0209:
        description "chapters/2/script-ch2_2.rpy:369 «Нет хватки» — это лишнее. …В общем, вот так"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "«Нет хватки» — это лишнее. …В общем, вот так всё и было. Понятно?" timeout 60.0
        assert "«Нет хватки» — это лишнее. …В общем, вот так всё и было. Понятно?"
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
        advance until "А, нет-нет, раз уж поняла." timeout 60.0
        assert "А, нет-нет, раз уж поняла."
    testcase d_0212:
        description "chapters/2/script-ch2_2.rpy:381 Но если ты поскорее не вернёшься на урок, ма"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Но если ты поскорее не вернёшься на урок, мадемуазель Вальер разгневается, знаешь?" timeout 60.0
        assert "Но если ты поскорее не вернёшься на урок, мадемуазель Вальер разгневается, знаешь?"
    testcase d_0213:
        description "chapters/2/script-ch2_2.rpy:385 Угх. Т-ты права."
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "Угх. Т-ты права." timeout 60.0
        assert "Угх. Т-ты права."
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
        advance until "Я потратил довольно много времени. Похоже, одним пропущенным обедом не отделаюсь." timeout 60.0
        assert "Я потратил довольно много времени. Похоже, одним пропущенным обедом не отделаюсь."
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
        advance until "Ара, как рано ты вернулся!" timeout 60.0
        assert "Ара, как рано ты вернулся!"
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
        advance until "И по какому же делу ты ходил?" timeout 60.0
        assert "И по какому же делу ты ходил?"
    testcase d_0225:
        description "chapters/2/script-ch2_2.rpy:430 Раз уж ты оставил свою госпожу и самовольно "
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Раз уж ты оставил свою госпожу и самовольно прогулял урок, дело было ужасно важное, не так ли?" timeout 60.0
        assert "Раз уж ты оставил свою госпожу и самовольно прогулял урок, дело было ужасно важное, не так ли?"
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
        advance until "Ну, ухаживать-то я толком не умею, но думал, что хотя бы своим присутствием смогу её приободрить." timeout 60.0
        assert "Ну, ухаживать-то я толком не умею, но думал, что хотя бы своим присутствием смогу её приободрить."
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
        advance until "И потом, пока мы немного поболтали, Сиеста тоже заглянула к ней, так что я решил, что всё нормально, и вернулся." timeout 60.0
        assert "И потом, пока мы немного поболтали, Сиеста тоже заглянула к ней, так что я решил, что всё нормально, и вернулся."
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
        advance until "М, что с тобой, Луиза? Вдруг замолчала." timeout 60.0
        assert "М, что с тобой, Луиза? Вдруг замолчала."
    testcase d_0235:
        description "chapters/2/script-ch2_2.rpy:469 Ты… ты ловелас!"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Ты… ты ловелас!" timeout 60.0
        assert "Ты… ты ловелас!"
    testcase d_0236:
        description "chapters/2/script-ch2_2.rpy:473 Гуооо! Голова раскалывается!"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Гуооо! Голова раскалывается!" timeout 60.0
        assert "Гуооо! Голова раскалывается!"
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
        advance until "Угх… Госпожа, помилосердствуй…" timeout 60.0
        assert "Угх… Госпожа, помилосердствуй…"
    testcase d_0239:
        description "chapters/2/script-ch2_2.rpy:481 Ах, мадемуазель Вальер. Воспитывать фамильяр"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Ах, мадемуазель Вальер. Воспитывать фамильяра — дело хорошее, но сейчас идёт урок. Потише." timeout 60.0
        assert "Ах, мадемуазель Вальер. Воспитывать фамильяра — дело хорошее, но сейчас идёт урок. Потише."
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
        advance until "Напарник-то меня всё бросил валяться, ага. Мне было так одиноко, что я чуть не начал сам себе песни петь." timeout 60.0
        assert "Напарник-то меня всё бросил валяться, ага. Мне было так одиноко, что я чуть не начал сам себе песни петь."
    testcase d_0245:
        description "chapters/2/script-ch2_2.rpy:507 Нет, не надо. Не хочу слухов, что из моей ко"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Нет, не надо. Не хочу слухов, что из моей комнаты доносится подозрительное пение." timeout 60.0
        assert "Нет, не надо. Не хочу слухов, что из моей комнаты доносится подозрительное пение."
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
        advance until "Кто знает, имеет он отношение или нет, верно?" timeout 60.0
        assert "Кто знает, имеет он отношение или нет, верно?"
    testcase d_0248:
        description "chapters/2/script-ch2_2.rpy:515 Враг может появиться в любой момент. А если "
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Враг может появиться в любой момент. А если такое случится, и я буду без оружия, я же буду бесполезен?" timeout 60.0
        assert "Враг может появиться в любой момент. А если такое случится, и я буду без оружия, я же буду бесполезен?"
    testcase d_0249:
        description "chapters/2/script-ch2_2.rpy:519 Х-хех. Для тебя это, пожалуй, похвальное нам"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Х-хех. Для тебя это, пожалуй, похвальное намерение. Так уж и быть, зачту тебе это." timeout 60.0
        assert "Х-хех. Для тебя это, пожалуй, похвальное намерение. Так уж и быть, зачту тебе это."
    testcase d_0250:
        description "chapters/2/script-ch2_2.rpy:526 Вот поэтому расслабься и спокойно занимайся "
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Вот поэтому расслабься и спокойно занимайся на уроке." timeout 60.0
        assert "Вот поэтому расслабься и спокойно занимайся на уроке."
    testcase d_0251:
        description "chapters/2/script-ch2_2.rpy:530 Да-да. Я и без напоминаний буду прилежно слу"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Да-да. Я и без напоминаний буду прилежно слушать!" timeout 60.0
        assert "Да-да. Я и без напоминаний буду прилежно слушать!"
    testcase d_0252:
        description "chapters/2/script-ch2_2.rpy:534 Мадемуазель Вальер? Ты слушаешь меня?"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Мадемуазель Вальер? Ты слушаешь меня?" timeout 60.0
        assert "Мадемуазель Вальер? Ты слушаешь меня?"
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
        advance until "Я был в туалете." timeout 60.0
        assert "Я был в туалете."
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
        advance until "Я говорю, что проблема — исчезать молча!" timeout 60.0
        assert "Я говорю, что проблема — исчезать молча!"
    testcase d_0259:
        description "chapters/2/script-ch2_2.rpy:560 Т-так или иначе, ты уже сделал свои дела, ве"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Т-так или иначе, ты уже сделал свои дела, верно?" timeout 60.0
        assert "Т-так или иначе, ты уже сделал свои дела, верно?"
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
        advance until "Тогда веди себя прилежно до конца урока. Понял?" timeout 60.0
        assert "Тогда веди себя прилежно до конца урока. Понял?"
    testcase d_0262:
        description "chapters/2/script-ch2_2.rpy:570 Ах, мадемуазель Вальер. Воспитывать фамильяр"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "Ах, мадемуазель Вальер. Воспитывать фамильяра — дело хорошее, но сейчас идёт урок. Потише." timeout 60.0
        assert "Ах, мадемуазель Вальер. Воспитывать фамильяра — дело хорошее, но сейчас идёт урок. Потише."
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
        advance until "Стихия Огня считается самой агрессивной среди четырёх, но она вовсе не предназначена только для боя и не является особенно сильной." timeout 60.0
        assert "Стихия Огня считается самой агрессивной среди четырёх, но она вовсе не предназначена только для боя и не является особенно сильной."
    testcase d_0266:
        description "chapters/2/script-ch2_3.rpy:17 Среди четырёх стихий Огонь и вправду легче в"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Среди четырёх стихий Огонь и вправду легче всего обратить в атаку, но у опытных магов нет превосходства между Огнём, Водой, Ветром и Землёй." timeout 60.0
        assert "Среди четырёх стихий Огонь и вправду легче всего обратить в атаку, но у опытных магов нет превосходства между Огнём, Водой, Ветром и Землёй."
    testcase d_0267:
        description "chapters/2/script-ch2_3.rpy:21 С вашего позволения, профессор Кольбер. Но в"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "С вашего позволения, профессор Кольбер. Но ведь стихия Огня явно превосходит остальные три — это факт." timeout 60.0
        assert "С вашего позволения, профессор Кольбер. Но ведь стихия Огня явно превосходит остальные три — это факт."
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
        advance until "Не кажется ли вам это мнение чересчур крайним?" timeout 60.0
        assert "Не кажется ли вам это мнение чересчур крайним?"
    testcase d_0270:
        description "chapters/2/script-ch2_3.rpy:30 Ах, но это факт. Индивидуальные различия сущ"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Ах, но это факт. Хотя все мы разные, так что не стану утверждать, что это верно для всех…" timeout 60.0
        assert "Ах, но это факт. Хотя все мы разные, так что не стану утверждать, что это верно для всех…"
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
        advance until "Но есть и такие, кто не дотягивает даже до стихии. Ведь так, Луиза-Нулиза?" timeout 60.0
        assert "Но есть и такие, кто не дотягивает даже до стихии. Ведь так, Луиза-Нулиза?"
    testcase d_0274:
        description "chapters/2/script-ch2_3.rpy:45 …Давно я не слышала столь глупых речей. Инте"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "…Давно я не слышала столь глупых речей. Интересно, кто же этот глупец?" timeout 60.0
        assert "…Давно я не слышала столь глупых речей. Интересно, кто же этот глупец?"
    testcase d_0275:
        description "chapters/2/script-ch2_3.rpy:48 Ах, и магия, и рост, и женское обаяние — всё"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Ах, и магия, и рост, и женское обаяние — всё вместе на нуле у одной особы, не так ли?" timeout 60.0
        assert "Ах, и магия, и рост, и женское обаяние — всё вместе на нуле у одной особы, не так ли?"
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
        advance until "Что такое? Состроила такое странное лицо. Уж не готовишься ли ты сбежать?" timeout 60.0
        assert "Что такое? Состроила такое странное лицо. Уж не готовишься ли ты сбежать?"
    testcase d_0281:
        description "chapters/2/script-ch2_3.rpy:67 Фу… фу-фу-фу… Как раз кстати. Я со вчерашнег"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Фу… фу-фу-фу… Как раз кстати. Я со вчерашнего дня только и делала, что злилась." timeout 60.0
        assert "Фу… фу-фу-фу… Как раз кстати. Я со вчерашнего дня только и делала, что злилась."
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
        advance until "Ещё бы. Это дуэль аристократов, дуэль." timeout 60.0
        assert "Ещё бы. Это дуэль аристократов, дуэль."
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
        advance until "Угх. Это-то так, но…" timeout 60.0
        assert "Угх. Это-то так, но…"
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
        advance until "Угх, угх…" timeout 60.0
        assert "Угх, угх…"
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
        advance until "А-ах, Кирхе вечно ляпнет что-нибудь лишнее…!" timeout 60.0
        assert "А-ах, Кирхе вечно ляпнет что-нибудь лишнее…!"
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
        advance until "Настроение?" timeout 60.0
        assert "Настроение?"
    testcase d_0303:
        description "chapters/2/script-ch2_3.rpy:148 Мне вообще-то всё равно, в каком настроении "
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "Мне вообще-то всё равно, в каком настроении Луиза. Но я не хочу доставлять тебе хлопоты, дорогой." timeout 60.0
        assert "Мне вообще-то всё равно, в каком настроении Луиза. Но я не хочу доставлять тебе хлопоты, дорогой."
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
        advance until "Нечего нашёптывать лишнее чужому фамильяру. И что это? Наговорила свысока всякого, а теперь собираешься сбежать?" timeout 60.0
        assert "Нечего нашёптывать лишнее чужому фамильяру. И что это? Наговорила свысока всякого, а теперь собираешься сбежать?"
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
        advance until "А-ах, они всё сильнее распаляются…!" timeout 60.0
        assert "А-ах, они всё сильнее распаляются…!"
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
        advance until "Нет, нет, вы двое! Частные дуэли запрещены школьными правилами." timeout 60.0
        assert "Нет, нет, вы двое! Частные дуэли запрещены школьными правилами."
    testcase d_0319:
        description "chapters/2/script-ch2_3.rpy:213 В таком случае будем считать, что профессор "
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "В таком случае будем считать, что профессор Кольбер ничего не знал." timeout 60.0
        assert "В таком случае будем считать, что профессор Кольбер ничего не знал."
    testcase d_0320:
        description "chapters/2/script-ch2_3.rpy:216 Верно. Просто двоих учеников не было на урок"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Верно. Просто двоих учеников не было на уроке, так что не беспокойтесь." timeout 60.0
        assert "Верно. Просто двоих учеников не было на уроке, так что не беспокойтесь."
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
        advance until "Можешь не говорить." timeout 60.0
        assert "Можешь не говорить."
    testcase d_0323:
        description "chapters/2/script-ch2_3.rpy:226 Ах, ладно, ничего не поделаешь. Простите, пр"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Ах, ладно, ничего не поделаешь. Простите, профессор. Я пойду и попробую их остановить." timeout 60.0
        assert "Ах, ладно, ничего не поделаешь. Простите, профессор. Я пойду и попробую их остановить."
    testcase d_0324:
        description "chapters/2/script-ch2_3.rpy:229 А-ага. Постарайся."
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "А-ага. Постарайся." timeout 60.0
        assert "А-ага. Постарайся."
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
        advance until "Фу-фу-фу. Твоя похвальба, когда заходит так далеко, даже освежает." timeout 60.0
        assert "Фу-фу-фу. Твоя похвальба, когда заходит так далеко, даже освежает."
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
        advance until "Ч-что это было!?" timeout 60.0
        assert "Ч-что это было!?"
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
        advance until "Что… тот самый маг… Неужели он последовал за нами аж сюда?" timeout 60.0
        assert "Что… тот самый маг… Неужели он последовал за нами аж сюда?"
    testcase d_0337:
        description "chapters/2/script-ch2_3.rpy:277 Что? Он пробрался в академию?"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Что? Он пробрался в академию?" timeout 60.0
        assert "Что? Он пробрался в академию?"
    testcase d_0338:
        description "chapters/2/script-ch2_3.rpy:281 Тихо отдайте мне ту девчонку. Иначе вам не п"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Тихо отдайте мне ту девчонку. Иначе вам не поздоровится." timeout 60.0
        assert "Тихо отдайте мне ту девчонку. Иначе вам не поздоровится."
    testcase d_0339:
        description "chapters/2/script-ch2_3.rpy:284 Хех, разве не ты в прошлый раз сбежал, получ"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Хех, разве не ты в прошлый раз сбежал, получив по заслугам?" timeout 60.0
        assert "Хех, разве не ты в прошлый раз сбежал, получив по заслугам?"
    testcase d_0340:
        description "chapters/2/script-ch2_3.rpy:287 Ну и ладно. Раз не отдаёте, я выбью ответ си"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Ну и ладно. Раз не отдаёте, я выбью ответ силой." timeout 60.0
        assert "Ну и ладно. Раз не отдаёте, я выбью ответ силой."
    testcase d_0341:
        description "chapters/2/script-ch2_3.rpy:291 Кирхе. Подожди здесь немного. Похоже, мне пр"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Кирхе. Подожди здесь немного. Похоже, мне придётся разобраться с этими типами." timeout 60.0
        assert "Кирхе. Подожди здесь немного. Похоже, мне придётся разобраться с этими типами."
    testcase d_0342:
        description "chapters/2/script-ch2_3.rpy:294 Ах, тогда я помогу. Уж очень я не люблю подо"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "Ах, тогда я помогу. Уж очень я не люблю подобных неотёсанных типов." timeout 60.0
        assert "Ах, тогда я помогу. Уж очень я не люблю подобных неотёсанных типов."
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
        advance until "Хе-хе, вот это уже становится забавно, а? Ну, уже за то, что он прекратил девичью свару, его стоит поблагодарить!" timeout 60.0
        assert "Хе-хе, вот это уже становится забавно, а? Ну, уже за то, что он прекратил девичью свару, его стоит поблагодарить!"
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
        advance until "На этот раз всё будет не как в прошлый раз. Слуги мои, в атаку!" timeout 60.0
        assert "На этот раз всё будет не как в прошлый раз. Слуги мои, в атаку!"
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
        advance until "Фу-фун, было даже веселее, чем я ожидала, но… на этом всё." timeout 60.0
        assert "Фу-фун, было даже веселее, чем я ожидала, но… на этом всё."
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
        advance until "Угх. Каким-то детям…" timeout 60.0
        assert "Угх. Каким-то детям…"
    testcase d_0351:
        description "chapters/2/script-ch2_3.rpy:345 Хм, «дети»? Есть же предел тому, насколько м"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Хм, «дети»? Есть же предел тому, насколько можно недооценивать ученика Магической академии." timeout 60.0
        assert "Хм, «дети»? Есть же предел тому, насколько можно недооценивать ученика Магической академии."
    testcase d_0352:
        description "chapters/2/script-ch2_3.rpy:348 Верно. Некоторые ученики и выглядят детьми, "
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Верно. Некоторые ученики и выглядят детьми, но в основном мы взрослые." timeout 60.0
        assert "Верно. Некоторые ученики и выглядят детьми, но в основном мы взрослые."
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
        advance until "Угх… С этим разберусь позже." timeout 60.0
        assert "Угх… С этим разберусь позже."
    testcase d_0356:
        description "chapters/2/script-ch2_3.rpy:362 Итак, с чего начнём? По крайней мере, кто ты"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Итак, с чего начнём? По крайней мере, кто ты такой и зачем тебе та девушка — отвечай прямо сейчас." timeout 60.0
        assert "Итак, с чего начнём? По крайней мере, кто ты такой и зачем тебе та девушка — отвечай прямо сейчас."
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
        advance until "Угх…" timeout 60.0
        assert "Угх…"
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
        advance until "Похоже, взрыв, который только что прогремел, — её рук дело." timeout 60.0
        assert "Похоже, взрыв, который только что прогремел, — её рук дело."
    testcase d_0364:
        description "chapters/2/script-ch2_3.rpy:398 Не похоже, что она такая же, как Луиза, — ск"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Не похоже, что она такая же, как Луиза, — скорее всего, она владеет Огнём." timeout 60.0
        assert "Не похоже, что она такая же, как Луиза, — скорее всего, она владеет Огнём."
    testcase d_0365:
        description "chapters/2/script-ch2_3.rpy:401 Если она пришла спасать товарища, то немного"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "Если она пришла спасать товарища, то немного опоздала." timeout 60.0
        assert "Если она пришла спасать товарища, то немного опоздала."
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
        advance until "Уо-о!" timeout 60.0
        assert "Уо-о!"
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
        advance until "Такова сила бомбы… Должно быть, это тот самый {i}«бомбист»{/i}, о котором говорили." timeout 60.0
        assert "Такова сила бомбы… Должно быть, это тот самый {i}«бомбист»{/i}, о котором говорили."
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
        advance until "Угх! Все целы?!" timeout 60.0
        assert "Угх! Все целы?!"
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
        advance until "В-вот как, тогда хорошо." timeout 60.0
        assert "В-вот как, тогда хорошо."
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
        advance until "…Похоже, тебя придётся как следует проучить." timeout 60.0
        assert "…Похоже, тебя придётся как следует проучить."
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
        advance until "Чёрт! Бомбист скрылся…!? Нигде не видно." timeout 60.0
        assert "Чёрт! Бомбист скрылся…!? Нигде не видно."
    testcase d_0392:
        description "chapters/2/script-ch2_4.rpy:21 Партнёр, дело не только в бомбисте. Оглянись"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Партнёр, дело не только в бомбисте. Оглянись." timeout 60.0
        assert "Партнёр, дело не только в бомбисте. Оглянись."
    testcase d_0393:
        description "chapters/2/script-ch2_4.rpy:24 А… Аа! Эти тоже исчезли!?"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "А… Аа! Эти тоже исчезли!?" timeout 60.0
        assert "А… Аа! Эти тоже исчезли!?"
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
        advance until "Они скрылись в этом взрыве? Значит, бомбист действительно был их сообщником?" timeout 60.0
        assert "Они скрылись в этом взрыве? Значит, бомбист действительно был их сообщником?"
    testcase d_0396:
        description "chapters/2/script-ch2_4.rpy:35 Очень вероятно. Тот, кому любопытно проникну"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Очень вероятно. Тот, кому любопытно проникнуть в академию, — случайная встреча была бы слишком удобной." timeout 60.0
        assert "Очень вероятно. Тот, кому любопытно проникнуть в академию, — случайная встреча была бы слишком удобной."
    testcase d_0397:
        description "chapters/2/script-ch2_4.rpy:39 Но этот взрыв — что, вообще…?"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Но этот взрыв — что, вообще…?" timeout 60.0
        assert "Но этот взрыв — что, вообще…?"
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
        advance until "А, нет, просто кое-что беспокоит… Важнее другое: я доложу в академию. Вы все возвращайтесь в класс." timeout 60.0
        assert "А, нет, просто кое-что беспокоит… Важнее другое: я доложу в академию. Вы все возвращайтесь в класс."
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
        advance until "Я совсем не удовлетворена. Как будто не нажглась…" timeout 60.0
        assert "Я совсем не удовлетворена. Как будто не нажглась…"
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
        advance until "А, да, именно. Как и подобает тебе, дорогой — так проницательно." timeout 60.0
        assert "А, да, именно. Как и подобает тебе, дорогой — так проницательно."
    testcase d_0404:
        description "chapters/2/script-ch2_4.rpy:67 …Почему ты замечаешь только это?"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "…Почему ты замечаешь только это?" timeout 60.0
        assert "…Почему ты замечаешь только это?"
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
        advance until "В итоге мы не нашли ни одной улики о вторгшихся." timeout 60.0
        assert "В итоге мы не нашли ни одной улики о вторгшихся."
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
        advance until "Так что мы остались, не зная деталей. Я просто не могу чувствовать себя спокойно." timeout 60.0
        assert "Так что мы остались, не зная деталей. Я просто не могу чувствовать себя спокойно."
    testcase d_0410:
        description "chapters/2/script-ch2_4.rpy:83 Больше всего меня беспокоит, как настойчиво "
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Больше всего меня беспокоит, как настойчиво эти ребята охотились за Харуной… Я сомневаюсь, что они сдались после сегодняшнего дня." timeout 60.0
        assert "Больше всего меня беспокоит, как настойчиво эти ребята охотились за Харуной… Я сомневаюсь, что они сдались после сегодняшнего дня."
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
        advance until "И если этот бомбист вернётся снова, это уже не шутка." timeout 60.0
        assert "И если этот бомбист вернётся снова, это уже не шутка."
    testcase d_0413:
        description "chapters/2/script-ch2_4.rpy:93 Сайто, я сказала, ответь. Тебя что-то беспок"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Сайто, я сказала, ответь. Тебя что-то беспокоит?" timeout 60.0
        assert "Сайто, я сказала, ответь. Тебя что-то беспокоит?"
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
        advance until "Я пойду, немного осмотрюсь в академии." timeout 60.0
        assert "Я пойду, немного осмотрюсь в академии."
    testcase d_0417:
        description "chapters/2/script-ch2_4.rpy:107 Что!? Подожди, патрулирование, что?"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Что!? Подожди, патрулирование, что?" timeout 60.0
        assert "Что!? Подожди, патрулирование, что?"
    testcase d_0418:
        description "chapters/2/script-ch2_4.rpy:110 Теперь. Даже если я патрулирую, с чего начат"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "Теперь. Даже если я патрулирую, с чего начать?" timeout 60.0
        assert "Теперь. Даже если я патрулирую, с чего начать?"
    testcase d_0419:
        description "chapters/2/script-ch2_4.rpy:145 Вот блин, уже так поздно. Уже глубокая ночь."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Вот блин, уже так поздно. Уже глубокая ночь." timeout 60.0
        assert "Вот блин, уже так поздно. Уже глубокая ночь."
    testcase d_0420:
        description "chapters/2/script-ch2_4.rpy:148 Партнёр, давай на сегодня закончим. Похоже, "
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Партнёр, давай на сегодня закончим. Похоже, в академии никто не прячется." timeout 60.0
        assert "Партнёр, давай на сегодня закончим. Похоже, в академии никто не прячется."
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
        advance until "Молодец, Сайто-сан. Тебе не было опасно?" timeout 60.0
        assert "Молодец, Сайто-сан. Тебе не было опасно?"
    testcase d_0425:
        description "chapters/2/script-ch2_4.rpy:172 С возвращением. Как патрулирование?"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "С возвращением. Как патрулирование?" timeout 60.0
        assert "С возвращением. Как патрулирование?"
    testcase d_0426:
        description "chapters/2/script-ch2_4.rpy:174 Ах… когда девушки встречают меня дома, я мог"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Ах… когда девушки встречают меня дома, я могу чувствовать себя так счастливым." timeout 60.0
        assert "Ах… когда девушки встречают меня дома, я могу чувствовать себя так счастливым."
    testcase d_0427:
        description "chapters/2/script-ch2_4.rpy:178 Да. Я осматривал академию весь день, но нигд"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Да. Я осматривал академию весь день, но нигде ничего необычного не было." timeout 60.0
        assert "Да. Я осматривал академию весь день, но нигде ничего необычного не было."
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
        advance until "И это ответ, полностью лишённый интереса." timeout 60.0
        assert "И это ответ, полностью лишённый интереса."
    testcase d_0430:
        description "chapters/2/script-ch2_4.rpy:188 Разве это плохо, все были в безопасности. Ни"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Разве это плохо, все были в безопасности. Ни больше, ни меньше." timeout 60.0
        assert "Разве это плохо, все были в безопасности. Ни больше, ни меньше."
    testcase d_0431:
        description "chapters/2/script-ch2_4.rpy:191 Ну, если так выразиться, ты права."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Ну, если так выразиться, ты права." timeout 60.0
        assert "Ну, если так выразиться, ты права."
    testcase d_0432:
        description "chapters/2/script-ch2_4.rpy:195 Эй, сейчас! Я не думаю, что помешает сказать"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Эй, сейчас! Я не думаю, что помешает сказать хоть одно доброе слово, я говорю." timeout 60.0
        assert "Эй, сейчас! Я не думаю, что помешает сказать хоть одно доброе слово, я говорю."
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
        advance until "Неужели? Хм… тогда, наверное, всё в порядке." timeout 60.0
        assert "Неужели? Хм… тогда, наверное, всё в порядке."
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
        advance until "Хм. Если так, то, полагаю, всё в порядке, но не переусердствуй." timeout 60.0
        assert "Хм. Если так, то, полагаю, всё в порядке, но не переусердствуй."
    testcase d_0442:
        description "chapters/2/script-ch2_4.rpy:246 Я не переусердствую. …Честное слово."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Я не переусердствую. …Честное слово." timeout 60.0
        assert "Я не переусердствую. …Честное слово."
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
        advance until "Ну, ты казалась слишком напуганной, чтобы спросить Луизу что-нибудь, так что…" timeout 60.0
        assert "Ну, ты казалась слишком напуганной, чтобы спросить Луизу что-нибудь, так что…"
    testcase d_0445:
        description "chapters/2/script-ch2_4.rpy:278 А, да. По сравнению с утром, я думаю, мне на"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "А, да. По сравнению с утром, я думаю, мне намного лучше." timeout 60.0
        assert "А, да. По сравнению с утром, я думаю, мне намного лучше."
    testcase d_0446:
        description "chapters/2/script-ch2_4.rpy:283 Вот это облегчение."
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Вот это облегчение." timeout 60.0
        assert "Вот это облегчение."
    testcase d_0447:
        description "chapters/2/script-ch2_4.rpy:292 Я всё ещё чувствую некоторую вялость, но… Но"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Я всё ещё чувствую некоторую вялость, но… Но, думаю, я в основном в порядке." timeout 60.0
        assert "Я всё ещё чувствую некоторую вялость, но… Но, думаю, я в основном в порядке."
    testcase d_0448:
        description "chapters/2/script-ch2_4.rpy:295 Тебе лучше не переусердствовать. Отдыхай как"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "Тебе лучше не переусердствовать. Отдыхай как следует, пока полностью не выздоровеешь." timeout 60.0
        assert "Тебе лучше не переусердствовать. Отдыхай как следует, пока полностью не выздоровеешь."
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
        advance until "А? Не скажи, что ты ещё не ужинал?" timeout 60.0
        assert "А? Не скажи, что ты ещё не ужинал?"
    testcase d_0452:
        description "chapters/2/script-ch2_4.rpy:314 Да. Я патрулировал и упустил возможность пое"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да. Я патрулировал и упустил возможность поесть. Буду признателен, если есть что-нибудь." timeout 60.0
        assert "Да. Я патрулировал и упустил возможность поесть. Буду признателен, если есть что-нибудь."
    testcase d_0453:
        description "chapters/2/script-ch2_4.rpy:318 Если бы ты сказал, я бы приготовила. Сейчас "
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Если бы ты сказал, я бы приготовила. Сейчас принесу." timeout 60.0
        assert "Если бы ты сказал, я бы приготовила. Сейчас принесу."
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
        advance until "Это пустяк. Тогда я пойду на кухню и принесу тебе еду." timeout 60.0
        assert "Это пустяк. Тогда я пойду на кухню и принесу тебе еду."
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
        advance until "Да… У меня не было аппетита, так что ещё нет. Но если ты будешь со мной, Хирага-кун, я, возможно, смогу поесть." timeout 60.0
        assert "Да… У меня не было аппетита, так что ещё нет. Но если ты будешь со мной, Хирага-кун, я, возможно, смогу поесть."
    testcase d_0458:
        description "chapters/2/script-ch2_4.rpy:338 Кха!? Что это?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Кха!? Что это?" timeout 60.0
        assert "Кха!? Что это?"
    testcase d_0459:
        description "chapters/2/script-ch2_4.rpy:342 Ты её слишком балуешь. Она может поесть сама"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Ты её слишком балуешь. Она может поесть сама, не так ли?" timeout 60.0
        assert "Ты её слишком балуешь. Она может поесть сама, не так ли?"
    testcase d_0460:
        description "chapters/2/script-ch2_4.rpy:346 Луиза, успокойся. Есть в одиночестве, когда "
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Луиза, успокойся. Есть в одиночестве, когда ты прикована к кровати, — это невероятно одиноко, не так ли?" timeout 60.0
        assert "Луиза, успокойся. Есть в одиночестве, когда ты прикована к кровати, — это невероятно одиноко, не так ли?"
    testcase d_0461:
        description "chapters/2/script-ch2_4.rpy:349 Не только тело, но и дух должны поправиться."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Не только тело, но и дух должны поправиться. К тому же я тоже голоден, так что почему бы и нет — вместе поесть совсем не странно, не так ли?" timeout 60.0
        assert "Не только тело, но и дух должны поправиться. К тому же я тоже голоден, так что почему бы и нет — вместе поесть совсем не странно, не так ли?"
    testcase d_0462:
        description "chapters/2/script-ch2_4.rpy:352 Это странно."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Это странно." timeout 60.0
        assert "Это странно."
    testcase d_0463:
        description "chapters/2/script-ch2_4.rpy:356 Как это!?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Как это!?" timeout 60.0
        assert "Как это!?"
    testcase d_0464:
        description "chapters/2/script-ch2_4.rpy:359 Ты никогда не проявлял такого внимательного "
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Ты никогда не проявлял такого внимательного отношения до сих пор, не так ли?" timeout 60.0
        assert "Ты никогда не проявлял такого внимательного отношения до сих пор, не так ли?"
    testcase d_0465:
        description "chapters/2/script-ch2_4.rpy:362 И всё же ты добр к этой девушке. Ты бы подум"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "И всё же ты добр к этой девушке. Ты бы подумал, что это странно, не так ли?" timeout 60.0
        assert "И всё же ты добр к этой девушке. Ты бы подумал, что это странно, не так ли?"
    testcase d_0466:
        description "chapters/2/script-ch2_4.rpy:366 Ну, даже если ты так говоришь… Харуна из тог"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Ну, даже если ты так говоришь… Харуна из того же мира, что и я, и она больна. Что плохого в том, чтобы быть добрым к ней?" timeout 60.0
        assert "Ну, даже если ты так говоришь… Харуна из того же мира, что и я, и она больна. Что плохого в том, чтобы быть добрым к ней?"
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
        advance until "Я принесла тебе ужин. Суп немного остыл, но…" timeout 60.0
        assert "Я принесла тебе ужин. Суп немного остыл, но…"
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
        advance until "Извини, Сиеста-сан." timeout 60.0
        assert "Извини, Сиеста-сан."
    testcase d_0471:
        description "chapters/2/script-ch2_4.rpy:390 Нет-нет. Я привыкла готовить для тебя, Сайто"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Нет-нет. Я привыкла готовить для тебя, Сайто-сан." timeout 60.0
        assert "Нет-нет. Я привыкла готовить для тебя, Сайто-сан."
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
        advance until "…Это должна быть тёплая атмосфера, но почему-то воздух кажется странно тяжёлым." timeout 60.0
        assert "…Это должна быть тёплая атмосфера, но почему-то воздух кажется странно тяжёлым."
    testcase d_0475:
        description "chapters/2/script-ch2_4.rpy:401 Тогда, спасибо за еду."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Тогда, спасибо за еду." timeout 60.0
        assert "Тогда, спасибо за еду."
    testcase d_0476:
        description "chapters/2/script-ch2_4.rpy:404 Да, не переусердствуй."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Да, не переусердствуй." timeout 60.0
        assert "Да, не переусердствуй."
    testcase d_0477:
        description "chapters/2/script-ch2_4.rpy:407 Нет, это нормально."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Нет, это нормально." timeout 60.0
        assert "Нет, это нормально."
    testcase d_0478:
        description "chapters/2/script-ch2_4.rpy:410 И всё же… Тогда, может, я тебя накормлю? Дав"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "И всё же… Тогда, может, я тебя накормлю? Давай, открой ротик." timeout 60.0
        assert "И всё же… Тогда, может, я тебя накормлю? Давай, открой ротик."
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
        advance until "П-подожди минутку!? Сайто! Что ты делаешь!?" timeout 60.0
        assert "П-подожди минутку!? Сайто! Что ты делаешь!?"
    testcase d_0482:
        description "chapters/2/script-ch2_4.rpy:425 Что ты имеешь в виду — ужин."
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Что ты имеешь в виду — ужин." timeout 60.0
        assert "Что ты имеешь в виду — ужин."
    testcase d_0483:
        description "chapters/2/script-ch2_4.rpy:428 Я не об этом! Что за «открой ротик»!?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Я не об этом! Что за «открой ротик»!?" timeout 60.0
        assert "Я не об этом! Что за «открой ротик»!?"
    testcase d_0484:
        description "chapters/2/script-ch2_4.rpy:431 А? Что-то странное?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "А? Что-то странное?" timeout 60.0
        assert "А? Что-то странное?"
    testcase d_0485:
        description "chapters/2/script-ch2_4.rpy:435 Я говорю тебе, это странно!"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Я говорю тебе, это странно!" timeout 60.0
        assert "Я говорю тебе, это странно!"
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
        advance until "Что за липкое, балующее отношение!? Ты никогда не показывала мне ничего подобного!" timeout 60.0
        assert "Что за липкое, балующее отношение!? Ты никогда не показывала мне ничего подобного!"
    testcase d_0488:
        description "chapters/2/script-ch2_4.rpy:447 Но ты всегда в полном порядке, не так ли?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Но ты всегда в полном порядке, не так ли?" timeout 60.0
        assert "Но ты всегда в полном порядке, не так ли?"
    testcase d_0489:
        description "chapters/2/script-ch2_4.rpy:451 Эм, я не думаю, что это действительно пробле"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Эм, я не думаю, что это действительно проблема…" timeout 60.0
        assert "Эм, я не думаю, что это действительно проблема…"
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
        advance until "Ха!? К чему это!?" timeout 60.0
        assert "Ха!? К чему это!?"
    testcase d_0492:
        description "chapters/2/script-ch2_4.rpy:469 Ну, ты была раздражена всё это время. Я дума"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Ну, ты была раздражена всё это время. Я думал, ты уже поужинала, но, может, ты голодна и это делает тебя вспыльчивой." timeout 60.0
        assert "Ну, ты была раздражена всё это время. Я думал, ты уже поужинала, но, может, ты голодна и это делает тебя вспыльчивой."
    testcase d_0493:
        description "chapters/2/script-ch2_4.rpy:472 Я поужинала давно!"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Я поужинала давно!" timeout 60.0
        assert "Я поужинала давно!"
    testcase d_0494:
        description "chapters/2/script-ch2_4.rpy:475 Неужели? Но если ты так раздражена, то… ты н"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Неужели? Но если ты так раздражена, то… ты на диете или что-то в этом роде?" timeout 60.0
        assert "Неужели? Но если ты так раздражена, то… ты на диете или что-то в этом роде?"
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
        advance until "Тебе лучше прекратить." timeout 60.0
        assert "Тебе лучше прекратить."
    testcase d_0497:
        description "chapters/2/script-ch2_4.rpy:485 Пропускать приёмы пищи силой только разрушит"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Пропускать приёмы пищи силой только разрушит твоё здоровье и плохо повлияет на психическую стабильность — ничего хорошего из этого не выйдет." timeout 60.0
        assert "Пропускать приёмы пищи силой только разрушит твоё здоровье и плохо повлияет на психическую стабильность — ничего хорошего из этого не выйдет."
    testcase d_0498:
        description "chapters/2/script-ch2_4.rpy:489 Неправда! Я этого не делаю!"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Неправда! Я этого не делаю!" timeout 60.0
        assert "Неправда! Я этого не делаю!"
    testcase d_0499:
        description "chapters/2/script-ch2_4.rpy:493 Тогда всё в порядке. К тому же ты достаточно"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Тогда всё в порядке. К тому же ты достаточно привлекательна, как есть, так что если бы ты сделала что-то ненужное и получила откат, это было бы катастрофой." timeout 60.0
        assert "Тогда всё в порядке. К тому же ты достаточно привлекательна, как есть, так что если бы ты сделала что-то ненужное и получила откат, это было бы катастрофой."
    testcase d_0500:
        description "chapters/2/script-ch2_4.rpy:497 Эм… Я говорю тебе, о чём мы вообще говорим?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Эм… Я говорю тебе, о чём мы вообще говорим?" timeout 60.0
        assert "Эм… Я говорю тебе, о чём мы вообще говорим?"
    testcase d_0501:
        description "chapters/2/script-ch2_4.rpy:508 Ха!? К-к-к чему это!?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Ха!? К-к-к чему это!?" timeout 60.0
        assert "Ха!? К-к-к чему это!?"
    testcase d_0502:
        description "chapters/2/script-ch2_4.rpy:515 А, значит, это не так. Ты просто казалась за"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "А, значит, это не так. Ты просто казалась зацикленной на этом." timeout 60.0
        assert "А, значит, это не так. Ты просто казалась зацикленной на этом."
    testcase d_0503:
        description "chapters/2/script-ch2_4.rpy:519 Это и то — разные вещи! Почему я должна позв"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Это и то — разные вещи! Почему я должна позволять тебе кормить меня?!" timeout 60.0
        assert "Это и то — разные вещи! Почему я должна позволять тебе кормить меня?!"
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
        advance until "…Пока ты понимаешь." timeout 60.0
        assert "…Пока ты понимаешь."
    testcase d_0506:
        description "chapters/2/script-ch2_4.rpy:537 Ха!? К чему это!?"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Ха!? К чему это!?" timeout 60.0
        assert "Ха!? К чему это!?"
    testcase d_0507:
        description "chapters/2/script-ch2_4.rpy:543 Ну, ты была раздражена всё это время. Я поду"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "Ну, ты была раздражена всё это время. Я подумал, может, ты тоже хочешь лежать в кровати, вот и всё." timeout 60.0
        assert "Ну, ты была раздражена всё это время. Я подумал, может, ты тоже хочешь лежать в кровати, вот и всё."
    testcase d_0508:
        description "chapters/2/script-ch2_4.rpy:547 …Правда, разговор с тобой вызывает у меня го"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "…Правда, разговор с тобой вызывает у меня головную боль. Но я не собираюсь притворяться больной, чтобы лежать в кровати." timeout 60.0
        assert "…Правда, разговор с тобой вызывает у меня головную боль. Но я не собираюсь притворяться больной, чтобы лежать в кровати."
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
        advance until "Это так. Я, из всех людей." timeout 60.0
        assert "Это так. Я, из всех людей."
    testcase d_0511:
        description "chapters/2/script-ch2_4.rpy:563 Никакого странного смысла в этом нет, ладно?"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "Никакого странного смысла в этом нет, ладно? Харуна больна, так что ухаживать за ней — это нормально, верно?" timeout 60.0
        assert "Никакого странного смысла в этом нет, ладно? Харуна больна, так что ухаживать за ней — это нормально, верно?"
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
        advance until "Я не зашёл так далеко. Почему ты злишься на то, что я ухаживаю за больным человеком?" timeout 60.0
        assert "Я не зашёл так далеко. Почему ты злишься на то, что я ухаживаю за больным человеком?"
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
        advance until "Пожалуйста, достаточно." timeout 60.0
        assert "Пожалуйста, достаточно."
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
        advance until "Хирага-кун — не инструмент мадемуазель Луизы. Ты из всех людей должна это знать, не так ли?" timeout 60.0
        assert "Хирага-кун — не инструмент мадемуазель Луизы. Ты из всех людей должна это знать, не так ли?"
    testcase d_0518:
        description "chapters/2/script-ch2_4.rpy:592 Я… У меня нет причин слушать это от тебя!"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "Я… У меня нет причин слушать это от тебя!" timeout 60.0
        assert "Я… У меня нет причин слушать это от тебя!"
    testcase d_0519:
        description "chapters/2/script-ch2_4.rpy:595 И что ещё! Больная, больная, больная — неуже"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "И что ещё! Больная, больная, больная — неужели быть больным так уж здорово? Мне больше не нужен Сайто!" timeout 60.0
        assert "И что ещё! Больная, больная, больная — неужели быть больным так уж здорово? Мне больше не нужен Сайто!"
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
        advance until "Глупая собака! Глупый фамильяр! Глупый Сайто!" timeout 60.0
        assert "Глупая собака! Глупый фамильяр! Глупый Сайто!"
    testcase d_0522:
        description "chapters/2/script-ch2_4.rpy:606 Честно говоря, мне уже всё равно!"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "Честно говоря, мне уже всё равно!" timeout 60.0
        assert "Честно говоря, мне уже всё равно!"
    testcase d_0523:
        description "chapters/2/script-ch2_4b.rpy:11 Из-за переполоха раньше вся академия будто в"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Из-за переполоха раньше вся академия будто волнуется." timeout 60.0
        assert "Из-за переполоха раньше вся академия будто волнуется."
    testcase d_0524:
        description "chapters/2/script-ch2_4b.rpy:14 Что поделать. При таком шумном переполохе ег"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Что поделать. При таком шумном переполохе его услышишь, даже если не видел." timeout 60.0
        assert "Что поделать. При таком шумном переполохе его услышишь, даже если не видел."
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
        advance until "Я думала, куда ты бродишь, а вот ты где." timeout 60.0
        assert "Я думала, куда ты бродишь, а вот ты где."
    testcase d_0528:
        description "chapters/2/script-ch2_4b.rpy:29 Господи, бродишь сам по себе вдали от своей "
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Господи, бродишь сам по себе вдали от своей госпожи — о чём ты думаешь?" timeout 60.0
        assert "Господи, бродишь сам по себе вдали от своей госпожи — о чём ты думаешь?"
    testcase d_0529:
        description "chapters/2/script-ch2_4b.rpy:33 Потому что я не знаю, когда этот бомбист мож"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Потому что я не знаю, когда этот бомбист может вернуться." timeout 60.0
        assert "Потому что я не знаю, когда этот бомбист может вернуться."
    testcase d_0530:
        description "chapters/2/script-ch2_4b.rpy:36 Поэтому я подумал, что кто-то должен патрули"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Поэтому я подумал, что кто-то должен патрулировать." timeout 60.0
        assert "Поэтому я подумал, что кто-то должен патрулировать."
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
        advance until "Это было бездумно с моей стороны. Прости." timeout 60.0
        assert "Это было бездумно с моей стороны. Прости."
    testcase d_0533:
        description "chapters/2/script-ch2_4b.rpy:48 На самом деле я бы тех подозрительных типов "
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "На самом деле я бы тех подозрительных типов снесла своей магией и поймала." timeout 60.0
        assert "На самом деле я бы тех подозрительных типов снесла своей магией и поймала."
    testcase d_0534:
        description "chapters/2/script-ch2_4b.rpy:51 Нет-нет, если ты снесёшь их магией, их жизни"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Нет-нет, если ты снесёшь их магией, их жизни окажутся в опасности." timeout 60.0
        assert "Нет-нет, если ты снесёшь их магией, их жизни окажутся в опасности."
    testcase d_0535:
        description "chapters/2/script-ch2_4b.rpy:55 Во-первых, твоя магия — это то, что другие н"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Во-первых, твоя магия — это то, что другие не должны знать, верно? Тебе нельзя использовать её так легкомысленно." timeout 60.0
        assert "Во-первых, твоя магия — это то, что другие не должны знать, верно? Тебе нельзя использовать её так легкомысленно."
    testcase d_0536:
        description "chapters/2/script-ch2_4b.rpy:59 Я знаю это и без твоих слов, Сайто. Что «Пус"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Я знаю это и без твоих слов, Сайто. Что «Пустоту» я никому не должна рассказывать." timeout 60.0
        assert "Я знаю это и без твоих слов, Сайто. Что «Пустоту» я никому не должна рассказывать."
    testcase d_0537:
        description "chapters/2/script-ch2_4b.rpy:63 Но все думают, что я не умею хорошо использо"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Но все думают, что я не умею хорошо использовать магию. Для всех я «Луиза-Нулиза»." timeout 60.0
        assert "Но все думают, что я не умею хорошо использовать магию. Для всех я «Луиза-Нулиза»."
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
        advance until "Я знаю." timeout 60.0
        assert "Я знаю."
    testcase d_0540:
        description "chapters/2/script-ch2_4b.rpy:77 Ч-что, вдруг?"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Ч-что, вдруг?" timeout 60.0
        assert "Ч-что, вдруг?"
    testcase d_0541:
        description "chapters/2/script-ch2_4b.rpy:83 Даже если больше никто в этом мире не знает,"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Даже если больше никто в этом мире не знает, я знаю. Так что не делай такое лицо." timeout 60.0
        assert "Даже если больше никто в этом мире не знает, я знаю. Так что не делай такое лицо."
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
        advance until "Я сказал, не делай такое плачущее лицо. Это не похоже на тебя, Луиза." timeout 60.0
        assert "Я сказал, не делай такое плачущее лицо. Это не похоже на тебя, Луиза."
    testcase d_0544:
        description "chapters/2/script-ch2_4b.rpy:95 К-кто делает плачущее лицо! Я не такая!"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "К-кто делает плачущее лицо! Я не такая!" timeout 60.0
        assert "К-кто делает плачущее лицо! Я не такая!"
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
        advance until "…Ты говоришь это уже слишком легкомысленно." timeout 60.0
        assert "…Ты говоришь это уже слишком легкомысленно."
    testcase d_0547:
        description "chapters/2/script-ch2_4b.rpy:111 Это не легкомысленно. Ну, я не понимаю дворя"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Это не легкомысленно. Ну, я не понимаю дворянскую гордость и всё такое." timeout 60.0
        assert "Это не легкомысленно. Ну, я не понимаю дворянскую гордость и всё такое."
    testcase d_0548:
        description "chapters/2/script-ch2_4b.rpy:115 Ты сама знаешь, что ты не «Луиза-Нулиза». Чт"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Ты сама знаешь, что ты не «Луиза-Нулиза». Что бы ни говорили другие, это точно." timeout 60.0
        assert "Ты сама знаешь, что ты не «Луиза-Нулиза». Что бы ни говорили другие, это точно."
    testcase d_0549:
        description "chapters/2/script-ch2_4b.rpy:119 Да… это так. Это правда."
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Да… это так. Это правда." timeout 60.0
        assert "Да… это так. Это правда."
    testcase d_0550:
        description "chapters/2/script-ch2_4b.rpy:125 Когда-нибудь настанет день, когда ты сможешь"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Когда-нибудь настанет день, когда ты сможешь рассказать." timeout 60.0
        assert "Когда-нибудь настанет день, когда ты сможешь рассказать."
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
        advance until "Сейчас ты единственный носитель «Пустоты» в этой стране, так что…" timeout 60.0
        assert "Сейчас ты единственный носитель «Пустоты» в этой стране, так что…"
    testcase d_0553:
        description "chapters/2/script-ch2_4b.rpy:135 Если бы это стало известно, тобой могли бы в"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Если бы это стало известно, тобой могли бы воспользоваться во зло, поэтому ты должна держать это в секрете, верно?" timeout 60.0
        assert "Если бы это стало известно, тобой могли бы воспользоваться во зло, поэтому ты должна держать это в секрете, верно?"
    testcase d_0554:
        description "chapters/2/script-ch2_4b.rpy:138 Д-да. Её Высочество говорила это, но…"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Д-да. Её Высочество говорила это, но…" timeout 60.0
        assert "Д-да. Её Высочество говорила это, но…"
    testcase d_0555:
        description "chapters/2/script-ch2_4b.rpy:142 То есть, другими словами, когда люди, которы"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "То есть, другими словами, когда люди, которые подумают воспользоваться тобой, исчезнут, ты сможешь открыто заявить об этом, верно?" timeout 60.0
        assert "То есть, другими словами, когда люди, которые подумают воспользоваться тобой, исчезнут, ты сможешь открыто заявить об этом, верно?"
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
        advance until "Тогда то, что тебе следует делать, — оттачивать магию и становиться сильнее. Если ты сможешь служить Её Высочеству, всё будет в порядке." timeout 60.0
        assert "Тогда то, что тебе следует делать, — оттачивать магию и становиться сильнее. Если ты сможешь служить Её Высочеству, всё будет в порядке."
    testcase d_0558:
        description "chapters/2/script-ch2_4b.rpy:152 …Когда я тебя слушаю, мир кажется ужасно про"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "…Когда я тебя слушаю, мир кажется ужасно простым." timeout 60.0
        assert "…Когда я тебя слушаю, мир кажется ужасно простым."
    testcase d_0559:
        description "chapters/2/script-ch2_4b.rpy:156 Что, это плохо?"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Что, это плохо?" timeout 60.0
        assert "Что, это плохо?"
    testcase d_0560:
        description "chapters/2/script-ch2_4b.rpy:159 Если бы всё шло так легко, никому не пришлос"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Если бы всё шло так легко, никому не пришлось бы бороться." timeout 60.0
        assert "Если бы всё шло так легко, никому не пришлось бы бороться."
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
        advance until "Тогда я вернусь в комнату. Ты постарайся на патруле." timeout 60.0
        assert "Тогда я вернусь в комнату. Ты постарайся на патруле."
    testcase d_0564:
        description "chapters/2/script-ch2_4b.rpy:172 Понял. Я тщательно патрулирую."
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "Понял. Я тщательно патрулирую." timeout 60.0
        assert "Понял. Я тщательно патрулирую."
    testcase d_0565:
        description "chapters/2/script-ch2_4b.rpy:182 Похоже, здесь ничего особенно плохого нет…"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Похоже, здесь ничего особенно плохого нет…" timeout 60.0
        assert "Похоже, здесь ничего особенно плохого нет…"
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
        advance until "Слава богу, Сайто-сан, ты в безопасности." timeout 60.0
        assert "Слава богу, Сайто-сан, ты в безопасности."
    testcase d_0569:
        description "chapters/2/script-ch2_4b.rpy:198 А? В безопасности?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "А? В безопасности?" timeout 60.0
        assert "А? В безопасности?"
    testcase d_0570:
        description "chapters/2/script-ch2_4b.rpy:202 Раньше снаружи был громкий взрыв, не так ли?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Раньше снаружи был громкий взрыв, не так ли?" timeout 60.0
        assert "Раньше снаружи был громкий взрыв, не так ли?"
    testcase d_0571:
        description "chapters/2/script-ch2_4b.rpy:205 Потом учителя академии сказали: «Простолюдин"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Потом учителя академии сказали: «Простолюдинам не выходить наружу»…" timeout 60.0
        assert "Потом учителя академии сказали: «Простолюдинам не выходить наружу»…"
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
        advance until "Я так волновалась, думая, а вдруг с тобой что-то случилось, Сайто-сан…" timeout 60.0
        assert "Я так волновалась, думая, а вдруг с тобой что-то случилось, Сайто-сан…"
    testcase d_0574:
        description "chapters/2/script-ch2_4b.rpy:215 Я в порядке, как видишь. Сейчас я патрулирую"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Я в порядке, как видишь. Сейчас я патрулирую, чтобы проверить, нет ли опасности." timeout 60.0
        assert "Я в порядке, как видишь. Сейчас я патрулирую, чтобы проверить, нет ли опасности."
    testcase d_0575:
        description "chapters/2/script-ch2_4b.rpy:219 Неужели. Сайто-сан, ты правда надёжный."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Неужели. Сайто-сан, ты правда надёжный." timeout 60.0
        assert "Неужели. Сайто-сан, ты правда надёжный."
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
        advance until "Но что, чёрт возьми, произошло?" timeout 60.0
        assert "Но что, чёрт возьми, произошло?"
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
        advance until "Подозрительный человек проник внутрь." timeout 60.0
        assert "Подозрительный человек проник внутрь."
    testcase d_0580:
        description "chapters/2/script-ch2_4b.rpy:239 Подозрительный человек?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Подозрительный человек?" timeout 60.0
        assert "Подозрительный человек?"
    testcase d_0581:
        description "chapters/2/script-ch2_4b.rpy:243 Да. Парень, который вчера пытался забрать Ха"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Да. Парень, который вчера пытался забрать Харуну, и его сообщник, который использует бомбы." timeout 60.0
        assert "Да. Парень, который вчера пытался забрать Харуну, и его сообщник, который использует бомбы."
    testcase d_0582:
        description "chapters/2/script-ch2_4b.rpy:247 Эти люди проникли на территорию академии!?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Эти люди проникли на территорию академии!?" timeout 60.0
        assert "Эти люди проникли на территорию академии!?"
    testcase d_0583:
        description "chapters/2/script-ch2_4b.rpy:250 А, да. Я, Луиза и остальные побили их, но он"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "А, да. Я, Луиза и остальные побили их, но они сбежали." timeout 60.0
        assert "А, да. Я, Луиза и остальные побили их, но они сбежали."
    testcase d_0584:
        description "chapters/2/script-ch2_4b.rpy:253 Поэтому я патрулирую, чтобы проверить, не ве"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Поэтому я патрулирую, чтобы проверить, не вернулись ли они снова." timeout 60.0
        assert "Поэтому я патрулирую, чтобы проверить, не вернулись ли они снова."
    testcase d_0585:
        description "chapters/2/script-ch2_4b.rpy:257 Неужели. Как и подобает тебе, Сайто-сан."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Неужели. Как и подобает тебе, Сайто-сан." timeout 60.0
        assert "Неужели. Как и подобает тебе, Сайто-сан."
    testcase d_0586:
        description "chapters/2/script-ch2_4b.rpy:260 Нет, это не так уж важно. Я могу только стол"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Нет, это не так уж важно. Я могу только столько." timeout 60.0
        assert "Нет, это не так уж важно. Я могу только столько."
    testcase d_0587:
        description "chapters/2/script-ch2_4b.rpy:264 Нет, это ВАЖНО. И всё же ты не хвастаешься э"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Нет, это ВАЖНО. И всё же ты не хвастаешься этим… Ты так скромен, Сайто-сан." timeout 60.0
        assert "Нет, это ВАЖНО. И всё же ты не хвастаешься этим… Ты так скромен, Сайто-сан."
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
        advance until "Если меня так открыто хвалят, я смущусь." timeout 60.0
        assert "Если меня так открыто хвалят, я смущусь."
    testcase d_0590:
        description "chapters/2/script-ch2_4b.rpy:276 Эта Луиза снова натворила."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Эта Луиза снова натворила." timeout 60.0
        assert "Эта Луиза снова натворила."
    testcase d_0591:
        description "chapters/2/script-ch2_4b.rpy:279 О боже, мадемуазель Вальер?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "О боже, мадемуазель Вальер?" timeout 60.0
        assert "О боже, мадемуазель Вальер?"
    testcase d_0592:
        description "chapters/2/script-ch2_4b.rpy:283 Именно, она снова позволила магии выйти из-п"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Именно, она снова позволила магии выйти из-под контроля. Она проделала огромную дыру во дворе." timeout 60.0
        assert "Именно, она снова позволила магии выйти из-под контроля. Она проделала огромную дыру во дворе."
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
        advance until "Поэтому сейчас они как раз восстанавливают двор снаружи." timeout 60.0
        assert "Поэтому сейчас они как раз восстанавливают двор снаружи."
    testcase d_0595:
        description "chapters/2/script-ch2_4b.rpy:293 Думаю, они говорят людям не выходить наружу,"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Думаю, они говорят людям не выходить наружу, потому что там опасно под ногами." timeout 60.0
        assert "Думаю, они говорят людям не выходить наружу, потому что там опасно под ногами."
    testcase d_0596:
        description "chapters/2/script-ch2_4b.rpy:297 Это ложь, не так ли?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Это ложь, не так ли?" timeout 60.0
        assert "Это ложь, не так ли?"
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
        advance until "Потому что если тот недавний взрыв был делом мадемуазель Вальер, тебе незачем было бы патрулировать, Сайто-сан." timeout 60.0
        assert "Потому что если тот недавний взрыв был делом мадемуазель Вальер, тебе незачем было бы патрулировать, Сайто-сан."
    testcase d_0599:
        description "chapters/2/script-ch2_4b.rpy:307 Ты соврал специально, чтобы я не волновалась"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Ты соврал специально, чтобы я не волновалась, не так ли, Сайто-сан?" timeout 60.0
        assert "Ты соврал специально, чтобы я не волновалась, не так ли, Сайто-сан?"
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
        advance until "У-фу-фу… Сайто-сан, ты так добр." timeout 60.0
        assert "У-фу-фу… Сайто-сан, ты так добр."
    testcase d_0602:
        description "chapters/2/script-ch2_4b.rpy:320 А, нет. Это не так уж важно."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "А, нет. Это не так уж важно." timeout 60.0
        assert "А, нет. Это не так уж важно."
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
        advance until "Я знаю, что снаружи произошёл огромный взрыв, но, к сожалению, я не видел, что именно случилось…" timeout 60.0
        assert "Я знаю, что снаружи произошёл огромный взрыв, но, к сожалению, я не видел, что именно случилось…"
    testcase d_0606:
        description "chapters/2/script-ch2_4b.rpy:338 Неужели. Интересно, что, чёрт возьми, произо"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Неужели. Интересно, что, чёрт возьми, произошло." timeout 60.0
        assert "Неужели. Интересно, что, чёрт возьми, произошло."
    testcase d_0607:
        description "chapters/2/script-ch2_4b.rpy:341 Я не знаю, но если это был не несчастный слу"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Я не знаю, но если это был не несчастный случай и кто-то подозрительный проник внутрь, это было бы проблемой." timeout 60.0
        assert "Я не знаю, но если это был не несчастный случай и кто-то подозрительный проник внутрь, это было бы проблемой."
    testcase d_0608:
        description "chapters/2/script-ch2_4b.rpy:344 Поэтому я вот так патрулирую."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Поэтому я вот так патрулирую." timeout 60.0
        assert "Поэтому я вот так патрулирую."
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
        advance until "Всё в порядке. Люди здесь, чтобы делать то, что могут. Вот что я думаю." timeout 60.0
        assert "Всё в порядке. Люди здесь, чтобы делать то, что могут. Вот что я думаю."
    testcase d_0612:
        description "chapters/2/script-ch2_4b.rpy:359 Да, ты права. Как и подобает Сиесте. Ты гово"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Да, ты права. Как и подобает Сиесте. Ты говоришь хорошие вещи." timeout 60.0
        assert "Да, ты права. Как и подобает Сиесте. Ты говоришь хорошие вещи."
    testcase d_0613:
        description "chapters/2/script-ch2_4b.rpy:363 О, перестань. Это не так уж важно."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "О, перестань. Это не так уж важно." timeout 60.0
        assert "О, перестань. Это не так уж важно."
    testcase d_0614:
        description "chapters/2/script-ch2_4b.rpy:368 Тогда, если увидишь кого-то незнакомого или "
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Тогда, если увидишь кого-то незнакомого или подозрительного, не мог бы ты сообщить мне или учителям академии?" timeout 60.0
        assert "Тогда, если увидишь кого-то незнакомого или подозрительного, не мог бы ты сообщить мне или учителям академии?"
    testcase d_0615:
        description "chapters/2/script-ch2_4b.rpy:371 Да, поняла. Ты тоже береги себя, Сайто-сан."
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "Да, поняла. Ты тоже береги себя, Сайто-сан." timeout 60.0
        assert "Да, поняла. Ты тоже береги себя, Сайто-сан."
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
        advance until "Любой обычный человек и думать не станет совать нос во что-то столь хлопотное." timeout 60.0
        assert "Любой обычный человек и думать не станет совать нос во что-то столь хлопотное."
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
        advance until "Только вот редкое исключение — это ты, напарник." timeout 60.0
        assert "Только вот редкое исключение — это ты, напарник."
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
        advance until "Ох, это же Дорогой. Что ты делаешь в таком месте?" timeout 60.0
        assert "Ох, это же Дорогой. Что ты делаешь в таком месте?"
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
        advance until "Я переживал, что те снова вернутся, так что немного патрулировал." timeout 60.0
        assert "Я переживал, что те снова вернутся, так что немного патрулировал."
    testcase d_0626:
        description "chapters/2/script-ch2_4c.rpy:45 Ну и, само собой, Дорогой! И смелая твоя сто"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Ну и, само собой, Дорогой! И смелая твоя сторона меня тоже заводит!" timeout 60.0
        assert "Ну и, само собой, Дорогой! И смелая твоя сторона меня тоже заводит!"
    testcase d_0627:
        description "chapters/2/script-ch2_4c.rpy:48 А что насчёт тебя, Кирхе — почему ты вернула"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "А что насчёт тебя, Кирхе — почему ты вернулась? Те ещё могут быть здесь." timeout 60.0
        assert "А что насчёт тебя, Кирхе — почему ты вернулась? Те ещё могут быть здесь."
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
        advance until "Побеспокоился бы о любом." timeout 60.0
        assert "Побеспокоился бы о любом."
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
        advance until "Как я мог бы? По крайней мере, если это кто-то из знакомых, переживать будет любой." timeout 60.0
        assert "Как я мог бы? По крайней мере, если это кто-то из знакомых, переживать будет любой."
    testcase d_0633:
        description "chapters/2/script-ch2_4c.rpy:73 Хм. Дорогой, у тебя действительно широкие вз"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Хм. Дорогой, у тебя действительно широкие взгляды." timeout 60.0
        assert "Хм. Дорогой, у тебя действительно широкие взгляды."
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
        advance until "Потому что это ты, Кирхе, я и волнуюсь." timeout 60.0
        assert "Потому что это ты, Кирхе, я и волнуюсь."
    testcase d_0637:
        description "chapters/2/script-ch2_4c.rpy:90 Ах, какой же ты неоткровенный."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Ах, какой же ты неоткровенный." timeout 60.0
        assert "Ах, какой же ты неоткровенный."
    testcase d_0638:
        description "chapters/2/script-ch2_4c.rpy:95 Хоть бы серьёзно отнёсся. Я знаю, что ты сил"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Хоть бы серьёзно отнёсся. Я знаю, что ты сильна, Кирхе, но противники — неизвестные." timeout 60.0
        assert "Хоть бы серьёзно отнёсся. Я знаю, что ты сильна, Кирхе, но противники — неизвестные."
    testcase d_0639:
        description "chapters/2/script-ch2_4c.rpy:99 Я не расслабляюсь. Бой может случиться в люб"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Я не расслабляюсь. Бой может случиться в любую минуту. …Но твои откровенные слова меня радуют, Дорогой." timeout 60.0
        assert "Я не расслабляюсь. Бой может случиться в любую минуту. …Но твои откровенные слова меня радуют, Дорогой."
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
        advance until "Нет девчонки, которая не обрадовалась бы рыцарю, дорожащему ею." timeout 60.0
        assert "Нет девчонки, которая не обрадовалась бы рыцарю, дорожащему ею."
    testcase d_0642:
        description "chapters/2/script-ch2_4c.rpy:115 Это не то чтобы я волновался за тебя."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Это не то чтобы я волновался за тебя." timeout 60.0
        assert "Это не то чтобы я волновался за тебя."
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
        advance until "Ну, из встреченных мной магов ты довольно сильная, Кирхе. Разве не будет неучтиво волноваться о тебе?" timeout 60.0
        assert "Ну, из встреченных мной магов ты довольно сильная, Кирхе. Разве не будет неучтиво волноваться о тебе?"
    testcase d_0645:
        description "chapters/2/script-ch2_4c.rpy:128 Оценка в целом верна, но выражаться так неуч"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Оценка в целом верна, но выражаться так неучтиво." timeout 60.0
        assert "Оценка в целом верна, но выражаться так неучтиво."
    testcase d_0646:
        description "chapters/2/script-ch2_4c.rpy:132 Ух. П-правда. Прости."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Ух. П-правда. Прости." timeout 60.0
        assert "Ух. П-правда. Прости."
    testcase d_0647:
        description "chapters/2/script-ch2_4c.rpy:136 Ничего. Только впредь будь осторожнее."
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Ничего. Только впредь будь осторожнее." timeout 60.0
        assert "Ничего. Только впредь будь осторожнее."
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
        advance until "В конце концов, что ты тут делаешь, Кирхе?" timeout 60.0
        assert "В конце концов, что ты тут делаешь, Кирхе?"
    testcase d_0650:
        description "chapters/2/script-ch2_4c.rpy:147 Я подумала, не осталось ли следов тех людей,"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Я подумала, не осталось ли следов тех людей, хоть немного. Просто осматривалась." timeout 60.0
        assert "Я подумала, не осталось ли следов тех людей, хоть немного. Просто осматривалась."
    testcase d_0651:
        description "chapters/2/script-ch2_4c.rpy:150 И что-нибудь поняла, Кирхе?"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "И что-нибудь поняла, Кирхе?" timeout 60.0
        assert "И что-нибудь поняла, Кирхе?"
    testcase d_0652:
        description "chapters/2/script-ch2_4c.rpy:153 Насчёт взрыва — следов применения бомбы или "
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Насчёт взрыва — следов применения бомбы или магии нет. Ну, по крайней мере это." timeout 60.0
        assert "Насчёт взрыва — следов применения бомбы или магии нет. Ну, по крайней мере это."
    testcase d_0653:
        description "chapters/2/script-ch2_4c.rpy:156 Правда, профессор Кольбер забрал землю вокру"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "Правда, профессор Кольбер забрал землю вокруг в свою исследовательскую комнату, так что, вероятно, он тоже намерен кое-что проверить." timeout 60.0
        assert "Правда, профессор Кольбер забрал землю вокруг в свою исследовательскую комнату, так что, вероятно, он тоже намерен кое-что проверить."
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
        advance until "Поняла. И тебе удачи в патруле, Дорогой." timeout 60.0
        assert "Поняла. И тебе удачи в патруле, Дорогой."
    testcase d_0656:
        description "chapters/2/script-ch2_4c.rpy:173 Похоже, здесь особого ущерба нет. …Эй, тут Т"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Похоже, здесь особого ущерба нет. …Эй, тут Табита." timeout 60.0
        assert "Похоже, здесь особого ущерба нет. …Эй, тут Табита."
    testcase d_0657:
        description "chapters/2/script-ch2_4c.rpy:180 Она просто читает книгу, как ни в чём не быв"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Она просто читает книгу, как ни в чём не бывало. Будто той суматохи вообще не было." timeout 60.0
        assert "Она просто читает книгу, как ни в чём не бывало. Будто той суматохи вообще не было."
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
        advance until "Тот взрыв только что. Слышен был сильный шум снаружи, помнишь?" timeout 60.0
        assert "Тот взрыв только что. Слышен был сильный шум снаружи, помнишь?"
    testcase d_0661:
        description "chapters/2/script-ch2_4c.rpy:192 …Угу."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Угу." timeout 60.0
        assert "…Угу."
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
        advance until "Потому что я переживал за Табиту." timeout 60.0
        assert "Потому что я переживал за Табиту."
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
        advance until "Когда тебя так мастерски игнорируют, это даже освежает…" timeout 60.0
        assert "Когда тебя так мастерски игнорируют, это даже освежает…"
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
        advance until "Эм… это, кажется, не моё воображение, да?" timeout 60.0
        assert "Эм… это, кажется, не моё воображение, да?"
    testcase d_0674:
        description "chapters/2/script-ch2_4c.rpy:240 Спросишь «почему»… наверное, просто стало лю"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Спросишь «почему»… наверное, просто стало любопытно." timeout 60.0
        assert "Спросишь «почему»… наверное, просто стало любопытно."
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
        advance until "Эм, эм… я понятия не имею, как на это реагировать!" timeout 60.0
        assert "Эм, эм… я понятия не имею, как на это реагировать!"
    testcase d_0678:
        description "chapters/2/script-ch2_4c.rpy:253 Кажется, она меня не ненавидит, но…"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Кажется, она меня не ненавидит, но…" timeout 60.0
        assert "Кажется, она меня не ненавидит, но…"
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
        advance until "Уф, такую паузу я не выдерживаю." timeout 60.0
        assert "Уф, такую паузу я не выдерживаю."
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
        advance until "Н-да…" timeout 60.0
        assert "Н-да…"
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
        advance until "Н-нет, ничего такого… просто ничего." timeout 60.0
        assert "Н-нет, ничего такого… просто ничего."
    testcase d_0687:
        description "chapters/2/script-ch2_4c.rpy:302 Не знаю почему, но, может, она не в духе. Ил"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Не знаю почему, но, может, она не в духе. Или я мешаю её чтению." timeout 60.0
        assert "Не знаю почему, но, может, она не в духе. Или я мешаю её чтению."
    testcase d_0688:
        description "chapters/2/script-ch2_4c.rpy:305 Э-это, я не помешал? Извини."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Э-это, я не помешал? Извини." timeout 60.0
        assert "Э-это, я не помешал? Извини."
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
        advance until "А? А, э-э, я патрулирую академию." timeout 60.0
        assert "А? А, э-э, я патрулирую академию."
    testcase d_0691:
        description "chapters/2/script-ch2_4c.rpy:316 …Так. Удачи."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Так. Удачи." timeout 60.0
        assert "…Так. Удачи."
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
        advance until "Хмм. Ничего не понятно, но то, что здесь всё в порядке, я уяснил." timeout 60.0
        assert "Хмм. Ничего не понятно, но то, что здесь всё в порядке, я уяснил."
    testcase d_0694:
        description "chapters/2/script-ch2_4c.rpy:327 Скорее всего, та просто не заметила, а?"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Скорее всего, та просто не заметила, а?" timeout 60.0
        assert "Скорее всего, та просто не заметила, а?"
    testcase d_0695:
        description "chapters/2/script-ch2_4c.rpy:331 …Я верю в Табиту."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "…Я верю в Табиту." timeout 60.0
        assert "…Я верю в Табиту."
    testcase d_0696:
        description "chapters/2/script-ch2_4c.rpy:335 Глаза у тебя метутся, напарник."
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "Глаза у тебя метутся, напарник." timeout 60.0
        assert "Глаза у тебя метутся, напарник."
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
        advance until "А-а!?" timeout 60.0
        assert "А-а!?"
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
        advance until "А, нет. Дверь вдруг открылась, я просто немного испугалась. Но что случилось?" timeout 60.0
        assert "А, нет. Дверь вдруг открылась, я просто немного испугалась. Но что случилось?"
    testcase d_0703:
        description "chapters/2/script-ch2_4c.rpy:374 Да, сейчас был сильный шум, верно?"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Да, сейчас был сильный шум, верно?" timeout 60.0
        assert "Да, сейчас был сильный шум, верно?"
    testcase d_0704:
        description "chapters/2/script-ch2_4c.rpy:377 Да. Сильный шум, как от фейерверка."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Да. Сильный шум, как от фейерверка." timeout 60.0
        assert "Да. Сильный шум, как от фейерверка."
    testcase d_0705:
        description "chapters/2/script-ch2_4c.rpy:380 На самом деле, во дворе произошёл взрыв."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "На самом деле, во дворе произошёл взрыв." timeout 60.0
        assert "На самом деле, во дворе произошёл взрыв."
    testcase d_0706:
        description "chapters/2/script-ch2_4c.rpy:383 Взрыв!?"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Взрыв!?" timeout 60.0
        assert "Взрыв!?"
    testcase d_0707:
        description "chapters/2/script-ch2_4c.rpy:386 Да. …Те, кто преследовал тебя вчера, проникл"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Да. …Те, кто преследовал тебя вчера, проникли в академию." timeout 60.0
        assert "Да. …Те, кто преследовал тебя вчера, проникли в академию."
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
        advance until "Мы их отогнали, но… они могут вернуться, так что я патрулировал академию." timeout 60.0
        assert "Мы их отогнали, но… они могут вернуться, так что я патрулировал академию."
    testcase d_0710:
        description "chapters/2/script-ch2_4c.rpy:395 А…… Да, поняла. Хирага-кун, есть ли что-то, "
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "А…… Да, поняла. Хирага-кун, есть ли что-то, о чём мне стоит помнить…?" timeout 60.0
        assert "А…… Да, поняла. Хирага-кун, есть ли что-то, о чём мне стоит помнить…?"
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
        advance until "Как бы то ни было, я рад, что ты в порядке, Харуна." timeout 60.0
        assert "Как бы то ни было, я рад, что ты в порядке, Харуна."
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
        advance until "Те охотились на тебя, правда? Мне показалось, будет беда, если тебя найдут." timeout 60.0
        assert "Те охотились на тебя, правда? Мне показалось, будет беда, если тебя найдут."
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
        advance until "Конечно. Это же очевидно, верно?" timeout 60.0
        assert "Конечно. Это же очевидно, верно?"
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
        advance until "Да, я буду осторожна. Сиеста-сан тоже предупредила меня, что меня не должны увидеть люди из академии." timeout 60.0
        assert "Да, я буду осторожна. Сиеста-сан тоже предупредила меня, что меня не должны увидеть люди из академии."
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
        advance until "Да. Я, как мне сказали, не собираюсь выходить из этой комнаты." timeout 60.0
        assert "Да. Я, как мне сказали, не собираюсь выходить из этой комнаты."
    testcase d_0724:
        description "chapters/2/script-ch2_4c.rpy:453 Хорошо, тогда всё будет хорошо."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Хорошо, тогда всё будет хорошо." timeout 60.0
        assert "Хорошо, тогда всё будет хорошо."
    testcase d_0725:
        description "chapters/2/script-ch2_4c.rpy:456 Просто… девушки вокруг меня в основном рвутс"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Просто… девушки вокруг меня в основном рвутся вперёд, так что… я начал беспокоиться." timeout 60.0
        assert "Просто… девушки вокруг меня в основном рвутся вперёд, так что… я начал беспокоиться."
    testcase d_0726:
        description "chapters/2/script-ch2_4c.rpy:459 Хирага-кун… ты действительно встречаешься со"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Хирага-кун… ты действительно встречаешься со множеством девушек?" timeout 60.0
        assert "Хирага-кун… ты действительно встречаешься со множеством девушек?"
    testcase d_0727:
        description "chapters/2/script-ch2_4c.rpy:464 Н-нет… я ни с кем не встречаюсь. Впрочем, Лу"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Н-нет… я ни с кем не встречаюсь. Впрочем, Луиза в основном обращается со мной как с фамильяром." timeout 60.0
        assert "Н-нет… я ни с кем не встречаюсь. Впрочем, Луиза в основном обращается со мной как с фамильяром."
    testcase d_0728:
        description "chapters/2/script-ch2_4c.rpy:467 Но… вроде ты ладишь со всеми девушками…"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Но… вроде ты ладишь со всеми девушками…" timeout 60.0
        assert "Но… вроде ты ладишь со всеми девушками…"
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
        advance until "Ладно, я пойду, патрулирую остальное." timeout 60.0
        assert "Ладно, я пойду, патрулирую остальное."
    testcase d_0734:
        description "chapters/2/script-ch2_4c.rpy:486 Ты тоже берегись, Хирага-кун."
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "Ты тоже берегись, Хирага-кун." timeout 60.0
        assert "Ты тоже берегись, Хирага-кун."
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
        advance until "Я пойду." timeout 60.0
        assert "Я пойду."
    testcase d_0739:
        description "chapters/2/script-ch2_5.rpy:35 Пойти…?"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "Пойти…?" timeout 60.0
        assert "Пойти…?"
    testcase d_0740:
        description "chapters/2/script-ch2_5.rpy:38 Чтобы разыскать мадемуазель Вальер… Наверное"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "Чтобы разыскать мадемуазель Вальер… Наверное, поговорить с ней лучше мне, а не вам." timeout 60.0
        assert "Чтобы разыскать мадемуазель Вальер… Наверное, поговорить с ней лучше мне, а не вам."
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
        advance until "Что ж, тогда и мне, наверное, стоит отправиться на поиски Луизы… Хоть Сиеста и сказала подождать, но мне почему-то кажется, что виноват тут я…" timeout 60.0
        assert "Что ж, тогда и мне, наверное, стоит отправиться на поиски Луизы… Хоть Сиеста и сказала подождать, но мне почему-то кажется, что виноват тут я…"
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
        advance until "Ты собираешься меня оставить…? Опять одна…" timeout 60.0
        assert "Ты собираешься меня оставить…? Опять одна…"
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
        advance until "С тех пор как я попал в этот мир, у меня не было ни знакомых, ни того, кто мог бы помочь." timeout 60.0
        assert "С тех пор как я попал в этот мир, у меня не было ни знакомых, ни того, кто мог бы помочь."
    testcase d_0756:
        description "chapters/2/script-ch2_5.rpy:107 Значит, очень важно, чтобы рядом был я — уже"
        $ qa_reset_state()
        run Jump("ch2_5_stay")
        advance until "Значит, очень важно, чтобы рядом был я — уже знакомый человек." timeout 60.0
        assert "Значит, очень важно, чтобы рядом был я — уже знакомый человек."
    testcase d_0757:
        description "chapters/2/script-ch2_5.rpy:116 Ладно. Я никуда не денусь. Лучше быстрее дое"
        $ qa_reset_state()
        run Jump("ch2_5_dinner")
        advance until "Ладно. Я никуда не денусь. Лучше быстрее доедим ужин." timeout 60.0
        assert "Ладно. Я никуда не денусь. Лучше быстрее доедим ужин."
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
        advance until "Луизу пока оставлю Сиесте — наверное, она справится." timeout 60.0
        assert "Луизу пока оставлю Сиесте — наверное, она справится."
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
        advance until "Сайто ведь ничего и не сделал… а я всё равно такое наговорила. Я и впрямь низкая…" timeout 60.0
        assert "Сайто ведь ничего и не сделал… а я всё равно такое наговорила. Я и впрямь низкая…"
    testcase d_0764:
        description "chapters/2/script-ch2_5.rpy:143 И всё же тон этой Харуны меня раздражал."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "И всё же тон этой Харуны меня раздражал." timeout 60.0
        assert "И всё же тон этой Харуны меня раздражал."
    testcase d_0765:
        description "chapters/2/script-ch2_5.rpy:146 Раз она из того же мира, что и Сайто, значит"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Раз она из того же мира, что и Сайто, значит — простолюдинка." timeout 60.0
        assert "Раз она из того же мира, что и Сайто, значит — простолюдинка."
    testcase d_0766:
        description "chapters/2/script-ch2_5.rpy:149 Я не могла простить, что простолюдинка так с"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Я не могла простить, что простолюдинка так со мной разговаривает… но всё равно…" timeout 60.0
        assert "Я не могла простить, что простолюдинка так со мной разговаривает… но всё равно…"
    testcase d_0767:
        description "chapters/2/script-ch2_5.rpy:153 Но ведь из-за этого не стоит так позориться…"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Но ведь из-за этого не стоит так позориться… Каким лицом я вернусь…" timeout 60.0
        assert "Но ведь из-за этого не стоит так позориться… Каким лицом я вернусь…"
    testcase d_0768:
        description "chapters/2/script-ch2_5.rpy:164 Мадемуазель Вальер. Вот вы где. Я вас искала"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Мадемуазель Вальер. Вот вы где. Я вас искала." timeout 60.0
        assert "Мадемуазель Вальер. Вот вы где. Я вас искала."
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
        advance until "Я оставила Сайто-сан в комнате. Здесь только я и мадемуазель Вальер — нас никто не услышит." timeout 60.0
        assert "Я оставила Сайто-сан в комнате. Здесь только я и мадемуазель Вальер — нас никто не услышит."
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
        advance until "Мадемуазель Вальер. Я хорошо понимаю ваши чувства." timeout 60.0
        assert "Мадемуазель Вальер. Я хорошо понимаю ваши чувства."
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
        advance until "Сейчас Сайто-сан, с тех пор как появилась Харуна, думает только о ней…" timeout 60.0
        assert "Сейчас Сайто-сан, с тех пор как появилась Харуна, думает только о ней…"
    testcase d_0775:
        description "chapters/2/script-ch2_5.rpy:190 Нет, это, быть может, преувеличение, но сейч"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Нет, это, быть может, преувеличение, но сейчас он ставит Харуну на первое место." timeout 60.0
        assert "Нет, это, быть может, преувеличение, но сейчас он ставит Харуну на первое место."
    testcase d_0776:
        description "chapters/2/script-ch2_5.rpy:194 Разумеется, я понимаю, что это просто доброт"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Разумеется, я понимаю, что это просто доброта Сайто-сан." timeout 60.0
        assert "Разумеется, я понимаю, что это просто доброта Сайто-сан."
    testcase d_0777:
        description "chapters/2/script-ch2_5.rpy:202 Как ни посмотри, у Харуны определённо есть ч"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Как ни посмотри, у Харуны определённо есть чувства к Сайто-сан." timeout 60.0
        assert "Как ни посмотри, у Харуны определённо есть чувства к Сайто-сан."
    testcase d_0778:
        description "chapters/2/script-ch2_5.rpy:205 Если так пойдёт, Харуна заберёт у нас Сайто-"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Если так пойдёт, Харуна заберёт у нас Сайто-сан. Нет, если бы только это — ещё куда ни шло, но…" timeout 60.0
        assert "Если так пойдёт, Харуна заберёт у нас Сайто-сан. Нет, если бы только это — ещё куда ни шло, но…"
    testcase d_0779:
        description "chapters/2/script-ch2_5.rpy:209 В худшем случае он может уйти из академии вм"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "В худшем случае он может уйти из академии вместе с Харуной в поисках способа вернуться в прежний мир." timeout 60.0
        assert "В худшем случае он может уйти из академии вместе с Харуной в поисках способа вернуться в прежний мир."
    testcase d_0780:
        description "chapters/2/script-ch2_5.rpy:213 Мадемуазель Вальер, говорю прямо: не объедин"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Мадемуазель Вальер, говорю прямо: не объединить ли нам усилия — хоть на время?" timeout 60.0
        assert "Мадемуазель Вальер, говорю прямо: не объединить ли нам усилия — хоть на время?"
    testcase d_0781:
        description "chapters/2/script-ch2_5.rpy:217 Твои доводы я поняла. Но чтобы простолюдинка"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Твои доводы я поняла. Но чтобы простолюдинка мне давала указания — это же нелепо." timeout 60.0
        assert "Твои доводы я поняла. Но чтобы простолюдинка мне давала указания — это же нелепо."
    testcase d_0782:
        description "chapters/2/script-ch2_5.rpy:221 Мадемуазель Вальер. Я не собираюсь вмешивать"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Мадемуазель Вальер. Я не собираюсь вмешиваться в ваше кредо, но сейчас не всё так благополучно." timeout 60.0
        assert "Мадемуазель Вальер. Я не собираюсь вмешиваться в ваше кредо, но сейчас не всё так благополучно."
    testcase d_0783:
        description "chapters/2/script-ch2_5.rpy:228 Харуна из того же мира, что и Сайто-сан."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Харуна из того же мира, что и Сайто-сан." timeout 60.0
        assert "Харуна из того же мира, что и Сайто-сан."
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
        advance until "Сайто-сан и словом не обмолвится, но, должно быть, и сейчас тоскует по родине." timeout 60.0
        assert "Сайто-сан и словом не обмолвится, но, должно быть, и сейчас тоскует по родине."
    testcase d_0786:
        description "chapters/2/script-ch2_5.rpy:237 А для такого Сайто-сан Харуна и есть родина."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "А для такого Сайто-сан Харуна и есть родина." timeout 60.0
        assert "А для такого Сайто-сан Харуна и есть родина."
    testcase d_0787:
        description "chapters/2/script-ch2_5.rpy:240 Наверняка Сайто-сан испытывает к Харуне особ"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Наверняка Сайто-сан испытывает к Харуне особые чувства." timeout 60.0
        assert "Наверняка Сайто-сан испытывает к Харуне особые чувства."
    testcase d_0788:
        description "chapters/2/script-ch2_5.rpy:244 Мало того — Харуна тоже чувствует в Сайто-са"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Мало того — Харуна тоже чувствует в Сайто-сан родину. И пытается этим воспользоваться." timeout 60.0
        assert "Мало того — Харуна тоже чувствует в Сайто-сан родину. И пытается этим воспользоваться."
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
        advance until "К примеру, болезнь Харуны. К ночи она уже, должно быть, прошла." timeout 60.0
        assert "К примеру, болезнь Харуны. К ночи она уже, должно быть, прошла."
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
        advance until "Да, правда. Утром ей и впрямь было плохо — это верно." timeout 60.0
        assert "Да, правда. Утром ей и впрямь было плохо — это верно."
    testcase d_0793:
        description "chapters/2/script-ch2_5.rpy:262 Но я наблюдала за ней. Настолько тяжело, что"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Но я наблюдала за ней. Настолько тяжело, что не встать с постели, — это её ложь, как ни крути." timeout 60.0
        assert "Но я наблюдала за ней. Настолько тяжело, что не встать с постели, — это её ложь, как ни крути."
    testcase d_0794:
        description "chapters/2/script-ch2_5.rpy:266 …Тогда что получается? Что она притворяется "
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "…Тогда что получается? Что она притворяется больной и пользуется добротой Сайто?" timeout 60.0
        assert "…Тогда что получается? Что она притворяется больной и пользуется добротой Сайто?"
    testcase d_0795:
        description "chapters/2/script-ch2_5.rpy:269 Именно. Сайто-сан — честный, добрый и легков"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Именно. Сайто-сан — честный, добрый и легковерный — этого не замечает." timeout 60.0
        assert "Именно. Сайто-сан — честный, добрый и легковерный — этого не замечает."
    testcase d_0796:
        description "chapters/2/script-ch2_5.rpy:273 Какая-то колкая вышла формулировка…"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Какая-то колкая вышла формулировка…" timeout 60.0
        assert "Какая-то колкая вышла формулировка…"
    testcase d_0797:
        description "chapters/2/script-ch2_5.rpy:276 Харуна пользовалась притворной болезнью, что"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Харуна пользовалась притворной болезнью, чтобы ещё сильнее прибрать Сайто-сан к рукам." timeout 60.0
        assert "Харуна пользовалась притворной болезнью, чтобы ещё сильнее прибрать Сайто-сан к рукам."
    testcase d_0798:
        description "chapters/2/script-ch2_5.rpy:279 Должно быть, она увидела наши отношения с Са"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Должно быть, она увидела наши отношения с Сайто-сан и решила бросить вызов." timeout 60.0
        assert "Должно быть, она увидела наши отношения с Сайто-сан и решила бросить вызов."
    testcase d_0799:
        description "chapters/2/script-ch2_5.rpy:282 Если оставить как есть — Харуна добьётся сво"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Если оставить как есть — Харуна добьётся своего." timeout 60.0
        assert "Если оставить как есть — Харуна добьётся своего."
    testcase d_0800:
        description "chapters/2/script-ch2_5.rpy:286 Ф-фуфу… Как она могла думать, что такое в мо"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Ф-фуфу… Как она могла думать, что такое в моей комнате ей простят…" timeout 60.0
        assert "Ф-фуфу… Как она могла думать, что такое в моей комнате ей простят…"
    testcase d_0801:
        description "chapters/2/script-ch2_5.rpy:290 Слишком уж она меня недооценивает."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Слишком уж она меня недооценивает." timeout 60.0
        assert "Слишком уж она меня недооценивает."
    testcase d_0802:
        description "chapters/2/script-ch2_5.rpy:295 Хорошо. Договоримся о перемирии — только пок"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Хорошо. Договоримся о перемирии — только пока я не прижму эту злодейку." timeout 60.0
        assert "Хорошо. Договоримся о перемирии — только пока я не прижму эту злодейку."
    testcase d_0803:
        description "chapters/2/script-ch2_5.rpy:298 Значит, союз состоялся."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Значит, союз состоялся." timeout 60.0
        assert "Значит, союз состоялся."
    testcase d_0804:
        description "chapters/2/script-ch2_5.rpy:301 Как всегда — занимаетесь чем-то забавным."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Как всегда — занимаетесь чем-то забавным." timeout 60.0
        assert "Как всегда — занимаетесь чем-то забавным."
    testcase d_0805:
        description "chapters/2/script-ch2_5.rpy:305 Кирхе! Почему ты здесь!?"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Кирхе! Почему ты здесь!?" timeout 60.0
        assert "Кирхе! Почему ты здесь!?"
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
        advance until "О-ох, ты не хочешь сказать…" timeout 60.0
        assert "О-ох, ты не хочешь сказать…"
    testcase d_0811:
        description "chapters/2/script-ch2_5.rpy:327 Не путай. Я же говорю — буду помогать."
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Не путай. Я же говорю — буду помогать." timeout 60.0
        assert "Не путай. Я же говорю — буду помогать."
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
        advance until "Я не буду вам мешать. И, разумеется, промолчу перед Дорогим и Харуной." timeout 60.0
        assert "Я не буду вам мешать. И, разумеется, промолчу перед Дорогим и Харуной."
    testcase d_0814:
        description "chapters/2/script-ch2_5.rpy:338 Но за это я буду наблюдать. Как вам такое?"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Но за это я буду наблюдать. Как вам такое?" timeout 60.0
        assert "Но за это я буду наблюдать. Как вам такое?"
    testcase d_0815:
        description "chapters/2/script-ch2_5.rpy:342 Сильно сомневаюсь, насколько ты меня защитиш"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Сильно сомневаюсь, насколько ты меня защитишь. Принято." timeout 60.0
        assert "Сильно сомневаюсь, насколько ты меня защитишь. Принято."
    testcase d_0816:
        description "chapters/2/script-ch2_5.rpy:345 Ну что ж, постарайся и за меня. Спокойной но"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Ну что ж, постарайся и за меня. Спокойной ночи." timeout 60.0
        assert "Ну что ж, постарайся и за меня. Спокойной ночи."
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
        advance until "Стратегическое совещание — попозже. Не дам я этой Харуне вечно важничать." timeout 60.0
        assert "Стратегическое совещание — попозже. Не дам я этой Харуне вечно важничать."
    testcase d_0819:
        description "chapters/2/script-ch2_5.rpy:357 Да, мадемуазель Вальер! И ради Сайто-сан тож"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "Да, мадемуазель Вальер! И ради Сайто-сан тоже!" timeout 60.0
        assert "Да, мадемуазель Вальер! И ради Сайто-сан тоже!"
    testcase d_0820:
        description "chapters/2/script-ch2_5.rpy:360 С-Сайто вообще неважен! Он совсем не думает "
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "С-Сайто вообще неважен! Он совсем не думает о своей госпоже! Этот глупый фамильяр…" timeout 60.0
        assert "С-Сайто вообще неважен! Он совсем не думает о своей госпоже! Этот глупый фамильяр…"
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
        advance until "И всё же они вдвоём не возвращаются…" timeout 60.0
        assert "И всё же они вдвоём не возвращаются…"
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
        advance until "Или Луиза на редкость упрямая… Может, она уже не может заставить себя вернуться." timeout 60.0
        assert "Или Луиза на редкость упрямая… Может, она уже не может заставить себя вернуться."
    testcase d_0829:
        description "chapters/2/script-ch2_5.rpy:390 Хирага-кун, что такое? Ты отвлёкся."
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Хирага-кун, что такое? Ты отвлёкся." timeout 60.0
        assert "Хирага-кун, что такое? Ты отвлёкся."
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
        advance until "Разыскать Луизу." timeout 60.0
        assert "Разыскать Луизу."
    testcase d_0835:
        description "chapters/2/script-ch2_5.rpy:408 Даже если ты и не пойдёшь, Хирага-кун — Луиз"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Даже если ты и не пойдёшь, Хирага-кун — Луиза-сан ведь скоро вернётся? Похоже, Сиеста пошла её встречать." timeout 60.0
        assert "Даже если ты и не пойдёшь, Хирага-кун — Луиза-сан ведь скоро вернётся? Похоже, Сиеста пошла её встречать."
    testcase d_0836:
        description "chapters/2/script-ch2_5.rpy:411 Нет, не вернётся. Моя госпожа — упрямица."
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Нет, не вернётся. Моя госпожа — упрямица." timeout 60.0
        assert "Нет, не вернётся. Моя госпожа — упрямица."
    testcase d_0837:
        description "chapters/2/script-ch2_5.rpy:414 Если я сам не пойду ей навстречу, она не смо"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "Если я сам не пойду ей навстречу, она не сможет вернуться по-хорошему. Какая же она хлопотная." timeout 60.0
        assert "Если я сам не пойду ей навстречу, она не сможет вернуться по-хорошему. Какая же она хлопотная."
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
        advance until "Ну что ж. Хоть я и наговорил, а куда это Луиза подевалась?" timeout 60.0
        assert "Ну что ж. Хоть я и наговорил, а куда это Луиза подевалась?"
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
        advance until "А, нет. Луиза ещё не возвращалась?" timeout 60.0
        assert "А, нет. Луиза ещё не возвращалась?"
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
        advance until "А куда это ушла?" timeout 60.0
        assert "А куда это ушла?"
    testcase d_0847:
        description "chapters/2/script-ch2_5b.rpy:39 Слушай, Харуна…"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Слушай, Харуна…" timeout 60.0
        assert "Слушай, Харуна…"
    testcase d_0848:
        description "chapters/2/script-ch2_5b.rpy:44 Что ж такое? Прямо не в духе."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Что ж такое? Прямо не в духе." timeout 60.0
        assert "Что ж такое? Прямо не в духе."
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
        description "chapters/2/script-ch2_5b.rpy:59 А-а… тогда и ладно."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "А-а… тогда и ладно." timeout 60.0
        assert "А-а… тогда и ладно."
    testcase d_0852:
        description "chapters/2/script-ch2_5b.rpy:61 Тогда почему она вообще такая кислая?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Тогда почему она вообще такая кислая?" timeout 60.0
        assert "Тогда почему она вообще такая кислая?"
    testcase d_0853:
        description "chapters/2/script-ch2_5b.rpy:66 Я правда сказал что-нибудь не так?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Я правда сказал что-нибудь не так?" timeout 60.0
        assert "Я правда сказал что-нибудь не так?"
    testcase d_0854:
        description "chapters/2/script-ch2_5b.rpy:71 Тебе страшно оставаться одной?"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Тебе страшно оставаться одной?" timeout 60.0
        assert "Тебе страшно оставаться одной?"
    testcase d_0855:
        description "chapters/2/script-ch2_5b.rpy:74 С-страшно, говоришь… Ну, немного, наверное."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "С-страшно, говоришь… Ну, немного, наверное." timeout 60.0
        assert "С-страшно, говоришь… Ну, немного, наверное."
    testcase d_0856:
        description "chapters/2/script-ch2_5b.rpy:77 Понятно… Естественно."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Понятно… Естественно." timeout 60.0
        assert "Понятно… Естественно."
    testcase d_0857:
        description "chapters/2/script-ch2_5b.rpy:80 Вдруг те, кто охотится за Харуной, всё ещё ш"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Вдруг те, кто охотится за Харуной, всё ещё шлятся неподалёку." timeout 60.0
        assert "Вдруг те, кто охотится за Харуной, всё ещё шлятся неподалёку."
    testcase d_0858:
        description "chapters/2/script-ch2_5b.rpy:83 Я отвлёкся на Луизу и забыл. Прости."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Я отвлёкся на Луизу и забыл. Прости." timeout 60.0
        assert "Я отвлёкся на Луизу и забыл. Прости."
    testcase d_0859:
        description "chapters/2/script-ch2_5b.rpy:86 …Л-ладно уж. Если это Хирага-кун волнуется з"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "…Л-ладно уж. Если это Хирага-кун волнуется за Луизу-сан, наверное, ничего не поделаешь." timeout 60.0
        assert "…Л-ладно уж. Если это Хирага-кун волнуется за Луизу-сан, наверное, ничего не поделаешь."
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
        description "chapters/2/script-ch2_5b.rpy:102 Не то чтобы… нет."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Не то чтобы… нет." timeout 60.0
        assert "Не то чтобы… нет."
    testcase d_0864:
        description "chapters/2/script-ch2_5b.rpy:105 Да? Только не перетруждайся. Если тяжело — с"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Да? Только не перетруждайся. Если тяжело — скажи, ладно?" timeout 60.0
        assert "Да? Только не перетруждайся. Если тяжело — скажи, ладно?"
    testcase d_0865:
        description "chapters/2/script-ch2_5b.rpy:108 Я не из тех, кто замечает такое."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "Я не из тех, кто замечает такое." timeout 60.0
        assert "Я не из тех, кто замечает такое."
    testcase d_0866:
        description "chapters/2/script-ch2_5b.rpy:111 …Это верно."
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "…Это верно." timeout 60.0
        assert "…Это верно."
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
        advance until "То есть дело не в болезни. Тогда почему она вдруг стала кислой?" timeout 60.0
        assert "То есть дело не в болезни. Тогда почему она вдруг стала кислой?"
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
        advance until "Хорошо бы, чтобы Харуна поправила настроение раньше, чем вернётся Луиза…" timeout 60.0
        assert "Хорошо бы, чтобы Харуна поправила настроение раньше, чем вернётся Луиза…"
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
        description "chapters/2/script-ch2_5b.rpy:151 Проходи. Замок открыла."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Проходи. Замок открыла." timeout 60.0
        assert "Проходи. Замок открыла."
    testcase d_0876:
        description "chapters/2/script-ch2_5b.rpy:154 Помешаю-ка!"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Помешаю-ка!" timeout 60.0
        assert "Помешаю-ка!"
    testcase d_0877:
        description "chapters/2/script-ch2_5b.rpy:163 Что такое, Дорогой?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Что такое, Дорогой?" timeout 60.0
        assert "Что такое, Дорогой?"
    testcase d_0878:
        description "chapters/2/script-ch2_5b.rpy:170 Скажи, Кирхе. Луиза сюда не заходила?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Скажи, Кирхе. Луиза сюда не заходила?" timeout 60.0
        assert "Скажи, Кирхе. Луиза сюда не заходила?"
    testcase d_0879:
        description "chapters/2/script-ch2_5b.rpy:175 Луиза? Нет, в эту комнату она не заходила."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Луиза? Нет, в эту комнату она не заходила." timeout 60.0
        assert "Луиза? Нет, в эту комнату она не заходила."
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
        description "chapters/2/script-ch2_5b.rpy:191 Что ты на этот раз сделал с Луизой?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Что ты на этот раз сделал с Луизой?" timeout 60.0
        assert "Что ты на этот раз сделал с Луизой?"
    testcase d_0884:
        description "chapters/2/script-ch2_5b.rpy:194 А? Э-э…"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "А? Э-э…" timeout 60.0
        assert "А? Э-э…"
    testcase d_0885:
        description "chapters/2/script-ch2_5b.rpy:200 Похоже, я её из-за Харуны рассердил."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Похоже, я её из-за Харуны рассердил." timeout 60.0
        assert "Похоже, я её из-за Харуны рассердил."
    testcase d_0886:
        description "chapters/2/script-ch2_5b.rpy:203 Но почему её так бесит, что я ухаживаю за Ха"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Но почему её так бесит, что я ухаживаю за Харуной…? Наверное, всё-таки потому, что я фамильяр." timeout 60.0
        assert "Но почему её так бесит, что я ухаживаю за Харуной…? Наверное, всё-таки потому, что я фамильяр."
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
        advance until "Мне самой это неловко произносить. Почему бы не спросить прямо у неё, в чём дело?" timeout 60.0
        assert "Мне самой это неловко произносить. Почему бы не спросить прямо у неё, в чём дело?"
    testcase d_0890:
        description "chapters/2/script-ch2_5b.rpy:223 К-как я такое сделаю! Меня за такое накажут."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "К-как я такое сделаю! Меня за такое накажут." timeout 60.0
        assert "К-как я такое сделаю! Меня за такое накажут."
    testcase d_0891:
        description "chapters/2/script-ch2_5b.rpy:228 Ну и ну… Впрочем, Луиза, наверное, сама на э"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Ну и ну… Впрочем, Луиза, наверное, сама на это нарывалась." timeout 60.0
        assert "Ну и ну… Впрочем, Луиза, наверное, сама на это нарывалась."
    testcase d_0892:
        description "chapters/2/script-ch2_5b.rpy:235 Обычный каприз Луизы."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Обычный каприз Луизы." timeout 60.0
        assert "Обычный каприз Луизы."
    testcase d_0893:
        description "chapters/2/script-ch2_5b.rpy:240 Хм… Значит, Дорогой, ты так думаешь."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Хм… Значит, Дорогой, ты так думаешь." timeout 60.0
        assert "Хм… Значит, Дорогой, ты так думаешь."
    testcase d_0894:
        description "chapters/2/script-ch2_5b.rpy:244 Но ведь Луиза же всегда ни с того ни с сего "
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Но ведь Луиза же всегда ни с того ни с сего взрывается, да?" timeout 60.0
        assert "Но ведь Луиза же всегда ни с того ни с сего взрывается, да?"
    testcase d_0895:
        description "chapters/2/script-ch2_5b.rpy:249 С твоей точки зрения, может, и так… Ох, похо"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "С твоей точки зрения, может, и так… Ох, похоже, вы оба одинаковые." timeout 60.0
        assert "С твоей точки зрения, может, и так… Ох, похоже, вы оба одинаковые."
    testcase d_0896:
        description "chapters/2/script-ch2_5b.rpy:254 Я молчу, потому что от моих слов тут толку н"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Я молчу, потому что от моих слов тут толку нет. Но хоть немного-то подумай о Луизе." timeout 60.0
        assert "Я молчу, потому что от моих слов тут толку нет. Но хоть немного-то подумай о Луизе."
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
        advance until "Нет, правда не понимаю! Луиза вдруг взорвалась и ушла… Мне даже не удалось её выслушать." timeout 60.0
        assert "Нет, правда не понимаю! Луиза вдруг взорвалась и ушла… Мне даже не удалось её выслушать."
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
        advance until "Хм… Ну, ты ведь по-своему думаешь о Луизе. Правда, немного мимо." timeout 60.0
        assert "Хм… Ну, ты ведь по-своему думаешь о Луизе. Правда, немного мимо."
    testcase d_0902:
        description "chapters/2/script-ch2_5b.rpy:283 А? Я мимо?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "А? Я мимо?" timeout 60.0
        assert "А? Я мимо?"
    testcase d_0903:
        description "chapters/2/script-ch2_5b.rpy:286 Мм… Мне лучше, чтобы ты и дальше ошибался. С"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Мм… Мне лучше, чтобы ты и дальше ошибался. Сложновато тут…" timeout 60.0
        assert "Мм… Мне лучше, чтобы ты и дальше ошибался. Сложновато тут…"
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
        description "chapters/2/script-ch2_5b.rpy:303 Неа. Думай сам."
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "Неа. Думай сам." timeout 60.0
        assert "Неа. Думай сам."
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
        advance until "Ну, та ведь рано или поздно вернётся в комнату, да? Сначала вернись и подожди." timeout 60.0
        assert "Ну, та ведь рано или поздно вернётся в комнату, да? Сначала вернись и подожди."
    testcase d_0910:
        description "chapters/2/script-ch2_5b.rpy:312 И ещё — может, вам двоим стоит поговорить?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "И ещё — может, вам двоим стоит поговорить?" timeout 60.0
        assert "И ещё — может, вам двоим стоит поговорить?"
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
        description "chapters/2/script-ch2_5b.rpy:352 Прости, захожу."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Прости, захожу." timeout 60.0
        assert "Прости, захожу."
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
        advance until "Уф, с этим её бесстрастным лицом не разобрать, правда это или ложь…" timeout 60.0
        assert "Уф, с этим её бесстрастным лицом не разобрать, правда это или ложь…"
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
        advance until "…Это Северный охотник. Запомни — и не заблудишься." timeout 60.0
        assert "…Это Северный охотник. Запомни — и не заблудишься."
    testcase d_0925:
        description "chapters/2/script-ch2_5b.rpy:410 Ну, а где она, примерно?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Ну, а где она, примерно?" timeout 60.0
        assert "Ну, а где она, примерно?"
    testcase d_0926:
        description "chapters/2/script-ch2_5b.rpy:415 Звёздное небо тут совсем не как в Японии. Ну"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Звёздное небо тут совсем не как в Японии. Ну, это и так понятно." timeout 60.0
        assert "Звёздное небо тут совсем не как в Японии. Ну, это и так понятно."
    testcase d_0927:
        description "chapters/2/script-ch2_5b.rpy:420 …Ого."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "…Ого." timeout 60.0
        assert "…Ого."
    testcase d_0928:
        description "chapters/2/script-ch2_5b.rpy:425 Звёзды красивые, но мне пора идти искать Луи"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Звёзды красивые, но мне пора идти искать Луизу." timeout 60.0
        assert "Звёзды красивые, но мне пора идти искать Луизу."
    testcase d_0929:
        description "chapters/2/script-ch2_5b.rpy:428 Спасибо, что показала звёзды."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Спасибо, что показала звёзды." timeout 60.0
        assert "Спасибо, что показала звёзды."
    testcase d_0930:
        description "chapters/2/script-ch2_5b.rpy:442 Почему ты отперла мне дверь?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Почему ты отперла мне дверь?" timeout 60.0
        assert "Почему ты отперла мне дверь?"
    testcase d_0931:
        description "chapters/2/script-ch2_5b.rpy:445 …Потому что ты искал Луизу."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "…Потому что ты искал Луизу." timeout 60.0
        assert "…Потому что ты искал Луизу."
    testcase d_0932:
        description "chapters/2/script-ch2_5b.rpy:450 А? А, ну да, искал-то я. Но только это?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "А? А, ну да, искал-то я. Но только это?" timeout 60.0
        assert "А? А, ну да, искал-то я. Но только это?"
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
        description "chapters/2/script-ch2_5b.rpy:498 Э-эм, похоже, я тут мешаюсь, так что пойду."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Э-эм, похоже, я тут мешаюсь, так что пойду." timeout 60.0
        assert "Э-эм, похоже, я тут мешаюсь, так что пойду."
    testcase d_0941:
        description "chapters/2/script-ch2_5b.rpy:504 …Прояви бдительность."
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "…Прояви бдительность." timeout 60.0
        assert "…Прояви бдительность."
    testcase d_0942:
        description "chapters/2/script-ch2_5b.rpy:509 А? Не «берегись»?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "А? Не «берегись»?" timeout 60.0
        assert "А? Не «берегись»?"
    testcase d_0943:
        description "chapters/2/script-ch2_5b.rpy:521 М-м? Что это было?"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "М-м? Что это было?" timeout 60.0
        assert "М-м? Что это было?"
    testcase d_0944:
        description "chapters/2/script-ch2_5b.rpy:524 Некогда об этом думать. Вернусь пока в комна"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "Некогда об этом думать. Вернусь пока в комнату Луизы." timeout 60.0
        assert "Некогда об этом думать. Вернусь пока в комнату Луизы."
    testcase d_0945:
        description "chapters/2/script-ch2_5b.rpy:534 А всё-таки никого нет."
        $ qa_reset_state()
        run Jump("corridor_ch2_5")
        advance until "А всё-таки никого нет." timeout 60.0
        assert "А всё-таки никого нет."
    testcase d_0946:
        description "chapters/2/script-ch2_5b.rpy:537 После того, что случилось днём, вряд ли кто-"
        $ qa_reset_state()
        run Jump("corridor_ch2_5")
        advance until "После того, что случилось днём, вряд ли кто-то будет шляться вне своей комнаты." timeout 60.0
        assert "После того, что случилось днём, вряд ли кто-то будет шляться вне своей комнаты."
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
        advance until "Ладно, возвращаемся. Луиза и Сиеста ведь не будут вечно слоняться… ну, думаю." timeout 60.0
        assert "Ладно, возвращаемся. Луиза и Сиеста ведь не будут вечно слоняться… ну, думаю."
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
        advance until "Хирага-кун… Луиза ещё не вернулась, да?" timeout 60.0
        assert "Хирага-кун… Луиза ещё не вернулась, да?"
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
        advance until "……Немного, да." timeout 60.0
        assert "……Немного, да."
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
        advance until "Сходить поискать ещё раз? На этот раз загляну и на улицу…" timeout 60.0
        assert "Сходить поискать ещё раз? На этот раз загляну и на улицу…"
    testcase d_0956:
        description "chapters/2/script-ch2_6.rpy:30 Только что вернулись."
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Только что вернулись." timeout 60.0
        assert "Только что вернулись."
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
        advance until "Ну и выражение лица! Ничего себе, удивился…" timeout 60.0
        assert "Ну и выражение лица! Ничего себе, удивился…"
    testcase d_0960:
        description "chapters/2/script-ch2_6.rpy:41 Да ты ж… Так долго тебя не было, я ж перепуг"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Да ты ж… Так долго тебя не было, я ж перепугался, чё уж." timeout 60.0
        assert "Да ты ж… Так долго тебя не было, я ж перепугался, чё уж."
    testcase d_0961:
        description "chapters/2/script-ch2_6.rpy:43 Волновался…? Ладно, я немного задержалась, н"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Волновался…? Ладно, я немного задержалась, но ведь ещё не полночь." timeout 60.0
        assert "Волновался…? Ладно, я немного задержалась, но ведь ещё не полночь."
    testcase d_0962:
        description "chapters/2/script-ch2_6.rpy:46 Ты днём-то забыла, что было? Никто не поручи"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Ты днём-то забыла, что было? Никто не поручился, что эти ублюдки не придут снова!" timeout 60.0
        assert "Ты днём-то забыла, что было? Никто не поручился, что эти ублюдки не придут снова!"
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
        advance until "Мадемуазель Вальер и я какое-то время поболтали." timeout 60.0
        assert "Мадемуазель Вальер и я какое-то время поболтали."
    testcase d_0966:
        description "chapters/2/script-ch2_6.rpy:56 Болтали? О чём, собственно…"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Болтали? О чём, собственно…" timeout 60.0
        assert "Болтали? О чём, собственно…"
    testcase d_0967:
        description "chapters/2/script-ch2_6.rpy:59 Это дамский разговор, так что, разумеется, о"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Это дамский разговор, так что, разумеется, от вас, Сайто-сан, это секрет." timeout 60.0
        assert "Это дамский разговор, так что, разумеется, от вас, Сайто-сан, это секрет."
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
        advance until "Важный разговор между женщинами…? Звучит даже как-то волнующе." timeout 60.0
        assert "Важный разговор между женщинами…? Звучит даже как-то волнующе."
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
        advance until "В комнате внезапно стало больше народу, и я почему-то нервничала, не могла успокоиться. Простите." timeout 60.0
        assert "В комнате внезапно стало больше народу, и я почему-то нервничала, не могла успокоиться. Простите."
    testcase d_0973:
        description "chapters/2/script-ch2_6.rpy:74 Д-да… н-нет…"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Д-да… н-нет…" timeout 60.0
        assert "Д-да… н-нет…"
    testcase d_0974:
        description "chapters/2/script-ch2_6.rpy:76 Не думайте о том, что я говорила раньше. Ост"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Не думайте о том, что я говорила раньше. Оставайтесь и завтра, никуда не торопитесь." timeout 60.0
        assert "Не думайте о том, что я говорила раньше. Оставайтесь и завтра, никуда не торопитесь."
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
        advance until "Луиза ни с того ни с сего стала доброй… Это даже пугает — вернее, прям-таки жутко." timeout 60.0
        assert "Луиза ни с того ни с сего стала доброй… Это даже пугает — вернее, прям-таки жутко."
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
        advance until "Понятно. Раз ты ничего не заметила, значит, мне показалось." timeout 60.0
        assert "Понятно. Раз ты ничего не заметила, значит, мне показалось."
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
        advance until "Ну пожалуйста, умоляю." timeout 60.0
        assert "Ну пожалуйста, умоляю."
    testcase d_0988:
        description "chapters/2/script-ch2_6.rpy:120 Пытаться силой выведать у девушки секрет — э"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Пытаться силой выведать у девушки секрет — это некрасиво." timeout 60.0
        assert "Пытаться силой выведать у девушки секрет — это некрасиво."
    testcase d_0989:
        description "chapters/2/script-ch2_6.rpy:123 Угх. Когда так говоришь — мне нечем возразит"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "Угх. Когда так говоришь — мне нечем возразить." timeout 60.0
        assert "Угх. Когда так говоришь — мне нечем возразить."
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
        advance until "Хм… что ж, не поспоришь." timeout 60.0
        assert "Хм… что ж, не поспоришь."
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
        advance until "А, да. Поняла. Потом отнесу всё на кухню разом." timeout 60.0
        assert "А, да. Поняла. Потом отнесу всё на кухню разом."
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
        advance until "Впрочем, это не столько хорошее расположение духа, сколько просто приветливость." timeout 60.0
        assert "Впрочем, это не столько хорошее расположение духа, сколько просто приветливость."
    testcase d_0999:
        description "chapters/2/script-ch2_6.rpy:152 Раз уж она наладит отношения с Харуной, лучш"
        $ qa_reset_state()
        run Jump("ch2_6_night")
        advance until "Раз уж она наладит отношения с Харуной, лучшего и не пожелаешь, но…" timeout 60.0
        assert "Раз уж она наладит отношения с Харуной, лучшего и не пожелаешь, но…"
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
        advance until "Ну как, что вышло? На месте взрыва нашли хоть что-нибудь?" timeout 60.0
        assert "Ну как, что вышло? На месте взрыва нашли хоть что-нибудь?"
    testcase d_1002:
        description "chapters/2/script-ch2_6.rpy:163 Да. Осмотрев место взрыва, мы нашли то, что "
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Да. Осмотрев место взрыва, мы нашли то, что похоже на остатки бомбы." timeout 60.0
        assert "Да. Осмотрев место взрыва, мы нашли то, что похоже на остатки бомбы."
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
        advance until "Что способ изготовления той бомбы отличается от всего, что обычно встречается." timeout 60.0
        assert "Что способ изготовления той бомбы отличается от всего, что обычно встречается."
    testcase d_1007:
        description "chapters/2/script-ch2_6.rpy:174 И разрушительная сила, и радиус — всё другое"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "И разрушительная сила, и радиус — всё другое. Я бы сказал, это однозначно военная разработка." timeout 60.0
        assert "И разрушительная сила, и радиус — всё другое. Я бы сказал, это однозначно военная разработка."
    testcase d_1008:
        description "chapters/2/script-ch2_6.rpy:176 ……Хм. Вы уверены?"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "……Хм. Вы уверены?" timeout 60.0
        assert "……Хм. Вы уверены?"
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
        advance until "Но если вывести конструкцию бомбы и сопоставить её с технологиями всех стран, включая нашу…" timeout 60.0
        assert "Но если вывести конструкцию бомбы и сопоставить её с технологиями всех стран, включая нашу…"
    testcase d_1013:
        description "chapters/2/script-ch2_6.rpy:191 Тогда можно сузить круг: из какой страны пре"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Тогда можно сузить круг: из какой страны преступник или в какую организацию он входит." timeout 60.0
        assert "Тогда можно сузить круг: из какой страны преступник или в какую организацию он входит."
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
        advance until "Понятно. На вас надеюсь." timeout 60.0
        assert "Понятно. На вас надеюсь."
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
        advance until "И война с армией Реконкисты на днях — вообще всё стало неспокойным." timeout 60.0
        assert "И война с армией Реконкисты на днях — вообще всё стало неспокойным."
    testcase d_1019:
        description "chapters/2/script-ch2_6.rpy:205 Это выходит за рамки наших домыслов. Прежде "
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "Это выходит за рамки наших домыслов. Прежде всего нужно приложить все силы к безопасности учеников." timeout 60.0
        assert "Это выходит за рамки наших домыслов. Прежде всего нужно приложить все силы к безопасности учеников."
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
        advance until "Лишь бы всё не разрослось… Сейчас остаётся только молиться." timeout 60.0
        assert "Лишь бы всё не разрослось… Сейчас остаётся только молиться."
    testcase d_1022:
        description "chapters/2/script-ch2_6.rpy:217 Ух, ну и ну… Уже утро?"
        $ qa_reset_state()
        run Jump("ch2_6_morning")
        advance until "Ух, ну и ну… Уже утро?" timeout 60.0
        assert "Ух, ну и ну… Уже утро?"
    testcase d_1023:
        description "chapters/2/script-ch2_6.rpy:218 Кажется, в последнее время я только и делаю,"
        $ qa_reset_state()
        run Jump("ch2_6_morning")
        advance until "Кажется, в последнее время я только и делаю, что устаю…" timeout 60.0
        assert "Кажется, в последнее время я только и делаю, что устаю…"
    testcase d_1024:
        description "chapters/2/script-ch2_6.rpy:219 Что ж… что теперь? Может, кого-нибудь позват"
        $ qa_reset_state()
        run Jump("ch2_6_morning")
        advance until "Что ж… что теперь? Может, кого-нибудь позвать и куда-нибудь сходить." timeout 60.0
        assert "Что ж… что теперь? Может, кого-нибудь позвать и куда-нибудь сходить."
    testcase d_1025:
        description "chapters/2/script-ch2_6.rpy:256 Эй, Луиза— да ты чего, собираешься выходить?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Эй, Луиза— да ты чего, собираешься выходить?" timeout 60.0
        assert "Эй, Луиза— да ты чего, собираешься выходить?"
    testcase d_1026:
        description "chapters/2/script-ch2_6.rpy:260 А, Сайто. Как раз кстати. Я иду на ферму!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "А, Сайто. Как раз кстати. Я иду на ферму!" timeout 60.0
        assert "А, Сайто. Как раз кстати. Я иду на ферму!"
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
        advance until "Не придирайся! Пойдём!" timeout 60.0
        assert "Не придирайся! Пойдём!"
    testcase d_1029:
        description "chapters/2/script-ch2_6.rpy:269 Погоди, откуда такой внезапный поворот!?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Погоди, откуда такой внезапный поворот!?" timeout 60.0
        assert "Погоди, откуда такой внезапный поворот!?"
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
        advance until "Ой, разве не видел? Это молоко." timeout 60.0
        assert "Ой, разве не видел? Это молоко."
    testcase d_1036:
        description "chapters/2/script-ch2_6.rpy:286 Нет, ну вроде бы понятно, я же знаю, что это"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Нет, ну вроде бы понятно, я же знаю, что это." timeout 60.0
        assert "Нет, ну вроде бы понятно, я же знаю, что это."
    testcase d_1037:
        description "chapters/2/script-ch2_6.rpy:288 Фуфуфу. Только что взяла у хозяев фермы — св"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Фуфуфу. Только что взяла у хозяев фермы — свежайшее!" timeout 60.0
        assert "Фуфуфу. Только что взяла у хозяев фермы — свежайшее!"
    testcase d_1038:
        description "chapters/2/script-ch2_6.rpy:290 Звучит вкусно… Ты что, так любишь молоко?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Звучит вкусно… Ты что, так любишь молоко?" timeout 60.0
        assert "Звучит вкусно… Ты что, так любишь молоко?"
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
        advance until "Вызов? Госпожа, что вы, собственно, собираетесь делать?" timeout 60.0
        assert "Вызов? Госпожа, что вы, собственно, собираетесь делать?"
    testcase d_1041:
        description "chapters/2/script-ch2_6.rpy:296 Тебе-то ничего. Скорее, практика мудрости — "
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Тебе-то ничего. Скорее, практика мудрости — доказательство знания!" timeout 60.0
        assert "Тебе-то ничего. Скорее, практика мудрости — доказательство знания!"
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
        advance until "Все ж говорят: пей молоко — будешь выше." timeout 60.0
        assert "Все ж говорят: пей молоко — будешь выше."
    testcase d_1044:
        description "chapters/2/script-ch2_6.rpy:302 Будешь что?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Будешь что?" timeout 60.0
        assert "Будешь что?"
    testcase d_1045:
        description "chapters/2/script-ch2_6.rpy:304 ……Всему подряд!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "……Всему подряд!" timeout 60.0
        assert "……Всему подряд!"
    testcase d_1046:
        description "chapters/2/script-ch2_6.rpy:306 Конечно, благородной особе пить коровье моло"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Конечно, благородной особе пить коровье молоко прямо так — неприлично, скажу честно." timeout 60.0
        assert "Конечно, благородной особе пить коровье молоко прямо так — неприлично, скажу честно."
    testcase d_1047:
        description "chapters/2/script-ch2_6.rpy:308 Но если не пить молоко сейчас, я так и остан"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Но если не пить молоко сейчас, я так и останусь прежней! Точно, я уверена!" timeout 60.0
        assert "Но если не пить молоко сейчас, я так и останусь прежней! Точно, я уверена!"
    testcase d_1048:
        description "chapters/2/script-ch2_6.rpy:310 Значит! Ставка на старое поверье — тоже выхо"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Значит! Ставка на старое поверье — тоже выход." timeout 60.0
        assert "Значит! Ставка на старое поверье — тоже выход."
    testcase d_1049:
        description "chapters/2/script-ch2_6.rpy:312 Фуфуфуфуфуфу… Выпью это — и Кирхе останется "
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Фуфуфуфуфуфу… Выпью это — и Кирхе останется позади…" timeout 60.0
        assert "Фуфуфуфуфуфу… Выпью это — и Кирхе останется позади…"
    testcase d_1050:
        description "chapters/2/script-ch2_6.rpy:314 Фух. Ну, как хочешь…"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Фух. Ну, как хочешь…" timeout 60.0
        assert "Фух. Ну, как хочешь…"
    testcase d_1051:
        description "chapters/2/script-ch2_6.rpy:320 Где именно стало больше?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Где именно стало больше?" timeout 60.0
        assert "Где именно стало больше?"
    testcase d_1052:
        description "chapters/2/script-ch2_6.rpy:325 К-куда именно…?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "К-куда именно…?" timeout 60.0
        assert "К-куда именно…?"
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
        advance until "Хочешь, чтобы грудь подросла, так? Увы, от одного стакана молока за ночь ничего не вырастет~" timeout 60.0
        assert "Хочешь, чтобы грудь подросла, так? Увы, от одного стакана молока за ночь ничего не вырастет~"
    testcase d_1056:
        description "chapters/2/script-ch2_6.rpy:336 Заткнись! Твоё дело-то какое!!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Заткнись! Твоё дело-то какое!!" timeout 60.0
        assert "Заткнись! Твоё дело-то какое!!"
    testcase d_1057:
        description "chapters/2/script-ch2_6.rpy:341 Гух! Больно! Всё, конец мне—!!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Гух! Больно! Всё, конец мне—!!" timeout 60.0
        assert "Гух! Больно! Всё, конец мне—!!"
    testcase d_1058:
        description "chapters/2/script-ch2_6.rpy:343 Ха, ха, ха…"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Ха, ха, ха…" timeout 60.0
        assert "Ха, ха, ха…"
    testcase d_1059:
        description "chapters/2/script-ch2_6.rpy:349 Не нужно так себя напрягать."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Не нужно так себя напрягать." timeout 60.0
        assert "Не нужно так себя напрягать."
    testcase d_1060:
        description "chapters/2/script-ch2_6.rpy:354 Что? Да с чего это я напрягаюсь!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Что? Да с чего это я напрягаюсь!" timeout 60.0
        assert "Что? Да с чего это я напрягаюсь!"
    testcase d_1061:
        description "chapters/2/script-ch2_6.rpy:357 Успокойся. Внимательно выслушай меня."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Успокойся. Внимательно выслушай меня." timeout 60.0
        assert "Успокойся. Внимательно выслушай меня."
    testcase d_1062:
        description "chapters/2/script-ch2_6.rpy:359 Даже если не форсировать, можно просто подож"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Даже если не форсировать, можно просто подождать и вырасти естественным путём." timeout 60.0
        assert "Даже если не форсировать, можно просто подождать и вырасти естественным путём."
    testcase d_1063:
        description "chapters/2/script-ch2_6.rpy:361 Я не говорю, что стремиться плохо — но и без"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Я не говорю, что стремиться плохо — но и без лишних попыток ты уже хороша." timeout 60.0
        assert "Я не говорю, что стремиться плохо — но и без лишних попыток ты уже хороша."
    testcase d_1064:
        description "chapters/2/script-ch2_6.rpy:364 Э… э-эм, Сайто?"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Э… э-эм, Сайто?" timeout 60.0
        assert "Э… э-эм, Сайто?"
    testcase d_1065:
        description "chapters/2/script-ch2_6.rpy:368 Если из-за лишнего напряжения повредишь себе"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Если из-за лишнего напряжения повредишь себе — вообще выйдет боком, верно? Расслабься немного." timeout 60.0
        assert "Если из-за лишнего напряжения повредишь себе — вообще выйдет боком, верно? Расслабься немного."
    testcase d_1066:
        description "chapters/2/script-ch2_6.rpy:370 А… да. Я и не собиралась напрягаться…"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "А… да. Я и не собиралась напрягаться…" timeout 60.0
        assert "А… да. Я и не собиралась напрягаться…"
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
        advance until "И ещё… ты… то есть, мужчины же говорят, что любят побольше?" timeout 60.0
        assert "И ещё… ты… то есть, мужчины же говорят, что любят побольше?"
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
        advance until "А? Я так говорил?" timeout 60.0
        assert "А? Я так говорил?"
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
        advance until "Нет, ну я же говорю: налей мне тоже молока." timeout 60.0
        assert "Нет, ну я же говорю: налей мне тоже молока."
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
        advance until "Да просто кажется свежим и вкусным… А какая ещё должна быть причина?" timeout 60.0
        assert "Да просто кажется свежим и вкусным… А какая ещё должна быть причина?"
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
        advance until "Тебе-то не отолью. Я же у хозяев фермы специально выпрашивала." timeout 60.0
        assert "Тебе-то не отолью. Я же у хозяев фермы специально выпрашивала."
    testcase d_1081:
        description "chapters/2/script-ch2_6.rpy:415 Чё… ну ладно, понятно."
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "Чё… ну ладно, понятно." timeout 60.0
        assert "Чё… ну ладно, понятно."
    testcase d_1082:
        description "chapters/2/script-ch2_7.rpy:12 В любом случае! Я пью. Только смотрите!"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "В любом случае! Я пью. Только смотрите!" timeout 60.0
        assert "В любом случае! Я пью. Только смотрите!"
    testcase d_1083:
        description "chapters/2/script-ch2_7.rpy:14 Увидите! Я вырасту так, что Кирхе и Сиеста н"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "Увидите! Я вырасту так, что Кирхе и Сиеста не дотянутся и до моих пят!" timeout 60.0
        assert "Увидите! Я вырасту так, что Кирхе и Сиеста не дотянутся и до моих пят!"
    testcase d_1084:
        description "chapters/2/script-ch2_7.rpy:15 Фух… И у Луизы трудности. За такое упрямство"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "Фух… И у Луизы трудности. За такое упрямство — уважаю, честно." timeout 60.0
        assert "Фух… И у Луизы трудности. За такое упрямство — уважаю, честно."
    testcase d_1085:
        description "chapters/2/script-ch2_7.rpy:17 Ладно, только не пей слишком много, а то рас"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "Ладно, только не пей слишком много, а то расстроишь живот, хорошо?" timeout 60.0
        assert "Ладно, только не пей слишком много, а то расстроишь живот, хорошо?"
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
        advance until "Даже если упаду — то лицом вперёд! Таков обычай дома Вальер!" timeout 60.0
        assert "Даже если упаду — то лицом вперёд! Таков обычай дома Вальер!"
    testcase d_1088:
        description "chapters/2/script-ch2_7.rpy:22 Уже образ жизни в кредо превратила, слушай."
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "Уже образ жизни в кредо превратила, слушай." timeout 60.0
        assert "Уже образ жизни в кредо превратила, слушай."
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
        advance until "Сегодня на работе много дела?" timeout 60.0
        assert "Сегодня на работе много дела?"
    testcase d_1092:
        description "chapters/2/script-ch2_7.rpy:39 Нет. Сегодня у меня выходной, я подумала поп"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "Нет. Сегодня у меня выходной, я подумала попробовать испечь что-нибудь сладкое." timeout 60.0
        assert "Нет. Сегодня у меня выходной, я подумала попробовать испечь что-нибудь сладкое."
    testcase d_1093:
        description "chapters/2/script-ch2_7.rpy:42 Ишь ты, в духе Сиесты. Ну и что печёшь?"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "Ишь ты, в духе Сиесты. Ну и что печёшь?" timeout 60.0
        assert "Ишь ты, в духе Сиесты. Ну и что печёшь?"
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
        advance until "Печенье, ага. Угу-угу — из печи свежее ароматное да ещё и вкусное." timeout 60.0
        assert "Печенье, ага. Угу-угу — из печи свежее ароматное да ещё и вкусное."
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
        advance until "А? Мне тоже?" timeout 60.0
        assert "А? Мне тоже?"
    testcase d_1098:
        description "chapters/2/script-ch2_7.rpy:55 Да. Забавно будет точно."
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "Да. Забавно будет точно." timeout 60.0
        assert "Да. Забавно будет точно."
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
        advance until "Неужели нельзя…?" timeout 60.0
        assert "Неужели нельзя…?"
    testcase d_1102:
        description "chapters/2/script-ch2_7.rpy:77 Ценю предложение, но я тебе только помехой б"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "Ценю предложение, но я тебе только помехой буду." timeout 60.0
        assert "Ценю предложение, но я тебе только помехой буду."
    testcase d_1103:
        description "chapters/2/script-ch2_7.rpy:80 Э-эм, я ведь ничего особенного не умею, а вы"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "Э-эм, я ведь ничего особенного не умею, а вы, Сайто-сан, тоже можете кое-что." timeout 60.0
        assert "Э-эм, я ведь ничего особенного не умею, а вы, Сайто-сан, тоже можете кое-что."
    testcase d_1104:
        description "chapters/2/script-ch2_7.rpy:83 Хм… верно-то. Ладно, попробуем."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "Хм… верно-то. Ладно, попробуем." timeout 60.0
        assert "Хм… верно-то. Ладно, попробуем."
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
        advance until "Звучит занятно — давай." timeout 60.0
        assert "Звучит занятно — давай."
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
        advance until "Ну, я на кухне ни бельмеса, так что, возможно, буду только тормозить." timeout 60.0
        assert "Ну, я на кухне ни бельмеса, так что, возможно, буду только тормозить."
    testcase d_1109:
        description "chapters/2/script-ch2_7.rpy:101 Ни в коем случае. Давайте стараться вместе, "
        $ qa_reset_state()
        run Jump("ch2_7_siesta_join")
        advance until "Ни в коем случае. Давайте стараться вместе, хорошо?" timeout 60.0
        assert "Ни в коем случае. Давайте стараться вместе, хорошо?"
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
        advance until "Так…? Как жаль." timeout 60.0
        assert "Так…? Как жаль."
    testcase d_1113:
        description "chapters/2/script-ch2_7.rpy:117 А я думала, мы с Сайто-саном будем печь пече"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "А я думала, мы с Сайто-саном будем печь печенье вместе…" timeout 60.0
        assert "А я думала, мы с Сайто-саном будем печь печенье вместе…"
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
        advance until "Тянет-потянет…" timeout 60.0
        assert "Тянет-потянет…"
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
        advance until "Тянет-потянет…" timeout 60.0
        assert "Тянет-потянет…"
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
        advance until "Блин — Сиеста меня только что подставила?" timeout 60.0
        assert "Блин — Сиеста меня только что подставила?"
    testcase d_1121:
        description "chapters/2/script-ch2_7.rpy:142 Тогда, пожалуйста, разотрите это масло до мя"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Тогда, пожалуйста, разотрите это масло до мягкого пастообразного состояния. А пока я подготовлю муку." timeout 60.0
        assert "Тогда, пожалуйста, разотрите это масло до мягкого пастообразного состояния. А пока я подготовлю муку."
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
        advance until "Дальше добавьте сахар и желток и снова хорошо размешайте." timeout 60.0
        assert "Дальше добавьте сахар и желток и снова хорошо размешайте."
    testcase d_1127:
        description "chapters/2/script-ch2_7.rpy:157 Сначала сахар, а когда хорошо перемешается —"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Сначала сахар, а когда хорошо перемешается — только потом желток." timeout 60.0
        assert "Сначала сахар, а когда хорошо перемешается — только потом желток."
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
        advance until "Ещё не печётся, а уже неплохо пахнет." timeout 60.0
        assert "Ещё не печётся, а уже неплохо пахнет."
    testcase d_1130:
        description "chapters/2/script-ch2_7.rpy:165 Как?"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Как?" timeout 60.0
        assert "Как?"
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
        advance until "…Да, так сойдёт." timeout 60.0
        assert "…Да, так сойдёт."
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
        advance until "Ага, на тебя." timeout 60.0
        assert "Ага, на тебя."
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
        advance until "Мм-мм-мм. Как она проворно и ловко всё делает." timeout 60.0
        assert "Мм-мм-мм. Как она проворно и ловко всё делает."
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
        advance until "Осталось дождаться, пока хорошо испечётся." timeout 60.0
        assert "Осталось дождаться, пока хорошо испечётся."
    testcase d_1140:
        description "chapters/2/script-ch2_7.rpy:185 Не терпится дождаться готового."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Не терпится дождаться готового." timeout 60.0
        assert "Не терпится дождаться готового."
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
        advance until "Что ж, без церемоний." timeout 60.0
        assert "Что ж, без церемоний."
    testcase d_1147:
        description "chapters/2/script-ch2_7.rpy:202 Мм! Вкусно! Как и ожидалось от Сиесты — прав"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Мм! Вкусно! Как и ожидалось от Сиесты — правда вкусно." timeout 60.0
        assert "Мм! Вкусно! Как и ожидалось от Сиесты — правда вкусно."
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
        advance until "Да нет, по сути я тут ничего полезного не сделал. Но печенье правда вкусное." timeout 60.0
        assert "Да нет, по сути я тут ничего полезного не сделал. Но печенье правда вкусное."
    testcase d_1150:
        description "chapters/2/script-ch2_7.rpy:210 Уфуфу, ешьте сколько угодно."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Уфуфу, ешьте сколько угодно." timeout 60.0
        assert "Уфуфу, ешьте сколько угодно."
    testcase d_1151:
        description "chapters/2/script-ch2_7.rpy:212 Жалко, если съем один. Давай вместе, Сиеста."
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "Жалко, если съем один. Давай вместе, Сиеста." timeout 60.0
        assert "Жалко, если съем один. Давай вместе, Сиеста."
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
        advance until "Эй, Табита — сегодня хорошая погода. Не пойти ли нам куда-нибудь?" timeout 60.0
        assert "Эй, Табита — сегодня хорошая погода. Не пойти ли нам куда-нибудь?"
    testcase d_1154:
        description "chapters/2/script-ch2_7.rpy:226 …У меня уже в планах."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…У меня уже в планах." timeout 60.0
        assert "…У меня уже в планах."
    testcase d_1155:
        description "chapters/2/script-ch2_7.rpy:229 …Что?! Табита выходит на улицу!?"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…Что?! Табита выходит на улицу!?" timeout 60.0
        assert "…Что?! Табита выходит на улицу!?"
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
        advance until "А, нет, я не говорю, что странно выходить. Просто я хотел позвать, а меня опередили…" timeout 60.0
        assert "А, нет, я не говорю, что странно выходить. Просто я хотел позвать, а меня опередили…"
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
        advance until "А… прости, всё как раз объяснилось." timeout 60.0
        assert "А… прости, всё как раз объяснилось."
    testcase d_1161:
        description "chapters/2/script-ch2_7.rpy:245 …Поэтому сегодня я не могу пойти."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…Поэтому сегодня я не могу пойти." timeout 60.0
        assert "…Поэтому сегодня я не могу пойти."
    testcase d_1162:
        description "chapters/2/script-ch2_7.rpy:248 Ха-ха-ха. Ну, раз так — я хоть сумки подержу"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "Ха-ха-ха. Ну, раз так — я хоть сумки подержу." timeout 60.0
        assert "Ха-ха-ха. Ну, раз так — я хоть сумки подержу."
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
        advance until "…Только их станет довольно тяжело носить." timeout 60.0
        assert "…Только их станет довольно тяжело носить."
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
        advance until "А, такое я уж точно потащу. Не переживай, полааагайся на меня." timeout 60.0
        assert "А, такое я уж точно потащу. Не переживай, полааагайся на меня."
    testcase d_1169:
        description "chapters/2/script-ch2_7.rpy:264 …Ладно. Прошу."
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…Ладно. Прошу." timeout 60.0
        assert "…Ладно. Прошу."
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
        advance until "Фух, как всегда шумно. Итак, в какую сторону книжный?" timeout 60.0
        assert "Фух, как всегда шумно. Итак, в какую сторону книжный?"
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
        advance until "Ок. Поехали." timeout 60.0
        assert "Ок. Поехали."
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
        advance until "Вот это, где вывеска висит?" timeout 60.0
        assert "Вот это, где вывеска висит?"
    testcase d_1177:
        description "chapters/2/script-ch2_7.rpy:282 …Вывеска?"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "…Вывеска?" timeout 60.0
        assert "…Вывеска?"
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
        advance until "Здорово. Везёт же." timeout 60.0
        assert "Здорово. Везёт же."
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
        advance until "Ваа, Табита расстроена так, что видно невооружённым глазом. Значит, очень ждала." timeout 60.0
        assert "Ваа, Табита расстроена так, что видно невооружённым глазом. Значит, очень ждала."
    testcase d_1186:
        description "chapters/2/script-ch2_7.rpy:314 Бывает и так."
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "Бывает и так." timeout 60.0
        assert "Бывает и так."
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
        advance until "Ну, не будешь же ты покупать книги только сегодня. Можно прийти в другой раз." timeout 60.0
        assert "Ну, не будешь же ты покупать книги только сегодня. Можно прийти в другой раз."
    testcase d_1189:
        description "chapters/2/script-ch2_7.rpy:319 …Нет гарантии, что нужная книга дождётся до "
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "…Нет гарантии, что нужная книга дождётся до следующего раза." timeout 60.0
        assert "…Нет гарантии, что нужная книга дождётся до следующего раза."
    testcase d_1190:
        description "chapters/2/script-ch2_7.rpy:322 Угх. Верно, но…"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "Угх. Верно, но…" timeout 60.0
        assert "Угх. Верно, но…"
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
        advance until "А, вот что: в следующий раз я тихонько сбегаю вместо тебя. Назови название — куплю." timeout 60.0
        assert "А, вот что: в следующий раз я тихонько сбегаю вместо тебя. Назови название — куплю."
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
        advance until "Э-э, ну, погода-то отличная, и наверняка пересохло в горле, верно?" timeout 60.0
        assert "Э-э, ну, погода-то отличная, и наверняка пересохло в горле, верно?"
    testcase d_1199:
        description "chapters/2/script-ch2_7.rpy:350 Там у лотка продают сок, сбегаю принесу."
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "Там у лотка продают сок, сбегаю принесу." timeout 60.0
        assert "Там у лотка продают сок, сбегаю принесу."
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
        advance until "А, кстати, это какой сок? Меню прочитать не смог, так что взял наугад — не страшно?" timeout 60.0
        assert "А, кстати, это какой сок? Меню прочитать не смог, так что взял наугад — не страшно?"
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
        advance until "…А это сок брусники." timeout 60.0
        assert "…А это сок брусники."
    testcase d_1207:
        description "chapters/2/script-ch2_7.rpy:369 Ишь ты… Не знаю я, что за брусника такая… Да"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "Ишь ты… Не знаю я, что за брусника такая… Да ладно, приступаю!" timeout 60.0
        assert "Ишь ты… Не знаю я, что за брусника такая… Да ладно, приступаю!"
    testcase d_1208:
        description "chapters/2/script-ch2_7.rpy:372 Пф — кислый, но вкусный."
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "Пф — кислый, но вкусный." timeout 60.0
        assert "Пф — кислый, но вкусный."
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
        advance until "Давай обойдём и другие места." timeout 60.0
        assert "Давай обойдём и другие места."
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
        advance until "Да ладно. В такой день можно и по витринам походить — давай погуляем." timeout 60.0
        assert "Да ладно. В такой день можно и по витринам походить — давай погуляем."
    testcase d_1215:
        description "chapters/2/script-ch2_8.rpy:22 …Вин-дау… что?"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "…Вин-дау… что?" timeout 60.0
        assert "…Вин-дау… что?"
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
        advance until "Это слово из моей страны — значит, пройтись по магазинам и заглянуть в витрины, даже если не покупаешь." timeout 60.0
        assert "Это слово из моей страны — значит, пройтись по магазинам и заглянуть в витрины, даже если не покупаешь."
    testcase d_1218:
        description "chapters/2/script-ch2_8.rpy:30 …Мне всё равно."
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "…Мне всё равно." timeout 60.0
        assert "…Мне всё равно."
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
        advance until "Понятно. Рад." timeout 60.0
        assert "Понятно. Рад."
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
        advance until "…Я сегодня домой." timeout 60.0
        assert "…Я сегодня домой."
    testcase d_1225:
        description "chapters/2/script-ch2_8.rpy:50 Понятно… Ну, дело в том."
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "Понятно… Ну, дело в том." timeout 60.0
        assert "Понятно… Ну, дело в том."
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
        advance until "А? Рад. Ну что ж, вернёмся в академию." timeout 60.0
        assert "А? Рад. Ну что ж, вернёмся в академию."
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
        advance until "Тууут. И что такое?" timeout 60.0
        assert "Тууут. И что такое?"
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
        advance until "Жааарко! Ну и жара. И ветра совсем нет…" timeout 60.0
        assert "Жааарко! Ну и жара. И ветра совсем нет…"
    testcase d_1234:
        description "chapters/2/script-ch2_8.rpy:83 Кирхе, тебе жара не по нраву? Кирхе Обжигающ"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Кирхе, тебе жара не по нраву? Кирхе Обжигающая… что это вообще?" timeout 60.0
        assert "Кирхе, тебе жара не по нраву? Кирхе Обжигающая… что это вообще?"
    testcase d_1235:
        description "chapters/2/script-ch2_8.rpy:86 Совсем не могу. Ах, разве нет какого-нибудь "
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Совсем не могу. Ах, разве нет какого-нибудь прохладного места?" timeout 60.0
        assert "Совсем не могу. Ах, разве нет какого-нибудь прохладного места?"
    testcase d_1236:
        description "chapters/2/script-ch2_8.rpy:89 Хм. Было ли где-нибудь…?"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Хм. Было ли где-нибудь…?" timeout 60.0
        assert "Хм. Было ли где-нибудь…?"
    testcase d_1237:
        description "chapters/2/script-ch2_8.rpy:92 …Точно, решила!!"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "…Точно, решила!!" timeout 60.0
        assert "…Точно, решила!!"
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
        advance until "Если хочешь прохлады — озеро. Дорогой, поедем на озеро!" timeout 60.0
        assert "Если хочешь прохлады — озеро. Дорогой, поедем на озеро!"
    testcase d_1240:
        description "chapters/2/script-ch2_8.rpy:100 Озеро? Рядом что ли?"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Озеро? Рядом что ли?" timeout 60.0
        assert "Озеро? Рядом что ли?"
    testcase d_1241:
        description "chapters/2/script-ch2_8.rpy:102 Вот и договорились. Раз решили — поторопимся"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "Вот и договорились. Раз решили — поторопимся. Ну же, ну же, ну же." timeout 60.0
        assert "Вот и договорились. Раз решили — поторопимся. Ну же, ну же, ну же."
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
        advance until "Ну а что? Раз едем на озеро — дело только одно." timeout 60.0
        assert "Ну а что? Раз едем на озеро — дело только одно."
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
        advance until "В такой прекрасный день просидеть на солнце, тупо ожидая, пока клюнет? И речи быть не может." timeout 60.0
        assert "В такой прекрасный день просидеть на солнце, тупо ожидая, пока клюнет? И речи быть не может."
    testcase d_1249:
        description "chapters/2/script-ch2_8.rpy:136 А, точно. Действительно жарко."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "А, точно. Действительно жарко." timeout 60.0
        assert "А, точно. Действительно жарко."
    testcase d_1250:
        description "chapters/2/script-ch2_8.rpy:139 И во-первых, ни у тебя, ни у меня нет снасте"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "И во-первых, ни у тебя, ни у меня нет снастей." timeout 60.0
        assert "И во-первых, ни у тебя, ни у меня нет снастей."
    testcase d_1251:
        description "chapters/2/script-ch2_8.rpy:142 Ха, точно подмечено!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "Ха, точно подмечено!" timeout 60.0
        assert "Ха, точно подмечено!"
    testcase d_1252:
        description "chapters/2/script-ch2_8.rpy:145 Раз едем на озеро — только и дела, что купат"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "Раз едем на озеро — только и дела, что купаться." timeout 60.0
        assert "Раз едем на озеро — только и дела, что купаться."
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
        advance until "А, для порядка: ты ведь умеешь плавать, Дорогой?" timeout 60.0
        assert "А, для порядка: ты ведь умеешь плавать, Дорогой?"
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
        advance until "Хорошо. Скучно бы было, если бы ты остался один на берегу." timeout 60.0
        assert "Хорошо. Скучно бы было, если бы ты остался один на берегу."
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
        advance until "Сразу к делу, как всегда." timeout 60.0
        assert "Сразу к делу, как всегда."
    testcase d_1259:
        description "chapters/2/script-ch2_8.rpy:168 В том-то и дело. В жару лучше всего искупать"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1051")
        advance until "В том-то и дело. В жару лучше всего искупаться в море или бассейне." timeout 60.0
        assert "В том-то и дело. В жару лучше всего искупаться в море или бассейне."
    testcase d_1260:
        description "chapters/2/script-ch2_8.rpy:176 Приключение в тени!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "Приключение в тени!" timeout 60.0
        assert "Приключение в тени!"
    testcase d_1261:
        description "chapters/2/script-ch2_8.rpy:178 Ишь ты, это тоже может быть неплохо."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "Ишь ты, это тоже может быть неплохо." timeout 60.0
        assert "Ишь ты, это тоже может быть неплохо."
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
        advance until "Серьёзно ли она это…? Или со мной просто развлекаются?" timeout 60.0
        assert "Серьёзно ли она это…? Или со мной просто развлекаются?"
    testcase d_1264:
        description "chapters/2/script-ch2_8.rpy:185 Но раз уж едем на озеро — сначала надо искуп"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "Но раз уж едем на озеро — сначала надо искупаться!" timeout 60.0
        assert "Но раз уж едем на озеро — сначала надо искупаться!"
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
        advance until "Ладно, идём на озеро купаться. А вот с приготовлениями…" timeout 60.0
        assert "Ладно, идём на озеро купаться. А вот с приготовлениями…"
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
        advance until "Чтооо!?" timeout 60.0
        assert "Чтооо!?"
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
        advance until "Ну ты и растяпа, Дорогой. Я вперёд." timeout 60.0
        assert "Ну ты и растяпа, Дорогой. Я вперёд."
    testcase d_1272:
        description "chapters/2/script-ch2_8.rpy:210 И правда ушла. Уж очень хотела поплавать."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "И правда ушла. Уж очень хотела поплавать." timeout 60.0
        assert "И правда ушла. Уж очень хотела поплавать."
    testcase d_1273:
        description "chapters/2/script-ch2_8.rpy:213 Вооот я!!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Вооот я!!" timeout 60.0
        assert "Вооот я!!"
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
        advance until "Я-я не могу вот так «сейчас приду»! Кирхе, на тебе же ничего нет, да!?" timeout 60.0
        assert "Я-я не могу вот так «сейчас приду»! Кирхе, на тебе же ничего нет, да!?"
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
        advance until "Ааа! Перестань так на меня наваливаться!" timeout 60.0
        assert "Ааа! Перестань так на меня наваливаться!"
    testcase d_1280:
        description "chapters/2/script-ch2_8.rpy:227 А? Что такое? Вдруг присел на корточки."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "А? Что такое? Вдруг присел на корточки." timeout 60.0
        assert "А? Что такое? Вдруг присел на корточки."
    testcase d_1281:
        description "chapters/2/script-ch2_8.rpy:229 Ну это, случилось то, что бывает только с му"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Ну это, случилось то, что бывает только с мужчинами." timeout 60.0
        assert "Ну это, случилось то, что бывает только с мужчинами."
    testcase d_1282:
        description "chapters/2/script-ch2_8.rpy:231 А, это? Уфуфу, Дорогой, какой ты наивный. Ми"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "А, это? Уфуфу, Дорогой, какой ты наивный. Милый!" timeout 60.0
        assert "А, это? Уфуфу, Дорогой, какой ты наивный. Милый!"
    testcase d_1283:
        description "chapters/2/script-ch2_8.rpy:233 М-м-милый… Понятно."
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "М-м-милый… Понятно." timeout 60.0
        assert "М-м-милый… Понятно."
    testcase d_1284:
        description "chapters/2/script-ch2_8.rpy:235 Совсем покраснел. Прямо съем!"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "Совсем покраснел. Прямо съем!" timeout 60.0
        assert "Совсем покраснел. Прямо съем!"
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
        advance until "Привет, Харуна… Похоже, ты что-то читала. Что?" timeout 60.0
        assert "Привет, Харуна… Похоже, ты что-то читала. Что?"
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
        advance until "А, стой, дай я угадаю?" timeout 60.0
        assert "А, стой, дай я угадаю?"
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
        advance until "Итак, по-моему…" timeout 60.0
        assert "Итак, по-моему…"
    testcase d_1292:
        description "chapters/2/script-ch2_8.rpy:273 Дневник, разумеется."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "Дневник, разумеется." timeout 60.0
        assert "Дневник, разумеется."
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
        advance until "Сумка у меня была, но я её потеряла, когда бежала." timeout 60.0
        assert "Сумка у меня была, но я её потеряла, когда бежала."
    testcase d_1295:
        description "chapters/2/script-ch2_8.rpy:282 А-а так…"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "А-а так…" timeout 60.0
        assert "А-а так…"
    testcase d_1296:
        description "chapters/2/script-ch2_8.rpy:284 Кое-что осталось со мной, но теперь моё сокр"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "Кое-что осталось со мной, но теперь моё сокровище — вот это." timeout 60.0
        assert "Кое-что осталось со мной, но теперь моё сокровище — вот это."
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
        advance until "Ученический справочник, разумеется." timeout 60.0
        assert "Ученический справочник, разумеется."
    testcase d_1300:
        description "chapters/2/script-ch2_8.rpy:298 Точно. Он был в кармане формы, поэтому едва "
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1056")
        advance until "Точно. Он был в кармане формы, поэтому едва уцелел." timeout 60.0
        assert "Точно. Он был в кармане формы, поэтому едва уцелел."
    testcase d_1301:
        description "chapters/2/script-ch2_8.rpy:302 Сумка у меня была, но я её потеряла, когда б"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1056")
        advance until "Сумка у меня была, но я её потеряла, когда бежала." timeout 60.0
        assert "Сумка у меня была, но я её потеряла, когда бежала."
    testcase d_1302:
        description "chapters/2/script-ch2_8.rpy:305 А-а так…"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1056")
        advance until "А-а так…" timeout 60.0
        assert "А-а так…"
    testcase d_1303:
        description "chapters/2/script-ch2_8.rpy:312 Письмо от кого-нибудь, разумеется?"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "Письмо от кого-нибудь, разумеется?" timeout 60.0
        assert "Письмо от кого-нибудь, разумеется?"
    testcase d_1304:
        description "chapters/2/script-ch2_8.rpy:315 А-аа!? Н-нет, совсем не то!"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "А-аа!? Н-нет, совсем не то!" timeout 60.0
        assert "А-аа!? Н-нет, совсем не то!"
    testcase d_1305:
        description "chapters/2/script-ch2_8.rpy:317 А, не так? Я-то думал, любовное письмо от ко"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "А, не так? Я-то думал, любовное письмо от кого-то." timeout 60.0
        assert "А, не так? Я-то думал, любовное письмо от кого-то."
    testcase d_1306:
        description "chapters/2/script-ch2_8.rpy:320 Да нет же! Вот, вот он. Узнаёшь?"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "Да нет же! Вот, вот он. Узнаёшь?" timeout 60.0
        assert "Да нет же! Вот, вот он. Узнаёшь?"
    testcase d_1307:
        description "chapters/2/script-ch2_8.rpy:324 Ученический справочник? Ты его читала? И тут"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "Ученический справочник? Ты его читала? И тут остаёшься прилежной." timeout 60.0
        assert "Ученический справочник? Ты его читала? И тут остаёшься прилежной."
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
        advance until "Сумка у меня была, но я её потеряла, когда бежала." timeout 60.0
        assert "Сумка у меня была, но я её потеряла, когда бежала."
    testcase d_1310:
        description "chapters/2/script-ch2_8.rpy:332 Это моё единственное имущество… наверное?"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "Это моё единственное имущество… наверное?" timeout 60.0
        assert "Это моё единственное имущество… наверное?"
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
        advance until "Слова здесь понятны, но буквы я совсем не читаю." timeout 60.0
        assert "Слова здесь понятны, но буквы я совсем не читаю."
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
        advance until "Раньше я его не читала. А теперь — если не читать, боюсь, скоро забуду японский…" timeout 60.0
        assert "Раньше я его не читала. А теперь — если не читать, боюсь, скоро забуду японский…"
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
        advance until "Ну-ка, тут было что-то смешное… Э-э… «Не носить излишне яркую одежду»?" timeout 60.0
        assert "Ну-ка, тут было что-то смешное… Э-э… «Не носить излишне яркую одежду»?"
    testcase d_1317:
        description "chapters/2/script-ch2_8.rpy:352 Хи-хи. «По дороге в школу и из школы не отвл"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Хи-хи. «По дороге в школу и из школы не отвлекаться на лишние дела»!" timeout 60.0
        assert "Хи-хи. «По дороге в школу и из школы не отвлекаться на лишние дела»!"
    testcase d_1318:
        description "chapters/2/script-ch2_8.rpy:354 Тут и такое есть: «Учиться усердно и вести п"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Тут и такое есть: «Учиться усердно и вести правильный образ жизни»." timeout 60.0
        assert "Тут и такое есть: «Учиться усердно и вести правильный образ жизни»."
    testcase d_1319:
        description "chapters/2/script-ch2_8.rpy:356 Тут и гимн школы, и болельщицкая песня."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Тут и гимн школы, и болельщицкая песня." timeout 60.0
        assert "Тут и гимн школы, и болельщицкая песня."
    testcase d_1320:
        description "chapters/2/script-ch2_8.rpy:358 Ой, я совсем не умею их петь."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Ой, я совсем не умею их петь." timeout 60.0
        assert "Ой, я совсем не умею их петь."
    testcase d_1321:
        description "chapters/2/script-ch2_8.rpy:360 Уфуфу."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Уфуфу." timeout 60.0
        assert "Уфуфу."
    testcase d_1322:
        description "chapters/2/script-ch2_8.rpy:362 Кстати, в школьном автомате кнопка справа вс"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Кстати, в школьном автомате кнопка справа всегда была пустой?" timeout 60.0
        assert "Кстати, в школьном автомате кнопка справа всегда была пустой?"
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
        advance until "И почему поставщик её не чинит?" timeout 60.0
        assert "И почему поставщик её не чинит?"
    testcase d_1325:
        description "chapters/2/script-ch2_8.rpy:368 На самом деле этой кнопкой можно купить сок."
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "На самом деле этой кнопкой можно купить сок. Знаешь?" timeout 60.0
        assert "На самом деле этой кнопкой можно купить сок. Знаешь?"
    testcase d_1326:
        description "chapters/2/script-ch2_8.rpy:370 Гах! Не знал, что есть такая потайная кнопка"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "Гах! Не знал, что есть такая потайная кнопка!" timeout 60.0
        assert "Гах! Не знал, что есть такая потайная кнопка!"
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
        advance until "Она рассмеялась… Видно, рассказы о Японии — самое приятное для Харуны." timeout 60.0
        assert "Она рассмеялась… Видно, рассказы о Японии — самое приятное для Харуны."
