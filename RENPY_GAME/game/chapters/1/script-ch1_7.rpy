# Осман вызывает в кабинет
label ch1_7:
    $ fade_fx("yard", new_music="t31")
    voice "ch1.7_o_001"
    o "So? What exactly happened here?"

    $ fade_fx("osman_cabinet", sprites=("o 1 angry"))
    voice "ch1.7_o_002"
    o "It may only be an annex, but an entire room has been reduced to rubble. This is no small matter."

    $ show_sprites(("l 1 sad", "s 1 sad"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_s_001"
    s "…"

    voice "ch1.7_l_001"
    l "…"

    $ show_sprites(("si 1 sad", "s 1 sad"))
    voice "ch1.7_si_001"
    si "…"

    $ show_sprites(("si 1 sad", "k 1 sad"))
    k "…"

    $ show_sprites(("t 1", "k 1 sad"))
    t "…"

    $ show_sprites(("t 1", "m 1 sad"))
    voice "ch1.7_m_001"
    m "…"

    $ show_sprites(("o 1 angry"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_o_003"
    o "I won't understand a thing if you just stay silent, you know."

    th "Easy for him to say…"
    th "I can't very well tell him the truth. That'd give Haruna away…"

    voice "ch1.7_o_004"
    o "Judging by the state of the room… Hmm, let me see… Perhaps you could tell us what happened, Miss Vallière?"

    $ show_sprites(("l 1 sad", "s 1 sad"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_l_002"
    l "Yes! Um, well…"

    th "Hmm. That's our headmaster for you."
    th "One look and he knew it was Louise's spell that wrecked Siesta's room. Now he's trying to get her to explain… or confess!"

    voice "ch1.7_l_003"
    l "I was conducting an experiment when my spell got out of hand and caused an explosion."

    $ show_sprites(("l 1 sad", "s 1 angry"))
    voice "ch1.7_s_002"
    s "Huh?{#e}"

    $ show_sprites(("l 1 angry", "s 1 angry"))
    voice "ch1.7_l_004"
    l "Saito?! Did I get something wrong?!"

    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch1.7_s_003"
    s "No, it's nothing."

    th "Well, of course. She can hardly say she got jealous over nothing and lost control of her magic."

    $ show_sprites(("o 1"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_o_005"
    o "Hmm… an experiment, huh? And you all participated in it too?"

    $ show_sprites(("m 1 sad"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_m_002"
    m "Y-yes."

    $ show_sprites(("k 1", "t 1"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_k_001"
    k "I-I was just watching."

    voice "ch1.7_t_001"
    t "…Same here."

    $ show_sprites(("si 1 sad"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_si_002"
    si "Well, I…"

    $ show_sprites(("o 1"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_o_006"
    o "Ah… You needn't explain how they came to use your room."

    th "I get the feeling the headmaster knows exactly what happened and is just playing dumb… Fine by me, though."

    voice "ch1.7_o_007"
    o "I must say, I'm most curious to know just what kind of experiment this was…"

    voice "ch1.7_o_008"
    o "Still, damaging the school building is one thing. Wrecking a commoner's own room is quite another. I can't approve of that."

    $ show_sprites(("l 1 sad"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_l_005"
    l "I-I'm sorry."

    $ show_sprites(("o 1"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_o_009"
    o "Very well. Experiments in magic are part of your studies, after all."

    voice "ch1.7_o_010"
    o "The Academy will pay for the repairs. Do be more careful in future."

    $ show_sprites(("l 1 happy", "si 1 sad"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_l_006"
    l "Y-yes! Thank you so much!"

    th "What a relief…"

    voice "ch1.7_si_003"
    si "Um… Headmaster, where am I to stay until the repairs are finished?"

    $ show_sprites(("o 1 sad"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_o_011"
    o "Hmm? Indeed… I hadn't thought that far ahead."

    th "In that case…"

    menu:
        "You can stay in my room.":
            $ show_sprites(("si 1 sad", "s 1"), anim_in="slide_right", anim_out="slide_right")
            voice "ch1.7_s_010"
            s "Then why don't you stay in my room?"

            $ show_sprites(("si 4 shy", "s 1"))
            voice "ch1.7_si_005"
            si "Huh?{#he?}"

            $ update_sympathy(10, char_key="siesta")
            $ tndl(-30)

            $ show_sprites(("si 4 shy", "l 3 angry"))
            voice "ch1.7_l_016"
            l "Wait a minute, Saito! What are you saying?!"


            $ show_sprites(("si 1 sad", "l 3 angry"))
            voice "ch1.7_si_009"
            si "B-but are you sure that's all right?"

            $ show_sprites(("si 1 sad", "s 1 happy"))
            voice "ch1.7_s_011"
            s "Of course! My master's the one who wrecked your room, isn't she?"

            $ show_sprites(("l 3 angry", "s 1 happy"))
            voice "ch1.7_l_017"
            l "That's beside the point! And it's my room, not yours!"

            voice "ch1.7_s_012"
            s "Well, you could say that."

            $ show_sprites(("l 1 angry", "s 1 happy"))
            voice "ch1.7_l_018"
            l "How can you say that with a straight face?! It's my room! You're my familiar!"

            voice "ch1.7_l_019"
            l "You don't get to invite people into my room without asking me!"

            $ show_sprites(("l 1 angry", "o 1"))
            voice "ch1.7_o_017"
            o "That's enough, Miss Vallière."

            voice "ch1.7_o_018"
            o "The poor girl has nowhere to go. You'll look after her until her room is repaired."

            $ show_sprites(("l 1 sad", "o 1"))
            voice "ch1.7_l_014-2"
            l "But…!"

            voice "ch1.7_o_016-2"
            o "Think of it as a little extra homework until the repairs are done."

            voice "ch1.7_l_015"
            l "…Understood."

        "What about Kirche's room?":
            $ show_sprites(("si 1 sad", "s 1"), anim_in="slide_right", anim_out="slide_right")
            voice "ch1.7_s_006"
            s "What about Kirche's room, then?"

            $ update_sympathy(-10, char_key="siesta")
            $ show_sprites(("si 1 sad", "k 1 angry"), anim_out="slide_right")
            voice "ch1.7_k_002"
            k "Huh, my room?"

            $ show_sprites(("si 1 sad", "k 4 sad"))
            voice "ch1.7_k_003"
            k "Hmm, I wouldn't mind, but don't you think that might be a bit much for her?"

            $ show_sprites(("si 4 shy", "k 4 sad"))
            voice "ch1.7_si_005-3"
            si "Eh? Eh? Eeh?!"

            $ show_sprites(("t 1", "k 4 sad"))
            voice "ch1.7_t_002"
            t "…Kirche."

            $ show_sprites(("t 1", "k 1"))
            voice "ch1.7_k_004"
            k "Huh? What's wrong, Tabitha?"

            $ show_sprites(("t 4", "k 1"))
            t "…"

            voice "ch1.7_k_005"
            k "Oh, right. Sorry. On second thought, my room won't do."

            $ show_sprites(("s 3 sad", "k 1"))
            voice "ch1.7_s_007"
            s "Eh, is that so?"

            voice "ch1.7_k_006"
            k "I suppose this girl would find Louise's room much more to her liking than mine, right?"

            $ show_sprites(("si 4 shy", "l 1 angry"), anim_in="slide_right", anim_out="slide_right")
            voice "ch1.7_si_005-4"
            si "Huh?{#he?}"

            voice "ch1.7_l_011"
            l "Kirche! What's gotten into you?!"

            $ show_sprites(("si 4 shy", "s 3 angry"))
            voice "ch1.7_s_008"
            s "Y-y-yeah, Kirche! You know I live in Louise's room too, right?!"

            voice "ch1.7_si_007"
            si "Oh, I don't mind one bit! In fact, I'd like that even better! But are you sure it's all right?"

            $ show_sprites(("k 4", "s 3 angry"))
            voice "ch1.7_k_007"
            k "Of course it is! Louise wrecked your room, didn't she? She ought to take responsibility."

            $ show_sprites(("k 4", "l 3 angry"))
            voice "ch1.7_l_012"
            l "That's a completely different matter!"

            $ show_sprites(("k 4 happy", "l 3 angry"))
            voice "ch1.7_k_008"
            k "Hee hee! You really are naive, Louise. You think I'd pass up a chance to annoy you?"

            $ show_sprites(("s 1", "l 3 angry"))
            voice "ch1.7_s_009"
            s "Well, that's a fair point."

            $ show_sprites(("s 1", "l 1 angry"))
            voice "ch1.7_l_013"
            l "That might be a fair point, but that's exactly why I refuse!"

            $ show_sprites(("o 1", "l 1 angry"))
            voice "ch1.7_o_017-2"
            o "That's enough, Miss Vallière."

            voice "ch1.7_o_018-2"
            o "The poor girl has nowhere to go. You'll look after her until her room is repaired."

            $ show_sprites(("o 1", "l 1 sad"))
            voice "ch1.7_l_014"
            l "But…!"

            voice "ch1.7_o_016-3"
            o "Think of it as a little extra homework until the repairs are done."

            $ show_sprites(("k 4 happy", "si 1"), anim_in="slide_right", anim_out="slide_right")
            voice "ch1.7_k_009"
            k "Well then, do your best!"

            voice "ch1.7_si_008"
            si "Yes! I will do my best!"

            $ show_sprites(("s 3 sad"), anim_in="slide_right", anim_out="slide_right")
            th "Her best at what…?"

        "Can't something be done, Headmaster?":
            $ show_sprites(("o 1 sad", "s 1 angry"))
            voice "ch1.7_s_004"
            s "Can't you do something, Headmaster?"

            voice "ch1.7_o_012"
            o "Hmm. Let's see…"

            $ show_sprites(("o 1", "s 1 angry"))
            voice "ch1.7_o_013"
            o "So you're leaving it up to me?"

            $ show_sprites(("o 1", "si 1"))
            voice "ch1.7_si_004"
            si "Oh, yes. Please do."

            voice "ch1.7_o_014"
            o "Miss Vallière, you'll have her stay in your room and look after her until the repairs are done."

            $ show_sprites(("o 1", "si 4 shy"))
            voice "ch1.7_si_005-2"
            si "Huh?{#he?}"

            $ show_sprites(("o 1", "l 1 angry"))
            voice "ch1.7_l_007"
            l "H-hold on, Old Osmond! That's going too far, I mean…!"

            voice "ch1.7_o_015"
            o "Hmm? Is there a problem with that?"

            $ show_sprites(("o 1", "l 1 sad"))
            voice "ch1.7_l_008"
            l "Uh, um…"

            voice "ch1.7_o_016"
            o "Think of it as a little extra homework until the repairs are done."

            voice "ch1.7_l_009"
            l "…Understood."

    $ show_sprites(("si 1 happy"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_si_006"
    si "Um, well… I hope I won't be too much trouble. Please take good care of me, Saito-san, Miss Vallière!"

    $ show_sprites(("l 1 sad", "s 1 happy"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.7_s_005"
    s "Uh, yeah… Likewise…"

    voice "ch1.7_l_010"
    l "…"

    th "I just hope nothing goes wrong…"

    jump ch1_8
    return