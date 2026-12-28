# Глава 2, часть 8 (сцены 1047–1058): завершение ветки Табиты
# (1047–1048) и ветки свиданий с Кирхе (1049–1053) и Харуной
# (1054–1058). Общего входного лейбла ch2_8 нет:
#   ch2_8_tabitha_1047/1048 — jump из script-ch2_7.rpy,
#   date_kirche_ch2_8 / date_haruna_ch2_8 — из portrait_choice
#   (script-ch2_6.rpy).
# Источник: ps2_source/chapters/chapter_03_黒髪の来訪者.txt
# Точные аргументы: ps2_source/events_full/chapter_03_黒髪の来訪者.txt

label ch2_8_tabitha_1047:
    # ==== SCENE 1047 ====
    $ fade_fx("cafe_entrance", sprites=("t 1 sad", "s 1"))
    $ ps2_ambience(audio.sfx_0037)
    voice "ch2.8_s_001"
    s "Let's try a few shops besides the bookstore."
    voice "ch2.8_t_001"
    t "…I'm not interested in anything but the bookstore."
    $ update_sympathy(-15, char_key="tabitha")
    voice "ch2.8_s_002"
    s "I figured. But since we're here, why don't we do a little window-shopping?"
    $ show_sprites(("t 1", "s 1"))
    voice "ch2.8_t_002"
    t "…Win-dow… what?"
    $ show_sprites(("t 1", "s 3 sad"))
    voice "ch2.8_s_003"
    s "Huh? Er…"
    $ show_sprites(("t 1", "s 3"))
    voice "ch2.8_s_004"
    s "That's what we call it back home when you go around looking at things in shops without buying anything."
    voice "ch2.8_t_003"
    t "…I don't mind."
    voice "ch2.8_s_005"
    s "Alright, let's go look around."
    jump ch2_8_tabitha_1048

label ch2_8_tabitha_1048:
    # ==== SCENE 1048 ====
    $ fade_fx("town_evening", new_music="t8", sprites=("t 1", "s 1"))
    $ ps2_ambience(audio.sfx_0037)
    voice "ch2.8_s_006"
    s "So? Feeling better?"
    $ show_sprites(("t 1 happy", "s 1"))
    t "…{#ch2.8_th1048}"
    voice "ch2.8_s_007"
    s "I see. That's good."
    voice "ch2.8_s_008"
    s "So, what now? Want to look around a bit more?"
    $ show_sprites(("t 1", "s 1"))
    voice "ch2.8_t_004"
    t "…I've had enough for today. I'm going back."
    voice "ch2.8_s_009"
    s "I see… Well, listen…"
    $ show_sprites(("t 1", "s 3"))
    voice "ch2.8_s_010"
    s "It's a shame about the book, but don't mope too much about it."
    $ show_sprites(("t 1 happy", "s 3"))
    voice "ch2.8_t_005"
    t "…I know. And… today was fun."
    $ show_sprites(("t 1 happy", "s 1"))
    voice "ch2.8_s_011"
    s "Oh? I'm glad you had fun. Well, let's head back to the Academy."
    $ show_sprites(("t 1", "s 1"))
    voice "ch2.8_t_006"
    t "…Yeah."
    stop se1
    stop music fadeout 1.0
    pause(1.0)
    return

label date_kirche_ch2_8:
    # ==== SCENE 1049 ====
    $ fade_fx("hallway", new_music="t7", sprites=("s 1",), side="left")
    play sound sfx_0082
    voice "ch2.8_s_012"
    s "Kirche, you in?"
    call open_door("left", "room") from _call_open_door_10
    $ show_sprites(("k 2 angry",), side="right")
    voice "ch2.8_k_001"
    k "Yeees? What is it?"
    $ show_sprites(("k 2 angry", "s 3 sad"))
    voice "ch2.8_s_013"
    s "…You seem a little out of sorts. What's wrong?"
    voice "ch2.8_k_002"
    k "It's so hot! What's with this heat? There's not even a breeze…"
    voice "ch2.8_s_014"
    s "You can't take the heat? Aren't you supposed to be Kirche the Ardent?"
    $ show_sprites(("k 2 sad", "s 3 sad"))
    voice "ch2.8_k_003"
    k "I can't stand it. Ugh, isn't there somewhere we can cool off?"
    $ show_sprites(("k 2 sad", "s 1 sad"))
    voice "ch2.8_s_015"
    s "Hmm… Where could we go…?"
    $ show_sprites(("k 2 happy", "s 1 sad"))
    voice "ch2.8_k_004"
    k "…I know! I've made up my mind!"
    voice "ch2.8_s_016"
    s "Huh? So there is somewhere?"
    $ update_sympathy(20, char_key="kirche")
    voice "ch2.8_k_005"
    k "The lake's the perfect place to cool off. Darling, let's go to the lake!"
    $ show_sprites(("k 2 happy", "s 3 happy"))
    voice "ch2.8_s_017"
    s "Huh? There's a lake nearby?"
    voice "ch2.8_k_006"
    k "Yes, that's what we'll do! Now that it's settled, let's hurry. Come on, come on, come on!"
    $ show_sprites(("k 2 happy", "s 3 sad"))
    voice "ch2.8_s_018"
    s "Wait. What are we even going to do at the lake?"
    $ show_sprites(("k 2 shy", "s 3 sad"))
    voice "ch2.8_k_007"
    k "What do you mean? If you go to the lake, there's only one thing to do."
    voice "ch2.8_s_019"
    s "Such as…?"
    menu:
        "Fishing!{#ch2.8_m1049a}":
            jump ch2_8_kirche_1050
        "Let's swim!{#ch2.8_m1049b}":
            jump ch2_8_kirche_1051
        "A little romance under the trees!{#ch2.8_m1049c}":
            jump ch2_8_kirche_1052

label ch2_8_kirche_1050:
    # ==== SCENE 1050 ====
    $ fade_fx("room", sprites=("s 3 sad", "k 2 shy"))
    $ show_sprites(("k 2 shy", "s 1 happy"))
    voice "ch2.8_s_020"
    s "Fishing!"
    $ show_sprites(("k 2 angry", "s 1 happy"))
    voice "ch2.8_k_008"
    k "How did you get fishing out of that?!"
    $ update_sympathy(-10, char_key="kirche")
    $ show_sprites(("k 2 angry", "s 1 sad"))
    voice "ch2.8_s_021"
    s "Huh, I was wrong?"
    voice "ch2.8_k_009"
    k "You expect me to sit out in the blazing sun all day waiting for a fish to bite? Not a chance!"
    $ show_sprites(("k 2 angry", "s 3 happy"))
    voice "ch2.8_s_022"
    s "Oh, right. That would be hot."
    $ show_sprites(("k 2", "s 3 happy"))
    voice "ch2.8_k_010"
    k "Besides, Darling, neither of us even has any fishing gear."
    $ show_sprites(("k 2", "s 1"))
    voice "ch2.8_s_023"
    s "Ha, now that you mention it, you're right!"
    $ show_sprites(("k 2 happy", "s 1"))
    voice "ch2.8_k_011"
    k "What else would we do at the lake? Go swimming, of course!"
    voice "ch2.8_s_024"
    s "Oh, now that sounds fun."
    voice "ch2.8_k_012"
    k "Just checking, Darling… You can swim, can't you?"
    voice "ch2.8_s_025"
    s "I can swim about as well as the next person."
    voice "ch2.8_k_013"
    k "Good. It'd be no fun if you had to sit on the shore all by yourself, Darling."
    jump ch2_8_kirche_1053

label ch2_8_kirche_1051:
    # ==== SCENE 1051 ====
    $ fade_fx("room", sprites=("s 3 sad", "k 2 shy"))
    $ show_sprites(("k 2 shy", "s 3 happy"))
    voice "ch2.8_s_026"
    s "Let's swim!"
    $ show_sprites(("k 2 happy", "s 3 happy"))
    voice "ch2.8_k_014"
    k "Now you're talking! I knew you'd catch on."
    $ update_sympathy(10, char_key="kirche")
    $ show_sprites(("k 2 happy", "s 1 happy"))
    voice "ch2.8_s_027"
    s "Yep. When it's hot, nothing beats a swim in the sea or the pool."
    jump ch2_8_kirche_1053

label ch2_8_kirche_1052:
    # ==== SCENE 1052 ====
    $ fade_fx("room", sprites=("s 3 sad", "k 2 shy"))
    $ show_sprites(("k 2 shy", "s 3 shy"))
    voice "ch2.8_s_028"
    s "A little romance under the trees!"
    voice "ch2.8_k_015"
    k "Oh? That has its own appeal, actually."
    $ show_sprites(("k 2 shy", "s 1 shy"))
    voice "ch2.8_s_029"
    s "Wait, really?"
    th "Wait, is she serious…? Or is she just teasing me?"
    $ show_sprites(("k 2 happy", "s 1 shy"))
    voice "ch2.8_k_016"
    k "But since we're going all the way to the lake, we have to swim first!"
    $ show_sprites(("s 1 sad", "k 2 happy"))
    th "…Yeah, fair enough."
    jump ch2_8_kirche_1053

label ch2_8_kirche_1053:
    # ==== SCENE 1053 ====
    $ fade_fx("room", sprites=("k 2 happy", "s 3 sad"))
    voice "ch2.8_s_030"
    s "Okay, so we're going swimming in the lake. But don't we need to get ready first…?"
    voice "ch2.8_k_017"
    k "We don't need any of that. We're going as we are! Come on, let's go!"
    $ show_sprites(("k 2 happy", "s 3 angry"))
    voice "ch2.8_s_031"
    s "Whaaat?!"
    $ fade_fx("forest", sprites=("k 2", "s 3 sad"))
    voice "ch2.8_k_018"
    k "Come on, just a little further."
    voice "ch2.8_s_032"
    s "Sorry, I need a break. I'm worn out from walking."
    $ show_sprites(("k 2 sad", "s 3 sad"))
    voice "ch2.8_k_019"
    k "Oh, Darling, worn out already? I'm going on ahead."
    $ show_sprites(("s 3 sad",), side="left")
    voice "ch2.8_s_033"
    s "She really did leave me behind. She must've been dying to go for a swim."
    $ flash_fx("k_swim", type="cg", new_music="t13", restart_music=True)
    $ ps2_ambience("audio/sfx/sfx_0045.ogg")
    voice "ch2.8_k_020"
    k "Here I go!"
    play sound "audio/sfx/sfx_0074.ogg"
    voice "ch2.8_k_021"
    k "Come on, Darling! Hurry up and get here!"
    voice "ch2.8_s_034"
    s "H-how am I supposed to do that?! Kirche, you're not wearing a thing!"
    voice "ch2.8_k_022"
    k "Of course not. You don't swim in your clothes."
    voice "ch2.8_s_035"
    s "Y-yes, ma'am, that's true, but…"
    voice "ch2.8_k_023"
    k "Darling…"
    voice "ch2.8_s_036"
    s "Whoa! Wait! Don't come any closer like that!"
    voice "ch2.8_k_024"
    k "Huh? What's wrong? Why'd you suddenly squat down?"
    voice "ch2.8_s_037"
    s "Well, you see, a phenomenon particular to men has occurred."
    voice "ch2.8_k_025"
    k "Oh, is that it? Hee hee… You're so innocent, Darling. How cute!"
    voice "ch2.8_s_038"
    s "C-cute… you say?"
    voice "ch2.8_k_026"
    k "You're all red. I could just eat you up!"
    voice "ch2.8_s_039"
    s "Please don't eat me…"
    stop se1
    stop music fadeout 1.0
    pause(1.0)
    return

label date_haruna_ch2_8:
    # ==== SCENE 1054 ====
    $ fade_fx("louise_room", new_music="t10", sprites=("ha 1",), side="right")
    voice "ch2.8_ha_001"
    ha "Ah… Hiraga-kun.{#ellip_001_b}"
    $ update_sympathy(20, char_key="haruna")
    $ show_sprites(("ha 1", "s 1"))
    voice "ch2.8_s_040"
    s "Hey, Haruna… You were reading something, weren't you? What was it?"
    $ show_sprites(("ha 1 sad", "s 1"))
    voice "ch2.8_ha_002"
    ha "Um…"
    $ show_sprites(("ha 1 sad", "s 3"))
    voice "ch2.8_s_041"
    s "Wait, can I guess?"
    voice "ch2.8_ha_003"
    ha "H-huh…?"
    voice "ch2.8_s_042"
    s "So, my guess is…"
    menu:
        "A diary, of course.{#ch2.8_m1054a}":
            jump ch2_8_haruna_1055
        "A student handbook.{#ch2.8_m1054b}":
            jump ch2_8_haruna_1056
        "A letter from someone.{#ch2.8_m1054c}":
            jump ch2_8_haruna_1057

label ch2_8_haruna_1055:
    # ==== SCENE 1055 ====
    $ fade_fx("louise_room", sprites=("ha 1 sad", "s 3"))
    voice "ch2.8_s_043"
    s "I bet it's a diary."
    $ show_sprites(("ha 1 shy", "s 3"))
    voice "ch2.8_ha_004"
    ha "Nope, not that."
    $ show_sprites(("ha 1 sad", "s 3"))
    voice "ch2.8_ha_005"
    ha "I had my bag with me, too, but I lost it when I ran away."
    $ show_sprites(("ha 1 sad", "s 1 sad"))
    voice "ch2.8_s_044"
    s "I-I see…"
    voice "ch2.8_ha_006"
    ha "I've still got a few of my things, but this is what I treasure most now."
    voice "ch2.8_s_045"
    s "Is that a student handbook?"
    voice "ch2.8_ha_007"
    ha "Mm-hm."
    jump ch2_8_haruna_1058

label ch2_8_haruna_1056:
    # ==== SCENE 1056 ====
    $ fade_fx("louise_room", sprites=("ha 1 sad", "s 3"))
    voice "ch2.8_s_046"
    s "I bet it's your student handbook."
    $ show_sprites(("ha 4 happy", "s 3"))
    voice "ch2.8_ha_008"
    ha "You got it. I only managed to hang on to it because it was in my uniform pocket."
    $ update_sympathy(10, char_key="haruna")
    $ show_sprites(("ha 1 sad", "s 3"))
    voice "ch2.8_ha_009"
    ha "I had my bag with me, too, but I lost it when I ran away."
    $ show_sprites(("ha 1 sad", "s 1 sad"))
    voice "ch2.8_s_047"
    s "I-I see…"
    jump ch2_8_haruna_1058

label ch2_8_haruna_1057:
    # ==== SCENE 1057 ====
    $ fade_fx("louise_room", sprites=("ha 1 sad", "s 3"))
    voice "ch2.8_s_048"
    s "Did someone write you a letter?"
    $ show_sprites(("ha 4 shy", "s 3"))
    voice "ch2.8_ha_010"
    ha "W-what?! N-no, it's nothing like that!"
    voice "ch2.8_s_049"
    s "No? I was sure someone had sent you a love letter."
    $ show_sprites(("ha 4 angry", "s 3"))
    voice "ch2.8_ha_011"
    ha "I said no! Here, look. Recognize it?"
    $ update_sympathy(-10, char_key="haruna")
    $ show_sprites(("ha 4 angry", "s 3 sad"))
    voice "ch2.8_s_050"
    s "The student handbook? You were reading that? Even after coming here, you're still the model student."
    $ show_sprites(("ha 1", "s 3 sad"))
    voice "ch2.8_ha_012"
    ha "It's not really like that, though."
    voice "ch2.8_ha_013"
    ha "I had my bag with me, too, but I lost it when I ran away."
    $ show_sprites(("ha 1 sad", "s 3 sad"))
    voice "ch2.8_ha_014"
    ha "This is the only thing I have left… I think."
    voice "ch2.8_s_051"
    s "Haruna…"
    jump ch2_8_haruna_1058

label ch2_8_haruna_1058:
    # ==== SCENE 1058 ====
    $ fade_fx("louise_room", sprites=("ha 1 sad", "s 1 sad"))
    voice "ch2.8_ha_015"
    ha "I can talk to people here just fine, but I can't read a single word of their writing."
    voice "ch2.8_s_052"
    s "Same as me…"
    voice "ch2.8_ha_016"
    ha "I never used to read my student handbook. But now, if I don't read it, I start worrying that one day I'll forget Japanese…"
    voice "ch2.8_s_053"
    s "I see… Come to think of it, I never really read the handbook properly either."
    $ fade_fx("s_ha_book", type="cg", new_music="t16", restart_music=True)
    voice "ch2.8_s_054"
    s "Let's see… Anything interesting in here? Hmm… 'Avoid flashy clothing'?"
    voice "ch2.8_ha_017"
    ha "Hee hee. 'Go straight to school and straight home afterwards!'"
    voice "ch2.8_s_055"
    s "'Study hard and stick to a regular routine.' I didn't know that was in here!"
    voice "ch2.8_ha_018"
    ha "They even printed the school anthem and our fight song."
    voice "ch2.8_s_056"
    s "Ugh, I can't sing either of them at all."
    voice "ch2.8_ha_019"
    ha "Hee hee."
    voice "ch2.8_s_057"
    s "Hey, remember the vending machine at school? Didn't the button on the far right always say 'Sold out'?"
    voice "ch2.8_ha_020"
    ha "It was! It was!"
    voice "ch2.8_s_058"
    s "I wonder if the vending machine company will ever fix it."
    voice "ch2.8_ha_021"
    ha "Actually, if you press that button, you still get your juice. Did you know that?"
    voice "ch2.8_s_059"
    s "What?! I never knew that trick!"
    voice "ch2.8_ha_022"
    ha "Really! Hee hee, ahaha!"
    voice "ch2.8_s_060"
    s "Haha, ahaha!"
    th "Oh, she laughed. Maybe Haruna's happiest when we're reminiscing about Japan."
    stop music fadeout 1.0
    pause(1.0)
    return

