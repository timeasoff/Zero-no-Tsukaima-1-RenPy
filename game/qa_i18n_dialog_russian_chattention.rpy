# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава attention.
testsuite qa_i18n_dialog_russian_chattention:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/attention.rpy:9 {size=+14}Поздравляем!!!{/size}"
        $ qa_reset_state()
        run Jump("attention")
        advance until "{size=+14}Поздравляем!!!{/size}" timeout 60.0
        assert "{size=+14}Поздравляем!!!{/size}"
    testcase d_0001:
        description "chapters/attention.rpy:10 {size=+14}Вы дошли до конца доступного конте"
        $ qa_reset_state()
        run Jump("attention")
        advance until "{size=+14}Вы дошли до конца доступного контента!{/size}" timeout 60.0
        assert "{size=+14}Вы дошли до конца доступного контента!{/size}"
    testcase d_0002:
        description "chapters/attention.rpy:11 {size=+14}Перевод еще не завершен.{/size}"
        $ qa_reset_state()
        run Jump("attention")
        advance until "{size=+14}Перевод еще не завершен.{/size}" timeout 60.0
        assert "{size=+14}Перевод еще не завершен.{/size}"
    testcase d_0003:
        description "chapters/attention.rpy:12 {size=+14}Вы можете принять активное участие"
        $ qa_reset_state()
        run Jump("attention")
        advance until "{size=+14}Вы можете принять активное участие в переводе!{/size}" timeout 60.0
        assert "{size=+14}Вы можете принять активное участие в переводе!{/size}"
