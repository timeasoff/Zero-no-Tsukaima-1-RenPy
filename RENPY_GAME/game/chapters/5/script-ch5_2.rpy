# Глава 5, часть 2 (сцены 285–299): объяснения у гостевого дома, решение
# ехать к театру, попытка войти через дверь и разговор с труппой.
# Источник: ps2_source/chapters/chapter_06_本当の想い.txt (SCENE 285–299).
# Точные аргументы: ps2_source/events_full/chapter_06_本当の想い.txt.
# Скелет собран генератором tools/gen_ch5_2_script.py (EN — tools/ch5_2_en.py,
#   RU — tools/ch5_2_ru.py), поэтому порядок реплик, голоса, спрайты и
#   события совпадают с источником дословно.
#
# Вход — jump ch5_2 из script-ch5_1.rpy; выход — jump ch5_3 (сцена 300) —
#   E7 «forward debt», закроется частью 3.
#
# Голоса: ch5.2_<spk>_<NNN> — новая группа части 2, нумерация с 001 по
#   говорящему, порядок порта (285 → 286–288 → 289 → 290 → 291–293 → 294 →
#   295 → 296–298 → 299).
#
# Не портируются: item() (инвентарь не реализован), TNDL, SE, waitAction/
#   waitTime/waitSEStop/waitLoad, msgon/msgoff, back(), beginSkip.
#
# Фоны/CG: room_bed_night, theatre_entrance_night, theatre_inside, cat, cat_2 — имена заполнены
#   по пиксельной сверке (2026-11-30), bg 90 = sky_night.
#
# Спрайты 309, 500, 593, 963 — PROVISIONAL (пиксель-сверка SCENEDAT
#   невозможна, архив PS2 не смонтирован): имена выведены по блок-правилу
#   справочника (база B = id - ((id - 5) mod 11); 0/1 — база, 2/3 — happy,
#   4/5 — angry, 6/7 — sad, 8/9 — shy).


label ch5_2:
    # Часть 2: разговор у гостевого дома (сцена 285) → решение ехать к театру → попытка попасть внутрь → разговор с труппой.
    # Сцена 285 начинается с RESET (возврат в гостиницу).

    # ==== SCENE 285 ====
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [BG +90 → sky_night]
    $ fade_fx("sky_night", type="cg", new_music="t19")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    voice "ch5.2_k_001"
    k "Hmph. So that's how it is, then."
    # JA[3246]: ふーん。 / そういうことがあったのね。
    # [lay6 hide]
    # [BG hide]
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    # [BG +43 → room_bed_night]
    $ dissolve_fx("room_bed_night", duration=1.0, hide=True, window_hide=True)
    # [TRANS   trans("crossfade", 1000)] — переход выполняется dissolve_fx
    # [lay6 +676 → k 1]
    $ show_sprites(("k 1"))
    th "When we got back to the inn, Kirche and the others started grilling us…{#ch5_2_th_001}"
    # JA: （宿に戻った俺達は、キュルケ達に / 　問い詰められて……）
    th "I couldn't keep dodging their questions, so I ended up telling them what the Queen had ordered us to do.{#ch5_2_th_002}"
    # JA: （ごまかすことができなくった俺は、 / 　女王様からの指令を教えてしまった）
    # [lay6 x=-96]
    # [lay5 +390 → s 1]
    $ show_sprites(("k 1", "s 1"))
    voice "ch5.2_s_001"
    s "Well, that's the story. Keep it to yourselves, okay? It's supposed to be a secret mission."
    # JA[11617]: まぁ、そういうこと。 / ただし、内緒にしてくれよ。 / 一応、秘密任務ってことになってるんだ。
    # [lay6 +684 → k 1 shy]
    $ show_sprites(("k 1 shy", "s 1"))
    voice "ch5.2_k_002"
    k "Hmm… Well, since it's you asking, Darling, maybe I'll keep quiet."
    # JA[3247]: うーん、ダーリンのお願いなら、 / 聞いちゃおうかな？
    # [lay5 hide]
    $ show_sprites(("k 1 shy"))
    # [lay1 +308 → l 1 sad]
    $ show_sprites(("k 1 shy", "l 1 sad"))
    voice "ch5.2_l_001"
    l "…{#dots}"
    # JA[6192]: ……。
    # [lay6 +676 → k 1]
    $ show_sprites(("k 1", "l 1 sad"))
    voice "ch5.2_k_003"
    k "Still, to think Louise and the Queen are childhood friends… You really can't judge by appearances."
    # JA[3248]: それにしても、ルイズが女王様と幼馴染 / とはねぇ。 / 人は見かけによらないわね。
    # [lay1 +302 → l 1]
    $ show_sprites(("k 1", "l 1"))
    voice "ch5.2_l_002"
    l "That's a secret too, you know."
    # JA[6193]: そのことも秘密だからね。
    voice "ch5.2_k_004"
    k "Yes, yes…"
    # JA[3249]: はいはい……。
    # [lay1 hide]
    $ show_sprites(("k 1"))
    # [lay3 +852 → m 1]
    $ show_sprites(("k 1", "m 1"))
    voice "ch5.2_m_001"
    m "That just leaves the bag, right? Are you sure it was Haruna's?"
    # JA[4073]: 後はバッグのことよね？ / 本当にハルナのバッグだったの？
    # [lay6 hide]
    $ show_sprites(("m 1"))
    # [lay7 +962 → ha 2]
    $ show_sprites(("ha 2", "m 1"))
    voice "ch5.2_ha_001"
    ha "Yes, that's right.{#ch5_2_v2343}"
    # JA[2343]: はい、間違いありません。
    # [lay3 hide]
    $ show_sprites(("ha 2"))
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("ha 2", "s 3 sad"))
    voice "ch5.2_s_002"
    s "Well… How are we supposed to prove it, though…?"
    # JA[11618]: はぁ……。 / それにしても、証拠って言われてもねぇ……。
    voice "ch5.2_ha_002"
    ha "Could we go and ask once more? There's a hidden pocket inside the bag."
    # JA[2344]: もう一度お願いにいきませんか？ / バッグの中に隠しポケットがあるんです。
    voice "ch5.2_ha_003"
    ha "If my things are in there, I think that would be proof."
    # JA[2345]: その中に私のものが入っていれば、 / それが証拠になると思うんです。
    # [lay5 +425 → s 3 happy]
    $ show_sprites(("ha 2", "s 3 happy"))
    voice "ch5.2_s_003"
    s "I see… If it's a hidden pocket, there's a good chance no one's found it yet."
    # JA[11619]: なるほどね……。 / 確かに隠しポケットだったら、 / よほどのことが無い限りばれてないと。
    # [lay7 hide]
    $ show_sprites(("s 3 happy"))
    # [lay1 +308 → l 1 sad]
    $ show_sprites(("l 1 sad", "s 3 happy"))
    voice "ch5.2_l_003"
    l "Are you sure that's wise? Going to see those traveling players is dangerous."
    # JA[6194]: 大丈夫なの？ / 旅役者に会うなんて危険よ。
    # [lay5 +392 → s 1 happy]
    $ show_sprites(("l 1 sad", "s 1 happy"))
    voice "ch5.2_s_004"
    s "What's so dangerous about them? They're entertainers, right? Isn't that amazing?"
    # JA[11620]: 旅役者って何が危険なんだよ。 / 芸能人だろ？ / 凄いじゃないか？
    # [lay1 hide]
    $ show_sprites(("s 1 happy"))
    # [lay6 +680 → k 1 angry]
    $ show_sprites(("k 1 angry", "s 1 happy"))
    voice "ch5.2_k_005"
    k "…No. You never know what drifters like that might be up to."
    # JA[3250]: ……駄目よ。 / あんな得体の知れない流れ者が何もないはずが / ないじゃない。
    # [lay5 hide]
    $ show_sprites(("k 1 angry"))
    # [lay2 +506 → si 2 sad]
    $ show_sprites(("k 1 angry", "si 2 sad"))
    voice "ch5.2_si_001"
    si "When I was a child… I used to look forward to a troupe coming to our village at the festival…"
    # JA[14772]: 子供の頃……。 / お祭りで村に一座が来るのは楽しみにして / ましたけど……。
    voice "ch5.2_si_002"
    si "But they used to frighten us with stories about how dangerous those travelers were. They'd tell us to watch out, or they'd carry off pretty children…"
    # JA[14773]: ああいう旅の人達は危ないって。 / かわいい子供をさらったりするから / 気をつけろって……よく脅かされました。
    # [lay6 hide]
    $ show_sprites(("si 2 sad"))
    # [lay3 +858 → m 1 sad]
    $ show_sprites(("m 1 sad", "si 2 sad"))
    voice "ch5.2_m_002"
    m "Well, everyone knows that."
    # JA[4074]: まぁ、常識よね。
    th "What a strange world… Or maybe I'm the one with no common sense around here…{#ch5_2_th_003}"
    # JA: （しかし、この世界は本当に変わってるよな。 / 　いや、俺のほうがこの世界では非常識 / 　なのか……）
    # [lay3 hide]
    $ show_sprites(("si 2 sad"))
    # [lay1 +306 → l 1 angry]
    $ show_sprites(("l 1 angry", "si 2 sad"))
    voice "ch5.2_l_004"
    l "Oh, just forget it! The bag, the traveling players, all of it!"
    # JA[6195]: もうっ、いいじゃない！ / バッグも旅役者も！
    # [lay2 hide]
    $ show_sprites(("l 1 angry"))
    # [lay7 +968 → ha 2 sad]
    $ show_sprites(("l 1 angry", "ha 2 sad"))
    voice "ch5.2_ha_004"
    ha "I-I can't! That bag means…"
    # JA[2346]: よ、よくありません！ / 私にとっては……。
    # [lay7 +966 → ha 2 angry]
    $ show_sprites(("l 1 angry", "ha 2 angry"))
    voice "ch5.2_ha_005"
    ha "I-it's the only link I have left to my world… to Japan… I'm going back to ask her again, right now."
    # JA[2347]: も、元の世界の……日本の……。 / たったひとつのつながりなんです。 / ……私、今からもう一度頼んできます。
    # [lay1 hide]
    $ show_sprites(("ha 2 angry"))
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("s 1 sad", "ha 2 angry"))
    voice "ch5.2_s_005"
    s "Her link to our world… to Japan… Yeah, I get it."
    # JA[11621]: 元の世界……日本との絆か……。 / ……そうだよな。

    # ---- 【選択肢】 ----
    menu:
        "I'm coming along too.":
            # JA: 俺も行くよ
            # ==== SCENE 286 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("s 1 sad"))
            # [lay7 +966 → ha 2 angry]
            $ show_sprites(("s 1 sad", "ha 2 angry"))

            # [BG +43 → room_bed_night]
            $ fade_fx("room_bed_night", new_music="t19")
            # [lay5 +390 → s 1]
            $ show_sprites(("s 1", "ha 2 angry"))
            voice "ch5.2_s_006"
            s "…I'll go with you. It's dangerous out at night. I can't let you go alone, can I?"
            # JA[11622]: ……俺も行くよ。 / 夜はいろいろ危険だからな。 / １人で行かせるわけにはいかないだろ？
            # [lay7 +970 → ha 2 shy]
            $ show_sprites(("s 1", "ha 2 shy"))
            voice "ch5.2_ha_006"
            ha "Hiraga-kun…{#ch5_2_v2348}"
            # JA[2348]: 平賀くん……。
            $ update_sympathy(10, char_key="haruna")
            $ tndl(-30)
        "Take care of yourself.":
            # JA: 気をつけてな
            # ==== SCENE 287 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("s 1 sad"))
            # [lay7 +966 → ha 2 angry]
            $ show_sprites(("s 1 sad", "ha 2 angry"))

            # [BG +43 → room_bed_night]
            $ fade_fx("room_bed_night", new_music="t19")
            # [lay5 +390 → s 1]
            $ show_sprites(("s 1", "ha 2 angry"))
            voice "ch5.2_s_007"
            s "Take care of yourself out there."
            # JA[11623]: 気をつけて行くんだぞ。
            # [lay7 hide]
            $ show_sprites(("s 1"))
            # [lay2 +506 → si 2 sad]
            $ show_sprites(("s 1", "si 2 sad"))
            voice "ch5.2_si_003"
            si "Saito-san. Aren't you going to protect Haruna-san?"
            # JA[14774]: サイトさん。 / ハルナさんを守ってあげないんですか？
            # [lay5 +425 → s 3 happy]
            $ show_sprites(("s 3 happy", "si 2 sad"))
            voice "ch5.2_s_008"
            s "Huh? Oh… I take that back! I'd be honored to escort you."
            # JA[11624]: えっ？ / あ……訂正、訂正！ / 俺も行かせていただきます。
            # [lay2 hide]
            $ show_sprites(("s 3 happy"))
            # [lay7 +962 → ha 2]
            $ show_sprites(("s 3 happy", "ha 2"))
            voice "ch5.2_ha_007"
            ha "Hiraga-kun!"
            # JA[2349]: 平賀くん！
            $ update_sympathy(-10, char_key="haruna")
        "Why don't you go with her, Siesta?":
            # JA: シエスタが付いていったら？
            # ==== SCENE 288 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("s 1 sad"))
            # [lay7 +966 → ha 2 angry]
            $ show_sprites(("s 1 sad", "ha 2 angry"))

            # [BG +43 → room_bed_night]
            $ fade_fx("room_bed_night", new_music="t19")
            # [lay5 +390 → s 1]
            $ show_sprites(("s 1", "ha 2 angry"))
            voice "ch5.2_s_009"
            s "You're both girls, right? Siesta, why don't you go with her?"
            # JA[11625]: 同じ女の子だろ？ / シエスタが付いていったらどうだ？
            # [lay7 hide]
            $ show_sprites(("s 1"))
            # [lay2 +506 → si 2 sad]
            $ show_sprites(("s 1", "si 2 sad"))
            voice "ch5.2_si_004"
            si "B-but I couldn't protect Haruna-san if anything happened. So, Saito-san…"
            # JA[14775]: わ、わたしではいざというとき、 / ハルナさんを守れません。 / だから、サイトさん……。
            # [lay5 +425 → s 3 happy]
            $ show_sprites(("s 3 happy", "si 2 sad"))
            voice "ch5.2_s_010"
            s "R-right. It's dangerous on the roads at night, so I'll go with you."
            # JA[11626]: そ、そうだよな。 / 夜道は危ないので、俺が付いてくよ。
            # [lay2 hide]
            $ show_sprites(("s 3 happy"))
            # [lay7 +968 → ha 2 sad]
            $ show_sprites(("s 3 happy", "ha 2 sad"))
            voice "ch5.2_ha_008"
            ha "Hiraga-kun…{#ch5_2_v2350}"
            # JA[2350]: 平賀くん……。

    # ==== SCENE 289 (переход после вариантов) ====
    # [if         if(isJump())] — не портируется
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [lay7 +970 → ha 2 shy]
    $ show_sprites(("ha 2 shy"))
    # [lay5 +390 → s 1]
    $ show_sprites(("s 1", "ha 2 shy"))

    # [BG +43 → room_bed_night]
    $ fade_fx("room_bed_night", new_music="t19")
    # [lay5 hide]
    $ show_sprites(("ha 2 shy"))
    # [lay1 +302 → l 1]
    $ show_sprites(("l 1", "ha 2 shy"))
    voice "ch5.2_l_005"
    l "Fine, there's no stopping you. I'm coming too."
    # JA[6196]: もう、しょうがないわね。 / わたしもついていくわよ。
    # [lay7 hide]
    $ show_sprites(("l 1"))
    # [lay6 +676 → k 1]
    $ show_sprites(("l 1", "k 1"))
    voice "ch5.2_k_006"
    k "If Louise insists on coming, then I suppose I have to come along as well."
    # JA[3251]: ルイズがついていくって言うなら、 / わたしもついていかないとね。
    # [lay1 hide]
    $ show_sprites(("k 1"))
    # [lay0 +588 → t 1]
    $ show_sprites(("t 1", "k 1"))
    t "…{#dots}"
    # JA: ……。
    # [lay6 hide]
    $ show_sprites(("t 1"))
    # [lay0 hide]
    $ show_sprites(None)
    # [lay3 +852 → m 1]
    $ show_sprites(("m 1"))
    # [lay4 +561 → g 1 sad]
    $ show_sprites(("m 1", "g 1 sad"))
    voice "ch5.2_m_003"
    m "…What about us, Guiche?"
    # JA[4075]: ……わたし達はどうするの？ / ギーシュ？
    # [lay4 +570 → g 2 angry]
    $ show_sprites(("m 1", "g 2 angry"))
    voice "ch5.2_g_001"
    g "…W-we're going too, of course! What else would we do, Montmorency?"
    # JA[1508]: ……い、行くさ。 / 行くに決まってるだろう？ / モンモランシー。
    # [lay3 hide]
    $ show_sprites(("g 2 angry"))
    # [lay4 hide]
    $ show_sprites(None)
    # [lay2 +506 → si 2 sad]
    $ show_sprites(("si 2 sad"))
    voice "ch5.2_si_005"
    si "W-what should I do?"
    # JA[14776]: わ、わたしはどうしましょう？
    # [lay2 x=-96]
    # [lay5 +390 → s 1]
    $ show_sprites(("si 2 sad", "s 1"))
    voice "ch5.2_s_011"
    s "Hmm, I can't leave you alone in your room either. Let's all go, then."
    # JA[11627]: うーん、部屋で１人ってわけにもいかないし、 / みんなで行こうか。
    # [lay2 +500 → si 2]
    $ show_sprites(("si 2", "s 1"))
    voice "ch5.2_si_006"
    si "Yes, Saito-san.{#ch5_2_v14777}"
    # JA[14777]: はい、サイトさん。
    # [lay2 hide]
    $ show_sprites(("s 1"))
    # [lay5 hide]
    $ show_sprites(None)
    # [lay7 +963 → ha 2]
    $ show_sprites(("ha 2"))
    voice "ch5.2_ha_009"
    ha "Thank you, everyone."
    # JA[2351]: みなさん。 / ありがとうございます。
    # [lay7 hide]
    $ show_sprites(None)
    # [lay7 +962 → ha 2]
    $ show_sprites(("ha 2"))
    # [lay1 +310 → l 1 shy]
    $ show_sprites(("l 1 shy", "ha 2"))
    voice "ch5.2_l_006"
    l "D-don't think I'm doing this for you, Haruna! I just want to get it over with."
    # JA[6197]: べ、べつにハルナのためじゃないんだからね。 / 面倒なことは早く済ませたいだけよ。
    stop se1
    stop music fadeout 1.0
    # [lay1 hide]
    $ show_sprites(("ha 2"))
    # [lay7 hide]
    $ show_sprites(None)
    # [BG hide]
    $ fade_fx("black")

    # ==== SCENE 290 ====
    # [RESET      reset()] — сброс сцены: спрайты скрываются

    # [BG +52 → theatre_entrance_night]
    $ fade_fx("theatre_entrance_night", new_music="t27")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay5 +390 → s 1]
    $ show_sprites(("s 1"))
    voice "ch5.2_s_012"
    s "Now that we're at the theater, what do we do?"
    # JA[11628]: さて、劇場の前に来たわけだけど、どうしよう？
    # [lay5 x=224]
    # [lay6 +676 → k 1]
    $ show_sprites(("k 1", "s 1"))
    voice "ch5.2_k_007"
    k "Let's use the front door. We're not doing anything wrong, are we?"
    # JA[3252]: 正面から行きましょう。 / 別にやましいことをするわけじゃないん / でしょ？
    th "True, but I bet the door's locked…{#ch5_2_th_005}"
    # JA: （そりゃそうなんだけど、 / 　鍵が開かないと思うんだけど……）

    # ---- 【選択肢】 ----
    menu:
        "Ask Kirche for advice.":
            # JA: キュルケに相談する
            # ==== SCENE 291 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +390 → s 1]
            $ show_sprites(("s 1"))
            # [lay6 +676 → k 1]
            $ show_sprites(("k 1", "s 1"))

            # [BG +52 → theatre_entrance_night]
            $ fade_fx("theatre_entrance_night", new_music="t27")
            # [lay5 +429 → s 3 sad]
            $ show_sprites(("k 1", "s 3 sad"))
            voice "ch5.2_s_013"
            s "Kirche, what about the door? It's bound to be locked."
            # JA[11629]: キュルケ、鍵はどうする？ / 当然かかってるよな。
            # [lay6 +678 → k 1 happy]
            $ show_sprites(("k 1 happy", "s 3 sad"))
            voice "ch5.2_k_008"
            k "With an unlocking spell, of course."
            # JA[3253]: 開錠の魔法で開けるに決まってるじゃない。
            $ update_sympathy(10, char_key="kirche")
            $ tndl(-30)
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("k 1 happy", "s 1 sad"))
            voice "ch5.2_s_014"
            s "…{#dots}"
            # JA[11630]: ……。
            # [lay5 hide]
            $ show_sprites(("k 1 happy"))
            # [lay4 +561 → g 1 sad]
            $ show_sprites(("k 1 happy", "g 1 sad"))
            voice "ch5.2_g_002"
            g "But doesn't that make it breaking and entering?"
            # JA[1509]: それって、不法侵入になるんじゃないのか？
            # [lay6 +676 → k 1]
            $ show_sprites(("k 1", "g 1 sad"))
            voice "ch5.2_k_009"
            k "We're not here to steal anything. Don't be so fussy."
            # JA[3254]: 別に物取りってわけじゃないんだから、 / 細かいことは言わないの。
            # [lay4 hide]
            $ show_sprites(("k 1"))
            # [lay5 +429 → s 3 sad]
            $ show_sprites(("k 1", "s 3 sad"))
            voice "ch5.2_s_015"
            s "Well, we are here to take something, in a way."
            # JA[11631]: いや、ある意味物取りに来たわけなんだけど。
            # [lay6 hide]
            $ show_sprites(("s 3 sad"))
            # [lay5 hide]
            $ show_sprites(None)
        "Give it up.":
            # JA: あきらめる
            # ==== SCENE 292 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay5 +390 → s 1]
            $ show_sprites(("s 1"))
            # [lay6 +676 → k 1]
            $ show_sprites(("k 1", "s 1"))

            # [BG +52 → theatre_entrance_night]
            $ fade_fx("theatre_entrance_night", new_music="t27")
            # [lay5 +429 → s 3 sad]
            $ show_sprites(("k 1", "s 3 sad"))
            voice "ch5.2_s_016"
            s "Haruna, why don't we call it a day?"
            # JA[11632]: 春奈。 / 今日はあきらめるってどうだ？
            # [lay6 hide]
            $ show_sprites(("s 3 sad"))
            # [lay7 +968 → ha 2 sad]
            $ show_sprites(("ha 2 sad", "s 3 sad"))
            voice "ch5.2_ha_010"
            ha "Hiraga-kun, how can you say that? I know it's dangerous, but I can't just give up…"
            # JA[2352]: 平賀くん、ひどいよ。 / 確かに危険なのは分かるけど、 / 簡単にあきらめられるはずがない……。
            $ update_sympathy(-10, char_key="haruna")
            $ tndl(30)
            # [lay7 hide]
            $ show_sprites(("s 3 sad"))
            # [lay6 +678 → k 1 happy]
            $ show_sprites(("k 1 happy", "s 3 sad"))
            voice "ch5.2_k_010"
            k "Oh, Darling. I'll open it for you with an unlocking spell."
            # JA[3255]: もう、ダーリン。 / 開錠の魔法で開けてあげるわ。
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("k 1 happy", "s 1 sad"))
            voice "ch5.2_s_017"
            s "No, that's illegal…"
            # JA[11633]: いや、それって違法……。
            # [lay6 +676 → k 1]
            $ show_sprites(("k 1", "s 1 sad"))
            voice "ch5.2_k_011"
            k "We'll cross that bridge when we come to it."
            # JA[3256]: なるようになるわよ。
            # [lay6 hide]
            $ show_sprites(("s 1 sad"))
            # [lay5 hide]
            $ show_sprites(None)
        "Break the door down.":
            # JA: 扉を破壊する
            # ==== SCENE 293 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay6 +676 → k 1]
            $ show_sprites(("k 1"))
            # [lay5 +390 → s 1]
            $ show_sprites(("k 1", "s 1"))

            # [BG +52 → theatre_entrance_night]
            $ fade_fx("theatre_entrance_night", new_music="t27", sprites=("k 1", "s 1",))
            # [lay5 +390 → s 1]
            voice "ch5.2_s_018"
            s "Derf, can you smash that door down?"
            # JA[11634]: デルフ。 / あの扉、ぶちやぶれるか？
            # [lay19 +942 → d 1 happy]
            $ show_sprites(("k 1", "d 1 happy", "s 1"))
            voice "ch5.2_d_001"
            d "Reckon we could. Depends on how good your swing is, partner."
            # JA[1306]: まぁ、なんとかなるんじゃねーの？ / 相棒の腕次第だろうけどな。
            # [lay19 hide]
            $ show_sprites(("k 1", "s 1"))
            # [lay5 hide]
            $ show_sprites(("k 1"))
            # [lay6 hide]
            $ show_sprites(None)
            # [lay1 +302 → l 1]
            $ show_sprites(("l 1"))
            voice "ch5.2_l_007"
            l "…There's no need for that. An unlocking spell will do, right?"
            # JA[6198]: ……そんなことしなくてもいいわ。 / 開錠の魔法で開ければいいんでしょ？
            # [lay1 x=-96]
            # [lay3 +852 → m 1]
            $ show_sprites(("l 1", "m 1"))
            voice "ch5.2_m_004"
            m "Oh? Since when can you cast an unlocking spell, Louise?"
            # JA[4076]: あら、ルイズって開錠の魔法を使えたのかしら？
            # [lay1 +306 → l 1 angry]
            $ show_sprites(("l 1 angry", "m 1"))
            voice "ch5.2_l_008"
            l "I can use it now!"
            # JA[6199]: 使えるようになったの！
            # [lay3 hide]
            $ show_sprites(("l 1 angry"))
            # [lay6 +678 → k 1 happy]
            $ show_sprites(("l 1 angry", "k 1 happy"))
            voice "ch5.2_k_012"
            k "Now, now. Louise the Zero would probably blow the door off its hinges. Let me do it."
            # JA[3257]: まぁまぁ。 / ゼロのルイズじゃ、扉を破壊しそうだから、 / わたしが開けてあげるわ。
            # [lay1 +308 → l 1 sad]
            $ show_sprites(("l 1 sad", "k 1 happy"))
            voice "ch5.2_l_009"
            l "…{#dots}"
            # JA[6200]: ……。
            # [lay1 hide]
            $ show_sprites(("k 1 happy"))
            # [lay6 hide]
            $ show_sprites(None)

    # ==== SCENE 294 (переход после вариантов) ====
    # [if         if(isJump())] — не портируется
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)

    # [BG +52 → theatre_entrance_night]
    $ fade_fx("theatre_entrance_night", new_music="t27")
    # [lay0 +593 → t 1 angry]
    $ show_sprites(("t 1 angry"))
    voice "ch5.2_t_001"
    t "…Quietly."
    # JA[15575]: ……静かに。
    # [lay0 hide]
    $ show_sprites(None)
    # [lay6 +678 → k 1 happy]
    $ show_sprites(("k 1 happy"))
    voice "ch5.2_k_013"
    k "All right, all right. Unlock!"
    # JA[3258]: はいはい。 / 開錠っと。
    # [lay6 x=-96]
    # [lay5 +425 → s 3 happy]
    $ show_sprites(("k 1 happy", "s 3 happy"))
    voice "ch5.2_s_019"
    s "Thanks, Kirche…"
    # JA[11635]: サンキュ！ / キュルケ……。
    # [lay6 hide]
    $ show_sprites(("s 3 happy"))
    # [lay5 hide]
    $ show_sprites(None)
    # [lay1 +309 → l 1 sad]
    $ show_sprites(("l 1 sad"))
    voice "ch5.2_l_010"
    l "Hmph. Even I could've done that…"
    # JA[6201]: むぅ、わたしだってそれぐらい……。
    stop se1
    stop music fadeout 1.0
    # [lay1 hide]
    $ show_sprites(None)
    # [BG hide]
    $ fade_fx("black")

    # ==== SCENE 295 ====
    # [RESET      reset()] — сброс сцены: спрайты скрываются

    # [BG +54 → theatre_inside]
    $ fade_fx("theatre_inside", new_music="t22")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay1 +303 → l 1]
    $ show_sprites(("l 1"))

    voice "ch5.2_l_011"
    l "The stage is still lit. And I can hear voices."
    # JA[6202]: 舞台は明かりがついたままよ。 / それに声が聞こえるわ。
    voice "ch5.2_w_001"
    w "…Ah, my beloved, how deeply I have loved you!"
    # JA[15896]: ……ああ、愛しい人よ。 / 僕がどれほどきみを愛したことか。
    # [lay1 hide]
    $ show_sprites(None)
    # [lay1 +302 → l 1]
    $ show_sprites(("l 1"))
    # [lay5 +390 → s 1]
    $ show_sprites(("l 1", "s 1"))
    th "Are they rehearsing a play?{#ch5_2_th_006}"
    # JA: （芝居の練習をしてるのか？）
    # [lay20 hide]
    # [lay5 hide]
    $ show_sprites(("l 1"))
    # [lay1 hide]
    $ show_sprites(None)
    # [BG hide] — поглощается переходом на CG
    # [EVENT_CG +131 → cat]
    $ fade_fx("cat", type="cg")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    voice "ch5.2_w_002"
    w "…Love blinds us all and drives us mad. Every young lord who whispered words of love to you met his ruin trying to solve your riddle."
    # JA[15897]: ……愛は誰もを盲目にし狂わせる。 / きみに愛を囁いた貴公子達は、きみの謎かけに / 答えようとしてみな破滅していった。
    voice "ch5.2_w_003"
    w "But never again shall I mock their folly… For I, too, staked my kingdom on you, and brought it to ruin!"
    # JA[15898]: だが、僕はもうその愚を笑うことはすまい。 / ……僕自身もきみのためにこの王国を賭け、 / そして滅ぼしたからだ！
    voice "ch5.2_w_004"
    w "…The castle is about to fall. Leave now."
    # JA[15899]: ……さあ、城が落ちる。 / 去りたまえ。
    voice "ch5.2_w_005"
    w "The besiegers will hail you as their new queen!"
    # JA[15900]: あの寄せ手の兵どもは、きみを新しい女王 / として歓喜の声で迎えるだろう！
    voice "ch5.2_w_006"
    w "…Ah, my beloved, I shall have no regrets."
    # JA[15901]: ……ああ愛しい人。 / だが、後悔はすまい。
    voice "ch5.2_w_007"
    w "Loving you was worth the price. If only… just once…"
    # JA[15902]: きみへの愛にはそれだけの価値があった。 / ただ、願わくば……ただ一度……。
    voice "ch5.2_w_008"
    w "I could hear a word of love from your lips…"
    # JA[15903]: あなたの口唇に愛の言葉を……。
    play sound sfx_0055
    $ ps2_wait_se0()
    voice "ch5.2_s_020"
    s "…Oops, busted."
    # JA[11636]: ……うわっ、しまった。
    # [EVENT_CG +132 → cat_2]
    $ fade_fx("cat_2", type="cg")
    voice "ch5.2_w_009"
    w "Who's there?! Oh, it's you, from this afternoon…"
    # JA[15904]: 誰だ！ / って、きみ達は昼間の……。
    voice "ch5.2_ha_011"
    ha "I-I'm sorry. We didn't mean to peek…"
    # JA[2353]: ご、ごめんなさい。 / 覗くつもりは……。
    # [lay20 hide]
    # [lay5 hide]
    # [lay7 hide]
    # [BG hide]
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    # [EVENT_CG hide] — поглощается переходом на фон
    # [BG +54 → theatre_inside]
    $ dissolve_fx("theatre_inside", duration=1.0, hide=True, window_hide=True)
    # [TRANS   trans("crossfade", 1000)] — переход выполняется dissolve_fx
    # [lay20 +1065 → w 1 angry]
    $ show_sprites(("w 1 angry"))
    voice "ch5.2_w_010"
    w "Perhaps you didn't mean to spy on me. But how do you propose to apologize for sneaking in?"
    # JA[15905]: 覗くつもりはないようだが、 / 忍び込んできたことについては / どう謝罪するつもりなんだ？
    # [lay20 x=-96]
    # [lay7 +966 → ha 2 angry]
    $ show_sprites(("w 1 angry", "ha 2 angry"))
    voice "ch5.2_ha_012"
    ha "Um, please don't blame Louise-san and the others. I begged them to come. I needed to speak to Weatherby-san…"
    # JA[2354]: あの、ルイズさん達が悪いのではありません。 / 私が無理やりお願いしたんです。 / ウェザリーさんに用があったので……。
    voice "ch5.2_w_011"
    w "I see. I doubt it was urgent enough to warrant creeping in like thieves. What do you want at this hour?"
    # JA[15906]: なるほど、盗賊の真似事をするほどの / 緊急の用事があるとは思えませんが、 / こんな夜更けに何の御用で？

    # ---- 【選択肢】 ----
    menu:
        "We came to talk about it again.":
            # JA: もう一度相談に来た
            # ==== SCENE 296 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay20 +1065 → w 1 angry]
            $ show_sprites(("w 1 angry"))
            # [lay7 +966 → ha 2 angry]
            $ show_sprites(("w 1 angry", "ha 2 angry"))

            # [BG +54 → theatre_inside]
            $ fade_fx("theatre_inside", new_music="t22")
            # [lay7 hide]
            $ show_sprites(("w 1 angry"))
            # [lay5 +390 → s 1]
            $ show_sprites(("w 1 angry", "s 1"))
            voice "ch5.2_s_021"
            s "We came to talk about the bag again."
            # JA[11637]: バッグの件でもう一度相談に来たんだ。
            # [lay20 +1067 → w 1 sad]
            $ show_sprites(("w 1 sad", "s 1"))
            voice "ch5.2_w_012"
            w "You really don't know when to give up, do you?"
            # JA[15907]: きみ達も懲りないな。
        "W-we left something here.{#ch5_2_c297}":
            # JA: わ、忘れ物を捜しに来た
            # ==== SCENE 297 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay20 +1065 → w 1 angry]
            $ show_sprites(("w 1 angry"))
            # [lay7 +966 → ha 2 angry]
            $ show_sprites(("w 1 angry", "ha 2 angry"))

            # [BG +54 → theatre_inside]
            $ fade_fx("theatre_inside", new_music="t22")
            # [lay7 hide]
            $ show_sprites(("w 1 angry"))
            # [lay5 +396 → s 1 sad]
            $ show_sprites(("w 1 angry", "s 1 sad"))
            voice "ch5.2_s_022"
            s "W-we're looking for something we left behind.{#ch5_2_v11638}"
            # JA[11638]: わ、忘れ物を捜しに来た。
            # [lay20 +1067 → w 1 sad]
            $ show_sprites(("w 1 sad", "s 1 sad"))
            voice "ch5.2_w_013"
            w "…Something you left behind, you say?"
            # JA[15908]: ……忘れ物……ね？
            # [lay20 +1061 → w 1]
            $ show_sprites(("w 1", "s 1 sad"))
            voice "ch5.2_w_014"
            w "If you mean that bag, you've certainly come to the wrong place…"
            # JA[15909]: まさか、あのバッグのことを / 言ってるんだったら、お門違いも / いいところなんだけど……。
        "I-I refuse to answer!":
            # JA: も、黙秘する
            # ==== SCENE 298 ====
            # [if         if(isJump())] — не портируется
            # [RESET      reset()] — сброс сцены: спрайты скрываются
            $ show_sprites(None)
            # [lay20 +1065 → w 1 angry]
            $ show_sprites(("w 1 angry"))
            # [lay7 +966 → ha 2 angry]
            $ show_sprites(("w 1 angry", "ha 2 angry"))

            # [BG +54 → theatre_inside]
            $ fade_fx("theatre_inside", new_music="t22")
            # [lay7 hide]
            $ show_sprites(("w 1 angry"))
            # [lay5 +394 → s 1 angry]
            $ show_sprites(("w 1 angry", "s 1 angry"))
            voice "ch5.2_s_023"
            s "…I-I refuse to answer!"
            # JA[11639]: ……も、黙秘する！
            # [lay20 +1065 → w 1 angry]
            voice "ch5.2_w_015"
            w "Very well. Then I'll have to lock you up."
            # JA[15910]: そうか、じゃあ監禁だな。
            # [lay5 +429 → s 3 sad]
            $ show_sprites(("w 1 angry", "s 3 sad"))
            voice "ch5.2_s_024"
            s "L-lock us up?! You have a cell in a theater?!"
            # JA[11640]: か、監禁？ / そんなのが劇場にあるのかよ。
            # [lay20 +1061 → w 1]
            $ show_sprites(("w 1", "s 3 sad"))
            voice "ch5.2_w_016"
            w "…I'm joking."
            # JA[15911]: ……冗談よ。

    # ==== SCENE 299 (переход после вариантов) ====
    # [if         if(isJump())] — не портируется
    # [RESET      reset()] — сброс сцены: спрайты скрываются
    $ show_sprites(None)
    # [lay20 +1067 → w 1 sad]
    $ show_sprites(("w 1 sad"))
    # [lay5 +390 → s 1]
    $ show_sprites(("w 1 sad", "s 1"))

    # [BG +54 → theatre_inside]
    $ fade_fx("theatre_inside", new_music="t22")
    # [lay20 +1065 → w 1 angry]
    $ show_sprites(("w 1 angry", "s 1"))
    voice "ch5.2_w_017"
    w "I told you this afternoon, didn't I? That bag is mine."
    # JA[15912]: 昼も言ったはずだ。 / このバッグについてはわたしのものだと。
    # [lay5 hide]
    $ show_sprites(("w 1 angry"))
    # [lay7 +966 → ha 2 angry]
    $ show_sprites(("w 1 angry", "ha 2 angry"))
    voice "ch5.2_ha_013"
    ha "Weatherby-san, could you let me see the bag for just a moment? I can prove it's mine."
    # JA[2355]: ウェザリーさん。 / バッグを少しだけ、見せてくれませんか？ / 私のものだと証明できます。
    # [lay20 +1061 → w 1]
    $ show_sprites(("w 1", "ha 2 angry"))
    voice "ch5.2_w_018"
    w "Hm? That's interesting. If you're that certain, I could show it to you."
    # JA[15913]: ふーん？ / それは面白い。 / そこまで言い切るのなら見せてあげてもいい。
    # [lay20 +1067 → w 1 sad]
    $ show_sprites(("w 1 sad", "ha 2 angry"))
    voice "ch5.2_w_019"
    w "But…{#ch5_2_v15914}"
    # JA[15914]: ただし……。
    # [lay7 hide]
    $ show_sprites(("w 1 sad"))
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("w 1 sad", "s 1 sad"))
    voice "ch5.2_s_025"
    s "But?{#ch5_2_v11641}"
    # JA[11641]: ただし？
    # [lay20 +1061 → w 1]
    $ show_sprites(("w 1", "s 1 sad"))
    voice "ch5.2_w_020"
    w "You can't expect me to do it for nothing. That's how bargaining works."
    # JA[15915]: タダ…というわけには行かないだろ？ / それが交渉ってもんだ。
    # [lay20 hide]
    $ show_sprites(("s 1 sad"))
    # [lay1 +306 → l 1 angry]
    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch5.2_l_012"
    l "Why all the fuss? We're only asking you to show us the bag!"
    # JA[6203]: 見せるだけなのになんで、 / そんなにえらそうなのよ。 / いいじゃないバッグを見せてくれるくらい。
    # [lay5 +394 → s 1 angry]
    $ show_sprites(("l 1 angry", "s 1 angry"))
    voice "ch5.2_s_026"
    s "Y-you idiot, calm down! Louise, we're supposed to be asking her nicely!"
    # JA[11642]: バ、バカ、興奮するんじゃねーよ。 / ルイズ、ここは頭を下げるところだろ？
    # [lay1 +308 → l 1 sad]
    $ show_sprites(("l 1 sad", "s 1 angry"))
    voice "ch5.2_l_013"
    l "But…{#ch5_2_v6204}"
    # JA[6204]: だって……。
    # [lay1 hide]
    $ show_sprites(("s 1 angry"))
    # [lay20 +1061 → w 1]
    $ show_sprites(("w 1", "s 1 angry"))
    voice "ch5.2_w_021"
    w "Then here's my offer. Just one condition!"
    # JA[15916]: なら、こうしよう。 / ひとつ条件がある！
    # [lay5 +390 → s 1]
    $ show_sprites(("w 1", "s 1"))
    voice "ch5.2_s_027"
    s "A condition?"
    # JA[11643]: 条件？
    voice "ch5.2_w_022"
    w "It's simple. I want you to help me stage the play I was rehearsing just now."
    # JA[15917]: 簡単なことだ。 / キミ達に舞台の手伝いをしてほしい。 / 内容はさっきの演目だ。
    voice "ch5.2_w_023"
    w "Seeing you gave me an idea. Help me out and I'll show you the bag."
    # JA[15918]: キミ達を見て、インスピレーションが / ひらめいた。 / それなら、バッグを見せてやってもいい。
    # [lay5 hide]
    $ show_sprites(("w 1"))
    # [lay1 +306 → l 1 angry]
    $ show_sprites(("w 1", "l 1 angry"))
    voice "ch5.2_l_014"
    l "W-what are you saying? We're nobility. There's no way we could do that."
    # JA[6205]: な、何言ってるの？ / 貴族なのよ、わたし達。 / そんなことできるはずないでしょ？
    # [lay1 hide]
    $ show_sprites(("w 1"))
    # [lay7 +966 → ha 2 angry]
    $ show_sprites(("w 1", "ha 2 angry"))
    voice "ch5.2_ha_014"
    ha "I'll do it."
    # JA[2356]: やります。
    voice "ch5.2_w_024"
    w "Oh, will you now?"
    # JA[15919]: ほぅ。
    voice "ch5.2_ha_015"
    ha "If we help you, you'll show me the bag, right? I'll do it. Please let me help."
    # JA[2357]: 手伝いをすればバッグを見せてくれるんですね。 / やります。 / やらせてください。
    # [lay7 hide]
    $ show_sprites(("w 1"))
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("w 1", "s 3 sad"))
    voice "ch5.2_s_028"
    s "Haruna…"
    # JA[11644]: 春奈……。
    # [lay20 hide]
    $ show_sprites(("s 3 sad"))
    # [lay1 +306 → l 1 angry]
    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch5.2_l_015"
    l "Hey, don't drag us into this without asking!"
    # JA[6206]: ちょっと、勝手に人を巻き込まないでよ！
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch5.2_s_029"
    s "Louise, I'm asking you too. It's the only way."
    # JA[11645]: ルイズ、俺からも頼む。 / これしかないんだ。
    # [lay1 hide]
    $ show_sprites(("s 1 sad"))
    # [lay6 +676 → k 1]
    $ show_sprites(("k 1", "s 1 sad"))
    voice "ch5.2_k_014"
    k "Well, if you insist, Darling, I don't mind…"
    # JA[3259]: まぁ、ダーリンがそういうなら、 / わたしはいいけど……。
    # [lay5 hide]
    $ show_sprites(("k 1"))
    # [lay0 +588 → t 1]
    $ show_sprites(("k 1", "t 1"))
    voice "ch5.2_t_002"
    t "Same here."
    # JA[15576]: 右に同じ。
    # [lay0 hide]
    $ show_sprites(("k 1"))
    # [lay6 hide]
    $ show_sprites(None)
    # [lay1 +307 → l 1 angry]
    $ show_sprites(("l 1 angry"))
    voice "ch5.2_l_016"
    l "Fine, do as you please!"
    # JA[6207]: もう、勝手にしなさい！
    # [lay1 hide]
    $ show_sprites(None)
    # [lay20 +1061 → w 1]
    $ show_sprites(("w 1"))
    voice "ch5.2_w_025"
    w "Then we have a deal."
    # JA[15920]: なら、交渉成立だ。
    # [lay20 +1065 → w 1 angry]
    $ show_sprites(("w 1 angry"))
    voice "ch5.2_w_026"
    w "I once held a noble title myself, you know. So don't tell me it can't be done."
    # JA[15921]: ちなみにわたしは過去、貴族の名を / 持っていた者だ。 / できないとは言わせないぞ。
    # [lay20 x=-96]
    # [lay7 +962 → ha 2]
    $ show_sprites(("w 1 angry", "ha 2"))
    voice "ch5.2_ha_016"
    ha "That play you were rehearsing…"
    # JA[2358]: さっきの演目……。
    # [lay20 +1061 → w 1]
    $ show_sprites(("w 1", "ha 2"))
    voice "ch5.2_w_027"
    w "It's our next production. I've been working on it under the title 'The Maiden of the Twin Moons'."
    # JA[15922]: 『双月天女』っていう、次のお芝居の演目として / まとめていたものだ。
    voice "ch5.2_w_028"
    w "…It's the tale of a kingdom, a princess at the mercy of fate, and the young lords whose love for her brings them to ruin."
    # JA[15923]: ……運命に翻弄される王族の少女と、 / 彼女に恋をし破滅していく貴公子達との / 国家の物語。
    voice "ch5.2_w_029"
    w "Wouldn't that suit the times we live in?"
    # JA[15924]: こんなご時世にお似合いでしょう？
    # [lay7 hide]
    $ show_sprites(("w 1"))
    # [lay1 +306 → l 1 angry]
    $ show_sprites(("w 1", "l 1 angry"))
    voice "ch5.2_l_017"
    l "How improper."
    # JA[6208]: 不謹慎だわ。
    # [lay20 +1067 → w 1 sad]
    $ show_sprites(("w 1 sad", "l 1 angry"))
    voice "ch5.2_w_030"
    w "…Improper? Nobles giving up their rank for love. What could captivate an audience more than that?"
    # JA[15925]: ……不謹慎？ / 貴族が身分を捨てて己の恋に生きる。 / これほど民衆の興味を引ける題材もないだろ？
    # [lay1 hide]
    $ show_sprites(("w 1 sad"))
    # [lay5 +390 → s 1]
    $ show_sprites(("w 1 sad", "s 1"))
    voice "ch5.2_s_030"
    s "…So when you say help out, do you mean working on the sets and stuff?"
    # JA[11646]: ……ところで、舞台の手伝いって / 大道具とかをすればいいのか？
    # [lay20 +1061 → w 1]
    $ show_sprites(("w 1", "s 1"))
    voice "ch5.2_w_031"
    w "No, I want you to act in it too."
    # JA[15926]: いや、役者としても舞台に立ってもらう。
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("w 1", "s 3 sad"))
    voice "ch5.2_s_031"
    s "…What?!"
    # JA[11647]: ……えっ！
    # [lay5 hide]
    $ show_sprites(("w 1"))
    # [lay1 +308 → l 1 sad]
    $ show_sprites(("w 1", "l 1 sad"))
    voice "ch5.2_l_018"
    l "…Hey, wait!"
    # JA[6209]: ……え、ちょっと！
    th "Wait a minute… What have we gotten ourselves into? Can we really pull off a play?{#ch5_2_th_007}"
    # JA: （おいおい……。 / 　なんだかとんでもないことになったぞ。 / 　できるのか、舞台なんて）
    # [lay1 hide]
    $ show_sprites(("w 1"))
    # [lay7 +968 → ha 2 sad]
    $ show_sprites(("w 1", "ha 2 sad"))
    ha "…{#dots}"
    # JA: ……。
    # [lay7 +962 → ha 2]
    $ show_sprites(("w 1", "ha 2"))
    voice "ch5.2_ha_017"
    ha "…Um, Weatherby-san? Have we met somewhere before?"
    # JA[2359]: ……あの、ウェザリーさん？ / どこかでお会いしたことありませんか？
    voice "ch5.2_w_032"
    w "I'm an actress, after all. You may well have seen me somewhere."
    # JA[15927]: こういう役者商売だからね。 / 見かけたこともあるんじゃない？
    # [lay7 +968 → ha 2 sad]
    $ show_sprites(("w 1", "ha 2 sad"))
    voice "ch5.2_ha_018"
    ha "Oh… So that's it."
    # JA[2360]: そう……、ですか。
    stop se1
    stop music fadeout 1.0
    # [lay20 hide]
    $ show_sprites(("ha 2 sad"))
    # [lay7 hide]
    $ show_sprites(None)
    # [lay5 hide]
    # [BG hide]
    $ fade_fx("black")

    # [移動] → next(300): сцена 300 — часть 3 главы 5
    jump ch5_3
    return
