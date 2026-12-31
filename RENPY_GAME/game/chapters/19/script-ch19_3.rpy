# Глава 19, часть 3 (сцены 764–768): прошлое Уэзерби, развязка, финал.
# Источник: ps2_source/chapters/chapter_20_小悪魔と春風の協奏曲.txt (SCENE 764-768).

label ch19_3:
    $ show_sprites(None)

label ch19_3_scene_764:

    # [SPRITE   lay5     image=+471, level=160, dir=3B]
    # [LAYER    lay0     image=+658, level=160, dir=3A]
    # [BGM      bgm      play=+5]

    # [BG       stage    image=+29, level=200]
    $ fade_fx("osman_cabinet", new_music="t4")
    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [SPRITE   lay20    image=+1065, level=160, dir=1A]
    # ウェザリー：驚いたな。
    $ show_sprites(("w 1 angry",))
    voice "ch19_w_005"
    w "Well, well. I never thought you'd get this far…{#ch19_w_005}"

    # [SPRITE   lay20    x=-96, y=0]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：驚いたってことなら、俺のほうが驚いたよ。
    $ show_sprites(("w 1 angry", "s 2 angry"))
    voice "ch19_s_317"
    s "You think you're surprised? Imagine how I felt when I found out you were the enemy, Weatherby.{#ch19_s_317}"

    # ウェザリー：まぁ、ここまでは上手く行ってたんだけどね。
    voice "ch19_w_006"
    w "Well, it was going so well until now. Everything was unfolding just as I'd scripted it…{#ch19_w_006}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：……。
    t "…{#ch19_t_045}"

    # [SPRITE   lay20    image=+1067, level=160, dir=1A]
    # ウェザリー：タバサ……。
    $ show_sprites(("w 1 sad", "t 1"))
    voice "ch19_w_007"
    w "Tabitha… It seems you've broken free of my spell. Perhaps it didn't take hold properly?{#ch19_w_007}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：ウェザリー、ここで投降してくれないか。
    $ show_sprites(("w 1 sad", "s 2 angry"))
    voice "ch19_s_318"
    s "Weatherby, please surrender. I don't want to hurt you or Haruna.{#ch19_s_318}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay21    image=+1021, level=160, dir=1A]
    # アキナ：こいつ、ウェザリー様を愚弄するか！  [voice 95]
    $ show_sprites(("w 1 sad", "ak 1 angry"))
    voice "ch19_ak_005"
    ak "How dare you mock Weatherby-sama?!{#ch19_ak_005}"

    # [SPRITE   lay20    image=+1063, level=160, dir=1A]
    # ウェザリー：なるほどね。
    $ show_sprites(("w 1 happy", "ak 1 angry"))
    voice "ch19_w_008"
    w "I see. So it looks like you and Louise are behind that fleet, Saito. We seem to have underestimated you.{#ch19_w_008}"

    # アキナ：ウェザリー様。
    voice "ch19_ak_006"
    ak "Weatherby-sama, we still have the hostages and the bombs. If need be, we could set the bombs off…{#ch19_ak_006}"

    # [SPRITE   lay20    image=+1061, level=160, dir=1A]
    # ウェザリー：やめなさいアキナ、ここでは我々や友軍も
    $ show_sprites(("w 1", "ak 1 angry"))
    voice "ch19_w_009"
    w "Stop it, Akina. We'd be caught in the explosion too, along with our allies.{#ch19_w_009}"

    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：ウェザリー様……。  [voice 97]
    $ show_sprites(("w 1", "ak 1 sad"))
    voice "ch19_ak_007"
    ak "Weatherby-sama…"

    # ウェザリー：わたしが魔法を使えばいいだけの話よ。
    voice "ch19_w_010"
    w "I'll just use my magic. Take this!{#ch19_w_010}"

    play sound sfx_0094
    # [LAYER    white    image=+2, level=0]
    $ flash_fx(sprites=("w 1 angry", "ak 1 sad"), flash_timing=(1.0, 0.2, 1.0))
    # [SPRITE   lay20    image=+1065, level=160, dir=1A]
    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # ウェザリー：なっ！

    voice "ch19_w_011"
    w "What! Why isn't it working?{#ch19_w_011}"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay5     image=+434, level=160, dir=2B]
    # サイト：その魔法はすでに対応ずみだよ。
    $ show_sprites(("w 1 angry", "s 4"))
    voice "ch19_s_319"
    s "We came prepared for that spell. See these?{#ch19_s_319}"

    # ウェザリー：な、な、なっ……み、耳栓だとっ！？
    voice "ch19_w_012"
    w "W-What… Earplugs!? No, no way…!{#ch19_w_012}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：ウェザリー。
    $ show_sprites(("w 1 angry", "s 2"))
    voice "ch19_s_320"
    s "Weatherby. Your magic controls people through sound they can't hear, doesn't it?{#ch19_s_320}"

    # サイト：でも、この耳栓には魔法を打ち消す
    voice "ch19_s_321"
    s "But these earplugs have a wind spell that cancels it. In other words, we can resist it.{#ch19_s_321}"

    # ウェザリー：う、嘘だ……嘘だ！
    voice "ch19_w_013"
    w "Y-You're lying… You're lying! This is a special spell only my family can cast!{#ch19_w_013}"

    # ウェザリー：仕組みなぞ、そうそう知られてるはずがない！！  [voice 16036]
    voice "ch19_w_014"
    w "There's no way you could have figured out how it works so easily!{#ch19_w_014}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay10    image=+918, level=160, dir=1A]
    # オスマン：ああ、それを解読したのはわしじゃよ。  [voice 4458]
    $ show_sprites(("w 1 angry", "o 1"))
    voice "ch19_o_001"
    o "Ah, I'm the one who worked that out.{#ch19_o_001}"

    # [SPRITE   lay20    image=+1067, level=160, dir=1A]
    # ウェザリー：い、いや……。
    $ show_sprites(("w 1 sad", "o 1"))
    voice "ch19_w_015"
    w "N-No… But you were confined in the headmaster's office the whole time…{#ch19_w_015}"

    # [SPRITE   lay10    image=+920, level=160, dir=1A]
    # オスマン：わしのモートソグニルを
    $ show_sprites(("w 1 sad", "o 1 happy"))
    voice "ch19_o_002"
    o "You shouldn't underestimate my Mótsognir.{#ch19_o_002}"

    # オスマン：こやつが本調子なら学院どころか、
    voice "ch19_o_003"
    o "When he's in top form, he can do more than run around the academy. He can make it all the way to the capital and back in a day!{#ch19_o_003}"

    # [SPRITE   lay10    image=+918, level=160, dir=1A]
    # オスマン：ちょうどいいことに、
    $ show_sprites(("w 1 sad", "o 1"))
    voice "ch19_o_004"
    o "As luck would have it, there's a fellow at this academy who studies all sorts of magic.{#ch19_o_004}"

    # オスマン：彼につなぎをつけたら、
    voice "ch19_o_005"
    o "Once I got in touch with him, he came up with a way to counter your spell in no time.{#ch19_o_005}"

    # オスマン：まぁ、おまえさんの失敗は、
    voice "ch19_o_006"
    o "Well, your mistake was letting me hear that incantation.{#ch19_o_006}"

    # [SPRITE   lay10    image=+920, level=160, dir=1A]
    # オスマン：いやいや、まだまだ若い、若いのぅ。
    $ show_sprites(("w 1 sad", "o 1 happy"))
    voice "ch19_o_007"
    o "Ah, you've still got a lot to learn, young lady. Ho ho ho!{#ch19_o_007}"

    # [SPRITE   lay10    hide]
    # [SPRITE   lay20    image=+1067, level=160, dir=1A]
    # ウェザリー：ここまでか、ここまでなのか？
    $ show_sprites(("w 1 sad",))
    voice "ch19_w_016"
    w "Is this the end? Is this the end? No—I can't just slink away like this. My… my…{#ch19_w_016}"

    # [SPRITE   lay20    image=+1087, level=160, dir=2A]
    # ウェザリー：アキナ、わたしのそばから離れないで！
    $ show_sprites(("w 2 angry",))
    voice "ch19_w_017"
    w "Akina, stay close to me! If it comes to this, I'll at least take Old Osmond and Gandálfr down with me!{#ch19_w_017}"

    # ウェザリー：ゆくぞ、ガンダールヴ！
    voice "ch19_w_018"
    w "Here I come, Gandálfr! Feel the bite of my fury, the claws of my despair!{#ch19_w_018}"

    # [SPRITE   lay20    x=-160, y=0]
    # [SPRITE   lay21    image=+1043, level=160, dir=2A]
    # アキナ：どこまでもあなたにお供します、ウェザリー様！  [voice 98]
    $ show_sprites(("w 2 angry", "ak 2 angry"))
    voice "ch19_ak_008"
    ak "I'll follow you anywhere, Weatherby-sama!{#ch19_ak_008}"

    # [SPRITE   lay20    hide]
    # [SPRITE   lay21    hide]
    # [LAYER    lay0     image=+654, level=160, dir=3A]
    # [SPRITE   lay5     image=+471, level=160, dir=3B]
    # サイト：やっぱり戦うしかないのか。  [voice 11984]
    $ show_sprites(("t 7", "s 8 angry"))
    voice "ch19_s_322"
    s "So we have to fight after all, huh?{#ch19_s_322}"

    # タバサ：くる。  [voice 15621]
    voice "ch19_t_046"
    t "They're coming.{#ch19_t_046}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    call story_battle(764) from story_battle_764
    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # → next scene 765
    jump ch19_3_scene_765

label ch19_3_scene_765:

    # [BG       stage    image=+29, level=200]
    $ fade_fx("osman_cabinet", new_music="t24")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+25]

    # [SPRITE   lay20    image=+1065, level=160, dir=1A]
    # [SPRITE   lay21    image=+1021, level=160, dir=1A]
    # ウェザリー：さあ……殺しなさい。
    $ show_sprites(("w 1 angry", "ak 1 angry"))
    voice "ch19_w_019"
    w "Come now, kill me. I'm a member of Reconquista now. I won't live in disgrace.{#ch19_w_019}"

    # アキナ：だめですウェザリー様！
    voice "ch19_ak_009"
    ak "No, Weatherby-sama! What about the village's restoration? Your honor?{#ch19_ak_009}"

    # [SPRITE   lay21    hide]
    # [LAYER    lay0     image=+627, level=160, dir=2A]
    # タバサ：故郷？
    $ show_sprites(("w 1 angry", "t 4 sad"))
    voice "ch19_t_047"
    t "Homeland? Honor?{#ch19_t_047}"

    # ウェザリー：やめなさい、アキナ。  [voice 16042]
    voice "ch19_w_020"
    w "Stop it, Akina.{#ch19_w_020}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay21    image=+1021, level=160, dir=1A]
    # アキナ：いやだ！
    $ show_sprites(("w 1 angry", "ak 1 angry"))
    voice "ch19_ak_010"
    ak "No! My life may be fleeting, but you're the one who gave it to me, Weatherby-sama!{#ch19_ak_010}"

    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：だからウェザリー様の命が助かるなら
    $ show_sprites(("w 1 angry", "ak 1 sad"))
    voice "ch19_ak_011"
    ak "So if it saves your life, I'd do anything…{#ch19_ak_011}"

    # [SPRITE   lay20    hide]
    # [SPRITE   lay10    image=+918, level=160, dir=1A]
    # オスマン：事情がありそうじゃな。
    $ show_sprites(("o 1", "ak 1 sad"))
    voice "ch19_o_008"
    o "There seems to be more to this. Well, won't you tell us? I won't do you any harm.{#ch19_o_008}"

    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：ウェザリー様は、別にレコン・キスタの
    voice "ch19_ak_012"
    ak "Weatherby-sama never cared about Reconquista's ideals or reforming the world.{#ch19_ak_012}"

    # アキナ：ただ、故郷の村で、村の人達と静かに
    voice "ch19_ak_013"
    ak "She just wanted to live quietly in her home village with its people. That alone made her happy.{#ch19_ak_013}"

    # アキナ：それを……。  [voice 104]
    voice "ch19_ak_014"
    ak "But then…{#ch19_ak_014}"

    # [SPRITE   lay21    image=+1021, level=160, dir=1A]
    # アキナ：ある時、トリステインによって、
    $ show_sprites(("o 1", "ak 1 angry"))
    voice "ch19_ak_015"
    ak "One day, Tristain stripped her of her noble status and took the village away.{#ch19_ak_015}"

    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：落ち込んでいたウェザリー様に
    $ show_sprites(("o 1", "ak 1 sad"))
    voice "ch19_ak_016"
    ak "When Weatherby-sama was at her lowest, the Reconquista promised to restore her title and give her village back. So she had no choice but to…{#ch19_ak_016}"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay20    image=+1067, level=160, dir=1A]
    # ウェザリー：……。  [voice 16043]
    $ show_sprites(("o 1", "w 1 sad"))
    voice "ch19_w_021"
    w "…{#ch19_w_021}"

    # オスマン：しかたなく、トリステインに復讐したと。
    voice "ch19_o_009"
    o "So you took revenge on Tristain because you had no choice, is that it?{#ch19_o_009}"

    # ウェザリー：わたしの父は貴族、母は獣人。
    voice "ch19_w_022"
    w "My father was a nobleman. My mother was one of the beastfolk. For marrying her, my father was stripped of his rank and driven from his home and lands.{#ch19_w_022}"

    # [SPRITE   lay20    image=+1065, level=160, dir=1A]
    # ウェザリー：トリステインのこの行為をわたしは、
    $ show_sprites(("o 1", "w 1 angry"))
    voice "ch19_w_023"
    w "I can never forget what Tristain did.{#ch19_w_023}"

    # [SPRITE   lay10    hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：本当に？  [voice 15623]
    $ show_sprites(("t 1", "w 1 angry"))
    voice "ch19_t_048"
    t "Really?{#ch19_t_048}"

    # ウェザリー：本当にとは何だ？  [voice 16046]
    voice "ch19_w_024"
    w "What do you mean, 'really'?{#ch19_w_024}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay10    image=+918, level=160, dir=1A]
    # オスマン：おぬしの考え違いだろうと、言っているのじゃ。  [voice 4467]
    $ show_sprites(("o 1", "w 1 angry"))
    voice "ch19_o_010"
    o "She means you may have misunderstood what happened.{#ch19_o_010}"

    # [SPRITE   lay10    image=+924, level=160, dir=1A]
    # オスマン：確かに、獣人は忌むべきものとされており、
    $ show_sprites(("o 1 sad", "w 1 angry"))
    voice "ch19_o_011"
    o "It's true that people shun the beastfolk and treat them unfairly through no fault of their own.{#ch19_o_011}"

    # オスマン：しかしのう……。
    voice "ch19_o_012"
    o "But… the reason you lost your noble status was almost certainly your magic.{#ch19_o_012}"

    # [SPRITE   lay10    hide]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # タバサ：禁忌。  [voice 15624]
    $ show_sprites(("t 1", "w 1 angry"))
    voice "ch19_t_049"
    t "Forbidden magic.{#ch19_t_049}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay10    image=+924, level=160, dir=1A]
    # オスマン：そう……。
    $ show_sprites(("o 1 sad", "w 1 angry"))
    voice "ch19_o_013"
    o "Indeed… To dabble in forbidden magic is a grave offense in itself.{#ch19_o_013}"

    # [SPRITE   lay10    image=+918, level=160, dir=1A]
    # オスマン：たぶん、じゃが。
    $ show_sprites(("o 1", "w 1 angry"))
    voice "ch19_o_014"
    o "My guess is that your parents kept the truth from you because they wanted you to forget that spell.{#ch19_o_014}"

    # [SPRITE   lay20    image=+1067, level=160, dir=1A]
    # ウェザリー：なるほど、わたしが覚えたその魔法。
    $ show_sprites(("o 1", "w 1 sad"))
    voice "ch19_w_025"
    w "I see. The spell I learned does let me control people's minds. And that is forbidden.{#ch19_w_025}"

    # [SPRITE   lay10    hide]
    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：ウェザリー様……。  [voice 107]
    $ show_sprites(("ak 1 sad", "w 1 sad"))
    voice "ch19_ak_017"
    ak "Weatherby-sama…"

    # ウェザリー：今更命乞いなどしようとは思わない。
    voice "ch19_w_026"
    w "I don't intend to beg for my life now. But, Saito, there are times when a person must fight for honor.{#ch19_w_026}"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：俺はこの世界の人間じゃないから、
    $ show_sprites(("s 2 angry", "w 1 sad"))
    voice "ch19_s_323"
    s "I'm not from this world, so what do I know about honor? I was just protecting everyone.{#ch19_s_323}"

    # [SPRITE   lay20    hide]
    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：……。
    ak "…{#ch19_ak_018}"

    # サイト：春奈を返してもらうぞ。  [voice 11986]
    $ show_sprites(("s 2 angry", "ak 1 sad"))
    voice "ch19_s_324"
    s "Give Haruna back.{#ch19_s_324}"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay20    image=+1061, level=160, dir=1A]
    # ウェザリー：ああ、分かった。
    $ show_sprites(("s 2 angry", "w 1"))
    voice "ch19_w_027"
    w "Ah, I understand. I'll do what I can.{#ch19_w_027}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay20    hide]
    # [SPRITE   lay10    image=+918, level=160, dir=1A]
    # オスマン：どうやら、兵隊も軍艦も引き上げたようじゃ。
    $ show_sprites(("o 1",))
    voice "ch19_o_015"
    o "Looks like the troops and the warships have withdrawn. The academy's safe for now, then.{#ch19_o_015}"

    # [SPRITE   lay10    x=-96, y=0]
    # [SPRITE   lay19    image=+942, level=160, dir=1A]
    # デルフリンガー：いろいろあったが……これにて一件落着って
    $ show_sprites(("o 1", "d 1 happy"))
    voice "ch19_d_034"
    d "It's been quite a ride… but I guess that wraps it up, eh, partner?{#ch19_d_034}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BGM      bgm      play=+4]
    pause(1.0)
    $ play_bgm("t3", fadein=1.0, restart=True)
    # [SPRITE   lay10    hide]
    # [SPRITE   lay19    hide]
    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # ルイズ：サ、サイト……。  [voice 6527]
    $ show_sprites(("l 1 shy",))
    voice "ch19_l_266"
    l "S-Saito…{#ch19_l_266}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     image=+442, level=160, dir=2B]
    # サイト：よ、よぉ……、ルイズ。  [voice 11987]
    $ show_sprites(("s 4 shy",))
    voice "ch19_s_325"
    s "H-Hey… Louise.{#ch19_s_325}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：ダーリン、タバサ。
    $ show_sprites(("k 1",))
    voice "ch19_k_078"
    k "Darling, Tabitha! I'm so glad you're both safe. Not that I ever doubted you.{#ch19_k_078}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：みなさん、無事でしたか。
    $ show_sprites(("c 1",))
    voice "ch19_c_106"
    c "Is everyone all right? I'm so glad things worked out.{#ch19_c_106}"

    # [SPRITE   lay9     hide]
    # [SPRITE   lay2     image=+491, level=160, dir=1A]
    # シエスタ：サイトさん！
    $ show_sprites(("si 1 happy",))
    voice "ch19_si_001"
    si "Saito-san! You're safe! Thank goodness!{#ch19_si_001}"

    # [SPRITE   lay2     x=-96, y=0]
    # [SPRITE   lay5     image=+403, level=160, dir=1B]
    # サイト：シ、シエスタ！
    $ show_sprites(("si 1 happy", "s 2 happy"))
    voice "ch19_s_326"
    s "S-Siesta! I'm glad you're safe too.{#ch19_s_326}"

    # [SPRITE   lay2     image=+526, level=160, dir=2A]
    # シエスタ：聞いてくださいよ、サイトさん。
    $ show_sprites(("si 4 angry", "s 2 happy"))
    voice "ch19_si_002"
    si "Listen to this, Saito-san! When I came to, I was tied up inside the wardrobe in Miss Vallière's room!{#ch19_si_002}"

    # [SPRITE   lay2     image=+528, level=160, dir=2A]
    # シエスタ：わたし、怖くて、怖くて……。
    $ show_sprites(("si 4 sad", "s 2 happy"))
    voice "ch19_si_003"
    si "I was so scared, Saito-san… But somehow the ropes came loose, and I managed to run to you.{#ch19_si_003}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # ルイズ：もっと、ちゃんと縛っておけば
    $ show_sprites(("l 3 sad", "s 2 happy"))
    voice "ch19_l_267"
    l "I should have tied you more securely…{#ch19_l_267}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：ル、ルイズ……。
    $ show_sprites(("l 3 sad", "s 2"))
    voice "ch19_s_327"
    s "L-Louise… By the way, what's happening in Tristania?{#ch19_s_327}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：それについては、さっき王都から知らせが
    $ show_sprites(("k 1", "s 2"))
    voice "ch19_k_079"
    k "We just got word from the capital about that.{#ch19_k_079}"

    # キュルケ：トリスタニアに向かっていたレコン・キスタの
    voice "ch19_k_080"
    k "Apparently the Reconquista fleet was on its way to Tristania when a vast, mysterious armada appeared out of nowhere. They panicked and turned back.{#ch19_k_080}"

    # キュルケ：あと、市街戦の状況についても同じ。
    voice "ch19_k_081"
    k "It was much the same in the streets. When word of the fleet reached the enemy troops holding the batteries, they fell into disarray, and…{#ch19_k_081}"

    # キュルケ：多少の犠牲は出したけど、
    voice "ch19_k_082"
    k "…there were some casualties, but we retook most of the batteries.{#ch19_k_082}"

    # [SPRITE   lay5     image=+403, level=160, dir=1B]
    # サイト：なんとかなったんだな、ルイズ。  [voice 11990]
    $ show_sprites(("k 1", "s 2 happy"))
    voice "ch19_s_328"
    s "It worked out after all, Louise.{#ch19_s_328}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：うん……。  [voice 6529]
    $ show_sprites(("l 1", "s 2 happy"))
    voice "ch19_l_268"
    l "Mm…{#ch19_l_268}"

    # checkKiss(): ветка 766/767 (zero_kiss → 766, иначе → 767)
    # events_full: next(766, zero_kiss); next(767, !zero_kiss)
    $ check_kiss()
    if zero_kiss:
        jump ch19_3_scene_766
    jump ch19_3_scene_767

label ch19_3_scene_766:

    # [SPRITE   lay5     image=+403, level=160, dir=1B]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [BGM      bgm      play=+4]

    # [BG       stage    image=+29, level=200]
    $ fade_fx("osman_cabinet", new_music="t3")
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BGM      bgm      play=+30]
    pause(1.0)
    $ play_bgm("t29", fadein=1.0, restart=True)
    # [SPRITE   lay1     hide]
    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # シエスタ：なんか変ですね２人とも。
    $ show_sprites(("si 1 sad", "s 2 happy"))
    voice "ch19_si_004"
    si "You two are acting a little strange. I can feel it. Something's going on between you.{#ch19_si_004}"

    # [SPRITE   lay5     image=+436, level=160, dir=2B]
    # サイト：そ、そんなことはないって！
    $ show_sprites(("si 1 sad", "s 4 happy"))
    voice "ch19_s_329"
    s "N-No, we're not! Right, everyone?{#ch19_s_329}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：さぁねぇ、どうかしら～。  [voice 3376]
    $ show_sprites(("k 4", "s 4 happy"))
    voice "ch19_k_083"
    k "Oh, I wonder…{#ch19_k_083}"

    # [SPRITE   lay5     hide]
    # [LAYER    lay0     image=+621, level=160, dir=2A]
    # タバサ：……。
    t "…{#ch19_t_050}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay2     image=+493, level=160, dir=1A]
    # シエスタ：まさか、ミス・ヴァリエール……。
    $ show_sprites(("si 1 angry", "t 4"))
    voice "ch19_si_005"
    si "Wait a minute… Miss Vallière, did you kiss Saito-san?!{#ch19_si_005}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay1     image=+343, level=160, dir=2A]
    # ルイズ：な、なに言ってるのよ？
    $ show_sprites(("si 1 angry", "l 3 shy"))
    voice "ch19_l_269"
    l "W-What are you talking about? That's impossible.{#ch19_l_269}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     image=+409, level=160, dir=1B]
    # サイト：そ、そうだよ。
    $ show_sprites(("si 1 angry", "s 2 shy"))
    voice "ch19_s_330"
    s "R-Right. I'd never kiss Louise. Ha ha, ha ha ha…{#ch19_s_330}"

    # シエスタ：いいえ、わたしの女のカンが、
    voice "ch19_si_006"
    si "Oh, yes, you did. Call it a woman's intuition, but I know you kissed Miss Vallière, Saito-san.{#ch19_si_006}"

    # [SPRITE   lay5     image=+442, level=160, dir=2B]
    # サイト：そ、そんなこと……。  [voice 11993]
    $ show_sprites(("si 1 angry", "s 4 shy"))
    voice "ch19_s_331"
    s "Th-There's no way…{#ch19_s_331}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # ルイズ：あるはずないでしょ？  [voice 6531]
    $ show_sprites(("si 1 angry", "l 1 shy"))
    voice "ch19_l_270"
    l "…we'd ever do that, right?{#ch19_l_270}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay2     image=+494, level=140, dir=1A]
    # シエスタ：なら、お二人とも……。
    $ show_sprites(("si 1 angry",))
    voice "ch19_si_007"
    si "Then both of you—look straight into my eyes!{#ch19_si_007}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay5     image=+408, level=140, dir=1B]
    # サイト：……。  [voice 11994]
    $ show_sprites(("s 2 sad",))
    voice "ch19_s_332"
    s "…{#ch19_s_332}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+309, level=140, dir=1A]
    # ルイズ：……。  [voice 6532]
    $ show_sprites(("l 1 sad",))
    voice "ch19_l_271"
    l "…{#ch19_l_271}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay2     image=+496, level=140, dir=1A]
    # シエスタ：目……そらしましたね？  [voice 14804]
    $ show_sprites(("si 1 sad",))
    voice "ch19_si_008"
    si "You looked away, didn't you?{#ch19_si_008}"

    # [SPRITE   lay2     image=+494, level=140, dir=1A]
    # シエスタ：ミス・ヴァリエール！
    $ show_sprites(("si 1 angry",))
    voice "ch19_si_009"
    si "Miss Vallière! We made a pact, remember? Neither of us was to make a move behind the other's back!{#ch19_si_009}"

    # [SPRITE   lay2     image=+527, level=140, dir=2A]
    # シエスタ：裏切ったんですね！
    $ show_sprites(("si 4 angry",))
    voice "ch19_si_010"
    si "You betrayed me! That's awful!{#ch19_si_010}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：……。  [voice 6533]
    $ show_sprites(("l 1 sad",))
    voice "ch19_l_272"
    l "…{#ch19_l_272}"

    # [SPRITE   lay1     hide]
    # → next scene 768
    jump ch19_3_scene_768

label ch19_3_scene_767:

    # [SPRITE   lay5     image=+403, level=160, dir=1B]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [BGM      bgm      play=+4]

    # [BG       stage    image=+29, level=200]
    $ fade_fx("osman_cabinet", new_music="t3")
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BGM      bgm      play=+30]
    pause(1.0)
    $ play_bgm("t29", fadein=1.0, restart=True)
    # [SPRITE   lay1     hide]
    # [SPRITE   lay2     image=+497, level=160, dir=1A]
    # シエスタ：サイトさん！
    $ show_sprites(("si 1 shy", "s 2 happy"))
    voice "ch19_si_011"
    si "Saito-san! Thank you for worrying about me.{#ch19_si_011}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：ちょ、ちょっとシエスタ。  [voice 11995]
    $ show_sprites(("si 1 shy", "s 2 sad"))
    voice "ch19_s_333"
    s "J-Just a moment, Siesta.{#ch19_s_333}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：ちょっと、シエスタ！
    $ show_sprites(("si 1 shy", "l 3 angry"))
    voice "ch19_l_273"
    l "Hey, Siesta! Why are you snuggling up to Saito?!{#ch19_l_273}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：わ、わたしは心配してくれた
    $ show_sprites(("si 1", "l 3 angry"))
    voice "ch19_si_012"
    si "I-I'm just expressing my gratitude to Saito-san for worrying about me.{#ch19_si_012}"

    # ルイズ：感謝の意を表すると、なんで寄り添うのよ。  [voice 6535]
    voice "ch19_l_274"
    l "And you have to snuggle up to him to thank him?{#ch19_l_274}"

    # [SPRITE   lay2     image=+493, level=160, dir=1A]
    # シエスタ：なら、言わせていただきますけど、
    $ show_sprites(("si 1 angry", "l 3 angry"))
    voice "ch19_si_013"
    si "Well, if I may say so, Miss Vallière, you're far too hard on Saito-san.{#ch19_si_013}"

    # シエスタ：こんな大仕事をしたんです。
    voice "ch19_si_014"
    si "After everything he's done, you could at least give him a little praise!{#ch19_si_014}"

    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # ルイズ：……。  [voice 6536]
    $ show_sprites(("si 1 angry", "l 3 sad"))
    voice "ch19_l_275"
    l "…{#ch19_l_275}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay1     hide]
    # → next scene 768
    jump ch19_3_scene_768

label ch19_3_scene_768:

    # [BGM      bgm      play=+30]

    # [BG       stage    image=+29, level=200]
    $ fade_fx("osman_cabinet", new_music="t29")
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：あら、タバサ。
    $ show_sprites(("t 1", "k 1"))
    voice "ch19_k_084"
    k "Come on, Tabitha. Let's make ourselves scarce.{#ch19_k_084}"

    # タバサ：うん。  [voice 15625]
    voice "ch19_t_051"
    t "Mm."

    # [LAYER    lay0     hide]
    # [SPRITE   lay6     hide]
    # [SPRITE   lay10    image=+918, level=160, dir=1A]
    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # オスマン：ミスタ・コルベール。
    $ show_sprites(("o 1", "c 1"))
    voice "ch19_o_016"
    o "Professor Colbert, let's take the prisoners and be on our way as well.{#ch19_o_016}"

    # コルベール：はい。  [voice 1166]
    voice "ch19_c_107"
    c "Yes.{#ch19_c_107}"

    # [SPRITE   lay10    hide]
    # [SPRITE   lay9     hide]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：ちょ、ちょっと。  [voice 11996]
    $ show_sprites(("s 2 sad",))
    voice "ch19_s_334"
    s "J-Just a moment.{#ch19_s_334}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：もう、許さない。
    $ show_sprites(("l 3 angry", "s 2 sad"))
    voice "ch19_l_276"
    l "I won't forgive you. It's all this stupid dog's fault!{#ch19_l_276}"

    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：ちょ、ちょっと待てよ。
    $ show_sprites(("l 3 angry", "s 4 angry"))
    voice "ch19_s_335"
    s "W-Wait a minute! Siesta, run! Stay here any longer and you might not make it out alive!{#ch19_s_335}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay2     image=+530, level=160, dir=2A]
    # シエスタ：いいんです。
    $ show_sprites(("l 3 angry", "si 4 shy"))
    voice "ch19_si_015"
    si "I don't mind! I don't know what's going to happen, but as long as I'm with you, Saito-san, I couldn't ask for more!{#ch19_si_015}"

    # [SPRITE   lay1     image=+372, level=160, dir=3A]
    # ルイズ：分かったわ。
    $ show_sprites(("l 2 angry", "si 4 shy"))
    voice "ch19_l_277"
    l "I see. You've got nerve.{#ch19_l_277}"

    play sound sfx_0095
    # [BG       stage    vibrate=21]
    # [EVENT_CG event    vibrate=21]
    # [SPRITE   lay10    vibrate=21]
    # [SPRITE   lay21    vibrate=21]
    # [SPRITE   lay1     vibrate=21]
    # [SPRITE   lay19    vibrate=21]
    # [SPRITE   lay20    vibrate=21]
    # [SPRITE   lay2     vibrate=21]
    # [SPRITE   lay5     vibrate=21]
    # [SPRITE   lay9     vibrate=21]
    # [SPRITE   lay6     vibrate=21]
    # [LAYER    lay0     vibrate=21]
    # [VIBRATE vibrate(3)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    hide, reset]
    # [SPRITE   lay10    hide, reset]
    # [SPRITE   lay21    hide, reset]
    # [SPRITE   lay1     reset]
    # [SPRITE   lay19    hide, reset]
    # [SPRITE   lay20    hide, reset]
    # [SPRITE   lay2     reset]
    # [SPRITE   lay5     hide, reset]
    # [SPRITE   lay9     hide, reset]
    # [SPRITE   lay6     hide, reset]
    # [LAYER    lay0     hide, reset]
    # [LAYER    white    image=+2, level=0]

    # [SPRITE   lay10    hide]
    # [SPRITE   lay21    x=464, y=416]
    # [SPRITE   lay1     hide]
    # [SPRITE   lay19    x=464, y=416]
    # [SPRITE   lay20    x=464, y=416]
    # [SPRITE   lay2     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay9     hide]
    # [SPRITE   lay6     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    image=+88, level=200]
    $ flash_fx("sky", type="cg", flash_timing=(1.0, 0.5, 1.0))
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # ルイズ：サイトのバカー！  [voice 6539]

    voice "ch19_l_278"
    l "Saito, you idiot!{#ch19_l_278}"

    play sound sfx_0062
    $ ps2_wait_se0()
    play sound sfx_0061
    # [BG       stage    vibrate=14]
    # [EVENT_CG event    vibrate=14]
    # [SPRITE   lay10    vibrate=14]
    # [SPRITE   lay21    vibrate=14]
    # [SPRITE   lay1     hide, vibrate=14]
    # [SPRITE   lay19    vibrate=14]
    # [SPRITE   lay20    vibrate=14]
    # [SPRITE   lay2     vibrate=14]
    # [SPRITE   lay5     vibrate=14]
    # [SPRITE   lay9     vibrate=14]
    # [SPRITE   lay6     vibrate=14]
    # [LAYER    lay0     vibrate=14]
    # [VIBRATE vibrate(2)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    hide, reset]
    # [SPRITE   lay10    hide, reset]
    # [SPRITE   lay21    hide, reset]
    # [SPRITE   lay1     hide, reset]
    # [SPRITE   lay19    hide, reset]
    # [SPRITE   lay20    hide, reset]
    # [SPRITE   lay2     hide, reset]
    # [SPRITE   lay5     hide, reset]
    # [SPRITE   lay9     hide, reset]
    # [SPRITE   lay6     hide, reset]
    # [LAYER    lay0     hide, reset]
    # サイト：ぎゃー！！！  [voice 11998]
    voice "ch19_s_336"
    s "Aaaagh!!!{#ch19_s_336}"

    stop se1
    # [BGM      bgm      stop=4000]
label ps2_exit_768:
    $ show_sprites(None)
    $ dissolve_fx("black", duration=4.0, stop_music=True, music_fadeout=4.0, window_hide=True)
    pause 1.0
    jump ch20_scene_770

    # ==== КОНЕЦ ГЛАВЫ 19 ====
    jump ch20
    return

