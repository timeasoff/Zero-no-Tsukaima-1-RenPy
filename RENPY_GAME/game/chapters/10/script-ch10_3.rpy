# Глава 10, часть 3 (сцены 447-450, 1174-1178, 1449-1468): missing-контент.
# Источник: ps2_source/chapters/chapter_11_突然のスカウト.txt
# Точные аргументы: ps2_source/events_full/chapter_11_突然のスカウト.txt.
#
# 【移動】 сцены 446 → 447-450 (стабы isJump) → локации 1449/1454/1459/1464.
# 【デート】 сцены 466 → 1174-1178; date() → 467 (глава 12, jump ch11).
# Голоса: 149 PS2-id → ch10_<spk>_<NNN> (нумерация продолжает части 1-2).
# Фоны: library=65, osman_cabinet=29, kitchen=32, hallway=14,
#   hallway_down_night=19, sky_night=90 (references/image_id_map.csv).
# CG 274/275 — filename пуст → ha_writing/ha_writing_2, требуют решения человека.
# Спрайты lay0 image=+625 — нет строки в sprite_id_map.csv: НЕ подгонялся «на глазок».
# BGM t{K-1}: +8→t7, +9→t8, +17→t16, +19→t18, +29→t28, +30→t29, +32→t31.
# MOVIE/COFFEE/waitTime/sync/create — не переносятся (COFFEE → $ pause(1.0)).

default ch10_map_seen = set()

label ch10_3:
    $ ch10_map_seen = set()
    jump ch10_446_map
    return

# ==== Карта-хаб сцены 446 (moveInit → сцена 451 = ch10_2) ====
label ch10_446_map:
    if len(ch10_map_seen) >= 4:
        jump ch10_446_leave
    $ show_sprites(None)
    $ choices = [
        {"text": "Library", "sprite": "t 1", "target": "ch10_1449"},
        {"text": "Headmaster's Office", "sprite": "o 1", "target": "ch10_1454"},
        {"text": "Kitchen", "sprite": "si 1", "target": "ch10_1459"},
        {"text": "Corridor", "sprite": "k 1", "target": "ch10_1464"},
    ]
    $ sprite_choice(choices, visited=ch10_map_seen, background="images/bg/hallway.webp")
    jump ch10_446_map
    return

label ch10_446_leave:
    # moveInit((0x01000000 +451), ...) — возврат в основную линию, сцена 451.
    jump ch10_2
    return

# ==== SCENE 447 → 1449 (if(isJump()) — переход-заглушка) ====
label ch10_loc_library:
    jump ch10_447

label ch10_447:
    # [BG stage +14 hide] [BGM play=+19 → t18] / [BGM stop=1000] / [BG stage hide] → next 1449
    $ play_bgm("t18", fadein=0.5)
    stop music fadeout 1.0
    pause(1.0)
    jump ch10_1449

# ==== SCENE 448 → 1454 ====
label ch10_loc_office:
    jump ch10_448

label ch10_448:
    $ play_bgm("t18", fadein=0.5)
    stop music fadeout 1.0
    pause(1.0)
    jump ch10_1454

# ==== SCENE 449 → 1459 ====
label ch10_loc_kitchen:
    jump ch10_449

label ch10_449:
    $ play_bgm("t18", fadein=0.5)
    stop music fadeout 1.0
    pause(1.0)
    jump ch10_1459

# ==== SCENE 450 → 1464 ====
label ch10_loc_corridor:
    jump ch10_450

label ch10_450:
    $ play_bgm("t18", fadein=0.5)
    stop music fadeout 1.0
    pause(1.0)
    jump ch10_1464

    # ==== SCENE 1449 (библиотека) ====
label ch10_1449:
    $ fade_fx("library", new_music="t8")
    $ show_sprites(("ha 1 sad", "t 1 angry"))
    # タバサ：……。  [voice null]
    t "…… "
    # JA[null]: タバサ：……。
    # ハルナ：……。  [voice null]
    ha "…… "
    # JA[null]: ハルナ：……。
    # （……な、なんだよ。 / この重く張り詰めた空気は？）  [voice null]
    $ show_sprites(("t 1 angry", "ha 1 sad"))
    th "What is this? / This heavy, tense atmosphere.{#ch10_s_119b}"
    # JA[null]: （……な、なんだよ。 / この重く張り詰めた空気は？）
    $ show_sprites(("t 1 angry", "s 1 sad"))
    # タバサ：……。  [voice null]
    t "…… "
    # JA[null]: タバサ：……。
    # （うわっ、あのタバサがめちゃくちゃ / 怒ってる？）  [voice null]
    th "Whoa, is Tabitha really / furious?{#ch10_s_120}"
    # JA[null]: （うわっ、あのタバサがめちゃくちゃ / 怒ってる？）
    # タバサ：棚の掃除が雑。 / 本を濡らしてはダメ。  [voice 15527]
    $ show_sprites(("t 4 angry", "ha 1 sad"))
    voice "ch10_t_004"
    t "The shelves are cleaned sloppily. / Don't get the books wet. {#ch10_t_004}"
    # JA[15527]: タバサ：棚の掃除が雑。 / 本を濡らしてはダメ。
    # （春奈の掃除の仕方がぜんぜん駄目なようだな）  [voice null]
    th "Haruna's way of cleaning is no good at all.{#ch10_s_121}"
    # JA[null]: （春奈の掃除の仕方がぜんぜん駄目なようだな）
    menu:
        "Stick up for Haruna {#ch10_choice_019}":
            jump ch10_1450
        "Warn Haruna {#ch10_choice_020}":
            jump ch10_1451
        "Apologize to Tabitha {#ch10_choice_021}":
            jump ch10_1452

    # ==== SCENE 1450 ====
label ch10_1450:
    $ fade_fx("library", new_music="t8")
    # サイト：ごめんな。 / 春奈は、まだこういう仕事慣れてないからさ。  [voice 10178]
    $ show_sprites(("t 4 angry", "s 3 sad"))
    voice "ch10_s_122"
    s "Sorry. / Haruna isn't used to this kind of work yet. {#ch10_s_122}"
    # JA[10178]: サイト：ごめんな。 / 春奈は、まだこういう仕事慣れてないからさ。
    $ tndl(-30)
    # ハルナ：ご、ごめんなさい。  [voice 1967]
    $ show_sprites(("t 4 angry", "ha 1 sad"))
    voice "ch10_h_107"
    ha "I-I'm sorry. {#ch10_h_107}"
    # JA[1967]: ハルナ：ご、ごめんなさい。
    # タバサ：貴重な本もあるの。 / 気をつけて。  [voice 15528]
    $ show_sprites(("t 1 angry", "ha 1 sad"))
    voice "ch10_t_005"
    t "Some of the books are rare. / Be careful. "
    # JA[15528]: タバサ：貴重な本もあるの。 / 気をつけて。
    # ハルナ：はい！ / 気をつけます！  [voice 1968]
    $ show_sprites(("t 1 angry", "ha 1 angry"))
    voice "ch10_h_108"
    ha "Yes! / I'll be careful! {#ch10_h_108}"
    # JA[1968]: ハルナ：はい！ / 気をつけます！
    jump ch10_1453

    # ==== SCENE 1451 ====
label ch10_1451:
    $ fade_fx("library", new_music="t8")
    # サイト：だ、だめじゃないか、春奈！ / 本を水に濡らすなんて！  [voice 10179]
    $ show_sprites(("s 1 angry", "ha 1 sad"))
    voice "ch10_s_123"
    s "N-No good, Haruna! / Getting the books wet! {#ch10_s_123}"
    # JA[10179]: サイト：だ、だめじゃないか、春奈！ / 本を水に濡らすなんて！
    # ハルナ：ご、ごめんなさい！ / だって、汚れは水洗いって聞いた / ものだから……。  [voice 1969]
    voice "ch10_h_109"
    ha "I-I'm sorry! / But I heard you wash dirt off with water… {#ch10_h_109}"
    # JA[1969]: ハルナ：ご、ごめんなさい！ / だって、汚れは水洗いって聞いた / ものだから……。
    $ tndl(30)
    # ハルナ：これから気をつけます！  [voice 1970]
    voice "ch10_h_110"
    ha "I'll be careful from now on! {#ch10_h_110}"
    # JA[1970]: ハルナ：これから気をつけます！
    # タバサ：貴重な本もあるの。 / 気をつけて。  [voice 15529]
    $ show_sprites(("t 1 angry", "ha 1 sad"))
    voice "ch10_t_006"
    t "Some of the books are rare. / Be careful. "
    # JA[15529]: タバサ：貴重な本もあるの。 / 気をつけて。
    jump ch10_1453

    # ==== SCENE 1452 ====
label ch10_1452:
    $ fade_fx("library", new_music="t8")
    # サイト：ご、ごめん。 / タバサ！  [voice 10180]
    $ show_sprites(("t 4 angry", "s 1 sad"))
    voice "ch10_s_124"
    s "I-I'm sorry. / Tabitha! {#ch10_s_124}"
    # JA[10180]: サイト：ご、ごめん。 / タバサ！
    # タバサ：なんであなたまで謝るの？  [voice 15530]
    $ show_sprites(("t 1", "s 1 sad"))
    voice "ch10_t_007"
    t "Why are you apologizing too? {#ch10_t_007}"
    # JA[15530]: タバサ：なんであなたまで謝るの？
    # サイト：え、ええと、 / ほら、俺、春奈の保護者みたいな……。 / そんな感じ？  [voice 10181]
    $ show_sprites(("t 1", "s 3 sad"))
    voice "ch10_s_125"
    s "W-Well, you see, I'm kind of / Haruna's guardian… / Something like that? {#ch10_s_125}"
    # JA[10181]: サイト：え、ええと、 / ほら、俺、春奈の保護者みたいな……。 / そんな感じ？
    # タバサ：そう。  [voice 15531]
    voice "ch10_t_008"
    t "Yes. {#ch10_t_008}"
    # JA[15531]: タバサ：そう。
    # タバサ：貴重な本もあるの。 / 気をつけて。  [voice 15532]
    $ show_sprites(("t 1 angry", "s 3 sad"))
    voice "ch10_t_009"
    t "Some of the books are rare. / Be careful. "
    # JA[15532]: タバサ：貴重な本もあるの。 / 気をつけて。
    jump ch10_1453

    # ==== SCENE 1453 (конвергенция; move() → возврат к карте) ====
label ch10_1453:
    $ fade_fx("library", new_music="t8")
    # タバサ：部屋に帰る。  [voice 15533]
    $ show_sprites(("t 4 angry", "ha 1 angry"))
    voice "ch10_t_010"
    t "I'm going back to my room. {#ch10_t_010}"
    # JA[15533]: タバサ：部屋に帰る。
    # サイト：本当にすまんな。  [voice 10182]
    $ show_sprites(("t 4 angry", "s 1 sad"))
    voice "ch10_s_126"
    s "I'm truly sorry. {#ch10_s_126}"
    # JA[10182]: サイト：本当にすまんな。
    # タバサ：……。  [voice null]
    t "…… "
    # JA[null]: タバサ：……。
    # ハルナ：ありがとう、平賀くん。 / タバサさん本気で怒ってたの。 / 助かったわ。  [voice 1971]
    $ show_sprites(("ha 1 sad", "s 1 sad"))
    voice "ch10_h_111"
    ha "Thank you, Hiraga-kun. / Tabitha was really angry. / You saved me. {#ch10_h_111}"
    # JA[1971]: ハルナ：ありがとう、平賀くん。 / タバサさん本気で怒ってたの。 / 助かったわ。
    # サイト：いいっていいって。 / んじゃ、頑張れよ。  [voice 10183]
    $ show_sprites(("ha 1 sad", "s 3"))
    voice "ch10_s_127"
    s "It's fine, it's fine. / Well, hang in there. {#ch10_s_127}"
    # JA[10183]: サイト：いいっていいって。 / んじゃ、頑張れよ。
    stop music fadeout 1.0
    $ show_sprites(None)
    return

    # ==== SCENE 1454 (кабинет директора) ====
label ch10_1454:
    play sound sfx_0055
    $ fade_fx("osman_cabinet", new_music="t31")
    # サイト：失礼しまーす。  [voice 10184]
    $ show_sprites(("s 1",))
    voice "ch10_s_128"
    s "Pardon me! {#ch10_s_128}"
    # JA[10184]: サイト：失礼しまーす。
    # オスマン：何じゃと！？  [voice 4359]
    $ show_sprites(("o 1 angry",))
    voice "ch10_o_012"
    o "What was that!? {#ch10_o_012}"
    # JA[4359]: オスマン：何じゃと！？
    # （……うわっ！）  [voice null]
    th "Whoa!{#ch10_s_129}"
    # JA[null]: （……うわっ！）
    # （……春奈、何をやらかしたんだ？ / あの学院長が大声出すなんて）  [voice null]
    th "What did Haruna do? / Making the Headmaster shout like that.{#ch10_s_130}"
    # JA[null]: （……春奈、何をやらかしたんだ？ / あの学院長が大声出すなんて）
    # オスマン：あの封筒を捨ててしまったじゃと！？  [voice 4360]
    voice "ch10_o_013"
    o "You threw away that envelope!? {#ch10_o_013}"
    # JA[4360]: オスマン：あの封筒を捨ててしまったじゃと！？
    # ハルナ：も、申し訳ありません……。  [voice 1972]
    $ show_sprites(("o 1 angry", "ha 1 sad"))
    voice "ch10_h_112"
    ha "I-I'm terribly sorry… {#ch10_h_112}"
    # JA[1972]: ハルナ：も、申し訳ありません……。
    # オスマン：『重要書類』と書いておいたはずなんじゃが。  [voice 4361]
    $ show_sprites(("o 1", "ha 1 sad"))
    voice "ch10_o_014"
    o "I'm sure I wrote 'Important documents' on it. {#ch10_o_014}"
    # JA[4361]: オスマン：『重要書類』と書いておいたはずなんじゃが。
    # ハルナ：す、すみません。 / こちらの世界の文字がまだ読めなくて。  [voice 1973]
    voice "ch10_h_113"
    ha "I-I'm sorry. / I still can't read the letters of this world. {#ch10_h_113}"
    # JA[1973]: ハルナ：す、すみません。 / こちらの世界の文字がまだ読めなくて。
    # オスマン：そうじゃったのう。 / メイドの修行と併せて、 / 読み書きの勉強も必要なようじゃな。  [voice 4362]
    $ show_sprites(("o 1 sad", "ha 1 sad"))
    voice "ch10_o_015"
    o "I see. / Along with her maid training, / she'll need to study reading and writing too. {#ch10_o_015}"
    # JA[4362]: オスマン：そうじゃったのう。 / メイドの修行と併せて、 / 読み書きの勉強も必要なようじゃな。
    # サイト：あの、学院長？  [voice 10185]
    $ show_sprites(("o 1 sad", "s 3 sad"))
    voice "ch10_s_131"
    s "Um, Headmaster? {#ch10_s_131}"
    # JA[10185]: サイト：あの、学院長？
    # オスマン：おお、サイトくんか。  [voice 4363]
    $ show_sprites(("o 1", "s 3 sad"))
    voice "ch10_o_016"
    o "Oh, Saito-kun? {#ch10_o_016}"
    # JA[4363]: オスマン：おお、サイトくんか。
    menu:
        "Go look for the documents... {#ch10_choice_022}":
            jump ch10_1455
        "Apologize to the Headmaster {#ch10_choice_023}":
            jump ch10_1456
        "Stick up for Haruna {#ch10_choice_024}":
            jump ch10_1457

    # ==== SCENE 1455 ====
label ch10_1455:
    $ fade_fx("osman_cabinet", new_music="t31")
    # サイト：重要書類なら、まだ探しに行っても / まだ間に合うかもしれません。 / 俺も手伝いますよ。  [voice 10186]
    $ show_sprites(("o 1", "s 1"))
    voice "ch10_s_132"
    s "If it's important documents, we might still make it / if we go look now. / I'll help too. {#ch10_s_132}"
    # JA[10186]: サイト：重要書類なら、まだ探しに行っても / まだ間に合うかもしれません。 / 俺も手伝いますよ。
    $ tndl(30)
    # オスマン：お、おお。 / そうじゃのう。  [voice 4364]
    voice "ch10_o_017"
    o "O-Oh. / Indeed. {#ch10_o_017}"
    # JA[4364]: オスマン：お、おお。 / そうじゃのう。
    # オスマン：では、わしが探しに行ってくるぞハルナ。 / これからは気を付けてくだされよ。  [voice 4365]
    voice "ch10_o_018"
    o "Well then, I'll go look for them, Haruna. / From now on, be more careful. {#ch10_o_018}"
    # JA[4365]: オスマン：では、わしが探しに行ってくるぞハルナ。 / これからは気を付けてくだされよ。
    # ハルナ：は、はい。 / 学院長！  [voice 1974]
    $ show_sprites(("o 1", "ha 1 angry"))
    voice "ch10_h_114"
    ha "Y-Yes. / Headmaster! "
    # JA[1974]: ハルナ：は、はい。 / 学院長！
    # ハルナ：じ、じゃあ平賀くん。 / 行ってきます！  [voice 1975]
    $ show_sprites(("o 1", "ha 1"))
    voice "ch10_h_115"
    ha "W-Well then, Hiraga-kun. / I'm off! {#ch10_h_115}"
    # JA[1975]: ハルナ：じ、じゃあ平賀くん。 / 行ってきます！
    jump ch10_1458

    # ==== SCENE 1456 ====
label ch10_1456:
    $ fade_fx("osman_cabinet", new_music="t31")
    # サイト：す、すいませんでした。 / 学院長！  [voice 10187]
    $ show_sprites(("o 1", "s 1 sad"))
    voice "ch10_s_133"
    s "I-I'm sorry. / Headmaster! {#ch10_s_133}"
    # JA[10187]: サイト：す、すいませんでした。 / 学院長！
    # オスマン：サイトくんが謝ることでもあるまい。 / まあ、もう起こってしまったことじゃ。 / こぼしたワインはグラスに戻らないと言うしの。  [voice 4366]
    voice "ch10_o_019"
    o "It's not something you need to apologize for, Saito-kun. / Well, what's done is done. / They say spilt wine won't go back into the glass. {#ch10_o_019}"
    # JA[4366]: オスマン：サイトくんが謝ることでもあるまい。 / まあ、もう起こってしまったことじゃ。 / こぼしたワインはグラスに戻らないと言うしの。
    # オスマン：そ、それよりも、早く封筒を探しに行かねば！  [voice 4367]
    $ show_sprites(("o 1 angry", "s 1 sad"))
    voice "ch10_o_020"
    o "M-More than that, we must find that envelope quickly! {#ch10_o_020}"
    # JA[4367]: オスマン：そ、それよりも、早く封筒を探しに行かねば！
    # ハルナ：は、はい。 / 学院長！  [voice 1976]
    $ show_sprites(("o 1 angry", "ha 1 angry"))
    voice "ch10_h_116"
    ha "Y-Yes. / Headmaster! "
    # JA[1976]: ハルナ：は、はい。 / 学院長！
    # サイト：俺も手伝います。  [voice 10188]
    $ show_sprites(("s 1", "ha 1 angry"))
    voice "ch10_s_134"
    s "I'll help too. {#ch10_s_134}"
    # JA[10188]: サイト：俺も手伝います。
    # ハルナ：ごめんね、平賀くん……。  [voice 1977]
    $ show_sprites(("s 1", "ha 4 sad"))
    voice "ch10_h_117"
    ha "Sorry, Hiraga-kun… {#ch10_h_117}"
    # JA[1977]: ハルナ：ごめんね、平賀くん……。
    jump ch10_1458

    # ==== SCENE 1457 ====
label ch10_1457:
    $ fade_fx("osman_cabinet", new_music="t31")
    # サイト：春奈のことは許してやってください。  [voice 10189]
    $ show_sprites(("o 1", "s 1 sad"))
    voice "ch10_s_135"
    s "Please forgive Haruna. {#ch10_s_135}"
    # JA[10189]: サイト：春奈のことは許してやってください。
    # ハルナ：平賀くん……。  [voice 1978]
    $ show_sprites(("ha 4 sad", "s 1 sad"))
    voice "ch10_h_118"
    ha "Hiraga-kun… {#ch10_h_118}"
    # JA[1978]: ハルナ：平賀くん……。
    $ tndl(-30)
    # オスマン：し、仕方がないのう。 / こちらも事情は承知のうえじゃ。  [voice 4368]
    $ show_sprites(("o 1 sad", "s 1 sad"))
    voice "ch10_o_021"
    o "I-It can't be helped. / We know the circumstances, too. {#ch10_o_021}"
    # JA[4368]: オスマン：し、仕方がないのう。 / こちらも事情は承知のうえじゃ。
    # サイト：あ、ありがとうございます。 / 学院長。  [voice 10190]
    $ show_sprites(("o 1 sad", "s 1"))
    voice "ch10_s_136"
    s "Ah, thank you. / Headmaster. {#ch10_s_136}"
    # JA[10190]: サイト：あ、ありがとうございます。 / 学院長。
    # オスマン：それよりも、封筒を探しに行く方が / よさそうじゃの。  [voice 4369]
    $ show_sprites(("o 1", "s 1"))
    voice "ch10_o_022"
    o "More than that, we should go look for the envelope. {#ch10_o_022}"
    # JA[4369]: オスマン：それよりも、封筒を探しに行く方が / よさそうじゃの。
    # オスマン：２人とも手伝ってもらえるかの？  [voice 4370]
    voice "ch10_o_023"
    o "Will the two of you help me? {#ch10_o_023}"
    # JA[4370]: オスマン：２人とも手伝ってもらえるかの？
    # ハルナ：はい。 / 学院長！  [voice 1979]
    $ show_sprites(("o 1", "ha 1 angry"))
    voice "ch10_h_119"
    ha "Yes. / Headmaster! {#ch10_h_119}"
    # JA[1979]: ハルナ：はい。 / 学院長！
    # サイト：わ、わっかりました～～！  [voice 10191]
    $ show_sprites(("s 1 angry", "ha 1 angry"))
    voice "ch10_s_137"
    s "Y-Yes!! {#ch10_s_137}"
    # JA[10191]: サイト：わ、わっかりました～～！
    jump ch10_1458

    # ==== SCENE 1458 (конвергенция; move() → возврат к карте) ====
label ch10_1458:
    $ fade_fx("sky", type="cg")
    # null：………。 / ……。 / …。  [voice null]
    th "……… / …… / …"
    # JA[null]: null：………。 / ……。 / …。
    # （何とか見つけ出したものの……。 / つ、疲れた）  [voice null]
    th "We managed to find it, but… / I'm exhausted.{#ch10_s_139}"
    # JA[null]: （何とか見つけ出したものの……。 / つ、疲れた）
    stop music fadeout 1.0
    $ show_sprites(None)
    return

    # ==== SCENE 1459 (кухня) ====
label ch10_1459:
    $ fade_fx("kitchen", new_music="t29")
    # サイト：お、シエスタと春奈がいた。 / でも、何やってるんだ？ / ２人で向き合って。  [voice 10192]
    $ ps2_ambience(audio.sfx_0044)
    $ show_sprites(("s 1",))
    voice "ch10_s_140"
    s "Oh, Siesta and Haruna are here. / What are you doing, / facing each other like that? {#ch10_s_140}"
    # JA[10192]: サイト：お、シエスタと春奈がいた。 / でも、何やってるんだ？ / ２人で向き合って。
    # ハルナ：だから、平賀くんに作る分を、 / 少し手伝わせてほしいって、言ってるだけです。  [voice 1980]
    $ show_sprites(("si 1 angry", "ha 1 angry"))
    voice "ch10_h_120"
    ha "I'm just asking her to let me help / with the part you're making for Hiraga-kun. {#ch10_h_120}"
    # JA[1980]: ハルナ：だから、平賀くんに作る分を、 / 少し手伝わせてほしいって、言ってるだけです。
    # シエスタ：そう言われても、ダメなものはダメです。  [voice 14473]
    voice "ch10_si_043"
    si "Even if you ask, no means no. {#ch10_si_043}"
    # JA[14473]: シエスタ：そう言われても、ダメなものはダメです。
    # シエスタ：厨房に立つのはまだ早いですよ。  [voice 14474]
    $ show_sprites(("si 1", "ha 1 angry"))
    voice "ch10_si_044"
    si "It's still too early for you to stand in the kitchen. {#ch10_si_044}"
    # JA[14474]: シエスタ：厨房に立つのはまだ早いですよ。
    # サイト：……。  [voice 10193]
    $ show_sprites(("s 1 sad",))
    voice "ch10_s_141"
    s "…… "
    # JA[10193]: サイト：……。
    # シエスタ：あ、サイトさん！ / ……あの……その……。  [voice 14475]
    $ show_sprites(("si 1 angry", "ha 1 sad"))
    voice "ch10_si_045"
    si "Ah, Saito-san! / U-Um… that… {#ch10_si_045}"
    # JA[14475]: シエスタ：あ、サイトさん！ / ……あの……その……。
    # ハルナ：……こ、これは……。  [voice 1981]
    voice "ch10_h_121"
    ha "……T-This is… {#ch10_h_121}"
    # JA[1981]: ハルナ：……こ、これは……。
    # サイト：つまり、シエスタが俺のために / 手料理を作ってくれてるのを見て、  [voice 10194]
    $ show_sprites(("s 1 sad",))
    voice "ch10_s_142"
    s "So, seeing Siesta cooking for me, {#ch10_s_142}"
    # JA[10194]: サイト：つまり、シエスタが俺のために / 手料理を作ってくれてるのを見て、
    # サイト：手伝わせて欲しい、と / 春奈が言ってきたと。  [voice 10195]
    $ show_sprites(("s 3 sad",))
    voice "ch10_s_143"
    s "Haruna asked if she could help. {#ch10_s_143}"
    # JA[10195]: サイト：手伝わせて欲しい、と / 春奈が言ってきたと。
    # シエスタ：は、はい。  [voice 14476]
    $ show_sprites(("si 1 sad", "ha 1 sad"))
    voice "ch10_si_046"
    si "Y-Yes. {#ch10_si_046}"
    # JA[14476]: シエスタ：は、はい。
    # ハルナ：う、うん。  [voice 1982]
    voice "ch10_h_122"
    ha "U-Uh huh. {#ch10_h_122}"
    # JA[1982]: ハルナ：う、うん。
    menu:
        "Is something wrong? {#ch10_choice_025}":
            jump ch10_1460
        "You don't have to be so strict... {#ch10_choice_026}":
            jump ch10_1461
        "I don't think it's a problem, do you? {#ch10_choice_027}":
            jump ch10_1462

    # ==== SCENE 1460 ====
label ch10_1460:
    $ fade_fx("kitchen", new_music="t29")
    $ ps2_ambience(audio.sfx_0044)
    # サイト：シエスタ、なにか問題があるの？  [voice 10196]
    $ show_sprites(("si 1 sad", "s 1"))
    voice "ch10_s_144"
    s "Siesta, is something wrong? {#ch10_s_144}"
    # JA[10196]: サイト：シエスタ、なにか問題があるの？
    # シエスタ：ハルナさんは……その……。 / お料理にはお詳しいみたいなんですが……。  [voice 14477]
    $ show_sprites(("si 1", "s 1"))
    voice "ch10_si_047"
    si "Haruna-san is… well… / She seems to know a lot about cooking… {#ch10_si_047}"
    # JA[14477]: シエスタ：ハルナさんは……その……。 / お料理にはお詳しいみたいなんですが……。
    # シエスタ：実際に作る方は、 / ちょっと……苦手みたいで……。  [voice 14478]
    $ show_sprites(("si 1 sad", "s 1"))
    voice "ch10_si_048"
    si "But when it comes to actually making things, / she's a little… hopeless… {#ch10_si_048}"
    # JA[14478]: シエスタ：実際に作る方は、 / ちょっと……苦手みたいで……。
    # サイト：ま、まあ。 / 誰にでも間違いはあるって。  [voice 10197]
    $ show_sprites(("si 1 sad", "s 3 sad"))
    voice "ch10_s_145"
    s "W-Well, / everybody makes mistakes. {#ch10_s_145}"
    # JA[10197]: サイト：ま、まあ。 / 誰にでも間違いはあるって。
    # シエスタ：そうなんですけど。  [voice 14479]
    $ show_sprites(("si 1", "s 3 sad"))
    voice "ch10_si_049"
    si "I know, but… {#ch10_si_049}"
    # JA[14479]: シエスタ：そうなんですけど。
    # シエスタ：やっぱり火事を出しかねないのは……。  [voice 14480]
    $ show_sprites(("si 4 sad", "s 3 sad"))
    voice "ch10_si_050"
    si "I'm just afraid she might start a fire… {#ch10_si_050}"
    # JA[14480]: シエスタ：やっぱり火事を出しかねないのは……。
    # （げっ……）  [voice null]
    $ show_sprites(("si 4 sad", "s 1 sad"))
    th "Yikes…{#ch10_s_190}"
    # JA[null]: （げっ……）
    jump ch10_1463

    # ==== SCENE 1461 ====
label ch10_1461:
    $ fade_fx("kitchen", new_music="t29")
    $ ps2_ambience(audio.sfx_0044)
    # サイト：そんなにダメといわなくても……。  [voice 10198]
    $ show_sprites(("si 1 sad", "s 3 sad"))
    voice "ch10_s_146"
    s "You don't have to say 'no' so firmly… {#ch10_s_146}"
    # JA[10198]: サイト：そんなにダメといわなくても……。
    # シエスタ：そうなんですけど、 / とにかく見ていて危なっかしくて。  [voice 14481]
    $ show_sprites(("si 1 angry", "s 3 sad"))
    voice "ch10_si_051"
    si "I know, but she's just too risky / to watch… {#ch10_si_051}"
    # JA[14481]: シエスタ：そうなんですけど、 / とにかく見ていて危なっかしくて。
    # シエスタ：ナイフの使い方も、カマドの使い方も……。  [voice 14482]
    $ show_sprites(("si 1 sad", "s 3 sad"))
    voice "ch10_si_052"
    si "The way she uses a knife, the way she uses the stove… {#ch10_si_052}"
    # JA[14482]: シエスタ：ナイフの使い方も、カマドの使い方も……。
    # （い、いいとこなしだな）  [voice null]
    $ show_sprites(("si 1 sad", "s 1 sad"))
    th "Nothing she does is any good.{#ch10_s_147}"
    # JA[null]: （い、いいとこなしだな）
    jump ch10_1463

    # ==== SCENE 1462 ====
label ch10_1462:
    $ fade_fx("kitchen", new_music="t29")
    $ ps2_ambience(audio.sfx_0044)
    # サイト：別にいいんじゃないの？  [voice 10199]
    $ show_sprites(("si 1 sad", "s 1"))
    voice "ch10_s_148"
    s "I don't think it's a problem, do you? {#ch10_s_148}"
    # JA[10199]: サイト：別にいいんじゃないの？
    # ハルナ：そ、そうよそうよ！  [voice 1983]
    $ show_sprites(("ha 1 angry", "s 1"))
    voice "ch10_h_123"
    ha "R-Right, right! {#ch10_h_123}"
    # JA[1983]: ハルナ：そ、そうよそうよ！
    $ tndl(-30)
    # シエスタ：ですけど……。 / ダメになった食材はしっかりお給金に / 響くわけで……。  [voice 14483]
    $ show_sprites(("si 4 sad", "s 1"))
    voice "ch10_si_053"
    si "But… the ingredients she ruins come straight out of / her wages… {#ch10_si_053}"
    # JA[14483]: シエスタ：ですけど……。 / ダメになった食材はしっかりお給金に / 響くわけで……。
    # シエスタ：ハルナさん……。 / どうもそういうお金に無頓着みたいなんです。  [voice 14484]
    $ show_sprites(("si 1 sad", "s 1"))
    voice "ch10_si_054"
    si "Haruna-san… / She seems completely careless about money. {#ch10_si_054}"
    # JA[14484]: シエスタ：ハルナさん……。 / どうもそういうお金に無頓着みたいなんです。
    # サイト：そ、そうなの？  [voice 10200]
    $ show_sprites(("si 1 sad", "s 3 sad"))
    voice "ch10_s_149"
    s "R-Really? {#ch10_s_149}"
    # JA[10200]: サイト：そ、そうなの？
    # シエスタ：カマドにもどんどん薪をくべちゃって……。 / 薪代も結構バカにならないんですよ？  [voice 14485]
    $ show_sprites(("si 1 angry", "s 3 sad"))
    voice "ch10_si_055"
    si "She keeps piling wood onto the stove… / The firewood bill is no joke, you know? {#ch10_si_055}"
    # JA[14485]: シエスタ：カマドにもどんどん薪をくべちゃって……。 / 薪代も結構バカにならないんですよ？
    jump ch10_1463

    # ==== SCENE 1463 (конвергенция; move() → возврат к карте) ====
label ch10_1463:
    $ fade_fx("kitchen", new_music="t29")
    $ ps2_ambience(audio.sfx_0044)
    # ハルナ：し、仕方ないじゃないですか。 / こんなカマドなんか、初めて見るんだもの。 / 木を燃やしたりするのも……。  [voice 1984]
    $ show_sprites(("si 4 sad", "ha 1 angry"))
    voice "ch10_h_124"
    ha "I-It can't be helped, can it? / I've never seen a stove like this before. / Even lighting the wood… {#ch10_h_124}"
    # JA[1984]: ハルナ：し、仕方ないじゃないですか。 / こんなカマドなんか、初めて見るんだもの。 / 木を燃やしたりするのも……。
    # シエスタ：それじゃあ、ますます料理なんて / お任せできません。  [voice 14486]
    $ show_sprites(("si 1 sad", "ha 1 angry"))
    voice "ch10_si_056"
    si "Then I'm even less able to let you / handle the cooking. {#ch10_si_056}"
    # JA[14486]: シエスタ：それじゃあ、ますます料理なんて / お任せできません。
    # シエスタ：そ、それにサイトさんには、 / 美味しい料理を食べてもらいたいですし……。  [voice 14487]
    $ show_sprites(("si 1 shy", "ha 1 angry"))
    voice "ch10_si_057"
    si "B-Besides, I want Saito-san / to eat something delicious… {#ch10_si_057}"
    # JA[14487]: シエスタ：そ、それにサイトさんには、 / 美味しい料理を食べてもらいたいですし……。
    # シエスタ：というかですね。わたしの作った料理を / 食べてもらいたい、というか…… / なんていうか……いやだもう……。  [voice 14488]
    $ show_sprites(("si 4 shy", "ha 1 angry"))
    voice "ch10_si_058"
    si "I mean, I want you to eat what I've cooked… / or rather… I don't know… oh, never mind… {#ch10_si_058}"
    # JA[14488]: シエスタ：というかですね。わたしの作った料理を / 食べてもらいたい、というか…… / なんていうか……いやだもう……。
    # ハルナ：う……。  [voice 1985]
    $ show_sprites(("si 4 shy", "ha 1 sad"))
    voice "ch10_h_125"
    ha "Ugh… {#ch10_h_125}"
    # JA[1985]: ハルナ：う……。
    # サイト：ま、まあまあ。 / ここはシエスタの言うことに従おうよ。 / なんていっても、メイドの先輩なんだし。  [voice 10201]
    $ show_sprites(("s 3 sad",))
    voice "ch10_s_150"
    s "W-Wait, wait. / Let's just do what Siesta says. / She is the senior maid, after all. {#ch10_s_150}"
    # JA[10201]: サイト：ま、まあまあ。 / ここはシエスタの言うことに従おうよ。 / なんていっても、メイドの先輩なんだし。
    # ハルナ：平賀くんがそう言うなら。  [voice 1986]
    $ show_sprites(("ha 1", "s 3 sad"))
    voice "ch10_h_126"
    ha "If Hiraga-kun says so… {#ch10_h_126}"
    # JA[1986]: ハルナ：平賀くんがそう言うなら。
    # サイト：シエスタが料理作るとこ見ててさ、 / 覚えたら、そのうち作ってみたらいいじゃない。  [voice 10202]
    $ show_sprites(("ha 1", "s 1"))
    voice "ch10_s_151"
    s "Watch Siesta cook, memorize it, / and try making it yourself one of these days. {#ch10_s_151}"
    # JA[10202]: サイト：シエスタが料理作るとこ見ててさ、 / 覚えたら、そのうち作ってみたらいいじゃない。
    # ハルナ：うん。  [voice 1987]
    voice "ch10_h_127"
    ha "Okay. "
    # JA[1987]: ハルナ：うん。
    # サイト：春奈の料理、楽しみにしてっからさ。  [voice 10203]
    $ show_sprites(("ha 1", "s 1 happy"))
    voice "ch10_s_152"
    s "I'm looking forward to your cooking, Haruna. {#ch10_s_152}"
    # JA[10203]: サイト：春奈の料理、楽しみにしてっからさ。
    # サイト：じゃあ、今日はここで、 / シエスタの料理を勉強してから、 / 部屋に戻るとしようか。  [voice 10204]
    $ show_sprites(("ha 1", "s 1"))
    voice "ch10_s_153"
    s "Well then, let's learn from Siesta's cooking here, / then head back to our rooms. {#ch10_s_153}"
    # JA[10204]: サイト：じゃあ、今日はここで、 / シエスタの料理を勉強してから、 / 部屋に戻るとしようか。
    # ハルナ：うん。  [voice 1988]
    voice "ch10_h_128"
    ha "Okay. "
    # JA[1988]: ハルナ：うん。
    stop se1
    stop music fadeout 1.0
    $ show_sprites(None)
    return

    # ==== SCENE 1464 (коридор) ====
label ch10_1464:
    $ fade_fx("hallway", new_music="t7")
    # （……あれ？ / キュルケと春奈だ）  [voice null]
    $ show_sprites(("k 1", "ha 1"))
    th "Huh? / It's Kirche and Haruna.{#ch10_s_154}"
    # JA[null]: （……あれ？ / キュルケと春奈だ）
    # （何やってんだ……２人とも……）  [voice null]
    th "What are they doing… both of them…{#ch10_s_155}"
    # JA[null]: （何やってんだ……２人とも……）
    # ハルナ：はぁ、うらやましいです。 / ふにふにのぽよぽよです。  [voice 1989]
    $ show_sprites(("k 1", "ha 1 sad"))
    voice "ch10_h_129"
    ha "Ah, I'm so jealous. / All squishy and bouncy. {#ch10_h_129}"
    # JA[1989]: ハルナ：はぁ、うらやましいです。 / ふにふにのぽよぽよです。
    # （……ぐはっ、女の子の秘密の会話か？）  [voice null]
    th "Ugh… are they having a secret girl talk?{#ch10_s_156}"
    # JA[null]: （……ぐはっ、女の子の秘密の会話か？）
    # キュルケ：別にそんなにいいものでもないわよ。 / でもまあ、無いよりあったほうがいいわよね。  [voice 3093]
    voice "ch10_k_002"
    k "It's not that great, you know. / But still, having it is better than not. {#ch10_k_002}"
    # JA[3093]: キュルケ：別にそんなにいいものでもないわよ。 / でもまあ、無いよりあったほうがいいわよね。
    # ハルナ：本当。 / どうやったらそんなに大きくなれるんですか？  [voice 1990]
    voice "ch10_h_130"
    ha "Really. / How do you get them so big? {#ch10_h_130}"
    # JA[1990]: ハルナ：本当。 / どうやったらそんなに大きくなれるんですか？
    # キュルケ：そうねえ……。  [voice 3094]
    $ show_sprites(("k 4", "ha 1 sad"))
    voice "ch10_k_003"
    k "Well, let me see… {#ch10_k_003}"
    # JA[3094]: キュルケ：そうねえ……。
    # （……き、キュルケのあの胸の秘密？）  [voice null]
    th "…Kirche's secret of the chest?{#ch10_s_157}"
    # JA[null]: （……き、キュルケのあの胸の秘密？）
    menu:
        "I'm curious {#ch10_choice_028}":
            jump ch10_1465
        "I'm not curious {#ch10_choice_029}":
            jump ch10_1466
        "Girls are so bold {#ch10_choice_030}":
            jump ch10_1467

    # ==== SCENE 1465 ====
label ch10_1465:
    $ fade_fx("hallway", new_music="t7")
    # （……すいません、めちゃめちゃ興味あります）  [voice null]
    $ show_sprites(("k 4", "ha 1 sad"))
    th "……Sorry, I'm intensely curious.{#ch10_s_158}"
    # JA[null]: （……すいません、めちゃめちゃ興味あります）
    $ tndl(-30)
    # キュルケ：う～ん？  [voice 3095]
    $ show_sprites(("k 1", "ha 1 sad"))
    voice "ch10_k_004"
    k "Hmm? "
    # JA[3095]: キュルケ：う～ん？
    # ハルナ：もったいぶらないで教えてください！  [voice 1991]
    $ show_sprites(("k 1", "ha 1 angry"))
    voice "ch10_h_131"
    ha "Don't keep us in suspense, tell me! {#ch10_h_131}"
    # JA[1991]: ハルナ：もったいぶらないで教えてください！
    # キュルケ：うふふ、じゃあ、ひとつだけね。  [voice 3096]
    $ show_sprites(("k 1 happy", "ha 1 angry"))
    voice "ch10_k_005"
    k "Heh heh, just one thing, then. {#ch10_k_005}"
    # JA[3096]: キュルケ：うふふ、じゃあ、ひとつだけね。
    jump ch10_1468

    # ==== SCENE 1466 ====
label ch10_1466:
    $ fade_fx("hallway", new_music="t7")
    # （べ、別に興味なんてないさ。 / ほ、ほんとのほんとに。 / だからこれは聞いてるわけじゃなくて）  [voice null]
    $ show_sprites(("k 4", "ha 1 sad"))
    th "N-No, I'm not curious at all. / H-Honestly, really. / So this isn't me listening in.{#ch10_s_159}"
    # JA[null]: （べ、別に興味なんてないさ。 / ほ、ほんとのほんとに。 / だからこれは聞いてるわけじゃなくて）
    # （耳に入ってきてるだけなのです。 / 神に誓って、そうなのです）  [voice null]
    th "It's just reaching my ears. / I swear on the gods, that's true.{#ch10_s_160}"
    # JA[null]: （耳に入ってきてるだけなのです。 / 神に誓って、そうなのです）
    $ tndl(30)
    # キュルケ：う～ん？  [voice 3097]
    $ show_sprites(("k 1", "ha 1 sad"))
    voice "ch10_k_006"
    k "Hmm? "
    # JA[3097]: キュルケ：う～ん？
    # キュルケ：ライオンがどうして強いのか分かる？ / それは、もともと強いからよ。  [voice 3098]
    $ show_sprites(("k 1 happy", "ha 1 sad"))
    voice "ch10_k_007"
    k "You know why a lion is strong? / It's because it was strong to begin with. {#ch10_k_007}"
    # JA[3098]: キュルケ：ライオンがどうして強いのか分かる？ / それは、もともと強いからよ。
    # ハルナ：へっ？  [voice 1992]
    voice "ch10_h_132"
    ha "Huh? {#ch10_h_132}"
    # JA[1992]: ハルナ：へっ？
    # キュルケ：それと同じ。 / わたしには理由は分からないし、 / 説明もできないの。  [voice 3099]
    $ show_sprites(("k 1", "ha 1 sad"))
    voice "ch10_k_008"
    k "It's the same. / I don't know the reason myself, / and I can't explain it. {#ch10_k_008}"
    # JA[3099]: キュルケ：それと同じ。 / わたしには理由は分からないし、 / 説明もできないの。
    # ハルナ：ええ～～っ！ / そんなぁ！  [voice 1993]
    $ show_sprites(("k 1", "ha 1 angry"))
    voice "ch10_h_133"
    ha "Ehhh!! / No way! {#ch10_h_133}"
    # JA[1993]: ハルナ：ええ～～っ！ / そんなぁ！
    # キュルケ：まあ、そうねぇ。 / ひとつアドバイスをするなら……。  [voice 3100]
    $ show_sprites(("k 1 happy", "ha 1 angry"))
    voice "ch10_k_009"
    k "Well, well. / If I were to give you one piece of advice… {#ch10_k_009}"
    # JA[3100]: キュルケ：まあ、そうねぇ。 / ひとつアドバイスをするなら……。
    jump ch10_1468

    # ==== SCENE 1467 ====
label ch10_1467:
    $ fade_fx("hallway", new_music="t7")
    # （……お、女の子って大胆だなあ）  [voice null]
    $ show_sprites(("k 4", "ha 1 sad"))
    th "Oh, girls are awfully bold, aren't they.{#ch10_s_161}"
    # JA[null]: （……お、女の子って大胆だなあ）
    # ハルナ：はあ、張りのあるふにふにのぽよぽよ。 / いったい何が詰まってるんですか！？  [voice 1994]
    $ show_sprites(("k 4", "ha 4 sad"))
    voice "ch10_h_134"
    ha "Ah, so firm and squishy and bouncy. / What on earth is inside there!? {#ch10_h_134}"
    # JA[1994]: ハルナ：はあ、張りのあるふにふにのぽよぽよ。 / いったい何が詰まってるんですか！？
    # キュルケ：し、知らないわよ！  [voice 3101]
    $ show_sprites(("k 1 angry", "ha 4 sad"))
    voice "ch10_k_010"
    k "I-I don't know! {#ch10_k_010}"
    # JA[3101]: キュルケ：し、知らないわよ！
    # キュルケ：分かったわ。 / ねぇ、ハルナ。 / 大きくなる方法をひとつ教えてあげる。  [voice 3102]
    $ show_sprites(("k 1", "ha 4 sad"))
    voice "ch10_k_011"
    k "All right. / Listen, Haruna. / I'll tell you one way to make them bigger. {#ch10_k_011}"
    # JA[3102]: キュルケ：分かったわ。 / ねぇ、ハルナ。 / 大きくなる方法をひとつ教えてあげる。
    jump ch10_1468

    # ==== SCENE 1468 (конвергенция; move() → возврат к карте) ====
label ch10_1468:
    $ fade_fx("hallway", new_music="t7")
    # キュルケ：うふふ、それはね。 / 恋よ。  [voice 3103]
    $ show_sprites(("k 4 happy", "ha 1 angry"))
    voice "ch10_k_012"
    k "Heh heh, it's this. / It's love. {#ch10_k_012}"
    # JA[3103]: キュルケ：うふふ、それはね。 / 恋よ。
    # ハルナ：こ、恋ですか。  [voice 1995]
    $ show_sprites(("k 4 happy", "ha 1 sad"))
    voice "ch10_h_135"
    ha "L-Love? {#ch10_h_135}"
    # JA[1995]: ハルナ：こ、恋ですか。
    # キュルケ：それもうーんと情熱的なのをね。 / 恋のドキドキが女の子をキレイに / するってこと。  [voice 3104]
    $ show_sprites(("k 1 happy", "ha 1 sad"))
    voice "ch10_k_013"
    k "And a really passionate one, at that. / The thrill of love is what makes a girl beautiful. {#ch10_k_013}"
    # JA[3104]: キュルケ：それもうーんと情熱的なのをね。 / 恋のドキドキが女の子をキレイに / するってこと。
    # ハルナ：こ、恋ならしてると思うんだけどな……。  [voice 1996]
    voice "ch10_h_136"
    ha "B-But I think I'm already in love… {#ch10_h_136}"
    # JA[1996]: ハルナ：こ、恋ならしてると思うんだけどな……。
    # キュルケ：たぶん、情熱が足りないのよ。 / もっと恋焦がれなくっちゃ。  [voice 3105]
    $ show_sprites(("k 4", "ha 1 sad"))
    voice "ch10_k_014"
    k "Maybe your passion isn't enough. / You have to long for someone more. {#ch10_k_014}"
    # JA[3105]: キュルケ：たぶん、情熱が足りないのよ。 / もっと恋焦がれなくっちゃ。
    # ハルナ：はい、先生！  [voice 1997]
    $ show_sprites(("k 4", "ha 1 angry"))
    voice "ch10_h_137"
    ha "Yes, Sensei! {#ch10_h_137}"
    # JA[1997]: ハルナ：はい、先生！
    # （はぁ～～。 / でも、女の子も大変なんだな……。 / あれ、でも仕事はどうしたんだろ？）  [voice null]
    th "Ahh… girls have it rough too. / Wait, but what happened to the work?{#ch10_s_162}"
    # JA[null]: （はぁ～～。 / でも、女の子も大変なんだな……。 / あれ、でも仕事はどうしたんだろ？）
    stop music fadeout 1.0
    $ show_sprites(None)
    return

    # ==== DATE: SCENE 1174 (вечер, библиотека) ====
label date_haruna_ch10:
    # portrait_choice вызывается через call → этот label обязан закончиться return.
    $ fade_fx("hallway_down_night", new_music="t16")
    # （……劇団からの誘いの件、 / 春奈はどうするつもりなんだろう？）  [voice null]
    $ show_sprites(("s 1 sad",))
    th "So, about the troupe's offer… / What does Haruna plan to do?{#ch10_s_163}"
    # JA[null]: （……劇団からの誘いの件、 / 春奈はどうするつもりなんだろう？）
    # （あれ？ / 書庫に明かりが……。 / こんな時間に誰かいるのか？）  [voice null]
    th "Huh? / The library is lit… / Someone's here at this hour?{#ch10_s_164}"
    # JA[null]: （あれ？ / 書庫に明かりが……。 / こんな時間に誰かいるのか？）
    $ show_sprites(None)
    $ fade_fx("ha_writing_2", type="cg")
    # ハルナ：ここにｙの値を代入して……と。  [voice 1711]

    voice "ch10_h_138"
    ha "Here I substitute the value of y… and so on. {#ch10_h_138}"
    # JA[1711]: ハルナ：ここにｙの値を代入して……と。
    # サイト：な、何してるんだよ！？ / 春奈……。  [voice 9105]
    voice "ch10_s_165"
    s "W-What are you doing!? / Haruna… {#ch10_s_165}"
    # JA[9105]: サイト：な、何してるんだよ！？ / 春奈……。
    # ハルナ：あ、平賀くんっ。  [voice 1712]
    $ fade_fx("ha_writing", type="cg")
    voice "ch10_h_139"
    ha "Ah, Hiraga-kun! {#ch10_h_139}"
    # JA[1712]: ハルナ：あ、平賀くんっ。
    # ハルナ：せっかく教科書も戻ってきたし、 / 学校の勉強もしておかないと……って思って。  [voice 1713]
    voice "ch10_h_140"
    ha "Now that the textbooks are back, / I thought I should keep up with my school studies… {#ch10_h_140}"
    # JA[1713]: ハルナ：せっかく教科書も戻ってきたし、 / 学校の勉強もしておかないと……って思って。
    # サイト：な、なにもこんな異世界に来てまで / 勉強しなくてもいいのに……。  [voice 9106]
    voice "ch10_s_166"
    s "W-Why push yourself to study even here, / in another world… {#ch10_s_166}"
    # JA[9106]: サイト：な、なにもこんな異世界に来てまで / 勉強しなくてもいいのに……。
    # ハルナ：でも、無事に日本に帰れた時に / 勉強が遅れていると困るし……。  [voice 1714]
    $ fade_fx("ha_writing_2", type="cg")
    voice "ch10_h_141"
    ha "But if we return to Japan safely, / I'll be behind in my studies… {#ch10_h_141}"
    # JA[1714]: ハルナ：でも、無事に日本に帰れた時に / 勉強が遅れていると困るし……。
    # （おいおい、それだったら俺なんて大変だよ）  [voice null]
    th "Hey now, if that's the case, I'm in trouble too.{#ch10_s_167}"
    # JA[null]: （おいおい、それだったら俺なんて大変だよ）
    # ハルナ：どうしたの、平賀くん。 / 青くなって。  [voice 1715]
    voice "ch10_h_142"
    ha "What's wrong, Hiraga-kun. / You've gone pale. {#ch10_h_142}"
    # JA[1715]: ハルナ：どうしたの、平賀くん。 / 青くなって。
    # ハルナ：もしかして、そーゆーの全然 / 考えてなかった？  [voice 1716]
    voice "ch10_h_143"
    ha "Could it be you hadn't thought / about that at all? {#ch10_h_143}"
    # JA[1716]: ハルナ：もしかして、そーゆーの全然 / 考えてなかった？
    # サイト：はい。  [voice 9107]
    voice "ch10_s_168"
    s "Yes. {#ch10_s_168}"
    # JA[9107]: サイト：はい。
    # サイト：学校も試験もなんにもないのが / ここの暮らしのいいところだと / ちょっぴり考えてました。  [voice 9108]
    voice "ch10_s_169"
    s "I was thinking that no school, no exams, / nothing at all, is the good part of life here. {#ch10_s_169}"
    # JA[9108]: サイト：学校も試験もなんにもないのが / ここの暮らしのいいところだと / ちょっぴり考えてました。
    # ハルナ：……。  [voice null]
    ha "…… "
    # JA[null]: ハルナ：……。
    # ハルナ：ねえ、どうして？ / どうしてそんなに平賀くんは強いの？  [voice 1717]
    voice "ch10_h_145"
    ha "Say, why? / Why are you so strong, Hiraga-kun? {#ch10_h_145}"
    # JA[1717]: ハルナ：ねえ、どうして？ / どうしてそんなに平賀くんは強いの？
    # サイト：……？ / 俺が強い？  [voice 9109]
    voice "ch10_s_170"
    s "…? / Me, strong? {#ch10_s_170}"
    # JA[9109]: サイト：……？ / 俺が強い？
    # ハルナ：平賀くん。 / こんな世界で不安じゃないの？  [voice 1718]
    voice "ch10_h_146"
    ha "Hiraga-kun. / Aren't you scared in a world like this? {#ch10_h_146}"
    # JA[1718]: ハルナ：平賀くん。 / こんな世界で不安じゃないの？
    # ハルナ：知り合いもいない。 / 家族もいない。 / 文字も読めない……。  [voice 1719]
    voice "ch10_h_147"
    ha "No acquaintances. / No family. / Can't even read the letters… {#ch10_h_147}"
    # JA[1719]: ハルナ：知り合いもいない。 / 家族もいない。 / 文字も読めない……。
    # ハルナ：貴族がいるだけじゃなくて、 / 魔法なんてものが実在してて、 / 戦争まで起こってる。  [voice 1720]
    voice "ch10_h_148"
    ha "There are nobles, magic really exists, / and there's even a war going on. {#ch10_h_148}"
    # JA[1720]: ハルナ：貴族がいるだけじゃなくて、 / 魔法なんてものが実在してて、 / 戦争まで起こってる。
    # ハルナ：壊れそうなくらい怖い状況なのに……。  [voice 1721]
    voice "ch10_h_149"
    ha "It's a frightening situation, enough to break you… and yet. {#ch10_h_149}"
    # JA[1721]: ハルナ：壊れそうなくらい怖い状況なのに……。
    # サイト：……。  [voice 9110]
    voice "ch10_s_171"
    s "…… "
    # JA[9110]: サイト：……。
    # ハルナ：今、勉強してたのもね、元いた世界で / やってたことしてないと、怖くて怖くて / おかしくなっちゃいそうだったから。  [voice 1722]
    voice "ch10_h_150"
    ha "The reason I was studying just now: unless I do / what I used to do back home, I get so scared / I feel like I'll lose my mind. {#ch10_h_150}"
    # JA[1722]: ハルナ：今、勉強してたのもね、元いた世界で / やってたことしてないと、怖くて怖くて / おかしくなっちゃいそうだったから。
    # ハルナ：平賀くん……。 / 私……怖いよ……。  [voice 1723]
    voice "ch10_h_151"
    ha "Hiraga-kun… / I'm… scared… {#ch10_h_151}"
    # JA[1723]: ハルナ：平賀くん……。 / 私……怖いよ……。
    menu:
        "......I don't understand complicated things. {#ch10_choice_031}":
            jump ch10_1175
        "Don't overthink it! {#ch10_choice_032}":
            jump ch10_1176
        "Now that you mention it, maybe I'm worried. {#ch10_choice_033}":
            jump ch10_1177

    # ==== DATE: SCENE 1175 ====
label ch10_1175:
    $ fade_fx("ha_writing_2", type="cg")
    # サイト：難しいことは分かんないよ。 / それに、俺は春奈が思ってるほど強くないし。  [voice 9111]
    voice "ch10_s_172"
    s "I don't understand complicated things. / Besides, I'm not as strong as Haruna thinks. {#ch10_s_172}"
    # JA[9111]: サイト：難しいことは分かんないよ。 / それに、俺は春奈が思ってるほど強くないし。
    # ハルナ：えっ？  [voice 1724]
    voice "ch10_h_152"
    ha "Eh? {#ch10_h_152}"
    # JA[1724]: ハルナ：えっ？
    # サイト：多分、横暴なご主人様に引きずりまわされて、 / 考えるヒマもないだけだよ。  [voice 9112]
    voice "ch10_s_173"
    s "Probably I'm just being dragged around by a tyrannical master / and have no time to think. {#ch10_s_173}"
    # JA[9112]: サイト：多分、横暴なご主人様に引きずりまわされて、 / 考えるヒマもないだけだよ。
    # サイト：全力で走ってたら、怖いと考えるヒマも / ないだろ？  [voice 9113]
    voice "ch10_s_174"
    s "If you run with all your might, you don't have time / to be scared, do you? {#ch10_s_174}"
    # JA[9113]: サイト：全力で走ってたら、怖いと考えるヒマも / ないだろ？
    # サイト：悩んでいても始まらないから……。 / だから、全力で走ってるだけだし。  [voice 9114]
    voice "ch10_s_175"
    s "Brooding won't change anything… / So I'm just running with everything I've got. {#ch10_s_175}"
    # JA[9114]: サイト：悩んでいても始まらないから……。 / だから、全力で走ってるだけだし。
    $ fade_fx("ha_writing", type="cg")
    # ハルナ：……。  [voice null]
    ha "…… "
    # JA[null]: ハルナ：……。
    jump ch10_1178

    # ==== DATE: SCENE 1176 ====
label ch10_1176:
    $ fade_fx("ha_writing_2", type="cg")
    # サイト：考えすぎちゃダメだって。 / 世界がどーこーとか考えても、 / 俺達にはどうしようもないし。  [voice 9115]
    voice "ch10_s_176"
    s "Don't overthink it. / Even if you worry about the world this way or that, / there's nothing we can do about it. {#ch10_s_176}"
    # JA[9115]: サイト：考えすぎちゃダメだって。 / 世界がどーこーとか考えても、 / 俺達にはどうしようもないし。
    # サイト：とりあえず、目の前にある自分と / 仲間のピンチをしのぐのが精一杯 / なんだから……。  [voice 9116]
    voice "ch10_s_177"
    s "For now, all I can do is protect myself / and my friends from the trouble right in front of us… {#ch10_s_177}"
    # JA[9116]: サイト：とりあえず、目の前にある自分と / 仲間のピンチをしのぐのが精一杯 / なんだから……。
    # ハルナ：そっか、大切なのは、 / 『飛び込む勇気と闘い続ける力』 / なのかな。  [voice 1725]
    $ fade_fx("ha_writing", type="cg")
    voice "ch10_h_154"
    ha "I see. So what matters is / 'the courage to jump in and the strength to keep fighting' — is that it? {#ch10_h_154}"
    # JA[1725]: ハルナ：そっか、大切なのは、 / 『飛び込む勇気と闘い続ける力』 / なのかな。
    # サイト：そんな立派なものじゃないよ。 / 『使い魔のことを考えない横暴なご主人様』の / せいなんだし。  [voice 9117]
    voice "ch10_s_178"
    s "It's not anything noble. / It's the doing of a 'tyrannical master who never thinks of his familiar'. {#ch10_s_178}"
    # JA[9117]: サイト：そんな立派なものじゃないよ。 / 『使い魔のことを考えない横暴なご主人様』の / せいなんだし。
    jump ch10_1178

    # ==== DATE: SCENE 1177 ====
label ch10_1177:
    $ fade_fx("ha_writing_2", type="cg")
    # サイト：言われてみれば不安だよな……。 / 俺、なんでこんなことになってるんだ？  [voice 9118]
    voice "ch10_s_179"
    s "Now that you mention it, I am worried… / Why did I end up in a mess like this? {#ch10_s_179}"
    # JA[9118]: サイト：言われてみれば不安だよな……。 / 俺、なんでこんなことになってるんだ？
    # ハルナ：ちょ、ちょっと！ / 平賀くん！ / 落ち込まないで！  [voice 1726]
    voice "ch10_h_155"
    ha "W-Wait! / Hiraga-kun! / Don't get depressed! {#ch10_h_155}"
    # JA[1726]: ハルナ：ちょ、ちょっと！ / 平賀くん！ / 落ち込まないで！
    # サイト：そ、そうだよな！ / 考えたって始まらないよな。  [voice 9119]
    voice "ch10_s_180"
    s "R-Right! / Brooding won't help, will it! {#ch10_s_180}"
    # JA[9119]: サイト：そ、そうだよな！ / 考えたって始まらないよな。
    $ fade_fx("ha_writing", type="cg")
    # ハルナ：くすっ。 / 立ち直りが早いね。 / うらやましい……。  [voice 1727]
    voice "ch10_h_156"
    ha "Heh. / You bounce back quickly. / I envy that… {#ch10_h_156}"
    # JA[1727]: ハルナ：くすっ。 / 立ち直りが早いね。 / うらやましい……。
    jump ch10_1178

    # ==== DATE: SCENE 1178 (финал) ====
label ch10_1178:
    $ fade_fx("ha_writing", type="cg")
    # ハルナ：やっぱり、平賀くんは強いよ。  [voice 1728]
    voice "ch10_h_157"
    ha "After all, Hiraga-kun is strong. {#ch10_h_157}"
    # JA[1728]: ハルナ：やっぱり、平賀くんは強いよ。
    # サイト：そ、そっかな……。  [voice 9120]
    voice "ch10_s_181"
    s "I-Is that so… {#ch10_s_181}"
    # JA[9120]: サイト：そ、そっかな……。
    # ハルナ：でも、少しは勉強を進めておいた方が / いいと思うわ。  [voice 1729]
    voice "ch10_h_158"
    ha "But I think it'd be better to study at least a little. {#ch10_h_158}"
    # JA[1729]: ハルナ：でも、少しは勉強を進めておいた方が / いいと思うわ。
    # サイト：うっ……。  [voice 9121]
    voice "ch10_s_182"
    s "Ugh… {#ch10_s_182}"
    # JA[9121]: サイト：うっ……。
    # ハルナ：そうだ！ / このまま一緒に勉強会をしましょうよ！  [voice 1730]
    voice "ch10_h_159"
    ha "That's it! / Let's keep studying together like this! {#ch10_h_159}"
    # JA[1730]: ハルナ：そうだ！ / このまま一緒に勉強会をしましょうよ！
    # サイト：え、ええっ！  [voice 9122]
    voice "ch10_s_183"
    s "E-Eh?! {#ch10_s_183}"
    # JA[9122]: サイト：え、ええっ！
    # ハルナ：ほらほら、じゃあ英語のテキストからよ！ / ここの英文を訳して？  [voice 1731]
    voice "ch10_h_160"
    ha "Come on, start with the English text! / Translate this sentence for me? {#ch10_h_160}"
    # JA[1731]: ハルナ：ほらほら、じゃあ英語のテキストからよ！ / ここの英文を訳して？
    # サイト：ええと、 / 『いつも物事の明るい側面を見ていよう』？  [voice 9123]
    voice "ch10_s_184"
    s "Well, / 'Always look on the bright side of things'? {#ch10_s_184}"
    # JA[9123]: サイト：ええと、 / 『いつも物事の明るい側面を見ていよう』？
    # ハルナ：『いつも良い方に考えよう』の方が訳としては / いいんじゃないかな？  [voice 1732]
    voice "ch10_h_161"
    ha "'Always look on the brighter side' sounds better / as a translation, don't you think? {#ch10_h_161}"
    # JA[1732]: ハルナ：『いつも良い方に考えよう』の方が訳としては / いいんじゃないかな？
    # サイト：じゃあ、次は？  [voice 9124]
    voice "ch10_s_185"
    s "Then, next one? {#ch10_s_185}"
    # JA[9124]: サイト：じゃあ、次は？
    # ハルナ：『でも、その後、思いもよらないことが / 起きたのだ』……ね。  [voice 1733]
    voice "ch10_h_162"
    ha "'But after that, something happened / I never expected'… right? {#ch10_h_162}"
    # JA[1733]: ハルナ：『でも、その後、思いもよらないことが / 起きたのだ』……ね。
    $ show_sprites(None)
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # null：………。 / ……。 / …。  [voice null]
    th "……… / …… / …"
    # JA[null]: null：………。 / ……。 / …。
    # （そのまま、しばらく勉強会は続いた。 / こうしてると、異世界にいるなんて、 / とても信じられなくて）  [voice null]
    th "The study session went on like that for a while. / Sitting here like this, I can hardly believe / we're in another world.{#ch10_s_187}"
    # JA[null]: （そのまま、しばらく勉強会は続いた。 / こうしてると、異世界にいるなんて、 / とても信じられなくて）
    # （でも、朝日が昇れば、 / またいつもの世界に戻る）  [voice null]
    th "But once the sun rises, / we'll be back in our usual world.{#ch10_s_188}"
    # JA[null]: （でも、朝日が昇れば、 / またいつもの世界に戻る）
    # （春奈のために、 / 俺ができることって何だろう？）  [voice null]
    th "What can I do for Haruna's sake?{#ch10_s_189}"
    # JA[null]: （春奈のために、 / 俺ができることって何だろう？）
    # [COFFEE] → $ pause(1.0); → next scene 467 = глава 12.
    pause(1.0)
    stop music fadeout 1.0
    # date() → scene 467. Возврат из call → узел选择 после portrait_choice → jump ch11.
    return

