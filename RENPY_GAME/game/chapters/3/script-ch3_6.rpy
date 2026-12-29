# Глава 3, часть 6 (сцены 183–192): возвращение к хабу после поиска Луизы.
# Все четыре ветки карты сцены 178 (часть 5) входят в сюжетный хаб сцены 183:
# Кирхе с компанией, хамелеон-объятия (CG cg/k_hug → cg/k_hug_2), «настоящая
# цель визита» (ветки 188/189/190), стычка в 191 и финальный хаб сцены 192,
# меню которого уходит в часть 7 (ch3_7_193/194/195).
# Источник: ps2_source/chapters/chapter_04_女の戦い.txt (SCENE 183–192).
# Точные аргументы: ps2_source/events_full/chapter_04_女の戦い.txt (SCENE 183–192).
# Служебные сцены 158–162 (переходы карты сцены 157 → локации части 3) и
# 214–218 (переходы дат сцены 213 → сцены свиданий) не портируются: в меню
# ремастера переходы идут на метки напрямую (прецедент заглушек ч. 5).
# Голоса: ch3.6_s_001…032, ch3.6_k_001…027, ch3.6_l_001…019,
#         ch3.6_si_001…005, ch3.6_ha_001…009, ch3.6_t_001.
# Без голоса (только текст): t×1 (тег ch3.6_t_v01), мысли сайта ×3.
# Голосованные многоточия: l×2 + ha×3 + si×1 (теги …_vNN), l_010 (гроул)
# отрендерен вокализацией «Grrr…» по прецеденту ч. 2 («Uuuugh.»).

label ch3_6:
    # ==== SCENE 183 ====
    # [BG image=+10] louise_room, [BGM play=+21] → t20; SE +57/+56
    $ fade_fx("louise_room", new_music="t20")
    # [lay5 +390]
    play sound sfx_0057
    $ ps2_wait_se0()
    play sound sfx_0056
    $ show_sprites("s 1")

    voice "ch3.6_s_001"
    s "Huh? Louise, you're back already."

    # [lay1 +306]
    $ show_sprites(("l 1 angry", "s 1"))

    voice "ch3.6_l_001"
    l "I'm back — is that a problem?"

    voice "ch3.6_s_002"
    s "N-no, that's not what I meant… Huh?! Siesta, you're here too? What about work?"

    # [lay1 hide][lay2 +489]
    $ show_sprites(("si 1", "s 1"))

    voice "ch3.6_si_001"
    si "I'm on my break."

    # [lay5 +429]
    $ show_sprites(("si 1", "s 3 sad"))

    voice "ch3.6_s_003"
    s "Kirche? And even Tabitha?"

    # [lay5 hide][lay2 hide][lay6 +678][lay0 +588] (Табита — LAYER lay0)
    $ show_sprites(("k 1 happy", "t 1"))

    voice "ch3.6_k_001"
    k "Oh, hello, Darling. Hope you don't mind us dropping by."

    t "…{#ch3.6_t_v01}"

    # [lay6 hide][lay0 hide][lay5 +396]
    $ show_sprites("s 1 sad")

    voice "ch3.6_s_004"
    s "Hey, Haruna — nobody's done anything to you, have they?"

    # [lay5 x=224 — сдвиг не копируется][lay7 +973]
    $ show_sprites(("ha 3", "s 1 sad"))

    voice "ch3.6_ha_001"
    ha "N-no, nothing in particular."

    voice "ch3.6_s_005"
    s "You sure? Don't hold back on anyone else's account, okay?"

    # [lay7 hide][lay1 +306]
    $ show_sprites(("l 1 angry", "s 1 sad"))

    voice "ch3.6_l_002"
    l "How rude! We haven't done anything!"

    # [lay5 +429]
    $ show_sprites(("l 1 angry", "s 3 sad"))

    voice "ch3.6_s_006"
    s "Well, as long as you're okay… So, what are you all doing here?"

    # [lay1 hide][lay6 +711]
    $ show_sprites(("k 4 happy", "s 3 sad"))

    voice "ch3.6_k_002"
    k "Oh, Darling, so it's me you're curious about?"

    voice "ch3.6_s_007"
    s "Well, 'curious' isn't quite it…"

    menu:
        "Do you need Louise for something?{#ch3_m183a}":
            # ==== SCENE 184 ==== (RESET: состояние сцены 183 сохранено)
            # [lay5 +390]
            $ show_sprites(("k 4 happy", "s 1"))

            voice "ch3.6_s_008"
            s "Need Louise for something?"

            # [lay6 +676]
            $ show_sprites(("k 1", "s 1"))

            voice "ch3.6_k_003"
            k "Oh, please. I'm not here to see Louise."

            # [lay5 +396]
            $ show_sprites(("k 1", "s 1 sad"))

            voice "ch3.6_s_009"
            s "Then why?"

            # [lay6 +709]
            $ show_sprites(("k 4", "s 1 sad"))

            voice "ch3.6_k_004"
            k "Well, you see…{#ellip_015_b}"

            jump ch3_6_187

        "Or did you come to see Haruna?{#ch3_m183b}":
            # ==== SCENE 185 ==== (RESET: состояние сцены 183 сохранено)
            # [lay5 +390]
            $ show_sprites(("k 4 happy", "s 1"))

            voice "ch3.6_s_010"
            s "You came to see Haruna, then?"

            # [lay6 +676]
            $ show_sprites(("k 1", "s 1"))

            voice "ch3.6_k_005"
            k "You're half right, I suppose. But that's not it. The real reason I came is…"

            jump ch3_6_187

        "Don't tell me you came to see me?{#ch3_m183c}":
            # ==== SCENE 186 ==== (RESET: состояние сцены 183 сохранено)
            # [lay5 +423]
            $ show_sprites(("k 4 happy", "s 3"))

            voice "ch3.6_s_011"
            s "Don't tell me you came to see me? Nah, no way."

            # [lay6 +684]
            $ show_sprites(("k 1 shy", "s 3"))

            voice "ch3.6_k_006"
            k "And what if I did?"

            $ update_sympathy(10, char_key="kirche")
            $ tndl(-30)

            # [lay5 +429]
            $ show_sprites(("k 1 shy", "s 3 sad"))

            voice "ch3.6_s_012"
            s "Uh, well… What would I do…?"

            # [lay6 hide][lay1 +308]
            $ show_sprites(("l 1 sad", "s 3 sad"))

            voice "ch3.6_l_003"
            l "…{#ch3.6_l_v01}"

            # [lay1 hide][lay6 +709]
            $ show_sprites(("k 4", "s 3 sad"))

            voice "ch3.6_k_007"
            k "All right, I'll tell you. I came here because…"

            jump ch3_6_187

label ch3_6_187:
    # ==== SCENE 187 ==== RESET веток 184/185/186 упразднён: переход сразу
    # [BGM stop], спрайты/фон скрываются, [EVENT_CG +118], [BGM play=+30] → t29
    # (fade покрывает удаление спрайтов; первый CG серии — через fade)
    $ fade_fx("k_hug", type="cg", new_music="t29")
    # [VIBRATE vibrate(1)] → shake_fx
    $ shake_fx(duration=1.0)

    voice "ch3.6_k_008"
    k "I just had to see you, Darling!"

    voice "ch3.6_ha_002"
    ha "Eh!?{#ch3.6_ha_002}"

    voice "ch3.6_s_013"
    s "Whoa! Don't just throw your arms around me like that!"

    # [EVENT_CG +117] imageType=1 — кроссфейд CG
    $ dissolve_fx("k_hug_2", type="cg")

    voice "ch3.6_l_004"
    l "H-hey! Get away from her, Saito!"

    voice "ch3.6_s_014"
    s "W-wait, this is my fault?! You saw what happened!"

    voice "ch3.6_l_005"
    l "…R-right. Kirche! Just what do you think you're doing!?"

    voice "ch3.6_k_009"
    k "What do you mean? This is what I had in mind all along."

    voice "ch3.6_l_006"
    l "…Wha—!?"

    voice "ch3.6_k_010"
    k "Say, Haruna — how about you?"

    voice "ch3.6_ha_003"
    ha "M-me?"

    voice "ch3.6_k_011"
    k "Wouldn't you like to give Darling a hug like this, too?"

    voice "ch3.6_ha_004"
    ha "I-I don't really…"

    voice "ch3.6_k_012"
    k "Of course you can't. You might get him sick, after all."

    voice "ch3.6_ha_005"
    ha "…{#ch3.6_ha_v01}"

    voice "ch3.6_k_013"
    k "It's wonderful to feel the one you love so close against you… Tell me, Saito… How does it feel to you?"

    # [VIBRATE vibrate(1)] → shake_fx
    $ shake_fx(duration=1.0)

    voice "ch3.6_s_015"
    s "Mmrph— fghh… C-can't… breathe…"

    voice "ch3.6_k_014"
    k "Darling… why stay in a place like this? Why not come to my room?"

    voice "ch3.6_s_016"
    s "No, I couldn't…"

    voice "ch3.6_ha_006"
    ha "…{#ch3.6_ha_v02}"

    voice "ch3.6_k_015"
    k "It's not good for Haruna. How's she supposed to get better with so many people around?"

    voice "ch3.6_k_016"
    k "So while Haruna's sick, at least you could come and keep me company in my room, Darling…"

    voice "ch3.6_s_017"
    s "But I'm still Louise's familiar, y'know…"

    voice "ch3.6_k_017"
    k "You can serve Louise during the day. Surely that's enough?"

    voice "ch3.6_l_007"
    l "…{#ch3.6_l_v02}"

    voice "ch3.6_s_018"
    s "She won't even answer me…"

    voice "ch3.6_k_018"
    k "I'm sure Louise's silence means she doesn't mind."

    voice "ch3.6_s_019"
    s "Ha, ahaha… What am I supposed to do…?"

    voice "ch3.6_k_019"
    k "Darling, don't tell me you dislike this sort of thing? Give me a straight answer, right here and now."

    voice "ch3.6_s_020"
    s "Umm…"

    menu:
        "Nothing of the sort!{#ch3_m187a}":
            # ==== SCENE 188 ==== (RESET: [BGM +30]/[EVENT_CG +117] = текущее состояние)
            voice "ch3.6_s_021"
            s "Dislike it? N-nothing of the sort!"

            voice "ch3.6_l_008"
            l "Saaaaito…"

            $ update_sympathy(-10, char_key="louise")
            $ tndl(-30)

            voice "ch3.6_s_022"
            s "N-no, Louise — I answered objectively on behalf of men everywhere. It's not my personal opinion."

            voice "ch3.6_l_009"
            l "Hmm. So you wouldn't mind not being a man anymore, Saito. Got it."

            voice "ch3.6_s_023"
            s "N-no, wait! Time out!"

            jump ch3_6_191

        "It's not about breasts…{#ch3_m187b}":
            # ==== SCENE 189 ==== (RESET: текущее состояние сохранено)
            voice "ch3.6_s_024"
            s "It's not about breasts… It's more about… other things, you know, like… um…"

            voice "ch3.6_k_020"
            k "Oh, Darling, you can be honest with me. There's so much I could teach you…"

            # [好感度] キュルケ +10
            $ update_sympathy(10, char_key="kirche")

            voice "ch3.6_s_025"
            s "I-I see…{#ch3.6_s_025}"

            voice "ch3.6_l_010"
            l "Grrr…"

            $ update_sympathy(-10, char_key="louise")
            $ tndl(-30)

            voice "ch3.6_si_002"
            si "…{#ch3.6_si_v01}"

            # [好感度] シエスタ -10
            $ update_sympathy(-10, char_key="siesta")

            voice "ch3.6_ha_007"
            ha "…{#ch3.6_ha_v03}"

            # [好感度] ハルナ -10
            $ update_sympathy(-10, char_key="haruna")

            voice "ch3.6_s_026"
            s "…Whoa! Everyone's glaring at me…"

            voice "ch3.6_t_001"
            t "…You pervert."

            jump ch3_6_191

        "I don't judge people by their breasts.{#ch3_m187c}":
            # ==== SCENE 190 ==== (RESET: текущее состояние сохранено)
            voice "ch3.6_s_027"
            s "It's not like I judge people by the size of their breasts."

            voice "ch3.6_l_011"
            l "Saito…{#dupmerge_0010}"

            voice "ch3.6_ha_008"
            ha "Hiraga-kun…"

            th "W-what's with those pitying looks…{#ch3.6_th_190a}"

            voice "ch3.6_k_021"
            k "…That makes me happy. No one's ever said that to me before, Darling…"

            # [好感度] キュルケ +10
            $ update_sympathy(10, char_key="kirche")

            voice "ch3.6_k_022"
            k "Every guy who's ever made a pass at me seemed interested in my breasts first and foremost."

            voice "ch3.6_s_028"
            s "Well, about that…"

            th "It's not like I'm hitting on her…{#ch3.6_th_190b}"

            jump ch3_6_191

label ch3_6_191:
    # ==== SCENE 191 ==== (RESET: [BGM +30]/[EVENT_CG +117] = текущее состояние)
    voice "ch3.6_k_023"
    k "Never mind. In that case, I'll just love you even MORE, Darling."

    # [VIBRATE vibrate(1)] → shake_fx
    $ shake_fx(duration=1.0)

    voice "ch3.6_s_029"
    s "Mmph, mmph… Y-you're smothering me… I can't breathe…"

    voice "ch3.6_ha_009"
    ha "U-um…{#ch3.6_ha_009}"

    voice "ch3.6_l_012"
    l "Kirche, that's enough! Just because I haven't said anything doesn't mean you can keep flirting with him forever!"

    voice "ch3.6_k_024"
    k "My~? Could someone be jealous?"

    voice "ch3.6_l_013"
    l "Wh-who's jealous of what, exactly…?!"

    voice "ch3.6_k_025"
    k "Darling likes big breasts. Yours obviously don't qualify. That's what you're jealous about, isn't it?"

    voice "ch3.6_l_014"
    l "Wha—!?"

    stop se1
    stop music fadeout 1.0

    jump ch3_6_192

label ch3_6_192:
    # ==== SCENE 192 ====
    # [BG image=+10] louise_room, [BGM play=+27] → t26
    $ fade_fx("louise_room", new_music="t26")

    th "How'd things get so out of hand so fast…?{#ch3.6_th_192}"

    # [lay1 +307 lv=1] (close-up lv=1 — уровень не копируется)
    $ show_sprites("l 1 angry")

    voice "ch3.6_l_015"
    l "Saaaito… How long are you planning to stay like that?"

    voice "ch3.6_s_030"
    s "Eek! Now she's mad at me!"

    voice "ch3.6_s_031"
    s "S-sorry, Kirche. Let go already!"

    # [lay1 hide][lay6 +717]
    $ show_sprites("k 4 shy")

    voice "ch3.6_k_026"
    k "Aww… I wanted to hold you close a little longer, Darling…"

    # [lay6 x=224 — сдвиг не копируется][lay1 +306]
    $ show_sprites(("l 1 angry", "k 4 shy"))

    voice "ch3.6_l_016"
    l "You said it was part of your plan, so I held back and held back — but that's it!"

    # [lay1 +339]
    $ show_sprites(("l 3 angry", "k 4 shy"))

    voice "ch3.6_l_017"
    l "We never did finish that duel. Looks like it's time to settle things once and for all!"

    # [lay6 +676]
    $ show_sprites(("l 3 angry", "k 1"))

    voice "ch3.6_k_027"
    k "Oh? I'm always up for a duel. Shall we have it right now?"

    # [lay1 +306]
    $ show_sprites(("l 1 angry", "k 1"))

    voice "ch3.6_l_018"
    l "Bring it on!"

    # [lay6 hide][lay2 +493][lay1 +302]
    $ show_sprites(("l 1", "si 1 angry"))

    voice "ch3.6_si_003"
    si "Both of you, stop! Duels between nobles aren't permitted!"

    # [lay1 +306]
    $ show_sprites(("l 1 angry", "si 1 angry"))

    voice "ch3.6_l_019"
    l "That doesn't count! We're fighting as girls defending our pride, not as nobles!"

    voice "ch3.6_si_004"
    si "That's absurd, Miss Vallière!"

    # [lay2 +495]
    $ show_sprites(("l 1 angry", "si 1 sad"))

    voice "ch3.6_si_005"
    si "Saito-san, please help me talk them out of this duel."

    # [lay1 hide][lay2 hide][lay5 +429]
    $ show_sprites("s 3 sad")

    voice "ch3.6_s_032"
    s "Right…"

    menu:
        "They won't listen to me anyway.{#ch3_m192a}":
            jump ch3_7_193

        "Girls shouldn't be dueling.{#ch3_m192b}":
            jump ch3_7_194

        "Why not let them fight until they've both had enough?{#ch3_m192c}":
            jump ch3_7_195
