# Сиеста спалила Сайто и Луизу
label ch1_5:
    $ fade_fx("sky", new_music="t4", type="cg")
    play sound sfx_0069
    voice "ch1.5_s_001"
    s "Hmm… {i}yawns{/i}. It's already morning, huh… I wonder what time it is?"

    voice "ch1.5_s_002"
    s "I'd better get everything ready for washing up before Louise wakes up… {i}yawns{/i}."

    voice "ch1.5_s_003"
    s "Ah… It's been so long since I slept in a real bed… It's so comfy I can't make myself get up…"

    
    $ fade_fx("louise_room")
    pause(0.2)
    play sound sfx_0082
    $ ps2_wait_se0()

    voice "ch1.5_s_004"
    s "Huh…?{#ha}" 

    voice "ch1.5_si_001"
    si "Good morning, Saito-san. Good morning, Miss Vallière."

    voice "ch1.5_s_005"
    s "Eh, Siesta?"

    th "Wait a second! I'm still in bed with Louise!"

    voice "ch1.5_si_002"
    si "I'm sorry to bother you so early. It's about last night…"

    $ fade_fx("si_wakeup", new_music="t29", type="cg")
    pause(2)
    voice "ch1.5_si_003"
    si "…"

    voice "ch1.5_s_006"
    s "Ah… G-good morning… Siesta…"

    voice "ch1.5_si_004"
    si "You two… in the same bed…"

    voice "ch1.5_s_007"
    s "Ah, no, wait!"

    voice "ch1.5_s_008"
    s "I don't know what you're imagining, Siesta, but there's no romance, no {i}lovey-dovey stuff{/i}, nothing like that going on!"

    voice "ch1.5_s_009"
    s "You know how I usually sleep on straw? Well, it's not exactly comfortable, is it?"

    voice "ch1.5_s_010"
    s "So my master told me to take the edge of the bed, and I just did as I was told…"

    voice "ch1.5_s_011"
    s "You know what happens if I disobey. I get punished!"

    voice "ch1.5_s_012"
    s "So even though I really didn't want to, I got into bed with her. And I was thinking, {i}'Oh, what a pain…'{/i} Or something like that."

    pause(1)
    $ dissolve_fx("si_wakeup_2", type="cg")

    voice "ch1.5_si_005"
    si "…Is that so?"

    th "S-scary… It's terrifying how she's still smiling…"

    voice "ch1.5_si_006"
    si "I understand that much. But then whose hand is that clutching your shirt, Saito-san?"

    voice "ch1.5_s_013"
    s "Eh!?{#e}"
    
    th "W-w-why is Louise hanging on to my shirt in her sleep?!"

    voice "ch1.5_s_014"
    s "Th-th-this!"

    # громче
    voice "ch1.5_si_007"
    si "Yes?"

    voice "ch1.5_s_015"
    s "Well, the thing is…"

    $ result = None
    menu:
        "Louise is just half-asleep!":
            voice "ch1.5_s_016"
            s "Louise is just holding on to me in her sleep…"

            voice "ch1.5_s_017"
            s "At this rate, I'll never get out of bed. Heh heh… Something like that… Buying it?"

            voice "ch1.5_si_008"
            si "Oh dear. How awful for you."

            voice "ch1.5_si_009"
            si "I wonder how you managed to win over Miss Vallière of all people… I really am curious."

            voice "ch1.5_s_018"
            s "S-Siesta…"

            voice "ch1.5_l_001"
            l "Mmm…"

            voice "ch1.5_s_019"
            s "Oh, is Louise waking up too?"

            voice "ch1.5_l_002"
            l "Mmm… {i}yaaaawn{/i}… Huh, Saito…?"

        "I'll wake up Louise and let her explain it herself.":
            $ result = "WAKE UP!"

            voice "ch1.5_s_029"
            s "Uh… You know what? I think I'd better let Louise explain this herself."

            voice "ch1.5_s_030"
            s "Louise! Hey, Louise! Please wake up and explain what's going on! I mean, prove I'm innocent!"

            voice "ch1.5_l_006"
            l "Mmm… mm…"

            voice "ch1.5_s_031"
            s "Louise! Come on, wake up!"

            voice "ch1.5_l_007"
            l "Mmm…"

            voice "ch1.5_si_016"
            si "!!!!!"

            $ update_sympathy(-10, char_key="siesta")
            $ tndl(30)

            voice "ch1.5_s_032"
            s "L-Louise?! Hey, I know you're half asleep, but this is too much! Let go! Stop squeezing me!"

            voice "ch1.5_si_017"
            si "Sa… Saito-san…"

            voice "ch1.5_s_033"
            s "Wait, Siesta! You've got it all wrong, I swear!"

            voice "ch1.5_si_018"
            si "To think that you and Miss Vallière had become that close… I had no idea at all."

            th "What am I supposed to do now?!"

            voice "ch1.5_l_002-2"
            l "Mmm… {i}Yawns{/i}… Huh, Saito…?"

        "We need a witness's testimony here!":
            $ result = 'TESTIMONY!!!'

            voice "ch1.5_s_021"
            s "At this juncture, it is my intention to prove my innocence through the testimony of a third party!"

            voice "ch1.5_si_012"
            si "A third party…? But there's only you, me and Miss Vallière here, Saito-san."

            voice "ch1.5_s_022"
            s "I have my partner with me! Hey, Derf!"

            voice "ch1.5_d_001"
            d "What's up, partner? What do you need from me this early in the morning?"

            voice "ch1.5_d_002"
            d "Well, well! A secret tryst with a village girl in a noblewoman's room? You sure like living dangerously, partner!"

            voice "ch1.5_si_013"
            si "W-what?! But I'm not ready for that yet!"

            $ update_sympathy(10, char_key="siesta")
            $ tndl(-30)

            voice "ch1.5_s_023"
            s "No! Don't make it sound like that!"

            voice "ch1.5_d_003"
            d "Tch, what a drag. Anyway, what do you really need?"

            voice "ch1.5_s_024"
            s "You've been keeping an eye on everything in this room the whole time, haven't you?"

            voice "ch1.5_d_004"
            d "Yeah, I suppose."

            voice "ch1.5_s_025"
            s "Do me a favor, will you? Tell Siesta I'm innocent."

            voice "ch1.5_d_005"
            d "Eh?{#e?}"

            voice "ch1.5_s_026"
            s "I'm begging you. My honor is on the line."

            voice "ch1.5_d_006"
            d "Well, aren't you a stickler for doing things right, partner? All right, then."

            voice "ch1.5_d_007"
            d "The young noblewoman gave my partner permission to sleep in her bed."

            voice "ch1.5_d_008"
            d "Said he could share it with her if he didn't mind sleeping on the edge. That's the honest truth."

            voice "ch1.5_si_014"
            si "…Is that really true?"

            voice "ch1.5_s_037"
            s "Yes, yes! It's the truth, so please, try to believe me!"

            voice "ch1.5_d_009"
            d "Well, naturally. Though what dirty thoughts my partner had when he got into that bed is none of my business."

            voice "ch1.5_s_027"
            s "Hey! You could've left that part out!"

            voice "ch1.5_l_001-2"
            l "Mmm…{#ps2_02_1260}"

            voice "ch1.5_s_028"
            s "Oh, Louise, are you awake?"

            voice "ch1.5_l_005"
            l "{i}Yawns{/i}… What are you making such a racket for this early, Saito? You woke me up…"

    $ fade_fx("louise_room")
    pause(1)

    if result == "WAKE UP!":
        $ show_sprites(("l 4 angry", "s 5 sad"))
        voice "ch1.5_l_008"
        l "…Wait, what?! Why are you hugging me?!"

        voice "ch1.5_s_034"
        s "Whaaat?! N-no, I wasn't…!"

        $ scene_fx("hit flash", sound="sfx_0087", duration=(0.3, 3), sprites=("s 5 sad", "si 1 sad"))
        pause(1)

        voice "ch1.5_s_035"
        s "S-so that clears my name, right?"

        voice "ch1.5_si_019"
        si "Y-yes… I'm terribly sorry I doubted you."

        $ show_sprites(("l 4 angry", "si 1 sad",))
        voice "ch1.5_l_009"
        l "Oh, enough about that! What's Siesta doing in my room, anyway?!"
    else:
        $ show_sprites(("l 4 angry", "si 1",))
        pause(0.5)

        if result == 'TESTIMONY!!!':
            voice "ch1.5_l_003-2"
        else:
            voice "ch1.5_l_003"
        l "Wait… what?! What's Siesta doing in my room?!"

    th "Come to think of it, what brings Siesta here so early?"

    $ show_sprites(("l 4 angry", "si 1"))
    voice "ch1.5_si_010"
    si "Oh, right! I came to tell you about that girl."

    $ show_sprites(("s 5 angry", "si 1"))
    voice "ch1.5_s_038"
    s "Eh?{#e?}"

    voice "ch1.5_si_011"
    si "She just woke up! I thought I'd come and let you and Miss Vallière know, Saito-san…"

    $ show_sprites(("s 5 happy", "si 1"))
    voice "ch1.5_s_036"
    s "Really?! I'll be right there!"

    $ show_sprites(("l 4 angry", "si 1"))
    voice "ch1.5_l_010"
    l "H-hey, Saito! Wait for me to get dressed!"

    $ show_sprites(("l 4 angry", "si 1 angry"))
    voice "ch1.5_si_020"
    si "Ah, Saito-san. Please wait!"

    $ show_sprites(None, anim="slide_right") 

    jump ch1_6
    return