# Глава 2, часть 5 (сцены 115–120 + карта перемещения round 2):
# ужин в комнате Луизы (CG155/157), выбор 116/117, совет в комнате Сиесты
# (сцена 119, CG109), прощание с Харуной (120) → ch2_5_map → локации 1281–1296.
# Источник: ps2_source/chapters/chapter_03_黒髪の来訪者.txt (scene 0115…0120)
# Точные аргументы: ps2_source/events_full/chapter_03_黒髪の来訪者.txt (SCENE 0115…0120)
# Сцены 121–124 — редиректы движка (0 реплик), не портируются.
# Локации round 2 (1281–1296) — в script-ch2_5b.rpy.

default ch2_5_visited = set()

label ch2_5:
    # ==== SCENE 115 ====
    $ fade_fx("louise_room_night", new_music="t19", sprites=("s 1 sad",))

    voice "ch2.5_s_176"
    s "Louise… What happened, anyway?"

    $ show_sprites(("si 4 sad", "s 1 sad"))
    voice "ch2.5_si_025"
    si "…{#dots}"

    $ fade_fx("ha_sick_3", type="cg")
    ha "…{#dots}"

    $ fade_fx("louise_room_night", sprites=("si 4 sad", "s 3 sad"))
    voice "ch2.5_s_177"
    s "U-um… Did I do something wrong?"

    $ show_sprites(("si 1", "s 3 sad"))
    voice "ch2.5_si_026"
    si "I'll go."

    $ show_sprites(("si 1", "s 1 sad"))
    voice "ch2.5_s_178"
    s "Go where…?"

    voice "ch2.5_si_027"
    si "To look for Miss Vallière… I think it might be better if I talked to her instead of you, Saito-san."

    voice "ch2.5_si_028"
    si "I'll find her and bring her back. You wait here, Saito-san."

    $ show_sprites(("s 1 sad",))
    voice "ch2.5_s_179"
    s "Ah, Siesta…"

    play sound sfx_0057
    $ ps2_wait_se0()
    play sound sfx_0056
    $ show_sprites(("s 3 sad",))
    voice "ch2.5_s_180"
    s "Maybe I should go look for Louise, too… I know Siesta told me to wait here, but I can't shake the feeling this is my fault…"

    $ fade_fx("ha_sick_3", type="cg")
    voice "ch2.5_ha_033"
    ha "Wait!"

    voice "ch2.5_s_181"
    s "Haruna?"

    voice "ch2.5_ha_034"
    ha "Don't go, Hiraga-kun. Don't leave me all alone…"

    voice "ch2.5_s_182"
    s "Haruna…"

    menu:
        "Go with Siesta to look for Louise{#ch2.5_m115a}":
            jump ch2_5_chase
        "Stay by Haruna's side{#ch2.5_m115b}":
            jump ch2_5_stay

label ch2_5_chase:
    # ==== SCENE 116 ====
    voice "ch2.5_ha_035"
    ha "You're going to leave me behind…? All alone again…"

    $ update_sympathy(-10, char_key="haruna")

    voice "ch2.5_s_183"
    s "Haruna…"

    th "I'm worried about Louise. She must've gotten the wrong idea about something, sulked, then blown up."
    $ tndl(30)

    th "But… I can't leave Haruna all alone right now… can I?"

    jump ch2_5_dinner

label ch2_5_stay:
    # ==== SCENE 117 ====
    voice "ch2.5_ha_036"
    ha "Hiraga-kun, you're not going, right? You won't disappear on me again?"

    voice "ch2.5_s_184"
    s "I told you, I won't disappear. Don't worry, just calm down."

    $ fade_fx("ha_sick_2", type="cg", new_music="t21", restart_music=True, music_fadeout=0.5)

    voice "ch2.5_ha_037"
    ha "Thank goodness…"

    $ update_sympathy(10, char_key="haruna")
    $ tndl(-30)

    th "When Haruna came to this world, she didn't know a soul. There was no one to help her, either."

    th "No wonder it means so much to her to have a familiar face around."

    $ fade_fx("ha_sick_3", type="cg", new_music="t19")

    jump ch2_5_dinner

label ch2_5_dinner:
    # ==== SCENE 118 ====
    voice "ch2.5_s_185"
    s "Got it. I'm not going anywhere. Anyway, let's hurry up and finish dinner."

    voice "ch2.5_ha_038"
    ha "O-oh. Right…"

    th "I'll leave Louise to Siesta for now. She'll probably be fine."

    voice "ch2.5_ha_039"
    ha "Hiraga-kun, what's wrong?"

    voice "ch2.5_s_186"
    s "Hm? No, it's nothing."

    jump ch2_5_council

label ch2_5_council:
    # ==== SCENE 119 ====
    $ fade_fx("si_room_night", new_music="t27", sprites=("l 1 sad",))

    voice "ch2.5_l_020"
    l "…What am I even thinking? I don't even know myself."

    voice "ch2.5_l_021"
    l "Saito didn't even do anything wrong… and I still said all that to him. I'm awful…"

    $ show_sprites(("l 1 angry",))
    voice "ch2.5_l_022"
    l "Even so, the way that girl Haruna talked rubbed me the wrong way."

    voice "ch2.5_l_023"
    l "Being from the same world as Saito means she's a commoner."

    voice "ch2.5_l_024"
    l "I couldn't just let a commoner speak to me like that, but…"

    $ show_sprites(("l 1 sad",))
    voice "ch2.5_l_025"
    l "Still, I didn't have to make such a fool of myself… How am I supposed to face them now?"

    play sound sfx_0057

    voice "ch2.5_l_026"
    l "…?{#ch2.5_l5865}"

    $ show_sprites(("l 1 sad", "si 1"))
    play sound sfx_0056

    voice "ch2.5_si_029"
    si "There you are, Miss Vallière! I've been looking for you."

    $ show_sprites(("l 3 angry", "si 1"))
    voice "ch2.5_l_027"
    l "Siesta… W-what do you want, commoner?"

    voice "ch2.5_si_030"
    si "I asked Saito-san to stay in the room. It's just the two of us, Miss Vallière. No one else can hear us."

    $ show_sprites(("l 3", "si 1"))
    voice "ch2.5_l_028"
    l "Huh…?{#ch2.5_l5867}"

    voice "ch2.5_si_031"
    si "Miss Vallière. I understand how you feel."

    $ show_sprites(("l 3 sad", "si 1"))
    voice "ch2.5_l_029"
    l "W-what are you talking about?"

    $ show_sprites(("l 3 sad", "si 1 sad"))
    voice "ch2.5_si_032"
    si "Ever since Haruna-san showed up, Saito-san hasn't thought about anyone else…"

    $ show_sprites(("l 3 sad", "si 1 angry"))
    voice "ch2.5_si_033"
    si "Well, perhaps that's going too far. But Haruna-san does come first with him right now."

    $ show_sprites(("l 3 sad", "si 1 sad"))
    voice "ch2.5_si_034"
    si "I know Saito-san is just being his usual kind self, of course."

    $ show_sprites(("l 1 sad", "si 1 sad"))
    voice "ch2.5_l_030"
    l "…{#dots}"

    $ show_sprites(("l 1 sad", "si 1"))
    voice "ch2.5_si_035"
    si "There's no doubt in my mind that Haruna-san has feelings for Saito-san."

    voice "ch2.5_si_036"
    si "At this rate, Haruna-san will steal Saito-san away from us. And if that were all, I could live with it…"

    $ show_sprites(("l 1 sad", "si 1 sad"))
    voice "ch2.5_si_037"
    si "What if he leaves the Academy with Haruna-san to look for a way back to their world? That's what I fear most."

    $ show_sprites(("l 1 sad", "si 1"))
    voice "ch2.5_si_038"
    si "I'll be frank, Miss Vallière. Why don't we join forces for the time being?"

    $ show_sprites(("l 1", "si 1"))
    voice "ch2.5_l_031"
    l "I see your point. But since when does a commoner get to tell me what to do?"

    $ show_sprites(("l 1", "si 1 sad"))
    voice "ch2.5_si_039"
    si "Miss Vallière, I won't question your principles, but I'm afraid things are more serious than you think."

    $ show_sprites(("l 1 sad", "si 1 sad"))
    voice "ch2.5_l_032"
    l "…{#dots}"

    voice "ch2.5_si_040"
    si "Haruna-san comes from the same world as Saito-san."

    voice "ch2.5_l_033"
    l "Th-that's true, but…"

    voice "ch2.5_si_041"
    si "Saito-san won't say it, but I'm sure he's homesick even now."

    voice "ch2.5_si_042"
    si "And to Saito-san, Haruna-san is a little piece of home."

    voice "ch2.5_si_043"
    si "I'm sure Saito-san feels something special for Haruna-san."

    $ show_sprites(("l 1 sad", "si 1 angry"))
    voice "ch2.5_si_044"
    si "And to make matters worse, Saito-san reminds Haruna-san of home, too. And she's trying to use that to her advantage."

    $ show_sprites(("l 3 angry", "si 1 angry"))
    voice "ch2.5_l_034"
    l "U-use it?!"

    $ show_sprites(("l 3 angry", "si 1"))
    voice "ch2.5_si_045"
    si "Take Haruna-san, for instance. She should've been feeling better by this evening."

    $ show_sprites(("l 3", "si 1"))
    voice "ch2.5_l_035"
    l "Really?{#ch2.5_l5874}"

    voice "ch2.5_si_046"
    si "Yes. I do believe she was quite ill this morning."

    voice "ch2.5_si_047"
    si "But I've been watching her. When she says she's too ill to get out of bed, she's lying. I'm sure of it."

    $ show_sprites(("l 3 angry", "si 1"))
    voice "ch2.5_l_036"
    l "…So you're saying she's playing sick to take advantage of Saito's kindness?"

    voice "ch2.5_si_048"
    si "Exactly. Saito-san is so honest, so kind and so easy to fool that he hasn't noticed a thing."

    $ show_sprites(("l 3 sad", "si 1"))
    voice "ch2.5_l_037"
    l "Was that a little dig at him…?"

    voice "ch2.5_si_049"
    si "Haruna-san's been playing sick to keep Saito-san all to herself."

    voice "ch2.5_si_050"
    si "I believe she saw the relationship between us and Saito-san, and decided to make her move."

    voice "ch2.5_si_051"
    si "If we do nothing, we'll be playing right into Haruna-san's hands."

    $ show_sprites(("l 3 happy", "si 1"))
    voice "ch2.5_l_038"
    l "Heh… So she thought she could get away with that in my own room…"

    $ show_sprites(("l 3 angry", "si 1"))
    voice "ch2.5_l_039"
    l "She must really take me for a fool."

    $ fade_fx("l_si_agreement", type="cg", new_music="t24", restart_music=True, music_fadeout=0.5)

    voice "ch2.5_l_040"
    l "Fine. A truce, then. But only until we put that nasty little schemer in her place."

    voice "ch2.5_si_052"
    si "Then we have an alliance."

    voice "ch2.5_k_038"
    k "You two are up to something interesting again, I see."

    $ fade_fx("si_room_night", new_music="t29", sprites=("l 3 angry", "k 1 happy"), restart_music=True, music_fadeout=0.5)
    voice "ch2.5_l_041"
    l "Kirche! What are you doing here?!"

    voice "ch2.5_k_039"
    k "Oh, I'm not the only one."

    $ show_sprites(("l 3 angry", "t 1"))
    voice "ch2.5_t_026"
    t "…I just happened to drop by."

    $ show_sprites(("l 1 angry", "t 1"))
    voice "ch2.5_l_042"
    l "T-Tabitha!"

    $ show_sprites(("l 1 angry", "k 1 happy"))
    voice "ch2.5_k_040"
    k "Honestly, I just happened to pass by. And with Darling involved, I ended up listening to the whole thing."

    voice "ch2.5_l_043"
    l "O-oh no, you don't mean…"

    $ show_sprites(("l 1 angry", "k 1"))
    voice "ch2.5_k_041"
    k "Don't get the wrong idea. I'm offering to help."

    $ show_sprites(("si 1 sad", "k 1"))
    voice "ch2.5_si_053"
    si "Miss Zerbst?"

    voice "ch2.5_k_042"
    k "I won't get in your way. And of course I won't breathe a word to Darling or Haruna."

    $ show_sprites(("si 1 sad", "k 1 happy"))
    voice "ch2.5_k_043"
    k "In return, I get to watch. Do we have a deal?"

    $ show_sprites(("l 1", "k 1 happy"))
    voice "ch2.5_l_044"
    l "I seriously doubt you'll keep your word, but… all right."

    voice "ch2.5_k_044"
    k "Then do your best for me too. Good night."

    $ show_sprites(("l 1", "t 1"))
    voice "ch2.5_t_027"
    t "…Good night."

    $ fade_fx("l_si_agreement", type="cg")

    voice "ch2.5_l_045"
    l "We'll work out a plan later. I'm not letting Haruna act like she owns the place forever."

    voice "ch2.5_si_054"
    si "Yes, Miss Vallière! For Saito-san's sake too!"

    voice "ch2.5_l_046"
    l "I-I don't care about Saito! He never gives his master a second thought. As if I'd care about that stupid familiar…"

    voice "ch2.5_si_055"
    si "R-right…"

    jump ch2_5_after

label ch2_5_after:
    # ==== SCENE 120 ====
    $ fade_fx("ha_sick_3", type="cg", new_music="t10")

    voice "ch2.5_ha_040"
    ha "Thank you for the meal."

    voice "ch2.5_s_187"
    s "I'll take the dishes. Haruna, you rest now."

    voice "ch2.5_ha_041"
    ha "O-okay. Thank you, Hiraga-kun."

    voice "ch2.5_s_188"
    s "Nah, it's nothing."

    th "What's keeping those two, anyway…?"

    th "I wonder if Siesta can't find Louise?"

    th "Or maybe it's Louise. She can be so stubborn about the strangest things… Maybe she wants to come back but can't bring herself to."

    voice "ch2.5_ha_042"
    ha "Hiraga-kun, what's wrong? You're spacing out."

    voice "ch2.5_s_189"
    s "…Guess there's no helping it."

    voice "ch2.5_ha_043"
    ha "Hiraga-kun?"

    voice "ch2.5_s_190"
    s "Sorry. I'm just stepping out for a bit."

    voice "ch2.5_ha_044"
    ha "Where are you going?"

    voice "ch2.5_s_191"
    s "To look for Louise."

    voice "ch2.5_ha_045"
    ha "Do you really have to go, Hiraga-kun? Louise-san will be back soon, won't she? I think Siesta-san already went to get her."

    voice "ch2.5_s_192"
    s "No, she won't. My master's too stubborn for that."

    voice "ch2.5_s_193"
    s "Unless I go and get her, she'll be too proud to come back on her own. She's a real handful."

    voice "ch2.5_s_194"
    s "I'll be right back, so don't worry. Now get some rest."

    play sound sfx_0057
    $ ps2_wait_se0()
    play sound sfx_0056

    voice "ch2.5_ha_046"
    ha "…Oh, Hiraga-kun… Why does he have to be so kind to everyone?"

    $ fade_fx("hallway_night", new_music="t19", sprites=("s 1",))

    th "Right… Easier said than done. Where did Louise get to, anyway?"

    window auto hide None
    stop se1
    $ dissolve_fx("black", duration=1.0, hide=True, stop_music=True)
    $ ch2_5_visited = set()
    jump ch2_5_map

label ch2_5_map:
    if len(ch2_5_visited) >= 1:
        jump ch2_5_leave
    $ show_sprites(None)
    # Выбор локации round 2 (【移動】 после сцены 120): цель Leave по moveInit —
    # сцена 125 (jump ch2_6). Контент локаций (сцены 1281–1296) —
    # в script-ch2_5b.rpy; после визита локация убирается из карты.
    $ choices = []
    if "l_room" not in ch2_5_visited:
        $ choices.append({"char": "haruna", "text": "Louise's Room", "target": "l_room_ch2_5"})
    if "kirche_room" not in ch2_5_visited:
        $ choices.append({"char": "kirche", "text": "Kirche's Room{#ch2.5_kroom}", "target": "kirche_room_ch2_5"})
    if "tabitha_room" not in ch2_5_visited:
        $ choices.append({"char": "tabitha", "text": "Tabitha's Room", "target": "tabitha_room_ch2_5"})
    if "corridor" not in ch2_5_visited:
        $ choices.append({"text": "Hallway", "target": "corridor_ch2_5"})
    $ choices.append({"text": "Leave{#ch2.5_leave}", "target": "ch2_5_leave", "jump": True})
    $ sprite_choice(choices)
    jump ch2_5_map
    return

label ch2_5_leave:
    jump ch2_6
