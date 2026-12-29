# Глава 7, часть 3 (сцены 400-404, 1169-1173): «失望のお姫さま» — финал главы.
# Возвращение отряда в гостиницу; слёзы Сиесты (развилка «успокоить Сайто»);
#    совет с Анриеттой (Реконкиста, обязанности королевы); гейт даты:
#    дата с Анриеттой (1169-1173, ночная тема о принцессе с Уэзерби)
#    или постдата → сцена 405 (глава 8).
# Источник: ps2_source/chapters/chapter_08_失望のお姫さま.txt (src L1094-1490).
# Точные аргументы: ps2_source/events_full/chapter_08_失望のお姫さま.txt (L1010-1379).
#
# Вход — jump ch7_3 из script-ch7_2.rpy (конец сцены 399); выход — jump ch8
#   (постдата +405 = глава 8, script-ch8_1.rpy:28; переход в гейте даты :448
#   и в финале сцены 1173 :729 → next(405)).
#
# Голоса: ch7.3_<spk>_<NNN> — нумерация с 001 по говорящему в порядке источника
#   (сцены 400 → 401 → 402 → 403 → 404 → 1169 → 1170 → 1171 → 1172 → 1173;
#   ветки в порядке пунктов меню):
#   s ×36 (13546-13559, 9167-9188), l ×13 (7394-7406), si ×8 (15159-15166),
#   g ×2 (1560, 1561), m ×3 (4169-4171), h ×28 (845-851, 412-432), k ×4
#   (3854-3857), t ×1 (15810) — всего 95. Мысль Сайто без голоса (сцена 404,
#   тег ch7.3_th_404a). Реплик без голоса в этом диапазоне нет. Пункты меню — 6
#   (ch7.3_c401..c403 из сцены 400, ch7.3_c1170..c1172 из сцены 1169).
#
# Не портируются: SE (+57,+62,+82,+55,+56, se1 stop — система не реализована),
#   MSGON/MSGOFF, BACK, WAIT (waitTime/waitAction), RESET/TRANS (переход через
#   fade_fx), point x=/y= позиции (в т.ч. offstage y=416 сцены 404),
#   [COFFEE] → $ pause(1.0), MOVIE (нет).
#
# BGM: +25 → t24, +26 → t25, +16 → t15 (все в game/definitions.rpy).
# Фоны: 52/43 — имена пусты в image_id_map.csv (theatre_entrance_night/room_bed_night);
#   40 = town_night, 60 = town_square_night, 90 = sky_night.
# Спрайты (references/sprite_id_map.csv): 405=s 2 angry, 407=s 2 sad,
#   403=s 2 happy, 401=s 2, 440=s 4 sad, 429=s 3 sad, 390=s 1, 396=s 1 sad,
#   394=s 1 angry; 306=l 1 angry, 302=l 1, 310=l 1 shy, 339=l 3 angry,
#   308=l 1 sad; 561=g 1 sad, 572=g 2 sad PROV; 891=m 4 sad, 858=m 1 sad;
#   779=h 3 angry PROV, 775=h 3 PROV, 781=h 3 sad PROV, 786=h 2 PROV,
#   792=h 2 sad PROV; 528=si 4 sad, 495=si 1 sad, 493=si 1 angry;
#   682=k 1 sad, 676=k 1, 709=k 4; 588=t 1 (LAYER lay0).
#   790 (сцена 1171) в справочнике нет — файла в медиа нет, не показывается
#   (прецедент 1017/1111 в script-ch7_2.rpy).
# Меню 【選択肢】: две развилки по три варианта (400 → 401/402/403 → 404;
#   1169 → 1170/1171/1172 → 1173) — варианты сливаются в общие сцены
#   (fall-through после меню, прецедент script-ch7_2.rpy).
# Гейт даты (конец сцены 404) реплицирует script-ch6_3.rpy; dére-слот 0 —
#   call sp_l1 (K=12), постдата +405 — jump ch8.

label ch7_3:

    # ==== SCENE 400 ====
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [BG +52 → theatre_entrance_night]
    $ fade_fx("theatre_entrance_night", new_music="t24")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [BGM play=+25 → t24]

    # [lay5 +405 → s 2 angry]
    $ show_sprites(("s 2 angry",))
    voice "ch7.3_s_001"
    s "Is everyone all right?!{#ch7.3_s_001}"
    # JA[13546]: みんな、無事か！
    # [lay5 y=0,x=224]
    # [lay1 +306 → l 1 angry]
    $ show_sprites(("l 1 angry", "s 2 angry"))
    voice "ch7.3_l_001"
    l "Hardly!{#ch7.3_l_001}"
    # JA[7394]: 無事じゃないわよ！
    # [lay5 hide]
    # [lay1 hide]
    $ show_sprites(None)
    # [lay4 +561 → g 1 sad]
    $ show_sprites(("g 1 sad",))
    voice "ch7.3_g_001"
    g "Ha… ha… ha… For a man of my talents, that lot was mere… child's play.{#ch7.3_g_001}"
    # JA[1560]: は、は、は……。 / あんな連中、ぼくにかかれば赤子も同然……さ。
    # [lay4 y=0,x=224]
    # [lay3 +891 → m 4 sad]
    $ show_sprites(("m 4 sad", "g 1 sad"))
    voice "ch7.3_m_001"
    m "You'd sound a lot more convincing if your knees weren't knocking.{#ch7.3_m_001}"
    # JA[4169]: もう、膝がくがくさせながら言っても / 説得力ないわよ。
    # [lay3 +858 → m 1 sad]
    $ show_sprites(("m 1 sad", "g 1 sad"))
    voice "ch7.3_m_002"
    m "I know you did your best. You don't have to put on a brave face.{#ch7.3_m_002}"
    # JA[4170]: 頑張ったのは知ってるから、 / 無理に見栄はらないで。
    # [lay4 hide]
    # [lay3 hide]
    $ show_sprites(None)
    # [lay8 +779 → h 3 angry — PROVISIONAL]
    $ show_sprites(("h 2 angry",))
    voice "ch7.3_h_001"
    h "Now I'm worried about Siesta back at the inn. Let's hurry back.{#ch7.3_h_001}"
    # JA[845]: こうなると、宿のシエスタさんが心配です。 / 早く戻りましょう。
    # [lay8 y=0,x=-96]
    # [lay5 +405 → s 2 angry]
    $ show_sprites(("h 2 angry", "s 2 angry"))
    voice "ch7.3_s_002"
    s "That's right, Siesta! She stayed behind at the inn with Haruna!{#ch7.3_s_002}"
    # JA[13547]: そうだ、シエスタ！ / 春奈と一緒に宿屋に残っていたはずだ！
    # [lay8 hide]
    # [lay1 +339 → l 3 angry]
    $ show_sprites(("l 3 angry", "s 2 angry"))
    voice "ch7.3_l_002"
    l "You don't think they did something to her…?!{#ch7.3_l_002}"
    # JA[7395]: じゃ、もしかしてあいつらに……！？
    voice "ch7.3_s_003"
    s "Let's hurry back!{#ch7.3_s_003}"
    # JA[13548]: 急いで戻ろう！
    # [lay1 +302 → l 1]
    $ show_sprites(("l 1", "s 2 angry"))
    voice "ch7.3_l_003"
    l "Yes!{#ch7.3_l_003}"
    # JA[7396]: ええ！
    # [BGM stop] — стоп музыки
    stop music fadeout 1.0
    # [MSGOFF     msgoff()] — не портируется
    # [lay1 hide]
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    # [BG +60 → town_square_night]
    $ fade_fx("town_square_night")
    pause(0.5)
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [BG +40 → town_night]
    $ fade_fx("town_night")
    pause(0.5)
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [BG +43 → room_bed_night]
    $ fade_fx("room_bed_night", new_music="t25")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [BGM play=+26 → t25]

    play sound sfx_0057
    # [lay5 +405 → s 2 angry]
    $ show_sprites(("s 2 angry",))
    voice "ch7.3_s_004"
    s "Siesta! Are you all right, Siesta?!{#ch7.3_s_004}"
    # JA[13549]: シエスタ！ / 無事か、シエスタ！
    # [lay5 y=0,x=224]
    # [lay2 +528 → si 4 sad]
    $ show_sprites(("si 4 sad", "s 2 angry"))
    voice "ch7.3_si_001"
    si "Ah…{#ch7.3_si_001}"
    # JA[15159]: あ……。
    # [lay2 +495 → si 1 sad]
    $ show_sprites(("si 1 sad", "s 2 angry"))
    voice "ch7.3_si_002"
    si "Saito-san! Everyone! Wah… Waaaaah!{#ch7.3_si_002}"
    # JA[15160]: サイトさん、皆さん！ / ふえ……ふえええええん！
    # [lay5 +440 → s 4 sad]
    $ show_sprites(("si 1 sad", "s 4 sad"))
    voice "ch7.3_s_005"
    s "Whoa — Siesta?{#ch7.3_s_005}"
    # JA[13550]: おっと、シエスタ？
    voice "ch7.3_si_003"
    si "Haruna-san suddenly got this terrifying look on her face and went off somewhere… *sniff* And then I heard explosions outside…{#ch7.3_si_003}"
    # JA[15161]: いきなりハルナさんが怖い顔になって、 / どこかに行ってしまって……ひっく。 / そしたら、外から爆発が聞こえるし……。
    voice "ch7.3_si_004"
    si "And nobody came back, and I… I…!{#ch7.3_si_004}"
    # JA[15162]: 誰も帰って来ないし、わたし、わたしぃ……！
    # [lay5 +407 → s 2 sad]
    $ show_sprites(("si 1 sad", "s 2 sad"))
    voice "ch7.3_s_006"
    s "Siesta…{#ch7.3_s_006}"
    # JA[13551]: シエスタ……。

    # ---- 【選択肢】 ----
    menu:
        "We're back. Everything's going to be all right.{#ch7.3_c401}":
            # JA: 俺達が帰ってきたからもう大丈夫だ
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay2 +495 → si 1 sad]
            # [lay5 +407 → s 2 sad]
            $ show_sprites(("si 1 sad", "s 2 sad"))
            # [BGM play=+26 → t25] — музыка раньше фона

            # [BG +43 → room_bed_night]
            $ fade_fx("room_bed_night", new_music="t25")
            # [lay5 +403 → s 2 happy]
            $ show_sprites(("si 1 sad", "s 2 happy"))
            voice "ch7.3_s_007"
            s "We've all come back, so everything's fine now.{#ch7.3_s_007}"
            # JA[13552]: 俺達が帰ってきたから、もう大丈夫だよ。
            voice "ch7.3_si_005"
            si "Saito-saaan…!{#ch7.3_si_005}"
            # JA[15163]: サイトさあん……！
            # [lay2 hide]
            # [lay1 +310 → l 1 shy]
            $ show_sprites(("l 1 shy", "s 2 happy"))
            voice "ch7.3_l_004"
            l "Mmgh — ugh…!{#ch7.3_l_004}"
            # JA[7397]: うー、うー！
            # [lay5 hide]
            # [lay6 +682 → k 1 sad]
            $ show_sprites(("l 1 shy", "k 1 sad"))
            voice "ch7.3_k_001"
            k "Calm down, Louise. You know how scared Siesta must've been all alone.{#ch7.3_k_001}"
            # JA[3854]: 落ち着きなさい、ルイズ。 / シエスタがどれだけ心細かったか、 / 分かるでしょ。
            # [lay1 +339 → l 3 angry]
            $ show_sprites(("l 3 angry", "k 1 sad"))
            voice "ch7.3_l_005"
            l "I know! Even I'm not that insensitive! It's just that stupid grin on that idiot's face that drives me crazy!{#ch7.3_l_005}"
            # JA[7398]: 分かってるわよ。 / いくらわたしでも、そこまで野暮じゃないわ。 / あの馬鹿の情けないでれでれ顔が腹立つだけよ！
            # [lay6 hide]
            # [LAYER     lay0     image=+588, level=160, dir=1A] → t 1
            $ show_sprites(("l 3 angry", "t 1"))
            voice "ch7.3_t_001"
            t "Jealous.{#ch7.3_t_001}"
            # JA[15810]: 嫉妬。
            # [lay1 +306 → l 1 angry]
            $ show_sprites(("l 1 angry", "t 1"))
            voice "ch7.3_l_006"
            l "I am not!{#ch7.3_l_006}"
            # JA[7399]: そんなんじゃないわ！
            # [移動] → next(404)

        "Don't worry about Haruna.{#ch7.3_c402}":
            # JA: 春奈のことは、気にするな
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay2 +495 → si 1 sad]
            # [lay5 +407 → s 2 sad]
            $ show_sprites(("si 1 sad", "s 2 sad"))
            # [BGM play=+26 → t25] — музыка раньше фона

            # [BG +43 → room_bed_night]
            $ fade_fx("room_bed_night", new_music="t25")
            # [lay5 +401 → s 2]
            $ show_sprites(("si 1 sad", "s 2"))
            voice "ch7.3_s_008"
            s "Don't worry about Haruna.{#ch7.3_s_008}"
            # JA[13553]: 春奈のことは、気にするな。
            # [lay2 +493 → si 1 angry]
            $ show_sprites(("si 1 angry", "s 2"))
            voice "ch7.3_si_006"
            si "But… but…!{#ch7.3_si_006}"
            # JA[15164]: だって、だって……！
            voice "ch7.3_s_009"
            s "The truth is, those people were using magic to control Haruna. We've got to save her.{#ch7.3_s_009}"
            # JA[13554]: 実は、春奈は、悪いやつらに魔法で / 操られてたんだ。 / だから、俺達で助けないと。
            # [lay5 +403 → s 2 happy]
            $ show_sprites(("si 1 angry", "s 2 happy"))
            voice "ch7.3_s_010"
            s "I'm sorry we put you through something that frightening, Siesta.{#ch7.3_s_010}"
            # JA[13555]: シエスタには、怖い思いをさせてしまって / ごめんな。
            # [lay2 +495 → si 1 sad]
            $ show_sprites(("si 1 sad", "s 2 happy"))
            voice "ch7.3_si_007"
            si "No, it's not your fault, Saito-san. I was just so scared…{#ch7.3_si_007}"
            # JA[15165]: いいえ、サイトさんが悪いわけじゃないんです。 / ただ、わたしびっくりしてしまって……。
            # [lay2 hide]
            # [lay1 +302 → l 1]
            $ show_sprites(("l 1", "s 2 happy"))
            voice "ch7.3_l_007"
            l "Stopping them is one thing, but how exactly are we going to save Haruna?{#ch7.3_l_007}"
            # JA[7400]: でも、やつらを止めるのはともかく、 / 具体的にどうやったらハルナを / 助けられるのかしら。
            # [TNDL      tndl(50)]
            $ tndl(50)
            # [lay5 hide]
            # [lay8 +781 → h 3 sad — PROVISIONAL]
            $ show_sprites(("l 1", "h 2 sad"))
            voice "ch7.3_h_002"
            h "…{#dots}"
            # JA[846]: ……。
            # [移動] → next(404)

        "Come here. You can cry on my shoulder.{#ch7.3_c403}":
            # JA: 今は俺の胸でお泣き
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay2 +495 → si 1 sad]
            # [lay5 +407 → s 2 sad]
            $ show_sprites(("si 1 sad", "s 2 sad"))
            # [BGM play=+26 → t25] — музыка раньше фона

            # [BG +43 → room_bed_night]
            $ fade_fx("room_bed_night", new_music="t25")
            # [lay5 +409 → s 2 shy]
            $ show_sprites(("si 1 sad", "s 2 shy"))
            voice "ch7.3_s_011"
            s "Go on, cry on my shoulder.{#ch7.3_s_011}"
            # JA[13556]: 今は俺の胸でお泣き。
            voice "ch7.3_si_008"
            si "Saito-saaan…!{#ch7.3_si_008}"
            # JA[15166]: サイトさあん……っ！
            # [lay2 hide]
            # [lay1 +306 → l 1 angry]
            $ show_sprites(("l 1 angry", "s 2 shy"))
            voice "ch7.3_l_008"
            l "Don't get carried away!{#ch7.3_l_008}"
            # JA[7401]: 調子に乗るなっ！
            play sound sfx_0062
            # [VIBRATE vibrate(2)] — не портируется; дрожание экрана → shake_fx
            $ shake_fx(duration=0.8)
            # [stage/event/lay* hide, reset] — спрайты восстанавливаются на месте
            # [lay5 +405 → s 2 angry]
            $ show_sprites(("l 1 angry", "s 2 angry"))
            voice "ch7.3_s_012"
            s "Ow! What'd you punch me for?!{#ch7.3_s_012}"
            # JA[13557]: ぐおおっ！ / いきなりぐーで殴るかお前っ！？
            # [lay1 +339 → l 3 angry]
            $ show_sprites(("l 3 angry", "s 2 angry"))
            voice "ch7.3_l_009"
            l "I get that you're trying to comfort Siesta, but I won't have you grinning like an idiot while you're at it!{#ch7.3_l_009}"
            # JA[7402]: シエスタをなぐさめるのは分かるけど、 / そこでデレデレするあんたは不許可よっ！
            # [TNDL tndl(-40)]
            $ tndl(-40)
            # [移動] → next(404)

    # ==== SCENE 404 (переход после вариантов) ====
    # [if         if(isJump())] — не портируется
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [LAYER     lay0     image=+588, level=160, dir=1A] → t 1
    # [lay1 +306 → l 1 angry]
    $ show_sprites(("t 1", "l 1 angry"))
    # [BGM play=+26 → t25] — музыка раньше фона

    # [BG +43 → room_bed_night]
    $ fade_fx("room_bed_night", new_music="t25")
    # [lay1 hide]
    # [LAYER     lay0     hide]
    # [lay5 y=416,x=464] — offstage-позиция не портируется
    # [lay8 y=416,x=144] — offstage-позиция не портируется

    # [lay6 +676 → k 1]
    $ show_sprites(("k 1",))
    voice "ch7.3_k_002"
    k "Anyway, the Reconquista may be about to make its move. Your Majesty, you'd best return to the castle.{#ch7.3_k_002}"
    # JA[3855]: とにかく、レコン・キスタが本格的に / 動き出すかもしれない。 / 女王陛下はお城に戻った方がいいわね。
    # [lay6 y=0,x=224]
    # [lay1 +302 → l 1]
    $ show_sprites(("l 1", "k 1"))
    voice "ch7.3_l_010"
    l "We'll stop Weatherby and Akina in the meantime. They'll answer for what they've done.{#ch7.3_l_010}"
    # JA[7403]: その間に、私達でウェザリーとアキナを / 止めるわ。 / 落とし前はきっちりつけさせてもらわないとね。
    # [lay6 +709 → k 4]
    $ show_sprites(("l 1", "k 4"))
    voice "ch7.3_k_003"
    k "Right. We'll make them pay for underestimating us.{#ch7.3_k_003}"
    # JA[3856]: そうね。 / あたし達を舐めたこと、 / お返ししないといけないわね。
    # [lay1 hide]
    # [lay6 hide]
    # [lay8 +781 → h 3 sad — PROVISIONAL]
    $ show_sprites(("h 2 sad",))
    voice "ch7.3_h_003"
    h "So in the end, I couldn't do a thing, could I?{#ch7.3_h_003}"
    # JA[847]: 結局、わたくしには何もできなかった / わけですね。
    # [lay8 y=0,x=-96]
    # [lay5 +440 → s 4 sad]
    $ show_sprites(("h 2 sad", "s 4 sad"))
    voice "ch7.3_s_013"
    s "I'm sorry, Your Majesty. We didn't get to the bottom of it in time.{#ch7.3_s_013}"
    # JA[13558]: すみません、お姫さま。 / 俺達の調査がおいつかなくて。
    # [lay8 +775 → h 3 — PROVISIONAL]
    $ show_sprites(("h 2", "s 4 sad"))
    voice "ch7.3_h_004"
    h "No. It all started because I lacked experience as a queen.{#ch7.3_h_004}"
    # JA[848]: いいえ、そもそもの発端を考えれば、 / わたくしが女王として未熟だったからです。
    # [lay8 +781 → h 3 sad — PROVISIONAL]
    $ show_sprites(("h 2 sad", "s 4 sad"))
    voice "ch7.3_h_005"
    h "That gave them the chance to win over our nobles.{#ch7.3_h_005}"
    # JA[849]: そのために、国内の貴族達を籠絡する / 隙を与えてしまった。
    # [lay5 +401 → s 2]
    $ show_sprites(("h 2 sad", "s 2"))
    voice "ch7.3_s_014"
    s "You shouldn't blame yourself for that, Your Majesty.{#ch7.3_s_014}"
    # JA[13559]: そんなの、お姫さまが気に病むこと / じゃないですよ。
    voice "ch7.3_h_006"
    h "I'm glad to hear you say that, but… as queen, I must take responsibility…{#ch7.3_h_006}"
    # JA[850]: そう言ってくれるのは嬉しいけど……。 / でも、女王である以上、わたくしはやはり / 責を負わねばなりません……。
    # [lay5 hide]
    # [lay1 +308 → l 1 sad]
    $ show_sprites(("h 2 sad", "l 1 sad"))
    voice "ch7.3_l_011"
    l "Your Majesty… Please don't be so hard on yourself.{#ch7.3_l_011}"
    # JA[7404]: 姫さま……そんなにご自分を責めないで / ください。
    # [lay1 +302 → l 1]
    $ show_sprites(("h 2 sad", "l 1"))
    voice "ch7.3_l_012"
    l "Whatever their reasons, they're still the ones at fault.{#ch7.3_l_012}"
    # JA[7405]: どんな理由があろうが、あいつらが悪いことは / 変わりません。
    voice "ch7.3_h_007"
    h "If you'll excuse me… I'd like to lie down for a while.{#ch7.3_h_007}"
    # JA[851]: すみません……。 / わたくし、少し横にならせてください。
    # [lay8 hide]
    # [lay1 +308 → l 1 sad]
    $ show_sprites(("l 1 sad",))
    voice "ch7.3_l_013"
    l "Her Majesty… She's taking this really hard.{#ch7.3_l_013}"
    # JA[7406]: 姫さま……。 / かなり、気にしてるわね。
    # [lay1 y=0,x=-96]
    # [lay6 +682 → k 1 sad]
    $ show_sprites(("l 1 sad", "k 1 sad"))
    voice "ch7.3_k_004"
    k "For tonight, let's leave her be.{#ch7.3_k_004}"
    # JA[3857]: 今晩のところは、１人にしてあげましょう。
    # [lay1 hide]
    # [lay6 hide]
    # [lay4 +572 → g 2 sad — PROVISIONAL]
    $ show_sprites(("g 2 sad", "k 1 sad"))
    voice "ch7.3_g_002"
    g "Ah, what a tragedy! If only I could be the one to comfort her!{#ch7.3_g_002}"
    # JA[1561]: ああっ、なんということだ。 / ぼくがなぐさめてあげられるのならばー！
    # [lay6 hide]
    # [lay3 +891 → m 4 sad]
    $ show_sprites(("g 2 sad", "m 4 sad"))
    voice "ch7.3_m_003"
    m "You'd better calm down yourself.{#ch7.3_m_003}"
    # JA[4171]: あなたも落ち着きなさい。
    # [lay4 hide]
    # [lay3 hide]
    # [lay5 +407 → s 2 sad]
    $ show_sprites(("s 2 sad",))
    th "The princess… She takes her duties so seriously. Times like this must be especially hard on her…{#ch7.3_th_404a}"
    # JA: （お姫さま……真面目なだけに、 / 　こういうときは辛いんだろうな……）
    # [MSGOFF     msgoff()] — не портируется
    stop se1
    # [BGM stop] — стоп музыки
    stop music fadeout 1.0
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    $ fade_fx("black")
    # [WAIT       waitTime(1000, true)] — не портируется
    # Date gate (events_full chapter_08 L229-230):
    #   dateItem("アンリエッタ", +1169); date(+405, false, +4).
    # Дере/тундере-событие вместо даты — гейт как в script-ch6_3.rpy (эталон
    # script-ch5_10.rpy): zero_tundele < 40 → tndl_call_extra(True, ...) (тундэре,
    # chapter_90), zero_tundele >= 211 → tndl_call_extra(False, ...) (дэре,
    # chapter_91); слот 0 дэре — ухаживание (sp_l1, K=12 внутри), слоты 1..5 дэре
    # и 0..5 тундэре резолвятся через tndl_scene_label (sympathy.rpy:670-695).
    # Диспетчер покрывает все 18 входов каждой ветки: sp90_scene_1535..1552
    # (тундэре) и sp_l1 / sp_d1_scene_1700 / sp91_scene_1701..1716 (дэре).
    # Каждая extra-сцена заканчивается return — управление возвращается в гейт.
    # Тундэре-ветка (PS2 date(): zero_tundele < 40 → getTunScene()).
    if zero_tundele < 40:
        $ tndl_shown = tndl_call_extra(True, zero_tun_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            # Постдата +405 = начало главы 8 (script-ch8_1.rpy).
            jump ch8
    if zero_tundele >= 211:
        $ tndl_shown = tndl_call_extra(False, zero_dele_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            # Постдата +405 = начало главы 8 (script-ch8_1.rpy).
            jump ch8

    jump ch7_3_s1169

label ch7_3_s1169:
    # ==== SCENE 1169 ====
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [BACK       back()] — не портируется
    # [BG +90 → sky_night]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [BGM play=+16 → t15]
    $ play_bgm("t15", fadein=1.0)
    play sound sfx_0082
    voice "ch7.3_s_015"
    s "Your Majesty? May I come in?{#ch7.3_s_015}"
    # JA[9167]: お姫さま？ / 入りますよ？
    play sound sfx_0055
    # [MSGOFF     msgoff()] — не портируется
    # [lay5 hide]
    # [BG hide]
    $ show_sprites(None)
    # [WAIT       waitAction(null, true)] — не портируется
    # [BACK       back()] — не портируется
    # [BG +43 → room_bed_night]
    $ fade_fx("room_bed_night")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    play sound sfx_0056
    # [lay8 +792 → h 2 sad — PROVISIONAL]
    # [MSGON      msgon()] — не портируется
    $ show_sprites(("h 3 sad",))
    voice "ch7.3_h_008"
    h "Oh… Sir Familiar…{#ch7.3_h_008}"
    # JA[412]: あ……使い魔さん……。
    # [lay8 y=0,x=-96]
    # [lay5 +390 → s 1]
    $ show_sprites(("h 3 sad", "s 1"))
    voice "ch7.3_s_016"
    s "You're awake after all, I see.{#ch7.3_s_016}"
    # JA[9168]: やっぱり、起きてたんですね。
    voice "ch7.3_h_009"
    h "Yes. I can't sleep…{#ch7.3_h_009}"
    # JA[413]: ええ、眠れなくて……。
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("h 3 sad", "s 3 sad"))
    voice "ch7.3_s_017"
    s "Something on your mind?{#ch7.3_s_017}"
    # JA[9169]: 考えごとで？
    # [lay8 +786 → h 2 — PROVISIONAL]
    $ show_sprites(("h 3", "s 3 sad"))
    voice "ch7.3_h_010"
    h "Yes. I keep coming back to the same thought. What if all this was…{#ch7.3_h_010}"
    # JA[414]: はい。 / ふと気がつくと、考えてしまうのです。 / 今回の事件は全てわたくしの……。
    # [lay8 +792 → h 2 sad — PROVISIONAL]
    $ show_sprites(("h 3 sad", "s 3 sad"))
    voice "ch7.3_h_011"
    h "…all my fault? And when I think of that…{#ch7.3_h_011}"
    # JA[415]: わたくしの失態ではないかと……。 / それを思うと……。
    # [lay5 +390 → s 1]
    $ show_sprites(("h 3 sad", "s 1"))
    voice "ch7.3_s_018"
    s "…You haven't even touched your dinner. I know you're worried, but you still have to eat.{#ch7.3_s_018}"
    # JA[9170]: ……夕食、手をつけてないじゃないですか。 / 悩んでても、ご飯は食べなきゃ。
    voice "ch7.3_h_012"
    h "Yes…{#ch7.3_h_012}"
    # JA[416]: ええ……。
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("h 3 sad", "s 1 sad"))
    voice "ch7.3_s_019"
    s "Princess…{#dupmerge_0009}"
    # JA[9171]: お姫さま……。

    # ---- 【選択肢】 ----
    menu:
        "You must take better care of yourself.{#ch7.3_c1170}":
            # JA: 自分を大切にしてください
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay8 +792 → h 2 sad — PROVISIONAL]
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("h 2 sad", "s 1 sad"))
            # [BGM play=+16 → t15] — музыка раньше фона

            # [BG +43 → room_bed_night]
            $ fade_fx("room_bed_night", new_music="t15")
            # [lay5 +390 → s 1]
            $ show_sprites(("h 3 sad", "s 1"))
            voice "ch7.3_s_020"
            s "Please take better care of yourself.{#ch7.3_s_020}"
            # JA[9172]: 自分を大切にしてください。
            voice "ch7.3_h_013"
            h "I thought I was taking care of myself… No, it's everyone else who takes such good care of me. More than I realize, perhaps…{#ch7.3_h_013}"
            # JA[417]: 大切に……しているつもりです。 / いえ、皆がわたくしを大切に扱ってくれます。 / おそらく、わたくしが思っている以上に……。
            voice "ch7.3_s_021"
            s "Exactly. So you should take care of yourself too, Your Majesty…{#ch7.3_s_021}"
            # JA[9173]: そうです。 / だから、お姫さまも……。
            # [lay8 +786 → h 2 — PROVISIONAL]
            $ show_sprites(("h 3", "s 1"))
            voice "ch7.3_h_014"
            h "If even a fraction of all the care I've been shown…{#ch7.3_h_014}"
            # JA[418]: その、わたくしに注がれた分の / ほんのわずかでも……。
            # [lay8 +792 → h 2 sad — PROVISIONAL]
            $ show_sprites(("h 3 sad", "s 1"))
            voice "ch7.3_h_015"
            h "…had gone to Miss Weatherby, would she still have done what she did?{#ch7.3_h_015}"
            # JA[419]: ミス・ウェザリーにも与えられていたなら、 / 彼女はこのようなことをしなかったの / でしょうか。
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("h 3 sad", "s 1 sad"))
            voice "ch7.3_s_022"
            s "That's…"
            # JA[9174]: それは……。
            # [移動] → next(1173)

        "There's no point dwelling on it.{#ch7.3_c1171}":
            # JA: 余計なことを考えるだけ無駄
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay8 +792 → h 2 sad — PROVISIONAL]
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("h 2 sad", "s 1 sad"))
            # [BGM play=+16 → t15] — музыка раньше фона

            # [BG +43 → room_bed_night]
            $ fade_fx("room_bed_night", new_music="t15")
            # [lay5 +390 → s 1]
            $ show_sprites(("h 3 sad", "s 1"))
            voice "ch7.3_s_023"
            s "There's no point dwelling on things you don't need to worry about.{#ch7.3_s_023}"
            # JA[9175]: 余計なことを考えるだけ無駄ですよ。
            # [lay8 +790] — спрайт отсутствует в справочнике (файла в медиа нет),
            #   не показывается (прецедент 1017/1111 в script-ch7_2.rpy)
            $ show_sprites(("h 3 angry", "s 1"))
            voice "ch7.3_h_016"
            h "Things I needn't worry about? You think I shouldn't concern myself with the injustice Miss Weatherby suffered?{#ch7.3_h_016}"
            # JA[420]: 余計なこと？ / ミス・ウェザリーが受けた、いわれなき所業を、 / 余計なことと言うのですか？
            voice "ch7.3_s_024"
            s "Isn't that the last thing you need to worry about right now, Your Majesty?{#ch7.3_s_024}"
            # JA[9176]: 少なくとも、今のお姫さまにとっては、 / 余計なことじゃないですか？
            # [lay5 +429 → s 3 sad]
            $ show_sprites(("h 3 angry", "s 3 sad"))
            voice "ch7.3_s_025"
            s "Even if Weatherby's right about all that, what she's doing is still wrong.{#ch7.3_s_025}"
            # JA[9177]: ウェザリーの言ってることが正しいとしても、 / 彼女がやってることは間違ってます。
            # [lay8 +792 → h 2 sad — PROVISIONAL]
            $ show_sprites(("h 3 sad", "s 3 sad"))
            voice "ch7.3_h_017"
            h "That may well be so, but still.{#ch7.3_h_017}"
            # JA[421]: それは、そうですが。
            # [lay5 +394 → s 1 angry]
            $ show_sprites(("h 3 sad", "s 1 angry"))
            voice "ch7.3_s_026"
            s "What we have to do right now is protect the realm and the town from this scheme — not sympathize with Weatherby.{#ch7.3_s_026}"
            # JA[9178]: 今、俺達がしなくちゃいけないのは、 / この企みから国や街を守ることです。 / ウェザリーに同情することじゃありません。
            # [lay8 +786 → h 2 — PROVISIONAL]
            $ show_sprites(("h 3", "s 1 angry"))
            voice "ch7.3_h_018"
            h "You're right.{#ch7.3_h_018}"
            # JA[422]: そうですね。
            # [移動] → next(1173)

        "It'd be a shame to let the food go to waste.{#ch7.3_c1172}":
            # JA: 食べないとご飯がもったいない
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay8 +792 → h 2 sad — PROVISIONAL]
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("h 2 sad", "s 1 sad"))
            # [BGM play=+16 → t15] — музыка раньше фона

            # [BG +43 → room_bed_night]
            $ fade_fx("room_bed_night", new_music="t15")
            # [lay5 +390 → s 1]
            $ show_sprites(("h 3 sad", "s 1"))
            voice "ch7.3_s_027"
            s "It's a shame to let your dinner go to waste.{#ch7.3_s_027}"
            # JA[9179]: 食べないとご飯がもったいないですよ。
            voice "ch7.3_h_019"
            h "A shame…?{#ch7.3_h_019}"
            # JA[423]: もったいない……？
            voice "ch7.3_s_028"
            s "That's right. Back home, they say seven gods live in every grain of rice. You're not supposed to leave anything on your plate.{#ch7.3_s_028}"
            # JA[9180]: そうです。 / ご飯には７人の神様が宿るんですよ。 / 食事は残しちゃ駄目です。
            # [lay8 +786 → h 2 — PROVISIONAL]
            $ show_sprites(("h 3", "s 1"))
            voice "ch7.3_h_020"
            h "You're… very strong, aren't you? Perhaps I lack that kind of inner strength…{#ch7.3_h_020}"
            # JA[424]: あなたは……たくましいのですね。 / わたくしには、そんな心の強さが……、 / 足りないのでしょう。
            # [移動] → next(1173)

    # ==== SCENE 1173 (переход после вариантов) ====
    # [if         if(isJump())] — не портируется
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [lay8 +792 → h 2 sad — PROVISIONAL]
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("h 2 sad", "s 1 sad"))
    # [BGM play=+16 → t15] — музыка раньше фона

    # [BG +43 → room_bed_night]
    $ fade_fx("room_bed_night", new_music="t15")
    # [lay8 +792] — образ на месте (повторный вызов в источнике)
    $ show_sprites(("h 3 sad", "s 1 sad"))
    voice "ch7.3_h_021"
    h "I know there's no point dwelling on it. But the regret… yes, the regret keeps coming back, no matter how hard I try to put it out of my mind.{#ch7.3_h_021}"
    # JA[425]: 考えても仕方がないことだとは分かっています。 / でも、後悔……そう、後悔が打ち消しても / 後から浮かんでくるのです。
    voice "ch7.3_h_022"
    h "As a child, I never had to think about it. Some people were denied the very things I took for granted, like the air I breathed…{#ch7.3_h_022}"
    # JA[426]: 幼い頃は考えずとも良かったこと、 / わたくしが空気のように受けとっていたものを / 与えられなかった者達がいること……。
    # [lay5 +396] — образ на месте (повторный вызов в источнике)
    voice "ch7.3_s_029"
    s "…{#dots}"
    # JA[9181]: ……。
    # [lay8 +786 → h 2 — PROVISIONAL]
    $ show_sprites(("h 3", "s 1 sad"))
    voice "ch7.3_h_023"
    h "What can I do…? Simply passing judgment won't change anything.{#ch7.3_h_023}"
    # JA[427]: わたくしは……何ができるのでしょう？ / ただ断罪するだけでは、何も変わらないのに。
    voice "ch7.3_h_024"
    h "Yet no matter how many times I ask myself that question, I have no answer.{#ch7.3_h_024}"
    # JA[428]: では何ができるのかと自らに問うても、 / 答えは返ってこないのに。
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("h 3", "s 3 sad"))
    voice "ch7.3_s_030"
    s "Princess…{#dupmerge_0009}"
    # JA[9182]: お姫さま……。
    # [lay8 +792 → h 2 sad — PROVISIONAL]
    $ show_sprites(("h 3 sad", "s 3 sad"))
    voice "ch7.3_h_025"
    h "Sir Familiar…!{#ch7.3_h_025}"
    # JA[429]: 使い魔さん……っ！
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("h 3 sad", "s 1 sad"))
    voice "ch7.3_s_031"
    s "Y-Your Majesty! If anyone sees us like this, what will Louise say…?{#ch7.3_s_031}"
    # JA[9183]: お、お姫さま。 / こんなとこ見られたら、 / ルイズになんて言われるか……。
    voice "ch7.3_h_026"
    h "Please. Just for a moment… Let me stay like this. Just a little longer…{#ch7.3_h_026}"
    # JA[430]: お願いします。 / 今だけ……今だけ、こうさせていてください。 / 今だけ……。
    # [lay8 hide]
    # [lay5 +390 → s 1]
    $ show_sprites(("s 1",))
    voice "ch7.3_s_032"
    s "…Yes.{#ch7.3_s_032}"
    # JA[9184]: ……はい。
    voice "ch7.3_h_027"
    h "…{#dots}"
    # JA[431]: ……。
    voice "ch7.3_s_033"
    s "…{#dots}"
    # JA[9185]: ……。
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("s 1 sad",))
    voice "ch7.3_s_034"
    s "Princess?{#dupmerge_0008}"
    # JA[9186]: お姫さま？
    voice "ch7.3_h_028"
    h "*breathes softly*{#ch7.3_h_028}"
    # JA[432]: すう……すう……。
    # [lay5 +390 → s 1]
    $ show_sprites(("s 1",))
    voice "ch7.3_s_035"
    s "She's finally asleep… If Louise catches me like this, she'll beat me black and blue again.{#ch7.3_s_035}"
    # JA[9187]: やっと眠れたのか。 / ……こんなとこ、ルイズに見られたら / またボコボコにされるな。
    voice "ch7.3_s_036"
    s "Good night, Your Majesty…{#ch7.3_s_036}"
    # JA[9188]: おやすみなさい、お姫さま……。
    # [MSGOFF     msgoff()] — не портируется
    stop se1
    # [BGM stop] — стоп музыки
    stop music fadeout 1.0
    # [lay8 hide]
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    $ fade_fx("black")
    # [WAIT       waitTime(1000, true)] — не портируется
    # [COFFEE     coffee()] — не реализована → пауза
    pause 1.0
    # [移動] → next(405) — сцена 405 = начало главы 8 (script-ch8_1.rpy).
    jump ch8
