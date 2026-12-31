# Глава 14, часть 1 (сцены 578–598): «私のお兄ちゃん» — слежка за Уэзерби, засада.
# Источник: ps2_source/chapters/chapter_15_私のお兄ちゃん.txt (SCENE 578-598).

label ch14:
    $ duel_grant(2)
    $ tndl(None)
    # [TITLE] титульная карточка → overlay_screen (K=28)
    $ show_sprites(None)

label ch14_1_scene_578:

    # [TITLE title("私のお兄ちゃん")]
    # [BG       stage    image=+2, level=200]
    call overlay_screen("overlay", "Chapter Fourteen: 'My Older Brother'{#ch14_title}", isUseBlur=False, text_mode="black", delay=1.2, ps2_title=True) from _call_overlay_screen_28
    # [TRANS trans("crossfade", 2000)]
    # [BG       stage    image=+41, level=200]
    $ fade_fx("room_bed", new_music="t4")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+5]

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：それで、キュルケとのコンビの調子はどう？  [voice 7004]
    $ show_sprites(("l 1",))
    voice "ch14_l_001"
    l "So, how's the team-up with Kirche going?{#ch14_l_001}"

    # [SPRITE   lay1     x=-96, y=0]
    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：ま、まずまずって感じかな。  [voice 12910]
    $ show_sprites(("l 1", "s 3"))
    voice "ch14_s_001"
    s "Well, so-so, I guess.{#ch14_s_001}"

    # ルイズ：ふーん。
    voice "ch14_l_002"
    l "Hm. Is that so.{#ch14_l_002}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：そ、そっちは？  [voice 12911]
    $ show_sprites(("l 1", "s 1"))
    voice "ch14_s_002"
    s "H-How about you?{#ch14_s_002}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：教えてあげない。
    $ show_sprites(("l 1 angry", "s 1"))
    voice "ch14_l_003"
    l "I'm not telling. We're rivals, remember, Saito?{#ch14_l_003}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：そ、そうですか。  [voice 12912]
    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch14_s_003"
    s "I-Is that so.{#ch14_s_003}"

    # サイト：（な、なんでそんなに怒ってるんだよ！）
    th "Wh-Why is she so mad at me!?{#ch14_s_004}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：と、とりあえず、これから夜の調査の準備が
    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch14_s_005"
    s "A-Anyway, we need to prepare for the night search…{#ch14_s_005}"

    play sound sfx_0057
    $ ps2_wait_se0()
    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    play sound sfx_0056
    # ルイズ：もうっ、バカ犬。  [voice 7007]
    $ show_sprites(("l 1",))
    voice "ch14_l_004"
    l "Really, you stupid dog.{#ch14_l_004}"

    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+88, level=200]
    $ fade_fx("sky", type="cg")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    pause(2.0)
    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # null：………。 (no voice)
    th "……… …… …{#dupmerge_0023}"
    # [BG       stage    hide]
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night", new_music="t19")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+20]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：ふぁぁ……。
    $ show_sprites(("s 1 sad",))
    voice "ch14_s_006"
    s "Yaaawn… Morning, Kirche.{#ch14_s_006}"

    # サイト：（と、言っても夜だけどさ）
    th "Though it's night, actually…{#ch14_s_007}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：ふぁ……。
    $ show_sprites(("k 1 sad", "s 1 sad"))
    voice "ch14_k_001"
    k "Fua… Morning, darling.{#ch14_k_001}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：どうしたんだ、キュルケ。
    $ show_sprites(("k 1 sad", "s 1"))
    voice "ch14_s_008"
    s "What's wrong, Kirche? You look sleepy.{#ch14_s_008}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：ウェザリーのことを書いた資料を
    $ show_sprites(("k 1", "s 1"))
    voice "ch14_k_002"
    k "I was reading documents about Weatherby.{#ch14_k_002}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：ウェザリーの？  [voice 12916]
    $ show_sprites(("k 1", "s 1 sad"))
    voice "ch14_s_009"
    s "About Weatherby?{#ch14_s_009}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：ちょっと、ある筋から仕入れて
    $ show_sprites(("k 4", "s 1 sad"))
    voice "ch14_k_003"
    k "I had a contact of mine get them for me…{#ch14_k_003}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：もしかすると彼女、ただのネズミじゃないかも
    $ show_sprites(("k 1", "s 1 sad"))
    voice "ch14_k_004"
    k "She might be more than just a small-time spy.{#ch14_k_004}"

    # キュルケ：ただの旅役者にしては、資金は豊富。
    voice "ch14_k_005"
    k "She's got a lot of money for a traveling actress. And she seems to meet with nobles quite often. Only the ones with shady reputations, too.{#ch14_k_005}"

    menu:
        "More than a small-time spy?{#ch14_1_c_578_1}":
            jump ch14_1_scene_579
        "It's not like she's doing anything wrong…{#ch14_1_c_578_2}":
            jump ch14_1_scene_580
        "Isn't it wrong to suspect her?{#ch14_1_c_578_3}":
            jump ch14_1_scene_581

label ch14_1_scene_579:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # [BGM      bgm      play=+20]

    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night", new_music="t19")
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：ただのネズミじゃないかも、って？  [voice 12917]
    $ show_sprites(("k 1", "s 3 sad"))
    voice "ch14_s_010"
    s "More than a small-time spy?{#ch14_s_010}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：もしかしたら、爆弾使いよりも、
    $ show_sprites(("k 4", "s 3 sad"))
    voice "ch14_k_006"
    k "She might be an even bigger fish than the bomber.{#ch14_k_006}"

    # → next scene 582
    jump ch14_1_scene_582

label ch14_1_scene_580:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # [BGM      bgm      play=+20]

    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night", new_music="t19")
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：べ、別に評判の悪い貴族のところに
    $ show_sprites(("k 1", "s 3 sad"))
    voice "ch14_s_011"
    s "J-Just because she visits nobles with bad reputations…{#ch14_s_011}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：悪いことをしてるわけじゃないだろう？  [voice 12919]
    $ show_sprites(("k 1", "s 1"))
    voice "ch14_s_012"
    s "That doesn't mean she's doing something bad, does it?{#ch14_s_012}"
    $ tndl(30)

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：ダーリンが信じたいのは分かるけど、
    $ show_sprites(("k 4", "s 1"))
    voice "ch14_k_007"
    k "I know you want to trust her, darling, but we need to watch out for Weatherby. There's too much evidence against her.{#ch14_k_007}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：それはそうなんだけど。  [voice 12920]
    $ show_sprites(("k 4", "s 3 sad"))
    voice "ch14_s_013"
    s "I know, but…{#ch14_s_013}"

    # → next scene 582
    jump ch14_1_scene_582

label ch14_1_scene_581:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # [BGM      bgm      play=+20]

    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night", new_music="t19")
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：……疑うのはよくないのでは？  [voice 12921]
    $ show_sprites(("k 1", "s 3 sad"))
    voice "ch14_s_014"
    s "…Isn't it wrong to suspect her?{#ch14_s_014}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：調べて疑いが晴れるのならいいじゃない。
    $ show_sprites(("k 4", "s 3 sad"))
    voice "ch14_k_008"
    k "If investigating clears the suspicion, what's wrong with that? Or are you afraid of the truth?{#ch14_k_008}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：そ、そんなつもりじゃないけどさ……。  [voice 12922]
    $ show_sprites(("k 4", "s 1 sad"))
    voice "ch14_s_015"
    s "T-That's not it, but…{#ch14_s_015}"

    # → next scene 582
    jump ch14_1_scene_582

label ch14_1_scene_582:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # [BGM      bgm      play=+20]

    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night", new_music="t19")
    # サイト：（爆弾使いの騒動。
    $ show_sprites(("k 4", "s 3 sad"))
    th "All these bombings… A traveling actress who might be a spy…{#ch14_s_016}"

    # サイト：（いったい、トリスタニアで何が
    th "What's about to happen in Tristania…?{#ch14_s_017}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # → next scene 583
    jump ch14_1_scene_583

label ch14_1_scene_583:

    # [BG       stage    image=+60, level=200]
    $ fade_fx("town_square_night", new_music="t27")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+28]

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # キュルケ：レコン・キスタは、この前の戦いで
    $ show_sprites(("k 1", "s 2"))
    voice "ch14_k_009"
    k "The Reconquista lost a good part of its prized air fleet in the last battle, didn't it?{#ch14_k_009}"

    # サイト：そうだけど？  [voice 12923]
    voice "ch14_s_018"
    s "Yeah, but?{#ch14_s_018}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：（もちろん、沈めたのは俺とルイズだったり
    $ show_sprites(("k 1", "s 2 sad"))
    th "Of course, the ones who sank them were me and Louise… but it's a secret.{#ch14_s_019}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：それで、戦場で不利になったレコン・キスタは、
    $ show_sprites(("k 4", "s 2 sad"))
    voice "ch14_k_010"
    k "I think that put the Reconquista at a disadvantage on the battlefield, so they changed the way they fight.{#ch14_k_010}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：戦争の形を変えた？  [voice 12924]
    $ show_sprites(("k 4", "s 2"))
    voice "ch14_s_020"
    s "Changed the way they fight?{#ch14_s_020}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：トリスタニアを爆破事件で混乱させたり、
    $ show_sprites(("k 1", "s 2"))
    voice "ch14_k_011"
    k "They've started undermining us from within, setting off bombs to throw Tristania into chaos, bribing nobles…{#ch14_k_011}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：……。  [voice 12925]
    $ show_sprites(("k 1", "s 2 sad"))
    voice "ch14_s_021"
    s "…{#ch14_s_021}"

    # [SPRITE   lay19    image=+940, level=155, dir=1A]
    # [SPRITE   lay5     level=157]
    # [SPRITE   lay6     level=156]
    # デルフリンガー：なるほどな。
    $ show_sprites(("k 1", "d 1", "s 2 sad"))
    voice "ch14_d_001"
    d "I see. Indeed, with firecrackers going off under your feet, you can't chant a proper spell.{#ch14_d_001}"

    # [SPRITE   lay19    hide]
    # [SPRITE   lay5     image=+401, level=157, dir=1B]
    # サイト：そういうことか。  [voice 12926]
    $ show_sprites(("k 1", "s 2"))
    voice "ch14_s_022"
    s "So that's it.{#ch14_s_022}"

    # [SPRITE   lay6     image=+682, level=156, dir=1A]
    # キュルケ：女王陛下もそのあたりを
    $ show_sprites(("k 1 sad", "s 2"))
    voice "ch14_k_012"
    k "I think Her Majesty is wary of that too. I wonder how much she's figured out.{#ch14_k_012}"

    # [SPRITE   lay5     image=+440, level=157, dir=2B]
    # サイト：お姫さまが？  [voice 12927]
    $ show_sprites(("k 1 sad", "s 4 sad"))
    voice "ch14_s_023"
    s "The Princess?{#ch14_s_023}"

    # [SPRITE   lay6     image=+709, level=156, dir=2A]
    # キュルケ：別に、女王陛下は遊びで一座の公演に
    $ show_sprites(("k 4", "s 4 sad"))
    voice "ch14_k_013"
    k "Her Majesty didn't take part in the troupe's performance just for fun, you know.{#ch14_k_013}"

    menu:
        "So Weatherby-san is an agent?{#ch14_1_c_583_1}":
            jump ch14_1_scene_584
        "Doesn't it all fit a little too neatly?{#ch14_1_c_583_2}":
            jump ch14_1_scene_585
        "The princess was just having fun, right?{#ch14_1_c_583_3}":
            jump ch14_1_scene_586

label ch14_1_scene_584:

    # [SPRITE   lay5     image=+440, level=157, dir=2B]
    # [SPRITE   lay6     image=+709, level=156, dir=2A]
    # [BGM      bgm      play=+28]

    # [BG       stage    image=+60, level=200]
    $ fade_fx("town_square_night", new_music="t27")
    # [SPRITE   lay5     image=+401, level=157, dir=1B]
    # サイト：つまり、ウェザリーさんはレコン・キスタが
    $ show_sprites(("k 4", "s 2"))
    voice "ch14_s_024"
    s "So Weatherby-san is an agent sent by the Reconquista?{#ch14_s_024}"

    # [SPRITE   lay6     image=+676, level=156, dir=1A]
    # キュルケ：状況だけをみていれば、そうなるわね。  [voice 3705]
    $ show_sprites(("k 1", "s 2"))
    voice "ch14_k_014"
    k "Judging by the situation, that's how it looks.{#ch14_k_014}"
    $ tndl(30)

    # → next scene 587
    jump ch14_1_scene_587

label ch14_1_scene_585:

    # [SPRITE   lay5     image=+440, level=157, dir=2B]
    # [SPRITE   lay6     image=+709, level=156, dir=2A]
    # [BGM      bgm      play=+28]

    # [BG       stage    image=+60, level=200]
    $ fade_fx("town_square_night", new_music="t27")
    # [SPRITE   lay5     image=+434, level=157, dir=2B]
    # サイト：おいおい、あまりに話ができすぎてないか？
    $ show_sprites(("k 4", "s 4"))
    voice "ch14_s_025"
    s "Hey, isn't this all too convenient? This isn't a play.{#ch14_s_025}"

    # [SPRITE   lay6     image=+676, level=156, dir=1A]
    # キュルケ：確かに話ができすぎてるわね。
    $ show_sprites(("k 1", "s 4"))
    voice "ch14_k_015"
    k "It does fit together a little too neatly. Especially the part where we got drawn into it. There must be one more piece we're missing.{#ch14_k_015}"

    # [SPRITE   lay5     image=+401, level=157, dir=1B]
    # サイト：見過ごしてること？  [voice 12930]
    $ show_sprites(("k 1", "s 2"))
    voice "ch14_s_026"
    s "Missing what?{#ch14_s_026}"

    # → next scene 587
    jump ch14_1_scene_587

label ch14_1_scene_586:

    # [SPRITE   lay5     image=+440, level=157, dir=2B]
    # [SPRITE   lay6     image=+709, level=156, dir=2A]
    # [BGM      bgm      play=+28]

    # [BG       stage    image=+60, level=200]
    $ fade_fx("town_square_night", new_music="t27")
    # [SPRITE   lay5     image=+434, level=157, dir=2B]
    # サイト：お姫さまは遊びだろ？
    $ show_sprites(("k 4", "s 4"))
    voice "ch14_s_027"
    s "The princess was just having fun, wasn't she? She wanted to spend some time with Louise for a change.{#ch14_s_027}"

    # [SPRITE   lay6     image=+676, level=156, dir=1A]
    # キュルケ：その冗談は笑えないわね。  [voice 3707]
    $ show_sprites(("k 1", "s 4"))
    voice "ch14_k_016"
    k "That joke isn't funny.{#ch14_k_016}"
    $ tndl(-30)

    # [SPRITE   lay5     image=+407, level=157, dir=1B]
    # サイト：さ、さいですか……。  [voice 12932]
    $ show_sprites(("k 1", "s 2 sad"))
    voice "ch14_s_028"
    s "I-I see…{#ch14_s_028}"

    # → next scene 587
    jump ch14_1_scene_587

label ch14_1_scene_587:

    # [SPRITE   lay5     image=+401, level=157, dir=1B]
    # [SPRITE   lay6     image=+676, level=156, dir=1A]
    # [BGM      bgm      play=+28]

    # [BG       stage    image=+60, level=200]
    $ fade_fx("town_square_night", new_music="t27")
    # [SPRITE   lay5     image=+407, level=157, dir=1B]
    # サイト：でも、ここまで大事なことが分かってるなら、
    $ show_sprites(("k 1", "s 2 sad"))
    voice "ch14_s_029"
    s "But if you know this much, why not talk to Louise?{#ch14_s_029}"

    # [SPRITE   lay6     image=+676, level=156, dir=1A]
    # キュルケ：ルイズに話すには、まだ証拠が足りないわ。  [voice 3708]
    voice "ch14_k_017"
    k "I don't have enough evidence to tell Louise yet.{#ch14_k_017}"

    # [SPRITE   lay5     image=+405, level=157, dir=1B]
    # サイト：で、でも！  [voice 12934]
    $ show_sprites(("k 1", "s 2 angry"))
    voice "ch14_s_030"
    s "B-But!{#ch14_s_030}"

    # [SPRITE   lay6     image=+682, level=156, dir=1A]
    # キュルケ：だって、あのルイズよ？
    $ show_sprites(("k 1 sad", "s 2 angry"))
    voice "ch14_k_018"
    k "You know Louise. One word out of place and she'll charge straight in and cause an uproar.{#ch14_k_018}"

    # [SPRITE   lay5     image=+407, level=157, dir=1B]
    # サイト：うっ……確かに……。  [voice 12935]
    $ show_sprites(("k 1 sad", "s 2 sad"))
    voice "ch14_s_031"
    s "Ugh… True…{#ch14_s_031}"

    # [SPRITE   lay6     image=+711, level=156, dir=2A]
    # キュルケ：うふふ……。
    $ show_sprites(("k 4 happy", "s 2 sad"))
    voice "ch14_k_019"
    k "Hehe… Besides, our bet's still on!{#ch14_k_019}"

    # [SPRITE   lay5     image=+440, level=157, dir=2B]
    # サイト：……へ？
    $ show_sprites(("k 4 happy", "s 4 sad"))
    voice "ch14_s_032"
    s "…Eh? You're not putting the contest with Louise ahead of this, are you?{#ch14_s_032}"

    # [SPRITE   lay6     image=+676, level=156, dir=1A]
    # キュルケ：さあ、ダーリン！
    $ show_sprites(("k 1", "s 4 sad"))
    voice "ch14_k_020"
    k "Come on, darling! Time for another night out on the town!{#ch14_k_020}"

    # [SPRITE   lay5     image=+405, level=157, dir=1B]
    # サイト：ちょ、ちょっと待てーーっ！  [voice 12937]
    $ show_sprites(("k 1", "s 2 angry"))
    voice "ch14_s_033"
    s "W-Wait a second!{#ch14_s_033}"

    # [SPRITE   lay6     image=+678, level=156, dir=1A]
    # キュルケ：おほほーーっ！  [voice 3712]
    $ show_sprites(("k 1 happy", "s 2 angry"))
    voice "ch14_k_021"
    k "Ohohoho!{#ch14_k_021}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # → next scene 588
    jump ch14_1_scene_588

default ch14_1_map588_seen = set()

label ch14_1_scene_588:

    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night", new_music="t12")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+13]

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # サイト：ど、どうしたんだよ。
    $ show_sprites(("k 1 happy", "s 2 sad"))
    voice "ch14_s_034"
    s "W-Why are you suddenly pressing up against me like that? You're making me blush!{#ch14_s_034}"

    # キュルケ：あーら、ダーリン。
    voice "ch14_k_022"
    k "My, my, darling. Don't be shy.{#ch14_k_022}"

    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：カモフラージュよ、カモフラージュ。
    $ show_sprites(("k 4 happy", "s 2 sad"))
    voice "ch14_k_023"
    k "It's our cover, darling. If we don't pretend we're a couple, people will get suspicious, won't they?{#ch14_k_023}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：そ、そっか？  [voice 12939]
    $ show_sprites(("k 4 happy", "s 4 sad"))
    voice "ch14_s_035"
    s "I-I see?{#ch14_s_035}"

    # [SPRITE   lay6     image=+717, level=160, dir=2A]
    # キュルケ：うふふ、でも、２人でこうしてると、
    $ show_sprites(("k 4 shy", "s 4 sad"))
    voice "ch14_k_024"
    k "Hehe… Still, here we are, just the two of us. It's almost like a date.{#ch14_k_024}"

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：うふふ、ダーリンとデート。
    $ show_sprites(("k 1 happy", "s 4 sad"))
    voice "ch14_k_025"
    k "Hehe, a date with my darling! A date with my darling!{#ch14_k_025}"

    # サイト：（うわ、キュルケの体が俺の腕に……。
    th "Whoa, Kirche's pressed right up against my arm… Why do girls keep coming on to me ever since I arrived in this world…?{#ch14_s_036}"

    # [SPRITE   lay5     image=+442, level=160, dir=2B]
    # サイト：（これってモテ期が来たってことですか？）
    $ show_sprites(("k 1 happy", "s 4 shy"))
    th "Am I finally a hit with the girls?{#ch14_s_037}"

    # ルイズ：そんなはずないでしょ！
    voice "ch14_l_005"
    l "That's ridiculous! You stupid dog!!{#ch14_l_005}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：……！  [voice 12940]
    $ show_sprites(("k 1 happy", "s 2 angry"))
    voice "ch14_s_038"
    s "…!{#ch14_s_038}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：どうしたの？
    $ show_sprites(("k 4", "s 2 angry"))
    voice "ch14_k_026"
    k "What's wrong, darling?{#ch14_k_026}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：いや、なんかこう……寒気が。  [voice 12941]
    $ show_sprites(("k 4", "s 2 sad"))
    voice "ch14_s_039"
    s "No, it's just… a chill.{#ch14_s_039}"

    # [SPRITE   lay6     image=+684, level=160, dir=1A]
    # キュルケ：あら、じゃあ……。
    $ show_sprites(("k 1 shy", "s 2 sad"))
    voice "ch14_k_027"
    k "Oh, then… shall I warm you up?{#ch14_k_027}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+119, level=80]
    $ dissolve_fx("k_hug_3", type="cg", hide=True)
    # [TRANS trans("crossfade", 1000)]
    # サイト：えっ！

    voice "ch14_s_040"
    s "Eh! That's a bit… dangerous!{#ch14_s_040}"

    # キュルケ：うふふ……。
    voice "ch14_k_028"
    k "Hehe… You're cute when you blush too, darling! I never want to let you go!{#ch14_k_028}"

    # サイト：お願いです。
    voice "ch14_s_041"
    s "Please. Let go of me.{#ch14_s_041}"

    # キュルケ：さぁ、ダーリン。
    voice "ch14_k_029"
    k "Come on, darling. Let's find Weatherby!{#ch14_k_029}"

    # サイト：お願いです。
    voice "ch14_s_042"
    s "Please. Would you listen to me for once?{#ch14_s_042}"

    # 【移動】城前/表通り/裏通り/街道 → 589/590/591/592 → extra 1485/1486/1487/1488
    # (пустые стабы 589–592 из источника сохранены как узлы перехода)
    $ ch14_1_map588_seen = set()

label ch14_1_map588:
    if len(ch14_1_map588_seen) >= 4:
        jump ch14_1_scene_593
    $ show_sprites(None)
    $ sprite_choice([
        {"sprite": "k 1", "text": "In front of the castle", "target": "ch14_2_scene_1485", "jump": True},
        {"sprite": "k 1", "text": "The main street", "target": "ch14_2_scene_1486", "jump": True},
        {"sprite": "k 1", "text": "The back alley", "target": "ch14_2_scene_1487", "jump": True},
        {"sprite": "k 1", "text": "The main road{#ch14_1_c_588_4}", "target": "ch14_2_scene_1488", "jump": True},
    ], music="t3", background="images/bg/town_square_night.webp", visited=ch14_1_map588_seen)

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
label ch14_1_scene_589:

    # [BG       stage    image=+60, hide, level=10]
    $ fade_fx("town_square_night", new_music="t19")
    # [BGM      bgm      play=+20]

    # [BG       stage    image=+60, hide, level=10]
    $ fade_fx("town_square_night")
    # [BGM      bgm      stop=1000]

    # [BG       stage    image=+60, hide, level=10]
    $ fade_fx("town_square_night", stop_music=True)
    # → next scene 1485
    jump ch14_2_scene_1485

label ch14_1_scene_590:

    # [BG       stage    image=+60, hide, level=10]
    $ fade_fx("town_square_night", new_music="t19")
    # [BGM      bgm      play=+20]

    # [BG       stage    image=+60, hide, level=10]
    $ fade_fx("town_square_night")
    # [BGM      bgm      stop=1000]

    # [BG       stage    image=+60, hide, level=10]
    $ fade_fx("town_square_night", stop_music=True)
    # → next scene 1486
    jump ch14_2_scene_1486

label ch14_1_scene_591:

    # [BG       stage    image=+60, hide, level=10]
    $ fade_fx("town_square_night", new_music="t19")
    # [BGM      bgm      play=+20]

    # [BG       stage    image=+60, hide, level=10]
    $ fade_fx("town_square_night")
    # [BGM      bgm      stop=1000]

    # [BG       stage    image=+60, hide, level=10]
    $ fade_fx("town_square_night", stop_music=True)
    # → next scene 1487
    jump ch14_2_scene_1487

label ch14_1_scene_592:

    # [BG       stage    image=+60, hide, level=10]
    $ fade_fx("town_square_night", new_music="t19")
    # [BGM      bgm      play=+20]

    # [BG       stage    image=+60, hide, level=10]
    $ fade_fx("town_square_night")
    # [BGM      bgm      stop=1000]

    # [BG       stage    image=+60, hide, level=10]
    $ fade_fx("town_square_night", stop_music=True)
    # → next scene 1488
    jump ch14_2_scene_1488

label ch14_1_scene_593:

    # [BG       stage    image=+60, level=200]
    $ fade_fx("town_square_night", new_music="t27")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+28]

    # [SPRITE   lay20    image=+1061, level=160, dir=1A]
    # ウェザリー：……。
    w "…{#ch14_w_001}"

    # [SPRITE   lay20    hide]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：いたっ！
    $ show_sprites(("s 2 angry",))
    voice "ch14_s_043"
    s "There! It's Weatherby-san!{#ch14_s_043}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay6     image=+713, level=160, dir=2A]
    # キュルケ：ダーリン、静かにして。
    $ show_sprites(("k 4 angry", "s 2 angry"))
    voice "ch14_k_030"
    k "Darling, quiet. Let's watch for a bit.{#ch14_k_030}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [SPRITE   lay20    image=+1061, level=160, dir=1A]
    # ウェザリー：……。
    w "…{#ch14_w_002}"

    # [SPRITE   lay20    hide]
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # サイト：何をしてるんだろう？
    $ show_sprites(("k 1", "s 2"))
    voice "ch14_s_044"
    s "What's she doing? Ah, she's moving.{#ch14_s_044}"

    # キュルケ：追いましょう！  [voice 3722]
    voice "ch14_k_031"
    k "Let's follow!{#ch14_k_031}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # null：………。 (no voice)
    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # サイト：キュルケ。
    $ show_sprites(("k 1", "s 4 angry"))
    voice "ch14_s_045"
    s "Kirche, isn't she walking awfully slowly tonight?{#ch14_s_045}"

    # [SPRITE   lay5     level=157]
    # [SPRITE   lay19    image=+940, level=153, dir=1A]
    # [SPRITE   lay6     level=156]
    # デルフリンガー：ああ、相棒。
    $ show_sprites(("k 1", "d 1", "s 4 angry"))
    voice "ch14_d_002"
    d "Yeah, partner. Almost like she wants us to follow her…{#ch14_d_002}"

    # [SPRITE   lay19    hide]
    # [SPRITE   lay6     image=+680, level=156, dir=1A]
    # キュルケ：え？  [voice 3723]
    $ show_sprites(("k 1 angry", "s 4 angry"))
    voice "ch14_k_032"
    k "Eh?{#ch14_k_032}"

    # [SPRITE   lay5     image=+405, level=157, dir=1B]
    # サイト：なんだっ！？  [voice 12948]
    $ show_sprites(("k 1 angry", "s 2 angry"))
    voice "ch14_s_046"
    s "What!?{#ch14_s_046}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BGM      bgm      play=+18]
    pause(1.0)
    $ play_bgm("t17", fadein=1.0, restart=True)
    # [SPRITE   lay11    image=+1105, level=154, dir=1A]
    # [SPRITE   lay12    image=+1105, level=160, dir=1A]
    # 魔導士：……。
    mage "…{#ch14_mage_001}"

    # [SPRITE   lay11    hide]
    # [SPRITE   lay12    hide]
    # [SPRITE   lay5     image=+405, level=157, dir=1B]
    # [SPRITE   lay6     image=+680, level=156, dir=1A]
    # サイト：くそぉ、囲まれたか。  [voice 12949]
    voice "ch14_s_047"
    s "Damn, we're surrounded?{#ch14_s_047}"

    # キュルケ：はじめから気づかれていたのね。  [voice 3724]
    voice "ch14_k_033"
    k "So they knew from the start.{#ch14_k_033}"

    # [SPRITE   lay6     image=+713, level=156, dir=2A]
    # キュルケ：出てきなさい、ウェザリー！
    $ show_sprites(("k 4 angry", "s 2 angry"))
    voice "ch14_k_034"
    k "Come out, Weatherby! You're here, aren't you?!{#ch14_k_034}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [SPRITE   lay11    image=+1105, level=154, dir=1A]
    # [SPRITE   lay12    image=+1105, level=160, dir=1A]
    # [SPRITE   lay20    image=+1072, level=152, dir=1B]
    # [SPRITE   lay12    level=153]
    # [SPRITE   lay11    level=155]
    # ウェザリー：……。
    w "…{#ch14_w_003}"

    # [SPRITE   lay20    image=+1061, level=152, dir=1A]
    # ウェザリー：おやおや。
    $ show_sprites(("mage", "w 1", "mage"))
    voice "ch14_w_004"
    w "Well, well. What could my two stars possibly want with their humble troupe director?{#ch14_w_004}"

    # [SPRITE   lay11    hide]
    # [SPRITE   lay12    hide]
    # [SPRITE   lay20    hide]
    # [SPRITE   lay5     image=+405, level=157, dir=1B]
    # [SPRITE   lay6     image=+680, level=156, dir=1A]
    # サイト：ウェザリーさん！  [voice 12950]
    $ show_sprites(("k 1 angry", "s 2 angry"))
    voice "ch14_s_048"
    s "Weatherby-san!{#ch14_s_048}"

    # キュルケ：ウェザリーこそ、こんな怪しい魔導士を
    voice "ch14_k_035"
    k "And what are you plotting, Weatherby, with such suspicious mages in tow?{#ch14_k_035}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [SPRITE   lay11    image=+1105, level=155, dir=1A]
    # [SPRITE   lay12    image=+1105, level=153, dir=1A]
    # [SPRITE   lay20    image=+1061, level=152, dir=1A]
    # [SPRITE   lay12    level=153]
    # [SPRITE   lay11    level=155]
    # ウェザリー：さぁ、何もたくらんでいないわよ。  [voice 16051]
    $ show_sprites(("mage", "w 1", "mage"))
    voice "ch14_w_005"
    w "Why, nothing at all.{#ch14_w_005}"

    # ウェザリー：もっとも。
    voice "ch14_w_006"
    w "Though even if I were plotting something…{#ch14_w_006}"

    # ウェザリー：その内容について、あなた達は知ることは
    voice "ch14_w_007"
    w "…you'd never learn what it is.{#ch14_w_007}"

    # [SPRITE   lay20    image=+1063, level=152, dir=1A]
    # ウェザリー：だって、あなた達。
    $ show_sprites(("mage", "w 1 happy", "mage"))
    voice "ch14_w_008"
    w "Because you two will be disposed of right here.{#ch14_w_008}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    call story_battle(593) from story_battle_593
    # [SPRITE   lay20    hide]
    # [SPRITE   lay12    hide]
    # [SPRITE   lay11    hide]
    # [BG       stage    hide]
    # → next scene 594
    jump ch14_1_scene_594

label ch14_1_scene_594:

    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night", new_music="t24")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+25]

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：よっし！
    $ show_sprites(("s 2 angry",))
    voice "ch14_s_049"
    s "All right, Weatherby! You're next!{#ch14_s_049}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay20    image=+1061, level=160, dir=1A]
    # ウェザリー：あいにく、エキストラの人手には
    $ show_sprites(("w 1",))
    voice "ch14_w_009"
    w "Unfortunately, I'm not short on extras.{#ch14_w_009}"

    # [BGM      bgm      stop=1000]

    # [SPRITE   lay20    hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+248, level=80]
    $ dissolve_fx("s_k_fight", type="cg", new_music="t26", restart_music=True)
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+27]

    # 魔導士：……。
    mage "…{#ch14_mage_002}"

    # キュルケ：ダーリン！
    voice "ch14_k_036"
    k "Darling, reinforcements!{#ch14_k_036}"

    # 魔導士：……。
    mage "…{#ch14_mage_003}"

    # サイト：くそ、この人数。
    voice "ch14_s_050"
    s "Damn it, there's no end to them!{#ch14_s_050}"

    # キュルケ：ホントね。
    voice "ch14_k_037"
    k "True. We have to call Louise and the others.{#ch14_k_037}"

    # サイト：分かってるけど、どうやって！  [voice 12953]
    voice "ch14_s_051"
    s "I know, but how!?{#ch14_s_051}"

    # キュルケ：川の水を蒸発させて霧を作るわ。
    voice "ch14_k_038"
    k "I'll turn some of the river water into steam to make a fog. We'll split up while they can't see us.{#ch14_k_038}"

    # キュルケ：あたしは敵をひきつけて逃げるわ。
    voice "ch14_k_039"
    k "I'll lead them away. You go get Louise and the others, darling.{#ch14_k_039}"

    # サイト：そんなことができるのか！  [voice 12954]
    voice "ch14_s_052"
    s "You can do that!?{#ch14_s_052}"

    # [SPRITE   lay6     hide]
    # キュルケ：できないことは言わないわ。
    voice "ch14_k_040"
    k "I wouldn't suggest it if I couldn't. I'm Kirche the Ardent, after all.{#ch14_k_040}"

    menu:
        "Got it{#ch14_1_c_594_1}":
            jump ch14_1_scene_595
        "Let's get away together{#ch14_1_c_594_2}":
            jump ch14_1_scene_596
        "Being ardent won't make water boil{#ch14_1_c_594_3}":
            jump ch14_1_scene_597

label ch14_1_scene_595:

    # [BGM      bgm      play=+27]

    # [EVENT_CG event    image=+248, level=80]
    $ dissolve_fx("s_k_fight", type="cg", new_music="t26")
    # サイト：分かった。
    voice "ch14_s_053"
    s "Got it. Then I'll go get Louise…{#ch14_s_053}"

    # キュルケ：気をつけてね、ダーリン。
    voice "ch14_k_041"
    k "Be careful, darling. As soon as you find Louise and the others, strike back!{#ch14_k_041}"
    $ tndl(30)

    # サイト：もちろん。
    voice "ch14_s_054"
    s "Of course. You be careful too, Kirche!{#ch14_s_054}"

    # → next scene 598
    jump ch14_1_scene_598

label ch14_1_scene_596:

    # [BGM      bgm      play=+27]

    # [EVENT_CG event    image=+248, level=80]
    $ dissolve_fx("s_k_fight", type="cg", new_music="t26")
    # サイト：キュルケ、１人で敵を引きつけるのか？
    voice "ch14_s_055"
    s "Kirche, you're going to lure them all away by yourself? That's too dangerous!{#ch14_s_055}"

    # キュルケ：うふふ、あたしを誰だと思ってるの？  [voice 3733]
    voice "ch14_k_042"
    k "Hehe, who do you think I am?{#ch14_k_042}"
    $ tndl(-30)

    # サイト：……。  [voice 12958]
    voice "ch14_s_056"
    s "…{#ch14_s_056}"

    # キュルケ：ダーリン、お願い。
    voice "ch14_k_043"
    k "Darling, please. Just listen to me for now."

    # キュルケ：大丈夫。
    voice "ch14_k_044"
    k "Don't worry. Once you're back with Louise and the others, strike back right away."

    # サイト：分かった。
    voice "ch14_s_057"
    s "Got it. You be careful too, Kirche."

    # → next scene 598
    jump ch14_1_scene_598

label ch14_1_scene_597:

    # [BGM      bgm      play=+27]

    # [EVENT_CG event    image=+248, level=80]
    $ dissolve_fx("s_k_fight", type="cg", new_music="t26")
    # サイト：微熱だと水が蒸発しないだろ。  [voice 12960]
    voice "ch14_s_058"
    s "Being ardent won't make the water boil, you know.{#ch14_s_058}"

    # キュルケ：もう、ダーリン。
    voice "ch14_k_045"
    k "Oh, darling, don't split hairs. I wouldn't promise something I couldn't do.{#ch14_k_045}"

    # キュルケ：ダーリン、お願い。
    voice "ch14_k_046"
    k "Darling, please. Just listen to me for now."

    # キュルケ：大丈夫。
    voice "ch14_k_047"
    k "Don't worry. Once you're back with Louise and the others, strike back right away."

    # サイト：分かった。
    voice "ch14_s_059"
    s "Got it. You be careful too, Kirche."

    # → next scene 598
    jump ch14_1_scene_598

label ch14_1_scene_598:

    # [BGM      bgm      play=+27]

    # [EVENT_CG event    image=+248, level=80]
    $ dissolve_fx("s_k_fight", type="cg", new_music="t26")
    pause(2.0)
    # [SPRITE   lay11    hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：大丈夫よ、ダーリン。
    $ show_sprites(("k 4",))
    voice "ch14_k_048"
    k "It's fine, darling. It'll work.{#ch14_k_048}"

    # [SPRITE   lay6     image=+746, level=160, dir=3A]
    # キュルケ：本当の『火』の魔法がどんなものか、
    $ show_sprites(("k 7 angry",))
    voice "ch14_k_049"
    k "Now let Kirche the Ardent show you what real fire magic looks like!{#ch14_k_049}"

    play sound sfx_0095
    # [BG       stage    vibrate=21]
    # [EVENT_CG event    vibrate=21]
    # [SPRITE   lay20    vibrate=21]
    # [SPRITE   lay11    vibrate=21]
    # [SPRITE   lay5     vibrate=21]
    # [SPRITE   lay6     vibrate=21]
    # [VIBRATE vibrate(3)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    hide, reset]
    # [SPRITE   lay20    hide, reset]
    # [SPRITE   lay11    hide, reset]
    # [SPRITE   lay5     hide, reset]
    # [SPRITE   lay6     reset]
    # [SPRITE   lay6     hide]
    # [BG       stage    image=+2, level=200]
    $ fade_fx("white")
    # [TRANS trans("crossfade", 1000)]
    # 魔導士：くっ！

    voice "ch14_mage_004"
    mage "Gah! Where'd all this steam come from!?{#ch14_mage_004}"

    # ウェザリー：馬鹿者！
    voice "ch14_w_010"
    w "Fool! Calm down!{#ch14_w_010}"

    # [SPRITE   lay20    hide]
    # [SPRITE   lay11    hide]
    # [BG       stage    hide]
    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay6     image=+680, level=160, dir=1A]
    # キュルケ：ダーリン、今よ！！  [voice 3741]
    $ show_sprites(("k 1 angry",))
    voice "ch14_k_050"
    k "Darling, now!!{#ch14_k_050}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：分かった！  [voice 12962]
    $ show_sprites(("s 2 angry",))
    voice "ch14_s_060"
    s "Got it!{#ch14_s_060}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 599 (часть 3); прямой переход в ch14_2 зациклил бы 593–598
    jump ch14_3

    # ==== КОНЕЦ ЧАСТИ 1 ====
    jump ch14_2
    return

