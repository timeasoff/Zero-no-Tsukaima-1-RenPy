# Глава 19, часть 2 (сцены 750–763): поцелуй, иллюзорный флот, Уэзерби.
# Источник: ps2_source/chapters/chapter_20_小悪魔と春風の協奏曲.txt (SCENE 750-763).

label ch19_2:
    $ show_sprites(None)

label ch19_2_scene_750:

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t27")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+28]

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：それじゃみんな、手筈は分かってるわね？  [voice 6475]
    $ show_sprites(("l 1",))
    voice "ch19_l_214"
    l "So, everyone knows the plan, right?{#ch19_l_214}"

    # [SPRITE   lay1     x=-96, y=0]
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：まずはルイズとキュルケが屋上をめざす……。
    $ show_sprites(("l 1", "s 2"))
    voice "ch19_s_286"
    s "First, Louise and Kirche head for the rooftop… Right?{#ch19_s_286}"

    # ルイズ：そうね。
    voice "ch19_l_215"
    l "Right. You and Tabitha make your way to the headmaster's office, making sure you're noticed.{#ch19_l_215}"

    # サイト：ウェザリー達の注意をこっちに向けるため
    voice "ch19_s_287"
    s "To draw Weatherby's attention our way, yeah?{#ch19_s_287}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：そして、わたしは例の魔法を使うわ。
    $ show_sprites(("l 3", "s 2"))
    voice "ch19_l_216"
    l "And I'll use that spell. It should throw the enemies in the academy into confusion.{#ch19_l_216}"

    # ルイズ：サイトは混乱に乗じて、ウェザリーと
    voice "ch19_l_217"
    l "You'll use the confusion to restrain Weatherby and Akina.{#ch19_l_217}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+715, level=160, dir=2A]
    # キュルケ：ねぇ、例の魔法って何？  [voice 3342]
    $ show_sprites(("l 3", "k 4 sad"))
    voice "ch19_k_049"
    k "Hey, what is that spell?{#ch19_k_049}"

    # [SPRITE   lay1     image=+337, level=160, dir=2A]
    # ルイズ：秘密よ。  [voice 6479]
    $ show_sprites(("l 3 happy", "k 4 sad"))
    voice "ch19_l_218"
    l "It's a secret.{#ch19_l_218}"

    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：何それ？  [voice 3343]
    $ show_sprites(("l 3 happy", "k 1 sad"))
    voice "ch19_k_050"
    k "What kind of secret?{#ch19_k_050}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：当然でしょ。
    $ show_sprites(("l 1", "k 1 sad"))
    voice "ch19_l_219"
    l "Obviously. To deceive the enemy, you first deceive your allies. Anyone could be listening.{#ch19_l_219}"

    # ルイズ：わたし達も失敗はしないようにするけど、
    voice "ch19_l_220"
    l "We'll do our best not to slip up, but you two can't afford any mistakes either.{#ch19_l_220}"

    # ルイズ：学院も、ハルナも、両方助けなくちゃ
    voice "ch19_l_221"
    l "We have to save both the academy and Haruna.{#ch19_l_221}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # タバサ：責任重大。  [voice 15611]
    $ show_sprites(("t 1", "s 2"))
    voice "ch19_t_034"
    t "Heavy responsibility.{#ch19_t_034}"

    # サイト：よし、それじゃ行くぞ。  [voice 11956]
    voice "ch19_s_288"
    s "All right, let's go.{#ch19_s_288}"

    # タバサ：うん。  [voice 15612]
    voice "ch19_t_035"
    t "Mm."

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [LAYER    lay0     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # → next scene 751
    jump ch19_2_scene_751

label ch19_2_scene_751:

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t21")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+22]

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # ルイズ：あ、あの……。
    $ show_sprites(("l 1 sad", "s 2"))
    voice "ch19_l_222"
    l "U-Um… Wait, Saito.{#ch19_l_222}"

    # サイト：なんだよ。
    voice "ch19_s_289"
    s "What is it? Anything left undecided? Something you don't understand?{#ch19_s_289}"

    # ルイズ：そ、その……。
    voice "ch19_l_223"
    l "T-That is… Are you all right?{#ch19_l_223}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：へ？  [voice 11958]
    $ show_sprites(("l 1 sad", "s 2 sad"))
    voice "ch19_s_290"
    s "Huh?{#ch19_s_290}"

    # [SPRITE   lay1     image=+343, level=160, dir=2A]
    # ルイズ：わ、わたしとキュルケは屋上まで
    $ show_sprites(("l 3 shy", "s 2 sad"))
    voice "ch19_l_224"
    l "W-We only have to reach the rooftop…{#ch19_l_224}"

    # ルイズ：魔法さえ成功してしまえば
    voice "ch19_l_225"
    l "If the spell works, we can just hide somewhere afterwards.{#ch19_l_225}"

    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # ルイズ：あんたとタバサは、レコン・キスタの兵士や
    $ show_sprites(("l 1 shy", "s 2 sad"))
    voice "ch19_l_226"
    l "But you and Tabitha have to fight Reconquista's soldiers and Weatherby, don't you?{#ch19_l_226}"

    # ルイズ：別に、タバサがいるし、デルフリンガーも
    voice "ch19_l_227"
    l "I mean, Tabitha's there, and there's Derflinger too… But still…{#ch19_l_227}"

    menu:
        "Leave it to me.{#ch19_2_c_751_1}":
            jump ch19_2_scene_752
        "Don't you trust me?{#ch19_2_c_751_2}":
            jump ch19_2_scene_753
        "I'm more worried about you, Louise.{#ch19_2_c_751_3}":
            jump ch19_2_scene_754

label ch19_2_scene_752:

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # [BGM      bgm      play=+22]

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t21")
    # [SPRITE   lay5     image=+436, level=160, dir=2B]
    # サイト：心配すんな。
    $ show_sprites(("l 1 shy", "s 4 happy"))
    voice "ch19_s_291"
    s "Don't worry. Leave it to me.{#ch19_s_291}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：カッコつけてて、やられるんじゃないわよ。
    $ show_sprites(("l 1", "s 4 happy"))
    voice "ch19_l_228"
    l "Don't get yourself hurt trying to look cool. You always slip up when it matters most…{#ch19_l_228}"

    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # ルイズ：ホント心配。  [voice 6490]
    $ show_sprites(("l 1 shy", "s 4 happy"))
    voice "ch19_l_229"
    l "I really am worried.{#ch19_l_229}"

    # → next scene 755
    jump ch19_2_scene_755

label ch19_2_scene_753:

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # [BGM      bgm      play=+22]

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t21")
    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：なんだよ、俺ってそんなに信用されてないのか？
    $ show_sprites(("l 1 shy", "s 4 angry"))
    voice "ch19_s_292"
    s "What's that? Don't you trust me? That hurts a little.{#ch19_s_292}"

    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # ルイズ：ち、違うっ……。
    $ show_sprites(("l 3 sad", "s 4 angry"))
    voice "ch19_l_230"
    l "N-No, that's not it… It's not that I don't trust you, I just… {#ch19_l_230}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+717, level=160, dir=2A]
    # キュルケ：あらルイズ、もしかしてダーリンのことが
    $ show_sprites(("l 3 sad", "k 4 shy"))
    voice "ch19_k_051"
    k "Oh, Louise. Are you worried about darling?{#ch19_k_051}"

    # [SPRITE   lay1     image=+343, level=160, dir=2A]
    # ルイズ：な、なによ……。
    $ show_sprites(("l 3 shy", "k 4 shy"))
    voice "ch19_l_231"
    l "W-What… It's not as if worrying about your own familiar is a sin, is it?{#ch19_l_231}"

    # [SPRITE   lay6     hide]
    # → next scene 755
    jump ch19_2_scene_755

label ch19_2_scene_754:

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # [BGM      bgm      play=+22]

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t21")
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：なに言ってんだよルイズ。
    $ show_sprites(("l 1 shy", "s 2 angry"))
    voice "ch19_s_293"
    s "What are you talking about, Louise? I'm more worried about you.{#ch19_s_293}"

    # [SPRITE   lay1     image=+343, level=160, dir=2A]
    # ルイズ：ご、ご、ご主人様に向かって、
    $ show_sprites(("l 3 shy", "s 2 angry"))
    voice "ch19_l_232"
    l "H-How dare you talk to your mistress like that?!{#ch19_l_232}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+717, level=160, dir=2A]
    # キュルケ：あらルイズ、ダーリンに心配されて
    $ show_sprites(("l 3 shy", "k 4 shy"))
    voice "ch19_k_052"
    k "Oh, Louise. Are you a little happy that darling is worrying about you?{#ch19_k_052}"

    # [SPRITE   lay6     hide]
    # [LAYER    lay0     image=+621, level=160, dir=2A]
    # タバサ：動揺。  [voice 15613]
    $ show_sprites(("l 3 shy", "t 4"))
    voice "ch19_t_036"
    t "Flustered.{#ch19_t_036}"

    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # ルイズ：ち、違うわよ！
    $ show_sprites(("l 1 shy", "t 4"))
    voice "ch19_l_233"
    l "N-No! Your mistress shows a little concern for you and it goes straight to your head!{#ch19_l_233}"

    # [LAYER    lay0     hide]
    # → next scene 755
    jump ch19_2_scene_755

label ch19_2_scene_755:

    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # [SPRITE   lay5     image=+436, level=160, dir=2B]
    # [BGM      bgm      play=+22]

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t21")
    # [SPRITE   lay5     image=+436, level=160, dir=2B]
    # サイト：大丈夫だよ。
    $ show_sprites(("l 1 shy", "s 4 happy"))
    voice "ch19_s_294"
    s "It'll be fine. I'm sure we'll manage somehow.{#ch19_s_294}"

    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # ルイズ：どうしてそう適当なのよ、あんたは。
    $ show_sprites(("l 3 sad", "s 4 happy"))
    voice "ch19_l_234"
    l "Why are you so casual about it? You're always like this…{#ch19_l_234}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：そもそも俺って伝説の使い魔ガンダールヴ
    $ show_sprites(("l 3 sad", "s 2"))
    voice "ch19_s_295"
    s "I'm Gandálfr, the legendary familiar, remember?{#ch19_s_295}"

    # サイト：一番しっくりくる武器で、
    voice "ch19_s_296"
    s "I've got a weapon that feels just right in my hand, and it even absorbs enemy magic. I won't go down that easily.{#ch19_s_296}"

    # [SPRITE   lay19    image=+942, level=153, dir=1A]
    # [SPRITE   lay1     level=156]
    # [SPRITE   lay5     level=157]
    # デルフリンガー：おいおい、うれしいこと言ってくれる
    $ show_sprites(("l 3 sad", "d 1 happy", "s 2"))
    voice "ch19_d_032"
    d "Hey now, that's nice to hear. I'll be fired up today, you bet.{#ch19_d_032}"

    # [SPRITE   lay19    hide]
    # [SPRITE   lay5     image=+440, level=157, dir=2B]
    # サイト：今日はって、いつも張り切ってくれよ……。  [voice 11965]
    $ show_sprites(("l 3 sad", "s 4 sad"))
    voice "ch19_s_297"
    s "What do you mean, today? How about every day…?{#ch19_s_297}"

    # [SPRITE   lay1     image=+306, level=156, dir=1A]
    # ルイズ：なによ、なによ。
    $ show_sprites(("l 1 angry", "s 4 sad"))
    voice "ch19_l_235"
    l "What is it? You think you can do everything on your own?{#ch19_l_235}"

    # [SPRITE   lay5     image=+407, level=157, dir=1B]
    # サイト：ル、ルイズ？  [voice 11966]
    $ show_sprites(("l 1 angry", "s 2 sad"))
    voice "ch19_s_298"
    s "L-Louise?{#ch19_s_298}"

    # ルイズ：あんたなんか使い魔のくせに、
    voice "ch19_l_236"
    l "You're a familiar, yet you always ignore me and run off on your own, and then you get into danger…{#ch19_l_236}"

    # [SPRITE   lay1     image=+310, level=156, dir=1A]
    # ルイズ：ほんと、バカなんだから！  [voice 6498]
    $ show_sprites(("l 1 shy", "s 2 sad"))
    voice "ch19_l_237"
    l "Honestly, you're such an idiot!{#ch19_l_237}"

    # checkKiss(): ветка 756/757 (zero_kiss → 756, иначе → 757)
    # events_full: next(756, zero_kiss); next(757, !zero_kiss)
    $ check_kiss()
    if zero_kiss:
        jump ch19_2_scene_756
    jump ch19_2_scene_757

label ch19_2_scene_756:

    # [SPRITE   lay5     image=+407, level=157, dir=1B]
    # [SPRITE   lay1     image=+310, level=156, dir=1A]
    # [BGM      bgm      play=+22]

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t21")
    # [SPRITE   lay1     image=+343, level=156, dir=2A]
    # ルイズ：あんたなんか、あんたなんかっ……。  [voice 6499]
    $ show_sprites(("l 3 shy", "s 2 sad"))
    voice "ch19_l_238"
    l "You, you…!{#ch19_l_238}"

    # [LAYER    white    image=+2, level=0]

    # [EVENT_CG event    image=+212, level=80]
    $ flash_fx("l_kiss", type="cg", flash_timing=(1.0, 0.2, 1.0))
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # サイト：わ、わぷっ！？  [voice 11967]
    voice "ch19_s_299"
    s "W-Wah!?{#ch19_s_299}"

    # キュルケ：あらまぁ。  [voice 3346]
    voice "ch19_k_053"
    k "Oh my.{#ch19_k_053}"

    # タバサ：……。
    t "…{#ch19_t_037}"

    # サイト：（え、えっと……なんだか俺の唇にやーらかい
    th "E-Er… Something soft just touched my lips…{#ch19_s_300}"

    # ルイズ：んっ……。  [voice 6500]
    voice "ch19_l_239"
    l "Mm…{#ch19_l_239}"

    # サイト：（ひょっとしてこれはアレか？
    th "Wait, is this… Is Louise kissing me?{#ch19_s_301}"

    # サイト：え、えぇっ？
    voice "ch19_s_302"
    s "E-Eh? You… You kissed me…!?{#ch19_s_302}"

    # ルイズ：あ、あのっ……こ、これっ、これはっ……！
    voice "ch19_l_240"
    l "W-Wait, that was… I mean… D-D-Don't get the wrong idea!{#ch19_l_240}"

    # ルイズ：あんたは、ほんとにまったくご主人様の
    voice "ch19_l_241"
    l "You really never listen to your mistress…{#ch19_l_241}"

    # ルイズ：わたしの気持ちを無視してばっかりだからっ！  [voice 6503]
    voice "ch19_l_242"
    l "You never give a thought to how I feel!{#ch19_l_242}"

    # ルイズ：ちゃんとわたしの言うこと聞くように、
    voice "ch19_l_243"
    l "I just renewed our contract so you'd finally do as I say! That's all it was! A contract!{#ch19_l_243}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down")
    # [TRANS trans("crossfade", 1000)]
    # [LAYER    lay0     image=+629, level=155, dir=2A]
    # [SPRITE   lay6     image=+717, level=154, dir=2A]
    # タバサ：契約。  [voice 15614]
    $ show_sprites(("t 4 shy", "k 4 shy"))
    voice "ch19_t_038"
    t "Contract.{#ch19_t_038}"

    # キュルケ：契約、ねぇ……。
    voice "ch19_k_054"
    k "Contract, is it… Hmm.{#ch19_k_054}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay1     image=+343, level=156, dir=2A]
    # ルイズ：召喚の契約じゃないわよ。
    $ show_sprites(("l 3 shy", "k 4 shy"))
    voice "ch19_l_244"
    l "It's not a summoning contract! It's a contract that says you have to come back to me!{#ch19_l_244}"

    # キュルケ：ま、そういうことにしておきましょ。
    voice "ch19_k_055"
    k "Well, let's leave it at that. Right, darling?{#ch19_k_055}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay5     image=+442, level=157, dir=2B]
    # サイト：……。  [voice 11969]
    $ show_sprites(("l 3 shy", "s 4 shy"))
    voice "ch19_s_303"
    s "…{#ch19_s_303}"

    # サイト：（いかん、今頃になって胸がバクバクしてきた。
    th "Oh man, now my heart's racing. She actually kissed me…{#ch19_s_304}"

    # [SPRITE   lay1     hide]
    # [LAYER    lay0     image=+588, level=155, dir=1A]
    # タバサ：サイト、顔が真っ赤。  [voice 15615]
    $ show_sprites(("t 1", "s 4 shy"))
    voice "ch19_t_039"
    t "Saito, your face is bright red.{#ch19_t_039}"

    # [SPRITE   lay5     level=157]
    # [LAYER    lay0     level=155]
    # [SPRITE   lay19    image=+948, level=153, dir=1A]
    # デルフリンガー：おぅおぅ、若いねぇ相棒。
    $ show_sprites(("t 1", "d 1 shy", "s 4 shy"))
    voice "ch19_d_033"
    d "Ah, to be young again, partner! Save the rest for after the mission, though.{#ch19_d_033}"

    # [SPRITE   lay19    hide]
    # [SPRITE   lay5     image=+407, level=157, dir=1B]
    # サイト：あ、あぁ。
    $ show_sprites(("t 1", "s 2 sad"))
    voice "ch19_s_305"
    s "Y-Yeah, I know.{#ch19_s_305}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay1     image=+335, level=156, dir=2A]
    # ルイズ：い、行くわよ、キュルケ。  [voice 6506]
    $ show_sprites(("l 3", "s 2 sad"))
    voice "ch19_l_245"
    l "L-Let's go, Kirche.{#ch19_l_245}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+676, level=154, dir=1A]
    # キュルケ：はいはい。
    $ show_sprites(("l 3", "k 1"))
    voice "ch19_k_056"
    k "Yes, yes. See you later, darling, Tabitha.{#ch19_k_056}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BG       stage    hide]
    # → next scene 759
    jump ch19_2_scene_759

label ch19_2_scene_757:

    # [SPRITE   lay5     image=+407, level=157, dir=1B]
    # [SPRITE   lay1     image=+310, level=156, dir=1A]
    # [BGM      bgm      play=+22]

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t21")
    # [SPRITE   lay1     image=+339, level=156, dir=2A]
    # ルイズ：あんたは生意気でご主人様の言うことを
    $ show_sprites(("l 3 angry", "s 2 sad"))
    voice "ch19_l_246"
    l "You're an insolent, disobedient excuse for a familiar!{#ch19_l_246}"

    # ルイズ：だから、学院が元に戻って王都も助かったら！
    voice "ch19_l_247"
    l "So once we've set things right at the academy and saved the capital, I'm going to teach you some manners!{#ch19_l_247}"

    # [SPRITE   lay1     image=+310, level=156, dir=1A]
    # ルイズ：だからそれまで、やられんじゃないわよ！  [voice 6509]
    $ show_sprites(("l 1 shy", "s 2 sad"))
    voice "ch19_l_248"
    l "So you'd better stay alive until then!{#ch19_l_248}"

    # [SPRITE   lay1     image=+306, level=156, dir=1A]
    # ルイズ：いい？
    $ show_sprites(("l 1 angry", "s 2 sad"))
    voice "ch19_l_249"
    l "Understand? Disobey me and you'll be punished!{#ch19_l_249}"

    # [SPRITE   lay5     image=+438, level=157, dir=2B]
    # サイト：お、おぅ……。
    $ show_sprites(("l 1 angry", "s 4 angry"))
    voice "ch19_s_306"
    s "O-Oh… Got it.{#ch19_s_306}"

    # [SPRITE   lay1     image=+335, level=156, dir=2A]
    # ルイズ：分かればいいのよ。
    $ show_sprites(("l 3", "s 4 angry"))
    voice "ch19_l_250"
    l "Good. Don't you forget what I just told you. Come on, Kirche.{#ch19_l_250}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+715, level=154, dir=2A]
    # キュルケ：はいはい。
    $ show_sprites(("l 3", "k 4 sad"))
    voice "ch19_k_057"
    k "Yes, yes. Well… aren't you two sweet enough to give me a toothache?{#ch19_k_057}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [LAYER    lay0     image=+588, level=155, dir=1A]
    # [SPRITE   lay5     image=+401, level=157, dir=1B]
    # タバサ：サイト、わたし達も。  [voice 15616]
    $ show_sprites(("t 1", "s 2"))
    voice "ch19_t_040"
    t "Saito, let's go too.{#ch19_t_040}"

    # サイト：う、うん。  [voice 11972]
    voice "ch19_s_307"
    s "O-Okay.{#ch19_s_307}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+676, level=154, dir=1A]
    # キュルケ：それじゃね、タバサ。  [voice 3351]
    $ show_sprites(("t 1", "k 1"))
    voice "ch19_k_058"
    k "See you, Tabitha.{#ch19_k_058}"

    # タバサ：（こくっ）  [voice 15617]
    voice "ch19_t_041"
    t "{i}(Nods.){/i}{#ch19_t_041}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BG       stage    hide]
    # → next scene 759
    jump ch19_2_scene_759

label ch19_2_scene_758:

    # [BGM      bgm      play=+22]
    $ play_bgm("t21", fadein=1.0)
    stop se1
    # [BGM      bgm      stop=1000]
    $ fade_fx("black", stop_music=True)
    # [BG       stage    hide]
    # → next scene 759
    jump ch19_2_scene_759

label ch19_2_scene_759:

    # [BG       stage    image=+20, level=200]
    $ fade_fx("dining_hall", new_music="t27")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+28]

    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # タバサ：こっち。  [voice 15618]
    $ show_sprites(("t 1", "s 2"))
    voice "ch19_t_042"
    t "This way.{#ch19_t_042}"

    # サイト：お、おう。  [voice 11973]
    voice "ch19_s_308"
    s "O-Okay.{#ch19_s_308}"

    # サイト：（ルイズ、大丈夫かなぁ）
    th "I wonder if Louise is all right…{#ch19_s_309}"

    # [BGM      bgm      stop=1000]

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t29", restart_music=True)
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # [BGM      bgm      play=+30]

    # キュルケ：ねぇルイズ？  [voice 3352]
    $ show_sprites(("l 1", "k 1"))
    voice "ch19_k_059"
    k "Hey, Louise?{#ch19_k_059}"

    # ルイズ：な、なによ？  [voice 6512]
    voice "ch19_l_251"
    l "W-What now?{#ch19_l_251}"

    # キュルケ：さっきのあれ……本気だったの？  [voice 3353]
    voice "ch19_k_060"
    k "That thing earlier… were you serious?{#ch19_k_060}"

    # ルイズ：え……。
    voice "ch19_l_252"
    l "Eh… What thing?{#ch19_l_252}"

    # checkKiss(): ветка 760/761 (zero_kiss → 760, иначе → 761)
    # events_full: next(760, zero_kiss); next(761, !zero_kiss)
    $ check_kiss()
    if zero_kiss:
        jump ch19_2_scene_760
    jump ch19_2_scene_761

label ch19_2_scene_760:

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # [BGM      bgm      play=+30]

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t29")
    # [SPRITE   lay6     image=+717, level=160, dir=2A]
    # キュルケ：とぼけないで。
    $ show_sprites(("l 1", "k 4 shy"))
    voice "ch19_k_061"
    k "Don't play dumb. You kissed Saito, didn't you?{#ch19_k_061}"

    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # ルイズ：うぐ。  [voice 6514]
    $ show_sprites(("l 3 sad", "k 4 shy"))
    voice "ch19_l_253"
    l "Ugh.{#ch19_l_253}"

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：まさか貴族の、しかもヴァリエールの
    $ show_sprites(("l 3 sad", "k 1 happy"))
    voice "ch19_k_062"
    k "To think a noblewoman, a daughter of House La Vallière no less, would kiss a commoner…{#ch19_k_062}"

    # キュルケ：まさかとは思うけど、
    voice "ch19_k_063"
    k "Surely you didn't mean that kiss… or did you?{#ch19_k_063}"

    # [SPRITE   lay1     image=+343, level=160, dir=2A]
    # ルイズ：そ、そんなこと、あんたには関係ないでしょう！  [voice 6515]
    $ show_sprites(("l 3 shy", "k 1 happy"))
    voice "ch19_l_254"
    l "T-That's none of your business!{#ch19_l_254}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：関係あるのよねぇ。
    $ show_sprites(("l 3 shy", "k 1"))
    voice "ch19_k_064"
    k "It does concern me. Saito is my darling, after all.{#ch19_k_064}"

    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # ルイズ：か、勝手に決めないでよっ！  [voice 6516]
    $ show_sprites(("l 1 shy", "k 1"))
    voice "ch19_l_255"
    l "Y-You don't get to decide that all by yourself!{#ch19_l_255}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：んー、でもあなたが本気っていうなら、
    $ show_sprites(("l 1 shy", "k 4"))
    voice "ch19_k_065"
    k "Mm, but if you're serious, I'll have to rethink my position too… So, are you serious?{#ch19_k_065}"

    # [SPRITE   lay1     image=+343, level=160, dir=2A]
    # ルイズ：あぁもう、うるさいうるさいっ！  [voice 6517]
    $ show_sprites(("l 3 shy", "k 4"))
    voice "ch19_l_256"
    l "Oh, shut up, shut up!{#ch19_l_256}"

    # → next scene 762
    jump ch19_2_scene_762

label ch19_2_scene_761:

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # [BGM      bgm      play=+30]

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t29")
    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：あら、あたしはばっちり聞いてたわよ。
    $ show_sprites(("l 1", "k 4 happy"))
    voice "ch19_k_066"
    k "Oh, I heard every word. You just said you were going to teach my darling some manners.{#ch19_k_066}"

    # [SPRITE   lay6     image=+715, level=160, dir=2A]
    # キュルケ：ダーリンも哀れよねぇ、ルイズみたいな
    $ show_sprites(("l 1", "k 4 sad"))
    voice "ch19_k_067"
    k "Poor darling, saddled with such a fierce mistress as you, Louise.{#ch19_k_067}"

    # キュルケ：どうせルイズのことだから、
    voice "ch19_k_068"
    k "Knowing you, you'll make my darling's life miserable, kicking him out of your room and sending him to bed hungry.{#ch19_k_068}"

    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：あぁ、かわいそうなダーリン……。  [voice 3362]
    $ show_sprites(("l 1", "k 1 sad"))
    voice "ch19_k_069"
    k "Ah, poor darling…{#ch19_k_069}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：な、なによ……。
    $ show_sprites(("l 3 angry", "k 1 sad"))
    voice "ch19_l_257"
    l "What… Saito is my familiar; I can do whatever I want with him!{#ch19_l_257}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：ま、いいけどね。  [voice 3363]
    $ show_sprites(("l 3 angry", "k 1"))
    voice "ch19_k_070"
    k "Well, fine.{#ch19_k_070}"

    # [SPRITE   lay6     image=+684, level=160, dir=1A]
    # キュルケ：あなたがダーリンを虐待すればするほど、
    $ show_sprites(("l 3 angry", "k 1 shy"))
    voice "ch19_k_071"
    k "The worse you treat my darling, the better my chances of having him all to myself.{#ch19_k_071}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：な、なっ……！
    $ show_sprites(("l 1 angry", "k 1 shy"))
    voice "ch19_l_258"
    l "W-What!? You're a noble, flirting with a commoner—aren't you ashamed?{#ch19_l_258}"

    # [SPRITE   lay6     image=+684, level=160, dir=1A]
    # キュルケ：別に愛に身分なんて、関係ないわ。
    voice "ch19_k_072"
    k "Rank has nothing to do with love. If it comes to that, I could even get my darling a title of his own.{#ch19_k_072}"

    # [SPRITE   lay1     image=+343, level=160, dir=2A]
    # ルイズ：そ、そんなのだめ！
    $ show_sprites(("l 3 shy", "k 1 shy"))
    voice "ch19_l_259"
    l "N-No, you can't! Saito's my familiar, mine alone! You can't take him away from me!{#ch19_l_259}"

    # → next scene 762
    jump ch19_2_scene_762

label ch19_2_scene_762:

    # [SPRITE   lay1     image=+343, level=160, dir=2A]
    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # [BGM      bgm      play=+30]

    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down", new_music="t29")
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BGM      bgm      play=+18]
    pause(1.0)
    $ play_bgm("t17", fadein=1.0, restart=True)
    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [SPRITE   lay11    image=+1105, level=160, dir=1A]
    # 魔導士：……。
    mage "…{#ch19_mage_001}"

    # [SPRITE   lay11    hide]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # [SPRITE   lay6     image=+715, level=160, dir=2A]
    # キュルケ：あーあー。
    $ show_sprites(("l 1 sad", "k 4 sad"))
    voice "ch19_k_073"
    k "Oh, look. All that shouting of yours has brought the enemy running.{#ch19_k_073}"

    # [SPRITE   lay1     image=+343, level=160, dir=2A]
    # ルイズ：な、なに言ってるのよ！
    $ show_sprites(("l 3 shy", "k 4 sad"))
    voice "ch19_l_260"
    l "Wh-What?! You're the one who started spouting nonsense, Kirche!{#ch19_l_260}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：もういい！
    $ show_sprites(("l 3 angry", "k 4 sad"))
    voice "ch19_l_261"
    l "I've had enough! I'll take them all down!{#ch19_l_261}"

    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：おお、怖い怖い。  [voice 3367]
    $ show_sprites(("l 3 angry", "k 4 happy"))
    voice "ch19_k_074"
    k "Ooh, scary, scary.{#ch19_k_074}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    call story_battle(762) from story_battle_762
    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # → next scene 763
    jump ch19_2_scene_763

label ch19_2_scene_763:

    # [BG       stage    image=+81, level=200]
    $ fade_fx("town2", new_music="t24")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # [SPRITE   lay6     image=+680, level=160, dir=1A]
    # [BGM      bgm      play=+25]

    # ルイズ：なんとか、やっつけたわね。  [voice 6523]
    $ show_sprites(("l 3 angry", "k 1 angry"))
    voice "ch19_l_262"
    l "We got them in the end, didn't we?{#ch19_l_262}"

    # キュルケ：時間が無いみたい。
    voice "ch19_k_075"
    k "We're short on time. Could you show us that spell of yours already?{#ch19_k_075}"

    # ルイズ：分かったわ。  [voice 6524]
    voice "ch19_l_263"
    l "All right.{#ch19_l_263}"

    # [LAYER    white    image=+2, level=0]

    # [EVENT_CG event    image=+140, level=80]
    $ flash_fx("l_cast", type="cg", flash_timing=(1.0, 0.2, 1.0))
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # キュルケ：ルイズ、まだ？  [voice 3369]
    voice "ch19_k_076"
    k "Louise, still not ready?{#ch19_k_076}"

    # ルイズ：今詠唱が完了したところよ。
    voice "ch19_l_264"
    l "I've just finished the incantation. Let that which is absent… appear as though it were here.{#ch19_l_264}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # ルイズ：イリュージョン！！  [voice 6526]
    voice "ch19_l_265"
    l "Illusion!!"

    # [LAYER    white    image=+2, level=0]

    # [EVENT_CG event    image=+141, level=80]
    $ flash_fx("l_cast_2", type="cg", new_music="t4", flash_timing=(1.0, 0.5, 1.0))
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # [BGM      bgm      play=+5]

    # キュルケ：な……。
    voice "ch19_k_077"
    k "Wh… H-How is this possible?!{#ch19_k_077}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+17, level=200]
    $ fade_fx("hallway_down")
    # [TRANS trans("crossfade", 1000)]
    # [LAYER    lay0     image=+623, level=160, dir=2A]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # タバサ：成功みたい。  [voice 15619]
    $ show_sprites(("t 4 happy", "s 2 sad"))
    voice "ch19_t_043"
    t "Looks like it worked.{#ch19_t_043}"

    # サイト：え……！？  [voice 11974]
    voice "ch19_s_310"
    s "Eh…!?{#ch19_s_310}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+141, level=80]
    $ dissolve_fx("l_cast_2", type="cg", hide=True)
    # [TRANS trans("crossfade", 1000)]
    # サイト：（その時俺は、我が目を疑った。

    th "I couldn't believe my eyes. In the blink of an eye, a fleet of dozens of airships bearing the crest of Tristain appeared overhead.{#ch19_s_311}"

    # サイト：（ルイズの虚無の魔法は、見事に成功したのだ）
    th "Louise's Void magic had succeeded perfectly.{#ch19_s_312}"

    # サイト：そうか、ルイズのやつが使うって言ってたのは
    voice "ch19_s_313"
    s "So that's what she meant by the spell she'd use…{#ch19_s_313}"

    # サイト：さすがはルイズだよ、うん。
    voice "ch19_s_314"
    s "Way to go, Louise! That's my mistress for you!{#ch19_s_314}"

    # タバサ：わたし達も急がないと。  [voice 15620]
    voice "ch19_t_044"
    t "We need to hurry too.{#ch19_t_044}"

    # サイト：うん、学院長室はもう目の前だ。
    voice "ch19_s_315"
    s "Yeah. The headmaster's office is right there. Let's make a dash for it!{#ch19_s_315}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+29, level=200]
    $ fade_fx("osman_cabinet")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay20    image=+1065, level=160, dir=1A]
    # [SPRITE   lay21    image=+1021, level=160, dir=1A]
    # ウェザリー：な……なんだ、あの大艦隊は！
    $ show_sprites(("w 1 angry", "ak 1 angry"))
    voice "ch19_w_001"
    w "Wh-What is that huge fleet! Where did so many…{#ch19_w_001}"

    # アキナ：そんな、情報にありません。  [voice 91]
    voice "ch19_ak_001"
    ak "Impossible! Our intelligence said nothing about this!{#ch19_ak_001}"

    # アキナ：ウェザリー様、兵士達が浮き足立ってます！
    voice "ch19_ak_002"
    ak "Weatherby-sama, the soldiers are panicking! They're leaving their posts and running around!{#ch19_ak_002}"

    # ウェザリー：ここで混乱しては敵の思うツボよ。
    voice "ch19_w_002"
    w "If we panic now, we'll play right into their hands. Tell the troops to regroup at once.{#ch19_w_002}"

    # アキナ：はい！  [voice 93]
    voice "ch19_ak_003"
    ak "Yes!{#ch19_ak_003}"

    # ウェザリー：一体誰が、こんなことを。
    voice "ch19_w_003"
    w "Who's behind this? Don't tell me they've taken back Tristania?!{#ch19_w_003}"

    # [SPRITE   lay20    hide]
    # [SPRITE   lay21    hide]
    # [LAYER    lay0     image=+658, level=160, dir=3A]
    # [SPRITE   lay5     image=+471, level=160, dir=3B]
    # ウェザリー：お、おまえ達はっ……！  [voice 16026]
    $ show_sprites(("t 7 angry", "s 8 angry"))
    voice "ch19_w_004"
    w "Y-You…!{#ch19_w_004}"

    # アキナ：サ、サイトっ……！？  [voice 94]
    voice "ch19_ak_004"
    ak "S-Saito…!?{#ch19_ak_004}"

    # サイト：ウェザリー、それにアキナ。
    voice "ch19_s_316"
    s "Weatherby! Akina! We've come to take back our academy and get Haruna back, too.{#ch19_s_316}"

    # → next scene 764
    jump ch19_3

    # ==== КОНЕЦ ЧАСТИ 2 ====
    jump ch19_3
    return

