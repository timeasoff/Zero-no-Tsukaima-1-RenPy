# Глава 14, часть 2 (сцены 1485–1488): поиски Уэзерби по маршрутам.
# Источник: ps2_source/chapters/chapter_15_私のお兄ちゃん.txt (SCENE 1485-1488).

label ch14_2:
    $ show_sprites(None)

label ch14_2_scene_1485:

    # [BG       stage    image=+64, level=200]
    $ fade_fx("royal_hallway_night", new_music="t7")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+8]

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：……。  [voice 10150]
    $ show_sprites(("s 2",))
    voice "ch14_s_061"
    s "…{#ch14_s_061}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：う～ん、
    $ show_sprites(("k 1", "s 2"))
    voice "ch14_k_051"
    k "Mm, Weatherby isn't here either.{#ch14_k_051}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：まあ、俺達の推理がホントなら、
    $ show_sprites(("k 1", "s 4 sad"))
    voice "ch14_s_062"
    s "Well, if our deduction is right, she shouldn't be here anyway.{#ch14_s_062}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：そうかしら？
    $ show_sprites(("k 4", "s 4 sad"))
    voice "ch14_k_052"
    k "You think so? The castle must be one of their ultimate targets. She might be here to keep an eye on it.{#ch14_k_052}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：どんなことを企んでるのか、分からないしね。  [voice 3075]
    $ show_sprites(("k 1", "s 4 sad"))
    voice "ch14_k_053"
    k "We don't know what she's planning.{#ch14_k_053}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：そ、そうだよな……。  [voice 10152]
    $ show_sprites(("k 1", "s 2 sad"))
    voice "ch14_s_063"
    s "Y-Yes, I guess…{#ch14_s_063}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # → next scene 1485 (стаб) → продолжение: слежка за Уэзерби (сцена 593)
    jump ch14_1_map588

label ch14_2_scene_1486:

    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night", new_music="t7")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+8]

    $ ps2_ambience(audio.sfx_0037)
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：ここには、ウェザリーはいないみたい……。  [voice 3076]
    $ show_sprites(("k 1",))
    voice "ch14_k_054"
    k "Weatherby isn't here either…{#ch14_k_054}"

    # [SPRITE   lay6     x=-96, y=0]
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：ああ、そうだな。  [voice 10153]
    $ show_sprites(("k 1", "s 2"))
    voice "ch14_s_064"
    s "Yeah, I suppose.{#ch14_s_064}"

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：見てみてダーリン。
    $ show_sprites(("k 1 happy", "s 2"))
    voice "ch14_k_055"
    k "Look, darling. This place is full of couples.{#ch14_k_055}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：げっ。
    $ show_sprites(("k 1 happy", "s 4 sad"))
    voice "ch14_s_065"
    s "Ugh. Well, it is a pretty romantic spot.{#ch14_s_065}"

    # [SPRITE   lay6     image=+717, level=160, dir=2A]
    # キュルケ：ダーリン。
    $ show_sprites(("k 4 shy", "s 4 sad"))
    voice "ch14_k_056"
    k "Darling, shall we declare our love here too?{#ch14_k_056}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：キュルケ、今はそういう場合じゃないだろ？  [voice 10155]
    $ show_sprites(("k 4 shy", "s 2 sad"))
    voice "ch14_s_066"
    s "Kirche, this isn't the time for that.{#ch14_s_066}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：あら、そう？
    $ show_sprites(("k 1", "s 2 sad"))
    voice "ch14_k_057"
    k "Oh, is that so? Too bad. Let's do it another time.{#ch14_k_057}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：ほっ……。  [voice 10156]
    $ show_sprites(("k 1", "s 2"))
    voice "ch14_s_067"
    s "Phew…{#ch14_s_067}"

    stop se1
    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # → next scene 1486 (стаб) → продолжение: слежка за Уэзерби (сцена 593)
    jump ch14_1_map588

label ch14_2_scene_1487:

    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night", new_music="t7")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+8]

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：ここには、いないみたいね。  [voice 3080]
    $ show_sprites(("k 1",))
    voice "ch14_k_058"
    k "She's not here either.{#ch14_k_058}"

    # [SPRITE   lay6     x=-96, y=0]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：しかし、トリスタニアはホントにそこら中が
    $ show_sprites(("k 1", "s 2 sad"))
    voice "ch14_s_068"
    s "Everywhere you look in Tristania, there's construction going on.{#ch14_s_068}"

    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：爆弾使いが破壊しまくってるからね。
    $ show_sprites(("k 1 sad", "s 2 sad"))
    voice "ch14_k_059"
    k "Because the bomber keeps destroying things. The locals have it rough.{#ch14_k_059}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：それに、職人やら何やらで外国から人も
    $ show_sprites(("k 1", "s 2 sad"))
    voice "ch14_k_060"
    k "And there are more foreigners—craftsmen and such.{#ch14_k_060}"

    # キュルケ：当然、人の出入りが盛んになってるから
    voice "ch14_k_061"
    k "They say it's getting less safe with so many people coming and going.{#ch14_k_061}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：なるほど。
    $ show_sprites(("k 1", "s 2"))
    voice "ch14_s_069"
    s "I see. All the more reason to get to the bottom of this quickly, then.{#ch14_s_069}"

    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：そうね……。  [voice 3084]
    $ show_sprites(("k 1 sad", "s 2"))
    voice "ch14_k_062"
    k "Yeah…{#ch14_k_062}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # → next scene 1487 (стаб) → продолжение: слежка за Уэзерби (сцена 593)
    jump ch14_1_map588

label ch14_2_scene_1488:

    # [BG       stage    image=+60, level=200]
    $ fade_fx("town_square_night", new_music="t7")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+8]

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：ここに、ウェザリーさんはいないか……。  [voice 10159]
    $ show_sprites(("s 2",))
    voice "ch14_s_070"
    s "Weatherby isn't here, is she…{#ch14_s_070}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：みたいね。  [voice 3085]
    $ show_sprites(("k 1", "s 2"))
    voice "ch14_k_063"
    k "Looks like it.{#ch14_k_063}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：そういえば今日はキュルケの使い魔……。
    $ show_sprites(("k 1", "s 4 sad"))
    voice "ch14_s_071"
    s "Come to think of it, Kirche, where's your familiar today… um…{#ch14_s_071}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：フレイムのこと？  [voice 3086]
    $ show_sprites(("k 4", "s 4 sad"))
    voice "ch14_k_064"
    k "Flame?{#ch14_k_064}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：そう、それ。
    $ show_sprites(("k 4", "s 2"))
    voice "ch14_s_072"
    s "Yeah, that's right. Where's Flame?{#ch14_s_072}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：あの子は学院にお留守番よ。
    $ show_sprites(("k 1", "s 2"))
    voice "ch14_k_065"
    k "I left Flame back at the academy. A familiar like that would stand out in the capital.{#ch14_k_065}"

    # キュルケ：まあ、何かあったらすぐに連れてくるけどね。  [voice 3088]
    voice "ch14_k_066"
    k "If anything happens, though, I'll bring Flame over right away.{#ch14_k_066}"

    # サイト：そっか……。  [voice 10162]
    voice "ch14_s_073"
    s "I see…{#ch14_s_073}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：そうね。
    $ show_sprites(("k 4", "s 2"))
    voice "ch14_k_067"
    k "Come to think of it, Flame might be a little upset.{#ch14_k_067}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：……えっ？  [voice 10163]
    $ show_sprites(("k 4", "s 2 sad"))
    voice "ch14_s_074"
    s "…Eh?{#ch14_s_074}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：あたしを独り占めしてるって、
    $ show_sprites(("k 1", "s 2 sad"))
    voice "ch14_k_068"
    k "Flame might be mad at you for keeping me all to yourself.{#ch14_k_068}"

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：ぱくっ……ってされないように
    $ show_sprites(("k 1 happy", "s 2 sad"))
    voice "ch14_k_069"
    k "Careful, or you might get gobbled up!{#ch14_k_069}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：ぱくっ？
    $ show_sprites(("k 1 happy", "s 2 angry"))
    voice "ch14_s_075"
    s "G-Gobbled up!? What's that supposed to mean!?{#ch14_s_075}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：ダーリン、次の場所にいってみましょう。
    $ show_sprites(("k 1", "s 2 angry"))
    voice "ch14_k_070"
    k "Let's keep looking, darling. On to the next stop!{#ch14_k_070}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # → next scene 1488 (стаб) → продолжение: слежка за Уэзерби (сцена 593)
    jump ch14_1_map588
