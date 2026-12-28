# комната луизы. ОБЩИЙ СБОР!
label ch1_9:
    $ fade_fx("louise_room", new_music="t18", sprites=("l 1"), duration=2)
    voice "ch1.9_l_001"
    l "Well, everyone's here, then."

    $ show_sprites(("k 1", "t 1"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.9_k_001"
    k "Yes, we're all here."

    t "…"

    $ show_sprites(("g 2 shy", "ha 1"), anim_in="slide_right", anim_out="slide_right")
    voice "ch1.9_g_001"
    g "Oh, lovely young lady. Would you be willing to become my personal maid?"

    $ show_sprites(("g 2 shy", "ha 4 sad"))
    voice "ch1.9_ha_001"
    ha "Eh, umm…"

    $ show_sprites(("g 2 shy", "m 4 angry"))
    voice "ch1.9_m_001"
    m "Guiche! There you go again, flirting with every girl you see!"

    $ show_sprites(("g 2 happy", "m 4 angry"))
    voice "ch1.9_g_002"
    g "Oh, are you jealous, my dear Montmorency?"

    voice "ch1.9_g_003"
    g "But don't worry. My heart will never forget you."

    $ show_sprites(("g 2 happy", "m 1 angry"))
    voice "ch1.9_m_002"
    m "You may not forget me, but that doesn't stop your eyes from wandering! How is that supposed to reassure me?"

    $ show_sprites(("g 2 happy", "s 1 angry"))
    voice "ch1.9_s_001"
    s "Listen, did you even need to come? Take one look, and that's it—goodbye."

    $ show_sprites(("g 1 sad", "s 1 angry"))
    voice "ch1.9_g_004"
    g "How rude! Is that any way to speak to someone who's offering to help?"

    $ show_sprites(("g 1 sad", "l 1 sad"))
    voice "ch1.9_l_002"
    l "It can't be helped. Montmorency let it slip. Since it's come to this, I'll accept your help."

    $ show_sprites(("g 1 angry", "l 1 sad"))
    voice "ch1.9_g_005"
    g "Mmmmm… That's a rather humiliating way to put it, but… fine…"

    $ show_sprites(("g 1 angry", "k 1"))
    voice "ch1.9_k_002"
    k "All right, all right. That's enough of that."

    voice "ch1.9_k_003"
    k "First things first… Where's she going to stay? That could be a problem."

    $ show_sprites(("g 1 angry", "s 3 sad"))
    voice "ch1.9_s_002"
    s "Where's she going to stay? What's wrong with here?"

    $ show_sprites(("g 2", "s 3 sad"))
    voice "ch1.9_g_006"
    g "Keeping a commoner hidden won't be easy. I rather doubt we can manage it on our own."


    $ show_sprites(("l 1", "s 3 sad"))
    voice "ch1.9_l_003"
    l "Oh, don't worry. I'll ask her to leave right away."

    $ show_sprites(("l 1", "s 1 angry"))
    voice "ch1.9_s_003"
    s "What!? Wait, Louise!"

    $ show_sprites(("l 1 angry", "s 1 angry"))
    voice "ch1.9_l_004"
    l "What?"

    voice "ch1.9_s_004"
    s "You…"

    menu: 
        "Don't say such awful things!":
            $ show_sprites(("l 1 angry", "s 1 angry"))
            voice "ch1.9_s_005-2"
            s "Don't say such awful things!"

            voice "ch1.9_l_005-2"
            l "What's awful about it? I'm just stating the obvious."

            $ update_sympathy(-10, char_key="louise")
            $ tndl(-30)

            $ show_sprites(("l 1 angry", "s 3 angry"))
            voice "ch1.9_s_006-2"
            s "You're going to leave her to fend for herself in a world she doesn't know! That's what's awful!"

        "Come on, can't something be done about that?":
            $ show_sprites(("l 1 angry", "s 3 sad"))
            voice "ch1.9_s_005"
            s "Come on, can't something be done about that?"

            voice "ch1.9_l_005"
            l "What do you mean by 'something'?"

            voice "ch1.9_l_006"
            l "You expect us to hide a commoner here all by ourselves? We can't do that."

            voice "ch1.9_s_006"
            s "B-but don't you feel sorry for her?"

            $ update_sympathy(10, char_key="louise")
            $ tndl(30)

    $ show_sprites(("l 1", "s 3 angry"))
    voice "ch1.9_l_007"
    l "We found her unconscious by the road and brought her to the Academy to look after her, right?"

    $ show_sprites(("l 1", "s 3 sad"))
    voice "ch1.9_s_007"
    s "W-well, yeah. That's true, but…"

    voice "ch1.9_l_008"
    l "She seems to be feeling better after a good night's sleep. What business does an outsider have staying at the Academy now?"

    voice "ch1.9_l_009"
    l "Am I wrong?"

    voice "ch1.9_s_008"
    s "T-That's… Your logic isn't wrong, but… but that's just heartless!"

    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch1.9_l_010"
    l "Then how are we supposed to take care of her from now on?"

    voice "ch1.9_l_011"
    l "We're not talking about a dog or a cat here. It's obviously impossible to just keep her."

    $ show_sprites(("l 1 angry", "s 3 angry"))
    voice "ch1.9_s_009"
    s "What did you say…?!"

    $ show_sprites(("l 1 angry", "si 1 sad"))
    voice "ch1.9_si_001"
    si "P-please, Saito-san, Miss Vallière, calm down."

    $ show_sprites(("l 1 angry", "k 4"))
    voice "ch1.9_k_004"
    k "Hmph…"

    $ show_sprites(("l 1 angry", "k 4 happy"))
    voice "ch1.9_k_005"
    k "Hey, Louise? Could it be… you're jealous?"

    voice "ch1.9_l_012"
    l "Huh?{#a}"

    $ show_sprites(("l 1 angry", "k 1 happy"))
    voice "ch1.9_k_006"
    k "Are you trying to get rid of her because Saito's so taken with her?"

    $ show_sprites(("l 3 angry", "k 1 happy"))
    voice "ch1.9_l_013"
    l "Wha…! Th-th-that's not it at all!"

    $ show_sprites(("l 3 angry", "k 1"))
    voice "ch1.9_k_007"
    k "It's not as if we'd have to hide her forever, is it?"

    voice "ch1.9_k_008"
    k "So why else would you be so desperate to get rid of her? You're jealous!"

    $ show_sprites(("l 1 angry", "k 1"))
    voice "ch1.9_l_014"
    l "No way! Why would I get jealous over Saito of all people?!"

    $ show_sprites(("l 1 angry", "k 1 happy"))
    voice "ch1.9_k_009"
    k "Then what's the problem? Why not hide her here for a little while?"

    $ show_sprites(("l 1 sad", "k 1 happy"))
    voice "ch1.9_l_015"
    l "Ugh…"

    $ show_sprites(("l 1 sad", "s 1 sad"))
    voice "ch1.9_s_010"
    s "Louise, please. Just let her stay for a while."

    $ show_sprites(("l 3 angry", "s 1 sad"))
    voice "ch1.9_l_016"
    l "All right, all right! We'll hide her for a while. Happy now?"

    $ show_sprites(("l 3 angry", "k 4 happy"))
    voice "ch1.9_k_010"
    k "That settles it."

    $ show_sprites(("l 3 angry", "s 1"))
    voice "ch1.9_s_011"
    s "…Thanks, Louise."

    $ show_sprites(("ha 1 happy", "s 1"))
    voice "ch1.9_ha_002"
    ha "Thank you, Hiraga-kun." 

    $ show_sprites(("ha 1 happy", "s 3 shy"))
    voice "ch1.9_s_012"
    s "Huh? N-No, I didn't do anything…"

    $ show_sprites(("ha 1 happy", "s 3"))
    voice "ch1.9_s_013"
    s "I mean, being thrown into this world all alone is tough, isn't it?"

    $ show_sprites(("g 1", "s 3"))
    voice "ch1.9_g_007"
    g "But if she came from the same place as Saito, {i}'Japan'{/i}, doesn't she have a master who summoned her?"

    $ show_sprites(("g 1", "s 1 sad"))
    voice "ch1.9_s_014"
    s "Eh?{#e?}"

    voice "ch1.9_g_008"
    g "I mean, maybe someone summoned her, just like Louise summoned you."

    $ show_sprites(("g 1", "s 1"))
    voice "ch1.9_s_015"
    s "Oh… Right. I guess that's possible, too."

    $ show_sprites(("g 1", "l 1 angry"))
    voice "ch1.9_l_017"
    l "So you think we were attacked by the mage who summoned her, or by his men?"

    $ show_sprites(("g 2 angry", "l 1 angry"))
    voice "ch1.9_g_009"
    g "The people who attacked?"

    $ show_sprites(("g 2 angry", "s 3 happy"))
    voice "ch1.9_s_016"
    s "Well, you don't need to know about that."

    $ show_sprites(("k 1 angry", "s 3 happy"))
    voice "ch1.9_k_011"
    k "That could very well be. If so, she could possess a special ability just like Darling."

    $ show_sprites(("k 1 angry", "s 3 angry"))
    voice "ch1.9_s_017"
    s "A special ability… like mine?"

    th "As a familiar, I can wield any weapon… Could Haruna have a special ability like that too?"

    $ show_sprites(("m 1 angry", "s 3 angry"))
    voice "ch1.9_m_003"
    m "Oh, I actually looked into that. There's no mark of a familiar contract anywhere on her." 

    $ show_sprites(("m 1 angry", "l 1"))
    voice "ch1.9_l_018"
    l "Ah, is that so?" 

    $ show_sprites(("m 1", "l 1"))
    voice "ch1.9_m_004"
    m "Yes, I'm sure of it."

    $ show_sprites(("m 1", "s 3 sad"))
    voice "ch1.9_s_018"
    s "Then that means…"  

    menu:
        "Was it by chance that she came to this world?":
            $ show_sprites(("m 1", "s 1"))
            voice "ch1.9_s_025"
            s "Does that mean she ended up in this world by coincidence? That instead of being summoned like me, she just happened to stumble in here?"

            voice "ch1.9_m_008"
            m "I'm just saying that's a possibility. At the very least, she isn't a contracted familiar."

            $ show_sprites(("k 1", "s 1",))
            voice "ch1.9_k_014"
            k "For instance, maybe she was summoned but fled before the contract was finalized. That's a possibility too."
            $ show_sprites(("k 1", "s 1 sad"))
            voice "ch1.9_s_026"
            s "Hmmm…"

        "Isn't it possible that we overlooked something?":
            $ show_sprites(("m 1", "s 1"))
            voice "ch1.9_s_019"
            s "Is it possible Monmon overlooked it?"

            $ show_sprites(("m 4 angry", "s 1"))
            voice "ch1.9_m_005"
            m "How rude! I checked her from head to toe. There wasn't a mark anywhere."

            $ show_sprites(("m 4 angry", "g 1 shy"))
            voice "ch1.9_g_010"
            g "W-what, h-her whole body?"

            voice "ch1.9_g_011"
            g "Th-then, Montmorency, you examined every inch of her?"

            voice "ch1.9_g_012"
            g "You saw it all with your own eyes!"

            $ show_sprites(("m 1 sad", "g 1 shy"))
            voice "ch1.9_m_006"
            m "Uh, yes…"

            $ show_sprites(("m 1 sad", "g 2 shy"))
            voice "ch1.9_g_013"
            g "Oh, what a delightful thought! Why, oh why wasn't I there?!"

            $ show_sprites(("m 4 angry", "g 2 shy"))
            voice "ch1.9_m_007"
            m "If you'd been there, I'd have thrown you out!"

            $ show_sprites(("m 4 angry", "s 3 shy"))
            th "Right, so while I was waiting out in the hall, Montmorency was up to that… Ah, I feel a nosebleed coming on."

            $ show_sprites(("l 2 angry", "s 3 shy"))
            voice "ch1.9_l_019"
            l "Saito? You just had a dirty thought, didn't you?"

            $ show_sprites(("l 2 angry", "s 3 sad"))
            voice "ch1.9_s_020"
            s "No, nothing of the sort!"

            $ show_sprites(("l 2 angry", "s 1"))
            voice "ch1.9_s_021"
            s "But that means she wasn't summoned as a familiar the way I was, right?"

            $ show_sprites(("l 1", "s 1"))
            voice "ch1.9_l_020"
            l "I can't say for sure, but that seems to be the case."
    $ show_sprites(("k 1", "s 1",))
    voice "ch1.9_s_022"
    s "Still, if we hear her side of the story, we might find a way for both of us to get back to Japan."

    $ show_sprites(("k 1", "s 3 happy"))
    voice "ch1.9_s_023"
    s "Anyway, I'll help however I can. So keep your chin up."

    $ show_sprites(("ha 1 shy", "s 3 happy"))
    voice "ch1.9_ha_003"
    ha "Yeah… Thank you, Hiraga-kun. Just having you here makes me feel so much more at ease."

    $ show_sprites(("ha 1 shy", "s 3 shy"))
    voice "ch1.9_s_024"
    s "R-really?"

    $ show_sprites(("l 1 angry"), anim_out="slide_right", mode="big")
    voice "ch1.9_l_021"
    l "…"

    $ show_sprites(("si 1 angry"), anim_out="slide_right", mode="big")
    voice "ch1.9_si_002"
    si "…"

    $ show_sprites(("k 4 happy"), anim_out="slide_right")
    voice "ch1.9_k_012"
    k "Oh my. This is going to get interesting, isn't it?"

    $ show_sprites(("g 2", "k 4 happy"))
    voice "ch1.9_g_014"
    g "Huh? What is?"

    $ show_sprites(("g 2", "k 1"))
    voice "ch1.9_k_013"
    k "Oh, nothing. Just thinking out loud."

    $ fade_fx("sky_night", new_music="t17", type="cg")
    voice "ch1.9_unk_001"
    unk "What's the situation with that girl?"

    voice "ch1.9_unds_001"
    unds "We found her unconscious on the road, but two people reached her before we did. We engaged them and lost."

    voice "ch1.9_unk_002"
    unk "Two people?"

    voice "ch1.9_unds_002"
    unds "Yes. A young noblewoman and a commoner armed with an Intelligence sword."

    voice "ch1.9_unds_003"
    unds "It appears the two of them took her to the Tristain Academy of Magic."

    voice "ch1.9_unk_003"
    unk "Understood. Keep watching them. We'll make our next move when the time is right."

    voice "ch1.9_unds_004"
    unds "Yes, sir."

    jump ch1_10
    return
        
    






