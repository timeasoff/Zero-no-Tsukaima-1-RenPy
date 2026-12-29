# Глава 5, часть 7: сцена 341 + route branches 1134/1139.
# Generated from ps2_source/events_full/chapter_06_本当の想い.txt.

label ch5_7:
    $ fade_fx("theatre_inside_2", new_music="t27")  # BG +53

    th "At last, it was time to find out who'd be playing whom.{#ch5.7_th_001}"
    $ show_sprites(())
    $ fade_fx("black")
    $ fade_fx("theatre_inside")  # BG +54
    $ show_sprites(("w 1 happy"))  # lay20 +1063
    voice "ch5.7_w_001"
    w "Everyone, good work. Now I'll announce the final casting. First, Prince Kane will be played by… Saito!{#ch5_7_v15991}"
    $ show_sprites(("w 1 happy", "g 2 sad"))  # lay4 +572
    voice "ch5.7_g_001"
    g "I-I knew I'd never get it…{#ch5_7_v1517}"
    $ show_sprites(("g 2 sad"))
    $ show_sprites(("m 2 sad", "g 2 sad"))  # lay3 +869
    voice "ch5.7_m_001"
    m "Th-there, there.{#ch5_7_v4086}"
    $ show_sprites(("m 2 sad"))
    $ show_sprites(())
    $ show_sprites(("w 1"))  # lay20 +1061
    $ show_sprites(("w 1", "s 1 happy"))  # lay5 +392
    voice "ch5.7_s_001"
    s "R-really? Is that all right?{#ch5_7_v11701}"
    voice "ch5.7_w_002"
    w "…You showed real talent. Have confidence in yourself.{#ch5_7_v15992}"
    voice "ch5.7_w_003"
    w "…I'll play a noble from the enemy kingdom. What's a play without a good villain?{#ch5_7_v15993}"
    $ show_sprites(("w 1"))
    voice "ch5.7_w_004"
    w "Now, about the heroine, Princess Noelle…{#ch5_7_v15994}"
    $ show_sprites(())
    $ show_sprites(("l 6",), mode="big")  # lay1 +314
    voice "ch5.7_l_001"
    l "…{#dots}"
    $ show_sprites(())
    $ show_sprites(("ha 2",), mode="big")  # lay7 +963
    voice "ch5.7_ha_001"
    ha "…{#dots}"
    $ show_sprites(())
    $ show_sprites(("si 2",), mode="big")  # lay2 +501
    voice "ch5.7_si_001"
    si "…{#dots}"
    $ show_sprites(())
    $ show_sprites(("k 2",), mode="big")  # lay6 +688
    k "…{#dots}"
    $ show_sprites(())
    $ show_sprites(("t 5",), mode="big")  # lay0 +633
    t "…{#dots}"
    $ show_sprites(())
    $ show_sprites(("m 2",), mode="big")  # lay3 +864
    voice "ch5.7_m_002"
    m "…{#dots}"
    $ show_sprites(())
    $ show_sprites(("h 2",), mode="big")  # lay8 +776
    voice "ch5.7_h_001"
    h "…{#dots}"
    stop music fadeout 1.0
    $ show_sprites(())
    $ fade_fx("black")
    $ zero_route = compute_zero_route()
    if zero_route == 1:
        jump ch5_7_r1_louise
    elif zero_route == 2:
        jump ch5_8_r2_kirche
    elif zero_route == 3:
        jump ch5_8_r3_tabitha
    elif zero_route == 4:
        jump ch5_7_r4_siesta
    elif zero_route == 5:
        # Единая точка входа в ветви 5/6 — диспетчер ch5_9 (см. его заголовок).
        jump ch5_9
    else:
        jump ch5_9

label ch5_7_r1_louise:
    $ fade_fx("theatre_inside", new_music="t4")  # BG +54

    $ show_sprites(("w 1"))  # lay20 +1061
    voice "ch5.7_w_005"
    w "I choose Miss Vallière.{#ch5_7_v15842}"
    $ show_sprites(())
    $ show_sprites(("ha 2"))  # lay7 +962
    voice "ch5.7_ha_002"
    ha "Congratulations, Louise-san.{#ch5_7_v1682}"
    $ show_sprites(())
    $ show_sprites(("l 6"))  # lay1 +313
    voice "ch5.7_l_002"
    l "Of course!{#ch5_7_v4747}"
    $ show_sprites(())
    $ show_sprites(("k 2 sad"))  # lay6 +693
    voice "ch5.7_k_001"
    k "Aw, I wanted to land the lead and watch Louise stomp her feet in frustration.{#ch5_7_v2817}"
    $ show_sprites(())
    $ show_sprites(("h 2"))  # lay8 +775
    voice "ch5.7_h_002"
    h "Well, the decision's been made. Let us do our best with the roles we've been given."
    $ show_sprites(())
    $ show_sprites(("t 5"))  # lay0 +632
    voice "ch5.7_t_001"
    t "Naturally.{#ch5_7_v15336}"
    $ show_sprites(())
    $ show_sprites(("w 1"))  # lay20 +1061
    voice "ch5.7_w_006"
    w "Now for the rest of the cast. The old nobleman who raised Noelle will be played by…"
    stop music fadeout 1.0
    $ show_sprites(())
    $ dissolve_fx("black", duration=2.0, hide=True, window_hide=True)
    pause(0.5)

    $ dissolve_fx("sky_night", duration=1.0, hide=True, window_hide=True, type="cg")
    th "……… …… …{#dupmerge_0023}"
    th "And then the curtain rose. The play went off without a hitch and raced toward its climax."
    $ show_sprites(())
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    $ dissolve_fx("l_dress", duration=1.0, hide=True, window_hide=True, type="cg", new_music="t22")

    voice "ch5.7_s_002"
    s "We can buy a little time here."
    voice "ch5.7_l_003"
    l "I will negotiate with the enemy. If I return to the Empire, everything will be settled."
    voice "ch5.7_s_003"
    s "But then I will lose you."
    voice "ch5.7_l_004"
    l "But if this goes on, my prince, you will lose both your kingdom and your life!"
    voice "ch5.7_s_004"
    s "What care I for a kingdom? What care I for death itself?"
    voice "ch5.7_s_005"
    s "Laugh at me. I fear living on after losing you more than I fear death or a ruined kingdom.{#ch5_7_v8746}"
    voice "ch5.7_l_005"
    l "Prince!"
    voice "ch5.7_s_006"
    s "Ah, my beloved. You cannot know how much I loved you."
    voice "ch5.7_s_007"
    s "Love blinds everyone and drives them mad. The noblemen who whispered their love to you all met ruin trying to answer your riddles.{#ch5_7_v8748}"
    voice "ch5.7_s_008"
    s "But I can no longer laugh at their foolishness. I wagered this kingdom for you, and destroyed it myself!"
    voice "ch5.7_s_009"
    s "The castle is falling. Leave."
    voice "ch5.7_s_010"
    s "Those who now besiege us will hail you as their new queen!"
    voice "ch5.7_s_011"
    s "You will live and become queen."
    voice "ch5.7_l_006"
    l "Ah, Prince!"
    voice "ch5.7_s_012"
    s "My beloved. But I have no regrets."
    voice "ch5.7_s_013"
    s "Loving you was worth the price. I had but one wish… Just once…"
    voice "ch5.7_s_014"
    s "I wanted to know how you truly felt.{#dupmerge_0004}"
    play sound sfx_0064
    voice "ch5.7_s_015"
    s "The enemy soldiers have reached the tower… There is no time left."
    voice "ch5.7_l_007"
    l "Prince, do you remember the night you proposed to me?{#ch5_7_v4752}"
    voice "ch5.7_l_008"
    l "The Twin Moons shone as beautifully that night as they do tonight. Now I shall give you my answer.{#ch5_7_v4753}"
    voice "ch5.7_s_016"
    s "Princess?"
    voice "ch5.7_l_009"
    l "Noelle shall die here… as your wife, my prince."
    voice "ch5.7_g_002"
    g "There she is! The princess!"
    voice "ch5.7_l_010"
    l "……."
    voice "ch5.7_s_017"
    s "Then let us go, Noelle. I will follow you wherever you go."
    $ flash_fx("theatre_inside_2", flash_timing=(1.0, 1.0, 1.0))

    voice "ch5.7_t_002"
    t "And so the two of them threw themselves from the tower…{#ch5_7_v15337}"
    voice "ch5.7_t_003"
    t "They say that where the two fell, white flowers soon bloomed, leaning toward each other…{#ch5_7_v15338}"
    stop music fadeout 1.0
    $ show_sprites(())

    $ dissolve_fx("black", duration=2.0, hide=True, window_hide=True)
    th "……… …… …{#dupmerge_0023}"
    $ dissolve_fx("theatre_inside", duration=1.0, hide=True, window_hide=True, new_music="t18")  # BG +54

    $ show_sprites(("l 7 happy",))  # lay1 +359
    voice "ch5.7_l_011"
    l "You were pretty passionate out there, weren't you?{#ch5_7_v4756}"
    voice "ch5.7_s_018"
    s "…Well, just a little.{#ch5_7_v8759}"
    voice "ch5.7_w_007"
    w "Ladies and gentlemen, one last big round of applause, please!"
    $ show_sprites(("l 7 shy",))  # lay1 +365
    voice "ch5.7_l_012"
    l "Hey, Saito… For a moment I thought you really meant it when you told me you loved me.{#ch5_7_v4757}"
    th "What am I supposed to say to that…"
    menu:
        "I meant it…{#ch5_7_c1135}":
            $ show_sprites(("l 7 shy",))  # lay1 +365

            voice "ch5.7_s_019"
            s "I was pretty serious about it…{#ch5_7_v8760}"
            $ show_sprites(())
            $ show_sprites(("l 7 shy",), mode="big")  # lay1 +366
            voice "ch5.7_l_013"
            l "Huh?{#ch5_7_v4758}"
            voice "ch5.7_s_020"
            s "N-no, it was nothing!{#ch5_7_v8761}"
            jump ch5_7_r1_rejoin
        "It was only a play!{#ch5_7_c1136}":
            $ show_sprites(("l 7 shy",))  # lay1 +365

            voice "ch5.7_s_021"
            s "I-it was only acting!{#ch5_7_v8762}"
            $ show_sprites(("l 7 sad",))  # lay1 +363
            voice "ch5.7_l_014"
            l "R-right. …Of course I knew that.{#ch5_7_v4759}"
            jump ch5_7_r1_rejoin
        "Dodge the question{#ch5_7_c1137}":
            $ show_sprites(("l 7 shy",))  # lay1 +365

            voice "ch5.7_s_022"
            s "Ahahaha…{#ch5_7_v8763}"
            $ show_sprites(("l 7 angry",))  # lay1 +361
            voice "ch5.7_l_015"
            l "Are you trying to laugh your way out of it?{#ch5_7_v4760}"
            voice "ch5.7_s_023"
            s "Please, spare me."
            jump ch5_7_r1_rejoin
label ch5_7_r1_rejoin:
    jump ch5_theatre_exit
label ch5_7_r4_siesta:
    $ fade_fx("theatre_inside", new_music="t4")  # BG +54

    $ show_sprites(("w 1"))  # lay20 +1061
    voice "ch5.7_w_008"
    w "Siesta!{#ch5_7_v15845}"
    $ show_sprites(())
    $ show_sprites(("si 2"))  # lay2 +500
    voice "ch5.7_si_002"
    si "Huh? Me?{#ch5_7_v14284}"
    $ show_sprites(("si 2", "l 6 angry"))  # lay1 +317
    voice "ch5.7_l_016"
    l "W-wait! Why her?{#ch5_7_v4761}"
    $ show_sprites(("si 2"))
    $ show_sprites(("si 2", "w 1"))  # lay20 +1061
    voice "ch5.7_w_009"
    w "I liked the inner strength you brought to the role. And no one worked harder in rehearsal.{#ch5_7_v15846}"
    $ show_sprites(("si 2 sad", "w 1"))  # lay2 +506
    voice "ch5.7_si_003"
    si "Is it really all right for someone like me to play the heroine?{#ch5_7_v14285}"
    voice "ch5.7_w_010"
    w "Have confidence in yourself. Otherwise, there would be no point in my choosing you.{#ch5_7_v15847}"
    $ show_sprites(("si 2", "w 1"))  # lay2 +500
    voice "ch5.7_si_004"
    si "Th-thank you very much.{#ch5_7_v14286}"
    $ show_sprites(("w 1"))
    $ show_sprites(("h 2", "w 1"))  # lay8 +775
    voice "ch5.7_h_003"
    h "Well, the decision's been made. Let us do our best with the roles we've been given."
    voice "ch5.7_w_011"
    w "Now for the rest of the cast. The old nobleman who raised Noelle will be played by…"
    stop music fadeout 1.0
    $ show_sprites(("h 3"))
    $ show_sprites(())
    $ dissolve_fx("black", duration=2.0, hide=True, window_hide=True)
    pause(0.5)

    $ dissolve_fx("sky_night", duration=1.0, hide=True, window_hide=True, type="cg")
    th "……… …… …{#dupmerge_0023}"
    th "And then the curtain rose. The play went off without a hitch and raced toward its climax.{#dupmerge_0001}"
    $ show_sprites(())
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    $ dissolve_fx("si_dress", duration=1.0, hide=True, window_hide=True, type="cg", new_music="t22")

    voice "ch5.7_s_024"
    s "We can buy a little time here."
    voice "ch5.7_si_005"
    si "I will negotiate with the enemy. If I return to the Empire, everything will be settled."
    voice "ch5.7_s_025"
    s "But then I will lose you."
    voice "ch5.7_si_006"
    si "But if this goes on, my prince, you will lose both your kingdom and your life!"
    voice "ch5.7_s_026"
    s "What care I for a kingdom? What care I for death itself?{#dupmerge_0013}"
    voice "ch5.7_s_027"
    s "Laugh at me. I fear living on after losing you more than I fear death or a ruined kingdom.{#ch5_7_v8768}"
    voice "ch5.7_si_007"
    si "Prince!"
    voice "ch5.7_s_028"
    s "Ah, my beloved. You cannot know how much I loved you."
    voice "ch5.7_s_029"
    s "Love blinds everyone and drives them mad. The noblemen who whispered their love to you all met ruin trying to answer your riddles.{#ch5_7_v8770}"
    voice "ch5.7_s_030"
    s "But I can no longer laugh at their foolishness. I wagered this kingdom for you, and destroyed it myself!"
    voice "ch5.7_s_031"
    s "The castle is falling. Leave."
    voice "ch5.7_s_032"
    s "Those who now besiege us will hail you as their new queen!{#dupmerge_0011}"
    voice "ch5.7_s_033"
    s "You will live and become queen.{#dupmerge_0014}"
    voice "ch5.7_si_008"
    si "Ah, Prince!"
    voice "ch5.7_s_034"
    s "My beloved. But I have no regrets."
    voice "ch5.7_s_035"
    s "Loving you was worth the price. I had but one wish… Just once…{#dupmerge_0007}"
    voice "ch5.7_s_036"
    s "I wanted to know what you truly felt."
    play sound sfx_0064
    voice "ch5.7_s_037"
    s "The enemy soldiers have reached the tower… There is no time left."
    voice "ch5.7_si_009"
    si "P-Prince, do you remember the night you proposed to me?{#ch5_7_v14291}"
    voice "ch5.7_si_010"
    si "I will give you my answer now.{#ch5_7_v14292}"
    voice "ch5.7_s_038"
    s "Princess?"
    voice "ch5.7_si_011"
    si "Noelle shall die here… as your wife, my prince."
    voice "ch5.7_g_003"
    g "There she is! The princess!"
    voice "ch5.7_si_012"
    si "……."
    voice "ch5.7_s_039"
    s "Then let us go, Noelle. I will follow you wherever you go.{#dupmerge_0012}"
    $ flash_fx("theatre_inside_2", flash_timing=(1.0, 1.0, 1.0))

    voice "ch5.7_t_004"
    t "And so the two of them threw themselves from the tower.{#ch5_7_v15339}"
    voice "ch5.7_t_005"
    t "They say that where the two fell, white flowers soon bloomed, leaning toward each other.{#ch5_7_v15340}"
    stop music fadeout 1.0
    $ show_sprites(())

    $ dissolve_fx("black", duration=2.0, hide=True, window_hide=True)
    th "……… …… …{#dupmerge_0023}"
    $ dissolve_fx("theatre_inside", duration=1.0, hide=True, window_hide=True, new_music="t18")  # BG +54

    $ show_sprites(("si 3",))  # lay2 +511
    voice "ch5.7_s_040"
    s "You looked like a real princess. I could hardly recognize you, Siesta.{#ch5_7_v8781}"
    $ show_sprites(("si 3 happy",))  # lay2 +513
    voice "ch5.7_si_013"
    si "R-really? It means a lot to hear you say that, Saito-san.{#ch5_7_v14295}"
    voice "ch5.7_w_012"
    w "Ladies and gentlemen, one last big round of applause, please!{#dupmerge_0005}"
    $ show_sprites(("si 3 shy",))  # lay2 +519
    voice "ch5.7_si_014"
    si "You know, Saito-san, for a moment I thought you really were proposing to me.{#ch5_7_v14296}"
    th "What am I supposed to say to that…"
    menu:
        "Maybe I was serious?":
            $ show_sprites(("si 3 shy",))  # lay2 +519

            voice "ch5.7_s_041"
            s "Maybe I was serious?"
            $ show_sprites(())
            $ show_sprites(("si 3 shy",), mode="big")  # lay2 +520
            voice "ch5.7_si_015"
            si "Really? If that's what you want, S-Saito-san, I'm ready whenever you are…{#ch5_7_v14297}"
            voice "ch5.7_s_042"
            s "S-stop! Stop!{#ch5_7_v8783}"
            jump ch5_7_r4_rejoin
        "It was only acting!":
            $ show_sprites(("si 3 shy",))  # lay2 +519

            voice "ch5.7_s_043"
            s "It was only acting!"
            $ show_sprites(("si 3 sad",))  # lay2 +517
            voice "ch5.7_si_016"
            si "I-I thought so. Someone like me…{#ch5_7_v14298}"
            voice "ch5.7_si_017"
            si "Ahaha… I can't believe I took a play so seriously. I really am just a country girl, aren't I?{#ch5_7_v14299}"
            voice "ch5.7_s_044"
            s "N-no, that's not what I meant!{#ch5_7_v8785}"
            jump ch5_7_r4_rejoin
        "Laugh it off{#ch5_7_c1142}":
            $ show_sprites(("si 3 shy",))  # lay2 +519

            voice "ch5.7_s_045"
            s "A-ahaha…"
            $ show_sprites(("si 3 angry",), mode="big")  # lay2 +516
            voice "ch5.7_si_018"
            si "Please don't laugh it off. I'm serious, you know.{#ch5_7_v14300}"
            voice "ch5.7_s_046"
            s "Please, spare me."
            jump ch5_7_r4_rejoin
label ch5_7_r4_rejoin:
    jump ch5_theatre_exit
