# Chapter 5, part 11: Tabitha, Haruna and Henrietta dates; scene 343 dispatcher.
# Scene 343 routes into chapter content that has not yet been ported. Until then,
# unavailable destinations use the project's attention endpoint.

label ch5_11_date_tabitha:
    $ fade_fx("room_bed_night", new_music="t21")
    $ show_sprites(("s 1",))
    voice "ch5.11_s_001"
    s "Ah, I thought I'd find you here.{#ch5_11_v8667}"
    $ show_sprites(("t 1", "s 1"))
    voice "ch5.11_t_001"
    t "Would you like some tea?{#ch5_11_v15306}"
    $ show_sprites(("t 1", "s 3"))
    voice "ch5.11_s_002"
    s "Y-yes, please.{#ch5_11_v8668}"
    $ show_sprites(("t 1", "s 1"))
    voice "ch5.11_s_003"
    s "About the play… It must have been hard, right?{#ch5_11_v8669}"
    voice "ch5.11_t_002"
    t "It was hard.{#ch5_11_v15307}"
    voice "ch5.11_s_004"
    s "How so?{#ch5_11_v8670}"
    voice "ch5.11_t_003"
    t "I've never had to move so much or speak so loudly before.{#ch5_11_v15308}"
    $ show_sprites(("t 1", "s 3 sad"))
    voice "ch5.11_s_005"
    s "…That does sound hard.{#ch5_11_v8671}"
    voice "ch5.11_t_004"
    t "But it wasn't bad.{#ch5_11_v15309}"
    voice "ch5.11_t_005"
    t "A good experience.{#ch5_11_v15310}"
    $ show_sprites(("t 1", "s 3 happy"))
    voice "ch5.11_s_006"
    s "I see. I'm glad to hear that, Tabitha.{#ch5_11_v8672}"
    $ show_sprites(("t 1", "s 1"))
    voice "ch5.11_s_007"
    s "And now it's all… really over, huh?{#ch5_11_v8673}"
    voice "ch5.11_t_006"
    t "Everything passes.{#ch5_11_v15311}"
    voice "ch5.11_s_008"
    s "Passes, huh…{#ch5_11_v8674}"
    voice "ch5.11_t_007"
    t "Good times and bad. What matters is recognizing them while they're here.{#ch5_11_v15312}"
    $ show_sprites(("t 1", "s 3 sad"))
    voice "ch5.11_s_009"
    s "Yeah. So today's the last of those special days we had together.{#ch5_11_v8675}"
    voice "ch5.11_t_008"
    t "Yes.{#ch5_11_v15313}"
    voice "ch5.11_t_009"
    t "But that also means today is still one of those special days.{#ch5_11_v15314}"
    $ show_sprites(("t 4", "s 3 sad"))
    voice "ch5.11_t_010"
    t "…Can I ask you something?{#ch5_11_v15315}"
    $ show_sprites(("t 4", "s 1"))
    voice "ch5.11_s_010"
    s "Hm?{#ch5_11_v8676}"
    voice "ch5.11_t_011"
    t "About your confession in the play.{#ch5_11_v15316}"
    $ show_sprites(("t 4", "s 3 sad"))
    voice "ch5.11_s_011"
    s "Well, that's…{#ch5_11_v8677}"
    voice "ch5.11_t_012"
    t "You dodged the question earlier.{#ch5_11_v15317}"
    $ show_sprites(("t 4", "s 1 sad"))
    voice "ch5.11_s_012"
    s "Sorry.{#ch5_11_v8678}"
    voice "ch5.11_t_013"
    t "Everyone wears a mask of some kind.{#ch5_11_v15318}"
    voice "ch5.11_t_014"
    t "Onstage, we wear masks people can see and create a world of make-believe.{#ch5_11_v15319}"
    voice "ch5.11_t_015"
    t "At least, that's what I thought.{#ch5_11_v15320}"
    $ show_sprites(("t 4", "s 3 sad"))
    voice "ch5.11_s_013"
    s "Um… Tabitha?{#ch5_11_v8679}"
    voice "ch5.11_t_016"
    t "But this play made me wonder…{#ch5_11_v15321}"
    voice "ch5.11_t_017"
    t "Maybe some of what we invent behind those masks finds its way back into our real lives.{#ch5_11_v15322}"
    voice "ch5.11_s_014"
    s "Hmm… Is that so?{#ch5_11_v8680}"
    voice "ch5.11_t_018"
    t "That is why I want to know.{#ch5_11_v15323}"
    voice "ch5.11_t_019"
    t "How much of it did you mean? Or was it all acting?{#ch5_11_v15324}"
    menu:
        "I do not know.":
            jump ch5_11_date_tabitha_1120
        "I meant all of it!{#ch5_11_c002}":
            jump ch5_11_date_tabitha_1121
        "What about you, Tabitha?{#ch5_11_c003}":
            jump ch5_11_date_tabitha_1122

label ch5_11_date_tabitha_1120:
    $ show_sprites(("t 4", "s 1 sad"))
    voice "ch5.11_s_015"
    s "Honestly? I don't know. I didn't give it that much thought.{#ch5_11_v8681}"
    voice "ch5.11_t_020"
    t "I see.{#ch5_11_v15325}"
    $ show_sprites(("t 4", "s 1"))
    voice "ch5.11_s_016"
    s "…But I can't exactly tell you where the acting stopped and my own feelings began.{#ch5_11_v8682}"
    voice "ch5.11_s_017"
    s "I don't think I hugged you just because I was wearing a mask or playing a part. Probably.{#ch5_11_v8683}"
    $ show_sprites(("t 4 sad", "s 1"))
    voice "ch5.11_t_021"
    t "You can leave out 'probably.'{#ch5_11_v15326}"
    jump ch5_11_date_tabitha_1123

label ch5_11_date_tabitha_1121:
    $ show_sprites(("t 4", "s 1"))
    voice "ch5.11_s_018"
    s "Maybe I meant all of it.{#ch5_11_v8684}"
    $ show_sprites(("t 4 angry", "s 1"))
    voice "ch5.11_t_022"
    t "I know a good hospital I can recommend.{#ch5_11_v15327}"
    $ show_sprites(("t 4 angry", "s 3 angry"))
    voice "ch5.11_s_019"
    s "H-hey, wait!{#ch5_11_v8685}"
    voice "ch5.11_t_023"
    t "If you can't take your mask off anymore, you're sick. That's a scary thing.{#ch5_11_v15328}"
    $ show_sprites(("t 4 angry", "s 3 sad"))
    voice "ch5.11_s_020"
    s "Sure, some of what I felt might've come from playing the part…{#ch5_11_v8686}"
    voice "ch5.11_s_021"
    s "But I know those feelings were mine too… I think.{#ch5_11_v8687}"
    $ show_sprites(("t 4", "s 3 sad"))
    voice "ch5.11_t_024"
    t "Really?{#ch5_11_v15329}"
    $ show_sprites(("t 4", "s 1 sad"))
    voice "ch5.11_s_022"
    s "P-probably. But I mean how I felt then.{#ch5_11_v8688}"
    jump ch5_11_date_tabitha_1123

label ch5_11_date_tabitha_1122:
    $ show_sprites(("t 4", "s 3 angry"))
    voice "ch5.11_s_023"
    s "T-Tabitha, what about you?!{#ch5_11_v8689}"
    $ show_sprites(("t 4 sad", "s 3 angry"))
    voice "ch5.11_t_025"
    t "Me?{#ch5_11_v15330}"
    voice "ch5.11_s_024"
    s "How did you feel when I confessed my love to you?!{#ch5_11_v8690}"
    $ show_sprites(("t 4 angry", "s 3 angry"))
    voice "ch5.11_t_026"
    t "It's not fair to answer a question with a question. I can't answer that.{#ch5_11_v15331}"
    $ show_sprites(("t 4 angry", "s 1 angry"))
    voice "ch5.11_s_025"
    s "Then don't ask.{#ch5_11_v8691}"
    voice "ch5.11_t_027"
    t "Hm.{#ch5_11_v15332}"
    $ show_sprites(("t 4 angry", "s 1"))
    voice "ch5.11_s_026"
    s "All I can tell you is that I wasn't just acting.{#ch5_11_v8692}"
    $ show_sprites(("t 4", "s 1"))
    voice "ch5.11_t_028"
    t "I see. Maybe it was the same for me.{#ch5_11_v15333}"
    jump ch5_11_date_tabitha_1123

label ch5_11_date_tabitha_1123:
    $ show_sprites(("t 1", "s 1"))
    voice "ch5.11_t_029"
    t "Still, I'm glad I asked.{#ch5_11_v15334}"
    $ show_sprites(("t 1", "s 3 sad"))
    voice "ch5.11_s_027"
    s "I broke out in a cold sweat here! Give me a little warning next time.{#ch5_11_v8693}"
    voice "ch5.11_t_030"
    t "All right.{#ch5_11_v15335}"
    jump ch5_11_scene_343

label ch5_11_date_haruna:
    $ fade_fx("theatre_inside_2", new_music="t21")
    $ show_sprites(("ha 2 sad",))
    voice "ch5.11_ha_001"
    ha "Ah… So it's really over…{#ch5_11_v1661}"
    $ show_sprites(("ha 2 sad", "s 1"))
    voice "ch5.11_s_074"
    s "Haruna, there you are.{#ch5_11_v8709}"
    $ show_sprites(("ha 2", "s 1"))
    voice "ch5.11_ha_002"
    ha "…Oh, Hiraga-kun!{#ch5_11_v1662}"
    voice "ch5.11_s_075"
    s "What are you doing here?{#ch5_11_v8710}"
    voice "ch5.11_ha_003"
    ha "Nothing, I was just feeling a little sentimental.{#ch5_11_v1663}"
    $ show_sprites(("ha 2 sad", "s 1"))
    voice "ch5.11_ha_004"
    ha "…I was just thinking how every day at the theater felt like a festival, and now it's all over…{#ch5_11_v1664}"
    $ show_sprites(("ha 2 sad", "s 1 sad"))
    voice "ch5.11_s_076"
    s "…Yeah.{#ch5_11_v8711}"
    voice "ch5.11_ha_005"
    ha "I'd never had so many people around me before. I was so nervous!{#ch5_11_v1665}"
    voice "ch5.11_ha_006"
    ha "…At first, I was desperately trying to imagine the audience as potatoes.{#ch5_11_v1666}"
    $ show_sprites(("ha 2 sad", "s 1"))
    voice "ch5.11_s_077"
    s "Oh, I did that too.{#ch5_11_v8712}"
    $ show_sprites(("ha 2 happy", "s 1"))
    voice "ch5.11_ha_007"
    ha "But it was fun.{#ch5_11_v1667}"
    voice "ch5.11_ha_008"
    ha "There's something magical about being onstage.{#ch5_11_v1668}"
    voice "ch5.11_s_078"
    s "Yeah, it really is…{#ch5_11_v8713}"
    voice "ch5.11_s_079"
    s "But we really did manage to pull it off, huh?{#ch5_11_v8714}"
    voice "ch5.11_ha_009"
    ha "Heehee.{#ch5_11_v1669}"
    $ show_sprites(("ha 2 happy", "s 1 happy"))
    voice "ch5.11_s_080"
    s "Well, you had a pretty good reason to see it through. You wanted your bag back.{#ch5_11_v8715}"
    $ show_sprites(("ha 2 sad", "s 1 happy"))
    voice "ch5.11_ha_010"
    ha "Um, well, about that… You see… Actually…{#ch5_11_v1670}"
    voice "ch5.11_ha_011"
    ha "I had a photo in my bag. I couldn't bear to lose it.{#ch5_11_v1671}"
    th "What kind of photo could it be?{#ch5_11_th_001}"
    menu:
        "A picture of a pet?{#ch5_11_c004}":
            jump ch5_11_date_haruna_1125
        "A picture of her boyfriend?{#ch5_11_c005}":
            jump ch5_11_date_haruna_1126
        "A picture of me?{#ch5_11_c006}":
            jump ch5_11_date_haruna_1127

label ch5_11_date_haruna_1125:
    $ show_sprites(("ha 2 sad", "s 1"))
    voice "ch5.11_s_081"
    s "A picture of a pet?{#ch5_11_v8716}"
    voice "ch5.11_ha_012"
    ha "…No.{#ch5_11_v1672}"
    $ show_sprites(("ha 2 shy", "s 1"))
    voice "ch5.11_ha_013"
    ha "I-it's a picture of you, Hiraga-kun…"
    jump ch5_11_date_haruna_1128

label ch5_11_date_haruna_1126:
    $ show_sprites(("ha 2 sad", "s 3 happy"))
    voice "ch5.11_s_082"
    s "A picture of your boyfriend, maybe?{#ch5_11_v8717}"
    th "…That would make me really jealous.{#ch5_11_th_002}"
    $ show_sprites(("ha 2 sad", "s 1 sad"))
    voice "ch5.11_ha_014"
    ha "…No. Close, but not quite.{#ch5_11_v1674}"
    $ show_sprites(("ha 2 shy", "s 1 sad"))
    voice "ch5.11_ha_015"
    ha "I-it's a picture of you, Hiraga-kun…"
    jump ch5_11_date_haruna_1128

label ch5_11_date_haruna_1127:
    $ show_sprites(("ha 2 sad", "s 3 shy"))
    voice "ch5.11_s_083"
    s "A picture of me?{#ch5_11_v8718}"
    th "…As if that could be it!{#ch5_11_th_003}"
    $ show_sprites(("ha 2 angry", "s 1 shy"))
    voice "ch5.11_ha_016"
    ha "…!!!{#ch5_11_v1676}"
    $ show_sprites(("ha 2 shy", "s 1 shy"))
    voice "ch5.11_ha_017"
    ha "H-how did you know?!{#ch5_11_v1677}"
    jump ch5_11_date_haruna_1128

label ch5_11_date_haruna_1128:
    $ show_sprites(("ha 2 shy", "s 3 sad"))
    voice "ch5.11_s_084"
    s "…Huh? Mine?{#ch5_11_v8719}"
    voice "ch5.11_ha_018"
    ha "Yes. Here.{#ch5_11_v1678}"
    $ show_sprites(())
    $ dissolve_fx("si_earth", type="cg", hide=True)

    voice "ch5.11_s_085"
    s "Oh, it really is me.{#ch5_11_v8720}"
    voice "ch5.11_s_086"
    s "W-wait, what?!{#ch5_11_v8721}"
    voice "ch5.11_s_087"
    s "W-why do you have a picture of me in your bag?{#ch5_11_v8722}"
    voice "ch5.11_ha_019"
    ha "W-why? How am I supposed to answer that?!{#ch5_11_v1679}"
    th "S-she really does carry a picture of me in her bag…{#ch5_11_th_004}"
    th "Man, I was fine a minute ago, but now that it's sunk in… I'm starting to feel embarrassed.{#ch5_11_th_005}"
    $ fade_fx("theatre_inside_2")
    $ show_sprites(("ha 2 shy", "s 1 sad"))
    voice "ch5.11_ha_020"
    ha "Let's keep this between us, Hiraga-kun, okay?{#ch5_11_v1680}"
    voice "ch5.11_s_088"
    s "Oh, sure. I understand.{#ch5_11_v8723}"
    voice "ch5.11_ha_021"
    ha "Hehehe…{#ch5_11_v1681}"
    jump ch5_11_scene_343

label ch5_11_date_henrietta:
    $ fade_fx("theatre_inside", new_music="t21")
    play sound sfx_0082
    $ show_sprites(("s 1",))
    voice "ch5.11_s_089"
    s "…Princess, are you in?{#ch5_11_v8724}"
    voice "ch5.11_h_001"
    h "Is that you, Sir Familiar? Please come in.{#ch5_11_v348}"
    voice "ch5.11_s_090"
    s "E-excuse me…{#ch5_11_v8725}"
    play sound sfx_0057
    $ show_sprites(("h 3"))
    $ fade_fx("room_table_night")
    $ show_sprites(("h 4",))
    play sound sfx_0056
    voice "ch5.11_s_091"
    s "…Huh?{#ch5_11_v8726}"
    $ show_sprites(("h 3", "s 4"))
    th "…Wait a minute. Why's the princess in full royal regalia in here?!{#ch5_11_th_006}"
    $ show_sprites(("h 4", "s 3 sad"))
    voice "ch5.11_s_092"
    s "…Er, um… Princess?{#ch5_11_v8727}"
    voice "ch5.11_h_002"
    h "…The festivities are over.{#ch5_11_v349}"
    voice "ch5.11_s_093"
    s "…What?{#ch5_11_v8728}"
    voice "ch5.11_h_003"
    h "I must return to the castle now.{#ch5_11_v350}"
    th "…Right. Now that the play's over, the princess has to go back to the castle.{#ch5_11_th_007}"
    th "Maybe the time she spent onstage was what she treasured most.{#ch5_11_th_008}"
    $ show_sprites(("h 4 sad", "s 3 sad"))
    voice "ch5.11_h_004"
    h "…You've been a great help to me. I intend to thank everyone, but I also had a question for you, Sir Familiar.{#ch5_11_v351}"
    $ show_sprites(("h 4 sad", "s 1 sad"))
    voice "ch5.11_s_094"
    s "What is it?{#ch5_11_v8729}"
    $ show_sprites(())
    $ dissolve_fx("h_hug_s", type="cg", hide=True)

    voice "ch5.11_h_005"
    h "Honestly, how much of that confession in the play did you mean?{#ch5_11_v352}"
    voice "ch5.11_s_095"
    s "Princess, that is…{#ch5_11_v8730}"
    voice "ch5.11_h_006"
    h "…You cannot say you want me to forget it.{#ch5_11_v353}"
    menu:
        "I meant it.{#ch5_11_c007}":
            jump ch5_11_date_henrietta_1130
        "I wasn't just acting.{#ch5_11_c008}":
            jump ch5_11_date_henrietta_1131
        "I do not know.":
            jump ch5_11_date_henrietta_1132

label ch5_11_date_henrietta_1130:
    voice "ch5.11_s_096"
    s "I meant it.{#ch5_11_v8731}"
    $ dissolve_fx("h_hug_s_2", type="cg")
    voice "ch5.11_h_007"
    h "…{#ch5_11_v354}"
    voice "ch5.11_s_097"
    s "…But I can't tell you how much. That's like asking me where I started lying.{#ch5_11_v8732}"
    voice "ch5.11_s_098"
    s "…I don't think I lied to you. Probably.{#ch5_11_v8733}"
    $ dissolve_fx("h_hug_s", type="cg")
    voice "ch5.11_h_008"
    h "…I see.{#ch5_11_v355}"
    jump ch5_11_date_henrietta_1133

label ch5_11_date_henrietta_1131:
    voice "ch5.11_s_099"
    s "I wasn't just acting.{#ch5_11_v8734}"
    $ dissolve_fx("h_hug_s_2", type="cg")
    voice "ch5.11_h_009"
    h "…{#ch5_11_v356}"
    voice "ch5.11_s_100"
    s "When I looked at you back then, I couldn't tell where Princess Noelle ended and you began.{#ch5_11_v8735}"
    voice "ch5.11_s_101"
    s "So my confession was both a line in the play and my own words.{#ch5_11_v8736}"
    $ dissolve_fx("h_hug_s", type="cg")
    voice "ch5.11_h_010"
    h "…I see.{#ch5_11_v357}"
    jump ch5_11_date_henrietta_1133

label ch5_11_date_henrietta_1132:
    voice "ch5.11_s_102"
    s "I do not know.{#ch5_11_v8737}"
    voice "ch5.11_s_103"
    s "We were both so caught up in the play at the time.{#ch5_11_v8738}"
    $ dissolve_fx("h_hug_s_2", type="cg")
    voice "ch5.11_h_011"
    h "…{#ch5_11_v358}"
    voice "ch5.11_s_104"
    s "But now that I've had time to think, I'd still make that same vow.{#ch5_11_v8739}"
    voice "ch5.11_s_105"
    s "Uh… With your permission, of course.{#ch5_11_v8740}"
    $ dissolve_fx("h_hug_s", type="cg")
    voice "ch5.11_h_012"
    h "I'll consider it.{#ch5_11_v359}"
    jump ch5_11_date_henrietta_1133

label ch5_11_date_henrietta_1133:
    voice "ch5.11_h_013"
    h "You've told me what I wanted to know. Now I can return to the castle with peace of mind.{#ch5_11_v360}"
    voice "ch5.11_s_106"
    s "Will I see you again?{#ch5_11_v8741}"
    voice "ch5.11_h_014"
    h "Yes. Though next time, it will be as your queen…{#ch5_11_v361}"
    voice "ch5.11_s_107"
    s "Understood.{#ch5_11_v8742}"
    $ show_sprites(())
    th "……… …… …{#dupmerge_0023}"
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    voice "ch5.11_h_015"
    h "I am returning to the castle, to the stage of politics, diplomacy, and war…{#ch5_11_v362}"
    voice "ch5.11_h_016"
    h "And there, unlike in the theater, every drop of blood spilled is real…{#ch5_11_v363}"
    voice "ch5.11_h_017"
    h "Founder, I pray you grant me good fortune…{#ch5_11_v364}"
    jump ch5_11_scene_343

label ch5_11_scene_343:
    # Маршруты подключены к портированным рутовым главам (2026-11-20).
    # Единая конечная точка — game_end (attention).
    if zero_route == 1:
        jump ch17
    elif zero_route == 2:
        jump ch13
    elif zero_route == 3:
        jump ch25
    elif zero_route == 4:
        jump ch21
    elif zero_route == 5:
        jump ch6
    else:
        jump ch10

label ch5_11_date_louise_1105:
    $ fade_fx("l_dress_sit", type="cg", new_music="t21")
    voice "ch5.11_s_029"
    s "Y-you look prettier than usual.{#ch5_11_v8638}"
    $ dissolve_fx("l_dress_sit_2", type="cg")
    voice "ch5.11_l_001"
    l "Really?{#ch5_11_v4740}"
    voice "ch5.11_s_030"
    s "What would be the point of lying?{#ch5_11_v8639}"
    jump ch5_11_date_louise_1108

label ch5_11_date_louise_1106:
    $ fade_fx("l_dress_sit", type="cg", new_music="t21")
    voice "ch5.11_s_031"
    s "Y-you look the same as always.{#ch5_11_v8640}"
    voice "ch5.11_l_002"
    l "Really?{#ch5_11_v4741}"
    voice "ch5.11_s_032"
    s "Of course. Just the same old Louise.{#ch5_11_v8641}"
    jump ch5_11_date_louise_1108

label ch5_11_date_louise_1107:
    $ fade_fx("l_dress_sit", type="cg", new_music="t21")
    voice "ch5.11_s_033"
    s "Does that dress fit you?{#ch5_11_v8642}"
    voice "ch5.11_l_003"
    l "What kind of question is that?{#ch5_11_v4742}"
    voice "ch5.11_s_034"
    s "N-no, I was just wondering about the dress.{#ch5_11_v8643}"
    voice "ch5.11_l_004"
    l "Just the dress? Really?{#ch5_11_v4743}"
    voice "ch5.11_s_035"
    s "Only the dress.{#ch5_11_v8644}"
    jump ch5_11_date_louise_1108

label ch5_11_date_louise_1108:
    $ dissolve_fx("l_dress_sit", type="cg")
    voice "ch5.11_l_005"
    l "Hmm. Then why won't you look at me?{#ch5_11_v4744}"
    voice "ch5.11_s_036"
    s "Because I'm embarrassed, obviously!{#ch5_11_v8645}"
    voice "ch5.11_l_006"
    l "Oh, you're embarrassed? How strange… Imagine that, Saito getting embarrassed!{#ch5_11_v4745}"
    voice "ch5.11_s_037"
    s "Y-you idiot. Come on, let's eat before it gets cold.{#ch5_11_v8646}"
    voice "ch5.11_l_007"
    l "Hehe. All right.{#ch5_11_v4746}"
    jump ch5_11_scene_343

label ch5_11_date_siesta_1110:
    $ dissolve_fx("si_watch", type="cg")
    voice "ch5.11_s_039"
    s "I want to go home.{#ch5_11_v8658}"
    voice "ch5.11_si_006"
    si "Home?{#ch5_11_v14275}"
    voice "ch5.11_s_040"
    s "Yeah. This meal brought back memories of home.{#ch5_11_v8659}"
    voice "ch5.11_si_007"
    si "I'm sorry.{#ch5_11_v14276}"
    voice "ch5.11_s_041"
    s "You've got nothing to apologize for, Siesta.{#ch5_11_v8660}"
    jump ch5_11_date_siesta_1113

label ch5_11_date_siesta_1111:
    $ dissolve_fx("si_watch", type="cg")
    voice "ch5.11_s_042"
    s "I could really go for a Hamburg steak.{#ch5_11_v8661}"
    voice "ch5.11_si_008"
    si "A Hamburg steak…?{#ch5_11_v14277}"
    voice "ch5.11_s_043"
    s "Yeah. Breadcrumbs, salt, ground meat, onions… You mix it all together, shape it into a patty and fry it.{#ch5_11_v8662}"
    voice "ch5.11_si_009"
    si "That sounds doable. Shall I make one next time?{#ch5_11_v14278}"
    voice "ch5.11_s_044"
    s "Really?{#ch5_11_v8663}"
    voice "ch5.11_si_010"
    si "Of course. You can count on it!{#ch5_11_v14279}"
    jump ch5_11_date_siesta_1113

label ch5_11_date_siesta_1112:
    $ dissolve_fx("si_watch", type="cg")
    voice "ch5.11_s_045"
    s "Got any more stories about our food?{#ch5_11_v8664}"
    voice "ch5.11_si_011"
    si "Well… I heard you eat black paper and raw fish.{#ch5_11_v14280}"
    voice "ch5.11_si_012"
    si "Anyway, I've heard you eat some very unusual things.{#ch5_11_v14281}"
    voice "ch5.11_s_046"
    s "I bet you'd be amazed if you ever visited my country, Siesta.{#ch5_11_v8665}"
    voice "ch5.11_si_013"
    si "I'd love to visit your country, Saito-san.{#ch5_11_v14282}"
    jump ch5_11_date_siesta_1113

label ch5_11_date_siesta_1113:
    $ dissolve_fx("si_watch", type="cg")
    voice "ch5.11_s_047"
    s "Thank you for the meal. It was delicious.{#ch5_11_v8666}"
    $ dissolve_fx("si_watch_2", type="cg")
    voice "ch5.11_si_014"
    si "Hehe… It was nothing.{#ch5_11_v14283}"
    jump ch5_11_scene_343

label ch5_11_date_kirche_1115:
    $ fade_fx("theatre_inside", new_music="t21")
    $ show_sprites(("k 2 sad", "s 3 angry"))
    voice "ch5.11_s_049"
    s "Stop! Stop, Kirche!{#ch5_11_v8704}"
    voice "ch5.11_k_007"
    k "…What's wrong, darling?{#ch5_11_v2808}"
    $ show_sprites(("k 2 sad", "s 3 sad"))
    voice "ch5.11_s_050"
    s "Um… That sort of thing…{#ch5_11_v8705}"
    voice "ch5.11_k_008"
    k "…Honestly! That's so like you, darling.{#ch5_11_v2809}"
    $ show_sprites(("k 2", "s 3 sad"))
    voice "ch5.11_k_015"
    k "Fine. I'll let you off this once.{#ch5_11_v2810}"
    jump ch5_11_date_kirche_1118

label ch5_11_date_kirche_1116:
    $ fade_fx("theatre_inside", new_music="t21")
    $ show_sprites(("k 2 sad", "s 3 sad"))
    voice "ch5.11_s_051"
    s "Y-yes.{#ch5_11_v8706}"
    voice "ch5.11_k_009"
    k "Really?{#ch5_11_v2811}"
    voice "ch5.11_s_052"
    s "Really…{#ch5_11_v8707}"
    $ show_sprites(("k 2", "s 3 sad"))
    voice "ch5.11_k_010"
    k "Okay, I get it. Fine, I'll let you off today."
    jump ch5_11_date_kirche_1118

label ch5_11_date_kirche_1117:
    $ fade_fx("theatre_inside", new_music="t21")
    $ show_sprites(("k 2 sad", "s 3 sad"))
    voice "ch5.11_s_053"
    s "No.{#ch5_11_v8708}"
    voice "ch5.11_k_011"
    k "…Darling.{#ch5_11_v2813}"
    th "Was I supposed to say yes after all?{#ch5_11_th_010}"
    $ show_sprites(("k 2", "s 3 sad"))
    voice "ch5.11_k_012"
    k "Okay, I get it. Fine, I'll let you off today."
    jump ch5_11_date_kirche_1118

label ch5_11_date_kirche_1118:
    $ show_sprites(("k 2", "s 3 sad"))
    voice "ch5.11_k_013"
    k "Still, I do dream of a love that consumes you, body and soul.{#ch5_11_v2815}"
    $ show_sprites(("k 2 shy", "s 3 sad"))
    voice "ch5.11_k_014"
    k "Don't you feel the same, darling?{#ch5_11_v2816}"
    jump ch5_11_scene_343
