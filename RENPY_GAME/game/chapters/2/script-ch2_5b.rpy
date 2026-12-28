# Глава 2, часть 5b (сцены 1281–1296): второй проход по карте —
# ルイズの部屋 (Харуна), キルケの部屋 (Кирхе), タバサの部屋 (Табита), 廊下 (коридор).
# Источник: ps2_source/chapters/chapter_03_黒髪の来訪者.txt (scene 1281…1296)
# Точные аргументы: ps2_source/events_full/chapter_03_黒髪の来訪者.txt (SCENE 1281…1296)
# Вызываются из карты script-ch2_5.rpy (ch2_5_map) как цели sprite_choice.

label l_room_ch2_5:
    # ==== SCENE 1281 ====
    $ fade_fx("ha_sick_3", new_music="t10", type="cg")
    play sound sfx_0057

    voice "ch2.5_ha_019"
    ha "Ah…{#ch2.5_ha1868}"

    $ update_sympathy(20, char_key="haruna")

    $ dissolve_fx("ha_sick_2", type="cg")

    voice "ch2.5_ha_020"
    ha "You're back?"

    voice "ch2.5_s_114"
    s "Well, not exactly. Has Louise been back?"

    $ dissolve_fx("ha_sick_3", type="cg")

    voice "ch2.5_ha_021"
    ha "…Not yet."

    voice "ch2.5_s_115"
    s "I see…{#ch2.5_s9570}"

    th "Where on earth did she go?"

    voice "ch2.5_ha_022"
    ha "…{#dots}"

    voice "ch2.5_s_116"
    s "Hey, Haruna…{#ellip_004_a}"

    voice "ch2.5_ha_023"
    ha "…{#dots}"

    th "What's wrong? She's in a really foul mood."

    menu:
        "Did I say something wrong?{#ch2.5_m1281a}":
            # ==== SCENE 1282 ====
            voice "ch2.5_s_117"
            s "Did I say something wrong?"

            voice "ch2.5_ha_024"
            ha "…No, nothing like that."

            $ update_sympathy(-10, char_key="haruna")
            $ tndl(30)

            voice "ch2.5_s_118"
            s "Y-you sure? Well, that's a relief."

            th "Then why on earth is she in a bad mood?"

            voice "ch2.5_ha_025"
            ha "…{#dots}"

            th "Did I really say something wrong?"

        "Are you scared of being alone?{#ch2.5_m1281b}":
            # ==== SCENE 1283 ====
            voice "ch2.5_s_119"
            s "Are you scared of being alone?"

            voice "ch2.5_ha_026"
            ha "S-scared? Well… maybe a little."

            voice "ch2.5_s_120"
            s "Yeah… I guess that's only natural."

            voice "ch2.5_s_121"
            s "Those guys who are after you could still be lurking around here."

            voice "ch2.5_s_122"
            s "I was so worried about Louise, I forgot all about that. Sorry."

            voice "ch2.5_ha_027"
            ha "…I-it's okay. I guess it's only natural for you to worry about Louise-san, Hiraga-kun."

            voice "ch2.5_s_123"
            s "I hope you understand…"

            voice "ch2.5_ha_028"
            ha "…{#dots}"

            th "Hmm… Did I say something weird?"

        "Does something hurt?{#ch2.5_m1281c}":
            # ==== SCENE 1284 ====
            voice "ch2.5_s_124"
            s "Does something hurt?"

            voice "ch2.5_ha_029"
            ha "It's not… that."

            voice "ch2.5_s_125"
            s "You sure? Don't push yourself, okay? If you're feeling bad, tell me."

            voice "ch2.5_s_126"
            s "I'm not very good at picking up on things like that."

            voice "ch2.5_ha_030"
            ha "…That's true."

            voice "ch2.5_s_127"
            s "Huh? What?{#ch2.5_s9582}"

            voice "ch2.5_ha_031"
            ha "N-nothing. But thanks for worrying about me. I'm fine for now."

            th "So she's feeling fine. Then why's she in such a bad mood all of a sudden?"

    # ==== SCENE 1285 ====
    voice "ch2.5_d_008"
    d "So what now, partner? Wanna go look somewhere else?"

    voice "ch2.5_s_128"
    s "…Nah. At this point, let's wait here for Louise and the others to come back."

    voice "ch2.5_d_009"
    d "Got it."

    voice "ch2.5_ha_032"
    ha "…{#dots}"

    th "I sure hope Haruna cheers up before Louise gets back…"

    $ ch2_5_visited.add("l_room")
    return

label kirche_room_ch2_5:
    # ==== SCENE 1286 ====
    $ fade_fx("hallway_night", new_music="t7", sprites=("s 1",))
    play sound sfx_0082

    voice "ch2.5_s_129"
    s "Hey, Kirche, you there?"

    voice "ch2.5_k_018"
    k "Oh, Darling? One moment."

    voice "ch2.5_k_019"
    k "Come on in. I've unlocked the door."

    voice "ch2.5_s_130"
    s "Don't mind me!"

    play sound sfx_0057

    $ fade_fx("room_night", sprites=("k 3",))

    play sound sfx_0056

    voice "ch2.5_k_020"
    k "What's wrong, Darling?"

    $ update_sympathy(20, char_key="kirche")

    $ show_sprites(("k 3", "s 1"))

    voice "ch2.5_s_131"
    s "Say, Kirche. Has Louise come by here?"

    $ show_sprites(("k 3 sad", "s 1"))

    voice "ch2.5_k_021"
    k "Louise? No, she hasn't been in here."

    $ show_sprites(("k 3 sad", "s 3 sad"))

    voice "ch2.5_s_132"
    s "I see… Where on earth did she go?"

    $ show_sprites(("k 3 happy", "s 3 sad"))

    voice "ch2.5_k_022"
    k "…Hey, Darling."

    voice "ch2.5_s_133"
    s "Hm?{#ch2.5_s9588}"

    voice "ch2.5_k_023"
    k "What on earth did you do to Louise this time?"

    voice "ch2.5_s_134"
    s "Huh? Umm…"

    menu:
        "I think I upset her over Haruna.{#ch2.5_m1286a}":
            # ==== SCENE 1287 ====
            voice "ch2.5_s_135"
            s "I think I upset her over Haruna."

            voice "ch2.5_s_136"
            s "But why does it bother her so much that I'm taking care of Haruna…? Is it because I'm her familiar after all?"

            $ show_sprites(("k 3 sad", "s 3 sad"))

            voice "ch2.5_k_024"
            k "Oh… You really don't get it, do you?"

            $ show_sprites(("k 3 sad", "s 1 sad"))

            voice "ch2.5_s_137"
            s "I don't get it?"

            $ show_sprites(("k 3", "s 1 sad"))

            voice "ch2.5_k_025"
            k "It wouldn't be my place to tell you. Why don't you ask Louise herself what's bothering her?"

            $ show_sprites(("k 3", "s 3 angry"))

            voice "ch2.5_s_138"
            s "N-no way! She'd punish me for that!"

            $ show_sprites(("k 3 sad", "s 3 angry"))

            voice "ch2.5_k_026"
            k "Oh dear… Well, I suppose Louise brought this on herself, too."

        "Louise is throwing another tantrum.{#ch2.5_m1286b}":
            # ==== SCENE 1288 ====
            $ show_sprites(("k 3 happy", "s 3 angry"))

            voice "ch2.5_s_139"
            s "Louise is throwing another tantrum."

            $ show_sprites(("k 3", "s 3 angry"))

            voice "ch2.5_k_027"
            k "I see… So that's what you think, Darling."
            $ tndl(-30)

            voice "ch2.5_s_140"
            s "But Louise blows up out of nowhere all the time, right?"

            $ show_sprites(("k 3 sad", "s 3 angry"))

            voice "ch2.5_k_028"
            k "I suppose it looks that way to you, Darling… Honestly, you're as bad as each other."

            $ show_sprites(("k 3", "s 3 angry"))

            voice "ch2.5_k_029"
            k "There's no point in me saying anything, so I'll keep quiet. But do spare a thought for Louise."

        "I don't really know either.{#ch2.5_m1286c}":
            # ==== SCENE 1289 ====
            $ show_sprites(("k 3 happy", "s 3 sad"))
            voice "ch2.5_s_141"
            s "I don't really know either."

            $ show_sprites(("k 3 sad", "s 3 sad"))

            voice "ch2.5_k_030"
            k "Really?{#ch2.5_k2950}"

            $ update_sympathy(-10, char_key="kirche")

            voice "ch2.5_s_142"
            s "I really don't! Louise just blew up and stormed off… I didn't even get a chance to ask her why."

            voice "ch2.5_s_143"
            s "Come to think of it, she did seem a bit out of sorts this morning. Maybe she wasn't feeling well?"
            $ tndl(30)

            $ show_sprites(("k 3", "s 3 sad"))

            voice "ch2.5_k_031"
            k "Hmm… So you do care about Louise in your own way, Darling. Though I think you're a little off the mark."

            $ show_sprites(("k 3", "s 3"))

            voice "ch2.5_s_144"
            s "Huh? I'm off the mark?"

            voice "ch2.5_k_032"
            k "Hmm… Part of me would rather you never figured it out. I don't quite know how to feel about it…"

    # ==== SCENE 1290 ====
    $ show_sprites(("k 3 sad", "s 3"))

    voice "ch2.5_s_145"
    s "Say… Kirche, you know why Louise got angry, don't you?"

    voice "ch2.5_k_033"
    k "Mm, more or less."

    $ show_sprites(("k 3 sad", "s 1"))

    voice "ch2.5_s_146"
    s "C-could you tell me?"

    voice "ch2.5_k_034"
    k "Nope. Figure it out yourself."

    voice "ch2.5_s_147"
    s "Yeah…{#ch2.5_s9602}"

    voice "ch2.5_k_035"
    k "Well, Louise is bound to come back to her room sooner or later. Why don't you go back and wait for her there?"

    voice "ch2.5_k_036"
    k "Also, don't you think you two should talk a bit more?"

    voice "ch2.5_s_148"
    s "Yeah… I'll try that. Thanks, Kirche."

    $ show_sprites(("k 3 happy", "s 1"))

    voice "ch2.5_k_037"
    k "You're welcome.{#ch2.5_k2957}"

    play sound sfx_0057

    $ fade_fx("hallway_night", sprites=("s 1 sad",))

    play sound sfx_0056

    voice "ch2.5_s_149"
    s "Alright, maybe I'll head back to my room for a bit."

    $ ch2_5_visited.add("kirche_room")
    return

label tabitha_room_ch2_5:
    # ==== SCENE 1291 ====
    $ fade_fx("hallway_night", new_music="t8", sprites=("s 1",))
    play sound sfx_0082

    voice "ch2.5_s_150"
    s "Hey, Tabitha, you there?"

    voice "ch2.5_s_151"
    s "…{#dots}"

    voice "ch2.5_s_152"
    s "Maybe she's out."

    voice "ch2.5_t_013"
    t "…Unlocked."

    voice "ch2.5_s_153"
    s "Sorry, I'm coming in."

    play sound sfx_0057

    $ fade_fx("room_empty_night", sprites=("t 3",))

    play sound sfx_0056

    t "…{#dots}"

    $ update_sympathy(30, char_key="tabitha")

    $ show_sprites(("t 3", "s 3"))

    voice "ch2.5_s_154"
    s "Good, you're here. Say, has Louise come this way?"

    voice "ch2.5_t_014"
    t "…No.{#ch2.5_t15430}"

    $ show_sprites(("t 3", "s 3 sad"))

    voice "ch2.5_s_155"
    s "I… see.{#ch2.5_s9610}"

    th "Ugh, her face is as blank as ever. I can't tell if she's telling the truth or not…"

    voice "ch2.5_t_015"
    t "…What?{#ch2.5_t15431}"

    $ show_sprites(("t 3", "s 1 sad"))

    voice "ch2.5_s_156"
    s "Ah, no…{#ch2.5_s9611}"

    menu:
        "What were you doing?{#ch2.5_m1291a}":
            # ==== SCENE 1292 ====
            $ show_sprites(("t 3", "s 1"))

            voice "ch2.5_s_157"
            s "What were you doing?"

            voice "ch2.5_t_016"
            t "…Watching the stars."

            voice "ch2.5_s_158"
            s "Stars?"

            voice "ch2.5_t_017"
            t "…Yes.{#ch2.5_t15433}"

            voice "ch2.5_t_018"
            t "…That star is the Hunter of the North. Remember it, and you won't lose your way."

            $ show_sprites(("t 3", "s 3 sad"))

            voice "ch2.5_s_159"
            s "Um, where should I be looking?"

            voice "ch2.5_t_019"
            t "…That one.{#ch2.5_t15435}"

            th "The night sky here looks nothing like the one in Japan. Well, obviously."

            t "…{#dots}"

            voice "ch2.5_s_160"
            s "…Oh, right!"

            $ show_sprites(("t 3", "s 1"))

            voice "ch2.5_s_161"
            s "The stars are pretty, but I've got to go look for Louise."

            voice "ch2.5_s_162"
            s "Thanks for pointing out that star."

            $ show_sprites(("s 1", "t 3 happy"))

            t "…{#dots}"

            $ update_sympathy(15, char_key="tabitha")
            $ tndl(-30)

        "Why did you unlock the door?{#ch2.5_m1291b}":
            # ==== SCENE 1293 ====
            $ show_sprites(("t 3", "s 1"))

            voice "ch2.5_s_163"
            s "Why did you unlock the door?"

            voice "ch2.5_t_020"
            t "…Because you were looking for Louise."

            $ show_sprites(("t 3", "s 3"))

            voice "ch2.5_s_164"
            s "Huh? Well, yeah, I was looking for her. But is that the only reason?"

            voice "ch2.5_t_021"
            t "…Right. But that's what matters."

            $ show_sprites(("t 3", "s 3 sad"))

            voice "ch2.5_s_165"
            s "Huh? Sorry, I seriously don't get it."

            $ show_sprites(("t 3 sad", "s 3 sad"))

            voice "ch2.5_t_022"
            t "…If you don't get it, fine."

            $ show_sprites(("t 3 sad", "s 3 happy"))

            voice "ch2.5_s_166"
            s "Uh, yeah, I get it. I mean, I don't really get it, but I get it."

            $ show_sprites(("t 3 sad", "s 1"))

            voice "ch2.5_s_167"
            s "Well, I should get going."

        "Do you really not know where Louise is?{#ch2.5_m1291c}":
            # ==== SCENE 1294 ====
            $ show_sprites(("t 3", "s 1"))

            voice "ch2.5_s_168"
            s "Do you really not know where Louise is?"

            voice "ch2.5_t_023"
            t "…I don't.{#ch2.5_t15439}"

            $ update_sympathy(-15, char_key="tabitha")
            $ tndl(30)

            $ show_sprites(("t 3", "s 3"))

            voice "ch2.5_s_169"
            s "I see. Sorry for barging in on you."

            t "…{#dots}"

            $ show_sprites(("t 3", "s 1"))

            voice "ch2.5_s_170"
            s "Um, looks like I'm in the way, so I'll get going."

    # ==== SCENE 1295 ====
    $ show_sprites(("t 3", "s 1"))

    voice "ch2.5_t_024"
    t "…Be more considerate."

    $ show_sprites(("t 3", "s 3 sad"))

    voice "ch2.5_s_171"
    s "Huh? Don't you mean 'be careful'?"

    voice "ch2.5_t_025"
    t "…See you.{#ch2.5_t15441}"

    play sound sfx_0057

    $ fade_fx("hallway_night", sprites=("s 3 sad",))

    play sound sfx_0056

    voice "ch2.5_s_172"
    s "Hmm? What was that about?"

    voice "ch2.5_s_173"
    s "No time to worry about that. I'll head back to Louise's room for now."

    $ ch2_5_visited.add("tabitha_room")
    return

label corridor_ch2_5:
    # ==== SCENE 1296 ====
    $ fade_fx("hallway_down_night", new_music="t31", sprites=("d 1", "s 3 sad"))

    voice "ch2.5_s_174"
    s "Man, there's not a soul around."

    voice "ch2.5_d_010"
    d "After what happened earlier today, not many folks are gonna leave their rooms just to wander around."

    voice "ch2.5_d_011"
    d "How about we head back to the room, partner? We might've missed each other. Those two could be back already."

    $ show_sprites(("d 1", "s 1"))

    voice "ch2.5_s_175"
    s "Yeah, let's head back. Louise and Siesta can't keep wandering around forever… I hope."

    $ ch2_5_visited.add("corridor")
    return
