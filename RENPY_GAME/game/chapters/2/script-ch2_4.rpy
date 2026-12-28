# Глава 2, часть 4 (сцены 99–114): побег бомбиста, поиск по академии,
# возвращение в комнату, ужин и ссора Луизы с Харуной.
# Источник: ps2_source/chapters/chapter_03_黒髪の来訪者.txt (scene 0099…0114)
# Точные аргументы: ps2_source/events_full/chapter_03_黒髪の来訪者.txt (SCENE 0099…0114)

# Посещённые локации (【移動】, сцена 100): убираются из карты после визита.
default ch2_4_visited = set()

label ch2_4:
    # ==== SCENE 99 ====
    # Взрыв: бомбист скрывается; белая вспышка, CG 100 (появление) → CG 101 (небо)
    $ flash_fx("ak_appear", type="cg", flash_timing=(1.0, 0.5, 1.0), stop_music=True)
    $ blow_fx(duration=1.1, sound="sfx_0063")
    $ flash_fx("ak_sky", type="cg", flash_timing=(1.0, 0.0, 1.0))
    pause(1.0)
    $ fade_fx("yard", duration=2.0, new_music="t26", sprites=("s 4 angry",))

    voice "ch2.4_s_001"
    s "Damn it! Did the bomber get away?! I don't see anyone…"

    voice "ch2.4_d_001"
    d "Looks like the bomber wasn't the only one, partner. Take a look around."

    voice "ch2.4_s_002"
    s "Huh… Wait! Those guys are gone too?!"

    $ show_sprites(("l 3 angry", "k 1 angry"))
    voice "ch2.4_k_001"
    k "Whaaat? When did they…!"

    voice "ch2.4_l_001"
    l "They used the explosion to slip away? Then the bomber really was in league with them?"

    $ show_sprites(("l 3 angry", "k 1 sad"))
    voice "ch2.4_k_002"
    k "Most likely. Two groups breaking into the Academy and just happening to run into each other? That's a bit too much of a coincidence."

    $ show_sprites("c 1 sad")
    voice "ch2.4_c_001"
    c "But what on earth was that explosion…?"

    $ show_sprites(("c 1 sad", "s 2 sad"))
    voice "ch2.4_s_003"
    s "Professor? What is it?"

    $ show_sprites(("c 1", "s 2 sad"))
    voice "ch2.4_c_002"
    c "Oh, nothing. I was just wondering about something… Anyway, I'll report the incident to the Academy. You'd best get back to class."

    $ show_sprites(("l 1", "s 2 sad"))
    voice "ch2.4_l_002"
    l "Understood, Professor Colbert."

    $ show_sprites(("k 4 sad", "s 2 sad"))
    voice "ch2.4_k_003"
    k "I feel like something's missing. I barely got to set anything on fire…"

    $ show_sprites(("k 4 sad", "s 4"))
    voice "ch2.4_s_004"
    s "Still got some steam to burn off, huh?"

    $ show_sprites(("k 4 happy", "s 4"))
    voice "ch2.4_k_004"
    k "Yes, exactly! You don't miss a thing, do you, Darling?"

    $ show_sprites(("l 3 angry", "s 4"))
    voice "ch2.4_l_003"
    l "…Why is that the only thing you ever notice?"

    $ show_sprites(("l 3 angry", "s 2"))
    voice "ch2.4_s_005"
    s "Hm? Did you say something?"

    $ show_sprites(("l 1 angry", "s 2"))
    voice "ch2.4_l_004"
    l "Nothing at all! Come on, let's head back already!"

    # ==== SCENE 100 ====
    $ fade_fx("yard_evening", new_music="t18")

    th "In the end, we didn't find a single clue about the intruders."
    th "The teachers have called a meeting. Apparently they're worried about how easily the intruders got into the Academy."
    th "So we still don't know what really happened. That's going to bug me."
    th "What really worries me is how determined those guys are to get their hands on Haruna… I doubt today's little setback will stop them."

    $ fade_fx("hallway_evening", sprites=("l 3 sad", "s 1 sad"))
    voice "ch2.4_l_005"
    l "Saito? What's wrong, going all quiet like that?"

    th "And if that bomber comes back, we'll be in real trouble."

    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch2.4_l_006"
    l "Saito, answer me! Is something bothering you?"

    $ show_sprites(("l 1", "s 1"))
    voice "ch2.4_s_006"
    s "Louise."

    voice "ch2.4_l_007"
    l "Wh-what?"

    voice "ch2.4_s_007"
    s "I'm going to patrol the Academy grounds."

    $ show_sprites(("l 3 angry", "s 1"))
    voice "ch2.4_l_008"
    l "What?! Wait, did you say you're going on patrol?!"

    $ fade_fx("hallway_down_evening", sprites=("s 1",))
    th "Okay, so I'm on patrol. Where do I start?"

    # Выбор локации (【移動】, сцена 100): карта-цикл. Контент локаций —
    # в script-ch2_4b.rpy (廊下/厨房) и script-ch2_4c.rpy (中庭/教室/ルイズの部屋),
    # сцены 1256–1280. После визита локация убирается из карты;
    # «Leave» → сцена 106 (ch2_4_room).
    window auto hide None
    stop se1
    $ dissolve_fx("black", duration=1.0, hide=True, stop_music=True)
    $ ch2_4_visited = set()
    jump ch2_4_map
    return

label ch2_4_map:
    if len(ch2_4_visited) >= 3:
        jump ch2_4_leave
    $ show_sprites(None)
    $ choices = []
    if "hallway" not in ch2_4_visited:
        $ choices.append({"char": "louise", "text": "Hallway", "target": "hallway_ch2_4"})
    if "kitchen" not in ch2_4_visited:
        $ choices.append({"char": "siesta", "text": "Kitchen", "target": "kitchen_ch2_4"})
    if "yard" not in ch2_4_visited:
        $ choices.append({"char": "kirche", "text": "Courtyard", "target": "yard_ch2_4"})
    if "classroom" not in ch2_4_visited:
        $ choices.append({"char": "tabitha", "text": "Classroom", "target": "classroom_ch2_4"})
    if "l_room" not in ch2_4_visited:
        $ choices.append({"char": "haruna", "text": "Louise's Room", "target": "l_room_ch2_4"})

    if ch2_4_visited:
        $ choices.append({"text": "Leave", "target": "ch2_4_leave", "jump": True})
    $ sprite_choice(choices, background="images/bg/hallway_down_evening.webp")
    jump ch2_4_map
    return

label ch2_4_leave:
    jump ch2_4_room

label ch2_4_room:
    # ==== SCENE 106 ====
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    $ fade_fx("yard_night", new_music="t19")

    voice "ch2.4_s_008"
    s "Yikes, look at the time! It's the middle of the night already."

    voice "ch2.4_d_002"
    d "Let's call it a night, partner. Doesn't look like they're hiding anywhere in the Academy."

    voice "ch2.4_s_009"
    s "Yeah. Well then, let's head back to the room."

    # дверь: Сайто возвращается в комнату (SE +57 → open_door, +56 → close_door)

    call open_door("left", "louise_room_night") from _call_open_door_8

    $ show_sprites("s 1")

    voice "ch2.4_s_010"
    s "I'm home."

    stop music fadeout 1.0
    pause(1.0)
    $ play_bgm("t3", fadein=1.0, restart=True)
    $ show_sprites("l 1")
    voice "ch2.4_l_009"
    l "So you're back."

    $ show_sprites("si 1 happy")
    voice "ch2.4_si_001"
    si "Thank you for going to all that trouble, Saito-san. You didn't run into any danger, did you?"

    $ show_sprites("ha 3")
    voice "ch2.4_ha_001"
    ha "Welcome back. How was the patrol?"

    th "Ah… I never knew it felt this good to come home to a welcome like that from the girls."

    $ show_sprites("s 1")
    voice "ch2.4_s_011"
    s "Well, I spent all afternoon checking the Academy grounds. Didn't see anything out of the ordinary."

    $ show_sprites(("l 1 sad", "s 1"))
    voice "ch2.4_l_010"
    l "Hmm…{#ch2.4_l_010}"

    $ show_sprites(("l 1 sad", "s 3 sad"))
    voice "ch2.4_s_012"
    s "Wow, you could at least pretend to be interested."

    voice "ch2.4_l_011"
    l "Well, everyone's safe, aren't they? That's all there is to it."

    voice "ch2.4_s_013"
    s "Well, if you put it that way, you're right."

    $ show_sprites(("l 1 sad", "d 1", "s 3 sad"))
    voice "ch2.4_d_003"
    d "Well, I'll be! Would it hurt to say one kind word to the guy for all his trouble?"

    $ show_sprites(("l 1", "s 3 sad"))
    voice "ch2.4_l_012"
    l "Yes, yes. Good work."

    voice "ch2.4_s_014"
    s "……{#ch2.4_s_014}"

    voice "ch2.4_l_013"
    l "……{#ch2.4_l_013}"

    $ show_sprites(("si 1", "s 3 sad"))
    voice "ch2.4_si_002"
    si "U-um, Miss Vallière seems tired, so…"

    th "I-is that so?"

    menu:
        "Did something happen, Louise?{#ch2.4_m106a}":
            # ==== SCENE 107 ====
            $ show_sprites(("si 1", "s 1 sad"))
            voice "ch2.4_s_015"
            s "Did something happen, Louise?{#ch2.4_s_015}"

            $ show_sprites(("l 1", "s 1 sad"))
            voice "ch2.4_l_014"
            l "Huh? What's this all of a sudden?"

            voice "ch2.4_s_016"
            s "Well, you seemed kind of absent-minded. I wondered if something was bothering you."

            $ show_sprites(("l 3 angry", "s 1 sad"))
            voice "ch2.4_l_015"
            l "N-nothing in particular."

            voice "ch2.4_s_017"
            s "Is that so? Hmm… then I guess it's fine."

            $ show_sprites(("l 1", "s 1 sad"))
            voice "ch2.4_l_016"
            l "…Really, it's nothing. There's no need to worry."

            $ update_sympathy(10, char_key="louise")
            $ tndl(30)

            $ show_sprites(("l 1", "s 1"))
            voice "ch2.4_s_018"
            s "Hmm. If you say so, I suppose it's fine, but don't push yourself too hard."

            voice "ch2.4_l_017"
            l "I'm not. …Honestly."

            jump ch2_4_dinner

        "Did something happen, Siesta?{#ch2.4_m106b}":
            # ==== SCENE 108 ====
            $ show_sprites(("si 1", "s 1 sad"))
            voice "ch2.4_s_019"
            s "Did something happen, Siesta?{#ch2.4_s_019}"

            $ show_sprites(("si 1 sad", "s 1 sad"))
            voice "ch2.4_si_003"
            si "Huh, me…?"

            voice "ch2.4_s_020"
            s "Well, asking Louise directly seemed a little scary…"

            $ update_sympathy(-10, char_key="siesta")

            $ show_sprites(("si 4 sad", "s 1 sad"))
            voice "ch2.4_si_004"
            si "……{#ch2.4_si_004}"

            jump ch2_4_dinner

        "How are you feeling, Haruna?{#ch2.4_m106c}":
            # ==== SCENE 109 ====
            $ show_sprites(("si 1", "s 1"))
            voice "ch2.4_s_021"
            s "How are you feeling, Haruna?{#ch2.4_s_021}"

            $ fade_fx("ha_sick_3", type="cg")
            voice "ch2.4_ha_002"
            ha "Oh, I think I'm feeling a lot better than I did this morning."

            $ update_sympathy(10, char_key="haruna")

            voice "ch2.4_s_022"
            s "That's a relief."

            voice "ch2.4_l_018"
            l "…Hmph.{#ch2.4_l_018}"

            $ update_sympathy(-10, char_key="louise")
            $ tndl(-30)

            voice "ch2.4_ha_003"
            ha "I still feel a little weak… But I think I'll be all right now."

            voice "ch2.4_s_023"
            s "You'd better not overdo it. Rest properly until you're fully recovered."

            $ dissolve_fx("ha_sick_2", type="cg")
            voice "ch2.4_ha_004"
            ha "Thank you, Hiraga-kun.{#ch2.4_ha_004}"

            $ fade_fx("louise_room_night", sprites=("s 1", "si 1 sad"))
            jump ch2_4_dinner

label ch2_4_dinner:
    # ==== SCENE 110 ====
    $ show_sprites(("si 1 sad", "s 1"))
    voice "ch2.4_s_024"
    s "Oh, right. Siesta, is there anything to eat?"

    voice "ch2.4_si_005"
    si "Oh! You haven't had dinner yet?"

    voice "ch2.4_s_025"
    s "No, I missed dinner while I was out on patrol. I'd be grateful for anything you've got."

    $ show_sprites(("si 1", "s 1"))
    voice "ch2.4_si_006"
    si "If only you'd told me, I'd have had something ready for you. I'll get you something now."

    $ show_sprites(("si 1", "s 3"))
    voice "ch2.4_s_026"
    s "I feel kind of bad about this."

    $ show_sprites(("si 1 happy", "s 3"))
    voice "ch2.4_si_007"
    si "It's no trouble at all. I'll just pop down to the kitchen and fetch your dinner."

    $ show_sprites("s 1")
    voice "ch2.4_s_027"
    s "By the way, Haruna, have you had dinner?"

    $ fade_fx("ha_sick_3", type="cg")
    voice "ch2.4_ha_005"
    ha "Well… not yet. I wasn't hungry. But maybe I could eat if you'd join me, Hiraga-kun."

    $ fade_fx("louise_room_night", sprites=("l 3 angry", "s 1"))
    voice "ch2.4_l_019"
    l "Wha—?! What's that supposed to mean?"

    $ show_sprites(("l 1 angry", "s 1"))
    voice "ch2.4_l_020"
    l "You're really spoiling her. Surely she can eat on her own?"

    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch2.4_s_028"
    s "Easy, Louise. You know how lonely it gets, eating all by yourself when you're sick in bed."

    voice "ch2.4_s_029"
    s "She needs cheering up as much as she needs to get well. And I'm hungry too, so what's so strange about us eating together?"

    voice "ch2.4_l_021"
    l "It is strange!"

    $ show_sprites(("l 1 angry", "s 1 angry"))
    voice "ch2.4_s_030"
    s "What's strange about it?!"

    voice "ch2.4_l_022"
    l "Since when are you so thoughtful?"

    voice "ch2.4_l_023"
    l "And suddenly you're falling over yourself to be nice to her. How is that not strange?"

    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch2.4_s_031"
    s "Look, Haruna's from my world, and she's sick. What's wrong with being nice to her?"

    $ show_sprites(("l 3 sad", "s 1 sad"))
    voice "ch2.4_l_024"
    l "That's…"

    play sound sfx_0057
    $ ps2_wait_se0()
    $ show_sprites("si 1")
    voice "ch2.4_si_008"
    si "Dinner's here! I'm afraid the soup's gone a little cold…"

    $ show_sprites(("si 1", "s 1 happy"))
    voice "ch2.4_s_032"
    s "Ah, Siesta, thank you."

    $ show_sprites(("l 1", "s 1 happy"))
    voice "ch2.4_l_025"
    l "…Hmph.{#ch2.4_l_025}"

    $ fade_fx("ha_sick_3", type="cg")
    voice "ch2.4_ha_006"
    ha "Sorry for the trouble, Siesta-san."

    voice "ch2.4_si_009"
    si "Oh, don't worry. I'm used to making meals for Saito-san."

    voice "ch2.4_ha_007"
    ha "Oh my, is that so?"

    voice "ch2.4_si_010"
    si "Yes, that's right."

    th "…Everyone's being so polite. Why does it feel so tense in here?"

    voice "ch2.4_ha_008"
    ha "Well then, thanks for the food."

    voice "ch2.4_s_033"
    s "Hey, don't strain yourself trying to get up."

    voice "ch2.4_ha_009"
    ha "It's okay. I can manage this much."

    voice "ch2.4_s_034"
    s "Still… Here, why don't I feed you? Say ahh."

    $ dissolve_fx("ha_sick_2", type="cg", stop_music=True)
    voice "ch2.4_ha_010"
    ha "Eh…"

    voice "ch2.4_si_011"
    si "…!?{#ellip_018_a}"

    $ fade_fx("louise_room_night", new_music="t29", sprites=("l 3 angry",))
    voice "ch2.4_l_026"
    l "W-wait a minute! Saito, what do you think you're doing?!"

    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch2.4_s_035"
    s "What does it look like? We're having dinner."

    voice "ch2.4_l_027"
    l "That's not what I mean! What's all this 'say ahh' business?!"

    voice "ch2.4_s_036"
    s "Huh? What's so weird about that?"

    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch2.4_l_028"
    l "It's weird, okay?!"

    $ fade_fx("ha_sick_2", type="cg")
    voice "ch2.4_ha_011"
    ha "Hiraga-kun, you're so kind…"

    $ fade_fx("louise_room_night", sprites=("l 3 angry", "s 1 sad"))
    voice "ch2.4_l_029"
    l "Why are you fussing over her like that?! You've never once treated me that way!"

    $ show_sprites(("l 3 angry", "s 1 sad"))
    voice "ch2.4_s_037"
    s "But you're always perfectly fine, aren't you?"

    $ show_sprites("si 4 sad")
    voice "ch2.4_si_012"
    si "Um, I don't think that's really the issue…"

    $ show_sprites("s 1 sad")
    voice "ch2.4_s_038"
    s "Um, Louise?"

    menu:
        "Do you want dinner too?{#ch2.4_m110a}":
            # ==== SCENE 111 ====
            $ show_sprites("s 1")
            voice "ch2.4_s_039"
            s "Do you want dinner too?{#ch2.4_s_039}"

            $ show_sprites(("l 3 angry", "s 1"))
            voice "ch2.4_l_030"
            l "What?! How did you get that idea?!"

            $ show_sprites(("l 3 angry", "s 3 sad"))
            voice "ch2.4_s_040"
            s "Well, you've been in a bad mood all evening. I thought you'd already eaten, but maybe you're just cranky because you're hungry."

            voice "ch2.4_l_031"
            l "I had dinner ages ago!"

            voice "ch2.4_s_041"
            s "You did? And you're still this cranky… Don't tell me you're on a diet?"

            $ show_sprites(("l 1 sad", "s 3 sad"))
            voice "ch2.4_l_032"
            l "Hah? A diet?"

            voice "ch2.4_s_042"
            s "You should stop."

            voice "ch2.4_s_043"
            s "Making yourself skip meals won't do you any good. You'll just ruin your health and put yourself in a foul mood."

            $ show_sprites(("l 1 angry", "s 3 sad"))
            voice "ch2.4_l_033"
            l "Nooo! I'm not on a diet!"

            $ show_sprites(("l 1 angry", "s 3"))
            voice "ch2.4_s_044"
            s "Good. You look great just the way you are. It'd be awful to go through all that trouble only to gain the weight right back."

            $ show_sprites(("l 1 sad", "s 3"))
            voice "ch2.4_l_034"
            l "Um… Could you please tell me what on earth you're talking about?!"

            jump ch2_4_after

        "Do you want me to feed you too?{#ch2.4_m110b}":
            # ==== SCENE 112 ====
            $ show_sprites("s 3 happy")
            voice "ch2.4_s_045"
            s "Do you want me to feed you too?{#ch2.4_s_045}"

            $ show_sprites(("l 1 shy", "s 3 happy"))
            voice "ch2.4_l_035"
            l "What?! H-how did you get that idea?!"

            $ update_sympathy(10, char_key="louise")
            $ tndl(30)

            $ show_sprites(("l 1 shy", "s 1"))
            voice "ch2.4_s_046"
            s "Oh, that's not it? You seemed pretty hung up on that part."

            $ show_sprites(("l 3 shy", "s 1"))
            voice "ch2.4_l_036"
            l "That's a completely different matter! Why on earth would I want you to feed me?!"

            voice "ch2.4_s_047"
            s "Yeah, you're right. I think so too."

            $ show_sprites(("l 1", "s 1"))
            voice "ch2.4_l_037"
            l "…Good. I'm glad we understand each other."

            jump ch2_4_after

        "Do you want to be laid up in bed too?{#ch2.4_m110c}":
            # ==== SCENE 113 ====
            $ show_sprites("s 3 sad")
            voice "ch2.4_s_048"
            s "Do you want to be laid up in bed too?{#ch2.4_s_048}"

            $ show_sprites(("l 1 angry", "s 3 sad"))
            voice "ch2.4_l_038"
            l "What?! How did you get that idea?!{#ch2.4_l_038}"

            $ update_sympathy(-10, char_key="louise")
            $ tndl(-30)

            voice "ch2.4_s_049"
            s "Well, you've been irritated this whole time. I thought maybe you wanted to stay in bed too, that's all."

            $ show_sprites(("l 1 sad", "s 3 sad"))
            voice "ch2.4_l_039"
            l "…It's true that talking with you gives me a headache. But I'm not going to fake being sick just to stay in bed."

            $ fade_fx("ha_sick_3", type="cg")
            voice "ch2.4_ha_012"
            ha "…Oh, is that so?"

            $ fade_fx("louise_room_night", sprites=("l 1 sad", "s 1"))
            voice "ch2.4_l_040"
            l "That's right. I wouldn't, anyway."

            jump ch2_4_after

label ch2_4_after:
    # ==== SCENE 114 ====
    $ show_sprites(("l 1", "s 3"))
    voice "ch2.4_s_050"
    s "Look, there's nothing going on. Haruna's sick. Of course I'm going to look after her."

    $ show_sprites(("l 1 angry", "s 3"))
    voice "ch2.4_l_041"
    l "So if she's sick, you'll do anything for her?"

    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch2.4_s_051"
    s "I wouldn't go that far. But why does it make you so mad when I take care of someone who's sick?"

    $ show_sprites(("l 3 sad", "s 3 sad"))
    voice "ch2.4_l_042"
    l "…B-because!"

    $ fade_fx("ha_sick_3", type="cg")
    voice "ch2.4_ha_013"
    ha "Please, that's enough."

    voice "ch2.4_l_043"
    l "!!{#ch2.4_l_043}"

    voice "ch2.4_s_052"
    s "Haruna…"

    voice "ch2.4_ha_014"
    ha "Hiraga-kun isn't yours to order around, Louise-san. You should know that better than anyone."

    $ fade_fx("louise_room_night", sprites=("l 3 angry",))
    voice "ch2.4_l_044"
    l "Wh-who are you to tell me that?!"

    voice "ch2.4_l_045"
    l "And another thing! All I ever hear is how sick you are! Does that make you so special?! I've had it with Saito!"

    voice "ch2.4_s_053"
    s "Ah, hey, Louise!"

    $ show_sprites(("l 1 angry",))
    voice "ch2.4_l_046"
    l "Stupid dog! Stupid familiar! Stupid Saito!"

    $ show_sprites(("l 1 angry",))
    voice "ch2.4_l_047"
    l "I've had it with you!"

    # Луиза убегает: дверь (SE +57 → open_door, +58 → close_door) + тряска
    play sound sfx_0057
    $ ps2_wait_se0()
    $ show_sprites(None)
    play sound sfx_0058
    $ shake_fx(duration=0.4)
    $ ps2_wait_se0()

    $ fade_fx("black", stop_music=True)
    jump ch2_5
