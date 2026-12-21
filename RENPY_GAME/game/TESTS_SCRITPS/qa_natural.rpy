init 999 python:
    import os
    qa_goal = os.getenv("ZNT_ROUTE")
    if qa_goal and os.getenv("ZNT_TRACE"):
        qa_explore = os.getenv("ZNT_EXPLORE") == "1"
        qa_visited = set()
        qa_log = open(os.environ["ZNT_TRACE"], "w", encoding="utf8", buffering=1)
        qa_names = "louise kirche tabitha siesta henrietta haruna".split()
        def qa_values():
            return [get_sympathy(c) for c in qa_names]
        def qa_seen(name, abnormal):
            if name == "game_end":
                print("END", zero_route, qa_goal, file=qa_log)
                assert zero_route == qa_names.index(qa_goal)+1 or qa_explore
                assert renpy.call_stack_depth() == 0
            if not name.startswith("_"):
                print("LABEL", name, qa_values(), zero_tundele_count, renpy.call_stack_depth(), file=qa_log)
        config.label_callbacks.append(qa_seen)
        qa_original_update = update_sympathy
        def qa_update(value, char_key="louise", **kwargs):
            old = get_sympathy(char_key)
            result = qa_original_update(value, char_key, **kwargs)
            new = get_sympathy(char_key)
            print("LIKE", char_key, old, value, new, renpy.get_filename_line(), file=qa_log)
            assert new == old + value
            return result
        update_sympathy = qa_update
        qa_original_sprites = show_sprites
        def qa_check_sprites(chars=None, *args, **kwargs):
            result = qa_original_sprites(chars, *args, **kwargs)
            for name in ("g 2 angry", "g 2 sad", "h 1 angry", "h 1 sad", "si 2", "si 2 sad", "h 4 happy", "t 4 shy"):
                if name in ([chars] if isinstance(chars, str) else chars or []):
                    assert name in renpy.list_images(), name
                    assert any(slot[1] == name for slot in store._sprite_slots.values()), name
                    print("SPRITE", name, renpy.get_filename_line(), file=qa_log)
            if chars == "si 2" and qa_goal == "siesta" and os.getenv("ZNT_SHOTS") and renpy.get_filename_line()[0].endswith("/script-ch5_7.rpy"):
                renpy.call_screen("qa_sprite_frame")
                qa_art_capture("siesta_original" if persistent.ps2_art else "siesta_upscale")
            return result
        show_sprites = qa_check_sprites
        config.always_shown_screens.append("qa_natural_buttons")
        def qa_pick():
            for name in ("choice","sprite_choice_screen","portrait_choice_screen"):
                sc = renpy.get_screen(name)
                if not sc:
                    continue
                if name == "choice":
                    opts = list(sc.scope["items"])
                    texts = [i.caption for i in opts]
                    idx = 0
                    file, line = renpy.get_filename_line()
                    if file.endswith("attention.rpy"):
                        return
                    if qa_goal == "louise" and (file.split("/")[-1], line) in [
                        ("script-ch1_1.rpy",375),("script-ch1_1.rpy",582),
                        ("script-ch2_2.rpy",30),("script-ch2_2.rpy",435),
                        ("script-ch5_1.rpy",170),("script-ch5_4.rpy",625),
                        ("script-ch5_5.rpy",270),("script-ch5_5.rpy",512)]:
                        idx = 1
                    if qa_explore:
                        idx = len(opts)-1
                    print("MENU",file,line,idx,texts,qa_values(),file=qa_log)
                    return renpy.run(opts[idx].action)
                opts = sc.scope["choices"]
                pick = next((o for o in opts if o.get("char")==qa_goal),None)
                if not pick:
                    pick = next((o for o in opts if o.get("jump")),opts[0])
                if qa_explore or pick["target"] == "ch10_446_leave":
                    pick = next((o for o in opts if not o.get("jump") and o["target"] not in qa_visited),pick)
                    qa_visited.add(pick["target"])
                print("MAP",pick["target"],file=qa_log)
                return pick["target"]

screen qa_sprite_frame():
    timer 0.7 action Return(True)

screen qa_natural_buttons():
    if renpy.get_screen("choice") or renpy.get_screen("sprite_choice_screen") or renpy.get_screen("portrait_choice_screen"):
        timer 0.02 repeat True action Function(qa_pick)

testsuite qa_natural:
    testcase story:
        if eval (qa_goal and os.getenv("ZNT_TRACE")):
            $ persistent.ps2_art = os.getenv("ZNT_ART") == "original"
            run Language(None)
            skip until screen "main_menu" timeout 30.0
            click "New Game"
            skip fast until "Return to the main menu" timeout 180.0
            assert eval (zero_route == (1 if zero_tundele_count >= 4 else max([6,4,5,3,2,1], key=lambda n: qa_values()[n-1])))
            assert eval (qa_explore or zero_route == qa_names.index(qa_goal)+1)
            click "Return to the main menu"
            skip until screen "main_menu" timeout 15.0
            assert screen "main_menu"
