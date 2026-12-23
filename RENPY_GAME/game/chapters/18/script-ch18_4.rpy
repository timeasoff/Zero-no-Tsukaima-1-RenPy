# Глава 18, часть 4 (сцены 724–738): кризис, лаборатория Кольбера, новый план.
# Источник: ps2_source/chapters/chapter_19_貴族の意地.txt (SCENE 724-738).

label ch18_4:
    $ show_sprites(None)

label ch18_4_scene_724:

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # [BGM      bgm      play=+25]
    $ play_bgm("t24", fadein=1.0)
    # [BG       stage    image=+75, level=200]
    $ fade_fx("yard_ruined")
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：よし、なんとかして先生の研究室まで
    $ show_sprites(("l 3 sad", "s 2"))
    voice "ch18_s_184"
    s "Right, let's try to reach the professor's lab somehow. We have nowhere else to go.{#ch18_s_184}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：ちょっと待ってサイト！
    $ show_sprites(("l 1", "s 2"))
    voice "ch18_l_133"
    l "Wait, Saito! That's far too dangerous.{#ch18_l_133}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：じゃあ……。
    $ show_sprites(("l 1", "s 2 sad"))
    voice "ch18_s_185"
    s "Then… what should we do?{#ch18_s_185}"

    # → next scene 727
    jump ch18_4_scene_727

label ch18_4_scene_725:

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # [BGM      bgm      play=+25]
    $ play_bgm("t24", fadein=1.0)
    # [BG       stage    image=+75, level=200]
    $ fade_fx("yard_ruined")
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：一旦退却するしかないか。  [voice 11862]
    $ show_sprites(("l 3 sad", "s 2"))
    voice "ch18_s_186"
    s "I guess we have to retreat for now.{#ch18_s_186}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：退却って……どこによ？  [voice 6395]
    $ show_sprites(("l 1", "s 2"))
    voice "ch18_l_134"
    l "Retreat… to where?{#ch18_l_134}"
    $ tndl(-30)

    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：えーと……。
    $ show_sprites(("l 1", "s 4 angry"))
    voice "ch18_s_187"
    s "Um… Damn, I can't think of anywhere. We're boxed in, huh.{#ch18_s_187}"

    # → next scene 727
    jump ch18_4_scene_727

label ch18_4_scene_726:

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # [BGM      bgm      play=+25]
    $ play_bgm("t24", fadein=1.0)
    # [BG       stage    image=+75, level=200]
    $ fade_fx("yard_ruined")
    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：くそぉ……。
    $ show_sprites(("l 3 sad", "s 4 angry"))
    voice "ch18_s_188"
    s "Damn it… What do we do?{#ch18_s_188}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：この場にとどまってるわけにもいかないし、
    $ show_sprites(("l 1", "s 4 angry"))
    voice "ch18_l_135"
    l "We can't just stay here. Is there anywhere still safe?{#ch18_l_135}"
    $ tndl(30)

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：この状況じゃ、それも期待できない……か。  [voice 11865]
    $ show_sprites(("l 1", "s 4 sad"))
    voice "ch18_s_189"
    s "In this situation, I wouldn't count on that either…{#ch18_s_189}"

    # → next scene 727
    jump ch18_4_scene_727

label ch18_4_scene_727:

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [BGM      bgm      play=+25]
    $ play_bgm("t24", fadein=1.0)
    # [BG       stage    image=+75, level=200]
    $ fade_fx("yard_ruined")
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：そもそもゼロ戦を動かすには、
    $ show_sprites(("l 1", "s 2"))
    voice "ch18_s_190"
    s "To fly the Zero Fighter, we need an open space in the first place.{#ch18_s_190}"

    # サイト：こんなに兵士が多いようだと、
    voice "ch18_s_191"
    s "With this many soldiers around, even with gasoline, we can't just take off.{#ch18_s_191}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：駄目よ！
    $ show_sprites(("l 1 angry", "s 2"))
    voice "ch18_l_136"
    l "No! I have to save everyone…{#ch18_l_136}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BGM      bgm      play=+26]
    $ play_bgm("t25", fadein=1.0)
    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：はぁ？
    $ show_sprites(("l 1 angry", "s 4 angry"))
    voice "ch18_s_192"
    s "Hah? What are you talking about?{#ch18_s_192}"

    # ルイズ：わたしが、女王陛下も学院長も学院のみんなも、
    voice "ch18_l_137"
    l "I have to protect the Queen, the headmaster, everyone at the academy—all of them.{#ch18_l_137}"

    # ルイズ：だって、わたしは虚無の使い手なのよ。
    voice "ch18_l_138"
    l "Because I'm the wielder of Void. The legendary mage. That's why I won the last war.{#ch18_l_138}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：今回だって……。
    $ show_sprites(("l 3 angry", "s 4 angry"))
    voice "ch18_l_139"
    l "This time too… Yes—even if it costs me my life.{#ch18_l_139}"

    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：この、ばか野郎！  [voice 11869]
    voice "ch18_s_193"
    s "You stupid idiot!{#ch18_s_193}"

    play sound sfx_0071
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：なんで殴るの……？
    $ show_sprites(("l 1 angry", "s 4 angry"))
    voice "ch18_l_140"
    l "Why did you hit me…? You familiar, you cur—hitting your mistress!{#ch18_l_140}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：あぁ、殴ったよ。
    $ show_sprites(("l 1 angry", "s 2 angry"))
    voice "ch18_s_194"
    s "Yeah, I hit you. Look, Louise. There's one thing I just can't accept.{#ch18_s_194}"

    # サイト：なんで貴族ってのは、自分の命に割り切りが
    voice "ch18_s_195"
    s "Why are you nobles so ready to throw your lives away?{#ch18_s_195}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：貴族だからじゃないわ。
    $ show_sprites(("l 1", "s 2 angry"))
    voice "ch18_l_141"
    l "It's not because I'm a noble. Unless I use Void, the crisis facing Tristain can't be stopped.{#ch18_l_141}"

    # ルイズ：なら、自分ができることをするのは
    voice "ch18_l_142"
    l "Then isn't it natural to do what I can?{#ch18_l_142}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：ルイズ……。
    $ show_sprites(("l 1", "s 4 sad"))
    voice "ch18_s_196"
    s "Louise… But right now, you're clearly pushing yourself too hard.{#ch18_s_196}"

    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # ルイズ：……！  [voice 6404]
    $ show_sprites(("l 3 sad", "s 4 sad"))
    voice "ch18_l_143"
    l "…!"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：確かにおまえは虚無の魔法使いだよ。
    $ show_sprites(("l 3 sad", "s 2 sad"))
    voice "ch18_s_197"
    s "Sure, you're a Void mage. Even I can see that power is incredible.{#ch18_s_197}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：だけどさ、ルイズはさ……、
    $ show_sprites(("l 3 sad", "s 2"))
    voice "ch18_s_198"
    s "But, Louise… you're just a girl.{#ch18_s_198}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：今のおまえ……強がってるだろ？
    $ show_sprites(("l 3 sad", "s 4 sad"))
    voice "ch18_s_199"
    s "Right now you're pretending to be strong, aren't you? You're scared, aren't you? I can't stand seeing you like that.{#ch18_s_199}"

    # サイト：もっと自分のこと、大事に思ってみろよ。
    voice "ch18_s_200"
    s "Try to value yourself more. Like you always do with me—it's fine to be a selfish Louise.{#ch18_s_200}"

    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # ルイズ：サイト……。  [voice 6405]
    $ show_sprites(("l 1 shy", "s 4 sad"))
    voice "ch18_l_144"
    l "Saito…{#dupmerge_0010}"

    # サイト：な、だから……。  [voice 11877]
    voice "ch18_s_201"
    s "So, look…{#ch18_s_201}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [LAYER    white    image=+2, level=0]
    $ flash_fx("white")
    # [EVENT_CG event    image=+211, level=80]
    $ dissolve_fx("l_hug_s", type="cg")
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # [BGM      bgm      play=+22]
    $ play_bgm("t21", fadein=1.0)
    # ルイズ：あんたなんかに、あんたなんかに
    voice "ch18_l_145"
    l "What would you know about me… what would you know…{#ch18_l_145}"

    # サイト：ルイズ？  [voice 11878]
    voice "ch18_s_202"
    s "Louise?{#ch18_s_202}"

    # ルイズ：ご主人様の言うことなんか全然聞かなくて、
    voice "ch18_l_146"
    l "You never listen to your mistress, you fawn over girls, you're useless and yet you eat like there's no tomorrow…{#ch18_l_146}"

    # ルイズ：そんなあんたに、言われたくないわよ……。
    voice "ch18_l_147"
    l "I don't want to hear that from you—you know nothing of the burden of being born a noble, or of staying one…{#ch18_l_147}"

    # ルイズ：言われたくなんか……、ないわよおっ……。  [voice 6409]
    voice "ch18_l_148"
    l "I don't want to hear it…!{#ch18_l_148}"

    # サイト：……。  [voice 11879]
    voice "ch18_s_203"
    s "…{#ch18_s_203}"

    # ルイズ：わたしだって、虚無の魔法を使うのは
    voice "ch18_l_149"
    l "I'm scared of using Void magic too, you know…{#ch18_l_149}"

    # ルイズ：伝説の魔法とかいっても、
    voice "ch18_l_150"
    l "They call it legendary magic, but I have no idea what it even is.{#ch18_l_150}"

    # ルイズ：もしかしたら、使ったことで死んじゃうかも
    voice "ch18_l_151"
    l "Maybe using it will kill me.{#ch18_l_151}"

    # ルイズ：わたしだって、もっと楽しく生きていたいわよ。
    voice "ch18_l_152"
    l "I want to live a happier life too. But this is the magic I finally got.{#ch18_l_152}"

    # ルイズ：ゼロのルイズ、ゼロのルイズって
    voice "ch18_l_153"
    l "The Zero Louise, the Zero Louise they mocked me as…{#ch18_l_153}"

    # ルイズ：やっと手に入れた、ゼロじゃない初めての
    voice "ch18_l_154"
    l "This is the first thing I've ever had that isn't zero… sniff, ugh…{#ch18_l_154}"

    # サイト：ルイ……  [voice 11880]
    voice "ch18_s_204"
    s "Loui…{#ch18_s_204}"

    # ルイズ：ばかっ……こっちみるな、
    voice "ch18_l_155"
    l "Idiot… Don't look at me, don't talk to me…!{#ch18_l_155}"

    # ルイズ：使い魔のくせに、ご主人様が泣いてる
    voice "ch18_l_156"
    l "As my familiar, you shouldn't see your mistress crying…!{#ch18_l_156}"

    # サイト：ルイズ……。  [voice 11881]
    voice "ch18_s_205"
    s "Louise…"

    # ルイズ：な、なによっ……。
    voice "ch18_l_157"
    l "W-What is it… Are you pitying me?{#ch18_l_157}"

    # サイト：そんなんじゃ……ねぇよ。  [voice 11882]
    voice "ch18_s_206"
    s "That's not it… no.{#ch18_s_206}"

    # サイト：ただ……。
    voice "ch18_s_207"
    s "It's just… I couldn't leave you alone, that's all.{#ch18_s_207}"

    # ルイズ：……。  [voice 6419]
    voice "ch18_l_158"
    l "…{#ch18_l_158}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # → next scene 728
    jump ch18_4_scene_728

label ch18_4_scene_728:

    # [BG       stage    image=+75, level=200]
    $ fade_fx("yard_ruined")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    play sound sfx_0075
    # [VIBRATE vibrate(1)]
    $ shake_fx(duration=0.8)
    # [BGM      bgm      play=+18]
    $ play_bgm("t17", fadein=1.0)
    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：ひっ！？  [voice 6420]
    $ show_sprites(("l 1 angry", "s 2 sad"))
    voice "ch18_l_159"
    l "Eek!?{#ch18_l_159}"

    # [SPRITE   lay5     image=+471, level=160, dir=3B]
    # サイト：誰だっ！  [voice 11884]
    $ show_sprites(("l 1 angry", "s 8 angry"))
    voice "ch18_s_208"
    s "Who's there!{#ch18_s_208}"

    # コルベール：いやいや、その剣を向けるのは勘弁して
    voice "ch18_c_014"
    c "Now, now, surely you can put that sword away, Saito-kun.{#ch18_c_014}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # [SPRITE   lay5     image=+473, level=160, dir=3B]
    # ルイズ：その声……。
    $ show_sprites(("l 1 sad", "s 8 sad"))
    voice "ch18_l_160"
    l "That voice… Mr. Colbert?{#ch18_l_160}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [BGM      bgm      play=+32]
    $ play_bgm("t31", fadein=1.0)
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：その通り。
    $ show_sprites(("c 1",))
    voice "ch18_c_015"
    c "Indeed. And I apologize for interrupting.{#ch18_c_015}"

    # コルベール：だが、知っての通り今は学院の内も外も
    voice "ch18_c_016"
    c "But as you know, things are critical inside and outside the academy. I hope you'll forgive the breach of etiquette.{#ch18_c_016}"

    # [SPRITE   lay9     x=-96, y=0]
    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # ルイズ：べ、別に……。
    $ show_sprites(("c 1", "l 1 shy"))
    voice "ch18_l_161"
    l "N-Not at all… I-I'm fine!{#ch18_l_161}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：ところでコルベール先生、よく無事でしたね。  [voice 11885]
    $ show_sprites(("c 1", "s 2"))
    voice "ch18_s_209"
    s "By the way, professor, you're safe—that's good.{#ch18_s_209}"

    # コルベール：オールド・オスマンの要請があり、
    voice "ch18_c_017"
    c "Old Osmond asked me to find you. I'm glad we met up safely.{#ch18_c_017}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：学院長の？  [voice 11886]
    $ show_sprites(("c 1", "s 2 sad"))
    voice "ch18_s_210"
    s "From the headmaster?{#ch18_s_210}"

    # [SPRITE   lay9     image=+935, level=160, dir=1A]
    # コルベール：うん。
    $ show_sprites(("c 1 sad", "s 2 sad"))
    voice "ch18_c_018"
    c "Yes. Though it seems our last hope—this Zero Fighter—is in a sorry state.{#ch18_c_018}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：えぇ、ガソリンが足りなくて……。
    $ show_sprites(("c 1 sad", "s 4 sad"))
    voice "ch18_s_211"
    s "Eh, we're short on gasoline… Don't you have a spare, professor?{#ch18_s_211}"

    # コルベール：すみません。
    voice "ch18_c_019"
    c "Sorry. With all the recent turmoil, I neglected the refining. This is a lifelong shame for me.{#ch18_c_019}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：そうですか……。  [voice 6423]
    $ show_sprites(("c 1 sad", "l 1 sad"))
    voice "ch18_l_162"
    l "I see…{#ch18_l_162}"

    # [SPRITE   lay9     image=+933, level=160, dir=1A]
    # コルベール：しかし、ゼロ戦が使用不可能と分かった以上、
    $ show_sprites(("c 1 angry", "l 1 sad"))
    voice "ch18_c_020"
    c "Still, now that the Zero Fighter is unusable, staying here is dangerous.{#ch18_c_020}"

    # コルベール：実は今、学院のほとんどがレコン・キスタ軍の
    voice "ch18_c_021"
    c "In fact, most of the academy is now under Reconquista's control.{#ch18_c_021}"

    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：ひとまずゼロ戦には不可視の魔法を
    $ show_sprites(("c 1", "l 1 sad"))
    voice "ch18_c_022"
    c "For now, let's put an invisibility spell on the Zero Fighter. We can't let it be destroyed.{#ch18_c_022}"

    # [SPRITE   lay9     image=+931, level=160, dir=1A]
    # コルベール：さて、今は身を隠すのが先決ですね。
    $ show_sprites(("c 1 happy", "l 1 sad"))
    voice "ch18_c_023"
    c "Now, first we need to hide. And I know just the place for it.{#ch18_c_023}"

    menu:
        "Is there such a place in the academy?{#ch18_4_c_728_1}":
            jump ch18_4_scene_729
        "Louise's room?{#ch18_4_c_728_2}":
            jump ch18_4_scene_730
        "The professor's lab?{#ch18_4_c_728_3}":
            jump ch18_4_scene_731

label ch18_4_scene_729:

    # [SPRITE   lay9     image=+931, level=160, dir=1A]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # [BGM      bgm      play=+32]
    $ play_bgm("t31", fadein=1.0)
    # [BG       stage    image=+75, level=200]
    $ fade_fx("yard_ruined")
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：今の学院に、そんな場所があるんですか？
    $ show_sprites(("c 1 happy", "s 2 sad"))
    voice "ch18_s_212"
    s "Is there such a place left in the academy? From what you say, we can neither flee nor hide…{#ch18_s_212}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：そ、そうですミスタ・コルベール。
    $ show_sprites(("c 1 happy", "l 3"))
    voice "ch18_l_163"
    l "R-Right, Mr. Colbert. Isn't staying inside the academy more dangerous?{#ch18_l_163}"

    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：おいおい、サイトくんも何度か来てる
    $ show_sprites(("c 1", "l 3"))
    voice "ch18_c_024"
    c "Come now, Saito-kun has been there several times, haven't you? It's my lab."

    # [SPRITE   lay1     hide]
    # → next scene 732
    jump ch18_4_scene_732

label ch18_4_scene_730:

    # [SPRITE   lay9     image=+931, level=160, dir=1A]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # [BGM      bgm      play=+32]
    $ play_bgm("t31", fadein=1.0)
    # [BG       stage    image=+75, level=200]
    $ fade_fx("yard_ruined")
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：もしかして、ルイズの部屋ですか？  [voice 11889]
    $ show_sprites(("c 1 happy", "s 2"))
    voice "ch18_s_213"
    s "Could it be Louise's room?{#ch18_s_213}"

    # [SPRITE   lay9     hide]
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：そんなはずないでしょ？
    $ show_sprites(("l 3 angry", "s 2"))
    voice "ch18_l_164"
    l "That can't be. Why would my room be a perfect hiding place?{#ch18_l_164}"
    $ tndl(-30)

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：ほら、相手の裏をかくというか、
    $ show_sprites(("l 3 angry", "s 4 sad"))
    voice "ch18_s_214"
    s "Well, it's, you know, outsmarting the enemy, or…{#ch18_s_214}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：おいおい、サイトくんも何度か来てる
    $ show_sprites(("c 1", "s 4 sad"))
    voice "ch18_c_025"
    c "Come now, Saito-kun has been there several times, haven't you? It's my lab."

    # → next scene 732
    jump ch18_4_scene_732

label ch18_4_scene_731:

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # [SPRITE   lay9     image=+931, level=160, dir=1A]
    # [BGM      bgm      play=+32]
    $ play_bgm("t31", fadein=1.0)
    # [BG       stage    image=+75, level=200]
    $ fade_fx("yard_ruined")
    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：まさか、先生の研究室ですか？  [voice 11891]
    $ show_sprites(("c 1 happy", "s 2"))
    voice "ch18_s_215"
    s "Surely not the professor's lab?{#ch18_s_215}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+341, level=160, dir=2A]
    # ルイズ：研究室？  [voice 6426]
    $ show_sprites(("c 1 happy", "l 3 sad"))
    voice "ch18_l_165"
    l "The lab?{#ch18_l_165}"

    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：そのとおり。
    $ show_sprites(("c 1", "l 3 sad"))
    voice "ch18_c_026"
    c "Exactly. Correct, Saito-kun.{#ch18_c_026}"
    $ tndl(30)

    # [SPRITE   lay1     hide]
    # → next scene 732
    jump ch18_4_scene_732

label ch18_4_scene_732:

    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # [BGM      bgm      play=+32]
    $ play_bgm("t31", fadein=1.0)
    # [BG       stage    image=+75, level=200]
    $ fade_fx("yard_ruined")
    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：え、でもコルベール先生の研究室って校舎の中
    $ show_sprites(("c 1", "s 4 angry"))
    voice "ch18_s_216"
    s "Eh, but the professor's lab is pretty deep inside the school building… We'll be spotted, won't we?{#ch18_s_216}"

    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：そうだな、確かに正規のルートを通っていったら
    voice "ch18_c_027"
    c "True, the official route would be dangerous. Yes, the official route is dangerous.{#ch18_c_027}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：ミスタ・コルベール……まさか。  [voice 6427]
    $ show_sprites(("c 1", "l 1"))
    voice "ch18_l_166"
    l "Mr. Colbert… surely not.{#ch18_l_166}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay9     image=+931, level=160, dir=1A]
    # コルベール：ご案内するよ、ミス・ヴァリエールに
    $ show_sprites(("c 1 happy",))
    voice "ch18_c_028"
    c "Allow me to guide you, Miss Valliere and Saito-kun. This is… the shortcut to my lab.{#ch18_c_028}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay9     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+74, level=200]
    $ fade_fx("dungeon")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+19]
    $ play_bgm("t18", fadein=1.0)
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：え、えぇっ？  [voice 11893]
    $ show_sprites(("l 3 angry", "s 4 angry"))
    voice "ch18_s_217"
    s "E-Eh!?{#ch18_s_217}"

    # ルイズ：これって、もしかして……。  [voice 6428]
    voice "ch18_l_167"
    l "This is, could it be…{#ch18_l_167}"

    # サイト：地下道ッ！？  [voice 11894]
    voice "ch18_s_218"
    s "A secret tunnel!?{#ch18_s_218}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：これこそがこのコルベールに、
    $ show_sprites(("c 1",))
    voice "ch18_c_029"
    c "This is exactly why I'm called the ever-appearing Colbert, you two.{#ch18_c_029}"

    # [SPRITE   lay9     image=+931, level=160, dir=1A]
    # コルベール：さぁ、いざゆかん。
    $ show_sprites(("c 1 happy",))
    voice "ch18_c_030"
    c "Now, onward! To my beloved lab!{#ch18_c_030}"

    # [SPRITE   lay9     hide]
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # [SPRITE   lay5     image=+436, level=160, dir=2B]
    # サイト：はは……。
    $ show_sprites(("l 3 angry", "s 4 happy"))
    voice "ch18_s_219"
    s "Heh. This is a bit of an adventure, isn't it? Right, Louise?{#ch18_s_219}"

    # ルイズ：しらないわよ、もう。  [voice 6429]
    voice "ch18_l_168"
    l "Don't ask me.{#ch18_l_168}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # → next scene 733
    jump ch18_4_scene_733

label ch18_4_scene_733:

    # [BG       stage    image=+83, level=200]
    $ fade_fx("library_table_evening")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+32]
    $ play_bgm("t31", fadein=1.0)
    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：さ、むさくるしいところだが入ってくれたまえ。  [voice 1090]
    $ show_sprites(("c 1",))
    voice "ch18_c_031"
    c "Come in, it's a bit of a mess.{#ch18_c_031}"

    # [SPRITE   lay9     hide]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：お邪魔します……。  [voice 11896]
    $ show_sprites(("l 1 sad", "s 2 sad"))
    voice "ch18_s_220"
    s "Pardon the intrusion…{#ch18_s_220}"

    # ルイズ：失礼します。  [voice 6430]
    voice "ch18_l_169"
    l "Excuse us.{#ch18_l_169}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：さて、早速だが。
    $ show_sprites(("c 1",))
    voice "ch18_c_032"
    c "Right, without further ado. The academy is currently under Reconquista's control.{#ch18_c_032}"

    # コルベール：ほぼ唯一の例外と言えるのがこの場所だがね。  [voice 1092]
    voice "ch18_c_033"
    c "The only exception is this place, more or less.{#ch18_c_033}"

    # コルベール：この研究室は、学院からはかなり離れた
    voice "ch18_c_034"
    c "This lab is quite far from the academy, and from the outside it looks like just a stone shack.{#ch18_c_034}"

    # コルベール：しかも、わたしはこの学院では誰よりも
    voice "ch18_c_035"
    c "And I probably understand the situation better than anyone here. Because…{#ch18_c_035}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [LAYER    white    image=+2, level=0]
    $ flash_fx("white")
    # [EVENT_CG event    image=+133, level=80]
    $ dissolve_fx("mouse", type="cg")
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # [BGM      bgm      play=+30]
    $ play_bgm("t29", fadein=1.0)
    play sound sfx_0068
    # [BG       stage    vibrate=7]
    # [EVENT_CG event    vibrate=7]
    # [SPRITE   lay5     vibrate=7]
    # [SPRITE   lay9     vibrate=7]
    # [SPRITE   lay1     vibrate=7]
    # [VIBRATE vibrate(1)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    reset]
    # [SPRITE   lay5     hide, reset]
    # [SPRITE   lay9     reset]
    # [SPRITE   lay1     hide, reset]
    # ルイズ：ひっ、ネ……ネズミっ！？  [voice 6431]
    $ show_sprites(None)
    voice "ch18_l_170"
    l "Eek, a m-mouse!?{#ch18_l_170}"

    # コルベール：あー、つぶさんでくれよ。
    voice "ch18_c_036"
    c "Oh, don't crush it. This is no ordinary mouse.{#ch18_c_036}"

    # コルベール：何を隠そう、オールド・オスマンの
    voice "ch18_c_037"
    c "Believe it or not, it's Old Osmond's familiar.{#ch18_c_037}"

    # ルイズ：これが？
    voice "ch18_l_171"
    l "This? It just looks like a small white mouse…{#ch18_l_171}"

    # コルベール：物事を見かけだけで判断してはいけないよ、
    voice "ch18_c_038"
    c "Don't judge by appearances, Miss Valliere. That goes for your familiar too.{#ch18_c_038}"

    # ルイズ：え、えぇ……まぁ。  [voice 6433]
    voice "ch18_l_172"
    l "E-Eh… Well, yes.{#ch18_l_172}"

    # コルベール：わたしは、オールド・オスマンが
    voice "ch18_c_039"
    c "I was given a task before Old Osmond entered negotiations with Akina.{#ch18_c_039}"

    # [EVENT_CG event    image=+134, level=80]
    $ dissolve_fx("mouse_2", type="cg")
    # コルベール：この使い魔……モートソグニルを
    voice "ch18_c_040"
    c "I was entrusted with this familiar—Mortosgnir.{#ch18_c_040}"

    # コルベール：それから、彼を通じて学院長室に軟禁されてる
    voice "ch18_c_041"
    c "Through him, I've been in contact with Old Osmond, confined in the headmaster's office.{#ch18_c_041}"

    # [EVENT_CG event    image=+133, level=80]
    $ dissolve_fx("mouse", type="cg")
    # サイト：は、はぁ……そうなんですか。  [voice 11897]
    voice "ch18_s_221"
    s "H-Haa… Is that so.{#ch18_s_221}"

    # サイト：（いったいどうやってネズミと
    th "How does one even communicate with a mouse…?{#ch18_s_222}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay9     hide]
    # [SPRITE   lay1     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+83, level=200]
    $ fade_fx("library_table_evening")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay9     image=+933, level=160, dir=1A]
    # [BGM      bgm      play=+32]
    $ play_bgm("t31", fadein=1.0)
    # コルベール：さて、重要なのはここからだ。
    $ show_sprites(("c 1 angry",))
    voice "ch18_c_042"
    c "Now, here's the important part. Weatherly's target is the Void mage and her familiar…{#ch18_c_042}"

    # コルベール：つまりミス・ヴァリエールとサイトくんについて
    voice "ch18_c_043"
    c "In other words, information on Miss Valliere and Saito-kun, and probably capturing you both.{#ch18_c_043}"

    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：さらに、学院が収集した
    $ show_sprites(("c 1",))
    voice "ch18_c_044"
    c "Plus, seizing the magic items the academy has collected and learning how to use them.{#ch18_c_044}"

    # コルベール：オールド・オスマンはウェザリーの
    voice "ch18_c_045"
    c "Old Osmond has steadfastly refused all of Weatherly's demands.{#ch18_c_045}"

    # [SPRITE   lay9     image=+933, level=160, dir=1A]
    # コルベール：それに対してウェザリーは、
    $ show_sprites(("c 1 angry",))
    voice "ch18_c_046"
    c "In response, Weatherly threatens to wipe out everyone inside the academy, teachers and students alike, whether they resist or not. {#ch18_c_046}"

    # コルベール：無論その手段はアキナくんの爆弾と、
    voice "ch18_c_047"
    c "Naturally, the means would be Akina's bombs and a barrage from the aerial ships.{#ch18_c_047}"

    # [SPRITE   lay9     image=+935, level=160, dir=1A]
    # コルベール：聞くところによると、王都トリスタニアの方
    $ show_sprites(("c 1 sad",))
    voice "ch18_c_048"
    c "I hear the capital, Tristain, is in terrible shape too—street fighting, the approaching Reconquista fleet.{#ch18_c_048}"

    # コルベール：これでは、支援は期待できないだろう。
    voice "ch18_c_049"
    c "We can't expect reinforcements. The same goes for the surrounding nobles.{#ch18_c_049}"

    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：そこで、今回、わたしは今回の事件を
    $ show_sprites(("c 1",))
    voice "ch18_c_050"
    c "So I'd like to take charge of this incident myself.{#ch18_c_050}"

    # [SPRITE   lay9     x=-96, y=0]
    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：は、はぁ……。  [voice 11898]
    $ show_sprites(("c 1", "s 4 sad"))
    voice "ch18_s_223"
    s "H-Haa…{#ch18_s_223}"

    # コルベール：作戦の目的は幾つかある。
    voice "ch18_c_051"
    c "The operation has several goals. First, eliminate the enemy forces inside the academy.{#ch18_c_051}"

    # コルベール：さらに作戦指揮官であるウェザリーと、
    voice "ch18_c_052"
    c "Then, neutralizing and restraining Weatherly—the operation's commander—and Akina.{#ch18_c_052}"

    # コルベール：学院内に仕掛けられた爆弾の無効化も
    voice "ch18_c_053"
    c "Disarming the bombs planted around the academy is also pending, but probably only Akina can handle them.{#ch18_c_053}"

    # コルベール：彼女を拘束すれば爆弾の脅威は消える。  [voice 1113]
    voice "ch18_c_054"
    c "If we restrain her, the bomb threat disappears.{#ch18_c_054}"

    # [SPRITE   lay9     image=+933, level=160, dir=1A]
    # コルベール：最後に……これが問題だが、
    $ show_sprites(("c 1 angry", "s 4 sad"))
    voice "ch18_c_055"
    c "Finally… here's the problem—the aerial ship lounging above the academy.{#ch18_c_055}"

    # コルベール：これは取り扱いが難しい。
    voice "ch18_c_056"
    c "This one is difficult. Left alone, it could link up with Reconquista's main fleet.{#ch18_c_056}"

    # [SPRITE   lay9     x=-96, y=0]
    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：ゼロ戦さえ動かせりゃなぁ……。
    $ show_sprites(("c 1 angry", "s 4 angry"))
    voice "ch18_s_224"
    s "If only I could get the Zero Fighter running… One ship, I think I could manage.{#ch18_s_224}"

    # [SPRITE   lay9     hide]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：うーん……。  [voice 6434]
    $ show_sprites(("l 1 sad", "s 4 angry"))
    voice "ch18_l_173"
    l "Mm…{#ch18_l_173}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay9     image=+935, level=160, dir=1A]
    # コルベール：ないものねだりをしても仕方がない。
    $ show_sprites(("l 1 sad", "c 1 sad"))
    voice "ch18_c_057"
    c "Wishing for what we don't have is pointless. We'll have to improvise…{#ch18_c_057}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：やります。  [voice 6435]
    $ show_sprites(("l 3", "c 1 sad"))
    voice "ch18_l_174"
    l "I'll do it.{#ch18_l_174}"

    # [SPRITE   lay9     image=+933, level=160, dir=1A]
    # コルベール：ん？
    $ show_sprites(("l 3", "c 1 angry"))
    voice "ch18_c_058"
    c "Hm? Miss Valliere, you just said…{#ch18_c_058}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：あの戦艦は、わたしが引き受けます。  [voice 6436]
    $ show_sprites(("l 3 angry", "c 1 angry"))
    voice "ch18_l_175"
    l "I'll take that battleship.{#ch18_l_175}"

    # [SPRITE   lay9     hide]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：ルイズ、おまえまさか……。  [voice 11900]
    $ show_sprites(("l 3 angry", "s 2 angry"))
    voice "ch18_s_225"
    s "Louise, surely you don't mean…{#ch18_s_225}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：そうよ、虚無の魔法を使うの。
    $ show_sprites(("l 3", "s 2 angry"))
    voice "ch18_l_176"
    l "Yes. I'll use Void magic. Fortunately, they don't seem to know exactly what my Void magic does.{#ch18_l_176}"

    # ルイズ：誰もその全容を知らない魔法なら……
    voice "ch18_l_177"
    l "If nobody knows its full nature, it should surprise them—and be quite effective.{#ch18_l_177}"

    # ルイズ：いかがでしょうか？
    voice "ch18_l_178"
    l "What do you think, Mr. Colbert?{#ch18_l_178}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：ふむ……そうだね。
    $ show_sprites(("l 3", "c 1"))
    voice "ch18_c_059"
    c "Hmm… Yes, it's worth trying. But how good are our chances?{#ch18_c_059}"

    menu:
        "No, that's a bit much…{#ch18_4_c_733_1}":
            jump ch18_4_scene_734
        "What is Louise going to use?{#ch18_4_c_733_2}":
            jump ch18_4_scene_735
        "Oh, even I don't get it{#ch18_4_c_733_3}":
            jump ch18_4_scene_736

label ch18_4_scene_734:

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # [BGM      bgm      play=+32]
    $ play_bgm("t31", fadein=1.0)
    # [BG       stage    image=+83, level=200]
    $ fade_fx("library_table_evening")
    # [SPRITE   lay9     hide]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：いや、ルイズのアレは……。
    $ show_sprites(("l 3", "s 2 sad"))
    voice "ch18_s_226"
    s "No, Louise's power is… I mean, we might turn the whole academy to ash with it.{#ch18_s_226}"

    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # ルイズ：な、なんですってぇっ……！  [voice 6440]
    $ show_sprites(("l 3 angry", "s 2 sad"))
    voice "ch18_l_179"
    l "W-What was that!?{#ch18_l_179}"
    $ tndl(-30)

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：いや、だってあの時もさ……。  [voice 11902]
    $ show_sprites(("l 3 angry", "s 4 sad"))
    voice "ch18_s_227"
    s "I mean, back then too…{#ch18_s_227}"

    # → next scene 737
    jump ch18_4_scene_737

label ch18_4_scene_735:

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # [BGM      bgm      play=+32]
    $ play_bgm("t31", fadein=1.0)
    # [BG       stage    image=+83, level=200]
    $ fade_fx("library_table_evening")
    # [SPRITE   lay9     hide]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：ルイズ、おまえ……。
    $ show_sprites(("l 3", "s 2 angry"))
    voice "ch18_s_228"
    s "Louise… what do you intend to use? Surely not that thing from the other day…?{#ch18_s_228}"

    # → next scene 737
    jump ch18_4_scene_737

label ch18_4_scene_736:

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # [BGM      bgm      play=+32]
    $ play_bgm("t31", fadein=1.0)
    # [BG       stage    image=+83, level=200]
    $ fade_fx("library_table_evening")
    # [SPRITE   lay9     hide]
    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：お、俺にも分からないんだけど。  [voice 11904]
    $ show_sprites(("l 3", "s 2 sad"))
    voice "ch18_s_229"
    s "E-Er, I don't understand it myself.{#ch18_s_229}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：大丈夫よ、あの戦艦をバッチリ
    voice "ch18_l_180"
    l "It's fine! I'll take that battleship down perfectly!{#ch18_l_180}"
    $ tndl(30)

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：ま、まさかこのあいだのアレを……？  [voice 11905]
    $ show_sprites(("l 3", "s 2 angry"))
    voice "ch18_s_230"
    s "Surely not that thing from the other day…?{#ch18_s_230}"

    # → next scene 737
    jump ch18_4_scene_737

label ch18_4_scene_737:

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # [SPRITE   lay1     image=+339, level=160, dir=2A]
    # [BGM      bgm      play=+32]
    $ play_bgm("t31", fadein=1.0)
    # [BG       stage    image=+83, level=200]
    $ fade_fx("library_table_evening")
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：あんた、まさかわたしがエクスプロージョンを
    $ show_sprites(("l 1 sad", "s 4 sad"))
    voice "ch18_l_181"
    l "You don't think I'd use Explosion, do you?{#ch18_l_181}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：え……。
    voice "ch18_s_231"
    s "Eh… Isn't it?{#ch18_s_231}"

    # [SPRITE   lay1     image=+335, level=160, dir=2A]
    # ルイズ：いくらわたしでも、学院でエクスプロージョンを
    $ show_sprites(("l 3", "s 4 sad"))
    voice "ch18_l_182"
    l "Even I can imagine what would happen if I used Explosion in the academy.{#ch18_l_182}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：え、ということは……。  [voice 11907]
    $ show_sprites(("l 3", "s 2 sad"))
    voice "ch18_s_232"
    s "Eh, so that means…{#ch18_s_232}"

    # [SPRITE   lay1     image=+337, level=160, dir=2A]
    # ルイズ：新しい魔法をつかうの。
    $ show_sprites(("l 3 happy", "s 2 sad"))
    voice "ch18_l_183"
    l "I'll use a new spell. The right magic for a situation like this.{#ch18_l_183}"

    # ルイズ：うまくいけば、１人の犠牲もナシに学院を
    voice "ch18_l_184"
    l "If it works, we can retake the academy without a single casualty.{#ch18_l_184}"

    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：信じて、いいんだな？  [voice 11908]
    $ show_sprites(("l 3 happy", "s 2 angry"))
    voice "ch18_s_233"
    s "I can trust you, right?{#ch18_s_233}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：わたしはあんたのご主人様よ。
    $ show_sprites(("l 1 angry", "s 2 angry"))
    voice "ch18_l_185"
    l "I'm your mistress. Who else would you trust?{#ch18_l_185}"

    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：分かったよ。
    $ show_sprites(("l 1 angry", "s 2"))
    voice "ch18_s_234"
    s "Got it. Let's bet on my mistress, then.{#ch18_s_234}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：どうやらご主人様と使い魔で話はまとまった
    $ show_sprites(("c 1", "s 2"))
    voice "ch18_c_060"
    c "Looks like mistress and familiar have come to an agreement. Then I'll help too.{#ch18_c_060}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：協力ですか？  [voice 11910]
    $ show_sprites(("c 1", "s 2 sad"))
    voice "ch18_s_235"
    s "Help?{#ch18_s_235}"

    # コルベール：ウェザリーのことだ。  [voice 1120]
    voice "ch18_c_061"
    c "About Weatherly.{#ch18_c_061}"

    # サイト：ウェザリーの？  [voice 11911]
    voice "ch18_s_236"
    s "Weatherly?{#ch18_s_236}"

    # コルベール：学院長室の中で、おかしな音が聞こえた
    voice "ch18_c_062"
    c "Do you remember the strange sound in the headmaster's office?{#ch18_c_062}"

    # [SPRITE   lay9     image=+933, level=160, dir=1A]
    # コルベール：実はだね、ウェザリーは心を操る
    $ show_sprites(("c 1 angry", "s 2 sad"))
    voice "ch18_c_063"
    c "The truth is, Weatherly seems to be a user of mind-controlling magic. She controls hearts through sound.{#ch18_c_063}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：催眠術、みたいなものですか？  [voice 11912]
    $ show_sprites(("c 1 angry", "s 4 sad"))
    voice "ch18_s_237"
    s "Like hypnosis?{#ch18_s_237}"

    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：わたしも見たことがない魔法だがね。
    $ show_sprites(("c 1", "s 4 sad"))
    voice "ch18_c_064"
    c "It's magic I've never seen before. Probably unique to Weatherly.{#ch18_c_064}"

    # コルベール：アキナくんだったかな？
    voice "ch18_c_065"
    c "And Akina-kun? She must be controlling Haruna-kun in a similar way.{#ch18_c_065}"

    # サイト：何か対抗する方法はないんですか？  [voice 11913]
    voice "ch18_s_238"
    s "Isn't there a way to counter it?{#ch18_s_238}"

    # コルベール：これを見たまえ。  [voice 1125]
    voice "ch18_c_066"
    c "Look at this.{#ch18_c_066}"

    # サイト：（そう言うとコルベール先生は、何やら木製の小さな物体を取り出した）
    th "As he said that, Professor Colbert took out some small wooden object.{#ch18_s_248}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：えと……なんでしょうか、これ？
    $ show_sprites(("c 1", "l 1 sad"))
    voice "ch18_l_186"
    l "Um… What's this? It looks like earplugs.{#ch18_l_186}"

    # [SPRITE   lay9     image=+931, level=160, dir=1A]
    # コルベール：見てのとおり、耳栓だ。
    $ show_sprites(("c 1 happy", "l 1 sad"))
    voice "ch18_c_067"
    c "As you see, earplugs. Though enchanted with a special wind spell.{#ch18_c_067}"

    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：この耳栓をつけていれば、ウェザリーが
    $ show_sprites(("c 1", "l 1 sad"))
    voice "ch18_c_068"
    c "With these in, Weatherly's magic will be nullified when she tries it.{#ch18_c_068}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     image=+401, level=160, dir=1B]
    # サイト：すごいですね。
    $ show_sprites(("c 1", "s 2"))
    voice "ch18_s_239"
    s "Amazing. Made in no time…{#ch18_s_239}"

    # [SPRITE   lay9     image=+931, level=160, dir=1A]
    # コルベール：あ、いや、基本的にはオールド・オスマンの
    $ show_sprites(("c 1 happy", "s 2"))
    voice "ch18_c_069"
    c "Ah, no—it's mostly thanks to Old Osmond's help. Quite the headmaster, isn't he?{#ch18_c_069}"

    # サイト：これで春奈を元に戻せるのですか？  [voice 11915]
    voice "ch18_s_240"
    s "Can this bring Haruna back?{#ch18_s_240}"

    # [SPRITE   lay9     image=+935, level=160, dir=1A]
    # コルベール：残念ながら、それは難しいと思う。  [voice 1129]
    $ show_sprites(("c 1 sad", "s 2"))
    voice "ch18_c_070"
    c "Sadly, that will be difficult.{#ch18_c_070}"

    # コルベール：操ることはできなくても、
    voice "ch18_c_071"
    c "Even if we stop the control, removing the personality created in her mind won't be easy.{#ch18_c_071}"

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # サイト：そうですか……。  [voice 11916]
    $ show_sprites(("c 1 sad", "s 2 sad"))
    voice "ch18_s_241"
    s "I see…{#ch18_s_241}"

    # [SPRITE   lay9     image=+929, level=160, dir=1A]
    # コルベール：同じものは１０個ほど用意することができた。
    $ show_sprites(("c 1", "s 2 sad"))
    voice "ch18_c_072"
    c "I managed to prepare about ten of these. Use them when calling on Miss Zerbst or Miss Tabitha for help.{#ch18_c_072}"

    # コルベール：モートソグニルによれば、あの２人は未だ
    voice "ch18_c_073"
    c "According to Mortosgnir, those two haven't been captured yet.{#ch18_c_073}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：ミスタ・コルベール。
    $ show_sprites(("c 1", "l 1"))
    voice "ch18_l_187"
    l "Mr. Colbert, thank you for your efforts.{#ch18_l_187}"

    # コルベール：うむ。
    voice "ch18_c_074"
    c "Good. Now that we have a countermeasure, let's hold a real strategy meeting.{#ch18_c_074}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay1     hide]
    # [SPRITE   lay9     hide]
    # [BG       stage    hide]
    # → next scene 738
    jump ch18_4_scene_738

label ch18_4_scene_738:

    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+20]
    $ play_bgm("t19", fadein=1.0)
    # サイト：（結局、俺達の学園奪還計画は、
    th "In the end, our plan to retake the academy was set for just after dawn.{#ch18_s_242}"

    # サイト：（敵兵士達の動きも鈍いと思われることと、
    th "The enemy soldiers would be slower then, and Louise wanted to reach the capital as soon as possible.{#ch18_s_243}"

    # サイト：（というわけで、俺達は明日に備えて
    th "So we decided to turn in early to prepare for tomorrow—but…{#ch18_s_244}"

    # サイト：（だめだ、最初の２、３時間軽く寝ただけで
    th "No good. I slept lightly for the first two or three hours, then couldn't sleep anymore.{#ch18_s_245}"

    # サイト：（なんだかちょっと前にも
    th "I feel like something like this happened not too long ago…{#ch18_s_246}"

    # サイト：（俺ってつくづくワンパターンな行動しか
    th "I really only ever act the same way, don't I…{#ch18_s_247}"

    stop sound
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]

    # 【デート】ルイズ → scene 1199 (dateItem), date((0x01000000 +739)) → ch19
    # Гейт даты: zero_tundele < 40 → getTunScene() (chapter_90),
    # >= 211 → getDeleScene() (chapter_91). Канон SCENE_0003.txt:2551-2585,
    # 18+18 входов через tndl_call_extra(). Шаблон — ch1_10:18.
    if zero_tundele < 40:
        $ tndl_shown = tndl_call_extra(True, zero_tun_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch19
    if zero_tundele >= 211:
        $ tndl_shown = tndl_call_extra(False, zero_dele_event)
        if tndl_shown:
            $ fade_fx("black")
            stop music fadeout 1.0
            jump ch19
    $ portrait_choice([
        {"char": "louise", "text": "Go on a date with Louise", "target": "date_louise_ch18_4"},
    ])

    # ==== КОНЕЦ ГЛАВЫ 18 ====
    # Исправление выхода: game_end → ch19 (продолжение — script-ch19_1.rpy)
    jump ch19
    return

# ============================================================
# ДАТА (extra scenes 1199–1203) — вход через portrait_choice сцены 738.
# PS2: dateItem("ルイズ", 1199) → date(739). Возврат → jump ch19.
# ============================================================
label date_louise_ch18_4:

    # ==== SCENE 1199: ночной лес ====
    # [BG stage image=+87] → forest_night
    $ fade_fx("forest_night")
    # [TRANS trans("crossfade", 1000)]
    # [BGM bgm play=+20]
    $ play_bgm("t19", fadein=1.0)
    # [SE se1 play=+42, loop]
    play sound sfx_0042
    # [SPRITE lay5 image=+401]
    # サイト：うーん、夜の森ってのは結構不気味だな。  [voice 8908]
    $ show_sprites(("s 2",))
    voice "ch18_s_249"
    s "Hmm, the forest at night is pretty eerie, isn't it?{#ch18_s_249}"
    # サイト：でも、夜の空気自体は嫌いじゃないな。静かで、なんか落ち着く……。  [voice 8909]
    voice "ch18_s_250"
    s "Still, I don't mind the night air. It's quiet, and kind of calming…{#ch18_s_250}"
    # [BGM stop=1000] / [SE se0 play=+75] / [BGM play=+18]
    stop music fadeout 1.0
    play sound sfx_0075
    $ play_bgm("t17", fadein=1.0)
    # [SPRITE lay5 image=+405]
    # サイト：まさか……。レコン・キスタの兵士？  [voice 8910]
    $ show_sprites(("s 2 angry",))
    voice "ch18_s_251"
    s "No way… A Reconquista soldier?{#ch18_s_251}"
    # ルイズ：うー……迷っちゃったかも。おかしいな、普段はお馴染みの場所のはずなのに……。  [voice 4788]
    voice "ch18_l_188"
    l "Ugh… I think I got lost. That's strange—this place should be familiar…{#ch18_l_188}"
    # [SPRITE lay5 image=+407]
    # サイト：ルイズ？  [voice 8911]
    $ show_sprites(("s 2 sad",))
    voice "ch18_s_252"
    s "Louise?{#ch18_s_252}"
    # [BGM stop=1000] / [BGM play=+12] / [VIBRATE vibrate(1)]
    stop music fadeout 1.0
    $ play_bgm("t11", fadein=1.0)
    $ shake_fx(duration=0.8)
    # [SPRITE lay5 x=224] / [SPRITE lay1 image=+306]
    # ルイズ：うひぃっ！？！む、むぐぅっ？  [voice 4789]
    $ show_sprites(("l 1 angry", "s 2 sad"))
    voice "ch18_l_189"
    l "Eek!? M-Mmff!?{#ch18_l_189}"
    # [SPRITE lay5 image=+405]
    # サイト：大きな声出すな、敵が見回りでもしてたらどうすんだよ。  [voice 8912]
    $ show_sprites(("l 1 angry", "s 2 angry"))
    voice "ch18_s_253"
    s "Don't shout. If the enemy's patrolling nearby, what are we supposed to do?{#ch18_s_253}"
    # ルイズ：ふぁ、ふぁいと……？ぷ、ぷふぁっ……！  [voice 4790]
    voice "ch18_l_190"
    l "Mm… fight…? Pf, pfft…!{#ch18_l_190}"
    # [SPRITE lay1 image=+339]
    # ルイズ：い、いきなり何すんのよ！口をふさがれた時は本気で心臓が止まるかって思ったんだからね！！  [voice 4791]
    $ show_sprites(("l 3 angry", "s 2 angry"))
    voice "ch18_l_191"
    l "W-What are you doing?! When you covered my mouth I honestly thought my heart would stop!!{#ch18_l_191}"
    # [SPRITE lay5 image=+440]
    # サイト：それは悪かったよ。でも、声かけたら思いきり叫ぶから……。  [voice 8913]
    $ show_sprites(("l 3 angry", "s 4 sad"))
    voice "ch18_s_254"
    s "Sorry about that. But if I called out to you, you'd scream at the top of your lungs…{#ch18_s_254}"
    # ルイズ：誰もいない夜の森の中を歩いてて背後から名前呼ばれて、びっくりしない人間がいたら顔を拝んでみたいわよ。  [voice 4792]
    voice "ch18_l_192"
    l "If there's anyone who wouldn't jump out of their skin when someone calls their name from behind in an empty forest at night, I'd like to see their face.{#ch18_l_192}"
    # [SPRITE lay5 image=+407]
    # サイト：タバサとか。  [voice 8914]
    $ show_sprites(("l 3 angry", "s 2 sad"))
    voice "ch18_s_255"
    s "Tabitha, for one.{#ch18_s_255}"
    # [SPRITE lay1 image=+306]
    # ルイズ：って、即答っ！  [voice 4793]
    $ show_sprites(("l 1 angry", "s 2 sad"))
    voice "ch18_l_193"
    l "H-Hey, that was instant!{#ch18_l_193}"
    # [SPRITE lay5 image=+405]
    # サイト：ところで、どうしてこんな時間に外をうろついてたんだ？明日は何をやるのか分かってるだろ？  [voice 8915]
    $ show_sprites(("l 1 angry", "s 2 angry"))
    voice "ch18_s_256"
    s "Anyway, why were you wandering around outside at this hour? You know what we're doing tomorrow, don't you?{#ch18_s_256}"
    # [SPRITE lay1 image=+302]
    # ルイズ：あんたこそ、いったいどうしたのよ。  [voice 4794]
    $ show_sprites(("l 1", "s 2 angry"))
    voice "ch18_l_194"
    l "What about you? What are you doing out here?{#ch18_l_194}"
    # [SPRITE lay5 image=+438]
    # サイト：質問に質問で返してくるか。おまえ、ひょっとして……、  [voice 8916]
    $ show_sprites(("l 1", "s 4 angry"))
    voice "ch18_s_257"
    s "Answering a question with a question? You don't happen to…{#ch18_s_257}"

    # 【選択肢】頭を冷やしに来たのか？/軍艦を偵察に来たのか？/逃げ出すつもりだったとか？ → 1200/1201/1202
    menu:
        "Did you come to cool your head?{#ch18_4_c_1199_1}":
            # ==== SCENE 1200 ====
            # [BGM play=+12] / [SE se1 play=+42] / [BG +87]
            $ play_bgm("t11", fadein=1.0)
            play sound sfx_0042
            $ fade_fx("forest_night")
            # [SPRITE lay5 image=+440]
            # サイト：頭でも冷やしに来たのか？  [voice 8917]
            $ show_sprites(("l 1", "s 4 sad"))
            voice "ch18_s_258"
            s "Did you come out here to cool your head?{#ch18_s_258}"
            # [SPRITE lay1 image=+335]
            # ルイズ：な、なんかさりげなくひどいこと言うわね。わたしはいたって冷静よ。ただ……。  [voice 4795]
            $ show_sprites(("l 3", "s 4 sad"))
            voice "ch18_l_195"
            l "W-What a casually cruel thing to say. I'm perfectly calm. It's just…{#ch18_l_195}"
            # [SPRITE lay5 image=+407]
            # サイト：ただ？  [voice 8918]
            $ show_sprites(("l 3", "s 2 sad"))
            voice "ch18_s_259"
            s "Just?{#ch18_s_259}"
            # [SPRITE lay1 image=+302]
            # ルイズ：いろいろ考えてたらモヤモヤしてきて、ちょっと夜風に当たりに来ただけ。  [voice 4796]
            $ show_sprites(("l 1", "s 2 sad"))
            voice "ch18_l_196"
            l "I was thinking about things and got all worked up, so I came out for a bit of night air. That's all.{#ch18_l_196}"

        "Did you come to scout the warship?{#ch18_4_c_1199_2}":
            # ==== SCENE 1201 ====
            $ play_bgm("t11", fadein=1.0)
            play sound sfx_0042
            $ fade_fx("forest_night")
            # [SPRITE lay5 image=+407]
            # サイト：軍艦を偵察に来たのか？  [voice 8919]
            $ show_sprites(("l 1", "s 2 sad"))
            voice "ch18_s_260"
            s "Did you come to scout the warship?{#ch18_s_260}"
            # [SPRITE lay1 image=+306]
            # ルイズ：ち、違うわよ！わたしは軍人じゃないんだから、軍艦なんか眺めたってよく分からないし。  [voice 4797]
            $ show_sprites(("l 1 angry", "s 2 sad"))
            voice "ch18_l_197"
            l "N-No, I didn't! I'm not a soldier—I wouldn't know what I was looking at anyway.{#ch18_l_197}"
            # [SPRITE lay1 image=+308]
            # ルイズ：でも、こんな大きな軍艦と対峙しなきゃいけないのね……。  [voice 4798]
            $ show_sprites(("l 1 sad", "s 2 sad"))
            voice "ch18_l_198"
            l "Still, I have to face a warship that big…{#ch18_l_198}"

        "Were you thinking of running away?{#ch18_4_c_1199_3}":
            # ==== SCENE 1202 ====
            $ play_bgm("t11", fadein=1.0)
            play sound sfx_0042
            $ fade_fx("forest_night")
            # [SPRITE lay5 image=+440]
            # サイト：逃げ出すつもりだったとか？  [voice 8920]
            $ show_sprites(("l 1", "s 4 sad"))
            voice "ch18_s_261"
            s "Were you thinking of running away?{#ch18_s_261}"
            # [SPRITE lay1 image=+308]
            # ルイズ：そうね。そうできたらどんなにいいだろうって、思いながら月を見上げてたわ。  [voice 4799]
            $ show_sprites(("l 1 sad", "s 4 sad"))
            voice "ch18_l_199"
            l "Yes. I was looking up at the moon, thinking how wonderful it would be if I could.{#ch18_l_199}"
            # [SPRITE lay5 image=+407]
            # サイト：不安、か？  [voice 8921]
            $ show_sprites(("l 1 sad", "s 2 sad"))
            voice "ch18_s_262"
            s "Are you worried?{#ch18_s_262}"
            # ルイズ：こんな状況で不安にならない人間なんて……。わたしはそんな人間にはなりたくないわよ。  [voice 4800]
            voice "ch18_l_200"
            l "Anyone who isn't worried in a situation like this… I don't want to be that kind of person.{#ch18_l_200}"

    # ==== SCENE 1203 (общая ветка) ====
    $ play_bgm("t11", fadein=1.0)
    play sound sfx_0042
    $ fade_fx("forest_night")
    # [SPRITE lay1 image=+302] / [SPRITE lay5 image=+407]
    # サイト：……。  [voice 8922]
    $ show_sprites(("l 1", "s 2 sad"))
    voice "ch18_s_263"
    s "…{#ch18_s_263}"
    # ルイズ：初めての虚無の魔法。それも失敗は絶対に許されない……。  [voice 4801]
    voice "ch18_l_201"
    l "My first use of Void magic. And failure is absolutely not an option…{#ch18_l_201}"
    # [SPRITE lay1 image=+308]
    # ルイズ：わたし、ちょっと前までは『ゼロのルイズ』だったのよ！  [voice 4802]
    $ show_sprites(("l 1 sad", "s 2 sad"))
    voice "ch18_l_202"
    l "Until just recently, I was 'Zero Louise'!{#ch18_l_202}"
    # ルイズ：何にもできない、何の取り柄もないからっぽのルイズ。  [voice 4803]
    voice "ch18_l_203"
    l "Louise the zero—good for nothing, with no talent at all.{#ch18_l_203}"
    # [SPRITE lay1 image=+302]
    # ルイズ：そんなゼロだった頃のわたしが、わたしがささやくの。  [voice 4804]
    $ show_sprites(("l 1", "s 2 sad"))
    voice "ch18_l_204"
    l "And that zero I used to be is the one whispering to me now.{#ch18_l_204}"
    # [SPRITE lay1 image=+341]
    # ルイズ：学院のみんなやトリスタニアを救えるのか、レコン・キスタと渡り合えるのかってね。  [voice 4805]
    $ show_sprites(("l 3 sad", "s 2 sad"))
    voice "ch18_l_205"
    l "Asking whether I can save everyone at the academy and Tristain—whether I can stand up to Reconquista.{#ch18_l_205}"
    # ルイズ：女王陛下のことも気になるし……。はぁ。  [voice 4806]
    voice "ch18_l_206"
    l "And I'm worried about Her Majesty too… Haaah.{#ch18_l_206}"
    # [SPRITE lay1 image=+308]
    # ルイズ：サイト……。わたし、重圧につぶれそうなの。  [voice 4807]
    $ show_sprites(("l 1 sad", "s 2 sad"))
    voice "ch18_l_207"
    l "Saito… I feel like I'm being crushed under the weight of it all.{#ch18_l_207}"
    # [SPRITE lay5 image=+434]
    # サイト：難しく考えるなよ。なるようになるって。  [voice 8923]
    $ show_sprites(("l 1 sad", "s 4"))
    voice "ch18_s_264"
    s "Don't overthink it. Things'll work out somehow.{#ch18_s_264}"
    # [SPRITE lay1 image=+306]
    # ルイズ：何よそれ！もうちょっと気の利いたなぐさめとかはげましとか言えないの？  [voice 4808]
    $ show_sprites(("l 1 angry", "s 4"))
    voice "ch18_l_208"
    l "What's that supposed to mean! Can't you say something nicer—some real comfort or encouragement?{#ch18_l_208}"
    # サイト：今ここにいるのが俺じゃなくて、こないだの劇の王子さまみたいな奴だったら、そーゆーことも言えたかもな。  [voice 8924]
    voice "ch18_s_265"
    s "If it weren't me here, but some guy like the prince from that play the other day, maybe I could say stuff like that.{#ch18_s_265}"
    # [SPRITE lay5 image=+402]
    # サイト：朝焼け色の髪をした、ボクの小さなご主人様。いつでも勝利の女神はきみのそばにひかえているよ。  [voice 8925]
    $ show_sprites(("s 2",))
    voice "ch18_s_266"
    s "My little mistress with hair the color of sunrise. The goddess of victory is always by your side.{#ch18_s_266}"
    # [SPRITE lay5 image=+404]
    # サイト：だってほら、きみの美貌はあらゆるものを従えてしまうのだから。  [voice 8926]
    $ show_sprites(("s 2 happy",))
    voice "ch18_s_267"
    s "After all, your beauty commands everything around you.{#ch18_s_267}"
    # サイト：たとえきみの美しさに嫉妬しているものでさえも……って。  [voice 8927]
    voice "ch18_s_268"
    s "Even the things that envy your beauty… or something.{#ch18_s_268}"
    # [SPRITE lay5 image=+403] / [SPRITE lay1 image=+304]
    # ルイズ：ぶ、ぶはははははははははっ！なよそれなよそれなよそれ～っ！！あははははははっ、ひーっ、ひーっ……。  [voice 4809]
    $ show_sprites(("l 1 happy", "s 2 happy"))
    voice "ch18_l_209"
    l "B-Bwahahahahahaha! What's that, what's that, what's thaaaat!? Ahahahahaha—hee, hee…{#ch18_l_209}"
    # [SPRITE lay5 image=+438]
    # サイト：ほら見ろ、やっぱり笑われた。実際死ぬほど恥ずかしいんだぞ、こーゆー台詞考えるの。  [voice 8928]
    $ show_sprites(("l 1 happy", "s 4 angry"))
    voice "ch18_s_269"
    s "See? I knew I'd get laughed at. Coming up with lines like that is mortifying, you know.{#ch18_s_269}"
    # ルイズ：あんた、やっぱりセンスがないわ。これからは恥ずかしいこと言うの禁止だからね。  [voice 4810]
    voice "ch18_l_210"
    l "You really have no taste. From now on, embarrassing lines are forbidden.{#ch18_l_210}"
    # [SPRITE lay5 image=+401]
    # サイト：言わねえって、こんなアホなこと。  [voice 8929]
    $ show_sprites(("l 1 happy", "s 2"))
    voice "ch18_s_270"
    s "As if I'd say something that stupid.{#ch18_s_270}"
    # [SPRITE lay1 image=+310]
    # ルイズ：でも、ありがと。  [voice 4811]
    $ show_sprites(("l 1 shy", "s 2"))
    voice "ch18_l_211"
    l "But… thank you.{#ch18_l_211}"
    # [SPRITE lay5 image=+407]
    # サイト：へ？  [voice 8930]
    $ show_sprites(("l 1 shy", "s 2 sad"))
    voice "ch18_s_271"
    s "Huh?{#ch18_s_271}"
    # ルイズ：あなたの適当な恥ずかしい言葉のおかげで、なんだか肩から力が抜けちゃった。今なら少しはぐっすり眠れそう、かな？  [voice 4812]
    voice "ch18_l_212"
    l "Thanks to your silly, embarrassing words, the tension's gone out of my shoulders. Maybe I can get some real sleep now.{#ch18_l_212}"
    # サイト：（ルイズが俺の顔に手を添えた）
    th "Louise laid a hand against my face.{#ch18_s_278}"
    # サイト：なんだよ、俺の顔に手なんか……。なんかついてたか？  [voice 8931]
    voice "ch18_s_272"
    s "What's that? Why are you touching my face…? Did I get something on it?{#ch18_s_272}"
    # [SPRITE lay1 image=+308]
    # ルイズ：冷たいね、サイトの顔。  [voice 4813]
    $ show_sprites(("l 1 sad", "s 2 sad"))
    voice "ch18_l_213"
    l "Your face is cold, Saito.{#ch18_l_213}"
    # サイト：……え？そりゃあ夜だし。  [voice 8932]
    voice "ch18_s_273"
    s "…Huh? Well, it is night.{#ch18_s_273}"
    # [SPRITE lay1 image=+310]
    # ルイズ：今だけなんだからね。  [voice 4814]
    $ show_sprites(("l 1 shy", "s 2 sad"))
    voice "ch18_l_214"
    l "Only for now, though.{#ch18_l_214}"
    # サイト：（ルイズは、そのまま俺の頬をゆっくり撫でていく）
    th "Louise went on slowly stroking my cheek just like that.{#ch18_s_279}"
    # ルイズ：どう、これで少しはあったまったでしょ？  [voice 4815]
    voice "ch18_l_215"
    l "There. Warmer now, isn't it?{#ch18_l_215}"
    # [SPRITE lay5 image=+409]
    # サイト：ん？……あ、うん。  [voice 8933]
    $ show_sprites(("l 1 shy", "s 2 shy"))
    voice "ch18_s_274"
    s "Mm? …Ah, yeah.{#ch18_s_274}"
    # [SPRITE lay1 image=+343]
    # ルイズ：いこ、サイト。ミスタ・コルベールの部屋まで送らせてあげる。光栄に思いなさいよね。  [voice 4816]
    $ show_sprites(("l 3 shy", "s 2 shy"))
    voice "ch18_l_216"
    l "Come on, Saito. I'll have you escorted to Mr. Colbert's room. You should be honored.{#ch18_l_216}"
    # [SPRITE lay5 image=+401]
    # サイト：お、おぅ……。  [voice 8934]
    voice "ch18_s_275"
    s "O-Okay…{#ch18_s_275}"
    # ルイズ：サイト。  [voice 4817]
    voice "ch18_l_217"
    l "Saito.{#ch18_l_217}"
    # サイト：なんだ？  [voice 8935]
    voice "ch18_s_276"
    s "What?{#ch18_s_276}"
    # [SPRITE lay1 image=+335]
    # ルイズ：勝つわよ、明日は絶対。  [voice 4818]
    $ show_sprites(("l 3", "s 2 shy"))
    voice "ch18_l_218"
    l "We'll win tomorrow. Absolutely.{#ch18_l_218}"
    # [SPRITE lay5 image=+401]
    # サイト：ああ……。  [voice 8936]
    $ show_sprites(("l 3", "s 2"))
    voice "ch18_s_277"
    s "Yeah…{#ch18_s_277}"

    # [SE se1 stop=1]
    stop sound
    # [BGM bgm stop=1000]
    stop music fadeout 1.0
    # [SPRITE lay1 hide] / [SPRITE lay5 hide] / [BG hide]
    # [COFFEE] → $ pause(1.0)
    pause 1.0
    # → next scene 739: возврат из date() → jump ch19 в сцене 738
    return

