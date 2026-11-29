# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 14.
testsuite qa_i18n_dialog_japanese_ch14:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/14/script-ch14_1.rpy:195 そりゃそうだけど。"
        $ qa_reset_state()
        run Jump("ch14_1_scene_580")
        advance until "そりゃそうだけど。" timeout 60.0
        assert "そりゃそうだけど。"
    testcase d_0001:
        description "chapters/14/script-ch14_1.rpy:288 ……。"
        $ qa_reset_state()
        run Jump("ch14_1_scene_583")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0002:
        description "chapters/14/script-ch14_1.rpy:394 そ、そうなんだぁ。"
        $ qa_reset_state()
        run Jump("ch14_1_scene_586")
        advance until "そ、そうなんだぁ。" timeout 60.0
        assert "そ、そうなんだぁ。"
    testcase d_0003:
        description "chapters/14/script-ch14_1.rpy:636 ……。"
        $ qa_reset_state()
        run Jump("ch14_1_scene_593")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0004:
        description "chapters/14/script-ch14_1.rpy:654 ……。"
        $ qa_reset_state()
        run Jump("ch14_1_scene_593")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0005:
        description "chapters/14/script-ch14_1.rpy:694 へ?"
        $ qa_reset_state()
        run Jump("ch14_1_scene_593")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0006:
        description "chapters/14/script-ch14_1.rpy:699 いいっ！？"
        $ qa_reset_state()
        run Jump("ch14_1_scene_593")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0007:
        description "chapters/14/script-ch14_1.rpy:710 ……。"
        $ qa_reset_state()
        run Jump("ch14_1_scene_593")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0008:
        description "chapters/14/script-ch14_1.rpy:737 ……。"
        $ qa_reset_state()
        run Jump("ch14_1_scene_593")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0009:
        description "chapters/14/script-ch14_1.rpy:819 ……。"
        $ qa_reset_state()
        run Jump("ch14_1_scene_594")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0010:
        description "chapters/14/script-ch14_1.rpy:826 ……。"
        $ qa_reset_state()
        run Jump("ch14_1_scene_594")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0011:
        description "chapters/14/script-ch14_1.rpy:902 ……。"
        $ qa_reset_state()
        run Jump("ch14_1_scene_596")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0012:
        description "chapters/14/script-ch14_2.rpy:18 ……。"
        $ qa_reset_state()
        run Jump("ch14_2_scene_1485")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0013:
        description "chapters/14/script-ch14_2.rpy:69 そりゃ、まあな。"
        $ qa_reset_state()
        run Jump("ch14_2_scene_1486")
        advance until "そりゃ、まあな。" timeout 60.0
        assert "そりゃ、まあな。"
    testcase d_0014:
        description "chapters/14/script-ch14_2.rpy:99 ふう......。"
        $ qa_reset_state()
        run Jump("ch14_2_scene_1486")
        advance until "ふう......。" timeout 60.0
        assert "ふう......。"
    testcase d_0015:
        description "chapters/14/script-ch14_2.rpy:148 うん……。"
        $ qa_reset_state()
        run Jump("ch14_2_scene_1487")
        advance until "うん……。" timeout 60.0
        assert "うん……。"
    testcase d_0016:
        description "chapters/14/script-ch14_2.rpy:200 そうなんだ......。"
        $ qa_reset_state()
        run Jump("ch14_2_scene_1488")
        advance until "そうなんだ......。" timeout 60.0
        assert "そうなんだ......。"
    testcase d_0017:
        description "chapters/14/script-ch14_2.rpy:210 ……えっ？"
        $ qa_reset_state()
        run Jump("ch14_2_scene_1488")
        advance until "……えっ？" timeout 60.0
        assert "……えっ？"
    testcase d_0018:
        description "chapters/14/script-ch14_3.rpy:142 ……。"
        $ qa_reset_state()
        run Jump("ch14_3_scene_599")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0019:
        description "chapters/14/script-ch14_3.rpy:310 んっ……。"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "んっ……。" timeout 60.0
        assert "んっ……。"
    testcase d_0020:
        description "chapters/14/script-ch14_3.rpy:331 ……。"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0021:
        description "chapters/14/script-ch14_3.rpy:342 ……？"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "……？" timeout 60.0
        assert "……？"
    testcase d_0022:
        description "chapters/14/script-ch14_3.rpy:348 ……？"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "……？" timeout 60.0
        assert "……？"
    testcase d_0023:
        description "chapters/14/script-ch14_3.rpy:353 ……？"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "……？" timeout 60.0
        assert "……？"
    testcase d_0024:
        description "chapters/14/script-ch14_3.rpy:363 ……。"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0025:
        description "chapters/14/script-ch14_3.rpy:377 ……。"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0026:
        description "chapters/14/script-ch14_3.rpy:392 な……！"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0027:
        description "chapters/14/script-ch14_3.rpy:676 そうよ。"
        $ qa_reset_state()
        run Jump("ch14_3_scene_608")
        advance until "そうよ。" timeout 60.0
        assert "そうよ。"
    testcase d_0028:
        description "chapters/14/script-ch14_3.rpy:683 ……。"
        $ qa_reset_state()
        run Jump("ch14_3_scene_608")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0029:
        description "chapters/14/script-ch14_4.rpy:70 ……。"
        $ qa_reset_state()
        run Jump("ch14_4_scene_609")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0030:
        description "chapters/14/script-ch14_4.rpy:74 ……。"
        $ qa_reset_state()
        run Jump("ch14_4_scene_609")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0031:
        description "chapters/14/script-ch14_4.rpy:78 ……。"
        $ qa_reset_state()
        run Jump("ch14_4_scene_609")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0032:
        description "chapters/14/script-ch14_4.rpy:177 サイト……。"
        $ qa_reset_state()
        run Jump("ch14_4_scene_611")
        advance until "サイト……。" timeout 60.0
        assert "サイト……。"
    testcase d_0033:
        description "chapters/14/script-ch14_4.rpy:352 ……。"
        $ qa_reset_state()
        run Jump("ch14_4_scene_614")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0034:
        description "chapters/14/script-ch14_4.rpy:355 ……。"
        $ qa_reset_state()
        run Jump("ch14_4_scene_614")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0035:
        description "chapters/14/script-ch14_4.rpy:429 ……？"
        $ qa_reset_state()
        run Jump("ch14_4_scene_615")
        advance until "……？" timeout 60.0
        assert "……？"
    testcase d_0036:
        description "chapters/14/script-ch14_4.rpy:458 ……？"
        $ qa_reset_state()
        run Jump("ch14_4_scene_616")
        advance until "……？" timeout 60.0
        assert "……？"
    testcase d_0037:
        description "chapters/14/script-ch14_4.rpy:467 ……。"
        $ qa_reset_state()
        run Jump("ch14_4_scene_616")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0038:
        description "chapters/14/script-ch14_4.rpy:509 ……。"
        $ qa_reset_state()
        run Jump("ch14_4_scene_617")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0039:
        description "chapters/14/script-ch14_4.rpy:577 ……。"
        $ qa_reset_state()
        run Jump("ch14_4_scene_618")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0040:
        description "chapters/14/script-ch14_4.rpy:616 ……。"
        $ qa_reset_state()
        run Jump("ch14_4_scene_618")
        advance until "……。" timeout 60.0
        assert "……。"
