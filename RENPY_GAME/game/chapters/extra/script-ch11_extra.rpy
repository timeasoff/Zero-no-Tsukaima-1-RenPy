# Глава 11, extra-сцены 1876–1914 (источник: chapter_12_ハルナの決意.txt, extra scenes).
# Вызываются через sprite_choice (renpy.call) из сцены 471 (1876/1881/1886/1890)
# и сцены 483 (1895/1900/1905/1910). Каждая ветка заканчивается return.
# EN-база в сценарии; JA/RU — в game/tl/{japanese,russian}/ch11_x_*.rpy.
# Голоса: ch11x_<spk>_<NNN> (id в references/voice_id_map.csv).
# BGM: +32→t31, +9→t8, +22→t21, +30→t29, +7→t6, +28→t27, +17→t16, +4→t3.
# Фоны: +17→hallway_down, +23→classroom, +26→yard, +20→dining_hall,
#   +40→town_night, +38→town, +47→cafe_entrance, +85→forest,
#   +14→hallway, +43→room_bed_night, +50→theatre_entrance. Спрайты — комментарии (как в ch11_1..4).
# SE stop / BGM stop — как в эталоне; неперенесённые вызовы не изобретаются.

label ch11_x_1876:
    # ==== SCENE 1876 (廊下 — коридор, Колбер) ====
    # [BG +17] [BGM play=+32 → t31]
    $ fade_fx("hallway_down", new_music="t31")
    # [SPRITE lay5 +429]
    $ show_sprites(("s 3 sad",))
    voice "ch11x_s_001"
    s "Where's Haruna gone? Could she have left the Academy grounds?{#ch11x_s_001}"
    # [SPRITE lay9 +935]
    $ show_sprites(("c 1 sad",))
    voice "ch11x_c_001"
    c "Hmm. Not this, not that… Whatever am I to do?{#ch11x_c_001}"
    # [SPRITE lay5 +392]
    $ show_sprites(("s 1 happy",))
    voice "ch11x_s_002"
    s "That's Professor Colbert… Maybe he saw Haruna!{#ch11x_s_002}"
    voice "ch11x_s_003"
    s "Professor!{#ch11x_s_003}"
    # [SPRITE lay9 +929]
    $ show_sprites(("c 1", "s 1 happy"))
    voice "ch11x_c_002"
    c "Oh, good morning, Saito. What's wrong? You're in quite a hurry.{#ch11x_c_002}"
    # [SPRITE lay5 +396]
    $ show_sprites(("c 1", "s 1 sad"))
    voice "ch11x_s_004"
    s "D-Did you see Haruna?{#ch11x_s_004}"
    voice "ch11x_c_003"
    c "Haruna? No, I haven't seen her. Did something happen to her?{#ch11x_c_003}"
    voice "ch11x_s_005"
    s "Apparently, no one's seen her since this morning…{#ch11x_s_005}"
    voice "ch11x_s_006"
    s "And… she seemed to be worrying about that troupe offer…{#ch11x_s_006}"
    # [SPRITE lay9 +935]
    $ show_sprites(("c 1 sad", "s 1 sad"))
    voice "ch11x_c_004"
    c "Hmm, I see. That is worrying.{#ch11x_c_004}"
    voice "ch11x_s_007"
    s "Professor… what should I do about Haruna?{#ch11x_s_007}"
    # [SPRITE lay9 +929]
    $ show_sprites(("c 1", "s 1 sad"))
    voice "ch11x_c_005"
    c "Let me ask you instead. What do you think she should do, Saito?{#ch11x_c_005}"
    voice "ch11x_s_008"
    s "W-well…{#ch11x_s_008}"
    # 【選択肢】 → 1877 / 1878 / 1879
    menu:
        "Let Haruna decide.{#ch11x_c_1876_1}":
            jump ch11_x_1877
        "Should I ask Haruna to stay?{#ch11x_c_1876_2}":
            jump ch11_x_1878
        "…I don't know.{#ch11x_c_1876_3}":
            jump ch11_x_1879
    return

label ch11_x_1877:
    # ==== SCENE 1877 ====
    $ show_sprites(("c 1", "s 1 sad"))
    voice "ch11x_s_009"
    s "I… I think we should let Haruna decide.{#ch11x_s_009}"
    $ tndl(30)
    jump ch11_x_1880

label ch11_x_1878:
    # ==== SCENE 1878 ====
    $ show_sprites(("c 1", "s 1 sad"))
    voice "ch11x_s_010"
    s "I want to stop her. But…{#ch11x_s_010}"
    $ tndl(-30)
    jump ch11_x_1880

label ch11_x_1879:
    # ==== SCENE 1879 ====
    $ show_sprites(("c 1", "s 1 sad"))
    voice "ch11x_s_011"
    s "I don't know.{#ch11x_s_011}"
    voice "ch11x_s_012"
    s "The troupe sounds like a good opportunity, but I'll miss her if she leaves the academy… I know it's selfish.{#ch11x_s_012}"
    jump ch11_x_1880

label ch11_x_1880:
    # ==== SCENE 1880 ====
    $ show_sprites(("c 1", "s 1 sad"))
    voice "ch11x_c_006"
    c "Then tell her what's in your heart, Saito.{#ch11x_c_006}"
    voice "ch11x_c_007"
    c "You may feel you're imposing on her, but sincere words have a power all their own.{#ch11x_c_007}"
    voice "ch11x_c_008"
    c "Though speaking from the heart is itself very difficult.{#ch11x_c_008}"
    voice "ch11x_s_013"
    s "Professor…{#ch11x_s_013}"
    voice "ch11x_c_009"
    c "In other words, conveying your feelings without being misunderstood is immensely difficult—in a sense, its effect could be called magical.{#ch11x_c_009}"
    voice "ch11x_c_010"
    c "After all, magic itself requires words in the form of an incantation, and in that sense…{#ch11x_c_010}"
    $ show_sprites(("c 1 angry", "s 1 sad"))
    voice "ch11x_c_011"
    c "We must study 'the power of words' not as a metaphor, but in its literal sense…{#ch11x_c_011}"
    th "Ugh, the lecture's started! I have to wrap this up…{#ch11x_s_014}"
    $ show_sprites(("c 1 angry", "s 3 sad"))
    voice "ch11x_c_012"
    c "And, at the risk of being misunderstood, I would go further…{#ch11x_c_012}"
    $ show_sprites(("c 1 angry", "s 3 happy"))
    voice "ch11x_s_015"
    s "P-Professor, sorry. I have to find Haruna quickly!{#ch11x_s_015}"
    $ show_sprites(("c 1", "s 3 happy"))
    voice "ch11x_c_013"
    c "Oh, right. I beg your pardon.{#ch11x_c_013}"
    voice "ch11x_c_014"
    c "A bad habit of mine. I'll look for Haruna too.{#ch11x_c_014}"
    $ show_sprites(("c 1", "s 1"))
    voice "ch11x_s_016"
    s "Thank you, Professor! I'll check elsewhere!{#ch11x_s_016}"
    stop se1
    stop music fadeout 1.0
    return

label ch11_x_1881:
    # ==== SCENE 1881 (教室 — класс, Табита) ====
    # [BG +23] [BGM play=+9 → t8]
    $ fade_fx("classroom", new_music="t8")
    # [SPRITE lay5 +396]
    $ show_sprites(("s 1 sad",))
    voice "ch11x_s_017"
    s "Haruna…? Doesn't look like she's here.{#ch11x_s_017}"
    # [LAYER lay0 +588]
    $ show_sprites(("t 1", "s 1 sad"))
    voice "ch11x_t_001"
    t "What's wrong?{#ch11x_t_001}"
    $ show_sprites(("t 1", "s 1 angry"))
    voice "ch11x_s_018"
    s "Tabitha! Have you seen Haruna?{#ch11x_s_018}"
    voice "ch11x_t_002"
    t "No.{#ch11x_t_002}"
    voice "ch11x_t_003"
    t "Something happen?{#ch11x_t_003}"
    $ show_sprites(("t 1", "s 1 sad"))
    voice "ch11x_s_019"
    s "Siesta says she's been missing since morning.{#ch11x_s_019}"
    voice "ch11x_s_020"
    s "She seemed so troubled by the offer to join the troupe, too… I'm worried about her.{#ch11x_s_020}"
    voice "ch11x_t_004"
    t "I see.{#ch11x_t_004}"
    voice "ch11x_s_021"
    s "…{#ch11x_s_021}"
    voice "ch11x_s_022"
    s "Say, Tabitha… what should I do?{#ch11x_s_022}"
    voice "ch11x_t_005"
    t "Decide for yourself.{#ch11x_t_005}"
    $ show_sprites(("t 1", "s 3 sad"))
    voice "ch11x_s_023"
    s "B-but…{#ch11x_s_023}"
    voice "ch11x_s_024"
    s "…{#ch11x_s_024}"
    # 【選択肢】 → 1882 / 1883 / 1884
    menu:
        "Thank you.{#ch11x_c_1881_1}":
            jump ch11_x_1882
        "Isn't that a bit cold?{#ch11x_c_1881_2}":
            jump ch11_x_1883
        "…It's not that easy.{#ch11x_c_1881_3}":
            jump ch11_x_1884
    return

label ch11_x_1882:
    $ show_sprites(("t 1", "s 1"))
    voice "ch11x_s_025"
    s "I see… You're right, Tabitha.{#ch11x_s_025}"
    voice "ch11x_s_026"
    s "If I don't decide for myself, I'll only regret it, whatever happens. And it wouldn't be fair to Haruna.{#ch11x_s_026}"
    $ tndl(30)
    voice "ch11x_s_027"
    s "That settles it for me… Thanks.{#ch11x_s_027}"
    voice "ch11x_t_006"
    t "It's nothing.{#ch11x_t_006}"
    jump ch11_x_1885

label ch11_x_1883:
    $ show_sprites(("t 1", "s 3 angry"))
    voice "ch11x_s_028"
    s "Tabitha, isn't that cold? Couldn't you be a little more sympathetic…?{#ch11x_s_028}"
    $ tndl(-30)
    voice "ch11x_t_007"
    t "It's easy for me to give an answer. It's not my problem, after all.{#ch11x_t_007}"
    voice "ch11x_t_008"
    t "But would you be happy with that? Just doing what I tell you?{#ch11x_t_008}"
    $ show_sprites(("t 1", "s 3 sad"))
    voice "ch11x_s_029"
    s "…{#ch11x_s_029}"
    voice "ch11x_t_009"
    t "So… decide for yourself.{#ch11x_t_009}"
    $ show_sprites(("t 1", "s 1"))
    voice "ch11x_s_030"
    s "You're right. Sorry, Tabitha.{#ch11x_s_030}"
    jump ch11_x_1885

label ch11_x_1884:
    $ show_sprites(("t 1", "s 1 sad"))
    voice "ch11x_s_031"
    s "B-but whenever I think about Haruna, I start having second thoughts.{#ch11x_s_031}"
    voice "ch11x_t_010"
    t "Don't confuse indecision with kindness.{#ch11x_t_010}"
    voice "ch11x_s_032"
    s "I know, but…{#ch11x_s_032}"
    jump ch11_x_1885

label ch11_x_1885:
    $ show_sprites(("t 1", "s 1"))
    voice "ch11x_s_033"
    s "W-Well, I'll go back to searching…{#ch11x_s_033}"
    voice "ch11x_s_034"
    s "If you see Haruna, let me know, Tabitha!{#ch11x_s_034}"
    t "…{#ch11x_t_011}"
    voice "ch11x_t_012"
    t "Good luck.{#ch11x_t_012}"
    stop se1
    stop music fadeout 1.0
    return

label ch11_x_1886:
    # ==== SCENE 1886 (中庭 — двор, Гиш и Монморанси) ====
    # [BG +26] [BGM play=+22 → t21]
    $ fade_fx("yard", new_music="t21")
    # [SPRITE lay5 +396]
    $ show_sprites(("s 1 sad",))
    voice "ch11x_s_035"
    s "Haruna…? Doesn't look like she's here.{#ch11x_s_035}"
    # [SPRITE lay3 +852] [SPRITE lay4 +568]
    th "Guiche and Monmon!{#ch11x_s_036}"
    $ show_sprites(("m 1", "g 2 happy"))
    voice "ch11x_g_001"
    g "Ah, Montmorency. My beloved. My goddess…{#ch11x_g_001}"
    voice "ch11x_g_002"
    g "You're my everything. No one comes before you.{#ch11x_g_002}"
    voice "ch11x_g_003"
    g "I love you. I love you, Montmorency.{#ch11x_g_003}"
    $ show_sprites(("m 1 sad", "g 2 happy"))
    voice "ch11x_m_001"
    m "Yes, yes. That's all you ever say, Guiche.{#ch11x_m_001}"
    $ show_sprites(("m 1 shy", "g 2 happy"))
    voice "ch11x_m_002"
    m "And the trouble is, those sweet nothings still sound so lovely…{#ch11x_m_002}"
    $ show_sprites(("s 3 angry",))
    voice "ch11x_s_037"
    s "Uh, sorry to spoil the moment…{#ch11x_s_037}"
    # [BGM stop] [BGM play=+30 → t29]
    stop music fadeout 1.0
    pause(1.0)
    $ play_bgm("t29", fadein=1.0)
    voice "ch11x_s_038"
    s "Did either of you see Haruna?{#ch11x_s_038}"
    $ show_sprites(("m 1", "g 1 angry"))
    voice "ch11x_g_004"
    g "Whoa!{#ch11x_g_004}"
    voice "ch11x_g_005"
    g "I say, would you kindly refrain from interrupting our tête-à-tête?{#ch11x_g_005}"
    $ show_sprites(("m 1 angry", "g 1 angry"))
    voice "ch11x_m_003"
    m "You're looking for Haruna? Did something happen to her?{#ch11x_m_003}"
    $ show_sprites(("m 1 angry", "s 3 sad"))
    voice "ch11x_s_039"
    s "She's been missing since morning. Siesta's beside herself with worry.{#ch11x_s_039}"
    $ show_sprites(("m 1 sad", "s 3 sad"))
    voice "ch11x_m_004"
    m "I haven't seen her, but…{#ch11x_m_004}"
    $ show_sprites(("g 1 sad", "s 3 sad"))
    voice "ch11x_g_006"
    g "N-Nor have I.{#ch11x_g_006}"
    voice "ch11x_s_040"
    s "I see. Not here either…{#ch11x_s_040}"
    $ show_sprites(("g 2 angry", "s 3 sad"))
    voice "ch11x_g_007"
    g "…More to the point, do you realize what position you're in right now?{#ch11x_g_007}"
    $ show_sprites(("g 2 angry", "s 1 sad"))
    voice "ch11x_s_041"
    s "Position? Well, thinking about Haruna, I don't know what to do…{#ch11x_s_041}"
    $ show_sprites(("g 1 angry", "s 1 sad"))
    voice "ch11x_g_008"
    g "That's not what I mean! You're the third wheel here. Montmorency and I were having a tender moment!{#ch11x_g_008}"
    voice "ch11x_s_042"
    s "I see.{#ch11x_s_042}"
    # 【選択肢】 → 1887 / 1888
    menu:
        "Help me look for Haruna.{#ch11x_c_1886_1}":
            jump ch11_x_1887
        "Sorry to interrupt…{#ch11x_c_1886_2}":
            jump ch11_x_1888
    return

label ch11_x_1887:
    $ show_sprites(("g 1 angry", "s 3 happy"))
    voice "ch11x_s_043"
    s "Since I'm interrupting anyway, won't you help me look for Haruna?{#ch11x_s_043}"
    $ show_sprites(("m 1", "s 3 happy"))
    voice "ch11x_m_005"
    m "Yes, let's join the search. The more of us there are, the better.{#ch11x_m_005}"
    $ show_sprites(("m 1", "s 3 sad"))
    voice "ch11x_s_044"
    s "R-Really?{#ch11x_s_044}"
    voice "ch11x_m_006"
    m "She's a girl we know, commoner or not. What do you say, Guiche?{#ch11x_m_006}"
    $ show_sprites(("m 1", "g 2 sad"))
    voice "ch11x_g_009"
    g "U-Um…{#ch11x_g_009}"
    $ show_sprites(("m 4 sad", "g 2 sad"))
    voice "ch11x_m_007"
    m "Oh? How heartless of you, Guiche.{#ch11x_m_007}"
    $ show_sprites(("m 4 sad", "g 1 sad"))
    voice "ch11x_g_010"
    g "O-Okay. I'll go too.{#ch11x_g_010}"
    jump ch11_x_1889

label ch11_x_1888:
    $ show_sprites(("g 1 angry", "s 3 sad"))
    voice "ch11x_s_045"
    s "…{#ch11x_s_045}"
    $ show_sprites(("g 1 angry", "s 3 angry"))
    voice "ch11x_s_046"
    s "W-well, sorry to interrupt…{#ch11x_s_046}"
    $ show_sprites(("m 4 angry", "s 3 angry"))
    voice "ch11x_m_008"
    m "Hey, don't go out of your way on our account! You're making it sound like Guiche and I were on a secret date!{#ch11x_m_008}"
    $ show_sprites(("m 4 angry", "s 3 sad"))
    voice "ch11x_s_047"
    s "Huh? It wasn't?{#ch11x_s_047}"
    voice "ch11x_m_009"
    m "Absolutely not! Are all commoners this dim?!{#ch11x_m_009}"
    $ show_sprites(("m 4 angry", "g 2 happy"))
    voice "ch11x_g_011"
    g "Well then, Montmorency, shall we pick up where we left off…?{#ch11x_g_011}"
    $ show_sprites(("m 1 angry", "g 2 happy"))
    voice "ch11x_m_010"
    m "Guiche! Are you even listening?! Honestly, why did I…?{#ch11x_m_010}"
    $ show_sprites(("m 1", "g 2 happy"))
    voice "ch11x_m_011"
    m "I'm going to look for Haruna. Come along, Guiche. We can whisper sweet nothings anytime, can't we?{#ch11x_m_011}"
    $ show_sprites(("m 1", "g 1 sad"))
    voice "ch11x_g_012"
    g "Huh! W-Wait for me, Montmorency! I'll come too!{#ch11x_g_012}"
    jump ch11_x_1889

label ch11_x_1889:
    # ==== SCENE 1889 ====
    th "I'll keep looking a bit longer…{#ch11x_s_048}"
    stop se1
    stop music fadeout 1.0
    return

label ch11_x_1890:
    # ==== SCENE 1890 (食堂 — столовая, Сиеста) ====
    # [BG +14] [BGM play=+7 → t6]
    $ fade_fx("hallway", new_music="t6")
    $ show_sprites(("s 1 sad",))
    voice "ch11x_s_049"
    s "Maybe she's in the dining hall?{#ch11x_s_049}"
    # [BG +20]
    $ fade_fx("dining_hall")
    $ show_sprites(("si 1 sad",))
    voice "ch11x_s_050"
    s "No luck. Only Siesta.{#ch11x_s_050}"
    $ show_sprites(("si 1 angry", "s 1 sad"))
    voice "ch11x_si_001"
    si "Saito-san! Haruna-san…?{#ch11x_si_001}"
    voice "ch11x_s_051"
    s "No, not yet. How about you, Siesta?{#ch11x_s_051}"
    $ show_sprites(("si 1 sad", "s 1 sad"))
    voice "ch11x_si_002"
    si "No. I thought she might be here, so I came to check.{#ch11x_si_002}"
    voice "ch11x_si_003"
    si "Oh, I hope she's safe…{#ch11x_si_003}"
    # 【選択肢】 → 1891 / 1892 / 1893
    menu:
        "She's fine.{#ch11x_c_1890_1}":
            jump ch11_x_1891
        "I hope she hasn't given in to despair.{#ch11x_c_1890_2}":
            jump ch11_x_1892
        "She'll come back when she's hungry.{#ch11x_c_1890_3}":
            jump ch11_x_1893
    return

label ch11_x_1891:
    $ show_sprites(("si 1 sad", "s 3 happy"))
    voice "ch11x_s_052"
    s "She's fine, I'm sure! Don't worry.{#ch11x_s_052}"
    voice "ch11x_si_004"
    si "Saito-san…{#ch11x_si_004}"
    $ show_sprites(("si 1 sad", "s 1"))
    voice "ch11x_s_053"
    s "Someone else might have found her already…{#ch11x_s_053}"
    voice "ch11x_s_054"
    s "Really, there's no need to worry!{#ch11x_s_054}"
    jump ch11_x_1894

label ch11_x_1892:
    $ show_sprites(("si 1 sad", "s 3 sad"))
    voice "ch11x_s_055"
    s "…I just hope Haruna hasn't given in to despair.{#ch11x_s_055}"
    $ show_sprites(("si 1 angry", "s 3 sad"))
    voice "ch11x_si_005"
    si "Saito-san, it's all right!{#ch11x_si_005}"
    voice "ch11x_si_006"
    si "If you don't believe in Haruna-san, who will?!{#ch11x_si_006}"
    $ show_sprites(("si 1 angry", "s 1"))
    voice "ch11x_s_056"
    s "Y-You're right! I'm sorry!{#ch11x_s_056}"
    jump ch11_x_1894

label ch11_x_1893:
    $ show_sprites(("si 1 sad", "s 1"))
    voice "ch11x_s_057"
    s "It's fine. She'll come back when she gets hungry.{#ch11x_s_057}"
    $ show_sprites(("si 1 angry", "s 1"))
    voice "ch11x_si_007"
    si "That's so irresponsible!{#ch11x_si_007}"
    voice "ch11x_si_008"
    si "It's that attitude of yours that has Haruna-san so upset!{#ch11x_si_008}"
    $ show_sprites(("si 1 angry", "s 3 sad"))
    voice "ch11x_s_058"
    s "B-But even so…{#ch11x_s_058}"
    $ show_sprites(("si 1 sad", "s 3 sad"))
    voice "ch11x_si_009"
    si "Please try to understand how she feels!{#ch11x_si_009}"
    $ show_sprites(("si 1 sad", "s 1 sad"))
    voice "ch11x_s_059"
    s "Y-Yes. I'll do my best.{#ch11x_s_059}"
    jump ch11_x_1894

label ch11_x_1894:
    $ show_sprites(("si 1 sad", "s 1"))
    voice "ch11x_s_060"
    s "Well then, I'll keep looking a bit longer.{#ch11x_s_060}"
    $ show_sprites(("si 1", "s 1"))
    voice "ch11x_si_010"
    si "Yes, I'll check elsewhere too.{#ch11x_si_010}"
    voice "ch11x_s_061"
    s "Thanks, Siesta.{#ch11x_s_061}"
    voice "ch11x_si_011"
    si "Not at all. I'm worried about Haruna-san too.{#ch11x_si_011}"
    voice "ch11x_s_062"
    s "Yeah. Haruna would be glad to hear that. Thanks.{#ch11x_s_062}"
    $ show_sprites(("si 4 happy", "s 1"))
    voice "ch11x_si_012"
    si "O-oh, it's nothing…{#ch11x_si_012}"
    voice "ch11x_s_063"
    s "See you later, then.{#ch11x_s_063}"
    $ show_sprites(("si 1", "s 1"))
    voice "ch11x_si_013"
    si "Yes.{#ch11x_si_013}"
    stop se1
    stop music fadeout 1.0
    return

label ch11_x_1895:
    # ==== SCENE 1895 (表通り — главная улица, торговец) ====
    # [BG +38] [BGM play=+28 → t27]
    $ fade_fx("town", new_music="t27")
    $ show_sprites(("ha 1 sad",))
    voice "ch11x_ha_001"
    ha "Please… someone, help me…{#ch11x_ha_001}"
    voice "ch11x_ha_002"
    ha "Someone… There! Maybe they can help!{#ch11x_ha_002}"
    $ show_sprites(("ha 4 angry",))
    voice "ch11x_ha_003"
    ha "E-Excuse me. Please, hide me!{#ch11x_ha_003}"
    voice "ch11x_merchant_001"
    merchant "Wh-who are you?!{#ch11x_merchant_001}"
    # 【選択肢】 → 1896 / 1897 / 1898
    menu:
        "I'm being chased by the bomber.{#ch11x_c_1895_1}":
            jump ch11_x_1896
        "I'm being chased by terrorists.{#ch11x_c_1895_2}":
            jump ch11_x_1897
        "We have to alert the Academy of Magic or the palace!{#ch11x_c_1895_3}":
            jump ch11_x_1898
    return

label ch11_x_1896:
    $ show_sprites(("ha 4 angry",))
    voice "ch11x_ha_004"
    ha "I'm being chased by that bomber!{#ch11x_ha_004}"
    voice "ch11x_merchant_002"
    merchant "What?! What do you mean?{#ch11x_merchant_002}"
    $ show_sprites(("ha 4 sad",))
    voice "ch11x_ha_005"
    ha "Well, you see…{#ch11x_ha_005}"
    voice "ch11x_ha_006"
    ha "I went to join a theater troupe, but it turned out their theater was the conspirators' headquarters…{#ch11x_ha_006}"
    voice "ch11x_ha_007"
    ha "And they told me I was one of them too! Then they tried some creepy magic on me… Wait…{#ch11x_ha_007}"
    jump ch11_x_1899

label ch11_x_1897:
    $ show_sprites(("ha 4 angry",))
    voice "ch11x_ha_008"
    ha "I'm being chased by terrorists!{#ch11x_ha_008}"
    voice "ch11x_merchant_003"
    merchant "T-Terrorists?{#ch11x_merchant_003}"
    voice "ch11x_ha_009"
    ha "The troupe that recruited me is some sort of front for an evil secret society, and they tried to brainwash me… Wait…{#ch11x_ha_009}"
    $ show_sprites(("ha 4 sad",))
    voice "ch11x_ha_010"
    ha "D-Don't look at me with such pity!{#ch11x_ha_010}"
    $ show_sprites(("ha 1 sad",))
    voice "ch11x_ha_011"
    ha "It's the truth!{#ch11x_ha_011}"
    jump ch11_x_1899

label ch11_x_1898:
    $ show_sprites(("ha 4 angry",))
    voice "ch11x_ha_012"
    ha "A-anyway, we need to alert someone at the Academy of Magic or the royal palace right away!{#ch11x_ha_012}"
    voice "ch11x_merchant_004"
    merchant "The p-palace?! Who in the world are you?{#ch11x_merchant_004}"
    $ show_sprites(("ha 4 sad",))
    voice "ch11x_ha_013"
    ha "Um, well…{#ch11x_ha_013}"
    voice "ch11x_merchant_005"
    merchant "If I take some girl I know nothing about to see the nobles, it'll be my head!{#ch11x_merchant_005}"
    $ show_sprites(("ha 1 sad",))
    voice "ch11x_ha_014"
    ha "No!{#ch11x_ha_014}"
    voice "ch11x_merchant_006"
    merchant "Go on, get out of here!{#ch11x_merchant_006}"
    jump ch11_x_1899

label ch11_x_1899:
    # ==== SCENE 1899 ====
    $ show_sprites(("mage",))
    voice "ch11x_mage_001"
    mage "There she is! This way!"
    $ show_sprites(("ha 4 angry",))
    voice "ch11x_ha_015"
    ha "…They found me!{#ch11x_ha_015}"
    $ show_sprites(("ha 1 sad",))
    voice "ch11x_ha_016"
    ha "W-well, bye, mister!{#ch11x_ha_016}"
    voice "ch11x_merchant_007"
    merchant "H-Hey! Who were those guys?!{#ch11x_merchant_007}"
    # [BG +38]
    $ fade_fx("town")
    $ show_sprites(("ha 4 sad",))
    voice "ch11x_ha_017"
    ha "…Haa, haa, haa.{#ch11x_ha_017}"
    voice "ch11x_ha_018"
    ha "Help me, Hiraga-kun…{#ch11x_ha_018}"
    stop se1
    stop music fadeout 1.0
    return

label ch11_x_1900:
    # ==== SCENE 1900 (裏通り — переулок) ====
    # [BG +47] [BGM play=+28 → t27]
    $ fade_fx("cafe_entrance", new_music="t27")
    $ show_sprites(("ha 1 sad",))
    voice "ch11x_ha_019"
    ha "Where… where am I? The slums?{#ch11x_ha_019}"
    voice "ch11x_ha_020"
    ha "No one's here…{#ch11x_ha_020}"
    voice "ch11x_ha_021"
    ha "Ugh, what's with all this filth? And that smell…{#ch11x_ha_021}"
    voice "ch11x_ak_001"
    ak "…No. It's too dangerous to go any farther!{#ch11x_ak_001}"
    $ show_sprites(("ha 4 angry",))
    voice "ch11x_ha_022"
    ha "…? Did I hear a voice?{#ch11x_ha_022}"
    $ show_sprites(("ha 4 sad",))
    voice "ch11x_ha_023"
    ha "Sure, going further would be dangerous, but…{#ch11x_ha_023}"
    $ show_sprites(("mage",))
    voice "ch11x_mage_002"
    mage "This way!{#ch11x_mage_002}"
    $ show_sprites(("ha 1 angry",))
    voice "ch11x_ha_024"
    ha "N-No way!{#ch11x_ha_024}"
    # 【選択肢】 → 1901 / 1902 / 1903
    menu:
        "Leave this place.{#ch11x_c_1900_1}":
            jump ch11_x_1901
        "Push forward.{#ch11x_c_1900_2}":
            jump ch11_x_1902
        "Somewhere to hide…{#ch11x_c_1900_3}":
            jump ch11_x_1903
    return

label ch11_x_1901:
    $ show_sprites(("ha 1 angry",))
    voice "ch11x_ha_025"
    ha "I-I've got to get out of here!{#ch11x_ha_025}"
    $ fade_fx("cafe_entrance", duration=2.0)
    $ show_sprites(("mage",))
    voice "ch11x_mage_003"
    mage "There she is! This way!"
    $ show_sprites(("ha 4 angry",))
    voice "ch11x_ha_026"
    ha "Why won't they give up?!{#ch11x_ha_026}"
    # null：………。 — пропущено по образцу ch11_2
    th "……… …… …{#dupmerge_0023}"
    jump ch11_x_1904

label ch11_x_1902:
    $ show_sprites(("ha 1 angry",))
    voice "ch11x_ha_027"
    ha "…I have to keep going!{#ch11x_ha_027}"
    $ show_sprites(("mage",))
    voice "ch11x_mage_004"
    mage "There! That way! After her!{#ch11x_mage_004}"
    jump ch11_x_1904

label ch11_x_1903:
    $ show_sprites(("ha 1 sad",))
    voice "ch11x_ha_028"
    ha "I have to hide somewhere!{#ch11x_ha_028}"
    voice "ch11x_ha_029"
    ha "In an alley, maybe…{#ch11x_ha_029}"
    voice "ch11x_rat_001"
    sewer_rat "Squeak.{#ch11x_rat_001}"
    voice "ch11x_ha_030"
    ha "…!{#ch11x_ha_030}"
    $ show_sprites(("ha 4 angry",))
    voice "ch11x_ha_031"
    ha "Eeeek!{#ch11x_ha_031}"
    $ show_sprites(("mage",))
    voice "ch11x_mage_005"
    mage "What was that scream?!{#ch11x_mage_005}"
    $ show_sprites(("mage", "mage"))
    voice "ch11x_mage_006"
    mage "Ah, there she is! That way! After her!{#ch11x_mage_006}"
    $ fade_fx("cafe_entrance", duration=2.0)
    $ show_sprites(("ha 1 sad",))
    voice "ch11x_ha_032"
    ha "H-how can a rat be that big?! It must've been thirty centimeters long!{#ch11x_ha_032}"
    voice "ch11x_ha_033"
    ha "I hate this place!{#ch11x_ha_033}"
    jump ch11_x_1904

label ch11_x_1904:
    # ==== SCENE 1904 (пустая) ====
    stop se1
    stop music fadeout 1.0
    return

label ch11_x_1905:
    # ==== SCENE 1905 (街道 — дорога) ====
    # [BG +85] [BGM play=+28 → t27]
    $ fade_fx("forest", new_music="t27")
    $ show_sprites(("ha 1 sad",))
    voice "ch11x_ha_034"
    ha "What a long way… How far is it to the Academy of Magic?{#ch11x_ha_034}"
    voice "ch11x_ha_035"
    ha "No buses or taxis. No motorcycles or bicycles either…{#ch11x_ha_035}"
    voice "ch11x_ha_036"
    ha "All I have are my feet… What am I going to do?{#ch11x_ha_036}"
    # 【選択肢】 → 1906 / 1907 / 1908
    menu:
        "I have to keep going.{#ch11x_c_1905_1}":
            jump ch11_x_1906
        "It's no use. I have to turn back.{#ch11x_c_1905_2}":
            jump ch11_x_1907
        "Maybe someone will come by?{#ch11x_c_1905_3}":
            jump ch11_x_1908
    return

label ch11_x_1906:
    $ show_sprites(("ha 1",))
    voice "ch11x_ha_037"
    ha "It can't be helped. I just have to keep moving forward.{#ch11x_ha_037}"
    $ show_sprites(("ha 1 angry",))
    voice "ch11x_ha_038"
    ha "Ah, is that—!{#ch11x_ha_038}"
    w "…{#dots}"
    mage "…{#dots}"
    $ show_sprites(("ha 4 sad",))
    voice "ch11x_ha_039"
    ha "Oh no! It's Weatherby-san!{#ch11x_ha_039}"
    voice "ch11x_ha_040"
    ha "She's lying in wait to make sure I can't escape toward the Academy of Magic…{#ch11x_ha_040}"
    voice "ch11x_ha_041"
    ha "No. I have to go back…{#ch11x_ha_041}"
    stop se1
    stop music fadeout 1.0
    jump ch11_x_1909

label ch11_x_1907:
    $ show_sprites(("ha 1 sad",))
    voice "ch11x_ha_042"
    ha "They'd spot me too easily on the main road…{#ch11x_ha_042}"
    $ show_sprites(("ha 4 sad",))
    voice "ch11x_ha_043"
    ha "No. I have to turn back…{#ch11x_ha_043}"
    stop se1
    stop music fadeout 1.0
    jump ch11_x_1909

label ch11_x_1908:
    $ show_sprites(("ha 1 sad",))
    voice "ch11x_ha_044"
    ha "If only a carriage would come by…{#ch11x_ha_044}"
    $ show_sprites(("ha 1 angry",))
    voice "ch11x_ha_045"
    ha "Ah, someone on horseback…{#ch11x_ha_045}"
    $ show_sprites(("w 1", "mage"))
    voice "ch11x_ha_046"
    ha "Wait, that's Weatherby-san!{#ch11x_ha_046}"
    w "…{#dots}"
    mage "…{#dots}"
    $ show_sprites(("ha 4 sad",))
    voice "ch11x_ha_047"
    ha "She's set up a cordon to keep me from escaping toward the Academy of Magic…{#ch11x_ha_047}"
    voice "ch11x_ha_048"
    ha "It's no use. I have to go back…{#ch11x_ha_048}"
    stop se1
    stop music fadeout 1.0
    jump ch11_x_1909

label ch11_x_1909:
    # ==== SCENE 1909 (пустая) ====
    return

label ch11_x_1910:
    # ==== SCENE 1910 (劇場 — театр) ====
    # [BG +50] [BGM play=+28 → t27]
    $ fade_fx("town", new_music="t27")
    $ show_sprites(("ha 4 angry",))
    voice "ch11x_ha_049"
    ha "Where should I run? I'm all alone in this city.{#ch11x_ha_049}"
    $ fade_fx("theatre_entrance", duration=2.0)
    $ show_sprites(("ha 1 sad",))
    voice "ch11x_ha_050"
    ha "I ended up here after all… But I can't stay here forever.{#ch11x_ha_050}"
    # 【選択肢】 → 1911 / 1912 / 1913
    menu:
        "I have to leave quickly!{#ch11x_c_1910_1}":
            jump ch11_x_1911
        "What if I hid in the theater…?{#ch11x_c_1910_2}":
            jump ch11_x_1912
        "What should I do?{#ch11x_c_1910_3}":
            jump ch11_x_1913
    return

label ch11_x_1911:
    $ show_sprites(("ha 4 angry",))
    voice "ch11x_ha_051"
    ha "I have to get out of here, quickly!{#ch11x_ha_051}"
    stop se1
    stop music fadeout 1.0
    jump ch11_x_1914

label ch11_x_1912:
    $ show_sprites(("ha 1 sad",))
    voice "ch11x_ha_052"
    ha "What if I just hid inside the theater…?{#ch11x_ha_052}"
    $ show_sprites(("ha 4 angry",))
    voice "ch11x_ha_053"
    ha "…No. No food, no hope of rescue. I can't just hide.{#ch11x_ha_053}"
    $ show_sprites(("ha 4 sad",))
    voice "ch11x_ha_054"
    ha "…Besides, I have to tell Hiraga-kun who Weatherby-san really is, and fast!{#ch11x_ha_054}"
    stop se1
    stop music fadeout 1.0
    jump ch11_x_1914

label ch11_x_1913:
    $ show_sprites(("ha 1 angry",))
    voice "ch11x_ha_055"
    ha "What should I do?{#ch11x_ha_055}"
    voice "ch11x_ha_056"
    ha "Help me, Hiraga-kun!{#ch11x_ha_056}"
    ha "…{#ch11x_ha_057}"
    $ show_sprites(("ha 1 sad",))
    voice "ch11x_ha_058"
    ha "…I have to get out of here!{#ch11x_ha_058}"
    stop se1
    stop music fadeout 1.0
    jump ch11_x_1914

label ch11_x_1914:
    # ==== SCENE 1914 (пустая) ====
    return
