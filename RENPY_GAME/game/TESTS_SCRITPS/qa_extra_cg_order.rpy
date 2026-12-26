testsuite qa_extra_cg_order:
    testcase restored_cues:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        run Jump("sp90_scene_1582")
        advance until "What's with that look" timeout 15.0
        assert eval (store._fx_bg_name == "s_dog_3" and not store._sprite_slots)
        run Jump("sp90_scene_1639")
        advance until "Refuse her properly" timeout 15.0
        assert eval (store._fx_bg_name == "l_door_2" and not store._sprite_slots)
        run Jump("sp90_scene_1694")
        advance until "You really are such an idiot" timeout 15.0
        assert eval (store._fx_bg_name == "l_whip_2" and not store._sprite_slots)
        run Jump("sp91_scene_1770")
        advance until "Mm… Saito…" timeout 15.0
        assert eval (store._fx_bg_name == "l_s_sleep" and not store._sprite_slots)
        run Jump("sp91_scene_1841")
        advance until "What were you thinking" timeout 15.0
        assert eval (store._fx_bg_name == "ready_to_blow_2" and not store._sprite_slots)
        run Jump("sp91_scene_1842")
        advance until "Give me back my pounding heart" timeout 15.0
        assert eval (store._fx_bg_name == "ready_to_blow_2" and not store._sprite_slots)
        run Jump("sp91_scene_1843")
        advance until "Ow ow" timeout 15.0
        assert eval (store._fx_bg_name == "ready_to_blow_2" and not store._sprite_slots)
        run Jump("sp91_scene_1849")
        advance until "E-Eep! U-Um" timeout 15.0
        assert eval (store._fx_bg_name == "ready_to_blow_2" and not store._sprite_slots)
        run Jump("sp91_scene_1851")
        advance until "K-Kyaaaaah" timeout 15.0
        assert eval (store._fx_bg_name == "ready_to_blow_2" and not store._sprite_slots)
        run Jump("sp91_scene_1858")
        advance until "I can't take it anymore" timeout 15.0
        assert eval (store._fx_bg_name == "ready_to_blow_2" and not store._sprite_slots)
        run Jump("sp91_scene_1859")
        advance until "Too close" timeout 15.0
        assert eval (store._fx_bg_name == "ready_to_blow_2" and not store._sprite_slots)
