# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 11.
testsuite qa_i18n_dialog_japanese_ch11:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/11/script-ch11_1.rpy:126 な……！"
        $ qa_reset_state()
        run Jump("ch11")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0001:
        description "chapters/11/script-ch11_1.rpy:212 ……。"
        $ qa_reset_state()
        run Jump("ch11")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0002:
        description "chapters/11/script-ch11_2.rpy:109 ああ。"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "ああ。" timeout 60.0
        assert "ああ。"
    testcase d_0003:
        description "chapters/11/script-ch11_2.rpy:161 そう……だね。"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "そう……だね。" timeout 60.0
        assert "そう……だね。"
    testcase d_0004:
        description "chapters/11/script-ch11_2.rpy:187 ……。"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0005:
        description "chapters/11/script-ch11_2.rpy:205 ああ。"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "ああ。" timeout 60.0
        assert "ああ。"
    testcase d_0006:
        description "chapters/11/script-ch11_2.rpy:209 ……。"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0007:
        description "chapters/11/script-ch11_2.rpy:246 大丈夫。"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "大丈夫。" timeout 60.0
        assert "大丈夫。"
    testcase d_0008:
        description "chapters/11/script-ch11_2.rpy:319 ……。"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0009:
        description "chapters/11/script-ch11_2.rpy:325 春奈……。"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "春奈……。" timeout 60.0
        assert "春奈……。"
    testcase d_0010:
        description "chapters/11/script-ch11_2.rpy:339 ……。"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0011:
        description "chapters/11/script-ch11_2.rpy:378 は、はい。"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until "は、はい。" timeout 60.0
        assert "は、はい。"
    testcase d_0012:
        description "chapters/11/script-ch11_2.rpy:417 じゃあ、頑張ってな。"
        $ qa_reset_state()
        run Jump("ch11_2_scene_474")
        advance until "じゃあ、頑張ってな。" timeout 60.0
        assert "じゃあ、頑張ってな。"
    testcase d_0013:
        description "chapters/11/script-ch11_2.rpy:440 手紙、書くよ。"
        $ qa_reset_state()
        run Jump("ch11_2_scene_475")
        advance until "手紙、書くよ。" timeout 60.0
        assert "手紙、書くよ。"
    testcase d_0014:
        description "chapters/11/script-ch11_2.rpy:528 春奈……。"
        $ qa_reset_state()
        run Jump("ch11_2_scene_477")
        advance until "春奈……。" timeout 60.0
        assert "春奈……。"
    testcase d_0015:
        description "chapters/11/script-ch11_3.rpy:42 ……。"
        $ qa_reset_state()
        run Jump("ch11_3_scene_478")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0016:
        description "chapters/11/script-ch11_3.rpy:62 な……！"
        $ qa_reset_state()
        run Jump("ch11_3_scene_478")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0017:
        description "chapters/11/script-ch11_3.rpy:95 ……。"
        $ qa_reset_state()
        run Jump("ch11_3_scene_478")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0018:
        description "chapters/11/script-ch11_3.rpy:277 ……。"
        $ qa_reset_state()
        run Jump("ch11_3_scene_483")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0019:
        description "chapters/11/script-ch11_3.rpy:342 ……。"
        $ qa_reset_state()
        run Jump("ch11_3_scene_483")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0020:
        description "chapters/11/script-ch11_3.rpy:460 ……。"
        $ qa_reset_state()
        run Jump("ch11_3_scene_484")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0021:
        description "chapters/11/script-ch11_3.rpy:463 ……。"
        $ qa_reset_state()
        run Jump("ch11_3_scene_484")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0022:
        description "chapters/11/script-ch11_3.rpy:621 へっ?なにこれ?"
        $ qa_reset_state()
        run Jump("ch11_3_scene_486")
        advance until "へっ?なにこれ?" timeout 60.0
        assert "へっ?なにこれ?"
    testcase d_0023:
        description "chapters/11/script-ch11_3.rpy:652 へっ?なにこれ?"
        $ qa_reset_state()
        run Jump("ch11_3_scene_487")
        advance until "へっ?なにこれ?" timeout 60.0
        assert "へっ?なにこれ?"
    testcase d_0024:
        description "chapters/11/script-ch11_3.rpy:801 ……。"
        $ qa_reset_state()
        run Jump("ch11_3_scene_490")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0025:
        description "chapters/11/script-ch11_3.rpy:926 そりゃそうだけど。"
        $ qa_reset_state()
        run Jump("ch11_3_scene_495")
        advance until "そりゃそうだけど。" timeout 60.0
        assert "そりゃそうだけど。"
    testcase d_0026:
        description "chapters/11/script-ch11_4.rpy:63 ……。"
        $ qa_reset_state()
        run Jump("ch11_4_scene_500")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0027:
        description "chapters/11/script-ch11_4.rpy:68 春奈？"
        $ qa_reset_state()
        run Jump("ch11_4_scene_500")
        advance until "春奈？" timeout 60.0
        assert "春奈？"
    testcase d_0028:
        description "chapters/11/script-ch11_4.rpy:94 ……。"
        $ qa_reset_state()
        run Jump("ch11_4_scene_500")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0029:
        description "chapters/11/script-ch11_4.rpy:108 ……？"
        $ qa_reset_state()
        run Jump("ch11_4_scene_500")
        advance until "……？" timeout 60.0
        assert "……？"
    testcase d_0030:
        description "chapters/11/script-ch11_4.rpy:151 ……。"
        $ qa_reset_state()
        run Jump("ch11_4_scene_500")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0031:
        description "chapters/11/script-ch11_4.rpy:210 サイト！"
        $ qa_reset_state()
        run Jump("ch11_4_scene_502")
        advance until "サイト！" timeout 60.0
        assert "サイト！"
    testcase d_0032:
        description "chapters/11/script-ch11_4.rpy:306 ……。"
        $ qa_reset_state()
        run Jump("ch11_4_scene_504")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0033:
        description "chapters/11/script-ch11_4.rpy:354 ……。"
        $ qa_reset_state()
        run Jump("ch11_4_scene_504")
        advance until "……。" timeout 60.0
        assert "……。"
