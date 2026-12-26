# Глава 11, часть 5 — датe-ветка Харны (сцены 1179–1183), источник:
# ps2_source/chapters/chapter_12_ハルナの決意.txt (extra scenes 1179..1183).
# Вход: из сцен 506/507/508/509 (dateItem("ハルナ", 1179), date() → 510).
# Выход: сцена 510 = начало главы 12 (jump ch12).
# Голоса: ch11d_<spk>_<NNN> (id в references/voice_id_map.csv).
# EN-база в сценарии; JA/RU — в game/tl/{japanese,russian}/ch11d_*.rpy.
# BGM: +17→t16, +4→t3. Фоны: +90→sky_night, +40→town_night, +43→room_bed_night.

label date_haruna_ch11:
    # Гейт на входе в дату (4 call-site'а в script-ch11_4.rpy:465/496/528/545):
    # канон date() SCENE_0003.txt:2551-2585, restrict=false.
    # zero_tundele < 40 → getTunScene() (chapter_90), >= 211 → getDeleScene()
    # (chapter_91). Выбор слота/сцены — tndl_call_extra(), 18+18 входов.
    # Шаблон гейта — ch1_10:18.
    if zero_tundele < 40:
        $ tndl_shown = tndl_call_extra(True, zero_tun_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch12
    if zero_tundele >= 211:
        $ tndl_shown = tndl_call_extra(False, zero_dele_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch12

label ch11_5_s1179:
    # ==== SCENE 1179 ====
    # [BG +90] [BGM play=+17 → t16]
    $ fade_fx("sky_night", type="cg", new_music="t16")
    # サイト：（目的の手帳は渡せたけどさ……。なんだか、そっけなかったよな。春奈……）
    s "I gave her the notebook, but… she seemed distant. Haruna…{#ch11d_s_001}"
    # サイト：（照れてたってワケでもなさそうだったし）
    s "She didn't seem embarrassed, either.{#ch11d_s_002}"
    # ハルナ：……。 (no voice)
    # [BG +40]
    $ fade_fx("town_night")
    $ show_sprites(("ha 4 sad",))
    ha "…{#ch11d_ha_silent}"
    $ fade_fx("room_bed_night", duration=2.0)
    $ show_sprites(("s 1 sad",))
    voice "ch11d_s_003"
    s "Huh? Was that outside the window…?{#ch11d_s_003}"
    voice "ch11d_s_004"
    s "…Haruna?{#ch11d_s_004}"
    $ fade_fx("town_night", duration=2.0)
    $ show_sprites(("ha 4 happy",))
    voice "ch11d_ha_001"
    ha "Ehehe, you found me.{#ch11d_ha_001}"
    # [BG +43]
    $ fade_fx("room_bed_night")
    $ show_sprites(("s 1 angry",))
    voice "ch11d_s_005"
    s "You idiot! A girl out in the city at night is dangerous!{#ch11d_s_005}"
    voice "ch11d_s_006"
    s "I'm coming over there right now!{#ch11d_s_006}"
    # サイト：（……おいおい。無用心にもほどがあるぞ）
    s "Hey, now. That's careless in the extreme.{#ch11d_s_007}"
    # [BG +40]
    $ fade_fx("town_night")
    $ show_sprites(("ha 1", "s 1 angry"))
    voice "ch11d_s_008"
    s "Haruna! What are you doing out at this hour!{#ch11d_s_008}"
    voice "ch11d_ha_002"
    ha "It's Hiragan-kun.{#ch11d_ha_002}"
    $ show_sprites(("ha 4 sad", "s 1 angry"))
    voice "ch11d_ha_003"
    ha "It really is Hiragan-kun! Waaah!{#ch11d_ha_003}"
    voice "ch11d_ha_004"
    ha "You really, really came for me!{#ch11d_ha_004}"
    $ show_sprites(("ha 4 sad", "s 3 sad"))
    voice "ch11d_s_009"
    s "What's wrong with you! Suddenly hugging me!{#ch11d_s_009}"
    voice "ch11d_s_010"
    s "Did Weatherly do something to you?!{#ch11d_s_010}"
    $ show_sprites(("ha 4 angry", "s 3 sad"))
    voice "ch11d_ha_005"
    ha "…!{#ch11d_ha_005}"
    $ show_sprites(("ha 1", "s 3 sad"))
    voice "ch11d_ha_006"
    ha "N-No, she didn't. Weatherly-san is… a good person.{#ch11d_ha_006}"
    voice "ch11d_ha_007"
    ha "She let me come see you tonight, since it's our last night.{#ch11d_ha_007}"
    $ show_sprites(("ha 1", "s 3 angry"))
    voice "ch11d_s_011"
    s "Eh? Our last night?{#ch11d_s_011}"
    $ show_sprites(("ha 1 sad", "s 3 angry"))
    voice "ch11d_ha_008"
    ha "E-No… I didn't say that, did I? It's nothing…{#ch11d_ha_008}"
    $ show_sprites(("ha 1 sad", "s 1 sad"))
    voice "ch11d_s_012"
    s "I-Is that so…{#ch11d_s_012}"
    $ show_sprites(("ha 1", "s 1 sad"))
    voice "ch11d_ha_009"
    ha "Oh, that's right. The notebook… thank you.{#ch11d_ha_009}"
    voice "ch11d_ha_010"
    ha "I never thought you'd actually bring it… I was so happy.{#ch11d_ha_010}"
    voice "ch11d_ha_011"
    ha "I couldn't thank you right away… I'm sorry.{#ch11d_ha_011}"
    $ show_sprites(("ha 1", "s 1 happy"))
    voice "ch11d_s_013"
    s "It's fine. Don't worry about it!{#ch11d_s_013}"
    $ show_sprites(("ha 1 shy", "s 1 happy"))
    voice "ch11d_ha_012"
    ha "Hey… did you look inside the notebook?{#ch11d_ha_012}"
    $ show_sprites(("ha 1 shy", "s 1 shy"))
    voice "ch11d_s_014"
    s "Eh, um, well…{#ch11d_s_014}"
    $ show_sprites(("ha 1 shy", "s 3 shy"))
    voice "ch11d_s_015"
    s "I needed to check if it was something valuable…{#ch11d_s_015}"
    voice "ch11d_ha_013"
    ha "I see… You did look.{#ch11d_ha_013}"
    $ show_sprites(("ha 1 shy", "s 3 sad"))
    voice "ch11d_s_016"
    s "Say, I wanted to ask… that photos—why?{#ch11d_s_016}"
    voice "ch11d_s_017"
    s "What connection could you and I possibly have…{#ch11d_s_017}"
    $ show_sprites(("ha 1", "s 3 sad"))
    voice "ch11d_ha_014"
    ha "…Oh, don't you remember?{#ch11d_ha_014}"
    $ show_sprites(("ha 1 sad", "s 3 sad"))
    voice "ch11d_ha_015"
    ha "…I see. So you don't remember.{#ch11d_ha_015}"
    voice "ch11d_ha_016"
    ha "Let me tell you an old story. You see, before…{#ch11d_ha_016}"
    # [BG +90]
    $ fade_fx("sky_night", type="cg")
    pause(1.0)
    # サイト：（春奈から聞いた話は、俺も忘れていたものだった）
    s "The story Haruna told me was something I'd forgotten too.{#ch11d_s_018}"
    # サイト：（街で春奈が他校の高校生に絡まれて困っていた時、通りがかった俺が……）
    s "When some high schoolers were bothering her in town, I happened to pass by…{#ch11d_s_019}"
    # サイト：（おどおどしながらも助けたのが、きっかけだったらしい）
    s "Apparently, helping her—nervous as I was—was how it started.{#ch11d_s_020}"
    # サイト：（春奈としては、それから好意をもって見ていてくれたというのだが……）
    s "From then on, she watched over me with affection, she said…{#ch11d_s_021}"
    # [BG +40]
    $ fade_fx("town_night")
    $ show_sprites(("ha 1", "s 1 sad"))
    voice "ch11d_s_022"
    s "Sorry. All I remember is how scary those high schoolers were.{#ch11d_s_022}"
    $ show_sprites(("ha 1 happy", "s 1 sad"))
    voice "ch11d_ha_017"
    ha "I thought so. After you chased them off, you were shaking like a leaf.{#ch11d_ha_017}"
    $ show_sprites(("ha 1", "s 1 sad"))
    voice "ch11d_ha_018"
    ha "But that's why I thought you were strong, Hiragan-kun.{#ch11d_ha_018}"
    voice "ch11d_ha_019"
    ha "Even after such a fright, you protected me—a complete stranger.{#ch11d_ha_019}"
    voice "ch11d_s_023"
    s "I'm sorry.{#ch11d_s_023}"
    voice "ch11d_s_024"
    s "That I can't protect you now.{#ch11d_s_024}"
    voice "ch11d_ha_020"
    ha "No, you have it hard too, Hiragan-kun. I know.{#ch11d_ha_020}"
    voice "ch11d_ha_021"
    ha "That's right. It can't be helped, can it.{#ch11d_ha_021}"
    voice "ch11d_s_025"
    s "Haruna…{#ch11d_s_025}"
    # 【選択肢】 → 1180 / 1181 / 1182
    menu:
        "Why don't you come back to the academy?{#ch11d_c_1179_1}":
            jump ch11_5_s1180
        "Did something happen with the troupe?{#ch11d_c_1179_2}":
            jump ch11_5_s1181
        "I'm truly sorry.{#ch11d_c_1179_3}":
            jump ch11_5_s1182

label ch11_5_s1180:
    # ==== SCENE 1180 ====
    $ show_sprites(("ha 1", "s 1 sad"))
    voice "ch11d_s_026"
    s "Why don't you come back to the academy? If the troupe's a problem, you can be a maid again.{#ch11d_s_026}"
    $ show_sprites(("ha 1 sad", "s 1 sad"))
    voice "ch11d_ha_022"
    ha "No, it's too late… It's too late. The wheels are already turning.{#ch11d_ha_022}"
    voice "ch11d_ha_023"
    ha "The time Weatherly-san granted us… it's already…{#ch11d_ha_023}"
    voice "ch11d_ha_024"
    ha "No, Akina. Don't come out yet…"
    $ show_sprites(("ha 4 angry", "s 1 sad"))
    voice "ch11d_ha_025"
    ha "Please! I won't say another word."
    jump ch11_5_s1183

label ch11_5_s1181:
    # ==== SCENE 1181 ====
    $ show_sprites(("ha 1", "s 1 sad"))
    voice "ch11d_s_027"
    s "Did something happen with the troupe?{#ch11d_s_027}"
    $ show_sprites(("ha 1 sad", "s 1 sad"))
    voice "ch11d_ha_026"
    ha "No, it's nothing… It's nothing.{#ch11d_ha_026}"
    voice "ch11d_ha_027"
    ha "No, Akina. Don't come out yet…"
    $ show_sprites(("ha 4 angry", "s 1 sad"))
    voice "ch11d_ha_028"
    ha "Please! I won't say another word."
    jump ch11_5_s1183

label ch11_5_s1182:
    # ==== SCENE 1182 ====
    $ show_sprites(("ha 1", "s 1 sad"))
    voice "ch11d_s_028"
    s "I'm truly sorry.{#ch11d_s_028}"
    $ show_sprites(("ha 1 angry", "s 1 sad"))
    voice "ch11d_ha_029"
    ha "Please! Don't apologize.{#ch11d_ha_029}"
    $ show_sprites(("ha 1 sad", "s 1 sad"))
    voice "ch11d_ha_030"
    ha "When you apologize, I…{#ch11d_ha_030}"
    $ show_sprites(("ha 4 sad", "s 1 sad"))
    voice "ch11d_ha_031"
    ha "Truly, about Hiragan-kun… Ugh…{#ch11d_ha_031}"
    voice "ch11d_ha_032"
    ha "No, Akina. Don't come out…{#ch11d_ha_032}"
    $ show_sprites(("ha 4 angry", "s 1 sad"))
    voice "ch11d_ha_033"
    ha "Let me have this farewell we were given… at least…{#ch11d_ha_033}"
    jump ch11_5_s1183

label ch11_5_s1183:
    # ==== SCENE 1183 ====
    $ show_sprites(("ha 4 angry", "s 1 angry"))
    voice "ch11d_s_029"
    s "H-Haruna? What's happened to you?!{#ch11d_s_029}"
    $ show_sprites(("ha 4 sad", "s 1 sad"))
    voice "ch11d_ha_034"
    ha "I-It's fine. Well then… I'm going…{#ch11d_ha_034}"
    $ show_sprites(("ha 4", "s 1 sad"))
    voice "ch11d_ha_035"
    ha "Take care, Hiragan-kun… Bye-bye.{#ch11d_ha_035}"
    # [SE se1 stop=1] [BGM stop]
    stop sound
    stop music fadeout 1.0
    # [COFFEE] → $ pause(1.0)
    pause 1.0
    # → next scene 510 = начало главы 12
    jump ch12
    return
