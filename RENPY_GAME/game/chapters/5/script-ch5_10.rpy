# Chapter 5, part 10: epilogue scene 342, date menu 1870-1875,
# and the Louise, Siesta and Kirche date entries requested for this part.
# Scene 343 is not ported here. Local dates therefore forward to the
# future ch5_11 scene-343 dispatcher; 1872/1874/1875 remain external S11 routes.

label ch5_theatre_exit:
    # PS2 1138/1143/1148/1153/1158/1163, then scene 342.
    window auto hide None
    $ show_sprites(None, anim="slide_right")
    $ dissolve_fx("black", duration=2.0, hide=True, stop_music=True)
    stop se1
    pause(1.0)
    jump ch5_10

label ch5_10:
    $ dissolve_fx("room_table_night", duration=1.0, hide=True, window_hide=True, new_music="t28")
    $ show_sprites(("w 1 happy"))
    voice "ch5.10_w_001"
    w "I'm so glad it went well. So very glad.{#ch5_10_v15995}"
    $ show_sprites(("w 1 happy", "s 3 angry"))
    voice "ch5.10_s_001"
    s "That was crazy! Almost everyone in a leading role was an amateur!{#ch5_10_v11702}"
    voice "ch5.10_w_002"
    w "Oh, come on. Audiences get bored if you give them the same performance every time.{#ch5_10_v15996}"
    $ show_sprites(("w 1 happy", "h 2"))
    voice "ch5.10_h_001"
    h "So it's over… Looking back, those were happy days.{#ch5_10_v579}"
    voice "ch5.10_w_003"
    w "Here is the bag I promised you.{#ch5_10_v15997}"
    $ show_sprites(("w 1 happy", "ha 2 happy"))
    voice "ch5.10_ha_001"
    ha "Oh, thank you very much!{#ch5_10_v2378}"
    voice "ch5.10_ha_002"
    ha "Hiraga-kun, look! My purse was in this hidden pocket!{#ch5_10_v2379}"
    $ show_sprites(("w 1", "ha 2 happy"))
    voice "ch5.10_w_004"
    w "I see. So it really is yours, Haruna. I'm sorry for everything I said.{#ch5_10_v15998}"
    $ show_sprites(("w 1", "ha 2 shy"))
    voice "ch5.10_ha_003"
    ha "No, it's all right… I've got it back, after all.{#ch5_10_v2380}"
    $ show_sprites(("s 1 happy", "ha 2 shy"))
    voice "ch5.10_s_002"
    s "That's great, Haruna!{#ch5_10_v11703}"
    $ show_sprites(("l 6", "ha 2 shy",))
    voice "ch5.10_l_001"
    l "Well, that's good, isn't it?{#ch5_10_v6258}"
    $ show_sprites(("l 6", "ha 2 happy",))
    voice "ch5.10_ha_004"
    ha "Y-yes! Thank you, everyone.{#ch5_10_v2381}"
    stop music fadeout 1.0
    $ show_sprites(())
    th "……… …… …{#dupmerge_0023}"
    $ fade_fx("sky_night", type="cg", new_music="t19")
    voice "ch5.10_s_003"
    s "…Whew. I'm still a little wound up from the show.{#ch5_10_v11704}"
    th "Who should I go see tonight…?{#ch5_10_th_001}"
    stop music fadeout 1.0
    jump ch5_10_date_menu

label ch5_10_date_menu:
    # Дэре/тундэре-событие вместо даты — как date() (гейт-эталон script-ch1_10.rpy):
    # zero_tundele >= 211 → getDeleScene() (chapter_91, дэре), слот tndl_pick();
    # слот 0 дэре = кормёжка (sp_l1) → выход в общий постдат-диспетчер 343.
    # Остальные дэре-слоты 1..5 и весь тундэре-блок (chapter_90, <40) не
    # портированы → fallthrough в маршрутизацию по zero_route; порт extra-глав
    # 90/91 — обязательный следующий шаг (reports/translation_plan.md).
    # Тундэре-ветка (PS2 date(): zero_tundele < 40 → getTunScene()).
    if zero_tundele < 40:
        $ tndl_shown = tndl_call_extra(True, zero_tun_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch5_11_scene_343
    if zero_tundele >= 211:
        $ tndl_shown = tndl_call_extra(False, zero_dele_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch5_11_scene_343

    if zero_route == 1:
        jump ch5_10_date_louise
    elif zero_route == 2:
        jump ch5_10_date_kirche
    elif zero_route == 3:
        jump ch5_11_date_tabitha
    elif zero_route == 4:
        jump ch5_10_date_siesta
    elif zero_route == 5:
        jump ch5_11_date_henrietta
    else:
        jump ch5_11_date_haruna

label ch5_10_date_louise:
    $ fade_fx("cafe_night", new_music="t21")
    $ show_sprites(("l 7 happy",))
    voice "ch5.10_l_002"
    l "Oh, Saito. You came at just the right time…{#ch5_10_v4732}"
    $ show_sprites(("l 7 happy", "s 3 sad",))
    voice "ch5.10_s_004"
    s "L-Louise, where'd you get that dress…?{#ch5_10_v8631}"
    voice "ch5.10_l_003"
    l "Hehe. Today was our last performance, so they let me borrow it.{#ch5_10_v4733}"
    voice "ch5.10_l_004"
    l "So, let's have dinner together. I've had a meal prepared for us.{#ch5_10_v4734}"
    $ show_sprites(("l 7 happy", "s 1 sad",))
    voice "ch5.10_s_005"
    s "Yeah…{#ch5_10_v8632}"
    $ show_sprites(("l 7 angry", "s 1 sad",))
    voice "ch5.10_l_005"
    l "Honestly, do I have to spell it out? Aren't you going to offer me your arm?{#ch5_10_v4735}"
    $ show_sprites(("l 7 angry", "s 3 sad",))
    voice "ch5.10_s_006"
    s "S-sorry.{#ch5_10_v8633}"
    $ show_sprites(("l 7", "s 3 sad",))
    voice "ch5.10_l_006"
    l "You actually looked quite dashing onstage. Why can't you be like that in real life?{#ch5_10_v4736}"
    voice "ch5.10_s_007"
    s "W-well, what am I supposed to say to that…?{#ch5_10_v8634}"
    $ show_sprites(())
    th "……… …… …{#dupmerge_0023}"
    $ dissolve_fx("l_dress_sit", type="cg")
    voice "ch5.10_s_008"
    s "Wow, what a feast! Didn't this cost a fortune?{#ch5_10_v8635}"
    voice "ch5.10_l_007"
    l "You think so? Weatherby paid me for the show, so it didn't cost me that much.{#ch5_10_v4737}"
    voice "ch5.10_l_008"
    l "Saito?{#ch5_10_v4738}"
    voice "ch5.10_s_009"
    s "Hm?{#ch5_10_v8636}"
    voice "ch5.10_l_009"
    l "How do I look to you right now, Saito?{#ch5_10_v4739}"
    voice "ch5.10_s_010"
    s "H-how do you look? Well…{#ch5_10_v8637}"
    menu:
        "You look prettier than usual.{#ch5_10_c001}":
            jump ch5_11_date_louise_1105
        "You look the same as always.{#ch5_10_c002}":
            jump ch5_11_date_louise_1106
        "Does the dress fit you?{#ch5_10_c003}":
            jump ch5_11_date_louise_1107

label ch5_10_date_siesta:
    $ fade_fx("cafe_night", new_music="t21")
    $ show_sprites(("si 1",))
    voice "ch5.10_si_001"
    si "Oh, Saito-san. You came at just the right time…{#ch5_10_v14263}"
    $ show_sprites(("si 1", "s 1",))
    voice "ch5.10_s_011"
    s "Huh? Siesta, is something wrong?{#ch5_10_v8647}"
    voice "ch5.10_si_002"
    si "I got paid for the play today, so I asked Haruna-san for advice and tried making some dishes from your country.{#ch5_10_v14264}"
    $ show_sprites(("si 1", "s 3 happy"))
    voice "ch5.10_s_012"
    s "What? Seriously…{#ch5_10_v8648}"
    $ show_sprites(("si 4 sad", "s 3 happy"))
    voice "ch5.10_si_003"
    si "I wasn't sure what some of the ingredients were, and there were quite a few I couldn't get… Would you like to try it?{#ch5_10_v14265}"
    voice "ch5.10_s_013"
    s "You bet!{#ch5_10_v8649}"
    $ show_sprites(())
    th "……… …… …{#dupmerge_0023}"
    $ dissolve_fx("si_watch", type="cg")
    voice "ch5.10_s_014"
    s "Whoa, look at that!{#ch5_10_v8650}"
    voice "ch5.10_s_015"
    s "Grilled fish and… lightly pickled vegetables…{#ch5_10_v8651}"
    voice "ch5.10_si_004"
    si "I couldn't get any of that miso, so I made a clear soup called osumashi instead…{#ch5_10_v14266}"
    voice "ch5.10_si_005"
    si "Oh, but I did make something called udon. Please try it!{#ch5_10_v14267}"
    voice "ch5.10_s_016"
    s "Whoa!{#ch5_10_v8652}"
    voice "ch5.10_si_006"
    si "Haruna-san kept saying she wished we'd had some dashi and soy sauce for everything but the grilled fish.{#ch5_10_v14268}"
    voice "ch5.10_s_017"
    s "This is more than enough! Oh, udon… That takes me back.{#ch5_10_v8653}"
    voice "ch5.10_si_007"
    si "And in your country, everyone eats with these two sticks, right?{#ch5_10_v14269}"
    voice "ch5.10_si_008"
    si "I heard my great-grandfather did that too.{#ch5_10_v14270}"
    voice "ch5.10_s_018"
    s "Wow, even chopsticks! Siesta, you've thought of everything! Well, I'm digging in!{#ch5_10_v8654}"
    $ show_sprites(())
    th "……… …… …{#dupmerge_0023}"
    $ dissolve_fx("si_watch", type="cg")
    voice "ch5.10_si_009"
    si "…The food in your country is unusual, isn't it?{#ch5_10_v14271}"
    voice "ch5.10_s_019"
    s "Hm? Is it?{#ch5_10_v8655}"
    voice "ch5.10_si_010"
    si "I can't tell if it's simple or elaborate… Haruna-san said the idea is to bring out the natural flavor of each ingredient.{#ch5_10_v14272}"
    voice "ch5.10_s_020"
    s "…Huh.{#ch5_10_v8656}"
    voice "ch5.10_si_011"
    si "Come to think of it, people in my village used to tell a funny story about my great-grandfather eating raw eggs…{#ch5_10_v14273}"
    voice "ch5.10_si_012"
    si "Imagine my surprise when Haruna-san told me that's perfectly normal in your country!{#ch5_10_v14274}"
    voice "ch5.10_s_021"
    s "Your great-grandfather must have had a hard time too, Siesta.{#ch5_10_v8657}"
    menu:
        "I want to go home…{#ch5_10_c004}":
            jump ch5_11_date_siesta_1110
        "I could go for a Hamburg steak…{#ch5_10_c005}":
            jump ch5_11_date_siesta_1111
        "Any more stories about our food?{#ch5_10_c006}":
            jump ch5_11_date_siesta_1112

label ch5_10_date_kirche:
    $ fade_fx("theatre_inside", new_music="t21")
    $ show_sprites(("k 2"))
    voice "ch5.10_k_001"
    k "Ah, my beloved. How deeply I loved you.{#ch5_10_v2795}"
    voice "ch5.10_k_002"
    k "Love blinds everyone and drives them mad. The noblemen who whispered love to you all met ruin trying to answer your riddles.{#ch5_10_v2796}"
    voice "ch5.10_k_003"
    k "But I will no longer laugh at their foolishness. I wagered this kingdom for you, and destroyed it myself!{#ch5_10_v2797}"
    $ show_sprites(("k 2 sad"))
    voice "ch5.10_k_004"
    k "Men are such fools.{#ch5_10_v2798}"
    $ show_sprites(("k 2 sad", "s 1"))
    voice "ch5.10_s_022"
    s "Kirche. I wondered where you were…{#ch5_10_v8694}"
    $ show_sprites(("k 2", "s 1"))
    voice "ch5.10_k_005"
    k "…Oh, darling?{#ch5_10_v2799}"
    voice "ch5.10_s_023"
    s "What's wrong?{#ch5_10_v8695}"
    voice "ch5.10_k_006"
    k "Nothing. I just got a little sentimental.{#ch5_10_v2800}"
    voice "ch5.10_k_007"
    k "Every day onstage felt like a festival, and now it's all over.{#ch5_10_v2801}"
    voice "ch5.10_s_024"
    s "Yeah.{#ch5_10_v8696}"
    $ show_sprites(("k 2 happy", "s 1"))
    voice "ch5.10_k_008"
    k "I'd never been in front of so many people before. It made me nervous.{#ch5_10_v2802}"
    $ show_sprites(("k 2 happy", "s 3 sad"))
    voice "ch5.10_s_025"
    s "Really?{#ch5_10_v8697}"
    voice "ch5.10_k_009"
    k "Yes. Besides, there's something special about being onstage, isn't there?{#ch5_10_v2803}"
    $ show_sprites(("k 2 happy", "s 1",))
    voice "ch5.10_s_026"
    s "Yeah, it certainly is…{#ch5_10_v8698}"
    $ show_sprites(("k 2", "s 1",))
    voice "ch5.10_k_010"
    k "Say, darling, how about we act out that last scene again?{#ch5_10_v2804}"
    voice "ch5.10_k_011"
    k "Just the two of us onstage…{#ch5_10_v2805}"
    $ show_sprites(("k 2", "s 1 happy"))
    voice "ch5.10_s_027"
    s "Sure, why not.{#ch5_10_v8699}"
    $ show_sprites(("k 2", "s 1 angry"))
    $ fade_fx("theatre_inside", sprites=("k 2", "s 1 angry",))
    voice "ch5.10_s_028"
    s "My beloved. But I shall not regret it.{#ch5_10_v8700}"
    voice "ch5.10_s_029"
    s "My love for you was worth that price. If only… just once…{#ch5_10_v8701}"
    $ show_sprites(("k 2", "s 1"))
    voice "ch5.10_s_030"
    s "I wanted to know what you truly felt."
    $ show_sprites(("k 2 happy", "s 1",))
    voice "ch5.10_k_012"
    k "Tell me… Do you really want to know? Do you want to know how I feel?{#ch5_10_v2806}"
    $ show_sprites(("k 2 happy", "s 3 sad",))
    voice "ch5.10_s_031"
    s "W-wait a second, Kirche. The next line isn't yours, is it?{#ch5_10_v8703}"
    $ show_sprites(("k 2 sad", "s 3 sad"))
    voice "ch5.10_k_013"
    k "Don't dodge the question. Just say yes or no.{#ch5_10_v2807}"
    menu:
        "Resist.{#ch5_10_c007}":
            jump ch5_11_date_kirche_1115
        "Yes.{#ch5_10_c008}":
            jump ch5_11_date_kirche_1116
        "No.{#ch5_10_c009}":
            jump ch5_11_date_kirche_1117
