# Глава 2, часть 4c (сцены 1266–1280): выбор локации — 中庭 (Кирхе),
# 教室 (Табита) и ルイズの部屋 (Харуна).
# Источник: ps2_source/chapters/chapter_03_黒髪の来訪者.txt (scene 01266…01280)
# Точные аргументы: ps2_source/events_full/chapter_03_黒髪の来訪者.txt (SCENE 01266…01280)
# Вызываются из карты script-ch2_4.rpy (ch2_4_map) как цели sprite_choice.

label yard_ch2_4:
    # ==== SCENE 1266 ====
    $ fade_fx("yard_evening", new_music="t7", sprites=("d 1", "s 2"))

    voice "ch2.5_s_049"
    s "Because of the commotion earlier, there's hardly anyone around."

    voice "ch2.5_d_003"
    d "Most folks have more sense than to go lookin' for trouble."

    voice "ch2.5_s_050"
    s "Yeah, true."

    voice "ch2.5_d_004"
    d "Then again, you're one of the rare exceptions, partner."

    $ show_sprites(("d 1", "s 4 angry"))
    voice "ch2.5_s_051"
    s "Shut up."

    $ show_sprites(("k 1", "s 4 angry"))
    voice "ch2.5_k_001"
    k "Why, hello, Darling! What brings you here?"

    $ update_sympathy(20, char_key="kirche")

    $ show_sprites(("k 1", "s 2"))
    voice "ch2.5_s_052"
    s "Kirche? What are you doing here?"

    voice "ch2.5_k_002"
    k "What are YOU doing here, Darling?"

    voice "ch2.5_s_053"
    s "I was worried those guys might come back, so I thought I'd take a look around."

    $ show_sprites(("k 4 shy", "s 2"))
    voice "ch2.5_k_003"
    k "That's my Darling! I do love that brave streak of yours!"

    voice "ch2.5_s_054"
    s "But what about you, Kirche — why did you come back? They might still be here."

    $ show_sprites(("k 1 happy", "s 2"))
    voice "ch2.5_k_004"
    k "Oh, are you worried about me? How sweet of you, Darling!"

    $ show_sprites(("k 1 happy", "s 4 sad"))
    voice "ch2.5_s_055"
    s "Look…"

    menu:
        "I'd worry about anyone.{#ch2.5_m1266a}":
            # ==== SCENE 1267 ====
            $ show_sprites(("k 1 happy", "s 2"))
            voice "ch2.5_s_056"
            s "I'd worry about anyone."

            $ show_sprites(("k 1", "s 2"))
            voice "ch2.5_k_005"
            k "Oh my, what a shame. I'd just hoped you'd worry about me alone…"

            voice "ch2.5_s_057"
            s "How could I do that? If I saw someone I knew here, of course I'd worry about them."

            $ show_sprites(("k 4 shy", "s 2"))
            voice "ch2.5_k_006"
            k "My, you really do have a big heart, Darling."

            $ show_sprites(("k 4 shy", "s 4 sad"))
            voice "ch2.5_s_058"
            s "Is that so?{#ch2.5_s9513}"

            $ show_sprites(("k 1", "s 4 sad"))
            voice "ch2.5_k_007"
            k "That's right."

        "I'm worried because it's you, Kirche.{#ch2.5_m1266b}":
            # ==== SCENE 1268 ====
            $ show_sprites(("k 1 happy", "s 2"))
            voice "ch2.5_s_059"
            s "It's you I'm worried about, Kirche."

            voice "ch2.5_k_008"
            k "My, how very frank of you!"
            $ tndl(-30)

            $ show_sprites(("k 1 happy", "s 2 angry"))
            voice "ch2.5_s_060"
            s "Come on, take this seriously. I know you're strong, Kirche, but we don't even know who we're up against."

            $ show_sprites(("k 1 shy", "s 2 angry"))
            voice "ch2.5_k_009"
            k "I never let my guard down. A fight could break out at any moment. But I'm glad you told me how you feel, Darling."

            $ update_sympathy(10, char_key="kirche")

            $ show_sprites(("k 1 shy", "s 4 sad"))
            voice "ch2.5_s_061"
            s "Hah."

            $ show_sprites(("k 1", "s 4 sad"))
            voice "ch2.5_k_010"
            k "What girl wouldn't be happy to have a knight who cares about her?"

        "It's not like I'm worried about you.{#ch2.5_m1266c}":
            # ==== SCENE 1269 ====
            $ show_sprites(("k 1 happy", "s 4 happy"))
            voice "ch2.5_s_062"
            s "It's not like I'm worried about you."

            $ show_sprites(("k 4 angry", "s 4 happy"))
            voice "ch2.5_k_011"
            k "What's that supposed to mean?"

            $ update_sympathy(-10, char_key="kirche")
            $ tndl(30)

            voice "ch2.5_s_063"
            s "Well, you're one of the stronger mages I've met, Kirche. Wouldn't it be an insult to worry about you?"

            voice "ch2.5_k_012"
            k "You've got a point, but saying it like that is an insult."

            $ show_sprites(("k 4 angry", "s 4 sad"))
            voice "ch2.5_s_064"
            s "Oh. I-is it? Sorry."

            $ show_sprites(("k 1", "s 4 sad"))
            voice "ch2.5_k_013"
            k "Never mind. Just watch what you say next time."

            voice "ch2.5_s_065"
            s "Yes."

    # ==== SCENE 1270 ====
    $ show_sprites(("k 1", "s 2"))
    voice "ch2.5_s_066"
    s "So what are you doing here, Kirche?"

    voice "ch2.5_k_014"
    k "I thought those men might have left some little clue behind, so I was having a look around."

    voice "ch2.5_s_067"
    s "So, did you find anything, Kirche?"

    voice "ch2.5_k_015"
    k "Well, that explosion was caused by a bomb. There's no trace of magic. That's about all I can tell you."

    voice "ch2.5_k_016"
    k "Professor Colbert did take some soil samples back to his lab, though. I imagine he plans to run some tests of his own."

    voice "ch2.5_s_068"
    s "I see. If you find anything, let me know too."

    $ show_sprites(("k 1 happy", "s 2"))
    voice "ch2.5_k_017"
    k "I will. Good luck on your rounds, Darling!"

    $ ch2_4_visited.add("yard")
    return

label classroom_ch2_4:
    # ==== SCENE 1271 ====
    $ fade_fx("classroom_evening", new_music="t8", sprites=("s 2",))

    voice "ch2.5_s_069"
    s "Doesn't look like anything got damaged here. Oh, there's Tabitha."

    $ show_sprites(("t 1", "s 4 sad"))
    t "…{#dots}"

    $ update_sympathy(30, char_key="tabitha")

    th "She's got her nose in a book as usual, as if all that commotion had never happened."

    voice "ch2.5_s_070"
    s "Hey, Tabitha. Was the classroom all right?"

    voice "ch2.5_t_001"
    t "…All right?"

    voice "ch2.5_s_071"
    s "I mean the explosion. You heard that loud bang outside, right?"

    voice "ch2.5_t_002"
    t "…(Nods.)"

    voice "ch2.5_s_072"
    s "And you, Tabitha? Are you all right?"

    voice "ch2.5_t_003"
    t "…Yes. Why?"

    voice "ch2.5_s_073"
    s "What do you mean, 'why'…?"

    voice "ch2.5_t_004"
    t "…Why do you ask that?"

    voice "ch2.5_s_074"
    s "Because…"

    menu:
        "I was worried about you.{#ch2.5_m1271a}":
            # ==== SCENE 1272 ====
            $ show_sprites(("t 1", "s 2"))
            voice "ch2.5_s_075"
            s "Because I was worried about you, Tabitha."

            voice "ch2.5_t_005"
            t "…I see.{#ch2.5_t15421}"

            $ update_sympathy(15, char_key="tabitha")
            $ tndl(-30)

            $ show_sprites(("t 1", "s 4 sad"))
            voice "ch2.5_s_076"
            s "…Yeah."

            th "Wow. She brushed me off so neatly, it's almost refreshing…"

            voice "ch2.5_t_006"
            t "…Why?"

            voice "ch2.5_s_077"
            s "Huh?{#ch2.5_s9532}"

            t "…{#dots}"

            th "Wait… I didn't just imagine that, did I?"

            $ show_sprites(("t 1", "s 2"))
            voice "ch2.5_s_078"
            s "Why…? I guess I just couldn't help wondering if you were okay."

            voice "ch2.5_t_007"
            t "…I see.{#ch2.5_t15423}"

            voice "ch2.5_s_079"
            s "Yeah.{#ch2.5_s9534}"

            t "…{#dots}"

            $ show_sprites(("t 1", "s 4 sad"))
            th "Uh… um… What am I supposed to say to that?!"

            th "I don't think she dislikes me, but…"

        "I was worried about everyone in the classroom.{#ch2.5_m1271b}":
            # ==== SCENE 1273 ====
            $ show_sprites(("t 1", "s 4"))
            voice "ch2.5_s_080"
            s "Because I was worried about everyone in the classroom."

            voice "ch2.5_t_008"
            t "…Everyone's fine."

            voice "ch2.5_s_081"
            s "Oh… I see.{#ch2.5_s9536}"

            voice "ch2.5_s_082"
            s "…{#dots}"

            t "…{#dots}"

            $ show_sprites(("t 1", "s 4 sad"))
            th "Ugh, I'm running out of things to say."

        "No particular reason.{#ch2.5_m1271c}":
            # ==== SCENE 1274 ====
            $ show_sprites(("t 1", "s 4"))
            voice "ch2.5_s_083"
            s "No particular reason."

            voice "ch2.5_t_009"
            t "…I see.{#ch2.5_t15425}"

            $ update_sympathy(-15, char_key="tabitha")
            $ tndl(30)

            voice "ch2.5_s_084"
            s "Uh… yeah."

            t "…{#dots}"

            voice "ch2.5_s_085"
            s "…{#dots}"

            voice "ch2.5_t_010"
            t "…What?{#ch2.5_t15426}"

            $ show_sprites(("t 1", "s 4 sad"))
            voice "ch2.5_s_086"
            s "Oh, nothing… Nothing in particular."

            th "Is she in a bad mood or something? Or am I just keeping her from her book?"

            voice "ch2.5_s_087"
            s "Um, did I interrupt? Sorry about that."

    # ==== SCENE 1275 ====
    voice "ch2.5_t_011"
    t "…So, what are you doing?"

    $ show_sprites(("t 1", "s 4"))
    voice "ch2.5_s_088"
    s "Huh? Oh, um… I'm making the rounds of the Academy."

    voice "ch2.5_t_012"
    t "…I see. Good luck."

    voice "ch2.5_s_089"
    s "R-right.{#ch2.5_s9544}"

    $ show_sprites("s 4")
    voice "ch2.5_s_090"
    s "Hmm… I'm still not sure what to make of her, but at least I know everything's fine here."

    $ show_sprites(("d 1", "s 4"))
    voice "ch2.5_d_005"
    d "Isn't it more likely the lass just didn't notice anything?"

    $ show_sprites(("d 1", "s 4 happy"))
    voice "ch2.5_s_091"
    s "…I trust Tabitha."

    $ show_sprites(("d 1 sad", "s 4 happy"))
    voice "ch2.5_d_006"
    d "Your eyes are darting all over the place, partner."

    $ show_sprites(("d 1 sad", "s 4 sad"))
    voice "ch2.5_s_092"
    s "…{#dots}"

    voice "ch2.5_d_007"
    d "…{#dots}"

    $ show_sprites(("d 1 sad", "s 2"))
    voice "ch2.5_s_093"
    s "Well then. Time to get moving."

    $ ch2_4_visited.add("classroom")
    return

label l_room_ch2_4:
    # ==== SCENE 1276 ====
    $ fade_fx("ha_sick_3", new_music="t10", type="cg")
    play sound sfx_0057

    voice "ch2.5_ha_001"
    ha "Eek?!"

    voice "ch2.5_s_094"
    s "Whoa?!{#ch2.5_s9549}"

    voice "ch2.5_ha_002"
    ha "Ah, Hiraga-kun."

    $ update_sympathy(20, char_key="haruna")

    voice "ch2.5_s_095"
    s "Sorry. I startled you."

    voice "ch2.5_ha_003"
    ha "Oh, no. It's just that the door flew open and startled me a little. Is something wrong?"

    voice "ch2.5_s_096"
    s "Well, you heard that loud bang earlier, right?"

    voice "ch2.5_ha_004"
    ha "Yes. It sounded like fireworks."

    voice "ch2.5_s_097"
    s "Actually, there was an explosion out in the courtyard."

    voice "ch2.5_ha_005"
    ha "An explosion?!"

    voice "ch2.5_s_098"
    s "Yeah… Remember those guys who came after you yesterday? They sneaked into the Academy."

    voice "ch2.5_ha_006"
    ha "Oh… I see."

    voice "ch2.5_s_099"
    s "We drove them off for now, but they might come back. That's why I was making the rounds."

    voice "ch2.5_ha_007"
    ha "Ah… yes, I understand. Hiraga-kun, is there anything I should be careful about…?"

    voice "ch2.5_s_100"
    s "Let's see…{#ellip_009_a}"

    menu:
        "At least I'm glad you're safe, Haruna.{#ch2.5_m1276a}":
            # ==== SCENE 1277 ====
            voice "ch2.5_s_101"
            s "For now, I'm just glad you're safe, Haruna."

            $ dissolve_fx("ha_sick_2", type="cg")
            voice "ch2.5_ha_008"
            ha "Eh?{#ch2.5_h1857}"

            $ update_sympathy(10, char_key="haruna")
            $ tndl(-30)

            voice "ch2.5_s_102"
            s "They were after you, remember? I kept thinking what might happen if they found you."

            voice "ch2.5_ha_009"
            ha "Hiraga-kun… you were worried about me."

            voice "ch2.5_s_103"
            s "Of course I was. How could I not be?"

            voice "ch2.5_ha_010"
            ha "…Thank you."

            $ dissolve_fx("ha_sick_3", type="cg")

        "Make sure nobody else finds you.{#ch2.5_m1276b}":
            # ==== SCENE 1278 ====
            voice "ch2.5_s_104"
            s "Make sure nobody else finds you."

            voice "ch2.5_ha_011"
            ha "I will. Siesta-san warned me, too. I can't let anyone at the Academy see me."

            voice "ch2.5_s_105"
            s "That's good, but… everyone here uses magic, so you can't judge by appearances."

            $ dissolve_fx("ha_sick_2", type="cg")
            voice "ch2.5_ha_012"
            ha "Yes… I'll be careful."

            $ dissolve_fx("ha_sick_3", type="cg")

        "Just stay put, okay?{#ch2.5_m1276c}":
            # ==== SCENE 1279 ====
            voice "ch2.5_s_106"
            s "Just stay put, okay?"

            voice "ch2.5_ha_013"
            ha "Oh, okay. I wasn't planning to leave this room anyway. They told me to stay here."

            voice "ch2.5_s_107"
            s "Good, then you'll be fine."

            voice "ch2.5_s_108"
            s "It's just that most of the girls I know tend to rush headlong into things. I guess that's why I was worried."

            voice "ch2.5_ha_014"
            ha "Hiraga-kun… do you date that many girls?"

            $ update_sympathy(-10, char_key="haruna")

            voice "ch2.5_s_109"
            s "N-no… I'm not dating anyone! Take Louise, for instance. She pretty much sees me as just her familiar."

            voice "ch2.5_ha_015"
            ha "But… you seem awfully close to quite a few girls…"

            voice "ch2.5_s_110"
            s "I-is that so…? Hahahaha."

            voice "ch2.5_ha_016"
            ha "Hm…"

    # ==== SCENE 1280 ====
    voice "ch2.5_s_111"
    s "Anyway, don't leave this room. If a stranger calls out, don't answer."

    voice "ch2.5_ha_017"
    ha "Okay, I understand.{#ch2.5_h1866}"

    voice "ch2.5_s_112"
    s "Well, I'd better go check the rest of the grounds."

    voice "ch2.5_ha_018"
    ha "You be careful too, Hiraga-kun."

    voice "ch2.5_s_113"
    s "Yeah."

    play sound sfx_0057

    $ ch2_4_visited.add("l_room")
    return
