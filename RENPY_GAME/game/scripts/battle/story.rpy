init python:
    def normal_texture(n):
        return "gui/system/old/NORMAL.BIN_%08d.TM2_0000.PNG" % n

    def choice_art(path):
        code = path.rsplit("/", 1)[1].split("_")[0]
        codes = ("ha", "h", "k", "l", "si", "t")
        return normal_texture(44 + codes.index(code)) if persistent.ps2_art and code in codes else path

    def combat_face(unit, won):
        code = unit["code"]
        mood = 2 if not unit["hp"] or unit["state"] == "hurt" else 1 if won or unit["state"] == "happy" else 0
        if persistent.ps2_art:
            return normal_texture(133 + 3 * "hklst".index(code) + mood)
        return "gui/system/portraits/battle/" + code + ("", " happy", " sad")[mood] + ".webp"

    def combat_sprite(unit):
        idx = unit["image"]
        if persistent.ps2_art:
            return "images/original/chara/SCENEDAT.BIN_%08d.TM2_0000.PNG" % idx
        if idx == 1108:
            return "images/chara/nano_banana_3/mage_cast.webp"
        key = {1111:"knight 2",746:"k 7 angry",658:"t 7 angry",
               1087:"w 2 angry",1043:"ak 2 angry",1054:"ak 4 angry"}[idx]
        return "images/" + _art_index[key][0]

    def combat_text(en, ru, ja):
        return {"russian":ru, "japanese":ja}.get(_preferences.language, en)

    def combat_name(code):
        return renpy.translate_string(dict(s="Saito", l="Louise", k="Kirche", t="Tabitha",
            h="Henrietta", w="Weatherby", ak="Akina").get(code, "???")) if code not in ("mage","soldier","cloak") else {
            "mage":combat_text("Mage","Маг","魔道士"),
            "soldier":combat_text("Soldier","Солдат","兵士"),
            "cloak":combat_text("Cloaked figure","Фигура в плаще","マントの人物")}[code]

    def combat_move(key):
        if key=="dark_nova":
            return combat_text("Dark Nova","Тёмная вспышка","ダークノヴァ")
        if key=="smash":
            return combat_text("Smash","Сокрушительный удар","強打")
        if key in items:
            return duel_item_name(key)
        return combat_text(*{
            "strike":("Attack","Атака","攻撃"), "guard":("Guard","Защита","防御"),
            "heal":("Heal","Лечение","回復"), "d_slash":("Double Slash","Двойной удар","二連斬り"),
            "heroism":("Heroism","Героизм","ヒロイズム"), "fire_needle":("Fire Needle","Огненная игла","炎の針"),
            "air_needle":("Air Needle","Воздушная игла","風の針"), "water_needle":("Water Needle","Водяная игла","水の針"),
            "meteor":("Meteor","Метеор","メテオ"), "wind_moon_slash":("Wind Moon Slash","Лунный удар","風月斬"),
            "fire_arrow":("Fire Arrow","Огненная стрела","ファイアーアロー"), "wind_break":("Wind Break","Шквал","ウィンドブレイク"),
            "water_hazard":("Water Hazard","Поток","水流")}[key])

    def combat_fx(span):
        frames = []
        for n in range(span[0], span[1]+1):
            frames.extend(("gui/system/spells/spell_%d.webp" % n, .048))
        return Animation(*(frames + [Null(1024,960)]))

    # NORMAL 68: movie byte at 7464 + skill id. BTLMOV index = movie - 11.
    duel_casts = {"d_slash":6, "wind_moon_slash":7, "heroism":12, "meteor":13,
                  "air_needle":8, "wind_break":9, "fire_needle":4, "fire_arrow":5,
                  "water_needle":14, "water_hazard":15}
    # 02 shows a cloaked Weatherby. The cloaked opponent in scene 261 is Akina.
    duel_enemy_casts = {"mage":("dark_nova",11), "soldier":("smash",10),
                        "ak":("dark_nova",1), "w":("smash",3),
                        "k":("fire_arrow",5), "t":("wind_break",9)}

    def duel_movie(n):
        return "video/battle/BTLMOV%02d.webm" % n

    def duel_sound(fight):
        victim, move, amount, span = fight.events[0]
        if move in items:
            return "sfx_0090"
        if move=="guard":
            return "sfx_0088" if fight.actor["code"]=="s" else "sfx_0089"
        if move=="heal":
            return "sfx_0089"
        if amount is None:
            return "sfx_0047"
        if not any(event[2] for event in fight.events):
            return "sfx_0047"
        if fight.actor["code"]=="h":
            return "sfx_0092"
        # NORMAL 68, byte 7656+i. The SE bank offset of 46 is inferred.
        return "sfx_%04d" % (46 + dict(s=39,soldier=39,l=41,ak=41,cloak=41,
            unknown=41,mage=45,k=45,t=47,w=47)[fight.actor["code"]])

    def duel_target(move, unit):
        if move in items:
            return inventory.get(move,0)>0 and can_use_item_on(move,unit)
        return move=="heal" and 0<unit["hp"]<unit["max_hp"]

    class StoryFight:
        def __init__(self, number):
            self.bg, team, opponents = story_encounters[number]
            self.allies = []
            self.enemies = []
            self.auto = False
            self.events = []
            self.round = 1
            for code in team:
                hp = 240 if code == "s" else 160
                self.allies.append(self.unit(code, hp, 42, 18))
            for pos, code, image_id in opponents:
                boss = code not in ("mage","soldier")
                hp = (175 if boss else 100) + 32 * (len(team)-1)
                if len(opponents)==1:
                    hp += 90
                foe = self.unit(code,hp,36 if boss else 25,20 if boss else 12)
                foe.update(image=image_id, pos=pos)
                self.enemies.append(foe)
            self.turn = 0

        def unit(self,code,hp,atk,defense):
            return dict(uid=len(self.allies)+len(self.enemies), code=code, hp=hp, max_hp=hp, mp=120, max_mp=120, name=code, attack=atk,
                accuracy=98, defense=defense, def_bonus=0, state="normal", charge=None)

        def moves(self, unit=None):
            code = (unit if unit is not None else self.allies[self.turn])["code"]
            return ("strike", dict(s="d_slash",l="heroism",k="fire_needle",t="air_needle",h="water_needle")[code],
                dict(s="wind_moon_slash",l="meteor",k="fire_arrow",t="wind_break",h="water_hazard")[code],
                ) + (("guard",) if code=="s" else ("heal","guard"))

        def automatic(self):
            actor = self.allies[self.turn]
            target = min(alive(self.enemies),key=lambda u:u["hp"])
            if sum(bool(u["charge"] and u["charge"][1]==1) for u in alive(self.enemies))>1:
                return ("guard",None)
            # Minimum non-critical strike at the lowest damage roll.
            if target["hp"] <= int((22 + actor["attack"]*.5)*90/(100+target["defense"])):
                return ("strike",target)
            if any(u["charge"] and u["charge"][1]==1 for u in alive(self.enemies)):
                return ("guard",None)
            wounded = min(alive(self.allies),key=lambda u:u["hp"])
            if wounded["hp"] < 90 and "heal" in self.moves():
                return ("heal",wounded) if actor["mp"]>=skills["heal"]["consume"] else ("guard",None)
            if len(alive(self.enemies))>1 and self.turn==0 and len(alive(self.allies))>1 and actor["mp"]>=70:
                return (self.moves()[2],None)
            return ("strike",target)

        def pending_cast(self):
            actor = (self.allies+self.enemies)[self.turn]
            if not actor["charge"] or actor["charge"][1]!=1:
                return None
            move = actor["charge"][0]
            clip = duel_enemy_casts[actor["code"]][1] if "pos" in actor else duel_casts[move]
            return (clip, actor, move)

        def act(self, move=None, target=None):
            self.actor = (self.allies+self.enemies)[self.turn]
            if move=="heal" and "heal" not in self.moves():
                raise ValueError("Healing is unavailable for this fighter")
            self.clip = None
            self.recovery = None
            self.action_round = self.round
            for u in self.allies + self.enemies:
                u["state"] = "normal"
            self.events = []
            if self.turn < len(self.allies):
                actor = self.allies[self.turn]
                actor["def_bonus"] = 0
                if actor["charge"]:
                    move, ticks = actor["charge"]
                    actor["charge"] = (move,ticks-1) if ticks>1 else None
                    if not actor["charge"]:
                        self.clip = duel_casts[move]
                        target = actor.pop("aim",None)
                        if target is not None and not target["hp"]:
                            target = min(alive(self.enemies),key=lambda u:u["hp"])
                elif move in items:
                    before = target["hp"],target["mp"]
                    apply_item(move,target)
                    target["state"] = "happy"
                    self.recovery = "   ".join("+%d %s" % (delta,stat) for delta,stat in
                        ((target["hp"]-before[0],"HP"),(target["mp"]-before[1],"MP")) if delta)
                    self.events.append((target,move,0,(61,70)))
                elif move == "guard":
                    actor["def_bonus"] = 180
                    actor["mp"] = min(120,actor["mp"]+40)
                elif move != "strike":
                    skill = skills[move]
                    spend_mp(actor,skill)
                    if skill.get("cast_turns"):
                        actor["charge"] = (move,skill["cast_turns"])
                        actor["aim"] = target
                if move in items:
                    pass
                elif move == "guard" or actor["charge"]:
                    self.events.append((actor,move,None,None))
                else:
                    targets = alive(self.enemies) if move==self.moves()[2] else [target]
                    for victim in targets:
                        self.hit(actor,move,victim)
            else:
                actor = self.enemies[self.turn-len(self.allies)]
                self.enemy_act(actor)
            if not alive(self.enemies) or not alive(self.allies):
                return
            order = self.allies + self.enemies
            while True:
                self.turn = (self.turn+1)%len(order)
                if self.turn == 0:
                    self.round += 1
                if order[self.turn]["hp"]:
                    break

        def enemy_act(self,actor):
            self.actor = actor
            # Provisional AI. A foe can prepare one special per encounter.
            cast = duel_enemy_casts.get(actor["code"])
            if actor["charge"]:
                move, ticks = actor["charge"]
                if ticks>1:
                    actor["charge"] = (move,ticks-1)
                    self.events.append((actor,move,None,None))
                    return
                actor["charge"] = None
                self.clip = cast[1]
                targets = alive(self.allies)
                if skills[move]["target"]=="enemy":
                    targets = [renpy.random.choice(targets)]
                for victim in targets:
                    self.hit(actor,move,victim)
            elif cast and self.round==2:
                move = cast[0]
                spend_mp(actor,skills[move])
                actor["charge"] = (move,max(1,skills[move]["cast_turns"]))
                self.events.append((actor,move,None,None))
            else:
                self.hit(actor,"strike",renpy.random.choice(alive(self.allies)))

        def hit(self,actor,move,victim):
            basic = dict(power=22 if actor in self.allies else 20, accuracy=98)
            result = apply_skill_to_target(actor, basic if move=="strike" else skills[move],victim)
            span = (61,70) if move=="heal" else dict(s=(2,8),soldier=(91,98),l=(41,50),k=(51,60),
                t=(9,22),h=(30,40),mage=(51,60),w=(9,22),ak=(41,50)).get(actor["code"],(41,50))
            value = result.get("value",0)
            self.events.append((victim,move, value if move=="heal" else -value,span))

label story_battle(number):
    window auto hide None
    $ renpy.dynamic("fight", "quick_menu", "duel_stock", "_skipping", "_rollback")
    $ duel_stock = inventory.copy()
    $ quick_menu = False
    # Fade the entire outgoing scene into the first composed combat screen.
    # A black master-layer background would still carry the PS2 borders.
    $ renpy.transition(_fx_transition("fade", 1.0, None))
label story_battle_retry:
    $ fight = StoryFight(number)
    call screen story_combat(fight, "rewind" if _rollback and renpy.roll_forward_info() in ("auto","start") else "ready")
    $ _rollback = False
    $ _skipping = False
    $ renpy.config.skipping = None
    $ fight.auto = _return == "auto"
    while alive(fight.allies) and alive(fight.enemies):
        if fight.pending_cast():
            $ renpy.sound.stop(fadeout=.08)
            call screen duel_cinematic(*fight.pending_cast())
            $ renpy.music.stop(channel="duel_cast_fx", fadeout=.08)
        if fight.turn >= len(fight.allies) or fight.allies[fight.turn]["charge"]:
            $ fight.act()
        elif fight.auto:
            $ fight.act(*fight.automatic())
        else:
            $ duel_say(fight.allies[fight.turn], "turn")
            call screen story_combat(fight, "choose")
            if _return == "auto":
                $ fight.auto = True
                $ fight.act(*fight.automatic())
            else:
                $ fight.act(*_return)
        $ duel_action_voice(fight)
        $ renpy.sound.play("audio/sfx/" + duel_sound(fight) + ".ogg")
        call screen story_combat(fight, "effect")
        if _return == "manual":
            $ fight.auto = False
    $ duel_say((alive(fight.allies) or fight.allies)[0],"win" if alive(fight.allies) else "loss",True)
    # Clear the pre-battle cast under the opaque result screen. Keep the
    # result as the outgoing frame for the next story transition.
    $ _hide_all(None)
    $ _sprite_full_replace_pending = False
    call screen story_combat(fight, "end", _with_none=False)
    hide screen story_combat
    $ renpy.music.stop(channel="duel_voice",fadeout=.12)
    $ renpy.music.stop(channel="duel_hurt",fadeout=.12)
    $ renpy.sound.stop(fadeout=.12)
    if _return == "retry":
        $ inventory = duel_stock.copy()
        jump story_battle_retry
    return bool(alive(fight.allies))

