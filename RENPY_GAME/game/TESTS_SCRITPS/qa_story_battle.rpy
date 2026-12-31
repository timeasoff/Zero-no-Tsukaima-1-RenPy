init python:
    def qa_story_fights():
        assert len(story_encounters)==24
        for n in list(range(44,50)) + list(range(133,148)):
            assert renpy.loadable(normal_texture(n)), n
        for n in range(2,100):
            assert renpy.loadable("gui/system/spells/spell_%d.webp" % n), n
        for code in "hklst":
            for mood in ("", " happy", " sad"):
                assert renpy.loadable("gui/system/portraits/battle/" + code + mood + ".webp")
        demo = StoryFight(15)
        demo.act("wind_moon_slash")
        assert demo.allies[0]["charge"]
        demo.allies[0]["hp"] -= 80
        demo.act("heal",demo.allies[0])
        assert demo.allies[0]["hp"]==240
        demo.act()
        demo.act()
        assert demo.action_round == 1 and demo.round == 2
        demo.act()
        demo.act("guard")
        assert demo.allies[1]["def_bonus"] > 0
        demo.act()
        demo.act()
        demo.act()
        assert len(demo.events)==2 and not demo.allies[0]["charge"]
        for scene_id in story_encounters:
            for attempt in range(10):
                match_state = StoryFight(scene_id)
                assert renpy.loadable("images/"+_art_index[match_state.bg][0])
                assert renpy.loadable("images/"+_art_index[match_state.bg][1])
                for foe in match_state.enemies:
                    assert renpy.loadable(combat_sprite(foe))
                    assert renpy.loadable("images/original/chara/SCENEDAT.BIN_%08d.TM2_0000.PNG"%foe["image"])
                while alive(match_state.enemies) and alive(match_state.allies):
                    assert match_state.round<100
                    if match_state.turn<len(match_state.allies) and not match_state.allies[match_state.turn]["charge"]:
                        match_state.act(*match_state.automatic())
                    else:
                        match_state.act()
                assert alive(match_state.allies), scene_id

label qa_duel_demo:
    $ qa_story_fights()
    $ persistent.ps2_art = False
    $ previous_skip_setting = _skipping
    call story_battle(279)
    $ assert _skipping == previous_skip_setting and not renpy.music.is_playing(channel="duel_cast_fx")
    $ persistent.ps2_art = True
    call story_battle(748)
    $ qa_faces = [dict(char=c, text=c, target=c) for c in ("louise","siesta","tabitha","kirche","haruna","henrietta")]
    call screen portrait_choice_screen(qa_faces, PORTRAIT_CHOICE_BG)
    call story_battle(515)
    "Done."
    return

testsuite qa_story_battle:
    testcase play:
        skip until screen "main_menu" timeout 30.0
        run Language(None)
        run Start("qa_duel_demo")
        skip until screen "story_combat" timeout 20.0
        click "Begin battle"
        pause 0.4
        $ qa_art_capture("duel1")
        click "Double Slash"
        click "Target"
        pause 1.0
        click "Auto"
        advance until "Continue" timeout 40.0
        click "Continue"
        run Language("russian")
        pause 0.5
        $ qa_art_capture("duel2")
        click "Начать бой"
        pause 0.3
        $ qa_art_capture("duel3")
        click "Автобой"
        advance until "Продолжить" timeout 50.0
        click "Продолжить"
        pause 0.4
        assert eval (not renpy.get_screen("story_combat"))
        $ qa_art_capture("duel4")
        click pos (0.21, 0.41)
        pause 0.5
        run Language("japanese")
        pause 0.5
        $ qa_art_capture("duel5")
        assert not "戦闘スキップ"
        click "自動戦闘"
        advance until "次へ" timeout 60.0
        click "次へ"
        pause 0.3
        assert eval (not renpy.get_screen("story_combat"))
        run MainMenu(confirm=False)

