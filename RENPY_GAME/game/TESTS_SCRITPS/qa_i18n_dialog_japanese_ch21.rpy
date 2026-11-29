# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 21.
testsuite qa_i18n_dialog_japanese_ch21:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/21/script-ch21_1.rpy:140 ……。"
        $ qa_reset_state()
        run Jump("ch21_1_scene_771")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0001:
        description "chapters/21/script-ch21_1.rpy:211 ……。"
        $ qa_reset_state()
        run Jump("ch21_1_scene_771")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0002:
        description "chapters/21/script-ch21_1.rpy:326 はい……。"
        $ qa_reset_state()
        run Jump("ch21_1_scene_771")
        advance until "はい……。" timeout 60.0
        assert "はい……。"
    testcase d_0003:
        description "chapters/21/script-ch21_1.rpy:374 ……。"
        $ qa_reset_state()
        run Jump("ch21_1_scene_771")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0004:
        description "chapters/21/script-ch21_1.rpy:378 ？？？"
        $ qa_reset_state()
        run Jump("ch21_1_scene_771")
        advance until "？？？" timeout 60.0
        assert "？？？"
    testcase d_0005:
        description "chapters/21/script-ch21_1.rpy:428 へ?"
        $ qa_reset_state()
        run Jump("ch21_1_scene_771")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0006:
        description "chapters/21/script-ch21_1.rpy:626 なあ、ルイズ……。"
        $ qa_reset_state()
        run Jump("ch21_1_scene_775")
        advance until "なあ、ルイズ……。" timeout 60.0
        assert "なあ、ルイズ……。"
    testcase d_0007:
        description "chapters/21/script-ch21_2.rpy:570 ……。"
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0008:
        description "chapters/21/script-ch21_2.rpy:575 へ?"
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0009:
        description "chapters/21/script-ch21_2.rpy:581 ……。"
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0010:
        description "chapters/21/script-ch21_2.rpy:585 へ?"
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0011:
        description "chapters/21/script-ch21_2.rpy:591 ……。"
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0012:
        description "chapters/21/script-ch21_2.rpy:596 へ?"
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0013:
        description "chapters/21/script-ch21_2.rpy:629 うー。"
        $ qa_reset_state()
        run Jump("ch21_2_scene_781")
        advance until "うー。" timeout 60.0
        assert "うー。"
    testcase d_0014:
        description "chapters/21/script-ch21_2.rpy:935 そ、そうなんだぁ。"
        $ qa_reset_state()
        run Jump("ch21_2_scene_786")
        advance until "そ、そうなんだぁ。" timeout 60.0
        assert "そ、そうなんだぁ。"
    testcase d_0015:
        description "chapters/21/script-ch21_2.rpy:988 へ?"
        $ qa_reset_state()
        run Jump("ch21_2_scene_786")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0016:
        description "chapters/21/script-ch21_2.rpy:1155 ……。"
        $ qa_reset_state()
        run Jump("ch21_2_scene_789")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0017:
        description "chapters/21/script-ch21_3.rpy:28 俺が知ってるから。"
        $ qa_reset_state()
        run Jump("ch21_3_scene_790")
        advance until "俺が知ってるから。" timeout 60.0
        assert "俺が知ってるから。"
    testcase d_0018:
        description "chapters/21/script-ch21_3.rpy:106 ……。"
        $ qa_reset_state()
        run Jump("ch21_3_scene_791")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0019:
        description "chapters/21/script-ch21_3.rpy:115 うーん……。"
        $ qa_reset_state()
        run Jump("ch21_3_scene_791")
        advance until "うーん……。" timeout 60.0
        assert "うーん……。"
    testcase d_0020:
        description "chapters/21/script-ch21_3.rpy:401 ん?"
        $ qa_reset_state()
        run Jump("ch21_3_scene_800")
        advance until "ん?" timeout 60.0
        assert "ん?"
    testcase d_0021:
        description "chapters/21/script-ch21_3.rpy:834 んぁ、どうかした？"
        $ qa_reset_state()
        run Jump("ch21_3_scene_1204")
        advance until "んぁ、どうかした？" timeout 60.0
        assert "んぁ、どうかした？"
    testcase d_0022:
        description "chapters/21/script-ch21_3.rpy:844 へ?"
        $ qa_reset_state()
        run Jump("ch21_3_scene_1204")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0023:
        description "chapters/21/script-ch21_3.rpy:924 うん、そうね。"
        $ qa_reset_state()
        run Jump("ch21_3_scene_1206")
        advance until "うん、そうね。" timeout 60.0
        assert "うん、そうね。"
    testcase d_0024:
        description "chapters/21/script-ch21_3.rpy:985 はい。"
        $ qa_reset_state()
        run Jump("ch21_3_scene_1207")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0025:
        description "chapters/21/script-ch21_4.rpy:74 駄目。"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1493")
        advance until "駄目。" timeout 60.0
        assert "駄目。"
    testcase d_0026:
        description "chapters/21/script-ch21_4.rpy:107 ……。"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1494")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0027:
        description "chapters/21/script-ch21_4.rpy:116 ……。"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1494")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0028:
        description "chapters/21/script-ch21_4.rpy:126 駄目。"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1494")
        advance until "駄目。" timeout 60.0
        assert "駄目。"
    testcase d_0029:
        description "chapters/21/script-ch21_4.rpy:202 ……。"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1496")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0030:
        description "chapters/21/script-ch21_4.rpy:210 ……。"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1496")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0031:
        description "chapters/21/script-ch21_4.rpy:220 駄目。"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1496")
        advance until "駄目。" timeout 60.0
        assert "駄目。"
    testcase d_0032:
        description "chapters/21/script-ch21_4.rpy:498 そうか。"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1501")
        advance until "そうか。" timeout 60.0
        assert "そうか。"
    testcase d_0033:
        description "chapters/21/script-ch21_4.rpy:704 ……。"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1507")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0034:
        description "chapters/21/script-ch21_4.rpy:708 ……。"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1507")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0035:
        description "chapters/21/script-ch21_4.rpy:835 へ?"
        $ qa_reset_state()
        run Jump("ch21_4_scene_1510")
        advance until "へ?" timeout 60.0
        assert "へ?"
