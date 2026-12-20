# Настоящий end-to-end walkthrough: без Jump, от главного меню до game_end.
# На каждом choice выбирается первый пункт (K_RETURN), между ними skip fast.
# parameter служит как счётчик итераций (в DSL нет циклов).

init python:
    store.qa_e2e_done = False

testsuite qa_e2e:
    setup:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        $ store.qa_e2e_done = False

    teardown:
        exit

    testcase walkthrough_first_choice:
        description "E2E: от New Game до первого выбора, выбор первого пункта"
        click "New Game"
        advance until "Where did the explosion happen?" timeout 30.0
        skip fast until screen "choice" timeout 60.0
        assert screen "choice"
        click pos (0.5, 0.97)
        skip fast until screen "choice" timeout 60.0
        assert screen "choice"

    testcase walkthrough_full:
        description "E2E: сквозное прохождение от New Game до game_end без Jump (выбор первого пункта)"
        parameter step = range(1, 251)
        if not eval (renpy.store.qa_e2e_done):
            if screen "main_menu":
                click "New Game"
            advance until screen "choice" or screen "portrait_choice_screen" or screen "sprite_choice_screen" or "Thank you for playing!" timeout 60.0
            if "Thank you for playing!":
                $ renpy.store.qa_e2e_done = True
            elif screen "choice":
                click pos (0.5, 0.97)
            elif screen "sprite_choice_screen":
                keysym "K_DOWN"
                keysym "K_RETURN"
            elif screen "portrait_choice_screen":
                keysym "K_DOWN"
                keysym "K_RETURN"
            else:
                click pos (0.5, 0.97)

        if eval (step == 250):
            assert eval (renpy.store.qa_e2e_done)

    after testsuite:
        assert eval (renpy.store.qa_e2e_done)
