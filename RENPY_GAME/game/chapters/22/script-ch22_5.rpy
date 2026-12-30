# Глава 22, часть 5 (extra 1209–1213): чай с Сиэстой на кухне.
# Источник: ps2_source/chapters/chapter_23_料理の鉄人.txt (extra SCENE 1209-1213).

label ch22_5:
    $ show_sprites(None)

label ch22_5_scene_1209:
    # PS2 date(): replace this date only when an eligible slot exists.
    if zero_tundele < 40:
        $ tndl_shown = tndl_call_extra(True, zero_tun_event)
    elif zero_tundele >= 211:
        $ tndl_shown = tndl_call_extra(False, zero_dele_event)
    else:
        $ tndl_shown = False
    if tndl_shown:
        $ fade_fx("black")
        stop music fadeout 1.0
        jump ch23

    # [BG       stage    image=+28, level=200]
    $ fade_fx("yard_night", new_music="t12")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+13]

    # [SPRITE   lay19    image=+940, level=160, dir=1A]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # デルフリンガー：相棒、ずいぶん寂しい表情してるじゃねーか。  [voice 1218]
    $ show_sprites(("d 1", "s 1 sad"))
    voice "ch22_d_001"
    d "You look like you're missing someone already, partner.{#ch22_d_001}"

    # サイト：あ、分かる？  [voice 8965]
    voice "ch22_s_171"
    s "Ah, you can tell?{#ch22_s_171}"

    # デルフリンガー：相棒って、すぐ顔に出るからなぁ。  [voice 1219]
    voice "ch22_d_002"
    d "It's written all over your face, partner. Always is.{#ch22_d_002}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：ちょっと寂しいよなぁって思って。
    $ show_sprites(("d 1", "s 3 sad"))
    voice "ch22_s_172"
    s "I guess I am a little lonely. Starting tomorrow, Siesta won't be there to greet me with a smile when I get back to my room…{#ch22_s_172}"

    # [SPRITE   lay19    hide]
    # [SPRITE   lay2     image=+491, level=160, dir=1A]
    # シエスタ：誰の笑顔ですか？  [voice 14330]
    $ show_sprites(("si 1 happy", "s 3 sad"))
    voice "ch22_si_088"
    si "Whose smile?{#ch22_si_088}"

    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：どわあああ！  [voice 8967]
    $ show_sprites(("si 1 happy", "s 1 angry"))
    voice "ch22_s_173"
    s "Whoaah!{#ch22_s_173}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：こんばんは、サイトさん。
    $ show_sprites(("si 1", "s 1 angry"))
    voice "ch22_si_089"
    si "Good evening, Saito-san. What's wrong? Out so late…{#ch22_si_089}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：い、いやちょっと風に当たってみよう
    $ show_sprites(("si 1", "s 1"))
    voice "ch22_s_174"
    s "N-No, I just thought I'd get some air. And you, Siesta?{#ch22_s_174}"

    # [SPRITE   lay2     image=+524, level=160, dir=2A]
    # シエスタ：今、マルトーさんの所にごあいさつに行って
    $ show_sprites(("si 4 happy", "s 1"))
    voice "ch22_si_090"
    si "I just stopped by to see Marto-san. I get to start work in the dining hall tomorrow!{#ch22_si_090}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：これも、全部サイトさんのおかげです。  [voice 14333]
    $ show_sprites(("si 1", "s 1"))
    voice "ch22_si_091"
    si "And it's all thanks to you, Saito-san.{#ch22_si_091}"

    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：いや、俺のおかげって言われると、
    $ show_sprites(("si 1", "s 3"))
    voice "ch22_s_175"
    s "You're making me blush… I'm glad it all worked out, though.{#ch22_s_175}"

    # [SPRITE   lay2     image=+491, level=160, dir=1A]
    # シエスタ：はいっ。
    $ show_sprites(("si 1 happy", "s 3"))
    voice "ch22_si_092"
    si "Yes. From tomorrow I'll always be in the dining hall, so please come see me.{#ch22_si_092}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：うん、分かった。
    $ show_sprites(("si 1 happy", "s 1"))
    voice "ch22_s_176"
    s "Yeah, I got it. At noon, I'll definitely come to see you.{#ch22_s_176}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：はい、お待ちしていますね。  [voice 14335]
    $ show_sprites(("si 1", "s 1"))
    voice "ch22_si_093"
    si "Yes, I'll be waiting.{#ch22_si_093}"

    # サイト：ところで、シエスタはもう帰るのかい？  [voice 8971]
    voice "ch22_s_177"
    s "By the way, Siesta, are you heading home already?{#ch22_s_177}"

    # シエスタ：いえ、明日の準備もありますし、
    voice "ch22_si_094"
    si "No. I have to prepare for tomorrow, so I'm going to clean the kitchen.{#ch22_si_094}"

    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：うん？  [voice 8972]
    $ show_sprites(("si 1", "s 3"))
    voice "ch22_s_178"
    s "Hmm?{#ch22_s_178}"

    # [SPRITE   lay2     image=+522, level=160, dir=2A]
    # シエスタ：あの、よろしければ厨房でお茶でもどうですか？  [voice 14337]
    $ show_sprites(("si 4", "s 3"))
    voice "ch22_si_095"
    si "Um… Would you like to join me for tea in the kitchen?{#ch22_si_095}"

    # サイト：（ど、どうしよう？）
    th "W-What should I do?{#ch22_s_179}"

    menu:
        "Yeah, I'll go{#ch22_5_c_1209_1}":
            jump ch22_5_scene_1210
        "No, I won't{#ch22_5_c_1209_2}":
            jump ch22_5_scene_1211
        "Hmm, not sure{#ch22_5_c_1209_3}":
            jump ch22_5_scene_1212

label ch22_5_scene_1210:

    # [SPRITE   lay2     image=+522, level=160, dir=2A]
    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # [BGM      bgm      play=+13]

    # [BG       stage    image=+28, level=200]
    $ fade_fx("yard_night", new_music="t12")
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：うん、行くよ。  [voice 8973]
    $ show_sprites(("si 4", "s 1"))
    voice "ch22_s_180"
    s "Yeah, I'll go.{#ch22_s_180}"

    # [SPRITE   lay2     image=+491, level=160, dir=1A]
    # シエスタ：そうですか！
    $ show_sprites(("si 1 happy", "s 1"))
    voice "ch22_si_096"
    si "Really? Thank you!"

    # → next scene 1213
    jump ch22_5_scene_1213

label ch22_5_scene_1211:

    # [SPRITE   lay2     image=+522, level=160, dir=2A]
    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # [BGM      bgm      play=+13]

    # [BG       stage    image=+28, level=200]
    $ fade_fx("yard_night", new_music="t12")
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：いや、行かない。  [voice 8974]
    $ show_sprites(("si 4", "s 3 sad"))
    voice "ch22_s_181"
    s "No, I won't.{#ch22_s_181}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：サイトさん、お忙しいんですか？  [voice 14339]
    $ show_sprites(("si 1", "s 3 sad"))
    voice "ch22_si_097"
    si "Are you busy, Saito-san?"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：いや、そんなことはないけど……。  [voice 8975]
    $ show_sprites(("si 1", "s 1 sad"))
    voice "ch22_s_182"
    s "No, that's not it, but…"

    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # シエスタ：でしたら！  [voice 14340]
    $ show_sprites(("si 1 sad", "s 1 sad"))
    voice "ch22_si_098"
    si "Then!"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：わ、分かったよ。
    $ show_sprites(("si 1 sad", "s 3 sad"))
    voice "ch22_s_183"
    s "A-All right, all right. Don't look so sad. I'll come."

    # [SPRITE   lay2     image=+491, level=160, dir=1A]
    # シエスタ：そうですか！
    $ show_sprites(("si 1 happy", "s 3 sad"))
    voice "ch22_si_099"
    si "Really? Thank you!"

    # → next scene 1213
    jump ch22_5_scene_1213

label ch22_5_scene_1212:

    # [SPRITE   lay2     image=+522, level=160, dir=2A]
    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # [BGM      bgm      play=+13]

    # [BG       stage    image=+28, level=200]
    $ fade_fx("yard_night", new_music="t12")
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：うーん、どうしようかなぁ？  [voice 8977]
    $ show_sprites(("si 4", "s 3 sad"))
    voice "ch22_s_184"
    s "Umm, what should I do…?{#ch22_s_184}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：サイトさん、お忙しいんですか？  [voice 14342]
    $ show_sprites(("si 1", "s 3 sad"))
    voice "ch22_si_100"
    si "Are you busy, Saito-san?"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：いや、そんなことはないけど……。  [voice 8978]
    $ show_sprites(("si 1", "s 1 sad"))
    voice "ch22_s_185"
    s "No, that's not it, but…"

    # [SPRITE   lay2     image=+495, level=160, dir=1A]
    # シエスタ：でしたら！  [voice 14343]
    $ show_sprites(("si 1 sad", "s 1 sad"))
    voice "ch22_si_101"
    si "Then!"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：わ、分かったよ。
    $ show_sprites(("si 1 sad", "s 3 sad"))
    voice "ch22_s_186"
    s "A-All right, all right. Don't look so sad. I'll come."

    # [SPRITE   lay2     image=+491, level=160, dir=1A]
    # シエスタ：そうですか！
    $ show_sprites(("si 1 happy", "s 3 sad"))
    voice "ch22_si_102"
    si "Really? Thank you!"

    # → next scene 1213
    jump ch22_5_scene_1213

label ch22_5_scene_1213:

    # [SPRITE   lay2     image=+491, level=160, dir=1A]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # [BGM      bgm      play=+13]

    # [BG       stage    image=+28, level=200]
    $ fade_fx("yard_night", new_music="t12")
    # [SPRITE   lay2     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # null：………。
    th "… … …"

    # [BG       stage    image=+34, level=200]
    $ fade_fx("kitchen_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay2     image=+491, level=160, dir=1A]
    # シエスタ：はい、どうぞ。
    $ show_sprites(("si 1 happy",))
    voice "ch22_si_103"
    si "Yes, here you are. It's hot, so please drink carefully, okay?{#ch22_si_103}"

    # [SPRITE   lay2     x=-96, y=0]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：ありがとう。
    $ show_sprites(("si 1 happy", "s 1"))
    voice "ch22_s_187"
    s "Thanks. Huh? Aren't you drinking, Siesta?{#ch22_s_187}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：わたしは、掃除が残っていますから……。  [voice 14346]
    $ show_sprites(("si 1", "s 1"))
    voice "ch22_si_104"
    si "I still have cleaning left to do…{#ch22_si_104}"

    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：それなら俺も手伝うよ。
    $ show_sprites(("si 1", "s 3"))
    voice "ch22_s_188"
    s "Then I'll help you. Won't that be faster?{#ch22_s_188}"

    # [SPRITE   lay2     image=+491, level=160, dir=1A]
    # シエスタ：いえ、サイトさんはゆっくりしててください。
    $ show_sprites(("si 1 happy", "s 3"))
    voice "ch22_si_105"
    si "No, Saito-san, please relax. All that's left is wiping down the shelf in the back.{#ch22_si_105}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：でも、そうなると俺もゆっくりできないし、
    $ show_sprites(("si 1 happy", "s 3 sad"))
    voice "ch22_s_189"
    s "But if you do that, I can't relax either. Please, Siesta, have some tea with me, won't you?{#ch22_s_189}"

    # [SPRITE   lay2     image=+522, level=160, dir=2A]
    # シエスタ：……うーん。
    $ show_sprites(("si 4", "s 3 sad"))
    voice "ch22_si_106"
    si "…Well, if you insist, Saito-san, I think I'll take you up on that.{#ch22_si_106}"

    # [SPRITE   lay2     image=+489, level=160, dir=1A]
    # シエスタ：あ、もちろん。
    $ show_sprites(("si 1", "s 3 sad"))
    voice "ch22_si_107"
    si "Ah, of course. I'll clean properly once I'm done.{#ch22_si_107}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+221, level=80]
    $ dissolve_fx("si_watch", type="cg", hide=True)
    # [TRANS trans("crossfade", 1000)]
    # サイト：シエスタって、なんかすごく家庭的だよね？  [voice 8983]

    voice "ch22_s_190"
    s "You're really good at running a household, aren't you, Siesta?{#ch22_s_190}"

    # シエスタ：そうでしょうか？  [voice 14350]
    voice "ch22_si_108"
    si "Is that so?{#ch22_si_108}"

    # サイト：だって、炊事、洗濯、掃除だろ？
    voice "ch22_s_191"
    s "Well, you cook, do the laundry, clean… And you wait on the nobles, too.{#ch22_s_191}"

    # シエスタ：それぐらいのことでしたら、わたしと同い年の
    voice "ch22_si_109"
    si "I think anyone my age could do that much, couldn't they?{#ch22_si_109}"

    # シエスタ：小さい頃から、近所同士で年下の子供達の
    voice "ch22_si_110"
    si "I grew up looking after younger kids in the neighborhood, you see.{#ch22_si_110}"

    # シエスタ：父親が出稼ぎで家にいないと、
    voice "ch22_si_111"
    si "When Father was away earning a living, Mother and my grandparents tended the family fields.{#ch22_si_111}"

    # シエスタ：糸をつむいで服の生地を織ったり
    voice "ch22_si_112"
    si "She'd spin yarn and weave cloth for our clothes, too.{#ch22_si_112}"

    # シエスタ：それに、わたしってお節介を焼くのが
    voice "ch22_si_113"
    si "Besides, maybe I just like fussing over people.{#ch22_si_113}"

    # サイト：ふーん。  [voice 8985]
    voice "ch22_s_192"
    s "Huh.{#ch22_s_192}"

    # サイト：俺の世界だと、そこまで働いている人なんて
    voice "ch22_s_193"
    s "In my world, nobody worked that hard… I'm impressed, really.{#ch22_s_193}"

    # シエスタ：サイトさん、ありがとうございます。
    voice "ch22_si_114"
    si "Thank you, Saito-san. But I…{#ch22_si_114}"

    # サイト：ん？  [voice 8987]
    voice "ch22_s_194"
    s "Hmm?{#ch22_s_194}"

    # [EVENT_CG event    image=+222, level=80]
    $ dissolve_fx("si_watch_2", type="cg")
    # シエスタ：わたし、いつかサイトさんのことだけを
    voice "ch22_si_115"
    si "Someday, Saito-san, I'd like you to be the only one I fuss over.{#ch22_si_115}"

    # サイト：ええ？
    voice "ch22_s_195"
    s "Eh? T-That is…{#ch22_s_195}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+34, level=200]
    $ fade_fx("kitchen_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay2     image=+524, level=160, dir=2A]
    # シエスタ：えへへっ！
    $ show_sprites(("si 4 happy",))
    voice "ch22_si_116"
    si "Heh heh! Well then, I'll start cleaning the kitchen. Saito-san, please relax.{#ch22_si_116}"

    # [SPRITE   lay2     hide]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：あ、ああ……。  [voice 8989]
    $ show_sprites(("s 1",))
    voice "ch22_s_196"
    s "A… Okay…{#ch22_s_196}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay19    image=+946, level=160, dir=1A]
    # デルフリンガー：まったく、相棒は大変だね。  [voice 1220]
    $ show_sprites(("d 1 sad", "s 1"))
    voice "ch22_d_003"
    d "Honestly, you have it rough, partner.{#ch22_d_003}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：いや、まったく……。  [voice 8990]
    $ show_sprites(("d 1 sad", "s 3 sad"))
    voice "ch22_s_197"
    s "Yeah, truly…{#ch22_s_197}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay19    hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [COFFEE]
    pause 1.0
    # → next scene 849
    jump ch23

    # ==== КОНЕЦ ГЛАВЫ 22 ====
    jump ch23
    return

