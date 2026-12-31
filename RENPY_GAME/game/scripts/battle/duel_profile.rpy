init python:
    def duel_countdown(unit):
        turns = unit["charge"][1]
        return combat_text("%d turn left" if turns==1 else "%d turns left",
            "Остался %d ход" if turns==1 else "Осталось %d хода", "あと%dターン") % turns

    def duel_skill_info(key):
        ru,ja = {
            "d_slash":("Два удара мечом по одному противнику.","敵単体を二段斬りで攻撃。"),
            "wind_moon_slash":("Лезвие ветра поражает всех противников.","風の刃で敵全体を攻撃。"),
            "heroism":("Мощный удар магией Пустоты по одной цели.","虚無の魔法で敵単体を攻撃。"),
            "meteor":("Метеоритный дождь обрушивается на всех противников.","隕石で敵全体を攻撃。"),
            "fire_needle":("Огненные иглы пронзают одного противника.","炎の針で敵単体を攻撃。"),
            "fire_arrow":("Огненная буря охватывает всех противников.","炎で敵全体を攻撃。"),
            "air_needle":("Иглы из сжатого воздуха поражают одну цель.","風の針で敵単体を攻撃。"),
            "wind_break":("Ураган поражает всех противников.","暴風で敵全体を攻撃。"),
            "water_needle":("Водяные иглы пронзают одного противника.","水の針で敵単体を攻撃。"),
            "water_hazard":("Волна накрывает всех противников.","大波で敵全体を攻撃。"),
            "heal":("Восстанавливает союзнику до 100 HP.","味方単体のHPを最大100回復。"),
            "dark_nova":("Тёмный взрыв поражает весь отряд.","闇の爆発で敵全体を攻撃。"),
            "smash":("Тяжёлый удар по одной цели.","敵単体に強烈な一撃。"),
        }[key]
        return combat_text(skills[key]["description"].split(" Charges ")[0],ru,ja)

screen duel_profile(unit,b):
    modal True
    zorder 210
    key "game_menu" action Hide("duel_profile")
    add Solid("#140b09b8")
    $ foe = "pos" in unit
    $ person = dict(s="saito",l="louise",k="kirche",t="tabitha",h="henrietta").get(unit["code"])
    $ moveset = [duel_enemy_casts[unit["code"]][0]] if foe and unit["code"] in duel_enemy_casts else ([] if foe else [key for key in b.moves(unit) if key in skills])
    frame:
        align (.5,.5)
        background DuelButtonSurface("#34231e","#cf9e61")
        padding (50,40)
        xsize 1180
        vbox:
            spacing 21
            hbox:
                spacing 36
                if foe:
                    add combat_sprite(unit) xysize (190,190) fit "contain" nearest persistent.ps2_art
                else:
                    add combat_face(unit,False) xysize (190,190) nearest persistent.ps2_art
                vbox:
                    spacing 10
                    text combat_name(unit["code"]) size 46 color "#ffda98"
                    text ("HP  %d / %d      MP  %d / %d"%(unit["hp"],unit["max_hp"],unit["mp"],unit["max_mp"])) size 29 color "#fff2dc"
                    if person:
                        text renpy.translate_string(char_data[person]["description"]) size 27 color "#f5debd" xmaximum 840
            if unit["charge"] and unit["hp"]:
                text (combat_move(unit["charge"][0])+"   ·   "+duel_countdown(unit)) color "#ffda88" size 28
            for ability in moveset:
                add Solid("#94693f") xsize 1080 ysize 2
                $ skill = skills[ability]
                $ ticks = max(1,skill["cast_turns"]) if foe else skill["cast_turns"]
                hbox:
                    spacing 22
                    vbox:
                        xsize 355
                        text combat_move(ability) color "#ffe2ab" size 30
                        text (("%d MP"%skill["consume"])+("   ·   "+combat_text("%d turn" if ticks==1 else "%d turns","%d ход" if ticks==1 else "%d хода","%dターン")%ticks if ticks else "")) size 24 color "#dab886"
                    text duel_skill_info(ability) color "#fff2dc" size 27 xmaximum 690 yalign .5
            textbutton combat_text("Close","Закрыть","閉じる") style "duel_button" xalign .5 action Hide("duel_profile")
