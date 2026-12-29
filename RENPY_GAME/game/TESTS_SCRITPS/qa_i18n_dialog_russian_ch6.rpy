# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 6.
testsuite qa_i18n_dialog_russian_ch6:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/6/script-ch6_1.rpy:73 Да."
        $ qa_reset_state()
        run Jump("ch6")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0001:
        description "chapters/6/script-ch6_1.rpy:88 Ммм…"
        $ qa_reset_state()
        run Jump("ch6")
        advance until "Ммм…" timeout 60.0
        assert "Ммм…"
    testcase d_0002:
        description "chapters/6/script-ch6_1.rpy:91 А?"
        $ qa_reset_state()
        run Jump("ch6")
        advance until "А?" timeout 60.0
        assert "А?"
    testcase d_0003:
        description "chapters/6/script-ch6_1.rpy:100 Что!?"
        $ qa_reset_state()
        run Jump("ch6")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0004:
        description "chapters/6/script-ch6_1.rpy:116 Принцесса!?"
        $ qa_reset_state()
        run Jump("ch6_s345")
        advance until "Принцесса!?" timeout 60.0
        assert "Принцесса!?"
    testcase d_0005:
        description "chapters/6/script-ch6_1.rpy:119 Что!?"
        $ qa_reset_state()
        run Jump("ch6_s345")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0006:
        description "chapters/6/script-ch6_1.rpy:187 Что!?"
        $ qa_reset_state()
        run Jump("ch6_s348")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0007:
        description "chapters/6/script-ch6_1.rpy:233 Понятно."
        $ qa_reset_state()
        run Jump("ch6_s349")
        advance until "Понятно." timeout 60.0
        assert "Понятно."
    testcase d_0008:
        description "chapters/6/script-ch6_1.rpy:292 Да."
        $ qa_reset_state()
        run Jump("ch6_s351")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0009:
        description "chapters/6/script-ch6_1.rpy:516 Да?"
        $ qa_reset_state()
        run Jump("ch6_s1429")
        advance until "Да?" timeout 60.0
        assert "Да?"
    testcase d_0010:
        description "chapters/6/script-ch6_1.rpy:538 Что-то не так с моей двоюродной сестрой?"
        $ qa_reset_state()
        run Jump("ch6_s1430")
        advance until "Что-то не так с моей двоюродной сестрой?" timeout 60.0
        assert "Что-то не так с моей двоюродной сестрой?"
    testcase d_0011:
        description "chapters/6/script-ch6_1.rpy:563 Что-то не так с женой моего брата?"
        $ qa_reset_state()
        run Jump("ch6_s1431")
        advance until "Что-то не так с женой моего брата?" timeout 60.0
        assert "Что-то не так с женой моего брата?"
    testcase d_0012:
        description "chapters/6/script-ch6_1.rpy:582 Что-то не так с моей невестой?"
        $ qa_reset_state()
        run Jump("ch6_s1432")
        advance until "Что-то не так с моей невестой?" timeout 60.0
        assert "Что-то не так с моей невестой?"
    testcase d_0013:
        description "chapters/6/script-ch6_1.rpy:589 Именно так."
        $ qa_reset_state()
        run Jump("ch6_s1432")
        advance until "Именно так." timeout 60.0
        assert "Именно так."
    testcase d_0014:
        description "chapters/6/script-ch6_1.rpy:724 Да."
        $ qa_reset_state()
        run Jump("ch6_s1439")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0015:
        description "chapters/6/script-ch6_1.rpy:778 Простите."
        $ qa_reset_state()
        run Jump("ch6_s1441")
        advance until "Простите." timeout 60.0
        assert "Простите."
    testcase d_0016:
        description "chapters/6/script-ch6_1.rpy:856 Ну и пусть случайность. Главное, что всё хор"
        $ qa_reset_state()
        run Jump("ch6_s1445")
        advance until "Ну и пусть случайность. Главное, что всё хорошо закончилось, правда?" timeout 60.0
        assert "Ну и пусть случайность. Главное, что всё хорошо закончилось, правда?"
    testcase d_0017:
        description "chapters/6/script-ch6_2.rpy:9 О, а здесь ещё оживлённее, чем везде, где мы"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "О, а здесь ещё оживлённее, чем везде, где мы побывали!" timeout 60.0
        assert "О, а здесь ещё оживлённее, чем везде, где мы побывали!"
    testcase d_0018:
        description "chapters/6/script-ch6_2.rpy:11 Похоже, это самый центр рынка."
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Похоже, это самый центр рынка." timeout 60.0
        assert "Похоже, это самый центр рынка."
    testcase d_0019:
        description "chapters/6/script-ch6_2.rpy:13 Как же я рада."
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Как же я рада." timeout 60.0
        assert "Как же я рада."
    testcase d_0020:
        description "chapters/6/script-ch6_2.rpy:15 А?"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "А?" timeout 60.0
        assert "А?"
    testcase d_0021:
        description "chapters/6/script-ch6_2.rpy:17 Раз на рынке так оживлённо, должно быть, мое"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Раз на рынке так оживлённо, должно быть, моему народу живётся не так уж плохо." timeout 60.0
        assert "Раз на рынке так оживлённо, должно быть, моему народу живётся не так уж плохо."
    testcase d_0022:
        description "chapters/6/script-ch6_2.rpy:18 Вот что значит королева. Даже на рынке о нар"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Вот что значит королева. Даже на рынке о народе думает." timeout 60.0
        assert "Вот что значит королева. Даже на рынке о народе думает."
    testcase d_0023:
        description "chapters/6/script-ch6_2.rpy:20 А я об этом и не подумал. Вот что значит гос"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "А я об этом и не подумал. Вот что значит государственный ум, Ваше Величество!" timeout 60.0
        assert "А я об этом и не подумал. Вот что значит государственный ум, Ваше Величество!"
    testcase d_0024:
        description "chapters/6/script-ch6_2.rpy:22 Право, меня не за что хвалить. Мне ведь почт"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Право, меня не за что хвалить. Мне ведь почти не доводится самой бывать на рынке." timeout 60.0
        assert "Право, меня не за что хвалить. Мне ведь почти не доводится самой бывать на рынке."
    testcase d_0025:
        description "chapters/6/script-ch6_2.rpy:24 Хотя, может быть, именно поэтому я и рада."
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Хотя, может быть, именно поэтому я и рада." timeout 60.0
        assert "Хотя, может быть, именно поэтому я и рада."
    testcase d_0026:
        description "chapters/6/script-ch6_2.rpy:26 Ха?"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0027:
        description "chapters/6/script-ch6_2.rpy:28 Понимаете, раньше этот мир был для меня лишь"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Понимаете, раньше этот мир был для меня лишь видом за окном. А теперь он здесь, рядом, до него можно дотронуться." timeout 60.0
        assert "Понимаете, раньше этот мир был для меня лишь видом за окном. А теперь он здесь, рядом, до него можно дотронуться."
    testcase d_0028:
        description "chapters/6/script-ch6_2.rpy:30 Для меня это обычная картина."
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Для меня это обычная картина." timeout 60.0
        assert "Для меня это обычная картина."
    testcase d_0029:
        description "chapters/6/script-ch6_2.rpy:32 Для вас это обыденно, а для меня — настоящее"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Для вас это обыденно, а для меня — настоящее событие. Давно мне не было так весело." timeout 60.0
        assert "Для вас это обыденно, а для меня — настоящее событие. Давно мне не было так весело."
    testcase d_0030:
        description "chapters/6/script-ch6_2.rpy:34 Тогда я рад."
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Тогда я рад." timeout 60.0
        assert "Тогда я рад."
    testcase d_0031:
        description "chapters/6/script-ch6_2.rpy:36 О? Похоже, там кто-то ссорится…"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "О? Похоже, там кто-то ссорится…" timeout 60.0
        assert "О? Похоже, там кто-то ссорится…"
    testcase d_0032:
        description "chapters/6/script-ch6_2.rpy:38 Эй, у тебя что, сушёная рыба опять подорожал"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Эй, у тебя что, сушёная рыба опять подорожала?" timeout 60.0
        assert "Эй, у тебя что, сушёная рыба опять подорожала?"
    testcase d_0033:
        description "chapters/6/script-ch6_2.rpy:40 А что я поделаю? Военные опять суда забрали,"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "А что я поделаю? Военные опять суда забрали, вот и ловим всё меньше." timeout 60.0
        assert "А что я поделаю? Военные опять суда забрали, вот и ловим всё меньше."
    testcase d_0034:
        description "chapters/6/script-ch6_2.rpy:42 Ну и ну. Куда ни глянь, везде одни дурные но"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Ну и ну. Куда ни глянь, везде одни дурные новости." timeout 60.0
        assert "Ну и ну. Куда ни глянь, везде одни дурные новости."
    testcase d_0035:
        description "chapters/6/script-ch6_2.rpy:44 А чего ты хотел? Как Её Величество затеяла э"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "А чего ты хотел? Как Её Величество затеяла эту войну, так торговля пошла на спад, а военные и вовсе распоясались." timeout 60.0
        assert "А чего ты хотел? Как Её Величество затеяла эту войну, так торговля пошла на спад, а военные и вовсе распоясались."
    testcase d_0036:
        description "chapters/6/script-ch6_2.rpy:46 Ничего хорошего из этого не вышло."
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Ничего хорошего из этого не вышло." timeout 60.0
        assert "Ничего хорошего из этого не вышло."
    testcase d_0037:
        description "chapters/6/script-ch6_2.rpy:48 А что ты хочешь? Королева-то совсем девчонка"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "А что ты хочешь? Королева-то совсем девчонка, жизни не знает." timeout 60.0
        assert "А что ты хочешь? Королева-то совсем девчонка, жизни не знает."
    testcase d_0038:
        description "chapters/6/script-ch6_2.rpy:50 …"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0039:
        description "chapters/6/script-ch6_2.rpy:52 А знаете что, Ваше Величество? Давайте-ка по"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "А знаете что, Ваше Величество? Давайте-ка поглядим, что там дальше!" timeout 60.0
        assert "А знаете что, Ваше Величество? Давайте-ка поглядим, что там дальше!"
    testcase d_0040:
        description "chapters/6/script-ch6_2.rpy:54 Фух…"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Фух…" timeout 60.0
        assert "Фух…"
    testcase d_0041:
        description "chapters/6/script-ch6_2.rpy:56 Простой народ откровенен. Люди прямо говорят"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Простой народ откровенен. Люди прямо говорят, отчего им стало так тяжело жить и кто в этом виноват." timeout 60.0
        assert "Простой народ откровенен. Люди прямо говорят, отчего им стало так тяжело жить и кто в этом виноват."
    testcase d_0042:
        description "chapters/6/script-ch6_2.rpy:58 Послушайте, Ваше Величество…"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "Послушайте, Ваше Величество…" timeout 60.0
        assert "Послушайте, Ваше Величество…"
    testcase d_0043:
        description "chapters/6/script-ch6_2.rpy:71 Не принимайте это близко к сердцу."
        $ qa_reset_state()
        run Jump("ch6_2_s361")
        advance until "Не принимайте это близко к сердцу." timeout 60.0
        assert "Не принимайте это близко к сердцу."
    testcase d_0044:
        description "chapters/6/script-ch6_2.rpy:73 А?"
        $ qa_reset_state()
        run Jump("ch6_2_s361")
        advance until "А?" timeout 60.0
        assert "А?"
    testcase d_0045:
        description "chapters/6/script-ch6_2.rpy:75 То есть прислушиваться к людям, конечно, важ"
        $ qa_reset_state()
        run Jump("ch6_2_s361")
        advance until "То есть прислушиваться к людям, конечно, важно. Но ведь не все обязательно думают так же, как эти двое, верно?" timeout 60.0
        assert "То есть прислушиваться к людям, конечно, важно. Но ведь не все обязательно думают так же, как эти двое, верно?"
    testcase d_0046:
        description "chapters/6/script-ch6_2.rpy:77 Тот торговец, может, просто прикрывается вой"
        $ qa_reset_state()
        run Jump("ch6_2_s361")
        advance until "Тот торговец, может, просто прикрывается войной, чтобы поднять цены…" timeout 60.0
        assert "Тот торговец, может, просто прикрывается войной, чтобы поднять цены…"
    testcase d_0047:
        description "chapters/6/script-ch6_2.rpy:79 По-моему, вам стоит поступать так, как вы сч"
        $ qa_reset_state()
        run Jump("ch6_2_s361")
        advance until "По-моему, вам стоит поступать так, как вы считаете нужным, Ваше Величество. Я в этом уверен." timeout 60.0
        assert "По-моему, вам стоит поступать так, как вы считаете нужным, Ваше Величество. Я в этом уверен."
    testcase d_0048:
        description "chapters/6/script-ch6_2.rpy:81 Спасибо, фамильяр."
        $ qa_reset_state()
        run Jump("ch6_2_s361")
        advance until "Спасибо, фамильяр." timeout 60.0
        assert "Спасибо, фамильяр."
    testcase d_0049:
        description "chapters/6/script-ch6_2.rpy:88 Важно то, что вы будете делать дальше."
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "Важно то, что вы будете делать дальше." timeout 60.0
        assert "Важно то, что вы будете делать дальше."
    testcase d_0050:
        description "chapters/6/script-ch6_2.rpy:90 Что я буду делать дальше…?"
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "Что я буду делать дальше…?" timeout 60.0
        assert "Что я буду делать дальше…?"
    testcase d_0051:
        description "chapters/6/script-ch6_2.rpy:92 Теперь вы знаете, что о вас думают. Это може"
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "Теперь вы знаете, что о вас думают. Это может подсказать, как действовать дальше." timeout 60.0
        assert "Теперь вы знаете, что о вас думают. Это может подсказать, как действовать дальше."
    testcase d_0052:
        description "chapters/6/script-ch6_2.rpy:94 А… Значит, на это можно смотреть и так."
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "А… Значит, на это можно смотреть и так." timeout 60.0
        assert "А… Значит, на это можно смотреть и так."
    testcase d_0053:
        description "chapters/6/script-ch6_2.rpy:96 Вот именно. Люди ведь часто говорят, что в г"
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "Вот именно. Люди ведь часто говорят, что в голову взбредёт. В интернете то же самое." timeout 60.0
        assert "Вот именно. Люди ведь часто говорят, что в голову взбредёт. В интернете то же самое."
    testcase d_0054:
        description "chapters/6/script-ch6_2.rpy:98 В интернете?"
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "В интернете?" timeout 60.0
        assert "В интернете?"
    testcase d_0055:
        description "chapters/6/script-ch6_2.rpy:100 А, это я так… Сам с собой разговариваю."
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "А, это я так… Сам с собой разговариваю." timeout 60.0
        assert "А, это я так… Сам с собой разговариваю."
    testcase d_0056:
        description "chapters/6/script-ch6_2.rpy:102 Понятно. Но всё равно спасибо. Мне немного п"
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "Понятно. Но всё равно спасибо. Мне немного полегчало." timeout 60.0
        assert "Понятно. Но всё равно спасибо. Мне немного полегчало."
    testcase d_0057:
        description "chapters/6/script-ch6_2.rpy:110 Люди бывают самые разные."
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "Люди бывают самые разные." timeout 60.0
        assert "Люди бывают самые разные."
    testcase d_0058:
        description "chapters/6/script-ch6_2.rpy:112 Самые разные…?"
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "Самые разные…?" timeout 60.0
        assert "Самые разные…?"
    testcase d_0059:
        description "chapters/6/script-ch6_2.rpy:114 Что бы ни случилось, одним это понравится, а"
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "Что бы ни случилось, одним это понравится, а другим нет." timeout 60.0
        assert "Что бы ни случилось, одним это понравится, а другим нет."
    testcase d_0060:
        description "chapters/6/script-ch6_2.rpy:116 Может, стоит просто постараться, чтобы довол"
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "Может, стоит просто постараться, чтобы довольных становилось всё больше?" timeout 60.0
        assert "Может, стоит просто постараться, чтобы довольных становилось всё больше?"
    testcase d_0061:
        description "chapters/6/script-ch6_2.rpy:118 Неужели всё настолько просто?"
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "Неужели всё настолько просто?" timeout 60.0
        assert "Неужели всё настолько просто?"
    testcase d_0062:
        description "chapters/6/script-ch6_2.rpy:120 Ну, сказать легко. Но всё ещё впереди."
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "Ну, сказать легко. Но всё ещё впереди." timeout 60.0
        assert "Ну, сказать легко. Но всё ещё впереди."
    testcase d_0063:
        description "chapters/6/script-ch6_2.rpy:122 Верно. Я ведь совсем недавно стала королевой"
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "Верно. Я ведь совсем недавно стала королевой. С моей стороны было бы слишком многого требовать, чтобы меня уже сейчас признали все." timeout 60.0
        assert "Верно. Я ведь совсем недавно стала королевой. С моей стороны было бы слишком многого требовать, чтобы меня уже сейчас признали все."
    testcase d_0064:
        description "chapters/6/script-ch6_2.rpy:124 Э-э, я не совсем это имел в виду."
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "Э-э, я не совсем это имел в виду." timeout 60.0
        assert "Э-э, я не совсем это имел в виду."
    testcase d_0065:
        description "chapters/6/script-ch6_2.rpy:131 Во всяком случае, как королеве мне ещё много"
        $ qa_reset_state()
        run Jump("ch6_2_s364")
        advance until "Во всяком случае, как королеве мне ещё многому предстоит научиться…" timeout 60.0
        assert "Во всяком случае, как королеве мне ещё многому предстоит научиться…"
    testcase d_0066:
        description "chapters/6/script-ch6_2.rpy:133 Не стоит так расстраиваться… Постойте! Я зна"
        $ qa_reset_state()
        run Jump("ch6_2_s364")
        advance until "Не стоит так расстраиваться… Постойте! Я знаю одно место, куда вас отведу!" timeout 60.0
        assert "Не стоит так расстраиваться… Постойте! Я знаю одно место, куда вас отведу!"
    testcase d_0067:
        description "chapters/6/script-ch6_2.rpy:135 А? Ах, фамильяр, подождите меня!"
        $ qa_reset_state()
        run Jump("ch6_2_s364")
        advance until "А? Ах, фамильяр, подождите меня!" timeout 60.0
        assert "А? Ах, фамильяр, подождите меня!"
    testcase d_0068:
        description "chapters/6/script-ch6_2.rpy:142 Так вот где вы хотели поднять мне настроение"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Так вот где вы хотели поднять мне настроение… Это ведь харчевня?" timeout 60.0
        assert "Так вот где вы хотели поднять мне настроение… Это ведь харчевня?"
    testcase d_0069:
        description "chapters/6/script-ch6_2.rpy:144 Ага. Когда грустно, лучше всего поесть!"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Ага. Когда грустно, лучше всего поесть!" timeout 60.0
        assert "Ага. Когда грустно, лучше всего поесть!"
    testcase d_0070:
        description "chapters/6/script-ch6_2.rpy:146 Вот, держите! Заждались небось?"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Вот, держите! Заждались небось?" timeout 60.0
        assert "Вот, держите! Заждались небось?"
    testcase d_0071:
        description "chapters/6/script-ch6_2.rpy:148 Вот и принесли! Попробуйте. Здесь очень вкус"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Вот и принесли! Попробуйте. Здесь очень вкусно готовят мясо!" timeout 60.0
        assert "Вот и принесли! Попробуйте. Здесь очень вкусно готовят мясо!"
    testcase d_0072:
        description "chapters/6/script-ch6_2.rpy:150 Ах, хорошо. Это… жареная рыба. А это овощной"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Ах, хорошо. Это… жареная рыба. А это овощной суп." timeout 60.0
        assert "Ах, хорошо. Это… жареная рыба. А это овощной суп."
    testcase d_0073:
        description "chapters/6/script-ch6_2.rpy:152 Аппетитно выглядит, правда? Ну же, ешьте!"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Аппетитно выглядит, правда? Ну же, ешьте!" timeout 60.0
        assert "Аппетитно выглядит, правда? Ну же, ешьте!"
    testcase d_0074:
        description "chapters/6/script-ch6_2.rpy:154 Ах да. Великий Основатель Бримир, благодарим"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Ах да. Великий Основатель Бримир, благодарим тебя за скромную трапезу, что ты даровал нам этим утром…" timeout 60.0
        assert "Ах да. Великий Основатель Бримир, благодарим тебя за скромную трапезу, что ты даровал нам этим утром…"
    testcase d_0075:
        description "chapters/6/script-ch6_2.rpy:156 В-вы и здесь будете это делать?"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "В-вы и здесь будете это делать?" timeout 60.0
        assert "В-вы и здесь будете это делать?"
    testcase d_0076:
        description "chapters/6/script-ch6_2.rpy:158 Что ж, приступим… Ам."
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Что ж, приступим… Ам." timeout 60.0
        assert "Что ж, приступим… Ам."
    testcase d_0077:
        description "chapters/6/script-ch6_2.rpy:160 Ну как? Ну как?"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Ну как? Ну как?" timeout 60.0
        assert "Ну как? Ну как?"
    testcase d_0078:
        description "chapters/6/script-ch6_2.rpy:162 Очень вкусно!"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Очень вкусно!" timeout 60.0
        assert "Очень вкусно!"
    testcase d_0079:
        description "chapters/6/script-ch6_2.rpy:164 Вот видите!"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Вот видите!" timeout 60.0
        assert "Вот видите!"
    testcase d_0080:
        description "chapters/6/script-ch6_2.rpy:166 Неужели вас всегда так вкусно кормят?"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Неужели вас всегда так вкусно кормят?" timeout 60.0
        assert "Неужели вас всегда так вкусно кормят?"
    testcase d_0081:
        description "chapters/6/script-ch6_2.rpy:168 В замке, наверное, готовят роскошнее, но зде"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "В замке, наверное, готовят роскошнее, но здесь тоже неплохо, правда?" timeout 60.0
        assert "В замке, наверное, готовят роскошнее, но здесь тоже неплохо, правда?"
    testcase d_0082:
        description "chapters/6/script-ch6_2.rpy:169 Вроде повеселела. Хотя уж не знаю, в еде ли "
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Вроде повеселела. Хотя уж не знаю, в еде ли дело." timeout 60.0
        assert "Вроде повеселела. Хотя уж не знаю, в еде ли дело."
    testcase d_0083:
        description "chapters/6/script-ch6_2.rpy:171 Вы так много знаете, фамильяр."
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Вы так много знаете, фамильяр." timeout 60.0
        assert "Вы так много знаете, фамильяр."
    testcase d_0084:
        description "chapters/6/script-ch6_2.rpy:173 Да нет. Я вообще ничего не знаю об этом мире"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Да нет. Я вообще ничего не знаю об этом мире… то есть об этой стране." timeout 60.0
        assert "Да нет. Я вообще ничего не знаю об этом мире… то есть об этой стране."
    testcase d_0085:
        description "chapters/6/script-ch6_2.rpy:175 Ах да, вы правы."
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Ах да, вы правы." timeout 60.0
        assert "Ах да, вы правы."
    testcase d_0086:
        description "chapters/6/script-ch6_2.rpy:177 Да?"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Да?" timeout 60.0
        assert "Да?"
    testcase d_0087:
        description "chapters/6/script-ch6_2.rpy:179 Луиза сказала, что вы из другого мира."
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Луиза сказала, что вы из другого мира." timeout 60.0
        assert "Луиза сказала, что вы из другого мира."
    testcase d_0088:
        description "chapters/6/script-ch6_2.rpy:181 Ну, это правда."
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Ну, это правда." timeout 60.0
        assert "Ну, это правда."
    testcase d_0089:
        description "chapters/6/script-ch6_2.rpy:183 Я давно хотела вас спросить. Каков ваш мир?"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Я давно хотела вас спросить. Каков ваш мир?" timeout 60.0
        assert "Я давно хотела вас спросить. Каков ваш мир?"
    testcase d_0090:
        description "chapters/6/script-ch6_2.rpy:185 Каков он… Ну, даже не знаю…"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "Каков он… Ну, даже не знаю…" timeout 60.0
        assert "Каков он… Ну, даже не знаю…"
    testcase d_0091:
        description "chapters/6/script-ch6_2.rpy:198 Это мир без королей."
        $ qa_reset_state()
        run Jump("ch6_2_s366")
        advance until "Это мир без королей." timeout 60.0
        assert "Это мир без королей."
    testcase d_0092:
        description "chapters/6/script-ch6_2.rpy:200 Без короля!? Тогда кто и как управляет стран"
        $ qa_reset_state()
        run Jump("ch6_2_s366")
        advance until "Без короля!? Тогда кто и как управляет страной?" timeout 60.0
        assert "Без короля!? Тогда кто и как управляет страной?"
    testcase d_0093:
        description "chapters/6/script-ch6_2.rpy:202 Ну, в некоторых странах короли всё-таки есть"
        $ qa_reset_state()
        run Jump("ch6_2_s366")
        advance until "Ну, в некоторых странах короли всё-таки есть, но настоящей власти у них нет." timeout 60.0
        assert "Ну, в некоторых странах короли всё-таки есть, но настоящей власти у них нет."
    testcase d_0094:
        description "chapters/6/script-ch6_2.rpy:204 А-а…"
        $ qa_reset_state()
        run Jump("ch6_2_s366")
        advance until "А-а…" timeout 60.0
        assert "А-а…"
    testcase d_0095:
        description "chapters/6/script-ch6_2.rpy:211 Это мир без магии."
        $ qa_reset_state()
        run Jump("ch6_2_s367")
        advance until "Это мир без магии." timeout 60.0
        assert "Это мир без магии."
    testcase d_0096:
        description "chapters/6/script-ch6_2.rpy:213 Без магии…? Наверное, жить в таком мире неуд"
        $ qa_reset_state()
        run Jump("ch6_2_s367")
        advance until "Без магии…? Наверное, жить в таком мире неудобно." timeout 60.0
        assert "Без магии…? Наверное, жить в таком мире неудобно."
    testcase d_0097:
        description "chapters/6/script-ch6_2.rpy:215 Ну, не совсем. Вместо магии у нас есть наука"
        $ qa_reset_state()
        run Jump("ch6_2_s367")
        advance until "Ну, не совсем. Вместо магии у нас есть наука." timeout 60.0
        assert "Ну, не совсем. Вместо магии у нас есть наука."
    testcase d_0098:
        description "chapters/6/script-ch6_2.rpy:217 Наука…?"
        $ qa_reset_state()
        run Jump("ch6_2_s367")
        advance until "Наука…?" timeout 60.0
        assert "Наука…?"
    testcase d_0099:
        description "chapters/6/script-ch6_2.rpy:224 Можно сказать, мир без ночи."
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "Можно сказать, мир без ночи." timeout 60.0
        assert "Можно сказать, мир без ночи."
    testcase d_0100:
        description "chapters/6/script-ch6_2.rpy:226 У вас не бывает ночи?! Солнце никогда не зах"
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "У вас не бывает ночи?! Солнце никогда не заходит и у вас всегда день?" timeout 60.0
        assert "У вас не бывает ночи?! Солнце никогда не заходит и у вас всегда день?"
    testcase d_0101:
        description "chapters/6/script-ch6_2.rpy:228 Ну, точнее, у нас и по ночам горят огни, так"
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "Ну, точнее, у нас и по ночам горят огни, так что настоящей темноты почти не осталось." timeout 60.0
        assert "Ну, точнее, у нас и по ночам горят огни, так что настоящей темноты почти не осталось."
    testcase d_0102:
        description "chapters/6/script-ch6_2.rpy:230 А, понятно. Но во сколько же вам тогда обход"
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "А, понятно. Но во сколько же вам тогда обходятся дрова?" timeout 60.0
        assert "А, понятно. Но во сколько же вам тогда обходятся дрова?"
    testcase d_0103:
        description "chapters/6/script-ch6_2.rpy:232 А? Нет, дрова нам не нужны. У нас электричес"
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "А? Нет, дрова нам не нужны. У нас электрическое освещение." timeout 60.0
        assert "А? Нет, дрова нам не нужны. У нас электрическое освещение."
    testcase d_0104:
        description "chapters/6/script-ch6_2.rpy:234 Электричеством?"
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "Электричеством?" timeout 60.0
        assert "Электричеством?"
    testcase d_0105:
        description "chapters/6/script-ch6_2.rpy:236 Это что-то вроде… молнии, наверное."
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "Это что-то вроде… молнии, наверное." timeout 60.0
        assert "Это что-то вроде… молнии, наверное."
    testcase d_0106:
        description "chapters/6/script-ch6_2.rpy:238 Молнией… Понятно."
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "Молнией… Понятно." timeout 60.0
        assert "Молнией… Понятно."
    testcase d_0107:
        description "chapters/6/script-ch6_2.rpy:245 А кто управляет вашим миром?"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "А кто управляет вашим миром?" timeout 60.0
        assert "А кто управляет вашим миром?"
    testcase d_0108:
        description "chapters/6/script-ch6_2.rpy:247 Ну… У нас в стране все вместе выбирают депут"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "Ну… У нас в стране все вместе выбирают депутатов парламента…" timeout 60.0
        assert "Ну… У нас в стране все вместе выбирают депутатов парламента…"
    testcase d_0109:
        description "chapters/6/script-ch6_2.rpy:249 Парламент? Депутаты?"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "Парламент? Депутаты?" timeout 60.0
        assert "Парламент? Депутаты?"
    testcase d_0110:
        description "chapters/6/script-ch6_2.rpy:251 Ну, в парламенте две палаты — палата предста"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "Ну, в парламенте две палаты — палата представителей и палата советников, а дальше… Эх, надо было лучше учиться…" timeout 60.0
        assert "Ну, в парламенте две палаты — палата представителей и палата советников, а дальше… Эх, надо было лучше учиться…"
    testcase d_0111:
        description "chapters/6/script-ch6_2.rpy:253 В общем, короля нет. Все вместе выбирают тех"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "В общем, короля нет. Все вместе выбирают тех, кто будет управлять страной." timeout 60.0
        assert "В общем, короля нет. Все вместе выбирают тех, кто будет управлять страной."
    testcase d_0112:
        description "chapters/6/script-ch6_2.rpy:255 Народ сам выбирает своего правителя… Неужели"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "Народ сам выбирает своего правителя… Неужели такое возможно?" timeout 60.0
        assert "Народ сам выбирает своего правителя… Неужели такое возможно?"
    testcase d_0113:
        description "chapters/6/script-ch6_2.rpy:257 Ну, у нас в стране так и было."
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "Ну, у нас в стране так и было." timeout 60.0
        assert "Ну, у нас в стране так и было."
    testcase d_0114:
        description "chapters/6/script-ch6_2.rpy:259 Я не могу представить мир без короля. Значит"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "Я не могу представить мир без короля. Значит, в других мирах бывают такие страны." timeout 60.0
        assert "Я не могу представить мир без короля. Значит, в других мирах бывают такие страны."
    testcase d_0115:
        description "chapters/6/script-ch6_2.rpy:261 Н-не знаю, что тут такого удивительного."
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "Н-не знаю, что тут такого удивительного." timeout 60.0
        assert "Н-не знаю, что тут такого удивительного."
    testcase d_0116:
        description "chapters/6/script-ch6_2.rpy:268 Мы ведь собирались просто прогуляться утром,"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Мы ведь собирались просто прогуляться утром, а уже совсем стемнело." timeout 60.0
        assert "Мы ведь собирались просто прогуляться утром, а уже совсем стемнело."
    testcase d_0117:
        description "chapters/6/script-ch6_2.rpy:270 Ага, похоже на то… Ха-ха-ха."
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Ага, похоже на то… Ха-ха-ха." timeout 60.0
        assert "Ага, похоже на то… Ха-ха-ха."
    testcase d_0118:
        description "chapters/6/script-ch6_2.rpy:271 Что же делать… Если признаться, что я самово"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Что же делать… Если признаться, что я самовольно увёл принцессу и весь день бродил с ней по городу, Луиза точно меня накажет." timeout 60.0
        assert "Что же делать… Если признаться, что я самовольно увёл принцессу и весь день бродил с ней по городу, Луиза точно меня накажет."
    testcase d_0119:
        description "chapters/6/script-ch6_2.rpy:273 Что случилось? Вас что-то тревожит?"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Что случилось? Вас что-то тревожит?" timeout 60.0
        assert "Что случилось? Вас что-то тревожит?"
    testcase d_0120:
        description "chapters/6/script-ch6_2.rpy:275 Я просто подумал, что Луиза страшно разозлит"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Я просто подумал, что Луиза страшно разозлится, если я вернусь вот так." timeout 60.0
        assert "Я просто подумал, что Луиза страшно разозлится, если я вернусь вот так."
    testcase d_0121:
        description "chapters/6/script-ch6_2.rpy:277 А, понятно… Хи-хи. Я даже немного позавидова"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "А, понятно… Хи-хи. Я даже немного позавидовала Луизе." timeout 60.0
        assert "А, понятно… Хи-хи. Я даже немного позавидовала Луизе."
    testcase d_0122:
        description "chapters/6/script-ch6_2.rpy:279 Ха?"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0123:
        description "chapters/6/script-ch6_2.rpy:281 Я завидую ей. У неё есть человек, рядом с ко"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Я завидую ей. У неё есть человек, рядом с которым она может быть собой." timeout 60.0
        assert "Я завидую ей. У неё есть человек, рядом с которым она может быть собой."
    testcase d_0124:
        description "chapters/6/script-ch6_2.rpy:283 А? Простите, но кто с кем может быть собой?"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "А? Простите, но кто с кем может быть собой?" timeout 60.0
        assert "А? Простите, но кто с кем может быть собой?"
    testcase d_0125:
        description "chapters/6/script-ch6_2.rpy:285 Конечно же, Луиза с вами. Раз она не скрывае"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Конечно же, Луиза с вами. Раз она не скрывает от вас своих чувств, значит, она вам доверяет, не так ли?" timeout 60.0
        assert "Конечно же, Луиза с вами. Раз она не скрывает от вас своих чувств, значит, она вам доверяет, не так ли?"
    testcase d_0126:
        description "chapters/6/script-ch6_2.rpy:287 Правда?"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Правда?" timeout 60.0
        assert "Правда?"
    testcase d_0127:
        description "chapters/6/script-ch6_2.rpy:289 Как же я ей завидую! Хотя бы иногда она може"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Как же я ей завидую! Хотя бы иногда она может просто быть собой." timeout 60.0
        assert "Как же я ей завидую! Хотя бы иногда она может просто быть собой."
    testcase d_0128:
        description "chapters/6/script-ch6_2.rpy:291 А мне постоянно приходится играть роль королевы…"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "А мне постоянно приходится играть роль королевы…" timeout 60.0
        assert "А мне постоянно приходится играть роль королевы…"
    testcase d_0129:
        description "chapters/6/script-ch6_2.rpy:293 Вот как это бывает…"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Вот как это бывает…" timeout 60.0
        assert "Вот как это бывает…"
    testcase d_0130:
        description "chapters/6/script-ch6_2.rpy:294 Вот только если я сейчас вернусь и Луиза дас"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Вот только если я сейчас вернусь и Луиза даст волю своим чувствам, она меня, пожалуй, до смерти забьёт…" timeout 60.0
        assert "Вот только если я сейчас вернусь и Луиза даст волю своим чувствам, она меня, пожалуй, до смерти забьёт…"
    testcase d_0131:
        description "chapters/6/script-ch6_2.rpy:296 Ну что ж, мой способный фамильяр, объясни-ка"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Ну что ж, мой способный фамильяр, объясни-ка, как всё это произошло." timeout 60.0
        assert "Ну что ж, мой способный фамильяр, объясни-ка, как всё это произошло."
    testcase d_0132:
        description "chapters/6/script-ch6_2.rpy:298 А, она и правда злится."
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "А, она и правда злится." timeout 60.0
        assert "А, она и правда злится."
    testcase d_0133:
        description "chapters/6/script-ch6_2.rpy:300 А как же иначе! Я проснулась, а принцессы не"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "А как же иначе! Я проснулась, а принцессы нет, и ты тоже исчез!" timeout 60.0
        assert "А как же иначе! Я проснулась, а принцессы нет, и ты тоже исчез!"
    testcase d_0134:
        description "chapters/6/script-ch6_2.rpy:302 И до самого заката от тебя ни слуху ни духу!"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "И до самого заката от тебя ни слуху ни духу!" timeout 60.0
        assert "И до самого заката от тебя ни слуху ни духу!"
    testcase d_0135:
        description "chapters/6/script-ch6_2.rpy:304 Сама удивляюсь, откуда у меня столько довери"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Сама удивляюсь, откуда у меня столько доверия к тебе и терпения! Ведь я так и ждала твоего возвращения, даже во дворец не сообщила!" timeout 60.0
        assert "Сама удивляюсь, откуда у меня столько доверия к тебе и терпения! Ведь я так и ждала твоего возвращения, даже во дворец не сообщила!"
    testcase d_0136:
        description "chapters/6/script-ch6_2.rpy:306 Я и сам удивлён."
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Я и сам удивлён." timeout 60.0
        assert "Я и сам удивлён."
    testcase d_0137:
        description "chapters/6/script-ch6_2.rpy:308 Итак. Хочешь напоследок что-нибудь сказать?"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Итак. Хочешь напоследок что-нибудь сказать?" timeout 60.0
        assert "Итак. Хочешь напоследок что-нибудь сказать?"
    testcase d_0138:
        description "chapters/6/script-ch6_2.rpy:310 Э-э…"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "Э-э…" timeout 60.0
        assert "Э-э…"
    testcase d_0139:
        description "chapters/6/script-ch6_2.rpy:323 Я не виноват! Принцесса рано встала, а я про"
        $ qa_reset_state()
        run Jump("ch6_2_s371")
        advance until "Я не виноват! Принцесса рано встала, а я просто пошёл с ней на утреннюю прогулку!" timeout 60.0
        assert "Я не виноват! Принцесса рано встала, а я просто пошёл с ней на утреннюю прогулку!"
    testcase d_0140:
        description "chapters/6/script-ch6_2.rpy:325 О, правда?"
        $ qa_reset_state()
        run Jump("ch6_2_s371")
        advance until "О, правда?" timeout 60.0
        assert "О, правда?"
    testcase d_0141:
        description "chapters/6/script-ch6_2.rpy:327 Именно. Теперь ты поняла?"
        $ qa_reset_state()
        run Jump("ch6_2_s371")
        advance until "Именно. Теперь ты поняла?" timeout 60.0
        assert "Именно. Теперь ты поняла?"
    testcase d_0142:
        description "chapters/6/script-ch6_2.rpy:329 Как же! Врёшь, так хоть ври правдоподобнее!"
        $ qa_reset_state()
        run Jump("ch6_2_s371")
        advance until "Как же! Врёшь, так хоть ври правдоподобнее!" timeout 60.0
        assert "Как же! Врёшь, так хоть ври правдоподобнее!"
    testcase d_0143:
        description "chapters/6/script-ch6_2.rpy:336 Да, я был на свидании с принцессой и ни о чё"
        $ qa_reset_state()
        run Jump("ch6_2_s372")
        advance until "Да, я был на свидании с принцессой и ни о чём не жалею! Она попросила показать ей город, вот мы и обошли все достопримечательности! Чем не свидание?" timeout 60.0
        assert "Да, я был на свидании с принцессой и ни о чём не жалею! Она попросила показать ей город, вот мы и обошли все достопримечательности! Чем не свидание?"
    testcase d_0144:
        description "chapters/6/script-ch6_2.rpy:338 …"
        $ qa_reset_state()
        run Jump("ch6_2_s372")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0145:
        description "chapters/6/script-ch6_2.rpy:341 Да и принцесса повеселилась. Теперь и помере"
        $ qa_reset_state()
        run Jump("ch6_2_s372")
        advance until "Да и принцесса повеселилась. Теперь и помереть не жалко. Ха-ха-ха!" timeout 60.0
        assert "Да и принцесса повеселилась. Теперь и помереть не жалко. Ха-ха-ха!"
    testcase d_0146:
        description "chapters/6/script-ch6_2.rpy:343 …Понятно. Тогда и мне не придётся сдерживать"
        $ qa_reset_state()
        run Jump("ch6_2_s372")
        advance until "…Понятно. Тогда и мне не придётся сдерживаться." timeout 60.0
        assert "…Понятно. Тогда и мне не придётся сдерживаться."
    testcase d_0147:
        description "chapters/6/script-ch6_2.rpy:350 Хотел посмотреть, как обстоят дела в городе."
        $ qa_reset_state()
        run Jump("ch6_2_s373")
        advance until "Хотел посмотреть, как обстоят дела в городе. Мы с ней ходили туда, где народу побольше, слушали, какие слухи ходят." timeout 60.0
        assert "Хотел посмотреть, как обстоят дела в городе. Мы с ней ходили туда, где народу побольше, слушали, какие слухи ходят."
    testcase d_0148:
        description "chapters/6/script-ch6_2.rpy:352 Вот как… Неужели принцесса до сих пор сомнев"
        $ qa_reset_state()
        run Jump("ch6_2_s373")
        advance until "Вот как… Неужели принцесса до сих пор сомневается, что справится с обязанностями королевы?" timeout 60.0
        assert "Вот как… Неужели принцесса до сих пор сомневается, что справится с обязанностями королевы?"
    testcase d_0149:
        description "chapters/6/script-ch6_2.rpy:355 Да. Вот я и повёл её перекусить, чтобы она х"
        $ qa_reset_state()
        run Jump("ch6_2_s373")
        advance until "Да. Вот я и повёл её перекусить, чтобы она хоть немного отвлеклась." timeout 60.0
        assert "Да. Вот я и повёл её перекусить, чтобы она хоть немного отвлеклась."
    testcase d_0150:
        description "chapters/6/script-ch6_2.rpy:357 Постой, так вы из-за тебя и задержались?! Потому что ты свернул перекусить?!"
        $ qa_reset_state()
        run Jump("ch6_2_s373")
        advance until "Постой, так вы из-за тебя и задержались?! Потому что ты свернул перекусить?!" timeout 60.0
        assert "Постой, так вы из-за тебя и задержались?! Потому что ты свернул перекусить?!"
    testcase d_0151:
        description "chapters/6/script-ch6_2.rpy:359 Н-ну, пожалуй… Так точно, госпожа."
        $ qa_reset_state()
        run Jump("ch6_2_s373")
        advance until "Н-ну, пожалуй… Так точно, госпожа." timeout 60.0
        assert "Н-ну, пожалуй… Так точно, госпожа."
    testcase d_0152:
        description "chapters/6/script-ch6_2.rpy:366 А если бы с принцессой что-нибудь случилось?"
        $ qa_reset_state()
        run Jump("ch6_2_s374")
        advance until "А если бы с принцессой что-нибудь случилось?! Что бы ты тогда делал, пёс бестолковый?!" timeout 60.0
        assert "А если бы с принцессой что-нибудь случилось?! Что бы ты тогда делал, пёс бестолковый?!"
    testcase d_0153:
        description "chapters/6/script-ch6_2.rpy:368 А-а-а-а-а-а-а-а!"
        $ qa_reset_state()
        run Jump("ch6_2_s374")
        advance until "А-а-а-а-а-а-а-а!" timeout 60.0
        assert "А-а-а-а-а-а-а-а!"
    testcase d_0154:
        description "chapters/6/script-ch6_3.rpy:41 Ах, как хорошо, что вы ещё не спите!"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Ах, как хорошо, что вы ещё не спите!" timeout 60.0
        assert "Ах, как хорошо, что вы ещё не спите!"
    testcase d_0155:
        description "chapters/6/script-ch6_3.rpy:44 Ваше Величество? Что случилось?"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Ваше Величество? Что случилось?" timeout 60.0
        assert "Ваше Величество? Что случилось?"
    testcase d_0156:
        description "chapters/6/script-ch6_3.rpy:46 Я пришла попросить вас об одной маленькой ус"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Я пришла попросить вас об одной маленькой услуге, господин фамильяр." timeout 60.0
        assert "Я пришла попросить вас об одной маленькой услуге, господин фамильяр."
    testcase d_0157:
        description "chapters/6/script-ch6_3.rpy:48 Об услуге? Если я могу чем-то помочь — тольк"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Об услуге? Если я могу чем-то помочь — только скажите." timeout 60.0
        assert "Об услуге? Если я могу чем-то помочь — только скажите."
    testcase d_0158:
        description "chapters/6/script-ch6_3.rpy:50 Ах, как я рада! Мне очень хочется увидеть но"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Ах, как я рада! Мне очень хочется увидеть ночной город. Вы не могли бы показать мне его?" timeout 60.0
        assert "Ах, как я рада! Мне очень хочется увидеть ночной город. Вы не могли бы показать мне его?"
    testcase d_0159:
        description "chapters/6/script-ch6_3.rpy:53 Ч-что?! Да мне только что от Луизы за нашу д"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Ч-что?! Да мне только что от Луизы за нашу дневную прогулку влетело! Я еле жив остался!" timeout 60.0
        assert "Ч-что?! Да мне только что от Луизы за нашу дневную прогулку влетело! Я еле жив остался!"
    testcase d_0160:
        description "chapters/6/script-ch6_3.rpy:55 Днём я бывала там несколько раз, но после за"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Днём я бывала там несколько раз, но после заката я ни разу не выходила в город." timeout 60.0
        assert "Днём я бывала там несколько раз, но после заката я ни разу не выходила в город."
    testcase d_0161:
        description "chapters/6/script-ch6_3.rpy:58 Вы хотите… чтобы мы тайком выбрались из гост"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Вы хотите… чтобы мы тайком выбрались из гостиницы и пошли в город?" timeout 60.0
        assert "Вы хотите… чтобы мы тайком выбрались из гостиницы и пошли в город?"
    testcase d_0162:
        description "chapters/6/script-ch6_3.rpy:60 Да. Пойдём."
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Да. Пойдём." timeout 60.0
        assert "Да. Пойдём."
    testcase d_0163:
        description "chapters/6/script-ch6_3.rpy:63 Я ведь даже переоделась. Видите? Я уже готов"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Я ведь даже переоделась. Видите? Я уже готова!" timeout 60.0
        assert "Я ведь даже переоделась. Видите? Я уже готова!"
    testcase d_0164:
        description "chapters/6/script-ch6_3.rpy:66 А я ещё не готов! Морально в первую очередь!"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "А я ещё не готов! Морально в первую очередь!" timeout 60.0
        assert "А я ещё не готов! Морально в первую очередь!"
    testcase d_0165:
        description "chapters/6/script-ch6_3.rpy:70 Ух, ну и взгляд у принцессы! Меня уже совест"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Ух, ну и взгляд у принцессы! Меня уже совесть замучила!" timeout 60.0
        assert "Ух, ну и взгляд у принцессы! Меня уже совесть замучила!"
    testcase d_0166:
        description "chapters/6/script-ch6_3.rpy:71 Хотя… Нет уж, с меня хватит. Не хочу снова п"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Хотя… Нет уж, с меня хватит. Не хочу снова получить от Луизы…" timeout 60.0
        assert "Хотя… Нет уж, с меня хватит. Не хочу снова получить от Луизы…"
    testcase d_0167:
        description "chapters/6/script-ch6_3.rpy:74 …"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0168:
        description "chapters/6/script-ch6_3.rpy:77 Ладно. Только тихонько, чтобы Луиза нас не застукала, договорились?"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Ладно. Только тихонько, чтобы Луиза нас не застукала, договорились?" timeout 60.0
        assert "Ладно. Только тихонько, чтобы Луиза нас не застукала, договорились?"
    testcase d_0169:
        description "chapters/6/script-ch6_3.rpy:80 Да! Конечно!"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Да! Конечно!" timeout 60.0
        assert "Да! Конечно!"
    testcase d_0170:
        description "chapters/6/script-ch6_3.rpy:82 Эх… Стоит девушке настоять на своём, и я уже"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Эх… Стоит девушке настоять на своём, и я уже не могу ей отказать. Когда-нибудь это меня точно погубит." timeout 60.0
        assert "Эх… Стоит девушке настоять на своём, и я уже не могу ей отказать. Когда-нибудь это меня точно погубит."
    testcase d_0171:
        description "chapters/6/script-ch6_3.rpy:90 Что-то случилось?"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Что-то случилось?" timeout 60.0
        assert "Что-то случилось?"
    testcase d_0172:
        description "chapters/6/script-ch6_3.rpy:92 Как же преображается город по ночам! Днём он"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Как же преображается город по ночам! Днём он выглядит совсем иначе. Будто мы попали в другой город…!" timeout 60.0
        assert "Как же преображается город по ночам! Днём он выглядит совсем иначе. Будто мы попали в другой город…!"
    testcase d_0173:
        description "chapters/6/script-ch6_3.rpy:95 Ну, здесь-то так и есть."
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Ну, здесь-то так и есть." timeout 60.0
        assert "Ну, здесь-то так и есть."
    testcase d_0174:
        description "chapters/6/script-ch6_3.rpy:97 Подходи, не стесняйся! Эй, парень, с какой к"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Подходи, не стесняйся! Эй, парень, с какой красавицей гуляешь! Не желаешь прикупить ей что-нибудь?" timeout 60.0
        assert "Подходи, не стесняйся! Эй, парень, с какой красавицей гуляешь! Не желаешь прикупить ей что-нибудь?"
    testcase d_0175:
        description "chapters/6/script-ch6_3.rpy:100 О, как красиво! Столько разноцветных колец!"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "О, как красиво! Столько разноцветных колец!" timeout 60.0
        assert "О, как красиво! Столько разноцветных колец!"
    testcase d_0176:
        description "chapters/6/script-ch6_3.rpy:103 Э-э… Ваше Величество, неужели вы таких колец раньше не видели?"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Э-э… Ваше Величество, неужели вы таких колец раньше не видели?" timeout 60.0
        assert "Э-э… Ваше Величество, неужели вы таких колец раньше не видели?"
    testcase d_0177:
        description "chapters/6/script-ch6_3.rpy:105 Ну почему же, видела. Но разве они не прекра"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Ну почему же, видела. Но разве они не прекрасны? Ой, а это…" timeout 60.0
        assert "Ну почему же, видела. Но разве они не прекрасны? Ой, а это…"
    testcase d_0178:
        description "chapters/6/script-ch6_3.rpy:107 А какое тебе понравилось, юная леди?"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "А какое тебе понравилось, юная леди?" timeout 60.0
        assert "А какое тебе понравилось, юная леди?"
    testcase d_0179:
        description "chapters/6/script-ch6_3.rpy:110 Вот, пожалуй, это, наверху. Какая тонкая раб"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "Вот, пожалуй, это, наверху. Какая тонкая работа…" timeout 60.0
        assert "Вот, пожалуй, это, наверху. Какая тонкая работа…"
    testcase d_0180:
        description "chapters/6/script-ch6_3.rpy:128 Я куплю вам его."
        $ qa_reset_state()
        run Jump("ch6_3_s1165")
        advance until "Я куплю вам его." timeout 60.0
        assert "Я куплю вам его."
    testcase d_0181:
        description "chapters/6/script-ch6_3.rpy:132 Ну, на такое колечко у меня с собой денег хватит."
        $ qa_reset_state()
        run Jump("ch6_3_s1165")
        advance until "Ну, на такое колечко у меня с собой денег хватит." timeout 60.0
        assert "Ну, на такое колечко у меня с собой денег хватит."
    testcase d_0182:
        description "chapters/6/script-ch6_3.rpy:134 Нет, я имела в виду другое…"
        $ qa_reset_state()
        run Jump("ch6_3_s1165")
        advance until "Нет, я имела в виду другое…" timeout 60.0
        assert "Нет, я имела в виду другое…"
    testcase d_0183:
        description "chapters/6/script-ch6_3.rpy:143 У вас ведь наверняка есть кольца получше?"
        $ qa_reset_state()
        run Jump("ch6_3_s1166")
        advance until "У вас ведь наверняка есть кольца получше?" timeout 60.0
        assert "У вас ведь наверняка есть кольца получше?"
    testcase d_0184:
        description "chapters/6/script-ch6_3.rpy:145 Ну да, так и есть, но…"
        $ qa_reset_state()
        run Jump("ch6_3_s1166")
        advance until "Ну да, так и есть, но…" timeout 60.0
        assert "Ну да, так и есть, но…"
    testcase d_0185:
        description "chapters/6/script-ch6_3.rpy:147 Но это либо фамильные драгоценности, либо по"
        $ qa_reset_state()
        run Jump("ch6_3_s1166")
        advance until "Но это либо фамильные драгоценности, либо подарки нашему дому. Лично мне они не принадлежат." timeout 60.0
        assert "Но это либо фамильные драгоценности, либо подарки нашему дому. Лично мне они не принадлежат."
    testcase d_0186:
        description "chapters/6/script-ch6_3.rpy:151 Пусть само кольцо стоит недорого, но какая р"
        $ qa_reset_state()
        run Jump("ch6_3_s1166")
        advance until "Пусть само кольцо стоит недорого, но какая радость — разглядывать их и самой выбирать! А эта радость бесценна." timeout 60.0
        assert "Пусть само кольцо стоит недорого, но какая радость — разглядывать их и самой выбирать! А эта радость бесценна."
    testcase d_0187:
        description "chapters/6/script-ch6_3.rpy:160 Может, стоит заглянуть и в другие лавки?"
        $ qa_reset_state()
        run Jump("ch6_3_s1167")
        advance until "Может, стоит заглянуть и в другие лавки?" timeout 60.0
        assert "Может, стоит заглянуть и в другие лавки?"
    testcase d_0188:
        description "chapters/6/script-ch6_3.rpy:162 Хм? Ох, да, конечно."
        $ qa_reset_state()
        run Jump("ch6_3_s1167")
        advance until "Хм? Ох, да, конечно." timeout 60.0
        assert "Хм? Ох, да, конечно."
    testcase d_0189:
        description "chapters/6/script-ch6_3.rpy:163 Согласилась, а сама глаз от колец не отводит"
        $ qa_reset_state()
        run Jump("ch6_3_s1167")
        advance until "Согласилась, а сама глаз от колец не отводит. Вот ведь, даже принцесса в такие минуты — самая обыкновенная девушка." timeout 60.0
        assert "Согласилась, а сама глаз от колец не отводит. Вот ведь, даже принцесса в такие минуты — самая обыкновенная девушка."
    testcase d_0190:
        description "chapters/6/script-ch6_3.rpy:165 Ладно!"
        $ qa_reset_state()
        run Jump("ch6_3_s1167")
        advance until "Ладно!" timeout 60.0
        assert "Ладно!"
    testcase d_0191:
        description "chapters/6/script-ch6_3.rpy:174 Хозяин, дай-ка мне вот это кольцо. Столько хватит?"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "Хозяин, дай-ка мне вот это кольцо. Столько хватит?" timeout 60.0
        assert "Хозяин, дай-ка мне вот это кольцо. Столько хватит?"
    testcase d_0192:
        description "chapters/6/script-ch6_3.rpy:176 Господин фамильяр?!"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "Господин фамильяр?!" timeout 60.0
        assert "Господин фамильяр?!"
    testcase d_0193:
        description "chapters/6/script-ch6_3.rpy:178 Изволь! Спасибо за покупку!"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "Изволь! Спасибо за покупку!" timeout 60.0
        assert "Изволь! Спасибо за покупку!"
    testcase d_0194:
        description "chapters/6/script-ch6_3.rpy:180 Вот, держите, Ваше Величество."
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "Вот, держите, Ваше Величество." timeout 60.0
        assert "Вот, держите, Ваше Величество."
    testcase d_0195:
        description "chapters/6/script-ch6_3.rpy:186 Ах… Спасибо вам…"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "Ах… Спасибо вам…" timeout 60.0
        assert "Ах… Спасибо вам…"
    testcase d_0196:
        description "chapters/6/script-ch6_3.rpy:190 Хи-хи. Ну как вам?"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "Хи-хи. Ну как вам?" timeout 60.0
        assert "Хи-хи. Ну как вам?"
    testcase d_0197:
        description "chapters/6/script-ch6_3.rpy:192 Да, для колечка с уличного лотка очень даже красиво."
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "Да, для колечка с уличного лотка очень даже красиво." timeout 60.0
        assert "Да, для колечка с уличного лотка очень даже красиво."
    testcase d_0198:
        description "chapters/6/script-ch6_3.rpy:196 Хи-хи. А у меня на пальце оно совсем как пом"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "Хи-хи. А у меня на пальце оно совсем как помолвочное, правда?" timeout 60.0
        assert "Хи-хи. А у меня на пальце оно совсем как помолвочное, правда?"
    testcase d_0199:
        description "chapters/6/script-ch6_3.rpy:198 А?"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "А?" timeout 60.0
        assert "А?"
    testcase d_0200:
        description "chapters/6/script-ch6_3.rpy:200 Да так, ничего. Хи-хи."
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "Да так, ничего. Хи-хи." timeout 60.0
        assert "Да так, ничего. Хи-хи."
