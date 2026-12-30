# Entry smoke-тесты для всех ported глав 11-28 (пропущены из-за устаревшего routes.md §0).
testsuite qa_all_chapters:
    setup:
        skip until screen "main_menu" timeout 30.0
    teardown:
        exit

    testcase ch11_entry:
        description "Вход в главу 11: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch11")
        advance until "Good morning, Saito-san, Miss Vallière!" timeout 30.0

    testcase ch12_entry:
        description "Вход в главу 12: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch12")
        advance until "W-What was that? Louise, did you cast a spell?!" timeout 30.0

    testcase ch13_entry:
        description "Вход в главу 13: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch13")
        advance until "Several days have passed since the play ended. Still no trace of the" timeout 30.0

    testcase ch14_entry:
        description "Вход в главу 14: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch14")
        advance until "So, how's the team-up with Kirche going?" timeout 30.0

    testcase ch15_entry:
        description "Вход в главу 15: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch15")
        advance until "Ugh…" timeout 30.0

    testcase ch16_entry:
        description "Вход в главу 16: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch16")
        advance until "Yoo-hoo, darling!" timeout 30.0

    testcase ch17_entry:
        description "Вход в главу 17: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch17")
        advance until "A few days since the play ended. No leads on the bomb-thrower" timeout 30.0

    testcase ch18_entry:
        description "Вход в главу 18: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch18")
        advance repeat 3

    testcase ch19_entry:
        description "Вход в главу 19: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch19")
        advance until "The morning of the operation has finally arrived." timeout 30.0

    testcase ch20_entry:
        description "Вход в главу 20: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch20")
        advance until "Oh, that's perfect! Good, great, absolutely perfect, Siesta!" timeout 30.0

    testcase ch21_entry:
        description "Вход в главу 21: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch21")
        advance until "A few days have passed since the play ended. Suddenly, the bomber stopped" timeout 30.0

    testcase ch22_entry:
        description "Вход в главу 22: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch22")
        advance until "Saito-san…" timeout 30.0

    testcase ch23_entry:
        description "Вход в главу 23: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch23")
        advance until "Saito!" timeout 30.0

    testcase ch24_entry:
        description "Вход в главу 24: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch24")
        advance until "Siesta!" timeout 30.0

    testcase ch25_entry:
        description "Вход в главу 25: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch25")
        advance until "Several days have passed since the play ended. We still have no clue" timeout 30.0

    testcase ch26_entry:
        description "Вход в главу 26: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch26")
        advance until "Saito-san… Please wake up!" timeout 30.0

    testcase ch27_entry:
        description "Вход в главу 27: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch27")
        advance until "A-ha-ha-ha-ha! Burn, break, crumble away!" timeout 30.0

    testcase ch28_entry:
        description "Вход в главу 28: реальный run Jump + первая реплика"
        run Language(None)
        run Jump("ch28")
        advance until "Hey, darling! What's the meaning of this!?" timeout 30.0
