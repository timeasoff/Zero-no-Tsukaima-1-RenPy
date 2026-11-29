# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 19.
testsuite qa_i18n_dialog_japanese_ch19:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/19/script-ch19_1.rpy:56 はい。"
        $ qa_reset_state()
        run Jump("ch19_1_scene_739")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0001:
        description "chapters/19/script-ch19_1.rpy:81 はい。"
        $ qa_reset_state()
        run Jump("ch19_1_scene_739")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0002:
        description "chapters/19/script-ch19_1.rpy:89 はい。"
        $ qa_reset_state()
        run Jump("ch19_1_scene_739")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0003:
        description "chapters/19/script-ch19_1.rpy:99 ……。"
        $ qa_reset_state()
        run Jump("ch19_1_scene_739")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0004:
        description "chapters/19/script-ch19_1.rpy:323 分かったわ。"
        $ qa_reset_state()
        run Jump("ch19_1_scene_743")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0005:
        description "chapters/19/script-ch19_1.rpy:434 うん……。"
        $ qa_reset_state()
        run Jump("ch19_1_scene_746")
        advance until "うん……。" timeout 60.0
        assert "うん……。"
    testcase d_0006:
        description "chapters/19/script-ch19_1.rpy:463 ……。"
        $ qa_reset_state()
        run Jump("ch19_1_scene_747")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0007:
        description "chapters/19/script-ch19_1.rpy:488 ……。"
        $ qa_reset_state()
        run Jump("ch19_1_scene_748")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0008:
        description "chapters/19/script-ch19_1.rpy:507 ……。"
        $ qa_reset_state()
        run Jump("ch19_1_scene_748")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0009:
        description "chapters/19/script-ch19_1.rpy:526 えっ……？"
        $ qa_reset_state()
        run Jump("ch19_1_scene_748")
        advance until "えっ……？" timeout 60.0
        assert "えっ……？"
    testcase d_0010:
        description "chapters/19/script-ch19_1.rpy:577 ……。"
        $ qa_reset_state()
        run Jump("ch19_1_scene_748")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0011:
        description "chapters/19/script-ch19_1.rpy:580 ……。"
        $ qa_reset_state()
        run Jump("ch19_1_scene_748")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0012:
        description "chapters/19/script-ch19_1.rpy:758 ……。"
        $ qa_reset_state()
        run Jump("ch19_1_scene_749")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0013:
        description "chapters/19/script-ch19_1.rpy:763 うん？なんだい、タバサ？"
        $ qa_reset_state()
        run Jump("ch19_1_scene_749")
        advance until "うん？なんだい、タバサ？" timeout 60.0
        assert "うん？なんだい、タバサ？"
    testcase d_0014:
        description "chapters/19/script-ch19_1.rpy:814 ありがとう。"
        $ qa_reset_state()
        run Jump("ch19_1_scene_749")
        advance until "ありがとう。" timeout 60.0
        assert "ありがとう。"
    testcase d_0015:
        description "chapters/19/script-ch19_2.rpy:121 な……！"
        $ qa_reset_state()
        run Jump("ch19_2_scene_751")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0016:
        description "chapters/19/script-ch19_2.rpy:337 あらあら。"
        $ qa_reset_state()
        run Jump("ch19_2_scene_756")
        advance until "あらあら。" timeout 60.0
        assert "あらあら。"
    testcase d_0017:
        description "chapters/19/script-ch19_2.rpy:340 ……。"
        $ qa_reset_state()
        run Jump("ch19_2_scene_756")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0018:
        description "chapters/19/script-ch19_2.rpy:347 んっ……。"
        $ qa_reset_state()
        run Jump("ch19_2_scene_756")
        advance until "んっ……。" timeout 60.0
        assert "んっ……。"
    testcase d_0019:
        description "chapters/19/script-ch19_2.rpy:405 ……。"
        $ qa_reset_state()
        run Jump("ch19_2_scene_756")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0020:
        description "chapters/19/script-ch19_2.rpy:607 うー。"
        $ qa_reset_state()
        run Jump("ch19_2_scene_760")
        advance until "うー。" timeout 60.0
        assert "うー。"
    testcase d_0021:
        description "chapters/19/script-ch19_2.rpy:722 ……。"
        $ qa_reset_state()
        run Jump("ch19_2_scene_762")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0022:
        description "chapters/19/script-ch19_2.rpy:774 俺が知ってるから。"
        $ qa_reset_state()
        run Jump("ch19_2_scene_763")
        advance until "俺が知ってるから。" timeout 60.0
        assert "俺が知ってるから。"
    testcase d_0023:
        description "chapters/19/script-ch19_3.rpy:36 ……。"
        $ qa_reset_state()
        run Jump("ch19_3_scene_764")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0024:
        description "chapters/19/script-ch19_3.rpy:267 ……。"
        $ qa_reset_state()
        run Jump("ch19_3_scene_765")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0025:
        description "chapters/19/script-ch19_3.rpy:286 ホント?"
        $ qa_reset_state()
        run Jump("ch19_3_scene_765")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0026:
        description "chapters/19/script-ch19_3.rpy:348 ……。"
        $ qa_reset_state()
        run Jump("ch19_3_scene_765")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0027:
        description "chapters/19/script-ch19_3.rpy:462 んっ……。"
        $ qa_reset_state()
        run Jump("ch19_3_scene_765")
        advance until "んっ……。" timeout 60.0
        assert "んっ……。"
    testcase d_0028:
        description "chapters/19/script-ch19_3.rpy:502 ……。"
        $ qa_reset_state()
        run Jump("ch19_3_scene_766")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0029:
        description "chapters/19/script-ch19_3.rpy:547 ……。"
        $ qa_reset_state()
        run Jump("ch19_3_scene_766")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0030:
        description "chapters/19/script-ch19_3.rpy:553 ……。"
        $ qa_reset_state()
        run Jump("ch19_3_scene_766")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0031:
        description "chapters/19/script-ch19_3.rpy:575 ……。"
        $ qa_reset_state()
        run Jump("ch19_3_scene_766")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0032:
        description "chapters/19/script-ch19_3.rpy:631 ……。"
        $ qa_reset_state()
        run Jump("ch19_3_scene_767")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0033:
        description "chapters/19/script-ch19_3.rpy:664 はい。"
        $ qa_reset_state()
        run Jump("ch19_3_scene_768")
        advance until "はい。" timeout 60.0
        assert "はい。"
