# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 6.
testsuite qa_i18n_dialog_japanese_ch6:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/6/script-ch6_1.rpy:73 はい。"
        $ qa_reset_state()
        run Jump("ch6")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0001:
        description "chapters/6/script-ch6_1.rpy:88 うーん……。"
        $ qa_reset_state()
        run Jump("ch6")
        advance until "うーん……。" timeout 60.0
        assert "うーん……。"
    testcase d_0002:
        description "chapters/6/script-ch6_1.rpy:91 うん？"
        $ qa_reset_state()
        run Jump("ch6")
        advance until "うん？" timeout 60.0
        assert "うん？"
    testcase d_0003:
        description "chapters/6/script-ch6_1.rpy:100 いいっ！？"
        $ qa_reset_state()
        run Jump("ch6")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0004:
        description "chapters/6/script-ch6_1.rpy:116 お姫さま！？"
        $ qa_reset_state()
        run Jump("ch6_s345")
        advance until "お姫さま！？" timeout 60.0
        assert "お姫さま！？"
    testcase d_0005:
        description "chapters/6/script-ch6_1.rpy:119 いいっ！？"
        $ qa_reset_state()
        run Jump("ch6_s345")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0006:
        description "chapters/6/script-ch6_1.rpy:187 いいっ！？"
        $ qa_reset_state()
        run Jump("ch6_s348")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0007:
        description "chapters/6/script-ch6_1.rpy:233 そうか。"
        $ qa_reset_state()
        run Jump("ch6_s349")
        advance until "そうか。" timeout 60.0
        assert "そうか。"
    testcase d_0008:
        description "chapters/6/script-ch6_1.rpy:292 はい。"
        $ qa_reset_state()
        run Jump("ch6_s351")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0009:
        description "chapters/6/script-ch6_1.rpy:516 はい?"
        $ qa_reset_state()
        run Jump("ch6_s1429")
        advance until "はい?" timeout 60.0
        assert "はい?"
    testcase d_0010:
        description "chapters/6/script-ch6_1.rpy:538 俺のいとこがどうかしましたか"
        $ qa_reset_state()
        run Jump("ch6_s1430")
        advance until "俺のいとこがどうかしましたか" timeout 60.0
        assert "俺のいとこがどうかしましたか"
    testcase d_0011:
        description "chapters/6/script-ch6_1.rpy:563 俺の義姉がどうかしましたか"
        $ qa_reset_state()
        run Jump("ch6_s1431")
        advance until "俺の義姉がどうかしましたか" timeout 60.0
        assert "俺の義姉がどうかしましたか"
    testcase d_0012:
        description "chapters/6/script-ch6_1.rpy:582 俺の許嫁がどうかしましたか"
        $ qa_reset_state()
        run Jump("ch6_s1432")
        advance until "俺の許嫁がどうかしましたか" timeout 60.0
        assert "俺の許嫁がどうかしましたか"
    testcase d_0013:
        description "chapters/6/script-ch6_1.rpy:589 そうよ。"
        $ qa_reset_state()
        run Jump("ch6_s1432")
        advance until "そうよ。" timeout 60.0
        assert "そうよ。"
    testcase d_0014:
        description "chapters/6/script-ch6_1.rpy:724 はい。"
        $ qa_reset_state()
        run Jump("ch6_s1439")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0015:
        description "chapters/6/script-ch6_1.rpy:778 すみません。"
        $ qa_reset_state()
        run Jump("ch6_s1441")
        advance until "すみません。" timeout 60.0
        assert "すみません。"
    testcase d_0016:
        description "chapters/6/script-ch6_1.rpy:856 偶然だって結果が良ければＯＫ"
        $ qa_reset_state()
        run Jump("ch6_s1445")
        advance until "偶然だって結果が良ければＯＫ" timeout 60.0
        assert "偶然だって結果が良ければＯＫ"
    testcase d_0017:
        description "chapters/6/script-ch6_2.rpy:9 あら、ここは今までのところにも増して 賑やかですのね。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "あら、ここは今までのところにも増して 賑やかですのね。" timeout 60.0
        assert "あら、ここは今までのところにも増して 賑やかですのね。"
    testcase d_0018:
        description "chapters/6/script-ch6_2.rpy:11 ここは市場の中心みたいですからね。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "ここは市場の中心みたいですからね。" timeout 60.0
        assert "ここは市場の中心みたいですからね。"
    testcase d_0019:
        description "chapters/6/script-ch6_2.rpy:13 良かった。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "良かった。" timeout 60.0
        assert "良かった。"
    testcase d_0020:
        description "chapters/6/script-ch6_2.rpy:15 うん？"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "うん？" timeout 60.0
        assert "うん？"
    testcase d_0021:
        description "chapters/6/script-ch6_2.rpy:17 市場が活気に溢れているということは、 民の暮らしがそこまでひどいことには なっていないと"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "市場が活気に溢れているということは、 民の暮らしがそこまでひどいことには なっていないということでしょう。" timeout 60.0
        assert "市場が活気に溢れているということは、 民の暮らしがそこまでひどいことには なっていないということでしょう。"
    testcase d_0022:
        description "chapters/6/script-ch6_2.rpy:18 さすがは一国の女王陛下だな。 市場を見て、そういうことまで考えるんだ"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "さすがは一国の女王陛下だな。 市場を見て、そういうことまで考えるんだ" timeout 60.0
        assert "さすがは一国の女王陛下だな。 市場を見て、そういうことまで考えるんだ"
    testcase d_0023:
        description "chapters/6/script-ch6_2.rpy:20 俺は、そういう見方はしてなかったな。 さすがお姫さま、 ちゃんと政治家してるんですね。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "俺は、そういう見方はしてなかったな。 さすがお姫さま、 ちゃんと政治家してるんですね。" timeout 60.0
        assert "俺は、そういう見方はしてなかったな。 さすがお姫さま、 ちゃんと政治家してるんですね。"
    testcase d_0024:
        description "chapters/6/script-ch6_2.rpy:22 それほど褒められたものではありませんわ。 わたくし、こうして実際に市場を見ることは まず"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "それほど褒められたものではありませんわ。 わたくし、こうして実際に市場を見ることは まずありませんもの。" timeout 60.0
        assert "それほど褒められたものではありませんわ。 わたくし、こうして実際に市場を見ることは まずありませんもの。"
    testcase d_0025:
        description "chapters/6/script-ch6_2.rpy:24 ああ、でも、それだから嬉しいのかも 知れませんね。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "ああ、でも、それだから嬉しいのかも 知れませんね。" timeout 60.0
        assert "ああ、でも、それだから嬉しいのかも 知れませんね。"
    testcase d_0026:
        description "chapters/6/script-ch6_2.rpy:26 な……！"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0027:
        description "chapters/6/script-ch6_2.rpy:28 だって、いつもなら窓枠の外の世界だった この光景が、今はこうして手に触れられる ところに"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "だって、いつもなら窓枠の外の世界だった この光景が、今はこうして手に触れられる ところにあるんですもの。" timeout 60.0
        assert "だって、いつもなら窓枠の外の世界だった この光景が、今はこうして手に触れられる ところにあるんですもの。"
    testcase d_0028:
        description "chapters/6/script-ch6_2.rpy:30 俺なんかには、ごく普通の光景ですけどね。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "俺なんかには、ごく普通の光景ですけどね。" timeout 60.0
        assert "俺なんかには、ごく普通の光景ですけどね。"
    testcase d_0029:
        description "chapters/6/script-ch6_2.rpy:32 そんなごく普通の光景が、 わたくしには特別なのですよ。 こんなに楽しいことは、最近ありま"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "そんなごく普通の光景が、 わたくしには特別なのですよ。 こんなに楽しいことは、最近ありませんでした。" timeout 60.0
        assert "そんなごく普通の光景が、 わたくしには特別なのですよ。 こんなに楽しいことは、最近ありませんでした。"
    testcase d_0030:
        description "chapters/6/script-ch6_2.rpy:34 なら、良かったです。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "なら、良かったです。" timeout 60.0
        assert "なら、良かったです。"
    testcase d_0031:
        description "chapters/6/script-ch6_2.rpy:36 あら？ もめているみたいですね……。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "あら？ もめているみたいですね……。" timeout 60.0
        assert "あら？ もめているみたいですね……。"
    testcase d_0032:
        description "chapters/6/script-ch6_2.rpy:38 おい、この乾物、この間よりもまた 高くなってんじゃねえか？"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "おい、この乾物、この間よりもまた 高くなってんじゃねえか？" timeout 60.0
        assert "おい、この乾物、この間よりもまた 高くなってんじゃねえか？"
    testcase d_0033:
        description "chapters/6/script-ch6_2.rpy:40 仕方ないだろう。 また船が軍にとられてよ、 取れ高が減る一方なんだからよ。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "仕方ないだろう。 また船が軍にとられてよ、 取れ高が減る一方なんだからよ。" timeout 60.0
        assert "仕方ないだろう。 また船が軍にとられてよ、 取れ高が減る一方なんだからよ。"
    testcase d_0034:
        description "chapters/6/script-ch6_2.rpy:42 やれやれ。 どこもかしこも、しけた話ばっかりだな。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "やれやれ。 どこもかしこも、しけた話ばっかりだな。" timeout 60.0
        assert "やれやれ。 どこもかしこも、しけた話ばっかりだな。"
    testcase d_0035:
        description "chapters/6/script-ch6_2.rpy:44 仕方ねえよ。 あの女王陛下が戦争おっ始めてからこっち、 景気は落ち込む、軍はのさばる。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "仕方ねえよ。 あの女王陛下が戦争おっ始めてからこっち、 景気は落ち込む、軍はのさばる。" timeout 60.0
        assert "仕方ねえよ。 あの女王陛下が戦争おっ始めてからこっち、 景気は落ち込む、軍はのさばる。"
    testcase d_0036:
        description "chapters/6/script-ch6_2.rpy:46 ろくなことがありゃしねえ。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "ろくなことがありゃしねえ。" timeout 60.0
        assert "ろくなことがありゃしねえ。"
    testcase d_0037:
        description "chapters/6/script-ch6_2.rpy:48 まあ無理もないか。 あんな若い、物知らずな女王様じゃねえ。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "まあ無理もないか。 あんな若い、物知らずな女王様じゃねえ。" timeout 60.0
        assert "まあ無理もないか。 あんな若い、物知らずな女王様じゃねえ。"
    testcase d_0038:
        description "chapters/6/script-ch6_2.rpy:50 ......。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0039:
        description "chapters/6/script-ch6_2.rpy:52 ええと、あのっ！ お姫さま、あっちの方を見に行きましょう！"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "ええと、あのっ！ お姫さま、あっちの方を見に行きましょう！" timeout 60.0
        assert "ええと、あのっ！ お姫さま、あっちの方を見に行きましょう！"
    testcase d_0040:
        description "chapters/6/script-ch6_2.rpy:54 はああ……。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "はああ……。" timeout 60.0
        assert "はああ……。"
    testcase d_0041:
        description "chapters/6/script-ch6_2.rpy:56 民は正直なものですね。 生活を困窮させているのがなんなのか、 誰のせいなのかを素直に告げ"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "民は正直なものですね。 生活を困窮させているのがなんなのか、 誰のせいなのかを素直に告げるのですから。" timeout 60.0
        assert "民は正直なものですね。 生活を困窮させているのがなんなのか、 誰のせいなのかを素直に告げるのですから。"
    testcase d_0042:
        description "chapters/6/script-ch6_2.rpy:58 あの、お姫さま。"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until "あの、お姫さま。" timeout 60.0
        assert "あの、お姫さま。"
    testcase d_0043:
        description "chapters/6/script-ch6_2.rpy:71 気にしちゃだめですよ。"
        $ qa_reset_state()
        run Jump("ch6_2_s361")
        advance until "気にしちゃだめですよ。" timeout 60.0
        assert "気にしちゃだめですよ。"
    testcase d_0044:
        description "chapters/6/script-ch6_2.rpy:73 うん？"
        $ qa_reset_state()
        run Jump("ch6_2_s361")
        advance until "うん？" timeout 60.0
        assert "うん？"
    testcase d_0045:
        description "chapters/6/script-ch6_2.rpy:75 あ、いや、声を聞くことは大切ですけど、 一部の声がそのままみんなの意見だとは、 限らない"
        $ qa_reset_state()
        run Jump("ch6_2_s361")
        advance until "あ、いや、声を聞くことは大切ですけど、 一部の声がそのままみんなの意見だとは、 限らないでしょ？" timeout 60.0
        assert "あ、いや、声を聞くことは大切ですけど、 一部の声がそのままみんなの意見だとは、 限らないでしょ？"
    testcase d_0046:
        description "chapters/6/script-ch6_2.rpy:77 さっきの商人だって、値段をつりあげる理由に、 戦争を持ち出してるだけかもしれないし……。"
        $ qa_reset_state()
        run Jump("ch6_2_s361")
        advance until "さっきの商人だって、値段をつりあげる理由に、 戦争を持ち出してるだけかもしれないし……。" timeout 60.0
        assert "さっきの商人だって、値段をつりあげる理由に、 戦争を持ち出してるだけかもしれないし……。"
    testcase d_0047:
        description "chapters/6/script-ch6_2.rpy:79 お姫さまは、思ったとおりにやればいいん じゃないかな。 きっと。"
        $ qa_reset_state()
        run Jump("ch6_2_s361")
        advance until "お姫さまは、思ったとおりにやればいいん じゃないかな。 きっと。" timeout 60.0
        assert "お姫さまは、思ったとおりにやればいいん じゃないかな。 きっと。"
    testcase d_0048:
        description "chapters/6/script-ch6_2.rpy:81 ありがとう、使い魔さん。"
        $ qa_reset_state()
        run Jump("ch6_2_s361")
        advance until "ありがとう、使い魔さん。" timeout 60.0
        assert "ありがとう、使い魔さん。"
    testcase d_0049:
        description "chapters/6/script-ch6_2.rpy:88 これからどうするかですよ。"
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "これからどうするかですよ。" timeout 60.0
        assert "これからどうするかですよ。"
    testcase d_0050:
        description "chapters/6/script-ch6_2.rpy:90 これから……ですか？"
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "これから……ですか？" timeout 60.0
        assert "これから……ですか？"
    testcase d_0051:
        description "chapters/6/script-ch6_2.rpy:92 今の評判は分かったわけだし、 それを元に、これからどうしていくか、 考えるヒントをもらっ"
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "今の評判は分かったわけだし、 それを元に、これからどうしていくか、 考えるヒントをもらったってことで。" timeout 60.0
        assert "今の評判は分かったわけだし、 それを元に、これからどうしていくか、 考えるヒントをもらったってことで。"
    testcase d_0052:
        description "chapters/6/script-ch6_2.rpy:94 ああ……。 そういう考え方でいいんですね。"
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "ああ……。 そういう考え方でいいんですね。" timeout 60.0
        assert "ああ……。 そういう考え方でいいんですね。"
    testcase d_0053:
        description "chapters/6/script-ch6_2.rpy:96 ですよ。 皆、結構、無責任なこと言うもんだから。 ネットとかもそうだし。"
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "ですよ。 皆、結構、無責任なこと言うもんだから。 ネットとかもそうだし。" timeout 60.0
        assert "ですよ。 皆、結構、無責任なこと言うもんだから。 ネットとかもそうだし。"
    testcase d_0054:
        description "chapters/6/script-ch6_2.rpy:98 ねっと？"
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "ねっと？" timeout 60.0
        assert "ねっと？"
    testcase d_0055:
        description "chapters/6/script-ch6_2.rpy:100 あ、ひとりごとです、ひとりごと。"
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "あ、ひとりごとです、ひとりごと。" timeout 60.0
        assert "あ、ひとりごとです、ひとりごと。"
    testcase d_0056:
        description "chapters/6/script-ch6_2.rpy:102 そう、そうですか。 でも、ありがとう。 少し、気が楽になりました。"
        $ qa_reset_state()
        run Jump("ch6_2_s362")
        advance until "そう、そうですか。 でも、ありがとう。 少し、気が楽になりました。" timeout 60.0
        assert "そう、そうですか。 でも、ありがとう。 少し、気が楽になりました。"
    testcase d_0057:
        description "chapters/6/script-ch6_2.rpy:110 いろんな人がいるんですよ。"
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "いろんな人がいるんですよ。" timeout 60.0
        assert "いろんな人がいるんですよ。"
    testcase d_0058:
        description "chapters/6/script-ch6_2.rpy:112 いろんな……ですか。"
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "いろんな……ですか。" timeout 60.0
        assert "いろんな……ですか。"
    testcase d_0059:
        description "chapters/6/script-ch6_2.rpy:114 なにか起きれば、それをいいって 思う人もいるだろうし。 悪いって思う人もいるだろうし。"
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "なにか起きれば、それをいいって 思う人もいるだろうし。 悪いって思う人もいるだろうし。" timeout 60.0
        assert "なにか起きれば、それをいいって 思う人もいるだろうし。 悪いって思う人もいるだろうし。"
    testcase d_0060:
        description "chapters/6/script-ch6_2.rpy:116 だから、なるべくいいと思う人が増えるよう、 頑張ればいいんじゃないですかね。"
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "だから、なるべくいいと思う人が増えるよう、 頑張ればいいんじゃないですかね。" timeout 60.0
        assert "だから、なるべくいいと思う人が増えるよう、 頑張ればいいんじゃないですかね。"
    testcase d_0061:
        description "chapters/6/script-ch6_2.rpy:118 そんなに簡単なものでしょうか。"
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "そんなに簡単なものでしょうか。" timeout 60.0
        assert "そんなに簡単なものでしょうか。"
    testcase d_0062:
        description "chapters/6/script-ch6_2.rpy:120 んー、まあ言うだけなら簡単なことですけどね。 でも、これからでしょ、これから。"
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "んー、まあ言うだけなら簡単なことですけどね。 でも、これからでしょ、これから。" timeout 60.0
        assert "んー、まあ言うだけなら簡単なことですけどね。 でも、これからでしょ、これから。"
    testcase d_0063:
        description "chapters/6/script-ch6_2.rpy:122 そうですね。 まだ女王になって間もないというのに、 皆から認められようというのはぜいたく"
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "そうですね。 まだ女王になって間もないというのに、 皆から認められようというのはぜいたくですわ。" timeout 60.0
        assert "そうですね。 まだ女王になって間もないというのに、 皆から認められようというのはぜいたくですわ。"
    testcase d_0064:
        description "chapters/6/script-ch6_2.rpy:124 あ、いや、そこまでは言いませんけど。"
        $ qa_reset_state()
        run Jump("ch6_2_s363")
        advance until "あ、いや、そこまでは言いませんけど。" timeout 60.0
        assert "あ、いや、そこまでは言いませんけど。"
    testcase d_0065:
        description "chapters/6/script-ch6_2.rpy:131 何にしても、わたくしは女王としてまだまだ、 ということですね……。"
        $ qa_reset_state()
        run Jump("ch6_2_s364")
        advance until "何にしても、わたくしは女王としてまだまだ、 ということですね……。" timeout 60.0
        assert "何にしても、わたくしは女王としてまだまだ、 ということですね……。"
    testcase d_0066:
        description "chapters/6/script-ch6_2.rpy:133 そんなに落ち込まれてもなぁ……。 そうだ！ いいとこ連れてってあげますよ！"
        $ qa_reset_state()
        run Jump("ch6_2_s364")
        advance until "そんなに落ち込まれてもなぁ……。 そうだ！ いいとこ連れてってあげますよ！" timeout 60.0
        assert "そんなに落ち込まれてもなぁ……。 そうだ！ いいとこ連れてってあげますよ！"
    testcase d_0067:
        description "chapters/6/script-ch6_2.rpy:135 え？ あ、使い魔さん、待ってください！"
        $ qa_reset_state()
        run Jump("ch6_2_s364")
        advance until "え？ あ、使い魔さん、待ってください！" timeout 60.0
        assert "え？ あ、使い魔さん、待ってください！"
    testcase d_0068:
        description "chapters/6/script-ch6_2.rpy:142 元気が出るところって……ここですか？ 食堂……ですよね、ここ。"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "元気が出るところって……ここですか？ 食堂……ですよね、ここ。" timeout 60.0
        assert "元気が出るところって……ここですか？ 食堂……ですよね、ここ。"
    testcase d_0069:
        description "chapters/6/script-ch6_2.rpy:144 ですよ。 落ち込んだ時は食べるのが一番！"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "ですよ。 落ち込んだ時は食べるのが一番！" timeout 60.0
        assert "ですよ。 落ち込んだ時は食べるのが一番！"
    testcase d_0070:
        description "chapters/6/script-ch6_2.rpy:146 はいよ、おまたせ！"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "はいよ、おまたせ！" timeout 60.0
        assert "はいよ、おまたせ！"
    testcase d_0071:
        description "chapters/6/script-ch6_2.rpy:148 お、きたきた！ さあ、食べてみてくださいよ。 ここの食堂の肉料理がうまいんですよ！"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "お、きたきた！ さあ、食べてみてくださいよ。 ここの食堂の肉料理がうまいんですよ！" timeout 60.0
        assert "お、きたきた！ さあ、食べてみてくださいよ。 ここの食堂の肉料理がうまいんですよ！"
    testcase d_0072:
        description "chapters/6/script-ch6_2.rpy:150 あ、はい。 これは……焼き魚ですね。 こちらは、野菜のスープ。"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "あ、はい。 これは……焼き魚ですね。 こちらは、野菜のスープ。" timeout 60.0
        assert "あ、はい。 これは……焼き魚ですね。 こちらは、野菜のスープ。"
    testcase d_0073:
        description "chapters/6/script-ch6_2.rpy:152 美味そうでしょ？ さあ、食べて食べて！"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "美味そうでしょ？ さあ、食べて食べて！" timeout 60.0
        assert "美味そうでしょ？ さあ、食べて食べて！"
    testcase d_0074:
        description "chapters/6/script-ch6_2.rpy:154 あ、はい。 偉大なる始祖ブリミルよ、 今朝もささやかなる糧を……。"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "あ、はい。 偉大なる始祖ブリミルよ、 今朝もささやかなる糧を……。" timeout 60.0
        assert "あ、はい。 偉大なる始祖ブリミルよ、 今朝もささやかなる糧を……。"
    testcase d_0075:
        description "chapters/6/script-ch6_2.rpy:156 こ、ここでもやりますか。"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "こ、ここでもやりますか。" timeout 60.0
        assert "こ、ここでもやりますか。"
    testcase d_0076:
        description "chapters/6/script-ch6_2.rpy:158 では、いただきます……。 あむ。"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "では、いただきます……。 あむ。" timeout 60.0
        assert "では、いただきます……。 あむ。"
    testcase d_0077:
        description "chapters/6/script-ch6_2.rpy:160 どう？ どう？"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "どう？ どう？" timeout 60.0
        assert "どう？ どう？"
    testcase d_0078:
        description "chapters/6/script-ch6_2.rpy:162 美味しいですっ。"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "美味しいですっ。" timeout 60.0
        assert "美味しいですっ。"
    testcase d_0079:
        description "chapters/6/script-ch6_2.rpy:164 でっしょー！"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "でっしょー！" timeout 60.0
        assert "でっしょー！"
    testcase d_0080:
        description "chapters/6/script-ch6_2.rpy:166 みなさんは、いつもこんな美味しいものを 食べてるんですか？"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "みなさんは、いつもこんな美味しいものを 食べてるんですか？" timeout 60.0
        assert "みなさんは、いつもこんな美味しいものを 食べてるんですか？"
    testcase d_0081:
        description "chapters/6/script-ch6_2.rpy:168 城の料理の方が豪華だろうけどね。 ここのもなかなかでしょ？"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "城の料理の方が豪華だろうけどね。 ここのもなかなかでしょ？" timeout 60.0
        assert "城の料理の方が豪華だろうけどね。 ここのもなかなかでしょ？"
    testcase d_0082:
        description "chapters/6/script-ch6_2.rpy:169 元気にはなってくれたみたいだ。 食事のせいかどうかは分かんないけどさ"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "元気にはなってくれたみたいだ。 食事のせいかどうかは分かんないけどさ" timeout 60.0
        assert "元気にはなってくれたみたいだ。 食事のせいかどうかは分かんないけどさ"
    testcase d_0083:
        description "chapters/6/script-ch6_2.rpy:171 使い魔さんは、いろいろご存じなのですね。"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "使い魔さんは、いろいろご存じなのですね。" timeout 60.0
        assert "使い魔さんは、いろいろご存じなのですね。"
    testcase d_0084:
        description "chapters/6/script-ch6_2.rpy:173 そんなことないですよ。 俺、この世界……じゃなくて、 この国のことは、もーさっぱりですし"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "そんなことないですよ。 俺、この世界……じゃなくて、 この国のことは、もーさっぱりですし。" timeout 60.0
        assert "そんなことないですよ。 俺、この世界……じゃなくて、 この国のことは、もーさっぱりですし。"
    testcase d_0085:
        description "chapters/6/script-ch6_2.rpy:175 ああ、そう言えばそうでしたね。"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "ああ、そう言えばそうでしたね。" timeout 60.0
        assert "ああ、そう言えばそうでしたね。"
    testcase d_0086:
        description "chapters/6/script-ch6_2.rpy:177 はい?"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "はい?" timeout 60.0
        assert "はい?"
    testcase d_0087:
        description "chapters/6/script-ch6_2.rpy:179 ルイズに聞いたのですが、 使い魔さんは異世界の住人だとか。"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "ルイズに聞いたのですが、 使い魔さんは異世界の住人だとか。" timeout 60.0
        assert "ルイズに聞いたのですが、 使い魔さんは異世界の住人だとか。"
    testcase d_0088:
        description "chapters/6/script-ch6_2.rpy:181 まあそうですけど。"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "まあそうですけど。" timeout 60.0
        assert "まあそうですけど。"
    testcase d_0089:
        description "chapters/6/script-ch6_2.rpy:183 一度お聞きしたかったのです。 使い魔さんの世界は、いったいどのような ところなのでしょう"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "一度お聞きしたかったのです。 使い魔さんの世界は、いったいどのような ところなのでしょう？" timeout 60.0
        assert "一度お聞きしたかったのです。 使い魔さんの世界は、いったいどのような ところなのでしょう？"
    testcase d_0090:
        description "chapters/6/script-ch6_2.rpy:185 どのようなと言われても……そうですねえ……。"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until "どのようなと言われても……そうですねえ……。" timeout 60.0
        assert "どのようなと言われても……そうですねえ……。"
    testcase d_0091:
        description "chapters/6/script-ch6_2.rpy:198 王様のいない世界です。"
        $ qa_reset_state()
        run Jump("ch6_2_s366")
        advance until "王様のいない世界です。" timeout 60.0
        assert "王様のいない世界です。"
    testcase d_0092:
        description "chapters/6/script-ch6_2.rpy:200 王がいない！？ それでは、いったい誰がどのように 国を治めているのですか？"
        $ qa_reset_state()
        run Jump("ch6_2_s366")
        advance until "王がいない！？ それでは、いったい誰がどのように 国を治めているのですか？" timeout 60.0
        assert "王がいない！？ それでは、いったい誰がどのように 国を治めているのですか？"
    testcase d_0093:
        description "chapters/6/script-ch6_2.rpy:202 いや、一応、王が存在してる国も あるんですけど、権力を持っていないって ことです。"
        $ qa_reset_state()
        run Jump("ch6_2_s366")
        advance until "いや、一応、王が存在してる国も あるんですけど、権力を持っていないって ことです。" timeout 60.0
        assert "いや、一応、王が存在してる国も あるんですけど、権力を持っていないって ことです。"
    testcase d_0094:
        description "chapters/6/script-ch6_2.rpy:204 へえ......。"
        $ qa_reset_state()
        run Jump("ch6_2_s366")
        advance until "へえ......。" timeout 60.0
        assert "へえ......。"
    testcase d_0095:
        description "chapters/6/script-ch6_2.rpy:211 魔法のない世界です。"
        $ qa_reset_state()
        run Jump("ch6_2_s367")
        advance until "魔法のない世界です。" timeout 60.0
        assert "魔法のない世界です。"
    testcase d_0096:
        description "chapters/6/script-ch6_2.rpy:213 魔法がない……ですか。 それはまた不便な世界ですね。"
        $ qa_reset_state()
        run Jump("ch6_2_s367")
        advance until "魔法がない……ですか。 それはまた不便な世界ですね。" timeout 60.0
        assert "魔法がない……ですか。 それはまた不便な世界ですね。"
    testcase d_0097:
        description "chapters/6/script-ch6_2.rpy:215 えーと、そうでもないですよ。 魔法の代わりに、科学がありますから。"
        $ qa_reset_state()
        run Jump("ch6_2_s367")
        advance until "えーと、そうでもないですよ。 魔法の代わりに、科学がありますから。" timeout 60.0
        assert "えーと、そうでもないですよ。 魔法の代わりに、科学がありますから。"
    testcase d_0098:
        description "chapters/6/script-ch6_2.rpy:217 カガク……ですか。"
        $ qa_reset_state()
        run Jump("ch6_2_s367")
        advance until "カガク……ですか。" timeout 60.0
        assert "カガク……ですか。"
    testcase d_0099:
        description "chapters/6/script-ch6_2.rpy:224 夜のない世界というか。"
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "夜のない世界というか。" timeout 60.0
        assert "夜のない世界というか。"
    testcase d_0100:
        description "chapters/6/script-ch6_2.rpy:226 夜がないのですか！？ 太陽が出たまま、昼だけの世界と いうことなのでしょうか？"
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "夜がないのですか！？ 太陽が出たまま、昼だけの世界と いうことなのでしょうか？" timeout 60.0
        assert "夜がないのですか！？ 太陽が出たまま、昼だけの世界と いうことなのでしょうか？"
    testcase d_0101:
        description "chapters/6/script-ch6_2.rpy:228 あ、えーとですね。 正確に言うと、夜でも灯りがともっていて、 夜の暗闇がなくなりつつある"
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "あ、えーとですね。 正確に言うと、夜でも灯りがともっていて、 夜の暗闇がなくなりつつあるんです。" timeout 60.0
        assert "あ、えーとですね。 正確に言うと、夜でも灯りがともっていて、 夜の暗闇がなくなりつつあるんです。"
    testcase d_0102:
        description "chapters/6/script-ch6_2.rpy:230 ああ、なるほど。 でも、それではずいぶんと 薪代がかかるのでは？"
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "ああ、なるほど。 でも、それではずいぶんと 薪代がかかるのでは？" timeout 60.0
        assert "ああ、なるほど。 でも、それではずいぶんと 薪代がかかるのでは？"
    testcase d_0103:
        description "chapters/6/script-ch6_2.rpy:232 へ？ ああ、薪は使わないんです。 電気で明るくしてるんですよ。"
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "へ？ ああ、薪は使わないんです。 電気で明るくしてるんですよ。" timeout 60.0
        assert "へ？ ああ、薪は使わないんです。 電気で明るくしてるんですよ。"
    testcase d_0104:
        description "chapters/6/script-ch6_2.rpy:234 デンキ？"
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "デンキ？" timeout 60.0
        assert "デンキ？"
    testcase d_0105:
        description "chapters/6/script-ch6_2.rpy:236 雷……。 みたいなものかな。"
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "雷……。 みたいなものかな。" timeout 60.0
        assert "雷……。 みたいなものかな。"
    testcase d_0106:
        description "chapters/6/script-ch6_2.rpy:238 雷の……。 なるほど。"
        $ qa_reset_state()
        run Jump("ch6_2_s368")
        advance until "雷の……。 なるほど。" timeout 60.0
        assert "雷の……。 なるほど。"
    testcase d_0107:
        description "chapters/6/script-ch6_2.rpy:245 使い魔さんの世界は一体誰が 治めているのですか？"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "使い魔さんの世界は一体誰が 治めているのですか？" timeout 60.0
        assert "使い魔さんの世界は一体誰が 治めているのですか？"
    testcase d_0108:
        description "chapters/6/script-ch6_2.rpy:247 えーと、俺がいた国は、 みんなで選挙して国会議員を決めて……。"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "えーと、俺がいた国は、 みんなで選挙して国会議員を決めて……。" timeout 60.0
        assert "えーと、俺がいた国は、 みんなで選挙して国会議員を決めて……。"
    testcase d_0109:
        description "chapters/6/script-ch6_2.rpy:249 コッカイ？ ギイン？"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "コッカイ？ ギイン？" timeout 60.0
        assert "コッカイ？ ギイン？"
    testcase d_0110:
        description "chapters/6/script-ch6_2.rpy:251 あ、国会っていうのは、 衆議院と参議院に分かれてて、えーと……。 あー、もうちょっと勉強"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "あ、国会っていうのは、 衆議院と参議院に分かれてて、えーと……。 あー、もうちょっと勉強しとくんだった……。" timeout 60.0
        assert "あ、国会っていうのは、 衆議院と参議院に分かれてて、えーと……。 あー、もうちょっと勉強しとくんだった……。"
    testcase d_0111:
        description "chapters/6/script-ch6_2.rpy:253 とにかく、王様がいなくて、 国民みんなで政治する人を決めるんです。"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "とにかく、王様がいなくて、 国民みんなで政治する人を決めるんです。" timeout 60.0
        assert "とにかく、王様がいなくて、 国民みんなで政治する人を決めるんです。"
    testcase d_0112:
        description "chapters/6/script-ch6_2.rpy:255 民が自らの長を選ぶ……。 そんなこと、可能なのでしょうか。"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "民が自らの長を選ぶ……。 そんなこと、可能なのでしょうか。" timeout 60.0
        assert "民が自らの長を選ぶ……。 そんなこと、可能なのでしょうか。"
    testcase d_0113:
        description "chapters/6/script-ch6_2.rpy:257 うーん、俺の国はそうでしたよ？"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "うーん、俺の国はそうでしたよ？" timeout 60.0
        assert "うーん、俺の国はそうでしたよ？"
    testcase d_0114:
        description "chapters/6/script-ch6_2.rpy:259 王のいない世界なんて想像もできません。 ほかの世界にはそのような国もあるのですね。"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "王のいない世界なんて想像もできません。 ほかの世界にはそのような国もあるのですね。" timeout 60.0
        assert "王のいない世界なんて想像もできません。 ほかの世界にはそのような国もあるのですね。"
    testcase d_0115:
        description "chapters/6/script-ch6_2.rpy:261 そ、そんなにすごいことなのかな。 よく分からないけど。"
        $ qa_reset_state()
        run Jump("ch6_2_s369")
        advance until "そ、そんなにすごいことなのかな。 よく分からないけど。" timeout 60.0
        assert "そ、そんなにすごいことなのかな。 よく分からないけど。"
    testcase d_0116:
        description "chapters/6/script-ch6_2.rpy:268 朝の散歩のはずが、 すっかり暗くなってしまいましたね。"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "朝の散歩のはずが、 すっかり暗くなってしまいましたね。" timeout 60.0
        assert "朝の散歩のはずが、 すっかり暗くなってしまいましたね。"
    testcase d_0117:
        description "chapters/6/script-ch6_2.rpy:270 あー、そうですねー……ははは。"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "あー、そうですねー……ははは。" timeout 60.0
        assert "あー、そうですねー……ははは。"
    testcase d_0118:
        description "chapters/6/script-ch6_2.rpy:271 どうしよう……勝手にお姫さまを連れ出して １日街をぶらついてたなんて白状したら、 ルイズ"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "どうしよう……勝手にお姫さまを連れ出して １日街をぶらついてたなんて白状したら、 ルイズにお仕置きされるよなぁ、絶対" timeout 60.0
        assert "どうしよう……勝手にお姫さまを連れ出して １日街をぶらついてたなんて白状したら、 ルイズにお仕置きされるよなぁ、絶対"
    testcase d_0119:
        description "chapters/6/script-ch6_2.rpy:273 どうなさったのです？ なにか心配事でも？"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "どうなさったのです？ なにか心配事でも？" timeout 60.0
        assert "どうなさったのです？ なにか心配事でも？"
    testcase d_0120:
        description "chapters/6/script-ch6_2.rpy:275 あ、このまま帰ったら、ルイズに死ぬほど 怒られるだろうなーって、そう思っただけで。"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "あ、このまま帰ったら、ルイズに死ぬほど 怒られるだろうなーって、そう思っただけで。" timeout 60.0
        assert "あ、このまま帰ったら、ルイズに死ぬほど 怒られるだろうなーって、そう思っただけで。"
    testcase d_0121:
        description "chapters/6/script-ch6_2.rpy:277 ああ、なるほど……。 ふふ、ちょっとルイズがうらやましく なりました。"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "ああ、なるほど……。 ふふ、ちょっとルイズがうらやましく なりました。" timeout 60.0
        assert "ああ、なるほど……。 ふふ、ちょっとルイズがうらやましく なりました。"
    testcase d_0122:
        description "chapters/6/script-ch6_2.rpy:279 な……！"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0123:
        description "chapters/6/script-ch6_2.rpy:281 気を許せる人がいるのは、 うらやましいことです。"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "気を許せる人がいるのは、 うらやましいことです。" timeout 60.0
        assert "気を許せる人がいるのは、 うらやましいことです。"
    testcase d_0124:
        description "chapters/6/script-ch6_2.rpy:283 はい？ ええとすみません。 誰が誰に気を許してるんでしょうか？"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "はい？ ええとすみません。 誰が誰に気を許してるんでしょうか？" timeout 60.0
        assert "はい？ ええとすみません。 誰が誰に気を許してるんでしょうか？"
    testcase d_0125:
        description "chapters/6/script-ch6_2.rpy:285 もちろん、ルイズがあなたにですよ。 彼女が素直な感情をあらわにするのは、 使い魔さんに気"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "もちろん、ルイズがあなたにですよ。 彼女が素直な感情をあらわにするのは、 使い魔さんに気を許している証拠でしょう？" timeout 60.0
        assert "もちろん、ルイズがあなたにですよ。 彼女が素直な感情をあらわにするのは、 使い魔さんに気を許している証拠でしょう？"
    testcase d_0126:
        description "chapters/6/script-ch6_2.rpy:287 そう？"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "そう？" timeout 60.0
        assert "そう？"
    testcase d_0127:
        description "chapters/6/script-ch6_2.rpy:289 その素顔を見せて過ごせる時間があることが、 わたくし、すごくうらやましいです。"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "その素顔を見せて過ごせる時間があることが、 わたくし、すごくうらやましいです。" timeout 60.0
        assert "その素顔を見せて過ごせる時間があることが、 わたくし、すごくうらやましいです。"
    testcase d_0128:
        description "chapters/6/script-ch6_2.rpy:291 わたくしは常に、女王としての自分を 作っていますから……。"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "わたくしは常に、女王としての自分を 作っていますから……。" timeout 60.0
        assert "わたくしは常に、女王としての自分を 作っていますから……。"
    testcase d_0129:
        description "chapters/6/script-ch6_2.rpy:293 そんなもんですか……。"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "そんなもんですか……。" timeout 60.0
        assert "そんなもんですか……。"
    testcase d_0130:
        description "chapters/6/script-ch6_2.rpy:294 でも、このまま帰っても、 素直な感情に従ったルイズに、 撲殺されるんだろうなぁ"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "でも、このまま帰っても、 素直な感情に従ったルイズに、 撲殺されるんだろうなぁ" timeout 60.0
        assert "でも、このまま帰っても、 素直な感情に従ったルイズに、 撲殺されるんだろうなぁ"
    testcase d_0131:
        description "chapters/6/script-ch6_2.rpy:296 さて、わたしの優秀な使い魔に、 何がどうなって、こうなったのか、 説明してもらいましょう"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "さて、わたしの優秀な使い魔に、 何がどうなって、こうなったのか、 説明してもらいましょうか？" timeout 60.0
        assert "さて、わたしの優秀な使い魔に、 何がどうなって、こうなったのか、 説明してもらいましょうか？"
    testcase d_0132:
        description "chapters/6/script-ch6_2.rpy:298 ああ、やっぱり怒ってる。"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "ああ、やっぱり怒ってる。" timeout 60.0
        assert "ああ、やっぱり怒ってる。"
    testcase d_0133:
        description "chapters/6/script-ch6_2.rpy:300 当たり前でしょうがっ！ 朝起きたら姫さまがいなくて、 あんたも姿を消してて！"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "当たり前でしょうがっ！ 朝起きたら姫さまがいなくて、 あんたも姿を消してて！" timeout 60.0
        assert "当たり前でしょうがっ！ 朝起きたら姫さまがいなくて、 あんたも姿を消してて！"
    testcase d_0134:
        description "chapters/6/script-ch6_2.rpy:302 おまけに、日が暮れるまで連絡も何もなし！"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "おまけに、日が暮れるまで連絡も何もなし！" timeout 60.0
        assert "おまけに、日が暮れるまで連絡も何もなし！"
    testcase d_0135:
        description "chapters/6/script-ch6_2.rpy:304 王宮に通報しないであんたの帰りを待っていた、 その信頼と忍耐力に我ながら驚いたわ！"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "王宮に通報しないであんたの帰りを待っていた、 その信頼と忍耐力に我ながら驚いたわ！" timeout 60.0
        assert "王宮に通報しないであんたの帰りを待っていた、 その信頼と忍耐力に我ながら驚いたわ！"
    testcase d_0136:
        description "chapters/6/script-ch6_2.rpy:306 それは俺もビックリだ。"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "それは俺もビックリだ。" timeout 60.0
        assert "それは俺もビックリだ。"
    testcase d_0137:
        description "chapters/6/script-ch6_2.rpy:308 で。 最後に一言、言っておきたいことはある？"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "で。 最後に一言、言っておきたいことはある？" timeout 60.0
        assert "で。 最後に一言、言っておきたいことはある？"
    testcase d_0138:
        description "chapters/6/script-ch6_2.rpy:310 ええと……。"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until "ええと……。" timeout 60.0
        assert "ええと……。"
    testcase d_0139:
        description "chapters/6/script-ch6_2.rpy:323 俺は悪くないんだ！ 俺はただ、早起きしたお姫さまの、 朝の散歩に付き合っただけなんだ！"
        $ qa_reset_state()
        run Jump("ch6_2_s371")
        advance until "俺は悪くないんだ！ 俺はただ、早起きしたお姫さまの、 朝の散歩に付き合っただけなんだ！" timeout 60.0
        assert "俺は悪くないんだ！ 俺はただ、早起きしたお姫さまの、 朝の散歩に付き合っただけなんだ！"
    testcase d_0140:
        description "chapters/6/script-ch6_2.rpy:325 あら、そうなの?"
        $ qa_reset_state()
        run Jump("ch6_2_s371")
        advance until "あら、そうなの?" timeout 60.0
        assert "あら、そうなの?"
    testcase d_0141:
        description "chapters/6/script-ch6_2.rpy:327 そうなんだよ、分かってくれたか。"
        $ qa_reset_state()
        run Jump("ch6_2_s371")
        advance until "そうなんだよ、分かってくれたか。" timeout 60.0
        assert "そうなんだよ、分かってくれたか。"
    testcase d_0142:
        description "chapters/6/script-ch6_2.rpy:329 分かるわけないでしょ！ つくならもっとマシな嘘をつきなさい！"
        $ qa_reset_state()
        run Jump("ch6_2_s371")
        advance until "分かるわけないでしょ！ つくならもっとマシな嘘をつきなさい！" timeout 60.0
        assert "分かるわけないでしょ！ つくならもっとマシな嘘をつきなさい！"
    testcase d_0143:
        description "chapters/6/script-ch6_2.rpy:336 お姫さまとのデートに悔いなし！ お姫さまに頼まれて、街の名所をあちこちと！ これはデート"
        $ qa_reset_state()
        run Jump("ch6_2_s372")
        advance until "お姫さまとのデートに悔いなし！ お姫さまに頼まれて、街の名所をあちこちと！ これはデートに間違いない！" timeout 60.0
        assert "お姫さまとのデートに悔いなし！ お姫さまに頼まれて、街の名所をあちこちと！ これはデートに間違いない！"
    testcase d_0144:
        description "chapters/6/script-ch6_2.rpy:338 ......。"
        $ qa_reset_state()
        run Jump("ch6_2_s372")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0145:
        description "chapters/6/script-ch6_2.rpy:341 やー、お姫さまも楽しんでくれたし、 思い残すこともないな。 はっはっは。"
        $ qa_reset_state()
        run Jump("ch6_2_s372")
        advance until "やー、お姫さまも楽しんでくれたし、 思い残すこともないな。 はっはっは。" timeout 60.0
        assert "やー、お姫さまも楽しんでくれたし、 思い残すこともないな。 はっはっは。"
    testcase d_0146:
        description "chapters/6/script-ch6_2.rpy:343 ……そう。 だったらわたしも手加減しなくてすむわ。"
        $ qa_reset_state()
        run Jump("ch6_2_s372")
        advance until "……そう。 だったらわたしも手加減しなくてすむわ。" timeout 60.0
        assert "……そう。 だったらわたしも手加減しなくてすむわ。"
    testcase d_0147:
        description "chapters/6/script-ch6_2.rpy:350 街の様子を見てきたんだ。 人の集まるところを回りながら、 街の人がしてる噂やら聞いたり。"
        $ qa_reset_state()
        run Jump("ch6_2_s373")
        advance until "街の様子を見てきたんだ。 人の集まるところを回りながら、 街の人がしてる噂やら聞いたり。" timeout 60.0
        assert "街の様子を見てきたんだ。 人の集まるところを回りながら、 街の人がしてる噂やら聞いたり。"
    testcase d_0148:
        description "chapters/6/script-ch6_2.rpy:352 そう……。 姫さま……やっぱり、女王としての自信が、 まだ揺らいでるのかしら。"
        $ qa_reset_state()
        run Jump("ch6_2_s373")
        advance until "そう……。 姫さま……やっぱり、女王としての自信が、 まだ揺らいでるのかしら。" timeout 60.0
        assert "そう……。 姫さま……やっぱり、女王としての自信が、 まだ揺らいでるのかしら。"
    testcase d_0149:
        description "chapters/6/script-ch6_2.rpy:355 ああ。 だから、俺もなんとか気がまぎれるように、 食堂に連れてったりしたわけだよ。"
        $ qa_reset_state()
        run Jump("ch6_2_s373")
        advance until "ああ。 だから、俺もなんとか気がまぎれるように、 食堂に連れてったりしたわけだよ。" timeout 60.0
        assert "ああ。 だから、俺もなんとか気がまぎれるように、 食堂に連れてったりしたわけだよ。"
    testcase d_0150:
        description "chapters/6/script-ch6_2.rpy:357 って、結局あんたの寄り道のせいで 遅くなったのね！？"
        $ qa_reset_state()
        run Jump("ch6_2_s373")
        advance until "って、結局あんたの寄り道のせいで 遅くなったのね！？" timeout 60.0
        assert "って、結局あんたの寄り道のせいで 遅くなったのね！？"
    testcase d_0151:
        description "chapters/6/script-ch6_2.rpy:359 そ、それはそうかも……。 しれませんですね、はい。"
        $ qa_reset_state()
        run Jump("ch6_2_s373")
        advance until "そ、それはそうかも……。 しれませんですね、はい。" timeout 60.0
        assert "そ、それはそうかも……。 しれませんですね、はい。"
    testcase d_0152:
        description "chapters/6/script-ch6_2.rpy:366 姫さまに何かあったらどうするつもりなのよ！ このバカ犬ー！"
        $ qa_reset_state()
        run Jump("ch6_2_s374")
        advance until "姫さまに何かあったらどうするつもりなのよ！ このバカ犬ー！" timeout 60.0
        assert "姫さまに何かあったらどうするつもりなのよ！ このバカ犬ー！"
    testcase d_0153:
        description "chapters/6/script-ch6_2.rpy:368 ぎゃああああああすっ！"
        $ qa_reset_state()
        run Jump("ch6_2_s374")
        advance until "ぎゃああああああすっ！" timeout 60.0
        assert "ぎゃああああああすっ！"
    testcase d_0154:
        description "chapters/6/script-ch6_3.rpy:41 ああ、良かった。 まだ起きてらしたんですね。"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "ああ、良かった。 まだ起きてらしたんですね。" timeout 60.0
        assert "ああ、良かった。 まだ起きてらしたんですね。"
    testcase d_0155:
        description "chapters/6/script-ch6_3.rpy:44 お姫さま？ どうしたんですか、いったい。"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "お姫さま？ どうしたんですか、いったい。" timeout 60.0
        assert "お姫さま？ どうしたんですか、いったい。"
    testcase d_0156:
        description "chapters/6/script-ch6_3.rpy:46 実は、使い魔さんにちょっとお願いがあって 来てしまいました。"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "実は、使い魔さんにちょっとお願いがあって 来てしまいました。" timeout 60.0
        assert "実は、使い魔さんにちょっとお願いがあって 来てしまいました。"
    testcase d_0157:
        description "chapters/6/script-ch6_3.rpy:48 お願い？ 俺にできることなら、なんでも。"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "お願い？ 俺にできることなら、なんでも。" timeout 60.0
        assert "お願い？ 俺にできることなら、なんでも。"
    testcase d_0158:
        description "chapters/6/script-ch6_3.rpy:50 ああ良かった。 実は、夜の街というのを見てみたいのです。 それで、使い魔さんに案内をお願"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "ああ良かった。 実は、夜の街というのを見てみたいのです。 それで、使い魔さんに案内をお願いしたくて。" timeout 60.0
        assert "ああ良かった。 実は、夜の街というのを見てみたいのです。 それで、使い魔さんに案内をお願いしたくて。"
    testcase d_0159:
        description "chapters/6/script-ch6_3.rpy:53 ええっ！？　昼のことでルイズに 怒られたばかりなんですよ！ 俺、死ぬとこだったし！"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "ええっ！？　昼のことでルイズに 怒られたばかりなんですよ！ 俺、死ぬとこだったし！" timeout 60.0
        assert "ええっ！？　昼のことでルイズに 怒られたばかりなんですよ！ 俺、死ぬとこだったし！"
    testcase d_0160:
        description "chapters/6/script-ch6_3.rpy:55 わたくし、昼間は何度か行ったことが あるのですが、日が暮れてからの街は 出たことが一度も"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "わたくし、昼間は何度か行ったことが あるのですが、日が暮れてからの街は 出たことが一度もないのです。" timeout 60.0
        assert "わたくし、昼間は何度か行ったことが あるのですが、日が暮れてからの街は 出たことが一度もないのです。"
    testcase d_0161:
        description "chapters/6/script-ch6_3.rpy:58 ひょっとして……。 宿屋を抜け出して街に出る……とか？"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "ひょっとして……。 宿屋を抜け出して街に出る……とか？" timeout 60.0
        assert "ひょっとして……。 宿屋を抜け出して街に出る……とか？"
    testcase d_0162:
        description "chapters/6/script-ch6_3.rpy:60 ええ。 まいりましょう。"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "ええ。 まいりましょう。" timeout 60.0
        assert "ええ。 まいりましょう。"
    testcase d_0163:
        description "chapters/6/script-ch6_3.rpy:63 ほら、ちゃんと着替えてまいりましたし、 準備は万端ですわ。"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "ほら、ちゃんと着替えてまいりましたし、 準備は万端ですわ。" timeout 60.0
        assert "ほら、ちゃんと着替えてまいりましたし、 準備は万端ですわ。"
    testcase d_0164:
        description "chapters/6/script-ch6_3.rpy:66 俺の準備ができてませんよ。 主に心の！"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "俺の準備ができてませんよ。 主に心の！" timeout 60.0
        assert "俺の準備ができてませんよ。 主に心の！"
    testcase d_0165:
        description "chapters/6/script-ch6_3.rpy:70 （ううっ！ お姫さまにそんな目で見つめられると、 罪悪感がひしひしと！）"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "（ううっ！ お姫さまにそんな目で見つめられると、 罪悪感がひしひしと！）" timeout 60.0
        assert "（ううっ！ お姫さまにそんな目で見つめられると、 罪悪感がひしひしと！）"
    testcase d_0166:
        description "chapters/6/script-ch6_3.rpy:71 （いや、しかし……。 ルイズに怒られるのはもうごめんだし……）"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "（いや、しかし……。 ルイズに怒られるのはもうごめんだし……）" timeout 60.0
        assert "（いや、しかし……。 ルイズに怒られるのはもうごめんだし……）"
    testcase d_0167:
        description "chapters/6/script-ch6_3.rpy:74 ……。"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0168:
        description "chapters/6/script-ch6_3.rpy:77 分かりました。 ルイズに見つからないように、こっそりですよ？"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "分かりました。 ルイズに見つからないように、こっそりですよ？" timeout 60.0
        assert "分かりました。 ルイズに見つからないように、こっそりですよ？"
    testcase d_0169:
        description "chapters/6/script-ch6_3.rpy:80 はい！ もちろんですわ！"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "はい！ もちろんですわ！" timeout 60.0
        assert "はい！ もちろんですわ！"
    testcase d_0170:
        description "chapters/6/script-ch6_3.rpy:82 （ああ……。 俺、女の子の押しに弱いよなあ。 いつか絶対、これで身を滅ぼすよな）"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "（ああ……。 俺、女の子の押しに弱いよなあ。 いつか絶対、これで身を滅ぼすよな）" timeout 60.0
        assert "（ああ……。 俺、女の子の押しに弱いよなあ。 いつか絶対、これで身を滅ぼすよな）"
    testcase d_0171:
        description "chapters/6/script-ch6_3.rpy:90 どうかしましたか？"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "どうかしましたか？" timeout 60.0
        assert "どうかしましたか？"
    testcase d_0172:
        description "chapters/6/script-ch6_3.rpy:92 夜の街は、こうも景色が変わるのですね。 昼とは全く様子が異なって見えます。 まるで、別の"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "夜の街は、こうも景色が変わるのですね。 昼とは全く様子が異なって見えます。 まるで、別の街のようですわ……！" timeout 60.0
        assert "夜の街は、こうも景色が変わるのですね。 昼とは全く様子が異なって見えます。 まるで、別の街のようですわ……！"
    testcase d_0173:
        description "chapters/6/script-ch6_3.rpy:95 まあ、ここらへんはそうですね。"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "まあ、ここらへんはそうですね。" timeout 60.0
        assert "まあ、ここらへんはそうですね。"
    testcase d_0174:
        description "chapters/6/script-ch6_3.rpy:97 さあさあ、いらっしゃい。 お、そこのべっぴんさん連れた兄ちゃん、 どうだい、お連れのご婦"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "さあさあ、いらっしゃい。 お、そこのべっぴんさん連れた兄ちゃん、 どうだい、お連れのご婦人にひとつ。" timeout 60.0
        assert "さあさあ、いらっしゃい。 お、そこのべっぴんさん連れた兄ちゃん、 どうだい、お連れのご婦人にひとつ。"
    testcase d_0175:
        description "chapters/6/script-ch6_3.rpy:100 まあ、きれい！ こんなに色とりどりの指輪が！"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "まあ、きれい！ こんなに色とりどりの指輪が！" timeout 60.0
        assert "まあ、きれい！ こんなに色とりどりの指輪が！"
    testcase d_0176:
        description "chapters/6/script-ch6_3.rpy:103 ええと……。 お姫さま、そんなに珍しいですか？"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "ええと……。 お姫さま、そんなに珍しいですか？" timeout 60.0
        assert "ええと……。 お姫さま、そんなに珍しいですか？"
    testcase d_0177:
        description "chapters/6/script-ch6_3.rpy:105 珍しいわけではありませんけれど、 きれいではありませんか？ あら、これは……。"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "珍しいわけではありませんけれど、 きれいではありませんか？ あら、これは……。" timeout 60.0
        assert "珍しいわけではありませんけれど、 きれいではありませんか？ あら、これは……。"
    testcase d_0178:
        description "chapters/6/script-ch6_3.rpy:107 お嬢さん、どれが気に入ったかね。"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "お嬢さん、どれが気に入ったかね。" timeout 60.0
        assert "お嬢さん、どれが気に入ったかね。"
    testcase d_0179:
        description "chapters/6/script-ch6_3.rpy:110 そうですわね、この一番上の、 繊細な細工のものなどは……。"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until "そうですわね、この一番上の、 繊細な細工のものなどは……。" timeout 60.0
        assert "そうですわね、この一番上の、 繊細な細工のものなどは……。"
    testcase d_0180:
        description "chapters/6/script-ch6_3.rpy:128 俺が買ってあげますよ。"
        $ qa_reset_state()
        run Jump("ch6_3_s1165")
        advance until "俺が買ってあげますよ。" timeout 60.0
        assert "俺が買ってあげますよ。"
    testcase d_0181:
        description "chapters/6/script-ch6_3.rpy:132 ま、これくらいだったら俺の手持ちのお金でも 買えますから。"
        $ qa_reset_state()
        run Jump("ch6_3_s1165")
        advance until "ま、これくらいだったら俺の手持ちのお金でも 買えますから。" timeout 60.0
        assert "ま、これくらいだったら俺の手持ちのお金でも 買えますから。"
    testcase d_0182:
        description "chapters/6/script-ch6_3.rpy:134 いえ、そうではなくて……。"
        $ qa_reset_state()
        run Jump("ch6_3_s1165")
        advance until "いえ、そうではなくて……。" timeout 60.0
        assert "いえ、そうではなくて……。"
    testcase d_0183:
        description "chapters/6/script-ch6_3.rpy:143 もっといいのを持ってるでしょう？"
        $ qa_reset_state()
        run Jump("ch6_3_s1166")
        advance until "もっといいのを持ってるでしょう？" timeout 60.0
        assert "もっといいのを持ってるでしょう？"
    testcase d_0184:
        description "chapters/6/script-ch6_3.rpy:145 それは、そうですけど……。"
        $ qa_reset_state()
        run Jump("ch6_3_s1166")
        advance until "それは、そうですけど……。" timeout 60.0
        assert "それは、そうですけど……。"
    testcase d_0185:
        description "chapters/6/script-ch6_3.rpy:147 でもそれらは、我が家に以前からある物で あったり、我が家に贈られた物です。 わたくし個人"
        $ qa_reset_state()
        run Jump("ch6_3_s1166")
        advance until "でもそれらは、我が家に以前からある物で あったり、我が家に贈られた物です。 わたくし個人の物ではありません。" timeout 60.0
        assert "でもそれらは、我が家に以前からある物で あったり、我が家に贈られた物です。 わたくし個人の物ではありません。"
    testcase d_0186:
        description "chapters/6/script-ch6_3.rpy:151 指輪自体は安いものかもしれませんが、 こうして自分で見て選ぶのが楽しいのです。 それは、"
        $ qa_reset_state()
        run Jump("ch6_3_s1166")
        advance until "指輪自体は安いものかもしれませんが、 こうして自分で見て選ぶのが楽しいのです。 それは、値のつけようのない価値なのです。" timeout 60.0
        assert "指輪自体は安いものかもしれませんが、 こうして自分で見て選ぶのが楽しいのです。 それは、値のつけようのない価値なのです。"
    testcase d_0187:
        description "chapters/6/script-ch6_3.rpy:160 ほかの店も見ませんか"
        $ qa_reset_state()
        run Jump("ch6_3_s1167")
        advance until "ほかの店も見ませんか" timeout 60.0
        assert "ほかの店も見ませんか"
    testcase d_0188:
        description "chapters/6/script-ch6_3.rpy:162 え？ あ、はい、そうですね。"
        $ qa_reset_state()
        run Jump("ch6_3_s1167")
        advance until "え？ あ、はい、そうですね。" timeout 60.0
        assert "え？ あ、はい、そうですね。"
    testcase d_0189:
        description "chapters/6/script-ch6_3.rpy:163 （とか言いながら、目が並べられた指輪から 離れないな。こういうところ、 お姫さまも女の子"
        $ qa_reset_state()
        run Jump("ch6_3_s1167")
        advance until "（とか言いながら、目が並べられた指輪から 離れないな。こういうところ、 お姫さまも女の子なんだなあ）" timeout 60.0
        assert "（とか言いながら、目が並べられた指輪から 離れないな。こういうところ、 お姫さまも女の子なんだなあ）"
    testcase d_0190:
        description "chapters/6/script-ch6_3.rpy:165 よしっ。"
        $ qa_reset_state()
        run Jump("ch6_3_s1167")
        advance until "よしっ。" timeout 60.0
        assert "よしっ。"
    testcase d_0191:
        description "chapters/6/script-ch6_3.rpy:174 親父、この指輪ちょうだい。 これで足りる？"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "親父、この指輪ちょうだい。 これで足りる？" timeout 60.0
        assert "親父、この指輪ちょうだい。 これで足りる？"
    testcase d_0192:
        description "chapters/6/script-ch6_3.rpy:176 使い魔さん！？"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "使い魔さん！？" timeout 60.0
        assert "使い魔さん！？"
    testcase d_0193:
        description "chapters/6/script-ch6_3.rpy:178 へい、毎度！"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "へい、毎度！" timeout 60.0
        assert "へい、毎度！"
    testcase d_0194:
        description "chapters/6/script-ch6_3.rpy:180 はい、お姫さま。"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "はい、お姫さま。" timeout 60.0
        assert "はい、お姫さま。"
    testcase d_0195:
        description "chapters/6/script-ch6_3.rpy:186 あ……ありがとうございます……。"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "あ……ありがとうございます……。" timeout 60.0
        assert "あ……ありがとうございます……。"
    testcase d_0196:
        description "chapters/6/script-ch6_3.rpy:190 ふふっ、どうですか。"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "ふふっ、どうですか。" timeout 60.0
        assert "ふふっ、どうですか。"
    testcase d_0197:
        description "chapters/6/script-ch6_3.rpy:192 うん、露店のものにしては、キレイですね。"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "うん、露店のものにしては、キレイですね。" timeout 60.0
        assert "うん、露店のものにしては、キレイですね。"
    testcase d_0198:
        description "chapters/6/script-ch6_3.rpy:196 うふふっ。 こうやって見ると、なんだか婚約指輪 みたいですね。"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "うふふっ。 こうやって見ると、なんだか婚約指輪 みたいですね。" timeout 60.0
        assert "うふふっ。 こうやって見ると、なんだか婚約指輪 みたいですね。"
    testcase d_0199:
        description "chapters/6/script-ch6_3.rpy:198 うん？"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "うん？" timeout 60.0
        assert "うん？"
    testcase d_0200:
        description "chapters/6/script-ch6_3.rpy:200 なんでもありませんよ。 うふふっ。"
        $ qa_reset_state()
        run Jump("ch6_3_s1168")
        advance until "なんでもありませんよ。 うふふっ。" timeout 60.0
        assert "なんでもありませんよ。 うふふっ。"
