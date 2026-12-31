# Глава 2, часть 1 (сцены 68–75): утро, состояние Харуны, предупреждение о бомбисте

label ch2:
    $ duel_grant(0)
    $ tndl(None)
    call overlay_screen("overlay",  "Chapter Two: 'The Black-Haired Visitor'", isUseBlur=False, text_mode="black", delay=1.2, ps2_title=True) from _call_overlay_screen_7


    # звук птиц

    # ==== SCENE 68 ====
    $ fade_fx("sky", new_music="t4", type="cg")
    play sound sfx_0069

    voice "ch2_s_001"
    s "Mmm… Haaah…"

    $ fade_fx("louise_room")

    $ show_sprites("s 6 sad")
    voice "ch2_s_002"
    s "Morning, huh… It's been a while since I slept on straw. My whole body aches…"

    th "Can't be helped, I guess… We moved Siesta's bed into Louise's room, so now there are two beds. That's great, but…"

    th "Haruna isn't feeling well, so let's say she gets one bed to herself…"

    th "That leaves the other one for Louise and Siesta, right? I can't very well squeeze in there with them…"

    th "Well, I did move back to the straw on my own, but… it feels kind of lonely…"

    $ show_sprites(None)
    $ show_sprites("si 1 happy")
    voice "ch2_si_001"
    si "Ah— good morning, Saito-san."

    $ show_sprites(("si 1 happy", "s 6 happy"))
    voice "ch2_s_003"
    s "Good morning, Siesta. You're up early, as always."

    voice "ch2_si_002"
    si "I always have work in the mornings, so I'm up at this hour."

    voice "ch2_s_004"
    s "That's what I admire about you, Siesta."

    $ show_sprites(("si 1 shy", "s 6 happy"))
    voice "ch2_si_003"
    si "O-oh, you flatter me… I've still got so much to learn…"

    $ show_sprites(("si 1 shy", "s 5"))
    voice "ch2_s_005"
    s "Oh, by the way, is Louise still asleep? I'd better get everything ready before she wakes up…"

    $ show_sprites(("si 1", "s 5"))
    voice "ch2_si_004"
    si "Oh, Miss Vallière…"

    $ show_sprites(None)
    $ show_sprites("l 4 angry")
    voice "ch2_l_001"
    l "I'm already up."

    $ show_sprites(("l 4 angry", "s 5 angry"))
    voice "ch2_s_006"
    s "Wh-what?!"

    $ show_sprites(("l 4 angry", "s 5 angry"))
    voice "ch2_l_002"
    l "Well, really! Who do you think you are, snoring away while your master has to fend for herself?"

    voice "ch2_s_007"
    s "Aw, why'd you have to get up early today of all days? You're usually still asleep at this hour!"

    voice "ch2_l_003"
    l "Oh, sh-shut up! This is when I normally get up!"

    $ show_sprites(("l 4 angry", "s 6 sad"))
    th "Oh, really now…"

    $ show_sprites(("si 1", "s 6 sad"))
    voice "ch2_si_005"
    si "Miss Vallière was already up when I woke up."

    $ show_sprites(("si 1", "s 5 sad"))
    th "What?! That's practically the crack of dawn! What's gotten into her?"

    # ==== CHOISE (scene 68) ====
    menu:
        "Did you stay up all night?":
            # ==== SCENE 69 ====
            voice "ch2_s_008"
            s "You didn't stay up all night, did you?"

            $ show_sprites(("l 4 angry", "s 5 sad"))
            voice "ch2_l_004"
            l "O-of course not! I slept just fine!"

            $ show_sprites(("l 4 angry", "s 5 sad"))
            voice "ch2_s_009"
            s "Make sure you get enough sleep. If you doze off in class, I'll be embarrassed to call myself your familiar."

            $ show_sprites(("l 4 angry", "s 5 sad"))
            voice "ch2_l_005"
            l "I told you, I get plenty of sleep! Besides, you're the one who's always nodding off in class!"

            $ show_sprites(("si 4 sad", "s 5 sad"))
            voice "ch2_si_006"
            si "What? You sleep in class, Saito-san?"

            $ show_sprites(("si 4 sad", "s 6 sad"))
            voice "ch2_s_010"
            s "W-well, it's just… I can't read the writing here, so I can't really follow along…"

            $ show_sprites(("l 4", "s 6 sad"))
            voice "ch2_l_006"
            l "Hmph. You just don't try hard enough."

        "Were you up worrying about our guest?":
            # ==== SCENE 70 ====
            $ show_sprites(("si 1", "s 5 sad"))
            voice "ch2_s_011"
            s "Were you too worried about our guest to sleep?"

            $ show_sprites(("si 1 sad", "s 5 sad"))
            voice "ch2_si_007"
            si "Oh… Was it me? Did I disturb you?"

            $ show_sprites(None)
            $ show_sprites("l 4 shy")
            voice "ch2_l_007"
            l "N-no, of course not! It was just a little crowded in here, so I had trouble sleeping."

            $ update_sympathy(10, char_key="louise")
            $ tndl(30)

            $ show_sprites(("l 4 shy", "si 1 sad"))
            voice "ch2_si_008"
            si "Oh, well, as long as that was all…"

            voice "ch2_si_009"
            si "If I woke you up so early, I wouldn't know how to begin to apologize…"

            $ show_sprites(None)
            $ show_sprites("s 5")
            voice "ch2_s_012"
            s "Ah, it's fine, Siesta. Louise isn't that sensitive."

            $ show_sprites(("l 4 angry", "s 5"))
            voice "ch2_l_008"
            l "What's that supposed to mean?!"

            $ show_sprites(("l 4 angry", "s 6"))
            voice "ch2_s_013"
            s "Oh, no, I mean nothing ever fazes her! Right, Siesta?"

            $ show_sprites(("si 4", "s 6"))
            voice "ch2_si_010"
            si "Y-yes. Just as Saito-san says."

            $ show_sprites(("l 4", "s 6"))
            voice "ch2_l_009"
            l "Is that really true? Well, if that's the case, then it's fine."

        "Were you up keeping an eye on me?":
            # ==== SCENE 71 ====
            $ show_sprites(("si 1", "s 5 sad"))
            voice "ch2_s_014"
            s "Were you keeping an eye on me or something?"

            $ show_sprites(("l 4", "s 5 sad"))
            voice "ch2_l_010"
            l "Huh? Why?"

            $ show_sprites(("l 4", "s 5 sad"))
            voice "ch2_s_015"
            s "I thought you were worried about Siesta and Haruna, so you stayed up to keep an eye on me."

            $ show_sprites(("l 4 angry", "s 5 sad"))
            voice "ch2_l_011"
            l "Why should I have to watch my familiar's every move?! Wait a minute, Saito. Were you planning something?"

            $ update_sympathy(-10, char_key="louise")
            $ tndl(-30)

            $ show_sprites(("l 4 angry", "s 6 sad"))
            voice "ch2_s_016"
            s "No, certainly not… I would never dream of behaving so disgracefully. Heaven is my witness!"

            $ show_sprites(("l 4", "s 6 sad"))
            voice "ch2_l_012"
            l "Really? Well, if that's the case, then it's fine."

            $ show_sprites(("l 4", "s 6 sad"))
            voice "ch2_l_013"
            l "Because if you did try anything with either of them, I'd have to punish you accordingly."

    # ==== SCENE 72 ====
    $ show_sprites(("l 4", "s 5"))
    voice "ch2_s_017"
    s "Oh, by the way, how's Haruna?"

    $ show_sprites(("si 1", "s 5"))
    voice "ch2_si_011"
    si "She seems to still be sleeping."

    $ show_sprites(("l 4", "s 5"))
    voice "ch2_l_014"
    l "Well, well. Looks like we've got an even bigger sleepyhead than me!"

    $ show_sprites(("l 4", "s 6 sad"))
    voice "ch2_s_018"
    s "You know, that's hardly something to brag about."

    $ show_sprites(None)
    $ show_sprites("si 1")
    voice "ch2_si_012"
    si "Um, Haruna-san… Oh?"

    $ show_sprites(("si 1", "s 5"))
    voice "ch2_s_019"
    s "…What's wrong, Siesta?"

    $ show_sprites(None)
    $ dissolve_fx("ha_sick_5", stop_music=True, new_music="t27", type="cg")

    voice "ch2_si_013"
    si "Haruna-san looks pale. I think she's running a fever, too…"

    voice "ch2_ha_001"
    ha "…Hiraga-kun… Louise-san, Siesta-san… I'm sorry."

    voice "ch2_l_015"
    l "W-what are you apologizing for?! Hang in there!"

    voice "ch2_ha_002"
    ha "I feel so weak… I can barely move…"

    voice "ch2_s_020"
    s "Okay, save your strength. Sorry, Siesta, could you wake Montmorency for me?"

    voice "ch2_si_014"
    si "Yes, understood."

    $ fade_fx("louise_room", sprites=("m 3 sad", "s 5 sad"))
    voice "ch2_m_001"
    m "Honestly, dragging me out of bed at this hour! You're a handful, the lot of you. Though I suppose I did promise to help…"

    voice "ch2_s_021"
    s "Sorry, Montmorency. How's Haruna?!"

    $ show_sprites(("m 3", "s 5 sad"))
    voice "ch2_m_002"
    m "Hmm. I think she's running a fever because she's still getting used to her new surroundings."

    voice "ch2_m_003"
    m "She seemed better yesterday, so I thought the worst was over. She'd better stay in bed for a while."

    voice "ch2_ha_003"
    ha "I'm sorry for causing you trouble."

    voice "ch2_m_004"
    m "If you feel that way, then get better quickly."

    voice "ch2_ha_004"
    ha "Yes…"

    $ show_sprites(("m 3", "l 4 sad"))
    voice "ch2_l_016"
    l "Anyway, it's almost time for class."

    voice "ch2_m_005"
    m "Oh my. I need to hurry back to my room and get ready."

    $ show_sprites(("m 3", "s 6 sad"))
    voice "ch2_s_022"
    s "Since Louise got up early today, I thought we had plenty of time…"

    $ show_sprites(("l 4 angry", "s 6 sad"))
    voice "ch2_l_017"
    l "Stop that! Let's get to class already."

    $ show_sprites(("l 4 angry", "s 5 angry"))
    voice "ch2_s_023"
    s "Wha— Ow, ow! I said quit pulling! You haven't even changed yet!"

    $ show_sprites(("l 4 shy", "s 5 angry"))
    voice "ch2_l_018"
    l "Oh…! I'll change right now. Out!"

    $ show_sprites(("l 4 shy", "s 6 angry"))
    voice "ch2_s_024"
    s "Huh? Aren't I supposed to help you get dressed?"

    $ show_sprites(None)
    $ show_sprites("si 1 sad")
    voice "ch2_si_015"
    si "Saito-san…"

    $ show_sprites(None)
    $ dissolve_fx("ha_sick_3", type="cg")

    voice "ch2_ha_005"
    ha "Hiraga-kun…{#hiraga}"

    $ fade_fx("louise_room", sprites=("m 3 sad",))
    $ show_sprites("m 3 sad")
    voice "ch2_m_006"
    m "You're the worst…"

    $ show_sprites(None)
    $ show_sprites("s 6 sad")
    voice "ch2_s_025"
    s "Wha…? Wha…?"

    $ show_sprites(None)
    $ show_sprites(("l 4 angry", "si 1"))
    voice "ch2_l_019"
    l "Get out already! Siesta can help me get dressed."

    voice "ch2_si_016"
    si "Of course. Saito-san, would you mind waiting outside for a moment?"

    voice "ch2_l_020"
    l "Stop dawdling and get out!"

    $ show_sprites(None)
    $ show_sprites("s 6 sad")
    voice "ch2_s_026"
    s "All riiight…{#h}"

    call open_door("right", "hallway") from _call_open_door_5

    $ show_sprites("s 6 sad", anim="slide_right")
    th "Since when does Louise care what other people think? What's gotten into her today?"

    # ==== SCENE 73 ====
    $ fade_fx("classroom", new_music="t31", sprites=("l 1 angry", "s 3 angry"))
    voice "ch2_s_027"
    s "See? We're late anyway!"

    voice "ch2_l_021"
    l "Well, Saito, if you'd left the room when I told you to, we'd have been on time!"

    $ show_sprites(("l 1 angry", "s 3 angry"))
    voice "ch2_s_028"
    s "Oh, so now it's my fault?!"

    $ show_sprites(("l 1 angry", "c 1"))
    voice "ch2_c_001"
    c "Miss Vallière, what's all this fuss so early in the morning?"

    $ show_sprites(("l 1", "c 1"))
    voice "ch2_l_022"
    l "W-what?! Oh, no, it's nothing, Mr. Colbert."

    voice "ch2_c_002"
    c "Very well. Class is about to begin, so please save your conversation for later."

    voice "ch2_l_023"
    l "Yes."

    $ show_sprites("c 1")
    voice "ch2_c_003"
    c "Ahem. Before we begin, I have a word of warning for you all."

    voice "ch2_c_004"
    c "Some of you may already have heard about the bomber…"

    $ show_sprites("k 1")
    voice "ch2_k_001"
    k "Mr. Colbert, do you mean the one who's been setting off bombs in Tristania?"

    $ show_sprites("c 1")
    voice "ch2_c_005"
    c "That's right… It's about that bomber."

    voice "ch2_c_006"
    c "Over the past few months, the bomber has destroyed several buildings in Tristania. We still don't know who it is."

    voice "ch2_c_007"
    c "I doubt the Academy is in any danger, but we've been instructed to take extra care when visiting Tristania."

    $ show_sprites("c 1 sad")
    voice "ch2_c_008"
    c "Do not, under any circumstances, try to capture him yourselves or do anything reckless. Understood?"

    $ show_sprites("s 1 sad")
    voice "ch2_s_029"
    s "Wow, there are some dangerous people out there."

    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch2_l_024"
    l "Well, it's none of our business anyway."

    voice "ch2_s_030"
    s "Yeah, I guess so…"

    # ==== CHOISE (scene 73) ====
    menu:
        "Shall we go catch him too?":
            # ==== SCENE 74 ====
            $ show_sprites(("l 1", "s 1"))
            voice "ch2_s_031"
            s "Shall we go catch him too?"

            $ show_sprites(("l 3 sad", "s 1"))
            voice "ch2_l_025"
            l "Were you even listening? Mr. Colbert just told us not to do anything that reckless!"

            $ update_sympathy(-10, char_key="louise")
            $ tndl(-30)

            $ show_sprites(("l 3 sad", "s 3 sad"))
            voice "ch2_s_032"
            s "I know, but…"

            $ show_sprites(("l 1 angry", "s 3 sad"))
            voice "ch2_l_026"
            l "Then don't go suggesting things like that. Got it?"

            $ show_sprites(("l 1 angry", "s 3"))
            voice "ch2_s_033"
            s "Yes, ma'am…{#h2}"

            jump ch2_2

        "I'd like some breakfast.":
            # ==== SCENE 75 ====
            $ show_sprites(("l 1", "s 3 sad"))
            voice "ch2_s_034"
            s "You know what I'd really like? Breakfast."

            $ show_sprites(("l 1 angry", "s 3 sad"))
            voice "ch2_l_027"
            l "Huh?{#ssa}"
            $ tndl(30)

            voice "ch2_s_035"
            s "Well, what with one thing and another, I never got a chance to eat this morning. I'm starving!"

            $ show_sprites(("l 3 angry", "s 3 sad"))
            voice "ch2_l_028"
            l "Hold out until lunch."

            $ show_sprites(("l 3 angry", "s 1 sad"))
            voice "ch2_s_036"
            s "Aww, I'm losing a meal when I haven't even done anything wrong?"

            voice "ch2_s_037"
            s "If it's going to be like this, I should have asked Siesta to bring me something."

            $ show_sprites(("l 1 angry", "s 1 sad"))
            voice "ch2_l_029"
            l "Oh, for goodness' sake! One more word and you'll go without lunch, too!"

            $ show_sprites(("l 1 angry", "s 3 sad"))
            voice "ch2_s_038"
            s "All riiight, all right…{#h3}"

            jump ch2_2

    return
