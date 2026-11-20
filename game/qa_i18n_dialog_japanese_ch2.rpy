# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 2.
testsuite qa_i18n_dialog_japanese_ch2:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/2/script-ch2_1.rpy:15 んんー……ふああーあ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "んんー……ふああーあ。" timeout 60.0
        assert "んんー……ふああーあ。"
    testcase d_0001:
        description "chapters/2/script-ch2_1.rpy:21 朝か……。久しぶりのワラの布団はどうも体が痛いなぁ……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "朝か……。久しぶりのワラの布団はどうも体が痛いなぁ……。" timeout 60.0
        assert "朝か……。久しぶりのワラの布団はどうも体が痛いなぁ……。"
    testcase d_0002:
        description "chapters/2/script-ch2_1.rpy:23 しょうがないよな……。　ルイズの部屋にシエスタのベッドを入れて　２つのベッドになったのは"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "しょうがないよな……。　ルイズの部屋にシエスタのベッドを入れて　２つのベッドになったのはいいけど……" timeout 60.0
        assert "しょうがないよな……。　ルイズの部屋にシエスタのベッドを入れて　２つのベッドになったのはいいけど……"
    testcase d_0003:
        description "chapters/2/script-ch2_1.rpy:25 具合が悪い春奈がベッドを１人で使う　として……"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "具合が悪い春奈がベッドを１人で使う　として……" timeout 60.0
        assert "具合が悪い春奈がベッドを１人で使う　として……"
    testcase d_0004:
        description "chapters/2/script-ch2_1.rpy:27 もうひとつのベッドはルイズとシエスタだろ？　まさか、３人でベッドに入るわけにも　いかない"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "もうひとつのベッドはルイズとシエスタだろ？　まさか、３人でベッドに入るわけにも　いかないし……" timeout 60.0
        assert "もうひとつのベッドはルイズとシエスタだろ？　まさか、３人でベッドに入るわけにも　いかないし……"
    testcase d_0005:
        description "chapters/2/script-ch2_1.rpy:29 まぁ、自主的にワラに戻ったんだけど、　なんだか寂しいよなぁ……"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "まぁ、自主的にワラに戻ったんだけど、　なんだか寂しいよなぁ……" timeout 60.0
        assert "まぁ、自主的にワラに戻ったんだけど、　なんだか寂しいよなぁ……"
    testcase d_0006:
        description "chapters/2/script-ch2_1.rpy:34 あ、おはようございます、サイトさん。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "あ、おはようございます、サイトさん。" timeout 60.0
        assert "あ、おはようございます、サイトさん。"
    testcase d_0007:
        description "chapters/2/script-ch2_1.rpy:38 おはよう、シエスタ。いつもながら早起きだね。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "おはよう、シエスタ。いつもながら早起きだね。" timeout 60.0
        assert "おはよう、シエスタ。いつもながら早起きだね。"
    testcase d_0008:
        description "chapters/2/script-ch2_1.rpy:41 いつも、朝からお仕事がありますので、この時間に起きてるんですよ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "いつも、朝からお仕事がありますので、この時間に起きてるんですよ。" timeout 60.0
        assert "いつも、朝からお仕事がありますので、この時間に起きてるんですよ。"
    testcase d_0009:
        description "chapters/2/script-ch2_1.rpy:44 さすが、シエスタ。尊敬するなぁ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "さすが、シエスタ。尊敬するなぁ。" timeout 60.0
        assert "さすが、シエスタ。尊敬するなぁ。"
    testcase d_0010:
        description "chapters/2/script-ch2_1.rpy:48 あ、あの、そんな……。わたしなんてまだ全然……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "あ、あの、そんな……。わたしなんてまだ全然……。" timeout 60.0
        assert "あ、あの、そんな……。わたしなんてまだ全然……。"
    testcase d_0011:
        description "chapters/2/script-ch2_1.rpy:52 ああ、そう言えば、ルイズってまだ寝てる？今のうちに朝の支度をしないと……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ああ、そう言えば、ルイズってまだ寝てる？今のうちに朝の支度をしないと……。" timeout 60.0
        assert "ああ、そう言えば、ルイズってまだ寝てる？今のうちに朝の支度をしないと……。"
    testcase d_0012:
        description "chapters/2/script-ch2_1.rpy:56 あ、ミス・ヴァリエールは……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "あ、ミス・ヴァリエールは……。" timeout 60.0
        assert "あ、ミス・ヴァリエールは……。"
    testcase d_0013:
        description "chapters/2/script-ch2_1.rpy:61 もう起きてるわよ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "もう起きてるわよ。" timeout 60.0
        assert "もう起きてるわよ。"
    testcase d_0014:
        description "chapters/2/script-ch2_1.rpy:65 ええっ！？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ええっ！？" timeout 60.0
        assert "ええっ！？"
    testcase d_0015:
        description "chapters/2/script-ch2_1.rpy:69 まったく、ご主人様を放ったらかしにしてぐーぐー寝てるなんて、いったい何様のつもりかしら？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "まったく、ご主人様を放ったらかしにしてぐーぐー寝てるなんて、いったい何様のつもりかしら？" timeout 60.0
        assert "まったく、ご主人様を放ったらかしにしてぐーぐー寝てるなんて、いったい何様のつもりかしら？"
    testcase d_0016:
        description "chapters/2/script-ch2_1.rpy:72 げっ、何で今日に限って早起きなんだよ……。普段は寝てる時間だろ！"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "げっ、何で今日に限って早起きなんだよ……。普段は寝てる時間だろ！" timeout 60.0
        assert "げっ、何で今日に限って早起きなんだよ……。普段は寝てる時間だろ！"
    testcase d_0017:
        description "chapters/2/script-ch2_1.rpy:75 う、うるさいわね。本当はこのくらいに起きてるのよ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "う、うるさいわね。本当はこのくらいに起きてるのよ。" timeout 60.0
        assert "う、うるさいわね。本当はこのくらいに起きてるのよ。"
    testcase d_0018:
        description "chapters/2/script-ch2_1.rpy:78 本当かよ……"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "本当かよ……" timeout 60.0
        assert "本当かよ……"
    testcase d_0019:
        description "chapters/2/script-ch2_1.rpy:82 ミス・ヴァリエールは、わたしが起きる前にはもう起きていたんですよ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ミス・ヴァリエールは、わたしが起きる前にはもう起きていたんですよ。" timeout 60.0
        assert "ミス・ヴァリエールは、わたしが起きる前にはもう起きていたんですよ。"
    testcase d_0020:
        description "chapters/2/script-ch2_1.rpy:85 ええっ！？　それ、めちゃくちゃ早いじゃないか！　いったいどうしたんだ？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ええっ！？　それ、めちゃくちゃ早いじゃないか！　いったいどうしたんだ？" timeout 60.0
        assert "ええっ！？　それ、めちゃくちゃ早いじゃないか！　いったいどうしたんだ？"
    testcase d_0021:
        description "chapters/2/script-ch2_1.rpy:92 徹夜とかしてないよな？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "徹夜とかしてないよな？" timeout 60.0
        assert "徹夜とかしてないよな？"
    testcase d_0022:
        description "chapters/2/script-ch2_1.rpy:96 そっ、そんなわけないでしょ。ちゃんと寝たわよ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "そっ、そんなわけないでしょ。ちゃんと寝たわよ。" timeout 60.0
        assert "そっ、そんなわけないでしょ。ちゃんと寝たわよ。"
    testcase d_0023:
        description "chapters/2/script-ch2_1.rpy:100 授業中に寝ることになると使い魔としては恥ずかしいから、ちゃんと睡眠時間を取れよ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "授業中に寝ることになると使い魔としては恥ずかしいから、ちゃんと睡眠時間を取れよ。" timeout 60.0
        assert "授業中に寝ることになると使い魔としては恥ずかしいから、ちゃんと睡眠時間を取れよ。"
    testcase d_0024:
        description "chapters/2/script-ch2_1.rpy:104 だから、ちゃんと寝てるって言ってるじゃない！それにいつも寝てるのはあんたでしょ？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "だから、ちゃんと寝てるって言ってるじゃない！それにいつも寝てるのはあんたでしょ？" timeout 60.0
        assert "だから、ちゃんと寝てるって言ってるじゃない！それにいつも寝てるのはあんたでしょ？"
    testcase d_0025:
        description "chapters/2/script-ch2_1.rpy:108 え、サイトさん、授業中に寝てるんですか？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "え、サイトさん、授業中に寝てるんですか？" timeout 60.0
        assert "え、サイトさん、授業中に寝てるんですか？"
    testcase d_0026:
        description "chapters/2/script-ch2_1.rpy:112 い、いや、その……。ほら、俺この世界の文字が読めないから、授業に参加できなくてさ……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "い、いや、その……。ほら、俺この世界の文字が読めないから、授業に参加できなくてさ……。" timeout 60.0
        assert "い、いや、その……。ほら、俺この世界の文字が読めないから、授業に参加できなくてさ……。"
    testcase d_0027:
        description "chapters/2/script-ch2_1.rpy:116 ふん、やる気が足りないのよ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ふん、やる気が足りないのよ。" timeout 60.0
        assert "ふん、やる気が足りないのよ。"
    testcase d_0028:
        description "chapters/2/script-ch2_1.rpy:122 女性客が気になって眠れなかった？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "女性客が気になって眠れなかった？" timeout 60.0
        assert "女性客が気になって眠れなかった？"
    testcase d_0029:
        description "chapters/2/script-ch2_1.rpy:126 あの、わたくしがお邪魔でしたでしょうか。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "あの、わたくしがお邪魔でしたでしょうか。" timeout 60.0
        assert "あの、わたくしがお邪魔でしたでしょうか。"
    testcase d_0030:
        description "chapters/2/script-ch2_1.rpy:131 う……ち、違うわよ。部屋の人口密度が高いから、ちょっと寝苦しかっただけよ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "う……ち、違うわよ。部屋の人口密度が高いから、ちょっと寝苦しかっただけよ。" timeout 60.0
        assert "う……ち、違うわよ。部屋の人口密度が高いから、ちょっと寝苦しかっただけよ。"
    testcase d_0031:
        description "chapters/2/script-ch2_1.rpy:138 でしたら、良いのですが……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "でしたら、良いのですが……。" timeout 60.0
        assert "でしたら、良いのですが……。"
    testcase d_0032:
        description "chapters/2/script-ch2_1.rpy:141 もし、わたくしがいたせいで早く起きたなんてことでしたら、わたくし、なんとお詫びをすればよ"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "もし、わたくしがいたせいで早く起きたなんてことでしたら、わたくし、なんとお詫びをすればよいかと……。" timeout 60.0
        assert "もし、わたくしがいたせいで早く起きたなんてことでしたら、わたくし、なんとお詫びをすればよいかと……。"
    testcase d_0033:
        description "chapters/2/script-ch2_1.rpy:146 あー、シエスタ大丈夫。ルイズはそんなに繊細じゃないから。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "あー、シエスタ大丈夫。ルイズはそんなに繊細じゃないから。" timeout 60.0
        assert "あー、シエスタ大丈夫。ルイズはそんなに繊細じゃないから。"
    testcase d_0034:
        description "chapters/2/script-ch2_1.rpy:150 それってどういう意味よ！"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "それってどういう意味よ！" timeout 60.0
        assert "それってどういう意味よ！"
    testcase d_0035:
        description "chapters/2/script-ch2_1.rpy:154 あ、いや、何事にも動じないってことだよ。な、シエスタ！"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "あ、いや、何事にも動じないってことだよ。な、シエスタ！" timeout 60.0
        assert "あ、いや、何事にも動じないってことだよ。な、シエスタ！"
    testcase d_0036:
        description "chapters/2/script-ch2_1.rpy:158 は、はい。サイトさんの言うとおりです。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "は、はい。サイトさんの言うとおりです。" timeout 60.0
        assert "は、はい。サイトさんの言うとおりです。"
    testcase d_0037:
        description "chapters/2/script-ch2_1.rpy:162 本当なの？まぁ、それならいいんだけどね。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "本当なの？まぁ、それならいいんだけどね。" timeout 60.0
        assert "本当なの？まぁ、それならいいんだけどね。"
    testcase d_0038:
        description "chapters/2/script-ch2_1.rpy:168 俺を見張ってたとか？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "俺を見張ってたとか？" timeout 60.0
        assert "俺を見張ってたとか？"
    testcase d_0039:
        description "chapters/2/script-ch2_1.rpy:172 へ？なんで？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "へ？なんで？" timeout 60.0
        assert "へ？なんで？"
    testcase d_0040:
        description "chapters/2/script-ch2_1.rpy:176 俺は、おまえがシエスタや春奈のことを心配して、見張ってたのかと。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "俺は、おまえがシエスタや春奈のことを心配して、見張ってたのかと。" timeout 60.0
        assert "俺は、おまえがシエスタや春奈のことを心配して、見張ってたのかと。"
    testcase d_0041:
        description "chapters/2/script-ch2_1.rpy:180 なんで、わたしが使い魔の行動を逐次監視しなくちゃ駄目なのよ！第一、サイトは何かをするつも"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "なんで、わたしが使い魔の行動を逐次監視しなくちゃ駄目なのよ！第一、サイトは何かをするつもりだったの？" timeout 60.0
        assert "なんで、わたしが使い魔の行動を逐次監視しなくちゃ駄目なのよ！第一、サイトは何かをするつもりだったの？"
    testcase d_0042:
        description "chapters/2/script-ch2_1.rpy:187 いえ、そんなことは……。そんな粗相をするはずがありません。ええ、天命に誓って。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "いえ、そんなことは……。そんな粗相をするはずがありません。ええ、天命に誓って。" timeout 60.0
        assert "いえ、そんなことは……。そんな粗相をするはずがありません。ええ、天命に誓って。"
    testcase d_0043:
        description "chapters/2/script-ch2_1.rpy:191 そう？ならいいけど。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "そう？ならいいけど。" timeout 60.0
        assert "そう？ならいいけど。"
    testcase d_0044:
        description "chapters/2/script-ch2_1.rpy:195 もし、ちょっかいを出していたのなら、それ相応の罰を受けてもらうけどね。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "もし、ちょっかいを出していたのなら、それ相応の罰を受けてもらうけどね。" timeout 60.0
        assert "もし、ちょっかいを出していたのなら、それ相応の罰を受けてもらうけどね。"
    testcase d_0045:
        description "chapters/2/script-ch2_1.rpy:200 そう言えば、春奈は？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "そう言えば、春奈は？" timeout 60.0
        assert "そう言えば、春奈は？"
    testcase d_0046:
        description "chapters/2/script-ch2_1.rpy:204 まだ寝てらっしゃるようですけど。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "まだ寝てらっしゃるようですけど。" timeout 60.0
        assert "まだ寝てらっしゃるようですけど。"
    testcase d_0047:
        description "chapters/2/script-ch2_1.rpy:208 ふふん、わたしよりよっぽどお寝坊さんがいたみたいね。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ふふん、わたしよりよっぽどお寝坊さんがいたみたいね。" timeout 60.0
        assert "ふふん、わたしよりよっぽどお寝坊さんがいたみたいね。"
    testcase d_0048:
        description "chapters/2/script-ch2_1.rpy:212 いや、それ全然威張れた話じゃないからな？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "いや、それ全然威張れた話じゃないからな？" timeout 60.0
        assert "いや、それ全然威張れた話じゃないからな？"
    testcase d_0049:
        description "chapters/2/script-ch2_1.rpy:217 あの、ハルナさん……。……あら？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "あの、ハルナさん……。……あら？" timeout 60.0
        assert "あの、ハルナさん……。……あら？"
    testcase d_0050:
        description "chapters/2/script-ch2_1.rpy:221 ……どうしたの、シエスタ？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "……どうしたの、シエスタ？" timeout 60.0
        assert "……どうしたの、シエスタ？"
    testcase d_0051:
        description "chapters/2/script-ch2_1.rpy:227 ハルナさん、顔色が悪いです。それに、熱も出てるようですし……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ハルナさん、顔色が悪いです。それに、熱も出てるようですし……。" timeout 60.0
        assert "ハルナさん、顔色が悪いです。それに、熱も出てるようですし……。"
    testcase d_0052:
        description "chapters/2/script-ch2_1.rpy:230 ……平賀くん……。ルイズさん、シエスタさん……。ごめんなさい。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "……平賀くん……。ルイズさん、シエスタさん……。ごめんなさい。" timeout 60.0
        assert "……平賀くん……。ルイズさん、シエスタさん……。ごめんなさい。"
    testcase d_0053:
        description "chapters/2/script-ch2_1.rpy:233 ちょ、ちょっと何謝ってるのよ！しっかりしなさいよ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ちょ、ちょっと何謝ってるのよ！しっかりしなさいよ。" timeout 60.0
        assert "ちょ、ちょっと何謝ってるのよ！しっかりしなさいよ。"
    testcase d_0054:
        description "chapters/2/script-ch2_1.rpy:236 なんだか体がだるくて、力が入らなくって……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "なんだか体がだるくて、力が入らなくって……。" timeout 60.0
        assert "なんだか体がだるくて、力が入らなくって……。"
    testcase d_0055:
        description "chapters/2/script-ch2_1.rpy:239 分かったから、もう話すな。ごめん、シエスタ。モンモランシーを起こしてもらえないか？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "分かったから、もう話すな。ごめん、シエスタ。モンモランシーを起こしてもらえないか？" timeout 60.0
        assert "分かったから、もう話すな。ごめん、シエスタ。モンモランシーを起こしてもらえないか？"
    testcase d_0056:
        description "chapters/2/script-ch2_1.rpy:242 はい、分かりました。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "はい、分かりました。" timeout 60.0
        assert "はい、分かりました。"
    testcase d_0057:
        description "chapters/2/script-ch2_1.rpy:246 まったく、朝から人をたたき起こすなんて、困った人達ね。確かに協力する……とはいいましたけ"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "まったく、朝から人をたたき起こすなんて、困った人達ね。確かに協力する……とはいいましたけど。" timeout 60.0
        assert "まったく、朝から人をたたき起こすなんて、困った人達ね。確かに協力する……とはいいましたけど。"
    testcase d_0058:
        description "chapters/2/script-ch2_1.rpy:249 ごめんな、モンモランシー。で、春奈の具合はどうなんだ！"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ごめんな、モンモランシー。で、春奈の具合はどうなんだ！" timeout 60.0
        assert "ごめんな、モンモランシー。で、春奈の具合はどうなんだ！"
    testcase d_0059:
        description "chapters/2/script-ch2_1.rpy:253 うーん。まだ、環境の変化に馴染めなくて熱が出ちゃったみたい。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "うーん。まだ、環境の変化に馴染めなくて熱が出ちゃったみたい。" timeout 60.0
        assert "うーん。まだ、環境の変化に馴染めなくて熱が出ちゃったみたい。"
    testcase d_0060:
        description "chapters/2/script-ch2_1.rpy:256 昨日、体調が良くなっていたみたいなんで、油断してたわ。しばらく安静にしていたほうがいいわ"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "昨日、体調が良くなっていたみたいなんで、油断してたわ。しばらく安静にしていたほうがいいわね。" timeout 60.0
        assert "昨日、体調が良くなっていたみたいなんで、油断してたわ。しばらく安静にしていたほうがいいわね。"
    testcase d_0061:
        description "chapters/2/script-ch2_1.rpy:259 すみません。ご迷惑をかけて。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "すみません。ご迷惑をかけて。" timeout 60.0
        assert "すみません。ご迷惑をかけて。"
    testcase d_0062:
        description "chapters/2/script-ch2_1.rpy:262 そう思うのなら、早く元気になることね。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "そう思うのなら、早く元気になることね。" timeout 60.0
        assert "そう思うのなら、早く元気になることね。"
    testcase d_0063:
        description "chapters/2/script-ch2_1.rpy:265 はい……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "はい……。" timeout 60.0
        assert "はい……。"
    testcase d_0064:
        description "chapters/2/script-ch2_1.rpy:269 それより、そろそろ授業に行かないといけない時間だわ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "それより、そろそろ授業に行かないといけない時間だわ。" timeout 60.0
        assert "それより、そろそろ授業に行かないといけない時間だわ。"
    testcase d_0065:
        description "chapters/2/script-ch2_1.rpy:272 あら、やだ。早く部屋に戻って準備をしないと。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "あら、やだ。早く部屋に戻って準備をしないと。" timeout 60.0
        assert "あら、やだ。早く部屋に戻って準備をしないと。"
    testcase d_0066:
        description "chapters/2/script-ch2_1.rpy:276 今日はルイズが早起きしたから、まだ余裕あると思ったのに……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "今日はルイズが早起きしたから、まだ余裕あると思ったのに……。" timeout 60.0
        assert "今日はルイズが早起きしたから、まだ余裕あると思ったのに……。"
    testcase d_0067:
        description "chapters/2/script-ch2_1.rpy:280 いいから！さっさと授業に行くわよ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "いいから！さっさと授業に行くわよ。" timeout 60.0
        assert "いいから！さっさと授業に行くわよ。"
    testcase d_0068:
        description "chapters/2/script-ch2_1.rpy:284 ええー？あ、いたた、引っ張るなってだから！それにお前、着替えてないだろ！"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ええー？あ、いたた、引っ張るなってだから！それにお前、着替えてないだろ！" timeout 60.0
        assert "ええー？あ、いたた、引っ張るなってだから！それにお前、着替えてないだろ！"
    testcase d_0069:
        description "chapters/2/script-ch2_1.rpy:288 あ……！！すぐ着替えするから、部屋から出てって！"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "あ……！！すぐ着替えするから、部屋から出てって！" timeout 60.0
        assert "あ……！！すぐ着替えするから、部屋から出てって！"
    testcase d_0070:
        description "chapters/2/script-ch2_1.rpy:292 え？俺が着替えさせるんじゃないの？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "え？俺が着替えさせるんじゃないの？" timeout 60.0
        assert "え？俺が着替えさせるんじゃないの？"
    testcase d_0071:
        description "chapters/2/script-ch2_1.rpy:297 サイトさん……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "サイトさん……。" timeout 60.0
        assert "サイトさん……。"
    testcase d_0072:
        description "chapters/2/script-ch2_1.rpy:303 平賀くん......。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "平賀くん......。" timeout 60.0
        assert "平賀くん......。"
    testcase d_0073:
        description "chapters/2/script-ch2_1.rpy:308 最低ね……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "最低ね……。" timeout 60.0
        assert "最低ね……。"
    testcase d_0074:
        description "chapters/2/script-ch2_1.rpy:313 え……？え……？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "え……？え……？" timeout 60.0
        assert "え……？え……？"
    testcase d_0075:
        description "chapters/2/script-ch2_1.rpy:318 早く部屋から出てって！着替えはシエスタにしてもらうから。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "早く部屋から出てって！着替えはシエスタにしてもらうから。" timeout 60.0
        assert "早く部屋から出てって！着替えはシエスタにしてもらうから。"
    testcase d_0076:
        description "chapters/2/script-ch2_1.rpy:321 はい、分かりました。サイトさん、すみませんがしばらく部屋の外でお待ちいただけませんか？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "はい、分かりました。サイトさん、すみませんがしばらく部屋の外でお待ちいただけませんか？" timeout 60.0
        assert "はい、分かりました。サイトさん、すみませんがしばらく部屋の外でお待ちいただけませんか？"
    testcase d_0077:
        description "chapters/2/script-ch2_1.rpy:324 ぐずぐずしてないで、さっさと出てって！"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ぐずぐずしてないで、さっさと出てって！" timeout 60.0
        assert "ぐずぐずしてないで、さっさと出てって！"
    testcase d_0078:
        description "chapters/2/script-ch2_1.rpy:329 は、はい。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "は、はい。" timeout 60.0
        assert "は、はい。"
    testcase d_0079:
        description "chapters/2/script-ch2_1.rpy:334 まったく、他人の目を気にするなんて、　今日のルイズはどうしちゃったんだ？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "まったく、他人の目を気にするなんて、　今日のルイズはどうしちゃったんだ？" timeout 60.0
        assert "まったく、他人の目を気にするなんて、　今日のルイズはどうしちゃったんだ？"
    testcase d_0080:
        description "chapters/2/script-ch2_1.rpy:339 結局遅刻だったじゃねーかよ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "結局遅刻だったじゃねーかよ。" timeout 60.0
        assert "結局遅刻だったじゃねーかよ。"
    testcase d_0081:
        description "chapters/2/script-ch2_1.rpy:342 もう、サイトが早く部屋から出てくれなかったから遅れたんでしょ？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "もう、サイトが早く部屋から出てくれなかったから遅れたんでしょ？" timeout 60.0
        assert "もう、サイトが早く部屋から出てくれなかったから遅れたんでしょ？"
    testcase d_0082:
        description "chapters/2/script-ch2_1.rpy:346 俺のせいかよ！"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "俺のせいかよ！" timeout 60.0
        assert "俺のせいかよ！"
    testcase d_0083:
        description "chapters/2/script-ch2_1.rpy:350 ミス・ヴァリエール。朝から何事かね？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ミス・ヴァリエール。朝から何事かね？" timeout 60.0
        assert "ミス・ヴァリエール。朝から何事かね？"
    testcase d_0084:
        description "chapters/2/script-ch2_1.rpy:354 え……えぇ！？あ、いえ、その、なんでもありません。ミスタ・コルベール。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "え……えぇ！？あ、いえ、その、なんでもありません。ミスタ・コルベール。" timeout 60.0
        assert "え……えぇ！？あ、いえ、その、なんでもありません。ミスタ・コルベール。"
    testcase d_0085:
        description "chapters/2/script-ch2_1.rpy:357 ふむ。ならばよいのですが、もう授業が始まりますから私語は慎むように。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ふむ。ならばよいのですが、もう授業が始まりますから私語は慎むように。" timeout 60.0
        assert "ふむ。ならばよいのですが、もう授業が始まりますから私語は慎むように。"
    testcase d_0086:
        description "chapters/2/script-ch2_1.rpy:360 はい。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0087:
        description "chapters/2/script-ch2_1.rpy:364 コホン。えー、授業に入る前に、皆に注意しておくことがあります。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "コホン。えー、授業に入る前に、皆に注意しておくことがあります。" timeout 60.0
        assert "コホン。えー、授業に入る前に、皆に注意しておくことがあります。"
    testcase d_0088:
        description "chapters/2/script-ch2_1.rpy:367 最近、爆弾使いについて、耳にした者もいると思うのですが……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "最近、爆弾使いについて、耳にした者もいると思うのですが……。" timeout 60.0
        assert "最近、爆弾使いについて、耳にした者もいると思うのですが……。"
    testcase d_0089:
        description "chapters/2/script-ch2_1.rpy:371 ミスタ・コルベール。あの、トリスタニアで爆弾を使って、破壊活動をしてるってやつでしょ？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ミスタ・コルベール。あの、トリスタニアで爆弾を使って、破壊活動をしてるってやつでしょ？" timeout 60.0
        assert "ミスタ・コルベール。あの、トリスタニアで爆弾を使って、破壊活動をしてるってやつでしょ？"
    testcase d_0090:
        description "chapters/2/script-ch2_1.rpy:375 いかにも……。その爆弾使いの話です。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "いかにも……。その爆弾使いの話です。" timeout 60.0
        assert "いかにも……。その爆弾使いの話です。"
    testcase d_0091:
        description "chapters/2/script-ch2_1.rpy:378 ここ数ヶ月にわたり、トリスタニアでいくつもの建物を爆弾で破壊。いまだに正体がつかめません"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ここ数ヶ月にわたり、トリスタニアでいくつもの建物を爆弾で破壊。いまだに正体がつかめません。" timeout 60.0
        assert "ここ数ヶ月にわたり、トリスタニアでいくつもの建物を爆弾で破壊。いまだに正体がつかめません。"
    testcase d_0092:
        description "chapters/2/script-ch2_1.rpy:381 学院に被害が及ぶことはないと思いますが、トリスタニアに向かう時は十分注意をするようにとの"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "学院に被害が及ぶことはないと思いますが、トリスタニアに向かう時は十分注意をするようにとのお達しが来ています。" timeout 60.0
        assert "学院に被害が及ぶことはないと思いますが、トリスタニアに向かう時は十分注意をするようにとのお達しが来ています。"
    testcase d_0093:
        description "chapters/2/script-ch2_1.rpy:385 間違っても、自分達で捕まえようなどと、無茶をしたりしないように。いいですかな？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "間違っても、自分達で捕まえようなどと、無茶をしたりしないように。いいですかな？" timeout 60.0
        assert "間違っても、自分達で捕まえようなどと、無茶をしたりしないように。いいですかな？"
    testcase d_0094:
        description "chapters/2/script-ch2_1.rpy:389 うわあ、物騒なやつもいたもんだな。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "うわあ、物騒なやつもいたもんだな。" timeout 60.0
        assert "うわあ、物騒なやつもいたもんだな。"
    testcase d_0095:
        description "chapters/2/script-ch2_1.rpy:393 ま、わたし達には関係ないけどね。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ま、わたし達には関係ないけどね。" timeout 60.0
        assert "ま、わたし達には関係ないけどね。"
    testcase d_0096:
        description "chapters/2/script-ch2_1.rpy:396 そうだな……。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "そうだな……。" timeout 60.0
        assert "そうだな……。"
    testcase d_0097:
        description "chapters/2/script-ch2_1.rpy:404 俺達も捕まえに行くか？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "俺達も捕まえに行くか？" timeout 60.0
        assert "俺達も捕まえに行くか？"
    testcase d_0098:
        description "chapters/2/script-ch2_1.rpy:408 あんたねえ、人の話聞いてなさいよ。ミスタ・コルベールが、そういう無茶をしないようにって言"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "あんたねえ、人の話聞いてなさいよ。ミスタ・コルベールが、そういう無茶をしないようにって言ったばかりじゃないの。" timeout 60.0
        assert "あんたねえ、人の話聞いてなさいよ。ミスタ・コルベールが、そういう無茶をしないようにって言ったばかりじゃないの。"
    testcase d_0099:
        description "chapters/2/script-ch2_1.rpy:415 そりゃそうだけど。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "そりゃそうだけど。" timeout 60.0
        assert "そりゃそうだけど。"
    testcase d_0100:
        description "chapters/2/script-ch2_1.rpy:419 だったら、余計なこと言い出さないの。分かった？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "だったら、余計なこと言い出さないの。分かった？" timeout 60.0
        assert "だったら、余計なこと言い出さないの。分かった？"
    testcase d_0101:
        description "chapters/2/script-ch2_1.rpy:423 は、はい。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "は、はい。" timeout 60.0
        assert "は、はい。"
    testcase d_0102:
        description "chapters/2/script-ch2_1.rpy:431 それより、朝食食べたいんだけど。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "それより、朝食食べたいんだけど。" timeout 60.0
        assert "それより、朝食食べたいんだけど。"
    testcase d_0103:
        description "chapters/2/script-ch2_1.rpy:435 な……！"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0104:
        description "chapters/2/script-ch2_1.rpy:439 だって、結局なんだかんだで、起きてから朝食をとる暇なかったじゃん。俺、腹減っちゃってさあ"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "だって、結局なんだかんだで、起きてから朝食をとる暇なかったじゃん。俺、腹減っちゃってさあ。" timeout 60.0
        assert "だって、結局なんだかんだで、起きてから朝食をとる暇なかったじゃん。俺、腹減っちゃってさあ。"
    testcase d_0105:
        description "chapters/2/script-ch2_1.rpy:443 昼食まで、我慢しなさいよ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "昼食まで、我慢しなさいよ。" timeout 60.0
        assert "昼食まで、我慢しなさいよ。"
    testcase d_0106:
        description "chapters/2/script-ch2_1.rpy:447 くうう、俺、なにも悪いことしてないのに飯抜きですか？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "くうう、俺、なにも悪いことしてないのに飯抜きですか？" timeout 60.0
        assert "くうう、俺、なにも悪いことしてないのに飯抜きですか？"
    testcase d_0107:
        description "chapters/2/script-ch2_1.rpy:450 こんなことなら、シエスタに頼んでなにか持ってきてもらえば良かったかなあ。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "こんなことなら、シエスタに頼んでなにか持ってきてもらえば良かったかなあ。" timeout 60.0
        assert "こんなことなら、シエスタに頼んでなにか持ってきてもらえば良かったかなあ。"
    testcase d_0108:
        description "chapters/2/script-ch2_1.rpy:454 ああ、もう。おとなしくしてないと、昼食も抜きだからね！"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "ああ、もう。おとなしくしてないと、昼食も抜きだからね！" timeout 60.0
        assert "ああ、もう。おとなしくしてないと、昼食も抜きだからね！"
    testcase d_0109:
        description "chapters/2/script-ch2_1.rpy:458 は、はい。"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "は、はい。" timeout 60.0
        assert "は、はい。"
    testcase d_0110:
        description "chapters/2/script-ch2_2.rpy:10 さて、それでは授業を始めよう。ええと、前回はどこまで話したのかな。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "さて、それでは授業を始めよう。ええと、前回はどこまで話したのかな。" timeout 60.0
        assert "さて、それでは授業を始めよう。ええと、前回はどこまで話したのかな。"
    testcase d_0111:
        description "chapters/2/script-ch2_2.rpy:14 ああそうだ、４つの属性についての概論の復習について……だったね。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "ああそうだ、４つの属性についての概論の復習について……だったね。" timeout 60.0
        assert "ああそうだ、４つの属性についての概論の復習について……だったね。"
    testcase d_0112:
        description "chapters/2/script-ch2_2.rpy:16 では今日は、それぞれの属性について、もう少し詳しく説明しよう。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "では今日は、それぞれの属性について、もう少し詳しく説明しよう。" timeout 60.0
        assert "では今日は、それぞれの属性について、もう少し詳しく説明しよう。"
    testcase d_0113:
        description "chapters/2/script-ch2_2.rpy:18 きみ達も、自分の属性については経験からそれなりに知っていることだろうが、それぞれの属性を"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "きみ達も、自分の属性については経験からそれなりに知っていることだろうが、それぞれの属性をきちんと把握することは重要です。" timeout 60.0
        assert "きみ達も、自分の属性については経験からそれなりに知っていることだろうが、それぞれの属性をきちんと把握することは重要です。"
    testcase d_0114:
        description "chapters/2/script-ch2_2.rpy:22 さすがに、みんな熱心に授業を受けてるなあ。遊んでる奴は見かけないぞ。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "さすがに、みんな熱心に授業を受けてるなあ。遊んでる奴は見かけないぞ。" timeout 60.0
        assert "さすがに、みんな熱心に授業を受けてるなあ。遊んでる奴は見かけないぞ。"
    testcase d_0115:
        description "chapters/2/script-ch2_2.rpy:24 （でも、俺にとっては退屈な授業なんだよなあ。　聞いたからって、魔法が使えるようになる　わ"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "（でも、俺にとっては退屈な授業なんだよなあ。　聞いたからって、魔法が使えるようになる　わけじゃないし）" timeout 60.0
        assert "（でも、俺にとっては退屈な授業なんだよなあ。　聞いたからって、魔法が使えるようになる　わけじゃないし）"
    testcase d_0116:
        description "chapters/2/script-ch2_2.rpy:25 （そういえば、春奈の容態って　どうなんだろう？）"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "（そういえば、春奈の容態って　どうなんだろう？）" timeout 60.0
        assert "（そういえば、春奈の容態って　どうなんだろう？）"
    testcase d_0117:
        description "chapters/2/script-ch2_2.rpy:26 （彼女の面倒はシエスタに任せてきちゃったけど、　シエスタだって仕事に行ってる間は　様子を"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "（彼女の面倒はシエスタに任せてきちゃったけど、　シエスタだって仕事に行ってる間は　様子を見れてないわけだし……）" timeout 60.0
        assert "（彼女の面倒はシエスタに任せてきちゃったけど、　シエスタだって仕事に行ってる間は　様子を見れてないわけだし……）"
    testcase d_0118:
        description "chapters/2/script-ch2_2.rpy:27 （うーん……）"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "（うーん……）" timeout 60.0
        assert "（うーん……）"
    testcase d_0119:
        description "chapters/2/script-ch2_2.rpy:33 （よし、そうと決めたら、さっそく……）"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "（よし、そうと決めたら、さっそく……）" timeout 60.0
        assert "（よし、そうと決めたら、さっそく……）"
    testcase d_0120:
        description "chapters/2/script-ch2_2.rpy:37 ん？なに、どうしたの。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "ん？なに、どうしたの。" timeout 60.0
        assert "ん？なに、どうしたの。"
    testcase d_0121:
        description "chapters/2/script-ch2_2.rpy:41 いやその、悪いんだけどさ、俺、ちょっと授業を抜けるわ。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "いやその、悪いんだけどさ、俺、ちょっと授業を抜けるわ。" timeout 60.0
        assert "いやその、悪いんだけどさ、俺、ちょっと授業を抜けるわ。"
    testcase d_0122:
        description "chapters/2/script-ch2_2.rpy:45 ちょっと、なに言ってるのよ。使い魔がご主人様の授業を抜け出すなんて、許されると思ってるわ"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "ちょっと、なに言ってるのよ。使い魔がご主人様の授業を抜け出すなんて、許されると思ってるわけ？" timeout 60.0
        assert "ちょっと、なに言ってるのよ。使い魔がご主人様の授業を抜け出すなんて、許されると思ってるわけ？"
    testcase d_0123:
        description "chapters/2/script-ch2_2.rpy:51 いいじゃん。良く見れば出席してない使い魔だっているんだし。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "いいじゃん。良く見れば出席してない使い魔だっているんだし。" timeout 60.0
        assert "いいじゃん。良く見れば出席してない使い魔だっているんだし。"
    testcase d_0124:
        description "chapters/2/script-ch2_2.rpy:55 それは教室に入れない使い魔の場合でしょ。あんたは人間なんだから、黙ってそこにいなさい。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "それは教室に入れない使い魔の場合でしょ。あんたは人間なんだから、黙ってそこにいなさい。" timeout 60.0
        assert "それは教室に入れない使い魔の場合でしょ。あんたは人間なんだから、黙ってそこにいなさい。"
    testcase d_0125:
        description "chapters/2/script-ch2_2.rpy:59 はーい。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "はーい。" timeout 60.0
        assert "はーい。"
    testcase d_0126:
        description "chapters/2/script-ch2_2.rpy:62 （とは言ったものの、やっぱり心配だし。　春奈のところに行ってみるか……）"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "（とは言ったものの、やっぱり心配だし。　春奈のところに行ってみるか……）" timeout 60.0
        assert "（とは言ったものの、やっぱり心配だし。　春奈のところに行ってみるか……）"
    testcase d_0127:
        description "chapters/2/script-ch2_2.rpy:68 （シエスタに任せるって決めてるわけだし、　ここはおとなしく授業を聞いていよう）"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "（シエスタに任せるって決めてるわけだし、　ここはおとなしく授業を聞いていよう）" timeout 60.0
        assert "（シエスタに任せるって決めてるわけだし、　ここはおとなしく授業を聞いていよう）"
    testcase d_0128:
        description "chapters/2/script-ch2_2.rpy:74 ……。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0129:
        description "chapters/2/script-ch2_2.rpy:78 そう、往々にしてやってしまうのが、言葉が持つイメージにとらわれ、属性の持つ多様性を自ら狭"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "そう、往々にしてやってしまうのが、言葉が持つイメージにとらわれ、属性の持つ多様性を自ら狭める行為であり……。" timeout 60.0
        assert "そう、往々にしてやってしまうのが、言葉が持つイメージにとらわれ、属性の持つ多様性を自ら狭める行為であり……。"
    testcase d_0130:
        description "chapters/2/script-ch2_2.rpy:81 （駄目だ、やっぱり全然分からん。　魔法が使えないと、どうにも興味が出ないな）"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "（駄目だ、やっぱり全然分からん。　魔法が使えないと、どうにも興味が出ないな）" timeout 60.0
        assert "（駄目だ、やっぱり全然分からん。　魔法が使えないと、どうにも興味が出ないな）"
    testcase d_0131:
        description "chapters/2/script-ch2_2.rpy:84 （やっぱり心配だし。　春奈のところに行ってみるか……）"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "（やっぱり心配だし。　春奈のところに行ってみるか……）" timeout 60.0
        assert "（やっぱり心配だし。　春奈のところに行ってみるか……）"
    testcase d_0132:
        description "chapters/2/script-ch2_2.rpy:90 （春奈の体調が心配だけど、　シエスタに任せるって決めたし、　授業を抜け出すのは駄目だよな"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "（春奈の体調が心配だけど、　シエスタに任せるって決めたし、　授業を抜け出すのは駄目だよな……）" timeout 60.0
        assert "（春奈の体調が心配だけど、　シエスタに任せるって決めたし、　授業を抜け出すのは駄目だよな……）"
    testcase d_0133:
        description "chapters/2/script-ch2_2.rpy:94 うーん、うーん……。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "うーん、うーん……。" timeout 60.0
        assert "うーん、うーん……。"
    testcase d_0134:
        description "chapters/2/script-ch2_2.rpy:98 ちょっと、どうしたの？さっきからうなってばっかりで……。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "ちょっと、どうしたの？さっきからうなってばっかりで……。" timeout 60.0
        assert "ちょっと、どうしたの？さっきからうなってばっかりで……。"
    testcase d_0135:
        description "chapters/2/script-ch2_2.rpy:101 いやその、悪いんだけどさ、俺、ちょっと授業を抜けるわ。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "いやその、悪いんだけどさ、俺、ちょっと授業を抜けるわ。" timeout 60.0
        assert "いやその、悪いんだけどさ、俺、ちょっと授業を抜けるわ。"
    testcase d_0136:
        description "chapters/2/script-ch2_2.rpy:105 ちょっと、なに言ってるのよ。使い魔がご主人様の授業を抜け出すなんて、許されると思ってるわ"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "ちょっと、なに言ってるのよ。使い魔がご主人様の授業を抜け出すなんて、許されると思ってるわけ？" timeout 60.0
        assert "ちょっと、なに言ってるのよ。使い魔がご主人様の授業を抜け出すなんて、許されると思ってるわけ？"
    testcase d_0137:
        description "chapters/2/script-ch2_2.rpy:108 いいじゃん。良く見れば出席してない使い魔だっているんだし。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "いいじゃん。良く見れば出席してない使い魔だっているんだし。" timeout 60.0
        assert "いいじゃん。良く見れば出席してない使い魔だっているんだし。"
    testcase d_0138:
        description "chapters/2/script-ch2_2.rpy:112 それは教室に入れない使い魔の場合でしょ。あんたは人間なんだから、黙ってそこにいなさい。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "それは教室に入れない使い魔の場合でしょ。あんたは人間なんだから、黙ってそこにいなさい。" timeout 60.0
        assert "それは教室に入れない使い魔の場合でしょ。あんたは人間なんだから、黙ってそこにいなさい。"
    testcase d_0139:
        description "chapters/2/script-ch2_2.rpy:116 はーい。"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "はーい。" timeout 60.0
        assert "はーい。"
    testcase d_0140:
        description "chapters/2/script-ch2_2.rpy:119 （とは言ったものの、やっぱり心配だし。　春奈のところに行ってみるか……）"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until "（とは言ったものの、やっぱり心配だし。　春奈のところに行ってみるか……）" timeout 60.0
        assert "（とは言ったものの、やっぱり心配だし。　春奈のところに行ってみるか……）"
    testcase d_0141:
        description "chapters/2/script-ch2_2.rpy:128 じゃ、そういうことで、後よろしく。"
        $ qa_reset_state()
        run Jump("hallway_ch2_2")
        advance until "じゃ、そういうことで、後よろしく。" timeout 60.0
        assert "じゃ、そういうことで、後よろしく。"
    testcase d_0142:
        description "chapters/2/script-ch2_2.rpy:136 よろしくじゃないわよ。あ、こら！"
        $ qa_reset_state()
        run Jump("hallway_ch2_2")
        advance until "よろしくじゃないわよ。あ、こら！" timeout 60.0
        assert "よろしくじゃないわよ。あ、こら！"
    testcase d_0143:
        description "chapters/2/script-ch2_2.rpy:138 ん？どうかしたかね、ミス・ヴァリエール？"
        $ qa_reset_state()
        run Jump("hallway_ch2_2")
        advance until "ん？どうかしたかね、ミス・ヴァリエール？" timeout 60.0
        assert "ん？どうかしたかね、ミス・ヴァリエール？"
    testcase d_0144:
        description "chapters/2/script-ch2_2.rpy:140 あ、いえ、なんでもありません。ちょ、ちょっとバカの使い魔がトイレとか申しまして、おほほほ"
        $ qa_reset_state()
        run Jump("hallway_ch2_2")
        advance until "あ、いえ、なんでもありません。ちょ、ちょっとバカの使い魔がトイレとか申しまして、おほほほほ。" timeout 60.0
        assert "あ、いえ、なんでもありません。ちょ、ちょっとバカの使い魔がトイレとか申しまして、おほほほほ。"
    testcase d_0145:
        description "chapters/2/script-ch2_2.rpy:146 （こりゃ、帰った後、　相当怒られそうだな……）"
        $ qa_reset_state()
        run Jump("hallway_ch2_2")
        advance until "（こりゃ、帰った後、　相当怒られそうだな……）" timeout 60.0
        assert "（こりゃ、帰った後、　相当怒られそうだな……）"
    testcase d_0146:
        description "chapters/2/script-ch2_2.rpy:158 春奈？俺、才人だけど……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "春奈？俺、才人だけど……。" timeout 60.0
        assert "春奈？俺、才人だけど……。"
    testcase d_0147:
        description "chapters/2/script-ch2_2.rpy:160 あ、平賀くん！？ちょ、ちょっと待って。今、鍵を開けるね。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "あ、平賀くん！？ちょ、ちょっと待って。今、鍵を開けるね。" timeout 60.0
        assert "あ、平賀くん！？ちょ、ちょっと待って。今、鍵を開けるね。"
    testcase d_0148:
        description "chapters/2/script-ch2_2.rpy:167 ど、どうしたの？授業中じゃなかったの？"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "ど、どうしたの？授業中じゃなかったの？" timeout 60.0
        assert "ど、どうしたの？授業中じゃなかったの？"
    testcase d_0149:
        description "chapters/2/script-ch2_2.rpy:171 ちょっと様子を見に来たんだけど……。大丈夫か？まだ顔が赤いぞ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "ちょっと様子を見に来たんだけど……。大丈夫か？まだ顔が赤いぞ。" timeout 60.0
        assert "ちょっと様子を見に来たんだけど……。大丈夫か？まだ顔が赤いぞ。"
    testcase d_0150:
        description "chapters/2/script-ch2_2.rpy:173 あ、あー……うん。ごめんなさい。まだ、具合が悪いみたい。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "あ、あー……うん。ごめんなさい。まだ、具合が悪いみたい。" timeout 60.0
        assert "あ、あー……うん。ごめんなさい。まだ、具合が悪いみたい。"
    testcase d_0151:
        description "chapters/2/script-ch2_2.rpy:175 そりゃまずいよ、ちゃんと寝てなきゃ。って、俺が起こしちまったんだよな。ごめんな。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "そりゃまずいよ、ちゃんと寝てなきゃ。って、俺が起こしちまったんだよな。ごめんな。" timeout 60.0
        assert "そりゃまずいよ、ちゃんと寝てなきゃ。って、俺が起こしちまったんだよな。ごめんな。"
    testcase d_0152:
        description "chapters/2/script-ch2_2.rpy:177 あ、ううん。そんなことないよ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "あ、ううん。そんなことないよ。" timeout 60.0
        assert "あ、ううん。そんなことないよ。"
    testcase d_0153:
        description "chapters/2/script-ch2_2.rpy:179 いいからベッドに戻って。おとなしく寝てなきゃ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "いいからベッドに戻って。おとなしく寝てなきゃ。" timeout 60.0
        assert "いいからベッドに戻って。おとなしく寝てなきゃ。"
    testcase d_0154:
        description "chapters/2/script-ch2_2.rpy:181 う、うん。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "う、うん。" timeout 60.0
        assert "う、うん。"
    testcase d_0155:
        description "chapters/2/script-ch2_2.rpy:187 え、と……水は洗面器にあるな。タオル、タオル……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "え、と……水は洗面器にあるな。タオル、タオル……。" timeout 60.0
        assert "え、と……水は洗面器にあるな。タオル、タオル……。"
    testcase d_0156:
        description "chapters/2/script-ch2_2.rpy:188 ……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0157:
        description "chapters/2/script-ch2_2.rpy:190 ほら、タオルで額を冷やせば少しは楽か？"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "ほら、タオルで額を冷やせば少しは楽か？" timeout 60.0
        assert "ほら、タオルで額を冷やせば少しは楽か？"
    testcase d_0158:
        description "chapters/2/script-ch2_2.rpy:194 うん……ありがとう、平賀くん。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "うん……ありがとう、平賀くん。" timeout 60.0
        assert "うん……ありがとう、平賀くん。"
    testcase d_0159:
        description "chapters/2/script-ch2_2.rpy:196 なあに。これくらいしかできないけどな。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "なあに。これくらいしかできないけどな。" timeout 60.0
        assert "なあに。これくらいしかできないけどな。"
    testcase d_0160:
        description "chapters/2/script-ch2_2.rpy:200 ねぇ、平賀くん……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "ねぇ、平賀くん……。" timeout 60.0
        assert "ねぇ、平賀くん……。"
    testcase d_0161:
        description "chapters/2/script-ch2_2.rpy:202 な……！"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0162:
        description "chapters/2/script-ch2_2.rpy:204 平賀くんが、使い魔って本当なの？あのドラゴンみたいな魔物と同じ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "平賀くんが、使い魔って本当なの？あのドラゴンみたいな魔物と同じ。" timeout 60.0
        assert "平賀くんが、使い魔って本当なの？あのドラゴンみたいな魔物と同じ。"
    testcase d_0163:
        description "chapters/2/script-ch2_2.rpy:206 んー。まあ、そのへんについては話せば長くなるけど、今はルイズの使い魔なんだ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "んー。まあ、そのへんについては話せば長くなるけど、今はルイズの使い魔なんだ。" timeout 60.0
        assert "んー。まあ、そのへんについては話せば長くなるけど、今はルイズの使い魔なんだ。"
    testcase d_0164:
        description "chapters/2/script-ch2_2.rpy:208 まぁ、使い魔とは言っても、洗濯したり、掃除したり……、まぁ、メイドさんみたいなもんかな？"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "まぁ、使い魔とは言っても、洗濯したり、掃除したり……、まぁ、メイドさんみたいなもんかな？" timeout 60.0
        assert "まぁ、使い魔とは言っても、洗濯したり、掃除したり……、まぁ、メイドさんみたいなもんかな？"
    testcase d_0165:
        description "chapters/2/script-ch2_2.rpy:210 ルイズさんの……メイド？"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "ルイズさんの……メイド？" timeout 60.0
        assert "ルイズさんの……メイド？"
    testcase d_0166:
        description "chapters/2/script-ch2_2.rpy:212 い、いや……。た、たまには剣で戦ったりもしてるぞ。本当にたまに……だけど。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "い、いや……。た、たまには剣で戦ったりもしてるぞ。本当にたまに……だけど。" timeout 60.0
        assert "い、いや……。た、たまには剣で戦ったりもしてるぞ。本当にたまに……だけど。"
    testcase d_0167:
        description "chapters/2/script-ch2_2.rpy:214 戦い……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "戦い……。" timeout 60.0
        assert "戦い……。"
    testcase d_0168:
        description "chapters/2/script-ch2_2.rpy:216 危険なことは何度かあったけど……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "危険なことは何度かあったけど……。" timeout 60.0
        assert "危険なことは何度かあったけど……。"
    testcase d_0169:
        description "chapters/2/script-ch2_2.rpy:218 それでも、この見ず知らずの世界で、俺を養ってくれてるんだから、ま、俺のご主人様には間違い"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "それでも、この見ず知らずの世界で、俺を養ってくれてるんだから、ま、俺のご主人様には間違いないよな。" timeout 60.0
        assert "それでも、この見ず知らずの世界で、俺を養ってくれてるんだから、ま、俺のご主人様には間違いないよな。"
    testcase d_0170:
        description "chapters/2/script-ch2_2.rpy:220 ねぇ……平賀くん。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "ねぇ……平賀くん。" timeout 60.0
        assert "ねぇ……平賀くん。"
    testcase d_0171:
        description "chapters/2/script-ch2_2.rpy:222 な……！"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0172:
        description "chapters/2/script-ch2_2.rpy:226 変な話をするけどいいかな？"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "変な話をするけどいいかな？" timeout 60.0
        assert "変な話をするけどいいかな？"
    testcase d_0173:
        description "chapters/2/script-ch2_2.rpy:228 変な話？まぁ、いいけど……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "変な話？まぁ、いいけど……。" timeout 60.0
        assert "変な話？まぁ、いいけど……。"
    testcase d_0174:
        description "chapters/2/script-ch2_2.rpy:230 平賀くんって、こっちの世界では、女の子に囲まれてずいぶんと楽しそうだね。ちょっと……寂し"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "平賀くんって、こっちの世界では、女の子に囲まれてずいぶんと楽しそうだね。ちょっと……寂しいな。" timeout 60.0
        assert "平賀くんって、こっちの世界では、女の子に囲まれてずいぶんと楽しそうだね。ちょっと……寂しいな。"
    testcase d_0175:
        description "chapters/2/script-ch2_2.rpy:232 いいっ！？"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0176:
        description "chapters/2/script-ch2_2.rpy:234 いや、別に、そんなに楽しいことなんて、全然ないってば。ホントデスヨ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "いや、別に、そんなに楽しいことなんて、全然ないってば。ホントデスヨ。" timeout 60.0
        assert "いや、別に、そんなに楽しいことなんて、全然ないってば。ホントデスヨ。"
    testcase d_0177:
        description "chapters/2/script-ch2_2.rpy:238 そうなんですか?"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "そうなんですか?" timeout 60.0
        assert "そうなんですか?"
    testcase d_0178:
        description "chapters/2/script-ch2_2.rpy:240 ルイズさんとはまんざらでもなさそうだし、あのシエスタさんともずいぶん仲良さそうだったけど"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "ルイズさんとはまんざらでもなさそうだし、あのシエスタさんともずいぶん仲良さそうだったけど。" timeout 60.0
        assert "ルイズさんとはまんざらでもなさそうだし、あのシエスタさんともずいぶん仲良さそうだったけど。"
    testcase d_0179:
        description "chapters/2/script-ch2_2.rpy:242 なんか、平賀くんってこの世界の人になっちゃうのかなぁって寂しくなっちゃった。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "なんか、平賀くんってこの世界の人になっちゃうのかなぁって寂しくなっちゃった。" timeout 60.0
        assert "なんか、平賀くんってこの世界の人になっちゃうのかなぁって寂しくなっちゃった。"
    testcase d_0180:
        description "chapters/2/script-ch2_2.rpy:244 そ、そんなことないって。たまたま。そう、たまたまそう見えるだけ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "そ、そんなことないって。たまたま。そう、たまたまそう見えるだけ。" timeout 60.0
        assert "そ、そんなことないって。たまたま。そう、たまたまそう見えるだけ。"
    testcase d_0181:
        description "chapters/2/script-ch2_2.rpy:246 ふうん、そうなの？"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "ふうん、そうなの？" timeout 60.0
        assert "ふうん、そうなの？"
    testcase d_0182:
        description "chapters/2/script-ch2_2.rpy:252 失礼します。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "失礼します。" timeout 60.0
        assert "失礼します。"
    testcase d_0183:
        description "chapters/2/script-ch2_2.rpy:258 ハルナさん、お加減はどうですか？って、な……なんでサイトさんがここにいらっしゃるんですか"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "ハルナさん、お加減はどうですか？って、な……なんでサイトさんがここにいらっしゃるんですかあっ？" timeout 60.0
        assert "ハルナさん、お加減はどうですか？って、な……なんでサイトさんがここにいらっしゃるんですかあっ？"
    testcase d_0184:
        description "chapters/2/script-ch2_2.rpy:262 はっ、まさか、わたしやミス・ヴァリエールのいない隙に夜這いを敢行！？"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "はっ、まさか、わたしやミス・ヴァリエールのいない隙に夜這いを敢行！？" timeout 60.0
        assert "はっ、まさか、わたしやミス・ヴァリエールのいない隙に夜這いを敢行！？"
    testcase d_0185:
        description "chapters/2/script-ch2_2.rpy:266 いや、そんなことしてないから！それに、まだ夜じゃないし……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "いや、そんなことしてないから！それに、まだ夜じゃないし……。" timeout 60.0
        assert "いや、そんなことしてないから！それに、まだ夜じゃないし……。"
    testcase d_0186:
        description "chapters/2/script-ch2_2.rpy:270 そう、そうよ……これは悪い夢……もしくは幻。ただの悪夢、そうよ！そうに決まってるわ！"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "そう、そうよ……これは悪い夢……もしくは幻。ただの悪夢、そうよ！そうに決まってるわ！" timeout 60.0
        assert "そう、そうよ……これは悪い夢……もしくは幻。ただの悪夢、そうよ！そうに決まってるわ！"
    testcase d_0187:
        description "chapters/2/script-ch2_2.rpy:272 いやあ、その……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "いやあ、その……。" timeout 60.0
        assert "いやあ、その……。"
    testcase d_0188:
        description "chapters/2/script-ch2_2.rpy:279 春奈の様子が気になってさ……。それで、ついふらふらーっと。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "春奈の様子が気になってさ……。それで、ついふらふらーっと。" timeout 60.0
        assert "春奈の様子が気になってさ……。それで、ついふらふらーっと。"
    testcase d_0189:
        description "chapters/2/script-ch2_2.rpy:283 ふうん……そうなんですか。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "ふうん……そうなんですか。" timeout 60.0
        assert "ふうん……そうなんですか。"
    testcase d_0190:
        description "chapters/2/script-ch2_2.rpy:291 ……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0191:
        description "chapters/2/script-ch2_2.rpy:297 授業を抜け出して、２人きり……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "授業を抜け出して、２人きり……。" timeout 60.0
        assert "授業を抜け出して、２人きり……。"
    testcase d_0192:
        description "chapters/2/script-ch2_2.rpy:299 いや、あの、シエスタ？"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "いや、あの、シエスタ？" timeout 60.0
        assert "いや、あの、シエスタ？"
    testcase d_0193:
        description "chapters/2/script-ch2_2.rpy:303 あの、平賀くんは、私のことを心配して来てくれたんです。なにもいけないことは……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "あの、平賀くんは、私のことを心配して来てくれたんです。なにもいけないことは……。" timeout 60.0
        assert "あの、平賀くんは、私のことを心配して来てくれたんです。なにもいけないことは……。"
    testcase d_0194:
        description "chapters/2/script-ch2_2.rpy:307 ２人きり……。誰も見てない部屋で、２人きり……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "２人きり……。誰も見てない部屋で、２人きり……。" timeout 60.0
        assert "２人きり……。誰も見てない部屋で、２人きり……。"
    testcase d_0195:
        description "chapters/2/script-ch2_2.rpy:311 シエスタ？あの俺、本当にやましいことはしてないって？証人もいるし。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "シエスタ？あの俺、本当にやましいことはしてないって？証人もいるし。" timeout 60.0
        assert "シエスタ？あの俺、本当にやましいことはしてないって？証人もいるし。"
    testcase d_0196:
        description "chapters/2/script-ch2_2.rpy:315 証人？誰ですか？ハルナさん……とか言いませんよね？"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "証人？誰ですか？ハルナさん……とか言いませんよね？" timeout 60.0
        assert "証人？誰ですか？ハルナさん……とか言いませんよね？"
    testcase d_0197:
        description "chapters/2/script-ch2_2.rpy:319 いや、こいつ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "いや、こいつ。" timeout 60.0
        assert "いや、こいつ。"
    testcase d_0198:
        description "chapters/2/script-ch2_2.rpy:327 忘れ物をしたんで、取りに来た。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "忘れ物をしたんで、取りに来た。" timeout 60.0
        assert "忘れ物をしたんで、取りに来た。"
    testcase d_0199:
        description "chapters/2/script-ch2_2.rpy:331 忘れ物？ミス・ヴァリエールがなにか忘れたんですか？"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "忘れ物？ミス・ヴァリエールがなにか忘れたんですか？" timeout 60.0
        assert "忘れ物？ミス・ヴァリエールがなにか忘れたんですか？"
    testcase d_0200:
        description "chapters/2/script-ch2_2.rpy:333 あ、いや、俺が忘れたんだよ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "あ、いや、俺が忘れたんだよ。" timeout 60.0
        assert "あ、いや、俺が忘れたんだよ。"
    testcase d_0201:
        description "chapters/2/script-ch2_2.rpy:335 サイトさんが、ですか？一体、何を？"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "サイトさんが、ですか？一体、何を？" timeout 60.0
        assert "サイトさんが、ですか？一体、何を？"
    testcase d_0202:
        description "chapters/2/script-ch2_2.rpy:339 えーと……こいつ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until "えーと……こいつ。" timeout 60.0
        assert "えーと……こいつ。"
    testcase d_0203:
        description "chapters/2/script-ch2_2.rpy:348 おいおいおい、いきなり俺に振るのかよ！"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "おいおいおい、いきなり俺に振るのかよ！" timeout 60.0
        assert "おいおいおい、いきなり俺に振るのかよ！"
    testcase d_0204:
        description "chapters/2/script-ch2_2.rpy:351 なあ、デルフリンガー。俺、ただ部屋に戻って来て、春奈と話してただけだよな？"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "なあ、デルフリンガー。俺、ただ部屋に戻って来て、春奈と話してただけだよな？" timeout 60.0
        assert "なあ、デルフリンガー。俺、ただ部屋に戻って来て、春奈と話してただけだよな？"
    testcase d_0205:
        description "chapters/2/script-ch2_2.rpy:355 安心しな、相棒はホントに話してただけさ。別にやましいことなんてしちゃいねぇ。"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "安心しな、相棒はホントに話してただけさ。別にやましいことなんてしちゃいねぇ。" timeout 60.0
        assert "安心しな、相棒はホントに話してただけさ。別にやましいことなんてしちゃいねぇ。"
    testcase d_0206:
        description "chapters/2/script-ch2_2.rpy:359 そうなんですか。安心しました……。"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "そうなんですか。安心しました……。" timeout 60.0
        assert "そうなんですか。安心しました……。"
    testcase d_0207:
        description "chapters/2/script-ch2_2.rpy:361 ホント、ホント。せっかく部屋に２人きり、しかも片方はベッドで寝てるんだ。"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "ホント、ホント。せっかく部屋に２人きり、しかも片方はベッドで寝てるんだ。" timeout 60.0
        assert "ホント、ホント。せっかく部屋に２人きり、しかも片方はベッドで寝てるんだ。"
    testcase d_0208:
        description "chapters/2/script-ch2_2.rpy:365 ちっとはその気になりそうなもんだけど……。まったく、甲斐性がねえなぁ、相棒。"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "ちっとはその気になりそうなもんだけど……。まったく、甲斐性がねえなぁ、相棒。" timeout 60.0
        assert "ちっとはその気になりそうなもんだけど……。まったく、甲斐性がねえなぁ、相棒。"
    testcase d_0209:
        description "chapters/2/script-ch2_2.rpy:369 甲斐性がないは余計だ。……とにかく、そういうことなんだ。分かってくれた？"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "甲斐性がないは余計だ。……とにかく、そういうことなんだ。分かってくれた？" timeout 60.0
        assert "甲斐性がないは余計だ。……とにかく、そういうことなんだ。分かってくれた？"
    testcase d_0210:
        description "chapters/2/script-ch2_2.rpy:373 はい。疑ったりして、すみませんでした。"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "はい。疑ったりして、すみませんでした。" timeout 60.0
        assert "はい。疑ったりして、すみませんでした。"
    testcase d_0211:
        description "chapters/2/script-ch2_2.rpy:377 あっいやいや、分かってくれれば。"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "あっいやいや、分かってくれれば。" timeout 60.0
        assert "あっいやいや、分かってくれれば。"
    testcase d_0212:
        description "chapters/2/script-ch2_2.rpy:381 でも、早く授業に戻らないと、ミス・ヴァリエールがお怒りになりますよ？"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "でも、早く授業に戻らないと、ミス・ヴァリエールがお怒りになりますよ？" timeout 60.0
        assert "でも、早く授業に戻らないと、ミス・ヴァリエールがお怒りになりますよ？"
    testcase d_0213:
        description "chapters/2/script-ch2_2.rpy:385 う。た、確かに。"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "う。た、確かに。" timeout 60.0
        assert "う。た、確かに。"
    testcase d_0214:
        description "chapters/2/script-ch2_2.rpy:387 ハルナさんはわたしが見ておきますので、サイトさんは、授業にお戻りください。"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "ハルナさんはわたしが見ておきますので、サイトさんは、授業にお戻りください。" timeout 60.0
        assert "ハルナさんはわたしが見ておきますので、サイトさんは、授業にお戻りください。"
    testcase d_0215:
        description "chapters/2/script-ch2_2.rpy:391 そ、そうだな。じゃ、そろそろ行くな。"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "そ、そうだな。じゃ、そろそろ行くな。" timeout 60.0
        assert "そ、そうだな。じゃ、そろそろ行くな。"
    testcase d_0216:
        description "chapters/2/script-ch2_2.rpy:395 平賀くん、ありがとう。"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "平賀くん、ありがとう。" timeout 60.0
        assert "平賀くん、ありがとう。"
    testcase d_0217:
        description "chapters/2/script-ch2_2.rpy:397 どうってことないって。それじゃ、シエスタよろしくな！"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "どうってことないって。それじゃ、シエスタよろしくな！" timeout 60.0
        assert "どうってことないって。それじゃ、シエスタよろしくな！"
    testcase d_0218:
        description "chapters/2/script-ch2_2.rpy:401 はい、サイトさん。"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "はい、サイトさん。" timeout 60.0
        assert "はい、サイトさん。"
    testcase d_0219:
        description "chapters/2/script-ch2_2.rpy:407 （相当時間かけちまったな。　こりゃ、飯抜きだけじゃすまないかもな）"
        $ qa_reset_state()
        run Jump("derf_ch2_2")
        advance until "（相当時間かけちまったな。　こりゃ、飯抜きだけじゃすまないかもな）" timeout 60.0
        assert "（相当時間かけちまったな。　こりゃ、飯抜きだけじゃすまないかもな）"
    testcase d_0220:
        description "chapters/2/script-ch2_2.rpy:417 （どうやら、コルベール先生の授業は　まだ続いてるみたいだな。　こっそり入るか……）"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "（どうやら、コルベール先生の授業は　まだ続いてるみたいだな。　こっそり入るか……）" timeout 60.0
        assert "（どうやら、コルベール先生の授業は　まだ続いてるみたいだな。　こっそり入るか……）"
    testcase d_0221:
        description "chapters/2/script-ch2_2.rpy:418 （こっそり……。　こっそり……と）"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "（こっそり……。　こっそり……と）" timeout 60.0
        assert "（こっそり……。　こっそり……と）"
    testcase d_0222:
        description "chapters/2/script-ch2_2.rpy:422 あら、ずいぶんお早いお戻りね！"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "あら、ずいぶんお早いお戻りね！" timeout 60.0
        assert "あら、ずいぶんお早いお戻りね！"
    testcase d_0223:
        description "chapters/2/script-ch2_2.rpy:424 ……あ、うん。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "……あ、うん。" timeout 60.0
        assert "……あ、うん。"
    testcase d_0224:
        description "chapters/2/script-ch2_2.rpy:426 いったい何の用事で出かけたのかしら？"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "いったい何の用事で出かけたのかしら？" timeout 60.0
        assert "いったい何の用事で出かけたのかしら？"
    testcase d_0225:
        description "chapters/2/script-ch2_2.rpy:430 ご主人様を置いて、勝手に授業を抜け出したからには、さぞかし重要な用件なんでしょうね？"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "ご主人様を置いて、勝手に授業を抜け出したからには、さぞかし重要な用件なんでしょうね？" timeout 60.0
        assert "ご主人様を置いて、勝手に授業を抜け出したからには、さぞかし重要な用件なんでしょうね？"
    testcase d_0226:
        description "chapters/2/script-ch2_2.rpy:432 あはは、それは……、"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "あはは、それは……、" timeout 60.0
        assert "あはは、それは……、"
    testcase d_0227:
        description "chapters/2/script-ch2_2.rpy:440 春奈の様子を見に行ってたんだ。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "春奈の様子を見に行ってたんだ。" timeout 60.0
        assert "春奈の様子を見に行ってたんだ。"
    testcase d_0228:
        description "chapters/2/script-ch2_2.rpy:444 ……はい？"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "……はい？" timeout 60.0
        assert "……はい？"
    testcase d_0229:
        description "chapters/2/script-ch2_2.rpy:451 体調を崩して１人で寝てるのって、辛いもんだろ？"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "体調を崩して１人で寝てるのって、辛いもんだろ？" timeout 60.0
        assert "体調を崩して１人で寝てるのって、辛いもんだろ？"
    testcase d_0230:
        description "chapters/2/script-ch2_2.rpy:453 まあ、俺じゃ看病なんてろくにできないけど、そばにいて安心させることくらいはできるかなーっ"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "まあ、俺じゃ看病なんてろくにできないけど、そばにいて安心させることくらいはできるかなーって思って。" timeout 60.0
        assert "まあ、俺じゃ看病なんてろくにできないけど、そばにいて安心させることくらいはできるかなーって思って。"
    testcase d_0231:
        description "chapters/2/script-ch2_2.rpy:455 ふうん……。そんなに心配だったの。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "ふうん……。そんなに心配だったの。" timeout 60.0
        assert "ふうん……。そんなに心配だったの。"
    testcase d_0232:
        description "chapters/2/script-ch2_2.rpy:459 ま、ちょっと話をしたあたりで、シエスタも様子を見に来てくれたんで、俺はいいかなーって戻っ"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "ま、ちょっと話をしたあたりで、シエスタも様子を見に来てくれたんで、俺はいいかなーって戻ってきたんだ。" timeout 60.0
        assert "ま、ちょっと話をしたあたりで、シエスタも様子を見に来てくれたんで、俺はいいかなーって戻ってきたんだ。"
    testcase d_0233:
        description "chapters/2/script-ch2_2.rpy:463 ……。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0234:
        description "chapters/2/script-ch2_2.rpy:465 ん、どうしたんだルイズ？急に黙り込んだりして。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "ん、どうしたんだルイズ？急に黙り込んだりして。" timeout 60.0
        assert "ん、どうしたんだルイズ？急に黙り込んだりして。"
    testcase d_0235:
        description "chapters/2/script-ch2_2.rpy:469 この……お調子者っ！"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "この……お調子者っ！" timeout 60.0
        assert "この……お調子者っ！"
    testcase d_0236:
        description "chapters/2/script-ch2_2.rpy:473 ぐおおっ！頭が割れるように痛い！"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "ぐおおっ！頭が割れるように痛い！" timeout 60.0
        assert "ぐおおっ！頭が割れるように痛い！"
    testcase d_0237:
        description "chapters/2/script-ch2_2.rpy:475 どんな女の子でもすぐにいちゃいちゃするんだから、節操を持ちなさい！節操を！"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "どんな女の子でもすぐにいちゃいちゃするんだから、節操を持ちなさい！節操を！" timeout 60.0
        assert "どんな女の子でもすぐにいちゃいちゃするんだから、節操を持ちなさい！節操を！"
    testcase d_0238:
        description "chapters/2/script-ch2_2.rpy:477 うぐぁ……。ご主人様、お慈悲をーー。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "うぐぁ……。ご主人様、お慈悲をーー。" timeout 60.0
        assert "うぐぁ……。ご主人様、お慈悲をーー。"
    testcase d_0239:
        description "chapters/2/script-ch2_2.rpy:481 あー、ミス・ヴァリエール。使い魔の教育も結構だが、今は授業中です。静かにしなさい。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "あー、ミス・ヴァリエール。使い魔の教育も結構だが、今は授業中です。静かにしなさい。" timeout 60.0
        assert "あー、ミス・ヴァリエール。使い魔の教育も結構だが、今は授業中です。静かにしなさい。"
    testcase d_0240:
        description "chapters/2/script-ch2_2.rpy:485 はい、すみません……。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "はい、すみません……。" timeout 60.0
        assert "はい、すみません……。"
    testcase d_0241:
        description "chapters/2/script-ch2_2.rpy:493 デルフリンガーを取りに行ってたんだ。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "デルフリンガーを取りに行ってたんだ。" timeout 60.0
        assert "デルフリンガーを取りに行ってたんだ。"
    testcase d_0242:
        description "chapters/2/script-ch2_2.rpy:497 は？デルフリンガー？"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "は？デルフリンガー？" timeout 60.0
        assert "は？デルフリンガー？"
    testcase d_0243:
        description "chapters/2/script-ch2_2.rpy:499 うん、そう。ほら。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "うん、そう。ほら。" timeout 60.0
        assert "うん、そう。ほら。"
    testcase d_0244:
        description "chapters/2/script-ch2_2.rpy:503 相棒ってば俺のこと放ったらかしでよー。なんか俺、寂しさのあまり１人で歌でも歌おうかと思っ"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "相棒ってば俺のこと放ったらかしでよー。なんか俺、寂しさのあまり１人で歌でも歌おうかと思ってたくらいだわ。" timeout 60.0
        assert "相棒ってば俺のこと放ったらかしでよー。なんか俺、寂しさのあまり１人で歌でも歌おうかと思ってたくらいだわ。"
    testcase d_0245:
        description "chapters/2/script-ch2_2.rpy:507 いや、それはやめて。わたしの部屋から怪しい歌が聞こえてくるなんて噂が立つのはごめんだわ。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "いや、それはやめて。わたしの部屋から怪しい歌が聞こえてくるなんて噂が立つのはごめんだわ。" timeout 60.0
        assert "いや、それはやめて。わたしの部屋から怪しい歌が聞こえてくるなんて噂が立つのはごめんだわ。"
    testcase d_0246:
        description "chapters/2/script-ch2_2.rpy:511 でも、どうして？デルフリンガーは授業に関係ないでしょ。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "でも、どうして？デルフリンガーは授業に関係ないでしょ。" timeout 60.0
        assert "でも、どうして？デルフリンガーは授業に関係ないでしょ。"
    testcase d_0247:
        description "chapters/2/script-ch2_2.rpy:513 関係ないかどうかは分からないだろ？"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "関係ないかどうかは分からないだろ？" timeout 60.0
        assert "関係ないかどうかは分からないだろ？"
    testcase d_0248:
        description "chapters/2/script-ch2_2.rpy:515 いきなり敵が現れる場合もあるわけだし、万一そんな事態になってみろ。丸腰だと、俺ってば役立"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "いきなり敵が現れる場合もあるわけだし、万一そんな事態になってみろ。丸腰だと、俺ってば役立たずだろ？" timeout 60.0
        assert "いきなり敵が現れる場合もあるわけだし、万一そんな事態になってみろ。丸腰だと、俺ってば役立たずだろ？"
    testcase d_0249:
        description "chapters/2/script-ch2_2.rpy:519 ふ、ふーん。あんたにしては、殊勝な心がけじゃないの。一応、褒めてあげるわ。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "ふ、ふーん。あんたにしては、殊勝な心がけじゃないの。一応、褒めてあげるわ。" timeout 60.0
        assert "ふ、ふーん。あんたにしては、殊勝な心がけじゃないの。一応、褒めてあげるわ。"
    testcase d_0250:
        description "chapters/2/script-ch2_2.rpy:526 というわけで、安心して授業に専念してくれ。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "というわけで、安心して授業に専念してくれ。" timeout 60.0
        assert "というわけで、安心して授業に専念してくれ。"
    testcase d_0251:
        description "chapters/2/script-ch2_2.rpy:530 はいはい。言われなくてもちゃんと専念するわ！"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "はいはい。言われなくてもちゃんと専念するわ！" timeout 60.0
        assert "はいはい。言われなくてもちゃんと専念するわ！"
    testcase d_0252:
        description "chapters/2/script-ch2_2.rpy:534 ミス・ヴァリエール？話を聞いてるかね？"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "ミス・ヴァリエール？話を聞いてるかね？" timeout 60.0
        assert "ミス・ヴァリエール？話を聞いてるかね？"
    testcase d_0253:
        description "chapters/2/script-ch2_2.rpy:538 あ、はい。聞いてます。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "あ、はい。聞いてます。" timeout 60.0
        assert "あ、はい。聞いてます。"
    testcase d_0254:
        description "chapters/2/script-ch2_2.rpy:540 ふむ。ならば良いのだが。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "ふむ。ならば良いのだが。" timeout 60.0
        assert "ふむ。ならば良いのだが。"
    testcase d_0255:
        description "chapters/2/script-ch2_2.rpy:548 トイレに行ってた。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "トイレに行ってた。" timeout 60.0
        assert "トイレに行ってた。"
    testcase d_0256:
        description "chapters/2/script-ch2_2.rpy:552 は？トイレ……って、もおっ！それならそうと言いなさいよ、この馬鹿っ。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "は？トイレ……って、もおっ！それならそうと言いなさいよ、この馬鹿っ。" timeout 60.0
        assert "は？トイレ……って、もおっ！それならそうと言いなさいよ、この馬鹿っ。"
    testcase d_0257:
        description "chapters/2/script-ch2_2.rpy:556 えー。そういうのって、いちいち言うものなのかあ？"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "えー。そういうのって、いちいち言うものなのかあ？" timeout 60.0
        assert "えー。そういうのって、いちいち言うものなのかあ？"
    testcase d_0258:
        description "chapters/2/script-ch2_2.rpy:558 黙っていなくなる方が問題だって言ってるの！"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "黙っていなくなる方が問題だって言ってるの！" timeout 60.0
        assert "黙っていなくなる方が問題だって言ってるの！"
    testcase d_0259:
        description "chapters/2/script-ch2_2.rpy:560 とっ、とにかく、用事はもう済んだわけよね？"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "とっ、とにかく、用事はもう済んだわけよね？" timeout 60.0
        assert "とっ、とにかく、用事はもう済んだわけよね？"
    testcase d_0260:
        description "chapters/2/script-ch2_2.rpy:562 ああ。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "ああ。" timeout 60.0
        assert "ああ。"
    testcase d_0261:
        description "chapters/2/script-ch2_2.rpy:566 だったら、残りの授業はおとなしくしてなさい。いいわね？"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "だったら、残りの授業はおとなしくしてなさい。いいわね？" timeout 60.0
        assert "だったら、残りの授業はおとなしくしてなさい。いいわね？"
    testcase d_0262:
        description "chapters/2/script-ch2_2.rpy:570 あー、ミス・ヴァリエール。使い魔の教育も結構だが、今は授業中です。静かにしなさい。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "あー、ミス・ヴァリエール。使い魔の教育も結構だが、今は授業中です。静かにしなさい。" timeout 60.0
        assert "あー、ミス・ヴァリエール。使い魔の教育も結構だが、今は授業中です。静かにしなさい。"
    testcase d_0263:
        description "chapters/2/script-ch2_2.rpy:574 はい、すみません……。"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until "はい、すみません……。" timeout 60.0
        assert "はい、すみません……。"
    testcase d_0264:
        description "chapters/2/script-ch2_3.rpy:11 さて、話の続きに戻るとしよう。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "さて、話の続きに戻るとしよう。" timeout 60.0
        assert "さて、話の続きに戻るとしよう。"
    testcase d_0265:
        description "chapters/2/script-ch2_3.rpy:14 『火』の系統は、４つの系統の中でも特に攻撃的と思われてるが、決して戦闘に特化してるわけで"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "『火』の系統は、４つの系統の中でも特に攻撃的と思われてるが、決して戦闘に特化してるわけでも、また特に強いというわけでもない。" timeout 60.0
        assert "『火』の系統は、４つの系統の中でも特に攻撃的と思われてるが、決して戦闘に特化してるわけでも、また特に強いというわけでもない。"
    testcase d_0266:
        description "chapters/2/script-ch2_3.rpy:17 ４つの系統の中では攻撃に転化しやすいのは確かだが、習熟した使い手同士ならば、『火』『水』"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "４つの系統の中では攻撃に転化しやすいのは確かだが、習熟した使い手同士ならば、『火』『水』『風』『土』の各系統に優劣はないのだ。" timeout 60.0
        assert "４つの系統の中では攻撃に転化しやすいのは確かだが、習熟した使い手同士ならば、『火』『水』『風』『土』の各系統に優劣はないのだ。"
    testcase d_0267:
        description "chapters/2/script-ch2_3.rpy:21 お言葉ですが、ミスタ・コルベール。『火』の系統が、他の３つに比べて明らかに優れてるのは確"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "お言葉ですが、ミスタ・コルベール。『火』の系統が、他の３つに比べて明らかに優れてるのは確かですわ。" timeout 60.0
        assert "お言葉ですが、ミスタ・コルベール。『火』の系統が、他の３つに比べて明らかに優れてるのは確かですわ。"
    testcase d_0268:
        description "chapters/2/script-ch2_3.rpy:24 ふむ、ミス・ツェルプストー。きみが自分の系統に誇りを持ってるのは承知してるが……、"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "ふむ、ミス・ツェルプストー。きみが自分の系統に誇りを持ってるのは承知してるが……、" timeout 60.0
        assert "ふむ、ミス・ツェルプストー。きみが自分の系統に誇りを持ってるのは承知してるが……、"
    testcase d_0269:
        description "chapters/2/script-ch2_3.rpy:27 その意見はいささか極端ではないかね。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "その意見はいささか極端ではないかね。" timeout 60.0
        assert "その意見はいささか極端ではないかね。"
    testcase d_0270:
        description "chapters/2/script-ch2_3.rpy:30 あら、事実ですわ。個人差がありますから、絶対とまでは申しませんけど……。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "あら、事実ですわ。個人差がありますから、絶対とまでは申しませんけど……。" timeout 60.0
        assert "あら、事実ですわ。個人差がありますから、絶対とまでは申しませんけど……。"
    testcase d_0271:
        description "chapters/2/script-ch2_3.rpy:33 最も美しく、最も強い魔法を駆使できるのは『火』系統ですわ。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "最も美しく、最も強い魔法を駆使できるのは『火』系統ですわ。" timeout 60.0
        assert "最も美しく、最も強い魔法を駆使できるのは『火』系統ですわ。"
    testcase d_0272:
        description "chapters/2/script-ch2_3.rpy:37 もちろん、他の系統が美しくないわけでも弱いわけでもありません。ただ、『火』系統が一番だと"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "もちろん、他の系統が美しくないわけでも弱いわけでもありません。ただ、『火』系統が一番だというだけです。" timeout 60.0
        assert "もちろん、他の系統が美しくないわけでも弱いわけでもありません。ただ、『火』系統が一番だというだけです。"
    testcase d_0273:
        description "chapters/2/script-ch2_3.rpy:40 でも、中には系統以前の者もいますわ。ねえ『ゼロのルイズ』？"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "でも、中には系統以前の者もいますわ。ねえ『ゼロのルイズ』？" timeout 60.0
        assert "でも、中には系統以前の者もいますわ。ねえ『ゼロのルイズ』？"
    testcase d_0274:
        description "chapters/2/script-ch2_3.rpy:45 ……久しぶりに頭の悪いことを言ってる人がいるわね。いったいどこのお馬鹿さんかしら？"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "……久しぶりに頭の悪いことを言ってる人がいるわね。いったいどこのお馬鹿さんかしら？" timeout 60.0
        assert "……久しぶりに頭の悪いことを言ってる人がいるわね。いったいどこのお馬鹿さんかしら？"
    testcase d_0275:
        description "chapters/2/script-ch2_3.rpy:48 あら、魔法も発育も女の魅力も、みんなまとめてゼロの誰かさんのことじゃなくて？"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "あら、魔法も発育も女の魅力も、みんなまとめてゼロの誰かさんのことじゃなくて？" timeout 60.0
        assert "あら、魔法も発育も女の魅力も、みんなまとめてゼロの誰かさんのことじゃなくて？"
    testcase d_0276:
        description "chapters/2/script-ch2_3.rpy:52 誰が『ゼロ』よ！そんな不名誉なあだ名、とっくに返上して……！"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "誰が『ゼロ』よ！そんな不名誉なあだ名、とっくに返上して……！" timeout 60.0
        assert "誰が『ゼロ』よ！そんな不名誉なあだ名、とっくに返上して……！"
    testcase d_0277:
        description "chapters/2/script-ch2_3.rpy:54 （ルイズのやつ、「虚無」のことは他人に　喋っちゃいけないって女王様に　言われてるの忘れて"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "（ルイズのやつ、「虚無」のことは他人に　喋っちゃいけないって女王様に　言われてるの忘れてる！）" timeout 60.0
        assert "（ルイズのやつ、「虚無」のことは他人に　喋っちゃいけないって女王様に　言われてるの忘れてる！）"
    testcase d_0278:
        description "chapters/2/script-ch2_3.rpy:57 ルイズ、しーっ、しーっ！"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "ルイズ、しーっ、しーっ！" timeout 60.0
        assert "ルイズ、しーっ、しーっ！"
    testcase d_0279:
        description "chapters/2/script-ch2_3.rpy:61 え、なによ……あ！"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "え、なによ……あ！" timeout 60.0
        assert "え、なによ……あ！"
    testcase d_0280:
        description "chapters/2/script-ch2_3.rpy:64 どうしたの？変な顔して。もしかして、逃げる用意でもしてるのかしら？"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "どうしたの？変な顔して。もしかして、逃げる用意でもしてるのかしら？" timeout 60.0
        assert "どうしたの？変な顔して。もしかして、逃げる用意でもしてるのかしら？"
    testcase d_0281:
        description "chapters/2/script-ch2_3.rpy:67 ふ……ふ、ふ、ふ……。ちょうどいいわ。昨日からずっとイライラしてたのよ。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "ふ……ふ、ふ、ふ……。ちょうどいいわ。昨日からずっとイライラしてたのよ。" timeout 60.0
        assert "ふ……ふ、ふ、ふ……。ちょうどいいわ。昨日からずっとイライラしてたのよ。"
    testcase d_0282:
        description "chapters/2/script-ch2_3.rpy:71 ミス・ツェルプストー。今日こそ決着をつけさせてもらうわよ。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "ミス・ツェルプストー。今日こそ決着をつけさせてもらうわよ。" timeout 60.0
        assert "ミス・ツェルプストー。今日こそ決着をつけさせてもらうわよ。"
    testcase d_0283:
        description "chapters/2/script-ch2_3.rpy:74 あなたにできるかしらねえ。『ゼロ』のあなたに？"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "あなたにできるかしらねえ。『ゼロ』のあなたに？" timeout 60.0
        assert "あなたにできるかしらねえ。『ゼロ』のあなたに？"
    testcase d_0284:
        description "chapters/2/script-ch2_3.rpy:77 ２度も言ったわね。もう、許さないんだから……。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "２度も言ったわね。もう、許さないんだから……。" timeout 60.0
        assert "２度も言ったわね。もう、許さないんだから……。"
    testcase d_0285:
        description "chapters/2/script-ch2_3.rpy:80 お、おい、ちょっと……。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "お、おい、ちょっと……。" timeout 60.0
        assert "お、おい、ちょっと……。"
    testcase d_0286:
        description "chapters/2/script-ch2_3.rpy:87 やめろよ、ルイズ。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "やめろよ、ルイズ。" timeout 60.0
        assert "やめろよ、ルイズ。"
    testcase d_0287:
        description "chapters/2/script-ch2_3.rpy:90 なんで止めるのよ！"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "なんで止めるのよ！" timeout 60.0
        assert "なんで止めるのよ！"
    testcase d_0288:
        description "chapters/2/script-ch2_3.rpy:93 だっておまえ、魔法を使おうとしてるだろ。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "だっておまえ、魔法を使おうとしてるだろ。" timeout 60.0
        assert "だっておまえ、魔法を使おうとしてるだろ。"
    testcase d_0289:
        description "chapters/2/script-ch2_3.rpy:96 当然じゃない。貴族の決闘よ、決闘。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "当然じゃない。貴族の決闘よ、決闘。" timeout 60.0
        assert "当然じゃない。貴族の決闘よ、決闘。"
    testcase d_0290:
        description "chapters/2/script-ch2_3.rpy:99 それが駄目なんだって。おまえの魔法はむやみに人前で使っていいものじゃないだろ。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "それが駄目なんだって。おまえの魔法はむやみに人前で使っていいものじゃないだろ。" timeout 60.0
        assert "それが駄目なんだって。おまえの魔法はむやみに人前で使っていいものじゃないだろ。"
    testcase d_0291:
        description "chapters/2/script-ch2_3.rpy:103 う。それはそうだけど……。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "う。それはそうだけど……。" timeout 60.0
        assert "う。それはそうだけど……。"
    testcase d_0292:
        description "chapters/2/script-ch2_3.rpy:109 だったら、ここは我慢するところじゃないのか。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "だったら、ここは我慢するところじゃないのか。" timeout 60.0
        assert "だったら、ここは我慢するところじゃないのか。"
    testcase d_0293:
        description "chapters/2/script-ch2_3.rpy:112 う、うう……。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "う、うう……。" timeout 60.0
        assert "う、うう……。"
    testcase d_0294:
        description "chapters/2/script-ch2_3.rpy:115 なあに？威勢のいいこと言っておいて、結局逃げるわけ？"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "なあに？威勢のいいこと言っておいて、結局逃げるわけ？" timeout 60.0
        assert "なあに？威勢のいいこと言っておいて、結局逃げるわけ？"
    testcase d_0295:
        description "chapters/2/script-ch2_3.rpy:119 なんですってぇ！わたしは逃げたりしないわ！"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "なんですってぇ！わたしは逃げたりしないわ！" timeout 60.0
        assert "なんですってぇ！わたしは逃げたりしないわ！"
    testcase d_0296:
        description "chapters/2/script-ch2_3.rpy:121 （ああっ、キュルケが余計なことをー！）"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "（ああっ、キュルケが余計なことをー！）" timeout 60.0
        assert "（ああっ、キュルケが余計なことをー！）"
    testcase d_0297:
        description "chapters/2/script-ch2_3.rpy:128 やめろよ、キュルケ。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "やめろよ、キュルケ。" timeout 60.0
        assert "やめろよ、キュルケ。"
    testcase d_0298:
        description "chapters/2/script-ch2_3.rpy:131 あら、あたしが決闘を申し込んだわけじゃないわよ、ダーリン？"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "あら、あたしが決闘を申し込んだわけじゃないわよ、ダーリン？" timeout 60.0
        assert "あら、あたしが決闘を申し込んだわけじゃないわよ、ダーリン？"
    testcase d_0299:
        description "chapters/2/script-ch2_3.rpy:135 決闘を申し込んできてるのは、あなたのご主人様のほうなんだから。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "決闘を申し込んできてるのは、あなたのご主人様のほうなんだから。" timeout 60.0
        assert "決闘を申し込んできてるのは、あなたのご主人様のほうなんだから。"
    testcase d_0300:
        description "chapters/2/script-ch2_3.rpy:138 頼むから、ルイズを煽るような真似はやめてくれないかな。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "頼むから、ルイズを煽るような真似はやめてくれないかな。" timeout 60.0
        assert "頼むから、ルイズを煽るような真似はやめてくれないかな。"
    testcase d_0301:
        description "chapters/2/script-ch2_3.rpy:141 それに、今日は機嫌悪いみたいなんだ。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "それに、今日は機嫌悪いみたいなんだ。" timeout 60.0
        assert "それに、今日は機嫌悪いみたいなんだ。"
    testcase d_0302:
        description "chapters/2/script-ch2_3.rpy:144 機嫌？"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "機嫌？" timeout 60.0
        assert "機嫌？"
    testcase d_0303:
        description "chapters/2/script-ch2_3.rpy:148 別にルイズの機嫌なんてどうでもいいけど。ダーリンに迷惑をかけるのは本意じゃないわね。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "別にルイズの機嫌なんてどうでもいいけど。ダーリンに迷惑をかけるのは本意じゃないわね。" timeout 60.0
        assert "別にルイズの機嫌なんてどうでもいいけど。ダーリンに迷惑をかけるのは本意じゃないわね。"
    testcase d_0304:
        description "chapters/2/script-ch2_3.rpy:154 そりゃどうも。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "そりゃどうも。" timeout 60.0
        assert "そりゃどうも。"
    testcase d_0305:
        description "chapters/2/script-ch2_3.rpy:158 人の使い魔に余計なこと吹き込まないでよ。それに、なに？さんざん偉そうなこと言って、逃げる"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "人の使い魔に余計なこと吹き込まないでよ。それに、なに？さんざん偉そうなこと言って、逃げるつもり？" timeout 60.0
        assert "人の使い魔に余計なこと吹き込まないでよ。それに、なに？さんざん偉そうなこと言って、逃げるつもり？"
    testcase d_0306:
        description "chapters/2/script-ch2_3.rpy:162 誰が逃げるって言うのよ。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "誰が逃げるって言うのよ。" timeout 60.0
        assert "誰が逃げるって言うのよ。"
    testcase d_0307:
        description "chapters/2/script-ch2_3.rpy:164 （ああっ、ますますヒートアップしてるー！）"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "（ああっ、ますますヒートアップしてるー！）" timeout 60.0
        assert "（ああっ、ますますヒートアップしてるー！）"
    testcase d_0308:
        description "chapters/2/script-ch2_3.rpy:171 やめさせてください、先生。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "やめさせてください、先生。" timeout 60.0
        assert "やめさせてください、先生。"
    testcase d_0309:
        description "chapters/2/script-ch2_3.rpy:175 ええっ、わたしがかね。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "ええっ、わたしがかね。" timeout 60.0
        assert "ええっ、わたしがかね。"
    testcase d_0310:
        description "chapters/2/script-ch2_3.rpy:178 ほかに誰がいるんですか。お願いですから、あの２人を止めてくださいよ。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "ほかに誰がいるんですか。お願いですから、あの２人を止めてくださいよ。" timeout 60.0
        assert "ほかに誰がいるんですか。お願いですから、あの２人を止めてくださいよ。"
    testcase d_0311:
        description "chapters/2/script-ch2_3.rpy:182 学院内での私闘は厳禁です。ミス・ヴァリエール、ミス・ツェルプストー！決闘はやめたまえ！"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "学院内での私闘は厳禁です。ミス・ヴァリエール、ミス・ツェルプストー！決闘はやめたまえ！" timeout 60.0
        assert "学院内での私闘は厳禁です。ミス・ヴァリエール、ミス・ツェルプストー！決闘はやめたまえ！"
    testcase d_0312:
        description "chapters/2/script-ch2_3.rpy:185 わたしの見ている前で、決闘など許可しません。第一、授業の妨げになる。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "わたしの見ている前で、決闘など許可しません。第一、授業の妨げになる。" timeout 60.0
        assert "わたしの見ている前で、決闘など許可しません。第一、授業の妨げになる。"
    testcase d_0313:
        description "chapters/2/script-ch2_3.rpy:190 ……授業を妨害するつもりはありませんわ。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "……授業を妨害するつもりはありませんわ。" timeout 60.0
        assert "……授業を妨害するつもりはありませんわ。"
    testcase d_0314:
        description "chapters/2/script-ch2_3.rpy:193 表に出ましょう。それなら迷惑はかからないわ。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "表に出ましょう。それなら迷惑はかからないわ。" timeout 60.0
        assert "表に出ましょう。それなら迷惑はかからないわ。"
    testcase d_0315:
        description "chapters/2/script-ch2_3.rpy:196 いいわ。２人だけで決着をつけようじゃないの。"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "いいわ。２人だけで決着をつけようじゃないの。" timeout 60.0
        assert "いいわ。２人だけで決着をつけようじゃないの。"
    testcase d_0316:
        description "chapters/2/script-ch2_3.rpy:199 こ、こら待ちなさい！ミス・ヴァリエール、ミス・ツェルプストー！"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "こ、こら待ちなさい！ミス・ヴァリエール、ミス・ツェルプストー！" timeout 60.0
        assert "こ、こら待ちなさい！ミス・ヴァリエール、ミス・ツェルプストー！"
    testcase d_0317:
        description "chapters/2/script-ch2_3.rpy:202 駄目だー！？"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until "駄目だー！？" timeout 60.0
        assert "駄目だー！？"
    testcase d_0318:
        description "chapters/2/script-ch2_3.rpy:210 いかん、いかんぞ２人とも！私闘は校則で禁じられてるのだ。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "いかん、いかんぞ２人とも！私闘は校則で禁じられてるのだ。" timeout 60.0
        assert "いかん、いかんぞ２人とも！私闘は校則で禁じられてるのだ。"
    testcase d_0319:
        description "chapters/2/script-ch2_3.rpy:213 それでしたら、ミスタ・コルベールは何も知らなかったということで。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "それでしたら、ミスタ・コルベールは何も知らなかったということで。" timeout 60.0
        assert "それでしたら、ミスタ・コルベールは何も知らなかったということで。"
    testcase d_0320:
        description "chapters/2/script-ch2_3.rpy:216 そうですわ。授業中に２人ほど欠席があっただけですから、お気になさらず。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "そうですわ。授業中に２人ほど欠席があっただけですから、お気になさらず。" timeout 60.0
        assert "そうですわ。授業中に２人ほど欠席があっただけですから、お気になさらず。"
    testcase d_0321:
        description "chapters/2/script-ch2_3.rpy:219 行きましょ。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "行きましょ。" timeout 60.0
        assert "行きましょ。"
    testcase d_0322:
        description "chapters/2/script-ch2_3.rpy:222 言われなくても。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "言われなくても。" timeout 60.0
        assert "言われなくても。"
    testcase d_0323:
        description "chapters/2/script-ch2_3.rpy:226 ああもう、仕方ねえな。すみません先生。俺行ってなんとか止めてみます。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "ああもう、仕方ねえな。すみません先生。俺行ってなんとか止めてみます。" timeout 60.0
        assert "ああもう、仕方ねえな。すみません先生。俺行ってなんとか止めてみます。"
    testcase d_0324:
        description "chapters/2/script-ch2_3.rpy:229 あ、ああ。ひとつ頑張ってみてくれ。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "あ、ああ。ひとつ頑張ってみてくれ。" timeout 60.0
        assert "あ、ああ。ひとつ頑張ってみてくれ。"
    testcase d_0325:
        description "chapters/2/script-ch2_3.rpy:231 （やれやれ、こんなことも使い魔の仕事なのか？　……違うな、絶対）"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "（やれやれ、こんなことも使い魔の仕事なのか？　……違うな、絶対）" timeout 60.0
        assert "（やれやれ、こんなことも使い魔の仕事なのか？　……違うな、絶対）"
    testcase d_0326:
        description "chapters/2/script-ch2_3.rpy:235 ふん、今朝はずいぶんと戦意旺盛じゃない？"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "ふん、今朝はずいぶんと戦意旺盛じゃない？" timeout 60.0
        assert "ふん、今朝はずいぶんと戦意旺盛じゃない？"
    testcase d_0327:
        description "chapters/2/script-ch2_3.rpy:238 悪いけど、今日は手加減できそうにないから。っていうか、手加減する気もないから。覚悟するこ"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "悪いけど、今日は手加減できそうにないから。っていうか、手加減する気もないから。覚悟することね。" timeout 60.0
        assert "悪いけど、今日は手加減できそうにないから。っていうか、手加減する気もないから。覚悟することね。"
    testcase d_0328:
        description "chapters/2/script-ch2_3.rpy:241 うふふっ。あなたのその大口も、そこまでいくと清々しいわね。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "うふふっ。あなたのその大口も、そこまでいくと清々しいわね。" timeout 60.0
        assert "うふふっ。あなたのその大口も、そこまでいくと清々しいわね。"
    testcase d_0329:
        description "chapters/2/script-ch2_3.rpy:245 おーい、ルイズ、キュルケ！いいかげんにしろよ、２人とも！"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "おーい、ルイズ、キュルケ！いいかげんにしろよ、２人とも！" timeout 60.0
        assert "おーい、ルイズ、キュルケ！いいかげんにしろよ、２人とも！"
    testcase d_0330:
        description "chapters/2/script-ch2_3.rpy:249 あんたは黙ってなさい。それでなくても今朝からちょっと機嫌が悪いの。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "あんたは黙ってなさい。それでなくても今朝からちょっと機嫌が悪いの。" timeout 60.0
        assert "あんたは黙ってなさい。それでなくても今朝からちょっと機嫌が悪いの。"
    testcase d_0331:
        description "chapters/2/script-ch2_3.rpy:253 あらー。ハルナのことかしら？どうして、そんなにヤキモチさんなのかしらね。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "あらー。ハルナのことかしら？どうして、そんなにヤキモチさんなのかしらね。" timeout 60.0
        assert "あらー。ハルナのことかしら？どうして、そんなにヤキモチさんなのかしらね。"
    testcase d_0332:
        description "chapters/2/script-ch2_3.rpy:257 なんですってー！"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "なんですってー！" timeout 60.0
        assert "なんですってー！"
    testcase d_0333:
        description "chapters/2/script-ch2_3.rpy:259 （あああ、どうしたらいいんだー！）"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "（あああ、どうしたらいいんだー！）" timeout 60.0
        assert "（あああ、どうしたらいいんだー！）"
    testcase d_0334:
        description "chapters/2/script-ch2_3.rpy:266 な、なんだ！？"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "な、なんだ！？" timeout 60.0
        assert "な、なんだ！？"
    testcase d_0335:
        description "chapters/2/script-ch2_3.rpy:270 ふん、魔法学院とは聞いていたが、大したプロテクトではないな。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "ふん、魔法学院とは聞いていたが、大したプロテクトではないな。" timeout 60.0
        assert "ふん、魔法学院とは聞いていたが、大したプロテクトではないな。"
    testcase d_0336:
        description "chapters/2/script-ch2_3.rpy:274 なっ、あの時の魔導士……。ここまで追いかけてきたのかしら？"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "なっ、あの時の魔導士……。ここまで追いかけてきたのかしら？" timeout 60.0
        assert "なっ、あの時の魔導士……。ここまで追いかけてきたのかしら？"
    testcase d_0337:
        description "chapters/2/script-ch2_3.rpy:277 なに？この学院に侵入してくるなんて？"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "なに？この学院に侵入してくるなんて？" timeout 60.0
        assert "なに？この学院に侵入してくるなんて？"
    testcase d_0338:
        description "chapters/2/script-ch2_3.rpy:281 あの娘をおとなしく渡せ。でなければ、痛い目をみることになるぞ。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "あの娘をおとなしく渡せ。でなければ、痛い目をみることになるぞ。" timeout 60.0
        assert "あの娘をおとなしく渡せ。でなければ、痛い目をみることになるぞ。"
    testcase d_0339:
        description "chapters/2/script-ch2_3.rpy:284 へっ、前回痛い目をみて逃げてったのは、そっちじゃねえか。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "へっ、前回痛い目をみて逃げてったのは、そっちじゃねえか。" timeout 60.0
        assert "へっ、前回痛い目をみて逃げてったのは、そっちじゃねえか。"
    testcase d_0340:
        description "chapters/2/script-ch2_3.rpy:287 まぁ、いい。出せないというなら、力づくで聞き出すだけだ。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "まぁ、いい。出せないというなら、力づくで聞き出すだけだ。" timeout 60.0
        assert "まぁ、いい。出せないというなら、力づくで聞き出すだけだ。"
    testcase d_0341:
        description "chapters/2/script-ch2_3.rpy:291 キュルケ。ちょっと待っててもらうわね。こいつらを片づけなきゃいけないようだから。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "キュルケ。ちょっと待っててもらうわね。こいつらを片づけなきゃいけないようだから。" timeout 60.0
        assert "キュルケ。ちょっと待っててもらうわね。こいつらを片づけなきゃいけないようだから。"
    testcase d_0342:
        description "chapters/2/script-ch2_3.rpy:294 あら、それだったら手伝うわ。こういう無粋な手合いは、あたし大嫌いなの。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "あら、それだったら手伝うわ。こういう無粋な手合いは、あたし大嫌いなの。" timeout 60.0
        assert "あら、それだったら手伝うわ。こういう無粋な手合いは、あたし大嫌いなの。"
    testcase d_0343:
        description "chapters/2/script-ch2_3.rpy:297 ふん。好きにすれば。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "ふん。好きにすれば。" timeout 60.0
        assert "ふん。好きにすれば。"
    testcase d_0344:
        description "chapters/2/script-ch2_3.rpy:302 へへっ、なにやら愉快な展開だなあ？まぁ、娘っこ達のケンカが止んだだけでも、相手に感謝しな"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "へへっ、なにやら愉快な展開だなあ？まぁ、娘っこ達のケンカが止んだだけでも、相手に感謝しないといけねぇぜ！" timeout 60.0
        assert "へへっ、なにやら愉快な展開だなあ？まぁ、娘っこ達のケンカが止んだだけでも、相手に感謝しないといけねぇぜ！"
    testcase d_0345:
        description "chapters/2/script-ch2_3.rpy:306 まったくだ。うれしすぎて涙も出らぁ。"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "まったくだ。うれしすぎて涙も出らぁ。" timeout 60.0
        assert "まったくだ。うれしすぎて涙も出らぁ。"
    testcase d_0346:
        description "chapters/2/script-ch2_3.rpy:310 今度は、前回のようにはいかんぞ。者ども、かかれ！"
        $ qa_reset_state()
        run Jump("ch2_3_battle")
        advance until "今度は、前回のようにはいかんぞ。者ども、かかれ！" timeout 60.0
        assert "今度は、前回のようにはいかんぞ。者ども、かかれ！"
    testcase d_0347:
        description "chapters/2/script-ch2_3.rpy:330 どうしたの、もう降参かしらっ！"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "どうしたの、もう降参かしらっ！" timeout 60.0
        assert "どうしたの、もう降参かしらっ！"
    testcase d_0348:
        description "chapters/2/script-ch2_3.rpy:333 ふふん、案外楽しめたけど……ここまでね。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "ふふん、案外楽しめたけど……ここまでね。" timeout 60.0
        assert "ふふん、案外楽しめたけど……ここまでね。"
    testcase d_0349:
        description "chapters/2/script-ch2_3.rpy:337 へっ、何度やろうが負けるもんかよ。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "へっ、何度やろうが負けるもんかよ。" timeout 60.0
        assert "へっ、何度やろうが負けるもんかよ。"
    testcase d_0350:
        description "chapters/2/script-ch2_3.rpy:341 くっ。たかが子供に……。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "くっ。たかが子供に……。" timeout 60.0
        assert "くっ。たかが子供に……。"
    testcase d_0351:
        description "chapters/2/script-ch2_3.rpy:345 ふん、子供ですって？魔法学院の生徒を侮るにもほどがあるわ。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "ふん、子供ですって？魔法学院の生徒を侮るにもほどがあるわ。" timeout 60.0
        assert "ふん、子供ですって？魔法学院の生徒を侮るにもほどがあるわ。"
    testcase d_0352:
        description "chapters/2/script-ch2_3.rpy:348 そうよ。見た目が子供の生徒もいるけど、基本的には大人なんだから。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "そうよ。見た目が子供の生徒もいるけど、基本的には大人なんだから。" timeout 60.0
        assert "そうよ。見た目が子供の生徒もいるけど、基本的には大人なんだから。"
    testcase d_0353:
        description "chapters/2/script-ch2_3.rpy:352 だ、誰が子供に見えるのよ！"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "だ、誰が子供に見えるのよ！" timeout 60.0
        assert "だ、誰が子供に見えるのよ！"
    testcase d_0354:
        description "chapters/2/script-ch2_3.rpy:355 あら？ルイズのことじゃないわよ。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "あら？ルイズのことじゃないわよ。" timeout 60.0
        assert "あら？ルイズのことじゃないわよ。"
    testcase d_0355:
        description "chapters/2/script-ch2_3.rpy:358 くっ……。そのことについては後にしておくわ。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "くっ……。そのことについては後にしておくわ。" timeout 60.0
        assert "くっ……。そのことについては後にしておくわ。"
    testcase d_0356:
        description "chapters/2/script-ch2_3.rpy:362 さて、なにから話してもらおうかしらね？少なくとも、あなたの正体と、あの娘を狙う理由はすぐ"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "さて、なにから話してもらおうかしらね？少なくとも、あなたの正体と、あの娘を狙う理由はすぐに聞かせてもらうわよ。" timeout 60.0
        assert "さて、なにから話してもらおうかしらね？少なくとも、あなたの正体と、あの娘を狙う理由はすぐに聞かせてもらうわよ。"
    testcase d_0357:
        description "chapters/2/script-ch2_3.rpy:366 そうそう。なんで春奈を狙うのか、教えてもらおうじゃないか。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "そうそう。なんで春奈を狙うのか、教えてもらおうじゃないか。" timeout 60.0
        assert "そうそう。なんで春奈を狙うのか、教えてもらおうじゃないか。"
    testcase d_0358:
        description "chapters/2/script-ch2_3.rpy:370 う......。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "う......。" timeout 60.0
        assert "う......。"
    testcase d_0359:
        description "chapters/2/script-ch2_3.rpy:377 なっ、なに！？なにが起きたの！？"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "なっ、なに！？なにが起きたの！？" timeout 60.0
        assert "なっ、なに！？なにが起きたの！？"
    testcase d_0360:
        description "chapters/2/script-ch2_3.rpy:381 おい、相棒。……どうやら、新しいお客さんらしいぞ。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "おい、相棒。……どうやら、新しいお客さんらしいぞ。" timeout 60.0
        assert "おい、相棒。……どうやら、新しいお客さんらしいぞ。"
    testcase d_0361:
        description "chapters/2/script-ch2_3.rpy:385 な……！"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0362:
        description "chapters/2/script-ch2_3.rpy:388 なによ。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "なによ。" timeout 60.0
        assert "なによ。"
    testcase d_0363:
        description "chapters/2/script-ch2_3.rpy:394 さっきの爆発は、こいつのしわざのようだな。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "さっきの爆発は、こいつのしわざのようだな。" timeout 60.0
        assert "さっきの爆発は、こいつのしわざのようだな。"
    testcase d_0364:
        description "chapters/2/script-ch2_3.rpy:398 ルイズの同類がいるとも思えないし、どうやら『火』の使い手ってところかしら。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "ルイズの同類がいるとも思えないし、どうやら『火』の使い手ってところかしら。" timeout 60.0
        assert "ルイズの同類がいるとも思えないし、どうやら『火』の使い手ってところかしら。"
    testcase d_0365:
        description "chapters/2/script-ch2_3.rpy:401 仲間を助けに来たのなら、ちょっと遅かったわね。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "仲間を助けに来たのなら、ちょっと遅かったわね。" timeout 60.0
        assert "仲間を助けに来たのなら、ちょっと遅かったわね。"
    testcase d_0366:
        description "chapters/2/script-ch2_3.rpy:405 危ない！離れたまえミス・ツェルプストー！"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "危ない！離れたまえミス・ツェルプストー！" timeout 60.0
        assert "危ない！離れたまえミス・ツェルプストー！"
    testcase d_0367:
        description "chapters/2/script-ch2_3.rpy:408 な……！"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0368:
        description "chapters/2/script-ch2_3.rpy:411 先生？"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "先生？" timeout 60.0
        assert "先生？"
    testcase d_0369:
        description "chapters/2/script-ch2_3.rpy:418 きゃあっ！"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "きゃあっ！" timeout 60.0
        assert "きゃあっ！"
    testcase d_0370:
        description "chapters/2/script-ch2_3.rpy:421 うわっ！"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "うわっ！" timeout 60.0
        assert "うわっ！"
    testcase d_0371:
        description "chapters/2/script-ch2_3.rpy:425 な、なに！？地面に穴が……。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "な、なに！？地面に穴が……。" timeout 60.0
        assert "な、なに！？地面に穴が……。"
    testcase d_0372:
        description "chapters/2/script-ch2_3.rpy:429 これは爆弾の威力……。噂の爆弾使いに違いありません。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "これは爆弾の威力……。噂の爆弾使いに違いありません。" timeout 60.0
        assert "これは爆弾の威力……。噂の爆弾使いに違いありません。"
    testcase d_0373:
        description "chapters/2/script-ch2_3.rpy:433 朝、先生が言ってたやつか！"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "朝、先生が言ってたやつか！" timeout 60.0
        assert "朝、先生が言ってたやつか！"
    testcase d_0374:
        description "chapters/2/script-ch2_3.rpy:441 きゃあああっ！"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "きゃあああっ！" timeout 60.0
        assert "きゃあああっ！"
    testcase d_0375:
        description "chapters/2/script-ch2_3.rpy:444 くっ！みんな大丈夫か！"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "くっ！みんな大丈夫か！" timeout 60.0
        assert "くっ！みんな大丈夫か！"
    testcase d_0376:
        description "chapters/2/script-ch2_3.rpy:455 べ、別にサイトに心配されることもないわよ。大丈夫、怪我はしていないわ。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "べ、別にサイトに心配されることもないわよ。大丈夫、怪我はしていないわ。" timeout 60.0
        assert "べ、別にサイトに心配されることもないわよ。大丈夫、怪我はしていないわ。"
    testcase d_0377:
        description "chapters/2/script-ch2_3.rpy:462 そ、そうか、なら良かった。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "そ、そうか、なら良かった。" timeout 60.0
        assert "そ、そうか、なら良かった。"
    testcase d_0378:
        description "chapters/2/script-ch2_3.rpy:465 心配してくれるのね。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "心配してくれるのね。" timeout 60.0
        assert "心配してくれるのね。"
    testcase d_0379:
        description "chapters/2/script-ch2_3.rpy:468 そりゃ、俺のご主人様だからな。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "そりゃ、俺のご主人様だからな。" timeout 60.0
        assert "そりゃ、俺のご主人様だからな。"
    testcase d_0380:
        description "chapters/2/script-ch2_3.rpy:484 あーん、ダーリンが心配してくれるなんて、感激しちゃうわ！"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "あーん、ダーリンが心配してくれるなんて、感激しちゃうわ！" timeout 60.0
        assert "あーん、ダーリンが心配してくれるなんて、感激しちゃうわ！"
    testcase d_0381:
        description "chapters/2/script-ch2_3.rpy:491 こ、こら抱きつくなって。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "こ、こら抱きつくなって。" timeout 60.0
        assert "こ、こら抱きつくなって。"
    testcase d_0382:
        description "chapters/2/script-ch2_3.rpy:495 何どさくさにまぎれて抱きついてるのよ！まだ、敵がいるのよ！"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "何どさくさにまぎれて抱きついてるのよ！まだ、敵がいるのよ！" timeout 60.0
        assert "何どさくさにまぎれて抱きついてるのよ！まだ、敵がいるのよ！"
    testcase d_0383:
        description "chapters/2/script-ch2_3.rpy:499 はいはい。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "はいはい。" timeout 60.0
        assert "はいはい。"
    testcase d_0384:
        description "chapters/2/script-ch2_3.rpy:512 ええ、わたしは大丈夫ですが……。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "ええ、わたしは大丈夫ですが……。" timeout 60.0
        assert "ええ、わたしは大丈夫ですが……。"
    testcase d_0385:
        description "chapters/2/script-ch2_3.rpy:515 サイト？"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "サイト？" timeout 60.0
        assert "サイト？"
    testcase d_0386:
        description "chapters/2/script-ch2_3.rpy:518 な……！"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0387:
        description "chapters/2/script-ch2_3.rpy:524 わたしはどうでもいいの？"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "わたしはどうでもいいの？" timeout 60.0
        assert "わたしはどうでもいいの？"
    testcase d_0388:
        description "chapters/2/script-ch2_3.rpy:527 いんや、そんなことはないけど年上を敬うもんだろ？"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "いんや、そんなことはないけど年上を敬うもんだろ？" timeout 60.0
        assert "いんや、そんなことはないけど年上を敬うもんだろ？"
    testcase d_0389:
        description "chapters/2/script-ch2_3.rpy:531 ……後でしっかりしつけをする必要があるようね。"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "……後でしっかりしつけをする必要があるようね。" timeout 60.0
        assert "……後でしっかりしつけをする必要があるようね。"
    testcase d_0390:
        description "chapters/2/script-ch2_3.rpy:535 え、なんで？"
        $ qa_reset_state()
        run Jump("ch2_3_after")
        advance until "え、なんで？" timeout 60.0
        assert "え、なんで？"
    testcase d_0391:
        description "chapters/2/script-ch2_4.rpy:18 くそっ！爆弾使いが逃げた……！？どこにもいない。"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "くそっ！爆弾使いが逃げた……！？どこにもいない。" timeout 60.0
        assert "くそっ！爆弾使いが逃げた……！？どこにもいない。"
    testcase d_0392:
        description "chapters/2/script-ch2_4.rpy:21 相棒、爆弾使いだけじゃないようだぜ。周りを見てみな。"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "相棒、爆弾使いだけじゃないようだぜ。周りを見てみな。" timeout 60.0
        assert "相棒、爆弾使いだけじゃないようだぜ。周りを見てみな。"
    testcase d_0393:
        description "chapters/2/script-ch2_4.rpy:24 え……ああっ！あいつらまで姿を消してる！？"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "え……ああっ！あいつらまで姿を消してる！？" timeout 60.0
        assert "え……ああっ！あいつらまで姿を消してる！？"
    testcase d_0394:
        description "chapters/2/script-ch2_4.rpy:28 えー、いつのまに！"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "えー、いつのまに！" timeout 60.0
        assert "えー、いつのまに！"
    testcase d_0395:
        description "chapters/2/script-ch2_4.rpy:31 今の爆発にまぎれて？じゃあ、やっぱりあの爆弾使い、やつらの仲間だったってわけ？"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "今の爆発にまぎれて？じゃあ、やっぱりあの爆弾使い、やつらの仲間だったってわけ？" timeout 60.0
        assert "今の爆発にまぎれて？じゃあ、やっぱりあの爆弾使い、やつらの仲間だったってわけ？"
    testcase d_0396:
        description "chapters/2/script-ch2_4.rpy:35 その可能性は高いわね。わざわざ学院に侵入する物好きが、偶然鉢合わせするなんてできすぎだわ"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "その可能性は高いわね。わざわざ学院に侵入する物好きが、偶然鉢合わせするなんてできすぎだわ。" timeout 60.0
        assert "その可能性は高いわね。わざわざ学院に侵入する物好きが、偶然鉢合わせするなんてできすぎだわ。"
    testcase d_0397:
        description "chapters/2/script-ch2_4.rpy:39 しかし、あの爆発は一体……。"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "しかし、あの爆発は一体……。" timeout 60.0
        assert "しかし、あの爆発は一体……。"
    testcase d_0398:
        description "chapters/2/script-ch2_4.rpy:43 先生？どうしたんですか？"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "先生？どうしたんですか？" timeout 60.0
        assert "先生？どうしたんですか？"
    testcase d_0399:
        description "chapters/2/script-ch2_4.rpy:47 あ、いや、ちょっと気になることがあって……。それより、学院への報告はわたしがしておこう。"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "あ、いや、ちょっと気になることがあって……。それより、学院への報告はわたしがしておこう。キミ達は教室へ戻りたまえ。" timeout 60.0
        assert "あ、いや、ちょっと気になることがあって……。それより、学院への報告はわたしがしておこう。キミ達は教室へ戻りたまえ。"
    testcase d_0400:
        description "chapters/2/script-ch2_4.rpy:51 分かりました、ミスタ・コルベール。"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "分かりました、ミスタ・コルベール。" timeout 60.0
        assert "分かりました、ミスタ・コルベール。"
    testcase d_0401:
        description "chapters/2/script-ch2_4.rpy:55 なんだかすっきりしないわあ。燃やし足りないっていうか……。"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "なんだかすっきりしないわあ。燃やし足りないっていうか……。" timeout 60.0
        assert "なんだかすっきりしないわあ。燃やし足りないっていうか……。"
    testcase d_0402:
        description "chapters/2/script-ch2_4.rpy:59 不完全燃焼ってやつか？"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "不完全燃焼ってやつか？" timeout 60.0
        assert "不完全燃焼ってやつか？"
    testcase d_0403:
        description "chapters/2/script-ch2_4.rpy:63 あー、うん、そうそう。さすがダーリン、よく気がつくわねー。"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "あー、うん、そうそう。さすがダーリン、よく気がつくわねー。" timeout 60.0
        assert "あー、うん、そうそう。さすがダーリン、よく気がつくわねー。"
    testcase d_0404:
        description "chapters/2/script-ch2_4.rpy:67 ……なんでそういうとこだけ気がつくのよ。"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "……なんでそういうとこだけ気がつくのよ。" timeout 60.0
        assert "……なんでそういうとこだけ気がつくのよ。"
    testcase d_0405:
        description "chapters/2/script-ch2_4.rpy:71 ん？なんか言ったか？"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "ん？なんか言ったか？" timeout 60.0
        assert "ん？なんか言ったか？"
    testcase d_0406:
        description "chapters/2/script-ch2_4.rpy:75 なんでもないわっ！ほら、さっさと戻るわよ！"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "なんでもないわっ！ほら、さっさと戻るわよ！" timeout 60.0
        assert "なんでもないわっ！ほら、さっさと戻るわよ！"
    testcase d_0407:
        description "chapters/2/script-ch2_4.rpy:80 （結局、侵入者の手がかりは一切発見できなかった）"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "（結局、侵入者の手がかりは一切発見できなかった）" timeout 60.0
        assert "（結局、侵入者の手がかりは一切発見できなかった）"
    testcase d_0408:
        description "chapters/2/script-ch2_4.rpy:81 （学院に簡単に侵入されたことが問題になったらしく、先生達は会議を始めてる）"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "（学院に簡単に侵入されたことが問題になったらしく、先生達は会議を始めてる）" timeout 60.0
        assert "（学院に簡単に侵入されたことが問題になったらしく、先生達は会議を始めてる）"
    testcase d_0409:
        description "chapters/2/script-ch2_4.rpy:82 （結局、詳しいことは分からずじまいか。どうにもすっきりしないな）"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "（結局、詳しいことは分からずじまいか。どうにもすっきりしないな）" timeout 60.0
        assert "（結局、詳しいことは分からずじまいか。どうにもすっきりしないな）"
    testcase d_0410:
        description "chapters/2/script-ch2_4.rpy:83 （それ以上に、あいつらがしつこく春奈を狙っていたのが気になる……。今日だって、あれで諦め"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "（それ以上に、あいつらがしつこく春奈を狙っていたのが気になる……。今日だって、あれで諦めたとは思えない）" timeout 60.0
        assert "（それ以上に、あいつらがしつこく春奈を狙っていたのが気になる……。今日だって、あれで諦めたとは思えない）"
    testcase d_0411:
        description "chapters/2/script-ch2_4.rpy:87 サイト？どうしたのよ、黙り込んじゃって。"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "サイト？どうしたのよ、黙り込んじゃって。" timeout 60.0
        assert "サイト？どうしたのよ、黙り込んじゃって。"
    testcase d_0412:
        description "chapters/2/script-ch2_4.rpy:89 （しかも、あの爆弾使いが、またやって来たとしたらシャレになんねえ）"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "（しかも、あの爆弾使いが、またやって来たとしたらシャレになんねえ）" timeout 60.0
        assert "（しかも、あの爆弾使いが、またやって来たとしたらシャレになんねえ）"
    testcase d_0413:
        description "chapters/2/script-ch2_4.rpy:93 サイトったら、返事しなさいよ。なにか気になることでもあるの？"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "サイトったら、返事しなさいよ。なにか気になることでもあるの？" timeout 60.0
        assert "サイトったら、返事しなさいよ。なにか気になることでもあるの？"
    testcase d_0414:
        description "chapters/2/script-ch2_4.rpy:97 ルイズ。"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "ルイズ。" timeout 60.0
        assert "ルイズ。"
    testcase d_0415:
        description "chapters/2/script-ch2_4.rpy:100 な、なに？"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "な、なに？" timeout 60.0
        assert "な、なに？"
    testcase d_0416:
        description "chapters/2/script-ch2_4.rpy:103 俺、ちょっと学内を見回って来る。"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "俺、ちょっと学内を見回って来る。" timeout 60.0
        assert "俺、ちょっと学内を見回って来る。"
    testcase d_0417:
        description "chapters/2/script-ch2_4.rpy:107 ええ！？ちょっと、見回りって、ええ？"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "ええ！？ちょっと、見回りって、ええ？" timeout 60.0
        assert "ええ！？ちょっと、見回りって、ええ？"
    testcase d_0418:
        description "chapters/2/script-ch2_4.rpy:110 （さて、と。見回ると言っても、どこから行くべきかな）"
        $ qa_reset_state()
        run Jump("ch2_4")
        advance until "（さて、と。見回ると言っても、どこから行くべきかな）" timeout 60.0
        assert "（さて、と。見回ると言っても、どこから行くべきかな）"
    testcase d_0419:
        description "chapters/2/script-ch2_4.rpy:145 やべ、もうこんな時間か。もう、夜も遅い時間だな。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "やべ、もうこんな時間か。もう、夜も遅い時間だな。" timeout 60.0
        assert "やべ、もうこんな時間か。もう、夜も遅い時間だな。"
    testcase d_0420:
        description "chapters/2/script-ch2_4.rpy:148 相棒、今日のところはもう引きあげようぜ。学院内に潜んでる可能性はなさそうだしよ。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "相棒、今日のところはもう引きあげようぜ。学院内に潜んでる可能性はなさそうだしよ。" timeout 60.0
        assert "相棒、今日のところはもう引きあげようぜ。学院内に潜んでる可能性はなさそうだしよ。"
    testcase d_0421:
        description "chapters/2/script-ch2_4.rpy:151 そうだな。それじゃ、部屋に戻るか。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "そうだな。それじゃ、部屋に戻るか。" timeout 60.0
        assert "そうだな。それじゃ、部屋に戻るか。"
    testcase d_0422:
        description "chapters/2/script-ch2_4.rpy:160 ただいまー。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "ただいまー。" timeout 60.0
        assert "ただいまー。"
    testcase d_0423:
        description "chapters/2/script-ch2_4.rpy:164 戻ったのね。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "戻ったのね。" timeout 60.0
        assert "戻ったのね。"
    testcase d_0424:
        description "chapters/2/script-ch2_4.rpy:168 お疲れ様でした、サイトさん。危なくなかったですか？"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "お疲れ様でした、サイトさん。危なくなかったですか？" timeout 60.0
        assert "お疲れ様でした、サイトさん。危なくなかったですか？"
    testcase d_0425:
        description "chapters/2/script-ch2_4.rpy:172 おかえりなさい。見回りはどうだった？"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "おかえりなさい。見回りはどうだった？" timeout 60.0
        assert "おかえりなさい。見回りはどうだった？"
    testcase d_0426:
        description "chapters/2/script-ch2_4.rpy:174 （ああ……女の子達が出迎えてくれるのって、こんなに幸せな気分になれるんだなあ）"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "（ああ……女の子達が出迎えてくれるのって、こんなに幸せな気分になれるんだなあ）" timeout 60.0
        assert "（ああ……女の子達が出迎えてくれるのって、こんなに幸せな気分になれるんだなあ）"
    testcase d_0427:
        description "chapters/2/script-ch2_4.rpy:178 ああ。一応午後いっぱい学内を見て回ったけど、どこも特に異常はなかったよ。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "ああ。一応午後いっぱい学内を見て回ったけど、どこも特に異常はなかったよ。" timeout 60.0
        assert "ああ。一応午後いっぱい学内を見て回ったけど、どこも特に異常はなかったよ。"
    testcase d_0428:
        description "chapters/2/script-ch2_4.rpy:182 （うーん……）"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "（うーん……）" timeout 60.0
        assert "（うーん……）"
    testcase d_0429:
        description "chapters/2/script-ch2_4.rpy:185 って、思いっきり無関心な返事だな。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "って、思いっきり無関心な返事だな。" timeout 60.0
        assert "って、思いっきり無関心な返事だな。"
    testcase d_0430:
        description "chapters/2/script-ch2_4.rpy:188 いいじゃない、みんな無事だったんでしょ。それ以上でも、それ以下でもないわ。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "いいじゃない、みんな無事だったんでしょ。それ以上でも、それ以下でもないわ。" timeout 60.0
        assert "いいじゃない、みんな無事だったんでしょ。それ以上でも、それ以下でもないわ。"
    testcase d_0431:
        description "chapters/2/script-ch2_4.rpy:191 そう言っちゃったらそうなんだけどさ。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "そう言っちゃったらそうなんだけどさ。" timeout 60.0
        assert "そう言っちゃったらそうなんだけどさ。"
    testcase d_0432:
        description "chapters/2/script-ch2_4.rpy:195 おどれーた！　優しいねぎらいの言葉のひとつくらいあっても、バチは当たらないと思うんだがね"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "おどれーた！　優しいねぎらいの言葉のひとつくらいあっても、バチは当たらないと思うんだがね、俺は。" timeout 60.0
        assert "おどれーた！　優しいねぎらいの言葉のひとつくらいあっても、バチは当たらないと思うんだがね、俺は。"
    testcase d_0433:
        description "chapters/2/script-ch2_4.rpy:199 はいはい、お疲れ様。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "はいはい、お疲れ様。" timeout 60.0
        assert "はいはい、お疲れ様。"
    testcase d_0434:
        description "chapters/2/script-ch2_4.rpy:209 あ、あの、ミス・ヴァリエールはお疲れの様子ですし……。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "あ、あの、ミス・ヴァリエールはお疲れの様子ですし……。" timeout 60.0
        assert "あ、あの、ミス・ヴァリエールはお疲れの様子ですし……。"
    testcase d_0435:
        description "chapters/2/script-ch2_4.rpy:211 （そ、そうなのか？）"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "（そ、そうなのか？）" timeout 60.0
        assert "（そ、そうなのか？）"
    testcase d_0436:
        description "chapters/2/script-ch2_4.rpy:222 え？なによ、いきなり。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "え？なによ、いきなり。" timeout 60.0
        assert "え？なによ、いきなり。"
    testcase d_0437:
        description "chapters/2/script-ch2_4.rpy:225 いや、なんかボンヤリしてるみたいだからさ。なにか気になることでもあったのかなーって。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "いや、なんかボンヤリしてるみたいだからさ。なにか気になることでもあったのかなーって。" timeout 60.0
        assert "いや、なんかボンヤリしてるみたいだからさ。なにか気になることでもあったのかなーって。"
    testcase d_0438:
        description "chapters/2/script-ch2_4.rpy:229 べっ、別になにもないわよ。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "べっ、別になにもないわよ。" timeout 60.0
        assert "べっ、別になにもないわよ。"
    testcase d_0439:
        description "chapters/2/script-ch2_4.rpy:232 そうなのか？うーん……なら、別にいいんだけどさ。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "そうなのか？うーん……なら、別にいいんだけどさ。" timeout 60.0
        assert "そうなのか？うーん……なら、別にいいんだけどさ。"
    testcase d_0440:
        description "chapters/2/script-ch2_4.rpy:236 ……本当に、なんでもないから。心配しなくて大丈夫よ。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "……本当に、なんでもないから。心配しなくて大丈夫よ。" timeout 60.0
        assert "……本当に、なんでもないから。心配しなくて大丈夫よ。"
    testcase d_0441:
        description "chapters/2/script-ch2_4.rpy:243 うーん。おまえがそう言うならいいんだけど、あんま、無理すんなよ。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "うーん。おまえがそう言うならいいんだけど、あんま、無理すんなよ。" timeout 60.0
        assert "うーん。おまえがそう言うならいいんだけど、あんま、無理すんなよ。"
    testcase d_0442:
        description "chapters/2/script-ch2_4.rpy:246 してないわよ。……まったく。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "してないわよ。……まったく。" timeout 60.0
        assert "してないわよ。……まったく。"
    testcase d_0443:
        description "chapters/2/script-ch2_4.rpy:257 え、わたし……ですか？"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "え、わたし……ですか？" timeout 60.0
        assert "え、わたし……ですか？"
    testcase d_0444:
        description "chapters/2/script-ch2_4.rpy:260 いや、なんだかルイズに質問するのが怖そうなんで……。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "いや、なんだかルイズに質問するのが怖そうなんで……。" timeout 60.0
        assert "いや、なんだかルイズに質問するのが怖そうなんで……。"
    testcase d_0445:
        description "chapters/2/script-ch2_4.rpy:278 あ、うん。朝に比べたら、だいぶ良くなったと思う。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "あ、うん。朝に比べたら、だいぶ良くなったと思う。" timeout 60.0
        assert "あ、うん。朝に比べたら、だいぶ良くなったと思う。"
    testcase d_0446:
        description "chapters/2/script-ch2_4.rpy:283 そりゃ一安心だな。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "そりゃ一安心だな。" timeout 60.0
        assert "そりゃ一安心だな。"
    testcase d_0447:
        description "chapters/2/script-ch2_4.rpy:292 まだちょっと、体がだるい感じはするけど……。でも、もう大丈夫、かな。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "まだちょっと、体がだるい感じはするけど……。でも、もう大丈夫、かな。" timeout 60.0
        assert "まだちょっと、体がだるい感じはするけど……。でも、もう大丈夫、かな。"
    testcase d_0448:
        description "chapters/2/script-ch2_4.rpy:295 あんまり無理しない方がいいぞ。体調が完全に戻るまでは、ちゃんと休んでろよ。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "あんまり無理しない方がいいぞ。体調が完全に戻るまでは、ちゃんと休んでろよ。" timeout 60.0
        assert "あんまり無理しない方がいいぞ。体調が完全に戻るまでは、ちゃんと休んでろよ。"
    testcase d_0449:
        description "chapters/2/script-ch2_4.rpy:299 ありがとう、平賀くん。"
        $ qa_reset_state()
        run Jump("ch2_4_room")
        advance until "ありがとう、平賀くん。" timeout 60.0
        assert "ありがとう、平賀くん。"
    testcase d_0450:
        description "chapters/2/script-ch2_4.rpy:308 そうそう。シエスタ、なにか食べるものない？"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "そうそう。シエスタ、なにか食べるものない？" timeout 60.0
        assert "そうそう。シエスタ、なにか食べるものない？"
    testcase d_0451:
        description "chapters/2/script-ch2_4.rpy:311 え？ひょっとして、夕食まだなんですか？"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "え？ひょっとして、夕食まだなんですか？" timeout 60.0
        assert "え？ひょっとして、夕食まだなんですか？"
    testcase d_0452:
        description "chapters/2/script-ch2_4.rpy:314 うん。見回りしてたら、食いそびれちゃってさ。なんかあればありがたいんだけど。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "うん。見回りしてたら、食いそびれちゃってさ。なんかあればありがたいんだけど。" timeout 60.0
        assert "うん。見回りしてたら、食いそびれちゃってさ。なんかあればありがたいんだけど。"
    testcase d_0453:
        description "chapters/2/script-ch2_4.rpy:318 言ってくだされば、用意しましたのに。今持ってきますね。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "言ってくだされば、用意しましたのに。今持ってきますね。" timeout 60.0
        assert "言ってくだされば、用意しましたのに。今持ってきますね。"
    testcase d_0454:
        description "chapters/2/script-ch2_4.rpy:322 なんか、悪いな。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "なんか、悪いな。" timeout 60.0
        assert "なんか、悪いな。"
    testcase d_0455:
        description "chapters/2/script-ch2_4.rpy:326 これくらい、どうってことないですよ。それじゃ、厨房に行ってお食事もらって来ますね。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "これくらい、どうってことないですよ。それじゃ、厨房に行ってお食事もらって来ますね。" timeout 60.0
        assert "これくらい、どうってことないですよ。それじゃ、厨房に行ってお食事もらって来ますね。"
    testcase d_0456:
        description "chapters/2/script-ch2_4.rpy:330 そういえば、春奈は夕食は食べた？"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "そういえば、春奈は夕食は食べた？" timeout 60.0
        assert "そういえば、春奈は夕食は食べた？"
    testcase d_0457:
        description "chapters/2/script-ch2_4.rpy:334 うん……食欲なかったから、まだだけど。平賀くんも一緒なら、食べられるかも。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "うん……食欲なかったから、まだだけど。平賀くんも一緒なら、食べられるかも。" timeout 60.0
        assert "うん……食欲なかったから、まだだけど。平賀くんも一緒なら、食べられるかも。"
    testcase d_0458:
        description "chapters/2/script-ch2_4.rpy:338 くはっ！？なによ、それ。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "くはっ！？なによ、それ。" timeout 60.0
        assert "くはっ！？なによ、それ。"
    testcase d_0459:
        description "chapters/2/script-ch2_4.rpy:342 ずいぶんと甘やかすじゃない。食事くらい、１人でとれるでしょ。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "ずいぶんと甘やかすじゃない。食事くらい、１人でとれるでしょ。" timeout 60.0
        assert "ずいぶんと甘やかすじゃない。食事くらい、１人でとれるでしょ。"
    testcase d_0460:
        description "chapters/2/script-ch2_4.rpy:346 ルイズ、落ち着けって。寝込んでるときに１人で食うご飯って、すっごくわびしい気分になるだろ"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "ルイズ、落ち着けって。寝込んでるときに１人で食うご飯って、すっごくわびしい気分になるだろ？" timeout 60.0
        assert "ルイズ、落ち着けって。寝込んでるときに１人で食うご飯って、すっごくわびしい気分になるだろ？"
    testcase d_0461:
        description "chapters/2/script-ch2_4.rpy:349 体もだけど、心も元気にならなきゃな。それに俺も腹減ってるし、どうせなら一緒に食うってのは"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "体もだけど、心も元気にならなきゃな。それに俺も腹減ってるし、どうせなら一緒に食うってのは別に変じゃないだろ。" timeout 60.0
        assert "体もだけど、心も元気にならなきゃな。それに俺も腹減ってるし、どうせなら一緒に食うってのは別に変じゃないだろ。"
    testcase d_0462:
        description "chapters/2/script-ch2_4.rpy:352 変よ。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "変よ。" timeout 60.0
        assert "変よ。"
    testcase d_0463:
        description "chapters/2/script-ch2_4.rpy:356 どこが！？"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "どこが！？" timeout 60.0
        assert "どこが！？"
    testcase d_0464:
        description "chapters/2/script-ch2_4.rpy:359 あんた、そんなまめな態度を今まで見せたこと、ないでしょうが。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "あんた、そんなまめな態度を今まで見せたこと、ないでしょうが。" timeout 60.0
        assert "あんた、そんなまめな態度を今まで見せたこと、ないでしょうが。"
    testcase d_0465:
        description "chapters/2/script-ch2_4.rpy:362 なのに、その娘には親切になっちゃって。おかしいって思うでしょ？"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "なのに、その娘には親切になっちゃって。おかしいって思うでしょ？" timeout 60.0
        assert "なのに、その娘には親切になっちゃって。おかしいって思うでしょ？"
    testcase d_0466:
        description "chapters/2/script-ch2_4.rpy:366 いや、そんなこと言っても……。春奈は俺と同じ世界の人間で、病人なんだぞ。親切にしてなにが"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "いや、そんなこと言っても……。春奈は俺と同じ世界の人間で、病人なんだぞ。親切にしてなにが悪いんだよ。" timeout 60.0
        assert "いや、そんなこと言っても……。春奈は俺と同じ世界の人間で、病人なんだぞ。親切にしてなにが悪いんだよ。"
    testcase d_0467:
        description "chapters/2/script-ch2_4.rpy:370 それは……。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "それは……。" timeout 60.0
        assert "それは……。"
    testcase d_0468:
        description "chapters/2/script-ch2_4.rpy:375 お夕食、持ってきましたー。スープ、ちょっとぬるいですけど……。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "お夕食、持ってきましたー。スープ、ちょっとぬるいですけど……。" timeout 60.0
        assert "お夕食、持ってきましたー。スープ、ちょっとぬるいですけど……。"
    testcase d_0469:
        description "chapters/2/script-ch2_4.rpy:379 あ、シエスタ、ありがとう。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "あ、シエスタ、ありがとう。" timeout 60.0
        assert "あ、シエスタ、ありがとう。"
    testcase d_0470:
        description "chapters/2/script-ch2_4.rpy:387 すみません、シエスタさん。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "すみません、シエスタさん。" timeout 60.0
        assert "すみません、シエスタさん。"
    testcase d_0471:
        description "chapters/2/script-ch2_4.rpy:390 いえいえ。わたし、サイトさんにご飯を用意するのは慣れてますから。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "いえいえ。わたし、サイトさんにご飯を用意するのは慣れてますから。" timeout 60.0
        assert "いえいえ。わたし、サイトさんにご飯を用意するのは慣れてますから。"
    testcase d_0472:
        description "chapters/2/script-ch2_4.rpy:393 へええ、そうなんですか。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "へええ、そうなんですか。" timeout 60.0
        assert "へええ、そうなんですか。"
    testcase d_0473:
        description "chapters/2/script-ch2_4.rpy:396 ええ、そうなんですよ。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "ええ、そうなんですよ。" timeout 60.0
        assert "ええ、そうなんですよ。"
    testcase d_0474:
        description "chapters/2/script-ch2_4.rpy:398 （……なんか、なごやかなはずなのに妙に空気が重いな）"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "（……なんか、なごやかなはずなのに妙に空気が重いな）" timeout 60.0
        assert "（……なんか、なごやかなはずなのに妙に空気が重いな）"
    testcase d_0475:
        description "chapters/2/script-ch2_4.rpy:401 それじゃ、いただきます。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "それじゃ、いただきます。" timeout 60.0
        assert "それじゃ、いただきます。"
    testcase d_0476:
        description "chapters/2/script-ch2_4.rpy:404 ああ、無理に動くなよ。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "ああ、無理に動くなよ。" timeout 60.0
        assert "ああ、無理に動くなよ。"
    testcase d_0477:
        description "chapters/2/script-ch2_4.rpy:407 ううん、これくらいなら平気です。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "ううん、これくらいなら平気です。" timeout 60.0
        assert "ううん、これくらいなら平気です。"
    testcase d_0478:
        description "chapters/2/script-ch2_4.rpy:410 つってもな……。じゃ、俺が食べさせてあげるか。ほら、あーん。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "つってもな……。じゃ、俺が食べさせてあげるか。ほら、あーん。" timeout 60.0
        assert "つってもな……。じゃ、俺が食べさせてあげるか。ほら、あーん。"
    testcase d_0479:
        description "chapters/2/script-ch2_4.rpy:414 え……。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "え……。" timeout 60.0
        assert "え……。"
    testcase d_0480:
        description "chapters/2/script-ch2_4.rpy:417 ……っ！？"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "……っ！？" timeout 60.0
        assert "……っ！？"
    testcase d_0481:
        description "chapters/2/script-ch2_4.rpy:421 ちょ、ちょっとぉ！？サイト！あんたなにやってるのっ！？"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "ちょ、ちょっとぉ！？サイト！あんたなにやってるのっ！？" timeout 60.0
        assert "ちょ、ちょっとぉ！？サイト！あんたなにやってるのっ！？"
    testcase d_0482:
        description "chapters/2/script-ch2_4.rpy:425 なにって、夕食。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "なにって、夕食。" timeout 60.0
        assert "なにって、夕食。"
    testcase d_0483:
        description "chapters/2/script-ch2_4.rpy:428 そうじゃなくて！なによ、その『あーん』って！"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "そうじゃなくて！なによ、その『あーん』って！" timeout 60.0
        assert "そうじゃなくて！なによ、その『あーん』って！"
    testcase d_0484:
        description "chapters/2/script-ch2_4.rpy:431 え？なんか変か？"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "え？なんか変か？" timeout 60.0
        assert "え？なんか変か？"
    testcase d_0485:
        description "chapters/2/script-ch2_4.rpy:435 変だってば！"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "変だってば！" timeout 60.0
        assert "変だってば！"
    testcase d_0486:
        description "chapters/2/script-ch2_4.rpy:439 平賀くん、優しい……。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "平賀くん、優しい……。" timeout 60.0
        assert "平賀くん、優しい……。"
    testcase d_0487:
        description "chapters/2/script-ch2_4.rpy:443 なによ、そのべったり甘やかしな態度！わたしには、一度だってそんな素振り見せたことなんてな"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "なによ、そのべったり甘やかしな態度！わたしには、一度だってそんな素振り見せたことなんてないのに！" timeout 60.0
        assert "なによ、そのべったり甘やかしな態度！わたしには、一度だってそんな素振り見せたことなんてないのに！"
    testcase d_0488:
        description "chapters/2/script-ch2_4.rpy:447 だっておまえ、いつだってピンピンしてるじゃん。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "だっておまえ、いつだってピンピンしてるじゃん。" timeout 60.0
        assert "だっておまえ、いつだってピンピンしてるじゃん。"
    testcase d_0489:
        description "chapters/2/script-ch2_4.rpy:451 あの、そういう問題ではないと思いますけど……。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "あの、そういう問題ではないと思いますけど……。" timeout 60.0
        assert "あの、そういう問題ではないと思いますけど……。"
    testcase d_0490:
        description "chapters/2/script-ch2_4.rpy:455 ええと、ルイズ？"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "ええと、ルイズ？" timeout 60.0
        assert "ええと、ルイズ？"
    testcase d_0491:
        description "chapters/2/script-ch2_4.rpy:465 はあ！？なんでそうなるのよ！"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "はあ！？なんでそうなるのよ！" timeout 60.0
        assert "はあ！？なんでそうなるのよ！"
    testcase d_0492:
        description "chapters/2/script-ch2_4.rpy:469 だって、なんかずっとイライラしてるし。夕食は済ませたと思ってたけど、おなか空いてて怒りっ"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "だって、なんかずっとイライラしてるし。夕食は済ませたと思ってたけど、おなか空いてて怒りっぽくなってるんじゃないのか。" timeout 60.0
        assert "だって、なんかずっとイライラしてるし。夕食は済ませたと思ってたけど、おなか空いてて怒りっぽくなってるんじゃないのか。"
    testcase d_0493:
        description "chapters/2/script-ch2_4.rpy:472 夕食はとっくに済ませたわよ！"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "夕食はとっくに済ませたわよ！" timeout 60.0
        assert "夕食はとっくに済ませたわよ！"
    testcase d_0494:
        description "chapters/2/script-ch2_4.rpy:475 そうなのか？なのにそんなにいらついてるってことは……ダイエットでもしてるのか？"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "そうなのか？なのにそんなにいらついてるってことは……ダイエットでもしてるのか？" timeout 60.0
        assert "そうなのか？なのにそんなにいらついてるってことは……ダイエットでもしてるのか？"
    testcase d_0495:
        description "chapters/2/script-ch2_4.rpy:479 は？ダイエット？"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "は？ダイエット？" timeout 60.0
        assert "は？ダイエット？"
    testcase d_0496:
        description "chapters/2/script-ch2_4.rpy:482 やめた方がいいぞ。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "やめた方がいいぞ。" timeout 60.0
        assert "やめた方がいいぞ。"
    testcase d_0497:
        description "chapters/2/script-ch2_4.rpy:485 無理に食事を抜いても、体を壊したり精神の安定に悪影響が出たりとロクなことがないからな。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "無理に食事を抜いても、体を壊したり精神の安定に悪影響が出たりとロクなことがないからな。" timeout 60.0
        assert "無理に食事を抜いても、体を壊したり精神の安定に悪影響が出たりとロクなことがないからな。"
    testcase d_0498:
        description "chapters/2/script-ch2_4.rpy:489 違ーう！そんなのやってない！"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "違ーう！そんなのやってない！" timeout 60.0
        assert "違ーう！そんなのやってない！"
    testcase d_0499:
        description "chapters/2/script-ch2_4.rpy:493 ならいいんだけど。だいたい、今のままで十分イケてるんだから、余計なことしてリバウンドとか"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "ならいいんだけど。だいたい、今のままで十分イケてるんだから、余計なことしてリバウンドとかきたら悲惨だぞ。" timeout 60.0
        assert "ならいいんだけど。だいたい、今のままで十分イケてるんだから、余計なことしてリバウンドとかきたら悲惨だぞ。"
    testcase d_0500:
        description "chapters/2/script-ch2_4.rpy:497 ええっと……。だーかーらー、なんの話をしてるのよ、もう。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "ええっと……。だーかーらー、なんの話をしてるのよ、もう。" timeout 60.0
        assert "ええっと……。だーかーらー、なんの話をしてるのよ、もう。"
    testcase d_0501:
        description "chapters/2/script-ch2_4.rpy:508 はあ！？な、な、なんでそうなるのよ！"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "はあ！？な、な、なんでそうなるのよ！" timeout 60.0
        assert "はあ！？な、な、なんでそうなるのよ！"
    testcase d_0502:
        description "chapters/2/script-ch2_4.rpy:515 あ、違うのか。なんか、そこにこだわってるように見えたから。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "あ、違うのか。なんか、そこにこだわってるように見えたから。" timeout 60.0
        assert "あ、違うのか。なんか、そこにこだわってるように見えたから。"
    testcase d_0503:
        description "chapters/2/script-ch2_4.rpy:519 それとこれとは別でしょ、別っ！なんでわたしがあんたにご飯食べさせてもらわなくちゃいけない"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "それとこれとは別でしょ、別っ！なんでわたしがあんたにご飯食べさせてもらわなくちゃいけないのよ！" timeout 60.0
        assert "それとこれとは別でしょ、別っ！なんでわたしがあんたにご飯食べさせてもらわなくちゃいけないのよ！"
    testcase d_0504:
        description "chapters/2/script-ch2_4.rpy:523 そうだよなあ。俺もそう思う。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "そうだよなあ。俺もそう思う。" timeout 60.0
        assert "そうだよなあ。俺もそう思う。"
    testcase d_0505:
        description "chapters/2/script-ch2_4.rpy:526 ……分かればいいのよ。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "……分かればいいのよ。" timeout 60.0
        assert "……分かればいいのよ。"
    testcase d_0506:
        description "chapters/2/script-ch2_4.rpy:537 はあ！？なんでそうなるのよ！"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "はあ！？なんでそうなるのよ！" timeout 60.0
        assert "はあ！？なんでそうなるのよ！"
    testcase d_0507:
        description "chapters/2/script-ch2_4.rpy:543 だって、なんかずっとイライラしてるし。ひょっとして、おまえもベッドで寝てたいのかなーと思"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "だって、なんかずっとイライラしてるし。ひょっとして、おまえもベッドで寝てたいのかなーと思ったんだが。" timeout 60.0
        assert "だって、なんかずっとイライラしてるし。ひょっとして、おまえもベッドで寝てたいのかなーと思ったんだが。"
    testcase d_0508:
        description "chapters/2/script-ch2_4.rpy:547 ……確かに、あんたと話をしてると頭痛くなってくるけどね。仮病使ってまで寝ていたくないわよ"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "……確かに、あんたと話をしてると頭痛くなってくるけどね。仮病使ってまで寝ていたくないわよ、わたし。" timeout 60.0
        assert "……確かに、あんたと話をしてると頭痛くなってくるけどね。仮病使ってまで寝ていたくないわよ、わたし。"
    testcase d_0509:
        description "chapters/2/script-ch2_4.rpy:551 ……あら、そうなんですか。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "……あら、そうなんですか。" timeout 60.0
        assert "……あら、そうなんですか。"
    testcase d_0510:
        description "chapters/2/script-ch2_4.rpy:555 そうよ。わたしはね。"
        $ qa_reset_state()
        run Jump("ch2_4_dinner")
        advance until "そうよ。わたしはね。" timeout 60.0
        assert "そうよ。わたしはね。"
    testcase d_0511:
        description "chapters/2/script-ch2_4.rpy:563 別に、変な意味はないよ？春奈は病人なんだし、面倒を見るくらい普通にするだろ？"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "別に、変な意味はないよ？春奈は病人なんだし、面倒を見るくらい普通にするだろ？" timeout 60.0
        assert "別に、変な意味はないよ？春奈は病人なんだし、面倒を見るくらい普通にするだろ？"
    testcase d_0512:
        description "chapters/2/script-ch2_4.rpy:567 病人だったら、なんでもしてあげるって言うの？"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "病人だったら、なんでもしてあげるって言うの？" timeout 60.0
        assert "病人だったら、なんでもしてあげるって言うの？"
    testcase d_0513:
        description "chapters/2/script-ch2_4.rpy:571 そこまでは言わねーけど。なんで、病人の面倒見て、おまえが怒るんだよ。"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "そこまでは言わねーけど。なんで、病人の面倒見て、おまえが怒るんだよ。" timeout 60.0
        assert "そこまでは言わねーけど。なんで、病人の面倒見て、おまえが怒るんだよ。"
    testcase d_0514:
        description "chapters/2/script-ch2_4.rpy:575 ……っ、だって！"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "……っ、だって！" timeout 60.0
        assert "……っ、だって！"
    testcase d_0515:
        description "chapters/2/script-ch2_4.rpy:579 いいかげんにしてください。"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "いいかげんにしてください。" timeout 60.0
        assert "いいかげんにしてください。"
    testcase d_0516:
        description "chapters/2/script-ch2_4.rpy:585 春奈……。"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "春奈……。" timeout 60.0
        assert "春奈……。"
    testcase d_0517:
        description "chapters/2/script-ch2_4.rpy:588 平賀くんは、別にルイズさんの道具ではありません。それは一番ルイズさんが知っているはずでし"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "平賀くんは、別にルイズさんの道具ではありません。それは一番ルイズさんが知っているはずでしょ？" timeout 60.0
        assert "平賀くんは、別にルイズさんの道具ではありません。それは一番ルイズさんが知っているはずでしょ？"
    testcase d_0518:
        description "chapters/2/script-ch2_4.rpy:592 あ……あんたに、そんなこと好き勝手に言われる筋合いはないわよっ！"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "あ……あんたに、そんなこと好き勝手に言われる筋合いはないわよっ！" timeout 60.0
        assert "あ……あんたに、そんなこと好き勝手に言われる筋合いはないわよっ！"
    testcase d_0519:
        description "chapters/2/script-ch2_4.rpy:595 それに、何よ！病気病気って、そんなに病気が偉いわけ？サイトなんて知らないんだから！"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "それに、何よ！病気病気って、そんなに病気が偉いわけ？サイトなんて知らないんだから！" timeout 60.0
        assert "それに、何よ！病気病気って、そんなに病気が偉いわけ？サイトなんて知らないんだから！"
    testcase d_0520:
        description "chapters/2/script-ch2_4.rpy:598 あ、おい、ルイズ！"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "あ、おい、ルイズ！" timeout 60.0
        assert "あ、おい、ルイズ！"
    testcase d_0521:
        description "chapters/2/script-ch2_4.rpy:602 バカ犬！バカ使い魔！バカサイト！"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "バカ犬！バカ使い魔！バカサイト！" timeout 60.0
        assert "バカ犬！バカ使い魔！バカサイト！"
    testcase d_0522:
        description "chapters/2/script-ch2_4.rpy:606 もう、知らないんだから！"
        $ qa_reset_state()
        run Jump("ch2_4_after")
        advance until "もう、知らないんだから！" timeout 60.0
        assert "もう、知らないんだから！"
    testcase d_0523:
        description "chapters/2/script-ch2_4b.rpy:11 さっきの騒ぎがあったから、なんとなく学院全体がざわついてる感じだな。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "さっきの騒ぎがあったから、なんとなく学院全体がざわついてる感じだな。" timeout 60.0
        assert "さっきの騒ぎがあったから、なんとなく学院全体がざわついてる感じだな。"
    testcase d_0524:
        description "chapters/2/script-ch2_4b.rpy:14 そりゃまあ、仕方ねえだろ。あんな派手な騒ぎじゃ、直接見てなくたって音は聞こえるだろうしよ"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "そりゃまあ、仕方ねえだろ。あんな派手な騒ぎじゃ、直接見てなくたって音は聞こえるだろうしよぉ。" timeout 60.0
        assert "そりゃまあ、仕方ねえだろ。あんな派手な騒ぎじゃ、直接見てなくたって音は聞こえるだろうしよぉ。"
    testcase d_0525:
        description "chapters/2/script-ch2_4b.rpy:18 サイト！"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "サイト！" timeout 60.0
        assert "サイト！"
    testcase d_0526:
        description "chapters/2/script-ch2_4b.rpy:23 うん？"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "うん？" timeout 60.0
        assert "うん？"
    testcase d_0527:
        description "chapters/2/script-ch2_4b.rpy:26 どこをほっつき歩いてるのかと思ったら、こんなところにいたのね。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "どこをほっつき歩いてるのかと思ったら、こんなところにいたのね。" timeout 60.0
        assert "どこをほっつき歩いてるのかと思ったら、こんなところにいたのね。"
    testcase d_0528:
        description "chapters/2/script-ch2_4b.rpy:29 まったく、ご主人様を離れてプラプラ行動するなんて、一体なにを考えてるのよ。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "まったく、ご主人様を離れてプラプラ行動するなんて、一体なにを考えてるのよ。" timeout 60.0
        assert "まったく、ご主人様を離れてプラプラ行動するなんて、一体なにを考えてるのよ。"
    testcase d_0529:
        description "chapters/2/script-ch2_4b.rpy:33 だって、あの爆弾使いが、いつまたやって来るか分かんないんだぜ。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "だって、あの爆弾使いが、いつまたやって来るか分かんないんだぜ。" timeout 60.0
        assert "だって、あの爆弾使いが、いつまたやって来るか分かんないんだぜ。"
    testcase d_0530:
        description "chapters/2/script-ch2_4b.rpy:36 そのためにも、誰かが見回った方が良いと思ったんだよ。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "そのためにも、誰かが見回った方が良いと思ったんだよ。" timeout 60.0
        assert "そのためにも、誰かが見回った方が良いと思ったんだよ。"
    testcase d_0531:
        description "chapters/2/script-ch2_4b.rpy:40 それは分かってるけど……、だったらわたしに一言相談くらいしなさいよ。どこに行ったのか心配"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "それは分かってるけど……、だったらわたしに一言相談くらいしなさいよ。どこに行ったのか心配しちゃうでしょ？" timeout 60.0
        assert "それは分かってるけど……、だったらわたしに一言相談くらいしなさいよ。どこに行ったのか心配しちゃうでしょ？"
    testcase d_0532:
        description "chapters/2/script-ch2_4b.rpy:44 ええと、それは悪かった。ごめん。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "ええと、それは悪かった。ごめん。" timeout 60.0
        assert "ええと、それは悪かった。ごめん。"
    testcase d_0533:
        description "chapters/2/script-ch2_4b.rpy:48 本当だったらあんな怪しい連中、わたしの魔法で吹き飛ばして捕まえちゃうのに。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "本当だったらあんな怪しい連中、わたしの魔法で吹き飛ばして捕まえちゃうのに。" timeout 60.0
        assert "本当だったらあんな怪しい連中、わたしの魔法で吹き飛ばして捕まえちゃうのに。"
    testcase d_0534:
        description "chapters/2/script-ch2_4b.rpy:51 いやいや、おめえが魔法で吹っ飛ばしたら、相手の命が危ねえって。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "いやいや、おめえが魔法で吹っ飛ばしたら、相手の命が危ねえって。" timeout 60.0
        assert "いやいや、おめえが魔法で吹っ飛ばしたら、相手の命が危ねえって。"
    testcase d_0535:
        description "chapters/2/script-ch2_4b.rpy:55 第一、おまえの魔法は他には知られちゃいけないんだろ？そんなポンポン使っちゃ駄目だって。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "第一、おまえの魔法は他には知られちゃいけないんだろ？そんなポンポン使っちゃ駄目だって。" timeout 60.0
        assert "第一、おまえの魔法は他には知られちゃいけないんだろ？そんなポンポン使っちゃ駄目だって。"
    testcase d_0536:
        description "chapters/2/script-ch2_4b.rpy:59 サイトに言われなくても、分かってるわよ。『虚無』のことは、誰にも言っちゃいけないってこと"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "サイトに言われなくても、分かってるわよ。『虚無』のことは、誰にも言っちゃいけないってことは。" timeout 60.0
        assert "サイトに言われなくても、分かってるわよ。『虚無』のことは、誰にも言っちゃいけないってことは。"
    testcase d_0537:
        description "chapters/2/script-ch2_4b.rpy:63 でも、わたしが魔法をうまく使えないってみんな思ってる。みんなにとってわたしは『ゼロのルイ"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "でも、わたしが魔法をうまく使えないってみんな思ってる。みんなにとってわたしは『ゼロのルイズ』なの。" timeout 60.0
        assert "でも、わたしが魔法をうまく使えないってみんな思ってる。みんなにとってわたしは『ゼロのルイズ』なの。"
    testcase d_0538:
        description "chapters/2/script-ch2_4b.rpy:67 ルイズ……。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "ルイズ……。" timeout 60.0
        assert "ルイズ……。"
    testcase d_0539:
        description "chapters/2/script-ch2_4b.rpy:74 俺が知ってるから。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "俺が知ってるから。" timeout 60.0
        assert "俺が知ってるから。"
    testcase d_0540:
        description "chapters/2/script-ch2_4b.rpy:77 な、なによ急に。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "な、なによ急に。" timeout 60.0
        assert "な、なによ急に。"
    testcase d_0541:
        description "chapters/2/script-ch2_4b.rpy:83 この世界の誰が知らなくたって、俺が知ってるだろ？だから、そんな顔すんなよ。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "この世界の誰が知らなくたって、俺が知ってるだろ？だから、そんな顔すんなよ。" timeout 60.0
        assert "この世界の誰が知らなくたって、俺が知ってるだろ？だから、そんな顔すんなよ。"
    testcase d_0542:
        description "chapters/2/script-ch2_4b.rpy:87 さ……サイト？"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "さ……サイト？" timeout 60.0
        assert "さ……サイト？"
    testcase d_0543:
        description "chapters/2/script-ch2_4b.rpy:91 だから、そんな泣きそうな顔をするなって。ルイズらしくもない。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "だから、そんな泣きそうな顔をするなって。ルイズらしくもない。" timeout 60.0
        assert "だから、そんな泣きそうな顔をするなって。ルイズらしくもない。"
    testcase d_0544:
        description "chapters/2/script-ch2_4b.rpy:95 だっ、誰が泣きそうな顔だって言うのよ！そんなことないんだから！"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "だっ、誰が泣きそうな顔だって言うのよ！そんなことないんだから！" timeout 60.0
        assert "だっ、誰が泣きそうな顔だって言うのよ！そんなことないんだから！"
    testcase d_0545:
        description "chapters/2/script-ch2_4b.rpy:101 そんなこと気にすんな。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "そんなこと気にすんな。" timeout 60.0
        assert "そんなこと気にすんな。"
    testcase d_0546:
        description "chapters/2/script-ch2_4b.rpy:104 ……ずいぶんと気楽に言ってくれるじゃない。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "……ずいぶんと気楽に言ってくれるじゃない。" timeout 60.0
        assert "……ずいぶんと気楽に言ってくれるじゃない。"
    testcase d_0547:
        description "chapters/2/script-ch2_4b.rpy:111 気楽じゃねーって。そりゃま、俺には貴族様のメンツなんてもんは理解できないけどさ。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "気楽じゃねーって。そりゃま、俺には貴族様のメンツなんてもんは理解できないけどさ。" timeout 60.0
        assert "気楽じゃねーって。そりゃま、俺には貴族様のメンツなんてもんは理解できないけどさ。"
    testcase d_0548:
        description "chapters/2/script-ch2_4b.rpy:115 おまえが『ゼロのルイズ』なんかじゃないってことを、おまえ自身が知ってるんじゃないか。ほか"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "おまえが『ゼロのルイズ』なんかじゃないってことを、おまえ自身が知ってるんじゃないか。ほかの連中が何を言おうと、それは確かだろ。" timeout 60.0
        assert "おまえが『ゼロのルイズ』なんかじゃないってことを、おまえ自身が知ってるんじゃないか。ほかの連中が何を言おうと、それは確かだろ。"
    testcase d_0549:
        description "chapters/2/script-ch2_4b.rpy:119 うん……そうね。それは、そう。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "うん……そうね。それは、そう。" timeout 60.0
        assert "うん……そうね。それは、そう。"
    testcase d_0550:
        description "chapters/2/script-ch2_4b.rpy:125 いつか、言える日が来るさ。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "いつか、言える日が来るさ。" timeout 60.0
        assert "いつか、言える日が来るさ。"
    testcase d_0551:
        description "chapters/2/script-ch2_4b.rpy:128 え……？"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "え……？" timeout 60.0
        assert "え……？"
    testcase d_0552:
        description "chapters/2/script-ch2_4b.rpy:132 今のところ、この国での『虚無』の使い手はおまえだけで……、"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "今のところ、この国での『虚無』の使い手はおまえだけで……、" timeout 60.0
        assert "今のところ、この国での『虚無』の使い手はおまえだけで……、"
    testcase d_0553:
        description "chapters/2/script-ch2_4b.rpy:135 それを知られたらおまえが悪いことに利用されちゃうかもしれないから、内緒にしなきゃならない"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "それを知られたらおまえが悪いことに利用されちゃうかもしれないから、内緒にしなきゃならないってことだろ？" timeout 60.0
        assert "それを知られたらおまえが悪いことに利用されちゃうかもしれないから、内緒にしなきゃならないってことだろ？"
    testcase d_0554:
        description "chapters/2/script-ch2_4b.rpy:138 え、ええ。姫さまはそう言ってたけど……。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "え、ええ。姫さまはそう言ってたけど……。" timeout 60.0
        assert "え、ええ。姫さまはそう言ってたけど……。"
    testcase d_0555:
        description "chapters/2/script-ch2_4b.rpy:142 それってつまり、おまえを利用しようなんて考えるやつらがいなくなれば、堂々と名乗れるってこ"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "それってつまり、おまえを利用しようなんて考えるやつらがいなくなれば、堂々と名乗れるってことだよな？" timeout 60.0
        assert "それってつまり、おまえを利用しようなんて考えるやつらがいなくなれば、堂々と名乗れるってことだよな？"
    testcase d_0556:
        description "chapters/2/script-ch2_4b.rpy:145 え、ええ。理屈ではそうなるけど。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "え、ええ。理屈ではそうなるけど。" timeout 60.0
        assert "え、ええ。理屈ではそうなるけど。"
    testcase d_0557:
        description "chapters/2/script-ch2_4b.rpy:149 んじゃ、おまえがするべきなのは、魔法の腕を磨いて強くなることじゃないか？それで、お姫さま"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "んじゃ、おまえがするべきなのは、魔法の腕を磨いて強くなることじゃないか？それで、お姫さまの役に立てば万事ＯＫだろ。" timeout 60.0
        assert "んじゃ、おまえがするべきなのは、魔法の腕を磨いて強くなることじゃないか？それで、お姫さまの役に立てば万事ＯＫだろ。"
    testcase d_0558:
        description "chapters/2/script-ch2_4b.rpy:152 ……あんたの話を聞いてると、世界がすごく単純に思えてくるわ。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "……あんたの話を聞いてると、世界がすごく単純に思えてくるわ。" timeout 60.0
        assert "……あんたの話を聞いてると、世界がすごく単純に思えてくるわ。"
    testcase d_0559:
        description "chapters/2/script-ch2_4b.rpy:156 なんだ、そりゃ。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "なんだ、そりゃ。" timeout 60.0
        assert "なんだ、そりゃ。"
    testcase d_0560:
        description "chapters/2/script-ch2_4b.rpy:159 そんなに簡単にいけば、苦労はしないってこと。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "そんなに簡単にいけば、苦労はしないってこと。" timeout 60.0
        assert "そんなに簡単にいけば、苦労はしないってこと。"
    testcase d_0561:
        description "chapters/2/script-ch2_4b.rpy:163 なんか、うまくごまかされたような気がするけど、今度からちゃんとわたしに話しなさいよ。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "なんか、うまくごまかされたような気がするけど、今度からちゃんとわたしに話しなさいよ。" timeout 60.0
        assert "なんか、うまくごまかされたような気がするけど、今度からちゃんとわたしに話しなさいよ。"
    testcase d_0562:
        description "chapters/2/script-ch2_4b.rpy:166 ああ、分かった。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "ああ、分かった。" timeout 60.0
        assert "ああ、分かった。"
    testcase d_0563:
        description "chapters/2/script-ch2_4b.rpy:169 それじゃ、わたしは部屋に戻るから。あんたは頑張って見回りなさい。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "それじゃ、わたしは部屋に戻るから。あんたは頑張って見回りなさい。" timeout 60.0
        assert "それじゃ、わたしは部屋に戻るから。あんたは頑張って見回りなさい。"
    testcase d_0564:
        description "chapters/2/script-ch2_4b.rpy:172 了解。しっかり見回るさ。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until "了解。しっかり見回るさ。" timeout 60.0
        assert "了解。しっかり見回るさ。"
    testcase d_0565:
        description "chapters/2/script-ch2_4b.rpy:182 ここは特に異常は無いみたいだな……。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "ここは特に異常は無いみたいだな……。" timeout 60.0
        assert "ここは特に異常は無いみたいだな……。"
    testcase d_0566:
        description "chapters/2/script-ch2_4b.rpy:186 あ、サイトさん！"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "あ、サイトさん！" timeout 60.0
        assert "あ、サイトさん！"
    testcase d_0567:
        description "chapters/2/script-ch2_4b.rpy:191 あ、やあシエスタ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "あ、やあシエスタ。" timeout 60.0
        assert "あ、やあシエスタ。"
    testcase d_0568:
        description "chapters/2/script-ch2_4b.rpy:194 良かったあ、サイトさん無事だったんですね。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "良かったあ、サイトさん無事だったんですね。" timeout 60.0
        assert "良かったあ、サイトさん無事だったんですね。"
    testcase d_0569:
        description "chapters/2/script-ch2_4b.rpy:198 へ？無事って？"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "へ？無事って？" timeout 60.0
        assert "へ？無事って？"
    testcase d_0570:
        description "chapters/2/script-ch2_4b.rpy:202 さっき、外でなんだか大きな爆発音がしたじゃないですか。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "さっき、外でなんだか大きな爆発音がしたじゃないですか。" timeout 60.0
        assert "さっき、外でなんだか大きな爆発音がしたじゃないですか。"
    testcase d_0571:
        description "chapters/2/script-ch2_4b.rpy:205 そしたら、学院の先生方が『平民は外に出ないように』って言われて……。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "そしたら、学院の先生方が『平民は外に出ないように』って言われて……。" timeout 60.0
        assert "そしたら、学院の先生方が『平民は外に出ないように』って言われて……。"
    testcase d_0572:
        description "chapters/2/script-ch2_4b.rpy:208 ですから、外でいったい何が起きたのか分からなくって。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "ですから、外でいったい何が起きたのか分からなくって。" timeout 60.0
        assert "ですから、外でいったい何が起きたのか分からなくって。"
    testcase d_0573:
        description "chapters/2/script-ch2_4b.rpy:211 もしサイトさんの身になにかあったら、どうしようって、心配で心配で……。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "もしサイトさんの身になにかあったら、どうしようって、心配で心配で……。" timeout 60.0
        assert "もしサイトさんの身になにかあったら、どうしようって、心配で心配で……。"
    testcase d_0574:
        description "chapters/2/script-ch2_4b.rpy:215 俺は、見てのとおり大丈夫。今は、危険がないかどうか見回りしてるところなんだ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "俺は、見てのとおり大丈夫。今は、危険がないかどうか見回りしてるところなんだ。" timeout 60.0
        assert "俺は、見てのとおり大丈夫。今は、危険がないかどうか見回りしてるところなんだ。"
    testcase d_0575:
        description "chapters/2/script-ch2_4b.rpy:219 そうなんですか。サイトさん、やっぱり頼りになります。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "そうなんですか。サイトさん、やっぱり頼りになります。" timeout 60.0
        assert "そうなんですか。サイトさん、やっぱり頼りになります。"
    testcase d_0576:
        description "chapters/2/script-ch2_4b.rpy:222 そ、そうかな？あはは……。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "そ、そうかな？あはは……。" timeout 60.0
        assert "そ、そうかな？あはは……。"
    testcase d_0577:
        description "chapters/2/script-ch2_4b.rpy:226 でも、いったい、なにが起きたんでしょう。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "でも、いったい、なにが起きたんでしょう。" timeout 60.0
        assert "でも、いったい、なにが起きたんでしょう。"
    testcase d_0578:
        description "chapters/2/script-ch2_4b.rpy:229 ああ、それは……。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "ああ、それは……。" timeout 60.0
        assert "ああ、それは……。"
    testcase d_0579:
        description "chapters/2/script-ch2_4b.rpy:236 怪しい奴が侵入したんだ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "怪しい奴が侵入したんだ。" timeout 60.0
        assert "怪しい奴が侵入したんだ。"
    testcase d_0580:
        description "chapters/2/script-ch2_4b.rpy:239 怪しい奴？"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "怪しい奴？" timeout 60.0
        assert "怪しい奴？"
    testcase d_0581:
        description "chapters/2/script-ch2_4b.rpy:243 うん。昨日、春奈を連れて行こうとした奴と、その仲間で爆弾を使う奴。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "うん。昨日、春奈を連れて行こうとした奴と、その仲間で爆弾を使う奴。" timeout 60.0
        assert "うん。昨日、春奈を連れて行こうとした奴と、その仲間で爆弾を使う奴。"
    testcase d_0582:
        description "chapters/2/script-ch2_4b.rpy:247 そんな人達が学院の敷地に侵入してきたんですか！"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "そんな人達が学院の敷地に侵入してきたんですか！" timeout 60.0
        assert "そんな人達が学院の敷地に侵入してきたんですか！"
    testcase d_0583:
        description "chapters/2/script-ch2_4b.rpy:250 ああ、うん。俺やルイズ達でやっつけたんだけど、逃げられちまってさ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "ああ、うん。俺やルイズ達でやっつけたんだけど、逃げられちまってさ。" timeout 60.0
        assert "ああ、うん。俺やルイズ達でやっつけたんだけど、逃げられちまってさ。"
    testcase d_0584:
        description "chapters/2/script-ch2_4b.rpy:253 だから、こうしてまた来たりしてないかどうか、見回ってるんだよ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "だから、こうしてまた来たりしてないかどうか、見回ってるんだよ。" timeout 60.0
        assert "だから、こうしてまた来たりしてないかどうか、見回ってるんだよ。"
    testcase d_0585:
        description "chapters/2/script-ch2_4b.rpy:257 そうだったんですか。さすがですね、サイトさん。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "そうだったんですか。さすがですね、サイトさん。" timeout 60.0
        assert "そうだったんですか。さすがですね、サイトさん。"
    testcase d_0586:
        description "chapters/2/script-ch2_4b.rpy:260 いや、そんなたいしたことじゃないから。俺、これくらいしかできないからさ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "いや、そんなたいしたことじゃないから。俺、これくらいしかできないからさ。" timeout 60.0
        assert "いや、そんなたいしたことじゃないから。俺、これくらいしかできないからさ。"
    testcase d_0587:
        description "chapters/2/script-ch2_4b.rpy:264 いいえ、それってたいしたことですよ。なのに、それを誇ったりせずに……、奥ゆかしいんですね"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "いいえ、それってたいしたことですよ。なのに、それを誇ったりせずに……、奥ゆかしいんですね、サイトさんって。" timeout 60.0
        assert "いいえ、それってたいしたことですよ。なのに、それを誇ったりせずに……、奥ゆかしいんですね、サイトさんって。"
    testcase d_0588:
        description "chapters/2/script-ch2_4b.rpy:268 あ、いや、ははは……。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "あ、いや、ははは……。" timeout 60.0
        assert "あ、いや、ははは……。"
    testcase d_0589:
        description "chapters/2/script-ch2_4b.rpy:270 （あんまりべた褒めされると、照れるなあ）"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "（あんまりべた褒めされると、照れるなあ）" timeout 60.0
        assert "（あんまりべた褒めされると、照れるなあ）"
    testcase d_0590:
        description "chapters/2/script-ch2_4b.rpy:276 ルイズの奴がまたやらかしたんだ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "ルイズの奴がまたやらかしたんだ。" timeout 60.0
        assert "ルイズの奴がまたやらかしたんだ。"
    testcase d_0591:
        description "chapters/2/script-ch2_4b.rpy:279 まあ、ミス・ヴァリエールが？"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "まあ、ミス・ヴァリエールが？" timeout 60.0
        assert "まあ、ミス・ヴァリエールが？"
    testcase d_0592:
        description "chapters/2/script-ch2_4b.rpy:283 そうそう、あいつってばまた派手に魔法を暴走させてさあ。中庭に大穴を空けちまったんだ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "そうそう、あいつってばまた派手に魔法を暴走させてさあ。中庭に大穴を空けちまったんだ。" timeout 60.0
        assert "そうそう、あいつってばまた派手に魔法を暴走させてさあ。中庭に大穴を空けちまったんだ。"
    testcase d_0593:
        description "chapters/2/script-ch2_4b.rpy:287 あらあら。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "あらあら。" timeout 60.0
        assert "あらあら。"
    testcase d_0594:
        description "chapters/2/script-ch2_4b.rpy:290 なもんで、今、外じゃ中庭を元通りに戻してる最中だからさ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "なもんで、今、外じゃ中庭を元通りに戻してる最中だからさ。" timeout 60.0
        assert "なもんで、今、外じゃ中庭を元通りに戻してる最中だからさ。"
    testcase d_0595:
        description "chapters/2/script-ch2_4b.rpy:293 あそこ通ると足下危ないから、外に出ないようにって言ってるんじゃないかな。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "あそこ通ると足下危ないから、外に出ないようにって言ってるんじゃないかな。" timeout 60.0
        assert "あそこ通ると足下危ないから、外に出ないようにって言ってるんじゃないかな。"
    testcase d_0596:
        description "chapters/2/script-ch2_4b.rpy:297 今の、嘘なんでしょ？"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "今の、嘘なんでしょ？" timeout 60.0
        assert "今の、嘘なんでしょ？"
    testcase d_0597:
        description "chapters/2/script-ch2_4b.rpy:300 な、なんで？どうしてそう思うのかな？"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "な、なんで？どうしてそう思うのかな？" timeout 60.0
        assert "な、なんで？どうしてそう思うのかな？"
    testcase d_0598:
        description "chapters/2/script-ch2_4b.rpy:304 だって、もしさっきの爆発がミス・ヴァリエールのしわざなら、サイトさんが見回る必要なんてな"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "だって、もしさっきの爆発がミス・ヴァリエールのしわざなら、サイトさんが見回る必要なんてないじゃないですか。" timeout 60.0
        assert "だって、もしさっきの爆発がミス・ヴァリエールのしわざなら、サイトさんが見回る必要なんてないじゃないですか。"
    testcase d_0599:
        description "chapters/2/script-ch2_4b.rpy:307 サイトさん、わたしを心配させないために、わざとそんな嘘を言ったんでしょ？"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "サイトさん、わたしを心配させないために、わざとそんな嘘を言ったんでしょ？" timeout 60.0
        assert "サイトさん、わたしを心配させないために、わざとそんな嘘を言ったんでしょ？"
    testcase d_0600:
        description "chapters/2/script-ch2_4b.rpy:311 うーん、完全にお見通しか。ごめん、シエスタ。君の言うとおり、今のは全部嘘。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "うーん、完全にお見通しか。ごめん、シエスタ。君の言うとおり、今のは全部嘘。" timeout 60.0
        assert "うーん、完全にお見通しか。ごめん、シエスタ。君の言うとおり、今のは全部嘘。"
    testcase d_0601:
        description "chapters/2/script-ch2_4b.rpy:315 うふふ……。サイトさん、優しいんですね。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "うふふ……。サイトさん、優しいんですね。" timeout 60.0
        assert "うふふ……。サイトさん、優しいんですね。"
    testcase d_0602:
        description "chapters/2/script-ch2_4b.rpy:320 あ、いや。たいしたことじゃ、ないから。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "あ、いや。たいしたことじゃ、ないから。" timeout 60.0
        assert "あ、いや。たいしたことじゃ、ないから。"
    testcase d_0603:
        description "chapters/2/script-ch2_4b.rpy:326 俺にも分からないんだ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "俺にも分からないんだ。" timeout 60.0
        assert "俺にも分からないんだ。"
    testcase d_0604:
        description "chapters/2/script-ch2_4b.rpy:329 そうなんですか?"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "そうなんですか?" timeout 60.0
        assert "そうなんですか?"
    testcase d_0605:
        description "chapters/2/script-ch2_4b.rpy:335 外ですごい爆発が起きたのは知ってるけど、実際になにが起きてたのかまでは、あいにく見てなか"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "外ですごい爆発が起きたのは知ってるけど、実際になにが起きてたのかまでは、あいにく見てなかったから……。" timeout 60.0
        assert "外ですごい爆発が起きたのは知ってるけど、実際になにが起きてたのかまでは、あいにく見てなかったから……。"
    testcase d_0606:
        description "chapters/2/script-ch2_4b.rpy:338 そうなんですか。いったい、なにがあったんでしょう。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "そうなんですか。いったい、なにがあったんでしょう。" timeout 60.0
        assert "そうなんですか。いったい、なにがあったんでしょう。"
    testcase d_0607:
        description "chapters/2/script-ch2_4b.rpy:341 それは分からないけど、もし事故とかじゃなくて誰か怪しい奴が忍び込んだりしたせいだったら大"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "それは分からないけど、もし事故とかじゃなくて誰か怪しい奴が忍び込んだりしたせいだったら大変だからさ。" timeout 60.0
        assert "それは分からないけど、もし事故とかじゃなくて誰か怪しい奴が忍び込んだりしたせいだったら大変だからさ。"
    testcase d_0608:
        description "chapters/2/script-ch2_4b.rpy:344 こうして見回ってるんだ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "こうして見回ってるんだ。" timeout 60.0
        assert "こうして見回ってるんだ。"
    testcase d_0609:
        description "chapters/2/script-ch2_4b.rpy:347 そうなんですか。大変ですね、サイトさんも。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "そうなんですか。大変ですね、サイトさんも。" timeout 60.0
        assert "そうなんですか。大変ですね、サイトさんも。"
    testcase d_0610:
        description "chapters/2/script-ch2_4b.rpy:351 いや、俺ってばこれくらいしかできないから。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "いや、俺ってばこれくらいしかできないから。" timeout 60.0
        assert "いや、俺ってばこれくらいしかできないから。"
    testcase d_0611:
        description "chapters/2/script-ch2_4b.rpy:355 いいんですよ。人は、自分にできることをするためにいるんです。わたしは、そう思ってます。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "いいんですよ。人は、自分にできることをするためにいるんです。わたしは、そう思ってます。" timeout 60.0
        assert "いいんですよ。人は、自分にできることをするためにいるんです。わたしは、そう思ってます。"
    testcase d_0612:
        description "chapters/2/script-ch2_4b.rpy:359 うん、そうだな。さすがシエスタだ。いいこと言うなあ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "うん、そうだな。さすがシエスタだ。いいこと言うなあ。" timeout 60.0
        assert "うん、そうだな。さすがシエスタだ。いいこと言うなあ。"
    testcase d_0613:
        description "chapters/2/script-ch2_4b.rpy:363 やだ、そんなたいしたことじゃないですよ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "やだ、そんなたいしたことじゃないですよ。" timeout 60.0
        assert "やだ、そんなたいしたことじゃないですよ。"
    testcase d_0614:
        description "chapters/2/script-ch2_4b.rpy:368 それじゃ、もし見かけない人や、挙動が不審な人を見たら、俺や学院の先生に知らせてくれないか"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "それじゃ、もし見かけない人や、挙動が不審な人を見たら、俺や学院の先生に知らせてくれないか？" timeout 60.0
        assert "それじゃ、もし見かけない人や、挙動が不審な人を見たら、俺や学院の先生に知らせてくれないか？"
    testcase d_0615:
        description "chapters/2/script-ch2_4b.rpy:371 はい、分かりました。サイトさんも、お気をつけて。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "はい、分かりました。サイトさんも、お気をつけて。" timeout 60.0
        assert "はい、分かりました。サイトさんも、お気をつけて。"
    testcase d_0616:
        description "chapters/2/script-ch2_4b.rpy:374 ありがとう。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until "ありがとう。" timeout 60.0
        assert "ありがとう。"
    testcase d_0617:
        description "chapters/2/script-ch2_4c.rpy:12 さっきの騒ぎのせいで、人はほとんどいないな。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "さっきの騒ぎのせいで、人はほとんどいないな。" timeout 60.0
        assert "さっきの騒ぎのせいで、人はほとんどいないな。"
    testcase d_0618:
        description "chapters/2/script-ch2_4c.rpy:15 ごく普通の連中にすりゃ、わざわざやっかいごとに首突っ込もうなんて思うわけねえさ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "ごく普通の連中にすりゃ、わざわざやっかいごとに首突っ込もうなんて思うわけねえさ。" timeout 60.0
        assert "ごく普通の連中にすりゃ、わざわざやっかいごとに首突っ込もうなんて思うわけねえさ。"
    testcase d_0619:
        description "chapters/2/script-ch2_4c.rpy:18 ま、それもそうだな。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "ま、それもそうだな。" timeout 60.0
        assert "ま、それもそうだな。"
    testcase d_0620:
        description "chapters/2/script-ch2_4c.rpy:21 その貴重な例外が、相棒だったりするけどな。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "その貴重な例外が、相棒だったりするけどな。" timeout 60.0
        assert "その貴重な例外が、相棒だったりするけどな。"
    testcase d_0621:
        description "chapters/2/script-ch2_4c.rpy:25 うるさい。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "うるさい。" timeout 60.0
        assert "うるさい。"
    testcase d_0622:
        description "chapters/2/script-ch2_4c.rpy:29 あら、ダーリンじゃない。どうしたの、こんなところで。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "あら、ダーリンじゃない。どうしたの、こんなところで。" timeout 60.0
        assert "あら、ダーリンじゃない。どうしたの、こんなところで。"
    testcase d_0623:
        description "chapters/2/script-ch2_4c.rpy:35 キュルケ？なんでこんなところにいるんだ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "キュルケ？なんでこんなところにいるんだ。" timeout 60.0
        assert "キュルケ？なんでこんなところにいるんだ。"
    testcase d_0624:
        description "chapters/2/script-ch2_4c.rpy:38 ダーリンこそ、こんなところで何してるの？"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "ダーリンこそ、こんなところで何してるの？" timeout 60.0
        assert "ダーリンこそ、こんなところで何してるの？"
    testcase d_0625:
        description "chapters/2/script-ch2_4c.rpy:41 さっきの連中がまたやって来ないか心配なんで、ちょっと見回りしてたんだ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "さっきの連中がまたやって来ないか心配なんで、ちょっと見回りしてたんだ。" timeout 60.0
        assert "さっきの連中がまたやって来ないか心配なんで、ちょっと見回りしてたんだ。"
    testcase d_0626:
        description "chapters/2/script-ch2_4c.rpy:45 へえ、さすがダーリン。勇ましいところもシビレルわ！"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "へえ、さすがダーリン。勇ましいところもシビレルわ！" timeout 60.0
        assert "へえ、さすがダーリン。勇ましいところもシビレルわ！"
    testcase d_0627:
        description "chapters/2/script-ch2_4c.rpy:48 そういうキュルケこそ、どうして戻って来たんだ？あいつらがまだいるかもしれないだろ？"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "そういうキュルケこそ、どうして戻って来たんだ？あいつらがまだいるかもしれないだろ？" timeout 60.0
        assert "そういうキュルケこそ、どうして戻って来たんだ？あいつらがまだいるかもしれないだろ？"
    testcase d_0628:
        description "chapters/2/script-ch2_4c.rpy:52 あら、心配してくれるの？嬉しいわ、ダーリン。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "あら、心配してくれるの？嬉しいわ、ダーリン。" timeout 60.0
        assert "あら、心配してくれるの？嬉しいわ、ダーリン。"
    testcase d_0629:
        description "chapters/2/script-ch2_4c.rpy:56 あのな……。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "あのな……。" timeout 60.0
        assert "あのな……。"
    testcase d_0630:
        description "chapters/2/script-ch2_4c.rpy:63 誰がいたって心配するさ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "誰がいたって心配するさ。" timeout 60.0
        assert "誰がいたって心配するさ。"
    testcase d_0631:
        description "chapters/2/script-ch2_4c.rpy:66 あら、残念。できればわたしだけ心配してほしいんだけどなぁ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "あら、残念。できればわたしだけ心配してほしいんだけどなぁ。" timeout 60.0
        assert "あら、残念。できればわたしだけ心配してほしいんだけどなぁ。"
    testcase d_0632:
        description "chapters/2/script-ch2_4c.rpy:69 そんなことできるわけないだろ。少なくとも知ってる連中がいたら、誰だって心配するよ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "そんなことできるわけないだろ。少なくとも知ってる連中がいたら、誰だって心配するよ。" timeout 60.0
        assert "そんなことできるわけないだろ。少なくとも知ってる連中がいたら、誰だって心配するよ。"
    testcase d_0633:
        description "chapters/2/script-ch2_4c.rpy:73 ふーん、ダーリンったら、本当に懐が広いのね。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "ふーん、ダーリンったら、本当に懐が広いのね。" timeout 60.0
        assert "ふーん、ダーリンったら、本当に懐が広いのね。"
    testcase d_0634:
        description "chapters/2/script-ch2_4c.rpy:77 そうなんですか?"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "そうなんですか?" timeout 60.0
        assert "そうなんですか?"
    testcase d_0635:
        description "chapters/2/script-ch2_4c.rpy:81 そうよ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "そうよ。" timeout 60.0
        assert "そうよ。"
    testcase d_0636:
        description "chapters/2/script-ch2_4c.rpy:87 キュルケだから心配なんだ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "キュルケだから心配なんだ。" timeout 60.0
        assert "キュルケだから心配なんだ。"
    testcase d_0637:
        description "chapters/2/script-ch2_4c.rpy:90 あら、素直じゃない。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "あら、素直じゃない。" timeout 60.0
        assert "あら、素直じゃない。"
    testcase d_0638:
        description "chapters/2/script-ch2_4c.rpy:95 少しは真剣に聞けよ。キュルケが強いのは知ってるけど、相手は正体不明の相手だぞ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "少しは真剣に聞けよ。キュルケが強いのは知ってるけど、相手は正体不明の相手だぞ。" timeout 60.0
        assert "少しは真剣に聞けよ。キュルケが強いのは知ってるけど、相手は正体不明の相手だぞ。"
    testcase d_0639:
        description "chapters/2/script-ch2_4c.rpy:99 油断はしていないわ。いつだって、戦いはあるものだもの。でも、ダーリンの素直な気持ちが嬉し"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "油断はしていないわ。いつだって、戦いはあるものだもの。でも、ダーリンの素直な気持ちが嬉しいわ。" timeout 60.0
        assert "油断はしていないわ。いつだって、戦いはあるものだもの。でも、ダーリンの素直な気持ちが嬉しいわ。"
    testcase d_0640:
        description "chapters/2/script-ch2_4c.rpy:105 はあ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "はあ。" timeout 60.0
        assert "はあ。"
    testcase d_0641:
        description "chapters/2/script-ch2_4c.rpy:109 自分を大切に思ってくれるナイトに、嬉しく思わない女の子はいないわよ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "自分を大切に思ってくれるナイトに、嬉しく思わない女の子はいないわよ。" timeout 60.0
        assert "自分を大切に思ってくれるナイトに、嬉しく思わない女の子はいないわよ。"
    testcase d_0642:
        description "chapters/2/script-ch2_4c.rpy:115 別にキュルケの心配はしてない。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "別にキュルケの心配はしてない。" timeout 60.0
        assert "別にキュルケの心配はしてない。"
    testcase d_0643:
        description "chapters/2/script-ch2_4c.rpy:119 なによ、それ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "なによ、それ。" timeout 60.0
        assert "なによ、それ。"
    testcase d_0644:
        description "chapters/2/script-ch2_4c.rpy:125 だって、キュルケは俺が会った魔法使いの中でも、結構強いほうだろ。心配をするほうが失礼じゃ"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "だって、キュルケは俺が会った魔法使いの中でも、結構強いほうだろ。心配をするほうが失礼じゃないのか？" timeout 60.0
        assert "だって、キュルケは俺が会った魔法使いの中でも、結構強いほうだろ。心配をするほうが失礼じゃないのか？"
    testcase d_0645:
        description "chapters/2/script-ch2_4c.rpy:128 その評価はまあ妥当だけど、だからってそういう言い方は失礼よ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "その評価はまあ妥当だけど、だからってそういう言い方は失礼よ。" timeout 60.0
        assert "その評価はまあ妥当だけど、だからってそういう言い方は失礼よ。"
    testcase d_0646:
        description "chapters/2/script-ch2_4c.rpy:132 うっ。そ、そっか。ごめん。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "うっ。そ、そっか。ごめん。" timeout 60.0
        assert "うっ。そ、そっか。ごめん。"
    testcase d_0647:
        description "chapters/2/script-ch2_4c.rpy:136 いいけどね。今後は気をつけてほしいわ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "いいけどね。今後は気をつけてほしいわ。" timeout 60.0
        assert "いいけどね。今後は気をつけてほしいわ。"
    testcase d_0648:
        description "chapters/2/script-ch2_4c.rpy:139 はい。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0649:
        description "chapters/2/script-ch2_4c.rpy:144 結局、キュルケはなんでここにいるんだ？"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "結局、キュルケはなんでここにいるんだ？" timeout 60.0
        assert "結局、キュルケはなんでここにいるんだ？"
    testcase d_0650:
        description "chapters/2/script-ch2_4c.rpy:147 さっきの連中の手がかりが、少しでも残していないかなぁっと思って。ちょっと調べてたのよ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "さっきの連中の手がかりが、少しでも残していないかなぁっと思って。ちょっと調べてたのよ。" timeout 60.0
        assert "さっきの連中の手がかりが、少しでも残していないかなぁっと思って。ちょっと調べてたのよ。"
    testcase d_0651:
        description "chapters/2/script-ch2_4c.rpy:150 それで、何か分かったのか？キュルケ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "それで、何か分かったのか？キュルケ。" timeout 60.0
        assert "それで、何か分かったのか？キュルケ。"
    testcase d_0652:
        description "chapters/2/script-ch2_4c.rpy:153 さっきの爆発だけど、爆弾が使われ、魔法を使われた痕跡はないってことくらいかしら。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "さっきの爆発だけど、爆弾が使われ、魔法を使われた痕跡はないってことくらいかしら。" timeout 60.0
        assert "さっきの爆発だけど、爆弾が使われ、魔法を使われた痕跡はないってことくらいかしら。"
    testcase d_0653:
        description "chapters/2/script-ch2_4c.rpy:156 もっとも、ミスタ・コルベールが、辺りの土を自分の研究室に持って行ってたから、そちらでも何"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "もっとも、ミスタ・コルベールが、辺りの土を自分の研究室に持って行ってたから、そちらでも何か調べるつもりなんでしょうね。" timeout 60.0
        assert "もっとも、ミスタ・コルベールが、辺りの土を自分の研究室に持って行ってたから、そちらでも何か調べるつもりなんでしょうね。"
    testcase d_0654:
        description "chapters/2/script-ch2_4c.rpy:159 そうか。なにか分かったら、俺にも教えてくれよな。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "そうか。なにか分かったら、俺にも教えてくれよな。" timeout 60.0
        assert "そうか。なにか分かったら、俺にも教えてくれよな。"
    testcase d_0655:
        description "chapters/2/script-ch2_4c.rpy:163 分かったわ。ダーリンも、見回り頑張ってね。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until "分かったわ。ダーリンも、見回り頑張ってね。" timeout 60.0
        assert "分かったわ。ダーリンも、見回り頑張ってね。"
    testcase d_0656:
        description "chapters/2/script-ch2_4c.rpy:173 ここは、特に被害はなかったみたいだな。って、タバサがいる。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "ここは、特に被害はなかったみたいだな。って、タバサがいる。" timeout 60.0
        assert "ここは、特に被害はなかったみたいだな。って、タバサがいる。"
    testcase d_0657:
        description "chapters/2/script-ch2_4c.rpy:180 （なんか、ごく普通に本を読んでるな。　さっきの騒ぎなんて、　まるでなかったみたいだ）"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "（なんか、ごく普通に本を読んでるな。　さっきの騒ぎなんて、　まるでなかったみたいだ）" timeout 60.0
        assert "（なんか、ごく普通に本を読んでるな。　さっきの騒ぎなんて、　まるでなかったみたいだ）"
    testcase d_0658:
        description "chapters/2/script-ch2_4c.rpy:183 なあ、タバサ。教室の方は大丈夫だったのか？"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "なあ、タバサ。教室の方は大丈夫だったのか？" timeout 60.0
        assert "なあ、タバサ。教室の方は大丈夫だったのか？"
    testcase d_0659:
        description "chapters/2/script-ch2_4c.rpy:186 ……大丈夫って？"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "……大丈夫って？" timeout 60.0
        assert "……大丈夫って？"
    testcase d_0660:
        description "chapters/2/script-ch2_4c.rpy:189 さっきの爆発だよ。ほら、外ですごい音がしただろ。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "さっきの爆発だよ。ほら、外ですごい音がしただろ。" timeout 60.0
        assert "さっきの爆発だよ。ほら、外ですごい音がしただろ。"
    testcase d_0661:
        description "chapters/2/script-ch2_4c.rpy:192 ……（コクリ）"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "……（コクリ）" timeout 60.0
        assert "……（コクリ）"
    testcase d_0662:
        description "chapters/2/script-ch2_4c.rpy:195 タバサはなんともなかった？"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "タバサはなんともなかった？" timeout 60.0
        assert "タバサはなんともなかった？"
    testcase d_0663:
        description "chapters/2/script-ch2_4c.rpy:198 ……ええ。どうして？"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "……ええ。どうして？" timeout 60.0
        assert "……ええ。どうして？"
    testcase d_0664:
        description "chapters/2/script-ch2_4c.rpy:201 どうして、って……？"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "どうして、って……？" timeout 60.0
        assert "どうして、って……？"
    testcase d_0665:
        description "chapters/2/script-ch2_4c.rpy:204 ……どうしてそんなことを聞くの？"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "……どうしてそんなことを聞くの？" timeout 60.0
        assert "……どうしてそんなことを聞くの？"
    testcase d_0666:
        description "chapters/2/script-ch2_4c.rpy:207 だって……。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "だって……。" timeout 60.0
        assert "だって……。"
    testcase d_0667:
        description "chapters/2/script-ch2_4c.rpy:214 タバサのことが心配だったから。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "タバサのことが心配だったから。" timeout 60.0
        assert "タバサのことが心配だったから。"
    testcase d_0668:
        description "chapters/2/script-ch2_4c.rpy:217 ......ほおお。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "......ほおお。" timeout 60.0
        assert "......ほおお。"
    testcase d_0669:
        description "chapters/2/script-ch2_4c.rpy:224 ……うん。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "……うん。" timeout 60.0
        assert "……うん。"
    testcase d_0670:
        description "chapters/2/script-ch2_4c.rpy:226 （ここまで見事にスルーされると、　いっそ清々しい気分になるなー……）"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "（ここまで見事にスルーされると、　いっそ清々しい気分になるなー……）" timeout 60.0
        assert "（ここまで見事にスルーされると、　いっそ清々しい気分になるなー……）"
    testcase d_0671:
        description "chapters/2/script-ch2_4c.rpy:229 ……なぜ？"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "……なぜ？" timeout 60.0
        assert "……なぜ？"
    testcase d_0672:
        description "chapters/2/script-ch2_4c.rpy:232 な……！"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0673:
        description "chapters/2/script-ch2_4c.rpy:236 （ええと、気のせいじゃないよな）"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "（ええと、気のせいじゃないよな）" timeout 60.0
        assert "（ええと、気のせいじゃないよな）"
    testcase d_0674:
        description "chapters/2/script-ch2_4c.rpy:240 なぜって言われても……気になったからかな。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "なぜって言われても……気になったからかな。" timeout 60.0
        assert "なぜって言われても……気になったからかな。"
    testcase d_0675:
        description "chapters/2/script-ch2_4c.rpy:243 ......ほおお。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "......ほおお。" timeout 60.0
        assert "......ほおお。"
    testcase d_0676:
        description "chapters/2/script-ch2_4c.rpy:246 ああ。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "ああ。" timeout 60.0
        assert "ああ。"
    testcase d_0677:
        description "chapters/2/script-ch2_4c.rpy:251 （ええと、ええと……。　どうリアクションしていいか分かんねえよ！）"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "（ええと、ええと……。　どうリアクションしていいか分かんねえよ！）" timeout 60.0
        assert "（ええと、ええと……。　どうリアクションしていいか分かんねえよ！）"
    testcase d_0678:
        description "chapters/2/script-ch2_4c.rpy:253 （嫌われてるわけじゃなさそうだけど……）"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "（嫌われてるわけじゃなさそうだけど……）" timeout 60.0
        assert "（嫌われてるわけじゃなさそうだけど……）"
    testcase d_0679:
        description "chapters/2/script-ch2_4c.rpy:259 教室にいたみんなが心配だったから。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "教室にいたみんなが心配だったから。" timeout 60.0
        assert "教室にいたみんなが心配だったから。"
    testcase d_0680:
        description "chapters/2/script-ch2_4c.rpy:262 ……みんな無事。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "……みんな無事。" timeout 60.0
        assert "……みんな無事。"
    testcase d_0681:
        description "chapters/2/script-ch2_4c.rpy:273 （ううっ、間がもたない）"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "（ううっ、間がもたない）" timeout 60.0
        assert "（ううっ、間がもたない）"
    testcase d_0682:
        description "chapters/2/script-ch2_4c.rpy:279 特に意味はない。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "特に意味はない。" timeout 60.0
        assert "特に意味はない。"
    testcase d_0683:
        description "chapters/2/script-ch2_4c.rpy:282 ......ほおお。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "......ほおお。" timeout 60.0
        assert "......ほおお。"
    testcase d_0684:
        description "chapters/2/script-ch2_4c.rpy:288 う、うん。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "う、うん。" timeout 60.0
        assert "う、うん。"
    testcase d_0685:
        description "chapters/2/script-ch2_4c.rpy:296 ......なによ。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "......なによ。" timeout 60.0
        assert "......なによ。"
    testcase d_0686:
        description "chapters/2/script-ch2_4c.rpy:300 いや、特には……なにも。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "いや、特には……なにも。" timeout 60.0
        assert "いや、特には……なにも。"
    testcase d_0687:
        description "chapters/2/script-ch2_4c.rpy:302 （なんだか知らないけど、機嫌悪いのかな。　それとも、読書の邪魔ってことか）"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "（なんだか知らないけど、機嫌悪いのかな。　それとも、読書の邪魔ってことか）" timeout 60.0
        assert "（なんだか知らないけど、機嫌悪いのかな。　それとも、読書の邪魔ってことか）"
    testcase d_0688:
        description "chapters/2/script-ch2_4c.rpy:305 えーと、邪魔したかな。悪かった。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "えーと、邪魔したかな。悪かった。" timeout 60.0
        assert "えーと、邪魔したかな。悪かった。"
    testcase d_0689:
        description "chapters/2/script-ch2_4c.rpy:309 ……それで、何をしてるの？"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "……それで、何をしてるの？" timeout 60.0
        assert "……それで、何をしてるの？"
    testcase d_0690:
        description "chapters/2/script-ch2_4c.rpy:313 へ？あ、ええと、学院内を見回ってるんだけど。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "へ？あ、ええと、学院内を見回ってるんだけど。" timeout 60.0
        assert "へ？あ、ええと、学院内を見回ってるんだけど。"
    testcase d_0691:
        description "chapters/2/script-ch2_4c.rpy:316 ……そう。頑張って。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "……そう。頑張って。" timeout 60.0
        assert "……そう。頑張って。"
    testcase d_0692:
        description "chapters/2/script-ch2_4c.rpy:319 そ、そっか。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "そ、そっか。" timeout 60.0
        assert "そ、そっか。"
    testcase d_0693:
        description "chapters/2/script-ch2_4c.rpy:323 ううーむ。なんだかよく分からないけど、ここが異常なしってのはよく分かった。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "ううーむ。なんだかよく分からないけど、ここが異常なしってのはよく分かった。" timeout 60.0
        assert "ううーむ。なんだかよく分からないけど、ここが異常なしってのはよく分かった。"
    testcase d_0694:
        description "chapters/2/script-ch2_4c.rpy:327 あの娘っこが気づいてない可能性の方が高ぇんじゃねえのか？"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "あの娘っこが気づいてない可能性の方が高ぇんじゃねえのか？" timeout 60.0
        assert "あの娘っこが気づいてない可能性の方が高ぇんじゃねえのか？"
    testcase d_0695:
        description "chapters/2/script-ch2_4c.rpy:331 ……俺はタバサを信じるよ。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "……俺はタバサを信じるよ。" timeout 60.0
        assert "……俺はタバサを信じるよ。"
    testcase d_0696:
        description "chapters/2/script-ch2_4c.rpy:335 なんか目が泳いでるぜ、相棒。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "なんか目が泳いでるぜ、相棒。" timeout 60.0
        assert "なんか目が泳いでるぜ、相棒。"
    testcase d_0697:
        description "chapters/2/script-ch2_4c.rpy:346 さて、と。それじゃ、そろそろ移動するか。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until "さて、と。それじゃ、そろそろ移動するか。" timeout 60.0
        assert "さて、と。それじゃ、そろそろ移動するか。"
    testcase d_0698:
        description "chapters/2/script-ch2_4c.rpy:357 きゃっ！？"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "きゃっ！？" timeout 60.0
        assert "きゃっ！？"
    testcase d_0699:
        description "chapters/2/script-ch2_4c.rpy:360 うわっ!?"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "うわっ!?" timeout 60.0
        assert "うわっ!?"
    testcase d_0700:
        description "chapters/2/script-ch2_4c.rpy:363 あ、平賀くん。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "あ、平賀くん。" timeout 60.0
        assert "あ、平賀くん。"
    testcase d_0701:
        description "chapters/2/script-ch2_4c.rpy:368 ごめん。驚かせちゃったな。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "ごめん。驚かせちゃったな。" timeout 60.0
        assert "ごめん。驚かせちゃったな。"
    testcase d_0702:
        description "chapters/2/script-ch2_4c.rpy:371 あ、ううん。急にドアが開いたからちょっと驚いただけ。でも、どうしたの？"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "あ、ううん。急にドアが開いたからちょっと驚いただけ。でも、どうしたの？" timeout 60.0
        assert "あ、ううん。急にドアが開いたからちょっと驚いただけ。でも、どうしたの？"
    testcase d_0703:
        description "chapters/2/script-ch2_4c.rpy:374 ああ、さっき、大きな音がしただろ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "ああ、さっき、大きな音がしただろ。" timeout 60.0
        assert "ああ、さっき、大きな音がしただろ。"
    testcase d_0704:
        description "chapters/2/script-ch2_4c.rpy:377 ええ。花火みたいな大きな音がしたけど。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "ええ。花火みたいな大きな音がしたけど。" timeout 60.0
        assert "ええ。花火みたいな大きな音がしたけど。"
    testcase d_0705:
        description "chapters/2/script-ch2_4c.rpy:380 実は、中庭の方で爆発があってさ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "実は、中庭の方で爆発があってさ。" timeout 60.0
        assert "実は、中庭の方で爆発があってさ。"
    testcase d_0706:
        description "chapters/2/script-ch2_4c.rpy:383 爆発！？"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "爆発！？" timeout 60.0
        assert "爆発！？"
    testcase d_0707:
        description "chapters/2/script-ch2_4c.rpy:386 うん。……その、昨日きみを狙ってきた連中が、学院に入り込んできたんだ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "うん。……その、昨日きみを狙ってきた連中が、学院に入り込んできたんだ。" timeout 60.0
        assert "うん。……その、昨日きみを狙ってきた連中が、学院に入り込んできたんだ。"
    testcase d_0708:
        description "chapters/2/script-ch2_4c.rpy:389 そう……、なんだ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "そう……、なんだ。" timeout 60.0
        assert "そう……、なんだ。"
    testcase d_0709:
        description "chapters/2/script-ch2_4c.rpy:392 一応、追い払ったけど……。ひょっとしたらまた来るかもしれないから、学院内を見回ってたんだ"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "一応、追い払ったけど……。ひょっとしたらまた来るかもしれないから、学院内を見回ってたんだ。" timeout 60.0
        assert "一応、追い払ったけど……。ひょっとしたらまた来るかもしれないから、学院内を見回ってたんだ。"
    testcase d_0710:
        description "chapters/2/script-ch2_4c.rpy:395 あ……うん、分かった。平賀くん、私注意することあるかな……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "あ……うん、分かった。平賀くん、私注意することあるかな……。" timeout 60.0
        assert "あ……うん、分かった。平賀くん、私注意することあるかな……。"
    testcase d_0711:
        description "chapters/2/script-ch2_4c.rpy:398 そうだなあ……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "そうだなあ……。" timeout 60.0
        assert "そうだなあ……。"
    testcase d_0712:
        description "chapters/2/script-ch2_4c.rpy:404 とりあえず春奈が無事で良かった。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "とりあえず春奈が無事で良かった。" timeout 60.0
        assert "とりあえず春奈が無事で良かった。"
    testcase d_0713:
        description "chapters/2/script-ch2_4c.rpy:408 へ?"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0714:
        description "chapters/2/script-ch2_4c.rpy:414 あいつら春奈を狙ってたろ？見つかってたら大変だと思ってさあ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "あいつら春奈を狙ってたろ？見つかってたら大変だと思ってさあ。" timeout 60.0
        assert "あいつら春奈を狙ってたろ？見つかってたら大変だと思ってさあ。"
    testcase d_0715:
        description "chapters/2/script-ch2_4c.rpy:417 平賀くん……心配してくれたんだ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "平賀くん……心配してくれたんだ。" timeout 60.0
        assert "平賀くん……心配してくれたんだ。"
    testcase d_0716:
        description "chapters/2/script-ch2_4c.rpy:420 そりゃするさ。当然だろ？"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "そりゃするさ。当然だろ？" timeout 60.0
        assert "そりゃするさ。当然だろ？"
    testcase d_0717:
        description "chapters/2/script-ch2_4c.rpy:423 ……ありがとう。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "……ありがとう。" timeout 60.0
        assert "……ありがとう。"
    testcase d_0718:
        description "chapters/2/script-ch2_4c.rpy:430 ほかの人に見つからないようにな。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "ほかの人に見つからないようにな。" timeout 60.0
        assert "ほかの人に見つからないようにな。"
    testcase d_0719:
        description "chapters/2/script-ch2_4c.rpy:433 うん、それは気をつける。学院の人に見つかったらいけないって、シエスタさんにも注意されてる"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "うん、それは気をつける。学院の人に見つかったらいけないって、シエスタさんにも注意されてるもの。" timeout 60.0
        assert "うん、それは気をつける。学院の人に見つかったらいけないって、シエスタさんにも注意されてるもの。"
    testcase d_0720:
        description "chapters/2/script-ch2_4c.rpy:436 それならいいけど……。ここの人達は魔法を使うから見た目で判断しちゃだめだぞ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "それならいいけど……。ここの人達は魔法を使うから見た目で判断しちゃだめだぞ。" timeout 60.0
        assert "それならいいけど……。ここの人達は魔法を使うから見た目で判断しちゃだめだぞ。"
    testcase d_0721:
        description "chapters/2/script-ch2_4c.rpy:440 うん……、気をつける。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "うん……、気をつける。" timeout 60.0
        assert "うん……、気をつける。"
    testcase d_0722:
        description "chapters/2/script-ch2_4c.rpy:447 おとなしくしててくれよ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "おとなしくしててくれよ。" timeout 60.0
        assert "おとなしくしててくれよ。"
    testcase d_0723:
        description "chapters/2/script-ch2_4c.rpy:450 え、うん。私、言われたとおりに、この部屋からは出ないつもりだし。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "え、うん。私、言われたとおりに、この部屋からは出ないつもりだし。" timeout 60.0
        assert "え、うん。私、言われたとおりに、この部屋からは出ないつもりだし。"
    testcase d_0724:
        description "chapters/2/script-ch2_4c.rpy:453 そっか、なら大丈夫だな。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "そっか、なら大丈夫だな。" timeout 60.0
        assert "そっか、なら大丈夫だな。"
    testcase d_0725:
        description "chapters/2/script-ch2_4c.rpy:456 いや、どうも俺のまわりにいる女の子って、すぐに突っ走るタイプが多いからさ。なんだか心配に"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "いや、どうも俺のまわりにいる女の子って、すぐに突っ走るタイプが多いからさ。なんだか心配になっちゃって。" timeout 60.0
        assert "いや、どうも俺のまわりにいる女の子って、すぐに突っ走るタイプが多いからさ。なんだか心配になっちゃって。"
    testcase d_0726:
        description "chapters/2/script-ch2_4c.rpy:459 平賀くん……。そんなにいっぱい、女の子と付き合ってるの？"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "平賀くん……。そんなにいっぱい、女の子と付き合ってるの？" timeout 60.0
        assert "平賀くん……。そんなにいっぱい、女の子と付き合ってるの？"
    testcase d_0727:
        description "chapters/2/script-ch2_4c.rpy:464 い、いや……。別に付き合ってなんかいないよ。ルイズとか、基本的に俺を使い魔扱いだし。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "い、いや……。別に付き合ってなんかいないよ。ルイズとか、基本的に俺を使い魔扱いだし。" timeout 60.0
        assert "い、いや……。別に付き合ってなんかいないよ。ルイズとか、基本的に俺を使い魔扱いだし。"
    testcase d_0728:
        description "chapters/2/script-ch2_4c.rpy:467 でも……。なんだかいろんな女の子達と親しそうだし……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "でも……。なんだかいろんな女の子達と親しそうだし……。" timeout 60.0
        assert "でも……。なんだかいろんな女の子達と親しそうだし……。"
    testcase d_0729:
        description "chapters/2/script-ch2_4c.rpy:470 そ、そうかな……。はははははっ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "そ、そうかな……。はははははっ。" timeout 60.0
        assert "そ、そうかな……。はははははっ。"
    testcase d_0730:
        description "chapters/2/script-ch2_4c.rpy:473 ふうん……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "ふうん……。" timeout 60.0
        assert "ふうん……。"
    testcase d_0731:
        description "chapters/2/script-ch2_4c.rpy:477 とにかく、この部屋から出ないで。知らない奴が呼んだら返事しちゃ駄目だからな。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "とにかく、この部屋から出ないで。知らない奴が呼んだら返事しちゃ駄目だからな。" timeout 60.0
        assert "とにかく、この部屋から出ないで。知らない奴が呼んだら返事しちゃ駄目だからな。"
    testcase d_0732:
        description "chapters/2/script-ch2_4c.rpy:480 はい、分かりました。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "はい、分かりました。" timeout 60.0
        assert "はい、分かりました。"
    testcase d_0733:
        description "chapters/2/script-ch2_4c.rpy:483 んじゃ、俺はほかのところも見回りに行くから。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "んじゃ、俺はほかのところも見回りに行くから。" timeout 60.0
        assert "んじゃ、俺はほかのところも見回りに行くから。"
    testcase d_0734:
        description "chapters/2/script-ch2_4c.rpy:486 平賀くんも気をつけてね。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "平賀くんも気をつけてね。" timeout 60.0
        assert "平賀くんも気をつけてね。"
    testcase d_0735:
        description "chapters/2/script-ch2_4c.rpy:489 ああ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until "ああ。" timeout 60.0
        assert "ああ。"
    testcase d_0736:
        description "chapters/2/script-ch2_5.rpy:16 ルイズ……。どうしたんだ、いったい？"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "ルイズ……。どうしたんだ、いったい？" timeout 60.0
        assert "ルイズ……。どうしたんだ、いったい？"
    testcase d_0737:
        description "chapters/2/script-ch2_5.rpy:27 え、ええと……。俺、まずいことしたのかな。"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "え、ええと……。俺、まずいことしたのかな。" timeout 60.0
        assert "え、ええと……。俺、まずいことしたのかな。"
    testcase d_0738:
        description "chapters/2/script-ch2_5.rpy:31 わたし、行ってきます。"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "わたし、行ってきます。" timeout 60.0
        assert "わたし、行ってきます。"
    testcase d_0739:
        description "chapters/2/script-ch2_5.rpy:35 行くって……？"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "行くって……？" timeout 60.0
        assert "行くって……？"
    testcase d_0740:
        description "chapters/2/script-ch2_5.rpy:38 ミス・ヴァリエールを探しに……です。たぶん、サイトさんよりは、わたしがお話したほうが良い"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "ミス・ヴァリエールを探しに……です。たぶん、サイトさんよりは、わたしがお話したほうが良いと思いますし。" timeout 60.0
        assert "ミス・ヴァリエールを探しに……です。たぶん、サイトさんよりは、わたしがお話したほうが良いと思いますし。"
    testcase d_0741:
        description "chapters/2/script-ch2_5.rpy:41 探して、呼んできますから。サイトさんは、ここで待っててください。"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "探して、呼んできますから。サイトさんは、ここで待っててください。" timeout 60.0
        assert "探して、呼んできますから。サイトさんは、ここで待っててください。"
    testcase d_0742:
        description "chapters/2/script-ch2_5.rpy:45 あ、シエスタ……。"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "あ、シエスタ……。" timeout 60.0
        assert "あ、シエスタ……。"
    testcase d_0743:
        description "chapters/2/script-ch2_5.rpy:51 それじゃあ、俺もルイズを探しに行くか……。シエスタにはああ言われたけど、なんか、俺が原因"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "それじゃあ、俺もルイズを探しに行くか……。シエスタにはああ言われたけど、なんか、俺が原因のような気がするし……。" timeout 60.0
        assert "それじゃあ、俺もルイズを探しに行くか……。シエスタにはああ言われたけど、なんか、俺が原因のような気がするし……。"
    testcase d_0744:
        description "chapters/2/script-ch2_5.rpy:55 待って！"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "待って！" timeout 60.0
        assert "待って！"
    testcase d_0745:
        description "chapters/2/script-ch2_5.rpy:58 春奈？"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "春奈？" timeout 60.0
        assert "春奈？"
    testcase d_0746:
        description "chapters/2/script-ch2_5.rpy:61 行かないで、平賀くん。私を１人にしないで……。"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "行かないで、平賀くん。私を１人にしないで……。" timeout 60.0
        assert "行かないで、平賀くん。私を１人にしないで……。"
    testcase d_0747:
        description "chapters/2/script-ch2_5.rpy:64 春奈……。"
        $ qa_reset_state()
        run Jump("ch2_5")
        advance until "春奈……。" timeout 60.0
        assert "春奈……。"
    testcase d_0748:
        description "chapters/2/script-ch2_5.rpy:75 私を置いていくの……？また、私１人……。"
        $ qa_reset_state()
        run Jump("ch2_5_chase")
        advance until "私を置いていくの……？また、私１人……。" timeout 60.0
        assert "私を置いていくの……？また、私１人……。"
    testcase d_0749:
        description "chapters/2/script-ch2_5.rpy:80 春奈……。"
        $ qa_reset_state()
        run Jump("ch2_5_chase")
        advance until "春奈……。" timeout 60.0
        assert "春奈……。"
    testcase d_0750:
        description "chapters/2/script-ch2_5.rpy:82 （ルイズが心配だ。　絶対あいつ、なんか誤解して、むくれて、　爆発しちまったわけだし）"
        $ qa_reset_state()
        run Jump("ch2_5_chase")
        advance until "（ルイズが心配だ。　絶対あいつ、なんか誤解して、むくれて、　爆発しちまったわけだし）" timeout 60.0
        assert "（ルイズが心配だ。　絶対あいつ、なんか誤解して、むくれて、　爆発しちまったわけだし）"
    testcase d_0751:
        description "chapters/2/script-ch2_5.rpy:85 （でも、今春奈を１人ぼっちにする　わけには……いかないか）"
        $ qa_reset_state()
        run Jump("ch2_5_chase")
        advance until "（でも、今春奈を１人ぼっちにする　わけには……いかないか）" timeout 60.0
        assert "（でも、今春奈を１人ぼっちにする　わけには……いかないか）"
    testcase d_0752:
        description "chapters/2/script-ch2_5.rpy:92 平賀くん、行かないよね？もう、どこにも消えたりしないよね？"
        $ qa_reset_state()
        run Jump("ch2_5_stay")
        advance until "平賀くん、行かないよね？もう、どこにも消えたりしないよね？" timeout 60.0
        assert "平賀くん、行かないよね？もう、どこにも消えたりしないよね？"
    testcase d_0753:
        description "chapters/2/script-ch2_5.rpy:95 消えたりしねーって。心配しないで、落ち着いて。"
        $ qa_reset_state()
        run Jump("ch2_5_stay")
        advance until "消えたりしねーって。心配しないで、落ち着いて。" timeout 60.0
        assert "消えたりしねーって。心配しないで、落ち着いて。"
    testcase d_0754:
        description "chapters/2/script-ch2_5.rpy:100 良かった……。"
        $ qa_reset_state()
        run Jump("ch2_5_stay")
        advance until "良かった……。" timeout 60.0
        assert "良かった……。"
    testcase d_0755:
        description "chapters/2/script-ch2_5.rpy:105 （この世界に来てから、知り合いも助けてくれる　人もいなかったんだもんな）"
        $ qa_reset_state()
        run Jump("ch2_5_stay")
        advance until "（この世界に来てから、知り合いも助けてくれる　人もいなかったんだもんな）" timeout 60.0
        assert "（この世界に来てから、知り合いも助けてくれる　人もいなかったんだもんな）"
    testcase d_0756:
        description "chapters/2/script-ch2_5.rpy:107 （顔見知りの俺がいることが、　よっぽど大事ってことか）"
        $ qa_reset_state()
        run Jump("ch2_5_stay")
        advance until "（顔見知りの俺がいることが、　よっぽど大事ってことか）" timeout 60.0
        assert "（顔見知りの俺がいることが、　よっぽど大事ってことか）"
    testcase d_0757:
        description "chapters/2/script-ch2_5.rpy:116 分かった。俺どこにも行かねーからさ。それより、早く夕食を食べてしまおうぜ。"
        $ qa_reset_state()
        run Jump("ch2_5_dinner")
        advance until "分かった。俺どこにも行かねーからさ。それより、早く夕食を食べてしまおうぜ。" timeout 60.0
        assert "分かった。俺どこにも行かねーからさ。それより、早く夕食を食べてしまおうぜ。"
    testcase d_0758:
        description "chapters/2/script-ch2_5.rpy:119 あ、うん。そうだね……。"
        $ qa_reset_state()
        run Jump("ch2_5_dinner")
        advance until "あ、うん。そうだね……。" timeout 60.0
        assert "あ、うん。そうだね……。"
    testcase d_0759:
        description "chapters/2/script-ch2_5.rpy:121 （ルイズのことは、とりあえずシエスタに　任せよう。　たぶん、大丈夫だろ）"
        $ qa_reset_state()
        run Jump("ch2_5_dinner")
        advance until "（ルイズのことは、とりあえずシエスタに　任せよう。　たぶん、大丈夫だろ）" timeout 60.0
        assert "（ルイズのことは、とりあえずシエスタに　任せよう。　たぶん、大丈夫だろ）"
    testcase d_0760:
        description "chapters/2/script-ch2_5.rpy:124 平賀くん、どうしたの？"
        $ qa_reset_state()
        run Jump("ch2_5_dinner")
        advance until "平賀くん、どうしたの？" timeout 60.0
        assert "平賀くん、どうしたの？"
    testcase d_0761:
        description "chapters/2/script-ch2_5.rpy:127 ん？いや、なんでもない。"
        $ qa_reset_state()
        run Jump("ch2_5_dinner")
        advance until "ん？いや、なんでもない。" timeout 60.0
        assert "ん？いや、なんでもない。"
    testcase d_0762:
        description "chapters/2/script-ch2_5.rpy:136 ……なに考えてるのよ、わたし。自分でもわけ分かんない。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "……なに考えてるのよ、わたし。自分でもわけ分かんない。" timeout 60.0
        assert "……なに考えてるのよ、わたし。自分でもわけ分かんない。"
    testcase d_0763:
        description "chapters/2/script-ch2_5.rpy:139 そもそもサイトは何もしていないのに……、なのに、あんなこと言っちゃって。わたし、本当に最"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "そもそもサイトは何もしていないのに……、なのに、あんなこと言っちゃって。わたし、本当に最低……。" timeout 60.0
        assert "そもそもサイトは何もしていないのに……、なのに、あんなこと言っちゃって。わたし、本当に最低……。"
    testcase d_0764:
        description "chapters/2/script-ch2_5.rpy:143 それにしても、あのハルナって娘の言い方はシャクにさわるわ。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "それにしても、あのハルナって娘の言い方はシャクにさわるわ。" timeout 60.0
        assert "それにしても、あのハルナって娘の言い方はシャクにさわるわ。"
    testcase d_0765:
        description "chapters/2/script-ch2_5.rpy:146 サイトと同じ世界の人間ってことは、つまり平民なわけで。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "サイトと同じ世界の人間ってことは、つまり平民なわけで。" timeout 60.0
        assert "サイトと同じ世界の人間ってことは、つまり平民なわけで。"
    testcase d_0766:
        description "chapters/2/script-ch2_5.rpy:149 わたしに対して、平民があんな言い方をするのを許しておけなかったけど……。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "わたしに対して、平民があんな言い方をするのを許しておけなかったけど……。" timeout 60.0
        assert "わたしに対して、平民があんな言い方をするのを許しておけなかったけど……。"
    testcase d_0767:
        description "chapters/2/script-ch2_5.rpy:153 だからって、あんなみっともない真似することないわよね……。わたし、どんな顔して戻ればいい"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "だからって、あんなみっともない真似することないわよね……。わたし、どんな顔して戻ればいいのよ……。" timeout 60.0
        assert "だからって、あんなみっともない真似することないわよね……。わたし、どんな顔して戻ればいいのよ……。"
    testcase d_0768:
        description "chapters/2/script-ch2_5.rpy:164 ミス・ヴァリエール。ここにいたんですね？探しましたよ。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ミス・ヴァリエール。ここにいたんですね？探しましたよ。" timeout 60.0
        assert "ミス・ヴァリエール。ここにいたんですね？探しましたよ。"
    testcase d_0769:
        description "chapters/2/script-ch2_5.rpy:168 シエスタ……。へ、平民が、な、何の用よ？"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "シエスタ……。へ、平民が、な、何の用よ？" timeout 60.0
        assert "シエスタ……。へ、平民が、な、何の用よ？"
    testcase d_0770:
        description "chapters/2/script-ch2_5.rpy:171 サイトさんは、部屋に残ってもらいました。ここにはわたくしとミス・ヴァリエールだけです。他"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "サイトさんは、部屋に残ってもらいました。ここにはわたくしとミス・ヴァリエールだけです。他の誰にも話は聞かれません。" timeout 60.0
        assert "サイトさんは、部屋に残ってもらいました。ここにはわたくしとミス・ヴァリエールだけです。他の誰にも話は聞かれません。"
    testcase d_0771:
        description "chapters/2/script-ch2_5.rpy:175 え......?"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "え......?" timeout 60.0
        assert "え......?"
    testcase d_0772:
        description "chapters/2/script-ch2_5.rpy:178 ミス・ヴァリエール。お気持ちは良く分かります。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ミス・ヴァリエール。お気持ちは良く分かります。" timeout 60.0
        assert "ミス・ヴァリエール。お気持ちは良く分かります。"
    testcase d_0773:
        description "chapters/2/script-ch2_5.rpy:182 な、なんのことよ。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "な、なんのことよ。" timeout 60.0
        assert "な、なんのことよ。"
    testcase d_0774:
        description "chapters/2/script-ch2_5.rpy:186 今のサイトさんは、ハルナさんが現れてから、彼女のことしか考えていない……。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "今のサイトさんは、ハルナさんが現れてから、彼女のことしか考えていない……。" timeout 60.0
        assert "今のサイトさんは、ハルナさんが現れてから、彼女のことしか考えていない……。"
    testcase d_0775:
        description "chapters/2/script-ch2_5.rpy:190 いえ、それは言い過ぎとしても、今はハルナさんのことを一番に考えてます。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "いえ、それは言い過ぎとしても、今はハルナさんのことを一番に考えてます。" timeout 60.0
        assert "いえ、それは言い過ぎとしても、今はハルナさんのことを一番に考えてます。"
    testcase d_0776:
        description "chapters/2/script-ch2_5.rpy:194 もちろん、それはサイトさん本来の優しさであることは、わたくしも分かってるつもりです。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "もちろん、それはサイトさん本来の優しさであることは、わたくしも分かってるつもりです。" timeout 60.0
        assert "もちろん、それはサイトさん本来の優しさであることは、わたくしも分かってるつもりです。"
    testcase d_0777:
        description "chapters/2/script-ch2_5.rpy:202 ハルナさんはどうみても、サイトさんに気があると思って間違いないでしょう。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ハルナさんはどうみても、サイトさんに気があると思って間違いないでしょう。" timeout 60.0
        assert "ハルナさんはどうみても、サイトさんに気があると思って間違いないでしょう。"
    testcase d_0778:
        description "chapters/2/script-ch2_5.rpy:205 このままでは、サイトさんはハルナさんに取られてしまいます。いえ、それだけならまだいいので"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "このままでは、サイトさんはハルナさんに取られてしまいます。いえ、それだけならまだいいのですが……。" timeout 60.0
        assert "このままでは、サイトさんはハルナさんに取られてしまいます。いえ、それだけならまだいいのですが……。"
    testcase d_0779:
        description "chapters/2/script-ch2_5.rpy:209 最悪、元の世界に戻る方法を探すため、ハルナさんと学院を出て行ってしまうかもしれません。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "最悪、元の世界に戻る方法を探すため、ハルナさんと学院を出て行ってしまうかもしれません。" timeout 60.0
        assert "最悪、元の世界に戻る方法を探すため、ハルナさんと学院を出て行ってしまうかもしれません。"
    testcase d_0780:
        description "chapters/2/script-ch2_5.rpy:213 ミス・ヴァリエール、率直に言います。今の間だけ、手を組みませんか？"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ミス・ヴァリエール、率直に言います。今の間だけ、手を組みませんか？" timeout 60.0
        assert "ミス・ヴァリエール、率直に言います。今の間だけ、手を組みませんか？"
    testcase d_0781:
        description "chapters/2/script-ch2_5.rpy:217 あんたの言い分は分かったわ。でも、平民がわたしに指図をするなんて、どうかと思うわ。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "あんたの言い分は分かったわ。でも、平民がわたしに指図をするなんて、どうかと思うわ。" timeout 60.0
        assert "あんたの言い分は分かったわ。でも、平民がわたしに指図をするなんて、どうかと思うわ。"
    testcase d_0782:
        description "chapters/2/script-ch2_5.rpy:221 ミス・ヴァリエール。あなたの信条に口出しする気はありませんが、今はそんなに甘い状況ではあ"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ミス・ヴァリエール。あなたの信条に口出しする気はありませんが、今はそんなに甘い状況ではありません。" timeout 60.0
        assert "ミス・ヴァリエール。あなたの信条に口出しする気はありませんが、今はそんなに甘い状況ではありません。"
    testcase d_0783:
        description "chapters/2/script-ch2_5.rpy:228 ハルナさんはサイトさんと同じ世界の人です。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ハルナさんはサイトさんと同じ世界の人です。" timeout 60.0
        assert "ハルナさんはサイトさんと同じ世界の人です。"
    testcase d_0784:
        description "chapters/2/script-ch2_5.rpy:231 そ、そうだけど……。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "そ、そうだけど……。" timeout 60.0
        assert "そ、そうだけど……。"
    testcase d_0785:
        description "chapters/2/script-ch2_5.rpy:234 サイトさんは口にはしませんが、きっと、今も故郷が恋しいはずです。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "サイトさんは口にはしませんが、きっと、今も故郷が恋しいはずです。" timeout 60.0
        assert "サイトさんは口にはしませんが、きっと、今も故郷が恋しいはずです。"
    testcase d_0786:
        description "chapters/2/script-ch2_5.rpy:237 そんなサイトさんにとって、ハルナさんは故郷なんです。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "そんなサイトさんにとって、ハルナさんは故郷なんです。" timeout 60.0
        assert "そんなサイトさんにとって、ハルナさんは故郷なんです。"
    testcase d_0787:
        description "chapters/2/script-ch2_5.rpy:240 きっと、サイトさんはハルナさんに、特別な感情を持ってるはずです。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "きっと、サイトさんはハルナさんに、特別な感情を持ってるはずです。" timeout 60.0
        assert "きっと、サイトさんはハルナさんに、特別な感情を持ってるはずです。"
    testcase d_0788:
        description "chapters/2/script-ch2_5.rpy:244 しかも悪いことにハルナさんもサイトさんに故郷を感じています。そして、それを利用しようとし"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "しかも悪いことにハルナさんもサイトさんに故郷を感じています。そして、それを利用しようとしています。" timeout 60.0
        assert "しかも悪いことにハルナさんもサイトさんに故郷を感じています。そして、それを利用しようとしています。"
    testcase d_0789:
        description "chapters/2/script-ch2_5.rpy:248 り、利用！？"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "り、利用！？" timeout 60.0
        assert "り、利用！？"
    testcase d_0790:
        description "chapters/2/script-ch2_5.rpy:252 たとえば、ハルナさんの病気。実は、夜には治っていたはずです。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "たとえば、ハルナさんの病気。実は、夜には治っていたはずです。" timeout 60.0
        assert "たとえば、ハルナさんの病気。実は、夜には治っていたはずです。"
    testcase d_0791:
        description "chapters/2/script-ch2_5.rpy:256 ホント?"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0792:
        description "chapters/2/script-ch2_5.rpy:259 ええ、本当です。確かに朝、体調が厳しかったのはその通りだと思います。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ええ、本当です。確かに朝、体調が厳しかったのはその通りだと思います。" timeout 60.0
        assert "ええ、本当です。確かに朝、体調が厳しかったのはその通りだと思います。"
    testcase d_0793:
        description "chapters/2/script-ch2_5.rpy:262 でも、様子を見ていましたが、ベッドから離れられないほどの重症というのは、どう考えても彼女"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "でも、様子を見ていましたが、ベッドから離れられないほどの重症というのは、どう考えても彼女の嘘です。" timeout 60.0
        assert "でも、様子を見ていましたが、ベッドから離れられないほどの重症というのは、どう考えても彼女の嘘です。"
    testcase d_0794:
        description "chapters/2/script-ch2_5.rpy:266 ……それじゃ、なに？あの娘は、仮病を使ってサイトの親切心につけ込んでるってわけ？"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "……それじゃ、なに？あの娘は、仮病を使ってサイトの親切心につけ込んでるってわけ？" timeout 60.0
        assert "……それじゃ、なに？あの娘は、仮病を使ってサイトの親切心につけ込んでるってわけ？"
    testcase d_0795:
        description "chapters/2/script-ch2_5.rpy:269 そうです。正直もので、優しくて、だまされやすいサイトさんは、それに気づいていません。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "そうです。正直もので、優しくて、だまされやすいサイトさんは、それに気づいていません。" timeout 60.0
        assert "そうです。正直もので、優しくて、だまされやすいサイトさんは、それに気づいていません。"
    testcase d_0796:
        description "chapters/2/script-ch2_5.rpy:273 微妙に、トゲがある言い方ね……。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "微妙に、トゲがある言い方ね……。" timeout 60.0
        assert "微妙に、トゲがある言い方ね……。"
    testcase d_0797:
        description "chapters/2/script-ch2_5.rpy:276 ハルナさんは、サイトさんをより占有する方法として、仮病を使ってきました。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ハルナさんは、サイトさんをより占有する方法として、仮病を使ってきました。" timeout 60.0
        assert "ハルナさんは、サイトさんをより占有する方法として、仮病を使ってきました。"
    testcase d_0798:
        description "chapters/2/script-ch2_5.rpy:279 きっと、わたし達とサイトさんの関係を見て勝負をしかけてきたと思われます。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "きっと、わたし達とサイトさんの関係を見て勝負をしかけてきたと思われます。" timeout 60.0
        assert "きっと、わたし達とサイトさんの関係を見て勝負をしかけてきたと思われます。"
    testcase d_0799:
        description "chapters/2/script-ch2_5.rpy:282 このまま放置していたら、ハルナさんの思うつぼです。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "このまま放置していたら、ハルナさんの思うつぼです。" timeout 60.0
        assert "このまま放置していたら、ハルナさんの思うつぼです。"
    testcase d_0800:
        description "chapters/2/script-ch2_5.rpy:286 ふ、ふふ……。わたしの部屋で、そんな真似が許されると思われてたとはね……。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ふ、ふふ……。わたしの部屋で、そんな真似が許されると思われてたとはね……。" timeout 60.0
        assert "ふ、ふふ……。わたしの部屋で、そんな真似が許されると思われてたとはね……。"
    testcase d_0801:
        description "chapters/2/script-ch2_5.rpy:290 ずいぶんと舐めたことをしてくれるじゃないの。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ずいぶんと舐めたことをしてくれるじゃないの。" timeout 60.0
        assert "ずいぶんと舐めたことをしてくれるじゃないの。"
    testcase d_0802:
        description "chapters/2/script-ch2_5.rpy:295 いいわ。あの性悪女をやり込めるまでの間だけ、休戦といきましょう。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "いいわ。あの性悪女をやり込めるまでの間だけ、休戦といきましょう。" timeout 60.0
        assert "いいわ。あの性悪女をやり込めるまでの間だけ、休戦といきましょう。"
    testcase d_0803:
        description "chapters/2/script-ch2_5.rpy:298 では、同盟成立ですね。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "では、同盟成立ですね。" timeout 60.0
        assert "では、同盟成立ですね。"
    testcase d_0804:
        description "chapters/2/script-ch2_5.rpy:301 相変わらず面白いことしてるじゃないの。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "相変わらず面白いことしてるじゃないの。" timeout 60.0
        assert "相変わらず面白いことしてるじゃないの。"
    testcase d_0805:
        description "chapters/2/script-ch2_5.rpy:305 キュルケ！なんであんたがここにいるのよ！"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "キュルケ！なんであんたがここにいるのよ！" timeout 60.0
        assert "キュルケ！なんであんたがここにいるのよ！"
    testcase d_0806:
        description "chapters/2/script-ch2_5.rpy:308 あら、あたしだけじゃないわよ。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "あら、あたしだけじゃないわよ。" timeout 60.0
        assert "あら、あたしだけじゃないわよ。"
    testcase d_0807:
        description "chapters/2/script-ch2_5.rpy:312 ……偶然来ただけ。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "……偶然来ただけ。" timeout 60.0
        assert "……偶然来ただけ。"
    testcase d_0808:
        description "chapters/2/script-ch2_5.rpy:316 タ、タバサ！"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "タ、タバサ！" timeout 60.0
        assert "タ、タバサ！"
    testcase d_0809:
        description "chapters/2/script-ch2_5.rpy:320 本当、偶然通りかかっただけなんだけどね。ダーリンのこともあるし、最後まで聞いちゃった。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "本当、偶然通りかかっただけなんだけどね。ダーリンのこともあるし、最後まで聞いちゃった。" timeout 60.0
        assert "本当、偶然通りかかっただけなんだけどね。ダーリンのこともあるし、最後まで聞いちゃった。"
    testcase d_0810:
        description "chapters/2/script-ch2_5.rpy:323 あ、あんたまさか……。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "あ、あんたまさか……。" timeout 60.0
        assert "あ、あんたまさか……。"
    testcase d_0811:
        description "chapters/2/script-ch2_5.rpy:327 勘違いしないで。協力するって言ってるのよ。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "勘違いしないで。協力するって言ってるのよ。" timeout 60.0
        assert "勘違いしないで。協力するって言ってるのよ。"
    testcase d_0812:
        description "chapters/2/script-ch2_5.rpy:331 ミス・ツェルプストー？"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ミス・ツェルプストー？" timeout 60.0
        assert "ミス・ツェルプストー？"
    testcase d_0813:
        description "chapters/2/script-ch2_5.rpy:334 ２人の邪魔はしないわ。もちろん、ダーリンやハルナには黙ってる。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "２人の邪魔はしないわ。もちろん、ダーリンやハルナには黙ってる。" timeout 60.0
        assert "２人の邪魔はしないわ。もちろん、ダーリンやハルナには黙ってる。"
    testcase d_0814:
        description "chapters/2/script-ch2_5.rpy:338 ただ、その対価として見学はさせてもらうわ。それでどう？"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ただ、その対価として見学はさせてもらうわ。それでどう？" timeout 60.0
        assert "ただ、その対価として見学はさせてもらうわ。それでどう？"
    testcase d_0815:
        description "chapters/2/script-ch2_5.rpy:342 どこまで守ってもらえるのか、大いに疑問だけど。了解したわ。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "どこまで守ってもらえるのか、大いに疑問だけど。了解したわ。" timeout 60.0
        assert "どこまで守ってもらえるのか、大いに疑問だけど。了解したわ。"
    testcase d_0816:
        description "chapters/2/script-ch2_5.rpy:345 それじゃ、あたしのためにも頑張ってね。お休みなさい。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "それじゃ、あたしのためにも頑張ってね。お休みなさい。" timeout 60.0
        assert "それじゃ、あたしのためにも頑張ってね。お休みなさい。"
    testcase d_0817:
        description "chapters/2/script-ch2_5.rpy:349 ……おやすみ。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "……おやすみ。" timeout 60.0
        assert "……おやすみ。"
    testcase d_0818:
        description "chapters/2/script-ch2_5.rpy:354 とりあえず、作戦会議は後ほどしましょう。いつまでもハルナに大きな顔はさせないわ。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "とりあえず、作戦会議は後ほどしましょう。いつまでもハルナに大きな顔はさせないわ。" timeout 60.0
        assert "とりあえず、作戦会議は後ほどしましょう。いつまでもハルナに大きな顔はさせないわ。"
    testcase d_0819:
        description "chapters/2/script-ch2_5.rpy:357 ええ、ミス・ヴァリエール！サイトさんのためにも！"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "ええ、ミス・ヴァリエール！サイトさんのためにも！" timeout 60.0
        assert "ええ、ミス・ヴァリエール！サイトさんのためにも！"
    testcase d_0820:
        description "chapters/2/script-ch2_5.rpy:360 サ、サイトはどうでもいいのよ。ご主人様のこと、ぜんぜん考えてくれないし。あのバカ使い魔の"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "サ、サイトはどうでもいいのよ。ご主人様のこと、ぜんぜん考えてくれないし。あのバカ使い魔のことなんか……。" timeout 60.0
        assert "サ、サイトはどうでもいいのよ。ご主人様のこと、ぜんぜん考えてくれないし。あのバカ使い魔のことなんか……。"
    testcase d_0821:
        description "chapters/2/script-ch2_5.rpy:363 そ、そうですね……。"
        $ qa_reset_state()
        run Jump("ch2_5_council")
        advance until "そ、そうですね……。" timeout 60.0
        assert "そ、そうですね……。"
    testcase d_0822:
        description "chapters/2/script-ch2_5.rpy:372 ごちそうさまでした。"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "ごちそうさまでした。" timeout 60.0
        assert "ごちそうさまでした。"
    testcase d_0823:
        description "chapters/2/script-ch2_5.rpy:375 食器は、俺が持っていくよ。春奈はもうお休み。"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "食器は、俺が持っていくよ。春奈はもうお休み。" timeout 60.0
        assert "食器は、俺が持っていくよ。春奈はもうお休み。"
    testcase d_0824:
        description "chapters/2/script-ch2_5.rpy:378 あ、はい。ありがとう、平賀くん。"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "あ、はい。ありがとう、平賀くん。" timeout 60.0
        assert "あ、はい。ありがとう、平賀くん。"
    testcase d_0825:
        description "chapters/2/script-ch2_5.rpy:381 いや、どうってことないって。"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "いや、どうってことないって。" timeout 60.0
        assert "いや、どうってことないって。"
    testcase d_0826:
        description "chapters/2/script-ch2_5.rpy:383 （それにしても、　２人ともなかなか帰って来ないな……）"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "（それにしても、　２人ともなかなか帰って来ないな……）" timeout 60.0
        assert "（それにしても、　２人ともなかなか帰って来ないな……）"
    testcase d_0827:
        description "chapters/2/script-ch2_5.rpy:385 （シエスタ、ルイズを見つけられないで　いるのかな？）"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "（シエスタ、ルイズを見つけられないで　いるのかな？）" timeout 60.0
        assert "（シエスタ、ルイズを見つけられないで　いるのかな？）"
    testcase d_0828:
        description "chapters/2/script-ch2_5.rpy:387 （それとも、ルイズのやつ　変なところで強情だからなぁ……。　帰るに帰れなくなってるかもし"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "（それとも、ルイズのやつ　変なところで強情だからなぁ……。　帰るに帰れなくなってるかもしれない）" timeout 60.0
        assert "（それとも、ルイズのやつ　変なところで強情だからなぁ……。　帰るに帰れなくなってるかもしれない）"
    testcase d_0829:
        description "chapters/2/script-ch2_5.rpy:390 平賀くん、どうしたの？ぼーっとして。"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "平賀くん、どうしたの？ぼーっとして。" timeout 60.0
        assert "平賀くん、どうしたの？ぼーっとして。"
    testcase d_0830:
        description "chapters/2/script-ch2_5.rpy:393 ……仕方ないかあ。"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "……仕方ないかあ。" timeout 60.0
        assert "……仕方ないかあ。"
    testcase d_0831:
        description "chapters/2/script-ch2_5.rpy:396 平賀くん？"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "平賀くん？" timeout 60.0
        assert "平賀くん？"
    testcase d_0832:
        description "chapters/2/script-ch2_5.rpy:399 ごめん。ちょっとだけ、出かけてくる。"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "ごめん。ちょっとだけ、出かけてくる。" timeout 60.0
        assert "ごめん。ちょっとだけ、出かけてくる。"
    testcase d_0833:
        description "chapters/2/script-ch2_5.rpy:402 どこに、行くの？"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "どこに、行くの？" timeout 60.0
        assert "どこに、行くの？"
    testcase d_0834:
        description "chapters/2/script-ch2_5.rpy:405 ルイズを探してくる。"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "ルイズを探してくる。" timeout 60.0
        assert "ルイズを探してくる。"
    testcase d_0835:
        description "chapters/2/script-ch2_5.rpy:408 平賀くんがわざわざ行かなくたって、ルイズさん、すぐに帰って来るんでしょ？シエスタさんも迎"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "平賀くんがわざわざ行かなくたって、ルイズさん、すぐに帰って来るんでしょ？シエスタさんも迎えに行ったみたいだし。" timeout 60.0
        assert "平賀くんがわざわざ行かなくたって、ルイズさん、すぐに帰って来るんでしょ？シエスタさんも迎えに行ったみたいだし。"
    testcase d_0836:
        description "chapters/2/script-ch2_5.rpy:411 そんなことはないよ。俺のご主人様は、意地っぱりだからさ。"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "そんなことはないよ。俺のご主人様は、意地っぱりだからさ。" timeout 60.0
        assert "そんなことはないよ。俺のご主人様は、意地っぱりだからさ。"
    testcase d_0837:
        description "chapters/2/script-ch2_5.rpy:414 こっちから迎えに行かないと、自分からは素直に戻ってこられない、面倒なやつなんだ。"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "こっちから迎えに行かないと、自分からは素直に戻ってこられない、面倒なやつなんだ。" timeout 60.0
        assert "こっちから迎えに行かないと、自分からは素直に戻ってこられない、面倒なやつなんだ。"
    testcase d_0838:
        description "chapters/2/script-ch2_5.rpy:417 すぐに戻ってくるから、大丈夫だって。それじゃ、休んでるんだぞ。"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "すぐに戻ってくるから、大丈夫だって。それじゃ、休んでるんだぞ。" timeout 60.0
        assert "すぐに戻ってくるから、大丈夫だって。それじゃ、休んでるんだぞ。"
    testcase d_0839:
        description "chapters/2/script-ch2_5.rpy:423 ……はあ。なんで、平賀くんって、あんなにみんなに優しいんだろ。"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "……はあ。なんで、平賀くんって、あんなにみんなに優しいんだろ。" timeout 60.0
        assert "……はあ。なんで、平賀くんって、あんなにみんなに優しいんだろ。"
    testcase d_0840:
        description "chapters/2/script-ch2_5.rpy:427 （さあて、と。　ああは言ったものの、　ルイズのやつ、どこに行ったもんだか）"
        $ qa_reset_state()
        run Jump("ch2_5_after")
        advance until "（さあて、と。　ああは言ったものの、　ルイズのやつ、どこに行ったもんだか）" timeout 60.0
        assert "（さあて、と。　ああは言ったものの、　ルイズのやつ、どこに行ったもんだか）"
    testcase d_0841:
        description "chapters/2/script-ch2_5b.rpy:13 あ......。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "あ......。" timeout 60.0
        assert "あ......。"
    testcase d_0842:
        description "chapters/2/script-ch2_5b.rpy:20 戻ってきたの？"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "戻ってきたの？" timeout 60.0
        assert "戻ってきたの？"
    testcase d_0843:
        description "chapters/2/script-ch2_5b.rpy:23 あ、いや。ルイズは戻ってきてないか？"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "あ、いや。ルイズは戻ってきてないか？" timeout 60.0
        assert "あ、いや。ルイズは戻ってきてないか？"
    testcase d_0844:
        description "chapters/2/script-ch2_5b.rpy:28 ……まだ、戻っていない。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "……まだ、戻っていない。" timeout 60.0
        assert "……まだ、戻っていない。"
    testcase d_0845:
        description "chapters/2/script-ch2_5b.rpy:31 へえ......。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "へえ......。" timeout 60.0
        assert "へえ......。"
    testcase d_0846:
        description "chapters/2/script-ch2_5b.rpy:33 （どこまで行ったんだ、あいつは）"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "（どこまで行ったんだ、あいつは）" timeout 60.0
        assert "（どこまで行ったんだ、あいつは）"
    testcase d_0847:
        description "chapters/2/script-ch2_5b.rpy:39 あのさ、春奈……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "あのさ、春奈……。" timeout 60.0
        assert "あのさ、春奈……。"
    testcase d_0848:
        description "chapters/2/script-ch2_5b.rpy:44 （なんだ？　ずいぶんとご機嫌斜めだな）"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "（なんだ？　ずいぶんとご機嫌斜めだな）" timeout 60.0
        assert "（なんだ？　ずいぶんとご機嫌斜めだな）"
    testcase d_0849:
        description "chapters/2/script-ch2_5b.rpy:50 俺、なんかまずいこと言ったかな？"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "俺、なんかまずいこと言ったかな？" timeout 60.0
        assert "俺、なんかまずいこと言ったかな？"
    testcase d_0850:
        description "chapters/2/script-ch2_5b.rpy:53 ……別に、なにも言ってない。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "……別に、なにも言ってない。" timeout 60.0
        assert "……別に、なにも言ってない。"
    testcase d_0851:
        description "chapters/2/script-ch2_5b.rpy:59 そ、そうか？だったらいいんだけど。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "そ、そうか？だったらいいんだけど。" timeout 60.0
        assert "そ、そうか？だったらいいんだけど。"
    testcase d_0852:
        description "chapters/2/script-ch2_5b.rpy:61 （すると、いったいなんで機嫌が　悪いんだろう？）"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "（すると、いったいなんで機嫌が　悪いんだろう？）" timeout 60.0
        assert "（すると、いったいなんで機嫌が　悪いんだろう？）"
    testcase d_0853:
        description "chapters/2/script-ch2_5b.rpy:66 （本当に俺、何かまずいこと言ったのかな？）"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "（本当に俺、何かまずいこと言ったのかな？）" timeout 60.0
        assert "（本当に俺、何かまずいこと言ったのかな？）"
    testcase d_0854:
        description "chapters/2/script-ch2_5b.rpy:71 １人になるのが怖いのか？"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "１人になるのが怖いのか？" timeout 60.0
        assert "１人になるのが怖いのか？"
    testcase d_0855:
        description "chapters/2/script-ch2_5b.rpy:74 こっ、怖いって言いたら……、ちょっと怖いけど。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "こっ、怖いって言いたら……、ちょっと怖いけど。" timeout 60.0
        assert "こっ、怖いって言いたら……、ちょっと怖いけど。"
    testcase d_0856:
        description "chapters/2/script-ch2_5b.rpy:77 そうか……。そりゃそうだよな。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "そうか……。そりゃそうだよな。" timeout 60.0
        assert "そうか……。そりゃそうだよな。"
    testcase d_0857:
        description "chapters/2/script-ch2_5b.rpy:80 春奈のこと狙ってる連中が、まだ近くをうろついてる可能性、あるんだもんな。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "春奈のこと狙ってる連中が、まだ近くをうろついてる可能性、あるんだもんな。" timeout 60.0
        assert "春奈のこと狙ってる連中が、まだ近くをうろついてる可能性、あるんだもんな。"
    testcase d_0858:
        description "chapters/2/script-ch2_5b.rpy:83 ルイズのことに気をとられて、それを忘れてた。ごめん。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "ルイズのことに気をとられて、それを忘れてた。ごめん。" timeout 60.0
        assert "ルイズのことに気をとられて、それを忘れてた。ごめん。"
    testcase d_0859:
        description "chapters/2/script-ch2_5b.rpy:86 ……べ、別にいいわ。ルイズさんのこと気にするの、平賀くんだったら仕方のないことだと思うし"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "……べ、別にいいわ。ルイズさんのこと気にするの、平賀くんだったら仕方のないことだと思うし。" timeout 60.0
        assert "……べ、別にいいわ。ルイズさんのこと気にするの、平賀くんだったら仕方のないことだと思うし。"
    testcase d_0860:
        description "chapters/2/script-ch2_5b.rpy:89 分かってくれたらいいんだけど……。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "分かってくれたらいいんだけど……。" timeout 60.0
        assert "分かってくれたらいいんだけど……。"
    testcase d_0861:
        description "chapters/2/script-ch2_5b.rpy:94 （うーん。　俺、なんか変なこと言っちゃったかな）"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "（うーん。　俺、なんか変なこと言っちゃったかな）" timeout 60.0
        assert "（うーん。　俺、なんか変なこと言っちゃったかな）"
    testcase d_0862:
        description "chapters/2/script-ch2_5b.rpy:99 体がどこか痛むのか？"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "体がどこか痛むのか？" timeout 60.0
        assert "体がどこか痛むのか？"
    testcase d_0863:
        description "chapters/2/script-ch2_5b.rpy:102 そういうわけじゃ……、ないわ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "そういうわけじゃ……、ないわ。" timeout 60.0
        assert "そういうわけじゃ……、ないわ。"
    testcase d_0864:
        description "chapters/2/script-ch2_5b.rpy:105 そうか？でも、あまり無理とかしないで、辛いときは辛いって言ってくれよ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "そうか？でも、あまり無理とかしないで、辛いときは辛いって言ってくれよ。" timeout 60.0
        assert "そうか？でも、あまり無理とかしないで、辛いときは辛いって言ってくれよ。"
    testcase d_0865:
        description "chapters/2/script-ch2_5b.rpy:108 俺、そういうとこ気のつく方じゃないからさ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "俺、そういうとこ気のつく方じゃないからさ。" timeout 60.0
        assert "俺、そういうとこ気のつく方じゃないからさ。"
    testcase d_0866:
        description "chapters/2/script-ch2_5b.rpy:111 ……本当だね。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "……本当だね。" timeout 60.0
        assert "……本当だね。"
    testcase d_0867:
        description "chapters/2/script-ch2_5b.rpy:117 な、なんでもないっ。でも、心配してくれて、ありがとう。今は大丈夫だから。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "な、なんでもないっ。でも、心配してくれて、ありがとう。今は大丈夫だから。" timeout 60.0
        assert "な、なんでもないっ。でも、心配してくれて、ありがとう。今は大丈夫だから。"
    testcase d_0868:
        description "chapters/2/script-ch2_5b.rpy:119 （体調が悪いわけじゃないのか。　だとすると、なんで急に機嫌が　悪くなってるんだ？）"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "（体調が悪いわけじゃないのか。　だとすると、なんで急に機嫌が　悪くなってるんだ？）" timeout 60.0
        assert "（体調が悪いわけじゃないのか。　だとすると、なんで急に機嫌が　悪くなってるんだ？）"
    testcase d_0869:
        description "chapters/2/script-ch2_5b.rpy:123 で、どうする相棒？他のところに探しに出てみっか？"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "で、どうする相棒？他のところに探しに出てみっか？" timeout 60.0
        assert "で、どうする相棒？他のところに探しに出てみっか？"
    testcase d_0870:
        description "chapters/2/script-ch2_5b.rpy:126 ……いや。こうなったら、ここでルイズ達が帰ってくるのを待とう。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "……いや。こうなったら、ここでルイズ達が帰ってくるのを待とう。" timeout 60.0
        assert "……いや。こうなったら、ここでルイズ達が帰ってくるのを待とう。"
    testcase d_0871:
        description "chapters/2/script-ch2_5b.rpy:129 分かった。"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "分かった。" timeout 60.0
        assert "分かった。"
    testcase d_0872:
        description "chapters/2/script-ch2_5b.rpy:134 （ルイズが戻ってくるまでに、　春奈の機嫌が直ってくれると　いいんだけどなぁ……）"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until "（ルイズが戻ってくるまでに、　春奈の機嫌が直ってくれると　いいんだけどなぁ……）" timeout 60.0
        assert "（ルイズが戻ってくるまでに、　春奈の機嫌が直ってくれると　いいんだけどなぁ……）"
    testcase d_0873:
        description "chapters/2/script-ch2_5b.rpy:145 おーいキュルケ、いるか？"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "おーいキュルケ、いるか？" timeout 60.0
        assert "おーいキュルケ、いるか？"
    testcase d_0874:
        description "chapters/2/script-ch2_5b.rpy:148 あら、ダーリン？ちょっと待ってね。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "あら、ダーリン？ちょっと待ってね。" timeout 60.0
        assert "あら、ダーリン？ちょっと待ってね。"
    testcase d_0875:
        description "chapters/2/script-ch2_5b.rpy:151 どうぞ。鍵は開けたわ。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "どうぞ。鍵は開けたわ。" timeout 60.0
        assert "どうぞ。鍵は開けたわ。"
    testcase d_0876:
        description "chapters/2/script-ch2_5b.rpy:154 お邪魔しまーす。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "お邪魔しまーす。" timeout 60.0
        assert "お邪魔しまーす。"
    testcase d_0877:
        description "chapters/2/script-ch2_5b.rpy:163 どうしたのダーリン。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "どうしたのダーリン。" timeout 60.0
        assert "どうしたのダーリン。"
    testcase d_0878:
        description "chapters/2/script-ch2_5b.rpy:170 なあ、キュルケ。ルイズがこっちに来ていなかったか？"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "なあ、キュルケ。ルイズがこっちに来ていなかったか？" timeout 60.0
        assert "なあ、キュルケ。ルイズがこっちに来ていなかったか？"
    testcase d_0879:
        description "chapters/2/script-ch2_5b.rpy:175 ルイズ？いいえ、この部屋には来てないわよ。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "ルイズ？いいえ、この部屋には来てないわよ。" timeout 60.0
        assert "ルイズ？いいえ、この部屋には来てないわよ。"
    testcase d_0880:
        description "chapters/2/script-ch2_5b.rpy:180 そうか……。いったい、どこに行ったんだか。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "そうか……。いったい、どこに行ったんだか。" timeout 60.0
        assert "そうか……。いったい、どこに行ったんだか。"
    testcase d_0881:
        description "chapters/2/script-ch2_5b.rpy:185 ……ねえ、ダーリン。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "……ねえ、ダーリン。" timeout 60.0
        assert "……ねえ、ダーリン。"
    testcase d_0882:
        description "chapters/2/script-ch2_5b.rpy:188 うん？"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "うん？" timeout 60.0
        assert "うん？"
    testcase d_0883:
        description "chapters/2/script-ch2_5b.rpy:191 あなた、今度はいったいルイズに何をやらかしたの？"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "あなた、今度はいったいルイズに何をやらかしたの？" timeout 60.0
        assert "あなた、今度はいったいルイズに何をやらかしたの？"
    testcase d_0884:
        description "chapters/2/script-ch2_5b.rpy:194 へ？ええと……。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "へ？ええと……。" timeout 60.0
        assert "へ？ええと……。"
    testcase d_0885:
        description "chapters/2/script-ch2_5b.rpy:200 春奈のことで怒らせたみたいで。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "春奈のことで怒らせたみたいで。" timeout 60.0
        assert "春奈のことで怒らせたみたいで。"
    testcase d_0886:
        description "chapters/2/script-ch2_5b.rpy:203 でも、どうして俺が春奈の看病をするのに気にさわるんだろう……。やっぱり、俺が使い魔だから"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "でも、どうして俺が春奈の看病をするのに気にさわるんだろう……。やっぱり、俺が使い魔だからかなぁ。" timeout 60.0
        assert "でも、どうして俺が春奈の看病をするのに気にさわるんだろう……。やっぱり、俺が使い魔だからかなぁ。"
    testcase d_0887:
        description "chapters/2/script-ch2_5b.rpy:208 はあ……。本当、分かってないわね。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "はあ……。本当、分かってないわね。" timeout 60.0
        assert "はあ……。本当、分かってないわね。"
    testcase d_0888:
        description "chapters/2/script-ch2_5b.rpy:213 俺が、分かってない？"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "俺が、分かってない？" timeout 60.0
        assert "俺が、分かってない？"
    testcase d_0889:
        description "chapters/2/script-ch2_5b.rpy:218 あたしの口から言うのも野暮だしね。ちゃんと本人の口から何が原因か聞いてみたら、どうかしら"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "あたしの口から言うのも野暮だしね。ちゃんと本人の口から何が原因か聞いてみたら、どうかしら？" timeout 60.0
        assert "あたしの口から言うのも野暮だしね。ちゃんと本人の口から何が原因か聞いてみたら、どうかしら？"
    testcase d_0890:
        description "chapters/2/script-ch2_5b.rpy:223 そ、そんなことできるわけねーだろ。そんなことしたらお仕置きされる。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "そ、そんなことできるわけねーだろ。そんなことしたらお仕置きされる。" timeout 60.0
        assert "そ、そんなことできるわけねーだろ。そんなことしたらお仕置きされる。"
    testcase d_0891:
        description "chapters/2/script-ch2_5b.rpy:228 はあ、やれやれ。ま、これもルイズの自業自得かしらね。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "はあ、やれやれ。ま、これもルイズの自業自得かしらね。" timeout 60.0
        assert "はあ、やれやれ。ま、これもルイズの自業自得かしらね。"
    testcase d_0892:
        description "chapters/2/script-ch2_5b.rpy:235 ルイズのいつものかんしゃくだ。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "ルイズのいつものかんしゃくだ。" timeout 60.0
        assert "ルイズのいつものかんしゃくだ。"
    testcase d_0893:
        description "chapters/2/script-ch2_5b.rpy:240 ふうん……。ダーリンはそう思ってるわけだ。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "ふうん……。ダーリンはそう思ってるわけだ。" timeout 60.0
        assert "ふうん……。ダーリンはそう思ってるわけだ。"
    testcase d_0894:
        description "chapters/2/script-ch2_5b.rpy:244 だって、ルイズがいきなり怒り出すのは、いつものことだろ？"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "だって、ルイズがいきなり怒り出すのは、いつものことだろ？" timeout 60.0
        assert "だって、ルイズがいきなり怒り出すのは、いつものことだろ？"
    testcase d_0895:
        description "chapters/2/script-ch2_5b.rpy:249 ダーリンから見たらそうだろうけど……。やれやれ、どっちもどっちみたいね。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "ダーリンから見たらそうだろうけど……。やれやれ、どっちもどっちみたいね。" timeout 60.0
        assert "ダーリンから見たらそうだろうけど……。やれやれ、どっちもどっちみたいね。"
    testcase d_0896:
        description "chapters/2/script-ch2_5b.rpy:254 ここで、あたしからなにか言っても意味ないから黙ってるけど。少しはルイズのことも考えてあげ"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "ここで、あたしからなにか言っても意味ないから黙ってるけど。少しはルイズのことも考えてあげなさい。" timeout 60.0
        assert "ここで、あたしからなにか言っても意味ないから黙ってるけど。少しはルイズのことも考えてあげなさい。"
    testcase d_0897:
        description "chapters/2/script-ch2_5b.rpy:259 俺にもよく分からない。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "俺にもよく分からない。" timeout 60.0
        assert "俺にもよく分からない。"
    testcase d_0898:
        description "chapters/2/script-ch2_5b.rpy:264 ホント?"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0899:
        description "chapters/2/script-ch2_5b.rpy:269 いや、本当に分かんないんだってば。ルイズのやつ急に怒り出して出て行っちゃったから……、話"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "いや、本当に分かんないんだってば。ルイズのやつ急に怒り出して出て行っちゃったから……、話を聞く暇もなかったし。" timeout 60.0
        assert "いや、本当に分かんないんだってば。ルイズのやつ急に怒り出して出て行っちゃったから……、話を聞く暇もなかったし。"
    testcase d_0900:
        description "chapters/2/script-ch2_5b.rpy:272 今朝から妙に機嫌が悪かったような気もするし、ひょっとして体調が悪かったのかな。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "今朝から妙に機嫌が悪かったような気もするし、ひょっとして体調が悪かったのかな。" timeout 60.0
        assert "今朝から妙に機嫌が悪かったような気もするし、ひょっとして体調が悪かったのかな。"
    testcase d_0901:
        description "chapters/2/script-ch2_5b.rpy:278 ふうん……ま、ダーリンなりにルイズのことを思ってるわけね。ちょっとずれてるみたいだけど。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "ふうん……ま、ダーリンなりにルイズのことを思ってるわけね。ちょっとずれてるみたいだけど。" timeout 60.0
        assert "ふうん……ま、ダーリンなりにルイズのことを思ってるわけね。ちょっとずれてるみたいだけど。"
    testcase d_0902:
        description "chapters/2/script-ch2_5b.rpy:283 え、ずれてんの？"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "え、ずれてんの？" timeout 60.0
        assert "え、ずれてんの？"
    testcase d_0903:
        description "chapters/2/script-ch2_5b.rpy:286 うーん、あたしとしては、ずれたままのほうがいいんだけどね。ちょっと複雑だなぁ……。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "うーん、あたしとしては、ずれたままのほうがいいんだけどね。ちょっと複雑だなぁ……。" timeout 60.0
        assert "うーん、あたしとしては、ずれたままのほうがいいんだけどね。ちょっと複雑だなぁ……。"
    testcase d_0904:
        description "chapters/2/script-ch2_5b.rpy:292 あのさ。キュルケは、ルイズがなんで怒ったのか分かってるんだろ？"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "あのさ。キュルケは、ルイズがなんで怒ったのか分かってるんだろ？" timeout 60.0
        assert "あのさ。キュルケは、ルイズがなんで怒ったのか分かってるんだろ？"
    testcase d_0905:
        description "chapters/2/script-ch2_5b.rpy:295 んー、まあね。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "んー、まあね。" timeout 60.0
        assert "んー、まあね。"
    testcase d_0906:
        description "chapters/2/script-ch2_5b.rpy:300 ちょ、ちょっと教えてくれない？"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "ちょ、ちょっと教えてくれない？" timeout 60.0
        assert "ちょ、ちょっと教えてくれない？"
    testcase d_0907:
        description "chapters/2/script-ch2_5b.rpy:303 だーめ。自分で考えなさい。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "だーめ。自分で考えなさい。" timeout 60.0
        assert "だーめ。自分で考えなさい。"
    testcase d_0908:
        description "chapters/2/script-ch2_5b.rpy:306 うん......。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "うん......。" timeout 60.0
        assert "うん......。"
    testcase d_0909:
        description "chapters/2/script-ch2_5b.rpy:309 ま、あの娘ならそのうち部屋に戻ってくるでしょ。先に帰って待ってれば？"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "ま、あの娘ならそのうち部屋に戻ってくるでしょ。先に帰って待ってれば？" timeout 60.0
        assert "ま、あの娘ならそのうち部屋に戻ってくるでしょ。先に帰って待ってれば？"
    testcase d_0910:
        description "chapters/2/script-ch2_5b.rpy:312 それと、お互いにもう少し話をしてみたほうがいいんじゃない？"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "それと、お互いにもう少し話をしてみたほうがいいんじゃない？" timeout 60.0
        assert "それと、お互いにもう少し話をしてみたほうがいいんじゃない？"
    testcase d_0911:
        description "chapters/2/script-ch2_5b.rpy:315 うん……そうしてみるよ。ありがとうな、キュルケ。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "うん……そうしてみるよ。ありがとうな、キュルケ。" timeout 60.0
        assert "うん……そうしてみるよ。ありがとうな、キュルケ。"
    testcase d_0912:
        description "chapters/2/script-ch2_5b.rpy:329 そうだなあ、いったん部屋に戻るか。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until "そうだなあ、いったん部屋に戻るか。" timeout 60.0
        assert "そうだなあ、いったん部屋に戻るか。"
    testcase d_0913:
        description "chapters/2/script-ch2_5b.rpy:340 おーいタバサ、いるか？"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "おーいタバサ、いるか？" timeout 60.0
        assert "おーいタバサ、いるか？"
    testcase d_0914:
        description "chapters/2/script-ch2_5b.rpy:346 留守なのかな。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "留守なのかな。" timeout 60.0
        assert "留守なのかな。"
    testcase d_0915:
        description "chapters/2/script-ch2_5b.rpy:349 ……鍵開けた。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "……鍵開けた。" timeout 60.0
        assert "……鍵開けた。"
    testcase d_0916:
        description "chapters/2/script-ch2_5b.rpy:352 ごめん、入るな。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "ごめん、入るな。" timeout 60.0
        assert "ごめん、入るな。"
    testcase d_0917:
        description "chapters/2/script-ch2_5b.rpy:367 良かった、いたんだ。あのさ、ルイズがこっちに来てないかな？"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "良かった、いたんだ。あのさ、ルイズがこっちに来てないかな？" timeout 60.0
        assert "良かった、いたんだ。あのさ、ルイズがこっちに来てないかな？"
    testcase d_0918:
        description "chapters/2/script-ch2_5b.rpy:370 ……うん。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "……うん。" timeout 60.0
        assert "……うん。"
    testcase d_0919:
        description "chapters/2/script-ch2_5b.rpy:377 （ううっ、相変わらずの無表情だから、　本当か嘘かさっぱり分からない……）"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "（ううっ、相変わらずの無表情だから、　本当か嘘かさっぱり分からない……）" timeout 60.0
        assert "（ううっ、相変わらずの無表情だから、　本当か嘘かさっぱり分からない……）"
    testcase d_0920:
        description "chapters/2/script-ch2_5b.rpy:380 ......なによ。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "......なによ。" timeout 60.0
        assert "......なによ。"
    testcase d_0921:
        description "chapters/2/script-ch2_5b.rpy:393 何をしてたんだ？"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "何をしてたんだ？" timeout 60.0
        assert "何をしてたんだ？"
    testcase d_0922:
        description "chapters/2/script-ch2_5b.rpy:396 ……星を見てた。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "……星を見てた。" timeout 60.0
        assert "……星を見てた。"
    testcase d_0923:
        description "chapters/2/script-ch2_5b.rpy:399 星？"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "星？" timeout 60.0
        assert "星？"
    testcase d_0924:
        description "chapters/2/script-ch2_5b.rpy:405 ……あの星が、北の狩人。覚えておくと、道に迷わない。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "……あの星が、北の狩人。覚えておくと、道に迷わない。" timeout 60.0
        assert "……あの星が、北の狩人。覚えておくと、道に迷わない。"
    testcase d_0925:
        description "chapters/2/script-ch2_5b.rpy:410 ええと、どのあたりの星？"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "ええと、どのあたりの星？" timeout 60.0
        assert "ええと、どのあたりの星？"
    testcase d_0926:
        description "chapters/2/script-ch2_5b.rpy:415 （日本で見る星空と全然違うな。　当たり前だけど）"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "（日本で見る星空と全然違うな。　当たり前だけど）" timeout 60.0
        assert "（日本で見る星空と全然違うな。　当たり前だけど）"
    testcase d_0927:
        description "chapters/2/script-ch2_5b.rpy:420 ……はっ。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "……はっ。" timeout 60.0
        assert "……はっ。"
    testcase d_0928:
        description "chapters/2/script-ch2_5b.rpy:425 星はきれいだけど、俺、ルイズを探しに行かなくちゃ。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "星はきれいだけど、俺、ルイズを探しに行かなくちゃ。" timeout 60.0
        assert "星はきれいだけど、俺、ルイズを探しに行かなくちゃ。"
    testcase d_0929:
        description "chapters/2/script-ch2_5b.rpy:428 星を教えてくれてありがとうな。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "星を教えてくれてありがとうな。" timeout 60.0
        assert "星を教えてくれてありがとうな。"
    testcase d_0930:
        description "chapters/2/script-ch2_5b.rpy:442 どうして鍵を開けてくれたんだ？"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "どうして鍵を開けてくれたんだ？" timeout 60.0
        assert "どうして鍵を開けてくれたんだ？"
    testcase d_0931:
        description "chapters/2/script-ch2_5b.rpy:445 ……ルイズのこと、探してたから。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "……ルイズのこと、探してたから。" timeout 60.0
        assert "……ルイズのこと、探してたから。"
    testcase d_0932:
        description "chapters/2/script-ch2_5b.rpy:450 え？あ、いや、そりゃ探してたけどさ。でも、それだけ？"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "え？あ、いや、そりゃ探してたけどさ。でも、それだけ？" timeout 60.0
        assert "え？あ、いや、そりゃ探してたけどさ。でも、それだけ？"
    testcase d_0933:
        description "chapters/2/script-ch2_5b.rpy:453 ……そう。でも、それが大事。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "……そう。でも、それが大事。" timeout 60.0
        assert "……そう。でも、それが大事。"
    testcase d_0934:
        description "chapters/2/script-ch2_5b.rpy:458 え？ごめん、本気でよく分かんないや。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "え？ごめん、本気でよく分かんないや。" timeout 60.0
        assert "え？ごめん、本気でよく分かんないや。"
    testcase d_0935:
        description "chapters/2/script-ch2_5b.rpy:463 ……分からないなら、いい。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "……分からないなら、いい。" timeout 60.0
        assert "……分からないなら、いい。"
    testcase d_0936:
        description "chapters/2/script-ch2_5b.rpy:468 ええと、うん、分かった。よく分かんないけど、分かった。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "ええと、うん、分かった。よく分かんないけど、分かった。" timeout 60.0
        assert "ええと、うん、分かった。よく分かんないけど、分かった。"
    testcase d_0937:
        description "chapters/2/script-ch2_5b.rpy:473 それじゃ、俺そろそろ行くわ。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "それじゃ、俺そろそろ行くわ。" timeout 60.0
        assert "それじゃ、俺そろそろ行くわ。"
    testcase d_0938:
        description "chapters/2/script-ch2_5b.rpy:480 本当にルイズを知らないか？"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "本当にルイズを知らないか？" timeout 60.0
        assert "本当にルイズを知らないか？"
    testcase d_0939:
        description "chapters/2/script-ch2_5b.rpy:491 そうか。いや、押しかけて悪かったな。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "そうか。いや、押しかけて悪かったな。" timeout 60.0
        assert "そうか。いや、押しかけて悪かったな。"
    testcase d_0940:
        description "chapters/2/script-ch2_5b.rpy:498 ええと、俺、お邪魔みたいだし、そろそろ行くわ。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "ええと、俺、お邪魔みたいだし、そろそろ行くわ。" timeout 60.0
        assert "ええと、俺、お邪魔みたいだし、そろそろ行くわ。"
    testcase d_0941:
        description "chapters/2/script-ch2_5b.rpy:504 ……ちゃんと気を配って。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "……ちゃんと気を配って。" timeout 60.0
        assert "……ちゃんと気を配って。"
    testcase d_0942:
        description "chapters/2/script-ch2_5b.rpy:509 え？『気をつけて』じゃなくて？"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "え？『気をつけて』じゃなくて？" timeout 60.0
        assert "え？『気をつけて』じゃなくて？"
    testcase d_0943:
        description "chapters/2/script-ch2_5b.rpy:521 うーん？いったいなんのことだろう。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "うーん？いったいなんのことだろう。" timeout 60.0
        assert "うーん？いったいなんのことだろう。"
    testcase d_0944:
        description "chapters/2/script-ch2_5b.rpy:524 そんなことを気にしてる場合じゃないよな。いったんルイズの部屋に戻るか。"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until "そんなことを気にしてる場合じゃないよな。いったんルイズの部屋に戻るか。" timeout 60.0
        assert "そんなことを気にしてる場合じゃないよな。いったんルイズの部屋に戻るか。"
    testcase d_0945:
        description "chapters/2/script-ch2_5b.rpy:534 しっかし、誰もいないな。"
        $ qa_reset_state()
        run Jump("corridor_ch2_5")
        advance until "しっかし、誰もいないな。" timeout 60.0
        assert "しっかし、誰もいないな。"
    testcase d_0946:
        description "chapters/2/script-ch2_5b.rpy:537 昼間にあんなことがあったんだ。部屋を出てぶらぶら歩きまわるやつぁ、そうはいないだろうよ。"
        $ qa_reset_state()
        run Jump("corridor_ch2_5")
        advance until "昼間にあんなことがあったんだ。部屋を出てぶらぶら歩きまわるやつぁ、そうはいないだろうよ。" timeout 60.0
        assert "昼間にあんなことがあったんだ。部屋を出てぶらぶら歩きまわるやつぁ、そうはいないだろうよ。"
    testcase d_0947:
        description "chapters/2/script-ch2_5b.rpy:540 相棒、一度部屋に戻った方がいいんじゃねえか。ひょっとしたら行き違いになって、もう２人とも"
        $ qa_reset_state()
        run Jump("corridor_ch2_5")
        advance until "相棒、一度部屋に戻った方がいいんじゃねえか。ひょっとしたら行き違いになって、もう２人とも部屋に戻ってるかもしんねえぜ。" timeout 60.0
        assert "相棒、一度部屋に戻った方がいいんじゃねえか。ひょっとしたら行き違いになって、もう２人とも部屋に戻ってるかもしんねえぜ。"
    testcase d_0948:
        description "chapters/2/script-ch2_5b.rpy:545 そうだな、いったん戻ろう。ルイズもシエスタも、いつまでもウロウロしてない……と思うし。"
        $ qa_reset_state()
        run Jump("corridor_ch2_5")
        advance until "そうだな、いったん戻ろう。ルイズもシエスタも、いつまでもウロウロしてない……と思うし。" timeout 60.0
        assert "そうだな、いったん戻ろう。ルイズもシエスタも、いつまでもウロウロしてない……と思うし。"
    testcase d_0949:
        description "chapters/2/script-ch2_6.rpy:14 ふう……。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "ふう……。" timeout 60.0
        assert "ふう……。"
    testcase d_0950:
        description "chapters/2/script-ch2_6.rpy:16 平賀くん……。ルイズさん、戻ってこないね。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "平賀くん……。ルイズさん、戻ってこないね。" timeout 60.0
        assert "平賀くん……。ルイズさん、戻ってこないね。"
    testcase d_0951:
        description "chapters/2/script-ch2_6.rpy:18 ……うん。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "……うん。" timeout 60.0
        assert "……うん。"
    testcase d_0952:
        description "chapters/2/script-ch2_6.rpy:20 心配？"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "心配？" timeout 60.0
        assert "心配？"
    testcase d_0953:
        description "chapters/2/script-ch2_6.rpy:22 ……まあな。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "……まあな。" timeout 60.0
        assert "……まあな。"
    testcase d_0954:
        description "chapters/2/script-ch2_6.rpy:23 （いったい、２人ともどこに行ったんだ？　ルイズならまだしも、シエスタも　戻ってこないなん"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "（いったい、２人ともどこに行ったんだ？　ルイズならまだしも、シエスタも　戻ってこないなんて……）" timeout 60.0
        assert "（いったい、２人ともどこに行ったんだ？　ルイズならまだしも、シエスタも　戻ってこないなんて……）"
    testcase d_0955:
        description "chapters/2/script-ch2_6.rpy:24 （もう一度、探しに行くか？　今度は外の方まで回ってみて……）"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "（もう一度、探しに行くか？　今度は外の方まで回ってみて……）" timeout 60.0
        assert "（もう一度、探しに行くか？　今度は外の方まで回ってみて……）"
    testcase d_0956:
        description "chapters/2/script-ch2_6.rpy:30 今、帰ったわよ。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "今、帰ったわよ。" timeout 60.0
        assert "今、帰ったわよ。"
    testcase d_0957:
        description "chapters/2/script-ch2_6.rpy:32 すみません、サイトさん。今、戻りました。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "すみません、サイトさん。今、戻りました。" timeout 60.0
        assert "すみません、サイトさん。今、戻りました。"
    testcase d_0958:
        description "chapters/2/script-ch2_6.rpy:35 ルイズ！シエスタ！"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "ルイズ！シエスタ！" timeout 60.0
        assert "ルイズ！シエスタ！"
    testcase d_0959:
        description "chapters/2/script-ch2_6.rpy:38 なによ、そんなびっくりした顔しちゃって……。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "なによ、そんなびっくりした顔しちゃって……。" timeout 60.0
        assert "なによ、そんなびっくりした顔しちゃって……。"
    testcase d_0960:
        description "chapters/2/script-ch2_6.rpy:41 おまえってヤツは……。あまり遅いから、心配しちまったじゃねーか。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "おまえってヤツは……。あまり遅いから、心配しちまったじゃねーか。" timeout 60.0
        assert "おまえってヤツは……。あまり遅いから、心配しちまったじゃねーか。"
    testcase d_0961:
        description "chapters/2/script-ch2_6.rpy:43 心配って……。そりゃ、ちょっと戻るの遅くなったけど、まだ深夜ってほどでもないじゃない。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "心配って……。そりゃ、ちょっと戻るの遅くなったけど、まだ深夜ってほどでもないじゃない。" timeout 60.0
        assert "心配って……。そりゃ、ちょっと戻るの遅くなったけど、まだ深夜ってほどでもないじゃない。"
    testcase d_0962:
        description "chapters/2/script-ch2_6.rpy:46 おまえ、昼間のことを忘れてるだろ。あいつらが、また来ないって保証はどこにもないんだぞ！"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "おまえ、昼間のことを忘れてるだろ。あいつらが、また来ないって保証はどこにもないんだぞ！" timeout 60.0
        assert "おまえ、昼間のことを忘れてるだろ。あいつらが、また来ないって保証はどこにもないんだぞ！"
    testcase d_0963:
        description "chapters/2/script-ch2_6.rpy:49 あまり怒らないでください、サイトさん。遅れたのは、わたしにも原因があるんです。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "あまり怒らないでください、サイトさん。遅れたのは、わたしにも原因があるんです。" timeout 60.0
        assert "あまり怒らないでください、サイトさん。遅れたのは、わたしにも原因があるんです。"
    testcase d_0964:
        description "chapters/2/script-ch2_6.rpy:52 シエスタ？"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "シエスタ？" timeout 60.0
        assert "シエスタ？"
    testcase d_0965:
        description "chapters/2/script-ch2_6.rpy:54 ミス・ヴァリエールとわたしで、しばらくお話をしていたんです。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "ミス・ヴァリエールとわたしで、しばらくお話をしていたんです。" timeout 60.0
        assert "ミス・ヴァリエールとわたしで、しばらくお話をしていたんです。"
    testcase d_0966:
        description "chapters/2/script-ch2_6.rpy:56 話？いったい、なんの……。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "話？いったい、なんの……。" timeout 60.0
        assert "話？いったい、なんの……。"
    testcase d_0967:
        description "chapters/2/script-ch2_6.rpy:59 女同士の話ですので、もちろん、サイトさんには内緒です。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "女同士の話ですので、もちろん、サイトさんには内緒です。" timeout 60.0
        assert "女同士の話ですので、もちろん、サイトさんには内緒です。"
    testcase d_0968:
        description "chapters/2/script-ch2_6.rpy:62 あ、そ、そうなの。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "あ、そ、そうなの。" timeout 60.0
        assert "あ、そ、そうなの。"
    testcase d_0969:
        description "chapters/2/script-ch2_6.rpy:63 （女同士の大事な話か……。　ちょっとドキドキする響きかもしれない）"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "（女同士の大事な話か……。　ちょっとドキドキする響きかもしれない）" timeout 60.0
        assert "（女同士の大事な話か……。　ちょっとドキドキする響きかもしれない）"
    testcase d_0970:
        description "chapters/2/script-ch2_6.rpy:66 ハルナには謝らなくてはならないわ。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "ハルナには謝らなくてはならないわ。" timeout 60.0
        assert "ハルナには謝らなくてはならないわ。"
    testcase d_0971:
        description "chapters/2/script-ch2_6.rpy:69 ルイズ？"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "ルイズ？" timeout 60.0
        assert "ルイズ？"
    testcase d_0972:
        description "chapters/2/script-ch2_6.rpy:72 わたし、急に部屋の人数が増えたんで、なんだか落ち着かなくてイライラしてたみたい。ごめんな"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "わたし、急に部屋の人数が増えたんで、なんだか落ち着かなくてイライラしてたみたい。ごめんなさい。" timeout 60.0
        assert "わたし、急に部屋の人数が増えたんで、なんだか落ち着かなくてイライラしてたみたい。ごめんなさい。"
    testcase d_0973:
        description "chapters/2/script-ch2_6.rpy:74 は……い、いえ……。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "は……い、いえ……。" timeout 60.0
        assert "は……い、いえ……。"
    testcase d_0974:
        description "chapters/2/script-ch2_6.rpy:76 さっき言ったことは気にしないで。明日もゆっくりしていてね。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "さっき言ったことは気にしないで。明日もゆっくりしていてね。" timeout 60.0
        assert "さっき言ったことは気にしないで。明日もゆっくりしていてね。"
    testcase d_0975:
        description "chapters/2/script-ch2_6.rpy:78 はい……。ありがとうございます。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "はい……。ありがとうございます。" timeout 60.0
        assert "はい……。ありがとうございます。"
    testcase d_0976:
        description "chapters/2/script-ch2_6.rpy:80 （ルイズのヤツ、急に優しそうなことを　言い出したな。　かえって不気味、っつーか怖いな）"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "（ルイズのヤツ、急に優しそうなことを　言い出したな。　かえって不気味、っつーか怖いな）" timeout 60.0
        assert "（ルイズのヤツ、急に優しそうなことを　言い出したな。　かえって不気味、っつーか怖いな）"
    testcase d_0977:
        description "chapters/2/script-ch2_6.rpy:82 ちょっと、シエスタ。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "ちょっと、シエスタ。" timeout 60.0
        assert "ちょっと、シエスタ。"
    testcase d_0978:
        description "chapters/2/script-ch2_6.rpy:85 はい?"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "はい?" timeout 60.0
        assert "はい?"
    testcase d_0979:
        description "chapters/2/script-ch2_6.rpy:87 あのさ……。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "あのさ……。" timeout 60.0
        assert "あのさ……。"
    testcase d_0980:
        description "chapters/2/script-ch2_6.rpy:92 ルイズに、なにかあった？"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "ルイズに、なにかあった？" timeout 60.0
        assert "ルイズに、なにかあった？"
    testcase d_0981:
        description "chapters/2/script-ch2_6.rpy:95 なにかって、なんですか？"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "なにかって、なんですか？" timeout 60.0
        assert "なにかって、なんですか？"
    testcase d_0982:
        description "chapters/2/script-ch2_6.rpy:98 いや……気のせいならいいんだけど、いきなり優しいこと言い出すなんて、なんとなく違和感があ"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "いや……気のせいならいいんだけど、いきなり優しいこと言い出すなんて、なんとなく違和感があってさ。" timeout 60.0
        assert "いや……気のせいならいいんだけど、いきなり優しいこと言い出すなんて、なんとなく違和感があってさ。"
    testcase d_0983:
        description "chapters/2/script-ch2_6.rpy:101 そうですか？特にはなにも。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "そうですか？特にはなにも。" timeout 60.0
        assert "そうですか？特にはなにも。"
    testcase d_0984:
        description "chapters/2/script-ch2_6.rpy:106 そっか。シエスタがなにも感じないってことは、俺の気のせいかな。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "そっか。シエスタがなにも感じないってことは、俺の気のせいかな。" timeout 60.0
        assert "そっか。シエスタがなにも感じないってことは、俺の気のせいかな。"
    testcase d_0985:
        description "chapters/2/script-ch2_6.rpy:111 さっきは何の話をしたの？"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "さっきは何の話をしたの？" timeout 60.0
        assert "さっきは何の話をしたの？"
    testcase d_0986:
        description "chapters/2/script-ch2_6.rpy:113 ですから。それは、秘密の話なので、教えられません。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "ですから。それは、秘密の話なので、教えられません。" timeout 60.0
        assert "ですから。それは、秘密の話なので、教えられません。"
    testcase d_0987:
        description "chapters/2/script-ch2_6.rpy:116 そこをなんとか、頼むよ。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "そこをなんとか、頼むよ。" timeout 60.0
        assert "そこをなんとか、頼むよ。"
    testcase d_0988:
        description "chapters/2/script-ch2_6.rpy:120 女の子の秘密を強引に聞き出そうとするなんて、失礼ですよ。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "女の子の秘密を強引に聞き出そうとするなんて、失礼ですよ。" timeout 60.0
        assert "女の子の秘密を強引に聞き出そうとするなんて、失礼ですよ。"
    testcase d_0989:
        description "chapters/2/script-ch2_6.rpy:123 うっ。そういう言い方をされると弱いなあ。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "うっ。そういう言い方をされると弱いなあ。" timeout 60.0
        assert "うっ。そういう言い方をされると弱いなあ。"
    testcase d_0990:
        description "chapters/2/script-ch2_6.rpy:126 というわけで、これ以上はお話しできません。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "というわけで、これ以上はお話しできません。" timeout 60.0
        assert "というわけで、これ以上はお話しできません。"
    testcase d_0991:
        description "chapters/2/script-ch2_6.rpy:128 うーむ、仕方ないか。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "うーむ、仕方ないか。" timeout 60.0
        assert "うーむ、仕方ないか。"
    testcase d_0992:
        description "chapters/2/script-ch2_6.rpy:134 食器、食堂に戻しておいてくれない？"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "食器、食堂に戻しておいてくれない？" timeout 60.0
        assert "食器、食堂に戻しておいてくれない？"
    testcase d_0993:
        description "chapters/2/script-ch2_6.rpy:136 ああ、はい。分かりました。後でまとめて厨房に持って行きますね。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "ああ、はい。分かりました。後でまとめて厨房に持って行きますね。" timeout 60.0
        assert "ああ、はい。分かりました。後でまとめて厨房に持って行きますね。"
    testcase d_0994:
        description "chapters/2/script-ch2_6.rpy:138 手間かけさせちゃって、ごめん。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "手間かけさせちゃって、ごめん。" timeout 60.0
        assert "手間かけさせちゃって、ごめん。"
    testcase d_0995:
        description "chapters/2/script-ch2_6.rpy:140 いいんですよ、これくらい。そういえば、お食事はおいしかったですか？"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "いいんですよ、これくらい。そういえば、お食事はおいしかったですか？" timeout 60.0
        assert "いいんですよ、これくらい。そういえば、お食事はおいしかったですか？"
    testcase d_0996:
        description "chapters/2/script-ch2_6.rpy:143 うん、とっても。ありがとう、シエスタ。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "うん、とっても。ありがとう、シエスタ。" timeout 60.0
        assert "うん、とっても。ありがとう、シエスタ。"
    testcase d_0997:
        description "chapters/2/script-ch2_6.rpy:146 ふふっ、どういたしまして。"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until "ふふっ、どういたしまして。" timeout 60.0
        assert "ふふっ、どういたしまして。"
    testcase d_0998:
        description "chapters/2/script-ch2_6.rpy:151 （それにしても……上機嫌って言うより、　愛想が良いって感じだな）"
        $ qa_reset_state()
        run Jump("ch2_6_night")
        advance until "（それにしても……上機嫌って言うより、　愛想が良いって感じだな）" timeout 60.0
        assert "（それにしても……上機嫌って言うより、　愛想が良いって感じだな）"
    testcase d_0999:
        description "chapters/2/script-ch2_6.rpy:152 （春奈と仲良くしてくれるなら、　それにこしたことはないんだけど……）"
        $ qa_reset_state()
        run Jump("ch2_6_night")
        advance until "（春奈と仲良くしてくれるなら、　それにこしたことはないんだけど……）" timeout 60.0
        assert "（春奈と仲良くしてくれるなら、　それにこしたことはないんだけど……）"
    testcase d_1000:
        description "chapters/2/script-ch2_6.rpy:153 （これ以上、変なことが起きなきゃいいなあ）"
        $ qa_reset_state()
        run Jump("ch2_6_night")
        advance until "（これ以上、変なことが起きなきゃいいなあ）" timeout 60.0
        assert "（これ以上、変なことが起きなきゃいいなあ）"
    testcase d_1001:
        description "chapters/2/script-ch2_6.rpy:160 それで、どうだったのかね。爆破跡に、なにか手がかりはあったかな。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "それで、どうだったのかね。爆破跡に、なにか手がかりはあったかな。" timeout 60.0
        assert "それで、どうだったのかね。爆破跡に、なにか手がかりはあったかな。"
    testcase d_1002:
        description "chapters/2/script-ch2_6.rpy:163 はい。爆破跡を調査、探索したところ、爆弾の残留物と思わしきものを採取できました。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "はい。爆破跡を調査、探索したところ、爆弾の残留物と思わしきものを採取できました。" timeout 60.0
        assert "はい。爆破跡を調査、探索したところ、爆弾の残留物と思わしきものを採取できました。"
    testcase d_1003:
        description "chapters/2/script-ch2_6.rpy:165 ふむ。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "ふむ。" timeout 60.0
        assert "ふむ。"
    testcase d_1004:
        description "chapters/2/script-ch2_6.rpy:167 詳細な分析はまだ時間がかかると思われますが、ひととおり調べた段階で、おおよそ判明したこと"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "詳細な分析はまだ時間がかかると思われますが、ひととおり調べた段階で、おおよそ判明したことがあります。" timeout 60.0
        assert "詳細な分析はまだ時間がかかると思われますが、ひととおり調べた段階で、おおよそ判明したことがあります。"
    testcase d_1005:
        description "chapters/2/script-ch2_6.rpy:170 というと？"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "というと？" timeout 60.0
        assert "というと？"
    testcase d_1006:
        description "chapters/2/script-ch2_6.rpy:172 あの爆弾の調合方法は、普通に流通されているものとは違う……。ということです。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "あの爆弾の調合方法は、普通に流通されているものとは違う……。ということです。" timeout 60.0
        assert "あの爆弾の調合方法は、普通に流通されているものとは違う……。ということです。"
    testcase d_1007:
        description "chapters/2/script-ch2_6.rpy:174 破壊力、範囲などを見ても、まるで違います。まさに軍用と見て間違いはないかと。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "破壊力、範囲などを見ても、まるで違います。まさに軍用と見て間違いはないかと。" timeout 60.0
        assert "破壊力、範囲などを見ても、まるで違います。まさに軍用と見て間違いはないかと。"
    testcase d_1008:
        description "chapters/2/script-ch2_6.rpy:176 ……ふむ。それは、確かなのかね。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "……ふむ。それは、確かなのかね。" timeout 60.0
        assert "……ふむ。それは、確かなのかね。"
    testcase d_1009:
        description "chapters/2/script-ch2_6.rpy:179 ええ、間違いありません。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "ええ、間違いありません。" timeout 60.0
        assert "ええ、間違いありません。"
    testcase d_1010:
        description "chapters/2/script-ch2_6.rpy:182 つまり、君は……。この事件の裏には国ないしは軍隊が絡んでいると……、そう言いたいのかね？"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "つまり、君は……。この事件の裏には国ないしは軍隊が絡んでいると……、そう言いたいのかね？" timeout 60.0
        assert "つまり、君は……。この事件の裏には国ないしは軍隊が絡んでいると……、そう言いたいのかね？"
    testcase d_1011:
        description "chapters/2/script-ch2_6.rpy:185 いえ、まだ確定はできませんが……。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "いえ、まだ確定はできませんが……。" timeout 60.0
        assert "いえ、まだ確定はできませんが……。"
    testcase d_1012:
        description "chapters/2/script-ch2_6.rpy:188 ただ、爆弾の構造を類推し、我が国を含めた各国の爆弾技術と照らし合わせれば……。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "ただ、爆弾の構造を類推し、我が国を含めた各国の爆弾技術と照らし合わせれば……。" timeout 60.0
        assert "ただ、爆弾の構造を類推し、我が国を含めた各国の爆弾技術と照らし合わせれば……。"
    testcase d_1013:
        description "chapters/2/script-ch2_6.rpy:191 犯人がどこの国の人間か、あるいはどこの団体に所属しているのかが絞られるわけじゃな。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "犯人がどこの国の人間か、あるいはどこの団体に所属しているのかが絞られるわけじゃな。" timeout 60.0
        assert "犯人がどこの国の人間か、あるいはどこの団体に所属しているのかが絞られるわけじゃな。"
    testcase d_1014:
        description "chapters/2/script-ch2_6.rpy:193 はい。多少、時間はかかりますが……。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "はい。多少、時間はかかりますが……。" timeout 60.0
        assert "はい。多少、時間はかかりますが……。"
    testcase d_1015:
        description "chapters/2/script-ch2_6.rpy:195 分かった。よろしく頼む。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "分かった。よろしく頼む。" timeout 60.0
        assert "分かった。よろしく頼む。"
    testcase d_1016:
        description "chapters/2/script-ch2_6.rpy:197 時間があれば腰を据えて調査してもらうべきなんじゃろうが、そういうわけにもいくまい。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "時間があれば腰を据えて調査してもらうべきなんじゃろうが、そういうわけにもいくまい。" timeout 60.0
        assert "時間があれば腰を据えて調査してもらうべきなんじゃろうが、そういうわけにもいくまい。"
    testcase d_1017:
        description "chapters/2/script-ch2_6.rpy:200 しかし……。一体、何が起きてるのでしょう？"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "しかし……。一体、何が起きてるのでしょう？" timeout 60.0
        assert "しかし……。一体、何が起きてるのでしょう？"
    testcase d_1018:
        description "chapters/2/script-ch2_6.rpy:202 先日のレコン・キスタ軍との戦争といい、まったく物騒になったものです。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "先日のレコン・キスタ軍との戦争といい、まったく物騒になったものです。" timeout 60.0
        assert "先日のレコン・キスタ軍との戦争といい、まったく物騒になったものです。"
    testcase d_1019:
        description "chapters/2/script-ch2_6.rpy:205 それは我々の推測すべき範囲を超えておる。まずは生徒の安全を確保することに全力を注がねばな"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "それは我々の推測すべき範囲を超えておる。まずは生徒の安全を確保することに全力を注がねばならん。" timeout 60.0
        assert "それは我々の推測すべき範囲を超えておる。まずは生徒の安全を確保することに全力を注がねばならん。"
    testcase d_1020:
        description "chapters/2/script-ch2_6.rpy:208 は、そ、そうですね。急いで調べておきます。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "は、そ、そうですね。急いで調べておきます。" timeout 60.0
        assert "は、そ、そうですね。急いで調べておきます。"
    testcase d_1021:
        description "chapters/2/script-ch2_6.rpy:211 このまま、騒ぎが大きくならなければいいが……。今は、祈るのみじゃな。"
        $ qa_reset_state()
        run Jump("ch2_6_cabinet")
        advance until "このまま、騒ぎが大きくならなければいいが……。今は、祈るのみじゃな。" timeout 60.0
        assert "このまま、騒ぎが大きくならなければいいが……。今は、祈るのみじゃな。"
    testcase d_1022:
        description "chapters/2/script-ch2_6.rpy:217 （うー、やれやれ。　もう朝なのか）"
        $ qa_reset_state()
        run Jump("ch2_6_morning")
        advance until "（うー、やれやれ。　もう朝なのか）" timeout 60.0
        assert "（うー、やれやれ。　もう朝なのか）"
    testcase d_1023:
        description "chapters/2/script-ch2_6.rpy:218 （なんか、最近疲れてばっかりだなぁ……）"
        $ qa_reset_state()
        run Jump("ch2_6_morning")
        advance until "（なんか、最近疲れてばっかりだなぁ……）" timeout 60.0
        assert "（なんか、最近疲れてばっかりだなぁ……）"
    testcase d_1024:
        description "chapters/2/script-ch2_6.rpy:219 （さて……これからどうしよう。　誰かを誘って、どっかに行こうか）"
        $ qa_reset_state()
        run Jump("ch2_6_morning")
        advance until "（さて……これからどうしよう。　誰かを誘って、どっかに行こうか）" timeout 60.0
        assert "（さて……これからどうしよう。　誰かを誘って、どっかに行こうか）"
    testcase d_1025:
        description "chapters/2/script-ch2_6.rpy:256 おーいルイズー。って、何、出かける用意してるんだ？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "おーいルイズー。って、何、出かける用意してるんだ？" timeout 60.0
        assert "おーいルイズー。って、何、出かける用意してるんだ？"
    testcase d_1026:
        description "chapters/2/script-ch2_6.rpy:260 あ、サイト。いいところに来たわね。これから牧場に出かけるわよ！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "あ、サイト。いいところに来たわね。これから牧場に出かけるわよ！" timeout 60.0
        assert "あ、サイト。いいところに来たわね。これから牧場に出かけるわよ！"
    testcase d_1027:
        description "chapters/2/script-ch2_6.rpy:263 へ？なんで牧場？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "へ？なんで牧場？" timeout 60.0
        assert "へ？なんで牧場？"
    testcase d_1028:
        description "chapters/2/script-ch2_6.rpy:266 ごちゃごちゃ言わない！さあっ、行くわよ！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "ごちゃごちゃ言わない！さあっ、行くわよ！" timeout 60.0
        assert "ごちゃごちゃ言わない！さあっ、行くわよ！"
    testcase d_1029:
        description "chapters/2/script-ch2_6.rpy:269 って待て、なんだこの急展開っ！？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "って待て、なんだこの急展開っ！？" timeout 60.0
        assert "って待て、なんだこの急展開っ！？"
    testcase d_1030:
        description "chapters/2/script-ch2_6.rpy:272 見なさい、青い空に白い雲、朝の爽やかな空気！気持ちも晴れやかになるわね！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "見なさい、青い空に白い雲、朝の爽やかな空気！気持ちも晴れやかになるわね！" timeout 60.0
        assert "見なさい、青い空に白い雲、朝の爽やかな空気！気持ちも晴れやかになるわね！"
    testcase d_1031:
        description "chapters/2/script-ch2_6.rpy:274 ああ、そうだな。確かに気持ちいいな。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "ああ、そうだな。確かに気持ちいいな。" timeout 60.0
        assert "ああ、そうだな。確かに気持ちいいな。"
    testcase d_1032:
        description "chapters/2/script-ch2_6.rpy:277 って、あれ？どこに行ったんだ、あいつは？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "って、あれ？どこに行ったんだ、あいつは？" timeout 60.0
        assert "って、あれ？どこに行ったんだ、あいつは？"
    testcase d_1033:
        description "chapters/2/script-ch2_6.rpy:280 お待たせ！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "お待たせ！" timeout 60.0
        assert "お待たせ！"
    testcase d_1034:
        description "chapters/2/script-ch2_6.rpy:282 なんだ、どこに行ってたんだ？それに、おまえその手に持ってるのは？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "なんだ、どこに行ってたんだ？それに、おまえその手に持ってるのは？" timeout 60.0
        assert "なんだ、どこに行ってたんだ？それに、おまえその手に持ってるのは？"
    testcase d_1035:
        description "chapters/2/script-ch2_6.rpy:284 あら、見たことないの？牛乳よ。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "あら、見たことないの？牛乳よ。" timeout 60.0
        assert "あら、見たことないの？牛乳よ。"
    testcase d_1036:
        description "chapters/2/script-ch2_6.rpy:286 いや、それはまあ見れば分かるっていうか、知ってるけどさ。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "いや、それはまあ見れば分かるっていうか、知ってるけどさ。" timeout 60.0
        assert "いや、それはまあ見れば分かるっていうか、知ってるけどさ。"
    testcase d_1037:
        description "chapters/2/script-ch2_6.rpy:288 ふっふっふ。たった今、牧場の人からもらってきた、絞りたてのものよ！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "ふっふっふ。たった今、牧場の人からもらってきた、絞りたてのものよ！" timeout 60.0
        assert "ふっふっふ。たった今、牧場の人からもらってきた、絞りたてのものよ！"
    testcase d_1038:
        description "chapters/2/script-ch2_6.rpy:290 そりゃうまそうだな……。って、あれ、おまえそんなに牛乳好きだっけ？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "そりゃうまそうだな……。って、あれ、おまえそんなに牛乳好きだっけ？" timeout 60.0
        assert "そりゃうまそうだな……。って、あれ、おまえそんなに牛乳好きだっけ？"
    testcase d_1039:
        description "chapters/2/script-ch2_6.rpy:292 これは挑戦なの。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "これは挑戦なの。" timeout 60.0
        assert "これは挑戦なの。"
    testcase d_1040:
        description "chapters/2/script-ch2_6.rpy:294 挑戦？ご主人様、いったい何をする気ナノデスカ？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "挑戦？ご主人様、いったい何をする気ナノデスカ？" timeout 60.0
        assert "挑戦？ご主人様、いったい何をする気ナノデスカ？"
    testcase d_1041:
        description "chapters/2/script-ch2_6.rpy:296 別にサイトには何もしないわよ。たとえていうと、叡智の実践、知識の証明！ってところかしらね"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "別にサイトには何もしないわよ。たとえていうと、叡智の実践、知識の証明！ってところかしらね？" timeout 60.0
        assert "別にサイトには何もしないわよ。たとえていうと、叡智の実践、知識の証明！ってところかしらね？"
    testcase d_1042:
        description "chapters/2/script-ch2_6.rpy:298 ごめん、全然分かんねえ。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "ごめん、全然分かんねえ。" timeout 60.0
        assert "ごめん、全然分かんねえ。"
    testcase d_1043:
        description "chapters/2/script-ch2_6.rpy:300 牛乳を飲むと大きくなるって言うじゃない？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "牛乳を飲むと大きくなるって言うじゃない？" timeout 60.0
        assert "牛乳を飲むと大きくなるって言うじゃない？"
    testcase d_1044:
        description "chapters/2/script-ch2_6.rpy:302 なにが？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "なにが？" timeout 60.0
        assert "なにが？"
    testcase d_1045:
        description "chapters/2/script-ch2_6.rpy:304 ……いろいろよ！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "……いろいろよ！" timeout 60.0
        assert "……いろいろよ！"
    testcase d_1046:
        description "chapters/2/script-ch2_6.rpy:306 確かに、貴族たるわたしが牛の乳を直接飲むなんて真似、はしたないと言えばはしたないわ。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "確かに、貴族たるわたしが牛の乳を直接飲むなんて真似、はしたないと言えばはしたないわ。" timeout 60.0
        assert "確かに、貴族たるわたしが牛の乳を直接飲むなんて真似、はしたないと言えばはしたないわ。"
    testcase d_1047:
        description "chapters/2/script-ch2_6.rpy:308 でも、ここで牛乳を飲まなきゃ、このまま、大きくなれないの！きっとそうよ、そうに決まってる"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "でも、ここで牛乳を飲まなきゃ、このまま、大きくなれないの！きっとそうよ、そうに決まってるわ。" timeout 60.0
        assert "でも、ここで牛乳を飲まなきゃ、このまま、大きくなれないの！きっとそうよ、そうに決まってるわ。"
    testcase d_1048:
        description "chapters/2/script-ch2_6.rpy:310 ならば！言い伝えに賭けるのもまたひとつの道というものよ。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "ならば！言い伝えに賭けるのもまたひとつの道というものよ。" timeout 60.0
        assert "ならば！言い伝えに賭けるのもまたひとつの道というものよ。"
    testcase d_1049:
        description "chapters/2/script-ch2_6.rpy:312 ふふふふふふふふ……。これを飲めばキュルケなんて、すぐに抜かしてみせるわ……。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "ふふふふふふふふ……。これを飲めばキュルケなんて、すぐに抜かしてみせるわ……。" timeout 60.0
        assert "ふふふふふふふふ……。これを飲めばキュルケなんて、すぐに抜かしてみせるわ……。"
    testcase d_1050:
        description "chapters/2/script-ch2_6.rpy:314 はあ。いいんだけどさ……。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "はあ。いいんだけどさ……。" timeout 60.0
        assert "はあ。いいんだけどさ……。"
    testcase d_1051:
        description "chapters/2/script-ch2_6.rpy:320 大きくって、どこが？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "大きくって、どこが？" timeout 60.0
        assert "大きくって、どこが？"
    testcase d_1052:
        description "chapters/2/script-ch2_6.rpy:325 ど、どこって……。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "ど、どこって……。" timeout 60.0
        assert "ど、どこって……。"
    testcase d_1053:
        description "chapters/2/script-ch2_6.rpy:327 そ、そんなの、どうでもいいでしょ！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "そ、そんなの、どうでもいいでしょ！" timeout 60.0
        assert "そ、そんなの、どうでもいいでしょ！"
    testcase d_1054:
        description "chapters/2/script-ch2_6.rpy:330 んー？ははあ、分かった。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "んー？ははあ、分かった。" timeout 60.0
        assert "んー？ははあ、分かった。"
    testcase d_1055:
        description "chapters/2/script-ch2_6.rpy:333 胸を大きくしたいんだろ。いやあ、牛乳を１杯飲んだくらいで、いきなり大きくなったりはしない"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "胸を大きくしたいんだろ。いやあ、牛乳を１杯飲んだくらいで、いきなり大きくなったりはしないぞー？" timeout 60.0
        assert "胸を大きくしたいんだろ。いやあ、牛乳を１杯飲んだくらいで、いきなり大きくなったりはしないぞー？"
    testcase d_1056:
        description "chapters/2/script-ch2_6.rpy:336 うるさいっ！余計なお世話よっ！！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "うるさいっ！余計なお世話よっ！！" timeout 60.0
        assert "うるさいっ！余計なお世話よっ！！"
    testcase d_1057:
        description "chapters/2/script-ch2_6.rpy:341 ぐはっ！いたっ！おわたあっ！！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "ぐはっ！いたっ！おわたあっ！！" timeout 60.0
        assert "ぐはっ！いたっ！おわたあっ！！"
    testcase d_1058:
        description "chapters/2/script-ch2_6.rpy:343 はーっ、はーっ、はーっ……。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "はーっ、はーっ、はーっ……。" timeout 60.0
        assert "はーっ、はーっ、はーっ……。"
    testcase d_1059:
        description "chapters/2/script-ch2_6.rpy:349 無理しなくたっていいじゃん。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "無理しなくたっていいじゃん。" timeout 60.0
        assert "無理しなくたっていいじゃん。"
    testcase d_1060:
        description "chapters/2/script-ch2_6.rpy:354 はあ？なによ、無理って！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "はあ？なによ、無理って！" timeout 60.0
        assert "はあ？なによ、無理って！"
    testcase d_1061:
        description "chapters/2/script-ch2_6.rpy:357 落ち着け。人の話はよーく聞け。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "落ち着け。人の話はよーく聞け。" timeout 60.0
        assert "落ち着け。人の話はよーく聞け。"
    testcase d_1062:
        description "chapters/2/script-ch2_6.rpy:359 無理に大きくなろうとしなくたって、今のまま、自然に大きくなるのを待てばいいじゃないか。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "無理に大きくなろうとしなくたって、今のまま、自然に大きくなるのを待てばいいじゃないか。" timeout 60.0
        assert "無理に大きくなろうとしなくたって、今のまま、自然に大きくなるのを待てばいいじゃないか。"
    testcase d_1063:
        description "chapters/2/script-ch2_6.rpy:361 努力するのが悪いとは言わないけど、無理に背伸びしなくったって、今のままでも十分なんだから"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "努力するのが悪いとは言わないけど、無理に背伸びしなくったって、今のままでも十分なんだからさ。" timeout 60.0
        assert "努力するのが悪いとは言わないけど、無理に背伸びしなくったって、今のままでも十分なんだからさ。"
    testcase d_1064:
        description "chapters/2/script-ch2_6.rpy:364 え……あの、ええと、サイト？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "え……あの、ええと、サイト？" timeout 60.0
        assert "え……あの、ええと、サイト？"
    testcase d_1065:
        description "chapters/2/script-ch2_6.rpy:368 変に無理をして、体をこわしたりしたらそれこそ本末転倒だろ？あまり気張らずに、楽な気持ちで"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "変に無理をして、体をこわしたりしたらそれこそ本末転倒だろ？あまり気張らずに、楽な気持ちでいけよ。" timeout 60.0
        assert "変に無理をして、体をこわしたりしたらそれこそ本末転倒だろ？あまり気張らずに、楽な気持ちでいけよ。"
    testcase d_1066:
        description "chapters/2/script-ch2_6.rpy:370 あ……うん。その、無理するつもりは……。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "あ……うん。その、無理するつもりは……。" timeout 60.0
        assert "あ……うん。その、無理するつもりは……。"
    testcase d_1067:
        description "chapters/2/script-ch2_6.rpy:372 って、あの、ええと……。ちょ、ちょっと試そうと思っただけだし。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "って、あの、ええと……。ちょ、ちょっと試そうと思っただけだし。" timeout 60.0
        assert "って、あの、ええと……。ちょ、ちょっと試そうと思っただけだし。"
    testcase d_1068:
        description "chapters/2/script-ch2_6.rpy:374 それにあんた……じゃない、男の人って、大きい方が好きって言うじゃない？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "それにあんた……じゃない、男の人って、大きい方が好きって言うじゃない？" timeout 60.0
        assert "それにあんた……じゃない、男の人って、大きい方が好きって言うじゃない？"
    testcase d_1069:
        description "chapters/2/script-ch2_6.rpy:376 そうか？そこらへんは、好みによって違うと思うけどな。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "そうか？そこらへんは、好みによって違うと思うけどな。" timeout 60.0
        assert "そうか？そこらへんは、好みによって違うと思うけどな。"
    testcase d_1070:
        description "chapters/2/script-ch2_6.rpy:378 え、でも確か、サイトって大きい方が好きだって……。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "え、でも確か、サイトって大きい方が好きだって……。" timeout 60.0
        assert "え、でも確か、サイトって大きい方が好きだって……。"
    testcase d_1071:
        description "chapters/2/script-ch2_6.rpy:381 え？俺が大きい方が好きって？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "え？俺が大きい方が好きって？" timeout 60.0
        assert "え？俺が大きい方が好きって？"
    testcase d_1072:
        description "chapters/2/script-ch2_6.rpy:384 な、なんでもないわよ。変なこと聞かないでよ！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "な、なんでもないわよ。変なこと聞かないでよ！" timeout 60.0
        assert "な、なんでもないわよ。変なこと聞かないでよ！"
    testcase d_1073:
        description "chapters/2/script-ch2_6.rpy:390 俺にもくれ。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "俺にもくれ。" timeout 60.0
        assert "俺にもくれ。"
    testcase d_1074:
        description "chapters/2/script-ch2_6.rpy:395 な……！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_1075:
        description "chapters/2/script-ch2_6.rpy:398 いや、だから。俺にも牛乳をわけてくれって言ってるんだけど。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "いや、だから。俺にも牛乳をわけてくれって言ってるんだけど。" timeout 60.0
        assert "いや、だから。俺にも牛乳をわけてくれって言ってるんだけど。"
    testcase d_1076:
        description "chapters/2/script-ch2_6.rpy:401 ええっ、なんで？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "ええっ、なんで？" timeout 60.0
        assert "ええっ、なんで？"
    testcase d_1077:
        description "chapters/2/script-ch2_6.rpy:404 いや、単に新鮮でおいしそうだなーって……。ほかになんかあるのか？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "いや、単に新鮮でおいしそうだなーって……。ほかになんかあるのか？" timeout 60.0
        assert "いや、単に新鮮でおいしそうだなーって……。ほかになんかあるのか？"
    testcase d_1078:
        description "chapters/2/script-ch2_6.rpy:407 駄目。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "駄目。" timeout 60.0
        assert "駄目。"
    testcase d_1079:
        description "chapters/2/script-ch2_6.rpy:410 なんでっ！？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "なんでっ！？" timeout 60.0
        assert "なんでっ！？"
    testcase d_1080:
        description "chapters/2/script-ch2_6.rpy:412 あんたにわけてあげる分はないわ。これでも、牧場の人にお願いしてわざわざ貰ってきてるんだか"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "あんたにわけてあげる分はないわ。これでも、牧場の人にお願いしてわざわざ貰ってきてるんだから。" timeout 60.0
        assert "あんたにわけてあげる分はないわ。これでも、牧場の人にお願いしてわざわざ貰ってきてるんだから。"
    testcase d_1081:
        description "chapters/2/script-ch2_6.rpy:415 ちぇー、まあ仕方ないか。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until "ちぇー、まあ仕方ないか。" timeout 60.0
        assert "ちぇー、まあ仕方ないか。"
    testcase d_1082:
        description "chapters/2/script-ch2_7.rpy:12 と・に・か・く。わたしは飲むの。飲んでみせるの！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "と・に・か・く。わたしは飲むの。飲んでみせるの！" timeout 60.0
        assert "と・に・か・く。わたしは飲むの。飲んでみせるの！"
    testcase d_1083:
        description "chapters/2/script-ch2_7.rpy:14 今に見てなさい！キュルケやシエスタなんて足元にも及ばないほどおっきくなってやるんだからー"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "今に見てなさい！キュルケやシエスタなんて足元にも及ばないほどおっきくなってやるんだからーっ！" timeout 60.0
        assert "今に見てなさい！キュルケやシエスタなんて足元にも及ばないほどおっきくなってやるんだからーっ！"
    testcase d_1084:
        description "chapters/2/script-ch2_7.rpy:15 （はあ……ルイズも、いろいろ苦労して　るんだなぁ。　その根性には感心するわ、本当）"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "（はあ……ルイズも、いろいろ苦労して　るんだなぁ。　その根性には感心するわ、本当）" timeout 60.0
        assert "（はあ……ルイズも、いろいろ苦労して　るんだなぁ。　その根性には感心するわ、本当）"
    testcase d_1085:
        description "chapters/2/script-ch2_7.rpy:17 いいけど、あまり飲みすぎておなかこわすなよ？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "いいけど、あまり飲みすぎておなかこわすなよ？" timeout 60.0
        assert "いいけど、あまり飲みすぎておなかこわすなよ？"
    testcase d_1086:
        description "chapters/2/script-ch2_7.rpy:19 いいえっ！一度決めた以上は前進あるのみよ！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "いいえっ！一度決めた以上は前進あるのみよ！" timeout 60.0
        assert "いいえっ！一度決めた以上は前進あるのみよ！"
    testcase d_1087:
        description "chapters/2/script-ch2_7.rpy:21 たとえ倒れるときでも前のめり！それがヴァリエール家の生き様よ！"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "たとえ倒れるときでも前のめり！それがヴァリエール家の生き様よ！" timeout 60.0
        assert "たとえ倒れるときでも前のめり！それがヴァリエール家の生き様よ！"
    testcase d_1088:
        description "chapters/2/script-ch2_7.rpy:22 （生き様にまで発展してるよ、おい）"
        $ qa_reset_state()
        run Jump("date_louise_ch2_7")
        advance until "（生き様にまで発展してるよ、おい）" timeout 60.0
        assert "（生き様にまで発展してるよ、おい）"
    testcase d_1089:
        description "chapters/2/script-ch2_7.rpy:32 あ、おはようございます、サイトさん。"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "あ、おはようございます、サイトさん。" timeout 60.0
        assert "あ、おはようございます、サイトさん。"
    testcase d_1090:
        description "chapters/2/script-ch2_7.rpy:35 やあ、シエスタ。ここにいたんだ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "やあ、シエスタ。ここにいたんだ。" timeout 60.0
        assert "やあ、シエスタ。ここにいたんだ。"
    testcase d_1091:
        description "chapters/2/script-ch2_7.rpy:37 今日は仕事忙しい？"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "今日は仕事忙しい？" timeout 60.0
        assert "今日は仕事忙しい？"
    testcase d_1092:
        description "chapters/2/script-ch2_7.rpy:39 いいえ。今日はお休みをもらったんで、お菓子作りをしてみようと思いまして。"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "いいえ。今日はお休みをもらったんで、お菓子作りをしてみようと思いまして。" timeout 60.0
        assert "いいえ。今日はお休みをもらったんで、お菓子作りをしてみようと思いまして。"
    testcase d_1093:
        description "chapters/2/script-ch2_7.rpy:42 へえ、シエスタらしいな。それで、何を作るのかな。"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "へえ、シエスタらしいな。それで、何を作るのかな。" timeout 60.0
        assert "へえ、シエスタらしいな。それで、何を作るのかな。"
    testcase d_1094:
        description "chapters/2/script-ch2_7.rpy:44 今日は、クッキーにしようかと思ってるんですよ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "今日は、クッキーにしようかと思ってるんですよ。" timeout 60.0
        assert "今日は、クッキーにしようかと思ってるんですよ。"
    testcase d_1095:
        description "chapters/2/script-ch2_7.rpy:47 クッキーかあ。うんうん、焼きたてのクッキーって、香ばしくておいしいよなあ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "クッキーかあ。うんうん、焼きたてのクッキーって、香ばしくておいしいよなあ。" timeout 60.0
        assert "クッキーかあ。うんうん、焼きたてのクッキーって、香ばしくておいしいよなあ。"
    testcase d_1096:
        description "chapters/2/script-ch2_7.rpy:50 あ、そうだ。サイトさんも、一緒にクッキーを作りませんか？"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "あ、そうだ。サイトさんも、一緒にクッキーを作りませんか？" timeout 60.0
        assert "あ、そうだ。サイトさんも、一緒にクッキーを作りませんか？"
    testcase d_1097:
        description "chapters/2/script-ch2_7.rpy:53 え？俺も？"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "え？俺も？" timeout 60.0
        assert "え？俺も？"
    testcase d_1098:
        description "chapters/2/script-ch2_7.rpy:55 そうです。絶対、楽しいですよ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "そうです。絶対、楽しいですよ。" timeout 60.0
        assert "そうです。絶対、楽しいですよ。"
    testcase d_1099:
        description "chapters/2/script-ch2_7.rpy:57 そうだなあ……。"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until "そうだなあ……。" timeout 60.0
        assert "そうだなあ……。"
    testcase d_1100:
        description "chapters/2/script-ch2_7.rpy:70 いや、遠慮しておくよ。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "いや、遠慮しておくよ。" timeout 60.0
        assert "いや、遠慮しておくよ。"
    testcase d_1101:
        description "chapters/2/script-ch2_7.rpy:73 駄目ですか……？"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "駄目ですか……？" timeout 60.0
        assert "駄目ですか……？"
    testcase d_1102:
        description "chapters/2/script-ch2_7.rpy:77 せっかくだけど、俺じゃシエスタの足手まといになるだけだしなあ。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "せっかくだけど、俺じゃシエスタの足手まといになるだけだしなあ。" timeout 60.0
        assert "せっかくだけど、俺じゃシエスタの足手まといになるだけだしなあ。"
    testcase d_1103:
        description "chapters/2/script-ch2_7.rpy:80 え、あ、あの、わたしなんてそんなに大したもの作れるわけじゃありませんし、それにサイトさん"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "え、あ、あの、わたしなんてそんなに大したもの作れるわけじゃありませんし、それにサイトさんだって、何かできますよ。" timeout 60.0
        assert "え、あ、あの、わたしなんてそんなに大したもの作れるわけじゃありませんし、それにサイトさんだって、何かできますよ。"
    testcase d_1104:
        description "chapters/2/script-ch2_7.rpy:83 うーん、そうだなぁ……。じゃあ、やってみますか。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "うーん、そうだなぁ……。じゃあ、やってみますか。" timeout 60.0
        assert "うーん、そうだなぁ……。じゃあ、やってみますか。"
    testcase d_1105:
        description "chapters/2/script-ch2_7.rpy:86 そうですよ。一緒にやりましょう。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_refuse")
        advance until "そうですよ。一緒にやりましょう。" timeout 60.0
        assert "そうですよ。一緒にやりましょう。"
    testcase d_1106:
        description "chapters/2/script-ch2_7.rpy:93 面白そうだな、やろうか。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_join")
        advance until "面白そうだな、やろうか。" timeout 60.0
        assert "面白そうだな、やろうか。"
    testcase d_1107:
        description "chapters/2/script-ch2_7.rpy:96 本当ですか！"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_join")
        advance until "本当ですか！" timeout 60.0
        assert "本当ですか！"
    testcase d_1108:
        description "chapters/2/script-ch2_7.rpy:99 ま、俺って料理のことなんにも知らないから、足ひっぱるだけかもしれないけど。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_join")
        advance until "ま、俺って料理のことなんにも知らないから、足ひっぱるだけかもしれないけど。" timeout 60.0
        assert "ま、俺って料理のことなんにも知らないから、足ひっぱるだけかもしれないけど。"
    testcase d_1109:
        description "chapters/2/script-ch2_7.rpy:101 いえいえ、そんなことないですよ。一緒に頑張りましょうねっ。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_join")
        advance until "いえいえ、そんなことないですよ。一緒に頑張りましょうねっ。" timeout 60.0
        assert "いえいえ、そんなことないですよ。一緒に頑張りましょうねっ。"
    testcase d_1110:
        description "chapters/2/script-ch2_7.rpy:104 ああ。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_join")
        advance until "ああ。" timeout 60.0
        assert "ああ。"
    testcase d_1111:
        description "chapters/2/script-ch2_7.rpy:111 えーと……。俺は味見専門ということで。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "えーと……。俺は味見専門ということで。" timeout 60.0
        assert "えーと……。俺は味見専門ということで。"
    testcase d_1112:
        description "chapters/2/script-ch2_7.rpy:114 そう……ですか？残念です。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "そう……ですか？残念です。" timeout 60.0
        assert "そう……ですか？残念です。"
    testcase d_1113:
        description "chapters/2/script-ch2_7.rpy:117 せっかくサイトさんとクッキーが作れると思ったのに……。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "せっかくサイトさんとクッキーが作れると思ったのに……。" timeout 60.0
        assert "せっかくサイトさんとクッキーが作れると思ったのに……。"
    testcase d_1114:
        description "chapters/2/script-ch2_7.rpy:120 い、いや、ほら、俺って料理苦手だし……。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "い、いや、ほら、俺って料理苦手だし……。" timeout 60.0
        assert "い、いや、ほら、俺って料理苦手だし……。"
    testcase d_1115:
        description "chapters/2/script-ch2_7.rpy:122 （いじいじ）"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "（いじいじ）" timeout 60.0
        assert "（いじいじ）"
    testcase d_1116:
        description "chapters/2/script-ch2_7.rpy:125 ......。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1117:
        description "chapters/2/script-ch2_7.rpy:127 （いじいじ）"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "（いじいじ）" timeout 60.0
        assert "（いじいじ）"
    testcase d_1118:
        description "chapters/2/script-ch2_7.rpy:130 分かったよ。俺も手伝ってみるよ。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "分かったよ。俺も手伝ってみるよ。" timeout 60.0
        assert "分かったよ。俺も手伝ってみるよ。"
    testcase d_1119:
        description "chapters/2/script-ch2_7.rpy:133 え、本当ですか？それじゃあ、一緒にやりましょう！"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "え、本当ですか？それじゃあ、一緒にやりましょう！" timeout 60.0
        assert "え、本当ですか？それじゃあ、一緒にやりましょう！"
    testcase d_1120:
        description "chapters/2/script-ch2_7.rpy:135 （しまった、シエスタにはめられた？）"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_taste")
        advance until "（しまった、シエスタにはめられた？）" timeout 60.0
        assert "（しまった、シエスタにはめられた？）"
    testcase d_1121:
        description "chapters/2/script-ch2_7.rpy:142 それじゃ、このバターを柔らかくペースト状になるまで練ってください。わたしは、その間に粉の"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "それじゃ、このバターを柔らかくペースト状になるまで練ってください。わたしは、その間に粉の準備をしますから。" timeout 60.0
        assert "それじゃ、このバターを柔らかくペースト状になるまで練ってください。わたしは、その間に粉の準備をしますから。"
    testcase d_1122:
        description "chapters/2/script-ch2_7.rpy:144 ん、分かった。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "ん、分かった。" timeout 60.0
        assert "ん、分かった。"
    testcase d_1123:
        description "chapters/2/script-ch2_7.rpy:147 ……むう。結構大変だな、これ。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "……むう。結構大変だな、これ。" timeout 60.0
        assert "……むう。結構大変だな、これ。"
    testcase d_1124:
        description "chapters/2/script-ch2_7.rpy:150 できましたか？"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "できましたか？" timeout 60.0
        assert "できましたか？"
    testcase d_1125:
        description "chapters/2/script-ch2_7.rpy:153 あー、うん。一応。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "あー、うん。一応。" timeout 60.0
        assert "あー、うん。一応。"
    testcase d_1126:
        description "chapters/2/script-ch2_7.rpy:155 それじゃ、砂糖と卵の黄身を入れるんで、またよくかき混ぜてください。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "それじゃ、砂糖と卵の黄身を入れるんで、またよくかき混ぜてください。" timeout 60.0
        assert "それじゃ、砂糖と卵の黄身を入れるんで、またよくかき混ぜてください。"
    testcase d_1127:
        description "chapters/2/script-ch2_7.rpy:157 最初に砂糖を入れて、よく混ざったら黄身を入れてくださいね。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "最初に砂糖を入れて、よく混ざったら黄身を入れてくださいね。" timeout 60.0
        assert "最初に砂糖を入れて、よく混ざったら黄身を入れてくださいね。"
    testcase d_1128:
        description "chapters/2/script-ch2_7.rpy:160 了解！"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "了解！" timeout 60.0
        assert "了解！"
    testcase d_1129:
        description "chapters/2/script-ch2_7.rpy:162 （まだ焼いてないのに、　それなりにいい匂いがするな）"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "（まだ焼いてないのに、　それなりにいい匂いがするな）" timeout 60.0
        assert "（まだ焼いてないのに、　それなりにいい匂いがするな）"
    testcase d_1130:
        description "chapters/2/script-ch2_7.rpy:165 どうですかあ？"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "どうですかあ？" timeout 60.0
        assert "どうですかあ？"
    testcase d_1131:
        description "chapters/2/script-ch2_7.rpy:167 かき混ぜたかな。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "かき混ぜたかな。" timeout 60.0
        assert "かき混ぜたかな。"
    testcase d_1132:
        description "chapters/2/script-ch2_7.rpy:169 どれどれ？"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "どれどれ？" timeout 60.0
        assert "どれどれ？"
    testcase d_1133:
        description "chapters/2/script-ch2_7.rpy:171 ……うん、これで大丈夫でしょう。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "……うん、これで大丈夫でしょう。" timeout 60.0
        assert "……うん、これで大丈夫でしょう。"
    testcase d_1134:
        description "chapters/2/script-ch2_7.rpy:173 それじゃ、粉を入れて混ぜるのはわたしがやりますね。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "それじゃ、粉を入れて混ぜるのはわたしがやりますね。" timeout 60.0
        assert "それじゃ、粉を入れて混ぜるのはわたしがやりますね。"
    testcase d_1135:
        description "chapters/2/script-ch2_7.rpy:175 うん、よろしく。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "うん、よろしく。" timeout 60.0
        assert "うん、よろしく。"
    testcase d_1136:
        description "chapters/2/script-ch2_7.rpy:177 はい。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_1137:
        description "chapters/2/script-ch2_7.rpy:178 （うーむむむ。　実に手際が良くて軽やかだ）"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "（うーむむむ。　実に手際が良くて軽やかだ）" timeout 60.0
        assert "（うーむむむ。　実に手際が良くて軽やかだ）"
    testcase d_1138:
        description "chapters/2/script-ch2_7.rpy:180 あとは、生地を並べて……。オーブンに入れて……、と。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "あとは、生地を並べて……。オーブンに入れて……、と。" timeout 60.0
        assert "あとは、生地を並べて……。オーブンに入れて……、と。"
    testcase d_1139:
        description "chapters/2/script-ch2_7.rpy:182 あとは、うまく焼けるのを待つだけです。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "あとは、うまく焼けるのを待つだけです。" timeout 60.0
        assert "あとは、うまく焼けるのを待つだけです。"
    testcase d_1140:
        description "chapters/2/script-ch2_7.rpy:185 できあがるのが楽しみだね。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "できあがるのが楽しみだね。" timeout 60.0
        assert "できあがるのが楽しみだね。"
    testcase d_1141:
        description "chapters/2/script-ch2_7.rpy:187 はい。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_1142:
        description "chapters/2/script-ch2_7.rpy:190 そろそろいいかしら。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "そろそろいいかしら。" timeout 60.0
        assert "そろそろいいかしら。"
    testcase d_1143:
        description "chapters/2/script-ch2_7.rpy:192 どれどれ？……うん！いい感じです。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "どれどれ？……うん！いい感じです。" timeout 60.0
        assert "どれどれ？……うん！いい感じです。"
    testcase d_1144:
        description "chapters/2/script-ch2_7.rpy:195 どれどれ？へえ……いい匂いだなあ。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "どれどれ？へえ……いい匂いだなあ。" timeout 60.0
        assert "どれどれ？へえ……いい匂いだなあ。"
    testcase d_1145:
        description "chapters/2/script-ch2_7.rpy:197 サイトさん、どうぞ味見してくださいな。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "サイトさん、どうぞ味見してくださいな。" timeout 60.0
        assert "サイトさん、どうぞ味見してくださいな。"
    testcase d_1146:
        description "chapters/2/script-ch2_7.rpy:199 それじゃ、遠慮なく。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "それじゃ、遠慮なく。" timeout 60.0
        assert "それじゃ、遠慮なく。"
    testcase d_1147:
        description "chapters/2/script-ch2_7.rpy:202 ん！これは美味い！さすがシエスタ、やっぱり美味しいよ。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "ん！これは美味い！さすがシエスタ、やっぱり美味しいよ。" timeout 60.0
        assert "ん！これは美味い！さすがシエスタ、やっぱり美味しいよ。"
    testcase d_1148:
        description "chapters/2/script-ch2_7.rpy:205 ありがとうございます……。サイトさんがいてくれたからです、きっと。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "ありがとうございます……。サイトさんがいてくれたからです、きっと。" timeout 60.0
        assert "ありがとうございます……。サイトさんがいてくれたからです、きっと。"
    testcase d_1149:
        description "chapters/2/script-ch2_7.rpy:208 いやあ、俺って結局何も役に立ってないし。でも、本当に美味しいよ、このクッキー。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "いやあ、俺って結局何も役に立ってないし。でも、本当に美味しいよ、このクッキー。" timeout 60.0
        assert "いやあ、俺って結局何も役に立ってないし。でも、本当に美味しいよ、このクッキー。"
    testcase d_1150:
        description "chapters/2/script-ch2_7.rpy:210 うふふ、どんどん食べてくださいな。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "うふふ、どんどん食べてくださいな。" timeout 60.0
        assert "うふふ、どんどん食べてくださいな。"
    testcase d_1151:
        description "chapters/2/script-ch2_7.rpy:212 俺ばっか食べてたらもったいないよ。シエスタも一緒に食べよう。"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "俺ばっか食べてたらもったいないよ。シエスタも一緒に食べよう。" timeout 60.0
        assert "俺ばっか食べてたらもったいないよ。シエスタも一緒に食べよう。"
    testcase d_1152:
        description "chapters/2/script-ch2_7.rpy:214 あ、はい！"
        $ qa_reset_state()
        run Jump("ch2_7_siesta_kitchen")
        advance until "あ、はい！" timeout 60.0
        assert "あ、はい！"
    testcase d_1153:
        description "chapters/2/script-ch2_7.rpy:223 なあ、タバサ、今日はいい天気だし、たまには外に出かけないか？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "なあ、タバサ、今日はいい天気だし、たまには外に出かけないか？" timeout 60.0
        assert "なあ、タバサ、今日はいい天気だし、たまには外に出かけないか？"
    testcase d_1154:
        description "chapters/2/script-ch2_7.rpy:226 ……その予定。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "……その予定。" timeout 60.0
        assert "……その予定。"
    testcase d_1155:
        description "chapters/2/script-ch2_7.rpy:229 ……ええっ！タバサが外出するのか！？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "……ええっ！タバサが外出するのか！？" timeout 60.0
        assert "……ええっ！タバサが外出するのか！？"
    testcase d_1156:
        description "chapters/2/script-ch2_7.rpy:231 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1157:
        description "chapters/2/script-ch2_7.rpy:234 あ、いや、別に出かけるのが変だと言ってるわけじゃなくてだな。誘いに来たのに先を越されたと"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "あ、いや、別に出かけるのが変だと言ってるわけじゃなくてだな。誘いに来たのに先を越されたというか……。" timeout 60.0
        assert "あ、いや、別に出かけるのが変だと言ってるわけじゃなくてだな。誘いに来たのに先を越されたというか……。"
    testcase d_1158:
        description "chapters/2/script-ch2_7.rpy:237 まあいいや。で、どこへ行くんだ？なんだったら俺、付き合うけど。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "まあいいや。で、どこへ行くんだ？なんだったら俺、付き合うけど。" timeout 60.0
        assert "まあいいや。で、どこへ行くんだ？なんだったら俺、付き合うけど。"
    testcase d_1159:
        description "chapters/2/script-ch2_7.rpy:240 ……街まで、本を買いに。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "……街まで、本を買いに。" timeout 60.0
        assert "……街まで、本を買いに。"
    testcase d_1160:
        description "chapters/2/script-ch2_7.rpy:243 ああ……ごめん、すごく納得した。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "ああ……ごめん、すごく納得した。" timeout 60.0
        assert "ああ……ごめん、すごく納得した。"
    testcase d_1161:
        description "chapters/2/script-ch2_7.rpy:245 ……だから、今日は付き合えない。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "……だから、今日は付き合えない。" timeout 60.0
        assert "……だから、今日は付き合えない。"
    testcase d_1162:
        description "chapters/2/script-ch2_7.rpy:248 はははっ。なーに、そういうことなら荷物持ちくらいしてやるよ。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "はははっ。なーに、そういうことなら荷物持ちくらいしてやるよ。" timeout 60.0
        assert "はははっ。なーに、そういうことなら荷物持ちくらいしてやるよ。"
    testcase d_1163:
        description "chapters/2/script-ch2_7.rpy:250 ……いいの？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "……いいの？" timeout 60.0
        assert "……いいの？"
    testcase d_1164:
        description "chapters/2/script-ch2_7.rpy:252 いいって、それくらい。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "いいって、それくらい。" timeout 60.0
        assert "いいって、それくらい。"
    testcase d_1165:
        description "chapters/2/script-ch2_7.rpy:254 ……かなり重くなるけど。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "……かなり重くなるけど。" timeout 60.0
        assert "……かなり重くなるけど。"
    testcase d_1166:
        description "chapters/2/script-ch2_7.rpy:257 ええと……どれくらい？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "ええと……どれくらい？" timeout 60.0
        assert "ええと……どれくらい？"
    testcase d_1167:
        description "chapters/2/script-ch2_7.rpy:259 ……普段は、鞄に入るだけにしてる。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "……普段は、鞄に入るだけにしてる。" timeout 60.0
        assert "……普段は、鞄に入るだけにしてる。"
    testcase d_1168:
        description "chapters/2/script-ch2_7.rpy:262 ああ、それくらいなら俺でも持てるさ。大丈夫、まーかせて。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "ああ、それくらいなら俺でも持てるさ。大丈夫、まーかせて。" timeout 60.0
        assert "ああ、それくらいなら俺でも持てるさ。大丈夫、まーかせて。"
    testcase d_1169:
        description "chapters/2/script-ch2_7.rpy:264 ……分かった。お願い。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "……分かった。お願い。" timeout 60.0
        assert "……分かった。お願い。"
    testcase d_1170:
        description "chapters/2/script-ch2_7.rpy:266 了解、了解。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "了解、了解。" timeout 60.0
        assert "了解、了解。"
    testcase d_1171:
        description "chapters/2/script-ch2_7.rpy:269 ふうっ、相変わらず賑やかだなあ。で、本屋はどっちなんだ？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "ふうっ、相変わらず賑やかだなあ。で、本屋はどっちなんだ？" timeout 60.0
        assert "ふうっ、相変わらず賑やかだなあ。で、本屋はどっちなんだ？"
    testcase d_1172:
        description "chapters/2/script-ch2_7.rpy:271 ……こっち。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "……こっち。" timeout 60.0
        assert "……こっち。"
    testcase d_1173:
        description "chapters/2/script-ch2_7.rpy:273 オッケー。じゃ、行こうぜ。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "オッケー。じゃ、行こうぜ。" timeout 60.0
        assert "オッケー。じゃ、行こうぜ。"
    testcase d_1174:
        description "chapters/2/script-ch2_7.rpy:276 ……この角を曲がったところ。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "……この角を曲がったところ。" timeout 60.0
        assert "……この角を曲がったところ。"
    testcase d_1175:
        description "chapters/2/script-ch2_7.rpy:278 どれどれ。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "どれどれ。" timeout 60.0
        assert "どれどれ。"
    testcase d_1176:
        description "chapters/2/script-ch2_7.rpy:280 ここの、立て札が出てるこの店か？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "ここの、立て札が出てるこの店か？" timeout 60.0
        assert "ここの、立て札が出てるこの店か？"
    testcase d_1177:
        description "chapters/2/script-ch2_7.rpy:282 ……立て札？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "……立て札？" timeout 60.0
        assert "……立て札？"
    testcase d_1178:
        description "chapters/2/script-ch2_7.rpy:285 なんか書いてあるな。俺には読めないけど。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "なんか書いてあるな。俺には読めないけど。" timeout 60.0
        assert "なんか書いてあるな。俺には読めないけど。"
    testcase d_1179:
        description "chapters/2/script-ch2_7.rpy:286 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1180:
        description "chapters/2/script-ch2_7.rpy:289 何て書いてあるんだ？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "何て書いてあるんだ？" timeout 60.0
        assert "何て書いてあるんだ？"
    testcase d_1181:
        description "chapters/2/script-ch2_7.rpy:292 ……『本日休業』。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "……『本日休業』。" timeout 60.0
        assert "……『本日休業』。"
    testcase d_1182:
        description "chapters/2/script-ch2_7.rpy:297 ……お店が閉まってる。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "……お店が閉まってる。" timeout 60.0
        assert "……お店が閉まってる。"
    testcase d_1183:
        description "chapters/2/script-ch2_7.rpy:299 はあ。そりゃまた運が悪いな。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "はあ。そりゃまた運が悪いな。" timeout 60.0
        assert "はあ。そりゃまた運が悪いな。"
    testcase d_1184:
        description "chapters/2/script-ch2_7.rpy:300 ......。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1185:
        description "chapters/2/script-ch2_7.rpy:301 （うわー、タバサが見てて分かるくらい　ガッカリしてるよ。　よっぽど楽しみにしてたんだな）"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until "（うわー、タバサが見てて分かるくらい　ガッカリしてるよ。　よっぽど楽しみにしてたんだな）" timeout 60.0
        assert "（うわー、タバサが見てて分かるくらい　ガッカリしてるよ。　よっぽど楽しみにしてたんだな）"
    testcase d_1186:
        description "chapters/2/script-ch2_7.rpy:314 こんな日もあるって。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "こんな日もあるって。" timeout 60.0
        assert "こんな日もあるって。"
    testcase d_1187:
        description "chapters/2/script-ch2_7.rpy:315 ......。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1188:
        description "chapters/2/script-ch2_7.rpy:317 ほら、別に、本を買いに来るのは今日だけじゃないだろ？また今度にすればいいじゃないか。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "ほら、別に、本を買いに来るのは今日だけじゃないだろ？また今度にすればいいじゃないか。" timeout 60.0
        assert "ほら、別に、本を買いに来るのは今日だけじゃないだろ？また今度にすればいいじゃないか。"
    testcase d_1189:
        description "chapters/2/script-ch2_7.rpy:319 ……今度来るときまでに、目当ての本が売れ残ってる保証はない。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "……今度来るときまでに、目当ての本が売れ残ってる保証はない。" timeout 60.0
        assert "……今度来るときまでに、目当ての本が売れ残ってる保証はない。"
    testcase d_1190:
        description "chapters/2/script-ch2_7.rpy:322 う。確かにそうだけど……。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "う。確かにそうだけど……。" timeout 60.0
        assert "う。確かにそうだけど……。"
    testcase d_1191:
        description "chapters/2/script-ch2_7.rpy:324 ......。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1192:
        description "chapters/2/script-ch2_7.rpy:325 ......。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1193:
        description "chapters/2/script-ch2_7.rpy:328 あー、なんなら俺が今度こっそりお遣いに来るからさ。本の名前、教えてくれれば買って来るよ。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "あー、なんなら俺が今度こっそりお遣いに来るからさ。本の名前、教えてくれれば買って来るよ。" timeout 60.0
        assert "あー、なんなら俺が今度こっそりお遣いに来るからさ。本の名前、教えてくれれば買って来るよ。"
    testcase d_1194:
        description "chapters/2/script-ch2_7.rpy:331 ……本当に、いいの？"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "……本当に、いいの？" timeout 60.0
        assert "……本当に、いいの？"
    testcase d_1195:
        description "chapters/2/script-ch2_7.rpy:333 あー、うん。なんとかするさ。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "あー、うん。なんとかするさ。" timeout 60.0
        assert "あー、うん。なんとかするさ。"
    testcase d_1196:
        description "chapters/2/script-ch2_7.rpy:336 ……ありがとう。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1045")
        advance until "……ありがとう。" timeout 60.0
        assert "……ありがとう。"
    testcase d_1197:
        description "chapters/2/script-ch2_7.rpy:343 なんかおごってやるよ。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "なんかおごってやるよ。" timeout 60.0
        assert "なんかおごってやるよ。"
    testcase d_1198:
        description "chapters/2/script-ch2_7.rpy:348 ええと、まああれだ、こんだけの上天気だし喉も渇いたろ？"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "ええと、まああれだ、こんだけの上天気だし喉も渇いたろ？" timeout 60.0
        assert "ええと、まああれだ、こんだけの上天気だし喉も渇いたろ？"
    testcase d_1199:
        description "chapters/2/script-ch2_7.rpy:350 そこの露店でジュース売ってたから、買ってくるよ。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "そこの露店でジュース売ってたから、買ってくるよ。" timeout 60.0
        assert "そこの露店でジュース売ってたから、買ってくるよ。"
    testcase d_1200:
        description "chapters/2/script-ch2_7.rpy:353 あ......。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "あ......。" timeout 60.0
        assert "あ......。"
    testcase d_1201:
        description "chapters/2/script-ch2_7.rpy:356 はい、お待たせ。こっちがタバサの分な。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "はい、お待たせ。こっちがタバサの分な。" timeout 60.0
        assert "はい、お待たせ。こっちがタバサの分な。"
    testcase d_1202:
        description "chapters/2/script-ch2_7.rpy:357 ......。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1203:
        description "chapters/2/script-ch2_7.rpy:360 って、そういやこれ、なんのジュースだ？お品書きが読めないから適当に買って来ちゃったけど、"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "って、そういやこれ、なんのジュースだ？お品書きが読めないから適当に買って来ちゃったけど、大丈夫かな。" timeout 60.0
        assert "って、そういやこれ、なんのジュースだ？お品書きが読めないから適当に買って来ちゃったけど、大丈夫かな。"
    testcase d_1204:
        description "chapters/2/script-ch2_7.rpy:362 ……それは、山ブドウのジュース。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "……それは、山ブドウのジュース。" timeout 60.0
        assert "……それは、山ブドウのジュース。"
    testcase d_1205:
        description "chapters/2/script-ch2_7.rpy:365 山ブドウか。あ、そっちのはなに？"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "山ブドウか。あ、そっちのはなに？" timeout 60.0
        assert "山ブドウか。あ、そっちのはなに？"
    testcase d_1206:
        description "chapters/2/script-ch2_7.rpy:367 ……こっちは、コケモモのジュース。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "……こっちは、コケモモのジュース。" timeout 60.0
        assert "……こっちは、コケモモのジュース。"
    testcase d_1207:
        description "chapters/2/script-ch2_7.rpy:369 へえ……。コケモモってなんだか分からないけど……。まあ、いいや、いっただっきまーす。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "へえ……。コケモモってなんだか分からないけど……。まあ、いいや、いっただっきまーす。" timeout 60.0
        assert "へえ……。コケモモってなんだか分からないけど……。まあ、いいや、いっただっきまーす。"
    testcase d_1208:
        description "chapters/2/script-ch2_7.rpy:372 ぷはっ、酸っぱいけど美味いや。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "ぷはっ、酸っぱいけど美味いや。" timeout 60.0
        assert "ぷはっ、酸っぱいけど美味いや。"
    testcase d_1209:
        description "chapters/2/script-ch2_7.rpy:376 ......。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1210:
        description "chapters/2/script-ch2_7.rpy:380 んぁ、どうかした？"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "んぁ、どうかした？" timeout 60.0
        assert "んぁ、どうかした？"
    testcase d_1211:
        description "chapters/2/script-ch2_7.rpy:383 ……なんでもない。"
        $ qa_reset_state()
        run Jump("ch2_7_tabitha_1046")
        advance until "……なんでもない。" timeout 60.0
        assert "……なんでもない。"
    testcase d_1212:
        description "chapters/2/script-ch2_8.rpy:14 本屋以外も見て回ろう。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "本屋以外も見て回ろう。" timeout 60.0
        assert "本屋以外も見て回ろう。"
    testcase d_1213:
        description "chapters/2/script-ch2_8.rpy:16 ……本屋以外は、興味ない。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "……本屋以外は、興味ない。" timeout 60.0
        assert "……本屋以外は、興味ない。"
    testcase d_1214:
        description "chapters/2/script-ch2_8.rpy:19 そうだろうけどさ。こんなときは、ウィンドウショッピングでいいから見て回ろうじゃないか。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "そうだろうけどさ。こんなときは、ウィンドウショッピングでいいから見て回ろうじゃないか。" timeout 60.0
        assert "そうだろうけどさ。こんなときは、ウィンドウショッピングでいいから見て回ろうじゃないか。"
    testcase d_1215:
        description "chapters/2/script-ch2_8.rpy:22 うぃんどう……なに？"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "うぃんどう……なに？" timeout 60.0
        assert "うぃんどう……なに？"
    testcase d_1216:
        description "chapters/2/script-ch2_8.rpy:25 え？ええっと……。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "え？ええっと……。" timeout 60.0
        assert "え？ええっと……。"
    testcase d_1217:
        description "chapters/2/script-ch2_8.rpy:28 俺の国の言葉で、冷やかしでいいから、店を見て回ろうって意味。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "俺の国の言葉で、冷やかしでいいから、店を見て回ろうって意味。" timeout 60.0
        assert "俺の国の言葉で、冷やかしでいいから、店を見て回ろうって意味。"
    testcase d_1218:
        description "chapters/2/script-ch2_8.rpy:30 ……別に、かまわない。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "……別に、かまわない。" timeout 60.0
        assert "……別に、かまわない。"
    testcase d_1219:
        description "chapters/2/script-ch2_8.rpy:32 よし、じゃあ見て回ろう。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1047")
        advance until "よし、じゃあ見て回ろう。" timeout 60.0
        assert "よし、じゃあ見て回ろう。"
    testcase d_1220:
        description "chapters/2/script-ch2_8.rpy:39 どうだ？元気出たか？"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "どうだ？元気出たか？" timeout 60.0
        assert "どうだ？元気出たか？"
    testcase d_1221:
        description "chapters/2/script-ch2_8.rpy:41 ......。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_1222:
        description "chapters/2/script-ch2_8.rpy:43 そっか。そりゃ良かった。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "そっか。そりゃ良かった。" timeout 60.0
        assert "そっか。そりゃ良かった。"
    testcase d_1223:
        description "chapters/2/script-ch2_8.rpy:45 で、どうする？もう少し見て回るか？"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "で、どうする？もう少し見て回るか？" timeout 60.0
        assert "で、どうする？もう少し見て回るか？"
    testcase d_1224:
        description "chapters/2/script-ch2_8.rpy:48 ……今日は、もう帰る。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "……今日は、もう帰る。" timeout 60.0
        assert "……今日は、もう帰る。"
    testcase d_1225:
        description "chapters/2/script-ch2_8.rpy:50 そっか……。まああれだ。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "そっか……。まああれだ。" timeout 60.0
        assert "そっか……。まああれだ。"
    testcase d_1226:
        description "chapters/2/script-ch2_8.rpy:53 本は残念だったけど、あんまりクヨクヨしない方がいいぞ。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "本は残念だったけど、あんまりクヨクヨしない方がいいぞ。" timeout 60.0
        assert "本は残念だったけど、あんまりクヨクヨしない方がいいぞ。"
    testcase d_1227:
        description "chapters/2/script-ch2_8.rpy:56 ……分かってる。それに、今日は楽しかった。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "……分かってる。それに、今日は楽しかった。" timeout 60.0
        assert "……分かってる。それに、今日は楽しかった。"
    testcase d_1228:
        description "chapters/2/script-ch2_8.rpy:59 うん？そうか、それは良かった。んじゃ、学院に戻ろうぜ。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "うん？そうか、それは良かった。んじゃ、学院に戻ろうぜ。" timeout 60.0
        assert "うん？そうか、それは良かった。んじゃ、学院に戻ろうぜ。"
    testcase d_1229:
        description "chapters/2/script-ch2_8.rpy:62 ……うん。"
        $ qa_reset_state()
        run Jump("ch2_8_tabitha_1048")
        advance until "……うん。" timeout 60.0
        assert "……うん。"
    testcase d_1230:
        description "chapters/2/script-ch2_8.rpy:72 キュルケ、いるかー？"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "キュルケ、いるかー？" timeout 60.0
        assert "キュルケ、いるかー？"
    testcase d_1231:
        description "chapters/2/script-ch2_8.rpy:76 いるわよー。いったいなんの用ー？"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "いるわよー。いったいなんの用ー？" timeout 60.0
        assert "いるわよー。いったいなんの用ー？"
    testcase d_1232:
        description "chapters/2/script-ch2_8.rpy:79 ……なんか、微妙に機嫌が悪いように見えるんだけど、どうしたの？"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "……なんか、微妙に機嫌が悪いように見えるんだけど、どうしたの？" timeout 60.0
        assert "……なんか、微妙に機嫌が悪いように見えるんだけど、どうしたの？"
    testcase d_1233:
        description "chapters/2/script-ch2_8.rpy:81 暑いのよ！もう、なにこの暑さ。風もぜんぜん吹かないし……。"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "暑いのよ！もう、なにこの暑さ。風もぜんぜん吹かないし……。" timeout 60.0
        assert "暑いのよ！もう、なにこの暑さ。風もぜんぜん吹かないし……。"
    testcase d_1234:
        description "chapters/2/script-ch2_8.rpy:83 キュルケって暑いのが駄目なのか？微熱のキュルケ……なんだろ？"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "キュルケって暑いのが駄目なのか？微熱のキュルケ……なんだろ？" timeout 60.0
        assert "キュルケって暑いのが駄目なのか？微熱のキュルケ……なんだろ？"
    testcase d_1235:
        description "chapters/2/script-ch2_8.rpy:86 それがぜんぜん駄目なの。あー、どっか涼しいところないかしら？"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "それがぜんぜん駄目なの。あー、どっか涼しいところないかしら？" timeout 60.0
        assert "それがぜんぜん駄目なの。あー、どっか涼しいところないかしら？"
    testcase d_1236:
        description "chapters/2/script-ch2_8.rpy:89 うーん。どこかあったっけ……？"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "うーん。どこかあったっけ……？" timeout 60.0
        assert "うーん。どこかあったっけ……？"
    testcase d_1237:
        description "chapters/2/script-ch2_8.rpy:92 ……そうだ、決めたわ！！"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "……そうだ、決めたわ！！" timeout 60.0
        assert "……そうだ、決めたわ！！"
    testcase d_1238:
        description "chapters/2/script-ch2_8.rpy:94 え？どこかあったの？"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "え？どこかあったの？" timeout 60.0
        assert "え？どこかあったの？"
    testcase d_1239:
        description "chapters/2/script-ch2_8.rpy:96 涼しくなれる場所と言ったら湖ね。ダーリン、湖に行きましょう！"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "涼しくなれる場所と言ったら湖ね。ダーリン、湖に行きましょう！" timeout 60.0
        assert "涼しくなれる場所と言ったら湖ね。ダーリン、湖に行きましょう！"
    testcase d_1240:
        description "chapters/2/script-ch2_8.rpy:100 え、湖？そんな近くにあるの？"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "え、湖？そんな近くにあるの？" timeout 60.0
        assert "え、湖？そんな近くにあるの？"
    testcase d_1241:
        description "chapters/2/script-ch2_8.rpy:102 そうね、そうしましょう。そうと決まれば、急いで行きましょ。ほら、ほら、ほら。"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "そうね、そうしましょう。そうと決まれば、急いで行きましょ。ほら、ほら、ほら。" timeout 60.0
        assert "そうね、そうしましょう。そうと決まれば、急いで行きましょ。ほら、ほら、ほら。"
    testcase d_1242:
        description "chapters/2/script-ch2_8.rpy:105 いや、待てよ。湖に行って何をするんだ？"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "いや、待てよ。湖に行って何をするんだ？" timeout 60.0
        assert "いや、待てよ。湖に行って何をするんだ？"
    testcase d_1243:
        description "chapters/2/script-ch2_8.rpy:108 なにって、湖に行くならすることはひとつよ。"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "なにって、湖に行くならすることはひとつよ。" timeout 60.0
        assert "なにって、湖に行くならすることはひとつよ。"
    testcase d_1244:
        description "chapters/2/script-ch2_8.rpy:110 というと……。"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until "というと……。" timeout 60.0
        assert "というと……。"
    testcase d_1245:
        description "chapters/2/script-ch2_8.rpy:124 釣りか！"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "釣りか！" timeout 60.0
        assert "釣りか！"
    testcase d_1246:
        description "chapters/2/script-ch2_8.rpy:127 なんでそうなるのよ！"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "なんでそうなるのよ！" timeout 60.0
        assert "なんでそうなるのよ！"
    testcase d_1247:
        description "chapters/2/script-ch2_8.rpy:131 え、違うのか。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "え、違うのか。" timeout 60.0
        assert "え、違うのか。"
    testcase d_1248:
        description "chapters/2/script-ch2_8.rpy:133 こんな天気の良い日に、この日差しを浴びながらぼーっと座って魚がかかるのを待つっていうの？"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "こんな天気の良い日に、この日差しを浴びながらぼーっと座って魚がかかるのを待つっていうの？冗談じゃないわよ。" timeout 60.0
        assert "こんな天気の良い日に、この日差しを浴びながらぼーっと座って魚がかかるのを待つっていうの？冗談じゃないわよ。"
    testcase d_1249:
        description "chapters/2/script-ch2_8.rpy:136 あー、そっか。そりゃ暑そうだな。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "あー、そっか。そりゃ暑そうだな。" timeout 60.0
        assert "あー、そっか。そりゃ暑そうだな。"
    testcase d_1250:
        description "chapters/2/script-ch2_8.rpy:139 それに第一、ダーリンもあたしも釣りの道具なんて持ってないでしょ。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "それに第一、ダーリンもあたしも釣りの道具なんて持ってないでしょ。" timeout 60.0
        assert "それに第一、ダーリンもあたしも釣りの道具なんて持ってないでしょ。"
    testcase d_1251:
        description "chapters/2/script-ch2_8.rpy:142 はっ、言われてみればその通り！"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "はっ、言われてみればその通り！" timeout 60.0
        assert "はっ、言われてみればその通り！"
    testcase d_1252:
        description "chapters/2/script-ch2_8.rpy:145 湖に行くんだったら、することはひとつ。泳ぐに決まってるじゃない。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "湖に行くんだったら、することはひとつ。泳ぐに決まってるじゃない。" timeout 60.0
        assert "湖に行くんだったら、することはひとつ。泳ぐに決まってるじゃない。"
    testcase d_1253:
        description "chapters/2/script-ch2_8.rpy:147 おお、それは楽しそうだ。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "おお、それは楽しそうだ。" timeout 60.0
        assert "おお、それは楽しそうだ。"
    testcase d_1254:
        description "chapters/2/script-ch2_8.rpy:149 あ、一応聞くけど、泳げないってことはないわよね、ダーリン？"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "あ、一応聞くけど、泳げないってことはないわよね、ダーリン？" timeout 60.0
        assert "あ、一応聞くけど、泳げないってことはないわよね、ダーリン？"
    testcase d_1255:
        description "chapters/2/script-ch2_8.rpy:151 まあ人並みには泳げるつもりだよ。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "まあ人並みには泳げるつもりだよ。" timeout 60.0
        assert "まあ人並みには泳げるつもりだよ。"
    testcase d_1256:
        description "chapters/2/script-ch2_8.rpy:153 そう、良かった。ダーリンが岸で１人ぼっちだなんてことになったら、つまんないしね。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1050")
        advance until "そう、良かった。ダーリンが岸で１人ぼっちだなんてことになったら、つまんないしね。" timeout 60.0
        assert "そう、良かった。ダーリンが岸で１人ぼっちだなんてことになったら、つまんないしね。"
    testcase d_1257:
        description "chapters/2/script-ch2_8.rpy:161 泳ぐか！"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1051")
        advance until "泳ぐか！" timeout 60.0
        assert "泳ぐか！"
    testcase d_1258:
        description "chapters/2/script-ch2_8.rpy:164 さすが、話が早いじゃない。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1051")
        advance until "さすが、話が早いじゃない。" timeout 60.0
        assert "さすが、話が早いじゃない。"
    testcase d_1259:
        description "chapters/2/script-ch2_8.rpy:168 まあな。暑いときには、海やプールで泳ぐのが一番だな。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1051")
        advance until "まあな。暑いときには、海やプールで泳ぐのが一番だな。" timeout 60.0
        assert "まあな。暑いときには、海やプールで泳ぐのが一番だな。"
    testcase d_1260:
        description "chapters/2/script-ch2_8.rpy:176 木陰でアバンチュール！"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "木陰でアバンチュール！" timeout 60.0
        assert "木陰でアバンチュール！"
    testcase d_1261:
        description "chapters/2/script-ch2_8.rpy:178 あら、それはそれでいいかもね。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "あら、それはそれでいいかもね。" timeout 60.0
        assert "あら、それはそれでいいかもね。"
    testcase d_1262:
        description "chapters/2/script-ch2_8.rpy:181 え、マジで？"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "え、マジで？" timeout 60.0
        assert "え、マジで？"
    testcase d_1263:
        description "chapters/2/script-ch2_8.rpy:182 （どこまで本気の発言なんだろう……。　いや、単に俺、遊ばれてる？）"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "（どこまで本気の発言なんだろう……。　いや、単に俺、遊ばれてる？）" timeout 60.0
        assert "（どこまで本気の発言なんだろう……。　いや、単に俺、遊ばれてる？）"
    testcase d_1264:
        description "chapters/2/script-ch2_8.rpy:185 でも、せっかく湖に行くんだから、まずは泳がなくっちゃ！"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "でも、せっかく湖に行くんだから、まずは泳がなくっちゃ！" timeout 60.0
        assert "でも、せっかく湖に行くんだから、まずは泳がなくっちゃ！"
    testcase d_1265:
        description "chapters/2/script-ch2_8.rpy:187 （……まあ、そうだよな）"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1052")
        advance until "（……まあ、そうだよな）" timeout 60.0
        assert "（……まあ、そうだよな）"
    testcase d_1266:
        description "chapters/2/script-ch2_8.rpy:194 とりあえず湖に行って泳ぐことは分かったけど、準備とかは……。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "とりあえず湖に行って泳ぐことは分かったけど、準備とかは……。" timeout 60.0
        assert "とりあえず湖に行って泳ぐことは分かったけど、準備とかは……。"
    testcase d_1267:
        description "chapters/2/script-ch2_8.rpy:196 いらないわよ、そんなの。身ひとつで十分！さあ、行くわよ！"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "いらないわよ、そんなの。身ひとつで十分！さあ、行くわよ！" timeout 60.0
        assert "いらないわよ、そんなの。身ひとつで十分！さあ、行くわよ！"
    testcase d_1268:
        description "chapters/2/script-ch2_8.rpy:199 ええー！？"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "ええー！？" timeout 60.0
        assert "ええー！？"
    testcase d_1269:
        description "chapters/2/script-ch2_8.rpy:202 ほら、後もう少しよ。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "ほら、後もう少しよ。" timeout 60.0
        assert "ほら、後もう少しよ。"
    testcase d_1270:
        description "chapters/2/script-ch2_8.rpy:204 ごめん、ちょっと休憩。歩きつかれちまったよ。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "ごめん、ちょっと休憩。歩きつかれちまったよ。" timeout 60.0
        assert "ごめん、ちょっと休憩。歩きつかれちまったよ。"
    testcase d_1271:
        description "chapters/2/script-ch2_8.rpy:207 もう、ダーリンったらだらしがない。先に行ってるからね。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "もう、ダーリンったらだらしがない。先に行ってるからね。" timeout 60.0
        assert "もう、ダーリンったらだらしがない。先に行ってるからね。"
    testcase d_1272:
        description "chapters/2/script-ch2_8.rpy:210 あ、本当においてかれたよ。よっぽど泳ぎたかったんだな。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "あ、本当においてかれたよ。よっぽど泳ぎたかったんだな。" timeout 60.0
        assert "あ、本当においてかれたよ。よっぽど泳ぎたかったんだな。"
    testcase d_1273:
        description "chapters/2/script-ch2_8.rpy:213 そおーれっ！！"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "そおーれっ！！" timeout 60.0
        assert "そおーれっ！！"
    testcase d_1274:
        description "chapters/2/script-ch2_8.rpy:215 ほら、ダーリン！はやくいらっしゃいよ！"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "ほら、ダーリン！はやくいらっしゃいよ！" timeout 60.0
        assert "ほら、ダーリン！はやくいらっしゃいよ！"
    testcase d_1275:
        description "chapters/2/script-ch2_8.rpy:217 い、い、いらっしゃいって言われても！キュルケ、何もつけてないじゃないデスカ！？"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "い、い、いらっしゃいって言われても！キュルケ、何もつけてないじゃないデスカ！？" timeout 60.0
        assert "い、い、いらっしゃいって言われても！キュルケ、何もつけてないじゃないデスカ！？"
    testcase d_1276:
        description "chapters/2/script-ch2_8.rpy:219 そうよ。服を着たまま泳ぐわけにいかないじゃない。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "そうよ。服を着たまま泳ぐわけにいかないじゃない。" timeout 60.0
        assert "そうよ。服を着たまま泳ぐわけにいかないじゃない。"
    testcase d_1277:
        description "chapters/2/script-ch2_8.rpy:221 いや、それは仰るとおりですけれども。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "いや、それは仰るとおりですけれども。" timeout 60.0
        assert "いや、それは仰るとおりですけれども。"
    testcase d_1278:
        description "chapters/2/script-ch2_8.rpy:223 ねえ、ダーリンってば。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "ねえ、ダーリンってば。" timeout 60.0
        assert "ねえ、ダーリンってば。"
    testcase d_1279:
        description "chapters/2/script-ch2_8.rpy:225 うわあっ！待ってその格好で迫ってくるのはやめて！"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "うわあっ！待ってその格好で迫ってくるのはやめて！" timeout 60.0
        assert "うわあっ！待ってその格好で迫ってくるのはやめて！"
    testcase d_1280:
        description "chapters/2/script-ch2_8.rpy:227 え、どうしたの？急にしゃがみこんだりして。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "え、どうしたの？急にしゃがみこんだりして。" timeout 60.0
        assert "え、どうしたの？急にしゃがみこんだりして。"
    testcase d_1281:
        description "chapters/2/script-ch2_8.rpy:229 いやあの、男性特有の現象が起きまして。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "いやあの、男性特有の現象が起きまして。" timeout 60.0
        assert "いやあの、男性特有の現象が起きまして。"
    testcase d_1282:
        description "chapters/2/script-ch2_8.rpy:231 ああ、そういうこと？うふふ、ダーリンってば、ウブなんだから。かわいい！"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "ああ、そういうこと？うふふ、ダーリンってば、ウブなんだから。かわいい！" timeout 60.0
        assert "ああ、そういうこと？うふふ、ダーリンってば、ウブなんだから。かわいい！"
    testcase d_1283:
        description "chapters/2/script-ch2_8.rpy:233 か、かわいい……ですか。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "か、かわいい……ですか。" timeout 60.0
        assert "か、かわいい……ですか。"
    testcase d_1284:
        description "chapters/2/script-ch2_8.rpy:235 真っ赤になっちゃって。もう食べちゃいたい！"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "真っ赤になっちゃって。もう食べちゃいたい！" timeout 60.0
        assert "真っ赤になっちゃって。もう食べちゃいたい！"
    testcase d_1285:
        description "chapters/2/script-ch2_8.rpy:237 食べないでください……。"
        $ qa_reset_state()
        run Jump("ch2_8_kirche_1053")
        advance until "食べないでください……。" timeout 60.0
        assert "食べないでください……。"
    testcase d_1286:
        description "chapters/2/script-ch2_8.rpy:246 あ……平賀くん。"
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until "あ……平賀くん。" timeout 60.0
        assert "あ……平賀くん。"
    testcase d_1287:
        description "chapters/2/script-ch2_8.rpy:250 やぁ、春奈……。何か読んでたみたいだけど、何を読んでたの？"
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until "やぁ、春奈……。何か読んでたみたいだけど、何を読んでたの？" timeout 60.0
        assert "やぁ、春奈……。何か読んでたみたいだけど、何を読んでたの？"
    testcase d_1288:
        description "chapters/2/script-ch2_8.rpy:253 えっと……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until "えっと……。" timeout 60.0
        assert "えっと……。"
    testcase d_1289:
        description "chapters/2/script-ch2_8.rpy:256 あ、待って、俺が当ててみようか？"
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until "あ、待って、俺が当ててみようか？" timeout 60.0
        assert "あ、待って、俺が当ててみようか？"
    testcase d_1290:
        description "chapters/2/script-ch2_8.rpy:258 え、え……？"
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until "え、え……？" timeout 60.0
        assert "え、え……？"
    testcase d_1291:
        description "chapters/2/script-ch2_8.rpy:260 えーと、俺の予想だと……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until "えーと、俺の予想だと……。" timeout 60.0
        assert "えーと、俺の予想だと……。"
    testcase d_1292:
        description "chapters/2/script-ch2_8.rpy:273 ずばり、日記とか。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "ずばり、日記とか。" timeout 60.0
        assert "ずばり、日記とか。"
    testcase d_1293:
        description "chapters/2/script-ch2_8.rpy:276 やだ、そんなんじゃないよ。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "やだ、そんなんじゃないよ。" timeout 60.0
        assert "やだ、そんなんじゃないよ。"
    testcase d_1294:
        description "chapters/2/script-ch2_8.rpy:279 本当はバッグも持ってたんだけど、逃げ出すときに、なくしちゃったの。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "本当はバッグも持ってたんだけど、逃げ出すときに、なくしちゃったの。" timeout 60.0
        assert "本当はバッグも持ってたんだけど、逃げ出すときに、なくしちゃったの。"
    testcase d_1295:
        description "chapters/2/script-ch2_8.rpy:282 そ、そうなんだ……。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "そ、そうなんだ……。" timeout 60.0
        assert "そ、そうなんだ……。"
    testcase d_1296:
        description "chapters/2/script-ch2_8.rpy:284 身の回りのものはいくつか手元に残ってるけど、今の私にとっての宝物はこれなの。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "身の回りのものはいくつか手元に残ってるけど、今の私にとっての宝物はこれなの。" timeout 60.0
        assert "身の回りのものはいくつか手元に残ってるけど、今の私にとっての宝物はこれなの。"
    testcase d_1297:
        description "chapters/2/script-ch2_8.rpy:286 これって、生徒手帳？"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "これって、生徒手帳？" timeout 60.0
        assert "これって、生徒手帳？"
    testcase d_1298:
        description "chapters/2/script-ch2_8.rpy:288 うん……。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1055")
        advance until "うん……。" timeout 60.0
        assert "うん……。"
    testcase d_1299:
        description "chapters/2/script-ch2_8.rpy:295 ずばり、生徒手帳とか。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1056")
        advance until "ずばり、生徒手帳とか。" timeout 60.0
        assert "ずばり、生徒手帳とか。"
    testcase d_1300:
        description "chapters/2/script-ch2_8.rpy:298 うん、当たり。制服のポケットに入れてたから。かろうじて残ってるの。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1056")
        advance until "うん、当たり。制服のポケットに入れてたから。かろうじて残ってるの。" timeout 60.0
        assert "うん、当たり。制服のポケットに入れてたから。かろうじて残ってるの。"
    testcase d_1301:
        description "chapters/2/script-ch2_8.rpy:302 本当はバッグも持ってたんだけど、逃げ出すときに、なくしちゃったの。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1056")
        advance until "本当はバッグも持ってたんだけど、逃げ出すときに、なくしちゃったの。" timeout 60.0
        assert "本当はバッグも持ってたんだけど、逃げ出すときに、なくしちゃったの。"
    testcase d_1302:
        description "chapters/2/script-ch2_8.rpy:305 そ、そうなんだ……。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1056")
        advance until "そ、そうなんだ……。" timeout 60.0
        assert "そ、そうなんだ……。"
    testcase d_1303:
        description "chapters/2/script-ch2_8.rpy:312 ずばり、誰かからの手紙とか？"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "ずばり、誰かからの手紙とか？" timeout 60.0
        assert "ずばり、誰かからの手紙とか？"
    testcase d_1304:
        description "chapters/2/script-ch2_8.rpy:315 え、ええっ！？ち、違うよっ、そんなんじゃなくって！"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "え、ええっ！？ち、違うよっ、そんなんじゃなくって！" timeout 60.0
        assert "え、ええっ！？ち、違うよっ、そんなんじゃなくって！"
    testcase d_1305:
        description "chapters/2/script-ch2_8.rpy:317 え、違うの？てっきり誰かからもらったラブレターとか？"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "え、違うの？てっきり誰かからもらったラブレターとか？" timeout 60.0
        assert "え、違うの？てっきり誰かからもらったラブレターとか？"
    testcase d_1306:
        description "chapters/2/script-ch2_8.rpy:320 違うってば！これ、これよ。ほら、見覚えあるでしょ。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "違うってば！これ、これよ。ほら、見覚えあるでしょ。" timeout 60.0
        assert "違うってば！これ、これよ。ほら、見覚えあるでしょ。"
    testcase d_1307:
        description "chapters/2/script-ch2_8.rpy:324 生徒手帳？そんなの読んでたのか。こっちに来ても真面目だなあ。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "生徒手帳？そんなの読んでたのか。こっちに来ても真面目だなあ。" timeout 60.0
        assert "生徒手帳？そんなの読んでたのか。こっちに来ても真面目だなあ。"
    testcase d_1308:
        description "chapters/2/script-ch2_8.rpy:327 そういうのじゃ、ないんだけどね。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "そういうのじゃ、ないんだけどね。" timeout 60.0
        assert "そういうのじゃ、ないんだけどね。"
    testcase d_1309:
        description "chapters/2/script-ch2_8.rpy:329 本当はバッグも持ってたんだけど、逃げ出すときに、なくしちゃったの。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "本当はバッグも持ってたんだけど、逃げ出すときに、なくしちゃったの。" timeout 60.0
        assert "本当はバッグも持ってたんだけど、逃げ出すときに、なくしちゃったの。"
    testcase d_1310:
        description "chapters/2/script-ch2_8.rpy:332 これが唯一の私の持ち物…かな？"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "これが唯一の私の持ち物…かな？" timeout 60.0
        assert "これが唯一の私の持ち物…かな？"
    testcase d_1311:
        description "chapters/2/script-ch2_8.rpy:334 春奈……。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1057")
        advance until "春奈……。" timeout 60.0
        assert "春奈……。"
    testcase d_1312:
        description "chapters/2/script-ch2_8.rpy:341 こっちの世界に来て、言葉は普通に通じるけど、文字は一切読めないの。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "こっちの世界に来て、言葉は普通に通じるけど、文字は一切読めないの。" timeout 60.0
        assert "こっちの世界に来て、言葉は普通に通じるけど、文字は一切読めないの。"
    testcase d_1313:
        description "chapters/2/script-ch2_8.rpy:343 俺と同じか……。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "俺と同じか……。" timeout 60.0
        assert "俺と同じか……。"
    testcase d_1314:
        description "chapters/2/script-ch2_8.rpy:345 生徒手帳なんて、普段読んでいなかったのに。今読んでいないと、そのうち日本語を忘れそうで…"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "生徒手帳なんて、普段読んでいなかったのに。今読んでいないと、そのうち日本語を忘れそうで……不安になるの。" timeout 60.0
        assert "生徒手帳なんて、普段読んでいなかったのに。今読んでいないと、そのうち日本語を忘れそうで……不安になるの。"
    testcase d_1315:
        description "chapters/2/script-ch2_8.rpy:347 そっか……。そういや、俺あんまり生徒手帳って真面目に読んでなかったなあ。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "そっか……。そういや、俺あんまり生徒手帳って真面目に読んでなかったなあ。" timeout 60.0
        assert "そっか……。そういや、俺あんまり生徒手帳って真面目に読んでなかったなあ。"
    testcase d_1316:
        description "chapters/2/script-ch2_8.rpy:350 どれどれ、なんか面白いこと書いてあったっけ。うーんと……、『過度に派手な格好をしないこと"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "どれどれ、なんか面白いこと書いてあったっけ。うーんと……、『過度に派手な格好をしないこと』？" timeout 60.0
        assert "どれどれ、なんか面白いこと書いてあったっけ。うーんと……、『過度に派手な格好をしないこと』？"
    testcase d_1317:
        description "chapters/2/script-ch2_8.rpy:352 ふふっ。『登下校時は、寄り道をしないように』！"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "ふふっ。『登下校時は、寄り道をしないように』！" timeout 60.0
        assert "ふふっ。『登下校時は、寄り道をしないように』！"
    testcase d_1318:
        description "chapters/2/script-ch2_8.rpy:354 『勉学に励み、規則正しい生活を心がけよう』って、こんなの書いてあったんだ。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "『勉学に励み、規則正しい生活を心がけよう』って、こんなの書いてあったんだ。" timeout 60.0
        assert "『勉学に励み、規則正しい生活を心がけよう』って、こんなの書いてあったんだ。"
    testcase d_1319:
        description "chapters/2/script-ch2_8.rpy:356 校歌とか、応援歌も載ってるね。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "校歌とか、応援歌も載ってるね。" timeout 60.0
        assert "校歌とか、応援歌も載ってるね。"
    testcase d_1320:
        description "chapters/2/script-ch2_8.rpy:358 うわ、俺全然歌えねえ。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "うわ、俺全然歌えねえ。" timeout 60.0
        assert "うわ、俺全然歌えねえ。"
    testcase d_1321:
        description "chapters/2/script-ch2_8.rpy:360 うふふっ。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "うふふっ。" timeout 60.0
        assert "うふふっ。"
    testcase d_1322:
        description "chapters/2/script-ch2_8.rpy:362 そういえば、学校にあった自販機っていつも右端が売り切れになってなかった？"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "そういえば、学校にあった自販機っていつも右端が売り切れになってなかった？" timeout 60.0
        assert "そういえば、学校にあった自販機っていつも右端が売り切れになってなかった？"
    testcase d_1323:
        description "chapters/2/script-ch2_8.rpy:364 なってた、なってた！"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "なってた、なってた！" timeout 60.0
        assert "なってた、なってた！"
    testcase d_1324:
        description "chapters/2/script-ch2_8.rpy:366 あれ、業者の人、修理しないのかな。"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "あれ、業者の人、修理しないのかな。" timeout 60.0
        assert "あれ、業者の人、修理しないのかな。"
    testcase d_1325:
        description "chapters/2/script-ch2_8.rpy:368 実は、あのボタン。押すとちゃんとジュースを買えるんだよ。知ってた？"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "実は、あのボタン。押すとちゃんとジュースを買えるんだよ。知ってた？" timeout 60.0
        assert "実は、あのボタン。押すとちゃんとジュースを買えるんだよ。知ってた？"
    testcase d_1326:
        description "chapters/2/script-ch2_8.rpy:370 げっ。そんな裏技があったとは！"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "げっ。そんな裏技があったとは！" timeout 60.0
        assert "げっ。そんな裏技があったとは！"
    testcase d_1327:
        description "chapters/2/script-ch2_8.rpy:372 本当ね！ふふっ、あははっ！"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "本当ね！ふふっ、あははっ！" timeout 60.0
        assert "本当ね！ふふっ、あははっ！"
    testcase d_1328:
        description "chapters/2/script-ch2_8.rpy:374 ははっ、あははっ！"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "ははっ、あははっ！" timeout 60.0
        assert "ははっ、あははっ！"
    testcase d_1329:
        description "chapters/2/script-ch2_8.rpy:375 （あ、笑った。　やっぱり、日本の思い出を話してる時が、　春奈には一番楽しいのかな）"
        $ qa_reset_state()
        run Jump("ch2_8_haruna_1058")
        advance until "（あ、笑った。　やっぱり、日本の思い出を話してる時が、　春奈には一番楽しいのかな）" timeout 60.0
        assert "（あ、笑った。　やっぱり、日本の思い出を話してる時が、　春奈には一番楽しいのかな）"
