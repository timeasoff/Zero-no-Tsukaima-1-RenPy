# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 25.
testsuite qa_i18n_dialog_russian_ch25:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/25/script-ch25.rpy:190 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_903")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0001:
        description "chapters/25/script-ch25.rpy:198 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_903")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0002:
        description "chapters/25/script-ch25.rpy:202 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_903")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0003:
        description "chapters/25/script-ch25.rpy:210 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_903")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0004:
        description "chapters/25/script-ch25.rpy:266 Сайто…"
        $ qa_reset_state()
        run Jump("ch25_1_scene_904")
        advance until "Сайто…" timeout 60.0
        assert "Сайто…"
    testcase d_0005:
        description "chapters/25/script-ch25.rpy:285 Как прикажете."
        $ qa_reset_state()
        run Jump("ch25_1_scene_904")
        advance until "Как прикажете." timeout 60.0
        assert "Как прикажете."
    testcase d_0006:
        description "chapters/25/script-ch25.rpy:364 Ого."
        $ qa_reset_state()
        run Jump("ch25_1_scene_906")
        advance until "Ого." timeout 60.0
        assert "Ого."
    testcase d_0007:
        description "chapters/25/script-ch25.rpy:396 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_907")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0008:
        description "chapters/25/script-ch25.rpy:413 Но?"
        $ qa_reset_state()
        run Jump("ch25_1_scene_907")
        advance until "Но?" timeout 60.0
        assert "Но?"
    testcase d_0009:
        description "chapters/25/script-ch25.rpy:418 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_907")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0010:
        description "chapters/25/script-ch25.rpy:423 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_907")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0011:
        description "chapters/25/script-ch25.rpy:437 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_907")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0012:
        description "chapters/25/script-ch25.rpy:451 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_907")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0013:
        description "chapters/25/script-ch25.rpy:595 М-м?"
        $ qa_reset_state()
        run Jump("ch25_1_scene_912")
        advance until "М-м?" timeout 60.0
        assert "М-м?"
    testcase d_0014:
        description "chapters/25/script-ch25.rpy:713 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_913")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0015:
        description "chapters/25/script-ch25.rpy:780 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_916")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0016:
        description "chapters/25/script-ch25.rpy:784 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_916")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0017:
        description "chapters/25/script-ch25.rpy:808 Что?"
        $ qa_reset_state()
        run Jump("ch25_1_scene_917")
        advance until "Что?" timeout 60.0
        assert "Что?"
    testcase d_0018:
        description "chapters/25/script-ch25.rpy:816 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_917")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0019:
        description "chapters/25/script-ch25.rpy:824 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_917")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0020:
        description "chapters/25/script-ch25.rpy:832 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_917")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0021:
        description "chapters/25/script-ch25.rpy:840 …"
        $ qa_reset_state()
        run Jump("ch25_1_scene_917")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0022:
        description "chapters/25/script-ch25_2.rpy:28 …Что-о!?"
        $ qa_reset_state()
        run Jump("ch25_2_scene_918")
        advance until "…Что-о!?" timeout 60.0
        assert "…Что-о!?"
    testcase d_0023:
        description "chapters/25/script-ch25_2.rpy:63 …"
        $ qa_reset_state()
        run Jump("ch25_2_scene_918")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0024:
        description "chapters/25/script-ch25_2.rpy:86 Э-ээ…"
        $ qa_reset_state()
        run Jump("ch25_2_scene_918")
        advance until "Э-ээ…" timeout 60.0
        assert "Э-ээ…"
    testcase d_0025:
        description "chapters/25/script-ch25_2.rpy:119 …"
        $ qa_reset_state()
        run Jump("ch25_2_scene_919")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0026:
        description "chapters/25/script-ch25_2.rpy:144 Нет."
        $ qa_reset_state()
        run Jump("ch25_2_scene_920")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_0027:
        description "chapters/25/script-ch25_2.rpy:163 У-у."
        $ qa_reset_state()
        run Jump("ch25_2_scene_920")
        advance until "У-у." timeout 60.0
        assert "У-у."
    testcase d_0028:
        description "chapters/25/script-ch25_2.rpy:183 …"
        $ qa_reset_state()
        run Jump("ch25_2_scene_920")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0029:
        description "chapters/25/script-ch25_2.rpy:261 …"
        $ qa_reset_state()
        run Jump("ch25_2_scene_922")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0030:
        description "chapters/25/script-ch25_2.rpy:273 Мгм."
        $ qa_reset_state()
        run Jump("ch25_2_scene_922")
        advance until "Мгм." timeout 60.0
        assert "Мгм."
    testcase d_0031:
        description "chapters/25/script-ch25_2.rpy:296 …"
        $ qa_reset_state()
        run Jump("ch25_2_scene_922")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0032:
        description "chapters/25/script-ch25_2.rpy:493 Кирхе!"
        $ qa_reset_state()
        run Jump("ch25_2_scene_927")
        advance until "Кирхе!" timeout 60.0
        assert "Кирхе!"
    testcase d_0033:
        description "chapters/25/script-ch25_2.rpy:557 …"
        $ qa_reset_state()
        run Jump("ch25_2_scene_927")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0034:
        description "chapters/25/script-ch25_2.rpy:629 Нет."
        $ qa_reset_state()
        run Jump("ch25_2_scene_931")
        advance until "Нет." timeout 60.0
        assert "Нет."
    testcase d_0035:
        description "chapters/25/script-ch25_2.rpy:642 …"
        $ qa_reset_state()
        run Jump("ch25_2_scene_931")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0036:
        description "chapters/25/script-ch25_2.rpy:680 …"
        $ qa_reset_state()
        run Jump("ch25_2_scene_931")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0037:
        description "chapters/25/script-ch25_2.rpy:707 …"
        $ qa_reset_state()
        run Jump("ch25_2_scene_932")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0038:
        description "chapters/25/script-ch25_2.rpy:719 Хирага-кун, ты в порядке?"
        $ qa_reset_state()
        run Jump("ch25_2_scene_932")
        advance until "Хирага-кун, ты в порядке?" timeout 60.0
        assert "Хирага-кун, ты в порядке?"
    testcase d_0039:
        description "chapters/25/script-ch25_2.rpy:757 Э?"
        $ qa_reset_state()
        run Jump("ch25_2_scene_932")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0040:
        description "chapters/25/script-ch25_2.rpy:760 …"
        $ qa_reset_state()
        run Jump("ch25_2_scene_932")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0041:
        description "chapters/25/script-ch25_3.rpy:55 Кирхе!"
        $ qa_reset_state()
        run Jump("ch25_3_scene_933")
        advance until "Кирхе!" timeout 60.0
        assert "Кирхе!"
    testcase d_0042:
        description "chapters/25/script-ch25_3.rpy:72 …!?"
        $ qa_reset_state()
        run Jump("ch25_3_scene_933")
        advance until "…!?" timeout 60.0
        assert "…!?"
    testcase d_0043:
        description "chapters/25/script-ch25_3.rpy:84 …Хирага-кун."
        $ qa_reset_state()
        run Jump("ch25_3_scene_933")
        advance until "…Хирага-кун." timeout 60.0
        assert "…Хирага-кун."
    testcase d_0044:
        description "chapters/25/script-ch25_3.rpy:106 …"
        $ qa_reset_state()
        run Jump("ch25_3_scene_933")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0045:
        description "chapters/25/script-ch25_3.rpy:141 …"
        $ qa_reset_state()
        run Jump("ch25_3_scene_933")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0046:
        description "chapters/25/script-ch25_3.rpy:209 Э-э!?"
        $ qa_reset_state()
        run Jump("ch25_3_scene_933")
        advance until "Э-э!?" timeout 60.0
        assert "Э-э!?"
    testcase d_0047:
        description "chapters/25/script-ch25_3.rpy:245 …"
        $ qa_reset_state()
        run Jump("ch25_3_scene_933")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0048:
        description "chapters/25/script-ch25_3.rpy:341 Э?"
        $ qa_reset_state()
        run Jump("ch25_3_scene_933")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0049:
        description "chapters/25/script-ch25_3.rpy:353 Это…"
        $ qa_reset_state()
        run Jump("ch25_3_scene_933")
        advance until "Это…" timeout 60.0
        assert "Это…"
    testcase d_0050:
        description "chapters/25/script-ch25_3.rpy:360 Серьёзно?"
        $ qa_reset_state()
        run Jump("ch25_3_scene_933")
        advance until "Серьёзно?" timeout 60.0
        assert "Серьёзно?"
    testcase d_0051:
        description "chapters/25/script-ch25_3.rpy:366 …"
        $ qa_reset_state()
        run Jump("ch25_3_scene_933")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0052:
        description "chapters/25/script-ch25_3.rpy:401 …"
        $ qa_reset_state()
        run Jump("ch25_3_scene_933")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0053:
        description "chapters/25/script-ch25_3.rpy:444 …"
        $ qa_reset_state()
        run Jump("ch25_3_scene_933")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0054:
        description "chapters/25/script-ch25_3.rpy:482 …"
        $ qa_reset_state()
        run Jump("ch25_3_scene_1214")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0055:
        description "chapters/25/script-ch25_3.rpy:490 …"
        $ qa_reset_state()
        run Jump("ch25_3_scene_1214")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0056:
        description "chapters/25/script-ch25_3.rpy:499 …"
        $ qa_reset_state()
        run Jump("ch25_3_scene_1214")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0057:
        description "chapters/25/script-ch25_3.rpy:703 Как прикажете."
        $ qa_reset_state()
        run Jump("ch25_3_scene_1218")
        advance until "Как прикажете." timeout 60.0
        assert "Как прикажете."
    testcase d_0058:
        description "chapters/25/script-ch25_4.rpy:24 Что?"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1513")
        advance until "Что?" timeout 60.0
        assert "Что?"
    testcase d_0059:
        description "chapters/25/script-ch25_4.rpy:36 …?"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1513")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0060:
        description "chapters/25/script-ch25_4.rpy:104 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1515")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0061:
        description "chapters/25/script-ch25_4.rpy:130 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1516")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0062:
        description "chapters/25/script-ch25_4.rpy:172 Мм…"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1517")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0063:
        description "chapters/25/script-ch25_4.rpy:182 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1517")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0064:
        description "chapters/25/script-ch25_4.rpy:202 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1517")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0065:
        description "chapters/25/script-ch25_4.rpy:258 Как прикажете."
        $ qa_reset_state()
        run Jump("ch25_4_scene_1518")
        advance until "Как прикажете." timeout 60.0
        assert "Как прикажете."
    testcase d_0066:
        description "chapters/25/script-ch25_4.rpy:353 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1521")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0067:
        description "chapters/25/script-ch25_4.rpy:405 ???"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1522")
        advance until "???" timeout 60.0
        assert "???"
    testcase d_0068:
        description "chapters/25/script-ch25_4.rpy:451 ???"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1523")
        advance until "???" timeout 60.0
        assert "???"
    testcase d_0069:
        description "chapters/25/script-ch25_4.rpy:460 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1523")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0070:
        description "chapters/25/script-ch25_4.rpy:534 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1525")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0071:
        description "chapters/25/script-ch25_4.rpy:543 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1525")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0072:
        description "chapters/25/script-ch25_4.rpy:581 …?"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1526")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0073:
        description "chapters/25/script-ch25_4.rpy:601 Прости."
        $ qa_reset_state()
        run Jump("ch25_4_scene_1527")
        advance until "Прости." timeout 60.0
        assert "Прости."
    testcase d_0074:
        description "chapters/25/script-ch25_4.rpy:658 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1528")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0075:
        description "chapters/25/script-ch25_4.rpy:674 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1528")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0076:
        description "chapters/25/script-ch25_4.rpy:683 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1528")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0077:
        description "chapters/25/script-ch25_4.rpy:698 Вот как…"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1528")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0078:
        description "chapters/25/script-ch25_4.rpy:722 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1529")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0079:
        description "chapters/25/script-ch25_4.rpy:731 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1529")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0080:
        description "chapters/25/script-ch25_4.rpy:778 …?"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1531")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0081:
        description "chapters/25/script-ch25_4.rpy:796 Серьёзно?"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1531")
        advance until "Серьёзно?" timeout 60.0
        assert "Серьёзно?"
    testcase d_0082:
        description "chapters/25/script-ch25_4.rpy:805 …"
        $ qa_reset_state()
        run Jump("ch25_4_scene_1531")
        advance until "…" timeout 60.0
        assert "…"
