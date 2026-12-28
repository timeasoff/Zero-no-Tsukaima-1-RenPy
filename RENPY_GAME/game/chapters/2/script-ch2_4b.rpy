# Глава 2, часть 5 (сцены 1256–1265): выбор локации — 廊下 (Луиза) и 厨房 (Сиеста).
# Источник: ps2_source/chapters/chapter_03_黒髪の来訪者.txt (scene 01256…01265)
# Точные аргументы: ps2_source/events_full/chapter_03_黒髪の来訪者.txt (SCENE 01256…01265)
# Вызываются из карты script-ch2_4.rpy (ch2_4_map) как цели sprite_choice.

label hallway_ch2_4:
    # ==== SCENE 1256 ====
    $ fade_fx("hallway_evening", new_music="t5", sprites=("d 1", "s 2"))

    voice "ch2.5_s_001"
    s "The whole Academy seems on edge after all that commotion."

    voice "ch2.5_d_001"
    d "Can you blame 'em? With a racket like that, even the folks who didn't see it must've heard it."

    $ show_sprites(("l 1 angry", "s 2"), anim_out="slide_right")
    voice "ch2.5_l_001"
    l "Saito!"

    $ update_sympathy(20, char_key="louise")

    voice "ch2.5_s_002"
    s "Yeah?"

    voice "ch2.5_l_002"
    l "So this is where you've been! I was wondering where you'd wandered off to."

    voice "ch2.5_l_003"
    l "Honestly, what were you thinking, leaving your master to go wandering off on your own?"

    $ show_sprites(("l 1 angry", "s 4"))
    voice "ch2.5_s_003"
    s "Well, that bomber could be back any minute."

    voice "ch2.5_s_004"
    s "I figured someone ought to make the rounds, just in case."

    $ show_sprites(("l 3 sad", "s 4"))
    voice "ch2.5_l_004"
    l "I know, but… you could at least have talked to me first. Of course I worry when you disappear like that!"
 
    $ show_sprites(("l 3 sad", "s 4 sad"))
    voice "ch2.5_s_005"
    s "Uh, that was thoughtless of me. Sorry."

    $ show_sprites(("l 3", "s 4 sad"))
    voice "ch2.5_l_005"
    l "If I had my way, I'd just blast those creeps with a spell and round them up."

    $ show_sprites(("l 3", "d 1 sad", "s 4 sad"))
    voice "ch2.5_d_002"
    d "Whoa, hold on. Hit them with one of your spells and they might not live to tell the tale."

    $ show_sprites(("l 3", "s 2"))
    voice "ch2.5_s_006"
    s "Besides, aren't you supposed to keep your magic a secret? You can't just go around casting spells whenever you like."

    $ show_sprites(("l 1", "s 2"))
    voice "ch2.5_l_006"
    l "You don't have to tell me, Saito. I know I can't tell anyone about the Void."

    $ show_sprites(("l 1 sad", "s 2"))
    voice "ch2.5_l_007"
    l "But everyone thinks I'm hopeless at magic. To them, I'm still Louise the Zero."

    $ show_sprites(("l 1 sad", "s 2 sad"))
    voice "ch2.5_s_007"
    s "Louise…{#dupmerge_0006}"

    menu:
        "But I know.{#ch2.5_m1256a}":
            # ==== SCENE 1257 ====
            $ show_sprites(("l 1 sad", "s 2"))
            voice "ch2.5_s_008"
            s "Well, I know the truth."

            $ show_sprites(("l 3 shy", "s 2"))
            voice "ch2.5_l_008"
            l "Wh-where did that come from?"

            $ update_sympathy(10, char_key="louise")
            $ tndl(30)

            voice "ch2.5_s_009"
            s "Even if no one else in the whole world knows, I do, don't I? So don't look so down."

            $ show_sprites(("l 1 shy", "s 2"))
            voice "ch2.5_l_009"
            l "Sa… Saito?"

            $ show_sprites(("l 1 shy", "s 4"))
            voice "ch2.5_s_010"
            s "Hey, don't look like you're about to cry. That's not like you, Louise."

            $ show_sprites(("l 1 angry", "s 4"))
            voice "ch2.5_l_010"
            l "Wh-who says I'm about to cry?! I'm not!"
            $ show_sprites(("l 1", "s 4"))

        "Don't worry about that.{#ch2.5_m1256b}":
            # ==== SCENE 1258 ====
            $ show_sprites(("l 1 sad", "s 2 sad"))
            voice "ch2.5_s_011"
            s "Don't worry about that."

            $ show_sprites(("l 3 angry", "s 2 sad"))
            voice "ch2.5_l_011"
            l "…Easy for you to say."

            $ update_sympathy(-10, char_key="louise")
            $ tndl(-30)

            $ show_sprites(("l 3 angry", "s 4 sad"))
            voice "ch2.5_s_012"
            s "Hey, I'm taking this seriously. Sure, I don't know much about saving face and all that noble stuff…"

            $ show_sprites(("l 3 angry", "s 4"))
            voice "ch2.5_s_013"
            s "But you know you're no Louise the Zero. Whatever anyone else says, they can't change that, can they?"

            $ show_sprites(("l 1", "s 4"))
            voice "ch2.5_l_012"
            l "Yeah… You're right about that."

        "One day you'll be able to tell everyone.{#ch2.5_m1256c}":
            # ==== SCENE 1259 ====
            $ show_sprites(("l 1 sad", "s 2"))
            voice "ch2.5_s_014"
            s "One day you'll be able to tell everyone."

            $ show_sprites(("l 1", "s 2"))
            voice "ch2.5_l_013"
            l "Eh…?"

            voice "ch2.5_s_015"
            s "Right now you're the only Void wielder in the whole country…"

            voice "ch2.5_s_016"
            s "And if word got out, someone might use you for their own ends. That's why you have to keep it a secret, right?"

            $ show_sprites(("l 1 sad", "s 2"))
            voice "ch2.5_l_014"
            l "Y-yes. Her Highness said that, but…"

            voice "ch2.5_s_017"
            s "So once there's no one left who'd try to use you, you can tell the whole world who you are, right?"

            voice "ch2.5_l_015"
            l "Y-yes. In theory that's how it works."

            $ show_sprites(("l 1 sad", "s 4"))
            voice "ch2.5_s_018"
            s "Then why not work on your magic and get stronger? If you can help the princess that way, you're all set."

            $ show_sprites(("l 1", "s 4"))
            voice "ch2.5_l_016"
            l "…You make everything sound so simple."

            $ show_sprites(("l 1", "s 4 sad"))
            voice "ch2.5_s_019"
            s "What's that mean, exactly?"

            voice "ch2.5_l_017"
            l "I mean, if it were that easy, we'd have nothing to worry about."


    # ==== SCENE 1260 ====
    $ show_sprites(("l 1", "s 4"))
    voice "ch2.5_l_018"
    l "I feel like you've somehow talked your way out of this, but from now on, make sure you tell me these things."

    voice "ch2.5_s_020"
    s "Yeah, got it."

    voice "ch2.5_l_019"
    l "Well, I'm going back to my room. You keep a good lookout."

    voice "ch2.5_s_021"
    s "Will do. I'll make sure I don't miss a thing."

    $ ch2_4_visited.add("hallway")
    return

label kitchen_ch2_4:
    # ==== SCENE 1261 ====
    $ fade_fx("kitchen_evening", new_music="t6", sprites=("s 2",))

    $ ps2_ambience(audio.sfx_0044)
    voice "ch2.5_s_022"
    s "Everything seems quiet here…"

    $ show_sprites(("si 1", "s 2"))
    voice "ch2.5_si_001"
    si "Ah, Saito-san!"

    $ update_sympathy(20, char_key="siesta")

    voice "ch2.5_s_023"
    s "Ah, hey, Siesta."

    voice "ch2.5_si_002"
    si "Thank goodness, Saito-san, you're safe."

    $ show_sprites(("si 1", "s 4 sad"))
    voice "ch2.5_s_024"
    s "Huh? Safe?"

    $ show_sprites(("si 1 sad", "s 4 sad"))
    voice "ch2.5_si_003"
    si "You heard that awful bang outside a little while ago, didn't you?"

    voice "ch2.5_si_004"
    si "Then the teachers told all the commoners to stay indoors…"

    voice "ch2.5_si_005"
    si "So I had no idea what happened outside."

    $ show_sprites(("si 4 sad", "s 4 sad"))
    voice "ch2.5_si_006"
    si "I kept thinking, what if something happened to you, Saito-san? I was so worried…"

    $ show_sprites(("si 4 sad", "s 4 happy"))
    voice "ch2.5_s_025"
    s "As you can see, I'm fine. I'm just making the rounds to make sure it's safe."

    $ show_sprites(("si 1 shy", "s 4 happy"))
    voice "ch2.5_si_007"
    si "Oh, I see. We really can count on you, Saito-san."

    voice "ch2.5_s_026"
    s "I-is that so? Ahaha…"

    $ show_sprites(("si 1", "s 4 happy"))
    voice "ch2.5_si_008"
    si "But what on earth happened?"

    voice "ch2.5_s_027"
    s "Ah, that's…"

    menu:
        "Someone broke in.{#ch2.5_m1261a}":
            # ==== SCENE 1262 ====
            $ ps2_ambience(audio.sfx_0044)
            $ show_sprites(("si 1", "s 2 angry"))
            voice "ch2.5_s_028"
            s "Someone suspicious got into the Academy."

            $ show_sprites(("si 1 sad", "s 2 angry"))
            voice "ch2.5_si_009"
            si "A suspicious person?"

            $ show_sprites(("si 1 sad", "s 2"))
            voice "ch2.5_s_029"
            s "Yeah. The guy who tried to take Haruna away yesterday, and that bomber who's working with him."

            $ show_sprites(("si 4 angry", "s 2"))
            voice "ch2.5_si_010"
            si "They got onto the Academy grounds?!"

            voice "ch2.5_s_030"
            s "Yeah. Louise and the rest of us fought them off, but they got away."

            voice "ch2.5_s_031"
            s "That's why I'm out here checking they haven't come back."

            $ show_sprites(("si 1 shy", "s 2"))
            voice "ch2.5_si_011"
            si "Oh, I see. I knew we could count on you, Saito-san."

            voice "ch2.5_s_032"
            s "Aw, it's no big deal. It's about all I can do."

            $ show_sprites(("si 4 shy", "s 2"))
            voice "ch2.5_si_012"
            si "But it is a big deal! And you don't even boast about it… You're so modest, Saito-san."

            $ show_sprites(("si 4 shy", "s 4 happy"))
            voice "ch2.5_s_033"
            s "Ah, no, hahaha…"

            th "All this praise is making me blush."

        "Louise is at it again.{#ch2.5_m1261b}":
            # ==== SCENE 1263 ====
            $ ps2_ambience(audio.sfx_0044)
            $ show_sprites(("si 1", "s 4 happy"))
            voice "ch2.5_s_034"
            s "Louise is at it again."

            voice "ch2.5_si_013"
            si "Oh my, Miss Vallière?"
            $ tndl(-30)

            voice "ch2.5_s_035"
            s "Yeah, her magic got out of hand again. You should see the crater she left in the courtyard!"

            $ show_sprites(("si 4 happy", "s 4 happy"))
            voice "ch2.5_si_014"
            si "Oh my."

            voice "ch2.5_s_036"
            s "They're out there fixing up the courtyard now."

            voice "ch2.5_s_037"
            s "I guess they don't want anyone going outside and falling in."

            $ show_sprites(("si 1 happy", "s 4 happy"))
            voice "ch2.5_si_015"
            si "You just made that up, didn't you?"

            $ show_sprites(("si 1 happy", "s 4 sad"))
            voice "ch2.5_s_038"
            s "Wh-what? Why would you think that?"

            $ show_sprites(("si 1", "s 4 sad"))
            voice "ch2.5_si_016"
            si "Because if that earlier explosion was Miss Vallière's doing, there'd be no need for you to patrol, Saito-san."

            voice "ch2.5_si_017"
            si "You told that lie on purpose to keep me from worrying, didn't you, Saito-san?"

            $ show_sprites(("si 1", "s 4"))
            voice "ch2.5_s_039"
            s "Hmm, you've seen right through me. Sorry, Siesta. You're right, that was all a lie."

            $ show_sprites(("si 4 happy", "s 4"))
            voice "ch2.5_si_018"
            si "Hee hee… You're very kind, Saito-san."

            $ update_sympathy(10, char_key="siesta")

            voice "ch2.5_s_040"
            s "Oh, come on. It was nothing."

        "I don't know either.{#ch2.5_m1261c}":
            # ==== SCENE 1264 ====
            $ ps2_ambience(audio.sfx_0044)
            $ show_sprites(("si 1", "s 2 sad"))
            voice "ch2.5_s_041"
            s "I don't know either."

            $ show_sprites(("si 1 sad", "s 2 sad"))
            voice "ch2.5_si_019"
            si "Is that so?{#ch2.5_si019}"

            $ update_sympathy(-10, char_key="siesta")
            $ tndl(30)

            voice "ch2.5_s_042"
            s "I know there was a huge blast outside, but I didn't actually see what happened…"

            voice "ch2.5_si_020"
            si "I see… I wonder what happened."

            voice "ch2.5_s_043"
            s "Beats me. But what if it wasn't an accident? If someone snuck in, we could be in trouble."

            voice "ch2.5_s_044"
            s "That's why I'm making the rounds."

            voice "ch2.5_si_021"
            si "Really? It must be hard for you too, Saito-san."

            $ show_sprites(("si 1 sad", "s 4 sad"))
            voice "ch2.5_s_045"
            s "Nah, it's about all I can do."

            $ show_sprites(("si 1", "s 4 sad"))
            voice "ch2.5_si_022"
            si "That's all right. I think we're all here to do what we can."

            $ show_sprites(("si 1", "s 4"))
            voice "ch2.5_s_046"
            s "Yeah, you're right. Trust you to put it so well, Siesta."

            $ show_sprites(("si 4 shy", "s 4"))
            voice "ch2.5_si_023"
            si "Oh, don't flatter me. I didn't say anything special."

    # ==== SCENE 1265 ====
    $ ps2_ambience(audio.sfx_0044)
    $ show_sprites(("si 4 shy", "s 2"))
    voice "ch2.5_s_047"
    s "If you spot a stranger or see anyone acting suspiciously, could you let me or one of the teachers know?"

    $ show_sprites(("si 1", "s 2"))
    voice "ch2.5_si_024"
    si "Of course. Take care of yourself too, Saito-san."

    voice "ch2.5_s_048"
    s "Thank you."

    stop se1
    $ ch2_4_visited.add("kitchen")
    return
