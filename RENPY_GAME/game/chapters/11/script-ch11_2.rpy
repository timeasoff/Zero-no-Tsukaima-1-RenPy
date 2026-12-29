# Глава 11, часть 2 (сцены 472-477): «ハルナの決意» — поиск, встреча, прощание.
# Источник: ps2_source/chapters/chapter_12_ハルナの決意.txt (SCENE 472-477).
# Точные аргументы: ps2_source/events_full/chapter_12_ハルナの決意.txt.
#
# Голоса: 77. Нумерация ch11_<spk>_<NNN> — с 001 по говорящему (продолжение ch11_1).
#   si: 15132-15134 (3)  — ch11_si_013..015
#   s: 13228-13250 (23)  — ch11_s_017..039 (s_013..016 — безголосые мысли)
#   l: 7168-7171 (4)     — ch11_l_009..012
#   ha: 2559-2589 (31)   — ch11_ha_001..031
#   k: 3814-3818 (5)     — ch11_k_001..005
#   w: 16081-16086 (6)   — ch11_w_001..006
#   c: 1204 (1)          — ch11_c_001
#   g: 1538 (1)          — ch11_g_001
#   m: 4158 (1)          — ch11_m_001
#   o: 4511-4512 (2)     — ch11_o_001..002
# Фоны: kitchen=kitchen, classroom=classroom, yard=yard, sky=sky, forest=forest, theatre_inside=theater_backstage, white=white.
# CG: id(297-299) — заглушки id(K), требуют решения человека.
# BGM: bgm play=+28→t27, +17→t16, +19→t18, +23→t22, +31→t30, +22→t21.
# SE: se1 stop=1, se0 play=+94 — не переносятся (SE заглушка).
# Не переносятся: MOVIE, waitSEStop/waitLoad/waitAction, beginSkip/endSkip.
# 【選択肢】 в сцене 473 → menu + *_choice (3 варианта: 474/475/476 → 477).
# В Inner Thoughts (…без voice) — без voice-тега, только EN.

label ch11_2:

    # ==== SCENE 472 ====
    # [BG stage image=+32, level=200] [TRANS 1000]
    # [BGM bgm play=+28 → t27]
    $ fade_fx("kitchen", new_music="t27")


    # [SPRITE lay5 image=+394, level=160, dir=1A]
    # サイト：（……駄目だ。 / どこにもいない）
    $ show_sprites(("s 1 angry",))
    th "…No luck. She's nowhere to be found.{#ch11_s_013}"
    # JA(no voice): サイト：（……駄目だ。 / どこにもいない）
    # [SPRITE lay5 hide]
    # [BG stage hide]
    # [BG stage image=+23, level=200] [TRANS 1000]
    $ fade_fx("classroom")
    # [SPRITE lay5 image=+396, level=160, dir=1A]
    # サイト：（どこに行ったんだよ。 / まさかホントに……）
    $ show_sprites(("s 1 sad",))
    th "Where did she go? Don't tell me she really…{#ch11_s_014}"
    # JA(no voice): サイト：（どこに行ったんだよ。 / まさかホントに……）
    # [SPRITE lay5 hide]
    # [BG stage hide]
    # [BG stage image=+26, level=200] [TRANS 1000]
    $ fade_fx("yard")
    # [SPRITE lay5 image=+390, level=160, dir=1A]
    # サイト：（……そうだ、森！ / まだ、あそこには行っていなかった！）
    $ show_sprites(("s 1",))
    th "…That's right, the forest! I haven't checked there yet!{#ch11_s_015}"
    # JA(no voice): サイト：（……そうだ、森！ / まだ、あそこには行っていなかった！）
    # [SPRITE lay5 hide]
    # [BG stage hide]
    # [BG stage image=+88, level=200] [TRANS 1000]
    $ fade_fx("sky", type="cg")
    stop music fadeout 1.0
    pause(2.0)
    # null：………。 / ……。 / …。  (no voice)
    th "……… …… …{#dupmerge_0023}"
    # [BGM bgm stop=1000]
    # [BG stage hide]
    # [BG stage image=+85, level=200] [TRANS 1000]
    $ fade_fx("forest", new_music="t16")
    # [SPRITE lay7 image=+957, level=160, dir=1A]
    # [BGM bgm play=+17 → t16]
    # サイト：（……いた、春奈だ！）
    $ show_sprites(("ha 1 sad",))
    th "…There she is! Haruna!{#ch11_s_016}"
    # JA[13228]: サイト：（……いた、春奈だ！） — PROVISIONAL (dup of 13228)
    # [SPRITE lay7 image=+955, level=160, dir=1A]
    # ハルナ：平賀くん！ / どうしてこんなところに！？ [voice 2559]
    $ show_sprites(("ha 1 angry",))
    voice "ch11_ha_001"
    ha "Hiraga-kun! What are you doing here?!{#ch11_ha_001}"
    # JA[2559]: ハルナ：平賀くん！ / どうしてこんなところに！？
    # [SPRITE lay7 x=-96, y=0]
    # [SPRITE lay5 image=+427, level=160, dir=2A]
    # サイト：どうしてこんなところにじゃないよ！ [voice 13228]
    $ show_sprites(("ha 1 angry", "s 3 angry"))
    voice "ch11_s_017"
    s "I should be asking you that!{#ch11_s_017}"
    # JA[13228]: サイト：どうしてこんなところにじゃないよ！
    # サイト：春奈が急にいなくなったりするから、 / こっちは大騒ぎだぞ！ [voice 13229]
    voice "ch11_s_018"
    s "You disappeared without a word! Everyone's in a panic!{#ch11_s_018}"
    # JA[13229]: サイト：春奈が急にいなくなったりするから、こっちは大騒ぎだぞ！
    # [SPRITE lay7 image=+957, level=160, dir=1A]
    # ハルナ：えっ……。 / あの、その……。 [voice 2560]
    $ show_sprites(("ha 1 sad", "s 3 angry"))
    voice "ch11_ha_002"
    ha "Eh… Um, well…{#ch11_ha_002}"
    # JA[2560]: ハルナ：えっ……。 / あの、その……。
    # [SPRITE lay5 image=+394, level=160, dir=1A]
    # サイト：シエスタなんか、悩んでる春奈を見てたから、 / 縁起でもないこと考えだすし……。 [voice 13230]
    $ show_sprites(("ha 1 sad", "s 1 angry"))
    voice "ch11_s_019"
    s "Siesta saw how worried you were. She was starting to fear the worst…{#ch11_s_019}"
    # JA[13230]: サイト：シエスタなんか、悩んでる春奈を見てたから、縁起でもないこと考えだすし……。
    # サイト：ルイズ達も心配して探しまわってるんだぞ！ [voice 13231]
    voice "ch11_s_020"
    s "Louise and the others are worried sick looking for you!{#ch11_s_020}"
    # JA[13231]: サイト：ルイズ達も心配して探しまわってるんだぞ！
    # [SPRITE lay7 image=+957, level=160, dir=1A]
    # ハルナ：ご、ごめんなさい。 / 静かに考えたくて。 [voice 2561]
    voice "ch11_ha_003"
    ha "I-I'm sorry. I just wanted to think in peace.{#ch11_ha_003}"
    # JA[2561]: ハルナ：ご、ごめんなさい。 / 静かに考えたくて。
    # [SPRITE lay5 image=+396, level=160, dir=1A]
    # サイト：やっぱり、ウェザリーさんからの誘いのこと？ [voice 13232]
    $ show_sprites(("ha 1 sad", "s 1 sad"))
    voice "ch11_s_021"
    s "Is it about Weatherby-san's offer, then?{#ch11_s_021}"
    # JA[13232]: サイト：やっぱり、ウェザリーさんからの誘いのこと？
    # ハルナ：うん。 [voice 2562]
    voice "ch11_ha_004"
    ha "Yeah.{#ch11_ha_004}"
    # JA[2562]: ハルナ：うん。
    # [SPRITE lay7 hide]
    # [SPRITE lay5 hide]
    # [BG stage hide]
    # [EVENT_CG event image=+298, level=80] [TRANS 1000]
    # CG placeholder
    $ dissolve_fx("ha_hug_s_2", type="cg", hide=True)
    # ハルナ：ホントはね、最初から返事は決まってたの。 / 私がこの世界で生きてくためって考えればね。 [voice 2563]

    voice "ch11_ha_005"
    ha "To tell the truth, I knew my answer from the start. At least, if I wanted to make a life for myself in this world.{#ch11_ha_005}"
    # JA[2563]: ハルナ：ホントはね、最初から返事は決まってたの。 / 私がこの世界で生きてくためって考えればね。
    # サイト：そ、それって……。 [voice 13233]
    voice "ch11_s_022"
    s "Th-that means…{#ch11_s_022}"
    # JA[13233]: サイト：そ、それって……。
    # ハルナ：でも、そう答えるには、 / 勇気が……足りなかった。 [voice 2564]
    voice "ch11_ha_006"
    ha "But I just… couldn't work up the courage to say it.{#ch11_ha_006}"
    # JA[2564]: ハルナ：でも、そう答えるには、勇気が……足りなかった。
    # サイト：勇気？ [voice 13234]
    voice "ch11_s_023"
    s "Courage?{#ch11_s_023}"
    # JA[13234]: サイト：勇気？
    # ハルナ：この学院を離れる勇気。 [voice 2565]
    voice "ch11_ha_007"
    ha "The courage to leave the Academy.{#ch11_ha_007}"
    # JA[2565]: ハルナ：この学院を離れる勇気。
    # ハルナ：ルイズさんがいて、シエスタさんがいて、 / みんながいて……。 [voice 2566]
    voice "ch11_ha_008"
    ha "Louise-san, Siesta-san… Everyone's here…{#ch11_ha_008}"
    # JA[2566]: ハルナ：ルイズさんがいて、シエスタさんがいて、みんながいて……。
    # ハルナ：急にこっちの世界に来て、 / 不安だったり、怖かったりもしたけど、 [voice 2567]
    voice "ch11_ha_009"
    ha "When I suddenly found myself in this world, I was anxious, even scared, but…{#ch11_ha_009}"
    # JA[2567]: ハルナ：急にこっちの世界に来て、不安だったり、怖かったりもしたけど、
    # ハルナ：この学院にいる時間は、 / そんなこと忘れられるくらい、楽しかったわ。 [voice 2568]
    voice "ch11_ha_010"
    ha "I had such a good time here at the Academy that I could forget all about it.{#ch11_ha_010}"
    # JA[2568]: ハルナ：この学院にいる時間は、そんなことは忘れられるくらい、楽しかったわ。
    # ハルナ：それに、平賀くんがいつもいてくれたし。 [voice 2569]
    voice "ch11_ha_011"
    ha "And you were always there for me, Hiraga-kun.{#ch11_ha_011}"
    # JA[2569]: ハルナ：それに、平賀くんがいつもいてくれたし。
    # サイト：なるほど、俺がいたからね。 / って俺？ [voice 13235]
    voice "ch11_s_024"
    s "Right, because I was there. Wait, me?!{#ch11_s_024}"
    # JA[13235]: サイト：なるほど、俺がいたからね。って俺？
    # [EVENT_CG event image=+299, level=80]
    $ dissolve_fx("ha_hug_s_3", type="cg")
    # ハルナ：……うん。 [voice 2570]
    voice "ch11_ha_012"
    ha "…Yeah.{#ch11_ha_012}"
    # JA[2570]: ハルナ：……うん。
    # サイト：え、えっと、それって……。 [voice 13236]
    voice "ch11_s_025"
    s "Uh, um, that means…{#ch11_s_025}"
    # JA[13236]: サイト：え、えっと、それって……。
    # [EVENT_CG event image=+297, level=80]
    $ dissolve_fx("ha_hug_s", type="cg")
    # ハルナ：でも、もういいの。 / もう、決めたから。 [voice 2571]
    voice "ch11_ha_013"
    ha "But it's okay now. I've already decided.{#ch11_ha_013}"
    # JA[2571]: ハルナ：でも、もういいの。もう、決めたから。
    # ハルナ：わたし、ウェザリーさんの劇団に入る。 [voice 2572]
    voice "ch11_ha_014"
    ha "I'm joining Weatherby-san's troupe.{#ch11_ha_014}"
    # JA[2572]: ハルナ：わたし、ウェザリーさんの劇団に入る。
    # サイト：お、おい。 / 春奈！ [voice 13237]
    voice "ch11_s_026"
    s "H-hey, Haruna!{#ch11_s_026}"
    # JA[13237]: サイト：お、おい。春奈！
    # ハルナ：そ、そんな顔しないでよ、平賀くん。 / 自分で決めたことなんだから、平気よ。 / ……たぶん。 [voice 2573]
    voice "ch11_ha_015"
    ha "D-don't make that face, Hiraga-kun. I decided this myself, so I'm fine. …Probably.{#ch11_ha_015}"
    # JA[2573]: ハルナ：そ、そんな顔しないでよ、平賀くん。自分で決めたことなんだから、平気よ。……たぶん。
    # サイト：……。 [voice 13238]
    voice "ch11_s_039"
    s "…{#ch11_s_039}"
    # JA[13238]: サイト：……。
    # [EVENT_CG event image=+299, level=80]
    # ハルナ：それにね、ウェザリーさんの劇団は / 旅回りだけど、トリスタニアにはよく / 来るらしいし……。 [voice 2574]
    voice "ch11_ha_016"
    ha "Besides, Weatherby-san's troupe is always on the road, but I hear they come to Tristania often…{#ch11_ha_016}"
    # JA[2574]: ハルナ：それにね、ウェザリーさんの劇団は旅回りだけど、トリスタニアにはよく来るらしいし……。
    # ハルナ：平賀くんや学院のみんなには、 / いつでも会えるから……大丈夫。 [voice 2575]
    $ dissolve_fx("ha_hug_s_3", type="cg")
    voice "ch11_ha_017"
    ha "I can see you and everyone at the Academy whenever I want… I'll be fine.{#ch11_ha_017}"
    # JA[2575]: ハルナ：平賀くんや学院のみんなには、いつでも会えるから……大丈夫。
    # サイト：ああ、そうだよな。 / いつでも会えるよ。 / 何があっても大歓迎さ。 [voice 13239]
    voice "ch11_s_027"
    s "Yeah, that's right. You can visit anytime. You're always welcome.{#ch11_s_027}"
    # JA[13239]: サイト：ああ、そうだよな。いつでも会えるよ。何があっても大歓迎さ。
    # ハルナ：うん。 [voice 2576]
    voice "ch11_ha_018"
    ha "Yeah.{#ch11_ha_018}"
    # JA[2576]: ハルナ：うん。
    # サイト：……。 [voice 13240]
    voice "ch11_s_028"
    s "…{#ch11_s_028}"
    # JA[13240]: サイト：……。
    # [EVENT_CG event image=+297, level=80]
    # ハルナ：……。 / ハルナ：いけない！ / みんな心配してくれてるんだよね。 / 戻らないと！ [voice 2577]
    $ dissolve_fx("ha_hug_s", type="cg")
    ha "…{#dots}"
    voice "ch11_ha_019"
    ha "Oh no! Everyone must be worried about me. I've got to get back!{#split_ch11_ha_019}"
    # JA[2577]: ハルナ：……。いけない！みんな心配してくれてるんだよね。戻らないと！
    # サイト：そ、そうだな。 / シエスタがカンカンだぞ！ [voice 13241]
    voice "ch11_s_029"
    s "Y-yeah. Siesta's gonna be furious!{#ch11_s_029}"
    # JA[13241]: サイト：そ、そうだな。シエスタがカンカンだぞ！
    stop se1
    # → next scene 473

    # ==== SCENE 473 ====
    # [BG stage image=+26, level=200] [TRANS 1000]
    $ fade_fx("yard", new_music="t18")
    # [BGM bgm play=+19 → t18]

    # [SPRITE lay7 image=+951, level=160, dir=1A]
    # ハルナ：それでは皆さん、短い間でしたが / お世話になりました。 [voice 2578]
    $ show_sprites(("ha 1",))
    voice "ch11_ha_020"
    ha "I haven't been here long, but you've all been so kind to me. Thank you for everything.{#ch11_ha_020}"
    # JA[2578]: ハルナ：それでは皆さん、短い間でしたがお世話になりました。
    # [SPRITE lay7 x=-96, y=0]
    # [SPRITE lay1 image=+304, level=160, dir=1A]
    # ルイズ：劇団でも頑張ってね、ハルナ。 [voice 7168]
    $ show_sprites(("ha 1", "l 1 happy"))
    voice "ch11_l_009"
    l "Give it your all with the troupe, Haruna!{#ch11_l_009}"
    # JA[7168]: ルイズ：劇団でも頑張ってね、ハルナ。
    # ハルナ：ルイズさん、いろいろありがとうございました。 / 平賀くんのことよろしくお願いします。 [voice 2579]
    voice "ch11_ha_021"
    ha "Louise-san, thank you for everything. Please take care of Hiraga-kun.{#ch11_ha_021}"
    # JA[2579]: ハルナ：ルイズさん、いろいろありがとうございました。平賀くんのことよろしくお願いします。
    # [SPRITE lay1 image=+337, level=160, dir=2A]
    # ルイズ：大丈夫よ。 [voice 7169]
    $ show_sprites(("ha 1", "l 3 happy"))
    voice "ch11_l_010"
    l "It's fine.{#ch11_l_010}"
    # JA[7169]: ルイズ：大丈夫よ。
    # [SPRITE lay1 hide]
    # [SPRITE lay2 image=+495, level=160, dir=1A]
    # シエスタ：さ、さびしくなります。 / ハルナさん……。 [voice 15132]
    $ show_sprites(("ha 1", "si 1 sad"))
    voice "ch11_si_013"
    si "I-I'm going to miss you, Haruna-san…{#ch11_si_013}"
    # JA[15132]: シエスタ：さ、さびしくなります。ハルナさん……。
    # シエスタ：た、旅先では生水とか飲んじゃダメですよ。 / 変な人についていかないでね。 / それから……それから……。 [voice 15133]
    voice "ch11_si_014"
    si "D-don't drink unboiled water on the road. Don't go off with strangers. And… and…{#ch11_si_014}"
    # JA[15133]: シエスタ：た、旅先では生水とか飲んじゃダメですよ。変な人についていかないでね。それから……それから……。
    # [SPRITE lay7 image=+953, level=160, dir=1A]
    # ハルナ：もう、シエスタさんったら。 / 私、そんなに子供じゃないですよ。 [voice 2580]
    $ show_sprites(("ha 1 happy", "si 1 sad"))
    voice "ch11_ha_022"
    ha "Oh, Siesta-san, I'm not a little kid anymore.{#ch11_ha_022}"
    # JA[2580]: ハルナ：もう、シエスタさんったら。私、そんなに子供じゃないですよ。
    # [SPRITE lay2 image=+528, level=160, dir=2A]
    # シエスタ：そ、そうですよね……。 [voice 15134]
    $ show_sprites(("ha 1 happy", "si 4 sad"))
    voice "ch11_si_015"
    si "R-right, of course…{#ch11_si_015}"
    # JA[15134]: シエスタ：そ、そうですよね……。
    # [SPRITE lay2 hide] [SPRITE lay7 hide]
    # [LAYER lay0 image=+594, level=160, dir=1A] [SPRITE lay6 image=+715, level=160, dir=2A]
    # キュルケ：……。 / タバサ：……。 [no voice]
    k "…{#dots}"
    t "…{#dots}"
    # [LAYER lay0 hide] [SPRITE lay6 hide]
    # [SPRITE lay3 image=+852, level=160, dir=1A] [SPRITE lay4 image=+561, level=160, dir=1A]
    # モンモランシー：どうしたの？ / ２人とも難しい顔して。 [voice 4158]
    $ show_sprites(("m 1", "g 1 sad"))
    voice "ch11_m_001"
    m "What's wrong? Why do you two look so serious?{#ch11_m_001}"
    # JA[4158]: モンモランシー：どうしたの？２人とも難しい顔して。
    # [SPRITE lay4 image=+572, level=160, dir=2A]
    # ギーシュ：あんなかわいい子がいなくなるのは残念だな / って、イタタ……。 / つねらないで、モンモランシー！ [voice 1538]
    $ show_sprites(("m 1", "g 2 sad"))
    voice "ch11_g_001"
    g "What a shame to see such a pretty girl go… Ow, ow! Don't pinch me, Montmorency!{#ch11_g_001}"
    # JA[1538]: ギーシュ：あんなかわいい子がいなくなるのは残念だなって、イタタ…つねらないで、モンモランシー！
    # [SPRITE lay3 hide] [SPRITE lay4 hide]
    # [SPRITE lay20 image=+1063, level=160, dir=1A]
    # ウェザリー：あらあら、人気者なのね。 / ハルナ。 [voice 16081]
    $ show_sprites(("w 1 happy",))
    voice "ch11_w_001"
    w "My, my, aren't you popular, Haruna!{#ch11_w_001}"
    # JA[16081]: ウェザリー：あらあら、人気者なのね。ハルナ。
    # [SPRITE lay20 x=224, y=0]
    # [SPRITE lay7 image=+951, level=160, dir=1A]
    # ハルナ：ウェザリーさん。 [voice 2581]
    $ show_sprites(("ha 1", "w 1 happy"))
    voice "ch11_ha_023"
    ha "Weatherby-san.{#ch11_ha_023}"
    # JA[2581]: ハルナ：ウェザリーさん。
    # [SPRITE lay20 hide]
    # [SPRITE lay9 image=+929, level=160, dir=1A]
    # コルベール：ハルナ、体には気をつけるように。 / 旅暮らしでは、ふとしたことが大きな病気に / つながるものです。 [voice 1204]
    $ show_sprites(("ha 1", "c 1"))
    voice "ch11_c_001"
    c "Take care of yourself, Haruna. On the road, even a minor ailment can turn into a serious illness.{#ch11_c_001}"
    # JA[1204]: コルベール：ハルナ、体には気をつけるように。旅暮らしでは、ふとしたことが大きな病気につながるものです。
    # [SPRITE lay9 hide]
    # [SPRITE lay10 image=+920, level=160, dir=1A]
    # オスマン：学院には気軽に立ち寄られよ。 / 一座のきれいどころもつれての。 [voice 4511]
    $ show_sprites(("ha 1", "o 1 happy"))
    voice "ch11_o_001"
    o "Drop by the Academy anytime. And bring the beauties from your troupe along, won't you?{#ch11_o_001}"
    # JA[4511]: オスマン：学院には気軽に立ち寄られよ。一座のきれいどころもつれての。
    # [SPRITE lay7 hide]
    # [SPRITE lay20 image=+1063, level=160, dir=1A]
    # ウェザリー：け、検討しておきましょう。 [voice 16082]
    $ show_sprites(("w 1 happy", "o 1 happy"))
    voice "ch11_w_002"
    w "W-we'll consider it.{#ch11_w_002}"
    # JA[16082]: ウェザリー：け、検討しておきましょう。
    # [SPRITE lay10 image=+926, level=160, dir=1A]
    # オスマン：くれぐれもきれいどころでの。 [voice 4512]
    $ show_sprites(("w 1 happy", "o 1 shy"))
    voice "ch11_o_002"
    o "The pretty ones, mind you!{#ch11_o_002}"
    # JA[4512]: オスマン：くれぐれもきれいどころでの。
    # ウェザリー：……。 [voice 16083]
    voice "ch11_w_003"
    w "…{#ch11_w_003}"
    # JA[16083]: ウェザリー：…。
    # [SPRITE lay10 hide] [SPRITE lay20 hide]
    # [SPRITE lay7 image=+951, level=160, dir=1A] [SPRITE lay5 image=+390, level=160, dir=1A]
    # サイト：春奈……。 [voice 13242]
    $ show_sprites(("ha 1", "s 1"))
    voice "ch11_s_030"
    s "Haruna…{#ch11_s_030}"
    # JA[13242]: サイト：春奈…。
    # サイト：日本に戻る方法が見つかったら / すぐ連絡をとるから……。 [voice 13243]
    voice "ch11_s_031"
    s "If I find a way back to Japan, I'll let you know right away…{#ch11_s_031}"
    # JA[13243]: サイト：日本に戻る方法が見つかったらすぐ連絡をとるから…。
    # ハルナ：うん、私も。 / 旅の暮らしになると、いろんな土地に / 行くと思うし……ね。 [voice 2582]
    voice "ch11_ha_024"
    ha "Yeah, me too. I'll get to visit all sorts of places on tour, after all…{#ch11_ha_024}"
    # JA[2582]: ハルナ：うん、私も。旅の暮らしになると、いろんな土地に行くと思うし…ね。
    # [SPRITE lay5 hide]
    # [SPRITE lay6 image=+715, level=160, dir=2A]
    # キュルケ：……。 [voice 3814]
    $ show_sprites(("ha 1", "k 4 sad"))
    voice "ch11_k_001"
    k "…{#ch11_k_001}"
    # JA[3814]: キュルケ：…。
    # キュルケ：ねえ、ハルナ……。 / ちょっとだけいい？ [voice 3815]
    voice "ch11_k_002"
    k "Hey, Haruna… Just a moment?{#ch11_k_002}"
    # JA[3815]: キュルケ：ねえ、ハルナ…。ちょっとだけいい？
    # [BGM bgm stop=1000]

    # [SPRITE lay7 hide] [SPRITE lay6 hide] [BG stage hide]
    # [BG stage image=+23, level=200] [TRANS 1000]
    $ fade_fx("classroom", new_music="t27", restart_music=True)
    # [SPRITE lay7 image=+955, level=160, dir=1A] [SPRITE lay6 image=+682, level=160, dir=1A]
    # [BGM bgm play=+28 → t27]

    # ハルナ：キュルケさん、そんなにひっぱらないで / ください。 [voice 2583]
    $ show_sprites(("ha 1 angry", "k 1 sad"))
    voice "ch11_ha_025"
    ha "Kirche-san, please don't pull me so hard.{#ch11_ha_025}"
    # JA[2583]: ハルナ：キュルケさん、そんなにひっぱらないでください。
    # キュルケ：ウェザリーに気を許してはだめよ。 [voice 3816]
    voice "ch11_k_003"
    k "Don't let your guard down with Weatherby.{#ch11_k_003}"
    # JA[3816]: キュルケ：ウェザリーに気を許してはだめよ。
    # [SPRITE lay7 image=+957, level=160, dir=1A]
    # ハルナ：えっ、それはどういう？ [voice 2584]
    $ show_sprites(("ha 1 sad", "k 1 sad"))
    voice "ch11_ha_026"
    ha "Huh? What do you mean?{#ch11_ha_026}"
    # JA[2584]: ハルナ：えっ、それはどういう？
    # [SPRITE lay6 image=+713, level=160, dir=2A]
    # キュルケ：しっ！ / 証拠はないの。 [voice 3817]
    $ show_sprites(("ha 1 sad", "k 4 angry"))
    voice "ch11_k_004"
    k "Shh! I don't have any proof.{#ch11_k_004}"
    # JA[3817]: キュルケ：しっ！証拠はないの。
    # [SPRITE lay6 image=+711, level=160, dir=2A]
    # キュルケ：まあ、女の子の旅暮らしへの注意って / とこかしら。 / とにかくいいわね？ [voice 3818]
    $ show_sprites(("ha 1 sad", "k 4 happy"))
    voice "ch11_k_005"
    k "Just a word of advice from one girl to another before you set off. You'll be careful, won't you?{#ch11_k_005}"
    # JA[3818]: キュルケ：まあ、女の子の旅暮らしへの注意ってとこかしら。とにかくいいわね？
    # ハルナ：は、はい。 [voice 2585]
    voice "ch11_ha_027"
    ha "Y-yes.{#ch11_ha_027}"
    # JA[2585]: ハルナ：は、はい。
    # [BGM bgm stop=1000]

    # [SPRITE lay7 hide] [SPRITE lay6 hide] [BG stage hide]
    # [BG stage image=+26, level=200] [TRANS 1000]
    $ fade_fx("yard", new_music="t18", restart_music=True)
    # [SPRITE lay7 image=+957, level=160, dir=1A] [SPRITE lay20 image=+1061, level=160, dir=1A]
    # [BGM bgm play=+19 → t18]

    # ウェザリー：じゃあ、そろそろ……。 [voice 16084]
    $ show_sprites(("ha 1 sad", "w 1"))
    voice "ch11_w_004"
    w "Well then, it's about time…{#ch11_w_004}"
    # JA[16084]: ウェザリー：じゃあ、そろそろ…。
    # ハルナ：……。 (no voice)
    ha "…{#dots}"
    # サイト：（どうしたんだろう？ / 　春奈の顔色が悪いみたいだけど） (no voice)
    th "What's wrong? Haruna looks a little pale…{#ch11_s_040}"
    # 【選択肢】じゃあ、頑張ってな → scene 474
    # 【選択肢】手紙書くよ → scene 475
    # 【選択肢】大丈夫、また会えるさ → scene 476
    menu:
        "Give it your best shot!":
            jump ch11_2_scene_474
        "I'll write to you.":
            jump ch11_2_scene_475
        "It's okay, we'll meet again.":
            jump ch11_2_scene_476

label ch11_2_scene_474:
    # ==== SCENE 474 ====
    # [SPRITE lay20 image=+1061, level=160, dir=1A]
    # [SPRITE lay7 image=+957, level=160, dir=1A]
    # [BGM bgm play=+19 → t18]

    # [BG stage image=+26, level=200]
    $ fade_fx("yard", new_music="t18")
    # [SPRITE lay20 hide]
    # [SPRITE lay5 image=+390, level=160, dir=1A]
    # サイト：じゃあ、頑張ってな。 [voice 13244]
    $ show_sprites(("ha 1 sad", "s 1"))
    voice "ch11_s_032"
    s "Well, give it your best shot!{#ch11_s_032}"
    # JA[13244]: サイト：じゃあ、頑張ってな。
    # [SPRITE lay7 image=+953, level=160, dir=1A]
    # ハルナ：うん……。 / 約束する。 / じゃあね、バイバイ。 [voice 2586]
    $ show_sprites(("ha 1 happy", "s 1"))
    voice "ch11_ha_028"
    ha "Yeah… I promise. See you, then! Bye!{#ch11_ha_028}"
    # JA[2586]: ハルナ：うん…。約束する。じゃあね、バイバイ。
    # [SPRITE lay7 hide] [SPRITE lay5 hide]
    # → next scene 477
    jump ch11_2_scene_477

label ch11_2_scene_475:
    # ==== SCENE 475 ====
    # [SPRITE lay20 image=+1061, level=160, dir=1A]
    # [SPRITE lay7 image=+957, level=160, dir=1A]
    # [BGM bgm play=+19 → t18]

    # [BG stage image=+26, level=200]
    $ fade_fx("yard", new_music="t18")
    # [SPRITE lay20 hide]
    # [SPRITE lay5 image=+390, level=160, dir=1A]
    # サイト：手紙、書くよ。 [voice 13245]
    $ show_sprites(("ha 1 sad", "s 1"))
    voice "ch11_s_033"
    s "I'll write to you.{#ch11_s_033}"
    # JA[13245]: サイト：手紙、書くよ。
    # [SPRITE lay7 image=+951, level=160, dir=1A]
    # ハルナ：うん、私も。 [voice 2587]
    $ show_sprites(("ha 1", "s 1"))
    voice "ch11_ha_029"
    ha "Yeah, me too.{#ch11_ha_029}"
    # JA[2587]: ハルナ：うん、私も。
    # [SPRITE lay5 image=+429, level=160, dir=2A]
    # サイト：あ、でも、こっちの文字分かんないんだった。 / 郵便の人にあて先とか分かるかな？ [voice 13246]
    $ show_sprites(("ha 1", "s 3 sad"))
    voice "ch11_s_034"
    s "Oh, wait. I can't write in the local script. Will the postman be able to read the address?{#ch11_s_034}"
    # JA[13246]: サイト：あ、でも、こっちの文字分かんないんだった。郵便の人にあて先とか分かるかな？
    # [SPRITE lay7 hide]
    # [SPRITE lay1 image=+341, level=160, dir=2A]
    # ルイズ：それくらいは、わたしが書いてあげるわよ。 [voice 7170]
    $ show_sprites(("l 3 sad", "s 3 sad"))
    voice "ch11_l_011"
    l "I can write the address for you.{#ch11_l_011}"
    # JA[7170]: ルイズ：それくらいは、わたしが書いてあげるわよ。
    $ tndl(30)
    # [SPRITE lay5 image=+423, level=160, dir=2A]
    # サイト：ルイズ……。 / ありがとう。 [voice 13247]
    $ show_sprites(("l 3 sad", "s 3"))
    voice "ch11_s_035"
    s "Louise… Thanks.{#ch11_s_035}"
    # JA[13247]: サイト：ルイズ…。ありがとう。
    # [SPRITE lay5 hide]
    # → next scene 477
    jump ch11_2_scene_477

label ch11_2_scene_476:
    # ==== SCENE 476 ====
    # [SPRITE lay20 image=+1061, level=160, dir=1A]
    # [SPRITE lay7 image=+957, level=160, dir=1A]
    # [BGM bgm play=+19 → t18]

    # [BG stage image=+26, level=200]
    $ fade_fx("yard", new_music="t18")
    # [SPRITE lay20 hide]
    # [SPRITE lay5 image=+390, level=160, dir=1A]
    # サイト：大丈夫！ / また会えるさ。 [voice 13248]
    $ show_sprites(("ha 1 sad", "s 1"))
    voice "ch11_s_036"
    s "It's okay! We'll meet again.{#ch11_s_036}"
    # JA[13248]: サイト：大丈夫！また会えるさ。
    # [SPRITE lay7 image=+951, level=160, dir=1A]
    # ハルナ：そうね、そうだよね！ [voice 2588]
    $ show_sprites(("ha 1", "s 1"))
    voice "ch11_ha_030"
    ha "Yeah… You're right!{#ch11_ha_030}"
    # JA[2588]: ハルナ：そうね、そうだよね！
    $ tndl(-30)
    # ハルナ：ピンチの時は助けてね。 / 平賀くん。 [voice 2589]
    voice "ch11_ha_031"
    ha "If I ever get into trouble, come to my rescue, okay, Hiraga-kun?{#ch11_ha_031}"
    # JA[2589]: ハルナ：ピンチの時は助けてね。平賀くん。
    # サイト：もちろんだって！ [voice 13249]
    voice "ch11_s_037"
    s "Of course!{#ch11_s_037}"
    # JA[13249]: サイト：もちろんだって！
    # [SPRITE lay7 hide] [SPRITE lay5 hide]
    # → next scene 477
    jump ch11_2_scene_477

label ch11_2_scene_477:
    # ==== SCENE 477 ====
    # [BGM bgm play=+19 → t18]

    # [BG stage image=+26, level=200]
    $ fade_fx("yard", new_music="t18")
    # [SPRITE lay1 image=+306, level=160, dir=1A]
    # ルイズ：まったく、なにを雰囲気だしてるのかしら。 [voice 7171]
    $ show_sprites(("l 1 angry",))
    voice "ch11_l_012"
    l "Honestly, do you two have to get all sentimental?{#ch11_l_012}"
    # JA[7171]: ルイズ：まったく、なにを雰囲気だしてるのかしら。
    # [SPRITE lay1 hide]
    # [SPRITE lay20 image=+1063, level=160, dir=1A]
    # ウェザリー：では、次の舞台でのハルナの活躍を楽しみに / しておいてください。 [voice 16085]
    $ show_sprites(("w 1 happy",))
    voice "ch11_w_005"
    w "I hope you're all looking forward to seeing Haruna in our next show!{#ch11_w_005}"
    # JA[16085]: ウェザリー：では、次の舞台でのハルナの活躍を楽しみにしておいてください。
    # [SPRITE lay20 hide]
    # [SPRITE lay6 image=+715, level=160, dir=2A]
    # キュルケ：……。 [no voice]
    k "…{#dots}"
    # [SPRITE lay6 hide]
    # [SPRITE lay20 image=+1063, level=160, dir=1A]
    # ウェザリー：それでは、さらばです！ / 魔法学院の皆様。 [voice 16086]
    voice "ch11_w_006"
    w "And now, farewell to all of you at the Academy of Magic!{#ch11_w_006}"
    # JA[16086]: ウェザリー：それでは、さらばです！魔法学院の皆様。
    # [SPRITE lay20 hide]
    # [SPRITE lay5 image=+429, level=160, dir=2A]
    # サイト：春奈……。 [voice 13250]
    $ show_sprites(("s 3 sad",))
    voice "ch11_s_038"
    s "Haruna…{#ch11_s_038}"
    # JA[13250]: サイト：春奈…。
    stop se1
    # → next scene 478
    jump ch11_3

    # ==== КОНЕЦ ГЛАВЫ 11, ЧАСТИ 2 ====
    # Дальше — SCENE 478+ (scene 478: aftermath, scene 479/480/481: choices, etc.)
