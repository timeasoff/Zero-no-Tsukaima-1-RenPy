# Глава 25, часть 2 (сцены 918–932): свидание с Табасой, слежка, нападение магов.
# Источник: ps2_source/chapters/chapter_26_手紙の秘密.txt (SCENE 918-932).

label ch25_2:
    $ show_sprites(None)

label ch25_2_scene_918:

    # [BG       stage    image=+88, level=200]
    $ fade_fx("sky", type="cg", new_music="t28")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+29]
    # null：………。
    th "… … …"

    # サイト：あれから、大人しく待ってるわけだけど……。
    voice "ch25_s_065"
    s "I've been waiting patiently ever since… And it's been quite a while now…{#ch25_s_065}"

    # サイト：タバサのやつ、いくらなんでも遅すぎないか？  [voice 12447]
    voice "ch25_s_066"
    s "What's taking Tabitha so long?{#ch25_s_066}"

    # サイト：……はっ！？  [voice 12448]
    voice "ch25_s_067"
    s "…Hah!?{#ch25_s_067}"

    # サイト：これはひょっとして、置き去り？  [voice 12449]
    voice "ch25_s_068"
    s "Wait… Did she just ditch me?{#ch25_s_068}"

    # サイト：いやぁ、まてまて。
    voice "ch25_s_069"
    s "No, wait, wait. I should think more positively about this.{#ch25_s_069}"

    # サイト：そう、ポジティブに……。
    voice "ch25_s_070"
    s "Right, look on the bright side… Hmm… Maybe she's playing hard to get?{#ch25_s_070}"

    # サイト：ありうるなぁ、放置プレイ……。  [voice 12452]
    voice "ch25_s_071"
    s "She might actually be playing hard to get…{#ch25_s_071}"

    # [LAYER    white    image=+2, level=0]

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+599, level=160, dir=1B]
    # [BG       stage    image=+58, level=200]
    $ flash_fx("town_square", flash_timing=(1.0, 0.2, 1.0))
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # タバサ：放置プレイってなに？  [voice 15661]
    $ show_sprites(("t 2",))
    voice "ch25_t_021"
    t "What's playing hard to get?{#ch25_t_021}"

    # サイト：はうわっ！？
    voice "ch25_s_072"
    s "Whoa!? T-Tabitha-san!?{#ch25_s_072}"

    # タバサ：……。
    t "…{#ch25_t_022}"

    # [LAYER    lay0     x=-96, y=0]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：い、いつからそこに？  [voice 12454]
    $ show_sprites(("t 2", "s 1 sad"))
    voice "ch25_s_073"
    s "S-Since when were you there?{#ch25_s_073}"

    # タバサ：いま来たところ。  [voice 15662]
    voice "ch25_t_023"
    t "I just got here.{#ch25_t_023}"

    # サイト：そ、そうでしたか。  [voice 12455]
    voice "ch25_s_074"
    s "O-Oh. I see.{#ch25_s_074}"

    # タバサ：放置プレイって？  [voice 15663]
    voice "ch25_t_024"
    t "Playing hard to get?{#ch25_t_024}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：えーっと……。  [voice 12456]
    $ show_sprites(("t 2", "s 3 sad"))
    voice "ch25_s_075"
    s "Umm…{#ch25_s_075}"

    menu:
        "Anyway, did you change?{#ch25_2_c_918_1}":
            jump ch25_2_scene_919
        "You don't need to know!{#ch25_2_c_918_2}":
            jump ch25_2_scene_920
        "Well, playing hard to get is…{#ch25_2_c_918_3}":
            jump ch25_2_scene_921

label ch25_2_scene_919:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [LAYER    lay0     image=+599, level=160, dir=1B]
    # [BGM      bgm      play=+29]

    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square", new_music="t28")
    # [SPRITE   lay5     image=+425, level=160, dir=2A]
    # サイト：そんなことより、着替えてきたんだ？  [voice 12457]
    $ show_sprites(("t 2", "s 3 happy"))
    voice "ch25_s_076"
    s "Anyway… did you go and change?{#ch25_s_076}"

    # [LAYER    lay0     image=+607, level=160, dir=1B]
    # タバサ：うん。  [voice 15664]
    $ show_sprites(("t 2 shy", "s 3 happy"))
    voice "ch25_t_025"
    t "Mm."

    # サイト：なんというか……。
    voice "ch25_s_077"
    s "I'm so used to seeing you in your uniform… It's a nice change to see you in something else, Tabitha.{#ch25_s_077}"

    # タバサ：……。
    t "…{#ch25_t_026}"
    $ tndl(-30)

    # → next scene 922
    jump ch25_2_scene_922

label ch25_2_scene_920:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [LAYER    lay0     image=+599, level=160, dir=1B]
    # [BGM      bgm      play=+29]

    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square", new_music="t28")
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：知る必要、ありませんっ！  [voice 12459]
    $ show_sprites(("t 2", "s 1 angry"))
    voice "ch25_s_078"
    s "You have no need to know!{#ch25_s_078}"

    # [LAYER    lay0     image=+605, level=160, dir=1B]
    # タバサ：知っちゃダメ？  [voice 15665]
    $ show_sprites(("t 2 sad", "s 1 angry"))
    voice "ch25_t_027"
    t "Is it a secret?{#ch25_t_027}"

    # サイト：ダメ。  [voice 12460]
    voice "ch25_s_079"
    s "No.{#ch25_s_079}"
    $ tndl(30)

    # タバサ：ダメ？  [voice 15666]
    voice "ch25_t_028"
    t "No?"

    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：あ、タ、タバサ、服着替えてきたんだ？  [voice 12461]
    $ show_sprites(("t 2 sad", "s 3"))
    voice "ch25_s_080"
    s "A-Ah, Tabitha, did you change clothes?{#ch25_s_080}"

    # [LAYER    lay0     image=+603, level=160, dir=1B]
    # タバサ：ごまかしてる。  [voice 15667]
    $ show_sprites(("t 2 angry", "s 3"))
    voice "ch25_t_029"
    t "You're dodging the question.{#ch25_t_029}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：ううっ。  [voice 12462]
    $ show_sprites(("t 2 angry", "s 3 sad"))
    voice "ch25_s_081"
    s "Ugh.{#ch25_s_081}"

    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # サイト：ち、ちがう！
    $ show_sprites(("t 2 angry", "s 3 angry"))
    voice "ch25_s_082"
    s "N-No! I'm just amazed to see you in your own clothes for once, Tabitha!{#ch25_s_082}"

    # [LAYER    lay0     image=+599, level=160, dir=1B]
    # タバサ：感動？  [voice 15668]
    $ show_sprites(("t 2", "s 3 angry"))
    voice "ch25_t_030"
    t "Amazed?{#ch25_t_030}"

    # [SPRITE   lay5     image=+425, level=160, dir=2A]
    # サイト：うん、感動。
    $ show_sprites(("t 2", "s 3 happy"))
    voice "ch25_s_083"
    s "Yeah, amazed. It's a nice change. You look great!{#ch25_s_083}"

    # [LAYER    lay0     image=+607, level=160, dir=1B]
    # タバサ：……。  [voice 15669]
    $ show_sprites(("t 2 shy", "s 3 happy"))
    voice "ch25_t_031"
    t "…{#ch25_t_031}"

    # [LAYER    lay0     image=+599, level=160, dir=1B]
    # タバサ：で、放置プレイって？  [voice 15670]
    $ show_sprites(("t 2", "s 3 happy"))
    voice "ch25_t_032"
    t "So, what's playing hard to get?{#ch25_t_032}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：ま、また今度にしてください。  [voice 12465]
    $ show_sprites(("t 2", "s 3 sad"))
    voice "ch25_s_084"
    s "Well, let's leave that for next time.{#ch25_s_084}"

    # → next scene 922
    jump ch25_2_scene_922

label ch25_2_scene_921:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [LAYER    lay0     image=+599, level=160, dir=1B]
    # [BGM      bgm      play=+29]

    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square", new_music="t28")
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：放置プレイというのは……。  [voice 12466]
    $ show_sprites(("t 2", "s 1"))
    voice "ch25_s_085"
    s "Well, playing hard to get is…{#ch25_s_085}"

    # サイト：俺の国に存在する屈折した愛情表現の
    voice "ch25_s_086"
    s "…a pretty twisted way people show affection where I come from.{#ch25_s_086}"

    # [LAYER    lay0     image=+607, level=160, dir=1B]
    # タバサ：愛情表現……。  [voice 15671]
    $ show_sprites(("t 2 shy", "s 1"))
    voice "ch25_t_033"
    t "Affection…{#ch25_t_033}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：いや、絶対勘違いしてると思うけど、
    $ show_sprites(("t 2 shy", "s 3 sad"))
    voice "ch25_s_087"
    s "Wait, you've got the wrong idea! Showing affection that way is pretty advanced stuff!{#ch25_s_087}"

    # サイト：そもそも、する側とされる側との間に
    voice "ch25_s_088"
    s "For starters, it only works if both people trust each other.{#ch25_s_088}"

    # タバサ：信頼関係。  [voice 15672]
    voice "ch25_t_034"
    t "Trust.{#ch25_t_034}"

    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # サイト：憧れちゃダメ！
    $ show_sprites(("t 2 shy", "s 3 angry"))
    voice "ch25_s_089"
    s "Don't get any ideas! Most people hate it!{#ch25_s_089}"

    # [LAYER    lay0     image=+599, level=160, dir=1B]
    # タバサ：うん。  [voice 15673]
    $ show_sprites(("t 2", "s 3 angry"))
    voice "ch25_t_035"
    t "Mm."

    # → next scene 922
    jump ch25_2_scene_922

default ch25_2_map922_seen = set()

label ch25_2_scene_922:

    # [SPRITE   lay5     image=+425, level=160, dir=2A]
    # [LAYER    lay0     image=+607, level=160, dir=1B]
    # [BGM      bgm      play=+29]

    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square", new_music="t28")
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：で、タバサ。
    $ show_sprites(("t 2 shy", "s 1"))
    voice "ch25_s_090"
    s "So, Tabitha—what should I do?{#ch25_s_090}"

    # [LAYER    lay0     image=+607, level=160, dir=1B]
    # タバサ：……。
    t "…{#ch25_t_036}"

    # サイト：どうしたの？
    voice "ch25_s_091"
    s "What's wrong? Don't hold back, tell me anything.{#ch25_s_091}"

    # タバサ：今日一日。  [voice 15674]
    voice "ch25_t_037"
    t "All day today.{#ch25_t_037}"

    # サイト：うんうん。  [voice 12473]
    voice "ch25_s_092"
    s "Mm-hm.{#ch25_s_092}"

    # タバサ：付き合ってほしい。  [voice 15675]
    voice "ch25_t_038"
    t "I want you to keep me company.{#ch25_t_038}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：うんうん……。
    $ show_sprites(("t 2 shy", "s 3 sad"))
    voice "ch25_s_093"
    s "Mm-hm… Eh? Keep you company?{#ch25_s_093}"

    # [LAYER    lay0     image=+605, level=160, dir=1B]
    # タバサ：ダメ？  [voice 15676]
    $ show_sprites(("t 2 sad", "s 3 sad"))
    voice "ch25_t_039"
    t "You'd rather not?{#p1p_13605}"

    # [SPRITE   lay5     image=+425, level=160, dir=2A]
    # サイト：ダメじゃない！
    $ show_sprites(("t 2 sad", "s 3 happy"))
    voice "ch25_s_094"
    s "No, no, I'd love to! I'd be honored to escort you!{#ch25_s_094}"

    # [LAYER    lay0     image=+607, level=160, dir=1B]
    # タバサ：……。
    t "…{#ch25_t_040}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：（なんか、手紙のことをごまかされてる
    $ show_sprites(("t 2 shy", "s 3 sad"))
    th "I feel like she's dodging the question about the letter… But whatever.{#ch25_s_095}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：で、タバサはどこに付き合ってほしいの？  [voice 12476]
    $ show_sprites(("t 2 shy", "s 1"))
    voice "ch25_s_096"
    s "So, where do you want to go, Tabitha?{#ch25_s_096}"

    # [LAYER    lay0     image=+599, level=160, dir=1B]
    # タバサ：決めて。  [voice 15677]
    $ show_sprites(("t 2", "s 1"))
    voice "ch25_t_041"
    t "You decide.{#ch25_t_041}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：えっ？
    $ show_sprites(("t 2", "s 1 sad"))
    voice "ch25_s_097"
    s "Eh? I can decide where we go?{#ch25_s_097}"

    # タバサ：うん。  [voice 15678]
    voice "ch25_t_042"
    t "Mm."

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：えーと……。  [voice 12478]
    $ show_sprites(("t 2", "s 3 sad"))
    voice "ch25_s_098"
    s "Um…{#ch25_s_098}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # 【移動】 карта сцены 922 (moveInit → сцена 927): 4 пункта из source / events_full.
    # 劇場 → 1513 (via ch25_4), 表通り → 1518, 裏通り → 1523, 街道 → 1528.
    # Возврат из date-событий ch25_4 → ch25_2_scene_927 (move(): back() в source).
    $ ch25_2_map922_seen = set()

label ch25_2_map922:
    if len(ch25_2_map922_seen) >= 4:
        jump ch25_2_scene_927
    $ show_sprites(None)
    $ sprite_choice([
        {"sprite": "t 2", "text": "Theater", "target": "ch25_4_scene_1513", "jump": True},
        {"sprite": "t 2", "text": "Main street", "target": "ch25_4_scene_1518", "jump": True},
        {"sprite": "t 2", "text": "Back street{#ch25_2_c_922_3}", "target": "ch25_4_scene_1523", "jump": True},
        {"sprite": "t 2", "text": "Highway{#ch25_2_c_922_4}", "target": "ch25_4_scene_1528", "jump": True},
    ], music="t3", background="images/bg/town_square.webp", visited=ch25_2_map922_seen)

label ch25_2_scene_923:

    # [BG       stage    image=+58, hide, level=10]
    $ fade_fx("town_square", new_music="t28")
    # [BGM      bgm      play=+29]

    # [BG       stage    image=+58, hide, level=10]
    $ fade_fx("town_square")
    # [BGM      bgm      stop=1000]

    # [BG       stage    image=+58, hide, level=10]
    $ fade_fx("town_square", stop_music=True)
    # → next scene 1513
    # date event → ch25_4
    jump ch25_4

label ch25_2_scene_924:

    # [BG       stage    image=+58, hide, level=10]
    $ fade_fx("town_square", new_music="t28")
    # [BGM      bgm      play=+29]

    # [BG       stage    image=+58, hide, level=10]
    $ fade_fx("town_square")
    # [BGM      bgm      stop=1000]

    # [BG       stage    image=+58, hide, level=10]
    $ fade_fx("town_square", stop_music=True)
    # → next scene 1518
    # date event → ch25_4
    jump ch25_4_scene_1518

label ch25_2_scene_925:

    # [BG       stage    image=+58, hide, level=10]
    $ fade_fx("town_square", new_music="t28")
    # [BGM      bgm      play=+29]

    # [BG       stage    image=+58, hide, level=10]
    $ fade_fx("town_square")
    # [BGM      bgm      stop=1000]

    # [BG       stage    image=+58, hide, level=10]
    $ fade_fx("town_square", stop_music=True)
    # → next scene 1523
    # date event → ch25_4
    jump ch25_4_scene_1523

label ch25_2_scene_926:

    # [BG       stage    image=+58, hide, level=10]
    $ fade_fx("town_square", new_music="t28")
    # [BGM      bgm      play=+29]

    # [BG       stage    image=+58, hide, level=10]
    $ fade_fx("town_square")
    # [BGM      bgm      stop=1000]

    # [BG       stage    image=+58, hide, level=10]
    $ fade_fx("town_square", stop_music=True)
    # → next scene 1528
    # date event → ch25_4
    jump ch25_4_scene_1528

label ch25_2_scene_927:

    # [BG       stage    image=+38, level=200]
    $ fade_fx("town", new_music="t3")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+4]

    $ ps2_ambience(audio.sfx_0037)
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：むふふ。
    $ show_sprites(("l 1 sad", "k 1"))
    voice "ch25_k_020"
    k "Hehe. My darling and Tabitha seem to be having quite a time together.{#ch25_k_020}"

    # ルイズ：ちょっと、キュルケ？
    voice "ch25_l_028"
    l "Hey, Kirche. Why do we all have to tail those two?{#ch25_l_028}"

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：なんでって、決まってるじゃない。
    $ show_sprites(("l 1 sad", "k 1 happy"))
    voice "ch25_k_021"
    k "Why? Because I'm worried about darling, obviously. And of course, I'm worried about Tabitha, too.{#ch25_k_021}"

    # キュルケ：ルイズも、心配なんでしょ？
    voice "ch25_k_022"
    k "You're worried too, aren't you, Louise? Otherwise you wouldn't have come along, would you?{#ch25_k_022}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：わたしは心配してるとか、そーゆーことを
    $ show_sprites(("l 1 angry", "k 1 happy"))
    voice "ch25_l_029"
    l "That's not the point! I'm saying it's in poor taste to spy on people!{#ch25_l_029}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：だいたい、尾行だなんて、
    $ show_sprites(("l 1 sad", "k 1 happy"))
    voice "ch25_l_030"
    l "Besides, tailing people isn't something a noble would do…{#ch25_l_030}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay7     image=+964, level=160, dir=1B]
    # ハルナ：では、ルイズさんは帰ります？  [voice 2431]
    $ show_sprites(("l 1 sad", "ha 2 happy"))
    voice "ch25_ha_003"
    ha "Are you going back, then, Louise-san?{#ch25_ha_003}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay2     image=+502, level=160, dir=1B]
    # シエスタ：わたしは尾行に賛成です。  [voice 15037]
    $ show_sprites(("l 1 sad", "si 2 happy"))
    voice "ch25_si_004"
    si "I'm in favor of tailing them.{#ch25_si_004}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：サイトはわたしの使い魔なの。
    $ show_sprites(("l 1 angry", "si 2 happy"))
    voice "ch25_l_031"
    l "Saito's my familiar! How dare he just leave his mistress behind and… Argh!{#ch25_l_031}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay6     image=+680, level=160, dir=1A]
    # キュルケ：ちょ、ちょっとルイズ！
    $ show_sprites(("l 1 angry", "k 1 angry"))
    voice "ch25_k_023"
    k "H-Hey, Louise! If you shout like that, they'll spot us!{#ch25_k_023}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：ふがふがふがが！！  [voice 6798]
    $ show_sprites(("l 1 sad", "k 1 angry"))
    voice "ch25_l_032"
    l "Mmph, mmph, mmmph!!{#ch25_l_032}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay2     image=+504, level=160, dir=1B]
    # シエスタ：あーっ！
    $ show_sprites(("l 1 sad", "si 2 angry"))
    voice "ch25_si_005"
    si "Aah! Saito-san is holding Miss Tabitha's hand!?{#ch25_si_005}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：えっ？
    $ show_sprites(("l 1 angry", "si 2 angry"))
    voice "ch25_l_033"
    l "Eh? Eh!?{#ch25_l_033}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay7     image=+968, level=160, dir=1B]
    # ハルナ：平賀くん。
    $ show_sprites(("l 1 angry", "ha 2 sad"))
    voice "ch25_ha_004"
    ha "I wonder what Hiraga-kun and Tabitha-san are talking about so intimately…{#ch25_ha_004}"

    # [SPRITE   lay1     image=+372, level=160, dir=3A]
    # ルイズ：キュルケ！  [voice 6800]
    $ show_sprites(("l 2 angry", "ha 2 sad"))
    voice "ch25_l_034"
    l "Kirche!{#ch25_l_034}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：ルイズ、どうしたの、杖なんて持って。  [voice 3472]
    $ show_sprites(("l 2 angry", "k 1 sad"))
    voice "ch25_k_024"
    k "Louise, what are you doing with your wand out?{#ch25_k_024}"

    # ルイズ：どうやら、尾行も終わりみたいよ。  [voice 6801]
    voice "ch25_l_035"
    l "Looks like we're done following them.{#ch25_l_035}"

    stop se1
    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+38, level=200]
    $ fade_fx("town")
    # [TRANS trans("crossfade", 1000)]
    # [LAYER    lay0     image=+599, level=160, dir=1B]
    # [SPRITE   lay5     image=+392, level=160, dir=1A]
    # サイト：なあ、タバサ。
    $ show_sprites(("t 2", "s 1 happy"))
    voice "ch25_s_099"
    s "Say, Tabitha. Where are we going next?{#ch25_s_099}"

    # [LAYER    lay0     image=+669, level=160, dir=3B]
    # タバサ：……！  [voice 15679]
    $ show_sprites(("t 8 angry", "s 1 happy"))
    voice "ch25_t_043"
    t "…!{#ch25_t_043}"

    # [SPRITE   lay5     image=+429, level=150, dir=2A]
    # [SPRITE   lay5     level=150]
    # [LAYER    lay0     level=154]
    # サイト：ん？
    $ show_sprites(("t 8 angry", "s 3 sad"))
    voice "ch25_s_100"
    s "Hm? What's wrong, Tabitha? Why the sudden glare…?{#ch25_s_100}"

    # [SPRITE   lay5     level=151]
    # [LAYER    lay0     level=150]
    # タバサ：わたしから離れて。  [voice 15680]
    voice "ch25_t_044"
    t "Get away from me.{#ch25_t_044}"

    # [SPRITE   lay5     level=150]
    # [LAYER    lay0     level=151]
    # サイト：離れてって……。
    voice "ch25_s_101"
    s "Get away—what do you mean?{#ch25_s_101}"

    # [SPRITE   lay5     level=151]
    # [LAYER    lay0     level=150]
    # タバサ：離れてっ！  [voice 15681]
    voice "ch25_t_045"
    t "Get away!{#ch25_t_045}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BGM      bgm      play=+18]
    pause(1.0)
    $ play_bgm("t17", fadein=1.0, restart=True)
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay11    image=+1105, level=152, dir=1A]
    # [SPRITE   lay12    image=+1105, level=160, dir=1A]
    # 魔導士：……。
    mage "…{#ch25_mage_001}"

    # サイト：なんだよ、あんた達？
    $ show_sprites(("mage", "mage"))
    voice "ch25_s_102"
    s "What are you people? Don't tell me…{#ch25_s_102}"

    menu:
        "You're the ones who went after Haruna{#ch25_2_c_927_1}":
            jump ch25_2_scene_928
        "Are you after Tabitha?{#ch25_2_c_927_2}":
            jump ch25_2_scene_929
        "Are you jealous of us?{#ch25_2_c_927_3}":
            jump ch25_2_scene_930

label ch25_2_scene_928:

    # [SPRITE   lay12    image=+1105, level=160, dir=1A]
    # [SPRITE   lay11    image=+1105, level=152, dir=1A]
    # [BGM      bgm      play=+18]

    # [BG       stage    image=+38, level=200]
    $ fade_fx("town", new_music="t17")
    # サイト：春奈を狙った連中だな。  [voice 12483]
    $ show_sprites(("mage", "mage"))
    voice "ch25_s_103"
    s "You're the ones who went after Haruna, aren't you?{#ch25_s_103}"
    $ tndl(30)

    # → next scene 931
    jump ch25_2_scene_931

label ch25_2_scene_929:

    # [SPRITE   lay12    image=+1105, level=160, dir=1A]
    # [SPRITE   lay11    image=+1105, level=152, dir=1A]
    # [BGM      bgm      play=+18]

    # [BG       stage    image=+38, level=200]
    $ fade_fx("town", new_music="t17")
    # サイト：タバサを狙ってるのか？  [voice 12484]
    $ show_sprites(("mage", "mage"))
    voice "ch25_s_104"
    s "Are you after Tabitha?{#ch25_s_104}"

    # → next scene 931
    jump ch25_2_scene_931

label ch25_2_scene_930:

    # [SPRITE   lay12    image=+1105, level=160, dir=1A]
    # [SPRITE   lay11    image=+1105, level=152, dir=1A]
    # [BGM      bgm      play=+18]

    # [BG       stage    image=+38, level=200]
    $ fade_fx("town", new_music="t17")
    # サイト：俺達２人に嫉妬してるな？
    $ show_sprites(("mage", "mage"))
    voice "ch25_s_105"
    s "You're jealous of us, aren't you? We did just declare ourselves couple of the day!{#ch25_s_105}"
    $ tndl(-30)

    # → next scene 931
    jump ch25_2_scene_931

label ch25_2_scene_931:

    # [SPRITE   lay12    image=+1105, level=160, dir=1A]
    # [SPRITE   lay11    image=+1105, level=152, dir=1A]
    # [BGM      bgm      play=+18]

    # [BG       stage    image=+38, level=200]
    $ fade_fx("town", new_music="t17")
    # [SPRITE   lay11    hide]
    # [SPRITE   lay12    hide]
    # [LAYER    lay0     image=+669, level=150, dir=3B]
    # タバサ：違う。  [voice 15682]
    $ show_sprites(("t 8 angry",))
    voice "ch25_t_046"
    t "No.{#ch25_t_046}"

    # [LAYER    lay0     x=-160, y=0]
    # [SPRITE   lay5     image=+429, level=148, dir=2A]
    # [LAYER    lay0     level=151]
    # サイト：えっ、何違うの？
    $ show_sprites(("t 8 angry", "s 3 sad"))
    voice "ch25_s_106"
    s "Eh? What do you mean, no? And how would you know, Tabitha?{#ch25_s_106}"

    # [SPRITE   lay5     level=149]
    # [LAYER    lay0     level=148]
    # [LAYER    lay0     image=+671, level=148, dir=3B]
    # タバサ：……。
    t "…{#ch25_t_047}"

    play sound sfx_0065
    # [SPRITE   lay5     image=+460, level=148, dir=3A]
    # [SPRITE   lay5     level=148]
    # [LAYER    lay0     level=149]
    # サイト：このままだと、ここを立ち去れそうもない
    $ show_sprites(("t 8 sad", "s 7 angry"))
    voice "ch25_s_107"
    s "Looks like they won't let us through. In that case, we might as well…{#ch25_s_107}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay1     image=+372, level=156, dir=3A]
    # ルイズ：サイトーッ！  [voice 6802]
    $ show_sprites(("l 2 angry", "s 7 angry"))
    voice "ch25_l_036"
    l "Saitooo!!{#ch25_l_036}"

    # [SPRITE   lay5     image=+462, level=148, dir=3A]
    # サイト：ル、ルイズ？
    $ show_sprites(("l 2 angry", "s 7 sad"))
    voice "ch25_s_108"
    s "L-Louise? Why are you here?{#ch25_s_108}"

    # ルイズ：なんだっていいでしょっ！  [voice 6803]
    voice "ch25_l_037"
    l "Never mind that!{#ch25_l_037}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+746, level=154, dir=3A]
    # キュルケ：ダーリーンッ！
    $ show_sprites(("l 2 angry", "k 7 angry"))
    voice "ch25_k_025"
    k "Daaaarling! I'll back you up, too!{#ch25_k_025}"

    # サイト：キュルケまでいるのか！？  [voice 12489]
    voice "ch25_s_109"
    s "Kirche's here, too!?{#ch25_s_109}"

    # [SPRITE   lay1     hide]
    # [LAYER    lay0     image=+665, level=149, dir=3B]
    # タバサ：……。
    t "…{#ch25_t_048}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    call story_battle(931) from story_battle_931
    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # → next scene 932
    jump ch25_2_scene_932

label ch25_2_scene_932:

    # [BG       stage    image=+38, level=200]
    $ fade_fx("town", new_music="t24")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+25]

    # [LAYER    lay0     image=+599, level=160, dir=1B]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：ふーっ。
    $ show_sprites(("t 2", "s 1"))
    voice "ch25_s_110"
    s "Phew. We drove them off somehow… but just what were they?{#ch25_s_110}"

    # [LAYER    lay0     image=+605, level=160, dir=1B]
    # タバサ：……。
    t "…{#ch25_t_049}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：なあ、タバサ。
    $ show_sprites(("t 2 sad", "s 1 sad"))
    voice "ch25_s_111"
    s "Say, Tabitha. You wouldn't happen to know who they were…{#ch25_s_111}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay7     image=+969, level=140, dir=1B]
    # ハルナ：大丈夫だった？
    $ show_sprites(("ha 2 sad",))
    voice "ch25_ha_005"
    ha "Are you all right, Hiraga-kun?{#ch25_ha_005}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay7     image=+968, level=160, dir=1B]
    # [SPRITE   lay2     image=+506, level=160, dir=1B]
    # シエスタ：お怪我はありませんでしたか？
    $ show_sprites(("ha 2 sad", "si 2 sad"))
    voice "ch25_si_006"
    si "Are you injured, Saito-san?{#ch25_si_006}"

    # サイト：うわっ、春奈にシエスタ！？
    voice "ch25_s_112"
    s "Whoa, Haruna and Siesta!? Which means…{#ch25_s_112}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay2     hide]
    # [SPRITE   lay1     image=+307, level=140, dir=1A]
    # ルイズ：サイト……。
    $ show_sprites(("l 1 angry",))
    voice "ch25_l_038"
    l "Saito… Had a good time without your mistress, did you?{#ch25_l_038}"

    # サイト：ひっ、ひぃ～っ！？  [voice 12493]
    voice "ch25_s_113"
    s "E-Eep!?{#ch25_s_113}"

    # ルイズ：これはもう、お仕置きを……。  [voice 6805]
    voice "ch25_l_039"
    l "This calls for punishment…{#ch25_l_039}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # [LAYER    lay0     image=+599, level=160, dir=1B]
    # タバサ：後をつけた。  [voice 15683]
    $ show_sprites(("l 1 angry", "t 2"))
    voice "ch25_t_050"
    t "You followed us.{#ch25_t_050}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：えっ？  [voice 6806]
    $ show_sprites(("l 1 sad", "t 2"))
    voice "ch25_l_040"
    l "Eh?{#ch25_l_040}"

    # タバサ：……。
    t "…{#ch25_t_051}"

    # [SPRITE   lay1     image=+304, level=160, dir=1A]
    # ルイズ：あっ、別にそーゆーわけじゃなくて……。
    $ show_sprites(("l 1 happy", "t 2"))
    voice "ch25_l_041"
    l "Oh, no, it's not like that… Right, Haruna?{#ch25_l_041}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay7     image=+964, level=160, dir=1B]
    # ハルナ：そ、そうです。
    $ show_sprites(("ha 2 happy", "t 2"))
    voice "ch25_ha_006"
    ha "Y-Yes. We were just shopping.{#ch25_ha_006}"

    # ハルナ：で、たまたまタバサさんと平賀くんを
    voice "ch25_ha_007"
    ha "And then we happened to spot Tabitha-san and Hiraga-kun… Right, Siesta-san?{#ch25_ha_007}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay2     image=+502, level=160, dir=1B]
    # シエスタ：は、はい。
    $ show_sprites(("si 2 happy", "t 2"))
    voice "ch25_si_007"
    si "Y-Yes. It was a coincidence.{#ch25_si_007}"

    # [LAYER    lay0     image=+603, level=160, dir=1B]
    # タバサ：たまたま、尾行。  [voice 15684]
    $ show_sprites(("si 2 happy", "t 2 angry"))
    voice "ch25_t_052"
    t "You just happened to follow us.{#ch25_t_052}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay1     image=+304, level=160, dir=1A]
    # ルイズ：あはは、はは……。  [voice 6808]
    $ show_sprites(("l 1 happy", "t 2 angry"))
    voice "ch25_l_042"
    l "Ah ha, ha ha…{#ch25_l_042}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # → next scene 933
    jump ch25_3

    # ==== КОНЕЦ ЧАСТИ 2 ====
    jump ch25_3
    return

