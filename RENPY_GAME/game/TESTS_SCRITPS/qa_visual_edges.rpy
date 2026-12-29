init python:
    def qa_export_graph():
        import json, os
        base = os.getenv("ZNT_SHOTS")
        if not base:
            return
        names = renpy.game.script.namemap
        def key(node):
            if node is None:
                return None
            return "%s:%s:%s" % (os.path.basename(node.filename).rsplit(".", 1)[0], node.linenumber, id(node))
        graph = {}
        for node in names.values():
            if "/chapters/" not in node.filename.replace("\\", "/"):
                continue
            kind = type(node).__name__
            paths = [key(node.next)]
            guard = []
            if kind == "Jump":
                paths = [] if node.expression else [key(names.get(node.target))]
            elif kind == "Menu":
                paths = [key(b[0]) for _, _, b in node.items if b]
            elif kind == "If":
                guard = [str(c) for c,b in node.entries if b]
                paths = [key(b[0]) for c,b in node.entries if b]
                if "True" not in guard:
                    paths.append(key(node.next))
            elif kind == "Return":
                paths = []
            graph[key(node)] = (kind, paths, guard)
        with open(os.path.join(base,"graph.json"), "w", encoding="utf-8") as f:
            json.dump(graph, f)

testsuite qa_visual_edges:
    testcase graph:
        $ qa_export_graph()

testsuite qa_map_edges:
    testcase maps:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        run Jump("ch1_8")
        skip until screen "sprite_choice_screen" timeout 35.0
        pause 1.5
        $ print("MAP AUDIO",renpy.music.get_playing("music"))
        assert eval (renpy.get_screen("sprite_choice_screen").scope["background"] == "images/bg/hallway.webp")
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("ch1_8")
        run Jump("ch3_2_map")
        skip until screen "sprite_choice_screen" timeout 35.0
        pause 1.5
        $ print("MAP AUDIO",renpy.music.get_playing("music"))
        assert eval (renpy.get_screen("sprite_choice_screen").scope["background"] == "images/bg/classroom.webp")
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("ch3_2_map")
        run Jump("ch4_2_map")
        skip until screen "sprite_choice_screen" timeout 35.0
        pause 1.5
        $ print("MAP AUDIO",renpy.music.get_playing("music"))
        assert eval (renpy.get_screen("sprite_choice_screen").scope["background"] == "images/bg/hallway.webp")
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("ch4_2_map")
        run Jump("ch4_4_map")
        skip until screen "sprite_choice_screen" timeout 35.0
        pause 1.5
        $ print("MAP AUDIO",renpy.music.get_playing("music"))
        assert eval (renpy.get_screen("sprite_choice_screen").scope["background"] == "images/bg/town_square.webp")
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("ch4_4_map")
        run Jump("ch10_446_map")
        skip until screen "sprite_choice_screen" timeout 35.0
        pause 1.5
        $ print("MAP AUDIO",renpy.music.get_playing("music"))
        assert eval (renpy.get_screen("sprite_choice_screen").scope["background"] == "images/bg/hallway.webp")
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("ch10_446_map")
        run Jump("ch5_4")
        skip until screen "sprite_choice_screen" timeout 35.0
        pause 1.5
        assert eval (store._fx_bg_name == "theatre_inside_2")
        assert eval (renpy.music.get_playing(channel="music") == store.audio.t3)
        $ qa_art_capture("map314")
        move "Stage"
        pause 0.6
        assert eval (renpy.get_screen("sprite_choice_screen").scope["current_sprite"] == "si 2")
        $ qa_art_capture("map314_a")
        move "Theatre"
        pause 0.6
        assert eval (renpy.get_screen("sprite_choice_screen").scope["current_sprite"] == "t 5")
        $ qa_art_capture("map314_b")
        move "Castle entrance"
        pause 0.6
        assert eval (renpy.get_screen("sprite_choice_screen").scope["current_sprite"] == "ha 2")
        $ qa_art_capture("map314_c")
        move "Inn"
        pause 0.6
        assert eval (renpy.get_screen("sprite_choice_screen").scope["current_sprite"] == "k 2")
        $ qa_art_capture("map314_d")
        move "Main street"
        pause 0.6
        assert eval (renpy.get_screen("sprite_choice_screen").scope["current_sprite"] == "m 2")
        $ qa_art_capture("map314_e")
        click "Stage"
        skip until screen "choice" timeout 35.0
        assert eval (store.ch5_4_seen == {"a"})
        click "That's not true!"
        skip until screen "sprite_choice_screen" timeout 45.0
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 4)
        click "Theatre"
        skip until screen "choice" timeout 45.0
        click "I'd hate to interrupt her."
        advance until screen "sprite_choice_screen" timeout 45.0
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 3)
        click "Castle entrance"
        skip until screen "choice" timeout 45.0
        click "Why not ask Louise to teach you?"
        advance until "Hah… practice again today." timeout 60.0
        assert eval (store.ch5_4_seen == {"a", "b", "c"})

        run Jump("ch5_6")
        skip until screen "sprite_choice_screen" timeout 35.0
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 5)
        move "To the theater (stage)"
        pause 0.6
        $ qa_art_capture("map335")
        click "To the theater (stage)"
        skip until screen "choice" timeout 45.0
        click "I was worried about you."
        advance until screen "sprite_choice_screen" timeout 60.0
        assert eval (store.ch5_6_seen == {1408})
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 4)
        click "To the auditorium"
        advance until screen "choice" timeout 45.0
        click "Confront Guiche"
        advance until "At last, it was time to find out who'd be playing whom." timeout 60.0
        assert eval (store.ch5_6_seen == {1408, 1413})
        $ store.ch6_map_seen = set()
        run Jump("ch6_map355")
        advance until screen "sprite_choice_screen" timeout 40.0
        pause 0.6
        $ qa_art_capture("ch6_map355")
        click "In front of the castle"
        advance until screen "choice" timeout 60.0
        click "Is there a problem with my cousin?"
        advance until screen "sprite_choice_screen" timeout 60.0
        assert eval (store.ch6_map_seen == {"ch6_s1429"})
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 3)
        $ store.ch10_map_seen = set()
        run Jump("ch10_3")
        advance until screen "sprite_choice_screen" timeout 40.0
        pause 0.6
        $ qa_art_capture("ch10_3")
        click "Library"
        advance until screen "choice" timeout 60.0
        click "Stick up for Haruna"
        advance until screen "sprite_choice_screen" timeout 60.0
        assert eval (store.ch10_map_seen == {"ch10_1449"})
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 3)
        $ store.ch11_map_seen = set()
        run Jump("ch11_map471")
        advance until screen "sprite_choice_screen" timeout 40.0
        pause 0.6
        $ qa_art_capture("ch11_map471")
        click "Corridor"
        advance until screen "choice" timeout 60.0
        click "Leave it to Haruna's decision."
        advance until screen "sprite_choice_screen" timeout 60.0
        assert eval (store.ch11_map_seen == {"ch11_x_1876"})
        assert eval (len(renpy.get_screen("sprite_choice_screen").scope["choices"]) == 3)
