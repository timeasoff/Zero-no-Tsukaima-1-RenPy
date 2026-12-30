# Глава 2, часть 6 (сцены 125–131 + свидание с Луизой 1034–1037):
# ночной разговор в комнате Луизы (CG155), выбор 126/127/128,
# возвращение Луизы и Сиесты, кабинет Османа (сцена 130), утро (131)
# и выбор свидания; первая ветка свидания — 1034–1037.
# Источник: ps2_source/chapters/chapter_03_黒髪の来訪者.txt
# Точные аргументы: ps2_source/events_full/chapter_03_黒髪の来訪者.txt
# Сцены 132–136 — редиректы движка (0 реплик), не портируются.
# Ветки свиданий остальных девушек — в script-ch2_7/8.rpy.

label ch2_6:
    # ==== SCENE 125 ====
    $ fade_fx("ha_sick_3", type="cg", new_music="t19")
    voice "ch2.6_s_001"
    s "Phew…{#ellip_012_b}"
    voice "ch2.6_ha_001"
    ha "Hiraga-kun… Louise-san still isn't back, is she?"
    voice "ch2.6_s_002"
    s "…No.{#ps2_03_2668}"
    voice "ch2.6_ha_002"
    ha "Worried?"
    voice "ch2.6_s_003"
    s "…Well, yeah."
    th "Where did those two go? Louise I'd expect, but for Siesta to be gone too…"
    th "Should I go look for them again? Maybe I should check outside this time…"
    stop music fadeout 1.0
    call open_door("left", "louise_room_night") from _call_open_door_9
    $ play_bgm("t28", fadein=1.0)
    $ show_sprites(("l 1 happy", "si 1 happy"))
    voice "ch2.6_l_001"
    l "We're back."
    voice "ch2.6_si_001"
    si "Sorry to keep you waiting, Saito-san. I'm back now."
    $ show_sprites(("s 1 angry",))
    voice "ch2.6_s_004"
    s "Louise! Siesta!"
    $ show_sprites(("l 1 sad", "s 1 angry"))
    voice "ch2.6_l_002"
    l "What? Why do you look so surprised…?"
    $ show_sprites(("l 1 sad", "s 1 sad"))
    voice "ch2.6_s_005"
    s "You… You took so long getting back, I was starting to worry!"
    voice "ch2.6_l_003"
    l "Worried…? All right, so I'm a little late. It's hardly the middle of the night."
    $ show_sprites(("l 1 sad", "s 1 angry"))
    voice "ch2.6_s_006"
    s "Have you forgotten what happened earlier today? Those guys could come back any time!"
    $ show_sprites(("si 1 sad", "s 1 angry"))
    voice "ch2.6_si_002"
    si "Please don't be so angry, Saito-san. I'm partly to blame for the delay."
    $ show_sprites(("si 1 sad", "s 3 sad"))
    voice "ch2.6_s_007"
    s "Siesta?"
    voice "ch2.6_si_003"
    si "Miss Vallière and I got to talking."
    voice "ch2.6_s_008"
    s "Talking? About what, exactly…"
    $ show_sprites(("si 4", "s 3 sad"))
    voice "ch2.6_si_004"
    si "Just girl talk. Naturally, that's a secret, Saito-san."
    $ show_sprites(("si 4", "s 1 shy"))
    voice "ch2.6_s_009"
    s "O-oh, is that so."
    th "An important talk, just between girls… Sounds kind of exciting."
    $ show_sprites(("l 3 sad", "s 1 shy"))
    voice "ch2.6_l_004"
    l "I owe Haruna an apology."
    $ show_sprites(("l 3 sad", "s 3 sad"))
    voice "ch2.6_s_010"
    s "Louise?"
    $ fade_fx("ha_sick_3", type="cg")
    voice "ch2.6_l_005"
    l "I suppose I was on edge because the room was suddenly so crowded. I'm sorry."
    voice "ch2.6_ha_003"
    ha "Oh… N-no, it's all right…"
    voice "ch2.6_l_006"
    l "Forget what I said earlier. Take it easy tomorrow, too."
    voice "ch2.6_ha_004"
    ha "Yes… Thank you very much."
    $ fade_fx("louise_room_night", sprites=("s 3 sad",))
    th "What's with Louise being so nice all of a sudden? It's kind of unsettling… Actually, it's downright scary."
    voice "ch2.6_s_011"
    s "Hey, Siesta."
    $ show_sprites(("si 1", "s 3 sad"))
    voice "ch2.6_si_005"
    si "Yes?{#ch2.6_si_005}"
    voice "ch2.6_s_012"
    s "So…"
    menu:
        "Did something happen to Louise?{#ch2.6_m125a}":
            # ==== SCENE 126 ====
            voice "ch2.6_s_013"
            s "Did something happen to Louise?"
            $ show_sprites(("si 1 sad", "s 3 sad"))
            voice "ch2.6_si_006"
            si "Something like what?"
            $ show_sprites(("si 1 sad", "s 3 happy"))
            voice "ch2.6_s_014"
            s "Well… I hope I'm wrong, but her suddenly being so nice just feels off somehow."
            $ show_sprites(("si 1", "s 3 happy"))
            voice "ch2.6_si_007"
            si "Is that so? Nothing in particular."
            $ update_sympathy(10, char_key="siesta")
            $ tndl(-30)
            $ show_sprites(("si 1", "s 3"))
            voice "ch2.6_s_015"
            s "I see. If you didn't notice anything, then maybe I imagined it."
            jump ch2_6_night
        "What were you talking about earlier?{#ch2.6_m125b}":
            # ==== SCENE 127 ====
            voice "ch2.6_s_016"
            s "What were you talking about earlier?"
            voice "ch2.6_si_008"
            si "I told you. It's a secret, so I can't say."
            $ show_sprites(("si 1", "s 3"))
            voice "ch2.6_s_017"
            s "Come on, can't you make an exception?"
            $ update_sympathy(-10, char_key="siesta")
            $ show_sprites(("si 1 angry", "s 3"))
            voice "ch2.6_si_009"
            si "It's rude to pry into a girl's secrets, you know."
            $ show_sprites(("si 1 angry", "s 3 sad"))
            voice "ch2.6_s_018"
            s "Ugh. When you put it that way, I'm sunk."
            $ show_sprites(("si 1", "s 3 sad"))
            voice "ch2.6_si_010"
            si "So, I can't tell you any more than that."
            voice "ch2.6_s_019"
            s "Hmm… I guess there's nothing I can do."
            jump ch2_6_night
        "Could you take the dishes back?":
            # ==== SCENE 128 ====
            $ show_sprites(("si 1", "s 1"))
            voice "ch2.6_s_020"
            s "Could you take the dishes back to the dining hall?"
            voice "ch2.6_si_011"
            si "Of course. I'll take it all back to the kitchen later."
            voice "ch2.6_s_021"
            s "Sorry for making extra work for you."
            voice "ch2.6_si_012"
            si "It's no trouble at all. By the way, was dinner good?"
            $ show_sprites(("si 1", "s 3 happy"))
            voice "ch2.6_s_022"
            s "Yeah, it was great. Thanks, Siesta."
            $ show_sprites(("si 1 happy", "s 3 happy"))
            voice "ch2.6_si_013"
            si "Hehe, you're welcome."
            jump ch2_6_night
label ch2_6_night:
    # ==== SCENE 129 ====
    $ show_sprites(("l 3 happy",))
    th "Come to think of it, Louise doesn't seem especially cheerful… She's just being awfully nice."
    th "If she's going to get along with Haruna, I couldn't ask for more, but…"
    th "I just hope nothing else strange happens."
    stop music fadeout 1.0
    jump ch2_6_cabinet
label ch2_6_cabinet:
    # ==== SCENE 130 ====
    $ fade_fx("yard_night", new_music="t31")
    voice "ch2.6_o_001"
    o "Well? Did you find any clues at the blast site?"
    $ fade_fx("osman_cabinet_night", duration=2.0)
    $ show_sprites(("o 1", "c 1"))
    voice "ch2.6_c_001"
    c "Yes. We recovered what appear to be remnants of the bomb at the scene."
    voice "ch2.6_o_002"
    o "Hmm."
    voice "ch2.6_c_002"
    c "A full analysis will take time, but a preliminary examination has already turned up a few things."
    $ show_sprites(("o 1 sad", "c 1"))
    voice "ch2.6_o_003"
    o "Such as?"
    voice "ch2.6_c_003"
    c "The mixture used in that bomb is different from any in common use."
    voice "ch2.6_c_004"
    c "The force of the explosion, the blast radius… Nothing matches. I'm all but certain it was a military bomb."
    voice "ch2.6_o_004"
    o "…Hmm. Are you certain?"
    $ show_sprites(("o 1 sad", "c 1 angry"))
    voice "ch2.6_c_005"
    c "Yes, I'm certain."
    $ show_sprites(("o 1 angry", "c 1 angry"))
    voice "ch2.6_o_005"
    o "You mean to say… that a country — or an army — is behind this incident?"
    $ show_sprites(("o 1 angry", "c 1 sad"))
    voice "ch2.6_c_006"
    c "No, I can't say that for certain yet…"
    $ show_sprites(("o 1 angry", "c 1"))
    voice "ch2.6_c_007"
    c "But if we work out how the bomb was made and compare it with what we know of other countries' methods, as well as our own…"
    $ show_sprites(("o 1", "c 1"))
    voice "ch2.6_o_006"
    o "…we can narrow down where the culprit comes from, or which organization they belong to."
    voice "ch2.6_c_008"
    c "Yes. It will take some time, but…"
    voice "ch2.6_o_007"
    o "Understood. I'm counting on you."
    voice "ch2.6_o_008"
    o "If we had the time, I'd have you dig into this at leisure — but that isn't possible."
    $ show_sprites(("o 1", "c 1 sad"))
    voice "ch2.6_c_009"
    c "But… what in the world is going on?"
    voice "ch2.6_c_010"
    c "First the war with Reconquista, now this… These are dangerous times indeed."
    $ show_sprites(("o 1 angry", "c 1 sad"))
    voice "ch2.6_o_009"
    o "It's not for us to speculate. Our first duty is to do everything we can to keep our students safe."
    $ show_sprites(("o 1 angry", "c 1 angry"))
    voice "ch2.6_c_011"
    c "R-right. I'll get on with the investigation at once."
    $ show_sprites(("o 1",))
    voice "ch2.6_o_010"
    o "I only hope this doesn't blow up any further… For now, all we can do is pray."
    stop music fadeout 1.0
    jump ch2_6_morning
label ch2_6_morning:
    # ==== SCENE 131 ====
    $ fade_fx("sky", type="cg")
    play sound sfx_0069
    $ play_bgm("t4", fadein=1.0)
    th "Ugh… Morning already?"
    th "I'm tired all the time lately…"
    th "Now what…? Maybe I could ask someone out."
    stop music fadeout 1.0

    # Дэре/тундэре-событие вместо даты — как date() в SCENE_0003.txt:2551-2585:
    # zero_tundele >= 211 → getDeleScene() (chapter_91, дэре), слот tndl_pick();
    # слот 0 дэре = кормёжка (sp_l1). Остальные дэре-слоты 1..5 и весь тундэре-
    # блок (chapter_90, <40) не портированы → при их выпадении дата идёт обычной
    # линией (fallthrough); порт extra-глав 90/91 — обязательный следующий шаг
    # (reports/translation_plan.md).
    # Тундэре-ветка (PS2 date(): zero_tundele < 40 → getTunScene()).
    if zero_tundele < 40:
        $ tndl_shown = tndl_call_extra(True, zero_tun_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch3
    if zero_tundele >= 211:
        $ tndl_shown = tndl_call_extra(False, zero_dele_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch3

    $ portrait_choice([
        {"char": "louise",   "text": "Go on a date with Louise",  "target": "date_louise_ch2_6"},
        {"char": "siesta",   "text": "Go on a date with Siesta",  "target": "date_siesta_ch2_7"},
        {"char": "tabitha",  "text": "Go on a date with Tabitha", "target": "date_tabitha_ch2_7"},
        {"char": "kirche",   "text": "Go on a date with Kirche",  "target": "date_kirche_ch2_8"},
        {"char": "haruna",   "text": "Go on a date with Haruna",  "target": "date_haruna_ch2_8"},
    ])

    $ fade_fx("black")
    stop music fadeout 1.0
    jump ch3

label date_louise_ch2_6:
    # ==== SCENE 1034 ====
    $ fade_fx("yard", new_music="t5", sprites=("s 3",))
    voice "ch2.6_s_023"
    s "Hey, Louise! Wait, are you getting ready to go out?"
    $ show_sprites(("l 6 happy", "s 3"))
    $ update_sympathy(20, char_key="louise")
    voice "ch2.6_l_007"
    l "Oh, Saito! Perfect timing. We're going to the farm!"
    $ show_sprites(("l 6 happy", "s 3 sad"))
    voice "ch2.6_s_024"
    s "Huh? Why a farm?"
    $ show_sprites(("l 6 angry", "s 3 sad"))
    voice "ch2.6_l_008"
    l "No questions! Come on, let's go!"
    $ show_sprites(("l 6 angry", "s 3 angry"))
    voice "ch2.6_s_025"
    s "Hey, wait! What's this all about all of a sudden?!"
    $ fade_fx("forest", sprites=("l 6 happy", "s 1"))
    voice "ch2.6_l_009"
    l "Look — the blue sky, the white clouds, this fresh morning air! It lifts your spirits!"
    voice "ch2.6_s_026"
    s "Yeah, you're right. It does feel great."
    $ show_sprites(("s 1 sad",))
    voice "ch2.6_s_027"
    s "Hang on… huh? Where did she go?"
    $ fade_fx("l_milk", type="cg")
    voice "ch2.6_l_010"
    l "Sorry to keep you waiting!"
    voice "ch2.6_s_028"
    s "Where were you? And what's that in your hand?"
    voice "ch2.6_l_011"
    l "Goodness, haven't you seen it before? It's milk."
    voice "ch2.6_s_029"
    s "Well, yeah, I can see that. I know what milk is."
    voice "ch2.6_l_012"
    l "Hee hee! The people at the farm just gave it to me. Fresh from the cow!"
    voice "ch2.6_s_030"
    s "Sounds good… Wait, since when do you like milk that much?"
    voice "ch2.6_l_013"
    l "This is a challenge."
    voice "ch2.6_s_031"
    s "A challenge? And what, pray tell, does my mistress have in mind?"
    voice "ch2.6_l_014"
    l "Relax, Saito, I'm not doing anything to you. Let's call it putting wisdom into practice! Testing a theory!"
    voice "ch2.6_s_032"
    s "Sorry, I have no idea what you're talking about."
    voice "ch2.6_l_015"
    l "They say milk makes you grow, right?"
    voice "ch2.6_s_033"
    s "Makes what grow?"
    voice "ch2.6_l_016"
    l "…All sorts of things!"
    voice "ch2.6_l_017"
    l "I'll admit, drinking plain cow's milk is hardly ladylike for a noblewoman like me."
    voice "ch2.6_l_018"
    l "But if I don't drink it now, I'll never get any bigger! I'm sure of it. I just know it!"
    voice "ch2.6_l_019"
    l "So why not put that old saying to the test?"
    voice "ch2.6_l_020"
    l "Heh heh heh… Once I drink this, I'll outgrow Kirche in no time…"
    voice "ch2.6_s_034"
    s "Well… Suit yourself, I guess…"
    menu:
        "What exactly is supposed to grow?{#ch2.6_m1034a}":
            # ==== SCENE 1035 ====
            $ fade_fx("forest", sprites=("l 6 happy", "s 1 angry"))
            voice "ch2.6_s_035"
            s "What exactly are you hoping will grow?"
            stop music fadeout 1.0
            pause(1.0)
            $ play_bgm("t29", fadein=1.0, restart=True)
            $ show_sprites(("l 6 shy", "s 1 angry"))
            voice "ch2.6_l_021"
            l "Wh-what…?"
            voice "ch2.6_l_022"
            l "Th-that doesn't matter!"
            $ show_sprites(("l 6 shy", "s 3 happy"))
            voice "ch2.6_s_036"
            s "Hmm? Aha, I get it."
            $ show_sprites(("l 6 shy", "s 1 happy"))
            voice "ch2.6_s_037"
            s "You want a bigger bust, right? One glass of milk isn't going to do the trick, you know."
            $ show_sprites(("l 6 angry", "s 1 happy"))
            voice "ch2.6_l_023"
            l "Shut up! It's none of your business!!"
            $ update_sympathy(-10, char_key="louise")
            # PS2 1035: SE 62, vibration, SE 61.
            play sound sfx_0062
            pause 0.1
            $ scene_fx("hit flash", sound="sfx_0061", duration=(0.3, 2), sprites=("l 6 angry", "s 3 sad"))
            voice "ch2.6_s_038"
            s "Oof! Ow! Aaargh!"
            voice "ch2.6_l_024"
            l "Hah, hah, hah…"
            jump date_louise_ch2_7
        "You don't have to try so hard.{#ch2.6_m1034b}":
            # ==== SCENE 1036 ====
            $ fade_fx("forest", sprites=("l 6 happy", "s 3 happy"))
            voice "ch2.6_s_039"
            s "You don't have to try so hard, you know."
            stop music fadeout 1.0
            pause(1.0)
            $ play_bgm("t29", fadein=1.0, restart=True)
            $ show_sprites(("l 6 angry", "s 3 happy"))
            voice "ch2.6_l_025"
            l "Huh? What's that supposed to mean, try so hard?!"
            $ show_sprites(("l 6 angry", "s 1"))
            voice "ch2.6_s_040"
            s "Calm down. Hear me out."
            voice "ch2.6_s_041"
            s "You don't have to force it. Why not give it time and let nature take its course?"
            voice "ch2.6_s_042"
            s "There's nothing wrong with trying. But you don't have to go to such lengths. You're fine just the way you are."
            $ show_sprites(("l 6 shy", "s 1"))
            voice "ch2.6_l_026"
            l "Huh…? Um, Saito…?"
            $ update_sympathy(10, char_key="louise")
            $ show_sprites(("l 6 shy", "s 3"))
            voice "ch2.6_s_043"
            s "What good would it do you if you made yourself sick in the process? Just take it easy, okay?"
            voice "ch2.6_l_027"
            l "Oh… Right. I wasn't going to overdo it…"
            voice "ch2.6_l_028"
            l "I mean, um, well… I just wanted to try it, that's all."
            voice "ch2.6_l_029"
            l "Besides, you… I mean, they say men like them bigger, don't they?"
            voice "ch2.6_s_044"
            s "Do they? I think that varies from person to person."
            voice "ch2.6_l_030"
            l "Eh? But I'm pretty sure you said you like them bigger…"
            $ show_sprites(("l 6 shy", "s 1 angry"))
            voice "ch2.6_s_045"
            s "Huh? I like them bigger?"
            $ show_sprites(("l 6 angry", "s 1 angry"))
            voice "ch2.6_l_031"
            l "N-nothing! Don't ask weird questions!"
            jump date_louise_ch2_7
        "Give me some too.{#ch2.6_m1034c}":
            # ==== SCENE 1037 ====
            $ fade_fx("forest", sprites=("l 6 happy", "s 1 angry"))
            voice "ch2.6_s_046"
            s "Give me some too."
            stop music fadeout 1.0
            pause(1.0)
            $ play_bgm("t29", fadein=1.0, restart=True)
            $ show_sprites(("l 6 angry", "s 1 angry"))
            voice "ch2.6_l_032"
            l "Huh?{#ch2.6_l_032}"
            $ show_sprites(("l 6 angry", "s 1 sad"))
            voice "ch2.6_s_047"
            s "I said I'd like some milk, too."
            $ show_sprites(("l 6 sad", "s 1 sad"))
            voice "ch2.6_l_033"
            l "Wh-why?"
            $ show_sprites(("l 6 sad", "s 3 happy"))
            voice "ch2.6_s_048"
            s "It just looks good, that's all. Fresh milk… What other reason would I have?"
            $ show_sprites(("l 6 angry", "s 3 happy"))
            voice "ch2.6_l_034"
            l "No."
            $ show_sprites(("l 6 angry", "s 3 angry"))
            voice "ch2.6_s_049"
            s "Why not!?"
            voice "ch2.6_l_035"
            l "I haven't got any to spare. I had to go and ask the folks at the farm for this, you know!"
            $ show_sprites(("l 6 angry", "s 3 sad"))
            voice "ch2.6_s_050"
            s "Aw, man… Oh well, can't be helped."
            jump date_louise_ch2_7
