init python:
    class DuelButtonSurface(renpy.Displayable):
        def __init__(self, fill, rim, **kwargs):
            super().__init__(**kwargs)
            self.fill, self.rim = fill, rim

        def render(self, width, height, st, at):
            w, h = int(width), int(height)
            out = renpy.Render(w,h)
            canvas = out.canvas()
            radius = min(19, w//2, h//2)
            for d, color in ((0,self.rim),(2,self.fill)):
                r = radius-d
                if r <= 0:
                    continue
                canvas.rect(color,(radius,d,w-2*radius,h-2*d))
                canvas.rect(color,(d,radius,w-2*d,h-2*radius))
                for x in (radius,w-radius):
                    for y in (radius,h-radius):
                        canvas.circle(color,(x,y),r)
            return out

style duel_button is button:
    background DuelButtonSurface("#f0d1a2","#b58752")
    hover_background DuelButtonSurface("#963f31","#ffd38a")
    insensitive_background DuelButtonSurface("#45362f","#745d48")
    padding (21,12)
    yminimum 68

style duel_button_text is button_text:
    size 28
    color ink
    insensitive_color "#c7b5a1"
    hover_color "#fff7e2"
    align (.5,.5)

screen duel_meter(current, limit, tint):
    fixed:
        xysize (208, 32)
        add Solid("#231613")
        add Solid(tint) xsize int(208*current/limit)
        text ("%d / %d" % (current,limit)) size 21 color "#fff" align (.5,.5) outlines [(1,"#141225",0,0)]

style duel_utility is duel_button:
    background DuelButtonSurface("#50362b","#d4aa70")
    hover_background DuelButtonSurface("#963f31","#ffd38a")
style duel_utility_text is duel_button_text:
    color "#ffe3b5"

transform duel_vanish:
    alpha 1.0
    pause .24
    easeout .52 alpha 0.0

screen story_combat(b, phase):
    modal True
    default move = None
    default bag = False
    $ won = not alive(b.enemies)
    $ active = b.turn if phase=="choose" else -1
    $ events = b.events if phase=="effect" else []
    if persistent.ps2_art:
        add _ps2_frame(_original_bg(b.bg))
    else:
        add ("images/"+_art_index[b.bg][0]) xysize (1920,1080) fit "cover"
    add Solid("#40231224")
    for enemy in b.enemies:
        $ cx = (615,960,1305)[enemy["pos"]]
        if enemy["hp"] or any(e[0] is enemy for e in events):
            if enemy["hp"]:
                add combat_sprite(enemy) xcenter cx yanchor 1.0 ypos 823 xysize (810,709) fit "contain" nearest persistent.ps2_art
            else:
                add combat_sprite(enemy) at duel_vanish xcenter cx yanchor 1.0 ypos 823 xysize (810,709) fit "contain" nearest persistent.ps2_art
            button:
                xcenter cx ypos 92
                background Solid("#30201bed")
                hover_background Solid("#704638")
                action Show("duel_profile",unit=enemy,b=b)
                sensitive bool(enemy["hp"])
                if not enemy["hp"]:
                    at duel_vanish
                padding (26,9)
                vbox:
                    text combat_name(enemy["code"]) size 30 xalign .5 color "#fff2dc"
                    use duel_meter(enemy["hp"],enemy["max_hp"],"#b63e60")
                    if enemy["charge"] and enemy["hp"]:
                        text duel_countdown(enemy) size 22 xalign .5 color "#ffda88"
            if move and move!="heal" and move not in items:
                textbutton combat_text("Target","Цель","対象") style "duel_button" xcenter cx ypos 491 xsize 265 action Return((move,enemy))
    add Solid("#30201b") ysize 66
    add Solid("#d9ac69") ypos 65 ysize 2
    $ shown_round = getattr(b, "action_round", b.round) if events else b.round
    text (combat_text("Round","Раунд","ターン")+"  %02d"%shown_round) xpos 65 ypos 10 size 30 color "#efc580"
    if events:
        $ casting = events[0][0]["charge"] if events[0][2] is None else None
        $ prefix = combat_text("Charging · ", "Подготовка · ", "詠唱中・") if casting else ""
        text (prefix + combat_move(events[0][1])) xalign .5 ypos 9 size 31 color "#fff2dc"
    elif phase=="choose":
        text (combat_text("Choose a target","Выберите цель","対象を選択") if move else combat_name(b.allies[active]["code"])) xalign .5 ypos 9 size 31 color "#fff2dc"
    for victim, used, amount, span in events:
        if span and "pos" in victim:
            $ fx_x = (615,960,1305)[victim["pos"]]
            $ fx_y = 456
            if amount:
                add combat_fx(span) xcenter fx_x ycenter fx_y xysize (480,450)
            text (getattr(b,"recovery",None) or ("%+d"%amount if amount else combat_text("Miss","Промах","ミス"))) xcenter fx_x ycenter fx_y size 66 color ("#91ffca" if amount>0 else "#fff3c9") outlines [(4,"#261431",0,0)]
    add Solid("#2b1d19") ypos 777
    add Solid("#d9ac69") ypos 777 ysize 3

    hbox:
        xalign .5 ypos 790 spacing 12
        for ix, member in enumerate(b.allies):
            button:
                xysize (408,168)
                padding (10,9)
                background Solid("#884134" if ix==active else "#49332a")
                hover_background Solid("#356353")
                if move=="heal" or move in items:
                    action Return((move,member))
                    sensitive duel_target(move,member)
                else:
                    action Show("duel_profile",unit=member,b=b)
                hbox:
                    yalign .5
                    spacing 18
                    fixed:
                        yalign .5
                        xysize (126,126)
                        add combat_face(member,won) xysize (126,126) nearest persistent.ps2_art
                        for recipient, skill_used, delta, frames in events:
                            if recipient is member and frames:
                                if delta or skill_used in items:
                                    add Solid("#ff381e55" if delta<0 else "#3ef7ac55")
                                    add combat_fx(frames) align (.5,.5) xysize (146,137)
                                $ change = getattr(b,"recovery",None) or ("%+d"%delta if delta else combat_text("Miss","Промах","ミス"))
                                text change xalign .5 yalign 1.0 size (23 if len(change)>6 else 38) color ("#aaffca" if delta>=0 else "#fff2c4") outlines [(3,"#351710",0,0)] text_align .5
                    vbox:
                        yalign .5
                        spacing (3 if member["charge"] else 6)
                        text combat_name(member["code"]) size 28 color "#fff2dc"
                        use duel_meter(member["hp"],member["max_hp"],"#28866f")
                        use duel_meter(member["mp"],120,"#466bc2")
                        if member["charge"] and member["hp"]:
                            text duel_countdown(member) color "#ffda88" size 22 xsize 208 text_align .5
    hbox:
        xalign .5 ypos 975 spacing 10
        style_prefix "duel"
        if phase=="rewind":
            textbutton combat_text("Restart battle","Начать бой заново","戦闘をやり直す") action Return("start")
            textbutton combat_text("Return to before battle","Вернуться до боя","戦闘前に戻る") action Rollback()
        elif b.auto and phase=="effect":
            textbutton combat_text("Manual","Вручную","手動") action Return("manual")
        elif phase=="ready":
            textbutton combat_text("Begin battle","Начать бой","戦闘開始") action Return("start")
            textbutton combat_text("Auto","Автобой","自動戦闘") action Return("auto")
            textbutton combat_text("Save","Сохранить","セーブ") action ShowMenu("save")
            textbutton combat_text("Skip battle","Пропустить бой","戦闘スキップ") action Return("skip")
        elif phase=="choose":
            if bag:
                textbutton combat_text("Back","Назад","戻る") action SetScreenVariable("bag",False)
            elif move:
                textbutton combat_text("Back","Назад","戻る") action SetScreenVariable("move",None)
            else:
                textbutton combat_text("Items","Предметы","アイテム") style "duel_utility" action SetScreenVariable("bag",True)
                null width 28
                for idx, key_name in enumerate(b.moves()):
                    $ cost = skills[key_name]["consume"] if key_name in skills else 0
                    $ suffix = ("  %d MP"%cost if cost else "  +40 MP" if key_name=="guard" else "")
                    $ allowed = b.allies[active]["mp"]>=cost and (key_name!="heal" or any(0<u["hp"]<u["max_hp"] for u in b.allies))
                    textbutton (combat_move(key_name)+suffix) sensitive allowed action (Return((key_name,None)) if key_name=="guard" or idx==2 else SetScreenVariable("move",key_name))
                null width 28
                textbutton combat_text("Auto","Автобой","自動戦闘") style "duel_utility" action Return("auto")
        elif phase=="end":
            if not won:
                textbutton combat_text("Retry","Повторить","再挑戦") action Return("retry")
            textbutton combat_text("Continue","Продолжить","次へ") action Return("done")
    if phase=="choose" and bag:
        frame:
            background Solid("#32201bfd")
            xysize (1570,640)
            xalign .5 ypos 105
            padding (66,46)
            vbox:
                spacing 14
                text combat_text("Items","Предметы","アイテム") color "#fff2dc" size 38 xalign .5
                if not inventory:
                    text combat_text("No items left","Предметов не осталось","アイテムがありません") color "#efc580" size 30 xalign .5
                hbox:
                    spacing 22
                    for column in range(3):
                        vbox:
                            spacing 8
                            for item_key in list(inventory)[column::3]:
                                button:
                                    style "duel_button"
                                    xysize (464,105)
                                    sensitive any(duel_target(item_key,u) for u in b.allies)
                                    action [SetScreenVariable("bag",False),SetScreenVariable("move",item_key)]
                                    vbox:
                                        align (.5,.5)
                                        text (duel_item_name(item_key)+"  ×%d"%inventory[item_key]) style "duel_button_text"
                                        text duel_recovery(item_key) style "duel_button_text" size 23
    if phase=="choose" and move in items:
        text (duel_item_name(move)+"  ·  "+combat_text("Select an ally","Выберите союзника","味方を選択")) xalign .5 ypos 705 color "#fff" outlines [(3,walnut,0,0)]
    if phase=="choose" and move=="heal":
        text combat_text("Select a wounded ally","Выберите раненого союзника","負傷した仲間を選択") xalign .5 ypos 705 color "#fff" outlines [(3,"#171530",0,0)]
    if phase=="effect":
        $ fallen = any("pos" in u and not u["hp"] for u,_,_,_ in events)
        timer .12 action Function(duel_pain,b,_update_screens=False)
        timer (.86 if fallen else .52 if b.auto else .85) modal True action Return("next")
    if phase=="end":
        frame:
            align (.5,.43)
            padding (90,26)
            background Solid("#32201bfd")
            text (combat_text("Victory","Победа","勝利") if won else combat_text("Defeat","Поражение","敗北")) size 58 color "#fff2dc"


screen duel_cinematic(n, actor, move):
    modal True
    # 30 fps. Skip the black lead-in and stop at the last moving frame.
    $ last_frame = {1:162,2:134,3:134,7:73,8:73,13:110}.get(n,103)
    $ duration = (last_frame + 1 - 24) / 30.0
    timer .08 action Function(duel_clip_audio,actor,move,_update_screens=False)
    add Solid("#20140e")
    add Movie(play=duel_movie(n),loop=False,channel="movie",size=(640,448)) align (.5,.5) xysize (1543,1080)
    button:
        xfill True
        yfill True
        background None
        action Return(True)
    key "dismiss" action Return(True)
    timer duration action Return(True)
