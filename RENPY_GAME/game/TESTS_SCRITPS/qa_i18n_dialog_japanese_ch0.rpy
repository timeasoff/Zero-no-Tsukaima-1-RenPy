# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 0.
testsuite qa_i18n_dialog_japanese_ch0:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/0/script-ch0.rpy:11 どこで爆発だ！"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "どこで爆発だ！" timeout 60.0
        assert "どこで爆発だ！"
    testcase d_0001:
        description "chapters/0/script-ch0.rpy:16 は、大通りに面した通りで数回、爆薬による爆発が確認されています。"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "は、大通りに面した通りで数回、爆薬による爆発が確認されています。" timeout 60.0
        assert "は、大通りに面した通りで数回、爆薬による爆発が確認されています。"
    testcase d_0002:
        description "chapters/0/script-ch0.rpy:19 はやく消火班をまわせ。これ以上被害を増やすな！"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "はやく消火班をまわせ。これ以上被害を増やすな！" timeout 60.0
        assert "はやく消火班をまわせ。これ以上被害を増やすな！"
    testcase d_0003:
        description "chapters/0/script-ch0.rpy:22 はっ！"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "はっ！" timeout 60.0
        assert "はっ！"
    testcase d_0004:
        description "chapters/0/script-ch0.rpy:28 ははははははっ。いつもご苦労だな。"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "ははははははっ。いつもご苦労だな。" timeout 60.0
        assert "ははははははっ。いつもご苦労だな。"
    testcase d_0005:
        description "chapters/0/script-ch0.rpy:33 どこだ！"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "どこだ！" timeout 60.0
        assert "どこだ！"
    testcase d_0006:
        description "chapters/0/script-ch0.rpy:37 隊長、あの屋敷の上にいます。"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "隊長、あの屋敷の上にいます。" timeout 60.0
        assert "隊長、あの屋敷の上にいます。"
    testcase d_0007:
        description "chapters/0/script-ch0.rpy:43 今日はここまでにしておこう。とっとと、消火でもしておくんだな。"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "今日はここまでにしておこう。とっとと、消火でもしておくんだな。" timeout 60.0
        assert "今日はここまでにしておこう。とっとと、消火でもしておくんだな。"
    testcase d_0008:
        description "chapters/0/script-ch0.rpy:46 貴様、何が目的だ！"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "貴様、何が目的だ！" timeout 60.0
        assert "貴様、何が目的だ！"
    testcase d_0009:
        description "chapters/0/script-ch0.rpy:49 目的？この国のすべてのことわりを破壊することさ！"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "目的？この国のすべてのことわりを破壊することさ！" timeout 60.0
        assert "目的？この国のすべてのことわりを破壊することさ！"
    testcase d_0010:
        description "chapters/0/script-ch0.rpy:52 な……！"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0011:
        description "chapters/0/script-ch0.rpy:55 せいぜい、その時まで、日々の生活を大切にするんだね。それじゃ。"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "せいぜい、その時まで、日々の生活を大切にするんだね。それじゃ。" timeout 60.0
        assert "せいぜい、その時まで、日々の生活を大切にするんだね。それじゃ。"
    testcase d_0012:
        description "chapters/0/script-ch0.rpy:60 き、消えた。"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "き、消えた。" timeout 60.0
        assert "き、消えた。"
    testcase d_0013:
        description "chapters/0/script-ch0.rpy:63 お、追え。今すぐに捕まえろ！"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "お、追え。今すぐに捕まえろ！" timeout 60.0
        assert "お、追え。今すぐに捕まえろ！"
    testcase d_0014:
        description "chapters/0/script-ch0.rpy:66 はっ！"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "はっ！" timeout 60.0
        assert "はっ！"
