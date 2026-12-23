# Глава 17, часть 2 (сцены 684–695): просьба королевы, канун побега.
# Источник: ps2_source/chapters/chapter_18_女王の決断.txt (SCENE 684-695).

label ch17_2:
    $ show_sprites(None)

label ch17_2_scene_684:

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # [BGM      bgm      play=+18]
    $ play_bgm("t17", fadein=1.0)
    # [BG       stage    image=+35, level=200]
    $ fade_fx("royal_reception_room")
    # [SPRITE   lay1     x=-96, y=0]
    # [SPRITE   lay8     image=+770, level=160, dir=1A]
    # アンリエッタ：ルイズと使い魔さんには、
    $ show_sprites(("l 3 angry", "h 1 sad"))
    voice "ch17_h_023"
    h "I have a special request for Louise and her familiar. That's why I called you to the castle.{#ch17_h_023}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：姫さま……？  [voice 6290]
    $ show_sprites(("l 1", "h 1 sad"))
    voice "ch17_l_029"
    l "Princess…?{#ch17_l_029}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay8     hide]
    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # → next scene 685
    jump ch17_2_scene_685

label ch17_2_scene_685:

    # [EVENT_CG event    image=+207, level=80]
    $ dissolve_fx("h_l_audience_2", type="cg")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+28]
    $ play_bgm("t27", fadein=1.0)
    # アンリエッタ：ルイズ……これはお友達としてではなく、
    voice "ch17_h_024"
    h "Louise… This isn't as a friend, but as the Queen of Tristain that I ask. Is that all right?{#ch17_h_024}"

    # ルイズ：も、もちろんです！
    voice "ch17_l_030"
    l "O-Of course! Anything you command.{#ch17_l_030}"

    # アンリエッタ：ルイズ、今の軍議を見てもらえれば分かるとは
    voice "ch17_h_025"
    h "Louise, as you saw in the council, Tristain is in a critical situation.{#ch17_h_025}"

    # ルイズ：はい。  [voice 6292]
    voice "ch17_l_031"
    l "Yes.{#ch17_l_031}"

    # アンリエッタ：ですが……ルイズ。
    voice "ch17_h_026"
    h "But… Louise. With your power and your familiar's…{#ch17_h_026}"

    # ルイズ：わたしの……。
    voice "ch17_l_032"
    l "My… Void power, you mean.{#ch17_l_032}"

    # アンリエッタ：そして、使い魔さん……。
    voice "ch17_h_027"
    h "And you, familiar… I ask you too.{#ch17_h_027}"

    # サイト：あ、はい……。  [voice 11740]
    voice "ch17_s_044"
    s "O-Okay…{#ch17_s_044}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay8     image=+770, level=160, dir=1A]
    # アンリエッタ：使い魔さん……。  [voice 607]
    voice "ch17_h_028"
    h "Familiar…{#ch17_h_028}"

    # アンリエッタ：あなたが持つガンダールヴの力は、
    voice "ch17_h_029"
    h "I hear the power of Gandalf you wield is meant to protect your contract's mistress during spellcasting.{#ch17_h_029}"

    # アンリエッタ：ルイズと使い魔さんの力、
    voice "ch17_h_030"
    h "Could you lend Louise's and your power to me?{#ch17_h_030}"

    # [SPRITE   lay1     hide]
    # ルイズ：姫、さま……。  [voice 6294]
    voice "ch17_l_033"
    l "Pri-ness…{#ch17_l_033}"

    # アンリエッタ：ルイズ……わたくしはあなたを、この世で
    voice "ch17_h_031"
    h "Louise… I think of you as my only precious friend in this world. But…{#ch17_h_031}"

    # アンリエッタ：許してください。
    voice "ch17_h_032"
    h "Forgive me. For sending you, my dear friend, to the battlefield as a tool of war.{#ch17_h_032}"

    # ルイズ：……。  [voice 6295]
    voice "ch17_l_034"
    l "…{#ch17_l_034}"

    menu:
        "Louise, is that okay?{#ch17_2_c_685_1}":
            jump ch17_2_scene_686
        "It's fine, Princess{#ch17_2_c_685_2}":
            jump ch17_2_scene_687
        "Are we really going to be okay?{#ch17_2_c_685_3}":
            jump ch17_2_scene_688

label ch17_2_scene_686:

    # [SPRITE   lay8     image=+770, level=160, dir=1A]
    # [BGM      bgm      play=+28]
    $ play_bgm("t27", fadein=1.0)
    # [EVENT_CG event    image=+207, level=80]
    $ dissolve_fx("h_l_audience_2", type="cg")
    # [SPRITE   lay1     hide]
    # [SPRITE   lay8     hide]
    # [EVENT_CG event    hide]
    # [SPRITE   lay8     hide]
    # [BG       stage    image=+35, level=200]
    $ fade_fx("royal_reception_room")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：ルイズ、それでいいのか？  [voice 11741]
    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch17_s_045"
    s "Louise, is that okay?{#ch17_s_045}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：何言ってんのよサイト。
    $ show_sprites(("l 3", "s 1 sad"))
    voice "ch17_l_035"
    l "What are you saying, Saito? The Princess is counting on us. Of course we'll do it.{#ch17_l_035}"
    $ tndl(30)

    # ルイズ：姫さまがここまでおっしゃってるのに、
    voice "ch17_l_036"
    l "Even after she said all that, you won't respond?"

    # → next scene 689
    jump ch17_2_scene_689

label ch17_2_scene_687:

    # [SPRITE   lay8     image=+770, level=160, dir=1A]
    # [BGM      bgm      play=+28]
    $ play_bgm("t27", fadein=1.0)
    # [EVENT_CG event    image=+207, level=80]
    $ dissolve_fx("h_l_audience_2", type="cg")
    # [SPRITE   lay1     hide]
    # [SPRITE   lay8     hide]
    # [EVENT_CG event    hide]
    # [SPRITE   lay8     hide]
    # [BG       stage    image=+35, level=200]
    $ fade_fx("royal_reception_room")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：大丈夫ですよ、お姫さま。  [voice 11742]
    $ show_sprites(("l 1", "s 1"))
    voice "ch17_s_046"
    s "It's fine, Princess.{#ch17_s_046}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：サイト！？  [voice 6298]
    $ show_sprites(("l 1 sad", "s 1"))
    voice "ch17_l_037"
    l "Saito!?{#ch17_l_037}"

    # サイト：こんなご主人様だけど……。
    voice "ch17_s_047"
    s "Even with such a mistress… It seems my role is to protect you, no matter what.{#ch17_s_047}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：だ、誰が『こんな』なのよっ！  [voice 6299]
    $ show_sprites(("l 1 angry", "s 1"))
    voice "ch17_l_038"
    l "Who are you calling 'such'!{#ch17_l_038}"
    $ tndl(-40)

    # → next scene 689
    jump ch17_2_scene_689

label ch17_2_scene_688:

    # [SPRITE   lay8     image=+770, level=160, dir=1A]
    # [BGM      bgm      play=+28]
    $ play_bgm("t27", fadein=1.0)
    # [EVENT_CG event    image=+207, level=80]
    $ dissolve_fx("h_l_audience_2", type="cg")
    # [SPRITE   lay1     hide]
    # [SPRITE   lay8     hide]
    # [EVENT_CG event    hide]
    # [SPRITE   lay8     hide]
    # [BG       stage    image=+35, level=200]
    $ fade_fx("royal_reception_room")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：お、俺達で大丈夫かな？  [voice 11744]
    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch17_s_048"
    s "Are we really going to be okay?{#ch17_s_048}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：あ、あんたがそんなんでどうするのよ？
    $ show_sprites(("l 1 sad", "s 1 sad"))
    voice "ch17_l_039"
    l "What's wrong with you? I'm the wielder of Void, and you're my familiar.{#ch17_l_039}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：姫さまがここまでおっしゃってるのに、
    $ show_sprites(("l 3 angry", "s 1 sad"))
    voice "ch17_l_040"
    l "Even after she said all that, you won't respond?"

    # → next scene 689
    jump ch17_2_scene_689

label ch17_2_scene_689:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # [BGM      bgm      play=+28]
    $ play_bgm("t27", fadein=1.0)
    # [BG       stage    image=+35, level=200]
    $ fade_fx("royal_reception_room")
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：そんなこと言ってもなあ、
    $ show_sprites(("l 3", "s 3 sad"))
    voice "ch17_s_049"
    s "Even so, it's not easy for us either.{#ch17_s_049}"

    # サイト：うちのご主人様ときたら、
    voice "ch17_s_050"
    s "My mistress bursts into tears at the slightest thing.{#ch17_s_050}"

    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：虚無の魔法使いとかいっても、
    $ show_sprites(("l 3", "s 3"))
    voice "ch17_s_051"
    s "And even if you call her a Void mage, she runs out of mental energy instantly.{#ch17_s_051}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：……。  [voice 6302]
    $ show_sprites(("l 1 angry", "s 3"))
    voice "ch17_l_041"
    l "…{#ch17_l_041}"

    # [SPRITE   lay5     image=+425, level=160, dir=2A]
    # サイト：炊事洗濯がまるで駄目なうえに、
    $ show_sprites(("l 1 angry", "s 3 happy"))
    voice "ch17_s_052"
    s "She can't cook or clean at all, and she's hopeless at everyday magic.{#ch17_s_052}"

    # サイト：そのくせ食べることだけが一人前と
    voice "ch17_s_053"
    s "And yet she's only a prodigy when it comes to eating…{#ch17_s_053}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：サ～～～イ～～～～～トぉ～～～～～！  [voice 6303]
    $ show_sprites(("l 3 angry", "s 3 happy"))
    voice "ch17_l_042"
    l "SAAAI TOOOO!{#ch17_l_042}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    play sound sfx_0061
    # [BG       stage    vibrate=21]
    # [EVENT_CG event    vibrate=21]
    # [SPRITE   lay8     vibrate=21]
    # [SPRITE   lay5     vibrate=21]
    # [SPRITE   lay1     vibrate=21]
    # [VIBRATE vibrate(3)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    hide, reset]
    # [SPRITE   lay8     hide, reset]
    # [SPRITE   lay5     reset]
    # [SPRITE   lay1     reset]
    # [LAYER    white    image=+2, level=0]
    $ flash_fx("white")
    # [EVENT_CG event    image=+213, level=80]
    $ dissolve_fx("ready_to_blow", type="cg")
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # [BGM      bgm      play=+30]
    $ play_bgm("t29", fadein=1.0)
    # サイト：ぎゃーすっ！  [voice 11750]
    $ show_sprites(None)
    voice "ch17_s_054"
    s "Gyah!{#ch17_s_054}"

    # ルイズ：こともあろうに姫さまの御前でぇっ！
    voice "ch17_l_043"
    l "In front of the Princess, too! How could you!?{#ch17_l_043}"

    # アンリエッタ：ふふっ……くすくす……。  [voice 612]
    voice "ch17_h_033"
    h "Fufu… hehe…{#ch17_h_033}"

    # ルイズ：……？  [voice 6305]
    voice "ch17_l_044"
    l "…?{#ch17_l_044}"

    # アンリエッタ：ふふふっ……安心しました。
    voice "ch17_h_034"
    h "Fufufu… I'm relieved. If you two are this close… Surely, it'll be all right.{#ch17_h_034}"

    # [EVENT_CG event    image=+214, level=80]
    $ dissolve_fx("ready_to_blow_2", type="cg")
    # ルイズ：あう……。  [voice 6306]
    voice "ch17_l_045"
    l "Ugh…{#ch17_l_045}"

    # アンリエッタ：ルイズ、使い魔さん。
    voice "ch17_h_035"
    h "Louise, familiar. The future of this country… I entrust it to you.{#ch17_h_035}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay8     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # → next scene 690
    jump ch17_2_scene_690

label ch17_2_scene_690:

    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+28]
    $ play_bgm("t27", fadein=1.0)
    # サイト：（お姫さまの依頼を聞き届けることになった
    th "Having accepted the Princess's request, Louise and I hurried back to the academy.{#ch17_s_055}"

    # サイト：（空中艦隊を相手にするには、
    th "To fight the aerial fleet, we need the Zero Fighter—but it's at the academy now.{#ch17_s_056}"

    # サイト：（ただし、学院に戻るためには、
    th "But to get back to the academy, we have to slip through the enemy's net of cannons.{#ch17_s_057}"

    # サイト：（さすがにずっと砲撃していられるほど、
    th "Surely they don't have enough ammo to keep shelling forever.{#ch17_s_058}"

    # サイト：（その隙ができるであろう
    th "We decided to escape at dawn, when there'd be a gap.{#ch17_s_059}"

    # サイト：（まずは明日の脱出行にそなえて、
    th "First, let's rest up for tomorrow's escape…{#ch17_s_060}"

    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+70, level=200]
    $ fade_fx("royal_room_night")
    # [TRANS trans("crossfade", 1000)]
    play sound sfx_0082
    # ルイズ：サイト……。
    $ show_sprites(None)
    voice "ch17_l_046"
    l "Saito… Are you there?{#ch17_l_046}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：ルイズか？  [voice 11751]
    $ show_sprites(("s 1",))
    voice "ch17_s_061"
    s "Louise?{#ch17_s_061}"

    # ルイズ：入るわね。  [voice 6308]
    voice "ch17_l_047"
    l "I'm coming in.{#ch17_l_047}"

    play sound sfx_0057
    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # サイト：どうしたんだルイズ。
    $ show_sprites(("l 1", "s 1"))
    voice "ch17_s_062"
    s "What is it, Louise? You're acting so formal.{#ch17_s_062}"

    # ルイズ：サイト、明日、夜明けと同時に出発よね。  [voice 6309]
    voice "ch17_l_048"
    l "Saito, we leave at dawn tomorrow, right?{#ch17_l_048}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：ああ、さっき兵士に聞いたよ。
    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch17_s_063"
    s "Yeah, I heard from a soldier. We break through the encirclement, head to the academy, then fly the Zero Fighter. That's the plan, right?{#ch17_s_063}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：なぁ……ルイズ。  [voice 11754]
    $ show_sprites(("l 1", "s 3 sad"))
    voice "ch17_s_064"
    s "Say… Louise.{#ch17_s_064}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：なによ？  [voice 6310]
    $ show_sprites(("l 1 sad", "s 3 sad"))
    voice "ch17_l_049"
    l "What?{#ch17_l_049}"

    menu:
        "What's happening to the academy?{#ch17_2_c_690_1}":
            jump ch17_2_scene_691
        "Don't get captured by the enemy{#ch17_2_c_690_2}":
            jump ch17_2_scene_692
        "Are you really going to use Void?{#ch17_2_c_690_3}":
            jump ch17_2_scene_693

label ch17_2_scene_691:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # [BGM      bgm      play=+28]
    $ play_bgm("t27", fadein=1.0)
    # [BG       stage    image=+70, level=200]
    $ fade_fx("royal_room_night")
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：学院はどうなってるんだろう？  [voice 11755]
    $ show_sprites(("l 1 sad", "s 1 sad"))
    voice "ch17_s_065"
    s "What's happening to the academy?{#ch17_s_065}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：そんなこと、わたしに聞かないでよ。
    $ show_sprites(("l 3 angry", "s 1 sad"))
    voice "ch17_l_050"
    l "Don't ask me. You were with Saito the whole time. How would I know? {#ch17_l_050}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：い、いやそれは分かってるんだけどさ。
    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch17_s_066"
    s "N-No, I know that. I just… can't stop worrying.{#ch17_s_066}"

    # サイト：それにルイズだって気にならないわけ
    voice "ch17_s_067"
    s "And you're worried too, aren't you, Louise?{#ch17_s_067}"

    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # ルイズ：そりゃ、そうだけどさ……。  [voice 6312]
    $ show_sprites(("l 3 sad", "s 3 sad"))
    voice "ch17_l_051"
    l "Well, yes, but…{#ch17_l_051}"
    $ tndl(30)

    # → next scene 694
    jump ch17_2_scene_694

label ch17_2_scene_692:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # [BGM      bgm      play=+28]
    $ play_bgm("t27", fadein=1.0)
    # [BG       stage    image=+70, level=200]
    $ fade_fx("royal_room_night")
    # [SPRITE   lay5     image=+425, level=160, dir=2A]
    # サイト：敵に捕まったりするんじゃないぞ。  [voice 11758]
    $ show_sprites(("l 1 sad", "s 3 happy"))
    voice "ch17_s_068"
    s "Don't get captured by the enemy.{#ch17_s_068}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：な……！
    $ show_sprites(("l 3 angry", "s 3 happy"))
    voice "ch17_l_052"
    l "Wha—! What is this familiar saying to his mistress!?{#ch17_l_052}"
    $ tndl(-40)

    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：だっておまえ、魔法が使えるったって、
    $ show_sprites(("l 3 angry", "s 3"))
    voice "ch17_s_069"
    s "Even if you can use magic, they outnumber you.{#ch17_s_069}"

    # サイト：虚無の魔法もいいけど、使う場面が来る前に
    voice "ch17_s_070"
    s "Void magic is fine, but if it's all over before you even get to use it, there's no help for it.{#ch17_s_070}"

    # → next scene 694
    jump ch17_2_scene_694

label ch17_2_scene_693:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # [BGM      bgm      play=+28]
    $ play_bgm("t27", fadein=1.0)
    # [BG       stage    image=+70, level=200]
    $ fade_fx("royal_room_night")
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：おまえ……。
    $ show_sprites(("l 1 sad", "s 1 sad"))
    voice "ch17_s_071"
    s "You… Are you really going to use Void magic?{#ch17_s_071}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：なに言ってんのよ。
    $ show_sprites(("l 3", "s 1 sad"))
    voice "ch17_l_053"
    l "What are you saying? Of course.{#ch17_l_053}"

    # ルイズ：虚無の力を使わないと、トリステインへの
    voice "ch17_l_054"
    l "Unless we use Void, we can't stop the invasion of Tristain.{#ch17_l_054}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：だよ、な。
    $ show_sprites(("l 3", "s 3 sad"))
    voice "ch17_s_072"
    s "Right. Against the enemy fleet, my Zero Fighter alone won't be enough.{#ch17_s_072}"

    # → next scene 694
    jump ch17_2_scene_694

label ch17_2_scene_694:

    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [BGM      bgm      play=+28]
    $ play_bgm("t27", fadein=1.0)
    # [BG       stage    image=+70, level=200]
    $ fade_fx("royal_room_night")
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：いちいちうるさいわね。
    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch17_l_055"
    l "You're so annoying. I'm a noble.{#ch17_l_055}"

    # ルイズ：貴族は国と誇りを守るために、
    voice "ch17_l_056"
    l "Nobles have a duty to fight to defend their country and their pride!{#ch17_l_056}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：貴族の義務、か……。
    $ show_sprites(("l 3 angry", "s 1 sad"))
    voice "ch17_s_073"
    s "Duty of a noble, huh… But if you die, there's no honor or pride left.{#ch17_s_073}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：……！  [voice 6318]
    $ show_sprites(("l 1 sad", "s 1 sad"))
    voice "ch17_l_057"
    l "…!"

    # サイト：なぁルイズ、俺はさ……。  [voice 11764]
    voice "ch17_s_074"
    s "Say, Louise, I…{#ch17_s_074}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：今わたしとあんたがしなくちゃならないのは、
    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch17_l_058"
    l "What we have to do now is one: get back to the academy at any cost. Two: fight to defend this city.{#ch17_l_058}"

    # ルイズ：今はそれだけ考えればいいの。
    voice "ch17_l_059"
    l "That's all you need to think about. As my familiar, follow your mistress.{#ch17_l_059}"

    # サイト：ルイズ……。  [voice 11765]
    voice "ch17_s_075"
    s "Louise…"

    # ルイズ：おやすみ。
    voice "ch17_l_060"
    l "Good night. Sleep well today.{#ch17_l_060}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     x=64, y=0]
    play sound sfx_0057
    play sound sfx_0056
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：なんだよ、ちくしょう。  [voice 11766]
    $ show_sprites(("s 1 angry",))
    voice "ch17_s_076"
    s "What the hell…{#ch17_s_076}"

    # サイト：貴族だからって、ほいほい命を
    voice "ch17_s_077"
    s "Just because you're a noble, you shouldn't throw your life away so easily…{#ch17_s_077}"

    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # サイト：……。  [voice 11768]
    $ show_sprites(("s 3 angry",))
    voice "ch17_s_078"
    s "…{#ch17_s_078}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：ま、今はあれこれ悩んでもしょうがないか。
    $ show_sprites(("s 3 sad",))
    voice "ch17_s_079"
    s "Well, worrying won't help. Let's sleep…{#ch17_s_079}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 695
    jump ch17_2_scene_695

label ch17_2_scene_695:

    # [BGM      bgm      play=+20]
    $ play_bgm("t19", fadein=1.0)
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # サイト：（……だめだ、眠れない）
    th "No… I can't sleep.{#ch17_s_080}"

    # サイト：（しょうがない、ちょっとその辺をうろうろ
    th "I guess I'll wander around a bit…{#ch17_s_081}"

    # サイト：（外じゃ、まだ戦闘が続いているみたいだけど、
    th "The fighting is still going on outside, but it shouldn't reach here yet. Probably…{#ch17_s_082}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # 【デート】ルイズ → scene 1194
    # 【デート進行】 → scene 696 (= глава 18)
    # Текст пунктов — адаптация интерфейса: в PS2 dateItem задаёт только girl
    # и сцену, подписей пунктов в источнике нет (см. reports/log.md).
    menu:
        "Stay up a little longer with Louise{#ch17_3_c_695_1}":
            jump date_louise_ch17_3
        "Go to sleep{#ch17_3_c_695_2}":
            jump ch18

# ==== extra: дата-ветка 【デート】ルイズ — сцены 1194–1198 ====
label date_louise_ch17_3:
    # Гейт даты (PS2 chapter_18: dateItem("ルイズ", 1194), date() → 696):
    # zero_tundele < 40 → getTunScene() (chapter_90), >= 211 → getDeleScene()
    # (chapter_91). Канон SCENE_0003.txt:2551-2585; tndl_call_extra()
    # резолвит 18+18 входов. Шаблон — ch1_10:18.
    if zero_tundele < 40:
        $ tndl_shown = tndl_call_extra(True, zero_tun_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch18
    if zero_tundele >= 211:
        $ tndl_shown = tndl_call_extra(False, zero_dele_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch18

    # ==== SCENE 1194 ====
    # [BG       stage    image=+70, level=200]
    $ fade_fx("royal_room_night")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+12]
    $ play_bgm("t11", fadein=1.0)
    # [SPRITE   lay5     image=+418, level=160, dir=1C]
    # [SE       se0      play=+82]
    play sound sfx_0082
    # サイト：（こんな時間に誰だろう……）
    $ show_sprites(("s 5 sad",))
    th "Who could it be at this hour…{#ch17.3_th_001}"

    # [SE       se0      play=+57]
    play sound sfx_0057
    # サイト：はーい。
    # って、ルイズ、またお前かよ。  [voice 8882]
    voice "ch17.3_s_001"
    s "Coming… Oh. It's you again, Louise.{#ch17.3_s_001}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+324, level=160, dir=1C]
    # ルイズ：またお前かよって何よ。
    # わたしが来ちゃ悪いの？  [voice 4769]
    $ show_sprites(("l 4", "s 5 sad"))
    voice "ch17.3_l_001"
    l "What do you mean, 'you again'? Is it strange for me to come?{#ch17.3_l_001}"

    # [SPRITE   lay5     image=+451, level=160, dir=2C]
    # サイト：い、いや、そんなことないけどさ……。
    # いったいどうしたの？  [voice 8883]
    $ show_sprites(("l 4", "s 6 sad"))
    voice "ch17.3_s_002"
    s "N-No, that's not it… What's wrong?{#ch17.3_s_002}"

    # ルイズ：眠れないの。  [voice 4770]
    voice "ch17.3_l_002"
    l "I can't sleep.{#ch17.3_l_002}"

    # [SPRITE   lay5     image=+449, level=160, dir=2C]
    # サイト：は？  [voice 8884]
    $ show_sprites(("l 4", "s 6 angry"))
    voice "ch17.3_s_003"
    s "Huh?{#ch17.3_s_003}"

    # [SPRITE   lay1     image=+330, level=160, dir=1C]
    # ルイズ：なんだか、眠れないの。
    # だから、こうして来てあげたのよ。
    # 使い魔だったら、それくらい分かりなさい。  [voice 4771]
    $ show_sprites(("l 4 sad", "s 6 angry"))
    voice "ch17.3_l_003"
    l "Somehow, I just can't sleep. So I came to you. As my familiar, you should understand that much.{#ch17.3_l_003}"

    # [SPRITE   lay5     image=+451, level=160, dir=2C]
    # サイト：いや、さっぱり分かんねーけど。  [voice 8885]
    $ show_sprites(("l 4 sad", "s 6 sad"))
    voice "ch17.3_s_004"
    s "I don't understand at all, though.{#ch17.3_s_004}"

    # [SPRITE   lay1     image=+328, level=160, dir=1C]
    # ルイズ：もういい、ここで寝るから。
    # サイトは床で寝なさい！  [voice 4772]
    $ show_sprites(("l 4 angry", "s 6 sad"))
    voice "ch17.3_l_004"
    l "Enough. I'm sleeping here. You sleep on the floor!{#ch17.3_l_004}"

    # [SPRITE   lay5     image=+416, level=160, dir=1C]
    # サイト：お前、何言ってるんだよ！
    # だったら、頼んで俺は他の部屋に寝るって。  [voice 8886]
    $ show_sprites(("l 4 angry", "s 5 angry"))
    voice "ch17.3_s_005"
    s "What are you saying!? Then just tell me to sleep in another room.{#ch17.3_s_005}"

    # ルイズ：駄目！  [voice 4773]
    voice "ch17.3_l_005"
    l "No!{#ch17.3_l_005}"

    # [SPRITE   lay5     image=+418, level=160, dir=1C]
    # サイト：駄目って……。  [voice 8887]
    $ show_sprites(("l 4 angry", "s 5 sad"))
    voice "ch17.3_s_006"
    s "No, I mean…{#ch17.3_s_006}"

    # [SPRITE   lay1     image=+324, level=160, dir=1C]
    # ルイズ：ご主人様の命令は絶対なの。
    # この部屋で寝なさい。
    # なんなら一緒のベッドでも許してあげる。  [voice 4774]
    $ show_sprites(("l 4", "s 5 sad"))
    voice "ch17.3_l_006"
    l "A mistress's orders are absolute. Stay in this room. If you want, I'll even allow you into my bed.{#ch17.3_l_006}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay5     image=+418, level=160, dir=1C]
    # [SE       se0      play=+59]
    play sound sfx_0059
    # サイト：おいおい。
    # って、もう布団に入ってるし……。  [voice 8888]
    $ show_sprites(("s 5 sad",))
    voice "ch17.3_s_007"
    s "Hey, wait. You're already under the covers…{#ch17.3_s_007}"

    # サイト：ったくしょうがねぇなぁ……。  [voice 8889]
    voice "ch17.3_s_008"
    s "Good grief…{#ch17.3_s_008}"

    # ルイズ：サイト！  [voice 4775]
    voice "ch17.3_l_007"
    l "Saito!{#ch17.3_l_007}"

    # サイト：はいはい。  [voice 8890]
    voice "ch17.3_s_009"
    s "Yeah, yeah.{#ch17.3_s_009}"

    # [SE       se0      play=+59]
    play sound sfx_0059
    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # ルイズ：何かお話して。  [voice 4776]
    $ show_sprites(None)
    voice "ch17.3_l_008"
    l "Tell me a story.{#ch17.3_l_008}"

    # サイト：何でだよ！  [voice 8891]
    voice "ch17.3_s_010"
    s "Why should I!?{#ch17.3_s_010}"

    # ルイズ：お願い……。
    # 眠れないの。  [voice 4777]
    voice "ch17.3_l_009"
    l "Please… I can't sleep.{#ch17.3_l_009}"

    # サイト：はいはい、分かったよ。  [voice 8892]
    voice "ch17.3_s_011"
    s "Fine, fine. I understand.{#ch17.3_s_011}"

    # サイト：（さぁって、何の話をしようか……）
    th "Now, what should I talk about…{#ch17.3_th_002}"

    # 【選択肢】うさぎと亀の話をする → scene 1195
    # 【選択肢】明日のことについて話をする → scene 1196
    # 【選択肢】自分の国の話をする → scene 1197
    menu:
        "Tell the tale of the hare and the tortoise{#ch17_3_c_1194_1}":
            jump ch17_3_scene_1195
        "Talk about tomorrow{#ch17_3_c_1194_2}":
            jump ch17_3_scene_1196
        "Talk about my home country{#ch17_3_c_1194_3}":
            jump ch17_3_scene_1197

label ch17_3_scene_1195:

    # [BGM      bgm      play=+12]
    $ play_bgm("t11", fadein=1.0)
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # サイト：（それじゃ、昔話でもしようかな）
    th "I guess I'll tell an old story.{#ch17.3_th_003}"

    # サイト：むかーし、むかし。
    # うさぎと亀がいました。  [voice 8893]
    voice "ch17.3_s_012"
    s "Once upon a time. There lived a hare and a tortoise.{#ch17.3_s_012}"

    # サイト：２人はいつも仲が悪く喧嘩ばかりを
    # していました。  [voice 8894]
    voice "ch17.3_s_013"
    s "The two of them were always at odds, constantly fighting.{#ch17.3_s_013}"

    # ルイズ：何それ？
    # うさぎと亀って喧嘩をするの？  [voice 4778]
    voice "ch17.3_l_010"
    l "What's that? Do hares and tortoises fight?{#ch17.3_l_010}"

    # サイト：いや、童話と言って俺の世界の作り話だよ。  [voice 8895]
    voice "ch17.3_s_014"
    s "No, it's a fairy tale—a made-up story from my world.{#ch17.3_s_014}"

    # ルイズ：ふーん。
    # 続けて。  [voice 4779]
    voice "ch17.3_l_011"
    l "Hm. Keep going.{#ch17.3_l_011}"

    # サイト：怒った亀はうさぎと勝負することに
    # なりました……。  [voice 8896]
    voice "ch17.3_s_015"
    s "The angry tortoise decided to challenge the hare to a race…{#ch17.3_s_015}"

    # → next scene 1198
    jump ch17_3_scene_1198

label ch17_3_scene_1196:

    # [BGM      bgm      play=+12]
    $ play_bgm("t11", fadein=1.0)
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # サイト：（それじゃ、明日の話でもしようかな？）
    th "Maybe I should talk about tomorrow?{#ch17.3_th_004}"

    # サイト：明日のことについて話そうか？  [voice 8897]
    voice "ch17.3_s_016"
    s "Shall we talk about tomorrow?{#ch17.3_s_016}"

    # ルイズ：ぶー。  [voice 4780]
    voice "ch17.3_l_012"
    l "Boo.{#ch17.3_l_012}"

    # サイト：な、何を怒ってるんだよ。  [voice 8898]
    voice "ch17.3_s_017"
    s "W-What are you sulking about?{#ch17.3_s_017}"

    # ルイズ：雰囲気がない。
    # こういう時は、女の子を楽しませるのが、
    # 基本でしょ？  [voice 4781]
    voice "ch17.3_l_013"
    l "No atmosphere. This is when you're supposed to entertain a girl, isn't it?{#ch17.3_l_013}"

    # サイト：基本でしょって言われても……。
    # なんでもいいって言ったのはルイズだろ？  [voice 8899]
    voice "ch17.3_s_018"
    s "You can't just say 'it's the basics'… You're the one who said anything was fine, Louise.{#ch17.3_s_018}"

    # ルイズ：うるさいうるさい！
    # サイト、他の話をしなさい！  [voice 4782]
    voice "ch17.3_l_014"
    l "Shut up, shut up! Talk about something else!{#ch17.3_l_014}"

    # サイト：へいへい……。  [voice 8900]
    voice "ch17.3_s_019"
    s "Yeah, yeah…{#ch17.3_s_019}"

    # → next scene 1198
    jump ch17_3_scene_1198

label ch17_3_scene_1197:

    # [BGM      bgm      play=+12]
    $ play_bgm("t11", fadein=1.0)
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # サイト：（それじゃ、俺の国のことについて話すか）
    th "Then I'll talk about my country.{#ch17.3_th_005}"

    # サイト：そういえば、俺の国のことって
    # ルイズに話したことがあったっけ？  [voice 8901]
    voice "ch17.3_s_020"
    s "By the way, have I ever told you about my country?{#ch17.3_s_020}"

    # ルイズ：うーん、あまりないような……。  [voice 4783]
    voice "ch17.3_l_015"
    l "Hmm, I don't think you have…{#ch17.3_l_015}"

    # サイト：じゃ、ちょうどいいや。
    # 俺の国のことについて話してやるよ。  [voice 8902]
    voice "ch17.3_s_021"
    s "Then this is a good chance. I'll tell you all about my home.{#ch17.3_s_021}"

    # ルイズ：分かった。
    # お願い。  [voice 4784]
    voice "ch17.3_l_016"
    l "All right. Please.{#ch17.3_l_016}"

    # サイト：そうだなぁ。
    # 電話って機械が俺の国にはあるんだ。  [voice 8903]
    voice "ch17.3_s_022"
    s "Let's see. In my country, there's a machine called a telephone.{#ch17.3_s_022}"

    # ルイズ：でんわ？  [voice 4785]
    voice "ch17.3_l_017"
    l "A telephone?{#ch17.3_l_017}"

    # サイト：電線っていう情報を通す管をつかって、
    # 音をやりとりするんだ。
    # これを使えば世界のどこでも会話ができる。  [voice 8904]
    voice "ch17.3_s_023"
    s "It carries sound through wires that transmit information. With it, you can talk to anyone, anywhere in the world.{#ch17.3_s_023}"

    # ルイズ：ふーん。
    # それって魔法？  [voice 4786]
    voice "ch17.3_l_018"
    l "Hm. Is that magic?{#ch17.3_l_018}"

    # サイト：いや、それがな……。  [voice 8905]
    voice "ch17.3_s_024"
    s "No, that's the thing…{#ch17.3_s_024}"

    # → next scene 1198
    jump ch17_3_scene_1198

label ch17_3_scene_1198:

    # [BGM      bgm      play=+12]
    $ play_bgm("t11", fadein=1.0)
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+70, level=200]
    $ fade_fx("royal_room_night")
    # [SPRITE   lay5     image=+412, level=160, dir=1C]
    # ルイズ：すぅ……。  [voice 4787]
    $ show_sprites(("s 5",))
    voice "ch17.3_l_019"
    l "Zzz…{#ch17.3_l_019}"

    # サイト：ふぅ、やっと寝てくれたか。
    # やっぱり明日が不安なのかな？  [voice 8906]
    voice "ch17.3_s_025"
    s "Phew, she's finally asleep. She must be worried about tomorrow.{#ch17.3_s_025}"

    # サイト：さぁって、俺は床に寝るとしますか。
    # さすがに同じベッドってわけにも
    # いかないからな……。  [voice 8907]
    voice "ch17.3_s_026"
    s "Now then, I'll sleep on the floor. I can't exactly share her bed…{#ch17.3_s_026}"

    # サイト：（おやすみ、ルイズ）
    th "Good night, Louise.{#ch17.3_th_006}"

    # [SE       se1      stop=1]
    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # [COFFEE]
    pause 1.0
    # → next scene 696 (= глава 18)
    # ==== КОНЕЦ ГЛАВЫ 17 ====
    jump ch18
    return

