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
        run Jump("ch2_4_map")
        advance until screen "sprite_choice_screen" timeout 15.0
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 5)
        assert eval (all(c["target"] != "ch2_4_leave" for c in renpy.get_screen("sprite_choice_screen").scope["choices"]))
        $ store.ch2_4_visited.add("hallway")
        run Jump("ch2_4_map")
        advance until screen "sprite_choice_screen" timeout 15.0
        click "Leave"
        advance until "Yikes, look at the time! It's the middle of the night already." timeout 15.0
        assert eval (renpy.call_stack_depth() == store.qa_before_leave)
        run Jump("ch2_5_map")
        advance until screen "sprite_choice_screen" timeout 15.0
        click "Leave"
        advance until "Phew…" timeout 15.0
        assert eval (renpy.call_stack_depth() == store.qa_before_leave)
        run Jump("ch3_2_map")
        advance until screen "sprite_choice_screen" timeout 15.0
        click "Leave"
        advance until "Haruna-san, may I come in?" timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_before_leave)
        run Jump("ch4_2_map")
        advance until screen "sprite_choice_screen" timeout 15.0
        click "Leave"
        advance until "Then, Miss Vallière. Do be careful on the road." timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_before_leave)
        run Jump("ch4_4_map")
        advance until screen "sprite_choice_screen" timeout 15.0
        click "Leave"
        advance until "The appointed time had come, and we set foot in the palace where the princess awaited us." timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_before_leave)
        $ store.ch4_4_visited = {"store", "street"}
        run Jump("ch4_4_map")
        advance until screen "sprite_choice_screen" timeout 15.0
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 3)
        click "Leave"
        advance until "The appointed time had come, and we set foot in the palace where the princess awaited us." timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_before_leave)
        run Jump("game_end")
        advance until screen "choice" timeout 15.0
        click "Return to the main menu"
        skip until screen "main_menu" or screen "sprite_choice_screen" timeout 15.0
        assert screen "main_menu"
