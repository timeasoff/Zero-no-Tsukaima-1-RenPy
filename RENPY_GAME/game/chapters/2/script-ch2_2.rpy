# Глава 2, часть 2 (сцены 76–89): урок Кольбера, визит к Харуне, возвращение в класс
# Источник: ps2_source/chapters/chapter_03_黒髪の来訪者.txt (scene 0076…0089)
# события: ps2_source/events_full/chapter_03_黒髪の来訪者.txt (## SCENE 0076…0089)

label ch2_2:
    # ==== SCENE 76 ====
    $ fade_fx("classroom", sprites=("c 1",))

    voice "ch2.2_c_001"
    c "Now then, let's begin today's lesson. Hmm, now where was it we left off last time?"

    # ==== SCENE 77 ====
    voice "ch2.2_c_002"
    c "Ah, yes. We were reviewing the basics of the four elements…"
    voice "ch2.2_c_003"
    c "Today we'll look at each element in a little more detail."
    voice "ch2.2_c_004"
    c "No doubt you've learned a fair bit about your own element through practice, but it's important to understand all four."

    $ show_sprites("s 1")
    voice "ch2.2_s_001"
    s "As expected, everyone's taking the lesson seriously. I don't see anyone fooling around."

    th "I'm bored out of my mind, though. It's not like listening to a lecture will teach me to cast spells."
    th "Come to think of it, how is Haruna doing?"
    th "I left Siesta to look after her, but she can't keep an eye on her while she's working…"
    th "Hmm…{#ellip_006_a}"

    # ==== CHOISE (scene 77) ====
    menu:
        "Go back to the room":
            # ==== SCENE 78 ====
            th "Right, that settles it. No time like the present…"

            $ show_sprites(("l 1", "s 1"))
            voice "ch2.2_l_001"
            l "Hm? What's the matter?"

            $ show_sprites(("l 1", "s 3 happy"))
            voice "ch2.2_s_002"
            s "Uh, listen, sorry, but I'm gonna skip out on class for a bit."

            $ show_sprites(("l 1 angry", "s 3 happy"))
            voice "ch2.2_l_002"
            l "Excuse me? You think a familiar can just walk out in the middle of his master's lesson?"

            $ update_sympathy(-10, char_key="louise")
            $ tndl(-30)

            voice "ch2.2_s_003"
            s "Why not? Look around. Some familiars don't even come to class."

            $ show_sprites(("l 3 angry", "s 3 happy"))
            voice "ch2.2_l_003"
            l "Only the ones who can't fit through the door! You're human, so sit there and keep quiet."

            $ show_sprites(("l 3 angry", "s 1"))
            voice "ch2.2_s_004"
            s "Okaaay."

            $ show_sprites("s 3 sad")
            th "Easy for me to say… I'm still worried about Haruna. Maybe I'll go check on her after all…"

            jump hallway_ch2_2

        "Stay in class":
            # ==== SCENE 79 ====
            th "I've decided to leave it to Siesta, so I'll just quietly listen to class."

            $ update_sympathy(10, char_key="louise")
            $ tndl(30)

            voice "ch2.2_s_005"
            s "…{#dots}"

            $ show_sprites("c 1")
            voice "ch2.2_c_005"
            c "You see, we often let the name of an element dictate how we think of it. As a result, we overlook many of its possible uses…"

            $ show_sprites("s 1 sad")
            th "Nope, I still don't get a word of it. Hard to care about magic when you can't use it."

            $ show_sprites("s 3 sad")
            th "I'm still worried. Maybe I'll go check on Haruna…"

            jump hallway_ch2_2

        "What should I do…?":
            # ==== SCENE 80 ====
            th "I'm worried about Haruna, but I decided to leave it to Siesta, and skipping class would be wrong…"

            $ show_sprites("s 3 sad")
            voice "ch2.2_s_006"
            s "Hmm, hmm…"

            $ show_sprites(("l 1 sad", "s 3 sad"))
            voice "ch2.2_l_004"
            l "Hey, what's wrong? You've been groaning this whole time…"

            voice "ch2.2_s_007"
            s "Uh, listen, sorry, but I'm gonna skip out on class for a bit."

            $ show_sprites(("l 1 angry", "s 3 sad"))
            voice "ch2.2_l_005"
            l "Excuse me? You think a familiar can just walk out in the middle of his master's lesson?"

            voice "ch2.2_s_008"
            s "Why not? Look around. Some familiars don't even come to class."

            $ show_sprites(("l 3 angry", "s 3 sad"))
            voice "ch2.2_l_006"
            l "Only the ones who can't fit through the door! You're human, so sit there and keep quiet."

            $ show_sprites(("l 3 angry", "s 1"))
            voice "ch2.2_s_009"
            s "Okaaay."

            $ show_sprites("s 3 sad")
            th "Easy for me to say… I'm still worried about Haruna. Maybe I'll go check on her after all…"

            jump hallway_ch2_2


label hallway_ch2_2:
    # ==== SCENE 81 ====
    $ show_sprites("s 3 happy", side="right")
    voice "ch2.2_s_010"
    s "Anyway, I'm off. Cover for me, will you?"

    $ show_sprites(None)

    ## как будто тут логичнее оставить сцену, а не делать hallway_down. РЕШЕНИЕ ПОЛЬЗОВАТЕЛЯ
    ##$ fade_fx("hallway_down")

    voice "ch2.2_l_007"
    l "What do you mean, 'cover for me'?! Hey, come back!"
    voice "ch2.2_c_006"
    c "Hmm? Is something the matter, Miss Vallière?"
    voice "ch2.2_l_008"
    l "Oh, no, nothing at all! M-my idiot familiar said he needed the bathroom. Oh ho ho ho!"

    ## а тут черный экран

    $ fade_fx("black", stop_music=True)

    th "I've got a feeling I'm in for quite a scolding when I get back…"

    jump l_room_ch2_2


label l_room_ch2_2:
    # ==== SCENE 82 ====
    $ fade_fx("hallway", new_music="t10", sprites=("s 1",))

    play sound sfx_0082
    $ ps2_wait_se0()
    voice "ch2.2_s_011"
    s "Haruna? It's me, Saito…"
    voice "ch2.2_ha_001"
    ha "Oh, Hiraga-kun?! J-just a second! I'll unlock the door."

    # дверь: Харуна открывает — open_door (slide + звук + смена фона), затем показ Харуны
    call open_door("right", "bg louise_room") from _call_open_door_6
    $ show_sprites("ha 3 shy")

    voice "ch2.2_ha_002"
    ha "W-what is it? Weren't you in class?"

    $ show_sprites(("ha 3 shy", "s 3 sad"))
    voice "ch2.2_s_012"
    s "I came to see how you were… Are you okay? You're still flushed."
    voice "ch2.2_ha_003"
    ha "Oh… um, yeah. Sorry. I guess I'm still not feeling too well."
    voice "ch2.2_s_013"
    s "Then you should be in bed! Oh, wait, I'm the one who woke you up. Sorry."
    voice "ch2.2_ha_004"
    ha "Oh, no, you didn't!"
    voice "ch2.2_s_014"
    s "Come on, back to bed. You need your rest."
    voice "ch2.2_ha_005"
    ha "O-okay."

    $ show_sprites(None)
    $ dissolve_fx("ha_sick_5", stop_music=True, new_music="t16", type="cg")

    voice "ch2.2_s_015"
    s "Uh, let's see… the water's in the basin. A towel, a towel…"
    ha "…{#dots}"
    voice "ch2.2_s_016"
    s "Here, let's put this cool towel on your forehead. Does that help?"

    $ dissolve_fx("ha_sick_2", type="cg")
    voice "ch2.2_ha_006"
    ha "Yeah… thank you, Hiraga-kun."
    voice "ch2.2_s_017"
    s "It's nothing. It's about all I can do, though."

    $ dissolve_fx("ha_sick_3", type="cg")
    voice "ch2.2_ha_007"
    ha "Hey, Hiraga-kun…"
    voice "ch2.2_s_018"
    s "Huh?{#un}"
    voice "ch2.2_ha_008"
    ha "Hiraga-kun, are you really a familiar? Just like that creature that looks like a dragon?"
    voice "ch2.2_s_019"
    s "Hmm. Well, that's a long story, but for now I'm Louise's familiar."
    voice "ch2.2_s_020"
    s "I say 'familiar,' but I do the laundry, clean the room… I guess I'm more of a maid, huh?"
    voice "ch2.2_ha_009"
    ha "Louise-san's… maid?"
    voice "ch2.2_s_021"
    s "N-no, wait! I fight with a sword sometimes, too! Well… once in a blue moon."
    voice "ch2.2_ha_010"
    ha "Fighting…"
    voice "ch2.2_s_022"
    s "There have been some dangerous moments, though…"
    voice "ch2.2_s_023"
    s "Still, she keeps me fed and gives me a roof over my head in a world that's completely foreign to me. So yeah, I guess she really is my master."
    voice "ch2.2_ha_011"
    ha "Hey… Hiraga-kun."
    voice "ch2.2_s_024"
    s "Huh?{#un}"

    $ dissolve_fx("ha_sick_2", type="cg")
    voice "ch2.2_ha_012"
    ha "Can I tell you something weird?"
    voice "ch2.2_s_025"
    s "Something weird? Well, sure…"
    voice "ch2.2_ha_013"
    ha "You seem so happy here, Hiraga-kun, with all those girls around you. It makes me feel a little… lonely."
    voice "ch2.2_s_026"
    s "What!?"
    voice "ch2.2_s_027"
    s "No, no, it's no fun at all! Honest. I swear."

    $ dissolve_fx("ha_sick_3", type="cg")
    voice "ch2.2_ha_014"
    ha "Is that so?{#haru}"
    voice "ch2.2_ha_015"
    ha "You seem pretty fond of Louise-san, and you and Siesta-san looked awfully close, too."
    voice "ch2.2_ha_016"
    ha "I got to thinking, what if you end up feeling more at home here, Hiraga-kun? And I felt so lonely."
    voice "ch2.2_s_028"
    s "N-no, that's not true. It just happened. Yeah, it just happened to look that way."
    voice "ch2.2_ha_017"
    ha "Hmm, is that so?"

    # дверь: Сиеста стучит, затем открывает (звук) — до показа её спрайта
    play sound sfx_0082
    $ ps2_wait_se0()
    voice "ch2.2_si_001"
    si "Excuse me."

    play sound sfx_0057

    $ fade_fx("louise_room", new_music="t29", sprites=("si 1 angry",), restart_music=True)
    voice "ch2.2_si_002"
    si "How are you feeling, Haruna-san? Wait… S-Saito-san?! What are you doing here?"

    $ show_sprites("si 4 angry")
    voice "ch2.2_si_003"
    si "Don't tell me you waited until Miss Vallière and I were gone to sneak in for a midnight tryst?!"

    $ show_sprites(("si 4 angry", "s 3 sad"))
    voice "ch2.2_s_029"
    s "No, I'm not doing anything like that! Besides, it's not even night yet…"

    $ show_sprites(("si 4 sad", "s 3 sad"))
    voice "ch2.2_si_004"
    si "Right, that's right… This is a bad dream… or an illusion. Just a nightmare, that's it! It has to be!"
    voice "ch2.2_s_030"
    s "Well, you see…{#ellip_015_a}"

    # ==== CHOISE (scene 82) ====
    menu:
        "I was worried about Haruna":
            # ==== SCENE 83 ====
            voice "ch2.2_s_031"
            s "I was worried about Haruna, so… I just kind of drifted over here."

            $ show_sprites(("si 4", "s 3 sad"))
            voice "ch2.2_si_005"
            si "Hmm… Is that so?"

            $ update_sympathy(-10, char_key="siesta")
            $ tndl(-30)


            $ show_sprites("ha 3 shy")
            voice "ch2.2_ha_018"
            ha "…{#dots}"

            $ update_sympathy(10, char_key="haruna")

            $ show_sprites(("si 1 sad", "ha 3 shy"))
            voice "ch2.2_si_006"
            si "You slipped out of class… and now you're here alone with her…"
            voice "ch2.2_s_032"
            s "Uh, um, Siesta?"

            $ show_sprites(("si 1 sad", "ha 3"))
            voice "ch2.2_ha_019"
            ha "Um, Hiraga-kun came because he was worried about me. There's nothing wrong with…"

            $ show_sprites(("si 4 sad", "ha 3"))
            voice "ch2.2_si_007"
            si "Alone together… Just the two of you, where nobody can see you…"

            $ show_sprites(("si 4 sad", "s 3 sad"))
            voice "ch2.2_s_033"
            s "Siesta? Listen, I really haven't done anything shameful, okay? I even have a witness."

            $ show_sprites(("si 1 sad", "s 3 sad"))
            voice "ch2.2_si_008"
            si "A witness? Who? Don't tell me it's Haruna-san…"

            $ show_sprites(("si 1 sad", "s 1"))
            voice "ch2.2_s_034"
            s "No, this one."

            jump derf_ch2_2

        "I came to pick up something I forgot":
            # ==== SCENE 84 ====
            $ show_sprites(("si 4 sad", "s 3 happy"))
            voice "ch2.2_s_035"
            s "I came to pick up something I forgot."

            $ show_sprites(("si 1 sad", "s 3 happy"))
            voice "ch2.2_si_009"
            si "Did Miss Vallière leave something behind?"
            voice "ch2.2_s_036"
            s "Ah, no, I forgot it."
            voice "ch2.2_si_010"
            si "You did, Saito-san? What exactly?"

            $ show_sprites(("si 1 sad", "s 1"))
            voice "ch2.2_s_037"
            s "Uh… this one."

            jump derf_ch2_2


label derf_ch2_2:
    # ==== SCENE 85 ====
    $ show_sprites(("si 1 sad", "d 1 angry", "s 1"))
    voice "ch2.2_d_001"
    d "Whoa, whoa! Since when am I part of this?!"

    voice "ch2.2_s_038"
    s "Hey, Derflinger. I just came back to the room and was talking with Haruna, right?"

    $ show_sprites(("si 1 sad", "d 1", "s 1"))
    voice "ch2.2_d_002"
    d "Relax. My partner here was just talking. Nothing shady going on, I swear."

    $ show_sprites(("si 1", "d 1", "s 1"))
    voice "ch2.2_si_011"
    si "Oh, really? What a relief…"
    voice "ch2.2_d_003"
    d "Honest! Just imagine, the two of them all alone in a room, with one of them already in bed…"

    $ show_sprites(("si 1", "d 1 happy", "s 1"))
    voice "ch2.2_d_004"
    d "You'd think he'd at least be tempted… No gumption at all, eh, partner?"

    $ show_sprites(("si 1", "s 3 angry"))
    voice "ch2.2_s_039"
    s "You could've left out the part about 'no gumption.' …Anyway, that's what happened. Do you believe me now?"

    $ show_sprites(("si 1 happy", "s 3 angry"))
    voice "ch2.2_si_012"
    si "Yes. I'm sorry for doubting you."

    $ show_sprites(("si 1 happy", "s 1 shy"))
    voice "ch2.2_s_040"
    s "No, no, it's fine. I'm just glad you believe me."

    $ show_sprites(("si 1", "s 1 shy"))
    voice "ch2.2_si_013"
    si "But you'd better get back to class soon, or Miss Vallière will be furious."

    $ show_sprites(("si 1", "s 1 sad"))
    voice "ch2.2_s_041"
    s "Ugh. Y-you're right."
    voice "ch2.2_si_014"
    si "I'll keep an eye on Haruna-san, so please go back to class, Saito-san."

    $ show_sprites(("si 1", "s 1"))
    voice "ch2.2_s_042"
    s "R-right. Well, I'd better get going."

    $ show_sprites(("ha 3", "s 1"))
    voice "ch2.2_ha_020"
    ha "Hiraga-kun, thank you."
    voice "ch2.2_s_043"
    s "It's nothing. Well then, take care of things, Siesta!"

    $ show_sprites(("si 1 happy", "s 1"))
    voice "ch2.2_si_015"
    si "Yes, Saito-san."

    # дверь: Сайто уходит от Харуны — open_door
    call open_door("left") from _call_open_door_7

    $ fade_fx("hallway", sprites=("s 3 sad",))
    th "That took longer than I thought. I might get off lightly if all I lose is lunch…"

    jump back_class_ch2_2


label back_class_ch2_2:
    # ==== SCENE 86 ====
    $ fade_fx("classroom", new_music="t31")
    $ show_sprites("s 1")

    th "Looks like Mr. Colbert's still teaching. I'll just sneak back in…"
    th "Quietly… quietly…"

    $ show_sprites("l 1 angry")
    voice "ch2.2_l_009"
    l "Well, look who's back so soon!"
    voice "ch2.2_s_044"
    s "…Ah, yeah."
    voice "ch2.2_l_010"
    l "And where, pray tell, did you have to go?"

    $ show_sprites("l 3 angry")
    voice "ch2.2_l_011"
    l "It must have been terribly important for you to sneak out of class and leave your master all alone like that."
    voice "ch2.2_s_045"
    s "Ahaha, well, that's…"

    # ==== CHOISE (scene 86) ====
    menu:
        "I went to check on Haruna":
            # ==== SCENE 87 ====
            $ show_sprites(("l 3 angry", "s 3 happy"))
            voice "ch2.2_s_046"
            s "I went to see how Haruna was doing."

            $ show_sprites(("l 1 angry", "s 3 happy"))
            voice "ch2.2_l_012"
            l "…Excuse me?"

            $ update_sympathy(-10, char_key="louise")
            $ tndl(-30)

            $ show_sprites(("l 1 angry", "s 1"))
            voice "ch2.2_s_047"
            s "It's rough being sick and stuck in bed all alone, isn't it?"
            voice "ch2.2_s_048"
            s "Well, I can't really nurse anyone, but I thought at least being there might put her at ease."
            voice "ch2.2_l_013"
            l "Hmm… You were that worried about her."

            $ show_sprites(("l 1 angry", "s 3"))
            voice "ch2.2_s_049"
            s "We'd barely had a chance to talk when Siesta came to check on her, so I figured I could head back."

            $ show_sprites(("l 1 sad", "s 3"))
            voice "ch2.2_l_014"
            l "…{#dots}"
            voice "ch2.2_s_050"
            s "Huh, what's wrong, Louise? You suddenly went quiet."

            $ show_sprites(("l 3 angry", "s 3"))
            voice "ch2.2_l_015"
            l "You… you show-off!"

            $ hit_fx(sound="sfx_0062", sprites=("l 3 angry", "s 3 sad"))
            voice "ch2.2_s_051"
            s "Owww! My head's splitting!"
            voice "ch2.2_l_016"
            l "You start flirting with any girl you see—have some decency! Decency!"
            voice "ch2.2_s_052"
            s "Ugh… Have mercy, Master…"

            $ show_sprites(("l 3 angry", "c 1"))
            voice "ch2.2_c_007"
            c "Ahem, Miss Vallière. By all means discipline your familiar, but we're in the middle of a lesson. Please keep your voice down."

            $ show_sprites(("l 1 sad", "c 1"))
            voice "ch2.2_l_017"
            l "Yes, I'm sorry…"

            jump ch2_3

        "I went to get Derflinger":
            # ==== SCENE 88 ====
            $ show_sprites(("l 3 angry", "s 1"))
            voice "ch2.2_s_053"
            s "I went to get Derflinger."

            $ show_sprites(("l 1", "s 1"))
            voice "ch2.2_l_018"
            l "Huh? Derflinger?"
            voice "ch2.2_s_054"
            s "Yeah, that's right. Here."

            $ show_sprites(("l 1", "d 1 happy", "s 1"))
            voice "ch2.2_d_005"
            d "My partner here left me all by my lonesome. I was about ready to start singing to myself, I was that lonely!"

            $ show_sprites(("l 3 sad", "s 1"))
            voice "ch2.2_l_019"
            l "Please don't! The last thing I need is a rumor going around about strange singing coming from my room."

            $ show_sprites(("l 1", "s 1"))
            voice "ch2.2_l_020"
            l "But why? Derflinger has nothing to do with class."
            voice "ch2.2_s_055"
            s "Well, you never know, do you?"
            voice "ch2.2_s_056"
            s "An enemy could show up out of nowhere. If that happens and I'm unarmed, I'd be useless, wouldn't I?"

            $ show_sprites(("l 3 shy", "s 1"))
            voice "ch2.2_l_021"
            l "W-well, that's surprisingly thoughtful of you. I'll give you that much."

            $ update_sympathy(10, char_key="louise")
            $ tndl(30)

            $ show_sprites(("l 3 shy", "s 3 happy"))
            voice "ch2.2_s_057"
            s "So don't worry about a thing. Just concentrate on the lesson."

            $ show_sprites(("l 3", "s 3 happy"))
            voice "ch2.2_l_022"
            l "Yes, yes. I don't need you to tell me to pay attention!"

            $ show_sprites(("l 3", "c 1"))
            voice "ch2.2_c_008"
            c "Miss Vallière? Are you listening?"

            $ show_sprites(("l 1", "c 1"))
            voice "ch2.2_l_023"
            l "Ah, yes. I'm listening."
            voice "ch2.2_c_009"
            c "Hmm. Then it's fine."

            jump ch2_3

        "I went to the toilet":
            # ==== SCENE 89 ====
            $ show_sprites(("l 3 angry", "s 1"))
            voice "ch2.2_s_058"
            s "I went to the bathroom."

            $ show_sprites(("l 3", "s 1"))
            voice "ch2.2_l_024"
            l "Huh? The toilet…? Oh, honestly! Then just say so, you idiot!"

            $ show_sprites(("l 3", "s 3 sad"))
            voice "ch2.2_s_059"
            s "Ehh. Is that the kind of thing you have to announce every single time?"
            voice "ch2.2_l_025"
            l "I'm saying you can't just disappear without a word!"
            voice "ch2.2_l_026"
            l "A-anyway, you've taken care of your business now, right?"
            voice "ch2.2_s_060"
            s "Yeah.{#un2}"

            $ show_sprites(("l 3 sad", "s 3 sad"))
            voice "ch2.2_l_027"
            l "Then behave yourself for the rest of class. Understood?"

            $ show_sprites(("l 3 sad", "c 1"))
            voice "ch2.2_c_010"
            c "Ahem, Miss Vallière. By all means discipline your familiar, but we're in the middle of a lesson. Please keep your voice down."

            $ show_sprites(("l 1 sad", "c 1"))
            voice "ch2.2_l_028"
            l "Yes, I'm sorry…"

            jump ch2_3

    return
