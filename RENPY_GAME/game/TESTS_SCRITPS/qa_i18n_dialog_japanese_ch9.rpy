# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 9.
testsuite qa_i18n_dialog_japanese_ch9:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/9/script-ch9_1.rpy:96 ……。"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0001:
        description "chapters/9/script-ch9_1.rpy:160 そうなんですか?"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "そうなんですか?" timeout 60.0
        assert "そうなんですか?"
    testcase d_0002:
        description "chapters/9/script-ch9_1.rpy:216 は、はい。"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "は、はい。" timeout 60.0
        assert "は、はい。"
    testcase d_0003:
        description "chapters/9/script-ch9_1.rpy:257 きゃっ！？"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "きゃっ！？" timeout 60.0
        assert "きゃっ！？"
    testcase d_0004:
        description "chapters/9/script-ch9_1.rpy:291 な……！"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0005:
        description "chapters/9/script-ch9_1.rpy:341 な……！"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0006:
        description "chapters/9/script-ch9_1.rpy:351 そうですね。"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "そうですね。" timeout 60.0
        assert "そうですね。"
    testcase d_0007:
        description "chapters/9/script-ch9_1.rpy:640 な……！"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "な……！" timeout 60.0
        assert "な……！"
