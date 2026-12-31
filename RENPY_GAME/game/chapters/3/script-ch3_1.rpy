# Глава 3, часть 1 (сцены 137–146): утро в комнате Луизы — спор о четвёртом,
# коридор — разговор с Гишем. Титульная карточка: K=8.

label ch3:
    $ duel_grant(0)
    $ tndl(None)
    call overlay_screen("overlay",  "Chapter Three: 'A Woman's Battle'", isUseBlur=False, text_mode="black", delay=1.2, ps2_title=True) from _call_overlay_screen_8


    # звук птиц

    # ==== SCENE 137 ====
    $ fade_fx("sky", type="cg", new_music="t4")
    play sound sfx_0069

    voice "ch3_ha_001"
    ha "Nn— mmm… Ahh, it's so bright."

    $ fade_fx("louise_room")

    $ show_sprites("ha 3")
    voice "ch3_ha_002"
    ha "Ah… Another morning already…"

    $ show_sprites("ha 3 sad")
    voice "ch3_ha_003"
    ha "The morning light's just the same as it was back in Japan…"

    voice "ch3_ha_004"
    ha "I wonder when I'll ever get used to living in this world…"

    $ show_sprites("ha 3 shy")
    voice "ch3_ha_005"
    ha "But that's okay. I've got Hiraga-kun by my side now…!?"

    $ show_sprites("ha 3 angry")
    voice "ch3_ha_006"
    ha "Eh…?"

    # BGM stop + CG «все в кровати» + новый трек
    $ show_sprites(None)
    $ dissolve_fx("l_si_sleep", stop_music=True, new_music="t29", type="cg")

    voice "ch3_ha_007"
    ha "Why is Hiraga-kun sleeping between Louise-san and Siesta-san!? Wasn't he sleeping on the floor?"

    voice "ch3_ha_008"
    ha "Wake up, wake up! Hiraga-kun, wake up!"

    # тряска слоёв (vibrate=7), затем сброс состояний
    $ shake_fx(duration=0.8)

    $ fade_fx("louise_room")

    $ show_sprites("s 5 angry")
    voice "ch3_s_001"
    s "Wha— whoa—!? What's going on!?"

    $ show_sprites(("l 4 sad", "s 5 angry"))
    voice "ch3_l_001"
    l "Oh, what is it now? What's all that noise…?"

    $ show_sprites(("l 4 sad", "si 6 sad"))
    voice "ch3_si_001"
    si "…Ah, good morning."

    $ show_sprites(None)
    $ show_sprites("ha 3 angry")
    voice "ch3_ha_009"
    ha "Ah— you two! Why are you sleeping next to Hiraga-kun!?"

    $ show_sprites(("l 4", "ha 3 angry"))
    voice "ch3_l_002"
    l "Why? It's obvious, isn't it? Saito is my familiar, so of course we'd sleep together."

    th "What's Louise talking about? She's the one who dragged me into bed last night…"

    th "And Louise and Siesta both insisted on sleeping with their heads on my arms…"

    th "Now my arms are killing me…"

    voice "ch3_ha_010"
    ha "Th-then why is Siesta-san here!?"

    $ show_sprites(("si 6 angry", "ha 3 angry"))
    voice "ch3_si_002"
    si "I was going to share Miss Vallière's bed all along, so I don't see the problem."

    $ show_sprites("ha 3 angry", side="right")
    voice "ch3_ha_011"
    ha "Even on a bed that big, three's a crowd. It bothered you too, didn't it, Hiraga-kun?"

    $ show_sprites(("ha 3 angry", "s 5"))
    voice "ch3_s_002"
    s "Huh? I'm…"

    # ==== CHOISE (scene 137) ====
    menu:
        "It didn't bother me.{#ch3_m137a}":
            # ==== SCENE 138 ====
            voice "ch3_s_003"
            s "It didn't bother me at all."

            $ show_sprites(("ha 3 angry", "s 6 happy"))
            voice "ch3_s_004"
            s "Even with three of us, I'm just happy I get to sleep in a bed."

            $ show_sprites(None)
            $ show_sprites("si 6 sad")
            voice "ch3_si_003"
            si "Saito-san…"

            $ show_sprites(("l 4 sad", "si 6 sad"))
            voice "ch3_l_003"
            l "Saito…{#dupmerge_0010}"

            $ show_sprites(None)
            $ show_sprites("ha 3 sad", side="left")
            voice "ch3_ha_012"
            ha "Hiraga-kun…{#ch3_ha_012}"

            th "Huh? Why's everyone looking at me with such pity…?"

            jump ch3_141

        "Come to think of it, it might be a bit cramped.{#ch3_m137b}":
            # ==== SCENE 139 ====
            # фон/музыка/спрайты уже в этом состоянии (ветка = no-op)
            voice "ch3_s_005"
            s "Come to think of it, it was a little cramped, I guess."

            voice "ch3_ha_013"
            ha "I knew it bothered you!"

            $ show_sprites(("ha 3 angry", "s 6 sad"))
            voice "ch3_s_006"
            s "But it's not my bed, so I'm in no position to complain about how much room I've got."

            $ show_sprites(("ha 3 angry", "s 6 happy"))
            voice "ch3_s_007"
            s "Well, I used to sleep on straw, so I can sleep anywhere now, I guess. Ahahaha…"

            $ show_sprites(("ha 3 sad", "s 6 happy"))
            voice "ch3_ha_014"
            ha "O-oh, I see…"

            jump ch3_141

        "How about the four of us sleep together?{#ch3_m137c}":
            # ==== SCENE 140 ====
            # фон/музыка/спрайты уже в этом состоянии (ветка = no-op)
            $ show_sprites(("ha 3 angry", "s 6"))
            voice "ch3_s_008"
            s "How about all four of us try sleeping together?"

            $ show_sprites(("l 4", "s 6"))
            voice "ch3_l_004"
            l "Huh?{#ch3_l_004}"
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-30)

            $ show_sprites(("l 4", "si 6 sad"))
            voice "ch3_si_004"
            si "Miss Vallière! Saito-san, Saito-san!!"
            $ update_sympathy(-10, char_key="siesta")

            $ show_sprites(None)
            $ show_sprites("s 5 sad", side="right")
            voice "ch3_s_009"
            s "No, wait a second! Even with the three of us, there was plenty of room left, right?"

            $ show_sprites("s 6 sad", side="right")
            voice "ch3_s_010"
            s "So I figured maybe we could squeeze in a fourth…"

            $ show_sprites(("ha 3 angry", "s 6 sad"))
            voice "ch3_ha_015"
            ha "Hiraga-kun, you're the worst!"
            $ update_sympathy(-10, char_key="haruna")

            $ show_sprites(("ha 3 angry", "s 5 sad"))
            voice "ch3_s_011"
            s "Wh-what!? …Eh?"

            jump ch3_141

label ch3_141:
    # ==== SCENE 141 ====
    # линии 200–205: мимолётный спрайт Харуны поглощён очисткой состояния
    $ show_sprites(None)
    $ show_sprites("l 4")

    voice "ch3_l_005"
    l "See? That's what I said, didn't I? When I say it's fine, it's fine."

    $ show_sprites(("l 4", "si 6"))
    voice "ch3_si_005"
    si "Exactly, Haruna-san. We're staying in Miss Vallière's room as her guests."

    voice "ch3_si_006"
    si "We can't afford to be too picky, can we?"

    $ show_sprites(None)
    $ show_sprites("s 6 sad", side="right")
    voice "ch3_s_012"
    s "You call that being picky?"

    $ show_sprites(("si 6 angry", "s 6 sad"))
    voice "ch3_si_007"
    si "I most certainly do!"

    $ show_sprites(None)
    $ show_sprites("l 4", side="left")
    voice "ch3_l_006"
    l "Anyway, Haruna!"

    $ show_sprites(("l 4", "ha 3"))
    voice "ch3_ha_016"
    ha "Y-yes."

    voice "ch3_l_007"
    l "You're sick, aren't you?"

    voice "ch3_ha_017"
    ha "Yes, I am, but…"

    voice "ch3_l_008"
    l "Then shouldn't you be in bed?"

    $ show_sprites(("si 6", "ha 3"))
    voice "ch3_si_008"
    si "That's right, Haruna-san. Even a minor illness can linger if you don't get enough rest."

    $ show_sprites(("si 6", "ha 3 sad"))
    voice "ch3_ha_018"
    ha "Nn… R-right… I'll be good and stay put."

    $ show_sprites("si 6", side="right")
    $ show_sprites(("si 6", "l 4 happy"))
    voice "ch3_l_009"
    l "Go on, don't be shy. Back to bed with you!"

    $ show_sprites(("si 6 happy", "l 4 happy"))
    voice "ch3_si_009"
    si "That's right. You really should lie down, or you'll only make yourself worse."

    th "…How come they're both smiling and I still get the chills?"

    $ show_sprites(("si 6 happy", "d 1 sad", "l 4 happy"))
    voice "ch3_d_001"
    d "Man, women sure are scary…"

    $ show_sprites(("si 6 happy", "d 1 sad", "l 4"))
    voice "ch3_l_010"
    l "What was that?"

    voice "ch3_d_002"
    d "N-no, no… It's nothing at all…"

    $ show_sprites(None)

    # ==== SCENE 142 ====
    play sound sfx_0056
    $ fade_fx("hallway", new_music="t18")

    $ show_sprites("s 1", side="right")
    th "Ever since Siesta and Haruna started staying in Louise's room, I've had to wait outside every day while they change."

    $ show_sprites("s 3 sad", side="right")
    th "And to think I used to help Louise get dressed… What does that make me?"

    voice "ch3_g_001"
    g "Well, hello. What are you doing out here?"

    $ show_sprites("s 1 sad", side="right")
    voice "ch3_s_013"
    s "Hm? …Oh, it's you, Guiche."

    $ show_sprites(("g 1", "s 1 sad"))
    voice "ch3_g_002"
    g "‘Oh, it's you’? Well, that's a fine way to greet a friend."

    $ show_sprites(("g 1 happy", "s 1 sad"))
    voice "ch3_g_003"
    g "…Never mind. A noble does not lose his temper so easily. Be grateful for my magnanimity."

    $ show_sprites(("g 1 happy", "s 1"))
    voice "ch3_s_014"
    s "Yeah, yeah, thanks, thanks… More to the point, what are you doing here, Guiche? This is the girls' dorm, isn't it?"

    $ show_sprites(("g 2", "s 1"))
    voice "ch3_g_004"
    g "Montmorency sent for me. Ah, the trials of being so popular with the ladies!"

    th "I bet Monmon caught him fooling around again and called him over to give him an earful…"

    $ show_sprites(("g 1", "s 1"))
    voice "ch3_g_005"
    g "Did you say something?"

    $ show_sprites(("g 1", "s 3"))
    voice "ch3_s_015"
    s "Nah, nah, nothing at all."

    voice "ch3_g_006"
    g "By the way, why were you kicked out of the room? Did you make Louise angry again, perhaps?"

    $ show_sprites(("g 1", "s 1"))
    voice "ch3_s_016"
    s "I didn't make her mad or anything. They're changing inside, so they just made me wait outside."

    $ show_sprites(("g 2", "s 1"))
    voice "ch3_g_007"
    g "I see, that's a tough break…"

    $ show_sprites(("g 2", "s 1 sad"))
    voice "ch3_s_017"
    s "Yeah, well."

    $ show_sprites(("g 2", "d 1 happy", "s 1 sad"))
    voice "ch3_d_003"
    d "You say all that, but deep down don't you want to go inside, partner?"

    $ show_sprites(("g 2", "s 1 sad"))
    $ show_sprites(("g 2", "s 1 angry"))
    voice "ch3_s_018"
    s "D-don't be ridiculous. There's no way I'd do something that scary."

    $ show_sprites(("g 1", "s 1 angry"))
    voice "ch3_g_008"
    g "Why would it be scary? I hear you used to help Louise dress, didn't you?"

    $ show_sprites(("g 1", "s 1"))
    voice "ch3_s_019"
    s "That's a completely different story!"

    $ show_sprites(("g 1", "d 1", "s 1"))
    voice "ch3_d_004"
    d "Still, I truly admire your patience, partner."

    $ show_sprites(("g 1", "s 1"))
    $ show_sprites(("g 1 shy", "s 1"))
    voice "ch3_g_009"
    g "By the way, Saito, who's your type?"

    $ show_sprites(("g 1 shy", "s 1 angry"))
    voice "ch3_s_020"
    s "Where did that come from?"

    $ show_sprites(("g 2", "s 1 angry"))
    voice "ch3_g_010"
    g "Just personal curiosity. I wanted to know how it feels, living with three girls."

    $ show_sprites(("g 2", "s 1 sad"))
    th "Says the guy who's always got a bunch of girls hanging off him."

    $ show_sprites(("g 1", "s 1 sad"))
    voice "ch3_g_011"
    g "Hm? Did you say something?{#ch3_g_011}"

    $ show_sprites(("g 1", "s 1"))
    voice "ch3_s_021"
    s "Nooo. Anyway, you can't expect me to admit something that embarrassing!"

    $ show_sprites(("g 1 happy", "s 1"))
    voice "ch3_g_012"
    g "Come on, we're friends, aren't we? You can tell me in confidence, can't you?"

    $ show_sprites(("g 1 happy", "s 3 sad"))
    voice "ch3_s_022"
    s "W-well…"

    # ==== CHOISE (scene 142) ====
    menu:
        "Probably Louise.{#ch3_m142a}":
            # ==== SCENE 143 ====
            $ show_sprites(("g 1 happy", "s 1"))
            voice "ch3_s_023"
            s "Louise, I guess. But only because she's my master! It's not like I've got a thing for her or anything."

            $ show_sprites(("g 1", "s 1"))
            voice "ch3_g_013"
            g "I see. So you're putting your master first, as a familiar."
            $ tndl(30)

            $ show_sprites(("g 1 happy", "s 1"))
            voice "ch3_g_014"
            g "Besides, I hardly think a commoner like you stands a chance with a noblewoman like Louise."

            $ show_sprites(("g 1 happy", "s 1 sad"))
            voice "ch3_s_024"
            s "Uh-huh. I'm ever so sorry."

            jump ch3_146

        "Maybe Siesta?{#ch3_m142b}":
            # ==== SCENE 144 ====
            $ show_sprites(("g 1 happy", "s 1"))
            voice "ch3_s_025"
            s "I guess I'm interested in Siesta. Just interested, mind you! There's nothing going on between us."

            voice "ch3_g_015"
            g "Ah, the young maid. She seems honest and dependable. A good match for you, wouldn't you say?"

            $ show_sprites(("g 1 happy", "s 3 sad"))
            voice "ch3_s_026"
            s "Speaking of which, don't you have a maid of your own? You're a noble too, aren't you?"

            $ show_sprites(("g 1", "s 3 sad"))
            voice "ch3_g_016"
            g "I'm hardly wealthy enough to travel with a servant, you see. I came to the academy alone."

            $ show_sprites(("g 1", "s 1"))
            voice "ch3_s_027"
            s "I see…{#ch3_s_027}"

            jump ch3_146

        "Maybe Haruna?{#ch3_m142c}":
            # ==== SCENE 145 ====
            $ show_sprites(("g 1 happy", "s 1"))
            voice "ch3_s_028"
            s "Haruna, maybe? We were classmates, so it'd be a lie to say she's not on my mind."
            $ tndl(-30)

            voice "ch3_s_029"
            s "But that's all it is! There's nothing going on between us."

            $ show_sprites(("g 1", "s 1"))
            voice "ch3_g_017"
            g "Haruna? Ah, that girl. She's got a mysterious air about her."

            $ show_sprites(("g 1", "s 3 sad"))
            voice "ch3_s_030"
            s "R-really?{#ch3_s_030}"

            voice "ch3_g_018"
            g "Yeah. Girls like her tend to hide a lot about themselves, so you need to be careful, Saito."

            $ show_sprites(("g 1", "s 1"))
            voice "ch3_s_031"
            s "Alright, I'll keep that in mind."

            jump ch3_146

label ch3_146:
    # ==== SCENE 146 ====
    $ show_sprites(("g 1 happy", "s 1 sad"))

    voice "ch3_l_011"
    l "Saitooo! We're done changing. Come on in!"

    $ show_sprites(("g 1", "s 1 sad"))
    voice "ch3_g_019"
    g "Oh, your master is calling you, Saito."

    $ show_sprites(("g 1", "s 1"))
    voice "ch3_s_032"
    s "Yeah, yeah. Then I'd better head back to the room."

    $ show_sprites(("g 1", "s 1 angry"))
    voice "ch3_s_033"
    s "Oh, and keep what I told you to yourself, okay?"

    $ show_sprites(("g 2", "s 1 angry"))
    voice "ch3_g_020"
    g "I know, I know. Believe it or not, I can keep a secret."

    $ show_sprites(("g 2", "s 1 sad"))
    th "Monmon said the very same thing, and then blabbed everything…"

    $ show_sprites(("g 2", "s 1"))
    voice "ch3_s_034"
    s "Alright, I'm counting on you. See ya."

    $ show_sprites(None)

    jump ch3_2
