testsuite qa_map_exit:
    setup:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
    teardown:
        exit
    testcase leave:
        click "New Game"
        skip until screen "choice" timeout 60.0
        $ store.qa_before_leave = renpy.call_stack_depth()
        $ store.ch2_4_visited.add("hallway")
        run Jump("ch2_4_map")
        advance until screen "sprite_choice_screen" timeout 15.0
        click "Leave"
        advance until "Man, it's already this late. It's already deep into the night." timeout 15.0
        assert eval (renpy.call_stack_depth() == store.qa_before_leave)
        run Jump("ch2_5_map")
        advance until screen "sprite_choice_screen" timeout 15.0
        click "Leave"
        advance until "Phew…" timeout 15.0
        assert eval (renpy.call_stack_depth() == store.qa_before_leave)
        run Jump("game_end")
        advance until screen "choice" timeout 15.0
        click "Return to the main menu"
        skip until screen "main_menu" or screen "sprite_choice_screen" timeout 15.0
        assert screen "main_menu"
