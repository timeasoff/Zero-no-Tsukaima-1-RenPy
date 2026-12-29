# Глава 4, часть 6 (сцены 261–268 + даты 1084–1103): финал основной линии
# (бой с Акиной, разговор с Анриеттой) и четыре маршрута дат.
# Источник: ps2_source/chapters/chapter_05_トリスタニアの危機.txt
#   (SCENE 261–268, 1084–1103). Точные аргументы:
#   ps2_source/events_full/chapter_05_トリスタニアの危機.txt.
# Скелет собран генератором tools/gen_ch4_6_script.py (EN — tools/ch4_6_en.py,
#   RU — tools/ch4_6_ru.py), поэтому порядок реплик, голоса, спрайты и
#   события совпадают с источником дословно.
#
# Сцены 265–268 — «мосты» с мыслями Саито перед каждой датой. В PS2 система
#   дат прыгает прямо в 1084/1089/1094/1099 (dateDone → next(info.next)),
#   поэтому 265–268 не проигрываются: их текст перенесён в th в начале
#   соответствующей даты (ACCEPTABLE ADAPTATION — см. reports/ch4/6.md).
#   Сцена 1063 (CG+199) — мёртвая, не портируется.
#   Сцена 269 (конец дат) — принадлежит главе 5, не портируется.
#
# Голоса: ch4.6_<spk>_<NNN> — новая группа части 6, нумерация с 001 по
#   говорящему, порядок порта (261 → 262 → 263 → 264 → 1084 → 1085–1088 →
#   1089–1093 → 1094–1098 → 1099–1103):
#   s ×112, l ×49, h ×34, si ×29, ha ×28, d ×14, ak ×4 — всего 270.
#   Мысли (th, без голоса) — 19, пункты меню — 12.
#
# Не портируются: battle() (система боя не реализована), SE (se0 +63/+65/+72,
#   se1 stop), vibrate, msgon/msgoff, waitAction, sync, point x=/y=,
#   CREATE. COFFEE → pause(1.0).
# Фоны/CG: royal_reception_room_night, royal_hallway_night, royal_room_night — имена пусты в image_id_map ();
# ak_appear_evening, l_read, l_read_2, l_read_3 — CG без имён (id(K)).
#   town_square_evening, library_night, sky_night, white — имена заполнены.
# Спрайты: id → имя по references/sprite_id_map.csv; PROVISIONAL:
#   420 = s 5 shy, 471 = s 8 angry, 552 = si 6 shy, 764 = h 1, 766 = h 1 happy,
#   770 = h 1 sad, 786 = h 3, 788 = h 3 happy, 792 = h 3 sad.
#   [471 в ch4_5 показан как "s 4 angry" — не соответствует биекции блоков
#    спрайтов (434 = единственный s 4); см. отчёт части 6 и журнал.]
#   [SCENEDAT 768 = h 1 angry, 770 = h 1 sad.]
#   Спрайты Акины (lay21 +1028/+1032) в игре отсутствуют — не показываются.
#
# Меню дат: три опции (Луиза/Сиеста/Харуна) повторяют EN главы 1
#   ("Go on a date with ..."), их переводы уже есть в tl (повтор old запрещён —
#   E11); добавлена только Henrietta.
#
# Файл сгенерирован tools/gen_ch4_6_script.py — правки вносить в него
#   и в tools/ch4_6_en.py, затем перегенерировать.


label ch4_6:

    # ==== SCENE 261 ====
    # [BG +59 → town_square_evening]
    $ fade_fx("town_square_evening", new_music="t27")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay5 +405 → s 2 angry]
    $ show_sprites(("s 2 angry"))
    voice "ch4.6_s_001"
    s "Damn it… Where'd they go? I can't see them anywhere."
    # JA[11557]: くそっ……。 / どこにいるんだ？ / どこにもいねぇぞ。
    # [lay5 x=224]
    # [lay19 +940 → d 1]
    $ show_sprites(("d 1", "s 2 angry"))
    voice "ch4.6_d_001"
    d "Guess we'd better head for the blast site first, huh?"
    # JA[1295]: とりあえず、爆発があったところへ / 行ってみるしかねぇなぁ？
    # [lay19 hide]
    $ show_sprites(("s 2 angry"))
    # [lay1 +339 → l 3 angry]
    $ show_sprites(("l 3 angry", "s 2 angry"))
    voice "ch4.6_l_001"
    l "…Saito, I said you're going the wrong way! Don't just run off in some random direction! Hah… haah…"
    # JA[6136]: ……サイト、そっちじゃないってばっ！ / 勝手に変な方向に突っ走らないでよっ！ / はあっ、はあっ……。
    # [lay5 +440 → s 4 sad]
    $ show_sprites(("l 3 angry", "s 4 sad"))
    voice "ch4.6_s_002"
    s "I thought she'd run off over this way, though."
    # JA[11558]: こっちの方に走り去ったと思ったんだけどなぁ。
    stop music fadeout 1.0
    pause(1.0)
    $ play_bgm("t17", fadein=1.0, restart=True)
    voice "ch4.6_ak_001"
    unk_ak "Hahaha… Seriously, I can't help but admire how dedicated you two are to your work."
    # JA[57]: ははははっ……。 / まったく、君達の仕事熱心さには / 頭がさがるよ。
    # [lay19 +940 → d 1]
    $ show_sprites(("l 3 angry", "d 1", "s 4 sad"))
    voice "ch4.6_d_002"
    d "Partner, she's on the roof."
    # JA[1296]: 相棒、屋根の上にいるぜ。
    # [lay21 hide]
    # [lay19 hide]
    $ show_sprites(("l 3 angry", "s 4 sad"))
    # [lay1 hide]
    $ show_sprites(("s 4 sad"))
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide] — поглощается переходом на CG
    # [EVENT_CG +102 → ak_appear_evening]
    $ fade_fx("ak_appear_evening", type="cg")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    voice "ch4.6_s_003"
    s "What!"
    # JA[11559]: 何！
    voice "ch4.6_l_002"
    l "There she is!! It's all her fault I had to…!!"
    # JA[6137]: いたわっ！！ / アイツのお陰で、わたしはぁ！！
    voice "ch4.6_d_003"
    d "Watch it, you two. She's a lot better than she looks. Dismiss her as just some little girl and it'll cost you your lives."
    # JA[1297]: 気をつけな、お二人さん。 / ヤツは見かけに反してかなりの手練れだ。 / オンナ子供となめてかかっちゃ、命がない。
    voice "ch4.6_s_004"
    s "Yeah, I can believe that."
    # JA[11560]: ああ、それはなんとなく分かる。
    voice "ch4.6_l_003"
    l "O-of course!"
    # JA[6138]: も……もちろんよっ。
    # [lay19 hide]
    # [lay1 hide]
    # [lay5 hide]
    # [BG hide]
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    # [EVENT_CG hide] — поглощается переходом на фон
    # [BG +59 → town_square_evening]
    $ dissolve_fx("town_square_evening", duration=1.0, hide=True, window_hide=True)
    # [TRANS   trans("crossfade", 1000)] — переход выполняется dissolve_fx
    # [lay5 +405 → s 2 angry]
    $ show_sprites(("s 2 angry"))
    # [lay1 +308 → l 1 sad]
    $ show_sprites(("l 1 sad", "s 2 angry"))
    voice "ch4.6_s_005"
    s "…Are you scared, Louise?"
    # JA[11561]: ……怖いか、ルイズ？
    voice "ch4.6_l_004"
    l "…Mm. …I'm fine."
    # JA[6139]: ……ん。 / ……平気。
    # [lay1 +302 → l 1]
    $ show_sprites(("l 1", "s 2 angry"))
    voice "ch4.6_l_005"
    l "As long as you… As long as you protect me, Saito, I'll be fine."
    # JA[6140]: サイトが……。 / ちゃんと守ってくれるなら平気。
    # [lay5 +405 → s 2 angry]
    voice "ch4.6_s_006"
    s "All right. Let's take her on."
    # JA[11562]: 分かった、それなら戦闘開始だ。
    # [lay1 +335 → l 3]
    $ show_sprites(("l 3", "s 2 angry"))
    voice "ch4.6_l_006"
    l "Yeah.{#ch4.6_v6141}"
    # JA[6141]: うん。
    # [lay19 +940 → d 1]
    $ show_sprites(("l 3", "d 1", "s 2 angry"))
    voice "ch4.6_d_004"
    d "Here she comes, partner!"
    # JA[1298]: さぁ相棒、相手も来るぞ？
    # [lay5 +440 → s 4 sad]
    $ show_sprites(("l 3", "d 1", "s 4 sad"))
    voice "ch4.6_s_007"
    s "Her bombs aren't magic, right? Can you do anything about them? You can't just absorb them like you do with spells, can you?"
    # JA[11563]: あいつの爆弾は、魔法じゃないんだろう。 / なんとかなるのか？ / いつもの魔法吸収ってわけにはいかないんだろ？
    voice "ch4.6_d_005"
    d "You're fast, partner. Use that to keep her off balance while the young lady hits her with a spell. That's our only shot."
    # JA[1299]: とりあえず、相棒は速さでかく乱しな。 / 貴族の娘っ子はその間に魔法で攻撃。 / これしかないな。
    # [lay19 hide]
    $ show_sprites(("l 3", "s 4 sad"))
    # [lay5 +471 → s 8 angry]
    $ show_sprites(("l 3", "s 8 angry"))
    voice "ch4.6_s_008"
    s "Got it. Doesn't look like there's anything else to do. Louise, we're going with that!"
    # JA[11564]: 分かった。 / それしかなさそうだな。 / ルイズ、それでいくぞ！
    # [lay1 +306 → l 1 angry]
    $ show_sprites(("l 1 angry", "s 8 angry"))
    voice "ch4.6_l_007"
    l "Don't give me orders. I know perfectly well what I'm doing."
    # JA[6142]: わたしに指図しないでよね。 / ちゃんと分かってるわよ。
    voice "ch4.6_s_009"
    s "…Here we go!!"
    # JA[11565]: ……いくぞっ！！
    # [lay5 hide]
    $ show_sprites(("l 1 angry"))
    # [lay1 hide]
    $ show_sprites(None)
    $ show_sprites(("ak 3",))
    voice "ch4.6_ak_002"
    unk_ak "…Heh."
    # JA[58]: ……ふっ。

    # [lay21 hide]
    # [BG hide]
    $ fade_fx("black", stop_music=True)
    # [BATTLE battleInit battleInit((0x02000000 +59))] — система боя не реализована, вызов не переносится
    # [BATTLE battleAdd  battleAdd("サイト")] — система боя не реализована, вызов не переносится
    # [BATTLE battleAdd  battleAdd("ルイズ")] — система боя не реализована, вызов не переносится
    # [BATTLE battleEnemy battleEnemy("左", "マントアキナ", (0x02000000 +1054))] — система боя не реализована, вызов не переносится
    # [BATTLE battleEnemy battleEnemy("右", "魔道士", (0x02000000 +1108))] — система боя не реализована, вызов не переносится
    # [BATTLE battle     battle()] — система боя не реализована, вызов не переносится

    # ==== SCENE 262 ====
    # [BG +59 → town_square_evening]
    $ fade_fx("town_square_evening", new_music="t24")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    $ show_sprites(("ak 3 angry",))
    voice "ch4.6_ak_003"
    unk_ak "…Tch!!!! Against an opponent like this…"
    # JA[59]: ……くっ！！！！ / こんな相手に……。
    # [lay21 x=-96]
    # [lay5 +405 → s 2 angry]
    $ show_sprites(("ak 3 angry", "s 2 angry"))
    voice "ch4.6_s_010"
    s "How about… giving up? If you keep this up, you don't stand a chance."
    # JA[11566]: そろそろ……降参したらどうだぁ？ / このまま続けても、おまえに勝ち目はない。
    voice "ch4.6_ak_004"
    unk_ak "…Take this!!"
    # JA[60]: ……くらえ！！
    voice "ch4.6_s_011"
    s "Louise! Bombs! Get down!!"
    # JA[11567]: ルイズっ、爆弾だ！ / 隠れろっ！！
    # [lay21 hide]
    # [lay5 hide]
    $ show_sprites(None)
    # PS2 scene 262: SE 63 before vibration.
    # [EVENT_CG hide]
    play sound sfx_0063
    $ fade_fx("black")
    # [lay5 hide]
    # [lay21 hide]
    # [lay19 hide]
    # [lay1 hide]
    # [BG +2 → white]
    $ fade_fx("white")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    voice "ch4.6_l_008"
    l "Hyaah!!"
    # JA[6143]: ひゃあっ！！
    voice "ch4.6_s_012"
    s "Guaah…!!"
    # JA[11568]: ぐあっ……！！
    voice "ch4.6_d_006"
    d "Damn… A flash to blind us?! She's getting away!"
    # JA[1300]: くっ……目くらましかっ！？ / やっこさん、逃げていくぞっ！？
    voice "ch4.6_s_013"
    s "It's too bright… I can't see a thing!!"
    # JA[11569]: ダメだっ……まぶしくて何も見えない！！
    voice "ch4.6_l_009"
    l "Uuaah… kuuhhh!!!"
    # JA[6144]: ぅぁ……くううっ！！！

    # [TRANS   trans("crossfade", 0)] — переход выполняется dissolve_fx
    # [lay1 hide]
    # [lay5 hide]
    # [lay19 hide]
    # [BG +89 → sky_evening]
    $ dissolve_fx("sky_evening", duration=1.0, hide=True, window_hide=True, type="cg", stop_music=True)
    # [TRANS   trans("crossfade", 1000)] — переход выполняется dissolve_fx
    th "…\n…\n…"
    # JA: ………。 / ……。 / …。
    th "We came so close, but in the end the Bomb User got away.{#ch4.6_th_002}"
    # JA: （結局、あと一歩の所で俺達は、 / 　爆弾使いを捕まえることができなかった）
    # [lay5 hide]
    # [lay19 hide]
    # [BG hide]
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    # [BG +59 → town_square_evening]
    $ dissolve_fx("town_square_evening", duration=1.0, hide=True, window_hide=True, new_music="t5")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется dissolve_fx
    # [lay1 +306 → l 1 angry]
    $ show_sprites(("l 1 angry"))
    voice "ch4.6_l_010"
    l "Argh! I almost had her!! Next time, I won't let her get away!"
    # JA[6145]: もおっ！ / あと少しで捕まえられたのにぃ！！ / 今度会ったときは、絶対に逃がさないんだから！
    # [lay1 hide]
    $ show_sprites(None)
    # [lay1 +307 → l 1 angry]
    $ show_sprites(("l 1 angry"))
    voice "ch4.6_l_011"
    l "Just you wait!"
    # JA[6146]: 見てなさい！
    voice "ch4.6_l_012"
    l "When I catch her, I'll pay her back a hundred times over for humiliating me!"
    # JA[6147]: 捕まえた暁には、 / わたしが受けた屈辱を何百倍にもして / 返してあげるんだから！！！
    # [lay1 hide]
    $ show_sprites(None)
    # [lay1 +306 → l 1 angry]
    $ show_sprites(("l 1 angry"))
    # [lay5 +407 → s 2 sad]
    $ show_sprites(("l 1 angry", "s 2 sad"))
    voice "ch4.6_s_014"
    s "Louise, are you hurt anywhere?"
    # JA[11570]: ルイズ、どこもケガはないか？
    # [lay1 +310 → l 1 shy]
    $ show_sprites(("l 1 shy", "s 2 sad"))
    voice "ch4.6_l_013"
    l "Eh…!? …Yeah, I'm fine."
    # JA[6148]: えっ……！？ / ……うん、平気。
    # [lay5 +401 → s 2]
    $ show_sprites(("l 1 shy", "s 2"))
    voice "ch4.6_s_015"
    s "I see… Then let's head back to the castle and report to the princess."
    # JA[11571]: そっか……。 / それじゃあ、城へ戻ってお姫さまに報告しよう。
    # [lay1 +302 → l 1]
    $ show_sprites(("l 1", "s 2"))
    voice "ch4.6_l_014"
    l "Yeah, that's right."
    # JA[6149]: うん、そうね。
    # [lay19 +940 → d 1]
    $ show_sprites(("l 1", "d 1", "s 2"))
    voice "ch4.6_d_007"
    d "Looks like we'll make it back in one piece. Nice work, partner. You too, young lady."
    # JA[1301]: どうやら無事に帰れそうだなぁ。 / 相棒も娘っ子もご苦労さん。
    # [lay5 +434 → s 4]
    $ show_sprites(("l 1", "d 1", "s 4"))
    voice "ch4.6_s_016"
    s "Yeah… You saved us again, Derf."
    # JA[11572]: ああ……今回も助かったよ、デルフ。
    voice "ch4.6_d_008"
    d "Just leave it to me."
    # JA[1302]: まぁ、任せておきなって。
    # [lay19 hide]
    $ show_sprites(("l 1", "s 4"))
    # [lay1 +310 → l 1 shy]
    $ show_sprites(("l 1 shy", "s 4"))
    voice "ch4.6_l_015"
    l "Saito…{#ch4.6_v6150}"
    # JA[6150]: サイトっ……。
    # [lay5 +401 → s 2]
    $ show_sprites(("l 1 shy", "s 2"))
    voice "ch4.6_s_017"
    s "What is it, Louise?"
    # JA[11573]: なんだい、ルイズ？
    # [lay5 +407 → s 2 sad]
    $ show_sprites(("l 1 shy", "s 2 sad"))
    th "What's with Louise? Why's she fidgeting like that?{#ch4.6_th_003}"
    # JA: （なんだぁ、ルイズのやつ？ / 　やけにモジモジしやがって）
    # [lay1 +343 → l 3 shy]
    $ show_sprites(("l 3 shy", "s 2 sad"))
    voice "ch4.6_l_016"
    l "…Um… No, I mean… I'm going back to the castle."
    # JA[6151]: ……あのっ……ううん、その。 / ……城に帰るわ。
    # [lay5 +401 → s 2]
    $ show_sprites(("l 3 shy", "s 2"))
    voice "ch4.6_s_018"
    s "Sure, let's head back."
    # JA[11574]: ああ、戻るとするか。
    stop music fadeout 1.0
    # [lay5 hide]
    $ show_sprites(("l 3 shy"))
    # [lay1 hide]
    $ show_sprites(None)
    # [BG hide]
    $ fade_fx("black")

    # ==== SCENE 263 ====
    # [BG +90 → sky_night]
    $ fade_fx("sky_night", type="cg", new_music="t19")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    th "Louise and I reported to the princess that we had let the Bomb User escape.{#ch4.6_th_004}"
    # JA: （俺とルイズは、爆弾使いを取り逃がしたことを / 　お姫さまに報告した）
    # [lay5 hide]
    # [BG hide]
    $ fade_fx("black")
    # [BG +37 → royal_reception_room_night]
    $ fade_fx("royal_reception_room_night")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay8 +764 → h 1]
    $ show_sprites(("h 1"))
    voice "ch4.6_h_001"
    h "I see. Still, thanks to you, we managed to drive off the attacker without any casualties."
    # JA[562]: そうでしたか。 / ですが、今回は、あなた達の活躍で / 無事撃退をすることができました。
    voice "ch4.6_h_002"
    h "Allow me to thank you on behalf of the people of the city."
    # JA[563]: 市民に成り代わりお礼を言わせてください。
    # [lay8 x=224]
    # [lay1 +308 → l 1 sad]
    $ show_sprites(("l 1 sad", "h 1"))
    voice "ch4.6_l_017"
    l "Oh, you honor us too much."
    # JA[6152]: そんな、もったいないお言葉です。
    # [lay8 +766 → h 1 happy]
    $ show_sprites(("l 1 sad", "h 1 happy"))
    voice "ch4.6_h_003"
    h "Please stay here at the palace tonight and rest after your journey."
    # JA[564]: 今宵はこの王宮に留まって、 / 旅の疲れをゆっくりといやしてください。
    # [lay1 hide]
    $ show_sprites(("h 1 happy"))
    # [lay5 +403 → s 2 happy]
    $ show_sprites(("s 2 happy", "h 1 happy"))
    voice "ch4.6_s_019"
    s "Thank you, Your Highness."
    # JA[11575]: ありがとうございます、お姫さま。
    # [lay5 hide]
    $ show_sprites(("h 1 happy"))
    # [lay1 +304 → l 1 happy]
    $ show_sprites(("l 1 happy", "h 1 happy"))
    voice "ch4.6_l_018"
    l "Thank you, Your Majesty.{#ch4.6_v6153}"
    # JA[6153]: ありがとうございます、女王陛下。
    # [lay8 +764 → h 1]
    $ show_sprites(("l 1 happy", "h 1"))
    voice "ch4.6_h_004"
    h "No, no, it's quite all right, Louise."
    # JA[565]: そんな、いいのですよルイズ。
    # [lay8 +770 → h 1 sad]
    $ show_sprites(("l 1 happy", "h 1 sad"))
    voice "ch4.6_h_005"
    h "I was foolish enough to put even my dearest friends in danger. Please let me do this much to make amends."
    # JA[566]: 大切な友人までも、危険に晒そうとする / ような愚かなわたくしに、せめてもの償いを / させてちょうだい。
    # [lay1 +302 → l 1]
    $ show_sprites(("l 1", "h 1 sad"))
    voice "ch4.6_l_019"
    l "We chose to do this ourselves, Your Highness. I've never blamed you for a moment."
    # JA[6154]: わたし達は、自分の意思で行動しています。 / 姫さまが悪いなんて、思ったことはありません。
    # [lay8 +764 → h 1]
    $ show_sprites(("l 1", "h 1"))
    voice "ch4.6_h_006"
    h "Mm… Thank you, Louise."
    # JA[567]: うん……。 / ありがとう、ルイズ。
    voice "ch4.6_h_007"
    h "Now, if you'll excuse me, there's still a great deal to see to after all this."
    # JA[568]: では、わたくしはいろいろと / 後始末をせねばなりませんので。 / これで失礼します。
    # [lay8 hide]
    $ show_sprites(("l 1"))
    # [lay1 hide]
    $ show_sprites(None)
    # [BG hide]
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    # [BG +70 → royal_room_night]
    $ dissolve_fx("royal_room_night", duration=1.0, hide=True, window_hide=True)
    # [TRANS   trans("crossfade", 1000)] — переход выполняется dissolve_fx
    # [lay2 +491 → si 1 happy]
    $ show_sprites(("si 1 happy"))
    voice "ch4.6_si_001"
    si "Saito-san!!"
    # JA[14760]: サイトさんっ！！
    # [lay2 x=224]
    # [lay7 +964 → ha 2 happy]
    $ show_sprites(("ha 2 happy", "si 1 happy"))
    voice "ch4.6_ha_001"
    ha "Hiraga-kun!!"
    # JA[2309]: 平賀くんっ！！
    # [lay2 hide]
    $ show_sprites(("ha 2 happy"))
    # [lay7 hide]
    $ show_sprites(None)
    # [lay5 +401 → s 2]
    $ show_sprites(("s 2"))
    voice "ch4.6_s_020"
    s "Hey, are you two all right?"
    # JA[11576]: やあ、２人とも無事だったかい？
    # [lay5 x=224]
    # [lay2 +489 → si 1]
    $ show_sprites(("si 1", "s 2"))
    voice "ch4.6_si_002"
    si "Yes. The palace guards got us to safety."
    # JA[14761]: はい、お城の兵士さんがちゃんと / 避難させてくれましたから。
    # [lay2 hide]
    $ show_sprites(("s 2"))
    # [lay7 +962 → ha 2]
    $ show_sprites(("ha 2", "s 2"))
    voice "ch4.6_ha_002"
    ha "Are you all right, Hiraga-kun?"
    # JA[2310]: 平賀くんは大丈夫だった？
    # [lay5 +434 → s 4]
    $ show_sprites(("ha 2", "s 4"))
    voice "ch4.6_s_021"
    s "I'm fine. A few scratches at most."
    # JA[11577]: 大丈夫。 / あってもかすり傷ぐらいだから。
    # [lay5 hide]
    $ show_sprites(("ha 2"))
    # [lay7 hide]
    $ show_sprites(None)
    # [lay1 +304 → l 1 happy]
    $ show_sprites(("l 1 happy"))
    voice "ch4.6_l_020"
    l "I'm just glad it had nothing to do with you, Haruna."
    # JA[6155]: でも、ハルナのことじゃなくて、良かったわね。
    # [lay1 x=-96]
    # [lay7 +964 → ha 2 happy]
    $ show_sprites(("l 1 happy", "ha 2 happy"))
    voice "ch4.6_ha_003"
    ha "Thank you, Miss Louise. Please let me at least say that much."
    # JA[2311]: ありがとうございます、ルイズさん。 / お礼だけでも言わせてください。
    # [lay1 +302 → l 1]
    $ show_sprites(("l 1", "ha 2 happy"))
    voice "ch4.6_l_021"
    l "Oh, forget it. I don't mind. Anyway, as far as the Academy and the palace are concerned, that settles things for Haruna."
    # JA[6156]: 別にいいわよ、気にしてないから。 / これで、ハルナのことに関して / 魔法学院と王宮は解決したわけだけど。
    # [lay1 +335 → l 3]
    $ show_sprites(("l 3", "ha 2 happy"))
    voice "ch4.6_l_022"
    l "But there's still one problem."
    # JA[6157]: でも、問題は、まだ残ってるわ。
    # [lay7 hide]
    $ show_sprites(("l 3"))
    # [lay5 +440 → s 4 sad]
    $ show_sprites(("l 3", "s 4 sad"))
    voice "ch4.6_s_022"
    s "Huh? What else is there?"
    # JA[11578]: はぁ？ / まだ、何かあるのかよ？
    # [lay1 +302 → l 1]
    $ show_sprites(("l 1", "s 4 sad"))
    voice "ch4.6_l_023"
    l "Yes, exactly. This is a very serious problem."
    # JA[6158]: ええ、そうよ。 / これはきわめて重大な問題よ。
    # [lay5 hide]
    $ show_sprites(("l 1"))
    # [lay2 +489 → si 1]
    $ show_sprites(("l 1", "si 1"))
    voice "ch4.6_si_003"
    si "What on earth could it be?"
    # JA[14762]: それはいったい何なんですか？
    # [lay1 +308 → l 1 sad]
    $ show_sprites(("l 1 sad", "si 1"))
    voice "ch4.6_l_024"
    l "Money, to put it bluntly. Commoner or not, she's another girl to provide for. There's no way my allowance will stretch that far."
    # JA[6159]: ハッキリ言ってしまえば、それはお金よ。 / 平民とはいえ、女の子が１人増えたのよ？ / 今の生活費だけじゃとても足りないわ。
    # [lay2 hide]
    $ show_sprites(("l 1 sad"))
    # [lay5 +407 → s 2 sad]
    $ show_sprites(("l 1 sad", "s 2 sad"))
    voice "ch4.6_s_023"
    s "Oh, really? I don't recall getting that kind of consideration, Mistress."
    # JA[11579]: へぇ～。 / ボクとはえらい待遇の違いですねぇ、ご主人様。
    # [lay1 +335 → l 3]
    $ show_sprites(("l 3", "s 2 sad"))
    voice "ch4.6_l_025"
    l "Oh, you've got it all wrong. You're my familiar, aren't you? Of course it's different."
    # JA[6160]: あら、何かひどい思い違いをしてるようね？ / あなたは使い魔でしょ。 / そんなの、当たり前じゃないの。
    # [lay5 +440 → s 4 sad]
    $ show_sprites(("l 3", "s 4 sad"))
    voice "ch4.6_s_024"
    s "…{#p1i_778}"
    # JA[11580]: ……。
    # [lay1 +302 → l 1]
    $ show_sprites(("l 1", "s 4 sad"))
    voice "ch4.6_l_026"
    l "It's my duty as your master to feed you. That's fine. But Haruna…"
    # JA[6161]: 使い魔を養っていくのは飼い主の務めだから。 / それはいいんだけど。 / でも、ハルナは……。
    # [lay5 hide]
    $ show_sprites(("l 1"))
    # [lay7 +968 → ha 2 sad]
    $ show_sprites(("l 1", "ha 2 sad"))
    voice "ch4.6_ha_004"
    ha "That's true. If only we could find a way to get back to Japan soon…"
    # JA[2312]: そうですね。 / 早く日本へ帰る方法が見つかれば / いいんですけど。
    # [lay1 hide]
    $ show_sprites(("ha 2 sad"))
    # [lay5 +407 → s 2 sad]
    $ show_sprites(("s 2 sad", "ha 2 sad"))
    voice "ch4.6_s_025"
    s "Yeah… that's true…"
    # JA[11581]: ホント、そうだよなぁ……。
    # [lay7 hide]
    $ show_sprites(("s 2 sad"))
    # [lay5 hide]
    $ show_sprites(None)
    # [lay2 +491 → si 1 happy]
    $ show_sprites(("si 1 happy"))
    voice "ch4.6_si_004"
    si "Oh, I know! Miss Haruna, would you like to help us wait on tables at the Academy?"
    # JA[14763]: あっ、そうですよっ！ / ハルナさん、わたし達と一緒に魔法学院で / 給仕の仕事を手伝いませんか？
    # [lay2 x=-96]
    # [lay5 +403 → s 2 happy]
    $ show_sprites(("si 1 happy", "s 2 happy"))
    voice "ch4.6_s_026"
    s "Oh…! Right! Why didn't I think of that!"
    # JA[11582]: おおっ……。 / そうかっ、その手があったじゃないか！
    # [lay2 hide]
    $ show_sprites(("s 2 happy"))
    # [lay5 +401 → s 2]
    $ show_sprites(("s 2"))
    th "Wait, does that mean I'll get to see Haruna in a maid's uniform every day!?{#ch4.6_th_005}"
    # JA: （これはもしや、春奈のメイド服姿が毎日 / 　おがめる事になるのではっ！？）
    th "Just picture it… Haruna in a maid's uniform!!{#ch4.6_th_006}"
    # JA: （想像してみよう……。 / 　春奈のメイド服姿をっ！！）
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    th "…{#ch4.6_th_007}"
    # JA: ………。
    # [lay5 hide]
    # [BG +70 → royal_room_night]
    $ dissolve_fx("royal_room_night", duration=1.0, hide=True, window_hide=True)
    # [TRANS   trans("crossfade", 1000)] — переход выполняется dissolve_fx
    # [lay5 +403 → s 2 happy]
    $ show_sprites(("s 2 happy"))
    play sound sfx_0077
    $ ps2_wait_se0()
    voice "ch4.6_s_027"
    s "Haruna! I think that's a great idea too!"
    # JA[11583]: 春奈っ！ / それは、グッドアイデアだと俺も思うぞ！
    # [lay5 x=224]
    # [lay1 +306 → l 1 angry]
    $ show_sprites(("l 1 angry", "s 2 happy"))
    voice "ch4.6_l_027"
    l "What are you so happy about, Saito?"
    # JA[6162]: なんでサイトが、そこで喜ぶのよっ？
    # [lay5 +434 → s 4]
    $ show_sprites(("l 1 angry", "s 4"))
    voice "ch4.6_s_028"
    s "I. Am. Not. Happy. At. All."
    # JA[11584]: ベツニ、ヨロコンデナンテイマセンヨ。
    # [lay1 +339 → l 3 angry]
    $ show_sprites(("l 3 angry", "s 4"))
    voice "ch4.6_l_028"
    l "…Hmph."
    # JA[6163]: ……ふん。
    # [lay5 hide]
    $ show_sprites(("l 3 angry"))
    # [lay1 hide]
    $ show_sprites(None)
    # [lay7 +968 → ha 2 sad]
    $ show_sprites(("ha 2 sad"))
    voice "ch4.6_ha_005"
    ha "Hmm… But my parents have always done everything for me. I don't know if I'd be any help…"
    # JA[2313]: う～ん、でも私、身の回りのことは、 / すべて親に任せっきりだったから。 / 本当に、何かできるかどうか……。
    # [lay7 x=224]
    # [lay2 +491 → si 1 happy]
    $ show_sprites(("si 1 happy", "ha 2 sad"))
    voice "ch4.6_si_005"
    si "Don't worry. Everyone's very kind. They'll take the time to show you everything, step by step."
    # JA[14764]: そんなこと、心配いりませんよ。 / みんな優しくて親切な方ばかりですから。 / ひとつずつ、丁寧に教えてくれます。
    # [lay2 +489 → si 1]
    $ show_sprites(("si 1", "ha 2 sad"))
    voice "ch4.6_si_006"
    si "Just let me know whenever you're ready, Miss Haruna."
    # JA[14765]: ハルナさんがもしその気になったら、 / いつでも声をかけてくださいね。
    # [lay7 +964 → ha 2 happy]
    $ show_sprites(("si 1", "ha 2 happy"))
    voice "ch4.6_ha_006"
    ha "Yes… Thank you.{#ch4.6_v2314}"
    # JA[2314]: はい……。 / ありがとうございます。
    stop music fadeout 1.0
    # [lay2 hide]
    $ show_sprites(("ha 2 happy"))
    # [lay7 hide]
    $ show_sprites(None)
    # [BG hide]
    $ fade_fx("black")

    # ==== SCENE 264 ====
    # [BG +64 → royal_hallway_night]
    $ fade_fx("royal_hallway_night", new_music="t20")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay5 +412 → s 5]
    $ show_sprites(("s 5"))
    th "A lot happened today, huh.{#ch4.6_th_008}"
    # JA: （今日は色々あったなぁ）
    th "Meeting the princess. Fighting the Bomb User…{#ch4.6_th_009}"
    # JA: （お姫さまとの対面。 / 　爆弾使いとの戦闘……）
    th "Well, at least we got things sorted out for Haruna. That's something.{#ch4.6_th_010}"
    # JA: （まぁ、春奈のことが / 　解決しただけでも良しとするか）
    th "Huh? Where did everyone go? Maybe I should go out for a bit.{#ch4.6_th_011}"
    # JA: （あれ？ / 　みんなどこに行ったんだろう。 / 　ちょっと出歩いてみるとしますか）
    stop music fadeout 1.0
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    $ fade_fx("black")
    # [DATE       dateItem("ルイズ", (0x01000000 +1084))] — не портируется
    # [DATE       dateItem("シエスタ", (0x01000000 +1089))] — не портируется
    # [DATE       dateItem("ハルナ", (0x01000000 +1094))] — не портируется
    # [DATE       dateItem("アンリエッタ", (0x01000000 +1099))] — не портируется
    # [DATE       date((0x01000000 +269),false,(0x03000000 +4))] — не портируется

    # ---- 【デート】 меню выбора даты ----
    # Дэре/тундэре-событие вместо даты — как date() в SCENE_0003.txt:2551-2585:
    # zero_tundele >= 211 → getDeleScene() (chapter_91, дэре), слот tndl_pick();
    # слот 0 дэре = кормёжка (sp_l1). Остальные дэре-слоты 1..5 и весь тундэре-
    # блок (chapter_90, <40) не портированы → при их выпадении дата идёт обычной
    # линией (fallthrough); порт extra-глав 90/91 — обязательный следующий шаг
    # (reports/translation_plan.md).
    # Тундэре-ветка (PS2 date(): zero_tundele < 40 → getTunScene()).
    if zero_tundele < 40:
        $ tndl_shown = tndl_call_extra(True, zero_tun_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch5
    if zero_tundele >= 211:
        $ tndl_shown = tndl_call_extra(False, zero_dele_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch5

    $ portrait_choice([
        {"char": "louise",    "text": "Go on a date with Louise",     "target": "date_louise_ch4_6"},
        {"char": "siesta",    "text": "Go on a date with Siesta",     "target": "date_siesta_ch4_6"},
        {"char": "haruna",    "text": "Go on a date with Haruna",     "target": "date_haruna_ch4_6"},
        {"char": "henrietta", "text": "Go on a date with Henrietta",  "target": "date_henrietta_ch4_6"},
    ])

    $ fade_fx("black")
    stop music fadeout 1.0
    # [移動] → next(269): глава 5 (часть 1) — вместо game_end
    #   (PS2: date((0x01000000 +269), …) — после даты сцена 269; правка
    #   от 2026-10-22, см. reports/log.md)
    jump ch5
    return

label date_louise_ch4_6:
    # ==== SCENE 265 (мост): в PS2 не проигрывается (dateDone → next(1084) прямо)
    # текст мысли канонически сохранён здесь (ACCEPTABLE ADAPTATION)
    th "Where did Louise go…? Maybe I should go look for her.{#ch4.6_th_012}"
    # JA: （ルイズはどこに行ったんだろう……。 / 　ちょっと探してみるか）

    # ==== SCENE 1084 ====
    # [BG +67 → library_night]
    $ fade_fx("library_night", new_music="t5")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay5 +429 → s 3 sad]
    $ show_sprites(("s 3 sad"))
    voice "ch4.6_s_029"
    s "Siesta said Louise was in here. Wow, look at all these books."
    # JA[8547]: ここにルイズがいるってシエスタに / 聞いてきたけど、ずいぶん本が / たくさんあるなぁ。
    # [lay5 +390 → s 1]
    $ show_sprites(("s 1"))
    voice "ch4.6_s_030"
    s "Louise! You in there?"
    # JA[8548]: ルイズー、いるかー。
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide] — поглощается переходом на CG
    # [EVENT_CG +201 → l_read]
    $ fade_fx("l_read", type="cg")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    voice "ch4.6_l_029"
    l "Honestly, Saito! Keep your voice down in the library. It's common courtesy."
    # JA[4711]: もうっ。 / サイト、図書室は静かにしなさいよね。 / マナーでしょ？
    $ update_sympathy(20, char_key="louise")
    # [EVENT_CG +202 → l_read_2]
    $ fade_fx("l_read_2", type="cg")
    voice "ch4.6_s_031"
    s "Oh, sorry. Wow, that's quite a stack. Are you reading all of these?"
    # JA[8549]: あ、ごめん。 / って、すごい山だな。 / これ全部読んでるのか？
    play sound sfx_0072
    $ ps2_wait_se0()
    voice "ch4.6_l_030"
    l "They're books on magic. Some are rare manuscripts that go all the way back to the legends of Brimir Valtori, the Founder."
    # JA[4712]: 魔法に関する本よ。 / 古くは、始祖ブリミル・ヴァルトリの伝承から / 書きつづられた貴重な書物もあるわ。
    voice "ch4.6_l_031"
    l "You normally need royal permission to read them. The princess gave me hers."
    # JA[4713]: これらの本は、本来王宮からの許可が / 出ないと読めない本なんだけど、 / 姫さまに許可をいただいたの。
    voice "ch4.6_s_032"
    s "Hmm, I have no idea what any of that means. What are you researching?"
    # JA[8550]: はぁ、俺にはサッパリ分からないや。 / 何を調べてるんだ？
    voice "ch4.6_l_032"
    l "…The magic of the Void."
    # JA[4714]: ……虚無の魔法。
    voice "ch4.6_s_033"
    s "…{#p1i_778}"
    # JA[8551]: ……。
    voice "ch4.6_l_033"
    l "A power beyond human control."
    # JA[4715]: 人の手には余る、その力。
    # [EVENT_CG +203 → l_read_3]
    $ fade_fx("l_read_3", type="cg")
    voice "ch4.6_l_034"
    l "It bothers me a little, I guess. When I'm alone… I can't help worrying about it."
    # JA[4716]: ちょっと、気になるっていうか。 / １人で居たりすると…… / どうしても、不安になるのよね。
    voice "ch4.6_l_035"
    l "I mean… it's scary. My magic is still incomplete, and I don't even know what it really is."
    # JA[4717]: だって……気味悪いじゃない。 / わたしの場合はまだ、得体の知れない / 不完全な魔法だから。
    # [EVENT_CG +202 → l_read_2]
    $ fade_fx("l_read_2", type="cg")
    voice "ch4.6_l_036"
    l "I was hoping these books might tell me something new, however small… But I can't make heads or tails of any of it."
    # JA[4718]: なにか、新しいことが少しでも分かるなら、 / と思って読んでたんだけど……。 / でも、ぜ～んぜん、分かんない。
    voice "ch4.6_s_034"
    s "…{#p1i_778}"
    # JA[8552]: ……。

    # ---- 【選択肢】 ----
    menu:
        "You really work hard, Louise.":
            # JA: ルイズは努力家なんだな
            # ==== SCENE 1085 ====

            # [EVENT_CG +202 → l_read_2]
            $ fade_fx("l_read_2", type="cg", new_music="t5")
            voice "ch4.6_s_035"
            s "You really take things seriously, Louise."
            # JA[8553]: ルイズって、凄く真面目だよな。
            # [EVENT_CG +203 → l_read_3]
            $ fade_fx("l_read_3", type="cg")
            voice "ch4.6_l_037"
            l "Oh? Is that a bad thing?"
            # JA[4719]: あら、いけないのかしら？
            voice "ch4.6_s_036"
            s "No, I mean, I could never do what you do. Uh, wait, that's not quite it…"
            # JA[8554]: いや、俺なんかじゃ到底マネ / できないっていうか。 / ええっと、そうじゃなくって……。
            voice "ch4.6_s_037"
            s "It's just… when you're really focused on something, you seem so different from when it's just you and me."
            # JA[8555]: 何かに取り組んでる時のルイズって、 / 俺と居る時なんかとイメージが / 違ってるなぁって。
            voice "ch4.6_l_038"
            l "Really?{#ch4.6_v4720}"
            # JA[4720]: そう？
            $ update_sympathy(10, char_key="louise")
            # [EVENT_CG +202 → l_read_2]
            $ fade_fx("l_read_2", type="cg")
        "Why not try it without the books?":
            # JA: 本に頼らないってどうだ？
            # ==== SCENE 1086 ====

            # [EVENT_CG +202 → l_read_2]
            $ fade_fx("l_read_2", type="cg", new_music="t5")
            # [lay5 hide]
            voice "ch4.6_s_038"
            s "Why not try it without the books?"
            # JA[8556]: 本に頼らないってどうだ？
            # [EVENT_CG +203 → l_read_3]
            $ fade_fx("l_read_3", type="cg")
            voice "ch4.6_l_039"
            l "If only that were enough to put my mind at ease… No, I can't."
            # JA[4721]: それで安心できるならいいんだけど……。 / やっぱり駄目。
            voice "ch4.6_l_040"
            l "I still don't know where this power comes from or where it's taking me… I can't figure it out on my own."
            # JA[4722]: 結局この力がどこから来て、 / どこに向かうのか……。 / わたしだけでは全然分からないもの。
            voice "ch4.6_l_041"
            l "Sometimes I wonder… What if I'm not wielding the Void at all…"
            # JA[4723]: そう考えると、わたし……。 / 虚無の使い手でもなんでもなく、
            # [EVENT_CG +202 → l_read_2]
            $ fade_fx("l_read_2", type="cg")
            voice "ch4.6_l_042"
            l "What if I'm just at its mercy?"
            # JA[4724]: ただ、虚無にほんろうされてる / だけかもしれないわ。
            voice "ch4.6_s_039"
            s "…{#p1i_778}"
            # JA[8557]: ……。
        "Why not ask Tabitha about it?":
            # JA: タバサに聞いてみるのは？
            # ==== SCENE 1087 ====

            # [EVENT_CG +202 → l_read_2]
            $ fade_fx("l_read_2", type="cg", new_music="t5")
            voice "ch4.6_s_040"
            s "If it's about books, maybe you should ask Tabitha about it?"
            # JA[8558]: 本のことだったらさ、タバサにでも相談した方が / いいんじゃないのか？
            # [EVENT_CG +203 → l_read_3]
            $ fade_fx("l_read_3", type="cg")
            voice "ch4.6_l_043"
            l "Tabitha… Good idea. If I tell her I'm looking for books on the Founder Brimir, she might have some suggestions."
            # JA[4725]: なるほど、タバサね。 / 始祖ブリミルについての本を探してるって / 言えば何か知ってるかもしれないわね。
            $ update_sympathy(-10, char_key="louise")
            voice "ch4.6_s_041"
            s "Yeah, you can't exactly tell Tabitha you're looking into the power of the Void."
            # JA[8559]: まぁ、でもタバサに虚無の力について / 調べています、って話すわけにもいかないよな。
            # [EVENT_CG +202 → l_read_2]
            $ fade_fx("l_read_2", type="cg")
            voice "ch4.6_l_044"
            l "That's true, but never mind. Once we're back at the Academy, I'll ask her about it."
            # JA[4726]: それはそうでしょうけど、まぁいいわ。 / 魔法学院に帰ったら、一度相談にのってもらう / ことにする。

    # ==== SCENE 1088 (переход после вариантов) ====

    # [EVENT_CG +202 → l_read_2]
    $ fade_fx("l_read_2", type="cg", new_music="t5")
    voice "ch4.6_s_042"
    s "You're going to start investigating the Bomb User tomorrow, aren't you?"
    # JA[8560]: どうせ明日から、爆弾使いの調査を / 始めるんだろ？
    voice "ch4.6_s_043"
    s "You'd better not let your magic research get out of hand, or you'll wear yourself out."
    # JA[8561]: 魔法の研究も程々にしておかないと、 / そのうち身が持たなくなるぞ？
    # [EVENT_CG +203 → l_read_3]
    $ fade_fx("l_read_3", type="cg")
    voice "ch4.6_l_045"
    l "I know, I know."
    # JA[4727]: 分かってるわよ。
    voice "ch4.6_s_044"
    s "Maybe I could learn a thing or two from you, though. You really put your heart into it. I can't just swing a sword around and call it a day."
    # JA[8562]: でも俺もさ、ルイズの真面目でひたむきな所を / 見習わなくちゃいけないのかもな。 / ただ、剣を振り回してちゃいけないもんな。
    voice "ch4.6_l_046"
    l "You don't have to copy me. That wouldn't be like you at all."
    # JA[4728]: 別にマネしなくたっていいわよ。 / それこそ、サイトらしくないわ。
    voice "ch4.6_s_045"
    s "Right, then I'll head back to my room too."
    # JA[8563]: ああ、それじゃあ俺も部屋に帰るよ。
    # [lay1 hide]
    # [lay5 hide]
    # [EVENT_CG hide] — поглощается переходом на фон
    # [BG +67 → library_night]
    $ fade_fx("library_night")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay1 +308 → l 1 sad]
    $ show_sprites(("l 1 sad"))
    # [lay5 +390 → s 1]
    $ show_sprites(("l 1 sad", "s 1"))
    voice "ch4.6_l_047"
    l "…{#p1i_778}"
    # JA[4729]: ……。
    # [lay1 +302 → l 1]
    $ show_sprites(("l 1", "s 1"))
    voice "ch4.6_l_048"
    l "Saito."
    # JA[4730]: サイトっ。
    # [lay5 +396 → s 1 sad]
    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch4.6_s_046"
    s "What is it now?"
    # JA[8564]: なんだよぉ、一体？
    # [lay1 +304 → l 1 happy]
    $ show_sprites(("l 1 happy", "s 1 sad"))
    voice "ch4.6_l_049"
    l "Thank you.{#ch4.6_v4731}"
    # JA[4731]: ありがとうっ。
    stop music fadeout 1.0
    # [lay1 hide]
    $ show_sprites(("s 1 sad"))
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    $ fade_fx("black")
    # [COFFEE] → pause(1.0)
    pause 1.0

    # [移動] → next(269): сцена 269 — глава 5, НЕ портируется
    return

label date_siesta_ch4_6:
    # ==== SCENE 266 (мост): в PS2 не проигрывается (dateDone → next(1089) прямо)
    # текст мысли канонически сохранён здесь (ACCEPTABLE ADAPTATION)
    th "I wonder how Siesta is doing…? Maybe I should go check on her.{#ch4.6_th_013}"
    # JA: （シエスタはどうしてるかな……。 / 　ちょっと様子を見に行くか）

    # ==== SCENE 1089 ====
    # [BG +64 → royal_hallway_night]
    $ fade_fx("royal_hallway_night", new_music="t6")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay5 +412 → s 5]
    $ show_sprites(("s 5"))
    play sound sfx_0082
    $ ps2_wait_se0()
    voice "ch4.6_s_047"
    s "Good evening, Siesta."
    # JA[8565]: こんばんは、シエスタ。
    voice "ch4.6_si_007"
    si "Eh…? Saito-san?"
    # JA[14240]: えっ……サイトさん？
    # [lay5 x=224]
    # [lay2 +546 → si 6 happy]
    $ show_sprites(("si 6 happy", "s 5"))
    voice "ch4.6_si_008"
    si "…Oh! Saito-san! Please, come on in!"
    # JA[14241]: ……わあっ、サイトさんっ！ / どうぞ、遠慮なくお入りくださいっ！
    $ update_sympathy(20, char_key="siesta")
    # [lay2 hide]
    $ show_sprites(("s 5"))
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    # [BG +70 → royal_room_night]
    $ dissolve_fx("royal_room_night", duration=1.0, hide=True, window_hide=True)
    # [TRANS   trans("crossfade", 1000)] — переход выполняется dissolve_fx
    # [lay2 +550 → si 6 sad]
    $ show_sprites(("si 6 sad"))
    voice "ch4.6_si_009"
    si "U-um, Saito-san, I'm sorry I tagged along today without asking."
    # JA[14242]: あ、あのっ、サイトさんゴメンなさい。 / 今日は、勝手について来てしまったりして。
    # [lay2 x=-96]
    # [lay5 +445 → s 6]
    $ show_sprites(("si 6 sad", "s 6"))
    voice "ch4.6_s_048"
    s "N-no, it's all in the past. Don't worry about it. You did surprise me, though."
    # JA[8566]: い、いや、もう済んだことだし。 / それは大丈夫だよ。 / ただ、ビックリしたけどね。
    # [lay2 +544 → si 6]
    $ show_sprites(("si 6", "s 6"))
    voice "ch4.6_si_010"
    si "When the Bomb User showed up, I really didn't know what was going to happen."
    # JA[14243]: 一時は、爆弾使いが現われたりして、 / どうなるかと思いましたけど。
    # [lay2 +546 → si 6 happy]
    $ show_sprites(("si 6 happy", "s 6"))
    voice "ch4.6_si_011"
    si "I'm so glad you beat the Bomb User and came back safe and sound, Saito-san."
    # JA[14244]: サイトさんが爆弾使いとの戦いに勝って、 / 無事で、ホントに良かったです。
    # [lay2 +552 → si 6 shy]
    $ show_sprites(("si 6 shy", "s 6"))
    voice "ch4.6_si_012"
    si "You know, even after we got to safety, I kept praying you'd be all right."
    # JA[14245]: わたし、避難してからもずっとサイトさんが / 無事でいますようにって、 / お祈りしてたんですよ？
    # [lay5 +420 → s 5 shy]
    $ show_sprites(("si 6 shy", "s 5 shy"))
    voice "ch4.6_s_049"
    s "Aw, you're making me blush…"
    # JA[8567]: いやあ、なんだか照れるなぁ……。
    # [lay2 +544 → si 6]
    $ show_sprites(("si 6", "s 5 shy"))
    voice "ch4.6_si_013"
    si "So Miss Valliere really does know Her Majesty personally."
    # JA[14246]: でも、ミス・ヴァリエールは本当に / 女王陛下とお知り合いだったんですね。
    # [lay5 +412 → s 5]
    $ show_sprites(("si 6", "s 5"))
    voice "ch4.6_s_050"
    s "Yeah, I was surprised at first, too. Apparently, they used to play together as kids."
    # JA[8568]: うん、俺もはじめはびっくりしたけど。 / 何でも幼いときは遊び友達だったんだって。
    # [lay2 +550 → si 6 sad]
    $ show_sprites(("si 6 sad", "s 5"))
    voice "ch4.6_si_014"
    si "Sometimes I wonder why I had to be born a commoner."
    # JA[14247]: わたし、思うんです。 / なんで、平民に生まれたんだろうって。
    # [lay5 +418 → s 5 sad]
    $ show_sprites(("si 6 sad", "s 5 sad"))
    voice "ch4.6_s_051"
    s "…{#p1i_778}"
    # JA[8569]: ……。
    # [lay2 +548 → si 6 angry]
    $ show_sprites(("si 6 angry", "s 5 sad"))
    voice "ch4.6_si_015"
    si "Doesn't it seem strange that your status is decided the moment you're born?"
    # JA[14248]: 生まれた時に身分が決まるなんて、 / おかしいと思いませんか？
    # [lay2 +550 → si 6 sad]
    $ show_sprites(("si 6 sad", "s 5 sad"))
    voice "ch4.6_si_016"
    si "No, I do realize I'm not in any position to say such things."
    # JA[14249]: いえ、わたしがそんなことを言える立場では / ないのは分かってるつもりです。
    # [lay2 +552 → si 6 shy]
    $ show_sprites(("si 6 shy", "s 5 sad"))
    voice "ch4.6_si_017"
    si "But maybe that's why I'm so drawn to you, Saito-san."
    # JA[14250]: でも、そんなわたしだから、 / サイトさんに惹かれたのかもしれませんね。
    # [lay5 +451 → s 6 sad]
    $ show_sprites(("si 6 shy", "s 6 sad"))
    voice "ch4.6_s_052"
    s "To me?"
    # JA[8570]: 俺に？
    # [lay2 +544 → si 6]
    $ show_sprites(("si 6", "s 6 sad"))
    voice "ch4.6_si_018"
    si "You're a free man, Saito-san. You're not bound by anything."
    # JA[14251]: サイトさんは自由なんです。 / 何にもとらわれない。
    voice "ch4.6_si_019"
    si "We stop short because we think that's just the way things are. You go right ahead anyway. I think that's amazing."
    # JA[14252]: わたし達がこれは普通と思ってちゅうちょ / してることをなんでも乗り越えてしまう。 / すごい人です。
    # [lay5 +445 → s 6]
    $ show_sprites(("si 6", "s 6"))
    voice "ch4.6_s_053"
    s "D-do you think so?"
    # JA[8571]: そ、そうかな？
    # [lay2 +546 → si 6 happy]
    $ show_sprites(("si 6 happy", "s 6"))
    voice "ch4.6_si_020"
    si "Of course I do. I'm sure of it."
    # JA[14253]: そうです。 / そうに決まってます。
    # [lay5 +418 → s 5 sad]
    $ show_sprites(("si 6 happy", "s 5 sad"))
    th "She's giving me way too much credit… It's hard to look her in the eye when she's so sincere.{#ch4.6_th_014}"
    # JA: （それは買いかぶりだと思うんだけどな……。 / 　でも、この純粋な視線が痛い）

    # ---- 【選択肢】 ----
    menu:
        "That's not true at all.":
            # JA: そんなことないよ
            # ==== SCENE 1090 ====
            # [lay2 +546 → si 6 happy]
            # [lay5 +418 → s 5 sad]

            # [BG +70 → royal_room_night]
            $ fade_fx("royal_room_night", new_music="t6")
            # [lay5 +412 → s 5]
            $ show_sprites(("si 6 happy", "s 5"))
            voice "ch4.6_s_054"
            s "Come on, Siesta. You're giving me too much credit."
            # JA[8572]: そんなことないよ。 / それはシエスタの買いかぶりさ。
            # [lay2 +544 → si 6]
            $ show_sprites(("si 6", "s 5"))
            voice "ch4.6_si_021"
            si "Really?{#ch4.6_v14254}"
            # JA[14254]: そうですか？
            voice "ch4.6_s_055"
            s "That's right. I'm neither a superhero nor a mage."
            # JA[8573]: そうだよ。 / 俺はスーパーマンでもなければ、 / 魔法使いでもないんだ。
            # [lay5 +414 → s 5 happy]
            $ show_sprites(("si 6", "s 5 happy"))
            voice "ch4.6_s_056"
            s "Maybe I just don't know how things are supposed to work around here."
            # JA[8574]: そうだなぁ。 / ただの常識知らずってところかな？
            # [lay2 +550 → si 6 sad]
            $ show_sprites(("si 6 sad", "s 5 happy"))
            voice "ch4.6_si_022"
            si "You don't know how things work…?"
            # JA[14255]: 常識知らず……ですか。
        "That's pretty normal where I'm from.":
            # JA: 俺の世界だったら普通かな？
            # ==== SCENE 1091 ====
            # [lay2 +546 → si 6 happy]
            $ show_sprites(("si 6 happy", "s 5 happy"))
            # [lay5 +418 → s 5 sad]
            $ show_sprites(("si 6 happy", "s 5 sad"))

            # [BG +70 → royal_room_night]
            $ fade_fx("royal_room_night", new_music="t6")
            # [lay5 +412 → s 5]
            $ show_sprites(("si 6 happy", "s 5"))
            voice "ch4.6_s_057"
            s "In my world? It'd be normal, I suppose. There are still places with class systems, but mostly it's an ordinary thing."
            # JA[8575]: 俺の世界だったら普通かな？ / まぁ、まだ身分制度が残ってる / ところもあるけど、大体普通のことだよ。
            # [lay2 +544 → si 6]
            $ show_sprites(("si 6", "s 5"))
            voice "ch4.6_si_023"
            si "Really…? I wish I'd been born in your world, Saito-san. It must be wonderful there, don't you think?"
            # JA[14256]: そうなんですか……。 / サイトさんの世界に生まれてみたかったです。 / きっとすばらしい世界なんでしょうね？
            $ update_sympathy(10, char_key="siesta")
            # [lay5 +451 → s 6 sad]
            $ show_sprites(("si 6", "s 6 sad"))
            voice "ch4.6_s_058"
            s "I don't know. My world's got its own problems. I think that's true wherever you go."
            # JA[8576]: そうかな？ / 俺の世界は俺の世界で、別の問題はあるよ。 / 問題があるのは、どこでも同じだと思うんだ。
            # [lay2 +550 → si 6 sad]
            $ show_sprites(("si 6 sad", "s 6 sad"))
            voice "ch4.6_si_024"
            si "Wherever you go…?"
            # JA[14257]: どこでも同じ……ですか。
        "It's thanks to Louise's power.":
            # JA: ルイズの力があったからだよ
            # ==== SCENE 1092 ====
            # [lay2 +546 → si 6 happy]
            $ show_sprites(("si 6 happy", "s 6 sad"))
            # [lay5 +418 → s 5 sad]
            $ show_sprites(("si 6 happy", "s 5 sad"))

            # [BG +70 → royal_room_night]
            $ fade_fx("royal_room_night", new_music="t6")
            # [lay5 +412 → s 5]
            $ show_sprites(("si 6 happy", "s 5"))
            voice "ch4.6_s_059"
            s "I think it's thanks to Louise's power. Honestly, I wouldn't have made it this far without her."
            # JA[8577]: ルイズの力があったからだと思う。 / 正直、ここまで生きてこれたのも、 / ルイズの力があるからだし。
            # [lay2 +550 → si 6 sad]
            $ show_sprites(("si 6 sad", "s 5"))
            voice "ch4.6_si_025"
            si "Miss Valliere's power…?"
            # JA[14258]: ミス・ヴァリエールの力……ですか。
            $ update_sympathy(-10, char_key="siesta")

    # ==== SCENE 1093 (переход после вариантов) ====
    # [lay2 +550 → si 6 sad]
    # [lay5 +414 → s 5 happy]
    $ show_sprites(("si 6 sad", "s 5 happy"))

    # [BG +70 → royal_room_night]
    $ fade_fx("royal_room_night", new_music="t6")
    # [lay5 +445 → s 6]
    $ show_sprites(("si 6 sad", "s 6"))
    voice "ch4.6_s_060"
    s "But you've got an amazing power too, Siesta."
    # JA[8578]: でも、シエスタだって、 / すごい力を持ってるんだぜ。
    # [lay2 +544 → si 6]
    $ show_sprites(("si 6", "s 6"))
    voice "ch4.6_si_026"
    si "Really?{#ch4.6_v14259}"
    # JA[14259]: そうですか？
    # [lay5 +447 → s 6 happy]
    $ show_sprites(("si 6", "s 6 happy"))
    voice "ch4.6_s_061"
    s "Your smile. It's absolutely charming."
    # JA[8579]: 笑顔。 / それはもう、魅力たっぷりだよ。
    voice "ch4.6_si_027"
    si "Is that so?{#ch4.6_v14260}"
    # JA[14260]: そうでしょうか？
    # [lay5 +412 → s 5]
    $ show_sprites(("si 6", "s 5"))
    voice "ch4.6_s_062"
    s "You can take my word for it, Siesta. You've got the best smile in the world."
    # JA[8580]: 自信もっていいよ。 / 俺が保証する。 / シエスタの笑顔は世界一だって。
    # [lay2 +552 → si 6 shy]
    $ show_sprites(("si 6 shy", "s 5"))
    voice "ch4.6_si_028"
    si "Well… Saito-san, honestly."
    # JA[14261]: まぁ……、サイトさんったら。
    # [lay5 +414 → s 5 happy]
    $ show_sprites(("si 6 shy", "s 5 happy"))
    voice "ch4.6_s_063"
    s "So don't worry about your station in life, Siesta. You've got something really special."
    # JA[8581]: 身分なんて気にしなくたって、 / シエスタはすごいものを持ってるんだから、 / 安心していいよ。
    # [lay5 +412 → s 5]
    $ show_sprites(("si 6 shy", "s 5"))
    voice "ch4.6_s_064"
    s "I know you'll be happy."
    # JA[8582]: 絶対に幸せになれる。
    # [lay2 +546 → si 6 happy]
    $ show_sprites(("si 6 happy", "s 5"))
    voice "ch4.6_si_029"
    si "Yes, I understand. Thank you."
    # JA[14262]: はい、分かりました。 / ありがとうございます。
    stop music fadeout 1.0
    # [lay2 hide]
    $ show_sprites(("s 5"))
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    $ fade_fx("black")
    # [COFFEE] → pause(1.0)
    pause 1.0

    # [移動] → next(269): сцена 269 — глава 5, НЕ портируется
    return

label date_haruna_ch4_6:
    # ==== SCENE 267 (мост): в PS2 не проигрывается (dateDone → next(1094) прямо)
    # текст мысли канонически сохранён здесь (ACCEPTABLE ADAPTATION)
    th "Is Haruna all right? Maybe I should go check on her…{#ch4.6_th_015}"
    # JA: （春奈は大丈夫かな？ / 　ちょっと様子を見てみるか……）

    # ==== SCENE 1094 ====
    # [BG +64 → royal_hallway_night]
    $ fade_fx("royal_hallway_night", new_music="t10")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    voice "ch4.6_ha_007"
    ha "Aaaaah-aaaaaah. Aaaah-aaah."
    # JA[1639]: アーアアアーアアアー。 / アーアーアーアー。
    th "Is that singing? It must be coming from Haruna's room.{#ch4.6_th_016}"
    # JA: （これは歌声？ / 　春奈の部屋からだよな）
    voice "ch4.6_s_065"
    s "Haruna?{#ch4.6_v8583}"
    # JA[8583]: 春奈？
    # [lay7 hide]
    # [lay5 hide]
    # [BG hide]
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    # [BG +70 → royal_room_night]
    $ dissolve_fx("royal_room_night", duration=1.0, hide=True, window_hide=True)
    # [TRANS   trans("crossfade", 1000)] — переход выполняется dissolve_fx
    # [lay7 +977 → ha 3 angry]
    $ show_sprites(("ha 3 angry"))
    voice "ch4.6_ha_008"
    ha "Kyaa! Hiraga-kun! You were right there…"
    # JA[1640]: きゃっ。 / 平賀くん。 / そこにいたんだ……。
    $ update_sympathy(20, char_key="haruna")
    # [lay7 +973 → ha 3]
    $ show_sprites(("ha 3"))
    # [lay5 +412 → s 5]
    $ show_sprites(("ha 3", "s 5"))
    voice "ch4.6_s_066"
    s "I just came to see how you were doing… Am I interrupting?"
    # JA[8584]: ちょっと、様子を見に来たんだけど。 / ……邪魔だったかな？
    voice "ch4.6_ha_009"
    ha "No, no. It's fine."
    # JA[1641]: ううん。 / 大丈夫だよ。
    voice "ch4.6_s_067"
    s "So, what song were you singing?"
    # JA[8585]: それで、なんの曲を歌ってたの？
    voice "ch4.6_ha_010"
    ha "It's what we were going to sing at our next choir practice."
    # JA[1642]: 今度の部活で歌うはずだった曲。
    # [lay7 +981 → ha 3 shy]
    $ show_sprites(("ha 3 shy", "s 5"))
    voice "ch4.6_ha_011"
    ha "But I didn't expect you to hear it… It's a little embarrassing."
    # JA[1643]: でも、平賀くんに聞かれるとは / 思ってなかったから……。 / ちょっと恥ずかしいな。
    # [lay5 +445 → s 6]
    $ show_sprites(("ha 3 shy", "s 6"))
    voice "ch4.6_s_068"
    s "Hey, you sounded great. Me, I can't sing a note."
    # JA[8586]: いや、うまかったよ。 / ほら、俺、全然歌が駄目だし。
    voice "ch4.6_ha_012"
    ha "That's not true at all… Ugh, so embarrassing."
    # JA[1644]: そんなことないよぅ……。 / もう、恥ずかしいなぁ。
    # [lay5 +412 → s 5]
    $ show_sprites(("ha 3 shy", "s 5"))
    voice "ch4.6_s_069"
    s "So you were in the school choir, Haruna?"
    # JA[8587]: 春奈って合唱部だったんだ？
    # [lay7 +973 → ha 3]
    $ show_sprites(("ha 3", "s 5"))
    voice "ch4.6_ha_013"
    ha "Yeah. Though I don't think I'm good enough for the main group."
    # JA[1645]: うん、そう。 / でも、メインメンバーになれるほど / 上手ではないかな？
    # [lay5 +445 → s 6]
    $ show_sprites(("ha 3", "s 6"))
    voice "ch4.6_s_070"
    s "Really? If it were up to me, you'd be in the main group for sure."
    # JA[8588]: そうかなぁ。 / 俺だったら、絶対メインメンバーに / 入れると思うけどなぁ。
    # [lay7 +975 → ha 3 happy]
    $ show_sprites(("ha 3 happy", "s 6"))
    voice "ch4.6_ha_014"
    ha "Thank you, Hiraga-kun."
    # JA[1646]: ありがとう、平賀くん。
    # [lay5 +412 → s 5]
    $ show_sprites(("ha 3 happy", "s 5"))
    voice "ch4.6_s_071"
    s "Are there choir competitions?"
    # JA[8589]: 合唱って大会があるの？
    # [lay7 +973 → ha 3]
    $ show_sprites(("ha 3", "s 5"))
    voice "ch4.6_ha_015"
    ha "Yeah, several. For the big ones, you compete in your district first, then your prefecture, and then you go on to nationals."
    # JA[1647]: うん、大会はいくつかあるよ。 / 大きな大会だと、地区大会があって、 / 県大会があって、全国大会があるの。
    voice "ch4.6_s_072"
    s "Wow, just like school sports."
    # JA[8590]: へー、運動部みたいだな。
    voice "ch4.6_ha_016"
    ha "Of course there are smaller ones too, but mostly everyone pushes for the big competitions, you know?"
    # JA[1648]: もちろん、小さい大会もあるけど、 / 大抵は大きな大会を目標に頑張ってる / って感じかな？
    # [lay7 +979 → ha 3 sad]
    $ show_sprites(("ha 3 sad", "s 5"))
    voice "ch4.6_ha_017"
    ha "But I guess I won't get to compete this year…"
    # JA[1649]: でも、今年の大会の参加は、無理だよね……。
    # [lay5 +418 → s 5 sad]
    $ show_sprites(("ha 3 sad", "s 5 sad"))
    voice "ch4.6_s_073"
    s "…{#p1i_778}"
    # JA[8591]: ……。
    # [lay5 +445 → s 6]
    $ show_sprites(("ha 3 sad", "s 6"))
    voice "ch4.6_s_074"
    s "H-hey, Haruna, do you ever go out for karaoke?"
    # JA[8592]: そ、そうだ。 / 春奈ってカラオケに行くの？
    # [lay7 +973 → ha 3]
    $ show_sprites(("ha 3", "s 6"))
    voice "ch4.6_ha_018"
    ha "Karaoke? Hmm, sometimes… maybe. How about you, Hiraga-kun?"
    # JA[1650]: カラオケ？ / うーん、たまに……かな。 / 平賀くんは？
    # [lay5 +412 → s 5]
    $ show_sprites(("ha 3", "s 5"))
    voice "ch4.6_s_075"
    s "Me too, sometimes…"
    # JA[8593]: 俺もたまに……。
    voice "ch4.6_ha_019"
    ha "What kind of songs do you sing, Hiraga-kun?"
    # JA[1651]: 平賀くんはどんな歌を歌うの？
    # [lay5 +445 → s 6]
    $ show_sprites(("ha 3", "s 6"))
    voice "ch4.6_s_076"
    s "Hmm… let me think…"
    # JA[8594]: そうだなぁ……。

    # ---- 【選択肢】 ----
    menu:
        "Japanese songs, I guess.":
            # JA: 邦楽かなぁ
            # ==== SCENE 1095 ====
            # [lay7 +973 → ha 3]
            # [lay5 +445 → s 6]

            # [BG +70 → royal_room_night]
            $ fade_fx("royal_room_night", new_music="t10")
            # [lay5 +414 → s 5 happy]
            $ show_sprites(("ha 3", "s 5 happy"))
            voice "ch4.6_s_077"
            s "Mostly Japanese songs, I guess. Lots of those get everyone singing along."
            # JA[8595]: やっぱり邦楽かなぁ。 / みんなで盛り上がれる歌が多いしね。
            # [lay7 +979 → ha 3 sad]
            $ show_sprites(("ha 3 sad", "s 5 happy"))
            voice "ch4.6_ha_020"
            ha "Hmm, I see. I can never quite keep up with popular songs."
            # JA[1652]: ふーん、そうなんだ。 / 私、流行の歌ってどうもついていけなくって。
            # [lay5 +412 → s 5]
            $ show_sprites(("ha 3 sad", "s 5"))
            voice "ch4.6_s_078"
            s "They play them all the time in convenience stores. Just listen and you'll pick them up without even trying."
            # JA[8596]: コンビニだったら有線で曲が流れるし、 / それを聞いてれば自然と覚えるって。
            # [lay7 +975 → ha 3 happy]
            $ show_sprites(("ha 3 happy", "s 5"))
            voice "ch4.6_ha_021"
            ha "Oh, that's a handy trick!"
            # JA[1653]: へー。 / それは生活の知恵だね。
            # [lay5 +447 → s 6 happy]
            $ show_sprites(("ha 3 happy", "s 6 happy"))
            voice "ch4.6_s_079"
            s "Haha."
            # JA[8597]: はははっ。
        "Western songs, maybe.":
            # JA: 洋楽かな
            # ==== SCENE 1096 ====
            # [lay7 +973 → ha 3]
            $ show_sprites(("ha 3", "s 6 happy"))
            # [lay5 +445 → s 6]
            $ show_sprites(("ha 3", "s 6"))

            # [BG +70 → royal_room_night]
            $ fade_fx("royal_room_night", new_music="t10")
            # [lay5 +412 → s 5]
            $ show_sprites(("ha 3", "s 5"))
            voice "ch4.6_s_080"
            s "Actually, I sing Western songs."
            # JA[8598]: 実は洋楽を歌ってるんだ。
            # [lay7 +975 → ha 3 happy]
            $ show_sprites(("ha 3 happy", "s 5"))
            voice "ch4.6_ha_022"
            ha "Eh, you sing in English? You're good at English, Hiraga-kun?"
            # JA[1654]: え、英語で歌うんだよね。 / 平賀くん、英語得意なんだ？
            $ update_sympathy(10, char_key="haruna")
            # [lay5 +445 → s 6]
            $ show_sprites(("ha 3 happy", "s 6"))
            voice "ch4.6_s_081"
            s "Well… I think I get the gist of the lyrics…"
            # JA[8599]: いやー。 / 意味はそれっぽく理解してるつもりだけど……、
            # [lay5 +447 → s 6 happy]
            $ show_sprites(("ha 3 happy", "s 6 happy"))
            voice "ch4.6_s_082"
            s "But mostly I just copy the way they sing and hope it sounds right."
            # JA[8600]: 結局はイントネーションをまねしながら、 / それっぽく歌ってるだけかな？
            # [lay7 +973 → ha 3]
            $ show_sprites(("ha 3", "s 6 happy"))
            voice "ch4.6_ha_023"
            ha "Even so, that's amazing."
            # JA[1655]: それでもすごいよ。
        "Actually, I mostly just listen.":
            # JA: 実は聞いてるだけ
            # ==== SCENE 1097 ====
            # [lay7 +973 → ha 3]
            # [lay5 +445 → s 6]
            $ show_sprites(("ha 3", "s 6"))

            # [BG +70 → royal_room_night]
            $ fade_fx("royal_room_night", new_music="t10")
            # [lay5 +451 → s 6 sad]
            $ show_sprites(("ha 3", "s 6 sad"))
            voice "ch4.6_s_083"
            s "Actually, I mostly just listen. I don't sing much…"
            # JA[8601]: 実は聞いてるのがほとんど。 / あまり歌ってないなぁ……。
            # [lay7 +979 → ha 3 sad]
            $ show_sprites(("ha 3 sad", "s 6 sad"))
            voice "ch4.6_ha_024"
            ha "That's a waste, though. You came all the way to sing."
            # JA[1656]: それってもったいないよ。 / せっかく歌いに来たんだし。
            $ update_sympathy(-10, char_key="haruna")
            # [lay5 +418 → s 5 sad]
            $ show_sprites(("ha 3 sad", "s 5 sad"))
            voice "ch4.6_s_084"
            s "I just don't feel confident about singing."
            # JA[8602]: 歌ってどうも自信がなくて。
            # [lay7 +973 → ha 3]
            $ show_sprites(("ha 3", "s 5 sad"))
            voice "ch4.6_ha_025"
            ha "They say if you start by singing along with other people, you pick up a sense of pitch. How about we try singing together?"
            # JA[1657]: 他人に合わせて歌うことから始めれば、 / 音感がついてくるっていうよ。 / 一緒に歌ってみるのはどうかな？
            # [lay5 +445 → s 6]
            $ show_sprites(("ha 3", "s 6"))
            voice "ch4.6_s_085"
            s "D-do you think so?"
            # JA[8603]: そ、そうかな？

    # ==== SCENE 1098 (переход после вариантов) ====
    # [lay7 +975 → ha 3 happy]
    $ show_sprites(("ha 3 happy", "s 6"))
    # [lay5 +447 → s 6 happy]
    $ show_sprites(("ha 3 happy", "s 6 happy"))

    # [BG +70 → royal_room_night]
    $ fade_fx("royal_room_night", new_music="t10")
    # [lay7 +973 → ha 3]
    $ show_sprites(("ha 3", "s 6 happy"))
    voice "ch4.6_ha_026"
    ha "Hiraga-kun."
    # JA[1658]: 平賀くん。
    # [lay5 +412 → s 5]
    $ show_sprites(("ha 3", "s 5"))
    voice "ch4.6_s_086"
    s "Hm?{#ch4.6_v8604}"
    # JA[8604]: うん？
    # [lay7 +975 → ha 3 happy]
    $ show_sprites(("ha 3 happy", "s 5"))
    voice "ch4.6_ha_027"
    ha "If we make it back to Japan, let's go out for karaoke together, okay?"
    # JA[1659]: 日本に帰れたら、一緒にカラオケ行こうね。
    # [lay5 +414 → s 5 happy]
    $ show_sprites(("ha 3 happy", "s 5 happy"))
    voice "ch4.6_s_087"
    s "Yeah. Definitely."
    # JA[8605]: ああ。 / 絶対行こうな。
    voice "ch4.6_ha_028"
    ha "Yes. It's a promise."
    # JA[1660]: うん。 / 約束だよ。
    stop music fadeout 1.0
    # [lay7 hide]
    $ show_sprites(("s 5 happy"))
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    $ fade_fx("black")
    # [COFFEE] → pause(1.0)
    pause 1.0

    # [移動] → next(269): сцена 269 — глава 5, НЕ портируется
    return

label date_henrietta_ch4_6:
    # ==== SCENE 268 (мост): в PS2 не проигрывается (dateDone → next(1099) прямо)
    # текст мысли канонически сохранён здесь (ACCEPTABLE ADAPTATION)
    th "Since I'm here anyway, maybe I'll take a walk around the castle…{#ch4.6_th_017}"
    # JA: （せっかくだから、お城の中でも / 　歩いてみるか……）

    # ==== SCENE 1099 ====
    # [BG +64 → royal_hallway_night]
    $ fade_fx("royal_hallway_night", new_music="t20")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется fade_fx
    # [lay5 +418 → s 5 sad]
    $ show_sprites(("s 5 sad"))
    voice "ch4.6_s_088"
    s "…Hmm~."
    # JA[8606]: ……う～ん。
    # [lay5 x=224]
    # [lay19 +940 → d 1]
    $ show_sprites(("d 1", "s 5 sad"))
    voice "ch4.6_d_009"
    d "What's up, partner? You keep going around in circles."
    # JA[1209]: どうした、相棒？ / 同じところをぐるぐる回って。
    # [lay5 +451 → s 6 sad]
    $ show_sprites(("d 1", "s 6 sad"))
    voice "ch4.6_s_089"
    s "I can't find my way back to my own room…"
    # JA[8607]: 自分の部屋にたどり着けない……。
    # [lay19 +946 → d 1 sad]
    $ show_sprites(("d 1 sad", "s 6 sad"))
    voice "ch4.6_d_010"
    d "Whoa, hold on there, partner! That's pathetic even for you."
    # JA[1210]: おいおいおいおいっ。 / 相棒、そりゃいくらなんでも情けなさすぎだろ。
    # [lay19 +942 → d 1 happy]
    $ show_sprites(("d 1 happy", "s 6 sad"))
    voice "ch4.6_d_011"
    d "So how about we just camp out somewhere around here? By morning, someone will pick us up, right?"
    # JA[1211]: そいじゃあ、どこかそこいら辺で / 野宿でもすっか？ / 朝になれば、誰かが拾ってくれるだろ？
    # [lay5 +416 → s 5 angry]
    $ show_sprites(("d 1 happy", "s 5 angry"))
    voice "ch4.6_s_090"
    s "Are you kidding me? They went and prepared a bed for me, and you want me to camp out? No way."
    # JA[8608]: 冗談じゃねーって。 / せっかくベッドも用意してもらったのに、 / 野宿なんてありえないだろ？
    # [lay5 hide]
    $ show_sprites(("d 1 happy"))
    # [lay19 hide]
    $ show_sprites(None)
    stop music fadeout 1.0
    pause(1.0)
    $ play_bgm("t9", fadein=1.0, restart=True)
    voice "ch4.6_h_008"
    unk_h "Oh…? That voice…"
    # JA[321]: あら……その声はっ……。
    # [lay5 +418 → s 5 sad]
    $ show_sprites(("s 5 sad"))
    voice "ch4.6_s_091"
    s "Eh?{#ch4.6_v8609}"
    # JA[8609]: え？
    # [lay5 x=224]
    # [lay8 +788 → h 3 happy]
    $ show_sprites(("h 3 happy", "s 5 sad"))
    voice "ch4.6_h_009"
    h "Oh, I knew it was you! Good evening, familiar."
    # JA[322]: まぁ、やっぱり！ / こんばんは、使い魔さん。
    $ update_sympathy(50, char_key="henrietta")
    # [lay5 +412 → s 5]
    $ show_sprites(("h 3 happy", "s 5"))
    voice "ch4.6_s_092"
    s "Good evening, Your Highness."
    # JA[8610]: こんばんは、お姫さま。
    # [lay8 +786 → h 3]
    $ show_sprites(("h 3", "s 5"))
    voice "ch4.6_h_010"
    h "Is something wrong? What brings you out into the castle halls so late at night?"
    # JA[323]: どうしたんですか？ / こんな夜更けに城内を歩いてるなんて。
    # [lay5 +451 → s 6 sad]
    $ show_sprites(("h 3", "s 6 sad"))
    voice "ch4.6_s_093"
    s "N-no, it's, um…"
    # JA[8611]: いえ、その、あの。
    # [lay19 +946 → d 1 sad]
    $ show_sprites(("h 3", "d 1 sad", "s 6 sad"))
    voice "ch4.6_d_012"
    d "Well, Your Majesty, it seems my poor partner's gone and got himself lost in the castle."
    # JA[1212]: 聞いてくださいよ、女王陛下。 / あわれな相棒が、城の中で迷子に / なっちまったみたいなんです。
    # [lay8 +788 → h 3 happy]
    $ show_sprites(("h 3 happy", "d 1 sad", "s 6 sad"))
    voice "ch4.6_h_011"
    h "Oh my. Does this sword talk?"
    # JA[324]: あらあら。 / この剣はしゃべるのかしら？
    # [lay19 +948 → d 1 shy]
    $ show_sprites(("h 3 happy", "d 1 shy", "s 6 sad"))
    voice "ch4.6_d_013"
    d "Why, I'm honored that you'd take an interest in me! Derflinger, at your service."
    # JA[1213]: 俺っちに気をかけてくれるとは / なんとすばらしい。 / デルフリンガーと申します。
    # [lay19 hide]
    $ show_sprites(("h 2 happy", "s 6 sad"))
    # [lay5 +416 → s 5 angry]
    $ show_sprites(("h 3 happy", "s 5 angry"))
    voice "ch4.6_s_094"
    s "Hey, Derf! Keep that to yourself!"
    # JA[8612]: こら！ / デルフ、余計なことを言うなって。
    # [lay8 +786 → h 3]
    $ show_sprites(("h 3", "s 5 angry"))
    voice "ch4.6_h_012"
    h "I envy Louise. She has so many interesting people around her."
    # JA[325]: まあ、ルイズの周りは面白い人が多くて、 / うらやましいです。
    # [lay8 +788 → h 3 happy]
    $ show_sprites(("h 3 happy", "s 5 angry"))
    voice "ch4.6_h_013"
    h "Very well, I'll show you the way. Stay close, won't you?"
    # JA[326]: 分かりました。 / それでは案内しますわ。 / ちゃんと、わたくしに付いてきてくださいね？
    # [lay5 +412 → s 5]
    $ show_sprites(("h 3 happy", "s 5"))
    voice "ch4.6_s_095"
    s "Y-yes. Thank you."
    # JA[8613]: は、はい。 / よろしくお願いします。
    # [lay8 hide]
    $ show_sprites(("s 5"))
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    # [BG +90 → sky_night]
    $ dissolve_fx("sky_night", duration=1.0, hide=True, window_hide=True, type="cg")
    # [TRANS   trans("crossfade", 1000)] — переход выполняется dissolve_fx
    th "…\n…\n…"
    # JA: ………。 / ……。 / …。
    # [BG hide]
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    # [BG +64 → royal_hallway_night]
    $ dissolve_fx("royal_hallway_night", duration=1.0, hide=True, window_hide=True)
    # [TRANS   trans("crossfade", 1000)] — переход выполняется dissolve_fx
    # [lay5 +412 → s 5]
    $ show_sprites(("s 5"))
    # [lay8 +792 → h 3 sad]
    $ show_sprites(("h 3 sad", "s 5"))
    voice "ch4.6_h_014"
    h "You know, familiar, Louise isn't as strong as she looks. She needs someone to lean on."
    # JA[327]: 使い魔さん。 / ルイズは、ああ見えて誰かが / 支えてあげないといけない弱い子だから。
    # [lay8 +786 → h 3]
    $ show_sprites(("h 3", "s 5"))
    voice "ch4.6_h_015"
    h "You'll keep looking out for her, won't you?"
    # JA[328]: ルイズとは、これからも仲良くしてやって / くださいね？
    # [lay5 +451 → s 6 sad]
    $ show_sprites(("h 3", "s 6 sad"))
    voice "ch4.6_s_096"
    s "…Louise? Really? She doesn't seem fragile to me."
    # JA[8614]: ……あのルイズが、ですか？ / ふーん、どう見ても弱い子には見えないけど。
    # [lay8 +792 → h 3 sad]
    $ show_sprites(("h 3 sad", "s 6 sad"))
    voice "ch4.6_h_016"
    h "It's true. I can see how lost she's been since she gained the power of the Void."
    # JA[329]: 本当です。 / 正直、虚無の力を手にして戸惑っている姿が / 見て分かります。
    # [lay8 +786 → h 3]
    $ show_sprites(("h 3", "s 6 sad"))
    voice "ch4.6_h_017"
    h "Louise doesn't say so herself, but she must be fighting her fears every single day."
    # JA[330]: ルイズは自らあまり言いませんが、 / 本当は日々不安と戦ってるはずなのです。
    # [lay5 +412 → s 5]
    $ show_sprites(("h 3", "s 5"))
    voice "ch4.6_s_097"
    s "All right. If you say so, Your Highness, I'll believe you… Or at least I'll try…"
    # JA[8615]: 分かりました。 / お姫さまがそこまでいうのなら、信じる…… / ようにしたいなぁ……。
    # [lay8 +788 → h 3 happy]
    $ show_sprites(("h 3 happy", "s 5"))
    voice "ch4.6_h_018"
    h "My, you are honest, aren't you, familiar?"
    # JA[331]: まぁ、使い魔さんって正直なんですね。
    # [lay5 +445 → s 6]
    $ show_sprites(("h 3 happy", "s 6"))
    voice "ch4.6_s_098"
    s "Ahhh…"
    # JA[8616]: いやぁ……。
    # [lay8 +792 → h 3 sad]
    $ show_sprites(("h 3 sad", "s 6"))
    voice "ch4.6_h_019"
    h "I envy Louise for having such a kind familiar by her side. I'm always alone…"
    # JA[332]: ルイズはうらやましいです。 / こんな優しい使い魔さんが居てくれて。 / わたくしはいつも１人ぼっち……。
    # [lay5 +412 → s 5]
    $ show_sprites(("h 3 sad", "s 5"))
    voice "ch4.6_s_099"
    s "Eh? You don't have any other friends?"
    # JA[8617]: え？ / 他に友達はいないんですか？
    # [lay8 +786 → h 3]
    $ show_sprites(("h 3", "s 5"))
    voice "ch4.6_h_020"
    h "No. When you're queen, everyone around you seems like an enemy, even your own subjects."
    # JA[333]: ええ。 / 女王ともなると、臣下も含めて、周りのすべてが / 敵のようなものですから。
    voice "ch4.6_h_021"
    h "So often I wish I had someone I could confide in. Just talking would take my mind off my troubles."
    # JA[334]: せめて、気を許せる話し相手でもいれば / 気も紛れる事だって、多々あるのですけどね。
    # [lay5 +418 → s 5 sad]
    $ show_sprites(("h 3", "s 5 sad"))
    voice "ch4.6_s_100"
    s "Everyone's an enemy… Huh. I guess you don't have it easy either, Your Highness."
    # JA[8618]: すべてが敵……かぁ。 / なんだかお姫さまも楽じゃないなぁって、 / 気がしてきますよ。
    # [lay8 +792 → h 3 sad]
    $ show_sprites(("h 3 sad", "s 5 sad"))
    voice "ch4.6_h_022"
    h "Everything changes so fast from one day to the next that even my memories of playing as a child are starting to fade."
    # JA[335]: 幼き頃、遊戯にいそしんでいた記憶も / どこかにかすんでしまう程に、 / 日々がめまぐるしく変わっているのです。
    # [lay8 +786 → h 3]
    $ show_sprites(("h 3", "s 5 sad"))
    voice "ch4.6_h_023"
    h "Of course, telling you all this won't change anything. Forgive me for complaining."
    # JA[336]: こんな事をあなたに対して言ったところで、 / 何にもならないんですけどね。 / ごめんなさい、なんだか愚痴っぽくて。
    th "Your Highness…{#ch4.6_th_019}"
    # JA: （お姫さま……）

    # ---- 【選択肢】 ----
    menu:
        "I'm on your side, Your Highness.":
            # JA: 俺はお姫さまの味方だ
            # ==== SCENE 1100 ====
            # [lay8 +786 → h 2]
            # [lay5 +418 → s 5 sad]

            # [BG +64 → royal_hallway_night]
            $ fade_fx("royal_hallway_night", new_music="t9")
            # [lay5 +451 → s 6 sad]
            $ show_sprites(("h 3", "s 6 sad"))
            voice "ch4.6_s_101"
            s "Well, you've got me on your side, Your Highness. If you're ever in trouble, I'd be glad to help."
            # JA[8619]: 俺はその、少なくともお姫さまの味方ですから。 / 何か困ったことがあったら、お力になれますよ？
            # [lay5 +412 → s 5]
            $ show_sprites(("h 3", "s 5"))
            voice "ch4.6_s_102"
            s "Louise probably thinks so too. At least, I believe she does."
            # JA[8620]: たぶん、ルイズもそう思っているはずです。 / 少なくとも、俺はそう信じていますし。
            # [lay8 +788 → h 3 happy]
            $ show_sprites(("h 3 happy", "s 5"))
            voice "ch4.6_h_024"
            h "Well, thank you so much!"
            # JA[337]: まぁ、ありがとうございますっ！
            $ update_sympathy(30, char_key="henrietta")
            # [lay8 +786 → h 3]
            $ show_sprites(("h 3", "s 5"))
            voice "ch4.6_h_025"
            h "But just having you listen to me ramble on like this has already made me feel so much better."
            # JA[338]: でも、使い魔さんに、このとりとめのない話を / 聞いていただいただけでも、 / 随分と気持ちが楽になりました。
            # [lay5 +451 → s 6 sad]
            $ show_sprites(("h 3", "s 6 sad"))
            voice "ch4.6_s_103"
            s "I see… Well, as long as you're feeling better, Your Highness, that's enough for me."
            # JA[8621]: そうですか……。 / でも、お姫さまが喜んでくれたのならそれで / 充分です。
        "Why not make Louise one of your advisers?":
            # JA: ルイズを側近に迎えたら？
            # ==== SCENE 1101 ====
            # [lay8 +786 → h 2]
            # [lay5 +418 → s 5 sad]
            $ show_sprites(("h 2", "s 5 sad"))

            # [BG +64 → royal_hallway_night]
            $ fade_fx("royal_hallway_night", new_music="t9")
            # [lay5 +412 → s 5]
            $ show_sprites(("h 3", "s 5"))
            voice "ch4.6_s_104"
            s "Couldn't you make Louise one of your closest advisers?"
            # JA[8622]: ルイズの事を、お姫さまの側近に置いてあげる / というのではダメなんですか？
            # [lay8 +792 → h 3 sad]
            $ show_sprites(("h 3 sad", "s 5"))
            voice "ch4.6_h_026"
            h "…In truth, I want nothing more. But that would be far too selfish of me."
            # JA[339]: ……本当はそうしたくて仕方がないのですけど。 / それは余りにもわたくしの身勝手 / というものです。
            # [lay8 +786 → h 3]
            $ show_sprites(("h 3", "s 5"))
            voice "ch4.6_h_027"
            h "I want Louise to live freely."
            # JA[340]: ルイズには、自由に生活して欲しいのです。
            # [lay8 +792 → h 3 sad]
            $ show_sprites(("h 3 sad", "s 5"))
            voice "ch4.6_h_028"
            h "I couldn't bear to have Louise spend her days as I do, trapped in a cage of stone and magic."
            # JA[341]: こうして日々、石壁と魔法の檻に囚われた生活を / ルイズにもさせるなんて、 / わたくしにはとてもできませんから。
            # [lay5 +451 → s 6 sad]
            $ show_sprites(("h 3 sad", "s 6 sad"))
            voice "ch4.6_s_105"
            s "I see.{#ch4.6_v8623}"
            # JA[8623]: そっかぁ。
        "You have to protect yourself.":
            # JA: 自分の身は自分で守らないと
            # ==== SCENE 1102 ====
            # [lay8 +786 → h 2]
            $ show_sprites(("h 2", "s 6 sad"))
            # [lay5 +418 → s 5 sad]
            $ show_sprites(("h 2", "s 5 sad"))

            # [BG +64 → royal_hallway_night]
            $ fade_fx("royal_hallway_night", new_music="t9")
            # [lay5 +451 → s 6 sad]
            $ show_sprites(("h 3", "s 6 sad"))
            voice "ch4.6_s_106"
            s "Maybe it's not my place to say this, but doesn't it depend on how you look at it, Your Highness?"
            # JA[8624]: 俺が言うのも何ですけど、 / それはお姫さま自身の考え方次第 / じゃないですか？
            # [lay8 +786 → h 2]
            voice "ch4.6_h_029"
            h "On how I see it…?"
            # JA[342]: 考え方次第……ですか？
            # [lay5 +412 → s 5]
            $ show_sprites(("h 3", "s 5"))
            voice "ch4.6_s_107"
            s "I think they'll always seem like enemies unless you make the first move."
            # JA[8625]: お姫さまから近寄っていかないと、 / いつまでも周りは敵のままじゃないかと / 思うんです。
            # [lay8 +792 → h 3 sad]
            $ show_sprites(("h 3 sad", "s 5"))
            voice "ch4.6_h_030"
            h "…{#p1i_778}"
            # JA[343]: ……。
            $ update_sympathy(-30, char_key="henrietta")
            # [lay5 +418 → s 5 sad]
            $ show_sprites(("h 3 sad", "s 5 sad"))
            voice "ch4.6_s_108"
            s "Of course, I'm not in your shoes, so I don't know how things got this way."
            # JA[8626]: そりゃ、俺はお姫さまじゃないから、 / 何が原因なのかは分かりませんけど。
            # [lay5 +412 → s 5]
            $ show_sprites(("h 3 sad", "s 5"))
            voice "ch4.6_s_109"
            s "But at least, the people who fought in the last war must have been fighting for you."
            # JA[8627]: でも、少なくとも前の戦争で戦ってくれた / 人達は、お姫さまのために戦ってくれた / はずです。
            # [lay5 +451 → s 6 sad]
            $ show_sprites(("h 3 sad", "s 6 sad"))
            voice "ch4.6_s_110"
            s "Sorry. I don't even know what I'm saying."
            # JA[8628]: すいません。 / 何言ってるんだか俺にも分からないや。
            # [lay8 +786 → h 3]
            $ show_sprites(("h 3", "s 6 sad"))
            voice "ch4.6_h_031"
            h "No, I understand what you're trying to tell me. I'll have to make an effort, too."
            # JA[344]: いいえ。 / その気持ち、確かにいただきました。 / わたくしも頑張らなければなりませんね。

    # ==== SCENE 1103 (переход после вариантов) ====
    # [lay8 +786 → h 2]
    # [lay5 +451 → s 6 sad]

    # [BG +64 → royal_hallway_night]
    $ fade_fx("royal_hallway_night", new_music="t9", sprites=("h 3", "s 6 sad",))
    # [lay8 +786 → h 2]
    voice "ch4.6_h_032"
    h "Ah, we've arrived. This is your room, familiar."
    # JA[345]: あ、着きましたね。 / ここが使い魔さんのお部屋です。
    # [lay5 +418 → s 5 sad]
    $ show_sprites(("h 3", "s 5 sad"))
    voice "ch4.6_s_111"
    s "Huh? We're here already? …How did I manage to get so lost?"
    # JA[8629]: あれ、もう着いたんですか。 / ……俺、なんであんなに迷ってたんだろ？
    # [lay19 +946 → d 1 sad]
    $ show_sprites(("h 3", "d 1 sad", "s 5 sad"))
    voice "ch4.6_d_014"
    d "Sheesh… What a disgrace."
    # JA[1214]: はぁ～あ、情けねぇこった。
    # [lay19 hide]
    $ show_sprites(("h 2", "s 5 sad"))
    # [lay8 +788 → h 3 happy]
    $ show_sprites(("h 3 happy", "s 5 sad"))
    voice "ch4.6_h_033"
    h "Hehe, so much of the castle looks alike. It's easy to get lost."
    # JA[346]: ふふ、お城の中は似たような場所が / 多いですから、仕方ありませんよ。
    # [lay8 +786 → h 3]
    $ show_sprites(("h 3", "s 5 sad"))
    voice "ch4.6_h_034"
    h "Then good night, familiar."
    # JA[347]: それでは使い魔さん、おやすみなさい。
    # [lay5 +412 → s 5]
    $ show_sprites(("h 3", "s 5"))
    voice "ch4.6_s_112"
    s "Thank you so much. Good night, Your Highness."
    # JA[8630]: どうもありがとうございました。 / おやすみなさい、お姫さま。
    stop music fadeout 1.0
    # [lay8 hide]
    $ show_sprites(("s 5"))
    # [lay5 hide]
    $ show_sprites(None)
    # [BG hide]
    $ fade_fx("black")
    # [COFFEE] → pause(1.0)
    pause 1.0

    # [移動] → next(269): сцена 269 — глава 5, НЕ портируется
    return
