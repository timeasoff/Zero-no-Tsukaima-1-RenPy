init python:
    renpy.music.register_channel("duel_hurt", mixer="voice", loop=False, stop_on_mute=True)
    renpy.music.register_channel("duel_voice", mixer="voice", loop=False, stop_on_mute=True)
    renpy.music.register_channel("duel_cast_fx", mixer="sfx", loop=False, stop_on_mute=True)

    # VOICE_ID numbers. First attack IDs from NORMAL 68, others from the
    # same speaker's adjacent combat lines, selected by their Japanese text.
    duel_lines = {
        "s": dict(strike=8163, d_slash=8165, wind_moon_slash=8166, hurt=8170, turn=8176,
                  win=8182, loss=8184, item=8186, guard=8189),
        "l": dict(strike=4603, heroism=4604, meteor=4607, hurt=4609, turn=4617,
                  win=4623, loss=4625, item=4627, guard=4629, heal=4631),
        "k": dict(strike=2693, fire_needle=2694, fire_arrow=2695, hurt=2698, turn=2706,
                  win=2712, loss=2714, item=2716, guard=2718, heal=2721),
        "t": dict(strike=15216, air_needle=15218, wind_break=15220, hurt=15222, turn=15230,
                  win=15236, loss=15238, item=15240, guard=15243, heal=15245),
        "h": dict(strike=283, water_needle=285, water_hazard=286, hurt=289, turn=297,
                  win=303, loss=305, item=307, guard=309, heal=312),
        "mage": dict(strike=1387, dark_nova=1390, hurt=1394),
        "soldier": dict(strike=3903, smash=3906, hurt=3908),
        "ak": dict(strike=22, dark_nova=24, hurt=31),
        "w": dict(strike=15821, smash=15823, hurt=15828),
    }

    def duel_say(unit, cue, interrupt=False):
        code = unit["code"]
        lines = duel_lines["ak" if code in ("cloak","unknown") else code]
        number = lines.get(cue)
        if number and (interrupt or not renpy.music.is_playing(channel="duel_voice")):
            renpy.music.play("audio/voices/duel_%05d.ogg" % number,channel="duel_voice",fadeout=.05)

    def duel_action_voice(b):
        victim, move, amount, span = b.events[0]
        if not b.clip and (move in items or move in ("guard","heal","strike")):
            duel_say(b.actor,"item" if move in items else move,not b.auto)

    def duel_pain(b):
        hit = [unit for unit, _, amount, _ in b.events if amount and amount<0]
        if hit:
            # Keep group attacks intelligible. Prefer a fallen target.
            targets = [u for u in hit if not u["hp"]] or hit
            target = targets[(b.action_round+b.actor["uid"])%len(targets)]
            code = target["code"]
            number = duel_lines["ak" if code in ("cloak","unknown") else code]["hurt"]
            renpy.music.play("audio/voices/duel_%05d.ogg"%number,channel="duel_hurt",fadeout=.04)

    def duel_clip_audio(actor,move):
        duel_say(actor,move,True)
        cue = "sfx_0065" if actor["code"] in ("s","soldier") else "sfx_0089"
        renpy.music.play("audio/sfx/"+cue+".ogg",channel="duel_cast_fx",relative_volume=.62)
