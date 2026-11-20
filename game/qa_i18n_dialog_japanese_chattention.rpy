# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава attention.
testsuite qa_i18n_dialog_japanese_chattention:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/attention.rpy:9 {size=+14}おめでとうございます！！！{/size}"
        $ qa_reset_state()
        run Jump("attention")
        advance until "{size=+14}おめでとうございます！！！{/size}" timeout 60.0
        assert "{size=+14}おめでとうございます！！！{/size}"
    testcase d_0001:
        description "chapters/attention.rpy:10 {size=+14}公開中のコンテンツの最後まで到達しました！{/size}"
        $ qa_reset_state()
        run Jump("attention")
        advance until "{size=+14}公開中のコンテンツの最後まで到達しました！{/size}" timeout 60.0
        assert "{size=+14}公開中のコンテンツの最後まで到達しました！{/size}"
    testcase d_0002:
        description "chapters/attention.rpy:11 {size=+14}翻訳はまだ完了していません。{/size}"
        $ qa_reset_state()
        run Jump("attention")
        advance until "{size=+14}翻訳はまだ完了していません。{/size}" timeout 60.0
        assert "{size=+14}翻訳はまだ完了していません。{/size}"
    testcase d_0003:
        description "chapters/attention.rpy:12 {size=+14}翻訳に積極的に参加することができます！{/size}"
        $ qa_reset_state()
        run Jump("attention")
        advance until "{size=+14}翻訳に積極的に参加することができます！{/size}" timeout 60.0
        assert "{size=+14}翻訳に積極的に参加することができます！{/size}"
