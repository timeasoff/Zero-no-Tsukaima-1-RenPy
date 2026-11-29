# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 20.
testsuite qa_i18n_dialog_japanese_ch20:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/20/script-ch20.rpy:713 なあに?"
        $ qa_reset_state()
        run Jump("ch20_scene_770")
        advance until "なあに?" timeout 60.0
        assert "なあに?"
    testcase d_0001:
        description "chapters/20/script-ch20.rpy:745 ……。"
        $ qa_reset_state()
        run Jump("ch20_scene_770")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0002:
        description "chapters/20/script-ch20.rpy:749 サイト……。"
        $ qa_reset_state()
        run Jump("ch20_scene_770")
        advance until "サイト……。" timeout 60.0
        assert "サイト……。"
    testcase d_0003:
        description "chapters/20/script-ch20.rpy:754 うん？"
        $ qa_reset_state()
        run Jump("ch20_scene_770")
        advance until "うん？" timeout 60.0
        assert "うん？"
