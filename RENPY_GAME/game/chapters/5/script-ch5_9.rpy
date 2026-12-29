# Chapter 5, part 9: Haruna scenes 1154-1158 and Henrietta scenes 1159-1163.
# Source: chapter_06_本当の想い.txt and events_full; scene 342 continues in S10.
#
# Единая точка входа для рутов 5 (Анриетта) и 6/else (Харуна): сюда ведут
# `elif zero_route == 5` / `else` из ch5_7 (сцена 341). Мёртвым диспетчером
# больше не является; QA-тесткейсы route_dispatcher_ch5_9_* вызывают его напрямую.

label ch5_9:
    if zero_route == 5:
        jump ch5_9_r5_henrietta
    else:
        jump ch5_9_r6_haruna

label ch5_9_r6_haruna:
    # ==== SCENE 1154 ====
    $ fade_fx("theatre_inside", new_music="t4")

    $ show_sprites(("w 1"))
    voice "ch5.9_w_001"
    w "Haruna!{#ch5_9_v15858}"
    $ show_sprites(("ha 2",))
    voice "ch5.9_ha_001"
    ha "Huh?! Whaaaat?! M-me?!{#ch5_9_v1683}"
    $ show_sprites(("ha 2", "l 6 angry",))
    voice "ch5.9_l_001"
    l "W-wait a minute! How did you arrive at that decision?!{#ch5_9_v4765}"
    $ show_sprites(("ha 2", "w 1",))
    voice "ch5.9_w_002"
    w "Oh, I don't play favorites. I just picked the best person for the part.{#ch5_9_v15859}"
    $ show_sprites(("ha 2 sad", "w 1",))
    voice "ch5.9_ha_002"
    ha "I am the heroine… I am the heroine…{#ch5_9_v1684}"
    $ show_sprites(("k 2 sad", "t 5 sad",))
    voice "ch5.9_k_001"
    k "…Are you really sure this is all right?{#ch5_9_v2834}"
    voice "ch5.9_t_001"
    t "I am a little worried.{#ch5_9_v15360}"
    $ show_sprites(("w 1",))
    voice "ch5.9_w_003"
    w "Now for the rest of the cast. The old nobleman who raised Noelle will be played by…{#ch5_9_v15860}"
    $ fade_fx("sky_night", type="cg", stop_music=True)
    pause(2.0)
    th "……… …… …{#dupmerge_0023}"
    th "And then the curtain rose. The play went off without a hitch and raced toward its climax."
    # [EVENT_CG event image=+147, level=80]
    $ dissolve_fx("ha_dress", type="cg", new_music="t22")
    voice "ch5.9_s_001"
    s "We can buy a little time here."
    voice "ch5.9_ha_003"
    ha "I will negotiate with the enemy. If I return to the Empire, everything will be settled.{#ch5_9_v1685}"
    voice "ch5.9_s_002"
    s "But then I will lose you."
    voice "ch5.9_ha_004"
    ha "But if this goes on, my prince, you will lose both your kingdom and your life!{#ch5_9_v1686}"
    voice "ch5.9_s_003"
    s "What care I for a kingdom? What care I for death itself?"
    voice "ch5.9_s_004"
    s "Laugh at me if you will. I fear a life without you more than death or the fall of my kingdom.{#ch5_9_v8838}"
    voice "ch5.9_ha_005"
    ha "Prince!"
    voice "ch5.9_s_005"
    s "Ah, my beloved, how deeply I have loved you!{#ch5_9_v8839}"
    voice "ch5.9_s_006"
    s "Love blinds everyone and drives them mad. The noblemen who whispered their love to you all met ruin trying to answer your riddles.{#ch5_9_v8840}"
    voice "ch5.9_s_007"
    s "But I can no longer laugh at their foolishness. I wagered this kingdom for you, and destroyed it myself!{#ch5_9_v8841}"
    voice "ch5.9_s_008"
    s "The castle is falling. Leave.{#ch5_9_v8842}"
    voice "ch5.9_s_009"
    s "Those who now besiege us will hail you as their new queen!"
    voice "ch5.9_s_010"
    s "You will live and become queen."
    voice "ch5.9_ha_006"
    ha "Ah, Prince!"
    voice "ch5.9_s_011"
    s "My beloved. But I have no regrets.{#ch5_9_v8845}"
    voice "ch5.9_s_012"
    s "Loving you was worth the price. I had but one wish… Just once…"
    voice "ch5.9_s_013"
    s "I wanted to know what you truly felt."
    play sound sfx_0064
    voice "ch5.9_s_014"
    s "Ah, the enemy soldiers have reached the tower… There is no time left."
    voice "ch5.9_ha_007"
    ha "Prince, do you remember the night you proposed to me?{#ch5_9_v1689}"
    voice "ch5.9_ha_008"
    ha "The Twin Moons shone as beautifully that night as they do tonight. Now I shall give you my answer.{#ch5_9_v1690}"
    voice "ch5.9_s_015"
    s "Princess?"
    voice "ch5.9_ha_009"
    ha "Noelle will die here… as the prince’s wife.{#ch5_9_v1691}"
    voice "ch5.9_g_001"
    g "There she is! The princess!{#ch5_9_v1416}"
    voice "ch5.9_ha_010"
    ha "…{#ch5_9_v1692}"
    voice "ch5.9_s_016"
    s "Then let us go, Noelle. I will follow you wherever you go."

    $ flash_fx("theatre_inside_2", flash_timing=(1.0, 1.0, 1.0))
    voice "ch5.9_t_002"
    t "And so the two of them threw themselves from the tower."
    voice "ch5.9_t_003"
    t "They say that where the two fell, white flowers soon bloomed, leaning toward each other…"
    stop music fadeout 1.0
    th "……… …… …{#dupmerge_0023}"
    $ fade_fx("theatre_inside", new_music="t18", sprites=("ha 6",))
    voice "ch5.9_ha_011"
    ha "Th-that was incredible, Hiraga-kun! Your performance was so passionate.{#ch5_9_v1693}"
    voice "ch5.9_s_017"
    s "W-well, maybe a little.{#ch5_9_v8851}"
    voice "ch5.9_w_004"
    w "Ladies and gentlemen, one last big round of applause, please!"
    $ show_sprites(("ha 6 shy",))
    voice "ch5.9_ha_012"
    ha "Hey, Hiraga-kun… For a moment I thought you really meant what you said about loving me.{#ch5_9_v1694}"
    th "What am I supposed to say to that…{#ch5_9_s1154_42}"
    menu:
        "I really meant it.{#ch5_9_c1155}":
            jump ch5_9_r6_haruna_1155
        "Of course I was acting!{#ch5_9_c1156}":
            jump ch5_9_r6_haruna_1156
        "Laugh it off{#ch5_9_c1157}":
            jump ch5_9_r6_haruna_1157
label ch5_9_r6_haruna_1155:
    # ==== SCENE 1155 ====

    $ show_sprites(("ha 6 shy",))
    voice "ch5.9_s_018"
    s "I really meant it…{#ch5_9_v8852}"
    $ show_sprites(("ha 6 shy",), mode="big")
    voice "ch5.9_ha_013"
    ha "Huh?{#ch5_9_v1695}"
    voice "ch5.9_s_019"
    s "N-no, never mind!{#ch5_9_v8853}"
    jump ch5_9_r6_haruna_1158
label ch5_9_r6_haruna_1156:
    # ==== SCENE 1156 ====

    voice "ch5.9_s_020"
    s "O-of course I was just acting!{#ch5_9_v8854}"
    $ show_sprites(("ha 6",))
    voice "ch5.9_ha_014"
    ha "Y-yes, of course.{#ch5_9_v1696}"
    jump ch5_9_r6_haruna_1158
label ch5_9_r6_haruna_1157:
    # ==== SCENE 1157 ====

    $ show_sprites(("ha 6 shy",))
    voice "ch5.9_s_021"
    s "A-ahaha…"
    $ show_sprites(("ha 6 angry",))
    voice "ch5.9_ha_015"
    ha "Hmph. So you're just going to laugh it off?{#ch5_9_v1697}"
    voice "ch5.9_s_022"
    s "Sorry. I got a little carried away.{#ch5_9_v8856}"
    $ show_sprites(("ha 6 sad",))
    voice "ch5.9_ha_016"
    ha "I-I'm not mad or anything.{#ch5_9_v1698}"
    jump ch5_9_r6_haruna_1158
label ch5_9_r6_haruna_1158:
    # ==== SCENE 1158 ====
    jump ch5_theatre_exit
label ch5_9_r5_henrietta:
    # ==== SCENE 1159 ====
    $ fade_fx("theatre_inside", new_music="t4")

    $ show_sprites(("w 1"))
    voice "ch5.9_w_005"
    w "I will ask Miss Rietta to take the role.{#ch5_9_v15862}"
    $ show_sprites(("h 2",))
    voice "ch5.9_h_001"
    h "…What? Me?{#ch5_9_v369}"
    $ show_sprites(("l 6 angry",))
    voice "ch5.9_l_002"
    l "Wh-whaaaat?!{#ch5_9_v4766}"
    th "The reigning queen playing a princess? There's no way that's a good idea.{#ch5_9_s1159_55}"
    $ show_sprites(("l 6 angry", "w 1 sad",))
    voice "ch5.9_w_006"
    w "…Was that really so surprising? Given her ability, she was the obvious choice.{#ch5_9_v15863}"
    $ show_sprites(("l 6 angry", "k 2 happy",))
    voice "ch5.9_k_002"
    k "Oh, no. Louise was simply silly enough to think she would get the part.{#ch5_9_v2836}"
    $ show_sprites(("l 6 sad", "k 2 happy",))
    voice "ch5.9_l_003"
    l "Y-yes. I jumped to conclusions…{#ch5_9_v4767}"
    $ show_sprites(("l 6 angry", "k 2 happy",))
    voice "ch5.9_l_004"
    l "Just you wait.{#ch5_9_v4768}"
    $ show_sprites(("l 6 angry", "k 2 angry",))
    voice "ch5.9_k_003"
    k "I was about to say the same to you.{#ch5_9_v2837}"
    $ show_sprites(("l 6 angry", "t 5", "k 2 angry",))
    voice "ch5.9_t_004"
    t "No fighting.{#ch5_9_v15363}"
    $ show_sprites(("h 2",))
    voice "ch5.9_h_002"
    h "Well, the decision's been made. Let us do our best with the roles we've been given.{#ch5_9_v370}"
    $ show_sprites(("w 1",))
    voice "ch5.9_w_007"
    w "Now for the rest of the cast. The old nobleman who raised Noelle will be played by…{#ch5_9_v15864}"
    $ fade_fx("sky_night", type="cg", stop_music=True)
    pause(2.0)
    th "……… …… …{#dupmerge_0023}"
    th "And then the curtain rose. The play went off without a hitch and raced toward its climax."
    # [EVENT_CG event image=+146, level=80]
    $ dissolve_fx("h_dress", type="cg", new_music="t22")
    voice "ch5.9_s_023"
    s "We can buy a little time here."
    voice "ch5.9_h_003"
    h "…I will negotiate with the enemy. If I return to the Empire, everything will be settled.{#ch5_9_v371}"
    voice "ch5.9_s_024"
    s "But then I will lose you."
    voice "ch5.9_h_004"
    h "…But if this goes on, my prince, you will lose both your kingdom and your life!{#ch5_9_v372}"
    voice "ch5.9_s_025"
    s "What care I for a kingdom? What care I for death itself?"
    voice "ch5.9_s_026"
    s "…Laugh at me if you will. I fear a life without you more than death or the fall of my kingdom.{#ch5_9_v8860}"
    voice "ch5.9_h_005"
    h "…Prince!"
    th "…Could this play be too painful for the princess?{#ch5_9_s1159_73}"
    voice "ch5.9_s_027"
    s "…Ah, my beloved, how deeply I have loved you!{#ch5_9_v8861}"
    voice "ch5.9_s_028"
    s "…Love blinds everyone and drives them mad. The noblemen who whispered their love to you all met ruin trying to answer your riddles.{#ch5_9_v8862}"
    voice "ch5.9_s_029"
    s "But I can no longer laugh at their foolishness. …I wagered this kingdom for you, and destroyed it myself!{#ch5_9_v8863}"
    voice "ch5.9_s_030"
    s "…The castle is falling. Leave.{#ch5_9_v8864}"
    voice "ch5.9_s_031"
    s "Those who now besiege us will hail you as their new queen!"
    voice "ch5.9_s_032"
    s "You will live and become queen."
    voice "ch5.9_h_006"
    h "…Prince!"
    voice "ch5.9_s_033"
    s "…My beloved. But I have no regrets.{#ch5_9_v8867}"
    voice "ch5.9_s_034"
    s "Loving you was worth the price. I had but one wish… Just once…"
    voice "ch5.9_s_035"
    s "I wanted to know what you truly felt."
    play sound sfx_0064
    voice "ch5.9_s_036"
    s "Ah, the enemy soldiers have reached the tower… There is no time left."
    voice "ch5.9_h_007"
    h "…Prince, do you remember the night you proposed to me?{#ch5_9_v375}"
    voice "ch5.9_h_008"
    h "The Twin Moons shone as beautifully that night as they do tonight. …Now I shall give you my answer.{#ch5_9_v376}"
    voice "ch5.9_s_037"
    s "…Princess?{#ch5_9_v8871}"
    voice "ch5.9_h_009"
    h "Noelle will die here… as the prince’s wife.{#ch5_9_v377}"
    voice "ch5.9_g_002"
    g "…There she is! The princess!{#ch5_9_v1417}"
    voice "ch5.9_h_010"
    h "…{#ch5_9_v378}"
    voice "ch5.9_s_038"
    s "Then let us go, Noelle. I will follow you wherever you go."

    $ flash_fx("theatre_inside_2", flash_timing=(1.0, 1.0, 1.0))
    voice "ch5.9_t_005"
    t "And so the two of them threw themselves from the tower."
    voice "ch5.9_t_006"
    t "They say that where the two fell, white flowers soon bloomed, leaning toward each other…"
    stop music fadeout 1.0
    th "……… …… …{#dupmerge_0023}"
    $ fade_fx("theatre_inside", new_music="t18", sprites=("h 6",))
    voice "ch5.9_h_011"
    h "…{#ch5_9_v379}"
    voice "ch5.9_s_039"
    s "…Princess.{#ch5_9_v8873}"
    voice "ch5.9_h_012"
    h "I feel rather strange. Even though it was only a play…{#ch5_9_v380}"
    voice "ch5.9_s_040"
    s "…{#ch5_9_v8874}"
    voice "ch5.9_w_008"
    w "Ladies and gentlemen, one last big round of applause, please!"
    $ show_sprites(("h 6 happy",))
    voice "ch5.9_h_013"
    h "Tell me, familiar. You had something else on your mind, didn't you?{#ch5_9_v381}"
    voice "ch5.9_s_041"
    s "Huh?{#ch5_9_v8875}"
    $ show_sprites(("h 6 shy",))
    voice "ch5.9_h_014"
    h "That was quite a passionate confession.{#ch5_9_v382}"
    th "What am I supposed to say to that…{#ch5_9_s1159_103}"
    menu:
        "I really meant it.{#ch5_9_c1160}":
            jump ch5_9_r5_henrietta_1160
        "I'm sorry.{#ch5_9_c1161}":
            jump ch5_9_r5_henrietta_1161
        "Dodge the question{#ch5_9_c1162}":
            jump ch5_9_r5_henrietta_1162
label ch5_9_r5_henrietta_1160:
    # ==== SCENE 1160 ====

    $ show_sprites(("h 6 shy",))
    voice "ch5.9_s_042"
    s "…Because I really meant it.{#ch5_9_v8876}"
    $ show_sprites(("h 6 shy",), mode="big")
    voice "ch5.9_h_015"
    h "Huh?{#ch5_9_v383}"
    voice "ch5.9_s_043"
    s "N-no, it's nothing! Please forget I said anything.{#ch5_9_v8877}"
    jump ch5_9_r5_henrietta_1163
label ch5_9_r5_henrietta_1161:
    # ==== SCENE 1161 ====

    $ show_sprites(("h 6 shy",))
    voice "ch5.9_s_044"
    s "I'm sorry… I got a little carried away there.{#ch5_9_v8878}"
    $ show_sprites(("h 6",))
    voice "ch5.9_h_016"
    h "…You weren't the only one, you know.{#ch5_9_v384}"
    voice "ch5.9_s_045"
    s "Huh? What do you mean…?{#ch5_9_v8879}"
    jump ch5_9_r5_henrietta_1163
label ch5_9_r5_henrietta_1162:
    # ==== SCENE 1162 ====

    $ show_sprites(("h 6 shy",))
    voice "ch5.9_s_046"
    s "A-ahaha…"
    $ show_sprites(("h 6 happy",))
    voice "ch5.9_h_017"
    h "Heehee.{#ch5_9_v385}"
    $ show_sprites(("h 6",))
    voice "ch5.9_h_018"
    h "Louise is glaring daggers at you, familiar.{#ch5_9_v386}"
    voice "ch5.9_s_047"
    s "…Huh? A-aaah!{#ch5_9_v8881}"
    jump ch5_9_r5_henrietta_1163
label ch5_9_r5_henrietta_1163:
    # ==== SCENE 1163 ====
    jump ch5_theatre_exit
