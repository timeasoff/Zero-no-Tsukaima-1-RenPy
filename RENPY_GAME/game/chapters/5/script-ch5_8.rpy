# Chapter 5, part 8: route 2 (Kirche), scenes 1144-1148, and route 3 (Tabitha), 1149-1153.
# Source: ps2_source/chapters/chapter_06_本当の想い.txt and events_full.

label ch5_8_r2_kirche:
    # ==== SCENE 1144 ====
    $ fade_fx("theatre_inside", new_music="t4")

    $ show_sprites(("w 1"))
    voice "ch5.8_w_001"
    w "Miss Zerbst!{#ch5_8_v15850}"
    $ show_sprites(("k 2"))
    voice "ch5.8_k_001"
    k "Well, naturally!{#ch5_8_v2818}"
    $ show_sprites(("l 6 angry"))
    voice "ch5.8_l_001"
    l "W-wait! Why her? Why Zerbst, of all people?!{#ch5_8_v4762}"
    $ show_sprites(("l 6 angry", "w 1"))
    voice "ch5.8_w_002"
    w "I especially liked how cleverly she talked her way out of marrying those young noblemen. She lived up to her boasts.{#ch5_8_v15851}"
    $ show_sprites(("l 6 angry", "k 2 happy"))
    voice "ch5.8_k_002"
    k "Heehee… Well, it was talent!{#ch5_8_v2819}"
    voice "ch5.8_l_003"
    l "I can't accept this!{#ch5_8_v4763}"
    $ show_sprites(("l 6 angry", "h 2"))
    voice "ch5.8_h_001"
    h "Well, the decision's been made. Let us do our best with the roles we've been given.{#ch5_8_v367}"
    $ show_sprites(("w 1"))
    voice "ch5.8_w_003"
    w "Now for the rest of the cast. The old nobleman who raised Noelle will be played by…{#ch5_8_v15852}"
    jump ch5_8_kirche_play

label ch5_8_kirche_play:
    # ==== SCENE 1144 continuation ====
    $ fade_fx("sky_night", type="cg", stop_music=True)
    pause(2.0)
    th "……… …… …{#ch5.8_th_001}"
    th "And then the curtain rose. The play went off without a hitch and raced toward its climax.{#ch5.8_th_002}"
    $ fade_fx("k_dress", type="cg", new_music="t22")

    voice "ch5.8_s_001"
    s "We can buy a little time here.{#ch5_8_v8788}"
    voice "ch5.8_k_003"
    k "I will reason with the enemy. If I return to the Empire, everything will be settled.{#ch5_8_v2820}"
    voice "ch5.8_s_002"
    s "But then I will lose you.{#ch5_8_v8789}"
    voice "ch5.8_k_004"
    k "But if this goes on, my prince, you will lose both your kingdom and your life!{#ch5_8_v2821}"
    voice "ch5.8_s_003"
    s "What care I for a kingdom? What care I for death itself?{#ch5_8_v8790}"
    voice "ch5.8_s_004"
    s "Laugh at me. I fear living on after losing you more than I fear death or a ruined kingdom.{#ch5_8_v8791}"
    voice "ch5.8_k_005"
    k "Prince!{#ch5_8_v2822}"
    voice "ch5.8_s_005"
    s "Ah, my beloved. You cannot know how much I loved you.{#ch5_8_v8792}"
    voice "ch5.8_s_006"
    s "Love blinds everyone and drives them mad. The noblemen who whispered their love to you all met ruin trying to answer your riddles.{#ch5_8_v8793}"
    voice "ch5.8_s_007"
    s "But I can no longer laugh at their foolishness. I wagered this kingdom for you, and destroyed it myself!{#ch5_8_v8794}"
    voice "ch5.8_s_008"
    s "The castle is falling. Leave.{#ch5_8_v8795}"
    voice "ch5.8_s_009"
    s "Those who now besiege us will hail you as their new queen!{#ch5_8_v8796}"
    voice "ch5.8_s_010"
    s "You will live and become queen.{#ch5_8_v8797}"
    voice "ch5.8_k_006"
    k "Ah, Prince!{#ch5_8_v2823}"
    voice "ch5.8_s_011"
    s "My beloved. But I have no regrets.{#ch5_8_v8798}"
    voice "ch5.8_s_012"
    s "Loving you was worth the price. I had but one wish… Just once…{#ch5_8_v8799}"
    voice "ch5.8_s_013"
    s "I wanted to know how you truly felt.{#ch5_8_v8800}"
    play sound sfx_0064
    voice "ch5.8_s_014"
    s "The enemy soldiers have reached the tower… There is no time left.{#ch5_8_v8801}"
    voice "ch5.8_k_007"
    k "Prince, do you remember the night you proposed to me?{#ch5_8_v2824}"
    voice "ch5.8_k_008"
    k "The Twin Moons shone as beautifully that night as they do tonight. Now I shall give you my answer.{#ch5_8_v2825}"
    voice "ch5.8_s_015"
    s "Princess?{#ch5_8_v8802}"
    voice "ch5.8_k_009"
    k "Noelle shall die here… as your wife, my prince.{#ch5_8_v2826}"
    voice "ch5.8_g_001"
    g "There she is! The princess!{#ch5_8_v1414}"
    voice "ch5.8_k_010"
    k "…….{#ch5_8_v2827}"
    voice "ch5.8_s_016"
    s "Then let us go, Noelle. I will follow you wherever you go.{#ch5_8_v8803}"

    $ flash_fx("theatre_inside_2", flash_timing=(1.0, 1.0, 1.0))
    voice "ch5.8_t_001"
    t "And so the two of them threw themselves from the tower…{#ch5_8_v15341}"
    voice "ch5.8_t_002"
    t "They say that where the two fell, white flowers soon bloomed, leaning toward each other…{#ch5_8_v15342}"
    $ dissolve_fx("black", duration=2.0, stop_music=True)
    th "……… …… …{#dupmerge_0023}"
    $ dissolve_fx("theatre_inside", new_music="t18", restart_music=True)
    $ show_sprites(("k 6 happy",))
    voice "ch5.8_k_011"
    k "That was quite a passionate performance, wasn't it?{#ch5_8_v2828}"
    voice "ch5.8_s_017"
    s "W-was it? I was just carried away.{#ch5_8_v8804}"
    voice "ch5.8_w_004"
    w "Ladies and gentlemen, one last big round of applause, please!{#ch5_8_v15853}"
    $ show_sprites(("k 6 shy",))
    voice "ch5.8_k_012"
    k "You know, darling, for a moment I thought you really meant it when you told me you loved me.{#ch5_8_v2829}"
    th "What am I supposed to say to that…{#ch5.8_th_003}"
    menu:
        "I really meant it…{#ch5_8_c1145}":
            voice "ch5.8_s_018"
            s "Maybe I was actually serious…{#ch5_8_v8805}"
            $ show_sprites(("k 6 happy",), mode="big")
            voice "ch5.8_k_013"
            k "Oh? Really!{#ch5_8_v2830}"
            voice "ch5.8_s_019"
            s "N-no! Just kidding. I didn't mean anything!{#ch5_8_v8806}"
        "It was only a play!{#ch5_8_c1146}":
            voice "ch5.8_s_020"
            s "I-it was only a play!{#ch5_8_v8807}"
            $ show_sprites(("k 6",))
            voice "ch5.8_k_014"
            k "Oh… Of course it was.{#ch5_8_v2831}"
            $ show_sprites(("k 6 happy",))
            voice "ch5.8_k_015"
            k "…Though sometimes what starts out as a lie ends up coming true.{#ch5_8_v2832}"
        "Laugh it off{#ch5_8_c1147}":
            voice "ch5.8_s_021"
            s "A-ahaha…{#ch5_8_v8808}"
            $ show_sprites(("k 6 sad",))
            voice "ch5.8_k_016"
            k "…Oh, you're laughing it off? What a shame.{#ch5_8_v2833}"
            voice "ch5.8_s_022"
            s "P-please, give me a break.{#ch5_8_v8809}"
    jump ch5_8_r2_end

label ch5_8_r2_end:
    # ==== SCENE 1148 ====
    jump ch5_theatre_exit

label ch5_8_r3_tabitha:
    # ==== SCENE 1149 ====
    $ fade_fx("theatre_inside", new_music="t4")

    $ show_sprites(("w 1"))
    voice "ch5.8_w_005"
    w "Miss Tabitha!{#ch5_8_v15854}"
    $ show_sprites(("l 6 angry"))
    voice "ch5.8_l_002"
    l "Eeeeeh?!{#ch5_8_v4764}"
    $ show_sprites(("t 5"))
    t "…….{#ch5.8_th_004}"
    $ show_sprites(("t 5", "w 1"))
    voice "ch5.8_w_006"
    w "Her dignity, or perhaps her mysterious air, is perfect. It may be a bit of a gamble, though.{#ch5_8_v15855}"
    $ show_sprites(("t 5", "k 2 sad"))
    voice "ch5.8_k_017"
    k "…Are you sure you can handle it?{#ch5_8_v2834}"
    voice "ch5.8_t_003"
    t "I'll manage.{#ch5_8_v15343}"
    th "Really?!{#ch5.8_th_005}"
    $ show_sprites(("t 5", "h 2"))
    voice "ch5.8_h_002"
    h "Well, the decision's been made. Let us do our best with the roles we've been given.{#ch5_8_v368}"
    $ show_sprites(("w 1"))
    voice "ch5.8_w_007"
    w "Now for the rest of the cast. The old nobleman who raised Noelle will be played by…{#ch5_8_v15856}"
    jump ch5_8_tabitha_play

label ch5_8_tabitha_play:
    # ==== SCENE 1149 continuation ====
    $ fade_fx("sky_night", type="cg", stop_music=True)
    pause(2.0)
    th "……… …… …{#ch5.8_th_006}"
    th "And then the curtain rose. The play went off without a hitch and raced toward its climax.{#ch5.8_th_007}"
    $ fade_fx("t_dress", type="cg", new_music="t22")

    voice "ch5.8_s_023"
    s "We can buy a little time here.{#ch5_8_v8810}"
    voice "ch5.8_t_004"
    t "I'll talk to the enemy. If I go back to the Empire, that should settle things.{#ch5_8_v15344}"
    voice "ch5.8_s_024"
    s "But then I will lose you.{#ch5_8_v8811}"
    voice "ch5.8_t_005"
    t "But at this rate you'll lose your kingdom and your life, my prince.{#ch5_8_v15345}"
    voice "ch5.8_s_025"
    s "What care I for a kingdom? What care I for death itself?{#ch5_8_v8812}"
    voice "ch5.8_s_026"
    s "Laugh at me. I fear living on after losing you more than I fear death or a ruined kingdom.{#ch5_8_v8813}"
    voice "ch5.8_t_006"
    t "Prince.{#ch5_8_v15346}"
    voice "ch5.8_s_027"
    s "Ah, my beloved. You cannot know how much I loved you.{#ch5_8_v8814}"
    voice "ch5.8_s_028"
    s "Love blinds everyone and drives them mad. The noblemen who whispered their love to you all met ruin trying to answer your riddles.{#ch5_8_v8815}"
    voice "ch5.8_s_029"
    s "But I can no longer laugh at their foolishness. I wagered this kingdom for you, and destroyed it myself!{#ch5_8_v8816}"
    voice "ch5.8_s_030"
    s "The castle is falling. Leave.{#ch5_8_v8817}"
    voice "ch5.8_s_031"
    s "Those who now besiege us will hail you as their new queen!{#ch5_8_v8818}"
    voice "ch5.8_s_032"
    s "You will live and become queen.{#ch5_8_v8819}"
    t "…{#dots}"
    voice "ch5.8_s_033"
    s "My beloved. But I have no regrets.{#ch5_8_v8820}"
    voice "ch5.8_s_034"
    s "Loving you was worth the price. I had but one wish… Just once…{#ch5_8_v8821}"
    voice "ch5.8_s_035"
    s "I wanted to know how you truly felt.{#ch5_8_v8822}"
    play sound sfx_0064
    voice "ch5.8_s_036"
    s "The enemy soldiers have reached the tower… There is no time left.{#ch5_8_v8823}"
    voice "ch5.8_t_008"
    t "Prince, do you remember the night you proposed to me?{#ch5_8_v15347}"
    voice "ch5.8_t_009"
    t "The Twin Moons shone as beautifully that night as they do tonight. Now I shall give you my answer.{#ch5_8_v15348}"
    voice "ch5.8_s_037"
    s "Princess?{#ch5_8_v8824}"
    voice "ch5.8_t_010"
    t "As your wife, my prince… Noelle wishes to die here.{#ch5_8_v15349}"
    voice "ch5.8_g_002"
    g "There she is! The princess!{#ch5_8_v1415}"
    voice "ch5.8_t_011"
    t "Come.{#ch5_8_v15350}"
    voice "ch5.8_s_038"
    s "Then let us go, Noelle. I will follow you wherever you go.{#ch5_8_v8825}"

    $ flash_fx("theatre_inside_2", flash_timing=(1.0, 1.0, 1.0))
    voice "ch5.8_t_012"
    t "And so the two of them threw themselves from the tower.{#ch5_8_v15351}"
    voice "ch5.8_t_013"
    t "They say that where the two fell, white flowers soon bloomed, leaning toward each other…{#ch5_8_v15352}"
    $ dissolve_fx("black", duration=2.0, stop_music=True)
    th "……… …… …{#dupmerge_0023}"
    $ dissolve_fx("theatre_inside", new_music="t18", restart_music=True)
    $ show_sprites(("t 6"))
    voice "ch5.8_s_039"
    s "You looked like a real princess. I could hardly recognize you, Tabitha.{#ch5_8_v8826}"
    t "…….{#ch5_8_th_009}"
    voice "ch5.8_w_008"
    w "Ladies and gentlemen, one last big round of applause, please!{#ch5_8_v15857}"
    $ show_sprites(("t 6 shy",))
    voice "ch5.8_t_015"
    t "So people really do confess their love like that.{#ch5_8_v15353}"
    voice "ch5.8_s_040"
    s "W-what?{#ch5_8_v8827}"
    voice "ch5.8_t_016"
    t "I've never seen one before.{#ch5_8_v15354}"
    th "What am I supposed to say to that…{#ch5.8_th_010}"
    menu:
        "Maybe I really meant it?{#ch5_8_c1150}":
            voice "ch5.8_s_041"
            s "Maybe I really meant it?{#ch5_8_v8828}"
            voice "ch5.8_t_017"
            t "So I see.{#ch5_8_v15355}"
            voice "ch5.8_s_042"
            s "I-it kind of hurts when you brush it off like that.{#ch5_8_v8829}"
            $ show_sprites(("t 6 sad",), mode="big")
            voice "ch5.8_t_018"
            t "…Were you joking?{#ch5_8_v15356}"
            voice "ch5.8_s_043"
            s "Huh? Huh?!{#ch5_8_v8830}"
        "It was only a play!{#ch5_8_c1151}":
            voice "ch5.8_s_044"
            s "I-it was only a play!{#ch5_8_v8831}"
            $ show_sprites(("t 6 sad",))
            voice "ch5.8_t_019"
            t "I see. Just a play?{#ch5_8_v15357}"
            voice "ch5.8_s_045"
            s "Ugh. Th-that… No, I mean…{#ch5_8_v8832}"
        "Dodge the question{#ch5_8_c1152}":
            s "…….{#ch5_8_th_011}"
            voice "ch5.8_s_047"
            s "A-ahaha…{#ch5_8_v8833}"
            $ show_sprites(("t 6 angry",))
            voice "ch5.8_t_020"
            t "I hate it when you dodge the question.{#ch5_8_v15358}"
            voice "ch5.8_s_048"
            s "No, I mean, well…{#ch5_8_v8834}"
            $ show_sprites(("t 6",))
            voice "ch5.8_t_021"
            t "A lie.{#ch5_8_v15359}"
    jump ch5_8_r3_end

label ch5_8_r3_end:
    # ==== SCENE 1153 ====
    jump ch5_theatre_exit
