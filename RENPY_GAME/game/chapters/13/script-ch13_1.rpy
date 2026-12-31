# Глава 13, часть 1 (сцены 549–563): «炎の予感» — спор, соревнование, ночной план.
# Источник: ps2_source/chapters/chapter_14_炎の予感.txt (SCENE 549-563).

label ch13:
    $ duel_grant(1)
    $ tndl(None)
    # [TITLE] титульная карточка → overlay_screen (K=27)
    $ show_sprites(None)

label ch13_1_scene_549:

    # [TITLE title("炎の予感")]
    # [BG       stage    image=+88, level=200]
    $ fade_fx("sky", type="cg", new_music="t4")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+5]
    # サイト：（演劇が終わってから、かれこれ数日。
    th "Several days have passed since the play ended. Still no trace of the bomber…{#ch13_s_001}"

    # サイト：（調査は続けてるんだけど、
    th "I'm still investigating, but I haven't found a single solid lead. Louise is getting cranky, too…{#ch13_s_002}"

    # サイト：（しかし、いつまでこの状態が
    th "How long is this going to last…?{#ch13_s_003}"

    # [BGM      bgm      stop=1000]

    # [SPRITE   lay5     hide]
    # [BG       stage    image=+2, level=200]
    stop music fadeout 1.0
    call overlay_screen("overlay", "Chapter Thirteen: 'Flame Premonition'{#ch13_title}", isUseBlur=False, text_mode="black", delay=1.2, ps2_title=True) from _call_overlay_screen_27
    # [TRANS trans("crossfade", 2000)]
    # [BG       stage    image=+41, level=200]
    $ fade_fx("room_bed", new_music="t18")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+19]

    play sound sfx_0057
    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：お帰りなさいませ。
    $ show_sprites(("si 1",))
    voice "ch13_si_001"
    si "Welcome back, Miss Vallière. Welcome back, Saito-san.{#ch13_si_001}"

    play sound sfx_0056
    # [SPRITE   lay2     x=224, y=0]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：はぁ……、ダメね。
    $ show_sprites(("l 1", "si 1"))
    voice "ch13_l_001"
    l "Oh, it's no use. Nothing to show for today, either.{#ch13_l_001}"

    # [SPRITE   lay2     image=+491, level=160, dir=1A]
    # シエスタ：お気を落とさないでください。
    $ show_sprites(("l 1", "si 1 happy"))
    voice "ch13_si_002"
    si "Don't be discouraged. I'll make some tea.{#ch13_si_002}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay1     hide]
    play sound sfx_0057
    $ ps2_wait_se0()
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：今、戻ったわ。  [voice 3615]
    $ show_sprites(("k 1",))
    voice "ch13_k_001"
    k "I'm back.{#ch13_k_001}"

    # [SPRITE   lay6     x=224, y=0]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：ただいま。  [voice 15773]
    $ show_sprites(("t 1", "k 1"))
    voice "ch13_t_001"
    t "I'm home.{#ch13_t_001}"

    play sound sfx_0056
    # [LAYER    lay0     hide]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：そっちはどう？  [voice 6968]
    $ show_sprites(("l 1", "k 1"))
    voice "ch13_l_002"
    l "How did it go on your end?{#ch13_l_002}"

    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：全然ダメね。
    $ show_sprites(("l 1", "k 1 sad"))
    voice "ch13_k_002"
    k "Not a thing. Judging by your faces, you didn't have much luck either, did you?{#ch13_k_002}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：ハァ。  [voice 6969]
    $ show_sprites(("l 1 sad", "k 1 sad"))
    voice "ch13_l_003"
    l "Ugh…{#ch13_l_003}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：もうっ、シケた顔しないでよ！
    $ show_sprites(("l 1 sad", "k 4"))
    voice "ch13_k_003"
    k "Oh, cheer up! How are you going to get all fired up when it counts if you keep sulking like that?{#ch13_k_003}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：キュルケが能天気すぎるのよ。  [voice 6970]
    $ show_sprites(("l 3", "k 4"))
    voice "ch13_l_004"
    l "You're just too carefree, Kirche.{#ch13_l_004}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+112, level=80]
    $ dissolve_fx("l_k_fight_3", type="cg", hide=True)
    # [TRANS trans("crossfade", 1000)]
    # キュルケ：むっ、なによ！  [voice 3618]

    voice "ch13_k_004"
    k "Hmph, what's that!?{#ch13_k_004}"

    # ルイズ：こうしてる間にも、爆弾使いの被害が
    voice "ch13_l_005"
    l "For all we know, the bomber could be hurting more people while we sit here.{#ch13_l_005}"

    # キュルケ：だからってイライラしてても
    voice "ch13_k_005"
    k "And what good will getting worked up do? At this rate you'll never catch the bomber!{#ch13_k_005}"

    # [EVENT_CG event    image=+113, level=80]
    $ dissolve_fx("l_k_fight_4", type="cg")
    # ルイズ：な、なんですって！  [voice 6972]
    voice "ch13_l_006"
    l "W-What did you say!?"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+41, level=200]
    $ fade_fx("room_bed")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：お、おいっ！
    $ show_sprites(("s 3 sad",))
    voice "ch13_s_004"
    s "H-Hey! You two!{#ch13_s_004}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # [SPRITE   lay6     image=+680, level=160, dir=1A]
    # ルイズ：なによ！  [voice 6973]
    $ show_sprites(("l 1 angry", "k 1 angry"))
    voice "ch13_l_007"
    l "What!?{#ch13_l_007}"

    # キュルケ：なにかしら、ダーリン？  [voice 3620]
    voice "ch13_k_006"
    k "What is it, darling?{#ch13_k_006}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：な、なんでもないでしゅぅ……。  [voice 12844]
    $ show_sprites(("s 1 sad",))
    voice "ch13_s_005"
    s "N-Nothing at all…{#ch13_s_005}"

    # サイト：（女って、こ、怖い……）
    th "Women are… scary…{#ch13_s_006}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：で、でも。
    $ show_sprites(("s 3 sad",))
    voice "ch13_s_007"
    s "B-But… fighting isn't good…{#ch13_s_007}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：そうね。
    $ show_sprites(("k 1",))
    voice "ch13_k_007"
    k "Right. Then let's do this.{#ch13_k_007}"

    # [SPRITE   lay6     x=224, y=0]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：へっ？  [voice 6974]
    $ show_sprites(("l 1", "k 1"))
    voice "ch13_l_008"
    l "Huh?{#ch13_l_008}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：２組に分かれて、どちらが先に爆弾使いを
    $ show_sprites(("l 1", "k 4"))
    voice "ch13_k_008"
    k "Why don't we split into two teams and see who can catch the bomber first?{#ch13_k_008}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：おいおいキュルケ。  [voice 12846]
    $ show_sprites(("s 3 sad", "k 4"))
    voice "ch13_s_008"
    s "Hey now, Kirche.{#ch13_s_008}"

    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：負けた方は勝った方の命令を聞くこと！
    $ show_sprites(("s 3 sad", "k 4 happy"))
    voice "ch13_k_009"
    k "The losers have to do whatever the winners say! What do you think?{#ch13_k_009}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：姫さまからの依頼なのよ。
    $ show_sprites(("l 3", "k 4 happy"))
    voice "ch13_l_009"
    l "The princess entrusted us with this. We can't turn it into a game!{#ch13_l_009}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：いいじゃない。
    $ show_sprites(("l 3", "k 1"))
    voice "ch13_k_010"
    k "Oh, come on. They say a little competition between teams gets everyone working harder, don't they?{#ch13_k_010}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：そういうこともあるかもしれないけど……。  [voice 6976]
    $ show_sprites(("l 1 sad", "k 1"))
    voice "ch13_l_010"
    l "That may be true, but…{#ch13_l_010}"

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：は～～い！
    $ show_sprites(("l 1 sad", "k 1 happy"))
    voice "ch13_k_011"
    k "All right, it's settled! Darling, you're with me.{#ch13_k_011}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：ちょ、ちょっと待ちなさいよ！
    $ show_sprites(("l 1 angry", "k 1 happy"))
    voice "ch13_l_011"
    l "W-Wait a moment! Why would he be on your team!?{#ch13_l_011}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：あら、ダーリンがいないと、
    $ show_sprites(("l 1 angry", "k 4"))
    voice "ch13_k_012"
    k "Oh, Louise, are you afraid to go without my darling?{#ch13_k_012}"

    # [SPRITE   lay1     image=+343, level=160, dir=2A]
    # ルイズ：そ、そんなことないもん！  [voice 6978]
    $ show_sprites(("l 3 shy", "k 4"))
    voice "ch13_l_012"
    l "T-That's not it at all!{#ch13_l_012}"

    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：じゃあ、決定ね！  [voice 3627]
    $ show_sprites(("l 3 shy", "k 4 happy"))
    voice "ch13_k_013"
    k "Then it's decided!{#ch13_k_013}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：あううう……。  [voice 6979]
    $ show_sprites(("l 1 sad", "k 4 happy"))
    voice "ch13_l_013"
    l "Uuu…{#ch13_l_013}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：じ、じゃあそのかわり！
    $ show_sprites(("l 1 angry", "k 4 happy"))
    voice "ch13_l_014"
    l "Th-Then I get everyone else on my team!{#ch13_l_014}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：ええ、いいわよ。  [voice 3628]
    $ show_sprites(("l 1 angry", "k 1"))
    voice "ch13_k_014"
    k "Sure, fine.{#ch13_k_014}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：わ、分かったわ！
    $ show_sprites(("l 3", "k 1"))
    voice "ch13_l_015"
    l "F-Fine! If I win, you'll have to stand on your hands all through class!{#ch13_l_015}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：そ、それでもいいの？
    $ show_sprites(("l 3 angry", "k 1"))
    voice "ch13_l_016"
    l "Y-You're fine with that? You can still back out now, you know.{#ch13_l_016}"

    # キュルケ：いーわよ。
    voice "ch13_k_015"
    k "Sure. In return, if I win…{#ch13_k_015}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：そうねぇ。
    $ show_sprites(("l 3 angry", "k 4"))
    voice "ch13_k_016"
    k "Let's see… How about being my maid for a day?{#ch13_k_016}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：わ、分かったわよ。
    $ show_sprites(("l 1", "k 4"))
    voice "ch13_l_017"
    l "F-Fine! Don't blame me if you regret it!{#ch13_l_017}"

    # サイト：（なんだか、俺の知らないところで、
    th "Somehow, things are being decided without me…{#ch13_s_009}"

    menu:
        "Object.{#ch13_1_c_549_1}":
            jump ch13_1_scene_550
        "Accept it.":
            jump ch13_1_scene_551
        "Pout a little.{#ch13_1_c_549_3}":
            jump ch13_1_scene_552

label ch13_1_scene_550:

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+41, level=200]
    $ fade_fx("room_bed", new_music="t18")
    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：おいおい、俺の意見は聞かないのかよ。  [voice 12847]
    $ show_sprites(("l 1", "s 3 sad"))
    voice "ch13_s_010"
    s "Hey, don't I get a say in this?{#ch13_s_010}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：サイト……。
    $ show_sprites(("l 3", "s 3 sad"))
    voice "ch13_l_018"
    l "Saito… You be quiet for now.{#ch13_l_018}"
    $ tndl(-30)

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：ふぁい。  [voice 12848]
    $ show_sprites(("l 3", "s 1 sad"))
    voice "ch13_s_011"
    s "Y-yes, ma'am.{#ch13_s_011}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # → next scene 553
    jump ch13_1_scene_553

label ch13_1_scene_551:

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+41, level=200]
    $ fade_fx("room_bed", new_music="t18")
    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：なるほど、確かにキュルケの作戦は
    $ show_sprites(("s 1",))
    voice "ch13_s_012"
    s "I see. Kirche's plan might actually be good.{#ch13_s_012}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay7     image=+968, level=160, dir=1B]
    # ハルナ：平賀くん……。
    $ show_sprites(("ha 2 sad", "s 1"))
    voice "ch13_ha_001"
    ha "Hiraga-kun… Do you really think so?{#ch13_ha_001}"

    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：いや、まぁ……。
    $ show_sprites(("ha 2 sad", "s 3"))
    voice "ch13_s_013"
    s "Well, kind of… Ahahahaha!{#ch13_s_013}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay7     hide]
    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # → next scene 553
    jump ch13_1_scene_553

label ch13_1_scene_552:

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+41, level=200]
    $ fade_fx("room_bed", new_music="t18")
    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：ふん……。
    $ show_sprites(("s 1 sad",))
    voice "ch13_s_014"
    s "Hmph… I'm her familiar, and no one even pays attention to me…{#ch13_s_014}"

    # サイト：（いじいじいじいじ）
    th "Sulk, sulk…{#ch13_s_015}"
    $ tndl(30)

    # [SPRITE   lay5     x=224, y=0]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：（なでなで）  [voice 15774]
    $ show_sprites(("t 1", "s 1 sad"))
    voice "ch13_t_002"
    th "Pat, pat.{#ch13_t_002}"

    # サイト：（じーん）
    th "Touched…{#ch13_s_016}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # → next scene 553
    jump ch13_1_scene_553

label ch13_1_scene_553:

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+41, level=200]
    $ fade_fx("room_bed", new_music="t18")
    # ルイズ：行くわよ、みんな！  [voice 6985]
    $ show_sprites(("l 3",))
    voice "ch13_l_019"
    l "Let's go, everyone!{#ch13_l_019}"

    # [SPRITE   lay1     x=-96, y=0]
    # [SPRITE   lay7     image=+962, level=160, dir=1B]
    # ハルナ：ルイズさん、ど、どこにですか？  [voice 2447]
    $ show_sprites(("l 3", "ha 2"))
    voice "ch13_ha_002"
    ha "Louise-san, w-where are we going?{#ch13_ha_002}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：知らないわよ、そんなの！
    $ show_sprites(("l 1 angry", "ha 2"))
    voice "ch13_l_020"
    l "How should I know! Hurry up!{#ch13_l_020}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay4     image=+561, level=160, dir=1A]
    # ギーシュ：おいおい、ルイズ。
    $ show_sprites(("l 1 angry", "g 1 sad"))
    voice "ch13_g_001"
    g "Hey, Louise. Don't drag us into this.{#ch13_g_001}"

    # ルイズ：つべこべ言わずについてきなさい。
    voice "ch13_l_021"
    l "Quit arguing and follow me! We just have to win, that's all!{#ch13_l_021}"

    # [SPRITE   lay4     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch13_t_003}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：ほら、タバサも来る！  [voice 6988]
    $ show_sprites(("l 3 angry", "t 1"))
    voice "ch13_l_022"
    l "Come on, Tabitha, you too!{#ch13_l_022}"

    # [LAYER    lay0     image=+621, level=160, dir=2A]
    # タバサ：さよなら。  [voice 15775]
    $ show_sprites(("l 3 angry", "t 4"))
    voice "ch13_t_004"
    t "Goodbye.{#ch13_t_004}"

    play sound sfx_0057
    $ ps2_wait_se0()
    # [SPRITE   lay1     hide]
    # [LAYER    lay0     hide]
    play sound sfx_0056
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：……。  [voice 12852]
    $ show_sprites(("s 1 sad",))
    voice "ch13_s_017"
    s "…{#ch13_s_017}"

    # サイト：はぁ。
    voice "ch13_s_018"
    s "Ah… Say, Kirche…{#ch13_s_018}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：なんで俺と一緒に行動するんだ？  [voice 12854]
    $ show_sprites(("s 3 sad",))
    voice "ch13_s_019"
    s "Why are you teaming up with me?{#ch13_s_019}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：まぁ、ケンカをするのも飽きたし、
    $ show_sprites(("k 1", "s 3 sad"))
    voice "ch13_k_017"
    k "Well, I got tired of arguing, and figured it's time to get serious. That's all.{#ch13_k_017}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：本当かよ……。  [voice 12855]
    $ show_sprites(("k 1", "s 1 sad"))
    voice "ch13_s_020"
    s "Really…?{#ch13_s_020}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # → next scene 554
    jump ch13_1_scene_554

label ch13_1_scene_554:

    # [BG       stage    image=+41, level=200]
    $ fade_fx("room_bed", new_music="t30")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+31]

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：（部屋は俺とキュルケだけになってしまった）
    $ show_sprites(("s 1 sad",))
    th "Just Kirche and me in the room now.{#ch13_s_021}"

    # サイト：（キュルケは本を読んでるし……。
    th "Kirche is reading a book… At this rate we'll lose, won't we?{#ch13_s_022}"

    menu:
        "Let's go out right away!{#ch13_1_c_554_1}":
            jump ch13_1_scene_555
        "How about a break?{#ch13_1_c_554_2}":
            jump ch13_1_scene_556
        "Let's talk strategy!{#ch13_1_c_554_3}":
            jump ch13_1_scene_557

label ch13_1_scene_555:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [BGM      bgm      play=+31]

    # [BG       stage    image=+41, level=200]
    $ fade_fx("room_bed", new_music="t30")
    # [SPRITE   lay5     image=+392, level=160, dir=1A]
    # サイト：キュルケ！
    $ show_sprites(("s 1 happy",))
    voice "ch13_s_023"
    s "Kirche! Let's get going too!{#ch13_s_023}"

    # [SPRITE   lay5     hide]
    # [EVENT_CG event    image=+249, level=80]
    $ dissolve_fx("k_lie", type="cg", hide=True)
    # [TRANS trans("crossfade", 1000)]
    # キュルケ：ふぁ……。

    voice "ch13_k_018"
    k "Haa… I'm tired…{#ch13_k_018}"

    # サイト：え？  [voice 12857]
    voice "ch13_s_024"
    s "Eh?{#ch13_s_024}"

    # キュルケ：あたしは少し昼寝をするけど、
    voice "ch13_k_019"
    k "I'm going to take a nap. What about you, darling?{#ch13_k_019}"

    # サイト：ちょっとまて！
    voice "ch13_s_025"
    s "Wait! What about the contest!?{#ch13_s_025}"

    # → next scene 558
    jump ch13_1_scene_558

label ch13_1_scene_556:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [BGM      bgm      play=+31]

    # [BG       stage    image=+41, level=200]
    $ fade_fx("room_bed", new_music="t30")
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：あせっても仕方がないし、
    $ show_sprites(("s 1",))
    voice "ch13_s_026"
    s "No point rushing. Let's take a break.{#ch13_s_026}"

    # [SPRITE   lay5     hide]
    # [EVENT_CG event    image=+249, level=80]
    $ dissolve_fx("k_lie", type="cg", hide=True)
    # [TRANS trans("crossfade", 1000)]
    # キュルケ：あら、考えが一致したわね、ダーリン。  [voice 3634]

    voice "ch13_k_020"
    k "My, we think alike, darling.{#ch13_k_020}"

    # キュルケ：あたしは少し昼寝をするけど……、  [voice 3635]
    voice "ch13_k_021"
    k "I'll take a little nap…{#ch13_k_021}"

    # サイト：おいおい。
    voice "ch13_s_027"
    s "Hey, I-I didn't mean we should take it quite that easy…{#ch13_s_027}"

    # → next scene 558
    jump ch13_1_scene_558

label ch13_1_scene_557:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [BGM      bgm      play=+31]

    # [BG       stage    image=+41, level=200]
    $ fade_fx("room_bed", new_music="t30")
    # [SPRITE   lay5     image=+392, level=160, dir=1A]
    # サイト：作戦会議でもしようぜ。
    $ show_sprites(("s 1 happy",))
    voice "ch13_s_028"
    s "Let's talk strategy. There's no point running around blind.{#ch13_s_028}"

    # [SPRITE   lay5     hide]
    # [EVENT_CG event    image=+249, level=80]
    $ dissolve_fx("k_lie", type="cg", hide=True)
    # [TRANS trans("crossfade", 1000)]
    # キュルケ：あら、ダーリン。

    voice "ch13_k_022"
    k "My, darling. I do have a plan.{#ch13_k_022}"

    # サイト：え？
    voice "ch13_s_029"
    s "Eh? Really?{#ch13_s_029}"

    # キュルケ：まあ、詳しくはあとで説明するわ。
    voice "ch13_k_023"
    k "Well, I'll explain later. For now, I'm taking a little nap.{#ch13_k_023}"

    # サイト：お、おい。
    voice "ch13_s_030"
    s "H-Hey! What do you mean, nap!?{#ch13_s_030}"

    # → next scene 558
    jump ch13_1_scene_558

label ch13_1_scene_558:

    # [BGM      bgm      play=+31]

    # [BG       stage    image=+41, level=200]
    $ fade_fx("room_bed", new_music="t30")
    # [EVENT_CG event    image=+249, level=80]
    $ dissolve_fx("k_lie", type="cg")
    # キュルケ：大丈夫、ダーリン。
    voice "ch13_k_024"
    k "Relax, darling. I've got it all worked out, okay?{#ch13_k_024}"

    # サイト：か、考えって？  [voice 12864]
    voice "ch13_s_031"
    s "W-What plan?{#ch13_s_031}"

    # キュルケ：ないしょ。  [voice 3639]
    voice "ch13_k_025"
    k "Secret.{#ch13_k_025}"

    # サイト：そりゃないだろ？
    voice "ch13_s_032"
    s "You can't do that! If we lose, it's handstands for both of us!{#ch13_s_032}"

    # キュルケ：もう、あせらないの。
    voice "ch13_k_026"
    k "Oh, don't be so impatient. I've heard from plenty of people that the bomber usually shows up at night.{#ch13_k_026}"

    # サイト：でも、俺達が会ったのは昼間だけだぜ。  [voice 12866]
    voice "ch13_s_033"
    s "But we've only ever run into the bomber in broad daylight.{#ch13_s_033}"

    # [SPRITE   lay6     hide]
    # キュルケ：まぁ、そこが疑問といえば、疑問なんだけど、
    voice "ch13_k_027"
    k "Well, that's the puzzling part, but all the sightings in town were at night.{#ch13_k_027}"

    # キュルケ：だったら、同じ歩き回るにしても、
    voice "ch13_k_028"
    k "So if we're going to patrol the streets anyway, wouldn't we stand a better chance of spotting the bomber at night?{#ch13_k_028}"

    # サイト：なるほど。
    voice "ch13_s_034"
    s "Come to think of it, you're right.{#ch13_s_034}"

    # キュルケ：作戦、分かってくれた？  [voice 3643]
    voice "ch13_k_029"
    k "You got the plan?{#ch13_k_029}"

    # サイト：分かったよ。
    voice "ch13_s_035"
    s "Got it. I'd better get some sleep before tonight, too.{#ch13_s_035}"

    # キュルケ：と・こ・ろで？
    voice "ch13_k_030"
    k "By the way, darling… Care to join me for that nap?{#ch13_k_030}"

    # サイト：え、遠慮しておきます。  [voice 12869]
    voice "ch13_s_036"
    s "Eh, I'll pass.{#ch13_s_036}"

    # キュルケ：あら、残念。  [voice 3645]
    voice "ch13_k_031"
    k "Oh, what a pity.{#ch13_k_031}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # → next scene 559
    jump ch13_1_scene_559

label ch13_1_scene_559:

    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(1.0)
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+20]
    $ play_bgm("t19", fadein=1.0)
    # ルイズ：……ト！
    voice "ch13_l_023"
    l "…to! …aito!{#ch13_l_023}"

    # サイト：……ん？  [voice 12870]
    voice "ch13_s_037"
    s "…Hmm?{#ch13_s_037}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：サイト！
    $ show_sprites(("l 1 angry",))
    voice "ch13_l_024"
    l "Saito! Why are you sleeping!?{#ch13_l_024}"

    # [SPRITE   lay1     x=-96, y=0]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：ね、寝てた？  [voice 12871]
    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch13_s_038"
    s "Was I asleep?{#ch13_s_038}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：寝てたわよ。
    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch13_l_025"
    l "You were. Fast asleep.{#ch13_l_025}"

    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # サイト：い、いけね。  [voice 12872]
    $ show_sprites(("l 1", "s 3 angry"))
    voice "ch13_s_039"
    s "Oops.{#ch13_s_039}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：（外はずいぶん暗いな。
    $ show_sprites(("l 1", "s 3 sad"))
    th "It's pretty dark outside. I must have slept quite a while…{#ch13_s_040}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：ただいま。  [voice 15776]
    $ show_sprites(("t 1",))
    voice "ch13_t_005"
    t "I'm back.{#ch13_t_005}"

    # [LAYER    lay0     x=224, y=0]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：おかえり、タバサ。
    $ show_sprites(("k 1", "t 1"))
    voice "ch13_k_032"
    k "Welcome back, Tabitha. How did it go?{#ch13_k_032}"

    # タバサ：時間の無駄。  [voice 15777]
    voice "ch13_t_006"
    t "Waste of time."

    # サイト：（そっかー。
    th "I see. Louise and the others didn't find anything today either…{#ch13_s_041}"

    menu:
        "Comfort everyone.{#ch13_1_c_559_1}":
            jump ch13_1_scene_560
        "Encourage everyone.{#ch13_1_c_559_2}":
            jump ch13_1_scene_561
        "Scold everyone.{#ch13_1_c_559_3}":
            jump ch13_1_scene_562

label ch13_1_scene_560:

    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # [BGM      bgm      play=+20]

    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night", new_music="t19")
    # [SPRITE   lay6     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：お、おつかれさま……。
    $ show_sprites(("s 3 sad",))
    voice "ch13_s_042"
    s "G-Good work, everyone… You must be exhausted.{#ch13_s_042}"
    $ tndl(30)

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：ありがと。
    $ show_sprites(("l 1", "s 3 sad"))
    voice "ch13_l_026"
    l "Thanks. But…{#ch13_l_026}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：とことんまで寝てたサイトに
    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch13_l_027"
    l "I don't want to hear that from someone who slept the whole time.{#ch13_l_027}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：とほほ……。  [voice 12874]
    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch13_s_043"
    s "Woe is me…{#ch13_s_043}"

    # → next scene 563
    jump ch13_1_scene_563

label ch13_1_scene_561:

    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # [BGM      bgm      play=+20]

    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night", new_music="t19")
    # [SPRITE   lay6     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：き、気を落とさずに……。
    $ show_sprites(("s 3 sad",))
    voice "ch13_s_044"
    s "D-Don't lose heart… There's still time!{#ch13_s_044}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：なによ、サイト。
    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch13_l_028"
    l "What's with the high and mighty act, Saito?{#ch13_l_028}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：見てなさい。
    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch13_l_029"
    l "Just watch. I'll win this contest and make you do handstands for a day!{#ch13_l_029}"

    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：な、なんですと！  [voice 12876]
    $ show_sprites(("l 3 angry", "s 1 angry"))
    voice "ch13_s_045"
    s "W-What!?{#ch13_s_045}"

    # → next scene 563
    jump ch13_1_scene_563

label ch13_1_scene_562:

    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # [BGM      bgm      play=+20]

    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night", new_music="t19")
    # [SPRITE   lay6     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：昼からずっと出かけて収穫なしなんて、
    $ show_sprites(("s 1 angry",))
    voice "ch13_s_046"
    s "You've been out since noon and you've got nothing to show for it? Come on!{#ch13_s_046}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：なによ！
    $ show_sprites(("l 1 angry", "s 1 angry"))
    voice "ch13_l_030"
    l "What! You slept the whole time, Saito! Do you even intend to compete!?{#ch13_l_030}"
    $ tndl(-30)

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：あ、あるよ……。
    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch13_s_047"
    s "I-I do… Kirche is…{#ch13_s_047}"

    # → next scene 563
    jump ch13_1_scene_563

default ch13_1_map563_seen = set()

label ch13_1_scene_563:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # [BGM      bgm      play=+20]

    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night", new_music="t19")
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：ほーら、騒がないの。
    $ show_sprites(("k 1",))
    voice "ch13_k_033"
    k "Now, now, no shouting. Darling, it's about time we went out.{#ch13_k_033}"

    # [SPRITE   lay6     x=224, y=0]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：こ、こんな時間から、
    $ show_sprites(("l 1 angry", "k 1"))
    voice "ch13_l_031"
    l "Wh-Where on earth are you going at this hour!?{#ch13_l_031}"

    # [SPRITE   lay6     image=+717, level=160, dir=2A]
    # キュルケ：この美しい星空の下で、男と女が出かける。
    $ show_sprites(("l 1 angry", "k 4 shy"))
    voice "ch13_k_034"
    k "A man and a woman, out together under a beautiful starry sky… What do you think we're going to do?{#ch13_k_034}"

    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # ルイズ：ふ、不潔！  [voice 6998]
    $ show_sprites(("l 1 shy", "k 4 shy"))
    voice "ch13_l_032"
    l "H-How filthy!{#ch13_l_032}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：ま、まてっ、ルイズ！
    $ show_sprites(("l 1 shy", "s 1 angry"))
    voice "ch13_s_048"
    s "W-Wait, Louise! Don't worry—what you're imagining will never happen!{#ch13_s_048}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：信用できないわ！  [voice 6999]
    $ show_sprites(("l 3 angry", "s 1 angry"))
    voice "ch13_l_033"
    l "I don't believe you!{#ch13_l_033}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：もう、馬鹿ね。
    $ show_sprites(("l 3 angry", "k 1"))
    voice "ch13_k_035"
    k "Oh, you silly girl! We're going out to investigate!{#ch13_k_035}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：あたし達は夜の捜査に絞ってみたの。
    $ show_sprites(("l 3 angry", "k 4"))
    voice "ch13_k_036"
    k "We've decided to search only at night. Apparently that's when the bomber's most likely to show up, you see?{#ch13_k_036}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：ふ、ふん。
    $ show_sprites(("l 1", "k 4"))
    voice "ch13_l_034"
    l "Hmf. I don't believe it.{#ch13_l_034}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：まぁ、いいわ。
    $ show_sprites(("l 1", "k 1"))
    voice "ch13_k_037"
    k "Well, fine. The rest of you rest up and get ready for tomorrow.{#ch13_k_037}"

    # [SPRITE   lay1     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：分かった。  [voice 15778]
    $ show_sprites(("t 1", "k 1"))
    voice "ch13_t_007"
    t "Understood.{#ch13_t_007}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：ちょ、ちょっと！
    $ show_sprites(("l 1 angry", "k 1"))
    voice "ch13_l_035"
    l "W-Wait! I'm coming too!{#ch13_l_035}"

    # [SPRITE   lay6     image=+680, level=160, dir=1A]
    # キュルケ：ダメよ。
    $ show_sprites(("l 1 angry", "k 1 angry"))
    voice "ch13_k_038"
    k "No. Louise, you're overdoing it.{#ch13_k_038}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：そんなんじゃ、いざってときに使い物に
    $ show_sprites(("l 1 angry", "k 1"))
    voice "ch13_k_039"
    k "At this rate you'll be useless when it matters. Good children go to bed on time.{#ch13_k_039}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：う～。
    $ show_sprites(("l 1 sad", "k 1"))
    voice "ch13_l_036"
    l "Ugh. Fine.{#ch13_l_036}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：さーて、大人の時間はこれから。
    $ show_sprites(("k 4 happy",))
    voice "ch13_k_040"
    k "Well, the night's just getting started for us grown-ups. Hehe, shall we, darling?{#ch13_k_040}"

    # [SPRITE   lay6     x=-96, y=0]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：は、はい～。  [voice 12880]
    $ show_sprites(("k 4 happy", "s 3 sad"))
    voice "ch13_s_049"
    s "Y-Yes, ma'am.{#ch13_s_049}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：サイトの馬鹿っ！
    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch13_l_037"
    l "Saito, you idiot! Dog! I won't forgive you!{#ch13_l_037}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：（……き、聞こえない。
    $ show_sprites(("l 1 angry", "s 1 sad"))
    th "I… can't hear her. Can't hear her…{#ch13_s_050}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：さあ、ダーリン。
    $ show_sprites(("k 1", "s 1 sad"))
    voice "ch13_k_041"
    k "Now, darling. Where shall we go?{#ch13_k_041}"

    # 【移動】城前/街道/裏通り/表通り → 1469/1470/1475/1480 (extra-сцены не портированы)
    $ ch13_1_map563_seen = set()

label ch13_1_map563:
    if len(ch13_1_map563_seen) >= 4:
        jump ch13_3
    $ show_sprites(None)
    $ sprite_choice([
        {"sprite": "k 1", "text": "In front of the castle", "target": "ch13_2_scene_1469", "jump": True},
        {"sprite": "k 1", "text": "The street{#ch13_1_c_563_2}", "target": "ch13_2_scene_1470", "jump": True},
        {"sprite": "k 1", "text": "The back alley", "target": "ch13_2_scene_1475", "jump": True},
        {"sprite": "k 1", "text": "The main street", "target": "ch13_2_scene_1480", "jump": True},
    ], music="t3", background="images/bg/town_night.webp", visited=ch13_1_map563_seen)

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # ==== КОНЕЦ ЧАСТИ 1 ====
    jump ch13_2
    return

