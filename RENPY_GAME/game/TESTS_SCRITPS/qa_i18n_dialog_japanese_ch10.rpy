# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 10.
testsuite qa_i18n_dialog_japanese_ch10:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/10/script-ch10_1.rpy:79 よろしい。"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "よろしい。" timeout 60.0
        assert "よろしい。"
    testcase d_0001:
        description "chapters/10/script-ch10_1.rpy:95 ……。"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0002:
        description "chapters/10/script-ch10_1.rpy:105 ……。"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0003:
        description "chapters/10/script-ch10_1.rpy:125 あっ、平賀くん！"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "あっ、平賀くん！" timeout 60.0
        assert "あっ、平賀くん！"
    testcase d_0004:
        description "chapters/10/script-ch10_1.rpy:266 ……。"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0005:
        description "chapters/10/script-ch10_1.rpy:270 ねえ、平賀くん。"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "ねえ、平賀くん。" timeout 60.0
        assert "ねえ、平賀くん。"
    testcase d_0006:
        description "chapters/10/script-ch10_1.rpy:274 うん？"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "うん？" timeout 60.0
        assert "うん？"
    testcase d_0007:
        description "chapters/10/script-ch10_1.rpy:317 うん？"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "うん？" timeout 60.0
        assert "うん？"
    testcase d_0008:
        description "chapters/10/script-ch10_1.rpy:372 う、うん。"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "う、うん。" timeout 60.0
        assert "う、うん。"
    testcase d_0009:
        description "chapters/10/script-ch10_1.rpy:393 は、はいっ！"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "は、はいっ！" timeout 60.0
        assert "は、はいっ！"
    testcase d_0010:
        description "chapters/10/script-ch10_1.rpy:457 ……。"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0011:
        description "chapters/10/script-ch10_1.rpy:460 ……。"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0012:
        description "chapters/10/script-ch10_1.rpy:527 ……。"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0013:
        description "chapters/10/script-ch10_1.rpy:850 え、そうなのか?"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "え、そうなのか?" timeout 60.0
        assert "え、そうなのか?"
    testcase d_0014:
        description "chapters/10/script-ch10_1.rpy:866 そ、そうなんだぁ。"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "そ、そうなんだぁ。" timeout 60.0
        assert "そ、そうなんだぁ。"
    testcase d_0015:
        description "chapters/10/script-ch10_1.rpy:1090 う、うん。"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "う、うん。" timeout 60.0
        assert "う、うん。"
    testcase d_0016:
        description "chapters/10/script-ch10_1.rpy:1133 すみません。"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "すみません。" timeout 60.0
        assert "すみません。"
    testcase d_0017:
        description "chapters/10/script-ch10_1.rpy:1145 そうなんですか?"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "そうなんですか?" timeout 60.0
        assert "そうなんですか?"
    testcase d_0018:
        description "chapters/10/script-ch10_1.rpy:1217 ……。"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0019:
        description "chapters/10/script-ch10_2.rpy:88 す、すみません。"
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "す、すみません。" timeout 60.0
        assert "す、すみません。"
    testcase d_0020:
        description "chapters/10/script-ch10_2.rpy:156 す、すみません。"
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "す、すみません。" timeout 60.0
        assert "す、すみません。"
    testcase d_0021:
        description "chapters/10/script-ch10_2.rpy:233 はい、分かりました。"
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "はい、分かりました。" timeout 60.0
        assert "はい、分かりました。"
    testcase d_0022:
        description "chapters/10/script-ch10_2.rpy:291 あっ、平賀くん！"
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "あっ、平賀くん！" timeout 60.0
        assert "あっ、平賀くん！"
    testcase d_0023:
        description "chapters/10/script-ch10_2.rpy:462 まあそうですけど。"
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "まあそうですけど。" timeout 60.0
        assert "まあそうですけど。"
    testcase d_0024:
        description "chapters/10/script-ch10_2.rpy:490 へえ......。"
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "へえ......。" timeout 60.0
        assert "へえ......。"
    testcase d_0025:
        description "chapters/10/script-ch10_2.rpy:494 はい。"
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0026:
        description "chapters/10/script-ch10_2.rpy:559 はい。"
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0027:
        description "chapters/10/script-ch10_2.rpy:653 はい。"
        $ qa_reset_state()
        run Jump("ch10_2")
        advance until "はい。" timeout 60.0
        assert "はい。"
