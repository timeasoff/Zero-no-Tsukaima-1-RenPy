# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 7.
testsuite qa_i18n_dialog_japanese_ch7:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/7/script-ch7_1.rpy:163 ええ、そうなんですよ。"
        $ qa_reset_state()
        run Jump("ch7")
        advance until "ええ、そうなんですよ。" timeout 60.0
        assert "ええ、そうなんですよ。"
    testcase d_0001:
        description "chapters/7/script-ch7_1.rpy:316 特に意味はない。"
        $ qa_reset_state()
        run Jump("ch7")
        advance until "特に意味はない。" timeout 60.0
        assert "特に意味はない。"
    testcase d_0002:
        description "chapters/7/script-ch7_1.rpy:481 なあ、ルイズ……。"
        $ qa_reset_state()
        run Jump("ch7")
        advance until "なあ、ルイズ……。" timeout 60.0
        assert "なあ、ルイズ……。"
    testcase d_0003:
        description "chapters/7/script-ch7_1.rpy:551 分かったわ。"
        $ qa_reset_state()
        run Jump("ch7")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0004:
        description "chapters/7/script-ch7_1.rpy:614 は、はい。"
        $ qa_reset_state()
        run Jump("ch7")
        advance until "は、はい。" timeout 60.0
        assert "は、はい。"
    testcase d_0005:
        description "chapters/7/script-ch7_1.rpy:1018 それは……。"
        $ qa_reset_state()
        run Jump("ch7")
        advance until "それは……。" timeout 60.0
        assert "それは……。"
    testcase d_0006:
        description "chapters/7/script-ch7_2.rpy:369 分かったわ。"
        $ qa_reset_state()
        run Jump("ch7_2")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0007:
        description "chapters/7/script-ch7_2.rpy:692 なんですってー！"
        $ qa_reset_state()
        run Jump("ch7_2")
        advance until "なんですってー！" timeout 60.0
        assert "なんですってー！"
    testcase d_0008:
        description "chapters/7/script-ch7_3.rpy:513 はい……。"
        $ qa_reset_state()
        run Jump("ch7_3_s1169")
        advance until "はい……。" timeout 60.0
        assert "はい……。"
    testcase d_0009:
        description "chapters/7/script-ch7_3.rpy:559 それは……。"
        $ qa_reset_state()
        run Jump("ch7_3_s1169")
        advance until "それは……。" timeout 60.0
        assert "それは……。"
    testcase d_0010:
        description "chapters/7/script-ch7_3.rpy:692 ......そう。"
        $ qa_reset_state()
        run Jump("ch7_3_s1169")
        advance until "......そう。" timeout 60.0
        assert "......そう。"
    testcase d_0011:
        description "chapters/7/script-ch7_3.rpy:706 すぅ……。すぅ……。"
        $ qa_reset_state()
        run Jump("ch7_3_s1169")
        advance until "すぅ……。すぅ……。" timeout 60.0
        assert "すぅ……。すぅ……。"
