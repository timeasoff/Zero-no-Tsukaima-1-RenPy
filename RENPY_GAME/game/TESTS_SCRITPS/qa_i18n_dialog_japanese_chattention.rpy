# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава attention.
testsuite qa_i18n_dialog_japanese_chattention:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/attention.rpy:9 {size=+14}プレイしていただき、ありがとうございました！{/size}"
        $ qa_reset_state()
        run Jump("attention")
        advance until "{size=+14}プレイしていただき、ありがとうございました！{/size}" timeout 60.0
        assert "{size=+14}プレイしていただき、ありがとうございました！{/size}"
