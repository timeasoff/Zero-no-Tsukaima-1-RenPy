# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 27.
testsuite qa_i18n_dialog_japanese_ch27:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/27/script-ch27.rpy:107 ……。"
        $ qa_reset_state()
        run Jump("ch27_1_scene_972")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0001:
        description "chapters/27/script-ch27.rpy:184 ……。"
        $ qa_reset_state()
        run Jump("ch27_1_scene_972")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0002:
        description "chapters/27/script-ch27.rpy:298 ……。"
        $ qa_reset_state()
        run Jump("ch27_1_scene_974")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0003:
        description "chapters/27/script-ch27.rpy:303 ……。"
        $ qa_reset_state()
        run Jump("ch27_1_scene_974")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0004:
        description "chapters/27/script-ch27.rpy:450 キュルケ！"
        $ qa_reset_state()
        run Jump("ch27_1_scene_976")
        advance until "キュルケ！" timeout 60.0
        assert "キュルケ！"
    testcase d_0005:
        description "chapters/27/script-ch27.rpy:472 ……。"
        $ qa_reset_state()
        run Jump("ch27_1_scene_976")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0006:
        description "chapters/27/script-ch27.rpy:508 ……。"
        $ qa_reset_state()
        run Jump("ch27_1_scene_977")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0007:
        description "chapters/27/script-ch27.rpy:606 ……。"
        $ qa_reset_state()
        run Jump("ch27_1_scene_979")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0008:
        description "chapters/27/script-ch27.rpy:660 ……。"
        $ qa_reset_state()
        run Jump("ch27_1_scene_980")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0009:
        description "chapters/27/script-ch27.rpy:692 ……。"
        $ qa_reset_state()
        run Jump("ch27_1_scene_980")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0010:
        description "chapters/27/script-ch27.rpy:815 駄目。"
        $ qa_reset_state()
        run Jump("ch27_1_scene_981")
        advance until "駄目。" timeout 60.0
        assert "駄目。"
    testcase d_0011:
        description "chapters/27/script-ch27.rpy:827 ……。"
        $ qa_reset_state()
        run Jump("ch27_1_scene_981")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0012:
        description "chapters/27/script-ch27.rpy:834 そうなんだ......。"
        $ qa_reset_state()
        run Jump("ch27_1_scene_981")
        advance until "そうなんだ......。" timeout 60.0
        assert "そうなんだ......。"
    testcase d_0013:
        description "chapters/27/script-ch27.rpy:959 そうなんですか?"
        $ qa_reset_state()
        run Jump("ch27_1_scene_983")
        advance until "そうなんですか?" timeout 60.0
        assert "そうなんですか?"
    testcase d_0014:
        description "chapters/27/script-ch27_2.rpy:237 ……。"
        $ qa_reset_state()
        run Jump("ch27_2_scene_986")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0015:
        description "chapters/27/script-ch27_2.rpy:250 うーん……。"
        $ qa_reset_state()
        run Jump("ch27_2_scene_986")
        advance until "うーん……。" timeout 60.0
        assert "うーん……。"
    testcase d_0016:
        description "chapters/27/script-ch27_2.rpy:325 ……。"
        $ qa_reset_state()
        run Jump("ch27_2_scene_988")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0017:
        description "chapters/27/script-ch27_2.rpy:355 ……。"
        $ qa_reset_state()
        run Jump("ch27_2_scene_988")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0018:
        description "chapters/27/script-ch27_2.rpy:416 ……。"
        $ qa_reset_state()
        run Jump("ch27_2_scene_989")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0019:
        description "chapters/27/script-ch27_2.rpy:492 ……。"
        $ qa_reset_state()
        run Jump("ch27_2_scene_990")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0020:
        description "chapters/27/script-ch27_2.rpy:508 ……。"
        $ qa_reset_state()
        run Jump("ch27_2_scene_990")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0021:
        description "chapters/27/script-ch27_2.rpy:530 んぁ、どうかした？"
        $ qa_reset_state()
        run Jump("ch27_2_scene_991")
        advance until "んぁ、どうかした？" timeout 60.0
        assert "んぁ、どうかした？"
    testcase d_0022:
        description "chapters/27/script-ch27_2.rpy:571 ……。"
        $ qa_reset_state()
        run Jump("ch27_2_scene_991")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0023:
        description "chapters/27/script-ch27_2.rpy:607 ……。"
        $ qa_reset_state()
        run Jump("ch27_2_scene_991")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0024:
        description "chapters/27/script-ch27_2.rpy:615 ……。"
        $ qa_reset_state()
        run Jump("ch27_2_scene_991")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0025:
        description "chapters/27/script-ch27_2.rpy:732 ……。"
        $ qa_reset_state()
        run Jump("ch27_2_scene_993")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0026:
        description "chapters/27/script-ch27_2.rpy:742 へ?"
        $ qa_reset_state()
        run Jump("ch27_2_scene_993")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0027:
        description "chapters/27/script-ch27_3.rpy:28 そうなんだ......。"
        $ qa_reset_state()
        run Jump("ch27_3_scene_994")
        advance until "そうなんだ......。" timeout 60.0
        assert "そうなんだ......。"
    testcase d_0028:
        description "chapters/27/script-ch27_3.rpy:49 ……。"
        $ qa_reset_state()
        run Jump("ch27_3_scene_994")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0029:
        description "chapters/27/script-ch27_3.rpy:84 ……。"
        $ qa_reset_state()
        run Jump("ch27_3_scene_994")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0030:
        description "chapters/27/script-ch27_3.rpy:189 ……。"
        $ qa_reset_state()
        run Jump("ch27_3_scene_994")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0031:
        description "chapters/27/script-ch27_3.rpy:219 ……。"
        $ qa_reset_state()
        run Jump("ch27_3_scene_995")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0032:
        description "chapters/27/script-ch27_3.rpy:321 んぁ、どうかした？"
        $ qa_reset_state()
        run Jump("ch27_3_scene_998")
        advance until "んぁ、どうかした？" timeout 60.0
        assert "んぁ、どうかした？"
