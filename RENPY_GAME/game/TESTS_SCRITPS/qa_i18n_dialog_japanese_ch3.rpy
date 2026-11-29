# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 3.
testsuite qa_i18n_dialog_japanese_ch3:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/3/script-ch3_1.rpy:16 んっ、んん～。……んぁ、眩しい。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "んっ、んん～。……んぁ、眩しい。" timeout 60.0
        assert "んっ、んん～。……んぁ、眩しい。"
    testcase d_0001:
        description "chapters/3/script-ch3_1.rpy:22 はぁ……。また朝が来たのね……。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "はぁ……。また朝が来たのね……。" timeout 60.0
        assert "はぁ……。また朝が来たのね……。"
    testcase d_0002:
        description "chapters/3/script-ch3_1.rpy:26 朝の光は、日本となんにも変わらないのになぁ……。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "朝の光は、日本となんにも変わらないのになぁ……。" timeout 60.0
        assert "朝の光は、日本となんにも変わらないのになぁ……。"
    testcase d_0003:
        description "chapters/3/script-ch3_1.rpy:29 私、いつになったら、この世界での生活に馴染めるんだろう……。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "私、いつになったら、この世界での生活に馴染めるんだろう……。" timeout 60.0
        assert "私、いつになったら、この世界での生活に馴染めるんだろう……。"
    testcase d_0004:
        description "chapters/3/script-ch3_1.rpy:33 でも、いいの。今、私のそばには、平賀くんが……！？"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "でも、いいの。今、私のそばには、平賀くんが……！？" timeout 60.0
        assert "でも、いいの。今、私のそばには、平賀くんが……！？"
    testcase d_0005:
        description "chapters/3/script-ch3_1.rpy:37 え……？"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "え……？" timeout 60.0
        assert "え……？"
    testcase d_0006:
        description "chapters/3/script-ch3_1.rpy:44 なんで、ルイズさんと、シエスタさんの間に平賀くんが寝てるの！？平賀くんって、確か床で寝て"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "なんで、ルイズさんと、シエスタさんの間に平賀くんが寝てるの！？平賀くんって、確か床で寝ていたはずでしょ？" timeout 60.0
        assert "なんで、ルイズさんと、シエスタさんの間に平賀くんが寝てるの！？平賀くんって、確か床で寝ていたはずでしょ？"
    testcase d_0007:
        description "chapters/3/script-ch3_1.rpy:47 起きて起きてっ！平賀くん、起きてっ！"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "起きて起きてっ！平賀くん、起きてっ！" timeout 60.0
        assert "起きて起きてっ！平賀くん、起きてっ！"
    testcase d_0008:
        description "chapters/3/script-ch3_1.rpy:56 わっ、わわっ！？なんだなんだっ！？"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "わっ、わわっ！？なんだなんだっ！？" timeout 60.0
        assert "わっ、わわっ！？なんだなんだっ！？"
    testcase d_0009:
        description "chapters/3/script-ch3_1.rpy:60 んもぅ、なによぉ。うるさいわねぇ……。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "んもぅ、なによぉ。うるさいわねぇ……。" timeout 60.0
        assert "んもぅ、なによぉ。うるさいわねぇ……。"
    testcase d_0010:
        description "chapters/3/script-ch3_1.rpy:64 ……あ、おはようございます。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "……あ、おはようございます。" timeout 60.0
        assert "……あ、おはようございます。"
    testcase d_0011:
        description "chapters/3/script-ch3_1.rpy:69 あっ、あなた達っ！どうして平賀くんの隣で寝てるんですか！？"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "あっ、あなた達っ！どうして平賀くんの隣で寝てるんですか！？" timeout 60.0
        assert "あっ、あなた達っ！どうして平賀くんの隣で寝てるんですか！？"
    testcase d_0012:
        description "chapters/3/script-ch3_1.rpy:73 どうしてって……決まってるじゃない。サイトはわたしの使い魔なんだから、一緒に寝るのは当た"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "どうしてって……決まってるじゃない。サイトはわたしの使い魔なんだから、一緒に寝るのは当たり前でしょ。" timeout 60.0
        assert "どうしてって……決まってるじゃない。サイトはわたしの使い魔なんだから、一緒に寝るのは当たり前でしょ。"
    testcase d_0013:
        description "chapters/3/script-ch3_1.rpy:75 （ルイズのやつ、なに言ってんだよ。　昨日、無理やり俺のことベッドに　引きずりこんだくせに"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "（ルイズのやつ、なに言ってんだよ。　昨日、無理やり俺のことベッドに　引きずりこんだくせに……）" timeout 60.0
        assert "（ルイズのやつ、なに言ってんだよ。　昨日、無理やり俺のことベッドに　引きずりこんだくせに……）"
    testcase d_0014:
        description "chapters/3/script-ch3_1.rpy:77 （しかも、ルイズも、シエスタも、　腕枕を要求してくるし……）"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "（しかも、ルイズも、シエスタも、　腕枕を要求してくるし……）" timeout 60.0
        assert "（しかも、ルイズも、シエスタも、　腕枕を要求してくるし……）"
    testcase d_0015:
        description "chapters/3/script-ch3_1.rpy:79 （おかげで腕が痛くてしょうが　ないんだけど……）"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "（おかげで腕が痛くてしょうが　ないんだけど……）" timeout 60.0
        assert "（おかげで腕が痛くてしょうが　ないんだけど……）"
    testcase d_0016:
        description "chapters/3/script-ch3_1.rpy:82 じゃ、じゃあ、シエスタさんはどうして！？"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "じゃ、じゃあ、シエスタさんはどうして！？" timeout 60.0
        assert "じゃ、じゃあ、シエスタさんはどうして！？"
    testcase d_0017:
        description "chapters/3/script-ch3_1.rpy:86 わたしは元々ミス・ヴァリエールと一緒のベッドと決めていましたので、別に問題はないと思いま"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "わたしは元々ミス・ヴァリエールと一緒のベッドと決めていましたので、別に問題はないと思います。" timeout 60.0
        assert "わたしは元々ミス・ヴァリエールと一緒のベッドと決めていましたので、別に問題はないと思います。"
    testcase d_0018:
        description "chapters/3/script-ch3_1.rpy:90 いくら広いベッドだからって、３人で一緒に寝ていたら、平賀くんだって、邪魔だよね？"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "いくら広いベッドだからって、３人で一緒に寝ていたら、平賀くんだって、邪魔だよね？" timeout 60.0
        assert "いくら広いベッドだからって、３人で一緒に寝ていたら、平賀くんだって、邪魔だよね？"
    testcase d_0019:
        description "chapters/3/script-ch3_1.rpy:94 えっ、俺は……。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "えっ、俺は……。" timeout 60.0
        assert "えっ、俺は……。"
    testcase d_0020:
        description "chapters/3/script-ch3_1.rpy:101 迷惑だなんて思わなかったよ。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "迷惑だなんて思わなかったよ。" timeout 60.0
        assert "迷惑だなんて思わなかったよ。"
    testcase d_0021:
        description "chapters/3/script-ch3_1.rpy:105 ３人で寝てると言っても、ベッドの上で寝れるだけで、俺、幸せだし。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "３人で寝てると言っても、ベッドの上で寝れるだけで、俺、幸せだし。" timeout 60.0
        assert "３人で寝てると言っても、ベッドの上で寝れるだけで、俺、幸せだし。"
    testcase d_0022:
        description "chapters/3/script-ch3_1.rpy:110 サイトさん……。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "サイトさん……。" timeout 60.0
        assert "サイトさん……。"
    testcase d_0023:
        description "chapters/3/script-ch3_1.rpy:114 サイト......。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "サイト......。" timeout 60.0
        assert "サイト......。"
    testcase d_0024:
        description "chapters/3/script-ch3_1.rpy:119 平賀くん......。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "平賀くん......。" timeout 60.0
        assert "平賀くん......。"
    testcase d_0025:
        description "chapters/3/script-ch3_1.rpy:121 （あれ？　みんな哀れみの目で俺を見てるんだけど……）"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "（あれ？　みんな哀れみの目で俺を見てるんだけど……）" timeout 60.0
        assert "（あれ？　みんな哀れみの目で俺を見てるんだけど……）"
    testcase d_0026:
        description "chapters/3/script-ch3_1.rpy:129 言われてみれば狭かったかもなぁ。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "言われてみれば狭かったかもなぁ。" timeout 60.0
        assert "言われてみれば狭かったかもなぁ。"
    testcase d_0027:
        description "chapters/3/script-ch3_1.rpy:132 やっぱり、迷惑だよね！"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "やっぱり、迷惑だよね！" timeout 60.0
        assert "やっぱり、迷惑だよね！"
    testcase d_0028:
        description "chapters/3/script-ch3_1.rpy:136 でも、俺のベッドじゃないから、狭い広いは、俺が意見するところじゃないし。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "でも、俺のベッドじゃないから、狭い広いは、俺が意見するところじゃないし。" timeout 60.0
        assert "でも、俺のベッドじゃないから、狭い広いは、俺が意見するところじゃないし。"
    testcase d_0029:
        description "chapters/3/script-ch3_1.rpy:140 まぁ、ワラで寝ていたから、どこでも寝れるようになったかなぁ。あはははは……。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "まぁ、ワラで寝ていたから、どこでも寝れるようになったかなぁ。あはははは……。" timeout 60.0
        assert "まぁ、ワラで寝ていたから、どこでも寝れるようになったかなぁ。あはははは……。"
    testcase d_0030:
        description "chapters/3/script-ch3_1.rpy:144 そ、そうなんだ……。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "そ、そうなんだ……。" timeout 60.0
        assert "そ、そうなんだ……。"
    testcase d_0031:
        description "chapters/3/script-ch3_1.rpy:153 ４人で寝てみるっていうのはどうだろう？"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "４人で寝てみるっていうのはどうだろう？" timeout 60.0
        assert "４人で寝てみるっていうのはどうだろう？"
    testcase d_0032:
        description "chapters/3/script-ch3_1.rpy:157 な……！"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0033:
        description "chapters/3/script-ch3_1.rpy:163 ミス・ヴァリエール。サイトさんが、サイトさんが！！"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "ミス・ヴァリエール。サイトさんが、サイトさんが！！" timeout 60.0
        assert "ミス・ヴァリエール。サイトさんが、サイトさんが！！"
    testcase d_0034:
        description "chapters/3/script-ch3_1.rpy:169 いや、ちょっと待ってくれよ。３人で寝てもベッドに余裕があっただろ？"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "いや、ちょっと待ってくれよ。３人で寝てもベッドに余裕があっただろ？" timeout 60.0
        assert "いや、ちょっと待ってくれよ。３人で寝てもベッドに余裕があっただろ？"
    testcase d_0035:
        description "chapters/3/script-ch3_1.rpy:173 もしかしたら４人にチャレンジできるかもしれないなぁって思ったんだけど……。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "もしかしたら４人にチャレンジできるかもしれないなぁって思ったんだけど……。" timeout 60.0
        assert "もしかしたら４人にチャレンジできるかもしれないなぁって思ったんだけど……。"
    testcase d_0036:
        description "chapters/3/script-ch3_1.rpy:177 平賀くん、最低！"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "平賀くん、最低！" timeout 60.0
        assert "平賀くん、最低！"
    testcase d_0037:
        description "chapters/3/script-ch3_1.rpy:182 えっ！えっ？"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "えっ！えっ？" timeout 60.0
        assert "えっ！えっ？"
    testcase d_0038:
        description "chapters/3/script-ch3_1.rpy:193 ね？だから言ったでしょ？わたしがいいと言ったら、いいのよ。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "ね？だから言ったでしょ？わたしがいいと言ったら、いいのよ。" timeout 60.0
        assert "ね？だから言ったでしょ？わたしがいいと言ったら、いいのよ。"
    testcase d_0039:
        description "chapters/3/script-ch3_1.rpy:197 そうです、ハルナさん。わたし達はミス・ヴァリエールの部屋に居候している身。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "そうです、ハルナさん。わたし達はミス・ヴァリエールの部屋に居候している身。" timeout 60.0
        assert "そうです、ハルナさん。わたし達はミス・ヴァリエールの部屋に居候している身。"
    testcase d_0040:
        description "chapters/3/script-ch3_1.rpy:200 あまり贅沢を言ってはいけませんよ？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "あまり贅沢を言ってはいけませんよ？" timeout 60.0
        assert "あまり贅沢を言ってはいけませんよ？"
    testcase d_0041:
        description "chapters/3/script-ch3_1.rpy:205 それって贅沢なのか？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "それって贅沢なのか？" timeout 60.0
        assert "それって贅沢なのか？"
    testcase d_0042:
        description "chapters/3/script-ch3_1.rpy:209 立派な贅沢です！"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "立派な贅沢です！" timeout 60.0
        assert "立派な贅沢です！"
    testcase d_0043:
        description "chapters/3/script-ch3_1.rpy:214 そんなことより、ハルナ！"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "そんなことより、ハルナ！" timeout 60.0
        assert "そんなことより、ハルナ！"
    testcase d_0044:
        description "chapters/3/script-ch3_1.rpy:218 は、はい。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "は、はい。" timeout 60.0
        assert "は、はい。"
    testcase d_0045:
        description "chapters/3/script-ch3_1.rpy:221 あなた、病気なんでしょ？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "あなた、病気なんでしょ？" timeout 60.0
        assert "あなた、病気なんでしょ？"
    testcase d_0046:
        description "chapters/3/script-ch3_1.rpy:224 ええ、そうですけど……。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "ええ、そうですけど……。" timeout 60.0
        assert "ええ、そうですけど……。"
    testcase d_0047:
        description "chapters/3/script-ch3_1.rpy:227 だったら、ちゃんと寝てなきゃダメじゃない。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "だったら、ちゃんと寝てなきゃダメじゃない。" timeout 60.0
        assert "だったら、ちゃんと寝てなきゃダメじゃない。"
    testcase d_0048:
        description "chapters/3/script-ch3_1.rpy:231 そうですよ、ハルナさん。ちゃんと寝ていないと、治る病気もよくはなりませんよ。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "そうですよ、ハルナさん。ちゃんと寝ていないと、治る病気もよくはなりませんよ。" timeout 60.0
        assert "そうですよ、ハルナさん。ちゃんと寝ていないと、治る病気もよくはなりませんよ。"
    testcase d_0049:
        description "chapters/3/script-ch3_1.rpy:235 うっ。そ、そうですね……。おとなしくしています。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "うっ。そ、そうですね……。おとなしくしています。" timeout 60.0
        assert "うっ。そ、そうですね……。おとなしくしています。"
    testcase d_0050:
        description "chapters/3/script-ch3_1.rpy:240 さぁ、遠慮しないで寝て寝てー。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "さぁ、遠慮しないで寝て寝てー。" timeout 60.0
        assert "さぁ、遠慮しないで寝て寝てー。"
    testcase d_0051:
        description "chapters/3/script-ch3_1.rpy:244 そうですよ。横になってないと、お体にさわりますよー。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "そうですよ。横になってないと、お体にさわりますよー。" timeout 60.0
        assert "そうですよ。横になってないと、お体にさわりますよー。"
    testcase d_0052:
        description "chapters/3/script-ch3_1.rpy:246 （……なんでだろ？　２人とも笑顔なのに、　怖いものを感じるんだけど）"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "（……なんでだろ？　２人とも笑顔なのに、　怖いものを感じるんだけど）" timeout 60.0
        assert "（……なんでだろ？　２人とも笑顔なのに、　怖いものを感じるんだけど）"
    testcase d_0053:
        description "chapters/3/script-ch3_1.rpy:250 まったく、女ってヤツは怖いねぇ……。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "まったく、女ってヤツは怖いねぇ……。" timeout 60.0
        assert "まったく、女ってヤツは怖いねぇ……。"
    testcase d_0054:
        description "chapters/3/script-ch3_1.rpy:254 何か言った？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "何か言った？" timeout 60.0
        assert "何か言った？"
    testcase d_0055:
        description "chapters/3/script-ch3_1.rpy:257 いえいえ……。なんでもねぇっすよ……。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "いえいえ……。なんでもねぇっすよ……。" timeout 60.0
        assert "いえいえ……。なんでもねぇっすよ……。"
    testcase d_0056:
        description "chapters/3/script-ch3_1.rpy:266 （シエスタと春奈がルイズの部屋に来る　ようになってから、着替えの時間は　俺が外で待つこと"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "（シエスタと春奈がルイズの部屋に来る　ようになってから、着替えの時間は　俺が外で待つことが日課になってしまった）" timeout 60.0
        assert "（シエスタと春奈がルイズの部屋に来る　ようになってから、着替えの時間は　俺が外で待つことが日課になってしまった）"
    testcase d_0057:
        description "chapters/3/script-ch3_1.rpy:269 （今までルイズの着替えを手伝っていた　俺の立場は一体なんだったんだろう……）"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "（今までルイズの着替えを手伝っていた　俺の立場は一体なんだったんだろう……）" timeout 60.0
        assert "（今までルイズの着替えを手伝っていた　俺の立場は一体なんだったんだろう……）"
    testcase d_0058:
        description "chapters/3/script-ch3_1.rpy:272 やぁ、そんなところでどうしたのかな？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "やぁ、そんなところでどうしたのかな？" timeout 60.0
        assert "やぁ、そんなところでどうしたのかな？"
    testcase d_0059:
        description "chapters/3/script-ch3_1.rpy:276 ん？……なんだ、ギーシュか。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "ん？……なんだ、ギーシュか。" timeout 60.0
        assert "ん？……なんだ、ギーシュか。"
    testcase d_0060:
        description "chapters/3/script-ch3_1.rpy:280 なんだとはいきなり失礼だな、きみは。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "なんだとはいきなり失礼だな、きみは。" timeout 60.0
        assert "なんだとはいきなり失礼だな、きみは。"
    testcase d_0061:
        description "chapters/3/script-ch3_1.rpy:284 ……まあいい。貴族たる者、簡単に腹を立てないものだ。ぼくの寛大さに感謝するといい。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "……まあいい。貴族たる者、簡単に腹を立てないものだ。ぼくの寛大さに感謝するといい。" timeout 60.0
        assert "……まあいい。貴族たる者、簡単に腹を立てないものだ。ぼくの寛大さに感謝するといい。"
    testcase d_0062:
        description "chapters/3/script-ch3_1.rpy:288 はいはい、感謝感謝……。それより、なんでギーシュがここにいるんだよ。ここは女子寮だろ？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "はいはい、感謝感謝……。それより、なんでギーシュがここにいるんだよ。ここは女子寮だろ？" timeout 60.0
        assert "はいはい、感謝感謝……。それより、なんでギーシュがここにいるんだよ。ここは女子寮だろ？"
    testcase d_0063:
        description "chapters/3/script-ch3_1.rpy:292 モンモランシーに呼ばれてね。いやー、モテる男は困るよ。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "モンモランシーに呼ばれてね。いやー、モテる男は困るよ。" timeout 60.0
        assert "モンモランシーに呼ばれてね。いやー、モテる男は困るよ。"
    testcase d_0064:
        description "chapters/3/script-ch3_1.rpy:294 （どうせ、モンモンに浮気がばれたとか　なんとかで呼び出されたんだろ……）"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "（どうせ、モンモンに浮気がばれたとか　なんとかで呼び出されたんだろ……）" timeout 60.0
        assert "（どうせ、モンモンに浮気がばれたとか　なんとかで呼び出されたんだろ……）"
    testcase d_0065:
        description "chapters/3/script-ch3_1.rpy:298 何か言ったかい？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "何か言ったかい？" timeout 60.0
        assert "何か言ったかい？"
    testcase d_0066:
        description "chapters/3/script-ch3_1.rpy:302 いやいや、なんでもねーっす。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "いやいや、なんでもねーっす。" timeout 60.0
        assert "いやいや、なんでもねーっす。"
    testcase d_0067:
        description "chapters/3/script-ch3_1.rpy:305 それより、サイトはなんで部屋を追い出されてるんだい？もしかして、また、ルイズを怒らせたと"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "それより、サイトはなんで部屋を追い出されてるんだい？もしかして、また、ルイズを怒らせたとか？" timeout 60.0
        assert "それより、サイトはなんで部屋を追い出されてるんだい？もしかして、また、ルイズを怒らせたとか？"
    testcase d_0068:
        description "chapters/3/script-ch3_1.rpy:309 別に怒らせてねーよ。ルイズ達が中で着替えるからって、俺が外に出されてるだけだよ。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "別に怒らせてねーよ。ルイズ達が中で着替えるからって、俺が外に出されてるだけだよ。" timeout 60.0
        assert "別に怒らせてねーよ。ルイズ達が中で着替えるからって、俺が外に出されてるだけだよ。"
    testcase d_0069:
        description "chapters/3/script-ch3_1.rpy:313 ふーん、それは難儀だねぇ……。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "ふーん、それは難儀だねぇ……。" timeout 60.0
        assert "ふーん、それは難儀だねぇ……。"
    testcase d_0070:
        description "chapters/3/script-ch3_1.rpy:317 まぁな。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "まぁな。" timeout 60.0
        assert "まぁな。"
    testcase d_0071:
        description "chapters/3/script-ch3_1.rpy:321 とか言いながら、本当は中に入りたいんじゃねーのか？相棒。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "とか言いながら、本当は中に入りたいんじゃねーのか？相棒。" timeout 60.0
        assert "とか言いながら、本当は中に入りたいんじゃねーのか？相棒。"
    testcase d_0072:
        description "chapters/3/script-ch3_1.rpy:326 ば、馬鹿言うなよ。そんな恐ろしいことできるはずがねーだろ？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "ば、馬鹿言うなよ。そんな恐ろしいことできるはずがねーだろ？" timeout 60.0
        assert "ば、馬鹿言うなよ。そんな恐ろしいことできるはずがねーだろ？"
    testcase d_0073:
        description "chapters/3/script-ch3_1.rpy:330 なんで、恐ろしいことになるんだい？聞けば、ルイズの着替えを手伝っていたというじゃないか？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "なんで、恐ろしいことになるんだい？聞けば、ルイズの着替えを手伝っていたというじゃないか？" timeout 60.0
        assert "なんで、恐ろしいことになるんだい？聞けば、ルイズの着替えを手伝っていたというじゃないか？"
    testcase d_0074:
        description "chapters/3/script-ch3_1.rpy:334 それとこれとは話は別だ。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "それとこれとは話は別だ。" timeout 60.0
        assert "それとこれとは話は別だ。"
    testcase d_0075:
        description "chapters/3/script-ch3_1.rpy:338 まぁ、相棒の辛抱強さには心底惚れるねぇ。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "まぁ、相棒の辛抱強さには心底惚れるねぇ。" timeout 60.0
        assert "まぁ、相棒の辛抱強さには心底惚れるねぇ。"
    testcase d_0076:
        description "chapters/3/script-ch3_1.rpy:343 ところで、サイトは誰が好みなんだい？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "ところで、サイトは誰が好みなんだい？" timeout 60.0
        assert "ところで、サイトは誰が好みなんだい？"
    testcase d_0077:
        description "chapters/3/script-ch3_1.rpy:347 いきなり何を言い出すんだよ。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "いきなり何を言い出すんだよ。" timeout 60.0
        assert "いきなり何を言い出すんだよ。"
    testcase d_0078:
        description "chapters/3/script-ch3_1.rpy:351 個人的な興味だよ。３人もの女の子と暮らしているきみの心境を聞いてみたくてね。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "個人的な興味だよ。３人もの女の子と暮らしているきみの心境を聞いてみたくてね。" timeout 60.0
        assert "個人的な興味だよ。３人もの女の子と暮らしているきみの心境を聞いてみたくてね。"
    testcase d_0079:
        description "chapters/3/script-ch3_1.rpy:354 （お前は、いつも何人か女の子を　はべらしてるじゃねーか）"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "（お前は、いつも何人か女の子を　はべらしてるじゃねーか）" timeout 60.0
        assert "（お前は、いつも何人か女の子を　はべらしてるじゃねーか）"
    testcase d_0080:
        description "chapters/3/script-ch3_1.rpy:358 ん？なんか言ったか？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "ん？なんか言ったか？" timeout 60.0
        assert "ん？なんか言ったか？"
    testcase d_0081:
        description "chapters/3/script-ch3_1.rpy:362 いーや。それより、そんな恥ずかしいこと言えるわけねーだろ？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "いーや。それより、そんな恥ずかしいこと言えるわけねーだろ？" timeout 60.0
        assert "いーや。それより、そんな恥ずかしいこと言えるわけねーだろ？"
    testcase d_0082:
        description "chapters/3/script-ch3_1.rpy:366 きみとぼくの仲じゃないか？こっそり教えてくれないかい？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "きみとぼくの仲じゃないか？こっそり教えてくれないかい？" timeout 60.0
        assert "きみとぼくの仲じゃないか？こっそり教えてくれないかい？"
    testcase d_0083:
        description "chapters/3/script-ch3_1.rpy:370 そ、そうだなぁ……。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "そ、そうだなぁ……。" timeout 60.0
        assert "そ、そうだなぁ……。"
    testcase d_0084:
        description "chapters/3/script-ch3_1.rpy:378 やっぱりルイズかなぁ。って言っても、ルイズがご主人様だからだぞ。別に変な感情は持ってねぇ"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "やっぱりルイズかなぁ。って言っても、ルイズがご主人様だからだぞ。別に変な感情は持ってねぇ。" timeout 60.0
        assert "やっぱりルイズかなぁ。って言っても、ルイズがご主人様だからだぞ。別に変な感情は持ってねぇ。"
    testcase d_0085:
        description "chapters/3/script-ch3_1.rpy:382 なるほど。使い魔としてご主人様を立てたということか。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "なるほど。使い魔としてご主人様を立てたということか。" timeout 60.0
        assert "なるほど。使い魔としてご主人様を立てたということか。"
    testcase d_0086:
        description "chapters/3/script-ch3_1.rpy:387 まぁ、もっとも。平民のきみが貴族のルイズをどうこうできるとは思えないがね。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "まぁ、もっとも。平民のきみが貴族のルイズをどうこうできるとは思えないがね。" timeout 60.0
        assert "まぁ、もっとも。平民のきみが貴族のルイズをどうこうできるとは思えないがね。"
    testcase d_0087:
        description "chapters/3/script-ch3_1.rpy:391 へいへい。申し訳ございませんね。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "へいへい。申し訳ございませんね。" timeout 60.0
        assert "へいへい。申し訳ございませんね。"
    testcase d_0088:
        description "chapters/3/script-ch3_1.rpy:399 シエスタが気になるなぁ、って言っても、気になるだけで、そんな仲じゃねーからな。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "シエスタが気になるなぁ、って言っても、気になるだけで、そんな仲じゃねーからな。" timeout 60.0
        assert "シエスタが気になるなぁ、って言っても、気になるだけで、そんな仲じゃねーからな。"
    testcase d_0089:
        description "chapters/3/script-ch3_1.rpy:402 なるほど、メイドのお嬢さんか。実直そうな性格だし、きみにはいいんじゃないか？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "なるほど、メイドのお嬢さんか。実直そうな性格だし、きみにはいいんじゃないか？" timeout 60.0
        assert "なるほど、メイドのお嬢さんか。実直そうな性格だし、きみにはいいんじゃないか？"
    testcase d_0090:
        description "chapters/3/script-ch3_1.rpy:406 そういえば、お前の部屋にはメイドとかいないのか？一応、貴族なんだろ？"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "そういえば、お前の部屋にはメイドとかいないのか？一応、貴族なんだろ？" timeout 60.0
        assert "そういえば、お前の部屋にはメイドとかいないのか？一応、貴族なんだろ？"
    testcase d_0091:
        description "chapters/3/script-ch3_1.rpy:410 さすがに従者を連れてくるほどの金持ちではないのでね。学院には連れてきてはいない。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "さすがに従者を連れてくるほどの金持ちではないのでね。学院には連れてきてはいない。" timeout 60.0
        assert "さすがに従者を連れてくるほどの金持ちではないのでね。学院には連れてきてはいない。"
    testcase d_0092:
        description "chapters/3/script-ch3_1.rpy:414 へえ......。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "へえ......。" timeout 60.0
        assert "へえ......。"
    testcase d_0093:
        description "chapters/3/script-ch3_1.rpy:422 春奈かな？同じクラスメイトだったし、気にならないと言ったら、嘘になる。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "春奈かな？同じクラスメイトだったし、気にならないと言ったら、嘘になる。" timeout 60.0
        assert "春奈かな？同じクラスメイトだったし、気にならないと言ったら、嘘になる。"
    testcase d_0094:
        description "chapters/3/script-ch3_1.rpy:426 って言っても、気になるだけで、そんな仲じゃねーからな。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "って言っても、気になるだけで、そんな仲じゃねーからな。" timeout 60.0
        assert "って言っても、気になるだけで、そんな仲じゃねーからな。"
    testcase d_0095:
        description "chapters/3/script-ch3_1.rpy:430 ハルナ？あー、例の女の子だね。どこかミステリアスな雰囲気の娘だねぇ。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "ハルナ？あー、例の女の子だね。どこかミステリアスな雰囲気の娘だねぇ。" timeout 60.0
        assert "ハルナ？あー、例の女の子だね。どこかミステリアスな雰囲気の娘だねぇ。"
    testcase d_0096:
        description "chapters/3/script-ch3_1.rpy:434 そ、そうか?"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "そ、そうか?" timeout 60.0
        assert "そ、そうか?"
    testcase d_0097:
        description "chapters/3/script-ch3_1.rpy:437 うん、ああいう子は、自分のことを隠してることが多いから注意が必要だよ、サイト。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "うん、ああいう子は、自分のことを隠してることが多いから注意が必要だよ、サイト。" timeout 60.0
        assert "うん、ああいう子は、自分のことを隠してることが多いから注意が必要だよ、サイト。"
    testcase d_0098:
        description "chapters/3/script-ch3_1.rpy:441 まぁ、覚えておくよ。"
        $ qa_reset_state()
        run Jump("ch3_141")
        advance until "まぁ、覚えておくよ。" timeout 60.0
        assert "まぁ、覚えておくよ。"
    testcase d_0099:
        description "chapters/3/script-ch3_1.rpy:450 サイト～。着替えが終わったから、入ってきなさい。"
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "サイト～。着替えが終わったから、入ってきなさい。" timeout 60.0
        assert "サイト～。着替えが終わったから、入ってきなさい。"
    testcase d_0100:
        description "chapters/3/script-ch3_1.rpy:454 おっと、ご主人様からのお呼び出しだよ、サイト。"
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "おっと、ご主人様からのお呼び出しだよ、サイト。" timeout 60.0
        assert "おっと、ご主人様からのお呼び出しだよ、サイト。"
    testcase d_0101:
        description "chapters/3/script-ch3_1.rpy:458 へいへい。んじゃ、部屋に戻るとしますか。"
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "へいへい。んじゃ、部屋に戻るとしますか。" timeout 60.0
        assert "へいへい。んじゃ、部屋に戻るとしますか。"
    testcase d_0102:
        description "chapters/3/script-ch3_1.rpy:462 ところで、さっきのこと、みんなに話すんじゃねーぞ。"
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "ところで、さっきのこと、みんなに話すんじゃねーぞ。" timeout 60.0
        assert "ところで、さっきのこと、みんなに話すんじゃねーぞ。"
    testcase d_0103:
        description "chapters/3/script-ch3_1.rpy:466 分かってるって。ぼくはこれでも口が堅いほうだからね。"
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "分かってるって。ぼくはこれでも口が堅いほうだからね。" timeout 60.0
        assert "分かってるって。ぼくはこれでも口が堅いほうだからね。"
    testcase d_0104:
        description "chapters/3/script-ch3_1.rpy:469 （モンモンも同じことを言って、　べらべらしゃべってたんだが……）"
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "（モンモンも同じことを言って、　べらべらしゃべってたんだが……）" timeout 60.0
        assert "（モンモンも同じことを言って、　べらべらしゃべってたんだが……）"
    testcase d_0105:
        description "chapters/3/script-ch3_1.rpy:473 まぁ、頼んだぞ。じゃあな。"
        $ qa_reset_state()
        run Jump("ch3_146")
        advance until "まぁ、頼んだぞ。じゃあな。" timeout 60.0
        assert "まぁ、頼んだぞ。じゃあな。"
    testcase d_0106:
        description "chapters/3/script-ch3_2.rpy:21 それでは、ミス・ヴァリエール。ハルナさん。わたくしは仕事がありますのでお先に。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "それでは、ミス・ヴァリエール。ハルナさん。わたくしは仕事がありますのでお先に。" timeout 60.0
        assert "それでは、ミス・ヴァリエール。ハルナさん。わたくしは仕事がありますのでお先に。"
    testcase d_0107:
        description "chapters/3/script-ch3_2.rpy:26 分かったわ。お仕事に励みなさい。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "分かったわ。お仕事に励みなさい。" timeout 60.0
        assert "分かったわ。お仕事に励みなさい。"
    testcase d_0108:
        description "chapters/3/script-ch3_2.rpy:29 では、失礼いたします。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "では、失礼いたします。" timeout 60.0
        assert "では、失礼いたします。"
    testcase d_0109:
        description "chapters/3/script-ch3_2.rpy:36 あ、シエスタ、仕事なんだ？"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "あ、シエスタ、仕事なんだ？" timeout 60.0
        assert "あ、シエスタ、仕事なんだ？"
    testcase d_0110:
        description "chapters/3/script-ch3_2.rpy:39 あ、サイトさん。失礼します。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "あ、サイトさん。失礼します。" timeout 60.0
        assert "あ、サイトさん。失礼します。"
    testcase d_0111:
        description "chapters/3/script-ch3_2.rpy:42 お仕事、頑張ってね。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "お仕事、頑張ってね。" timeout 60.0
        assert "お仕事、頑張ってね。"
    testcase d_0112:
        description "chapters/3/script-ch3_2.rpy:47 はい、頑張ります。それでは。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "はい、頑張ります。それでは。" timeout 60.0
        assert "はい、頑張ります。それでは。"
    testcase d_0113:
        description "chapters/3/script-ch3_2.rpy:54 サイト、わるかったわね。外に出てもらって。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "サイト、わるかったわね。外に出てもらって。" timeout 60.0
        assert "サイト、わるかったわね。外に出てもらって。"
    testcase d_0114:
        description "chapters/3/script-ch3_2.rpy:57 ルイズ、気にするなよ。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "ルイズ、気にするなよ。" timeout 60.0
        assert "ルイズ、気にするなよ。"
    testcase d_0115:
        description "chapters/3/script-ch3_2.rpy:62 俺のことをそろそろ男性として見てくれてるのかなぁってちょっとはうれしくなってるんだから。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "俺のことをそろそろ男性として見てくれてるのかなぁってちょっとはうれしくなってるんだから。" timeout 60.0
        assert "俺のことをそろそろ男性として見てくれてるのかなぁってちょっとはうれしくなってるんだから。"
    testcase d_0116:
        description "chapters/3/script-ch3_2.rpy:67 わたしはどうも思って無いわ。体面よ、体面。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "わたしはどうも思って無いわ。体面よ、体面。" timeout 60.0
        assert "わたしはどうも思って無いわ。体面よ、体面。"
    testcase d_0117:
        description "chapters/3/script-ch3_2.rpy:72 へーへー。そうですか……。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "へーへー。そうですか……。" timeout 60.0
        assert "へーへー。そうですか……。"
    testcase d_0118:
        description "chapters/3/script-ch3_2.rpy:77 そういえば、春奈。具合はどう？"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "そういえば、春奈。具合はどう？" timeout 60.0
        assert "そういえば、春奈。具合はどう？"
    testcase d_0119:
        description "chapters/3/script-ch3_2.rpy:82 うん、大丈夫。平賀くん、心配してもらってごめんね。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "うん、大丈夫。平賀くん、心配してもらってごめんね。" timeout 60.0
        assert "うん、大丈夫。平賀くん、心配してもらってごめんね。"
    testcase d_0120:
        description "chapters/3/script-ch3_2.rpy:85 ならいいんだけど……。無理はするなよ。学校もないし、ゆっくりしてていいんだからさ。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "ならいいんだけど……。無理はするなよ。学校もないし、ゆっくりしてていいんだからさ。" timeout 60.0
        assert "ならいいんだけど……。無理はするなよ。学校もないし、ゆっくりしてていいんだからさ。"
    testcase d_0121:
        description "chapters/3/script-ch3_2.rpy:90 うん……。ありがとう。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "うん……。ありがとう。" timeout 60.0
        assert "うん……。ありがとう。"
    testcase d_0122:
        description "chapters/3/script-ch3_2.rpy:95 うーー。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "うーー。" timeout 60.0
        assert "うーー。"
    testcase d_0123:
        description "chapters/3/script-ch3_2.rpy:98 どうした、ルイズ。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "どうした、ルイズ。" timeout 60.0
        assert "どうした、ルイズ。"
    testcase d_0124:
        description "chapters/3/script-ch3_2.rpy:108 もしかして、体調が悪いのか？"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "もしかして、体調が悪いのか？" timeout 60.0
        assert "もしかして、体調が悪いのか？"
    testcase d_0125:
        description "chapters/3/script-ch3_2.rpy:113 そ、そんなはずないでしょ？ただうなっただけよ。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "そ、そんなはずないでしょ？ただうなっただけよ。" timeout 60.0
        assert "そ、そんなはずないでしょ？ただうなっただけよ。"
    testcase d_0126:
        description "chapters/3/script-ch3_2.rpy:118 何も無いのにうなったりしないだろ？"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "何も無いのにうなったりしないだろ？" timeout 60.0
        assert "何も無いのにうなったりしないだろ？"
    testcase d_0127:
        description "chapters/3/script-ch3_2.rpy:123 大丈夫よ、気にしないで。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "大丈夫よ、気にしないで。" timeout 60.0
        assert "大丈夫よ、気にしないで。"
    testcase d_0128:
        description "chapters/3/script-ch3_2.rpy:126 まぁ、いいけど……。体調が悪いなら、すぐに言えよ。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "まぁ、いいけど……。体調が悪いなら、すぐに言えよ。" timeout 60.0
        assert "まぁ、いいけど……。体調が悪いなら、すぐに言えよ。"
    testcase d_0129:
        description "chapters/3/script-ch3_2.rpy:131 分かったわよ！"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "分かったわよ！" timeout 60.0
        assert "分かったわよ！"
    testcase d_0130:
        description "chapters/3/script-ch3_2.rpy:143 もしかして、眠いのか？"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "もしかして、眠いのか？" timeout 60.0
        assert "もしかして、眠いのか？"
    testcase d_0131:
        description "chapters/3/script-ch3_2.rpy:148 なんでそうなるのよ？"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "なんでそうなるのよ？" timeout 60.0
        assert "なんでそうなるのよ？"
    testcase d_0132:
        description "chapters/3/script-ch3_2.rpy:153 いやー。なんとなく。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "いやー。なんとなく。" timeout 60.0
        assert "いやー。なんとなく。"
    testcase d_0133:
        description "chapters/3/script-ch3_2.rpy:158 なんとなくで、人の体調を勝手に決めないでよね。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "なんとなくで、人の体調を勝手に決めないでよね。" timeout 60.0
        assert "なんとなくで、人の体調を勝手に決めないでよね。"
    testcase d_0134:
        description "chapters/3/script-ch3_2.rpy:166 そう、そう。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "そう、そう。" timeout 60.0
        assert "そう、そう。"
    testcase d_0135:
        description "chapters/3/script-ch3_2.rpy:175 もしかして、お腹が減ったのか？昼ご飯までまだ時間があるぞ。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "もしかして、お腹が減ったのか？昼ご飯までまだ時間があるぞ。" timeout 60.0
        assert "もしかして、お腹が減ったのか？昼ご飯までまだ時間があるぞ。"
    testcase d_0136:
        description "chapters/3/script-ch3_2.rpy:180 あんたみたいにガツガツしてないわよ。一緒にしないで！"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "あんたみたいにガツガツしてないわよ。一緒にしないで！" timeout 60.0
        assert "あんたみたいにガツガツしてないわよ。一緒にしないで！"
    testcase d_0137:
        description "chapters/3/script-ch3_2.rpy:188 さいですか。"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until "さいですか。" timeout 60.0
        assert "さいですか。"
    testcase d_0138:
        description "chapters/3/script-ch3_2.rpy:198 それじゃあ、わたしは用があるから先に行ってるわね。サイトは後から教室に来なさい。"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "それじゃあ、わたしは用があるから先に行ってるわね。サイトは後から教室に来なさい。" timeout 60.0
        assert "それじゃあ、わたしは用があるから先に行ってるわね。サイトは後から教室に来なさい。"
    testcase d_0139:
        description "chapters/3/script-ch3_2.rpy:203 へ？なんで？"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "へ？なんで？" timeout 60.0
        assert "へ？なんで？"
    testcase d_0140:
        description "chapters/3/script-ch3_2.rpy:208 ……。と、とにかく、サイトは来なくていーのっ！"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "……。と、とにかく、サイトは来なくていーのっ！" timeout 60.0
        assert "……。と、とにかく、サイトは来なくていーのっ！"
    testcase d_0141:
        description "chapters/3/script-ch3_2.rpy:213 理由になってないし。"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "理由になってないし。" timeout 60.0
        assert "理由になってないし。"
    testcase d_0142:
        description "chapters/3/script-ch3_2.rpy:218 それから、ハルナ！あなた病人なんだから、ちゃんと大人しく寝てなきゃダメなんだからね！"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "それから、ハルナ！あなた病人なんだから、ちゃんと大人しく寝てなきゃダメなんだからね！" timeout 60.0
        assert "それから、ハルナ！あなた病人なんだから、ちゃんと大人しく寝てなきゃダメなんだからね！"
    testcase d_0143:
        description "chapters/3/script-ch3_2.rpy:226 は、はい……。"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "は、はい……。" timeout 60.0
        assert "は、はい……。"
    testcase d_0144:
        description "chapters/3/script-ch3_2.rpy:231 ルイズのやつ、なんだかんだで春奈のこと、心配してんだなぁ。"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "ルイズのやつ、なんだかんだで春奈のこと、心配してんだなぁ。" timeout 60.0
        assert "ルイズのやつ、なんだかんだで春奈のこと、心配してんだなぁ。"
    testcase d_0145:
        description "chapters/3/script-ch3_2.rpy:234 そうなのかな……。"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "そうなのかな……。" timeout 60.0
        assert "そうなのかな……。"
    testcase d_0146:
        description "chapters/3/script-ch3_2.rpy:239 ん？今、なんか言った？"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "ん？今、なんか言った？" timeout 60.0
        assert "ん？今、なんか言った？"
    testcase d_0147:
        description "chapters/3/script-ch3_2.rpy:244 ううん、なんでもない。"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "ううん、なんでもない。" timeout 60.0
        assert "ううん、なんでもない。"
    testcase d_0148:
        description "chapters/3/script-ch3_2.rpy:249 それにしても、ルイズのやつ。何の用事があるんだろ？"
        $ qa_reset_state()
        run Jump("ch3_151")
        advance until "それにしても、ルイズのやつ。何の用事があるんだろ？" timeout 60.0
        assert "それにしても、ルイズのやつ。何の用事があるんだろ？"
    testcase d_0149:
        description "chapters/3/script-ch3_2.rpy:261 もうっ、面白くない！わたしの使い魔のクセに、ハルナの面倒ばっかり見ちゃってさ！！"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "もうっ、面白くない！わたしの使い魔のクセに、ハルナの面倒ばっかり見ちゃってさ！！" timeout 60.0
        assert "もうっ、面白くない！わたしの使い魔のクセに、ハルナの面倒ばっかり見ちゃってさ！！"
    testcase d_0150:
        description "chapters/3/script-ch3_2.rpy:264 シエスタ、あなたもそう思うでしょ？"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "シエスタ、あなたもそう思うでしょ？" timeout 60.0
        assert "シエスタ、あなたもそう思うでしょ？"
    testcase d_0151:
        description "chapters/3/script-ch3_2.rpy:269 は、はい……。ハルナさん、病気のふりをしてサイトさんに面倒見てもらうだなんてずるいです。"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "は、はい……。ハルナさん、病気のふりをしてサイトさんに面倒見てもらうだなんてずるいです。" timeout 60.0
        assert "は、はい……。ハルナさん、病気のふりをしてサイトさんに面倒見てもらうだなんてずるいです。"
    testcase d_0152:
        description "chapters/3/script-ch3_2.rpy:274 でも、ちょっと嬉しいかも。おかげでサイトさんの隣で寝られたし……。……うふふ。"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "でも、ちょっと嬉しいかも。おかげでサイトさんの隣で寝られたし……。……うふふ。" timeout 60.0
        assert "でも、ちょっと嬉しいかも。おかげでサイトさんの隣で寝られたし……。……うふふ。"
    testcase d_0153:
        description "chapters/3/script-ch3_2.rpy:279 えっ、今なんか言った？"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "えっ、今なんか言った？" timeout 60.0
        assert "えっ、今なんか言った？"
    testcase d_0154:
        description "chapters/3/script-ch3_2.rpy:284 いえ、なんでも……。"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "いえ、なんでも……。" timeout 60.0
        assert "いえ、なんでも……。"
    testcase d_0155:
        description "chapters/3/script-ch3_2.rpy:289 許せなぁーい！サイトったら、ハルナのあんな仮病に騙されなくたっていいのにーっ！！"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "許せなぁーい！サイトったら、ハルナのあんな仮病に騙されなくたっていいのにーっ！！" timeout 60.0
        assert "許せなぁーい！サイトったら、ハルナのあんな仮病に騙されなくたっていいのにーっ！！"
    testcase d_0156:
        description "chapters/3/script-ch3_2.rpy:292 ミス・ヴァリエール。わたくしは、仮病だということをハルナさんに白状してもらいたいと思いま"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "ミス・ヴァリエール。わたくしは、仮病だということをハルナさんに白状してもらいたいと思います。" timeout 60.0
        assert "ミス・ヴァリエール。わたくしは、仮病だということをハルナさんに白状してもらいたいと思います。"
    testcase d_0157:
        description "chapters/3/script-ch3_2.rpy:297 でも、それって、わたし達がサイトにそのことを言ったほうが早くない？"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "でも、それって、わたし達がサイトにそのことを言ったほうが早くない？" timeout 60.0
        assert "でも、それって、わたし達がサイトにそのことを言ったほうが早くない？"
    testcase d_0158:
        description "chapters/3/script-ch3_2.rpy:302 そうでしょうか？結局は他人の病気。他の人が分かるはずがありません。"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "そうでしょうか？結局は他人の病気。他の人が分かるはずがありません。" timeout 60.0
        assert "そうでしょうか？結局は他人の病気。他の人が分かるはずがありません。"
    testcase d_0159:
        description "chapters/3/script-ch3_2.rpy:307 なら、魔法を使うだけよ。きっとぴったりな魔法があるはずだわ。"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "なら、魔法を使うだけよ。きっとぴったりな魔法があるはずだわ。" timeout 60.0
        assert "なら、魔法を使うだけよ。きっとぴったりな魔法があるはずだわ。"
    testcase d_0160:
        description "chapters/3/script-ch3_2.rpy:312 あの、ミス・ヴァリエール。よろしければ、わたくしにいい考えがあります……。"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "あの、ミス・ヴァリエール。よろしければ、わたくしにいい考えがあります……。" timeout 60.0
        assert "あの、ミス・ヴァリエール。よろしければ、わたくしにいい考えがあります……。"
    testcase d_0161:
        description "chapters/3/script-ch3_2.rpy:317 えっ、どんなどんな！？"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "えっ、どんなどんな！？" timeout 60.0
        assert "えっ、どんなどんな！？"
    testcase d_0162:
        description "chapters/3/script-ch3_2.rpy:322 ここは……。……。……というのは、いかがですか？"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "ここは……。……。……というのは、いかがですか？" timeout 60.0
        assert "ここは……。……。……というのは、いかがですか？"
    testcase d_0163:
        description "chapters/3/script-ch3_2.rpy:327 ……いいわね、それ！分かったわ、実行しましょう！"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "……いいわね、それ！分かったわ、実行しましょう！" timeout 60.0
        assert "……いいわね、それ！分かったわ、実行しましょう！"
    testcase d_0164:
        description "chapters/3/script-ch3_2.rpy:330 では、後ほど準備を……。"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "では、後ほど準備を……。" timeout 60.0
        assert "では、後ほど準備を……。"
    testcase d_0165:
        description "chapters/3/script-ch3_2.rpy:335 んふふふふ……見てらっしゃい、ハルナ！あなたの仮病、ばっちり暴いてみせちゃうんだからぁ～"
        $ qa_reset_state()
        run Jump("ch3_152")
        advance until "んふふふふ……見てらっしゃい、ハルナ！あなたの仮病、ばっちり暴いてみせちゃうんだからぁ～っ！！" timeout 60.0
        assert "んふふふふ……見てらっしゃい、ハルナ！あなたの仮病、ばっちり暴いてみせちゃうんだからぁ～っ！！"
    testcase d_0166:
        description "chapters/3/script-ch3_2.rpy:345 （相変わらず、授業の内容は　なんだか分からない）"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "（相変わらず、授業の内容は　なんだか分からない）" timeout 60.0
        assert "（相変わらず、授業の内容は　なんだか分からない）"
    testcase d_0167:
        description "chapters/3/script-ch3_2.rpy:347 （こんな授業を毎日受けてる貴族って　ほんと大変なんだな。　まぁ、ほとんど俺は寝てるわけだ"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "（こんな授業を毎日受けてる貴族って　ほんと大変なんだな。　まぁ、ほとんど俺は寝てるわけだけど……）" timeout 60.0
        assert "（こんな授業を毎日受けてる貴族って　ほんと大変なんだな。　まぁ、ほとんど俺は寝てるわけだけど……）"
    testcase d_0168:
        description "chapters/3/script-ch3_2.rpy:349 （けど、今日のルイズはずいぶん楽しそうに　授業を受けてるな。　なんか、楽しいことでもあっ"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "（けど、今日のルイズはずいぶん楽しそうに　授業を受けてるな。　なんか、楽しいことでもあったのか？）" timeout 60.0
        assert "（けど、今日のルイズはずいぶん楽しそうに　授業を受けてるな。　なんか、楽しいことでもあったのか？）"
    testcase d_0169:
        description "chapters/3/script-ch3_2.rpy:354 ……ん？なによ、人の顔をじろじろと見ちゃって。何かついてる？"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "……ん？なによ、人の顔をじろじろと見ちゃって。何かついてる？" timeout 60.0
        assert "……ん？なによ、人の顔をじろじろと見ちゃって。何かついてる？"
    testcase d_0170:
        description "chapters/3/script-ch3_2.rpy:359 いや、今日は普段よりも楽しそうに授業受けてるなって。何か面白いことでもあったのか？"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "いや、今日は普段よりも楽しそうに授業受けてるなって。何か面白いことでもあったのか？" timeout 60.0
        assert "いや、今日は普段よりも楽しそうに授業受けてるなって。何か面白いことでもあったのか？"
    testcase d_0171:
        description "chapters/3/script-ch3_2.rpy:364 ぎくっ。べ、別になんでもないわよっ！"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "ぎくっ。べ、別になんでもないわよっ！" timeout 60.0
        assert "ぎくっ。べ、別になんでもないわよっ！"
    testcase d_0172:
        description "chapters/3/script-ch3_2.rpy:369 本当か？本当に俺に隠し事してないか？"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "本当か？本当に俺に隠し事してないか？" timeout 60.0
        assert "本当か？本当に俺に隠し事してないか？"
    testcase d_0173:
        description "chapters/3/script-ch3_2.rpy:374 な、何も隠してなんていないわよ。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "な、何も隠してなんていないわよ。" timeout 60.0
        assert "な、何も隠してなんていないわよ。"
    testcase d_0174:
        description "chapters/3/script-ch3_2.rpy:379 それより、サイト。あんたこそ、ハルナの様子が気になって仕方がないんじゃないのっ！？"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "それより、サイト。あんたこそ、ハルナの様子が気になって仕方がないんじゃないのっ！？" timeout 60.0
        assert "それより、サイト。あんたこそ、ハルナの様子が気になって仕方がないんじゃないのっ！？"
    testcase d_0175:
        description "chapters/3/script-ch3_2.rpy:382 どうしたんだよルイズ。急に、春奈のこと言い出して……。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "どうしたんだよルイズ。急に、春奈のこと言い出して……。" timeout 60.0
        assert "どうしたんだよルイズ。急に、春奈のこと言い出して……。"
    testcase d_0176:
        description "chapters/3/script-ch3_2.rpy:392 別に……まあ、大丈夫だろうし。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "別に……まあ、大丈夫だろうし。" timeout 60.0
        assert "別に……まあ、大丈夫だろうし。"
    testcase d_0177:
        description "chapters/3/script-ch3_2.rpy:397 えっ、サイト。あなた本気でそう言ってるの？"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "えっ、サイト。あなた本気でそう言ってるの？" timeout 60.0
        assert "えっ、サイト。あなた本気でそう言ってるの？"
    testcase d_0178:
        description "chapters/3/script-ch3_2.rpy:405 本気も何も、おまえの部屋で寝てんだから、なにも問題ないだろ。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "本気も何も、おまえの部屋で寝てんだから、なにも問題ないだろ。" timeout 60.0
        assert "本気も何も、おまえの部屋で寝てんだから、なにも問題ないだろ。"
    testcase d_0179:
        description "chapters/3/script-ch3_2.rpy:408 それにシエスタが時間が空いたら、見てくれるって言ってるんだし……。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "それにシエスタが時間が空いたら、見てくれるって言ってるんだし……。" timeout 60.0
        assert "それにシエスタが時間が空いたら、見てくれるって言ってるんだし……。"
    testcase d_0180:
        description "chapters/3/script-ch3_2.rpy:413 そ、そういわれればそうね。大丈夫かもね。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "そ、そういわれればそうね。大丈夫かもね。" timeout 60.0
        assert "そ、そういわれればそうね。大丈夫かもね。"
    testcase d_0181:
        description "chapters/3/script-ch3_2.rpy:422 そりゃまあ、ちょっとは心配かな。病気で寝込んでるわけなんだし。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "そりゃまあ、ちょっとは心配かな。病気で寝込んでるわけなんだし。" timeout 60.0
        assert "そりゃまあ、ちょっとは心配かな。病気で寝込んでるわけなんだし。"
    testcase d_0182:
        description "chapters/3/script-ch3_2.rpy:427 う～～……。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "う～～……。" timeout 60.0
        assert "う～～……。"
    testcase d_0183:
        description "chapters/3/script-ch3_2.rpy:432 でも、命に関わる病気でもなさそうだし、寝てれば治ると思ってるから、そんなに心配はしてない"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "でも、命に関わる病気でもなさそうだし、寝てれば治ると思ってるから、そんなに心配はしてないんだ。" timeout 60.0
        assert "でも、命に関わる病気でもなさそうだし、寝てれば治ると思ってるから、そんなに心配はしてないんだ。"
    testcase d_0184:
        description "chapters/3/script-ch3_2.rpy:437 え、そうなのか?"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "え、そうなのか?" timeout 60.0
        assert "え、そうなのか?"
    testcase d_0185:
        description "chapters/3/script-ch3_2.rpy:440 ああ、いくら俺が心配したところで病気の治りが早まるってわけでもないしな。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "ああ、いくら俺が心配したところで病気の治りが早まるってわけでもないしな。" timeout 60.0
        assert "ああ、いくら俺が心配したところで病気の治りが早まるってわけでもないしな。"
    testcase d_0186:
        description "chapters/3/script-ch3_2.rpy:445 だけど、早く治るもんなら治ってほしいよな。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "だけど、早く治るもんなら治ってほしいよな。" timeout 60.0
        assert "だけど、早く治るもんなら治ってほしいよな。"
    testcase d_0187:
        description "chapters/3/script-ch3_2.rpy:450 ……。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0188:
        description "chapters/3/script-ch3_2.rpy:455 ん、どうしたんだ？俺のこと、にらみつけたりして。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "ん、どうしたんだ？俺のこと、にらみつけたりして。" timeout 60.0
        assert "ん、どうしたんだ？俺のこと、にらみつけたりして。"
    testcase d_0189:
        description "chapters/3/script-ch3_2.rpy:460 別に、にらんでなんかないわよ……。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "別に、にらんでなんかないわよ……。" timeout 60.0
        assert "別に、にらんでなんかないわよ……。"
    testcase d_0190:
        description "chapters/3/script-ch3_2.rpy:472 そうだな、確かに気になるな。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "そうだな、確かに気になるな。" timeout 60.0
        assert "そうだな、確かに気になるな。"
    testcase d_0191:
        description "chapters/3/script-ch3_2.rpy:477 む～……。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "む～……。" timeout 60.0
        assert "む～……。"
    testcase d_0192:
        description "chapters/3/script-ch3_2.rpy:482 春奈にとっては、俺がこの世界での唯一の知り合いなわけだし、面倒は見てあげないと。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "春奈にとっては、俺がこの世界での唯一の知り合いなわけだし、面倒は見てあげないと。" timeout 60.0
        assert "春奈にとっては、俺がこの世界での唯一の知り合いなわけだし、面倒は見てあげないと。"
    testcase d_0193:
        description "chapters/3/script-ch3_2.rpy:487 でも、なんだかんだでルイズやシエスタに迷惑かけちゃってるし、それはすまないと思ってる。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "でも、なんだかんだでルイズやシエスタに迷惑かけちゃってるし、それはすまないと思ってる。" timeout 60.0
        assert "でも、なんだかんだでルイズやシエスタに迷惑かけちゃってるし、それはすまないと思ってる。"
    testcase d_0194:
        description "chapters/3/script-ch3_2.rpy:492 う、うん……。別にそれはかまわないんだけどね……。"
        $ qa_reset_state()
        run Jump("ch3_153")
        advance until "う、うん……。別にそれはかまわないんだけどね……。" timeout 60.0
        assert "う、うん……。別にそれはかまわないんだけどね……。"
    testcase d_0195:
        description "chapters/3/script-ch3_2.rpy:502 ん、どうした？俺、なんか気にさわるようなこと言っちゃったか？"
        $ qa_reset_state()
        run Jump("ch3_157")
        advance until "ん、どうした？俺、なんか気にさわるようなこと言っちゃったか？" timeout 60.0
        assert "ん、どうした？俺、なんか気にさわるようなこと言っちゃったか？"
    testcase d_0196:
        description "chapters/3/script-ch3_2.rpy:507 ううん、何も言ってない。"
        $ qa_reset_state()
        run Jump("ch3_157")
        advance until "ううん、何も言ってない。" timeout 60.0
        assert "ううん、何も言ってない。"
    testcase d_0197:
        description "chapters/3/script-ch3_2.rpy:517 おっ、授業が終わったぞ。さぁて、ルイズ……んんっ？"
        $ qa_reset_state()
        run Jump("ch3_157")
        advance until "おっ、授業が終わったぞ。さぁて、ルイズ……んんっ？" timeout 60.0
        assert "おっ、授業が終わったぞ。さぁて、ルイズ……んんっ？"
    testcase d_0198:
        description "chapters/3/script-ch3_2.rpy:522 あれ、ルイズのヤツ。どこに行っちまったんだ？俺をおいて、いなくなっちまうなんて……。"
        $ qa_reset_state()
        run Jump("ch3_157")
        advance until "あれ、ルイズのヤツ。どこに行っちまったんだ？俺をおいて、いなくなっちまうなんて……。" timeout 60.0
        assert "あれ、ルイズのヤツ。どこに行っちまったんだ？俺をおいて、いなくなっちまうなんて……。"
    testcase d_0199:
        description "chapters/3/script-ch3_2.rpy:524 （さてと、どうしよう……）"
        $ qa_reset_state()
        run Jump("ch3_157")
        advance until "（さてと、どうしよう……）" timeout 60.0
        assert "（さてと、どうしよう……）"
    testcase d_0200:
        description "chapters/3/script-ch3_3.rpy:19 それにしても、ルイズのヤツ、黙って出て行かなくたって……ん？"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "それにしても、ルイズのヤツ、黙って出て行かなくたって……ん？" timeout 60.0
        assert "それにしても、ルイズのヤツ、黙って出て行かなくたって……ん？"
    testcase d_0201:
        description "chapters/3/script-ch3_3.rpy:25 あ、いたいた。ルイズだ。"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "あ、いたいた。ルイズだ。" timeout 60.0
        assert "あ、いたいた。ルイズだ。"
    testcase d_0202:
        description "chapters/3/script-ch3_3.rpy:31 ……あっ！？"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "……あっ！？" timeout 60.0
        assert "……あっ！？"
    testcase d_0203:
        description "chapters/3/script-ch3_3.rpy:37 おーい、ルイズーッ！"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "おーい、ルイズーッ！" timeout 60.0
        assert "おーい、ルイズーッ！"
    testcase d_0204:
        description "chapters/3/script-ch3_3.rpy:43 なんで逃げるんだよっ！ったく、追いかけさせんなよ、もう……。"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "なんで逃げるんだよっ！ったく、追いかけさせんなよ、もう……。" timeout 60.0
        assert "なんで逃げるんだよっ！ったく、追いかけさせんなよ、もう……。"
    testcase d_0205:
        description "chapters/3/script-ch3_3.rpy:50 あー、もうっ！わざわざ追いかけて来ないでよっ！"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "あー、もうっ！わざわざ追いかけて来ないでよっ！" timeout 60.0
        assert "あー、もうっ！わざわざ追いかけて来ないでよっ！"
    testcase d_0206:
        description "chapters/3/script-ch3_3.rpy:56 人の顔見て逃げられたら、気になって追いかけるに決まってるだろ！"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "人の顔見て逃げられたら、気になって追いかけるに決まってるだろ！" timeout 60.0
        assert "人の顔見て逃げられたら、気になって追いかけるに決まってるだろ！"
    testcase d_0207:
        description "chapters/3/script-ch3_3.rpy:59 ついて来て欲しくないから、逃げたのっ！サイトはわたしの使い魔なんだから、それくらい察しな"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "ついて来て欲しくないから、逃げたのっ！サイトはわたしの使い魔なんだから、それくらい察しなさいよっ！！" timeout 60.0
        assert "ついて来て欲しくないから、逃げたのっ！サイトはわたしの使い魔なんだから、それくらい察しなさいよっ！！"
    testcase d_0208:
        description "chapters/3/script-ch3_3.rpy:65 だから、なんでって……。あっ、ひょっとして……。"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "だから、なんでって……。あっ、ひょっとして……。" timeout 60.0
        assert "だから、なんでって……。あっ、ひょっとして……。"
    testcase d_0209:
        description "chapters/3/script-ch3_3.rpy:74 俺、なんかやらかした？ルイズの機嫌を損ねるようなこと、した覚えは……ないような気がする。"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "俺、なんかやらかした？ルイズの機嫌を損ねるようなこと、した覚えは……ないような気がする。" timeout 60.0
        assert "俺、なんかやらかした？ルイズの機嫌を損ねるようなこと、した覚えは……ないような気がする。"
    testcase d_0210:
        description "chapters/3/script-ch3_3.rpy:77 なんでもいいから、今はわたしの後をついて来なくていいって言ってるのっ！分かった？"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "なんでもいいから、今はわたしの後をついて来なくていいって言ってるのっ！分かった？" timeout 60.0
        assert "なんでもいいから、今はわたしの後をついて来なくていいって言ってるのっ！分かった？"
    testcase d_0211:
        description "chapters/3/script-ch3_3.rpy:86 分かった、分かった。分かったから、そんなに怒るなよ……。"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "分かった、分かった。分かったから、そんなに怒るなよ……。" timeout 60.0
        assert "分かった、分かった。分かったから、そんなに怒るなよ……。"
    testcase d_0212:
        description "chapters/3/script-ch3_3.rpy:92 もし、ついて来たら……。サイトのこと、本気で怒っちゃうんだからねっ！！"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "もし、ついて来たら……。サイトのこと、本気で怒っちゃうんだからねっ！！" timeout 60.0
        assert "もし、ついて来たら……。サイトのこと、本気で怒っちゃうんだからねっ！！"
    testcase d_0213:
        description "chapters/3/script-ch3_3.rpy:100 俺がいると邪魔？"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "俺がいると邪魔？" timeout 60.0
        assert "俺がいると邪魔？"
    testcase d_0214:
        description "chapters/3/script-ch3_3.rpy:106 べ、別にサイトが邪魔だなんて思っちゃないわよ……。"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "べ、別にサイトが邪魔だなんて思っちゃないわよ……。" timeout 60.0
        assert "べ、別にサイトが邪魔だなんて思っちゃないわよ……。"
    testcase d_0215:
        description "chapters/3/script-ch3_3.rpy:112 分かった分かった。で、どこ行くつもりなんだよ？"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "分かった分かった。で、どこ行くつもりなんだよ？" timeout 60.0
        assert "分かった分かった。で、どこ行くつもりなんだよ？"
    testcase d_0216:
        description "chapters/3/script-ch3_3.rpy:118 ちっとも分かってないっ！わたしが来るなって言ってるんだから、ついて来るなっ！"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "ちっとも分かってないっ！わたしが来るなって言ってるんだから、ついて来るなっ！" timeout 60.0
        assert "ちっとも分かってないっ！わたしが来るなって言ってるんだから、ついて来るなっ！"
    testcase d_0217:
        description "chapters/3/script-ch3_3.rpy:129 お風呂に行くつもりとか？"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "お風呂に行くつもりとか？" timeout 60.0
        assert "お風呂に行くつもりとか？"
    testcase d_0218:
        description "chapters/3/script-ch3_3.rpy:135 そ、そうよ……。今日は暑いしね。……って、な、なによ、その目は。"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "そ、そうよ……。今日は暑いしね。……って、な、なによ、その目は。" timeout 60.0
        assert "そ、そうよ……。今日は暑いしね。……って、な、なによ、その目は。"
    testcase d_0219:
        description "chapters/3/script-ch3_3.rpy:141 ホント?"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0220:
        description "chapters/3/script-ch3_3.rpy:147 そんなのどうだっていいじゃないっ！とにかく今はついて来ないで！じゃあね！"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until "そんなのどうだっていいじゃないっ！とにかく今はついて来ないで！じゃあね！" timeout 60.0
        assert "そんなのどうだっていいじゃないっ！とにかく今はついて来ないで！じゃあね！"
    testcase d_0221:
        description "chapters/3/script-ch3_3.rpy:158 なんだかなぁ……。俺、ルイズに何かしたかなぁ……。"
        $ qa_reset_state()
        run Jump("ch3_1301")
        advance until "なんだかなぁ……。俺、ルイズに何かしたかなぁ……。" timeout 60.0
        assert "なんだかなぁ……。俺、ルイズに何かしたかなぁ……。"
    testcase d_0222:
        description "chapters/3/script-ch3_3.rpy:172 いったい、どこ行っちまったのかなぁ、ルイズのヤツ……。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "いったい、どこ行っちまったのかなぁ、ルイズのヤツ……。" timeout 60.0
        assert "いったい、どこ行っちまったのかなぁ、ルイズのヤツ……。"
    testcase d_0223:
        description "chapters/3/script-ch3_3.rpy:175 ……ん？あれはシエスタじゃないか？なんだか大荷物を運んでるようだけど……。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "……ん？あれはシエスタじゃないか？なんだか大荷物を運んでるようだけど……。" timeout 60.0
        assert "……ん？あれはシエスタじゃないか？なんだか大荷物を運んでるようだけど……。"
    testcase d_0224:
        description "chapters/3/script-ch3_3.rpy:181 おーい、シエスター！"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "おーい、シエスター！" timeout 60.0
        assert "おーい、シエスター！"
    testcase d_0225:
        description "chapters/3/script-ch3_3.rpy:188 ……！？サ、サイトさんっ！！"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "……！？サ、サイトさんっ！！" timeout 60.0
        assert "……！？サ、サイトさんっ！！"
    testcase d_0226:
        description "chapters/3/script-ch3_3.rpy:194 その荷物、運ぶの大変だろ？手伝ってやろうか？"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "その荷物、運ぶの大変だろ？手伝ってやろうか？" timeout 60.0
        assert "その荷物、運ぶの大変だろ？手伝ってやろうか？"
    testcase d_0227:
        description "chapters/3/script-ch3_3.rpy:200 えっと、そのですね……。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "えっと、そのですね……。" timeout 60.0
        assert "えっと、そのですね……。"
    testcase d_0228:
        description "chapters/3/script-ch3_3.rpy:203 どうしたの？遠慮なんてしなくっていいって。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "どうしたの？遠慮なんてしなくっていいって。" timeout 60.0
        assert "どうしたの？遠慮なんてしなくっていいって。"
    testcase d_0229:
        description "chapters/3/script-ch3_3.rpy:209 いいです……。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "いいです……。" timeout 60.0
        assert "いいです……。"
    testcase d_0230:
        description "chapters/3/script-ch3_3.rpy:212 えっ、なんで？あ、ひょっとして……。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "えっ、なんで？あ、ひょっとして……。" timeout 60.0
        assert "えっ、なんで？あ、ひょっとして……。"
    testcase d_0231:
        description "chapters/3/script-ch3_3.rpy:221 俺が触ったら困る荷物だとか？"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "俺が触ったら困る荷物だとか？" timeout 60.0
        assert "俺が触ったら困る荷物だとか？"
    testcase d_0232:
        description "chapters/3/script-ch3_3.rpy:224 そ、そんなことはないですよー。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "そ、そんなことはないですよー。" timeout 60.0
        assert "そ、そんなことはないですよー。"
    testcase d_0233:
        description "chapters/3/script-ch3_3.rpy:227 それじゃあ、俺が……。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "それじゃあ、俺が……。" timeout 60.0
        assert "それじゃあ、俺が……。"
    testcase d_0234:
        description "chapters/3/script-ch3_3.rpy:235 ダ、ダメですっ！ダメですってば、いやぁーっ！？"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "ダ、ダメですっ！ダメですってば、いやぁーっ！？" timeout 60.0
        assert "ダ、ダメですっ！ダメですってば、いやぁーっ！？"
    testcase d_0235:
        description "chapters/3/script-ch3_3.rpy:241 ちょっ、ちょっとシエスタ……。ど、どうしたの？"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "ちょっ、ちょっとシエスタ……。ど、どうしたの？" timeout 60.0
        assert "ちょっ、ちょっとシエスタ……。ど、どうしたの？"
    testcase d_0236:
        description "chapters/3/script-ch3_3.rpy:244 今は黙って、わたしを信じていてください。サイトさんにとって、けっして悪いようにはしません"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "今は黙って、わたしを信じていてください。サイトさんにとって、けっして悪いようにはしませんから。" timeout 60.0
        assert "今は黙って、わたしを信じていてください。サイトさんにとって、けっして悪いようにはしませんから。"
    testcase d_0237:
        description "chapters/3/script-ch3_3.rpy:252 何か嫌われるようなことした？"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "何か嫌われるようなことした？" timeout 60.0
        assert "何か嫌われるようなことした？"
    testcase d_0238:
        description "chapters/3/script-ch3_3.rpy:258 し、してませんっ！全然してませんからっ！"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "し、してませんっ！全然してませんからっ！" timeout 60.0
        assert "し、してませんっ！全然してませんからっ！"
    testcase d_0239:
        description "chapters/3/script-ch3_3.rpy:264 じゃあ、荷物は俺が運んで……。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "じゃあ、荷物は俺が運んで……。" timeout 60.0
        assert "じゃあ、荷物は俺が運んで……。"
    testcase d_0240:
        description "chapters/3/script-ch3_3.rpy:267 だ、だからダメです！わたしが頼まれた仕事ですから……。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "だ、だからダメです！わたしが頼まれた仕事ですから……。" timeout 60.0
        assert "だ、だからダメです！わたしが頼まれた仕事ですから……。"
    testcase d_0241:
        description "chapters/3/script-ch3_3.rpy:270 サイトさんに手伝わせた、なんて知られたら、わたし、叱られてしまいます。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "サイトさんに手伝わせた、なんて知られたら、わたし、叱られてしまいます。" timeout 60.0
        assert "サイトさんに手伝わせた、なんて知られたら、わたし、叱られてしまいます。"
    testcase d_0242:
        description "chapters/3/script-ch3_3.rpy:273 そ、そうなんだ……。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "そ、そうなんだ……。" timeout 60.0
        assert "そ、そうなんだ……。"
    testcase d_0243:
        description "chapters/3/script-ch3_3.rpy:281 体を鍛えてるとか？"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "体を鍛えてるとか？" timeout 60.0
        assert "体を鍛えてるとか？"
    testcase d_0244:
        description "chapters/3/script-ch3_3.rpy:284 ええ、まあ……。メイドのお仕事は体力勝負ですから、こうやって日々ですね……。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "ええ、まあ……。メイドのお仕事は体力勝負ですから、こうやって日々ですね……。" timeout 60.0
        assert "ええ、まあ……。メイドのお仕事は体力勝負ですから、こうやって日々ですね……。"
    testcase d_0245:
        description "chapters/3/script-ch3_3.rpy:287 嘘でしょ。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "嘘でしょ。" timeout 60.0
        assert "嘘でしょ。"
    testcase d_0246:
        description "chapters/3/script-ch3_3.rpy:293 はい。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0247:
        description "chapters/3/script-ch3_3.rpy:296 何を遠慮してるか分からないけど、手伝ってあげるよ。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "何を遠慮してるか分からないけど、手伝ってあげるよ。" timeout 60.0
        assert "何を遠慮してるか分からないけど、手伝ってあげるよ。"
    testcase d_0248:
        description "chapters/3/script-ch3_3.rpy:299 あのぉ、サイトさん。お手伝いは結構ですので……。"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until "あのぉ、サイトさん。お手伝いは結構ですので……。" timeout 60.0
        assert "あのぉ、サイトさん。お手伝いは結構ですので……。"
    testcase d_0249:
        description "chapters/3/script-ch3_3.rpy:310 と、とにかくっ！これくらいの荷物、わたし１人で大丈夫ですからっ！"
        $ qa_reset_state()
        run Jump("ch3_1306")
        advance until "と、とにかくっ！これくらいの荷物、わたし１人で大丈夫ですからっ！" timeout 60.0
        assert "と、とにかくっ！これくらいの荷物、わたし１人で大丈夫ですからっ！"
    testcase d_0250:
        description "chapters/3/script-ch3_3.rpy:313 シエスタがそこまで言うのなら、俺は何もしないけど……。"
        $ qa_reset_state()
        run Jump("ch3_1306")
        advance until "シエスタがそこまで言うのなら、俺は何もしないけど……。" timeout 60.0
        assert "シエスタがそこまで言うのなら、俺は何もしないけど……。"
    testcase d_0251:
        description "chapters/3/script-ch3_3.rpy:316 それでは失礼しますね、サイトさん。"
        $ qa_reset_state()
        run Jump("ch3_1306")
        advance until "それでは失礼しますね、サイトさん。" timeout 60.0
        assert "それでは失礼しますね、サイトさん。"
    testcase d_0252:
        description "chapters/3/script-ch3_3.rpy:319 あ、うん……。"
        $ qa_reset_state()
        run Jump("ch3_1306")
        advance until "あ、うん……。" timeout 60.0
        assert "あ、うん……。"
    testcase d_0253:
        description "chapters/3/script-ch3_3.rpy:326 なんだかんだ言っても、足取りがふらついてるみたいだなぁ。……本当に、大丈夫なのかな？"
        $ qa_reset_state()
        run Jump("ch3_1306")
        advance until "なんだかんだ言っても、足取りがふらついてるみたいだなぁ。……本当に、大丈夫なのかな？" timeout 60.0
        assert "なんだかんだ言っても、足取りがふらついてるみたいだなぁ。……本当に、大丈夫なのかな？"
    testcase d_0254:
        description "chapters/3/script-ch3_3.rpy:340 （さてと、どうしよう……）"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "（さてと、どうしよう……）" timeout 60.0
        assert "（さてと、どうしよう……）"
    testcase d_0255:
        description "chapters/3/script-ch3_3.rpy:346 あらダーリン。いま１人なの？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "あらダーリン。いま１人なの？" timeout 60.0
        assert "あらダーリン。いま１人なの？"
    testcase d_0256:
        description "chapters/3/script-ch3_3.rpy:352 あ、キュルケ……。ルイズのヤツ、授業が終わったら、いなくなっちまってさ……。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "あ、キュルケ……。ルイズのヤツ、授業が終わったら、いなくなっちまってさ……。" timeout 60.0
        assert "あ、キュルケ……。ルイズのヤツ、授業が終わったら、いなくなっちまってさ……。"
    testcase d_0257:
        description "chapters/3/script-ch3_3.rpy:358 へー、そうなんだぁ。……ってことは、いまのダーリンはフリーってことよね？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "へー、そうなんだぁ。……ってことは、いまのダーリンはフリーってことよね？" timeout 60.0
        assert "へー、そうなんだぁ。……ってことは、いまのダーリンはフリーってことよね？"
    testcase d_0258:
        description "chapters/3/script-ch3_3.rpy:364 まあ、そういうことになるのかなぁ。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "まあ、そういうことになるのかなぁ。" timeout 60.0
        assert "まあ、そういうことになるのかなぁ。"
    testcase d_0259:
        description "chapters/3/script-ch3_3.rpy:370 じゃあさ、いい機会だから、あたしと一緒に……んんっ？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "じゃあさ、いい機会だから、あたしと一緒に……んんっ？" timeout 60.0
        assert "じゃあさ、いい機会だから、あたしと一緒に……んんっ？"
    testcase d_0260:
        description "chapters/3/script-ch3_3.rpy:376 どうしたんだ、キュルケ？急に俺の顔を見つめたりして……。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "どうしたんだ、キュルケ？急に俺の顔を見つめたりして……。" timeout 60.0
        assert "どうしたんだ、キュルケ？急に俺の顔を見つめたりして……。"
    testcase d_0261:
        description "chapters/3/script-ch3_3.rpy:382 ちょっと、待って。ダーリンのこと、少し占わせてもらっていい？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "ちょっと、待って。ダーリンのこと、少し占わせてもらっていい？" timeout 60.0
        assert "ちょっと、待って。ダーリンのこと、少し占わせてもらっていい？"
    testcase d_0262:
        description "chapters/3/script-ch3_3.rpy:388 あ、ああ……。それは構わないけど……。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "あ、ああ……。それは構わないけど……。" timeout 60.0
        assert "あ、ああ……。それは構わないけど……。"
    testcase d_0263:
        description "chapters/3/script-ch3_3.rpy:390 ……。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0264:
        description "chapters/3/script-ch3_3.rpy:396 ……見えた。……ねえ、サイト。あなた女難の相が出てるわよ。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "……見えた。……ねえ、サイト。あなた女難の相が出てるわよ。" timeout 60.0
        assert "……見えた。……ねえ、サイト。あなた女難の相が出てるわよ。"
    testcase d_0265:
        description "chapters/3/script-ch3_3.rpy:402 女難の相だって？そんなこと俺にあるはず……。あるな……。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "女難の相だって？そんなこと俺にあるはず……。あるな……。" timeout 60.0
        assert "女難の相だって？そんなこと俺にあるはず……。あるな……。"
    testcase d_0266:
        description "chapters/3/script-ch3_3.rpy:408 うーん、いつもよりも、もっと重症かな？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "うーん、いつもよりも、もっと重症かな？" timeout 60.0
        assert "うーん、いつもよりも、もっと重症かな？"
    testcase d_0267:
        description "chapters/3/script-ch3_3.rpy:414 え、マジで？いつもよりも重症ってどういうこと？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "え、マジで？いつもよりも重症ってどういうこと？" timeout 60.0
        assert "え、マジで？いつもよりも重症ってどういうこと？"
    testcase d_0268:
        description "chapters/3/script-ch3_3.rpy:420 あたしだって詳しいことは分からないわよ。でも、周りの女の子のこと気をつけなくっちゃ駄目な"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "あたしだって詳しいことは分からないわよ。でも、周りの女の子のこと気をつけなくっちゃ駄目なんじゃないかしら？" timeout 60.0
        assert "あたしだって詳しいことは分からないわよ。でも、周りの女の子のこと気をつけなくっちゃ駄目なんじゃないかしら？"
    testcase d_0269:
        description "chapters/3/script-ch3_3.rpy:423 きっと原因になってる子がいるはずよ？ダーリンに思い当たる節はない？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "きっと原因になってる子がいるはずよ？ダーリンに思い当たる節はない？" timeout 60.0
        assert "きっと原因になってる子がいるはずよ？ダーリンに思い当たる節はない？"
    testcase d_0270:
        description "chapters/3/script-ch3_3.rpy:429 思い当たる節かぁ……。そうだなぁ……。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "思い当たる節かぁ……。そうだなぁ……。" timeout 60.0
        assert "思い当たる節かぁ……。そうだなぁ……。"
    testcase d_0271:
        description "chapters/3/script-ch3_3.rpy:441 なんだかんだでルイズ？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "なんだかんだでルイズ？" timeout 60.0
        assert "なんだかんだでルイズ？"
    testcase d_0272:
        description "chapters/3/script-ch3_3.rpy:447 あら、ダーリンもそう思ってたのね。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "あら、ダーリンもそう思ってたのね。" timeout 60.0
        assert "あら、ダーリンもそう思ってたのね。"
    testcase d_0273:
        description "chapters/3/script-ch3_3.rpy:456 だってさぁ、いつもバカ犬って、お仕置きされてるしさ……。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "だってさぁ、いつもバカ犬って、お仕置きされてるしさ……。" timeout 60.0
        assert "だってさぁ、いつもバカ犬って、お仕置きされてるしさ……。"
    testcase d_0274:
        description "chapters/3/script-ch3_3.rpy:462 それよりもひどいって、どんなお仕置きだろ……。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "それよりもひどいって、どんなお仕置きだろ……。" timeout 60.0
        assert "それよりもひどいって、どんなお仕置きだろ……。"
    testcase d_0275:
        description "chapters/3/script-ch3_3.rpy:468 ぶるぶるぶる。なんか、怖くなってきたぞ。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "ぶるぶるぶる。なんか、怖くなってきたぞ。" timeout 60.0
        assert "ぶるぶるぶる。なんか、怖くなってきたぞ。"
    testcase d_0276:
        description "chapters/3/script-ch3_3.rpy:479 直接的にはシエスタ？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "直接的にはシエスタ？" timeout 60.0
        assert "直接的にはシエスタ？"
    testcase d_0277:
        description "chapters/3/script-ch3_3.rpy:485 あら、意外ね……。メイドがどうしたの？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "あら、意外ね……。メイドがどうしたの？" timeout 60.0
        assert "あら、意外ね……。メイドがどうしたの？"
    testcase d_0278:
        description "chapters/3/script-ch3_3.rpy:491 いや、別にシエスタが悪いとかどうとかじゃないんだけどね。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "いや、別にシエスタが悪いとかどうとかじゃないんだけどね。" timeout 60.0
        assert "いや、別にシエスタが悪いとかどうとかじゃないんだけどね。"
    testcase d_0279:
        description "chapters/3/script-ch3_3.rpy:497 たださ、ルイズとシエスタが同じ部屋にいると、なんだか俺が落ち着かないんだよ。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "たださ、ルイズとシエスタが同じ部屋にいると、なんだか俺が落ち着かないんだよ。" timeout 60.0
        assert "たださ、ルイズとシエスタが同じ部屋にいると、なんだか俺が落ち着かないんだよ。"
    testcase d_0280:
        description "chapters/3/script-ch3_3.rpy:503 そりゃあ、落ち着かないでしょうねぇ。いろんな意味で……。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "そりゃあ、落ち着かないでしょうねぇ。いろんな意味で……。" timeout 60.0
        assert "そりゃあ、落ち着かないでしょうねぇ。いろんな意味で……。"
    testcase d_0281:
        description "chapters/3/script-ch3_3.rpy:509 ん？なんか言ったか？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "ん？なんか言ったか？" timeout 60.0
        assert "ん？なんか言ったか？"
    testcase d_0282:
        description "chapters/3/script-ch3_3.rpy:515 んーん、別になんにも。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "んーん、別になんにも。" timeout 60.0
        assert "んーん、別になんにも。"
    testcase d_0283:
        description "chapters/3/script-ch3_3.rpy:526 もしかしてキュルケ？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "もしかしてキュルケ？" timeout 60.0
        assert "もしかしてキュルケ？"
    testcase d_0284:
        description "chapters/3/script-ch3_3.rpy:532 なんであたしが原因になるのよ？いくらダーリンでも、怒るわよ？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "なんであたしが原因になるのよ？いくらダーリンでも、怒るわよ？" timeout 60.0
        assert "なんであたしが原因になるのよ？いくらダーリンでも、怒るわよ？"
    testcase d_0285:
        description "chapters/3/script-ch3_3.rpy:541 冗談だよ、冗談。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "冗談だよ、冗談。" timeout 60.0
        assert "冗談だよ、冗談。"
    testcase d_0286:
        description "chapters/3/script-ch3_3.rpy:547 そういうこと言ってると、冗談にならないような女難を起こしちゃうんだから。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "そういうこと言ってると、冗談にならないような女難を起こしちゃうんだから。" timeout 60.0
        assert "そういうこと言ってると、冗談にならないような女難を起こしちゃうんだから。"
    testcase d_0287:
        description "chapters/3/script-ch3_3.rpy:553 いや、それは困る……かも。"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until "いや、それは困る……かも。" timeout 60.0
        assert "いや、それは困る……かも。"
    testcase d_0288:
        description "chapters/3/script-ch3_3.rpy:566 と・に・か・くっ！原因が誰であれ、女難には気をつけた方がいいわよ？"
        $ qa_reset_state()
        run Jump("ch3_1311")
        advance until "と・に・か・くっ！原因が誰であれ、女難には気をつけた方がいいわよ？" timeout 60.0
        assert "と・に・か・くっ！原因が誰であれ、女難には気をつけた方がいいわよ？"
    testcase d_0289:
        description "chapters/3/script-ch3_3.rpy:569 そうなのかなぁ、やっぱり？"
        $ qa_reset_state()
        run Jump("ch3_1311")
        advance until "そうなのかなぁ、やっぱり？" timeout 60.0
        assert "そうなのかなぁ、やっぱり？"
    testcase d_0290:
        description "chapters/3/script-ch3_3.rpy:575 あたしが本格的に占わなくても分かるくらいなんだから、もう相当やばいかもね。"
        $ qa_reset_state()
        run Jump("ch3_1311")
        advance until "あたしが本格的に占わなくても分かるくらいなんだから、もう相当やばいかもね。" timeout 60.0
        assert "あたしが本格的に占わなくても分かるくらいなんだから、もう相当やばいかもね。"
    testcase d_0291:
        description "chapters/3/script-ch3_3.rpy:581 ああ、気をつけるよ……。"
        $ qa_reset_state()
        run Jump("ch3_1311")
        advance until "ああ、気をつけるよ……。" timeout 60.0
        assert "ああ、気をつけるよ……。"
    testcase d_0292:
        description "chapters/3/script-ch3_3.rpy:583 （でも、どう気をつければいいんだろ）"
        $ qa_reset_state()
        run Jump("ch3_1311")
        advance until "（でも、どう気をつければいいんだろ）" timeout 60.0
        assert "（でも、どう気をつければいいんだろ）"
    testcase d_0293:
        description "chapters/3/script-ch3_3.rpy:596 中庭に出てみたものの……。ルイズの姿は見えないな。"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "中庭に出てみたものの……。ルイズの姿は見えないな。" timeout 60.0
        assert "中庭に出てみたものの……。ルイズの姿は見えないな。"
    testcase d_0294:
        description "chapters/3/script-ch3_3.rpy:599 ……ん？あそこにいるのはタバサか。"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "……ん？あそこにいるのはタバサか。" timeout 60.0
        assert "……ん？あそこにいるのはタバサか。"
    testcase d_0295:
        description "chapters/3/script-ch3_3.rpy:604 ……。"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0296:
        description "chapters/3/script-ch3_3.rpy:613 や、やあ……。"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "や、やあ……。" timeout 60.0
        assert "や、やあ……。"
    testcase d_0297:
        description "chapters/3/script-ch3_3.rpy:615 ……。"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0298:
        description "chapters/3/script-ch3_3.rpy:620 （反応ゼロか……。　って、ひるんでる場合じゃないよな）"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "（反応ゼロか……。　って、ひるんでる場合じゃないよな）" timeout 60.0
        assert "（反応ゼロか……。　って、ひるんでる場合じゃないよな）"
    testcase d_0299:
        description "chapters/3/script-ch3_3.rpy:626 もし知ってたら教えてほしいんだけど……。この辺でルイズを見かけなかった？"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "もし知ってたら教えてほしいんだけど……。この辺でルイズを見かけなかった？" timeout 60.0
        assert "もし知ってたら教えてほしいんだけど……。この辺でルイズを見かけなかった？"
    testcase d_0300:
        description "chapters/3/script-ch3_3.rpy:631 ……。"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0301:
        description "chapters/3/script-ch3_3.rpy:637 あのぉ、タバサさん？ひょっとして……。"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "あのぉ、タバサさん？ひょっとして……。" timeout 60.0
        assert "あのぉ、タバサさん？ひょっとして……。"
    testcase d_0302:
        description "chapters/3/script-ch3_3.rpy:646 ボクのこと嫌いですか？"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "ボクのこと嫌いですか？" timeout 60.0
        assert "ボクのこと嫌いですか？"
    testcase d_0303:
        description "chapters/3/script-ch3_3.rpy:651 ……。"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0304:
        description "chapters/3/script-ch3_3.rpy:665 本当にルイズ見かけてないの？"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "本当にルイズ見かけてないの？" timeout 60.0
        assert "本当にルイズ見かけてないの？"
    testcase d_0305:
        description "chapters/3/script-ch3_3.rpy:671 ……うん。"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "……うん。" timeout 60.0
        assert "……うん。"
    testcase d_0306:
        description "chapters/3/script-ch3_3.rpy:680 そ、そうなんだぁ。"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "そ、そうなんだぁ。" timeout 60.0
        assert "そ、そうなんだぁ。"
    testcase d_0307:
        description "chapters/3/script-ch3_3.rpy:691 本読むのに忙しいですか？"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "本読むのに忙しいですか？" timeout 60.0
        assert "本読むのに忙しいですか？"
    testcase d_0308:
        description "chapters/3/script-ch3_3.rpy:694 ……とっても。"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "……とっても。" timeout 60.0
        assert "……とっても。"
    testcase d_0309:
        description "chapters/3/script-ch3_3.rpy:700 なるほど、それは失礼いたしました。"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until "なるほど、それは失礼いたしました。" timeout 60.0
        assert "なるほど、それは失礼いたしました。"
    testcase d_0310:
        description "chapters/3/script-ch3_3.rpy:713 それじゃあ、本読んでるとこを邪魔しちゃ悪いから、俺行くわ。"
        $ qa_reset_state()
        run Jump("ch3_1316")
        advance until "それじゃあ、本読んでるとこを邪魔しちゃ悪いから、俺行くわ。" timeout 60.0
        assert "それじゃあ、本読んでるとこを邪魔しちゃ悪いから、俺行くわ。"
    testcase d_0311:
        description "chapters/3/script-ch3_3.rpy:716 ……ここにはルイズは来てない。"
        $ qa_reset_state()
        run Jump("ch3_1316")
        advance until "……ここにはルイズは来てない。" timeout 60.0
        assert "……ここにはルイズは来てない。"
    testcase d_0312:
        description "chapters/3/script-ch3_3.rpy:722 そ、そうか？教えてくれてサンキューな。"
        $ qa_reset_state()
        run Jump("ch3_1316")
        advance until "そ、そうか？教えてくれてサンキューな。" timeout 60.0
        assert "そ、そうか？教えてくれてサンキューな。"
    testcase d_0313:
        description "chapters/3/script-ch3_3.rpy:727 （なんか、タバサの機嫌が悪いけど、　俺、なにかタバサの気に障ることを　したっけ？）"
        $ qa_reset_state()
        run Jump("ch3_1316")
        advance until "（なんか、タバサの機嫌が悪いけど、　俺、なにかタバサの気に障ることを　したっけ？）" timeout 60.0
        assert "（なんか、タバサの機嫌が悪いけど、　俺、なにかタバサの気に障ることを　したっけ？）"
    testcase d_0314:
        description "chapters/3/script-ch3_3.rpy:741 ここに戻って……。きてないか、やっぱり。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "ここに戻って……。きてないか、やっぱり。" timeout 60.0
        assert "ここに戻って……。きてないか、やっぱり。"
    testcase d_0315:
        description "chapters/3/script-ch3_3.rpy:747 あっ、平賀くん！"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "あっ、平賀くん！" timeout 60.0
        assert "あっ、平賀くん！"
    testcase d_0316:
        description "chapters/3/script-ch3_3.rpy:756 ごめんな春奈。寝てたところ、起こしちまったみたいで。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "ごめんな春奈。寝てたところ、起こしちまったみたいで。" timeout 60.0
        assert "ごめんな春奈。寝てたところ、起こしちまったみたいで。"
    testcase d_0317:
        description "chapters/3/script-ch3_3.rpy:762 ううん、そんなことないよ。そろそろ寝なくても大丈夫かなって思うし。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "ううん、そんなことないよ。そろそろ寝なくても大丈夫かなって思うし。" timeout 60.0
        assert "ううん、そんなことないよ。そろそろ寝なくても大丈夫かなって思うし。"
    testcase d_0318:
        description "chapters/3/script-ch3_3.rpy:768 ダメだぞ。治るまでちゃんと寝てなきゃ。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "ダメだぞ。治るまでちゃんと寝てなきゃ。" timeout 60.0
        assert "ダメだぞ。治るまでちゃんと寝てなきゃ。"
    testcase d_0319:
        description "chapters/3/script-ch3_3.rpy:780 こっちの世界じゃ、病院行って、薬飲んでおしまいってわけにはいかないんだから。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "こっちの世界じゃ、病院行って、薬飲んでおしまいってわけにはいかないんだから。" timeout 60.0
        assert "こっちの世界じゃ、病院行って、薬飲んでおしまいってわけにはいかないんだから。"
    testcase d_0320:
        description "chapters/3/script-ch3_3.rpy:789 前に決闘で、大怪我したことがあるんだよ。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "前に決闘で、大怪我したことがあるんだよ。" timeout 60.0
        assert "前に決闘で、大怪我したことがあるんだよ。"
    testcase d_0321:
        description "chapters/3/script-ch3_3.rpy:795 えっ、平賀くんって決闘なんてするタイプの人だったんだ……。ちょっと、びっくり……。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "えっ、平賀くんって決闘なんてするタイプの人だったんだ……。ちょっと、びっくり……。" timeout 60.0
        assert "えっ、平賀くんって決闘なんてするタイプの人だったんだ……。ちょっと、びっくり……。"
    testcase d_0322:
        description "chapters/3/script-ch3_3.rpy:801 まぁ、相手は名誉のために伏せておくけど、決闘に勝つには勝ったんだけどさぁ、おもいっきりダ"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "まぁ、相手は名誉のために伏せておくけど、決闘に勝つには勝ったんだけどさぁ、おもいっきりダメージもらっちゃってね。" timeout 60.0
        assert "まぁ、相手は名誉のために伏せておくけど、決闘に勝つには勝ったんだけどさぁ、おもいっきりダメージもらっちゃってね。"
    testcase d_0323:
        description "chapters/3/script-ch3_3.rpy:804 そのときルイズに、治癒の魔法をかけるための秘薬を買ってもらって、すっげぇ迷惑かけちまって"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "そのときルイズに、治癒の魔法をかけるための秘薬を買ってもらって、すっげぇ迷惑かけちまってるんだよ。" timeout 60.0
        assert "そのときルイズに、治癒の魔法をかけるための秘薬を買ってもらって、すっげぇ迷惑かけちまってるんだよ。"
    testcase d_0324:
        description "chapters/3/script-ch3_3.rpy:810 その秘薬ってのが、また、すっごく高い代物だったらしくて……。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "その秘薬ってのが、また、すっごく高い代物だったらしくて……。" timeout 60.0
        assert "その秘薬ってのが、また、すっごく高い代物だったらしくて……。"
    testcase d_0325:
        description "chapters/3/script-ch3_3.rpy:812 ……。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0326:
        description "chapters/3/script-ch3_3.rpy:818 ん？どうしたんだ、春奈？"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "ん？どうしたんだ、春奈？" timeout 60.0
        assert "ん？どうしたんだ、春奈？"
    testcase d_0327:
        description "chapters/3/script-ch3_3.rpy:821 ……ううん、なんでもないの。なんでもないんだけど……。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "……ううん、なんでもないの。なんでもないんだけど……。" timeout 60.0
        assert "……ううん、なんでもないの。なんでもないんだけど……。"
    testcase d_0328:
        description "chapters/3/script-ch3_3.rpy:827 ひょっとして……。俺になんか言いたいこととかあったりする？"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "ひょっとして……。俺になんか言いたいこととかあったりする？" timeout 60.0
        assert "ひょっとして……。俺になんか言いたいこととかあったりする？"
    testcase d_0329:
        description "chapters/3/script-ch3_3.rpy:830 ......いい。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "......いい。" timeout 60.0
        assert "......いい。"
    testcase d_0330:
        description "chapters/3/script-ch3_3.rpy:832 （何か言いたげな様子なんだけど、　どうしたもんかなぁ？）"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "（何か言いたげな様子なんだけど、　どうしたもんかなぁ？）" timeout 60.0
        assert "（何か言いたげな様子なんだけど、　どうしたもんかなぁ？）"
    testcase d_0331:
        description "chapters/3/script-ch3_3.rpy:838 なぁ、春奈……。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "なぁ、春奈……。" timeout 60.0
        assert "なぁ、春奈……。"
    testcase d_0332:
        description "chapters/3/script-ch3_3.rpy:849 俺に遠慮とかすんなよな。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "俺に遠慮とかすんなよな。" timeout 60.0
        assert "俺に遠慮とかすんなよな。"
    testcase d_0333:
        description "chapters/3/script-ch3_3.rpy:854 ……。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0334:
        description "chapters/3/script-ch3_3.rpy:860 おまえと俺は、同じ世界の人間なんだし。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "おまえと俺は、同じ世界の人間なんだし。" timeout 60.0
        assert "おまえと俺は、同じ世界の人間なんだし。"
    testcase d_0335:
        description "chapters/3/script-ch3_3.rpy:865 ……。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0336:
        description "chapters/3/script-ch3_3.rpy:875 今はゆっくり休まなきゃダメだぞ。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "今はゆっくり休まなきゃダメだぞ。" timeout 60.0
        assert "今はゆっくり休まなきゃダメだぞ。"
    testcase d_0337:
        description "chapters/3/script-ch3_3.rpy:877 ……。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0338:
        description "chapters/3/script-ch3_3.rpy:880 こんな病気ひとつ治すのもひと苦労な世界だ。ここじゃ、体が大事な財産なんだから。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "こんな病気ひとつ治すのもひと苦労な世界だ。ここじゃ、体が大事な財産なんだから。" timeout 60.0
        assert "こんな病気ひとつ治すのもひと苦労な世界だ。ここじゃ、体が大事な財産なんだから。"
    testcase d_0339:
        description "chapters/3/script-ch3_3.rpy:882 ……。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0340:
        description "chapters/3/script-ch3_3.rpy:892 言いたいことがあるなら言えって。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "言いたいことがあるなら言えって。" timeout 60.0
        assert "言いたいことがあるなら言えって。"
    testcase d_0341:
        description "chapters/3/script-ch3_3.rpy:894 ……。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0342:
        description "chapters/3/script-ch3_3.rpy:903 言いたいことを自分だけでかかえてるなんて、それだけでもストレスになって体によくないんだぜ"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "言いたいことを自分だけでかかえてるなんて、それだけでもストレスになって体によくないんだぜ？" timeout 60.0
        assert "言いたいことを自分だけでかかえてるなんて、それだけでもストレスになって体によくないんだぜ？"
    testcase d_0343:
        description "chapters/3/script-ch3_3.rpy:905 ……。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0344:
        description "chapters/3/script-ch3_3.rpy:918 私、寝る……。"
        $ qa_reset_state()
        run Jump("ch3_1321")
        advance until "私、寝る……。" timeout 60.0
        assert "私、寝る……。"
    testcase d_0345:
        description "chapters/3/script-ch3_3.rpy:921 ……あ、そっか？それじゃ、またあとでな。"
        $ qa_reset_state()
        run Jump("ch3_1321")
        advance until "……あ、そっか？それじゃ、またあとでな。" timeout 60.0
        assert "……あ、そっか？それじゃ、またあとでな。"
    testcase d_0346:
        description "chapters/3/script-ch3_4.rpy:15 ハルナさーん、失礼しますねー。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "ハルナさーん、失礼しますねー。" timeout 60.0
        assert "ハルナさーん、失礼しますねー。"
    testcase d_0347:
        description "chapters/3/script-ch3_4.rpy:22 シエスタさん……。その荷物って一体……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "シエスタさん……。その荷物って一体……。" timeout 60.0
        assert "シエスタさん……。その荷物って一体……。"
    testcase d_0348:
        description "chapters/3/script-ch3_4.rpy:25 体のお加減はいかがですか？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "体のお加減はいかがですか？" timeout 60.0
        assert "体のお加減はいかがですか？"
    testcase d_0349:
        description "chapters/3/script-ch3_4.rpy:28 ええ、なんとか……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "ええ、なんとか……。" timeout 60.0
        assert "ええ、なんとか……。"
    testcase d_0350:
        description "chapters/3/script-ch3_4.rpy:31 ……でも、まだ顔色がよくないみたいですね。ひょっとして、風邪なんでしょうか？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "……でも、まだ顔色がよくないみたいですね。ひょっとして、風邪なんでしょうか？" timeout 60.0
        assert "……でも、まだ顔色がよくないみたいですね。ひょっとして、風邪なんでしょうか？"
    testcase d_0351:
        description "chapters/3/script-ch3_4.rpy:34 たぶん、そんな感じ……かな？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "たぶん、そんな感じ……かな？" timeout 60.0
        assert "たぶん、そんな感じ……かな？"
    testcase d_0352:
        description "chapters/3/script-ch3_4.rpy:37 ......。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0353:
        description "chapters/3/script-ch3_4.rpy:40 ......。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0354:
        description "chapters/3/script-ch3_4.rpy:43 わたしハルナさんのために色々とご用意してきたんですよ。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "わたしハルナさんのために色々とご用意してきたんですよ。" timeout 60.0
        assert "わたしハルナさんのために色々とご用意してきたんですよ。"
    testcase d_0355:
        description "chapters/3/script-ch3_4.rpy:46 えっ……？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "えっ……？" timeout 60.0
        assert "えっ……？"
    testcase d_0356:
        description "chapters/3/script-ch3_4.rpy:52 まずは、この厚手の布団をハルナさんにかけますね。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "まずは、この厚手の布団をハルナさんにかけますね。" timeout 60.0
        assert "まずは、この厚手の布団をハルナさんにかけますね。"
    testcase d_0357:
        description "chapters/3/script-ch3_4.rpy:58 あっ、そんなことされたら……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "あっ、そんなことされたら……。" timeout 60.0
        assert "あっ、そんなことされたら……。"
    testcase d_0358:
        description "chapters/3/script-ch3_4.rpy:64 風邪は汗をかくのがいいって言いますよ。これは親切です。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "風邪は汗をかくのがいいって言いますよ。これは親切です。" timeout 60.0
        assert "風邪は汗をかくのがいいって言いますよ。これは親切です。"
    testcase d_0359:
        description "chapters/3/script-ch3_4.rpy:67 あ、そうですね。ちょ、ちょーどいい加減かなー、なぁんて。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "あ、そうですね。ちょ、ちょーどいい加減かなー、なぁんて。" timeout 60.0
        assert "あ、そうですね。ちょ、ちょーどいい加減かなー、なぁんて。"
    testcase d_0360:
        description "chapters/3/script-ch3_4.rpy:70 良かったです。体を温めていただこうかと思って、すごく熱い料理も用意しましたよ！"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "良かったです。体を温めていただこうかと思って、すごく熱い料理も用意しましたよ！" timeout 60.0
        assert "良かったです。体を温めていただこうかと思って、すごく熱い料理も用意しましたよ！"
    testcase d_0361:
        description "chapters/3/script-ch3_4.rpy:73 あの、今はちょっと食欲がなくて……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "あの、今はちょっと食欲がなくて……。" timeout 60.0
        assert "あの、今はちょっと食欲がなくて……。"
    testcase d_0362:
        description "chapters/3/script-ch3_4.rpy:78 ダメですよ、ハルナさん。風邪のときだからこそ食べないとー。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "ダメですよ、ハルナさん。風邪のときだからこそ食べないとー。" timeout 60.0
        assert "ダメですよ、ハルナさん。風邪のときだからこそ食べないとー。"
    testcase d_0363:
        description "chapters/3/script-ch3_4.rpy:83 ちゃんと栄養を取らないといつまでたっても風邪は治りませんからねー。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "ちゃんと栄養を取らないといつまでたっても風邪は治りませんからねー。" timeout 60.0
        assert "ちゃんと栄養を取らないといつまでたっても風邪は治りませんからねー。"
    testcase d_0364:
        description "chapters/3/script-ch3_4.rpy:86 ひょっとして……。意地でも食べさせる気だったりします？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "ひょっとして……。意地でも食べさせる気だったりします？" timeout 60.0
        assert "ひょっとして……。意地でも食べさせる気だったりします？"
    testcase d_0365:
        description "chapters/3/script-ch3_4.rpy:89 意地でもだなんて、そんな……。ハルナさんに食べていただきたくて、心を込めてご用意した料理"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "意地でもだなんて、そんな……。ハルナさんに食べていただきたくて、心を込めてご用意した料理ですし。" timeout 60.0
        assert "意地でもだなんて、そんな……。ハルナさんに食べていただきたくて、心を込めてご用意した料理ですし。"
    testcase d_0366:
        description "chapters/3/script-ch3_4.rpy:94 もし、病気が治ってるのでしたら、食べる必要はないかもしれないなーとか、思いますけど……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "もし、病気が治ってるのでしたら、食べる必要はないかもしれないなーとか、思いますけど……。" timeout 60.0
        assert "もし、病気が治ってるのでしたら、食べる必要はないかもしれないなーとか、思いますけど……。"
    testcase d_0367:
        description "chapters/3/script-ch3_4.rpy:97 ......。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0368:
        description "chapters/3/script-ch3_4.rpy:102 （この人、私が病気じゃないこと白状させようとしてるのね……）"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "（この人、私が病気じゃないこと白状させようとしてるのね……）" timeout 60.0
        assert "（この人、私が病気じゃないこと白状させようとしてるのね……）"
    testcase d_0369:
        description "chapters/3/script-ch3_4.rpy:105 （私が平賀くんに看病されてるのが気に入らないんでしょーけど、こっちだってそうはいかないん"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "（私が平賀くんに看病されてるのが気に入らないんでしょーけど、こっちだってそうはいかないんだから……）" timeout 60.0
        assert "（私が平賀くんに看病されてるのが気に入らないんでしょーけど、こっちだってそうはいかないんだから……）"
    testcase d_0370:
        description "chapters/3/script-ch3_4.rpy:108 ……負けないんだから。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "……負けないんだから。" timeout 60.0
        assert "……負けないんだから。"
    testcase d_0371:
        description "chapters/3/script-ch3_4.rpy:111 はい？今なにかおっしゃいましたかー？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "はい？今なにかおっしゃいましたかー？" timeout 60.0
        assert "はい？今なにかおっしゃいましたかー？"
    testcase d_0372:
        description "chapters/3/script-ch3_4.rpy:114 いーえ、なんにもー。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "いーえ、なんにもー。" timeout 60.0
        assert "いーえ、なんにもー。"
    testcase d_0373:
        description "chapters/3/script-ch3_4.rpy:117 さー、用意ができました。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "さー、用意ができました。" timeout 60.0
        assert "さー、用意ができました。"
    testcase d_0374:
        description "chapters/3/script-ch3_4.rpy:120 まあ、とっても熱そうな……。まるでグラグラと煮えてるみたい。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "まあ、とっても熱そうな……。まるでグラグラと煮えてるみたい。" timeout 60.0
        assert "まあ、とっても熱そうな……。まるでグラグラと煮えてるみたい。"
    testcase d_0375:
        description "chapters/3/script-ch3_4.rpy:123 いくらなんでも、これじゃあ熱すぎて食べるのは無理かも……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "いくらなんでも、これじゃあ熱すぎて食べるのは無理かも……。" timeout 60.0
        assert "いくらなんでも、これじゃあ熱すぎて食べるのは無理かも……。"
    testcase d_0376:
        description "chapters/3/script-ch3_4.rpy:126 いえいえ、病気の方はこれくらいは食べないと……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "いえいえ、病気の方はこれくらいは食べないと……。" timeout 60.0
        assert "いえいえ、病気の方はこれくらいは食べないと……。"
    testcase d_0377:
        description "chapters/3/script-ch3_4.rpy:131 そうそう、薪も用意しましたから、後で暖炉も焚きますね。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "そうそう、薪も用意しましたから、後で暖炉も焚きますね。" timeout 60.0
        assert "そうそう、薪も用意しましたから、後で暖炉も焚きますね。"
    testcase d_0378:
        description "chapters/3/script-ch3_4.rpy:134 え……！！"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "え……！！" timeout 60.0
        assert "え……！！"
    testcase d_0379:
        description "chapters/3/script-ch3_4.rpy:139 ウフ、ウフフフフ……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "ウフ、ウフフフフ……。" timeout 60.0
        assert "ウフ、ウフフフフ……。"
    testcase d_0380:
        description "chapters/3/script-ch3_4.rpy:142 フフ、フフフフフ……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "フフ、フフフフフ……。" timeout 60.0
        assert "フフ、フフフフフ……。"
    testcase d_0381:
        description "chapters/3/script-ch3_4.rpy:153 ルイズのヤツ、いったい、どこに行っちまったんだろう……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "ルイズのヤツ、いったい、どこに行っちまったんだろう……。" timeout 60.0
        assert "ルイズのヤツ、いったい、どこに行っちまったんだろう……。"
    testcase d_0382:
        description "chapters/3/script-ch3_4.rpy:160 う、うわっぷ！？な、なんだ、いったい！？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "う、うわっぷ！？な、なんだ、いったい！？" timeout 60.0
        assert "う、うわっぷ！？な、なんだ、いったい！？"
    testcase d_0383:
        description "chapters/3/script-ch3_4.rpy:163 尋常じゃないぞ、この部屋の暑さはっ！？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "尋常じゃないぞ、この部屋の暑さはっ！？" timeout 60.0
        assert "尋常じゃないぞ、この部屋の暑さはっ！？"
    testcase d_0384:
        description "chapters/3/script-ch3_4.rpy:169 ウフフ、ウフフフフ……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "ウフフ、ウフフフフ……。" timeout 60.0
        assert "ウフフ、ウフフフフ……。"
    testcase d_0385:
        description "chapters/3/script-ch3_4.rpy:172 フフフ、フフフフフ……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "フフフ、フフフフフ……。" timeout 60.0
        assert "フフフ、フフフフフ……。"
    testcase d_0386:
        description "chapters/3/script-ch3_4.rpy:177 な、なにやってんだ？こんな暑さの中、２人で微笑みあってるし。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "な、なにやってんだ？こんな暑さの中、２人で微笑みあってるし。" timeout 60.0
        assert "な、なにやってんだ？こんな暑さの中、２人で微笑みあってるし。"
    testcase d_0387:
        description "chapters/3/script-ch3_4.rpy:182 え～っと……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "え～っと……。" timeout 60.0
        assert "え～っと……。"
    testcase d_0388:
        description "chapters/3/script-ch3_4.rpy:191 大丈夫か、春奈？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "大丈夫か、春奈？" timeout 60.0
        assert "大丈夫か、春奈？"
    testcase d_0389:
        description "chapters/3/script-ch3_4.rpy:196 あっ、平賀くん……。私なら、大丈夫だよ……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "あっ、平賀くん……。私なら、大丈夫だよ……。" timeout 60.0
        assert "あっ、平賀くん……。私なら、大丈夫だよ……。"
    testcase d_0390:
        description "chapters/3/script-ch3_4.rpy:203 いやいやいや、なに言ってんの？ちっとも大丈夫な状況には見えないって！"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "いやいやいや、なに言ってんの？ちっとも大丈夫な状況には見えないって！" timeout 60.0
        assert "いやいやいや、なに言ってんの？ちっとも大丈夫な状況には見えないって！"
    testcase d_0391:
        description "chapters/3/script-ch3_4.rpy:208 こんなに汗かいちゃってるのに、何枚布団かけてんだよ？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "こんなに汗かいちゃってるのに、何枚布団かけてんだよ？" timeout 60.0
        assert "こんなに汗かいちゃってるのに、何枚布団かけてんだよ？"
    testcase d_0392:
        description "chapters/3/script-ch3_4.rpy:213 そ、それは……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "そ、それは……。" timeout 60.0
        assert "そ、それは……。"
    testcase d_0393:
        description "chapters/3/script-ch3_4.rpy:218 それは？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "それは？" timeout 60.0
        assert "それは？"
    testcase d_0394:
        description "chapters/3/script-ch3_4.rpy:223 なんでもない……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "なんでもない……。" timeout 60.0
        assert "なんでもない……。"
    testcase d_0395:
        description "chapters/3/script-ch3_4.rpy:228 だからさ、こんな状況で、なんでもないってことはないだろ？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "だからさ、こんな状況で、なんでもないってことはないだろ？" timeout 60.0
        assert "だからさ、こんな状況で、なんでもないってことはないだろ？"
    testcase d_0396:
        description "chapters/3/script-ch3_4.rpy:237 シエスタ、大丈夫？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "シエスタ、大丈夫？" timeout 60.0
        assert "シエスタ、大丈夫？"
    testcase d_0397:
        description "chapters/3/script-ch3_4.rpy:242 あ、サイトさんだぁ……。ウフフフフ……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "あ、サイトさんだぁ……。ウフフフフ……。" timeout 60.0
        assert "あ、サイトさんだぁ……。ウフフフフ……。"
    testcase d_0398:
        description "chapters/3/script-ch3_4.rpy:249 いや、サイトさんじゃなくてさ。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "いや、サイトさんじゃなくてさ。" timeout 60.0
        assert "いや、サイトさんじゃなくてさ。"
    testcase d_0399:
        description "chapters/3/script-ch3_4.rpy:254 はいー。大丈夫ですよー。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "はいー。大丈夫ですよー。" timeout 60.0
        assert "はいー。大丈夫ですよー。"
    testcase d_0400:
        description "chapters/3/script-ch3_4.rpy:259 とても大丈夫そうには見えない……。それより、２人してなにやってんの？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "とても大丈夫そうには見えない……。それより、２人してなにやってんの？" timeout 60.0
        assert "とても大丈夫そうには見えない……。それより、２人してなにやってんの？"
    testcase d_0401:
        description "chapters/3/script-ch3_4.rpy:264 あ、あのですね……。ちょっと部屋を暖めてたら……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "あ、あのですね……。ちょっと部屋を暖めてたら……。" timeout 60.0
        assert "あ、あのですね……。ちょっと部屋を暖めてたら……。"
    testcase d_0402:
        description "chapters/3/script-ch3_4.rpy:269 暖めるって、なんで？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "暖めるって、なんで？" timeout 60.0
        assert "暖めるって、なんで？"
    testcase d_0403:
        description "chapters/3/script-ch3_4.rpy:272 それはなんというか……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "それはなんというか……。" timeout 60.0
        assert "それはなんというか……。"
    testcase d_0404:
        description "chapters/3/script-ch3_4.rpy:277 なんというか？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "なんというか？" timeout 60.0
        assert "なんというか？"
    testcase d_0405:
        description "chapters/3/script-ch3_4.rpy:280 ウフフフフ……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "ウフフフフ……。" timeout 60.0
        assert "ウフフフフ……。"
    testcase d_0406:
        description "chapters/3/script-ch3_4.rpy:285 いや、ウフフじゃなくてー。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "いや、ウフフじゃなくてー。" timeout 60.0
        assert "いや、ウフフじゃなくてー。"
    testcase d_0407:
        description "chapters/3/script-ch3_4.rpy:294 ……ルイズは！？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "……ルイズは！？" timeout 60.0
        assert "……ルイズは！？"
    testcase d_0408:
        description "chapters/3/script-ch3_4.rpy:300 ミス・ヴァリエールでしたら、ここにはいません。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "ミス・ヴァリエールでしたら、ここにはいません。" timeout 60.0
        assert "ミス・ヴァリエールでしたら、ここにはいません。"
    testcase d_0409:
        description "chapters/3/script-ch3_4.rpy:303 うん、私達２人だけ……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "うん、私達２人だけ……。" timeout 60.0
        assert "うん、私達２人だけ……。"
    testcase d_0410:
        description "chapters/3/script-ch3_4.rpy:308 そっか……。で、２人でなにしてんの？こんなに部屋を暑くしちゃってさ。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "そっか……。で、２人でなにしてんの？こんなに部屋を暑くしちゃってさ。" timeout 60.0
        assert "そっか……。で、２人でなにしてんの？こんなに部屋を暑くしちゃってさ。"
    testcase d_0411:
        description "chapters/3/script-ch3_4.rpy:313 ......。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0412:
        description "chapters/3/script-ch3_4.rpy:316 ......。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0413:
        description "chapters/3/script-ch3_4.rpy:321 ウフフ、ウフフフフ……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "ウフフ、ウフフフフ……。" timeout 60.0
        assert "ウフフ、ウフフフフ……。"
    testcase d_0414:
        description "chapters/3/script-ch3_4.rpy:326 フフフ、フフフフフ……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "フフフ、フフフフフ……。" timeout 60.0
        assert "フフフ、フフフフフ……。"
    testcase d_0415:
        description "chapters/3/script-ch3_4.rpy:331 って、何がなんだか分からないし……。"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until "って、何がなんだか分からないし……。" timeout 60.0
        assert "って、何がなんだか分からないし……。"
    testcase d_0416:
        description "chapters/3/script-ch3_4.rpy:340 一体何がどうなってるんだ？"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "一体何がどうなってるんだ？" timeout 60.0
        assert "一体何がどうなってるんだ？"
    testcase d_0417:
        description "chapters/3/script-ch3_4.rpy:345 うわぁ、さすがに暑くなってるわねぇ～。あっ、サイト……。"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "うわぁ、さすがに暑くなってるわねぇ～。あっ、サイト……。" timeout 60.0
        assert "うわぁ、さすがに暑くなってるわねぇ～。あっ、サイト……。"
    testcase d_0418:
        description "chapters/3/script-ch3_4.rpy:350 おい、ルイズ。いま俺の顔見て、まずいって顔したろ？"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "おい、ルイズ。いま俺の顔見て、まずいって顔したろ？" timeout 60.0
        assert "おい、ルイズ。いま俺の顔見て、まずいって顔したろ？"
    testcase d_0419:
        description "chapters/3/script-ch3_4.rpy:355 え？なんのこと？"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "え？なんのこと？" timeout 60.0
        assert "え？なんのこと？"
    testcase d_0420:
        description "chapters/3/script-ch3_4.rpy:360 この部屋の暑さをそんなに驚いちゃいないみたいだしな。"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "この部屋の暑さをそんなに驚いちゃいないみたいだしな。" timeout 60.0
        assert "この部屋の暑さをそんなに驚いちゃいないみたいだしな。"
    testcase d_0421:
        description "chapters/3/script-ch3_4.rpy:365 そ、そんなの気のせいじゃない？"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "そ、そんなの気のせいじゃない？" timeout 60.0
        assert "そ、そんなの気のせいじゃない？"
    testcase d_0422:
        description "chapters/3/script-ch3_4.rpy:370 というか、自分の部屋がこんな有様になってんだから、少しは驚けよ……。"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "というか、自分の部屋がこんな有様になってんだから、少しは驚けよ……。" timeout 60.0
        assert "というか、自分の部屋がこんな有様になってんだから、少しは驚けよ……。"
    testcase d_0423:
        description "chapters/3/script-ch3_4.rpy:375 ……。わー、シエスタだいじょうぶー？どーしてこんなことにー！"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "……。わー、シエスタだいじょうぶー？どーしてこんなことにー！" timeout 60.0
        assert "……。わー、シエスタだいじょうぶー？どーしてこんなことにー！"
    testcase d_0424:
        description "chapters/3/script-ch3_4.rpy:379 （わざとらしいなぁ……）"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "（わざとらしいなぁ……）" timeout 60.0
        assert "（わざとらしいなぁ……）"
    testcase d_0425:
        description "chapters/3/script-ch3_4.rpy:384 ミ、ミス・ヴァリエール……。わたくし、もうダメです。"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "ミ、ミス・ヴァリエール……。わたくし、もうダメです。" timeout 60.0
        assert "ミ、ミス・ヴァリエール……。わたくし、もうダメです。"
    testcase d_0426:
        description "chapters/3/script-ch3_4.rpy:389 ちょ、ちょっとシエスタっ！？"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "ちょ、ちょっとシエスタっ！？" timeout 60.0
        assert "ちょ、ちょっとシエスタっ！？"
    testcase d_0427:
        description "chapters/3/script-ch3_4.rpy:392 あとはお任せいたし……ま……。……はうっ！？"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "あとはお任せいたし……ま……。……はうっ！？" timeout 60.0
        assert "あとはお任せいたし……ま……。……はうっ！？"
    testcase d_0428:
        description "chapters/3/script-ch3_4.rpy:400 わぁーっ、シエスターっ！？"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "わぁーっ、シエスターっ！？" timeout 60.0
        assert "わぁーっ、シエスターっ！？"
    testcase d_0429:
        description "chapters/3/script-ch3_4.rpy:405 ちょっとしっかりして、シエスタっ！シエスタったらぁ！？"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "ちょっとしっかりして、シエスタっ！シエスタったらぁ！？" timeout 60.0
        assert "ちょっとしっかりして、シエスタっ！シエスタったらぁ！？"
    testcase d_0430:
        description "chapters/3/script-ch3_4.rpy:412 ………。……。……。"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "………。……。……。" timeout 60.0
        assert "………。……。……。"
    testcase d_0431:
        description "chapters/3/script-ch3_4.rpy:419 ……す、すみません。わたくし、本気で意識が飛んでしまって……。"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "……す、すみません。わたくし、本気で意識が飛んでしまって……。" timeout 60.0
        assert "……す、すみません。わたくし、本気で意識が飛んでしまって……。"
    testcase d_0432:
        description "chapters/3/script-ch3_4.rpy:424 あっ、大丈夫なのね。良かったぁ……。"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "あっ、大丈夫なのね。良かったぁ……。" timeout 60.0
        assert "あっ、大丈夫なのね。良かったぁ……。"
    testcase d_0433:
        description "chapters/3/script-ch3_4.rpy:429 なあ、ルイズ……。"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "なあ、ルイズ……。" timeout 60.0
        assert "なあ、ルイズ……。"
    testcase d_0434:
        description "chapters/3/script-ch3_4.rpy:434 な、なによっ……。"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "な、なによっ……。" timeout 60.0
        assert "な、なによっ……。"
    testcase d_0435:
        description "chapters/3/script-ch3_4.rpy:437 それから、シエスタ……。"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "それから、シエスタ……。" timeout 60.0
        assert "それから、シエスタ……。"
    testcase d_0436:
        description "chapters/3/script-ch3_4.rpy:442 は、はいっ！"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "は、はいっ！" timeout 60.0
        assert "は、はいっ！"
    testcase d_0437:
        description "chapters/3/script-ch3_4.rpy:445 ２人とも、いったい何をしたんだ？"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "２人とも、いったい何をしたんだ？" timeout 60.0
        assert "２人とも、いったい何をしたんだ？"
    testcase d_0438:
        description "chapters/3/script-ch3_4.rpy:450 わたしは別に……。"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "わたしは別に……。" timeout 60.0
        assert "わたしは別に……。"
    testcase d_0439:
        description "chapters/3/script-ch3_4.rpy:453 別にってことないだろ？シエスタと２人して、馬鹿みたいに部屋を暑くして、なに考えてんだ！"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "別にってことないだろ？シエスタと２人して、馬鹿みたいに部屋を暑くして、なに考えてんだ！" timeout 60.0
        assert "別にってことないだろ？シエスタと２人して、馬鹿みたいに部屋を暑くして、なに考えてんだ！"
    testcase d_0440:
        description "chapters/3/script-ch3_4.rpy:458 春奈は病気なんだぞ？病気じゃなくたって、こんなことされれば、体がぶっ壊れちまうだろ？"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "春奈は病気なんだぞ？病気じゃなくたって、こんなことされれば、体がぶっ壊れちまうだろ？" timeout 60.0
        assert "春奈は病気なんだぞ？病気じゃなくたって、こんなことされれば、体がぶっ壊れちまうだろ？"
    testcase d_0441:
        description "chapters/3/script-ch3_4.rpy:460 （しかし、誰が騒ぎの原因なんだ？）"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until "（しかし、誰が騒ぎの原因なんだ？）" timeout 60.0
        assert "（しかし、誰が騒ぎの原因なんだ？）"
    testcase d_0442:
        description "chapters/3/script-ch3_5.rpy:20 ルイズが言い出したことなんだろ？"
        $ qa_reset_state()
        run Jump("ch3_5_169")
        advance until "ルイズが言い出したことなんだろ？" timeout 60.0
        assert "ルイズが言い出したことなんだろ？"
    testcase d_0443:
        description "chapters/3/script-ch3_5.rpy:25 ......。"
        $ qa_reset_state()
        run Jump("ch3_5_169")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0444:
        description "chapters/3/script-ch3_5.rpy:28 なんで黙ってるんだよ？やっぱりそうなのか？"
        $ qa_reset_state()
        run Jump("ch3_5_169")
        advance until "なんで黙ってるんだよ？やっぱりそうなのか？" timeout 60.0
        assert "なんで黙ってるんだよ？やっぱりそうなのか？"
    testcase d_0445:
        description "chapters/3/script-ch3_5.rpy:33 ......。"
        $ qa_reset_state()
        run Jump("ch3_5_169")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0446:
        description "chapters/3/script-ch3_5.rpy:41 ちっ、違いますサイトさん！これはわたしが言いだしたことで……。"
        $ qa_reset_state()
        run Jump("ch3_5_169")
        advance until "ちっ、違いますサイトさん！これはわたしが言いだしたことで……。" timeout 60.0
        assert "ちっ、違いますサイトさん！これはわたしが言いだしたことで……。"
    testcase d_0447:
        description "chapters/3/script-ch3_5.rpy:44 悪いけど、シエスタは黙っててくれないか！"
        $ qa_reset_state()
        run Jump("ch3_5_169")
        advance until "悪いけど、シエスタは黙っててくれないか！" timeout 60.0
        assert "悪いけど、シエスタは黙っててくれないか！"
    testcase d_0448:
        description "chapters/3/script-ch3_5.rpy:57 いつものシエスタらしくないぞ。"
        $ qa_reset_state()
        run Jump("ch3_5_170")
        advance until "いつものシエスタらしくないぞ。" timeout 60.0
        assert "いつものシエスタらしくないぞ。"
    testcase d_0449:
        description "chapters/3/script-ch3_5.rpy:62 ごめんなさい……。"
        $ qa_reset_state()
        run Jump("ch3_5_170")
        advance until "ごめんなさい……。" timeout 60.0
        assert "ごめんなさい……。"
    testcase d_0450:
        description "chapters/3/script-ch3_5.rpy:67 シエスタがこんなことするなんて……。俺、がっかりだな。"
        $ qa_reset_state()
        run Jump("ch3_5_170")
        advance until "シエスタがこんなことするなんて……。俺、がっかりだな。" timeout 60.0
        assert "シエスタがこんなことするなんて……。俺、がっかりだな。"
    testcase d_0451:
        description "chapters/3/script-ch3_5.rpy:72 ガーン！？"
        $ qa_reset_state()
        run Jump("ch3_5_170")
        advance until "ガーン！？" timeout 60.0
        assert "ガーン！？"
    testcase d_0452:
        description "chapters/3/script-ch3_5.rpy:79 サイト！それは言いすぎだって！"
        $ qa_reset_state()
        run Jump("ch3_5_170")
        advance until "サイト！それは言いすぎだって！" timeout 60.0
        assert "サイト！それは言いすぎだって！"
    testcase d_0453:
        description "chapters/3/script-ch3_5.rpy:84 俺はそうは思わないね。"
        $ qa_reset_state()
        run Jump("ch3_5_170")
        advance until "俺はそうは思わないね。" timeout 60.0
        assert "俺はそうは思わないね。"
    testcase d_0454:
        description "chapters/3/script-ch3_5.rpy:95 ２人は春奈のこと、気に入らないのか？"
        $ qa_reset_state()
        run Jump("ch3_5_171")
        advance until "２人は春奈のこと、気に入らないのか？" timeout 60.0
        assert "２人は春奈のこと、気に入らないのか？"
    testcase d_0455:
        description "chapters/3/script-ch3_5.rpy:101 そんな、気に入らないだなんて……。ただですね……。"
        $ qa_reset_state()
        run Jump("ch3_5_171")
        advance until "そんな、気に入らないだなんて……。ただですね……。" timeout 60.0
        assert "そんな、気に入らないだなんて……。ただですね……。"
    testcase d_0456:
        description "chapters/3/script-ch3_5.rpy:104 サイトがハルナのことばっかり構うから……。"
        $ qa_reset_state()
        run Jump("ch3_5_171")
        advance until "サイトがハルナのことばっかり構うから……。" timeout 60.0
        assert "サイトがハルナのことばっかり構うから……。"
    testcase d_0457:
        description "chapters/3/script-ch3_5.rpy:109 それでこんな嫌がらせか？それは、さすがにやりすぎだろ？"
        $ qa_reset_state()
        run Jump("ch3_5_171")
        advance until "それでこんな嫌がらせか？それは、さすがにやりすぎだろ？" timeout 60.0
        assert "それでこんな嫌がらせか？それは、さすがにやりすぎだろ？"
    testcase d_0458:
        description "chapters/3/script-ch3_5.rpy:119 俺、結構本気で怒ってるんだからな！"
        $ qa_reset_state()
        run Jump("ch3_5_172")
        advance until "俺、結構本気で怒ってるんだからな！" timeout 60.0
        assert "俺、結構本気で怒ってるんだからな！"
    testcase d_0459:
        description "chapters/3/script-ch3_5.rpy:124 ……ごめんなさい。"
        $ qa_reset_state()
        run Jump("ch3_5_172")
        advance until "……ごめんなさい。" timeout 60.0
        assert "……ごめんなさい。"
    testcase d_0460:
        description "chapters/3/script-ch3_5.rpy:127 ......。"
        $ qa_reset_state()
        run Jump("ch3_5_172")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0461:
        description "chapters/3/script-ch3_5.rpy:140 （シエスタに布団を片付けさせ、　窓を開けて風通しを良くし、　やっと部屋の温度が落ち着いた"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "（シエスタに布団を片付けさせ、　窓を開けて風通しを良くし、　やっと部屋の温度が落ち着いた）" timeout 60.0
        assert "（シエスタに布団を片付けさせ、　窓を開けて風通しを良くし、　やっと部屋の温度が落ち着いた）"
    testcase d_0462:
        description "chapters/3/script-ch3_5.rpy:145 春奈大丈夫か？体は辛くないか？"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "春奈大丈夫か？体は辛くないか？" timeout 60.0
        assert "春奈大丈夫か？体は辛くないか？"
    testcase d_0463:
        description "chapters/3/script-ch3_5.rpy:150 うん、もう大丈夫……。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "うん、もう大丈夫……。" timeout 60.0
        assert "うん、もう大丈夫……。"
    testcase d_0464:
        description "chapters/3/script-ch3_5.rpy:155 良かった……。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "良かった……。" timeout 60.0
        assert "良かった……。"
    testcase d_0465:
        description "chapters/3/script-ch3_5.rpy:160 どーせ、わたし達が悪いんでしょ……。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "どーせ、わたし達が悪いんでしょ……。" timeout 60.0
        assert "どーせ、わたし達が悪いんでしょ……。"
    testcase d_0466:
        description "chapters/3/script-ch3_5.rpy:163 そーですね。サイトさんは、わたし達のことが嫌いみたいですし……。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "そーですね。サイトさんは、わたし達のことが嫌いみたいですし……。" timeout 60.0
        assert "そーですね。サイトさんは、わたし達のことが嫌いみたいですし……。"
    testcase d_0467:
        description "chapters/3/script-ch3_5.rpy:168 いや、別に悪いとか、嫌いとかじゃなくてさ。やりすぎだろって言ってるんだよ。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "いや、別に悪いとか、嫌いとかじゃなくてさ。やりすぎだろって言ってるんだよ。" timeout 60.0
        assert "いや、別に悪いとか、嫌いとかじゃなくてさ。やりすぎだろって言ってるんだよ。"
    testcase d_0468:
        description "chapters/3/script-ch3_5.rpy:173 だって……。ねぇ、シエスタ？"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "だって……。ねぇ、シエスタ？" timeout 60.0
        assert "だって……。ねぇ、シエスタ？"
    testcase d_0469:
        description "chapters/3/script-ch3_5.rpy:176 はい……。サイトさんには分からないんです。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "はい……。サイトさんには分からないんです。" timeout 60.0
        assert "はい……。サイトさんには分からないんです。"
    testcase d_0470:
        description "chapters/3/script-ch3_5.rpy:181 ……やれやれ。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "……やれやれ。" timeout 60.0
        assert "……やれやれ。"
    testcase d_0471:
        description "chapters/3/script-ch3_5.rpy:188 それじゃあ、サイトさん……。わたし、お仕事がありますから……。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "それじゃあ、サイトさん……。わたし、お仕事がありますから……。" timeout 60.0
        assert "それじゃあ、サイトさん……。わたし、お仕事がありますから……。"
    testcase d_0472:
        description "chapters/3/script-ch3_5.rpy:193 そっか。じゃ、シエスタ、頑張って……。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "そっか。じゃ、シエスタ、頑張って……。" timeout 60.0
        assert "そっか。じゃ、シエスタ、頑張って……。"
    testcase d_0473:
        description "chapters/3/script-ch3_5.rpy:196 はい……。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "はい……。" timeout 60.0
        assert "はい……。"
    testcase d_0474:
        description "chapters/3/script-ch3_5.rpy:201 シエスタ、落ち込んじゃったかなぁ……。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "シエスタ、落ち込んじゃったかなぁ……。" timeout 60.0
        assert "シエスタ、落ち込んじゃったかなぁ……。"
    testcase d_0475:
        description "chapters/3/script-ch3_5.rpy:206 ……落ち込むのは当たり前よ。わたしだって……。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "……落ち込むのは当たり前よ。わたしだって……。" timeout 60.0
        assert "……落ち込むのは当たり前よ。わたしだって……。"
    testcase d_0476:
        description "chapters/3/script-ch3_5.rpy:211 だからってしていいことと、悪いことがあるだろ？"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "だからってしていいことと、悪いことがあるだろ？" timeout 60.0
        assert "だからってしていいことと、悪いことがあるだろ？"
    testcase d_0477:
        description "chapters/3/script-ch3_5.rpy:216 はぁ……。もういいわ。わたし、ちょっと出かけるから。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "はぁ……。もういいわ。わたし、ちょっと出かけるから。" timeout 60.0
        assert "はぁ……。もういいわ。わたし、ちょっと出かけるから。"
    testcase d_0478:
        description "chapters/3/script-ch3_5.rpy:221 俺もついて行こうか？"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "俺もついて行こうか？" timeout 60.0
        assert "俺もついて行こうか？"
    testcase d_0479:
        description "chapters/3/script-ch3_5.rpy:226 サイトは来なくたっていいわよ。かわいいハルナの面倒でも好きなだけ見てればいいでしょ？"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "サイトは来なくたっていいわよ。かわいいハルナの面倒でも好きなだけ見てればいいでしょ？" timeout 60.0
        assert "サイトは来なくたっていいわよ。かわいいハルナの面倒でも好きなだけ見てればいいでしょ？"
    testcase d_0480:
        description "chapters/3/script-ch3_5.rpy:231 なんだよ、その言い方……。"
        $ qa_reset_state()
        run Jump("ch3_5_173")
        advance until "なんだよ、その言い方……。" timeout 60.0
        assert "なんだよ、その言い方……。"
    testcase d_0481:
        description "chapters/3/script-ch3_5.rpy:249 そんなに春奈の面倒見てちゃ悪いのか？"
        $ qa_reset_state()
        run Jump("ch3_5_174")
        advance until "そんなに春奈の面倒見てちゃ悪いのか？" timeout 60.0
        assert "そんなに春奈の面倒見てちゃ悪いのか？"
    testcase d_0482:
        description "chapters/3/script-ch3_5.rpy:254 誰もそんなこと言ってないでしょ！"
        $ qa_reset_state()
        run Jump("ch3_5_174")
        advance until "誰もそんなこと言ってないでしょ！" timeout 60.0
        assert "誰もそんなこと言ってないでしょ！"
    testcase d_0483:
        description "chapters/3/script-ch3_5.rpy:262 じゃあ、なんであんなことしたんだよ。"
        $ qa_reset_state()
        run Jump("ch3_5_174")
        advance until "じゃあ、なんであんなことしたんだよ。" timeout 60.0
        assert "じゃあ、なんであんなことしたんだよ。"
    testcase d_0484:
        description "chapters/3/script-ch3_5.rpy:265 ......。"
        $ qa_reset_state()
        run Jump("ch3_5_174")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0485:
        description "chapters/3/script-ch3_5.rpy:274 俺はおまえのことが心配で……。"
        $ qa_reset_state()
        run Jump("ch3_5_175")
        advance until "俺はおまえのことが心配で……。" timeout 60.0
        assert "俺はおまえのことが心配で……。"
    testcase d_0486:
        description "chapters/3/script-ch3_5.rpy:279 わっ、わたしのことが心配ですって？それは本当なの？"
        $ qa_reset_state()
        run Jump("ch3_5_175")
        advance until "わっ、わたしのことが心配ですって？それは本当なの？" timeout 60.0
        assert "わっ、わたしのことが心配ですって？それは本当なの？"
    testcase d_0487:
        description "chapters/3/script-ch3_5.rpy:287 いや……、だって。"
        $ qa_reset_state()
        run Jump("ch3_5_175")
        advance until "いや……、だって。" timeout 60.0
        assert "いや……、だって。"
    testcase d_0488:
        description "chapters/3/script-ch3_5.rpy:292 いいっ！！そんな上辺だけの言葉なら、聞かないほうがまだマシなんだからっ！"
        $ qa_reset_state()
        run Jump("ch3_5_175")
        advance until "いいっ！！そんな上辺だけの言葉なら、聞かないほうがまだマシなんだからっ！" timeout 60.0
        assert "いいっ！！そんな上辺だけの言葉なら、聞かないほうがまだマシなんだからっ！"
    testcase d_0489:
        description "chapters/3/script-ch3_5.rpy:295 いや、だから、俺は本気で……。"
        $ qa_reset_state()
        run Jump("ch3_5_175")
        advance until "いや、だから、俺は本気で……。" timeout 60.0
        assert "いや、だから、俺は本気で……。"
    testcase d_0490:
        description "chapters/3/script-ch3_5.rpy:304 俺は客観的に物を言ってるだけだぞ。"
        $ qa_reset_state()
        run Jump("ch3_5_176")
        advance until "俺は客観的に物を言ってるだけだぞ。" timeout 60.0
        assert "俺は客観的に物を言ってるだけだぞ。"
    testcase d_0491:
        description "chapters/3/script-ch3_5.rpy:309 ふーん……。サイトはそれで客観的に見てるつもりなんだ？"
        $ qa_reset_state()
        run Jump("ch3_5_176")
        advance until "ふーん……。サイトはそれで客観的に見てるつもりなんだ？" timeout 60.0
        assert "ふーん……。サイトはそれで客観的に見てるつもりなんだ？"
    testcase d_0492:
        description "chapters/3/script-ch3_5.rpy:314 ああ、そのつもりだけど。"
        $ qa_reset_state()
        run Jump("ch3_5_176")
        advance until "ああ、そのつもりだけど。" timeout 60.0
        assert "ああ、そのつもりだけど。"
    testcase d_0493:
        description "chapters/3/script-ch3_5.rpy:317 ......。"
        $ qa_reset_state()
        run Jump("ch3_5_176")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0494:
        description "chapters/3/script-ch3_5.rpy:327 と・に・か・く！わたしだけ出かけるから、サイトはここにいなさい。"
        $ qa_reset_state()
        run Jump("ch3_5_177")
        advance until "と・に・か・く！わたしだけ出かけるから、サイトはここにいなさい。" timeout 60.0
        assert "と・に・か・く！わたしだけ出かけるから、サイトはここにいなさい。"
    testcase d_0495:
        description "chapters/3/script-ch3_5.rpy:332 分かったよ。好きにすればいいだろ？"
        $ qa_reset_state()
        run Jump("ch3_5_177")
        advance until "分かったよ。好きにすればいいだろ？" timeout 60.0
        assert "分かったよ。好きにすればいいだろ？"
    testcase d_0496:
        description "chapters/3/script-ch3_5.rpy:337 ええ、好きにさせてもらうわよ。"
        $ qa_reset_state()
        run Jump("ch3_5_177")
        advance until "ええ、好きにさせてもらうわよ。" timeout 60.0
        assert "ええ、好きにさせてもらうわよ。"
    testcase d_0497:
        description "chapters/3/script-ch3_5.rpy:345 ったく、ルイズのヤツ……。なんであんなに怒ってるんだよ……。俺、もうわけ分かんねぇ。"
        $ qa_reset_state()
        run Jump("ch3_5_177")
        advance until "ったく、ルイズのヤツ……。なんであんなに怒ってるんだよ……。俺、もうわけ分かんねぇ。" timeout 60.0
        assert "ったく、ルイズのヤツ……。なんであんなに怒ってるんだよ……。俺、もうわけ分かんねぇ。"
    testcase d_0498:
        description "chapters/3/script-ch3_5.rpy:359 まったくもう……。サイトったら、頭に来ちゃうっ！"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "まったくもう……。サイトったら、頭に来ちゃうっ！" timeout 60.0
        assert "まったくもう……。サイトったら、頭に来ちゃうっ！"
    testcase d_0499:
        description "chapters/3/script-ch3_5.rpy:362 ……キュルケッ！わたし、ルイズよ！！"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "……キュルケッ！わたし、ルイズよ！！" timeout 60.0
        assert "……キュルケッ！わたし、ルイズよ！！"
    testcase d_0500:
        description "chapters/3/script-ch3_5.rpy:366 ちょっと、ルイズ。そんなノックの仕方ってある？"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "ちょっと、ルイズ。そんなノックの仕方ってある？" timeout 60.0
        assert "ちょっと、ルイズ。そんなノックの仕方ってある？"
    testcase d_0501:
        description "chapters/3/script-ch3_5.rpy:369 荒れてるのは分かるけど、物に当たるのはどうかと思うわよ？"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "荒れてるのは分かるけど、物に当たるのはどうかと思うわよ？" timeout 60.0
        assert "荒れてるのは分かるけど、物に当たるのはどうかと思うわよ？"
    testcase d_0502:
        description "chapters/3/script-ch3_5.rpy:372 うっさいわねぇ！入るわよっ！！"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "うっさいわねぇ！入るわよっ！！" timeout 60.0
        assert "うっさいわねぇ！入るわよっ！！"
    testcase d_0503:
        description "chapters/3/script-ch3_5.rpy:379 ミス・ヴァリエール。サイトさん達の様子はいかがでしたか？"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "ミス・ヴァリエール。サイトさん達の様子はいかがでしたか？" timeout 60.0
        assert "ミス・ヴァリエール。サイトさん達の様子はいかがでしたか？"
    testcase d_0504:
        description "chapters/3/script-ch3_5.rpy:382 あ～、ダメダメ。あの馬鹿、ハルナが仮病だなんて、微塵も疑ってないわ。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "あ～、ダメダメ。あの馬鹿、ハルナが仮病だなんて、微塵も疑ってないわ。" timeout 60.0
        assert "あ～、ダメダメ。あの馬鹿、ハルナが仮病だなんて、微塵も疑ってないわ。"
    testcase d_0505:
        description "chapters/3/script-ch3_5.rpy:387 そうでしたか……。わたくし達のしたことって、効果ありませんでしたね……。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "そうでしたか……。わたくし達のしたことって、効果ありませんでしたね……。" timeout 60.0
        assert "そうでしたか……。わたくし達のしたことって、効果ありませんでしたね……。"
    testcase d_0506:
        description "chapters/3/script-ch3_5.rpy:392 効果ないどころか、思いっきり逆効果だったわ。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "効果ないどころか、思いっきり逆効果だったわ。" timeout 60.0
        assert "効果ないどころか、思いっきり逆効果だったわ。"
    testcase d_0507:
        description "chapters/3/script-ch3_5.rpy:397 ねっ、タバサ。あたしが言ったとおり、失敗したでしょ？"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "ねっ、タバサ。あたしが言ったとおり、失敗したでしょ？" timeout 60.0
        assert "ねっ、タバサ。あたしが言ったとおり、失敗したでしょ？"
    testcase d_0508:
        description "chapters/3/script-ch3_5.rpy:399 ......。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0509:
        description "chapters/3/script-ch3_5.rpy:404 そもそもさ、あんた達ってば甘いのよ。あのハルナって娘もダーリンを狙ってるんでしょ？"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "そもそもさ、あんた達ってば甘いのよ。あのハルナって娘もダーリンを狙ってるんでしょ？" timeout 60.0
        assert "そもそもさ、あんた達ってば甘いのよ。あのハルナって娘もダーリンを狙ってるんでしょ？"
    testcase d_0510:
        description "chapters/3/script-ch3_5.rpy:409 たぶん。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "たぶん。" timeout 60.0
        assert "たぶん。"
    testcase d_0511:
        description "chapters/3/script-ch3_5.rpy:412 あたしがあの娘の立場だったとしても、音を上げなかったと思うわ。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "あたしがあの娘の立場だったとしても、音を上げなかったと思うわ。" timeout 60.0
        assert "あたしがあの娘の立場だったとしても、音を上げなかったと思うわ。"
    testcase d_0512:
        description "chapters/3/script-ch3_5.rpy:417 だって、たとえ暑さを我慢しすぎて体を壊したとしても、ダーリンに介抱してもらえると思えば頑"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "だって、たとえ暑さを我慢しすぎて体を壊したとしても、ダーリンに介抱してもらえると思えば頑張れるもの……。" timeout 60.0
        assert "だって、たとえ暑さを我慢しすぎて体を壊したとしても、ダーリンに介抱してもらえると思えば頑張れるもの……。"
    testcase d_0513:
        description "chapters/3/script-ch3_5.rpy:422 ひいおじいちゃんが話してくれた童話では、成功したんですけどね……。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "ひいおじいちゃんが話してくれた童話では、成功したんですけどね……。" timeout 60.0
        assert "ひいおじいちゃんが話してくれた童話では、成功したんですけどね……。"
    testcase d_0514:
        description "chapters/3/script-ch3_5.rpy:427 その童話って、どんなお話だったの？"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "その童話って、どんなお話だったの？" timeout 60.0
        assert "その童話って、どんなお話だったの？"
    testcase d_0515:
        description "chapters/3/script-ch3_5.rpy:430 はい、ミス・ツェルプストー。北風と太陽が、旅人の服を脱がす勝負をするお話なんですよ。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "はい、ミス・ツェルプストー。北風と太陽が、旅人の服を脱がす勝負をするお話なんですよ。" timeout 60.0
        assert "はい、ミス・ツェルプストー。北風と太陽が、旅人の服を脱がす勝負をするお話なんですよ。"
    testcase d_0516:
        description "chapters/3/script-ch3_5.rpy:433 お話では、北風が旅人の服を吹き飛ばそうとして失敗してしまうんですが……。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "お話では、北風が旅人の服を吹き飛ばそうとして失敗してしまうんですが……。" timeout 60.0
        assert "お話では、北風が旅人の服を吹き飛ばそうとして失敗してしまうんですが……。"
    testcase d_0517:
        description "chapters/3/script-ch3_5.rpy:438 太陽は旅人に暖かな日差しを浴びせることで、服を脱がしてしまうんです。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "太陽は旅人に暖かな日差しを浴びせることで、服を脱がしてしまうんです。" timeout 60.0
        assert "太陽は旅人に暖かな日差しを浴びせることで、服を脱がしてしまうんです。"
    testcase d_0518:
        description "chapters/3/script-ch3_5.rpy:443 なるほど。無理に服を引きはがそうとするより、自分から脱ぐように仕向けた方がいいという話ね"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "なるほど。無理に服を引きはがそうとするより、自分から脱ぐように仕向けた方がいいという話ね。" timeout 60.0
        assert "なるほど。無理に服を引きはがそうとするより、自分から脱ぐように仕向けた方がいいという話ね。"
    testcase d_0519:
        description "chapters/3/script-ch3_5.rpy:448 でも、あそこまでハルナさんが辛抱強い方だとは思いませんでした……。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "でも、あそこまでハルナさんが辛抱強い方だとは思いませんでした……。" timeout 60.0
        assert "でも、あそこまでハルナさんが辛抱強い方だとは思いませんでした……。"
    testcase d_0520:
        description "chapters/3/script-ch3_5.rpy:453 ……策士策に溺れる。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "……策士策に溺れる。" timeout 60.0
        assert "……策士策に溺れる。"
    testcase d_0521:
        description "chapters/3/script-ch3_5.rpy:458 いいってば、シエスタ。わたしもその作戦で、ハルナの仮病を暴けると思ってたんだし。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "いいってば、シエスタ。わたしもその作戦で、ハルナの仮病を暴けると思ってたんだし。" timeout 60.0
        assert "いいってば、シエスタ。わたしもその作戦で、ハルナの仮病を暴けると思ってたんだし。"
    testcase d_0522:
        description "chapters/3/script-ch3_5.rpy:463 仕方ないわね。今度はあたしがダーリンを救ってみせるわっ！"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "仕方ないわね。今度はあたしがダーリンを救ってみせるわっ！" timeout 60.0
        assert "仕方ないわね。今度はあたしがダーリンを救ってみせるわっ！"
    testcase d_0523:
        description "chapters/3/script-ch3_5.rpy:468 ……って、どうするつもりなのよ？"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "……って、どうするつもりなのよ？" timeout 60.0
        assert "……って、どうするつもりなのよ？"
    testcase d_0524:
        description "chapters/3/script-ch3_5.rpy:473 任せといて。きっちりハルナが自分から仮病でしたって、認めるように仕向けてみせちゃうんだか"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "任せといて。きっちりハルナが自分から仮病でしたって、認めるように仕向けてみせちゃうんだから！" timeout 60.0
        assert "任せといて。きっちりハルナが自分から仮病でしたって、認めるように仕向けてみせちゃうんだから！"
    testcase d_0525:
        description "chapters/3/script-ch3_5.rpy:478 あのぉ、ミス・ヴァリエール。本当にミス・ツェルプストーにお任せして大丈夫なんでしょうか？"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "あのぉ、ミス・ヴァリエール。本当にミス・ツェルプストーにお任せして大丈夫なんでしょうか？" timeout 60.0
        assert "あのぉ、ミス・ヴァリエール。本当にミス・ツェルプストーにお任せして大丈夫なんでしょうか？"
    testcase d_0526:
        description "chapters/3/script-ch3_5.rpy:483 実を言うと、わたしも不安なのよね……。"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "実を言うと、わたしも不安なのよね……。" timeout 60.0
        assert "実を言うと、わたしも不安なのよね……。"
    testcase d_0527:
        description "chapters/3/script-ch3_5.rpy:489 （ルイズがこれであきらめるとは思えないし、　ちょっとルイズを偵察に出たほうがいいよな）"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "（ルイズがこれであきらめるとは思えないし、　ちょっとルイズを偵察に出たほうがいいよな）" timeout 60.0
        assert "（ルイズがこれであきらめるとは思えないし、　ちょっとルイズを偵察に出たほうがいいよな）"
    testcase d_0528:
        description "chapters/3/script-ch3_5.rpy:490 （ルイズはどこにいるんだろ……）"
        $ qa_reset_state()
        run Jump("ch3_5_178")
        advance until "（ルイズはどこにいるんだろ……）" timeout 60.0
        assert "（ルイズはどこにいるんだろ……）"
    testcase d_0529:
        description "chapters/3/script-ch3_5.rpy:518 あっ、平賀くん……。"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "あっ、平賀くん……。" timeout 60.0
        assert "あっ、平賀くん……。"
    testcase d_0530:
        description "chapters/3/script-ch3_5.rpy:525 ルイズ達を探しに来たんだけど……。ここにはいないみたいだよな。"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "ルイズ達を探しに来たんだけど……。ここにはいないみたいだよな。" timeout 60.0
        assert "ルイズ達を探しに来たんだけど……。ここにはいないみたいだよな。"
    testcase d_0531:
        description "chapters/3/script-ch3_5.rpy:530 うん。あれから来てないよ。"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "うん。あれから来てないよ。" timeout 60.0
        assert "うん。あれから来てないよ。"
    testcase d_0532:
        description "chapters/3/script-ch3_5.rpy:535 そっかー……。さっきは迷惑かけてごめんな。病人にあんな嫌がらせをするなんて……。"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "そっかー……。さっきは迷惑かけてごめんな。病人にあんな嫌がらせをするなんて……。" timeout 60.0
        assert "そっかー……。さっきは迷惑かけてごめんな。病人にあんな嫌がらせをするなんて……。"
    testcase d_0533:
        description "chapters/3/script-ch3_5.rpy:538 うん、そのことはもういいよ。平賀くんが悪いわけじゃないんだし。"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "うん、そのことはもういいよ。平賀くんが悪いわけじゃないんだし。" timeout 60.0
        assert "うん、そのことはもういいよ。平賀くんが悪いわけじゃないんだし。"
    testcase d_0534:
        description "chapters/3/script-ch3_5.rpy:543 しっかし……、ルイズやシエスタは、なんであんなことをしたんだろ？"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "しっかし……、ルイズやシエスタは、なんであんなことをしたんだろ？" timeout 60.0
        assert "しっかし……、ルイズやシエスタは、なんであんなことをしたんだろ？"
    testcase d_0535:
        description "chapters/3/script-ch3_5.rpy:548 平賀くん、本当に分からないの？"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "平賀くん、本当に分からないの？" timeout 60.0
        assert "平賀くん、本当に分からないの？"
    testcase d_0536:
        description "chapters/3/script-ch3_5.rpy:553 えっ、なにが？"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "えっ、なにが？" timeout 60.0
        assert "えっ、なにが？"
    testcase d_0537:
        description "chapters/3/script-ch3_5.rpy:558 ルイズさん達が一緒になって、あんなことをした理由……。"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "ルイズさん達が一緒になって、あんなことをした理由……。" timeout 60.0
        assert "ルイズさん達が一緒になって、あんなことをした理由……。"
    testcase d_0538:
        description "chapters/3/script-ch3_5.rpy:561 理由か……？"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until "理由か……？" timeout 60.0
        assert "理由か……？"
    testcase d_0539:
        description "chapters/3/script-ch3_5.rpy:579 春奈に部屋を占領されてるからとか？"
        $ qa_reset_state()
        run Jump("ch3_5_1323")
        advance until "春奈に部屋を占領されてるからとか？" timeout 60.0
        assert "春奈に部屋を占領されてるからとか？"
    testcase d_0540:
        description "chapters/3/script-ch3_5.rpy:584 でも、そうだとしたら、シエスタまで一緒になる理由が分かんないんだよなぁ。"
        $ qa_reset_state()
        run Jump("ch3_5_1323")
        advance until "でも、そうだとしたら、シエスタまで一緒になる理由が分かんないんだよなぁ。" timeout 60.0
        assert "でも、そうだとしたら、シエスタまで一緒になる理由が分かんないんだよなぁ。"
    testcase d_0541:
        description "chapters/3/script-ch3_5.rpy:587 むしろ、ルイズとしては春奈と一緒にシエスタも追い出したいだろうし。"
        $ qa_reset_state()
        run Jump("ch3_5_1323")
        advance until "むしろ、ルイズとしては春奈と一緒にシエスタも追い出したいだろうし。" timeout 60.0
        assert "むしろ、ルイズとしては春奈と一緒にシエスタも追い出したいだろうし。"
    testcase d_0542:
        description "chapters/3/script-ch3_5.rpy:592 ねえ、平賀くん。それ、本気で言ってたりする？"
        $ qa_reset_state()
        run Jump("ch3_5_1323")
        advance until "ねえ、平賀くん。それ、本気で言ってたりする？" timeout 60.0
        assert "ねえ、平賀くん。それ、本気で言ってたりする？"
    testcase d_0543:
        description "chapters/3/script-ch3_5.rpy:599 わりと本気で言ってるけど。"
        $ qa_reset_state()
        run Jump("ch3_5_1323")
        advance until "わりと本気で言ってるけど。" timeout 60.0
        assert "わりと本気で言ってるけど。"
    testcase d_0544:
        description "chapters/3/script-ch3_5.rpy:608 実は、ルイズ達なりの治療法とか？"
        $ qa_reset_state()
        run Jump("ch3_5_1324")
        advance until "実は、ルイズ達なりの治療法とか？" timeout 60.0
        assert "実は、ルイズ達なりの治療法とか？"
    testcase d_0545:
        description "chapters/3/script-ch3_5.rpy:613 暑さをもって熱を制する、そんな治療法があったりするのかも？"
        $ qa_reset_state()
        run Jump("ch3_5_1324")
        advance until "暑さをもって熱を制する、そんな治療法があったりするのかも？" timeout 60.0
        assert "暑さをもって熱を制する、そんな治療法があったりするのかも？"
    testcase d_0546:
        description "chapters/3/script-ch3_5.rpy:618 そうだったとしたら、ルイズ達には悪いことしちゃったなぁ。"
        $ qa_reset_state()
        run Jump("ch3_5_1324")
        advance until "そうだったとしたら、ルイズ達には悪いことしちゃったなぁ。" timeout 60.0
        assert "そうだったとしたら、ルイズ達には悪いことしちゃったなぁ。"
    testcase d_0547:
        description "chapters/3/script-ch3_5.rpy:623 平賀くんってさ、優しいよね。"
        $ qa_reset_state()
        run Jump("ch3_5_1324")
        advance until "平賀くんってさ、優しいよね。" timeout 60.0
        assert "平賀くんってさ、優しいよね。"
    testcase d_0548:
        description "chapters/3/script-ch3_5.rpy:628 へ？なんで？"
        $ qa_reset_state()
        run Jump("ch3_5_1324")
        advance until "へ？なんで？" timeout 60.0
        assert "へ？なんで？"
    testcase d_0549:
        description "chapters/3/script-ch3_5.rpy:637 んー、俺には分からないよ。"
        $ qa_reset_state()
        run Jump("ch3_5_1325")
        advance until "んー、俺には分からないよ。" timeout 60.0
        assert "んー、俺には分からないよ。"
    testcase d_0550:
        description "chapters/3/script-ch3_5.rpy:642 なんで、ルイズ達が春奈にあんなことをするかなんて、俺にはどうやっても考えられないんだよね"
        $ qa_reset_state()
        run Jump("ch3_5_1325")
        advance until "なんで、ルイズ達が春奈にあんなことをするかなんて、俺にはどうやっても考えられないんだよね。" timeout 60.0
        assert "なんで、ルイズ達が春奈にあんなことをするかなんて、俺にはどうやっても考えられないんだよね。"
    testcase d_0551:
        description "chapters/3/script-ch3_5.rpy:647 鈍感……。"
        $ qa_reset_state()
        run Jump("ch3_5_1325")
        advance until "鈍感……。" timeout 60.0
        assert "鈍感……。"
    testcase d_0552:
        description "chapters/3/script-ch3_5.rpy:652 へ?"
        $ qa_reset_state()
        run Jump("ch3_5_1325")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0553:
        description "chapters/3/script-ch3_5.rpy:657 なんでもない。"
        $ qa_reset_state()
        run Jump("ch3_5_1325")
        advance until "なんでもない。" timeout 60.0
        assert "なんでもない。"
    testcase d_0554:
        description "chapters/3/script-ch3_5.rpy:662 ちぇーっ。"
        $ qa_reset_state()
        run Jump("ch3_5_1325")
        advance until "ちぇーっ。" timeout 60.0
        assert "ちぇーっ。"
    testcase d_0555:
        description "chapters/3/script-ch3_5.rpy:671 春奈なら理由が分かるの？"
        $ qa_reset_state()
        run Jump("ch3_5_1326")
        advance until "春奈なら理由が分かるの？" timeout 60.0
        assert "春奈なら理由が分かるの？"
    testcase d_0556:
        description "chapters/3/script-ch3_5.rpy:674 あ、うん……。ごめんなさい。やっぱり分からない……。"
        $ qa_reset_state()
        run Jump("ch3_5_1326")
        advance until "あ、うん……。ごめんなさい。やっぱり分からない……。" timeout 60.0
        assert "あ、うん……。ごめんなさい。やっぱり分からない……。"
    testcase d_0557:
        description "chapters/3/script-ch3_5.rpy:679 やっぱり？そうだよなぁ……。"
        $ qa_reset_state()
        run Jump("ch3_5_1326")
        advance until "やっぱり？そうだよなぁ……。" timeout 60.0
        assert "やっぱり？そうだよなぁ……。"
    testcase d_0558:
        description "chapters/3/script-ch3_5.rpy:684 それじゃ、そろそろ出て行くよ。ゆっくりしてるんだぞ。"
        $ qa_reset_state()
        run Jump("ch3_5_1326")
        advance until "それじゃ、そろそろ出て行くよ。ゆっくりしてるんだぞ。" timeout 60.0
        assert "それじゃ、そろそろ出て行くよ。ゆっくりしてるんだぞ。"
    testcase d_0559:
        description "chapters/3/script-ch3_5.rpy:689 ……平賀くんの馬鹿。"
        $ qa_reset_state()
        run Jump("ch3_5_1326")
        advance until "……平賀くんの馬鹿。" timeout 60.0
        assert "……平賀くんの馬鹿。"
    testcase d_0560:
        description "chapters/3/script-ch3_5.rpy:712 おや、サイトくん。廊下に立ちつくして、どうかしたのかね？"
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until "おや、サイトくん。廊下に立ちつくして、どうかしたのかね？" timeout 60.0
        assert "おや、サイトくん。廊下に立ちつくして、どうかしたのかね？"
    testcase d_0561:
        description "chapters/3/script-ch3_5.rpy:717 ちょっとルイズを探していたんですが、どこにもいなくて……。"
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until "ちょっとルイズを探していたんですが、どこにもいなくて……。" timeout 60.0
        assert "ちょっとルイズを探していたんですが、どこにもいなくて……。"
    testcase d_0562:
        description "chapters/3/script-ch3_5.rpy:722 そうか、それは残念だったね。"
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until "そうか、それは残念だったね。" timeout 60.0
        assert "そうか、それは残念だったね。"
    testcase d_0563:
        description "chapters/3/script-ch3_5.rpy:727 ああ、そうだサイトくん。今度、わたしの研究室にぜひ寄ってくれたまえよ。"
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until "ああ、そうだサイトくん。今度、わたしの研究室にぜひ寄ってくれたまえよ。" timeout 60.0
        assert "ああ、そうだサイトくん。今度、わたしの研究室にぜひ寄ってくれたまえよ。"
    testcase d_0564:
        description "chapters/3/script-ch3_5.rpy:745 はい、ぜひ寄らせていただきます。"
        $ qa_reset_state()
        run Jump("ch3_5_1328")
        advance until "はい、ぜひ寄らせていただきます。" timeout 60.0
        assert "はい、ぜひ寄らせていただきます。"
    testcase d_0565:
        description "chapters/3/script-ch3_5.rpy:750 そうか。では、いつでも構わないので、サイトくんの都合がいいときにでも来なさい。"
        $ qa_reset_state()
        run Jump("ch3_5_1328")
        advance until "そうか。では、いつでも構わないので、サイトくんの都合がいいときにでも来なさい。" timeout 60.0
        assert "そうか。では、いつでも構わないので、サイトくんの都合がいいときにでも来なさい。"
    testcase d_0566:
        description "chapters/3/script-ch3_5.rpy:759 落ち着いたら、ぜひ。"
        $ qa_reset_state()
        run Jump("ch3_5_1329")
        advance until "落ち着いたら、ぜひ。" timeout 60.0
        assert "落ち着いたら、ぜひ。"
    testcase d_0567:
        description "chapters/3/script-ch3_5.rpy:764 落ち着いたらというと……。最近、何か忙しいのかね？"
        $ qa_reset_state()
        run Jump("ch3_5_1329")
        advance until "落ち着いたらというと……。最近、何か忙しいのかね？" timeout 60.0
        assert "落ち着いたらというと……。最近、何か忙しいのかね？"
    testcase d_0568:
        description "chapters/3/script-ch3_5.rpy:769 ええ、ちょっといろいろと……。でも、必ずうかがいますので。"
        $ qa_reset_state()
        run Jump("ch3_5_1329")
        advance until "ええ、ちょっといろいろと……。でも、必ずうかがいますので。" timeout 60.0
        assert "ええ、ちょっといろいろと……。でも、必ずうかがいますので。"
    testcase d_0569:
        description "chapters/3/script-ch3_5.rpy:772 そうか。じゃあ、落ち着いたら来てくれたまえ。"
        $ qa_reset_state()
        run Jump("ch3_5_1329")
        advance until "そうか。じゃあ、落ち着いたら来てくれたまえ。" timeout 60.0
        assert "そうか。じゃあ、落ち着いたら来てくれたまえ。"
    testcase d_0570:
        description "chapters/3/script-ch3_5.rpy:781 なるべく時間を作っておうかがいします。"
        $ qa_reset_state()
        run Jump("ch3_5_1330")
        advance until "なるべく時間を作っておうかがいします。" timeout 60.0
        assert "なるべく時間を作っておうかがいします。"
    testcase d_0571:
        description "chapters/3/script-ch3_5.rpy:786 時間を作ってというと……。何か忙しいことでもあるのかね？"
        $ qa_reset_state()
        run Jump("ch3_5_1330")
        advance until "時間を作ってというと……。何か忙しいことでもあるのかね？" timeout 60.0
        assert "時間を作ってというと……。何か忙しいことでもあるのかね？"
    testcase d_0572:
        description "chapters/3/script-ch3_5.rpy:791 あ、いや、ちょっと……。"
        $ qa_reset_state()
        run Jump("ch3_5_1330")
        advance until "あ、いや、ちょっと……。" timeout 60.0
        assert "あ、いや、ちょっと……。"
    testcase d_0573:
        description "chapters/3/script-ch3_5.rpy:794 口ごもるなんて、サイトくんらしくないな。一体どうしたんだね？"
        $ qa_reset_state()
        run Jump("ch3_5_1330")
        advance until "口ごもるなんて、サイトくんらしくないな。一体どうしたんだね？" timeout 60.0
        assert "口ごもるなんて、サイトくんらしくないな。一体どうしたんだね？"
    testcase d_0574:
        description "chapters/3/script-ch3_5.rpy:799 実はですね、先生。人間関係でもめていまして……。"
        $ qa_reset_state()
        run Jump("ch3_5_1330")
        advance until "実はですね、先生。人間関係でもめていまして……。" timeout 60.0
        assert "実はですね、先生。人間関係でもめていまして……。"
    testcase d_0575:
        description "chapters/3/script-ch3_5.rpy:803 そうか。いろいろと大変なんだな、君も。"
        $ qa_reset_state()
        run Jump("ch3_5_1330")
        advance until "そうか。いろいろと大変なんだな、君も。" timeout 60.0
        assert "そうか。いろいろと大変なんだな、君も。"
    testcase d_0576:
        description "chapters/3/script-ch3_5.rpy:812 それじゃあ、楽しみにしてるからね。サイトくん。"
        $ qa_reset_state()
        run Jump("ch3_5_1331")
        advance until "それじゃあ、楽しみにしてるからね。サイトくん。" timeout 60.0
        assert "それじゃあ、楽しみにしてるからね。サイトくん。"
    testcase d_0577:
        description "chapters/3/script-ch3_5.rpy:817 はい、先生。"
        $ qa_reset_state()
        run Jump("ch3_5_1331")
        advance until "はい、先生。" timeout 60.0
        assert "はい、先生。"
    testcase d_0578:
        description "chapters/3/script-ch3_5.rpy:835 あなた……。そんなところで、何をしてるの？ひょっとして、空き巣でもするつもり？"
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until "あなた……。そんなところで、何をしてるの？ひょっとして、空き巣でもするつもり？" timeout 60.0
        assert "あなた……。そんなところで、何をしてるの？ひょっとして、空き巣でもするつもり？"
    testcase d_0579:
        description "chapters/3/script-ch3_5.rpy:840 えっ、俺が空き巣？違う、違う！ルイズを探してるだけだって。"
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until "えっ、俺が空き巣？違う、違う！ルイズを探してるだけだって。" timeout 60.0
        assert "えっ、俺が空き巣？違う、違う！ルイズを探してるだけだって。"
    testcase d_0580:
        description "chapters/3/script-ch3_5.rpy:845 あら、そうなの。わたし、ルイズは見てないわ。確かにどこにいるのかしらね？"
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until "あら、そうなの。わたし、ルイズは見てないわ。確かにどこにいるのかしらね？" timeout 60.0
        assert "あら、そうなの。わたし、ルイズは見てないわ。確かにどこにいるのかしらね？"
    testcase d_0581:
        description "chapters/3/script-ch3_5.rpy:848 そっか。どうもありがとな。"
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until "そっか。どうもありがとな。" timeout 60.0
        assert "そっか。どうもありがとな。"
    testcase d_0582:
        description "chapters/3/script-ch3_5.rpy:853 ところで、あなた……。ルイズにどんな用があるの？"
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until "ところで、あなた……。ルイズにどんな用があるの？" timeout 60.0
        assert "ところで、あなた……。ルイズにどんな用があるの？"
    testcase d_0583:
        description "chapters/3/script-ch3_5.rpy:858 どんな用って……。"
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until "どんな用って……。" timeout 60.0
        assert "どんな用って……。"
    testcase d_0584:
        description "chapters/3/script-ch3_5.rpy:876 ルイズに用があるってわけでもないんだ。"
        $ qa_reset_state()
        run Jump("ch3_5_1333")
        advance until "ルイズに用があるってわけでもないんだ。" timeout 60.0
        assert "ルイズに用があるってわけでもないんだ。"
    testcase d_0585:
        description "chapters/3/script-ch3_5.rpy:879 どこにいるのかなって思って、探してただけなんだよ。"
        $ qa_reset_state()
        run Jump("ch3_5_1333")
        advance until "どこにいるのかなって思って、探してただけなんだよ。" timeout 60.0
        assert "どこにいるのかなって思って、探してただけなんだよ。"
    testcase d_0586:
        description "chapters/3/script-ch3_5.rpy:884 あら、そうだったの。"
        $ qa_reset_state()
        run Jump("ch3_5_1333")
        advance until "あら、そうだったの。" timeout 60.0
        assert "あら、そうだったの。"
    testcase d_0587:
        description "chapters/3/script-ch3_5.rpy:893 ちょっと、春奈のことで相談したくて。"
        $ qa_reset_state()
        run Jump("ch3_5_1334")
        advance until "ちょっと、春奈のことで相談したくて。" timeout 60.0
        assert "ちょっと、春奈のことで相談したくて。"
    testcase d_0588:
        description "chapters/3/script-ch3_5.rpy:899 あら、そうだったの。こんなこと言っちゃなんだけど……。"
        $ qa_reset_state()
        run Jump("ch3_5_1334")
        advance until "あら、そうだったの。こんなこと言っちゃなんだけど……。" timeout 60.0
        assert "あら、そうだったの。こんなこと言っちゃなんだけど……。"
    testcase d_0589:
        description "chapters/3/script-ch3_5.rpy:904 あなたも大変よね。今、メイドとルイズとハルナの４人で暮らしてるんでしょ？"
        $ qa_reset_state()
        run Jump("ch3_5_1334")
        advance until "あなたも大変よね。今、メイドとルイズとハルナの４人で暮らしてるんでしょ？" timeout 60.0
        assert "あなたも大変よね。今、メイドとルイズとハルナの４人で暮らしてるんでしょ？"
    testcase d_0590:
        description "chapters/3/script-ch3_5.rpy:909 ははは、はは……。"
        $ qa_reset_state()
        run Jump("ch3_5_1334")
        advance until "ははは、はは……。" timeout 60.0
        assert "ははは、はは……。"
    testcase d_0591:
        description "chapters/3/script-ch3_5.rpy:913 （さっきの事件とか知ったら、　びっくりするんだろうなぁ）"
        $ qa_reset_state()
        run Jump("ch3_5_1334")
        advance until "（さっきの事件とか知ったら、　びっくりするんだろうなぁ）" timeout 60.0
        assert "（さっきの事件とか知ったら、　びっくりするんだろうなぁ）"
    testcase d_0592:
        description "chapters/3/script-ch3_5.rpy:922 ごめん。モンモンには言えないんだ。"
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "ごめん。モンモンには言えないんだ。" timeout 60.0
        assert "ごめん。モンモンには言えないんだ。"
    testcase d_0593:
        description "chapters/3/script-ch3_5.rpy:927 誰がモンモンよ！わたしはモンモランシーよっ！"
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "誰がモンモンよ！わたしはモンモランシーよっ！" timeout 60.0
        assert "誰がモンモンよ！わたしはモンモランシーよっ！"
    testcase d_0594:
        description "chapters/3/script-ch3_5.rpy:932 まあ、そんな細かいこと、どうだっていいじゃないか。"
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "まあ、そんな細かいこと、どうだっていいじゃないか。" timeout 60.0
        assert "まあ、そんな細かいこと、どうだっていいじゃないか。"
    testcase d_0595:
        description "chapters/3/script-ch3_5.rpy:935 ちっとも細かくないわよ！それと、ちゃんと目的も言いなさいな。"
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "ちっとも細かくないわよ！それと、ちゃんと目的も言いなさいな。" timeout 60.0
        assert "ちっとも細かくないわよ！それと、ちゃんと目的も言いなさいな。"
    testcase d_0596:
        description "chapters/3/script-ch3_5.rpy:940 しょうがないなぁ、モンモンは。"
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "しょうがないなぁ、モンモンは。" timeout 60.0
        assert "しょうがないなぁ、モンモンは。"
    testcase d_0597:
        description "chapters/3/script-ch3_5.rpy:945 だから、モンモンって言わないでよっ！学院中ではやったらどう責任取ってくれるの？"
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "だから、モンモンって言わないでよっ！学院中ではやったらどう責任取ってくれるの？" timeout 60.0
        assert "だから、モンモンって言わないでよっ！学院中ではやったらどう責任取ってくれるの？"
    testcase d_0598:
        description "chapters/3/script-ch3_5.rpy:948 責任って……。まぁ、いいや。"
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "責任って……。まぁ、いいや。" timeout 60.0
        assert "責任って……。まぁ、いいや。"
    testcase d_0599:
        description "chapters/3/script-ch3_5.rpy:953 ルイズがどこにいるのかなって思って、探してただけなんだよね。"
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "ルイズがどこにいるのかなって思って、探してただけなんだよね。" timeout 60.0
        assert "ルイズがどこにいるのかなって思って、探してただけなんだよね。"
    testcase d_0600:
        description "chapters/3/script-ch3_5.rpy:959 あら、そうだったの。だったら、そう言いなさいよ。"
        $ qa_reset_state()
        run Jump("ch3_5_1335")
        advance until "あら、そうだったの。だったら、そう言いなさいよ。" timeout 60.0
        assert "あら、そうだったの。だったら、そう言いなさいよ。"
    testcase d_0601:
        description "chapters/3/script-ch3_5.rpy:968 それじゃあ俺、ルイズを探しに行かなきゃなんないから、これで……。"
        $ qa_reset_state()
        run Jump("ch3_5_1336")
        advance until "それじゃあ俺、ルイズを探しに行かなきゃなんないから、これで……。" timeout 60.0
        assert "それじゃあ俺、ルイズを探しに行かなきゃなんないから、これで……。"
    testcase d_0602:
        description "chapters/3/script-ch3_5.rpy:973 お役に立てなくてごめんなさいね。"
        $ qa_reset_state()
        run Jump("ch3_5_1336")
        advance until "お役に立てなくてごめんなさいね。" timeout 60.0
        assert "お役に立てなくてごめんなさいね。"
    testcase d_0603:
        description "chapters/3/script-ch3_5.rpy:992 やあ、サイト。そんな、深刻そうな顔でどうしたのかね？"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "やあ、サイト。そんな、深刻そうな顔でどうしたのかね？" timeout 60.0
        assert "やあ、サイト。そんな、深刻そうな顔でどうしたのかね？"
    testcase d_0604:
        description "chapters/3/script-ch3_5.rpy:997 やっぱり深刻そうな顔してる？"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "やっぱり深刻そうな顔してる？" timeout 60.0
        assert "やっぱり深刻そうな顔してる？"
    testcase d_0605:
        description "chapters/3/script-ch3_5.rpy:1002 ああ……。どうしたんだい？ぼくで良ければ相談にのるよ。"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "ああ……。どうしたんだい？ぼくで良ければ相談にのるよ。" timeout 60.0
        assert "ああ……。どうしたんだい？ぼくで良ければ相談にのるよ。"
    testcase d_0606:
        description "chapters/3/script-ch3_5.rpy:1007 いや、ルイズをどこかで見てないかなって思って。"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "いや、ルイズをどこかで見てないかなって思って。" timeout 60.0
        assert "いや、ルイズをどこかで見てないかなって思って。"
    testcase d_0607:
        description "chapters/3/script-ch3_5.rpy:1012 ルイズかい？少なくとも、ぼくがここに来てる間は、見ていないな……。"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "ルイズかい？少なくとも、ぼくがここに来てる間は、見ていないな……。" timeout 60.0
        assert "ルイズかい？少なくとも、ぼくがここに来てる間は、見ていないな……。"
    testcase d_0608:
        description "chapters/3/script-ch3_5.rpy:1015 ところでルイズがどうかしたのかい？"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "ところでルイズがどうかしたのかい？" timeout 60.0
        assert "ところでルイズがどうかしたのかい？"
    testcase d_0609:
        description "chapters/3/script-ch3_5.rpy:1018 実はな……。"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until "実はな……。" timeout 60.0
        assert "実はな……。"
    testcase d_0610:
        description "chapters/3/script-ch3_5.rpy:1036 春奈のことでちょっと相談をね……。"
        $ qa_reset_state()
        run Jump("ch3_5_1338")
        advance until "春奈のことでちょっと相談をね……。" timeout 60.0
        assert "春奈のことでちょっと相談をね……。"
    testcase d_0611:
        description "chapters/3/script-ch3_5.rpy:1042 相談？一体何が起きたんだい？"
        $ qa_reset_state()
        run Jump("ch3_5_1338")
        advance until "相談？一体何が起きたんだい？" timeout 60.0
        assert "相談？一体何が起きたんだい？"
    testcase d_0612:
        description "chapters/3/script-ch3_5.rpy:1047 い、いや、何も起きてないんだ。そんなに大したことじゃないよ。"
        $ qa_reset_state()
        run Jump("ch3_5_1338")
        advance until "い、いや、何も起きてないんだ。そんなに大したことじゃないよ。" timeout 60.0
        assert "い、いや、何も起きてないんだ。そんなに大したことじゃないよ。"
    testcase d_0613:
        description "chapters/3/script-ch3_5.rpy:1052 そうかい？ならいいんだが。"
        $ qa_reset_state()
        run Jump("ch3_5_1338")
        advance until "そうかい？ならいいんだが。" timeout 60.0
        assert "そうかい？ならいいんだが。"
    testcase d_0614:
        description "chapters/3/script-ch3_5.rpy:1065 いや、やっぱり気にしなくていいよ。"
        $ qa_reset_state()
        run Jump("ch3_5_1339")
        advance until "いや、やっぱり気にしなくていいよ。" timeout 60.0
        assert "いや、やっぱり気にしなくていいよ。"
    testcase d_0615:
        description "chapters/3/script-ch3_5.rpy:1070 つれないヤツだな、きみは。そんなこと言わずに、ぼくにも教えてくれたまえよ？"
        $ qa_reset_state()
        run Jump("ch3_5_1339")
        advance until "つれないヤツだな、きみは。そんなこと言わずに、ぼくにも教えてくれたまえよ？" timeout 60.0
        assert "つれないヤツだな、きみは。そんなこと言わずに、ぼくにも教えてくれたまえよ？"
    testcase d_0616:
        description "chapters/3/script-ch3_5.rpy:1075 わるいわるい。それほど大それたことじゃないんだ。今度また話すよ。"
        $ qa_reset_state()
        run Jump("ch3_5_1339")
        advance until "わるいわるい。それほど大それたことじゃないんだ。今度また話すよ。" timeout 60.0
        assert "わるいわるい。それほど大それたことじゃないんだ。今度また話すよ。"
    testcase d_0617:
        description "chapters/3/script-ch3_5.rpy:1080 そうかい？ならいいんだが。"
        $ qa_reset_state()
        run Jump("ch3_5_1339")
        advance until "そうかい？ならいいんだが。" timeout 60.0
        assert "そうかい？ならいいんだが。"
    testcase d_0618:
        description "chapters/3/script-ch3_5.rpy:1093 うん、ちょっと用があるだけ。"
        $ qa_reset_state()
        run Jump("ch3_5_1340")
        advance until "うん、ちょっと用があるだけ。" timeout 60.0
        assert "うん、ちょっと用があるだけ。"
    testcase d_0619:
        description "chapters/3/script-ch3_5.rpy:1099 ふむ、なるほどね。ぼくが間に入るほどの大事件ではなさそうだな。"
        $ qa_reset_state()
        run Jump("ch3_5_1340")
        advance until "ふむ、なるほどね。ぼくが間に入るほどの大事件ではなさそうだな。" timeout 60.0
        assert "ふむ、なるほどね。ぼくが間に入るほどの大事件ではなさそうだな。"
    testcase d_0620:
        description "chapters/3/script-ch3_5.rpy:1104 まあ、そんなところだよ。"
        $ qa_reset_state()
        run Jump("ch3_5_1340")
        advance until "まあ、そんなところだよ。" timeout 60.0
        assert "まあ、そんなところだよ。"
    testcase d_0621:
        description "chapters/3/script-ch3_5.rpy:1108 （面倒だから、　ギーシュには事情を説明しないでおこう）"
        $ qa_reset_state()
        run Jump("ch3_5_1340")
        advance until "（面倒だから、　ギーシュには事情を説明しないでおこう）" timeout 60.0
        assert "（面倒だから、　ギーシュには事情を説明しないでおこう）"
    testcase d_0622:
        description "chapters/3/script-ch3_5.rpy:1118 ところで、ギーシュ。こんなところでなにやってたんだ？"
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "ところで、ギーシュ。こんなところでなにやってたんだ？" timeout 60.0
        assert "ところで、ギーシュ。こんなところでなにやってたんだ？"
    testcase d_0623:
        description "chapters/3/script-ch3_5.rpy:1123 ぼくかい？ぼくは、普段まず見ることのない厨房に足を運ぶことで、社会を学んでいたのだよ。"
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "ぼくかい？ぼくは、普段まず見ることのない厨房に足を運ぶことで、社会を学んでいたのだよ。" timeout 60.0
        assert "ぼくかい？ぼくは、普段まず見ることのない厨房に足を運ぶことで、社会を学んでいたのだよ。"
    testcase d_0624:
        description "chapters/3/script-ch3_5.rpy:1126 ……なるほどねぇ。あっ、口の周りにソースが付いてるぞ。"
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "……なるほどねぇ。あっ、口の周りにソースが付いてるぞ。" timeout 60.0
        assert "……なるほどねぇ。あっ、口の周りにソースが付いてるぞ。"
    testcase d_0625:
        description "chapters/3/script-ch3_5.rpy:1131 なっ、何を馬鹿なっ！？……って、なにも付いてないじゃないか！？"
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "なっ、何を馬鹿なっ！？……って、なにも付いてないじゃないか！？" timeout 60.0
        assert "なっ、何を馬鹿なっ！？……って、なにも付いてないじゃないか！？"
    testcase d_0626:
        description "chapters/3/script-ch3_5.rpy:1136 冗談だよ、じょーだん。厨房で社会見学もいいけどさ、つまみ食いはほどほどにしとけよー。"
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "冗談だよ、じょーだん。厨房で社会見学もいいけどさ、つまみ食いはほどほどにしとけよー。" timeout 60.0
        assert "冗談だよ、じょーだん。厨房で社会見学もいいけどさ、つまみ食いはほどほどにしとけよー。"
    testcase d_0627:
        description "chapters/3/script-ch3_5.rpy:1139 何を言ってるんだね、きみはっ！つ、つまみ食いなんて、ぼくはしてないんだからなっ！"
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "何を言ってるんだね、きみはっ！つ、つまみ食いなんて、ぼくはしてないんだからなっ！" timeout 60.0
        assert "何を言ってるんだね、きみはっ！つ、つまみ食いなんて、ぼくはしてないんだからなっ！"
    testcase d_0628:
        description "chapters/3/script-ch3_5.rpy:1144 はいはい。分かった分かった。"
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "はいはい。分かった分かった。" timeout 60.0
        assert "はいはい。分かった分かった。"
    testcase d_0629:
        description "chapters/3/script-ch3_5.rpy:1149 それじゃあな。"
        $ qa_reset_state()
        run Jump("ch3_5_1341")
        advance until "それじゃあな。" timeout 60.0
        assert "それじゃあな。"
    testcase d_0630:
        description "chapters/3/script-ch3_6.rpy:25 あれ？ルイズ戻ってきてたんだ。"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "あれ？ルイズ戻ってきてたんだ。" timeout 60.0
        assert "あれ？ルイズ戻ってきてたんだ。"
    testcase d_0631:
        description "chapters/3/script-ch3_6.rpy:31 戻ってるわよ、悪い？"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "戻ってるわよ、悪い？" timeout 60.0
        assert "戻ってるわよ、悪い？"
    testcase d_0632:
        description "chapters/3/script-ch3_6.rpy:34 いや、別に悪いとかそういうことは……！？あれ、シエスタもいる……。仕事は？"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "いや、別に悪いとかそういうことは……！？あれ、シエスタもいる……。仕事は？" timeout 60.0
        assert "いや、別に悪いとかそういうことは……！？あれ、シエスタもいる……。仕事は？"
    testcase d_0633:
        description "chapters/3/script-ch3_6.rpy:40 今は仕事の合間なんです。"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "今は仕事の合間なんです。" timeout 60.0
        assert "今は仕事の合間なんです。"
    testcase d_0634:
        description "chapters/3/script-ch3_6.rpy:46 それに、キュルケにタバサまで？"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "それに、キュルケにタバサまで？" timeout 60.0
        assert "それに、キュルケにタバサまで？"
    testcase d_0635:
        description "chapters/3/script-ch3_6.rpy:52 あら、ダーリン。おじゃましてるわよ。"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "あら、ダーリン。おじゃましてるわよ。" timeout 60.0
        assert "あら、ダーリン。おじゃましてるわよ。"
    testcase d_0636:
        description "chapters/3/script-ch3_6.rpy:54 ……。"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0637:
        description "chapters/3/script-ch3_6.rpy:60 なあ、春奈。何もされていないか？"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "なあ、春奈。何もされていないか？" timeout 60.0
        assert "なあ、春奈。何もされていないか？"
    testcase d_0638:
        description "chapters/3/script-ch3_6.rpy:66 う、うん、とくには何も。"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "う、うん、とくには何も。" timeout 60.0
        assert "う、うん、とくには何も。"
    testcase d_0639:
        description "chapters/3/script-ch3_6.rpy:69 本当か？周りに気を使ったりしなくていいんだぞ？"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "本当か？周りに気を使ったりしなくていいんだぞ？" timeout 60.0
        assert "本当か？周りに気を使ったりしなくていいんだぞ？"
    testcase d_0640:
        description "chapters/3/script-ch3_6.rpy:75 失礼ね！何もしてないわよっ！"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "失礼ね！何もしてないわよっ！" timeout 60.0
        assert "失礼ね！何もしてないわよっ！"
    testcase d_0641:
        description "chapters/3/script-ch3_6.rpy:81 それならいいんだけど……。ところで、みんなで集まって、何をしようとしてるんだ？"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "それならいいんだけど……。ところで、みんなで集まって、何をしようとしてるんだ？" timeout 60.0
        assert "それならいいんだけど……。ところで、みんなで集まって、何をしようとしてるんだ？"
    testcase d_0642:
        description "chapters/3/script-ch3_6.rpy:87 あら、ダーリン。あたしのことが気になるのね？"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "あら、ダーリン。あたしのことが気になるのね？" timeout 60.0
        assert "あら、ダーリン。あたしのことが気になるのね？"
    testcase d_0643:
        description "chapters/3/script-ch3_6.rpy:90 そりゃあ、気になるっていうか……。"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "そりゃあ、気になるっていうか……。" timeout 60.0
        assert "そりゃあ、気になるっていうか……。"
    testcase d_0644:
        description "chapters/3/script-ch3_6.rpy:99 ルイズに何か用があるとか？"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "ルイズに何か用があるとか？" timeout 60.0
        assert "ルイズに何か用があるとか？"
    testcase d_0645:
        description "chapters/3/script-ch3_6.rpy:105 いやぁねぇ。別にルイズに用事なんてないわ。"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "いやぁねぇ。別にルイズに用事なんてないわ。" timeout 60.0
        assert "いやぁねぇ。別にルイズに用事なんてないわ。"
    testcase d_0646:
        description "chapters/3/script-ch3_6.rpy:111 じゃあどうして？"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "じゃあどうして？" timeout 60.0
        assert "じゃあどうして？"
    testcase d_0647:
        description "chapters/3/script-ch3_6.rpy:117 それはね……。"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "それはね……。" timeout 60.0
        assert "それはね……。"
    testcase d_0648:
        description "chapters/3/script-ch3_6.rpy:127 春奈を見に来たとか"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "春奈を見に来たとか" timeout 60.0
        assert "春奈を見に来たとか"
    testcase d_0649:
        description "chapters/3/script-ch3_6.rpy:133 半分は当たりかな。でも、違うの。あたしの本当の目的はね……。"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "半分は当たりかな。でも、違うの。あたしの本当の目的はね……。" timeout 60.0
        assert "半分は当たりかな。でも、違うの。あたしの本当の目的はね……。"
    testcase d_0650:
        description "chapters/3/script-ch3_6.rpy:143 まさか、オレに会いに来たとか…まあ、そんなわけないか。"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "まさか、オレに会いに来たとか…まあ、そんなわけないか。" timeout 60.0
        assert "まさか、オレに会いに来たとか…まあ、そんなわけないか。"
    testcase d_0651:
        description "chapters/3/script-ch3_6.rpy:149 もし、そうだったらどうする？"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "もし、そうだったらどうする？" timeout 60.0
        assert "もし、そうだったらどうする？"
    testcase d_0652:
        description "chapters/3/script-ch3_6.rpy:158 あ、いや、どうするって……。"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "あ、いや、どうするって……。" timeout 60.0
        assert "あ、いや、どうするって……。"
    testcase d_0653:
        description "chapters/3/script-ch3_6.rpy:164 ……。"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0654:
        description "chapters/3/script-ch3_6.rpy:170 分かったわ。あたしの目的はね……。"
        $ qa_reset_state()
        run Jump("ch3_6")
        advance until "分かったわ。あたしの目的はね……。" timeout 60.0
        assert "分かったわ。あたしの目的はね……。"
    testcase d_0655:
        description "chapters/3/script-ch3_6.rpy:183 ダーリンに会いたくて来たのーっ！"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "ダーリンに会いたくて来たのーっ！" timeout 60.0
        assert "ダーリンに会いたくて来たのーっ！"
    testcase d_0656:
        description "chapters/3/script-ch3_6.rpy:186 えっ!?"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "えっ!?" timeout 60.0
        assert "えっ!?"
    testcase d_0657:
        description "chapters/3/script-ch3_6.rpy:189 わわっ！？急に抱きつくなよー！"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "わわっ！？急に抱きつくなよー！" timeout 60.0
        assert "わわっ！？急に抱きつくなよー！"
    testcase d_0658:
        description "chapters/3/script-ch3_6.rpy:195 こっ、こらっ！離れなさい、サイトッ！！"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "こっ、こらっ！離れなさい、サイトッ！！" timeout 60.0
        assert "こっ、こらっ！離れなさい、サイトッ！！"
    testcase d_0659:
        description "chapters/3/script-ch3_6.rpy:198 ええっ、俺のせいっ！？今、目の前で見てたろ！！"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "ええっ、俺のせいっ！？今、目の前で見てたろ！！" timeout 60.0
        assert "ええっ、俺のせいっ！？今、目の前で見てたろ！！"
    testcase d_0660:
        description "chapters/3/script-ch3_6.rpy:201 う……、そうよねっ。キュルケ！一体これはどういうつもりなのよっ！"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "う……、そうよねっ。キュルケ！一体これはどういうつもりなのよっ！" timeout 60.0
        assert "う……、そうよねっ。キュルケ！一体これはどういうつもりなのよっ！"
    testcase d_0661:
        description "chapters/3/script-ch3_6.rpy:204 どういうつもりも何も、最初からこうするつもりだったんだけど。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "どういうつもりも何も、最初からこうするつもりだったんだけど。" timeout 60.0
        assert "どういうつもりも何も、最初からこうするつもりだったんだけど。"
    testcase d_0662:
        description "chapters/3/script-ch3_6.rpy:207 ……なんですってぇ！？"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "……なんですってぇ！？" timeout 60.0
        assert "……なんですってぇ！？"
    testcase d_0663:
        description "chapters/3/script-ch3_6.rpy:210 ねぇ、ハルナ。あなたはどうなのかしら？"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "ねぇ、ハルナ。あなたはどうなのかしら？" timeout 60.0
        assert "ねぇ、ハルナ。あなたはどうなのかしら？"
    testcase d_0664:
        description "chapters/3/script-ch3_6.rpy:213 わ、私ですか？"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "わ、私ですか？" timeout 60.0
        assert "わ、私ですか？"
    testcase d_0665:
        description "chapters/3/script-ch3_6.rpy:216 ダーリンにこーゆーこと、してみたくないの？"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "ダーリンにこーゆーこと、してみたくないの？" timeout 60.0
        assert "ダーリンにこーゆーこと、してみたくないの？"
    testcase d_0666:
        description "chapters/3/script-ch3_6.rpy:219 わ、私は……別に……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "わ、私は……別に……。" timeout 60.0
        assert "わ、私は……別に……。"
    testcase d_0667:
        description "chapters/3/script-ch3_6.rpy:222 そりゃそうよねぇ。病気をうつしてしまうかもしれないから、こんなことできないもんねぇ。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "そりゃそうよねぇ。病気をうつしてしまうかもしれないから、こんなことできないもんねぇ。" timeout 60.0
        assert "そりゃそうよねぇ。病気をうつしてしまうかもしれないから、こんなことできないもんねぇ。"
    testcase d_0668:
        description "chapters/3/script-ch3_6.rpy:225 ……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0669:
        description "chapters/3/script-ch3_6.rpy:228 愛する人を肌で感じるのって素敵よ……。ねぇ、サイト……あなたはどうなのかしら？"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "愛する人を肌で感じるのって素敵よ……。ねぇ、サイト……あなたはどうなのかしら？" timeout 60.0
        assert "愛する人を肌で感じるのって素敵よ……。ねぇ、サイト……あなたはどうなのかしら？"
    testcase d_0670:
        description "chapters/3/script-ch3_6.rpy:234 もがっ、ふごごっ……。い、息が……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "もがっ、ふごごっ……。い、息が……。" timeout 60.0
        assert "もがっ、ふごごっ……。い、息が……。"
    testcase d_0671:
        description "chapters/3/script-ch3_6.rpy:237 ねぇ、ダーリン……。こんなところにいつまでもいないで、あたしのお部屋へいらっしゃらない？"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "ねぇ、ダーリン……。こんなところにいつまでもいないで、あたしのお部屋へいらっしゃらない？" timeout 60.0
        assert "ねぇ、ダーリン……。こんなところにいつまでもいないで、あたしのお部屋へいらっしゃらない？"
    testcase d_0672:
        description "chapters/3/script-ch3_6.rpy:240 いや、そういうわけには……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "いや、そういうわけには……。" timeout 60.0
        assert "いや、そういうわけには……。"
    testcase d_0673:
        description "chapters/3/script-ch3_6.rpy:243 ……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0674:
        description "chapters/3/script-ch3_6.rpy:246 ハルナのためによくないわ。こんなに人がいちゃ、治る病気も治らなくなっちゃう。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "ハルナのためによくないわ。こんなに人がいちゃ、治る病気も治らなくなっちゃう。" timeout 60.0
        assert "ハルナのためによくないわ。こんなに人がいちゃ、治る病気も治らなくなっちゃう。"
    testcase d_0675:
        description "chapters/3/script-ch3_6.rpy:249 だから、ハルナが病気の間は、せめてダーリンだけでも、あたしの部屋で一緒に過ごせばいいのよ"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "だから、ハルナが病気の間は、せめてダーリンだけでも、あたしの部屋で一緒に過ごせばいいのよ……。" timeout 60.0
        assert "だから、ハルナが病気の間は、せめてダーリンだけでも、あたしの部屋で一緒に過ごせばいいのよ……。"
    testcase d_0676:
        description "chapters/3/script-ch3_6.rpy:252 でも俺、これでもルイズの使い魔だし……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "でも俺、これでもルイズの使い魔だし……。" timeout 60.0
        assert "でも俺、これでもルイズの使い魔だし……。"
    testcase d_0677:
        description "chapters/3/script-ch3_6.rpy:255 ルイズには、昼間ちゃんと仕えてればそれでいいじゃない。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "ルイズには、昼間ちゃんと仕えてればそれでいいじゃない。" timeout 60.0
        assert "ルイズには、昼間ちゃんと仕えてればそれでいいじゃない。"
    testcase d_0678:
        description "chapters/3/script-ch3_6.rpy:258 ……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0679:
        description "chapters/3/script-ch3_6.rpy:261 答えてくれないし……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "答えてくれないし……。" timeout 60.0
        assert "答えてくれないし……。"
    testcase d_0680:
        description "chapters/3/script-ch3_6.rpy:264 ルイズが何も言わないのは、黙認するって意味よ、きっと。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "ルイズが何も言わないのは、黙認するって意味よ、きっと。" timeout 60.0
        assert "ルイズが何も言わないのは、黙認するって意味よ、きっと。"
    testcase d_0681:
        description "chapters/3/script-ch3_6.rpy:267 はは、あはは……。どうしたもんかなぁ……？"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "はは、あはは……。どうしたもんかなぁ……？" timeout 60.0
        assert "はは、あはは……。どうしたもんかなぁ……？"
    testcase d_0682:
        description "chapters/3/script-ch3_6.rpy:270 ひょっとしてダーリンって、こういうことされるのって、嫌いなタイプなのかしら？今ここではっ"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "ひょっとしてダーリンって、こういうことされるのって、嫌いなタイプなのかしら？今ここではっきり答えて。" timeout 60.0
        assert "ひょっとしてダーリンって、こういうことされるのって、嫌いなタイプなのかしら？今ここではっきり答えて。"
    testcase d_0683:
        description "chapters/3/script-ch3_6.rpy:273 えーっと……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "えーっと……。" timeout 60.0
        assert "えーっと……。"
    testcase d_0684:
        description "chapters/3/script-ch3_6.rpy:279 嫌いだなんて……そんなことありません！"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "嫌いだなんて……そんなことありません！" timeout 60.0
        assert "嫌いだなんて……そんなことありません！"
    testcase d_0685:
        description "chapters/3/script-ch3_6.rpy:282 サーイトぉ～……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "サーイトぉ～……。" timeout 60.0
        assert "サーイトぉ～……。"
    testcase d_0686:
        description "chapters/3/script-ch3_6.rpy:288 い、いや、ルイズ。世の男性達を代表して客観的な返答をしただけで特に俺の感想ではないぞ。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "い、いや、ルイズ。世の男性達を代表して客観的な返答をしただけで特に俺の感想ではないぞ。" timeout 60.0
        assert "い、いや、ルイズ。世の男性達を代表して客観的な返答をしただけで特に俺の感想ではないぞ。"
    testcase d_0687:
        description "chapters/3/script-ch3_6.rpy:291 ふーん、ってことはサイトは男の子をやめてもいいってわけね。分かったわ。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "ふーん、ってことはサイトは男の子をやめてもいいってわけね。分かったわ。" timeout 60.0
        assert "ふーん、ってことはサイトは男の子をやめてもいいってわけね。分かったわ。"
    testcase d_0688:
        description "chapters/3/script-ch3_6.rpy:294 い、いや、待て。タンマ。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "い、いや、待て。タンマ。" timeout 60.0
        assert "い、いや、待て。タンマ。"
    testcase d_0689:
        description "chapters/3/script-ch3_6.rpy:301 胸でどうこうじゃなくて、むしろ……。それ以外の、ほら、何っていうか、それが……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "胸でどうこうじゃなくて、むしろ……。それ以外の、ほら、何っていうか、それが……。" timeout 60.0
        assert "胸でどうこうじゃなくて、むしろ……。それ以外の、ほら、何っていうか、それが……。"
    testcase d_0690:
        description "chapters/3/script-ch3_6.rpy:304 もう、ダーリンったら。もっと正直に言っていいのよ。たくさん教えてあげるのにぃ。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "もう、ダーリンったら。もっと正直に言っていいのよ。たくさん教えてあげるのにぃ。" timeout 60.0
        assert "もう、ダーリンったら。もっと正直に言っていいのよ。たくさん教えてあげるのにぃ。"
    testcase d_0691:
        description "chapters/3/script-ch3_6.rpy:310 そ、そうなんだぁ。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "そ、そうなんだぁ。" timeout 60.0
        assert "そ、そうなんだぁ。"
    testcase d_0692:
        description "chapters/3/script-ch3_6.rpy:313 ……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0693:
        description "chapters/3/script-ch3_6.rpy:319 ……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0694:
        description "chapters/3/script-ch3_6.rpy:325 ……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0695:
        description "chapters/3/script-ch3_6.rpy:331 ……はっ！？みんなからの視線が厳しい……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "……はっ！？みんなからの視線が厳しい……。" timeout 60.0
        assert "……はっ！？みんなからの視線が厳しい……。"
    testcase d_0696:
        description "chapters/3/script-ch3_6.rpy:334 ……不潔。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "……不潔。" timeout 60.0
        assert "……不潔。"
    testcase d_0697:
        description "chapters/3/script-ch3_6.rpy:341 俺、別に胸で人を見てるわけじゃないし。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "俺、別に胸で人を見てるわけじゃないし。" timeout 60.0
        assert "俺、別に胸で人を見てるわけじゃないし。"
    testcase d_0698:
        description "chapters/3/script-ch3_6.rpy:344 サイト……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "サイト……。" timeout 60.0
        assert "サイト……。"
    testcase d_0699:
        description "chapters/3/script-ch3_6.rpy:347 平賀くん……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "平賀くん……。" timeout 60.0
        assert "平賀くん……。"
    testcase d_0700:
        description "chapters/3/script-ch3_6.rpy:352 ……嬉しい。そんな風に言ってくれたのって、ダーリンが初めて……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "……嬉しい。そんな風に言ってくれたのって、ダーリンが初めて……。" timeout 60.0
        assert "……嬉しい。そんな風に言ってくれたのって、ダーリンが初めて……。"
    testcase d_0701:
        description "chapters/3/script-ch3_6.rpy:358 あたしに言い寄ってくる男どもって、まず胸ありきって感じだったし。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "あたしに言い寄ってくる男どもって、まず胸ありきって感じだったし。" timeout 60.0
        assert "あたしに言い寄ってくる男どもって、まず胸ありきって感じだったし。"
    testcase d_0702:
        description "chapters/3/script-ch3_6.rpy:361 いや、その……。"
        $ qa_reset_state()
        run Jump("ch3_6_187")
        advance until "いや、その……。" timeout 60.0
        assert "いや、その……。"
    testcase d_0703:
        description "chapters/3/script-ch3_6.rpy:370 まあいいわ。こうなったら、ダーリンのこと、もっともーっと愛しちゃおーっと。"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "まあいいわ。こうなったら、ダーリンのこと、もっともーっと愛しちゃおーっと。" timeout 60.0
        assert "まあいいわ。こうなったら、ダーリンのこと、もっともーっと愛しちゃおーっと。"
    testcase d_0704:
        description "chapters/3/script-ch3_6.rpy:376 ふご、ふごご……。く、苦しいって……息が……。"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "ふご、ふごご……。く、苦しいって……息が……。" timeout 60.0
        assert "ふご、ふごご……。く、苦しいって……息が……。"
    testcase d_0705:
        description "chapters/3/script-ch3_6.rpy:379 え～っと……。"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "え～っと……。" timeout 60.0
        assert "え～っと……。"
    testcase d_0706:
        description "chapters/3/script-ch3_6.rpy:382 ちょっとキュルケ、あなたいい加減にしなさいよ！黙っていればいつまでもイチャイチャと！"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "ちょっとキュルケ、あなたいい加減にしなさいよ！黙っていればいつまでもイチャイチャと！" timeout 60.0
        assert "ちょっとキュルケ、あなたいい加減にしなさいよ！黙っていればいつまでもイチャイチャと！"
    testcase d_0707:
        description "chapters/3/script-ch3_6.rpy:385 あらー？もしかして、嫉妬してるの？"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "あらー？もしかして、嫉妬してるの？" timeout 60.0
        assert "あらー？もしかして、嫉妬してるの？"
    testcase d_0708:
        description "chapters/3/script-ch3_6.rpy:388 だ、誰が、何に嫉妬してるですってぇ……。"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "だ、誰が、何に嫉妬してるですってぇ……。" timeout 60.0
        assert "だ、誰が、何に嫉妬してるですってぇ……。"
    testcase d_0709:
        description "chapters/3/script-ch3_6.rpy:391 ダーリンが好きなのは、大きい胸。当然、あなたにはついていないものよ。それに嫉妬してるんで"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "ダーリンが好きなのは、大きい胸。当然、あなたにはついていないものよ。それに嫉妬してるんでしょ？" timeout 60.0
        assert "ダーリンが好きなのは、大きい胸。当然、あなたにはついていないものよ。それに嫉妬してるんでしょ？"
    testcase d_0710:
        description "chapters/3/script-ch3_6.rpy:394 なんですってぇ～……。"
        $ qa_reset_state()
        run Jump("ch3_6_191")
        advance until "なんですってぇ～……。" timeout 60.0
        assert "なんですってぇ～……。"
    testcase d_0711:
        description "chapters/3/script-ch3_6.rpy:412 サ～イトぉ～～ッ……。あなた、いつまでそうしてるつもりなの～？"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "サ～イトぉ～～ッ……。あなた、いつまでそうしてるつもりなの～？" timeout 60.0
        assert "サ～イトぉ～～ッ……。あなた、いつまでそうしてるつもりなの～？"
    testcase d_0712:
        description "chapters/3/script-ch3_6.rpy:415 ひぃっ！？怒りの矛先が俺にぃぃ～っ！！"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "ひぃっ！？怒りの矛先が俺にぃぃ～っ！！" timeout 60.0
        assert "ひぃっ！？怒りの矛先が俺にぃぃ～っ！！"
    testcase d_0713:
        description "chapters/3/script-ch3_6.rpy:418 ご、ごめんキュルケ。もう放してっ！"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "ご、ごめんキュルケ。もう放してっ！" timeout 60.0
        assert "ご、ごめんキュルケ。もう放してっ！"
    testcase d_0714:
        description "chapters/3/script-ch3_6.rpy:424 んもぅ……。もっと、ダーリンを感じていたかったのに。"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "んもぅ……。もっと、ダーリンを感じていたかったのに。" timeout 60.0
        assert "んもぅ……。もっと、ダーリンを感じていたかったのに。"
    testcase d_0715:
        description "chapters/3/script-ch3_6.rpy:430 キュルケが作戦だって言うから、我慢に我慢を重ねてきたけど、もう限界っ！"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "キュルケが作戦だって言うから、我慢に我慢を重ねてきたけど、もう限界っ！" timeout 60.0
        assert "キュルケが作戦だって言うから、我慢に我慢を重ねてきたけど、もう限界っ！"
    testcase d_0716:
        description "chapters/3/script-ch3_6.rpy:436 この前の決闘。うやむやにしてたけど、勝負をつける時が来たみたいねっ！"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "この前の決闘。うやむやにしてたけど、勝負をつける時が来たみたいねっ！" timeout 60.0
        assert "この前の決闘。うやむやにしてたけど、勝負をつける時が来たみたいねっ！"
    testcase d_0717:
        description "chapters/3/script-ch3_6.rpy:442 あら？決闘なんて、あたしはいつだって構わないわよ。なんなら、今すぐする？"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "あら？決闘なんて、あたしはいつだって構わないわよ。なんなら、今すぐする？" timeout 60.0
        assert "あら？決闘なんて、あたしはいつだって構わないわよ。なんなら、今すぐする？"
    testcase d_0718:
        description "chapters/3/script-ch3_6.rpy:448 望むところよ！"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "望むところよ！" timeout 60.0
        assert "望むところよ！"
    testcase d_0719:
        description "chapters/3/script-ch3_6.rpy:454 お二人ともいけませんっ！貴族同士の決闘は、認められてはいないんですよっ！"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "お二人ともいけませんっ！貴族同士の決闘は、認められてはいないんですよっ！" timeout 60.0
        assert "お二人ともいけませんっ！貴族同士の決闘は、認められてはいないんですよっ！"
    testcase d_0720:
        description "chapters/3/script-ch3_6.rpy:460 これはね、貴族として戦うんじゃないの。女の子としての威信をかけて戦うからいいのよっ！"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "これはね、貴族として戦うんじゃないの。女の子としての威信をかけて戦うからいいのよっ！" timeout 60.0
        assert "これはね、貴族として戦うんじゃないの。女の子としての威信をかけて戦うからいいのよっ！"
    testcase d_0721:
        description "chapters/3/script-ch3_6.rpy:463 そんなのめちゃくちゃです！ミス・ヴァリエール！！"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "そんなのめちゃくちゃです！ミス・ヴァリエール！！" timeout 60.0
        assert "そんなのめちゃくちゃです！ミス・ヴァリエール！！"
    testcase d_0722:
        description "chapters/3/script-ch3_6.rpy:469 サイトさんからも、お二人に決闘をやめるように言ってあげてください。"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "サイトさんからも、お二人に決闘をやめるように言ってあげてください。" timeout 60.0
        assert "サイトさんからも、お二人に決闘をやめるように言ってあげてください。"
    testcase d_0723:
        description "chapters/3/script-ch3_6.rpy:475 そうだな……。"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until "そうだな……。" timeout 60.0
        assert "そうだな……。"
    testcase d_0724:
        description "chapters/3/script-ch3_7.rpy:23 でも、俺の言うことなんて聞かないよ。"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "でも、俺の言うことなんて聞かないよ。" timeout 60.0
        assert "でも、俺の言うことなんて聞かないよ。"
    testcase d_0725:
        description "chapters/3/script-ch3_7.rpy:29 そんなこと、やってみなければ分からないじゃないですか！"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "そんなこと、やってみなければ分からないじゃないですか！" timeout 60.0
        assert "そんなこと、やってみなければ分からないじゃないですか！"
    testcase d_0726:
        description "chapters/3/script-ch3_7.rpy:35 分かったよ……。"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "分かったよ……。" timeout 60.0
        assert "分かったよ……。"
    testcase d_0727:
        description "chapters/3/script-ch3_7.rpy:41 ルイズ、決闘なんてやめろ！第一、怪我したらどうするんだ。"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "ルイズ、決闘なんてやめろ！第一、怪我したらどうするんだ。" timeout 60.0
        assert "ルイズ、決闘なんてやめろ！第一、怪我したらどうするんだ。"
    testcase d_0728:
        description "chapters/3/script-ch3_7.rpy:47 怪我ですって？あなた、わたしの使い魔のクセに、わたしが負けるとでも思ってるの？"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "怪我ですって？あなた、わたしの使い魔のクセに、わたしが負けるとでも思ってるの？" timeout 60.0
        assert "怪我ですって？あなた、わたしの使い魔のクセに、わたしが負けるとでも思ってるの？"
    testcase d_0729:
        description "chapters/3/script-ch3_7.rpy:53 いや、そういう意味じゃなくて……。"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "いや、そういう意味じゃなくて……。" timeout 60.0
        assert "いや、そういう意味じゃなくて……。"
    testcase d_0730:
        description "chapters/3/script-ch3_7.rpy:56 だいたい、サイトは何が原因でこんなことになってるのか分かってるの？"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "だいたい、サイトは何が原因でこんなことになってるのか分かってるの？" timeout 60.0
        assert "だいたい、サイトは何が原因でこんなことになってるのか分かってるの？"
    testcase d_0731:
        description "chapters/3/script-ch3_7.rpy:62 えーっと……胸の大きさのこと？"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "えーっと……胸の大きさのこと？" timeout 60.0
        assert "えーっと……胸の大きさのこと？"
    testcase d_0732:
        description "chapters/3/script-ch3_7.rpy:68 ばっかじゃないのっ！もう、サイトは引っ込んでて！"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "ばっかじゃないのっ！もう、サイトは引っ込んでて！" timeout 60.0
        assert "ばっかじゃないのっ！もう、サイトは引っ込んでて！"
    testcase d_0733:
        description "chapters/3/script-ch3_7.rpy:77 は、はい……。"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "は、はい……。" timeout 60.0
        assert "は、はい……。"
    testcase d_0734:
        description "chapters/3/script-ch3_7.rpy:83 サイトさんの馬鹿……。"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "サイトさんの馬鹿……。" timeout 60.0
        assert "サイトさんの馬鹿……。"
    testcase d_0735:
        description "chapters/3/script-ch3_7.rpy:92 えーっ？"
        $ qa_reset_state()
        run Jump("ch3_7_193")
        advance until "えーっ？" timeout 60.0
        assert "えーっ？"
    testcase d_0736:
        description "chapters/3/script-ch3_7.rpy:103 女の子が決闘しちゃまずいもんな。"
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "女の子が決闘しちゃまずいもんな。" timeout 60.0
        assert "女の子が決闘しちゃまずいもんな。"
    testcase d_0737:
        description "chapters/3/script-ch3_7.rpy:109 はい！決闘なんてよくないです。"
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "はい！決闘なんてよくないです。" timeout 60.0
        assert "はい！決闘なんてよくないです。"
    testcase d_0738:
        description "chapters/3/script-ch3_7.rpy:118 ルイズ、決闘なんてやめろ！何の得にもならないだろ？"
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "ルイズ、決闘なんてやめろ！何の得にもならないだろ？" timeout 60.0
        assert "ルイズ、決闘なんてやめろ！何の得にもならないだろ？"
    testcase d_0739:
        description "chapters/3/script-ch3_7.rpy:124 あんたねぇ……。元を正せば、全部……。"
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "あんたねぇ……。元を正せば、全部……。" timeout 60.0
        assert "あんたねぇ……。元を正せば、全部……。"
    testcase d_0740:
        description "chapters/3/script-ch3_7.rpy:133 ……ううん。それだけでもないわね。"
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "……ううん。それだけでもないわね。" timeout 60.0
        assert "……ううん。それだけでもないわね。"
    testcase d_0741:
        description "chapters/3/script-ch3_7.rpy:139 サイトが来る前から、キュルケとは一度、勝負しなくちゃならないって思ってたの。だから、サイ"
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "サイトが来る前から、キュルケとは一度、勝負しなくちゃならないって思ってたの。だから、サイトは黙ってて。" timeout 60.0
        assert "サイトが来る前から、キュルケとは一度、勝負しなくちゃならないって思ってたの。だから、サイトは黙ってて。"
    testcase d_0742:
        description "chapters/3/script-ch3_7.rpy:145 ……ダメか。この２人の争いって、そんなに根深いものだったのか。"
        $ qa_reset_state()
        run Jump("ch3_7_194")
        advance until "……ダメか。この２人の争いって、そんなに根深いものだったのか。" timeout 60.0
        assert "……ダメか。この２人の争いって、そんなに根深いものだったのか。"
    testcase d_0743:
        description "chapters/3/script-ch3_7.rpy:156 お互いが納得行くまでやらせれば？"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "お互いが納得行くまでやらせれば？" timeout 60.0
        assert "お互いが納得行くまでやらせれば？"
    testcase d_0744:
        description "chapters/3/script-ch3_7.rpy:162 そんな、サイトさん……。"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "そんな、サイトさん……。" timeout 60.0
        assert "そんな、サイトさん……。"
    testcase d_0745:
        description "chapters/3/script-ch3_7.rpy:168 お互い、納得の行くまでやらないとさ。わだかまりって消えないものだろ？"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "お互い、納得の行くまでやらないとさ。わだかまりって消えないものだろ？" timeout 60.0
        assert "お互い、納得の行くまでやらないとさ。わだかまりって消えないものだろ？"
    testcase d_0746:
        description "chapters/3/script-ch3_7.rpy:174 ですが、貴族同士の決闘ですよ？怪我だけでは済みません……。"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "ですが、貴族同士の決闘ですよ？怪我だけでは済みません……。" timeout 60.0
        assert "ですが、貴族同士の決闘ですよ？怪我だけでは済みません……。"
    testcase d_0747:
        description "chapters/3/script-ch3_7.rpy:180 うーん……。"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "うーん……。" timeout 60.0
        assert "うーん……。"
    testcase d_0748:
        description "chapters/3/script-ch3_7.rpy:186 なあ、２人とも。やっぱり決闘はやめた方が……。"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "なあ、２人とも。やっぱり決闘はやめた方が……。" timeout 60.0
        assert "なあ、２人とも。やっぱり決闘はやめた方が……。"
    testcase d_0749:
        description "chapters/3/script-ch3_7.rpy:192 サイトは黙ってて！もう戦うって決めたんだから！"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "サイトは黙ってて！もう戦うって決めたんだから！" timeout 60.0
        assert "サイトは黙ってて！もう戦うって決めたんだから！"
    testcase d_0750:
        description "chapters/3/script-ch3_7.rpy:198 こりゃ、ダメだ。とても止められそうにないよ。"
        $ qa_reset_state()
        run Jump("ch3_7_195")
        advance until "こりゃ、ダメだ。とても止められそうにないよ。" timeout 60.0
        assert "こりゃ、ダメだ。とても止められそうにないよ。"
    testcase d_0751:
        description "chapters/3/script-ch3_7.rpy:209 ねぇ、キュルケ。外野がうるさいから、外へ出ない？"
        $ qa_reset_state()
        run Jump("ch3_7_196")
        advance until "ねぇ、キュルケ。外野がうるさいから、外へ出ない？" timeout 60.0
        assert "ねぇ、キュルケ。外野がうるさいから、外へ出ない？"
    testcase d_0752:
        description "chapters/3/script-ch3_7.rpy:212 ええ、いいわよ。部屋までボロボロにしちゃったら、気が引けるものね。"
        $ qa_reset_state()
        run Jump("ch3_7_196")
        advance until "ええ、いいわよ。部屋までボロボロにしちゃったら、気が引けるものね。" timeout 60.0
        assert "ええ、いいわよ。部屋までボロボロにしちゃったら、気が引けるものね。"
    testcase d_0753:
        description "chapters/3/script-ch3_7.rpy:218 ふん！今のうちに好きなだけ言ってなさいよ！"
        $ qa_reset_state()
        run Jump("ch3_7_196")
        advance until "ふん！今のうちに好きなだけ言ってなさいよ！" timeout 60.0
        assert "ふん！今のうちに好きなだけ言ってなさいよ！"
    testcase d_0754:
        description "chapters/3/script-ch3_7.rpy:225 あっ！お二人とも待ってくださーい！"
        $ qa_reset_state()
        run Jump("ch3_7_196")
        advance until "あっ！お二人とも待ってくださーい！" timeout 60.0
        assert "あっ！お二人とも待ってくださーい！"
    testcase d_0755:
        description "chapters/3/script-ch3_7.rpy:242 ねえ、平賀くん……。決闘するって言ってたけど、大丈夫なの？"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "ねえ、平賀くん……。決闘するって言ってたけど、大丈夫なの？" timeout 60.0
        assert "ねえ、平賀くん……。決闘するって言ってたけど、大丈夫なの？"
    testcase d_0756:
        description "chapters/3/script-ch3_7.rpy:248 いや、駄目だろ。どうやって止めたらいいんだろう……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "いや、駄目だろ。どうやって止めたらいいんだろう……。" timeout 60.0
        assert "いや、駄目だろ。どうやって止めたらいいんだろう……。"
    testcase d_0757:
        description "chapters/3/script-ch3_7.rpy:254 それにしても、あの２人が本気で決闘するだなんてなぁ……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "それにしても、あの２人が本気で決闘するだなんてなぁ……。" timeout 60.0
        assert "それにしても、あの２人が本気で決闘するだなんてなぁ……。"
    testcase d_0758:
        description "chapters/3/script-ch3_7.rpy:257 俺がこっちに来る前から２人とも仲が悪かったって言ってたし、積もり積もった結果なのかもな。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "俺がこっちに来る前から２人とも仲が悪かったって言ってたし、積もり積もった結果なのかもな。" timeout 60.0
        assert "俺がこっちに来る前から２人とも仲が悪かったって言ってたし、積もり積もった結果なのかもな。"
    testcase d_0759:
        description "chapters/3/script-ch3_7.rpy:260 そ、そうなんだ……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "そ、そうなんだ……。" timeout 60.0
        assert "そ、そうなんだ……。"
    testcase d_0760:
        description "chapters/3/script-ch3_7.rpy:266 ......いい。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "......いい。" timeout 60.0
        assert "......いい。"
    testcase d_0761:
        description "chapters/3/script-ch3_7.rpy:272 な……！"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0762:
        description "chapters/3/script-ch3_7.rpy:278 悪いのは全部あなた。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "悪いのは全部あなた。" timeout 60.0
        assert "悪いのは全部あなた。"
    testcase d_0763:
        description "chapters/3/script-ch3_7.rpy:284 えっ、なんで俺が！？"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "えっ、なんで俺が！？" timeout 60.0
        assert "えっ、なんで俺が！？"
    testcase d_0764:
        description "chapters/3/script-ch3_7.rpy:289 ……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0765:
        description "chapters/3/script-ch3_7.rpy:295 なんか言ってくれよーっ！"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "なんか言ってくれよーっ！" timeout 60.0
        assert "なんか言ってくれよーっ！"
    testcase d_0766:
        description "chapters/3/script-ch3_7.rpy:298 それから……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "それから……。" timeout 60.0
        assert "それから……。"
    testcase d_0767:
        description "chapters/3/script-ch3_7.rpy:304 わ、私ですか？"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "わ、私ですか？" timeout 60.0
        assert "わ、私ですか？"
    testcase d_0768:
        description "chapters/3/script-ch3_7.rpy:310 あなた……意地、張りすぎ。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "あなた……意地、張りすぎ。" timeout 60.0
        assert "あなた……意地、張りすぎ。"
    testcase d_0769:
        description "chapters/3/script-ch3_7.rpy:316 ……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0770:
        description "chapters/3/script-ch3_7.rpy:322 おいおいタバサ、春奈が意地張りすぎって、どういうことだよ？"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "おいおいタバサ、春奈が意地張りすぎって、どういうことだよ？" timeout 60.0
        assert "おいおいタバサ、春奈が意地張りすぎって、どういうことだよ？"
    testcase d_0771:
        description "chapters/3/script-ch3_7.rpy:327 ……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0772:
        description "chapters/3/script-ch3_7.rpy:333 ねえ、平賀くん……。私、謝らなきゃならないことがあるの。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "ねえ、平賀くん……。私、謝らなきゃならないことがあるの。" timeout 60.0
        assert "ねえ、平賀くん……。私、謝らなきゃならないことがあるの。"
    testcase d_0773:
        description "chapters/3/script-ch3_7.rpy:339 なんだよ、急に……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "なんだよ、急に……。" timeout 60.0
        assert "なんだよ、急に……。"
    testcase d_0774:
        description "chapters/3/script-ch3_7.rpy:345 今まで看病してもらってたけど……。実は病気っていうのはウソだったの。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "今まで看病してもらってたけど……。実は病気っていうのはウソだったの。" timeout 60.0
        assert "今まで看病してもらってたけど……。実は病気っていうのはウソだったの。"
    testcase d_0775:
        description "chapters/3/script-ch3_7.rpy:351 えっ、仮病ってこと？……本当に？"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "えっ、仮病ってこと？……本当に？" timeout 60.0
        assert "えっ、仮病ってこと？……本当に？"
    testcase d_0776:
        description "chapters/3/script-ch3_7.rpy:354 うん、本当……。そりゃ、最初の一日は具合が悪かったけど……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "うん、本当……。そりゃ、最初の一日は具合が悪かったけど……。" timeout 60.0
        assert "うん、本当……。そりゃ、最初の一日は具合が悪かったけど……。"
    testcase d_0777:
        description "chapters/3/script-ch3_7.rpy:357 その次の日からはびっくりするくらい体調が良くなって……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "その次の日からはびっくりするくらい体調が良くなって……。" timeout 60.0
        assert "その次の日からはびっくりするくらい体調が良くなって……。"
    testcase d_0778:
        description "chapters/3/script-ch3_7.rpy:360 でも、平賀くんがやさしくしてくれるから、それに甘えちゃって……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "でも、平賀くんがやさしくしてくれるから、それに甘えちゃって……。" timeout 60.0
        assert "でも、平賀くんがやさしくしてくれるから、それに甘えちゃって……。"
    testcase d_0779:
        description "chapters/3/script-ch3_7.rpy:366 そうなんだ......。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "そうなんだ......。" timeout 60.0
        assert "そうなんだ......。"
    testcase d_0780:
        description "chapters/3/script-ch3_7.rpy:369 ごめんね、平賀くん。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "ごめんね、平賀くん。" timeout 60.0
        assert "ごめんね、平賀くん。"
    testcase d_0781:
        description "chapters/3/script-ch3_7.rpy:378 ごめん、ちょっとショック……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "ごめん、ちょっとショック……。" timeout 60.0
        assert "ごめん、ちょっとショック……。"
    testcase d_0782:
        description "chapters/3/script-ch3_7.rpy:382 平賀くん、ごめんなさい……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "平賀くん、ごめんなさい……。" timeout 60.0
        assert "平賀くん、ごめんなさい……。"
    testcase d_0783:
        description "chapters/3/script-ch3_7.rpy:388 いや、気づかなかった俺も悪いし。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "いや、気づかなかった俺も悪いし。" timeout 60.0
        assert "いや、気づかなかった俺も悪いし。"
    testcase d_0784:
        description "chapters/3/script-ch3_7.rpy:391 本当にごめんなさい。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "本当にごめんなさい。" timeout 60.0
        assert "本当にごめんなさい。"
    testcase d_0785:
        description "chapters/3/script-ch3_7.rpy:402 でも、本当に病気じゃなくて良かった。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "でも、本当に病気じゃなくて良かった。" timeout 60.0
        assert "でも、本当に病気じゃなくて良かった。"
    testcase d_0786:
        description "chapters/3/script-ch3_7.rpy:406 ……怒ってない？"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "……怒ってない？" timeout 60.0
        assert "……怒ってない？"
    testcase d_0787:
        description "chapters/3/script-ch3_7.rpy:409 んー、そりゃちょっとはね。でもさ、俺は春奈が病気じゃなかったことの方が嬉しいんだよね。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "んー、そりゃちょっとはね。でもさ、俺は春奈が病気じゃなかったことの方が嬉しいんだよね。" timeout 60.0
        assert "んー、そりゃちょっとはね。でもさ、俺は春奈が病気じゃなかったことの方が嬉しいんだよね。"
    testcase d_0788:
        description "chapters/3/script-ch3_7.rpy:415 やっぱり、なんだかんだ言っても病気よりも健康の方がいいもんな。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "やっぱり、なんだかんだ言っても病気よりも健康の方がいいもんな。" timeout 60.0
        assert "やっぱり、なんだかんだ言っても病気よりも健康の方がいいもんな。"
    testcase d_0789:
        description "chapters/3/script-ch3_7.rpy:421 平賀くん……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "平賀くん……。" timeout 60.0
        assert "平賀くん……。"
    testcase d_0790:
        description "chapters/3/script-ch3_7.rpy:434 俺のことなら、気にしなくていいよ。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "俺のことなら、気にしなくていいよ。" timeout 60.0
        assert "俺のことなら、気にしなくていいよ。"
    testcase d_0791:
        description "chapters/3/script-ch3_7.rpy:437 春奈のことを看病したり面倒みてたのは、別に病気ってだけでみてたんじゃないんだからさ。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "春奈のことを看病したり面倒みてたのは、別に病気ってだけでみてたんじゃないんだからさ。" timeout 60.0
        assert "春奈のことを看病したり面倒みてたのは、別に病気ってだけでみてたんじゃないんだからさ。"
    testcase d_0792:
        description "chapters/3/script-ch3_7.rpy:443 知らない人じゃないんだ。きっと、病気じゃなくても面倒をみてたと思う。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "知らない人じゃないんだ。きっと、病気じゃなくても面倒をみてたと思う。" timeout 60.0
        assert "知らない人じゃないんだ。きっと、病気じゃなくても面倒をみてたと思う。"
    testcase d_0793:
        description "chapters/3/script-ch3_7.rpy:449 平賀くん……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until "平賀くん……。" timeout 60.0
        assert "平賀くん……。"
    testcase d_0794:
        description "chapters/3/script-ch3_7.rpy:459 じゃあさ、ひょっとして……。シエスタが部屋を暑くしたり、キュルケが春奈を挑発してたのって"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "じゃあさ、ひょっとして……。シエスタが部屋を暑くしたり、キュルケが春奈を挑発してたのって……？" timeout 60.0
        assert "じゃあさ、ひょっとして……。シエスタが部屋を暑くしたり、キュルケが春奈を挑発してたのって……？"
    testcase d_0795:
        description "chapters/3/script-ch3_7.rpy:463 たぶん、私が仮病だって白状させるためだと思う。でも、私も強情だったし……。"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "たぶん、私が仮病だって白状させるためだと思う。でも、私も強情だったし……。" timeout 60.0
        assert "たぶん、私が仮病だって白状させるためだと思う。でも、私も強情だったし……。"
    testcase d_0796:
        description "chapters/3/script-ch3_7.rpy:469 そっか……。そりゃ、タバサが言ったとおり、仮病だって気づかなかった俺が悪いな。"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "そっか……。そりゃ、タバサが言ったとおり、仮病だって気づかなかった俺が悪いな。" timeout 60.0
        assert "そっか……。そりゃ、タバサが言ったとおり、仮病だって気づかなかった俺が悪いな。"
    testcase d_0797:
        description "chapters/3/script-ch3_7.rpy:475 ううん、平賀くんは悪くないよ。悪いのは、仮病を使って平賀くんからの好意に甘えてた私……。"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "ううん、平賀くんは悪くないよ。悪いのは、仮病を使って平賀くんからの好意に甘えてた私……。" timeout 60.0
        assert "ううん、平賀くんは悪くないよ。悪いのは、仮病を使って平賀くんからの好意に甘えてた私……。"
    testcase d_0798:
        description "chapters/3/script-ch3_7.rpy:481 なあ、タバサ。もしかして、春奈の仮病に気づいてなかったのって、俺だけ？"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "なあ、タバサ。もしかして、春奈の仮病に気づいてなかったのって、俺だけ？" timeout 60.0
        assert "なあ、タバサ。もしかして、春奈の仮病に気づいてなかったのって、俺だけ？"
    testcase d_0799:
        description "chapters/3/script-ch3_7.rpy:487 ……あなただけ。"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "……あなただけ。" timeout 60.0
        assert "……あなただけ。"
    testcase d_0800:
        description "chapters/3/script-ch3_7.rpy:493 そうだったんだ……。"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "そうだったんだ……。" timeout 60.0
        assert "そうだったんだ……。"
    testcase d_0801:
        description "chapters/3/script-ch3_7.rpy:499 急ぐ。"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "急ぐ。" timeout 60.0
        assert "急ぐ。"
    testcase d_0802:
        description "chapters/3/script-ch3_7.rpy:505 急ぐって……。あっ、そうか！今すぐルイズ達の決闘を止めに行かなきゃ！！"
        $ qa_reset_state()
        run Jump("ch3_7_201")
        advance until "急ぐって……。あっ、そうか！今すぐルイズ達の決闘を止めに行かなきゃ！！" timeout 60.0
        assert "急ぐって……。あっ、そうか！今すぐルイズ達の決闘を止めに行かなきゃ！！"
    testcase d_0803:
        description "chapters/3/script-ch3_7.rpy:519 ねえ、ルイズさん達の決闘を止めに行くのはいいけど、どこでやってるか場所は知ってるの？"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "ねえ、ルイズさん達の決闘を止めに行くのはいいけど、どこでやってるか場所は知ってるの？" timeout 60.0
        assert "ねえ、ルイズさん達の決闘を止めに行くのはいいけど、どこでやってるか場所は知ってるの？"
    testcase d_0804:
        description "chapters/3/script-ch3_7.rpy:525 たぶん、中庭。"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "たぶん、中庭。" timeout 60.0
        assert "たぶん、中庭。"
    testcase d_0805:
        description "chapters/3/script-ch3_7.rpy:531 そうだろうなぁ……。さて、どうやって止めよう。"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "そうだろうなぁ……。さて、どうやって止めよう。" timeout 60.0
        assert "そうだろうなぁ……。さて、どうやって止めよう。"
    testcase d_0806:
        description "chapters/3/script-ch3_7.rpy:537 大丈夫、魔法はわたしが止める。あなた達は説明。"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "大丈夫、魔法はわたしが止める。あなた達は説明。" timeout 60.0
        assert "大丈夫、魔法はわたしが止める。あなた達は説明。"
    testcase d_0807:
        description "chapters/3/script-ch3_7.rpy:543 分かった。"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "分かった。" timeout 60.0
        assert "分かった。"
    testcase d_0808:
        description "chapters/3/script-ch3_7.rpy:549 ねぇ、平賀くん。"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "ねぇ、平賀くん。" timeout 60.0
        assert "ねぇ、平賀くん。"
    testcase d_0809:
        description "chapters/3/script-ch3_7.rpy:552 春奈、どうしたんだ？"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "春奈、どうしたんだ？" timeout 60.0
        assert "春奈、どうしたんだ？"
    testcase d_0810:
        description "chapters/3/script-ch3_7.rpy:558 結局、私がルイズさんや、シエスタさんに迷惑をかけてしまったんだけど、どう謝ったらいいんだ"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "結局、私がルイズさんや、シエスタさんに迷惑をかけてしまったんだけど、どう謝ったらいいんだろう……。" timeout 60.0
        assert "結局、私がルイズさんや、シエスタさんに迷惑をかけてしまったんだけど、どう謝ったらいいんだろう……。"
    testcase d_0811:
        description "chapters/3/script-ch3_7.rpy:567 素直に謝ってみたら？春奈だって、そこまで悪気があったわけじゃないんだし、きっと分かっても"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "素直に謝ってみたら？春奈だって、そこまで悪気があったわけじゃないんだし、きっと分かってもらえるよ。" timeout 60.0
        assert "素直に謝ってみたら？春奈だって、そこまで悪気があったわけじゃないんだし、きっと分かってもらえるよ。"
    testcase d_0812:
        description "chapters/3/script-ch3_7.rpy:573 そ、そうかな……。"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "そ、そうかな……。" timeout 60.0
        assert "そ、そうかな……。"
    testcase d_0813:
        description "chapters/3/script-ch3_7.rpy:586 謝らなくてもいいよ。"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "謝らなくてもいいよ。" timeout 60.0
        assert "謝らなくてもいいよ。"
    testcase d_0814:
        description "chapters/3/script-ch3_7.rpy:592 な……！"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0815:
        description "chapters/3/script-ch3_7.rpy:598 春奈はそこまで悪いことをしたわけじゃないんだろ？謝らなくてもいいんじゃないかな？"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "春奈はそこまで悪いことをしたわけじゃないんだろ？謝らなくてもいいんじゃないかな？" timeout 60.0
        assert "春奈はそこまで悪いことをしたわけじゃないんだろ？謝らなくてもいいんじゃないかな？"
    testcase d_0816:
        description "chapters/3/script-ch3_7.rpy:604 そんな……。駄目よ。素直に謝ってみる。"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "そんな……。駄目よ。素直に謝ってみる。" timeout 60.0
        assert "そんな……。駄目よ。素直に謝ってみる。"
    testcase d_0817:
        description "chapters/3/script-ch3_7.rpy:617 今度お菓子でもおごってみたら？"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "今度お菓子でもおごってみたら？" timeout 60.0
        assert "今度お菓子でもおごってみたら？"
    testcase d_0818:
        description "chapters/3/script-ch3_7.rpy:621 でも……。私、この世界のお金を持っていないし……。"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "でも……。私、この世界のお金を持っていないし……。" timeout 60.0
        assert "でも……。私、この世界のお金を持っていないし……。"
    testcase d_0819:
        description "chapters/3/script-ch3_7.rpy:627 あ、そっか……。"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "あ、そっか……。" timeout 60.0
        assert "あ、そっか……。"
    testcase d_0820:
        description "chapters/3/script-ch3_7.rpy:633 第一、それで誠意が通じるとは思えない。素直に謝ってみる。"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until "第一、それで誠意が通じるとは思えない。素直に謝ってみる。" timeout 60.0
        assert "第一、それで誠意が通じるとは思えない。素直に謝ってみる。"
    testcase d_0821:
        description "chapters/3/script-ch3_7.rpy:643 まぁ、何事もやってみなければ分からないよな。"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "まぁ、何事もやってみなければ分からないよな。" timeout 60.0
        assert "まぁ、何事もやってみなければ分からないよな。"
    testcase d_0822:
        description "chapters/3/script-ch3_7.rpy:647 そう……だね。"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "そう……だね。" timeout 60.0
        assert "そう……だね。"
    testcase d_0823:
        description "chapters/3/script-ch3_7.rpy:657 サイトさん、遅いですよ。って、ハルナさんじゃないですか？こんなところにいて大丈夫ですか？"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "サイトさん、遅いですよ。って、ハルナさんじゃないですか？こんなところにいて大丈夫ですか？" timeout 60.0
        assert "サイトさん、遅いですよ。って、ハルナさんじゃないですか？こんなところにいて大丈夫ですか？"
    testcase d_0824:
        description "chapters/3/script-ch3_7.rpy:663 ごめんなさい、シエスタさん。私、仮病だったんです。だから、ルイズさんにも謝りたくて……。"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "ごめんなさい、シエスタさん。私、仮病だったんです。だから、ルイズさんにも謝りたくて……。" timeout 60.0
        assert "ごめんなさい、シエスタさん。私、仮病だったんです。だから、ルイズさんにも謝りたくて……。"
    testcase d_0825:
        description "chapters/3/script-ch3_7.rpy:669 ……。"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0826:
        description "chapters/3/script-ch3_7.rpy:675 シエスタ。俺からも謝るよ。だから、許してあげてくれないか？"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "シエスタ。俺からも謝るよ。だから、許してあげてくれないか？" timeout 60.0
        assert "シエスタ。俺からも謝るよ。だから、許してあげてくれないか？"
    testcase d_0827:
        description "chapters/3/script-ch3_7.rpy:681 いえ、そんな……。わたしこそ意地悪をしてごめんなさい。"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "いえ、そんな……。わたしこそ意地悪をしてごめんなさい。" timeout 60.0
        assert "いえ、そんな……。わたしこそ意地悪をしてごめんなさい。"
    testcase d_0828:
        description "chapters/3/script-ch3_7.rpy:687 シエスタ……。"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "シエスタ……。" timeout 60.0
        assert "シエスタ……。"
    testcase d_0829:
        description "chapters/3/script-ch3_7.rpy:693 ……あっ、サイト！？遅かったじゃないの、何してたのよっ！！"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "……あっ、サイト！？遅かったじゃないの、何してたのよっ！！" timeout 60.0
        assert "……あっ、サイト！？遅かったじゃないの、何してたのよっ！！"
    testcase d_0830:
        description "chapters/3/script-ch3_7.rpy:699 なにって……。俺は、キュルケとお前の決闘を止めにだなぁ…。それに、春奈が謝りたいって……"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "なにって……。俺は、キュルケとお前の決闘を止めにだなぁ…。それに、春奈が謝りたいって……。" timeout 60.0
        assert "なにって……。俺は、キュルケとお前の決闘を止めにだなぁ…。それに、春奈が謝りたいって……。"
    testcase d_0831:
        description "chapters/3/script-ch3_7.rpy:705 ハルナのことは後にして。今は、キュルケと戦わなければならない時なの！"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "ハルナのことは後にして。今は、キュルケと戦わなければならない時なの！" timeout 60.0
        assert "ハルナのことは後にして。今は、キュルケと戦わなければならない時なの！"
    testcase d_0832:
        description "chapters/3/script-ch3_7.rpy:711 そんな、無茶苦茶な。"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "そんな、無茶苦茶な。" timeout 60.0
        assert "そんな、無茶苦茶な。"
    testcase d_0833:
        description "chapters/3/script-ch3_7.rpy:717 手遅れ。"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "手遅れ。" timeout 60.0
        assert "手遅れ。"
    testcase d_0834:
        description "chapters/3/script-ch3_7.rpy:723 それに、ご主人様のわたしが決闘してるんだから、使い魔のサイトも参加しなさい。これは命令よ"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "それに、ご主人様のわたしが決闘してるんだから、使い魔のサイトも参加しなさい。これは命令よ！" timeout 60.0
        assert "それに、ご主人様のわたしが決闘してるんだから、使い魔のサイトも参加しなさい。これは命令よ！"
    testcase d_0835:
        description "chapters/3/script-ch3_7.rpy:729 まじかよ！"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "まじかよ！" timeout 60.0
        assert "まじかよ！"
    testcase d_0836:
        description "chapters/3/script-ch3_7.rpy:735 ……いいわよね、キュルケ？"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "……いいわよね、キュルケ？" timeout 60.0
        assert "……いいわよね、キュルケ？"
    testcase d_0837:
        description "chapters/3/script-ch3_7.rpy:741 そーね。ハンデをつけてあげるわ。本気でかかってらっしゃい！"
        $ qa_reset_state()
        run Jump("ch3_7_206")
        advance until "そーね。ハンデをつけてあげるわ。本気でかかってらっしゃい！" timeout 60.0
        assert "そーね。ハンデをつけてあげるわ。本気でかかってらっしゃい！"
    testcase d_0838:
        description "chapters/3/script-ch3_8.rpy:27 ハァハァハァ……。な、なかなかやるようになったじゃないの。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "ハァハァハァ……。な、なかなかやるようになったじゃないの。" timeout 60.0
        assert "ハァハァハァ……。な、なかなかやるようになったじゃないの。"
    testcase d_0839:
        description "chapters/3/script-ch3_8.rpy:30 キュルケ、あなたこそ……。ハァハァハァ……。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "キュルケ、あなたこそ……。ハァハァハァ……。" timeout 60.0
        assert "キュルケ、あなたこそ……。ハァハァハァ……。"
    testcase d_0840:
        description "chapters/3/script-ch3_8.rpy:36 まあ、なんだ……。お互い、大けがせずに決闘が終わって良かったな。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "まあ、なんだ……。お互い、大けがせずに決闘が終わって良かったな。" timeout 60.0
        assert "まあ、なんだ……。お互い、大けがせずに決闘が終わって良かったな。"
    testcase d_0841:
        description "chapters/3/script-ch3_8.rpy:42 ルイズさん！"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "ルイズさん！" timeout 60.0
        assert "ルイズさん！"
    testcase d_0842:
        description "chapters/3/script-ch3_8.rpy:48 ハルナ！なんで、ここに？"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "ハルナ！なんで、ここに？" timeout 60.0
        assert "ハルナ！なんで、ここに？"
    testcase d_0843:
        description "chapters/3/script-ch3_8.rpy:54 さっきからここにいたって。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "さっきからここにいたって。" timeout 60.0
        assert "さっきからここにいたって。"
    testcase d_0844:
        description "chapters/3/script-ch3_8.rpy:64 私が仮病を使ったばっかりに、こんな大事になってしまって！みなさんごめんなさいっ！"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "私が仮病を使ったばっかりに、こんな大事になってしまって！みなさんごめんなさいっ！" timeout 60.0
        assert "私が仮病を使ったばっかりに、こんな大事になってしまって！みなさんごめんなさいっ！"
    testcase d_0845:
        description "chapters/3/script-ch3_8.rpy:67 平賀くんに構ってもらいたいばっかりに、仮病を使って……。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "平賀くんに構ってもらいたいばっかりに、仮病を使って……。" timeout 60.0
        assert "平賀くんに構ってもらいたいばっかりに、仮病を使って……。"
    testcase d_0846:
        description "chapters/3/script-ch3_8.rpy:70 私って、本当に……。本当にどうしようもなく、ずるいことばっかりして……。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "私って、本当に……。本当にどうしようもなく、ずるいことばっかりして……。" timeout 60.0
        assert "私って、本当に……。本当にどうしようもなく、ずるいことばっかりして……。"
    testcase d_0847:
        description "chapters/3/script-ch3_8.rpy:73 グスッ……スンッ、グスッ……。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "グスッ……スンッ、グスッ……。" timeout 60.0
        assert "グスッ……スンッ、グスッ……。"
    testcase d_0848:
        description "chapters/3/script-ch3_8.rpy:76 なっ、なによっ！そんな泣き真似したって、わたしは騙されたりしないんだからぁ！"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "なっ、なによっ！そんな泣き真似したって、わたしは騙されたりしないんだからぁ！" timeout 60.0
        assert "なっ、なによっ！そんな泣き真似したって、わたしは騙されたりしないんだからぁ！"
    testcase d_0849:
        description "chapters/3/script-ch3_8.rpy:79 おいおい、泣き真似って……。そりゃないだろ、ルイズ。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "おいおい、泣き真似って……。そりゃないだろ、ルイズ。" timeout 60.0
        assert "おいおい、泣き真似って……。そりゃないだろ、ルイズ。"
    testcase d_0850:
        description "chapters/3/script-ch3_8.rpy:82 だいたいね、サイト。あなたは簡単に騙されすぎるのよっ！"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "だいたいね、サイト。あなたは簡単に騙されすぎるのよっ！" timeout 60.0
        assert "だいたいね、サイト。あなたは簡単に騙されすぎるのよっ！"
    testcase d_0851:
        description "chapters/3/script-ch3_8.rpy:85 そうかもね。仮病に気づいてなかったの、ダーリンだけみたいだし。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "そうかもね。仮病に気づいてなかったの、ダーリンだけみたいだし。" timeout 60.0
        assert "そうかもね。仮病に気づいてなかったの、ダーリンだけみたいだし。"
    testcase d_0852:
        description "chapters/3/script-ch3_8.rpy:89 そんなダーリンがたまらなく好きだけど……。女の子に優しすぎるのは、ある意味罪になっちゃう"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "そんなダーリンがたまらなく好きだけど……。女の子に優しすぎるのは、ある意味罪になっちゃうわよ？" timeout 60.0
        assert "そんなダーリンがたまらなく好きだけど……。女の子に優しすぎるのは、ある意味罪になっちゃうわよ？"
    testcase d_0853:
        description "chapters/3/script-ch3_8.rpy:92 そうですね。サイトさんは優しすぎです……。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "そうですね。サイトさんは優しすぎです……。" timeout 60.0
        assert "そうですね。サイトさんは優しすぎです……。"
    testcase d_0854:
        description "chapters/3/script-ch3_8.rpy:95 グスッ、スンッ……。グスッ……。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "グスッ、スンッ……。グスッ……。" timeout 60.0
        assert "グスッ、スンッ……。グスッ……。"
    testcase d_0855:
        description "chapters/3/script-ch3_8.rpy:104 やっぱり、俺ってさ。女の子が泣いてるのを見ると……。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until "やっぱり、俺ってさ。女の子が泣いてるのを見ると……。" timeout 60.0
        assert "やっぱり、俺ってさ。女の子が泣いてるのを見ると……。"
    testcase d_0856:
        description "chapters/3/script-ch3_8.rpy:124 かばいたくなるんだよね。"
        $ qa_reset_state()
        run Jump("ch3_8_208")
        advance until "かばいたくなるんだよね。" timeout 60.0
        assert "かばいたくなるんだよね。"
    testcase d_0857:
        description "chapters/3/script-ch3_8.rpy:130 もう、それが騙されてるって言ってるのよ。女の子の涙をいちいちかばってたら、身が持たないわ"
        $ qa_reset_state()
        run Jump("ch3_8_208")
        advance until "もう、それが騙されてるって言ってるのよ。女の子の涙をいちいちかばってたら、身が持たないわよ。" timeout 60.0
        assert "もう、それが騙されてるって言ってるのよ。女の子の涙をいちいちかばってたら、身が持たないわよ。"
    testcase d_0858:
        description "chapters/3/script-ch3_8.rpy:136 そりゃまあ、そうなんだけど。つい、ね。"
        $ qa_reset_state()
        run Jump("ch3_8_208")
        advance until "そりゃまあ、そうなんだけど。つい、ね。" timeout 60.0
        assert "そりゃまあ、そうなんだけど。つい、ね。"
    testcase d_0859:
        description "chapters/3/script-ch3_8.rpy:147 無条件に信じてあげたくなっちゃう。"
        $ qa_reset_state()
        run Jump("ch3_8_209")
        advance until "無条件に信じてあげたくなっちゃう。" timeout 60.0
        assert "無条件に信じてあげたくなっちゃう。"
    testcase d_0860:
        description "chapters/3/script-ch3_8.rpy:153 そんなんじゃあ、また騙されるわね。間違いなく。"
        $ qa_reset_state()
        run Jump("ch3_8_209")
        advance until "そんなんじゃあ、また騙されるわね。間違いなく。" timeout 60.0
        assert "そんなんじゃあ、また騙されるわね。間違いなく。"
    testcase d_0861:
        description "chapters/3/script-ch3_8.rpy:162 いや、さすがに露骨なウソ泣きは分かるんじゃないかなぁ。"
        $ qa_reset_state()
        run Jump("ch3_8_209")
        advance until "いや、さすがに露骨なウソ泣きは分かるんじゃないかなぁ。" timeout 60.0
        assert "いや、さすがに露骨なウソ泣きは分かるんじゃないかなぁ。"
    testcase d_0862:
        description "chapters/3/script-ch3_8.rpy:165 無理ね。"
        $ qa_reset_state()
        run Jump("ch3_8_209")
        advance until "無理ね。" timeout 60.0
        assert "無理ね。"
    testcase d_0863:
        description "chapters/3/script-ch3_8.rpy:176 なんかこう、ゾクゾクとくるんだよね。"
        $ qa_reset_state()
        run Jump("ch3_8_210")
        advance until "なんかこう、ゾクゾクとくるんだよね。" timeout 60.0
        assert "なんかこう、ゾクゾクとくるんだよね。"
    testcase d_0864:
        description "chapters/3/script-ch3_8.rpy:182 えーっと、それ本気で言ってるのかしら？"
        $ qa_reset_state()
        run Jump("ch3_8_210")
        advance until "えーっと、それ本気で言ってるのかしら？" timeout 60.0
        assert "えーっと、それ本気で言ってるのかしら？"
    testcase d_0865:
        description "chapters/3/script-ch3_8.rpy:191 ウソウソ！　これはウソだから！！本気にしないでくれよ！"
        $ qa_reset_state()
        run Jump("ch3_8_210")
        advance until "ウソウソ！　これはウソだから！！本気にしないでくれよ！" timeout 60.0
        assert "ウソウソ！　これはウソだから！！本気にしないでくれよ！"
    testcase d_0866:
        description "chapters/3/script-ch3_8.rpy:197 ……変態。"
        $ qa_reset_state()
        run Jump("ch3_8_210")
        advance until "……変態。" timeout 60.0
        assert "……変態。"
    testcase d_0867:
        description "chapters/3/script-ch3_8.rpy:212 サイトがそんな風だから、最後までハルナが仮病だってことが分かんなかったのよ！"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "サイトがそんな風だから、最後までハルナが仮病だってことが分かんなかったのよ！" timeout 60.0
        assert "サイトがそんな風だから、最後までハルナが仮病だってことが分かんなかったのよ！"
    testcase d_0868:
        description "chapters/3/script-ch3_8.rpy:218 ハルナはね、サイトを独り占めにしたいって理由で、わたし達全員を騙そうとしてたのよっ！"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "ハルナはね、サイトを独り占めにしたいって理由で、わたし達全員を騙そうとしてたのよっ！" timeout 60.0
        assert "ハルナはね、サイトを独り占めにしたいって理由で、わたし達全員を騙そうとしてたのよっ！"
    testcase d_0869:
        description "chapters/3/script-ch3_8.rpy:221 なんでそんな単純なことが、サイトには理解できないのよ！"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "なんでそんな単純なことが、サイトには理解できないのよ！" timeout 60.0
        assert "なんでそんな単純なことが、サイトには理解できないのよ！"
    testcase d_0870:
        description "chapters/3/script-ch3_8.rpy:227 ルイズが腹を立ててるのは分かるけど、俺の話をちゃんと聞いてくれ。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "ルイズが腹を立ててるのは分かるけど、俺の話をちゃんと聞いてくれ。" timeout 60.0
        assert "ルイズが腹を立ててるのは分かるけど、俺の話をちゃんと聞いてくれ。"
    testcase d_0871:
        description "chapters/3/script-ch3_8.rpy:233 な、なによ……。急に真剣な顔しちゃってさ！"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "な、なによ……。急に真剣な顔しちゃってさ！" timeout 60.0
        assert "な、なによ……。急に真剣な顔しちゃってさ！"
    testcase d_0872:
        description "chapters/3/script-ch3_8.rpy:236 俺も自分達の世界から、見知らぬ世界に来てしまったから春奈の気持ちがよく分かるんだよ。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "俺も自分達の世界から、見知らぬ世界に来てしまったから春奈の気持ちがよく分かるんだよ。" timeout 60.0
        assert "俺も自分達の世界から、見知らぬ世界に来てしまったから春奈の気持ちがよく分かるんだよ。"
    testcase d_0873:
        description "chapters/3/script-ch3_8.rpy:239 こっちの世界に召喚されたとき、俺だってかなり不安だったんだ。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "こっちの世界に召喚されたとき、俺だってかなり不安だったんだ。" timeout 60.0
        assert "こっちの世界に召喚されたとき、俺だってかなり不安だったんだ。"
    testcase d_0874:
        description "chapters/3/script-ch3_8.rpy:242 今まで見たことのない景色の中で、自分を知ってるやつが誰もいない。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "今まで見たことのない景色の中で、自分を知ってるやつが誰もいない。" timeout 60.0
        assert "今まで見たことのない景色の中で、自分を知ってるやつが誰もいない。"
    testcase d_0875:
        description "chapters/3/script-ch3_8.rpy:248 それがどれだけ不安なことか、みんなにも想像できるだろ？"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "それがどれだけ不安なことか、みんなにも想像できるだろ？" timeout 60.0
        assert "それがどれだけ不安なことか、みんなにも想像できるだろ？"
    testcase d_0876:
        description "chapters/3/script-ch3_8.rpy:251 そんな状況で、自分の知り合いがいたら、頼りたくなっちゃうって、仕方のないことだと思わない"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "そんな状況で、自分の知り合いがいたら、頼りたくなっちゃうって、仕方のないことだと思わないか？" timeout 60.0
        assert "そんな状況で、自分の知り合いがいたら、頼りたくなっちゃうって、仕方のないことだと思わないか？"
    testcase d_0877:
        description "chapters/3/script-ch3_8.rpy:257 そりゃ、春奈のやったことが褒められないことだということは分かる。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "そりゃ、春奈のやったことが褒められないことだということは分かる。" timeout 60.0
        assert "そりゃ、春奈のやったことが褒められないことだということは分かる。"
    testcase d_0878:
        description "chapters/3/script-ch3_8.rpy:263 だから、春奈が謝ってるんだ。許してあげてくれないかって思うんだ。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "だから、春奈が謝ってるんだ。許してあげてくれないかって思うんだ。" timeout 60.0
        assert "だから、春奈が謝ってるんだ。許してあげてくれないかって思うんだ。"
    testcase d_0879:
        description "chapters/3/script-ch3_8.rpy:266 でも俺、ルイズにはとても感謝してるんだぞ。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "でも俺、ルイズにはとても感謝してるんだぞ。" timeout 60.0
        assert "でも俺、ルイズにはとても感謝してるんだぞ。"
    testcase d_0880:
        description "chapters/3/script-ch3_8.rpy:272 そ、そう……？"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "そ、そう……？" timeout 60.0
        assert "そ、そう……？"
    testcase d_0881:
        description "chapters/3/script-ch3_8.rpy:278 そりゃ、最初は人間として扱ってくれなかったかもしれないけど……。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "そりゃ、最初は人間として扱ってくれなかったかもしれないけど……。" timeout 60.0
        assert "そりゃ、最初は人間として扱ってくれなかったかもしれないけど……。"
    testcase d_0882:
        description "chapters/3/script-ch3_8.rpy:284 ルイズが、俺がここにいていいんだってことを認めてくれたから、今があるんだ。だからさ……。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "ルイズが、俺がここにいていいんだってことを認めてくれたから、今があるんだ。だからさ……。" timeout 60.0
        assert "ルイズが、俺がここにいていいんだってことを認めてくれたから、今があるんだ。だからさ……。"
    testcase d_0883:
        description "chapters/3/script-ch3_8.rpy:290 わ、分かったわよ、もうっ！ハルナのこと、許せばいいんでしょ？"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "わ、分かったわよ、もうっ！ハルナのこと、許せばいいんでしょ？" timeout 60.0
        assert "わ、分かったわよ、もうっ！ハルナのこと、許せばいいんでしょ？"
    testcase d_0884:
        description "chapters/3/script-ch3_8.rpy:296 ハルナが仮病を使ったわけもだいたい理解できたし……。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "ハルナが仮病を使ったわけもだいたい理解できたし……。" timeout 60.0
        assert "ハルナが仮病を使ったわけもだいたい理解できたし……。"
    testcase d_0885:
        description "chapters/3/script-ch3_8.rpy:302 わたしもハルナさんのこと、許しますね。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "わたしもハルナさんのこと、許しますね。" timeout 60.0
        assert "わたしもハルナさんのこと、許しますね。"
    testcase d_0886:
        description "chapters/3/script-ch3_8.rpy:308 ダーリンがそこまで言うのなら、あたしが腹を立てる理由はないわね。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "ダーリンがそこまで言うのなら、あたしが腹を立てる理由はないわね。" timeout 60.0
        assert "ダーリンがそこまで言うのなら、あたしが腹を立てる理由はないわね。"
    testcase d_0887:
        description "chapters/3/script-ch3_8.rpy:314 元々、立ててない。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "元々、立ててない。" timeout 60.0
        assert "元々、立ててない。"
    testcase d_0888:
        description "chapters/3/script-ch3_8.rpy:320 みなさん、今までごめんなさい。そして、ありがとう……。"
        $ qa_reset_state()
        run Jump("ch3_8_211")
        advance until "みなさん、今までごめんなさい。そして、ありがとう……。" timeout 60.0
        assert "みなさん、今までごめんなさい。そして、ありがとう……。"
    testcase d_0889:
        description "chapters/3/script-ch3_8.rpy:333 平賀くん、平賀くん。"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "平賀くん、平賀くん。" timeout 60.0
        assert "平賀くん、平賀くん。"
    testcase d_0890:
        description "chapters/3/script-ch3_8.rpy:340 どうしたの？"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "どうしたの？" timeout 60.0
        assert "どうしたの？"
    testcase d_0891:
        description "chapters/3/script-ch3_8.rpy:346 この棚の整理をルイズさんに頼まれてるんだけど、分からなくて困ってるの。"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "この棚の整理をルイズさんに頼まれてるんだけど、分からなくて困ってるの。" timeout 60.0
        assert "この棚の整理をルイズさんに頼まれてるんだけど、分からなくて困ってるの。"
    testcase d_0892:
        description "chapters/3/script-ch3_8.rpy:352 どれどれ？俺にできることなら、何でも言ってよ。"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "どれどれ？俺にできることなら、何でも言ってよ。" timeout 60.0
        assert "どれどれ？俺にできることなら、何でも言ってよ。"
    testcase d_0893:
        description "chapters/3/script-ch3_8.rpy:358 ありがとう！それじゃあね……。"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "ありがとう！それじゃあね……。" timeout 60.0
        assert "ありがとう！それじゃあね……。"
    testcase d_0894:
        description "chapters/3/script-ch3_8.rpy:364 サイトのヤツったら、なによ！結局、ハルナに構ってばっかりじゃない。棚の使い方ならわたしに"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "サイトのヤツったら、なによ！結局、ハルナに構ってばっかりじゃない。棚の使い方ならわたしに聞けばいいじゃない！" timeout 60.0
        assert "サイトのヤツったら、なによ！結局、ハルナに構ってばっかりじゃない。棚の使い方ならわたしに聞けばいいじゃない！"
    testcase d_0895:
        description "chapters/3/script-ch3_8.rpy:367 イヌよ、イヌ！誰にでも尻尾を振る、イヌに違いないわっ！"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "イヌよ、イヌ！誰にでも尻尾を振る、イヌに違いないわっ！" timeout 60.0
        assert "イヌよ、イヌ！誰にでも尻尾を振る、イヌに違いないわっ！"
    testcase d_0896:
        description "chapters/3/script-ch3_8.rpy:373 そうですよね……。わたしも病気になっちゃおうかなぁ……。"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "そうですよね……。わたしも病気になっちゃおうかなぁ……。" timeout 60.0
        assert "そうですよね……。わたしも病気になっちゃおうかなぁ……。"
    testcase d_0897:
        description "chapters/3/script-ch3_8.rpy:379 ん？シエスタ？今、なんか言ったっ！？"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "ん？シエスタ？今、なんか言ったっ！？" timeout 60.0
        assert "ん？シエスタ？今、なんか言ったっ！？"
    testcase d_0898:
        description "chapters/3/script-ch3_8.rpy:385 い、いえ！なんでもないです、ミス・ヴァリエール！"
        $ qa_reset_state()
        run Jump("ch3_8_212")
        advance until "い、いえ！なんでもないです、ミス・ヴァリエール！" timeout 60.0
        assert "い、いえ！なんでもないです、ミス・ヴァリエール！"
    testcase d_0899:
        description "chapters/3/script-ch3_8.rpy:445 あっ、ルイズここにいたんだ……。どこかに出かけないのか？"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "あっ、ルイズここにいたんだ……。どこかに出かけないのか？" timeout 60.0
        assert "あっ、ルイズここにいたんだ……。どこかに出かけないのか？"
    testcase d_0900:
        description "chapters/3/script-ch3_8.rpy:451 サイト、どこに行ってたのよ。わたし、なんだか体が熱っぽくて、大変なんだからぁ……。"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "サイト、どこに行ってたのよ。わたし、なんだか体が熱っぽくて、大変なんだからぁ……。" timeout 60.0
        assert "サイト、どこに行ってたのよ。わたし、なんだか体が熱っぽくて、大変なんだからぁ……。"
    testcase d_0901:
        description "chapters/3/script-ch3_8.rpy:460 すごい熱じゃねーか。風邪でもひいたのか？"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "すごい熱じゃねーか。風邪でもひいたのか？" timeout 60.0
        assert "すごい熱じゃねーか。風邪でもひいたのか？"
    testcase d_0902:
        description "chapters/3/script-ch3_8.rpy:463 風邪かも……。"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "風邪かも……。" timeout 60.0
        assert "風邪かも……。"
    testcase d_0903:
        description "chapters/3/script-ch3_8.rpy:466 どうして言わないんだよ。"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "どうして言わないんだよ。" timeout 60.0
        assert "どうして言わないんだよ。"
    testcase d_0904:
        description "chapters/3/script-ch3_8.rpy:472 だって……。わたしハルナにひどいことしちゃったでしょ？熱がでてるなんて言えるわけないじゃ"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "だって……。わたしハルナにひどいことしちゃったでしょ？熱がでてるなんて言えるわけないじゃない。" timeout 60.0
        assert "だって……。わたしハルナにひどいことしちゃったでしょ？熱がでてるなんて言えるわけないじゃない。"
    testcase d_0905:
        description "chapters/3/script-ch3_8.rpy:478 馬鹿！意地張ってんじゃねーよ。ほら、素直に寝ろって。"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "馬鹿！意地張ってんじゃねーよ。ほら、素直に寝ろって。" timeout 60.0
        assert "馬鹿！意地張ってんじゃねーよ。ほら、素直に寝ろって。"
    testcase d_0906:
        description "chapters/3/script-ch3_8.rpy:484 バカサイトのくせに、ご主人様に命令しないでよ……。"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "バカサイトのくせに、ご主人様に命令しないでよ……。" timeout 60.0
        assert "バカサイトのくせに、ご主人様に命令しないでよ……。"
    testcase d_0907:
        description "chapters/3/script-ch3_8.rpy:490 命令じゃねー。お願いだ。早く布団に寝ろ！"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "命令じゃねー。お願いだ。早く布団に寝ろ！" timeout 60.0
        assert "命令じゃねー。お願いだ。早く布団に寝ろ！"
    testcase d_0908:
        description "chapters/3/script-ch3_8.rpy:493 うん。"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "うん。" timeout 60.0
        assert "うん。"
    testcase d_0909:
        description "chapters/3/script-ch3_8.rpy:498 ………。……。……。"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "………。……。……。" timeout 60.0
        assert "………。……。……。"
    testcase d_0910:
        description "chapters/3/script-ch3_8.rpy:505 どうだルイズ？"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "どうだルイズ？" timeout 60.0
        assert "どうだルイズ？"
    testcase d_0911:
        description "chapters/3/script-ch3_8.rpy:508 うん、タオルが冷たくて気持ちがいい。"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "うん、タオルが冷たくて気持ちがいい。" timeout 60.0
        assert "うん、タオルが冷たくて気持ちがいい。"
    testcase d_0912:
        description "chapters/3/script-ch3_8.rpy:511 そうか？そりゃ、良かった。"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "そうか？そりゃ、良かった。" timeout 60.0
        assert "そうか？そりゃ、良かった。"
    testcase d_0913:
        description "chapters/3/script-ch3_8.rpy:514 何か必要なものはないか？"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "何か必要なものはないか？" timeout 60.0
        assert "何か必要なものはないか？"
    testcase d_0914:
        description "chapters/3/script-ch3_8.rpy:520 うーん……。"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "うーん……。" timeout 60.0
        assert "うーん……。"
    testcase d_0915:
        description "chapters/3/script-ch3_8.rpy:523 うん？"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "うん？" timeout 60.0
        assert "うん？"
    testcase d_0916:
        description "chapters/3/script-ch3_8.rpy:526 サイトに何かしてほしいなぁ。"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "サイトに何かしてほしいなぁ。" timeout 60.0
        assert "サイトに何かしてほしいなぁ。"
    testcase d_0917:
        description "chapters/3/script-ch3_8.rpy:529 何かねぇ……。"
        $ qa_reset_state()
        run Jump("date_louise_ch3_8")
        advance until "何かねぇ……。" timeout 60.0
        assert "何かねぇ……。"
    testcase d_0918:
        description "chapters/3/script-ch3_8.rpy:545 リンゴをむいてやるな。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "リンゴをむいてやるな。" timeout 60.0
        assert "リンゴをむいてやるな。"
    testcase d_0919:
        description "chapters/3/script-ch3_8.rpy:548 リンゴ？"
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "リンゴ？" timeout 60.0
        assert "リンゴ？"
    testcase d_0920:
        description "chapters/3/script-ch3_8.rpy:551 うん、リンゴ。結構風邪には良く効くんだぜ。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "うん、リンゴ。結構風邪には良く効くんだぜ。" timeout 60.0
        assert "うん、リンゴ。結構風邪には良く効くんだぜ。"
    testcase d_0921:
        description "chapters/3/script-ch3_8.rpy:554 俺が皮をむいてやるから待ってな。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "俺が皮をむいてやるから待ってな。" timeout 60.0
        assert "俺が皮をむいてやるから待ってな。"
    testcase d_0922:
        description "chapters/3/script-ch3_8.rpy:557 うん。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "うん。" timeout 60.0
        assert "うん。"
    testcase d_0923:
        description "chapters/3/script-ch3_8.rpy:563 不器用。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "不器用。" timeout 60.0
        assert "不器用。"
    testcase d_0924:
        description "chapters/3/script-ch3_8.rpy:566 そういうなって。調理場のナイフ大きかったんだから。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "そういうなって。調理場のナイフ大きかったんだから。" timeout 60.0
        assert "そういうなって。調理場のナイフ大きかったんだから。"
    testcase d_0925:
        description "chapters/3/script-ch3_8.rpy:572 でも、おいしい。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "でも、おいしい。" timeout 60.0
        assert "でも、おいしい。"
    testcase d_0926:
        description "chapters/3/script-ch3_8.rpy:578 うん？"
        $ qa_reset_state()
        run Jump("ch3_8_l_1060")
        advance until "うん？" timeout 60.0
        assert "うん？"
    testcase d_0927:
        description "chapters/3/script-ch3_8.rpy:589 体を拭いてやろうか？汗かいてるんだろ？"
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "体を拭いてやろうか？汗かいてるんだろ？" timeout 60.0
        assert "体を拭いてやろうか？汗かいてるんだろ？"
    testcase d_0928:
        description "chapters/3/script-ch3_8.rpy:595 駄目。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "駄目。" timeout 60.0
        assert "駄目。"
    testcase d_0929:
        description "chapters/3/script-ch3_8.rpy:601 まぁ、そうだよな。ごめん。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "まぁ、そうだよな。ごめん。" timeout 60.0
        assert "まぁ、そうだよな。ごめん。"
    testcase d_0930:
        description "chapters/3/script-ch3_8.rpy:607 でも……。明日まだ寝てるんだったら、拭かせてあげてもいいわよ。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "でも……。明日まだ寝てるんだったら、拭かせてあげてもいいわよ。" timeout 60.0
        assert "でも……。明日まだ寝てるんだったら、拭かせてあげてもいいわよ。"
    testcase d_0931:
        description "chapters/3/script-ch3_8.rpy:610 い、いや、その……。本当？"
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "い、いや、その……。本当？" timeout 60.0
        assert "い、いや、その……。本当？"
    testcase d_0932:
        description "chapters/3/script-ch3_8.rpy:616 バカ！勘違いしないでよね。顔を拭いてもらうだけなんだから！"
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "バカ！勘違いしないでよね。顔を拭いてもらうだけなんだから！" timeout 60.0
        assert "バカ！勘違いしないでよね。顔を拭いてもらうだけなんだから！"
    testcase d_0933:
        description "chapters/3/script-ch3_8.rpy:619 そ、そうなんだ……。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1061")
        advance until "そ、そうなんだ……。" timeout 60.0
        assert "そ、そうなんだ……。"
    testcase d_0934:
        description "chapters/3/script-ch3_8.rpy:630 どれ、お話でも聞かせてあげますか？って、どれも文字が読めないんだよなぁ……。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "どれ、お話でも聞かせてあげますか？って、どれも文字が読めないんだよなぁ……。" timeout 60.0
        assert "どれ、お話でも聞かせてあげますか？って、どれも文字が読めないんだよなぁ……。"
    testcase d_0935:
        description "chapters/3/script-ch3_8.rpy:633 だったら、サイトの知ってる話でいい。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "だったら、サイトの知ってる話でいい。" timeout 60.0
        assert "だったら、サイトの知ってる話でいい。"
    testcase d_0936:
        description "chapters/3/script-ch3_8.rpy:636 そうか？だったら……。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "そうか？だったら……。" timeout 60.0
        assert "そうか？だったら……。"
    testcase d_0937:
        description "chapters/3/script-ch3_8.rpy:642 うん……。眠い……。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "うん……。眠い……。" timeout 60.0
        assert "うん……。眠い……。"
    testcase d_0938:
        description "chapters/3/script-ch3_8.rpy:645 そ、そうか？だったら、寝たほうがいいな。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "そ、そうか？だったら、寝たほうがいいな。" timeout 60.0
        assert "そ、そうか？だったら、寝たほうがいいな。"
    testcase d_0939:
        description "chapters/3/script-ch3_8.rpy:648 すぅ……。すぅ……。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "すぅ……。すぅ……。" timeout 60.0
        assert "すぅ……。すぅ……。"
    testcase d_0940:
        description "chapters/3/script-ch3_8.rpy:651 なんとか寝たみたいだな。これで元気になってくれればいいんだけど……。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "なんとか寝たみたいだな。これで元気になってくれればいいんだけど……。" timeout 60.0
        assert "なんとか寝たみたいだな。これで元気になってくれればいいんだけど……。"
    testcase d_0941:
        description "chapters/3/script-ch3_8.rpy:654 さて、今日はしばらく、お姫さまを見守るってことにしますか。"
        $ qa_reset_state()
        run Jump("ch3_8_l_1062")
        advance until "さて、今日はしばらく、お姫さまを見守るってことにしますか。" timeout 60.0
        assert "さて、今日はしばらく、お姫さまを見守るってことにしますか。"
    testcase d_0942:
        description "chapters/3/script-ch3_9.rpy:27 あっ、シエスタ。こんなところにいたのか。"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "あっ、シエスタ。こんなところにいたのか。" timeout 60.0
        assert "あっ、シエスタ。こんなところにいたのか。"
    testcase d_0943:
        description "chapters/3/script-ch3_9.rpy:33 サイトさん！ちょうどいいところに！"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "サイトさん！ちょうどいいところに！" timeout 60.0
        assert "サイトさん！ちょうどいいところに！"
    testcase d_0944:
        description "chapters/3/script-ch3_9.rpy:39 俺になにか用事があったの？"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "俺になにか用事があったの？" timeout 60.0
        assert "俺になにか用事があったの？"
    testcase d_0945:
        description "chapters/3/script-ch3_9.rpy:45 はい！サイトさんにぜひ、見てほしい物があるんですよ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "はい！サイトさんにぜひ、見てほしい物があるんですよ。" timeout 60.0
        assert "はい！サイトさんにぜひ、見てほしい物があるんですよ。"
    testcase d_0946:
        description "chapters/3/script-ch3_9.rpy:51 へー、なんだろ？楽しみだなぁ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "へー、なんだろ？楽しみだなぁ。" timeout 60.0
        assert "へー、なんだろ？楽しみだなぁ。"
    testcase d_0947:
        description "chapters/3/script-ch3_9.rpy:58 このマフラー、貰ってください！"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "このマフラー、貰ってください！" timeout 60.0
        assert "このマフラー、貰ってください！"
    testcase d_0948:
        description "chapters/3/script-ch3_9.rpy:61 俺に？手編みのマフラーなんて、本当にいいのか？なんだか、うれしくなっちまうなぁ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "俺に？手編みのマフラーなんて、本当にいいのか？なんだか、うれしくなっちまうなぁ。" timeout 60.0
        assert "俺に？手編みのマフラーなんて、本当にいいのか？なんだか、うれしくなっちまうなぁ。"
    testcase d_0949:
        description "chapters/3/script-ch3_9.rpy:67 そう言ってもらえて嬉しいです……。"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "そう言ってもらえて嬉しいです……。" timeout 60.0
        assert "そう言ってもらえて嬉しいです……。"
    testcase d_0950:
        description "chapters/3/script-ch3_9.rpy:70 あれ？今貰ったマフラーがあるのに、どうして編んでるの？"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "あれ？今貰ったマフラーがあるのに、どうして編んでるの？" timeout 60.0
        assert "あれ？今貰ったマフラーがあるのに、どうして編んでるの？"
    testcase d_0951:
        description "chapters/3/script-ch3_9.rpy:76 今編んでるマフラー、２本目なんです。"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "今編んでるマフラー、２本目なんです。" timeout 60.0
        assert "今編んでるマフラー、２本目なんです。"
    testcase d_0952:
        description "chapters/3/script-ch3_9.rpy:79 えっ、２本目！？ひょっとしてどちらも同じ柄のマフラー？"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "えっ、２本目！？ひょっとしてどちらも同じ柄のマフラー？" timeout 60.0
        assert "えっ、２本目！？ひょっとしてどちらも同じ柄のマフラー？"
    testcase d_0953:
        description "chapters/3/script-ch3_9.rpy:82 はい……。"
        $ qa_reset_state()
        run Jump("date_siesta_ch3_9")
        advance until "はい……。" timeout 60.0
        assert "はい……。"
    testcase d_0954:
        description "chapters/3/script-ch3_9.rpy:104 ペアルック、ってなんですか？"
        $ qa_reset_state()
        run Jump("ch3_9_si_1065")
        advance until "ペアルック、ってなんですか？" timeout 60.0
        assert "ペアルック、ってなんですか？"
    testcase d_0955:
        description "chapters/3/script-ch3_9.rpy:107 同じ図柄の服などを、２人で身につけて、一緒に行動することだよ。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1065")
        advance until "同じ図柄の服などを、２人で身につけて、一緒に行動することだよ。" timeout 60.0
        assert "同じ図柄の服などを、２人で身につけて、一緒に行動することだよ。"
    testcase d_0956:
        description "chapters/3/script-ch3_9.rpy:110 生徒のみなさんの制服がそうですよね？"
        $ qa_reset_state()
        run Jump("ch3_9_si_1065")
        advance until "生徒のみなさんの制服がそうですよね？" timeout 60.0
        assert "生徒のみなさんの制服がそうですよね？"
    testcase d_0957:
        description "chapters/3/script-ch3_9.rpy:113 違う違う。みんなが同じ格好の制服はペアルックとは言わないんだよ。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1065")
        advance until "違う違う。みんなが同じ格好の制服はペアルックとは言わないんだよ。" timeout 60.0
        assert "違う違う。みんなが同じ格好の制服はペアルックとは言わないんだよ。"
    testcase d_0958:
        description "chapters/3/script-ch3_9.rpy:116 ２人だけってところがポイントかな？"
        $ qa_reset_state()
        run Jump("ch3_9_si_1065")
        advance until "２人だけってところがポイントかな？" timeout 60.0
        assert "２人だけってところがポイントかな？"
    testcase d_0959:
        description "chapters/3/script-ch3_9.rpy:122 ２人だけ……。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1065")
        advance until "２人だけ……。" timeout 60.0
        assert "２人だけ……。"
    testcase d_0960:
        description "chapters/3/script-ch3_9.rpy:132 それってすごい技術だね。ルイズも編み物をするけど、ここまでうまくはなかったな。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1066")
        advance until "それってすごい技術だね。ルイズも編み物をするけど、ここまでうまくはなかったな。" timeout 60.0
        assert "それってすごい技術だね。ルイズも編み物をするけど、ここまでうまくはなかったな。"
    testcase d_0961:
        description "chapters/3/script-ch3_9.rpy:135 いつだったか、すごく小さいセーターを貰ったことがある。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1066")
        advance until "いつだったか、すごく小さいセーターを貰ったことがある。" timeout 60.0
        assert "いつだったか、すごく小さいセーターを貰ったことがある。"
    testcase d_0962:
        description "chapters/3/script-ch3_9.rpy:138 負けられません……。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1066")
        advance until "負けられません……。" timeout 60.0
        assert "負けられません……。"
    testcase d_0963:
        description "chapters/3/script-ch3_9.rpy:144 ん？シエスタどうしたの？"
        $ qa_reset_state()
        run Jump("ch3_9_si_1066")
        advance until "ん？シエスタどうしたの？" timeout 60.0
        assert "ん？シエスタどうしたの？"
    testcase d_0964:
        description "chapters/3/script-ch3_9.rpy:150 いえ、なんでもありません。なんでもありませんよー。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1066")
        advance until "いえ、なんでもありません。なんでもありませんよー。" timeout 60.0
        assert "いえ、なんでもありません。なんでもありませんよー。"
    testcase d_0965:
        description "chapters/3/script-ch3_9.rpy:157 べ、別の柄にしてみない？なんだか恥ずかしいし……。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1067")
        advance until "べ、別の柄にしてみない？なんだか恥ずかしいし……。" timeout 60.0
        assert "べ、別の柄にしてみない？なんだか恥ずかしいし……。"
    testcase d_0966:
        description "chapters/3/script-ch3_9.rpy:160 どうして恥ずかしいんですか？"
        $ qa_reset_state()
        run Jump("ch3_9_si_1067")
        advance until "どうして恥ずかしいんですか？" timeout 60.0
        assert "どうして恥ずかしいんですか？"
    testcase d_0967:
        description "chapters/3/script-ch3_9.rpy:166 同じ柄のほうがその、あの、いえ、恥ずかしいんですけど、わたしは好きです。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1067")
        advance until "同じ柄のほうがその、あの、いえ、恥ずかしいんですけど、わたしは好きです。" timeout 60.0
        assert "同じ柄のほうがその、あの、いえ、恥ずかしいんですけど、わたしは好きです。"
    testcase d_0968:
        description "chapters/3/script-ch3_9.rpy:169 シエスタが好きならいいけど。俺でいいのかなぁって……。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1067")
        advance until "シエスタが好きならいいけど。俺でいいのかなぁって……。" timeout 60.0
        assert "シエスタが好きならいいけど。俺でいいのかなぁって……。"
    testcase d_0969:
        description "chapters/3/script-ch3_9.rpy:172 そんなことありません。……わたしの希望です。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1067")
        advance until "そんなことありません。……わたしの希望です。" timeout 60.0
        assert "そんなことありません。……わたしの希望です。"
    testcase d_0970:
        description "chapters/3/script-ch3_9.rpy:180 とりあえず、マフラーありがとな。冬が楽しみになるな。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1068")
        advance until "とりあえず、マフラーありがとな。冬が楽しみになるな。" timeout 60.0
        assert "とりあえず、マフラーありがとな。冬が楽しみになるな。"
    testcase d_0971:
        description "chapters/3/script-ch3_9.rpy:186 そうですか？なら、もっといろいろ編んじゃいますね！ぜひ、貰ってください。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1068")
        advance until "そうですか？なら、もっといろいろ編んじゃいますね！ぜひ、貰ってください。" timeout 60.0
        assert "そうですか？なら、もっといろいろ編んじゃいますね！ぜひ、貰ってください。"
    testcase d_0972:
        description "chapters/3/script-ch3_9.rpy:189 うん、分かった。期待してるね。"
        $ qa_reset_state()
        run Jump("ch3_9_si_1068")
        advance until "うん、分かった。期待してるね。" timeout 60.0
        assert "うん、分かった。期待してるね。"
    testcase d_0973:
        description "chapters/3/script-ch3_9.rpy:192 それじゃあ、頑張って編みますね！"
        $ qa_reset_state()
        run Jump("ch3_9_si_1068")
        advance until "それじゃあ、頑張って編みますね！" timeout 60.0
        assert "それじゃあ、頑張って編みますね！"
    testcase d_0974:
        description "chapters/3/script-ch3_9.rpy:206 タバサはいるかな……？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "タバサはいるかな……？" timeout 60.0
        assert "タバサはいるかな……？"
    testcase d_0975:
        description "chapters/3/script-ch3_9.rpy:213 あっ、いたいた。使い魔のシルフィードと一緒だ。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "あっ、いたいた。使い魔のシルフィードと一緒だ。" timeout 60.0
        assert "あっ、いたいた。使い魔のシルフィードと一緒だ。"
    testcase d_0976:
        description "chapters/3/script-ch3_9.rpy:216 タバサって、使い魔のシルフィードを楽しそうに世話するんだな……。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "タバサって、使い魔のシルフィードを楽しそうに世話するんだな……。" timeout 60.0
        assert "タバサって、使い魔のシルフィードを楽しそうに世話するんだな……。"
    testcase d_0977:
        description "chapters/3/script-ch3_9.rpy:219 使い魔と主人との関係の理想形って、こういうことを言うんだろうな。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "使い魔と主人との関係の理想形って、こういうことを言うんだろうな。" timeout 60.0
        assert "使い魔と主人との関係の理想形って、こういうことを言うんだろうな。"
    testcase d_0978:
        description "chapters/3/script-ch3_9.rpy:228 ……いたの？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "……いたの？" timeout 60.0
        assert "……いたの？"
    testcase d_0979:
        description "chapters/3/script-ch3_9.rpy:234 あっ、タバサ！？わるいわるい。しばらく眺めさせてもらってた。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "あっ、タバサ！？わるいわるい。しばらく眺めさせてもらってた。" timeout 60.0
        assert "あっ、タバサ！？わるいわるい。しばらく眺めさせてもらってた。"
    testcase d_0980:
        description "chapters/3/script-ch3_9.rpy:237 悪趣味。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "悪趣味。" timeout 60.0
        assert "悪趣味。"
    testcase d_0981:
        description "chapters/3/script-ch3_9.rpy:240 タバサ達があんまり楽しそうだったから、声をかけるのを躊躇しちゃってたんだよね。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "タバサ達があんまり楽しそうだったから、声をかけるのを躊躇しちゃってたんだよね。" timeout 60.0
        assert "タバサ達があんまり楽しそうだったから、声をかけるのを躊躇しちゃってたんだよね。"
    testcase d_0982:
        description "chapters/3/script-ch3_9.rpy:246 分かるの？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "分かるの？" timeout 60.0
        assert "分かるの？"
    testcase d_0983:
        description "chapters/3/script-ch3_9.rpy:249 分かるのって、タバサ達が楽しそうにしてたことか？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "分かるのって、タバサ達が楽しそうにしてたことか？" timeout 60.0
        assert "分かるのって、タバサ達が楽しそうにしてたことか？"
    testcase d_0984:
        description "chapters/3/script-ch3_9.rpy:252 ああ。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "ああ。" timeout 60.0
        assert "ああ。"
    testcase d_0985:
        description "chapters/3/script-ch3_9.rpy:255 そりゃ、まあ……。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch3_9")
        advance until "そりゃ、まあ……。" timeout 60.0
        assert "そりゃ、まあ……。"
    testcase d_0986:
        description "chapters/3/script-ch3_9.rpy:271 同じ使い魔なんだぜ、そりゃ分かるさ。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1070")
        advance until "同じ使い魔なんだぜ、そりゃ分かるさ。" timeout 60.0
        assert "同じ使い魔なんだぜ、そりゃ分かるさ。"
    testcase d_0987:
        description "chapters/3/script-ch3_9.rpy:277 適当。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1070")
        advance until "適当。" timeout 60.0
        assert "適当。"
    testcase d_0988:
        description "chapters/3/script-ch3_9.rpy:280 あ、バレたか……。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1070")
        advance until "あ、バレたか……。" timeout 60.0
        assert "あ、バレたか……。"
    testcase d_0989:
        description "chapters/3/script-ch3_9.rpy:286 でも、タバサとシルフィードが仲がいいっていうのは、誰が見ても分かると思うぜ。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1070")
        advance until "でも、タバサとシルフィードが仲がいいっていうのは、誰が見ても分かると思うぜ。" timeout 60.0
        assert "でも、タバサとシルフィードが仲がいいっていうのは、誰が見ても分かると思うぜ。"
    testcase d_0990:
        description "chapters/3/script-ch3_9.rpy:299 根拠、薄い。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1071")
        advance until "根拠、薄い。" timeout 60.0
        assert "根拠、薄い。"
    testcase d_0991:
        description "chapters/3/script-ch3_9.rpy:305 そう指摘されると、困るんだけどさ。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1071")
        advance until "そう指摘されると、困るんだけどさ。" timeout 60.0
        assert "そう指摘されると、困るんだけどさ。"
    testcase d_0992:
        description "chapters/3/script-ch3_9.rpy:311 でも、タバサとシルフィードの様子を眺めてたら、楽しそうだなってのは伝わってきてたよ。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1071")
        advance until "でも、タバサとシルフィードの様子を眺めてたら、楽しそうだなってのは伝わってきてたよ。" timeout 60.0
        assert "でも、タバサとシルフィードの様子を眺めてたら、楽しそうだなってのは伝わってきてたよ。"
    testcase d_0993:
        description "chapters/3/script-ch3_9.rpy:324 ……うそ。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1072")
        advance until "……うそ。" timeout 60.0
        assert "……うそ。"
    testcase d_0994:
        description "chapters/3/script-ch3_9.rpy:330 ウソなもんか。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1072")
        advance until "ウソなもんか。" timeout 60.0
        assert "ウソなもんか。"
    testcase d_0995:
        description "chapters/3/script-ch3_9.rpy:336 タバサにとって、シルフィードは気を許せる相手なんだなって思った。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1072")
        advance until "タバサにとって、シルフィードは気を許せる相手なんだなって思った。" timeout 60.0
        assert "タバサにとって、シルフィードは気を許せる相手なんだなって思った。"
    testcase d_0996:
        description "chapters/3/script-ch3_9.rpy:347 でも……のぞき見はよくない。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1073")
        advance until "でも……のぞき見はよくない。" timeout 60.0
        assert "でも……のぞき見はよくない。"
    testcase d_0997:
        description "chapters/3/script-ch3_9.rpy:350 ごめんごめん。邪魔しないから、しばらくタバサ達の様子を眺めてていいかな？"
        $ qa_reset_state()
        run Jump("ch3_9_t_1073")
        advance until "ごめんごめん。邪魔しないから、しばらくタバサ達の様子を眺めてていいかな？" timeout 60.0
        assert "ごめんごめん。邪魔しないから、しばらくタバサ達の様子を眺めてていいかな？"
    testcase d_0998:
        description "chapters/3/script-ch3_9.rpy:356 ……。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1073")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0999:
        description "chapters/3/script-ch3_9.rpy:359 やっぱ、ダメか？楽しそうにしてるタバサを見てると、俺までいい気分になれるんだけどな。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1073")
        advance until "やっぱ、ダメか？楽しそうにしてるタバサを見てると、俺までいい気分になれるんだけどな。" timeout 60.0
        assert "やっぱ、ダメか？楽しそうにしてるタバサを見てると、俺までいい気分になれるんだけどな。"
    testcase d_1000:
        description "chapters/3/script-ch3_9.rpy:365 ……いいよ。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1073")
        advance until "……いいよ。" timeout 60.0
        assert "……いいよ。"
    testcase d_1001:
        description "chapters/3/script-ch3_9.rpy:368 そっか。ありがとう。"
        $ qa_reset_state()
        run Jump("ch3_9_t_1073")
        advance until "そっか。ありがとう。" timeout 60.0
        assert "そっか。ありがとう。"
    testcase d_1002:
        description "chapters/3/script-ch3_9.rpy:384 キュルケいる？"
        $ qa_reset_state()
        run Jump("date_kirche_ch3_9")
        advance until "キュルケいる？" timeout 60.0
        assert "キュルケいる？"
    testcase d_1003:
        description "chapters/3/script-ch3_9.rpy:391 あっ、ダーリン！ちょうどいいところに来てくれたじゃないの。"
        $ qa_reset_state()
        run Jump("date_kirche_ch3_9")
        advance until "あっ、ダーリン！ちょうどいいところに来てくれたじゃないの。" timeout 60.0
        assert "あっ、ダーリン！ちょうどいいところに来てくれたじゃないの。"
    testcase d_1004:
        description "chapters/3/script-ch3_9.rpy:400 あれ、制服じゃないんだ。制服じゃないキュルケってなんか、新鮮だな。"
        $ qa_reset_state()
        run Jump("date_kirche_ch3_9")
        advance until "あれ、制服じゃないんだ。制服じゃないキュルケってなんか、新鮮だな。" timeout 60.0
        assert "あれ、制服じゃないんだ。制服じゃないキュルケってなんか、新鮮だな。"
    testcase d_1005:
        description "chapters/3/script-ch3_9.rpy:406 もう、うれしいこと言ってくれるじゃない？服をほめるのは女の子との付き合いの基本よ。"
        $ qa_reset_state()
        run Jump("date_kirche_ch3_9")
        advance until "もう、うれしいこと言ってくれるじゃない？服をほめるのは女の子との付き合いの基本よ。" timeout 60.0
        assert "もう、うれしいこと言ってくれるじゃない？服をほめるのは女の子との付き合いの基本よ。"
    testcase d_1006:
        description "chapters/3/script-ch3_9.rpy:412 ところで、あたしがなんで、こんな格好をしてるか分かる？"
        $ qa_reset_state()
        run Jump("date_kirche_ch3_9")
        advance until "ところで、あたしがなんで、こんな格好をしてるか分かる？" timeout 60.0
        assert "ところで、あたしがなんで、こんな格好をしてるか分かる？"
    testcase d_1007:
        description "chapters/3/script-ch3_9.rpy:417 どうしてって、そりゃ……。"
        $ qa_reset_state()
        run Jump("date_kirche_ch3_9")
        advance until "どうしてって、そりゃ……。" timeout 60.0
        assert "どうしてって、そりゃ……。"
    testcase d_1008:
        description "chapters/3/script-ch3_9.rpy:441 露出好きって失礼よ。でもでも、ダーリンが希望するなら、いつだって露出しちゃうから。"
        $ qa_reset_state()
        run Jump("ch3_9_k_1075")
        advance until "露出好きって失礼よ。でもでも、ダーリンが希望するなら、いつだって露出しちゃうから。" timeout 60.0
        assert "露出好きって失礼よ。でもでも、ダーリンが希望するなら、いつだって露出しちゃうから。"
    testcase d_1009:
        description "chapters/3/script-ch3_9.rpy:450 い、いや、いいから。"
        $ qa_reset_state()
        run Jump("ch3_9_k_1075")
        advance until "い、いや、いいから。" timeout 60.0
        assert "い、いや、いいから。"
    testcase d_1010:
        description "chapters/3/script-ch3_9.rpy:456 んもぅ、つまんないわね～。"
        $ qa_reset_state()
        run Jump("ch3_9_k_1075")
        advance until "んもぅ、つまんないわね～。" timeout 60.0
        assert "んもぅ、つまんないわね～。"
    testcase d_1011:
        description "chapters/3/script-ch3_9.rpy:462 正解はストレス発散。制服って堅苦しいでしょ？すっごくストレスが溜まっちゃうのよねぇ……。"
        $ qa_reset_state()
        run Jump("ch3_9_k_1075")
        advance until "正解はストレス発散。制服って堅苦しいでしょ？すっごくストレスが溜まっちゃうのよねぇ……。" timeout 60.0
        assert "正解はストレス発散。制服って堅苦しいでしょ？すっごくストレスが溜まっちゃうのよねぇ……。"
    testcase d_1012:
        description "chapters/3/script-ch3_9.rpy:479 そう、それなのよダーリンッ！学院の制服じゃ窮屈すぎて、このボディが収まりきらないの……。"
        $ qa_reset_state()
        run Jump("ch3_9_k_1076")
        advance until "そう、それなのよダーリンッ！学院の制服じゃ窮屈すぎて、このボディが収まりきらないの……。" timeout 60.0
        assert "そう、それなのよダーリンッ！学院の制服じゃ窮屈すぎて、このボディが収まりきらないの……。"
    testcase d_1013:
        description "chapters/3/script-ch3_9.rpy:488 ……うん、たしかに窮屈そうだ。"
        $ qa_reset_state()
        run Jump("ch3_9_k_1076")
        advance until "……うん、たしかに窮屈そうだ。" timeout 60.0
        assert "……うん、たしかに窮屈そうだ。"
    testcase d_1014:
        description "chapters/3/script-ch3_9.rpy:494 それなのに、いつも制服を着てなきゃいけないから、すっごくストレス溜まっちゃうのよねぇ……"
        $ qa_reset_state()
        run Jump("ch3_9_k_1076")
        advance until "それなのに、いつも制服を着てなきゃいけないから、すっごくストレス溜まっちゃうのよねぇ……。" timeout 60.0
        assert "それなのに、いつも制服を着てなきゃいけないから、すっごくストレス溜まっちゃうのよねぇ……。"
    testcase d_1015:
        description "chapters/3/script-ch3_9.rpy:511 ん～、外れてはいないけど、当たってないって感じ？"
        $ qa_reset_state()
        run Jump("ch3_9_k_1077")
        advance until "ん～、外れてはいないけど、当たってないって感じ？" timeout 60.0
        assert "ん～、外れてはいないけど、当たってないって感じ？"
    testcase d_1016:
        description "chapters/3/script-ch3_9.rpy:517 うーん、お手上げ。"
        $ qa_reset_state()
        run Jump("ch3_9_k_1077")
        advance until "うーん、お手上げ。" timeout 60.0
        assert "うーん、お手上げ。"
    testcase d_1017:
        description "chapters/3/script-ch3_9.rpy:523 正解はストレス発散。制服って堅苦しいでしょ？すっごくストレスが溜まっちゃうのよねぇ……。"
        $ qa_reset_state()
        run Jump("ch3_9_k_1077")
        advance until "正解はストレス発散。制服って堅苦しいでしょ？すっごくストレスが溜まっちゃうのよねぇ……。" timeout 60.0
        assert "正解はストレス発散。制服って堅苦しいでしょ？すっごくストレスが溜まっちゃうのよねぇ……。"
    testcase d_1018:
        description "chapters/3/script-ch3_9.rpy:535 だから、ときどきこうして別の服を着てみたりしてるんだけど……。ルイズはこんなことしないの"
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "だから、ときどきこうして別の服を着てみたりしてるんだけど……。ルイズはこんなことしないのかしら？" timeout 60.0
        assert "だから、ときどきこうして別の服を着てみたりしてるんだけど……。ルイズはこんなことしないのかしら？"
    testcase d_1019:
        description "chapters/3/script-ch3_9.rpy:541 えっ、ルイズ？部屋に服はいろいろあるけど。"
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "えっ、ルイズ？部屋に服はいろいろあるけど。" timeout 60.0
        assert "えっ、ルイズ？部屋に服はいろいろあるけど。"
    testcase d_1020:
        description "chapters/3/script-ch3_9.rpy:547 学院じゃ、もっぱら制服姿か寝間着姿しか見てないかな。"
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "学院じゃ、もっぱら制服姿か寝間着姿しか見てないかな。" timeout 60.0
        assert "学院じゃ、もっぱら制服姿か寝間着姿しか見てないかな。"
    testcase d_1021:
        description "chapters/3/script-ch3_9.rpy:553 はぁ……。そうなんだ。サイトも大変ね。"
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "はぁ……。そうなんだ。サイトも大変ね。" timeout 60.0
        assert "はぁ……。そうなんだ。サイトも大変ね。"
    testcase d_1022:
        description "chapters/3/script-ch3_9.rpy:559 そ、そうか?"
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "そ、そうか?" timeout 60.0
        assert "そ、そうか?"
    testcase d_1023:
        description "chapters/3/script-ch3_9.rpy:565 ルイズに飽きたら、早くあたしのところに来てね。いつでも待ってるから！"
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "ルイズに飽きたら、早くあたしのところに来てね。いつでも待ってるから！" timeout 60.0
        assert "ルイズに飽きたら、早くあたしのところに来てね。いつでも待ってるから！"
    testcase d_1024:
        description "chapters/3/script-ch3_9.rpy:571 ははははは……。"
        $ qa_reset_state()
        run Jump("ch3_9_k_1078")
        advance until "ははははは……。" timeout 60.0
        assert "ははははは……。"
    testcase d_1025:
        description "chapters/3/script-ch3_9.rpy:585 なあ、春奈。ちょっと一緒に中庭に出てみないか？"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "なあ、春奈。ちょっと一緒に中庭に出てみないか？" timeout 60.0
        assert "なあ、春奈。ちょっと一緒に中庭に出てみないか？"
    testcase d_1026:
        description "chapters/3/script-ch3_9.rpy:591 うん、いいけど。"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "うん、いいけど。" timeout 60.0
        assert "うん、いいけど。"
    testcase d_1027:
        description "chapters/3/script-ch3_9.rpy:594 春奈に見せたかった物があるんだ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "春奈に見せたかった物があるんだ。" timeout 60.0
        assert "春奈に見せたかった物があるんだ。"
    testcase d_1028:
        description "chapters/3/script-ch3_9.rpy:600 へぇー、なんだろ？楽しみだなぁ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "へぇー、なんだろ？楽しみだなぁ。" timeout 60.0
        assert "へぇー、なんだろ？楽しみだなぁ。"
    testcase d_1029:
        description "chapters/3/script-ch3_9.rpy:612 春奈に見せたい物って、これなんだ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "春奈に見せたい物って、これなんだ。" timeout 60.0
        assert "春奈に見せたい物って、これなんだ。"
    testcase d_1030:
        description "chapters/3/script-ch3_9.rpy:615 これって、飛行機？ゼロ戦に見えるんだけど……？まさか、本物ってことはないよね？"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "これって、飛行機？ゼロ戦に見えるんだけど……？まさか、本物ってことはないよね？" timeout 60.0
        assert "これって、飛行機？ゼロ戦に見えるんだけど……？まさか、本物ってことはないよね？"
    testcase d_1031:
        description "chapters/3/script-ch3_9.rpy:618 本物だよ。このゼロ戦、日本からこの世界に来たものなんだ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "本物だよ。このゼロ戦、日本からこの世界に来たものなんだ。" timeout 60.0
        assert "本物だよ。このゼロ戦、日本からこの世界に来たものなんだ。"
    testcase d_1032:
        description "chapters/3/script-ch3_9.rpy:621 えっ、本物なのっ！？日本から、ここに？"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "えっ、本物なのっ！？日本から、ここに？" timeout 60.0
        assert "えっ、本物なのっ！？日本から、ここに？"
    testcase d_1033:
        description "chapters/3/script-ch3_9.rpy:624 うん。シエスタのひいおじいちゃんのものなんだけど、このゼロ戦に乗ってこの世界に来たらしい"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "うん。シエスタのひいおじいちゃんのものなんだけど、このゼロ戦に乗ってこの世界に来たらしい。" timeout 60.0
        assert "うん。シエスタのひいおじいちゃんのものなんだけど、このゼロ戦に乗ってこの世界に来たらしい。"
    testcase d_1034:
        description "chapters/3/script-ch3_9.rpy:627 私達以外にも、この世界に来てる人がいるんだ……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "私達以外にも、この世界に来てる人がいるんだ……。" timeout 60.0
        assert "私達以外にも、この世界に来てる人がいるんだ……。"
    testcase d_1035:
        description "chapters/3/script-ch3_9.rpy:630 でも、戻ったという話は、今まで聞いたことないんだよね……？"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "でも、戻ったという話は、今まで聞いたことないんだよね……？" timeout 60.0
        assert "でも、戻ったという話は、今まで聞いたことないんだよね……？"
    testcase d_1036:
        description "chapters/3/script-ch3_9.rpy:633 それは……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch3_9")
        advance until "それは……。" timeout 60.0
        assert "それは……。"
    testcase d_1037:
        description "chapters/3/script-ch3_9.rpy:652 えっ、どうして？"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1080")
        advance until "えっ、どうして？" timeout 60.0
        assert "えっ、どうして？"
    testcase d_1038:
        description "chapters/3/script-ch3_9.rpy:655 元の世界へ戻ると、こっちの世界に成功を報告する手段がなくなるのかもしれないだろ？そう考え"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1080")
        advance until "元の世界へ戻ると、こっちの世界に成功を報告する手段がなくなるのかもしれないだろ？そう考えたら、仕方のないことだと思うよ。" timeout 60.0
        assert "元の世界へ戻ると、こっちの世界に成功を報告する手段がなくなるのかもしれないだろ？そう考えたら、仕方のないことだと思うよ。"
    testcase d_1039:
        description "chapters/3/script-ch3_9.rpy:658 それって、楽観的すぎない？"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1080")
        advance until "それって、楽観的すぎない？" timeout 60.0
        assert "それって、楽観的すぎない？"
    testcase d_1040:
        description "chapters/3/script-ch3_9.rpy:664 でも、単に諦めてるよりは全然マシだろ？"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1080")
        advance until "でも、単に諦めてるよりは全然マシだろ？" timeout 60.0
        assert "でも、単に諦めてるよりは全然マシだろ？"
    testcase d_1041:
        description "chapters/3/script-ch3_9.rpy:671 俺達が知らないだけかもしれないだろ？"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1081")
        advance until "俺達が知らないだけかもしれないだろ？" timeout 60.0
        assert "俺達が知らないだけかもしれないだろ？"
    testcase d_1042:
        description "chapters/3/script-ch3_9.rpy:674 でも、戻れないかもしれない。"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1081")
        advance until "でも、戻れないかもしれない。" timeout 60.0
        assert "でも、戻れないかもしれない。"
    testcase d_1043:
        description "chapters/3/script-ch3_9.rpy:677 だから、きっかけがあれば、なんでも見ておきたいと思ってるんだ、俺は。"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1081")
        advance until "だから、きっかけがあれば、なんでも見ておきたいと思ってるんだ、俺は。" timeout 60.0
        assert "だから、きっかけがあれば、なんでも見ておきたいと思ってるんだ、俺は。"
    testcase d_1044:
        description "chapters/3/script-ch3_9.rpy:684 俺達が最初の帰還者になればいい。"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1082")
        advance until "俺達が最初の帰還者になればいい。" timeout 60.0
        assert "俺達が最初の帰還者になればいい。"
    testcase d_1045:
        description "chapters/3/script-ch3_9.rpy:687 うん。それができればすばらしいけど……。できるのかな？"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1082")
        advance until "うん。それができればすばらしいけど……。できるのかな？" timeout 60.0
        assert "うん。それができればすばらしいけど……。できるのかな？"
    testcase d_1046:
        description "chapters/3/script-ch3_9.rpy:693 こっちには俺達の世界にあった物が、いろいろと紛れ込んで来てるみたいだし。"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1082")
        advance until "こっちには俺達の世界にあった物が、いろいろと紛れ込んで来てるみたいだし。" timeout 60.0
        assert "こっちには俺達の世界にあった物が、いろいろと紛れ込んで来てるみたいだし。"
    testcase d_1047:
        description "chapters/3/script-ch3_9.rpy:696 いつか帰還に役立つものが見つかるかもしれないよ。"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1082")
        advance until "いつか帰還に役立つものが見つかるかもしれないよ。" timeout 60.0
        assert "いつか帰還に役立つものが見つかるかもしれないよ。"
    testcase d_1048:
        description "chapters/3/script-ch3_9.rpy:703 そうだよね。帰還する可能性はゼロじゃないんだものね。諦める必要はないか……。"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1083")
        advance until "そうだよね。帰還する可能性はゼロじゃないんだものね。諦める必要はないか……。" timeout 60.0
        assert "そうだよね。帰還する可能性はゼロじゃないんだものね。諦める必要はないか……。"
    testcase d_1049:
        description "chapters/3/script-ch3_9.rpy:706 ......ああ。そうだな。"
        $ qa_reset_state()
        run Jump("ch3_9_ha_1083")
        advance until "......ああ。そうだな。" timeout 60.0
        assert "......ああ。そうだな。"
