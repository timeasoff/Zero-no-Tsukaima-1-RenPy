# Глава 2, часть 3 (сцены 90–98): урок Кольбера, ссора Луизы и Кирхе,
# нападение бомбиста, бой, первое появление Акины.
# Источник: ps2_source/chapters/chapter_03_黒髪の来訪者.txt (scene 0090…0098)
# Точные аргументы: ps2_source/events_full/chapter_03_黒髪の来訪者.txt (SCENE 0090…0098)

label ch2_3:
    # ==== SCENE 90 ====
    $ fade_fx("classroom", sprites=("c 1",))

    voice "ch2.3_c_001"
    c "Now then, let's get back to our discussion."

    voice "ch2.3_c_002"
    c "Of the four elements, Fire is often thought of as particularly aggressive. Yet it is neither exclusively suited to combat nor especially powerful."

    voice "ch2.3_c_003"
    c "True, Fire lends itself readily to attack. But in the hands of skilled mages, Fire, Water, Wind and Earth are all equally formidable."

    $ show_sprites(("c 1", "k 1"))
    voice "ch2.3_k_001"
    k "With all due respect, Professor Colbert, surely Fire is clearly superior to the other three elements."

    voice "ch2.3_c_004"
    c "Hmm, Miss Zerbst. I'm aware you take pride in your own element, but…"

    voice "ch2.3_c_005"
    c "…don't you think that's going a little too far?"

    voice "ch2.3_k_002"
    k "But it's true! Of course, much depends on the mage, so I wouldn't claim that it holds in every case…"

    voice "ch2.3_k_003"
    k "Still, it's Fire that lets us cast the most beautiful and powerful spells."

    $ show_sprites(("c 1", "k 1 happy"))
    voice "ch2.3_k_004"
    k "Of course, that doesn't mean the other elements are ugly or weak. It's simply that Fire is the best."

    voice "ch2.3_k_005"
    k "Of course, with some people, it's a little early to be talking about elements. Isn't that right, Louise the Zero?"

    # Первый CG сцены — fade_fx (не dissolve): покрывающий переход сам убирает спрайты. В оригинале здесь fade
    $ fade_fx("l_k_fight", stop_music=True, new_music="t29", type="cg")
    voice "ch2.3_l_001"
    l "…It's been a while since I heard anything quite so stupid. I wonder which little fool said that?"

    voice "ch2.3_k_006"
    k "Oh, don't you mean a certain someone who scores a big fat zero in magic, figure and feminine charm?"

    $ dissolve_fx("l_k_fight_2", type="cg")
    voice "ch2.3_l_002"
    l "Who are you calling Zero?! I put that awful nickname behind me ages ago…!"

    th "Louise has forgotten the Queen told her not to breathe a word about the Void!"

    voice "ch2.3_s_001"
    s "Louise, shh, shh!"

    $ dissolve_fx("l_k_fight", type="cg")
    voice "ch2.3_l_003"
    l "Huh, what? …Ah!"

    voice "ch2.3_k_007"
    k "What's with that look? Don't tell me you're getting ready to run away."

    voice "ch2.3_l_004"
    l "Heh… heh heh heh… Perfect. I've been in a foul mood since yesterday."

    $ dissolve_fx("l_k_fight_2", type="cg")
    voice "ch2.3_l_005"
    l "Miss Zerbst, today we settle this once and for all."

    voice "ch2.3_k_008"
    k "I wonder if you can. You, of all people, 'Zero'?"

    voice "ch2.3_l_006"
    l "That's twice you've called me that. Now you've really gone too far…"

    voice "ch2.3_s_002"
    s "H-hey, wait a second…"

    menu:
        "Stop it, Louise":
            # ==== SCENE 91 ====
            $ dissolve_fx("l_k_fight_2", type="cg")
            voice "ch2.3_s_003"
            s "Stop it, Louise."

            voice "ch2.3_l_007"
            l "Why are you stopping me!?"

            voice "ch2.3_s_004"
            s "Because you're about to use magic, aren't you?"

            voice "ch2.3_l_008"
            l "Of course I am! We're nobles. This is a duel, a duel!"

            voice "ch2.3_s_005"
            s "That's exactly what's wrong. Your magic isn't something you can just use in front of people."

            $ dissolve_fx("l_k_fight", type="cg")
            voice "ch2.3_l_009"
            l "Ugh. That's true, but…"

            $ update_sympathy(10, char_key="louise")
            $ tndl(30)

            voice "ch2.3_s_006"
            s "Then don't you think you should let it go this time?"

            voice "ch2.3_l_010"
            l "Ugh, ugh…"

            voice "ch2.3_k_009"
            k "What's this? All that big talk and now you're running away?"

            $ dissolve_fx("l_k_fight_2", type="cg")
            voice "ch2.3_l_011"
            l "What did you say!? I'm not running away!"

            th "Oh, great! Kirche just had to open her mouth!"
            jump ch2_3_battle

        "Stop it, Kirche":
            # ==== SCENE 92 ====
            $ dissolve_fx("l_k_fight_2", type="cg")
            voice "ch2.3_s_007"
            s "Stop it, Kirche."

            voice "ch2.3_k_010"
            k "Why, I'm not the one who issued the challenge, Darling."

            $ dissolve_fx("l_k_fight_3", type="cg")
            voice "ch2.3_k_011"
            k "It was your master who challenged me."

            voice "ch2.3_s_008"
            s "Please, could you stop provoking Louise?"

            voice "ch2.3_s_009"
            s "Besides, she seems to be in a bad mood today."

            voice "ch2.3_k_012"
            k "A bad mood?"

            $ dissolve_fx("l_k_fight", type="cg")
            voice "ch2.3_k_013"
            k "I couldn't care less what mood Louise is in. But I wouldn't want to cause you any trouble, Darling."

            $ update_sympathy(10, char_key="kirche")
            $ tndl(-30)

            voice "ch2.3_s_010"
            s "Well, thanks for that."

            $ dissolve_fx("l_k_fight_2", type="cg")
            voice "ch2.3_l_012"
            l "Stop putting ideas into my familiar's head! And what's this? After all that boasting, you're going to run away?"

            $ dissolve_fx("l_k_fight_4", type="cg")
            voice "ch2.3_k_014"
            k "Who said anything about running?"

            th "Oh no, now they're even more fired up!"
            jump ch2_3_battle

        "Please stop them, Professor":
            # ==== SCENE 93 ====
            $ fade_fx("classroom", sprites=("c 1 sad", "s 1 angry"))
            voice "ch2.3_s_011"
            s "Please stop them, Professor."

            $ show_sprites(("c 1 angry", "s 1 angry"))
            voice "ch2.3_c_006"
            c "Eh? Me?"

            voice "ch2.3_s_012"
            s "Who else is there? Please, stop those two."

            $ show_sprites("c 1 angry")
            voice "ch2.3_c_007"
            c "Private duels are strictly forbidden on Academy grounds. Miss Vallière, Miss Zerbst! Stop this at once!"

            voice "ch2.3_c_008"
            c "I won't have anyone dueling right under my nose. For one thing, you're disrupting my class."

            # Первый CG сцены — fade_fx (не dissolve): покрывающий переход сам убирает спрайты. В оригинале здесь fade
            $ fade_fx("l_k_fight_4", type="cg")
            voice "ch2.3_k_015"
            k "…I have no intention of disrupting the lesson."

            voice "ch2.3_l_013"
            l "Let's take this outside. Then we won't be a bother."

            voice "ch2.3_k_016"
            k "Fine. Let's settle this between just the two of us."

            voice "ch2.3_c_009"
            c "H-hey, wait! Miss Vallière, Miss Zerbst!"

            voice "ch2.3_s_013"
            s "It's no use…!?"
            jump ch2_3_battle

label ch2_3_battle:
    # ==== SCENE 94 ====
    $ dissolve_fx("l_k_fight_2", type="cg")

    voice "ch2.3_c_010"
    c "Absolutely not, girls! Academy rules forbid private duels!"

    voice "ch2.3_l_014"
    l "In that case, Professor Colbert, let's just say you knew nothing about it."

    voice "ch2.3_k_017"
    k "Precisely. Just mark two students absent and think nothing of it."

    voice "ch2.3_l_015"
    l "Let's go.{#ch2.3_L214}"

    voice "ch2.3_k_018"
    k "You don't have to tell me twice."

    $ fade_fx("classroom", sprites=("c 1 sad", "s 1 angry"))
    voice "ch2.3_s_014"
    s "Aw, man. Guess it's up to me. Sorry, Professor. I'll go see if I can stop them."

    voice "ch2.3_c_011"
    c "Y-yes, do what you can."

    th "Good grief, is this part of a familiar's job too? …No, definitely not."

    $ fade_fx("yard", sprites=("l 2 angry", "k 7 happy"))
    voice "ch2.3_k_019"
    k "Hmph, you're awfully eager for a fight this morning, aren't you?"

    voice "ch2.3_l_016"
    l "Sorry, but I don't think I can go easy on you today. Or rather, I don't intend to. Prepare yourself."

    voice "ch2.3_k_020"
    k "Hee hee! You know, there's something almost refreshing about such shameless boasting."

    $ show_sprites(("l 2 angry", "s 1 angry"))
    voice "ch2.3_s_015"
    s "Hey, Louise, Kirche! That's enough, both of you!"

    $ show_sprites(("l 3 angry", "s 1 angry"))
    voice "ch2.3_l_017"
    l "You keep quiet. I've been in a bad enough mood all morning as it is."

    $ show_sprites(("l 3 angry", "k 4 happy"))
    voice "ch2.3_k_021"
    k "Oh my. Is it about Haruna? Why so jealous, I wonder?"

    $ show_sprites(("l 1 angry", "k 4 happy"))
    voice "ch2.3_l_018"
    l "What did you say!?"

    th "Aaah, what am I supposed to do…!"

    # Взрыв (SE +63)
    # !!! - нет звука взрыва!!!
    $ scene_fx(("blow", "flash"), None, sound="sfx_0063", duration=(0.7, 0.5), stop_music=True, new_music="t27")

    $ show_sprites("s 1 angry")
    voice "ch2.3_s_016"
    s "W-what was that!?"

    $ show_sprites("mage")
    voice "ch2.3_mage_001"
    mage "Hmph. For an Academy of Magic, this place has remarkably weak defenses."

    $ show_sprites(("l 3 angry", "k 4 angry"))
    voice "ch2.3_l_019"
    l "Wait, that mage from before… Did he follow us all the way here?"

    voice "ch2.3_k_022"
    k "What? He broke into the Academy?!"

    $ show_sprites("mage")
    voice "ch2.3_mage_002"
    mage "Hand over the girl without a fuss or you'll regret it."

    voice "ch2.3_s_017"
    s "Heh. Last time, weren't you the one who took a beating and ran off?"

    voice "ch2.3_mage_003"
    mage "Very well. If you won't hand her over, I'll beat her whereabouts out of you."

    $ show_sprites(("l 2 angry", "k 7 angry"))
    voice "ch2.3_l_020"
    l "Kirche, our duel will have to wait. Looks like I've got to deal with these people first."

    voice "ch2.3_k_023"
    k "Oh, then I'll lend you a hand. I can't stand boors like these."

    voice "ch2.3_l_021"
    l "Hmph. Suit yourself."

    play sound sfx_0065
    $ show_sprites("s 7")
    voice "ch2.3_d_001"
    d "Heh heh, this is getting interesting! Guess we owe 'em a thank-you, if only for breaking up the girls' little spat!"

    $ show_sprites("s 7 angry")
    voice "ch2.3_s_018"
    s "Couldn't agree more. I'm so happy I could cry."

    $ show_sprites("mage")
    voice "ch2.3_mage_004"
    mage "Things will be different this time. Men, attack!"

    # ==== BATTLE (PS2 scene 94) ====
    # PS2: battleInit(26) / battleAdd("サイト","ルイズ","キュルケ") /
    #      battleEnemy("左","魔道士",1108) / battleEnemy("右","魔道士",1108) / battle().
    # Ремастер: API battle() есть (game/scripts/battle/*), но шаблоны бойцов в
    # game/characters.rpy закомментированы (char_data без блока "battle"), а
    # init_battle не определён → бой не подключён. Как в главе 1
    # (script-ch1_1.rpy: "call forest_battle" закомментирован) — бой не портируется.
    # $ battle(["saito", "louise", "kirche"], ["mage", "mage"])
    $ fade_fx("black", stop_music=True)
    pause(1.5)

    jump ch2_3_after

label ch2_3_after:
    # ==== SCENE 95 ====
    $ fade_fx("yard", new_music="t24", sprites=("l 2 angry", "k 7 happy"))

    voice "ch2.3_l_022"
    l "What's the matter, giving up already!?"

    voice "ch2.3_k_024"
    k "Heh! That was more fun than I expected… but it's over now."

    $ show_sprites("s 7 happy")
    voice "ch2.3_s_019"
    s "Heh, no matter how many times we do this, I'm not gonna lose."

    $ show_sprites("mage")
    voice "ch2.3_mage_005"
    mage "Gah… Beaten by mere children…"

    $ show_sprites(("l 3 angry", "k 4 happy"))
    voice "ch2.3_l_023"
    l "Hmph, children? You really shouldn't underestimate students of the Academy of Magic."

    voice "ch2.3_k_025"
    k "Exactly. Some of us may look like children, but by and large, we're adults."

    $ show_sprites(("l 1 angry", "k 4 happy"))
    voice "ch2.3_l_024"
    l "Wh-who looks like a child!?"

    voice "ch2.3_k_026"
    k "Oh? I didn't mean you, Louise."

    voice "ch2.3_l_025"
    l "Grr… We'll talk about that later."

    $ show_sprites(("l 3 angry", "k 4 happy"))
    voice "ch2.3_l_026"
    l "Now, where shall we start? First, tell me who you are and why you're after that girl. And I mean now."

    $ show_sprites(("l 3 angry", "s 2 angry"))
    voice "ch2.3_s_020"
    s "Yeah, yeah. Why don't you tell us why you're after Haruna?"

    $ show_sprites("mage")
    voice "ch2.3_mage_006"
    mage "Ugh…{#ch2.3_L365}"

    # Взрыв (SE +63)
    # !!! звук взрыва
    $ scene_fx(("blow", "flash"), None, sound="sfx_0063", duration=(0.7, 0.5), stop_music=True, new_music="t26")

    $ show_sprites("l 3 angry")
    voice "ch2.3_l_027"
    l "Wha— what!? What just happened!?"

    $ show_sprites(("l 3 angry", "d 1 angry"))
    voice "ch2.3_d_002"
    d "Hey, partner. …Looks like we've got a new guest."
    $ show_sprites(("l 3 angry", "d 1 angry", "k 4 angry",))
    voice "ch2.3_l_028"
    l "Huh?{#ch2.3_L380}"

    $ show_sprites(("l 3 angry", "d 1 angry", "k 4 angry"))
    voice "ch2.3_k_027"
    k "What?{#ch2.3_L383}"

    $ flash_fx("ak_appear", type="cg", stop_music=True, new_music="t17")
    unk "…{#dots}"

    voice "ch2.3_s_021"
    s "Looks like our new guest set off that explosion."

    $ fade_fx("yard", sprites=("k 1 angry",))
    voice "ch2.3_k_028"
    k "I doubt there's another Louise out there. My guess is we're dealing with a Fire mage."

    voice "ch2.3_k_029"
    k "If you came to save your friend, you're a little late."

    $ show_sprites("c 1 angry")
    voice "ch2.3_c_012"
    c "Look out, Miss Zerbst! Get back!"

    voice "ch2.3_k_030"
    k "Huh?{#ch2.3_L403}"

    voice "ch2.3_s_022"
    s "Professor?"

    # Взрыв (SE +63)
    $ show_sprites(None)
    $ scene_fx(("blow", "flash"), None, sound="sfx_0063", duration=(0.7, 0.5))

    voice "ch2.3_k_031"
    k "Kyaa!"

    voice "ch2.3_s_023"
    s "Whoa!"

    $ show_sprites(("l 3 sad", "k 4 angry"))
    voice "ch2.3_l_029"
    l "Wh-what!? There's a hole in the ground…"

    $ show_sprites("c 1 sad")
    voice "ch2.3_c_013"
    c "Only a bomb could have done that… It must be that bomber everyone's talking about."

    $ show_sprites(("c 1 sad", "s 2 angry"))
    voice "ch2.3_s_024"
    s "So it's the one the Professor mentioned this morning!"

    # Взрыв (SE +63)
    $ show_sprites(None)
    $ scene_fx(("blow", "flash"), None, sound="sfx_0063", duration=(0.7, 0.5))

    $ show_sprites(("l 1 sad", "s 2 sad"))
    voice "ch2.3_l_030"
    l "Kyaaaaa!"

    voice "ch2.3_s_025"
    s "Ugh! Is everyone all right!?"

    menu:
        "Louise, are you all right!?{#ch2.3_L442}":
            # ==== SCENE 96 ====
            $ show_sprites(("l 1 sad", "s 2 angry"))
            voice "ch2.3_s_026"
            s "Louise, are you all right!?{#ch2.3_L446}"

            $ show_sprites(("l 1 shy", "s 2 angry"))
            voice "ch2.3_l_031"
            l "Th-there's no need for you to worry about me. I'm fine, I'm not hurt."

            $ update_sympathy(10, char_key="louise")
            $ tndl(30)

            $ show_sprites(("l 1 shy", "s 4"))
            voice "ch2.3_s_027"
            s "O-oh, good. I'm glad."

            voice "ch2.3_l_032"
            l "So you were worried about me."

            voice "ch2.3_s_028"
            s "Well, of course. You're my master."

            voice "ch2.3_l_033"
            l "…{#dupmerge_0024}"

            window auto hide None
            $ show_sprites(None)
            jump ch2_4

        "Kirche, are you all right!?{#ch2.3_L470}":
            # ==== SCENE 97 ====
            $ show_sprites(("l 1 sad", "s 2 sad"))
            voice "ch2.3_s_029"
            s "Kirche, are you all right!?{#ch2.3_L474}"

            $ show_sprites(("k 4 shy", "s 2 sad"))
            voice "ch2.3_k_032"
            k "Oh, Darling, you were worried about me? I'm touched!"

            $ update_sympathy(10, char_key="kirche")
            $ tndl(-30)

            #!!! добавить поддержку None в список спрайтов!!! 
            $ show_sprites((None, "k 4 shy", "s 4 shy"))
            voice "ch2.3_s_030"
            s "H-hey, don't cling to me."

            $ show_sprites(("k 4 shy", "l 3 angry", "s 4 shy"))
            voice "ch2.3_l_034"
            l "Hey! Don't use all this commotion as an excuse to hug him! The enemy's still here!"

            $ show_sprites(("k 1", "s 4 shy"))
            voice "ch2.3_k_033"
            k "Yes, yes."

            window auto hide None
            $ show_sprites(None)
            jump ch2_4

        "Professor, are you all right!?":
            # ==== SCENE 98 ====
            $ show_sprites(("l 1 sad", "s 2 sad"))
            voice "ch2.3_s_031"
            s "Professor, are you all right!?"

            $ show_sprites(("c 1", "s 2 sad"))
            voice "ch2.3_c_014"
            c "Yes, I'm fine, but…"

            voice "ch2.3_l_035"
            l "Saito?"

            voice "ch2.3_s_032"
            s "Huh?{#ch2.3_L511}"

            $ update_sympathy(-10, char_key="louise")

            $ show_sprites(("l 3 angry", "s 2 sad"))
            voice "ch2.3_l_036"
            l "So I don't matter to you?"

            voice "ch2.3_s_033"
            s "Nah, it's not like that, but you should respect your elders, right?"

            $ show_sprites(("l 1 angry", "s 2 sad"))
            voice "ch2.3_l_037"
            l "…Looks like I'll need to teach you some manners later."

            $ show_sprites(("l 1 angry", "s 4 sad"))
            voice "ch2.3_s_034"
            s "Huh, why?"

            window auto hide None
            $ show_sprites(None)
            jump ch2_4
