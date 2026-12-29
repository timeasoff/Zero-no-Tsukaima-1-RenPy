# Глава 12, часть 4 (сцены 544–548): финал, Луиза и её фамильяр.
# Источник: ps2_source/chapters/chapter_13_もう一人のハルナ.txt (SCENE 544-548).

label ch12_4:
    $ show_sprites(None)

label ch12_4_scene_544:

    call ps2_movie_1 from _call_movie_1_544
    # [BG       stage    image=+88, level=200]
    $ fade_fx("sky", type="cg", new_music="t3")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+4]
    # サイト：（ひとたび士気と統制を失った敵の部隊は
    th "Once the enemy lost heart and their ranks fell into disarray, their resistance crumbled with surprising ease…{#ch12_s_135}"

    # サイト：（脱出した部隊ともども次々と鎮圧され、
    th "One unit after another was subdued and surrendered, even those that had managed to escape.{#ch12_s_136}"

    # サイト：（こうして、トリスタニアを舞台にした
    th "And so the curtain fell, for now, on the plot that had unfolded in Tristania. It left deep scars…{#ch12_s_137}"

    # サイト：（俺達はかりそめながらも
    th "And we regained a temporary peace…{#ch12_s_138}"

    # サイト：（春奈の催眠魔法を直すには長い時間がかかる
    th "We were told it would take a long time to break the hypnotic spell, so Haruna and Akina would have to share a body for a while.{#ch12_s_139}"

    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # null：………。 (no voice — пропущено по образцу ch11_2)
    th "……… …… …{#dupmerge_0023}"
    # [BG       stage    image=+35, level=200]
    $ fade_fx("royal_reception_room")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay7     image=+957, level=160, dir=1A]
    # ハルナ：私が王宮に、ですか？  [voice 1822]
    $ show_sprites(("ha 1 sad",))
    voice "ch12_ha_031"
    ha "Me? At the palace?{#ch12_ha_031}"

    # [SPRITE   lay7     x=-96, y=0]
    # [SPRITE   lay8     image=+764, level=160, dir=1A]
    # アンリエッタ：ええ、そうです。  [voice 433]
    $ show_sprites(("ha 1 sad", "h 1"))
    voice "ch12_h_016"
    h "Yes, that's right.{#ch12_h_016}"

    # アンリエッタ：正確には、わたくし達は、
    voice "ch12_h_017"
    h "More precisely, we need the Akina inside you.{#ch12_h_017}"

    # [LAYER    white    image=+2, level=0]
    $ flash_fx(sprites=("ak 1 happy", "h 1"), flash_timing=(1.0, 0.0, 1.0))
    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # [SPRITE   lay7     hide]
    # [SPRITE   lay8     image=+764, level=160, dir=1A]
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # アキナ：このあたしをどうしようっていうんだい？  [voice 43]

    voice "ch12_ak_077"
    ak "What do you want with me?{#ch12_ak_077}"

    # [SPRITE   lay8     hide]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：うわっ、アキナ！
    $ show_sprites(("ak 1 happy", "s 2 angry"))
    voice "ch12_s_140"
    s "Whoa, Akina! Don't just pop out like that.{#ch12_s_140}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay8     image=+764, level=160, dir=1A]
    # アンリエッタ：この国の現状をご存知ですわね。  [voice 435]
    $ show_sprites(("ak 1 happy", "h 1"))
    voice "ch12_h_018"
    h "You know the situation in this country, don't you?{#ch12_h_018}"

    # アンリエッタ：そこで、あなたの力を貸して
    voice "ch12_h_019"
    h "That's why I'd like to ask you to put your powers at our service, even if you never asked for them.{#ch12_h_019}"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：で、でも、姫さま。  [voice 4877]
    $ show_sprites(("l 1", "h 1"))
    voice "ch12_l_079"
    l "B-But, Your Highness…{#ch12_l_079}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：このアキナは……その……、
    $ show_sprites(("l 1 sad", "h 1"))
    voice "ch12_l_080"
    l "But Akina… well, as you said, she was working for Weatherby. Doesn't that concern you?{#ch12_l_080}"

    # アンリエッタ：ミス・ウェザリーですか。
    voice "ch12_h_020"
    h "Miss Weatherby? I understand they never found her. We still don't know whether she's alive.{#ch12_h_020}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：ウェザリー様……。  [voice 44]
    $ show_sprites(("ak 1 sad", "h 1"))
    voice "ch12_ak_078"
    ak "Weatherby-sama…{#m_shared_8924}"

    # アキナ：もともと貴族であったウェザリー様は
    voice "ch12_ak_079"
    ak "Weatherby-sama told me the Kingdom of Tristain had suddenly stripped her of her noble rank.{#ch12_ak_079}"

    # アキナ：なみなみならぬ魔法の力をレコン・キスタに
    voice "ch12_ak_080"
    ak "The Reconquista recognized Weatherby-sama's extraordinary magical gifts…{#ch12_ak_080}"

    # アキナ：今回の作戦の成功と引き換えに、
    voice "ch12_ak_081"
    ak "…and promised to restore her noble rank if the operation succeeded.{#ch12_ak_081}"

    # [SPRITE   lay8     image=+770, level=160, dir=1A]
    # アンリエッタ：ミス・ウェザリーは分かっていなかったのです。
    $ show_sprites(("ak 1 sad", "h 1 sad"))
    voice "ch12_h_021"
    h "Miss Weatherby failed to understand that the mind-altering spell she used on you is forbidden in this country…{#ch12_h_021}"

    # [SPRITE   lay8     image=+768, level=160, dir=1A]
    # アンリエッタ：その禁忌にふれたのが貴族剥奪の
    $ show_sprites(("ak 1 sad", "h 1 angry"))
    voice "ch12_h_022"
    h "…and that she lost her title for breaking that very law.{#ch12_h_022}"

    # アキナ：……。
    ak "…{#ch12_ak_082}"

    # [SPRITE   lay21    image=+1017, level=160, dir=1A]
    # アキナ：分かりました、女王陛下。
    $ show_sprites(("ak 1", "h 1 angry"))
    voice "ch12_ak_083"
    ak "Understood, Your Majesty. If I'll do, I'll take the job.{#ch12_ak_083}"

    # アキナ：もしかしたら、ウェザリー様の名誉を
    voice "ch12_ak_084"
    ak "I thought I might be able to restore some of Weatherby-sama's honor.{#ch12_ak_084}"

    # [SPRITE   lay8     image=+764, level=160, dir=1A]
    # アンリエッタ：……そうですか。  [voice 440]
    $ show_sprites(("ak 1", "h 1"))
    voice "ch12_h_023"
    h "…Is that so.{#ch12_h_023}"

    # [SPRITE   lay8     image=+770, level=160, dir=1A]
    # アンリエッタ：あら、でも城勤めとなると、
    $ show_sprites(("ak 1", "h 1 sad"))
    voice "ch12_h_024"
    h "Oh, but if you're to serve at court, you'll have to mind your language.{#ch12_h_024}"

    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # アキナ：あははは……。
    $ show_sprites(("ak 1 happy", "h 1 sad"))
    voice "ch12_ak_085"
    ak "Ahahaha… As for manners, I suppose I can leave that to Haruna.{#ch12_ak_085}"

    # [SPRITE   lay8     image=+764, level=160, dir=1A]
    # アンリエッタ：なるほど。  [voice 442]
    $ show_sprites(("ak 1 happy", "h 1"))
    voice "ch12_h_025"
    h "I see.{#ch12_h_025}"

    # サイト：（……ん、待てよ？
    th "Hm, wait a second. Haruna was…{#ch12_s_141}"

    # サイト：（礼儀作法は大丈夫だけど
    th "She's fine with manners, but she can't do housework at all, can she…{#ch12_s_142}"

    menu:
        "Mention it, just in case?{#ch12_4_c_544_1}":
            jump ch12_4_scene_545
        "Ah, never mind…{#ch12_4_c_544_2}":
            jump ch12_4_scene_546
        "Don't blame me later…{#ch12_4_c_544_3}":
            jump ch12_4_scene_547

label ch12_4_scene_545:

    # [SPRITE   lay8     image=+764, level=160, dir=1A]
    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # [BGM      bgm      play=+4]

    # [BG       stage    image=+35, level=200]
    $ fade_fx("royal_reception_room", new_music="t3")
    # [SPRITE   lay21    hide]
    # [SPRITE   lay8     hide]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：でも、春奈ってまったく家事が
    $ show_sprites(("s 4 sad",))
    voice "ch12_s_143"
    s "But Haruna couldn't do any housework at all, could she?{#ch12_s_143}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：あ、そういえば。  [voice 4879]
    $ show_sprites(("l 1", "s 4 sad"))
    voice "ch12_l_081"
    l "Ah, now that you mention it.{#ch12_l_081}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [SPRITE   lay8     image=+764, level=160, dir=1A]
    # アンリエッタ：別に気にせずともかまいません。
    $ show_sprites(("h 1",))
    voice "ch12_h_026"
    h "There's no need to worry. She can learn here at the palace.{#ch12_h_026}"

    # アンリエッタ：わたくしから侍女に、少々の不都合には
    voice "ch12_h_027"
    h "I'll ask the maids to turn a blind eye to a few little mishaps…{#ch12_h_027}"

    # サイト：（……大丈夫かな？
    th "Is that really a good idea? I hope the princess doesn't regret it…{#ch12_s_144}"

    # [SPRITE   lay8     hide]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # → next scene 548
    jump ch12_4_scene_548

label ch12_4_scene_546:

    # [SPRITE   lay8     image=+764, level=160, dir=1A]
    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # [BGM      bgm      play=+4]

    # [BG       stage    image=+35, level=200]
    $ fade_fx("royal_reception_room", new_music="t3")
    # サイト：（ま、いいか……。
    $ show_sprites(("ak 1 happy", "h 1"))
    th "Oh, well… Better not think too hard about it.{#ch12_s_145}"

    # サイト：（そういえば、いくら催眠術だからって、
    th "Still, even with hypnosis, how did Haruna suddenly become a first-class terrorist?{#ch12_s_146}"

    # サイト：（もしかしてああ見えて、
    th "Maybe she's secretly a weapons nut?{#ch12_s_147}"

    # [SPRITE   lay21    image=+1021, level=160, dir=1A]
    # アキナ：サイト、その顔は失礼なことを考えてる顔だね。  [voice 51]
    $ show_sprites(("ak 1 angry", "h 1"))
    voice "ch12_ak_086"
    ak "Saito, I can tell by that look on your face you're thinking something rude.{#ch12_ak_086}"

    # サイト：（……うっ、なんで分かったんだろう。
    th "Ugh, how did she know? Akina's too sharp.{#ch12_s_148}"

    # [SPRITE   lay8     hide]
    # [SPRITE   lay21    hide]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # → next scene 548
    jump ch12_4_scene_548

label ch12_4_scene_547:

    # [SPRITE   lay8     image=+764, level=160, dir=1A]
    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # [BGM      bgm      play=+4]

    # [BG       stage    image=+35, level=200]
    $ fade_fx("royal_reception_room", new_music="t3")
    # サイト：（し、知らないぞ……。
    $ show_sprites(("ak 1 happy", "h 1"))
    th "D-Don't blame me later… Haruna really is hopeless at housework.{#ch12_s_149}"

    # [SPRITE   lay8     hide]
    # [SPRITE   lay21    hide]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # → next scene 548
    jump ch12_4_scene_548

label ch12_4_scene_548:

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # [BGM      bgm      play=+4]

    # [BG       stage    image=+35, level=200]
    $ fade_fx("royal_reception_room", new_music="t3")
    # サイト：そ、そういえば、これからの春奈とアキナの
    $ show_sprites(("s 4 sad",))
    voice "ch12_s_150"
    s "B-By the way, what's going to happen to Haruna and Akina from now on?{#ch12_s_150}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay8     image=+803, level=160, dir=2A]
    # アンリエッタ：宮廷治療士が言うには、症例が少ないので
    $ show_sprites(("h 4 sad", "s 4 sad"))
    voice "ch12_h_028"
    h "The court healer says cases like this are too rare to make a definite prognosis…{#ch12_h_028}"

    # [SPRITE   lay8     image=+797, level=160, dir=2A]
    # アンリエッタ：時間をかけて少しづつ回復していく
    $ show_sprites(("h 4", "s 4 sad"))
    voice "ch12_h_029"
    h "But she should recover little by little, given time.{#ch12_h_029}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：そうですか。  [voice 9298]
    $ show_sprites(("h 4", "s 2"))
    voice "ch12_s_151"
    s "I see.{#ch12_s_151}"

    # [BGM      bgm      stop=1000]

    # [SPRITE   lay8     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+88, level=200]
    $ fade_fx("sky", type="cg", stop_music=True)
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # null：………。 (no voice — пропущено по образцу ch11_2)
    th "……… …… …{#dupmerge_0023}"
    # [BG       stage    image=+62, level=200]
    $ fade_fx("royal_hallway", new_music="t16")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+17]
    # [SPRITE   lay21    image=+1017, level=160, dir=1A]
    # アキナ：じゃあな、サイト。  [voice 52]
    $ show_sprites(("ak 1",))
    voice "ch12_ak_087"
    ak "Well then, see you, Saito.{#ch12_ak_087}"

    # [LAYER    white    image=+2, level=0]
    $ flash_fx(sprites=("ha 4 sad",), flash_timing=(1.0, 0.0, 1.0))
    # [SPRITE   lay21    hide]
    # [SPRITE   lay7     image=+990, level=160, dir=2A]
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # ハルナ：いろいろ迷惑かけちゃって……ごめんね。  [voice 1823]

    voice "ch12_ha_032"
    ha "I'm sorry for all the trouble I caused…{#ch12_ha_032}"

    # [SPRITE   lay7     x=-96, y=0]
    # [SPRITE   lay5     image=+436, level=160, dir=2B]
    # サイト：き、気にすんなって！  [voice 9299]
    $ show_sprites(("ha 4 sad", "s 4 happy"))
    voice "ch12_s_152"
    s "D-Don't worry about it!{#ch12_s_152}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：でも、寂しくなるな。
    $ show_sprites(("ha 4 sad", "s 4 sad"))
    voice "ch12_s_153"
    s "It's going to be lonely, though. Just one person leaving, and it feels like I'm saying goodbye to two.{#ch12_s_153}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay1     image=+304, level=160, dir=1A]
    # ルイズ：逢おうと思えばいつでも逢えるわよ。
    $ show_sprites(("l 1 happy", "s 4 sad"))
    voice "ch12_l_082"
    l "You can visit whenever you like. It's not far from the academy to Tristania.{#ch12_l_082}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：そ、そうだよな。  [voice 9301]
    $ show_sprites(("l 1 happy", "s 2"))
    voice "ch12_s_154"
    s "Y-Yeah, you're right.{#ch12_s_154}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay8     image=+764, level=160, dir=1A]
    # アンリエッタ：では、そろそろ……。  [voice 447]
    $ show_sprites(("l 1 happy", "h 1"))
    voice "ch12_h_030"
    h "Then, it's about time…{#ch12_h_030}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：……あ、そうそう。
    $ show_sprites(("l 1", "h 1"))
    voice "ch12_l_083"
    l "Oh, right. Haruna.{#ch12_l_083}"

    # [SPRITE   lay8     hide]
    # [SPRITE   lay7     image=+951, level=160, dir=1A]
    # ハルナ：……なんですか？  [voice 1824]
    $ show_sprites(("l 1", "ha 1"))
    voice "ch12_ha_033"
    ha "…What is it?{#ch12_ha_033}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：このバカ犬は、一生わたしの使い魔だからね！  [voice 4882]
    $ show_sprites(("l 3 angry", "ha 1"))
    voice "ch12_l_084"
    l "This stupid dog is my familiar for life, you know!{#ch12_l_084}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：い、いきなり何言ってんだ。  [voice 9302]
    $ show_sprites(("l 3 angry", "s 4 sad"))
    voice "ch12_s_155"
    s "Wh-Where did that come from?{#ch12_s_155}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：これだけは、はっきりさせておかないとね。  [voice 4883]
    $ show_sprites(("l 1", "s 4 sad"))
    voice "ch12_l_085"
    l "I just wanted to make that clear.{#ch12_l_085}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay7     image=+953, level=160, dir=1A]
    # ハルナ：でも、恋愛は関係ないですよ！  [voice 1825]
    $ show_sprites(("l 1", "ha 1 happy"))
    voice "ch12_ha_034"
    ha "But that has nothing to do with who he falls in love with!{#ch12_ha_034}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：え？  [voice 4884]
    $ show_sprites(("l 1 sad", "ha 1 happy"))
    voice "ch12_l_086"
    l "Eh?{#ch12_l_086}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay8     image=+797, level=160, dir=2A]
    # アンリエッタ：あら。  [voice 448]
    $ show_sprites(("h 4", "ha 1 happy"))
    voice "ch12_h_031"
    h "My, my.{#ch12_h_031}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay8     hide]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：はぁ……。
    $ show_sprites(("s 2 sad",))
    voice "ch12_s_156"
    s "Sigh… Give me a break already…{#ch12_s_156}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # ==== КОНЕЦ ГЛАВЫ 12 ====
    jump game_end
    return

