testsuite qa_special:
    setup:
        run Language(None)
        skip until screen "main_menu" timeout 30.0

    teardown:
        exit

    testcase slot_targets:
        assert eval (all(renpy.has_label(tndl_scene_label(side, slot, ev)) for side in (True, False) for slot in range(6) for ev in range(3)))
        assert eval (tndl_pick([3] * 6) is None)
        assert eval (tndl_pick([0, 1, 2, 1, 0, 3]) == 2)

    testcase tun_22:
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 39
        $ renpy.store.zero_tun_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch22_5")
        advance until "Really now!!" timeout 15.0
        assert eval (tndl_shown and zero_tundele_count == 1 and zero_tun_event[0] == 3)

    testcase date_22:
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 40
        run Jump("ch22_5")
        advance until "Partner, you're looking pretty lonely" timeout 15.0
        assert eval (not tndl_shown and zero_tundele_count == 0)

    testcase dele_25:
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [0, 2, 0, 0, 0, 0]
        run Jump("ch25_3_scene_1214")
        advance until "Why are you always like that?" timeout 15.0
        assert eval (tndl_shown and zero_tundele_count == 1 and zero_dele_event[1] == 3)

    testcase date_25:
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 210
        run Jump("ch25_3_scene_1214")
        advance until "Good grief. We've gotten ourselves" timeout 15.0
        assert eval (not tndl_shown and zero_tundele_count == 0)

    testcase tun_26:
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 39
        $ renpy.store.zero_tun_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch26_5")
        advance until "Really now!!" timeout 15.0
        assert eval (tndl_shown and zero_tundele_count == 1 and zero_tun_event[0] == 3)

    testcase exhausted_26:
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [3] * 6
        run Jump("ch26_5")
        advance until "Ah, there's Tabitha" timeout 15.0
        assert eval (not tndl_shown and zero_tundele_count == 0)
