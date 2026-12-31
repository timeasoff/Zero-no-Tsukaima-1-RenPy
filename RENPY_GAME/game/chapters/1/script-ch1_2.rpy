# siesta's room night
label ch1_2:
    call overlay_screen("yard_night", "Tristain Academy of Magic", ps2_location=True) from _call_overlay_screen_6
    $ fade_fx("ha_sick", new_music="t28", type="cg")

    th "In the end, Siesta agreed to hide the girl we'd brought back in her room."
    th "Since calling a doctor was out of the question, we decided to have Montmorency examine her."

    $ fade_fx("si_room_night", sprites=("m 1", "s 1"))
    pause(0.2)

    voice "ch1.2_s_001"
    s "Hey, how'd it go? Is she hurt anywhere? Any signs of illness? Nothing… serious, right?"

    voice "ch1.2_m_001"
    m "Calm down, Saito. I gave her a quick checkup and couldn't find anything wrong. I think she's just worn out."

    voice "ch1.2_m_002"
    m "Why don't we just let her sleep?"

    voice "ch1.2_s_002"
    s "I see… That's a relief. Thanks, Monmon."

    $ show_sprites(("m 1 angry", "s 1"))
    voice "ch1.2_m_003"
    m "My name is Montmorency! How many times have I told you not to shorten it like that?"

    $ show_sprites(("m 1"), mode="big")

    th "Montmorency is Louise's classmate. She specializes in water magic. Her nickname is \"Montmorency the Fragrance.\""
    th "I call her Monmon, but she doesn't seem too fond of the nickname."

    $ show_sprites(("m 1", "s 1 sad"))

    voice "ch1.2_s_003"
    s "Ah, yeah. But seriously, thanks."

    voice "ch1.2_m_004"
    m "You're welcome. It's not like I'm under any obligation to do this, but I simply can't abandon someone who's sick."

    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch1.2_l_001"
    l "Oh, and Siesta… I'm sorry we brought a sick girl into your room without any warning."

    $ show_sprites(("l 1", "si 1"))

    voice "ch1.2_si_01"
    si "Oh, it's quite all right. Please don't worry, Miss Vallière. Someone needed our help, after all."

    $ show_sprites(("si 1"), mode="big")
    
    th "Siesta works as a maid at the Academy. She's taken a liking to me because we're both commoners."
    th "She's kind, great at cooking… I wish my master would take a page out of her book."

    $ show_sprites(("l 1", "si 1"))
    $ show_sprites(("l 1", "si 4 shy"))

    voice "ch1.2_si_02"
    si "Besides… Saito-san asked me to."

    $ show_sprites(("l 1 angry", "si 4 shy"))
    voice "ch1.2_l_002"
    l "…I see."

    $ show_sprites(("l 1 angry", "m 1 sad"))
    voice "ch1.2_m_005"
    m "But this girl… I've never seen her at the Academy. Where on earth did you pick up this commoner?"

    $ show_sprites(("l 1", "m 1 sad"))
    voice "ch1.2_l_003"
    l "Eh?{#ps2_02_771}"
    
    $ show_sprites(("l 1", "m 1 angry"))
    voice "ch1.2_m_006"
    m "Don't give me that 'eh.' I know practically every commoner who works at the Academy by sight."
    voice "ch1.2_m_007"
    m "So, Saito… Where exactly did you find her?"

    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch1.2_s_004"
    s "Uh, um…"

    $ result = None
    menu:
        "Let Louise explain":
            $ show_sprites(("l 1", "s 3 happy"))
            voice "ch1.2_s_005"
            s "Um… How did it happen again, Louise?"

            $ show_sprites(("l 3", "s 3 happy"))
            voice "ch1.2_l_004"
            l "Um, oh, r-right! I met her in town today. Apparently she's a commoner from back home."

            $ update_sympathy(10)
            $ tndl(30)

            voice "ch1.2_l_005"
            l "She said her purse was stolen on the way and she had nowhere to go, so I thought I'd take her in for a while."

            $ show_sprites(("m 4 sad", "s 3 happy"))

            voice "ch1.2_m_008"
            m "Hmm… Well, she certainly does look terribly exhausted. If that's the case, I suppose it can't be helped."

            th "Nice one, Louise!"

        "Let Siesta explain":
            $ show_sprites(("l 1", "s 3 sad"))
            voice "ch1.2_s_006"
            s "Um… How did it happen again, Siesta?"

            $ show_sprites(("si 1 angry", "s 3 sad"))
            voice "ch1.2_si_03"
            si "Um, y-yes, that's right! She's a distant relative from my home village."

            $ update_sympathy(10, char_key="siesta")
            $ show_sprites(("si 1", "s 3 sad"))
            voice "ch1.2_si_04"
            si "She ran away from home, so I figured I'd let her stay for a few days."


            $ show_sprites(("m 4 angry", "s 3 sad"))
            voice "ch1.2_m_016"
            m "Hmm… Well, you do have the same eyes, for one thing. If she's family, I suppose it can't be helped."

            $ show_sprites(("m 4 angry", "s 3 happy"))

            th "Thank you, Siesta!"

        "Try to cover it up yourself":
            $ show_sprites(("l 1", "s 3 sad"))
            voice "ch1.2_s_007"
            s "Um, um, y-yeah, that's right! I ran into her in town, and she looked like she was going through a lot, so I just brought her along!"

            $ tndl(-30)

            $ show_sprites(("m 1 sad", "s 3 sad"))
            voice "ch1.2_m_014"
            m "Is that so? Still, you can't just bring a commoner here out of the blue. It's simply not done."

            $ show_sprites(("m 1 sad", "s 3 happy"))
            voice "ch1.2_s_011"
            s "Hahaha. I'm such a naughty boy, huh…"

            $ show_sprites(("m 4 sad", "s 3 happy"))
            voice "ch1.2_m_015"
            m "…Well, if you say so. I'll let it slide."


    voice "ch1.2_m_009"
    m "For now, just let her get some rest. I doubt her condition will change anytime soon, but let me know if anything happens."

    $ show_sprites(("m 4 sad", "s 1"))

    voice "ch1.2_s_008"
    s "Yeah. I owe you one, Monmon."

    $ show_sprites(("m 1 angry", "s 1"))
    voice "ch1.2_m_010"
    m "I told you, it's Montmorency!"

    $ show_sprites(("m 1", "s 1"))
    voice "ch1.2_s_009"
    s "So… I have a favor to ask."

    voice "ch1.2_m_011"
    m "What is it?"

    $ show_sprites(("m 1", "s 3 sad"))
    voice "ch1.2_s_010"
    s "I'd like you to keep this between us. Don't tell anyone else at the Academy about her."

    $ show_sprites(("m 1 angry", "s 3 sad"))
    voice "ch1.2_m_012"
    m "A secret? Why should I have to promise you anything?!"

    $ show_sprites(("m 1 angry", "l 3 sad"))
    voice "ch1.2_l_006"
    l "Montmorency, I'm asking you too… could you please keep this a secret?"

    $ show_sprites(("m 1", "l 3 sad"))

    voice "ch1.2_m_013"
    m "…Well, fine. I'll keep your secret. Now then, I'm heading back to my room."

    $ show_sprites((None, "l 3 sad"))
    window hide
    play sound sfx_0057
    pause(1)
    $ ps2_wait_se0()
    play sound sfx_0056
    pause(1)
    $ show_sprites(("si 1", "l 3 sad"))
    voice "ch1.2_si_05"
    si "What a relief, Saito-san, Miss Vallière!"

    $ show_sprites(("si 1", "s 3"))
    voice "ch1.2_s_012"
    s "Well, at least her life isn't in danger, right? That's a relief."

    th "But is it really Takanagi-san? If it is… how did she get here?"
    th "Well, once she wakes up, I'll be able to figure everything out…"

    $ show_sprites(("l 1 sad", "s 3"))
    voice "ch1.2_l_007"
    l "Now we just have to hope she wakes up… I wonder what we should do?"

    $ show_sprites(("si 1", "s 3"))
    voice "ch1.2_si_06"
    si "I'll stay here and look after her. You two should get some rest now."

    voice "ch1.2_s_013"
    s "You will? Sorry to put you to so much trouble, Siesta."

    $ show_sprites(("l 1 sad", "s 3"))
    voice "ch1.2_l_008"
    l "I'm sorry Saito's made so much extra work for you. We're counting on you."

    $ show_sprites(("si 4 shy", "s 3"))
    voice "ch1.2_si_07"
    si "It's really no trouble at all. I'm just glad I can be of help to Saito-san."

    $ show_sprites(("si 4 shy", "s 3 shy"))
    voice "ch1.2_s_014"
    s "Huh? Ah, th-thanks…"

    $ show_sprites(("l 1 angry", "s 3 shy"))
    voice "ch1.2_l_009"
    l "Come on, Saito! Since Siesta's kindly offered to stay, let's go back to our room!"

    ## тряска и персонажи исчезают
    $ hit_fx(sound=None)
    $ show_sprites(None, anim="slide_right") 

    voice "ch1.2_s_015"
    s "Hey, wait! Don't pull me so hard! Ow, ow, ow! I said it hurts!"

    jump ch1_3
    return
        


