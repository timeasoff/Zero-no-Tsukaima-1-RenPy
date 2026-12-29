# Глава 3, часть 3 (сцены 1297–1321): карта выбора локации — пять веток:
# коридор вниз к Луизе (1297–1301), коридор с Сиестой (1302–1306),
# класс с Кирхе (1307–1311), двор с Табитой (1312–1316),
# комната Луизы с Харуной (1317–1321). Каждая локация помечает ключ
# в ch3_2_visited и делает return → карта (ch3_2_map в script-ch3_2.rpy).
# Источник: ps2_source/chapters/chapter_04_女の戦い.txt (SCENE 1297–1321).
# Точные аргументы: ps2_source/events_full/chapter_04_女の戦い.txt (SCENE 1297–1321).
# Голоса: ch3.3_s_001…082, ch3.3_l_001…009, ch3.3_si_001…014,
#         ch3.3_k_001…016, ch3.3_t_001…003, ch3.3_ha_001…008.
# Без голоса (только текст): k×1, t×4, ha×7 (теги …_v01), мысли сайта ×4.

label hallway_ch3_3:
    # ==== SCENE 1297 ====
    # [BG stage image=+17] hallway_down, [BGM play=+6] → t5
    $ fade_fx("hallway_down", new_music="t5")
    $ show_sprites("s 1")

    voice "ch3.3_s_001"
    s "Louise could've at least said something before she left… Hm?"

    # [lay5 hide][lay1 +302] → l 1
    $ show_sprites("l 1")

    voice "ch3.3_s_002"
    s "Ah, there she is. Louise."

    # [lay1 +306]
    $ show_sprites("l 1 angry")

    voice "ch3.3_l_001"
    l "…Ah!?"

    # [好感度] ルイズ +20
    $ update_sympathy(20, char_key="louise")

    voice "ch3.3_s_003"
    s "Hey, Louiise!"

    # [lay1 hide]
    $ show_sprites(None)

    voice "ch3.3_s_004"
    s "Why're you running!? Geez — don't make me chase you…"

    # [BG stage image=+14] hallway: [lay5 hide][BG hide] → смена фона, затем [lay1 +306]
    $ fade_fx("hallway")
    $ show_sprites("l 1 angry")

    voice "ch3.3_l_002"
    l "Oh, for crying out loud! Why'd you have to chase after me?!"

    # [lay1 x=-96][lay5 +394]
    $ show_sprites(("l 1 angry", "s 1 angry"))

    voice "ch3.3_s_005"
    s "You took one look at me and ran! Of course I'd follow you to find out why!"

    voice "ch3.3_l_003"
    l "I ran because I didn't want you to follow! You're my familiar, Saito — take a hint!!"

    # [lay5 +429]
    $ show_sprites(("l 1 angry", "s 3 sad"))

    voice "ch3.3_s_006"
    s "But why…? Oh, wait, did I…?"

    # ==== CHOICE (scene 1297) ====
    # select: 1298 / 1299 / 1300 → все ветки сходятся в ch3_1301
    menu:
        "Did I do something?{#ch3_m1297a}":
            # ==== SCENE 1298 ====
            # RESET: фон/музыка/спрайты не меняются
            voice "ch3.3_s_007"
            s "Did I do something wrong? I don't remember doing anything to upset you… I don't think."

            voice "ch3.3_l_004"
            l "I don't care about that — I'm telling you not to follow me right now! Got it?"

            $ update_sympathy(-10, char_key="louise")
            $ tndl(-30)

            # [lay5 +396]
            $ show_sprites(("l 1 angry", "s 1 sad"))

            voice "ch3.3_s_008"
            s "I get it, I get it. Just don't be so mad…"

            # [lay1 +339]
            $ show_sprites(("l 3 angry", "s 1 sad"))

            voice "ch3.3_l_005"
            l "If you follow me… I'll be really mad at you, Saito!"

            jump ch3_1301

        "Am I in the way?{#ch3_m1297b}":
            # ==== SCENE 1299 ====
            # RESET: фон/музыка/спрайты не меняются
            voice "ch3.3_s_009"
            s "Am I in the way?"

            # [lay1 +308]
            $ show_sprites(("l 1 sad", "s 3 sad"))

            voice "ch3.3_l_006"
            l "I-I'm not saying you're in the way or anything…"

            # [lay5 +396]
            $ show_sprites(("l 1 sad", "s 1 sad"))

            voice "ch3.3_s_010"
            s "Okay, okay. So where are you headed?"

            # [lay1 +339]
            $ show_sprites(("l 3 angry", "s 1 sad"))

            voice "ch3.3_l_007"
            l "You're not getting it at all! I told you not to come, so don't follow me!"

            jump ch3_1301

        "Are you going to take a bath?{#ch3_m1297c}":
            # ==== SCENE 1300 ====
            # RESET: фон/музыка/спрайты не меняются
            # [lay5 +425]
            $ show_sprites(("l 1 angry", "s 3 happy"))

            voice "ch3.3_s_011"
            s "Are you going to take a bath?"

            # [lay1 +302]
            $ show_sprites(("l 1", "s 3 happy"))

            voice "ch3.3_l_008"
            l "Y-yes, I am… It's hot today, after all. …Wh-what's with that look?"

            # [lay5 +396]
            $ show_sprites(("l 1", "s 1 sad"))

            voice "ch3.3_s_012"
            s "Really?{#ch3.3_s_012}"

            # [lay1 +339]
            $ show_sprites(("l 3 angry", "s 1 sad"))

            voice "ch3.3_l_009"
            l "What does it matter?! Just don't follow me right now! Bye!"

            jump ch3_1301

label ch3_1301:
    # ==== SCENE 1301 ====
    # RESET: фон/музыка/спрайты не меняются (все ветки приходят в (l 3 angry, s 1 sad))
    # [lay1 hide]
    $ show_sprites("s 1 sad")

    voice "ch3.3_s_013"
    s "Man… Did I do something to upset Louise…?"

    # [BGM stop=1000], спрайты/фон скрываются → карта
    stop music fadeout 1.0
    $ ch3_2_visited.add("hallway")
    return

label siesta_hallway_ch3_3:
    # ==== SCENE 1302 ====
    # [BG stage image=+14] hallway, [BGM play=+7] → t6
    $ fade_fx("hallway", new_music="t6")
    $ show_sprites("s 1")

    voice "ch3.3_s_014"
    s "Where on earth did Louise run off to…"

    voice "ch3.3_s_015"
    s "…Hm? Isn't that Siesta? Looks like she's hauling a huge load…"

    # [lay5 +392]
    $ show_sprites("s 1 happy")

    voice "ch3.3_s_016"
    s "Hey, Siestaaa!"

    # [lay5 hide][BG hide][EVENT_CG +217] → CG «Сиеста с ношей»
    $ show_sprites(None)
    $ fade_fx("si_bag", type="cg")

    voice "ch3.3_si_001"
    si "…!? S-Saito-san!!"

    # [好感度] シエスタ +20
    $ update_sympathy(20, char_key="siesta")

    voice "ch3.3_s_017"
    s "That looks heavy. Want a hand?"

    # [EVENT_CG +218]
    $ dissolve_fx("si_bag_2", type="cg")

    voice "ch3.3_si_002"
    si "Um, well, you see…"

    voice "ch3.3_s_018"
    s "What's wrong? Don't be shy about asking for help."

    # [EVENT_CG +217]
    $ dissolve_fx("si_bag", type="cg")

    voice "ch3.3_si_003"
    si "No, I'm fine…"

    voice "ch3.3_s_019"
    s "Huh? Why? Oh — could it be…"

    # ==== CHOICE (scene 1302) ====
    # select: 1303 / 1304 / 1305 → все ветки сходятся в ch3_1306
    menu:
        "Is there something in there I'm not supposed to touch?{#ch3_m1302a}":
            # ==== SCENE 1303 ====
            # RESET: музыка/CG не меняются
            voice "ch3.3_s_020"
            s "Is there something in there I'm not supposed to touch?"

            voice "ch3.3_si_004"
            si "N-no, that's not it at all~"

            voice "ch3.3_s_021"
            s "Then I'll…"

            # [BGM stop=1000], пауза, [EVENT_CG +218] (crossfade), [BGM play=+30] → t29

            $ dissolve_fx("si_bag_2", type="cg", new_music="t29", music_fadein=0.0, restart_music=True)


            voice "ch3.3_si_005"
            si "N-no! I said no — stooop!?"

            # [好感度] シエスタ -10
            $ update_sympathy(-10, char_key="siesta")

            voice "ch3.3_s_022"
            s "W-wait, Siesta… W-what's wrong?"

            voice "ch3.3_si_006"
            si "Please, just trust me for now and don't ask questions. I promise you won't regret it, Saito-san."

            jump ch3_1306

        "Did I do something to offend you?{#ch3_m1302b}":
            # ==== SCENE 1304 ====
            # RESET: музыка/CG не меняются
            voice "ch3.3_s_023"
            s "Did I do something to offend you?"

            # [EVENT_CG +218]
            $ dissolve_fx("si_bag_2", type="cg")

            voice "ch3.3_si_007"
            si "N-no, you didn't! Not at all!"

            # [好感度] シエスタ +10
            $ update_sympathy(10, char_key="siesta")

            voice "ch3.3_s_024"
            s "Then let me carry that for you…"

            voice "ch3.3_si_008"
            si "I-I told you, you can't! I was asked to do this myself…"

            voice "ch3.3_si_009"
            si "If they find out I let you help me, Saito-san, I'll get in trouble."

            voice "ch3.3_s_025"
            s "O-oh, so that's why…"

            jump ch3_1306

        "Are you working out or something?{#ch3_m1302c}":
            # ==== SCENE 1305 ====
            # RESET: музыка/CG не меняются
            voice "ch3.3_s_026"
            s "Are you working out or something?"

            voice "ch3.3_si_010"
            si "Well, in a way… A maid's job comes down to stamina, so this is how I keep in shape, day after day…"

            voice "ch3.3_s_027"
            s "You're kidding."

            # [EVENT_CG +218]
            $ dissolve_fx("si_bag_2", type="cg")

            voice "ch3.3_si_011"
            si "Yes."

            voice "ch3.3_s_028"
            s "I don't know what you're so shy about, but I'm going to help you."

            voice "ch3.3_si_012"
            si "Um, Saito-san — I really don't need any help…"

            jump ch3_1306

label ch3_1306:
    # ==== SCENE 1306 ====
    # [BGM play=+30] → t29 (ветка a: уже играет — канонический перезапуск;
    # ветки b/c: смена t6 → t29), [EVENT_CG +218] уже показан во всех ветках
    $ play_bgm("t29", fadein=1.0)

    voice "ch3.3_si_013"
    si "A-anyway, I can manage this much on my own!"

    voice "ch3.3_s_029"
    s "Well, if you insist, Siesta, I'll stay out of it…"

    voice "ch3.3_si_014"
    si "Well then, I'll be going, Saito-san."

    voice "ch3.3_s_030"
    s "Ah, right…"

    # [EVENT_CG hide][BG stage image=+14] hallway → смена CG на фон
    $ fade_fx("hallway")
    $ show_sprites("s 1 sad")

    voice "ch3.3_s_031"
    s "She says that, but she's unsteady on her feet… Is she really going to be okay?"

    # [BGM stop=1000], спрайты/фон скрываются → карта
    stop music fadeout 1.0
    $ ch3_2_visited.add("siesta_hallway")
    return

label classroom_ch3_3:
    # ==== SCENE 1307 ====
    # [BG stage image=+23] classroom, [BGM play=+8] → t7
    $ fade_fx("classroom", new_music="t7")
    $ show_sprites("s 1")

    voice "ch3.3_s_032"
    s "Now what should I do…?{#ch3.3_s_032}"

    # [lay5 x=224][lay6 +676] → k 1
    $ show_sprites(("k 1", "s 1"))

    voice "ch3.3_k_001"
    k "My, Darling. All alone right now?"

    # [好感度] キュルケ +20
    $ update_sympathy(20, char_key="kirche")

    voice "ch3.3_s_033"
    s "Ah, Kirche… Louise up and vanished the moment class ended…"

    # [lay6 +678]
    $ show_sprites(("k 1 happy", "s 1"))

    voice "ch3.3_k_002"
    k "I see, I see. …So that means my Darling's free right now, doesn't it?"

    # [lay5 +423]
    $ show_sprites(("k 1 happy", "s 3"))

    voice "ch3.3_s_034"
    s "Well, I guess so."

    # [lay6 +709]
    $ show_sprites(("k 4", "s 3"))

    voice "ch3.3_k_003"
    k "Well, now's my chance! Why don't you and I… Hm?"

    # [lay5 +390]
    $ show_sprites(("k 4", "s 1"))

    voice "ch3.3_s_035"
    s "What's wrong, Kirche? Why are you staring at me all of a sudden…?"

    # [lay6 +676]
    $ show_sprites(("k 1", "s 1"))

    voice "ch3.3_k_004"
    k "Wait. Would you let me read your fortune, Darling?"

    # [lay5 +429]
    $ show_sprites(("k 1", "s 3 sad"))

    voice "ch3.3_s_036"
    s "Y-yeah… I don't mind…"

    k "…{#ch3.3_k_v01}"

    # [lay6 +682]
    $ show_sprites(("k 1 sad", "s 3 sad"))

    voice "ch3.3_k_005"
    k "…I see it now. Saito, trouble with women is written all over your face."

    # [lay5 +396]
    $ show_sprites(("k 1 sad", "s 1 sad"))

    voice "ch3.3_s_037"
    s "Trouble with women? That never happens to me… Wait, yes it does…"

    # [lay6 +715]
    $ show_sprites(("k 4 sad", "s 1 sad"))

    voice "ch3.3_k_006"
    k "Hmm… Could it be even worse than usual?"

    # [lay5 +394]
    $ show_sprites(("k 4 sad", "s 1 angry"))

    voice "ch3.3_s_038"
    s "Wait, seriously? What do you mean, worse than usual?"

    # [lay6 +676]
    $ show_sprites(("k 1", "s 1 angry"))

    voice "ch3.3_k_007"
    k "Even I can't tell you the details. But I'd watch my step around the girls in your life if I were you."

    voice "ch3.3_k_008"
    k "One of them must be behind it. Anyone come to mind, Darling?"

    # [lay5 +429]
    $ show_sprites(("k 1", "s 3 sad"))

    voice "ch3.3_s_039"
    s "Anyone come to mind…? Let's see…"

    # ==== CHOICE (scene 1307) ====
    # select: 1308 / 1309 / 1310 → все ветки сходятся в ch3_1311
    menu:
        "I guess it all comes back to Louise?{#ch3_m1307a}":
            # ==== SCENE 1308 ====
            # RESET: фон/музыка/спрайты не меняются
            # [lay5 +390]
            $ show_sprites(("k 1", "s 1"))

            voice "ch3.3_s_040"
            s "I guess it all comes back to Louise?"

            # [lay6 +711]
            $ show_sprites(("k 4 happy", "s 1"))

            voice "ch3.3_k_009"
            k "Oh, so you think so too, Darling."

            $ update_sympathy(10, char_key="kirche")
            $ tndl(-30)

            # [lay5 +396]
            $ show_sprites(("k 4 happy", "s 1 sad"))

            voice "ch3.3_s_041"
            s "Well, she's always calling me a stupid dog and punishing me…"

            # [lay5 +429]
            $ show_sprites(("k 4 happy", "s 3 sad"))

            voice "ch3.3_s_042"
            s "I wonder what punishment would be worse than that…"

            # [lay5 +396]
            $ show_sprites(("k 4 happy", "s 1 sad"))

            voice "ch3.3_s_043"
            s "Brrr… I'm starting to get scared."

            jump ch3_1311

        "Maybe Siesta's the one who sets it all off?{#ch3_m1307b}":
            # ==== SCENE 1309 ====
            # RESET: фон/музыка/спрайты не меняются
            # [lay5 +390]
            $ show_sprites(("k 1", "s 1"))

            voice "ch3.3_s_044"
            s "Maybe Siesta's the one who sets it all off?"

            # [lay6 +715]
            $ show_sprites(("k 4 sad", "s 1"))

            voice "ch3.3_k_010"
            k "My, how unexpected… What about the maid?"

            # [lay5 +423]
            $ show_sprites(("k 4 sad", "s 3"))

            voice "ch3.3_s_045"
            s "Well, it's not like Siesta's done anything wrong…"

            # [lay5 +396]
            $ show_sprites(("k 4 sad", "s 1 sad"))

            voice "ch3.3_s_046"
            s "It's just — when Louise and Siesta are in the same room, I don't know, I get all uneasy."

            # [lay6 +676]
            $ show_sprites(("k 1", "s 1 sad"))

            voice "ch3.3_k_011"
            k "Oh, I can see why you'd be uneasy. For all sorts of reasons…"

            # [lay5 +390]
            $ show_sprites(("k 1", "s 1"))

            voice "ch3.3_s_047"
            s "Hm? Did you say something?{#ch3.3_s_047}"

            # [lay6 +711]
            $ show_sprites(("k 4 happy", "s 1"))

            voice "ch3.3_k_012"
            k "Mm-mm, nothing at all."

            jump ch3_1311

        "Kirche, by any chance?{#ch3_m1307c}":
            # ==== SCENE 1310 ====
            # RESET: фон/музыка/спрайты не меняются
            # [lay5 +390]
            $ show_sprites(("k 1", "s 1"))

            voice "ch3.3_s_048"
            s "Could it be you, Kirche?"

            # [lay6 +680]
            $ show_sprites(("k 1 angry", "s 1"))

            voice "ch3.3_k_013"
            k "How could it be my fault? I might just lose my temper, Darling, even with you!"

            $ update_sympathy(-10, char_key="kirche")
            $ tndl(30)

            # [lay5 +423]
            $ show_sprites(("k 1 angry", "s 3"))

            voice "ch3.3_s_049"
            s "Just kidding, just kidding."

            # [lay6 +717]
            $ show_sprites(("k 4 shy", "s 3"))

            voice "ch3.3_k_014"
            k "Keep that up and I'll give you some real trouble with women. Then you won't be laughing."

            # [lay5 +396]
            $ show_sprites(("k 4 shy", "s 1 sad"))

            voice "ch3.3_s_050"
            s "Uh, I'd be in trouble then… I think."

            jump ch3_1311

label ch3_1311:
    # ==== SCENE 1311 ====
    # RESET: (lay5 +396)[lay6 +711] — расхождение веток, показываем явно
    $ show_sprites(("k 4 happy", "s 1 sad"))

    # [lay6 +709]
    $ show_sprites(("k 4", "s 1 sad"))

    voice "ch3.3_k_015"
    k "An-y-way! Whoever it is, you'd better be careful around women, okay?"

    voice "ch3.3_s_051"
    s "You really think I should?"

    # [lay6 +676]
    $ show_sprites(("k 1", "s 1 sad"))

    voice "ch3.3_k_016"
    k "I can tell even without a proper reading — this could be pretty bad."

    # [lay5 +429]
    $ show_sprites(("k 1", "s 3 sad"))

    voice "ch3.3_s_052"
    s "Yeah, I'll be careful…"

    th "But how am I supposed to do that?"

    # [BGM stop=1000], спрайты/фон скрываются → карта
    stop music fadeout 1.0
    $ ch3_2_visited.add("classroom")
    return

label courtyard_ch3_3:
    # ==== SCENE 1312 ====
    # [BG stage image=+26] yard, [BGM play=+9] → t8
    $ fade_fx("yard", new_music="t8")

    voice "ch3.3_s_053"
    s "I stepped out into the courtyard, but… No sign of Louise."

    voice "ch3.3_s_054"
    s "…Hm? Is that Tabitha over there?"

    # [LAYER lay0 +588] → t 1
    $ show_sprites("t 1")

    t "…{#ch3.3_t_v01}"

    # [好感度] タバサ +30
    $ update_sympathy(30, char_key="tabitha")

    # [lay0 x=-96][lay5 +392]
    $ show_sprites(("t 1", "s 1 happy"))

    voice "ch3.3_s_055"
    s "H-hi…"

    t "…{#ch3.3_t_v02}"

    # [lay5 +396]
    $ show_sprites(("t 1", "s 1 sad"))

    th "No reaction… Come on, now's no time to chicken out."

    # [lay5 +390]
    $ show_sprites(("t 1", "s 1"))

    voice "ch3.3_s_056"
    s "Maybe you can help me… Have you seen Louise around here?"

    # [lay0 +621]
    $ show_sprites(("t 4", "s 1"))

    t "…{#ch3.3_t_v03}"

    # [lay5 +429]
    $ show_sprites(("t 4", "s 3 sad"))

    voice "ch3.3_s_057"
    s "Um, Tabitha-san? Could it be…"

    # ==== CHOICE (scene 1312) ====
    # select: 1313 / 1314 / 1315 → все ветки сходятся в ch3_1316
    menu:
        "Do you hate me?{#ch3_m1312a}":
            # ==== SCENE 1313 ====
            # RESET: фон/музыка/спрайты не меняются
            voice "ch3.3_s_058"
            s "Do you hate me?"

            # [lay0 +588]
            $ show_sprites(("t 1", "s 3 sad"))

            t "…{#ch3.3_t_v04}"

            $ update_sympathy(15, char_key="tabitha")
            $ tndl(-30)

            jump ch3_1316

        "Have you really not seen Louise?{#ch3_m1312b}":
            # ==== SCENE 1314 ====
            # RESET: фон/музыка/спрайты не меняются
            # [lay5 +396]
            $ show_sprites(("t 4", "s 1 sad"))

            voice "ch3.3_s_059"
            s "Have you really not seen Louise?"

            # [lay0 +592]
            $ show_sprites(("t 1 angry", "s 1 sad"))

            voice "ch3.3_t_001"
            t "…I haven't."

            $ update_sympathy(-15, char_key="tabitha")
            $ tndl(30)

            # [lay5 +429]
            $ show_sprites(("t 1 angry", "s 3 sad"))

            voice "ch3.3_s_060"
            s "I-I see…{#ellip_008_b}"

            jump ch3_1316

        "Are you busy reading?{#ch3_m1312c}":
            # ==== SCENE 1315 ====
            # RESET: фон/музыка/спрайты не меняются
            # [lay5 +396]
            $ show_sprites(("t 4", "s 1 sad"))

            voice "ch3.3_s_061"
            s "Are you busy reading?"

            voice "ch3.3_t_002"
            t "…Very."

            # [lay5 +429]
            $ show_sprites(("t 4", "s 3 sad"))

            voice "ch3.3_s_062"
            s "I see. My apologies, then."

            jump ch3_1316

label ch3_1316:
    # ==== SCENE 1316 ====
    # RESET: (lay5 +429)[lay0 +588] — расхождение веток, показываем явно
    $ show_sprites(("t 1", "s 3 sad"))

    # [lay5 +390]
    $ show_sprites(("t 1", "s 1"))

    voice "ch3.3_s_063"
    s "Well then, I'd better not interrupt your reading — I'll be going."

    voice "ch3.3_t_003"
    t "…Louise hasn't been here."

    # [lay0 hide][lay5 +423]
    $ show_sprites("s 3")

    voice "ch3.3_s_064"
    s "Sh-she hasn't? Thanks for letting me know."

    # [lay5 +396]
    $ show_sprites("s 1 sad")

    th "Tabitha seems kind of upset… Did I do something to annoy her?"

    # [BGM stop=1000], спрайты/фон скрываются → карта
    stop music fadeout 1.0
    $ ch3_2_visited.add("courtyard")
    return

label l_room_ch3_3:
    # ==== SCENE 1317 ====
    # [BG stage image=+10] louise_room, [BGM play=+11] → t10
    $ fade_fx("louise_room", new_music="t10")
    $ show_sprites("s 1 sad")

    voice "ch3.3_s_065"
    s "Maybe she's come back here… Nope, I didn't think so."

    # [lay5 x=224][lay7 +975] → ha 3 happy
    $ show_sprites(("ha 3 happy", "s 1 sad"))

    voice "ch3.3_ha_001"
    ha "Ah, Hiraga-kun!"

    # [好感度] ハルナ +20
    $ update_sympathy(20, char_key="haruna")

    # [lay5 +390]
    $ show_sprites(("ha 3 happy", "s 1"))

    voice "ch3.3_s_066"
    s "Sorry, Haruna. Looks like I woke you up."

    # [lay7 +973]
    $ show_sprites(("ha 3", "s 1"))

    voice "ch3.3_ha_002"
    ha "No, you didn't. I was just thinking I might be well enough to get up now."

    # [lay5 +396]
    $ show_sprites(("ha 3", "s 1 sad"))

    voice "ch3.3_s_067"
    s "No way. You need to stay in bed until you're better."

    # [lay7 +979]
    $ show_sprites(("ha 3 sad", "s 1 sad"))

    voice "ch3.3_ha_003"
    ha "But…{#ch3.3_ha_003}"

    # [lay5 +390]
    $ show_sprites(("ha 3 sad", "s 1"))

    voice "ch3.3_s_068"
    s "Here, you can't just go to the hospital, take some medicine and be done with it."

    voice "ch3.3_ha_004"
    ha "R-right…{#ch3.3_ha_004}"

    # [lay5 +429]
    $ show_sprites(("ha 3 sad", "s 3 sad"))

    voice "ch3.3_s_069"
    s "I once got seriously hurt in a duel."

    # [lay7 +973]
    $ show_sprites(("ha 3", "s 3 sad"))

    voice "ch3.3_ha_005"
    ha "What, you fight duels, Hiraga-kun? I never would've guessed…"

    # [lay5 +390]
    $ show_sprites(("ha 3", "s 1"))

    voice "ch3.3_s_070"
    s "I'll spare my opponent the embarrassment of naming him. I did win, but I took a real beating."

    voice "ch3.3_s_071"
    s "Louise had to buy a special potion for the healing spell. I put her through a lot."

    # [lay7 +979][lay5 +429]
    $ show_sprites(("ha 3 sad", "s 3 sad"))

    voice "ch3.3_s_072"
    s "And apparently that potion cost a fortune…"

    ha "…{#ch3.3_ha_v01}"

    # [lay5 +390]
    $ show_sprites(("ha 3 sad", "s 1"))

    voice "ch3.3_s_073"
    s "Hm? What's wrong, Haruna?"

    voice "ch3.3_ha_006"
    ha "…No, it's nothing. It's nothing, but…"

    # [lay5 +429]
    $ show_sprites(("ha 3 sad", "s 3 sad"))

    voice "ch3.3_s_074"
    s "Could it be… Is there something you want to say to me?"

    voice "ch3.3_ha_007"
    ha "…No.{#ch3.3_ha_007}"

    th "She looks like she wants to say something… What should I do?"

    # [lay5 +396]
    $ show_sprites(("ha 3 sad", "s 1 sad"))

    voice "ch3.3_s_075"
    s "Hey, Haruna…{#ellip_004_b}"

    # ==== CHOICE (scene 1317) ====
    # select: 1318 / 1319 / 1320 → все ветки сходятся в ch3_1321
    menu:
        "You don't have to be shy around me.{#ch3_m1317a}":
            # ==== SCENE 1318 ====
            # RESET: фон/музыка/спрайты не меняются; [lay5 +390]
            $ show_sprites(("ha 3 sad", "s 1"))

            voice "ch3.3_s_076"
            s "You don't have to be shy around me."

            # [lay7 +981] → ha 3 shy
            $ show_sprites(("ha 3 shy", "s 1"))

            ha "…{#ch3.3_ha_v02}"

            $ update_sympathy(10, char_key="haruna")
            $ tndl(-30)

            voice "ch3.3_s_077"
            s "You and I are from the same world, you know."

            # [lay7 +973]
            $ show_sprites(("ha 3", "s 1"))

            ha "…{#ch3.3_ha_v03}"

            jump ch3_1321

        "You need to rest up now, okay?{#ch3_m1317b}":
            # ==== SCENE 1319 ====
            # RESET: фон/музыка/спрайты не меняются; [lay5 +390]
            $ show_sprites(("ha 3 sad", "s 1"))

            voice "ch3.3_s_078"
            s "You need to rest up now, okay?"

            ha "…{#ch3.3_ha_v04}"

            voice "ch3.3_s_079"
            s "Even an illness like this is hard to cure here. Your health's the most precious thing you've got in this world."

            ha "…{#ch3.3_ha_v05}"

            jump ch3_1321

        "If you've got something to say, say it.{#ch3_m1317c}":
            # ==== SCENE 1320 ====
            # RESET: фон/музыка/спрайты не меняются; [lay5 +390]
            $ show_sprites(("ha 3 sad", "s 1"))

            voice "ch3.3_s_080"
            s "If you've got something to say, say it."

            ha "…{#ch3.3_ha_v06}"

            $ update_sympathy(-10, char_key="haruna")
            $ tndl(30)

            # [lay5 +396]
            $ show_sprites(("ha 3 sad", "s 1 sad"))

            voice "ch3.3_s_081"
            s "Bottling things up like that is stressful, you know? It's bad for your health."

            ha "…{#ch3.3_ha_v07}"

            jump ch3_1321

label ch3_1321:
    # ==== SCENE 1321 ====
    # RESET: (lay7 +973)[lay5 +390] — расхождение веток, показываем явно
    $ show_sprites(("ha 3", "s 1"))

    # [lay7 +979]
    $ show_sprites(("ha 3 sad", "s 1"))

    voice "ch3.3_ha_008"
    ha "I'm going to sleep…"

    voice "ch3.3_s_082"
    s "…Oh, okay. See you later, then."

    # [BGM stop=1000], спрайты/фон скрываются → карта
    stop music fadeout 1.0
    $ ch3_2_visited.add("l_room")
    return
