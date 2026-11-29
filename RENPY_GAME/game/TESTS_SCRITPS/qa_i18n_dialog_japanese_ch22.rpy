# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 22.
testsuite qa_i18n_dialog_japanese_ch22:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/22/script-ch22.rpy:526 なによ、それ。"
        $ qa_reset_state()
        run Jump("ch22_1_scene_812")
        advance until "なによ、それ。" timeout 60.0
        assert "なによ、それ。"
    testcase d_0001:
        description "chapters/22/script-ch22.rpy:591 はい、分かりました。"
        $ qa_reset_state()
        run Jump("ch22_1_scene_812")
        advance until "はい、分かりました。" timeout 60.0
        assert "はい、分かりました。"
    testcase d_0002:
        description "chapters/22/script-ch22_2.rpy:458 うわっ！"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "うわっ！" timeout 60.0
        assert "うわっ！"
    testcase d_0003:
        description "chapters/22/script-ch22_2.rpy:504 はいはい。"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "はいはい。" timeout 60.0
        assert "はいはい。"
    testcase d_0004:
        description "chapters/22/script-ch22_2.rpy:517 ……。"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0005:
        description "chapters/22/script-ch22_2.rpy:551 駄目です！"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "駄目です！" timeout 60.0
        assert "駄目です！"
    testcase d_0006:
        description "chapters/22/script-ch22_2.rpy:599 ……。"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0007:
        description "chapters/22/script-ch22_2.rpy:603 ……。"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0008:
        description "chapters/22/script-ch22_2.rpy:638 うわっ！"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "うわっ！" timeout 60.0
        assert "うわっ！"
    testcase d_0009:
        description "chapters/22/script-ch22_2.rpy:642 ……。"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0010:
        description "chapters/22/script-ch22_2.rpy:755 ……。"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0011:
        description "chapters/22/script-ch22_2.rpy:759 ……。"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0012:
        description "chapters/22/script-ch22_2.rpy:763 ……。"
        $ qa_reset_state()
        run Jump("ch22_2_scene_817")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0013:
        description "chapters/22/script-ch22_2.rpy:1054 へ?"
        $ qa_reset_state()
        run Jump("ch22_2_scene_821")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0014:
        description "chapters/22/script-ch22_2.rpy:1156 ……。"
        $ qa_reset_state()
        run Jump("ch22_2_scene_823")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0015:
        description "chapters/22/script-ch22_2.rpy:1192 ……。"
        $ qa_reset_state()
        run Jump("ch22_2_scene_823")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0016:
        description "chapters/22/script-ch22_3.rpy:1186 なあに?"
        $ qa_reset_state()
        run Jump("ch22_3_scene_832")
        advance until "なあに?" timeout 60.0
        assert "なあに?"
    testcase d_0017:
        description "chapters/22/script-ch22_4.rpy:1006 分かった。"
        $ qa_reset_state()
        run Jump("ch22_4_scene_838")
        advance until "分かった。" timeout 60.0
        assert "分かった。"
    testcase d_0018:
        description "chapters/22/script-ch22_4.rpy:1073 これ。"
        $ qa_reset_state()
        run Jump("ch22_4_scene_839")
        advance until "これ。" timeout 60.0
        assert "これ。"
    testcase d_0019:
        description "chapters/22/script-ch22_4.rpy:1358 ふむ。"
        $ qa_reset_state()
        run Jump("ch22_4_scene_844")
        advance until "ふむ。" timeout 60.0
        assert "ふむ。"
    testcase d_0020:
        description "chapters/22/script-ch22_4.rpy:1396 ……。"
        $ qa_reset_state()
        run Jump("ch22_4_scene_844")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0021:
        description "chapters/22/script-ch22_4.rpy:1431 ……。"
        $ qa_reset_state()
        run Jump("ch22_4_scene_844")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0022:
        description "chapters/22/script-ch22_4.rpy:1476 へ?"
        $ qa_reset_state()
        run Jump("ch22_4_scene_844")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0023:
        description "chapters/22/script-ch22_4.rpy:1502 そうなんですか?"
        $ qa_reset_state()
        run Jump("ch22_4_scene_845")
        advance until "そうなんですか?" timeout 60.0
        assert "そうなんですか?"
    testcase d_0024:
        description "chapters/22/script-ch22_4.rpy:1558 ……。"
        $ qa_reset_state()
        run Jump("ch22_4_scene_847")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0025:
        description "chapters/22/script-ch22_4.rpy:1591 へ?"
        $ qa_reset_state()
        run Jump("ch22_4_scene_848")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0026:
        description "chapters/22/script-ch22_4.rpy:1676 シエスタ……。"
        $ qa_reset_state()
        run Jump("ch22_4_scene_848")
        advance until "シエスタ……。" timeout 60.0
        assert "シエスタ……。"
    testcase d_0027:
        description "chapters/22/script-ch22_5.rpy:96 ん?"
        $ qa_reset_state()
        run Jump("ch22_5_scene_1209")
        advance until "ん?" timeout 60.0
        assert "ん?"
    testcase d_0028:
        description "chapters/22/script-ch22_5.rpy:290 そうなんですか?"
        $ qa_reset_state()
        run Jump("ch22_5_scene_1213")
        advance until "そうなんですか?" timeout 60.0
        assert "そうなんですか?"
    testcase d_0029:
        description "chapters/22/script-ch22_5.rpy:318 へえ。"
        $ qa_reset_state()
        run Jump("ch22_5_scene_1213")
        advance until "へえ。" timeout 60.0
        assert "へえ。"
    testcase d_0030:
        description "chapters/22/script-ch22_5.rpy:330 ん?"
        $ qa_reset_state()
        run Jump("ch22_5_scene_1213")
        advance until "ん?" timeout 60.0
        assert "ん?"
