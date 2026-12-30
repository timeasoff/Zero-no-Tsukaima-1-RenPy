# Харуна пробудилась
label ch1_6:
    $ fade_fx("si_room", new_music="t18", sprites=("ha 1 sad", "s 1"))

    voice "ch1.6_s_001"
    s "H-hey, where did you come from? What's your name?"

    voice "ch1.6_ha_001"
    unk_ha "Huh?!"

    voice "ch1.6_s_002"
    s "Are you from the same world as me? Are you Japanese too? Could you possibly be one of my classmates?"

    voice "ch1.6_ha_002"
    unk_ha "Ah, um, wait a moment…"
    
    voice "ch1.6_k_001"
    unk_k "Really, Darling! You can't just bombard a lady with questions like that."

    $ show_sprites(("ha 1 sad", "s 1 sad"))
    voice "ch1.6_s_003"
    s "Eh?{#e?}"

    $ show_sprites(("k 1 happy", "s 1 sad"))
    voice "ch1.6_k_002"
    k "Gently, now. A gentleman knows how to take the lead with a little grace."

    $ show_sprites(("k 1 happy", "s 3 sad"))
    voice "ch1.6_s_004"
    s "I-is that so? I'll be careful."

    $ show_sprites(("k 1 happy", "s 3 angry"))
    voice "ch1.6_s_005"
    s "Wait a second! Kirche, what are you doing here?"

    voice "ch1.6_k_003"
    k "Oh, please, I'm not the only one, you know. See?"

    voice "ch1.6_s_006"
    s "Eh?"

    $ show_sprites(("t 1", "m 1"),  anim_in="slide_right", anim_out="slide_right")
    t "…"

    voice "ch1.6_m_001"
    m "Umm… Ah, right, right. Looks like she's doing well now."

    $ show_sprites(("l 3 angry", "s 3 sad"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.6_l_001"
    l "What's everyone doing here this early in the morning?!"

    $ show_sprites(("k 1", "t 1"),  anim_in="slide_right", anim_out="slide_right")

    th "Kirche and Tabitha are in Louise's class. They both came here to study, Kirche from Germania and Tabitha from Gallia."

    $ show_sprites(("k 1"), mode="big", anim_in="slide_right", anim_out="slide_right")
    th "Kirche's specialty is fire magic. They call her Kirche the Ardent."
    th "She and Louise just can't get along. Something to do with their families or where they come from."
    $ show_sprites(("t 1"), mode="big", anim_in="slide_left", anim_out="slide_left")
    th "Tabitha's specialty is wind magic. They call her Tabitha the Snowstorm."
    th "She hardly says a word, and her face never gives a thing away. I can never tell what she's thinking. She and Kirche get along great, though…"
    
    $ show_sprites(("k 1", "t 1"))
    th "I can see why Kirche's here. She's curious about everything. But Tabitha? She's usually got her nose buried in a book."
    th "I wonder why they came here…"

    menu:
        "Ask Kirche":
            $ show_sprites(("k 1", "s 3 sad"))

            voice "ch1.6_s_007"
            s "Hey, Kirche. Why are you here?"

            voice "ch1.6_k_006"
            k "Oh, there's no particular reason, really."

            $ update_sympathy(10, char_key="kirche")
            $ tndl(-30)

            voice "ch1.6_k_007"
            k "I heard you and Louise were doing something amusing, so I just dropped by to see for myself."

            voice "ch1.6_s_013"
            s "Heard it…? From whom?"

            $ show_sprites(("k 1", "l 3 angry"))
            voice "ch1.6_l_006-3"
            l "Isn't it obvious? Right, Montmorency?"

            $ show_sprites(("k 1", "m 4 happy", "l 3 angry"), center_front=True)
            voice "ch1.6_m_002-3"
            m "…Ohohoho."

            $ show_sprites(("k 1", "l 3 angry"))
            voice "ch1.6_k_004-2"
            k "Now, now. I don't know the whole story, but it looks like you're having some fun here!"

            voice "ch1.6_l_007"
            l "There's nothing fun about it, really."

            $ show_sprites(("l 1"))

        "Ask Tabitha":
            $ show_sprites(("s 3 sad", "t 1"))
            voice "ch1.6_s_007-2"
            s "Hey, Tabitha. Why are you here?"

            voice "ch1.6_t_001"
            t "…I heard about it from Montmorency. Kirche brought me."

            $ update_sympathy(15, char_key="tabitha")
            $ tndl(-30)

            voice "ch1.6_s_010"
            s "Thank you for the clear answer."

            voice "ch1.6_t_002"
            t "…I am curious, though."

            voice "ch1.6_s_011"
            s "Oh, really?"

        "Ask Siesta":
            $ show_sprites(("si 1 sad", "s 3 sad"), anim_out="slide_right", anim_in="slide_right")
            voice "ch1.6_s_007-3"
            s "Hey, Siesta. Why are there so many people here?"

            voice "ch1.6_si_001"
            si "I-I don't know either."

            $ update_sympathy(10, char_key="siesta")
            $ tndl(-30)

            voice "ch1.6_s_012"
            s "Huh? They weren't here when you came to get us?"

            voice "ch1.6_si_002"
            si "That's right. I told Miss Montmorency, but I didn't say a word to anyone else…"

            $ show_sprites(("si 1 sad", "l 1 angry"))
            voice "ch1.6_l_006"
            l "That leaves only one explanation. Right, Montmorency?"

            $ show_sprites(("m 4 happy", "l 1 angry"))
            voice "ch1.6_m_002"
            m "…Hohoho."

            $ show_sprites(("k 1", "l 1 angry"))
            voice "ch1.6_k_004"
            k "Now, now. I don't know the whole story, but it looks like you're having some fun here!"

            voice "ch1.6_l_007-2"
            l "There's nothing fun about it, really."

            $ show_sprites(("t 1", "l 1 angry"))
            voice "ch1.6_t_002-2"
            t "…I am curious, though."

            $ show_sprites(("t 1", "s 3 sad"))
            voice "ch1.6_s_011-2"
            s "Oh, really?"

        "Ask Louise":
            $ show_sprites(("l 3 angry", "s 3 sad"), anim_out="slide_right", anim_in="slide_right")
            voice "ch1.6_s_007-4"
            s "Hey, Louise. Why are there so many people here?"

            voice "ch1.6_l_002"
            l "How should I know?! I got here at the same time you did!"

            voice "ch1.6_s_008"
            s "Yeah, fair enough. I just figured you were the only one who'd understand how frustrating this is."

            voice "ch1.6_l_003"
            l "Well, I suppose I do. But I know who's behind it."

            $ update_sympathy(10, char_key="louise")
            $ tndl(30)

            voice "ch1.6_s_009"
            s "Eh?{#e?}"

            $ show_sprites(("l 3 sad", "s 3 sad"))
            voice "ch1.6_l_004"
            l  "Siesta, it wasn't this crowded before you came to get us, was it?"

            $ show_sprites(("l 3 sad", "si 1 sad"))
            voice "ch1.6_si_002-2"
            si "That's right. I told Miss Montmorency, but I didn't say a word to anyone else…{#ps2_02_1482}"

            $ show_sprites(("l 3 angry", "si 1 sad"))
            voice "ch1.6_l_006-2"
            l "That leaves only one explanation. Right, Montmorency?"

            $ show_sprites(("l 3 angry", "m 4 happy"))
            voice "ch1.6_m_002-2"
            m "…Hohoho."

            $ show_sprites(("k 1", "t 1"), anim_out="slide_right", anim_in="slide_right")
            voice "ch1.6_k_005"
            k "Oh, what's the harm? We might even be able to help, depending on what's going on."

            t "…"

    $ show_sprites(("l 1"), anim_out="slide_right")
    voice "ch1.6_l_005"
    l "Oh, fine. I doubt any of you will leave no matter what I say."
    
    voice "ch1.6_l_008"
    l "What we need to find out is who this girl is."

    $ show_sprites(("l 1", "ha 1 sad"))
    voice "ch1.6_ha_003"
    unk_ha "Umm…? Excuse me, what on earth am I doing here…?"
    
    th "She looks lost. I can't blame her. She has no idea what's going on."
    
    $ show_sprites(("l 1", "s 1"))
    voice "ch1.6_s_014"
    s "Well, here's what happened. Yesterday, Louise and I found you unconscious on the outskirts of town and brought you here."
    
    voice "ch1.6_l_009"
    l "Siesta put you to bed, by the way, and Montmorency looked you over."
    
    $ show_sprites(("l 1", "ha 1 happy"))
    voice "ch1.6_ha_004"
    unk_ha "Oh, s-so that's how it was? My apologies, and thank you so much."
    
    $ show_sprites(("si 1", "ha 1 happy"))
    voice "ch1.6_si_003"
    si "Ah, no, I didn't really do anything…"
    
    $ show_sprites(("m 1", "ha 1 happy"))
    voice "ch1.6_m_003"
    m "You looked exhausted, so I told them to let you rest. That's all I did."
    
    $ show_sprites(("l 1", "ha 1 happy"))
    voice "ch1.6_l_010"
    l "Now, I’d like to ask you something. Where do you come from? What’s your name?"
    
    $ show_sprites(("l 1", "ha 1"))
    voice "ch1.6_ha_005"
    unk_ha "Y-yes. I'm Haruna… Haruna Takanagi."
    
    $ show_sprites(("s 1 happy", "ha 1"))
    voice "ch1.6_s_015"
    s "I knew it was you, Takanagi-san…"
    
    voice "ch1.6_ha_006"
    ha "You know me? Saito… Wait, are you Saito Hiraga-kun?"
    
    voice "ch1.6_s_016"
    s "Oh, it's me, Saito Hiraga. It's been a while, Takanagi-san."
    
    $ show_sprites(("s 1 happy", "ha 1 happy"))
    voice "ch1.6_ha_007"
    ha "I'm so glad to see you… Who'd have thought we'd meet here of all places?!"
    
    $ show_sprites(("l 1 angry", "ha 1 happy"))
    voice "ch1.6_l_011"
    l "I knew it! Saito did know you after all!"
    
    voice "ch1.6_ha_008"
    ha "Yes. Hiraga-kun and I were in the same class. I was the class rep."
    
    voice "ch1.6_l_012"
    l "Well, never mind. So, how did you get here?"
    
    $ show_sprites(("l 1 angry", "ha 1 sad"))
    voice "ch1.6_ha_009"
    ha "How…? Well, one day I was just going about my business when something like a round mirror appeared right in front of me…"
    
    voice "ch1.6_ha_010"
    ha "I think I ended up in this world the moment I touched it."
    
    th "A round mirror… Just like when I came here."
    
    voice "ch1.6_ha_011"
    ha "I had no idea where I was or what to do. A woman I'd never met happened to come by and help me, but…"
    
    voice "ch1.6_l_013"
    l "But…?"
    
    voice "ch1.6_ha_012"
    ha "I was locked in a room and left there…"
    
    $ show_sprites(("l 1 sad", "ha 1 sad"))
    voice "ch1.6_l_014"
    l "Oh? That sounds rather sinister."
    
    $ show_sprites(("k 1 sad", "ha 1 sad"))
    voice "ch1.6_k_008"
    k "You'd think that woman was the mage who summoned her. I'm not so sure, though."
    
    voice "ch1.6_ha_013"
    ha "They kept me locked up until I finally got a chance to slip out. But…"
    
    $ show_sprites(("l 1", "ha 1 sad"))
    voice "ch1.6_l_015"
    l "You didn't know anyone and had nowhere to go, so you wandered around until you collapsed. Is that what happened?"
    
    voice "ch1.6_ha_014"
    ha "Y-yes."
    
    $ show_sprites(("l 1", "si 1"))
    voice "ch1.6_si_004"
    si "And that's when you two came to her rescue. She really was lucky!"
    
    #! перекрывает морду сиесты. надо в рамки впихать cg изображения
    $ fade_fx("ha_hug", new_music="t29", type="cg")
    pause(0.2)
    $ shake_fx("ha_hug", type="cg")
    pause(0.2)

    voice "ch1.6_ha_015"
    ha "Oh… Hiraga-kun!"
    
    voice "ch1.6_s_017"
    s "Whoa!?"
    
    $ dissolve_fx("ha_hug_2", duration=1, type="cg")
    voice "ch1.6_si_005"
    si "Wah!?"
    
    $ dissolve_fx("ha_hug_3", duration=1, type="cg")
    #! скорее всего реплика другая от уровня симпатии 
    #! использовать ch1.6_l_016_2
    voice "ch1.6_l_016"
    l "W-what are you doing throwing your arms around my familiar?! Let go of him!"
    
    voice "ch1.6_ha_016"
    ha "A familiar? What exactly is a 'familiar'? Hiraga-kun is a perfectly normal human being!"
    
    voice "ch1.6_ha_017"
    ha "To call him a familiar like that… Who do you think you are?!"
    
    $ fade_fx("si_room", new_music="t27", sprites=("l 3 angry", "ha 4 angry"))
    voice "ch1.6_l_017"
    l "Urgh!"

    $ show_sprites(("k 1 sad", "ha 4 angry"))
    voice "ch1.6_k_009"
    k "Well, who'd ever guess a human could be someone's familiar?"
    
    $ show_sprites(("l 3 angry", "ha 4 angry"))
    voice "ch1.6_l_018"
    l "Stay out of this!"
    
    $ show_sprites(("l 3", "ha 4 angry"))
    voice "ch1.6_l_019"
    l "Well, it's a very, very unusual case, but… I cast a spell to summon a familiar, and Saito appeared. Then we made a contract."
    
    voice "ch1.6_l_020"
    l "So Saito may be human, but he's still my familiar. See the mark on his left hand?"
    
    $ show_sprites(("l 3", "ha 4"))
    voice "ch1.6_ha_018"
    ha "…That much I understand."
    
    $ show_sprites(("l 3", "ha 1 angry"))
    voice "ch1.6_ha_019"
    ha "I understand, but that doesn't give you the right to stop me from hugging Hiraga-kun!"
    
    $ show_sprites(("l 3 angry", "ha 1 angry"))
    voice "ch1.6_l_021"
    l "What did you just say?!{#ver2}"
    
    voice "ch1.6_ha_020"
    ha "Hiraga-kun is the first and only familiar face I've seen since I got here! What's wrong with being glad to see him again?!"
    
    $ show_sprites(("l 3 sad", "ha 1 angry"))
    voice "ch1.6_l_022"
    l "N-nothing! It's just… do you have to show it quite like that?"
    
    voice "ch1.6_ha_021"
    ha "What's wrong with a hug? Someone hugs your familiar and you get this upset? That's just strange!"
    
    $ show_sprites(("l 3 sad", "ha 1 happy"))
    voice "ch1.6_ha_022"
    ha "Also, feel free to call me Haruna, Hiraga-kun."

    $ show_sprites(("s 3 happy", "ha 1 happy"))
    voice "ch1.6_s_018"
    s "Ah, yeah… Haruna, huh…"

    $ show_sprites(("l 3 angry", "ha 1 happy"))
    voice "ch1.6_l_023"
    l "Wha—?!"

    $ show_sprites(("k 1 happy", "ha 1 happy"))
    voice "ch1.6_k_010"
    k "She's got a point. Anyone can give Darling a hug, right?"

    $ fade_fx("k_hug", new_music="t29", type="cg")
    pause(0.2)
    $ shake_fx("k_hug", type="cg")
    pause(0.2)

    voice "ch1.6_s_019"
    s "Huh?!{#var2}"

    voice "ch1.6_k_011"
    k "See? Just like this."
    
    voice "ch1.6_l_024"
    l "W-w-what the—?!"

    voice "ch1.6_si_006"
    si "I-I'm not about to be outdone!"
    
    #! сцена не помещается нужно сделать виньетку и уменьшить размер через bg_border
    $ dissolve_fx("butterbrot", duration=1, type="cg")
    pause(0.2)
    $ shake_fx("butterbrot", type="cg")
    pause(0.2)

    voice "ch1.6_s_020"
    s "Ohaa!?"

    th "Wh-what's going on?! Something soft and warm on every side… This is… This is…!"
    
    voice "ch1.6_t_003"
    t "…Hell on earth."

    voice "ch1.6_s_021"
    s "Ah! Tabitha, when did you sneak off into that corner?!"

    voice "ch1.6_l_025"
    l "…Saito. Please, step away from those women immediately."

    voice "ch1.6_s_022"
    s "Get away from them…?"
    
    menu:
        "Yeah.{#v2}":
            voice "ch1.6_s_023"
            s "Yes, right away."
            $ tndl(30)

            voice "ch1.6_ha_023"
            ha "No! I've only just found Hiraga-kun again…!"

            $ shake_fx("butterbrot", sound=None, type="cg")
            $ update_sympathy(-10, char_key="haruna")

            voice "ch1.6_si_007"
            si "If I let go now, I lose!"

            $ shake_fx("butterbrot", sound=None, type="cg")
            $ update_sympathy(-10, char_key="siesta")

            voice "ch1.6_k_012"
            k "Ohoho! Go on, pull away if you can! Come on, then!"

            $ shake_fx("butterbrot", sound=None, type="cg")
            $ update_sympathy(-10, char_key="kirche")

            voice "ch1.6_s_024"
            s "Whoa! It's like I'm buried up to my face in marshmallows, and they won't let go!"

            $ fade_fx("ready_to_blow", type="cg")
            voice "ch1.6_l_027"
            l "Heh… Heh heh heh… I see. So you're not even going to pretend you're sorry, Saito?"

        "Nope.":
            voice "ch1.6_s_025"
            s "No, that is impossible, Master."
            
            voice "ch1.6_l_026"
            l "What did you just say?!{#ver3}"
            $ tndl(-30)

            voice "ch1.6_s_026"
            s "No, look closely! I can't move a muscle, even if I wanted to get away!"

            voice "ch1.6_ha_024"
            ha "Hiraga-kun…!"
            $ update_sympathy(10, char_key="haruna")

            voice "ch1.6_si_008"
            si "Saito-san!"
            $ update_sympathy(10, char_key="siesta")

            voice "ch1.6_k_013"
            k "You lose, Vallière. There's no room left for you to squeeze in and hug him now."
            $ update_sympathy(10, char_key="kirche")

            $ fade_fx("ready_to_blow", type="cg")
            voice "ch1.6_l_027-2"
            l "Heh… Heh heh heh… I see. So you're determined to stay right where you are, Saito?"

            voice "ch1.6_s_027"
            s "I'm trying to get away! They're the ones who won't let go!"

    voice "ch1.6_l_028"
    l "Fine! Then I'll pry you loose myself!"
    
    voice "ch1.6_s_028"
    s  "W-wait a minute! If you use magic in a place like this…!"

    voice "ch1.6_l_029"
    l "Enough excuses!"
    $ flash_fx("white", duration=1)
    pause(0.5)
    # Взрыв
    play sound sfx_0095
    pause(1)

    voice "ch1.6_s_029"
    s "Gwaaah!"

    $ flash_fx("sky", type="cg")
    hide white

    voice "ch1.6_t_004"
    t "The damage is extensive…"

    jump ch1_7
    return