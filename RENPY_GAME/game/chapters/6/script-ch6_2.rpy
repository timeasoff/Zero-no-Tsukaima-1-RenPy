# Chapter 6, part 2: source scenes 360-374.
# Source: ps2_source/chapters/chapter_07_家出のお姫さま.txt.
# English and Russian text edited from the canonical Japanese source.

label ch6_2:
    # Source scene 360
    $ fade_fx("town", new_music="t30")
    $ ps2_ambience(audio.sfx_0037)
    $ show_sprites(("h 5",))
    voice "ch6.2_h_001"
    h "This place is even livelier than anywhere we've been so far."
    $ show_sprites(("h 5", "s 1"))
    voice "ch6.2_s_001"
    s "This seems to be the heart of the market."
    $ show_sprites(("h 5 happy", "s 1"))
    voice "ch6.2_h_002"
    h "I'm glad.{#ch6_2_d001}"
    $ show_sprites(("h 5 happy", "s 3 sad"))
    voice "ch6.2_s_002"
    s "Hm?{#ch6_2_d002}"
    $ show_sprites(("h 5", "s 3 sad"))
    voice "ch6.2_h_003"
    h "A bustling market must mean my people aren't doing too badly."
    $ show_sprites(("h 5", "s 1"))
    th "That's a queen for you. Even at the market she's thinking about her people."
    $ show_sprites(("h 5", "s 3"))
    voice "ch6.2_s_003"
    s "I never thought of it that way. I'm impressed, Your Majesty. You really do think like a stateswoman."
    voice "ch6.2_h_004"
    h "It is hardly something to praise me for. I rarely have the chance to see a market like this for myself."
    $ show_sprites(("h 5 happy", "s 3"))
    voice "ch6.2_h_005"
    h "Ah, but perhaps that is why it makes me happy."
    $ show_sprites(("h 5 happy", "s 1"))
    voice "ch6.2_s_004"
    s "Huh?{#ch6_2_d003}"
    voice "ch6.2_h_006"
    h "You see, this view used to be a world beyond my window. Now it is right here, close enough to touch."
    $ show_sprites(("h 5 happy", "s 3"))
    voice "ch6.2_s_005"
    s "It's just an ordinary sight to me."
    $ show_sprites(("h 5", "s 3"))
    voice "ch6.2_h_007"
    h "What is ordinary to you is special to me. I have not had this much fun in a long time."
    $ show_sprites(("h 5", "s 1"))
    voice "ch6.2_s_006"
    s "Then I'm glad."
    $ show_sprites(("h 5 sad", "s 1"))
    voice "ch6.2_h_008"
    h "Oh? It sounds like there is a quarrel over there…"
    $ show_sprites(None)
    voice "ch6.2_customer_001"
    customer "Hey, has the price of this dried fish gone up again?"
    voice "ch6.2_merchant_001"
    merchant "What can I do? The army keeps seizing our ships, so our catch just keeps shrinking."
    voice "ch6.2_customer_002"
    customer "Good grief. Everywhere I go, it's one gloomy story after another."
    voice "ch6.2_merchant_002"
    merchant "It can't be helped. Ever since Her Majesty started this war, business has slumped and the army has run wild."
    voice "ch6.2_merchant_003"
    merchant "Nothing good has come of it."
    voice "ch6.2_customer_003"
    customer "Well, I suppose it's no wonder. What can you expect from such a young, ignorant queen?"
    $ show_sprites(("h 5 sad",))
    voice "ch6.2_h_009"
    h "…{#ch6_2_d004}"
    $ show_sprites(("h 5 sad", "s 1 angry"))
    voice "ch6.2_s_007"
    s "Uh, hey! Your Majesty, let's go see what's over there!"
    stop se1
    $ fade_fx("town_square")
    $ ps2_ambience(audio.sfx_0037)
    $ show_sprites(("s 1 sad",))
    voice "ch6.2_s_008"
    s "Whew…"
    $ show_sprites(("h 5 sad", "s 1 sad"))
    voice "ch6.2_h_010"
    h "The people are honest. They openly say what is making their lives difficult and who is to blame."
    $ show_sprites(("h 5 sad", "s 1"))
    voice "ch6.2_s_009"
    s "Um, Your Majesty…"
    menu:
        "Don't let it get to you":
            jump ch6_2_s361
        "What matters is what you do from here on":
            jump ch6_2_s362
        "There are all kinds of people":
            jump ch6_2_s363

label ch6_2_s361:
    # Source scene 361
    $ fade_fx("town_square", new_music="t30")
    $ ps2_ambience(audio.sfx_0037)
    $ show_sprites(("h 5 sad", "s 1 happy"))
    voice "ch6.2_s_010"
    s "Don't let it get to you."
    voice "ch6.2_h_011"
    h "Hm?{#ch6_2_d005}"
    $ show_sprites(("h 5 sad", "s 1"))
    voice "ch6.2_s_011"
    s "I mean, it's important to hear them out, but a few people don't necessarily speak for everyone, right?"
    $ show_sprites(("h 5 sad", "s 3 sad"))
    voice "ch6.2_s_012"
    s "That merchant might just be using the war as an excuse to raise his prices…"
    $ show_sprites(("h 5 sad", "s 1"))
    voice "ch6.2_s_013"
    s "I think you should do what you believe is right, Your Majesty. I really do."
    $ show_sprites(("h 5", "s 1"))
    voice "ch6.2_h_012"
    h "Thank you, familiar."
    jump ch6_2_s364

label ch6_2_s362:
    # Source scene 362
    $ fade_fx("town_square", new_music="t30")
    $ ps2_ambience(audio.sfx_0037)
    $ show_sprites(("h 5 sad", "s 1 happy"))
    voice "ch6.2_s_014"
    s "What matters is what you do from here on."
    voice "ch6.2_h_013"
    h "From here on…?"
    $ show_sprites(("h 5 sad", "s 1"))
    voice "ch6.2_s_015"
    s "Now you know what people think. You can use that as a hint for deciding what to do next."
    $ show_sprites(("h 5", "s 1"))
    voice "ch6.2_h_014"
    h "Oh… So it is all right to look at it that way."
    $ show_sprites(("h 5", "s 3"))
    voice "ch6.2_s_016"
    s "Exactly. People say all kinds of things without thinking. It's the same on the Internet."
    $ show_sprites(("h 5 sad", "s 3"))
    voice "ch6.2_h_015"
    h "The Internet?"
    $ show_sprites(("h 5 sad", "s 1"))
    voice "ch6.2_s_017"
    s "Ah, I was just talking to myself. Just mumbling."
    $ show_sprites(("h 5", "s 1"))
    voice "ch6.2_h_016"
    h "I see. But thank you. I feel a little better now."
    $ tndl(-30)  # TNDL events_full L761 (sc 362, ch6.2_h_016)
    jump ch6_2_s364

label ch6_2_s363:
    # Source scene 363
    $ fade_fx("town_square", new_music="t30")
    $ ps2_ambience(audio.sfx_0037)
    $ show_sprites(("h 5 sad", "s 1 happy"))
    voice "ch6.2_s_018"
    s "There are all kinds of people in the world."
    $ show_sprites(("h 5", "s 1 happy"))
    voice "ch6.2_h_017"
    h "All kinds…?"
    $ show_sprites(("h 5", "s 1"))
    voice "ch6.2_s_019"
    s "When something happens, some people will think it's good, while others will think it's bad."
    voice "ch6.2_s_020"
    s "So maybe all you can do is try to win over as many people as you can."
    $ show_sprites(("h 5 sad", "s 1"))
    voice "ch6.2_h_018"
    h "Is it really that simple?"
    $ show_sprites(("h 5 sad", "s 3"))
    voice "ch6.2_s_021"
    s "Well, it's easy to say. But you have plenty of time ahead of you."
    $ show_sprites(("h 5", "s 3"))
    voice "ch6.2_h_019"
    h "True. I've only just become queen. It's too much to expect everyone to accept me already."
    $ show_sprites(("h 5", "s 3 sad"))
    voice "ch6.2_s_022"
    s "Oh, I wouldn't go that far."
    jump ch6_2_s364

label ch6_2_s364:
    # Source scene 364
    $ fade_fx("town_square", new_music="t30")
    $ ps2_ambience(audio.sfx_0037)
    $ show_sprites(("h 5 sad", "s 1"))
    voice "ch6.2_h_020"
    h "In any case, I still have a long way to go as queen, don't I…?"
    $ show_sprites(("h 5 sad", "s 1 happy"))
    voice "ch6.2_s_023"
    s "You shouldn't look so down… Wait! I know just the place to take you!"
    voice "ch6.2_h_021"
    h "Huh? Oh, familiar, wait for me!"
    stop se1
    jump ch6_2_s365

label ch6_2_s365:
    # Source scene 365
    $ fade_fx("cafe", new_music="t20")
    $ ps2_ambience("audio/sfx/sfx_0043.ogg")
    $ show_sprites(("h 5",))
    voice "ch6.2_h_022"
    h "This is where you brought me to cheer me up…? Isn't this an eatery?"
    $ show_sprites(("h 5", "s 1 happy"))
    voice "ch6.2_s_024"
    s "That's right. When you're feeling down, the best thing is to eat!"
    voice "ch6.2_shopkeeper_001"
    shopkeeper "Here you go! Sorry to keep you waiting!"
    window auto hide None
    $ show_sprites(None)
    $ dissolve_fx("h_table", duration=1.0, type="cg")
    voice "ch6.2_s_025"
    s "There it is! Go on, try it. The meat dishes here are delicious!"
    voice "ch6.2_h_023"
    h "Oh, all right. This is grilled fish… And this is vegetable soup."
    voice "ch6.2_s_026"
    s "Looks good, doesn't it? Come on, eat up!"
    voice "ch6.2_h_024"
    h "Oh, yes. Great Founder Brimir, we thank you for the humble fare you have granted us this morning…"
    voice "ch6.2_s_027"
    s "A-are you going to do that here too?"
    voice "ch6.2_h_025"
    h "Well then… *takes a bite*"
    $ show_sprites(None)
    voice "ch6.2_s_028"
    s "How is it? How is it?"
    # [EVENT_CG event image=+261, level=80]
    $ dissolve_fx("h_table_2", type="cg", hide=True)

    voice "ch6.2_h_026"
    h "It is delicious!"
    voice "ch6.2_s_029"
    s "See?"
    $ dissolve_fx("h_table", type="cg")
    voice "ch6.2_h_027"
    h "Do you always eat this well?"
    voice "ch6.2_s_030"
    s "The food at the castle is probably fancier, but this place is pretty good too, right?"
    th "She seems to have cheered up. No idea if it was the food, though."
    $ dissolve_fx("h_table_2", type="cg")
    voice "ch6.2_h_028"
    h "You know so much, familiar."
    voice "ch6.2_s_031"
    s "Not really. I know absolutely nothing about this world… I mean, this country."
    $ dissolve_fx("h_table", type="cg")
    voice "ch6.2_h_029"
    h "Oh, that's right. I remember now."
    voice "ch6.2_s_032"
    s "Yes?{#ch6_2_d006}"
    voice "ch6.2_h_030"
    h "Louise told me that you are from another world."
    voice "ch6.2_s_033"
    s "Well, that's true."
    voice "ch6.2_h_031"
    h "I have wanted to ask you this for a while. What is your world like?"
    voice "ch6.2_s_034"
    s "What is it like…? Well, let's see…"
    menu:
        "A world without kings":
            jump ch6_2_s366
        "A world without magic":
            jump ch6_2_s367
        "A world without night":
            jump ch6_2_s368

label ch6_2_s366:
    # Source scene 366
    # PS2 event 260 remains above stage 44 through the choice and join.
    $ ps2_ambience("audio/sfx/sfx_0043.ogg")
    voice "ch6.2_s_035"
    s "It is a world without kings."
    voice "ch6.2_h_032"
    h "No king!? Then who rules the country, and how?"
    voice "ch6.2_s_036"
    s "Well, some countries do have kings, but they don't hold any real power."
    voice "ch6.2_h_033"
    h "I see…{#ch6_2_d007}"
    jump ch6_2_s369

label ch6_2_s367:
    # Source scene 367
    # PS2 event 260 remains above stage 44 through the choice and join.
    $ ps2_ambience("audio/sfx/sfx_0043.ogg")
    voice "ch6.2_s_037"
    s "It is a world without magic."
    voice "ch6.2_h_034"
    h "No magic…? That must make life rather difficult."
    voice "ch6.2_s_038"
    s "Well, not really. We have science instead of magic."
    voice "ch6.2_h_035"
    h "Science…?"
    jump ch6_2_s369

label ch6_2_s368:
    # Source scene 368
    # PS2 event 260 remains above stage 44 through the choice and join.
    $ ps2_ambience("audio/sfx/sfx_0043.ogg")
    voice "ch6.2_s_039"
    s "A world without night, so to speak."
    voice "ch6.2_h_036"
    h "There is no night!? Do you mean the sun stays out and it is always daytime?"
    voice "ch6.2_s_040"
    s "Well, to be precise, lights stay on even at night, so the darkness is gradually disappearing."
    voice "ch6.2_h_037"
    h "I see. But wouldn't that cost you a fortune in firewood?"
    voice "ch6.2_s_041"
    s "Huh? Oh, we don't use firewood. We light everything with electricity."
    voice "ch6.2_h_038"
    h "Electricity?"
    voice "ch6.2_s_042"
    s "It's like… lightning, I guess."
    voice "ch6.2_h_039"
    h "Lightning…? I see."
    jump ch6_2_s369

label ch6_2_s369:
    # Source scene 369
    # PS2 event 260 remains above stage 44 through the choice and join.
    $ ps2_ambience("audio/sfx/sfx_0043.ogg")
    voice "ch6.2_h_040"
    h "Who rules your world?"
    voice "ch6.2_s_043"
    s "Um… In my country, people elect members of parliament…"
    voice "ch6.2_h_041"
    h "Parliament? Members?"
    voice "ch6.2_s_044"
    s "Well, our parliament has two houses, the House of Representatives and the House of Councillors, and, uh… Man, I should've paid more attention in class…"
    voice "ch6.2_s_045"
    s "Anyway, there is no king. Everyone chooses the people who will govern the country."
    voice "ch6.2_h_042"
    h "The people choose their own leader…? Is such a thing really possible?"
    voice "ch6.2_s_046"
    s "Well, that's how it worked back home."
    voice "ch6.2_h_043"
    h "I cannot imagine a world without kings. So there are countries like that in other worlds."
    voice "ch6.2_s_047"
    s "I-I don't know if it's really that amazing."
    stop se1
    window auto hide None
    $ dissolve_fx("black", duration=1.0, hide=True, stop_music=True)
    jump ch6_2_s370

label ch6_2_s370:
    # Source scene 370
    $ fade_fx("town_square_night", new_music="t19")
    $ show_sprites(("h 5",))
    voice "ch6.2_h_044"
    h "We set out for a morning walk, and now it's dark already."
    $ show_sprites(("h 5", "s 3 happy"))
    voice "ch6.2_s_048"
    s "Yeah, I guess it has… Ha ha ha."
    $ show_sprites(("h 5", "s 3 sad"))
    th "What am I going to do…? If I confess that I took the princess out without permission and wandered around town with her all day, Louise will punish me for sure."
    voice "ch6.2_h_045"
    h "What is the matter? Is something worrying you?"
    $ show_sprites(("h 5", "s 1 sad"))
    voice "ch6.2_s_049"
    s "I was just thinking that Louise is going to be furious if I go back like this."
    $ show_sprites(("h 5 happy", "s 1 sad"))
    voice "ch6.2_h_046"
    h "Ah, I see… Hee hee. I'm a little jealous of Louise."
    $ show_sprites(("h 5 happy", "s 3 sad"))
    voice "ch6.2_s_050"
    s "Huh?{#ch6_2_d008}"
    $ show_sprites(("h 5", "s 3 sad"))
    voice "ch6.2_h_047"
    h "I envy her for having someone she can be herself with."
    $ show_sprites(("h 5", "s 1 sad"))
    voice "ch6.2_s_051"
    s "Huh? Sorry, who can be themselves around whom?"
    $ show_sprites(("h 5 happy", "s 1 sad"))
    voice "ch6.2_h_048"
    h "Louise can be herself around you, of course. Surely the fact that she lets you see how she really feels shows how much she trusts you?"
    voice "ch6.2_s_052"
    s "You think so?{#ch6_2_d009}"
    voice "ch6.2_h_049"
    h "How I envy her those moments when she can simply be herself."
    $ show_sprites(("h 5 sad", "s 1 sad"))
    voice "ch6.2_h_050"
    h "I always have to play the part of the queen…"
    $ show_sprites(("h 5 sad", "s 3 sad"))
    voice "ch6.2_s_053"
    s "Is that how it is…?"
    th "But if I go back now and Louise lets her true feelings show, she'll probably beat me to death…"
    $ fade_fx("room_bed_night", new_music="t29", restart_music=True)
    $ show_sprites(("l 1 angry",))
    voice "ch6.2_l_001"
    l "Now then, my excellent familiar, would you explain how this happened?"
    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch6.2_s_054"
    s "Ah, she really is angry."
    voice "ch6.2_l_002"
    l "Of course I am! I woke up to find the princess gone, and you had disappeared too!"
    $ show_sprites(("l 3 angry", "s 1 sad"))
    voice "ch6.2_l_003"
    l "And you didn't contact anyone until sunset!"
    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch6.2_l_004"
    l "I'm amazed I had the patience to wait for you and the faith in you not to alert the palace!"
    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch6.2_s_055"
    s "That surprised me too."
    $ show_sprites(("l 1", "s 3 sad"))
    voice "ch6.2_l_005"
    l "Well? Any last words?"
    voice "ch6.2_s_056"
    s "Well…"
    menu:
        "It wasn't my fault!":
            jump ch6_2_s371
        "I have no regrets about my date with the princess!":
            jump ch6_2_s372
        "I went to see how things were in town…":
            jump ch6_2_s373

label ch6_2_s371:
    # Source scene 371
    $ fade_fx("room_bed_night", new_music="t29")
    $ show_sprites(("l 1", "s 1 angry"))
    voice "ch6.2_s_057"
    s "It wasn't my fault! The princess woke up early and I just went along on her morning walk!"
    $ show_sprites(("l 1 happy", "s 1 angry"))
    voice "ch6.2_l_006"
    l "Oh, is that so?{#ch6_2_d010}"
    $ show_sprites(("l 1 happy", "s 1"))
    voice "ch6.2_s_058"
    s "That's right. You understand now, don't you?"
    $ show_sprites(("l 1 angry", "s 1"))
    voice "ch6.2_l_007"
    l "As if I would! If you're going to lie, at least tell a better one!"
    jump ch6_2_s374

label ch6_2_s372:
    # Source scene 372
    $ fade_fx("room_bed_night", new_music="t29")
    $ show_sprites(("l 1", "s 1 angry"))
    voice "ch6.2_s_059"
    s "I went on a date with the princess and I don't regret a thing! She asked me to show her the sights, so we went all over town! That definitely counts as a date!"
    voice "ch6.2_l_008"
    l "…{#ch6_2_d011}"
    $ tndl(-30)  # TNDL events_full L1043 (sc 372, ch6.2_l_008)
    $ show_sprites(("l 1", "s 3 happy"))
    voice "ch6.2_s_060"
    s "Well, the princess had fun too. Now I can die happy. Ha ha ha!"
    $ show_sprites(("l 1 angry", "s 3 happy"))
    voice "ch6.2_l_009"
    l "…I see. Then I won't have to hold back either."
    jump ch6_2_s374

label ch6_2_s373:
    # Source scene 373
    $ fade_fx("room_bed_night", new_music="t29")
    $ show_sprites(("l 1", "s 1"))
    voice "ch6.2_s_061"
    s "I went to see how things were in town. We went wherever there were crowds to hear what people were saying."
    $ show_sprites(("l 1 sad", "s 1"))
    voice "ch6.2_l_010"
    l "I see… I wonder if the princess still doubts herself as queen…"
    $ tndl(40)  # TNDL events_full L1061 (sc 373, ch6.2_l_010)
    $ show_sprites(("l 1 sad", "s 3"))
    voice "ch6.2_s_062"
    s "Yeah. That's why I took her somewhere to eat, to get her mind off things."
    $ show_sprites(("l 1 angry", "s 3"))
    voice "ch6.2_l_011"
    l "Wait, so you're late because you stopped for a bite?!"
    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch6.2_s_063"
    s "W-well, I guess… Yes, ma'am, I suppose you're right."
    jump ch6_2_s374

label ch6_2_s374:
    # Source scene 374
    $ fade_fx("room_bed_night", new_music="t29")
    $ show_sprites(("l 2 angry",))
    voice "ch6.2_l_012"
    l "What would you have done if something had happened to the princess? You stupid mutt!"
    $ show_sprites(("s 1 angry",))
    play sound sfx_0095
    voice "ch6.2_s_064"
    s "Aaaaaaagh!"
    # 【デート】アンリエッタ → 1164 (unconditional; the postdate-skip +375 belongs to
    # chapter_08, ported as ch7): the date now continues in ch6_3.
    jump ch6_3
