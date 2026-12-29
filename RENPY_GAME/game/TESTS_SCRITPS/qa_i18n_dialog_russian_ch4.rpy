# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 4.
testsuite qa_i18n_dialog_russian_ch4:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/4/script-ch4_1.rpy:38 Я не случайно попросил вас всех собраться в столь ранний час."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Я не случайно попросил вас всех собраться в столь ранний час." timeout 60.0
        assert "Я не случайно попросил вас всех собраться в столь ранний час."
    testcase d_0001:
        description "chapters/4/script-ch4_1.rpy:41 Мне хотелось бы услышать объяснения по поводу девушки, которую мадемуазель Вальер без разрешения поселила в академии."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Мне хотелось бы услышать объяснения по поводу девушки, которую мадемуазель Вальер без разрешения поселила в академии." timeout 60.0
        assert "Мне хотелось бы услышать объяснения по поводу девушки, которую мадемуазель Вальер без разрешения поселила в академии."
    testcase d_0002:
        description "chapters/4/script-ch4_1.rpy:47 Прежде чем объясниться, позвольте мне сказать вот что. Эта девушка, Харуна, не причинила академии никакого вреда."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Прежде чем объясниться, позвольте мне сказать вот что. Эта девушка, Харуна, не причинила академии никакого вреда." timeout 60.0
        assert "Прежде чем объясниться, позвольте мне сказать вот что. Эта девушка, Харуна, не причинила академии никакого вреда."
    testcase d_0003:
        description "chapters/4/script-ch4_1.rpy:50 Вред причинила я. Если уж кого-то и наказывать, то только меня."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Вред причинила я. Если уж кого-то и наказывать, то только меня." timeout 60.0
        assert "Вред причинила я. Если уж кого-то и наказывать, то только меня."
    testcase d_0004:
        description "chapters/4/script-ch4_1.rpy:53 Я не прошу ничего взамен, но надеюсь, что вы будете снисходительны к Харуне."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Я не прошу ничего взамен, но надеюсь, что вы будете снисходительны к Харуне." timeout 60.0
        assert "Я не прошу ничего взамен, но надеюсь, что вы будете снисходительны к Харуне."
    testcase d_0005:
        description "chapters/4/script-ch4_1.rpy:60 Луиза…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Луиза…" timeout 60.0
        assert "Луиза…"
    testcase d_0006:
        description "chapters/4/script-ch4_1.rpy:63 Луиза-сан…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Луиза-сан…" timeout 60.0
        assert "Луиза-сан…"
    testcase d_0007:
        description "chapters/4/script-ch4_1.rpy:69 Мадемуазель Вальер. Я хорошо понимаю ваши чу"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Мадемуазель Вальер. Я хорошо понимаю ваши чувства." timeout 60.0
        assert "Мадемуазель Вальер. Я хорошо понимаю ваши чувства."
    testcase d_0008:
        description "chapters/4/script-ch4_1.rpy:71 Однако в академии есть правила. Все, кто здесь живёт, обязаны их соблюдать…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Однако в академии есть правила. Все, кто здесь живёт, обязаны их соблюдать…" timeout 60.0
        assert "Однако в академии есть правила. Все, кто здесь живёт, обязаны их соблюдать…"
    testcase d_0009:
        description "chapters/4/script-ch4_1.rpy:77 Профессор Кольбер, довольно."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Профессор Кольбер, довольно." timeout 60.0
        assert "Профессор Кольбер, довольно."
    testcase d_0010:
        description "chapters/4/script-ch4_1.rpy:80 Ни мадемуазель Вальер, ни остальные не собирались нарушать правила."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Ни мадемуазель Вальер, ни остальные не собирались нарушать правила." timeout 60.0
        assert "Ни мадемуазель Вальер, ни остальные не собирались нарушать правила."
    testcase d_0011:
        description "chapters/4/script-ch4_1.rpy:83 У вас были на то причины, верно?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "У вас были на то причины, верно?" timeout 60.0
        assert "У вас были на то причины, верно?"
    testcase d_0012:
        description "chapters/4/script-ch4_1.rpy:89 И всё же, господин ректор…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "И всё же, господин ректор…" timeout 60.0
        assert "И всё же, господин ректор…"
    testcase d_0013:
        description "chapters/4/script-ch4_1.rpy:95 Так вот, юная леди, не напомните ли вы мне ваше имя?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Так вот, юная леди, не напомните ли вы мне ваше имя?" timeout 60.0
        assert "Так вот, юная леди, не напомните ли вы мне ваше имя?"
    testcase d_0014:
        description "chapters/4/script-ch4_1.rpy:101 Да… Очень приятно. Меня зовут Таканаги Харуна."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Да… Очень приятно. Меня зовут Таканаги Харуна." timeout 60.0
        assert "Да… Очень приятно. Меня зовут Таканаги Харуна."
    testcase d_0015:
        description "chapters/4/script-ch4_1.rpy:108 Таканаги Харуна… Могу я называть вас мадемуа"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Таканаги Харуна… Могу я называть вас мадемуазель Харуна?" timeout 60.0
        assert "Таканаги Харуна… Могу я называть вас мадемуазель Харуна?"
    testcase d_0016:
        description "chapters/4/script-ch4_1.rpy:113 Нет, я… Зовите меня просто Харуной. «Мадемуазель Харуна»… Я ведь… Я не такого знатного рода…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Нет, я… Зовите меня просто Харуной. «Мадемуазель Харуна»… Я ведь… Я не такого знатного рода…" timeout 60.0
        assert "Нет, я… Зовите меня просто Харуной. «Мадемуазель Харуна»… Я ведь… Я не такого знатного рода…"
    testcase d_0017:
        description "chapters/4/script-ch4_1.rpy:116 …Понимаю. Что ж, так и буду вас называть… Кхм."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "…Понимаю. Что ж, так и буду вас называть… Кхм." timeout 60.0
        assert "…Понимаю. Что ж, так и буду вас называть… Кхм."
    testcase d_0018:
        description "chapters/4/script-ch4_1.rpy:119 Итак, Харуна, мадемуазель Вальер сказала, что вы прибыли из другого мира… Всё верно?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Итак, Харуна, мадемуазель Вальер сказала, что вы прибыли из другого мира… Всё верно?" timeout 60.0
        assert "Итак, Харуна, мадемуазель Вальер сказала, что вы прибыли из другого мира… Всё верно?"
    testcase d_0019:
        description "chapters/4/script-ch4_1.rpy:125 Да… Я жила совсем в другом мире."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Да… Я жила совсем в другом мире." timeout 60.0
        assert "Да… Я жила совсем в другом мире."
    testcase d_0020:
        description "chapters/4/script-ch4_1.rpy:129 О-о… Как любопытно."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "О-о… Как любопытно." timeout 60.0
        assert "О-о… Как любопытно."
    testcase d_0021:
        description "chapters/4/script-ch4_1.rpy:134 Харуна — моя одноклассница. В школе, где я учился, она была старостой нашего класса."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Харуна — моя одноклассница. В школе, где я учился, она была старостой нашего класса." timeout 60.0
        assert "Харуна — моя одноклассница. В школе, где я учился, она была старостой нашего класса."
    testcase d_0022:
        description "chapters/4/script-ch4_1.rpy:137 Одноклассница, говоришь?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Одноклассница, говоришь?" timeout 60.0
        assert "Одноклассница, говоришь?"
    testcase d_0023:
        description "chapters/4/script-ch4_1.rpy:141 Да. Так что я её знал, или, вернее, мы были "
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Да. Так что я её знал, или, вернее, мы были знакомы…" timeout 60.0
        assert "Да. Так что я её знал, или, вернее, мы были знакомы…"
    testcase d_0024:
        description "chapters/4/script-ch4_1.rpy:143 Вот я и попросил Луизу разрешить Харуне пожить здесь. И она согласилась."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Вот я и попросил Луизу разрешить Харуне пожить здесь. И она согласилась." timeout 60.0
        assert "Вот я и попросил Луизу разрешить Харуне пожить здесь. И она согласилась."
    testcase d_0025:
        description "chapters/4/script-ch4_1.rpy:149 Как, из того же мира, что и вы, Сайто?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Как, из того же мира, что и вы, Сайто?" timeout 60.0
        assert "Как, из того же мира, что и вы, Сайто?"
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
        description "chapters/4/script-ch4_1.rpy:167 Впрочем, до Сайто ничего подобного не случалось, так что наверняка я сказать не могу…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Впрочем, до Сайто ничего подобного не случалось, так что наверняка я сказать не могу…" timeout 60.0
        assert "Впрочем, до Сайто ничего подобного не случалось, так что наверняка я сказать не могу…"
    testcase d_0029:
        description "chapters/4/script-ch4_1.rpy:173 Мы до сих пор не знаем, как люди и предметы из других миров попадают сюда. Происходит ли это само собой или по чьей-то воле?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Мы до сих пор не знаем, как люди и предметы из других миров попадают сюда. Происходит ли это само собой или по чьей-то воле?" timeout 60.0
        assert "Мы до сих пор не знаем, как люди и предметы из других миров попадают сюда. Происходит ли это само собой или по чьей-то воле?"
    testcase d_0030:
        description "chapters/4/script-ch4_1.rpy:176 Впрочем, Сайто, несомненно, попал сюда благодаря заклинанию призыва мадемуазель Вальер."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Впрочем, Сайто, несомненно, попал сюда благодаря заклинанию призыва мадемуазель Вальер." timeout 60.0
        assert "Впрочем, Сайто, несомненно, попал сюда благодаря заклинанию призыва мадемуазель Вальер."
    testcase d_0031:
        description "chapters/4/script-ch4_1.rpy:182 А теперь, Харуна, не расскажете ли вы, как попали в этот мир?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "А теперь, Харуна, не расскажете ли вы, как попали в этот мир?" timeout 60.0
        assert "А теперь, Харуна, не расскажете ли вы, как попали в этот мир?"
    testcase d_0032:
        description "chapters/4/script-ch4_1.rpy:188 Я и сама не знаю… По дороге из школы меня вдруг ослепило ярким светом. А когда я опомнилась, была уже здесь. Больше ничего сказать не могу."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Я и сама не знаю… По дороге из школы меня вдруг ослепило ярким светом. А когда я опомнилась, была уже здесь. Больше ничего сказать не могу." timeout 60.0
        assert "Я и сама не знаю… По дороге из школы меня вдруг ослепило ярким светом. А когда я опомнилась, была уже здесь. Больше ничего сказать не могу."
    testcase d_0033:
        description "chapters/4/script-ch4_1.rpy:194 Потом меня схватили какие-то незнакомцы, но я сумела сбежать…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Потом меня схватили какие-то незнакомцы, но я сумела сбежать…" timeout 60.0
        assert "Потом меня схватили какие-то незнакомцы, но я сумела сбежать…"
    testcase d_0034:
        description "chapters/4/script-ch4_1.rpy:201 И когда я уже не знала, что делать, меня спа"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "И когда я уже не знала, что делать, меня спасли Хирага-кун, Луиза-сан и Сиеста-сан." timeout 60.0
        assert "И когда я уже не знала, что делать, меня спасли Хирага-кун, Луиза-сан и Сиеста-сан."
    testcase d_0035:
        description "chapters/4/script-ch4_1.rpy:204 О-о… Как загадочно. Что же привело вас обоих"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "О-о… Как загадочно. Что же привело вас обоих в этот мир?" timeout 60.0
        assert "О-о… Как загадочно. Что же привело вас обоих в этот мир?"
    testcase d_0036:
        description "chapters/4/script-ch4_1.rpy:209 А как быть со знаком? Старый Осман, как нам узнать, был ли заключён «Договор с подручным»?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "А как быть со знаком? Старый Осман, как нам узнать, был ли заключён «Договор с подручным»?" timeout 60.0
        assert "А как быть со знаком? Старый Осман, как нам узнать, был ли заключён «Договор с подручным»?"
    testcase d_0037:
        description "chapters/4/script-ch4_1.rpy:215 …А? До-го-вор с под-руч-ным? Что это, Хирага-кун?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "…А? До-го-вор с под-руч-ным? Что это, Хирага-кун?" timeout 60.0
        assert "…А? До-го-вор с под-руч-ным? Что это, Хирага-кун?"
    testcase d_0038:
        description "chapters/4/script-ch4_1.rpy:222 Ну… Это…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Ну… Это…" timeout 60.0
        assert "Ну… Это…"
    testcase d_0039:
        description "chapters/4/script-ch4_1.rpy:227 «Договор» — это соглашение. А «подручный» — это фамильяр."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "«Договор» — это соглашение. А «подручный» — это фамильяр." timeout 60.0
        assert "«Договор» — это соглашение. А «подручный» — это фамильяр."
    testcase d_0040:
        description "chapters/4/script-ch4_1.rpy:233 Именно. Заключая «Договор с подручным», маг признаёт фамильяра своим."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Именно. Заключая «Договор с подручным», маг признаёт фамильяра своим." timeout 60.0
        assert "Именно. Заключая «Договор с подручным», маг признаёт фамильяра своим."
    testcase d_0041:
        description "chapters/4/script-ch4_1.rpy:239 Я вовсе не сомневаюсь в ваших словах…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Я вовсе не сомневаюсь в ваших словах…" timeout 60.0
        assert "Я вовсе не сомневаюсь в ваших словах…"
    testcase d_0042:
        description "chapters/4/script-ch4_1.rpy:245 Но если с Харуной заключили договор, где-то на её теле должен был появиться знак."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Но если с Харуной заключили договор, где-то на её теле должен был появиться знак." timeout 60.0
        assert "Но если с Харуной заключили договор, где-то на её теле должен был появиться знак."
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
        description "chapters/4/script-ch4_1.rpy:259 Харуна, думаю, он говорит о таком же знаке, как у меня на левой руке."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Харуна, думаю, он говорит о таком же знаке, как у меня на левой руке." timeout 60.0
        assert "Харуна, думаю, он говорит о таком же знаке, как у меня на левой руке."
    testcase d_0046:
        description "chapters/4/script-ch4_1.rpy:266 А, правда… Я не заметила."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "А, правда… Я не заметила." timeout 60.0
        assert "А, правда… Я не заметила."
    testcase d_0047:
        description "chapters/4/script-ch4_1.rpy:271 Знак подтверждает, что договор с фамильяром заключён."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Знак подтверждает, что договор с фамильяром заключён." timeout 60.0
        assert "Знак подтверждает, что договор с фамильяром заключён."
    testcase d_0048:
        description "chapters/4/script-ch4_1.rpy:274 На тыльной стороне левой руки Сайто вы видите знак его договора с мадемуазель Вальер."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "На тыльной стороне левой руки Сайто вы видите знак его договора с мадемуазель Вальер." timeout 60.0
        assert "На тыльной стороне левой руки Сайто вы видите знак его договора с мадемуазель Вальер."
    testcase d_0049:
        description "chapters/4/script-ch4_1.rpy:280 Ты клянёшься Пентагону, владыке пяти сил. Благослови сие создание и сделай его моим фамильяром… Ну, как-то так."
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Ты клянёшься Пентагону, владыке пяти сил. Благослови сие создание и сделай его моим фамильяром… Ну, как-то так." timeout 60.0
        assert "Ты клянёшься Пентагону, владыке пяти сил. Благослови сие создание и сделай его моим фамильяром… Ну, как-то так."
    testcase d_0050:
        description "chapters/4/script-ch4_1.rpy:286 А потом целуешь фамильяра в знак клятвы…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "А потом целуешь фамильяра в знак клятвы…" timeout 60.0
        assert "А потом целуешь фамильяра в знак клятвы…"
    testcase d_0051:
        description "chapters/4/script-ch4_1.rpy:293 П-поцелуй!?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "П-поцелуй!?" timeout 60.0
        assert "П-поцелуй!?"
    testcase d_0052:
        description "chapters/4/script-ch4_1.rpy:298 З-заткнись, Гиш!! Вот зачем ты напомнил мне про этот дурацкий поцелуй!!"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "З-заткнись, Гиш!! Вот зачем ты напомнил мне про этот дурацкий поцелуй!!" timeout 60.0
        assert "З-заткнись, Гиш!! Вот зачем ты напомнил мне про этот дурацкий поцелуй!!"
    testcase d_0053:
        description "chapters/4/script-ch4_1.rpy:304 Это ещё почему «дурацкий»!?"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Это ещё почему «дурацкий»!?" timeout 60.0
        assert "Это ещё почему «дурацкий»!?"
    testcase d_0054:
        description "chapters/4/script-ch4_1.rpy:307 Что слышал!!"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Что слышал!!" timeout 60.0
        assert "Что слышал!!"
    testcase d_0055:
        description "chapters/4/script-ch4_1.rpy:313 Я-я никого не целовала! А… Так вы с Хирагой-куном… К-как?!"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Я-я никого не целовала! А… Так вы с Хирагой-куном… К-как?!" timeout 60.0
        assert "Я-я никого не целовала! А… Так вы с Хирагой-куном… К-как?!"
    testcase d_0056:
        description "chapters/4/script-ch4_1.rpy:320 А, нет, это, ну…"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "А, нет, это, ну…" timeout 60.0
        assert "А, нет, это, ну…"
    testcase d_0057:
        description "chapters/4/script-ch4_1.rpy:339 Т-так уж вышло. Мне сказали, без этого обряд не провести."
        $ qa_reset_state()
        run Jump("ch4_1_220")
        advance until "Т-так уж вышло. Мне сказали, без этого обряд не провести." timeout 60.0
        assert "Т-так уж вышло. Мне сказали, без этого обряд не провести."
    testcase d_0058:
        description "chapters/4/script-ch4_1.rpy:346 В-верно. Я поцеловала тебя только потому, чт"
        $ qa_reset_state()
        run Jump("ch4_1_220")
        advance until "В-верно. Я поцеловала тебя только потому, что ритуал этого требовал. Ничего больше." timeout 60.0
        assert "В-верно. Я поцеловала тебя только потому, что ритуал этого требовал. Ничего больше."
    testcase d_0059:
        description "chapters/4/script-ch4_1.rpy:360 Вообще-то Луиза сама попросила…"
        $ qa_reset_state()
        run Jump("ch4_1_221")
        advance until "Вообще-то Луиза сама попросила…" timeout 60.0
        assert "Вообще-то Луиза сама попросила…"
    testcase d_0060:
        description "chapters/4/script-ch4_1.rpy:366 Д-дурак. Ну конечно, это ради обряда! Больше ничего."
        $ qa_reset_state()
        run Jump("ch4_1_221")
        advance until "Д-дурак. Ну конечно, это ради обряда! Больше ничего." timeout 60.0
        assert "Д-дурак. Ну конечно, это ради обряда! Больше ничего."
    testcase d_0061:
        description "chapters/4/script-ch4_1.rpy:372 Да кому в голову придёт лезть с поцелуями к невесть откуда взявшемуся простолюдину?"
        $ qa_reset_state()
        run Jump("ch4_1_221")
        advance until "Да кому в голову придёт лезть с поцелуями к невесть откуда взявшемуся простолюдину?" timeout 60.0
        assert "Да кому в голову придёт лезть с поцелуями к невесть откуда взявшемуся простолюдину?"
    testcase d_0062:
        description "chapters/4/script-ch4_1.rpy:383 В-вообще-то я сам к ней…"
        $ qa_reset_state()
        run Jump("ch4_1_222")
        advance until "В-вообще-то я сам к ней…" timeout 60.0
        assert "В-вообще-то я сам к ней…"
    testcase d_0063:
        description "chapters/4/script-ch4_1.rpy:387 Что-о!"
        $ qa_reset_state()
        run Jump("ch4_1_222")
        advance until "Что-о!" timeout 60.0
        assert "Что-о!"
    testcase d_0064:
        description "chapters/4/script-ch4_1.rpy:396 Д-дурак, ты что такое говоришь!? Ну конечно, это ради обряда! Больше ничего."
        $ qa_reset_state()
        run Jump("ch4_1_222")
        advance until "Д-дурак, ты что такое говоришь!? Ну конечно, это ради обряда! Больше ничего." timeout 60.0
        assert "Д-дурак, ты что такое говоришь!? Ну конечно, это ради обряда! Больше ничего."
    testcase d_0065:
        description "chapters/4/script-ch4_1.rpy:412 Т-так вот оно что…"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Т-так вот оно что…" timeout 60.0
        assert "Т-так вот оно что…"
    testcase d_0066:
        description "chapters/4/script-ch4_1.rpy:417 Именно. Поцелуй был частью священного обряда. Успокойтесь, Харуна."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Именно. Поцелуй был частью священного обряда. Успокойтесь, Харуна." timeout 60.0
        assert "Именно. Поцелуй был частью священного обряда. Успокойтесь, Харуна."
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
        description "chapters/4/script-ch4_1.rpy:429 Не стоит ли нам проверить, есть ли у Харуны такой знак?"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Не стоит ли нам проверить, есть ли у Харуны такой знак?" timeout 60.0
        assert "Не стоит ли нам проверить, есть ли у Харуны такой знак?"
    testcase d_0070:
        description "chapters/4/script-ch4_1.rpy:435 …Вы правы."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "…Вы правы." timeout 60.0
        assert "…Вы правы."
    testcase d_0071:
        description "chapters/4/script-ch4_1.rpy:444 Её призвали из другого мира как фамильяра или она попала к нам случайно?"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Её призвали из другого мира как фамильяра или она попала к нам случайно?" timeout 60.0
        assert "Её призвали из другого мира как фамильяра или она попала к нам случайно?"
    testcase d_0072:
        description "chapters/4/script-ch4_1.rpy:447 Это две совершенно разные вещи. Вот что нам нужно выяснить в первую очередь."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Это две совершенно разные вещи. Вот что нам нужно выяснить в первую очередь." timeout 60.0
        assert "Это две совершенно разные вещи. Вот что нам нужно выяснить в первую очередь."
    testcase d_0073:
        description "chapters/4/script-ch4_1.rpy:453 Искать у меня знак…?"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Искать у меня знак…?" timeout 60.0
        assert "Искать у меня знак…?"
    testcase d_0074:
        description "chapters/4/script-ch4_1.rpy:459 Если никто ещё не искал у неё этот знак, я мог бы осмотреть её сам…"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Если никто ещё не искал у неё этот знак, я мог бы осмотреть её сам…" timeout 60.0
        assert "Если никто ещё не искал у неё этот знак, я мог бы осмотреть её сам…"
    testcase d_0075:
        description "chapters/4/script-ch4_1.rpy:466 Кхм."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Кхм." timeout 60.0
        assert "Кхм."
    testcase d_0076:
        description "chapters/4/script-ch4_1.rpy:471 Да шучу я, шучу. Поручим это одной из преподавательниц."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Да шучу я, шучу. Поручим это одной из преподавательниц." timeout 60.0
        assert "Да шучу я, шучу. Поручим это одной из преподавательниц."
    testcase d_0077:
        description "chapters/4/script-ch4_1.rpy:477 Позвольте, Старый Осман. Когда я ухаживала за Таканаги Харуной…"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Позвольте, Старый Осман. Когда я ухаживала за Таканаги Харуной…" timeout 60.0
        assert "Позвольте, Старый Осман. Когда я ухаживала за Таканаги Харуной…"
    testcase d_0078:
        description "chapters/4/script-ch4_1.rpy:483 Я её осмотрела, но никакого знака не нашла."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Я её осмотрела, но никакого знака не нашла." timeout 60.0
        assert "Я её осмотрела, но никакого знака не нашла."
    testcase d_0079:
        description "chapters/4/script-ch4_1.rpy:489 Понятно, мадемуазель Монморанси. Вы в этом уверены?"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Понятно, мадемуазель Монморанси. Вы в этом уверены?" timeout 60.0
        assert "Понятно, мадемуазель Монморанси. Вы в этом уверены?"
    testcase d_0080:
        description "chapters/4/script-ch4_1.rpy:495 …Да, совершенно уверена, профессор Кольбер."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "…Да, совершенно уверена, профессор Кольбер." timeout 60.0
        assert "…Да, совершенно уверена, профессор Кольбер."
    testcase d_0081:
        description "chapters/4/script-ch4_1.rpy:502 Хм, вот как."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "Хм, вот как." timeout 60.0
        assert "Хм, вот как."
    testcase d_0082:
        description "chapters/4/script-ch4_1.rpy:504 …Хм. Что ж, поверим мадемуазель Монморанси на слово."
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "…Хм. Что ж, поверим мадемуазель Монморанси на слово." timeout 60.0
        assert "…Хм. Что ж, поверим мадемуазель Монморанси на слово."
    testcase d_0083:
        description "chapters/4/script-ch4_1.rpy:517 ………………"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "………………" timeout 60.0
        assert "………………"
    testcase d_0084:
        description "chapters/4/script-ch4_1.rpy:526 На этом всё. Впредь помните о своём положении и ведите себя так, как подобает дворянам."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "На этом всё. Впредь помните о своём положении и ведите себя так, как подобает дворянам." timeout 60.0
        assert "На этом всё. Впредь помните о своём положении и ведите себя так, как подобает дворянам."
    testcase d_0085:
        description "chapters/4/script-ch4_1.rpy:529 В особенности это касается вас, мадемуазель Вальер, и вас, фройляйн Цербст. Обеим впредь следует быть осмотрительнее."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "В особенности это касается вас, мадемуазель Вальер, и вас, фройляйн Цербст. Обеим впредь следует быть осмотрительнее." timeout 60.0
        assert "В особенности это касается вас, мадемуазель Вальер, и вас, фройляйн Цербст. Обеим впредь следует быть осмотрительнее."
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
        description "chapters/4/script-ch4_1.rpy:547 Что касается вас, Харуна, то в академии ещё обсудят, как быть дальше. Пока прошу вас ничего не предпринимать без разрешения."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Что касается вас, Харуна, то в академии ещё обсудят, как быть дальше. Пока прошу вас ничего не предпринимать без разрешения." timeout 60.0
        assert "Что касается вас, Харуна, то в академии ещё обсудят, как быть дальше. Пока прошу вас ничего не предпринимать без разрешения."
    testcase d_0089:
        description "chapters/4/script-ch4_1.rpy:553 Хорошо… Простите."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Хорошо… Простите." timeout 60.0
        assert "Хорошо… Простите."
    testcase d_0090:
        description "chapters/4/script-ch4_1.rpy:559 Хо-хо-хо! Ну что вы так перепугались? Мы вас в обиду не дадим. Можете не волноваться."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Хо-хо-хо! Ну что вы так перепугались? Мы вас в обиду не дадим. Можете не волноваться." timeout 60.0
        assert "Хо-хо-хо! Ну что вы так перепугались? Мы вас в обиду не дадим. Можете не волноваться."
    testcase d_0091:
        description "chapters/4/script-ch4_1.rpy:565 Спасибо, господин ректор."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Спасибо, господин ректор." timeout 60.0
        assert "Спасибо, господин ректор."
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
        description "chapters/4/script-ch4_1.rpy:589 Ага, спасибо, Хирага-кун!"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Ага, спасибо, Хирага-кун!" timeout 60.0
        assert "Ага, спасибо, Хирага-кун!"
    testcase d_0096:
        description "chapters/4/script-ch4_1.rpy:595 А-а мне спасибо не скажешь!?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "А-а мне спасибо не скажешь!?" timeout 60.0
        assert "А-а мне спасибо не скажешь!?"
    testcase d_0097:
        description "chapters/4/script-ch4_1.rpy:601 Луиза-сан, и вам спасибо. Надеюсь, я и дальше могу на вас рассчитывать."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Луиза-сан, и вам спасибо. Надеюсь, я и дальше могу на вас рассчитывать." timeout 60.0
        assert "Луиза-сан, и вам спасибо. Надеюсь, я и дальше могу на вас рассчитывать."
    testcase d_0098:
        description "chapters/4/script-ch4_1.rpy:607 К-конечно, Харуна."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "К-конечно, Харуна." timeout 60.0
        assert "К-конечно, Харуна."
    testcase d_0099:
        description "chapters/4/script-ch4_1.rpy:613 Ну что, теперь можно немного расслабиться?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Ну что, теперь можно немного расслабиться?" timeout 60.0
        assert "Ну что, теперь можно немного расслабиться?"
    testcase d_0100:
        description "chapters/4/script-ch4_1.rpy:616 …"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0101:
        description "chapters/4/script-ch4_1.rpy:622 Все свободны… Хотел бы я так сказать, но…"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Все свободны… Хотел бы я так сказать, но…" timeout 60.0
        assert "Все свободны… Хотел бы я так сказать, но…"
    testcase d_0102:
        description "chapters/4/script-ch4_1.rpy:625 Мадемуазель Вальер, Сайто, Харуна. Не могли бы вы трое задержаться?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Мадемуазель Вальер, Сайто, Харуна. Не могли бы вы трое задержаться?" timeout 60.0
        assert "Мадемуазель Вальер, Сайто, Харуна. Не могли бы вы трое задержаться?"
    testcase d_0103:
        description "chapters/4/script-ch4_1.rpy:631 Все трое…?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Все трое…?" timeout 60.0
        assert "Все трое…?"
    testcase d_0104:
        description "chapters/4/script-ch4_1.rpy:634 Будьте добры."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Будьте добры." timeout 60.0
        assert "Будьте добры."
    testcase d_0105:
        description "chapters/4/script-ch4_1.rpy:640 Ну, тогда я пойду."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Ну, тогда я пойду." timeout 60.0
        assert "Ну, тогда я пойду."
    testcase d_0106:
        description "chapters/4/script-ch4_1.rpy:646 Разрешите откланяться."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Разрешите откланяться." timeout 60.0
        assert "Разрешите откланяться."
    testcase d_0107:
        description "chapters/4/script-ch4_1.rpy:652 Пока."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Пока." timeout 60.0
        assert "Пока."
    testcase d_0108:
        description "chapters/4/script-ch4_1.rpy:658 Профессор Кольбер, закройте дверь, будьте добры."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Профессор Кольбер, закройте дверь, будьте добры." timeout 60.0
        assert "Профессор Кольбер, закройте дверь, будьте добры."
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
        description "chapters/4/script-ch4_1.rpy:681 Её Величество вызывает нас с Сайто?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Её Величество вызывает нас с Сайто?" timeout 60.0
        assert "Её Величество вызывает нас с Сайто?"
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
        description "chapters/4/script-ch4_1.rpy:697 Неужели… Неужели о Харуне уже знают во дворце?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Неужели… Неужели о Харуне уже знают во дворце?" timeout 60.0
        assert "Неужели… Неужели о Харуне уже знают во дворце?"
    testcase d_0116:
        description "chapters/4/script-ch4_1.rpy:702 Кто знает? Мне тоже не сообщили подробностей."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Кто знает? Мне тоже не сообщили подробностей." timeout 60.0
        assert "Кто знает? Мне тоже не сообщили подробностей."
    testcase d_0117:
        description "chapters/4/script-ch4_1.rpy:705 Но я решил воспользоваться случаем и уже сообщил Её Величеству о нашей гостье из другого мира."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Но я решил воспользоваться случаем и уже сообщил Её Величеству о нашей гостье из другого мира." timeout 60.0
        assert "Но я решил воспользоваться случаем и уже сообщил Её Величеству о нашей гостье из другого мира."
    testcase d_0118:
        description "chapters/4/script-ch4_1.rpy:708 Простите, что даю вам ещё одно поручение, но не могли бы вы заодно попросить Её Величество принять и Харуну?"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Простите, что даю вам ещё одно поручение, но не могли бы вы заодно попросить Её Величество принять и Харуну?" timeout 60.0
        assert "Простите, что даю вам ещё одно поручение, но не могли бы вы заодно попросить Её Величество принять и Харуну?"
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
        description "chapters/4/script-ch4_1.rpy:726 Чем раньше вы выедете, тем лучше. У ворот академии вас уже ждёт карета. Отправляйтесь, как только соберётесь."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Чем раньше вы выедете, тем лучше. У ворот академии вас уже ждёт карета. Отправляйтесь, как только соберётесь." timeout 60.0
        assert "Чем раньше вы выедете, тем лучше. У ворот академии вас уже ждёт карета. Отправляйтесь, как только соберётесь."
    testcase d_0122:
        description "chapters/4/script-ch4_1.rpy:727 Да, поняла."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Да, поняла." timeout 60.0
        assert "Да, поняла."
    testcase d_0123:
        description "chapters/4/script-ch4_1.rpy:735 Мадемуазель Вальер, смотрите, не оплошайте перед Её Величеством."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Мадемуазель Вальер, смотрите, не оплошайте перед Её Величеством." timeout 60.0
        assert "Мадемуазель Вальер, смотрите, не оплошайте перед Её Величеством."
    testcase d_0124:
        description "chapters/4/script-ch4_1.rpy:738 Да, профессор Кольбер. Я всё понимаю."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "Да, профессор Кольбер. Я всё понимаю." timeout 60.0
        assert "Да, профессор Кольбер. Я всё понимаю."
    testcase d_0125:
        description "chapters/4/script-ch4_1.rpy:741 С вашего позволения, я пойду к себе собираться в дорогу."
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "С вашего позволения, я пойду к себе собираться в дорогу." timeout 60.0
        assert "С вашего позволения, я пойду к себе собираться в дорогу."
    testcase d_0126:
        description "chapters/4/script-ch4_2.rpy:28 Что-то мне не по себе. С чего бы ей вдруг вызывать меня к себе? Что могло случиться?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Что-то мне не по себе. С чего бы ей вдруг вызывать меня к себе? Что могло случиться?" timeout 60.0
        assert "Что-то мне не по себе. С чего бы ей вдруг вызывать меня к себе? Что могло случиться?"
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
        description "chapters/4/script-ch4_2.rpy:46 А… скажите, пожалуйста, о чём вы там говорили?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "А… скажите, пожалуйста, о чём вы там говорили?" timeout 60.0
        assert "А… скажите, пожалуйста, о чём вы там говорили?"
    testcase d_0130:
        description "chapters/4/script-ch4_2.rpy:52 Слушай, Луиза, можно рассказать Сиесте, о чём мы говорили?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Слушай, Луиза, можно рассказать Сиесте, о чём мы говорили?" timeout 60.0
        assert "Слушай, Луиза, можно рассказать Сиесте, о чём мы говорили?"
    testcase d_0131:
        description "chapters/4/script-ch4_2.rpy:55 Почему бы и нет? Она всё равно скоро узнает."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Почему бы и нет? Она всё равно скоро узнает." timeout 60.0
        assert "Почему бы и нет? Она всё равно скоро узнает."
    testcase d_0132:
        description "chapters/4/script-ch4_2.rpy:61 Понимаешь, Её Высочество вызвала нас с Луизой, так что мы едем в Тристанию."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Понимаешь, Её Высочество вызвала нас с Луизой, так что мы едем в Тристанию." timeout 60.0
        assert "Понимаешь, Её Высочество вызвала нас с Луизой, так что мы едем в Тристанию."
    testcase d_0133:
        description "chapters/4/script-ch4_2.rpy:67 Что, вас вызвала сама королева?!"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Что, вас вызвала сама королева?!" timeout 60.0
        assert "Что, вас вызвала сама королева?!"
    testcase d_0134:
        description "chapters/4/script-ch4_2.rpy:73 Т-ты потише! Пусть это останется между нами, ладно?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Т-ты потише! Пусть это останется между нами, ладно?" timeout 60.0
        assert "Т-ты потише! Пусть это останется между нами, ладно?"
    testcase d_0135:
        description "chapters/4/script-ch4_2.rpy:79 Да, поняла."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Да, поняла." timeout 60.0
        assert "Да, поняла."
    testcase d_0136:
        description "chapters/4/script-ch4_2.rpy:85 А ректор попросил нас заодно представить Харуну Её Высочеству, так что она тоже едет."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "А ректор попросил нас заодно представить Харуну Её Высочеству, так что она тоже едет." timeout 60.0
        assert "А ректор попросил нас заодно представить Харуну Её Высочеству, так что она тоже едет."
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
        description "chapters/4/script-ch4_2.rpy:115 Да. В детстве мне довелось играть с Её Высочеством."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Да. В детстве мне довелось играть с Её Высочеством." timeout 60.0
        assert "Да. В детстве мне довелось играть с Её Высочеством."
    testcase d_0142:
        description "chapters/4/script-ch4_2.rpy:121 Значит, вы с Её Высочеством — подруги детств"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Значит, вы с Её Высочеством — подруги детства, да?" timeout 60.0
        assert "Значит, вы с Её Высочеством — подруги детства, да?"
    testcase d_0143:
        description "chapters/4/script-ch4_2.rpy:127 Ну, можно и так сказать. Но ты об этом особо не распространяйся, ладно?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Ну, можно и так сказать. Но ты об этом особо не распространяйся, ладно?" timeout 60.0
        assert "Ну, можно и так сказать. Но ты об этом особо не распространяйся, ладно?"
    testcase d_0144:
        description "chapters/4/script-ch4_2.rpy:130 Её Высочество теперь королева. На её плечах целая страна."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Её Высочество теперь королева. На её плечах целая страна." timeout 60.0
        assert "Её Высочество теперь королева. На её плечах целая страна."
    testcase d_0145:
        description "chapters/4/script-ch4_2.rpy:136 Ни дворянам, ни простолюдинам не позволено обращаться с ней так запросто."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Ни дворянам, ни простолюдинам не позволено обращаться с ней так запросто." timeout 60.0
        assert "Ни дворянам, ни простолюдинам не позволено обращаться с ней так запросто."
    testcase d_0146:
        description "chapters/4/script-ch4_2.rpy:142 Вот только зачем она нас вызвала?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Вот только зачем она нас вызвала?" timeout 60.0
        assert "Вот только зачем она нас вызвала?"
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
        description "chapters/4/script-ch4_2.rpy:157 Хм, пока не знаю. Похоже, благодаря ректору всё обойдётся без лишнего шума…"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Хм, пока не знаю. Похоже, благодаря ректору всё обойдётся без лишнего шума…" timeout 60.0
        assert "Хм, пока не знаю. Похоже, благодаря ректору всё обойдётся без лишнего шума…"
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
        description "chapters/4/script-ch4_2.rpy:172 О, узнаю напарника! Ну ты и крут."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "О, узнаю напарника! Ну ты и крут." timeout 60.0
        assert "О, узнаю напарника! Ну ты и крут."
    testcase d_0153:
        description "chapters/4/script-ch4_2.rpy:178 Э-эй! Только не вздумай устроить во дворце драку."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Э-эй! Только не вздумай устроить во дворце драку." timeout 60.0
        assert "Э-эй! Только не вздумай устроить во дворце драку."
    testcase d_0154:
        description "chapters/4/script-ch4_2.rpy:184 Да не волнуйся ты. Я же сказал «если что»!"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Да не волнуйся ты. Я же сказал «если что»!" timeout 60.0
        assert "Да не волнуйся ты. Я же сказал «если что»!"
    testcase d_0155:
        description "chapters/4/script-ch4_2.rpy:190 Ну и ну…"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Ну и ну…" timeout 60.0
        assert "Ну и ну…"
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
        description "chapters/4/script-ch4_2.rpy:205 А как же я?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "А как же я?" timeout 60.0
        assert "А как же я?"
    testcase d_0159:
        description "chapters/4/script-ch4_2.rpy:211 Ах да. Сиеста, присмотри за комнатой, пока нас не будет."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Ах да. Сиеста, присмотри за комнатой, пока нас не будет." timeout 60.0
        assert "Ах да. Сиеста, присмотри за комнатой, пока нас не будет."
    testcase d_0160:
        description "chapters/4/script-ch4_2.rpy:217 Как?! А мне с вами нельзя?"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Как?! А мне с вами нельзя?" timeout 60.0
        assert "Как?! А мне с вами нельзя?"
    testcase d_0161:
        description "chapters/4/script-ch4_2.rpy:223 Нельзя. Её Величество вызвала нас с Сайто. Харуна едет по просьбе ректора."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Нельзя. Её Величество вызвала нас с Сайто. Харуна едет по просьбе ректора." timeout 60.0
        assert "Нельзя. Её Величество вызвала нас с Сайто. Харуна едет по просьбе ректора."
    testcase d_0162:
        description "chapters/4/script-ch4_2.rpy:226 А у тебя ведь там дел нет, Сиеста? Мы не можем просто так брать с собой кого угодно."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "А у тебя ведь там дел нет, Сиеста? Мы не можем просто так брать с собой кого угодно." timeout 60.0
        assert "А у тебя ведь там дел нет, Сиеста? Мы не можем просто так брать с собой кого угодно."
    testcase d_0163:
        description "chapters/4/script-ch4_2.rpy:232 Но как же…"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Но как же…" timeout 60.0
        assert "Но как же…"
    testcase d_0164:
        description "chapters/4/script-ch4_2.rpy:238 Может, хоть Сиесту возьмём с собой? Ну, чтоб"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Может, хоть Сиесту возьмём с собой? Ну, чтобы она нам помогала…" timeout 60.0
        assert "Может, хоть Сиесту возьмём с собой? Ну, чтобы она нам помогала…"
    testcase d_0165:
        description "chapters/4/script-ch4_2.rpy:241 Не-ет."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Не-ет." timeout 60.0
        assert "Не-ет."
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
        description "chapters/4/script-ch4_2.rpy:259 Что ж, мне пора вернуться к работе. Прошу ме"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Что ж, мне пора вернуться к работе. Прошу меня извинить." timeout 60.0
        assert "Что ж, мне пора вернуться к работе. Прошу меня извинить."
    testcase d_0169:
        description "chapters/4/script-ch4_2.rpy:265 Ладно, пока расходимся. Встречаемся у кареты."
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "Ладно, пока расходимся. Встречаемся у кареты." timeout 60.0
        assert "Ладно, пока расходимся. Встречаемся у кареты."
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
        description "chapters/4/script-ch4_2.rpy:334 Эй, что за беспорядок? Весь пол завален одеждой!"
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "Эй, что за беспорядок? Весь пол завален одеждой!" timeout 60.0
        assert "Эй, что за беспорядок? Весь пол завален одеждой!"
    testcase d_0174:
        description "chapters/4/script-ch4_2.rpy:340 Сайто! Хватит стоять и глазеть, лучше помоги!"
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "Сайто! Хватит стоять и глазеть, лучше помоги!" timeout 60.0
        assert "Сайто! Хватит стоять и глазеть, лучше помоги!"
    testcase d_0175:
        description "chapters/4/script-ch4_2.rpy:349 Луиза, ты чем всё это время занималась? Я уже давно собрался."
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "Луиза, ты чем всё это время занималась? Я уже давно собрался." timeout 60.0
        assert "Луиза, ты чем всё это время занималась? Я уже давно собрался."
    testcase d_0176:
        description "chapters/4/script-ch4_2.rpy:355 Девушке перед отъездом столько всего надо приготовить."
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "Девушке перед отъездом столько всего надо приготовить." timeout 60.0
        assert "Девушке перед отъездом столько всего надо приготовить."
    testcase d_0177:
        description "chapters/4/script-ch4_2.rpy:361 К тому же в последнее время за меня всё делал ты, вот я и не знаю, где что лежит…"
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "К тому же в последнее время за меня всё делал ты, вот я и не знаю, где что лежит…" timeout 60.0
        assert "К тому же в последнее время за меня всё делал ты, вот я и не знаю, где что лежит…"
    testcase d_0178:
        description "chapters/4/script-ch4_2.rpy:363 Вот что бывает, когда всё сваливаешь на меня."
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "Вот что бывает, когда всё сваливаешь на меня." timeout 60.0
        assert "Вот что бывает, когда всё сваливаешь на меня."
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
        description "chapters/4/script-ch4_2.rpy:401 А то ты так никогда не соберёшься."
        $ qa_reset_state()
        run Jump("ch4_2_l_1343")
        advance until "А то ты так никогда не соберёшься." timeout 60.0
        assert "А то ты так никогда не соберёшься."
    testcase d_0182:
        description "chapters/4/script-ch4_2.rpy:407 Не порть мне настроение! Молча помогай!"
        $ qa_reset_state()
        run Jump("ch4_2_l_1343")
        advance until "Не порть мне настроение! Молча помогай!" timeout 60.0
        assert "Не порть мне настроение! Молча помогай!"
    testcase d_0183:
        description "chapters/4/script-ch4_2.rpy:414 Что-о? Ещё и помогать тебе придётся?"
        $ qa_reset_state()
        run Jump("ch4_2_l_1344")
        advance until "Что-о? Ещё и помогать тебе придётся?" timeout 60.0
        assert "Что-о? Ещё и помогать тебе придётся?"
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
        description "chapters/4/script-ch4_2.rpy:437 Условие? Ну, говори, послушаем."
        $ qa_reset_state()
        run Jump("ch4_2_l_1345")
        advance until "Условие? Ну, говори, послушаем." timeout 60.0
        assert "Условие? Ну, говори, послушаем."
    testcase d_0187:
        description "chapters/4/script-ch4_2.rpy:443 Хочу, чтобы к ужину добавили одно блюдо… вот"
        $ qa_reset_state()
        run Jump("ch4_2_l_1345")
        advance until "Может, дашь мне за ужином ещё одно блюдо?.. Ну как, можно?" timeout 60.0
        assert "Может, дашь мне за ужином ещё одно блюдо?.. Ну как, можно?"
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
        description "chapters/4/script-ch4_2.rpy:470 Сменная одежда…"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Сменная одежда…" timeout 60.0
        assert "Сменная одежда…"
    testcase d_0191:
        description "chapters/4/script-ch4_2.rpy:473 Понятно. Раз ты никогда не убираешь, не знае"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "А, понятно. Сама-то ты никогда не убираешься, вот и не знаешь, где что лежит." timeout 60.0
        assert "А, понятно. Сама-то ты никогда не убираешься, вот и не знаешь, где что лежит."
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
        advance until "…Н-ну… Думаю, на два-три дня, не больше… Этого, наверное, хватит…" timeout 60.0
        assert "…Н-ну… Думаю, на два-три дня, не больше… Этого, наверное, хватит…"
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
        description "chapters/4/script-ch4_2.rpy:509 У тебя что, жар? Ты вся красная!"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "У тебя что, жар? Ты вся красная!" timeout 60.0
        assert "У тебя что, жар? Ты вся красная!"
    testcase d_0198:
        description "chapters/4/script-ch4_2.rpy:515 Да замолчи ты! У-укладывай уже, да побыстрее!"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Да замолчи ты! У-укладывай уже, да побыстрее!" timeout 60.0
        assert "Да замолчи ты! У-укладывай уже, да побыстрее!"
    testcase d_0199:
        description "chapters/4/script-ch4_2.rpy:521 Да я и сам знаю. Всё аккуратно уложу."
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Да я и сам знаю. Всё аккуратно уложу." timeout 60.0
        assert "Да я и сам знаю. Всё аккуратно уложу."
    testcase d_0200:
        description "chapters/4/script-ch4_2.rpy:527 Хотя, странно говорить это парню, в последне"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Может, парню и странно таким хвастаться, но я в последнее время здорово наловчился складывать одежду." timeout 60.0
        assert "Может, парню и странно таким хвастаться, но я в последнее время здорово наловчился складывать одежду."
    testcase d_0201:
        description "chapters/4/script-ch4_2.rpy:530 Смотри, Луиза. Вот так складываю, вот так ра"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Смотри, Луиза! Как аккуратно всё сложено, как ровно лежит!" timeout 60.0
        assert "Смотри, Луиза! Как аккуратно всё сложено, как ровно лежит!"
    testcase d_0202:
        description "chapters/4/script-ch4_2.rpy:536 Даже если бы я сказал, что это сделала девуш"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Скажи я, что это девушка складывала, ты бы поверила, правда?" timeout 60.0
        assert "Скажи я, что это девушка складывала, ты бы поверила, правда?"
    testcase d_0203:
        description "chapters/4/script-ch4_2.rpy:542 А эта белизна ткани. Можно сказать — шедевр "
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "А белизна-то какая! Вот что значит мастерство ручной стирки!" timeout 60.0
        assert "А белизна-то какая! Вот что значит мастерство ручной стирки!"
    testcase d_0204:
        description "chapters/4/script-ch4_2.rpy:548 Хватит уже! Я-я, ах, дальше я сама! Выйди из"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Всё, хватит! Д-дальше я сама! Вон из комнаты! Сейчас же!" timeout 60.0
        assert "Всё, хватит! Д-дальше я сама! Вон из комнаты! Сейчас же!"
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
        advance until "Н-ничем! Говорю же, я передумала. Дальше сама." timeout 60.0
        assert "Н-ничем! Говорю же, я передумала. Дальше сама."
    testcase d_0207:
        description "chapters/4/script-ch4_2.rpy:562 Что же с ней такое творится?"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "Что же с ней такое творится?" timeout 60.0
        assert "Что же с ней такое творится?"
    testcase d_0208:
        description "chapters/4/script-ch4_2.rpy:586 Будьте осторожны в пути, мадемуазель Вальер."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Будьте осторожны в пути, мадемуазель Вальер." timeout 60.0
        assert "Будьте осторожны в пути, мадемуазель Вальер."
    testcase d_0209:
        description "chapters/4/script-ch4_2.rpy:584 Да. Благодарю вас, профессор Кольбер."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Да. Благодарю вас, профессор Кольбер." timeout 60.0
        assert "Да. Благодарю вас, профессор Кольбер."
    testcase d_0210:
        description "chapters/4/script-ch4_2.rpy:598 Берегите себя в дороге. Если что случится, сразу дайте знать."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Берегите себя в дороге. Если что случится, сразу дайте знать." timeout 60.0
        assert "Берегите себя в дороге. Если что случится, сразу дайте знать."
    testcase d_0211:
        description "chapters/4/script-ch4_2.rpy:604 Да. Благодарю вас за то, что предоставили нам такую прекрасную карету."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Да. Благодарю вас за то, что предоставили нам такую прекрасную карету." timeout 60.0
        assert "Да. Благодарю вас за то, что предоставили нам такую прекрасную карету."
    testcase d_0212:
        description "chapters/4/script-ch4_2.rpy:607 Хм, не стоит благодарности."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Хм, не стоит благодарности." timeout 60.0
        assert "Хм, не стоит благодарности."
    testcase d_0213:
        description "chapters/4/script-ch4_2.rpy:605 Ну же, Её Величество наверняка ждёт вас с не"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Ну же, Её Величество наверняка ждёт вас с нетерпением. Поезжайте и будьте осторожны." timeout 60.0
        assert "Ну же, Её Величество наверняка ждёт вас с нетерпением. Поезжайте и будьте осторожны."
    testcase d_0214:
        description "chapters/4/script-ch4_2.rpy:616 Да, тогда мы поехали."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Да, тогда мы поехали." timeout 60.0
        assert "Да, тогда мы поехали."
    testcase d_0215:
        description "chapters/4/script-ch4_2.rpy:622 Сайто, позаботься о них обеих."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Сайто, позаботься о них обеих." timeout 60.0
        assert "Сайто, позаботься о них обеих."
    testcase d_0216:
        description "chapters/4/script-ch4_2.rpy:620 Да, постараюсь."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Да, постараюсь." timeout 60.0
        assert "Да, постараюсь."
    testcase d_0217:
        description "chapters/4/script-ch4_2.rpy:631 Харуна, когда приедете, слушайся мадемуазель Вальер и Сайто."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Харуна, когда приедете, слушайся мадемуазель Вальер и Сайто." timeout 60.0
        assert "Харуна, когда приедете, слушайся мадемуазель Вальер и Сайто."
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
        description "chapters/4/script-ch4_2.rpy:648 Так, в карете две скамьи друг напротив друга, на каждой по два места…"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Так, в карете две скамьи друг напротив друга, на каждой по два места…" timeout 60.0
        assert "Так, в карете две скамьи друг напротив друга, на каждой по два места…"
    testcase d_0221:
        description "chapters/4/script-ch4_2.rpy:653 Луиза и Харуна сели друг напротив друга. И к кому мне теперь подсесть…"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Луиза и Харуна сели друг напротив друга. И к кому мне теперь подсесть…" timeout 60.0
        assert "Луиза и Харуна сели друг напротив друга. И к кому мне теперь подсесть…"
    testcase d_0222:
        description "chapters/4/script-ch4_2.rpy:651 Чего ты встал? Ну же, садись скорее рядом со"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Чего ты встал? Ну же, садись скорее рядом со мной!" timeout 60.0
        assert "Чего ты встал? Ну же, садись скорее рядом со мной!"
    testcase d_0223:
        description "chapters/4/script-ch4_2.rpy:662 Хирага-кун, можешь сесть и рядом со мной. Не хочется, чтобы Луизе-сан было тесно."
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Хирага-кун, можешь сесть и рядом со мной. Не хочется, чтобы Луизе-сан было тесно." timeout 60.0
        assert "Хирага-кун, можешь сесть и рядом со мной. Не хочется, чтобы Луизе-сан было тесно."
    testcase d_0224:
        description "chapters/4/script-ch4_2.rpy:668 Хм, как же быть…"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "Хм, как же быть…" timeout 60.0
        assert "Хм, как же быть…"
    testcase d_0225:
        description "chapters/4/script-ch4_2.rpy:688 Ну, может, тогда сяду рядом с Луизой?"
        $ qa_reset_state()
        run Jump("ch4_2_232")
        advance until "Ну, может, тогда сяду рядом с Луизой?" timeout 60.0
        assert "Ну, может, тогда сяду рядом с Луизой?"
    testcase d_0226:
        description "chapters/4/script-ch4_2.rpy:694 В-вот именно! Ну… вот и хорошо."
        $ qa_reset_state()
        run Jump("ch4_2_232")
        advance until "В-вот именно! Ну… вот и хорошо." timeout 60.0
        assert "В-вот именно! Ну… вот и хорошо."
    testcase d_0227:
        description "chapters/4/script-ch4_2.rpy:696 Мм…"
        $ qa_reset_state()
        run Jump("ch4_2_232")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0228:
        description "chapters/4/script-ch4_2.rpy:712 Ах, Харуна… Ну почему ты так грустно отводишь глаза?"
        $ qa_reset_state()
        run Jump("ch4_2_232")
        advance until "Ах, Харуна… Ну почему ты так грустно отводишь глаза?" timeout 60.0
        assert "Ах, Харуна… Ну почему ты так грустно отводишь глаза?"
    testcase d_0229:
        description "chapters/4/script-ch4_2.rpy:717 Хорошо, тогда сяду рядом с Харуной."
        $ qa_reset_state()
        run Jump("ch4_2_233")
        advance until "Хорошо, тогда сяду рядом с Харуной." timeout 60.0
        assert "Хорошо, тогда сяду рядом с Харуной."
    testcase d_0230:
        description "chapters/4/script-ch4_2.rpy:734 Ч-что!? Ну и ладно… и ладно! Садись куда хочешь, Сайто!"
        $ qa_reset_state()
        run Jump("ch4_2_233")
        advance until "Ч-что!? Ну и ладно… и ладно! Садись куда хочешь, Сайто!" timeout 60.0
        assert "Ч-что!? Ну и ладно… и ладно! Садись куда хочешь, Сайто!"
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
        description "chapters/4/script-ch4_2.rpy:759 К кому бы подсесть… Похоже, куда ни сяду, одну из них обижу."
        $ qa_reset_state()
        run Jump("ch4_2_234")
        advance until "К кому бы подсесть… Похоже, куда ни сяду, одну из них обижу." timeout 60.0
        assert "К кому бы подсесть… Похоже, куда ни сяду, одну из них обижу."
    testcase d_0234:
        description "chapters/4/script-ch4_2.rpy:757 Да решайся уже! Или тебя погрузить вместе с "
        $ qa_reset_state()
        run Jump("ch4_2_234")
        advance until "Да решайся уже! Или тебя погрузить вместе с остальным багажом?" timeout 60.0
        assert "Да решайся уже! Или тебя погрузить вместе с остальным багажом?"
    testcase d_0235:
        description "chapters/4/script-ch4_2.rpy:763 Только не это, прошу."
        $ qa_reset_state()
        run Jump("ch4_2_234")
        advance until "Только не это, прошу." timeout 60.0
        assert "Только не это, прошу."
    testcase d_0236:
        description "chapters/4/script-ch4_2.rpy:785 Разборки."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Разборки." timeout 60.0
        assert "Разборки."
    testcase d_0237:
        description "chapters/4/script-ch4_2.rpy:791 Ну как же так, Дорогой? Собрался уехать втихую и даже нам не сказал?"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Ну как же так, Дорогой? Собрался уехать втихую и даже нам не сказал?" timeout 60.0
        assert "Ну как же так, Дорогой? Собрался уехать втихую и даже нам не сказал?"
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
        description "chapters/4/script-ch4_2.rpy:812 Да не Монмон я, говорю же! Ты ведь нарочно, да?"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Да не Монмон я, говорю же! Ты ведь нарочно, да?" timeout 60.0
        assert "Да не Монмон я, говорю же! Ты ведь нарочно, да?"
    testcase d_0242:
        description "chapters/4/script-ch4_2.rpy:810 Н-нет, прости. Но почему вы все здесь?"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Н-нет, прости. Но почему вы все здесь?" timeout 60.0
        assert "Н-нет, прости. Но почему вы все здесь?"
    testcase d_0243:
        description "chapters/4/script-ch4_2.rpy:824 Проводить вас, конечно. Вот и пришли посмотреть, как вы уезжаете."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Проводить вас, конечно. Вот и пришли посмотреть, как вы уезжаете." timeout 60.0
        assert "Проводить вас, конечно. Вот и пришли посмотреть, как вы уезжаете."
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
        description "chapters/4/script-ch4_2.rpy:872 Табита говорит, что Луизе и Харуне надо сесть вместе, а тебе, Дорогой, — напротив них."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Табита говорит, что Луизе и Харуне надо сесть вместе, а тебе, Дорогой, — напротив них." timeout 60.0
        assert "Табита говорит, что Луизе и Харуне надо сесть вместе, а тебе, Дорогой, — напротив них."
    testcase d_0250:
        description "chapters/4/script-ch4_2.rpy:875 Так никому не обидно."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Так никому не обидно." timeout 60.0
        assert "Так никому не обидно."
    testcase d_0251:
        description "chapters/4/script-ch4_2.rpy:881 А, понял. Спасибо, Табита. А ведь всё так просто!"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "А, понял. Спасибо, Табита. А ведь всё так просто!" timeout 60.0
        assert "А, понял. Спасибо, Табита. А ведь всё так просто!"
    testcase d_0252:
        description "chapters/4/script-ch4_2.rpy:896 Что ж, мы отправляемся. До свидания!"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Что ж, мы отправляемся. До свидания!" timeout 60.0
        assert "Что ж, мы отправляемся. До свидания!"
    testcase d_0253:
        description "chapters/4/script-ch4_2.rpy:902 Уж вы там постарайтесь."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Уж вы там постарайтесь." timeout 60.0
        assert "Уж вы там постарайтесь."
    testcase d_0254:
        description "chapters/4/script-ch4_2.rpy:904 Так мы наконец и выехали из Магической академии."
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "Так мы наконец и выехали из Магической академии." timeout 60.0
        assert "Так мы наконец и выехали из Магической академии."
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
        advance until "Она столько хлопотала о Харуне, а ей вдруг говорят, что она остаётся…" timeout 60.0
        assert "Она столько хлопотала о Харуне, а ей вдруг говорят, что она остаётся…"
    testcase d_0257:
        description "chapters/4/script-ch4_2b.rpy:33 И ведь действительно сидит сгорбившись в кух"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "А ведь и правда сидит на кухне, вся сжалась." timeout 60.0
        assert "А ведь и правда сидит на кухне, вся сжалась."
    testcase d_0258:
        description "chapters/4/script-ch4_2b.rpy:39 Только я остаюсь… Только я остаюсь… Только я"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "Меня одну оставляют… Меня одну оставляют… Меня одну оставляют…" timeout 60.0
        assert "Меня одну оставляют… Меня одну оставляют… Меня одну оставляют…"
    testcase d_0259:
        description "chapters/4/script-ch4_2b.rpy:48 Напарник, у этой девицы совсем тяжёлый случа"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "Похоже, совсем она раскисла, напарник." timeout 60.0
        assert "Похоже, совсем она раскисла, напарник."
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
        advance until "Если задание опасное, я тем более должна ехать! Чтобы вы один рисковали, Сайто-сан… Я этого не вынесу!" timeout 60.0
        assert "Если задание опасное, я тем более должна ехать! Чтобы вы один рисковали, Сайто-сан… Я этого не вынесу!"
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
        advance until "Сиеста, я обязательно привезу тебе гостинец. Может, на этот раз всё-таки останешься?" timeout 60.0
        assert "Сиеста, я обязательно привезу тебе гостинец. Может, на этот раз всё-таки останешься?"
    testcase d_0269:
        description "chapters/4/script-ch4_2b.rpy:122 Гостинец… Не нужен он мне."
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "Гостинец… Не нужен он мне." timeout 60.0
        assert "Гостинец… Не нужен он мне."
    testcase d_0270:
        description "chapters/4/script-ch4_2b.rpy:128 Хм… И гостинцем не утешить…"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "Хм… И гостинцем не утешить…" timeout 60.0
        assert "Хм… И гостинцем не утешить…"
    testcase d_0271:
        description "chapters/4/script-ch4_2b.rpy:134 То… тогда… Сайто-сан, а когда вернётесь, вы "
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "То… тогда… Сайто-сан, а когда вернётесь, вы сходите со мной на свидание?" timeout 60.0
        assert "То… тогда… Сайто-сан, а когда вернётесь, вы сходите со мной на свидание?"
    testcase d_0272:
        description "chapters/4/script-ch4_2b.rpy:144 На с-свидание? П-почему?"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "На с-свидание? П-почему?" timeout 60.0
        assert "На с-свидание? П-почему?"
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
        advance until "Ну что это я! Простите, Сайто-сан. Спасибо, что так за меня переживаете." timeout 60.0
        assert "Ну что это я! Простите, Сайто-сан. Спасибо, что так за меня переживаете."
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
        description "chapters/4/script-ch4_2b.rpy:233 Говорят, ты собрался в Тристанию?"
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "Говорят, ты собрался в Тристанию?" timeout 60.0
        assert "Говорят, ты собрался в Тристанию?"
    testcase d_0284:
        description "chapters/4/script-ch4_2b.rpy:239 Ох. Вообще-то это должно было быть секретом."
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "Что?! Это же секрет! Кто тебе сказал?" timeout 60.0
        assert "Что?! Это же секрет! Кто тебе сказал?"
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
        advance until "Только вот зачем, мне не сказали. Что у тебя там за дела?" timeout 60.0
        assert "Только вот зачем, мне не сказали. Что у тебя там за дела?"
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
        advance until "Ну… об этом я тебе рассказать не могу…" timeout 60.0
        assert "Ну… об этом я тебе рассказать не могу…"
    testcase d_0290:
        description "chapters/4/script-ch4_2b.rpy:287 Ну-у-у, так неинтересно!"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1353")
        advance until "Ну-у-у, так неинтересно!" timeout 60.0
        assert "Ну-у-у, так неинтересно!"
    testcase d_0291:
        description "chapters/4/script-ch4_2b.rpy:293 Интересно тебе или нет… В общем, это секрет."
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1353")
        advance until "Интересно тебе или нет… В общем, это секрет." timeout 60.0
        assert "Интересно тебе или нет… В общем, это секрет."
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
        description "chapters/4/script-ch4_2b.rpy:320 Д-да, правда! Честно-честно!"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1354")
        advance until "Д-да, правда! Честно-честно!" timeout 60.0
        assert "Д-да, правда! Честно-честно!"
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
        advance until "Ладно, Дорогой, вижу, ты уже весь извёлся. Будем считать, что так оно и есть." timeout 60.0
        assert "Ладно, Дорогой, вижу, ты уже весь извёлся. Будем считать, что так оно и есть."
    testcase d_0300:
        description "chapters/4/script-ch4_2b.rpy:368 Но-но. Как подумаю, что мы какое-то время не"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "А всё-таки, Дорогой, как подумаю, что мы с тобой какое-то время не увидимся, уже начинаю скучать." timeout 60.0
        assert "А всё-таки, Дорогой, как подумаю, что мы с тобой какое-то время не увидимся, уже начинаю скучать."
    testcase d_0301:
        description "chapters/4/script-ch4_2b.rpy:374 Ну всё, сейчас я тебя крепко-крепко обниму!"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "Ну всё, сейчас я тебя крепко-крепко обниму!" timeout 60.0
        assert "Ну всё, сейчас я тебя крепко-крепко обниму!"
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
        advance until "А что такого? Обнимаю тебя впрок, пока ты не уехал!" timeout 60.0
        assert "А что такого? Обнимаю тебя впрок, пока ты не уехал!"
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
        advance until "Меня? Это на тебя не похоже… Что-то случилось?" timeout 60.0
        assert "Меня? Это на тебя не похоже… Что-то случилось?"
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
        advance until "Листаю книгу. На картинках какой-то человек, с виду дворянин. Показано всё, что он делает с утра до ночи." timeout 60.0
        assert "Листаю книгу. На картинках какой-то человек, с виду дворянин. Показано всё, что он делает с утра до ночи."
    testcase d_0313:
        description "chapters/4/script-ch4_2b.rpy:430 Там ещё что-то написано, но… что это за книг"
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "Там ещё что-то написано, но… что это за книга?" timeout 60.0
        assert "Там ещё что-то написано, но… что это за книга?"
    testcase d_0314:
        description "chapters/4/script-ch4_2b.rpy:451 Это про то, как живут дворяне?"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1358")
        advance until "Это про то, как живут дворяне?" timeout 60.0
        assert "Это про то, как живут дворяне?"
    testcase d_0315:
        description "chapters/4/script-ch4_2b.rpy:457 Думала, пригодится…"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1358")
        advance until "Думала, пригодится…" timeout 60.0
        assert "Думала, пригодится…"
    testcase d_0316:
        description "chapters/4/script-ch4_2b.rpy:467 М-да… Уметь бы ещё читать на здешнем языке…"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1358")
        advance until "М-да… Уметь бы ещё читать на здешнем языке…" timeout 60.0
        assert "М-да… Уметь бы ещё читать на здешнем языке…"
    testcase d_0317:
        description "chapters/4/script-ch4_2b.rpy:481 Табита, это про обычаи твоей семьи?"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1359")
        advance until "Табита, это про обычаи твоей семьи?" timeout 60.0
        assert "Табита, это про обычаи твоей семьи?"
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
        advance until "Эй, напарник, это ж пособие по дворянскому этикету." timeout 60.0
        assert "Эй, напарник, это ж пособие по дворянскому этикету."
    testcase d_0320:
        description "chapters/4/script-ch4_2b.rpy:517 Может, это какая-нибудь повесть?"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1360")
        advance until "Может, это какая-нибудь повесть?" timeout 60.0
        assert "Может, это какая-нибудь повесть?"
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
        advance until "Эй, напарник, это ж пособие по дворянскому этикету." timeout 60.0
        assert "Эй, напарник, это ж пособие по дворянскому этикету."
    testcase d_0323:
        description "chapters/4/script-ch4_2b.rpy:549 Жалко-то как. Напарник, пора бы тебе уже нау"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "Эх ты, напарник! Давно пора научиться читать." timeout 60.0
        assert "Эх ты, напарник! Давно пора научиться читать."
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
        advance until "У меня от одного слова «этикет» уже коленки дрожат. А всё-таки знать его не помешает." timeout 60.0
        assert "У меня от одного слова «этикет» уже коленки дрожат. А всё-таки знать его не помешает."
    testcase d_0328:
        description "chapters/4/script-ch4_2b.rpy:580 Вот именно. Она специально выбрала книгу, гд"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "Вот именно. Ты лучше девчонке спасибо скажи. Она ведь для тебя специально книжку с картинками подобрала." timeout 60.0
        assert "Вот именно. Ты лучше девчонке спасибо скажи. Она ведь для тебя специально книжку с картинками подобрала."
    testcase d_0329:
        description "chapters/4/script-ch4_2b.rpy:586 Что, специально для меня подобрала?.."
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "Что, специально для меня подобрала?.." timeout 60.0
        assert "Что, специально для меня подобрала?.."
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
        advance until "Погоди, а когда это я говорил Табите, что мне предстоит встреча со знатью?" timeout 60.0
        assert "Погоди, а когда это я говорил Табите, что мне предстоит встреча со знатью?"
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
        advance until "Ну ты и льстец, Хирага-кун! Да это же я, Харуна!" timeout 60.0
        assert "Ну ты и льстец, Хирага-кун! Да это же я, Харуна!"
    testcase d_0336:
        description "chapters/4/script-ch4_2b.rpy:641 А, так это Харуна? Я тебя сразу и не узнал. "
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "А, Харуна! Я тебя сразу и не узнал. Откуда у тебя этот наряд?" timeout 60.0
        assert "А, Харуна! Я тебя сразу и не узнал. Откуда у тебя этот наряд?"
    testcase d_0337:
        description "chapters/4/script-ch4_2b.rpy:647 Луиза-сан сказала, что всё время в одном и т"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "Луиза-сан сказала, что скучно всё время ходить в одном и том же, и одолжила мне свой наряд." timeout 60.0
        assert "Луиза-сан сказала, что скучно всё время ходить в одном и том же, и одолжила мне свой наряд."
    testcase d_0338:
        description "chapters/4/script-ch4_2b.rpy:653 Вот уж от кого не ожидал, так это от Луизы…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "Вот уж от кого не ожидал, так это от Луизы…" timeout 60.0
        assert "Вот уж от кого не ожидал, так это от Луизы…"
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
        description "chapters/4/script-ch4_2b.rpy:685 А тебе очень идёт, правда?"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1363")
        advance until "А тебе очень идёт, правда?" timeout 60.0
        assert "А тебе очень идёт, правда?"
    testcase d_0342:
        description "chapters/4/script-ch4_2b.rpy:691 Ой, правда?"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1363")
        advance until "Ой, правда?" timeout 60.0
        assert "Ой, правда?"
    testcase d_0343:
        description "chapters/4/script-ch4_2b.rpy:701 Я, кажется, уже говорила: в последнее время "
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1363")
        advance until "Я ведь уже говорила, что последнее время только в форме и хожу, помнишь?" timeout 60.0
        assert "Я ведь уже говорила, что последнее время только в форме и хожу, помнишь?"
    testcase d_0344:
        description "chapters/4/script-ch4_2b.rpy:707 В другой одежде и настроение становится радо"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1363")
        advance until "Стоит переодеться во что-нибудь другое, и сразу на душе веселее. Всё-таки от одежды многое зависит." timeout 60.0
        assert "Стоит переодеться во что-нибудь другое, и сразу на душе веселее. Всё-таки от одежды многое зависит."
    testcase d_0345:
        description "chapters/4/script-ch4_2b.rpy:718 Я бы тоже хотел новую одежду. С тех пор как "
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1364")
        advance until "Мне бы тоже обновку. С тех пор как я сюда попал, почти всё время в одном и том же хожу." timeout 60.0
        assert "Мне бы тоже обновку. С тех пор как я сюда попал, почти всё время в одном и том же хожу."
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
        advance until "Да мне уже приятно, что ты об этом подумала. Вот бы Луизе хоть капельку твоей заботливости, Харуна…" timeout 60.0
        assert "Да мне уже приятно, что ты об этом подумала. Вот бы Луизе хоть капельку твоей заботливости, Харуна…"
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
        description "chapters/4/script-ch4_2b.rpy:753 А ведь и правда, наряди кого угодно — и сразу красавица…"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1365")
        advance until "А ведь и правда, наряди кого угодно — и сразу красавица…" timeout 60.0
        assert "А ведь и правда, наряди кого угодно — и сразу красавица…"
    testcase d_0351:
        description "chapters/4/script-ch4_2b.rpy:759 Ну ты и вредный, Хирага-кун!"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1365")
        advance until "Ну ты и вредный, Хирага-кун!" timeout 60.0
        assert "Ну ты и вредный, Хирага-кун!"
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
        advance until "Кстати, ты только не обижайся, а тебе вещи Луизы не маловаты?" timeout 60.0
        assert "Кстати, ты только не обижайся, а тебе вещи Луизы не маловаты?"
    testcase d_0356:
        description "chapters/4/script-ch4_2b.rpy:797 Ой…"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "Ой…" timeout 60.0
        assert "Ой…"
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
        advance until "Сколько же мы уже трясёмся в карете с тех пор, как выехали из Академии?" timeout 60.0
        assert "Сколько же мы уже трясёмся в карете с тех пор, как выехали из Академии?"
    testcase d_0364:
        description "chapters/4/script-ch4_3.rpy:39 Ещё светло. Интересно, к вечеру доберёмся?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Ещё светло. Интересно, к вечеру доберёмся?" timeout 60.0
        assert "Ещё светло. Интересно, к вечеру доберёмся?"
    testcase d_0365:
        description "chapters/4/script-ch4_3.rpy:41 …Соп… соп…"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "…Соп… соп…" timeout 60.0
        assert "…Соп… соп…"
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
        description "chapters/4/script-ch4_3.rpy:49 Немудрено, мы же с самого утра в дороге… Может, и мне вздремнуть?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Немудрено, мы же с самого утра в дороге… Может, и мне вздремнуть?" timeout 60.0
        assert "Немудрено, мы же с самого утра в дороге… Может, и мне вздремнуть?"
    testcase d_0369:
        description "chapters/4/script-ch4_3.rpy:61 Ух… Ну и паршивая же дорога!!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Ух… Ну и паршивая же дорога!!" timeout 60.0
        assert "Ух… Ну и паршивая же дорога!!"
    testcase d_0370:
        description "chapters/4/script-ch4_3.rpy:67 Эй, мешок сейчас на меня свалится… А-а…"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Эй, мешок сейчас на меня свалится… А-а…" timeout 60.0
        assert "Эй, мешок сейчас на меня свалится… А-а…"
    testcase d_0371:
        description "chapters/4/script-ch4_3.rpy:73 Уф… Больно же… Да он целую тонну весит… Что они туда напихали?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Уф… Больно же… Да он целую тонну весит… Что они туда напихали?" timeout 60.0
        assert "Уф… Больно же… Да он целую тонну весит… Что они туда напихали?"
    testcase d_0372:
        description "chapters/4/script-ch4_3.rpy:78 Что с тобой, напарник? И чего ты там так сто"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Что с тобой, напарник? И чего ты там так стонал?" timeout 60.0
        assert "Что с тобой, напарник? И чего ты там так стонал?"
    testcase d_0373:
        description "chapters/4/script-ch4_3.rpy:85 Карету тряхнуло, и этот мешок свалился прямо на меня."
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Карету тряхнуло, и этот мешок свалился прямо на меня." timeout 60.0
        assert "Карету тряхнуло, и этот мешок свалился прямо на меня."
    testcase d_0374:
        description "chapters/4/script-ch4_3.rpy:87 …Ммх…"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "…Ммх…" timeout 60.0
        assert "…Ммх…"
    testcase d_0375:
        description "chapters/4/script-ch4_3.rpy:94 А-а-а! М-мешок заговорил!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "А-а-а! М-мешок заговорил!" timeout 60.0
        assert "А-а-а! М-мешок заговорил!"
    testcase d_0376:
        description "chapters/4/script-ch4_3.rpy:100 Говорящий мешок? Ты ещё не проснулся, напарник?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Говорящий мешок? Ты ещё не проснулся, напарник?" timeout 60.0
        assert "Говорящий мешок? Ты ещё не проснулся, напарник?"
    testcase d_0377:
        description "chapters/4/script-ch4_3.rpy:106 Кто бы говорил… Или у вас тут вообще всё разговаривает?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Кто бы говорил… Или у вас тут вообще всё разговаривает?" timeout 60.0
        assert "Кто бы говорил… Или у вас тут вообще всё разговаривает?"
    testcase d_0378:
        description "chapters/4/script-ch4_3.rpy:113 …Ну что ты расшумелся? Поспать не даёшь."
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "…Ну что ты расшумелся? Поспать не даёшь." timeout 60.0
        assert "…Ну что ты расшумелся? Поспать не даёшь."
    testcase d_0379:
        description "chapters/4/script-ch4_3.rpy:116 На меня мешок свалился. А потом как заговорит! И мягкий какой-то…"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "На меня мешок свалился. А потом как заговорит! И мягкий какой-то…" timeout 60.0
        assert "На меня мешок свалился. А потом как заговорит! И мягкий какой-то…"
    testcase d_0380:
        description "chapters/4/script-ch4_3.rpy:118 Сайто, что ты вообще такое говоришь?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Сайто, что ты вообще такое говоришь?" timeout 60.0
        assert "Сайто, что ты вообще такое говоришь?"
    testcase d_0381:
        description "chapters/4/script-ch4_3.rpy:121 Д-давай лучше откроем и посмотрим, что внутр"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Д-давай лучше откроем и посмотрим, что внутри." timeout 60.0
        assert "Д-давай лучше откроем и посмотрим, что внутри."
    testcase d_0382:
        description "chapters/4/script-ch4_3.rpy:128 А я всё-таки с вами поехала!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "А я всё-таки с вами поехала!" timeout 60.0
        assert "А я всё-таки с вами поехала!"
    testcase d_0383:
        description "chapters/4/script-ch4_3.rpy:145 …Хи-хи."
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "…Хи-хи." timeout 60.0
        assert "…Хи-хи."
    testcase d_0384:
        description "chapters/4/script-ch4_3.rpy:148 С-Сиеста-сан, как вы здесь оказались? Вы же должны были остаться в Академии!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "С-Сиеста-сан, как вы здесь оказались? Вы же должны были остаться в Академии!" timeout 60.0
        assert "С-Сиеста-сан, как вы здесь оказались? Вы же должны были остаться в Академии!"
    testcase d_0385:
        description "chapters/4/script-ch4_3.rpy:154 Сейчас же завяжи мешок!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Сейчас же завяжи мешок!" timeout 60.0
        assert "Сейчас же завяжи мешок!"
    testcase d_0386:
        description "chapters/4/script-ch4_3.rpy:157 Что!?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0387:
        description "chapters/4/script-ch4_3.rpy:159 Да зачем?!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Да зачем?!" timeout 60.0
        assert "Да зачем?!"
    testcase d_0388:
        description "chapters/4/script-ch4_3.rpy:163 Выбросим. Если ей повезёт, её подберут бродячие артисты."
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Выбросим. Если ей повезёт, её подберут бродячие артисты." timeout 60.0
        assert "Выбросим. Если ей повезёт, её подберут бродячие артисты."
    testcase d_0389:
        description "chapters/4/script-ch4_3.rpy:168 …Луиза, ты чего?! Она же и правда затягивает мешок!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "…Луиза, ты чего?! Она же и правда затягивает мешок!" timeout 60.0
        assert "…Луиза, ты чего?! Она же и правда затягивает мешок!"
    testcase d_0390:
        description "chapters/4/script-ch4_3.rpy:176 П-простите, мадемуазель Вальер!! Умоляю, простите… А-а-а-а!?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "П-простите, мадемуазель Вальер!! Умоляю, простите… А-а-а-а!?" timeout 60.0
        assert "П-простите, мадемуазель Вальер!! Умоляю, простите… А-а-а-а!?"
    testcase d_0391:
        description "chapters/4/script-ch4_3.rpy:181 Эй, ты всерьёз!? Успокойся, Луиза!!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Эй, ты всерьёз!? Успокойся, Луиза!!" timeout 60.0
        assert "Эй, ты всерьёз!? Успокойся, Луиза!!"
    testcase d_0392:
        description "chapters/4/script-ch4_3.rpy:188 Я-я вам ещё пригожусь! Я буду очень стараться, только… п-пожалуйста, возьмите меня с собой!!"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Я-я вам ещё пригожусь! Я буду очень стараться, только… п-пожалуйста, возьмите меня с собой!!" timeout 60.0
        assert "Я-я вам ещё пригожусь! Я буду очень стараться, только… п-пожалуйста, возьмите меня с собой!!"
    testcase d_0393:
        description "chapters/4/script-ch4_3.rpy:193 Я же велела Сиесте остаться в Академии! Пост"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Я же велела Сиесте остаться в Академии! Постой… Сайто, это ты её подговорил?!" timeout 60.0
        assert "Я же велела Сиесте остаться в Академии! Постой… Сайто, это ты её подговорил?!"
    testcase d_0394:
        description "chapters/4/script-ch4_3.rpy:199 Н-ну, погоди-ка. Разве я мог такое провернут"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Н-ну, погоди-ка. Разве я мог такое провернуть?" timeout 60.0
        assert "Н-ну, погоди-ка. Разве я мог такое провернуть?"
    testcase d_0395:
        description "chapters/4/script-ch4_3.rpy:207 Простите, мадемуазель Вальер. Сайто-сан ни в чём не виноват. Я сама всё решила."
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Простите, мадемуазель Вальер. Сайто-сан ни в чём не виноват. Я сама всё решила." timeout 60.0
        assert "Простите, мадемуазель Вальер. Сайто-сан ни в чём не виноват. Я сама всё решила."
    testcase d_0396:
        description "chapters/4/script-ch4_3.rpy:212 Сиеста…"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Сиеста…" timeout 60.0
        assert "Сиеста…"
    testcase d_0397:
        description "chapters/4/script-ch4_3.rpy:216 Я так волновалась за Харуну-сан и Сайто-сана, что не удержалась и тайком пробралась в карету, как какая-то безбилетница."
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Я так волновалась за Харуну-сан и Сайто-сана, что не удержалась и тайком пробралась в карету, как какая-то безбилетница." timeout 60.0
        assert "Я так волновалась за Харуну-сан и Сайто-сана, что не удержалась и тайком пробралась в карету, как какая-то безбилетница."
    testcase d_0398:
        description "chapters/4/script-ch4_3.rpy:222 А за меня ты, значит, не волновалась… Ладно, Сайто, что теперь делать будешь?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "А за меня ты, значит, не волновалась… Ладно, Сайто, что теперь делать будешь?" timeout 60.0
        assert "А за меня ты, значит, не волновалась… Ладно, Сайто, что теперь делать будешь?"
    testcase d_0399:
        description "chapters/4/script-ch4_3.rpy:228 А что я могу сделать… Не возвращаться же нам теперь в Академию?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "А что я могу сделать… Не возвращаться же нам теперь в Академию?" timeout 60.0
        assert "А что я могу сделать… Не возвращаться же нам теперь в Академию?"
    testcase d_0400:
        description "chapters/4/script-ch4_3.rpy:234 Да мы же прямо во дворец едем! Не можем же мы взять её с собой просто так?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Да мы же прямо во дворец едем! Не можем же мы взять её с собой просто так?" timeout 60.0
        assert "Да мы же прямо во дворец едем! Не можем же мы взять её с собой просто так?"
    testcase d_0401:
        description "chapters/4/script-ch4_3.rpy:247 Сайто, как ты объяснишь, почему Сиеста с нами?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Сайто, как ты объяснишь, почему Сиеста с нами?" timeout 60.0
        assert "Сайто, как ты объяснишь, почему Сиеста с нами?"
    testcase d_0402:
        description "chapters/4/script-ch4_3.rpy:253 Так, что бы сказать про Сиесту…"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "Так, что бы сказать про Сиесту…" timeout 60.0
        assert "Так, что бы сказать про Сиесту…"
    testcase d_0403:
        description "chapters/4/script-ch4_3.rpy:276 А если сказать, что она моя младшая сестра?"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "А если сказать, что она моя младшая сестра?" timeout 60.0
        assert "А если сказать, что она моя младшая сестра?"
    testcase d_0404:
        description "chapters/4/script-ch4_3.rpy:280 …Что-о!?"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "…Что-о!?" timeout 60.0
        assert "…Что-о!?"
    testcase d_0405:
        description "chapters/4/script-ch4_3.rpy:291 Что!?"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0406:
        description "chapters/4/script-ch4_3.rpy:297 Смотри, у Сиесты и волосы чёрные, и глаза. Сойдёт ведь за мою младшую сестру, как думаешь?"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Смотри, у Сиесты и волосы чёрные, и глаза. Сойдёт ведь за мою младшую сестру, как думаешь?" timeout 60.0
        assert "Смотри, у Сиесты и волосы чёрные, и глаза. Сойдёт ведь за мою младшую сестру, как думаешь?"
    testcase d_0407:
        description "chapters/4/script-ch4_3.rpy:300 Э-э… А как мне вас называть? «Братик»? Или «дорогой братец»?"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Э-э… А как мне вас называть? «Братик»? Или «дорогой братец»?" timeout 60.0
        assert "Э-э… А как мне вас называть? «Братик»? Или «дорогой братец»?"
    testcase d_0408:
        description "chapters/4/script-ch4_3.rpy:304 Ах, что же выбрать? Никак не могу решиться…"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Ах, что же выбрать? Никак не могу решиться…" timeout 60.0
        assert "Ах, что же выбрать? Никак не могу решиться…"
    testcase d_0409:
        description "chapters/4/script-ch4_3.rpy:313 Да не надо ничего выбирать! Есть у тебя идеи получше?"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Да не надо ничего выбирать! Есть у тебя идеи получше?" timeout 60.0
        assert "Да не надо ничего выбирать! Есть у тебя идеи получше?"
    testcase d_0410:
        description "chapters/4/script-ch4_3.rpy:321 Тогда, может, скажем, что она служанка Луизы?"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Тогда, может, скажем, что она служанка Луизы?" timeout 60.0
        assert "Тогда, может, скажем, что она служанка Луизы?"
    testcase d_0411:
        description "chapters/4/script-ch4_3.rpy:325 Н-ну, это вполне разумно. Так и скажем, ладн"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "Н-ну, это вполне разумно. Так и скажем, ладно?" timeout 60.0
        assert "Н-ну, это вполне разумно. Так и скажем, ладно?"
    testcase d_0412:
        description "chapters/4/script-ch4_3.rpy:343 Может, скажем, что она служанка Луизы?"
        $ qa_reset_state()
        run Jump("ch4_3_238")
        advance until "Может, скажем, что она служанка Луизы?" timeout 60.0
        assert "Может, скажем, что она служанка Луизы?"
    testcase d_0413:
        description "chapters/4/script-ch4_3.rpy:356 Да! Я заменю Сайто-сана и буду во всём вам прислуживать!"
        $ qa_reset_state()
        run Jump("ch4_3_238")
        advance until "Да! Я заменю Сайто-сана и буду во всём вам прислуживать!" timeout 60.0
        assert "Да! Я заменю Сайто-сана и буду во всём вам прислуживать!"
    testcase d_0414:
        description "chapters/4/script-ch4_3.rpy:359 Что-то мне не нравится, как ты это сказала… "
        $ qa_reset_state()
        run Jump("ch4_3_238")
        advance until "Что-то мне не нравится, как ты это сказала… Ну да ладно." timeout 60.0
        assert "Что-то мне не нравится, как ты это сказала… Ну да ладно."
    testcase d_0415:
        description "chapters/4/script-ch4_3.rpy:378 Давай скажем как есть. Принцесса наверняка поймёт."
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "Давай скажем как есть. Принцесса наверняка поймёт." timeout 60.0
        assert "Давай скажем как есть. Принцесса наверняка поймёт."
    testcase d_0416:
        description "chapters/4/script-ch4_3.rpy:384 …Я и сама знаю, что другого выхода нет… Врать всё равно нет смысла."
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "…Я и сама знаю, что другого выхода нет… Врать всё равно нет смысла." timeout 60.0
        assert "…Я и сама знаю, что другого выхода нет… Врать всё равно нет смысла."
    testcase d_0417:
        description "chapters/4/script-ch4_3.rpy:393 Ну вот… Слышала, Сиеста?"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "Ну вот… Слышала, Сиеста?" timeout 60.0
        assert "Ну вот… Слышала, Сиеста?"
    testcase d_0418:
        description "chapters/4/script-ch4_3.rpy:395 И всё-таки так не пойдёт."
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "И всё-таки так не пойдёт." timeout 60.0
        assert "И всё-таки так не пойдёт."
    testcase d_0419:
        description "chapters/4/script-ch4_3.rpy:405 Что!?"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0420:
        description "chapters/4/script-ch4_3.rpy:411 Пока скажем, что она моя служанка. А то неприятностей не оберёмся…"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "Пока скажем, что она моя служанка. А то неприятностей не оберёмся…" timeout 60.0
        assert "Пока скажем, что она моя служанка. А то неприятностей не оберёмся…"
    testcase d_0421:
        description "chapters/4/script-ch4_3.rpy:417 Да, я поняла!"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "Да, я поняла!" timeout 60.0
        assert "Да, я поняла!"
    testcase d_0422:
        description "chapters/4/script-ch4_3.rpy:429 Вот так я и поехал в королевский дворец вместе с Луизой, Харуной и Сиестой."
        $ qa_reset_state()
        run Jump("ch4_3_240")
        advance until "Вот так я и поехал в королевский дворец вместе с Луизой, Харуной и Сиестой." timeout 60.0
        assert "Вот так я и поехал в королевский дворец вместе с Луизой, Харуной и Сиестой."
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
        description "chapters/4/script-ch4_3.rpy:452 Хирага-кун, ты меня слышишь?"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Хирага-кун, ты меня слышишь?" timeout 60.0
        assert "Хирага-кун, ты меня слышишь?"
    testcase d_0426:
        description "chapters/4/script-ch4_3.rpy:449 Ой, прости… Мы уже в Тристании, да?"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Ой, прости… Мы уже в Тристании, да?" timeout 60.0
        assert "Ой, прости… Мы уже в Тристании, да?"
    testcase d_0427:
        description "chapters/4/script-ch4_3.rpy:461 Ну ты даёшь… Ты ещё не проснулся, что ли? Уже домой пора."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Ну ты даёшь… Ты ещё не проснулся, что ли? Уже домой пора." timeout 60.0
        assert "Ну ты даёшь… Ты ещё не проснулся, что ли? Уже домой пора."
    testcase d_0428:
        description "chapters/4/script-ch4_3.rpy:458 …!?"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "…!?" timeout 60.0
        assert "…!?"
    testcase d_0429:
        description "chapters/4/script-ch4_3.rpy:467 Погоди… Я же в школе."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Погоди… Я же в школе." timeout 60.0
        assert "Погоди… Я же в школе."
    testcase d_0430:
        description "chapters/4/script-ch4_3.rpy:469 Оглядываюсь по сторонам и вижу нескольких своих одноклассников."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Оглядываюсь по сторонам и вижу нескольких своих одноклассников." timeout 60.0
        assert "Оглядываюсь по сторонам и вижу нескольких своих одноклассников."
    testcase d_0431:
        description "chapters/4/script-ch4_3.rpy:472 Уроки уже кончились, а ты всё спишь, Хирага-кун. Ты что, все уроки проспал?"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Уроки уже кончились, а ты всё спишь, Хирага-кун. Ты что, все уроки проспал?" timeout 60.0
        assert "Уроки уже кончились, а ты всё спишь, Хирага-кун. Ты что, все уроки проспал?"
    testcase d_0432:
        description "chapters/4/script-ch4_3.rpy:475 Что, я так долго спал? Вот попал."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Что, я так долго спал? Вот попал." timeout 60.0
        assert "Что, я так долго спал? Вот попал."
    testcase d_0433:
        description "chapters/4/script-ch4_3.rpy:478 И потом, Хирага-кун, ты же сегодня дежурный. Пора бы уже заполнить классный журнал."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "И потом, Хирага-кун, ты же сегодня дежурный. Пора бы уже заполнить классный журнал." timeout 60.0
        assert "И потом, Хирага-кун, ты же сегодня дежурный. Пора бы уже заполнить классный журнал."
    testcase d_0434:
        description "chapters/4/script-ch4_3.rpy:481 А разве я сегодня дежурю?"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "А разве я сегодня дежурю?" timeout 60.0
        assert "А разве я сегодня дежурю?"
    testcase d_0435:
        description "chapters/4/script-ch4_3.rpy:487 Как это «разве»?! Мы же с тобой сегодня вместе дежурили! Между прочим, я почти всё сделала сама!"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Как это «разве»?! Мы же с тобой сегодня вместе дежурили! Между прочим, я почти всё сделала сама!" timeout 60.0
        assert "Как это «разве»?! Мы же с тобой сегодня вместе дежурили! Между прочим, я почти всё сделала сама!"
    testcase d_0436:
        description "chapters/4/script-ch4_3.rpy:490 Ах да… Прости. Что-то мне сегодня не по себе."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Ах да… Прости. Что-то мне сегодня не по себе." timeout 60.0
        assert "Ах да… Прости. Что-то мне сегодня не по себе."
    testcase d_0437:
        description "chapters/4/script-ch4_3.rpy:496 Эх… Ладно, я тут за тобой прослежу."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Эх… Ладно, я тут за тобой прослежу." timeout 60.0
        assert "Эх… Ладно, я тут за тобой прослежу."
    testcase d_0438:
        description "chapters/4/script-ch4_3.rpy:499 Уж журнал-то ты у меня заполнишь как следует!"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Уж журнал-то ты у меня заполнишь как следует!" timeout 60.0
        assert "Уж журнал-то ты у меня заполнишь как следует!"
    testcase d_0439:
        description "chapters/4/script-ch4_3.rpy:496 У-у."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "У-у." timeout 60.0
        assert "У-у."
    testcase d_0440:
        description "chapters/4/script-ch4_3.rpy:505 Ну же, не витай в облаках. Пиши скорее, Хирага-кун! А то мы так вместе домой и не пойдём."
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "Ну же, не витай в облаках. Пиши скорее, Хирага-кун! А то мы так вместе домой и не пойдём." timeout 60.0
        assert "Ну же, не витай в облаках. Пиши скорее, Хирага-кун! А то мы так вместе домой и не пойдём."
    testcase d_0441:
        description "chapters/4/script-ch4_3.rpy:524 Слушай, раз уж ты всё остальное сделала, заполни за меня и журнал, а? Прошу тебя!"
        $ qa_reset_state()
        run Jump("ch4_3_242")
        advance until "Слушай, раз уж ты всё остальное сделала, заполни за меня и журнал, а? Прошу тебя!" timeout 60.0
        assert "Слушай, раз уж ты всё остальное сделала, заполни за меня и журнал, а? Прошу тебя!"
    testcase d_0442:
        description "chapters/4/script-ch4_3.rpy:530 Ну уж нет! Почему я одна должна всё делать?! Так нечестно!"
        $ qa_reset_state()
        run Jump("ch4_3_242")
        advance until "Ну уж нет! Почему я одна должна всё делать?! Так нечестно!" timeout 60.0
        assert "Ну уж нет! Почему я одна должна всё делать?! Так нечестно!"
    testcase d_0443:
        description "chapters/4/script-ch4_3.rpy:545 Что-то мне нехорошо… Можно я схожу в медпункт?"
        $ qa_reset_state()
        run Jump("ch4_3_243")
        advance until "Что-то мне нехорошо… Можно я схожу в медпункт?" timeout 60.0
        assert "Что-то мне нехорошо… Можно я схожу в медпункт?"
    testcase d_0444:
        description "chapters/4/script-ch4_3.rpy:548 Хм… А во сне ты, судя по голосу, вовсю веселился. Похоже, тебе снилось, что ты в окружении девчонок."
        $ qa_reset_state()
        run Jump("ch4_3_243")
        advance until "Хм… А во сне ты, судя по голосу, вовсю веселился. Похоже, тебе снилось, что ты в окружении девчонок." timeout 60.0
        assert "Хм… А во сне ты, судя по голосу, вовсю веселился. Похоже, тебе снилось, что ты в окружении девчонок."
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
        description "chapters/4/script-ch4_3.rpy:562 Слушай, а какой сегодня день недели? Случайно не пятница?"
        $ qa_reset_state()
        run Jump("ch4_3_244")
        advance until "Слушай, а какой сегодня день недели? Случайно не пятница?" timeout 60.0
        assert "Слушай, а какой сегодня день недели? Случайно не пятница?"
    testcase d_0448:
        description "chapters/4/script-ch4_3.rpy:565 Понедельник, конечно. Хирага-кун, с тобой всё в порядке?"
        $ qa_reset_state()
        run Jump("ch4_3_244")
        advance until "Понедельник, конечно. Хирага-кун, с тобой всё в порядке?" timeout 60.0
        assert "Понедельник, конечно. Хирага-кун, с тобой всё в порядке?"
    testcase d_0449:
        description "chapters/4/script-ch4_3.rpy:568 ………………"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "………………" timeout 60.0
        assert "………………"
    testcase d_0450:
        description "chapters/4/script-ch4_3.rpy:574 Ну вот. Так сойдёт?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Ну вот. Так сойдёт?" timeout 60.0
        assert "Ну вот. Так сойдёт?"
    testcase d_0451:
        description "chapters/4/script-ch4_3.rpy:584 Ну-ка, дай взглянуть… Хм, пожалуй, сойдёт. Хотя такое чувство, что ты всё выдумал."
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Ну-ка, дай взглянуть… Хм, пожалуй, сойдёт. Хотя такое чувство, что ты всё выдумал." timeout 60.0
        assert "Ну-ка, дай взглянуть… Хм, пожалуй, сойдёт. Хотя такое чувство, что ты всё выдумал."
    testcase d_0452:
        description "chapters/4/script-ch4_3.rpy:587 А что ты хотела? Я же весь день проспал."
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "А что ты хотела? Я же весь день проспал." timeout 60.0
        assert "А что ты хотела? Я же весь день проспал."
    testcase d_0453:
        description "chapters/4/script-ch4_3.rpy:583 А завтра постарайся не заснуть, ладно? Тебе "
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "А завтра постарайся не заснуть, ладно? Тебе и так в последнее время учитель то и дело замечания делает." timeout 60.0
        assert "А завтра постарайся не заснуть, ладно? Тебе и так в последнее время учитель то и дело замечания делает."
    testcase d_0454:
        description "chapters/4/script-ch4_3.rpy:586 Так точно."
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Так точно." timeout 60.0
        assert "Так точно."
    testcase d_0455:
        description "chapters/4/script-ch4_3.rpy:596 За это я тебя накажу, Хирага-кун!"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "За это я тебя накажу, Хирага-кун!" timeout 60.0
        assert "За это я тебя накажу, Хирага-кун!"
    testcase d_0456:
        description "chapters/4/script-ch4_3.rpy:604 Н-накажешь?! …Погоди, это как?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Н-накажешь?! …Погоди, это как?" timeout 60.0
        assert "Н-накажешь?! …Погоди, это как?"
    testcase d_0457:
        description "chapters/4/script-ch4_3.rpy:607 А разве тебе не нравится, когда тебя наказывают?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "А разве тебе не нравится, когда тебя наказывают?" timeout 60.0
        assert "А разве тебе не нравится, когда тебя наказывают?"
    testcase d_0458:
        description "chapters/4/script-ch4_3.rpy:610 Луиза-сан говорила, ты каждый раз радуешься, когда она тебя наказывает."
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Луиза-сан говорила, ты каждый раз радуешься, когда она тебя наказывает." timeout 60.0
        assert "Луиза-сан говорила, ты каждый раз радуешься, когда она тебя наказывает."
    testcase d_0459:
        description "chapters/4/script-ch4_3.rpy:606 Луиза-сан? Кто это?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Луиза-сан? Кто это?" timeout 60.0
        assert "Луиза-сан? Кто это?"
    testcase d_0460:
        description "chapters/4/script-ch4_3.rpy:616 Ой, а кто же это?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Ой, а кто же это?" timeout 60.0
        assert "Ой, а кто же это?"
    testcase d_0461:
        description "chapters/4/script-ch4_3.rpy:619 П-погоди, а это что за светящийся шар?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "П-погоди, а это что за светящийся шар?" timeout 60.0
        assert "П-погоди, а это что за светящийся шар?"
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
        description "chapters/4/script-ch4_3.rpy:631 Никаких возражений!"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Никаких возражений!" timeout 60.0
        assert "Никаких возражений!"
    testcase d_0465:
        description "chapters/4/script-ch4_3.rpy:634 А-а-а-а-а!"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "А-а-а-а-а!" timeout 60.0
        assert "А-а-а-а-а!"
    testcase d_0466:
        description "chapters/4/script-ch4_3.rpy:650 Сайто? Ты чего? Спал себе спокойно и вдруг как закричишь!"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Сайто? Ты чего? Спал себе спокойно и вдруг как закричишь!" timeout 60.0
        assert "Сайто? Ты чего? Спал себе спокойно и вдруг как закричишь!"
    testcase d_0467:
        description "chapters/4/script-ch4_3.rpy:649 Где это я?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Где это я?" timeout 60.0
        assert "Где это я?"
    testcase d_0468:
        description "chapters/4/script-ch4_3.rpy:659 Мы всё ещё на тракте. А что?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Мы всё ещё на тракте. А что?" timeout 60.0
        assert "Мы всё ещё на тракте. А что?"
    testcase d_0469:
        description "chapters/4/script-ch4_3.rpy:665 Сайто-сан, вы весь в поту! Что за кошмар вам приснился?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Сайто-сан, вы весь в поту! Что за кошмар вам приснился?" timeout 60.0
        assert "Сайто-сан, вы весь в поту! Что за кошмар вам приснился?"
    testcase d_0470:
        description "chapters/4/script-ch4_3.rpy:671 Д-да ничего…"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Д-да ничего…" timeout 60.0
        assert "Д-да ничего…"
    testcase d_0471:
        description "chapters/4/script-ch4_3.rpy:676 И с чего мне такое приснилось? Да ещё и Харуна колдует? Быть такого не может…"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "И с чего мне такое приснилось? Да ещё и Харуна колдует? Быть такого не может…" timeout 60.0
        assert "И с чего мне такое приснилось? Да ещё и Харуна колдует? Быть такого не может…"
    testcase d_0472:
        description "chapters/4/script-ch4_3.rpy:678 Наверное, у меня в голове всё перепуталось из-за вечных Луизиных наказаний."
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Наверное, у меня в голове всё перепуталось из-за вечных Луизиных наказаний." timeout 60.0
        assert "Наверное, у меня в голове всё перепуталось из-за вечных Луизиных наказаний."
    testcase d_0473:
        description "chapters/4/script-ch4_3.rpy:677 …?"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0474:
        description "chapters/4/script-ch4_3.rpy:686 Посплю-ка я ещё…"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "Посплю-ка я ещё…" timeout 60.0
        assert "Посплю-ка я ещё…"
    testcase d_0475:
        description "chapters/4/script-ch4_3.rpy:684 ………………"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "………………" timeout 60.0
        assert "………………"
    testcase d_0476:
        description "chapters/4/script-ch4_4.rpy:53 Х-Харуна-сан! Вы… вы только посмотрите в окно!"
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "Х-Харуна-сан! Вы… вы только посмотрите в окно!" timeout 60.0
        assert "Х-Харуна-сан! Вы… вы только посмотрите в окно!"
    testcase d_0477:
        description "chapters/4/script-ch4_4.rpy:59 Что случилось, Сиеста-сан?"
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "Что случилось, Сиеста-сан?" timeout 60.0
        assert "Что случилось, Сиеста-сан?"
    testcase d_0478:
        description "chapters/4/script-ch4_4.rpy:65 Ух ты… Какая красота! Так это и есть та самая…"
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "Ух ты… Какая красота! Так это и есть та самая…" timeout 60.0
        assert "Ух ты… Какая красота! Так это и есть та самая…"
    testcase d_0479:
        description "chapters/4/script-ch4_4.rpy:71 Да. Королевская столица, Тристания."
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "Да. Королевская столица, Тристания." timeout 60.0
        assert "Да. Королевская столица, Тристания."
    testcase d_0480:
        description "chapters/4/script-ch4_4.rpy:74 …Вот мы уже почти у дворца."
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "…Вот мы уже почти у дворца." timeout 60.0
        assert "…Вот мы уже почти у дворца."
    testcase d_0481:
        description "chapters/4/script-ch4_4.rpy:76 Вот мы и добрались до Тристании целыми и невредимыми."
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "Вот мы и добрались до Тристании целыми и невредимыми." timeout 60.0
        assert "Вот мы и добрались до Тристании целыми и невредимыми."
    testcase d_0482:
        description "chapters/4/script-ch4_4.rpy:101 Куда ни глянь — всюду дома и люди."
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Куда ни глянь — всюду дома и люди." timeout 60.0
        assert "Куда ни глянь — всюду дома и люди."
    testcase d_0483:
        description "chapters/4/script-ch4_4.rpy:107 Мы словно в кино попали. Не верится, что такие сказочные улочки и правда существуют… Прямо как во сне."
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Мы словно в кино попали. Не верится, что такие сказочные улочки и правда существуют… Прямо как во сне." timeout 60.0
        assert "Мы словно в кино попали. Не верится, что такие сказочные улочки и правда существуют… Прямо как во сне."
    testcase d_0484:
        description "chapters/4/script-ch4_4.rpy:113 Я вот в первый раз тоже подумал, что попал в какой-то тематический парк."
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Я вот в первый раз тоже подумал, что попал в какой-то тематический парк." timeout 60.0
        assert "Я вот в первый раз тоже подумал, что попал в какой-то тематический парк."
    testcase d_0485:
        description "chapters/4/script-ch4_4.rpy:117 Тематический парк?"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Тематический парк?" timeout 60.0
        assert "Тематический парк?"
    testcase d_0486:
        description "chapters/4/script-ch4_4.rpy:125 Ну… Это такой парк, где всё устроено так, будто ты попал в другой мир. Как-то так."
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Ну… Это такой парк, где всё устроено так, будто ты попал в другой мир. Как-то так." timeout 60.0
        assert "Ну… Это такой парк, где всё устроено так, будто ты попал в другой мир. Как-то так."
    testcase d_0487:
        description "chapters/4/script-ch4_4.rpy:128 Вот как… Странный же у вас мир, Сайто-сан."
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Вот как… Странный же у вас мир, Сайто-сан." timeout 60.0
        assert "Вот как… Странный же у вас мир, Сайто-сан."
    testcase d_0488:
        description "chapters/4/script-ch4_4.rpy:132 …Но…"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "…Но…" timeout 60.0
        assert "…Но…"
    testcase d_0489:
        description "chapters/4/script-ch4_4.rpy:138 Но что?"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Но что?" timeout 60.0
        assert "Но что?"
    testcase d_0490:
        description "chapters/4/script-ch4_4.rpy:146 Я ведь и правда попала в другой мир…"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "Я ведь и правда попала в другой мир…" timeout 60.0
        assert "Я ведь и правда попала в другой мир…"
    testcase d_0491:
        description "chapters/4/script-ch4_4.rpy:164 Всё будет хорошо, Харуна. Мы же с тобой, правда?"
        $ qa_reset_state()
        run Jump("ch4_4_248")
        advance until "Всё будет хорошо, Харуна. Мы же с тобой, правда?" timeout 60.0
        assert "Всё будет хорошо, Харуна. Мы же с тобой, правда?"
    testcase d_0492:
        description "chapters/4/script-ch4_4.rpy:173 Ну же, выше нос! Что ты раскисла при всех?"
        $ qa_reset_state()
        run Jump("ch4_4_248")
        advance until "Ну же, выше нос! Что ты раскисла при всех?" timeout 60.0
        assert "Ну же, выше нос! Что ты раскисла при всех?"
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
        description "chapters/4/script-ch4_4.rpy:199 Не переживай. Луиза поищет способ вернуть нас в наш мир."
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "Не переживай. Луиза поищет способ вернуть нас в наш мир." timeout 60.0
        assert "Не переживай. Луиза поищет способ вернуть нас в наш мир."
    testcase d_0496:
        description "chapters/4/script-ch4_4.rpy:201 Я-я?"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "Я-я?" timeout 60.0
        assert "Я-я?"
    testcase d_0497:
        description "chapters/4/script-ch4_4.rpy:211 Вы ведь поможете нам найти дорогу домой?"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "Вы ведь поможете нам найти дорогу домой?" timeout 60.0
        assert "Вы ведь поможете нам найти дорогу домой?"
    testcase d_0498:
        description "chapters/4/script-ch4_4.rpy:213 Мм…"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0499:
        description "chapters/4/script-ch4_4.rpy:223 К-конечно, поищу! Уж с возможностями дома Вальер мы наверняка что-нибудь придумаем."
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "К-конечно, поищу! Уж с возможностями дома Вальер мы наверняка что-нибудь придумаем." timeout 60.0
        assert "К-конечно, поищу! Уж с возможностями дома Вальер мы наверняка что-нибудь придумаем."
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
        description "chapters/4/script-ch4_4.rpy:266 Устроится. Тебе ведь уже повезло встретить меня, правда? Значит, и способ вернуться домой найдётся."
        $ qa_reset_state()
        run Jump("ch4_4_250")
        advance until "Устроится. Тебе ведь уже повезло встретить меня, правда? Значит, и способ вернуться домой найдётся." timeout 60.0
        assert "Устроится. Тебе ведь уже повезло встретить меня, правда? Значит, и способ вернуться домой найдётся."
    testcase d_0506:
        description "chapters/4/script-ch4_4.rpy:267 Да… наверное…"
        $ qa_reset_state()
        run Jump("ch4_4_250")
        advance until "Да… наверное…" timeout 60.0
        assert "Да… наверное…"
    testcase d_0507:
        description "chapters/4/script-ch4_4.rpy:288 В любом случае, пока не вернёмся в свой мир, придётся жить в этом."
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "В любом случае, пока не вернёмся в свой мир, придётся жить в этом." timeout 60.0
        assert "В любом случае, пока не вернёмся в свой мир, придётся жить в этом."
    testcase d_0508:
        description "chapters/4/script-ch4_4.rpy:291 Так что не унывай. Думаю, для начала тебе стоит освоиться здесь."
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Так что не унывай. Думаю, для начала тебе стоит освоиться здесь." timeout 60.0
        assert "Так что не унывай. Думаю, для начала тебе стоит освоиться здесь."
    testcase d_0509:
        description "chapters/4/script-ch4_4.rpy:291 Да…"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Да…" timeout 60.0
        assert "Да…"
    testcase d_0510:
        description "chapters/4/script-ch4_4.rpy:295 Не вешай нос, Харуна."
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Не вешай нос, Харуна." timeout 60.0
        assert "Не вешай нос, Харуна."
    testcase d_0511:
        description "chapters/4/script-ch4_4.rpy:307 Мы вас одну не оставим, Харуна-сан. Даже не переживайте!"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Мы вас одну не оставим, Харуна-сан. Даже не переживайте!" timeout 60.0
        assert "Мы вас одну не оставим, Харуна-сан. Даже не переживайте!"
    testcase d_0512:
        description "chapters/4/script-ch4_4.rpy:313 Ну же, раз уж ты в городе, осмотрись как следует… Жалко ведь упускать такую возможность, правда?"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Ну же, раз уж ты в городе, осмотрись как следует… Жалко ведь упускать такую возможность, правда?" timeout 60.0
        assert "Ну же, раз уж ты в городе, осмотрись как следует… Жалко ведь упускать такую возможность, правда?"
    testcase d_0513:
        description "chapters/4/script-ch4_4.rpy:313 Да… Спасибо вам всем."
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Да… Спасибо вам всем." timeout 60.0
        assert "Да… Спасибо вам всем."
    testcase d_0514:
        description "chapters/4/script-ch4_4.rpy:325 До аудиенции у принцессы ещё оставалось время…"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "До аудиенции у принцессы ещё оставалось время…" timeout 60.0
        assert "До аудиенции у принцессы ещё оставалось время…"
    testcase d_0515:
        description "chapters/4/script-ch4_4.rpy:320 И мы решили немного погулять по Тристании."
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "И мы решили немного погулять по Тристании." timeout 60.0
        assert "И мы решили немного погулять по Тристании."
    testcase d_0516:
        description "chapters/4/script-ch4_4.rpy:325 Ну что, чем бы заняться?"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "Ну что, чем бы заняться?" timeout 60.0
        assert "Ну что, чем бы заняться?"
    testcase d_0517:
        description "chapters/4/script-ch4_4.rpy:367 О-о, вот и Харуна. Она с головой ушла в витр"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "А вот и Харуна! Увлечённо разглядывает товар в лавке." timeout 60.0
        assert "А вот и Харуна! Увлечённо разглядывает товар в лавке."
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
        advance until "А… Э-э… Я просто хотела узнать, что это за красный фрукт." timeout 60.0
        assert "А… Э-э… Я просто хотела узнать, что это за красный фрукт."
    testcase d_0521:
        description "chapters/4/script-ch4_4.rpy:385 Да какой же это фрукт, барышня! Это пряность!"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Да какой же это фрукт, барышня! Это пряность!" timeout 60.0
        assert "Да какой же это фрукт, барышня! Это пряность!"
    testcase d_0522:
        description "chapters/4/script-ch4_4.rpy:391 Как, это не фрукт?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Как, это не фрукт?" timeout 60.0
        assert "Как, это не фрукт?"
    testcase d_0523:
        description "chapters/4/script-ch4_4.rpy:394 Только не говорите глупостей. Откусите хоть "
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Да что вы! Эта пряность такая острая, что стоит откусить — из ушей дым пойдёт!" timeout 60.0
        assert "Да что вы! Эта пряность такая острая, что стоит откусить — из ушей дым пойдёт!"
    testcase d_0524:
        description "chapters/4/script-ch4_4.rpy:400 В-вот оно что…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "В-вот оно что…" timeout 60.0
        assert "В-вот оно что…"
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
        advance until "А, Хирага-кун! Ты только посмотри, сколько тут всего съестного! Такого я ещё не видела." timeout 60.0
        assert "А, Хирага-кун! Ты только посмотри, сколько тут всего съестного! Такого я ещё не видела."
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
        advance until "Не знаете этой пряности? Вы, часом, не издалека к нам пожаловали?" timeout 60.0
        assert "Не знаете этой пряности? Вы, часом, не издалека к нам пожаловали?"
    testcase d_0529:
        description "chapters/4/script-ch4_4.rpy:424 А-а, это…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "А-а, это…" timeout 60.0
        assert "А-а, это…"
    testcase d_0530:
        description "chapters/4/script-ch4_4.rpy:430 Да так, мы немного восточнее отсюда живём."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Да так, мы немного восточнее отсюда живём." timeout 60.0
        assert "Да так, мы немного восточнее отсюда живём."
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
        description "chapters/4/script-ch4_4.rpy:445 Овощи разглядывать, что ли?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Овощи разглядывать, что ли?" timeout 60.0
        assert "Овощи разглядывать, что ли?"
    testcase d_0534:
        description "chapters/4/script-ch4_4.rpy:448 Да. Даже просто представлять, что это за еда"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Да. Даже просто представлять, что это за еда и какой у неё вкус, уже забавно." timeout 60.0
        assert "Да. Даже просто представлять, что это за еда и какой у неё вкус, уже забавно."
    testcase d_0535:
        description "chapters/4/script-ch4_4.rpy:454 Ну что, хочешь чего-нибудь попробовать?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Ну что, хочешь чего-нибудь попробовать?" timeout 60.0
        assert "Ну что, хочешь чего-нибудь попробовать?"
    testcase d_0536:
        description "chapters/4/script-ch4_4.rpy:460 А можно? У меня же нет денег."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "А можно? У меня же нет денег." timeout 60.0
        assert "А можно? У меня же нет денег."
    testcase d_0537:
        description "chapters/4/script-ch4_4.rpy:466 А у меня, вообще-то, немного есть. Дядюшка, "
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "А у меня кое-что есть. Дядюшка, какие фрукты посоветуете?" timeout 60.0
        assert "А у меня кое-что есть. Дядюшка, какие фрукты посоветуете?"
    testcase d_0538:
        description "chapters/4/script-ch4_4.rpy:472 Дай-ка подумать… Пожалуй, вот эти три."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Дай-ка подумать… Пожалуй, вот эти три." timeout 60.0
        assert "Дай-ка подумать… Пожалуй, вот эти три."
    testcase d_0539:
        description "chapters/4/script-ch4_4.rpy:474 Сказав это, дед вытащил три плода. И который"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "Торговец достал три фрукта. Какой же выбрать?" timeout 60.0
        assert "Торговец достал три фрукта. Какой же выбрать?"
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
        advance until "Ух ты, и правда! Совсем не то, что я себе представлял." timeout 60.0
        assert "Ух ты, и правда! Совсем не то, что я себе представлял."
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
        advance until "Ух ты, и правда! Совсем не то, что я себе представлял." timeout 60.0
        assert "Ух ты, и правда! Совсем не то, что я себе представлял."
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
        description "chapters/4/script-ch4_4.rpy:586 Ой, а внутри прямо как желе!"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "Ой, а внутри прямо как желе!" timeout 60.0
        assert "Ой, а внутри прямо как желе!"
    testcase d_0559:
        description "chapters/4/script-ch4_4.rpy:592 Уа, и верно. Совсем не то, что я себе предст"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "Ух ты, и правда! Совсем не то, что я себе представлял." timeout 60.0
        assert "Ух ты, и правда! Совсем не то, что я себе представлял."
    testcase d_0560:
        description "chapters/4/script-ch4_4.rpy:598 Да, чудеса да и только…"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "Да, чудеса да и только…" timeout 60.0
        assert "Да, чудеса да и только…"
    testcase d_0561:
        description "chapters/4/script-ch4_4.rpy:609 А знаешь, по-моему, так тоже вкусно."
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "А знаешь, по-моему, так тоже вкусно." timeout 60.0
        assert "А знаешь, по-моему, так тоже вкусно."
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
        advance until "А вы, гляжу, очень близки. Уж не муж ли вы с женой?" timeout 60.0
        assert "А вы, гляжу, очень близки. Уж не муж ли вы с женой?"
    testcase d_0567:
        description "chapters/4/script-ch4_4.rpy:642 Что?! Н-нет, совсем не то, что вы подумали!"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "Что?! Н-нет, совсем не то, что вы подумали!" timeout 60.0
        assert "Что?! Н-нет, совсем не то, что вы подумали!"
    testcase d_0568:
        description "chapters/4/script-ch4_4.rpy:648 Ну что вы такое говорите, дядюшка!"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "Ну что вы такое говорите, дядюшка!" timeout 60.0
        assert "Ну что вы такое говорите, дядюшка!"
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
        advance until "А вот и Луиза… Засмотрелась на что-то в витрине." timeout 60.0
        assert "А вот и Луиза… Засмотрелась на что-то в витрине."
    testcase d_0572:
        description "chapters/4/script-ch4_4.rpy:677 *не сводит глаз с витрины*"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "*не сводит глаз с витрины*" timeout 60.0
        assert "*не сводит глаз с витрины*"
    testcase d_0573:
        description "chapters/4/script-ch4_4.rpy:682 Что она там так сосредоточенно рассматривает"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "Что она там так сосредоточенно рассматривает? Надо бы незаметно подглядеть." timeout 60.0
        assert "Что она там так сосредоточенно рассматривает? Надо бы незаметно подглядеть."
    testcase d_0574:
        description "chapters/4/script-ch4_4.rpy:685 *не сводит глаз с витрины*"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "*не сводит глаз с витрины*" timeout 60.0
        assert "*не сводит глаз с витрины*"
    testcase d_0575:
        description "chapters/4/script-ch4_4.rpy:687 Сама лавка… обычная лавка. В витрине расстав"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "Лавка как лавка… В витрине выставлены флаконы с какой-то жидкостью." timeout 60.0
        assert "Лавка как лавка… В витрине выставлены флаконы с какой-то жидкостью."
    testcase d_0576:
        description "chapters/4/script-ch4_4.rpy:689 Хм… Что же в них налито…"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "Хм… Что же в них налито…" timeout 60.0
        assert "Хм… Что же в них налито…"
    testcase d_0577:
        description "chapters/4/script-ch4_4.rpy:691 По размеру тех бутылей — это не пряность и н"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "Судя по размеру флаконов, там точно не специи и не приправы, а… лекарство, да?" timeout 60.0
        assert "Судя по размеру флаконов, там точно не специи и не приправы, а… лекарство, да?"
    testcase d_0578:
        description "chapters/4/script-ch4_4.rpy:708 Приворотное зелье? Да нет, постой. На кого е"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1373")
        advance until "Приворотное зелье? Нет, постой. Кого это она собралась приворожить?" timeout 60.0
        assert "Приворотное зелье? Нет, постой. Кого это она собралась приворожить?"
    testcase d_0579:
        description "chapters/4/script-ch4_4.rpy:710 Э? Может быть, — на меня? Не может быть тако"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1373")
        advance until "Погоди, уж не меня ли?! Да нет, быть такого не может. Соберись, Сайто!" timeout 60.0
        assert "Погоди, уж не меня ли?! Да нет, быть такого не может. Соберись, Сайто!"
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
        advance until "Может, она заболела, а сама молчит, потому что ей поручили важное задание?" timeout 60.0
        assert "Может, она заболела, а сама молчит, потому что ей поручили важное задание?"
    testcase d_0582:
        description "chapters/4/script-ch4_4.rpy:721 Вот беда! Держись, Луиза!"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1374")
        advance until "Вот беда! Держись, Луиза!" timeout 60.0
        assert "Вот беда! Держись, Луиза!"
    testcase d_0583:
        description "chapters/4/script-ch4_4.rpy:728 Лекарство для горла? Неужели у неё так болел"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1375")
        advance until "Что-то от боли в горле? Неужели у неё так сильно горло болит?" timeout 60.0
        assert "Что-то от боли в горле? Неужели у неё так сильно горло болит?"
    testcase d_0584:
        description "chapters/4/script-ch4_4.rpy:730 Ведь она каждый день только и делает, что ру"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1375")
        advance until "Она же на меня каждый день кричит. Может, и правда горло болит…" timeout 60.0
        assert "Она же на меня каждый день кричит. Может, и правда горло болит…"
    testcase d_0585:
        description "chapters/4/script-ch4_4.rpy:732 Как подумаю об этом, даже совесть мучить начинает…"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1375")
        advance until "Как подумаю об этом, даже совесть мучить начинает…" timeout 60.0
        assert "Как подумаю об этом, даже совесть мучить начинает…"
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
        advance until "Д-да-а?! Т-ты чего вдруг так орёшь? Напугала же!" timeout 60.0
        assert "Д-да-а?! Т-ты чего вдруг так орёшь? Напугала же!"
    testcase d_0590:
        description "chapters/4/script-ch4_4.rpy:763 Это я тут перепугалась. Чего это ты у меня з"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Это я тут перепугалась. Чего это ты у меня за спиной бормочешь?" timeout 60.0
        assert "Это я тут перепугалась. Чего это ты у меня за спиной бормочешь?"
    testcase d_0591:
        description "chapters/4/script-ch4_4.rpy:769 Сайто, у тебя что, хобби такое?"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Сайто, у тебя что, хобби такое?" timeout 60.0
        assert "Сайто, у тебя что, хобби такое?"
    testcase d_0592:
        description "chapters/4/script-ch4_4.rpy:775 Н-нет, просто… ты так пристально смотрела на"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Н-нет, просто… Ты так пристально разглядывала лекарство, вот я и задумался, от чего оно." timeout 60.0
        assert "Н-нет, просто… Ты так пристально разглядывала лекарство, вот я и задумался, от чего оно."
    testcase d_0593:
        description "chapters/4/script-ch4_4.rpy:781 Л-лекарство? Д-да что там за лекарство, всё "
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Л-лекарство? Д-да какая разница, что это?!" timeout 60.0
        assert "Л-лекарство? Д-да какая разница, что это?!"
    testcase d_0594:
        description "chapters/4/script-ch4_4.rpy:787 Да нет, интересно же, чего это тебе хочется."
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Да нет, интересно же, чего это тебе хочется." timeout 60.0
        assert "Да нет, интересно же, чего это тебе хочется."
    testcase d_0595:
        description "chapters/4/script-ch4_4.rpy:793 Да не хочу я его! И даром не надо!"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Да не хочу я его! И даром не надо!" timeout 60.0
        assert "Да не хочу я его! И даром не надо!"
    testcase d_0596:
        description "chapters/4/script-ch4_4.rpy:799 …Ну всё, мир сошёл с ума."
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "…Ну всё, мир сошёл с ума." timeout 60.0
        assert "…Ну всё, мир сошёл с ума."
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
        advance until "Да я тут разглядел надпись на флаконе… Эх… Зря стараешься, всё равно не поможет." timeout 60.0
        assert "Да я тут разглядел надпись на флаконе… Эх… Зря стараешься, всё равно не поможет."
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
        advance until "Какое наказание предпочитаешь? Превратить тебя в кусок железа? Или, может, отправить на дно морское?" timeout 60.0
        assert "Какое наказание предпочитаешь? Превратить тебя в кусок железа? Или, может, отправить на дно морское?"
    testcase d_0604:
        description "chapters/4/script-ch4_4.rpy:848 А-а, я, я ничего не видел и ничего не знаю. "
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Я-я ничего не видел и ничего не знаю! Уж извини, напарник." timeout 60.0
        assert "Я-я ничего не видел и ничего не знаю! Уж извини, напарник."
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
        advance until "Странные вы какие-то. То знаешь, то не знаешь… Так что же это за лекарство?" timeout 60.0
        assert "Странные вы какие-то. То знаешь, то не знаешь… Так что же это за лекарство?"
    testcase d_0607:
        description "chapters/4/script-ch4_4.rpy:866 А тебе, Сайто, знать не обязательно!"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "А тебе, Сайто, знать не обязательно!" timeout 60.0
        assert "А тебе, Сайто, знать не обязательно!"
    testcase d_0608:
        description "chapters/4/script-ch4_4.rpy:872 Само собой, не рассказишь напарнику, что это"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "Не могу же я сказать напарнику, что это зелье для увеличения груди…" timeout 60.0
        assert "Не могу же я сказать напарнику, что это зелье для увеличения груди…"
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
        advance until "Это же просто! Вы в этой одежде сразу бросаетесь в глаза, Сайто-сан." timeout 60.0
        assert "Это же просто! Вы в этой одежде сразу бросаетесь в глаза, Сайто-сан."
    testcase d_0614:
        description "chapters/4/script-ch4_4.rpy:921 А… точно. Других-то в таком облачении и впра"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "А, ну да… Я же один тут так одет." timeout 60.0
        assert "А, ну да… Я же один тут так одет."
    testcase d_0615:
        description "chapters/4/script-ch4_4.rpy:927 Вот именно! Я где бы ни была, уверенно найду"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Вот именно! Уверена, я бы вас где угодно сразу отыскала, Сайто-сан." timeout 60.0
        assert "Вот именно! Уверена, я бы вас где угодно сразу отыскала, Сайто-сан."
    testcase d_0616:
        description "chapters/4/script-ch4_4.rpy:933 Ой, правда?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Ой, правда?" timeout 60.0
        assert "Ой, правда?"
    testcase d_0617:
        description "chapters/4/script-ch4_4.rpy:939 Сайто-сан. Вообще-то это у меня не первый ви"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "А знаете, Сайто-сан, я ведь в Тристании уже не первый раз." timeout 60.0
        assert "А знаете, Сайто-сан, я ведь в Тристании уже не первый раз."
    testcase d_0618:
        description "chapters/4/script-ch4_4.rpy:945 Да ну, правда?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Да ну, правда?" timeout 60.0
        assert "Да ну, правда?"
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
        advance until "Я бы с удовольствием к нему заглянула, но в этот раз у нас вряд ли будет время." timeout 60.0
        assert "Я бы с удовольствием к нему заглянула, но в этот раз у нас вряд ли будет время."
    testcase d_0622:
        description "chapters/4/script-ch4_4.rpy:964 Прости. Пришлось затащить тебя в такое горяч"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Прости, что позвал тебя в такую суматоху." timeout 60.0
        assert "Прости, что позвал тебя в такую суматоху."
    testcase d_0623:
        description "chapters/4/script-ch4_4.rpy:970 Ни в коем случае. Это я сама по своей воле с"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Да что вы! Я сама за вами увязалась. Ничего страшного." timeout 60.0
        assert "Да что вы! Я сама за вами увязалась. Ничего страшного."
    testcase d_0624:
        description "chapters/4/script-ch4_4.rpy:976 А теперь лучше — Сайто-сан, как вам эта Трис"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "Лучше скажите, Сайто-сан, как вам Тристания?" timeout 60.0
        assert "Лучше скажите, Сайто-сан, как вам Тристания?"
    testcase d_0625:
        description "chapters/4/script-ch4_4.rpy:996 Если честно, меня поразило, какой это большой город."
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "Если честно, меня поразило, какой это большой город." timeout 60.0
        assert "Если честно, меня поразило, какой это большой город."
    testcase d_0626:
        description "chapters/4/script-ch4_4.rpy:1002 Не правда ли? В первый раз, когда я сюда при"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "Правда ведь? Когда я впервые приехала в Тристанию, то заблудилась." timeout 60.0
        assert "Правда ведь? Когда я впервые приехала в Тристанию, то заблудилась."
    testcase d_0627:
        description "chapters/4/script-ch4_4.rpy:1005 Теперь я уже могу гулять без ошибок, но до т"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "Сейчас я уже более-менее здесь ориентируюсь, а поначалу пришлось туго." timeout 60.0
        assert "Сейчас я уже более-менее здесь ориентируюсь, а поначалу пришлось туго."
    testcase d_0628:
        description "chapters/4/script-ch4_4.rpy:1011 Уа, если даже ты заплутаешь, Сиеста, лучше м"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "Ого, если даже ты заблудилась, Сиеста, мне лучше далеко не отходить." timeout 60.0
        assert "Ого, если даже ты заблудилась, Сиеста, мне лучше далеко не отходить."
    testcase d_0629:
        description "chapters/4/script-ch4_4.rpy:1017 Не грустите. Сайто-сана я как-нибудь всегда "
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "Не волнуйтесь, Сайто-сан. Уж вас-то я всегда найду." timeout 60.0
        assert "Не волнуйтесь, Сайто-сан. Уж вас-то я всегда найду."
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
        advance until "Да я просто к тому, что в моём мире есть города куда больше." timeout 60.0
        assert "Да я просто к тому, что в моём мире есть города куда больше."
    testcase d_0633:
        description "chapters/4/script-ch4_4.rpy:1048 Так оно и есть… Я даже представить не могу г"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1379")
        advance until "Даже так… А я и представить себе не могу город больше Тристании." timeout 60.0
        assert "Даже так… А я и представить себе не могу город больше Тристании."
    testcase d_0634:
        description "chapters/4/script-ch4_4.rpy:1061 А тебе самой как, Сиеста?"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1380")
        advance until "А тебе самой как, Сиеста?" timeout 60.0
        assert "А тебе самой как, Сиеста?"
    testcase d_0635:
        description "chapters/4/script-ch4_4.rpy:1067 Мне?.. Дайте подумать…"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1380")
        advance until "Мне?.. Дайте подумать…" timeout 60.0
        assert "Мне?.. Дайте подумать…"
    testcase d_0636:
        description "chapters/4/script-ch4_4.rpy:1073 Он живой, шумный, и я его люблю. Даже как-то"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1380")
        advance until "Мне здесь нравится. Так шумно, так оживлённо, что и самой становится весело." timeout 60.0
        assert "Мне здесь нравится. Так шумно, так оживлённо, что и самой становится весело."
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
        description "chapters/4/script-ch4_4.rpy:1096 Сайто-сан, не хотите сходить туда со мной?"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1381")
        advance until "Сайто-сан, не хотите сходить туда со мной?" timeout 60.0
        assert "Сайто-сан, не хотите сходить туда со мной?"
    testcase d_0640:
        description "chapters/4/script-ch4_4.rpy:1102 О, отличная идея!"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1381")
        advance until "О, отличная идея!" timeout 60.0
        assert "О, отличная идея!"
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
        advance until "Ну, делать мне тут всё равно нечего. Пойду дальше." timeout 60.0
        assert "Ну, делать мне тут всё равно нечего. Пойду дальше."
    testcase d_0645:
        description "chapters/4/script-ch4_5.rpy:44 В назначенное время мы собрались и вошли во дворец, где нас ждала принцесса."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "В назначенное время мы собрались и вошли во дворец, где нас ждала принцесса." timeout 60.0
        assert "В назначенное время мы собрались и вошли во дворец, где нас ждала принцесса."
    testcase d_0646:
        description "chapters/4/script-ch4_5.rpy:49 Как там принцесса, интересно? Давно мы с ней не виделись, да, Луиза?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Как там принцесса, интересно? Давно мы с ней не виделись, да, Луиза?" timeout 60.0
        assert "Как там принцесса, интересно? Давно мы с ней не виделись, да, Луиза?"
    testcase d_0647:
        description "chapters/4/script-ch4_5.rpy:48 Если подумать, в последний раз мы виделись, "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Если подумать, в последний раз мы виделись, когда закончилась война…" timeout 60.0
        assert "Если подумать, в последний раз мы виделись, когда закончилась война…"
    testcase d_0648:
        description "chapters/4/script-ch4_5.rpy:53 Я так и не смог проверить, правда ли можно было вернуться домой тем способом."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Я так и не смог проверить, правда ли можно было вернуться домой тем способом." timeout 60.0
        assert "Я так и не смог проверить, правда ли можно было вернуться домой тем способом."
    testcase d_0649:
        description "chapters/4/script-ch4_5.rpy:52 Ну, когда-нибудь мы ведь найдём другой способ, правда?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ну, когда-нибудь мы ведь найдём другой способ, правда?" timeout 60.0
        assert "Ну, когда-нибудь мы ведь найдём другой способ, правда?"
    testcase d_0650:
        description "chapters/4/script-ch4_5.rpy:60 Сайто, потише! И не называй её так запросто «принцессой»!"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Сайто, потише! И не называй её так запросто «принцессой»!" timeout 60.0
        assert "Сайто, потише! И не называй её так запросто «принцессой»!"
    testcase d_0651:
        description "chapters/4/script-ch4_5.rpy:65 Да ладно тебе, мы же с принцессой уже вроде как знакомы."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Да ладно тебе, мы же с принцессой уже вроде как знакомы." timeout 60.0
        assert "Да ладно тебе, мы же с принцессой уже вроде как знакомы."
    testcase d_0652:
        description "chapters/4/script-ch4_5.rpy:70 Дурак! Это же верх непочтительности! Принцесса теперь королева, на ней целая страна держится!"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Дурак! Это же верх непочтительности! Принцесса теперь королева, на ней целая страна держится!" timeout 60.0
        assert "Дурак! Это же верх непочтительности! Принцесса теперь королева, на ней целая страна держится!"
    testcase d_0653:
        description "chapters/4/script-ch4_5.rpy:72 Ты мой фамильяр, но для всех остальных ты — "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ты мой фамильяр, но для всех остальных ты — простолюдин! Так что веди себя приличнее!" timeout 60.0
        assert "Ты мой фамильяр, но для всех остальных ты — простолюдин! Так что веди себя приличнее!"
    testcase d_0654:
        description "chapters/4/script-ch4_5.rpy:80 А то за оскорбление королевы тебе здорово достанется!"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "А то за оскорбление королевы тебе здорово достанется!" timeout 60.0
        assert "А то за оскорбление королевы тебе здорово достанется!"
    testcase d_0655:
        description "chapters/4/script-ch4_5.rpy:82 Ага, знаю я."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ага, знаю я." timeout 60.0
        assert "Ага, знаю я."
    testcase d_0656:
        description "chapters/4/script-ch4_5.rpy:95 Ах, Луиза Франсуаза! Как же давно мы не виделись!"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ах, Луиза Франсуаза! Как же давно мы не виделись!" timeout 60.0
        assert "Ах, Луиза Франсуаза! Как же давно мы не виделись!"
    testcase d_0657:
        description "chapters/4/script-ch4_5.rpy:99 Надеюсь, Ваше Величество в добром здравии."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Надеюсь, Ваше Величество в добром здравии." timeout 60.0
        assert "Надеюсь, Ваше Величество в добром здравии."
    testcase d_0658:
        description "chapters/4/script-ch4_5.rpy:102 Луиза, ты, как всегда, полна сил. Прошу, под"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Луиза, ты, как всегда, полна сил. Прошу, подними голову." timeout 60.0
        assert "Луиза, ты, как всегда, полна сил. Прошу, подними голову."
    testcase d_0659:
        description "chapters/4/script-ch4_5.rpy:105 Давай хоть здесь обойдёмся без церемоний. Мо"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Давай хоть здесь обойдёмся без церемоний. Может, будешь обращаться ко мне по-прежнему?" timeout 60.0
        assert "Давай хоть здесь обойдёмся без церемоний. Может, будешь обращаться ко мне по-прежнему?"
    testcase d_0660:
        description "chapters/4/script-ch4_5.rpy:111 Да…"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Да…" timeout 60.0
        assert "Да…"
    testcase d_0661:
        description "chapters/4/script-ch4_5.rpy:117 И твой фамильяр, кажется, тоже ничуть не изменился?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "И твой фамильяр, кажется, тоже ничуть не изменился?" timeout 60.0
        assert "И твой фамильяр, кажется, тоже ничуть не изменился?"
    testcase d_0662:
        description "chapters/4/script-ch4_5.rpy:125 А… да. Для меня большая честь снова видеть вас."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "А… да. Для меня большая честь снова видеть вас." timeout 60.0
        assert "А… да. Для меня большая честь снова видеть вас."
    testcase d_0663:
        description "chapters/4/script-ch4_5.rpy:127 И кто эта девушка?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "И кто эта девушка?" timeout 60.0
        assert "И кто эта девушка?"
    testcase d_0664:
        description "chapters/4/script-ch4_5.rpy:135 Ваше Величество, меня зовут Сиеста. Я служу горничной в Магической академии."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ваше Величество, меня зовут Сиеста. Я служу горничной в Магической академии." timeout 60.0
        assert "Ваше Величество, меня зовут Сиеста. Я служу горничной в Магической академии."
    testcase d_0665:
        description "chapters/4/script-ch4_5.rpy:140 Я… На этот раз я взяла её с собой как свою горничную."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Я… На этот раз я взяла её с собой как свою горничную." timeout 60.0
        assert "Я… На этот раз я взяла её с собой как свою горничную."
    testcase d_0666:
        description "chapters/4/script-ch4_5.rpy:142 Значит, вы Сиеста. Очень приятно."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Значит, вы Сиеста. Очень приятно." timeout 60.0
        assert "Значит, вы Сиеста. Очень приятно."
    testcase d_0667:
        description "chapters/4/script-ch4_5.rpy:150 А другая девушка… В наших краях нечасто встретишь такое лицо, не правда ли?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "А другая девушка… В наших краях нечасто встретишь такое лицо, не правда ли?" timeout 60.0
        assert "А другая девушка… В наших краях нечасто встретишь такое лицо, не правда ли?"
    testcase d_0668:
        description "chapters/4/script-ch4_5.rpy:152 А-а, ну, она…"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "А-а, ну, она…" timeout 60.0
        assert "А-а, ну, она…"
    testcase d_0669:
        description "chapters/4/script-ch4_5.rpy:160 Э-э… Для меня честь познакомиться с вами, Ваше Величество. Меня зовут Харуна Таканаги."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Э-э… Для меня честь познакомиться с вами, Ваше Величество. Меня зовут Харуна Таканаги." timeout 60.0
        assert "Э-э… Для меня честь познакомиться с вами, Ваше Величество. Меня зовут Харуна Таканаги."
    testcase d_0670:
        description "chapters/4/script-ch4_5.rpy:165 Значит, вы Харуна Таканаги. Не о вас ли рассказывал ректор? О девушке из другого мира?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Значит, вы Харуна Таканаги. Не о вас ли рассказывал ректор? О девушке из другого мира?" timeout 60.0
        assert "Значит, вы Харуна Таканаги. Не о вас ли рассказывал ректор? О девушке из другого мира?"
    testcase d_0671:
        description "chapters/4/script-ch4_5.rpy:170 Позвольте мне всё объяснить."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Позвольте мне всё объяснить." timeout 60.0
        assert "Позвольте мне всё объяснить."
    testcase d_0672:
        description "chapters/4/script-ch4_5.rpy:173 Ваше Высочество, прошу вас, не волнуйтесь и выслушайте меня."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ваше Высочество, прошу вас, не волнуйтесь и выслушайте меня." timeout 60.0
        assert "Ваше Высочество, прошу вас, не волнуйтесь и выслушайте меня."
    testcase d_0673:
        description "chapters/4/script-ch4_5.rpy:178 Хорошо, Луиза. Обещаю выслушать тебя без предубеждений."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Хорошо, Луиза. Обещаю выслушать тебя без предубеждений." timeout 60.0
        assert "Хорошо, Луиза. Обещаю выслушать тебя без предубеждений."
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
        description "chapters/4/script-ch4_5.rpy:189 Как и говорил ректор, Харуну Таканаги не при"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Как и говорил ректор, Харуну Таканаги не призывали в качестве фамильяра…" timeout 60.0
        assert "Как и говорил ректор, Харуну Таканаги не призывали в качестве фамильяра…"
    testcase d_0677:
        description "chapters/4/script-ch4_5.rpy:192 И вы до сих пор не знаете почему, верно?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "И вы до сих пор не знаете почему, верно?" timeout 60.0
        assert "И вы до сих пор не знаете почему, верно?"
    testcase d_0678:
        description "chapters/4/script-ch4_5.rpy:195 Да."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Да." timeout 60.0
        assert "Да."
    testcase d_0679:
        description "chapters/4/script-ch4_5.rpy:203 Хорошо. Луиза Франсуаза, я по-прежнему вверяю Харуну Таканаги твоим заботам."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Хорошо. Луиза Франсуаза, я по-прежнему вверяю Харуну Таканаги твоим заботам." timeout 60.0
        assert "Хорошо. Луиза Франсуаза, я по-прежнему вверяю Харуну Таканаги твоим заботам."
    testcase d_0680:
        description "chapters/4/script-ch4_5.rpy:205 Однако при таких обстоятельствах я запрещаю "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Однако при таких обстоятельствах я запрещаю разглашать, что она пришла из иного мира." timeout 60.0
        assert "Однако при таких обстоятельствах я запрещаю разглашать, что она пришла из иного мира."
    testcase d_0681:
        description "chapters/4/script-ch4_5.rpy:213 Боюсь, злоумышленники могут использовать её в своих целях."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Боюсь, злоумышленники могут использовать её в своих целях." timeout 60.0
        assert "Боюсь, злоумышленники могут использовать её в своих целях."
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
        description "chapters/4/script-ch4_5.rpy:236 Нелегко, должно быть, вот так вдруг оказаться в другом мире. Прошу вас, не падайте духом."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Нелегко, должно быть, вот так вдруг оказаться в другом мире. Прошу вас, не падайте духом." timeout 60.0
        assert "Нелегко, должно быть, вот так вдруг оказаться в другом мире. Прошу вас, не падайте духом."
    testcase d_0687:
        description "chapters/4/script-ch4_5.rpy:241 Я уверена, однажды и вы, и фамильяр Луизы сможете вернуться домой."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Я уверена, однажды и вы, и фамильяр Луизы сможете вернуться домой." timeout 60.0
        assert "Я уверена, однажды и вы, и фамильяр Луизы сможете вернуться домой."
    testcase d_0688:
        description "chapters/4/script-ch4_5.rpy:248 Как же хорошо. Значит, всё наконец уладилось"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Как же хорошо. Значит, всё наконец уладилось?" timeout 60.0
        assert "Как же хорошо. Значит, всё наконец уладилось?"
    testcase d_0689:
        description "chapters/4/script-ch4_5.rpy:266 Кстати, Луиза, я вызвала тебя ещё по одной причине."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Кстати, Луиза, я вызвала тебя ещё по одной причине." timeout 60.0
        assert "Кстати, Луиза, я вызвала тебя ещё по одной причине."
    testcase d_0690:
        description "chapters/4/script-ch4_5.rpy:271 Что… Неужели?!"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Что… Неужели?!" timeout 60.0
        assert "Что… Неужели?!"
    testcase d_0691:
        description "chapters/4/script-ch4_5.rpy:273 Я-то думала, вы вызвали меня из-за Харуны…"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Я-то думала, вы вызвали меня из-за Харуны…" timeout 60.0
        assert "Я-то думала, вы вызвали меня из-за Харуны…"
    testcase d_0692:
        description "chapters/4/script-ch4_5.rpy:281 Нет. О Харуне я впервые услышала только сегодня."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Нет. О Харуне я впервые услышала только сегодня." timeout 60.0
        assert "Нет. О Харуне я впервые услышала только сегодня."
    testcase d_0693:
        description "chapters/4/script-ch4_5.rpy:286 Дело, о котором я хочу вам рассказать, в некотором смысле весьма серьёзное."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Дело, о котором я хочу вам рассказать, в некотором смысле весьма серьёзное." timeout 60.0
        assert "Дело, о котором я хочу вам рассказать, в некотором смысле весьма серьёзное."
    testcase d_0694:
        description "chapters/4/script-ch4_5.rpy:288 И что это за серьёзная проблема?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "И что это за серьёзная проблема?" timeout 60.0
        assert "И что это за серьёзная проблема?"
    testcase d_0695:
        description "chapters/4/script-ch4_5.rpy:293 Ну вот, Сайто, опять ты за своё! Я же только"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ну вот, Сайто, опять ты за своё! Я же только что сказала, что нельзя обращаться к ней так запросто!" timeout 60.0
        assert "Ну вот, Сайто, опять ты за своё! Я же только что сказала, что нельзя обращаться к ней так запросто!"
    testcase d_0696:
        description "chapters/4/script-ch4_5.rpy:296 Простите, Ваше Величество. За проделки моего"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Простите, Ваше Величество. За проделки моего фамильяра отвечаю я…" timeout 60.0
        assert "Простите, Ваше Величество. За проделки моего фамильяра отвечаю я…"
    testcase d_0697:
        description "chapters/4/script-ch4_5.rpy:304 Всё в порядке, Луиза. Сейчас я всё объясню."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Всё в порядке, Луиза. Сейчас я всё объясню." timeout 60.0
        assert "Всё в порядке, Луиза. Сейчас я всё объясню."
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
        description "chapters/4/script-ch4_5.rpy:314 Тогда позвольте откланяться."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Тогда позвольте откланяться." timeout 60.0
        assert "Тогда позвольте откланяться."
    testcase d_0701:
        description "chapters/4/script-ch4_5.rpy:320 Харуна выглядела немного встревоженной, но обе девушки низко поклонились и в сопровождении придворных покинули зал аудиенций."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Харуна выглядела немного встревоженной, но обе девушки низко поклонились и в сопровождении придворных покинули зал аудиенций." timeout 60.0
        assert "Харуна выглядела немного встревоженной, но обе девушки низко поклонились и в сопровождении придворных покинули зал аудиенций."
    testcase d_0702:
        description "chapters/4/script-ch4_5.rpy:327 Итак, перейдём к главному."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Итак, перейдём к главному." timeout 60.0
        assert "Итак, перейдём к главному."
    testcase d_0703:
        description "chapters/4/script-ch4_5.rpy:335 Луиза, вы с фамильяром уже слышали о таинственном «бомбисте», который в последнее время орудует в наших краях?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Луиза, вы с фамильяром уже слышали о таинственном «бомбисте», который в последнее время орудует в наших краях?" timeout 60.0
        assert "Луиза, вы с фамильяром уже слышали о таинственном «бомбисте», который в последнее время орудует в наших краях?"
    testcase d_0704:
        description "chapters/4/script-ch4_5.rpy:341 Да. На днях напали и на Академию. Мы полагаем, что это дело рук бомбиста."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Да. На днях напали и на Академию. Мы полагаем, что это дело рук бомбиста." timeout 60.0
        assert "Да. На днях напали и на Академию. Мы полагаем, что это дело рук бомбиста."
    testcase d_0705:
        description "chapters/4/script-ch4_5.rpy:344 Вот как… Луиза, ты сама видела преступника?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Вот как… Луиза, ты сама видела преступника?" timeout 60.0
        assert "Вот как… Луиза, ты сама видела преступника?"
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
        description "chapters/4/script-ch4_5.rpy:362 По приметам преступника и местам нападений нам удалось установить, кто мог это быть."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "По приметам преступника и местам нападений нам удалось установить, кто мог это быть." timeout 60.0
        assert "По приметам преступника и местам нападений нам удалось установить, кто мог это быть."
    testcase d_0709:
        description "chapters/4/script-ch4_5.rpy:364 Ну, тогда всё просто. Значит, надо отыскать "
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ну, тогда всё просто. Значит, надо отыскать этого преступника и привести к вам, верно, принцесса?" timeout 60.0
        assert "Ну, тогда всё просто. Значит, надо отыскать этого преступника и привести к вам, верно, принцесса?"
    testcase d_0710:
        description "chapters/4/script-ch4_5.rpy:372 Эй, не торопись с выводами!"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Эй, не торопись с выводами!" timeout 60.0
        assert "Эй, не торопись с выводами!"
    testcase d_0711:
        description "chapters/4/script-ch4_5.rpy:374 Да, в общих чертах фамильяр прав, однако…"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Да, в общих чертах фамильяр прав, однако…" timeout 60.0
        assert "Да, в общих чертах фамильяр прав, однако…"
    testcase d_0712:
        description "chapters/4/script-ch4_5.rpy:382 По описаниям, преступник невысокий, проворный, с ног до головы закутан в плащ с капюшоном."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "По описаниям, преступник невысокий, проворный, с ног до головы закутан в плащ с капюшоном." timeout 60.0
        assert "По описаниям, преступник невысокий, проворный, с ног до головы закутан в плащ с капюшоном."
    testcase d_0713:
        description "chapters/4/script-ch4_5.rpy:387 Поэтому в разведке полагают, что преступник — мальчик небольшого роста."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Поэтому в разведке полагают, что преступник — мальчик небольшого роста." timeout 60.0
        assert "Поэтому в разведке полагают, что преступник — мальчик небольшого роста."
    testcase d_0714:
        description "chapters/4/script-ch4_5.rpy:392 Говорите, мальчик?"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Говорите, мальчик?" timeout 60.0
        assert "Говорите, мальчик?"
    testcase d_0715:
        description "chapters/4/script-ch4_5.rpy:394 Это лишь моё предположение, но, судя по опис"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Это лишь моё предположение, но, судя по описанию, преступником вполне может оказаться женщина." timeout 60.0
        assert "Это лишь моё предположение, но, судя по описанию, преступником вполне может оказаться женщина."
    testcase d_0716:
        description "chapters/4/script-ch4_5.rpy:402 Когда мы задумались, кто из женщин подходит под это описание, нам на ум пришло одно имя."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Когда мы задумались, кто из женщин подходит под это описание, нам на ум пришло одно имя." timeout 60.0
        assert "Когда мы задумались, кто из женщин подходит под это описание, нам на ум пришло одно имя."
    testcase d_0717:
        description "chapters/4/script-ch4_5.rpy:404 Угу-угу."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Угу-угу." timeout 60.0
        assert "Угу-угу."
    testcase d_0718:
        description "chapters/4/script-ch4_5.rpy:412 У нас две зацепки. Первая — взрывы. А вторая… Если это и правда девушка, то с плоской грудью."
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "У нас две зацепки. Первая — взрывы. А вторая… Если это и правда девушка, то с плоской грудью." timeout 60.0
        assert "У нас две зацепки. Первая — взрывы. А вторая… Если это и правда девушка, то с плоской грудью."
    testcase d_0719:
        description "chapters/4/script-ch4_5.rpy:422 Н-нет, Луиза. Я ещё ни слова о тебе не сказала…"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Н-нет, Луиза. Я ещё ни слова о тебе не сказала…" timeout 60.0
        assert "Н-нет, Луиза. Я ещё ни слова о тебе не сказала…"
    testcase d_0720:
        description "chapters/4/script-ch4_5.rpy:427 Ха-ха-ха-ха…!! Да уж, кроме Луизы, и в голову никто не приходит!"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Ха-ха-ха-ха…!! Да уж, кроме Луизы, и в голову никто не приходит!" timeout 60.0
        assert "Ха-ха-ха-ха…!! Да уж, кроме Луизы, и в голову никто не приходит!"
    testcase d_0721:
        description "chapters/4/script-ch4_5.rpy:432 Д-да как ты смеешь называть свою хозяйку преступницей?! Ах ты наглый пёс!"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Д-да как ты смеешь называть свою хозяйку преступницей?! Ах ты наглый пёс!" timeout 60.0
        assert "Д-да как ты смеешь называть свою хозяйку преступницей?! Ах ты наглый пёс!"
    testcase d_0722:
        description "chapters/4/script-ch4_5.rpy:434 Н-нет, Луиза. Успокойся. Давай ещё немного п"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "Н-нет, Луиза. Успокойся. Давай ещё немного подумаем." timeout 60.0
        assert "Н-нет, Луиза. Успокойся. Давай ещё немного подумаем."
    testcase d_0723:
        description "chapters/4/script-ch4_5.rpy:451 Это была не Луиза."
        $ qa_reset_state()
        run Jump("ch4_5_257")
        advance until "Это была не Луиза." timeout 60.0
        assert "Это была не Луиза."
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
        description "chapters/4/script-ch4_5.rpy:486 Что вы сказали? Прошу вас, пусть эта шутка останется между нами."
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "Что вы сказали? Прошу вас, пусть эта шутка останется между нами." timeout 60.0
        assert "Что вы сказали? Прошу вас, пусть эта шутка останется между нами."
    testcase d_0728:
        description "chapters/4/script-ch4_5.rpy:494 Взрывы и плоская грудь. Да во всей Тристании под обе приметы подходит одна Луиза."
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "Взрывы и плоская грудь. Да во всей Тристании под обе приметы подходит одна Луиза." timeout 60.0
        assert "Взрывы и плоская грудь. Да во всей Тристании под обе приметы подходит одна Луиза."
    testcase d_0729:
        description "chapters/4/script-ch4_5.rpy:502 У-ух… А ты ведь со всей силы врезала."
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "У-ух… А ты ведь со всей силы врезала." timeout 60.0
        assert "У-ух… А ты ведь со всей силы врезала."
    testcase d_0730:
        description "chapters/4/script-ch4_5.rpy:507 Х-хватит нести чушь! Ты же в присутствии Её Величества!"
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "Х-хватит нести чушь! Ты же в присутствии Её Величества!" timeout 60.0
        assert "Х-хватит нести чушь! Ты же в присутствии Её Величества!"
    testcase d_0731:
        description "chapters/4/script-ch4_5.rpy:513 Луиза, успокойся. Я тебе верю."
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "Луиза, успокойся. Я тебе верю." timeout 60.0
        assert "Луиза, успокойся. Я тебе верю."
    testcase d_0732:
        description "chapters/4/script-ch4_5.rpy:527 А ещё что-нибудь известно? По одним этим приметам не поймёшь, Луиза это или кто-то другой."
        $ qa_reset_state()
        run Jump("ch4_5_259")
        advance until "А ещё что-нибудь известно? По одним этим приметам не поймёшь, Луиза это или кто-то другой." timeout 60.0
        assert "А ещё что-нибудь известно? По одним этим приметам не поймёшь, Луиза это или кто-то другой."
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
        description "chapters/4/script-ch4_5.rpy:553 Луиза, я прошу тебя и твоего фамильяра расследовать эти нападения и поймать бомбиста."
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Луиза, я прошу тебя и твоего фамильяра расследовать эти нападения и поймать бомбиста." timeout 60.0
        assert "Луиза, я прошу тебя и твоего фамильяра расследовать эти нападения и поймать бомбиста."
    testcase d_0736:
        description "chapters/4/script-ch4_5.rpy:558 Ваше Высочество, к чему просьбы? Вам достаточно приказать!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Ваше Высочество, к чему просьбы? Вам достаточно приказать!" timeout 60.0
        assert "Ваше Высочество, к чему просьбы? Вам достаточно приказать!"
    testcase d_0737:
        description "chapters/4/script-ch4_5.rpy:563 Я, Луиза Франсуаза, третья дочь герцогского дома Ла Вальер, клянусь своей дворянской честью, что приведу бомбиста к Вашему Высочеству!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Я, Луиза Франсуаза, третья дочь герцогского дома Ла Вальер, клянусь своей дворянской честью, что приведу бомбиста к Вашему Высочеству!" timeout 60.0
        assert "Я, Луиза Франсуаза, третья дочь герцогского дома Ла Вальер, клянусь своей дворянской честью, что приведу бомбиста к Вашему Высочеству!"
    testcase d_0738:
        description "chapters/4/script-ch4_5.rpy:568 По правде говоря, Луиза, ты моя подруга, и мне так не хочется поручать тебе столь опасное дело."
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "По правде говоря, Луиза, ты моя подруга, и мне так не хочется поручать тебе столь опасное дело." timeout 60.0
        assert "По правде говоря, Луиза, ты моя подруга, и мне так не хочется поручать тебе столь опасное дело."
    testcase d_0739:
        description "chapters/4/script-ch4_5.rpy:570 Вы слишком добры. Я непременно оправдаю ожид"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Вы слишком добры. Я непременно оправдаю ожидания Вашего Высочества." timeout 60.0
        assert "Вы слишком добры. Я непременно оправдаю ожидания Вашего Высочества."
    testcase d_0740:
        description "chapters/4/script-ch4_5.rpy:578 Принцесса, ждите от нас добрых вестей!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Принцесса, ждите от нас добрых вестей!" timeout 60.0
        assert "Принцесса, ждите от нас добрых вестей!"
    testcase d_0741:
        description "chapters/4/script-ch4_5.rpy:583 Как приятно это слышать! Луиза, я верю в тебя и твоего фамильяра."
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Как приятно это слышать! Луиза, я верю в тебя и твоего фамильяра." timeout 60.0
        assert "Как приятно это слышать! Луиза, я верю в тебя и твоего фамильяра."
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
        description "chapters/4/script-ch4_5.rpy:610 Вот уж точно, помяни чёрта — и он тут как тут!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Вот уж точно, помяни чёрта — и он тут как тут!" timeout 60.0
        assert "Вот уж точно, помяни чёрта — и он тут как тут!"
    testcase d_0747:
        description "chapters/4/script-ch4_5.rpy:615 Ха, только этого и ждала! Идём, Сайто! Ваше Высочество, скорее в укрытие!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Ха, только этого и ждала! Идём, Сайто! Ваше Высочество, скорее в укрытие!" timeout 60.0
        assert "Ха, только этого и ждала! Идём, Сайто! Ваше Высочество, скорее в укрытие!"
    testcase d_0748:
        description "chapters/4/script-ch4_5.rpy:621 ……!?"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "……!?" timeout 60.0
        assert "……!?"
    testcase d_0749:
        description "chapters/4/script-ch4_5.rpy:630 Луиза, пообещай мне, что не станешь рисковать понапрасну."
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Луиза, пообещай мне, что не станешь рисковать понапрасну." timeout 60.0
        assert "Луиза, пообещай мне, что не станешь рисковать понапрасну."
    testcase d_0750:
        description "chapters/4/script-ch4_5.rpy:635 Конечно! Скорее, вглубь дворца!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Конечно! Скорее, вглубь дворца!" timeout 60.0
        assert "Конечно! Скорее, вглубь дворца!"
    testcase d_0751:
        description "chapters/4/script-ch4_5.rpy:640 Дерф, теперь наш выход."
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Дерф, теперь наш выход." timeout 60.0
        assert "Дерф, теперь наш выход."
    testcase d_0752:
        description "chapters/4/script-ch4_5.rpy:646 Вот это настрой, напарник! Только смотри в оба!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Вот это настрой, напарник! Только смотри в оба!" timeout 60.0
        assert "Вот это настрой, напарник! Только смотри в оба!"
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
        description "chapters/4/script-ch4_5.rpy:661 Ух, этот бомбист… Ну погоди, я тебя обязательно поймаю!"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "Ух, этот бомбист… Ну погоди, я тебя обязательно поймаю!" timeout 60.0
        assert "Ух, этот бомбист… Ну погоди, я тебя обязательно поймаю!"
    testcase d_0756:
        description "chapters/4/script-ch4_6.rpy:54 Чёрт… Да куда же она делась? Нигде не видно."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Чёрт… Да куда же она делась? Нигде не видно." timeout 60.0
        assert "Чёрт… Да куда же она делась? Нигде не видно."
    testcase d_0757:
        description "chapters/4/script-ch4_6.rpy:60 Для начала надо бы глянуть, где рвануло, а?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Для начала надо бы глянуть, где рвануло, а?" timeout 60.0
        assert "Для начала надо бы глянуть, где рвануло, а?"
    testcase d_0758:
        description "chapters/4/script-ch4_6.rpy:67 …Сайто, я же говорю, не туда! Хватит нестись сломя голову куда попало! Ха… ха…"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Сайто, я же говорю, не туда! Хватит нестись сломя голову куда попало! Ха… ха…" timeout 60.0
        assert "…Сайто, я же говорю, не туда! Хватит нестись сломя голову куда попало! Ха… ха…"
    testcase d_0759:
        description "chapters/4/script-ch4_6.rpy:74 Думал, она убежала в эту сторону."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Думал, она убежала в эту сторону." timeout 60.0
        assert "Думал, она убежала в эту сторону."
    testcase d_0760:
        description "chapters/4/script-ch4_6.rpy:78 Ха-ха-ха… Право, преклоняюсь перед вашим рвением."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Ха-ха-ха… Право, преклоняюсь перед вашим рвением." timeout 60.0
        assert "Ха-ха-ха… Право, преклоняюсь перед вашим рвением."
    testcase d_0761:
        description "chapters/4/script-ch4_6.rpy:83 Напарник, она на крыше."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Напарник, она на крыше." timeout 60.0
        assert "Напарник, она на крыше."
    testcase d_0762:
        description "chapters/4/script-ch4_6.rpy:98 Что!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Что!" timeout 60.0
        assert "Что!"
    testcase d_0763:
        description "chapters/4/script-ch4_6.rpy:100 Вот она! Это всё из-за неё я…"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Вот она! Это всё из-за неё я…" timeout 60.0
        assert "Вот она! Это всё из-за неё я…"
    testcase d_0764:
        description "chapters/4/script-ch4_6.rpy:103 Осторожнее, вы двое. Она куда опаснее, чем кажется. Подумаете, мол, всего-то девчонка, — жизнью поплатитесь."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Осторожнее, вы двое. Она куда опаснее, чем кажется. Подумаете, мол, всего-то девчонка, — жизнью поплатитесь." timeout 60.0
        assert "Осторожнее, вы двое. Она куда опаснее, чем кажется. Подумаете, мол, всего-то девчонка, — жизнью поплатитесь."
    testcase d_0765:
        description "chapters/4/script-ch4_6.rpy:106 Да уж, я и сам догадываюсь."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да уж, я и сам догадываюсь." timeout 60.0
        assert "Да уж, я и сам догадываюсь."
    testcase d_0766:
        description "chapters/4/script-ch4_6.rpy:109 К-конечно!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "К-конечно!" timeout 60.0
        assert "К-конечно!"
    testcase d_0767:
        description "chapters/4/script-ch4_6.rpy:126 …Ты боишься, Луиза?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Ты боишься, Луиза?" timeout 60.0
        assert "…Ты боишься, Луиза?"
    testcase d_0768:
        description "chapters/4/script-ch4_6.rpy:128 …Угу. …Я в порядке."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Угу. …Я в порядке." timeout 60.0
        assert "…Угу. …Я в порядке."
    testcase d_0769:
        description "chapters/4/script-ch4_6.rpy:133 Если ты… Если ты меня защитишь, Сайто, мне нечего бояться."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Если ты… Если ты меня защитишь, Сайто, мне нечего бояться." timeout 60.0
        assert "Если ты… Если ты меня защитишь, Сайто, мне нечего бояться."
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
        description "chapters/4/script-ch4_6.rpy:147 Напарник, она атакует!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Напарник, она атакует!" timeout 60.0
        assert "Напарник, она атакует!"
    testcase d_0773:
        description "chapters/4/script-ch4_6.rpy:152 Её бомбы ведь не магические. Ты с ними справишься? Их же не поглотишь, как обычное заклинание, да?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Её бомбы ведь не магические. Ты с ними справишься? Их же не поглотишь, как обычное заклинание, да?" timeout 60.0
        assert "Её бомбы ведь не магические. Ты с ними справишься? Их же не поглотишь, как обычное заклинание, да?"
    testcase d_0774:
        description "chapters/4/script-ch4_6.rpy:155 Напарник, ты парень шустрый. Запутай её, а барышня тем временем ударит заклинанием. Другого выхода нет."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Напарник, ты парень шустрый. Запутай её, а барышня тем временем ударит заклинанием. Другого выхода нет." timeout 60.0
        assert "Напарник, ты парень шустрый. Запутай её, а барышня тем временем ударит заклинанием. Другого выхода нет."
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
        description "chapters/4/script-ch4_6.rpy:206 …Получай!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Получай!!" timeout 60.0
        assert "…Получай!!"
    testcase d_0782:
        description "chapters/4/script-ch4_6.rpy:210 Луиза, бомба! Прячься!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Луиза, бомба! Прячься!" timeout 60.0
        assert "Луиза, бомба! Прячься!"
    testcase d_0783:
        description "chapters/4/script-ch4_6.rpy:226 А-а-а!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "А-а-а!!" timeout 60.0
        assert "А-а-а!!"
    testcase d_0784:
        description "chapters/4/script-ch4_6.rpy:229 А-ах…!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "А-ах…!!" timeout 60.0
        assert "А-ах…!!"
    testcase d_0785:
        description "chapters/4/script-ch4_6.rpy:232 Чёрт… Так это чтобы нас ослепить?! Она удирает!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Чёрт… Так это чтобы нас ослепить?! Она удирает!" timeout 60.0
        assert "Чёрт… Так это чтобы нас ослепить?! Она удирает!"
    testcase d_0786:
        description "chapters/4/script-ch4_6.rpy:235 Глаза слепит… Ничего не вижу!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Глаза слепит… Ничего не вижу!!" timeout 60.0
        assert "Глаза слепит… Ничего не вижу!!"
    testcase d_0787:
        description "chapters/4/script-ch4_6.rpy:238 Ух… А-а-ах!!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Ух… А-а-ах!!" timeout 60.0
        assert "Ух… А-а-ах!!"
    testcase d_0788:
        description "chapters/4/script-ch4_6.rpy:262 Да что ж такое! Мы её почти поймали! В следующий раз она от меня не уйдёт!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да что ж такое! Мы её почти поймали! В следующий раз она от меня не уйдёт!" timeout 60.0
        assert "Да что ж такое! Мы её почти поймали! В следующий раз она от меня не уйдёт!"
    testcase d_0789:
        description "chapters/4/script-ch4_6.rpy:269 Ну погоди!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Ну погоди!" timeout 60.0
        assert "Ну погоди!"
    testcase d_0790:
        description "chapters/4/script-ch4_6.rpy:272 Вот поймаю её, и за все унижения она мне сторицей заплатит!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Вот поймаю её, и за все унижения она мне сторицей заплатит!" timeout 60.0
        assert "Вот поймаю её, и за все унижения она мне сторицей заплатит!"
    testcase d_0791:
        description "chapters/4/script-ch4_6.rpy:281 Луиза, ты не ранена?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Луиза, ты не ранена?" timeout 60.0
        assert "Луиза, ты не ранена?"
    testcase d_0792:
        description "chapters/4/script-ch4_6.rpy:286 А…?! …Нет, я в порядке."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "А…?! …Нет, я в порядке." timeout 60.0
        assert "А…?! …Нет, я в порядке."
    testcase d_0793:
        description "chapters/4/script-ch4_6.rpy:291 Понятно… Тогда возвращаемся во дворец и докл"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Понятно… Тогда возвращаемся во дворец и докладываем принцессе." timeout 60.0
        assert "Понятно… Тогда возвращаемся во дворец и докладываем принцессе."
    testcase d_0794:
        description "chapters/4/script-ch4_6.rpy:296 Да, давай."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да, давай." timeout 60.0
        assert "Да, давай."
    testcase d_0795:
        description "chapters/4/script-ch4_6.rpy:301 Похоже, вернёмся целыми и невредимыми. Молодец, напарник. И ты, барышня, тоже."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Похоже, вернёмся целыми и невредимыми. Молодец, напарник. И ты, барышня, тоже." timeout 60.0
        assert "Похоже, вернёмся целыми и невредимыми. Молодец, напарник. И ты, барышня, тоже."
    testcase d_0796:
        description "chapters/4/script-ch4_6.rpy:306 Да… ты снова выручил, Дерф."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да… ты снова выручил, Дерф." timeout 60.0
        assert "Да… ты снова выручил, Дерф."
    testcase d_0797:
        description "chapters/4/script-ch4_6.rpy:309 Можешь на меня положиться."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Можешь на меня положиться." timeout 60.0
        assert "Можешь на меня положиться."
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
        description "chapters/4/script-ch4_6.rpy:330 …Я… Нет, в общем… Я возвращаюсь во дворец."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Я… Нет, в общем… Я возвращаюсь во дворец." timeout 60.0
        assert "…Я… Нет, в общем… Я возвращаюсь во дворец."
    testcase d_0801:
        description "chapters/4/script-ch4_6.rpy:335 Что ж, пойдём обратно."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Что ж, пойдём обратно." timeout 60.0
        assert "Что ж, пойдём обратно."
    testcase d_0802:
        description "chapters/4/script-ch4_6.rpy:360 Понятно. И всё же благодаря вам на этот раз "
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Понятно. И всё же благодаря вам на этот раз удалось отбить нападение." timeout 60.0
        assert "Понятно. И всё же благодаря вам на этот раз удалось отбить нападение."
    testcase d_0803:
        description "chapters/4/script-ch4_6.rpy:363 Позвольте поблагодарить вас от имени горожан."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Позвольте поблагодарить вас от имени горожан." timeout 60.0
        assert "Позвольте поблагодарить вас от имени горожан."
    testcase d_0804:
        description "chapters/4/script-ch4_6.rpy:369 Что вы, мы не заслужили такой похвалы."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Что вы, мы не заслужили такой похвалы." timeout 60.0
        assert "Что вы, мы не заслужили такой похвалы."
    testcase d_0805:
        description "chapters/4/script-ch4_6.rpy:374 Останьтесь на ночь во дворце. Отдохните как "
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Останьтесь на ночь во дворце. Отдохните как следует с дороги." timeout 60.0
        assert "Останьтесь на ночь во дворце. Отдохните как следует с дороги."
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
        description "chapters/4/script-ch4_6.rpy:393 Не стоит благодарности, Луиза."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Не стоит благодарности, Луиза." timeout 60.0
        assert "Не стоит благодарности, Луиза."
    testcase d_0809:
        description "chapters/4/script-ch4_6.rpy:398 По своей глупости я подвергла опасности даже собственную подругу. Позволь мне хоть так загладить свою вину."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "По своей глупости я подвергла опасности даже собственную подругу. Позволь мне хоть так загладить свою вину." timeout 60.0
        assert "По своей глупости я подвергла опасности даже собственную подругу. Позволь мне хоть так загладить свою вину."
    testcase d_0810:
        description "chapters/4/script-ch4_6.rpy:403 Мы сами так решили, принцесса. Я ни разу не подумала, что вы в чём-то виноваты."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Мы сами так решили, принцесса. Я ни разу не подумала, что вы в чём-то виноваты." timeout 60.0
        assert "Мы сами так решили, принцесса. Я ни разу не подумала, что вы в чём-то виноваты."
    testcase d_0811:
        description "chapters/4/script-ch4_6.rpy:408 Мм… Спасибо, Луиза."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Мм… Спасибо, Луиза." timeout 60.0
        assert "Мм… Спасибо, Луиза."
    testcase d_0812:
        description "chapters/4/script-ch4_6.rpy:411 А теперь прошу меня извинить. После всего случившегося мне ещё о многом нужно позаботиться."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "А теперь прошу меня извинить. После всего случившегося мне ещё о многом нужно позаботиться." timeout 60.0
        assert "А теперь прошу меня извинить. После всего случившегося мне ещё о многом нужно позаботиться."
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
        description "chapters/4/script-ch4_6.rpy:440 Ну как вы? Обе целы?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Ну как вы? Обе целы?" timeout 60.0
        assert "Ну как вы? Обе целы?"
    testcase d_0816:
        description "chapters/4/script-ch4_6.rpy:446 Да. Дворцовые стражники отвели нас в безопасное место."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да. Дворцовые стражники отвели нас в безопасное место." timeout 60.0
        assert "Да. Дворцовые стражники отвели нас в безопасное место."
    testcase d_0817:
        description "chapters/4/script-ch4_6.rpy:453 Хирага-кун, ты в порядке?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Хирага-кун, ты в порядке?" timeout 60.0
        assert "Хирага-кун, ты в порядке?"
    testcase d_0818:
        description "chapters/4/script-ch4_6.rpy:458 Всё хорошо. Пара царапин от силы."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Всё хорошо. Пара царапин от силы." timeout 60.0
        assert "Всё хорошо. Пара царапин от силы."
    testcase d_0819:
        description "chapters/4/script-ch4_6.rpy:467 Хорошо хоть, Харуна, что дело было не в тебе."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Хорошо хоть, Харуна, что дело было не в тебе." timeout 60.0
        assert "Хорошо хоть, Харуна, что дело было не в тебе."
    testcase d_0820:
        description "chapters/4/script-ch4_6.rpy:473 Спасибо, Луиза-сан. Позвольте мне хотя бы поблагодарить вас."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Спасибо, Луиза-сан. Позвольте мне хотя бы поблагодарить вас." timeout 60.0
        assert "Спасибо, Луиза-сан. Позвольте мне хотя бы поблагодарить вас."
    testcase d_0821:
        description "chapters/4/script-ch4_6.rpy:478 Да ладно, не бери в голову. Теперь ни у Академии, ни у дворца к Харуне вопросов нет."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да ладно, не бери в голову. Теперь ни у Академии, ни у дворца к Харуне вопросов нет." timeout 60.0
        assert "Да ладно, не бери в голову. Теперь ни у Академии, ни у дворца к Харуне вопросов нет."
    testcase d_0822:
        description "chapters/4/script-ch4_6.rpy:483 Но осталась ещё одна проблема."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Но осталась ещё одна проблема." timeout 60.0
        assert "Но осталась ещё одна проблема."
    testcase d_0823:
        description "chapters/4/script-ch4_6.rpy:490 А? А что ещё?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "А? А что ещё?" timeout 60.0
        assert "А? А что ещё?"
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
        description "chapters/4/script-ch4_6.rpy:507 Скажу прямо — деньги. Пусть она и простолюдинка, у нас теперь на одну девушку больше. Тех денег, что я получаю на жизнь, нам точно не хватит."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Скажу прямо — деньги. Пусть она и простолюдинка, у нас теперь на одну девушку больше. Тех денег, что я получаю на жизнь, нам точно не хватит." timeout 60.0
        assert "Скажу прямо — деньги. Пусть она и простолюдинка, у нас теперь на одну девушку больше. Тех денег, что я получаю на жизнь, нам точно не хватит."
    testcase d_0827:
        description "chapters/4/script-ch4_6.rpy:514 Вот как? А обо мне вы так не заботились, госпожа."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Вот как? А обо мне вы так не заботились, госпожа." timeout 60.0
        assert "Вот как? А обо мне вы так не заботились, госпожа."
    testcase d_0828:
        description "chapters/4/script-ch4_6.rpy:519 Ой, ты, кажется, что-то путаешь. Ты ведь мой фамильяр. Конечно, с тобой всё иначе."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Ой, ты, кажется, что-то путаешь. Ты ведь мой фамильяр. Конечно, с тобой всё иначе." timeout 60.0
        assert "Ой, ты, кажется, что-то путаешь. Ты ведь мой фамильяр. Конечно, с тобой всё иначе."
    testcase d_0829:
        description "chapters/4/script-ch4_6.rpy:529 Я твоя хозяйка и обязана тебя содержать. С этим всё ясно. А вот Харуна…"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Я твоя хозяйка и обязана тебя содержать. С этим всё ясно. А вот Харуна…" timeout 60.0
        assert "Я твоя хозяйка и обязана тебя содержать. С этим всё ясно. А вот Харуна…"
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
        description "chapters/4/script-ch4_6.rpy:552 А я придумала! Харуна-сан, не хотите вместе с нами прислуживать за столом в Академии?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "А я придумала! Харуна-сан, не хотите вместе с нами прислуживать за столом в Академии?" timeout 60.0
        assert "А я придумала! Харуна-сан, не хотите вместе с нами прислуживать за столом в Академии?"
    testcase d_0833:
        description "chapters/4/script-ch4_6.rpy:558 О…! Точно! Как же я сам не додумался!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "О…! Точно! Как же я сам не додумался!" timeout 60.0
        assert "О…! Точно! Как же я сам не додумался!"
    testcase d_0834:
        description "chapters/4/script-ch4_6.rpy:583 Харуна! По-моему, это отличная идея!"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Харуна! По-моему, это отличная идея!" timeout 60.0
        assert "Харуна! По-моему, это отличная идея!"
    testcase d_0835:
        description "chapters/4/script-ch4_6.rpy:589 Сайто, а ты-то чему так радуешься?"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Сайто, а ты-то чему так радуешься?" timeout 60.0
        assert "Сайто, а ты-то чему так радуешься?"
    testcase d_0836:
        description "chapters/4/script-ch4_6.rpy:594 Я. Вовсе. Не. Радуюсь."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Я. Вовсе. Не. Радуюсь." timeout 60.0
        assert "Я. Вовсе. Не. Радуюсь."
    testcase d_0837:
        description "chapters/4/script-ch4_6.rpy:598 …Хмф."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "…Хмф." timeout 60.0
        assert "…Хмф."
    testcase d_0838:
        description "chapters/4/script-ch4_6.rpy:608 М-м… Просто дома за меня всё делали родители. Даже не знаю, будет ли от меня толк…"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "М-м… Просто дома за меня всё делали родители. Даже не знаю, будет ли от меня толк…" timeout 60.0
        assert "М-м… Просто дома за меня всё делали родители. Даже не знаю, будет ли от меня толк…"
    testcase d_0839:
        description "chapters/4/script-ch4_6.rpy:614 Не беспокойтесь. У нас все очень добрые и отзывчивые. Вам всё покажут и объяснят по порядку."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Не беспокойтесь. У нас все очень добрые и отзывчивые. Вам всё покажут и объяснят по порядку." timeout 60.0
        assert "Не беспокойтесь. У нас все очень добрые и отзывчивые. Вам всё покажут и объяснят по порядку."
    testcase d_0840:
        description "chapters/4/script-ch4_6.rpy:619 Если надумаете, Харуна-сан, скажите мне. Можно в любое время."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Если надумаете, Харуна-сан, скажите мне. Можно в любое время." timeout 60.0
        assert "Если надумаете, Харуна-сан, скажите мне. Можно в любое время."
    testcase d_0841:
        description "chapters/4/script-ch4_6.rpy:623 Да… Спасибо."
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "Да… Спасибо." timeout 60.0
        assert "Да… Спасибо."
    testcase d_0842:
        description "chapters/4/script-ch4_6.rpy:705 Сиеста сказала, что Луиза здесь. Сколько же "
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Сиеста сказала, что Луиза здесь. Сколько же тут книг!" timeout 60.0
        assert "Сиеста сказала, что Луиза здесь. Сколько же тут книг!"
    testcase d_0843:
        description "chapters/4/script-ch4_6.rpy:710 Луиза! Ты тут?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Луиза! Ты тут?" timeout 60.0
        assert "Луиза! Ты тут?"
    testcase d_0844:
        description "chapters/4/script-ch4_6.rpy:722 Ну, Сайто! В библиотеке полагается вести себя тихо. Это же элементарная вежливость."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Ну, Сайто! В библиотеке полагается вести себя тихо. Это же элементарная вежливость." timeout 60.0
        assert "Ну, Сайто! В библиотеке полагается вести себя тихо. Это же элементарная вежливость."
    testcase d_0845:
        description "chapters/4/script-ch4_6.rpy:728 А, прости. Ого, какая стопка! Ты что, всё это читаешь?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "А, прости. Ого, какая стопка! Ты что, всё это читаешь?" timeout 60.0
        assert "А, прости. Ого, какая стопка! Ты что, всё это читаешь?"
    testcase d_0846:
        description "chapters/4/script-ch4_6.rpy:733 Это книги о магии. Здесь есть и редкие рукописи. Самые древние восходят ещё к преданиям об Основателе Бримире Вальтори."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Это книги о магии. Здесь есть и редкие рукописи. Самые древние восходят ещё к преданиям об Основателе Бримире Вальтори." timeout 60.0
        assert "Это книги о магии. Здесь есть и редкие рукописи. Самые древние восходят ещё к преданиям об Основателе Бримире Вальтори."
    testcase d_0847:
        description "chapters/4/script-ch4_6.rpy:736 Читать их можно только с разрешения дворца. Мне его дала принцесса."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Читать их можно только с разрешения дворца. Мне его дала принцесса." timeout 60.0
        assert "Читать их можно только с разрешения дворца. Мне его дала принцесса."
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
        description "chapters/4/script-ch4_6.rpy:748 Сила, с которой человеку не совладать."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Сила, с которой человеку не совладать." timeout 60.0
        assert "Сила, с которой человеку не совладать."
    testcase d_0851:
        description "chapters/4/script-ch4_6.rpy:753 Просто мне как-то не по себе. Стоит остаться одной… и сразу становится тревожно."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Просто мне как-то не по себе. Стоит остаться одной… и сразу становится тревожно." timeout 60.0
        assert "Просто мне как-то не по себе. Стоит остаться одной… и сразу становится тревожно."
    testcase d_0852:
        description "chapters/4/script-ch4_6.rpy:756 Ведь это же страшно… Моя магия пока несовершенна, и я даже толком не знаю, что она собой представляет."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Ведь это же страшно… Моя магия пока несовершенна, и я даже толком не знаю, что она собой представляет." timeout 60.0
        assert "Ведь это же страшно… Моя магия пока несовершенна, и я даже толком не знаю, что она собой представляет."
    testcase d_0853:
        description "chapters/4/script-ch4_6.rpy:761 Я надеялась вычитать хоть что-нибудь новое… А в итоге вообще ничегошеньки не поняла."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Я надеялась вычитать хоть что-нибудь новое… А в итоге вообще ничегошеньки не поняла." timeout 60.0
        assert "Я надеялась вычитать хоть что-нибудь новое… А в итоге вообще ничегошеньки не поняла."
    testcase d_0854:
        description "chapters/4/script-ch4_6.rpy:776 Луиза, ты ведь ко всему так серьёзно подходишь."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Луиза, ты ведь ко всему так серьёзно подходишь." timeout 60.0
        assert "Луиза, ты ведь ко всему так серьёзно подходишь."
    testcase d_0855:
        description "chapters/4/script-ch4_6.rpy:777 О? Это плохо?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "О? Это плохо?" timeout 60.0
        assert "О? Это плохо?"
    testcase d_0856:
        description "chapters/4/script-ch4_6.rpy:784 Нет, мне до тебя далеко. Э-э, погоди, я не о том…"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Нет, мне до тебя далеко. Э-э, погоди, я не о том…" timeout 60.0
        assert "Нет, мне до тебя далеко. Э-э, погоди, я не о том…"
    testcase d_0857:
        description "chapters/4/script-ch4_6.rpy:787 Просто когда ты чем-то увлечена, ты совсем другая, чем когда мы с тобой вдвоём."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Просто когда ты чем-то увлечена, ты совсем другая, чем когда мы с тобой вдвоём." timeout 60.0
        assert "Просто когда ты чем-то увлечена, ты совсем другая, чем когда мы с тобой вдвоём."
    testcase d_0858:
        description "chapters/4/script-ch4_6.rpy:786 Честно?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0859:
        description "chapters/4/script-ch4_6.rpy:808 Если бы я могла на этом успокоиться… Нет, не могу."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Если бы я могла на этом успокоиться… Нет, не могу." timeout 60.0
        assert "Если бы я могла на этом успокоиться… Нет, не могу."
    testcase d_0860:
        description "chapters/4/script-ch4_6.rpy:811 Откуда взялась эта сила и куда она меня ведёт… Самой мне в этом ни за что не разобраться."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Откуда взялась эта сила и куда она меня ведёт… Самой мне в этом ни за что не разобраться." timeout 60.0
        assert "Откуда взялась эта сила и куда она меня ведёт… Самой мне в этом ни за что не разобраться."
    testcase d_0861:
        description "chapters/4/script-ch4_6.rpy:814 Иногда я думаю… А вдруг я вовсе не управляю Пустотой…"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Иногда я думаю… А вдруг я вовсе не управляю Пустотой…" timeout 60.0
        assert "Иногда я думаю… А вдруг я вовсе не управляю Пустотой…"
    testcase d_0862:
        description "chapters/4/script-ch4_6.rpy:819 Вдруг это она играет мной?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Вдруг это она играет мной?" timeout 60.0
        assert "Вдруг это она играет мной?"
    testcase d_0863:
        description "chapters/4/script-ch4_6.rpy:827 Если уж речь о книгах, может, стоит посовето"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Если уж речь о книгах, может, стоит посоветоваться с Табитой?" timeout 60.0
        assert "Если уж речь о книгах, может, стоит посоветоваться с Табитой?"
    testcase d_0864:
        description "chapters/4/script-ch4_6.rpy:836 Табита… А ведь и правда! Скажу ей, что ищу книги об Основателе Бримире. Может, она что-нибудь подскажет."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Табита… А ведь и правда! Скажу ей, что ищу книги об Основателе Бримире. Может, она что-нибудь подскажет." timeout 60.0
        assert "Табита… А ведь и правда! Скажу ей, что ищу книги об Основателе Бримире. Может, она что-нибудь подскажет."
    testcase d_0865:
        description "chapters/4/script-ch4_6.rpy:840 Ну да, не скажешь же ты Табите, что изучаешь силу Пустоты."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Ну да, не скажешь же ты Табите, что изучаешь силу Пустоты." timeout 60.0
        assert "Ну да, не скажешь же ты Табите, что изучаешь силу Пустоты."
    testcase d_0866:
        description "chapters/4/script-ch4_6.rpy:841 Да, конечно… Ну да ладно. Вернёмся в Академи"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Да, конечно… Ну да ладно. Вернёмся в Академию — спрошу у неё совета." timeout 60.0
        assert "Да, конечно… Ну да ладно. Вернёмся в Академию — спрошу у неё совета."
    testcase d_0867:
        description "chapters/4/script-ch4_6.rpy:853 Ты же завтра начнёшь искать бомбиста?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Ты же завтра начнёшь искать бомбиста?" timeout 60.0
        assert "Ты же завтра начнёшь искать бомбиста?"
    testcase d_0868:
        description "chapters/4/script-ch4_6.rpy:856 Ты с этими книгами по магии тоже не переусердствуй, а то надолго тебя не хватит."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Ты с этими книгами по магии тоже не переусердствуй, а то надолго тебя не хватит." timeout 60.0
        assert "Ты с этими книгами по магии тоже не переусердствуй, а то надолго тебя не хватит."
    testcase d_0869:
        description "chapters/4/script-ch4_6.rpy:857 Знаю, знаю."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Знаю, знаю." timeout 60.0
        assert "Знаю, знаю."
    testcase d_0870:
        description "chapters/4/script-ch4_6.rpy:864 А мне, пожалуй, стоит поучиться у тебя упорству. Я ведь не могу только и делать, что махать мечом."
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "А мне, пожалуй, стоит поучиться у тебя упорству. Я ведь не могу только и делать, что махать мечом." timeout 60.0
        assert "А мне, пожалуй, стоит поучиться у тебя упорству. Я ведь не могу только и делать, что махать мечом."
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
        description "chapters/4/script-ch4_6.rpy:893 Ну чего ещё?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "Ну чего ещё?" timeout 60.0
        assert "Ну чего ещё?"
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
        description "chapters/4/script-ch4_6.rpy:937 …Ой, Сайто-сан! Заходите, не стесняйтесь!"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "…Ой, Сайто-сан! Заходите, не стесняйтесь!" timeout 60.0
        assert "…Ой, Сайто-сан! Заходите, не стесняйтесь!"
    testcase d_0879:
        description "chapters/4/script-ch4_6.rpy:952 П-простите, Сайто-сан, что я сегодня увязалась за вами без спросу."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "П-простите, Сайто-сан, что я сегодня увязалась за вами без спросу." timeout 60.0
        assert "П-простите, Сайто-сан, что я сегодня увязалась за вами без спросу."
    testcase d_0880:
        description "chapters/4/script-ch4_6.rpy:958 Д-да ладно, дело прошлое. Не переживай. Хотя ты меня, конечно, удивила."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Д-да ладно, дело прошлое. Не переживай. Хотя ты меня, конечно, удивила." timeout 60.0
        assert "Д-да ладно, дело прошлое. Не переживай. Хотя ты меня, конечно, удивила."
    testcase d_0881:
        description "chapters/4/script-ch4_6.rpy:963 Когда появился бомбист, я уж и не знала, чем всё кончится."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Когда появился бомбист, я уж и не знала, чем всё кончится." timeout 60.0
        assert "Когда появился бомбист, я уж и не знала, чем всё кончится."
    testcase d_0882:
        description "chapters/4/script-ch4_6.rpy:968 Сайто-сан, я так рада, что вы одолели бомбиста и вернулись целым и невредимым."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Сайто-сан, я так рада, что вы одолели бомбиста и вернулись целым и невредимым." timeout 60.0
        assert "Сайто-сан, я так рада, что вы одолели бомбиста и вернулись целым и невредимым."
    testcase d_0883:
        description "chapters/4/script-ch4_6.rpy:973 Знаете, даже когда нас отвели в безопасное место, я всё молилась, чтобы с вами ничего не случилось."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Знаете, даже когда нас отвели в безопасное место, я всё молилась, чтобы с вами ничего не случилось." timeout 60.0
        assert "Знаете, даже когда нас отвели в безопасное место, я всё молилась, чтобы с вами ничего не случилось."
    testcase d_0884:
        description "chapters/4/script-ch4_6.rpy:978 Да ты меня прямо в краску вгоняешь…"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Да ты меня прямо в краску вгоняешь…" timeout 60.0
        assert "Да ты меня прямо в краску вгоняешь…"
    testcase d_0885:
        description "chapters/4/script-ch4_6.rpy:983 Так мадемуазель Вальер и правда лично знакома с Её Величеством."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Так мадемуазель Вальер и правда лично знакома с Её Величеством." timeout 60.0
        assert "Так мадемуазель Вальер и правда лично знакома с Её Величеством."
    testcase d_0886:
        description "chapters/4/script-ch4_6.rpy:988 Ага, я тоже поначалу удивился. Оказывается, в детстве они вместе играли."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Ага, я тоже поначалу удивился. Оказывается, в детстве они вместе играли." timeout 60.0
        assert "Ага, я тоже поначалу удивился. Оказывается, в детстве они вместе играли."
    testcase d_0887:
        description "chapters/4/script-ch4_6.rpy:988 Знаете, я всё думаю. Почему же я родилась пр"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Знаете, я всё думаю. Почему же я родилась простолюдинкой?" timeout 60.0
        assert "Знаете, я всё думаю. Почему же я родилась простолюдинкой?"
    testcase d_0888:
        description "chapters/4/script-ch4_6.rpy:998 Разве не странно, что место человека в общес"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Разве не странно, что место человека в обществе определено уже при рождении?" timeout 60.0
        assert "Разве не странно, что место человека в обществе определено уже при рождении?"
    testcase d_0889:
        description "chapters/4/script-ch4_6.rpy:1003 Нет, я понимаю, что мне не полагается говори"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Нет, я понимаю, что мне не полагается говорить такое." timeout 60.0
        assert "Нет, я понимаю, что мне не полагается говорить такое."
    testcase d_0890:
        description "chapters/4/script-ch4_6.rpy:1013 Но, может, именно поэтому меня так и тянет к вам, Сайто-сан."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Но, может, именно поэтому меня так и тянет к вам, Сайто-сан." timeout 60.0
        assert "Но, может, именно поэтому меня так и тянет к вам, Сайто-сан."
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
        description "chapters/4/script-ch4_6.rpy:1026 Мы привыкли думать, что так заведено, и не решаемся ничего менять. А вас это ничуть не останавливает. Я вами восхищаюсь."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Мы привыкли думать, что так заведено, и не решаемся ничего менять. А вас это ничуть не останавливает. Я вами восхищаюсь." timeout 60.0
        assert "Мы привыкли думать, что так заведено, и не решаемся ничего менять. А вас это ничуть не останавливает. Я вами восхищаюсь."
    testcase d_0894:
        description "chapters/4/script-ch4_6.rpy:1031 Да. Конечно, так и есть."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Да. Конечно, так и есть." timeout 60.0
        assert "Да. Конечно, так и есть."
    testcase d_0895:
        description "chapters/4/script-ch4_6.rpy:1056 Да брось, Сиеста. Ты меня переоцениваешь."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Да брось, Сиеста. Ты меня переоцениваешь." timeout 60.0
        assert "Да брось, Сиеста. Ты меня переоцениваешь."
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
        description "chapters/4/script-ch4_6.rpy:1069 Скорее уж я просто не знаю, как у вас тут принято себя вести."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Скорее уж я просто не знаю, как у вас тут принято себя вести." timeout 60.0
        assert "Скорее уж я просто не знаю, как у вас тут принято себя вести."
    testcase d_0899:
        description "chapters/4/script-ch4_6.rpy:1074 Не знаете, как у нас принято…?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Не знаете, как у нас принято…?" timeout 60.0
        assert "Не знаете, как у нас принято…?"
    testcase d_0900:
        description "chapters/4/script-ch4_6.rpy:1084 В моём мире это, пожалуй, обычное дело. Кое-"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "В моём мире это, пожалуй, обычное дело. Кое-где ещё сохранились сословия, но большинство людей живут так же, как я." timeout 60.0
        assert "В моём мире это, пожалуй, обычное дело. Кое-где ещё сохранились сословия, но большинство людей живут так же, как я."
    testcase d_0901:
        description "chapters/4/script-ch4_6.rpy:1089 Правда…? Вот бы и мне родиться в вашем мире,"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Правда…? Вот бы и мне родиться в вашем мире, Сайто-сан. Наверное, там чудесно, да?" timeout 60.0
        assert "Правда…? Вот бы и мне родиться в вашем мире, Сайто-сан. Наверное, там чудесно, да?"
    testcase d_0902:
        description "chapters/4/script-ch4_6.rpy:1100 Как сказать… В моём мире свои проблемы. Думаю, без них нигде не обходится."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Как сказать… В моём мире свои проблемы. Думаю, без них нигде не обходится." timeout 60.0
        assert "Как сказать… В моём мире свои проблемы. Думаю, без них нигде не обходится."
    testcase d_0903:
        description "chapters/4/script-ch4_6.rpy:1105 Нигде…?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Нигде…?" timeout 60.0
        assert "Нигде…?"
    testcase d_0904:
        description "chapters/4/script-ch4_6.rpy:1120 Думаю, всё дело в силе Луизы. Честно говоря, без неё меня бы уже в живых не было."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Думаю, всё дело в силе Луизы. Честно говоря, без неё меня бы уже в живых не было." timeout 60.0
        assert "Думаю, всё дело в силе Луизы. Честно говоря, без неё меня бы уже в живых не было."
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
        description "chapters/4/script-ch4_6.rpy:1149 Твоя улыбка. Она просто очаровательна."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Твоя улыбка. Она просто очаровательна." timeout 60.0
        assert "Твоя улыбка. Она просто очаровательна."
    testcase d_0909:
        description "chapters/4/script-ch4_6.rpy:1147 Вот как?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Вот как?" timeout 60.0
        assert "Вот как?"
    testcase d_0910:
        description "chapters/4/script-ch4_6.rpy:1157 Можешь гордиться своей улыбкой, Сиеста. Она у тебя лучше всех на свете, уж поверь мне."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Можешь гордиться своей улыбкой, Сиеста. Она у тебя лучше всех на свете, уж поверь мне." timeout 60.0
        assert "Можешь гордиться своей улыбкой, Сиеста. Она у тебя лучше всех на свете, уж поверь мне."
    testcase d_0911:
        description "chapters/4/script-ch4_6.rpy:1157 Ну… что вы, Сайто-сан."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Ну… что вы, Сайто-сан." timeout 60.0
        assert "Ну… что вы, Сайто-сан."
    testcase d_0912:
        description "chapters/4/script-ch4_6.rpy:1167 Так что не переживай из-за своего происхождения, Сиеста. У тебя есть такой замечательный дар."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Так что не переживай из-за своего происхождения, Сиеста. У тебя есть такой замечательный дар." timeout 60.0
        assert "Так что не переживай из-за своего происхождения, Сиеста. У тебя есть такой замечательный дар."
    testcase d_0913:
        description "chapters/4/script-ch4_6.rpy:1172 Ты обязательно будешь счастлива."
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "Ты обязательно будешь счастлива." timeout 60.0
        assert "Ты обязательно будешь счастлива."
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
        description "chapters/4/script-ch4_6.rpy:1215 Ой! Хирага-кун! А ты, оказывается, здесь…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Ой! Хирага-кун! А ты, оказывается, здесь…" timeout 60.0
        assert "Ой! Хирага-кун! А ты, оказывается, здесь…"
    testcase d_0918:
        description "chapters/4/script-ch4_6.rpy:1223 Я просто зашёл узнать, как ты… Я не помешал?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Я просто зашёл узнать, как ты… Я не помешал?" timeout 60.0
        assert "Я просто зашёл узнать, как ты… Я не помешал?"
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
        description "chapters/4/script-ch4_6.rpy:1237 Мы должны были петь её на следующей репетиции хора."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Мы должны были петь её на следующей репетиции хора." timeout 60.0
        assert "Мы должны были петь её на следующей репетиции хора."
    testcase d_0922:
        description "chapters/4/script-ch4_6.rpy:1237 Но я не думала, что ты услышишь… Немного нел"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Но я не думала, что ты услышишь… Немного неловко." timeout 60.0
        assert "Но я не думала, что ты услышишь… Немного неловко."
    testcase d_0923:
        description "chapters/4/script-ch4_6.rpy:1247 Да ты здорово поёшь! Вот я совсем петь не умею."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Да ты здорово поёшь! Вот я совсем петь не умею." timeout 60.0
        assert "Да ты здорово поёшь! Вот я совсем петь не умею."
    testcase d_0924:
        description "chapters/4/script-ch4_6.rpy:1245 Да ну что ты… Ой, как же неловко."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Да ну что ты… Ой, как же неловко." timeout 60.0
        assert "Да ну что ты… Ой, как же неловко."
    testcase d_0925:
        description "chapters/4/script-ch4_6.rpy:1255 Так ты пела в школьном хоре, Харуна?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Так ты пела в школьном хоре, Харуна?" timeout 60.0
        assert "Так ты пела в школьном хоре, Харуна?"
    testcase d_0926:
        description "chapters/4/script-ch4_6.rpy:1260 Угу. Хотя до основного состава я, наверное, не дотягиваю."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Угу. Хотя до основного состава я, наверное, не дотягиваю." timeout 60.0
        assert "Угу. Хотя до основного состава я, наверное, не дотягиваю."
    testcase d_0927:
        description "chapters/4/script-ch4_6.rpy:1265 Да ну? Будь моя воля, я бы тебя точно взял в основной состав."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Да ну? Будь моя воля, я бы тебя точно взял в основной состав." timeout 60.0
        assert "Да ну? Будь моя воля, я бы тебя точно взял в основной состав."
    testcase d_0928:
        description "chapters/4/script-ch4_6.rpy:1265 Спасибо, Хирага-кун."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Спасибо, Хирага-кун." timeout 60.0
        assert "Спасибо, Хирага-кун."
    testcase d_0929:
        description "chapters/4/script-ch4_6.rpy:1275 А у хоров бывают конкурсы?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "А у хоров бывают конкурсы?" timeout 60.0
        assert "А у хоров бывают конкурсы?"
    testcase d_0930:
        description "chapters/4/script-ch4_6.rpy:1280 Да, несколько. На крупных конкурсах сначала идёт районный этап, потом отбор по префектуре, а потом уже финал, куда съезжаются со всей Японии."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Да, несколько. На крупных конкурсах сначала идёт районный этап, потом отбор по префектуре, а потом уже финал, куда съезжаются со всей Японии." timeout 60.0
        assert "Да, несколько. На крупных конкурсах сначала идёт районный этап, потом отбор по префектуре, а потом уже финал, куда съезжаются со всей Японии."
    testcase d_0931:
        description "chapters/4/script-ch4_6.rpy:1283 Ого, прямо как в спорте."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Ого, прямо как в спорте." timeout 60.0
        assert "Ого, прямо как в спорте."
    testcase d_0932:
        description "chapters/4/script-ch4_6.rpy:1286 Есть, конечно, и небольшие конкурсы, но готовимся мы в основном к крупным."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Есть, конечно, и небольшие конкурсы, но готовимся мы в основном к крупным." timeout 60.0
        assert "Есть, конечно, и небольшие конкурсы, но готовимся мы в основном к крупным."
    testcase d_0933:
        description "chapters/4/script-ch4_6.rpy:1291 Только в этом году мне, похоже, уже не выступить…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Только в этом году мне, похоже, уже не выступить…" timeout 60.0
        assert "Только в этом году мне, похоже, уже не выступить…"
    testcase d_0934:
        description "chapters/4/script-ch4_6.rpy:1301 С-слушай, Харуна, ты в караоке ходишь?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "С-слушай, Харуна, ты в караоке ходишь?" timeout 60.0
        assert "С-слушай, Харуна, ты в караоке ходишь?"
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
        description "chapters/4/script-ch4_6.rpy:1335 Наверное, японские. Под них здорово всей компанией отрываться."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Наверное, японские. Под них здорово всей компанией отрываться." timeout 60.0
        assert "Наверное, японские. Под них здорово всей компанией отрываться."
    testcase d_0940:
        description "chapters/4/script-ch4_6.rpy:1340 А, понятно. А я никак не могу уследить, какие песни сейчас в моде."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "А, понятно. А я никак не могу уследить, какие песни сейчас в моде." timeout 60.0
        assert "А, понятно. А я никак не могу уследить, какие песни сейчас в моде."
    testcase d_0941:
        description "chapters/4/script-ch4_6.rpy:1345 Их же в круглосуточных магазинчиках постоянно крутят. Послушаешь — и сами собой запомнятся."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Их же в круглосуточных магазинчиках постоянно крутят. Послушаешь — и сами собой запомнятся." timeout 60.0
        assert "Их же в круглосуточных магазинчиках постоянно крутят. Послушаешь — и сами собой запомнятся."
    testcase d_0942:
        description "chapters/4/script-ch4_6.rpy:1350 Ого, вот это хитрость!"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Ого, вот это хитрость!" timeout 60.0
        assert "Ого, вот это хитрость!"
    testcase d_0943:
        description "chapters/4/script-ch4_6.rpy:1350 Ха-ха."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Ха-ха." timeout 60.0
        assert "Ха-ха."
    testcase d_0944:
        description "chapters/4/script-ch4_6.rpy:1370 Вообще-то я пою западные песни."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Вообще-то я пою западные песни." timeout 60.0
        assert "Вообще-то я пою западные песни."
    testcase d_0945:
        description "chapters/4/script-ch4_6.rpy:1370 Т-ты поёшь по-английски? Ты хорошо знаешь ан"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Т-ты поёшь по-английски? Ты хорошо знаешь английский, Хирага-кун?" timeout 60.0
        assert "Т-ты поёшь по-английски? Ты хорошо знаешь английский, Хирага-кун?"
    testcase d_0946:
        description "chapters/4/script-ch4_6.rpy:1381 Да не особо. Вроде понимаю примерно, о чём поётся…"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Да не особо. Вроде понимаю примерно, о чём поётся…" timeout 60.0
        assert "Да не особо. Вроде понимаю примерно, о чём поётся…"
    testcase d_0947:
        description "chapters/4/script-ch4_6.rpy:1386 А так просто подражаю исполнителю, чтобы звучало похоже."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "А так просто подражаю исполнителю, чтобы звучало похоже." timeout 60.0
        assert "А так просто подражаю исполнителю, чтобы звучало похоже."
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
        description "chapters/4/script-ch4_6.rpy:1416 Просто я не очень-то уверен в том, как пою."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Просто я не очень-то уверен в том, как пою." timeout 60.0
        assert "Просто я не очень-то уверен в том, как пою."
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
        description "chapters/4/script-ch4_6.rpy:1450 Если нам удастся вернуться в Японию, сходим вместе в караоке, ладно?"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Если нам удастся вернуться в Японию, сходим вместе в караоке, ладно?" timeout 60.0
        assert "Если нам удастся вернуться в Японию, сходим вместе в караоке, ладно?"
    testcase d_0956:
        description "chapters/4/script-ch4_6.rpy:1450 Договорились. Обязательно сходим."
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Договорились. Обязательно сходим." timeout 60.0
        assert "Договорились. Обязательно сходим."
    testcase d_0957:
        description "chapters/4/script-ch4_6.rpy:1458 Угу. Ты обещал!"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "Угу. Ты обещал!" timeout 60.0
        assert "Угу. Ты обещал!"
    testcase d_0958:
        description "chapters/4/script-ch4_6.rpy:1481 …Хм-м."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "…Хм-м." timeout 60.0
        assert "…Хм-м."
    testcase d_0959:
        description "chapters/4/script-ch4_6.rpy:1492 Что такое, напарник? Ты уже который круг здесь наматываешь."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Что такое, напарник? Ты уже который круг здесь наматываешь." timeout 60.0
        assert "Что такое, напарник? Ты уже который круг здесь наматываешь."
    testcase d_0960:
        description "chapters/4/script-ch4_6.rpy:1492 Не могу найти дорогу к своей комнате…"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Не могу найти дорогу к своей комнате…" timeout 60.0
        assert "Не могу найти дорогу к своей комнате…"
    testcase d_0961:
        description "chapters/4/script-ch4_6.rpy:1502 Эй-эй-эй, напарник! Ну это уж совсем позорище."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Эй-эй-эй, напарник! Ну это уж совсем позорище." timeout 60.0
        assert "Эй-эй-эй, напарник! Ну это уж совсем позорище."
    testcase d_0962:
        description "chapters/4/script-ch4_6.rpy:1507 Может, так и заночуем где-нибудь здесь? Утром кто-нибудь да подберёт нас."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Может, так и заночуем где-нибудь здесь? Утром кто-нибудь да подберёт нас." timeout 60.0
        assert "Может, так и заночуем где-нибудь здесь? Утром кто-нибудь да подберёт нас."
    testcase d_0963:
        description "chapters/4/script-ch4_6.rpy:1507 Ты издеваешься? Мне специально постель приго"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Ты издеваешься? Мне специально постель приготовили, а ты предлагаешь ночевать где придётся? Нет уж!" timeout 60.0
        assert "Ты издеваешься? Мне специально постель приготовили, а ты предлагаешь ночевать где придётся? Нет уж!"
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
        description "chapters/4/script-ch4_6.rpy:1533 Так и знала, что это ты! Добрый вечер, фамильяр."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Так и знала, что это ты! Добрый вечер, фамильяр." timeout 60.0
        assert "Так и знала, что это ты! Добрый вечер, фамильяр."
    testcase d_0967:
        description "chapters/4/script-ch4_6.rpy:1533 Добрый вечер, принцесса."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Добрый вечер, принцесса." timeout 60.0
        assert "Добрый вечер, принцесса."
    testcase d_0968:
        description "chapters/4/script-ch4_6.rpy:1544 Что случилось? Почему ты так поздно бродишь по замку?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Что случилось? Почему ты так поздно бродишь по замку?" timeout 60.0
        assert "Что случилось? Почему ты так поздно бродишь по замку?"
    testcase d_0969:
        description "chapters/4/script-ch4_6.rpy:1543 Н-нет, я, это…"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Н-нет, я, это…" timeout 60.0
        assert "Н-нет, я, это…"
    testcase d_0970:
        description "chapters/4/script-ch4_6.rpy:1554 А вот послушайте, Ваше Величество. Мой напарник, бедняга, похоже, умудрился заблудиться в замке."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "А вот послушайте, Ваше Величество. Мой напарник, бедняга, похоже, умудрился заблудиться в замке." timeout 60.0
        assert "А вот послушайте, Ваше Величество. Мой напарник, бедняга, похоже, умудрился заблудиться в замке."
    testcase d_0971:
        description "chapters/4/script-ch4_6.rpy:1553 Ах вот как! Этот меч умеет говорить?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Ах вот как! Этот меч умеет говорить?" timeout 60.0
        assert "Ах вот как! Этот меч умеет говорить?"
    testcase d_0972:
        description "chapters/4/script-ch4_6.rpy:1564 Какая честь, что вы обратили на меня внимание! Дерфлингер, к вашим услугам."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Какая честь, что вы обратили на меня внимание! Дерфлингер, к вашим услугам." timeout 60.0
        assert "Какая честь, что вы обратили на меня внимание! Дерфлингер, к вашим услугам."
    testcase d_0973:
        description "chapters/4/script-ch4_6.rpy:1565 Эй! Дерф, не говори лишнего!"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Эй! Дерф, не говори лишнего!" timeout 60.0
        assert "Эй! Дерф, не говори лишнего!"
    testcase d_0974:
        description "chapters/4/script-ch4_6.rpy:1576 Как я завидую Луизе! Вокруг неё столько интересных людей."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Как я завидую Луизе! Вокруг неё столько интересных людей." timeout 60.0
        assert "Как я завидую Луизе! Вокруг неё столько интересных людей."
    testcase d_0975:
        description "chapters/4/script-ch4_6.rpy:1581 Хорошо, я покажу тебе дорогу. Только не отставай, ладно?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Хорошо, я покажу тебе дорогу. Только не отставай, ладно?" timeout 60.0
        assert "Хорошо, я покажу тебе дорогу. Только не отставай, ладно?"
    testcase d_0976:
        description "chapters/4/script-ch4_6.rpy:1580 Д-да. Благодарю."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Д-да. Благодарю." timeout 60.0
        assert "Д-да. Благодарю."
    testcase d_0977:
        description "chapters/4/script-ch4_6.rpy:1609 Знаешь, фамильяр, Луиза не такая сильная, какой кажется. Ей нужно на кого-то опереться."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Знаешь, фамильяр, Луиза не такая сильная, какой кажется. Ей нужно на кого-то опереться." timeout 60.0
        assert "Знаешь, фамильяр, Луиза не такая сильная, какой кажется. Ей нужно на кого-то опереться."
    testcase d_0978:
        description "chapters/4/script-ch4_6.rpy:1608 Будь и дальше добр к Луизе, договорились?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Будь и дальше добр к Луизе, договорились?" timeout 60.0
        assert "Будь и дальше добр к Луизе, договорились?"
    testcase d_0979:
        description "chapters/4/script-ch4_6.rpy:1619 …Это вы про Луизу? Хм, уж она-то слабой совсем не выглядит."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "…Это вы про Луизу? Хм, уж она-то слабой совсем не выглядит." timeout 60.0
        assert "…Это вы про Луизу? Хм, уж она-то слабой совсем не выглядит."
    testcase d_0980:
        description "chapters/4/script-ch4_6.rpy:1624 Правда. Я вижу, как она растеряна с тех пор, как обрела силу Пустоты."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Правда. Я вижу, как она растеряна с тех пор, как обрела силу Пустоты." timeout 60.0
        assert "Правда. Я вижу, как она растеряна с тех пор, как обрела силу Пустоты."
    testcase d_0981:
        description "chapters/4/script-ch4_6.rpy:1623 Луиза редко об этом говорит, но ей, должно б"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Луиза редко об этом говорит, но ей, должно быть, каждый день приходится бороться со страхом." timeout 60.0
        assert "Луиза редко об этом говорит, но ей, должно быть, каждый день приходится бороться со страхом."
    testcase d_0982:
        description "chapters/4/script-ch4_6.rpy:1634 Понял. Раз уж вы так говорите, принцесса, я вам поверю… Ну, постараюсь…"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Понял. Раз уж вы так говорите, принцесса, я вам поверю… Ну, постараюсь…" timeout 60.0
        assert "Понял. Раз уж вы так говорите, принцесса, я вам поверю… Ну, постараюсь…"
    testcase d_0983:
        description "chapters/4/script-ch4_6.rpy:1639 Какой же ты всё-таки прямодушный, фамильяр."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Какой же ты всё-таки прямодушный, фамильяр." timeout 60.0
        assert "Какой же ты всё-таки прямодушный, фамильяр."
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
        description "chapters/4/script-ch4_6.rpy:1654 А? А у вас разве нет других друзей?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "А? А у вас разве нет других друзей?" timeout 60.0
        assert "А? А у вас разве нет других друзей?"
    testcase d_0987:
        description "chapters/4/script-ch4_6.rpy:1659 Нет. Когда становишься королевой, все вокруг кажутся врагами, даже собственные подданные."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Нет. Когда становишься королевой, все вокруг кажутся врагами, даже собственные подданные." timeout 60.0
        assert "Нет. Когда становишься королевой, все вокруг кажутся врагами, даже собственные подданные."
    testcase d_0988:
        description "chapters/4/script-ch4_6.rpy:1662 Порой мне так не хватает человека, с которым можно поговорить по душам. Это бы помогло хоть ненадолго забыть о заботах."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Порой мне так не хватает человека, с которым можно поговорить по душам. Это бы помогло хоть ненадолго забыть о заботах." timeout 60.0
        assert "Порой мне так не хватает человека, с которым можно поговорить по душам. Это бы помогло хоть ненадолго забыть о заботах."
    testcase d_0989:
        description "chapters/4/script-ch4_6.rpy:1667 Кругом враги… Да уж, вам тоже нелегко приходится, принцесса."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Кругом враги… Да уж, вам тоже нелегко приходится, принцесса." timeout 60.0
        assert "Кругом враги… Да уж, вам тоже нелегко приходится, принцесса."
    testcase d_0990:
        description "chapters/4/script-ch4_6.rpy:1672 Всё вокруг меняется так быстро, что я уже смутно помню, как играла в детстве."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Всё вокруг меняется так быстро, что я уже смутно помню, как играла в детстве." timeout 60.0
        assert "Всё вокруг меняется так быстро, что я уже смутно помню, как играла в детстве."
    testcase d_0991:
        description "chapters/4/script-ch4_6.rpy:1677 Конечно, от моих слов ничего не изменится. Прости, что я всё жалуюсь."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Конечно, от моих слов ничего не изменится. Прости, что я всё жалуюсь." timeout 60.0
        assert "Конечно, от моих слов ничего не изменится. Прости, что я всё жалуюсь."
    testcase d_0992:
        description "chapters/4/script-ch4_6.rpy:1695 Ну, я-то уж точно на вашей стороне, принцесса. Если что-то случится, я готов помочь."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Ну, я-то уж точно на вашей стороне, принцесса. Если что-то случится, я готов помочь." timeout 60.0
        assert "Ну, я-то уж точно на вашей стороне, принцесса. Если что-то случится, я готов помочь."
    testcase d_0993:
        description "chapters/4/script-ch4_6.rpy:1694 Луиза, наверное, тоже так думает. По крайней"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Луиза, наверное, тоже так думает. По крайней мере, я в это верю." timeout 60.0
        assert "Луиза, наверное, тоже так думает. По крайней мере, я в это верю."
    testcase d_0994:
        description "chapters/4/script-ch4_6.rpy:1705 Ох, спасибо тебе большое!"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Ох, спасибо тебе большое!" timeout 60.0
        assert "Ох, спасибо тебе большое!"
    testcase d_0995:
        description "chapters/4/script-ch4_6.rpy:1711 Но ты выслушал меня, хоть я и говорила так сбивчиво, и мне уже гораздо легче."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Но ты выслушал меня, хоть я и говорила так сбивчиво, и мне уже гораздо легче." timeout 60.0
        assert "Но ты выслушал меня, хоть я и говорила так сбивчиво, и мне уже гораздо легче."
    testcase d_0996:
        description "chapters/4/script-ch4_6.rpy:1716 Вот как… Что ж, если вам полегчало, принцесса, я уже рад."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Вот как… Что ж, если вам полегчало, принцесса, я уже рад." timeout 60.0
        assert "Вот как… Что ж, если вам полегчало, принцесса, я уже рад."
    testcase d_0997:
        description "chapters/4/script-ch4_6.rpy:1730 А вы не могли бы сделать Луизу одной из своих приближённых?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "А вы не могли бы сделать Луизу одной из своих приближённых?" timeout 60.0
        assert "А вы не могли бы сделать Луизу одной из своих приближённых?"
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
        description "chapters/4/script-ch4_6.rpy:1745 Я не могу обречь Луизу на такую жизнь. Не хочу, чтобы и она день за днём томилась в клетке из камня и магии."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Я не могу обречь Луизу на такую жизнь. Не хочу, чтобы и она день за днём томилась в клетке из камня и магии." timeout 60.0
        assert "Я не могу обречь Луизу на такую жизнь. Не хочу, чтобы и она день за днём томилась в клетке из камня и магии."
    testcase d_1001:
        description "chapters/4/script-ch4_6.rpy:1744 Понятно."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Понятно." timeout 60.0
        assert "Понятно."
    testcase d_1002:
        description "chapters/4/script-ch4_6.rpy:1765 Может, мне и не стоит об этом говорить, принцесса, но разве не всё зависит от того, как вы сами на это смотрите?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Может, мне и не стоит об этом говорить, принцесса, но разве не всё зависит от того, как вы сами на это смотрите?" timeout 60.0
        assert "Может, мне и не стоит об этом говорить, принцесса, но разве не всё зависит от того, как вы сами на это смотрите?"
    testcase d_1003:
        description "chapters/4/script-ch4_6.rpy:1763 От того, как это вижу я…?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "От того, как это вижу я…?" timeout 60.0
        assert "От того, как это вижу я…?"
    testcase d_1004:
        description "chapters/4/script-ch4_6.rpy:1774 Боюсь, если вы сами не сделаете первый шаг, все вокруг так и останутся для вас врагами."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Боюсь, если вы сами не сделаете первый шаг, все вокруг так и останутся для вас врагами." timeout 60.0
        assert "Боюсь, если вы сами не сделаете первый шаг, все вокруг так и останутся для вас врагами."
    testcase d_1005:
        description "chapters/4/script-ch4_6.rpy:1785 Конечно, я не на вашем месте и не знаю, почему так вышло."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Конечно, я не на вашем месте и не знаю, почему так вышло." timeout 60.0
        assert "Конечно, я не на вашем месте и не знаю, почему так вышло."
    testcase d_1006:
        description "chapters/4/script-ch4_6.rpy:1784 Но те, кто сражался в прошлой войне, наверня"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Но те, кто сражался в прошлой войне, наверняка сражались за вас." timeout 60.0
        assert "Но те, кто сражался в прошлой войне, наверняка сражались за вас."
    testcase d_1007:
        description "chapters/4/script-ch4_6.rpy:1795 Простите. Я сам уже не понимаю, что говорю."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Простите. Я сам уже не понимаю, что говорю." timeout 60.0
        assert "Простите. Я сам уже не понимаю, что говорю."
    testcase d_1008:
        description "chapters/4/script-ch4_6.rpy:1800 Нет, я поняла, что ты хотел мне сказать. Мне и самой стоит приложить усилия."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Нет, я поняла, что ты хотел мне сказать. Мне и самой стоит приложить усилия." timeout 60.0
        assert "Нет, я поняла, что ты хотел мне сказать. Мне и самой стоит приложить усилия."
    testcase d_1009:
        description "chapters/4/script-ch4_6.rpy:1805 А, пришли. Вот твоя комната, фамильяр."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "А, пришли. Вот твоя комната, фамильяр." timeout 60.0
        assert "А, пришли. Вот твоя комната, фамильяр."
    testcase d_1010:
        description "chapters/4/script-ch4_6.rpy:1816 Ого, уже пришли? …Как же я умудрился так заплутать?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Ого, уже пришли? …Как же я умудрился так заплутать?" timeout 60.0
        assert "Ого, уже пришли? …Как же я умудрился так заплутать?"
    testcase d_1011:
        description "chapters/4/script-ch4_6.rpy:1821 Эх… Ну и позорище."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Эх… Ну и позорище." timeout 60.0
        assert "Эх… Ну и позорище."
    testcase d_1012:
        description "chapters/4/script-ch4_6.rpy:1828 Хи-хи, в замке столько похожих коридоров, что немудрено заблудиться."
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "Хи-хи, в замке столько похожих коридоров, что немудрено заблудиться." timeout 60.0
        assert "Хи-хи, в замке столько похожих коридоров, что немудрено заблудиться."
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
