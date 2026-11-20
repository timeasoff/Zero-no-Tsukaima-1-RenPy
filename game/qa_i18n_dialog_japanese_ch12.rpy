# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 12.
testsuite qa_i18n_dialog_japanese_ch12:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/12/script-ch12_1.rpy:115 ……。"
        $ qa_reset_state()
        run Jump("ch12_1_scene_510")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0001:
        description "chapters/12/script-ch12_1.rpy:289 ……。"
        $ qa_reset_state()
        run Jump("ch12_1_scene_515")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0002:
        description "chapters/12/script-ch12_1.rpy:538 春奈？"
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "春奈？" timeout 60.0
        assert "春奈？"
    testcase d_0003:
        description "chapters/12/script-ch12_1.rpy:542 はい。"
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0004:
        description "chapters/12/script-ch12_1.rpy:566 はぁい。"
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "はぁい。" timeout 60.0
        assert "はぁい。"
    testcase d_0005:
        description "chapters/12/script-ch12_1.rpy:598 いいっ！？"
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0006:
        description "chapters/12/script-ch12_1.rpy:608 ……。"
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0007:
        description "chapters/12/script-ch12_1.rpy:629 ……。"
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0008:
        description "chapters/12/script-ch12_1.rpy:669 ……。"
        $ qa_reset_state()
        run Jump("ch12_1_scene_517")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0009:
        description "chapters/12/script-ch12_1.rpy:778 あなたは？"
        $ qa_reset_state()
        run Jump("ch12_1_scene_519")
        advance until "あなたは？" timeout 60.0
        assert "あなたは？"
    testcase d_0010:
        description "chapters/12/script-ch12_2.rpy:48 春奈……。"
        $ qa_reset_state()
        run Jump("ch12_2_scene_525")
        advance until "春奈……。" timeout 60.0
        assert "春奈……。"
    testcase d_0011:
        description "chapters/12/script-ch12_2.rpy:169 うるさいうるさい！"
        $ qa_reset_state()
        run Jump("ch12_2_scene_526")
        advance until "うるさいうるさい！" timeout 60.0
        assert "うるさいうるさい！"
    testcase d_0012:
        description "chapters/12/script-ch12_2.rpy:222 うわっ！"
        $ qa_reset_state()
        run Jump("ch12_2_scene_526")
        advance until "うわっ！" timeout 60.0
        assert "うわっ！"
    testcase d_0013:
        description "chapters/12/script-ch12_2.rpy:633 うるさいうるさい！"
        $ qa_reset_state()
        run Jump("ch12_2_scene_532")
        advance until "うるさいうるさい！" timeout 60.0
        assert "うるさいうるさい！"
    testcase d_0014:
        description "chapters/12/script-ch12_2.rpy:830 ……。"
        $ qa_reset_state()
        run Jump("ch12_2_scene_533")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0015:
        description "chapters/12/script-ch12_3.rpy:53 いいっ！？"
        $ qa_reset_state()
        run Jump("ch12_3_scene_536")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0016:
        description "chapters/12/script-ch12_3.rpy:208 ……。"
        $ qa_reset_state()
        run Jump("ch12_3_scene_538")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0017:
        description "chapters/12/script-ch12_3.rpy:255 ……。"
        $ qa_reset_state()
        run Jump("ch12_3_scene_538")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0018:
        description "chapters/12/script-ch12_3.rpy:404 ……。"
        $ qa_reset_state()
        run Jump("ch12_3_scene_539")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0019:
        description "chapters/12/script-ch12_3.rpy:478 ……。"
        $ qa_reset_state()
        run Jump("ch12_3_scene_539")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0020:
        description "chapters/12/script-ch12_3.rpy:482 ……。"
        $ qa_reset_state()
        run Jump("ch12_3_scene_539")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0021:
        description "chapters/12/script-ch12_3.rpy:510 ……。"
        $ qa_reset_state()
        run Jump("ch12_3_scene_539")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0022:
        description "chapters/12/script-ch12_3.rpy:637 ……えっ？"
        $ qa_reset_state()
        run Jump("ch12_3_scene_540")
        advance until "……えっ？" timeout 60.0
        assert "……えっ？"
    testcase d_0023:
        description "chapters/12/script-ch12_3.rpy:641 ……。"
        $ qa_reset_state()
        run Jump("ch12_3_scene_540")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0024:
        description "chapters/12/script-ch12_3.rpy:699 ……。"
        $ qa_reset_state()
        run Jump("ch12_3_scene_541")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0025:
        description "chapters/12/script-ch12_4.rpy:46 ええ、そうなんですよ。"
        $ qa_reset_state()
        run Jump("ch12_4_scene_544")
        advance until "ええ、そうなんですよ。" timeout 60.0
        assert "ええ、そうなんですよ。"
    testcase d_0026:
        description "chapters/12/script-ch12_4.rpy:123 ……。"
        $ qa_reset_state()
        run Jump("ch12_4_scene_544")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0027:
        description "chapters/12/script-ch12_4.rpy:152 そうか。"
        $ qa_reset_state()
        run Jump("ch12_4_scene_544")
        advance until "そうか。" timeout 60.0
        assert "そうか。"
    testcase d_0028:
        description "chapters/12/script-ch12_4.rpy:281 そうか。"
        $ qa_reset_state()
        run Jump("ch12_4_scene_548")
        advance until "そうか。" timeout 60.0
        assert "そうか。"
    testcase d_0029:
        description "chapters/12/script-ch12_4.rpy:376 へ?"
        $ qa_reset_state()
        run Jump("ch12_4_scene_548")
        advance until "へ?" timeout 60.0
        assert "へ?"
