# встреча с Гишем
label ch1_8:
    $ fade_fx("hallway_down", new_music="t18", sprites=("g 1"))

    voice "ch1.8_g_001"
    g "Oh? I hear the four of you have been summoned by the Headmaster. What on earth happened?"

    $ show_sprites(("g 1"), mode="big")
    th "Guiche is in Louise's class. He specializes in earth magic, and they call him Guiche the Bronze."
    th "He's a womanizer and a show-off, but you just can't hate the guy."

    $ show_sprites(("l 1", "g 1"))
    voice "ch1.8_l_001"
    l "Well… There was a little accident."

    $ show_sprites(("k 1 happy", "g 1"))
    voice "ch1.8_k_001"
    k "Oh, right. Louise just accidentally destroyed a commoner's room with her magic."
    
    $ show_sprites(("k 1 happy", "g 1 happy"))
    voice "ch1.8_g_002"
    g "Hahaha. Some things never change with Louise."

    $ show_sprites(("l 1 angry", "g 1 happy"))
    voice "ch1.8_l_002"
    l "Tch…!"
    
    th "She's got no comeback, so she's just seething. I'd better get out of here before she explodes."
    
    voice "ch1.8_g_003"
    g "By the way, where's this commoner I've heard so much about? I, Guiche, should like to see her at least once."
    
    $ show_sprites(("l 1 angry", "m 1 sad"))
    voice "ch1.8_m_001"
    m "…"

    $ show_sprites(("l 3 happy", "m 1 sad"))
    voice "ch1.8_l_003"
    l "Say, Montmorency… There's something I'd like to ask you again."
    
    voice "ch1.8_m_002"
    m "W-what is it?"
    
    $ show_sprites(("l 3", "m 1 sad"))
    voice "ch1.8_l_004"
    l "…Why are you looking away, I wonder?"

    voice "ch1.8_m_003"
    m "…Oh, nothing. Just stretching my neck."

    $ show_sprites(("l 3 angry", "m 1 sad"))
    voice "ch1.8_l_005"
    l "I told you to keep your mouth shut! How come everyone knows about it?!"

    $ show_sprites(("l 3 angry", "m 1 happy"))
    voice "ch1.8_m_004"
    m "Ah, ha ha… Sorry, it just slipped out."

    voice "ch1.8_l_006"
    l "What do you mean, 'it slipped out'?! I told you it was a secret! I hate to think what'll happen next."

    $ show_sprites(("g 1 happy", "m 1 happy"))
    voice "ch1.8_g_004"
    g "Eh, why is it a secret? There's no way the beautiful Montmorency would keep things from me!"

    $ show_sprites(("g 1 happy", "m 1 sad"))
    voice "ch1.8_m_005"
    m "…Sorry, Louise. Now, for the first time, I actually regret telling him."

    $ show_sprites(("g 1 sad", "m 1 sad"))
    voice "ch1.8_g_005"
    g "What? Have I done something to offend you?!"

    $ show_sprites(("l 1 sad", "m 1 sad"))
    voice "ch1.8_l_007"
    l "Montmorency. I feel for you."

    $ show_sprites(("s 3 sad", "m 1 sad"))
    voice "ch1.8_s_001"
    s "I agree completely."

    $ show_sprites(("g 1 angry", "m 1 sad"))
    voice "ch1.8_g_006"
    g "Whaaat?! Now you're all against me! What did I do?"

    $ show_sprites(("g 1 angry", "m 1"))
    voice "ch1.8_m_006"
    m "Anyway, let's go check on her later. It's about time I examined her again."
    
    $ show_sprites(("l 1", "m 1"))
    voice "ch1.8_l_008"
    l "Right. I've got class now. Shall we all meet up afterwards?"
    
    voice "ch1.8_m_007"
    m "It’s fine with me."
   
    $ show_sprites(("g 2 happy", "m 1"))
    voice "ch1.8_g_007"
    g "I’m fine with that as well."

    $ show_sprites(("k 1", "t 1"),  anim_in="slide_right", anim_out="slide_right")
    voice "ch1.8_k_002"
    k "Understood."
    t "…"

    $ show_sprites(("s 3"),  anim_in="slide_right", anim_out="slide_right")
    voice "ch1.8_s_002"
    s "…Fine by me too, I guess."

    th "Classes… They’re useless to me. It’s just lessons on this world’s magic and history, after all."
    th "Sorry, Louise, but I think I'll slip out for a bit."

    $ scene_fx("", "hallway", new_music="t3", hide=True, window_hide=True)

    $ sprite_choice([
        {"char": "tabitha",      "text": "Library", "target": "library_ch1_8"},
        {"char": "kirche",      "text": "Kirche's Room", "target": "k_room_ch1_8"},
        {"char": "haruna",      "text": "Louise's Room", "target": "l_room_ch1_8"},
        {"text": "Hallway",       "target": "hallway_ch1_8"},
    ], background="images/bg/hallway.webp")

    jump ch1_9
    return

label library_ch1_8:
    $ fade_fx("library", new_music="t8")
    $ show_sprites(("s 1"))

    voice "ch1.8_s_003"
    s "Not a sound… Libraries are quiet no matter what world you're in."

    voice "ch1.8_s_004"
    s "Oh, what's that?"

    $ fade_fx("t_library_read", type="cg")
    voice "ch1.8_s_005"
    s "Yo, Tabitha."
    t "…"
    $ update_sympathy(30, char_key="tabitha")

    th "Huh, I wonder if she didn't hear me."

    voice "ch1.8_s_006"
    s "Hey, Tabitha!"

    $ dissolve_fx("t_library_read_2", type="cg")
    voice "ch1.8_t_001"
    t "…Keep quiet."

    voice "ch1.8_s_007"
    s "Ah, sorry.{#var2}"

    $ dissolve_fx("t_library_read", type="cg")
    pause(0.5)
    play sound sfx_0072
    t "…"
    th "She's gotten absorbed in her book again."

    voice "ch1.8_s_008"
    s "Tabitha? Tabitha-san, hellooo?"

    play sound sfx_0072
    pause(0.5)
    t "…"
    th "Wow. You've got to admire her ability to tune me out."
    th "What's so fascinating about that book, anyway?"

    menu:
        "See what's in the book":
            th "Maybe I'll take a peek over her shoulder…"
            
            voice "ch1.8_s_009"
            s "Well now, what do we have here…?"

            voice "ch1.8_s_010"
            s "…?"

            voice "ch1.8_s_011"
            s "Can't read a word of this."
            th "Oh, right. I can understand what people say here, but I can't read a single letter."
            
            $ dissolve_fx("t_library_read_2", type="cg")
            voice "ch1.8_t_002"
            t "…A survey of recent theories and debates in various countries on the unusual effects of layering Fire magic over Wind magic."
            
            voice "ch1.8_s_012"
            s "Eh?{#e?}"

            voice "ch1.8_t_003"
            t "…So there's no point in you reading it."

            voice "ch1.8_s_013"
            s "Ah… I see."
            th "I can't even read the alphabet, and it's a paper on magic to boot. Yeah, not much use to me."
            
            voice "ch1.8_s_014"
            s "Sorry for disturbing you."

            voice "ch1.8_t_004"
            t "…No problem."

        "Snatch the book":
            th "Let's see what's written here… I suppose I'll just borrow it for a moment."
            
            voice "ch1.8_s_009-2"
            s "Well now, what do we have here…?"

            $ dissolve_fx("t_library_read_3", duration=2.0, type="cg")
            t "…"

            $ update_sympathy(-15, char_key="tabitha")
            $ tndl(30)

            voice "ch1.8_s_010-2"
            s "…?"

            voice "ch1.8_s_021"
            s "What the heck is this? I can't make out a single word of what's written here."

            th "Oh, right. I can understand what people say here, but I can't read a single letter."
            
            $ dissolve_fx("t_library_read_4", type="cg")
            voice "ch1.8_t_002-2"
            t "…A survey of recent theories and debates in various countries on the unusual effects of layering Fire magic over Wind magic."
            
            voice "ch1.8_s_012-2"
            s "Eh?{#e?}"

            voice "ch1.8_t_003-2"
            t "…You don't need to understand it."

            voice "ch1.8_s_013-2"
            s "Ah… I see."
            th "I can't even read the alphabet, and it's a paper on magic to boot. Yeah, not much use to me."
            
            voice "ch1.8_s_022"
            s "My bad for interrupting. Here's the book."

            $ dissolve_fx("t_library_read", type="cg")
            t "…"
            th "I can't tell from her face… Could she be mad at me?"
            th "Come to think of it, anyone would be annoyed if I snatched a book out of their hands mid-page. Did I mess up?"

        "Ask what the book is about":
            th "Maybe I should ask Tabitha what's written in it?"
            
            voice "ch1.8_s_017"
            s "Hey, what's actually written in this thing?"

            voice "ch1.8_t_005"
            t "…You don't need to know."
            
            $ update_sympathy(15, char_key="tabitha")
            $ tndl(-30)
            
            voice "ch1.8_s_018"
            s "…Well, maybe you're right, but…"
            th "Come to think of it, I can't read the writing anyway."

            voice "ch1.8_s_019"
            s "Um… Could you at least tell me what it's about?"
            
            t "…"

            voice "ch1.8_s_020"
            s "I guess that's a no?"

            $ dissolve_fx("t_library_read_2", type="cg")
            voice "ch1.8_t_002-3"
            t "…A survey of recent theories and debates in various countries on the unusual effects of layering Fire magic over Wind magic."
            
            voice "ch1.8_s_012-3"
            s "Eh?{#e?}"

            voice "ch1.8_t_003-3"
            t "…So there's no point in you reading it."

            voice "ch1.8_s_013-3"
            s "Ah… I see."
            th "I can't even read the alphabet, and it's a paper on magic to boot. Yeah, not much use to me."
            
            voice "ch1.8_s_014-3"
            s "Sorry for disturbing you."

            $ dissolve_fx("t_library_read", type="cg")
            voice "ch1.8_t_006"
            t "…Not really."
            th "Maybe I shouldn't have been so persistent… She doesn't seem all that angry, though."

    voice "ch1.8_s_015"
    s "Well then, I'll be going."

    t "…"
    th "I think she just gave me a little nod… Is that her way of saying okay?"
    
    voice "ch1.8_s_016"
    s "Well, whatever."

    return

label k_room_ch1_8:
    $ fade_fx("hallway_down", new_music="t7")
    $ show_sprites('s 1', anim="slide_right") 

    play sound sfx_0082
    pause(1)
    
    voice "ch1.8_s_023"
    s "Kirche, are you there?"

    voice "ch1.8_k_003"
    k "Oh, Darling? The door isn't locked. Feel free to come in."

    voice "ch1.8_s_024"
    s "Well then, excuse me!"

    call open_door("right", "room") from _call_open_door_3

    $ show_sprites(("k 3 happy", "s 1"), anim="slide_right")

    voice "ch1.8_k_004"
    k "Come in! What a surprise. To what do I owe the pleasure?"
    
    $ update_sympathy(20, char_key="kirche")

    voice "ch1.8_s_025"
    s "Oh, I just dropped by to… uh…"
    voice "ch1.8_s_026"

    $ show_sprites(("k 3 happy", "s 1 angry"))
    s "Wh-wh-WHAT?!"

    $ show_sprites(("k 3 angry", "s 1 angry"))
    voice "ch1.8_k_005"
    k "Huh? What's wrong?!"

    voice "ch1.8_s_027"
    s "What are you wearing?!"

    $ show_sprites(("k 3", "s 1 angry"))
    voice "ch1.8_k_006"
    k "Huh? Is something wrong with this outfit?"

    voice "ch1.8_s_028"
    s "What do you mean, 'is something wrong'?!"
    
    menu:
        "Act like a gentleman and close my eyes.":
            th "R-right. A gentleman would close his eyes in a situation like this. And I'm a gentleman!"

            $ fade_fx("black")
            voice "ch1.8_k_007"
            k "Why, Darling, what's the matter? Why'd you close your eyes all of a sudden?"

            voice "ch1.8_s_029"
            s "Anyway, hurry up and get dressed. I've got my eyes closed. If you want, I can even step outside."
            
            voice "ch1.8_k_008"
            k "Oh, you really don't need to worry about that. I'm staying like this as long as I'm in my room anyway."
            
            voice "ch1.8_s_030"
            s "Well, I agree you're free to dress however you want in your own room, but… I'm still a guy, after all."
            
            voice "ch1.8_k_009"
            k "Ah… don't tell me you're turned on?"
            
            voice "ch1.8_s_031"
            s "I'm afraid of the consequences if I answer honestly, so I invoke my right to remain silent!"
            
            voice "ch1.8_k_010"
            k "Consequences…? Oh, you're afraid Louise will find out!"
            
            voice "ch1.8_s_032"
            s "…I didn't say anything, you know?"
            
            voice "ch1.8_k_011"
            k "Well, fine then. Anyway, how long are you going to keep your eyes closed?"
            
            voice "ch1.8_s_033"
            s "How long? Well, until you get dressed, obviously…"
            
            voice "ch1.8_k_012"
            k "Hup!"
            
            stop music fadeout 1.0
            pause(1.0)
            $ play_bgm("t29", fadein=1.0)
            
            th "Wha—?! What's this pressing against my chest? Two soft, warm… Oh, bliss!"
            
            voice "ch1.8_k_013"
            k "Hehe… Still going to keep your eyes shut?"
            
            voice "ch1.8_s_034"
            s "Ugh—!? No good, I can't hold back anymore!"

            $ fade_fx("room", sprites=("k 3", "s 1 sad"))

        "Take this opportunity to get a good look.":
            th "Th-this is my chance! Might as well enjoy the view… I mean, observe!"
            th "…Staaare…"

            $ show_sprites(("k 3 happy", "s 1 angry"))

            voice "ch1.8_k_015"
            k "…My, my?"

            $ update_sympathy(10, char_key="kirche")
            $ tndl(-30)

            th "Now that I get a good look… Wow. Talk about an hourglass figure!"
            
            voice "ch1.8_k_016"
            k "Fufu, what do you think? Are you getting turned on?"

            $ show_sprites(("k 3 happy", "s 1 shy"))
            
            voice "ch1.8_s_037"
            s "Yeah, a lot…"
            
            voice "ch1.8_k_017"
            k "Oh my, aren't you honest."

            $ show_sprites(("k 3 shy", "s 1 shy"))

            voice "ch1.8_k_018"
            k "In that case, want to get a closer look?"

            stop music fadeout 1.0
            pause(1)
            $ play_bgm("t29", fadein=1.0)
            $ show_sprites(("k 3 shy", "s 1 angry"))
            
            voice "ch1.8_s_038"
            s "E-e-even closer… What?"

            $ show_sprites(("k 3 happy", "s 1 angry"))

            voice "ch1.8_k_019"
            k "I'm teasing, Darling. Let's leave each other wanting more for today, shall we?"
            
            $ show_sprites(("k 3 happy", "s 1"))
            voice "ch1.8_s_039"
            s "Uh… yeah…"

        "Scold her.":
            stop music fadeout 1.0
            pause(1.0)
            $ play_bgm("t29", fadein=1.0)

            voice "ch1.8_s_040"
            s "You can't just let people see you dressed like that! A girl your age ought to know better!"
            
            $ show_sprites(("k 3 angry", "s 1 angry")) 
            voice "ch1.8_k_020"
            k "What's the big deal? It's perfectly fine, isn't it?"

            $ update_sympathy(-10, char_key="kirche")
            $ tndl(30)
            
            voice "ch1.8_s_041"
            s "It's not okay! You should just wear your uniform like a normal person!"
            
            voice "ch1.8_k_021"
            k "No way! It's just too hot, that's all!"
            
            $ show_sprites(("k 3 angry", "s 1 sad")) 
            voice "ch1.8_s_042"
            s "Is it really that hot?"
            
            voice "ch1.8_k_022"
            k "It certainly is!"
            
            voice "ch1.8_s_043"
            s "Well, I guess there's no helping it then…"

    voice "ch1.8_s_044"
    s "A-anyway. I shall now take my leave."

    $ show_sprites(("k 3 shy", "s 1 sad"))
    
    voice "ch1.8_k_014"
    k "Oh, Darling, you're so sweet when you're shy. Come see me again!"

    play sound sfx_0057
    $ ps2_wait_se0()
    call open_door("left", scripted_audio=True) from _call_open_door_4
    pause 1.0
    play sound sfx_0058

    $ fade_fx("hallway_down")
    $ show_sprites(("s 1 angry"), anim="slide_left") 
    
    th "Huff… huff… huff… Th-that was close!"
    
    th "I almost let my raging teenage hormones get the better of me…"
    
    voice "ch1.8_s_045"
    $ show_sprites(("s 1 sad")) 
    s "…I'd better just head back."

    return

label l_room_ch1_8:
    $ fade_fx("louise_room", new_music="t10", sprites=("ha 3 shy"))
    voice "ch1.8_ha_001"
    ha "Ah…"

    $ update_sympathy(20, char_key="haruna")   

    $ show_sprites(("ha 3 shy", "s 1"), anim="slide_right") 
    
    voice "ch1.8_s_046"
    s "H-hey there."

    voice "ch1.8_s_047"
    s "Are you sure you should be up? If you're tired, maybe you should lie down and rest."

    $ show_sprites(("ha 3", "s 1")) 
    voice "ch1.8_ha_002"
    ha "No, I'm fine. I think I can manage this much."

    voice "ch1.8_s_048"
    s "R-right."

    voice "ch1.8_ha_003"
    ha "Yeah.{#um}"

    $ show_sprites(("ha 3", "s 1 shy"))
    voice "ch1.8_s_049"
    s "…"

    $ show_sprites(("ha 3 shy", "s 1 shy")) 
    ha "…"

    $ show_sprites(("ha 3 shy", "s 3 sad")) 

    th "Ugh, this is awkward! How am I supposed to keep the conversation going?!"
    th "Even though there's so much I want to ask, I just don't know where to start…"

    voice "ch1.8_ha_004"
    ha "U-um…{#ellip_014_a}"

    $ show_sprites(("ha 3 shy", "s 3 shy")) 
    voice "ch1.8_s_050"
    s "Ah, um…"

    $ show_sprites(("ha 3 sad", "s 3 shy")) 
    voice "ch1.8_ha_005"
    ha "Ah, sorry.{#ver2}"

    $ show_sprites(("ha 3 sad", "s 3 sad")) 
    voice "ch1.8_s_051"
    s "Ah, no, p-please go ahead."

    $ show_sprites(("ha 3 shy", "s 3 sad")) 
    voice "ch1.8_ha_006"
    ha "Oh, no, you go first, Hiraga-kun."

    $ show_sprites(("ha 3 shy", "s 3 shy")) 
    voice "ch1.8_s_052"
    s "No, not at all… You can go first."

    th "Aaargh! This is so awkward!"
    
    voice "ch1.8_ha_007"
    ha "Ah… um, well… It's really nothing, so…"

    voice "ch1.8_s_053"
    s "Nah, same here… yeah." 

    ha "…"

    voice "ch1.8_s_054"
    s "…"

    voice "ch1.8_s_055"
    s "Hey, um… There's something I want to ask you."
    
    stop music fadeout 1.0
    pause(1.0)
    $ play_bgm("t29", fadein=1.0)
    $ show_sprites(("l 1 angry", "s 3 shy")) 

    voice "ch1.8_l_009"
    l "What is it? What do you want to ask?"

    $ show_sprites(("l 1 angry", "s 3 angry")) 
    voice "ch1.8_s_056"
    s "Wha—whoa?!"

    $ show_sprites(("l 1 angry", "s 1 angry")) 
    voice "ch1.8_s_057"
    s "Louise, where did you come from!? I thought you said you were going to class?"

    $ show_sprites(("l 1 happy", "s 1 angry")) 
    voice "ch1.8_l_010"
    l "Well, a certain someone was acting suspiciously, so I came back to see what was going on. Looks like I was right to check!"


    $ show_sprites(("l 3 angry", "s 1 angry")) 
    voice "ch1.8_l_011"
    l "And just what were you up to while your master was in class?"

    $ show_sprites(("l 3 angry", "s 3 sad")) 
    voice "ch1.8_s_058"
    s "Uh, um…{#eto}"

    menu:
        "I thought I might clean the room a bit...":
            voice "ch1.8_s_059"
            s "Well, see, I just remembered I hadn't cleaned the room yet today."

            $ show_sprites(("l 3 angry", "s 1 happy"))
            voice "ch1.8_s_060"
            s "I thought I'd get it done while my master was hard at work studying…"

            $ show_sprites(("l 3 happy", "s 1 happy"))
            voice "ch1.8_l_012"
            l "Oh, really?{#ver2}"

            $ tndl(30)
            voice "ch1.8_s_061"
            s "Yeah, yeah.{#dada}"

            voice "ch1.8_l_013"
            l "What a commendable attitude for a familiar."

            voice "ch1.8_s_062"
            s "Heh-heh, maybe."

            voice "ch1.8_l_014"
            l "But why the need for secrecy, I wonder…?"

            $ show_sprites(("l 3 happy", "s 3 happy"))
            voice "ch1.8_s_063"
            s "But a good familiar doesn't wait for his master to ask, does he?"

            $ show_sprites(("l 3", "s 3 happy"))
            voice "ch1.8_l_015"
            l "Hmm… Well, I'll take your word for it this time."

            $ show_sprites(("ha 3 sad", "s 3 happy"))
            voice "ch1.8_ha_008"
            ha "Hiraga-kun… Totally whipped…"

            $ show_sprites(("ha 3 sad", "s 1 sad"))
            voice "ch1.8_s_066"
            s "Wh-what?! No, that's not true… At least, I'd like to think it isn't."

        "There's something I want to ask Haruna right away...":
            $ show_sprites(("l 3 angry", "s 1"))
            voice "ch1.8_s_070"
            s "I had something I needed to ask Haruna right away. I couldn't just wait until class ended."

            $ show_sprites(("ha 3 shy", "s 1"))
            voice "ch1.8_ha_013"
            ha "Hiraga-kun…"

            $ update_sympathy(10, char_key="haruna")
            $ tndl(-30)

            $ show_sprites(("l 1 angry", "s 1"))
            voice "ch1.8_l_022"
            l "Hmmm. So what exactly do you want to ask? Go ahead and ask it right now, with me watching."

            $ show_sprites(("l 1 angry", "s 1 sad"))
            voice "ch1.8_s_071"
            s "W-well, the thing is… My mind's gone blank. That's the problem."

            $ show_sprites(("l 3 angry", "s 1 sad"))
            voice "ch1.8_l_023"
            l "See? You wanted to ask her something you didn't want me to hear!"

            voice "ch1.8_s_072"
            s "E-eh, what!? W-wait a minute…"

            $ show_sprites(("l 2 angry", "s 1 sad"))
            voice "ch1.8_l_024"
            l "Enough excuses!"


            $ scene_fx("blow flash", sound="sfx_0095", duration=(0.5, 4), sprites=("l 1", "s 1 sad"), stop_music=True, music_fadeout=4.0)
            pause(1)

        "Just because.":
            voice "ch1.8_s_067"
            s "Um… I just felt like it."

            voice "ch1.8_l_018"
            l "Huh?{#a}"

            $ show_sprites(("ha 3 angry", "s 3 sad"))
            voice "ch1.8_ha_009"
            ha "Eh?{#e?}"

            $ show_sprites(("ha 3 angry", "s 1"))
            voice "ch1.8_s_068"
            s "Really! I just felt like coming here. No particular reason."

            $ show_sprites(("ha 3 sad", "s 1"))
            voice "ch1.8_ha_010"
            ha "Hiraga-kun…"

            $ update_sympathy(-10, char_key="haruna")

            $ show_sprites(("l 3 angry", "s 1"))
            voice "ch1.8_l_019"
            l "What kind of answer is that? At least come up with a decent excuse!"

            $ show_sprites(("l 3 angry", "s 3 sad"))
            voice "ch1.8_s_069"
            s "Even if you tell me to think of one…"

            $ show_sprites(("l 1 sad", "s 3 sad"))
            voice "ch1.8_l_020"
            l "Honestly… I feel silly getting so worked up over an idiot like him."

            $ show_sprites(("l 1 sad", "ha 3 sad"))
            voice "ch1.8_ha_011"
            ha "That's right. Louise-san is absolutely correct."

            voice "ch1.8_l_021"
            l "Don't you think?"

            voice "ch1.8_ha_012"
            ha "Yes."

            $ show_sprites(("l 1 sad", "s 1 sad"))
            th "Huh, why are you two agreeing all of a sudden?!"

    stop music fadeout 1.0
    pause(1.0)
    $ show_sprites(("l 1", "s 1 sad")) 
    $ play_bgm("t18", fadein=1.0)

    voice "ch1.8_l_016"
    l "Oh, never mind. It's too late for me to go back to class now. Let's wait here until the others come."

    $ show_sprites(("l 1", "s 1 angry"))
    voice "ch1.8_s_064"
    s "Huh?{#eee}" 

    $ show_sprites(("l 1 angry", "s 1 angry"))
    voice "ch1.8_l_017"
    l "Any complaints?"

    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch1.8_s_065"
    s "…None at all."

    return


label hallway_ch1_8:
    $ fade_fx("hallway_down", new_music="t28", music_fadein=1.0)
    
    $ show_sprites(("s 1"))
    voice "ch1.8_s_073"
    s "…"
    th "Looks like I don't know anyone here."
    voice "ch1.8_s_074"
    s "…"
    th "Then again, I don't really have any business here. I suppose I should just head back."    

    stop se1
    stop music fadeout 1.0
    return
