# Глава 3, часть 4 (сцены 163–168): Сиеста слишком рьяно ухаживает за
# больной Харуной — комната раскалена; Сайто застаёт их вдвоём, появляется
# Луиза, Сиеста падает в обморок.
# Источник: ps2_source/chapters/chapter_04_女の戦い.txt (SCENE 0163–0168).
# Голоса: ch3.4_si_001…030, ch3.4_ha_001…025, ch3.4_s_001…029, ch3.4_l_001…009.

label ch3_4:
    # ==== SCENE 163 ====
    # [BG stage image=+10] louise_room, [BGM play=+30] → t29
    $ fade_fx("louise_room", new_music="t29")
    $ show_sprites("ha 3")

    play sound sfx_0082
    voice "ch3.4_si_001"
    si "Haruna-san, may I come in?"

    # спрайты скрываются, включается CG «Сиеста с грудой вещей»
    play sound sfx_0057
    $ show_sprites(None)
    $ fade_fx("s_bedding", type="cg")

    voice "ch3.4_ha_001"
    ha "Siesta-san… What's all that you've brought…?"

    voice "ch3.4_si_002"
    si "How are you feeling?"

    voice "ch3.4_ha_002"
    ha "I'm getting by…"

    voice "ch3.4_si_003"
    si "…But you still look a little pale. Could it be a cold?"

    voice "ch3.4_ha_003"
    ha "Maybe… something like that?"

    voice "ch3.4_si_004"
    si "…{#ch3.4_si_004}"

    voice "ch3.4_ha_004"
    ha "…{#ch3.4_ha_004}"

    voice "ch3.4_si_005"
    si "I brought all sorts of things for you, Haruna-san."

    voice "ch3.4_ha_005"
    ha "Eh…?{#ellip_003_b}"

    # [EVENT_CG image=+116]
    $ dissolve_fx("s_bedding_2", type="cg")

    voice "ch3.4_si_006"
    si "First, let me tuck you in under this nice thick quilt, Haruna-san."

    # [VIBRATE vibrate(2)] + waitTime(800)
    $ shake_fx(duration=0.8)

    voice "ch3.4_ha_006"
    ha "Oh, but if you do that…"

    # [EVENT_CG image=+115]
    $ dissolve_fx("s_bedding", type="cg")

    voice "ch3.4_si_007"
    si "They say it helps to sweat out a cold. I'm only trying to help."

    voice "ch3.4_ha_007"
    ha "Oh, right. I-it's nice and warm now… I guess."

    voice "ch3.4_si_008"
    si "I'm glad! I wanted to warm you up, so I made something really hot!"

    voice "ch3.4_ha_008"
    ha "Um, I don't really have an appetite right now…"

    $ dissolve_fx("s_bedding_2", type="cg")

    voice "ch3.4_si_009"
    si "Now, now, Haruna-san. When you have a cold, it's all the more important to eat."

    $ dissolve_fx("s_bedding", type="cg")

    voice "ch3.4_si_010"
    si "You'll never shake that cold if you don't eat properly, you know."

    voice "ch3.4_ha_009"
    ha "Wait… You're going to make me eat this no matter what, aren't you?"

    voice "ch3.4_si_011"
    si "Make you? Oh, I wouldn't dream of it… I put my heart into this dish, Haruna-san. I was so hoping you'd try it."

    $ dissolve_fx("s_bedding_2", type="cg")

    voice "ch3.4_si_012"
    si "Though I suppose if you're feeling better already, there's no need to eat it…"

    voice "ch3.4_ha_010"
    ha "…{#ch3.4_ha_010}"

    $ dissolve_fx("s_bedding", type="cg")

    voice "ch3.4_ha_011"
    th "She's trying to get me to admit I'm not really sick…"

    voice "ch3.4_ha_012"
    th "I bet she doesn't like Hiraga-kun looking after me… But I'm not about to back down either…"

    voice "ch3.4_ha_013"
    ha "…I won't lose."

    voice "ch3.4_si_013"
    si "Pardon? Did you say something?"

    voice "ch3.4_ha_014"
    ha "Nooo, nothing at all…"

    voice "ch3.4_si_014"
    si "Now, it's all ready."

    voice "ch3.4_ha_015"
    ha "My, that looks awfully hot… It's practically boiling."

    voice "ch3.4_ha_016"
    ha "I'm not sure I can eat it when it's this hot…"

    voice "ch3.4_si_015"
    si "Oh, no, when you're sick, you need something at least this hot…"

    $ dissolve_fx("s_bedding_2", type="cg")

    voice "ch3.4_si_016"
    si "Oh, and I brought some firewood, too. I'll light a fire in the fireplace later."

    voice "ch3.4_ha_017"
    ha "Eh…!!"

    $ dissolve_fx("s_bedding", type="cg")

    voice "ch3.4_si_017"
    si "Hee hee… Hee hee hee…"

    voice "ch3.4_ha_018"
    ha "Heh heh… Heh heh heh…"

    # [BGM stop=1000], спрайты/CG скрываются → next scene 164
    stop music fadeout 1.0

    # ==== SCENE 164 ====
    # [BG stage image=+14] hallway, [BGM play=+19] → t18
    $ fade_fx("hallway", new_music="t18")
    $ show_sprites("s 3 sad")

    voice "ch3.4_s_001"
    s "Where the heck did Louise get to…?"

    play sound sfx_0057
    $ fade_fx("louise_room_heat", new_music="t29", restart_music=True)
    $ show_sprites("s 1 angry")

    play sound sfx_0056
    voice "ch3.4_s_002"
    s "Wh-whoa! W-what the heck?!"

    voice "ch3.4_s_003"
    s "Why's it so ridiculously hot in here?!"

    # Сиеста и Харуна улыбаются друг другу в раскалённой комнате
    $ show_sprites(("si 1 happy", "ha 3 happy"))

    voice "ch3.4_si_018"
    si "Hee hee hee… Hee hee hee hee…"

    voice "ch3.4_ha_019"
    ha "Heh heh heh… Heh heh heh heh…"

    $ show_sprites("s 1 angry")

    voice "ch3.4_s_004"
    s "Wh-what are you two doing, smiling at each other in this heat?"

    $ show_sprites("s 1 sad")

    voice "ch3.4_s_005"
    s "U-um…{#ellip_014_b}"

    # ==== CHOICE (scene 164) ====
    menu:
        "Are you okay, Haruna?{#ch3_m164a}":
            # ==== SCENE 165 ====
            $ show_sprites("s 1 sad")

            voice "ch3.4_s_006"
            s "Are you okay, Haruna?"

            $ show_sprites(("ha 3 sad", "s 1 sad"))

            voice "ch3.4_ha_020"
            ha "Ah, Hiraga-kun… I'm fine…"
            $ update_sympathy(10, char_key="haruna")
            $ tndl(-30)

            $ show_sprites(("ha 3 sad", "s 1 angry"))

            voice "ch3.4_s_007"
            s "No, no, no—what are you saying? This doesn't look fine at all!"

            $ show_sprites(("ha 3 sad", "s 1 sad"))

            voice "ch3.4_s_008"
            s "You're drenched in sweat—how many quilts do you have on you?"

            $ show_sprites(("ha 3", "s 1 sad"))

            voice "ch3.4_ha_021"
            ha "Th-that's…"

            $ show_sprites(("ha 3", "s 1"))

            voice "ch3.4_s_009"
            s "That's what?"

            $ show_sprites(("ha 3 sad", "s 1"))

            voice "ch3.4_ha_022"
            ha "It's nothing…"

            $ show_sprites(("ha 3 sad", "s 1 sad"))

            voice "ch3.4_s_010"
            s "Come on, how can you say it's nothing when you're like this?"

            jump ch3_4_168

        "Siesta, you okay?{#ch3_m164b}":
            # ==== SCENE 166 ====
            $ show_sprites("s 1 sad")

            voice "ch3.4_s_011"
            s "Siesta, you okay?"

            $ show_sprites(("si 4 shy", "s 1 sad"))

            voice "ch3.4_si_019"
            si "Oh, it's Saito-san… Hee hee hee…"
            $ update_sympathy(10, char_key="siesta")
            $ tndl(-30)

            $ show_sprites(("si 4 shy", "s 3 sad"))

            voice "ch3.4_s_012"
            s "Never mind me. I asked about you."

            $ show_sprites(("si 1 happy", "s 3 sad"))

            voice "ch3.4_si_020"
            si "Yeees, I'm fiiine."

            $ show_sprites(("si 1 happy", "s 1 sad"))

            voice "ch3.4_s_013"
            s "You don't look fine at all… Anyway, what are you two doing in here?"

            $ show_sprites(("si 1", "s 1 sad"))

            voice "ch3.4_si_021"
            si "W-well, you see… I was just warming up the room a little…"

            $ show_sprites(("si 1", "s 1 sad"))

            voice "ch3.4_s_014"
            s "Warming up the room? Why?"

            voice "ch3.4_si_022"
            si "Well, how should I put it…"

            $ show_sprites(("si 1", "s 1",))

            voice "ch3.4_s_015"
            s "How should you put it?"
            $ show_sprites(("si 4 happy", "s 1",))
            voice "ch3.4_si_023"
            si "Hee hee hee hee…"

            $ show_sprites(("si 4 happy", "s 1 sad"))

            voice "ch3.4_s_016"
            s "Come on, don't just giggle…"

            jump ch3_4_168

        "…Where's Louise?!{#ch3_m164c}":
            # ==== SCENE 167 ====
            $ show_sprites("s 1 sad")

            voice "ch3.4_s_017"
            s "…Where's Louise?!"
            $ tndl(30)

            $ show_sprites(("si 1", "ha 3"))

            voice "ch3.4_si_024"
            si "If you mean Miss Vallière, she isn't here."

            voice "ch3.4_ha_023"
            ha "Yes, it's just the two of us…"

            $ show_sprites("s 3 sad")

            voice "ch3.4_s_018"
            s "I see… So what are you two up to? Why'd you make it so hot in here?"

            $ show_sprites(("si 1 sad", "ha 3 sad"))

            voice "ch3.4_si_025"
            si "…{#ch3.4_si_025}"

            voice "ch3.4_ha_024"
            ha "…{#ch3.4_ha_024}"

            $ show_sprites(("si 4 happy", "ha 3 sad"))

            voice "ch3.4_si_026"
            si "Hee hee hee… Hee hee hee hee…{#ch3.4_si_026}"

            $ show_sprites(("si 4 happy", "ha 3 happy"))

            voice "ch3.4_ha_025"
            ha "Heh heh heh… Heh heh heh heh…{#ch3.4_ha_025}"

            $ show_sprites("s 1 sad")

            voice "ch3.4_s_019"
            s "I have no idea what's going on…"

            jump ch3_4_168

label ch3_4_168:
    # ==== SCENE 168 ====
    $ show_sprites("s 3 sad")

    voice "ch3.4_s_020"
    s "What on earth is going on?"

    $ show_sprites("l 1 happy")

    voice "ch3.4_l_001"
    l "Wow, it really did get hot in here… Oh, Saito…"

    $ show_sprites(("l 1 angry", "s 1 angry"))

    voice "ch3.4_s_021"
    s "Hey, Louise. You just took one look at me and went all 'Oh, no,' didn't you?"

    $ show_sprites(("l 3 happy", "s 1 angry"))

    voice "ch3.4_l_002"
    l "Eh? What do you mean?"

    $ show_sprites(("l 3 happy", "s 1"))

    voice "ch3.4_s_022"
    s "You don't seem that surprised by how hot this room is."

    $ show_sprites(("l 1 angry", "s 1"))

    voice "ch3.4_l_003"
    l "A-aren't you imagining things?"

    $ show_sprites(("l 1 angry", "s 1 sad"))

    voice "ch3.4_s_023"
    s "I mean, it's your room! You could at least act a little surprised to see it like this…"

    $ show_sprites(("l 1", "s 1 sad"))

    voice "ch3.4_l_004"
    l "…Oh myyy! Siesta, are you okaaaay? How on earth did this happen?!"

    $ show_sprites(("l 1", "s 3 sad"))

    th "She's laying it on thick…"

    $ show_sprites(("l 1", "si 4 sad"))

    voice "ch3.4_si_027"
    si "M-Miss Vallière… I'm done for."

    $ show_sprites(("l 1 sad", "si 4 sad"))

    voice "ch3.4_l_005"
    l "W-wait, Siesta!?"

    voice "ch3.4_si_028"
    si "I'll leave the rest… to you… Ah!"

    $ show_sprites("l 1 sad")
    $ shake_fx(duration=0.8)

    $ show_sprites(("l 1 sad", "s 1 angry"))

    voice "ch3.4_s_024"
    s "Whoa! Siesta?!"

    $ show_sprites(("l 1 angry", "s 1 angry"))

    voice "ch3.4_l_006"
    l "Hang in there, Siesta! Siesta, can you hear me?!"

    # [BGM stop=1000], затемнение
    stop music fadeout 1.0
    $ show_sprites(None)
    $ dissolve_fx("black", duration=1.0, hide=True, window_hide=True)

    th "……… …… …{#dupmerge_0023}"

    # [BG image=+10] louise_room, [BGM play=+19] → t18 — Сиеста приходит в себя
    $ dissolve_fx("louise_room", duration=1.0, hide=True, window_hide=True, new_music="t18")
    $ show_sprites("si 1 sad")

    voice "ch3.4_si_029"
    si "S-sorry. I actually passed out…"

    $ show_sprites(("l 1 happy", "si 1 sad"))

    voice "ch3.4_l_007"
    l "Ah, you're okay. Thank goodness…"

    $ show_sprites(("l 1 happy", "s 1 angry"))

    voice "ch3.4_s_025"
    s "Louise…{#ellip_010_b}"

    $ show_sprites(("l 1 angry", "s 1 angry"))

    voice "ch3.4_l_008"
    l "Wh-what…"

    voice "ch3.4_s_026"
    s "And you, Siesta…"

    $ show_sprites(("si 1 angry", "s 1 angry"))

    voice "ch3.4_si_030"
    si "Y-yes!"

    voice "ch3.4_s_027"
    s "What exactly did you two do?"

    $ show_sprites(("l 3 sad", "s 1 angry"))

    voice "ch3.4_l_009"
    l "I didn't do anything…"

    voice "ch3.4_s_028"
    s "Nothing?! You and Siesta turned this room into an oven! What were you thinking?!"

    $ show_sprites(("l 1 sad", "s 1 angry"))

    voice "ch3.4_s_029"
    s "Haruna's sick! Even a healthy person would get sick if you put them through this!"

    th "But who started this mess?"

    # ==== CHOICE (scene 168) → сцены 169–171 (часть 5) ====
    menu:
        "This was Louise's idea, wasn't it?{#ch3_m168a}":
            jump ch3_5_169

        "This isn't like you, Siesta.{#ch3_m168b}":
            jump ch3_5_170

        "Do you two dislike Haruna?{#ch3_m168c}":
            jump ch3_5_171
