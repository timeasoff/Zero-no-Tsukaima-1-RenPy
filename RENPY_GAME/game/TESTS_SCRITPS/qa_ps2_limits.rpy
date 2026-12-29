testsuite qa_ps2_limits:
    testcase exhausted:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        $ store.qa_limit_depth = renpy.call_stack_depth()
        $ store.ch10_map_seen = {"ch10_1449", "ch10_1454", "ch10_1459", "ch10_1464"}
        run Jump("ch10_446_map")
        advance until "I was in your care for a short time." timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch2_4_visited = set(['hallway', 'kitchen', 'yard'])
        run Jump("ch2_4_map")
        advance until "Yikes, look at the time! It's the middle of the night already." timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch2_5_visited = set(['corridor'])
        run Jump("ch2_5_map")
        advance until "Phew…" timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch3_2_visited = set(['classroom'])
        run Jump("ch3_2_map")
        advance until "Haruna-san, may I come in?" timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch3_map178_seen = set(['ch3_5_1322', 'ch3_5_1327', 'ch3_5_1337'])
        run Jump("ch3_map178")
        advance until "Huh? Louise, you're back already." timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch4_2_visited = set(['kitchen'])
        run Jump("ch4_2_map")
        advance until "Then, Miss Vallière. Do be careful on the road." timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch4_4_visited = set(['street', 'store', 'stroll'])
        run Jump("ch4_4_map")
        advance until "The appointed time had come, and we set foot in the palace where the princess awaited us." timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch6_map_seen = set(['ch6_s1429', 'ch6_s1434', 'ch6_s1439', 'ch6_s1444'])
        run Jump("ch6_map355")
        advance until "This place is even livelier than anywhere we've been so far." timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch11_map_seen = set(['ch11_x_1876', 'ch11_x_1881', 'ch11_x_1886', 'ch11_x_1890'])
        run Jump("ch11_map471")
        advance until "…No luck. She's nowhere to be found." timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch11_map483_seen = set(['ch11_x_1895', 'ch11_x_1900', 'ch11_x_1905', 'ch11_x_1910'])
        run Jump("ch11_map483")
        advance until "Haa haa haa…" timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch13_1_map563_seen = set(['ch13_2_scene_1469', 'ch13_2_scene_1470', 'ch13_2_scene_1475', 'ch13_2_scene_1480'])
        run Jump("ch13_1_map563")
        advance until "I found a few small leads, but nothing really important…" timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch14_1_map588_seen = set(['ch14_2_scene_1485', 'ch14_2_scene_1486', 'ch14_2_scene_1487', 'ch14_2_scene_1488'])
        run Jump("ch14_1_map588")
        advance until "…" timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch14_3_map599_seen = set(['ch14_4_scene_1489', 'ch14_4_scene_1490', 'ch14_4_scene_1491', 'ch14_4_scene_1492'])
        run Jump("ch14_3_map599")
        advance until "Damn it, Kirche, where did you go!?" timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch21_3_map795_seen = set(['ch21_4_scene_1493', 'ch21_4_scene_1498', 'ch21_4_scene_1503', 'ch21_4_scene_1508'])
        run Jump("ch21_3_map795")
        advance until "Ah, I'm exhausted. I think I'll sleep great on a straw bed tonight, too." timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
        $ store.ch25_2_map922_seen = set(['ch25_4_scene_1513', 'ch25_4_scene_1518', 'ch25_4_scene_1523', 'ch25_4_scene_1528'])
        run Jump("ch25_2_map922")
        advance until "Heh heh. You both seem to be enjoying yourselves, darling and Tabitha." timeout 20.0
        assert eval (renpy.call_stack_depth() == store.qa_limit_depth)
