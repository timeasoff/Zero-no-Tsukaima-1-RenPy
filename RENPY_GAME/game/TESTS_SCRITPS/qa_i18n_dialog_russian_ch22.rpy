# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 22.
testsuite qa_i18n_dialog_russian_ch22:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/22/script-ch22.rpy:526 Что это значит?"
        $ qa_reset_state()
        run Jump("ch22_1_scene_812")
        advance until "Что это значит?" timeout 60.0
        assert "Что это значит?"
    testcase d_0001:
        description "chapters/22/script-ch22.rpy:591 Да, конечно."
        $ qa_reset_state()
        run Jump("ch22_1_scene_812")
        advance until "Да, конечно." timeout 60.0
        assert "Да, конечно."
    testcase d_0002:
        description "chapters/22/script-ch22_2.rpy:458 Уо-о!"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "Уо-о!" timeout 60.0
        assert "Уо-о!"
    testcase d_0003:
        description "chapters/22/script-ch22_2.rpy:504 Да-да."
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "Да-да." timeout 60.0
        assert "Да-да."
    testcase d_0004:
        description "chapters/22/script-ch22_2.rpy:517 …"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0005:
        description "chapters/22/script-ch22_2.rpy:551 Нет!"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "Нет!" timeout 60.0
        assert "Нет!"
    testcase d_0006:
        description "chapters/22/script-ch22_2.rpy:599 …"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0007:
        description "chapters/22/script-ch22_2.rpy:603 …"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0008:
        description "chapters/22/script-ch22_2.rpy:638 Уо-о!"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "Уо-о!" timeout 60.0
        assert "Уо-о!"
    testcase d_0009:
        description "chapters/22/script-ch22_2.rpy:642 …"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0010:
        description "chapters/22/script-ch22_2.rpy:755 …"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0011:
        description "chapters/22/script-ch22_2.rpy:759 …"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0012:
        description "chapters/22/script-ch22_2.rpy:763 …"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0013:
        description "chapters/22/script-ch22_2.rpy:1054 Э?"
        $ qa_reset_state()
        run Jump("ch22_2_scene_821")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0014:
        description "chapters/22/script-ch22_2.rpy:1156 …"
        $ qa_reset_state()
        run Jump("ch22_2_scene_823")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0015:
        description "chapters/22/script-ch22_2.rpy:1192 …"
        $ qa_reset_state()
        run Jump("ch22_2_scene_823")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0016:
        description "chapters/22/script-ch22_3.rpy:1186 Что такое?"
        $ qa_reset_state()
        run Jump("ch22_3_scene_832")
        advance until "Что такое?" timeout 60.0
        assert "Что такое?"
    testcase d_0017:
        description "chapters/22/script-ch22_4.rpy:1006 Понял."
        $ qa_reset_state()
        run Jump("ch22_4_scene_838")
        advance until "Понял." timeout 60.0
        assert "Понял."
    testcase d_0018:
        description "chapters/22/script-ch22_4.rpy:1073 Это."
        $ qa_reset_state()
        run Jump("ch22_4_scene_839")
        advance until "Это." timeout 60.0
        assert "Это."
    testcase d_0019:
        description "chapters/22/script-ch22_4.rpy:1358 Хм."
        $ qa_reset_state()
        run Jump("ch22_4_scene_844")
        advance until "Хм." timeout 60.0
        assert "Хм."
    testcase d_0020:
        description "chapters/22/script-ch22_4.rpy:1396 …"
        $ qa_reset_state()
        run Jump("ch22_4_scene_844")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0021:
        description "chapters/22/script-ch22_4.rpy:1431 …"
        $ qa_reset_state()
        run Jump("ch22_4_scene_844")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0022:
        description "chapters/22/script-ch22_4.rpy:1476 Э?"
        $ qa_reset_state()
        run Jump("ch22_4_scene_844")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0023:
        description "chapters/22/script-ch22_4.rpy:1502 Вот как?"
        $ qa_reset_state()
        run Jump("ch22_4_scene_845")
        advance until "Вот как?" timeout 60.0
        assert "Вот как?"
    testcase d_0024:
        description "chapters/22/script-ch22_4.rpy:1558 …"
        $ qa_reset_state()
        run Jump("ch22_4_scene_847")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0025:
        description "chapters/22/script-ch22_4.rpy:1591 Э?"
        $ qa_reset_state()
        run Jump("ch22_4_scene_848")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0026:
        description "chapters/22/script-ch22_4.rpy:1676 Сиеста…"
        $ qa_reset_state()
        run Jump("ch22_4_scene_848")
        advance until "Сиеста…" timeout 60.0
        assert "Сиеста…"
    testcase d_0027:
        description "chapters/22/script-ch22_5.rpy:96 М-м?"
        $ qa_reset_state()
        run Jump("ch22_5_scene_1209")
        advance until "М-м?" timeout 60.0
        assert "М-м?"
    testcase d_0028:
        description "chapters/22/script-ch22_5.rpy:290 Вот как?"
        $ qa_reset_state()
        run Jump("ch22_5_scene_1213")
        advance until "Вот как?" timeout 60.0
        assert "Вот как?"
    testcase d_0029:
        description "chapters/22/script-ch22_5.rpy:318 Ого."
        $ qa_reset_state()
        run Jump("ch22_5_scene_1213")
        advance until "Ого." timeout 60.0
        assert "Ого."
    testcase d_0030:
        description "chapters/22/script-ch22_5.rpy:330 М-м?"
        $ qa_reset_state()
        run Jump("ch22_5_scene_1213")
        advance until "М-м?" timeout 60.0
        assert "М-м?"
