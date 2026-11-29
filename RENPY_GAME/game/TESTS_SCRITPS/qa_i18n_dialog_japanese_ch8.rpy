# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 8.
testsuite qa_i18n_dialog_japanese_ch8:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/8/script-ch8_1.rpy:124 ……。"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0001:
        description "chapters/8/script-ch8_1.rpy:157 ……。"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0002:
        description "chapters/8/script-ch8_1.rpy:186 えっ……？"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "えっ……？" timeout 60.0
        assert "えっ……？"
    testcase d_0003:
        description "chapters/8/script-ch8_1.rpy:272 ……。"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0004:
        description "chapters/8/script-ch8_1.rpy:423 きゃあっ！"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "きゃあっ！" timeout 60.0
        assert "きゃあっ！"
    testcase d_0005:
        description "chapters/8/script-ch8_1.rpy:565 な……！"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0006:
        description "chapters/8/script-ch8_1.rpy:578 シエスタ？"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "シエスタ？" timeout 60.0
        assert "シエスタ？"
    testcase d_0007:
        description "chapters/8/script-ch8_1.rpy:684 んっ……。"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "んっ……。" timeout 60.0
        assert "んっ……。"
    testcase d_0008:
        description "chapters/8/script-ch8_1.rpy:790 なあに?"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "なあに?" timeout 60.0
        assert "なあに?"
    testcase d_0009:
        description "chapters/8/script-ch8_1.rpy:916 ありがとう。"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "ありがとう。" timeout 60.0
        assert "ありがとう。"
    testcase d_0010:
        description "chapters/8/script-ch8_1.rpy:971 ホント?"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0011:
        description "chapters/8/script-ch8_2.rpy:31 へ?"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0012:
        description "chapters/8/script-ch8_2.rpy:39 （今、詰め寄られたかと思ったら、暖かくて柔らかい感触が……。お姫さまの唇が……っ！）"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "（今、詰め寄られたかと思ったら、暖かくて柔らかい感触が……。お姫さまの唇が……っ！）" timeout 60.0
        assert "（今、詰め寄られたかと思ったら、暖かくて柔らかい感触が……。お姫さまの唇が……っ！）"
    testcase d_0013:
        description "chapters/8/script-ch8_2.rpy:57 ……。"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0014:
        description "chapters/8/script-ch8_2.rpy:327 駄目です！"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "駄目です！" timeout 60.0
        assert "駄目です！"
    testcase d_0015:
        description "chapters/8/script-ch8_2.rpy:446 ありがとう。"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "ありがとう。" timeout 60.0
        assert "ありがとう。"
    testcase d_0016:
        description "chapters/8/script-ch8_2.rpy:461 シエスタ……。"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "シエスタ……。" timeout 60.0
        assert "シエスタ……。"
    testcase d_0017:
        description "chapters/8/script-ch8_2.rpy:520 （虚無のことは誰にも言えないからな……）"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "（虚無のことは誰にも言えないからな……）" timeout 60.0
        assert "（虚無のことは誰にも言えないからな……）"
    testcase d_0018:
        description "chapters/8/script-ch8_2.rpy:650 ……。"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0019:
        description "chapters/8/script-ch8_2.rpy:691 ……。"
        $ qa_reset_state()
        run Jump("ch8_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0020:
        description "chapters/8/script-ch8_3.rpy:252 うん……。"
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "うん……。" timeout 60.0
        assert "うん……。"
    testcase d_0021:
        description "chapters/8/script-ch8_3.rpy:264 分かったわ。"
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0022:
        description "chapters/8/script-ch8_3.rpy:415 いいっ！？"
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0023:
        description "chapters/8/script-ch8_3.rpy:439 いいっ！？"
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0024:
        description "chapters/8/script-ch8_3.rpy:463 春奈……。"
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "春奈……。" timeout 60.0
        assert "春奈……。"
    testcase d_0025:
        description "chapters/8/script-ch8_3.rpy:495 いいっ！？"
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0026:
        description "chapters/8/script-ch8_3.rpy:761 なによ。"
        $ qa_reset_state()
        run Jump("ch8_3_425")
        advance until "なによ。" timeout 60.0
        assert "なによ。"
