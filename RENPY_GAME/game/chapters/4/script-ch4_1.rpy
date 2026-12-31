# Глава 4, часть 1 (сцены 219–224): титульная карточка, заседание Совета
# (Корбеар, Луиза, Харуна, Осман, Табита, Гиш, Монморанси) и выбор, как
# объяснить поцелуй. Титульная карточка: K=9. Вход — jump ch4 из ch3_8_213
# (E7 ч. 3 закрывается этим лейблом); выход — jump ch4_2.
# Источник: ps2_source/chapters/chapter_05_トリスタニアの危機.txt (SCENE 219–224).
# Точные аргументы: ps2_source/events_full/chapter_05_トリスタニアの危機.txt.
# Голоса: ch4_s_001…, ch4_l_001…, ch4_c_001…, ch4_o_001…, ch4_ha_001…,
#         ch4_t_001…, ch4_g_001…, ch4_m_001…, ch4_si_001…, ch4_k_001… (124).
# Без голоса: мысли сайта ×4 (219 ×3, 223 ×1) + null ×2 (223-мысль, 224-пауза)
#         + null Табиты (224).
# ITEM ×3 (パン/ハーブ/エリクサー) — не портируются (система не реализована).
# SE (se0 +56 в 224, se1 stop ×2) не портируются.
# Титульный монтаж (BG 2/1145/1131/1145/2) → overlay_screen (образ «overlay»).
# Спрайты: 13 кодов; +2 регистрации — 920 = o 1 happy, 926 = o 1 shy.

label ch4:
    $ duel_grant(0)
    $ tndl(None)
    call overlay_screen("overlay", "Chapter Four: 'Crisis in Tristania'", isUseBlur=False, text_mode="black", delay=1.2, ps2_title=True) from _call_overlay_screen_9

    # ==== SCENE 219 ====
    # [TITLE title("トリスタニアの危機")][BG 2/1145/1131/1145/2 — титульный
    # монтаж → overlay_screen выше][ITEM パン/ハーブ/エリクサー — не портируются]
    # [BGM play=+5] → t4; [BG +88 (sky)]
    $ fade_fx("sky", new_music="t4", type="cg")

    th "After all the trouble Louise and Kirche stirred up, the academy found out about Haruna…{#ch4_th_219a}"
    th "Now we have to explain ourselves to the Headmaster.{#ch4_th_219b}"
    th "All I can do is hope they at least let Haruna stay.{#ch4_th_219c}"

    # [BGM stop=1000][lay5 hide][BG hide][BG +29 (osman_cabinet)][BGM play=+32] → t31
    stop music fadeout 1.0
    $ fade_fx("osman_cabinet", new_music="t31")

    # [lay9 +929 (c 1)]
    $ show_sprites(("c 1",))

    voice "ch4_c_001"
    c "There's a particular reason I asked you all to come here so early."

    voice "ch4_c_002"
    c "I'd like an explanation about the young woman Miss Vallière allowed to stay at the academy without permission."

    # [lay9 x=224 — сдвиг][lay1 +302 (l 1)]
    $ show_sprites(("l 1", "c 1"))

    voice "ch4_l_001"
    l "Before I explain, please let me say one thing. This young woman, Haruna, has done the academy no harm."

    voice "ch4_l_002"
    l "I'm the one who did. If anyone is to be punished, let it be me alone."

    voice "ch4_l_003"
    l "I'm in no position to ask for anything in return, but I hope you'll be lenient with Haruna."

    # [lay9 hide][lay1 hide][lay5 +396 (s 1 sad)][lay7 +957 (ha 1 sad)]
    $ show_sprites(("ha 1 sad", "s 1 sad"))

    voice "ch4_s_001"
    s "Louise…{#dupmerge_0006}"

    voice "ch4_ha_001"
    ha "Louise-san…{#ch4_ha_001}"

    # [lay5 hide][lay7 hide][lay9 +929 (c 1)]
    $ show_sprites(("c 1",))

    voice "ch4_c_003"
    c "Miss Vallière. I understand how you feel.{#ch4_c_003}"

    voice "ch4_c_004"
    c "But the academy has rules. Life here depends on everyone following them…"

    # [lay9 x=224 — сдвиг][lay10 +918 (o 1)]
    $ show_sprites(("o 1", "c 1"))

    voice "ch4_o_001"
    o "Professor Colbert, that will be quite enough."

    voice "ch4_o_002"
    o "Neither Miss Vallière nor the rest of you broke the rules on purpose."

    voice "ch4_o_003"
    o "You had your reasons, didn't you?"

    # [lay9 +935 (c 1 sad)]
    $ show_sprites(("o 1", "c 1 sad"))

    voice "ch4_c_005"
    c "But, Headmaster…"

    # [lay10 +920 (o 1 happy)]
    $ show_sprites(("o 1 happy", "c 1 sad"))

    voice "ch4_o_004"
    o "Now then, young lady, may I ask your name again?"

    # [lay9 hide][lay7 +951 (ha 1)]
    $ show_sprites(("o 1 happy", "ha 1"))

    voice "ch4_ha_002"
    ha "Yes… Nice to meet you. I am Takanagi Haruna."

    # [lay10 +918 (o 1)]
    $ show_sprites(("o 1", "ha 1"))

    voice "ch4_o_005"
    o "Takanagi Haruna… Shall I call you Miss Haruna?"

    # [lay7 +957 (ha 1 sad)]
    $ show_sprites(("o 1", "ha 1 sad"))

    voice "ch4_ha_003"
    ha "Oh, um… Just Haruna, please. 'Miss Haruna' is… well, I'm not of high enough rank for that…"

    voice "ch4_o_006"
    o "…I see. Haruna it is, then… Ahem."

    voice "ch4_o_007"
    o "So, Haruna, you came from another world, just as Miss Vallière told me… Is that right?"

    # [lay7 +951 (ha 1)]
    $ show_sprites(("o 1", "ha 1"))

    voice "ch4_ha_004"
    ha "Yes… The world I lived in is different from this one."

    voice "ch4_o_008"
    o "My… How very interesting."

    # [lay7 hide][lay5 +390 (s 1)]
    $ show_sprites(("o 1", "s 1"))

    voice "ch4_s_002"
    s "Haruna's a classmate of mine. She was our class president back at my old school."

    voice "ch4_o_009"
    o "A classmate, you say?"

    voice "ch4_s_003"
    s "Yes. That's how I knew her… Well, we knew each other, I mean."

    voice "ch4_s_004"
    s "So I asked Louise to let Haruna stay here, and she agreed."

    # [lay10 hide][lay9 +933 (c 1 angry)]
    $ show_sprites(("c 1 angry", "s 1"))

    voice "ch4_c_006"
    c "What — from the same world as you, Saito?"

    # [lay9 +929 (c 1)]
    $ show_sprites(("c 1", "s 1"))

    voice "ch4_c_007"
    c "Then it's possible that Haruna, too, is a familiar summoned to this world."

    # [lay5 hide][lay7 +957 (ha 1 sad)]
    $ show_sprites(("c 1", "ha 1 sad"))

    voice "ch4_ha_005"
    ha "A familiar!?"

    # [lay9 +935 (c 1 sad)]
    $ show_sprites(("c 1 sad", "ha 1 sad"))

    voice "ch4_c_008"
    c "Well, even Saito's case was unprecedented, so I can't say for certain…"

    # [lay9 +929 (c 1)]
    $ show_sprites(("c 1", "ha 1 sad"))

    voice "ch4_c_009"
    c "We still don't know what brings people and objects here from other worlds. Does it happen naturally, or is someone behind it?"

    voice "ch4_c_010"
    c "In Saito's case, though, there's no doubt that Miss Vallière's summoning spell brought him here."

    # [lay9 hide][lay10 +918 (o 1)]
    $ show_sprites(("o 1", "ha 1 sad"))

    voice "ch4_o_010"
    o "Now, Haruna, could you tell us how you came to this world?"

    # [lay7 +951 (ha 1)]
    $ show_sprites(("o 1", "ha 1"))

    voice "ch4_ha_006"
    ha "I'm not sure… I was on my way home from school when a bright light blinded me. The next thing I knew, I was here. That's all I remember."

    # [lay7 +957 (ha 1 sad)]
    $ show_sprites(("o 1", "ha 1 sad"))

    voice "ch4_ha_007"
    ha "After that, some strangers caught me, but I managed to get away…"

    # [lay7 +951 (ha 1)]
    $ show_sprites(("o 1", "ha 1"))

    voice "ch4_ha_008"
    ha "Just when I thought I was out of options, Hiraga-kun, Louise-san and Siesta-san came to my rescue."

    voice "ch4_o_011"
    o "My… How very mysterious. Just what could have guided you both to this world?"

    # [lay7 hide][lay9 +929 (c 1)]
    $ show_sprites(("o 1", "c 1"))

    voice "ch4_c_011"
    c "And the crest… How should we check whether the Contract Servant ritual has been performed, Old Osmond?"

    # [lay10 hide][lay9 hide][lay7 +957 (ha 1 sad)]
    $ show_sprites(("ha 1 sad",))

    voice "ch4_ha_009"
    ha "…Hm? Con-tract Ser-vant? What's that, Hiraga-kun?"

    # [lay7 x=-96 — сдвиг][lay5 +429 (s 3 sad)]
    $ show_sprites(("ha 1 sad", "s 3 sad"))

    voice "ch4_s_005"
    s "Er… Well, that's…"

    # [lay5 hide][lay0 +588 (t 1)]
    $ show_sprites(("ha 1 sad", "t 1"))

    voice "ch4_t_001"
    t "'Contract' means a pact. 'Servant' means a familiar."

    # [lay0 hide][lay9 +929 (c 1)]
    $ show_sprites(("ha 1 sad", "c 1"))

    voice "ch4_c_012"
    c "Exactly. A Contract Servant is the covenant by which a mage acknowledges a familiar."

    # [lay9 +935 (c 1 sad)]
    $ show_sprites(("ha 1 sad", "c 1 sad"))

    voice "ch4_c_013"
    c "It's not that I doubt you…"

    # [lay9 +929 (c 1)]
    $ show_sprites(("ha 1 sad", "c 1"))

    voice "ch4_c_014"
    c "But if a mage has made a pact with Haruna, there should be a crest somewhere on her body."

    voice "ch4_c_015"
    c "I would like to verify that. Will you cooperate?"

    # [lay7 +957 (ha 1 sad) — повтор]

    voice "ch4_ha_010"
    ha "A crest?"

    # [lay9 hide][lay5 +390 (s 1)]
    $ show_sprites(("ha 1 sad", "s 1"))

    voice "ch4_s_006"
    s "Haruna, I think he means a crest like this one on my left hand."

    # [lay7 +951 (ha 1)]
    $ show_sprites(("ha 1", "s 1"))

    voice "ch4_ha_011"
    ha "Oh, it's true… I hadn't noticed."

    # [lay5 hide][lay9 +929 (c 1)]
    $ show_sprites(("ha 1", "c 1"))

    voice "ch4_c_016"
    c "The crest proves that a familiar's contract has been sealed."

    voice "ch4_c_017"
    c "The one on the back of Saito's left hand is proof of his contract with Miss Vallière."

    # [lay7 hide][lay9 hide][lay4 +555 (g 1)]
    $ show_sprites(("g 1",))

    voice "ch4_g_001"
    g "You pledge yourself to the Pentagon that governs the five powers. Bless this one and make them my familiar… Or so it goes."

    # [lay4 +566 (g 2)]
    $ show_sprites(("g 2",))

    voice "ch4_g_002"
    g "And then you seal the vow by kissing the familiar…"

    # [lay4 x=224 — сдвиг][lay7 +955 (ha 1 angry)]
    $ show_sprites(("ha 1 angry", "g 2"))

    voice "ch4_ha_012"
    ha "A-a kiss!?"

    # [lay7 hide][lay1 +306 (l 1 angry)]
    $ show_sprites(("l 1 angry", "g 2"))

    voice "ch4_l_004"
    l "Sh-shut up, Guiche!! Now you've gone and reminded me of that stupid kiss!!"

    # [lay4 hide][lay5 +394 (s 1 angry)]
    $ show_sprites(("l 1 angry", "s 1 angry"))

    voice "ch4_s_007"
    s "What do you mean, 'stupid'!?"

    voice "ch4_l_005"
    l "You heard me!!"

    # [lay1 hide][lay7 +955 (ha 1 angry)]
    $ show_sprites(("ha 1 angry", "s 1 angry"))

    voice "ch4_ha_013"
    ha "I-I haven't kissed anyone! And… wait, does that mean you and Hiraga-kun… Wh-what?!"

    # [lay5 +429 (s 3 sad)]
    $ show_sprites(("ha 1 angry", "s 3 sad"))

    voice "ch4_s_008"
    s "Ah, no, that's, well…"

    menu:

        "It was an accident.{#ch4_m219a}":
            jump ch4_1_220

        "Louise made the first move…{#ch4_m219b}":
            jump ch4_1_221

        "Actually, I was the one who…{#ch4_m219c}":
            jump ch4_1_222

label ch4_1_220:
    # ==== SCENE 220 ==== (RESET: [lay5 +429][lay7 +955][BGM +32]/[BG +29
    # (osman_cabinet)] = текущее состояние)
    # [lay5 +396 (s 1 sad)]
    $ show_sprites(("ha 1 angry", "s 1 sad"))

    voice "ch4_s_009"
    s "Th-that was an accident. They said it was part of the familiar ritual."

    # [lay7 hide][lay1 +343 (l 3 shy)]
    $ show_sprites(("l 3 shy", "s 1 sad"))

    voice "ch4_l_006"
    l "Th-that's right. I only kissed you because the ritual required it. There was nothing else to it."

    # [好感度] ルイズ 10
    $ update_sympathy(10, char_key="louise")
    $ tndl(30)

    jump ch4_1_223

label ch4_1_221:
    # ==== SCENE 221 ==== (RESET: [lay5 +429][lay7 +955][BGM +32]/[BG +29
    # (osman_cabinet)] = текущее состояние)
    # [lay5 +396 (s 1 sad)]
    $ show_sprites(("ha 1 angry", "s 1 sad"))

    voice "ch4_s_010"
    s "Louise was the one who asked for it, you see…"

    # [lay7 hide][lay1 +306 (l 1 angry)]
    $ show_sprites(("l 1 angry", "s 1 sad"))

    voice "ch4_l_007"
    l "Y-you idiot. Of course it was for the ritual! It didn't mean anything."

    # [lay1 +343 (l 3 shy)]
    $ show_sprites(("l 3 shy", "s 1 sad"))

    voice "ch4_l_008"
    l "Who'd ask some commoner who just popped up out of nowhere for a kiss?"

    jump ch4_1_223

label ch4_1_222:
    # ==== SCENE 222 ==== (RESET: [lay5 +429][lay7 +955][BGM +32]/[BG +29
    # (osman_cabinet)] = текущее состояние)
    # [lay5 +398 (s 1 shy)]
    $ show_sprites(("ha 1 angry", "s 1 shy"))

    voice "ch4_s_011"
    s "A-actually, I made the first move…"

    # [lay7 +955 (ha 1 angry) — повтор]
    voice "ch4_ha_014"
    ha "What!{#p1i_262}"

    # [好感度] ハルナ -10
    $ update_sympathy(-10, char_key="haruna")

    # [lay7 hide][lay1 +343 (l 3 shy)]
    $ show_sprites(("l 3 shy", "s 1 shy"))

    voice "ch4_l_009"
    l "Y-you idiot, what are you saying!? Of course it was for the ritual! It didn't mean anything."

    # [好感度] ルイズ -10
    $ update_sympathy(-10, char_key="louise")
    $ tndl(-30)

    jump ch4_1_223

label ch4_1_223:
    # ==== SCENE 223 ==== (RESET: [lay5 +396][lay1 +343][BGM +32]/[BG +29
    # (osman_cabinet)] = текущее состояние во всех трёх ветках)
    # [lay5 hide][lay7 +957 (ha 1 sad)]
    $ show_sprites(("l 3 shy", "ha 1 sad"))

    voice "ch4_ha_015"
    ha "I-is that so…"

    # [lay1 hide][lay9 +929 (c 1)]
    $ show_sprites(("c 1", "ha 1 sad"))

    voice "ch4_c_018"
    c "That's right. The kiss was part of a sacred ritual. Please calm down, Haruna."

    voice "ch4_ha_016"
    ha "I'm sorry."

    # [lay7 hide][lay10 +918 (o 1)]
    $ show_sprites(("c 1", "o 1"))

    voice "ch4_o_012"
    o "Now then, Professor Colbert."

    voice "ch4_o_013"
    o "Shouldn't we check whether Haruna bears a crest?"

    # [lay9 +935 (c 1 sad)]
    $ show_sprites(("c 1 sad", "o 1"))

    voice "ch4_c_019"
    c "…Quite right."

    # без голоса: мысль сайта
    th "Wh-what did you say!! You mean to examine Haruna's body from head to toe!?{#ch4_th_223}"

    # [lay9 +929 (c 1)]
    $ show_sprites(("c 1", "o 1"))

    voice "ch4_c_020"
    c "Did she come from another world as a familiar, or did she simply wander into our world by chance?"

    voice "ch4_c_021"
    c "There's a world of difference between the two. That's what we need to establish first."

    # [lay9 hide][lay7 +951 (ha 1)]
    $ show_sprites(("ha 1", "o 1"))

    voice "ch4_ha_017"
    ha "You want to look for a crest…?"

    # [lay10 +926 (o 1 shy)]
    $ show_sprites(("ha 1", "o 1 shy"))

    voice "ch4_o_014"
    o "If no one's checked her for a crest yet, I could examine her myself…"

    # [lay7 hide][lay9 +933 (c 1 angry)]
    $ show_sprites(("c 1 angry", "o 1 shy"))

    voice "ch4_c_022"
    c "Ahem."

    # [lay10 +920 (o 1 happy)]
    $ show_sprites(("c 1 angry", "o 1 happy"))

    voice "ch4_o_015"
    o "No, no, that was a joke. We'll leave it to one of the female teachers."

    # [lay9 hide][lay3 +852 (m 1)]
    $ show_sprites(("m 1", "o 1 happy"))

    voice "ch4_m_001"
    m "Um, Old Osmond. When I was looking after Takanagi Haruna…"

    # [lay3 +891 (m 4 sad)]
    $ show_sprites(("m 4 sad", "o 1 happy"))

    voice "ch4_m_002"
    m "I examined her, but I saw no such crest."

    # [lay10 hide][lay9 +929 (c 1)]
    $ show_sprites(("m 4 sad", "c 1"))

    voice "ch4_c_023"
    c "I see, Miss Montmorency. Are you quite certain?"

    # [lay3 +852 (m 1)]
    $ show_sprites(("m 1", "c 1"))

    voice "ch4_m_003"
    m "…Yes, quite certain, Professor Colbert."

    # [lay9 hide][lay3 hide][lay10 +918 (o 1)]
    $ show_sprites(("o 1",))

    voice "ch4_o_016"
    o "Hmm, I see."

    voice "ch4_o_017"
    o "…Hmm. Very well. I'll take Miss Montmorency's word for it."

    stop se1
    # [SE se1 stop=1 — SE не портируется][BGM stop=1000][lay10 hide][lay5 hide
    # — не показан][BG hide]
    stop music fadeout 1.0

    jump ch4_1_224

label ch4_1_224:
    # ==== SCENE 224 ====
    # (после 223 — чёрный экран: BG скрыт, спрайтов нет, музыки нет)
    # [null：………。……。…。 — без голоса]
    th "………………{#ch4_null_224}"

    # [BG hide][BG +29 (osman_cabinet)][TRANS][BGM play=+32] → t31
    $ fade_fx("osman_cabinet", new_music="t31")

    # [lay9 +929 (c 1)]
    $ show_sprites(("c 1",))

    voice "ch4_c_024"
    c "That will be all. From now on, remember your station and conduct yourselves as befits the nobility."

    voice "ch4_c_025"
    c "That goes especially for you, Miss Vallière, and you, Miss Zerbst. Both of you, mind your conduct."

    # [lay9 x=224 — сдвиг][lay1 +302 (l 1)]
    $ show_sprites(("l 1", "c 1"))

    voice "ch4_l_010"
    l "Yes.{#ch4_l_010}"

    # [lay9 hide][lay6 +676 (k 1)]
    $ show_sprites(("l 1", "k 1"))

    voice "ch4_k_001"
    k "Understood.{#ch4_k_001}"

    # [lay1 hide][lay6 hide][lay9 +929 (c 1)]
    $ show_sprites(("c 1",))

    voice "ch4_c_026"
    c "The academy will consider what arrangements to make for you, Haruna. In the meantime, please don't take matters into your own hands."

    # [lay9 x=224 — сдвиг][lay7 +957 (ha 1 sad)]
    $ show_sprites(("ha 1 sad", "c 1"))

    voice "ch4_ha_018"
    ha "Yes… I'm sorry."

    # [lay9 hide][lay10 +920 (o 1 happy)]
    $ show_sprites(("ha 1 sad", "o 1 happy"))

    voice "ch4_o_018"
    o "Ho ho ho, no need to be so frightened. We'll do right by you. Rest easy."

    # [lay7 +951 (ha 1)]
    $ show_sprites(("ha 1", "o 1 happy"))

    voice "ch4_ha_019"
    ha "Thank you, Headmaster."

    # [lay10 hide][lay7 hide][lay9 +929 (c 1)]
    $ show_sprites(("c 1",))

    voice "ch4_c_027"
    c "Until we contact you, Haruna will remain in Miss Vallière's care."

    # [lay9 x=224 — сдвиг][lay1 +302 (l 1)]
    $ show_sprites(("l 1", "c 1"))

    voice "ch4_l_011"
    l "Understood.{#ch4_l_011}"

    # [lay9 hide][lay1 hide][lay5 +390 (s 1)][lay7 +951 (ha 1)]
    $ show_sprites(("ha 1", "s 1"))

    voice "ch4_s_012"
    s "It'll be fine, Haruna. We're with you."

    # [lay7 +953 (ha 1 happy)]
    $ show_sprites(("ha 1 happy", "s 1"))

    voice "ch4_ha_020"
    ha "Yeah, thanks, Hiraga-kun!"

    # [lay5 hide][lay7 hide][lay1 +306 (l 1 angry)]
    $ show_sprites(("l 1 angry",))

    voice "ch4_l_012"
    l "A-aren't you going to thank me too!?"

    # [lay1 x=-96 — сдвиг][lay7 +951 (ha 1)]
    $ show_sprites(("l 1 angry", "ha 1"))

    voice "ch4_ha_021"
    ha "Um, thank you too, Louise-san. I hope I can keep counting on you."

    # [lay1 +310 (l 1 shy)]
    $ show_sprites(("l 1 shy", "ha 1"))

    voice "ch4_l_013"
    l "O-of course, Haruna."

    # [lay7 hide][lay1 hide][lay6 +676 (k 1)][lay0 +588 (t 1)]
    $ show_sprites(("k 1", "t 1"))

    voice "ch4_k_002"
    k "Well, I suppose we can relax a little now?"

    # без голоса: null Табиты
    t "…{#ch4_t_v01}"

    # [lay6 hide][lay0 hide][lay10 +918 (o 1)]
    $ show_sprites(("o 1",))

    voice "ch4_o_019"
    o "You're all dismissed… or so I'd like to say, but…"

    voice "ch4_o_020"
    o "Miss Vallière, Saito, Haruna. Could the three of you stay behind?"

    # [lay10 x=224 — сдвиг][lay1 +302 (l 1)]
    $ show_sprites(("l 1", "o 1"))

    voice "ch4_l_014"
    l "The three of us…?"

    voice "ch4_o_021"
    o "If you would."

    # [lay1 hide][lay10 hide][lay6 +676 (k 1)]
    $ show_sprites(("k 1",))

    voice "ch4_k_003"
    k "Well then, I'll be off."

    # [lay6 hide][lay2 +489 (si 1)]
    $ show_sprites(("si 1",))

    voice "ch4_si_001"
    si "If you'll excuse me.{#ch4_si_001}"

    # [lay2 hide][lay0 +588 (t 1)]
    $ show_sprites(("t 1",))

    voice "ch4_t_002"
    t "See you."

    # [lay0 hide][lay10 +918 (o 1)]
    $ show_sprites(("o 1",))

    voice "ch4_o_022"
    o "Professor Colbert. Would you close the door?"

    # [lay10 x=224 — сдвиг][lay9 +929 (c 1)]
    $ show_sprites(("c 1", "o 1"))

    voice "ch4_c_028"
    c "Y-yes."

    play sound sfx_0056
    $ ps2_wait_se0()
    # [lay9 hide][lay10 x=64 — сдвиг][SE se0 play=+56 — SE не портируется]
    $ show_sprites(("o 1",))

    voice "ch4_o_023"
    o "Here's the thing."

    voice "ch4_o_024"
    o "Her Majesty the Queen has commanded that Miss Vallière and her familiar be sent to the royal palace."

    # [lay10 x=224 — сдвиг][lay1 +302 (l 1)]
    $ show_sprites(("l 1", "o 1"))

    voice "ch4_l_015"
    l "Her Majesty wants to see Saito and me?"

    # [lay1 hide][lay5 +390 (s 1)]
    $ show_sprites(("s 1", "o 1"))

    voice "ch4_s_013"
    s "The princess?"

    # [lay5 hide][lay7 +951 (ha 1)]
    $ show_sprites(("ha 1", "o 1"))

    voice "ch4_ha_022"
    ha "The Queen?"

    # [lay7 hide][lay1 +308 (l 1 sad)]
    $ show_sprites(("l 1 sad", "o 1"))

    voice "ch4_l_016"
    l "Could it be… has word of Haruna reached the palace?"

    voice "ch4_o_025"
    o "Who knows? I haven't been told the details either."

    voice "ch4_o_026"
    o "Still, it seemed a good opportunity to tell Her Majesty about our visitor from another world, so I sent word a little while ago."

    voice "ch4_o_027"
    o "Forgive me for adding to your duties, but while you're there, could you ask Her Majesty to grant Haruna an audience as well?"

    # [lay1 +302 (l 1)]
    $ show_sprites(("l 1", "o 1"))

    voice "ch4_l_017"
    l "Understood.{#ch4_l_017}"

    # [lay10 +920 (o 1 happy)]
    $ show_sprites(("l 1", "o 1 happy"))

    voice "ch4_o_028"
    o "Good."

    # [lay10 +918 (o 1)]
    $ show_sprites(("l 1", "o 1"))

    voice "ch4_o_029"
    o "The sooner you leave, the better. A carriage is already waiting outside the academy. Set out as soon as you're packed."

    voice "ch4_l_018"
    l "Yes, of course."

    # [lay10 hide][lay9 +929 (c 1)]
    $ show_sprites(("l 1", "c 1"))

    voice "ch4_c_029"
    c "Now, Miss Vallière, mind your manners in Her Majesty's presence."

    voice "ch4_l_019"
    l "Yes, Professor Colbert. I understand."

    voice "ch4_l_020"
    l "If you'll excuse me, I'll return to my room to pack for the journey."

    stop se1
    # [SE se1 stop=1 — SE не портируется][BGM stop=1000][lay9 hide][lay1 hide]
    # [BG hide]
    stop music fadeout 1.0

    jump ch4_2
