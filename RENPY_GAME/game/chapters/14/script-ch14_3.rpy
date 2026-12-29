# Глава 14, часть 3 (сцены 599–608): возвращение, спасение Кирке, «братишка».
# Источник: ps2_source/chapters/chapter_15_私のお兄ちゃん.txt (SCENE 599-608).

label ch14_3:
    $ show_sprites(None)

    # → next scene 599
    jump ch14_3_scene_599

default ch14_3_map599_seen = set()

label ch14_3_scene_599:

    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(1.0)
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+28]
    $ play_bgm("t27", fadein=1.0)
    # サイト：（追っ手を振り切った俺は、
    th "I shook off the pursuers and somehow made it back to the inn…{#ch14_s_076}"

    # サイト：おい、ルイズ！
    voice "ch14_s_077"
    s "Hey, Louise! Open up! Louise!!{#ch14_s_077}"

    # [SPRITE   lay5     hide]
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay1     image=+324, level=160, dir=1C]
    # ルイズ：誰？
    $ show_sprites(("l 4",))
    voice "ch14_l_006"
    l "Who is it? Saito?{#ch14_l_006}"

    # [SPRITE   lay1     x=-96, y=0]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：や、やぁ……。  [voice 12964]
    $ show_sprites(("l 4", "s 4 sad"))
    voice "ch14_s_078"
    s "Y-Yeah…{#ch14_s_078}"

    # [SPRITE   lay1     image=+330, level=160, dir=1C]
    # ルイズ：サ、サイト！？
    $ show_sprites(("l 4 sad", "s 4 sad"))
    voice "ch14_l_007"
    l "S-Saito!? Wh-What happened? You're a mess!{#ch14_l_007}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay2     image=+548, level=160, dir=2C]
    # シエスタ：きゃあっ！
    $ show_sprites(("si 6 angry", "s 4 sad"))
    voice "ch14_si_001"
    si "Eek! Saito-san, hold on!{#ch14_si_001}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay3     image=+880, level=160, dir=1C]
    # モンモランシー：ええっ！？
    $ show_sprites(("m 3 sad", "s 4 sad"))
    voice "ch14_m_001"
    m "Eh!? A-Are you all right!?{#ch14_m_001}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：俺は大丈夫……。
    $ show_sprites(("m 3 sad", "s 2 sad"))
    voice "ch14_s_079"
    s "I'm fine… Hurry, we have to get to K-Kirche!{#ch14_s_079}"

    # [SPRITE   lay3     hide]
    # [SPRITE   lay1     image=+324, level=160, dir=1C]
    # ルイズ：キュルケの元？
    $ show_sprites(("l 4", "s 2 sad"))
    voice "ch14_l_008"
    l "To Kirche? What happened, Saito!{#ch14_l_008}"

    # サイト：巡回の途中で、ウェザリーの罠に
    voice "ch14_s_080"
    s "We walked into Weatherby's trap during the patrol.{#ch14_s_080}"

    # [SPRITE   lay1     image=+328, level=160, dir=1C]
    # ルイズ：ちょっと、ウェザリーの罠……って
    $ show_sprites(("l 4 angry", "s 2 sad"))
    voice "ch14_l_009"
    l "Wait, Weatherby's trap—what do you mean!?{#ch14_l_009}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：俺達が追っていた爆弾使いの裏には
    $ show_sprites(("l 4 angry", "s 2 angry"))
    voice "ch14_s_081"
    s "Weatherby was involved with the bomber we've been after.{#ch14_s_081}"

    # ルイズ：な、なんですって！？  [voice 7013]
    voice "ch14_l_010"
    l "W-What!?{#ch14_l_010}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：キュルケはそれに気づいたらしく、
    $ show_sprites(("l 4 angry", "s 2 sad"))
    voice "ch14_s_082"
    s "Kirche must have figured it out. We were tailing Weatherby, but… they spotted us and led us into a trap…{#ch14_s_082}"

    # [SPRITE   lay1     image=+324, level=160, dir=1C]
    # ルイズ：……。  [voice 7014]
    $ show_sprites(("l 4", "s 2 sad"))
    voice "ch14_l_011"
    l "…{#ch14_l_011}"

    # [SPRITE   lay1     image=+328, level=160, dir=1C]
    # ルイズ：なんで、そんな重要なこと、
    $ show_sprites(("l 4 angry", "s 2 sad"))
    voice "ch14_l_012"
    l "Why didn't you tell us something so important? We could have done something!{#ch14_l_012}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：それは後で説明する！
    $ show_sprites(("l 4 angry", "s 2 angry"))
    voice "ch14_s_083"
    s "I'll explain later! We need to get to Kirche now… Ugh…{#ch14_s_083}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay3     image=+878, level=160, dir=1C]
    # モンモランシー：暴れないで！
    $ show_sprites(("m 3 angry", "s 2 angry"))
    voice "ch14_m_002"
    m "Hold still! The healing spell won't work as well if you keep moving.{#ch14_m_002}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：頼む、ルイズ。
    $ show_sprites(("m 3 angry", "s 2 sad"))
    voice "ch14_s_084"
    s "Please, Louise. Save Kirche!{#ch14_s_084}"

    # [SPRITE   lay3     hide]
    # [SPRITE   lay1     image=+324, level=160, dir=1C]
    # ルイズ：もう……。
    $ show_sprites(("l 4", "s 2 sad"))
    voice "ch14_l_013"
    l "Oh, honestly… You don't have to ask! Come on, everyone!{#ch14_l_013}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+610, level=160, dir=1C]
    # タバサ：うん。  [voice 15779]
    $ show_sprites(("l 4", "t 3"))
    voice "ch14_t_001"
    t "Mm."

    # [SPRITE   lay1     image=+330, level=160, dir=1C]
    # ルイズ：まったくキュルケったら、
    $ show_sprites(("l 4 sad", "t 3"))
    voice "ch14_l_014"
    l "Honestly, Kirche, what were you thinking…?{#ch14_l_014}"

    # [SPRITE   lay1     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：（急がないと……。
    $ show_sprites(("s 2 sad",))
    th "Hurry… Kirche…{#ch14_s_085}"

    # 【移動】廊下/表通り/裏通り/城前 → 600/601/602/603 → extra 1489/1490/1491/1492
    # (пустые стабы 600–603 из источника сохранены как узлы перехода)
    $ ch14_3_map599_seen = set()

label ch14_3_map599:
    if len(ch14_3_map599_seen) >= 4:
        jump ch14_3_scene_604
    $ show_sprites(None)
    $ sprite_choice([
        {"sprite": "si 1", "text": "Corridor", "target": "ch14_4_scene_1489", "jump": True},
        {"sprite": "t 1", "text": "The main street", "target": "ch14_4_scene_1490", "jump": True},
        {"sprite": "g 1", "text": "The back alley", "target": "ch14_4_scene_1491", "jump": True},
        {"text": "In front of the castle", "target": "ch14_4_scene_1492", "jump": True},
    ], music="t26", background="images/bg/room_bed_night.webp", visited=ch14_3_map599_seen)

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
label ch14_3_scene_600:

    # [BG       stage    image=+43, hide, level=10]
    $ fade_fx("room_bed_night", new_music="t27")
    # [BGM      bgm      play=+28]

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # → next scene 1489
    jump ch14_4_scene_1489

label ch14_3_scene_601:

    # [BG       stage    image=+43, hide, level=10]
    $ fade_fx("room_bed_night", new_music="t27")
    # [BGM      bgm      play=+28]

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # → next scene 1490
    jump ch14_4_scene_1490

label ch14_3_scene_602:

    # [BG       stage    image=+43, hide, level=10]
    $ fade_fx("room_bed_night", new_music="t27")
    # [BGM      bgm      play=+28]

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # → next scene 1491
    jump ch14_4_scene_1491

label ch14_3_scene_603:

    # [BG       stage    image=+43, hide, level=10]
    $ fade_fx("room_bed_night", new_music="t27")
    # [BGM      bgm      play=+28]

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # → next scene 1492
    jump ch14_4_scene_1492

label ch14_3_scene_604:

    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night", new_music="t27")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+28]

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：くそっ、キュルケ、
    $ show_sprites(("s 2 angry",))
    voice "ch14_s_086"
    s "Damn it, Kirche, where did you go!?{#ch14_s_086}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay7     image=+966, level=160, dir=1B]
    # ハルナ：平賀くーんっ！
    $ show_sprites(("ha 2 angry", "s 2 angry"))
    voice "ch14_ha_001"
    ha "Hiraga-kuuun! It's Kirche-san!{#ch14_ha_001}"

    # サイト：見つかったのかっ！？
    voice "ch14_s_087"
    s "You found her!? Is she all right!?{#ch14_s_087}"

    # [SPRITE   lay7     image=+968, level=160, dir=1B]
    # ハルナ：道に倒れていたの。
    $ show_sprites(("ha 2 sad", "s 2 angry"))
    voice "ch14_ha_002"
    ha "She was lying in the road. Badly hurt, but it looks like her life isn't in danger…{#ch14_ha_002}"

    # サイト：くそっ！
    voice "ch14_s_088"
    s "Damn! I should have been with her!{#ch14_s_088}"

    # [SPRITE   lay7     image=+966, level=160, dir=1B]
    # ハルナ：あ、平賀くん、待って！  [voice 2450]
    $ show_sprites(("ha 2 angry", "s 2 angry"))
    voice "ch14_ha_003"
    ha "Ah, Hiraga-kun, wait!{#ch14_ha_003}"

    # [SPRITE   lay3     x=304, y=416]
    # [SPRITE   lay1     x=304, y=416]
    # [SPRITE   lay7     hide]
    # [SPRITE   lay2     x=304, y=416]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     x=304, y=416]
    # [LAYER    lay0     x=304, y=416]
    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night")
    # [TRANS trans("crossfade", 1000)]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+251, level=80]
    $ dissolve_fx("k_wounded", type="cg", hide=True)
    # [TRANS trans("crossfade", 1000)]
    # サイト：キュルケ！

    voice "ch14_s_089"
    s "Kirche! Kirche, are you all right!?{#ch14_s_089}"

    # ルイズ：安心して。
    voice "ch14_l_015"
    l "Relax. She's breathing. No broken bones, it seems.{#ch14_l_015}"

    # モンモランシー：いま治癒をしてるから、静かにして。  [voice 4126]
    voice "ch14_m_003"
    m "I'm healing her now, so be quiet.{#ch14_m_003}"

    # サイト：良かった。  [voice 12975]
    voice "ch14_s_090"
    s "Thank goodness.{#ch14_s_090}"

    # モンモランシー：ふう。
    voice "ch14_m_004"
    m "Whew. I've healed her enough for us to move her now.{#ch14_m_004}"

    # モンモランシー：あとは宿につれていって、安静にしないと……。  [voice 4128]
    voice "ch14_m_005"
    m "Now we need to take her back to the inn and let her rest…{#ch14_m_005}"

    # キュルケ：んっ……。  [voice 3742]
    voice "ch14_k_071"
    k "Mm…{#ch14_k_071}"

    # サイト：キュルケ！
    voice "ch14_s_091"
    s "Kirche! You're awake?{#ch14_s_091}"

    # モンモランシー：だめよ！
    voice "ch14_m_006"
    m "No! Don't shake her…!{#ch14_m_006}"

    # [SPRITE   lay3     hide]
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：……。
    k "…{#ch14_k_072}"

    # [SPRITE   lay6     x=-96, y=0]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：……キュルケ？  [voice 12977]
    $ show_sprites(("k 1 sad", "s 2 sad"))
    voice "ch14_s_092"
    s "…Kirche?{#ch14_s_092}"

    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：……？  [voice 3743]
    voice "ch14_k_073"
    k "…?{#ch14_k_073}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # タバサ：……？  [voice 15780]
    $ show_sprites(("k 1 sad", "t 1 sad"))
    voice "ch14_t_002"
    t "…?{#ch14_t_002}"

    # [SPRITE   lay6     image=+715, level=160, dir=2A]
    # キュルケ：……？  [voice 3744]
    $ show_sprites(("k 4 sad", "t 1 sad"))
    voice "ch14_k_074"
    k "…?{#ch14_k_074}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：……な、なんだよ。
    $ show_sprites(("k 4 sad", "s 4 sad"))
    voice "ch14_s_093"
    s "…What's going on? Hey, Kirche, what's wrong with you?{#ch14_s_093}"

    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：……。
    k "…{#ch14_k_075}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：ギーシュと春奈が倒れてるキュルケを
    $ show_sprites(("k 1 sad", "s 2"))
    voice "ch14_s_094"
    s "Guiche and Haruna found you lying in the road, Kirche. Montmorency healed you.{#ch14_s_094}"

    # [SPRITE   lay5     image=+403, level=160, dir=1B]
    # サイト：さぁ、後は宿に戻って安静にしてようぜ。  [voice 12980]
    $ show_sprites(("k 1 sad", "s 2 happy"))
    voice "ch14_s_095"
    s "Come on, let's get back to the inn and rest.{#ch14_s_095}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：……。
    k "…{#ch14_k_076}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：おい、キュルケ、大丈夫か？
    $ show_sprites(("k 1", "s 2"))
    voice "ch14_s_096"
    s "Hey, Kirche, are you all right? Do you know me?{#ch14_s_096}"

    # [SPRITE   lay6     image=+717, level=160, dir=2A]
    # キュルケ：おにいちゃん。  [voice 3745]
    $ show_sprites(("k 4 shy", "s 2"))
    voice "ch14_k_077"
    k "Big brother."

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：へっ？  [voice 12982]
    $ show_sprites(("k 4 shy", "s 4 sad"))
    voice "ch14_s_097"
    s "Huh?{#ch14_s_097}"

    # [BGM      bgm      stop=1000]

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+252, level=80]
    $ dissolve_fx("k_cute", type="cg", new_music="t29", restart_music=True, hide=True)
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+30]

    # キュルケ：おにいちゃ～～ん！  [voice 3746]

    voice "ch14_k_078"
    k "Big broooother!{#ch14_k_078}"

    # [VIBRATE vibrate(1)]
    $ shake_fx(duration=0.8)
    # サイト：う、うわぁっ！
    voice "ch14_s_098"
    s "W-Whoa! Don't hug me all of a sudden!{#ch14_s_098}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：お？  [voice 7019]
    $ show_sprites(("l 1 sad",))
    voice "ch14_l_016"
    l "B…?{#ch14_l_016}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # シエスタ：にい？  [voice 15070]
    $ show_sprites(("si 1 sad",))
    voice "ch14_si_002"
    si "Big…?{#ch14_si_002}"

    # [SPRITE   lay2     hide]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # タバサ：ちゃん。  [voice 15781]
    $ show_sprites(("t 1 sad",))
    voice "ch14_t_003"
    t "Brother.{#ch14_t_003}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay1     image=+307, level=140, dir=1A]
    # ルイズ：な、なによそれはぁぁっ？  [voice 7020]
    $ show_sprites(("l 1 angry",))
    voice "ch14_l_017"
    l "W-What was that!?{#ch14_l_017}"

    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+252, level=80]
    $ dissolve_fx("k_cute", type="cg", hide=True)
    # [TRANS trans("crossfade", 1000)]
    # ルイズ：ほら、キュルケ。

    voice "ch14_l_018"
    l "Come on, Kirche, that's enough. It's not funny!{#ch14_l_018}"

    # [EVENT_CG event    image=+253, level=80]
    $ dissolve_fx("k_cute_2", type="cg")
    # キュルケ：うる……。  [voice 3747]
    voice "ch14_k_079"
    k "Sniff…{#ch14_k_079}"

    # ルイズ：な、何よ。
    voice "ch14_l_019"
    l "What? Even if you cry, I won't forgive you.{#ch14_l_019}"

    # ルイズ：第一、わたしに黙ってウェザリーを
    voice "ch14_l_020"
    l "Besides, chasing Weatherby without telling me is how you ended up like this…{#ch14_l_020}"

    # キュルケ：おにいちゃん。
    voice "ch14_k_080"
    k "Big brother, she scares me…{#ch14_k_080}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：お、おい、キュルケ。
    $ show_sprites(("s 4 sad",))
    voice "ch14_s_099"
    s "H-Hey, Kirche. Don't cling to my back.{#ch14_s_099}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：サイト！
    $ show_sprites(("l 1 angry", "s 4 sad"))
    voice "ch14_l_021"
    l "Saito! Since when are you Kirche's big brother!?{#ch14_l_021}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：お、俺は知らん！
    $ show_sprites(("l 1 angry", "s 2 angry"))
    voice "ch14_s_100"
    s "I-I don't know! I don't know anything!{#ch14_s_100}"

    # ルイズ：じゃあそのバカ犬に抱きついてる
    voice "ch14_l_022"
    l "Then why's Kirche clinging to you, you stupid dog!?{#ch14_l_022}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # シエスタ：説明してくださいますよね？  [voice 15071]
    $ show_sprites(("si 1 sad", "s 2 angry"))
    voice "ch14_si_003"
    si "You'll explain, won't you?{#ch14_si_003}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：せ、説明って……。  [voice 12986]
    $ show_sprites(("si 1 sad", "s 4 sad"))
    voice "ch14_s_101"
    s "E-Explain what…{#ch14_s_101}"

    menu:
        "Apparently Kirche's my little sister{#ch14_3_c_604_1}":
            jump ch14_3_scene_605
        "It must be a mistake{#ch14_3_c_604_2}":
            jump ch14_3_scene_606
        "Maybe you all misheard?{#ch14_3_c_604_3}":
            jump ch14_3_scene_607

label ch14_3_scene_605:

    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # [BGM      bgm      play=+30]

    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night", new_music="t29")
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：キ、キュルケは俺の妹だったらしい……。  [voice 12987]
    $ show_sprites(("si 1 sad", "s 2 sad"))
    voice "ch14_s_102"
    s "A-Apparently Kirche's my little sister…{#ch14_s_102}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay6     image=+717, level=160, dir=2A]
    # キュルケ：おにいちゃんうれしい。  [voice 3749]
    $ show_sprites(("k 4 shy", "s 2 sad"))
    voice "ch14_k_081"
    k "Big brother, I'm happy.{#ch14_k_081}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：そんなわけあるはずないでしょ！  [voice 7026]
    $ show_sprites(("l 1 angry", "s 2 sad"))
    voice "ch14_l_023"
    l "That can't be true!{#ch14_l_023}"
    $ tndl(-30)

    # → next scene 608
    jump ch14_3_scene_608

label ch14_3_scene_606:

    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # [BGM      bgm      play=+30]

    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night", new_music="t29")
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：な、なにかの間違いだ！
    $ show_sprites(("si 1 sad", "s 2 angry"))
    voice "ch14_s_103"
    s "Th-There's been some mistake! Kirche can't be my little sister!{#ch14_s_103}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：そんなことは分かってるわよ！  [voice 7027]
    $ show_sprites(("l 1 angry", "s 2 angry"))
    voice "ch14_l_024"
    l "We know that!{#ch14_l_024}"
    $ tndl(30)

    # [SPRITE   lay1     hide]
    # [SPRITE   lay2     image=+493, level=160, dir=1A]
    # シエスタ：それでは、女の子にお兄ちゃんと
    $ show_sprites(("si 1 angry", "s 2 angry"))
    voice "ch14_si_004"
    si "Then it's a game where you make a girl call you 'big brother'?{#ch14_si_004}"

    # [SPRITE   lay2     image=+497, level=160, dir=1A]
    # シエスタ：だったら、わたしに言ってくれれば
    $ show_sprites(("si 1 shy", "s 2 angry"))
    voice "ch14_si_005"
    si "If so, you could have told me. I'd call you 'big brother' anytime…{#ch14_si_005}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：ま、待て！
    $ show_sprites(("si 1 shy", "s 4 sad"))
    voice "ch14_s_104"
    s "W-Wait! I'm not into the whole little sister thing!{#ch14_s_104}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：今キュルケに、グッと来てるのは
    $ show_sprites(("si 1 shy", "s 2 angry"))
    voice "ch14_s_105"
    s "I'm just imagining that Kirche's making my heart skip a beat!{#ch14_s_105}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # → next scene 608
    jump ch14_3_scene_608

label ch14_3_scene_607:

    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # [BGM      bgm      play=+30]

    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night", new_music="t29")
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：みんなの聞き間違いだよ。  [voice 12991]
    $ show_sprites(("si 1 sad", "s 2 sad"))
    voice "ch14_s_106"
    s "You all misheard.{#ch14_s_106}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+252, level=80]
    $ dissolve_fx("k_cute", type="cg", hide=True)
    # [TRANS trans("crossfade", 1000)]
    # キュルケ：おにいちゃん。

    voice "ch14_k_082"
    k "Big brother. Big brother.{#ch14_k_082}"

    # サイト：は、はうっ。
    voice "ch14_s_107"
    s "U-Ugh. Kirche, when you call me that with such innocent eyes…{#ch14_s_107}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # ルイズ：うふふ……。
    $ show_sprites(("l 3 angry", "s 2 sad"))
    voice "ch14_l_025"
    l "Hehe… Sounds like you heard her loud and clear, Saito.{#ch14_l_025}"

    # サイト：はうう。
    voice "ch14_s_108"
    s "Ugh… So I wasn't hearing things after all!{#ch14_s_108}"

    # → next scene 608
    jump ch14_3_scene_608

label ch14_3_scene_608:

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [BGM      bgm      play=+30]

    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night", new_music="t29")
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：ま、待てルイズ。
    $ show_sprites(("l 1 angry", "s 2 sad"))
    voice "ch14_s_109"
    s "Wait, Louise. I don't understand any of this either.{#ch14_s_109}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：あくまでごまかす気なのね……。  [voice 7029]
    voice "ch14_l_026"
    l "You're just trying to dodge the question…{#ch14_l_026}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：ひ、ひぃっっっ！  [voice 12995]
    $ show_sprites(("l 1 angry", "s 2 angry"))
    voice "ch14_s_110"
    s "E-Eek!{#ch14_s_110}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay3     image=+856, level=160, dir=1A]
    # モンモランシー：いいかげんにしなさい！
    $ show_sprites(("m 1 angry",))
    voice "ch14_m_007"
    m "Stop it, you two!{#ch14_m_007}"

    # [SPRITE   lay3     image=+889, level=160, dir=2A]
    # モンモランシー：よく分からないけど、
    $ show_sprites(("m 4 angry",))
    voice "ch14_m_008"
    m "I don't understand either, but Kirche is frightened, isn't she!?{#ch14_m_008}"

    # [SPRITE   lay3     x=224, y=0]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：そうそう。  [voice 15782]
    $ show_sprites(("t 1", "m 4 angry"))
    voice "ch14_t_004"
    t "That's right.{#ch14_t_004}"

    # [SPRITE   lay3     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：……。  [voice 3751]
    $ show_sprites(("k 1 sad",))
    voice "ch14_k_083"
    k "…{#ch14_k_083}"

    # [SPRITE   lay6     x=224, y=0]
    # [LAYER    lay0     image=+590, level=160, dir=1A]
    # タバサ：よしよし。  [voice 15783]
    $ show_sprites(("t 1 happy", "k 1 sad"))
    voice "ch14_t_005"
    t "There, there.{#ch14_t_005}"

    # [SPRITE   lay6     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：な、なによ。
    $ show_sprites(("l 1 angry",))
    voice "ch14_l_027"
    l "W-What is this? It's like I'm the bad one…{#ch14_l_027}"

    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+253, level=80]
    $ dissolve_fx("k_cute_2", type="cg", hide=True)
    # [TRANS trans("crossfade", 1000)]
    # キュルケ：お、おにいちゃんをいじめないで……。  [voice 3752]

    voice "ch14_k_084"
    k "D-Don't pick on my big brother…{#ch14_k_084}"

    # ルイズ：……うっ。  [voice 7031]
    voice "ch14_l_028"
    l "…Ugh.{#ch14_l_028}"

    # サイト：……な、なあ、モンモン。
    voice "ch14_s_111"
    s "…Say, Montmon. What's wrong with Kirche?{#ch14_s_111}"

    # モンモランシー：い、いま調べるからちょっと待って！  [voice 4132]
    voice "ch14_m_009"
    m "I-I'm checking now, wait a moment!{#ch14_m_009}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay3     hide]
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # → next scene 609
    jump ch14_4
