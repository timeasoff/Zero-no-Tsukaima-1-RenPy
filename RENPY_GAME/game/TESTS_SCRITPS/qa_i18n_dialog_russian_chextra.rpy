# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава extra.
testsuite qa_i18n_dialog_russian_chextra:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/extra/sp90.rpy:500 Ха?"
        $ qa_reset_state()
        run Jump("sp90_scene_1543")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0001:
        description "chapters/extra/sp90.rpy:764 Ха?"
        $ qa_reset_state()
        run Jump("sp90_scene_1547")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0002:
        description "chapters/extra/sp90.rpy:1086 Кья-а!"
        $ qa_reset_state()
        run Jump("sp90_scene_1550")
        advance until "Кья-а!" timeout 60.0
        assert "Кья-а!"
    testcase d_0003:
        description "chapters/extra/sp90.rpy:1189 Но?"
        $ qa_reset_state()
        run Jump("sp90_scene_1552")
        advance until "Но?" timeout 60.0
        assert "Но?"
    testcase d_0004:
        description "chapters/extra/sp90.rpy:1227 Никаких возражений!"
        $ qa_reset_state()
        run Jump("sp90_scene_1553")
        advance until "Никаких возражений!" timeout 60.0
        assert "Никаких возражений!"
    testcase d_0005:
        description "chapters/extra/sp90.rpy:1298 …"
        $ qa_reset_state()
        run Jump("sp90_scene_1555")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0006:
        description "chapters/extra/sp90.rpy:1454 Э-э!?"
        $ qa_reset_state()
        run Jump("sp90_scene_1557")
        advance until "Э-э!?" timeout 60.0
        assert "Э-э!?"
    testcase d_0007:
        description "chapters/extra/sp90.rpy:1828 Н-но!"
        $ qa_reset_state()
        run Jump("sp90_scene_1565")
        advance until "Н-но!" timeout 60.0
        assert "Н-но!"
    testcase d_0008:
        description "chapters/extra/sp90.rpy:2064 …"
        $ qa_reset_state()
        run Jump("sp90_scene_1571")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0009:
        description "chapters/extra/sp90.rpy:3477 Ха?"
        $ qa_reset_state()
        run Jump("sp90_scene_1602")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0010:
        description "chapters/extra/sp90.rpy:4287 …"
        $ qa_reset_state()
        run Jump("sp90_scene_1622")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0011:
        description "chapters/extra/sp90.rpy:4299 …"
        $ qa_reset_state()
        run Jump("sp90_scene_1622")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0012:
        description "chapters/extra/sp90.rpy:4345 …"
        $ qa_reset_state()
        run Jump("sp90_scene_1624")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0013:
        description "chapters/extra/sp90.rpy:6622 Что-то говорил?"
        $ qa_reset_state()
        run Jump("sp90_scene_1681")
        advance until "Что-то говорил?" timeout 60.0
        assert "Что-то говорил?"
    testcase d_0014:
        description "chapters/extra/sp90.rpy:7223 Гвах!"
        $ qa_reset_state()
        run Jump("sp90_scene_1694")
        advance until "Гвах!" timeout 60.0
        assert "Гвах!"
    testcase d_0015:
        description "chapters/extra/sp91.rpy:296 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1706")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0016:
        description "chapters/extra/sp91.rpy:351 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1707")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0017:
        description "chapters/extra/sp91.rpy:466 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1709")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0018:
        description "chapters/extra/sp91.rpy:551 Сайто!"
        $ qa_reset_state()
        run Jump("sp91_scene_1711")
        advance until "Сайто!" timeout 60.0
        assert "Сайто!"
    testcase d_0019:
        description "chapters/extra/sp91.rpy:642 Ха?"
        $ qa_reset_state()
        run Jump("sp91_scene_1712")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0020:
        description "chapters/extra/sp91.rpy:928 Честно?"
        $ qa_reset_state()
        run Jump("sp91_scene_1719")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0021:
        description "chapters/extra/sp91.rpy:934 Хорошо."
        $ qa_reset_state()
        run Jump("sp91_scene_1719")
        advance until "Хорошо." timeout 60.0
        assert "Хорошо."
    testcase d_0022:
        description "chapters/extra/sp91.rpy:954 Ха?"
        $ qa_reset_state()
        run Jump("sp91_scene_1720")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0023:
        description "chapters/extra/sp91.rpy:975 А? Что это?"
        $ qa_reset_state()
        run Jump("sp91_scene_1720")
        advance until "А? Что это?" timeout 60.0
        assert "А? Что это?"
    testcase d_0024:
        description "chapters/extra/sp91.rpy:1000 ?"
        $ qa_reset_state()
        run Jump("sp91_scene_1720")
        advance until "?" timeout 60.0
        assert "?"
    testcase d_0025:
        description "chapters/extra/sp91.rpy:1031 Вот, а-а-а."
        $ qa_reset_state()
        run Jump("sp91_scene_1720")
        advance until "Вот, а-а-а." timeout 60.0
        assert "Вот, а-а-а."
    testcase d_0026:
        description "chapters/extra/sp91.rpy:1155 Вкусно?"
        $ qa_reset_state()
        run Jump("sp91_scene_1724")
        advance until "Вкусно?" timeout 60.0
        assert "Вкусно?"
    testcase d_0027:
        description "chapters/extra/sp91.rpy:1161 Правда!?"
        $ qa_reset_state()
        run Jump("sp91_scene_1724")
        advance until "Правда!?" timeout 60.0
        assert "Правда!?"
    testcase d_0028:
        description "chapters/extra/sp91.rpy:1192 Ха?"
        $ qa_reset_state()
        run Jump("sp91_scene_1724")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0029:
        description "chapters/extra/sp91.rpy:1580 А? Что-то сказала?"
        $ qa_reset_state()
        run Jump("sp91_scene_1739")
        advance until "А? Что-то сказала?" timeout 60.0
        assert "А? Что-то сказала?"
    testcase d_0030:
        description "chapters/extra/sp91.rpy:1621 Э?"
        $ qa_reset_state()
        run Jump("sp91_scene_1740")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0031:
        description "chapters/extra/sp91.rpy:1905 Честно?"
        $ qa_reset_state()
        run Jump("sp91_scene_1749")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0032:
        description "chapters/extra/sp91.rpy:2420 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1765")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0033:
        description "chapters/extra/sp91.rpy:2475 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1767")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0034:
        description "chapters/extra/sp91.rpy:2502 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1768")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0035:
        description "chapters/extra/sp91.rpy:2552 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1769")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0036:
        description "chapters/extra/sp91.rpy:2560 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1769")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0037:
        description "chapters/extra/sp91.rpy:2621 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1770")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0038:
        description "chapters/extra/sp91.rpy:2670 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1771")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0039:
        description "chapters/extra/sp91.rpy:3275 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1787")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0040:
        description "chapters/extra/sp91.rpy:3377 Да…"
        $ qa_reset_state()
        run Jump("sp91_scene_1790")
        advance until "Да…" timeout 60.0
        assert "Да…"
    testcase d_0041:
        description "chapters/extra/sp91.rpy:3400 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1791")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0042:
        description "chapters/extra/sp91.rpy:3404 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1791")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0043:
        description "chapters/extra/sp91.rpy:3453 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1792")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0044:
        description "chapters/extra/sp91.rpy:3460 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1792")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0045:
        description "chapters/extra/sp91.rpy:4250 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1808")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0046:
        description "chapters/extra/sp91.rpy:4400 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1811")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0047:
        description "chapters/extra/sp91.rpy:4404 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1811")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0048:
        description "chapters/extra/sp91.rpy:4939 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1824")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0049:
        description "chapters/extra/sp91.rpy:5373 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1833")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0050:
        description "chapters/extra/sp91.rpy:5627 Простите."
        $ qa_reset_state()
        run Jump("sp91_scene_1839")
        advance until "Простите." timeout 60.0
        assert "Простите."
    testcase d_0051:
        description "chapters/extra/sp91.rpy:5848 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1845")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0052:
        description "chapters/extra/sp91.rpy:5887 А? О чём ты?"
        $ qa_reset_state()
        run Jump("sp91_scene_1846")
        advance until "А? О чём ты?" timeout 60.0
        assert "А? О чём ты?"
    testcase d_0053:
        description "chapters/extra/sp91.rpy:5918 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1847")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0054:
        description "chapters/extra/sp91.rpy:5947 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1848")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0055:
        description "chapters/extra/sp91.rpy:5951 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1848")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0056:
        description "chapters/extra/sp91.rpy:6158 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1853")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0057:
        description "chapters/extra/sp91.rpy:6262 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1856")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0058:
        description "chapters/extra/sp91.rpy:6266 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1856")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0059:
        description "chapters/extra/sp91.rpy:6340 Уо-о!"
        $ qa_reset_state()
        run Jump("sp91_scene_1857")
        advance until "Уо-о!" timeout 60.0
        assert "Уо-о!"
    testcase d_0060:
        description "chapters/extra/sp91.rpy:6356 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1857")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0061:
        description "chapters/extra/sp91.rpy:6411 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1858")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0062:
        description "chapters/extra/sp91.rpy:6415 …"
        $ qa_reset_state()
        run Jump("sp91_scene_1858")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0063:
        description "chapters/extra/sp_d1.rpy:71 Что-то говорил?"
        $ qa_reset_state()
        run Jump("sp_d1_scene_1725")
        advance until "Что-то говорил?" timeout 60.0
        assert "Что-то говорил?"
    testcase d_0064:
        description "chapters/extra/sp_d1.rpy:143 …"
        $ qa_reset_state()
        run Jump("sp_d1_scene_1727")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0065:
        description "chapters/extra/sp_d1.rpy:154 Честно?"
        $ qa_reset_state()
        run Jump("sp_d1_scene_1727")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0066:
        description "chapters/extra/sp_d1.rpy:189 Ха?"
        $ qa_reset_state()
        run Jump("sp_d1_scene_1728")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0067:
        description "chapters/extra/sp_d1.rpy:400 Вкусно?"
        $ qa_reset_state()
        run Jump("sp_d1_scene_1732")
        advance until "Вкусно?" timeout 60.0
        assert "Вкусно?"
    testcase d_0068:
        description "chapters/extra/sp_d1.rpy:412 …А?"
        $ qa_reset_state()
        run Jump("sp_d1_scene_1732")
        advance until "…А?" timeout 60.0
        assert "…А?"
    testcase d_0069:
        description "chapters/extra/sp_l1.rpy:7 С-слушай, Сайто. Есть хочешь?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "С-слушай, Сайто. Есть хочешь?" timeout 60.0
        assert "С-слушай, Сайто. Есть хочешь?"
    testcase d_0070:
        description "chapters/extra/sp_l1.rpy:10 А? Ч-что такое, ни с того ни с сего?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "А? Ч-что такое, ни с того ни с сего?" timeout 60.0
        assert "А? Ч-что такое, ни с того ни с сего?"
    testcase d_0071:
        description "chapters/extra/sp_l1.rpy:13 Ты же го-ло-ден, да?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Ты же го-ло-ден, да?" timeout 60.0
        assert "Ты же го-ло-ден, да?"
    testcase d_0072:
        description "chapters/extra/sp_l1.rpy:15 А… ну… это…"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "А… ну… это…" timeout 60.0
        assert "А… ну… это…"
    testcase d_0073:
        description "chapters/extra/sp_l1.rpy:20 Похоже, я и правда проголодался…"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Похоже, я и правда проголодался…" timeout 60.0
        assert "Похоже, я и правда проголодался…"
    testcase d_0074:
        description "chapters/extra/sp_l1.rpy:22 Похоже, сейчас лучше не перечить. А то если "
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Похоже, сейчас лучше не перечить. А то если она разозлится, проблем не оберешься." timeout 60.0
        assert "Похоже, сейчас лучше не перечить. А то если она разозлится, проблем не оберешься."
    testcase d_0075:
        description "chapters/extra/sp_l1.rpy:25 Да, совершенно верно. Не стоит сдерживаться "
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Да, совершенно верно. Не стоит сдерживаться только потому, что ты фамильяр." timeout 60.0
        assert "Да, совершенно верно. Не стоит сдерживаться только потому, что ты фамильяр."
    testcase d_0076:
        description "chapters/extra/sp_l1.rpy:29 Угу! Голоден, очень голоден!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Угу! Голоден, очень голоден!!" timeout 60.0
        assert "Угу! Голоден, очень голоден!!"
    testcase d_0077:
        description "chapters/extra/sp_l1.rpy:31 Хоть я и не до конца понимаю ситуацию… но… п"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Хоть я и не до конца понимаю ситуацию… но… похоже, сейчас лучше не портить ей настроение." timeout 60.0
        assert "Хоть я и не до конца понимаю ситуацию… но… похоже, сейчас лучше не портить ей настроение."
    testcase d_0078:
        description "chapters/extra/sp_l1.rpy:34 Да я просто умираю с голоду!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Да я просто умираю с голоду!!" timeout 60.0
        assert "Да я просто умираю с голоду!!"
    testcase d_0079:
        description "chapters/extra/sp_l1.rpy:37 Вот и хорошо. Я рада."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Вот и хорошо. Я рада." timeout 60.0
        assert "Вот и хорошо. Я рада."
    testcase d_0080:
        description "chapters/extra/sp_l1.rpy:40 Рада?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Рада?" timeout 60.0
        assert "Рада?"
    testcase d_0081:
        description "chapters/extra/sp_l1.rpy:43 А, нет. Не бери в голову."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "А, нет. Не бери в голову." timeout 60.0
        assert "А, нет. Не бери в голову."
    testcase d_0082:
        description "chapters/extra/sp_l1.rpy:47 Ни капельки не голоден."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Ни капельки не голоден." timeout 60.0
        assert "Ни капельки не голоден."
    testcase d_0083:
        description "chapters/extra/sp_l1.rpy:49 Только не сейчас! Я не собираюсь уступать!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Только не сейчас! Я не собираюсь уступать!" timeout 60.0
        assert "Только не сейчас! Я не собираюсь уступать!"
    testcase d_0084:
        description "chapters/extra/sp_l1.rpy:52 Нисколько! Абсолютно нет! И даже не на йоту!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Нисколько! Абсолютно нет! И даже не на йоту!!" timeout 60.0
        assert "Нисколько! Абсолютно нет! И даже не на йоту!!"
    testcase d_0085:
        description "chapters/extra/sp_l1.rpy:54 Я твёрдо намерен отстоять свою волю…"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Я твёрдо намерен отстоять свою волю…" timeout 60.0
        assert "Я твёрдо намерен отстоять свою волю…"
    testcase d_0086:
        description "chapters/extra/sp_l1.rpy:57 …"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0087:
        description "chapters/extra/sp_l1.rpy:59 Хотя, кажется, она и правда злится!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Хотя, кажется, она и правда злится!!" timeout 60.0
        assert "Хотя, кажется, она и правда злится!!"
    testcase d_0088:
        description "chapters/extra/sp_l1.rpy:62 Ой, нет… Хотя, наверное… у меня, возможно, у"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Ой, нет… Хотя, наверное… у меня, возможно, уже пусто в животе…" timeout 60.0
        assert "Ой, нет… Хотя, наверное… у меня, возможно, уже пусто в животе…"
    testcase d_0089:
        description "chapters/extra/sp_l1.rpy:65 Честно?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Честно?" timeout 60.0
        assert "Честно?"
    testcase d_0090:
        description "chapters/extra/sp_l1.rpy:68 У-угу. Честно-честно. А-а, как же я проголод"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "У-угу. Честно-честно. А-а, как же я проголодался!!" timeout 60.0
        assert "У-угу. Честно-честно. А-а, как же я проголодался!!"
    testcase d_0091:
        description "chapters/extra/sp_l1.rpy:71 Как же я рада."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Как же я рада." timeout 60.0
        assert "Как же я рада."
    testcase d_0092:
        description "chapters/extra/sp_l1.rpy:74 А? Рада? Что значит «рада»?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "А? Рада? Что значит «рада»?" timeout 60.0
        assert "А? Рада? Что значит «рада»?"
    testcase d_0093:
        description "chapters/extra/sp_l1.rpy:77 Тогда пойдём в столовую прямо сейчас!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Тогда пойдём в столовую прямо сейчас!" timeout 60.0
        assert "Тогда пойдём в столовую прямо сейчас!"
    testcase d_0094:
        description "chapters/extra/sp_l1.rpy:80 Ха?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0095:
        description "chapters/extra/sp_l1.rpy:83 Давай, живее! Идём!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Давай, живее! Идём!" timeout 60.0
        assert "Давай, живее! Идём!"
    testcase d_0096:
        description "chapters/extra/sp_l1.rpy:86 Э-эй, эй. Чего это ты вдруг…"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Э-эй, эй. Чего это ты вдруг…" timeout 60.0
        assert "Э-эй, эй. Чего это ты вдруг…"
    testcase d_0097:
        description "chapters/extra/sp_l1.rpy:93 Вот… ешь."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Вот… ешь." timeout 60.0
        assert "Вот… ешь."
    testcase d_0098:
        description "chapters/extra/sp_l1.rpy:97 А? Что это?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "А? Что это?" timeout 60.0
        assert "А? Что это?"
    testcase d_0099:
        description "chapters/extra/sp_l1.rpy:100 Что значит «что»? Это рагу. Неужели не похож"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Что значит «что»? Это рагу. Неужели не похоже?" timeout 60.0
        assert "Что значит «что»? Это рагу. Неужели не похоже?"
    testcase d_0100:
        description "chapters/extra/sp_l1.rpy:104 Ну, не похоже."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Ну, не похоже." timeout 60.0
        assert "Ну, не похоже."
    testcase d_0101:
        description "chapters/extra/sp_l1.rpy:107 Но отчего же?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Но отчего же?" timeout 60.0
        assert "Но отчего же?"
    testcase d_0102:
        description "chapters/extra/sp_l1.rpy:109 Это рагу, да?.. И почему это досталось мне?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Это рагу, да?.. И почему это досталось мне?" timeout 60.0
        assert "Это рагу, да?.. И почему это досталось мне?"
    testcase d_0103:
        description "chapters/extra/sp_l1.rpy:113 А… Н-ну, т-ты не подумай чего лишнего!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "А… Н-ну, т-ты не подумай чего лишнего!" timeout 60.0
        assert "А… Н-ну, т-ты не подумай чего лишнего!"
    testcase d_0104:
        description "chapters/extra/sp_l1.rpy:116 Я вовсе не специально готовила это, чтобы на"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Я вовсе не специально готовила это, чтобы накормить тебя!!" timeout 60.0
        assert "Я вовсе не специально готовила это, чтобы накормить тебя!!"
    testcase d_0105:
        description "chapters/extra/sp_l1.rpy:120 П-просто, это…"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "П-просто, это…" timeout 60.0
        assert "П-просто, это…"
    testcase d_0106:
        description "chapters/extra/sp_l1.rpy:123 ?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "?" timeout 60.0
        assert "?"
    testcase d_0107:
        description "chapters/extra/sp_l1.rpy:127 В-вот! Потому что у меня просто остались изл"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "В-вот! Потому что у меня просто остались излишки!" timeout 60.0
        assert "В-вот! Потому что у меня просто остались излишки!"
    testcase d_0108:
        description "chapters/extra/sp_l1.rpy:130 А… ладно. Понял я, понял. Не стоит так злить"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "А… ладно. Понял я, понял. Не стоит так злиться." timeout 60.0
        assert "А… ладно. Понял я, понял. Не стоит так злиться."
    testcase d_0109:
        description "chapters/extra/sp_l1.rpy:134 Н-ничего я не злюсь. И вообще… ну? Будешь ес"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Н-ничего я не злюсь. И вообще… ну? Будешь есть?" timeout 60.0
        assert "Н-ничего я не злюсь. И вообще… ну? Будешь есть?"
    testcase d_0110:
        description "chapters/extra/sp_l1.rpy:138 А, угу. Буду. Всё-таки выглядит вкусно."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "А, угу. Буду. Всё-таки выглядит вкусно." timeout 60.0
        assert "А, угу. Буду. Всё-таки выглядит вкусно."
    testcase d_0111:
        description "chapters/extra/sp_l1.rpy:142 Н-ну, тогда…"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Н-ну, тогда…" timeout 60.0
        assert "Н-ну, тогда…"
    testcase d_0112:
        description "chapters/extra/sp_l1.rpy:145 Угу. Ложку."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Угу. Ложку." timeout 60.0
        assert "Угу. Ложку."
    testcase d_0113:
        description "chapters/extra/sp_l1.rpy:149 Вот, а-а-а."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Вот, а-а-а." timeout 60.0
        assert "Вот, а-а-а."
    testcase d_0114:
        description "chapters/extra/sp_l1.rpy:155 Я же говорю: «а-а-а»."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Я же говорю: «а-а-а»." timeout 60.0
        assert "Я же говорю: «а-а-а»."
    testcase d_0115:
        description "chapters/extra/sp_l1.rpy:158 …"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0116:
        description "chapters/extra/sp_l1.rpy:163 Это что, какое-то наказание?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Это что, какое-то наказание?" timeout 60.0
        assert "Это что, какое-то наказание?"
    testcase d_0117:
        description "chapters/extra/sp_l1.rpy:167 Ч-что за ерунда!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Ч-что за ерунда!" timeout 60.0
        assert "Ч-что за ерунда!"
    testcase d_0118:
        description "chapters/extra/sp_l1.rpy:170 Нет, я о том, что ты, наверное, проиграла Ки"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Нет, я о том, что ты, наверное, проиграла Кирхе в каком-нибудь пари." timeout 60.0
        assert "Нет, я о том, что ты, наверное, проиграла Кирхе в каком-нибудь пари."
    testcase d_0119:
        description "chapters/extra/sp_l1.rpy:173 Ничего подобного я не делала! Дурак! Просто "
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Ничего подобного я не делала! Дурак! Просто ешь уже!!" timeout 60.0
        assert "Ничего подобного я не делала! Дурак! Просто ешь уже!!"
    testcase d_0120:
        description "chapters/extra/sp_l1.rpy:176 Эй, не стоит так злиться."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Эй, не стоит так злиться." timeout 60.0
        assert "Эй, не стоит так злиться."
    testcase d_0121:
        description "chapters/extra/sp_l1.rpy:179 Ну давай! Скажи «а-а»!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Ну давай! Скажи «а-а»!" timeout 60.0
        assert "Ну давай! Скажи «а-а»!"
    testcase d_0122:
        description "chapters/extra/sp_l1.rpy:186 А-а-а…"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "А-а-а…" timeout 60.0
        assert "А-а-а…"
    testcase d_0123:
        description "chapters/extra/sp_l1.rpy:188 Понятия не имею, что она задумала, но… разум"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Понятия не имею, что она задумала, но… разумнее будет ей не сопротивляться." timeout 60.0
        assert "Понятия не имею, что она задумала, но… разумнее будет ей не сопротивляться."
    testcase d_0124:
        description "chapters/extra/sp_l1.rpy:191 Ох, надо же, сегодня ты не слишком-то откров"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Ох, надо же, сегодня ты не слишком-то откровенен в своих чувствах. Вот бы ты всегда таким был." timeout 60.0
        assert "Ох, надо же, сегодня ты не слишком-то откровенен в своих чувствах. Вот бы ты всегда таким был."
    testcase d_0125:
        description "chapters/extra/sp_l1.rpy:195 Там внутри, часом, не отрава?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Там внутри, часом, не отрава?" timeout 60.0
        assert "Там внутри, часом, не отрава?"
    testcase d_0126:
        description "chapters/extra/sp_l1.rpy:199 Ч-что ты такое говоришь! Я бы никогда такого"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Ч-что ты такое говоришь! Я бы никогда такого не сделала!" timeout 60.0
        assert "Ч-что ты такое говоришь! Я бы никогда такого не сделала!"
    testcase d_0127:
        description "chapters/extra/sp_l1.rpy:202 А, н-нет, прости. Я просто пошутил."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "А, н-нет, прости. Я просто пошутил." timeout 60.0
        assert "А, н-нет, прости. Я просто пошутил."
    testcase d_0128:
        description "chapters/extra/sp_l1.rpy:205 Ну ты и дурак, честное слово. Совсем не пони"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Ну ты и дурак, честное слово. Совсем не понимаешь женского сердца…" timeout 60.0
        assert "Ну ты и дурак, честное слово. Совсем не понимаешь женского сердца…"
    testcase d_0129:
        description "chapters/extra/sp_l1.rpy:208 А? Женское сердце?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "А? Женское сердце?" timeout 60.0
        assert "А? Женское сердце?"
    testcase d_0130:
        description "chapters/extra/sp_l1.rpy:211 Неважно! Просто ешь, я сказала!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Неважно! Просто ешь, я сказала!!" timeout 60.0
        assert "Неважно! Просто ешь, я сказала!!"
    testcase d_0131:
        description "chapters/extra/sp_l1.rpy:214 Л-ладно, понял я."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Л-ладно, понял я." timeout 60.0
        assert "Л-ладно, понял я."
    testcase d_0132:
        description "chapters/extra/sp_l1.rpy:218 {i}Жует{/i}…"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "{i}Жует{/i}…" timeout 60.0
        assert "{i}Жует{/i}…"
    testcase d_0133:
        description "chapters/extra/sp_l1.rpy:221 Вкусно?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Вкусно?" timeout 60.0
        assert "Вкусно?"
    testcase d_0134:
        description "chapters/extra/sp_l1.rpy:224 М-м! Вкусно!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "М-м! Вкусно!!" timeout 60.0
        assert "М-м! Вкусно!!"
    testcase d_0135:
        description "chapters/extra/sp_l1.rpy:227 Правда!?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Правда!?" timeout 60.0
        assert "Правда!?"
    testcase d_0136:
        description "chapters/extra/sp_l1.rpy:230 Да-а, еда в этой столовой как всегда на высо"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Да-а, еда в этой столовой как всегда на высоте!" timeout 60.0
        assert "Да-а, еда в этой столовой как всегда на высоте!"
    testcase d_0137:
        description "chapters/extra/sp_l1.rpy:234 …"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0138:
        description "chapters/extra/sp_l1.rpy:237 Да-а, серьезно, поесть как следует — это еди"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Да-а, серьезно, поесть как следует — это единственное, что меня по-настоящему радует!!" timeout 60.0
        assert "Да-а, серьезно, поесть как следует — это единственное, что меня по-настоящему радует!!"
    testcase d_0139:
        description "chapters/extra/sp_l1.rpy:240 …"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0140:
        description "chapters/extra/sp_l1.rpy:243 Погоди-ка… Эм? Что такое? Луиза?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Погоди-ка… Эм? Что такое? Луиза?" timeout 60.0
        assert "Погоди-ка… Эм? Что такое? Луиза?"
    testcase d_0141:
        description "chapters/extra/sp_l1.rpy:246 …"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0142:
        description "chapters/extra/sp_l1.rpy:249 Ау-у. Луиза-сан."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Ау-у. Луиза-сан." timeout 60.0
        assert "Ау-у. Луиза-сан."
    testcase d_0143:
        description "chapters/extra/sp_l1.rpy:254 …Чего?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "…Чего?" timeout 60.0
        assert "…Чего?"
    testcase d_0144:
        description "chapters/extra/sp_l1.rpy:257 Э?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0145:
        description "chapters/extra/sp_l1.rpy:260 Что, что такое?!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Что, что такое?!" timeout 60.0
        assert "Что, что такое?!"
    testcase d_0146:
        description "chapters/extra/sp_l1.rpy:263 Да нет… что не так?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Да нет… что не так?" timeout 60.0
        assert "Да нет… что не так?"
    testcase d_0147:
        description "chapters/extra/sp_l1.rpy:266 В любом случае… в любом случае, я просто…!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "В любом случае… в любом случае, я просто…!!" timeout 60.0
        assert "В любом случае… в любом случае, я просто…!!"
    testcase d_0148:
        description "chapters/extra/sp_l1.rpy:269 Н-нет, я к тому, что?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Н-нет, я к тому, что?" timeout 60.0
        assert "Н-нет, я к тому, что?"
    testcase d_0149:
        description "chapters/extra/sp_l1.rpy:272 Сайто, дурак!!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Сайто, дурак!!!" timeout 60.0
        assert "Сайто, дурак!!!"
    testcase d_0150:
        description "chapters/extra/sp_l1.rpy:277 Ох… Убежала."
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "Ох… Убежала." timeout 60.0
        assert "Ох… Убежала."
    testcase d_0151:
        description "chapters/extra/sp_l1.rpy:279 И чего это она злится, странная она всё-таки"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "И чего это она злится, странная она всё-таки…" timeout 60.0
        assert "И чего это она злится, странная она всё-таки…"
