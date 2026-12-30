# hallway night
label ch1_3:
    $ fade_fx("sky_night", new_music="t19", type="cg")
    th "Phew… what a crazy day…"
    $ fade_fx("hallway_night")

    $ show_sprites(("s 3 sad"))
    th "Maybe I should go somewhere before going to bed?"

    $ sprite_choice([
        {"char": "siesta",      "text": "Siesta's Room", "target": "si_room_ch1_3"},
        {"char": "louise",      "text": "Louise's Room", "target": "l_room_ch1_3"},
        {"char": "montmorency", "text": "Hallway",       "target": "hallway_ch1_3"},
    ])

    jump ch1_4
    return


label si_room_ch1_3:
    $ fade_fx("hallway_night", new_music="t6", sprites=("s 1"))
    
    play sound sfx_0082
    $ ps2_wait_se0()
    voice "ch1.3_si_001"
    si "Yes?"

    voice "ch1.3_s_019"
    s "Ah, Siesta? It's me… mind if I come in?"

    voice "ch1.3_si_002"
    si "Ah, Saito-san? Please, come in."

    call open_door("right", "si_room_night") from _call_open_door_1

    $ show_sprites(("si 1", "s 1"), anim="slide_right")
    voice "ch1.3_si_003"
    si "Is something wrong, Saito-san? Did you forget something?"

    voice "ch1.3_s_020"
    s "No, nothing like that…"

    $ show_sprites(("si 1", "s 3"))
    voice "ch1.3_s_021"
    s "I just wanted to drop by one last time before bed, that's all. Hope I'm not bothering you?"

    $ show_sprites(("si 4 shy", "s 3"))
    voice "ch1.3_si_004"
    si "Oh, no, you're not bothering me at all! I… well, I'm actually very glad you're here."

    $ update_sympathy(20, char_key="siesta")
    
    voice "ch1.3_s_022"
    s "R-really? Still, I'm sorry we brought a sick girl in here without warning."

    $ show_sprites(("si 1", "s 3"))
    voice "ch1.3_si_005"
    si "No, please don't worry about that. We help each other out in times of need. Besides, I'm worried too, since she still hasn't woken up."

    voice "ch1.3_si_006"
    si "I'll look after her whenever I get a break from work. You can rest easy, Saito-san."

    $ show_sprites(("si 1", "s 1"))
    voice "ch1.3_s_023"
    s "Got it. Thank you, Siesta."

    voice "ch1.3_si_007"
    si "Oh, really, how many times do I have to tell you? Please don't worry about it."

    voice "ch1.3_s_024"
    s "Yeah. But I just really felt like I had to thank you, you know?"

    $ show_sprites(("si 1 happy", "s 1"))
    voice "ch1.3_si_008"
    si "…Hehe."

    $ show_sprites(("si 1", "s 1"))
    voice "ch1.3_si_009"
    si "But… Have you noticed, Saito-san? Her hair and skin are the same color as ours."
    
    voice "ch1.3_s_025"
    s "Yeah…{#ellip_016_a}"

    voice "ch1.3_si_010"
    si "It's just a thought, but… could she be from the same country as you and my great-grandfather, Saito-san?"

    voice "ch1.3_s_026"
    s "Let's see…"

    menu:
        "You might be right.":
            voice "ch1.3_s_027"
            s "You might be right. We won't know for sure until we ask her, though."

            voice "ch1.3_si_011"
            si "I see… She's from your country, Saito-san… No wonder you're so curious about her."

            $ update_sympathy(10, char_key="siesta")
            $ tndl(-30)

            $ show_sprites(("si 1", "s 3 sad"))
            voice "ch1.3_s_028"
            s "Eh? W-well, yeah."

            voice "ch1.3_s_029"
            s "But right now, I have no idea what's going on at all."

            voice "ch1.3_si_012"
            si "I suppose so."
        #neutral
        "I don't really know.{#var2}":
            voice "ch1.3_s_036"
            s "Hard to say. I'm not sure myself."

            $ show_sprites(("si 1 sad", "s 1"))
            voice "ch1.3_si_019"
            si "Is that so?"

            $ update_sympathy(-10, char_key="siesta")
            $ tndl(30)

            $ show_sprites(("si 1 sad", "s 3 sad"))
            voice "ch1.3_s_037"
            s "Or she might be like you, Siesta. Maybe her father or grandfather came from my country. We'll have to ask her."

            $ show_sprites(("si 1", "s 3 sad"))
            voice "ch1.3_si_020"
            si "Ah, you're right."


        "Maybe it's just a coincidence.":
            $ show_sprites(("si 1", "s 3 sad"))
            voice "ch1.3_s_035"
            s "Maybe it's just a coincidence. There can't be that many people who've been through what I have."

            voice "ch1.3_si_018"
            si "I suppose so."
    voice "ch1.3_si_013"
    si "But her hair, her complexion… And those clothes are from your country, Saito-san…"

    $ show_sprites(("si 1 sad", "s 3 sad"))
    voice "ch1.3_si_014"
    si "…Isn't that a little too much to put down to chance?"

    $ show_sprites(("si 1 sad", "s 1"))
    voice "ch1.3_s_030"
    s "Yeah. Maybe. But I don't want to get my hopes up just to be let down."

    voice "ch1.3_si_015"
    si "I thought so… You do want to believe it, don't you?"

    voice "ch1.3_s_031"
    s "W-well, I guess. It could be the lead I need to get back to my own world."

    voice "ch1.3_si_016"
    si "…The world you came from…"

    
    $ show_sprites(("si 1 sad", "s 3 sad"))
    voice "ch1.3_s_032"
    s "Oh, shoot! Is it that late already?"

    $ show_sprites(("si 1 sad", "s 3"))
    voice "ch1.3_s_033"
    s "Sorry for showing up so late. Anyway, see you tomorrow."

    $ show_sprites(("si 1", "s 3"))
    voice "ch1.3_si_017"
    si "Ah, right. Good night, Saito-san."

    voice "ch1.3_s_034"
    s "Good night, Siesta."

    play sound sfx_0057
    $ ps2_wait_se0()
    play sound sfx_0056
    stop se1
    stop music fadeout 1.0
    call open_door("left", scripted_audio=True) from _call_open_door_2

    return
label l_room_ch1_3:
    $ fade_fx("louise_room_night", new_music="t5")

    $ show_sprites(("s 1"))
    voice "ch1.3_s_038"
    s "Whew… What a day."

    $ show_sprites(("l 1 angry", "s 1"))
    $ update_sympathy(20)

    voice "ch1.3_l_001"
    l "What do you mean, 'what a day'? You can rest when you've finished your work!"
    
    $ show_sprites(("l 1 angry", "s 3 angry"))
    voice "ch1.3_s_039"
    s "What?! Give me a break, honey!"

    voice "ch1.3_l_002"
    l "Who are you calling honey?!"

    voice "ch1.3_l_003"
    l "Did you do the laundry? Clean the room? Put away everything we bought?"

    $ show_sprites(("l 1 angry", "s 1 angry"))
    voice "ch1.3_s_040"
    s "Ah, geez, don't dump it all on me at once! I can't possibly finish that many chores in one go."

    $ show_sprites(("l 3 angry", "s 1 angry"))
    voice "ch1.3_l_004"
    l "Then stop talking and get to work! No rest until you're done!"

    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch1.3_s_041"
    s "Huh?{#eee}"

    voice "ch1.3_l_005" 
    l "Any complaints?!"

    $ show_sprites(("l 3 angry", "s 1 sad"))
    voice "ch1.3_s_042"
    s "…Alright, alright."

    $ show_sprites(("l 1 sad", "s 1 sad"))
    voice "ch1.3_l_006"
    l "…"

    voice "ch1.3_s_043"
    s "…Louise? What's wrong?"

    voice "ch1.3_l_007"
    l "Um… Listen, I… I wanted to ask you something, if that's okay?"

    $ show_sprites(("l 1 sad", "s 1"))
    voice "ch1.3_s_044"
    s "What is it?{#ps2_02_3800}"

    voice "ch1.3_l_008"
    l "Saito… Do you… want to go back home? To your world?"

    $ show_sprites(("l 1 sad", "s 3 sad"))
    voice "ch1.3_s_056"
    s "Huh…?"

    menu:
        "Yeah, I want to go back.":
            $ show_sprites(("l 1 sad", "s 3"))
            voice "ch1.3_s_045"
            s "Yeah, I do. I don't know when, but I'm going back for sure. That's what I'm working toward right now."

            voice "ch1.3_l_009"
            l "…Right. Of course you do… I thought as much."

            $ show_sprites(("l 1 sad", "s 1"))
            voice "ch1.3_s_046"
            s "Why do you ask?"

            voice "ch1.3_l_010"
            l "It's nothing!"

        "I don't really know.":
            voice "ch1.3_s_053"
            s "Right now, I'm not sure. Of course part of me wants to go home, but…"

            voice "ch1.3_l_017"
            l "But?"

            $ show_sprites(("l 1 sad", "s 3 happy"))
            voice "ch1.3_s_054"
            s "Looks like I've got things I need to do in this world now, too."

            $ show_sprites(("l 1 sad", "s 1"))
            voice "ch1.3_s_055"
            s "Honestly, I don't know if I can just walk away from all that and go home."

            $ show_sprites(("l 1", "s 1"))
            voice "ch1.3_l_018"
            l "Hmm-m…"

            $update_sympathy(10)
            $ tndl(30)


        "I've already forgotten about my world.":
            $ show_sprites(("l 1 sad", "s 1"))
            voice "ch1.3_s_049"
            s "I've forgotten all about my old world. This is home now."

            $ show_sprites(("l 3 sad", "s 1"))
            voice "ch1.3_l_013"
            l "…Liar.{#ellip_020_a}"

            $update_sympathy(-10)
            $ tndl(-30)
            $ show_sprites(("l 3 sad", "s 3 angry"))
            voice "ch1.3_s_050"
            s "Hey, what's this all about? First you spring that question on me, then you call me a liar?"

            voice "ch1.3_l_014"
            l "Of course you're lying! There's no way you don't want to go home."
            $ show_sprites(("l 3 sad", "s 3 sad"))
            voice "ch1.3_s_051"
            s "…That is, well…"

            voice "ch1.3_l_015"
            l "You shouldn't tell such transparent lies. You realize how disrespectful that is, right?"

            $ show_sprites(("l 3 sad", "s 1 sad"))
            voice "ch1.3_s_052"
            s "…Sorry."

            $ show_sprites(("l 1", "s 1 sad"))
            voice "ch1.3_l_016"
            l "Just forget it."

    $ show_sprites(("l 3", "s 1"))
    voice "ch1.3_l_011"
    l "Now then! You've still got work to do, so hop to it!"

    $ show_sprites(("l 3", "s 1 angry"))
    voice "ch1.3_s_047"
    s "H-hey! Then quit distracting me!"

    $ show_sprites(("l 3 angry", "s 1 angry"))
    voice "ch1.3_l_012"
    l "Shut up, shut up! Hurry up and do your work!"

    $ show_sprites(("l 3 angry", "s 3"))
    voice "ch1.3_s_048"
    s "Yeah, yeah."

    $ show_sprites(None, anim="slide_right") 

    return
label hallway_ch1_3:
    $ fade_fx("hallway_down_night", new_music="t28")
    $ show_sprites(("m 1"))
    voice "ch1.3_m_001"
    m "Oh? What are you doing in a place like this?"

    $ show_sprites(("m 1", "s 1"))
    voice "ch1.3_s_001"
    s "Huh? Montmo… rency."

    $ show_sprites(("m 1 angry", "s 1"))
    voice "ch1.3_m_002"
    m "That awkward pause just now is bugging me a little, but… whatever. What are you doing here at this hour? You're going to have Louise kicking up a fuss again."

    voice "ch1.3_s_002"
    s "Hmm, well, I just thought I'd take a stroll around here, that's all."

    $ show_sprites(("m 1", "s 1"))    
    voice "ch1.3_m_003"
    m "Hmm-m…"

    $ show_sprites(("m 1", "s 1 happy"))
    voice "ch1.3_s_003"
    s "Anyway, thanks a lot for earlier."

    voice "ch1.3_m_004"
    m "It's no big deal. You don't need to be so grateful, you know."

    voice "ch1.3_m_005"
    m "Commoner or noble, I'd never abandon someone who's sick."

    $ show_sprites(("m 1", "s 1"))
    voice "ch1.3_s_004"
    s "Yeah, well, that's true, but…"

    $ show_sprites(("m 1 happy", "s 1"))
    voice "ch1.3_m_006"
    m "Oh, really now…?"

    $ show_sprites(("m 1 happy", "s 3 sad"))
    voice "ch1.3_s_005"
    s "W-what…? What's with that look? You seem awfully pleased about something."

    voice "ch1.3_m_007"
    m "Saito… Have you fallen for that girl, by any chance?"

    $ show_sprites(("m 1 happy", "s 3 shy"))
    voice "ch1.3_s_006"
    s "Eh!?"

    menu:
        "N-no way!":
            voice "ch1.3_s_007"
            s "N-no way! You can't be serious!"

            $ show_sprites(("m 1 sad", "s 3 shy"))
            voice "ch1.3_m_014"
            m "Oh my? Am I wrong? My instincts are usually pretty good, though… Or maybe you have a crush on Louise?"

            $ tndl(30)
            $ show_sprites(("m 1 sad", "s 3 sad"))
            voice "ch1.3_s_014"
            s "N-no, I'm telling you, that's not it! And it's not like that with Louise either, I swear!"

            $ show_sprites(("m 4", "s 3 sad"))
            voice "ch1.3_m_015"
            m "Oh my? Then… that maid?"

            $ show_sprites(("m 4", "s 1 angry"))
            voice "ch1.3_s_015"
            s "Not. Her. Either!"

        "Why do you think that?":
            $ show_sprites(("m 1 happy", "s 3 sad"))
            voice "ch1.3_s_016"
            s "What makes you think that? I happened to find her lying on the road and helped her, that's all!"

            $ show_sprites(("m 1 sad", "s 3 sad"))
            voice "ch1.3_m_016"
            m "Oh, was it really an accident? Maybe you two staged the whole thing to sneak her into the Academy…?"

            voice "ch1.3_s_017"
            s "Why would I go through all that trouble? Besides, Louise would be totally against it, right?"

            $ show_sprites(("m 4 sad", "s 3 sad"))
            voice "ch1.3_m_017"
            m "Hmmm?"

            $ show_sprites(("m 4 sad", "s 1 angry"))
            voice "ch1.3_s_018"
            s "Just believe me!"

        "How did you know!?{#var1}":
            voice "ch1.3_s_008"
            s "How did you know!?{#var1}"

            $ show_sprites(("m 1 shy", "s 3 shy"))
            voice "ch1.3_m_008"
            m "Oh, so I was right? I was just fishing…"
            $ tndl(-30)

            $ show_sprites(("m 1 shy", "s 3"))
            voice "ch1.3_s_009"
            s "No, no, it's just a joke. We just met today, so there's no way that's true, right?"

            $ show_sprites(("m 4", "s 3"))
            voice "ch1.3_m_009"
            m "My, my, my. I wonder if that's really true?"

            $ show_sprites(("m 4", "s 1 angry"))
            voice "ch1.3_s_010"
            s "That's right. There's nothing between us."

    $ show_sprites(("m 4 happy", "s 1 angry"))
    voice "ch1.3_m_010"
    m "Hmph. Well, I think I'll let it slide for today."

    $ show_sprites(("m 4 happy", "s 3 sad"))
    voice "ch1.3_s_011"
    s "It's the 'for today' part that scares me…"

    $ show_sprites(("m 1", "s 3 sad"))
    voice "ch1.3_m_011"
    m "Don't sweat the small stuff. I know it's hard to believe, but I can keep a secret, you know?"

    voice "ch1.3_m_012"
    m "I'll keep quiet about that girl, too. You can rest assured of that."

    $ show_sprites(("m 1", "s 1 sad"))
    voice "ch1.3_s_012"
    s "I'm trusting you here! Please, don't let me down!"

    voice "ch1.3_m_013"
    m "Alright, alright. Well then, I'm heading back to my room. Good night, sleep well."

    $ show_sprites(("s 3 sad"))
    voice "ch1.3_s_013"
    s "Phew, what a relief. But… I wonder if it's really going to be okay…"
                
    return
