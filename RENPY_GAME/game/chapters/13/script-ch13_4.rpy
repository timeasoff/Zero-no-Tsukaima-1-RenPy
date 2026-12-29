# Глава 13, часть 4 (сцены 1184–1188): волейбол, « demonic ball».
# Источник: ps2_source/chapters/chapter_14_炎の予感.txt (SCENE 1184-1188).

label ch13_4:
    $ show_sprites(None)

label ch13_4_scene_1184:

    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square", new_music="t7")
    # [TRANS trans("crossfade", 1000)]
    # [BGM      bgm      play=+8]

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：あ～～、いいお天気……。  [voice 2838]
    $ show_sprites(("k 1 happy",))
    voice "ch13_k_125"
    k "Ah, what lovely weather…{#ch13_k_125}"

    # [SPRITE   lay6     x=-96, y=0]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：はぁ、呑気なんだから。  [voice 9048]
    $ show_sprites(("k 1 happy", "s 3 sad"))
    voice "ch13_s_133"
    s "Honestly, you haven't got a care in the world.{#ch13_s_133}"

    # [SPRITE   lay6     image=+713, level=160, dir=2A]
    # キュルケ：な、なによ。  [voice 2839]
    $ show_sprites(("k 4 angry", "s 3 sad"))
    voice "ch13_k_126"
    k "W-What's that!?{#ch13_k_126}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：ルイズに負けたら何をされるか
    $ show_sprites(("k 4 angry", "s 1 sad"))
    voice "ch13_s_134"
    s "You don't know what Louise will do to us if we lose.{#ch13_s_134}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：大丈夫よ。
    $ show_sprites(("k 1", "s 1 sad"))
    voice "ch13_k_127"
    k "It'll be fine. I've got you, darling.{#ch13_k_127}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：いや、だから……。  [voice 9050]
    $ show_sprites(("k 1", "s 3 sad"))
    voice "ch13_s_135"
    s "No, what I'm saying is…{#ch13_s_135}"

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：ねえ、何か暇つぶしにダーリンの国の遊びを
    $ show_sprites(("k 1 happy", "s 3 sad"))
    voice "ch13_k_128"
    k "Hey, won't you teach me a game from your country to pass the time?{#ch13_k_128}"

    # サイト：えー。  [voice 9051]
    voice "ch13_s_136"
    s "Eh?{#ch13_s_136}"

    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：もう！
    $ show_sprites(("k 4 happy", "s 3 sad"))
    voice "ch13_k_129"
    k "Come on, now's the time for that. We need to relax a little.{#ch13_k_129}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：（……そんなこと急に言われても、
    $ show_sprites(("k 4 happy", "s 1 sad"))
    th "How am I supposed to think of something on the spot? She changes her mind like the wind!{#ch13_s_137}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：しょうがないなぁ。
    $ show_sprites(("k 4 happy", "s 3 sad"))
    voice "ch13_s_138"
    s "Oh, all right. Let me think of something.{#ch13_s_138}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：そうこなくっちゃ。  [voice 2843]
    $ show_sprites(("k 1", "s 3 sad"))
    voice "ch13_k_130"
    k "That's the spirit.{#ch13_k_130}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：やっぱり、女の子の遊びとかのほうが
    $ show_sprites(("k 1", "s 1"))
    voice "ch13_s_139"
    s "Maybe a girl's game would be better…?{#ch13_s_139}"

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：ん～～、何でもいいわよ？  [voice 2844]
    $ show_sprites(("k 1 happy", "s 1"))
    voice "ch13_k_131"
    k "Mm, anything's fine.{#ch13_k_131}"

    # [SPRITE   lay5     image=+423, level=160, dir=2A]
    # サイト：とりあえず定番といえば……。
    $ show_sprites(("k 1 happy", "s 3"))
    voice "ch13_s_140"
    s "Well, the classic would be… volleyball, I guess…?{#ch13_s_140}"

    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：バレーボール？  [voice 2845]
    $ show_sprites(("k 4", "s 3"))
    voice "ch13_k_132"
    k "Volleyball?{#ch13_k_132}"

    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：うん、俺の国の球技。  [voice 9055]
    $ show_sprites(("k 4", "s 1"))
    voice "ch13_s_141"
    s "Yeah, a ball game from my country.{#ch13_s_141}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：へー。  [voice 2846]
    $ show_sprites(("k 1", "s 1"))
    voice "ch13_k_133"
    k "Huh.{#ch13_k_133}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # null：………。 (no voice)
    th "……… …… …{#dupmerge_0023}"
    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：とはいったものの……。
    $ show_sprites(("s 1",))
    voice "ch13_s_142"
    s "Actually, there aren't enough of us for a game. How about we practice setting instead?{#ch13_s_142}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：トス？  [voice 2847]
    $ show_sprites(("k 1", "s 1"))
    voice "ch13_k_134"
    k "Setting?{#ch13_k_134}"

    # サイト：簡単に言うと、手で持ったりしないように、
    voice "ch13_s_143"
    s "Simply put, you pass the ball to the other person without holding it.{#ch13_s_143}"

    # [SPRITE   lay5     image=+392, level=160, dir=1A]
    # サイト：こんな風にっと。  [voice 9058]
    $ show_sprites(("k 1", "s 1 happy"))
    voice "ch13_s_144"
    s "Like this.{#ch13_s_144}"

    play sound sfx_0080
    # [SPRITE   lay6     image=+709, level=160, dir=2A]
    # キュルケ：へー。
    $ show_sprites(("k 4", "s 1 happy"))
    voice "ch13_k_135"
    k "Huh. I think I get it.{#ch13_k_135}"

    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    # サイト：いくぞ！
    $ show_sprites(("k 4", "s 1 angry"))
    voice "ch13_s_145"
    s "Ready? Here goes!{#ch13_s_145}"

    play sound sfx_0080
    # null：ぽ～～ん！
    th "Boing!"

    # [SPRITE   lay6     image=+678, level=160, dir=1A]
    # キュルケ：きゃっ！  [voice 2849]
    $ show_sprites(("k 1 happy", "s 1 angry"))
    voice "ch13_k_136"
    k "Eek!{#ch13_k_136}"

    play sound sfx_0080
    # null：ぽ～～ん！
    th "Boing!"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [SPRITE   lay7     image=+951, level=160, dir=1A]
    # ハルナ：あれ？
    $ show_sprites(("ha 1",))
    voice "ch13_ha_003"
    ha "Oh? Hiraga-kun, are you playing volleyball?{#ch13_ha_003}"

    # [SPRITE   lay7     x=-96, y=0]
    # [SPRITE   lay5     image=+390, level=160, dir=1A]
    # サイト：あ、春奈。
    $ show_sprites(("ha 1", "s 1"))
    voice "ch13_s_146"
    s "Ah, Haruna. Kirche asked me to teach her something to pass the time.{#ch13_s_146}"

    # [SPRITE   lay7     image=+957, level=160, dir=1A]
    # ハルナ：こんなところで遊んでて、知らないよ。  [voice 1700]
    $ show_sprites(("ha 1 sad", "s 1"))
    voice "ch13_ha_004"
    ha "You sure you should be playing around here? Don't say I didn't warn you.{#ch13_ha_004}"

    # [SPRITE   lay7     image=+951, level=160, dir=1A]
    # ハルナ：ルイズさん、勝ったら逆立ちのままパスタを
    $ show_sprites(("ha 1", "s 1"))
    voice "ch13_ha_005"
    ha "Louise-san was fuming, saying she'd make you eat pasta doing handstands if she wins.{#ch13_ha_005}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：げ、まじですか？  [voice 9061]
    $ show_sprites(("ha 1", "s 3 sad"))
    voice "ch13_s_147"
    s "Ugh, seriously?{#ch13_s_147}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：大丈夫、大丈夫。
    $ show_sprites(("k 4 happy", "s 3 sad"))
    voice "ch13_k_137"
    k "It's fine, it's fine. I've got it all figured out.{#ch13_k_137}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：本当かよ。  [voice 9062]
    $ show_sprites(("k 4 happy", "s 1 sad"))
    voice "ch13_s_148"
    s "Really?{#ch13_s_148}"

    # [SPRITE   lay6     image=+676, level=160, dir=1A]
    # キュルケ：それより、ハルナ。
    $ show_sprites(("k 1", "s 1 sad"))
    voice "ch13_k_138"
    k "Say, Haruna, want to practice setting with me?{#ch13_k_138}"

    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：ダーリンだと、どうも下手みたい。  [voice 2852]
    $ show_sprites(("k 1 sad", "s 1 sad"))
    voice "ch13_k_139"
    k "With darling, I just can't seem to do it.{#ch13_k_139}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：そりゃ、悪かったですね。  [voice 9063]
    $ show_sprites(("k 1 sad", "s 3 sad"))
    voice "ch13_s_149"
    s "Well, excuse me.{#ch13_s_149}"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay7     image=+986, level=160, dir=2A]
    # ハルナ：うん、いいよ。
    $ show_sprites(("k 1 sad", "ha 4 happy"))
    voice "ch13_ha_006"
    ha "Sure! I was just thinking I could use a little exercise.{#ch13_ha_006}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # null：………。 (no voice)
    th "……… …… …{#dupmerge_0023}"
    # [EVENT_CG event    image=+250, level=80]
    $ dissolve_fx("k_magic", type="cg")
    # [TRANS trans("crossfade", 1000)]
    play sound sfx_0080
    # サイト：（さすがキュルケ。
    th "Trust Kirche to pick it up so fast… Wait a minute!{#ch13_s_150}"

    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    pause(1.0)
    play sound sfx_0080
    # [BGM      bgm      play=+30]
    $ play_bgm("t29", fadein=1.0)
    # サイト：（な、なんですか、あの……、
    th "W-What are those two things bouncing around on Kirche's chest…?{#ch13_s_151}"

    # キュルケ：あはは。
    voice "ch13_k_140"
    k "Ahahaha. Quite interesting, isn't it?{#ch13_k_140}"

    play sound sfx_0080
    # null：ぽ～～ん！
    th "Boing!"

    # ハルナ：そーれ！  [voice 1703]
    voice "ch13_ha_007"
    ha "There!{#ch13_ha_007}"

    play sound sfx_0080
    # サイト：（……ゆ、揺れる……魔球？
    th "…Th-That bounce… What a spellbinding pair of…{#ch13_s_152}"

    play sound sfx_0080
    # サイト：（しまった、この世界は危険だらけで
    th "This world is full of danger!{#ch13_s_153}"

    menu:
        "Look away from Kirche{#ch13_4_c_1184_1}":
            jump ch13_4_scene_1185
        "Keep watching Kirche{#ch13_4_c_1184_2}":
            jump ch13_4_scene_1186
        "…Is someone out to kill me?{#ch13_4_c_1184_3}":
            jump ch13_4_scene_1187

label ch13_4_scene_1185:

    # [BGM      bgm      play=+30]

    # [EVENT_CG event    image=+250, level=80]
    $ dissolve_fx("k_magic", type="cg", new_music="t29")
    # [SPRITE   lay5     hide]
    # [SPRITE   lay7     hide]
    # [SPRITE   lay6     hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+88, level=200]
    pause(2.0)
    $ fade_fx("sky", type="cg")
    # [TRANS trans("crossfade", 1000)]
    # サイト：み、見ちゃダメだ！  [voice 9064]

    voice "ch13_s_154"
    s "D-Don't look!{#ch13_s_154}"

    # キュルケ：ダーリン、危ないっ！  [voice 2854]
    voice "ch13_k_141"
    k "Darling, look out!"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [BG       stage    hide]
    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    play sound sfx_0062
    # [BG       stage    vibrate=14]
    # [EVENT_CG event    vibrate=14]
    # [SPRITE   lay5     vibrate=14]
    # [SPRITE   lay7     vibrate=14]
    # [SPRITE   lay6     vibrate=14]
    # [VIBRATE vibrate(2)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    hide, reset]
    # [SPRITE   lay5     reset]
    # [SPRITE   lay7     hide, reset]
    # [SPRITE   lay6     hide, reset]
    # サイト：ぐはっ！  [voice 9065]
    $ show_sprites(("s 3 sad",))
    voice "ch13_s_155"
    s "Guh!"

    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     x=144, y=416]
    # [SPRITE   lay7     image=+988, level=160, dir=2A]
    # ハルナ：もう、平賀くん。
    $ show_sprites(("ha 4 angry",))
    voice "ch13_ha_008"
    ha "Honestly, Hiraga-kun, what are you staring at? You're bright red!{#ch13_ha_008}"

    # [SPRITE   lay7     x=-96, y=0]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：あ、あてないでください。
    $ show_sprites(("ha 4 angry", "s 1 sad"))
    voice "ch13_s_156"
    s "P-Please don't hit me with the ball, Haruna…{#ch13_s_156}"

    # ハルナ：もう、平賀くんなんて、知らない。  [voice 1705]
    voice "ch13_ha_009"
    ha "That's it, Hiraga-kun. I'm not talking to you.{#ch13_ha_009}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：はうう。
    $ show_sprites(("ha 4 angry", "s 3 sad"))
    voice "ch13_s_157"
    s "Eeeh. S-Sorry…"

    # → next scene 1188
    jump ch13_4_scene_1188

label ch13_4_scene_1186:

    # [BGM      bgm      play=+30]

    # [EVENT_CG event    image=+250, level=80]
    $ dissolve_fx("k_magic", type="cg", new_music="t29")
    # サイト：（うわ、目を離すことができない。
    th "Wow, I can't look away. Is this what charm is…?{#ch13_s_158}"

    # キュルケ：ダーリン、危ないっ！  [voice 2855]
    voice "ch13_k_142"
    k "Darling, look out!"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    play sound sfx_0062
    # [BG       stage    vibrate=14]
    # [EVENT_CG event    vibrate=14]
    # [SPRITE   lay7     vibrate=14]
    # [SPRITE   lay5     vibrate=14]
    # [SPRITE   lay6     vibrate=14]
    # [VIBRATE vibrate(2)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    hide, reset]
    # [SPRITE   lay7     hide, reset]
    # [SPRITE   lay5     reset]
    # [SPRITE   lay6     hide, reset]
    # サイト：ぐはっ！  [voice 9068]
    $ show_sprites(("s 3 sad",))
    voice "ch13_s_159"
    s "Guh!{#dupmerge_0002}"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay6     image=+682, level=160, dir=1A]
    # キュルケ：な、何してるのよ。
    $ show_sprites(("k 1 sad", "s 3 sad"))
    voice "ch13_k_143"
    k "What are you doing, getting between Haruna and me?{#ch13_k_143}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：え、ええと、そにょ……。  [voice 9069]
    voice "ch13_s_160"
    s "W-Well, er…{#ch13_s_160}"

    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：……うふふ。
    $ show_sprites(("k 4 happy", "s 3 sad"))
    voice "ch13_k_144"
    k "…Hehe. Where were you looking?{#ch13_k_144}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：い、いえないばしょです……。  [voice 9070]
    $ show_sprites(("k 4 happy", "s 1 sad"))
    voice "ch13_s_161"
    s "I-I'd rather not say…{#ch13_s_161}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay7     image=+988, level=160, dir=2A]
    # ハルナ：平賀くんのエッチ！  [voice 1706]
    $ show_sprites(("ha 4 angry", "s 1 sad"))
    voice "ch13_ha_010"
    ha "Hiraga-kun, you pervert!{#ch13_ha_010}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：はうう。
    $ show_sprites(("ha 4 angry", "s 3 sad"))
    voice "ch13_s_162"
    s "Eeeh. S-Sorry…"

    # → next scene 1188
    jump ch13_4_scene_1188

label ch13_4_scene_1187:

    # [BGM      bgm      play=+30]

    # [EVENT_CG event    image=+250, level=80]
    $ dissolve_fx("k_magic", type="cg", new_music="t29")
    # サイト：……ん？
    voice "ch13_s_163"
    s "…Huh? Why do I suddenly feel threatened!?{#ch13_s_163}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay5     hide]
    # [SPRITE   lay6     hide]
    # [EVENT_CG event    hide]
    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square")
    # [TRANS trans("crossfade", 1000)]
    # [SPRITE   lay7     image=+989, level=140, dir=2A]
    # ハルナ：……。  [voice 1707]
    $ show_sprites(("ha 4 angry",))
    voice "ch13_ha_011"
    ha "…{#ch13_ha_011}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay5     image=+394, level=160, dir=1A]
    play sound sfx_0062
    # [BG       stage    vibrate=14]
    # [EVENT_CG event    vibrate=14]
    # [SPRITE   lay7     vibrate=14]
    # [SPRITE   lay5     vibrate=14]
    # [SPRITE   lay6     vibrate=14]
    # [VIBRATE vibrate(2)]
    $ shake_fx(duration=0.8)
    # [BG       stage    reset]
    # [EVENT_CG event    hide, reset]
    # [SPRITE   lay7     hide, reset]
    # [SPRITE   lay5     reset]
    # [SPRITE   lay6     hide, reset]
    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：ぐはっ！  [voice 9073]
    $ show_sprites(("s 1 sad",))
    voice "ch13_s_164"
    s "Guh!"

    # [SPRITE   lay5     x=224, y=0]
    # [SPRITE   lay7     image=+988, level=160, dir=2A]
    # ハルナ：もう、知らない。  [voice 1708]
    $ show_sprites(("ha 4 angry", "s 1 sad"))
    voice "ch13_ha_012"
    ha "I'm done with you.{#ch13_ha_012}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：痛たた、いやその……。  [voice 9074]
    $ show_sprites(("ha 4 angry", "s 3 sad"))
    voice "ch13_s_165"
    s "Ouch, I mean…{#ch13_s_165}"

    # → next scene 1188
    jump ch13_4_scene_1188

label ch13_4_scene_1188:

    # [SPRITE   lay7     image=+988, level=160, dir=2A]
    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # [BGM      bgm      play=+30]

    # [BG       stage    image=+58, level=200]
    $ fade_fx("town_square", new_music="t29")
    # [SPRITE   lay7     image=+955, level=160, dir=1A]
    # ハルナ：キュルケさん、別な場所で遊びません？
    $ show_sprites(("ha 1 angry", "s 3 sad"))
    voice "ch13_ha_013"
    ha "Kirche-san, can we play somewhere else? Hiraga-kun keeps staring where he shouldn't.{#ch13_ha_013}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：あわわ……。  [voice 9075]
    $ show_sprites(("ha 1 angry", "s 1 sad"))
    voice "ch13_s_166"
    s "Eep…{#ch13_s_166}"

    # [SPRITE   lay7     hide]
    # [SPRITE   lay6     image=+711, level=160, dir=2A]
    # キュルケ：えー。
    $ show_sprites(("k 4 happy", "s 1 sad"))
    voice "ch13_k_145"
    k "Eh. I don't mind being watched…{#ch13_k_145}"

    # [SPRITE   lay5     image=+429, level=160, dir=2A]
    # サイト：いや、あの……。  [voice 9076]
    $ show_sprites(("k 4 happy", "s 3 sad"))
    voice "ch13_s_167"
    s "No, I mean…{#ch13_s_167}"

    # [SPRITE   lay6     hide]
    # [SPRITE   lay7     image=+955, level=160, dir=1A]
    # ハルナ：ふん。  [voice 1710]
    $ show_sprites(("ha 1 angry", "s 3 sad"))
    voice "ch13_ha_014"
    ha "Hmph.{#ch13_ha_014}"

    # [SPRITE   lay5     image=+396, level=160, dir=1A]
    # サイト：あはは……。  [voice 9077]
    $ show_sprites(("ha 1 angry", "s 1 sad"))
    voice "ch13_s_168"
    s "Ahahaha…{#ch13_s_168}"

    stop se1
    # [BGM      bgm      stop=1000]
    stop music fadeout 1.0
    # [SPRITE   lay7     hide]
    # [SPRITE   lay5     hide]
    # [BG       stage    hide]
    # [COFFEE]
    pause 1.0
    # → next scene 578
    jump ch14

    # ==== КОНЕЦ ЧАСТИ 4 ====
    jump ch14
    return

