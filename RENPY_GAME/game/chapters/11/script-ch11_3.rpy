# Глава 11, часть 3 (сцены 478-499): «ハルナの決意» — продолжение.
# Источник: ps2_source/chapters/chapter_12_ハルナの決意.txt (SCENE 478-499).
# Точные аргументы: ps2_source/events_full/chapter_12_ハルナの決意.txt.
# EN-база в сценарии; JA/RU — в game/tl/{japanese,russian}/ch11_3_*.rpy.
# Голоса: нумерация ch11_<spk>_<NNN> продолжает части 1-2 (общая нумерация главы).

label ch11_3:
    $ show_sprites(None)

label ch11_3_scene_478:

    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room", new_music="t28")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [BGM      bgm      play=+29]

    # ルイズ：……行っちゃったわね。  [voice 7172]
    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch11_l_014"
    l "…She's gone.{#ch11_l_014}"

    # サイト：ああ、行っちゃったな。  [voice 13251]
    voice "ch11_s_041"
    s "Yeah, she's gone.{#ch11_s_041}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：短い付き合いだったはずなのに……。
    $ show_sprites(("l 1 sad", "s 1 sad"))
    voice "ch11_l_015"
    l "We didn't know her for long… but I miss her already.{#ch11_l_015}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # シエスタ：いまごろ、どのあたりでしょうね？
    $ show_sprites(("l 1 sad", "si 1 sad"))
    voice "ch11_si_017"
    si "I wonder how far she's gotten by now. They'll be based in Tristania for a while, won't they?{#ch11_si_017}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay6     image=+715, level=160, dir=2A]
    # キュルケ：……。
    k "…{#ch11_k_007}"

    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：あ～～なんか肩こっちゃった。
    $ show_sprites(("l 1 sad", "k 4 happy"))
    voice "ch11_k_008"
    k "Ah, my shoulders are so stiff! Must be all this gloomy talk. It's just not my style.{#ch11_k_008}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：むっ、なによ。
    $ show_sprites(("l 1 angry", "k 4 happy"))
    voice "ch11_l_016"
    l "Hmph! What's with that attitude?!{#ch11_l_016}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：というわけで、しばらくお休みをとるわね。  [voice 3820]
    $ show_sprites(("l 1 angry", "k 1"))
    voice "ch11_k_009"
    k "So, I'll be taking some time off.{#ch11_k_009}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：へ？  [voice 7175]
    $ show_sprites(("l 3 angry", "k 1"))
    voice "ch11_l_017"
    l "Huh?{#ch11_l_017}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：ち、ちょっと正気！？
    $ show_sprites(("l 1 angry", "k 1"))
    voice "ch11_l_018"
    l "W-wait, have you lost your mind?! You can't just decide that on your own!{#ch11_l_018}"

    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：女王陛下のお手伝いや舞台やらで
    $ show_sprites(("l 1 angry", "k 1 sad"))
    voice "ch11_k_010"
    k "Between helping Her Majesty and putting on a play, I'm worn out…{#ch11_k_010}"

    # [SPRITE   lay1     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：わたしも休む。  [voice 15799]
    $ show_sprites(("t 1", "k 1 sad"))
    voice "ch11_t_002"
    t "I'm taking time off too.{#ch11_t_002}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：え、ええっ！？  [voice 13252]
    $ show_sprites(("t 1", "s 1 angry"))
    voice "ch11_s_042"
    s "W-what?!{#ch11_s_042}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：ち、ちょっと待ちなさい！
    $ show_sprites(("l 3 angry", "s 1 angry"))
    voice "ch11_l_019"
    l "H-hold on! We still haven't caught the bomber! I won't let you two do as you please!{#ch11_l_019}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：……。  [voice 13253]
    $ show_sprites(("l 3 angry", "s 1 sad"))
    voice "ch11_s_043"
    s "…{#ch11_s_043}"

    menu:
        "Something's off.{#ch11_3_c_478_1}":
            jump ch11_3_scene_479
        "…It's going to be lonely.{#ch11_3_c_478_2}":
            jump ch11_3_scene_480
        "That's so irresponsible!{#ch11_3_c_478_3}":
            jump ch11_3_scene_481

label ch11_3_scene_479:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # [BGM      bgm      play=+29]

    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room", new_music="t28")
    # サイト：（なにか変だな？）
    $ show_sprites(("l 3 angry", "s 1 sad"))
    th "Something's off here…{#ch11_s_044}"

    # サイト：（２人とも、いい加減なことをする奴じゃ
    th "Neither of them would just shirk her duties…{#ch11_s_045}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：なあ、キュルケ……。  [voice 13254]
    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch11_s_046"
    s "Say, Kirche…{#ch11_s_046}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：分かっているわよ。
    $ show_sprites(("k 4 happy", "s 3 sad"))
    voice "ch11_k_011"
    k "I know, darling.{#ch11_k_011}"

    # [SPRITE   lay6     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：大丈夫。
    $ show_sprites(("t 1", "s 3 sad"))
    voice "ch11_t_003"
    t "It's fine. Leave it to me.{#ch11_t_003}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：……へ？
    $ show_sprites(("t 1", "s 1 sad"))
    voice "ch11_s_047"
    s "…Huh? What do you mean?{#ch11_s_047}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：ご、ご主人様を無視して話を
    $ show_sprites(("l 3 angry", "s 1 sad"))
    voice "ch11_l_020"
    l "D-don't you dare ignore your mistress while you chat away, you stupid dog!{#ch11_l_020}"
    $ tndl(-30)

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # → next scene 482
    jump ch11_3_scene_482

label ch11_3_scene_480:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # [BGM      bgm      play=+29]

    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room", new_music="t28")
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：春奈に続いて、キュルケとタバサまで
    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch11_s_048"
    s "First Haruna, and now Kirche and Tabitha are leaving too?{#ch11_s_048}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：寂しくなるなあ。  [voice 13257]
    $ show_sprites(("l 3 angry", "s 1 sad"))
    voice "ch11_s_049"
    s "It's gonna be lonely.{#ch11_s_049}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay2     image=+528, level=160, dir=2A]
    # シエスタ：そうですねぇ。  [voice 15136]
    $ show_sprites(("l 3 angry", "si 4 sad"))
    voice "ch11_si_018"
    si "It sure will.{#ch11_si_018}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：そ、そういう問題じゃないでしょ！  [voice 7179]
    $ show_sprites(("l 1", "si 4 sad"))
    voice "ch11_l_021"
    l "Th-that's not the point!{#ch11_l_021}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：な、なにを考えてるのよ！
    $ show_sprites(("l 1 angry", "si 4 sad"))
    voice "ch11_l_022"
    l "W-What are you thinking, you two?!{#ch11_l_022}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay2     hide]
    # → next scene 482
    jump ch11_3_scene_482

label ch11_3_scene_481:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # [BGM      bgm      play=+29]

    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room", new_music="t28")
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：そ、そんな無責任な！  [voice 13258]
    $ show_sprites(("l 3 angry", "s 1 angry"))
    voice "ch11_s_050"
    s "Th-that's so irresponsible!{#ch11_s_050}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：そうよそうよ！  [voice 7181]
    $ show_sprites(("l 1 angry", "s 1 angry"))
    voice "ch11_l_023"
    l "Exactly, exactly!{#ch11_l_023}"
    $ tndl(30)

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：後で分かる。  [voice 15801]
    $ show_sprites(("l 1 angry", "t 1"))
    voice "ch11_t_004"
    t "You'll understand later.{#ch11_t_004}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：分かるって、ど、どういう意味よ！  [voice 7182]
    $ show_sprites(("l 3 angry", "t 1"))
    voice "ch11_l_024"
    l "Understand? Wh-what's that supposed to mean?!{#ch11_l_024}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：まあまあ、単純まっすぐなのが
    $ show_sprites(("l 3 angry", "k 4 happy"))
    voice "ch11_k_012"
    k "Now, now, that's Louise for you—simple and straightforward…{#ch11_k_012}"

    # [SPRITE   lay1     hide]
    # → next scene 482
    jump ch11_3_scene_482

label ch11_3_scene_482:

    # [BGM      bgm      play=+29]

    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room", new_music="t28")
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：そういうわけだから。
    $ show_sprites(("t 1", "k 4 happy"))
    voice "ch11_k_013"
    k "Well, that settles it. See you, darling.{#ch11_k_013}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：なにがどうなってるんだよ。
    $ show_sprites(("l 1 angry", "s 1 angry"))
    voice "ch11_s_051"
    s "What the heck is going on? I don't get it at all!{#ch11_s_051}"

    # ルイズ：い、いいわよ！
    voice "ch11_l_025"
    l "F-fine! See if I care!{#ch11_l_025}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 483
    jump ch11_3_scene_483

label ch11_3_scene_483:

    # [BG       stage    image=+54, level=200]
    $ fade_fx("theatre_inside", new_music="t22")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay20    image=+1061, level=160, dir=1A]
    # [SPRITE   lay7     image=+951, level=160, dir=1A]
    # [BGM      bgm      play=+23]

    # ハルナ：劇場を出てからまだほとんどたってないのに。
    $ show_sprites(("w 1", "ha 1"))
    voice "ch11_ha_033"
    ha "It's barely been any time since we left the theater. And yet it feels so nostalgic—am I imagining it?{#ch11_ha_033}"

    # ウェザリー：……。
    w "…{#ch11_w_008}"

    # ウェザリー：任務、ご苦労だったわね。  [voice 16087]
    voice "ch11_w_009"
    w "You did well on the mission.{#ch11_w_009}"

    # [SPRITE   lay7     image=+957, level=160, dir=1A]
    # ハルナ：え？
    $ show_sprites(("w 1", "ha 1 sad"))
    voice "ch11_ha_034"
    ha "Eh? Mission? What do you mean?{#ch11_ha_034}"

    # [SPRITE   lay20    image=+1063, level=160, dir=1A]
    # ウェザリー：なるほど。
    $ show_sprites(("w 1 happy", "ha 1 sad"))
    voice "ch11_w_010"
    w "I see. It seems Akina hasn't awakened yet.{#ch11_w_010}"

    # ハルナ：アキナ？
    voice "ch11_ha_035"
    ha "Akina? But I'm Haruna.{#ch11_ha_035}"

    # ハルナ：ウェザリー、さん？  [voice 2593]
    voice "ch11_ha_036"
    ha "Weatherby-san?{#ch11_ha_036}"

    # [SPRITE   lay20    image=+1061, level=160, dir=1A]
    # ウェザリー：秘術が成功したのは嬉しいけれど、
    $ show_sprites(("w 1", "ha 1 sad"))
    voice "ch11_w_011"
    w "I'm pleased my secret art worked. Still, it can be a nuisance when it works a little too well.{#ch11_w_011}"

    # ハルナ：秘術？
    voice "ch11_ha_037"
    ha "Secret art? What do you mean by…?{#ch11_ha_037}"

    # [SPRITE   lay20    image=+1063, level=160, dir=1A]
    # ウェザリー：いいわ、教えてあげる。
    $ show_sprites(("w 1 happy", "ha 1 sad"))
    voice "ch11_w_012"
    w "Very well, I'll tell you. All that trouble with the bomber lately… That was all your doing.{#ch11_w_012}"

    # [SPRITE   lay7     image=+988, level=160, dir=2A]
    # ハルナ：な、なんですか！
    $ show_sprites(("w 1 happy", "ha 4 angry"))
    voice "ch11_ha_038"
    ha "Wh-what?! Where did that come from? Even if you're joking…{#ch11_ha_038}"

    # ウェザリー：ふふふ。
    voice "ch11_w_013"
    w "Heh heh. Whether you believe me or not is of no consequence.{#ch11_w_013}"

    # [SPRITE   lay20    image=+1061, level=160, dir=1A]
    # ウェザリー：大事なのは、我らの計画が、
    $ show_sprites(("w 1", "ha 4 angry"))
    voice "ch11_w_014"
    w "What matters is that our plan has advanced to the third stage thanks to your work.{#ch11_w_014}"

    # ウェザリー：最後にハルナ、あなたの意識を永遠に
    voice "ch11_w_015"
    w "One last thing, Haruna. Once I put your mind to sleep forever, the second stage will be complete.{#ch11_w_015}"

    # ウェザリー：不確定要因は、早く見切りをつけるに
    voice "ch11_w_016"
    w "The sooner we get rid of any loose ends, the better.{#ch11_w_016}"

    # ウェザリー：いままで、ご苦労様。
    voice "ch11_w_017"
    w "Thank you for everything. Rest well.{#ch11_w_017}"

    # ウェザリー：……。
    w "…{#ch11_w_018}"

    play sound sfx_0094
    # [SPRITE   lay7     image=+990, level=160, dir=2A]
    # ハルナ：（……な、なに……？
    $ show_sprites(("w 1", "ha 4 sad"))
    voice "ch11_ha_039"
    ha "…Wh-what's happening…? I'm… losing consciousness…{#ch11_ha_039}"

    # [SPRITE   lay7     image=+988, level=160, dir=2A]
    # ハルナ：いや、や、やめて！  [voice 2597]
    $ show_sprites(("w 1", "ha 4 angry"))
    voice "ch11_ha_040"
    ha "N-no, stop!{#ch11_ha_040}"

    # [SPRITE   lay20    image=+1065, level=160, dir=1A]
    # ウェザリー：な、何っ！？
    $ show_sprites(("w 1 angry", "ha 4 angry"))
    voice "ch11_w_019"
    w "What!? A mere commoner resisting my spell!?{#ch11_w_019}"

    # [SPRITE   lay7     image=+957, level=160, dir=1A]
    # ハルナ：ご、ごめんなさい！  [voice 2598]
    $ show_sprites(("w 1 angry", "ha 1 sad"))
    voice "ch11_ha_041"
    ha "I-I'm sorry!{#ch11_ha_041}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay20    x=64, y=0]
    # ウェザリー：待て！
    $ show_sprites(("w 1 angry",))
    voice "ch11_w_020"
    w "Wait! Haruna!{#ch11_w_020}"

    # ウェザリー：しまった、あのスピード！
    voice "ch11_w_021"
    w "Damn, she's fast! First she resists my spell, now this… Could Akina's powers be awakening?!{#ch11_w_021}"

    # ウェザリー：くっ、逃がさないわよ！  [voice 16099]
    voice "ch11_w_022"
    w "Tch, I won't let you get away!{#ch11_w_022}"

    # [SPRITE   lay20    hide]
    # [BG       stage    hide]
    # [BG       stage    image=+88, level=200]
    $ fade_fx("sky", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # null：………。  (no voice — пропущено по образцу ch11_2)
    th "……… …… …{#dupmerge_0023}"
    # [BG       stage    hide]
    # [BG       stage    image=+47, level=200]
    $ fade_fx("cafe_entrance")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay7     image=+957, level=160, dir=1A]
    # ハルナ：はぁ、はぁ、はぁ！  [voice 2599]
    $ show_sprites(("ha 1 sad",))
    voice "ch11_ha_042"
    ha "Haa, haa, haa!{#ch11_ha_042}"

    # ハルナ：（キュルケさんが言ってたのって
    voice "ch11_ha_043"
    ha "Is this what Kirche-san was talking about?{#ch11_ha_043}"

    # ハルナ：（助けて！
    voice "ch11_ha_044"
    ha "Help me, Hiraga-kun!{#ch11_ha_044}"

    window auto hide None
    stop se1
    # [BGM      bgm      stop=1000]
    $ dissolve_fx("black", duration=1.0, hide=True, stop_music=True)
    # [SPRITE   lay7     hide]
    # [BG       stage    hide]
    # 【移動】表通り → 1895; 裏通り → 1900; 街道 → 1905; 劇場 → 1910
    # (только events_full; sprite_choice вызывает лейбл через renpy.call → return)
    $ ch11_map483_seen = set()

default ch11_map483_seen = set()

label ch11_map483:
    if len(ch11_map483_seen) >= 4:
        jump ch11_3_scene_484
    $ show_sprites(None)
    $ sprite_choice([
        {"text": "Main street", "target": "ch11_x_1895"},
        {"text": "Back alley{#ch11_map_483_2}",  "target": "ch11_x_1900"},
        {"text": "Highway{#ch11_map_483_3}",     "target": "ch11_x_1905"},
        {"text": "Theater",     "target": "ch11_x_1910"},
    ], visited=ch11_map483_seen, music="t26", background="images/bg/cafe_entrance.webp")
    jump ch11_map483
label ch11_3_scene_484:

    # [BGM      bgm      play=+27]
    # [BG       stage    image=+88, level=200]
    $ fade_fx("sky", type="cg", new_music="t26")
    # [TRANS trans("crossfade", 1000)]
    # ハルナ：はぁはぁはぁ……。  [voice 2602]
    voice "ch11_ha_045"
    ha "Haa haa haa…"

    # ハルナ：はぁはぁはぁ……。  [voice 2603]
    voice "ch11_ha_046"
    ha "Haa haa haa…"

    # ハルナ：（動いて！
    voice "ch11_ha_047"
    ha "Come on, body… Move!{#ch11_ha_047}"

    # ハルナ：（動いて！
    voice "ch11_ha_048"
    ha "Move, legs… Move!{#ch11_ha_048}"

    # ハルナ：（動きなさい！
    voice "ch11_ha_049"
    ha "Come on, move! …Please, move!{#ch11_ha_049}"

    # [SPRITE   lay7     hide]
    # [BG       stage    hide]
    # null：………。  (no voice — пропущено по образцу ch11_2)
    th "……… …… …{#dupmerge_0023}"
    # [BG       stage    image=+47, level=200]
    $ fade_fx("cafe_entrance")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay7     image=+957, level=160, dir=1A]
    # ハルナ：はぁはぁ……。
    $ show_sprites(("ha 1 sad",))
    voice "ch11_ha_050"
    ha "Hah, hah… I should be far enough away now…{#ch11_ha_050}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BGM      bgm      play=+18]
    pause(1.0)
    $ play_bgm("t17", fadein=1.0, restart=True)
    # [SPRITE   lay7     hide]
    # [SPRITE   lay11    image=+1105, level=160, dir=1A]
    # [SPRITE   lay12    image=+1105, level=160, dir=1A]
    # [SPRITE   lay12    level=155]
    # [SPRITE   lay20    image=+1061, level=154, dir=1A]
    # [SPRITE   lay11    level=156]
    # ウェザリー：逃げ切れると思ったの？  [voice 16100]
    $ show_sprites(("mage", "w 1", "mage"))
    voice "ch11_w_023"
    w "Did you think you could get away?{#ch11_w_023}"

    # 魔導士：……。
    mage "…{#ch11_mage_002}"

    # 魔導士：……。
    mage "…{#ch11_mage_003}"

    # [SPRITE   lay11    hide]
    # [SPRITE   lay12    hide]
    # [SPRITE   lay20    hide]
    # [SPRITE   lay7     image=+955, level=157, dir=1A]
    # ハルナ：ウェザリーさん！  [voice 2608]
    $ show_sprites(("ha 1 angry",))
    voice "ch11_ha_051"
    ha "Weatherby-san!{#ch11_ha_051}"

    # [SPRITE   lay7     x=-96, y=0]
    # [SPRITE   lay20    image=+1061, level=154, dir=1A]
    # ウェザリー：手間をかけさせるものではない。  [voice 16101]
    $ show_sprites(("ha 1 angry", "w 1"))
    voice "ch11_w_024"
    w "I shouldn't have to go to this much trouble.{#ch11_w_024}"

    # [SPRITE   lay7     image=+957, level=157, dir=1A]
    # ハルナ：い、いやですっ！
    $ show_sprites(("ha 1 sad", "w 1"))
    voice "ch11_ha_052"
    ha "N-No! Please stop!{#ch11_ha_052}"

    # ウェザリー：さあ、眠りなさい。
    voice "ch11_w_025"
    w "Now, go to sleep. You must be exhausted. Rest.{#ch11_w_025}"

    # ウェザリー：大丈夫、目覚めた時には、
    voice "ch11_w_026"
    w "It's fine. When you wake, you'll be someone else. You'll even forget you were Haruna.{#ch11_w_026}"

    # [SPRITE   lay7     image=+955, level=157, dir=1A]
    # ハルナ：いっ、いやぁあぁぁーーーっ！  [voice 2610]
    $ show_sprites(("ha 1 angry", "w 1"))
    voice "ch11_ha_053"
    ha "N-Nooooooo!{#ch11_ha_053}"

    # [LAYER    white    image=+2, level=0]
    $ flash_fx(sprites=("w 1",), flash_timing=(1.0, 0.0, 1.0))
    # null：………。  (no voice — пропущено по образцу ch11_2)
    th "……… …… …{#dupmerge_0023}"
    # [SPRITE   lay12    hide]
    # [SPRITE   lay20    image=+1061, level=154, dir=1A]
    # [SPRITE   lay7     hide]
    # [SPRITE   lay11    hide]
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # ウェザリー：しかし、よく頑張ったものね。

    voice "ch11_w_027"
    w "Still, I'm impressed. You made it all this way with my people on your heels.{#ch11_w_027}"

    # [SPRITE   lay20    image=+1067, level=154, dir=1A]
    # ウェザリー：（もしかして、彼女にも伝説の力があるの？）  [voice 16105]
    $ show_sprites(("w 1 sad",))
    voice "ch11_w_028"
    w "Could she have the legendary power too?{#ch11_w_028}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay20    hide]
    # [BG       stage    hide]
    # → next scene 485
    jump ch11_3_scene_485

label ch11_3_scene_485:

    # [BG       stage    image=+88, level=200]
    $ fade_fx("sky", type="cg", new_music="t18")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+19]
    # サイト：（春奈に続いて、キュルケとタバサが
    th "It's been a few days since Haruna left the Academy, followed by Kirche and Tabitha…{#ch11_s_052}"

    # サイト：（なんというか、やっぱり……寂しいよな）
    th "I guess… I really do miss them.{#ch11_s_053}"

    # サイト：（ルイズもいつもに比べて元気がないみたいだ）
    th "Louise seems a bit down, too.{#ch11_s_054}"

    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：あ、サイトさん！
    $ show_sprites(("si 1",))
    voice "ch11_si_019"
    si "Ah, Saito-san! Just the person I wanted!{#ch11_si_019}"

    # [SPRITE   lay2     x=-96, y=0]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：あれ？
    $ show_sprites(("si 1", "s 1"))
    voice "ch11_s_055"
    s "Huh? Siesta, what's wrong?{#ch11_s_055}"

    # シエスタ：ハルナさんの忘れ物なんです。  [voice 15138]
    voice "ch11_si_020"
    si "Haruna-san left this behind.{#ch11_si_020}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：手帳？  [voice 13261]
    $ show_sprites(("si 1", "s 1 sad"))
    voice "ch11_s_056"
    s "A notebook?{#ch11_s_056}"

    menu:
        "Let's check inside.{#ch11_3_c_485_1}":
            jump ch11_3_scene_486
        "Should we return it?{#ch11_3_c_485_2}":
            jump ch11_3_scene_487
        "Maybe she doesn't need it?{#ch11_3_c_485_3}":
            jump ch11_3_scene_488

label ch11_3_scene_486:

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t18")
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：とりあえず、中を確認してみよう。  [voice 13262]
    $ show_sprites(("si 1", "s 1"))
    voice "ch11_s_057"
    s "First, let's take a look inside.{#ch11_s_057}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：あ、はい。  [voice 15139]
    voice "ch11_si_021"
    si "Ah, yes.{#ch11_si_021}"

    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # シエスタ：……でも、いいんですか？
    $ show_sprites(("si 1 sad", "s 1"))
    voice "ch11_si_022"
    si "…But should we? It's her private notebook.{#ch11_si_022}"

    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：き、貴重品かどうか確かめるんだよ！  [voice 13263]
    $ show_sprites(("si 1 sad", "s 1 angry"))
    voice "ch11_s_058"
    s "W-we're just checking to see if it's important!{#ch11_s_058}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # シエスタ：このノート、何が書いてあるんでしょう？
    $ show_sprites(("si 1 sad", "s 1"))
    voice "ch11_si_023"
    si "I wonder what it says. I can't make out a single word.{#ch11_si_023}"

    # サイト：俺達の国の文字だからな。
    voice "ch11_s_059"
    s "That's how we write back home. Your great-grandfather was from there too, Siesta. See how it looks like the writing on that gravestone?{#ch11_s_059}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：あ、そういわれてみれば……。  [voice 15142]
    $ show_sprites(("si 1", "s 1"))
    voice "ch11_si_024"
    si "Ah, now that you mention it…{#ch11_si_024}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：（春奈らしい几帳面な字だなあ）
    $ show_sprites(("si 1", "s 1 sad"))
    th "Such neat handwriting. That's Haruna for you.{#ch11_s_060}"

    # サイト：あれ？
    voice "ch11_s_061"
    s "Huh? What's this?{#ch11_s_061}"

    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：え？
    $ show_sprites(("si 1", "s 1 angry"))
    voice "ch11_s_062"
    s "Eh? Wh-What?{#ch11_s_062}"

    # → next scene 489
    jump ch11_3_scene_489

label ch11_3_scene_487:

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t18")
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：やっぱり届けたほうがいいのかな？  [voice 13267]
    $ show_sprites(("si 1", "s 1 sad"))
    voice "ch11_s_063"
    s "Maybe I really should return it after all?{#ch11_s_063}"

    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # シエスタ：そうですねぇ。
    $ show_sprites(("si 1 sad", "s 1 sad"))
    voice "ch11_si_025"
    si "I suppose so. If it's something precious, that is.{#ch11_si_025}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：あれ？
    $ show_sprites(("si 1 sad", "s 3 sad"))
    voice "ch11_s_064"
    s "Huh? What's this?{#ch11_s_064}"

    # サイト：（……写真？）
    th "…A photo?"

    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # サイト：……え？
    $ show_sprites(("si 1 sad", "s 3 angry"))
    voice "ch11_s_066"
    s "…Eh? Wh-What?{#ch11_s_066}"

    # → next scene 489
    jump ch11_3_scene_489

label ch11_3_scene_488:

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t18")
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：別にいらないんじゃないかな？  [voice 13270]
    $ show_sprites(("si 1", "s 1"))
    voice "ch11_s_067"
    s "Maybe she doesn't even need it?{#ch11_s_067}"

    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # シエスタ：そ、そうなんでしょうか？  [voice 15144]
    $ show_sprites(("si 1 sad", "s 1"))
    voice "ch11_si_026"
    si "R-Really?{#ch11_si_026}"

    # サイト：どうなんだろう？  [voice 13271]
    voice "ch11_s_068"
    s "Who knows?{#ch11_s_068}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：あれ？
    $ show_sprites(("si 1 sad", "s 1 sad"))
    voice "ch11_s_069"
    s "Huh? What's that sticking out?{#ch11_s_069}"

    # サイト：（……写真？）
    th "…A photo?"

    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：……って、え？
    $ show_sprites(("si 1 sad", "s 1 angry"))
    voice "ch11_s_071"
    s "…Wait, what? Wh-what?!{#ch11_s_071}"

    # → next scene 489
    jump ch11_3_scene_489

label ch11_3_scene_489:

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t18")
    # [BGM      bgm      stop=500]

    # [SPRITE   lay2     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+277, level=80]
    $ dissolve_fx("si_earth", type="cg", new_music="t21", restart_music=True, hide=True)
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+22]

    # サイト：（……俺の写真！？

    th "…A photo of me?! What's it doing in here…?{#ch11_s_072}"

    # シエスタ：どうしたんです？
    voice "ch11_si_027"
    si "What's wrong? Your face is bright red.{#ch11_si_027}"

    # シエスタ：わっ、なんです！？
    voice "ch11_si_028"
    si "Oh, what's this?! Look at all the detail in this drawing!{#ch11_si_028}"

    # シエスタ：しかも、サイトさんが描いてあるなんて。  [voice 15147]
    voice "ch11_si_029"
    si "And it's a picture of you, Saito-san!{#ch11_si_029}"

    # サイト：あはは。
    voice "ch11_s_073"
    s "Haha. So it is.{#ch11_s_073}"

    # シエスタ：こんな緻密な絵をどうやって
    voice "ch11_si_030"
    si "How could anyone draw in such detail?{#ch11_si_030}"

    # サイト：さ、さあ……。
    voice "ch11_s_074"
    s "W-Well… I'm no expert on art.{#ch11_s_074}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # シエスタ：殿方のこんな絵を持ち歩いている
    $ show_sprites(("si 1 sad", "s 1"))
    voice "ch11_si_031"
    si "When a girl carries a young man's portrait around with her like this…{#ch11_si_031}"

    # シエスタ：どんなものなのでしょうね？
    voice "ch11_si_032"
    si "I wonder how she feels about him. You know, don't you, Saito-san?{#ch11_si_032}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：な、なんというか。
    $ show_sprites(("si 1 sad", "s 1 sad"))
    voice "ch11_s_075"
    s "W-well, how do I put this… Um…{#ch11_s_075}"

    # [SPRITE   lay2     image=+528, level=160, dir=2A]
    # シエスタ：……はぁ、わたしも手に入るなら
    $ show_sprites(("si 4 sad", "s 1 sad"))
    voice "ch11_si_033"
    si "…If I could get one, I'd carry it around too…{#ch11_si_033}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay2     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 490
    jump ch11_3_scene_490

label ch11_3_scene_490:

    # [BG       stage    image=+26, level=200]
    $ fade_fx("yard", new_music="t21")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+22]

    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # サイト：（あ～～驚いた）
    $ show_sprites(("s 3 angry",))
    th "Man, that was a shock!{#ch11_s_076}"

    # サイト：（……春奈、手帳に俺の写真を入れてたなんて）
    th "…I can't believe Haruna kept a photo of me in her notebook.{#ch11_s_077}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：……。  [voice 13277]
    $ show_sprites(("s 3 sad",))
    voice "ch11_s_078"
    s "…{#ch11_s_078}"

    # サイト：俺のどこがそんなにいいんだよ。  [voice 13278]
    voice "ch11_s_079"
    s "What's so good about me?{#ch11_s_079}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：（そうだよ……。
    $ show_sprites(("s 1 sad",))
    th "That's right… If Haruna has the photo, it must have been taken in Japan.{#ch11_s_080}"

    # サイト：（俺、春奈に何かしたのか？
    th "Did I do something for Haruna? Something that would make her keep my photo like this?{#ch11_s_081}"

    # サイト：なんでなんだよ。
    voice "ch11_s_082"
    s "Why? Haruna…{#ch11_s_082}"

    menu:
        "I have to return the notebook to Haruna.{#ch11_3_c_490_1}":
            jump ch11_3_scene_491
        "I want to see Haruna.{#ch11_3_c_490_2}":
            jump ch11_3_scene_492
        "I want to hear it from Haruna herself.{#ch11_3_c_490_3}":
            jump ch11_3_scene_493

label ch11_3_scene_491:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [BGM      bgm      play=+22]

    # [BG       stage    image=+26, level=200]
    $ fade_fx("yard", new_music="t21")
    # サイト：（……この手帳を届けないと）
    $ show_sprites(("s 1 sad",))
    th "…I have to return this notebook.{#ch11_s_083}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 495
    jump ch11_3_scene_495

label ch11_3_scene_492:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [BGM      bgm      play=+22]

    # [BG       stage    image=+26, level=200]
    $ fade_fx("yard", new_music="t21")
    # サイト：（春奈に逢いたい。
    $ show_sprites(("s 1 sad",))
    th "I want to see Haruna. No matter what.{#ch11_s_084}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 495
    jump ch11_3_scene_495

label ch11_3_scene_493:

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # [BGM      bgm      play=+22]

    # [BG       stage    image=+26, level=200]
    $ fade_fx("yard", new_music="t21")
    # サイト：（……なぜ、俺なんだ？）
    $ show_sprites(("s 1 sad",))
    th "…Why me?{#ch11_s_085}"

    # サイト：（誤解とかだと情けないけど……、
    th "I'd be embarrassed if it were a misunderstanding, but… I want to be sure.{#ch11_s_086}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 495
    jump ch11_3_scene_495

label ch11_3_scene_494:

    # [SPRITE   lay5     image=+396, level=157, dir=1A]
    # [BGM      bgm      play=+30]

    # [BG       stage    image=+26, level=200]
    $ fade_fx("yard", new_music="t29")
    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 495
    jump ch11_3_scene_495

label ch11_3_scene_495:

    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room", new_music="t18")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+19]

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # ルイズ：忘れ物を届けたいって、どういうことよ？  [voice 7184]
    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch11_l_026"
    l "What do you mean, you want to return something she forgot?{#ch11_l_026}"

    # サイト：いや、だから……。
    voice "ch11_s_087"
    s "Like I said… Haruna left her notebook behind, and I want to take it to her in Tristania.{#ch11_s_087}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：だから、なんでそうなるのかを聞いてるのよ。  [voice 7185]
    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch11_l_027"
    l "That's not what I asked. I'm asking why it has to be you.{#ch11_l_027}"

    # ルイズ：そんなの他の人に頼めばいいじゃない？  [voice 7186]
    voice "ch11_l_028"
    l "Can't you just ask someone else?{#ch11_l_028}"

    # サイト：そ、そう言われても……。  [voice 13281]
    voice "ch11_s_088"
    s "I know, but…{#ch11_s_088}"

    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # サイト：（あんな写真が挿んであるのを
    $ show_sprites(("l 1 angry", "s 3 angry"))
    th "I can't let anyone see a photo like that in there!{#ch11_s_089}"

    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：と、とにかく！
    $ show_sprites(("l 1 angry", "s 1 angry"))
    voice "ch11_s_090"
    s "A-Anyway! I want to give it to Haruna myself, in person!{#ch11_s_090}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：ふ～～ん、ずいぶんとこだわるのね。
    $ show_sprites(("l 3", "s 1 angry"))
    voice "ch11_l_029"
    l "Hmm… You're awfully insistent. That's suspicious.{#ch11_l_029}"

    # [SPRITE   lay1     image=+337, level=160, dir=2A]
    # ルイズ：いいわ、わたしもトリスタニアに行ってあげる。  [voice 7188]
    $ show_sprites(("l 3 happy", "s 1 angry"))
    voice "ch11_l_030"
    l "Fine. I'll go to Tristania with you.{#ch11_l_030}"

    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # サイト：な、なんでそうなるんだよ！  [voice 13283]
    $ show_sprites(("l 3 happy", "s 3 angry"))
    voice "ch11_s_091"
    s "W-wait, how did you get that idea?!{#ch11_s_091}"

    menu:
        "Refuse firmly.{#ch11_3_c_495_1}":
            jump ch11_3_scene_496
        "Play it off.{#ch11_3_c_495_2}":
            jump ch11_3_scene_497
        "Accept it.{#ch11_3_c_495_3}":
            jump ch11_3_scene_498

label ch11_3_scene_496:

    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # [SPRITE   lay1     image=+337, level=160, dir=2A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room", new_music="t18")
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：断固、断る！
    $ show_sprites(("l 3 happy", "s 1 angry"))
    voice "ch11_s_092"
    s "Absolutely not! I'm going alone!{#ch11_s_092}"

    # [SPRITE   lay1     image=+372, level=160, dir=3A]
    # ルイズ：あなたに拒否権なんて
    $ show_sprites(("l 2 angry", "s 1 angry"))
    voice "ch11_l_031"
    l "As if you had any say in the matter!{#ch11_l_031}"

    # ルイズ：黙って言うことを聞きなさい。
    voice "ch11_l_032"
    l "Be quiet and do as I say. Stupid dog!"
    $ tndl(-30)

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：き、きゃいん！  [voice 13285]
    $ show_sprites(("l 2 angry", "s 1 sad"))
    voice "ch11_s_093"
    s "Y-yelp!{#ch11_s_093}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 500
    jump ch11_4

label ch11_3_scene_497:

    # [SPRITE   lay1     image=+337, level=160, dir=2A]
    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room", new_music="t18")
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：そ、そんな……。  [voice 13286]
    $ show_sprites(("l 3 happy", "s 1 sad"))
    voice "ch11_s_094"
    s "B-but…{#ch11_s_094}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：ご主人様にわざわざ出向いていただかなくとも！  [voice 13287]
    $ show_sprites(("l 3 happy", "s 1"))
    voice "ch11_s_095"
    s "You needn't go to all that trouble, Mistress!{#ch11_s_095}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：あら、遠慮なんて不要よ。
    $ show_sprites(("l 3", "s 1"))
    voice "ch11_l_033"
    l "Oh, don't stand on ceremony. Haruna and I are friends, after all.{#ch11_l_033}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：黙って言うことを聞きなさい。
    $ show_sprites(("l 3 angry", "s 1"))
    voice "ch11_l_034"
    l "Be quiet and do as I say. Stupid dog!"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 500
    jump ch11_4

label ch11_3_scene_498:

    # [SPRITE   lay1     image=+337, level=160, dir=2A]
    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room", new_music="t18")
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：わ、分かりました。  [voice 13288]
    $ show_sprites(("l 3 happy", "s 1 sad"))
    voice "ch11_s_096"
    s "I-I understand.{#ch11_s_096}"

    # [SPRITE   lay1     image=+337, level=160, dir=2A]
    # ルイズ：分かればよろしいっ！  [voice 7193]
    voice "ch11_l_035"
    l "Good, now you understand!{#ch11_l_035}"
    $ tndl(30)

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 500
    jump ch11_4

label ch11_3_scene_499:

    # [SPRITE   lay5     image=+396, level=157, dir=1A]
    # [SPRITE   lay1     image=+372, level=156, dir=3A]
    # [BGM      bgm      play=+19]

    # [BG       stage    image=+10, level=200]
    $ fade_fx("louise_room", new_music="t18")
    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # → next scene 500
    jump ch11_4

    # ==== КОНЕЦ ГЛАВЫ 11, ЧАСТИ 3 ====
    jump game_end
    return

