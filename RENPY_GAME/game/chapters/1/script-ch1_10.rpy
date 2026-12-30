# утро. с кем его провести
label ch1_10:
    $ fade_fx("sky", new_music="t18", music_fadein=0.0, type="cg")
    play sound sfx_0069
    
    th "Ahhh… Hmm, what a nice morning."
    th "Louise got ready and went off somewhere… Mmm, what a great morning."
    th "Well then… what should I do next?"
    stop se1
    stop music fadeout 1.0
    pause 1.0

    # Дэре/тундэре-событие вместо даты — как date() в SCENE_0003.txt:2551-2585:
    # zero_tundele >= 211 → getDeleScene() (chapter_91, дэре), < 40 → getTunScene()
    # (chapter_90, тундэре). Слот выбирает tndl_pick() (как getTunDeleScene():
    # :2485-2529, при нулевых событиях — ровно 1/6); слот 0 дэре = кормёжка (sp_l1).
    # Остальные дэре-слоты 1..5 и весь тундэре-блок (ошейник, chapter_90) не
    # портированы → при их выпадении дата идёт обычной линией;
    # тундэре-блок — в плане портирования (отчёт reports/ch1_sympathy_fix.md).
    # Тундэре-ветка (PS2 date(): zero_tundele < 40 → getTunScene()).В
    if zero_tundele < 40:
        $ tndl_shown = tndl_call_extra(True, zero_tun_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch2
    if zero_tundele >= 211:
        $ tndl_shown = tndl_call_extra(False, zero_dele_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch2

    $ play_bgm("t3")

    $ portrait_choice([
        {"char": "louise",   "text": "Go on a date with Louise",     "target": "date_louise_1"},
        {"char": "siesta",   "text": "Go on a date with Siesta",    "target": "date_siesta_1"},
        {"char": "tabitha",  "text": "Go on a date with Tabitha",    "target": "date_tabitha_1"},
        {"char": "kirche",   "text": "Go on a date with Kirche",     "target": "date_kirche_1"},
        {"char": "haruna",   "text": "Go on a date with Haruna",     "target": "date_haruna_1"},
    ])

    $ fade_fx("black")
    stop music fadeout 1.0
    jump ch2 
    return

label date_louise_1:
    $ fade_fx("louise_room", new_music="t5")
    # （そうだな、放っとくとなにかとうるさいし、 / ここはご主人様に声かけてみるか）
    th "My master'll only complain if I ignore her. Maybe I'll go see what she's up to."
    $ show_sprites(("s 1"))
    voice "ch1.10_s_001"
    s "Hey, Louise! You in there?"

    $ show_sprites(("l 6", "s 1"))
    voice "ch1.10_l_001"
    l "What? Do you need something?"

    $ update_sympathy(20, char_key="louise")

    $ show_sprites(("l 6", "s 1 shy"))
    voice "ch1.10_s_002"
    s "Huh… oh…"

    voice "ch1.10_l_002"
    l "What? What's the matter with you? Standing there like a statue."

    $ show_sprites(("l 6", "s 3 shy"))
    voice "ch1.10_s_003"
    s "No, no, never mind… well, actually…"


    th "That's not what she usually wears. I don't think I've ever seen Louise in casual clothes before…"
    th "It's strange… just changing her outfit makes her seem like a completely different person."

    $ show_sprites(("l 6 angry", "s 3 shy"))
    voice "ch1.10_l_003"
    l "Hey, Saito!"

    $ show_sprites(("l 6 angry", "s 1"))
    voice "ch1.10_s_004"
    s "Huh? Oh, what?"

    voice "ch1.10_l_004"
    l "Don't give me that 'what'! Haven't you got anything to say?"

    $ show_sprites(("l 6 angry", "s 1 sad"))
    voice "ch1.10_s_005"
    s "Like, what exactly am I supposed to say…?"

    voice "ch1.10_l_005"
    l "Geez!"

    voice "ch1.10_l_006"
    l "You're my familiar! When you see your master in a new outfit, the least you can do is tell her what you think!"

    voice "ch1.10_s_006"
    s "An opinion, huh…"
    menu:
        "You look really beautiful.":
            $ show_sprites(("l 6 angry", "s 3 shy"))
            voice "ch1.10_s_007"
            s "You look really beautiful."

            $ show_sprites(("l 6 shy", "s 3 shy"))
            voice "ch1.10_l_007"
            l "Huh? W-where did that come from…?"

            $ update_sympathy(10, char_key="louise")

            voice "ch1.10_s_008"
            s "You're the one who put me on the spot. I just told you what I honestly thought."

            voice "ch1.10_l_008"
            l "H-honestly…? Oh, I-I see. Th-thank you."

            voice "ch1.10_s_009"
            s "Well, I don't think you need to thank me for that."

            $ show_sprites(("l 6 angry", "s 3 shy"))
            voice "ch1.10_l_009"
            l "Ugh… It's fine! Just stay quiet!"


        "You don't seem like Louise.":
            $ show_sprites(("l 6 angry", "s 1"))
            voice "ch1.10_s_015"
            s "It's like you're a whole different Louise."

            voice "ch1.10_l_014"
            l "What's that supposed to mean?! Are you saying clothes like this don't suit me?!"

            voice "ch1.10_s_016"
            s "No, I think it suits you. It's just that I'm not at all used to seeing you dressed like that…"

            $ show_sprites(("l 6 angry", "s 3"))
            voice "ch1.10_s_017"
            s "It just doesn't feel like you're the Louise I'm used to."

            $ show_sprites(("l 6 shy", "s 3"))
            voice "ch1.10_l_015"
            l "U-um…?"

            $ show_sprites(("l 6 angry", "s 3"))
            voice "ch1.10_l_016"
            l "So you're saying I don't look like my usual self!?"

            voice "ch1.10_s_018"
            s "I guess so, now that you mention it. Maybe I'm just not used to it… I think I like your usual outfit best."

            voice "ch1.10_l_017"
            l "I went out of my way to show you my new outfit, and that's all you have to say!?"

        "I don't really get it.":
            voice "ch1.10_s_012"
            s "I don't really get it."

            $ show_sprites(("l 6 sad", "s 1 sad"))
            voice "ch1.10_l_011"
            l "…Huh?{#a?}"

            $ update_sympathy(-10, char_key="louise")

            voice "ch1.10_s_013"
            s "I mean, I don't know anything about women's clothes, so when you ask me what I think, I just don't know what to tell you."

            voice "ch1.10_l_012"
            l "S-Surely you have something to say. Like, 'You look cute,' 'You look pretty,' or 'It suits you'—something like that."

            $ show_sprites(("l 6 sad", "s 3 sad"))
            voice "ch1.10_s_014"
            s "But what am I supposed to say?"

            $ show_sprites(("l 6 angry", "s 3 sad"))
            voice "ch1.10_l_013"
            l "Ugh… that's enough! You're so dense!"

    $ show_sprites(("l 6 angry", "s 1 sad"))
    voice "ch1.10_s_010"
    s "…Huh? What are you mad about?"

    voice "ch1.10_l_010"
    l "Figure it out yourself! Just get out of here!"

    voice "ch1.10_s_011"
    s "Ah… yeah."

    play sound sfx_0057
    $ ps2_wait_se0()
    call open_door("right", "hallway", scripted_audio=True) from _call_open_door
    play sound sfx_0056
    $ show_sprites(("s 1 sad"))

    th "Did I say something wrong…?"  

    return

label date_siesta_1:
    $ fade_fx("forest", new_music="t6", sprites=("si 1", "s 1"))
    # （そうだな、仕事が休みのようなら、 / シエスタを誘ってみるか）
    th "If Siesta's got the day off, maybe I'll ask her along."
    voice "ch1.10_si_001"
    si "Sorry to make you come all this way with me, Saito-san."

    $ update_sympathy(20, char_key="siesta")

    $ show_sprites(("si 1", "s 1 happy"))
    voice "ch1.10_s_020"
    s "It's okay. I was the one who decided to tag along, even though you were busy with work."

    $ show_sprites(("si 1", "s 1"))
    voice "ch1.10_s_021"
    s "Do you always come out here in the woods on your own?"

    voice "ch1.10_si_002"
    si "Yes. Since this area is close to the Academy, there's no particular danger."

    voice "ch1.10_s_022"
    s "Hmm. Siesta, it seems like you're always working."

    $ show_sprites(("si 1 happy", "s 1"))
    voice "ch1.10_si_003"
    si "Well, it's my job. And I do get plenty of breaks, you know."

    voice "ch1.10_si_004"
    si "So I'm fine. Besides, Saito-san, you work nonstop too, don't you?"

    $ show_sprites(("si 1 happy", "s 3 happy"))
    voice "ch1.10_s_023"
    s "Ah, well, I'm basically a househusband, so I don't really think much of it."

    $ show_sprites(("si 1", "s 3 happy"))
    voice "ch1.10_si_005"
    si "{i}Oh…{/i} Ah, there! Saito-san, I found some!"

    $ show_sprites(("si 1", "s 1 happy"))
    voice "ch1.10_s_024"
    s "Oh, wild greens?"

    voice "ch1.10_si_006"
    si "Yes. I often come here to pick wild greens. What I find depends on the season."

    $ show_sprites(("si 1 happy", "s 1 happy"))
    voice "ch1.10_si_007"
    si "The nobles don't seem to care for them, but we often use them in our cooking. If they're prepared properly, they're actually pretty good."

    voice "ch1.10_s_025"
    s "I see…{#ellip_007_a}"

    menu:
        "You'll make an excellent wife.":
            $ show_sprites(("si 1 happy", "s 3"))
            voice "ch1.10_s_026"
            s "I have to say, I'm impressed. Siesta, you'd make a good wife."

            $ show_sprites(("si 4 shy", "s 3"))
            voice "ch1.10_si_008"
            si "Huh?{#e}"

            $ update_sympathy(10, char_key="siesta")

            $ show_sprites(("si 4 shy", "s 1"))
            voice "ch1.10_s_027"
            s "Hm? What's wrong?"

            $ show_sprites(("si 1 shy", "s 1"))
            voice "ch1.10_si_009"
            si "U-Um… S-Saito-san, what did you just say…?"

            voice "ch1.10_s_028"
            s "I said you'd make a great wife. You're a good cook, you're handy around the house, and I can always count on you…"

            voice "ch1.10_s_029"
            s "Whoever marries you is going to be one lucky guy."

            $ show_sprites(("si 4 shy", "s 1"))
            voice "ch1.10_si_010"
            si "O-oh, Saito-san, you do say the sweetest things…"

            $ show_sprites(("si 4 shy", "s 1 sad"))
            voice "ch1.10_s_030"
            s "What's wrong, Siesta? Your face looks kind of red."

            voice "ch1.10_si_011"
            si "I-I… um… N-next time, I'll make you something with these greens too, Saito-san!"

            $ show_sprites(("si 4 shy", "s 1"))
            voice "ch1.10_s_031"
            s "Huh? Yeah, I'll look forward to it."

        "You're pretty thrifty.":
            voice "ch1.10_s_036"
            s "You're pretty thrifty, Siesta."

            $ show_sprites(("si 1", "s 1 happy"))

            voice "ch1.10_si_017"
            si "Well, it's not so much that… It just seems a shame to let perfectly good food go to waste."

            $ update_sympathy(-10, char_key="siesta")

            $ show_sprites(("si 1", "s 3"))
            voice "ch1.10_s_037"
            s "I think that's what you call being thrifty, though."

            voice "ch1.10_si_018"
            si "I-Is that so?"

            $ show_sprites(("si 1", "s 1"))
            voice "ch1.10_s_038"
            s "Yeah.{#var2}"

            $ show_sprites(("si 4 sad", "s 1"))
            voice "ch1.10_si_019"
            si "I see… I thought this was just normal."

        "Is it any good?":
            voice "ch1.10_s_033"
            s "Does it taste good?"

            voice "ch1.10_si_014"
            si "It does! I know, I'll make you some next time."

            voice "ch1.10_s_034"
            s "Really? Is that okay?"

            $ show_sprites(("si 4 shy", "s 1 happy"))
            voice "ch1.10_si_015"
            si "Of course. You seem to like our home cooking, Saito-san."

            $ show_sprites(("si 4 happy", "s 1 happy"))
            voice "ch1.10_si_016"
            si "My mother and the others taught me all sorts of ways to cook wild greens. You'll have plenty to choose from!"

            voice "ch1.10_s_035"
            s "Oh, that's something to look forward to."

    $ show_sprites(("si 1", "s 1"))
    voice "ch1.10_si_012"
    si "Come on, let's keep picking and take plenty home!"

    $ show_sprites(("si 1", "s 3 happy"))
    voice "ch1.10_s_032"
    s "Got it. I'll carry the wild greens we pick, so don't hold back."

    $ show_sprites(("si 1 happy", "s 3 happy"))
    voice "ch1.10_si_013"
    si "Thank you! Hee hee… Then I'll pick plenty today!"

    return

label date_tabitha_1:
    $ fade_fx("room_empty", new_music="t8", sprites=("s 1"))

    # （そうだな、こんないい天気だし、 / たまにはタバサも誘って外に出てみようかな）
    th "It's such a nice day. Maybe I'll ask Tabitha to come out for a walk with me for a change."
    voice "ch1.10_s_039"
    s "Yo, Tabitha."

    $ fade_fx("t_library_read_2", type="cg")
    voice "ch1.10_t_001"
    t "…What do you want?"

    $ update_sympathy(30, char_key="tabitha")

    voice "ch1.10_s_040"
    s "Well, nothing in particular. But since I'm here, want to go somewhere together?"

    voice "ch1.10_t_002"
    t "…I'd rather read a book."

    voice "ch1.10_s_041"
    s "Ah… I see.{#ps2_02_3097}"

    th "Books, huh… I still can't read the writing here."

    $ dissolve_fx("t_library_read", type="cg")
    t "…"

    th "Wait, that's it? She's already gone back to her book!"

    play sound sfx_0072
    t "…"

    voice "ch1.10_s_042"
    s "…Hey. Is there anything I can help you with?"

    voice "ch1.10_t_003"
    t "…I can do everything I need to with magic. So, no."

    voice "ch1.10_s_043"
    s "Is that so?{#ver2}"

    play sound sfx_0072
    $ ps2_wait_se0()

    voice "ch1.10_t_004"
    t "…Yes."

    th "Still… I'll feel like an idiot if I just turn around and leave."

    voice "ch1.10_s_044"
    s "Oh, that's right."

    menu:
        "Let me turn the pages for you.":
            voice "ch1.10_s_045"
            s "Want me to turn the pages for you?"

            voice "ch1.10_t_005"
            t "…No."

            voice "ch1.10_s_046"
            s "Don't be shy."

            $ dissolve_fx("t_library_read_2", type="cg")

            voice "ch1.10_t_006"
            t "…I don't think you could keep up with me."

            voice "ch1.10_s_047"
            s "Hmph. When you put it that way, I guess I'm not so sure."

            voice "ch1.10_s_048"
            s "Then I'll watch you for a while so I can get a feel for your pace, Tabitha."


            voice "ch1.10_t_007"
            t "…Yes."

            $ dissolve_fx("t_library_read", type="cg")
            play sound sfx_0072
            t "…"

            play sound sfx_0072
            t "…"

            th "Hmm. I don't really get it, but she reads at a pretty fast pace."

            play sound sfx_0072
            t "…"

            play sound sfx_0072
            t "…"

            voice "ch1.10_s_049"
            s "Come to think of it, what kind of book is this?"

            voice "ch1.10_t_008"
            t "…A spellbook."

            voice "ch1.10_s_050"
            s "I see."

            play sound sfx_0072
            t "…"

            th "You know, just watching Tabitha read is kind of nice."

            play sound sfx_0072
            t "…"

        "Let me hold you.":
            voice "ch1.10_s_059"
            s "Want me to pick you up?"

            voice "ch1.10_t_011"
            t "…No."

            $ update_sympathy(-15, char_key="tabitha")

            voice "ch1.10_s_060"
            s "Don't be shy."

            voice "ch1.10_t_012"
            t "…I'm not."

            voice "ch1.10_s_061"
            s "All right! Up you go."

            $ fade_fx("room_empty")
            t "…"

            voice "ch1.10_s_062"
            s "How's this?"

            play sound sfx_0072
            t "…"

            s "…"

            play sound sfx_0072
            t "…"

            s "…"

            play sound sfx_0072
            t "…"

            s "…"

            voice "ch1.10_t_013"
            t "…It's hard to read."

            voice "ch1.10_s_063"
            s "I see.{#ver2}"

            voice "ch1.10_t_014"
            t "…Put me down."

            voice "ch1.10_s_064"
            s "Okay."

            $ fade_fx("t_library_read", type="cg")

            play sound sfx_0072
            t "…"
            s "…"
        "Let me massage your shoulders.":
            voice "ch1.10_s_051"
            s "I'll give your shoulders a massage."

            voice "ch1.10_t_009"
            t "…No."

            voice "ch1.10_s_052"
            s "Don't be shy. I won't disturb your reading."

            t "…"

            $ fade_fx("t_massage", type="cg")
            voice "ch1.10_s_053"
            s "There we go. I guess I'll start around here."

            th "Rub, rub, rub…"

            play sound sfx_0072
            t "…"

            voice "ch1.10_s_054"
            s "My, my, ma'am, your shoulders are all knots! Do you tend to slouch?"

            play sound sfx_0072
            t "…"

            th "Rub, rub, rub, rub…"

            play sound sfx_0072
            t "…"

            voice "ch1.10_s_055"
            s "Hmm, maybe around here…"

            play sound sfx_0072
            t "…"

            th "Rub, rub, rub, rub, rub…"

            $ dissolve_fx("t_massage_2", type="cg")
            voice "ch1.10_t_010"
            t "…A little higher."

            $ update_sympathy(15, char_key="tabitha")

            voice "ch1.10_s_056"
            s "Eh?{#e?}"

            voice "ch1.10_s_057"
            s "Oh, a little higher. Got it."

            th "Rub, rub, rub, rub, rub, rub…"

            $ dissolve_fx("t_massage_3", type="cg")
            play sound sfx_0072
            t "…"

            voice "ch1.10_s_058"
            s "Like this?"

            play sound sfx_0072
            t "…"

            $ fade_fx("t_library_read", type="cg")

    play sound sfx_0072
    t "…"
    th "In the end, all I did was watch Tabitha read her book. Well, I guess some days are like this."
    return

label date_kirche_1:
    $ fade_fx("room", new_music="t7", sprites=("s 1"))
    # （そうだな、せっかくだからここは / キュルケを誘ってみるか）
    th "Right, since I've got the chance, maybe I'll invite Kirche."
    voice "ch1.10_s_065"
    s "Hey, Kirche, are you there?"

    $ show_sprites(("k 1", "s 1"))
    voice "ch1.10_k_001"
    k "Why, hello, Darling! What's this? Are you asking me out?"

    $ update_sympathy(20, char_key="kirche")
    $ show_sprites(("k 1", "s 3"))
    voice "ch1.10_s_066"
    s "Uh, no, not exactly, but something like that. I was thinking maybe we could go into town together."

    $ show_sprites(("k 4 shy", "s 3"))
    voice "ch1.10_k_002"
    k "You're adorable even when you can't make up your mind, Darling. All right, let's go right now!"

    $ show_sprites(("k 4 shy", "s 3 sad"))
    voice "ch1.10_s_067"
    s "Ah, wait! Don't pull me so hard…"

    $ fade_fx("town_square")
    $ show_sprites(("k 1", "s 3 sad"), anim_in="slide_right")
    pause(0.2)
    voice "ch1.10_k_003"
    k "So, where shall we go?"

    voice "ch1.10_s_068"
    s "Where, huh… Come to think of it, I still don't know my way around the shops in town."

    voice "ch1.10_k_004"
    k "Oh, is that so?"

    voice "ch1.10_s_069"
    s "Yeah. I pretty much only come here when Louise drags me along shopping on our days off."

    voice "ch1.10_k_005"
    k "Oh, you poor thing! I suppose I'll have to show you around today, then."

    voice "ch1.10_villager_001"
    villager "Hey there, beautiful! How about a cup of tea with me over at that teahouse…"

    voice "ch1.10_k_006"
    k "Sorry. I'm with someone today. Maybe another time."

    voice "ch1.10_villager_002"
    villager "Uh… Ah, wait…"

    voice "ch1.10_k_007"
    k "Let's go."  

    voice "ch1.10_s_070"
    s "Ah, yeah."

    $ fade_fx("town")
    $ show_sprites(("k 1", "s 1"), anim_in="slide_right")

    voice "ch1.10_k_008"
    k "Look, the street vendors around here have some pretty nice accessories."

    voice "ch1.10_s_071"
    s "Huh."

    th "Bet they cost a pretty penny, too… Way more than I've got on me."

    voice "ch1.10_villager_003"
    villager "Ah, miss! My ring is whispering to me that it longs to be yours."

    voice "ch1.10_k_009"
    k "Why, I'm flattered. Perhaps the next time we meet, we can be together."

    voice "ch1.10_villager_004"
    villager "Ah, how cold of you…"

    voice "ch1.10_k_010"
    k "Let's go."  

    $ show_sprites(("k 1", "s 3 sad"))
    voice "ch1.10_s_072"
    s "Ah, yeah."

    $ fade_fx("cafe_entrance")
    $ show_sprites(("k 1", "s 1"), anim_in="slide_right")

    voice "ch1.10_k_011"
    k "That's a tavern over there. During the day, the places around here serve soft drinks. Some of them are quite lovely."

    voice "ch1.10_s_073"
    s "Huh. So, kind of like a café?"

    voice "ch1.10_villager_005"
    villager "Hey there, pretty lady. How about having a drink with me over there? It's on me, sweetheart."

    voice "ch1.10_k_012"
    k "Oh, thank you. But I don't drink alcohol while the sun is still up. See you."

    voice "ch1.10_villager_006"
    villager "H-hey…"

    voice "ch1.10_k_013"
    k "Let's go."  

    $ show_sprites(("k 1", "s 3 sad"))
    voice "ch1.10_s_074"
    s "Ah, yeah."

    $ fade_fx("town_square")
    $ show_sprites(("k 1", "s 1"), anim_in="slide_right")

    voice "ch1.10_s_075"
    s "I know I'm stating the obvious, Kirche, but you sure are popular with the guys."

    voice "ch1.10_k_014"
    k "Hehe, I'll take that as a compliment."

    voice "ch1.10_s_076"
    s "There's something I wanted to ask you…"

    menu:
        "What kind of men do you like?":
            voice "ch1.10_s_077"
            s "Kirche, what kind of men do you like?"

            $ show_sprites(("k 4 shy", "s 1"))
            voice "ch1.10_k_015"
            k "Oh, Darling. Have you finally decided to try to win me over?"

            $ show_sprites(("k 4 shy", "s 3 shy"))
            voice "ch1.10_s_078"
            s "N-no, it's not like that… I was just a little curious."

            $ show_sprites(("k 1 sad", "s 3 shy"))
            voice "ch1.10_k_016"
            k "Oh, what a shame. But I suppose I can tell you anyway."

            $ show_sprites(("k 1", "s 3 shy"))
            voice "ch1.10_k_017"
            k "I don't really have a type… Well, there is one thing I look for."

            $ show_sprites(("k 1", "s 1"))
            voice "ch1.10_s_079"
            s "One thing? What?"

            $ show_sprites(("k 1 shy", "s 1"))
            voice "ch1.10_k_018"
            k "He has to be able to sweep me off my feet. Otherwise, why would I be interested?"

            voice "ch1.10_s_080"
            s "I-I see."

            $ show_sprites(("k 1", "s 1"))

        "Have you ever truly fallen in love with someone?":
            voice "ch1.10_s_085"
            s "Kirche, have you ever truly fallen in love with someone?"

            $ show_sprites(("k 1 angry", "s 1"))
            voice "ch1.10_k_023"
            k "What kind of question is that? You think I don't ever seriously fall for anyone?"

            $ update_sympathy(-10, char_key="kirche")

            $ show_sprites(("k 1 angry", "s 3 sad"))
            voice "ch1.10_s_086"
            s "Ah, no, I phrased that badly. Sorry."

            $ show_sprites(("k 1", "s 3 sad"))
            voice "ch1.10_k_024"
            k "When a gentleman declares his love and I return his affections, I always mean it."

            $ show_sprites(("k 1", "s 1"))
            voice "ch1.10_s_087"
            s "But sometimes you just brush them off, like you did back there."

            voice "ch1.10_k_025"
            k "Of course. If he's not a man I could fall for, then he never stood a chance with me in the first place."

            voice "ch1.10_s_088"
            s "Is that how it works?"

            voice "ch1.10_k_026"
            k "That's how it works."

            $ show_sprites(("k 1", "s 1"))


        "What do you think of me?":
            voice "ch1.10_s_082"
            s "What do you think of me?"

            $ show_sprites(("k 4 happy", "s 1"))
            voice "ch1.10_k_020"
            k "Oh, are you curious?"

            $ update_sympathy(10, char_key="kirche")

            voice "ch1.10_s_083"
            s "Hmm, I guess so."

            $ show_sprites(("k 4 shy", "s 1"))
            voice "ch1.10_k_021"
            k "Well, I like you. I really like you."

            $ show_sprites(("k 4 shy", "s 3 shy"))
            voice "ch1.10_s_084"
            s "Seriously?"

            $ show_sprites(("k 1", "s 3 shy"))
            voice "ch1.10_k_022"
            k "Don't be silly. I'm always serious. Of course, it depends on how you feel, too, Darling."

            $ show_sprites(("k 4 happy", "s 1"))

    voice "ch1.10_k_019"
    k "Anyway, let's head over there next. There's a lovely little dress shop I want to show you."

    $ show_sprites(("k 4 happy", "s 3 sad",))
    voice "ch1.10_s_081"
    s "Ah, Kirche. Wait up."
    $ show_sprites(None, anim_out="slide_left")
    pause(0.5)
    return

label date_haruna_1:
    $ fade_fx("louise_room", new_music="t18", sprites=("s 1"))
    # （そうだな、１人じゃ退屈してるだろうし、 / 春奈を誘ってみるか）
    th "Right, she must be bored all by herself — maybe I'll invite Haruna."
    voice "ch1.10_s_089"
    s "Yeah, maybe I should invite Haruna…"

    voice "ch1.10_s_090"
    s "Then again, we can't go out in broad daylight. Too many people would see her."

    $ show_sprites(("l 1 angry", "s 1"))
    voice "ch1.10_l_018"
    l  "Hey, Saito! What are you spacing out for? You haven't finished cleaning the room yet, have you?"

    $ show_sprites(("l 1 angry", "s 1 sad"))
    voice "ch1.10_s_091"
    s "What?! But I have somewhere to be…"

    voice "ch1.10_l_019"
    l "Quit your whining and get over here!"

    voice "ch1.10_s_092"
    s "Whaaat?! Wait a second, whoa!"

    $ fade_fx("hallway_down_night", new_music="t16")
    $ show_sprites(("s 1 sad"))

    voice "ch1.10_s_093"
    s "Huff, huff, huff… Good grief, that was rough."

    voice "ch1.10_s_094"
    s "Does Louise really have to work me to the bone even on my day off?"
    $ show_sprites(("s 1",))
    voice "ch1.10_s_095"
    s "Oh, Haruna."

    $ fade_fx("yard_night", sprites=("ha 1 sad"))
    voice "ch1.10_ha_001"
    ha "Phew…{#ellip_012_a}"

    $ show_sprites(("ha 1 sad", "s 1"))
    th "So this is where you were."

    $ show_sprites(("ha 1", "s 1"))
    voice "ch1.10_ha_002"
    ha "Ah… Hiraga-kun.{#ellip_001_a}"

    $ update_sympathy(20, char_key="haruna")

    voice "ch1.10_s_096"
    s "The other students don't know you're here. What if they see you? Let's get back to the room, quick."

    voice "ch1.10_s_097"
    s  "And you're still not feeling completely better, right? You'll catch a cold."

    $ show_sprites(("ha 1 sad", "s 1"))
    voice "ch1.10_ha_003"
    ha "Hey, Hiraga-kun."

    voice "ch1.10_s_098"
    s "Hmm?"  

    voice "ch1.10_ha_004"
    ha "Do you know what I was doing?"

    voice "ch1.10_s_099"
    s "Let's see…"

    menu:
        "You were walking outside.":
            voice "ch1.10_s_100"
            s "You were walking outside… maybe?"

            voice "ch1.10_ha_005"
            ha "Well… you're not wrong…"

            $ show_sprites(("ha 1", "s 1"))

            voice "ch1.10_ha_006"
            ha "You know, I was looking at the sky."

            $ show_sprites(("ha 1", "s 1 sad"))
            voice "ch1.10_s_101"
            s "The sky?"

        "You were looking at the night sky.":
            voice "ch1.10_s_107"
            s "You were looking at the night sky.{#var2}"

            $ show_sprites(("ha 1 happy", "s 1",))
            voice "ch1.10_ha_012"
            ha "Wow, Hiraga-kun, how did you know?"

            $ update_sympathy(10, char_key="haruna")

            voice "ch1.10_s_108"
            s "Just a hunch. I did the same thing every night when I first got here."

            voice "ch1.10_ha_013"
            ha "Ah… I see.{#ver2}"

        "I don't know.":
            voice "ch1.10_s_106"
            s "I don't know."

            $ show_sprites(("ha 4 sad", "s 1"))

            voice "ch1.10_ha_011"
            ha "I see, you don't know."

            $ update_sympathy(-10, char_key="haruna")

            voice "ch1.10_ha_006-2"
            ha "You know, I was looking at the sky."

            $ show_sprites(("ha 4 sad", "s 1 sad"))
            voice "ch1.10_s_101-2"
            s "The sky?"

            $ show_sprites(("ha 4", "s 1 sad"))
            voice "ch1.10_ha_014"
            ha "That's right. I was looking at the moon in the night sky."

    $ fade_fx("ha_moon", type="cg")

    voice "ch1.10_ha_007"
    ha "Hey, Hiraga-kun. There are two moons in this world."

    voice "ch1.10_s_102"
    s "…Yeah. That's right."

    voice "ch1.10_ha_008"
    ha "When I looked up and saw them both, I thought, {i}'This really isn't Earth. I'm in another world.'{/i}"

    voice "ch1.10_s_103"
    s "Yeah… I thought the same thing when I first came here." 

    voice "ch1.10_ha_009"
    ha "I see…{#ellip_007_b}"

    $ fade_fx("yard_night", sprites=("ha 1", "s 3"))
    voice "ch1.10_s_104"
    s "Well, shall we head back?"

    voice "ch1.10_s_105"
    s "We'd better get back to the room before Louise and Siesta start to worry."

    $ show_sprites(("ha 4", "s 3"))
    voice "ch1.10_ha_010"
    ha "Yeah. You're right."

    $ show_sprites(None, anim_in="slide_right")


    return


