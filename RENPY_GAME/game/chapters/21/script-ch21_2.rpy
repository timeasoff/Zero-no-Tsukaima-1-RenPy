# Глава 21, часть 2 (сцены 780–789): любовное смятение, кулинарный бой.
# Источник: ps2_source/chapters/chapter_22_サイトのメイド.txt (SCENE 780-789).

label ch21_2:
    jump ch21_2_scene_780

label ch21_2_scene_780:

    # [SPRITE   lay1     image=+343, level=160, dir=2A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # [BGM      bgm      play=+32]

    # [BG       stage    image=+94, level=200]
    $ fade_fx("room_empty", new_music="t31")
    # [SPRITE   lay5     x=464, y=416]
    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：と、とにかく！
    $ show_sprites(("l 3 angry",))
    voice "ch21_l_034"
    l "F-Forget about that! Never mind my laundry! It's about why Siesta was acting strange!{#ch21_l_034}"

    # [SPRITE   lay1     x=-96, y=0]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：なんかこう、気が付くとボーッとしてるん
    $ show_sprites(("l 3 angry", "s 1 sad"))
    voice "ch21_s_056"
    s "Every time I look at her, she's staring off into space.{#ch21_s_056}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：ひょっとして、俺達にも相談できないような
    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch21_s_057"
    s "Maybe something's troubling her that she can't even talk to us about?{#ch21_s_057}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：だとしたらきっと、もうアレしかないわね。  [voice 3384]
    $ show_sprites(("k 1", "s 3 sad"))
    voice "ch21_k_007"
    k "If so, there's only one thing left, I'm sure.{#ch21_k_007}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：アレ？  [voice 12045]
    $ show_sprites(("k 1", "s 1"))
    voice "ch21_s_058"
    s "One thing?{#ch21_s_058}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay6     image=+717, level=160, dir=2A]
    # キュルケ：恋よ。  [voice 3385]
    $ show_sprites(("k 4 shy", "s 1"))
    voice "ch21_k_008"
    k "Love.{#ch21_k_008}"

    # [BGM      bgm      play=+30]
    $ play_bgm("t29", fadein=1.0)
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：恋ーっ！？  [voice 12046]
    $ show_sprites(("k 4 shy", "s 1 angry"))
    voice "ch21_s_059"
    s "Lo-ove!?{#ch21_s_059}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay4     image=+566, level=160, dir=2A]
    # ギーシュ：そうか、なるほどね。
    $ show_sprites(("k 4 shy", "g 2"))
    voice "ch21_g_007"
    g "Ah, of course. Love does blind people, after all…{#ch21_g_007}"

    # [SPRITE   lay4     level=152]
    # [SPRITE   lay6     image=+709, level=150, dir=2A]
    # キュルケ：そこの所どうなのよ、サイト？
    $ show_sprites(("k 4", "g 2"))
    voice "ch21_k_009"
    k "So what about it, Saito? Spit it out.{#ch21_k_009}"

    # [SPRITE   lay4     hide]
    # [SPRITE   lay5     image=+394, level=157, dir=1A]
    # サイト：ちょっと待てよ。
    $ show_sprites(("k 4", "s 1 angry"))
    voice "ch21_s_060"
    s "Wait a minute. How did I get dragged into this?!{#ch21_s_060}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     image=+306, level=156, dir=1A]
    # ルイズ：シエスタの恋って言ったらあんたが
    $ show_sprites(("l 1 angry", "s 1 angry"))
    voice "ch21_l_035"
    l "If Siesta's in love, it's obviously with you!{#ch21_l_035}"

    # [SPRITE   lay1     image=+339, level=156, dir=2A]
    # ルイズ：あんたが女の子に対して思わせぶりな
    $ show_sprites(("l 3 angry", "s 1 angry"))
    voice "ch21_l_036"
    l "It's your own fault for leading girls on all the time!{#ch21_l_036}"

    # [SPRITE   lay1     image=+306, level=156, dir=1A]
    # ルイズ：そもそも、わたしの使い魔のくせに、
    $ show_sprites(("l 1 angry", "s 1 angry"))
    voice "ch21_l_037"
    l "And you're my familiar! You've got no business chasing other girls!{#ch21_l_037}"

    # [SPRITE   lay5     image=+396, level=157, dir=1A]
    # サイト：落ち着けぇ！！
    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch21_s_061"
    s "Calm down!! Whoa, what are you about to do, Louise!?{#ch21_s_061}"

    # ルイズ：その根性、たたき直してやるんだから！！  [voice 6577]
    voice "ch21_l_038"
    l "I'll knock some sense into you!{#ch21_l_038}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    play sound sfx_0062
    # [BG       stage    vibrate=14]
    # [EVENT_CG event    vibrate=14]
    # [SPRITE   lay3     vibrate=14]
    # [SPRITE   lay2     vibrate=14]
    # [SPRITE   lay5     vibrate=14]
    # [LAYER    lay0     vibrate=14]
    # [SPRITE   lay4     vibrate=14]
    # [SPRITE   lay1     vibrate=14]
    # [SPRITE   lay7     vibrate=14]
    # [SPRITE   lay6     vibrate=14]
    # [VIBRATE vibrate(2)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    hide, reset]
    # [SPRITE   lay3     hide, reset]
    # [SPRITE   lay2     hide, reset]
    # [SPRITE   lay5     hide, reset]
    # [LAYER    lay0     hide, reset]
    # [SPRITE   lay4     hide, reset]
    # [SPRITE   lay1     hide, reset]
    # [SPRITE   lay7     hide, reset]
    # [SPRITE   lay6     hide, reset]
    play sound sfx_0061
    # [BG       stage    vibrate=14]
    # [EVENT_CG event    vibrate=14]
    # [SPRITE   lay3     vibrate=14]
    # [SPRITE   lay2     vibrate=14]
    # [SPRITE   lay5     vibrate=14]
    # [LAYER    lay0     vibrate=14]
    # [SPRITE   lay4     vibrate=14]
    # [SPRITE   lay1     vibrate=14]
    # [SPRITE   lay7     vibrate=14]
    # [SPRITE   lay6     vibrate=14]
    # [VIBRATE vibrate(2)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    hide, reset]
    # [SPRITE   lay3     hide, reset]
    # [SPRITE   lay2     hide, reset]
    # [SPRITE   lay5     hide, reset]
    # [LAYER    lay0     hide, reset]
    # [SPRITE   lay4     hide, reset]
    # [SPRITE   lay1     hide, reset]
    # [SPRITE   lay7     hide, reset]
    # [SPRITE   lay6     hide, reset]
    # サイト：ぎゃああああああああああっ！！！  [voice 12049]
    $ show_sprites(None)
    voice "ch21_s_062"
    s "Gyaaaaaaaaaaaaaa!!{#ch21_s_062}"

    # [LAYER    lay0     image=+588, level=154, dir=1A]
    # タバサ：一時中断。  [voice 15629]
    $ show_sprites(("t 1",))
    voice "ch21_t_004"
    t "Meeting adjourned.{#ch21_t_004}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # → next scene 781
    jump ch21_2_scene_781

label ch21_2_scene_781:

    # [BG       stage    image=+94, level=200]
    $ fade_fx("room_empty", new_music="t18")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+19]

    # [SPRITE   lay3     image=+852, level=160, dir=1A]
    # モンモランシー：そういえば、演劇のお手伝いをしていた時から、
    $ show_sprites(("m 1",))
    voice "ch21_m_008"
    m "Now that I think about it, Siesta seemed a bit distracted even while we were helping with the play.{#ch21_m_008}"

    # [SPRITE   lay3     x=224, y=0]
    # [SPRITE   lay7     image=+984, level=160, dir=2A]
    # ハルナ：それで分かりました。
    $ show_sprites(("ha 4", "m 1"))
    voice "ch21_ha_003"
    ha "That explains it. Siesta was cast as Hiraga-kun's lover in the play, wasn't she?{#ch21_ha_003}"

    # ハルナ：つまり、シエスタさんは演劇を通じて、
    voice "ch21_ha_004"
    ha "So even though Siesta was only playing a part, could telling Hiraga-kun she loved him have made her fall for him for real?{#ch21_ha_004}"

    # [SPRITE   lay3     hide]
    # [SPRITE   lay7     hide]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：ちょっ……ちょっと待ってくれよ。
    $ show_sprites(("s 3 sad",))
    voice "ch21_s_063"
    s "W-Wait a second. Is there any proof Siesta actually has feelings for me?{#ch21_s_063}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：それに、告白って言ってもあくまで
    $ show_sprites(("s 1",))
    voice "ch21_s_064"
    s "Besides, that confession was part of the play! You're jumping to conclusions, Haruna.{#ch21_s_064}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：じー。  [voice 6578]
    $ show_sprites(("l 1", "s 1"))
    voice "ch21_l_039"
    l "{i}(Stares.){/i}{#ch21_l_039}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：え？  [voice 12052]
    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch21_s_065"
    s "Eh?{#ch21_s_065}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay7     image=+957, level=160, dir=1A]
    # ハルナ：じー。  [voice 2389]
    $ show_sprites(("ha 1 sad", "s 1 sad"))
    voice "ch21_ha_005"
    ha "{i}(Stares.){/i}{#ch21_ha_005}"

    # サイト：え？  [voice 12053]
    voice "ch21_s_066"
    s "Eh?{#ch21_s_066}"

    # [SPRITE   lay7     hide]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # タバサ：じー。  [voice 15630]
    $ show_sprites(("t 1 sad", "s 1 sad"))
    voice "ch21_t_005"
    t "{i}(Stares.){/i}{#ch21_t_005}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：え？  [voice 12054]
    $ show_sprites(("t 1 sad", "s 3 sad"))
    voice "ch21_s_067"
    s "Eh?{#ch21_s_067}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+680, level=160, dir=1A]
    # キュルケ：シエスタだって恋する権利はあるわ。
    $ show_sprites(("k 1 angry",))
    voice "ch21_k_010"
    k "Siesta has the right to love someone, too. But she's got some nerve setting her sights on my darling!{#ch21_k_010}"

    # [SPRITE   lay6     x=224, y=0]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：誰があんたの恋人ですって？
    $ show_sprites(("l 1 angry", "k 1 angry"))
    voice "ch21_l_040"
    l "Who says he's your sweetheart? My familiar can do as he pleases, but I'll die before I hand him over to you!{#ch21_l_040}"

    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：あらぁ？
    $ show_sprites(("l 1 angry", "k 4 happy"))
    voice "ch21_k_011"
    k "Oh? Could it be, Louise, that you're in love with your familiar?{#ch21_k_011}"

    # [SPRITE   lay1     image=+343, level=160, dir=2A]
    # ルイズ：なっ！？
    $ show_sprites(("l 3 shy", "k 4 happy"))
    voice "ch21_l_041"
    l "Wha—?! Wh-What's gotten into you, Kirche?! Why would I ever fall for a commoner like Saito?!{#ch21_l_041}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：なら、別にあたしがもらってもいいじゃない。  [voice 3389]
    $ show_sprites(("l 3 shy", "k 1"))
    voice "ch21_k_012"
    k "Then you won't mind if I take him, will you?{#ch21_k_012}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：うー。  [voice 6581]
    $ show_sprites(("l 1 sad", "k 1"))
    voice "ch21_l_042"
    l "Ugh.{#ch21_l_042}"

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：ちょうどいいわ。
    $ show_sprites(("l 1 sad", "k 1 happy"))
    voice "ch21_k_013"
    k "Perfect timing. Why don't we settle once and for all which of us deserves my darling?{#ch21_k_013}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：望むところよ、キュルケ。
    $ show_sprites(("l 3 angry", "k 1 happy"))
    voice "ch21_l_043"
    l "You're on, Kirche! On the honor of House La Vallière, I'll never let you have Saito!{#ch21_l_043}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：おまえら、何を勝手に血走ってるんだよ？
    $ show_sprites(("s 1 sad",))
    voice "ch21_s_068"
    s "Why are you two getting so worked up? Just look at yourselves in the mirror right now!{#ch21_s_068}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay7     image=+953, level=160, dir=1A]
    # ハルナ：平賀くん、大丈夫。
    $ show_sprites(("ha 1 happy", "s 1 sad"))
    voice "ch21_ha_006"
    ha "It's all right, Hiraga-kun. Siesta can't use magic, either. I can try a little, too, can't I?{#ch21_ha_006}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：いや、春奈。
    $ show_sprites(("ha 1 happy", "s 3 sad"))
    voice "ch21_s_069"
    s "No, Haruna. Not you too.{#ch21_s_069}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # キュルケ：うふふっ、もちろんタバサも参加よね？  [voice 3391]
    $ show_sprites(("k 1", "t 1"))
    voice "ch21_k_014"
    k "Heh heh, of course Tabitha's joining, too, right?{#ch21_k_014}"

    # タバサ：付き合う。  [voice 15631]
    voice "ch21_t_006"
    t "I'll join.{#ch21_t_006}"

    # [SPRITE   lay6     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # サイト：だーかーらー、違うんだってばっ！
    $ show_sprites(("s 3 angry",))
    voice "ch21_s_070"
    s "I keep telling you—it's not like that! Won't any of you listen to me!? Hey, are you even listening~!?{#ch21_s_070}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay4     image=+555, level=160, dir=1A]
    # [SPRITE   lay3     image=+891, level=160, dir=2A]
    # モンモランシー：はぁ……。
    $ show_sprites(("g 1", "m 4 sad"))
    voice "ch21_m_009"
    m "Haa… Well, do your best, then.{#ch21_m_009}"

    # [SPRITE   lay4     image=+563, level=160, dir=1A]
    # ギーシュ：まったくさ、モンモランシー。
    $ show_sprites(("g 1 shy", "m 4 sad"))
    voice "ch21_g_008"
    g "Really, Montmorency. Let's talk about love ourselves, shall we?{#ch21_g_008}"

    # [SPRITE   lay3     image=+856, level=160, dir=1A]
    # モンモランシー：結構よ！  [voice 4107]
    $ show_sprites(("g 1 shy", "m 1 angry"))
    voice "ch21_m_010"
    m "Not interested!{#ch21_m_010}"

    # [SPRITE   lay4     image=+561, level=160, dir=1A]
    # ギーシュ：そんな……。  [voice 1526]
    $ show_sprites(("g 1 sad", "m 1 angry"))
    voice "ch21_g_009"
    g "You're kidding…{#ch21_g_009}"

    # [SPRITE   lay3     hide]
    # [SPRITE   lay4     hide]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：それじゃあ、話がまとまったところで、
    $ show_sprites(("k 1",))
    voice "ch21_k_015"
    k "Well, now that that's settled, let's go declare war on Siesta, shall we? Desertion before the enemy is punishable by death!{#ch21_k_015}"

    # [SPRITE   lay6     x=224, y=0]
    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：望むところよ、絶対に後悔させてあげるから。  [voice 6583]
    $ show_sprites(("l 3", "k 1"))
    voice "ch21_l_044"
    l "Bring it on. I'll make you regret this!{#ch21_l_044}"

    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：その言葉、忘れないことね。
    $ show_sprites(("l 3", "k 4 happy"))
    voice "ch21_k_016"
    k "You'd better remember those words. Hehe, now it's getting fun.{#ch21_k_016}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：うおおおおっ。
    $ show_sprites(("s 1 sad",))
    voice "ch21_s_071"
    s "Whoaaa! Someone, listen to me~!!{#ch21_s_071}"

    menu:
        "What are you planning, Kirche?{#ch21_2_c_781_1}":
            jump ch21_2_scene_782
        "Calm down, Louise{#ch21_2_c_781_2}":
            jump ch21_2_scene_783
        "Help me, Tabitha{#ch21_2_c_781_3}":
            jump ch21_2_scene_784

label ch21_2_scene_782:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+94, level=200]
    $ fade_fx("room_empty", new_music="t18")
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # サイト：いったい何をするつもりなんだよ、キュルケ？  [voice 12059]
    $ show_sprites(("k 1", "s 1 sad"))
    voice "ch21_s_072"
    s "Just what do you intend to do, Kirche?{#ch21_s_072}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：ルイズのメイドとして働くようになってから、
    $ show_sprites(("k 1", "s 3 sad"))
    voice "ch21_s_073"
    s "Ever since she started working as Louise's maid, she's finally been doing better. Leave Siesta alone.{#ch21_s_073}"
    $ tndl(30)

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：そうねぇ……ダーリンが、
    $ show_sprites(("k 4", "s 3 sad"))
    voice "ch21_k_017"
    k "Hmm… I might consider it if you agree to move in with me for good, darling.{#ch21_k_017}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：そ、そんなぁ！！
    $ show_sprites(("k 4", "s 1 sad"))
    voice "ch21_s_074"
    s "T-That's…! If we did that…{#ch21_s_074}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：あら、安心なさい。
    $ show_sprites(("l 3", "s 1 sad"))
    voice "ch21_l_045"
    l "Oh, don't worry. I'll save you a spot in the vacant lot behind the academy for your eternal rest.{#ch21_l_045}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # → next scene 785
    jump ch21_2_scene_785

label ch21_2_scene_783:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+94, level=200]
    $ fade_fx("room_empty", new_music="t18")
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：ちょっと落ち着いてくれよ、ルイズ。
    $ show_sprites(("l 1", "s 3 sad"))
    voice "ch21_s_075"
    s "Just calm down a little, Louise. Siesta is serving you and trying to start over, isn't she?{#ch21_s_075}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：シエスタのことなんていいのよ！  [voice 6585]
    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch21_l_046"
    l "I don't care about Siesta!{#ch21_l_046}"
    $ tndl(-30)

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：え。  [voice 12063]
    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch21_s_076"
    s "Eh.{#ch21_s_076}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：ツェルプストー家からふっかけてきたのよ？
    $ show_sprites(("l 3 angry", "s 1 sad"))
    voice "ch21_l_047"
    l "House Zerbst challenged me! I have to win!{#ch21_l_047}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：そんなぁ、別に気にすることはないじゃないか。  [voice 12064]
    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch21_s_077"
    s "Come on, it's not like you have to take it that seriously…{#ch21_s_077}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # → next scene 785
    jump ch21_2_scene_785

label ch21_2_scene_784:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+94, level=200]
    $ fade_fx("room_empty", new_music="t18")
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：お願いだ、タバサっ！
    $ show_sprites(("t 1", "s 3 sad"))
    voice "ch21_s_078"
    s "Please, Tabitha! Help me talk some sense into them!{#ch21_s_078}"

    # [LAYER    lay0     image=+621, level=160, dir=2A]
    # タバサ：意気地無し。  [voice 15632]
    $ show_sprites(("t 4", "s 3 sad"))
    voice "ch21_t_007"
    t "Coward.{#ch21_t_007}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：ううっ、そんなぁ……。  [voice 12066]
    $ show_sprites(("t 4", "s 1 sad"))
    voice "ch21_s_079"
    s "Oof… That's cold…{#ch21_s_079}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay5     hide]
    # → next scene 785
    jump ch21_2_scene_785

label ch21_2_scene_785:

    # [BGM      bgm      play=+19]

    # [BG       stage    image=+94, level=200]
    $ fade_fx("room_empty", new_music="t18")
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：（こいつはきっとしばらくの間、
    $ show_sprites(("s 3 sad",))
    th "Looks like this is going to get really ugly over Siesta for a while.{#ch21_s_080}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 786
    jump ch21_2_scene_786

label ch21_2_scene_786:

    # [BG       stage    image=+14, level=200]
    $ fade_fx("hallway", new_music="t29")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+30]

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：シエスタっ。
    $ show_sprites(("l 1",))
    voice "ch21_l_048"
    l "Siesta. I'm back.{#ch21_l_048}"

    play sound sfx_0057
    $ ps2_wait_se0()
    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay2     image=+491, level=160, dir=1A]
    # シエスタ：あっ、おかえりなさい。  [voice 14848]
    $ show_sprites(("si 1 happy",))
    voice "ch21_si_037"
    si "Ah, welcome back.{#ch21_si_037}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：あれ……。
    $ show_sprites(("si 1",))
    voice "ch21_si_038"
    si "Eh…? Are you all here, too? What happened?{#ch21_si_038}"

    # [SPRITE   lay2     x=-96, y=0]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：あなたに用があるの。  [voice 3395]
    $ show_sprites(("si 1", "k 1"))
    voice "ch21_k_018"
    k "We have business with you.{#ch21_k_018}"

    # シエスタ：はい、何のご用でしょうか？  [voice 14850]
    voice "ch21_si_039"
    si "Yes? What business would that be?{#ch21_si_039}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：ふふっ、シエスタ？
    $ show_sprites(("si 1", "k 4"))
    voice "ch21_k_019"
    k "Hehe, Siesta, we challenge you to a fair fight! The prize is Saito!{#ch21_k_019}"

    # [SPRITE   lay2     image=+526, level=160, dir=2A]
    # シエスタ：はいっ！？
    $ show_sprites(("si 4 angry", "k 4"))
    voice "ch21_si_040"
    si "Y-Yes!? Um, what do you mean by that?{#ch21_si_040}"

    # [SPRITE   lay2     image=+528, level=160, dir=2A]
    # シエスタ：わたくし、何か失礼なことでも……？
    $ show_sprites(("si 4 sad", "k 4"))
    voice "ch21_si_041"
    si "Have I done something rude…? I-I'm just a village girl… I can't fight all of you…{#ch21_si_041}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay7     image=+951, level=160, dir=1A]
    # ハルナ：大丈夫ですよ、シエスタさん。
    $ show_sprites(("si 4 sad", "ha 1"))
    voice "ch21_ha_007"
    ha "It's fine, Siesta. It's a fight between girls, after all.{#ch21_ha_007}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：女の子の戦い……。  [voice 14853]
    $ show_sprites(("si 1", "ha 1"))
    voice "ch21_si_042"
    si "A fight between girls…{#ch21_si_042}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：どういうわけか、ここにいるみんなが、
    $ show_sprites(("si 1", "s 3 sad"))
    voice "ch21_s_081"
    s "Somehow they all got it into their heads to challenge you to a contest, with me as the prize…{#ch21_s_081}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：俺は止めたんだけど……。  [voice 12068]
    $ show_sprites(("si 1", "s 1 sad"))
    voice "ch21_s_082"
    s "I tried to stop them, but…{#ch21_s_082}"

    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # シエスタ：そ、そうなんですか……。  [voice 14854]
    $ show_sprites(("si 1 sad", "s 1 sad"))
    voice "ch21_si_043"
    si "I-I see…{#ch21_si_043}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay2     image=+493, level=160, dir=1A]
    # [BGM      bgm      play=+25]
    pause(1.0)
    $ play_bgm("t24", fadein=1.0, restart=True)
    # シエスタ：分かりました。
    $ show_sprites(("si 1 angry", "s 1 sad"))
    voice "ch21_si_044"
    si "Very well. If Saito-san is the prize, I accept your challenge.{#ch21_si_044}"

    # [SPRITE   lay2     image=+524, level=160, dir=2A]
    # シエスタ：これに勝てば、堂々とサイトさんと
    $ show_sprites(("si 4 happy", "s 1 sad"))
    voice "ch21_si_045"
    si "So if I win, I can cuddle up to Saito-san in front of everyone, right?!{#ch21_si_045}"

    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：どうして、そうなるのさ！  [voice 12069]
    $ show_sprites(("si 4 happy", "s 1 angry"))
    voice "ch21_s_083"
    s "How did you get that idea?!{#ch21_s_083}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：それで、肝心の勝負の内容は、何にするの？  [voice 6588]
    $ show_sprites(("l 3", "s 1 angry"))
    voice "ch21_l_049"
    l "So, the big question. What are we competing at?{#ch21_l_049}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：いや、おまえら淡々と事を進めるなよ。  [voice 12070]
    $ show_sprites(("l 3", "s 3 sad"))
    voice "ch21_s_084"
    s "Hey, don't just carry on like this is perfectly normal!{#ch21_s_084}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：うーんと、そうねぇ。
    $ show_sprites(("k 1",))
    voice "ch21_k_020"
    k "Hmm, let me think… Something Siesta could do even without magic…{#ch21_k_020}"

    # [SPRITE   lay6     x=224, y=0]
    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # シエスタ：わたしにできることなんて、
    $ show_sprites(("si 1 sad", "k 1"))
    voice "ch21_si_046"
    si "All I can do is maid work. Cooking and such…{#ch21_si_046}"

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：あら、それいいじゃない？  [voice 3398]
    $ show_sprites(("si 1 sad", "k 1 happy"))
    voice "ch21_k_021"
    k "Oh, that's perfect, isn't it?{#ch21_k_021}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：え？  [voice 14858]
    $ show_sprites(("si 1", "k 1 happy"))
    voice "ch21_si_047"
    si "Eh?{#ch21_si_047}"

    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：決めたわ、勝負は自慢の料理対決よっ！  [voice 3399]
    $ show_sprites(("si 1", "k 4 happy"))
    voice "ch21_k_022"
    k "I've got it! A cook-off! Everyone makes her signature dish!{#ch21_k_022}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # [SPRITE   lay7     image=+986, level=160, dir=2A]
    # ルイズ：なんですってぇ？  [voice 6589]
    $ show_sprites(("l 1 angry", "ha 4 happy"))
    voice "ch21_l_050"
    l "What was that!?{#ch21_l_050}"

    # ハルナ：それなら私でも何とかできそうです。  [voice 2392]
    voice "ch21_ha_008"
    ha "Then I might be able to manage something, too.{#ch21_ha_008}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay7     hide]
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # サイト：料理対決って……キュルケ、本気かよっ！  [voice 12071]
    $ show_sprites(("k 1", "s 1 angry"))
    voice "ch21_s_085"
    s "A cook-off… Kirche, are you serious?!{#ch21_s_085}"

    # キュルケ：もちろん……あたしに二言はないから。  [voice 3400]
    voice "ch21_k_023"
    k "Of course… I never go back on my word.{#ch21_k_023}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：悪くない。  [voice 15633]
    $ show_sprites(("k 1", "t 1"))
    voice "ch21_t_008"
    t "Not bad.{#ch21_t_008}"

    # [SPRITE   lay6     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：料理対決ねえ……。  [voice 12072]
    $ show_sprites(("s 3 sad",))
    voice "ch21_s_086"
    s "A cook-off, huh…{#ch21_s_086}"

    menu:
        "Do you have anything for an upset stomach here?{#ch21_2_c_786_1}":
            jump ch21_2_scene_787
        "It's Siesta's specialty{#ch21_2_c_786_2}":
            jump ch21_2_scene_788
        "I'd rather judge a swimsuit contest{#ch21_2_c_786_3}":
            jump ch21_2_scene_789

label ch21_2_scene_787:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [BGM      bgm      play=+25]

    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room", new_music="t24")
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：なあ、ルイズ。
    $ show_sprites(("s 1",))
    voice "ch21_s_087"
    s "Say, Louise, do you have anything for an upset stomach in this world?{#ch21_s_087}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：イチョウヤク？
    $ show_sprites(("l 1", "s 1"))
    voice "ch21_l_051"
    l "An upset stomach? What's that? {#ch21_l_051}"

    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：ああ、変なモノ食ったり、食べ過ぎたりして
    $ show_sprites(("l 1", "s 3"))
    voice "ch21_s_088"
    s "You know, medicine for when your stomach hurts because you ate something strange or ate too much.{#ch21_s_088}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：変なモノ？
    $ show_sprites(("l 1 angry", "s 3"))
    voice "ch21_l_052"
    l "Something strange? Are you saying the food I cook is strange!?{#ch21_l_052}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：い、いや、そういう意味じゃなくてっ！  [voice 12075]
    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch21_s_089"
    s "N-No, I didn't mean it that way!{#ch21_s_089}"

    # → next scene 790
    jump ch21_3

label ch21_2_scene_788:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [BGM      bgm      play=+25]

    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room", new_music="t24")
    # [SPRITE   lay5     image=+392, level=160, dir=1A]
    # サイト：料理対決なら、シエスタの得意分野だな！  [voice 12076]
    $ show_sprites(("s 1 happy",))
    voice "ch21_s_090"
    s "A cook-off? That's right up Siesta's alley!{#ch21_s_090}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay2     image=+491, level=160, dir=1A]
    # シエスタ：はいっ！
    $ show_sprites(("si 1 happy", "s 1 happy"))
    voice "ch21_si_048"
    si "Yes! I help prepare everyone's meals every day, so I'm fairly confident I can cook!{#ch21_si_048}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：ふふっ、それでこそ張り合いがあるってものよ。
    $ show_sprites(("si 1 happy", "k 4 happy"))
    voice "ch21_k_024"
    k "Heh heh, that's what makes it worth it. I'll show you what I can do, so be ready!{#ch21_k_024}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：わ、わたしだってタダじゃ済ませないんだから！  [voice 6592]
    $ show_sprites(("l 1 angry", "k 4 happy"))
    voice "ch21_l_053"
    l "I-I'm not going down without a fight either!{#ch21_l_053}"
    $ tndl(30)

    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：それって、どういう意味ですか？  [voice 12077]
    $ show_sprites(("s 1 sad",))
    voice "ch21_s_091"
    s "And what does that mean?{#ch21_s_091}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay7     image=+953, level=160, dir=1A]
    # ハルナ：くすっ……。
    $ show_sprites(("ha 1 happy",))
    voice "ch21_ha_009"
    ha "Hehe… Maybe I'll look for a dish that'll surprise Hiraga-kun, too?{#ch21_ha_009}"

    # [SPRITE   lay7     x=224, y=0]
    # [SPRITE   lay2     image=+524, level=160, dir=2A]
    # シエスタ：なんだか、とってもやる気が出てきましたっ！
    $ show_sprites(("si 4 happy", "ha 1 happy"))
    voice "ch21_si_049"
    si "Now I can't wait to get started! You're in for a treat, Saito-san!{#ch21_si_049}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay5     image=+392, level=160, dir=1A]
    # サイト：ああ、頑張れよシエスタっ！！  [voice 12078]
    $ show_sprites(("si 4 happy", "s 1 happy"))
    voice "ch21_s_092"
    s "Ah, do your best, Siesta!!{#ch21_s_092}"

    # [SPRITE   lay2     image=+491, level=160, dir=1A]
    # シエスタ：くすっ……はいっ！  [voice 14861]
    $ show_sprites(("si 1 happy", "s 1 happy"))
    voice "ch21_si_050"
    si "Hehe… Yes!{#ch21_si_050}"

    # → next scene 790
    jump ch21_3

label ch21_2_scene_789:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [BGM      bgm      play=+25]

    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room", new_music="t24")
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：却下だ！
    $ show_sprites(("s 1 angry",))
    voice "ch21_s_093"
    s "Overruled! I choose the swimsuit contest! I'm sure everyone agrees with me!{#ch21_s_093}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：……。  [voice 6593]
    $ show_sprites(("l 1", "s 1 angry"))
    voice "ch21_l_054"
    l "…{#ch21_l_054}"
    $ tndl(-30)

    # [SPRITE   lay1     hide]
    # [SPRITE   lay7     image=+955, level=160, dir=1A]
    # ハルナ：ちょっと、なんで水着が出てくるわけ？  [voice 2394]
    $ show_sprites(("ha 1 angry", "s 1 angry"))
    voice "ch21_ha_010"
    ha "Hey, why did swimsuits come into this?{#ch21_ha_010}"

    # [SPRITE   lay7     hide]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # タバサ：最低。  [voice 15634]
    $ show_sprites(("t 1 sad", "s 1 angry"))
    voice "ch21_t_009"
    t "The worst.{#ch21_t_009}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：すいません、ボクが調子こいてました。
    $ show_sprites(("t 1 sad", "s 1 sad"))
    voice "ch21_s_094"
    s "Sorry, I got carried away. Forgive me.{#ch21_s_094}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：そんなに見たいなら、
    $ show_sprites(("k 1", "s 1 sad"))
    voice "ch21_k_025"
    k "If you want to see that badly, come to my room later.{#ch21_k_025}"

    # [SPRITE   lay6     image=+717, level=160, dir=2A]
    # キュルケ：いろいろ見せてあげるわ。
    $ show_sprites(("k 4 shy", "s 1 sad"))
    voice "ch21_k_026"
    k "I'll show you all sorts of things. Not just swimsuits, either.{#ch21_k_026}"

    # [SPRITE   lay5     image=+425, level=160, dir=2A]
    # サイト：いろいろですか！
    $ show_sprites(("k 4 shy", "s 3 happy"))
    voice "ch21_s_095"
    s "All sorts! What do you mean, all sorts!?{#ch21_s_095}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：サイト……。
    $ show_sprites(("l 3", "s 3 happy"))
    voice "ch21_l_055"
    l "Saito… Which would you prefer, the whip or the collar?{#ch21_l_055}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：いえ、ごめんなさい。
    $ show_sprites(("l 3", "s 1 sad"))
    voice "ch21_s_096"
    s "No, thank you. I'll pass.{#ch21_s_096}"

    # → next scene 790
    jump ch21_3

    # ==== КОНЕЦ ЧАСТИ 2 ====
    jump ch21_3
    return

