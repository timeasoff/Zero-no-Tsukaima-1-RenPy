# Глава 26, часть 4 (сцены 965–966): атака Акины, прошлое Табасы.
# Источник: ps2_source/chapters/chapter_27_タバサの秘密.txt (SCENE 965-966).

label ch26_4:
    $ show_sprites(None)

label ch26_4_scene_965:

    # [SPRITE   lay5     image=+407, level=160, dir=1B]
    # [LAYER    lay0     image=+588, level=160, dir=1A]
    # [BGM      bgm      play=+18]

    # [BG       stage    image=+40, level=200]
    $ fade_fx("town_night", new_music="t17")
    # タバサ：これが本当の任務の目的……。  [voice 15715]
    $ show_sprites(("t 1", "s 2 sad"))
    voice "ch26_t_047"
    t "So that was the real purpose of the mission…{#ch26_t_047}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：えっ？
    $ show_sprites(("t 1", "s 4 sad"))
    voice "ch26_s_139"
    s "Eh? The mission…{#ch26_s_139}"

    # [SPRITE   lay5     image=+438, level=160, dir=2B]
    # サイト：それは、ガリア王国がハルナが爆弾使いだと
    $ show_sprites(("t 1", "s 4 angry"))
    voice "ch26_s_140"
    s "Are you saying Gallia knew Haruna was the bomber?{#ch26_s_140}"

    # サイト：タバサ、教えてくれ。
    voice "ch26_s_141"
    s "Tabitha, tell me. Just how much does Gallia know?{#ch26_s_141}"

    # タバサ：……。
    t "…{#ch26_t_048}"

    # [SPRITE   lay5     image=+440, level=160, dir=2B]
    # サイト：ちょっと待てよ？
    $ show_sprites(("t 1", "s 4 sad"))
    voice "ch26_s_142"
    s "Wait a moment. You really intend to capture Haruna and take her to Gallia?{#ch26_s_142}"

    # サイト：今の人格はアキナだろうけど、
    voice "ch26_s_143"
    s "Akina may be in control now, but it's still Haruna's body!{#ch26_s_143}"

    # タバサ：……。
    t "…{#ch26_t_049}"

    # サイト：おい、タバサッ！？  [voice 12653]
    voice "ch26_s_144"
    s "Hey, Tabitha!?{#ch26_s_144}"

    # [LAYER    lay0     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # アキナ：おいおい、仲間割れかい？
    $ show_sprites(("ak 1 happy",))
    voice "ch26_ak_017"
    ak "Oh, fighting among yourselves? You're as soft as ever…{#ch26_ak_017}"

    # アキナ：コイツを食らいなっ！！  [voice 145]
    voice "ch26_ak_018"
    ak "Take this!!{#ch26_ak_018}"

    # [SPRITE   lay21    hide]
    # [LAYER    lay0     image=+593, level=140, dir=1A]
    # タバサ：サイト……！！  [voice 15716]
    $ show_sprites(("t 1 angry",))
    voice "ch26_t_050"
    t "Saito…!!{#ch26_t_050}"

    # [LAYER    lay0     hide]
    play sound sfx_0063
    # [BG       stage    vibrate=21]
    # [EVENT_CG event    vibrate=21]
    # [SPRITE   lay21    vibrate=21]
    # [SPRITE   lay5     vibrate=21]
    # [LAYER    lay0     vibrate=21]
    # [VIBRATE vibrate(3)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    hide, reset]
    # [SPRITE   lay21    hide, reset]
    # [SPRITE   lay5     hide, reset]
    # [LAYER    lay0     hide, reset]
    # [LAYER    white    image=+2, level=0]
    $ flash_fx(sprites=("s 2 angry",), flash_timing=(1.0, 0.5, 1.0))
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # [LAYER    lay0     hide]
    # [TRANS trans("crossfade", 0)]
    # [LAYER    white    hide]
    # サイト：なっ、タバサッ！  [voice 12654]

    voice "ch26_s_145"
    s "Wha—Tabitha!{#ch26_s_145}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # アキナ：ははははははははっ。
    $ show_sprites(("ak 1 happy",))
    voice "ch26_ak_019"
    ak "Hahahaha! How priceless! Tabitha of all people, shielding Saito!{#ch26_ak_019}"

    # [SPRITE   lay21    x=-96, y=0]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # サイト：うるさいうるさい！
    $ show_sprites(("ak 1 happy", "s 2 angry"))
    voice "ch26_s_146"
    s "Shut up, shut up! Be quiet!{#ch26_s_146}"

    # [SPRITE   lay21    image=+1023, level=160, dir=1A]
    # アキナ：おお怖。  [voice 147]
    $ show_sprites(("ak 1 sad", "s 2 angry"))
    voice "ch26_ak_020"
    ak "Ooh, scary.{#ch26_ak_020}"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay5     image=+408, level=140, dir=1B]
    # サイト：なんだって、俺のことをかばって……。  [voice 12656]
    $ show_sprites(("s 2 sad",))
    voice "ch26_s_147"
    s "Why did you shield me…{#ch26_s_147}"

    # タバサ：……無事？  [voice 15717]
    voice "ch26_t_051"
    t "…Are you all right?{#ch26_t_051}"

    # [SPRITE   lay5     image=+402, level=140, dir=1B]
    # サイト：ああ、俺は無事だよ。
    $ show_sprites(("s 2",))
    voice "ch26_s_148"
    s "Ah, I'm fine. I'm all right.{#ch26_s_148}"

    # タバサ：良かった……。  [voice 15718]
    voice "ch26_t_052"
    t "Thank goodness…{#ch26_t_052}"

    # [SPRITE   lay5     image=+406, level=140, dir=1B]
    # サイト：おい、タバサッ？
    $ show_sprites(("s 2 angry",))
    voice "ch26_s_149"
    s "Hey, Tabitha? Wake up, wake up!{#ch26_s_149}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay5     image=+405, level=160, dir=1B]
    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # アキナ：アハハッ、思ったとおりだよ。
    $ show_sprites(("ak 1 happy", "s 2 angry"))
    voice "ch26_ak_021"
    ak "Ah ha ha, just as I thought. I knew you'd gallantly shield Saito that way.{#ch26_ak_021}"

    # サイト：それを分かったうえで、俺に爆弾を投げたのか？  [voice 12659]
    voice "ch26_s_150"
    s "And knowing that, you still threw the bomb at me?{#ch26_s_150}"

    # [SPRITE   lay21    image=+1017, level=160, dir=1A]
    # アキナ：ああそうだよ、そのとおりさ。
    $ show_sprites(("ak 1", "s 2 angry"))
    voice "ch26_ak_022"
    ak "That's right. And sure enough, she put herself right in harm's way for you. What a brave little thing!{#ch26_ak_022}"

    # アキナ：それじゃ、あたしはバイバイさせて
    voice "ch26_ak_023"
    ak "Then, I suppose it's time for me to say goodbye.{#ch26_ak_023}"

    # サイト：おいっ、逃げるなっ！  [voice 12660]
    voice "ch26_s_151"
    s "Hey—don't you run away!{#ch26_s_151}"

    # アキナ：だったら、追いかけて来ればいいじゃない？
    voice "ch26_ak_024"
    ak "Then why don't you come after me? You'll just have to leave behind the girl who went up in flames to save you!{#ch26_ak_024}"

    # サイト：クッ、ちくしょうっ！  [voice 12661]
    voice "ch26_s_152"
    s "Ugh, damn it!{#ch26_s_152}"

    # [SPRITE   lay21    image=+1019, level=160, dir=1A]
    # アキナ：言ったろ？
    $ show_sprites(("ak 1 happy", "s 2 angry"))
    voice "ch26_ak_025"
    ak "Didn't I tell you? Your kindness only gets people hurt. Hahaha! Bye now!{#ch26_ak_025}"

    # [SPRITE   lay21    hide]
    # [SPRITE   lay5     x=64, y=0]
    # サイト：春奈の体を使ってるクセに……。
    $ show_sprites(("s 2 angry",))
    voice "ch26_s_153"
    s "How could she do something so awful… using Haruna's body, of all things!{#ch26_s_153}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # → next scene 966
    jump ch26_4_scene_966

label ch26_4_scene_966:

    # [BG       stage    image=+90, level=200]
    $ fade_fx("sky_night", type="cg")
    pause(2.0)
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+20]
    $ play_bgm("t19", fadein=1.0)
    # サイト：（あれから俺達は、駆けつけてきたルイズと
    th "Then Louise and Kirche rushed over and got us to safety.{#ch26_s_154}"

    # サイト：（タバサの火傷を治療するには
    th "It took a lot of medicine and magic to treat Tabitha's burns…{#ch26_s_155}"

    # サイト：（しかし、幸いというべきか、
    th "But fortunately—if one can call it that—Montmorency and Guiche, having heard the commotion, came to our lodgings.{#ch26_s_156}"

    # サイト：（事情を聞きたがる２人をなんとか
    th "They both wanted to know what had happened, but I managed to put them off and got Montmorency to treat Tabitha right away.{#ch26_s_157}"

    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay3     image=+852, level=160, dir=1A]
    # モンモランシー：ふう……。
    $ show_sprites(("m 1",))
    voice "ch26_m_003"
    m "Phew… She should be all right now.{#ch26_m_003}"

    # [SPRITE   lay3     x=-96, y=0]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：本当か？
    $ show_sprites(("m 1", "s 1 sad"))
    voice "ch26_s_158"
    s "Really? Is she really all right?{#ch26_s_158}"

    # モンモランシー：火傷を全部治したもの。
    voice "ch26_m_004"
    m "I healed all the burns. She's truly fine.{#ch26_m_004}"

    # モンモランシー：あとは体力の回復が必要なの。
    voice "ch26_m_005"
    m "Now she needs to regain her strength. She should stay in bed for a few days.{#ch26_m_005}"

    # モンモランシー：それと、熱には注意してね。
    voice "ch26_m_006"
    m "And watch for fever. There's still a chance the burns could become inflamed.{#ch26_m_006}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：分かった。
    $ show_sprites(("m 1", "s 1"))
    voice "ch26_s_159"
    s "Got it. I'll take good care of her.{#ch26_s_159}"

    # モンモランシー：それじゃ、わたしも休ませてもらうわね。  [voice 4118]
    voice "ch26_m_007"
    m "Then, I'll go rest, too.{#ch26_m_007}"

    # [SPRITE   lay5     image=+425, level=160, dir=2A]
    # サイト：ありがとな、モンモン。  [voice 12665]
    $ show_sprites(("m 1", "s 3 happy"))
    voice "ch26_s_160"
    s "Thanks, Montmon.{#ch26_s_160}"

    # [SPRITE   lay3     image=+854, level=160, dir=1A]
    # モンモランシー：良かったわよ。
    $ show_sprites(("m 1 happy", "s 3 happy"))
    voice "ch26_m_008"
    m "It's a good thing we were still in the capital.{#ch26_m_008}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：そうだな。  [voice 12666]
    $ show_sprites(("m 1 happy", "s 1"))
    voice "ch26_s_161"
    s "You're right."

    # [SPRITE   lay3     image=+852, level=160, dir=1A]
    # モンモランシー：この戦争みたいな騒ぎでしょ？
    $ show_sprites(("m 1", "s 1"))
    voice "ch26_m_009"
    m "It's practically a war out there. We were stuck in the capital and didn't know what to do.{#ch26_m_009}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：まぁ、幸運ってやつか……。  [voice 12667]
    voice "ch26_s_162"
    s "Well, that's what you call luck, I suppose…{#ch26_s_162}"

    # モンモランシー：まぁ、そういうものね。
    voice "ch26_m_010"
    m "Yes, it is. Now, let me rest. I'm quite tired myself.{#ch26_m_010}"

    # [SPRITE   lay3     hide]
    # [SPRITE   lay5     x=64, y=0]
    play sound sfx_0056
    $ ps2_wait_se0()
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：……。  [voice 12668]
    $ show_sprites(("s 1 sad",))
    voice "ch26_s_163"
    s "…{#ch26_s_163}"

    # サイト：（タバサが怪我したのって、
    th "Tabitha getting hurt—it's my fault, after all…{#ch26_s_164}"

    # サイト：（俺がタバサのあとについて行かなけりゃ、
    th "If I hadn't followed her, maybe Tabitha would've beaten Haruna—no, Akina—on her own…{#ch26_s_165}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：はぁ……。
    $ show_sprites(("s 3 sad",))
    voice "ch26_s_166"
    s "Haa… What am I…{#ch26_s_166}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：なにヘコんでるのよ？  [voice 6887]
    $ show_sprites(("l 1", "s 3 sad"))
    voice "ch26_l_065"
    l "What are you moping about?{#ch26_l_065}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：な、なんでもねーよ。  [voice 12670]
    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch26_s_167"
    s "N-Nothing!{#ch26_s_167}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：ふーん、そう。  [voice 6888]
    $ show_sprites(("l 1 sad", "s 1 sad"))
    voice "ch26_l_066"
    l "Hmm. Is that so.{#ch26_l_066}"

    # サイト：……。  [voice 12671]
    voice "ch26_s_168"
    s "…{#ch26_s_168}"

    # ルイズ：……。  [voice 6889]
    voice "ch26_l_067"
    l "…{#ch26_l_067}"

    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：で、タバサの看病なんだけど、
    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch26_l_068"
    l "Anyway, I'll help you look after Tabitha.{#ch26_l_068}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：えっ、なんで？  [voice 12672]
    $ show_sprites(("l 1", "s 3 sad"))
    voice "ch26_s_169"
    s "Eh? Why?{#ch26_s_169}"

    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # ルイズ：なんでって……。
    $ show_sprites(("l 1 shy", "s 3 sad"))
    voice "ch26_l_069"
    l "Why? It's obvious. A familiar's mess is the mistress's responsibility.{#ch26_l_069}"

    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：そっか。
    $ show_sprites(("l 1 shy", "s 3"))
    voice "ch26_s_170"
    s "I see. Thanks.{#ch26_s_170}"

    # ルイズ：なによ……。
    voice "ch26_l_070"
    l "What…? You're supposed to talk back like you always do. You're throwing me off…{#ch26_l_070}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：タバサがこうなったのって、俺のせいだし……。  [voice 12674]
    $ show_sprites(("l 1 shy", "s 3 sad"))
    voice "ch26_s_171"
    s "Tabitha ended up like this because of me…{#ch26_s_171}"

    # [SPRITE   lay1     image=+306, level=160, dir=1A]
    # ルイズ：あんたが落ち込んだって、
    $ show_sprites(("l 1 angry", "s 3 sad"))
    voice "ch26_l_071"
    l "Moping around won't make Tabitha get better any faster, will it…?{#ch26_l_071}"

    # サイト：ま、そうだけどさ……。  [voice 12675]
    voice "ch26_s_172"
    s "Well, yes, but…{#ch26_s_172}"

    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：もう……。
    $ show_sprites(("l 1 sad", "s 3 sad"))
    voice "ch26_l_072"
    l "Honestly… I'll go change the water.{#ch26_l_072}"

    # サイト：うん……。
    voice "ch26_s_173"
    s "Mm… Please.{#ch26_s_173}"

    # [BGM      bgm      stop=1000]

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+240, level=80]
    $ dissolve_fx("t_sick", type="cg", new_music="t14", restart_music=True, hide=True)
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+15]

    # サイト：（タバサの手って、ちっちゃいな……）

    th "Tabitha's hands are so small…{#ch26_s_174}"

    # サイト：（こうして手を握って寝顔を見てると、
    th "Just holding her hand and watching her sleep makes me feel a little better, too… And I'm supposed to be looking after her…{#ch26_s_175}"

    # サイト：（そういえば……）
    th "Come to think of it…{#ch26_s_176}"

    # サイト：（俺がギーシュと決闘した後、
    th "They told me Louise looked after me after my duel with Guiche…{#ch26_s_177}"

    # サイト：（あのときのルイズも、こんな感じの
    th "Was Louise feeling the same way back then…?{#ch26_s_178}"

    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：はい、水を換えてきたわよ。  [voice 6895]
    $ show_sprites(("l 1",))
    voice "ch26_l_073"
    l "Here, I've changed the water.{#ch26_l_073}"

    # [SPRITE   lay1     x=-96, y=0]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：……。  [voice 12677]
    $ show_sprites(("l 1", "s 1 sad"))
    voice "ch26_s_179"
    s "…{#ch26_s_179}"

    # [SPRITE   lay1     image=+310, level=160, dir=1A]
    # ルイズ：なっ、なによ？
    $ show_sprites(("l 1 shy", "s 1 sad"))
    voice "ch26_l_074"
    l "Wh-What? Why are you staring at me like that?{#ch26_l_074}"

    # サイト：いや、なんでもない。  [voice 12678]
    voice "ch26_s_180"
    s "No, it's nothing.{#ch26_s_180}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    image=+241, level=80]
    $ dissolve_fx("t_sick_2", type="cg", hide=True)
    # [TRANS trans("crossfade", 1000)]
    # タバサ：んっ……。  [voice 15719]

    voice "ch26_t_053"
    t "Mm…{#ch26_t_053}"

    # サイト：あっ、タバサ？  [voice 12679]
    voice "ch26_s_181"
    s "Ah, Tabitha?{#ch26_s_181}"

    # タバサ：……ん、んんっ。  [voice 15720]
    voice "ch26_t_054"
    t "…Mm, mmph.{#ch26_t_054}"

    # ルイズ：寝言みたいね。
    voice "ch26_l_075"
    l "Sounds like she's talking in her sleep. She seems a little restless, but is she all right?{#ch26_l_075}"

    # サイト：どうだろ？  [voice 12680]
    voice "ch26_s_182"
    s "Who knows?{#ch26_s_182}"

    # タバサ：……さま。  [voice 15721]
    voice "ch26_t_055"
    t "…ther…{#ch26_t_055}"

    # サイト：え？
    voice "ch26_s_183"
    s "Eh? What did she say?{#ch26_s_183}"

    # タバサ：……母さま。  [voice 15722]
    voice "ch26_t_056"
    t "…Mother.{#ch26_t_056}"

    # サイト：母さま、って聞こえたような……？  [voice 12682]
    voice "ch26_s_184"
    s "I thought I heard 'mother'…?{#ch26_s_184}"

    # タバサ：母さま、それを飲んじゃだめ。
    voice "ch26_t_057"
    t "Mother, don't drink that. Mother.{#ch26_t_057}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     hide]
    # [LAYER    lay0     hide]
    # [BG       stage    hide]
    # [EVENT_CG event    hide]
    play sound sfx_0082
    $ ps2_wait_se0()
    # [BG       stage    image=+43, level=200]
    $ fade_fx("room_bed_night")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    play sound sfx_0056
    $ ps2_wait_se0()
    # キュルケ：入るわよ？
    $ show_sprites(("k 1",))
    voice "ch26_k_032"
    k "I'm coming in. How's Tabitha?{#ch26_k_032}"

    # [SPRITE   lay6     x=-96, y=0]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：モンモランシーの治癒の魔法のおかげで、
    $ show_sprites(("k 1", "s 1"))
    voice "ch26_s_185"
    s "Thanks to Montmorency's healing magic, I think her condition is stable.{#ch26_s_185}"

    # キュルケ：そう、良かった……。  [voice 3529]
    voice "ch26_k_033"
    k "Oh, good…{#ch26_k_033}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：なあ、キュルケ。
    $ show_sprites(("k 1", "s 3 sad"))
    voice "ch26_s_186"
    s "Say, Kirche. There's something I want to ask. Can I?{#ch26_s_186}"

    # キュルケ：タバサのことかしら？
    voice "ch26_k_034"
    k "About Tabitha? Sure.{#ch26_k_034}"

    # サイト：どうしてタバサは、ガリア王国の任務を
    voice "ch26_s_187"
    s "Why does Tabitha keep taking missions from Gallia?{#ch26_s_187}"

    # サイト：ガリア王国は春奈のことを知っていたぐらい、
    voice "ch26_s_188"
    s "Gallia knew about Haruna. Something's fishy about all this. What kind of burden is Tabitha carrying?{#ch26_s_188}"

    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：それはね……。
    $ show_sprites(("k 1 sad", "s 3 sad"))
    voice "ch26_k_035"
    k "That… I'll have to tell you about Tabitha's family.{#ch26_k_035}"

    # キュルケ：いい？
    voice "ch26_k_036"
    k "Got it? Just between us.{#ch26_k_036}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：あ……、うん。  [voice 12687]
    $ show_sprites(("k 1 sad", "s 1 sad"))
    voice "ch26_s_189"
    s "Ah… Yeah.{#ch26_s_189}"

    # キュルケ：タバサの実家ってね。
    voice "ch26_k_037"
    k "Tabitha's family—they were actually of the royal line that rules Gallia.{#ch26_k_037}"

    # サイト：だった、ってことは……？
    voice "ch26_s_190"
    s "'Were'…? Wait, does that mean…?{#ch26_s_190}"

    # キュルケ：そう、タバサってお姫様なの。  [voice 3534]
    voice "ch26_k_038"
    k "Yes. Tabitha is a princess.{#ch26_k_038}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay1     image=+308, level=160, dir=1A]
    # ルイズ：そうなんだ……。  [voice 6898]
    $ show_sprites(("k 1 sad", "l 1 sad"))
    voice "ch26_l_076"
    l "So that's it…{#ch26_l_076}"

    # キュルケ：でも、権力闘争に巻き込まれたうえに、
    voice "ch26_k_039"
    k "But she got caught up in a power struggle, and her father was assassinated.{#ch26_k_039}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：ひでぇな……。
    $ show_sprites(("k 1 sad", "s 1 angry"))
    voice "ch26_s_191"
    s "That's awful… They'd go that far against family?{#ch26_s_191}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：あら、普通のことよ？
    $ show_sprites(("k 1", "s 1 angry"))
    voice "ch26_k_040"
    k "Oh, that's normal. It happens in every country.{#ch26_k_040}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：そうなのか？  [voice 12690]
    $ show_sprites(("k 1", "s 1 sad"))
    voice "ch26_s_192"
    s "Is that so?{#ch26_s_192}"

    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：でね、母親の方もタバサをかばって、
    $ show_sprites(("k 1 sad", "s 1 sad"))
    voice "ch26_k_041"
    k "And her mother drank poison to protect Tabitha.{#ch26_k_041}"

    # キュルケ：そのために精神を犯されちゃって……。
    voice "ch26_k_042"
    k "It affected her mind… She no longer seems to recognize Tabitha.{#ch26_k_042}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：母親を毒で？
    $ show_sprites(("k 1 sad", "s 1"))
    voice "ch26_s_193"
    s "Her mother—poisoned? Ah, now I remember…{#ch26_s_193}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay1     image=+302, level=160, dir=1A]
    # ルイズ：タバサが寝言で言っていた……。  [voice 6899]
    $ show_sprites(("l 1", "s 1"))
    voice "ch26_l_077"
    l "The words Tabitha said in her sleep…{#ch26_l_077}"

    # [SPRITE   lay1     hide]
    # [SPRITE   lay6     image=+680, level=160, dir=1A]
    # キュルケ：寝言がどうかしたの？  [voice 3539]
    $ show_sprites(("k 1 angry", "s 1"))
    voice "ch26_k_043"
    k "What about her sleep-talking?{#ch26_k_043}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：タバサが寝言で言ってたんだ。
    $ show_sprites(("k 1 angry", "s 1 sad"))
    voice "ch26_s_194"
    s "She said—'Mother, don't drink that.'{#ch26_s_194}"

    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：そう……。  [voice 3540]
    $ show_sprites(("k 1 sad", "s 1 sad"))
    voice "ch26_k_044"
    k "I see…{#ch26_k_044}"

    # キュルケ：でも、それだけでガリア王国の攻撃の
    voice "ch26_k_045"
    k "But Gallia didn't stop there.{#ch26_k_045}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：依頼という形で、タバサに過酷な任務を
    $ show_sprites(("k 1", "s 1 sad"))
    voice "ch26_k_046"
    k "They forced one grueling mission after another on Tabitha, calling them 'requests.' Every single one put her life at risk.{#ch26_k_046}"

    # サイト：タバサが……。  [voice 12693]
    voice "ch26_s_195"
    s "Tabitha…{#ch26_s_195}"

    # キュルケ：それでも、文句を言わずに与えられた任務を
    voice "ch26_k_047"
    k "Even so, she carries them out without complaint to protect her mother.{#ch26_k_047}"

    # キュルケ：仇から母親に手を出させないことこそが、
    voice "ch26_k_048"
    k "Keeping the enemy from laying a hand on her mother—that's Tabitha's reason to live.{#ch26_k_048}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：そうだったのか……。
    $ show_sprites(("k 1", "s 3 sad"))
    voice "ch26_s_196"
    s "I see… That's how it was…{#ch26_s_196}"

    # サイト：（これじゃあ、春奈をガリア王国へ
    th "How can I ask her not to take Haruna to Gallia now?{#ch26_s_197}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # → next scene 967
    jump ch26_4b

    # ==== КОНЕЦ ЧАСТИ 4 ====
    jump ch26_4b
    return

