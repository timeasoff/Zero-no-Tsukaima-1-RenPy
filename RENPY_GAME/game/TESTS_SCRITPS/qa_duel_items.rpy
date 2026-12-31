label qa_duel_items_start:
    $ renpy.dynamic("inventory", "fight")
    $ inventory = {}
    python:
        for cues in duel_lines.values():
            for number in cues.values():
                assert renpy.loadable("audio/voices/duel_%05d.ogg" % number)
        trial = StoryFight(515)
        trial.allies[0]["hp"] = 20
        assert "heal" not in trial.moves() and trial.automatic()[0]!="heal"
        assert "guard" in trial.moves()
        for group in range(4):
            for repeat in range(4):
                duel_grant(group)
        assert len(inventory)==12 and set(inventory.values())=={9}
        trial = StoryFight(764)
        trial.allies[0].update(hp=66,mp=10)
        trial.allies[1]["hp"]=0
        trial.enemies[0]["hp"]=4
        assert trial.automatic()==("strike",trial.enemies[0])
        for scene in (15,399,537,748):
            trial = StoryFight(scene)
            for foe in trial.enemies:
                trial.round = 2
                trial.enemy_act(foe)
                assert foe["charge"]
                while foe["charge"]:
                    trial.enemy_act(foe)
                assert trial.clip and renpy.loadable(duel_movie(trial.clip))
        for key in inventory.copy():
            trial = StoryFight(15)
            unit = trial.allies[0]
            assert not duel_target(key,unit)
            unit.update(hp=1,mp=0)
            assert duel_target(key,unit)
            trial.act(key,unit)
            assert inventory[key]==8 and trial.turn==1 and trial.recovery
            assert not duel_target(key,dict(unit,hp=0))
        for team in (15,279,427):
            for ix in range(len(StoryFight(team).allies)):
                trial = StoryFight(team)
                trial.turn = ix
                skill = trial.moves()[2]
                trial.act(skill)
                assert trial.clip is None and trial.allies[ix]["charge"]==(skill,2)
                for tick in range(skills[skill]["cast_turns"]):
                    trial.turn = ix
                    trial.act()
                assert trial.clip==duel_casts[skill] and renpy.loadable(duel_movie(trial.clip))
                assert trial.allies[ix]["mp"]==50
                assert renpy.loadable("audio/sfx/"+duel_sound(trial)+".ogg")
                trial = StoryFight(team)
                trial.turn = ix
                skill = trial.moves()[1]
                trial.act(skill,trial.enemies[-1])
                assert trial.clip is None and trial.allies[ix]["charge"]==(skill,1)
                trial.turn = ix
                trial.act()
                assert trial.events[0][0] is trial.enemies[-1] and trial.allies[ix]["mp"]==70
                assert trial.clip==duel_casts[skill] and renpy.loadable(duel_movie(trial.clip))
    $ fight = StoryFight(15)
    $ fight.allies[0]["hp"] = 120
    call screen story_combat(fight,"choose")
    $ fight.act(*_return)
    $ assert inventory["Bread"]==7 and fight.allies[0]["hp"]==220
    call screen story_combat(fight,"effect")
    call story_battle(15)
    "Done."
    return

testsuite qa_duel_items:
    testcase bag:
        skip until screen "main_menu" timeout 30.0
        run Language(None)
        run Start("qa_duel_items_start")
        skip until screen "story_combat" timeout 20.0
        click "Items"
        pause 0.4
        $ qa_art_capture("bag")
        click "Bread"
        click pos (0.39,0.8)
        pause 1.3
        click "Begin battle"
        assert eval (not _skipping and not renpy.is_skipping())
        keysym "K_TAB"
        assert eval (not renpy.is_skipping())
        click "Wind Moon Slash"
        pause 1.2
        assert eval (not renpy.can_rollback())
        keysym "K_PAGEUP"
        assert eval (fight.allies[0]["charge"]==("wind_moon_slash",2))
        click "Guard"
        pause 4.0
        click "Guard"
        pause 3.0
        assert eval (renpy.get_screen("duel_cinematic") is not None)
        assert eval (fight.allies[0]["charge"]==("wind_moon_slash",1) and all(foe["hp"]==foe["max_hp"] for foe in fight.enemies))
        assert eval (renpy.music.get_playing(channel="duel_voice") is not None)
        assert eval (renpy.music.get_playing(channel="duel_cast_fx") is not None)
        $ qa_art_capture("release")
        pause 6.0
        assert eval (not renpy.get_screen("duel_cinematic"))
        run MainMenu(confirm=False)

label qa_duel_rewind_start:
    $ scene_fx("", "forest", sprites=("l 2 angry", "s 7 angry"))
    "Before battle."
    call story_battle(15)
    $ assert not _sprite_slots
    $ fade_fx("forest", sprites=("mage", "s 1 angry"))
    "After battle."
    return

testsuite qa_duel_entry:
    testcase transition:
        skip until screen "main_menu" timeout 30.0
        run Language(None)
        run SetField(persistent, "ps2_art", True)
        run Start("qa_duel_rewind_start")
        skip until "Before battle." timeout 10.0
        pause 0.6
        $ qa_art_capture("entry_before")
        click
        pause 0.48
        $ qa_art_capture("entry_cover")
        pause 0.24
        $ qa_art_capture("entry_reveal")
        pause 0.5
        $ qa_art_capture("entry_ready")
        assert "Begin battle"
        run MainMenu(confirm=False)

testsuite qa_duel_rewind:
    testcase rewind:
        skip until screen "main_menu" timeout 30.0
        run Language(None)
        run Start("qa_duel_rewind_start")
        advance until "Begin battle" timeout 10.0
        click "Auto"
        pause 0.25
        $ qa_art_capture("manual")
        advance until "Continue" timeout 45.0
        click "Continue"
        pause 0.18
        $ qa_art_capture("exit_start")
        pause 0.32
        $ qa_art_capture("exit_black")
        pause 0.7
        $ qa_art_capture("exit_after")
        keysym "K_PAGEUP"
        pause 0.5
        $ qa_art_capture("rewind")
        click "Restart battle"
        assert eval (not renpy.can_rollback() and fight.round==1)
        click "Auto"
        advance until "Continue" timeout 45.0
        click "Continue"
        pause 1.2
        keysym "K_PAGEUP"
        pause 0.5
        click "Return to before battle"
        pause 0.4
        assert "Before battle."
        run MainMenu(confirm=False)

label qa_duel_targets_start:
    $ fight = StoryFight(279)
    python:
        fight.turn=4
        fight.enemies[0]["charge"]=("dark_nova",1)
        fight.act()
        assert len(fight.events)==4
        assert duel_sound(fight)=="sfx_0091"
        assert [event[0] for event in fight.events]==fight.allies
    call screen story_combat(fight,"effect")
    $ fight.turn = 1
    $ fight.allies[1]["charge"]=("meteor",2)
    call screen story_combat(fight,"choose")
    python:
        fight.actor=fight.allies[0]
        fight.enemies[0]["hp"]=0
        fight.events=[(fight.enemies[0],"strike",-40,(2,8))]
    call screen story_combat(fight,"effect")
    call screen story_combat(fight,"ready")
    return

testsuite qa_duel_targets:
    testcase enemy:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
        run Start("qa_duel_targets_start")
        skip until screen "story_combat" timeout 20.0
        pause 0.22
        assert eval (renpy.music.get_playing(channel="duel_hurt") is not None)
        $ qa_art_capture("aoe")
        pause 1.0
        $ qa_art_capture("louise")
        click pos (0.39,0.8)
        pause 0.3
        assert eval (renpy.get_screen("duel_profile") is not None)
        $ qa_art_capture("profile")
        click "Закрыть"
        click pos (0.32,0.12)
        pause 0.3
        $ qa_art_capture("foe")
        click "Закрыть"
        click "Защита"
        pause 0.40
        assert eval (renpy.music.get_playing(channel="duel_hurt") is not None)
        $ qa_art_capture("fade")
        pause 0.7
        $ qa_art_capture("gone")
        run MainMenu(confirm=False)
