# SCENE 314: moveInit(320, 53, 3, 4), moveItem destinations 1383..1403.
default ch5_4_seen = set()

label ch5_4:
    $ ch5_4_seen = set()

label ch5_4_map:
    if len(ch5_4_seen) >= 3:
        jump ch5_5
    $ show_sprites(None)
    $ scene_fx("", "theatre_inside_2", new_music="t3", window_hide=True, hide=True)
    $ choices = []
    if "a" not in ch5_4_seen:
        $ choices.append({"sprite": "si 2", "text": "Stage{#map314}", "target": "ch5_4_visit_a", "jump": True})
    if "b" not in ch5_4_seen:
        $ choices.append({"sprite": "t 5", "text": "Theatre{#map314}", "target": "ch5_4_visit_b", "jump": True})
    if "c" not in ch5_4_seen:
        $ choices.append({"sprite": "ha 2", "text": "Castle entrance{#map314}", "target": "ch5_4_visit_c", "jump": True})
    if "d" not in ch5_4_seen:
        $ choices.append({"sprite": "k 2", "text": "Inn{#map314}", "target": "ch5_4_visit_d", "jump": True})
    if "e" not in ch5_4_seen:
        $ choices.append({"sprite": "m 2", "text": "Main street{#map314}", "target": "ch5_4_visit_e", "jump": True})
    $ sprite_choice(choices, music=None, background="images/bg/theatre_inside_2.webp", bg_position="fullscreen")

label ch5_4_visit_a:
    $ ch5_4_seen.add("a")
    stop music fadeout 0.5
    call ch5_4_a from _call_ch5_4_a
    jump ch5_4_map

label ch5_4_visit_b:
    $ ch5_4_seen.add("b")
    stop music fadeout 0.5
    call ch5_4_b from _call_ch5_4_b
    jump ch5_4_map

label ch5_4_visit_c:
    $ ch5_4_seen.add("c")
    stop music fadeout 0.5
    call ch5_4_c from _call_ch5_4_c
    jump ch5_4_map

label ch5_4_visit_d:
    $ ch5_4_seen.add("d")
    stop music fadeout 0.5
    call ch5_4_d from _call_ch5_4_d
    jump ch5_4_map

label ch5_4_visit_e:
    $ ch5_4_seen.add("e")
    stop music fadeout 0.5
    call ch5_4_e from _call_ch5_4_e
    jump ch5_4_map

label ch5_4_a:
    # ==== SCENE 1383 ====
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [BG +54 → theatre_inside]
    $ fade_fx("theatre_inside", new_music="t6")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay20 +1065 → w 1 angry]
    $ show_sprites(("w 1 angry"))
    # [lay2 +506 → si 2 sad]
    $ show_sprites(("w 1 angry", "si 2 sad"))
    th "Oh — Siesta and Weatherby are here.{#ch5_4_th_001}"
    # JA: （あれ、シエスタとウェザリーがいる）
    voice "ch5.4_w_001"
    w "What's wrong with young people these days?! All that talent going to waste!"
    # JA[15866]: どうして最近の若い子はみんなこうなの！ / せっかくいい才能を持ってるのに、 / もったいないわ。
    # [lay20 hide]
    $ show_sprites(("si 2 sad"))
    # [lay2 hide]
    $ show_sprites(None)
    # [lay2 +507 → si 2 sad]
    $ show_sprites(("si 2 sad"))
    voice "ch5.4_si_001"
    si "Saito-san… She's been complaining to me about everyone like this the whole time…"
    # JA[14458]: サイトさん……。 / わたし、あの調子でずっとみんなの愚痴を / 聞いてるんです……。
    $ update_sympathy(20, char_key="siesta")
    # [lay2 hide]
    $ show_sprites(None)
    # [lay2 +506 → si 2 sad]
    $ show_sprites(("si 2 sad"))
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("s 3 sad", "si 2 sad"))
    th "…R-really?{#ch5_4_th_002}"
    # JA: （……マ、マジ？）
    # [lay5 hide]
    $ show_sprites(("si 2 sad"))
    # [lay20 +1065 → w 1 angry]
    $ show_sprites(("w 1 angry", "si 2 sad"))
    voice "ch5.4_w_002"
    w "Hey, are you listening to me?! Honestly, young people these days!"
    # JA[15867]: ちょっと、聞いてるの！ / ホントに今の若い子達は！

    # ---- 【選択肢】 ----
    menu:
        "That's not true!":
            # JA: そんなことはないです！
            # ==== SCENE 1384 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay20 +1065 → w 1 angry]
            $ show_sprites(("w 1 angry"))
            # [lay2 +506 → si 2 sad]
            $ show_sprites(("w 1 angry", "si 2 sad"))

            # [BG +54 → theatre_inside]
            $ fade_fx("theatre_inside", new_music="t6")
            # [lay2 hide]
            $ show_sprites(("w 1 angry"))
            # [lay5 +394 → s 1 angry]
            $ show_sprites(("w 1 angry", "s 1 angry"))
            voice "ch5.4_s_001"
            s "That's not true!"
            # JA[9873]: そんなことはないです！
            voice "ch5.4_s_002"
            s "They're the best friends I could ask for. Sure, they're spoiled, and sometimes I can't stand them…"
            # JA[9874]: あいつらは最高の仲間達です。 / そりゃ、ワガママだったり、 / 鼻持ちならなかったりするけど……。
            voice "ch5.4_s_003"
            s "But when they do something, they don't do it halfway."
            # JA[9875]: でも、いいかげんなことをする奴らじゃ / ないです。
            # [lay5 hide]
            $ show_sprites(("w 1 angry"))
            # [lay2 +506 → si 2 sad]
            $ show_sprites(("w 1 angry", "si 2 sad"))
            voice "ch5.4_si_002"
            si "Saito-san…"
            $ tndl(30)
            # JA[14459]: サイトさん……。
            # [lay20 +1067 → w 1 sad]
            $ show_sprites(("w 1 sad", "si 2 sad"))
            voice "ch5.4_w_003"
            w "It seems I've insulted your friends. I'm sorry."
            # JA[15868]: きみの友人を侮辱してしまったようだな。 / すまなかった。
            # [lay2 hide]
            $ show_sprites(("w 1 sad"))
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("w 1 sad", "s 1 sad"))
            voice "ch5.4_s_004"
            s "N-no, I do think they're partly to blame this time for being so selfish."
            # JA[9876]: い、いや今回はあいつらのワガママも / 悪いとは思うんですよ。
            voice "ch5.4_s_005"
            s "I think they're worrying too much about things like their families' reputations."
            # JA[9877]: まあ、実家の体面とかいろいろ難しいことを / 考えすぎてるんだと思うんです。
            voice "ch5.4_w_004"
            w "Well, nobles are like that, you know."
            # JA[15869]: まぁ、貴族とはそういう生き物だからね。
        "Well, you're right.":
            # JA: まあ、そうですね
            # ==== SCENE 1385 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay20 +1065 → w 1 angry]
            $ show_sprites(("w 1 angry"))
            # [lay2 +506 → si 2 sad]
            $ show_sprites(("w 1 angry", "si 2 sad"))

            # [BG +54 → theatre_inside]
            $ fade_fx("theatre_inside", new_music="t6")
            # [lay2 hide]
            $ show_sprites(("w 1 angry"))
            # [lay5 +390 → s 1]
            $ show_sprites(("w 1 angry", "s 1"))
            voice "ch5.4_s_006"
            s "Well, you're right. They're spoiled, they never listen, and they're always throwing it in my face that I'm a commoner."
            # JA[9878]: まぁ、そうですね。 / 確かにワガママだし、人の話を聞かないし。 / すぐ、平民だと言い出す。
            voice "ch5.4_s_007"
            s "But they'd never quit halfway through. Can you at least trust me on that?"
            # JA[9879]: でも、途中で投げ出すような / 人達じゃないんです。 / それだけは信じてもらえますか？
            # [lay20 hide]
            $ show_sprites(("s 1"))
            # [lay2 +500 → si 2]
            $ show_sprites(("si 2", "s 1"))
            voice "ch5.4_si_003"
            si "Saito-san…"
            # JA[14460]: サイトさん……。
            # [lay2 hide]
            $ show_sprites(("s 1"))
            # [lay20 +1067 → w 1 sad]
            $ show_sprites(("w 1 sad", "s 1"))
            voice "ch5.4_w_005"
            w "It seems I've insulted your friends. I'm sorry."
            # JA[15870]: きみの友人を侮辱してしまったようだな。 / すまなかった。
        "What am I supposed to do about it?!":
            # JA: 俺に言われても困る！
            # ==== SCENE 1386 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay20 +1065 → w 1 angry]
            $ show_sprites(("w 1 angry"))
            # [lay2 +506 → si 2 sad]
            $ show_sprites(("w 1 angry", "si 2 sad"))

            # [BG +54 → theatre_inside]
            $ fade_fx("theatre_inside", new_music="t6")
            # [lay2 hide]
            $ show_sprites(("w 1 angry"))
            # [lay5 +427 → s 3 angry]
            $ show_sprites(("w 1 angry", "s 3 angry"))
            voice "ch5.4_s_008"
            s "W-what am I supposed to do about it? I'm the one who has to put up with their every whim!"
            $ tndl(-30)
            # JA[9880]: お、俺に言われても困りますよ。 / あいつらのワガママにいつも振り回されてる / のは俺なんですから！
            # [lay20 +1063 → w 1 happy]
            $ show_sprites(("w 1 happy", "s 3 angry"))
            voice "ch5.4_w_006"
            w "Sounds like you've got your hands full too, Saito."
            # JA[15871]: サイトも苦労してるようだな。

    # ==== SCENE 1387 (переход после вариантов) ====
    # [if         if(isJump())] — не портируется
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [lay20 +1067 → w 1 sad]
    $ show_sprites(("w 1 sad"))
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("w 1 sad", "s 1 sad"))

    # [BG +54 → theatre_inside]
    $ fade_fx("theatre_inside", new_music="t6")
    # [lay20 hide]
    $ show_sprites(("s 1 sad"))
    # [lay2 +500 → si 2]
    $ show_sprites(("si 2", "s 1 sad"))
    voice "ch5.4_si_004"
    si "By the way, where are the other actors? I hardly ever see them."
    # JA[14461]: そういえば。 / 他の役者さんはどうされたんですか？ / あまりお見かけしないんですけど。
    # [lay5 +396 → s 1 sad]
    th "Come to think of it…{#ch5_4_th_003}"
    # JA: （そういえば……）
    # [lay5 hide]
    $ show_sprites(("si 2"))
    # [lay2 hide]
    $ show_sprites(None)
    # [lay20 +1067 → w 1 sad]
    $ show_sprites(("w 1 sad"))
    voice "ch5.4_w_007"
    w "This time, none of them quite fit the parts I had in mind."
    # JA[15872]: 今回はイメージに合う役者がいなくてね。
    # [lay20 +1061 → w 1]
    $ show_sprites(("w 1"))
    voice "ch5.4_w_008"
    w "You may be amateurs, but you're exactly what I had in mind for this play… That's why I was so keen to cast you."
    # JA[15873]: きみ達は素人ながら今回の芝居のイメージと / ぴったりで……それで是非とも使いたいと / 声をかけたのだけど。
    # [lay20 x=-96]
    # [lay2 +504 → si 2 angry]
    $ show_sprites(("w 1", "si 2 angry"))
    voice "ch5.4_si_005"
    si "O-oh, so that's why!"
    # JA[14462]: そ、そうだったんですか！
    th "Is that really true?{#ch5_4_th_004}"
    # JA: （それって本当かな？）
    th "Weatherby-san doesn't strike me as someone who'd hand the lead to an amateur without a second thought…{#ch5_4_th_005}"
    # JA: （ウェザリーさんは素人に主役を任せるような、 / 　そんなアバウトな事をよしとする人には / 　見えないんだけど……）
    th "Oh well, never mind.{#ch5_4_th_006}"
    # JA: （まぁ、いいか）
    stop se1
    stop music fadeout 1.0
    # [lay20 hide]
    $ show_sprites(("si 2 angry"))
    # [lay2 hide]
    $ show_sprites(None)
    # [lay5 hide]
    # [BG hide]
    $ scene_fx("fade" if len(ch5_4_seen) >= 3 else "", "black", hide=True, window_hide=True)
    # [MOVE       move()] — не портируется
    return

label ch5_4_b:
    # ==== SCENE 1388 ====
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [BG +50 → theatre_entrance]
    $ fade_fx("theatre_entrance", new_music="t8")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay0 +632 → t 5]
    $ show_sprites(("t 5"))
    th "Oh — Tabitha's here.{#ch5_4_th_007}"
    # JA: （あれ、タバサがいる）
    play sound sfx_0072
    t "…{#dots}"
    # JA: ……。
    $ update_sympathy(30, char_key="tabitha")
    th "She's even reading a book at a time like this…{#ch5_4_th_009}"
    # JA: （こんなときにも本を読んでるのか……）

    # ---- 【選択肢】 ----
    menu:
        "I wonder what book she's reading?":
            # JA: どんな本を読んでるんだろう？
            # ==== SCENE 1389 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay0 +632 → t 5]
            $ show_sprites(("t 5"))

            # [BG +50 → theatre_entrance]
            $ fade_fx("theatre_entrance", new_music="t8", sprites=("t 5",))
            th "What book could she be reading? L-let me just peek…{#ch5_4_th_010}"
            # JA: （どんな本を読んでるんだろう？ / 　そ、そぉっと覗いてみて……）
            voice "ch5.4_t_001"
            t "A book on leadership."
            # JA[15452]: 統率術の本。
            # [lay0 x=-96]
            # [lay5 +394 → s 1 angry]
            $ show_sprites(("t 5", "s 1 angry"))
            voice "ch5.4_s_009"
            s "W-whoa! You knew I was here?!"
            # JA[9881]: うわっ、わわっ！ / 気付いてたのか！
        "I'd hate to interrupt her.":
            # JA: 邪魔をしたら悪いな
            # ==== SCENE 1390 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay0 +632 → t 5]
            $ show_sprites(("t 5"))

            # [BG +50 → theatre_entrance]
            $ fade_fx("theatre_entrance", new_music="t8", sprites=("t 5",))
            th "It'd be rude to interrupt her reading… Maybe I should back off?{#ch5_4_th_011}"
            # JA: （読書の邪魔をしたら悪いな……。 / 　こりゃ撤退したほうがいいかな？）
            voice "ch5.4_t_002"
            t "A book on leadership."
            # JA[15453]: 統率術の本。
            $ update_sympathy(15, char_key="tabitha")
            $ tndl(-30)
            # [lay0 x=-96]
            # [lay5 +394 → s 1 angry]
            $ show_sprites(("t 5", "s 1 angry"))
            voice "ch5.4_s_010"
            s "Whoa! You noticed me?!"
            # JA[9882]: うわっ！ / 気付いてたのか！
        "Play a trick on her":
            # JA: いたずらしてみよう
            # ==== SCENE 1391 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay0 +632 → t 5]
            $ show_sprites(("t 5"))

            # [BG +50 → theatre_entrance]
            $ fade_fx("theatre_entrance", new_music="t8", sprites=("t 5",))
            th "She's really absorbed in that book…{#ch5_4_th_012}"
            # JA: （ずいぶんと熱心に読んでるなぁ……）
            th "When Tabitha sits there reading so quietly, she looks like a princess out of a story… or maybe a doll…{#ch5_4_th_013}"
            # JA: （こうして静かに本を読んでるタバサって、 / 　どこかの国のお姫さまみたいというか、 / 　お人形さんみたいで……）
            th "…I-I want to poke her cheek… It looks soft…{#ch5_4_th_014}"
            # JA: （……ほ、頬っぺたとかつついてみたく / 　なるよな。 / 　や、柔らかそうで……）
            th "Gulp. N-nice and easy…{#ch5_4_th_015}"
            # JA: （ゴクン。 / 　そ、そおっと……）
            voice "ch5.4_t_003"
            t "A book on leadership."
            # JA[15454]: 統率術の本。
            $ update_sympathy(-15, char_key="tabitha")
            $ tndl(30)
            # [lay0 x=-96]
            # [lay5 +394 → s 1 angry]
            $ show_sprites(("t 5", "s 1 angry"))
            voice "ch5.4_s_011"
            s "Whoa! Y-you scared me!"
            # JA[9883]: うわわっ！ / びっ、びっくりしたぁ！

    # ==== SCENE 1392 (переход после вариантов) ====
    # [if         if(isJump())] — не портируется
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [lay5 +394 → s 1 angry]
    $ show_sprites(("s 1 angry"))
    # [lay0 +632 → t 5]
    $ show_sprites(("t 5", "s 1 angry"))

    # [BG +50 → theatre_entrance]
    $ fade_fx("theatre_entrance", new_music="t8")
    # [lay5 +390 → s 1]
    $ show_sprites(("t 5", "s 1"))
    voice "ch5.4_s_012"
    s "A book on leadership?"
    # JA[9884]: 統率術の本？
    voice "ch5.4_t_004"
    t "The title is 'How to Become the Ideal Boss.'"
    # JA[15455]: タイトルは「理想の上司になるための本」。
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("t 5", "s 3 sad"))
    voice "ch5.4_s_013"
    s "O-oh, right."
    # JA[9885]: そ、そうなんだ。
    th "Oh, so Tabitha's trying to help in her own way.{#ch5_4_th_016}"
    # JA: （そうか、タバサなりに考えてくれてるんだ）
    voice "ch5.4_t_005"
    t "Don't worry — you can do it."
    # JA[15456]: 大丈夫、あなたならできるわ。
    voice "ch5.4_s_014"
    s "Huh?{#ch5_4_v9886}"
    # JA[9886]: えっ？
    th "I-is she trying to cheer me up?{#ch5_4_th_017}"
    # JA: （は、励まされてる？）
    voice "ch5.4_t_006"
    t "Believe in yourself."
    # JA[15457]: 自分を信じて。
    # [lay5 +425 → s 3 happy]
    $ show_sprites(("t 5", "s 3 happy"))
    voice "ch5.4_s_015"
    s "R-right! I got it!"
    # JA[9887]: あ、ああ！ / 分かった！
    voice "ch5.4_s_016"
    s "Thanks, Tabitha! I'll give it a try!"
    # JA[9888]: ありがとう、タバサ！ / 頑張ってみるよ！
    # [lay5 hide]
    $ show_sprites(("t 5"))
    # [lay0 x=64]
    # [lay0 +634 → t 5 happy]
    $ show_sprites(("t 5 happy"))
    voice "ch5.4_t_007"
    t "It really worked."
    # JA[15458]: 本当に効いた。
    # [lay0 hide]
    $ show_sprites(None)
    # [BG hide]
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    # [BG +54 → theatre_inside]
    $ dissolve_fx("theatre_inside", duration=1.0, hide=True, window_hide=True)
    # [TRANS   trans("crossfade", 1000)] — переход выполняется dissolve_fx
    # [lay5 +392 → s 1 happy]
    $ show_sprites(("s 1 happy"))
    voice "ch5.4_s_017"
    s "I never expected that kind of encouragement from Tabitha. I'd better give it my all."
    # JA[9889]: タバサがあんなに励ましてくれるなんて。 / 頑張らないとな。
    # [lay5 hide]
    $ show_sprites(None)
    # [lay19 +946 → d 1 sad]
    $ show_sprites(("d 1 sad"))
    voice "ch5.4_d_001"
    th "…Uh, partner, aren't you a little too easy to win over?"
    # JA[1246]: （……あ、相棒。 / 　ちと、単純すぎねーか？）
    stop se1
    stop music fadeout 1.0
    # [lay19 hide]
    $ show_sprites(None)
    # [BG hide]
    $ scene_fx("fade" if len(ch5_4_seen) >= 3 else "", "black", hide=True, window_hide=True)
    # [MOVE       move()] — не портируется
    return

label ch5_4_c:
    # ==== SCENE 1393 ====
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [BG +58 → town_square]
    $ fade_fx("town_square", new_music="t9")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay5 +390 → s 1]
    $ show_sprites(("s 1"))
    th "Oh — Louise, the princess, and Haruna are here too.{#ch5_4_th_018}"
    # JA: （あ、ルイズとお姫さま。 / 　春奈もいる）
    # [lay5 hide]
    $ show_sprites(None)
    # [lay1 +317 → l 6 angry]
    $ show_sprites(("l 6 angry"))
    # [lay8 +808 → h 5]
    $ show_sprites(("l 6 angry", "h 5"))
    voice "ch5.4_l_001"
    l "Why on earth did you join a troupe like this?!"
    # JA[4986]: なんで、こんな劇団においでに / なったんですか！？
    voice "ch5.4_h_001"
    h "Why, I'm interested in the theater too, you know."
    # JA[459]: あら、わたくしだって劇団に興味があるのよ。
    voice "ch5.4_l_002"
    l "B-but that doesn't mean you have to go on stage!"
    # JA[4987]: だ、だからって舞台にまで立つ必要なんて！
    th "It'd be awkward to show myself now… Maybe I should slip away.{#ch5_4_th_019}"
    # JA: （なんか、出て行きにくくなっちゃったな。 / 　退散するか……）
    # [lay1 hide]
    $ show_sprites(("h 5"))
    # [lay8 hide]
    $ show_sprites(None)
    # [lay7 +962 → ha 2]
    $ show_sprites(("ha 2"))
    voice "ch5.4_ha_001"
    ha "Oh, Hiraga-kun!"
    # JA[1939]: あ、平賀くん！
    # [lay7 x=-96]
    # [lay5 +425 → s 3 happy]
    $ show_sprites(("ha 2", "s 3 happy"))
    voice "ch5.4_s_018"
    s "…H-hi there."
    # JA[9890]: ……ど、どもッス。
    # [lay7 hide]
    $ show_sprites(("s 3 happy"))
    # [lay8 +808 → h 5]
    $ show_sprites(("h 5", "s 3 happy"))
    voice "ch5.4_h_002"
    h "Good work, familiar."
    # JA[460]: お疲れさまです。 / 使い魔さん。
    $ update_sympathy(50, char_key="henrietta")
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("h 5", "s 3 sad"))
    voice "ch5.4_s_019"
    s "Are you sure it's all right for you to be doing this?"
    # JA[9891]: 本当に大丈夫なんですか？ / こんなことをしてて。
    # [lay5 hide]
    $ show_sprites(("h 5"))
    # [lay1 +317 → l 6 angry]
    $ show_sprites(("h 5", "l 6 angry"))
    voice "ch5.4_l_003"
    l "O-of course it isn't!"
    # JA[4988]: だ、大丈夫なワケないでしょ！
    # [lay8 +810 → h 5 happy]
    $ show_sprites(("h 5 happy", "l 6 angry"))
    voice "ch5.4_h_003"
    h "It's perfectly fine… as long as my subjects don't find out."
    # JA[461]: 大丈夫ですよ……。 / 民衆にバレなければ。
    # [lay1 +319 → l 6 sad]
    $ show_sprites(("h 5 happy", "l 6 sad"))
    voice "ch5.4_l_004"
    l "H-how can you be so careless?!"
    # JA[4989]: そ、そんないい加減な！
    # [lay8 hide]
    $ show_sprites(("l 6 sad"))
    # [lay7 +962 → ha 2]
    $ show_sprites(("ha 2", "l 6 sad"))
    voice "ch5.4_ha_002"
    ha "A-but, well. Everyone is very good at dancing and acting, aren't they?"
    # JA[1940]: あ、で、でも。 / 皆さんダンスや、演技がとても上手なんですね。
    voice "ch5.4_l_005"
    l "W-well, every noble is expected to know how to dance…"
    # JA[4990]: ま、まぁ、ダンスは貴族のたしなみだし……。
    # [lay7 +968 → ha 2 sad]
    $ show_sprites(("ha 2 sad", "l 6 sad"))
    voice "ch5.4_ha_003"
    ha "Oh… So it's expected of nobles… And then there's me…"
    # JA[1941]: はあ……貴族のたしなみかぁ……。 / それにひきかえ私なんか……。
    # [lay19 +946 → d 1 sad]
    $ show_sprites(("ha 2 sad", "d 1 sad", "l 6 sad"))
    voice "ch5.4_d_002"
    th "Partner, say something… Can't you see how upset she is?"
    # JA[1247]: （相棒、何か言ってやれ……。 / 　何か本気で落ち込んでるぞ？）
    # [lay8 hide]
    # [lay5 hide]
    # [lay1 hide]
    $ show_sprites(("ha 2 sad", "d 1 sad"))
    # [lay19 hide]
    $ show_sprites(("ha 2 sad"))
    # [lay7 hide]
    $ show_sprites(None)
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("s 3 sad"))
    voice "ch5.4_s_020"
    s "B-but what am I supposed to say?"
    # JA[9892]: そ、そんなこといわれても。

    # ---- 【選択肢】 ----
    menu:
        "There's more to a girl than dancing!":
            # JA: 女の子の価値はダンスじゃない！
            # ==== SCENE 1394 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +429 → s 3 sad]
            $ show_sprites(("s 3 sad"))

            # [BG +58 → town_square]
            $ fade_fx("town_square", new_music="t9")
            # [lay19 x=304]
            # [lay5 +390 → s 1]
            $ show_sprites(("s 1"))
            voice "ch5.4_s_021"
            s "There's more to a girl than how well she dances!"
            # JA[9893]: 女の子の価値はダンスとかじゃないって！
            # [lay5 x=224]
            # [lay7 +962 → ha 2]
            $ show_sprites(("ha 2", "s 1"))
            voice "ch5.4_ha_004"
            ha "Eh, really?{#ch5_4_v1942}"
            # JA[1942]: え、そうなの？
            voice "ch5.4_s_022"
            s "So what if Louise can dance? You've got something she hasn't, Haruna!"
            # JA[9894]: ちょっとダンスが出来たからって / なんだっていうんだ！ / 春奈にはルイズにないものがあるさ！
            # [lay7 hide]
            $ show_sprites(("s 1"))
            # [lay1 +313 → l 6]
            $ show_sprites(("l 6", "s 1"))
            voice "ch5.4_l_006"
            l "Just out of curiosity, Saito… What exactly does Haruna have that I don't?"
            # JA[4991]: サイト、参考までに聞くけど。 / わたしになくてハルナが持ってる / ものってなぁに？
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-30)
            # [lay5 +429 → s 3 sad]
            $ show_sprites(("l 6", "s 3 sad"))
            voice "ch5.4_s_023"
            s "W-well, uh… Good question."
            # JA[9895]: そ、そりゃ、その……。 / なんだろうねぇ。
            # [lay1 hide]
            $ show_sprites(("s 3 sad"))
            # [lay7 +968 → ha 2 sad]
            $ show_sprites(("ha 2 sad", "s 3 sad"))
            voice "ch5.4_ha_005"
            ha "Hiraga-kun…{#ch5_4_v1943}"
            # JA[1943]: 平賀くん……。
        "Why not ask Louise to teach you?":
            # JA: ルイズに教えてもらえば？
            # ==== SCENE 1395 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +429 → s 3 sad]
            $ show_sprites(("s 3 sad"))

            # [BG +58 → town_square]
            $ fade_fx("town_square", new_music="t9")
            # [lay5 +390 → s 1]
            $ show_sprites(("s 1"))
            voice "ch5.4_s_024"
            s "Why not ask Louise to teach you how to dance?"
            # JA[9896]: 教えてもらえばいいんじゃないか？ / ルイズにダンスとか……。
            # [lay5 x=224]
            # [lay7 +962 → ha 2]
            $ show_sprites(("ha 2", "s 1"))
            voice "ch5.4_ha_006"
            ha "Eh?{#ch5_4_v1944}"
            # JA[1944]: え？
            voice "ch5.4_s_025"
            s "It's a great chance to learn one of those things nobles are supposed to know."
            # JA[9897]: この機会に、貴族のたしなみっていうのを / 勉強したらいいじゃん。
            # [lay7 +964 → ha 2 happy]
            $ show_sprites(("ha 2 happy", "s 1"))
            voice "ch5.4_ha_007"
            ha "Y-you're right. I should make the most of this chance."
            # JA[1945]: そ、そうだよね。 / これを良い機会と思わなくちゃ。
        "You have your own strengths, Haruna!":
            # JA: 春奈には春奈の良さがある！
            # ==== SCENE 1396 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +429 → s 3 sad]
            $ show_sprites(("s 3 sad"))

            # [BG +58 → town_square]
            $ fade_fx("town_square", new_music="t9")
            # [lay5 +390 → s 1]
            $ show_sprites(("s 1"))
            voice "ch5.4_s_026"
            s "You've got your own strengths, Haruna!"
            # JA[9898]: 春奈には春奈の良いところがあるって！
            # [lay5 x=224]
            # [lay7 +968 → ha 2 sad]
            $ show_sprites(("ha 2 sad", "s 1"))
            voice "ch5.4_ha_008"
            ha "…Y-you think so?"
            # JA[1946]: ……そ、そうかな？
            # [lay5 +429 → s 3 sad]
            $ show_sprites(("ha 2 sad", "s 3 sad"))
            voice "ch5.4_s_027"
            s "M-maybe."
            # JA[9899]: た、たぶん。
            # [lay7 +964 → ha 2 happy]
            $ show_sprites(("ha 2 happy", "s 3 sad"))
            voice "ch5.4_ha_009"
            ha "Hehe… Thanks for cheering me up, Hiraga-kun."
            # JA[1947]: ふふふ……ありがとう、平賀くん。 / 励ましてくれて。
            $ update_sympathy(10, char_key="haruna")
            $ tndl(-30)

    # ==== SCENE 1397 (переход после вариантов) ====
    # [if         if(isJump())] — не портируется
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [lay7 +968 → ha 2 sad]
    $ show_sprites(("ha 2 sad"))
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("ha 2 sad", "s 3 sad"))

    # [BG +58 → town_square]
    $ fade_fx("town_square", new_music="t9")
    # [lay7 hide]
    $ show_sprites(("s 3 sad"))
    # [lay1 +313 → l 6]
    $ show_sprites(("l 6", "s 3 sad"))
    voice "ch5.4_l_007"
    l "For starters, you need to work on your dancing too, Saito. This just won't do."
    # JA[4992]: とりあえず、サイトにもダンスが / 上手くなってもらわないとね。 / このままじゃ、ぜんぜん駄目だわ。
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("l 6", "s 1 sad"))
    voice "ch5.4_s_028"
    s "W-what?! So it really has come to this?"
    # JA[9900]: げ、げぇっ！ / やっぱりそうなる？
    # [lay1 hide]
    $ show_sprites(("s 1 sad"))
    # [lay7 +962 → ha 2]
    $ show_sprites(("ha 2", "s 1 sad"))
    voice "ch5.4_ha_010"
    ha "Y-yes, Hiraga-kun, you'll have to work hard too!"
    # JA[1948]: そ、そうですね。 / 平賀くんにも頑張ってもらわないと！
    # [lay5 hide]
    $ show_sprites(("ha 2"))
    # [lay8 +810 → h 5 happy]
    $ show_sprites(("ha 2", "h 5 happy"))
    voice "ch5.4_h_004"
    h "Then I'll help out as well."
    # JA[462]: じゃあ、わたくしもお手伝いするわ。
    # [lay1 hide]
    # [lay19 x=304]
    # [lay7 hide]
    $ show_sprites(("h 5 happy"))
    # [lay8 hide]
    $ show_sprites(None)
    # [lay5 hide]
    # [lay5 +430 → s 3 sad]
    $ show_sprites(("s 3 sad"))
    voice "ch5.4_s_029"
    s "H-help meee!"
    # JA[9901]: た、助けてぇぇぇっ！
    stop se1
    stop music fadeout 1.0
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    $ scene_fx("fade" if len(ch5_4_seen) >= 3 else "", "black", hide=True, window_hide=True)
    # [MOVE       move()] — не портируется
    return

label ch5_4_d:
    # ==== SCENE 1398 ====
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [BG +41 → room_bed]
    $ fade_fx("room_bed", new_music="t7")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay5 +390 → s 1]
    $ show_sprites(("s 1"))
    th "Oh — Kirche is here.{#ch5_4_th_020}"
    # JA: （あれ、キュルケがいる）
    voice "ch5.4_s_030"
    s "Hey, Kirche!"
    # JA[9902]: やぁ、キュルケ。
    # [lay5 x=224]
    # [lay6 +693 → k 2 sad]
    $ show_sprites(("k 2 sad", "s 1"))
    voice "ch5.4_k_001"
    k "…Eek! Oh, what is it, Darling?"
    # JA[2987]: ……キャッ！ / あら、どうしたの？ / ダーリン？
    $ update_sympathy(20, char_key="kirche")
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("k 2 sad", "s 3 sad"))
    voice "ch5.4_s_031"
    s "Um, well, that is…"
    # JA[9903]: えっと、だな……。
    # [lay6 +687 → k 2]
    $ show_sprites(("k 2", "s 3 sad"))
    voice "ch5.4_k_002"
    k "…Let me guess. You want to know if I'm coming back to rehearsal, right?"
    # JA[2988]: ……練習には戻らないのか、でしょう？
    voice "ch5.4_s_032"
    s "Uh… Well… Yes."
    # JA[9904]: うっ……いや、まあ……。 / ……そうです。
    # [lay6 +693 → k 2 sad]
    $ show_sprites(("k 2 sad", "s 3 sad"))
    voice "ch5.4_k_003"
    k "Aww, but it's such a hassle…"
    # JA[2989]: え～～。 / だって、面倒くさいし……。

    # ---- 【選択肢】 ----
    menu:
        "A-a hassle?!":
            # JA: め、面倒くさいって
            # ==== SCENE 1399 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +429 → s 3 sad]
            $ show_sprites(("s 3 sad"))
            # [lay6 +693 → k 2 sad]
            $ show_sprites(("k 2 sad", "s 3 sad"))

            # [BG +41 → room_bed]
            $ fade_fx("room_bed", new_music="t7")
            # [lay5 +427 → s 3 angry]
            $ show_sprites(("k 2 sad", "s 3 angry"))
            voice "ch5.4_s_033"
            s "A-a hassle?! How can you take this so lightly?!"
            # JA[9905]: め、面倒くさいって……そんないい加減な！
            # [lay6 +689 → k 2 happy]
            $ show_sprites(("k 2 happy", "s 3 angry"))
            voice "ch5.4_k_004"
            k "Oh, can't we just forget about it? I'm bored with it anyway."
            # JA[2990]: もう、いいじゃない。 / そんなこと……。 / 飽きちゃったんだし。
            voice "ch5.4_s_034"
            s "But you can't just…!"
            # JA[9906]: そうはいってもさ！
            voice "ch5.4_k_005"
            k "Hee hee hee…{#ch5_4_v2991}"
            # JA[2991]: うふふふ……。
        "Come back to rehearsal, will you?":
            # JA: なあ、戻ってこいよ
            # ==== SCENE 1400 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +429 → s 3 sad]
            $ show_sprites(("s 3 sad"))
            # [lay6 +693 → k 2 sad]
            $ show_sprites(("k 2 sad", "s 3 sad"))

            # [BG +41 → room_bed]
            $ fade_fx("room_bed", new_music="t7", sprites=("k 2 sad", "s 3 sad",))
            # [lay5 +429 → s 3 sad]
            voice "ch5.4_s_035"
            s "Hey, come back to rehearsal…"
            # JA[9907]: なあ、戻ってこいよ……。
            # [lay6 +689 → k 2 happy]
            $ show_sprites(("k 2 happy", "s 3 sad"))
            voice "ch5.4_k_006"
            k "Hmm… Should I?"
            # JA[2992]: どうしようかな～～？
            # [lay5 +390 → s 1]
            $ show_sprites(("k 2 happy", "s 1"))
            voice "ch5.4_s_036"
            s "No one lights up the stage like you do, Kirche!"
            # JA[9908]: やっぱり舞台で映えるのは / キュルケじゃないと無理だって！
            # [lay6 +687 → k 2]
            $ show_sprites(("k 2", "s 1"))
            voice "ch5.4_k_007"
            k "…Oh my, you think so too, Darling?"
            # JA[2993]: ……あらあら、ダーリンもそう思う？
            $ update_sympathy(10, char_key="kirche")
            $ tndl(-30)
            # [lay5 +425 → s 3 happy]
            $ show_sprites(("k 2", "s 3 happy"))
            voice "ch5.4_s_037"
            s "I do! I do!"
            # JA[9909]: 思う！ / 思う！
        "I'd love to skip rehearsal too, but…":
            # JA: 俺もサボりたいけどさ
            # ==== SCENE 1401 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +429 → s 3 sad]
            $ show_sprites(("s 3 sad"))
            # [lay6 +693 → k 2 sad]
            $ show_sprites(("k 2 sad", "s 3 sad"))

            # [BG +41 → room_bed]
            $ fade_fx("room_bed", new_music="t7", sprites=("k 2 sad", "s 3 sad",))
            # [lay5 +429 → s 3 sad]
            voice "ch5.4_s_038"
            s "S-sure, I'd love to skip rehearsal too, but…"
            # JA[9910]: そ、そりゃ俺もサボりたいけどさ……。
            # [lay6 +691 → k 2 angry]
            $ show_sprites(("k 2 angry", "s 3 sad"))
            voice "ch5.4_k_008"
            k "Hmph. I'm not slacking off, you know."
            # JA[2994]: む、別にあたしはサボってるわけじゃないわよ。
            $ update_sympathy(-10, char_key="kirche")
            $ tndl(30)
            # [lay5 +390 → s 1]
            $ show_sprites(("k 2 angry", "s 1"))
            voice "ch5.4_s_039"
            s "…Huh? What's that supposed to mean?{#ch5_4_v9911}"
            # JA[9911]: ……え？ / それってどういう？
            # [lay6 +687 → k 2]
            $ show_sprites(("k 2", "s 1"))
            voice "ch5.4_k_009"
            k "A-ah! N-no, it's fine! Don't worry about it!"
            # JA[2995]: あ！ / い、いいじゃない！ / 気にしないで！

    # ==== SCENE 1402 (переход после вариантов) ====
    # [if         if(isJump())] — не портируется
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [lay5 +427 → s 3 angry]
    $ show_sprites(("s 3 angry"))
    # [lay6 +689 → k 2 happy]
    $ show_sprites(("k 2 happy", "s 3 angry"))

    # [BG +41 → room_bed]
    $ fade_fx("room_bed", new_music="t7")
    # [lay6 +687 → k 2]
    $ show_sprites(("k 2", "s 3 angry"))
    voice "ch5.4_k_010"
    k "Don't worry, Darling. There's a good reason I haven't gone back. I'm just a little busy right now."
    # JA[2996]: ダーリン、安心して。 / 戻らないのにはちゃんと理由があるのよ。 / それで、今はちょっと忙しいだけ。
    # [lay5 +390 → s 1]
    $ show_sprites(("k 2", "s 1"))
    voice "ch5.4_s_040"
    s "…Huh? What's that supposed to mean?{#ch5_4_v9912}"
    # JA[9912]: ……えっ？ / それって、どういう？
    voice "ch5.4_k_011"
    k "All right, all right! We'll talk about it another time!"
    # JA[2997]: はいはい！ / この続きはまたこんどね！
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("k 2", "s 3 sad"))
    voice "ch5.4_s_041"
    s "W-wait! Kirche!"
    # JA[9913]: ちょ、ちょっと！ / キュルケ！
    # [lay6 +689 → k 2 happy]
    $ show_sprites(("k 2 happy", "s 3 sad"))
    voice "ch5.4_k_012"
    k "Bye for now, Darling!"
    # JA[2998]: じゃあね～～。 / ダーリン～～。
    # [lay6 hide]
    $ show_sprites(("s 3 sad"))
    # [lay5 x=64]
    voice "ch5.4_s_042"
    s "H-hey, wait!"
    # JA[9914]: お、おいっ！
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("s 1 sad"))
    voice "ch5.4_s_043"
    s "Oh, man… She really gave me the runaround."
    # JA[9915]: あ～あ、なんだか煙にまかれちゃったな。
    stop se1
    stop music fadeout 1.0
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    $ scene_fx("fade" if len(ch5_4_seen) >= 3 else "", "black", hide=True, window_hide=True)
    # [MOVE       move()] — не портируется
    return

label ch5_4_e:
    # ==== SCENE 1403 ====
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [BG +38 → town]
    $ fade_fx("town", new_music="t18")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay3 +863 → m 2]
    $ show_sprites(("m 2"))
    # [lay4 +555 → g 1]
    $ show_sprites(("m 2", "g 1"))
    th "There's Guiche and Monmon.{#ch5_4_th_021}"
    # JA: （ギーシュとモンモンがいる）
    # [lay4 hide]
    $ show_sprites(("m 2"))
    # [lay5 +425 → s 3 happy]
    $ show_sprites(("m 2", "s 3 happy"))
    voice "ch5.4_s_044"
    s "Hey, Monmon!"
    # JA[9916]: よう、モンモン。
    # [lay3 +865 → m 2 happy]
    $ show_sprites(("m 2 happy", "s 3 happy"))
    voice "ch5.4_m_001"
    m "Oh, Saito. Fancy meeting you here."
    # JA[3984]: あら、サイト。 / こんなところで奇遇ね。
    # [lay3 hide]
    $ show_sprites(("s 3 happy"))
    # [lay4 +570 → g 2 angry]
    $ show_sprites(("g 2 angry", "s 3 happy"))
    voice "ch5.4_g_001"
    g "Hey, what about me?!"
    # JA[1430]: おい、ぼくのことは無視かい！
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("g 2 angry", "s 1 sad"))
    voice "ch5.4_s_045"
    s "Oh, you're here too, Guiche…"
    # JA[9917]: ああ、ギーシュもいたのか……。
    voice "ch5.4_g_002"
    g "What's with the way you're treating me?! You're not even trying to hide it!"
    # JA[1431]: なんなんだい、そのあからさまな扱いの悪さは！

    # ---- 【選択肢】 ----
    menu:
        "You're imagining things.":
            # JA: 気のせいだって
            # ==== SCENE 1404 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("s 1 sad"))
            # [lay4 +570 → g 2 angry]
            $ show_sprites(("g 2 angry", "s 1 sad"))

            # [BG +38 → town]
            $ fade_fx("town", new_music="t18")
            # [lay5 +390 → s 1]
            $ show_sprites(("g 2 angry", "s 1"))
            voice "ch5.4_s_046"
            s "It's just your imagination."
            # JA[9918]: 気のせいだって。
            # [lay4 +559 → g 1 angry]
            $ show_sprites(("g 1 angry", "s 1"))
            voice "ch5.4_g_003"
            g "Is that really so?{#ch5_4_v1432}"
            # JA[1432]: 本当だろうな？
            # [lay4 +570 → g 2 angry]
            $ show_sprites(("g 2 angry", "s 1"))
            voice "ch5.4_g_004"
            g "Surely you're not after my Montmorency as well?"
            # JA[1433]: まさか、きみはぼくのモンモランシーまで / 狙ってるのではあるまいな？
            # [lay5 hide]
            $ show_sprites(("g 2 angry"))
            # [lay3 +871 → m 2 shy]
            $ show_sprites(("g 2 angry", "m 2 shy"))
            voice "ch5.4_m_002"
            m "Eh!{#ch5_4_v3985}"
            $ tndl(-30)
            # JA[3985]: えっ！
            # [lay4 +572 → g 2 sad]
            $ show_sprites(("g 2 sad", "m 2 shy"))
            voice "ch5.4_g_005"
            g "W-why are you blushing, Montmorency?"
            # JA[1434]: な、何を頬を赤らめてるんだい？ / モンモランシー？
            # [lay3 +869 → m 2 sad]
            $ show_sprites(("g 2 sad", "m 2 sad"))
            voice "ch5.4_m_003"
            m "I-I'm not…{#ch5_4_v3986}"
            # JA[3986]: そ、そんなことは……。
            # [lay4 hide]
            $ show_sprites(("m 2 sad"))
            # [lay5 +390 → s 1]
            $ show_sprites(("s 1", "m 2 sad"))
            voice "ch5.4_s_047"
            s "A-anyway, forget that!"
            # JA[9919]: そ、そんなことより！
        "Don't worry about it!":
            # JA: 気にするな
            # ==== SCENE 1405 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("s 1 sad"))
            # [lay4 +570 → g 2 angry]
            $ show_sprites(("g 2 angry", "s 1 sad"))

            # [BG +38 → town]
            $ fade_fx("town", new_music="t18")
            # [lay5 +390 → s 1]
            $ show_sprites(("g 2 angry", "s 1"))
            voice "ch5.4_s_048"
            s "…Don't worry about it!"
            # JA[9920]: ……気にするなって！
            # [lay4 +559 → g 1 angry]
            $ show_sprites(("g 1 angry", "s 1"))
            voice "ch5.4_g_006"
            g "You're supposed to deny it!"
            # JA[1435]: 否定しろよ！
            # [lay5 hide]
            $ show_sprites(("g 1 angry"))
            # [lay3 +869 → m 2 sad]
            $ show_sprites(("g 1 angry", "m 2 sad"))
            voice "ch5.4_m_004"
            m "I think he treats you about the way you deserve."
            # JA[3987]: なんだか妥当な扱いのような気もするけど。
            # [lay4 +561 → g 1 sad]
            $ show_sprites(("g 1 sad", "m 2 sad"))
            voice "ch5.4_g_007"
            g "Montmorency!"
            # JA[1436]: モンモランシー！
            # [lay4 hide]
            $ show_sprites(("m 2 sad"))
            # [lay5 +390 → s 1]
            $ show_sprites(("s 1", "m 2 sad"))
            voice "ch5.4_s_049"
            s "A-anyway, that's beside the point!"
            # JA[9921]: そ、そんなことよりも！
        "Isn't that how I always treat you?":
            # JA: いつものことだろ？
            # ==== SCENE 1406 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("s 1 sad"))
            # [lay4 +570 → g 2 angry]
            $ show_sprites(("g 2 angry", "s 1 sad"))

            # [BG +38 → town]
            $ fade_fx("town", new_music="t18", sprites=("g 2 angry", "s 1 sad",))
            # [lay5 +396 → s 1 sad]
            voice "ch5.4_s_050"
            s "Isn't that how I always treat you?"
            # JA[9922]: いつものことだろ？
            # [lay4 +559 → g 1 angry]
            $ show_sprites(("g 1 angry", "s 1 sad"))
            voice "ch5.4_g_008"
            g "Did you just say what I think you said?!"
            # JA[1437]: きみは今、なにかとんでもないことを / 言わなかったか？
            # [lay5 +425 → s 3 happy]
            $ show_sprites(("g 1 angry", "s 3 happy"))
            voice "ch5.4_s_051"
            s "A-ah, no. I didn't say anything."
            # JA[9923]: あ、いや。 / なにも言ってないぞ。
            # [lay4 +568 → g 2 happy]
            $ show_sprites(("g 2 happy", "s 3 happy"))
            voice "ch5.4_g_009"
            g "Oh, I must've misheard you. Ha ha ha! What a relief."
            # JA[1438]: そうか。聞き違いか。 / ははは、良かった。
            # [lay5 hide]
            $ show_sprites(("g 2 happy"))
            # [lay3 +869 → m 2 sad]
            $ show_sprites(("g 2 happy", "m 2 sad"))
            voice "ch5.4_m_005"
            m "Anyway, didn't you have something to ask us?"
            # JA[3988]: そんなことよりも。 / なにか用事があったのではなくて？
            # [lay4 hide]
            $ show_sprites(("m 2 sad"))
            # [lay5 +390 → s 1]
            $ show_sprites(("s 1", "m 2 sad"))
            voice "ch5.4_s_052"
            s "Yeah."
            # JA[9924]: ああ。

    # ==== SCENE 1407 (переход после вариантов) ====
    # [if         if(isJump())] — не портируется
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [lay3 +869 → m 2 sad]
    $ show_sprites(("m 2 sad"))
    # [lay5 +390 → s 1]
    $ show_sprites(("s 1", "m 2 sad"))

    # [BG +38 → town]
    $ fade_fx("town", new_music="t18", sprites=("s 1", "m 2 sad"))
    voice "ch5.4_s_053"
    s "So, aren't you two coming back to rehearsal?"
    # JA[9925]: なあ、舞台の練習に戻らないのか？
    # [lay3 +863 → m 2]
    $ show_sprites(("s 1", "m 2"))
    voice "ch5.4_m_006"
    m "I thought that was it. Sorry, but we can't go back just yet."
    # JA[3989]: やっぱり、その話ね。 / ごめんなさい。 / もうしばらくはダメよ。
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("s 1 sad", "m 2"))
    voice "ch5.4_s_054"
    s "Well, I imagine being a noble makes a lot of things difficult…"
    # JA[9926]: まぁ、貴族だからいろいろ大変だと / 思うんだけどさ……。
    # [lay3 hide]
    $ show_sprites(("s 1 sad"))
    # [lay4 +566 → g 2]
    $ show_sprites(("s 1 sad", "g 2"))
    voice "ch5.4_g_010"
    g "Oh, no! That's not a problem anymore."
    # JA[1439]: あ、いや！ / それは別にもういいんだ。
    # [lay5 +394 → s 1 angry]
    $ show_sprites(("s 1 angry", "g 2"))
    voice "ch5.4_s_055"
    s "Th-then why…?!"
    # JA[9927]: じ、じゃあ。 / なんで……！
    # [lay4 +572 → g 2 sad]
    $ show_sprites(("s 1 angry", "g 2 sad"))
    voice "ch5.4_g_011"
    g "Well, um, you see… K-Kirche…"
    # JA[1440]: いやその、なんだ。 / キュ、キュルケが……。
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("s 1 sad", "g 2 sad"))
    voice "ch5.4_s_056"
    s "Huh? Kirche?"
    # JA[9928]: へ？ / キュルケが？
    # [lay5 hide]
    $ show_sprites(("g 2 sad"))
    # [lay3 +867 → m 2 angry]
    $ show_sprites(("m 2 angry", "g 2 sad"))
    voice "ch5.4_m_007"
    m "Idiot!"
    # JA[3990]: バカっ！
    stop music fadeout 1.0
    play sound sfx_0062
    # PS2 1407: keep the stage and both visible layers.
    $ shake_fx(duration=0.8, strength=14)
    $ ps2_wait_se0()
    play music t29 fadein 1.0
    # [lay5 hide]
    voice "ch5.4_g_012"
    g "Gah!"
    # JA[1441]: ぐはっ！
    voice "ch5.4_m_008"
    m "Honestly! Can't you keep your mouth shut?!"
    # JA[3991]: ホントにもう！ / 口が軽いんだから！
    # [lay4 hide]
    $ show_sprites(("m 2 angry"))
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("m 2 angry", "s 1 sad"))
    voice "ch5.4_s_057"
    s "M-Montmorency?!"
    # JA[9929]: モ、モンモランシー！？
    # [lay3 +865 → m 2 happy]
    $ show_sprites(("m 2 happy", "s 1 sad"))
    voice "ch5.4_m_009"
    m "We'll be back at the theater as soon as we can, so please don't worry."
    # JA[3992]: こちらの都合がつき次第、劇場には戻りますから、 / 安心してください。
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("m 2 happy", "s 3 sad"))
    voice "ch5.4_s_058"
    s "Y-yes…{#ch5_4_v9930}"
    # JA[9930]: は、はあ……。
    th "…W-what on earth is going on?{#ch5_4_th_022}"
    # JA: （……な、何がどうなってるんだか？）
    # [lay3 +863 → m 2]
    $ show_sprites(("m 2", "s 3 sad"))
    voice "ch5.4_m_010"
    m "Well, we're in a hurry, so… S-see you!"
    # JA[3993]: それでは、わたし達は急ぎますので。 / で、では～～。
    # [lay3 hide]
    $ show_sprites(("s 3 sad"))
    # [lay4 +572 → g 2 sad]
    $ show_sprites(("g 2 sad", "s 3 sad"))
    voice "ch5.4_g_013"
    g "D-don't pull me, Montmorency!"
    # JA[1442]: ひ、ひっぱらないで。 / モンモランシー～～～。
    # [lay4 hide]
    $ show_sprites(("s 3 sad"))
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("s 1 sad"))
    voice "ch5.4_s_059"
    s "Ahh! They got away."
    # JA[9931]: ああっ！ / 逃げられた。
    stop se1
    stop music fadeout 1.0
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    $ scene_fx("fade" if len(ch5_4_seen) >= 3 else "", "black", hide=True, window_hide=True)
    # [MOVE       move()] — не портируется
    return
