# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава attention.
testsuite qa_i18n_dialog_russian_chattention:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/attention.rpy:9 {size=+14}Спасибо за игру!{/size}"
        $ qa_reset_state()
        run Jump("attention")
        advance until "{size=+14}Спасибо за игру!{/size}" timeout 60.0
        assert "{size=+14}Спасибо за игру!{/size}"
