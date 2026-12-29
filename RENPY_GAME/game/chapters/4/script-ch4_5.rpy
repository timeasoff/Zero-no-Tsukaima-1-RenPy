# Глава 4, часть 5 (сцены 256–260): Прибытие во дворец, встреча с Анриеттой,
# объяснение ситуации с Харуной, меню подозрений (257/258/259), миссия.
# Источник: ps2_source/chapters/chapter_05_トリスタニアの危機.txt
#   (SCENE 256–260)
# Точные аргументы: ps2_source/events_full/chapter_05_トリスタニアの危機.txt.
#
# Голоса: ch4.5_<spk>_<NNN> — новая группа части 5, нумерация с 001 по
# говорящему, порядок порта (256 → меню 257/258/259 → 260):
#   s ×46 (001–022 main, 023–025 257, 026–029 258, 030–033 259, 034–046 260),
#   l ×24 (001–013 main, 014–015 258, 016–017 259, 018–024 260),
#   h (Анриетта) ×20 (001–010 main, 011–012 257, 013–016 258, 017–020 260),
#   ha ×8 (001–003 main, 004–006 256, 007–008 259),
#   si ×3 (001–002 main, 003 259), d ×2 (260).
# Не портируются: SE (se0 +61/+63/+65, se1 stop), точечные level=/dir=/sync,
#   msgon/msgoff, waitAction, vibrate (AGENTS §6).
# Симпатия (3 вызова update_sympathy): 257 louise +10, 258 henrietta −30,
#   259 henrietta +30 (257), louise −10 (258).
# Спрайты: h-пул 764/766/768/770/801 (h 1/h 1 happy/h 1 angry/h 1 sad/h 1 shy)
#   из карты; s-пул 401/403/405/407 (s 2/s 2 happy/s 2 angry/s 2 sad),
#   434/436/438/440 (s 4/s 4 happy/s 4 angry/s 4 sad),
#   302/304/306/308 (l 1/l 1 happy/l 1 angry/l 1 sad),
#   335/339/341 (l 3/l 3 angry/l 3 sad),
#   489/491 (si 1/si 1 happy), 940/946 (d 1/d 1 sad).
# Фоны: 62 (royal_hallway), 63 (royal_hallway_evening), 36 (royal_reception_room_evening),
#   59 town_square_evening, 2 white, +1151/+1142 (??? — нет строки в справочнике,
#   нет именованного ассета и нет SET-токенов в events_full),
# 102/206/207 (ak_appear_evening/h_l_audience/h_l_audience_2).
# BGM t{K-1}: +21→t20 (256), +10→t9 (256), +28→t27 (256/257/258/259/260),
#   +27→t26 (260); stop перед сходами/выходами.
# Меню подозрений: 257 «Луиза невиновна» / 258 «Луиза виновна» /
#   259 «Другая информация» → сход на 260.

label ch4_5:
    stop se1
    # ==== SCENE 256 ==== (RESET: [SE se1 stop][BGM +21 → t20][BG +62
 # (royal_hallway)][TRANS 500][BG +1151 (??? — нет имени)][TRANS 500]
    # [BG +1142 (??? — нет имени)][TRANS 500][BG +1151][TRANS 750]
 # [BG +62][TRANS 2000][BG +63 (royal_hallway_evening)][TRANS 1000][BGM +21])
    # Монтаж 62→1151→1142→1151→62→63 свёрнут в финальный кадр 63
    #   (дворец; кадры монтажа — ???: источник имён исчерпан — нет строки
    #   в image_id_map.csv, нет ассета, нет SET-токенов).
    $ fade_fx("royal_hallway_evening", new_music="t20")

    th "When it was time to meet up, we entered the palace, where the princess was waiting for us."

    $ show_sprites(("s 2",))

    voice "ch4.5_s_001"
    s "I wonder how the princess is doing. It's been a while since we last saw her, hasn't it, Louise?"

    th "Come to think of it, the last time was when the war ended…"

    th "I never did get to find out if I could really get home that way."

    th "Well, we'll find another way someday."

    $ show_sprites(("l 1 angry", "s 2"))

    voice "ch4.5_l_001"
    l "Hey, Saito, be quiet. And don't call her 'the princess' so casually!"

    $ show_sprites(("l 1 angry", "s 4"))

    voice "ch4.5_s_002"
    s "Come on, it's not like we're strangers to the princess anymore."

    $ show_sprites(("l 3 angry", "s 4"))

    voice "ch4.5_l_002"
    l "You idiot! That's terribly rude! The princess is a queen now, with an entire country depending on her!"

    $ show_sprites(("l 1", "s 4"))

    voice "ch4.5_l_003"
    l "You may be my familiar, but to others you're a commoner. You must be more respectful!"

    $ show_sprites(("l 1", "s 4"))

    voice "ch4.5_l_004"
    l "Otherwise, you'll be charged with insulting the queen, and it will go badly for you!"

    $ show_sprites(("l 1", "s 2"))

    voice "ch4.5_s_003"
    s "Yeah, I know."

    stop music fadeout 1.0
    $ show_sprites(None)
    $ fade_fx("royal_reception_room_evening", new_music="t9")

 # [BG hide][BG +36 (royal_reception_room_evening)][TRANS 1000][BGM +10 → t9][lay8 +766 (h 1 happy)]
    $ show_sprites(("h 1 happy",))

    voice "ch4.5_h_001"
    h "Ah, Louise Françoise! It's been so long!"

 # [lay8 hide][EVENT_CG +206 (h_l_audience)][TRANS 1000]
    $ show_sprites(None)
    $ fade_fx("h_l_audience", type="cg")

    voice "ch4.5_l_005"
    l "Your Majesty, I wish you good health."

    voice "ch4.5_h_002"
    h "Louise. You look as energetic as ever. Please, raise your head."

    voice "ch4.5_h_003"
    h "And let's dispense with formalities here. Won't you speak to me the way you used to?"

 # [EVENT_CG 206 → 207 (h_l_audience_2)]
    $ fade_fx("h_l_audience_2", type="cg")

    voice "ch4.5_l_006"
    l "Yes…{#p1i_600}"

    voice "ch4.5_h_004"
    h "And your familiar here? He hasn't changed either, has he?"

 # [lay8 hide][lay1 hide][BG hide][EVENT_CG hide][BG +36 (royal_reception_room_evening)][TRANS 1000]
    # [lay8 +764 (h 1)][lay5 +401 (s 2)]
    $ fade_fx("royal_reception_room_evening")
    $ show_sprites(("s 2", "h 1"))

    voice "ch4.5_s_004"
    s "Ah… yes. It is an honor to meet you again."

    $ show_sprites(("s 2", "h 1"))

    voice "ch4.5_h_005"
    h "And this woman here?"

    $ show_sprites(("si 1", "h 1"))

    voice "ch4.5_si_001"
    si "Your Majesty, my name is Siesta. I serve as a maid at the Academy of Magic."

    $ show_sprites(("l 1", "h 1"))

    voice "ch4.5_l_007"
    l "Um… I brought her to the castle as my personal maid on this visit."

    $ show_sprites(("l 1", "h 1 happy"))

    voice "ch4.5_h_006"
    h "Siesta, is it? It's a pleasure to meet you."

    $ show_sprites(("l 1", "h 1"))

    voice "ch4.5_h_007"
    h "And the other young lady… Her features are rather unusual for these parts, aren't they?"

    $ show_sprites(("l 3 sad", "h 1"))

    voice "ch4.5_l_008"
    l "Ah, um, this girl is…"

    $ show_sprites(("ha 2", "h 1"))

    voice "ch4.5_ha_001"
    ha "Um… It's an honor to meet you, Your Majesty. My name is Haruna Takanagi."

    $ show_sprites(("ha 2", "h 1 happy"))

    voice "ch4.5_h_008"
    h "Miss Haruna Takanagi, then. Are you the visitor from another world the headmaster told me about?"

    $ show_sprites(("l 1", "h 1 happy"))

    voice "ch4.5_l_009"
    l "Allow me to explain everything."

    voice "ch4.5_l_010"
    l "Your Highness, please hear me out and try not to be alarmed."

    $ show_sprites(("l 1", "h 1"))

    voice "ch4.5_h_009"
    h "Very well, Louise. I'll hear what you have to say with an open mind."

    $ show_sprites(None)
 # [BG hide] (пустой тайм-скип: 3 строки канона) [BG hide][BG +36 (royal_reception_room_evening)][TRANS]
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)
    th "………………{#ch4.5_null_a}"

    $ dissolve_fx("royal_reception_room_evening", duration=1.0, hide=True, window_hide=True)
    $ show_sprites(("l 1", "h 1"))

    voice "ch4.5_h_010"
    h "I see. I understand the general situation."

    voice "ch4.5_h_011"
    h "As the headmaster said, Haruna Takanagi wasn't summoned as a familiar…"

    voice "ch4.5_h_012"
    h "And the reason for that is still unknown, you say."

    voice "ch4.5_l_011"
    l "Yes."

    $ show_sprites(("l 1", "h 1 happy"))

    voice "ch4.5_h_013"
    h "Very well. Haruna Takanagi will remain in your sole care, Louise Françoise."

    $ show_sprites(("l 1", "h 1"))

    voice "ch4.5_h_014"
    h "However, given the circumstances, I must forbid you to make it public that she came from another world."

    $ show_sprites(("l 1", "h 1 sad"))

    voice "ch4.5_h_015"
    h "Someone might try to use her for their own sinister ends."

    $ show_sprites(("l 1 happy", "h 1"))

    voice "ch4.5_l_012"
    l "Your Highness, please allow me to express my deepest gratitude for your understanding."

    $ show_sprites(("ha 2 happy", "h 1"))

    voice "ch4.5_ha_002"
    ha "Thank you, Your Majesty."

    $ show_sprites(("ha 2 happy", "h 1",))

    voice "ch4.5_h_016"
    h "Miss Haruna."
    $ show_sprites(("ha 2", "h 1",))
    voice "ch4.5_ha_003"
    ha "Yes.{#ch4.5_d036}"

    $ show_sprites(("ha 2", "h 1 happy"))

    voice "ch4.5_h_017"
    h "It can't be easy to find yourself living in another world so suddenly, but please stay strong."

    $ show_sprites(("ha 2", "h 1"))

    voice "ch4.5_h_018"
    h "I'm sure the day will come when both you and Louise's familiar can return home."

    $ show_sprites(("ha 2 happy", "h 1"))

    voice "ch4.5_ha_004"
    ha "Thank you very much.{#ch4.5_d039}"

    $ show_sprites(("si 1 happy",))

    voice "ch4.5_si_002"
    si "I'm so relieved. Is everything settled now?"

    $ show_sprites(("si 1 happy", "s 2"))

    voice "ch4.5_s_005"
    s "Yeah, I guess so.{#ch4.5_d041}"

    $ show_sprites(None)
    $ fade_fx("royal_reception_room_evening")

 # ==== SCENE 256 (продолжение) ==== (BG hide → BG +36 (royal_reception_room_evening), TRANS 1000;
    # BGM не меняется — t9 продолжается до stop в 1842)
    $ show_sprites(("h 1",))

    voice "ch4.5_h_019"
    h "By the way, Louise, there's another reason I sent for you."

    $ show_sprites(("l 1", "h 1"))

    voice "ch4.5_l_013"
    l "Oh… Really?!"

    $ show_sprites(("l 1 sad", "h 1"))

    voice "ch4.5_l_014"
    l "I was so sure you'd sent for me because of Haruna…"

    $ show_sprites(("l 1 sad", "h 1"))

    voice "ch4.5_h_020"
    h "No. I only learned of Miss Haruna today."

    $ show_sprites(("l 1 sad", "h 1 sad"))

    voice "ch4.5_h_021"
    h "The matter I wish to discuss is, in a sense, quite serious."

    $ show_sprites(("s 2", "h 1 sad"))

    voice "ch4.5_s_006"
    s "What is this grave problem?"

    $ show_sprites(("l 1 angry", "h 1 sad",))

    voice "ch4.5_l_015"
    l "Saito! Didn't I just tell you not to speak to her so casually?!"
    $ show_sprites(("l 1", "h 1 sad",))
    voice "ch4.5_l_016"
    l "I am terribly sorry, Your Majesty. The fault is entirely mine as his master…"

    $ show_sprites(("l 1", "h 1"))

    voice "ch4.5_h_022"
    h "It's all right, Louise. Now, let me explain."

    voice "ch4.5_h_023"
    h "Miss Haruna, Miss Siesta. I am sorry, but could you please excuse us for a moment?"

    $ show_sprites(("ha 2 sad", "h 1"))

    voice "ch4.5_ha_005"
    ha "Yes, of course."

    $ show_sprites(("si 1", "h 1"))

    voice "ch4.5_si_003"
    si "Then, we will take our leave."

    $ show_sprites(("s 2",))
    th "Haruna seemed a bit anxious, but the two of them bowed deeply and left the audience chamber, escorted by the attendants."

    stop music fadeout 1.0
    $ show_sprites(None)
    $ fade_fx("royal_reception_room_evening", new_music="t27")

    # ==== SCENE 256 (завершение) ==== (BGM +28 → t27)
    $ show_sprites(("h 1",))

    voice "ch4.5_h_024"
    h "Now then, to the main topic."

    $ show_sprites(("h 1",))

    voice "ch4.5_h_025"
    h "Louise, have you and your familiar heard about the mysterious figure known as the 'Bomb User' who's been active of late?"

    # [lay8 x=224 — точечный сдвиг не копируется][lay1 +302 (l 1) dir=1A]
    $ show_sprites(("l 1", "h 1"))

    voice "ch4.5_l_017"
    l "Yes. The Academy was attacked just the other day. We believe it was the Bomb User's doing."

    # [lay8 +770 (h 1 sad) dir=1A]
    $ show_sprites(("l 1", "h 1 sad"))

    voice "ch4.5_h_026"
    h "Is that so… Louise, did you see who that person was?"

    $ show_sprites(("l 1 sad", "h 1 sad"))

    voice "ch4.5_l_018"
    l "Yes… But I could not see their face."

    $ show_sprites(("l 1 sad", "h 1 sad"))

    voice "ch4.5_h_027"
    h "What a pity. We've conducted our own investigation to identify the culprit."

    $ show_sprites(("l 1 sad", "h 1"))

    voice "ch4.5_h_028"
    h "Judging by the description of the culprit and the locations of the attacks, we've identified a possible suspect."

    $ show_sprites(("s 2 happy", "h 1"))

    voice "ch4.5_s_007"
    s "Oh, that makes things easy. So all we have to do is find the culprit and bring them here, right, Princess?"

    $ show_sprites(("l 3 angry", "h 1"))

    voice "ch4.5_l_019"
    l "Hey, don't go jumping to conclusions!"

    $ show_sprites(("l 3 angry", "h 1"))

    voice "ch4.5_h_029"
    h "Well, your familiar has the right idea, but…"

    $ show_sprites(("l 3 angry", "h 1"))

    voice "ch4.5_h_030"
    h "We're told the culprit was rather short and quick on their feet, wrapped from head to toe in a hooded robe."

    $ show_sprites(("l 3 angry", "h 1"))

    voice "ch4.5_h_031"
    h "So our intelligence service believes the culprit is a boy of small stature."

    $ show_sprites(("l 1", "h 1"))

    voice "ch4.5_l_020"
    l "A boy… you say?"

    $ show_sprites(("l 1", "h 1"))

    voice "ch4.5_h_032"
    h "This is just my own conjecture, but judging by the culprit's appearance, I also think they might be a woman."

    $ show_sprites(("l 1", "h 1"))

    voice "ch4.5_h_033"
    h "When we considered which women might fit that description, one name stood out."

    $ show_sprites(("s 2", "h 1"))

    voice "ch4.5_s_008"
    s "Hmm-hmm."

    $ show_sprites(("s 2", "h 1"))

    voice "ch4.5_h_034"
    h "We have two clues. First, the explosions. Second, if our culprit is female, we're looking for a flat-chested girl."

    $ show_sprites(("l 1 angry", "h 1"))

    voice "ch4.5_l_021"
    l "M-me!?{#ch4.5_d071}"

    $ show_sprites(("l 1 angry", "h 1 sad"))

    voice "ch4.5_h_035"
    h "N-no. I haven't said anything about you yet…"

    $ show_sprites(("l 1 angry", "s 4 happy"))

    voice "ch4.5_s_009"
    s "Ahahahaha…!! Well, who else could it be but Louise?"

    $ show_sprites(("l 3 angry", "s 4 happy"))

    voice "ch4.5_l_022"
    l "H-how dare you accuse your own master of a crime?! You insolent dog!"

    $ show_sprites(("l 3 angry", "s 2 sad"))

    voice "ch4.5_s_010"
    s "N-no, Louise. Calm down. Let's think about this a bit more."

    # 【選択肢】×3 (сцена 256)
    menu ch4_5_256_choice:
        "The Bomb User isn't Louise.{#ch4.5_c256a}":
            jump ch4_5_257
        "The Bomb User is Louise.{#ch4.5_c256b}":
            jump ch4_5_258
        "What else do we know?{#ch4.5_c256c}":
            jump ch4_5_259


label ch4_5_257:
    # ==== SCENE 257 ==== (ветка «Луиза невиновна»)
    $ show_sprites(("l 3 angry", "s 2"))

    voice "ch4.5_s_011"
    s "Louise is not the culprit."

    $ show_sprites(("l 3 angry", "s 2 happy"))

    voice "ch4.5_s_012"
    s "I was with Louise when the Bomb User showed up at the Academy. She has an alibi."

    # 【好感度】ルイズ 10
    $ update_sympathy(10, char_key="louise")
    $ tndl(30)

    $ show_sprites(("h 1", "s 2 happy"))

    voice "ch4.5_h_036"
    h "I see. That is important testimony."

    # 【好感度】アンリエッタ 30
    $ update_sympathy(30, char_key="henrietta")
    # → next scene 260
    jump ch4_5_260


label ch4_5_258:
    # ==== SCENE 258 ==== (ветка «Луиза виновна»)
    $ show_sprites(("l 3 angry", "s 2"))

    voice "ch4.5_s_013"
    s "The Bomb User is Louise. No mistake."

    $ show_sprites(("h 4 angry", "s 2",))

    voice "ch4.5_h_037"
    h "What did you say? Please don't repeat that joke outside this room."

    # 【好感度】アンリエッタ -30
    $ update_sympathy(-30, char_key="henrietta")

    $ show_sprites(("h 4 angry", "s 4",))

    voice "ch4.5_s_014"
    s "Explosions and a flat chest. You could search all of Tristania, and only Louise would fit the bill."

    play sound sfx_0061
    $ shake_fx()

    $ show_sprites(("s 2 sad",))

    voice "ch4.5_s_015"
    s "O-ow… You really put your back into that one."

    $ show_sprites(("l 1 angry", "s 2 sad"))

    voice "ch4.5_l_023"
    l "E-enough of this nonsense! You're in the presence of Her Majesty!"

    # 【好感度】ルイズ -10
    $ update_sympathy(-10, char_key="louise")
    $ tndl(-30)

    $ show_sprites(("l 1 angry", "h 1 sad"))

    voice "ch4.5_h_038"
    h "Louise, calm down. I believe in you."

    # → next scene 260
    jump ch4_5_260


label ch4_5_259:
    # ==== SCENE 259 ==== (ветка «Другая информация»)
    $ show_sprites(("l 3 angry", "s 2 sad"))

    voice "ch4.5_s_016"
    s "Isn't there any other information? With just this, we can't tell if it's Louise or someone else."

    $ show_sprites(("l 1", "s 2 sad"))

    voice "ch4.5_l_024"
    l "It's not me!"

    $ show_sprites(("l 1", "s 4 sad"))

    voice "ch4.5_s_017"
    s "I know that.{#ch4.5_d087}"

    $ show_sprites(("h 1", "s 4 sad"))

    voice "ch4.5_h_039"
    h "Precisely. Your familiar is quite right."

    # → next scene 260
    jump ch4_5_260


label ch4_5_260:
    # ==== SCENE 260 ==== (сход веток; BGM +28 → t27)
    $ show_sprites(("h 1",))

    voice "ch4.5_h_040"
    h "Louise, I'd like you and your familiar to investigate these attacks and apprehend the Bomb User."

    $ show_sprites(("l 1 sad", "h 1"))

    voice "ch4.5_l_025"
    l "Your Highness need only command me!"

    $ show_sprites(("l 1", "h 1"))

    voice "ch4.5_l_026"
    l "I, Louise Françoise, third daughter of the ducal house of La Vallière, swear on my honor as a noble to bring the Bomb User before Your Highness!"

    $ show_sprites(("l 1", "h 1 sad"))

    voice "ch4.5_h_041"
    h "In truth, Louise, you're my friend. I wish I didn't have to ask you to do something so dangerous."

    $ show_sprites(("l 1", "h 1 sad"))

    voice "ch4.5_l_027"
    l "You're too kind, Your Highness. I promise I won't let you down."

    $ show_sprites(("s 2", "h 1 sad"))

    voice "ch4.5_s_018"
    s "You can count on us to bring you good news, Princess!"

    $ show_sprites(("s 2", "h 1 happy"))

    voice "ch4.5_h_042"
    h "How reassuring! Louise, I have every confidence in you and your familiar."

    play sound sfx_0063
    # [BGM stop=1000][SE se0 play=+63][BG vibrate=14] — SE не портируется
    stop music fadeout 1.0
    $ shake_fx(new_music="t26")

    # [BGM +27 → t26][lay8 +768 (h 1 angry)]

    $ show_sprites(("s 2", "h 1 angry"))

    voice "ch4.5_h_043"
    h "Nn…!!"

    $ show_sprites(("l 1 angry", "h 1 angry"))

    voice "ch4.5_l_028"
    l "Kyaah!!"

    $ show_sprites(("l 1 angry", "s 2 angry"))

    voice "ch4.5_s_019"
    s "What!?{#ch4.5_d098}"

    th "Suddenly, a deafening explosion rang out."

    voice "ch4.5_s_020"
    s "Talk about speaking of the devil!"

    $ show_sprites(("l 3 angry", "s 2 angry"))

    voice "ch4.5_l_029"
    l "Heh, just what I was hoping for. Let's go, Saito! Your Highness, please get to safety!"

    $ show_sprites(("l 3 angry", "h 1 angry"))

    voice "ch4.5_h_044"
    h "Louise!!{#ch4.5_d101}"

    $ show_sprites(("l 1", "h 1 angry"))

    voice "ch4.5_l_030"
    l "……!?"

    $ show_sprites(("l 1", "h 1 sad"))

    voice "ch4.5_h_045"
    h "Louise. Promise me you won't do anything reckless."

    $ show_sprites(("l 3", "h 1 sad"))

    voice "ch4.5_l_031"
    l "Of course. Now hurry, get further inside!"

    $ show_sprites(("l 3", "s 4 angry"))

    voice "ch4.5_s_021"
    s "Derf, it's our turn now."

    play sound sfx_0065
    $ show_sprites(("l 3", "s 8 angry"))

    voice "ch4.5_d_001"
    d "Now you're getting into it, partner! Don't let your guard down!"

    $ show_sprites(("l 3", "s 2 angry"))

    voice "ch4.5_s_022"
    s "Louise, this way!"

    $ show_sprites(("l 1 angry",))

    voice "ch4.5_l_032"
    l "H-hey! Wait a minute!"

    $ show_sprites(("l 3 angry",))

    voice "ch4.5_l_033"
    l "Grr… Just you wait, Bomb User. I'll catch you if it's the last thing I do!"

    stop se1
    stop music fadeout 1.0
    $ show_sprites(None)
    # → next scene 261
    jump ch4_6
