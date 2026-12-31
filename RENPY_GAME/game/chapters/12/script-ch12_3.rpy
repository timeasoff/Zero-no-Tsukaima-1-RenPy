# Глава 12, часть 3 (сцены 535–543): разоблачение, иллюзия, «женитьба».
# Источник: ps2_source/chapters/chapter_13_もう一人のハルナ.txt (SCENE 535-543).

label ch12_3:
    $ show_sprites(None)

label ch12_3_scene_535:

    # [BGM      bgm      play=+18]

    # [EVENT_CG event    image=+139, level=80]
    $ dissolve_fx("cat_ak", type="cg", new_music="t17")
    # サイト：アキナ！  [voice 13361]
    voice "ch12_s_065"
    s "Akina!{#ch12_s_065}"

    # アキナ：な、なんだよ、サイト！  [voice 245]
    voice "ch12_ak_049"
    ak "W-What, Saito!?{#ch12_ak_049}"

    # サイト：ウェザリーがなんだっていうんだ！
    voice "ch12_s_066"
    s "What's so special about Weatherby?! She's just using you!{#ch12_s_066}"

    # サイト：そんなことに利用されるのはやめろよ。
    voice "ch12_s_067"
    s "Stop letting her use you like that! What do you get out of siding with her?!{#ch12_s_067}"

    # アキナ：いいこと？
    voice "ch12_ak_050"
    ak "What do I get? What do you know about Weatherby-sama?!{#ch12_ak_050}"

    # → next scene 537
    jump ch12_3_scene_537

label ch12_3_scene_536:

    # [BGM      bgm      play=+18]

    # [EVENT_CG event    image=+139, level=80]
    $ dissolve_fx("cat_ak", type="cg", new_music="t17")
    # サイト：ウェザリー！
    voice "ch12_s_068"
    s "Weatherby! How could you do this to Haruna…!{#ch12_s_068}"

    # ウェザリー：この子が生きるには必要だったのよ。  [voice 16122]
    voice "ch12_w_003"
    w "It was necessary for this girl to survive.{#ch12_w_003}"

    # サイト：なんだと！  [voice 13365]
    voice "ch12_s_069"
    s "What!?{#ch12_s_069}"

    # → next scene 537
    jump ch12_3_scene_537

label ch12_3_scene_537:

    # [BGM      bgm      play=+18]

    # [EVENT_CG event    image=+139, level=80]
    $ dissolve_fx("cat_ak", type="cg", new_music="t17")
    # サイト：ウェザリー……。
    voice "ch12_s_070"
    s "Weatherby… Why would you do all this for the likes of the Reconquista?!{#ch12_s_070}"

    # ウェザリー：こちらにも事情があるの。
    voice "ch12_w_004"
    w "I have my reasons. I won't make excuses.{#ch12_w_004}"

    # ウェザリー：わたしはわたしの意思と事情で
    voice "ch12_w_005"
    w "I chose to use Haruna and the rest of you for my own ends.{#ch12_w_005}"

    # ウェザリー：わたし達を止めたければ、
    voice "ch12_w_006"
    w "If you want to stop us, show us you've got the strength to do it!{#ch12_w_006}"

    # [BGM      bgm      stop=1000]

    # [SPRITE   lay21    hide]
    # [SPRITE   lay20    hide]
    # [SPRITE   lay5     hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+71, level=200]
    $ fade_fx("tower", stop_music=True)
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay21    image=+1044, level=140, dir=2A]
    # ハルナ：え、えい……！  [voice 2631]
    $ show_sprites(("ak 2 angry",))
    voice "ch12_ha_020"
    ha "E-Eii…!{#ch12_ha_020}"

    play sound sfx_0062
    # ウェザリー：きゃぁぁぁぁっ！  [voice 16126]
    voice "ch12_w_007"
    w "Kyaaaa!{#ch12_w_007}"

    # [BGM      bgm      play=+27]
    $ play_bgm("t26", fadein=1.0)
    # [SPRITE   lay21    hide]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：へっ……？  [voice 13367]
    $ show_sprites(("s 2 sad",))
    voice "ch12_s_071"
    s "Huh…?!{#ch12_s_071}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：あ、ああああ……あたしは何を……。
    $ show_sprites(("ak 1 sad", "s 2 sad"))
    voice "ch12_ak_051"
    ak "A-Aaaa… what did I…? Was that Haruna's doing!?{#ch12_ak_051}"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：ウェ、ウェザリーは！？
    $ show_sprites(("l 1 sad", "s 2 sad"))
    voice "ch12_l_068"
    l "W-Weatherby?! Did she fall?!{#ch12_l_068}"

    # サイト：（……マ、マジ？
    th "N-No way. Did she just fall?{#ch12_s_072}"

    # サイト：（こ、こんな城のてっぺんから落ちたら
    th "F-From the top of a castle like this—even a Halkeginian wouldn't survive…{#ch12_s_073}"

    # ウェザリー：な、何をするの！
    voice "ch12_w_008"
    w "W-What are you doing! Haruna! …No, Akina!{#ch12_w_008}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：え？
    $ show_sprites(("l 1 sad", "s 2 angry"))
    voice "ch12_s_074"
    s "Eh? She's alive?{#ch12_s_074}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：とっさに出窓に捕まったのよ！  [voice 7289]
    $ show_sprites(("l 3", "s 2 angry"))
    voice "ch12_l_069"
    l "She caught hold of a bay window just in time!{#ch12_l_069}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [SPRITE   lay21    image=+1021, level=160, dir=1A]
    # アキナ：ウ、ウェザリー様！
    $ show_sprites(("ak 1 angry",))
    voice "ch12_ak_052"
    ak "W-Weatherby-sama! Hold on tight!{#ch12_ak_052}"

    # [SPRITE   lay21    x=224, y=0]
    # [SPRITE   lay20    image=+1065, level=160, dir=1A]
    # ウェザリー：そうか、そういうことか……。
    $ show_sprites(("w 1 angry", "ak 1 angry"))
    voice "ch12_w_009"
    w "So that's it… I can't believe Haruna can still take control…{#ch12_w_009}"

    # [SPRITE   lay20    image=+1067, level=160, dir=1A]
    # ウェザリー：くそ、今のショックで、
    $ show_sprites(("w 1 sad", "ak 1 angry"))
    voice "ch12_w_010"
    w "Damn it, I'm too shaken up to cast spells properly… Of all times…{#ch12_w_010}"

    # [SPRITE   lay20    image=+1061, level=160, dir=1A]
    # ウェザリー：ハルナには、後でもっと強力な術を
    $ show_sprites(("w 1", "ak 1 angry"))
    voice "ch12_w_011"
    w "I'll cast a stronger spell on Haruna later. One that'll keep her from ever resurfacing…{#ch12_w_011}"

    # [SPRITE   lay21    hide]
    play sound sfx_0065
    # [SPRITE   lay20    level=152]
    # [SPRITE   lay5     image=+471, level=150, dir=3B]
    # サイト：させるか！  [voice 13369]
    $ show_sprites(("w 1", "s 8 angry"))
    voice "ch12_s_075"
    s "Like hell you will!{#ch12_s_075}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay20    hide]
    # [SPRITE   lay20    image=+1088, level=132, dir=2A]
    # ウェザリー：あなた達……覚悟しなさい！  [voice 16131]
    $ show_sprites(("w 2 angry",))
    voice "ch12_w_012"
    w "You two… brace yourselves!{#ch12_w_012}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    call story_battle(537) from story_battle_537
    # [SPRITE   lay20    hide]
    # [SPRITE   lay7     hide]
    # [BG       stage    hide]
    # → next scene 538
    jump ch12_3_scene_538

label ch12_3_scene_538:

    # [BG       stage    image=+71, level=200]
    $ fade_fx("tower", new_music="t24")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+25]

    # [SPRITE   lay20    image=+1065, level=160, dir=1A]
    # ウェザリー：ぐぅっ！
    $ show_sprites(("w 1 angry",))
    voice "ch12_w_013"
    w "Ugh! Looks like this is it. Damn it, I was so close…{#ch12_w_013}"

    # [SPRITE   lay20    x=224, y=0]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：おとなしく縛につきなさい！  [voice 7290]
    $ show_sprites(("l 1", "w 1 angry"))
    voice "ch12_l_070"
    l "Surrender quietly!{#ch12_l_070}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay20    image=+1061, level=160, dir=1A]
    # ウェザリー：……。  [voice 16133]
    $ show_sprites(("w 1",))
    voice "ch12_w_014"
    w "…{#ch12_w_014}"

    # [SPRITE   lay20    image=+1063, level=160, dir=1A]
    # ウェザリー：ふっ。
    $ show_sprites(("w 1 happy",))
    voice "ch12_w_015"
    w "Heh. Looks like we've switched roles since the play.{#ch12_w_015}"

    # [SPRITE   lay20    image=+1061, level=160, dir=1A]
    # ウェザリー：今度はサイト達が追う側で、
    $ show_sprites(("w 1",))
    voice "ch12_w_016"
    w "This time Saito and his friends are the hunters, and I'm the one they've cornered…{#ch12_w_016}"

    # ウェザリー：なれば、わたしは台本どおりに
    voice "ch12_w_017"
    w "Then I'll play my part as the script demands.{#ch12_w_017}"

    # [SPRITE   lay20    x=-96, y=0]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：まて、ウェザリー！  [voice 13370]
    $ show_sprites(("w 1", "s 2 angry"))
    voice "ch12_s_076"
    s "Wait, Weatherby!{#ch12_s_076}"

    # [SPRITE   lay20    image=+1065, level=160, dir=1A]
    # ウェザリー：さらばだ。  [voice 16137]
    $ show_sprites(("w 1 angry", "s 2 angry"))
    voice "ch12_w_018"
    w "Farewell.{#ch12_w_018}"

    # [SPRITE   lay20    hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：ウェザリー！  [voice 7291]
    $ show_sprites(("l 1 angry",))
    voice "ch12_l_071"
    l "Weatherby!{#ch12_l_071}"

    # サイト：（ま、待てよ。
    th "W-Wait. From this height, she won't survive…{#ch12_s_077}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：ウェザリー様……。  [voice 249]
    $ show_sprites(("ak 1 sad",))
    voice "ch12_ak_053"
    ak "Weatherby-sama…{#m_shared_8924}"

    # [SPRITE   lay21    x=-96, y=0]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：……。  [voice 13371]
    $ show_sprites(("ak 1 sad", "s 2 sad"))
    voice "ch12_s_078"
    s "…{#ch12_s_078}"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+140, level=80]
    $ dissolve_fx("l_cast", type="cg", hide=True)
    # [TRANS trans("crossfade", 1000)]
    # ルイズ：サイト、これも戦いなの。

    voice "ch12_l_072"
    l "Saito, that's war. I'm going to use Void magic now. Keep a close eye on Akina.{#ch12_l_072}"

    # サイト：ああ……。  [voice 13372]
    voice "ch12_s_079"
    s "Yeah…{#ch12_s_079}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # ルイズ：イリュージョン！！  [voice 7293]
    voice "ch12_l_073"
    l "Illusion!!"

    # [LAYER    white    image=+2, level=0]

    # [EVENT_CG event    image=+141, level=80]
    $ flash_fx("l_cast_2", type="cg", new_music="t4", flash_timing=(1.0, 0.5, 1.0))
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # [BGM      bgm      play=+5]

    # サイト：な、なんだ！
    voice "ch12_s_080"
    s "W-What! An entire aerial fleet out of the clouds…!{#ch12_s_080}"

    # サイト：まさか、あれが幻だっていうのか？  [voice 13374]
    voice "ch12_s_081"
    s "You don't mean that's an illusion!?{#ch12_s_081}"

    # ルイズ：そうよ……。
    voice "ch12_l_074"
    l "That's right… Not one of those ships is real…{#ch12_l_074}"

    # サイト：敵の兵士が砲台から次々と逃げ出しているぞ。  [voice 13375]
    voice "ch12_s_082"
    s "The enemy soldiers are abandoning their batteries one after another!{#ch12_s_082}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+71, level=200]
    $ fade_fx("tower")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：良かった……。
    $ show_sprites(("l 1 sad",))
    voice "ch12_l_075"
    l "Thank goodness… This battle is over… at last.{#ch12_l_075}"

    # [SPRITE   lay1     x=-96, y=0]
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：ああ……。
    $ show_sprites(("l 1 sad", "s 2"))
    voice "ch12_s_083"
    s "Yeah… Louise, get some rest. Void magic takes a lot of willpower, doesn't it?{#ch12_s_083}"

    # ルイズ：うん、そうする。
    voice "ch12_l_076"
    l "Mm, I will. Phew… I'm a little… tired.{#ch12_l_076}"

    # サイト：お疲れ……ルイズ。  [voice 13377]
    voice "ch12_s_084"
    s "Good work… Louise.{#ch12_s_084}"

    stop se1
    # [BGM      bgm      stop=4000]
    $ show_sprites(None)
    $ dissolve_fx("black", duration=4.0, stop_music=True, music_fadeout=4.0, window_hide=True)
    pause 1.0
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 544
    jump ch12_4

label ch12_3_scene_539:

    # [BG       stage    image=+2, level=200]
    $ fade_fx("white")
    # [TRANS trans("crossfade", 500)]
    # [BG       stage    image=+1145, level=200]
    $ fade_fx("overlay")
    # [TRANS trans("crossfade", 1000)]
    # [BG       stage    image=+1173, level=200]
    $ fade_fx("overlay")
    # [TRANS trans("crossfade", 1000)]
    # [BG       stage    image=+1145, level=200]
    $ fade_fx("overlay")
    # [TRANS trans("crossfade", 1000)]
    # [BG       stage    image=+2, level=200]
    $ fade_fx("white")
    # [TRANS trans("crossfade", 2000)]
    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square", new_music="t30")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+31]

    $ ps2_ambience(audio.sfx_0037)
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：はあ、どうもお城の中っていうのは
    $ show_sprites(("s 3 sad",))
    voice "ch12_s_085"
    s "Phew. I can never relax in a castle.{#ch12_s_085}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：さてと、春奈は元気かな？
    $ show_sprites(("s 1",))
    voice "ch12_s_086"
    s "Well now, I wonder how Haruna's doing? Maybe it's Akina right now.{#ch12_s_086}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：ややこしいな。  [voice 8093]
    $ show_sprites(("s 1 sad",))
    voice "ch12_s_087"
    s "This is confusing.{#ch12_s_087}"

    # サイト：（正式には王宮の侍女となった春奈は、
    th "Haruna's officially a palace attendant now. Between covert assignments as Akina, she's gone back to training as a maid…{#ch12_s_088}"

    # サイト：（もっぱら王宮の皿や壺の破壊活動に
    th "Rumor has it she spends most of her time destroying palace plates and vases…{#ch12_s_089}"

    # サイト：（最初は笑っていたお姫さまも、
    th "Even the princess is at her wits' end these days, or so I hear. She used to laugh about it…{#ch12_s_090}"

    # [SPRITE   lay5     hide]
    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BGM      bgm      play=+11]
    pause(1.0)
    $ play_bgm("t10", fadein=1.0, restart=True)
    # [SPRITE   lay21    image=+1017, level=160, dir=1A]
    # サイト：（あ、ポニーテール……。
    $ show_sprites(("ak 1",))
    th "Ah, a ponytail… Which means…{#ch12_s_091}"

    # サイト：（今はアキナか……）
    th "So right now it's Akina…{#ch12_s_092}"

    # [SPRITE   lay21    x=-96, y=0]
    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：やあ、アキナ。
    $ show_sprites(("ak 1", "s 3"))
    voice "ch12_s_093"
    s "Hey, Akina. Doing well?{#ch12_s_093}"

    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：……。
    ak "…{#ch12_ak_054}"

    # [SPRITE   lay21    image=+1017, level=160, dir=1A]
    # アキナ：よ、よお、サイト。  [voice 0]
    voice "ch12_ak_055"
    ak "H-Hey, Saito.{#ch12_ak_055}"

    # アキナ：あいかわらずバカ面を下げているわね。  [voice 1]
    voice "ch12_ak_056"
    ak "Same old stupid look on your face, I see.{#ch12_ak_056}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：ど、どうかしたのか？
    $ show_sprites(("ak 1", "s 1 sad"))
    voice "ch12_s_094"
    s "W-What's wrong? You're awfully worked up.{#ch12_s_094}"

    # サイト：（と、いうか……、なんかしゃべり方が変だ）
    th "Actually… there's something odd about the way she's talking.{#ch12_s_095}"

    # アキナ：そ、そうだっけ？
    voice "ch12_ak_057"
    ak "R-Really? I assure you, I always speak this way.{#ch12_ak_057}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：あれ？
    $ show_sprites(("ak 1", "s 1"))
    voice "ch12_s_096"
    s "Huh? Since when do you talk so politely?{#ch12_s_096}"

    # [SPRITE   lay21    image=+1021, level=160, dir=1A]
    # アキナ：な、なに言ってるんだよ！
    $ show_sprites(("ak 1 angry", "s 1"))
    voice "ch12_ak_058"
    ak "Wh-What the hell are you on about?! I'm still me!{#ch12_ak_058}"

    # [SPRITE   lay21    image=+1017, level=160, dir=1A]
    # アキナ：つ、つまんないこと言ってないでさ。
    $ show_sprites(("ak 1", "s 1"))
    voice "ch12_ak_059"
    ak "Q-Quit nitpicking! I've got something important to tell you!{#ch12_ak_059}"

    # サイト：大切な話？  [voice 8097]
    voice "ch12_s_097"
    s "Important?{#ch12_s_097}"

    # [SPRITE   lay21    image=+1021, level=160, dir=1A]
    # アキナ：そ、そうだよ！
    $ show_sprites(("ak 1 angry", "s 1"))
    voice "ch12_ak_060"
    ak "T-That's right! Important!{#ch12_ak_060}"

    # [BGM      bgm      stop=1000]

    # [SPRITE   lay21    hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+126, level=80]
    $ dissolve_fx("s_ha_lie", type="cg", new_music="t15", restart_music=True, hide=True)
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+16]

    # サイト：いてっ！

    voice "ch12_s_098"
    s "Ow! If you want to talk, why'd you knock me over like that…?{#ch12_s_098}"

    # サイト：（アキナの体が間近に……。
    th "Akina's body is right against me… Damn. Why is my heart racing…{#ch12_s_099}"

    # アキナ：はやくハルナに求婚してやれ！  [voice 6]
    voice "ch12_ak_061"
    ak "Hurry up and ask for Haruna's hand!{#ch12_ak_061}"

    # サイト：ああ、求婚を……。  [voice 8099]
    voice "ch12_s_100"
    s "Oh, ask for her hand…{#ch12_s_100}"

    # サイト：……。  [voice 8100]
    voice "ch12_s_101"
    s "…{#ch12_s_101}"

    # サイト：……。
    voice "ch12_s_102"
    s "…{#ch12_s_102}"

    # サイト：……キュウコン？  [voice 8102]
    voice "ch12_s_103"
    s "…Her hand?{#ch12_s_103}"

    # サイト：……あの、アキナさん？
    voice "ch12_s_104"
    s "Um, Akina-san? What do you mean, ask for her hand?{#ch12_s_104}"

    # [EVENT_CG event    image=+128, level=80]
    $ dissolve_fx("s_ha_lie_3", type="cg")
    # アキナ：な、なによ！
    voice "ch12_ak_062"
    ak "Wh-What do you think I mean?!{#ch12_ak_062}"

    # アキナ：プロポーズよ、プロポーズ！  [voice 8]
    voice "ch12_ak_063"
    ak "Propose to her! Propose!{#ch12_ak_063}"

    # [EVENT_CG event    image=+127, level=80]
    $ dissolve_fx("s_ha_lie_2", type="cg")
    # アキナ：つまり、あなたがわたしにアイラブユーよ。  [voice 9]
    voice "ch12_ak_064"
    ak "In other words, you tell me you love me!{#ch12_ak_064}"

    # サイト：……。  [voice 8104]
    voice "ch12_s_105"
    s "…{#ch12_s_105}"

    # サイト：……は？  [voice 8105]
    voice "ch12_s_106"
    s "…Huh?{#dupmerge_0015}"

    # サイト：ええと、話が良く見えないのですけど？  [voice 8106]
    voice "ch12_s_107"
    s "Um, I'm not following the conversation at all…{#ch12_s_107}"

    # サイト：（いや、見えないわけじゃないけど。
    th "Well, I do get it, but… Akina's as wild as ever.{#ch12_s_108}"

    # [EVENT_CG event    image=+128, level=80]
    $ dissolve_fx("s_ha_lie_3", type="cg")
    # アキナ：……鈍感！
    voice "ch12_ak_065"
    ak "…You're so dense! No wonder Louise calls you a stupid dog.{#ch12_ak_065}"

    # [EVENT_CG event    image=+126, level=80]
    $ dissolve_fx("s_ha_lie", type="cg")
    # アキナ：いい、あのね……。  [voice 11]
    voice "ch12_ak_066"
    ak "All right, listen…{#ch12_ak_066}"

    # アキナ：ハ、ハルナは平賀くん……じゃなかった
    voice "ch12_ak_067"
    ak "H-Haruna likes Hiraga-kun… I mean, Saito. That's why she's been waiting so patiently…{#ch12_ak_067}"

    # [EVENT_CG event    image=+127, level=80]
    $ dissolve_fx("s_ha_lie_2", type="cg")
    # アキナ：あなたが……サイトが……、
    voice "ch12_ak_068"
    ak "…for you… for Saito to ask her to marry him.{#ch12_ak_068}"

    # サイト：そ、それはどういうご冗談で。  [voice 8107]
    voice "ch12_s_109"
    s "I-Is this some kind of joke?{#ch12_s_109}"

    # サイト：……っていうか、なんでいきなり結婚？  [voice 8108]
    voice "ch12_s_110"
    s "…And why marriage all of a sudden?{#ch12_s_110}"

    # サイト：ボ、ボクタチは高校生なワケで。  [voice 8109]
    voice "ch12_s_111"
    s "W-We're high school students, you know.{#ch12_s_111}"

    # [EVENT_CG event    image=+126, level=80]
    $ dissolve_fx("s_ha_lie", type="cg")
    # アキナ：だって、ライバルが多いし……、
    voice "ch12_ak_069"
    ak "But there are lots of rivals… and Mama said you can't even hold hands unless you're married!{#ch12_ak_069}"

    # [EVENT_CG event    image=+128, level=80]
    $ dissolve_fx("s_ha_lie_3", type="cg")
    # アキナ：と、とにかく！
    voice "ch12_ak_070"
    ak "A-Anyway! This is Haruna's wish!{#ch12_ak_070}"

    # サイト：い、いまどきそんなのって……。  [voice 8110]
    voice "ch12_s_112"
    s "I-It's not like people do that these days…{#ch12_s_112}"

    # サイト：春奈って前に、自分のことお嬢さんだって
    voice "ch12_s_113"
    s "Haruna once told me she was from a good family. Was she serious?{#ch12_s_113}"

    # サイト：（なんか、さっきから変だぞ？）
    th "Hang on, something's been off this whole time…{#ch12_s_114}"

    # サイト：（あれ、そういえば……。
    th "Now that I think about it… Was it Akina or Haruna who…{#ch12_s_115}"

    # サイト：（大切なお皿を割ったときに
    th "…broke an expensive plate and pretended they'd switched places to get out of trouble?{#ch12_s_116}"

    # サイト：（お茶菓子を分けたりするとき、
    th "And at teatime they'd switch places to get two helpings of sweets…{#ch12_s_117}"

    # サイト：（そんな笑い話を侍女の人から聞いたけど）
    th "The maids told me all sorts of stories like that…{#ch12_s_118}"

    # サイト：ま、まさか……。  [voice 8112]
    voice "ch12_s_119"
    s "N-No way…"

    menu:
        "Is it really Akina's wish?{#ch12_3_c_539_1}":
            jump ch12_3_scene_540
        "Is it really Haruna?{#ch12_3_c_539_2}":
            jump ch12_3_scene_541
        "Who is it really?{#ch12_3_c_539_3}":
            jump ch12_3_scene_542

label ch12_3_scene_540:

    # [BGM      bgm      play=+16]

    # [EVENT_CG event    image=+128, level=80]
    $ dissolve_fx("s_ha_lie_3", type="cg", new_music="t15")
    # サイト：そ、それって、ホントに春奈の望みなの？  [voice 8113]
    voice "ch12_s_120"
    s "I-Is that really what Haruna wants?{#ch12_s_120}"

    # サイト：もしかしたら、アキナの……。  [voice 8114]
    voice "ch12_s_121"
    s "Or is it what Akina wants…?{#ch12_s_121}"

    # [EVENT_CG event    image=+127, level=80]
    $ dissolve_fx("s_ha_lie_2", type="cg")
    # アキナ：ち、違うわよ！
    voice "ch12_ak_071"
    ak "T-That's not true! Akina may want it too, but so do I!{#ch12_ak_071}"

    # サイト：……へ？  [voice 8115]
    voice "ch12_s_122"
    s "…Huh?"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay5     hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay7     image=+957, level=160, dir=1A]
    # ハルナ：……あ？  [voice 1581]
    $ show_sprites(("ha 1 sad",))
    voice "ch12_ha_021"
    ha "…Eh?{#ch12_ha_021}"

    # ハルナ：……。  [voice 1582]
    voice "ch12_ha_022"
    ha "…{#ch12_ha_022}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay21    image=+1021, level=160, dir=1A]
    # アキナ：……ひ、ひどぉぉぉい！
    $ show_sprites(("ak 1 angry",))
    voice "ch12_ak_072"
    ak "…H-How could you?! Pretending to be me and saying whatever you like!{#ch12_ak_072}"

    # [SPRITE   lay21    x=-96, y=0]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：……は？  [voice 8116]
    $ show_sprites(("ak 1 angry", "s 3 sad"))
    voice "ch12_s_123"
    s "…Huh?{#ps2_13_1446}"

    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：ち、違うんだ。
    $ show_sprites(("ak 1 sad", "s 3 sad"))
    voice "ch12_ak_073"
    ak "N-No, you've got it wrong. That was Haruna pretending to be me!{#ch12_ak_073}"

    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：ちょっと待て、何がどうなってるんだよ！  [voice 8117]
    $ show_sprites(("ak 1 sad", "s 1 angry"))
    voice "ch12_s_124"
    s "Hold on, what's going on here!{#ch12_s_124}"

    # サイト：今度のアキナは本物なんだろうな！  [voice 8118]
    voice "ch12_s_125"
    s "You're really Akina this time, right?!{#ch12_s_125}"

    # サイト：どっちがどっちなんだよ！  [voice 8119]
    voice "ch12_s_126"
    s "Which one is which!?{#ch12_s_126}"

    # → next scene 543
    jump ch12_3_scene_543

label ch12_3_scene_541:

    # [BGM      bgm      play=+16]

    # [EVENT_CG event    image=+128, level=80]
    $ dissolve_fx("s_ha_lie_3", type="cg", new_music="t15")
    # サイト：……ホントにアキナ？  [voice 8120]
    voice "ch12_s_127"
    s "…Really Akina?{#ch12_s_127}"

    # サイト：まさか、春奈なんじゃ？  [voice 8121]
    voice "ch12_s_128"
    s "Don't tell me it's Haruna…?{#ch12_s_128}"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay5     hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay7     image=+957, level=160, dir=1A]
    # ハルナ：……。  [voice 1583]
    $ show_sprites(("ha 1 sad",))
    voice "ch12_ha_023"
    ha "…{#ch12_ha_023}"

    # [SPRITE   lay7     image=+955, level=160, dir=1A]
    # ハルナ：……はっ、アキナったら！
    $ show_sprites(("ha 1 angry",))
    voice "ch12_ha_024"
    ha "…Oh, Akina! How could you go behind my back like that?!{#ch12_ha_024}"

    # [SPRITE   lay7     x=-96, y=0]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：……え、ええっと？  [voice 8122]
    $ show_sprites(("ha 1 angry", "s 3 sad"))
    voice "ch12_s_129"
    s "…E-Er…?{#ch12_s_129}"

    # [SPRITE   lay7     image=+986, level=160, dir=2A]
    # ハルナ：ご、ごめんなさい、平賀くん。
    $ show_sprites(("ha 4 happy", "s 3 sad"))
    voice "ch12_ha_025"
    ha "S-Sorry, Hiraga-kun. Akina said something stupid!{#ch12_ha_025}"

    # [SPRITE   lay7     image=+992, level=160, dir=2A]
    # ハルナ：ア、アキナも平賀くんのことが好きなの。
    $ show_sprites(("ha 4 shy", "s 3 sad"))
    voice "ch12_ha_026"
    ha "A-Akina likes you too, Hiraga-kun. That's why she said all that…{#ch12_ha_026}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：そ、そうなのか……。  [voice 8123]
    $ show_sprites(("ha 4 shy", "s 1 sad"))
    voice "ch12_s_130"
    s "I-Is that so…{#ch12_s_130}"

    # [SPRITE   lay7     image=+953, level=160, dir=1A]
    # ハルナ：そ、そうなの。
    $ show_sprites(("ha 1 happy", "s 1 sad"))
    voice "ch12_ha_027"
    ha "Y-Yes. Ahahaha…{#ch12_ha_027}"

    # → next scene 543
    jump ch12_3_scene_543

label ch12_3_scene_542:

    # [BGM      bgm      play=+16]

    # [EVENT_CG event    image=+128, level=80]
    $ dissolve_fx("s_ha_lie_3", type="cg", new_music="t15")
    # サイト：……ホントは誰なの？  [voice 8124]
    voice "ch12_s_131"
    s "…Who are you really?{#ch12_s_131}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay21    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay7     image=+957, level=160, dir=1A]
    # ハルナ：うっ、ええと……あうあう。
    $ show_sprites(("ha 1 sad",))
    voice "ch12_ha_028"
    ha "Uh, well… um… Your turn!{#ch12_ha_028}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：え、ええと……。  [voice 19]
    $ show_sprites(("ak 1 sad",))
    voice "ch12_ak_074"
    ak "E-Er…{#ch12_ak_074}"

    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # アキナ：……じ、実は３人目の「冬奈」だったりして？  [voice 20]
    $ show_sprites(("ak 1 happy",))
    voice "ch12_ak_075"
    ak "…M-Maybe it was a third personality called Fuyuna?{#ch12_ak_075}"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay7     image=+986, level=160, dir=2A]
    # ハルナ：そうそう、それよ！  [voice 1589]
    $ show_sprites(("ha 4 happy",))
    voice "ch12_ha_029"
    ha "That's it, that's it!{#ch12_ha_029}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：い、いいかげんにしろーーっ！  [voice 8125]
    $ show_sprites(("s 1 angry",))
    voice "ch12_s_132"
    s "C-Come on, enough alreadyyy!{#ch12_s_132}"

    # → next scene 543
    jump ch12_3_scene_543

label ch12_3_scene_543:

    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # [BGM      bgm      play=+16]

    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square", new_music="t15")
    # [SPRITE   lay21    hide]
    # [SPRITE   lay7     x=304, y=416]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：まったく、もう！  [voice 8126]
    $ show_sprites(("s 1 sad",))
    voice "ch12_s_133"
    s "Oh, for crying out loud!{#ch12_s_133}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：ちょっとあなた達！
    $ show_sprites(("l 3",))
    voice "ch12_l_077"
    l "Hey, you lot! I'm right here, and all I hear is talk of marriage proposals and whatnot…{#ch12_l_077}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：言っておくけど、そういうのはバカ犬の
    $ show_sprites(("l 1 angry",))
    voice "ch12_l_078"
    l "Let me tell you, I won't allow that—I'm the stupid dog's mistress!{#ch12_l_078}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay7     image=+956, level=140, dir=1A]
    # ハルナ：な、なによ～～！  [voice 1590]
    $ show_sprites(("ha 1 angry",))
    voice "ch12_ha_030"
    ha "W-What!?{#ch12_ha_030}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay21    image=+1022, level=140, dir=1A]
    # アキナ：な、なによ～～！  [voice 21]
    $ show_sprites(("ak 1 angry",))
    voice "ch12_ak_076"
    ak "W-What!?{#ch12_ak_076}"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay8     image=+777, level=160, dir=1B]
    # アンリエッタ：あらあら、女の戦いははじまったばかり
    $ show_sprites(("h 2 happy",))
    voice "ch12_h_015"
    h "My, my. It seems the battle for his heart has only just begun.{#ch12_h_015}"

    # [SPRITE   lay8     hide]
    # [SPRITE   lay5     image=+430, level=140, dir=2A]
    # サイト：勘弁してくださいよ～～。  [voice 8127]
    $ show_sprites(("s 3 sad",))
    voice "ch12_s_134"
    s "Spare me…{#ch12_s_134}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # ==== КОНЕЦ ЧАСТИ 3 ====
    jump ch12_4
    return

