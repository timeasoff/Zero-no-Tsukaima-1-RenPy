# Лес

label forest_battle:
    call screen battle_menu
    
    if _return == "start_battle":
        # Initialize battle state
        $ init_battle(["mage", "mage"])
        
        # Show battle screen and get result
        call screen battle_screen
        
        if _return == "victory":
            return 
        elif _return == "defeat":
            "Game Over…"
            
    elif _return == "cancel":
        "test"
        # action Rollback()
    return

# forest
label ch1:
    $ tndl(None)
    call overlay_screen("overlay",  "Chapter One: \"Louise of Zero\"", isUseBlur=False, text_mode="black") from _call_overlay_screen_4
    pause(2)
    $ dissolve_fx("forest", new_music="t18")
    
    call overlay_screen("forest",  "The Road (Highway)") from _call_overlay_screen_5
    pause(1)
    $ dissolve_fx("l_s_forest", type="cg")

    voice "ch1_l_000"
    l "….."
    voice "ch1_s_001"
    s "…Hey, Louise-san, can you hear me?"

    voice "ch1_l_001"
    l "What?"

    voice "ch1_s_002"
    s "Could I ask you something?"

    $ dissolve_fx("l_s_forest_l_speak", type="cg")

    voice "ch1_l_002"
    l "…Go ahead."

    voice "ch1_s_003"
    s "Didn't you say this morning, {i}'It's been ages since I last went shopping in town on a day off!'{/i}"

    voice "ch1_s_004"
    s "…Or something like that? I seem to remember you looking pretty happy."

    $ dissolve_fx("l_s_forest", type="cg")

    voice "ch1_l_003"
    l "I wonder if something like that really happened…"

    $ dissolve_fx("l_s_forest_s_speak", type="cg")

    voice "ch1_s_005"
    s "No, no, no, of course I'm curious! You seemed to be having so much fun back then—why on earth are you in such a bad mood now?"

    voice "ch1_l_004"
    l "Well, of course YOU had a great time. You were going all lovey-dovey with every girl in sight…"

    voice "ch1_l_005"
    l "Really, nothing could be more unseemly!"

    $ dissolve_fx("l_s_forest", type="cg")

    voice "ch1_s_006"
    s "I wasn't being all lovey-dovey or anything! Wait… could it be you're jealous?"

    $ dissolve_fx("l_s_forest_l_speak", type="cg")

    voice "ch1_l_006"
    l "Th-th-that's ridiculous, of course not!"

    voice "ch1_l_007"
    l "If my stupid familiar goes around causing trouble everywhere, it'll reflect badly on me—your master! It's not like I'm jealous or anything, okay!"

    $ dissolve_fx("l_s_forest_l_s_speak", type="cg")
    
    voice "ch1_s_007"
    s "Is that so, huh?"

    voice "ch1_l_008"
    l "That's exactly right!"

    $ fade_fx("forest")

    $ show_sprites("s 1", mode="big")

    th "My name is Hiraga Saito. I was supposed to be just an ordinary high school student… or so I thought."
    $ show_sprites("l 1", mode="big")
    th "But now my master is a spoiled girl named Louise Françoise Le Blanc de La Vallière…"
    th "Louise for short. She summoned me as her familiar, and now I live in her room."
    $ fade_fx("sky", type="cg")

    th "Halkeginia is another world, where mages rule as nobles… It's nothing like Japan."
    th "And then Reconquista suddenly invaded Tristain, the country we live in."
    th "Using the Zero fighter found in Siesta's hometown and the power of Louise's \"Void\" magic, we somehow managed to repel Reconquista's massive fleet."
    th "Reconquista suffered such heavy losses that there won't be another invasion."
    th "Well, I guess this is what they call a fleeting moment of peace…"
    th "But when will I ever be able to return to Japan…"
    th "Well, I guess it'll all work out somehow… It's always been like that up to now, anyway…"
    th "Man, my back aches… I'm still not used to riding a horse…"

    $ fade_fx("l_s_forest", type="cg")

    voice "ch1_s_008"
    s "You sure bought a lot of clothes this time. And you took forever picking them out… I was bored out of my mind…"

    $ dissolve_fx("l_s_forest_l_speak", type="cg")

    voice "ch1_l_009"
    l "S-so what? What's wrong with wanting to dress up?!"

    th "Louise, all dressed up, huh…"

    # ==== CHOISE 1 ====
    $ choise_result = None
    menu:
        "I think it's great!":
            $ choise_result = "good"
        "Plenty!":
            $ choise_result = "bad"

        "I don't care.":
            $ choise_result = "neutral"
    if choise_result == "good":

        voice "ch1_s_009"
        s "I think it's great! You're pretty to begin with. Why not make the most of it?"

        $ dissolve_fx("l_s_forest", type="cg")

        voice "ch1_l_010"
        l "Y-you think so…?"

        $ update_sympathy(10)
        $ tndl(30)

        voice "ch1_s_010"
        s "But why do girls take so long just picking out clothes? I just don't get it at all…"
    elif choise_result == "neutral": 

        ## симпатия луизы не меняется

        voice "ch1_s_011"
        s "I don't care either way. It's got nothing to do with me."

        voice "ch1_s_012"
        s "Just don't make any more work for me, okay?"
    elif choise_result == "bad":

        $ dissolve_fx("l_s_forest_l_s_speak", type="cg")
        voice "ch1_s_013"
        s "Plenty! You want to dress up so badly you're willing to put me through all that?"

        $ update_sympathy(-10)
        $ tndl(-30)
    else:
        "ERR"

    #$ show_sympathy_hud()

    ## louise shows tsun-tsun side in any case :)

    $ dissolve_fx("l_s_forest_l_speak", type="cg")

    voice "ch1_l_011"
    l "Ugh, what's your problem? You've been whining this whole time! You're my familiar, aren't you? Then quit complaining and get to work!"

    voice "ch1_l_012"
    l "Besides, I went to all that trouble trying things on, and you barely even looked at me. You didn't say what you thought, either…"

    voice "ch1_s_014"
    s "Hm? What was that?"

    voice "ch1_l_013"
    l "Nothing! I've been feeding you properly lately, so the least you can do is obey your master!"

    voice "ch1_s_015"
    s "Yeah, yeah…"
    $ dissolve_fx("l_s_forest", type="cg")
    th "Man… She's so cute. If only she were just a little sweeter, too, I'd have nothing to complain about."
    $ dissolve_fx("l_s_forest_l_speak", type="cg")

    voice "ch1_l_014"
    l "Did you say something?!"

    voice "ch1_s_016"
    s "N-no, nothing at all!"

    $ fade_fx("forest")

    $ show_sprites("d 1 happy")
    pause(0.2)
    voice "ch1_d_001"
    d "Ha ha ha! Still under her thumb, eh, partner?"

    $ show_sprites(("d 1",))
    voice "ch1_l_015"
    l "I do NOT have him under my thumb!"

    $ show_sprites(("d 1",))
    voice "ch1_s_017"
    s "I'm NOT under her thumb!"

    $ show_sprites("d 1", mode="big", anim="slide")

    th "That's Derflinger. As you can see, he's a talking sword. My partner, I guess."
    th "He's the one who told me I'm Gandálfr, the legendary familiar. But try getting any details out of him…"
    th "The man himself… er, the sword himself says he just forgot. I wonder when he'll remember…"

    $ show_sprites("d 1 happy")
    voice "ch1_d_002"
    d "Well, well, aren't you two getting along! Had me on edge there, wondering when I'd have to step in."

    $ show_sprites("d 1")
    voice "ch1_d_003"
    d "A mage and a familiar are partners, see? Nobody else can take their place. So it's good to see you two getting along!"

    voice "ch1_d_004"
    d "Besides, partner, the young noblewoman says she's getting all dolled up just for you."

    $ show_sprites("d 1 shy")
    voice "ch1_d_005"

    # !!!
    if choise_result == "good":
        d "That's the spirit, partner! A man's got to say something nice to her, right?"
    else:
        d "Come on, partner, the least a man can do is say something nice to her, right?"

    $ show_sprites(("d 1 shy",))
    voice "ch1_l_016"
    l "One more wisecrack and I'll melt you down for scrap and bury you behind the Academy!"

    $ show_sprites(("d 1 sad",))
    voice "ch1_d_006"
    d "Yikes! Think I'll take a little nap, partner. Give me a holler when you need me!"

    $ show_sprites(None)

    voice "ch1_s_018"
    s "Sheesh…"

    $ show_sprites("l 3", mode="big")
    th "My master, Louise… she's stubborn, fiercely proud, and quick to anger…"
    th "As for her flat chest… Well, she's really sensitive about that, so let's skip it…"
    th "But sometimes she's so sweet out of the blue, I can't help thinking how cute she is."
    th "Still, whatever I say, I can't just leave Louise on her own. I guess that's what happens when you fall for someone…"

    # ==== SUBCHAPTER 2 ====
    $ fade_fx("l_s_forest_l_s_speak", new_music="t27", type="cg")
    
    th "Hm…? Someone's collapsed."

    voice "ch1_l_017"
    l "Hey, Saito? What's wrong?"

    voice "ch1_s_019"
    s "Over there… Isn't that someone lying under that tree?"

    $ dissolve_fx("l_s_forest_s_speak", type="cg")

    voice "ch1_l_018"
    l "What? Where?"

    voice "ch1_s_020"
    s "Look, right over… Oh, it'll be quicker if I just go and see. Sorry, Louise! I'm riding on ahead!"

    $ dissolve_fx("l_forest", type="cg")

    voice "ch1_l_019"
    l "Hey, wait, Saito! Ugh, what's gotten into him?"

    $ fade_fx("ha_forest", type="cg")

    voice "ch1_s_021"
    s "I was right… Someone really is lying here. Is she all right…? Wait, what?! Hey!"

    voice "ch1_l_020"
    l "Honestly, Saito! How dare you leave your master behind! …Oh, there really is someone lying here…"

    voice "ch1_l_021"
    l "This girl… she's wearing such unfamiliar clothes. Just what country could she be from, I wonder?"

    th "That blazer… Now that I get a good look at it, that's my old school uniform!"
    th "Why is she wearing it? Could she be from Japan, too…?"
    th "Wait a minute… I feel like I've met her somewhere before…"
    th "Where, exactly? Back at my school in Japan?"
    th "Now I remember! There's no mistaking her. Isn't that Haruna Takanagi-san, our class rep?"
    th "No, wait… Get a grip, Saito. How on earth could Takanagi-san have ended up in this world?"

    voice "ch1_l_022"
    l "Hey, Saito. Why are you staring at her like that?"

    voice "ch1_s_022"
    s "Oh, uh, sorry. I'd better see what I can do for her…"

    voice "ch1_s_023"
    s "First, check her pulse and listen to her heart… Then loosen her clothes and make sure she can breathe…"

    $ hit_fx(sound="sfx_0062")
    pause(0.5)

    voice "ch1_l_023"
    l "Saito, what do you think you're doing?! Trying to take off a girl's clothes?!"

    voice "ch1_s_024"
    s "Huh?! Y-you've got it all wrong! I was only trying to help her!"

    voice "ch1_l_024"
    l "It doesn't look that way at all! I'll examine her myself, so you just go away!"

    voice "ch1_s_025"
    s "…Yeah, yeah."

    voice "ch1_l_025"
    l "She seems to be unconscious, that's all. It doesn't look like she hurt her head… Saito, ride back to the Academy! Hurry!"

    voice "ch1_s_026"
    s "Eh?"

    voice "ch1_l_026"
    l "What do you mean, 'Eh?' We're on horseback! How are we supposed to take her with us when she's out cold?"

    voice "ch1_l_027"
    l "I'm telling you to go get help! Do I really have to spell everything out for you?"

    voice "ch1_s_027"
    s "Ah, yeah… You're right."

    th "I've got a ton of questions for her, but first I need to make sure she's okay."

    # ==== SUBCHAPTER 3 ====

    $ fade_fx("forest",new_music="t17")

    $ show_sprites("mage")
    voice "ch1_mage_001"
    mage "So there you are."

    $ show_sprites(("mage", "s 1 angry"))

    voice "ch1_s_028"
    s "Gah?!"

    $ show_sprites(("mage", "l 1 angry"))

    voice "ch1_l_028"
    l "What?! Who are you people?!"

    voice "ch1_mage_002"
    mage "Hand over that girl."

    $ show_sprites(("mage", "s 1 angry"))
    voice "ch1_s_029"
    s "Who are you people? Do you know this girl?"

    voice "ch1_mage_003"
    mage "That's none of your concern. Leave quietly and we'll spare your lives."

    voice "ch1_s_030"
    s "What did you just say?!{#ver1}"

    # ==== CHOISE 2 ====
    $ choise_result = None
    $ louise = "l 1 angry"
    menu:
        "Like hell I'd do that!":
            $ choise_result = "good"
        "All right, I'll hand her over.":
            $ choise_result = "bad"

        "Let me think for a moment.":
            $ choise_result = "neutral"
    if choise_result == "good":
        voice "ch1_s_036"
        s "Like hell I'd do that! You show up out of nowhere dressed like that, and you expect me to just hand her over?"
        
        $ louise = "l 1 sad"
        $ show_sprites((louise, "s 1 angry"))
        voice "ch1_l_031"
        l "Saito…{#ellip_013_a}"
        pause(1)

        $ update_sympathy(10)
        $ tndl(30)
    elif choise_result == "neutral": 
        $ show_sprites(("mage", "s 1 sad"))

        voice "ch1_s_031"
        s "W-wait… let me think for a moment."

        $ louise = "l 1 angry"
        $ show_sprites((louise, "s 1 sad"))
        
        voice "ch1_l_029"
        l "What's there to think about?! Just tell them no!"

        $ show_sprites((louise, "s 3 sad"))

        voice "ch1_s_032"
        s "Ah, yeah… You're right.{#var_2}"

    elif choise_result == "bad":
        voice "ch1_s_037"
        $ show_sprites(("mage", "s 1 angry"))

        s "All right. I'll hand her over to you."
        
        $ show_sprites(("l 3 angry", "s 1 angry"))

        voice "ch1_l_032"
        l "Saito, wait! You're really going to leave her with them? We don't even know who they are!"
        
        $ update_sympathy(-10)
        $ tndl(-30)

        $ show_sprites(("l 3 angry", "s 3 sad"))

        voice "ch1_s_038"
        s "Huh? Ah, no… Um, well, you see… I was just testing them, okay?!"

        $ louise = "l 1"
        $ show_sprites(("l 1", "s 3 sad"))
        voice "ch1_l_033"
        l "Is that so…?"
    
    $ show_sprites((louise, "s 1 angry"))    

    voice "ch1_s_033"
    s "Hey, you lot! Listen carefully."

    voice "ch1_s_034"
    s "I'm not handing this girl over to you. Leave — now!"

    $ show_sprites((louise, "d 1 happy", "s 1 angry"), center_front=True)    
    voice "ch1_d_007"
    d "Heh heh! Raring to go, eh, partner? I was starting to think I'd lose my edge sitting around doing nothing."

    $ show_sprites(("mage", "d 1", "s 1 angry"))    
    voice "ch1_mage_004"
    mage "Hmph… Fool. A mere commoner dares to stand in our way? Very well. You'll pay for your insolence."

    play sound sfx_0065
    $ ps2_wait_se0()
    $ show_sprites(("mage", "s 7 angry"))    
    voice "ch1_s_035"
    s "Louise! I'm counting on you!"

    $ show_sprites(("l 2 angry", "s 7 angry")) 
    voice "ch1_l_030"
    l "I know! Dragging me into this mess… Saito, I'll get you for this later!"

    th "She could be my ticket back to Japan! Like hell I'm handing her over to the likes of them!"

    voice "ch1_d_008"
    d "Looks like they're about to make their move, partner."

    # call screen battle_menu

    # ==== BATTLE ==== 
    $ fade_fx("black")
    call overlay_screen(None, "") from _call_overlay_screen_battle_0
    
    #call forest_battle from _call_forest_battle

    # ==== SUBCHAPTER 4 ====
    $ fade_fx("forest", new_music="t24", sprites=("mage", "s 1 angry"))

    voice "ch1_mage_005"
    mage "To think a mere girl and a commoner could give us this much trouble… Fall back!"

    voice "ch1_s_039"
    s "Hey, wait! Don't run away!"

    $ flash_fx(sprites=("l 3 angry", "s 1 angry"))

    voice "ch1_s_063"
    s "Ah!?"

    $ show_sprites(("l 3 angry", "d 1 angry", "s 1 angry"))
    voice "ch1_d_009"
    d "Hey now. They've escaped."

    $ show_sprites(("l 3 angry", "d 1 angry", "s 1 angry")) 

    voice "ch1_l_034"
    l "Not if I can help it! After them, Saito!"

    $ show_sprites(("l 3 angry", "d 1", "s 1 angry"), center_front=True) 
    voice "ch1_d_010"
    d "Hey, hold on, cool it."

    $ show_sprites(("l 3 angry", "d 1", "s 1 angry")) 
    voice "ch1_l_035"
    l "Wait, you're just going to let them go?"

    $ show_sprites(("l 3 angry", "d 1 happy", "s 1 angry"), center_front=True) 
    voice "ch1_d_011"
    d "What if we rush after them and run straight into their friends? We could be the ones in trouble. We've driven them off. Let's leave it at that."

    # Луиза на первый план
    $ show_sprites(("l 1 sad", "d 1 happy", "s 1",))
    voice "ch1_l_036"
    l "…Well, maybe you're right. But I'm still mad!"

    #$ fade_clear("cg ha_forest")
    $ fade_fx("ha_forest", type="cg")

    voice "ch1_s_040"
    s "Easy, easy. Now, about that mouth-to-mouth…"

    voice "ch1_l_037"
    l "Give it a rest!"

    $ hit_fx(type="cg", sound="sfx_0062")
    $ ps2_wait_se0()
    voice "ch1_s_041"
    s "Ow! My head's splitting!"

    voice "ch1_l_038"
    l "Try that again and I'll split it for you! Anyway, Saito, what do we do now?"

    $ fade_fx("forest", sprites=("l 1 sad", "s 1"))

    voice "ch1_s_042"
    s "Huh? {i}'What do we do?'{/i} About what?"

    voice "ch1_s_043"
    l "If people like that are after her, she can't be just any girl, can she? We might be in over our heads."

    $ show_sprites(("l 3 sad", "s 1"))
    voice "ch1_l_039"
    l "Couldn't we go back to town and ask someone there to keep her safe?"

    $ show_sprites(("l 3 sad", "d 1", "s 1"))
    voice "ch1_d_012"
    d "Well, that'd be the sensible thing to do."

    $ show_sprites(("l 3 sad", "s 1 angry"))
    voice "ch1_s_044"
    s "N-no! We can't just leave her now!"

    voice "ch1_l_040"
    l "…Why do you care so much about her, anyway?"

    pause(0.2)
    $ show_sprites(("l 3 sad", "s 3 sad"))
    pause(0.2)
    voice "ch1_s_045"
    s "W-well… We got involved, didn't we? We owe it to her to see this through."

    th "Besides, who knows… maybe this could give me a clue on how to get back to Japan."

    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch1_l_041"
    l "Something's fishy here! Saito, spill it — what have you done to her?!"

    $ show_sprites(("l 3 angry", "s 3 angry"))
    voice "ch1_s_046"
    s "H-hang on! We only just found her! What do you think I could've done to her?!"

    $ show_sprites(("l 1 angry", "s 3 angry"))
    voice "ch1_l_042"
    l "For someone you just met, you sure are taken with her! She's got a big bust, just the way you like it, and black hair like that maid, too!"
    $ show_sprites(("l 1 angry", "s 3 sad",))
    voice "ch1_s_047"
    s "Urk! Well, when you put it like that… you've got a point."

    $ show_sprites(("l 3 angry", "s 3 sad"))
    voice "ch1_l_043"
    l "Alright, spill it! What exactly have you done to her, huh?!"

    # ==== CHOISE 3 ==== 
    $ choise_result = None
    menu:
        "I didn't do anything!":
            $ choise_result = "good"

        "I don't recall.":
            $ choise_result = "bad"
    if choise_result == "bad":
        $ show_sprites(("l 3 angry", "s 3 happy"))
        voice "ch1_s_048"
        s "I have no recollection of the incident. No, really. I'm serious!"
        $ show_sprites(("l 1 angry", "s 3 happy"))
        voice "ch1_l_044"
        l "…And you wonder why I don't believe you. You can't even give me a straight answer, can you?"
        $ update_sympathy(-10)
        $ tndl(-30)

        $ show_sprites(("l 1 angry", "s 3"))
        voice "ch1_s_049"
        s "No, wait, really! I'm telling you, I'm not lying! Please calm down, Louise-san."

        voice "ch1_l_045"
        l "No arguments!"
        $ hit_fx(sound="sfx_0062", sprites=("l 1 angry", "s 3 angry"))
        voice "ch1_s_050"
        s "Nooooooo!"

        voice "ch1_l_046"
        l "Haa… haa… haa…"
        $ show_sprites(("l 1 angry", "d 1", "s 3 angry"))
        voice "ch1_d_013"
        d "…Haa. Hey, you still alive there, partner?"

        $ show_sprites(("l 1 angry", "s 1 sad",))
        voice "ch1_s_051"
        s "…I'm dead."

        $ show_sprites(("l 1 angry", "s 1 sad"))
        voice "ch1_l_047"
        l "Oh, never mind. Let's take her to the Academy for now. I was going to do that anyway."

        voice "ch1_s_052"
        s "…Please."

        $ show_sprites(("l 3 angry", "s 1 sad"))
        voice "ch1_l_048"
        l "It's not like I'm doing this for you, you know. If you so much as lay a finger on this girl, I won't hold back next time — got it?"

        $ show_sprites(("l 3 angry", "s 3 sad"))
        pause(0.2)
        voice "ch1_s_053"
        s "I'm telling you, it's a misunderstanding!"

    if choise_result == "good":
        $ show_sprites(("l 3 angry", "s 3 angry"))
        voice "ch1_s_056"
        s "I didn't do anything! I swear I've never seen her before!"

        $ show_sprites(("l 3 sad", "s 3 angry"))
        voice "ch1_l_053"
        l "…Really? Then why are you so worried about her?"

        $ show_sprites(("l 3 sad", "s 1"))
        voice "ch1_s_057"
        s "She looks a lot like a girl I went to school with back home."
        voice "ch1_s_058"
        s "So unless someone's playing some kind of sick joke…"

        $ show_sprites(("l 3 sad", "s 1 sad"))
        voice "ch1_s_059"
        s "…she might know something that could point me back to my world."

        pause(0.2)
        $ show_sprites(("l 1 sad", "s 1 sad"))
        voice "ch1_l_054"
        l "Ah…"

        ## тут 3 раза подряд если повысили то уже максимум должен быть
        $ update_sympathy(10)
        $ tndl(30)
        $ show_sprites(("l 1 sad", "s 1 angry"))
        voice "ch1_s_060"
        s "I need something to go on if I'm ever going to get home. Oh, and I really do want to help her, too. I meant that."

        voice "ch1_l_055"
        l "…"

        $ show_sprites(("l 1 sad", "s 1"))
        voice "ch1_s_061"
        s "It's the honest-to-god truth."

        $ show_sprites(("l 1 angry", "s 1"))
        voice "ch1_l_056"
        l "Oh, all right, I get it! Let's take her to the Academy for now. I was going to do that anyway."

        voice "ch1_s_062"
        s "I'm sorry to ask, but… please."


    $ show_sprites(("l 1", "s 1" if choise_result == "good" else "s 3 sad"))
    if choise_result == "good":
        voice "ch1_l_049_good"
    else:
        voice "ch1_l_049"
    l "Those men might come back, so she'll ride with me. I'll move my bags over to your horse."
    if choise_result == "good":
        voice "ch1_s_064"
        s "Yeah."
    if choise_result == "bad":
        $ show_sprites(("l 1", "s 1 sad",))
        voice "ch1_s_054"
        s "…Alright…"
    $ show_sprites(("l 1", "s 1",))
    voice "ch1_l_050"
    l "I know it's an emergency, but we could still get in trouble if the teachers find out we brought a commoner into the Academy without permission."

    voice "ch1_l_051"
    l "She does need treatment, but… I wonder what we should do about it."

    voice "ch1_s_055"
    s "About that… let's think it over once we get back."

    voice "ch1_l_052"
    l "Honestly… why am I the one stuck doing this…?"

    $ dissolve_fx("yard_night", duration=0.5, stop_music=True, window_hide=True)

    jump ch1_2

    return
