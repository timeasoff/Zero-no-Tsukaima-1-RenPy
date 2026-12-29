# Глава 4, часть 3 (сцены 236–245): дорога в Тристанию. Падение поклажи на
# Сайто в качающейся карете (тряска vibrate(2), BG +123 — интерьер кареты —
# id-заглушка), обнаружение «безбилетницы» Сиесты в мешке (CG 122 → 124 → 125),
# меню выбора объяснения (сцены 237 «сестра» / 238 «служанка Луизы» /
# 239 «честно») → сход 240 → сон Сайто: японская школа, дневной журнал и
# «наказание» Харуной (CG 137/138, меню 242/243/244) → сход 245, тряска и
# пробуждение в карете (белая вспышка).
# Источник: ps2_source/chapters/chapter_05_トリスタニアの危機.txt (SCENE 236–245).
# Точные аргументы: ps2_source/events_full/chapter_05_トリスタニアの危機.txt.
#
# Голоса: ch4.3_<spk>_<NNN> — новая группа части 3, нумерация с 001 по говорящему:
#   s ×43, l ×21, si ×16, ha ×24, d ×3 (всего 107 голосов).
# Без голоса: мысли Сайто ×8 (236 ×4+1, 240 ×1, 241 ×1, 245 ×3) + 2 null-блока
#   сцены 245 (……………… , теги ch4.3_null_a/b) + молчаливая реплика Харуной в 236.
# Реплика si 14735 (стон из мешка) — говорящий отображается как «？？？» в источнике:
#   заведён одноразовый персонаж unk_si = Character(_("???")) (цвет Сиесты,
#   ряд в tl/japanese + tl/russian по old "???");
#   пара имя↔id в манифесте остаётся ch4.3_si_001 (голос Сиесты).
# SE (se1 +36 play/stop) — не портируются (AGENTS §6).
# CG 122/124/125 (EVENT_CG) и 137/138, а также BG +123 — без имён файлов в
# image_id_map.csv → l_seat_3/si_confused/si_confused_2/ha_school/ha_school_2/l_seat_4
#   (незарегистрированные сущности — в отчёте части).
# Спрайты: 403 (s 2 happy) зарегистрирован попиксельно (block 401 pos 2:
#   MAE 0.0269 норм., следующий 0.0276). Остальные id — из карты (в т.ч.
#   438/440/442 = блок 434 «s 4», чередуются с блоком 401 «s 2» — по канону).
# Слои level=/x=/y=/dir= источника не копируются — show_sprites расставляет
#   сам; см. комментарии по месту.
# Сочувствие: 【好感度】 Луиза −10 (237, 239), Сиеста +10 (237), Харуна −10 (242) —
#   4 вызова update_sympathy.
# Конец части: jump ch4_4 (сцена 246 — следующая часть; E7-долг, как у 4_2).

label ch4_3:
    # ==== SCENE 236 ==== (RESET: [SE se1 +36][BG +88 (sky)][BGM +5 → t4])
    $ ps2_ambience(audio.sfx_0036)
    $ fade_fx("sky", new_music="t4", type="cg")

    th "How long have we been rattling around in this carriage since we left the academy?"

    th "It's still light out. I wonder if we'll get there by evening?"

    voice "ch4.3_l_001"
    l "…Hoo… hoo…"

    voice "ch4.3_ha_001"
    ha "…Mm… mmh…"

    th "And there they are, cuddled up together, sound asleep."

    th "Well, we've been stuck in this carriage since morning, after all. No wonder… Maybe I'll get some shut-eye too?"

    # [BGM stop=1000][wait][vibrate на слоях][VIBRATE vibrate(2)][wait 800]
    # [BG сброс/скрытие — тряска, затем затемнение]
    stop music fadeout 1.0
    $ shake_fx(duration=0.8)

    # [BG +123 (интерьер кареты, id-заглушка)][TRANS][BGM +30 → t29][lay5 +405
    # (s 2 angry) dir=1B]
    $ fade_fx("l_seat_4", type="cg", new_music="t29", sprites=("s 2 angry",))

    voice "ch4.3_s_001"
    s "Whoa… What a lousy road!!"

    # [lay5 +438 (s 4 angry) dir=2B]
    $ show_sprites(("s 4 angry",))

    voice "ch4.3_s_002"
    s "Wait, the luggage is tipping over… Whoa…"

    # [lay5 +440 (s 4 sad) dir=2B]
    $ show_sprites(("s 4 sad",))

    voice "ch4.3_s_003"
    s "Gwah… Ouch… This thing weighs a ton… What the heck is packed in here anyway?"

    # [lay5 x=224 — сдвиг][lay19 +940 (d 1) dir=1A]
    $ show_sprites(("d 1", "s 4 sad"))

    voice "ch4.3_d_001"
    d "What's the matter, partner? You were groaning up quite a storm there."

    # [lay5 +407 (s 2 sad) dir=1B]
    $ show_sprites(("d 1", "s 2 sad"))

    voice "ch4.3_s_004"
    s "The carriage lurched, and the luggage fell right on top of me."

    voice "ch4.3_si_001"
    unk_si "…Mmh…"

    # [lay5 +405 (s 2 angry) dir=1B]
    $ show_sprites(("d 1", "s 2 angry"))

    voice "ch4.3_s_005"
    s "Whoa-whoa! Th-the luggage talked!!"

    # [lay19 +942 (d 1 happy) dir=1A]
    $ show_sprites(("d 1 happy", "s 2 angry"))

    voice "ch4.3_d_002"
    d "Talking luggage? You still half asleep, partner?"

    # [lay5 +438 (s 4 angry) dir=2B]
    $ show_sprites(("d 1 happy", "s 4 angry"))

    voice "ch4.3_s_006"
    s "Look who's talking… Or does everything in this world talk?"

    # [lay2/lay5/lay19 hide][BG hide][EVENT_CG +122 (Луиза злится, id-заглушка)][TRANS]
    # — CG вместо тройки спрайтов (пасьянс "что за багаж" в мешке)
    $ fade_fx("l_seat_3", type="cg")

    voice "ch4.3_l_002"
    l "…Keep it down, will you? I can't sleep with all that racket."

    voice "ch4.3_s_007"
    s "The luggage fell on me. Then it started talking. And it feels kind of soft…"

    voice "ch4.3_l_003"
    l "Saito, what on earth are you talking about?"

    voice "ch4.3_s_008"
    s "A-anyway, let's open it up and check what's inside."

    # [lay5/lay1 hide][BG hide][EVENT_CG hide][wait][EVENT_CG +124][TRANS]
    $ fade_fx("si_confused", type="cg")

    voice "ch4.3_si_002"
    si "Aha! I tagged along after all!"

    voice "ch4.3_l_004"
    l "…{#p1i_444}"

    ha "…{#p1i_444}"

    voice "ch4.3_s_009"
    s "…{#p1i_444}"

    voice "ch4.3_d_003"
    d "…{#p1i_444}"

    # [EVENT_CG imageType=1 +125][waitLoad] — прямая смена CG на том же слое
    $ dissolve_fx("si_confused_2", type="cg")

    voice "ch4.3_si_003"
    si "…Tee-hee."

    voice "ch4.3_ha_002"
    ha "S-Siesta, what are you doing here? Weren't you supposed to stay behind?"

    # [lay2/5/19/1/7 hide][EVENT_CG hide][wait][EVENT_CG +122][TRANS]
    $ fade_fx("l_seat_3", type="cg")

    voice "ch4.3_l_005"
    l "Tie that sack shut this instant!"

    voice "ch4.3_si_004"
    si "What!?{#ch4.3_eh14738}"

    voice "ch4.3_s_010"
    s "What for!?"

    voice "ch4.3_l_006"
    l "We're throwing it out. If she's lucky, a troupe of traveling performers will pick her up."

    # [lay2/lay5/lay1 hide][EVENT_CG hide][wait][msgon] — мысль на чёрном
    $ fade_fx()

    th "…Wait, Louise!! You're actually tying the sack shut!!"

    # [lay5 hide][BG +123 (интерьер кареты)][TRANS][lay2 +526 (si 4 angry)][msgon]
    $ fade_fx("l_seat_4", type="cg")

    $ show_sprites(("si 4 angry",))

    voice "ch4.3_si_005"
    si "I-I'm sorry, Miss Vallière!! Please forgive me… Aaaaaah!?"

    # [lay2 x=-96 — сдвиг][lay5 +405 (s 2 angry) dir=1B]
    $ show_sprites(("si 4 angry", "s 2 angry"))

    voice "ch4.3_s_011"
    s "Hey, you can't be serious!? Calm down, Louise!!"

    # [lay2 +495 (si 1 sad) dir=1A]
    $ show_sprites(("si 1 sad", "s 2 angry"))

    voice "ch4.3_si_006"
    si "I-I can help you all! I promise I'll do my very best, so… p-please let me come along!!"

    # [lay2 hide][lay1 +306 (l 1 angry) dir=1A] — Сиеста скрыта; Сайто (s 2 angry) остаётся
    $ show_sprites(("l 1 angry", "s 2 angry"))

    voice "ch4.3_l_007"
    l "I told Siesta she was to stay behind! Unless… this was YOUR doing, Saito…!"

    # [lay5 +440 (s 4 sad) dir=2B]
    $ show_sprites(("l 1 angry", "s 4 sad"))

    voice "ch4.3_s_012"
    s "Wh-whoa, hold on. You really think I'd do something like that?"

    # [lay5 hide][lay2 +495 (si 1 sad) dir=1A x=224] — Луиза справа… нет: Луиза (l angry)
    # остаётся слева, Сиеста появляется справа
    $ show_sprites(("l 1 angry", "si 1 sad"))

    voice "ch4.3_si_007"
    si "I'm sorry, Miss Vallière. Saito-san is not at fault. It was entirely my own decision."

    # [lay1 +308 (l 1 sad) dir=1A]
    $ show_sprites(("l 1 sad", "si 1 sad"))

    voice "ch4.3_l_008"
    l "Siesta…"

    voice "ch4.3_si_008"
    si "I was so worried about Haruna-san and Saito-san that I couldn't help myself. I sneaked aboard like a stowaway."

    # [lay1 +302 (l 1) dir=1A]
    $ show_sprites(("l 1", "si 1 sad"))

    voice "ch4.3_l_009"
    l "I notice you weren't worried about me… Anyway, Saito, what are you going to do now?"

    # [lay2 hide][lay5 +440 (s 4 sad) dir=2B] — Луиза (l 1) слева, Сайто справа
    $ show_sprites(("l 1", "s 4 sad"))

    voice "ch4.3_s_013"
    s "What am I supposed to do…? We can't turn around and go all the way back to the academy, can we?"

    # [lay1 +339 (l 3 angry) dir=2A]
    $ show_sprites(("l 3 angry", "s 4 sad"))

    voice "ch4.3_l_010"
    l "We're heading straight for the palace! We can't just bring her along without a reason, can we?"

    # [lay5 hide][lay2 +495 (si 1 sad) dir=1A x=224] — Луиза (l 3 angry) слева,
    # Сиеста справа
    $ show_sprites(("l 3 angry", "si 1 sad"))

    voice "ch4.3_si_009"
    si "…{#p1i_444}"

    # [lay1 +302 (l 1) dir=1A]
    $ show_sprites(("l 1", "si 1 sad"))

    voice "ch4.3_l_011"
    l "Saito, how are you going to explain what Siesta's doing here?"

    # [lay2 hide][lay5 +407 (s 2 sad) dir=1B] — Луиза (l 1) слева, Сайто справа
    $ show_sprites(("l 1", "s 2 sad"))

    voice "ch4.3_s_014"
    s "Well, let's see…"

    # ==== 【選択肢】 (236) → 237/238/239, сходятся в 240 ====
    menu:

        "Say she's my little sister.{#ch4.3_m236a}":
            jump ch4_3_237

        "Say she's Louise's maid.{#ch4.3_m236b}":
            jump ch4_3_238

        "I think we should just tell the truth.{#ch4.3_m236c}":
            jump ch4_3_239


label ch4_3_237:
    # ==== SCENE 237 ==== (RESET: [lay1 +302 (l 1)][lay5 +407 (s 2 sad)][BGM +30 —
    $ ps2_ambience(audio.sfx_0036)
    # уже t29][SE se1 +36 — SE не портируется][BG +123 (интерьер кареты)];
    # далее [lay5 +442 (s 4 shy) dir=2B] перед репликой)
    $ show_sprites(("l 1", "s 4 shy"))

    voice "ch4.3_s_015"
    s "What if we say she's my little sister?"

    # [lay1 +306 (l 1 angry) dir=1A]
    $ show_sprites(("l 1 angry", "s 4 shy"))

    voice "ch4.3_l_012"
    l "…Hah!?"

    $ update_sympathy(-10, char_key="louise")
    $ tndl(-30)

    # [lay1 hide][lay2 +497 (si 1 shy) dir=1A]
    $ show_sprites(("si 1 shy", "s 4 shy"))

    voice "ch4.3_si_010"
    si "What!?{#ch4.3_eh14744}"

    # [lay5 +403 (s 2 happy) dir=1B]
    $ show_sprites(("si 1 shy", "s 2 happy"))

    voice "ch4.3_s_016"
    s "Look, Siesta's got black hair and black eyes, right? Couldn't she pass for my little sister?"

    voice "ch4.3_si_011"
    si "U-um… Should I call you 'big bro'? Or maybe 'dear brother'?"

    # [lay2 +530 (si 4 shy) dir=2A]
    $ show_sprites(("si 4 shy", "s 2 happy"))

    voice "ch4.3_si_012"
    si "Aah, which should I go with!? Now I'm all torn…"

    # 【好感度】シエスタ 10
    $ update_sympathy(10, char_key="siesta")

    # [lay2 hide][lay1 +306 (l 1 angry) dir=1A]
    $ show_sprites(("l 1 angry", "s 2 happy"))

    voice "ch4.3_l_013"
    l "You needn't agonize over that! Have you got any other ideas?"

    # [lay5 +401 (s 2) dir=1B]
    $ show_sprites(("l 1 angry", "s 2"))

    voice "ch4.3_s_017"
    s "Then how about we say she's Louise's maid?"

    # [lay1 +302 (l 1) dir=1A]
    $ show_sprites(("l 1", "s 2"))

    voice "ch4.3_l_014"
    l "Well… I suppose that's a reasonable option. It'll do, won't it?"

    # [lay1/lay5 hide][BG hide → BG +88 (sky)][TRANS] → 240
    $ fade_fx("sky", type="cg")

    jump ch4_3_240


label ch4_3_238:
    # ==== SCENE 238 ==== (RESET: [lay1 +302 (l 1)][lay5 +407 (s 2 sad)][BGM +30 —
    $ ps2_ambience(audio.sfx_0036)
    # уже t29][SE se1 +36 — SE не портируется][BG +123];
    # далее [lay5 +401 (s 2) dir=1B] перед репликой)
    $ show_sprites(("l 1", "s 2"))

    voice "ch4.3_s_018"
    s "How about we say she's Louise's maid?"

    # [lay1 +302 (l 1) dir=1A — переутверждение]
    $ show_sprites(("l 1", "s 2"))

    voice "ch4.3_l_015"
    l "Well, I suppose that's a reasonable option. It'll do, won't it?{#ch4.3_d6087}"

    # [lay5 hide][lay2 +491 (si 1 happy) dir=1A x=224] — Луиза (l 1) слева,
    # Сиеста справа
    $ show_sprites(("l 1", "si 1 happy"))

    voice "ch4.3_si_013"
    si "Yes! I'll take over from Saito-san and see to your every need!"

    # [lay1 +335 (l 3) dir=2A]
    $ show_sprites(("l 3", "si 1 happy"))

    voice "ch4.3_l_016"
    l "Something about that phrasing bothers me… But fine, whatever."

    # [lay1/lay2 hide][BG hide → BG +88 (sky)][TRANS] → 240
    $ fade_fx("sky", type="cg")

    jump ch4_3_240


label ch4_3_239:
    # ==== SCENE 239 ==== (RESET: [lay1 +302 (l 1)][lay5 +407 (s 2 sad)][BGM +30 —
    $ ps2_ambience(audio.sfx_0036)
    # уже t29][SE se1 +36 — SE не портируется][BG +123];
    # далее [lay5 +440 (s 4 sad) dir=2B] перед репликой)
    $ show_sprites(("l 1", "s 4 sad"))

    voice "ch4.3_s_019"
    s "Why don't we just tell the truth? I'm sure the princess will understand."

    # [lay1 +308 (l 1 sad) dir=1A]
    $ show_sprites(("l 1 sad", "s 4 sad"))

    voice "ch4.3_l_017"
    l "…I know that's our only choice… There's no point in lying, anyway."

    # 【好感度】ルイズ -10
    $ update_sympathy(-10, char_key="louise")

    # [lay5 +401 (s 2) dir=1B]
    $ show_sprites(("l 1 sad", "s 2"))

    voice "ch4.3_s_020"
    s "Oh, good… Hear that, Siesta?"

    # [lay1 +302 (l 1) dir=1A]
    $ show_sprites(("l 1", "s 2"))

    voice "ch4.3_l_018"
    l "But no."

    # [lay5 hide][lay2 +493 (si 1 angry) dir=1A]
    $ show_sprites(("l 1", "si 1 angry"))

    voice "ch4.3_si_014"
    si "What!?{#ch4.3_eh14748}"

    # [lay1 +335 (l 3) dir=2A]
    $ show_sprites(("l 3", "si 1 angry"))

    voice "ch4.3_l_019"
    l "For now, let's say she's my maid. Otherwise we could run into all sorts of trouble…"

    # [lay2 +489 (si 1) dir=1A]
    $ show_sprites(("l 3", "si 1"))

    voice "ch4.3_si_015"
    si "Yes, of course!"

    # [lay1/lay2 hide][BG hide → BG +88 (sky)][TRANS] → 240
    $ fade_fx("sky", type="cg")

    jump ch4_3_240


label ch4_3_240:
    # ==== SCENE 240 ==== (RESET: [BGM +30 — уже t29][SE se1 +36][BG +88 (sky)] —
    # возможность переутверждена веткой) — мысль Сайто, затем остановки.
    $ ps2_ambience(audio.sfx_0036)
    th "And that's how I ended up heading to the royal palace with Louise, Haruna and Siesta."

    stop se1
    # [SE se1 stop ×2 — SE не портируются][BGM stop=1000][lay5 hide][BG hide]
    stop music fadeout 1.0

    jump ch4_3_241


label ch4_3_241:
    # ==== SCENE 241 ==== (RESET: [BG +89 (sky_evening)][TRANS][BGM +4 → t3])
    $ fade_fx("sky_evening", new_music="t3", type="cg")

    voice "ch4.3_s_021"
    s "…{#p1i_444}"

    voice "ch4.3_ha_003"
    ha "…Hiraga-kun."

    voice "ch4.3_s_022"
    s "Mmmh…?"

    voice "ch4.3_ha_004"
    ha "Hey, Hiraga-kun!"

    voice "ch4.3_s_023"
    s "Oh, sorry… We've arrived in Tristania, haven't we?"

    # [lay5/lay7 hide][BG hide][wait][EVENT_CG +137 — класс в Японии (id-заглушка)][TRANS]
    $ fade_fx("ha_school", type="cg")

    voice "ch4.3_ha_005"
    ha "Honestly… Are you still half asleep? It's time to go home."

    voice "ch4.3_s_024"
    s "…!?{#ellip_018_b}"

    voice "ch4.3_s_025"
    s "Huh… I'm at school."

    th "I look around and spot a few of my classmates."

    voice "ch4.3_ha_006"
    ha "Classes ended and you just kept right on sleeping, Hiraga-kun. Did you sleep through every lesson today?"

    voice "ch4.3_s_026"
    s "Huh? I slept that long? Oh, man."

    voice "ch4.3_ha_007"
    ha "Besides, you're on class duty today, Hiraga-kun. You'd better fill in the class journal before it's too late."

    voice "ch4.3_s_027"
    s "Oh, am I?"

    # [EVENT_CG imageType=1 +138 — классный журнал (id-заглушка)][waitLoad]
    $ dissolve_fx("ha_school_2", type="cg")

    voice "ch4.3_ha_008"
    ha "What do you mean, 'am I'? We were on duty together today! I had to do almost everything myself, you know!"

    voice "ch4.3_s_028"
    s "Oh, right… Sorry. I guess I'm feeling a little off today."

    # [EVENT_CG +137 — обратно (id-заглушка)][waitLoad]
    $ dissolve_fx("ha_school", type="cg")

    voice "ch4.3_ha_009"
    ha "Honestly… I'll stay here and watch."

    voice "ch4.3_ha_010"
    ha "You can at least fill in the class journal properly."

    voice "ch4.3_s_029"
    s "Ugh.{#ch4.3_t11510}"

    voice "ch4.3_ha_011"
    ha "Come on, snap out of it. Hurry up and write, Hiraga-kun! Or we won't get to walk home together."

    # ==== 【選択肢】 (241) → 242/243/244, сходятся в 245 ====
    menu:

        "Ask her to fill in the class journal too.{#ch4.3_m241a}":
            jump ch4_3_242

        "Say I feel sick and go to the nurse's office.{#ch4.3_m241b}":
            jump ch4_3_243

        "What day of the week was it again?{#ch4.3_m241c}":
            jump ch4_3_244


label ch4_3_242:
    # ==== SCENE 242 ==== (RESET: [BGM +4 — уже t3][EVENT_CG +137 — ha_school,
    # переутверждение после Dissolve 137 на/menu])
    voice "ch4.3_s_030"
    s "Hey, while you're at it, could you fill in the journal for me too? Please!"

    # [EVENT_CG imageType=1 +138 (id-заглушка)][waitLoad]
    $ dissolve_fx("ha_school_2", type="cg")

    voice "ch4.3_ha_012"
    ha "No way! It's not fair that I have to do everything myself!"

    # 【好感度】ハルナ -10
    $ update_sympathy(-10, char_key="haruna")

    # [EVENT_CG +137 (id-заглушка)][waitLoad] → 245
    $ dissolve_fx("ha_school", type="cg")
    pause(2.0)

    jump ch4_3_245


label ch4_3_243:
    # ==== SCENE 243 ==== (RESET: [BGM +4 — уже t3][EVENT_CG +137 — ha_school])
    voice "ch4.3_s_031"
    s "I really don't feel so good… Can I go to the nurse's office?"

    voice "ch4.3_ha_013"
    ha "Hmm… You sounded pretty happy when you were talking in your sleep. Sounded like you had girls all around you."

    voice "ch4.3_s_032"
    s "S-seriously?!"

    voice "ch4.3_ha_014"
    ha "Yeah, so… That request is rejected."

    jump ch4_3_245


label ch4_3_244:
    # ==== SCENE 244 ==== (RESET: [BGM +4 — уже t3][EVENT_CG +137 — ha_school])
    voice "ch4.3_s_033"
    s "What day is it again? Friday, by any chance?"

    voice "ch4.3_ha_015"
    ha "Monday, obviously. Really, are you all right, Hiraga-kun?"

    jump ch4_3_245


label ch4_3_245:
    # ==== SCENE 245 ==== (RESET: [BGM +4 — уже t3][EVENT_CG +137 — ha_school];
    # затем [lay7/lay5 hide][EVENT_CG hide][wait][BG +89 (sky_evening)][TRANS])
    $ fade_fx("sky_evening", type="cg")

    th "………………{#ch4.3_null_a}"

    # [BG hide][wait][EVENT_CG +137 (id-заглушка)][TRANS]
    $ fade_fx("ha_school", type="cg")

    voice "ch4.3_s_034"
    s "There, that'll do, right?"

    voice "ch4.3_ha_016"
    ha "Let's see… Hmm, I guess that'll do. Though it all sounds made up."

    voice "ch4.3_s_035"
    s "Well, I slept through the whole day, after all."

    voice "ch4.3_ha_017"
    ha "Be more careful tomorrow, OK? You've been getting warnings from the teacher lately."

    voice "ch4.3_s_036"
    s "Yes, ma'am."

    voice "ch4.3_ha_018"
    ha "I'll have to punish you for that, Hiraga-kun!"

    # [BGM stop=1000][wait 1000][BGM +27 → t26]
    stop music fadeout 1.0
    pause(1.0)
    $ play_bgm("t26", fadein=1.0)

    voice "ch4.3_s_037"
    s "P-punish me?! …Wait, what do you mean?"

    voice "ch4.3_ha_019"
    ha "You like it when you're punished, don't you?"

    voice "ch4.3_ha_020"
    ha "Louise-san told me you're always delighted when she punishes you."

    voice "ch4.3_s_038"
    s "Louise-san? Who's that?"

    voice "ch4.3_ha_021"
    ha "Huh? Who was she again?"

    voice "ch4.3_s_039"
    s "W-wait, what's that ball of light!?"

    voice "ch4.3_ha_022"
    ha "Hmm… magic?"

    voice "ch4.3_s_040"
    s "M-magic? Wait, Haruna!! Cut it out!!!"

    # [EVENT_CG imageType=1 +138 (id-заглушка)][waitLoad]
    $ dissolve_fx("ha_school_2", type="cg")

    voice "ch4.3_ha_023"
    ha "No arguments!{#p1i_532}"

    voice "ch4.3_s_041"
    s "Aaaaaaah!"

    # [lay5 hide][vibrate на слоях][VIBRATE vibrate(2)][wait 800][слои сбрасываются,
    # BG скрыт; BGM stop] — тряска до остановки музыки (порядок источника)
    $ shake_fx(duration=0.8)



    # [LAYER white +2][wait][lay1 +302 (l 1)][BG +123 (интерьер кареты)]
    # [EVENT_CG hide][TRANS crossfade 0][LAYER hide][BGM +4 → t3] —
    # пробуждение: белая вспышка закрывает смену сцены
    $ flash_fx("l_seat_4", type="cg", sprites=("l 1",), new_music="t3", restart_music=True)



    voice "ch4.3_l_020"
    l "Saito? What's wrong? You were fast asleep, and then all of a sudden you screamed."

    # [lay1 x=-96 — сдвиг][lay5 +407 (s 2 sad) dir=1B]
    $ show_sprites(("l 1", "s 2 sad"))

    voice "ch4.3_s_042"
    s "Where am I?"

    voice "ch4.3_l_021"
    l "We're still on the road. Why?"

    # [lay1 hide][lay2 +495 (si 1 sad) dir=1A]
    $ show_sprites(("si 1 sad", "s 2 sad"))

    voice "ch4.3_si_016"
    si "Saito-san, you're sweating buckets! What sort of nightmare was it?"

    # [lay5 +440 (s 4 sad) dir=2B]
    $ show_sprites(("si 1 sad", "s 4 sad"))

    voice "ch4.3_s_043"
    s "N-no, it was nothing…"

    # [lay5 +407 (s 2 sad) dir=1B]
    $ show_sprites(("si 1 sad", "s 2 sad"))

    th "Why did I even dream something like that? And Haruna doing magic? Impossible…"

    th "I guess I got it all mixed up with the way Louise always punishes me."

    # [lay2 hide][lay7 +962 (ha 2) x=-96] — Харуна слева, Сайто справа
    $ show_sprites(("ha 2", "s 2 sad"))

    voice "ch4.3_ha_024"
    ha "…?"

    th "I'll go back to sleep…"

    # [lay7/lay5 hide][BG hide][msgon]
    $ fade_fx()

    th "………………{#ch4.3_null_b}"

    stop se1
    # [SE se1 stop ×2 — SE не портируются][BGM stop=1000][BG stage hide]
    stop music fadeout 1.0

    jump ch4_4
