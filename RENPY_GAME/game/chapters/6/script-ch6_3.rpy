# Chapter 6, part 3: Henrietta night-city date, source scenes 1164-1168.
# Source: ps2_source/chapters/chapter_07_家出のお姫さま.txt (src L1165-1360),
# exact arguments in ps2_source/events_full/chapter_07 (L1105-1106 date gate,
# L1108-1286 scenes 1164-1168).
# The date is entered unconditionally from the end of ch6_2 (source scene 374:
# 【デート】アンリエッタ -> 1164); the postdate target +375 is core scene 375 of
# chapter_08 (chapter 7), now ported; the part tail is `jump ch7`.
# Conventions of chapter 6: no show_sprites (ch6_1/ch6_2), backgrounds/CG as
# id(K) placeholders, system SE not ported, BGM by id (t9 = +10, t15 = +16).

label ch6_3:
    # Source date gate (events_full chapter_07 L1105-1106):
    #   dateItem("アンリエッタ", +1164); date(+375, false, +4).
    # Дére/тундére-событие вместо даты — как date() (гейт-эталон
    # script-ch5_10.rpy): zero_tundele >= 211 → tndl_pick() (chapter_91, дére);
    # слот 0 дére = кормёжка (sp_l1), K=11; остальные дére-слоты 1..5 и весь
    # тундére-блок (chapter_90, <40) не портированы → fallthrough в дату.
    # Тундэре-ветка (PS2 date(): zero_tundele < 40 → getTunScene()).
    if zero_tundele < 40:
        $ tndl_shown = tndl_call_extra(True, zero_tun_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            # Postdate +375 = chapter_08 core scene 375 = начало главы 7
            # (script-ch7_1.rpy, label ch7): хук установлен при портировании
            # части 3 главы 7 (script-ch7_3.rpy).
            jump ch7
    if zero_tundele >= 211:
        $ tndl_shown = tndl_call_extra(False, zero_dele_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            # Postdate +375 = chapter_08 core scene 375 = начало главы 7
            # (script-ch7_1.rpy, label ch7): хук установлен при портировании
            # части 3 главы 7 (script-ch7_3.rpy).
            jump ch7

    jump ch6_3_s1164

label ch6_3_s1164:
    # Source scene 1164 (src L1165-1261): gate of the inn, night stroll to town,
    # the ring stall, 3-choice menu to scenes 1165-1167.
    play sound sfx_0055
    # [BG stage image=+43][TRANS][BGM play=+10][SE se0 play=+55 skipped][SPRITE lay8 +810 skipped]
    $ fade_fx("room_bed_night", new_music="t9")
    $ show_sprites(("h 5 happy",))
    voice "ch6.3_h_001"
    h "Oh, good! You're still up."
    # [SPRITE lay5 +412]
    $ show_sprites(("h 5 happy", "s 5"))
    voice "ch6.3_s_001"
    s "Your Majesty? What's the matter?"
    $ show_sprites(("h 5", "s 5"))
    voice "ch6.3_h_002"
    h "I came to ask a small favor of you, Sir Familiar."
    voice "ch6.3_s_002"
    s "A favor? Anything I can do, just say the word."
    $ show_sprites(("h 5 happy", "s 5"))
    voice "ch6.3_h_003"
    h "Oh, wonderful! I've always wanted to see the town at night. Would you show me around?"
    # [SPRITE lay5 +418]
    $ show_sprites(("h 5 happy", "s 5 sad"))
    voice "ch6.3_s_003"
    s "Wh-what?! Louise just gave me hell for taking you out this afternoon! I barely made it out alive!"
    $ show_sprites(("h 5", "s 5 sad"))
    voice "ch6.3_h_004"
    h "I have been out a few times during the day, but I have never once seen the town after sunset."
    # [SPRITE lay5 +451]
    $ show_sprites(("h 5", "s 6 sad"))
    voice "ch6.3_s_004"
    s "You mean… you want us to sneak out of the inn and go into town?"
    voice "ch6.3_h_005"
    h "Yes. Let's go."
    # [SPRITE lay8 +810]
    $ show_sprites(("h 5 happy", "s 6 sad"))
    voice "ch6.3_h_006"
    h "See? I've even changed. I'm all ready to go."
    # [SPRITE lay5 +416]
    $ show_sprites(("h 5 happy", "s 5 angry"))
    voice "ch6.3_s_005"
    s "Well, I'm not! Mentally, for one thing!"
    $ show_sprites(("h 5 sad", "s 5 angry"))
    voice "ch6.3_h_007"
    h "Is that a no?{#ch6_3_d001}"
    # [SPRITE lay5 +418]
    $ show_sprites(("h 5 sad", "s 5 sad"))
    th "Ugh! When the princess looks at me like that, I feel so guilty!"
    th "But then again… I really don't want another run-in with Louise…"
    # [voice 394]
    voice "ch6.3_h_008"
    h "…{#ch6_3_d002}"
    # [SPRITE lay5 +412]
    $ show_sprites(("h 5 sad", "s 5"))
    voice "ch6.3_s_006"
    s "All right. But we'll have to sneak out so Louise doesn't catch us, okay?"
    # [SPRITE lay8 +810]
    $ show_sprites(("h 5 happy", "s 5"))
    voice "ch6.3_h_009"
    h "Of course! Naturally!"
    # [SPRITE lay5 +418]
    $ show_sprites(("h 5 happy", "s 5 sad"))
    th "Man… I just can't say no to a girl when she insists. That's going to be the death of me someday."
    # [SPRITE hide][BG stage hide][WAIT waitAction skipped]
    # [BG stage image=+40][TRANS][SE se1 play=+37][SPRITE lay8 +810]
    $ fade_fx("town_night")
    $ ps2_ambience(audio.sfx_0037)
    $ show_sprites(("h 5 happy",))
    voice "ch6.3_h_010"
    h "My…!{#ch6_3_d003}"
    # [SPRITE lay5 +390]
    $ show_sprites(("h 5 happy", "s 1"))
    voice "ch6.3_s_007"
    s "Is something the matter?"
    $ show_sprites(("h 5", "s 1"))
    voice "ch6.3_h_011"
    h "How the town changes at night! Why, you'd hardly recognize it in the dark. It's like a different town altogether…!"
    # [SPRITE lay5 +423]
    $ show_sprites(("h 5", "s 3"))
    voice "ch6.3_s_008"
    s "Well, this part of town sure does."
    voice "ch6.3_merchant_001"
    merchant "Step right up, step right up! Hey, lad, that's a pretty girl you've got there! How about a little something for the lady?"
    # [SPRITE lay8 +810]
    $ show_sprites(("h 5 happy", "s 3"))
    voice "ch6.3_h_012"
    h "My, how pretty! So many colorful rings!"
    # [SPRITE lay5 +396]
    $ show_sprites(("h 5 happy", "s 1 sad"))
    voice "ch6.3_s_009"
    s "Um… Your Majesty, have you never seen rings like these before?"
    voice "ch6.3_h_013"
    h "Oh, I have. But aren't they lovely? Oh, this one…"
    voice "ch6.3_merchant_002"
    merchant "Miss, which one caught your eye?"
    # [SPRITE lay8 +808]
    $ show_sprites(("h 5", "s 1 sad"))
    voice "ch6.3_h_014"
    h "Let's see… That one at the top, perhaps. Such delicate work…"
    # [SPRITE lay5 +390]
    $ show_sprites(("h 5", "s 1"))
    voice "ch6.3_s_010"
    s "Princess…{#dupmerge_0009}"
    # 【選択肢】src L1259-1261 → scenes 1165-1167
    menu:
        "I'll buy it for you":
            jump ch6_3_s1165
        "You must have better ones":
            jump ch6_3_s1166
        "Wouldn't you like to see other shops too?":
            jump ch6_3_s1167

label ch6_3_s1165:
    # Source scene 1165 (src L1263-1278): "I'll buy it for you" branch.
    $ ps2_ambience(audio.sfx_0037)
    # [BGM play=+10][SE se1 play=+37][BG stage image=+40]
    $ fade_fx("town_night", new_music="t9")
    $ show_sprites(("h 5", "s 3"))
    voice "ch6.3_s_011"
    s "I'll buy it for you."
    $ show_sprites(("h 5 happy", "s 3"))
    voice "ch6.3_h_015"
    h "Are you sure?{#ch6_3_d005}"
    $ show_sprites(("h 5 happy", "s 1"))
    voice "ch6.3_s_012"
    s "Well, I've got enough on me for a ring like that."
    $ show_sprites(("h 5 sad", "s 1"))
    voice "ch6.3_h_016"
    h "No, that's not what I mean…"
    # → next scene 1168
    jump ch6_3_s1168

label ch6_3_s1166:
    # Source scene 1166 (src L1280-1299): "You must have better ones" branch.
    $ ps2_ambience(audio.sfx_0037)
    # [BGM play=+10][SE se1 play=+37][BG stage image=+40]
    $ fade_fx("town_night", new_music="t9")
    $ show_sprites(("h 5", "s 3 sad"))
    voice "ch6.3_s_013"
    s "You must have nicer rings than these, right?"
    $ show_sprites(("h 5 sad", "s 3 sad"))
    voice "ch6.3_h_017"
    h "Well, that is true, but…"
    $ show_sprites(("h 5", "s 3 sad"))
    voice "ch6.3_h_018"
    h "But they're either family heirlooms or gifts to my family. None of them belong to me personally."
    $ show_sprites(("h 5", "s 1 sad"))
    voice "ch6.3_s_014"
    s "Princess…{#dupmerge_0009}"
    voice "ch6.3_h_019"
    h "The ring itself may not be worth much, but the joy of looking through them and choosing one myself… You can't put a price on that."
    # → next scene 1168
    jump ch6_3_s1168

label ch6_3_s1167:
    # Source scene 1167 (src L1301-1318): "See other shops" branch.
    $ ps2_ambience(audio.sfx_0037)
    # [BGM play=+10][SE se1 play=+37][BG stage image=+40]
    $ fade_fx("town_night", new_music="t9")
    $ show_sprites(("h 5", "s 3"))
    voice "ch6.3_s_015"
    s "Wouldn't you like to see other shops too?{#ch6_3_d007}"
    $ show_sprites(("h 5 happy", "s 3"))
    voice "ch6.3_h_020"
    h "Hm? Oh, yes, of course."
    $ show_sprites(("h 5 happy", "s 1 sad"))
    th "She says that, but she can't take her eyes off those rings. I guess even a princess is just a girl sometimes."
    $ show_sprites(("h 5 happy", "s 1"))
    voice "ch6.3_s_016"
    s "All right then."
    # → next scene 1168
    jump ch6_3_s1168

label ch6_3_s1168:
    # Source scene 1168 (src L1320-1360): buying the ring, CG, tail of the date.
    $ ps2_ambience(audio.sfx_0037)
    # [BGM play=+10][SE se1 play=+37][BG stage image=+40]
    $ fade_fx("town_night", new_music="t9")
    $ show_sprites(("h 5 sad", "s 3"))
    voice "ch6.3_s_017"
    s "Hey, mister, I'll take this ring. Is that enough?"
    voice "ch6.3_h_021"
    h "Sir Familiar?!"
    voice "ch6.3_merchant_003"
    merchant "Here you go! Much obliged!"
    $ show_sprites(("h 5 sad", "s 1 happy"))
    voice "ch6.3_s_018"
    s "Here you are, Your Majesty."
    # [BGM stop=1000][SPRITE hide][BG hide][WAIT waitAction skipped]
    stop music fadeout 1.0
    # [BGM play=+16 → t15][EVENT_CG event image=+263][TRANS crossfade]
    $ dissolve_fx("h_ring_2", type="cg", new_music="t15", hide=True)

    voice "ch6.3_h_022"
    h "Ah… thank you…"
    # [EVENT_CG event image=+262][WAIT waitLoad skipped]
    $ dissolve_fx("h_ring", type="cg")
    voice "ch6.3_h_023"
    h "Hee hee. How does it look?"
    voice "ch6.3_s_019"
    s "Yeah, it's really pretty for something from a street stall."
    # [EVENT_CG event image=+263]
    $ dissolve_fx("h_ring_2", type="cg")
    voice "ch6.3_h_024"
    h "Hee hee. Now that I'm wearing it, it almost looks like an engagement ring, doesn't it?"
    voice "ch6.3_s_020"
    s "Hm?{#ch6_3_d008}"
    voice "ch6.3_h_025"
    h "Oh, nothing. Hee hee."
    stop se1
    stop music fadeout 1.0
    # [COFFEE → $ pause(1.0), AGENTS.md §6; not ported literally]
    pause 1.0
    # 【デート進行】→ next scene 375 = chapter_08 core (chapter 7): хук на
    # script-ch7_1.rpy (label ch7), установлен при портировании части 3 главы 7.
    jump ch7
