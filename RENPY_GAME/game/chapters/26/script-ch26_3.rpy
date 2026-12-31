# Глава 26, часть 3 (сцены 955–964): Акина на крыше.
# Источник: ps2_source/chapters/chapter_27_タバサの秘密.txt (SCENE 955-964).

label ch26_3:
    $ show_sprites(None)

label ch26_3_scene_955:

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # [BGM      bgm      play=+28]

    # [BG       stage    image=+54, level=200]
    $ fade_fx("theatre_inside", new_music="t27")
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：はぁ……。
    $ show_sprites(("s 4 sad", "k 4 happy"))
    voice "ch26_s_088"
    s "Man… Where on earth could Haruna have gone…?{#ch26_s_088}"

    # サイト：もし、ガリア王国へ連れて行かれるのが
    voice "ch26_s_089"
    s "Even if she ran away because she was afraid they'd take her to Gallia, how could she just disappear without saying a word to me…?{#ch26_s_089}"

    # [SPRITE   lay6     hide]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # タバサ：ごめんなさい。  [voice 15695]
    $ show_sprites(("s 4 sad", "t 1 sad"))
    voice "ch26_t_023"
    t "I'm sorry.{#ch26_t_023}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：タバサが謝る必要なんてないよ。  [voice 12600]
    $ show_sprites(("s 2", "t 1 sad"))
    voice "ch26_s_090"
    s "You don't need to apologize, Tabitha.{#ch26_s_090}"

    # タバサ：でも……。  [voice 15696]
    voice "ch26_t_024"
    t "But…"

    # サイト：いいって……。
    voice "ch26_s_091"
    s "It's fine… It's not your fault.{#ch26_s_091}"

    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch26_t_025}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：きっと、無事でいるに決まって……。  [voice 12602]
    $ show_sprites(("s 2 sad", "t 1"))
    voice "ch26_s_092"
    s "I'm sure she's safe…{#ch26_s_092}"

    play sound sfx_0064
    # [BG       stage    vibrate=14]
    # [EVENT_CG event    vibrate=14]
    # [SPRITE   lay2     vibrate=14]
    # [SPRITE   lay5     vibrate=14]
    # [LAYER    lay0     vibrate=14]
    # [SPRITE   lay1     vibrate=14]
    # [SPRITE   lay6     vibrate=14]
    # [VIBRATE vibrate(2)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    hide, reset]
    # [SPRITE   lay2     hide, reset]
    # [SPRITE   lay5     reset]
    # [LAYER    lay0     reset]
    # [SPRITE   lay1     hide, reset]
    # [SPRITE   lay6     hide, reset]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：ばっ、爆発！？  [voice 12603]
    $ show_sprites(("s 2 angry", "t 1"))
    voice "ch26_s_093"
    s "A-An explosion?!{#ch26_s_093}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay2     image=+506, level=160, dir=1B]
    # シエスタ：キャーッ！？  [voice 15063]
    $ show_sprites(("s 2 angry", "si 2 sad"))
    voice "ch26_si_016"
    si "Kyaa!?{#ch26_si_016}"

    # [SPRITE   lay2     hide]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch26_t_026}"

    # サイト：大丈夫か、タバサ？
    $ show_sprites(("s 2 angry", "t 1 sad"))
    voice "ch26_s_094"
    s "Are you all right, Tabitha? Are you hurt?{#ch26_s_094}"

    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：うん、大丈夫。  [voice 15697]
    $ show_sprites(("s 2 angry", "t 1"))
    voice "ch26_t_027"
    t "Mm, I'm fine."

    play sound sfx_0064
    # [BG       stage    vibrate=14]
    # [EVENT_CG event    vibrate=14]
    # [SPRITE   lay2     vibrate=14]
    # [SPRITE   lay5     vibrate=14]
    # [LAYER    lay0     vibrate=14]
    # [SPRITE   lay1     vibrate=14]
    # [SPRITE   lay6     vibrate=14]
    # [VIBRATE vibrate(2)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    hide, reset]
    # [SPRITE   lay2     hide, reset]
    # [SPRITE   lay5     reset]
    # [LAYER    lay0     reset]
    # [SPRITE   lay1     hide, reset]
    # [SPRITE   lay6     hide, reset]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # ルイズ：ねぇ、この劇場……。
    $ show_sprites(("l 3 sad", "t 1"))
    voice "ch26_l_062"
    l "Hey—this theater… It's shaking, isn't it?{#ch26_l_062}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay6     image=+680, level=160, dir=1A]
    # キュルケ：ヤバそうね。
    $ show_sprites(("l 3 sad", "k 1 angry"))
    voice "ch26_k_029"
    k "Looks bad. Everyone, get outside!{#ch26_k_029}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # → next scene 956
    jump ch26_3_scene_956

label ch26_3_scene_956:

    # [BG       stage    image=+49, level=200]
    $ fade_fx("cafe_entrance_night", new_music="t26")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+27]

    play sound sfx_0063
    # [BG       stage    vibrate=14]
    # [EVENT_CG event    vibrate=14]
    # [SPRITE   lay21    vibrate=14]
    # [SPRITE   lay19    vibrate=14]
    # [SPRITE   lay1     vibrate=14]
    # [SPRITE   lay2     vibrate=14]
    # [SPRITE   lay5     vibrate=14]
    # [SPRITE   lay6     vibrate=14]
    # [LAYER    lay0     vibrate=14]
    # [VIBRATE vibrate(2)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    hide, reset]
    # [SPRITE   lay21    hide, reset]
    # [SPRITE   lay19    hide, reset]
    # [SPRITE   lay1     hide, reset]
    # [SPRITE   lay2     hide, reset]
    # [SPRITE   lay5     hide, reset]
    # [SPRITE   lay6     hide, reset]
    # [LAYER    lay0     hide, reset]
    # [SPRITE   lay6     image=+713, level=160, dir=2A]
    # キュルケ：もう、どこからの攻撃なのっ！？  [voice 3526]
    $ show_sprites(("k 4 angry",))
    voice "ch26_k_030"
    k "Where's the attack coming from!?{#ch26_k_030}"

    # [SPRITE   lay6     x=-96, y=0]
    # [SPRITE   lay2     image=+504, level=160, dir=1B]
    # シエスタ：ああ！
    $ show_sprites(("k 4 angry", "si 2 angry"))
    voice "ch26_si_017"
    si "Ah! On the roof! There's someone there!{#ch26_si_017}"

    # [SPRITE   lay6     hide]
    # [LAYER    lay0     image=+592, level=160, dir=1A]
    # タバサ：……！？  [voice 15698]
    $ show_sprites(("t 1 angry", "si 2 angry"))
    voice "ch26_t_028"
    t "…!?"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：どうした？  [voice 12605]
    $ show_sprites(("t 1 angry", "s 2 angry"))
    voice "ch26_s_095"
    s "What's wrong?{#ch26_s_095}"

    # [LAYER    white    image=+2, level=0]

    # [EVENT_CG event    image=+98, level=80]
    $ flash_fx("terrorist3", type="cg", flash_timing=(1.0, 0.0, 1.0))
    # [SPRITE   lay21    x=304, y=416]
    # [SPRITE   lay19    x=304, y=416]
    # [SPRITE   lay1     x=304, y=416]
    # [SPRITE   lay2     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [LAYER    lay0     hide]
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # アキナ：……。
    ak "…{#ch26_ak_001}"

    # [LAYER    white    image=+2, level=0]

    # [SPRITE   lay21    hide]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [BG       stage    image=+49, level=200]
    $ flash_fx("cafe_entrance_night", flash_timing=(1.0, 0.2, 1.0))
    # [EVENT_CG event    hide]
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # サイト：まさか……あれは、春奈？
    $ show_sprites(("s 2 sad",))
    voice "ch26_s_096"
    s "No way… That's Haruna? Why is she up there?{#ch26_s_096}"

    # [SPRITE   lay5     x=224, y=0]
    # [LAYER    lay0     image=+654, level=160, dir=3A]
    # タバサ：シルフィード。  [voice 15699]
    $ show_sprites(("t 7", "s 2 sad"))
    voice "ch26_t_029"
    t "Sylphid."

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：えっ、タバサ！？
    $ show_sprites(("t 7", "s 4 sad"))
    voice "ch26_s_097"
    s "Eh, Tabitha!? You're not really going!?{#ch26_s_097}"

    # タバサ：……。
    t "…{#ch26_t_030}"

    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：待てよ、俺も行くっ！  [voice 12608]
    $ show_sprites(("t 7", "s 4 angry"))
    voice "ch26_s_098"
    s "Wait, I'm going, too!{#ch26_s_098}"

    play sound sfx_0067
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：サイト！！  [voice 6885]
    $ show_sprites(("l 1 angry",))
    voice "ch26_l_063"
    l "Saito!!{#ch26_l_063}"

    # [SPRITE   lay1     x=-96, y=0]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：大丈夫みたい。
    $ show_sprites(("l 1 angry", "k 1"))
    voice "ch26_k_031"
    k "Looks like he's fine. My darling's got a good grip on Sylphid.{#ch26_k_031}"

    # ルイズ：もう、いつもいつもいつも勝手に
    voice "ch26_l_064"
    l "Honestly! He always, always, always does whatever he wants!{#ch26_l_064}"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay21    image=+1017, level=160, dir=1A]
    # アキナ：あら、サイトまで来たんだ？  [voice 129]
    $ show_sprites(("ak 1",))
    voice "ch26_ak_002"
    ak "Oh, so even Saito came?{#ch26_ak_002}"

    # [SPRITE   lay21    x=-96, y=0]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：お前……。
    $ show_sprites(("ak 1", "s 2 sad"))
    voice "ch26_s_099"
    s "You… Are you really Haruna?{#ch26_s_099}"

    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # アキナ：アッハハッ。
    $ show_sprites(("ak 1 happy", "s 2 sad"))
    voice "ch26_ak_003"
    ak "Ah ha ha. Who can say?{#ch26_ak_003}"

    # [SPRITE   lay21    image=+1017, level=160, dir=1A]
    # アキナ：ねぇ、タバサ……。
    $ show_sprites(("ak 1", "s 2 sad"))
    voice "ch26_ak_004"
    ak "Say, Tabitha… You're going to capture me and take me away, aren't you?{#ch26_ak_004}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+654, level=160, dir=3A]
    # タバサ：うん。
    $ show_sprites(("ak 1", "t 7"))
    voice "ch26_t_031"
    t "Yes. Don't resist.{#ch26_t_031}"

    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # アキナ：はははははっ。  [voice 132]
    $ show_sprites(("ak 1 happy", "t 7"))
    voice "ch26_ak_005"
    ak "Ha ha ha ha!{#ch26_ak_005}"

    # [SPRITE   lay21    image=+1017, level=160, dir=1A]
    # アキナ：あたしを捕まえられたら、
    $ show_sprites(("ak 1", "t 7"))
    voice "ch26_ak_006"
    ak "If you can catch me, I don't mind being taken away. Am I being too generous?{#ch26_ak_006}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：おい、春奈。
    $ show_sprites(("ak 1", "s 4 sad"))
    voice "ch26_s_100"
    s "Hey, Haruna. What are you saying? If it's my fault, I'll apologize.{#ch26_s_100}"

    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：サイトは相変わらず人がいいね。
    $ show_sprites(("ak 1 sad", "s 4 sad"))
    voice "ch26_ak_007"
    ak "Saito, you're still too kind. That's why everyone gets hurt.{#ch26_ak_007}"

    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：なっ！  [voice 12611]
    $ show_sprites(("ak 1 sad", "s 4 angry"))
    voice "ch26_s_101"
    s "Hah!{#ch26_s_101}"

    # [SPRITE   lay21    hide]
    # [LAYER    lay0     image=+654, level=160, dir=3A]
    # タバサ：……。
    t "…{#ch26_t_032}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：おい、タバサ。
    $ show_sprites(("t 7", "s 4 sad"))
    voice "ch26_s_102"
    s "Hey, Tabitha… Are you going to fight?{#ch26_s_102}"

    # タバサ：うん。  [voice 15701]
    voice "ch26_t_033"
    t "Mm."

    # サイト：相手は春奈なんだぞ。  [voice 12613]
    voice "ch26_s_103"
    s "But that's Haruna you're up against!{#ch26_s_103}"

    # タバサ：これはわたしの任務だから。  [voice 15702]
    voice "ch26_t_034"
    t "This is my mission.{#ch26_t_034}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：だからって……。  [voice 12614]
    $ show_sprites(("t 7", "s 2 sad"))
    voice "ch26_s_104"
    s "Even so…{#ch26_s_104}"

    menu:
        "I can't just stand by{#ch26_3_c_956_1}":
            jump ch26_3_scene_957
        "How can I leave Haruna like this?{#ch26_3_c_956_2}":
            jump ch26_3_scene_958
        "How can I let you fight alone?{#ch26_3_c_956_3}":
            jump ch26_3_scene_959

label ch26_3_scene_957:

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [LAYER    lay0     image=+654, level=160, dir=3A]
    # [BGM      bgm      play=+27]

    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night", new_music="t26")
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：ボーっと見てるわけにはいかないだろ。  [voice 12615]
    $ show_sprites(("t 7", "s 2 angry"))
    voice "ch26_s_105"
    s "I can't just stand here and stare, can I?{#ch26_s_105}"

    # [LAYER    lay0     image=+660, level=160, dir=3A]
    # タバサ：でも……。  [voice 15703]
    $ show_sprites(("t 7 sad", "s 2 angry"))
    voice "ch26_t_035"
    t "But…"

    # サイト：春奈を気絶させればいいんだろ？
    voice "ch26_s_106"
    s "We just need to knock Haruna out, right? I don't want either of you hurt.{#ch26_s_106}"

    # → next scene 960
    jump ch26_3_scene_960

label ch26_3_scene_958:

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [LAYER    lay0     image=+654, level=160, dir=3A]
    # [BGM      bgm      play=+27]

    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night", new_music="t26")
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：こんな春奈を放っておけるかよ。  [voice 12617]
    $ show_sprites(("t 7", "s 2 angry"))
    voice "ch26_s_107"
    s "I can't leave Haruna like this.{#ch26_s_107}"
    $ tndl(30)

    # [LAYER    lay0     image=+660, level=160, dir=3A]
    # タバサ：でも……。  [voice 15704]
    $ show_sprites(("t 7 sad", "s 2 angry"))
    voice "ch26_t_036"
    t "But…"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：ああ、分かってる。
    $ show_sprites(("t 7 sad", "s 2 sad"))
    voice "ch26_s_108"
    s "Yeah, I know. I never thought I'd feel such a strong urge to kill coming from her…{#ch26_s_108}"

    # サイト：今、目の前にいるのは、
    voice "ch26_s_109"
    s "The one in front of me now isn't the Haruna we know.{#ch26_s_109}"

    # [LAYER    lay0     image=+654, level=160, dir=3A]
    # タバサ：うん。  [voice 15705]
    $ show_sprites(("t 7", "s 2 sad"))
    voice "ch26_t_037"
    t "Mm."

    # → next scene 960
    jump ch26_3_scene_960

label ch26_3_scene_959:

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [LAYER    lay0     image=+654, level=160, dir=3A]
    # [BGM      bgm      play=+27]

    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night", new_music="t26")
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：お前だけが戦うのを見過ごせるかよ。  [voice 12620]
    $ show_sprites(("t 7", "s 2 angry"))
    voice "ch26_s_110"
    s "I can't stand by and watch you fight alone.{#ch26_s_110}"

    # [LAYER    lay0     image=+660, level=160, dir=3A]
    # タバサ：でも……。  [voice 15706]
    $ show_sprites(("t 7 sad", "s 2 angry"))
    voice "ch26_t_038"
    t "But…"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：いいんだ、手伝うよ。
    $ show_sprites(("t 7 sad", "s 2"))
    voice "ch26_s_111"
    s "It's fine. I'll help you. I'll fight carefully so I don't get in your way.{#ch26_s_111}"

    # [LAYER    lay0     image=+656, level=160, dir=3A]
    # タバサ：うん……。  [voice 15707]
    $ show_sprites(("t 7 happy", "s 2"))
    voice "ch26_t_039"
    t "Mm…{#ch26_t_039}"
    $ tndl(-30)

    # → next scene 960
    jump ch26_3_scene_960

label ch26_3_scene_960:

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # [LAYER    lay0     image=+660, level=160, dir=3A]
    # [BGM      bgm      play=+27]

    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night", new_music="t26")
    # サイト：（それにしても……。
    $ show_sprites(("t 7 sad", "s 2 angry"))
    th "Still… What on earth happened to Haruna?{#ch26_s_112}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：なあ、タバサ。
    $ show_sprites(("t 7 sad", "s 4 sad"))
    voice "ch26_s_113"
    s "Listen, Tabitha. I don't know what made Haruna turn out like this.{#ch26_s_113}"

    # サイト：タバサに引き渡せるかどうか、
    voice "ch26_s_114"
    s "I can't promise I'll hand her over to you. Is that all right?{#ch26_s_114}"

    # [LAYER    lay0     image=+654, level=160, dir=3A]
    # タバサ：うん。  [voice 15708]
    $ show_sprites(("t 7", "s 4 sad"))
    voice "ch26_t_040"
    t "Mm."

    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：よし、それじゃあ……。
    $ show_sprites(("t 7", "s 4 angry"))
    voice "ch26_s_115"
    s "All right, then… Derf, I'm drawing you!{#ch26_s_115}"

    play sound sfx_0065
    # [SPRITE   lay5     image=+467, level=148, dir=3B]
    # [SPRITE   lay5     level=148]
    # [LAYER    lay0     level=152]
    # デルフリンガー：いいぜ、相棒……。
    $ show_sprites(("t 7", "s 8"))
    voice "ch26_d_001"
    d "Sure, partner… This is getting strange again, isn't it?{#ch26_d_001}"

    # サイト：春奈のことだろ？
    voice "ch26_s_116"
    s "You mean Haruna? Don't worry, I'll go easy on her!{#ch26_s_116}"

    # デルフリンガー：手加減？
    voice "ch26_d_002"
    d "Hold back? What are you talking about? With that attitude, you'll lose, partner.{#ch26_d_002}"

    # [SPRITE   lay5     image=+473, level=148, dir=3B]
    # サイト：どういうことだよ？  [voice 12626]
    $ show_sprites(("t 7", "s 8 sad"))
    voice "ch26_s_117"
    s "What do you mean?{#ch26_s_117}"

    # デルフリンガー：すぐに分かるさ。
    voice "ch26_d_003"
    d "You'll see soon enough. My gut's screaming danger. If you want to live, you'd better fight for real.{#ch26_d_003}"

    # サイト：くそ……。  [voice 12627]
    voice "ch26_s_118"
    s "Damn…{#ch26_s_118}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay21    image=+1019, level=149, dir=1A]
    # アキナ：どれ、相談は終わったかい？
    $ show_sprites(("ak 1 happy",))
    voice "ch26_ak_008"
    ak "Well, done talking it over? Here I come!{#ch26_ak_008}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    call story_battle(960) from story_battle_960
    # [SPRITE   lay21    hide]
    # [SPRITE   lay19    hide]
    # [BG       stage    hide]
    # → next scene 961
    jump ch26_3_scene_961

label ch26_3_scene_961:

    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night", new_music="t24")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+25]

    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：勝った……か。  [voice 12628]
    $ show_sprites(("t 1", "s 2 sad"))
    voice "ch26_s_119"
    s "We won… did we?{#ch26_s_119}"

    # タバサ：勝った……。  [voice 15709]
    voice "ch26_t_041"
    t "We won…{#ch26_t_041}"

    # サイト：でも、なんで……。
    voice "ch26_s_120"
    s "But why… Why would Haruna…{#ch26_s_120}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：違う……。  [voice 136]
    $ show_sprites(("ak 1 sad", "s 2 sad"))
    voice "ch26_ak_009"
    ak "Wrong…{#ch26_ak_009}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+592, level=160, dir=1A]
    # タバサ：……！？  [voice 15710]
    $ show_sprites(("ak 1 sad", "t 1 angry"))
    voice "ch26_t_042"
    t "…!?"

    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：違うって、何がだよ？  [voice 12630]
    $ show_sprites(("ak 1 sad", "s 2 angry"))
    voice "ch26_s_121"
    s "Wrong? About what?{#ch26_s_121}"

    # アキナ：あたしは……。
    voice "ch26_ak_010"
    ak "I'm… not Haruna…{#ch26_ak_010}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BGM      bgm      play=+18]
    pause(1.0)
    $ play_bgm("t17", fadein=1.0, restart=True)
    # サイト：春奈じゃないって……。
    voice "ch26_s_122"
    s "Not Haruna…? You look exactly like Haruna to me!{#ch26_s_122}"

    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # アキナ：アハッ、アハハ……。
    $ show_sprites(("ak 1 happy", "s 2 angry"))
    voice "ch26_ak_011"
    ak "Ah ha, ah ha ha… Then let me tell you.{#ch26_ak_011}"

    # アキナ：あたしはハルナであってハルナじゃない。  [voice 139]
    voice "ch26_ak_012"
    ak "I am Haruna and not Haruna.{#ch26_ak_012}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：な、なに言ってんだよ、春奈？  [voice 12632]
    $ show_sprites(("ak 1 happy", "s 2 sad"))
    voice "ch26_s_123"
    s "What are you saying, Haruna?{#ch26_s_123}"

    # [SPRITE   lay21    image=+1017, level=160, dir=1A]
    # アキナ：あたしの名はアキナ。
    $ show_sprites(("ak 1", "s 2 sad"))
    voice "ch26_ak_013"
    ak "My name is Akina. I'm a separate personality created by Weatherby-sama…{#ch26_ak_013}"

    # サイト：ウェザリー？
    voice "ch26_s_124"
    s "Weatherby? A separate personality? Where did Haruna go?{#ch26_s_124}"

    # アキナ：あたしの中で眠ってるよ。
    voice "ch26_ak_014"
    ak "She's asleep inside me. While I'm awake, Haruna is always sleeping.{#ch26_ak_014}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：う、嘘を言うな。  [voice 12634]
    $ show_sprites(("ak 1", "s 2 angry"))
    voice "ch26_s_125"
    s "Don't lie!{#ch26_s_125}"

    # アキナ：嘘じゃないさ。
    voice "ch26_ak_015"
    ak "I'm not lying. Surely you've figured out who the bomber is by now?{#ch26_ak_015}"

    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # アキナ：それはあたしさ。  [voice 143]
    $ show_sprites(("ak 1 happy", "s 2 angry"))
    voice "ch26_ak_016"
    ak "It's me.{#ch26_ak_016}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：爆弾使い？
    $ show_sprites(("ak 1 happy", "s 2 sad"))
    voice "ch26_s_126"
    s "The bomber? No way…{#ch26_s_126}"

    menu:
        "Weatherby…{#ch26_3_c_961_1}":
            jump ch26_3_scene_962
        "Separate personality…{#ch26_3_c_961_2}":
            jump ch26_3_scene_963
        "The bomber's identity…{#ch26_3_c_961_3}":
            jump ch26_3_scene_964

label ch26_3_scene_962:

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # [BGM      bgm      play=+18]

    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night", new_music="t17")
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：ウェザリーって……。  [voice 12636]
    $ show_sprites(("ak 1 happy", "s 4 sad"))
    voice "ch26_s_127"
    s "Weatherby, you say…{#ch26_s_127}"

    # [SPRITE   lay21    hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：劇場の。  [voice 15711]
    $ show_sprites(("t 1", "s 4 sad"))
    voice "ch26_t_043"
    t "From the theater.{#ch26_t_043}"

    # サイト：そう、劇を主催していた
    voice "ch26_s_128"
    s "Right—that Weatherby who put on the play, isn't it?{#ch26_s_128}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：あっ、そういえば春奈が……。
    $ show_sprites(("t 1", "s 2 sad"))
    voice "ch26_s_129"
    s "Ah, now that I think of it—Haruna said she'd met Weatherby somewhere…{#ch26_s_129}"

    # サイト：あれは記憶が混乱していたからなのか？  [voice 12639]
    voice "ch26_s_130"
    s "Was that because her memory was confused?{#ch26_s_130}"

    # → next scene 965
    jump ch26_4

label ch26_3_scene_963:

    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [BGM      bgm      play=+18]

    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night", new_music="t17")
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：別人格って……。  [voice 12640]
    $ show_sprites(("ak 1 happy", "s 4 sad"))
    voice "ch26_s_131"
    s "A separate personality, you say…{#ch26_s_131}"

    # サイト：そんな、別の人格を植えつけるような真似、
    voice "ch26_s_132"
    s "Is it really that easy to implant another personality?{#ch26_s_132}"

    # サイト：あのアキナって奴、どう見たって
    voice "ch26_s_133"
    s "This Akina girl's nothing like Haruna, is she?{#ch26_s_133}"

    # [SPRITE   lay21    hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：人の感情はそんな簡単なものではない。  [voice 15712]
    $ show_sprites(("t 1", "s 4 sad"))
    voice "ch26_t_044"
    t "Human emotions aren't that simple.{#ch26_t_044}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：そりゃそうだけど……。
    $ show_sprites(("t 1", "s 2 sad"))
    voice "ch26_s_134"
    s "I know, but—Haruna would never enjoy hurting people.{#ch26_s_134}"

    # タバサ：高度な魔法を使えば、あるいは……。  [voice 15713]
    voice "ch26_t_045"
    t "With advanced magic, perhaps…{#ch26_t_045}"

    # サイト：魔法……。  [voice 12644]
    voice "ch26_s_135"
    s "Magic…{#ch26_s_135}"

    # → next scene 965
    jump ch26_4

label ch26_3_scene_964:

    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [BGM      bgm      play=+18]

    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night", new_music="t17")
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：爆弾使いの正体って……。  [voice 12645]
    $ show_sprites(("ak 1 happy", "s 4 sad"))
    voice "ch26_s_136"
    s "The bomber's identity, you say…{#ch26_s_136}"

    # サイト：春奈は爆弾使いになって喜ぶような
    voice "ch26_s_137"
    s "Haruna isn't the type to be happy about becoming a bomber…{#ch26_s_137}"

    # [SPRITE   lay21    hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：別人格。
    $ show_sprites(("t 1", "s 4 sad"))
    voice "ch26_t_046"
    t "A separate personality. That isn't Haruna.{#ch26_t_046}"

    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：くそ……。
    $ show_sprites(("t 1", "s 4 angry"))
    voice "ch26_s_138"
    s "Damn… What a terrible thing to do…{#ch26_s_138}"

    # → next scene 965
    jump ch26_4

    # ==== КОНЕЦ ЧАСТИ 3 ====
    jump ch26_4
    return

