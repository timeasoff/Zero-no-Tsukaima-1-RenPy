# Глава 14, часть 4 (сцены 609–618): инфантильная регрессия, решение, тихий финал.
# Источник: ps2_source/chapters/chapter_15_私のお兄ちゃん.txt (SCENE 609-618).

label ch14_4:
    $ show_sprites(None)

label ch14_4_scene_609:

    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(1.0)
    # [TRANS trans("crossfade", 1000)]
    # サイト：（お兄ちゃんと連呼するキュルケを
    th "We dragged Kirche, who kept calling me 'big brother', back to the inn…{#ch14_s_112}"

    # サイト：（戻ったんだけど……）
    th "We got back, but…{#ch14_s_113}"

    # [SPRITE   lay5     hide]
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+19]
    $ play_bgm("t18", fadein=1.0)
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：催眠暗示による幼児退行だって？  [voice 12997]
    $ show_sprites(("s 1 angry",))
    voice "ch14_s_114"
    s "Infantile regression from hypnotic suggestion, you say?{#ch14_s_114}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay3     image=+858, level=160, dir=1A]
    # モンモランシー：ええ、おそらくは。  [voice 4133]
    $ show_sprites(("m 1 sad", "s 1 angry"))
    voice "ch14_m_010"
    m "Yes, most likely.{#ch14_m_010}"

    # [SPRITE   lay3     image=+891, level=160, dir=2A]
    # モンモランシー：魔法と、催眠術的な暗示の複合技ね。
    $ show_sprites(("m 4 sad", "s 1 angry"))
    voice "ch14_m_011"
    m "It's a combined technique of magic and hypnotic suggestion. Honestly, it's impressive.{#ch14_m_011}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：じゃあ、ウェザリーの一味がキュルケに……。  [voice 12998]
    $ show_sprites(("m 4 sad", "s 1 sad"))
    voice "ch14_s_115"
    s "So Weatherly's group did something to Kirche…{#ch14_s_115}"

    # [SPRITE   lay3     image=+858, level=160, dir=1A]
    # モンモランシー：ええ、おそらく。  [voice 4135]
    $ show_sprites(("m 1 sad", "s 1 sad"))
    voice "ch14_m_012"
    m "Yes, probably.{#ch14_m_012}"

    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：くそっ……。  [voice 12999]
    $ show_sprites(("m 1 sad", "s 1 angry"))
    voice "ch14_s_116"
    s "Damn…"

    # [SPRITE   lay3     hide]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：でも、なんでキュルケを……。  [voice 7032]
    $ show_sprites(("l 1", "s 1 angry"))
    voice "ch14_l_029"
    l "But why Kirche…{#ch14_l_029}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：たぶん、警告。  [voice 15784]
    $ show_sprites(("l 1", "t 1"))
    voice "ch14_t_006"
    t "Probably a warning.{#ch14_t_006}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：……。
    l "…{#ch14_l_030}"

    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch14_t_007}"

    # サイト：……。  [voice 13000]
    $ show_sprites(("l 1 sad", "t 1 sad"))
    voice "ch14_s_117"
    s "…{#ch14_s_117}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：えへへ……。
    $ show_sprites(("k 4 happy",))
    voice "ch14_k_085"
    k "Ehehe… Big brother, I love youuu…{#ch14_k_085}"

    # サイト：（あのキュルケをここまでにしてしまう。
    th "Seeing Kirche like this… This is definitely a warning… What should I do…?{#ch14_s_118}"

    menu:
        "Give in{#ch14_4_c_609_1}":
            jump ch14_4_scene_610
        "Don't give in{#ch14_4_c_609_2}":
            jump ch14_4_scene_611
        "Kirche is cute…{#ch14_4_c_609_3}":
            jump ch14_4_scene_612

label ch14_4_scene_610:

    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # [BGM      bgm      play=+19]
    $ play_bgm("t18", fadein=1.0)
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：ルイズ、ここはもう手を……。  [voice 13001]
    $ show_sprites(("s 3 sad",))
    voice "ch14_s_119"
    s "Louise, I think we should stop here…{#ch14_s_119}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：引こうなんていうんじゃないでしょうね？
    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch14_l_031"
    l "You're not saying you'd give in to a threat, are you?{#ch14_l_031}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：うっ。
    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch14_s_120"
    s "Ugh. N-No, I…{#ch14_s_120}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：サイト。
    $ show_sprites(("l 3 angry", "s 1 sad"))
    voice "ch14_l_032"
    l "Saito. There are things you must never do.{#ch14_l_032}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：本人の意思に反して、
    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch14_l_033"
    l "Using magic to control someone against their will. That, above all, must never be allowed.{#ch14_l_033}"

    # ルイズ：サイト、あなたが戦いたくないのなら
    voice "ch14_l_034"
    l "Saito, if you don't want to fight, that's fine.{#ch14_l_034}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：でも、わたしは戦う。
    $ show_sprites(("l 3", "s 1 sad"))
    voice "ch14_l_035"
    l "But I will fight. No matter what…{#ch14_l_035}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：わ、分かりました。
    $ show_sprites(("l 3", "s 1"))
    voice "ch14_s_121"
    s "I-I understand. I'll fight too, mistress.{#ch14_s_121}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：そうよ、サイト！
    $ show_sprites(("l 1 angry", "s 1"))
    voice "ch14_l_036"
    l "That's right, Saito! You can't just stand by when a friend is treated like this!{#ch14_l_036}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：賛成。  [voice 15785]
    $ show_sprites(("l 1 angry", "t 1"))
    voice "ch14_t_008"
    t "Agreed."

    # → next scene 613
    jump ch14_4_scene_613

label ch14_4_scene_611:

    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # [BGM      bgm      play=+19]
    $ play_bgm("t18", fadein=1.0)
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：確かにこれは脅しだ。
    $ show_sprites(("s 1 angry",))
    voice "ch14_s_122"
    s "This is a threat, certainly. But giving in and backing off—I can't do that.{#ch14_s_122}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：サイト……。  [voice 7039]
    $ show_sprites(("l 1 sad", "s 1 angry"))
    voice "ch14_l_037"
    l "Saito…"
    $ tndl(30)

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：こんなひどいことをする奴らを……。
    $ show_sprites(("l 1 sad", "s 1"))
    voice "ch14_s_123"
    s "People who do such terrible things… can't be allowed to run rampant.{#ch14_s_123}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：そうね。
    $ show_sprites(("l 1", "s 1"))
    voice "ch14_l_038"
    l "Right. I can't forgive them either.{#ch14_l_038}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：賛成。  [voice 15786]
    $ show_sprites(("l 1", "t 1"))
    voice "ch14_t_009"
    t "Agreed."

    # → next scene 613
    jump ch14_4_scene_613

label ch14_4_scene_612:

    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # [BGM      bgm      play=+19]
    $ play_bgm("t18", fadein=1.0)
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     image=+431, level=160, dir=2A]
    # サイト：（しかし、『おにいちゃん』って慕ってくれる
    $ show_sprites(("s 3 shy",))
    th "Still, Kirche calling me 'big brother' is kind of cute…{#ch14_s_124}"

    # [SPRITE   lay5     image=+398, level=160, dir=1A]
    # サイト：（ホント、いつものキュルケもいいけど、
    $ show_sprites(("s 1 shy",))
    th "Honestly, the usual Kirche is nice too, but this Kirche is…{#ch14_s_125}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：サイト！
    $ show_sprites(("l 1 angry", "s 1 shy"))
    voice "ch14_l_039"
    l "Saito! What are you grinning at while looking at Kirche!?{#ch14_l_039}"
    $ tndl(-30)

    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # サイト：はうっ！
    $ show_sprites(("l 1 angry", "s 3 angry"))
    voice "ch14_s_126"
    s "Eep! I-I'm not grinning at all!{#ch14_s_126}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：サイト、本当にやる気あるんでしょうね？  [voice 7042]
    $ show_sprites(("l 3 angry", "s 3 angry"))
    voice "ch14_l_040"
    l "Saito, do you really intend to fight?{#ch14_l_040}"

    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：も、もちろんであります。
    $ show_sprites(("l 3 angry", "s 1 angry"))
    voice "ch14_s_127"
    s "O-Of course, mistress!{#ch14_s_127}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：まったく、もう！  [voice 7043]
    $ show_sprites(("l 1", "s 1 angry"))
    voice "ch14_l_041"
    l "Honestly, really!{#ch14_l_041}"

    # → next scene 613
    jump ch14_4_scene_613

label ch14_4_scene_613:

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # [BGM      bgm      play=+19]
    $ play_bgm("t18", fadein=1.0)
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [SPRITE   lay5     x=464, y=416]
    # [LAYER    lay0     hide]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：キュルケのしぐさはかわいいけど、
    $ show_sprites(("l 1 sad",))
    voice "ch14_l_042"
    l "Kirche's antics are cute, but it's really throwing me off.{#ch14_l_042}"

    # [SPRITE   lay1     x=-96, y=0]
    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：普段のミス・ツェルプストーからは、
    $ show_sprites(("l 1 sad", "si 1"))
    voice "ch14_si_006"
    si "It's hard to imagine this from the usual Miss Zerbst—so shy and quiet.{#ch14_si_006}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay2     hide]
    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：うふふ、おにいちゃん。  [voice 3754]
    $ show_sprites(("k 1 happy",))
    voice "ch14_k_086"
    k "Ufufu, big brother.{#ch14_k_086}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：まったく、それにしても、
    $ show_sprites(("l 1 angry",))
    voice "ch14_l_043"
    l "Honestly, why does that stupid dog get to be 'big brother'!!{#ch14_l_043}"

    # [SPRITE   lay1     x=-96, y=0]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：うらやましい？  [voice 15787]
    $ show_sprites(("l 1 angry", "t 1"))
    voice "ch14_t_010"
    t "Jealous?{#ch14_t_010}"

    # [SPRITE   lay1     image=+343, level=160, dir=2A]
    # ルイズ：う、うらやましくなんかないわよ！  [voice 7046]
    $ show_sprites(("l 3 shy", "t 1"))
    voice "ch14_l_044"
    l "I-I'm not jealous at all!{#ch14_l_044}"

    # [SPRITE   lay1     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay3     image=+852, level=160, dir=1A]
    # モンモランシー：時間がかかるかもしれないけど、
    $ show_sprites(("m 1",))
    voice "ch14_m_013"
    m "It may take time, but I'll try to make a medicine.{#ch14_m_013}"

    # [SPRITE   lay3     x=-96, y=0]
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：なんとかなるのか！
    $ show_sprites(("m 1", "s 1 angry"))
    voice "ch14_s_128"
    s "Can you manage it! Montmon!{#ch14_s_128}"

    # [SPRITE   lay3     image=+858, level=160, dir=1A]
    # モンモランシー：保証はできないけどね。  [voice 4137]
    $ show_sprites(("m 1 sad", "s 1 angry"))
    voice "ch14_m_014"
    m "I can't promise anything, though.{#ch14_m_014}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：モンモン……。
    $ show_sprites(("m 1 sad", "s 1"))
    voice "ch14_s_129"
    s "Montmon… You really are amazing, you know.{#ch14_s_129}"

    # [SPRITE   lay3     image=+856, level=160, dir=1A]
    # モンモランシー：どういう意味よ！
    $ show_sprites(("m 1 angry", "s 1"))
    voice "ch14_m_015"
    m "What's that supposed to mean! Honestly!{#ch14_m_015}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay3     image=+891, level=160, dir=2A]
    # モンモランシー：それより、あなた達はこれからどうするの？
    $ show_sprites(("m 4 sad",))
    voice "ch14_m_016"
    m "More importantly, what will you all do now? Not forgiving them is fine, but our enemy is a huge organization.{#ch14_m_016}"

    # [SPRITE   lay3     image=+858, level=160, dir=1A]
    # モンモランシー：悔しいけど、これ以上は女王様に助けて
    $ show_sprites(("m 1 sad",))
    voice "ch14_m_017"
    m "I hate to say it, but you should ask the Queen for help.{#ch14_m_017}"

    # [SPRITE   lay3     x=224, y=0]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：少し考えさせて……。
    $ show_sprites(("l 1", "m 1 sad"))
    voice "ch14_l_045"
    l "Let me think a little… What are they really planning?{#ch14_l_045}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay3     hide]
    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # → next scene 614
    jump ch14_4_scene_614

label ch14_4_scene_614:

    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+29]
    $ play_bgm("t28", fadein=1.0)
    # [LAYER    lay0     image=+590, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch14_t_011}"

    # キュルケ：……。
    k "…{#ch14_k_087}"

    # サイト：（キュルケのやつ、静かになったと思ったら、
    $ show_sprites(("k 1", "t 1 happy"))
    th "Kirche went quiet—so she was with Tabitha, huh…{#ch14_s_130}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：キュルケ、タバサと何をしてるんだい？  [voice 13010]
    $ show_sprites(("k 1", "s 1"))
    voice "ch14_s_131"
    s "Kirche, what are you doing with Tabitha?{#ch14_s_131}"

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：うん、タバサおねえちゃんに、
    $ show_sprites(("k 1 happy", "s 1"))
    voice "ch14_k_088"
    k "Mm. Tabitha onee-chan is reading me a story.{#ch14_k_088}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：うん。  [voice 15788]
    $ show_sprites(("k 1 happy", "t 1"))
    voice "ch14_t_012"
    t "Mm."

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：ねぇ、もっとごほんをよんで！  [voice 3756]
    $ show_sprites(("k 4", "t 1"))
    voice "ch14_k_089"
    k "Hey, read more stories!{#ch14_k_089}"

    # [LAYER    lay0     image=+590, level=160, dir=1A]
    # タバサ：こうして、王子様はドラゴンを倒すことが
    $ show_sprites(("k 4", "t 1 happy"))
    voice "ch14_t_013"
    t "And so, the prince was able to defeat the dragon.{#ch14_t_013}"

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：わーい、やったー。  [voice 3757]
    $ show_sprites(("k 1 happy", "t 1 happy"))
    voice "ch14_k_090"
    k "Yay! Yay!{#ch14_k_090}"

    # サイト：（普段はお姉さんの役割だったキュルケを
    th "Tabitha is soothing Kirche—the one who's usually the big sister…{#ch14_s_132}"

    menu:
        "Watch over them warmly{#ch14_4_c_614_1}":
            jump ch14_4_scene_615
        "Feel a little relieved{#ch14_4_c_614_2}":
            jump ch14_4_scene_616
        "Jealous of Tabitha{#ch14_4_c_614_3}":
            jump ch14_4_scene_617

label ch14_4_scene_615:

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # [LAYER    lay0     image=+590, level=160, dir=1A]
    # [BGM      bgm      play=+29]
    $ play_bgm("t28", fadein=1.0)
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [SPRITE   lay6     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：タバサって実は面倒見がいいんだな。  [voice 13011]
    $ show_sprites(("s 1",))
    voice "ch14_s_133"
    s "Tabitha's actually quite good with kids.{#ch14_s_133}"

    # [SPRITE   lay5     x=224, y=0]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：そう？  [voice 15790]
    $ show_sprites(("t 1", "s 1"))
    voice "ch14_t_014"
    t "Is she?{#ch14_t_014}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：……？  [voice 3758]
    $ show_sprites(("k 1 sad",))
    voice "ch14_k_091"
    k "…?{#ch14_k_091}"

    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # → next scene 618
    jump ch14_4_scene_618

label ch14_4_scene_616:

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # [LAYER    lay0     image=+590, level=160, dir=1A]
    # [BGM      bgm      play=+29]
    $ play_bgm("t28", fadein=1.0)
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [SPRITE   lay6     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：ありがと、タバサ。
    $ show_sprites(("s 1",))
    voice "ch14_s_134"
    s "Thanks, Tabitha. You saved me.{#ch14_s_134}"

    # [SPRITE   lay5     x=224, y=0]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：……？  [voice 15791]
    $ show_sprites(("t 1", "s 1"))
    voice "ch14_t_015"
    t "…?{#ch14_t_015}"

    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：いや、キュルケがこうなってから、
    $ show_sprites(("t 1", "s 3"))
    voice "ch14_s_135"
    s "Well, ever since Kirche turned like this, she's been glued to me. It's a relief.{#ch14_s_135}"
    $ tndl(30)

    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch14_t_016}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # → next scene 618
    jump ch14_4_scene_618

label ch14_4_scene_617:

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # [LAYER    lay0     image=+590, level=160, dir=1A]
    # [BGM      bgm      play=+29]
    $ play_bgm("t28", fadein=1.0)
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [SPRITE   lay6     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：（な、なんだろう、この胸のもやもやは……）
    $ show_sprites(("s 1 sad",))
    th "What's this feeling in my chest…?{#ch14_s_136}"

    # サイト：（そんな風にタバサと一緒に
    th "Reading a book with Tabitha like this…{#ch14_s_137}"

    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：お、お兄ちゃんはさびしいぞー！  [voice 13014]
    $ show_sprites(("s 1 angry",))
    voice "ch14_s_138"
    s "B-Big brother is lonely!{#ch14_s_138}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：どうしたの？
    $ show_sprites(("k 4", "s 1 angry"))
    voice "ch14_k_092"
    k "What's wrong, big brother?{#ch14_k_092}"

    # [SPRITE   lay6     hide]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch14_t_017}"
    $ tndl(-30)

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：い、いやなんでも……。  [voice 13015]
    $ show_sprites(("t 1 sad", "s 3 sad"))
    voice "ch14_s_139"
    s "N-No, it's nothing…"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # → next scene 618
    jump ch14_4_scene_618

label ch14_4_scene_618:

    # [BGM      bgm      play=+29]
    $ play_bgm("t28", fadein=1.0)
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # null：………。 (no voice)
    # [BG       stage    hide]
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+19]
    $ play_bgm("t18", fadein=1.0)
    # [SPRITE   lay7     image=+962, level=160, dir=1B]
    # ハルナ：平賀くん、キュルケさんにつきっきりですね。  [voice 2451]
    $ show_sprites(("ha 2",))
    voice "ch14_ha_004"
    ha "Hiraga-kun, you're glued to Kirche-san, aren't you?{#ch14_ha_004}"

    # [SPRITE   lay7     x=224, y=0]
    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # シエスタ：サイトさん、本当は小さい娘が
    $ show_sprites(("si 1 sad", "ha 2"))
    voice "ch14_si_007"
    si "Saito-san, do you actually like little girls?{#ch14_si_007}"

    # [SPRITE   lay7     image=+968, level=160, dir=1B]
    # ハルナ：平賀くん、日本ではそんなこと
    $ show_sprites(("si 1 sad", "ha 2 sad"))
    voice "ch14_ha_005"
    ha "Hiraga-kun, in Japan you were never like this… But maybe you were just hiding it…{#ch14_ha_005}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：ま、まあまあ……。  [voice 15076]
    $ show_sprites(("si 1", "ha 2 sad"))
    voice "ch14_si_008"
    si "N-Now, now…{#ch14_si_008}"

    # [SPRITE   lay7     image=+962, level=160, dir=1B]
    # ハルナ：平賀くん、たとえ異世界でも犯罪は
    $ show_sprites(("si 1", "ha 2"))
    voice "ch14_ha_006"
    ha "Hiraga-kun, even in another world, crime is still wrong.{#ch14_ha_006}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay7     hide]
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：ちょっと待て、おまえら。
    $ show_sprites(("s 1 angry",))
    voice "ch14_s_140"
    s "Hold on, you two. What do you think I am?{#ch14_s_140}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay7     image=+968, level=160, dir=1B]
    # ハルナ：……。  [voice 2454]
    $ show_sprites(("ha 2 sad", "s 1 angry"))
    voice "ch14_ha_007"
    ha "…{#ch14_ha_007}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay6     image=+715, level=160, dir=2A]
    # キュルケ：おにいちゃ～～ん！
    $ show_sprites(("k 4 sad", "s 1 angry"))
    voice "ch14_k_093"
    k "Big broooother! I'm sleepy…{#ch14_k_093}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：お、おいっ！
    $ show_sprites(("k 4 sad", "s 3 sad"))
    voice "ch14_s_141"
    s "H-Hey! Kirche, don't hug me.{#ch14_s_141}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [EVENT_CG event    image=+254, level=80]
    $ dissolve_fx("k_knee", type="cg")
    # [TRANS trans("crossfade", 1000)]
    # キュルケ：おにいちゃんのおひざ、あったかーい。
    $ show_sprites(None)
    voice "ch14_k_094"
    k "Big brother's lap is warmmm. Good niiight…{#ch14_k_094}"

    # ハルナ：ああっ、ひざまくらですか！
    voice "ch14_ha_008"
    ha "Ah! A lap pillow! What an attack!{#ch14_ha_008}"

    # シエスタ：い、いいんですか！
    voice "ch14_si_009"
    si "I-Is this all right! Miss Valliere!?{#ch14_si_009}"

    # ルイズ：し、知らないもん！  [voice 7048]
    voice "ch14_l_046"
    l "I-I don't know!{#ch14_l_046}"

    # キュルケ：……おにいちゃん、だいすき。  [voice 3762]
    voice "ch14_k_095"
    k "…Big brother, I love you.{#ch14_k_095}"

    # タバサ：……。
    t "…{#ch14_t_018}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay7     hide]
    # [SPRITE   lay2     hide]
    # [SPRITE   lay6     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # サイト：（はぁ……。
    $ show_sprites(None)
    th "Sigh… What am I supposed to do? At this rate, I won't last…{#ch14_s_142}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # 【デート】キュルケ → scene 1189 (дата после финальной сцены 618).
    # 【デート進行】 → scene 619 = начало следующей главы (после даты).
    # Гейт даты: zero_tundele < 40 → getTunScene(), >= 211 → getDeleScene()
    # (канон SCENE_0003.txt:2551-2585; 18+18 входов через tndl_call_extra()).
    # Шаблон — ch1_10:18.
    if zero_tundele < 40:
        $ tndl_shown = tndl_call_extra(True, zero_tun_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch15
    if zero_tundele >= 211:
        $ tndl_shown = tndl_call_extra(False, zero_dele_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch15
    jump ch14_4_scene_1189

# ---------------------------------------------------------------------------
# extra 1485–1488 (поиски Уэзерби) портированы в script-ch14_2.rpy.
# extra 1489–1492 (поиски Кирке) — ветка move-меню сцены 599.
# ---------------------------------------------------------------------------

label ch14_4_scene_1489:

    # [BG       stage    image=+64, level=200]
    $ fade_fx("royal_hallway_night")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+28]
    $ play_bgm("t27", fadein=1.0)
    # [SPRITE   lay2     image=+493, level=160, dir=1A]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # シエスタ：あ、サイトさん！  [voice 14470]
    $ show_sprites(("l 1", "si 1 angry"))
    voice "ch14_si_010"
    si "Oh! Saito-san!{#ch14_si_010}"

    # ルイズ：サイトっ！  [voice 5013]
    voice "ch14_l_047"
    l "Saito!{#ch14_l_047}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：キュルケは……いたか？  [voice 10165]
    $ show_sprites(("s 2 angry",))
    voice "ch14_s_143"
    s "Did you find… Kirche?{#ch14_s_143}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：だめ、どこにもいないわ。  [voice 5014]
    $ show_sprites(("l 1 sad", "s 2 angry"))
    voice "ch14_l_048"
    l "No. She's nowhere.{#ch14_l_048}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：警備の兵士さんにもお手伝いを
    $ show_sprites(("si 1", "s 2 angry"))
    voice "ch14_si_011"
    si "I asked the guards to help too.{#ch14_si_011}"

    # [SPRITE   lay2     image=+528, level=160, dir=2A]
    # シエスタ：これで少しは見つかりやすくなったはず
    $ show_sprites(("si 4 sad", "s 2 angry"))
    voice "ch14_si_012"
    si "That should make her easier to find… though…{#ch14_si_012}"

    # サイト：そ、そうか……。
    voice "ch14_s_144"
    s "I-I see. Then I'll search the other places too!{#ch14_s_144}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：サイト、気をつけてね。
    $ show_sprites(("l 1", "s 2 angry"))
    voice "ch14_l_049"
    l "Be careful, Saito. The moment you find her, call me right away.{#ch14_l_049}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：ああ、分かった。  [voice 10167]
    $ show_sprites(("l 1", "s 2"))
    voice "ch14_s_145"
    s "Yeah, I understand.{#ch14_s_145}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 1489 (стаб) → продолжение основной линии, сцена 604
    jump ch14_3_scene_604

label ch14_4_scene_1490:

    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+8]
    $ play_bgm("t7", fadein=1.0)
    play sound sfx_0037
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：タバサ！
    $ show_sprites(("s 2 angry",))
    voice "ch14_s_146"
    s "Tabitha! Montmon!{#ch14_s_146}"

    # サイト：キュルケは見つかった？  [voice 10169]
    voice "ch14_s_147"
    s "Did you find Kirche?{#ch14_s_147}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch14_t_019}"

    # [LAYER    lay0     x=224, y=0]
    # [SPRITE   lay3     image=+858, level=160, dir=1A]
    # モンモランシー：ダメね。
    $ show_sprites(("m 1 sad", "t 1"))
    voice "ch14_m_018"
    m "No luck. We have no leads here either.{#ch14_m_018}"

    # [SPRITE   lay3     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：そうか。
    $ show_sprites(("s 4 sad",))
    voice "ch14_s_148"
    s "I see. I'll check the other places, then.{#ch14_s_148}"

    # [SPRITE   lay5     x=224, y=0]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # タバサ：キュルケをお願い。  [voice 15526]
    $ show_sprites(("t 1 sad", "s 4 sad"))
    voice "ch14_t_020"
    t "Please find Kirche.{#ch14_t_020}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：分かってるって。  [voice 10171]
    $ show_sprites(("t 1 sad", "s 2"))
    voice "ch14_s_149"
    s "I know.{#ch14_s_149}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay3     image=+858, level=160, dir=1A]
    # モンモランシー：……。  [voice 4012]
    $ show_sprites(("m 1 sad", "s 2"))
    voice "ch14_m_019"
    m "…{#ch14_m_019}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：（大丈夫だって。
    $ show_sprites(("m 1 sad", "s 2 angry"))
    th "She'll be fine. It's Kirche, after all… Yeah… Kirche will be fine!{#ch14_s_150}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay3     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 1490 (стаб) → продолжение основной линии, сцена 604
    jump ch14_3_scene_604

label ch14_4_scene_1491:

    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+8]
    $ play_bgm("t7", fadein=1.0)
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：（この裏路地から分かれたはずだけど、
    $ show_sprites(("s 2 sad",))
    th "We should have split off from this back alley, but there's no trace of her…{#ch14_s_151}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：ギーシュ！
    $ show_sprites(("s 2 angry",))
    voice "ch14_s_152"
    s "Guiche! Did you find Kirche?{#ch14_s_152}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay4     image=+561, level=160, dir=1A]
    # ギーシュ：ダメだ。
    $ show_sprites(("g 1 sad", "s 2 angry"))
    voice "ch14_g_001"
    g "No. How about you?{#ch14_g_001}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：いない……。  [voice 10173]
    $ show_sprites(("g 1 sad", "s 2 sad"))
    voice "ch14_s_153"
    s "Not here…{#ch14_s_153}"

    # [SPRITE   lay4     hide]
    # [SPRITE   lay7     image=+966, level=160, dir=1B]
    # ハルナ：平賀くん！  [voice 1962]
    $ show_sprites(("ha 2 angry", "s 2 sad"))
    voice "ch14_ha_009"
    ha "Hiraga-kun!{#ch14_ha_009}"

    # ハルナ：キュルケさんが敵に捕まったって
    voice "ch14_ha_010"
    ha "I heard Kirche-san was taken by the enemy!{#ch14_ha_010}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：ウェザリーがあの爆弾使いの
    $ show_sprites(("ha 2 angry", "s 2 angry"))
    voice "ch14_s_154"
    s "Weatherly was in with that bomb-thrower, it seems.{#ch14_s_154}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：キュルケは俺をかばって……。  [voice 10175]
    $ show_sprites(("ha 2 angry", "s 2 sad"))
    voice "ch14_s_155"
    s "Kirche shielded me…{#ch14_s_155}"

    # [SPRITE   lay7     image=+968, level=160, dir=1B]
    # ハルナ：……。  [voice 1964]
    $ show_sprites(("ha 2 sad", "s 2 sad"))
    voice "ch14_ha_011"
    ha "…{#ch14_ha_011}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：とりあえず他も探してみるよ！
    $ show_sprites(("ha 2 sad", "s 2 angry"))
    voice "ch14_s_156"
    s "I'll search the other places for now! Guiche, Haruna, I'm counting on you too.{#ch14_s_156}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay4     image=+559, level=160, dir=1A]
    # ギーシュ：あたりまえさ。
    $ show_sprites(("g 1 angry", "s 2 angry"))
    voice "ch14_g_002"
    g "Of course. Protecting a beautiful woman is a knight's duty.{#ch14_g_002}"

    # [SPRITE   lay4     hide]
    # [SPRITE   lay7     image=+962, level=160, dir=1B]
    # ハルナ：私も探してみるわ。  [voice 1965]
    $ show_sprites(("ha 2", "s 2 angry"))
    voice "ch14_ha_012"
    ha "I'll look too.{#ch14_ha_012}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：じゃあ。  [voice 10177]
    $ show_sprites(("ha 2", "s 2"))
    voice "ch14_s_157"
    s "Right.{#ch14_s_157}"

    # [SPRITE   lay7     image=+966, level=160, dir=1B]
    # ハルナ：平賀くん、頑張ってね！  [voice 1966]
    $ show_sprites(("ha 2 angry", "s 2"))
    voice "ch14_ha_013"
    ha "Hang in there, Hiraga-kun!{#ch14_ha_013}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay7     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 1491 (стаб) → продолжение основной линии, сцена 604
    jump ch14_3_scene_604

label ch14_4_scene_1492:

    # [BG       stage    image=+60, level=200]
    $ fade_fx("town_square_night")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+8]
    $ play_bgm("t7", fadein=1.0)
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：（ここにはキュルケはいないみたいだな）
    $ show_sprites(("s 4 sad",))
    th "Kirche isn't here either…{#ch14_s_158}"

    # サイト：（どこに行っちまったんだよ、
    th "Where did you go, Kirche…?{#ch14_s_159}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：……。
    s "…{#ch14_s_160}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：（ちくしょう、俺のせいだ。
    $ show_sprites(("s 2 angry",))
    th "Damn it, this is my fault. If I'd been more careful…{#ch14_s_161}"

    # サイト：（無事で待っててくれよ、キュルケ！）
    th "Stay safe and wait for me, Kirche!{#ch14_s_162}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 1492 (стаб) → продолжение основной линии, сцена 604
    jump ch14_3_scene_604

# ---------------------------------------------------------------------------
# Дейт Кирке 1189–1193 (源码 SCENE 1189–1193); после него — сцена 619 = ch15.
# ---------------------------------------------------------------------------

label ch14_4_scene_1189:

    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+14]
    $ play_bgm("t13", fadein=1.0)
    # サイト：（なんだか今日はいろいろなことがあって、
    th "So much happened today… I'm worn out.{#ch14_s_163}"

    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+252, level=80]
    $ dissolve_fx("k_cute", type="cg")
    # [TRANS trans("crossfade", 1000)]
    # [BG       stage    vibrate=14]
    # [EVENT_CG event    vibrate=14]
    # [SPRITE   lay5     vibrate=14]
    # [SPRITE   lay6     vibrate=14]
    # [VIBRATE vibrate(2)]
    $ shake_fx(duration=0.8)
    # [BG       stage    hide, reset]
    # [EVENT_CG event    reset]
    # [SPRITE   lay5     hide, reset]
    # [SPRITE   lay6     hide, reset]
    # キュルケ：おにいちゃん。  [voice 2859]
    $ show_sprites(None)
    voice "ch14_k_099"
    k "Big brother."

    # サイト：おわっ、キュルケ！  [voice 9078]
    voice "ch14_s_164"
    s "Whoa! Kirche!{#ch14_s_164}"

    # サイト：ど、どうしたんだ？
    voice "ch14_s_165"
    s "W-What's wrong? Out here so late at night.{#ch14_s_165}"

    # キュルケ：あ、あのね。
    voice "ch14_k_100"
    k "U-Um… Well…{#ch14_k_100}"

    # [EVENT_CG event    image=+253, level=80]
    $ dissolve_fx("k_cute_2", type="cg")
    # キュルケ：おへやがこわいの……。  [voice 2861]
    voice "ch14_k_101"
    k "I'm scared of my room…{#ch14_k_101}"

    # サイト：怖いって……。
    voice "ch14_s_166"
    s "Scared? Did something happen?{#ch14_s_166}"

    # キュルケ：くらくて……しずかで……。  [voice 2862]
    voice "ch14_k_102"
    k "It's dark… and quiet…{#ch14_k_102}"

    # キュルケ：ね、おにいちゃん。
    voice "ch14_k_103"
    k "Hey, big brother. Can I sleep with you…?{#ch14_k_103}"

    # サイト：うっ。  [voice 9081]
    voice "ch14_s_167"
    s "Ugh.{#ch14_s_167}"

    # キュルケ：ダメなの？  [voice 2864]
    voice "ch14_k_104"
    k "Is that not allowed?{#ch14_k_104}"

    # サイト：ちょ、ちょっと待って！
    voice "ch14_s_168"
    s "W-Wait a second! You can't say that looking up at me like that…{#ch14_s_168}"

    menu:
        "Gladly{#ch14_4_c_1189_1}":
            jump ch14_4_scene_1190
        "…Well, all right{#ch14_4_c_1189_2}":
            jump ch14_4_scene_1191
        "N-No, absolutely not!{#ch14_4_c_1189_3}":
            jump ch14_4_scene_1192

label ch14_4_scene_1190:

    # [BGM      bgm      play=+14]
    $ play_bgm("t13", fadein=1.0)
    # [EVENT_CG event    image=+253, level=80]
    $ dissolve_fx("k_cute_2", type="cg")
    # サイト：だ、大歓迎……かな？  [voice 9083]
    voice "ch14_s_169"
    s "M-More than welcome… I think?{#ch14_s_169}"

    # [EVENT_CG event    image=+252, level=80]
    $ dissolve_fx("k_cute", type="cg")
    # キュルケ：ホント！
    voice "ch14_k_105"
    k "Really! Big brother!"

    # キュルケ：おにいちゃんといっしょ。
    voice "ch14_k_106"
    k "With big brother. Together with big brother.{#ch14_k_106}"

    # サイト：ううっ……。
    voice "ch14_s_170"
    s "Ugh… Are you sure that was all right?{#ch14_s_170}"

    # → next scene 1193
    jump ch14_4_scene_1193

label ch14_4_scene_1191:

    # [BGM      bgm      play=+14]
    $ play_bgm("t13", fadein=1.0)
    # [EVENT_CG event    image=+253, level=80]
    $ dissolve_fx("k_cute_2", type="cg")
    # サイト：はぁ、仕方ないか。  [voice 9085]
    voice "ch14_s_171"
    s "Sigh. All right, then.{#ch14_s_171}"

    # サイト：いいよ、
    voice "ch14_s_172"
    s "Fine. You can, Kirche.{#ch14_s_172}"

    # [EVENT_CG event    image=+252, level=80]
    $ dissolve_fx("k_cute", type="cg")
    # キュルケ：ホント！
    voice "ch14_k_107"
    k "Really! Big brother!"

    # サイト：こんなキュルケを放ってはおけないもんな。  [voice 9087]
    voice "ch14_s_173"
    s "I can't just leave Kirche like this.{#ch14_s_173}"

    # キュルケ：やった～～！
    voice "ch14_k_108"
    k "Yayyy! With big brother! Together!{#ch14_k_108}"

    # サイト：あはは。  [voice 9088]
    voice "ch14_s_174"
    s "Ahaha.{#ch14_s_174}"

    # → next scene 1193
    jump ch14_4_scene_1193

label ch14_4_scene_1192:

    # [BGM      bgm      play=+14]
    $ play_bgm("t13", fadein=1.0)
    # [EVENT_CG event    image=+253, level=80]
    $ dissolve_fx("k_cute_2", type="cg")
    # サイト：ダメ！
    voice "ch14_s_175"
    s "No! Absolutely not!{#ch14_s_175}"

    # キュルケ：そんな、おにいちゃん！  [voice 2869]
    voice "ch14_k_109"
    k "But, big brother!{#ch14_k_109}"

    # サイト：そ、そんなこと言われたって！  [voice 9090]
    voice "ch14_s_176"
    s "D-Don't look at me like that!{#ch14_s_176}"

    # キュルケ：うう～～。  [voice 2870]
    voice "ch14_k_110"
    k "Booohoo…{#ch14_k_110}"

    # サイト：わ、分かった！
    voice "ch14_s_177"
    s "O-All right! I said all right, so don't cry!{#ch14_s_177}"

    # [EVENT_CG event    image=+252, level=80]
    $ dissolve_fx("k_cute", type="cg")
    # [BG       stage    vibrate=14]
    # [EVENT_CG event    vibrate=14]
    # [SPRITE   lay5     vibrate=14]
    # [SPRITE   lay6     vibrate=14]
    # [VIBRATE vibrate(2)]
    $ shake_fx(duration=0.8)
    # [BG       stage    hide, reset]
    # [EVENT_CG event    reset]
    # [SPRITE   lay5     hide, reset]
    # [SPRITE   lay6     hide, reset]
    # キュルケ：えへへ、おにいちゃん！
    $ show_sprites(None)
    voice "ch14_k_111"
    k "Ehehe, big brother! I love you~.{#ch14_k_111}"

    # サイト：だ、抱きつくんじゃないって！  [voice 9092]
    voice "ch14_s_178"
    s "D-Don't just hug me!{#ch14_s_178}"

    # → next scene 1193
    jump ch14_4_scene_1193

label ch14_4_scene_1193:

    # [BGM      bgm      play=+14]
    $ play_bgm("t13", fadein=1.0)
    # [EVENT_CG event    image=+252, level=80]
    $ dissolve_fx("k_cute", type="cg")
    # サイト：（体は大人、頭は子供……って
    th "Body of an adult, mind of a child… What a handful…!{#ch14_s_179}"

    # サイト：（でも、どうやってあやしたらいいんだ？）
    th "But how am I supposed to calm her down?{#ch14_s_180}"

    # サイト：そうだ、キュルケ。  [voice 9093]
    voice "ch14_s_181"
    s "That's it, Kirche.{#ch14_s_181}"

    # サイト：眠れないんだったら、なにかお話でもして
    voice "ch14_s_182"
    s "If you can't sleep, how about a story?{#ch14_s_182}"

    # キュルケ：おはなし？
    voice "ch14_k_112"
    k "A story? Yes, tell me, tell me!{#ch14_k_112}"

    # サイト：じゃあ『ウサギとカメ』のお話だな。  [voice 9095]
    voice "ch14_s_183"
    s "Then I'll tell you 'The Hare and the Tortoise'.{#ch14_s_183}"

    # キュルケ：うさぎとかめ？  [voice 2873]
    voice "ch14_k_113"
    k "The hare and the tortoise?{#ch14_k_113}"

    # サイト：お兄ちゃんの世界の昔話だよ。
    voice "ch14_s_184"
    s "It's an old tale from big brother's world. Once upon a time…{#ch14_s_184}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # null：………。 (no voice)
    # [BG       stage    hide]
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay5     image=+418, level=160, dir=1C]
    # キュルケ：……スゥ……スゥ。  [voice 2874]
    $ show_sprites(("s 5 sad",))
    voice "ch14_k_114"
    k "…Suu… Suu."

    # サイト：はあ、ようやく眠ってくれたか……。  [voice 9097]
    voice "ch14_s_185"
    s "Phew. Finally asleep, I guess…{#ch14_s_185}"

    # [SPRITE   lay5     image=+412, level=160, dir=1C]
    # サイト：いつものキュルケもいいけど、
    $ show_sprites(("s 5",))
    voice "ch14_s_186"
    s "The usual Kirche is nice, but this one isn't bad either.{#ch14_s_186}"

    # [SPRITE   lay5     image=+418, level=160, dir=1C]
    # サイト：ん？
    $ show_sprites(("s 5 sad",))
    voice "ch14_s_187"
    s "Hm? Now that I think about it…{#ch14_s_187}"

    # [SPRITE   lay5     image=+416, level=160, dir=1C]
    # サイト：どうやってキュルケを部屋まで運べばいいんだ？  [voice 9100]
    $ show_sprites(("s 5 angry",))
    voice "ch14_s_188"
    s "How am I supposed to carry her back to her room?{#ch14_s_188}"

    # [SPRITE   lay5     image=+418, level=160, dir=1C]
    # サイト：この状態をルイズに見られたら……。  [voice 9101]
    $ show_sprites(("s 5 sad",))
    voice "ch14_s_189"
    s "If Louise sees me like this…{#ch14_s_189}"

    # [VIBRATE vibrate(1)]
    $ shake_fx(duration=0.8)
    # サイト：（がたがたぶるぶる……）
    th "Chattering and trembling…"

    # キュルケ：……スゥ……スゥ。  [voice 2875]
    voice "ch14_k_115"
    k "…Suu… Suu."

    # [SPRITE   lay5     image=+412, level=160, dir=1C]
    # サイト：……。  [voice 9102]
    $ show_sprites(("s 5",))
    voice "ch14_s_191"
    s "…{#ch14_s_191}"

    # [SPRITE   lay5     image=+418, level=160, dir=1C]
    # サイト：しょうがない。
    $ show_sprites(("s 5 sad",))
    voice "ch14_s_192"
    s "No choice. Might as well brace myself.{#ch14_s_192}"

    # [SPRITE   lay5     image=+416, level=160, dir=1C]
    # サイト：ルイズなんて、怖くない。
    $ show_sprites(("s 5 angry",))
    voice "ch14_s_193"
    s "Louise isn't scary. Louise isn't scary.{#ch14_s_193}"

    # [SPRITE   lay5     image=+418, level=160, dir=1C]
    # [VIBRATE vibrate(1)]
    $ shake_fx(duration=0.8)
    # サイト：（がたがたぶるぶる……）
    $ show_sprites(("s 5 sad",))
    th "Chattering and trembling…"

    # キュルケ：……んっ、おにいちゃん。  [voice 2876]
    voice "ch14_k_116"
    k "…Mm, big brother.{#ch14_k_116}"

    # キュルケ：……だいすき。  [voice 2877]
    voice "ch14_k_117"
    k "…I love you.{#ch14_k_117}"

    # サイト：（もう、俺はどうしたらいいんですか！）
    th "What am I supposed to do!{#ch14_s_195}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [COFFEE]
    pause 1.0
    # → next scene 619 = начало главы 15
    jump ch15

    # ==== КОНЕЦ ГЛАВЫ 14 ====
    jump ch15
    return

