# Глава 27, часть 2 (сцены 985–993): распределение ролей, чары Табасы, засада.
# Источник: ps2_source/chapters/chapter_28_ハルナの秘密.txt (SCENE 985-993).

label ch27_2:
    $ show_sprites(None)

label ch27_2_scene_985:

    # [SPRITE   lay8     image=+797, level=160, dir=2A]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # [BGM      bgm      play=+21]

    # [BG       stage    image=+35, level=200]
    $ fade_fx("royal_reception_room", new_music="t20")
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：とにかく俺は納得してないですからね。  [voice 12770]
    $ show_sprites(("h 4", "s 3 sad"))
    voice "ch27_s_062"
    s "Anyway, I'm not convinced!{#ch27_s_062}"

    # [SPRITE   lay8     hide]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：ちょっと、サイト。
    $ show_sprites(("l 1", "s 3 sad"))
    voice "ch27_l_045"
    l "Hey, Saito. It seems you and I have a difference of opinion about Void magic, don't we?{#ch27_l_045}"

    # サイト：見解の相違ってなんのことだよ？
    voice "ch27_s_063"
    s "A difference of opinion? You're planning to blow up all of Tristania along with the enemy troops who sneaked in, aren't you?{#ch27_s_063}"

    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # ルイズ：だーかーらぁ、そうじゃないって。
    $ show_sprites(("l 3 sad", "s 3 sad"))
    voice "ch27_l_046"
    l "I keep telling you, that's not it! I'm going to use a different spell, so don't worry.{#ch27_l_046}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：別の魔法？  [voice 12772]
    $ show_sprites(("l 3 sad", "s 1 sad"))
    voice "ch27_s_064"
    s "A different spell?{#ch27_s_064}"

    # [SPRITE   lay1     image=+337, level=160, dir=2A]
    # ルイズ：そ、別の魔法よ。  [voice 6946]
    $ show_sprites(("l 3 happy", "s 1 sad"))
    voice "ch27_l_047"
    l "Y-Yes, a different spell.{#ch27_l_047}"

    # サイト：（別な魔法って、一体どんな魔法だよ……）
    th "What kind of 'different spell' could that be…?{#ch27_s_065}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # → next scene 986
    jump ch27_2_scene_986

label ch27_2_scene_986:

    # [BG       stage    image=+62, level=200]
    $ fade_fx("royal_hallway", new_music="t2")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+3]

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：なあ、いったいどうするつもりなんだよ？  [voice 12773]
    $ show_sprites(("l 1", "s 3 sad"))
    voice "ch27_s_066"
    s "Say—what are you actually planning?{#ch27_s_066}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：だーかーらぁ、サイトは心配しなくたって
    $ show_sprites(("l 1 sad", "s 3 sad"))
    voice "ch27_l_048"
    l "I've told you—you don't need to worry, Saito.{#ch27_l_048}"

    # サイト：そんなこといったって、心配だろ？
    voice "ch27_s_067"
    s "How can I not worry? One wrong move and the whole capital could go up in smoke!{#ch27_s_067}"

    # ルイズ：そんなことするわけないでしょ。
    voice "ch27_l_049"
    l "I'm not going to do that. How many times do I have to tell you!?{#ch27_l_049}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：あんまりしつこいこと言ってると、
    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch27_l_050"
    l "If you keep nagging, I'll blow you away first!{#ch27_l_050}"

    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # サイト：あのなぁーっ！？  [voice 12775]
    $ show_sprites(("l 3 angry", "s 3 angry"))
    voice "ch27_s_068"
    s "Hey!!{#ch27_s_068}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：ほら、みんながいるわよ。
    $ show_sprites(("l 3", "s 3 angry"))
    voice "ch27_l_051"
    l "See? Everyone's here. Enough—this discussion is over!{#ch27_l_051}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：おしまいって……。  [voice 12776]
    $ show_sprites(("l 3", "s 3 sad"))
    voice "ch27_s_069"
    s "Over, you say…{#ch27_s_069}"

    # サイト：（確かに、キュルケ達がいる前で、
    th "True—we can't talk about Void magic in front of Kirche and the others…{#ch27_s_070}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：あっ、ダーリン！  [voice 3590]
    $ show_sprites(("k 1",))
    voice "ch27_k_022"
    k "Ah, darling!{#ch27_k_022}"

    # キュルケ：女王陛下のところまでわざわざ出向いて、
    voice "ch27_k_023"
    k "You went all the way to the Queen—what did you do!?{#ch27_k_023}"

    # [SPRITE   lay6     x=-96, y=0]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：俺がじゃなくて、ルイズがお姫さまに用が
    $ show_sprites(("k 1", "s 1"))
    voice "ch27_s_071"
    s "It wasn't me—Louise had business with the princess.{#ch27_s_071}"

    # キュルケ：ふーん……。
    voice "ch27_k_024"
    k "Hmm… Louise is surprisingly well connected, isn't she?{#ch27_k_024}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：意外と、ってなによっ！
    $ show_sprites(("l 1 angry", "s 1"))
    voice "ch27_l_052"
    l "What do you mean, 'surprisingly'!? I'll have you know I'm…!!{#ch27_l_052}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：まあ、いいわ。
    $ show_sprites(("l 1", "s 1"))
    voice "ch27_l_053"
    l "Well, whatever. More importantly, let's divide up our roles.{#ch27_l_053}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：役割分担って、何の話だよ？  [voice 12778]
    voice "ch27_s_072"
    s "Divide up roles—what are you talking about?{#ch27_s_072}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：決まってるでしょ？
    $ show_sprites(("l 3", "s 1"))
    voice "ch27_l_054"
    l "Isn't it obvious? We need to decide who fights whom.{#ch27_l_054}"

    # ルイズ：トリステインの外からは、
    voice "ch27_l_055"
    l "Reconquista is closing in from outside Tristain, and Akina is rampaging inside.{#ch27_l_055}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：へっ？
    $ show_sprites(("l 3", "s 3 sad"))
    voice "ch27_s_073"
    s "Huh? Shouldn't we all rush to take down Akina first?{#ch27_s_073}"

    # ルイズ：そんなことしてたら、わたしの呪文の準備が
    voice "ch27_l_056"
    l "If we do that, I might not have time to prepare my spell. And how would we even find Akina?{#ch27_l_056}"

    # ルイズ：それよりは、少し考え方を変えて、
    voice "ch27_l_057"
    l "Let's try a different approach. We'll take on the air fleet, and when Akina comes to stop us, we'll take her down.{#ch27_l_057}"

    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：そう言われてみればそうだな。
    $ show_sprites(("l 3", "s 3"))
    voice "ch27_s_074"
    s "When you put it that way… Even if Akina doesn't show, we can handle the fleet first and deal with her later.{#ch27_s_074}"

    # ルイズ：じゃ、二手に分けるわよ。
    voice "ch27_l_058"
    l "Then we'll split in two. One team for Akina, one for the air fleet.{#ch27_l_058}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：ねえ、ルイズ。
    $ show_sprites(("l 3", "k 1 sad"))
    voice "ch27_k_025"
    k "Hey, Louise. Are we really okay splitting up?{#ch27_k_025}"

    # キュルケ：空中艦隊の相手は全員がかりでも無理よ。
    voice "ch27_k_026"
    k "Even all of us together wouldn't stand a chance against that fleet. And you want to split up…{#ch27_k_026}"

    # [SPRITE   lay1     image=+304, level=160, dir=1A]
    # ルイズ：まあ、その辺はわたしに任せてよ。
    $ show_sprites(("l 1 happy", "k 1 sad"))
    voice "ch27_l_059"
    l "Well, leave that part to me. I have a trump card.{#ch27_l_059}"

    # キュルケ：とっておきって？  [voice 3595]
    voice "ch27_k_027"
    k "A trump card?{#ch27_k_027}"

    # ルイズ：それを言ったら、意味ないじゃない？
    voice "ch27_l_060"
    l "If I told you, it wouldn't be a trump card, would it? So—I'll take the air fleet; Tabitha takes Akina…{#ch27_l_060}"

    # [SPRITE   lay6     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：うん。  [voice 15741]
    $ show_sprites(("l 1 happy", "t 1"))
    voice "ch27_t_011"
    t "Mm."

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：サイトとキュルケはどうするの？  [voice 6960]
    $ show_sprites(("l 1", "t 1"))
    voice "ch27_l_061"
    l "What about you two, Saito and Kirche?{#ch27_l_061}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay6     image=+713, level=160, dir=2A]
    # キュルケ：えーっ！？
    $ show_sprites(("l 1", "k 4 angry"))
    voice "ch27_k_028"
    k "What!? I can't team up with my darling? Why not?{#ch27_k_028}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：理由なんてないわよ。
    $ show_sprites(("l 3", "k 4 angry"))
    voice "ch27_l_062"
    l "There's no reason. It's my strategy.{#ch27_l_062}"

    # [SPRITE   lay6     image=+715, level=160, dir=2A]
    # キュルケ：わ、分かったわよ。  [voice 3597]
    $ show_sprites(("l 3", "k 4 sad"))
    voice "ch27_k_029"
    k "I-I understand.{#ch27_k_029}"

    # ルイズ：で、サイトはわたしとタバサ、
    voice "ch27_l_063"
    l "So, Saito, who do you want to team up with, me or Tabitha?{#ch27_l_063}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：（どっちと組みたいって……。
    $ show_sprites(("l 3", "s 3 sad"))
    th "Who do I want to team up with…? Shouldn't we be choosing based on who we'll be fighting?{#ch27_s_075}"

    # [SPRITE   lay1     hide]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch27_t_012}"

    # サイト：（そうだなぁ……。
    $ show_sprites(("t 1 sad", "s 3 sad"))
    th "Hmm… Louise says she'll use Void, which worries me…{#ch27_s_076}"

    # サイト：（タバサは火傷が治ってるとはいえ、
    th "Tabitha's burns have healed, but she's not at full strength, so I'm worried…{#ch27_s_077}"

    # サイト：（そんなわけで、どちらかというと、
    th "So, honestly, I'm far more worried about Tabitha…{#ch27_s_078}"

    # サイト：うーん……。  [voice 12781]
    voice "ch27_s_079"
    s "Hmm…"

    menu:
        "I guess Louise, after all…{#ch27_2_c_986_1}":
            jump ch27_2_scene_987
        "I guess Tabitha, after all…{#ch27_2_c_986_2}":
            jump ch27_2_scene_988
        "Sorry, Kirche, you decide first{#ch27_2_c_986_3}":
            jump ch27_2_scene_989

label ch27_2_scene_987:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # [BGM      bgm      play=+3]

    # [BG       stage    image=+62, level=200]
    $ fade_fx("royal_hallway", new_music="t2")
    # [SPRITE   lay5     image=+425, level=160, dir=2A]
    # サイト：やっぱり、ルイズかな。  [voice 12782]
    $ show_sprites(("t 1 sad", "s 3 happy"))
    voice "ch27_s_080"
    s "I think… Louise, after all.{#ch27_s_080}"

    # サイト：（空中艦隊を相手にするとか言ってるけど、
    th "She says she'll fight the air fleet, but Void's power worries me…{#ch27_s_081}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay6     image=+713, level=160, dir=2A]
    # キュルケ：ちょっと、ダーリン！  [voice 3598]
    $ show_sprites(("k 4 angry", "s 3 happy"))
    voice "ch27_k_030"
    k "Hey, darling!{#ch27_k_030}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：な、なんだよ……。  [voice 12783]
    $ show_sprites(("k 4 angry", "s 3 sad"))
    voice "ch27_s_082"
    s "Wh-What is it…?{#ch27_s_082}"

    # キュルケ：ダーリンはタバサと組んで。
    voice "ch27_k_031"
    k "You team up with Tabitha, darling. I'll go with Louise.{#ch27_k_031}"

    # サイト：えっ、でも俺がタバサと組んだら……。
    voice "ch27_s_083"
    s "Eh, but if I team with Tabitha… It'll be like last time…{#ch27_s_083}"

    # [SPRITE   lay6     hide]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # タバサ：今度は大丈夫……。  [voice 15742]
    $ show_sprites(("t 1 sad", "s 3 sad"))
    voice "ch27_t_013"
    t "It'll be fine this time…{#ch27_t_013}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：ということで、ルイズとはあたしが組むから。  [voice 3600]
    $ show_sprites(("k 4", "s 3 sad"))
    voice "ch27_k_032"
    k "So—I'll be with Louise.{#ch27_k_032}"

    # → next scene 990
    jump ch27_2_scene_990

label ch27_2_scene_988:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # [BGM      bgm      play=+3]

    # [BG       stage    image=+62, level=200]
    $ fade_fx("royal_hallway", new_music="t2")
    # [SPRITE   lay5     image=+425, level=160, dir=2A]
    # サイト：やっぱり、タバサかな。  [voice 12785]
    $ show_sprites(("t 1 sad", "s 3 happy"))
    voice "ch27_s_084"
    s "I think… Tabitha, after all.{#ch27_s_084}"

    # [LAYER    lay0     image=+590, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch27_t_014}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：（アキナの相手は急がなくちゃならないけれど、
    $ show_sprites(("t 1 happy", "s 1"))
    th "Akina needs dealing with quickly, but the fleet won't arrive for a while yet…{#ch27_s_085}"

    # サイト：（それに、アキナを倒したあと、春奈の身柄を
    th "And after Akina's down, I need to be there when they decide Haruna's fate…{#ch27_s_086}"

    # サイト：（あと何より、タバサが無茶しないかどうかが
    th "More than anything, I'm worried Tabitha will overdo it…{#ch27_s_087}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：いい判断をしたわね、ダーリン。  [voice 3601]
    $ show_sprites(("k 4", "s 1"))
    voice "ch27_k_033"
    k "Good choice, darling.{#ch27_k_033}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：ん？
    $ show_sprites(("k 4", "s 3 sad"))
    voice "ch27_s_088"
    s "Hmm? Why?{#ch27_s_088}"

    # キュルケ：だって、タバサが喜んでるもの。  [voice 3602]
    voice "ch27_k_034"
    k "Because Tabitha is happy.{#ch27_k_034}"

    # [SPRITE   lay6     hide]
    # [LAYER    lay0     image=+596, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch27_t_015}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # ルイズ：それって、わたしはどうでもいいわけ？  [voice 6963]
    $ show_sprites(("l 3 sad", "s 3 sad"))
    voice "ch27_l_064"
    l "So I don't matter, do I?{#ch27_l_064}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：い、いやそんなこと無いって。
    $ show_sprites(("l 3 sad", "s 1"))
    voice "ch27_s_089"
    s "N-No, that's not it! Well then—Kirche, take care of Louise, please.{#ch27_s_089}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：任せといて、ダーリン。
    $ show_sprites(("k 1", "s 1"))
    voice "ch27_k_035"
    k "Leave it to me, darling. I'll keep a close eye on Louise.{#ch27_k_035}"

    # → next scene 990
    jump ch27_2_scene_990

label ch27_2_scene_989:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # [BGM      bgm      play=+3]

    # [BG       stage    image=+62, level=200]
    $ fade_fx("royal_hallway", new_music="t2")
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：ごめん、キュルケが先に決めて。  [voice 12788]
    $ show_sprites(("t 1 sad", "s 1 sad"))
    voice "ch27_s_090"
    s "Sorry, Kirche. You pick first.{#ch27_s_090}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay6     image=+713, level=160, dir=2A]
    # キュルケ：えーっ！？
    $ show_sprites(("k 4 angry", "s 1 sad"))
    voice "ch27_k_036"
    k "What!? This is when a man has to make up his mind, darling!{#ch27_k_036}"

    # サイト：そうは言うけど……。
    voice "ch27_s_091"
    s "I know, but… I want to be with both of them, you see…{#ch27_s_091}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：じゃあ、ダーリンはタバサと組むべきね。  [voice 3605]
    $ show_sprites(("k 1", "s 1 sad"))
    voice "ch27_k_037"
    k "Then you should go with Tabitha, darling.{#ch27_k_037}"

    # サイト：えっ、なんで？  [voice 12790]
    voice "ch27_s_092"
    s "Eh, why?{#ch27_s_092}"

    # キュルケ：ああ見えて、タバサはダーリンと
    voice "ch27_k_038"
    k "You'd never guess it, darling, but Tabitha wants to team up with you.{#ch27_k_038}"

    # [SPRITE   lay6     hide]
    # [LAYER    lay0     image=+596, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch27_t_016}"

    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：分かった。
    $ show_sprites(("t 1 shy", "s 3"))
    voice "ch27_s_093"
    s "Got it. We're a team, then, Tabitha.{#ch27_s_093}"

    # [LAYER    lay0     image=+590, level=160, dir=1A]
    # タバサ：うん……。  [voice 15743]
    $ show_sprites(("t 1 happy", "s 3"))
    voice "ch27_t_017"
    t "…Mm."

    # [LAYER    lay0     hide]
    # → next scene 990
    jump ch27_2_scene_990

label ch27_2_scene_990:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # [BGM      bgm      play=+3]

    # [BG       stage    image=+62, level=200]
    $ fade_fx("royal_hallway", new_music="t2")
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：じゃあ、ダーリン、タバサ。
    $ show_sprites(("k 1", "s 3 sad"))
    voice "ch27_k_039"
    k "Well then, darling, Tabitha—take care of Haruna.{#ch27_k_039}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：ああ、分かった。
    $ show_sprites(("k 1", "s 1"))
    voice "ch27_s_094"
    s "Yeah, got it. Louise, Kirche, I'm counting on you.{#ch27_s_094}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：もう、バカ使い魔はご主人様を信じていれば
    $ show_sprites(("l 3", "s 1"))
    voice "ch27_l_065"
    l "Honestly—you just need to trust your mistress, you silly familiar.{#ch27_l_065}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：それにタバサに何かしたら、
    $ show_sprites(("l 3 angry", "s 1"))
    voice "ch27_l_066"
    l "And if you do anything to Tabitha, you'll be punished later!{#ch27_l_066}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：何もしないって。  [voice 12793]
    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch27_s_095"
    s "I won't do anything.{#ch27_s_095}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # [BGM      bgm      stop=1000]

    # [BG       stage    image=+62, level=200]
    $ fade_fx("royal_hallway", new_music="t14", restart_music=True)
    # [TRANS trans("crossfade", 1000)]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # [BGM      bgm      play=+15]

    # サイト：さて……。  [voice 12794]
    $ show_sprites(("t 1 sad", "s 1"))
    voice "ch27_s_096"
    s "Well then…{#ch27_s_096}"

    # サイト：アキナは、こっちが屋上で変な動きを
    voice "ch27_s_097"
    s "If we make a scene on the roof, we can probably lure Akina out—but…{#ch27_s_097}"

    # サイト：でも、タバサの体は大丈夫なのか？
    voice "ch27_s_098"
    s "But are you really up to it, Tabitha? Your burns may have healed, but you're still getting your strength back, right?{#ch27_s_098}"

    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch27_t_018}"

    # サイト：やっぱり、不安なのか？  [voice 12797]
    voice "ch27_s_099"
    s "You're still worried?{#ch27_s_099}"

    # タバサ：……うん。  [voice 15744]
    voice "ch27_t_019"
    t "…Mm."

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：俺としては、タバサに無理はして
    $ show_sprites(("t 1 sad", "s 3 sad"))
    voice "ch27_s_100"
    s "I don't want you to push yourself too hard, Tabitha…{#ch27_s_100}"

    # タバサ：……。
    t "…{#ch27_t_020}"

    # → next scene 991
    $ check_kiss()
    if zero_kiss:
        jump ch27_2_scene_991
    jump ch27_2_scene_992

    # checkKiss(): ветка 991/992 — zero_kiss не портирован; идём по ветке zero_kiss (991), как в гл.12
label ch27_2_scene_991:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # [BGM      bgm      play=+15]

    # [BG       stage    image=+62, level=200]
    $ fade_fx("royal_hallway", new_music="t14")
    # [LAYER    lay0     image=+596, level=160, dir=1A]
    # タバサ：……あの。  [voice 15745]
    $ show_sprites(("t 1 shy", "s 3 sad"))
    voice "ch27_t_021"
    t "…Um.{#ch27_t_021}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：ん？
    voice "ch27_s_101"
    s "Hmm? What's wrong?{#ch27_s_101}"

    # タバサ：おまじない。  [voice 15746]
    voice "ch27_t_022"
    t "A charm.{#ch27_t_022}"

    # サイト：おまじない？  [voice 12800]
    voice "ch27_s_102"
    s "A charm?{#ch27_s_102}"

    # タバサ：うん。
    voice "ch27_t_023"
    t "Mm. I want a charm.{#ch27_t_023}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：えっと、俺にできることならするけど……？  [voice 12801]
    $ show_sprites(("t 1 shy", "s 1 sad"))
    voice "ch27_s_103"
    s "Um, I'll do what I can, but…?{#ch27_s_103}"

    # タバサ：あなたじゃなきゃダメ。  [voice 15748]
    voice "ch27_t_024"
    t "It has to be you.{#ch27_t_024}"

    # [SPRITE   lay5     image=+392, level=160, dir=1A]
    # サイト：そっか。
    $ show_sprites(("t 1 shy", "s 1 happy"))
    voice "ch27_s_104"
    s "I see. Then what should I do?{#ch27_s_104}"

    # タバサ：目を閉じていて。  [voice 15749]
    voice "ch27_t_025"
    t "Close your eyes.{#ch27_t_025}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：えっ、そんなことでいいの？
    $ show_sprites(("t 1 shy", "s 1"))
    voice "ch27_s_105"
    s "Eh? That's all? Well then, I'll close them…{#ch27_s_105}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # タバサ：……。
    t "…{#ch27_t_026}"

    # サイト：本当にいいのか？  [voice 12804]
    $ show_sprites(None)
    voice "ch27_s_106"
    s "Are you sure?{#ch27_s_106}"

    # タバサ：うん。  [voice 15750]
    voice "ch27_t_027"
    t "Mm."

    # サイト：（何をするつもりなんだろ？）
    th "What is she going to do…?{#ch27_s_107}"

    # [EVENT_CG event    image=+245, level=80]
    $ dissolve_fx("t_kiss", type="cg")
    # [TRANS trans("crossfade", 1000)]
    # タバサ：（……チュッ）  [voice 15751]
    voice "ch27_t_028"
    th "…Mwah.{#ch27_t_028}"

    # サイト：えっ、ええーっ？
    voice "ch27_s_108"
    s "Eh? Ehh!? W-What did you just do!?{#ch27_s_108}"

    # [LAYER    white    image=+2, level=0]

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+427, level=160, dir=2A]
    # [LAYER    lay0     image=+596, level=160, dir=1A]
    # [BG       stage    image=+62, level=200]
    $ flash_fx("royal_hallway", flash_timing=(2.0, 0.0, 1.0))
    # [EVENT_CG event    hide]
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # タバサ：……。
    t "…{#ch27_t_029}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：あ、あの……。
    $ show_sprites(("t 1 shy", "s 3 sad"))
    voice "ch27_s_109"
    s "U-Um… I just felt something really soft…{#ch27_s_109}"

    # タバサ：……。
    t "…{#ch27_t_030}"

    # [SPRITE   lay5     image=+431, level=160, dir=2A]
    # サイト：こっ、これはひょっとして……。
    $ show_sprites(("t 1 shy", "s 3 shy"))
    voice "ch27_s_110"
    s "W-Wait, was that…? A k-k-k…{#ch27_s_110}"

    # タバサ：……い、言わないで。
    voice "ch27_t_031"
    t "…D-Don't say it. It's embarrassing.{#ch27_t_031}"

    # サイト：恥ずかしいって……。  [voice 12808]
    voice "ch27_s_111"
    s "Embarrassing, you say…{#ch27_s_111}"

    # [SPRITE   lay5     image=+398, level=160, dir=1A]
    # サイト：もし良かったら、今のおまじない。
    $ show_sprites(("t 1 shy", "s 1 shy"))
    voice "ch27_s_112"
    s "If it's all right… Could you do that charm again?{#ch27_s_112}"

    # タバサ：ダ、ダメ。  [voice 15753]
    voice "ch27_t_032"
    t "N-No.{#ch27_t_032}"

    # [SPRITE   lay5     image=+425, level=160, dir=2A]
    # サイト：そ、そっか……。
    $ show_sprites(("t 1 shy", "s 3 happy"))
    voice "ch27_s_113"
    s "O-Oh… Ha ha ha…{#ch27_s_113}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # → next scene 993
    jump ch27_2_scene_993

label ch27_2_scene_992:

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [LAYER    lay0     image=+594, level=160, dir=1A]
    # [BGM      bgm      play=+15]

    # [BG       stage    image=+62, level=200]
    $ fade_fx("royal_hallway", new_music="t14")
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：うん、大丈夫。  [voice 15754]
    $ show_sprites(("t 1", "s 3 sad"))
    voice "ch27_t_033"
    t "Mm, I'm fine."

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：だったらいいんだけど……。
    voice "ch27_s_114"
    s "Then that's fine… But don't overdo it, okay?{#ch27_s_114}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # → next scene 993
    jump ch27_2_scene_993

label ch27_2_scene_993:

    # [BG       stage    image=+61, level=200]
    $ fade_fx("town_square_ruined", new_music="t27")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+28]

    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：街に出たのはいいけれど……。
    $ show_sprites(("t 1", "s 4 sad"))
    voice "ch27_s_115"
    s "Well, we're out in the city now… But will Akina really come looking for us?{#ch27_s_115}"

    # タバサ：来る。  [voice 15755]
    voice "ch27_t_034"
    t "She'll come.{#ch27_t_034}"

    # [SPRITE   lay5     image=+434, level=160, dir=2B]
    # サイト：言い切ったね。  [voice 12813]
    $ show_sprites(("t 1", "s 4"))
    voice "ch27_s_116"
    s "You sound sure.{#ch27_s_116}"

    # タバサ：わたしがハルナを狙っていることを、
    voice "ch27_t_035"
    t "I spread word that I'm targeting Haruna.{#ch27_t_035}"

    # タバサ：狙ってくるのはわたし。  [voice 15757]
    voice "ch27_t_036"
    t "The one she'll go after is me.{#ch27_t_036}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：自らエサになるって作戦か……。
    $ show_sprites(("t 1", "s 4 sad"))
    voice "ch27_s_117"
    s "So you're using yourself as bait…? Tell me, are your missions always this hard?{#ch27_s_117}"

    # タバサ：つらい。
    voice "ch27_t_037"
    t "Yes. But it's a little easier this time.{#ch27_t_037}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：なんで？  [voice 12815]
    $ show_sprites(("t 1", "s 2"))
    voice "ch27_s_118"
    s "Why?{#ch27_s_118}"

    # [LAYER    lay0     image=+596, level=160, dir=1A]
    # タバサ：サイトがいるから。  [voice 15759]
    $ show_sprites(("t 1 shy", "s 2"))
    voice "ch27_t_038"
    t "Because you're here, Saito.{#ch27_t_038}"

    # [SPRITE   lay5     image=+409, level=160, dir=1B]
    # サイト：……。  [voice 12816]
    $ show_sprites(("t 1 shy", "s 2 shy"))
    voice "ch27_s_119"
    s "…{#ch27_s_119}"

    # [LAYER    lay0     image=+592, level=160, dir=1A]
    # タバサ：……来た。  [voice 15760]
    $ show_sprites(("t 1 angry", "s 2 shy"))
    voice "ch27_t_039"
    t "…She's here.{#ch27_t_039}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：えっ？  [voice 12817]
    $ show_sprites(("t 1 angry", "s 2 sad"))
    voice "ch27_s_120"
    s "Eh?{#ch27_s_120}"

    # アキナ：アッハハハッ、ハハーッ！
    voice "ch27_ak_003"
    ak "Ah ha ha ha! Ha ha! A-ha-ha-ha!!{#ch27_ak_003}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：この声は、まさか？  [voice 12818]
    $ show_sprites(("t 1 angry", "s 2 angry"))
    voice "ch27_s_121"
    s "That voice—could it be?{#ch27_s_121}"

    # タバサ：うん。  [voice 15761]
    voice "ch27_t_040"
    t "Mm."

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BGM      bgm      play=+18]
    pause(1.0)
    $ play_bgm("t17", fadein=1.0, restart=True)
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # アキナ：アハハッ、見つけたわよーっ？  [voice 156]
    $ show_sprites(("ak 1 happy",))
    voice "ch27_ak_004"
    ak "Ah ha—found you!{#ch27_ak_004}"

    # [SPRITE   lay21    x=-96, y=0]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：というか、お前……。
    $ show_sprites(("ak 1 happy", "s 2 sad"))
    voice "ch27_s_122"
    s "I mean—how did you know we were here?{#ch27_s_122}"

    # [SPRITE   lay21    image=+1017, level=160, dir=1A]
    # アキナ：おまえ達の動向は、このあたしが逐一監視
    $ show_sprites(("ak 1", "s 2 sad"))
    voice "ch27_ak_005"
    ak "I've been watching your every move!{#ch27_ak_005}"

    # アキナ：タバサがあたしの命を狙ってるんだって？
    voice "ch27_ak_006"
    ak "So Tabitha wants to kill me? She'd need another million years to stand a chance!{#ch27_ak_006}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：おいおい、春奈はまだ１０代だって。  [voice 12820]
    $ show_sprites(("ak 1", "s 4 sad"))
    voice "ch27_s_123"
    s "Hey now—Haruna's still a teenager.{#ch27_s_123}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+658, level=160, dir=3A]
    # タバサ：今度は倒す。  [voice 15762]
    $ show_sprites(("ak 1", "t 7 angry"))
    voice "ch27_t_041"
    t "This time I'll defeat you.{#ch27_t_041}"

    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # アキナ：へぇーっ、そりゃあ楽しみだね。  [voice 159]
    $ show_sprites(("ak 1 happy", "t 7 angry"))
    voice "ch27_ak_007"
    ak "Oh, I can't wait.{#ch27_ak_007}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：デルフッ、抜くぞっ！  [voice 12821]
    $ show_sprites(("ak 1 happy", "s 2 angry"))
    voice "ch27_s_124"
    s "Derf, I'm drawing you!{#ch27_s_124}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    call story_battle(993) from story_battle_993
    # [SPRITE   lay5     hide]
    # [SPRITE   lay21    hide]
    # [BG       stage    hide]
    # → next scene 994
    jump ch27_3

    # ==== КОНЕЦ ЧАСТИ 2 ====
    jump ch27_3
    return

