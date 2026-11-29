# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 18.
testsuite qa_i18n_dialog_japanese_ch18:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/18/script-ch18_1.rpy:86 うー。"
        $ qa_reset_state()
        run Jump("ch18_1_scene_696")
        advance until "うー。" timeout 60.0
        assert "うー。"
    testcase d_0001:
        description "chapters/18/script-ch18_1.rpy:96 ……。"
        $ qa_reset_state()
        run Jump("ch18_1_scene_696")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0002:
        description "chapters/18/script-ch18_1.rpy:100 サイト？"
        $ qa_reset_state()
        run Jump("ch18_1_scene_696")
        advance until "サイト？" timeout 60.0
        assert "サイト？"
    testcase d_0003:
        description "chapters/18/script-ch18_1.rpy:116 ……。"
        $ qa_reset_state()
        run Jump("ch18_1_scene_696")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0004:
        description "chapters/18/script-ch18_1.rpy:136 なあ、ルイズ……。"
        $ qa_reset_state()
        run Jump("ch18_1_scene_696")
        advance until "なあ、ルイズ……。" timeout 60.0
        assert "なあ、ルイズ……。"
    testcase d_0005:
        description "chapters/18/script-ch18_1.rpy:460 キュルケ！"
        $ qa_reset_state()
        run Jump("ch18_1_scene_701")
        advance until "キュルケ！" timeout 60.0
        assert "キュルケ！"
    testcase d_0006:
        description "chapters/18/script-ch18_1.rpy:501 へ?"
        $ qa_reset_state()
        run Jump("ch18_1_scene_701")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0007:
        description "chapters/18/script-ch18_1.rpy:526 何！"
        $ qa_reset_state()
        run Jump("ch18_1_scene_701")
        advance until "何！" timeout 60.0
        assert "何！"
    testcase d_0008:
        description "chapters/18/script-ch18_1.rpy:589 ……。"
        $ qa_reset_state()
        run Jump("ch18_1_scene_701")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0009:
        description "chapters/18/script-ch18_2.rpy:58 ……。"
        $ qa_reset_state()
        run Jump("ch18_2_scene_706")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0010:
        description "chapters/18/script-ch18_2.rpy:146 いや、その……。"
        $ qa_reset_state()
        run Jump("ch18_2_scene_706")
        advance until "いや、その……。" timeout 60.0
        assert "いや、その……。"
    testcase d_0011:
        description "chapters/18/script-ch18_2.rpy:167 ……。"
        $ qa_reset_state()
        run Jump("ch18_2_scene_706")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0012:
        description "chapters/18/script-ch18_2.rpy:217 ……。"
        $ qa_reset_state()
        run Jump("ch18_2_scene_706")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0013:
        description "chapters/18/script-ch18_2.rpy:265 ……。"
        $ qa_reset_state()
        run Jump("ch18_2_scene_706")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0014:
        description "chapters/18/script-ch18_2.rpy:471 ……。"
        $ qa_reset_state()
        run Jump("ch18_2_scene_707")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0015:
        description "chapters/18/script-ch18_2.rpy:481 はい。"
        $ qa_reset_state()
        run Jump("ch18_2_scene_707")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0016:
        description "chapters/18/script-ch18_2.rpy:548 ……。"
        $ qa_reset_state()
        run Jump("ch18_2_scene_707")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0017:
        description "chapters/18/script-ch18_2.rpy:664 いいっ！？"
        $ qa_reset_state()
        run Jump("ch18_2_scene_708")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0018:
        description "chapters/18/script-ch18_2.rpy:675 ……。"
        $ qa_reset_state()
        run Jump("ch18_2_scene_708")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0019:
        description "chapters/18/script-ch18_2.rpy:987 はあ。"
        $ qa_reset_state()
        run Jump("ch18_2_scene_712")
        advance until "はあ。" timeout 60.0
        assert "はあ。"
    testcase d_0020:
        description "chapters/18/script-ch18_2.rpy:1028 へ?"
        $ qa_reset_state()
        run Jump("ch18_2_scene_712")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0021:
        description "chapters/18/script-ch18_2.rpy:1132 分かった。"
        $ qa_reset_state()
        run Jump("ch18_2_scene_713")
        advance until "分かった。" timeout 60.0
        assert "分かった。"
    testcase d_0022:
        description "chapters/18/script-ch18_3.rpy:117 ……。"
        $ qa_reset_state()
        run Jump("ch18_3_scene_717")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0023:
        description "chapters/18/script-ch18_3.rpy:139 ……。"
        $ qa_reset_state()
        run Jump("ch18_3_scene_717")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0024:
        description "chapters/18/script-ch18_4.rpy:191 サイト……。"
        $ qa_reset_state()
        run Jump("ch18_4_scene_727")
        advance until "サイト……。" timeout 60.0
        assert "サイト……。"
    testcase d_0025:
        description "chapters/18/script-ch18_4.rpy:213 ルイズ？"
        $ qa_reset_state()
        run Jump("ch18_4_scene_727")
        advance until "ルイズ？" timeout 60.0
        assert "ルイズ？"
    testcase d_0026:
        description "chapters/18/script-ch18_4.rpy:229 ……。"
        $ qa_reset_state()
        run Jump("ch18_4_scene_727")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0027:
        description "chapters/18/script-ch18_4.rpy:269 なあ、ルイズ……。"
        $ qa_reset_state()
        run Jump("ch18_4_scene_727")
        advance until "なあ、ルイズ……。" timeout 60.0
        assert "なあ、ルイズ……。"
    testcase d_0028:
        description "chapters/18/script-ch18_4.rpy:285 ……。"
        $ qa_reset_state()
        run Jump("ch18_4_scene_727")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0029:
        description "chapters/18/script-ch18_4.rpy:383 そうなんだ......。"
        $ qa_reset_state()
        run Jump("ch18_4_scene_728")
        advance until "そうなんだ......。" timeout 60.0
        assert "そうなんだ......。"
    testcase d_0030:
        description "chapters/18/script-ch18_4.rpy:794 んっ……。"
        $ qa_reset_state()
        run Jump("ch18_4_scene_733")
        advance until "んっ……。" timeout 60.0
        assert "んっ……。"
    testcase d_0031:
        description "chapters/18/script-ch18_4.rpy:805 やります。"
        $ qa_reset_state()
        run Jump("ch18_4_scene_733")
        advance until "やります。" timeout 60.0
        assert "やります。"
    testcase d_0032:
        description "chapters/18/script-ch18_4.rpy:1069 そうなんだ......。"
        $ qa_reset_state()
        run Jump("ch18_4_scene_737")
        advance until "そうなんだ......。" timeout 60.0
        assert "そうなんだ......。"
