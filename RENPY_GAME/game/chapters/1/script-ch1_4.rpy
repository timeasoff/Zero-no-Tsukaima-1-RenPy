# louise's room night
label ch1_4:
    $ fade_fx("louise_room_night", new_music="t19", sprites=("s 5"))
    voice "ch1.4_s_001"
    s "Well then, I guess I'll call it a night."

    $ show_sprites(("l 4", "s 5"))
    voice "ch1.4_l_001"
    l "Hey, Saito. What are you doing over there in the corner of the room?"

    voice "ch1.4_s_002"
    s "Huh? But I sleep on the straw on the floor…"

    $ show_sprites(("l 4 shy", "s 5"))
    voice "ch1.4_l_002"
    l "I-if you don't mind sleeping on the edge, I'll let you share my bed!"

    voice "ch1.4_s_003"
    s "Huh…? Are you sure?"

    $ show_sprites(("l 4 angry", "s 5"))
    voice "ch1.4_l_003"
    l "Of course! I said so, didn't I? Hurry up and get in bed already!"

    $ show_sprites(("l 4 angry", "s 6 sad"))
    voice "ch1.4_s_004"
    s "Ah… ahh… yeah."

    # sitos dreams
    th "When I first got here, Louise made me sleep on straw because I was her familiar…"
    th "To think I'm actually sharing a bed with Louise!"
    th "Does this mean she's secretly into me, even just a little? Or is it the exact opposite… and I'm completely out of the running?"
    th "…Oh well. Just getting to sleep in a warm bed is bliss."

    voice "ch1.4_l_004"
    l "What are you muttering about? Come on, hurry up and go to sleep!"

    voice "ch1.4_s_005"
    s "Y-yeah."

    play sound sfx_0059
    window hide
    $ show_sprites(None, anim="slide_right") 
    pause(2)

    voice "ch1.4_l_005"
    l "Hey… stop squirming around so much."

    voice "ch1.4_s_006"
    s "Ah, sorry."

    voice "ch1.4_l_006"
    l "It's nothing… I don't mind if you move a little, though."

    voice "ch1.4_s_007"
    s "It's just that I can see the moon really well from this angle… I just couldn't help myself."

    voice "ch1.4_l_007"
    l "W-what's gotten into you…? That's a strange thing to say out of the blue."

    $ dissolve_fx("sky_night", type="cg")
    voice "ch1.4_s_008"
    s "Louise, there are two moons in this world, right?"

    voice "ch1.4_l_008"
    l "Of course there are. Why say something so obvious?"

    voice "ch1.4_s_009"
    s "Yeah… I guess it seems perfectly normal to you, huh?"

    voice "ch1.4_l_009"
    l "Geez… you're such a weirdo."

    th "To Louise, two moons are perfectly normal. To me, though…"
    th "It hits me all over again… I really am in another world."
    th "And now one of my classmates has turned up here… How is that even possible?"

    voice "ch1.4_s_010"
    s "…"

    voice "ch1.4_l_010"
    l "…Hey, Saito…? You still up?"

    voice "ch1.4_s_011"
    s "Zzz…"

    voice "ch1.4_l_011"
    l "Are you asleep…?"

    voice "ch1.4_l_012"
    l "…Geez! Fine then! I'm going to sleep too!"

    jump ch1_5
    
    return