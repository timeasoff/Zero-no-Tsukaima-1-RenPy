# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 1.
testsuite qa_i18n_dialog_japanese_ch1:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/1/script-ch1_1.rpy:34 ……。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0001:
        description "chapters/1/script-ch1_1.rpy:36 ……もしもし、ルイズさん。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "……もしもし、ルイズさん。" timeout 60.0
        assert "……もしもし、ルイズさん。"
    testcase d_0002:
        description "chapters/1/script-ch1_1.rpy:39 なによ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "なによ。" timeout 60.0
        assert "なによ。"
    testcase d_0003:
        description "chapters/1/script-ch1_1.rpy:42 ちょっとお聞きしたいんですけど？"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ちょっとお聞きしたいんですけど？" timeout 60.0
        assert "ちょっとお聞きしたいんですけど？"
    testcase d_0004:
        description "chapters/1/script-ch1_1.rpy:47 ……言ってごらんなさい。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "……言ってごらんなさい。" timeout 60.0
        assert "……言ってごらんなさい。"
    testcase d_0005:
        description "chapters/1/script-ch1_1.rpy:50 たしか今朝は、『休日に街に出て買い物するのって、　久しぶりー！』"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "たしか今朝は、『休日に街に出て買い物するのって、　久しぶりー！』" timeout 60.0
        assert "たしか今朝は、『休日に街に出て買い物するのって、　久しぶりー！』"
    testcase d_0006:
        description "chapters/1/script-ch1_1.rpy:53 ……とか言ってませんでしたっけ。結構、楽しそうだった覚えがあるんですが。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "……とか言ってませんでしたっけ。結構、楽しそうだった覚えがあるんですが。" timeout 60.0
        assert "……とか言ってませんでしたっけ。結構、楽しそうだった覚えがあるんですが。"
    testcase d_0007:
        description "chapters/1/script-ch1_1.rpy:58 そんなこともあったかしらね。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "そんなこともあったかしらね。" timeout 60.0
        assert "そんなこともあったかしらね。"
    testcase d_0008:
        description "chapters/1/script-ch1_1.rpy:63 いやいやいや、気になるだろうが。あんだけ楽しそうだったおまえが、なんだって今はそんなに不"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "いやいやいや、気になるだろうが。あんだけ楽しそうだったおまえが、なんだって今はそんなに不機嫌なんだ？" timeout 60.0
        assert "いやいやいや、気になるだろうが。あんだけ楽しそうだったおまえが、なんだって今はそんなに不機嫌なんだ？"
    testcase d_0009:
        description "chapters/1/script-ch1_1.rpy:66 そりゃあ、あんたは楽しかったでしょうね。そこらじゅうの女の子にデレデレしちゃって……。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "そりゃあ、あんたは楽しかったでしょうね。そこらじゅうの女の子にデレデレしちゃって……。" timeout 60.0
        assert "そりゃあ、あんたは楽しかったでしょうね。そこらじゅうの女の子にデレデレしちゃって……。"
    testcase d_0010:
        description "chapters/1/script-ch1_1.rpy:69 もう、みっともないったらありゃしない。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "もう、みっともないったらありゃしない。" timeout 60.0
        assert "もう、みっともないったらありゃしない。"
    testcase d_0011:
        description "chapters/1/script-ch1_1.rpy:74 デレデレなんてしてねーよ。って、もしかしてヤキモチか？"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "デレデレなんてしてねーよ。って、もしかしてヤキモチか？" timeout 60.0
        assert "デレデレなんてしてねーよ。って、もしかしてヤキモチか？"
    testcase d_0012:
        description "chapters/1/script-ch1_1.rpy:79 ！！！！！そ、そ、そ、そんなわけないでしょうが。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "！！！！！そ、そ、そ、そんなわけないでしょうが。" timeout 60.0
        assert "！！！！！そ、そ、そ、そんなわけないでしょうが。"
    testcase d_0013:
        description "chapters/1/script-ch1_1.rpy:82 バカ使い魔がそこらじゅうに迷惑をかけたら、ご主人様が迷惑するからよ！別にヤキモチやいてる"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "バカ使い魔がそこらじゅうに迷惑をかけたら、ご主人様が迷惑するからよ！別にヤキモチやいてるわけじゃないわよ！" timeout 60.0
        assert "バカ使い魔がそこらじゅうに迷惑をかけたら、ご主人様が迷惑するからよ！別にヤキモチやいてるわけじゃないわよ！"
    testcase d_0014:
        description "chapters/1/script-ch1_1.rpy:87 そうかよ！"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "そうかよ！" timeout 60.0
        assert "そうかよ！"
    testcase d_0015:
        description "chapters/1/script-ch1_1.rpy:90 そうよ！"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "そうよ！" timeout 60.0
        assert "そうよ！"
    testcase d_0016:
        description "chapters/1/script-ch1_1.rpy:96 （俺の名前は『平賀　才人』。　平凡な高校生……だったはずなのに）"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "（俺の名前は『平賀　才人』。　平凡な高校生……だったはずなのに）" timeout 60.0
        assert "（俺の名前は『平賀　才人』。　平凡な高校生……だったはずなのに）"
    testcase d_0017:
        description "chapters/1/script-ch1_1.rpy:98 （今は、このワガママなご主人様－　ルイズ・フランソワーズ・ル・ブラン・　ド・ラ・ヴァリエ"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "（今は、このワガママなご主人様－　ルイズ・フランソワーズ・ル・ブラン・　ド・ラ・ヴァリエール……）" timeout 60.0
        assert "（今は、このワガママなご主人様－　ルイズ・フランソワーズ・ル・ブラン・　ド・ラ・ヴァリエール……）"
    testcase d_0018:
        description "chapters/1/script-ch1_1.rpy:99 （略すと『ルイズ』の召喚魔法のせいで、　使い魔として召喚されてしまった俺は、　今、ルイズ"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "（略すと『ルイズ』の召喚魔法のせいで、　使い魔として召喚されてしまった俺は、　今、ルイズの部屋で暮らしてる）" timeout 60.0
        assert "（略すと『ルイズ』の召喚魔法のせいで、　使い魔として召喚されてしまった俺は、　今、ルイズの部屋で暮らしてる）"
    testcase d_0019:
        description "chapters/1/script-ch1_1.rpy:105 （大損害を受けたレコン・キスタから　次の侵略はない）"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "（大損害を受けたレコン・キスタから　次の侵略はない）" timeout 60.0
        assert "（大損害を受けたレコン・キスタから　次の侵略はない）"
    testcase d_0020:
        description "chapters/1/script-ch1_1.rpy:106 （まぁ、これが、つかの間の平和という　ヤツなんだろうな）"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "（まぁ、これが、つかの間の平和という　ヤツなんだろうな）" timeout 60.0
        assert "（まぁ、これが、つかの間の平和という　ヤツなんだろうな）"
    testcase d_0021:
        description "chapters/1/script-ch1_1.rpy:107 （しかし、いつになったら、　俺は日本に帰ることができるんだろう……）"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "（しかし、いつになったら、　俺は日本に帰ることができるんだろう……）" timeout 60.0
        assert "（しかし、いつになったら、　俺は日本に帰ることができるんだろう……）"
    testcase d_0022:
        description "chapters/1/script-ch1_1.rpy:108 （まぁ、なるようになるか……。　今までもずっとそうだったし……）"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "（まぁ、なるようになるか……。　今までもずっとそうだったし……）" timeout 60.0
        assert "（まぁ、なるようになるか……。　今までもずっとそうだったし……）"
    testcase d_0023:
        description "chapters/1/script-ch1_1.rpy:109 （それにしても、腰が痛いなぁ……。　馬に乗るのは未だに慣れないよ……）"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "（それにしても、腰が痛いなぁ……。　馬に乗るのは未だに慣れないよ……）" timeout 60.0
        assert "（それにしても、腰が痛いなぁ……。　馬に乗るのは未だに慣れないよ……）"
    testcase d_0024:
        description "chapters/1/script-ch1_1.rpy:114 しかし、今回は妙に服を買い込んだな。しかも、選ぶのに時間がかかるし……。ホント、暇だった"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "しかし、今回は妙に服を買い込んだな。しかも、選ぶのに時間がかかるし……。ホント、暇だったなぁ……。" timeout 60.0
        assert "しかし、今回は妙に服を買い込んだな。しかも、選ぶのに時間がかかるし……。ホント、暇だったなぁ……。"
    testcase d_0025:
        description "chapters/1/script-ch1_1.rpy:119 い、いいじゃない！わたしがオシャレしたら、なにか悪い！？"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "い、いいじゃない！わたしがオシャレしたら、なにか悪い！？" timeout 60.0
        assert "い、いいじゃない！わたしがオシャレしたら、なにか悪い！？"
    testcase d_0026:
        description "chapters/1/script-ch1_1.rpy:121 （ルイズがオシャレねえ……）"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "（ルイズがオシャレねえ……）" timeout 60.0
        assert "（ルイズがオシャレねえ……）"
    testcase d_0027:
        description "chapters/1/script-ch1_1.rpy:136 いいと思うぜ。おまえ、元がいいもん。もっと外見に気を配るってのはアリだろ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "いいと思うぜ。おまえ、元がいいもん。もっと外見に気を配るってのはアリだろ。" timeout 60.0
        assert "いいと思うぜ。おまえ、元がいいもん。もっと外見に気を配るってのはアリだろ。"
    testcase d_0028:
        description "chapters/1/script-ch1_1.rpy:141 あ、そ、そう……？"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "あ、そ、そう……？" timeout 60.0
        assert "あ、そ、そう……？"
    testcase d_0029:
        description "chapters/1/script-ch1_1.rpy:147 けど、なんで女の子は服を選ぶだけでそんなに時間がかかるんだ？さっぱり分からねぇ……。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "けど、なんで女の子は服を選ぶだけでそんなに時間がかかるんだ？さっぱり分からねぇ……。" timeout 60.0
        assert "けど、なんで女の子は服を選ぶだけでそんなに時間がかかるんだ？さっぱり分からねぇ……。"
    testcase d_0030:
        description "chapters/1/script-ch1_1.rpy:153 どっちでもいいよ。俺にゃ関係ないし。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "どっちでもいいよ。俺にゃ関係ないし。" timeout 60.0
        assert "どっちでもいいよ。俺にゃ関係ないし。"
    testcase d_0031:
        description "chapters/1/script-ch1_1.rpy:156 ただ、俺に余計な苦労をかけさせんなとは言いたいね。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ただ、俺に余計な苦労をかけさせんなとは言いたいね。" timeout 60.0
        assert "ただ、俺に余計な苦労をかけさせんなとは言いたいね。"
    testcase d_0032:
        description "chapters/1/script-ch1_1.rpy:161 悪いに決まってるだろ?俺にこんだけ苦労かけてまでオシャレしたいのか、おまえ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "悪いに決まってるだろ?俺にこんだけ苦労かけてまでオシャレしたいのか、おまえ。" timeout 60.0
        assert "悪いに決まってるだろ?俺にこんだけ苦労かけてまでオシャレしたいのか、おまえ。"
    testcase d_0033:
        description "chapters/1/script-ch1_1.rpy:175 うー、なによなによ、さっきから文句ばっかり!あんた、わたしの使い魔でしょ?文句言わないで"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "うー、なによなによ、さっきから文句ばっかり!あんた、わたしの使い魔でしょ?文句言わないで働きなさいよ!" timeout 60.0
        assert "うー、なによなによ、さっきから文句ばっかり!あんた、わたしの使い魔でしょ?文句言わないで働きなさいよ!"
    testcase d_0034:
        description "chapters/1/script-ch1_1.rpy:178 第一、せっかくわたしが店で服を試着しても、まともに見ないし感想も言ってくれないし。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "第一、せっかくわたしが店で服を試着しても、まともに見ないし感想も言ってくれないし。" timeout 60.0
        assert "第一、せっかくわたしが店で服を試着しても、まともに見ないし感想も言ってくれないし。"
    testcase d_0035:
        description "chapters/1/script-ch1_1.rpy:181 ん？なんだって？"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ん？なんだって？" timeout 60.0
        assert "ん？なんだって？"
    testcase d_0036:
        description "chapters/1/script-ch1_1.rpy:184 なんでもないわよ!最近は、ちゃんとご飯食べさせてるんだし、ご主人様の言うことくらい素直に"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "なんでもないわよ!最近は、ちゃんとご飯食べさせてるんだし、ご主人様の言うことくらい素直に聞きなさい!" timeout 60.0
        assert "なんでもないわよ!最近は、ちゃんとご飯食べさせてるんだし、ご主人様の言うことくらい素直に聞きなさい!"
    testcase d_0037:
        description "chapters/1/script-ch1_1.rpy:187 へいへい。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "へいへい。" timeout 60.0
        assert "へいへい。"
    testcase d_0038:
        description "chapters/1/script-ch1_1.rpy:189 (ったく、せっかく外見は可愛いんだから、 性格がもうちょっとだけでも 可愛げがあれば文句"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(ったく、せっかく外見は可愛いんだから、 性格がもうちょっとだけでも 可愛げがあれば文句ないんだけどなあ)" timeout 60.0
        assert "(ったく、せっかく外見は可愛いんだから、 性格がもうちょっとだけでも 可愛げがあれば文句ないんだけどなあ)"
    testcase d_0039:
        description "chapters/1/script-ch1_1.rpy:193 なにか言った!?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "なにか言った!?" timeout 60.0
        assert "なにか言った!?"
    testcase d_0040:
        description "chapters/1/script-ch1_1.rpy:196 い、いいえ、なにも。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "い、いいえ、なにも。" timeout 60.0
        assert "い、いいえ、なにも。"
    testcase d_0041:
        description "chapters/1/script-ch1_1.rpy:203 はっはっはー!相変わらず尻に敷かれてやがんな、相棒?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "はっはっはー!相変わらず尻に敷かれてやがんな、相棒?" timeout 60.0
        assert "はっはっはー!相変わらず尻に敷かれてやがんな、相棒?"
    testcase d_0042:
        description "chapters/1/script-ch1_1.rpy:207 敷いてない!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "敷いてない!" timeout 60.0
        assert "敷いてない!"
    testcase d_0043:
        description "chapters/1/script-ch1_1.rpy:211 敷かれてないっつーの!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "敷かれてないっつーの!" timeout 60.0
        assert "敷かれてないっつーの!"
    testcase d_0044:
        description "chapters/1/script-ch1_1.rpy:215 (こいつは『デルフリンガー』。 見た通り、しゃべる剣。 まぁ、俺の相棒だな)"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(こいつは『デルフリンガー』。 見た通り、しゃべる剣。 まぁ、俺の相棒だな)" timeout 60.0
        assert "(こいつは『デルフリンガー』。 見た通り、しゃべる剣。 まぁ、俺の相棒だな)"
    testcase d_0045:
        description "chapters/1/script-ch1_1.rpy:216 (俺が伝説の使い魔-『ガンダールヴ』 だと教えてくれたのはいいけど、 どうにも詳しいこと"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(俺が伝説の使い魔-『ガンダールヴ』 だと教えてくれたのはいいけど、 どうにも詳しいことを教えてくれない)" timeout 60.0
        assert "(俺が伝説の使い魔-『ガンダールヴ』 だと教えてくれたのはいいけど、 どうにも詳しいことを教えてくれない)"
    testcase d_0046:
        description "chapters/1/script-ch1_1.rpy:217 (本人(本剣?)は忘れてるだけだと 言ってるけど、いつ思い出して くれるんだろう...."
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(本人(本剣?)は忘れてるだけだと 言ってるけど、いつ思い出して くれるんだろう......)" timeout 60.0
        assert "(本人(本剣?)は忘れてるだけだと 言ってるけど、いつ思い出して くれるんだろう......)"
    testcase d_0047:
        description "chapters/1/script-ch1_1.rpy:221 おーおー、仲良しじゃねーか。いつ、俺っちの出番があるかと思って、ひやひやしたぜ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "おーおー、仲良しじゃねーか。いつ、俺っちの出番があるかと思って、ひやひやしたぜ。" timeout 60.0
        assert "おーおー、仲良しじゃねーか。いつ、俺っちの出番があるかと思って、ひやひやしたぜ。"
    testcase d_0048:
        description "chapters/1/script-ch1_1.rpy:225 魔法使いと使い魔ってのはなぁ、唯一無二のパートナーなんだからよ。仲良いのはいいことなんだ"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "魔法使いと使い魔ってのはなぁ、唯一無二のパートナーなんだからよ。仲良いのはいいことなんだぜ。" timeout 60.0
        assert "魔法使いと使い魔ってのはなぁ、唯一無二のパートナーなんだからよ。仲良いのはいいことなんだぜ。"
    testcase d_0049:
        description "chapters/1/script-ch1_1.rpy:228 それに、せっかく貴族の娘っ子が、相棒のためにオシャレしてくれるって言ってるんだ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "それに、せっかく貴族の娘っ子が、相棒のためにオシャレしてくれるって言ってるんだ。" timeout 60.0
        assert "それに、せっかく貴族の娘っ子が、相棒のためにオシャレしてくれるって言ってるんだ。"
    testcase d_0050:
        description "chapters/1/script-ch1_1.rpy:235 ほら、そういうことさ。相棒にせめて優しい言葉のひとつでもかけてやるってのが、男ってもんだ"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ほら、そういうことさ。相棒にせめて優しい言葉のひとつでもかけてやるってのが、男ってもんだからな。" timeout 60.0
        assert "ほら、そういうことさ。相棒にせめて優しい言葉のひとつでもかけてやるってのが、男ってもんだからな。"
    testcase d_0051:
        description "chapters/1/script-ch1_1.rpy:237 相棒も、せめて優しい言葉のひとつでもかけてやるっていうのが男ってもんだろ?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "相棒も、せめて優しい言葉のひとつでもかけてやるっていうのが男ってもんだろ?" timeout 60.0
        assert "相棒も、せめて優しい言葉のひとつでもかけてやるっていうのが男ってもんだろ?"
    testcase d_0052:
        description "chapters/1/script-ch1_1.rpy:241 それ以上減らず口叩いたら、溶かして屑鉄にして学院の裏庭に埋めるからね!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "それ以上減らず口叩いたら、溶かして屑鉄にして学院の裏庭に埋めるからね!" timeout 60.0
        assert "それ以上減らず口叩いたら、溶かして屑鉄にして学院の裏庭に埋めるからね!"
    testcase d_0053:
        description "chapters/1/script-ch1_1.rpy:245 おおっ、怖っ!相棒、俺っちまた一休みしておくから、出番が来たら呼んでくれよな!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "おおっ、怖っ!相棒、俺っちまた一休みしておくから、出番が来たら呼んでくれよな!" timeout 60.0
        assert "おおっ、怖っ!相棒、俺っちまた一休みしておくから、出番が来たら呼んでくれよな!"
    testcase d_0054:
        description "chapters/1/script-ch1_1.rpy:250 やれやれ......。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "やれやれ......。" timeout 60.0
        assert "やれやれ......。"
    testcase d_0055:
        description "chapters/1/script-ch1_1.rpy:253 (俺のご主人様-ルイズは、 意地っ張りでプライドが高くて 怒りっぽくて......)"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(俺のご主人様-ルイズは、 意地っ張りでプライドが高くて 怒りっぽくて......)" timeout 60.0
        assert "(俺のご主人様-ルイズは、 意地っ張りでプライドが高くて 怒りっぽくて......)"
    testcase d_0056:
        description "chapters/1/script-ch1_1.rpy:254 (まぁ、胸がないところについては......、 本人が本気で気にしてるので おいておいて"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(まぁ、胸がないところについては......、 本人が本気で気にしてるので おいておいて......)" timeout 60.0
        assert "(まぁ、胸がないところについては......、 本人が本気で気にしてるので おいておいて......)"
    testcase d_0057:
        description "chapters/1/script-ch1_1.rpy:255 (だけど、ときどき妙に優しくって、 可愛く見えるときがあるんだよな)"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(だけど、ときどき妙に優しくって、 可愛く見えるときがあるんだよな)" timeout 60.0
        assert "(だけど、ときどき妙に優しくって、 可愛く見えるときがあるんだよな)"
    testcase d_0058:
        description "chapters/1/script-ch1_1.rpy:256 (まぁ、なんだかんだ言っても、 ルイズのことはほっとけないし、 これは惚れた男のサガなん"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(まぁ、なんだかんだ言っても、 ルイズのことはほっとけないし、 これは惚れた男のサガなんだろうなぁ)" timeout 60.0
        assert "(まぁ、なんだかんだ言っても、 ルイズのことはほっとけないし、 これは惚れた男のサガなんだろうなぁ)"
    testcase d_0059:
        description "chapters/1/script-ch1_1.rpy:261 (ん......? 誰か、倒れてる)"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(ん......? 誰か、倒れてる)" timeout 60.0
        assert "(ん......? 誰か、倒れてる)"
    testcase d_0060:
        description "chapters/1/script-ch1_1.rpy:264 ちょっと、サイト?どうしたの?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ちょっと、サイト?どうしたの?" timeout 60.0
        assert "ちょっと、サイト?どうしたの?"
    testcase d_0061:
        description "chapters/1/script-ch1_1.rpy:267 あそこ......。あの木のふもとに誰か倒れてないか?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "あそこ......。あの木のふもとに誰か倒れてないか?" timeout 60.0
        assert "あそこ......。あの木のふもとに誰か倒れてないか?"
    testcase d_0062:
        description "chapters/1/script-ch1_1.rpy:272 え?どこ?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "え?どこ?" timeout 60.0
        assert "え?どこ?"
    testcase d_0063:
        description "chapters/1/script-ch1_1.rpy:275 ほら、あそこ......って、行ってみた方が早いな。ごめん、ルイズ。先に行くぞ!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ほら、あそこ......って、行ってみた方が早いな。ごめん、ルイズ。先に行くぞ!" timeout 60.0
        assert "ほら、あそこ......って、行ってみた方が早いな。ごめん、ルイズ。先に行くぞ!"
    testcase d_0064:
        description "chapters/1/script-ch1_1.rpy:280 あ、ちょっと、サイト!もうっ、何なのよー。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "あ、ちょっと、サイト!もうっ、何なのよー。" timeout 60.0
        assert "あ、ちょっと、サイト!もうっ、何なのよー。"
    testcase d_0065:
        description "chapters/1/script-ch1_1.rpy:285 やっぱりだ......。人が倒れてる......。大丈夫かな......って、え、おい!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "やっぱりだ......。人が倒れてる......。大丈夫かな......って、え、おい!?" timeout 60.0
        assert "やっぱりだ......。人が倒れてる......。大丈夫かな......って、え、おい!?"
    testcase d_0066:
        description "chapters/1/script-ch1_1.rpy:288 もう、サイト!ご主人様を置いて何してるのよ!って、本当に人が倒れてる......。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "もう、サイト!ご主人様を置いて何してるのよ!って、本当に人が倒れてる......。" timeout 60.0
        assert "もう、サイト!ご主人様を置いて何してるのよ!って、本当に人が倒れてる......。"
    testcase d_0067:
        description "chapters/1/script-ch1_1.rpy:291 この娘、見慣れない格好をしてるけど、一体、どこの国の人かしら。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "この娘、見慣れない格好をしてるけど、一体、どこの国の人かしら。" timeout 60.0
        assert "この娘、見慣れない格好をしてるけど、一体、どこの国の人かしら。"
    testcase d_0068:
        description "chapters/1/script-ch1_1.rpy:293 (この娘が着てるブレザー、 よく見たら俺の通ってた学校の制服じゃん)"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(この娘が着てるブレザー、 よく見たら俺の通ってた学校の制服じゃん)" timeout 60.0
        assert "(この娘が着てるブレザー、 よく見たら俺の通ってた学校の制服じゃん)"
    testcase d_0069:
        description "chapters/1/script-ch1_1.rpy:294 (なんでこの娘がこの服を着てるんだ? もしかして、俺と同じ日本から......?)"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(なんでこの娘がこの服を着てるんだ? もしかして、俺と同じ日本から......?)" timeout 60.0
        assert "(なんでこの娘がこの服を着てるんだ? もしかして、俺と同じ日本から......?)"
    testcase d_0070:
        description "chapters/1/script-ch1_1.rpy:295 (いやいや、この娘......。 どっかで会ったことがあるような......)"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(いやいや、この娘......。 どっかで会ったことがあるような......)" timeout 60.0
        assert "(いやいや、この娘......。 どっかで会ったことがあるような......)"
    testcase d_0071:
        description "chapters/1/script-ch1_1.rpy:296 (どこ? 日本の学校で?)"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(どこ? 日本の学校で?)" timeout 60.0
        assert "(どこ? 日本の学校で?)"
    testcase d_0072:
        description "chapters/1/script-ch1_1.rpy:298 (いやいや......。 落ち着け、俺。 なんで高凪さんがこの世界に来ているんだよ)"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(いやいや......。 落ち着け、俺。 なんで高凪さんがこの世界に来ているんだよ)" timeout 60.0
        assert "(いやいや......。 落ち着け、俺。 なんで高凪さんがこの世界に来ているんだよ)"
    testcase d_0073:
        description "chapters/1/script-ch1_1.rpy:301 ちょっとサイト。なに、この娘をじーっと見つめてるのよ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ちょっとサイト。なに、この娘をじーっと見つめてるのよ。" timeout 60.0
        assert "ちょっとサイト。なに、この娘をじーっと見つめてるのよ。"
    testcase d_0074:
        description "chapters/1/script-ch1_1.rpy:304 あ、ああ、悪い悪い。とりあえず介抱しないとな......。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "あ、ああ、悪い悪い。とりあえず介抱しないとな......。" timeout 60.0
        assert "あ、ああ、悪い悪い。とりあえず介抱しないとな......。"
    testcase d_0075:
        description "chapters/1/script-ch1_1.rpy:307 まずは脈と心音を診て......、着てる服をゆるめて気道を確保......。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "まずは脈と心音を診て......、着てる服をゆるめて気道を確保......。" timeout 60.0
        assert "まずは脈と心音を診て......、着てる服をゆるめて気道を確保......。"
    testcase d_0076:
        description "chapters/1/script-ch1_1.rpy:313 サイト、なにやってんのよ!女の子の服を脱がそうとするなんて!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "サイト、なにやってんのよ!女の子の服を脱がそうとするなんて!" timeout 60.0
        assert "サイト、なにやってんのよ!女の子の服を脱がそうとするなんて!"
    testcase d_0077:
        description "chapters/1/script-ch1_1.rpy:316 へ!?ご、誤解だ!俺はこの娘を介抱しようとしただけで!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "へ!?ご、誤解だ!俺はこの娘を介抱しようとしただけで!" timeout 60.0
        assert "へ!?ご、誤解だ!俺はこの娘を介抱しようとしただけで!"
    testcase d_0078:
        description "chapters/1/script-ch1_1.rpy:319 全然そうには見えないわよ!わたしが診るからあんたはあっちに行って。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "全然そうには見えないわよ!わたしが診るからあんたはあっちに行って。" timeout 60.0
        assert "全然そうには見えないわよ!わたしが診るからあんたはあっちに行って。"
    testcase d_0079:
        description "chapters/1/script-ch1_1.rpy:322 ......はいはい。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "......はいはい。" timeout 60.0
        assert "......はいはい。"
    testcase d_0080:
        description "chapters/1/script-ch1_1.rpy:325 意識を失ってるだけのようね。頭に損傷は無いみたい......。サイト、急いで学院に向かっ"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "意識を失ってるだけのようね。頭に損傷は無いみたい......。サイト、急いで学院に向かって!" timeout 60.0
        assert "意識を失ってるだけのようね。頭に損傷は無いみたい......。サイト、急いで学院に向かって!"
    testcase d_0081:
        description "chapters/1/script-ch1_1.rpy:328 へ?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0082:
        description "chapters/1/script-ch1_1.rpy:331 「へっ」じゃないわよ。わたし達は馬なんだから、倒れてる人を連れていけるわけないでしょ?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "「へっ」じゃないわよ。わたし達は馬なんだから、倒れてる人を連れていけるわけないでしょ?" timeout 60.0
        assert "「へっ」じゃないわよ。わたし達は馬なんだから、倒れてる人を連れていけるわけないでしょ?"
    testcase d_0083:
        description "chapters/1/script-ch1_1.rpy:334 応援を呼んでって意味よ。まさか、最後まで話さないと分からないってことはないでしょ?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "応援を呼んでって意味よ。まさか、最後まで話さないと分からないってことはないでしょ?" timeout 60.0
        assert "応援を呼んでって意味よ。まさか、最後まで話さないと分からないってことはないでしょ?"
    testcase d_0084:
        description "chapters/1/script-ch1_1.rpy:337 あ、ああ......。そうだな。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "あ、ああ......。そうだな。" timeout 60.0
        assert "あ、ああ......。そうだな。"
    testcase d_0085:
        description "chapters/1/script-ch1_1.rpy:339 (いろいろ聞きたいことはあるけど、 まずは容態だよな)"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(いろいろ聞きたいことはあるけど、 まずは容態だよな)" timeout 60.0
        assert "(いろいろ聞きたいことはあるけど、 まずは容態だよな)"
    testcase d_0086:
        description "chapters/1/script-ch1_1.rpy:347 ここにいたか。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ここにいたか。" timeout 60.0
        assert "ここにいたか。"
    testcase d_0087:
        description "chapters/1/script-ch1_1.rpy:352 っ!?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "っ!?" timeout 60.0
        assert "っ!?"
    testcase d_0088:
        description "chapters/1/script-ch1_1.rpy:357 なっ!?なに、あんた達!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "なっ!?なに、あんた達!" timeout 60.0
        assert "なっ!?なに、あんた達!"
    testcase d_0089:
        description "chapters/1/script-ch1_1.rpy:360 その娘を渡してもらおう。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "その娘を渡してもらおう。" timeout 60.0
        assert "その娘を渡してもらおう。"
    testcase d_0090:
        description "chapters/1/script-ch1_1.rpy:364 何者だ、おまえら。この娘の知り合いか?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "何者だ、おまえら。この娘の知り合いか?" timeout 60.0
        assert "何者だ、おまえら。この娘の知り合いか?"
    testcase d_0091:
        description "chapters/1/script-ch1_1.rpy:367 貴様らが知る必要はない。黙ってここから立ち去れば、命までは奪わんでおいてやる。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "貴様らが知る必要はない。黙ってここから立ち去れば、命までは奪わんでおいてやる。" timeout 60.0
        assert "貴様らが知る必要はない。黙ってここから立ち去れば、命までは奪わんでおいてやる。"
    testcase d_0092:
        description "chapters/1/script-ch1_1.rpy:385 そんなことできるか!突然現れて、怪しい格好をしてるおまえらに素直に預けられると思ってんの"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "そんなことできるか!突然現れて、怪しい格好をしてるおまえらに素直に預けられると思ってんのか。" timeout 60.0
        assert "そんなことできるか!突然現れて、怪しい格好をしてるおまえらに素直に預けられると思ってんのか。"
    testcase d_0093:
        description "chapters/1/script-ch1_1.rpy:390 サイト......。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "サイト......。" timeout 60.0
        assert "サイト......。"
    testcase d_0094:
        description "chapters/1/script-ch1_1.rpy:399 ちょ、ちょっと考えさせてくれ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ちょ、ちょっと考えさせてくれ。" timeout 60.0
        assert "ちょ、ちょっと考えさせてくれ。"
    testcase d_0095:
        description "chapters/1/script-ch1_1.rpy:405 何、考えこんでるのよ!この場合は断固拒否、でしょ!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "何、考えこんでるのよ!この場合は断固拒否、でしょ!" timeout 60.0
        assert "何、考えこんでるのよ!この場合は断固拒否、でしょ!"
    testcase d_0096:
        description "chapters/1/script-ch1_1.rpy:410 あ、ああ......。そうだな。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "あ、ああ......。そうだな。" timeout 60.0
        assert "あ、ああ......。そうだな。"
    testcase d_0097:
        description "chapters/1/script-ch1_1.rpy:416 分かった、この娘は渡そう。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "分かった、この娘は渡そう。" timeout 60.0
        assert "分かった、この娘は渡そう。"
    testcase d_0098:
        description "chapters/1/script-ch1_1.rpy:421 ちょっとサイト!どこの誰だか分からない連中にこの娘を預けちゃうつもり!?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ちょっとサイト!どこの誰だか分からない連中にこの娘を預けちゃうつもり!?" timeout 60.0
        assert "ちょっとサイト!どこの誰だか分からない連中にこの娘を預けちゃうつもり!?"
    testcase d_0099:
        description "chapters/1/script-ch1_1.rpy:429 へ?あ、いや......そ、その、あれだ。ちょっとカマをかけただけだってば。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "へ?あ、いや......そ、その、あれだ。ちょっとカマをかけただけだってば。" timeout 60.0
        assert "へ?あ、いや......そ、その、あれだ。ちょっとカマをかけただけだってば。"
    testcase d_0100:
        description "chapters/1/script-ch1_1.rpy:434 ふーん?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ふーん?" timeout 60.0
        assert "ふーん?"
    testcase d_0101:
        description "chapters/1/script-ch1_1.rpy:439 おい、あんたら。よーく聞けよ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "おい、あんたら。よーく聞けよ。" timeout 60.0
        assert "おい、あんたら。よーく聞けよ。"
    testcase d_0102:
        description "chapters/1/script-ch1_1.rpy:442 おまえらにこの娘は渡せない。今すぐ立ち去れ!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "おまえらにこの娘は渡せない。今すぐ立ち去れ!" timeout 60.0
        assert "おまえらにこの娘は渡せない。今すぐ立ち去れ!"
    testcase d_0103:
        description "chapters/1/script-ch1_1.rpy:446 へへへっ、やる気だなぁ相棒。最近暇で暇で刃がなまっちまうかと思ってたぜ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "へへへっ、やる気だなぁ相棒。最近暇で暇で刃がなまっちまうかと思ってたぜ。" timeout 60.0
        assert "へへへっ、やる気だなぁ相棒。最近暇で暇で刃がなまっちまうかと思ってたぜ。"
    testcase d_0104:
        description "chapters/1/script-ch1_1.rpy:450 ふん......愚かな。平民ごときが、我らを邪魔だてする気か。ならば、それ相応の報いを受"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ふん......愚かな。平民ごときが、我らを邪魔だてする気か。ならば、それ相応の報いを受けてもらおう。" timeout 60.0
        assert "ふん......愚かな。平民ごときが、我らを邪魔だてする気か。ならば、それ相応の報いを受けてもらおう。"
    testcase d_0105:
        description "chapters/1/script-ch1_1.rpy:455 ルイズ!頼むぞ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ルイズ!頼むぞ。" timeout 60.0
        assert "ルイズ!頼むぞ。"
    testcase d_0106:
        description "chapters/1/script-ch1_1.rpy:459 分かってるわよ!こんなことに巻き込んで......。サイト、後で覚えてなさいよ!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "分かってるわよ!こんなことに巻き込んで......。サイト、後で覚えてなさいよ!" timeout 60.0
        assert "分かってるわよ!こんなことに巻き込んで......。サイト、後で覚えてなさいよ!"
    testcase d_0107:
        description "chapters/1/script-ch1_1.rpy:461 (日本に戻るための大事な手がかりを、 こんな怪しい連中に渡せるかよ!)"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(日本に戻るための大事な手がかりを、 こんな怪しい連中に渡せるかよ!)" timeout 60.0
        assert "(日本に戻るための大事な手がかりを、 こんな怪しい連中に渡せるかよ!)"
    testcase d_0108:
        description "chapters/1/script-ch1_1.rpy:464 向こうもそろそろ動くみたいだぜ、相棒。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "向こうもそろそろ動くみたいだぜ、相棒。" timeout 60.0
        assert "向こうもそろそろ動くみたいだぜ、相棒。"
    testcase d_0109:
        description "chapters/1/script-ch1_1.rpy:478 こんな小娘と平民に苦戦するとは......。引き上げるぞ!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "こんな小娘と平民に苦戦するとは......。引き上げるぞ!" timeout 60.0
        assert "こんな小娘と平民に苦戦するとは......。引き上げるぞ!"
    testcase d_0110:
        description "chapters/1/script-ch1_1.rpy:481 あ、待て!逃げるな!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "あ、待て!逃げるな!" timeout 60.0
        assert "あ、待て!逃げるな!"
    testcase d_0111:
        description "chapters/1/script-ch1_1.rpy:486 うっ!?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "うっ!?" timeout 60.0
        assert "うっ!?"
    testcase d_0112:
        description "chapters/1/script-ch1_1.rpy:490 おいおい。逃げられちまったぞ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "おいおい。逃げられちまったぞ。" timeout 60.0
        assert "おいおい。逃げられちまったぞ。"
    testcase d_0113:
        description "chapters/1/script-ch1_1.rpy:495 逃がすもんですか!追うわよ、サイト!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "逃がすもんですか!追うわよ、サイト!" timeout 60.0
        assert "逃がすもんですか!追うわよ、サイト!"
    testcase d_0114:
        description "chapters/1/script-ch1_1.rpy:499 まあ待て、落ち着け。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "まあ待て、落ち着け。" timeout 60.0
        assert "まあ待て、落ち着け。"
    testcase d_0115:
        description "chapters/1/script-ch1_1.rpy:503 ちょっと、あいつらを放っておく気?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ちょっと、あいつらを放っておく気?" timeout 60.0
        assert "ちょっと、あいつらを放っておく気?"
    testcase d_0116:
        description "chapters/1/script-ch1_1.rpy:507 下手に追いかけて、仲間でもいた日にゃ、返り討ちになる可能性だってあるしな。ここは、追っ払"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "下手に追いかけて、仲間でもいた日にゃ、返り討ちになる可能性だってあるしな。ここは、追っ払っただけでよしとしとこうぜ。" timeout 60.0
        assert "下手に追いかけて、仲間でもいた日にゃ、返り討ちになる可能性だってあるしな。ここは、追っ払っただけでよしとしとこうぜ。"
    testcase d_0117:
        description "chapters/1/script-ch1_1.rpy:512 ......まあ、そうかもしれないけど。でも、なーんか気分が収まらないわね。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "......まあ、そうかもしれないけど。でも、なーんか気分が収まらないわね。" timeout 60.0
        assert "......まあ、そうかもしれないけど。でも、なーんか気分が収まらないわね。"
    testcase d_0118:
        description "chapters/1/script-ch1_1.rpy:518 まあまあ。それよりここは、やっぱり人工呼吸で......。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "まあまあ。それよりここは、やっぱり人工呼吸で......。" timeout 60.0
        assert "まあまあ。それよりここは、やっぱり人工呼吸で......。"
    testcase d_0119:
        description "chapters/1/script-ch1_1.rpy:521 しつこい!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "しつこい!" timeout 60.0
        assert "しつこい!"
    testcase d_0120:
        description "chapters/1/script-ch1_1.rpy:525 ぐおおっ!頭が割れるように痛い!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ぐおおっ!頭が割れるように痛い!" timeout 60.0
        assert "ぐおおっ!頭が割れるように痛い!"
    testcase d_0121:
        description "chapters/1/script-ch1_1.rpy:528 今度やったら、本当に割るからね。それより、サイト。これからどうするの?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "今度やったら、本当に割るからね。それより、サイト。これからどうするの?" timeout 60.0
        assert "今度やったら、本当に割るからね。それより、サイト。これからどうするの?"
    testcase d_0122:
        description "chapters/1/script-ch1_1.rpy:533 え、どうするって......なにが?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "え、どうするって......なにが?" timeout 60.0
        assert "え、どうするって......なにが?"
    testcase d_0123:
        description "chapters/1/script-ch1_1.rpy:536 あんな連中が狙う理由なり事情があるってことは、ただの娘じゃないんでしょ?わたし達の手に負"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "あんな連中が狙う理由なり事情があるってことは、ただの娘じゃないんでしょ?わたし達の手に負えるとは限らないわ。" timeout 60.0
        assert "あんな連中が狙う理由なり事情があるってことは、ただの娘じゃないんでしょ?わたし達の手に負えるとは限らないわ。"
    testcase d_0124:
        description "chapters/1/script-ch1_1.rpy:540 一度街まで引き返して、この娘を保護してもらうって手もあるでしょ?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "一度街まで引き返して、この娘を保護してもらうって手もあるでしょ?" timeout 60.0
        assert "一度街まで引き返して、この娘を保護してもらうって手もあるでしょ?"
    testcase d_0125:
        description "chapters/1/script-ch1_1.rpy:544 ま、それが常識的な判断だあな。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ま、それが常識的な判断だあな。" timeout 60.0
        assert "ま、それが常識的な判断だあな。"
    testcase d_0126:
        description "chapters/1/script-ch1_1.rpy:548 だ、駄目だ!この娘を途中で放り出すなんて!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "だ、駄目だ!この娘を途中で放り出すなんて!" timeout 60.0
        assert "だ、駄目だ!この娘を途中で放り出すなんて!"
    testcase d_0127:
        description "chapters/1/script-ch1_1.rpy:551 ......なんで、そんなにこの娘にこだわるのよ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "......なんで、そんなにこの娘にこだわるのよ。" timeout 60.0
        assert "......なんで、そんなにこの娘にこだわるのよ。"
    testcase d_0128:
        description "chapters/1/script-ch1_1.rpy:557 そ、それは......。一度かかわった以上、最後まで面倒を見るのが筋ってもんだろ?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "そ、それは......。一度かかわった以上、最後まで面倒を見るのが筋ってもんだろ?" timeout 60.0
        assert "そ、それは......。一度かかわった以上、最後まで面倒を見るのが筋ってもんだろ?"
    testcase d_0129:
        description "chapters/1/script-ch1_1.rpy:559 (それに、もしかしてもしかすると、 日本に帰る手がかりが分かるかもしれない)"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "(それに、もしかしてもしかすると、 日本に帰る手がかりが分かるかもしれない)" timeout 60.0
        assert "(それに、もしかしてもしかすると、 日本に帰る手がかりが分かるかもしれない)"
    testcase d_0130:
        description "chapters/1/script-ch1_1.rpy:563 あやしい!サイト。この娘に何をしたのか、白状しなさい!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "あやしい!サイト。この娘に何をしたのか、白状しなさい!" timeout 60.0
        assert "あやしい!サイト。この娘に何をしたのか、白状しなさい!"
    testcase d_0131:
        description "chapters/1/script-ch1_1.rpy:567 い、いや、ちょっと待て!?さっき見つけたばかりの娘を相手に、俺が何をしてるって言うんだ、"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "い、いや、ちょっと待て!?さっき見つけたばかりの娘を相手に、俺が何をしてるって言うんだ、おまえは。" timeout 60.0
        assert "い、いや、ちょっと待て!?さっき見つけたばかりの娘を相手に、俺が何をしてるって言うんだ、おまえは。"
    testcase d_0132:
        description "chapters/1/script-ch1_1.rpy:571 初めて会った割にはずいぶんとご執心だし、大きい胸はあんたの好みだし、そのうえ、あのメイド"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "初めて会った割にはずいぶんとご執心だし、大きい胸はあんたの好みだし、そのうえ、あのメイドと同じ黒い髪だし!" timeout 60.0
        assert "初めて会った割にはずいぶんとご執心だし、大きい胸はあんたの好みだし、そのうえ、あのメイドと同じ黒い髪だし!"
    testcase d_0133:
        description "chapters/1/script-ch1_1.rpy:574 うっ!そう言われたら、確かにそのとおり。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "うっ!そう言われたら、確かにそのとおり。" timeout 60.0
        assert "うっ!そう言われたら、確かにそのとおり。"
    testcase d_0134:
        description "chapters/1/script-ch1_1.rpy:578 さーあ、白状なさい!この娘にいったい何をしたの!?"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "さーあ、白状なさい!この娘にいったい何をしたの!?" timeout 60.0
        assert "さーあ、白状なさい!この娘にいったい何をしたの!?"
    testcase d_0135:
        description "chapters/1/script-ch1_1.rpy:591 記憶にございません。いや本当に。マジで。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "記憶にございません。いや本当に。マジで。" timeout 60.0
        assert "記憶にございません。いや本当に。マジで。"
    testcase d_0136:
        description "chapters/1/script-ch1_1.rpy:594 ......その言い方が、信用できないっていうのよ。真面目に話す気がないのね。そうなのね"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "......その言い方が、信用できないっていうのよ。真面目に話す気がないのね。そうなのね?" timeout 60.0
        assert "......その言い方が、信用できないっていうのよ。真面目に話す気がないのね。そうなのね?"
    testcase d_0137:
        description "chapters/1/script-ch1_1.rpy:600 いや待て本当、嘘じゃないんだってば。落ち着いてください、ルイズさん。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "いや待て本当、嘘じゃないんだってば。落ち着いてください、ルイズさん。" timeout 60.0
        assert "いや待て本当、嘘じゃないんだってば。落ち着いてください、ルイズさん。"
    testcase d_0138:
        description "chapters/1/script-ch1_1.rpy:603 問答無用ー!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "問答無用ー!" timeout 60.0
        assert "問答無用ー!"
    testcase d_0139:
        description "chapters/1/script-ch1_1.rpy:606 のぉぉぉーっ!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "のぉぉぉーっ!" timeout 60.0
        assert "のぉぉぉーっ!"
    testcase d_0140:
        description "chapters/1/script-ch1_1.rpy:609 はあ、はあ、はあ......。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "はあ、はあ、はあ......。" timeout 60.0
        assert "はあ、はあ、はあ......。"
    testcase d_0141:
        description "chapters/1/script-ch1_1.rpy:612 ......はぁ。おーい、生きてるか相棒。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "......はぁ。おーい、生きてるか相棒。" timeout 60.0
        assert "......はぁ。おーい、生きてるか相棒。"
    testcase d_0142:
        description "chapters/1/script-ch1_1.rpy:616 ......死んでる"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "......死んでる" timeout 60.0
        assert "......死んでる"
    testcase d_0143:
        description "chapters/1/script-ch1_1.rpy:620 まあ、いいわ。元々そのつもりだったわけだし、いったん学院に連れて行きましょ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "まあ、いいわ。元々そのつもりだったわけだし、いったん学院に連れて行きましょ。" timeout 60.0
        assert "まあ、いいわ。元々そのつもりだったわけだし、いったん学院に連れて行きましょ。"
    testcase d_0144:
        description "chapters/1/script-ch1_1.rpy:623 ......お願いします。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "......お願いします。" timeout 60.0
        assert "......お願いします。"
    testcase d_0145:
        description "chapters/1/script-ch1_1.rpy:627 あんたのためじゃないわよ。あんたがこの娘にちょっかい出したら、今度は手加減なしだからね。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "あんたのためじゃないわよ。あんたがこの娘にちょっかい出したら、今度は手加減なしだからね。" timeout 60.0
        assert "あんたのためじゃないわよ。あんたがこの娘にちょっかい出したら、今度は手加減なしだからね。"
    testcase d_0146:
        description "chapters/1/script-ch1_1.rpy:632 だから、誤解だってばよー。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "だから、誤解だってばよー。" timeout 60.0
        assert "だから、誤解だってばよー。"
    testcase d_0147:
        description "chapters/1/script-ch1_1.rpy:637 なにもしてない!この娘は、本当に初めて会ったんだよ!"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "なにもしてない!この娘は、本当に初めて会ったんだよ!" timeout 60.0
        assert "なにもしてない!この娘は、本当に初めて会ったんだよ!"
    testcase d_0148:
        description "chapters/1/script-ch1_1.rpy:641 ......本当に?じゃあなんでそんなに熱心なのよ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "......本当に?じゃあなんでそんなに熱心なのよ。" timeout 60.0
        assert "......本当に?じゃあなんでそんなに熱心なのよ。"
    testcase d_0149:
        description "chapters/1/script-ch1_1.rpy:645 この娘は俺の故郷のクラスメイトに良く似ているんだ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "この娘は俺の故郷のクラスメイトに良く似ているんだ。" timeout 60.0
        assert "この娘は俺の故郷のクラスメイトに良く似ているんだ。"
    testcase d_0150:
        description "chapters/1/script-ch1_1.rpy:647 つまり、だ。誰かの酔狂ないたずらじゃなければ......、"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "つまり、だ。誰かの酔狂ないたずらじゃなければ......、" timeout 60.0
        assert "つまり、だ。誰かの酔狂ないたずらじゃなければ......、"
    testcase d_0151:
        description "chapters/1/script-ch1_1.rpy:651 この娘は俺のいた世界の手がかりを知ってるかもしれないんだ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "この娘は俺のいた世界の手がかりを知ってるかもしれないんだ。" timeout 60.0
        assert "この娘は俺のいた世界の手がかりを知ってるかもしれないんだ。"
    testcase d_0152:
        description "chapters/1/script-ch1_1.rpy:656 あ......。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "あ......。" timeout 60.0
        assert "あ......。"
    testcase d_0153:
        description "chapters/1/script-ch1_1.rpy:663 元の世界に戻る手がかりが、俺は欲しい。あ、もちろん倒れてる人を助けたいっていうのも本当だ"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "元の世界に戻る手がかりが、俺は欲しい。あ、もちろん倒れてる人を助けたいっていうのも本当だけどな。" timeout 60.0
        assert "元の世界に戻る手がかりが、俺は欲しい。あ、もちろん倒れてる人を助けたいっていうのも本当だけどな。"
    testcase d_0154:
        description "chapters/1/script-ch1_1.rpy:666 ......。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0155:
        description "chapters/1/script-ch1_1.rpy:670 正真正銘、本当のことだ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "正真正銘、本当のことだ。" timeout 60.0
        assert "正真正銘、本当のことだ。"
    testcase d_0156:
        description "chapters/1/script-ch1_1.rpy:674 もうっ、分かったわよ!元々そのつもりだったわけだし、いったん学院に連れて行きましょ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "もうっ、分かったわよ!元々そのつもりだったわけだし、いったん学院に連れて行きましょ。" timeout 60.0
        assert "もうっ、分かったわよ!元々そのつもりだったわけだし、いったん学院に連れて行きましょ。"
    testcase d_0157:
        description "chapters/1/script-ch1_1.rpy:677 すまないけど、頼む。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "すまないけど、頼む。" timeout 60.0
        assert "すまないけど、頼む。"
    testcase d_0158:
        description "chapters/1/script-ch1_1.rpy:682 さっきの人達がまた襲ってくるかもしれないし、この娘はわたしの馬に乗せるわ。こっちにつけて"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "さっきの人達がまた襲ってくるかもしれないし、この娘はわたしの馬に乗せるわ。こっちにつけてる荷物そっちに移すわね。" timeout 60.0
        assert "さっきの人達がまた襲ってくるかもしれないし、この娘はわたしの馬に乗せるわ。こっちにつけてる荷物そっちに移すわね。"
    testcase d_0159:
        description "chapters/1/script-ch1_1.rpy:686 ああ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "ああ。" timeout 60.0
        assert "ああ。"
    testcase d_0160:
        description "chapters/1/script-ch1_1.rpy:689 ......はいぃ。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "......はいぃ。" timeout 60.0
        assert "......はいぃ。"
    testcase d_0161:
        description "chapters/1/script-ch1_1.rpy:692 でも、事情が事情だけど、平民を勝手に学院に入れるのって先生達に知られるのもまずいわよね、"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "でも、事情が事情だけど、平民を勝手に学院に入れるのって先生達に知られるのもまずいわよね、多分。" timeout 60.0
        assert "でも、事情が事情だけど、平民を勝手に学院に入れるのって先生達に知られるのもまずいわよね、多分。"
    testcase d_0162:
        description "chapters/1/script-ch1_1.rpy:695 手当ての必要はあるんだけど、どうしたらいいのかしら。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "手当ての必要はあるんだけど、どうしたらいいのかしら。" timeout 60.0
        assert "手当ての必要はあるんだけど、どうしたらいいのかしら。"
    testcase d_0163:
        description "chapters/1/script-ch1_1.rpy:698 それは......、帰ってから考えよう。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "それは......、帰ってから考えよう。" timeout 60.0
        assert "それは......、帰ってから考えよう。"
    testcase d_0164:
        description "chapters/1/script-ch1_1.rpy:701 まったく、なんでわたしがこんなこと......。"
        $ qa_reset_state()
        run Jump("ch1")
        advance until "まったく、なんでわたしがこんなこと......。" timeout 60.0
        assert "まったく、なんでわたしがこんなこと......。"
    testcase d_0165:
        description "chapters/1/script-ch1_10.rpy:5 (ふわああ......。 んー、いい朝だなあ)"
        $ qa_reset_state()
        run Jump("ch1_10")
        advance until "(ふわああ......。 んー、いい朝だなあ)" timeout 60.0
        assert "(ふわああ......。 んー、いい朝だなあ)"
    testcase d_0166:
        description "chapters/1/script-ch1_10.rpy:6 (ルイズも朝の支度を終えて どっか出て行ったし、 うーむ、気持ちの良い朝だ)"
        $ qa_reset_state()
        run Jump("ch1_10")
        advance until "(ルイズも朝の支度を終えて どっか出て行ったし、 うーむ、気持ちの良い朝だ)" timeout 60.0
        assert "(ルイズも朝の支度を終えて どっか出て行ったし、 うーむ、気持ちの良い朝だ)"
    testcase d_0167:
        description "chapters/1/script-ch1_10.rpy:7 (さて......これからどうしよう?)"
        $ qa_reset_state()
        run Jump("ch1_10")
        advance until "(さて......これからどうしよう?)" timeout 60.0
        assert "(さて......これからどうしよう?)"
    testcase d_0168:
        description "chapters/1/script-ch1_10.rpy:47 おーいルイズ、いるかー?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "おーいルイズ、いるかー?" timeout 60.0
        assert "おーいルイズ、いるかー?"
    testcase d_0169:
        description "chapters/1/script-ch1_10.rpy:51 なに?なにか用?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "なに?なにか用?" timeout 60.0
        assert "なに?なにか用?"
    testcase d_0170:
        description "chapters/1/script-ch1_10.rpy:57 え、あ......。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "え、あ......。" timeout 60.0
        assert "え、あ......。"
    testcase d_0171:
        description "chapters/1/script-ch1_10.rpy:60 なに?どうしたのよ。そんなところで固まって。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "なに?どうしたのよ。そんなところで固まって。" timeout 60.0
        assert "なに?どうしたのよ。そんなところで固まって。"
    testcase d_0172:
        description "chapters/1/script-ch1_10.rpy:64 い、いや、なんでもない、ん、だが......。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "い、いや、なんでもない、ん、だが......。" timeout 60.0
        assert "い、いや、なんでもない、ん、だが......。"
    testcase d_0173:
        description "chapters/1/script-ch1_10.rpy:67 (いつも見てる服装と違う。 ルイズの私服なんて初めて見るような 気がする......)"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "(いつも見てる服装と違う。 ルイズの私服なんて初めて見るような 気がする......)" timeout 60.0
        assert "(いつも見てる服装と違う。 ルイズの私服なんて初めて見るような 気がする......)"
    testcase d_0174:
        description "chapters/1/script-ch1_10.rpy:68 (なんだか、服が違うと、 雰囲気からして違って見えるな)"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "(なんだか、服が違うと、 雰囲気からして違って見えるな)" timeout 60.0
        assert "(なんだか、服が違うと、 雰囲気からして違って見えるな)"
    testcase d_0175:
        description "chapters/1/script-ch1_10.rpy:72 ちょっと、サイト!"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "ちょっと、サイト!" timeout 60.0
        assert "ちょっと、サイト!"
    testcase d_0176:
        description "chapters/1/script-ch1_10.rpy:76 え?あ、なに?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "え?あ、なに?" timeout 60.0
        assert "え?あ、なに?"
    testcase d_0177:
        description "chapters/1/script-ch1_10.rpy:79 なに?じゃないわよ。なにか言うことはないの?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "なに?じゃないわよ。なにか言うことはないの?" timeout 60.0
        assert "なに?じゃないわよ。なにか言うことはないの?"
    testcase d_0178:
        description "chapters/1/script-ch1_10.rpy:83 言うことって......。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "言うことって......。" timeout 60.0
        assert "言うことって......。"
    testcase d_0179:
        description "chapters/1/script-ch1_10.rpy:86 もう!"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "もう!" timeout 60.0
        assert "もう!"
    testcase d_0180:
        description "chapters/1/script-ch1_10.rpy:89 使い魔だったら、ご主人様がいつもと違った格好してるって気づいたら、何か意見くらい言いなさ"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "使い魔だったら、ご主人様がいつもと違った格好してるって気づいたら、何か意見くらい言いなさいよね!" timeout 60.0
        assert "使い魔だったら、ご主人様がいつもと違った格好してるって気づいたら、何か意見くらい言いなさいよね!"
    testcase d_0181:
        description "chapters/1/script-ch1_10.rpy:92 意見ねえ。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "意見ねえ。" timeout 60.0
        assert "意見ねえ。"
    testcase d_0182:
        description "chapters/1/script-ch1_10.rpy:97 すっごくきれいだ"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "すっごくきれいだ" timeout 60.0
        assert "すっごくきれいだ"
    testcase d_0183:
        description "chapters/1/script-ch1_10.rpy:101 え?な、なによ急に......。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "え?な、なによ急に......。" timeout 60.0
        assert "え?な、なによ急に......。"
    testcase d_0184:
        description "chapters/1/script-ch1_10.rpy:106 急に意見言えっていうから、思ったとおり、正直に言っただけだぞ。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "急に意見言えっていうから、思ったとおり、正直に言っただけだぞ。" timeout 60.0
        assert "急に意見言えっていうから、思ったとおり、正直に言っただけだぞ。"
    testcase d_0185:
        description "chapters/1/script-ch1_10.rpy:109 しょ、正直に......?そ、そうなの。あ......ありがとう。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "しょ、正直に......?そ、そうなの。あ......ありがとう。" timeout 60.0
        assert "しょ、正直に......?そ、そうなの。あ......ありがとう。"
    testcase d_0186:
        description "chapters/1/script-ch1_10.rpy:112 いや、お礼を言われることじゃないと思うけど。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "いや、お礼を言われることじゃないと思うけど。" timeout 60.0
        assert "いや、お礼を言われることじゃないと思うけど。"
    testcase d_0187:
        description "chapters/1/script-ch1_10.rpy:116 う......、いいのっ!あんたは黙ってなさい!"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "う......、いいのっ!あんたは黙ってなさい!" timeout 60.0
        assert "う......、いいのっ!あんたは黙ってなさい!"
    testcase d_0188:
        description "chapters/1/script-ch1_10.rpy:121 よく分かんねえ"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "よく分かんねえ" timeout 60.0
        assert "よく分かんねえ"
    testcase d_0189:
        description "chapters/1/script-ch1_10.rpy:130 ほら、俺、女の子の服ってよく分かんないから、意見とか感想とか聞かれても、答えようがないん"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "ほら、俺、女の子の服ってよく分かんないから、意見とか感想とか聞かれても、答えようがないんだよな。" timeout 60.0
        assert "ほら、俺、女の子の服ってよく分かんないから、意見とか感想とか聞かれても、答えようがないんだよな。"
    testcase d_0190:
        description "chapters/1/script-ch1_10.rpy:133 な、なにかあるでしょ。可愛いとか、きれいとか、似合ってるとか、そういうのが。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "な、なにかあるでしょ。可愛いとか、きれいとか、似合ってるとか、そういうのが。" timeout 60.0
        assert "な、なにかあるでしょ。可愛いとか、きれいとか、似合ってるとか、そういうのが。"
    testcase d_0191:
        description "chapters/1/script-ch1_10.rpy:137 って言われてもなあ。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "って言われてもなあ。" timeout 60.0
        assert "って言われてもなあ。"
    testcase d_0192:
        description "chapters/1/script-ch1_10.rpy:141 うー......もういいわよ!この鈍感!"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "うー......もういいわよ!この鈍感!" timeout 60.0
        assert "うー......もういいわよ!この鈍感!"
    testcase d_0193:
        description "chapters/1/script-ch1_10.rpy:146 なんだか、ルイズじゃないみたいだ。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "なんだか、ルイズじゃないみたいだ。" timeout 60.0
        assert "なんだか、ルイズじゃないみたいだ。"
    testcase d_0194:
        description "chapters/1/script-ch1_10.rpy:149 なによそれ!わたしがこういう服を着ちゃ、似合わないってこと!?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "なによそれ!わたしがこういう服を着ちゃ、似合わないってこと!?" timeout 60.0
        assert "なによそれ!わたしがこういう服を着ちゃ、似合わないってこと!?"
    testcase d_0195:
        description "chapters/1/script-ch1_10.rpy:152 いや、似合ってると思う。けど、普段そういう格好を全然見慣れてないから......、"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "いや、似合ってると思う。けど、普段そういう格好を全然見慣れてないから......、" timeout 60.0
        assert "いや、似合ってると思う。けど、普段そういう格好を全然見慣れてないから......、"
    testcase d_0196:
        description "chapters/1/script-ch1_10.rpy:156 なんだか同じルイズだって気がしないんだよな。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "なんだか同じルイズだって気がしないんだよな。" timeout 60.0
        assert "なんだか同じルイズだって気がしないんだよな。"
    testcase d_0197:
        description "chapters/1/script-ch1_10.rpy:160 え、ええと......?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "え、ええと......?" timeout 60.0
        assert "え、ええと......?"
    testcase d_0198:
        description "chapters/1/script-ch1_10.rpy:164 つまり、普段のわたしっぽくないって言いたいわけ!?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "つまり、普段のわたしっぽくないって言いたいわけ!?" timeout 60.0
        assert "つまり、普段のわたしっぽくないって言いたいわけ!?"
    testcase d_0199:
        description "chapters/1/script-ch1_10.rpy:167 そう言われてみればそうかもな。単に見慣れてないだけかもしれないけど......。ま、いつ"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "そう言われてみればそうかもな。単に見慣れてないだけかもしれないけど......。ま、いつもの格好が一番かな。" timeout 60.0
        assert "そう言われてみればそうかもな。単に見慣れてないだけかもしれないけど......。ま、いつもの格好が一番かな。"
    testcase d_0200:
        description "chapters/1/script-ch1_10.rpy:170 せっかく、新しい服を見せてあげたのに、そういうことしか言えないの、あんたは!"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "せっかく、新しい服を見せてあげたのに、そういうことしか言えないの、あんたは!" timeout 60.0
        assert "せっかく、新しい服を見せてあげたのに、そういうことしか言えないの、あんたは!"
    testcase d_0201:
        description "chapters/1/script-ch1_10.rpy:174 ......?なに怒ってんだ?"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "......?なに怒ってんだ?" timeout 60.0
        assert "......?なに怒ってんだ?"
    testcase d_0202:
        description "chapters/1/script-ch1_10.rpy:177 知らない!いいから出て行きなさい!"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "知らない!いいから出て行きなさい!" timeout 60.0
        assert "知らない!いいから出て行きなさい!"
    testcase d_0203:
        description "chapters/1/script-ch1_10.rpy:180 あー、うん。"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "あー、うん。" timeout 60.0
        assert "あー、うん。"
    testcase d_0204:
        description "chapters/1/script-ch1_10.rpy:185 (なんか、悪いこと言っちゃったかなぁ......)"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until "(なんか、悪いこと言っちゃったかなぁ......)" timeout 60.0
        assert "(なんか、悪いこと言っちゃったかなぁ......)"
    testcase d_0205:
        description "chapters/1/script-ch1_10.rpy:192 すみません、サイトさん。こんなところまでついて来てもらって。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "すみません、サイトさん。こんなところまでついて来てもらって。" timeout 60.0
        assert "すみません、サイトさん。こんなところまでついて来てもらって。"
    testcase d_0206:
        description "chapters/1/script-ch1_10.rpy:198 ああ、構わないよ。シエスタが仕事で忙しいのに、俺が勝手についてくって言ったんだからさ。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "ああ、構わないよ。シエスタが仕事で忙しいのに、俺が勝手についてくって言ったんだからさ。" timeout 60.0
        assert "ああ、構わないよ。シエスタが仕事で忙しいのに、俺が勝手についてくって言ったんだからさ。"
    testcase d_0207:
        description "chapters/1/script-ch1_10.rpy:202 でも、シエスタはこんな森にいつも1人で来るわけ?"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "でも、シエスタはこんな森にいつも1人で来るわけ?" timeout 60.0
        assert "でも、シエスタはこんな森にいつも1人で来るわけ?"
    testcase d_0208:
        description "chapters/1/script-ch1_10.rpy:205 はい。この辺りなら、学院から近いので、特に危険はありませんから。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "はい。この辺りなら、学院から近いので、特に危険はありませんから。" timeout 60.0
        assert "はい。この辺りなら、学院から近いので、特に危険はありませんから。"
    testcase d_0209:
        description "chapters/1/script-ch1_10.rpy:208 ふーん。でも、シエスタってずっと働きっぱなしなんだな。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "ふーん。でも、シエスタってずっと働きっぱなしなんだな。" timeout 60.0
        assert "ふーん。でも、シエスタってずっと働きっぱなしなんだな。"
    testcase d_0210:
        description "chapters/1/script-ch1_10.rpy:212 それは、お仕事ですから。それに、結構仕事の合間にちゃんと休憩とかしてるんですよ。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "それは、お仕事ですから。それに、結構仕事の合間にちゃんと休憩とかしてるんですよ。" timeout 60.0
        assert "それは、お仕事ですから。それに、結構仕事の合間にちゃんと休憩とかしてるんですよ。"
    testcase d_0211:
        description "chapters/1/script-ch1_10.rpy:215 だから、大丈夫です。それにサイトさんだって、働きづめじゃないですか?"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "だから、大丈夫です。それにサイトさんだって、働きづめじゃないですか?" timeout 60.0
        assert "だから、大丈夫です。それにサイトさんだって、働きづめじゃないですか?"
    testcase d_0212:
        description "chapters/1/script-ch1_10.rpy:219 あー。まぁ、あれは主夫みたいなもんだしな。あまり気にしてないよ。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "あー。まぁ、あれは主夫みたいなもんだしな。あまり気にしてないよ。" timeout 60.0
        assert "あー。まぁ、あれは主夫みたいなもんだしな。あまり気にしてないよ。"
    testcase d_0213:
        description "chapters/1/script-ch1_10.rpy:223 はぁ......。あ、あった。サイトさん、ありましたよ。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "はぁ......。あ、あった。サイトさん、ありましたよ。" timeout 60.0
        assert "はぁ......。あ、あった。サイトさん、ありましたよ。"
    testcase d_0214:
        description "chapters/1/script-ch1_10.rpy:227 へえ、山菜か。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "へえ、山菜か。" timeout 60.0
        assert "へえ、山菜か。"
    testcase d_0215:
        description "chapters/1/script-ch1_10.rpy:230 ええ。季節によって採れる種類は違いますけど、よくこうして山菜を摘みに来るんです。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "ええ。季節によって採れる種類は違いますけど、よくこうして山菜を摘みに来るんです。" timeout 60.0
        assert "ええ。季節によって採れる種類は違いますけど、よくこうして山菜を摘みに来るんです。"
    testcase d_0216:
        description "chapters/1/script-ch1_10.rpy:234 貴族の方々の口には合わないみたいですが、わたし達が食べる料理によく使うんです。料理しだい"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "貴族の方々の口には合わないみたいですが、わたし達が食べる料理によく使うんです。料理しだいでは結構食べられるんですよ。" timeout 60.0
        assert "貴族の方々の口には合わないみたいですが、わたし達が食べる料理によく使うんです。料理しだいでは結構食べられるんですよ。"
    testcase d_0217:
        description "chapters/1/script-ch1_10.rpy:237 へえ......。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "へえ......。" timeout 60.0
        assert "へえ......。"
    testcase d_0218:
        description "chapters/1/script-ch1_10.rpy:243 なんか、感心するな。シエスタっていいお嫁さんになれるね。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "なんか、感心するな。シエスタっていいお嫁さんになれるね。" timeout 60.0
        assert "なんか、感心するな。シエスタっていいお嫁さんになれるね。"
    testcase d_0219:
        description "chapters/1/script-ch1_10.rpy:247 な……！"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0220:
        description "chapters/1/script-ch1_10.rpy:253 ん?どうかした?"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "ん?どうかした?" timeout 60.0
        assert "ん?どうかした?"
    testcase d_0221:
        description "chapters/1/script-ch1_10.rpy:257 え、ええっと......。サ、サイトさん今なんて......。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "え、ええっと......。サ、サイトさん今なんて......。" timeout 60.0
        assert "え、ええっと......。サ、サイトさん今なんて......。"
    testcase d_0222:
        description "chapters/1/script-ch1_10.rpy:260 いいお嫁さんになれるなあって。料理もだけど家事とか上手だし、しっかりしてるし......"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "いいお嫁さんになれるなあって。料理もだけど家事とか上手だし、しっかりしてるし......。" timeout 60.0
        assert "いいお嫁さんになれるなあって。料理もだけど家事とか上手だし、しっかりしてるし......。"
    testcase d_0223:
        description "chapters/1/script-ch1_10.rpy:263 シエスタを奥さんにもらうヤツって絶対、幸せ者だと思うなー。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "シエスタを奥さんにもらうヤツって絶対、幸せ者だと思うなー。" timeout 60.0
        assert "シエスタを奥さんにもらうヤツって絶対、幸せ者だと思うなー。"
    testcase d_0224:
        description "chapters/1/script-ch1_10.rpy:267 そ、そんな......。やだ、サイトさんたら......。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "そ、そんな......。やだ、サイトさんたら......。" timeout 60.0
        assert "そ、そんな......。やだ、サイトさんたら......。"
    testcase d_0225:
        description "chapters/1/script-ch1_10.rpy:271 どうかしたのシエスタ?なんだか顔が赤いよ?"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "どうかしたのシエスタ?なんだか顔が赤いよ?" timeout 60.0
        assert "どうかしたのシエスタ?なんだか顔が赤いよ?"
    testcase d_0226:
        description "chapters/1/script-ch1_10.rpy:274 わ、わたし......、その......。こっ、今度サイトさんにも山菜料理をご馳走します"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "わ、わたし......、その......。こっ、今度サイトさんにも山菜料理をご馳走しますね!" timeout 60.0
        assert "わ、わたし......、その......。こっ、今度サイトさんにも山菜料理をご馳走しますね!"
    testcase d_0227:
        description "chapters/1/script-ch1_10.rpy:278 あ?うん、楽しみにしてるよ。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "あ?うん、楽しみにしてるよ。" timeout 60.0
        assert "あ?うん、楽しみにしてるよ。"
    testcase d_0228:
        description "chapters/1/script-ch1_10.rpy:282 それ、おいしいの?"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "それ、おいしいの?" timeout 60.0
        assert "それ、おいしいの?"
    testcase d_0229:
        description "chapters/1/script-ch1_10.rpy:285 おいしいですよ。ちょうどいいです。今度、ご馳走しますよ。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "おいしいですよ。ちょうどいいです。今度、ご馳走しますよ。" timeout 60.0
        assert "おいしいですよ。ちょうどいいです。今度、ご馳走しますよ。"
    testcase d_0230:
        description "chapters/1/script-ch1_10.rpy:288 え、いいの?"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "え、いいの?" timeout 60.0
        assert "え、いいの?"
    testcase d_0231:
        description "chapters/1/script-ch1_10.rpy:292 はい。サイトさん、わたしの実家の料理を気に入っていただいているようですし。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "はい。サイトさん、わたしの実家の料理を気に入っていただいているようですし。" timeout 60.0
        assert "はい。サイトさん、わたしの実家の料理を気に入っていただいているようですし。"
    testcase d_0232:
        description "chapters/1/script-ch1_10.rpy:296 母さんとかから教わった山菜料理のレパートリー。結構ありますから、いろいろ作れますよ。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "母さんとかから教わった山菜料理のレパートリー。結構ありますから、いろいろ作れますよ。" timeout 60.0
        assert "母さんとかから教わった山菜料理のレパートリー。結構ありますから、いろいろ作れますよ。"
    testcase d_0233:
        description "chapters/1/script-ch1_10.rpy:299 へえ。そりゃあ楽しみだな。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "へえ。そりゃあ楽しみだな。" timeout 60.0
        assert "へえ。そりゃあ楽しみだな。"
    testcase d_0234:
        description "chapters/1/script-ch1_10.rpy:303 シエスタって節約家なんだね。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "シエスタって節約家なんだね。" timeout 60.0
        assert "シエスタって節約家なんだね。"
    testcase d_0235:
        description "chapters/1/script-ch1_10.rpy:308 節約っていうか......。せっかく食べられるのに、なんだかもったいないじゃないですか。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "節約っていうか......。せっかく食べられるのに、なんだかもったいないじゃないですか。" timeout 60.0
        assert "節約っていうか......。せっかく食べられるのに、なんだかもったいないじゃないですか。"
    testcase d_0236:
        description "chapters/1/script-ch1_10.rpy:314 そういうのを節約家って言うと思うけど。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "そういうのを節約家って言うと思うけど。" timeout 60.0
        assert "そういうのを節約家って言うと思うけど。"
    testcase d_0237:
        description "chapters/1/script-ch1_10.rpy:317 そ、そうなんですか。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "そ、そうなんですか。" timeout 60.0
        assert "そ、そうなんですか。"
    testcase d_0238:
        description "chapters/1/script-ch1_10.rpy:321 ああ。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "ああ。" timeout 60.0
        assert "ああ。"
    testcase d_0239:
        description "chapters/1/script-ch1_10.rpy:325 そうですか......。わたしは、これが普通だと思っていました。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "そうですか......。わたしは、これが普通だと思っていました。" timeout 60.0
        assert "そうですか......。わたしは、これが普通だと思っていました。"
    testcase d_0240:
        description "chapters/1/script-ch1_10.rpy:329 さ、どんどん摘んで、たくさん持って帰りましょう!"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "さ、どんどん摘んで、たくさん持って帰りましょう!" timeout 60.0
        assert "さ、どんどん摘んで、たくさん持って帰りましょう!"
    testcase d_0241:
        description "chapters/1/script-ch1_10.rpy:333 分かった。摘んだ山菜は俺が持つから、遠慮しなくていいからな。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "分かった。摘んだ山菜は俺が持つから、遠慮しなくていいからな。" timeout 60.0
        assert "分かった。摘んだ山菜は俺が持つから、遠慮しなくていいからな。"
    testcase d_0242:
        description "chapters/1/script-ch1_10.rpy:337 ありがとうございます。うふふ......。今日は、いっぱい摘んじゃいますね。"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until "ありがとうございます。うふふ......。今日は、いっぱい摘んじゃいますね。" timeout 60.0
        assert "ありがとうございます。うふふ......。今日は、いっぱい摘んじゃいますね。"
    testcase d_0243:
        description "chapters/1/script-ch1_10.rpy:345 よっ、タバサ。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "よっ、タバサ。" timeout 60.0
        assert "よっ、タバサ。"
    testcase d_0244:
        description "chapters/1/script-ch1_10.rpy:349 ......何か用?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......何か用?" timeout 60.0
        assert "......何か用?"
    testcase d_0245:
        description "chapters/1/script-ch1_10.rpy:354 んー、まあ特にはないんだけど、せっかくだし、どこかに出かけないか?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "んー、まあ特にはないんだけど、せっかくだし、どこかに出かけないか?" timeout 60.0
        assert "んー、まあ特にはないんだけど、せっかくだし、どこかに出かけないか?"
    testcase d_0246:
        description "chapters/1/script-ch1_10.rpy:357 ......本を読むのがいい。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......本を読むのがいい。" timeout 60.0
        assert "......本を読むのがいい。"
    testcase d_0247:
        description "chapters/1/script-ch1_10.rpy:360 ああ......そう。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "ああ......そう。" timeout 60.0
        assert "ああ......そう。"
    testcase d_0248:
        description "chapters/1/script-ch1_10.rpy:362 (本はなあ......。 俺、未だにこっちの文字読めないんだよな)"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "(本はなあ......。 俺、未だにこっちの文字読めないんだよな)" timeout 60.0
        assert "(本はなあ......。 俺、未だにこっちの文字読めないんだよな)"
    testcase d_0249:
        description "chapters/1/script-ch1_10.rpy:365 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0250:
        description "chapters/1/script-ch1_10.rpy:367 (って、もう話が終了して、本を読んでるし!)"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "(って、もう話が終了して、本を読んでるし!)" timeout 60.0
        assert "(って、もう話が終了して、本を読んでるし!)"
    testcase d_0251:
        description "chapters/1/script-ch1_10.rpy:370 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0252:
        description "chapters/1/script-ch1_10.rpy:373 ......なあ。何か手伝うことはないか?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......なあ。何か手伝うことはないか?" timeout 60.0
        assert "......なあ。何か手伝うことはないか?"
    testcase d_0253:
        description "chapters/1/script-ch1_10.rpy:376 ......必要なことは、全部魔法でできる。だから、特にない。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......必要なことは、全部魔法でできる。だから、特にない。" timeout 60.0
        assert "......必要なことは、全部魔法でできる。だから、特にない。"
    testcase d_0254:
        description "chapters/1/script-ch1_10.rpy:379 そうなんですか?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "そうなんですか?" timeout 60.0
        assert "そうなんですか?"
    testcase d_0255:
        description "chapters/1/script-ch1_10.rpy:384 ......そう。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......そう。" timeout 60.0
        assert "......そう。"
    testcase d_0256:
        description "chapters/1/script-ch1_10.rpy:386 (と言ってもなあ。 このまま帰ったら、なんだか馬鹿みたいだし)"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "(と言ってもなあ。 このまま帰ったら、なんだか馬鹿みたいだし)" timeout 60.0
        assert "(と言ってもなあ。 このまま帰ったら、なんだか馬鹿みたいだし)"
    testcase d_0257:
        description "chapters/1/script-ch1_10.rpy:389 あ、そうだ。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "あ、そうだ。" timeout 60.0
        assert "あ、そうだ。"
    testcase d_0258:
        description "chapters/1/script-ch1_10.rpy:394 本をめくってあげようか?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "本をめくってあげようか?" timeout 60.0
        assert "本をめくってあげようか?"
    testcase d_0259:
        description "chapters/1/script-ch1_10.rpy:397 ......いい。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......いい。" timeout 60.0
        assert "......いい。"
    testcase d_0260:
        description "chapters/1/script-ch1_10.rpy:400 遠慮するなよ。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "遠慮するなよ。" timeout 60.0
        assert "遠慮するなよ。"
    testcase d_0261:
        description "chapters/1/script-ch1_10.rpy:405 ......わたしの読書速度に合わせてページをめくることが、できると思えない。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......わたしの読書速度に合わせてページをめくることが、できると思えない。" timeout 60.0
        assert "......わたしの読書速度に合わせてページをめくることが、できると思えない。"
    testcase d_0262:
        description "chapters/1/script-ch1_10.rpy:408 む。そう言われると、確かに自信がない。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "む。そう言われると、確かに自信がない。" timeout 60.0
        assert "む。そう言われると、確かに自信がない。"
    testcase d_0263:
        description "chapters/1/script-ch1_10.rpy:411 じゃあ、タバサのペースを掴むために観察でもするか。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "じゃあ、タバサのペースを掴むために観察でもするか。" timeout 60.0
        assert "じゃあ、タバサのペースを掴むために観察でもするか。"
    testcase d_0264:
        description "chapters/1/script-ch1_10.rpy:415 ......そう。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......そう。" timeout 60.0
        assert "......そう。"
    testcase d_0265:
        description "chapters/1/script-ch1_10.rpy:419 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0266:
        description "chapters/1/script-ch1_10.rpy:422 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0267:
        description "chapters/1/script-ch1_10.rpy:424 (ふむ。 よく分からんが、結構速いペースで 本を読んでるんだな)"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "(ふむ。 よく分からんが、結構速いペースで 本を読んでるんだな)" timeout 60.0
        assert "(ふむ。 よく分からんが、結構速いペースで 本を読んでるんだな)"
    testcase d_0268:
        description "chapters/1/script-ch1_10.rpy:427 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0269:
        description "chapters/1/script-ch1_10.rpy:430 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0270:
        description "chapters/1/script-ch1_10.rpy:433 そう言えば、これなんの本なんだ?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "そう言えば、これなんの本なんだ?" timeout 60.0
        assert "そう言えば、これなんの本なんだ?"
    testcase d_0271:
        description "chapters/1/script-ch1_10.rpy:436 ......魔法書。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......魔法書。" timeout 60.0
        assert "......魔法書。"
    testcase d_0272:
        description "chapters/1/script-ch1_10.rpy:439 そうか。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "そうか。" timeout 60.0
        assert "そうか。"
    testcase d_0273:
        description "chapters/1/script-ch1_10.rpy:442 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0274:
        description "chapters/1/script-ch1_10.rpy:444 (なんか、こうして本を読んでるタバサを 見てるだけってのもアリのような気は するなあ)"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "(なんか、こうして本を読んでるタバサを 見てるだけってのもアリのような気は するなあ)" timeout 60.0
        assert "(なんか、こうして本を読んでるタバサを 見てるだけってのもアリのような気は するなあ)"
    testcase d_0275:
        description "chapters/1/script-ch1_10.rpy:447 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0276:
        description "chapters/1/script-ch1_10.rpy:451 肩を揉んであげよう。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "肩を揉んであげよう。" timeout 60.0
        assert "肩を揉んであげよう。"
    testcase d_0277:
        description "chapters/1/script-ch1_10.rpy:454 ......いい。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......いい。" timeout 60.0
        assert "......いい。"
    testcase d_0278:
        description "chapters/1/script-ch1_10.rpy:457 遠慮するなって。読書の邪魔はしないからさ。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "遠慮するなって。読書の邪魔はしないからさ。" timeout 60.0
        assert "遠慮するなって。読書の邪魔はしないからさ。"
    testcase d_0279:
        description "chapters/1/script-ch1_10.rpy:459 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0280:
        description "chapters/1/script-ch1_10.rpy:463 よっと。とりあえず、このへんかなーっと。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "よっと。とりあえず、このへんかなーっと。" timeout 60.0
        assert "よっと。とりあえず、このへんかなーっと。"
    testcase d_0281:
        description "chapters/1/script-ch1_10.rpy:465 (もみもみもみ......)"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "(もみもみもみ......)" timeout 60.0
        assert "(もみもみもみ......)"
    testcase d_0282:
        description "chapters/1/script-ch1_10.rpy:468 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0283:
        description "chapters/1/script-ch1_10.rpy:471 うわ、お客さん結構凝ってますね!普段の姿勢、あまり良くないとか?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "うわ、お客さん結構凝ってますね!普段の姿勢、あまり良くないとか?" timeout 60.0
        assert "うわ、お客さん結構凝ってますね!普段の姿勢、あまり良くないとか?"
    testcase d_0284:
        description "chapters/1/script-ch1_10.rpy:474 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0285:
        description "chapters/1/script-ch1_10.rpy:476 (もみもみもみもみ......)"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "(もみもみもみもみ......)" timeout 60.0
        assert "(もみもみもみもみ......)"
    testcase d_0286:
        description "chapters/1/script-ch1_10.rpy:479 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0287:
        description "chapters/1/script-ch1_10.rpy:482 ふむ、このへんかな......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "ふむ、このへんかな......。" timeout 60.0
        assert "ふむ、このへんかな......。"
    testcase d_0288:
        description "chapters/1/script-ch1_10.rpy:485 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0289:
        description "chapters/1/script-ch1_10.rpy:487 (もみもみもみもみもみ......)"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "(もみもみもみもみもみ......)" timeout 60.0
        assert "(もみもみもみもみもみ......)"
    testcase d_0290:
        description "chapters/1/script-ch1_10.rpy:491 ......もう少し上。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......もう少し上。" timeout 60.0
        assert "......もう少し上。"
    testcase d_0291:
        description "chapters/1/script-ch1_10.rpy:496 へ?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0292:
        description "chapters/1/script-ch1_10.rpy:499 ああ、もう少し上ね。了解。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "ああ、もう少し上ね。了解。" timeout 60.0
        assert "ああ、もう少し上ね。了解。"
    testcase d_0293:
        description "chapters/1/script-ch1_10.rpy:501 (もみもみもみもみもみもみ......)"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "(もみもみもみもみもみもみ......)" timeout 60.0
        assert "(もみもみもみもみもみもみ......)"
    testcase d_0294:
        description "chapters/1/script-ch1_10.rpy:505 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0295:
        description "chapters/1/script-ch1_10.rpy:508 こんな感じ?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "こんな感じ?" timeout 60.0
        assert "こんな感じ?"
    testcase d_0296:
        description "chapters/1/script-ch1_10.rpy:511 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0297:
        description "chapters/1/script-ch1_10.rpy:517 抱っこしてあげようか?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "抱っこしてあげようか?" timeout 60.0
        assert "抱っこしてあげようか?"
    testcase d_0298:
        description "chapters/1/script-ch1_10.rpy:520 ......いい。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......いい。" timeout 60.0
        assert "......いい。"
    testcase d_0299:
        description "chapters/1/script-ch1_10.rpy:525 遠慮するなよ。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "遠慮するなよ。" timeout 60.0
        assert "遠慮するなよ。"
    testcase d_0300:
        description "chapters/1/script-ch1_10.rpy:528 ......遠慮してない。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......遠慮してない。" timeout 60.0
        assert "......遠慮してない。"
    testcase d_0301:
        description "chapters/1/script-ch1_10.rpy:531 どれ!よいしょ。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "どれ!よいしょ。" timeout 60.0
        assert "どれ!よいしょ。"
    testcase d_0302:
        description "chapters/1/script-ch1_10.rpy:534 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0303:
        description "chapters/1/script-ch1_10.rpy:537 どうだ?"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "どうだ?" timeout 60.0
        assert "どうだ?"
    testcase d_0304:
        description "chapters/1/script-ch1_10.rpy:540 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0305:
        description "chapters/1/script-ch1_10.rpy:542 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0306:
        description "chapters/1/script-ch1_10.rpy:545 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0307:
        description "chapters/1/script-ch1_10.rpy:547 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0308:
        description "chapters/1/script-ch1_10.rpy:550 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0309:
        description "chapters/1/script-ch1_10.rpy:552 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0310:
        description "chapters/1/script-ch1_10.rpy:555 ......読みづらい。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......読みづらい。" timeout 60.0
        assert "......読みづらい。"
    testcase d_0311:
        description "chapters/1/script-ch1_10.rpy:558 そうか。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "そうか。" timeout 60.0
        assert "そうか。"
    testcase d_0312:
        description "chapters/1/script-ch1_10.rpy:561 ......おろして。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......おろして。" timeout 60.0
        assert "......おろして。"
    testcase d_0313:
        description "chapters/1/script-ch1_10.rpy:564 はい。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0314:
        description "chapters/1/script-ch1_10.rpy:569 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0315:
        description "chapters/1/script-ch1_10.rpy:572 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0316:
        description "chapters/1/script-ch1_10.rpy:573 (結局タバサの本を読んでる姿を 見るだけで終わっちまったな。 まぁ、こんな日もあるか)"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until "(結局タバサの本を読んでる姿を 見るだけで終わっちまったな。 まぁ、こんな日もあるか)" timeout 60.0
        assert "(結局タバサの本を読んでる姿を 見るだけで終わっちまったな。 まぁ、こんな日もあるか)"
    testcase d_0317:
        description "chapters/1/script-ch1_10.rpy:579 おーいキュルケ、いるかー?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "おーいキュルケ、いるかー?" timeout 60.0
        assert "おーいキュルケ、いるかー?"
    testcase d_0318:
        description "chapters/1/script-ch1_10.rpy:583 あら、ダーリンじゃない。なあに?デートのお誘い?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あら、ダーリンじゃない。なあに?デートのお誘い?" timeout 60.0
        assert "あら、ダーリンじゃない。なあに?デートのお誘い?"
    testcase d_0319:
        description "chapters/1/script-ch1_10.rpy:588 あー、違うけど、そんな感じ。街にでも一緒にどうかなぁって。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あー、違うけど、そんな感じ。街にでも一緒にどうかなぁって。" timeout 60.0
        assert "あー、違うけど、そんな感じ。街にでも一緒にどうかなぁって。"
    testcase d_0320:
        description "chapters/1/script-ch1_10.rpy:592 もう、煮え切らないダーリンも素敵。分かったわ!今すぐでかけましょう!"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "もう、煮え切らないダーリンも素敵。分かったわ!今すぐでかけましょう!" timeout 60.0
        assert "もう、煮え切らないダーリンも素敵。分かったわ!今すぐでかけましょう!"
    testcase d_0321:
        description "chapters/1/script-ch1_10.rpy:596 あ、ちょっと!そんなに引っぱらないで......。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あ、ちょっと!そんなに引っぱらないで......。" timeout 60.0
        assert "あ、ちょっと!そんなに引っぱらないで......。"
    testcase d_0322:
        description "chapters/1/script-ch1_10.rpy:602 それじゃあどこに行こうかしら?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "それじゃあどこに行こうかしら?" timeout 60.0
        assert "それじゃあどこに行こうかしら?"
    testcase d_0323:
        description "chapters/1/script-ch1_10.rpy:605 どこって言われても......。考えたら俺、まだ街の店とかよく分かんないんだよな。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "どこって言われても......。考えたら俺、まだ街の店とかよく分かんないんだよな。" timeout 60.0
        assert "どこって言われても......。考えたら俺、まだ街の店とかよく分かんないんだよな。"
    testcase d_0324:
        description "chapters/1/script-ch1_10.rpy:608 あら、そうなの?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あら、そうなの?" timeout 60.0
        assert "あら、そうなの?"
    testcase d_0325:
        description "chapters/1/script-ch1_10.rpy:611 うん。街に出るのって、休日にルイズの買い出しに付き合わされるときくらいかな?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "うん。街に出るのって、休日にルイズの買い出しに付き合わされるときくらいかな?" timeout 60.0
        assert "うん。街に出るのって、休日にルイズの買い出しに付き合わされるときくらいかな?"
    testcase d_0326:
        description "chapters/1/script-ch1_10.rpy:614 あらら、それは可哀相な話ねえ。じゃ、今日はあたしが案内してあげよっかな。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あらら、それは可哀相な話ねえ。じゃ、今日はあたしが案内してあげよっかな。" timeout 60.0
        assert "あらら、それは可哀相な話ねえ。じゃ、今日はあたしが案内してあげよっかな。"
    testcase d_0327:
        description "chapters/1/script-ch1_10.rpy:617 おっ、そこのお姉さん、きれいだね。どう、俺とそこの茶房で......。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "おっ、そこのお姉さん、きれいだね。どう、俺とそこの茶房で......。" timeout 60.0
        assert "おっ、そこのお姉さん、きれいだね。どう、俺とそこの茶房で......。"
    testcase d_0328:
        description "chapters/1/script-ch1_10.rpy:620 残念。今日は連れがいるのよ。また今度ね。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "残念。今日は連れがいるのよ。また今度ね。" timeout 60.0
        assert "残念。今日は連れがいるのよ。また今度ね。"
    testcase d_0329:
        description "chapters/1/script-ch1_10.rpy:623 え......あ、ちょっと......。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "え......あ、ちょっと......。" timeout 60.0
        assert "え......あ、ちょっと......。"
    testcase d_0330:
        description "chapters/1/script-ch1_10.rpy:626 行きましょ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "行きましょ。" timeout 60.0
        assert "行きましょ。"
    testcase d_0331:
        description "chapters/1/script-ch1_10.rpy:629 あ、ああ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あ、ああ。" timeout 60.0
        assert "あ、ああ。"
    testcase d_0332:
        description "chapters/1/script-ch1_10.rpy:635 ほら、この辺の露店は、結構いいアクセサリーを扱ってるのよ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "ほら、この辺の露店は、結構いいアクセサリーを扱ってるのよ。" timeout 60.0
        assert "ほら、この辺の露店は、結構いいアクセサリーを扱ってるのよ。"
    testcase d_0333:
        description "chapters/1/script-ch1_10.rpy:638 へえ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "へえ。" timeout 60.0
        assert "へえ。"
    testcase d_0334:
        description "chapters/1/script-ch1_10.rpy:640 (さすがにその分、高そうだな......。 俺の手持ちじゃ手が出ないよ)"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "(さすがにその分、高そうだな......。 俺の手持ちじゃ手が出ないよ)" timeout 60.0
        assert "(さすがにその分、高そうだな......。 俺の手持ちじゃ手が出ないよ)"
    testcase d_0335:
        description "chapters/1/script-ch1_10.rpy:643 おお、そこのお嬢さん。私の指輪が、あなたと共にいたいと囁いておりますよ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "おお、そこのお嬢さん。私の指輪が、あなたと共にいたいと囁いておりますよ。" timeout 60.0
        assert "おお、そこのお嬢さん。私の指輪が、あなたと共にいたいと囁いておりますよ。"
    testcase d_0336:
        description "chapters/1/script-ch1_10.rpy:646 あら、それは光栄ね。次に巡り会えたとき、ご一緒できたらいいわね。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あら、それは光栄ね。次に巡り会えたとき、ご一緒できたらいいわね。" timeout 60.0
        assert "あら、それは光栄ね。次に巡り会えたとき、ご一緒できたらいいわね。"
    testcase d_0337:
        description "chapters/1/script-ch1_10.rpy:649 おお、なんとつれない......。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "おお、なんとつれない......。" timeout 60.0
        assert "おお、なんとつれない......。"
    testcase d_0338:
        description "chapters/1/script-ch1_10.rpy:652 行きましょ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "行きましょ。" timeout 60.0
        assert "行きましょ。"
    testcase d_0339:
        description "chapters/1/script-ch1_10.rpy:656 あ、ああ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あ、ああ。" timeout 60.0
        assert "あ、ああ。"
    testcase d_0340:
        description "chapters/1/script-ch1_10.rpy:662 あっちは酒場、この辺の店は昼の間は普通の飲み物を出すの。結構いい感じのところもあるわ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あっちは酒場、この辺の店は昼の間は普通の飲み物を出すの。結構いい感じのところもあるわ。" timeout 60.0
        assert "あっちは酒場、この辺の店は昼の間は普通の飲み物を出すの。結構いい感じのところもあるわ。"
    testcase d_0341:
        description "chapters/1/script-ch1_10.rpy:665 へえ。喫茶店みたいなもんか。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "へえ。喫茶店みたいなもんか。" timeout 60.0
        assert "へえ。喫茶店みたいなもんか。"
    testcase d_0342:
        description "chapters/1/script-ch1_10.rpy:668 よ、べっぴんさんだねい。どうだい、俺とあそこで一杯やるってなあ。お姉ちゃん、おごるぜ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "よ、べっぴんさんだねい。どうだい、俺とあそこで一杯やるってなあ。お姉ちゃん、おごるぜ。" timeout 60.0
        assert "よ、べっぴんさんだねい。どうだい、俺とあそこで一杯やるってなあ。お姉ちゃん、おごるぜ。"
    testcase d_0343:
        description "chapters/1/script-ch1_10.rpy:671 あら、ありがとう。でも、日の高いうちはお酒は控えてるの。じゃあね。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あら、ありがとう。でも、日の高いうちはお酒は控えてるの。じゃあね。" timeout 60.0
        assert "あら、ありがとう。でも、日の高いうちはお酒は控えてるの。じゃあね。"
    testcase d_0344:
        description "chapters/1/script-ch1_10.rpy:674 お、おい......。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "お、おい......。" timeout 60.0
        assert "お、おい......。"
    testcase d_0345:
        description "chapters/1/script-ch1_10.rpy:677 行きましょ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "行きましょ。" timeout 60.0
        assert "行きましょ。"
    testcase d_0346:
        description "chapters/1/script-ch1_10.rpy:681 あ、ああ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あ、ああ。" timeout 60.0
        assert "あ、ああ。"
    testcase d_0347:
        description "chapters/1/script-ch1_10.rpy:687 改めて言うのもなんだけど、キュルケってもてるよな。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "改めて言うのもなんだけど、キュルケってもてるよな。" timeout 60.0
        assert "改めて言うのもなんだけど、キュルケってもてるよな。"
    testcase d_0348:
        description "chapters/1/script-ch1_10.rpy:690 ふふ、褒め言葉ととっておくわね。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "ふふ、褒め言葉ととっておくわね。" timeout 60.0
        assert "ふふ、褒め言葉ととっておくわね。"
    testcase d_0349:
        description "chapters/1/script-ch1_10.rpy:693 ちょっと聞きたいんだけど......。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "ちょっと聞きたいんだけど......。" timeout 60.0
        assert "ちょっと聞きたいんだけど......。"
    testcase d_0350:
        description "chapters/1/script-ch1_10.rpy:698 キュルケはどんな男性が好みなんだ?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "キュルケはどんな男性が好みなんだ?" timeout 60.0
        assert "キュルケはどんな男性が好みなんだ?"
    testcase d_0351:
        description "chapters/1/script-ch1_10.rpy:702 あら、ダーリン。やっと、あたしを落とす気になったの?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あら、ダーリン。やっと、あたしを落とす気になったの?" timeout 60.0
        assert "あら、ダーリン。やっと、あたしを落とす気になったの?"
    testcase d_0352:
        description "chapters/1/script-ch1_10.rpy:706 い、いや、別にそういうわけじゃ......、ないんだけど、ちょっと気になったもんで。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "い、いや、別にそういうわけじゃ......、ないんだけど、ちょっと気になったもんで。" timeout 60.0
        assert "い、いや、別にそういうわけじゃ......、ないんだけど、ちょっと気になったもんで。"
    testcase d_0353:
        description "chapters/1/script-ch1_10.rpy:710 なんだ、残念。でも、まあ教えてあげてもいいか。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "なんだ、残念。でも、まあ教えてあげてもいいか。" timeout 60.0
        assert "なんだ、残念。でも、まあ教えてあげてもいいか。"
    testcase d_0354:
        description "chapters/1/script-ch1_10.rpy:714 特別にどんなタイプ......、って決まってるわけじゃないわね。しいてあげるなら、たった"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "特別にどんなタイプ......、って決まってるわけじゃないわね。しいてあげるなら、たったひとつ。" timeout 60.0
        assert "特別にどんなタイプ......、って決まってるわけじゃないわね。しいてあげるなら、たったひとつ。"
    testcase d_0355:
        description "chapters/1/script-ch1_10.rpy:718 ひとつ?どんな?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "ひとつ?どんな?" timeout 60.0
        assert "ひとつ?どんな?"
    testcase d_0356:
        description "chapters/1/script-ch1_10.rpy:722 あたしを惚れさせる男。それくらいじゃないと、興味がないのよねー。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あたしを惚れさせる男。それくらいじゃないと、興味がないのよねー。" timeout 60.0
        assert "あたしを惚れさせる男。それくらいじゃないと、興味がないのよねー。"
    testcase d_0357:
        description "chapters/1/script-ch1_10.rpy:725 そ、そうか。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "そ、そうか。" timeout 60.0
        assert "そ、そうか。"
    testcase d_0358:
        description "chapters/1/script-ch1_10.rpy:731 俺のこと、どう思ってる？"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "俺のこと、どう思ってる？" timeout 60.0
        assert "俺のこと、どう思ってる？"
    testcase d_0359:
        description "chapters/1/script-ch1_10.rpy:735 あら、気になる?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あら、気になる?" timeout 60.0
        assert "あら、気になる?"
    testcase d_0360:
        description "chapters/1/script-ch1_10.rpy:740 んー、まあな。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "んー、まあな。" timeout 60.0
        assert "んー、まあな。"
    testcase d_0361:
        description "chapters/1/script-ch1_10.rpy:744 そうね、好きよ。大好きね。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "そうね、好きよ。大好きね。" timeout 60.0
        assert "そうね、好きよ。大好きね。"
    testcase d_0362:
        description "chapters/1/script-ch1_10.rpy:748 本気?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "本気?" timeout 60.0
        assert "本気?"
    testcase d_0363:
        description "chapters/1/script-ch1_10.rpy:752 やあねえ、あたしはいつでも本気よ?もちろん、ダーリンの気持ち次第だけどね。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "やあねえ、あたしはいつでも本気よ?もちろん、ダーリンの気持ち次第だけどね。" timeout 60.0
        assert "やあねえ、あたしはいつでも本気よ?もちろん、ダーリンの気持ち次第だけどね。"
    testcase d_0364:
        description "chapters/1/script-ch1_10.rpy:758 キュルケは、本気で人を好きになったことはある?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "キュルケは、本気で人を好きになったことはある?" timeout 60.0
        assert "キュルケは、本気で人を好きになったことはある?"
    testcase d_0365:
        description "chapters/1/script-ch1_10.rpy:762 なに、それ。あたしが本気で惚れたりしないと思ってるの?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "なに、それ。あたしが本気で惚れたりしないと思ってるの?" timeout 60.0
        assert "なに、それ。あたしが本気で惚れたりしないと思ってるの?"
    testcase d_0366:
        description "chapters/1/script-ch1_10.rpy:768 あ、いや、聞き方が悪かったな。ごめん。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あ、いや、聞き方が悪かったな。ごめん。" timeout 60.0
        assert "あ、いや、聞き方が悪かったな。ごめん。"
    testcase d_0367:
        description "chapters/1/script-ch1_10.rpy:772 好きだと言ってくる殿方の相手をしてるときは、いつも本気よ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "好きだと言ってくる殿方の相手をしてるときは、いつも本気よ。" timeout 60.0
        assert "好きだと言ってくる殿方の相手をしてるときは、いつも本気よ。"
    testcase d_0368:
        description "chapters/1/script-ch1_10.rpy:776 でも、さっきみたいに相手にしないでスルーしたりもするわけだろ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "でも、さっきみたいに相手にしないでスルーしたりもするわけだろ。" timeout 60.0
        assert "でも、さっきみたいに相手にしないでスルーしたりもするわけだろ。"
    testcase d_0369:
        description "chapters/1/script-ch1_10.rpy:779 そりゃあね。あたしが惚れるくらいの男でなければ、はなから相手になんてならないわ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "そりゃあね。あたしが惚れるくらいの男でなければ、はなから相手になんてならないわ。" timeout 60.0
        assert "そりゃあね。あたしが惚れるくらいの男でなければ、はなから相手になんてならないわ。"
    testcase d_0370:
        description "chapters/1/script-ch1_10.rpy:782 そういうもん?"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "そういうもん?" timeout 60.0
        assert "そういうもん?"
    testcase d_0371:
        description "chapters/1/script-ch1_10.rpy:785 そういうものよ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "そういうものよ。" timeout 60.0
        assert "そういうものよ。"
    testcase d_0372:
        description "chapters/1/script-ch1_10.rpy:791 それより、今度はあっちの店に行ってみましょ。割といい感じの洋服屋があるのよ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "それより、今度はあっちの店に行ってみましょ。割といい感じの洋服屋があるのよ。" timeout 60.0
        assert "それより、今度はあっちの店に行ってみましょ。割といい感じの洋服屋があるのよ。"
    testcase d_0373:
        description "chapters/1/script-ch1_10.rpy:795 あ、キュルケ。ちょっと、待ってくれよ。"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until "あ、キュルケ。ちょっと、待ってくれよ。" timeout 60.0
        assert "あ、キュルケ。ちょっと、待ってくれよ。"
    testcase d_0374:
        description "chapters/1/script-ch1_10.rpy:803 そうだな、春奈を誘おうっか......。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "そうだな、春奈を誘おうっか......。" timeout 60.0
        assert "そうだな、春奈を誘おうっか......。"
    testcase d_0375:
        description "chapters/1/script-ch1_10.rpy:806 っていっても、昼の間は人目があるから、外を出歩けないか。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "っていっても、昼の間は人目があるから、外を出歩けないか。" timeout 60.0
        assert "っていっても、昼の間は人目があるから、外を出歩けないか。"
    testcase d_0376:
        description "chapters/1/script-ch1_10.rpy:810 ちょっとサイト!何をぼんやりしてるの?部屋の掃除がまだ終わってないでしょ?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "ちょっとサイト!何をぼんやりしてるの?部屋の掃除がまだ終わってないでしょ?" timeout 60.0
        assert "ちょっとサイト!何をぼんやりしてるの?部屋の掃除がまだ終わってないでしょ?"
    testcase d_0377:
        description "chapters/1/script-ch1_10.rpy:814 ええっ!俺、これから用事が......。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "ええっ!俺、これから用事が......。" timeout 60.0
        assert "ええっ!俺、これから用事が......。"
    testcase d_0378:
        description "chapters/1/script-ch1_10.rpy:817 つべこべ言わずに、さっさと来る!"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "つべこべ言わずに、さっさと来る!" timeout 60.0
        assert "つべこべ言わずに、さっさと来る!"
    testcase d_0379:
        description "chapters/1/script-ch1_10.rpy:820 えええっ!ちょっと待って、うわっ!"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "えええっ!ちょっと待って、うわっ!" timeout 60.0
        assert "えええっ!ちょっと待って、うわっ!"
    testcase d_0380:
        description "chapters/1/script-ch1_10.rpy:826 ぜい、ぜい、ぜい......。やれやれ、ひどい目にあった。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "ぜい、ぜい、ぜい......。やれやれ、ひどい目にあった。" timeout 60.0
        assert "ぜい、ぜい、ぜい......。やれやれ、ひどい目にあった。"
    testcase d_0381:
        description "chapters/1/script-ch1_10.rpy:829 ルイズのやつ、休みの日まで俺をこき使うことはないだろ。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "ルイズのやつ、休みの日まで俺をこき使うことはないだろ。" timeout 60.0
        assert "ルイズのやつ、休みの日まで俺をこき使うことはないだろ。"
    testcase d_0382:
        description "chapters/1/script-ch1_10.rpy:832 あっ、春奈。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "あっ、春奈。" timeout 60.0
        assert "あっ、春奈。"
    testcase d_0383:
        description "chapters/1/script-ch1_10.rpy:836 ふう......。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "ふう......。" timeout 60.0
        assert "ふう......。"
    testcase d_0384:
        description "chapters/1/script-ch1_10.rpy:839 (ここにいたのか)"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "(ここにいたのか)" timeout 60.0
        assert "(ここにいたのか)"
    testcase d_0385:
        description "chapters/1/script-ch1_10.rpy:843 あ......平賀くん。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "あ......平賀くん。" timeout 60.0
        assert "あ......平賀くん。"
    testcase d_0386:
        description "chapters/1/script-ch1_10.rpy:848 ここにいると、なにも知らない学院の生徒達にばれちまうだろ?早く、部屋に戻ろうぜ。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "ここにいると、なにも知らない学院の生徒達にばれちまうだろ?早く、部屋に戻ろうぜ。" timeout 60.0
        assert "ここにいると、なにも知らない学院の生徒達にばれちまうだろ?早く、部屋に戻ろうぜ。"
    testcase d_0387:
        description "chapters/1/script-ch1_10.rpy:851 それにまだ体調が戻ってないんだろ?風邪をひいちまうぞ?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "それにまだ体調が戻ってないんだろ?風邪をひいちまうぞ?" timeout 60.0
        assert "それにまだ体調が戻ってないんだろ?風邪をひいちまうぞ?"
    testcase d_0388:
        description "chapters/1/script-ch1_10.rpy:855 ねえ、平賀くん。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "ねえ、平賀くん。" timeout 60.0
        assert "ねえ、平賀くん。"
    testcase d_0389:
        description "chapters/1/script-ch1_10.rpy:858 ん?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "ん?" timeout 60.0
        assert "ん?"
    testcase d_0390:
        description "chapters/1/script-ch1_10.rpy:861 私が何をしてたか、分かる?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "私が何をしてたか、分かる?" timeout 60.0
        assert "私が何をしてたか、分かる?"
    testcase d_0391:
        description "chapters/1/script-ch1_10.rpy:864 それは......。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "それは......。" timeout 60.0
        assert "それは......。"
    testcase d_0392:
        description "chapters/1/script-ch1_10.rpy:869 外を歩いてた。......とか?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "外を歩いてた。......とか?" timeout 60.0
        assert "外を歩いてた。......とか?"
    testcase d_0393:
        description "chapters/1/script-ch1_10.rpy:872 そうだね......。外れじゃない......。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "そうだね......。外れじゃない......。" timeout 60.0
        assert "そうだね......。外れじゃない......。"
    testcase d_0394:
        description "chapters/1/script-ch1_10.rpy:877 あのね、空を見てたの。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "あのね、空を見てたの。" timeout 60.0
        assert "あのね、空を見てたの。"
    testcase d_0395:
        description "chapters/1/script-ch1_10.rpy:881 空?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "空?" timeout 60.0
        assert "空?"
    testcase d_0396:
        description "chapters/1/script-ch1_10.rpy:885 分からない"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "分からない" timeout 60.0
        assert "分からない"
    testcase d_0397:
        description "chapters/1/script-ch1_10.rpy:890 そう、分からないんだ。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "そう、分からないんだ。" timeout 60.0
        assert "そう、分からないんだ。"
    testcase d_0398:
        description "chapters/1/script-ch1_10.rpy:895 あのね、空を見てたの。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "あのね、空を見てたの。" timeout 60.0
        assert "あのね、空を見てたの。"
    testcase d_0399:
        description "chapters/1/script-ch1_10.rpy:899 空?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "空?" timeout 60.0
        assert "空?"
    testcase d_0400:
        description "chapters/1/script-ch1_10.rpy:903 そう。夜空の月を見てたんだ。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "そう。夜空の月を見てたんだ。" timeout 60.0
        assert "そう。夜空の月を見てたんだ。"
    testcase d_0401:
        description "chapters/1/script-ch1_10.rpy:907 夜空を見てた"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "夜空を見てた" timeout 60.0
        assert "夜空を見てた"
    testcase d_0402:
        description "chapters/1/script-ch1_10.rpy:911 すごい、平賀くんなんで分かったの？"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "すごい、平賀くんなんで分かったの？" timeout 60.0
        assert "すごい、平賀くんなんで分かったの？"
    testcase d_0403:
        description "chapters/1/script-ch1_10.rpy:916 ちょっと、な。俺も、この世界に来た時、毎日そうだったから。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "ちょっと、な。俺も、この世界に来た時、毎日そうだったから。" timeout 60.0
        assert "ちょっと、な。俺も、この世界に来た時、毎日そうだったから。"
    testcase d_0404:
        description "chapters/1/script-ch1_10.rpy:919 ああ......そう。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "ああ......そう。" timeout 60.0
        assert "ああ......そう。"
    testcase d_0405:
        description "chapters/1/script-ch1_10.rpy:924 ねえ、平賀くん。この世界には月が2つあるんだね。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "ねえ、平賀くん。この世界には月が2つあるんだね。" timeout 60.0
        assert "ねえ、平賀くん。この世界には月が2つあるんだね。"
    testcase d_0406:
        description "chapters/1/script-ch1_10.rpy:927 ......ああ。そうだな。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "......ああ。そうだな。" timeout 60.0
        assert "......ああ。そうだな。"
    testcase d_0407:
        description "chapters/1/script-ch1_10.rpy:930 月を見て、それを知ったとき思ったの。ああ、本当にここは地球じゃないんだ、別の世界なんだ、"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "月を見て、それを知ったとき思ったの。ああ、本当にここは地球じゃないんだ、別の世界なんだ、って。" timeout 60.0
        assert "月を見て、それを知ったとき思ったの。ああ、本当にここは地球じゃないんだ、別の世界なんだ、って。"
    testcase d_0408:
        description "chapters/1/script-ch1_10.rpy:933 うん......俺も、ここに来たばかりの時、同じことを思ったよ。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "うん......俺も、ここに来たばかりの時、同じことを思ったよ。" timeout 60.0
        assert "うん......俺も、ここに来たばかりの時、同じことを思ったよ。"
    testcase d_0409:
        description "chapters/1/script-ch1_10.rpy:936 そうなんだ......。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "そうなんだ......。" timeout 60.0
        assert "そうなんだ......。"
    testcase d_0410:
        description "chapters/1/script-ch1_10.rpy:940 さっ、そろそろいいだろ?"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "さっ、そろそろいいだろ?" timeout 60.0
        assert "さっ、そろそろいいだろ?"
    testcase d_0411:
        description "chapters/1/script-ch1_10.rpy:943 ルイズや、シエスタも心配するし、早く部屋に戻ろうぜ。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "ルイズや、シエスタも心配するし、早く部屋に戻ろうぜ。" timeout 60.0
        assert "ルイズや、シエスタも心配するし、早く部屋に戻ろうぜ。"
    testcase d_0412:
        description "chapters/1/script-ch1_10.rpy:947 うん。そうだね。"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until "うん。そうだね。" timeout 60.0
        assert "うん。そうだね。"
    testcase d_0413:
        description "chapters/1/script-ch1_2.rpy:7 (結局、俺達が連れて帰った娘は、 シエスタの部屋にかくまってもらった)"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "(結局、俺達が連れて帰った娘は、 シエスタの部屋にかくまってもらった)" timeout 60.0
        assert "(結局、俺達が連れて帰った娘は、 シエスタの部屋にかくまってもらった)"
    testcase d_0414:
        description "chapters/1/script-ch1_2.rpy:8 (まさか医者に頼るわけにもいかず、容態はモンモランシーに診てもらうことにした)"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "(まさか医者に頼るわけにもいかず、容態はモンモランシーに診てもらうことにした)" timeout 60.0
        assert "(まさか医者に頼るわけにもいかず、容態はモンモランシーに診てもらうことにした)"
    testcase d_0415:
        description "chapters/1/script-ch1_2.rpy:14 なあ、どうだった?どこか怪我してるとか、なにか病気とか、大変なことになってないか?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "なあ、どうだった?どこか怪我してるとか、なにか病気とか、大変なことになってないか?" timeout 60.0
        assert "なあ、どうだった?どこか怪我してるとか、なにか病気とか、大変なことになってないか?"
    testcase d_0416:
        description "chapters/1/script-ch1_2.rpy:17 サイト、落ち着きなさい。軽く診察したけど、特に異常はないわ。単に疲労がたまってるだけだと"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "サイト、落ち着きなさい。軽く診察したけど、特に異常はないわ。単に疲労がたまってるだけだと思うの。" timeout 60.0
        assert "サイト、落ち着きなさい。軽く診察したけど、特に異常はないわ。単に疲労がたまってるだけだと思うの。"
    testcase d_0417:
        description "chapters/1/script-ch1_2.rpy:20 このまま寝かせておけばいいんじゃないかしら。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "このまま寝かせておけばいいんじゃないかしら。" timeout 60.0
        assert "このまま寝かせておけばいいんじゃないかしら。"
    testcase d_0418:
        description "chapters/1/script-ch1_2.rpy:23 そっか......良かった。ありがとな、モンモン。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "そっか......良かった。ありがとな、モンモン。" timeout 60.0
        assert "そっか......良かった。ありがとな、モンモン。"
    testcase d_0419:
        description "chapters/1/script-ch1_2.rpy:27 わたしの名前はモンモランシー!勝手に変な省略しないでって言ってるでしょ。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "わたしの名前はモンモランシー!勝手に変な省略しないでって言ってるでしょ。" timeout 60.0
        assert "わたしの名前はモンモランシー!勝手に変な省略しないでって言ってるでしょ。"
    testcase d_0420:
        description "chapters/1/script-ch1_2.rpy:32 (俺はモンモンと呼んでいるが、 どうもその呼び方を気に入っていないようだ)"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "(俺はモンモンと呼んでいるが、 どうもその呼び方を気に入っていないようだ)" timeout 60.0
        assert "(俺はモンモンと呼んでいるが、 どうもその呼び方を気に入っていないようだ)"
    testcase d_0421:
        description "chapters/1/script-ch1_2.rpy:37 ああ、うん。でも、本当にありがとうな。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "ああ、うん。でも、本当にありがとうな。" timeout 60.0
        assert "ああ、うん。でも、本当にありがとうな。"
    testcase d_0422:
        description "chapters/1/script-ch1_2.rpy:40 どういたしまして。わたしが引き受ける義理なんてないんだけど、病人を見捨てる真似なんてでき"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "どういたしまして。わたしが引き受ける義理なんてないんだけど、病人を見捨てる真似なんてできないしね。" timeout 60.0
        assert "どういたしまして。わたしが引き受ける義理なんてないんだけど、病人を見捨てる真似なんてできないしね。"
    testcase d_0423:
        description "chapters/1/script-ch1_2.rpy:44 それより、シエスタ。いきなり部屋に病人を担ぎ込んじゃってすまなかったわね。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "それより、シエスタ。いきなり部屋に病人を担ぎ込んじゃってすまなかったわね。" timeout 60.0
        assert "それより、シエスタ。いきなり部屋に病人を担ぎ込んじゃってすまなかったわね。"
    testcase d_0424:
        description "chapters/1/script-ch1_2.rpy:49 ああ、いいんです。気にしないでくださいミス・ヴァリエール。困ってる人を助けるためですもの"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "ああ、いいんです。気にしないでくださいミス・ヴァリエール。困ってる人を助けるためですもの。" timeout 60.0
        assert "ああ、いいんです。気にしないでくださいミス・ヴァリエール。困ってる人を助けるためですもの。"
    testcase d_0425:
        description "chapters/1/script-ch1_2.rpy:53 (シエスタは、この学校で給仕をしている メイド。俺が同じ平民であることから 親近感を持っ"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "(シエスタは、この学校で給仕をしている メイド。俺が同じ平民であることから 親近感を持ってくれている)" timeout 60.0
        assert "(シエスタは、この学校で給仕をしている メイド。俺が同じ平民であることから 親近感を持ってくれている)"
    testcase d_0426:
        description "chapters/1/script-ch1_2.rpy:54 (やさしくて、料理が上手で......。 ウチのご主人様も少しは見習って ほしいものだ)"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "(やさしくて、料理が上手で......。 ウチのご主人様も少しは見習って ほしいものだ)" timeout 60.0
        assert "(やさしくて、料理が上手で......。 ウチのご主人様も少しは見習って ほしいものだ)"
    testcase d_0427:
        description "chapters/1/script-ch1_2.rpy:60 それに......サイトさんの頼みですし。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "それに......サイトさんの頼みですし。" timeout 60.0
        assert "それに......サイトさんの頼みですし。"
    testcase d_0428:
        description "chapters/1/script-ch1_2.rpy:64 ......ほおお。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "......ほおお。" timeout 60.0
        assert "......ほおお。"
    testcase d_0429:
        description "chapters/1/script-ch1_2.rpy:68 でも、この娘。学院じゃ見ない顔よね。いったいどこの平民を拾ってきたの?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "でも、この娘。学院じゃ見ない顔よね。いったいどこの平民を拾ってきたの?" timeout 60.0
        assert "でも、この娘。学院じゃ見ない顔よね。いったいどこの平民を拾ってきたの?"
    testcase d_0430:
        description "chapters/1/script-ch1_2.rpy:72 へ?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0431:
        description "chapters/1/script-ch1_2.rpy:76 え、じゃないわよ。わたしだって、学院で働いてる平民の顔くらいはだいたい覚えてるつもりよ。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "え、じゃないわよ。わたしだって、学院で働いてる平民の顔くらいはだいたい覚えてるつもりよ。" timeout 60.0
        assert "え、じゃないわよ。わたしだって、学院で働いてる平民の顔くらいはだいたい覚えてるつもりよ。"
    testcase d_0432:
        description "chapters/1/script-ch1_2.rpy:78 ねぇ......サイト。この娘、いったいどこから連れてきたの?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "ねぇ......サイト。この娘、いったいどこから連れてきたの?" timeout 60.0
        assert "ねぇ......サイト。この娘、いったいどこから連れてきたの?"
    testcase d_0433:
        description "chapters/1/script-ch1_2.rpy:82 え、ええと......。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "え、ええと......。" timeout 60.0
        assert "え、ええと......。"
    testcase d_0434:
        description "chapters/1/script-ch1_2.rpy:89 えーと、どうしたんだっけルイズ?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "えーと、どうしたんだっけルイズ?" timeout 60.0
        assert "えーと、どうしたんだっけルイズ?"
    testcase d_0435:
        description "chapters/1/script-ch1_2.rpy:93 ええと、そ、そう!今日、街に出たときに会ったんだけど、どうやらわたしの故郷から来た平民ら"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "ええと、そ、そう!今日、街に出たときに会ったんだけど、どうやらわたしの故郷から来た平民らしいの。" timeout 60.0
        assert "ええと、そ、そう!今日、街に出たときに会ったんだけど、どうやらわたしの故郷から来た平民らしいの。"
    testcase d_0436:
        description "chapters/1/script-ch1_2.rpy:99 途中で財布を盗られたとかで、行くところがないって言うから、しばらくの間面倒を見てあげよう"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "途中で財布を盗られたとかで、行くところがないって言うから、しばらくの間面倒を見てあげようと思って。" timeout 60.0
        assert "途中で財布を盗られたとかで、行くところがないって言うから、しばらくの間面倒を見てあげようと思って。"
    testcase d_0437:
        description "chapters/1/script-ch1_2.rpy:104 ふーん。まあ、確かにひどく疲れてるようだし、そういうことなら仕方ないわね。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "ふーん。まあ、確かにひどく疲れてるようだし、そういうことなら仕方ないわね。" timeout 60.0
        assert "ふーん。まあ、確かにひどく疲れてるようだし、そういうことなら仕方ないわね。"
    testcase d_0438:
        description "chapters/1/script-ch1_2.rpy:106 (ルイズ、ナイスだ!)"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "(ルイズ、ナイスだ!)" timeout 60.0
        assert "(ルイズ、ナイスだ!)"
    testcase d_0439:
        description "chapters/1/script-ch1_2.rpy:111 えーと、えーと、そ、そう!街で見かけて、いろいろと大変そうだから連れて来ちゃったんだよ!"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "えーと、えーと、そ、そう!街で見かけて、いろいろと大変そうだから連れて来ちゃったんだよ!" timeout 60.0
        assert "えーと、えーと、そ、そう!街で見かけて、いろいろと大変そうだから連れて来ちゃったんだよ!"
    testcase d_0440:
        description "chapters/1/script-ch1_2.rpy:117 そうなの?でも、平民をいきなり連れてくるなんて、非常識ね。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "そうなの?でも、平民をいきなり連れてくるなんて、非常識ね。" timeout 60.0
        assert "そうなの?でも、平民をいきなり連れてくるなんて、非常識ね。"
    testcase d_0441:
        description "chapters/1/script-ch1_2.rpy:121 はははっ。俺は、イケナイ子だなぁ......。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "はははっ。俺は、イケナイ子だなぁ......。" timeout 60.0
        assert "はははっ。俺は、イケナイ子だなぁ......。"
    testcase d_0442:
        description "chapters/1/script-ch1_2.rpy:125 ......。ま、そういうことにしておいてあげましょ。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "......。ま、そういうことにしておいてあげましょ。" timeout 60.0
        assert "......。ま、そういうことにしておいてあげましょ。"
    testcase d_0443:
        description "chapters/1/script-ch1_2.rpy:131 えーと、どうしたんだっけシエスタ?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "えーと、どうしたんだっけシエスタ?" timeout 60.0
        assert "えーと、どうしたんだっけシエスタ?"
    testcase d_0444:
        description "chapters/1/script-ch1_2.rpy:135 ええと、そ、そう!わたしの故郷の村から出てきた遠縁の娘なんです。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "ええと、そ、そう!わたしの故郷の村から出てきた遠縁の娘なんです。" timeout 60.0
        assert "ええと、そ、そう!わたしの故郷の村から出てきた遠縁の娘なんです。"
    testcase d_0445:
        description "chapters/1/script-ch1_2.rpy:140 家出してきたんで、何日か泊めようと思って。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "家出してきたんで、何日か泊めようと思って。" timeout 60.0
        assert "家出してきたんで、何日か泊めようと思って。"
    testcase d_0446:
        description "chapters/1/script-ch1_2.rpy:145 ふーん。まあ、確かに目の色とかそっくりだし、親戚ってことならしょうがないわね。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "ふーん。まあ、確かに目の色とかそっくりだし、親戚ってことならしょうがないわね。" timeout 60.0
        assert "ふーん。まあ、確かに目の色とかそっくりだし、親戚ってことならしょうがないわね。"
    testcase d_0447:
        description "chapters/1/script-ch1_2.rpy:149 (ありがとう、シエスタ!)"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "(ありがとう、シエスタ!)" timeout 60.0
        assert "(ありがとう、シエスタ!)"
    testcase d_0448:
        description "chapters/1/script-ch1_2.rpy:152 とりあえず、当分はこのまま寝かせてあげて。容態が変わることはまずないと思うけど、なにかあ"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "とりあえず、当分はこのまま寝かせてあげて。容態が変わることはまずないと思うけど、なにかあったら知らせてね。" timeout 60.0
        assert "とりあえず、当分はこのまま寝かせてあげて。容態が変わることはまずないと思うけど、なにかあったら知らせてね。"
    testcase d_0449:
        description "chapters/1/script-ch1_2.rpy:157 うん。恩にきるぜ、モンモン。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "うん。恩にきるぜ、モンモン。" timeout 60.0
        assert "うん。恩にきるぜ、モンモン。"
    testcase d_0450:
        description "chapters/1/script-ch1_2.rpy:161 だから!わたしはモンモランシーだってば!"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "だから!わたしはモンモランシーだってば!" timeout 60.0
        assert "だから!わたしはモンモランシーだってば!"
    testcase d_0451:
        description "chapters/1/script-ch1_2.rpy:165 それで......ひとつ、頼みがあるんだ。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "それで......ひとつ、頼みがあるんだ。" timeout 60.0
        assert "それで......ひとつ、頼みがあるんだ。"
    testcase d_0452:
        description "chapters/1/script-ch1_2.rpy:168 なあに?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "なあに?" timeout 60.0
        assert "なあに?"
    testcase d_0453:
        description "chapters/1/script-ch1_2.rpy:172 実は、彼女のことは、学院の他の連中には、秘密にしておいてほしいんだ。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "実は、彼女のことは、学院の他の連中には、秘密にしておいてほしいんだ。" timeout 60.0
        assert "実は、彼女のことは、学院の他の連中には、秘密にしておいてほしいんだ。"
    testcase d_0454:
        description "chapters/1/script-ch1_2.rpy:176 秘密?なんで、わたしがあなたに約束をしなくちゃならないのよ!"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "秘密?なんで、わたしがあなたに約束をしなくちゃならないのよ!" timeout 60.0
        assert "秘密?なんで、わたしがあなたに約束をしなくちゃならないのよ!"
    testcase d_0455:
        description "chapters/1/script-ch1_2.rpy:180 モンモランシー、わたしからもお願い!秘密にしてくれないかしら?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "モンモランシー、わたしからもお願い!秘密にしてくれないかしら?" timeout 60.0
        assert "モンモランシー、わたしからもお願い!秘密にしてくれないかしら?"
    testcase d_0456:
        description "chapters/1/script-ch1_2.rpy:185 ......まあ、いいわ。約束してあげる。じゃ、わたしは部屋に戻るわね。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "......まあ、いいわ。約束してあげる。じゃ、わたしは部屋に戻るわね。" timeout 60.0
        assert "......まあ、いいわ。約束してあげる。じゃ、わたしは部屋に戻るわね。"
    testcase d_0457:
        description "chapters/1/script-ch1_2.rpy:189 良かったですね。サイトさん、ミス・ヴァリエール。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "良かったですね。サイトさん、ミス・ヴァリエール。" timeout 60.0
        assert "良かったですね。サイトさん、ミス・ヴァリエール。"
    testcase d_0458:
        description "chapters/1/script-ch1_2.rpy:193 とりあえず、命に別状はないんだな。ちょっと安心したよ。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "とりあえず、命に別状はないんだな。ちょっと安心したよ。" timeout 60.0
        assert "とりあえず、命に別状はないんだな。ちょっと安心したよ。"
    testcase d_0459:
        description "chapters/1/script-ch1_2.rpy:195 (でも、本当に彼女は高凪さんなんだろうか? だったら、どうしてこの世界に......)"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "(でも、本当に彼女は高凪さんなんだろうか? だったら、どうしてこの世界に......)" timeout 60.0
        assert "(でも、本当に彼女は高凪さんなんだろうか? だったら、どうしてこの世界に......)"
    testcase d_0460:
        description "chapters/1/script-ch1_2.rpy:196 (まぁ、目が覚めてくれれば、 すべてが分かるか......)"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "(まぁ、目が覚めてくれれば、 すべてが分かるか......)" timeout 60.0
        assert "(まぁ、目が覚めてくれれば、 すべてが分かるか......)"
    testcase d_0461:
        description "chapters/1/script-ch1_2.rpy:200 あとは、彼女が目を覚ましてくれればいいんだけど......。どうしたものかしらね?"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "あとは、彼女が目を覚ましてくれればいいんだけど......。どうしたものかしらね?" timeout 60.0
        assert "あとは、彼女が目を覚ましてくれればいいんだけど......。どうしたものかしらね?"
    testcase d_0462:
        description "chapters/1/script-ch1_2.rpy:204 ここはわたしが看病しておきます。お2人は、もうお休みになってくださいな。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "ここはわたしが看病しておきます。お2人は、もうお休みになってくださいな。" timeout 60.0
        assert "ここはわたしが看病しておきます。お2人は、もうお休みになってくださいな。"
    testcase d_0463:
        description "chapters/1/script-ch1_2.rpy:207 そうか?悪いな、シエスタ。面倒かけちゃって。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "そうか?悪いな、シエスタ。面倒かけちゃって。" timeout 60.0
        assert "そうか?悪いな、シエスタ。面倒かけちゃって。"
    testcase d_0464:
        description "chapters/1/script-ch1_2.rpy:211 本当に、サイトのせいで余計な面倒をかけちゃうけど、よろしくね。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "本当に、サイトのせいで余計な面倒をかけちゃうけど、よろしくね。" timeout 60.0
        assert "本当に、サイトのせいで余計な面倒をかけちゃうけど、よろしくね。"
    testcase d_0465:
        description "chapters/1/script-ch1_2.rpy:215 いいんですよ、これくらい。サイトさんのお役に立てるんでしたら。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "いいんですよ、これくらい。サイトさんのお役に立てるんでしたら。" timeout 60.0
        assert "いいんですよ、これくらい。サイトさんのお役に立てるんでしたら。"
    testcase d_0466:
        description "chapters/1/script-ch1_2.rpy:219 え。あ、ありがと......。"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "え。あ、ありがと......。" timeout 60.0
        assert "え。あ、ありがと......。"
    testcase d_0467:
        description "chapters/1/script-ch1_2.rpy:223 ほら、サイト!せっかくシエスタがああ言ってくれてるんだから、部屋に戻るわよ!"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "ほら、サイト!せっかくシエスタがああ言ってくれてるんだから、部屋に戻るわよ!" timeout 60.0
        assert "ほら、サイト!せっかくシエスタがああ言ってくれてるんだから、部屋に戻るわよ!"
    testcase d_0468:
        description "chapters/1/script-ch1_2.rpy:230 って、そんなに引っ張んなよ、おい。あいた、いたた、痛いって!"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until "って、そんなに引っ張んなよ、おい。あいた、いたた、痛いって!" timeout 60.0
        assert "って、そんなに引っ張んなよ、おい。あいた、いたた、痛いって!"
    testcase d_0469:
        description "chapters/1/script-ch1_3.rpy:4 (ふう......なんだか大変な1日だったな)"
        $ qa_reset_state()
        run Jump("ch1_3")
        advance until "(ふう......なんだか大変な1日だったな)" timeout 60.0
        assert "(ふう......なんだか大変な1日だったな)"
    testcase d_0470:
        description "chapters/1/script-ch1_3.rpy:8 (寝る前にどこかに行ってみようかな?)"
        $ qa_reset_state()
        run Jump("ch1_3")
        advance until "(寝る前にどこかに行ってみようかな?)" timeout 60.0
        assert "(寝る前にどこかに行ってみようかな?)"
    testcase d_0471:
        description "chapters/1/script-ch1_3.rpy:26 はい?"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "はい?" timeout 60.0
        assert "はい?"
    testcase d_0472:
        description "chapters/1/script-ch1_3.rpy:29 あ、シエスタ?俺だけど......いいかな。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "あ、シエスタ?俺だけど......いいかな。" timeout 60.0
        assert "あ、シエスタ?俺だけど......いいかな。"
    testcase d_0473:
        description "chapters/1/script-ch1_3.rpy:32 あ、サイトさん?どうぞ。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "あ、サイトさん?どうぞ。" timeout 60.0
        assert "あ、サイトさん?どうぞ。"
    testcase d_0474:
        description "chapters/1/script-ch1_3.rpy:38 どうしたんですか、サイトさん。なにか、忘れ物でも?"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "どうしたんですか、サイトさん。なにか、忘れ物でも?" timeout 60.0
        assert "どうしたんですか、サイトさん。なにか、忘れ物でも?"
    testcase d_0475:
        description "chapters/1/script-ch1_3.rpy:41 いや、なんとなく......。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "いや、なんとなく......。" timeout 60.0
        assert "いや、なんとなく......。"
    testcase d_0476:
        description "chapters/1/script-ch1_3.rpy:45 寝る前にもう一度来ておきたかっただけなんだ。迷惑だったかな?"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "寝る前にもう一度来ておきたかっただけなんだ。迷惑だったかな?" timeout 60.0
        assert "寝る前にもう一度来ておきたかっただけなんだ。迷惑だったかな?"
    testcase d_0477:
        description "chapters/1/script-ch1_3.rpy:49 いえ、そんな、迷惑だなんて。わたしは......その、むしろ大歓迎です。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "いえ、そんな、迷惑だなんて。わたしは......その、むしろ大歓迎です。" timeout 60.0
        assert "いえ、そんな、迷惑だなんて。わたしは......その、むしろ大歓迎です。"
    testcase d_0478:
        description "chapters/1/script-ch1_3.rpy:54 そ、そうか?でも悪かったな。いきなり病人を担ぎ込んだりして。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "そ、そうか?でも悪かったな。いきなり病人を担ぎ込んだりして。" timeout 60.0
        assert "そ、そうか?でも悪かったな。いきなり病人を担ぎ込んだりして。"
    testcase d_0479:
        description "chapters/1/script-ch1_3.rpy:58 いいえ、それは構いません。困った時はお互い様です。それに、目を覚まさないのはやはり心配で"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "いいえ、それは構いません。困った時はお互い様です。それに、目を覚まさないのはやはり心配です。" timeout 60.0
        assert "いいえ、それは構いません。困った時はお互い様です。それに、目を覚まさないのはやはり心配です。"
    testcase d_0480:
        description "chapters/1/script-ch1_3.rpy:61 仕事の空いた時間だけですが、看護はしますので、サイトさんは安心してお休みください。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "仕事の空いた時間だけですが、看護はしますので、サイトさんは安心してお休みください。" timeout 60.0
        assert "仕事の空いた時間だけですが、看護はしますので、サイトさんは安心してお休みください。"
    testcase d_0481:
        description "chapters/1/script-ch1_3.rpy:65 そっか。シエスタ、ありがとう。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "そっか。シエスタ、ありがとう。" timeout 60.0
        assert "そっか。シエスタ、ありがとう。"
    testcase d_0482:
        description "chapters/1/script-ch1_3.rpy:68 もう。何度も言いましたけど、本当に気にしないでくださいね。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "もう。何度も言いましたけど、本当に気にしないでくださいね。" timeout 60.0
        assert "もう。何度も言いましたけど、本当に気にしないでくださいね。"
    testcase d_0483:
        description "chapters/1/script-ch1_3.rpy:71 ああ。でも、お礼を言いたくなっちゃったからさ。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "ああ。でも、お礼を言いたくなっちゃったからさ。" timeout 60.0
        assert "ああ。でも、お礼を言いたくなっちゃったからさ。"
    testcase d_0484:
        description "chapters/1/script-ch1_3.rpy:75 ......ふふっ。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "......ふふっ。" timeout 60.0
        assert "......ふふっ。"
    testcase d_0485:
        description "chapters/1/script-ch1_3.rpy:79 でも......。この方の髪の色や、肌の色。サイトさんやわたしと同じなんですよね。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "でも......。この方の髪の色や、肌の色。サイトさんやわたしと同じなんですよね。" timeout 60.0
        assert "でも......。この方の髪の色や、肌の色。サイトさんやわたしと同じなんですよね。"
    testcase d_0486:
        description "chapters/1/script-ch1_3.rpy:82 うん......。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "うん......。" timeout 60.0
        assert "うん......。"
    testcase d_0487:
        description "chapters/1/script-ch1_3.rpy:85 これはわたしの想像なんですが......。この方は、サイトさんや、わたしのひいおじいちゃ"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "これはわたしの想像なんですが......。この方は、サイトさんや、わたしのひいおじいちゃんと同じ国の方なんでしょうか?" timeout 60.0
        assert "これはわたしの想像なんですが......。この方は、サイトさんや、わたしのひいおじいちゃんと同じ国の方なんでしょうか?"
    testcase d_0488:
        description "chapters/1/script-ch1_3.rpy:88 それは......。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "それは......。" timeout 60.0
        assert "それは......。"
    testcase d_0489:
        description "chapters/1/script-ch1_3.rpy:93 たぶん、そうかもしれない。詳しいことは、本人に聞いてみないと分かんないけど。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "たぶん、そうかもしれない。詳しいことは、本人に聞いてみないと分かんないけど。" timeout 60.0
        assert "たぶん、そうかもしれない。詳しいことは、本人に聞いてみないと分かんないけど。"
    testcase d_0490:
        description "chapters/1/script-ch1_3.rpy:96 そうですか......。サイトさんと、同じ国の人......。それじゃ、サイトさんも気に"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "そうですか......。サイトさんと、同じ国の人......。それじゃ、サイトさんも気になりますよね。" timeout 60.0
        assert "そうですか......。サイトさんと、同じ国の人......。それじゃ、サイトさんも気になりますよね。"
    testcase d_0491:
        description "chapters/1/script-ch1_3.rpy:103 え?ま、まぁな。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "え?ま、まぁな。" timeout 60.0
        assert "え?ま、まぁな。"
    testcase d_0492:
        description "chapters/1/script-ch1_3.rpy:106 でも、現時点では何がなんだかさっぱり分からないよ。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "でも、現時点では何がなんだかさっぱり分からないよ。" timeout 60.0
        assert "でも、現時点では何がなんだかさっぱり分からないよ。"
    testcase d_0493:
        description "chapters/1/script-ch1_3.rpy:109 そうですね。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "そうですね。" timeout 60.0
        assert "そうですね。"
    testcase d_0494:
        description "chapters/1/script-ch1_3.rpy:114 偶然じゃないかな。さすがに俺と同じような境遇の人間が、何人もいるとは思えないもんな。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "偶然じゃないかな。さすがに俺と同じような境遇の人間が、何人もいるとは思えないもんな。" timeout 60.0
        assert "偶然じゃないかな。さすがに俺と同じような境遇の人間が、何人もいるとは思えないもんな。"
    testcase d_0495:
        description "chapters/1/script-ch1_3.rpy:117 そうですね。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "そうですね。" timeout 60.0
        assert "そうですね。"
    testcase d_0496:
        description "chapters/1/script-ch1_3.rpy:120 どうなんだろう。俺にもよく分からない。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "どうなんだろう。俺にもよく分からない。" timeout 60.0
        assert "どうなんだろう。俺にもよく分からない。"
    testcase d_0497:
        description "chapters/1/script-ch1_3.rpy:124 そうなんですか?"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "そうなんですか?" timeout 60.0
        assert "そうなんですか?"
    testcase d_0498:
        description "chapters/1/script-ch1_3.rpy:131 シエスタみたいに、お祖父さんやお父さんが俺と同じ国の人だったって可能性もある。やっぱり聞"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "シエスタみたいに、お祖父さんやお父さんが俺と同じ国の人だったって可能性もある。やっぱり聞いてみないと分からないさ。" timeout 60.0
        assert "シエスタみたいに、お祖父さんやお父さんが俺と同じ国の人だったって可能性もある。やっぱり聞いてみないと分からないさ。"
    testcase d_0499:
        description "chapters/1/script-ch1_3.rpy:135 あ、そうですね。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "あ、そうですね。" timeout 60.0
        assert "あ、そうですね。"
    testcase d_0500:
        description "chapters/1/script-ch1_3.rpy:139 この髪の色に肌の色。それに、サイトさんの故郷の服......。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "この髪の色に肌の色。それに、サイトさんの故郷の服......。" timeout 60.0
        assert "この髪の色に肌の色。それに、サイトさんの故郷の服......。"
    testcase d_0501:
        description "chapters/1/script-ch1_3.rpy:143 ......偶然にしては、ちょっと重なりすぎじゃないでしょうか。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "......偶然にしては、ちょっと重なりすぎじゃないでしょうか。" timeout 60.0
        assert "......偶然にしては、ちょっと重なりすぎじゃないでしょうか。"
    testcase d_0502:
        description "chapters/1/script-ch1_3.rpy:147 うん。そうかもしれない。でも、下手に期待してはずしてもイヤだしさ。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "うん。そうかもしれない。でも、下手に期待してはずしてもイヤだしさ。" timeout 60.0
        assert "うん。そうかもしれない。でも、下手に期待してはずしてもイヤだしさ。"
    testcase d_0503:
        description "chapters/1/script-ch1_3.rpy:150 やっぱり......期待していたいんですね......。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "やっぱり......期待していたいんですね......。" timeout 60.0
        assert "やっぱり......期待していたいんですね......。"
    testcase d_0504:
        description "chapters/1/script-ch1_3.rpy:153 ま、まぁな。俺が元の世界に戻るための手がかりになるかもしれないしね。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "ま、まぁな。俺が元の世界に戻るための手がかりになるかもしれないしね。" timeout 60.0
        assert "ま、まぁな。俺が元の世界に戻るための手がかりになるかもしれないしね。"
    testcase d_0505:
        description "chapters/1/script-ch1_3.rpy:156 元の世界......、ですか。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "元の世界......、ですか。" timeout 60.0
        assert "元の世界......、ですか。"
    testcase d_0506:
        description "chapters/1/script-ch1_3.rpy:161 あ、いっけね。もうこんな時間か。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "あ、いっけね。もうこんな時間か。" timeout 60.0
        assert "あ、いっけね。もうこんな時間か。"
    testcase d_0507:
        description "chapters/1/script-ch1_3.rpy:165 夜遅くに押しかけて、ごめんな。それじゃ、また明日。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "夜遅くに押しかけて、ごめんな。それじゃ、また明日。" timeout 60.0
        assert "夜遅くに押しかけて、ごめんな。それじゃ、また明日。"
    testcase d_0508:
        description "chapters/1/script-ch1_3.rpy:169 あ、はい。おやすみなさい、サイトさん。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "あ、はい。おやすみなさい、サイトさん。" timeout 60.0
        assert "あ、はい。おやすみなさい、サイトさん。"
    testcase d_0509:
        description "chapters/1/script-ch1_3.rpy:172 ああ、おやすみ。シエスタ。"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until "ああ、おやすみ。シエスタ。" timeout 60.0
        assert "ああ、おやすみ。シエスタ。"
    testcase d_0510:
        description "chapters/1/script-ch1_3.rpy:182 ふう、やれやれ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "ふう、やれやれ。" timeout 60.0
        assert "ふう、やれやれ。"
    testcase d_0511:
        description "chapters/1/script-ch1_3.rpy:188 やれやれじゃないわよ。あんたが休むのは、仕事を終わらせてからよ!"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "やれやれじゃないわよ。あんたが休むのは、仕事を終わらせてからよ!" timeout 60.0
        assert "やれやれじゃないわよ。あんたが休むのは、仕事を終わらせてからよ!"
    testcase d_0512:
        description "chapters/1/script-ch1_3.rpy:192 ええっ!?そりゃないですよ奥さん!?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "ええっ!?そりゃないですよ奥さん!?" timeout 60.0
        assert "ええっ!?そりゃないですよ奥さん!?"
    testcase d_0513:
        description "chapters/1/script-ch1_3.rpy:195 誰が奥さんよ!"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "誰が奥さんよ!" timeout 60.0
        assert "誰が奥さんよ!"
    testcase d_0514:
        description "chapters/1/script-ch1_3.rpy:198 服は洗ったの?部屋の掃除はした?買ってきた物はちゃんとしまった?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "服は洗ったの?部屋の掃除はした?買ってきた物はちゃんとしまった?" timeout 60.0
        assert "服は洗ったの?部屋の掃除はした?買ってきた物はちゃんとしまった?"
    testcase d_0515:
        description "chapters/1/script-ch1_3.rpy:202 あーもう、いっぺんに言うなっ!そんなにたくさんの雑用を済ませられるわけねーだろ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "あーもう、いっぺんに言うなっ!そんなにたくさんの雑用を済ませられるわけねーだろ。" timeout 60.0
        assert "あーもう、いっぺんに言うなっ!そんなにたくさんの雑用を済ませられるわけねーだろ。"
    testcase d_0516:
        description "chapters/1/script-ch1_3.rpy:206 だったら、さっさと片づけなさいよ!終わるまで休憩なしだからねっ!"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "だったら、さっさと片づけなさいよ!終わるまで休憩なしだからねっ!" timeout 60.0
        assert "だったら、さっさと片づけなさいよ!終わるまで休憩なしだからねっ!"
    testcase d_0517:
        description "chapters/1/script-ch1_3.rpy:210 な……！"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0518:
        description "chapters/1/script-ch1_3.rpy:213 何か文句あるの!?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "何か文句あるの!?" timeout 60.0
        assert "何か文句あるの!?"
    testcase d_0519:
        description "chapters/1/script-ch1_3.rpy:217 ......はいはい。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "......はいはい。" timeout 60.0
        assert "......はいはい。"
    testcase d_0520:
        description "chapters/1/script-ch1_3.rpy:221 ......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0521:
        description "chapters/1/script-ch1_3.rpy:224 ......?ルイズ?どうした?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "......?ルイズ?どうした?" timeout 60.0
        assert "......?ルイズ?どうした?"
    testcase d_0522:
        description "chapters/1/script-ch1_3.rpy:227 あの......あの、ね?ちょっと、聞こうかなって思ったんだけどね?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "あの......あの、ね?ちょっと、聞こうかなって思ったんだけどね?" timeout 60.0
        assert "あの......あの、ね?ちょっと、聞こうかなって思ったんだけどね?"
    testcase d_0523:
        description "chapters/1/script-ch1_3.rpy:231 なあに?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "なあに?" timeout 60.0
        assert "なあに?"
    testcase d_0524:
        description "chapters/1/script-ch1_3.rpy:234 サイト......元の世界に帰りたい?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "サイト......元の世界に帰りたい?" timeout 60.0
        assert "サイト......元の世界に帰りたい?"
    testcase d_0525:
        description "chapters/1/script-ch1_3.rpy:237 え......?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "え......?" timeout 60.0
        assert "え......?"
    testcase d_0526:
        description "chapters/1/script-ch1_3.rpy:243 ああ、帰りたいね。いつになるか分からないけど、絶対に帰る。それが今の俺の目標だからな。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "ああ、帰りたいね。いつになるか分からないけど、絶対に帰る。それが今の俺の目標だからな。" timeout 60.0
        assert "ああ、帰りたいね。いつになるか分からないけど、絶対に帰る。それが今の俺の目標だからな。"
    testcase d_0527:
        description "chapters/1/script-ch1_3.rpy:250 それがどうかしたか?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "それがどうかしたか?" timeout 60.0
        assert "それがどうかしたか?"
    testcase d_0528:
        description "chapters/1/script-ch1_3.rpy:253 なんでもない!"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "なんでもない!" timeout 60.0
        assert "なんでもない!"
    testcase d_0529:
        description "chapters/1/script-ch1_3.rpy:258 元の世界なんて忘れたよ。今の俺にゃ、ここが住みかだからな。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "元の世界なんて忘れたよ。今の俺にゃ、ここが住みかだからな。" timeout 60.0
        assert "元の世界なんて忘れたよ。今の俺にゃ、ここが住みかだからな。"
    testcase d_0530:
        description "chapters/1/script-ch1_3.rpy:262 ......嘘つき。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "......嘘つき。" timeout 60.0
        assert "......嘘つき。"
    testcase d_0531:
        description "chapters/1/script-ch1_3.rpy:268 なんだよ、いきなり質問したかと思えば嘘つき呼ばわりかよ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "なんだよ、いきなり質問したかと思えば嘘つき呼ばわりかよ。" timeout 60.0
        assert "なんだよ、いきなり質問したかと思えば嘘つき呼ばわりかよ。"
    testcase d_0532:
        description "chapters/1/script-ch1_3.rpy:271 元いた世界に帰りたくないだなんて、そんなの嘘に決まってるじゃない。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "元いた世界に帰りたくないだなんて、そんなの嘘に決まってるじゃない。" timeout 60.0
        assert "元いた世界に帰りたくないだなんて、そんなの嘘に決まってるじゃない。"
    testcase d_0533:
        description "chapters/1/script-ch1_3.rpy:274 ......それは、その......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "......それは、その......。" timeout 60.0
        assert "......それは、その......。"
    testcase d_0534:
        description "chapters/1/script-ch1_3.rpy:277 すぐばれるような嘘をつくもんじゃないわ。それって、すごく失礼だって分かるでしょ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "すぐばれるような嘘をつくもんじゃないわ。それって、すごく失礼だって分かるでしょ。" timeout 60.0
        assert "すぐばれるような嘘をつくもんじゃないわ。それって、すごく失礼だって分かるでしょ。"
    testcase d_0535:
        description "chapters/1/script-ch1_3.rpy:281 ......ごめん。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "......ごめん。" timeout 60.0
        assert "......ごめん。"
    testcase d_0536:
        description "chapters/1/script-ch1_3.rpy:285 もういいわよ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "もういいわよ。" timeout 60.0
        assert "もういいわよ。"
    testcase d_0537:
        description "chapters/1/script-ch1_3.rpy:289 今は、よく分からない。そりゃもちろん帰りたい気持ちはあるけど......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "今は、よく分からない。そりゃもちろん帰りたい気持ちはあるけど......。" timeout 60.0
        assert "今は、よく分からない。そりゃもちろん帰りたい気持ちはあるけど......。"
    testcase d_0538:
        description "chapters/1/script-ch1_3.rpy:292 けど?"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "けど?" timeout 60.0
        assert "けど?"
    testcase d_0539:
        description "chapters/1/script-ch1_3.rpy:296 俺には、こっちの世界でやらなきゃいけないこともできちまったみたいだからな。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "俺には、こっちの世界でやらなきゃいけないこともできちまったみたいだからな。" timeout 60.0
        assert "俺には、こっちの世界でやらなきゃいけないこともできちまったみたいだからな。"
    testcase d_0540:
        description "chapters/1/script-ch1_3.rpy:300 正直、それを放っぽりだして帰っていいのか分からない。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "正直、それを放っぽりだして帰っていいのか分からない。" timeout 60.0
        assert "正直、それを放っぽりだして帰っていいのか分からない。"
    testcase d_0541:
        description "chapters/1/script-ch1_3.rpy:304 ふーん。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "ふーん。" timeout 60.0
        assert "ふーん。"
    testcase d_0542:
        description "chapters/1/script-ch1_3.rpy:312 さあて、と。あんたの用事はまだ終わってないんだから、さっさと始めなさい!"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "さあて、と。あんたの用事はまだ終わってないんだから、さっさと始めなさい!" timeout 60.0
        assert "さあて、と。あんたの用事はまだ終わってないんだから、さっさと始めなさい!"
    testcase d_0543:
        description "chapters/1/script-ch1_3.rpy:316 な、なんだよ!だったら、話しかけるなよ!"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "な、なんだよ!だったら、話しかけるなよ!" timeout 60.0
        assert "な、なんだよ!だったら、話しかけるなよ!"
    testcase d_0544:
        description "chapters/1/script-ch1_3.rpy:320 うるさいうるさい!早く仕事するの!"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "うるさいうるさい!早く仕事するの!" timeout 60.0
        assert "うるさいうるさい!早く仕事するの!"
    testcase d_0545:
        description "chapters/1/script-ch1_3.rpy:324 そう、そう。"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until "そう、そう。" timeout 60.0
        assert "そう、そう。"
    testcase d_0546:
        description "chapters/1/script-ch1_3.rpy:333 あら?こんなところで何をやってるの?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "あら?こんなところで何をやってるの?" timeout 60.0
        assert "あら?こんなところで何をやってるの?"
    testcase d_0547:
        description "chapters/1/script-ch1_3.rpy:337 あれ、モンモ......ランシー。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "あれ、モンモ......ランシー。" timeout 60.0
        assert "あれ、モンモ......ランシー。"
    testcase d_0548:
        description "chapters/1/script-ch1_3.rpy:341 今の微妙な間が気になるけど、まあいいわ。こんな時間にどうしたの?また、ルイズが騒ぎ出すわ"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "今の微妙な間が気になるけど、まあいいわ。こんな時間にどうしたの?また、ルイズが騒ぎ出すわよ。" timeout 60.0
        assert "今の微妙な間が気になるけど、まあいいわ。こんな時間にどうしたの?また、ルイズが騒ぎ出すわよ。"
    testcase d_0549:
        description "chapters/1/script-ch1_3.rpy:344 ん、まあ、ちょっとそのへんを散歩しようかなって思っただけだよ。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "ん、まあ、ちょっとそのへんを散歩しようかなって思っただけだよ。" timeout 60.0
        assert "ん、まあ、ちょっとそのへんを散歩しようかなって思っただけだよ。"
    testcase d_0550:
        description "chapters/1/script-ch1_3.rpy:348 ふーん。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "ふーん。" timeout 60.0
        assert "ふーん。"
    testcase d_0551:
        description "chapters/1/script-ch1_3.rpy:352 それより、さっきは本当にありがとな。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "それより、さっきは本当にありがとな。" timeout 60.0
        assert "それより、さっきは本当にありがとな。"
    testcase d_0552:
        description "chapters/1/script-ch1_3.rpy:355 別に、あなたがそこまで頭を下げることじゃないでしょ。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "別に、あなたがそこまで頭を下げることじゃないでしょ。" timeout 60.0
        assert "別に、あなたがそこまで頭を下げることじゃないでしょ。"
    testcase d_0553:
        description "chapters/1/script-ch1_3.rpy:358 平民だろうが、貴族だろうが、あたしは、病人を見捨てたりはしないわ。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "平民だろうが、貴族だろうが、あたしは、病人を見捨てたりはしないわ。" timeout 60.0
        assert "平民だろうが、貴族だろうが、あたしは、病人を見捨てたりはしないわ。"
    testcase d_0554:
        description "chapters/1/script-ch1_3.rpy:362 ん、まあ、それはそうなんだけど。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "ん、まあ、それはそうなんだけど。" timeout 60.0
        assert "ん、まあ、それはそうなんだけど。"
    testcase d_0555:
        description "chapters/1/script-ch1_3.rpy:366 あら~?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "あら~?" timeout 60.0
        assert "あら~?"
    testcase d_0556:
        description "chapters/1/script-ch1_3.rpy:370 な、なにかな......。その妙に楽しそうな目つきは?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "な、なにかな......。その妙に楽しそうな目つきは?" timeout 60.0
        assert "な、なにかな......。その妙に楽しそうな目つきは?"
    testcase d_0557:
        description "chapters/1/script-ch1_3.rpy:373 サイト。あなた......もしかして、あの娘に惚れた?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "サイト。あなた......もしかして、あの娘に惚れた?" timeout 60.0
        assert "サイト。あなた......もしかして、あの娘に惚れた?"
    testcase d_0558:
        description "chapters/1/script-ch1_3.rpy:377 えっ!?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "えっ!?" timeout 60.0
        assert "えっ!?"
    testcase d_0559:
        description "chapters/1/script-ch1_3.rpy:382 どうして分かったんだ!?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "どうして分かったんだ!?" timeout 60.0
        assert "どうして分かったんだ!?"
    testcase d_0560:
        description "chapters/1/script-ch1_3.rpy:386 あら、本当にそうだったの?ちょっとカマをかけてみただけだったのに......。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "あら、本当にそうだったの?ちょっとカマをかけてみただけだったのに......。" timeout 60.0
        assert "あら、本当にそうだったの?ちょっとカマをかけてみただけだったのに......。"
    testcase d_0561:
        description "chapters/1/script-ch1_3.rpy:391 いやいや、冗談だって。今日会ったばっかりだったんだし、そんなことないだろ?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "いやいや、冗談だって。今日会ったばっかりだったんだし、そんなことないだろ?" timeout 60.0
        assert "いやいや、冗談だって。今日会ったばっかりだったんだし、そんなことないだろ?"
    testcase d_0562:
        description "chapters/1/script-ch1_3.rpy:395 あらあらあら、本当かしら?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "あらあらあら、本当かしら?" timeout 60.0
        assert "あらあらあら、本当かしら?"
    testcase d_0563:
        description "chapters/1/script-ch1_3.rpy:399 そうなの、全然関係ないの。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "そうなの、全然関係ないの。" timeout 60.0
        assert "そうなの、全然関係ないの。"
    testcase d_0564:
        description "chapters/1/script-ch1_3.rpy:404 なんでそう思うんだ?俺は道で倒れてたあの娘を偶然助けただけだろ?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "なんでそう思うんだ?俺は道で倒れてたあの娘を偶然助けただけだろ?" timeout 60.0
        assert "なんでそう思うんだ?俺は道で倒れてたあの娘を偶然助けただけだろ?"
    testcase d_0565:
        description "chapters/1/script-ch1_3.rpy:408 本当に偶然なのかしらねえ?実は示し合わせて、学院に引き入れるためのお芝居......とか"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "本当に偶然なのかしらねえ?実は示し合わせて、学院に引き入れるためのお芝居......とか?" timeout 60.0
        assert "本当に偶然なのかしらねえ?実は示し合わせて、学院に引き入れるためのお芝居......とか?"
    testcase d_0566:
        description "chapters/1/script-ch1_3.rpy:411 なんで、そんな面倒なことしなくちゃならねえんだよ。第一ルイズが反対するだろ?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "なんで、そんな面倒なことしなくちゃならねえんだよ。第一ルイズが反対するだろ?" timeout 60.0
        assert "なんで、そんな面倒なことしなくちゃならねえんだよ。第一ルイズが反対するだろ?"
    testcase d_0567:
        description "chapters/1/script-ch1_3.rpy:415 ふーん?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "ふーん?" timeout 60.0
        assert "ふーん?"
    testcase d_0568:
        description "chapters/1/script-ch1_3.rpy:419 信じろよ!"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "信じろよ!" timeout 60.0
        assert "信じろよ!"
    testcase d_0569:
        description "chapters/1/script-ch1_3.rpy:423 そ、そんなはずないだろ?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "そ、そんなはずないだろ?" timeout 60.0
        assert "そ、そんなはずないだろ?"
    testcase d_0570:
        description "chapters/1/script-ch1_3.rpy:427 あら、違うの?あたしのカンは結構当たるんだけどなぁ......。それともルイズのことが好"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "あら、違うの?あたしのカンは結構当たるんだけどなぁ......。それともルイズのことが好きとか?" timeout 60.0
        assert "あら、違うの?あたしのカンは結構当たるんだけどなぁ......。それともルイズのことが好きとか?"
    testcase d_0571:
        description "chapters/1/script-ch1_3.rpy:432 ち、違うって。ルイズともそんなことないって。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "ち、違うって。ルイズともそんなことないって。" timeout 60.0
        assert "ち、違うって。ルイズともそんなことないって。"
    testcase d_0572:
        description "chapters/1/script-ch1_3.rpy:436 あら、じゃあ、あのメイド?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "あら、じゃあ、あのメイド?" timeout 60.0
        assert "あら、じゃあ、あのメイド?"
    testcase d_0573:
        description "chapters/1/script-ch1_3.rpy:440 そーれーもーちーがーうー!"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "そーれーもーちーがーうー!" timeout 60.0
        assert "そーれーもーちーがーうー!"
    testcase d_0574:
        description "chapters/1/script-ch1_3.rpy:444 ふっふーん。そうね、今日はこれ以上追求しないことにしておくわ。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "ふっふーん。そうね、今日はこれ以上追求しないことにしておくわ。" timeout 60.0
        assert "ふっふーん。そうね、今日はこれ以上追求しないことにしておくわ。"
    testcase d_0575:
        description "chapters/1/script-ch1_3.rpy:448 今日は......ってあたりが妙に怖いんですけど。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "今日は......ってあたりが妙に怖いんですけど。" timeout 60.0
        assert "今日は......ってあたりが妙に怖いんですけど。"
    testcase d_0576:
        description "chapters/1/script-ch1_3.rpy:452 細かいことは気にしないで。わたし、こう見えても口は固いのよ?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "細かいことは気にしないで。わたし、こう見えても口は固いのよ?" timeout 60.0
        assert "細かいことは気にしないで。わたし、こう見えても口は固いのよ?"
    testcase d_0577:
        description "chapters/1/script-ch1_3.rpy:455 あの娘のことも、ちゃんと黙っておくから。それは安心してちょうだいな。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "あの娘のことも、ちゃんと黙っておくから。それは安心してちょうだいな。" timeout 60.0
        assert "あの娘のことも、ちゃんと黙っておくから。それは安心してちょうだいな。"
    testcase d_0578:
        description "chapters/1/script-ch1_3.rpy:459 はいはい。それじゃあ、わたしは部屋に戻るわ。おやすみなさいね。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "はいはい。それじゃあ、わたしは部屋に戻るわ。おやすみなさいね。" timeout 60.0
        assert "はいはい。それじゃあ、わたしは部屋に戻るわ。おやすみなさいね。"
    testcase d_0579:
        description "chapters/1/script-ch1_3.rpy:462 はいはい。それじゃあ、わたしは部屋に戻るわ。おやすみなさいね。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "はいはい。それじゃあ、わたしは部屋に戻るわ。おやすみなさいね。" timeout 60.0
        assert "はいはい。それじゃあ、わたしは部屋に戻るわ。おやすみなさいね。"
    testcase d_0580:
        description "chapters/1/script-ch1_3.rpy:466 ふう、やれやれ。でも、本当に大丈夫なのかなぁ......。"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until "ふう、やれやれ。でも、本当に大丈夫なのかなぁ......。" timeout 60.0
        assert "ふう、やれやれ。でも、本当に大丈夫なのかなぁ......。"
    testcase d_0581:
        description "chapters/1/script-ch1_4.rpy:5 さぁて、今日も寝るとしますか。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "さぁて、今日も寝るとしますか。" timeout 60.0
        assert "さぁて、今日も寝るとしますか。"
    testcase d_0582:
        description "chapters/1/script-ch1_4.rpy:9 ちょっとサイト。なに、部屋の隅に行ってんのよ。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "ちょっとサイト。なに、部屋の隅に行ってんのよ。" timeout 60.0
        assert "ちょっとサイト。なに、部屋の隅に行ってんのよ。"
    testcase d_0583:
        description "chapters/1/script-ch1_4.rpy:12 へ?だって、俺の寝床は床のワラ......。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "へ?だって、俺の寝床は床のワラ......。" timeout 60.0
        assert "へ?だって、俺の寝床は床のワラ......。"
    testcase d_0584:
        description "chapters/1/script-ch1_4.rpy:16 す、隅っこでいいなら、一緒にベッドを使わせてあげるわよ!"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "す、隅っこでいいなら、一緒にベッドを使わせてあげるわよ!" timeout 60.0
        assert "す、隅っこでいいなら、一緒にベッドを使わせてあげるわよ!"
    testcase d_0585:
        description "chapters/1/script-ch1_4.rpy:19 え......いいの?"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "え......いいの?" timeout 60.0
        assert "え......いいの?"
    testcase d_0586:
        description "chapters/1/script-ch1_4.rpy:23 いいの!わたしがそう言ってるんだから、さっさとベッドに入りなさいよ。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "いいの!わたしがそう言ってるんだから、さっさとベッドに入りなさいよ。" timeout 60.0
        assert "いいの!わたしがそう言ってるんだから、さっさとベッドに入りなさいよ。"
    testcase d_0587:
        description "chapters/1/script-ch1_4.rpy:27 あ、ああ......うん。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "あ、ああ......うん。" timeout 60.0
        assert "あ、ああ......うん。"
    testcase d_0588:
        description "chapters/1/script-ch1_4.rpy:30 (召喚されたばかりの頃は、 使い魔なんだからって言われて、 ワラを敷いて寝てたのに..."
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "(召喚されたばかりの頃は、 使い魔なんだからって言われて、 ワラを敷いて寝てたのに......)" timeout 60.0
        assert "(召喚されたばかりの頃は、 使い魔なんだからって言われて、 ワラを敷いて寝てたのに......)"
    testcase d_0589:
        description "chapters/1/script-ch1_4.rpy:31 (ルイズと一緒のベッドでだなんて!)"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "(ルイズと一緒のベッドでだなんて!)" timeout 60.0
        assert "(ルイズと一緒のベッドでだなんて!)"
    testcase d_0590:
        description "chapters/1/script-ch1_4.rpy:32 (これは、俺にそこはかとなく気があるって ことなのか? それとも逆に、俺は対象外ってこと"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "(これは、俺にそこはかとなく気があるって ことなのか? それとも逆に、俺は対象外ってこと?)" timeout 60.0
        assert "(これは、俺にそこはかとなく気があるって ことなのか? それとも逆に、俺は対象外ってこと?)"
    testcase d_0591:
        description "chapters/1/script-ch1_4.rpy:33 (......。 でもまあ、温かいベッドで寝られるのは 単純に幸せだよな、うん)"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "(......。 でもまあ、温かいベッドで寝られるのは 単純に幸せだよな、うん)" timeout 60.0
        assert "(......。 でもまあ、温かいベッドで寝られるのは 単純に幸せだよな、うん)"
    testcase d_0592:
        description "chapters/1/script-ch1_4.rpy:36 何をブツブツ言ってるのよ。ほら、さっさと寝るわよ!"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "何をブツブツ言ってるのよ。ほら、さっさと寝るわよ!" timeout 60.0
        assert "何をブツブツ言ってるのよ。ほら、さっさと寝るわよ!"
    testcase d_0593:
        description "chapters/1/script-ch1_4.rpy:39 う、うん。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "う、うん。" timeout 60.0
        assert "う、うん。"
    testcase d_0594:
        description "chapters/1/script-ch1_4.rpy:46 ちょっと......あんまりもぞもぞ動かないでよ。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "ちょっと......あんまりもぞもぞ動かないでよ。" timeout 60.0
        assert "ちょっと......あんまりもぞもぞ動かないでよ。"
    testcase d_0595:
        description "chapters/1/script-ch1_4.rpy:49 あ、ごめん。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "あ、ごめん。" timeout 60.0
        assert "あ、ごめん。"
    testcase d_0596:
        description "chapters/1/script-ch1_4.rpy:52 別に......少しくらい、いいけど。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "別に......少しくらい、いいけど。" timeout 60.0
        assert "別に......少しくらい、いいけど。"
    testcase d_0597:
        description "chapters/1/script-ch1_4.rpy:55 こうすると、月がよく見えるからさ......。つい。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "こうすると、月がよく見えるからさ......。つい。" timeout 60.0
        assert "こうすると、月がよく見えるからさ......。つい。"
    testcase d_0598:
        description "chapters/1/script-ch1_4.rpy:58 な、なによ......急に変なこと言い出して。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "な、なによ......急に変なこと言い出して。" timeout 60.0
        assert "な、なによ......急に変なこと言い出して。"
    testcase d_0599:
        description "chapters/1/script-ch1_4.rpy:62 ルイズ。この世界には月が2つあるんだよな。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "ルイズ。この世界には月が2つあるんだよな。" timeout 60.0
        assert "ルイズ。この世界には月が2つあるんだよな。"
    testcase d_0600:
        description "chapters/1/script-ch1_4.rpy:65 そうよ。当たり前のこと言わないでよ。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "そうよ。当たり前のこと言わないでよ。" timeout 60.0
        assert "そうよ。当たり前のこと言わないでよ。"
    testcase d_0601:
        description "chapters/1/script-ch1_4.rpy:68 そうだよなあ。おまえには、当たり前のことなんだよな。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "そうだよなあ。おまえには、当たり前のことなんだよな。" timeout 60.0
        assert "そうだよなあ。おまえには、当たり前のことなんだよな。"
    testcase d_0602:
        description "chapters/1/script-ch1_4.rpy:71 もう......変なの。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "もう......変なの。" timeout 60.0
        assert "もう......変なの。"
    testcase d_0603:
        description "chapters/1/script-ch1_4.rpy:73 (そう、ルイズには当たり前のことだけど、 月が2つあるのは、俺にとっては当たり前 じゃな"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "(そう、ルイズには当たり前のことだけど、 月が2つあるのは、俺にとっては当たり前 じゃないんだ)" timeout 60.0
        assert "(そう、ルイズには当たり前のことだけど、 月が2つあるのは、俺にとっては当たり前 じゃないんだ)"
    testcase d_0604:
        description "chapters/1/script-ch1_4.rpy:74 (改めて思うけど、ここは異世界なんだな)"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "(改めて思うけど、ここは異世界なんだな)" timeout 60.0
        assert "(改めて思うけど、ここは異世界なんだな)"
    testcase d_0605:
        description "chapters/1/script-ch1_4.rpy:75 (その異世界にクラスメイトが現れた......。 一体、どういうことなんだろう....."
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "(その異世界にクラスメイトが現れた......。 一体、どういうことなんだろう......)" timeout 60.0
        assert "(その異世界にクラスメイトが現れた......。 一体、どういうことなんだろう......)"
    testcase d_0606:
        description "chapters/1/script-ch1_4.rpy:78 ......。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0607:
        description "chapters/1/script-ch1_4.rpy:81 ......ねえ、サイト?起きてる?"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "......ねえ、サイト?起きてる?" timeout 60.0
        assert "......ねえ、サイト?起きてる?"
    testcase d_0608:
        description "chapters/1/script-ch1_4.rpy:84 すぅ......すぅ......。"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "すぅ......すぅ......。" timeout 60.0
        assert "すぅ......すぅ......。"
    testcase d_0609:
        description "chapters/1/script-ch1_4.rpy:87 寝ちゃった......の?"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "寝ちゃった......の?" timeout 60.0
        assert "寝ちゃった......の?"
    testcase d_0610:
        description "chapters/1/script-ch1_4.rpy:90 ......もう!いいわよ、わたしも寝ちゃうから!"
        $ qa_reset_state()
        run Jump("ch1_4")
        advance until "......もう!いいわよ、わたしも寝ちゃうから!" timeout 60.0
        assert "......もう!いいわよ、わたしも寝ちゃうから!"
    testcase d_0611:
        description "chapters/1/script-ch1_5.rpy:5 んー......ふああ。もう朝かー......今、何時だろ?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "んー......ふああ。もう朝かー......今、何時だろ?" timeout 60.0
        assert "んー......ふああ。もう朝かー......今、何時だろ?"
    testcase d_0612:
        description "chapters/1/script-ch1_5.rpy:8 ルイズが起きる前に、洗顔の準備でもしなきゃ......。ふああ。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ルイズが起きる前に、洗顔の準備でもしなきゃ......。ふああ。" timeout 60.0
        assert "ルイズが起きる前に、洗顔の準備でもしなきゃ......。ふああ。"
    testcase d_0613:
        description "chapters/1/script-ch1_5.rpy:11 ああ...。でも、久しぶりのベッドが心地よくて...、起きることができない......。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ああ...。でも、久しぶりのベッドが心地よくて...、起きることができない......。" timeout 60.0
        assert "ああ...。でも、久しぶりのベッドが心地よくて...、起きることができない......。"
    testcase d_0614:
        description "chapters/1/script-ch1_5.rpy:20 え......?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "え......?" timeout 60.0
        assert "え......?"
    testcase d_0615:
        description "chapters/1/script-ch1_5.rpy:23 おはようございます、サイトさん。ミス・ヴァリエール。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "おはようございます、サイトさん。ミス・ヴァリエール。" timeout 60.0
        assert "おはようございます、サイトさん。ミス・ヴァリエール。"
    testcase d_0616:
        description "chapters/1/script-ch1_5.rpy:26 え、シエスタ?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "え、シエスタ?" timeout 60.0
        assert "え、シエスタ?"
    testcase d_0617:
        description "chapters/1/script-ch1_5.rpy:28 (って、俺まだルイズと一緒のベッドで 寝てるわけですがー!!)"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "(って、俺まだルイズと一緒のベッドで 寝てるわけですがー!!)" timeout 60.0
        assert "(って、俺まだルイズと一緒のベッドで 寝てるわけですがー!!)"
    testcase d_0618:
        description "chapters/1/script-ch1_5.rpy:31 朝早くにすみません、実は昨夜の......。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "朝早くにすみません、実は昨夜の......。" timeout 60.0
        assert "朝早くにすみません、実は昨夜の......。"
    testcase d_0619:
        description "chapters/1/script-ch1_5.rpy:36 ......。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0620:
        description "chapters/1/script-ch1_5.rpy:39 あ......お、おはよう......シエスタ......。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "あ......お、おはよう......シエスタ......。" timeout 60.0
        assert "あ......お、おはよう......シエスタ......。"
    testcase d_0621:
        description "chapters/1/script-ch1_5.rpy:42 2人が同じベッドで......。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "2人が同じベッドで......。" timeout 60.0
        assert "2人が同じベッドで......。"
    testcase d_0622:
        description "chapters/1/script-ch1_5.rpy:45 あーいや待った!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "あーいや待った!" timeout 60.0
        assert "あーいや待った!"
    testcase d_0623:
        description "chapters/1/script-ch1_5.rpy:48 どんな誤解をしてるのか分からないけど、シエスタが想像してるようなラブとか、萌えとか、そん"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "どんな誤解をしてるのか分からないけど、シエスタが想像してるようなラブとか、萌えとか、そんなことぜんぜんないから。" timeout 60.0
        assert "どんな誤解をしてるのか分からないけど、シエスタが想像してるようなラブとか、萌えとか、そんなことぜんぜんないから。"
    testcase d_0624:
        description "chapters/1/script-ch1_5.rpy:51 俺の本来の寝床であるところのワラじゃ寝づらいだろ?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "俺の本来の寝床であるところのワラじゃ寝づらいだろ?" timeout 60.0
        assert "俺の本来の寝床であるところのワラじゃ寝づらいだろ?"
    testcase d_0625:
        description "chapters/1/script-ch1_5.rpy:54 そこで俺のご主人様がベッドの隅っこに入りなさいーっ、ていうから入ったわけで......。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "そこで俺のご主人様がベッドの隅っこに入りなさいーっ、ていうから入ったわけで......。" timeout 60.0
        assert "そこで俺のご主人様がベッドの隅っこに入りなさいーっ、ていうから入ったわけで......。"
    testcase d_0626:
        description "chapters/1/script-ch1_5.rpy:57 ほら、言うこと聞かないとお仕置きされるだろ、俺。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ほら、言うこと聞かないとお仕置きされるだろ、俺。" timeout 60.0
        assert "ほら、言うこと聞かないとお仕置きされるだろ、俺。"
    testcase d_0627:
        description "chapters/1/script-ch1_5.rpy:60 だから嫌だなーとは思ったけど、一緒のベッドに入ったわけ。いやー、困ったなぁ......と"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "だから嫌だなーとは思ったけど、一緒のベッドに入ったわけ。いやー、困ったなぁ......とか。" timeout 60.0
        assert "だから嫌だなーとは思ったけど、一緒のベッドに入ったわけ。いやー、困ったなぁ......とか。"
    testcase d_0628:
        description "chapters/1/script-ch1_5.rpy:66 ......へえ?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "......へえ?" timeout 60.0
        assert "......へえ?"
    testcase d_0629:
        description "chapters/1/script-ch1_5.rpy:68 (こ、怖い......笑顔のままなのが怖い......)"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "(こ、怖い......笑顔のままなのが怖い......)" timeout 60.0
        assert "(こ、怖い......笑顔のままなのが怖い......)"
    testcase d_0630:
        description "chapters/1/script-ch1_5.rpy:71 そこまでは分かりました。でしたら、サイトさんの服を掴んでいる、それは?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "そこまでは分かりました。でしたら、サイトさんの服を掴んでいる、それは?" timeout 60.0
        assert "そこまでは分かりました。でしたら、サイトさんの服を掴んでいる、それは?"
    testcase d_0631:
        description "chapters/1/script-ch1_5.rpy:74 えっ!?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "えっ!?" timeout 60.0
        assert "えっ!?"
    testcase d_0632:
        description "chapters/1/script-ch1_5.rpy:76 (ななな、なんでルイズのやつ、 俺の服を掴みながら寝てるんだ!?)"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "(ななな、なんでルイズのやつ、 俺の服を掴みながら寝てるんだ!?)" timeout 60.0
        assert "(ななな、なんでルイズのやつ、 俺の服を掴みながら寝てるんだ!?)"
    testcase d_0633:
        description "chapters/1/script-ch1_5.rpy:79 こっ、こここ!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "こっ、こここ!" timeout 60.0
        assert "こっ、こここ!"
    testcase d_0634:
        description "chapters/1/script-ch1_5.rpy:83 はい?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "はい?" timeout 60.0
        assert "はい?"
    testcase d_0635:
        description "chapters/1/script-ch1_5.rpy:86 これはだなあ......。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "これはだなあ......。" timeout 60.0
        assert "これはだなあ......。"
    testcase d_0636:
        description "chapters/1/script-ch1_5.rpy:92 ルイズのやつが寝ぼけて、俺のことを掴んでるだけで......。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ルイズのやつが寝ぼけて、俺のことを掴んでるだけで......。" timeout 60.0
        assert "ルイズのやつが寝ぼけて、俺のことを掴んでるだけで......。"
    testcase d_0637:
        description "chapters/1/script-ch1_5.rpy:95 このままだと一生ベッドから出られないかもなー、てへ......。とか......どうっす"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "このままだと一生ベッドから出られないかもなー、てへ......。とか......どうっすか?" timeout 60.0
        assert "このままだと一生ベッドから出られないかもなー、てへ......。とか......どうっすか?"
    testcase d_0638:
        description "chapters/1/script-ch1_5.rpy:98 それは大変ですね。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "それは大変ですね。" timeout 60.0
        assert "それは大変ですね。"
    testcase d_0639:
        description "chapters/1/script-ch1_5.rpy:101 一体どうやって、あのミス・ヴァリエールの気を引かせたのかなぁ......。気になるなぁ。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "一体どうやって、あのミス・ヴァリエールの気を引かせたのかなぁ......。気になるなぁ。" timeout 60.0
        assert "一体どうやって、あのミス・ヴァリエールの気を引かせたのかなぁ......。気になるなぁ。"
    testcase d_0640:
        description "chapters/1/script-ch1_5.rpy:104 シ、シエスタ。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "シ、シエスタ。" timeout 60.0
        assert "シ、シエスタ。"
    testcase d_0641:
        description "chapters/1/script-ch1_5.rpy:107 ううーん......。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ううーん......。" timeout 60.0
        assert "ううーん......。"
    testcase d_0642:
        description "chapters/1/script-ch1_5.rpy:110 あ、ルイズも起きたか?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "あ、ルイズも起きたか?" timeout 60.0
        assert "あ、ルイズも起きたか?"
    testcase d_0643:
        description "chapters/1/script-ch1_5.rpy:113 ん......ふわああ......。あれ、サイト......?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ん......ふわああ......。あれ、サイト......?" timeout 60.0
        assert "ん......ふわああ......。あれ、サイト......?"
    testcase d_0644:
        description "chapters/1/script-ch1_5.rpy:119 ここは、第三者の証言をもって俺の無実を証明しようと考える次第であります!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ここは、第三者の証言をもって俺の無実を証明しようと考える次第であります!" timeout 60.0
        assert "ここは、第三者の証言をもって俺の無実を証明しようと考える次第であります!"
    testcase d_0645:
        description "chapters/1/script-ch1_5.rpy:122 第三者......って、今この部屋にはサイトさんとわたし。ミス・ヴァリエールしかいません"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "第三者......って、今この部屋にはサイトさんとわたし。ミス・ヴァリエールしかいませんよ。" timeout 60.0
        assert "第三者......って、今この部屋にはサイトさんとわたし。ミス・ヴァリエールしかいませんよ。"
    testcase d_0646:
        description "chapters/1/script-ch1_5.rpy:125 俺の相棒がいるんだよ。おーいデルフ!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "俺の相棒がいるんだよ。おーいデルフ!" timeout 60.0
        assert "俺の相棒がいるんだよ。おーいデルフ!"
    testcase d_0647:
        description "chapters/1/script-ch1_5.rpy:128 なんだよ、相棒。こんな朝っぱらから、俺っちになんの用だい。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "なんだよ、相棒。こんな朝っぱらから、俺っちになんの用だい。" timeout 60.0
        assert "なんだよ、相棒。こんな朝っぱらから、俺っちになんの用だい。"
    testcase d_0648:
        description "chapters/1/script-ch1_5.rpy:131 って、なんでえ。貴族の娘っこの部屋で、村娘と逢い引きかい?相棒も相変わらず命知らずだねえ"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "って、なんでえ。貴族の娘っこの部屋で、村娘と逢い引きかい?相棒も相変わらず命知らずだねえ。" timeout 60.0
        assert "って、なんでえ。貴族の娘っこの部屋で、村娘と逢い引きかい?相棒も相変わらず命知らずだねえ。"
    testcase d_0649:
        description "chapters/1/script-ch1_5.rpy:134 え、ええっ!?そんな、わたしまだ心の準備が!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "え、ええっ!?そんな、わたしまだ心の準備が!" timeout 60.0
        assert "え、ええっ!?そんな、わたしまだ心の準備が!"
    testcase d_0650:
        description "chapters/1/script-ch1_5.rpy:140 違う!人聞きの悪いこと言うな!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "違う!人聞きの悪いこと言うな!" timeout 60.0
        assert "違う!人聞きの悪いこと言うな!"
    testcase d_0651:
        description "chapters/1/script-ch1_5.rpy:143 ちぇ、つまらねぇなぁ。それで?実際、なんの用なんだ?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ちぇ、つまらねぇなぁ。それで?実際、なんの用なんだ?" timeout 60.0
        assert "ちぇ、つまらねぇなぁ。それで?実際、なんの用なんだ?"
    testcase d_0652:
        description "chapters/1/script-ch1_5.rpy:146 この部屋の様子をずっと見てたよな?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "この部屋の様子をずっと見てたよな?" timeout 60.0
        assert "この部屋の様子をずっと見てたよな?"
    testcase d_0653:
        description "chapters/1/script-ch1_5.rpy:149 そりゃ、まあな。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "そりゃ、まあな。" timeout 60.0
        assert "そりゃ、まあな。"
    testcase d_0654:
        description "chapters/1/script-ch1_5.rpy:152 すまないけど。俺の無実をシエスタに証明してくれないか。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "すまないけど。俺の無実をシエスタに証明してくれないか。" timeout 60.0
        assert "すまないけど。俺の無実をシエスタに証明してくれないか。"
    testcase d_0655:
        description "chapters/1/script-ch1_5.rpy:155 へ?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0656:
        description "chapters/1/script-ch1_5.rpy:158 頼む。俺の名誉がかかってるんだ。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "頼む。俺の名誉がかかってるんだ。" timeout 60.0
        assert "頼む。俺の名誉がかかってるんだ。"
    testcase d_0657:
        description "chapters/1/script-ch1_5.rpy:161 なんとまあ。相変わらず律儀な相棒だねえ。ま、いいか。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "なんとまあ。相変わらず律儀な相棒だねえ。ま、いいか。" timeout 60.0
        assert "なんとまあ。相変わらず律儀な相棒だねえ。ま、いいか。"
    testcase d_0658:
        description "chapters/1/script-ch1_5.rpy:164 貴族の娘っこが、相棒にベッドの使用を許可したんだよ。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "貴族の娘っこが、相棒にベッドの使用を許可したんだよ。" timeout 60.0
        assert "貴族の娘っこが、相棒にベッドの使用を許可したんだよ。"
    testcase d_0659:
        description "chapters/1/script-ch1_5.rpy:167 隅っこでいいなら一緒にベッドを使わせてあげるってな。こいつぁ嘘じゃねえ。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "隅っこでいいなら一緒にベッドを使わせてあげるってな。こいつぁ嘘じゃねえ。" timeout 60.0
        assert "隅っこでいいなら一緒にベッドを使わせてあげるってな。こいつぁ嘘じゃねえ。"
    testcase d_0660:
        description "chapters/1/script-ch1_5.rpy:170 ......本当なんですね?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "......本当なんですね?" timeout 60.0
        assert "......本当なんですね?"
    testcase d_0661:
        description "chapters/1/script-ch1_5.rpy:173 うん、うん!本当なんだよ、信じてくれよう!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "うん、うん!本当なんだよ、信じてくれよう!" timeout 60.0
        assert "うん、うん!本当なんだよ、信じてくれよう!"
    testcase d_0662:
        description "chapters/1/script-ch1_5.rpy:176 ま、もちろん。相棒がどんな下心でベッドに入ったのかまでは、俺の関知するところじゃねえけど"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ま、もちろん。相棒がどんな下心でベッドに入ったのかまでは、俺の関知するところじゃねえけど。" timeout 60.0
        assert "ま、もちろん。相棒がどんな下心でベッドに入ったのかまでは、俺の関知するところじゃねえけど。"
    testcase d_0663:
        description "chapters/1/script-ch1_5.rpy:179 だからっ!そこで余計なことを言わない!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "だからっ!そこで余計なことを言わない!" timeout 60.0
        assert "だからっ!そこで余計なことを言わない!"
    testcase d_0664:
        description "chapters/1/script-ch1_5.rpy:182 ううーん......。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ううーん......。" timeout 60.0
        assert "ううーん......。"
    testcase d_0665:
        description "chapters/1/script-ch1_5.rpy:185 あ?ルイズ、起きたのか?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "あ?ルイズ、起きたのか?" timeout 60.0
        assert "あ?ルイズ、起きたのか?"
    testcase d_0666:
        description "chapters/1/script-ch1_5.rpy:188 ふわああ......。もう、朝からうるさいわよサイト。おかげで目が覚めちゃったじゃ..."
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ふわああ......。もう、朝からうるさいわよサイト。おかげで目が覚めちゃったじゃ......。" timeout 60.0
        assert "ふわああ......。もう、朝からうるさいわよサイト。おかげで目が覚めちゃったじゃ......。"
    testcase d_0667:
        description "chapters/1/script-ch1_5.rpy:194 え、えーと。こういう場合は俺が言うより、ルイズ本人に説明させた方がいいよな、うん。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "え、えーと。こういう場合は俺が言うより、ルイズ本人に説明させた方がいいよな、うん。" timeout 60.0
        assert "え、えーと。こういう場合は俺が言うより、ルイズ本人に説明させた方がいいよな、うん。"
    testcase d_0668:
        description "chapters/1/script-ch1_5.rpy:197 おい、ルイズ、ルイズ!頼むから起きてこの状況を説明してくれ!っていうか俺の冤罪を証明して"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "おい、ルイズ、ルイズ!頼むから起きてこの状況を説明してくれ!っていうか俺の冤罪を証明してくれ!" timeout 60.0
        assert "おい、ルイズ、ルイズ!頼むから起きてこの状況を説明してくれ!っていうか俺の冤罪を証明してくれ!"
    testcase d_0669:
        description "chapters/1/script-ch1_5.rpy:200 ん、んー......。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ん、んー......。" timeout 60.0
        assert "ん、んー......。"
    testcase d_0670:
        description "chapters/1/script-ch1_5.rpy:203 ルイズ!こらー起きろー!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ルイズ!こらー起きろー!" timeout 60.0
        assert "ルイズ!こらー起きろー!"
    testcase d_0671:
        description "chapters/1/script-ch1_5.rpy:206 ううーん......。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ううーん......。" timeout 60.0
        assert "ううーん......。"
    testcase d_0672:
        description "chapters/1/script-ch1_5.rpy:209 !!!!!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "!!!!!" timeout 60.0
        assert "!!!!!"
    testcase d_0673:
        description "chapters/1/script-ch1_5.rpy:215 ルっ、ルイズ!?ちょっと待て、寝ぼけるにもほどがあるだろ!抱きつくな、ギュッってするな!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ルっ、ルイズ!?ちょっと待て、寝ぼけるにもほどがあるだろ!抱きつくな、ギュッってするな!" timeout 60.0
        assert "ルっ、ルイズ!?ちょっと待て、寝ぼけるにもほどがあるだろ!抱きつくな、ギュッってするな!"
    testcase d_0674:
        description "chapters/1/script-ch1_5.rpy:218 サ......サイトさん......。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "サ......サイトさん......。" timeout 60.0
        assert "サ......サイトさん......。"
    testcase d_0675:
        description "chapters/1/script-ch1_5.rpy:221 !!!!!待ってシエスタ、本当に誤解なんだ!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "!!!!!待ってシエスタ、本当に誤解なんだ!" timeout 60.0
        assert "!!!!!待ってシエスタ、本当に誤解なんだ!"
    testcase d_0676:
        description "chapters/1/script-ch1_5.rpy:224 あのミス・ヴァリエールと、そこまで親密な仲になっていただなんて......。わたし、全然"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "あのミス・ヴァリエールと、そこまで親密な仲になっていただなんて......。わたし、全然知りませんでした。" timeout 60.0
        assert "あのミス・ヴァリエールと、そこまで親密な仲になっていただなんて......。わたし、全然知りませんでした。"
    testcase d_0677:
        description "chapters/1/script-ch1_5.rpy:226 (俺はどうしたらいいんだー!?)"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "(俺はどうしたらいいんだー!?)" timeout 60.0
        assert "(俺はどうしたらいいんだー!?)"
    testcase d_0678:
        description "chapters/1/script-ch1_5.rpy:229 ん......ふわああ......。あれ、サイト......?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "ん......ふわああ......。あれ、サイト......?" timeout 60.0
        assert "ん......ふわああ......。あれ、サイト......?"
    testcase d_0679:
        description "chapters/1/script-ch1_5.rpy:237 ......って、ええっ!?あんたなんでわたしに抱きついてんのよーっ!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "......って、ええっ!?あんたなんでわたしに抱きついてんのよーっ!" timeout 60.0
        assert "......って、ええっ!?あんたなんでわたしに抱きついてんのよーっ!"
    testcase d_0680:
        description "chapters/1/script-ch1_5.rpy:240 えええっ!?ち、違......!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "えええっ!?ち、違......!" timeout 60.0
        assert "えええっ!?ち、違......!"
    testcase d_0681:
        description "chapters/1/script-ch1_5.rpy:246 と、とりあえず、俺の濡れ衣ははらせたよな?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "と、とりあえず、俺の濡れ衣ははらせたよな?" timeout 60.0
        assert "と、とりあえず、俺の濡れ衣ははらせたよな?"
    testcase d_0682:
        description "chapters/1/script-ch1_5.rpy:249 は、はい......疑ったりして、申し訳ございません。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "は、はい......疑ったりして、申し訳ございません。" timeout 60.0
        assert "は、はい......疑ったりして、申し訳ございません。"
    testcase d_0683:
        description "chapters/1/script-ch1_5.rpy:253 もう、そのことはいいでしょ、別に!それより、なんでシエスタがわたしの部屋にいるのよっ!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "もう、そのことはいいでしょ、別に!それより、なんでシエスタがわたしの部屋にいるのよっ!" timeout 60.0
        assert "もう、そのことはいいでしょ、別に!それより、なんでシエスタがわたしの部屋にいるのよっ!"
    testcase d_0684:
        description "chapters/1/script-ch1_5.rpy:262 ......って、ええっ!?なんでシエスタがわたしの部屋にいるのよっ!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "......って、ええっ!?なんでシエスタがわたしの部屋にいるのよっ!" timeout 60.0
        assert "......って、ええっ!?なんでシエスタがわたしの部屋にいるのよっ!"
    testcase d_0685:
        description "chapters/1/script-ch1_5.rpy:264 (そう言えば、なんでシエスタがこんな時間に 来たんだろう?)"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "(そう言えば、なんでシエスタがこんな時間に 来たんだろう?)" timeout 60.0
        assert "(そう言えば、なんでシエスタがこんな時間に 来たんだろう?)"
    testcase d_0686:
        description "chapters/1/script-ch1_5.rpy:268 そうです。あの娘のことで来たんです。"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "そうです。あの娘のことで来たんです。" timeout 60.0
        assert "そうです。あの娘のことで来たんです。"
    testcase d_0687:
        description "chapters/1/script-ch1_5.rpy:272 へ?"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0688:
        description "chapters/1/script-ch1_5.rpy:275 あの娘がさっき目を覚ましたんです。それでわたし、サイトさんとミス・ヴァリエールにお知らせ"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "あの娘がさっき目を覚ましたんです。それでわたし、サイトさんとミス・ヴァリエールにお知らせしようと思って......。" timeout 60.0
        assert "あの娘がさっき目を覚ましたんです。それでわたし、サイトさんとミス・ヴァリエールにお知らせしようと思って......。"
    testcase d_0689:
        description "chapters/1/script-ch1_5.rpy:279 本当!?分かった、すぐに行くよ!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "本当!?分かった、すぐに行くよ!" timeout 60.0
        assert "本当!?分かった、すぐに行くよ!"
    testcase d_0690:
        description "chapters/1/script-ch1_5.rpy:283 え、あ、ちょっとサイト!?わたしが着替えるまで待ちなさいよ!!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "え、あ、ちょっとサイト!?わたしが着替えるまで待ちなさいよ!!" timeout 60.0
        assert "え、あ、ちょっとサイト!?わたしが着替えるまで待ちなさいよ!!"
    testcase d_0691:
        description "chapters/1/script-ch1_5.rpy:287 あ、サイトさん。待ってください!"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until "あ、サイトさん。待ってください!" timeout 60.0
        assert "あ、サイトさん。待ってください!"
    testcase d_0692:
        description "chapters/1/script-ch1_6.rpy:6 な、なあ、君はどこから来たんだ?名前は?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "な、なあ、君はどこから来たんだ?名前は?" timeout 60.0
        assert "な、なあ、君はどこから来たんだ?名前は?"
    testcase d_0693:
        description "chapters/1/script-ch1_6.rpy:9 はい!?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "はい!?" timeout 60.0
        assert "はい!?"
    testcase d_0694:
        description "chapters/1/script-ch1_6.rpy:12 俺と同じ世界から来たのか?きみも日本人なのか?もしかして、俺のクラスメイトの?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "俺と同じ世界から来たのか?きみも日本人なのか?もしかして、俺のクラスメイトの?" timeout 60.0
        assert "俺と同じ世界から来たのか?きみも日本人なのか?もしかして、俺のクラスメイトの?"
    testcase d_0695:
        description "chapters/1/script-ch1_6.rpy:15 あ、あの、ちょっと待って......。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "あ、あの、ちょっと待って......。" timeout 60.0
        assert "あ、あの、ちょっと待って......。"
    testcase d_0696:
        description "chapters/1/script-ch1_6.rpy:18 もう、ダーリン。女性にいっぺんに質問するなんて、ぜんぜんダメよ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "もう、ダーリン。女性にいっぺんに質問するなんて、ぜんぜんダメよ。" timeout 60.0
        assert "もう、ダーリン。女性にいっぺんに質問するなんて、ぜんぜんダメよ。"
    testcase d_0697:
        description "chapters/1/script-ch1_6.rpy:22 へ?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0698:
        description "chapters/1/script-ch1_6.rpy:26 もっと優しく。男性が優雅に女性をリードしてあげないとね。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "もっと優しく。男性が優雅に女性をリードしてあげないとね。" timeout 60.0
        assert "もっと優しく。男性が優雅に女性をリードしてあげないとね。"
    testcase d_0699:
        description "chapters/1/script-ch1_6.rpy:30 そ、そうなのか。気をつける。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "そ、そうなのか。気をつける。" timeout 60.0
        assert "そ、そうなのか。気をつける。"
    testcase d_0700:
        description "chapters/1/script-ch1_6.rpy:34 って、ちょっと待った!なあ、キュルケ。なんでここにいるんだ?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "って、ちょっと待った!なあ、キュルケ。なんでここにいるんだ?" timeout 60.0
        assert "って、ちょっと待った!なあ、キュルケ。なんでここにいるんだ?"
    testcase d_0701:
        description "chapters/1/script-ch1_6.rpy:37 やだ、あたしだけじゃないわよ?ほら。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "やだ、あたしだけじゃないわよ?ほら。" timeout 60.0
        assert "やだ、あたしだけじゃないわよ?ほら。"
    testcase d_0702:
        description "chapters/1/script-ch1_6.rpy:40 へ?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0703:
        description "chapters/1/script-ch1_6.rpy:43 ......。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0704:
        description "chapters/1/script-ch1_6.rpy:46 ええと......。ああ、そうそう。彼女、元気になってるみたいね。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ええと......。ああ、そうそう。彼女、元気になってるみたいね。" timeout 60.0
        assert "ええと......。ああ、そうそう。彼女、元気になってるみたいね。"
    testcase d_0705:
        description "chapters/1/script-ch1_6.rpy:50 なんで、朝からこんなに大勢集まってるのよ!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "なんで、朝からこんなに大勢集まってるのよ!" timeout 60.0
        assert "なんで、朝からこんなに大勢集まってるのよ!"
    testcase d_0706:
        description "chapters/1/script-ch1_6.rpy:54 (キュルケはゲルマニア、タバサはガリアから の留学生で、ルイズのクラスメイトだ)"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "(キュルケはゲルマニア、タバサはガリアから の留学生で、ルイズのクラスメイトだ)" timeout 60.0
        assert "(キュルケはゲルマニア、タバサはガリアから の留学生で、ルイズのクラスメイトだ)"
    testcase d_0707:
        description "chapters/1/script-ch1_6.rpy:57 (キュルケは、火の系統の魔法が得意。 二つ名は「微熱のキュルケ」)"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "(キュルケは、火の系統の魔法が得意。 二つ名は「微熱のキュルケ」)" timeout 60.0
        assert "(キュルケは、火の系統の魔法が得意。 二つ名は「微熱のキュルケ」)"
    testcase d_0708:
        description "chapters/1/script-ch1_6.rpy:58 (ルイズとは、家柄だか、出身地やらの いざこざでどうにも仲が悪い)"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "(ルイズとは、家柄だか、出身地やらの いざこざでどうにも仲が悪い)" timeout 60.0
        assert "(ルイズとは、家柄だか、出身地やらの いざこざでどうにも仲が悪い)"
    testcase d_0709:
        description "chapters/1/script-ch1_6.rpy:60 (タバサは風の系統の魔法が得意。 二つ名は「雪風のタバサ」)"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "(タバサは風の系統の魔法が得意。 二つ名は「雪風のタバサ」)" timeout 60.0
        assert "(タバサは風の系統の魔法が得意。 二つ名は「雪風のタバサ」)"
    testcase d_0710:
        description "chapters/1/script-ch1_6.rpy:61 (いつも無口で無表情。 何を考えているのか、分からない。 でも、キュルケとは仲がいいんだ"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "(いつも無口で無表情。 何を考えているのか、分からない。 でも、キュルケとは仲がいいんだよな......)" timeout 60.0
        assert "(いつも無口で無表情。 何を考えているのか、分からない。 でも、キュルケとは仲がいいんだよな......)"
    testcase d_0711:
        description "chapters/1/script-ch1_6.rpy:64 (好奇心旺盛なキュルケはともかく、 いつも黙って本を読んでるタバサが 顔を出すのは珍しい"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "(好奇心旺盛なキュルケはともかく、 いつも黙って本を読んでるタバサが 顔を出すのは珍しいよな)" timeout 60.0
        assert "(好奇心旺盛なキュルケはともかく、 いつも黙って本を読んでるタバサが 顔を出すのは珍しいよな)"
    testcase d_0712:
        description "chapters/1/script-ch1_6.rpy:65 (なんでここに来たんだろう......)"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "(なんでここに来たんだろう......)" timeout 60.0
        assert "(なんでここに来たんだろう......)"
    testcase d_0713:
        description "chapters/1/script-ch1_6.rpy:71 なあ、タバサ。なんでここにいるんだ?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "なあ、タバサ。なんでここにいるんだ?" timeout 60.0
        assert "なあ、タバサ。なんでここにいるんだ?"
    testcase d_0714:
        description "chapters/1/script-ch1_6.rpy:74 ......モンモランシーに聞いて、キュルケに連れて来られた。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "......モンモランシーに聞いて、キュルケに連れて来られた。" timeout 60.0
        assert "......モンモランシーに聞いて、キュルケに連れて来られた。"
    testcase d_0715:
        description "chapters/1/script-ch1_6.rpy:80 明快な返答をありがとう。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "明快な返答をありがとう。" timeout 60.0
        assert "明快な返答をありがとう。"
    testcase d_0716:
        description "chapters/1/script-ch1_6.rpy:83 ......でも、興味はある。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "......でも、興味はある。" timeout 60.0
        assert "......でも、興味はある。"
    testcase d_0717:
        description "chapters/1/script-ch1_6.rpy:86 え、そうなの?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "え、そうなの?" timeout 60.0
        assert "え、そうなの?"
    testcase d_0718:
        description "chapters/1/script-ch1_6.rpy:91 なあ、シエスタ。なんでこんなに人がいるんだ?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "なあ、シエスタ。なんでこんなに人がいるんだ?" timeout 60.0
        assert "なあ、シエスタ。なんでこんなに人がいるんだ?"
    testcase d_0719:
        description "chapters/1/script-ch1_6.rpy:94 わ、わたしにも分かりません。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "わ、わたしにも分かりません。" timeout 60.0
        assert "わ、わたしにも分かりません。"
    testcase d_0720:
        description "chapters/1/script-ch1_6.rpy:100 え、俺達を呼びに来たときはいなかったのか?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "え、俺達を呼びに来たときはいなかったのか?" timeout 60.0
        assert "え、俺達を呼びに来たときはいなかったのか?"
    testcase d_0721:
        description "chapters/1/script-ch1_6.rpy:103 はい。ミス・モンモランシーにはお知らせしましたけど、他の方々は全然......。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "はい。ミス・モンモランシーにはお知らせしましたけど、他の方々は全然......。" timeout 60.0
        assert "はい。ミス・モンモランシーにはお知らせしましたけど、他の方々は全然......。"
    testcase d_0722:
        description "chapters/1/script-ch1_6.rpy:107 ってことは、答えはひとつよね。ねえ、モンモランシー?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ってことは、答えはひとつよね。ねえ、モンモランシー?" timeout 60.0
        assert "ってことは、答えはひとつよね。ねえ、モンモランシー?"
    testcase d_0723:
        description "chapters/1/script-ch1_6.rpy:111 ......ほほほ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "......ほほほ。" timeout 60.0
        assert "......ほほほ。"
    testcase d_0724:
        description "chapters/1/script-ch1_6.rpy:115 まあまあ。事情は知らないけど、なにやら楽しいことになってるようじゃない?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "まあまあ。事情は知らないけど、なにやら楽しいことになってるようじゃない?" timeout 60.0
        assert "まあまあ。事情は知らないけど、なにやら楽しいことになってるようじゃない?"
    testcase d_0725:
        description "chapters/1/script-ch1_6.rpy:118 別に楽しいことなんてないわよ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "別に楽しいことなんてないわよ。" timeout 60.0
        assert "別に楽しいことなんてないわよ。"
    testcase d_0726:
        description "chapters/1/script-ch1_6.rpy:122 ......でも、興味はある。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "......でも、興味はある。" timeout 60.0
        assert "......でも、興味はある。"
    testcase d_0727:
        description "chapters/1/script-ch1_6.rpy:126 え、そうなの?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "え、そうなの?" timeout 60.0
        assert "え、そうなの?"
    testcase d_0728:
        description "chapters/1/script-ch1_6.rpy:131 なあ、ルイズ。なんでこんなに人がいるんだ?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "なあ、ルイズ。なんでこんなに人がいるんだ?" timeout 60.0
        assert "なあ、ルイズ。なんでこんなに人がいるんだ?"
    testcase d_0729:
        description "chapters/1/script-ch1_6.rpy:134 あんたと一緒に来たわたしに、そんなこと分かるわけないでしょ!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "あんたと一緒に来たわたしに、そんなこと分かるわけないでしょ!" timeout 60.0
        assert "あんたと一緒に来たわたしに、そんなこと分かるわけないでしょ!"
    testcase d_0730:
        description "chapters/1/script-ch1_6.rpy:137 うん、そりゃごもっともな言い分だけど、このやり場のない思いを共有できそうなのはルイズだけ"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "うん、そりゃごもっともな言い分だけど、このやり場のない思いを共有できそうなのはルイズだけかなって思って。" timeout 60.0
        assert "うん、そりゃごもっともな言い分だけど、このやり場のない思いを共有できそうなのはルイズだけかなって思って。"
    testcase d_0731:
        description "chapters/1/script-ch1_6.rpy:140 ああ、それはそうね。でも、原因は分かってるわ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ああ、それはそうね。でも、原因は分かってるわ。" timeout 60.0
        assert "ああ、それはそうね。でも、原因は分かってるわ。"
    testcase d_0732:
        description "chapters/1/script-ch1_6.rpy:146 へ?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0733:
        description "chapters/1/script-ch1_6.rpy:150 ねえ、シエスタ。あなたがわたし達を呼びに来る前は、こんなに賑やかじゃなかったんでしょ?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ねえ、シエスタ。あなたがわたし達を呼びに来る前は、こんなに賑やかじゃなかったんでしょ?" timeout 60.0
        assert "ねえ、シエスタ。あなたがわたし達を呼びに来る前は、こんなに賑やかじゃなかったんでしょ?"
    testcase d_0734:
        description "chapters/1/script-ch1_6.rpy:154 はい。ミス・モンモランシーにはお知らせしましたけど、他の方々は全然......。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "はい。ミス・モンモランシーにはお知らせしましたけど、他の方々は全然......。" timeout 60.0
        assert "はい。ミス・モンモランシーにはお知らせしましたけど、他の方々は全然......。"
    testcase d_0735:
        description "chapters/1/script-ch1_6.rpy:158 ってことは、答えはひとつよね。ねえ、モンモランシー?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ってことは、答えはひとつよね。ねえ、モンモランシー?" timeout 60.0
        assert "ってことは、答えはひとつよね。ねえ、モンモランシー?"
    testcase d_0736:
        description "chapters/1/script-ch1_6.rpy:162 ......ほほほ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "......ほほほ。" timeout 60.0
        assert "......ほほほ。"
    testcase d_0737:
        description "chapters/1/script-ch1_6.rpy:166 まあ、いいじゃない。話によっては、あたし達も手を貸すわよ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "まあ、いいじゃない。話によっては、あたし達も手を貸すわよ。" timeout 60.0
        assert "まあ、いいじゃない。話によっては、あたし達も手を貸すわよ。"
    testcase d_0738:
        description "chapters/1/script-ch1_6.rpy:168 ......。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0739:
        description "chapters/1/script-ch1_6.rpy:174 なあ、キュルケ。なんでここにいるんだ?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "なあ、キュルケ。なんでここにいるんだ?" timeout 60.0
        assert "なあ、キュルケ。なんでここにいるんだ?"
    testcase d_0740:
        description "chapters/1/script-ch1_6.rpy:177 あら、別に大した理由はないわ"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "あら、別に大した理由はないわ" timeout 60.0
        assert "あら、別に大した理由はないわ"
    testcase d_0741:
        description "chapters/1/script-ch1_6.rpy:183 あなたとルイズがなにやら面白いことをやってるらしいって聞いたから、見に来てただけよ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "あなたとルイズがなにやら面白いことをやってるらしいって聞いたから、見に来てただけよ。" timeout 60.0
        assert "あなたとルイズがなにやら面白いことをやってるらしいって聞いたから、見に来てただけよ。"
    testcase d_0742:
        description "chapters/1/script-ch1_6.rpy:186 聞いたって......誰から?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "聞いたって......誰から?" timeout 60.0
        assert "聞いたって......誰から?"
    testcase d_0743:
        description "chapters/1/script-ch1_6.rpy:190 そんなの決まってるじゃない。ねえ、モンモランシー?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "そんなの決まってるじゃない。ねえ、モンモランシー?" timeout 60.0
        assert "そんなの決まってるじゃない。ねえ、モンモランシー?"
    testcase d_0744:
        description "chapters/1/script-ch1_6.rpy:194 ......おほほほほ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "......おほほほほ。" timeout 60.0
        assert "......おほほほほ。"
    testcase d_0745:
        description "chapters/1/script-ch1_6.rpy:198 まあまあ。事情は知らないけど、なにやら楽しいことになってるようじゃない?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "まあまあ。事情は知らないけど、なにやら楽しいことになってるようじゃない?" timeout 60.0
        assert "まあまあ。事情は知らないけど、なにやら楽しいことになってるようじゃない?"
    testcase d_0746:
        description "chapters/1/script-ch1_6.rpy:201 別に楽しいことなんてないわよ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "別に楽しいことなんてないわよ。" timeout 60.0
        assert "別に楽しいことなんてないわよ。"
    testcase d_0747:
        description "chapters/1/script-ch1_6.rpy:207 まあ、いいわ。何を言ったところで別に帰るとは思えないし。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "まあ、いいわ。何を言ったところで別に帰るとは思えないし。" timeout 60.0
        assert "まあ、いいわ。何を言ったところで別に帰るとは思えないし。"
    testcase d_0748:
        description "chapters/1/script-ch1_6.rpy:210 それより、この娘が誰なのかが問題なの。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "それより、この娘が誰なのかが問題なの。" timeout 60.0
        assert "それより、この娘が誰なのかが問題なの。"
    testcase d_0749:
        description "chapters/1/script-ch1_6.rpy:214 ええと......?すみません、私はいったい......?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ええと......?すみません、私はいったい......?" timeout 60.0
        assert "ええと......?すみません、私はいったい......?"
    testcase d_0750:
        description "chapters/1/script-ch1_6.rpy:216 (状況が把握できなくて戸惑ってるようだな。 当然だろうけど)"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "(状況が把握できなくて戸惑ってるようだな。 当然だろうけど)" timeout 60.0
        assert "(状況が把握できなくて戸惑ってるようだな。 当然だろうけど)"
    testcase d_0751:
        description "chapters/1/script-ch1_6.rpy:220 ええとだな。説明すると、昨日、町外れで倒れてたきみを、俺とルイズが拾って、ここに連れて来"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ええとだな。説明すると、昨日、町外れで倒れてたきみを、俺とルイズが拾って、ここに連れて来たんだ。" timeout 60.0
        assert "ええとだな。説明すると、昨日、町外れで倒れてたきみを、俺とルイズが拾って、ここに連れて来たんだ。"
    testcase d_0752:
        description "chapters/1/script-ch1_6.rpy:223 ちなみに、ベッドに寝かせたのはシエスタで、容態を診たのはモンモランシーよ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ちなみに、ベッドに寝かせたのはシエスタで、容態を診たのはモンモランシーよ。" timeout 60.0
        assert "ちなみに、ベッドに寝かせたのはシエスタで、容態を診たのはモンモランシーよ。"
    testcase d_0753:
        description "chapters/1/script-ch1_6.rpy:227 あ、そ、そうだったんですか。すいません、ありがとうございます。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "あ、そ、そうだったんですか。すいません、ありがとうございます。" timeout 60.0
        assert "あ、そ、そうだったんですか。すいません、ありがとうございます。"
    testcase d_0754:
        description "chapters/1/script-ch1_6.rpy:231 あ、いえ、わたしは別になにも......。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "あ、いえ、わたしは別になにも......。" timeout 60.0
        assert "あ、いえ、わたしは別になにも......。"
    testcase d_0755:
        description "chapters/1/script-ch1_6.rpy:235 疲れてるようだったんで、そのまま休ませるように言っただけよ。それ以上はなにもしてないわ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "疲れてるようだったんで、そのまま休ませるように言っただけよ。それ以上はなにもしてないわ。" timeout 60.0
        assert "疲れてるようだったんで、そのまま休ませるように言っただけよ。それ以上はなにもしてないわ。"
    testcase d_0756:
        description "chapters/1/script-ch1_6.rpy:239 で、今度はこちらが聞きたいんだけど。あなた、どこから来たの?名前は?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "で、今度はこちらが聞きたいんだけど。あなた、どこから来たの?名前は?" timeout 60.0
        assert "で、今度はこちらが聞きたいんだけど。あなた、どこから来たの?名前は?"
    testcase d_0757:
        description "chapters/1/script-ch1_6.rpy:243 は、はい。私は春奈......『高凪 春奈』と言います。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "は、はい。私は春奈......『高凪 春奈』と言います。" timeout 60.0
        assert "は、はい。私は春奈......『高凪 春奈』と言います。"
    testcase d_0758:
        description "chapters/1/script-ch1_6.rpy:247 やっぱり高凪さんか......。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "やっぱり高凪さんか......。" timeout 60.0
        assert "やっぱり高凪さんか......。"
    testcase d_0759:
        description "chapters/1/script-ch1_6.rpy:250 私のことを知っている?サイトって、もしかして『平賀 才人』くん?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "私のことを知っている?サイトって、もしかして『平賀 才人』くん?" timeout 60.0
        assert "私のことを知っている?サイトって、もしかして『平賀 才人』くん?"
    testcase d_0760:
        description "chapters/1/script-ch1_6.rpy:253 ああ、俺、平賀 才人。高凪さんお久しぶり。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ああ、俺、平賀 才人。高凪さんお久しぶり。" timeout 60.0
        assert "ああ、俺、平賀 才人。高凪さんお久しぶり。"
    testcase d_0761:
        description "chapters/1/script-ch1_6.rpy:257 うれしい......。こんなところで会えるなんて!!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "うれしい......。こんなところで会えるなんて!!" timeout 60.0
        assert "うれしい......。こんなところで会えるなんて!!"
    testcase d_0762:
        description "chapters/1/script-ch1_6.rpy:261 やっぱりサイトが知っている娘だったんじゃない!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "やっぱりサイトが知っている娘だったんじゃない!" timeout 60.0
        assert "やっぱりサイトが知っている娘だったんじゃない!"
    testcase d_0763:
        description "chapters/1/script-ch1_6.rpy:264 はい。平賀くんと同じクラスで、クラスの委員長をやってました。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "はい。平賀くんと同じクラスで、クラスの委員長をやってました。" timeout 60.0
        assert "はい。平賀くんと同じクラスで、クラスの委員長をやってました。"
    testcase d_0764:
        description "chapters/1/script-ch1_6.rpy:267 まあいいわ。で、あなたはどうやってここに来たの?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "まあいいわ。で、あなたはどうやってここに来たの?" timeout 60.0
        assert "まあいいわ。で、あなたはどうやってここに来たの?"
    testcase d_0765:
        description "chapters/1/script-ch1_6.rpy:271 どう......と言われましても......。普通に過ごしていたある日突然、目の前に丸い"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "どう......と言われましても......。普通に過ごしていたある日突然、目の前に丸い鏡のようなものが現れて......。" timeout 60.0
        assert "どう......と言われましても......。普通に過ごしていたある日突然、目の前に丸い鏡のようなものが現れて......。"
    testcase d_0766:
        description "chapters/1/script-ch1_6.rpy:274 それに触れたとたん、こっちの世界に来ちゃったみたいで。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "それに触れたとたん、こっちの世界に来ちゃったみたいで。" timeout 60.0
        assert "それに触れたとたん、こっちの世界に来ちゃったみたいで。"
    testcase d_0767:
        description "chapters/1/script-ch1_6.rpy:276 (丸い鏡......俺の時と同じだ)"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "(丸い鏡......俺の時と同じだ)" timeout 60.0
        assert "(丸い鏡......俺の時と同じだ)"
    testcase d_0768:
        description "chapters/1/script-ch1_6.rpy:279 ここがどこかも分からないし途方に暮れていたところを、たまたま通りかかった見知らぬ女性に助"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ここがどこかも分からないし途方に暮れていたところを、たまたま通りかかった見知らぬ女性に助けてもらったんですけど。" timeout 60.0
        assert "ここがどこかも分からないし途方に暮れていたところを、たまたま通りかかった見知らぬ女性に助けてもらったんですけど。"
    testcase d_0769:
        description "chapters/1/script-ch1_6.rpy:282 けど?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "けど?" timeout 60.0
        assert "けど?"
    testcase d_0770:
        description "chapters/1/script-ch1_6.rpy:285 鍵のかかった部屋に入れられて、そのまま閉じこめられちゃって。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "鍵のかかった部屋に入れられて、そのまま閉じこめられちゃって。" timeout 60.0
        assert "鍵のかかった部屋に入れられて、そのまま閉じこめられちゃって。"
    testcase d_0771:
        description "chapters/1/script-ch1_6.rpy:289 ふうん?ずいぶんと剣呑な話ね。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ふうん?ずいぶんと剣呑な話ね。" timeout 60.0
        assert "ふうん?ずいぶんと剣呑な話ね。"
    testcase d_0772:
        description "chapters/1/script-ch1_6.rpy:293 その人がこの娘を召喚した魔法使いだろうと、普通は考えるところなんだけど。ちょっと確信はな"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "その人がこの娘を召喚した魔法使いだろうと、普通は考えるところなんだけど。ちょっと確信はないわねえ。" timeout 60.0
        assert "その人がこの娘を召喚した魔法使いだろうと、普通は考えるところなんだけど。ちょっと確信はないわねえ。"
    testcase d_0773:
        description "chapters/1/script-ch1_6.rpy:296 ずっと閉じ込められたままだったんで、なんとか隙を見て逃げ出したんです。だけど......"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ずっと閉じ込められたままだったんで、なんとか隙を見て逃げ出したんです。だけど......。" timeout 60.0
        assert "ずっと閉じ込められたままだったんで、なんとか隙を見て逃げ出したんです。だけど......。"
    testcase d_0774:
        description "chapters/1/script-ch1_6.rpy:300 知ってる人もいないし、行く当てもないし、そのまま放浪していたら、倒れちゃったってところか"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "知ってる人もいないし、行く当てもないし、そのまま放浪していたら、倒れちゃったってところかしら。" timeout 60.0
        assert "知ってる人もいないし、行く当てもないし、そのまま放浪していたら、倒れちゃったってところかしら。"
    testcase d_0775:
        description "chapters/1/script-ch1_6.rpy:303 は、はい。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "は、はい。" timeout 60.0
        assert "は、はい。"
    testcase d_0776:
        description "chapters/1/script-ch1_6.rpy:307 そこをお2人が助けられたんですね。運が良かったです、本当に。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "そこをお2人が助けられたんですね。運が良かったです、本当に。" timeout 60.0
        assert "そこをお2人が助けられたんですね。運が良かったです、本当に。"
    testcase d_0777:
        description "chapters/1/script-ch1_6.rpy:316 うっ......。平賀くんっ!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "うっ......。平賀くんっ!" timeout 60.0
        assert "うっ......。平賀くんっ!"
    testcase d_0778:
        description "chapters/1/script-ch1_6.rpy:319 うわっ!?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "うわっ!?" timeout 60.0
        assert "うわっ!?"
    testcase d_0779:
        description "chapters/1/script-ch1_6.rpy:323 うぁっ!?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "うぁっ!?" timeout 60.0
        assert "うぁっ!?"
    testcase d_0780:
        description "chapters/1/script-ch1_6.rpy:329 な、なに、なんでいきなりわたしの使い魔に抱きつくのよ!離れなさい!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "な、なに、なんでいきなりわたしの使い魔に抱きつくのよ!離れなさい!" timeout 60.0
        assert "な、なに、なんでいきなりわたしの使い魔に抱きつくのよ!離れなさい!"
    testcase d_0781:
        description "chapters/1/script-ch1_6.rpy:332 使い魔?使い魔ってなんですか?平賀くんはれっきとした人間です!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "使い魔?使い魔ってなんですか?平賀くんはれっきとした人間です!" timeout 60.0
        assert "使い魔?使い魔ってなんですか?平賀くんはれっきとした人間です!"
    testcase d_0782:
        description "chapters/1/script-ch1_6.rpy:335 それを使い魔呼ばわりだなんて、あなたこそ何者ですか!?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "それを使い魔呼ばわりだなんて、あなたこそ何者ですか!?" timeout 60.0
        assert "それを使い魔呼ばわりだなんて、あなたこそ何者ですか!?"
    testcase d_0783:
        description "chapters/1/script-ch1_6.rpy:339 うっ!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "うっ!" timeout 60.0
        assert "うっ!"
    testcase d_0784:
        description "chapters/1/script-ch1_6.rpy:343 ま、普通、人間を使い魔にしてるなんて思わないわよねえ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ま、普通、人間を使い魔にしてるなんて思わないわよねえ。" timeout 60.0
        assert "ま、普通、人間を使い魔にしてるなんて思わないわよねえ。"
    testcase d_0785:
        description "chapters/1/script-ch1_6.rpy:347 外野は黙ってて!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "外野は黙ってて!" timeout 60.0
        assert "外野は黙ってて!"
    testcase d_0786:
        description "chapters/1/script-ch1_6.rpy:351 ええと、すごーく特別な例なんだけど、サイトはわたしが使い魔を召喚する魔法で呼び出して、契"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ええと、すごーく特別な例なんだけど、サイトはわたしが使い魔を召喚する魔法で呼び出して、契約を交わしたの。" timeout 60.0
        assert "ええと、すごーく特別な例なんだけど、サイトはわたしが使い魔を召喚する魔法で呼び出して、契約を交わしたの。"
    testcase d_0787:
        description "chapters/1/script-ch1_6.rpy:354 だから、サイトは人間だけどわたしの使い魔なの。ほら、左手に使い魔の印があるでしょ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "だから、サイトは人間だけどわたしの使い魔なの。ほら、左手に使い魔の印があるでしょ。" timeout 60.0
        assert "だから、サイトは人間だけどわたしの使い魔なの。ほら、左手に使い魔の印があるでしょ。"
    testcase d_0788:
        description "chapters/1/script-ch1_6.rpy:358 ......それは分かりました。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "......それは分かりました。" timeout 60.0
        assert "......それは分かりました。"
    testcase d_0789:
        description "chapters/1/script-ch1_6.rpy:362 分かりましたけど。あなたに、私が平賀くんに抱きつくのを邪魔する権利はありません!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "分かりましたけど。あなたに、私が平賀くんに抱きつくのを邪魔する権利はありません!" timeout 60.0
        assert "分かりましたけど。あなたに、私が平賀くんに抱きつくのを邪魔する権利はありません!"
    testcase d_0790:
        description "chapters/1/script-ch1_6.rpy:369 平賀くんは、私がこの世界に来てから初めて会った、ただ1人の知り合いなんです。再会を喜んで"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "平賀くんは、私がこの世界に来てから初めて会った、ただ1人の知り合いなんです。再会を喜んで、なんでいけないんですか!?" timeout 60.0
        assert "平賀くんは、私がこの世界に来てから初めて会った、ただ1人の知り合いなんです。再会を喜んで、なんでいけないんですか!?"
    testcase d_0791:
        description "chapters/1/script-ch1_6.rpy:373 い、いけなくはないけど、表現方法に問題が......。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "い、いけなくはないけど、表現方法に問題が......。" timeout 60.0
        assert "い、いけなくはないけど、表現方法に問題が......。"
    testcase d_0792:
        description "chapters/1/script-ch1_6.rpy:376 抱きつくことのなにがいけないんですか?自分の使い魔に誰かが抱きついただけでそんなに怒るな"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "抱きつくことのなにがいけないんですか?自分の使い魔に誰かが抱きついただけでそんなに怒るなんて、変です!" timeout 60.0
        assert "抱きつくことのなにがいけないんですか?自分の使い魔に誰かが抱きついただけでそんなに怒るなんて、変です!"
    testcase d_0793:
        description "chapters/1/script-ch1_6.rpy:380 それに私のことは春奈と呼んでくれていいですよ、平賀くん。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "それに私のことは春奈と呼んでくれていいですよ、平賀くん。" timeout 60.0
        assert "それに私のことは春奈と呼んでくれていいですよ、平賀くん。"
    testcase d_0794:
        description "chapters/1/script-ch1_6.rpy:384 あ、ああ......。春奈ね......。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "あ、ああ......。春奈ね......。" timeout 60.0
        assert "あ、ああ......。春奈ね......。"
    testcase d_0795:
        description "chapters/1/script-ch1_6.rpy:388 な......!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "な......!" timeout 60.0
        assert "な......!"
    testcase d_0796:
        description "chapters/1/script-ch1_6.rpy:392 そうね、それは正論だわ。別にダーリンに誰が抱きついてもいいはずよね!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "そうね、それは正論だわ。別にダーリンに誰が抱きついてもいいはずよね!" timeout 60.0
        assert "そうね、それは正論だわ。別にダーリンに誰が抱きついてもいいはずよね!"
    testcase d_0797:
        description "chapters/1/script-ch1_6.rpy:400 はい!?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "はい!?" timeout 60.0
        assert "はい!?"
    testcase d_0798:
        description "chapters/1/script-ch1_6.rpy:403 ほーら、こんな風に。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ほーら、こんな風に。" timeout 60.0
        assert "ほーら、こんな風に。"
    testcase d_0799:
        description "chapters/1/script-ch1_6.rpy:406 な、な、な......!?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "な、な、な......!?" timeout 60.0
        assert "な、な、な......!?"
    testcase d_0800:
        description "chapters/1/script-ch1_6.rpy:409 わ、わたしだって負けません!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "わ、わたしだって負けません!" timeout 60.0
        assert "わ、わたしだって負けません!"
    testcase d_0801:
        description "chapters/1/script-ch1_6.rpy:418 おはあっ!?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "おはあっ!?" timeout 60.0
        assert "おはあっ!?"
    testcase d_0802:
        description "chapters/1/script-ch1_6.rpy:420 (な、なんだこの状況!? 柔らかくて暖かいものに囲まれて...。 これは、この状況は.."
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "(な、なんだこの状況!? 柔らかくて暖かいものに囲まれて...。 これは、この状況は......!)" timeout 60.0
        assert "(な、なんだこの状況!? 柔らかくて暖かいものに囲まれて...。 これは、この状況は......!)"
    testcase d_0803:
        description "chapters/1/script-ch1_6.rpy:423 ......地獄絵図。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "......地獄絵図。" timeout 60.0
        assert "......地獄絵図。"
    testcase d_0804:
        description "chapters/1/script-ch1_6.rpy:426 ああっ!タバサ、いつのまに部屋の隅に!?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ああっ!タバサ、いつのまに部屋の隅に!?" timeout 60.0
        assert "ああっ!タバサ、いつのまに部屋の隅に!?"
    testcase d_0805:
        description "chapters/1/script-ch1_6.rpy:429 ......サイト。お願いだから今すぐその女達から離れなさい。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "......サイト。お願いだから今すぐその女達から離れなさい。" timeout 60.0
        assert "......サイト。お願いだから今すぐその女達から離れなさい。"
    testcase d_0806:
        description "chapters/1/script-ch1_6.rpy:432 離れろって......。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "離れろって......。" timeout 60.0
        assert "離れろって......。"
    testcase d_0807:
        description "chapters/1/script-ch1_6.rpy:437 はい、ただいま。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "はい、ただいま。" timeout 60.0
        assert "はい、ただいま。"
    testcase d_0808:
        description "chapters/1/script-ch1_6.rpy:441 いやっ!せっかく平賀くんと会えたのに......!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "いやっ!せっかく平賀くんと会えたのに......!" timeout 60.0
        assert "いやっ!せっかく平賀くんと会えたのに......!"
    testcase d_0809:
        description "chapters/1/script-ch1_6.rpy:447 ここで離れたら、負けです!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ここで離れたら、負けです!" timeout 60.0
        assert "ここで離れたら、負けです!"
    testcase d_0810:
        description "chapters/1/script-ch1_6.rpy:453 おほほ、離れられるものなら離れてご覧なさーい。ほおら、ほら。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "おほほ、離れられるものなら離れてご覧なさーい。ほおら、ほら。" timeout 60.0
        assert "おほほ、離れられるものなら離れてご覧なさーい。ほおら、ほら。"
    testcase d_0811:
        description "chapters/1/script-ch1_6.rpy:459 うわあ。なんかこうマシュマロのような感触が俺の顔と体を取り巻いて離れませんよ!?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "うわあ。なんかこうマシュマロのような感触が俺の顔と体を取り巻いて離れませんよ!?" timeout 60.0
        assert "うわあ。なんかこうマシュマロのような感触が俺の顔と体を取り巻いて離れませんよ!?"
    testcase d_0812:
        description "chapters/1/script-ch1_6.rpy:463 ふ、ふふふ、ふふふ......。そう、サイトはあくまで開き直るつもりなのね?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ふ、ふふふ、ふふふ......。そう、サイトはあくまで開き直るつもりなのね?" timeout 60.0
        assert "ふ、ふふふ、ふふふ......。そう、サイトはあくまで開き直るつもりなのね?"
    testcase d_0813:
        description "chapters/1/script-ch1_6.rpy:467 いいえ、それは無理ですご主人様。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "いいえ、それは無理ですご主人様。" timeout 60.0
        assert "いいえ、それは無理ですご主人様。"
    testcase d_0814:
        description "chapters/1/script-ch1_6.rpy:474 いや、よく見ろって。離れようにも、俺身動きとれねえって。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "いや、よく見ろって。離れようにも、俺身動きとれねえって。" timeout 60.0
        assert "いや、よく見ろって。離れようにも、俺身動きとれねえって。"
    testcase d_0815:
        description "chapters/1/script-ch1_6.rpy:477 平賀くん......っ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "平賀くん......っ。" timeout 60.0
        assert "平賀くん......っ。"
    testcase d_0816:
        description "chapters/1/script-ch1_6.rpy:481 サイトさんっ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "サイトさんっ。" timeout 60.0
        assert "サイトさんっ。"
    testcase d_0817:
        description "chapters/1/script-ch1_6.rpy:485 ヴァリエール。あなたの負けね。今からじゃ抱きつく隙間もないわよ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ヴァリエール。あなたの負けね。今からじゃ抱きつく隙間もないわよ。" timeout 60.0
        assert "ヴァリエール。あなたの負けね。今からじゃ抱きつく隙間もないわよ。"
    testcase d_0818:
        description "chapters/1/script-ch1_6.rpy:490 ふ、ふふふ、ふふふ......。そう、サイトはあくまで離れないつもりなのね?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "ふ、ふふふ、ふふふ......。そう、サイトはあくまで離れないつもりなのね?" timeout 60.0
        assert "ふ、ふふふ、ふふふ......。そう、サイトはあくまで離れないつもりなのね?"
    testcase d_0819:
        description "chapters/1/script-ch1_6.rpy:493 いやだから離れないんじゃなくて離してくれないんだってば!?"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "いやだから離れないんじゃなくて離してくれないんだってば!?" timeout 60.0
        assert "いやだから離れないんじゃなくて離してくれないんだってば!?"
    testcase d_0820:
        description "chapters/1/script-ch1_6.rpy:496 分かった!!!だったら、力ずくで離してあげるわっ!!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "分かった!!!だったら、力ずくで離してあげるわっ!!" timeout 60.0
        assert "分かった!!!だったら、力ずくで離してあげるわっ!!"
    testcase d_0821:
        description "chapters/1/script-ch1_6.rpy:499 って、ちょっと待て!こんなところで魔法なんか使ったら......!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "って、ちょっと待て!こんなところで魔法なんか使ったら......!" timeout 60.0
        assert "って、ちょっと待て!こんなところで魔法なんか使ったら......!"
    testcase d_0822:
        description "chapters/1/script-ch1_6.rpy:502 問答無用ー!!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "問答無用ー!!" timeout 60.0
        assert "問答無用ー!!"
    testcase d_0823:
        description "chapters/1/script-ch1_6.rpy:510 どわああっ!!"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "どわああっ!!" timeout 60.0
        assert "どわああっ!!"
    testcase d_0824:
        description "chapters/1/script-ch1_6.rpy:516 被害甚大......。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until "被害甚大......。" timeout 60.0
        assert "被害甚大......。"
    testcase d_0825:
        description "chapters/1/script-ch1_7.rpy:5 で?いったい何があったのかね?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "で?いったい何があったのかね?" timeout 60.0
        assert "で?いったい何があったのかね?"
    testcase d_0826:
        description "chapters/1/script-ch1_7.rpy:9 離れとはいえ、部屋がひとつ全壊状態というのは、ただごとではないのぅ。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "離れとはいえ、部屋がひとつ全壊状態というのは、ただごとではないのぅ。" timeout 60.0
        assert "離れとはいえ、部屋がひとつ全壊状態というのは、ただごとではないのぅ。"
    testcase d_0827:
        description "chapters/1/script-ch1_7.rpy:13 ......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0828:
        description "chapters/1/script-ch1_7.rpy:16 ......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0829:
        description "chapters/1/script-ch1_7.rpy:20 ......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0830:
        description "chapters/1/script-ch1_7.rpy:23 ......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0831:
        description "chapters/1/script-ch1_7.rpy:26 ......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0832:
        description "chapters/1/script-ch1_7.rpy:30 ......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0833:
        description "chapters/1/script-ch1_7.rpy:34 黙っていては分からんのだがのぅ。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "黙っていては分からんのだがのぅ。" timeout 60.0
        assert "黙っていては分からんのだがのぅ。"
    testcase d_0834:
        description "chapters/1/script-ch1_7.rpy:36 (って言われてもなあ)"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "(って言われてもなあ)" timeout 60.0
        assert "(って言われてもなあ)"
    testcase d_0835:
        description "chapters/1/script-ch1_7.rpy:37 (正直に話そうとすると、 春奈のことがばれちまうから、 話すに話せないし......)"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "(正直に話そうとすると、 春奈のことがばれちまうから、 話すに話せないし......)" timeout 60.0
        assert "(正直に話そうとすると、 春奈のことがばれちまうから、 話すに話せないし......)"
    testcase d_0836:
        description "chapters/1/script-ch1_7.rpy:40 部屋の惨状からすると......。そうじゃの......。何が起きたのかな、ミス・ヴァリ"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "部屋の惨状からすると......。そうじゃの......。何が起きたのかな、ミス・ヴァリエール?" timeout 60.0
        assert "部屋の惨状からすると......。そうじゃの......。何が起きたのかな、ミス・ヴァリエール?"
    testcase d_0837:
        description "chapters/1/script-ch1_7.rpy:44 は、はい!ええと、その......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "は、はい!ええと、その......。" timeout 60.0
        assert "は、はい!ええと、その......。"
    testcase d_0838:
        description "chapters/1/script-ch1_7.rpy:46 (うーむ、さすが学院長)"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "(うーむ、さすが学院長)" timeout 60.0
        assert "(うーむ、さすが学院長)"
    testcase d_0839:
        description "chapters/1/script-ch1_7.rpy:47 (シエスタの部屋を破壊した魔法が、 ルイズのものだと一目で見抜いて、 説明あるいは自白さ"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "(シエスタの部屋を破壊した魔法が、 ルイズのものだと一目で見抜いて、 説明あるいは自白させようというつもりか!)" timeout 60.0
        assert "(シエスタの部屋を破壊した魔法が、 ルイズのものだと一目で見抜いて、 説明あるいは自白させようというつもりか!)"
    testcase d_0840:
        description "chapters/1/script-ch1_7.rpy:50 魔法の実験中、つい魔法が暴走してしまい、爆発してしまいました。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "魔法の実験中、つい魔法が暴走してしまい、爆発してしまいました。" timeout 60.0
        assert "魔法の実験中、つい魔法が暴走してしまい、爆発してしまいました。"
    testcase d_0841:
        description "chapters/1/script-ch1_7.rpy:54 な……！"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0842:
        description "chapters/1/script-ch1_7.rpy:58 サイト!?なにか、間違いでも!?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "サイト!?なにか、間違いでも!?" timeout 60.0
        assert "サイト!?なにか、間違いでも!?"
    testcase d_0843:
        description "chapters/1/script-ch1_7.rpy:62 いえ、なんでもないです。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "いえ、なんでもないです。" timeout 60.0
        assert "いえ、なんでもないです。"
    testcase d_0844:
        description "chapters/1/script-ch1_7.rpy:64 (ま、そりゃそうか。 わけの分からんヤキモチやいて魔法を 暴走させましたとは言えないもん"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "(ま、そりゃそうか。 わけの分からんヤキモチやいて魔法を 暴走させましたとは言えないもんな)" timeout 60.0
        assert "(ま、そりゃそうか。 わけの分からんヤキモチやいて魔法を 暴走させましたとは言えないもんな)"
    testcase d_0845:
        description "chapters/1/script-ch1_7.rpy:68 ふうむ......実験か。君達も、それに参加していたと申すのじゃな?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "ふうむ......実験か。君達も、それに参加していたと申すのじゃな?" timeout 60.0
        assert "ふうむ......実験か。君達も、それに参加していたと申すのじゃな?"
    testcase d_0846:
        description "chapters/1/script-ch1_7.rpy:72 は、はい。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "は、はい。" timeout 60.0
        assert "は、はい。"
    testcase d_0847:
        description "chapters/1/script-ch1_7.rpy:76 あ、あたしは見学で。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "あ、あたしは見学で。" timeout 60.0
        assert "あ、あたしは見学で。"
    testcase d_0848:
        description "chapters/1/script-ch1_7.rpy:79 ......右に同じ。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "......右に同じ。" timeout 60.0
        assert "......右に同じ。"
    testcase d_0849:
        description "chapters/1/script-ch1_7.rpy:83 ええと、わたしは......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "ええと、わたしは......。" timeout 60.0
        assert "ええと、わたしは......。"
    testcase d_0850:
        description "chapters/1/script-ch1_7.rpy:87 ああ......。場所の提供者になってしまったことについては無理に説明せんでもよい。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "ああ......。場所の提供者になってしまったことについては無理に説明せんでもよい。" timeout 60.0
        assert "ああ......。場所の提供者になってしまったことについては無理に説明せんでもよい。"
    testcase d_0851:
        description "chapters/1/script-ch1_7.rpy:89 (なんか学院長、実は全部知っててとぼけてる 気がするなあ......その方が都合がいいけ"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "(なんか学院長、実は全部知っててとぼけてる 気がするなあ......その方が都合がいいけど)" timeout 60.0
        assert "(なんか学院長、実は全部知っててとぼけてる 気がするなあ......その方が都合がいいけど)"
    testcase d_0852:
        description "chapters/1/script-ch1_7.rpy:92 いったいどんな実験をしていたのか、実に興味深いんじゃが......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "いったいどんな実験をしていたのか、実に興味深いんじゃが......。" timeout 60.0
        assert "いったいどんな実験をしていたのか、実に興味深いんじゃが......。"
    testcase d_0853:
        description "chapters/1/script-ch1_7.rpy:95 しかし、校舎ならまだしも平民の私室を壊すのは、感心せんのぅ。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "しかし、校舎ならまだしも平民の私室を壊すのは、感心せんのぅ。" timeout 60.0
        assert "しかし、校舎ならまだしも平民の私室を壊すのは、感心せんのぅ。"
    testcase d_0854:
        description "chapters/1/script-ch1_7.rpy:99 す、すみません。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "す、すみません。" timeout 60.0
        assert "す、すみません。"
    testcase d_0855:
        description "chapters/1/script-ch1_7.rpy:103 まあよい。魔法の実験なら、生徒の本分でもある。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "まあよい。魔法の実験なら、生徒の本分でもある。" timeout 60.0
        assert "まあよい。魔法の実験なら、生徒の本分でもある。"
    testcase d_0856:
        description "chapters/1/script-ch1_7.rpy:106 部屋の修理費については、学院で面倒を見よう。以後、気をつけるように。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "部屋の修理費については、学院で面倒を見よう。以後、気をつけるように。" timeout 60.0
        assert "部屋の修理費については、学院で面倒を見よう。以後、気をつけるように。"
    testcase d_0857:
        description "chapters/1/script-ch1_7.rpy:110 は、はい!ありがとうございます!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "は、はい!ありがとうございます!" timeout 60.0
        assert "は、はい!ありがとうございます!"
    testcase d_0858:
        description "chapters/1/script-ch1_7.rpy:112 (助かったあ......)"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "(助かったあ......)" timeout 60.0
        assert "(助かったあ......)"
    testcase d_0859:
        description "chapters/1/script-ch1_7.rpy:115 あの......、学院長。修理が終わるまで、わたしはどうしたらよろしいんでしょう?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "あの......、学院長。修理が終わるまで、わたしはどうしたらよろしいんでしょう?" timeout 60.0
        assert "あの......、学院長。修理が終わるまで、わたしはどうしたらよろしいんでしょう?"
    testcase d_0860:
        description "chapters/1/script-ch1_7.rpy:119 ふむ?そうじゃの......。そこまでは考えてなかったわい。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "ふむ?そうじゃの......。そこまでは考えてなかったわい。" timeout 60.0
        assert "ふむ?そうじゃの......。そこまでは考えてなかったわい。"
    testcase d_0861:
        description "chapters/1/script-ch1_7.rpy:121 (ここは......)"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "(ここは......)" timeout 60.0
        assert "(ここは......)"
    testcase d_0862:
        description "chapters/1/script-ch1_7.rpy:127 なんとかなりませんか学院長。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "なんとかなりませんか学院長。" timeout 60.0
        assert "なんとかなりませんか学院長。"
    testcase d_0863:
        description "chapters/1/script-ch1_7.rpy:130 ふむ。そうじゃのう......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "ふむ。そうじゃのう......。" timeout 60.0
        assert "ふむ。そうじゃのう......。"
    testcase d_0864:
        description "chapters/1/script-ch1_7.rpy:134 わしが決めてよいのか?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "わしが決めてよいのか?" timeout 60.0
        assert "わしが決めてよいのか?"
    testcase d_0865:
        description "chapters/1/script-ch1_7.rpy:138 あ、はい。お願いします。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "あ、はい。お願いします。" timeout 60.0
        assert "あ、はい。お願いします。"
    testcase d_0866:
        description "chapters/1/script-ch1_7.rpy:141 ミス・ヴァリエール。修理が終わるまで、きみの部屋で彼女の世話をするように。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "ミス・ヴァリエール。修理が終わるまで、きみの部屋で彼女の世話をするように。" timeout 60.0
        assert "ミス・ヴァリエール。修理が終わるまで、きみの部屋で彼女の世話をするように。"
    testcase d_0867:
        description "chapters/1/script-ch1_7.rpy:145 な……！"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0868:
        description "chapters/1/script-ch1_7.rpy:149 ちょ、ちょっと、オールド・オスマン!それはいくらなんでも、そのっ!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "ちょ、ちょっと、オールド・オスマン!それはいくらなんでも、そのっ!" timeout 60.0
        assert "ちょ、ちょっと、オールド・オスマン!それはいくらなんでも、そのっ!"
    testcase d_0869:
        description "chapters/1/script-ch1_7.rpy:152 ん?なにか問題があるかの?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "ん?なにか問題があるかの?" timeout 60.0
        assert "ん?なにか問題があるかの?"
    testcase d_0870:
        description "chapters/1/script-ch1_7.rpy:156 え、ええと......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "え、ええと......。" timeout 60.0
        assert "え、ええと......。"
    testcase d_0871:
        description "chapters/1/script-ch1_7.rpy:159 まぁ、修理が終わるまでの、補習と思いなさい。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "まぁ、修理が終わるまでの、補習と思いなさい。" timeout 60.0
        assert "まぁ、修理が終わるまでの、補習と思いなさい。"
    testcase d_0872:
        description "chapters/1/script-ch1_7.rpy:162 ......分かりました。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "......分かりました。" timeout 60.0
        assert "......分かりました。"
    testcase d_0873:
        description "chapters/1/script-ch1_7.rpy:167 キュルケの部屋はどうだ?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "キュルケの部屋はどうだ?" timeout 60.0
        assert "キュルケの部屋はどうだ?"
    testcase d_0874:
        description "chapters/1/script-ch1_7.rpy:172 え、あたしの部屋?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "え、あたしの部屋?" timeout 60.0
        assert "え、あたしの部屋?"
    testcase d_0875:
        description "chapters/1/script-ch1_7.rpy:176 んー、別に悪くはないけど、その娘にはちょっと刺激が強いんじゃない?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "んー、別に悪くはないけど、その娘にはちょっと刺激が強いんじゃない?" timeout 60.0
        assert "んー、別に悪くはないけど、その娘にはちょっと刺激が強いんじゃない?"
    testcase d_0876:
        description "chapters/1/script-ch1_7.rpy:180 え?え?ええ?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "え?え?ええ?" timeout 60.0
        assert "え?え?ええ?"
    testcase d_0877:
        description "chapters/1/script-ch1_7.rpy:184 ......キュルケ。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "......キュルケ。" timeout 60.0
        assert "......キュルケ。"
    testcase d_0878:
        description "chapters/1/script-ch1_7.rpy:188 え?どうしたの、タバサ。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "え?どうしたの、タバサ。" timeout 60.0
        assert "え?どうしたの、タバサ。"
    testcase d_0879:
        description "chapters/1/script-ch1_7.rpy:191 ......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0880:
        description "chapters/1/script-ch1_7.rpy:194 あ、そうか。ごめんなさい。やっぱりあたしの部屋はまずいわ。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "あ、そうか。ごめんなさい。やっぱりあたしの部屋はまずいわ。" timeout 60.0
        assert "あ、そうか。ごめんなさい。やっぱりあたしの部屋はまずいわ。"
    testcase d_0881:
        description "chapters/1/script-ch1_7.rpy:198 え、そうなのか?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "え、そうなのか?" timeout 60.0
        assert "え、そうなのか?"
    testcase d_0882:
        description "chapters/1/script-ch1_7.rpy:201 あたしの部屋より、ルイズの部屋の方がこの娘も喜ぶわよねえ?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "あたしの部屋より、ルイズの部屋の方がこの娘も喜ぶわよねえ?" timeout 60.0
        assert "あたしの部屋より、ルイズの部屋の方がこの娘も喜ぶわよねえ?"
    testcase d_0883:
        description "chapters/1/script-ch1_7.rpy:205 な……！"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0884:
        description "chapters/1/script-ch1_7.rpy:208 ちょっとキュルケ!何を言いだすのよ!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "ちょっとキュルケ!何を言いだすのよ!" timeout 60.0
        assert "ちょっとキュルケ!何を言いだすのよ!"
    testcase d_0885:
        description "chapters/1/script-ch1_7.rpy:212 そそそ、そうだぞキュルケ!ルイズの部屋には俺もいるんだぞ!?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "そそそ、そうだぞキュルケ!ルイズの部屋には俺もいるんだぞ!?" timeout 60.0
        assert "そそそ、そうだぞキュルケ!ルイズの部屋には俺もいるんだぞ!?"
    testcase d_0886:
        description "chapters/1/script-ch1_7.rpy:215 あ、それはわたし全然かまいませんけどっ、むしろ望むところなんですが!でもいいんですか?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "あ、それはわたし全然かまいませんけどっ、むしろ望むところなんですが!でもいいんですか?" timeout 60.0
        assert "あ、それはわたし全然かまいませんけどっ、むしろ望むところなんですが!でもいいんですか?"
    testcase d_0887:
        description "chapters/1/script-ch1_7.rpy:219 いいの、いいの。あんたの部屋を壊したの、ルイズだものねえ。責任とらなきゃいけないわよね。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "いいの、いいの。あんたの部屋を壊したの、ルイズだものねえ。責任とらなきゃいけないわよね。" timeout 60.0
        assert "いいの、いいの。あんたの部屋を壊したの、ルイズだものねえ。責任とらなきゃいけないわよね。"
    testcase d_0888:
        description "chapters/1/script-ch1_7.rpy:223 それとこれとは話が違うでしょ!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "それとこれとは話が違うでしょ!" timeout 60.0
        assert "それとこれとは話が違うでしょ!"
    testcase d_0889:
        description "chapters/1/script-ch1_7.rpy:227 ふふふ、甘いわよルイズ。このあたしが、あんたの嫌がりそうなことを前にやめると思う?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "ふふふ、甘いわよルイズ。このあたしが、あんたの嫌がりそうなことを前にやめると思う?" timeout 60.0
        assert "ふふふ、甘いわよルイズ。このあたしが、あんたの嫌がりそうなことを前にやめると思う?"
    testcase d_0890:
        description "chapters/1/script-ch1_7.rpy:231 なるほど、説得力あるなあ。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "なるほど、説得力あるなあ。" timeout 60.0
        assert "なるほど、説得力あるなあ。"
    testcase d_0891:
        description "chapters/1/script-ch1_7.rpy:235 説得力はあるけど、だったら余計にお断りよ!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "説得力はあるけど、だったら余計にお断りよ!" timeout 60.0
        assert "説得力はあるけど、だったら余計にお断りよ!"
    testcase d_0892:
        description "chapters/1/script-ch1_7.rpy:239 そこまでにしなさい。ミス・ヴァリエール。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "そこまでにしなさい。ミス・ヴァリエール。" timeout 60.0
        assert "そこまでにしなさい。ミス・ヴァリエール。"
    testcase d_0893:
        description "chapters/1/script-ch1_7.rpy:242 彼女は行くところがなくて困っておる。修理が終わるまでは、きみが面倒を見るように。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "彼女は行くところがなくて困っておる。修理が終わるまでは、きみが面倒を見るように。" timeout 60.0
        assert "彼女は行くところがなくて困っておる。修理が終わるまでは、きみが面倒を見るように。"
    testcase d_0894:
        description "chapters/1/script-ch1_7.rpy:246 し、しかし......!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "し、しかし......!" timeout 60.0
        assert "し、しかし......!"
    testcase d_0895:
        description "chapters/1/script-ch1_7.rpy:249 まぁ、修理が終わるまでの、補習と思いなさい。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "まぁ、修理が終わるまでの、補習と思いなさい。" timeout 60.0
        assert "まぁ、修理が終わるまでの、補習と思いなさい。"
    testcase d_0896:
        description "chapters/1/script-ch1_7.rpy:253 そういうことで、頑張りなさいよー。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "そういうことで、頑張りなさいよー。" timeout 60.0
        assert "そういうことで、頑張りなさいよー。"
    testcase d_0897:
        description "chapters/1/script-ch1_7.rpy:256 はい!頑張ります!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "はい!頑張ります!" timeout 60.0
        assert "はい!頑張ります!"
    testcase d_0898:
        description "chapters/1/script-ch1_7.rpy:259 (何をだよ......)"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "(何をだよ......)" timeout 60.0
        assert "(何をだよ......)"
    testcase d_0899:
        description "chapters/1/script-ch1_7.rpy:264 だったら、俺の部屋に来るといいよ。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "だったら、俺の部屋に来るといいよ。" timeout 60.0
        assert "だったら、俺の部屋に来るといいよ。"
    testcase d_0900:
        description "chapters/1/script-ch1_7.rpy:268 な……！"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0901:
        description "chapters/1/script-ch1_7.rpy:275 ちょっとサイト!何を言いだすのよ!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "ちょっとサイト!何を言いだすのよ!" timeout 60.0
        assert "ちょっとサイト!何を言いだすのよ!"
    testcase d_0902:
        description "chapters/1/script-ch1_7.rpy:280 で、でも、いいんですか?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "で、でも、いいんですか?" timeout 60.0
        assert "で、でも、いいんですか?"
    testcase d_0903:
        description "chapters/1/script-ch1_7.rpy:284 いいっていいって。シエスタの部屋を壊したの、俺のご主人様だろ?"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "いいっていいって。シエスタの部屋を壊したの、俺のご主人様だろ?" timeout 60.0
        assert "いいっていいって。シエスタの部屋を壊したの、俺のご主人様だろ?"
    testcase d_0904:
        description "chapters/1/script-ch1_7.rpy:288 それとこれとは話が違うでしょ!だいたい、あんたの部屋じゃなくてわたしの部屋でしょうが!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "それとこれとは話が違うでしょ!だいたい、あんたの部屋じゃなくてわたしの部屋でしょうが!" timeout 60.0
        assert "それとこれとは話が違うでしょ!だいたい、あんたの部屋じゃなくてわたしの部屋でしょうが!"
    testcase d_0905:
        description "chapters/1/script-ch1_7.rpy:291 まあ、そうとも言う。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "まあ、そうとも言う。" timeout 60.0
        assert "まあ、そうとも言う。"
    testcase d_0906:
        description "chapters/1/script-ch1_7.rpy:295 何を冷静に答えてるのよ!部屋の主はわたし!あんたは使い魔なの!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "何を冷静に答えてるのよ!部屋の主はわたし!あんたは使い魔なの!" timeout 60.0
        assert "何を冷静に答えてるのよ!部屋の主はわたし!あんたは使い魔なの!"
    testcase d_0907:
        description "chapters/1/script-ch1_7.rpy:298 使い魔が勝手に部屋に仲間を連れこまないで!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "使い魔が勝手に部屋に仲間を連れこまないで!" timeout 60.0
        assert "使い魔が勝手に部屋に仲間を連れこまないで!"
    testcase d_0908:
        description "chapters/1/script-ch1_7.rpy:302 そこまでにしなさい。ミス・ヴァリエール。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "そこまでにしなさい。ミス・ヴァリエール。" timeout 60.0
        assert "そこまでにしなさい。ミス・ヴァリエール。"
    testcase d_0909:
        description "chapters/1/script-ch1_7.rpy:305 彼女は行くところがなくて困っておる。修理が終わるまでは、きみが面倒を見るように。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "彼女は行くところがなくて困っておる。修理が終わるまでは、きみが面倒を見るように。" timeout 60.0
        assert "彼女は行くところがなくて困っておる。修理が終わるまでは、きみが面倒を見るように。"
    testcase d_0910:
        description "chapters/1/script-ch1_7.rpy:309 し、しかし......!"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "し、しかし......!" timeout 60.0
        assert "し、しかし......!"
    testcase d_0911:
        description "chapters/1/script-ch1_7.rpy:312 まぁ、修理が終わるまでの、補習と思いなさい。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "まぁ、修理が終わるまでの、補習と思いなさい。" timeout 60.0
        assert "まぁ、修理が終わるまでの、補習と思いなさい。"
    testcase d_0912:
        description "chapters/1/script-ch1_7.rpy:314 ......分かりました。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "......分かりました。" timeout 60.0
        assert "......分かりました。"
    testcase d_0913:
        description "chapters/1/script-ch1_7.rpy:319 あの、あのっ!ふつつかものですけど、よろしくお願いします。サイトさん! ミス・ヴァリエー"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "あの、あのっ!ふつつかものですけど、よろしくお願いします。サイトさん! ミス・ヴァリエール!" timeout 60.0
        assert "あの、あのっ!ふつつかものですけど、よろしくお願いします。サイトさん! ミス・ヴァリエール!"
    testcase d_0914:
        description "chapters/1/script-ch1_7.rpy:323 あ、ああ、よろしく......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "あ、ああ、よろしく......。" timeout 60.0
        assert "あ、ああ、よろしく......。"
    testcase d_0915:
        description "chapters/1/script-ch1_7.rpy:326 ......。"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0916:
        description "chapters/1/script-ch1_7.rpy:328 (何も起きなければいいんだけどな......)"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until "(何も起きなければいいんだけどな......)" timeout 60.0
        assert "(何も起きなければいいんだけどな......)"
    testcase d_0917:
        description "chapters/1/script-ch1_8.rpy:6 おや?4人そろって、学院長に呼ばれたらしいが、いったいどうしたんだい?"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "おや?4人そろって、学院長に呼ばれたらしいが、いったいどうしたんだい?" timeout 60.0
        assert "おや?4人そろって、学院長に呼ばれたらしいが、いったいどうしたんだい?"
    testcase d_0918:
        description "chapters/1/script-ch1_8.rpy:9 (ギーシュは、ルイズのクラスメイト。 土の系統の魔法が得意。 二つ名は「青銅のギーシュ」"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "(ギーシュは、ルイズのクラスメイト。 土の系統の魔法が得意。 二つ名は「青銅のギーシュ」)" timeout 60.0
        assert "(ギーシュは、ルイズのクラスメイト。 土の系統の魔法が得意。 二つ名は「青銅のギーシュ」)"
    testcase d_0919:
        description "chapters/1/script-ch1_8.rpy:10 (女たらしで、キザだが、 どうにも憎めないヤツだ)"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "(女たらしで、キザだが、 どうにも憎めないヤツだ)" timeout 60.0
        assert "(女たらしで、キザだが、 どうにも憎めないヤツだ)"
    testcase d_0920:
        description "chapters/1/script-ch1_8.rpy:14 ......ちょっと、ね。不幸な事故があったの。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "......ちょっと、ね。不幸な事故があったの。" timeout 60.0
        assert "......ちょっと、ね。不幸な事故があったの。"
    testcase d_0921:
        description "chapters/1/script-ch1_8.rpy:18 そうそう。ルイズがうっかり、魔法で平民の部屋を壊しちゃっただけよ。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "そうそう。ルイズがうっかり、魔法で平民の部屋を壊しちゃっただけよ。" timeout 60.0
        assert "そうそう。ルイズがうっかり、魔法で平民の部屋を壊しちゃっただけよ。"
    testcase d_0922:
        description "chapters/1/script-ch1_8.rpy:22 はっはっは。相変わらずだなあルイズは。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "はっはっは。相変わらずだなあルイズは。" timeout 60.0
        assert "はっはっは。相変わらずだなあルイズは。"
    testcase d_0923:
        description "chapters/1/script-ch1_8.rpy:26 くっ......!"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "くっ......!" timeout 60.0
        assert "くっ......!"
    testcase d_0924:
        description "chapters/1/script-ch1_8.rpy:28 (言い返せなくて怒りを溜め込んでるなあ。 爆発しないうちに逃げたいぞ、俺は)"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "(言い返せなくて怒りを溜め込んでるなあ。 爆発しないうちに逃げたいぞ、俺は)" timeout 60.0
        assert "(言い返せなくて怒りを溜め込んでるなあ。 爆発しないうちに逃げたいぞ、俺は)"
    testcase d_0925:
        description "chapters/1/script-ch1_8.rpy:31 ところで、例の平民はどこにいるんだい?このギーシュ。一度は見てみたいと思ったんだけど。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "ところで、例の平民はどこにいるんだい?このギーシュ。一度は見てみたいと思ったんだけど。" timeout 60.0
        assert "ところで、例の平民はどこにいるんだい?このギーシュ。一度は見てみたいと思ったんだけど。"
    testcase d_0926:
        description "chapters/1/script-ch1_8.rpy:35 ......。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0927:
        description "chapters/1/script-ch1_8.rpy:39 ところでモンモランシー?改めて尋ねたいことがあるんだけど。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "ところでモンモランシー?改めて尋ねたいことがあるんだけど。" timeout 60.0
        assert "ところでモンモランシー?改めて尋ねたいことがあるんだけど。"
    testcase d_0928:
        description "chapters/1/script-ch1_8.rpy:42 な、なにかしら?"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "な、なにかしら?" timeout 60.0
        assert "な、なにかしら?"
    testcase d_0929:
        description "chapters/1/script-ch1_8.rpy:46 ......なんで目線をそらすのかしら。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "......なんで目線をそらすのかしら。" timeout 60.0
        assert "......なんで目線をそらすのかしら。"
    testcase d_0930:
        description "chapters/1/script-ch1_8.rpy:49 ......いえ、別に。ちょっと首の体操をしてるだけよ。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "......いえ、別に。ちょっと首の体操をしてるだけよ。" timeout 60.0
        assert "......いえ、別に。ちょっと首の体操をしてるだけよ。"
    testcase d_0931:
        description "chapters/1/script-ch1_8.rpy:53 ちゃんと黙っててって言ったでしょ!なんでこんなにばれまくってるのよ!"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "ちゃんと黙っててって言ったでしょ!なんでこんなにばれまくってるのよ!" timeout 60.0
        assert "ちゃんと黙っててって言ったでしょ!なんでこんなにばれまくってるのよ!"
    testcase d_0932:
        description "chapters/1/script-ch1_8.rpy:57 あ、あはは......。ごめんなさい、つい。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "あ、あはは......。ごめんなさい、つい。" timeout 60.0
        assert "あ、あはは......。ごめんなさい、つい。"
    testcase d_0933:
        description "chapters/1/script-ch1_8.rpy:60 つい、じゃないわよ、もう。秘密って言ったのにこれじゃ、先が思いやられるわ。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "つい、じゃないわよ、もう。秘密って言ったのにこれじゃ、先が思いやられるわ。" timeout 60.0
        assert "つい、じゃないわよ、もう。秘密って言ったのにこれじゃ、先が思いやられるわ。"
    testcase d_0934:
        description "chapters/1/script-ch1_8.rpy:64 え、なんで秘密なんだい?麗しのモンモランシーがぼくに隠し事をするはずがないじゃないか?"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "え、なんで秘密なんだい?麗しのモンモランシーがぼくに隠し事をするはずがないじゃないか?" timeout 60.0
        assert "え、なんで秘密なんだい?麗しのモンモランシーがぼくに隠し事をするはずがないじゃないか?"
    testcase d_0935:
        description "chapters/1/script-ch1_8.rpy:68 ......ごめんなさい、ルイズ。今初めて話しちゃったことを後悔したわ、わたし。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "......ごめんなさい、ルイズ。今初めて話しちゃったことを後悔したわ、わたし。" timeout 60.0
        assert "......ごめんなさい、ルイズ。今初めて話しちゃったことを後悔したわ、わたし。"
    testcase d_0936:
        description "chapters/1/script-ch1_8.rpy:72 ええ?ぼくが、きみに何か悪いことをしたのかい!?"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "ええ?ぼくが、きみに何か悪いことをしたのかい!?" timeout 60.0
        assert "ええ?ぼくが、きみに何か悪いことをしたのかい!?"
    testcase d_0937:
        description "chapters/1/script-ch1_8.rpy:76 モンモランシー。わたし、同情するわ。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "モンモランシー。わたし、同情するわ。" timeout 60.0
        assert "モンモランシー。わたし、同情するわ。"
    testcase d_0938:
        description "chapters/1/script-ch1_8.rpy:80 右に同じ。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "右に同じ。" timeout 60.0
        assert "右に同じ。"
    testcase d_0939:
        description "chapters/1/script-ch1_8.rpy:84 えええ!?みんなして、ぼくが何をしたと言うんだ?"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "えええ!?みんなして、ぼくが何をしたと言うんだ?" timeout 60.0
        assert "えええ!?みんなして、ぼくが何をしたと言うんだ?"
    testcase d_0940:
        description "chapters/1/script-ch1_8.rpy:88 まぁ、それはおいておいて。後でもう一度、彼女の様子を見に行きましょ。そろそろ検査の必要も"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "まぁ、それはおいておいて。後でもう一度、彼女の様子を見に行きましょ。そろそろ検査の必要もあるしね。" timeout 60.0
        assert "まぁ、それはおいておいて。後でもう一度、彼女の様子を見に行きましょ。そろそろ検査の必要もあるしね。"
    testcase d_0941:
        description "chapters/1/script-ch1_8.rpy:92 そうね。じゃあ、わたしは授業があるから、終わったら全員で集合ってことでいい?"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "そうね。じゃあ、わたしは授業があるから、終わったら全員で集合ってことでいい?" timeout 60.0
        assert "そうね。じゃあ、わたしは授業があるから、終わったら全員で集合ってことでいい?"
    testcase d_0942:
        description "chapters/1/script-ch1_8.rpy:95 わたしは構わないわ。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "わたしは構わないわ。" timeout 60.0
        assert "わたしは構わないわ。"
    testcase d_0943:
        description "chapters/1/script-ch1_8.rpy:99 ぼくもだよ。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "ぼくもだよ。" timeout 60.0
        assert "ぼくもだよ。"
    testcase d_0944:
        description "chapters/1/script-ch1_8.rpy:103 分かったわ。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0945:
        description "chapters/1/script-ch1_8.rpy:104 ......。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0946:
        description "chapters/1/script-ch1_8.rpy:108 俺も......いいけどさ。"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "俺も......いいけどさ。" timeout 60.0
        assert "俺も......いいけどさ。"
    testcase d_0947:
        description "chapters/1/script-ch1_8.rpy:110 (授業って、俺には役に立たない この世界の魔法や歴史の授業ばかり なんだよね)"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "(授業って、俺には役に立たない この世界の魔法や歴史の授業ばかり なんだよね)" timeout 60.0
        assert "(授業って、俺には役に立たない この世界の魔法や歴史の授業ばかり なんだよね)"
    testcase d_0948:
        description "chapters/1/script-ch1_8.rpy:111 (ルイズには悪いけど、 ちょっと出かけてきますか)"
        $ qa_reset_state()
        run Jump("ch1_8")
        advance until "(ルイズには悪いけど、 ちょっと出かけてきますか)" timeout 60.0
        assert "(ルイズには悪いけど、 ちょっと出かけてきますか)"
    testcase d_0949:
        description "chapters/1/script-ch1_8.rpy:130 音が何もしない......。どの世界の図書室も静かなもんなんだな。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "音が何もしない......。どの世界の図書室も静かなもんなんだな。" timeout 60.0
        assert "音が何もしない......。どの世界の図書室も静かなもんなんだな。"
    testcase d_0950:
        description "chapters/1/script-ch1_8.rpy:133 おや、あれは。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "おや、あれは。" timeout 60.0
        assert "おや、あれは。"
    testcase d_0951:
        description "chapters/1/script-ch1_8.rpy:137 よっ、タバサ。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "よっ、タバサ。" timeout 60.0
        assert "よっ、タバサ。"
    testcase d_0952:
        description "chapters/1/script-ch1_8.rpy:138 ......。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0953:
        description "chapters/1/script-ch1_8.rpy:141 (あれ、聞こえなかったのかな)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(あれ、聞こえなかったのかな)" timeout 60.0
        assert "(あれ、聞こえなかったのかな)"
    testcase d_0954:
        description "chapters/1/script-ch1_8.rpy:144 おーい、タバサ!"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "おーい、タバサ!" timeout 60.0
        assert "おーい、タバサ!"
    testcase d_0955:
        description "chapters/1/script-ch1_8.rpy:148 ......口を閉じる。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......口を閉じる。" timeout 60.0
        assert "......口を閉じる。"
    testcase d_0956:
        description "chapters/1/script-ch1_8.rpy:151 あ、ごめん。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "あ、ごめん。" timeout 60.0
        assert "あ、ごめん。"
    testcase d_0957:
        description "chapters/1/script-ch1_8.rpy:156 ......。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0958:
        description "chapters/1/script-ch1_8.rpy:157 (また、本に集中しちゃったよ)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(また、本に集中しちゃったよ)" timeout 60.0
        assert "(また、本に集中しちゃったよ)"
    testcase d_0959:
        description "chapters/1/script-ch1_8.rpy:160 タバサ?タバサさーん、もしもーし?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "タバサ?タバサさーん、もしもーし?" timeout 60.0
        assert "タバサ?タバサさーん、もしもーし?"
    testcase d_0960:
        description "chapters/1/script-ch1_8.rpy:164 ......。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0961:
        description "chapters/1/script-ch1_8.rpy:165 (うーむ。 ここまで無反応だと、あっぱれだ)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(うーむ。 ここまで無反応だと、あっぱれだ)" timeout 60.0
        assert "(うーむ。 ここまで無反応だと、あっぱれだ)"
    testcase d_0962:
        description "chapters/1/script-ch1_8.rpy:166 (でも、そこまで夢中になって読んでる本って いったいどんな内容なんだろう?)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(でも、そこまで夢中になって読んでる本って いったいどんな内容なんだろう?)" timeout 60.0
        assert "(でも、そこまで夢中になって読んでる本って いったいどんな内容なんだろう?)"
    testcase d_0963:
        description "chapters/1/script-ch1_8.rpy:170 (なにが書いてあるのか、 後ろから覗いてみるか)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(なにが書いてあるのか、 後ろから覗いてみるか)" timeout 60.0
        assert "(なにが書いてあるのか、 後ろから覗いてみるか)"
    testcase d_0964:
        description "chapters/1/script-ch1_8.rpy:173 どれどれ......?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "どれどれ......?" timeout 60.0
        assert "どれどれ......?"
    testcase d_0965:
        description "chapters/1/script-ch1_8.rpy:176 ......?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......?" timeout 60.0
        assert "......?"
    testcase d_0966:
        description "chapters/1/script-ch1_8.rpy:179 なにが書いてあるのか分かんねえ。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "なにが書いてあるのか分かんねえ。" timeout 60.0
        assert "なにが書いてあるのか分かんねえ。"
    testcase d_0967:
        description "chapters/1/script-ch1_8.rpy:180 (そういや、こっちの言葉は分かるけど、 文字は全然読めないんだった)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(そういや、こっちの言葉は分かるけど、 文字は全然読めないんだった)" timeout 60.0
        assert "(そういや、こっちの言葉は分かるけど、 文字は全然読めないんだった)"
    testcase d_0968:
        description "chapters/1/script-ch1_8.rpy:184 ......『風』系統に『火』系統を重ねる際生じる、特殊効果についての最新学説と各国討論"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......『風』系統に『火』系統を重ねる際生じる、特殊効果についての最新学説と各国討論の概説。" timeout 60.0
        assert "......『風』系統に『火』系統を重ねる際生じる、特殊効果についての最新学説と各国討論の概説。"
    testcase d_0969:
        description "chapters/1/script-ch1_8.rpy:187 へ?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0970:
        description "chapters/1/script-ch1_8.rpy:190 ......だから、あなたが読んでも無意味。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......だから、あなたが読んでも無意味。" timeout 60.0
        assert "......だから、あなたが読んでも無意味。"
    testcase d_0971:
        description "chapters/1/script-ch1_8.rpy:193 ああ......、そうなのか。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "ああ......、そうなのか。" timeout 60.0
        assert "ああ......、そうなのか。"
    testcase d_0972:
        description "chapters/1/script-ch1_8.rpy:194 (はなから読めないうえに、 内容が魔法に関する論文じゃ、 確かに俺には意味ないなあ)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(はなから読めないうえに、 内容が魔法に関する論文じゃ、 確かに俺には意味ないなあ)" timeout 60.0
        assert "(はなから読めないうえに、 内容が魔法に関する論文じゃ、 確かに俺には意味ないなあ)"
    testcase d_0973:
        description "chapters/1/script-ch1_8.rpy:197 悪い、邪魔したな。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "悪い、邪魔したな。" timeout 60.0
        assert "悪い、邪魔したな。"
    testcase d_0974:
        description "chapters/1/script-ch1_8.rpy:200 ......大丈夫。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......大丈夫。" timeout 60.0
        assert "......大丈夫。"
    testcase d_0975:
        description "chapters/1/script-ch1_8.rpy:203 (なにが書いてあるのか、 ちょっと借りてみるか)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(なにが書いてあるのか、 ちょっと借りてみるか)" timeout 60.0
        assert "(なにが書いてあるのか、 ちょっと借りてみるか)"
    testcase d_0976:
        description "chapters/1/script-ch1_8.rpy:206 どれどれ......?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "どれどれ......?" timeout 60.0
        assert "どれどれ......?"
    testcase d_0977:
        description "chapters/1/script-ch1_8.rpy:209 ......。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0978:
        description "chapters/1/script-ch1_8.rpy:215 ......?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......?" timeout 60.0
        assert "......?"
    testcase d_0979:
        description "chapters/1/script-ch1_8.rpy:218 なんだ、これ?なにが書いてあるのか、さっぱり分からねえ。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "なんだ、これ?なにが書いてあるのか、さっぱり分からねえ。" timeout 60.0
        assert "なんだ、これ?なにが書いてあるのか、さっぱり分からねえ。"
    testcase d_0980:
        description "chapters/1/script-ch1_8.rpy:220 (そういや、こっちの言葉は分かるけど、 文字は全然読めないんだった)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(そういや、こっちの言葉は分かるけど、 文字は全然読めないんだった)" timeout 60.0
        assert "(そういや、こっちの言葉は分かるけど、 文字は全然読めないんだった)"
    testcase d_0981:
        description "chapters/1/script-ch1_8.rpy:224 ......『風』系統に『火』系統を重ねる際生じる、特殊効果についての最新学説と各国討論"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......『風』系統に『火』系統を重ねる際生じる、特殊効果についての最新学説と各国討論の概説。" timeout 60.0
        assert "......『風』系統に『火』系統を重ねる際生じる、特殊効果についての最新学説と各国討論の概説。"
    testcase d_0982:
        description "chapters/1/script-ch1_8.rpy:227 へ?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0983:
        description "chapters/1/script-ch1_8.rpy:230 ......あなたには、分からなくてもいいこと。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......あなたには、分からなくてもいいこと。" timeout 60.0
        assert "......あなたには、分からなくてもいいこと。"
    testcase d_0984:
        description "chapters/1/script-ch1_8.rpy:233 ああ......、そうなのか。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "ああ......、そうなのか。" timeout 60.0
        assert "ああ......、そうなのか。"
    testcase d_0985:
        description "chapters/1/script-ch1_8.rpy:234 (はなから読めないうえに、 内容が魔法に関する論文じゃ、 確かに俺には意味ないなあ)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(はなから読めないうえに、 内容が魔法に関する論文じゃ、 確かに俺には意味ないなあ)" timeout 60.0
        assert "(はなから読めないうえに、 内容が魔法に関する論文じゃ、 確かに俺には意味ないなあ)"
    testcase d_0986:
        description "chapters/1/script-ch1_8.rpy:237 悪い、邪魔したな。はい、本。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "悪い、邪魔したな。はい、本。" timeout 60.0
        assert "悪い、邪魔したな。はい、本。"
    testcase d_0987:
        description "chapters/1/script-ch1_8.rpy:240 ......。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0988:
        description "chapters/1/script-ch1_8.rpy:241 (無表情だから分かんないけど、 ひょっとして怒ってるのかな)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(無表情だから分かんないけど、 ひょっとして怒ってるのかな)" timeout 60.0
        assert "(無表情だから分かんないけど、 ひょっとして怒ってるのかな)"
    testcase d_0989:
        description "chapters/1/script-ch1_8.rpy:242 (考えたら、いきなり読んでる本を 取り上げたら普通は気分悪くするよなあ。 まずいことしち"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(考えたら、いきなり読んでる本を 取り上げたら普通は気分悪くするよなあ。 まずいことしちまったか)" timeout 60.0
        assert "(考えたら、いきなり読んでる本を 取り上げたら普通は気分悪くするよなあ。 まずいことしちまったか)"
    testcase d_0990:
        description "chapters/1/script-ch1_8.rpy:245 (なにが書いてあるのか、 タバサに聞いてみるか)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(なにが書いてあるのか、 タバサに聞いてみるか)" timeout 60.0
        assert "(なにが書いてあるのか、 タバサに聞いてみるか)"
    testcase d_0991:
        description "chapters/1/script-ch1_8.rpy:248 なあ、いったいなにが書いてあるんだ?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "なあ、いったいなにが書いてあるんだ?" timeout 60.0
        assert "なあ、いったいなにが書いてあるんだ?"
    testcase d_0992:
        description "chapters/1/script-ch1_8.rpy:251 ......あなたは知らなくていいこと。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......あなたは知らなくていいこと。" timeout 60.0
        assert "......あなたは知らなくていいこと。"
    testcase d_0993:
        description "chapters/1/script-ch1_8.rpy:257 ......いや、まあ。そうかもしんないけど。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......いや、まあ。そうかもしんないけど。" timeout 60.0
        assert "......いや、まあ。そうかもしんないけど。"
    testcase d_0994:
        description "chapters/1/script-ch1_8.rpy:258 (よく考えたら、 俺、どのみち文字読めないしな)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(よく考えたら、 俺、どのみち文字読めないしな)" timeout 60.0
        assert "(よく考えたら、 俺、どのみち文字読めないしな)"
    testcase d_0995:
        description "chapters/1/script-ch1_8.rpy:261 ええーと、せめて説明だけでもしてくれないかな。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "ええーと、せめて説明だけでもしてくれないかな。" timeout 60.0
        assert "ええーと、せめて説明だけでもしてくれないかな。"
    testcase d_0996:
        description "chapters/1/script-ch1_8.rpy:263 ......。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0997:
        description "chapters/1/script-ch1_8.rpy:266 駄目かな?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "駄目かな?" timeout 60.0
        assert "駄目かな?"
    testcase d_0998:
        description "chapters/1/script-ch1_8.rpy:270 ......『風』系統に『火』系統を重ねる際生じる、特殊効果についての最新学説と各国討論"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......『風』系統に『火』系統を重ねる際生じる、特殊効果についての最新学説と各国討論の概説。" timeout 60.0
        assert "......『風』系統に『火』系統を重ねる際生じる、特殊効果についての最新学説と各国討論の概説。"
    testcase d_0999:
        description "chapters/1/script-ch1_8.rpy:273 へ?"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_1000:
        description "chapters/1/script-ch1_8.rpy:276 ......だから、あなたが読んでも無意味。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......だから、あなたが読んでも無意味。" timeout 60.0
        assert "......だから、あなたが読んでも無意味。"
    testcase d_1001:
        description "chapters/1/script-ch1_8.rpy:279 ああ......、そうなのか。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "ああ......、そうなのか。" timeout 60.0
        assert "ああ......、そうなのか。"
    testcase d_1002:
        description "chapters/1/script-ch1_8.rpy:280 (はなから読めないうえに、 内容が魔法に関する論文じゃ、 確かに俺には意味ないなあ)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(はなから読めないうえに、 内容が魔法に関する論文じゃ、 確かに俺には意味ないなあ)" timeout 60.0
        assert "(はなから読めないうえに、 内容が魔法に関する論文じゃ、 確かに俺には意味ないなあ)"
    testcase d_1003:
        description "chapters/1/script-ch1_8.rpy:283 悪い、邪魔したな。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "悪い、邪魔したな。" timeout 60.0
        assert "悪い、邪魔したな。"
    testcase d_1004:
        description "chapters/1/script-ch1_8.rpy:287 ......別に。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......別に。" timeout 60.0
        assert "......別に。"
    testcase d_1005:
        description "chapters/1/script-ch1_8.rpy:288 (しつこく聞いたのは悪かったかな。 ......あまり怒ってるようじゃない みたいだけど"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(しつこく聞いたのは悪かったかな。 ......あまり怒ってるようじゃない みたいだけど)" timeout 60.0
        assert "(しつこく聞いたのは悪かったかな。 ......あまり怒ってるようじゃない みたいだけど)"
    testcase d_1006:
        description "chapters/1/script-ch1_8.rpy:291 じゃ、俺は失礼するよ。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "じゃ、俺は失礼するよ。" timeout 60.0
        assert "じゃ、俺は失礼するよ。"
    testcase d_1007:
        description "chapters/1/script-ch1_8.rpy:293 ......。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1008:
        description "chapters/1/script-ch1_8.rpy:294 (今、かすかにうなずいたような気が したけど......。 了解したってことなのかな?)"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "(今、かすかにうなずいたような気が したけど......。 了解したってことなのかな?)" timeout 60.0
        assert "(今、かすかにうなずいたような気が したけど......。 了解したってことなのかな?)"
    testcase d_1009:
        description "chapters/1/script-ch1_8.rpy:297 ま、いいか。"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until "ま、いいか。" timeout 60.0
        assert "ま、いいか。"
    testcase d_1010:
        description "chapters/1/script-ch1_8.rpy:309 キュルケー、いるかー?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "キュルケー、いるかー?" timeout 60.0
        assert "キュルケー、いるかー?"
    testcase d_1011:
        description "chapters/1/script-ch1_8.rpy:312 あら、ダーリン?鍵は掛けてないわよ。入るんだったらどうぞ。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "あら、ダーリン?鍵は掛けてないわよ。入るんだったらどうぞ。" timeout 60.0
        assert "あら、ダーリン?鍵は掛けてないわよ。入るんだったらどうぞ。"
    testcase d_1012:
        description "chapters/1/script-ch1_8.rpy:315 んじゃ、ちょっと失礼しまーす。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "んじゃ、ちょっと失礼しまーす。" timeout 60.0
        assert "んじゃ、ちょっと失礼しまーす。"
    testcase d_1013:
        description "chapters/1/script-ch1_8.rpy:322 いらっしゃい。珍しいわね、どうしたの?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "いらっしゃい。珍しいわね、どうしたの?" timeout 60.0
        assert "いらっしゃい。珍しいわね、どうしたの?"
    testcase d_1014:
        description "chapters/1/script-ch1_8.rpy:327 いや、別に用はないんだけ......ど......。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "いや、別に用はないんだけ......ど......。" timeout 60.0
        assert "いや、別に用はないんだけ......ど......。"
    testcase d_1015:
        description "chapters/1/script-ch1_8.rpy:331 なっ、なななー!?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "なっ、なななー!?" timeout 60.0
        assert "なっ、なななー!?"
    testcase d_1016:
        description "chapters/1/script-ch1_8.rpy:335 え?なに!?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "え?なに!?" timeout 60.0
        assert "え?なに!?"
    testcase d_1017:
        description "chapters/1/script-ch1_8.rpy:338 その格好はー!?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "その格好はー!?" timeout 60.0
        assert "その格好はー!?"
    testcase d_1018:
        description "chapters/1/script-ch1_8.rpy:342 え?この格好がどうかした?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "え?この格好がどうかした?" timeout 60.0
        assert "え?この格好がどうかした?"
    testcase d_1019:
        description "chapters/1/script-ch1_8.rpy:345 どうかした?じゃねえー!"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "どうかした?じゃねえー!" timeout 60.0
        assert "どうかした?じゃねえー!"
    testcase d_1020:
        description "chapters/1/script-ch1_8.rpy:349 (こっ、こういうときは紳士的に目を閉じる のが礼儀というものだよな。 ジェントルマンとし"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "(こっ、こういうときは紳士的に目を閉じる のが礼儀というものだよな。 ジェントルマンとして!)" timeout 60.0
        assert "(こっ、こういうときは紳士的に目を閉じる のが礼儀というものだよな。 ジェントルマンとして!)"
    testcase d_1021:
        description "chapters/1/script-ch1_8.rpy:353 あら、どうしちゃったのよダーリン。いきなり目をつぶっちゃって。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "あら、どうしちゃったのよダーリン。いきなり目をつぶっちゃって。" timeout 60.0
        assert "あら、どうしちゃったのよダーリン。いきなり目をつぶっちゃって。"
    testcase d_1022:
        description "chapters/1/script-ch1_8.rpy:356 それより、早いとこ服を着ろよ。俺、目をつぶってるから。なんだったら外に出てもいい。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "それより、早いとこ服を着ろよ。俺、目をつぶってるから。なんだったら外に出てもいい。" timeout 60.0
        assert "それより、早いとこ服を着ろよ。俺、目をつぶってるから。なんだったら外に出てもいい。"
    testcase d_1023:
        description "chapters/1/script-ch1_8.rpy:359 あら、そんなこと気にしなくていいのに。どうせ、部屋にいるときはこのままだし。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "あら、そんなこと気にしなくていいのに。どうせ、部屋にいるときはこのままだし。" timeout 60.0
        assert "あら、そんなこと気にしなくていいのに。どうせ、部屋にいるときはこのままだし。"
    testcase d_1024:
        description "chapters/1/script-ch1_8.rpy:362 そりゃ、部屋にいるときはどんな格好しても自由だと俺も思いますけど、でも、俺、一応オトコノ"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "そりゃ、部屋にいるときはどんな格好しても自由だと俺も思いますけど、でも、俺、一応オトコノコなんですよ。" timeout 60.0
        assert "そりゃ、部屋にいるときはどんな格好しても自由だと俺も思いますけど、でも、俺、一応オトコノコなんですよ。"
    testcase d_1025:
        description "chapters/1/script-ch1_8.rpy:365 あ、もしかして興奮した?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "あ、もしかして興奮した?" timeout 60.0
        assert "あ、もしかして興奮した?"
    testcase d_1026:
        description "chapters/1/script-ch1_8.rpy:368 正直に言うと後が怖いのであえて黙秘する!"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "正直に言うと後が怖いのであえて黙秘する!" timeout 60.0
        assert "正直に言うと後が怖いのであえて黙秘する!"
    testcase d_1027:
        description "chapters/1/script-ch1_8.rpy:371 後って......ああ、ルイズにばれると怖いのね。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "後って......ああ、ルイズにばれると怖いのね。" timeout 60.0
        assert "後って......ああ、ルイズにばれると怖いのね。"
    testcase d_1028:
        description "chapters/1/script-ch1_8.rpy:374 ......俺はなにも言ってないぞ?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "......俺はなにも言ってないぞ?" timeout 60.0
        assert "......俺はなにも言ってないぞ?"
    testcase d_1029:
        description "chapters/1/script-ch1_8.rpy:377 ま、いいわ。それより、いつまで目をつぶってるの?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "ま、いいわ。それより、いつまで目をつぶってるの?" timeout 60.0
        assert "ま、いいわ。それより、いつまで目をつぶってるの?"
    testcase d_1030:
        description "chapters/1/script-ch1_8.rpy:380 いつまでって、そりゃおまえが服を着るまで......。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "いつまでって、そりゃおまえが服を着るまで......。" timeout 60.0
        assert "いつまでって、そりゃおまえが服を着るまで......。"
    testcase d_1031:
        description "chapters/1/script-ch1_8.rpy:383 えい。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "えい。" timeout 60.0
        assert "えい。"
    testcase d_1032:
        description "chapters/1/script-ch1_8.rpy:387 (なー!? この胸に当たる柔らかく暖かい 幸せなふたつの感触はー!?)"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "(なー!? この胸に当たる柔らかく暖かい 幸せなふたつの感触はー!?)" timeout 60.0
        assert "(なー!? この胸に当たる柔らかく暖かい 幸せなふたつの感触はー!?)"
    testcase d_1033:
        description "chapters/1/script-ch1_8.rpy:390 うふふ、これでも目を開けないつもりかしら?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "うふふ、これでも目を開けないつもりかしら?" timeout 60.0
        assert "うふふ、これでも目を開けないつもりかしら?"
    testcase d_1034:
        description "chapters/1/script-ch1_8.rpy:393 う ゙ぉー!?駄目だ、我慢の限界だー!"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "う ゙ぉー!?駄目だ、我慢の限界だー!" timeout 60.0
        assert "う ゙ぉー!?駄目だ、我慢の限界だー!"
    testcase d_1035:
        description "chapters/1/script-ch1_8.rpy:398 (こ、これはチャンスですよ? この際じっくりと目の保養を......。 いや観察を!)"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "(こ、これはチャンスですよ? この際じっくりと目の保養を......。 いや観察を!)" timeout 60.0
        assert "(こ、これはチャンスですよ? この際じっくりと目の保養を......。 いや観察を!)"
    testcase d_1036:
        description "chapters/1/script-ch1_8.rpy:399 (......じいーっ)"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "(......じいーっ)" timeout 60.0
        assert "(......じいーっ)"
    testcase d_1037:
        description "chapters/1/script-ch1_8.rpy:404 ......ふふん?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "......ふふん?" timeout 60.0
        assert "......ふふん?"
    testcase d_1038:
        description "chapters/1/script-ch1_8.rpy:409 (改めて目の当たりにするとなんつーか、 すごいな......『ぼんっ、きゅっ、ぼんっ!』"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "(改めて目の当たりにするとなんつーか、 すごいな......『ぼんっ、きゅっ、ぼんっ!』 って感じで)" timeout 60.0
        assert "(改めて目の当たりにするとなんつーか、 すごいな......『ぼんっ、きゅっ、ぼんっ!』 って感じで)"
    testcase d_1039:
        description "chapters/1/script-ch1_8.rpy:412 ふふっ、どうかしら?興奮する?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "ふふっ、どうかしら?興奮する?" timeout 60.0
        assert "ふふっ、どうかしら?興奮する?"
    testcase d_1040:
        description "chapters/1/script-ch1_8.rpy:417 すっごく......。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "すっごく......。" timeout 60.0
        assert "すっごく......。"
    testcase d_1041:
        description "chapters/1/script-ch1_8.rpy:420 あらん、正直ねえ。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "あらん、正直ねえ。" timeout 60.0
        assert "あらん、正直ねえ。"
    testcase d_1042:
        description "chapters/1/script-ch1_8.rpy:425 それじゃ、もっと近くで観察してみる?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "それじゃ、もっと近くで観察してみる?" timeout 60.0
        assert "それじゃ、もっと近くで観察してみる?"
    testcase d_1043:
        description "chapters/1/script-ch1_8.rpy:432 ももも、もっと近くって......ええ?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "ももも、もっと近くって......ええ?" timeout 60.0
        assert "ももも、もっと近くって......ええ?"
    testcase d_1044:
        description "chapters/1/script-ch1_8.rpy:437 いやねぇ、冗談よダーリン。今日はお互いの気持ちを高めるだけにしましょ?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "いやねぇ、冗談よダーリン。今日はお互いの気持ちを高めるだけにしましょ?" timeout 60.0
        assert "いやねぇ、冗談よダーリン。今日はお互いの気持ちを高めるだけにしましょ?"
    testcase d_1045:
        description "chapters/1/script-ch1_8.rpy:441 あ、ああ......。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "あ、ああ......。" timeout 60.0
        assert "あ、ああ......。"
    testcase d_1046:
        description "chapters/1/script-ch1_8.rpy:447 人前にそんなだらしない格好で出るんじゃありません!だいたい、年頃の女の子がそんなはしたな"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "人前にそんなだらしない格好で出るんじゃありません!だいたい、年頃の女の子がそんなはしたない!" timeout 60.0
        assert "人前にそんなだらしない格好で出るんじゃありません!だいたい、年頃の女の子がそんなはしたない!"
    testcase d_1047:
        description "chapters/1/script-ch1_8.rpy:451 なによー、いいじゃないこれくらい。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "なによー、いいじゃないこれくらい。" timeout 60.0
        assert "なによー、いいじゃないこれくらい。"
    testcase d_1048:
        description "chapters/1/script-ch1_8.rpy:457 良くない!普通に制服とか着てればいいだろう。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "良くない!普通に制服とか着てればいいだろう。" timeout 60.0
        assert "良くない!普通に制服とか着てればいいだろう。"
    testcase d_1049:
        description "chapters/1/script-ch1_8.rpy:460 いやよ、だって暑いんだもん。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "いやよ、だって暑いんだもん。" timeout 60.0
        assert "いやよ、だって暑いんだもん。"
    testcase d_1050:
        description "chapters/1/script-ch1_8.rpy:464 そういうもんなのか?"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "そういうもんなのか?" timeout 60.0
        assert "そういうもんなのか?"
    testcase d_1051:
        description "chapters/1/script-ch1_8.rpy:467 そういうものなの!"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "そういうものなの!" timeout 60.0
        assert "そういうものなの!"
    testcase d_1052:
        description "chapters/1/script-ch1_8.rpy:470 まあ、それじゃ仕方ないか......。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "まあ、それじゃ仕方ないか......。" timeout 60.0
        assert "まあ、それじゃ仕方ないか......。"
    testcase d_1053:
        description "chapters/1/script-ch1_8.rpy:473 と、とにかく。今日はカエリマスヨ。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "と、とにかく。今日はカエリマスヨ。" timeout 60.0
        assert "と、とにかく。今日はカエリマスヨ。"
    testcase d_1054:
        description "chapters/1/script-ch1_8.rpy:478 もう、ウブなダーリンも素敵。また、来てね。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "もう、ウブなダーリンも素敵。また、来てね。" timeout 60.0
        assert "もう、ウブなダーリンも素敵。また、来てね。"
    testcase d_1055:
        description "chapters/1/script-ch1_8.rpy:485 (ぜーっ、ぜーっ、ぜーっ......。 あ、危ないところだった)"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "(ぜーっ、ぜーっ、ぜーっ......。 あ、危ないところだった)" timeout 60.0
        assert "(ぜーっ、ぜーっ、ぜーっ......。 あ、危ないところだった)"
    testcase d_1056:
        description "chapters/1/script-ch1_8.rpy:487 (俺の理性が、限界を超えた青春の情動に 押し流されるところだった......)"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "(俺の理性が、限界を超えた青春の情動に 押し流されるところだった......)" timeout 60.0
        assert "(俺の理性が、限界を超えた青春の情動に 押し流されるところだった......)"
    testcase d_1057:
        description "chapters/1/script-ch1_8.rpy:491 ......おとなしく戻ろう。"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until "......おとなしく戻ろう。" timeout 60.0
        assert "......おとなしく戻ろう。"
    testcase d_1058:
        description "chapters/1/script-ch1_8.rpy:498 あ......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "あ......。" timeout 60.0
        assert "あ......。"
    testcase d_1059:
        description "chapters/1/script-ch1_8.rpy:505 や、やあ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "や、やあ。" timeout 60.0
        assert "や、やあ。"
    testcase d_1060:
        description "chapters/1/script-ch1_8.rpy:508 起きてて大丈夫か?疲れてるようだったら、ゆっくり横になっていた方がいいと思うぞ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "起きてて大丈夫か?疲れてるようだったら、ゆっくり横になっていた方がいいと思うぞ。" timeout 60.0
        assert "起きてて大丈夫か?疲れてるようだったら、ゆっくり横になっていた方がいいと思うぞ。"
    testcase d_1061:
        description "chapters/1/script-ch1_8.rpy:512 ううん、大丈夫。これくらいなら、特に問題はないみたい。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "ううん、大丈夫。これくらいなら、特に問題はないみたい。" timeout 60.0
        assert "ううん、大丈夫。これくらいなら、特に問題はないみたい。"
    testcase d_1062:
        description "chapters/1/script-ch1_8.rpy:515 そ、そっか。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "そ、そっか。" timeout 60.0
        assert "そ、そっか。"
    testcase d_1063:
        description "chapters/1/script-ch1_8.rpy:518 ああ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "ああ。" timeout 60.0
        assert "ああ。"
    testcase d_1064:
        description "chapters/1/script-ch1_8.rpy:522 ......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1065:
        description "chapters/1/script-ch1_8.rpy:525 ......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1066:
        description "chapters/1/script-ch1_8.rpy:529 (うおおーっ、気まずいっつーか 会話の間が持たねえー!)"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "(うおおーっ、気まずいっつーか 会話の間が持たねえー!)" timeout 60.0
        assert "(うおおーっ、気まずいっつーか 会話の間が持たねえー!)"
    testcase d_1067:
        description "chapters/1/script-ch1_8.rpy:530 (そもそも、聞きたいことは いくらでもあるのに、 何を聞いていいのか分かんねえ....."
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "(そもそも、聞きたいことは いくらでもあるのに、 何を聞いていいのか分かんねえ......)" timeout 60.0
        assert "(そもそも、聞きたいことは いくらでもあるのに、 何を聞いていいのか分かんねえ......)"
    testcase d_1068:
        description "chapters/1/script-ch1_8.rpy:533 え、ええと......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "え、ええと......。" timeout 60.0
        assert "え、ええと......。"
    testcase d_1069:
        description "chapters/1/script-ch1_8.rpy:537 あー、ええと......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "あー、ええと......。" timeout 60.0
        assert "あー、ええと......。"
    testcase d_1070:
        description "chapters/1/script-ch1_8.rpy:541 あ、ごめん。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "あ、ごめん。" timeout 60.0
        assert "あ、ごめん。"
    testcase d_1071:
        description "chapters/1/script-ch1_8.rpy:545 あ、いや、ど、どうぞ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "あ、いや、ど、どうぞ。" timeout 60.0
        assert "あ、いや、ど、どうぞ。"
    testcase d_1072:
        description "chapters/1/script-ch1_8.rpy:549 えと、そんな、平賀くんから。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "えと、そんな、平賀くんから。" timeout 60.0
        assert "えと、そんな、平賀くんから。"
    testcase d_1073:
        description "chapters/1/script-ch1_8.rpy:553 いや、そんな......そっちが先でいいよ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "いや、そんな......そっちが先でいいよ。" timeout 60.0
        assert "いや、そんな......そっちが先でいいよ。"
    testcase d_1074:
        description "chapters/1/script-ch1_8.rpy:555 (うわーっ! すっげー気まずい)"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "(うわーっ! すっげー気まずい)" timeout 60.0
        assert "(うわーっ! すっげー気まずい)"
    testcase d_1075:
        description "chapters/1/script-ch1_8.rpy:558 あ......そ、その......。たいしたことじゃない、から。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "あ......そ、その......。たいしたことじゃない、から。" timeout 60.0
        assert "あ......そ、その......。たいしたことじゃない、から。"
    testcase d_1076:
        description "chapters/1/script-ch1_8.rpy:561 いや、俺の方も、そんな......うん。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "いや、俺の方も、そんな......うん。" timeout 60.0
        assert "いや、俺の方も、そんな......うん。"
    testcase d_1077:
        description "chapters/1/script-ch1_8.rpy:563 ......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1078:
        description "chapters/1/script-ch1_8.rpy:566 ......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1079:
        description "chapters/1/script-ch1_8.rpy:569 あの、ええと......。俺っ、聞きたいことがあってさ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "あの、ええと......。俺っ、聞きたいことがあってさ。" timeout 60.0
        assert "あの、ええと......。俺っ、聞きたいことがあってさ。"
    testcase d_1080:
        description "chapters/1/script-ch1_8.rpy:575 なあに?何を聞きたいの?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "なあに?何を聞きたいの?" timeout 60.0
        assert "なあに?何を聞きたいの?"
    testcase d_1081:
        description "chapters/1/script-ch1_8.rpy:579 ってうわあっ!?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "ってうわあっ!?" timeout 60.0
        assert "ってうわあっ!?"
    testcase d_1082:
        description "chapters/1/script-ch1_8.rpy:583 ルイズ、おまえどこから湧いて出たんだよ!?たしか、授業に行くって言ってたよな?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "ルイズ、おまえどこから湧いて出たんだよ!?たしか、授業に行くって言ってたよな?" timeout 60.0
        assert "ルイズ、おまえどこから湧いて出たんだよ!?たしか、授業に行くって言ってたよな?"
    testcase d_1083:
        description "chapters/1/script-ch1_8.rpy:587 どこかの誰かさんが挙動不審だったから、気になって部屋に戻ってみたのよ。戻ってきて正解だっ"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "どこかの誰かさんが挙動不審だったから、気になって部屋に戻ってみたのよ。戻ってきて正解だったみたいね!" timeout 60.0
        assert "どこかの誰かさんが挙動不審だったから、気になって部屋に戻ってみたのよ。戻ってきて正解だったみたいね!"
    testcase d_1084:
        description "chapters/1/script-ch1_8.rpy:592 ご主人様が授業に出てる隙に、いったい何をしようとしていたのかしら?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "ご主人様が授業に出てる隙に、いったい何をしようとしていたのかしら?" timeout 60.0
        assert "ご主人様が授業に出てる隙に、いったい何をしようとしていたのかしら?"
    testcase d_1085:
        description "chapters/1/script-ch1_8.rpy:596 え、ええと......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "え、ええと......。" timeout 60.0
        assert "え、ええと......。"
    testcase d_1086:
        description "chapters/1/script-ch1_8.rpy:601 いやほら、考えたら今日はまだ部屋の片付けとか全然やってなかったから。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "いやほら、考えたら今日はまだ部屋の片付けとか全然やってなかったから。" timeout 60.0
        assert "いやほら、考えたら今日はまだ部屋の片付けとか全然やってなかったから。"
    testcase d_1087:
        description "chapters/1/script-ch1_8.rpy:605 ご主人様が学問に打ち込んでる間にやっておこうかなーなんて。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "ご主人様が学問に打ち込んでる間にやっておこうかなーなんて。" timeout 60.0
        assert "ご主人様が学問に打ち込んでる間にやっておこうかなーなんて。"
    testcase d_1088:
        description "chapters/1/script-ch1_8.rpy:609 え、そうなの?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "え、そうなの?" timeout 60.0
        assert "え、そうなの?"
    testcase d_1089:
        description "chapters/1/script-ch1_8.rpy:613 そう、そう。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "そう、そう。" timeout 60.0
        assert "そう、そう。"
    testcase d_1090:
        description "chapters/1/script-ch1_8.rpy:616 使い魔にしては、ずいぶん立派な心がけね。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "使い魔にしては、ずいぶん立派な心がけね。" timeout 60.0
        assert "使い魔にしては、ずいぶん立派な心がけね。"
    testcase d_1091:
        description "chapters/1/script-ch1_8.rpy:619 は、はは、そうかな。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "は、はは、そうかな。" timeout 60.0
        assert "は、はは、そうかな。"
    testcase d_1092:
        description "chapters/1/script-ch1_8.rpy:622 でも、わたしに黙ってやることでもないわよねぇ......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "でも、わたしに黙ってやることでもないわよねぇ......。" timeout 60.0
        assert "でも、わたしに黙ってやることでもないわよねぇ......。"
    testcase d_1093:
        description "chapters/1/script-ch1_8.rpy:626 いや、ほら。ご主人様に言われる前にやっておくのが、良い使い魔ってやつだろ?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "いや、ほら。ご主人様に言われる前にやっておくのが、良い使い魔ってやつだろ?" timeout 60.0
        assert "いや、ほら。ご主人様に言われる前にやっておくのが、良い使い魔ってやつだろ?"
    testcase d_1094:
        description "chapters/1/script-ch1_8.rpy:630 ふーん。まぁ、今日はそういうことにしてあげる。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "ふーん。まぁ、今日はそういうことにしてあげる。" timeout 60.0
        assert "ふーん。まぁ、今日はそういうことにしてあげる。"
    testcase d_1095:
        description "chapters/1/script-ch1_8.rpy:634 平賀くん......。すっかり尻に敷かれちゃって......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "平賀くん......。すっかり尻に敷かれちゃって......。" timeout 60.0
        assert "平賀くん......。すっかり尻に敷かれちゃって......。"
    testcase d_1096:
        description "chapters/1/script-ch1_8.rpy:638 なにいっ!?あ、いや、そんなことはない......と思いたい。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "なにいっ!?あ、いや、そんなことはない......と思いたい。" timeout 60.0
        assert "なにいっ!?あ、いや、そんなことはない......と思いたい。"
    testcase d_1097:
        description "chapters/1/script-ch1_8.rpy:642 えーと......なんとなく。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "えーと......なんとなく。" timeout 60.0
        assert "えーと......なんとなく。"
    testcase d_1098:
        description "chapters/1/script-ch1_8.rpy:645 な……！"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_1099:
        description "chapters/1/script-ch1_8.rpy:649 へ?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_1100:
        description "chapters/1/script-ch1_8.rpy:653 いや、本当。なんとなく気が向いたんで、ここに来たの。特に理由はないんだわ、これが。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "いや、本当。なんとなく気が向いたんで、ここに来たの。特に理由はないんだわ、これが。" timeout 60.0
        assert "いや、本当。なんとなく気が向いたんで、ここに来たの。特に理由はないんだわ、これが。"
    testcase d_1101:
        description "chapters/1/script-ch1_8.rpy:657 平賀くん......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "平賀くん......。" timeout 60.0
        assert "平賀くん......。"
    testcase d_1102:
        description "chapters/1/script-ch1_8.rpy:663 なによ、それ。もう少しまともな理由を考えなさいよ!"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "なによ、それ。もう少しまともな理由を考えなさいよ!" timeout 60.0
        assert "なによ、それ。もう少しまともな理由を考えなさいよ!"
    testcase d_1103:
        description "chapters/1/script-ch1_8.rpy:667 考えなさいよって言われてもなあ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "考えなさいよって言われてもなあ。" timeout 60.0
        assert "考えなさいよって言われてもなあ。"
    testcase d_1104:
        description "chapters/1/script-ch1_8.rpy:671 はあ......こんなのを相手に本気で怒るのも、バカみたいだわ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "はあ......こんなのを相手に本気で怒るのも、バカみたいだわ。" timeout 60.0
        assert "はあ......こんなのを相手に本気で怒るのも、バカみたいだわ。"
    testcase d_1105:
        description "chapters/1/script-ch1_8.rpy:675 そうです。ルイズさんの言うとおりです。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "そうです。ルイズさんの言うとおりです。" timeout 60.0
        assert "そうです。ルイズさんの言うとおりです。"
    testcase d_1106:
        description "chapters/1/script-ch1_8.rpy:678 ねえ?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "ねえ?" timeout 60.0
        assert "ねえ?"
    testcase d_1107:
        description "chapters/1/script-ch1_8.rpy:681 はい。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_1108:
        description "chapters/1/script-ch1_8.rpy:684 (ええっ、なんでそこで意気投合しちゃうの?)"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "(ええっ、なんでそこで意気投合しちゃうの?)" timeout 60.0
        assert "(ええっ、なんでそこで意気投合しちゃうの?)"
    testcase d_1109:
        description "chapters/1/script-ch1_8.rpy:689 春奈に一刻も早く聞きたいことがあったんだ。授業が終わるまで待ってなんていられるか。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "春奈に一刻も早く聞きたいことがあったんだ。授業が終わるまで待ってなんていられるか。" timeout 60.0
        assert "春奈に一刻も早く聞きたいことがあったんだ。授業が終わるまで待ってなんていられるか。"
    testcase d_1110:
        description "chapters/1/script-ch1_8.rpy:693 平賀くん......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "平賀くん......。" timeout 60.0
        assert "平賀くん......。"
    testcase d_1111:
        description "chapters/1/script-ch1_8.rpy:700 ふーん。で、何を聞きたいわけ?わたしの目の前で聞いてみなさいよ。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "ふーん。で、何を聞きたいわけ?わたしの目の前で聞いてみなさいよ。" timeout 60.0
        assert "ふーん。で、何を聞きたいわけ?わたしの目の前で聞いてみなさいよ。"
    testcase d_1112:
        description "chapters/1/script-ch1_8.rpy:704 い、いや、それがその......。何も浮かばなくてな。その、困ってるわけで。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "い、いや、それがその......。何も浮かばなくてな。その、困ってるわけで。" timeout 60.0
        assert "い、いや、それがその......。何も浮かばなくてな。その、困ってるわけで。"
    testcase d_1113:
        description "chapters/1/script-ch1_8.rpy:708 ほら、わたしに聞かれたくないこと、聞こうと思ってたんでしょ?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "ほら、わたしに聞かれたくないこと、聞こうと思ってたんでしょ?" timeout 60.0
        assert "ほら、わたしに聞かれたくないこと、聞こうと思ってたんでしょ?"
    testcase d_1114:
        description "chapters/1/script-ch1_8.rpy:711 え、ええー!?ちょ、ちょっと待って......。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "え、ええー!?ちょ、ちょっと待って......。" timeout 60.0
        assert "え、ええー!?ちょ、ちょっと待って......。"
    testcase d_1115:
        description "chapters/1/script-ch1_8.rpy:715 問答無用ー!!"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "問答無用ー!!" timeout 60.0
        assert "問答無用ー!!"
    testcase d_1116:
        description "chapters/1/script-ch1_8.rpy:726 まあいいわ。今から授業に戻れないし、みんなが来るまで、ここで待ちましょう。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "まあいいわ。今から授業に戻れないし、みんなが来るまで、ここで待ちましょう。" timeout 60.0
        assert "まあいいわ。今から授業に戻れないし、みんなが来るまで、ここで待ちましょう。"
    testcase d_1117:
        description "chapters/1/script-ch1_8.rpy:730 な……！"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_1118:
        description "chapters/1/script-ch1_8.rpy:734 何か文句ある?"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "何か文句ある?" timeout 60.0
        assert "何か文句ある?"
    testcase d_1119:
        description "chapters/1/script-ch1_8.rpy:738 ......ありません。"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until "......ありません。" timeout 60.0
        assert "......ありません。"
    testcase d_1120:
        description "chapters/1/script-ch1_8.rpy:748 ......。"
        $ qa_reset_state()
        run Jump("hallway_ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1121:
        description "chapters/1/script-ch1_8.rpy:749 (知り合いは誰もいないみたいだな)"
        $ qa_reset_state()
        run Jump("hallway_ch1_8")
        advance until "(知り合いは誰もいないみたいだな)" timeout 60.0
        assert "(知り合いは誰もいないみたいだな)"
    testcase d_1122:
        description "chapters/1/script-ch1_8.rpy:751 ......。"
        $ qa_reset_state()
        run Jump("hallway_ch1_8")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1123:
        description "chapters/1/script-ch1_8.rpy:752 (まぁ、何をするわけでもないし、 とりあえず、帰りますか)"
        $ qa_reset_state()
        run Jump("hallway_ch1_8")
        advance until "(まぁ、何をするわけでもないし、 とりあえず、帰りますか)" timeout 60.0
        assert "(まぁ、何をするわけでもないし、 とりあえず、帰りますか)"
    testcase d_1124:
        description "chapters/1/script-ch1_9.rpy:5 さて、みんな集まったわね。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "さて、みんな集まったわね。" timeout 60.0
        assert "さて、みんな集まったわね。"
    testcase d_1125:
        description "chapters/1/script-ch1_9.rpy:9 ええ、集まったわよ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "ええ、集まったわよ。" timeout 60.0
        assert "ええ、集まったわよ。"
    testcase d_1126:
        description "chapters/1/script-ch1_9.rpy:11 ......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1127:
        description "chapters/1/script-ch1_9.rpy:15 ふっ、可愛い娘さん。ぼくの専属の召使いにならないか?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "ふっ、可愛い娘さん。ぼくの専属の召使いにならないか?" timeout 60.0
        assert "ふっ、可愛い娘さん。ぼくの専属の召使いにならないか?"
    testcase d_1128:
        description "chapters/1/script-ch1_9.rpy:19 え、えっと......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "え、えっと......。" timeout 60.0
        assert "え、えっと......。"
    testcase d_1129:
        description "chapters/1/script-ch1_9.rpy:23 ギーシュ!あなた、また見境なく色目を使って!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "ギーシュ!あなた、また見境なく色目を使って!" timeout 60.0
        assert "ギーシュ!あなた、また見境なく色目を使って!"
    testcase d_1130:
        description "chapters/1/script-ch1_9.rpy:27 ふふっ、ヤキモチをやいてくれるのかい?ぼくのモンモランシー。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "ふふっ、ヤキモチをやいてくれるのかい?ぼくのモンモランシー。" timeout 60.0
        assert "ふふっ、ヤキモチをやいてくれるのかい?ぼくのモンモランシー。"
    testcase d_1131:
        description "chapters/1/script-ch1_9.rpy:30 だが、安心してくれ。ぼくの心は常にきみを忘れたりはしないから。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "だが、安心してくれ。ぼくの心は常にきみを忘れたりはしないから。" timeout 60.0
        assert "だが、安心してくれ。ぼくの心は常にきみを忘れたりはしないから。"
    testcase d_1132:
        description "chapters/1/script-ch1_9.rpy:34 わたしのことを忘れないだけで、すぐ他の娘にふらふらと目移りするでしょ!どこが安心できるの"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "わたしのことを忘れないだけで、すぐ他の娘にふらふらと目移りするでしょ!どこが安心できるのよ。" timeout 60.0
        assert "わたしのことを忘れないだけで、すぐ他の娘にふらふらと目移りするでしょ!どこが安心できるのよ。"
    testcase d_1133:
        description "chapters/1/script-ch1_9.rpy:38 っていうか、おまえまで来る必要あるのか?一回見たら、すぐ帰れよ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "っていうか、おまえまで来る必要あるのか?一回見たら、すぐ帰れよ。" timeout 60.0
        assert "っていうか、おまえまで来る必要あるのか?一回見たら、すぐ帰れよ。"
    testcase d_1134:
        description "chapters/1/script-ch1_9.rpy:42 失敬な言い方だな。ぼくが力を貸してやろうというのに、その言い方はないだろう。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "失敬な言い方だな。ぼくが力を貸してやろうというのに、その言い方はないだろう。" timeout 60.0
        assert "失敬な言い方だな。ぼくが力を貸してやろうというのに、その言い方はないだろう。"
    testcase d_1135:
        description "chapters/1/script-ch1_9.rpy:46 仕方ないわよ。モンモランシーがばらしちゃったんだもの。この際、手を貸してもらうわ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "仕方ないわよ。モンモランシーがばらしちゃったんだもの。この際、手を貸してもらうわ。" timeout 60.0
        assert "仕方ないわよ。モンモランシーがばらしちゃったんだもの。この際、手を貸してもらうわ。"
    testcase d_1136:
        description "chapters/1/script-ch1_9.rpy:50 むむむむむ......。何だか、屈辱的な言い回しだが、まぁ、いいだろう......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "むむむむむ......。何だか、屈辱的な言い回しだが、まぁ、いいだろう......。" timeout 60.0
        assert "むむむむむ......。何だか、屈辱的な言い回しだが、まぁ、いいだろう......。"
    testcase d_1137:
        description "chapters/1/script-ch1_9.rpy:54 はいはい。騒ぎもそこまで。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "はいはい。騒ぎもそこまで。" timeout 60.0
        assert "はいはい。騒ぎもそこまで。"
    testcase d_1138:
        description "chapters/1/script-ch1_9.rpy:57 まず、どこに居てもらうか......、それが問題になりそうね。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "まず、どこに居てもらうか......、それが問題になりそうね。" timeout 60.0
        assert "まず、どこに居てもらうか......、それが問題になりそうね。"
    testcase d_1139:
        description "chapters/1/script-ch1_9.rpy:61 居場所って......ここじゃ駄目なのか?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "居場所って......ここじゃ駄目なのか?" timeout 60.0
        assert "居場所って......ここじゃ駄目なのか?"
    testcase d_1140:
        description "chapters/1/script-ch1_9.rpy:65 平民を隠し通すなんて、大変なことだろう。少なくとも、ぼくらの手に負える事態じゃないような"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "平民を隠し通すなんて、大変なことだろう。少なくとも、ぼくらの手に負える事態じゃないような気がするんだが?" timeout 60.0
        assert "平民を隠し通すなんて、大変なことだろう。少なくとも、ぼくらの手に負える事態じゃないような気がするんだが?"
    testcase d_1141:
        description "chapters/1/script-ch1_9.rpy:70 あら、大丈夫よ。この娘には、すぐに出てってもらうから。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "あら、大丈夫よ。この娘には、すぐに出てってもらうから。" timeout 60.0
        assert "あら、大丈夫よ。この娘には、すぐに出てってもらうから。"
    testcase d_1142:
        description "chapters/1/script-ch1_9.rpy:74 なに!?ちょっと待て、ルイズ!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "なに!?ちょっと待て、ルイズ!" timeout 60.0
        assert "なに!?ちょっと待て、ルイズ!"
    testcase d_1143:
        description "chapters/1/script-ch1_9.rpy:78 なによ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "なによ。" timeout 60.0
        assert "なによ。"
    testcase d_1144:
        description "chapters/1/script-ch1_9.rpy:81 おまえ......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "おまえ......。" timeout 60.0
        assert "おまえ......。"
    testcase d_1145:
        description "chapters/1/script-ch1_9.rpy:87 そこをなんとかならないか？"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "そこをなんとかならないか？" timeout 60.0
        assert "そこをなんとかならないか？"
    testcase d_1146:
        description "chapters/1/script-ch1_9.rpy:90 なんとかって、なによ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "なんとかって、なによ。" timeout 60.0
        assert "なんとかって、なによ。"
    testcase d_1147:
        description "chapters/1/script-ch1_9.rpy:93 平民1人をわたし達だけでかくまえって言うの?そんなの無理だわ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "平民1人をわたし達だけでかくまえって言うの?そんなの無理だわ。" timeout 60.0
        assert "平民1人をわたし達だけでかくまえって言うの?そんなの無理だわ。"
    testcase d_1148:
        description "chapters/1/script-ch1_9.rpy:96 だ、だけど、可哀相じゃないか。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "だ、だけど、可哀相じゃないか。" timeout 60.0
        assert "だ、だけど、可哀相じゃないか。"
    testcase d_1149:
        description "chapters/1/script-ch1_9.rpy:104 そんなひどいこと言うなよ！"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "そんなひどいこと言うなよ！" timeout 60.0
        assert "そんなひどいこと言うなよ！"
    testcase d_1150:
        description "chapters/1/script-ch1_9.rpy:107 なにがひどいのよ。わたしは当たり前のことを言ってるだけよ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "なにがひどいのよ。わたしは当たり前のことを言ってるだけよ。" timeout 60.0
        assert "なにがひどいのよ。わたしは当たり前のことを言ってるだけよ。"
    testcase d_1151:
        description "chapters/1/script-ch1_9.rpy:114 彼女を1人でこの世界に放り出すつもりかよ!それがひどいって言ってんじゃねえか。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "彼女を1人でこの世界に放り出すつもりかよ!それがひどいって言ってんじゃねえか。" timeout 60.0
        assert "彼女を1人でこの世界に放り出すつもりかよ!それがひどいって言ってんじゃねえか。"
    testcase d_1152:
        description "chapters/1/script-ch1_9.rpy:118 元々は、この娘が道ばたで倒れてたから介抱するために学院まで連れてきたわけでしょ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "元々は、この娘が道ばたで倒れてたから介抱するために学院まで連れてきたわけでしょ。" timeout 60.0
        assert "元々は、この娘が道ばたで倒れてたから介抱するために学院まで連れてきたわけでしょ。"
    testcase d_1153:
        description "chapters/1/script-ch1_9.rpy:122 お、おう。そうだけど......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "お、おう。そうだけど......。" timeout 60.0
        assert "お、おう。そうだけど......。"
    testcase d_1154:
        description "chapters/1/script-ch1_9.rpy:125 一晩休んで疲れはとれたみたいだし、なら部外者が学院にいるのはおかしいの。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "一晩休んで疲れはとれたみたいだし、なら部外者が学院にいるのはおかしいの。" timeout 60.0
        assert "一晩休んで疲れはとれたみたいだし、なら部外者が学院にいるのはおかしいの。"
    testcase d_1155:
        description "chapters/1/script-ch1_9.rpy:128 わたし、なにか間違ったこと言ってる?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "わたし、なにか間違ったこと言ってる?" timeout 60.0
        assert "わたし、なにか間違ったこと言ってる?"
    testcase d_1156:
        description "chapters/1/script-ch1_9.rpy:131 そ、それは......。その理屈は間違ってないけど......、でも、そんなの薄情だろ!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "そ、それは......。その理屈は間違ってないけど......、でも、そんなの薄情だろ!" timeout 60.0
        assert "そ、それは......。その理屈は間違ってないけど......、でも、そんなの薄情だろ!"
    testcase d_1157:
        description "chapters/1/script-ch1_9.rpy:135 それじゃあ、わたし達でこの先どうやって彼女の面倒を見てくの?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "それじゃあ、わたし達でこの先どうやって彼女の面倒を見てくの?" timeout 60.0
        assert "それじゃあ、わたし達でこの先どうやって彼女の面倒を見てくの?"
    testcase d_1158:
        description "chapters/1/script-ch1_9.rpy:138 犬や猫じゃないのよ。そんなこと、無理に決まってるじゃない。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "犬や猫じゃないのよ。そんなこと、無理に決まってるじゃない。" timeout 60.0
        assert "犬や猫じゃないのよ。そんなこと、無理に決まってるじゃない。"
    testcase d_1159:
        description "chapters/1/script-ch1_9.rpy:142 なんだとお......!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "なんだとお......!" timeout 60.0
        assert "なんだとお......!"
    testcase d_1160:
        description "chapters/1/script-ch1_9.rpy:146 あのあの、サイトさんも、ミス・ヴァリエールも、落ち着いてください。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "あのあの、サイトさんも、ミス・ヴァリエールも、落ち着いてください。" timeout 60.0
        assert "あのあの、サイトさんも、ミス・ヴァリエールも、落ち着いてください。"
    testcase d_1161:
        description "chapters/1/script-ch1_9.rpy:150 ふーん......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "ふーん......。" timeout 60.0
        assert "ふーん......。"
    testcase d_1162:
        description "chapters/1/script-ch1_9.rpy:154 ねぇ、ルイズ？あなたもしかして、嫉妬してるわけ？"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "ねぇ、ルイズ？あなたもしかして、嫉妬してるわけ？" timeout 60.0
        assert "ねぇ、ルイズ？あなたもしかして、嫉妬してるわけ？"
    testcase d_1163:
        description "chapters/1/script-ch1_9.rpy:157 な……！"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_1164:
        description "chapters/1/script-ch1_9.rpy:161 サイトが彼女にご執心だから、そのまま追い出そうとしてるの?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "サイトが彼女にご執心だから、そのまま追い出そうとしてるの?" timeout 60.0
        assert "サイトが彼女にご執心だから、そのまま追い出そうとしてるの?"
    testcase d_1165:
        description "chapters/1/script-ch1_9.rpy:165 な......っ!そ、そ、そんなんじゃないわよ!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "な......っ!そ、そ、そんなんじゃないわよ!" timeout 60.0
        assert "な......っ!そ、そ、そんなんじゃないわよ!"
    testcase d_1166:
        description "chapters/1/script-ch1_9.rpy:169 だって、かくまうったってこの先ずっとってわけじゃないんでしょ?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "だって、かくまうったってこの先ずっとってわけじゃないんでしょ?" timeout 60.0
        assert "だって、かくまうったってこの先ずっとってわけじゃないんでしょ?"
    testcase d_1167:
        description "chapters/1/script-ch1_9.rpy:172 なのにそこまで必死になってるのは、嫉妬以外なにものでもないじゃない!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "なのにそこまで必死になってるのは、嫉妬以外なにものでもないじゃない!" timeout 60.0
        assert "なのにそこまで必死になってるのは、嫉妬以外なにものでもないじゃない!"
    testcase d_1168:
        description "chapters/1/script-ch1_9.rpy:176 そんなはずない!なんで、このサイトに嫉妬なんて、しなくちゃならないのよ!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "そんなはずない!なんで、このサイトに嫉妬なんて、しなくちゃならないのよ!" timeout 60.0
        assert "そんなはずない!なんで、このサイトに嫉妬なんて、しなくちゃならないのよ!"
    testcase d_1169:
        description "chapters/1/script-ch1_9.rpy:180 じゃあ、いいじゃない。当分の間でいいんでしょ、かくまってあげれば?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "じゃあ、いいじゃない。当分の間でいいんでしょ、かくまってあげれば?" timeout 60.0
        assert "じゃあ、いいじゃない。当分の間でいいんでしょ、かくまってあげれば?"
    testcase d_1170:
        description "chapters/1/script-ch1_9.rpy:184 う......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "う......。" timeout 60.0
        assert "う......。"
    testcase d_1171:
        description "chapters/1/script-ch1_9.rpy:188 ルイズ、頼む。彼女を、しばらくでいい、置いてやってくれ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "ルイズ、頼む。彼女を、しばらくでいい、置いてやってくれ。" timeout 60.0
        assert "ルイズ、頼む。彼女を、しばらくでいい、置いてやってくれ。"
    testcase d_1172:
        description "chapters/1/script-ch1_9.rpy:192 分かったわよ!当分の間かくまえばいいんでしょ!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "分かったわよ!当分の間かくまえばいいんでしょ!" timeout 60.0
        assert "分かったわよ!当分の間かくまえばいいんでしょ!"
    testcase d_1173:
        description "chapters/1/script-ch1_9.rpy:196 決まりね。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "決まりね。" timeout 60.0
        assert "決まりね。"
    testcase d_1174:
        description "chapters/1/script-ch1_9.rpy:200 ......サンキューな、ルイズ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "......サンキューな、ルイズ。" timeout 60.0
        assert "......サンキューな、ルイズ。"
    testcase d_1175:
        description "chapters/1/script-ch1_9.rpy:204 ありがとう、平賀くん。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "ありがとう、平賀くん。" timeout 60.0
        assert "ありがとう、平賀くん。"
    testcase d_1176:
        description "chapters/1/script-ch1_9.rpy:208 へ?い、いや、俺はなにも......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "へ?い、いや、俺はなにも......。" timeout 60.0
        assert "へ?い、いや、俺はなにも......。"
    testcase d_1177:
        description "chapters/1/script-ch1_9.rpy:212 やっぱさ、この世界に飛ばされて1人きりって、辛いじゃないか。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "やっぱさ、この世界に飛ばされて1人きりって、辛いじゃないか。" timeout 60.0
        assert "やっぱさ、この世界に飛ばされて1人きりって、辛いじゃないか。"
    testcase d_1178:
        description "chapters/1/script-ch1_9.rpy:216 でも、サイトと同じニホンってところから来たのなら、彼女を召喚した主がいるんじゃないのか?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "でも、サイトと同じニホンってところから来たのなら、彼女を召喚した主がいるんじゃないのか?" timeout 60.0
        assert "でも、サイトと同じニホンってところから来たのなら、彼女を召喚した主がいるんじゃないのか?"
    testcase d_1179:
        description "chapters/1/script-ch1_9.rpy:220 へ?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_1180:
        description "chapters/1/script-ch1_9.rpy:223 ルイズと同じ、召喚した主がいるのかもしれないだろってことだよ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "ルイズと同じ、召喚した主がいるのかもしれないだろってことだよ。" timeout 60.0
        assert "ルイズと同じ、召喚した主がいるのかもしれないだろってことだよ。"
    testcase d_1181:
        description "chapters/1/script-ch1_9.rpy:227 あ......そうか、その可能性もあるんだよな。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "あ......そうか、その可能性もあるんだよな。" timeout 60.0
        assert "あ......そうか、その可能性もあるんだよな。"
    testcase d_1182:
        description "chapters/1/script-ch1_9.rpy:231 襲ってきた連中が、実は彼女を召喚した魔法使いかその部下ってこと?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "襲ってきた連中が、実は彼女を召喚した魔法使いかその部下ってこと?" timeout 60.0
        assert "襲ってきた連中が、実は彼女を召喚した魔法使いかその部下ってこと?"
    testcase d_1183:
        description "chapters/1/script-ch1_9.rpy:235 襲ってきた連中?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "襲ってきた連中?" timeout 60.0
        assert "襲ってきた連中?"
    testcase d_1184:
        description "chapters/1/script-ch1_9.rpy:239 まあ、おまえは知らなくていいから。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "まあ、おまえは知らなくていいから。" timeout 60.0
        assert "まあ、おまえは知らなくていいから。"
    testcase d_1185:
        description "chapters/1/script-ch1_9.rpy:243 確かにそれはいえるかも。その場合、ダーリンのような特殊能力を持っている可能性もあるわね。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "確かにそれはいえるかも。その場合、ダーリンのような特殊能力を持っている可能性もあるわね。" timeout 60.0
        assert "確かにそれはいえるかも。その場合、ダーリンのような特殊能力を持っている可能性もあるわね。"
    testcase d_1186:
        description "chapters/1/script-ch1_9.rpy:247 俺みたいな、特殊能力......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "俺みたいな、特殊能力......。" timeout 60.0
        assert "俺みたいな、特殊能力......。"
    testcase d_1187:
        description "chapters/1/script-ch1_9.rpy:249 (俺の使い魔としての特殊能力、あらゆる武器を 使いこなすという能力......そんな能力"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "(俺の使い魔としての特殊能力、あらゆる武器を 使いこなすという能力......そんな能力が、 春奈にもある......?)" timeout 60.0
        assert "(俺の使い魔としての特殊能力、あらゆる武器を 使いこなすという能力......そんな能力が、 春奈にもある......?)"
    testcase d_1188:
        description "chapters/1/script-ch1_9.rpy:253 あ、それについては一応調べたわ。彼女には、使い魔の契約の証である紋章がどこにも現れていな"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "あ、それについては一応調べたわ。彼女には、使い魔の契約の証である紋章がどこにも現れていないの。" timeout 60.0
        assert "あ、それについては一応調べたわ。彼女には、使い魔の契約の証である紋章がどこにも現れていないの。"
    testcase d_1189:
        description "chapters/1/script-ch1_9.rpy:257 あ、そうなの?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "あ、そうなの?" timeout 60.0
        assert "あ、そうなの?"
    testcase d_1190:
        description "chapters/1/script-ch1_9.rpy:261 ええ。それは確かよ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "ええ。それは確かよ。" timeout 60.0
        assert "ええ。それは確かよ。"
    testcase d_1191:
        description "chapters/1/script-ch1_9.rpy:265 それって......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "それって......。" timeout 60.0
        assert "それって......。"
    testcase d_1192:
        description "chapters/1/script-ch1_9.rpy:271 モンモンが見落としたってことはないのか?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "モンモンが見落としたってことはないのか?" timeout 60.0
        assert "モンモンが見落としたってことはないのか?"
    testcase d_1193:
        description "chapters/1/script-ch1_9.rpy:275 失礼ね。ちゃんと見たわよ、体中。でも、紋章はどこにもなかったわ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "失礼ね。ちゃんと見たわよ、体中。でも、紋章はどこにもなかったわ。" timeout 60.0
        assert "失礼ね。ちゃんと見たわよ、体中。でも、紋章はどこにもなかったわ。"
    testcase d_1194:
        description "chapters/1/script-ch1_9.rpy:279 なに、か、体中?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "なに、か、体中?" timeout 60.0
        assert "なに、か、体中?"
    testcase d_1195:
        description "chapters/1/script-ch1_9.rpy:282 じゃ、じゃあ、モンモランシー、きみはこの娘の体の隅から隅までをくまなく見たんだね?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "じゃ、じゃあ、モンモランシー、きみはこの娘の体の隅から隅までをくまなく見たんだね?" timeout 60.0
        assert "じゃ、じゃあ、モンモランシー、きみはこの娘の体の隅から隅までをくまなく見たんだね?"
    testcase d_1196:
        description "chapters/1/script-ch1_9.rpy:285 その目で、余すところなく!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "その目で、余すところなく!" timeout 60.0
        assert "その目で、余すところなく!"
    testcase d_1197:
        description "chapters/1/script-ch1_9.rpy:289 え、ええ......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "え、ええ......。" timeout 60.0
        assert "え、ええ......。"
    testcase d_1198:
        description "chapters/1/script-ch1_9.rpy:293 むふー。なんという素敵なシチュエーションじゃないか!ああ、何故その場にぼくもいなかったの"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "むふー。なんという素敵なシチュエーションじゃないか!ああ、何故その場にぼくもいなかったのか!" timeout 60.0
        assert "むふー。なんという素敵なシチュエーションじゃないか!ああ、何故その場にぼくもいなかったのか!"
    testcase d_1199:
        description "chapters/1/script-ch1_9.rpy:297 あなたがいたら、部屋から叩き出してるわよ!"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "あなたがいたら、部屋から叩き出してるわよ!" timeout 60.0
        assert "あなたがいたら、部屋から叩き出してるわよ!"
    testcase d_1200:
        description "chapters/1/script-ch1_9.rpy:300 (そうか、俺が部屋の外で待ってる間に、 モンモランシーはそんなことを......。 あ、"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "(そうか、俺が部屋の外で待ってる間に、 モンモランシーはそんなことを......。 あ、鼻血が出そう)" timeout 60.0
        assert "(そうか、俺が部屋の外で待ってる間に、 モンモランシーはそんなことを......。 あ、鼻血が出そう)"
    testcase d_1201:
        description "chapters/1/script-ch1_9.rpy:304 サイト?あんた、今エッチなこと考えたでしょ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "サイト?あんた、今エッチなこと考えたでしょ。" timeout 60.0
        assert "サイト?あんた、今エッチなこと考えたでしょ。"
    testcase d_1202:
        description "chapters/1/script-ch1_9.rpy:308 いいえ、滅相もない。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "いいえ、滅相もない。" timeout 60.0
        assert "いいえ、滅相もない。"
    testcase d_1203:
        description "chapters/1/script-ch1_9.rpy:312 でも、ということは、彼女は俺みたいに使い魔として召喚されたわけじゃないってことか。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "でも、ということは、彼女は俺みたいに使い魔として召喚されたわけじゃないってことか。" timeout 60.0
        assert "でも、ということは、彼女は俺みたいに使い魔として召喚されたわけじゃないってことか。"
    testcase d_1204:
        description "chapters/1/script-ch1_9.rpy:316 断言はできないけど、そういうことになるわね。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "断言はできないけど、そういうことになるわね。" timeout 60.0
        assert "断言はできないけど、そういうことになるわね。"
    testcase d_1205:
        description "chapters/1/script-ch1_9.rpy:321 彼女がこの世界に来たのは、偶然ってことか?俺のように召喚されて来たんじゃなくて、たまたま"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "彼女がこの世界に来たのは、偶然ってことか?俺のように召喚されて来たんじゃなくて、たまたま来ちまったと?" timeout 60.0
        assert "彼女がこの世界に来たのは、偶然ってことか?俺のように召喚されて来たんじゃなくて、たまたま来ちまったと?"
    testcase d_1206:
        description "chapters/1/script-ch1_9.rpy:324 その可能性もあるんじゃないかってこと。少なくとも、彼女は契約された使い魔じゃないわ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "その可能性もあるんじゃないかってこと。少なくとも、彼女は契約された使い魔じゃないわ。" timeout 60.0
        assert "その可能性もあるんじゃないかってこと。少なくとも、彼女は契約された使い魔じゃないわ。"
    testcase d_1207:
        description "chapters/1/script-ch1_9.rpy:328 例えば、召喚されたけど契約を交わす前に逃げ出したとか、そういう可能性だってあるわけよ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "例えば、召喚されたけど契約を交わす前に逃げ出したとか、そういう可能性だってあるわけよ。" timeout 60.0
        assert "例えば、召喚されたけど契約を交わす前に逃げ出したとか、そういう可能性だってあるわけよ。"
    testcase d_1208:
        description "chapters/1/script-ch1_9.rpy:331 うーん......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "うーん......。" timeout 60.0
        assert "うーん......。"
    testcase d_1209:
        description "chapters/1/script-ch1_9.rpy:334 ま、でも、詳しい話を聞けば、お互い日本に戻る手がかりになるかもしれないしな。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "ま、でも、詳しい話を聞けば、お互い日本に戻る手がかりになるかもしれないしな。" timeout 60.0
        assert "ま、でも、詳しい話を聞けば、お互い日本に戻る手がかりになるかもしれないしな。"
    testcase d_1210:
        description "chapters/1/script-ch1_9.rpy:338 とりあえず、俺で良かったら力になるからさ。元気だしていこうぜ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "とりあえず、俺で良かったら力になるからさ。元気だしていこうぜ。" timeout 60.0
        assert "とりあえず、俺で良かったら力になるからさ。元気だしていこうぜ。"
    testcase d_1211:
        description "chapters/1/script-ch1_9.rpy:342 うん......、ありがとう、平賀くん。平賀くんがいてくれるだけで、私とっても心強いわ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "うん......、ありがとう、平賀くん。平賀くんがいてくれるだけで、私とっても心強いわ。" timeout 60.0
        assert "うん......、ありがとう、平賀くん。平賀くんがいてくれるだけで、私とっても心強いわ。"
    testcase d_1212:
        description "chapters/1/script-ch1_9.rpy:346 そ、そうか?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "そ、そうか?" timeout 60.0
        assert "そ、そうか?"
    testcase d_1213:
        description "chapters/1/script-ch1_9.rpy:350 ......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1214:
        description "chapters/1/script-ch1_9.rpy:354 ......。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1215:
        description "chapters/1/script-ch1_9.rpy:358 へええ。これから面白いことになりそうじゃない。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "へええ。これから面白いことになりそうじゃない。" timeout 60.0
        assert "へええ。これから面白いことになりそうじゃない。"
    testcase d_1216:
        description "chapters/1/script-ch1_9.rpy:362 え?なにがだい?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "え?なにがだい?" timeout 60.0
        assert "え?なにがだい?"
    testcase d_1217:
        description "chapters/1/script-ch1_9.rpy:366 いいえ、こっちの話。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "いいえ、こっちの話。" timeout 60.0
        assert "いいえ、こっちの話。"
    testcase d_1218:
        description "chapters/1/script-ch1_9.rpy:370 例の娘はどうなった?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "例の娘はどうなった?" timeout 60.0
        assert "例の娘はどうなった?"
    testcase d_1219:
        description "chapters/1/script-ch1_9.rpy:373 道に倒れていたのを発見しましたが、我々が接触する前に2人連れが先に接触。戦闘になり、敗退"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "道に倒れていたのを発見しましたが、我々が接触する前に2人連れが先に接触。戦闘になり、敗退しました。" timeout 60.0
        assert "道に倒れていたのを発見しましたが、我々が接触する前に2人連れが先に接触。戦闘になり、敗退しました。"
    testcase d_1220:
        description "chapters/1/script-ch1_9.rpy:376 2人連れ?"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "2人連れ?" timeout 60.0
        assert "2人連れ?"
    testcase d_1221:
        description "chapters/1/script-ch1_9.rpy:379 はい、若い貴族の娘とインテリジェンスソードを持った平民の2人連れです。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "はい、若い貴族の娘とインテリジェンスソードを持った平民の2人連れです。" timeout 60.0
        assert "はい、若い貴族の娘とインテリジェンスソードを持った平民の2人連れです。"
    testcase d_1222:
        description "chapters/1/script-ch1_9.rpy:382 例の娘はその2人連れに連れられて、トリステインの魔法学院に行ったようです。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "例の娘はその2人連れに連れられて、トリステインの魔法学院に行ったようです。" timeout 60.0
        assert "例の娘はその2人連れに連れられて、トリステインの魔法学院に行ったようです。"
    testcase d_1223:
        description "chapters/1/script-ch1_9.rpy:385 分かった。そのまま監視を続けろ。時を見て、次の行動に移る。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "分かった。そのまま監視を続けろ。時を見て、次の行動に移る。" timeout 60.0
        assert "分かった。そのまま監視を続けろ。時を見て、次の行動に移る。"
    testcase d_1224:
        description "chapters/1/script-ch1_9.rpy:388 ははっ。"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until "ははっ。" timeout 60.0
        assert "ははっ。"
