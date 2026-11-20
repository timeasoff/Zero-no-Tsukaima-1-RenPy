# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 4.
testsuite qa_i18n_dialog_japanese_ch4:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/4/script-ch4_1.rpy:39 朝早くから皆さんに集まってもらったのは、ほかでもありません。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "朝早くから皆さんに集まってもらったのは、ほかでもありません。" timeout 60.0
        assert "朝早くから皆さんに集まってもらったのは、ほかでもありません。"
    testcase d_0001:
        description "chapters/4/script-ch4_1.rpy:42 ミス・ヴァリエールが学院に無断で宿泊させていた女性のことについてご説明をいただきたいと思"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "ミス・ヴァリエールが学院に無断で宿泊させていた女性のことについてご説明をいただきたいと思います。" timeout 60.0
        assert "ミス・ヴァリエールが学院に無断で宿泊させていた女性のことについてご説明をいただきたいと思います。"
    testcase d_0002:
        description "chapters/4/script-ch4_1.rpy:48 説明させていただく前に話をさせてください。この女性－ハルナは特に学院に被害をもたらしたこ"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "説明させていただく前に話をさせてください。この女性－ハルナは特に学院に被害をもたらしたことはありません。" timeout 60.0
        assert "説明させていただく前に話をさせてください。この女性－ハルナは特に学院に被害をもたらしたことはありません。"
    testcase d_0003:
        description "chapters/4/script-ch4_1.rpy:51 被害をもたらしたのは、このわたし。罰を与えるなら、わたしにのみお与えください。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "被害をもたらしたのは、このわたし。罰を与えるなら、わたしにのみお与えください。" timeout 60.0
        assert "被害をもたらしたのは、このわたし。罰を与えるなら、わたしにのみお与えください。"
    testcase d_0004:
        description "chapters/4/script-ch4_1.rpy:54 その代わりというわけではないのですが、ハルナには穏便な処遇を希望します。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "その代わりというわけではないのですが、ハルナには穏便な処遇を希望します。" timeout 60.0
        assert "その代わりというわけではないのですが、ハルナには穏便な処遇を希望します。"
    testcase d_0005:
        description "chapters/4/script-ch4_1.rpy:60 なあ、ルイズ……。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "なあ、ルイズ……。" timeout 60.0
        assert "なあ、ルイズ……。"
    testcase d_0006:
        description "chapters/4/script-ch4_1.rpy:63 なあ、ルイズ……。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "なあ、ルイズ……。" timeout 60.0
        assert "なあ、ルイズ……。"
    testcase d_0007:
        description "chapters/4/script-ch4_1.rpy:69 ミス・ヴァリエール。お気持ちは良く分かります。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "ミス・ヴァリエール。お気持ちは良く分かります。" timeout 60.0
        assert "ミス・ヴァリエール。お気持ちは良く分かります。"
    testcase d_0008:
        description "chapters/4/script-ch4_1.rpy:72 しかし、学院には規則があります。その規則を守ってこその学院生活……。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "しかし、学院には規則があります。その規則を守ってこその学院生活……。" timeout 60.0
        assert "しかし、学院には規則があります。その規則を守ってこその学院生活……。"
    testcase d_0009:
        description "chapters/4/script-ch4_1.rpy:78 ミスタ・コルベール、そこまでにしておきなさい。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "ミスタ・コルベール、そこまでにしておきなさい。" timeout 60.0
        assert "ミスタ・コルベール、そこまでにしておきなさい。"
    testcase d_0010:
        description "chapters/4/script-ch4_1.rpy:81 ミス・ヴァリエールも、また、みんなも、ワザと規則を破ったわけではない。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "ミス・ヴァリエールも、また、みんなも、ワザと規則を破ったわけではない。" timeout 60.0
        assert "ミス・ヴァリエールも、また、みんなも、ワザと規則を破ったわけではない。"
    testcase d_0011:
        description "chapters/4/script-ch4_1.rpy:84 理由があった。そうじゃろうて。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "理由があった。そうじゃろうて。" timeout 60.0
        assert "理由があった。そうじゃろうて。"
    testcase d_0012:
        description "chapters/4/script-ch4_1.rpy:90 いや、しかし、学院長……。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "いや、しかし、学院長……。" timeout 60.0
        assert "いや、しかし、学院長……。"
    testcase d_0013:
        description "chapters/4/script-ch4_1.rpy:96 えーと、そちらのお嬢さん。改めて名前をよろしいかな？"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "えーと、そちらのお嬢さん。改めて名前をよろしいかな？" timeout 60.0
        assert "えーと、そちらのお嬢さん。改めて名前をよろしいかな？"
    testcase d_0014:
        description "chapters/4/script-ch4_1.rpy:102 はい……。はじめまして、高凪　春奈と申します。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "はい……。はじめまして、高凪　春奈と申します。" timeout 60.0
        assert "はい……。はじめまして、高凪　春奈と申します。"
    testcase d_0015:
        description "chapters/4/script-ch4_1.rpy:108 タカナギハルナ……。ミス・ハルナでよろしいかな？"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "タカナギハルナ……。ミス・ハルナでよろしいかな？" timeout 60.0
        assert "タカナギハルナ……。ミス・ハルナでよろしいかな？"
    testcase d_0016:
        description "chapters/4/script-ch4_1.rpy:114 いえ、あの……私のことはハルナで結構です。ミス・ハルナなんて、その……、そんな身分ではあ"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "いえ、あの……私のことはハルナで結構です。ミス・ハルナなんて、その……、そんな身分ではありませんから……。" timeout 60.0
        assert "いえ、あの……私のことはハルナで結構です。ミス・ハルナなんて、その……、そんな身分ではありませんから……。"
    testcase d_0017:
        description "chapters/4/script-ch4_1.rpy:117 ……ふむ。では、その様に呼ばせていただこう……。ん、コホン。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "……ふむ。では、その様に呼ばせていただこう……。ん、コホン。" timeout 60.0
        assert "……ふむ。では、その様に呼ばせていただこう……。ん、コホン。"
    testcase d_0018:
        description "chapters/4/script-ch4_1.rpy:120 ミス・ヴァリエールから言われたとおり、ハルナくんは他の世界から来た……、そういうわけなん"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "ミス・ヴァリエールから言われたとおり、ハルナくんは他の世界から来た……、そういうわけなんじゃな？" timeout 60.0
        assert "ミス・ヴァリエールから言われたとおり、ハルナくんは他の世界から来た……、そういうわけなんじゃな？"
    testcase d_0019:
        description "chapters/4/script-ch4_1.rpy:126 はい……。私が住んでいた世界はこの世界とは別の世界です。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "はい……。私が住んでいた世界はこの世界とは別の世界です。" timeout 60.0
        assert "はい……。私が住んでいた世界はこの世界とは別の世界です。"
    testcase d_0020:
        description "chapters/4/script-ch4_1.rpy:129 ほぉ……。実に興味深い。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "ほぉ……。実に興味深い。" timeout 60.0
        assert "ほぉ……。実に興味深い。"
    testcase d_0021:
        description "chapters/4/script-ch4_1.rpy:135 春奈は、俺のクラスメイトなんです。俺の通ってた学校の、学級委員長をつとめていて。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "春奈は、俺のクラスメイトなんです。俺の通ってた学校の、学級委員長をつとめていて。" timeout 60.0
        assert "春奈は、俺のクラスメイトなんです。俺の通ってた学校の、学級委員長をつとめていて。"
    testcase d_0022:
        description "chapters/4/script-ch4_1.rpy:138 クラスメイトとな？"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "クラスメイトとな？" timeout 60.0
        assert "クラスメイトとな？"
    testcase d_0023:
        description "chapters/4/script-ch4_1.rpy:141 ええ。それで知っていたというか、知り合いだったというか……。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "ええ。それで知っていたというか、知り合いだったというか……。" timeout 60.0
        assert "ええ。それで知っていたというか、知り合いだったというか……。"
    testcase d_0024:
        description "chapters/4/script-ch4_1.rpy:144 それで、ルイズにお願いして、ここに住まわせてもらったんです。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "それで、ルイズにお願いして、ここに住まわせてもらったんです。" timeout 60.0
        assert "それで、ルイズにお願いして、ここに住まわせてもらったんです。"
    testcase d_0025:
        description "chapters/4/script-ch4_1.rpy:150 なんと、サイトくんと同じ世界からですか？"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "なんと、サイトくんと同じ世界からですか？" timeout 60.0
        assert "なんと、サイトくんと同じ世界からですか？"
    testcase d_0026:
        description "chapters/4/script-ch4_1.rpy:156 そうなると、やはりハルナくんもこの世界に召喚された使い魔という可能性がありますね。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "そうなると、やはりハルナくんもこの世界に召喚された使い魔という可能性がありますね。" timeout 60.0
        assert "そうなると、やはりハルナくんもこの世界に召喚された使い魔という可能性がありますね。"
    testcase d_0027:
        description "chapters/4/script-ch4_1.rpy:162 使い魔！？"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "使い魔！？" timeout 60.0
        assert "使い魔！？"
    testcase d_0028:
        description "chapters/4/script-ch4_1.rpy:168 いや、サイトくんのことも例がなかったことで、詳しくは分からないのですが……。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "いや、サイトくんのことも例がなかったことで、詳しくは分からないのですが……。" timeout 60.0
        assert "いや、サイトくんのことも例がなかったことで、詳しくは分からないのですが……。"
    testcase d_0029:
        description "chapters/4/script-ch4_1.rpy:174 異世界のモノ、人が来るきっかけが自然現象なのか、それとも人為的なものなのか、はっきりして"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "異世界のモノ、人が来るきっかけが自然現象なのか、それとも人為的なものなのか、はっきりしていないのですよ。" timeout 60.0
        assert "異世界のモノ、人が来るきっかけが自然現象なのか、それとも人為的なものなのか、はっきりしていないのですよ。"
    testcase d_0030:
        description "chapters/4/script-ch4_1.rpy:177 ちなみに、サイトくんの現象は間違いなく、ミス・ヴァリエールの召喚魔法によるものなのです。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "ちなみに、サイトくんの現象は間違いなく、ミス・ヴァリエールの召喚魔法によるものなのです。" timeout 60.0
        assert "ちなみに、サイトくんの現象は間違いなく、ミス・ヴァリエールの召喚魔法によるものなのです。"
    testcase d_0031:
        description "chapters/4/script-ch4_1.rpy:183 では、ハルナくん。貴女がどうやってこの世界へとやって来たのかを説明してもらえるかな？"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "では、ハルナくん。貴女がどうやってこの世界へとやって来たのかを説明してもらえるかな？" timeout 60.0
        assert "では、ハルナくん。貴女がどうやってこの世界へとやって来たのかを説明してもらえるかな？"
    testcase d_0032:
        description "chapters/4/script-ch4_1.rpy:189 いえ、学校帰りにまぶしくなったと思ったら、この世界に来ていました。なので、詳しいことは分"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "いえ、学校帰りにまぶしくなったと思ったら、この世界に来ていました。なので、詳しいことは分かりません。" timeout 60.0
        assert "いえ、学校帰りにまぶしくなったと思ったら、この世界に来ていました。なので、詳しいことは分かりません。"
    testcase d_0033:
        description "chapters/4/script-ch4_1.rpy:195 その後、知らない人につかまったり、逃げ出したりで……。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "その後、知らない人につかまったり、逃げ出したりで……。" timeout 60.0
        assert "その後、知らない人につかまったり、逃げ出したりで……。"
    testcase d_0034:
        description "chapters/4/script-ch4_1.rpy:201 もうどうなるんだろうってところで、平賀くんとルイズさん、シエスタさんに助けてもらったんで"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "もうどうなるんだろうってところで、平賀くんとルイズさん、シエスタさんに助けてもらったんです。" timeout 60.0
        assert "もうどうなるんだろうってところで、平賀くんとルイズさん、シエスタさんに助けてもらったんです。"
    testcase d_0035:
        description "chapters/4/script-ch4_1.rpy:204 ほぉ……、実に不思議じゃ。いったい何が、この世界にそなた達を導いておるのじゃろう？"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "ほぉ……、実に不思議じゃ。いったい何が、この世界にそなた達を導いておるのじゃろう？" timeout 60.0
        assert "ほぉ……、実に不思議じゃ。いったい何が、この世界にそなた達を導いておるのじゃろう？"
    testcase d_0036:
        description "chapters/4/script-ch4_1.rpy:210 紋章は、コントラクト・サーヴァントの確認は、如何致しましょうか？……オールド・オスマン。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "紋章は、コントラクト・サーヴァントの確認は、如何致しましょうか？……オールド・オスマン。" timeout 60.0
        assert "紋章は、コントラクト・サーヴァントの確認は、如何致しましょうか？……オールド・オスマン。"
    testcase d_0037:
        description "chapters/4/script-ch4_1.rpy:216 ……ん？こんとらくとさーばんとぉ？何なの、平賀くん？"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "……ん？こんとらくとさーばんとぉ？何なの、平賀くん？" timeout 60.0
        assert "……ん？こんとらくとさーばんとぉ？何なの、平賀くん？"
    testcase d_0038:
        description "chapters/4/script-ch4_1.rpy:222 えーと……。それは……。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "えーと……。それは……。" timeout 60.0
        assert "えーと……。それは……。"
    testcase d_0039:
        description "chapters/4/script-ch4_1.rpy:228 コントラクトは契約。サーヴァントは使い魔。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "コントラクトは契約。サーヴァントは使い魔。" timeout 60.0
        assert "コントラクトは契約。サーヴァントは使い魔。"
    testcase d_0040:
        description "chapters/4/script-ch4_1.rpy:234 そうです。コントラクト・サーヴァントとは、術者が使い魔を認める契約のことです。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "そうです。コントラクト・サーヴァントとは、術者が使い魔を認める契約のことです。" timeout 60.0
        assert "そうです。コントラクト・サーヴァントとは、術者が使い魔を認める契約のことです。"
    testcase d_0041:
        description "chapters/4/script-ch4_1.rpy:240 疑っているということはないのですが……。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "疑っているということはないのですが……。" timeout 60.0
        assert "疑っているということはないのですが……。"
    testcase d_0042:
        description "chapters/4/script-ch4_1.rpy:246 もし、ハルナくんが契約をされてるのでしたら、どこかに紋章が現れているはずです。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "もし、ハルナくんが契約をされてるのでしたら、どこかに紋章が現れているはずです。" timeout 60.0
        assert "もし、ハルナくんが契約をされてるのでしたら、どこかに紋章が現れているはずです。"
    testcase d_0043:
        description "chapters/4/script-ch4_1.rpy:249 それを確認させてもらいたいというわけです。協力していただけますか？"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "それを確認させてもらいたいというわけです。協力していただけますか？" timeout 60.0
        assert "それを確認させてもらいたいというわけです。協力していただけますか？"
    testcase d_0044:
        description "chapters/4/script-ch4_1.rpy:254 紋章？"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "紋章？" timeout 60.0
        assert "紋章？"
    testcase d_0045:
        description "chapters/4/script-ch4_1.rpy:260 春奈。俺のこの左手についてる紋章のことだと思うぜ。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "春奈。俺のこの左手についてる紋章のことだと思うぜ。" timeout 60.0
        assert "春奈。俺のこの左手についてる紋章のことだと思うぜ。"
    testcase d_0046:
        description "chapters/4/script-ch4_1.rpy:266 あ、本当だ……。気がつかなかった。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "あ、本当だ……。気がつかなかった。" timeout 60.0
        assert "あ、本当だ……。気がつかなかった。"
    testcase d_0047:
        description "chapters/4/script-ch4_1.rpy:272 紋章とは、使い魔としての契約の証。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "紋章とは、使い魔としての契約の証。" timeout 60.0
        assert "紋章とは、使い魔としての契約の証。"
    testcase d_0048:
        description "chapters/4/script-ch4_1.rpy:275 サイトくんの左手の甲に刻まれているのが、ミス・ヴァリエールとの間に交わされた契約の証です"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "サイトくんの左手の甲に刻まれているのが、ミス・ヴァリエールとの間に交わされた契約の証です。" timeout 60.0
        assert "サイトくんの左手の甲に刻まれているのが、ミス・ヴァリエールとの間に交わされた契約の証です。"
    testcase d_0049:
        description "chapters/4/script-ch4_1.rpy:281 ５つの力を司るペンタゴンに、自らを誓うのさ。かの者に祝福を与え、我が使い魔となせ。……っ"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "５つの力を司るペンタゴンに、自らを誓うのさ。かの者に祝福を与え、我が使い魔となせ。……ってね。" timeout 60.0
        assert "５つの力を司るペンタゴンに、自らを誓うのさ。かの者に祝福を与え、我が使い魔となせ。……ってね。"
    testcase d_0050:
        description "chapters/4/script-ch4_1.rpy:287 そして、誓いの口づけを使い魔に施す……。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "そして、誓いの口づけを使い魔に施す……。" timeout 60.0
        assert "そして、誓いの口づけを使い魔に施す……。"
    testcase d_0051:
        description "chapters/4/script-ch4_1.rpy:293 き、キスぅ！？"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "き、キスぅ！？" timeout 60.0
        assert "き、キスぅ！？"
    testcase d_0052:
        description "chapters/4/script-ch4_1.rpy:299 うっ……うるさいわよ、ギーシュっ！！つまらないコトまで思い出しちゃったじゃない！！"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "うっ……うるさいわよ、ギーシュっ！！つまらないコトまで思い出しちゃったじゃない！！" timeout 60.0
        assert "うっ……うるさいわよ、ギーシュっ！！つまらないコトまで思い出しちゃったじゃない！！"
    testcase d_0053:
        description "chapters/4/script-ch4_1.rpy:305 つまらないコトって、どういうコトだよそれっ！！"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "つまらないコトって、どういうコトだよそれっ！！" timeout 60.0
        assert "つまらないコトって、どういうコトだよそれっ！！"
    testcase d_0054:
        description "chapters/4/script-ch4_1.rpy:308 どうもこうもないわよっ！！"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "どうもこうもないわよっ！！" timeout 60.0
        assert "どうもこうもないわよっ！！"
    testcase d_0055:
        description "chapters/4/script-ch4_1.rpy:314 わっ、私キスなんてしてませんっ！！それに……それじゃあ、平賀くんって……ええっ！？"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "わっ、私キスなんてしてませんっ！！それに……それじゃあ、平賀くんって……ええっ！？" timeout 60.0
        assert "わっ、私キスなんてしてませんっ！！それに……それじゃあ、平賀くんって……ええっ！？"
    testcase d_0056:
        description "chapters/4/script-ch4_1.rpy:320 あ、いや、それは、その……。"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "あ、いや、それは、その……。" timeout 60.0
        assert "あ、いや、それは、その……。"
    testcase d_0057:
        description "chapters/4/script-ch4_1.rpy:340 あ、あれは事故だったんだよ。使い魔の儀式には必要だって。"
        $ qa_reset_state()
        run Jump("ch4_1_220")
        advance until "あ、あれは事故だったんだよ。使い魔の儀式には必要だって。" timeout 60.0
        assert "あ、あれは事故だったんだよ。使い魔の儀式には必要だって。"
    testcase d_0058:
        description "chapters/4/script-ch4_1.rpy:346 そ、そうよ。儀式に必要だから口づけしたまでよ。別に何もないんだから。"
        $ qa_reset_state()
        run Jump("ch4_1_220")
        advance until "そ、そうよ。儀式に必要だから口づけしたまでよ。別に何もないんだから。" timeout 60.0
        assert "そ、そうよ。儀式に必要だから口づけしたまでよ。別に何もないんだから。"
    testcase d_0059:
        description "chapters/4/script-ch4_1.rpy:361 あれは、ルイズから求められてなぁ……。"
        $ qa_reset_state()
        run Jump("ch4_1_221")
        advance until "あれは、ルイズから求められてなぁ……。" timeout 60.0
        assert "あれは、ルイズから求められてなぁ……。"
    testcase d_0060:
        description "chapters/4/script-ch4_1.rpy:367 ば、ばか。アレは儀式だからに決まってるでしょ？別に何もないんだから。"
        $ qa_reset_state()
        run Jump("ch4_1_221")
        advance until "ば、ばか。アレは儀式だからに決まってるでしょ？別に何もないんだから。" timeout 60.0
        assert "ば、ばか。アレは儀式だからに決まってるでしょ？別に何もないんだから。"
    testcase d_0061:
        description "chapters/4/script-ch4_1.rpy:373 いきなり現れた平民にキスを迫る人なんて、どこにいるのよ。"
        $ qa_reset_state()
        run Jump("ch4_1_221")
        advance until "いきなり現れた平民にキスを迫る人なんて、どこにいるのよ。" timeout 60.0
        assert "いきなり現れた平民にキスを迫る人なんて、どこにいるのよ。"
    testcase d_0062:
        description "chapters/4/script-ch4_1.rpy:384 じ、実は俺から……。"
        $ qa_reset_state()
        run Jump("ch4_1_222")
        advance until "じ、実は俺から……。" timeout 60.0
        assert "じ、実は俺から……。"
    testcase d_0063:
        description "chapters/4/script-ch4_1.rpy:388 えー！"
        $ qa_reset_state()
        run Jump("ch4_1_222")
        advance until "えー！" timeout 60.0
        assert "えー！"
    testcase d_0064:
        description "chapters/4/script-ch4_1.rpy:397 ば、ばか、何を言い出すのよ。アレは儀式だからに決まってるでしょ？別に何もないんだから。"
        $ qa_reset_state()
        run Jump("ch4_1_222")
        advance until "ば、ばか、何を言い出すのよ。アレは儀式だからに決まってるでしょ？別に何もないんだから。" timeout 60.0
        assert "ば、ばか、何を言い出すのよ。アレは儀式だからに決まってるでしょ？別に何もないんだから。"
    testcase d_0065:
        description "chapters/4/script-ch4_1.rpy:412 そ、そうなんですか……。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "そ、そうなんですか……。" timeout 60.0
        assert "そ、そうなんですか……。"
    testcase d_0066:
        description "chapters/4/script-ch4_1.rpy:418 そうです。神聖な儀式の上での行為です。ハルナくんも落ち着きなさい。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "そうです。神聖な儀式の上での行為です。ハルナくんも落ち着きなさい。" timeout 60.0
        assert "そうです。神聖な儀式の上での行為です。ハルナくんも落ち着きなさい。"
    testcase d_0067:
        description "chapters/4/script-ch4_1.rpy:421 すみません。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "すみません。" timeout 60.0
        assert "すみません。"
    testcase d_0068:
        description "chapters/4/script-ch4_1.rpy:427 して、ミスタ・コルベール。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "して、ミスタ・コルベール。" timeout 60.0
        assert "して、ミスタ・コルベール。"
    testcase d_0069:
        description "chapters/4/script-ch4_1.rpy:430 一度、ハルナくんに紋章が刻まれているかどうか、調べなければならないと思うのじゃが？"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "一度、ハルナくんに紋章が刻まれているかどうか、調べなければならないと思うのじゃが？" timeout 60.0
        assert "一度、ハルナくんに紋章が刻まれているかどうか、調べなければならないと思うのじゃが？"
    testcase d_0070:
        description "chapters/4/script-ch4_1.rpy:436 ……確かにそうですね。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "……確かにそうですね。" timeout 60.0
        assert "……確かにそうですね。"
    testcase d_0071:
        description "chapters/4/script-ch4_1.rpy:445 使い魔として異世界からやって来たのか、それとも偶然にこの世界へと迷い込んできたのか。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "使い魔として異世界からやって来たのか、それとも偶然にこの世界へと迷い込んできたのか。" timeout 60.0
        assert "使い魔として異世界からやって来たのか、それとも偶然にこの世界へと迷い込んできたのか。"
    testcase d_0072:
        description "chapters/4/script-ch4_1.rpy:448 この違いは大きく、そして最も重要な事です。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "この違いは大きく、そして最も重要な事です。" timeout 60.0
        assert "この違いは大きく、そして最も重要な事です。"
    testcase d_0073:
        description "chapters/4/script-ch4_1.rpy:454 紋章の確認……ですか。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "紋章の確認……ですか。" timeout 60.0
        assert "紋章の確認……ですか。"
    testcase d_0074:
        description "chapters/4/script-ch4_1.rpy:460 まだ紋章の確認が済んでいないのならば、わしが調べても良いのじゃが……。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "まだ紋章の確認が済んでいないのならば、わしが調べても良いのじゃが……。" timeout 60.0
        assert "まだ紋章の確認が済んでいないのならば、わしが調べても良いのじゃが……。"
    testcase d_0075:
        description "chapters/4/script-ch4_1.rpy:466 うぉっほん。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "うぉっほん。" timeout 60.0
        assert "うぉっほん。"
    testcase d_0076:
        description "chapters/4/script-ch4_1.rpy:472 いやいや、それは冗談じゃよ。誰か女性の教師にまかせるとしよう。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "いやいや、それは冗談じゃよ。誰か女性の教師にまかせるとしよう。" timeout 60.0
        assert "いやいや、それは冗談じゃよ。誰か女性の教師にまかせるとしよう。"
    testcase d_0077:
        description "chapters/4/script-ch4_1.rpy:478 あの、オールド・オスマン。わたしがタカナギハルナを介抱した時に……、"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "あの、オールド・オスマン。わたしがタカナギハルナを介抱した時に……、" timeout 60.0
        assert "あの、オールド・オスマン。わたしがタカナギハルナを介抱した時に……、"
    testcase d_0078:
        description "chapters/4/script-ch4_1.rpy:484 体の検査をしましたが、その様な紋章などは見あたりませんでしたわ。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "体の検査をしましたが、その様な紋章などは見あたりませんでしたわ。" timeout 60.0
        assert "体の検査をしましたが、その様な紋章などは見あたりませんでしたわ。"
    testcase d_0079:
        description "chapters/4/script-ch4_1.rpy:490 ほぉ、ミス・モンモランシー。その言葉に、間違いはないのだね？"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "ほぉ、ミス・モンモランシー。その言葉に、間違いはないのだね？" timeout 60.0
        assert "ほぉ、ミス・モンモランシー。その言葉に、間違いはないのだね？"
    testcase d_0080:
        description "chapters/4/script-ch4_1.rpy:496 ……ええ。間違いはございませんわ、ミスタ・コルベール。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "……ええ。間違いはございませんわ、ミスタ・コルベール。" timeout 60.0
        assert "……ええ。間違いはございませんわ、ミスタ・コルベール。"
    testcase d_0081:
        description "chapters/4/script-ch4_1.rpy:502 ふぅむ、そうであるか。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "ふぅむ、そうであるか。" timeout 60.0
        assert "ふぅむ、そうであるか。"
    testcase d_0082:
        description "chapters/4/script-ch4_1.rpy:505 ……ん～。あい分かった。ミス・モンモランシーの言葉を信じるとしよう。"
        $ qa_reset_state()
        run Jump("ch4_1_223")
        advance until "……ん～。あい分かった。ミス・モンモランシーの言葉を信じるとしよう。" timeout 60.0
        assert "……ん～。あい分かった。ミス・モンモランシーの言葉を信じるとしよう。"
    testcase d_0083:
        description "chapters/4/script-ch4_1.rpy:517 ………。……。……。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "………。……。……。" timeout 60.0
        assert "………。……。……。"
    testcase d_0084:
        description "chapters/4/script-ch4_1.rpy:526 それでは、これにて解散とします。今後は各自、貴族の名に恥じない自覚と行動を心がけるように"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "それでは、これにて解散とします。今後は各自、貴族の名に恥じない自覚と行動を心がけるように。" timeout 60.0
        assert "それでは、これにて解散とします。今後は各自、貴族の名に恥じない自覚と行動を心がけるように。"
    testcase d_0085:
        description "chapters/4/script-ch4_1.rpy:529 特にミス・ヴァリエール。ミス・ツェルプストー。両名は特に気をつけるように。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "特にミス・ヴァリエール。ミス・ツェルプストー。両名は特に気をつけるように。" timeout 60.0
        assert "特にミス・ヴァリエール。ミス・ツェルプストー。両名は特に気をつけるように。"
    testcase d_0086:
        description "chapters/4/script-ch4_1.rpy:535 はい。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0087:
        description "chapters/4/script-ch4_1.rpy:541 分かったわ。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0088:
        description "chapters/4/script-ch4_1.rpy:547 それから、ハルナくんの身柄については学院内で検討をさせていただきます。あまり勝手な行動は"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "それから、ハルナくんの身柄については学院内で検討をさせていただきます。あまり勝手な行動は控えるように。" timeout 60.0
        assert "それから、ハルナくんの身柄については学院内で検討をさせていただきます。あまり勝手な行動は控えるように。"
    testcase d_0089:
        description "chapters/4/script-ch4_1.rpy:553 はい……。申し訳ございません。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "はい……。申し訳ございません。" timeout 60.0
        assert "はい……。申し訳ございません。"
    testcase d_0090:
        description "chapters/4/script-ch4_1.rpy:559 ほっほっほっ、そう怖がらんでも。悪いようにはせん。安心するがよい。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "ほっほっほっ、そう怖がらんでも。悪いようにはせん。安心するがよい。" timeout 60.0
        assert "ほっほっほっ、そう怖がらんでも。悪いようにはせん。安心するがよい。"
    testcase d_0091:
        description "chapters/4/script-ch4_1.rpy:565 ありがとうございます、学院長。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "ありがとうございます、学院長。" timeout 60.0
        assert "ありがとうございます、学院長。"
    testcase d_0092:
        description "chapters/4/script-ch4_1.rpy:571 こちらから連絡を入れるまでの間は、引き続き、ミス・ヴァリエールの預かりとします。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "こちらから連絡を入れるまでの間は、引き続き、ミス・ヴァリエールの預かりとします。" timeout 60.0
        assert "こちらから連絡を入れるまでの間は、引き続き、ミス・ヴァリエールの預かりとします。"
    testcase d_0093:
        description "chapters/4/script-ch4_1.rpy:577 分かったわ。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0094:
        description "chapters/4/script-ch4_1.rpy:583 大丈夫だよ、春奈。俺達がついてるから。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "大丈夫だよ、春奈。俺達がついてるから。" timeout 60.0
        assert "大丈夫だよ、春奈。俺達がついてるから。"
    testcase d_0095:
        description "chapters/4/script-ch4_1.rpy:589 うん、ありがとう。平賀くんっ。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "うん、ありがとう。平賀くんっ。" timeout 60.0
        assert "うん、ありがとう。平賀くんっ。"
    testcase d_0096:
        description "chapters/4/script-ch4_1.rpy:595 わ、わたしへのお礼はどうなってるのよ！"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "わ、わたしへのお礼はどうなってるのよ！" timeout 60.0
        assert "わ、わたしへのお礼はどうなってるのよ！"
    testcase d_0097:
        description "chapters/4/script-ch4_1.rpy:601 あの、ルイズさんも、改めてよろしくお願いします。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "あの、ルイズさんも、改めてよろしくお願いします。" timeout 60.0
        assert "あの、ルイズさんも、改めてよろしくお願いします。"
    testcase d_0098:
        description "chapters/4/script-ch4_1.rpy:607 よ、よろしく、ハルナ。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "よ、よろしく、ハルナ。" timeout 60.0
        assert "よ、よろしく、ハルナ。"
    testcase d_0099:
        description "chapters/4/script-ch4_1.rpy:613 まぁ、これで一安心ってところかしら？"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "まぁ、これで一安心ってところかしら？" timeout 60.0
        assert "まぁ、これで一安心ってところかしら？"
    testcase d_0100:
        description "chapters/4/script-ch4_1.rpy:616 ……。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0101:
        description "chapters/4/script-ch4_1.rpy:622 これにて解散……。といいたいところじゃが……、"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "これにて解散……。といいたいところじゃが……、" timeout 60.0
        assert "これにて解散……。といいたいところじゃが……、"
    testcase d_0102:
        description "chapters/4/script-ch4_1.rpy:625 ミス・ヴァリエール、サイトくん、ハルナくん。３名はここに残ってくれぬかの。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "ミス・ヴァリエール、サイトくん、ハルナくん。３名はここに残ってくれぬかの。" timeout 60.0
        assert "ミス・ヴァリエール、サイトくん、ハルナくん。３名はここに残ってくれぬかの。"
    testcase d_0103:
        description "chapters/4/script-ch4_1.rpy:631 ３人が……ですか？"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "３人が……ですか？" timeout 60.0
        assert "３人が……ですか？"
    testcase d_0104:
        description "chapters/4/script-ch4_1.rpy:634 さよう。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "さよう。" timeout 60.0
        assert "さよう。"
    testcase d_0105:
        description "chapters/4/script-ch4_1.rpy:640 それじゃ、先に。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "それじゃ、先に。" timeout 60.0
        assert "それじゃ、先に。"
    testcase d_0106:
        description "chapters/4/script-ch4_1.rpy:646 失礼します。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "失礼します。" timeout 60.0
        assert "失礼します。"
    testcase d_0107:
        description "chapters/4/script-ch4_1.rpy:652 お先。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "お先。" timeout 60.0
        assert "お先。"
    testcase d_0108:
        description "chapters/4/script-ch4_1.rpy:658 ミスタ・コルベール。扉を閉めてくれんか？"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "ミスタ・コルベール。扉を閉めてくれんか？" timeout 60.0
        assert "ミスタ・コルベール。扉を閉めてくれんか？"
    testcase d_0109:
        description "chapters/4/script-ch4_1.rpy:664 は、はい。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "は、はい。" timeout 60.0
        assert "は、はい。"
    testcase d_0110:
        description "chapters/4/script-ch4_1.rpy:670 実はじゃなぁ。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "実はじゃなぁ。" timeout 60.0
        assert "実はじゃなぁ。"
    testcase d_0111:
        description "chapters/4/script-ch4_1.rpy:673 女王陛下から、ミス・ヴァリエールとその使い魔を王宮へ遣わせるように仰せつかっておるのじゃ"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "女王陛下から、ミス・ヴァリエールとその使い魔を王宮へ遣わせるように仰せつかっておるのじゃよ。" timeout 60.0
        assert "女王陛下から、ミス・ヴァリエールとその使い魔を王宮へ遣わせるように仰せつかっておるのじゃよ。"
    testcase d_0112:
        description "chapters/4/script-ch4_1.rpy:679 女王陛下が、わたしとサイトをですか？"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "女王陛下が、わたしとサイトをですか？" timeout 60.0
        assert "女王陛下が、わたしとサイトをですか？"
    testcase d_0113:
        description "chapters/4/script-ch4_1.rpy:685 お姫さまが？"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "お姫さまが？" timeout 60.0
        assert "お姫さまが？"
    testcase d_0114:
        description "chapters/4/script-ch4_1.rpy:691 女王陛下？"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "女王陛下？" timeout 60.0
        assert "女王陛下？"
    testcase d_0115:
        description "chapters/4/script-ch4_1.rpy:697 もしかして……。ハルナのことが王宮まで届いてるのですか？"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "もしかして……。ハルナのことが王宮まで届いてるのですか？" timeout 60.0
        assert "もしかして……。ハルナのことが王宮まで届いてるのですか？"
    testcase d_0116:
        description "chapters/4/script-ch4_1.rpy:700 さてなぁ、詳しいことについてはわしも伺っておらん。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "さてなぁ、詳しいことについてはわしも伺っておらん。" timeout 60.0
        assert "さてなぁ、詳しいことについてはわしも伺っておらん。"
    testcase d_0117:
        description "chapters/4/script-ch4_1.rpy:703 じゃが、異世界人が来たということを報告するのも良い機会じゃろうと思うて、女王陛下には先ほ"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "じゃが、異世界人が来たということを報告するのも良い機会じゃろうと思うて、女王陛下には先ほど報告を入れておいたのじゃ。" timeout 60.0
        assert "じゃが、異世界人が来たということを報告するのも良い機会じゃろうと思うて、女王陛下には先ほど報告を入れておいたのじゃ。"
    testcase d_0118:
        description "chapters/4/script-ch4_1.rpy:706 ついでになってしまってすまんが、女王陛下まで、ハルナくんのお目通りをお願いしてはくれない"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "ついでになってしまってすまんが、女王陛下まで、ハルナくんのお目通りをお願いしてはくれないかの？" timeout 60.0
        assert "ついでになってしまってすまんが、女王陛下まで、ハルナくんのお目通りをお願いしてはくれないかの？"
    testcase d_0119:
        description "chapters/4/script-ch4_1.rpy:712 分かったわ。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0120:
        description "chapters/4/script-ch4_1.rpy:718 よろしい。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "よろしい。" timeout 60.0
        assert "よろしい。"
    testcase d_0121:
        description "chapters/4/script-ch4_1.rpy:724 出発は早いほうがいいじゃろう。既に学院前に馬車を待機させておる。旅の支度が整い次第出発す"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "出発は早いほうがいいじゃろう。既に学院前に馬車を待機させておる。旅の支度が整い次第出発するように。" timeout 60.0
        assert "出発は早いほうがいいじゃろう。既に学院前に馬車を待機させておる。旅の支度が整い次第出発するように。"
    testcase d_0122:
        description "chapters/4/script-ch4_1.rpy:727 はい、分かりました。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "はい、分かりました。" timeout 60.0
        assert "はい、分かりました。"
    testcase d_0123:
        description "chapters/4/script-ch4_1.rpy:733 それではミス・ヴァリエール。女王陛下の前では粗相のないように。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "それではミス・ヴァリエール。女王陛下の前では粗相のないように。" timeout 60.0
        assert "それではミス・ヴァリエール。女王陛下の前では粗相のないように。"
    testcase d_0124:
        description "chapters/4/script-ch4_1.rpy:736 はい、ミスタ・コルベール。心得ております。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "はい、ミスタ・コルベール。心得ております。" timeout 60.0
        assert "はい、ミスタ・コルベール。心得ております。"
    testcase d_0125:
        description "chapters/4/script-ch4_1.rpy:739 それでは、部屋に戻って出発の荷物をまとめて参りますので、失礼いたします。"
        $ qa_reset_state()
        run Jump("ch4_1_224")
        advance until "それでは、部屋に戻って出発の荷物をまとめて参りますので、失礼いたします。" timeout 60.0
        assert "それでは、部屋に戻って出発の荷物をまとめて参りますので、失礼いたします。"
    testcase d_0126:
        description "chapters/4/script-ch4_2.rpy:28 なんだか気が重いわ。急にわたしのことを呼び出すなんて。いったいどうしたのかしら？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "なんだか気が重いわ。急にわたしのことを呼び出すなんて。いったいどうしたのかしら？" timeout 60.0
        assert "なんだか気が重いわ。急にわたしのことを呼び出すなんて。いったいどうしたのかしら？"
    testcase d_0127:
        description "chapters/4/script-ch4_2.rpy:34 学院長も知らないってことは、何か個人的な相談でもあるんじゃないのか？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "学院長も知らないってことは、何か個人的な相談でもあるんじゃないのか？" timeout 60.0
        assert "学院長も知らないってことは、何か個人的な相談でもあるんじゃないのか？"
    testcase d_0128:
        description "chapters/4/script-ch4_2.rpy:40 そんなはずないでしょ？姫さまが、わざわざわたしの事を個人的なことで呼びつけたりなんてしな"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "そんなはずないでしょ？姫さまが、わざわざわたしの事を個人的なことで呼びつけたりなんてしないわ。" timeout 60.0
        assert "そんなはずないでしょ？姫さまが、わざわざわたしの事を個人的なことで呼びつけたりなんてしないわ。"
    testcase d_0129:
        description "chapters/4/script-ch4_2.rpy:46 あの……。みなさん、一体どういうお話だったんですか？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "あの……。みなさん、一体どういうお話だったんですか？" timeout 60.0
        assert "あの……。みなさん、一体どういうお話だったんですか？"
    testcase d_0130:
        description "chapters/4/script-ch4_2.rpy:52 あールイズ、さっきの話シエスタに言っても大丈夫か？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "あールイズ、さっきの話シエスタに言っても大丈夫か？" timeout 60.0
        assert "あールイズ、さっきの話シエスタに言っても大丈夫か？"
    testcase d_0131:
        description "chapters/4/script-ch4_2.rpy:55 別にいいんじゃない？そのうち分かることなんだから。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "別にいいんじゃない？そのうち分かることなんだから。" timeout 60.0
        assert "別にいいんじゃない？そのうち分かることなんだから。"
    testcase d_0132:
        description "chapters/4/script-ch4_2.rpy:61 あのさ、実はお姫さまにルイズと俺が呼ばれちゃって。トリスタニアに行くことになっちゃったん"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "あのさ、実はお姫さまにルイズと俺が呼ばれちゃって。トリスタニアに行くことになっちゃったんだよ。" timeout 60.0
        assert "あのさ、実はお姫さまにルイズと俺が呼ばれちゃって。トリスタニアに行くことになっちゃったんだよ。"
    testcase d_0133:
        description "chapters/4/script-ch4_2.rpy:67 え、女王陛下にですか？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "え、女王陛下にですか？" timeout 60.0
        assert "え、女王陛下にですか？"
    testcase d_0134:
        description "chapters/4/script-ch4_2.rpy:73 ちょ、ちょっと声が大きいってば。いい、ここだけの秘密だからね。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "ちょ、ちょっと声が大きいってば。いい、ここだけの秘密だからね。" timeout 60.0
        assert "ちょ、ちょっと声が大きいってば。いい、ここだけの秘密だからね。"
    testcase d_0135:
        description "chapters/4/script-ch4_2.rpy:79 はい、分かりました。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "はい、分かりました。" timeout 60.0
        assert "はい、分かりました。"
    testcase d_0136:
        description "chapters/4/script-ch4_2.rpy:85 ついでに春奈のこともお姫さまに紹介してほしいって学院長に頼まれたから春奈も行くことになっ"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "ついでに春奈のこともお姫さまに紹介してほしいって学院長に頼まれたから春奈も行くことになったんだ。" timeout 60.0
        assert "ついでに春奈のこともお姫さまに紹介してほしいって学院長に頼まれたから春奈も行くことになったんだ。"
    testcase d_0137:
        description "chapters/4/script-ch4_2.rpy:91 そうなんですか……。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "そうなんですか……。" timeout 60.0
        assert "そうなんですか……。"
    testcase d_0138:
        description "chapters/4/script-ch4_2.rpy:97 あのぉ……ルイズさん。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "あのぉ……ルイズさん。" timeout 60.0
        assert "あのぉ……ルイズさん。"
    testcase d_0139:
        description "chapters/4/script-ch4_2.rpy:103 春奈、どうしたんだ？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "春奈、どうしたんだ？" timeout 60.0
        assert "春奈、どうしたんだ？"
    testcase d_0140:
        description "chapters/4/script-ch4_2.rpy:109 ルイズさんは、女王陛下とお知り合いなんですか？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "ルイズさんは、女王陛下とお知り合いなんですか？" timeout 60.0
        assert "ルイズさんは、女王陛下とお知り合いなんですか？"
    testcase d_0141:
        description "chapters/4/script-ch4_2.rpy:115 ええ。幼い頃にね、姫さまの遊び相手を務めさせていただいた事があるのよ。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "ええ。幼い頃にね、姫さまの遊び相手を務めさせていただいた事があるのよ。" timeout 60.0
        assert "ええ。幼い頃にね、姫さまの遊び相手を務めさせていただいた事があるのよ。"
    testcase d_0142:
        description "chapters/4/script-ch4_2.rpy:121 言ってみれば、ルイズとお姫さまは、幼なじみって事だよな？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "言ってみれば、ルイズとお姫さまは、幼なじみって事だよな？" timeout 60.0
        assert "言ってみれば、ルイズとお姫さまは、幼なじみって事だよな？"
    testcase d_0143:
        description "chapters/4/script-ch4_2.rpy:127 まぁ、そういう事になるんでしょうけど。この事は、あまり軽々しく口にしてはダメよ？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "まぁ、そういう事になるんでしょうけど。この事は、あまり軽々しく口にしてはダメよ？" timeout 60.0
        assert "まぁ、そういう事になるんでしょうけど。この事は、あまり軽々しく口にしてはダメよ？"
    testcase d_0144:
        description "chapters/4/script-ch4_2.rpy:130 姫さまは、今や一国を支える女王陛下なんだから。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "姫さまは、今や一国を支える女王陛下なんだから。" timeout 60.0
        assert "姫さまは、今や一国を支える女王陛下なんだから。"
    testcase d_0145:
        description "chapters/4/script-ch4_2.rpy:136 一介の貴族や平民が、軽々しく接することは許されないの。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "一介の貴族や平民が、軽々しく接することは許されないの。" timeout 60.0
        assert "一介の貴族や平民が、軽々しく接することは許されないの。"
    testcase d_0146:
        description "chapters/4/script-ch4_2.rpy:142 でも、問題は呼ばれた理由よね。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "でも、問題は呼ばれた理由よね。" timeout 60.0
        assert "でも、問題は呼ばれた理由よね。"
    testcase d_0147:
        description "chapters/4/script-ch4_2.rpy:148 やっぱり春奈のことか？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "やっぱり春奈のことか？" timeout 60.0
        assert "やっぱり春奈のことか？"
    testcase d_0148:
        description "chapters/4/script-ch4_2.rpy:154 え、私のことで……ですか？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "え、私のことで……ですか？" timeout 60.0
        assert "え、私のことで……ですか？"
    testcase d_0149:
        description "chapters/4/script-ch4_2.rpy:157 うーん、まだ分からないけど。学院長の計らいで穏便に済みそうだけど……。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "うーん、まだ分からないけど。学院長の計らいで穏便に済みそうだけど……。" timeout 60.0
        assert "うーん、まだ分からないけど。学院長の計らいで穏便に済みそうだけど……。"
    testcase d_0150:
        description "chapters/4/script-ch4_2.rpy:160 ……。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0151:
        description "chapters/4/script-ch4_2.rpy:166 大丈夫だって、春奈。いざとなったら、俺が守ってやるって。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "大丈夫だって、春奈。いざとなったら、俺が守ってやるって。" timeout 60.0
        assert "大丈夫だって、春奈。いざとなったら、俺が守ってやるって。"
    testcase d_0152:
        description "chapters/4/script-ch4_2.rpy:172 おっ、さすが相棒。カッコイイね。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "おっ、さすが相棒。カッコイイね。" timeout 60.0
        assert "おっ、さすが相棒。カッコイイね。"
    testcase d_0153:
        description "chapters/4/script-ch4_2.rpy:178 ちょ、ちょっと。王宮で暴れたら、駄目なんだからね。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "ちょ、ちょっと。王宮で暴れたら、駄目なんだからね。" timeout 60.0
        assert "ちょ、ちょっと。王宮で暴れたら、駄目なんだからね。"
    testcase d_0154:
        description "chapters/4/script-ch4_2.rpy:184 大丈夫だって。例えだよ、例え。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "大丈夫だって。例えだよ、例え。" timeout 60.0
        assert "大丈夫だって。例えだよ、例え。"
    testcase d_0155:
        description "chapters/4/script-ch4_2.rpy:190 まったく……。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "まったく……。" timeout 60.0
        assert "まったく……。"
    testcase d_0156:
        description "chapters/4/script-ch4_2.rpy:196 あの……。ミス・ヴァリエール。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "あの……。ミス・ヴァリエール。" timeout 60.0
        assert "あの……。ミス・ヴァリエール。"
    testcase d_0157:
        description "chapters/4/script-ch4_2.rpy:199 シエスタ、どうしたの？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "シエスタ、どうしたの？" timeout 60.0
        assert "シエスタ、どうしたの？"
    testcase d_0158:
        description "chapters/4/script-ch4_2.rpy:205 わたしはどうなるのですか？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "わたしはどうなるのですか？" timeout 60.0
        assert "わたしはどうなるのですか？"
    testcase d_0159:
        description "chapters/4/script-ch4_2.rpy:211 ああ、そのことなんだけど。シエスタには、この部屋の留守番を頼むわね。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "ああ、そのことなんだけど。シエスタには、この部屋の留守番を頼むわね。" timeout 60.0
        assert "ああ、そのことなんだけど。シエスタには、この部屋の留守番を頼むわね。"
    testcase d_0160:
        description "chapters/4/script-ch4_2.rpy:217 ええっ！？わたしも一緒に行ってはいけないのですか？"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "ええっ！？わたしも一緒に行ってはいけないのですか？" timeout 60.0
        assert "ええっ！？わたしも一緒に行ってはいけないのですか？"
    testcase d_0161:
        description "chapters/4/script-ch4_2.rpy:223 駄目よ。女王陛下に呼ばれてるのはわたしと、サイト。ハルナは学院長の用で出かけるのよ。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "駄目よ。女王陛下に呼ばれてるのはわたしと、サイト。ハルナは学院長の用で出かけるのよ。" timeout 60.0
        assert "駄目よ。女王陛下に呼ばれてるのはわたしと、サイト。ハルナは学院長の用で出かけるのよ。"
    testcase d_0162:
        description "chapters/4/script-ch4_2.rpy:226 シエスタは用がないでしょ？無駄に人数は増やせないわ。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "シエスタは用がないでしょ？無駄に人数は増やせないわ。" timeout 60.0
        assert "シエスタは用がないでしょ？無駄に人数は増やせないわ。"
    testcase d_0163:
        description "chapters/4/script-ch4_2.rpy:232 それは……。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "それは……。" timeout 60.0
        assert "それは……。"
    testcase d_0164:
        description "chapters/4/script-ch4_2.rpy:238 シエスタくらい連れて行けないのか？ほら、身の回りの世話とか……。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "シエスタくらい連れて行けないのか？ほら、身の回りの世話とか……。" timeout 60.0
        assert "シエスタくらい連れて行けないのか？ほら、身の回りの世話とか……。"
    testcase d_0165:
        description "chapters/4/script-ch4_2.rpy:241 駄目。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "駄目。" timeout 60.0
        assert "駄目。"
    testcase d_0166:
        description "chapters/4/script-ch4_2.rpy:247 サイトさん、ありがとうございます。でも、ミス・ヴァリエールのおっしゃるとおりです。わたし"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "サイトさん、ありがとうございます。でも、ミス・ヴァリエールのおっしゃるとおりです。わたし、お留守番してますね。" timeout 60.0
        assert "サイトさん、ありがとうございます。でも、ミス・ヴァリエールのおっしゃるとおりです。わたし、お留守番してますね。"
    testcase d_0167:
        description "chapters/4/script-ch4_2.rpy:253 シエスタ……。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "シエスタ……。" timeout 60.0
        assert "シエスタ……。"
    testcase d_0168:
        description "chapters/4/script-ch4_2.rpy:259 それでは、わたしも仕事がありますので。これで失礼いたします。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "それでは、わたしも仕事がありますので。これで失礼いたします。" timeout 60.0
        assert "それでは、わたしも仕事がありますので。これで失礼いたします。"
    testcase d_0169:
        description "chapters/4/script-ch4_2.rpy:265 それじゃあ、いったん解散ね？馬車の前に集合よ。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "それじゃあ、いったん解散ね？馬車の前に集合よ。" timeout 60.0
        assert "それじゃあ、いったん解散ね？馬車の前に集合よ。"
    testcase d_0170:
        description "chapters/4/script-ch4_2.rpy:271 分かったわ。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0171:
        description "chapters/4/script-ch4_2.rpy:277 はい。"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0172:
        description "chapters/4/script-ch4_2.rpy:282 （さてと、どうしよう……）"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until "（さてと、どうしよう……）" timeout 60.0
        assert "（さてと、どうしよう……）"
    testcase d_0173:
        description "chapters/4/script-ch4_2.rpy:327 おい、何散らかしてるんだよ。床が服だらけだろ？"
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "おい、何散らかしてるんだよ。床が服だらけだろ？" timeout 60.0
        assert "おい、何散らかしてるんだよ。床が服だらけだろ？"
    testcase d_0174:
        description "chapters/4/script-ch4_2.rpy:333 ちょっと、サイトっ！そんな所でボケッとしてるなら手伝いなさいよっ。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "ちょっと、サイトっ！そんな所でボケッとしてるなら手伝いなさいよっ。" timeout 60.0
        assert "ちょっと、サイトっ！そんな所でボケッとしてるなら手伝いなさいよっ。"
    testcase d_0175:
        description "chapters/4/script-ch4_2.rpy:342 ルイズ、今まで何やってたんだよっ？俺の用意なんて、もう終わったぞ。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "ルイズ、今まで何やってたんだよっ？俺の用意なんて、もう終わったぞ。" timeout 60.0
        assert "ルイズ、今まで何やってたんだよっ？俺の用意なんて、もう終わったぞ。"
    testcase d_0176:
        description "chapters/4/script-ch4_2.rpy:348 女の子は出かけるのにいろいろ準備が必要なのよ。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "女の子は出かけるのにいろいろ準備が必要なのよ。" timeout 60.0
        assert "女の子は出かけるのにいろいろ準備が必要なのよ。"
    testcase d_0177:
        description "chapters/4/script-ch4_2.rpy:354 それに最近サイトにまかせっきりだったから、何がどこにあるのか、分からないし……。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "それに最近サイトにまかせっきりだったから、何がどこにあるのか、分からないし……。" timeout 60.0
        assert "それに最近サイトにまかせっきりだったから、何がどこにあるのか、分からないし……。"
    testcase d_0178:
        description "chapters/4/script-ch4_2.rpy:356 （まったく、俺に何でも押し付けてるから、　こういうことになるんだ）"
        $ qa_reset_state()
        run Jump("date_louise_ch4_2")
        advance until "（まったく、俺に何でも押し付けてるから、　こういうことになるんだ）" timeout 60.0
        assert "（まったく、俺に何でも押し付けてるから、　こういうことになるんだ）"
    testcase d_0179:
        description "chapters/4/script-ch4_2.rpy:378 分かった、手伝ってやるよ。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1343")
        advance until "分かった、手伝ってやるよ。" timeout 60.0
        assert "分かった、手伝ってやるよ。"
    testcase d_0180:
        description "chapters/4/script-ch4_2.rpy:384 ホント?"
        $ qa_reset_state()
        run Jump("ch4_2_l_1343")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0181:
        description "chapters/4/script-ch4_2.rpy:394 このままじゃいつまで経っても終わらないからな。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1343")
        advance until "このままじゃいつまで経っても終わらないからな。" timeout 60.0
        assert "このままじゃいつまで経っても終わらないからな。"
    testcase d_0182:
        description "chapters/4/script-ch4_2.rpy:400 せっかくいい気分なんだから、黙って手伝う！"
        $ qa_reset_state()
        run Jump("ch4_2_l_1343")
        advance until "せっかくいい気分なんだから、黙って手伝う！" timeout 60.0
        assert "せっかくいい気分なんだから、黙って手伝う！"
    testcase d_0183:
        description "chapters/4/script-ch4_2.rpy:414 えー。俺が手伝うのかよ。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1344")
        advance until "えー。俺が手伝うのかよ。" timeout 60.0
        assert "えー。俺が手伝うのかよ。"
    testcase d_0184:
        description "chapters/4/script-ch4_2.rpy:420 ご主人様の命令なのよ。文句言わない。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1344")
        advance until "ご主人様の命令なのよ。文句言わない。" timeout 60.0
        assert "ご主人様の命令なのよ。文句言わない。"
    testcase d_0185:
        description "chapters/4/script-ch4_2.rpy:431 手伝ってあげてもいいけど……。条件があるな。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1345")
        advance until "手伝ってあげてもいいけど……。条件があるな。" timeout 60.0
        assert "手伝ってあげてもいいけど……。条件があるな。"
    testcase d_0186:
        description "chapters/4/script-ch4_2.rpy:437 条件？一応、言ってみなさいよ。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1345")
        advance until "条件？一応、言ってみなさいよ。" timeout 60.0
        assert "条件？一応、言ってみなさいよ。"
    testcase d_0187:
        description "chapters/4/script-ch4_2.rpy:443 今晩の夕食は１品多くしてほしいなぁ……。とか。だめすか？"
        $ qa_reset_state()
        run Jump("ch4_2_l_1345")
        advance until "今晩の夕食は１品多くしてほしいなぁ……。とか。だめすか？" timeout 60.0
        assert "今晩の夕食は１品多くしてほしいなぁ……。とか。だめすか？"
    testcase d_0188:
        description "chapters/4/script-ch4_2.rpy:449 却下。くだらないこと言ってると、夕食ヌキにするわよ！"
        $ qa_reset_state()
        run Jump("ch4_2_l_1345")
        advance until "却下。くだらないこと言ってると、夕食ヌキにするわよ！" timeout 60.0
        assert "却下。くだらないこと言ってると、夕食ヌキにするわよ！"
    testcase d_0189:
        description "chapters/4/script-ch4_2.rpy:464 へいへい、分かりました。で、残ってるのは何？"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "へいへい、分かりました。で、残ってるのは何？" timeout 60.0
        assert "へいへい、分かりました。で、残ってるのは何？"
    testcase d_0190:
        description "chapters/4/script-ch4_2.rpy:470 着替え……。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "着替え……。" timeout 60.0
        assert "着替え……。"
    testcase d_0191:
        description "chapters/4/script-ch4_2.rpy:473 なるほどな。普段片付けてないから、場所が分からないわけだ。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "なるほどな。普段片付けてないから、場所が分からないわけだ。" timeout 60.0
        assert "なるほどな。普段片付けてないから、場所が分からないわけだ。"
    testcase d_0192:
        description "chapters/4/script-ch4_2.rpy:479 うー。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "うー。" timeout 60.0
        assert "うー。"
    testcase d_0193:
        description "chapters/4/script-ch4_2.rpy:485 えーと、何日分必要で？"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "えーと、何日分必要で？" timeout 60.0
        assert "えーと、何日分必要で？"
    testcase d_0194:
        description "chapters/4/script-ch4_2.rpy:491 ……そ、それは。せいぜい２～３日分もあれば、いい……かな……。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "……そ、それは。せいぜい２～３日分もあれば、いい……かな……。" timeout 60.0
        assert "……そ、それは。せいぜい２～３日分もあれば、いい……かな……。"
    testcase d_0195:
        description "chapters/4/script-ch4_2.rpy:497 はいはい、３日くらいね。学生服以外の服も必要で？"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "はいはい、３日くらいね。学生服以外の服も必要で？" timeout 60.0
        assert "はいはい、３日くらいね。学生服以外の服も必要で？"
    testcase d_0196:
        description "chapters/4/script-ch4_2.rpy:503 ひ、必要かも……。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "ひ、必要かも……。" timeout 60.0
        assert "ひ、必要かも……。"
    testcase d_0197:
        description "chapters/4/script-ch4_2.rpy:509 熱あるのか？顔が真っ赤だぞ？"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "熱あるのか？顔が真っ赤だぞ？" timeout 60.0
        assert "熱あるのか？顔が真っ赤だぞ？"
    testcase d_0198:
        description "chapters/4/script-ch4_2.rpy:515 うるさいわねっ！は、早く詰めちゃいなさいよ。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "うるさいわねっ！は、早く詰めちゃいなさいよ。" timeout 60.0
        assert "うるさいわねっ！は、早く詰めちゃいなさいよ。"
    testcase d_0199:
        description "chapters/4/script-ch4_2.rpy:521 言われなくてもちゃんと詰めるって。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "言われなくてもちゃんと詰めるって。" timeout 60.0
        assert "言われなくてもちゃんと詰めるって。"
    testcase d_0200:
        description "chapters/4/script-ch4_2.rpy:527 しかし、男の俺が言うのもなんだけど、最近服を整理するのが得意になったんだぞ。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "しかし、男の俺が言うのもなんだけど、最近服を整理するのが得意になったんだぞ。" timeout 60.0
        assert "しかし、男の俺が言うのもなんだけど、最近服を整理するのが得意になったんだぞ。"
    testcase d_0201:
        description "chapters/4/script-ch4_2.rpy:530 見ろよ、ルイズ。この畳み方、それにそろえ方。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "見ろよ、ルイズ。この畳み方、それにそろえ方。" timeout 60.0
        assert "見ろよ、ルイズ。この畳み方、それにそろえ方。"
    testcase d_0202:
        description "chapters/4/script-ch4_2.rpy:536 女の子が整理しましたーって言っても通用するだろ。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "女の子が整理しましたーって言っても通用するだろ。" timeout 60.0
        assert "女の子が整理しましたーって言っても通用するだろ。"
    testcase d_0203:
        description "chapters/4/script-ch4_2.rpy:542 それに、この生地の白さ。手洗いの妙技と言ってもいいね。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "それに、この生地の白さ。手洗いの妙技と言ってもいいね。" timeout 60.0
        assert "それに、この生地の白さ。手洗いの妙技と言ってもいいね。"
    testcase d_0204:
        description "chapters/4/script-ch4_2.rpy:548 もういいっ！あっ、あああ、後はわたしがやるからっ！とっとと、今すぐこの部屋から出て行きな"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "もういいっ！あっ、あああ、後はわたしがやるからっ！とっとと、今すぐこの部屋から出て行きなさい！" timeout 60.0
        assert "もういいっ！あっ、あああ、後はわたしがやるからっ！とっとと、今すぐこの部屋から出て行きなさい！"
    testcase d_0205:
        description "chapters/4/script-ch4_2.rpy:554 どうしたんだよルイズ。何か、気に障ることでもしたのか？"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "どうしたんだよルイズ。何か、気に障ることでもしたのか？" timeout 60.0
        assert "どうしたんだよルイズ。何か、気に障ることでもしたのか？"
    testcase d_0206:
        description "chapters/4/script-ch4_2.rpy:560 な、なんでもないわ。わたし、やっぱり自分でやるって言ってるの。"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "な、なんでもないわ。わたし、やっぱり自分でやるって言ってるの。" timeout 60.0
        assert "な、なんでもないわ。わたし、やっぱり自分でやるって言ってるの。"
    testcase d_0207:
        description "chapters/4/script-ch4_2.rpy:562 （まったくどうしたんだ？）"
        $ qa_reset_state()
        run Jump("ch4_2_l_1346")
        advance until "（まったくどうしたんだ？）" timeout 60.0
        assert "（まったくどうしたんだ？）"
    testcase d_0208:
        description "chapters/4/script-ch4_2.rpy:578 それではミス・ヴァリエール。道中、気をつけるのですよ？"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "それではミス・ヴァリエール。道中、気をつけるのですよ？" timeout 60.0
        assert "それではミス・ヴァリエール。道中、気をつけるのですよ？"
    testcase d_0209:
        description "chapters/4/script-ch4_2.rpy:584 はい。ありがとうございます、ミスタ・コルベール。"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "はい。ありがとうございます、ミスタ・コルベール。" timeout 60.0
        assert "はい。ありがとうございます、ミスタ・コルベール。"
    testcase d_0210:
        description "chapters/4/script-ch4_2.rpy:590 道中、気をつけるように。何かあったら、すぐに伝書を飛ばすがよいぞ。"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "道中、気をつけるように。何かあったら、すぐに伝書を飛ばすがよいぞ。" timeout 60.0
        assert "道中、気をつけるように。何かあったら、すぐに伝書を飛ばすがよいぞ。"
    testcase d_0211:
        description "chapters/4/script-ch4_2.rpy:596 分かりました。わたし達に、このような立派な馬車をご用意いただき感謝します。"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "分かりました。わたし達に、このような立派な馬車をご用意いただき感謝します。" timeout 60.0
        assert "分かりました。わたし達に、このような立派な馬車をご用意いただき感謝します。"
    testcase d_0212:
        description "chapters/4/script-ch4_2.rpy:599 ふむ、礼には及ばぬ。"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "ふむ、礼には及ばぬ。" timeout 60.0
        assert "ふむ、礼には及ばぬ。"
    testcase d_0213:
        description "chapters/4/script-ch4_2.rpy:605 ささっ、女王陛下が首を長くしてお待ちになっておる事じゃろう。気をつけて行ってきなされ。"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "ささっ、女王陛下が首を長くしてお待ちになっておる事じゃろう。気をつけて行ってきなされ。" timeout 60.0
        assert "ささっ、女王陛下が首を長くしてお待ちになっておる事じゃろう。気をつけて行ってきなされ。"
    testcase d_0214:
        description "chapters/4/script-ch4_2.rpy:608 はい、では、行って参ります。"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "はい、では、行って参ります。" timeout 60.0
        assert "はい、では、行って参ります。"
    testcase d_0215:
        description "chapters/4/script-ch4_2.rpy:614 サイトくん、お二人のことを頼みましたよ？"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "サイトくん、お二人のことを頼みましたよ？" timeout 60.0
        assert "サイトくん、お二人のことを頼みましたよ？"
    testcase d_0216:
        description "chapters/4/script-ch4_2.rpy:620 はい、頑張ります。"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "はい、頑張ります。" timeout 60.0
        assert "はい、頑張ります。"
    testcase d_0217:
        description "chapters/4/script-ch4_2.rpy:623 ハルナくん、向こうへ行ったらミス・ヴァリエールや、サイトくんの指示に従うように。"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "ハルナくん、向こうへ行ったらミス・ヴァリエールや、サイトくんの指示に従うように。" timeout 60.0
        assert "ハルナくん、向こうへ行ったらミス・ヴァリエールや、サイトくんの指示に従うように。"
    testcase d_0218:
        description "chapters/4/script-ch4_2.rpy:629 はい、分かりました。"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "はい、分かりました。" timeout 60.0
        assert "はい、分かりました。"
    testcase d_0219:
        description "chapters/4/script-ch4_2.rpy:635 それじゃあ、馬車へ乗り込みましょう。"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "それじゃあ、馬車へ乗り込みましょう。" timeout 60.0
        assert "それじゃあ、馬車へ乗り込みましょう。"
    testcase d_0220:
        description "chapters/4/script-ch4_2.rpy:640 （さて、その馬車ってのは２人掛けの席が　向かい合った形だったりする　ワケなんだけど……）"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "（さて、その馬車ってのは２人掛けの席が　向かい合った形だったりする　ワケなんだけど……）" timeout 60.0
        assert "（さて、その馬車ってのは２人掛けの席が　向かい合った形だったりする　ワケなんだけど……）"
    testcase d_0221:
        description "chapters/4/script-ch4_2.rpy:645 （ルイズと春奈が向かい合って座ってるよ。　さて、どっちの隣に座ればいいのか……）"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "（ルイズと春奈が向かい合って座ってるよ。　さて、どっちの隣に座ればいいのか……）" timeout 60.0
        assert "（ルイズと春奈が向かい合って座ってるよ。　さて、どっちの隣に座ればいいのか……）"
    testcase d_0222:
        description "chapters/4/script-ch4_2.rpy:651 なにボサッとしてるのよ？早くわたしの隣に座りなさいっ！"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "なにボサッとしてるのよ？早くわたしの隣に座りなさいっ！" timeout 60.0
        assert "なにボサッとしてるのよ？早くわたしの隣に座りなさいっ！"
    testcase d_0223:
        description "chapters/4/script-ch4_2.rpy:654 平賀くん、私の隣でもいいよ？ルイズさんが狭くなるの、なんだか悪いわ。"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "平賀くん、私の隣でもいいよ？ルイズさんが狭くなるの、なんだか悪いわ。" timeout 60.0
        assert "平賀くん、私の隣でもいいよ？ルイズさんが狭くなるの、なんだか悪いわ。"
    testcase d_0224:
        description "chapters/4/script-ch4_2.rpy:660 ああ、どうしようかなぁ……。"
        $ qa_reset_state()
        run Jump("ch4_2_231")
        advance until "ああ、どうしようかなぁ……。" timeout 60.0
        assert "ああ、どうしようかなぁ……。"
    testcase d_0225:
        description "chapters/4/script-ch4_2.rpy:680 それじゃあ、ルイズの隣にしようかな？"
        $ qa_reset_state()
        run Jump("ch4_2_232")
        advance until "それじゃあ、ルイズの隣にしようかな？" timeout 60.0
        assert "それじゃあ、ルイズの隣にしようかな？"
    testcase d_0226:
        description "chapters/4/script-ch4_2.rpy:686 そっ、そうよぉ！？そそ……それでいいじゃない。"
        $ qa_reset_state()
        run Jump("ch4_2_232")
        advance until "そっ、そうよぉ！？そそ……それでいいじゃない。" timeout 60.0
        assert "そっ、そうよぉ！？そそ……それでいいじゃない。"
    testcase d_0227:
        description "chapters/4/script-ch4_2.rpy:696 んっ……。"
        $ qa_reset_state()
        run Jump("ch4_2_232")
        advance until "んっ……。" timeout 60.0
        assert "んっ……。"
    testcase d_0228:
        description "chapters/4/script-ch4_2.rpy:704 （ああっ……春奈、　何でそんな切なげに瞳をそらすのっ？）"
        $ qa_reset_state()
        run Jump("ch4_2_232")
        advance until "（ああっ……春奈、　何でそんな切なげに瞳をそらすのっ？）" timeout 60.0
        assert "（ああっ……春奈、　何でそんな切なげに瞳をそらすのっ？）"
    testcase d_0229:
        description "chapters/4/script-ch4_2.rpy:717 分かった、春奈の隣にするよ。"
        $ qa_reset_state()
        run Jump("ch4_2_233")
        advance until "分かった、春奈の隣にするよ。" timeout 60.0
        assert "分かった、春奈の隣にするよ。"
    testcase d_0230:
        description "chapters/4/script-ch4_2.rpy:726 なっ……なによっ！いいわっ……いいわよっ！サイトの好きにすれば、それでいいじゃないっ。"
        $ qa_reset_state()
        run Jump("ch4_2_233")
        advance until "なっ……なによっ！いいわっ……いいわよっ！サイトの好きにすれば、それでいいじゃないっ。" timeout 60.0
        assert "なっ……なによっ！いいわっ……いいわよっ！サイトの好きにすれば、それでいいじゃないっ。"
    testcase d_0231:
        description "chapters/4/script-ch4_2.rpy:736 えっ？なんで怒ってるんだよ。"
        $ qa_reset_state()
        run Jump("ch4_2_233")
        advance until "えっ？なんで怒ってるんだよ。" timeout 60.0
        assert "えっ？なんで怒ってるんだよ。"
    testcase d_0232:
        description "chapters/4/script-ch4_2.rpy:739 サイトには関係ないでしょ。"
        $ qa_reset_state()
        run Jump("ch4_2_233")
        advance until "サイトには関係ないでしょ。" timeout 60.0
        assert "サイトには関係ないでしょ。"
    testcase d_0233:
        description "chapters/4/script-ch4_2.rpy:751 （どっちに座ろうか……。　なんだか、どっちに座っても　角が立ちそうだな）"
        $ qa_reset_state()
        run Jump("ch4_2_234")
        advance until "（どっちに座ろうか……。　なんだか、どっちに座っても　角が立ちそうだな）" timeout 60.0
        assert "（どっちに座ろうか……。　なんだか、どっちに座っても　角が立ちそうだな）"
    testcase d_0234:
        description "chapters/4/script-ch4_2.rpy:757 もぉ、ハッキリしなさいよっ！それとも、ほかの荷物と一緒にされて運ばれたいのかしら？"
        $ qa_reset_state()
        run Jump("ch4_2_234")
        advance until "もぉ、ハッキリしなさいよっ！それとも、ほかの荷物と一緒にされて運ばれたいのかしら？" timeout 60.0
        assert "もぉ、ハッキリしなさいよっ！それとも、ほかの荷物と一緒にされて運ばれたいのかしら？"
    testcase d_0235:
        description "chapters/4/script-ch4_2.rpy:763 それだけはやめてください。"
        $ qa_reset_state()
        run Jump("ch4_2_234")
        advance until "それだけはやめてください。" timeout 60.0
        assert "それだけはやめてください。"
    testcase d_0236:
        description "chapters/4/script-ch4_2.rpy:777 修羅場。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "修羅場。" timeout 60.0
        assert "修羅場。"
    testcase d_0237:
        description "chapters/4/script-ch4_2.rpy:783 あーん。ダーリン、こっそり出かけるなんて、水臭いじゃないの。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "あーん。ダーリン、こっそり出かけるなんて、水臭いじゃないの。" timeout 60.0
        assert "あーん。ダーリン、こっそり出かけるなんて、水臭いじゃないの。"
    testcase d_0238:
        description "chapters/4/script-ch4_2.rpy:789 キュルケ、タバサ。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "キュルケ、タバサ。" timeout 60.0
        assert "キュルケ、タバサ。"
    testcase d_0239:
        description "chapters/4/script-ch4_2.rpy:795 おいおい、ぼく達のことも忘れないでくれたまえ。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "おいおい、ぼく達のことも忘れないでくれたまえ。" timeout 60.0
        assert "おいおい、ぼく達のことも忘れないでくれたまえ。"
    testcase d_0240:
        description "chapters/4/script-ch4_2.rpy:798 ギーシュ、モンモン。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "ギーシュ、モンモン。" timeout 60.0
        assert "ギーシュ、モンモン。"
    testcase d_0241:
        description "chapters/4/script-ch4_2.rpy:804 だから、モンモンじゃないってば。本当はワザとでしょ？"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "だから、モンモンじゃないってば。本当はワザとでしょ？" timeout 60.0
        assert "だから、モンモンじゃないってば。本当はワザとでしょ？"
    testcase d_0242:
        description "chapters/4/script-ch4_2.rpy:810 い、いや、ごめん。でも、なんでここに？"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "い、いや、ごめん。でも、なんでここに？" timeout 60.0
        assert "い、いや、ごめん。でも、なんでここに？"
    testcase d_0243:
        description "chapters/4/script-ch4_2.rpy:816 お見送りだよ。君達の出発を見守ろうと思ってね。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "お見送りだよ。君達の出発を見守ろうと思ってね。" timeout 60.0
        assert "お見送りだよ。君達の出発を見守ろうと思ってね。"
    testcase d_0244:
        description "chapters/4/script-ch4_2.rpy:822 そっか。どうもありがとな。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "そっか。どうもありがとな。" timeout 60.0
        assert "そっか。どうもありがとな。"
    testcase d_0245:
        description "chapters/4/script-ch4_2.rpy:828 （くいくい）"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "（くいくい）" timeout 60.0
        assert "（くいくい）"
    testcase d_0246:
        description "chapters/4/script-ch4_2.rpy:834 うん？なんだい、タバサ？"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "うん？なんだい、タバサ？" timeout 60.0
        assert "うん？なんだい、タバサ？"
    testcase d_0247:
        description "chapters/4/script-ch4_2.rpy:840 あなた、こっち。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "あなた、こっち。" timeout 60.0
        assert "あなた、こっち。"
    testcase d_0248:
        description "chapters/4/script-ch4_2.rpy:852 あなたとあなたはこっち。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "あなたとあなたはこっち。" timeout 60.0
        assert "あなたとあなたはこっち。"
    testcase d_0249:
        description "chapters/4/script-ch4_2.rpy:864 ルイズとハルナが一緒に座って、ダーリンは反対側に座ればいいって言ってるのよ、タバサは。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "ルイズとハルナが一緒に座って、ダーリンは反対側に座ればいいって言ってるのよ、タバサは。" timeout 60.0
        assert "ルイズとハルナが一緒に座って、ダーリンは反対側に座ればいいって言ってるのよ、タバサは。"
    testcase d_0250:
        description "chapters/4/script-ch4_2.rpy:867 それで、２人とも平等。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "それで、２人とも平等。" timeout 60.0
        assert "それで、２人とも平等。"
    testcase d_0251:
        description "chapters/4/script-ch4_2.rpy:873 ああ、なるほど。ありがとう、タバサ。なんだ、簡単な事じゃないか。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "ああ、なるほど。ありがとう、タバサ。なんだ、簡単な事じゃないか。" timeout 60.0
        assert "ああ、なるほど。ありがとう、タバサ。なんだ、簡単な事じゃないか。"
    testcase d_0252:
        description "chapters/4/script-ch4_2.rpy:888 それでは、皆様行ってまいります。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "それでは、皆様行ってまいります。" timeout 60.0
        assert "それでは、皆様行ってまいります。"
    testcase d_0253:
        description "chapters/4/script-ch4_2.rpy:894 頑張ってくるのじゃぞ。"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "頑張ってくるのじゃぞ。" timeout 60.0
        assert "頑張ってくるのじゃぞ。"
    testcase d_0254:
        description "chapters/4/script-ch4_2.rpy:896 （こうして俺達は、ようやく魔法学院を　出発した）"
        $ qa_reset_state()
        run Jump("ch4_2_235")
        advance until "（こうして俺達は、ようやく魔法学院を　出発した）" timeout 60.0
        assert "（こうして俺達は、ようやく魔法学院を　出発した）"
    testcase d_0255:
        description "chapters/4/script-ch4_2b.rpy:31 （シエスタ、ずいぶん落ち込んでた　みたいだけど、大丈夫かなぁ……）"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "（シエスタ、ずいぶん落ち込んでた　みたいだけど、大丈夫かなぁ……）" timeout 60.0
        assert "（シエスタ、ずいぶん落ち込んでた　みたいだけど、大丈夫かなぁ……）"
    testcase d_0256:
        description "chapters/4/script-ch4_2b.rpy:32 （確かに、春奈のことについて　ここまで面倒を見てもらったのに、　留守番って言われたらなぁ"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "（確かに、春奈のことについて　ここまで面倒を見てもらったのに、　留守番って言われたらなぁ……）" timeout 60.0
        assert "（確かに、春奈のことについて　ここまで面倒を見てもらったのに、　留守番って言われたらなぁ……）"
    testcase d_0257:
        description "chapters/4/script-ch4_2b.rpy:33 （って、本当に厨房でうずくまってるよ）"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "（って、本当に厨房でうずくまってるよ）" timeout 60.0
        assert "（って、本当に厨房でうずくまってるよ）"
    testcase d_0258:
        description "chapters/4/script-ch4_2b.rpy:39 わたしだけお留守番……。わたしだけお留守番……。わたしだけお留守番……。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "わたしだけお留守番……。わたしだけお留守番……。わたしだけお留守番……。" timeout 60.0
        assert "わたしだけお留守番……。わたしだけお留守番……。わたしだけお留守番……。"
    testcase d_0259:
        description "chapters/4/script-ch4_2b.rpy:48 相棒、こいつはかなり重症みたいだな。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "相棒、こいつはかなり重症みたいだな。" timeout 60.0
        assert "相棒、こいつはかなり重症みたいだな。"
    testcase d_0260:
        description "chapters/4/script-ch4_2b.rpy:50 （うーん。　なんて、なぐさめればいいんだろう）"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_2")
        advance until "（うーん。　なんて、なぐさめればいいんだろう）" timeout 60.0
        assert "（うーん。　なんて、なぐさめればいいんだろう）"
    testcase d_0261:
        description "chapters/4/script-ch4_2b.rpy:71 シエスタ。これは危険な任務なんだ。連れて行けるはずがないだろ？"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "シエスタ。これは危険な任務なんだ。連れて行けるはずがないだろ？" timeout 60.0
        assert "シエスタ。これは危険な任務なんだ。連れて行けるはずがないだろ？"
    testcase d_0262:
        description "chapters/4/script-ch4_2b.rpy:74 ……危険……な……任務。"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "……危険……な……任務。" timeout 60.0
        assert "……危険……な……任務。"
    testcase d_0263:
        description "chapters/4/script-ch4_2b.rpy:80 だから、ルイズはシエスタを連れて行かないんだ。理解してやってくれないか？"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "だから、ルイズはシエスタを連れて行かないんだ。理解してやってくれないか？" timeout 60.0
        assert "だから、ルイズはシエスタを連れて行かないんだ。理解してやってくれないか？"
    testcase d_0264:
        description "chapters/4/script-ch4_2b.rpy:86 駄目です！"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "駄目です！" timeout 60.0
        assert "駄目です！"
    testcase d_0265:
        description "chapters/4/script-ch4_2b.rpy:92 うわぁ……。"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "うわぁ……。" timeout 60.0
        assert "うわぁ……。"
    testcase d_0266:
        description "chapters/4/script-ch4_2b.rpy:98 危険な任務ならなおさらです。サイトさんだけ危険にさらすなんて、そんなこと……わたし、耐え"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "危険な任務ならなおさらです。サイトさんだけ危険にさらすなんて、そんなこと……わたし、耐えられません。" timeout 60.0
        assert "危険な任務ならなおさらです。サイトさんだけ危険にさらすなんて、そんなこと……わたし、耐えられません。"
    testcase d_0267:
        description "chapters/4/script-ch4_2b.rpy:108 シエスタ……。"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1348")
        advance until "シエスタ……。" timeout 60.0
        assert "シエスタ……。"
    testcase d_0268:
        description "chapters/4/script-ch4_2b.rpy:119 シエスタ。ちゃんとおみやげを買ってくるから、今回はあきらめてくれよ。"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "シエスタ。ちゃんとおみやげを買ってくるから、今回はあきらめてくれよ。" timeout 60.0
        assert "シエスタ。ちゃんとおみやげを買ってくるから、今回はあきらめてくれよ。"
    testcase d_0269:
        description "chapters/4/script-ch4_2b.rpy:122 おみやげ……。いらないです。"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "おみやげ……。いらないです。" timeout 60.0
        assert "おみやげ……。いらないです。"
    testcase d_0270:
        description "chapters/4/script-ch4_2b.rpy:128 うーん。おみやげでも駄目か……。"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "うーん。おみやげでも駄目か……。" timeout 60.0
        assert "うーん。おみやげでも駄目か……。"
    testcase d_0271:
        description "chapters/4/script-ch4_2b.rpy:134 じゃ、じゃあ……。サイトさん、帰ってきたらデートしてくれますか？"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "じゃ、じゃあ……。サイトさん、帰ってきたらデートしてくれますか？" timeout 60.0
        assert "じゃ、じゃあ……。サイトさん、帰ってきたらデートしてくれますか？"
    testcase d_0272:
        description "chapters/4/script-ch4_2b.rpy:144 で、デート？な、なんで？"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1349")
        advance until "で、デート？な、なんで？" timeout 60.0
        assert "で、デート？な、なんで？"
    testcase d_0273:
        description "chapters/4/script-ch4_2b.rpy:155 シエスタ。"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1350")
        advance until "シエスタ。" timeout 60.0
        assert "シエスタ。"
    testcase d_0274:
        description "chapters/4/script-ch4_2b.rpy:161 あ……。サイトさん……。"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1350")
        advance until "あ……。サイトさん……。" timeout 60.0
        assert "あ……。サイトさん……。"
    testcase d_0275:
        description "chapters/4/script-ch4_2b.rpy:167 駄目なものは駄目。もう大人なんだから、駄々をこねるもんじゃないよ。"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1350")
        advance until "駄目なものは駄目。もう大人なんだから、駄々をこねるもんじゃないよ。" timeout 60.0
        assert "駄目なものは駄目。もう大人なんだから、駄々をこねるもんじゃないよ。"
    testcase d_0276:
        description "chapters/4/script-ch4_2b.rpy:179 ああっ！！そうですよねっ！"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1351")
        advance until "ああっ！！そうですよねっ！" timeout 60.0
        assert "ああっ！！そうですよねっ！"
    testcase d_0277:
        description "chapters/4/script-ch4_2b.rpy:185 シエスタどうしたんだ？"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1351")
        advance until "シエスタどうしたんだ？" timeout 60.0
        assert "シエスタどうしたんだ？"
    testcase d_0278:
        description "chapters/4/script-ch4_2b.rpy:191 もう、わたしったら。ごめんなさい、サイトさん。心配してくれて、ありがとうございます。"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1351")
        advance until "もう、わたしったら。ごめんなさい、サイトさん。心配してくれて、ありがとうございます。" timeout 60.0
        assert "もう、わたしったら。ごめんなさい、サイトさん。心配してくれて、ありがとうございます。"
    testcase d_0279:
        description "chapters/4/script-ch4_2b.rpy:197 もう、大丈夫ですから、心配しないでください。"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1351")
        advance until "もう、大丈夫ですから、心配しないでください。" timeout 60.0
        assert "もう、大丈夫ですから、心配しないでください。"
    testcase d_0280:
        description "chapters/4/script-ch4_2b.rpy:203 それならいいけど……。"
        $ qa_reset_state()
        run Jump("ch4_2b_siesta_1351")
        advance until "それならいいけど……。" timeout 60.0
        assert "それならいいけど……。"
    testcase d_0281:
        description "chapters/4/script-ch4_2b.rpy:218 ダーリン、見つけた。"
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "ダーリン、見つけた。" timeout 60.0
        assert "ダーリン、見つけた。"
    testcase d_0282:
        description "chapters/4/script-ch4_2b.rpy:227 あ、キュルケ。"
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "あ、キュルケ。" timeout 60.0
        assert "あ、キュルケ。"
    testcase d_0283:
        description "chapters/4/script-ch4_2b.rpy:233 聞いたわよ、トリスタニアに出かけるんだって？"
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "聞いたわよ、トリスタニアに出かけるんだって？" timeout 60.0
        assert "聞いたわよ、トリスタニアに出かけるんだって？"
    testcase d_0284:
        description "chapters/4/script-ch4_2b.rpy:239 げっ。その話は秘密のはずだろ？どこから聞いたんだよ。"
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "げっ。その話は秘密のはずだろ？どこから聞いたんだよ。" timeout 60.0
        assert "げっ。その話は秘密のはずだろ？どこから聞いたんだよ。"
    testcase d_0285:
        description "chapters/4/script-ch4_2b.rpy:242 うーん、秘密。"
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "うーん、秘密。" timeout 60.0
        assert "うーん、秘密。"
    testcase d_0286:
        description "chapters/4/script-ch4_2b.rpy:248 ちぇーっ。"
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "ちぇーっ。" timeout 60.0
        assert "ちぇーっ。"
    testcase d_0287:
        description "chapters/4/script-ch4_2b.rpy:254 でも、理由までは聞いてなかったわ。一体どういう用事で出かけるの？"
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "でも、理由までは聞いてなかったわ。一体どういう用事で出かけるの？" timeout 60.0
        assert "でも、理由までは聞いてなかったわ。一体どういう用事で出かけるの？"
    testcase d_0288:
        description "chapters/4/script-ch4_2b.rpy:260 えーと……。"
        $ qa_reset_state()
        run Jump("date_kirche_ch4_2")
        advance until "えーと……。" timeout 60.0
        assert "えーと……。"
    testcase d_0289:
        description "chapters/4/script-ch4_2b.rpy:281 それはちょっと言えない事情だったり……。"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1353")
        advance until "それはちょっと言えない事情だったり……。" timeout 60.0
        assert "それはちょっと言えない事情だったり……。"
    testcase d_0290:
        description "chapters/4/script-ch4_2b.rpy:287 えー。つまらなーい。"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1353")
        advance until "えー。つまらなーい。" timeout 60.0
        assert "えー。つまらなーい。"
    testcase d_0291:
        description "chapters/4/script-ch4_2b.rpy:293 つまらなーいって言われても…。まぁ、秘密なの。"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1353")
        advance until "つまらなーいって言われても…。まぁ、秘密なの。" timeout 60.0
        assert "つまらなーいって言われても…。まぁ、秘密なの。"
    testcase d_0292:
        description "chapters/4/script-ch4_2b.rpy:304 せっかく春奈が異世界に来たんだし、ちょっと観光をと思って……。"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1354")
        advance until "せっかく春奈が異世界に来たんだし、ちょっと観光をと思って……。" timeout 60.0
        assert "せっかく春奈が異世界に来たんだし、ちょっと観光をと思って……。"
    testcase d_0293:
        description "chapters/4/script-ch4_2b.rpy:310 ホント?"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1354")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0294:
        description "chapters/4/script-ch4_2b.rpy:320 い、いや、本当。マジマジ。"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1354")
        advance until "い、いや、本当。マジマジ。" timeout 60.0
        assert "い、いや、本当。マジマジ。"
    testcase d_0295:
        description "chapters/4/script-ch4_2b.rpy:331 学院長に頼まれて買い物に行くことになっちまって。いやー、困ったなぁ。"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1355")
        advance until "学院長に頼まれて買い物に行くことになっちまって。いやー、困ったなぁ。" timeout 60.0
        assert "学院長に頼まれて買い物に行くことになっちまって。いやー、困ったなぁ。"
    testcase d_0296:
        description "chapters/4/script-ch4_2b.rpy:337 ホント?"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1355")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0297:
        description "chapters/4/script-ch4_2b.rpy:347 ほ、本当だとも。ほら、最近目が悪くなったとかで、眼鏡を新調したーとか。"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1355")
        advance until "ほ、本当だとも。ほら、最近目が悪くなったとかで、眼鏡を新調したーとか。" timeout 60.0
        assert "ほ、本当だとも。ほら、最近目が悪くなったとかで、眼鏡を新調したーとか。"
    testcase d_0298:
        description "chapters/4/script-ch4_2b.rpy:359 うーん……。"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "うーん……。" timeout 60.0
        assert "うーん……。"
    testcase d_0299:
        description "chapters/4/script-ch4_2b.rpy:362 まぁ、ダーリンが困ってるみたいだし、そういうことにしてあげるわ。"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "まぁ、ダーリンが困ってるみたいだし、そういうことにしてあげるわ。" timeout 60.0
        assert "まぁ、ダーリンが困ってるみたいだし、そういうことにしてあげるわ。"
    testcase d_0300:
        description "chapters/4/script-ch4_2b.rpy:368 でもでも。ダーリンとしばらく会えないかと思うと、寂しくなるわねぇ。"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "でもでも。ダーリンとしばらく会えないかと思うと、寂しくなるわねぇ。" timeout 60.0
        assert "でもでも。ダーリンとしばらく会えないかと思うと、寂しくなるわねぇ。"
    testcase d_0301:
        description "chapters/4/script-ch4_2b.rpy:374 もう、ぎゅーってしちゃうんだから。"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "もう、ぎゅーってしちゃうんだから。" timeout 60.0
        assert "もう、ぎゅーってしちゃうんだから。"
    testcase d_0302:
        description "chapters/4/script-ch4_2b.rpy:377 おい、キュルケ！やめろよ、みんな見てるじゃないかっ！"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "おい、キュルケ！やめろよ、みんな見てるじゃないかっ！" timeout 60.0
        assert "おい、キュルケ！やめろよ、みんな見てるじゃないかっ！"
    testcase d_0303:
        description "chapters/4/script-ch4_2b.rpy:380 どうして？別に、いいじゃない。会えない間の分の貯金！"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "どうして？別に、いいじゃない。会えない間の分の貯金！" timeout 60.0
        assert "どうして？別に、いいじゃない。会えない間の分の貯金！"
    testcase d_0304:
        description "chapters/4/script-ch4_2b.rpy:383 ほらほらー。"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "ほらほらー。" timeout 60.0
        assert "ほらほらー。"
    testcase d_0305:
        description "chapters/4/script-ch4_2b.rpy:386 か、かんべんしてくれー。"
        $ qa_reset_state()
        run Jump("ch4_2b_kirche_1356")
        advance until "か、かんべんしてくれー。" timeout 60.0
        assert "か、かんべんしてくれー。"
    testcase d_0306:
        description "chapters/4/script-ch4_2b.rpy:399 （あれ、タバサだ）"
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "（あれ、タバサだ）" timeout 60.0
        assert "（あれ、タバサだ）"
    testcase d_0307:
        description "chapters/4/script-ch4_2b.rpy:402 探してた。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "探してた。" timeout 60.0
        assert "探してた。"
    testcase d_0308:
        description "chapters/4/script-ch4_2b.rpy:411 俺のことを探してた？タバサにしては珍しいなぁ……。何かあったのか？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "俺のことを探してた？タバサにしては珍しいなぁ……。何かあったのか？" timeout 60.0
        assert "俺のことを探してた？タバサにしては珍しいなぁ……。何かあったのか？"
    testcase d_0309:
        description "chapters/4/script-ch4_2b.rpy:417 これ。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "これ。" timeout 60.0
        assert "これ。"
    testcase d_0310:
        description "chapters/4/script-ch4_2b.rpy:420 この本を……、俺にかい？"
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "この本を……、俺にかい？" timeout 60.0
        assert "この本を……、俺にかい？"
    testcase d_0311:
        description "chapters/4/script-ch4_2b.rpy:426 貸してあげる。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "貸してあげる。" timeout 60.0
        assert "貸してあげる。"
    testcase d_0312:
        description "chapters/4/script-ch4_2b.rpy:429 （パラパラとページをめくると、　貴族っぽい人の朝から晩までの生活を　収めた絵が載っていた"
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "（パラパラとページをめくると、　貴族っぽい人の朝から晩までの生活を　収めた絵が載っていた）" timeout 60.0
        assert "（パラパラとページをめくると、　貴族っぽい人の朝から晩までの生活を　収めた絵が載っていた）"
    testcase d_0313:
        description "chapters/4/script-ch4_2b.rpy:430 （あと文字が書いてあるけど……、　これ、なんの本だろう）"
        $ qa_reset_state()
        run Jump("date_tabitha_ch4_2")
        advance until "（あと文字が書いてあるけど……、　これ、なんの本だろう）" timeout 60.0
        assert "（あと文字が書いてあるけど……、　これ、なんの本だろう）"
    testcase d_0314:
        description "chapters/4/script-ch4_2b.rpy:451 これって、もしかして貴族の生活を表した本なのか？"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1358")
        advance until "これって、もしかして貴族の生活を表した本なのか？" timeout 60.0
        assert "これって、もしかして貴族の生活を表した本なのか？"
    testcase d_0315:
        description "chapters/4/script-ch4_2b.rpy:457 役に立てばと思って……。"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1358")
        advance until "役に立てばと思って……。" timeout 60.0
        assert "役に立てばと思って……。"
    testcase d_0316:
        description "chapters/4/script-ch4_2b.rpy:467 うーん、文字が読めればいいんだけどなぁ……。"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1358")
        advance until "うーん、文字が読めればいいんだけどなぁ……。" timeout 60.0
        assert "うーん、文字が読めればいいんだけどなぁ……。"
    testcase d_0317:
        description "chapters/4/script-ch4_2b.rpy:481 これって、もしかして、タバサの家のならわしを描いた本なのか？"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1359")
        advance until "これって、もしかして、タバサの家のならわしを描いた本なのか？" timeout 60.0
        assert "これって、もしかして、タバサの家のならわしを描いた本なのか？"
    testcase d_0318:
        description "chapters/4/script-ch4_2b.rpy:487 ぜんぜん違う。"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1359")
        advance until "ぜんぜん違う。" timeout 60.0
        assert "ぜんぜん違う。"
    testcase d_0319:
        description "chapters/4/script-ch4_2b.rpy:497 おい、相棒。これは貴族の生活の作法を示した本だぜ。"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1359")
        advance until "おい、相棒。これは貴族の生活の作法を示した本だぜ。" timeout 60.0
        assert "おい、相棒。これは貴族の生活の作法を示した本だぜ。"
    testcase d_0320:
        description "chapters/4/script-ch4_2b.rpy:517 これって、もしかして何かの物語の本なのか？"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1360")
        advance until "これって、もしかして何かの物語の本なのか？" timeout 60.0
        assert "これって、もしかして何かの物語の本なのか？"
    testcase d_0321:
        description "chapters/4/script-ch4_2b.rpy:520 駄目。"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1360")
        advance until "駄目。" timeout 60.0
        assert "駄目。"
    testcase d_0322:
        description "chapters/4/script-ch4_2b.rpy:529 おい、相棒。これは貴族の生活の作法を示した本だぜ。"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1360")
        advance until "おい、相棒。これは貴族の生活の作法を示した本だぜ。" timeout 60.0
        assert "おい、相棒。これは貴族の生活の作法を示した本だぜ。"
    testcase d_0323:
        description "chapters/4/script-ch4_2b.rpy:549 情けねーなー。相棒はいいかげん文字も読めるようにならねーとなぁ。"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "情けねーなー。相棒はいいかげん文字も読めるようにならねーとなぁ。" timeout 60.0
        assert "情けねーなー。相棒はいいかげん文字も読めるようにならねーとなぁ。"
    testcase d_0324:
        description "chapters/4/script-ch4_2b.rpy:555 しょうがないだろ？この世界にずっといるわけでもないんだし。"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "しょうがないだろ？この世界にずっといるわけでもないんだし。" timeout 60.0
        assert "しょうがないだろ？この世界にずっといるわけでもないんだし。"
    testcase d_0325:
        description "chapters/4/script-ch4_2b.rpy:564 文字なら、俺が読めるんだ。後で読み聞かせてやるよ。"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "文字なら、俺が読めるんだ。後で読み聞かせてやるよ。" timeout 60.0
        assert "文字なら、俺が読めるんだ。後で読み聞かせてやるよ。"
    testcase d_0326:
        description "chapters/4/script-ch4_2b.rpy:570 そ、そうか？"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "そ、そうか？" timeout 60.0
        assert "そ、そうか？"
    testcase d_0327:
        description "chapters/4/script-ch4_2b.rpy:576 いやー、作法なんていわれると緊張するけど、分かっておいたほうがいいよな。"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "いやー、作法なんていわれると緊張するけど、分かっておいたほうがいいよな。" timeout 60.0
        assert "いやー、作法なんていわれると緊張するけど、分かっておいたほうがいいよな。"
    testcase d_0328:
        description "chapters/4/script-ch4_2b.rpy:580 そういうこった。せっかく絵の多い本を選んでくれたんだ。そこの娘っ子に感謝するんだな。"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "そういうこった。せっかく絵の多い本を選んでくれたんだ。そこの娘っ子に感謝するんだな。" timeout 60.0
        assert "そういうこった。せっかく絵の多い本を選んでくれたんだ。そこの娘っ子に感謝するんだな。"
    testcase d_0329:
        description "chapters/4/script-ch4_2b.rpy:586 え、俺のために……。わざわざ？"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "え、俺のために……。わざわざ？" timeout 60.0
        assert "え、俺のために……。わざわざ？"
    testcase d_0330:
        description "chapters/4/script-ch4_2b.rpy:597 ありがとう、タバサ。恩に着るよ。"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "ありがとう、タバサ。恩に着るよ。" timeout 60.0
        assert "ありがとう、タバサ。恩に着るよ。"
    testcase d_0331:
        description "chapters/4/script-ch4_2b.rpy:603 うん……。"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "うん……。" timeout 60.0
        assert "うん……。"
    testcase d_0332:
        description "chapters/4/script-ch4_2b.rpy:608 （あれ、でもいつタバサに貴族に会う　なんて話をしたっけ？）"
        $ qa_reset_state()
        run Jump("ch4_2b_tabitha_1361")
        advance until "（あれ、でもいつタバサに貴族に会う　なんて話をしたっけ？）" timeout 60.0
        assert "（あれ、でもいつタバサに貴族に会う　なんて話をしたっけ？）"
    testcase d_0333:
        description "chapters/4/script-ch4_2b.rpy:623 あっ、平賀くん？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "あっ、平賀くん？" timeout 60.0
        assert "あっ、平賀くん？"
    testcase d_0334:
        description "chapters/4/script-ch4_2b.rpy:632 えーと、どなたですか？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "えーと、どなたですか？" timeout 60.0
        assert "えーと、どなたですか？"
    testcase d_0335:
        description "chapters/4/script-ch4_2b.rpy:635 平賀くん、お世辞うまいんだから。私よ、私。春奈よ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "平賀くん、お世辞うまいんだから。私よ、私。春奈よ。" timeout 60.0
        assert "平賀くん、お世辞うまいんだから。私よ、私。春奈よ。"
    testcase d_0336:
        description "chapters/4/script-ch4_2b.rpy:641 なんだ、春奈だったのか？一瞬誰だか分からなかったよ。どうしたんだよ、その服。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "なんだ、春奈だったのか？一瞬誰だか分からなかったよ。どうしたんだよ、その服。" timeout 60.0
        assert "なんだ、春奈だったのか？一瞬誰だか分からなかったよ。どうしたんだよ、その服。"
    testcase d_0337:
        description "chapters/4/script-ch4_2b.rpy:647 ルイズさんがいつも同じ服じゃつまらないでしょって貸してくれたの。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "ルイズさんがいつも同じ服じゃつまらないでしょって貸してくれたの。" timeout 60.0
        assert "ルイズさんがいつも同じ服じゃつまらないでしょって貸してくれたの。"
    testcase d_0338:
        description "chapters/4/script-ch4_2b.rpy:653 へぇ～、あのルイズがね……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "へぇ～、あのルイズがね……。" timeout 60.0
        assert "へぇ～、あのルイズがね……。"
    testcase d_0339:
        description "chapters/4/script-ch4_2b.rpy:659 平賀くん、どうかな？制服以外を着るのって久しぶりだから恥ずかしくって。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "平賀くん、どうかな？制服以外を着るのって久しぶりだから恥ずかしくって。" timeout 60.0
        assert "平賀くん、どうかな？制服以外を着るのって久しぶりだから恥ずかしくって。"
    testcase d_0340:
        description "chapters/4/script-ch4_2b.rpy:664 （そうだなぁ……）"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_2")
        advance until "（そうだなぁ……）" timeout 60.0
        assert "（そうだなぁ……）"
    testcase d_0341:
        description "chapters/4/script-ch4_2b.rpy:685 よく似合ってるんじゃないか？"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1363")
        advance until "よく似合ってるんじゃないか？" timeout 60.0
        assert "よく似合ってるんじゃないか？"
    testcase d_0342:
        description "chapters/4/script-ch4_2b.rpy:691 そ、そうかな？"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1363")
        advance until "そ、そうかな？" timeout 60.0
        assert "そ、そうかな？"
    testcase d_0343:
        description "chapters/4/script-ch4_2b.rpy:701 さっきも言ったと思うけど、最近ずっと制服だったでしょ？"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1363")
        advance until "さっきも言ったと思うけど、最近ずっと制服だったでしょ？" timeout 60.0
        assert "さっきも言ったと思うけど、最近ずっと制服だったでしょ？"
    testcase d_0344:
        description "chapters/4/script-ch4_2b.rpy:707 違う服を着ると、楽しい気分になっちゃうの。やっぱり服って重要なのね。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1363")
        advance until "違う服を着ると、楽しい気分になっちゃうの。やっぱり服って重要なのね。" timeout 60.0
        assert "違う服を着ると、楽しい気分になっちゃうの。やっぱり服って重要なのね。"
    testcase d_0345:
        description "chapters/4/script-ch4_2b.rpy:718 俺も新しい服が欲しいなぁ。この世界に来てからほとんどこれだからなぁ。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1364")
        advance until "俺も新しい服が欲しいなぁ。この世界に来てからほとんどこれだからなぁ。" timeout 60.0
        assert "俺も新しい服が欲しいなぁ。この世界に来てからほとんどこれだからなぁ。"
    testcase d_0346:
        description "chapters/4/script-ch4_2b.rpy:724 私にお金があったら、買ってあげられるんだけどな……。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1364")
        advance until "私にお金があったら、買ってあげられるんだけどな……。" timeout 60.0
        assert "私にお金があったら、買ってあげられるんだけどな……。"
    testcase d_0347:
        description "chapters/4/script-ch4_2b.rpy:730 いや、その気持ちだけでもうれしいって。ホント、春奈のそういうところが、ルイズに少しでもあ"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1364")
        advance until "いや、その気持ちだけでもうれしいって。ホント、春奈のそういうところが、ルイズに少しでもあったらなぁ……。" timeout 60.0
        assert "いや、その気持ちだけでもうれしいって。ホント、春奈のそういうところが、ルイズに少しでもあったらなぁ……。"
    testcase d_0348:
        description "chapters/4/script-ch4_2b.rpy:736 あら、ルイズさんは平賀くんが思ってるほど、ひどい人じゃないわよ。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1364")
        advance until "あら、ルイズさんは平賀くんが思ってるほど、ひどい人じゃないわよ。" timeout 60.0
        assert "あら、ルイズさんは平賀くんが思ってるほど、ひどい人じゃないわよ。"
    testcase d_0349:
        description "chapters/4/script-ch4_2b.rpy:742 ホント?"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1364")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0350:
        description "chapters/4/script-ch4_2b.rpy:753 馬子にも衣装とはよく言ったもので……。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1365")
        advance until "馬子にも衣装とはよく言ったもので……。" timeout 60.0
        assert "馬子にも衣装とはよく言ったもので……。"
    testcase d_0351:
        description "chapters/4/script-ch4_2b.rpy:759 平賀くん、ひっどーい。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1365")
        advance until "平賀くん、ひっどーい。" timeout 60.0
        assert "平賀くん、ひっどーい。"
    testcase d_0352:
        description "chapters/4/script-ch4_2b.rpy:768 いや、冗談だよ、冗談。なかなか似合ってると思うぜ。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1365")
        advance until "いや、冗談だよ、冗談。なかなか似合ってると思うぜ。" timeout 60.0
        assert "いや、冗談だよ、冗談。なかなか似合ってると思うぜ。"
    testcase d_0353:
        description "chapters/4/script-ch4_2b.rpy:774 そ、そうかな？ありがとう、平賀くん。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1365")
        advance until "そ、そうかな？ありがとう、平賀くん。" timeout 60.0
        assert "そ、そうかな？ありがとう、平賀くん。"
    testcase d_0354:
        description "chapters/4/script-ch4_2b.rpy:780 い、いやなに。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1365")
        advance until "い、いやなに。" timeout 60.0
        assert "い、いやなに。"
    testcase d_0355:
        description "chapters/4/script-ch4_2b.rpy:791 ところで、こう言っちゃあなんだけど、ルイズの服ってちょっと小さくなかった？"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "ところで、こう言っちゃあなんだけど、ルイズの服ってちょっと小さくなかった？" timeout 60.0
        assert "ところで、こう言っちゃあなんだけど、ルイズの服ってちょっと小さくなかった？"
    testcase d_0356:
        description "chapters/4/script-ch4_2b.rpy:797 ギク。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "ギク。" timeout 60.0
        assert "ギク。"
    testcase d_0357:
        description "chapters/4/script-ch4_2b.rpy:803 ほら、ルイズって小柄だろ？春奈のサイズに合うかなぁって思って。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "ほら、ルイズって小柄だろ？春奈のサイズに合うかなぁって思って。" timeout 60.0
        assert "ほら、ルイズって小柄だろ？春奈のサイズに合うかなぁって思って。"
    testcase d_0358:
        description "chapters/4/script-ch4_2b.rpy:809 実は、ちょっときついなぁって思ってたんだ。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "実は、ちょっときついなぁって思ってたんだ。" timeout 60.0
        assert "実は、ちょっときついなぁって思ってたんだ。"
    testcase d_0359:
        description "chapters/4/script-ch4_2b.rpy:815 あ、やっぱり？"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "あ、やっぱり？" timeout 60.0
        assert "あ、やっぱり？"
    testcase d_0360:
        description "chapters/4/script-ch4_2b.rpy:833 平賀くんのエッチ。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "平賀くんのエッチ。" timeout 60.0
        assert "平賀くんのエッチ。"
    testcase d_0361:
        description "chapters/4/script-ch4_2b.rpy:839 女の子にそんなこと聞いてると、ルイズさんじゃないけど、お仕置きしちゃうぞ。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "女の子にそんなこと聞いてると、ルイズさんじゃないけど、お仕置きしちゃうぞ。" timeout 60.0
        assert "女の子にそんなこと聞いてると、ルイズさんじゃないけど、お仕置きしちゃうぞ。"
    testcase d_0362:
        description "chapters/4/script-ch4_2b.rpy:845 い、いや、それは勘弁してー。"
        $ qa_reset_state()
        run Jump("ch4_2b_haruna_1366")
        advance until "い、いや、それは勘弁してー。" timeout 60.0
        assert "い、いや、それは勘弁してー。"
    testcase d_0363:
        description "chapters/4/script-ch4_3.rpy:36 （魔法学院を出てから　どれぐらい馬車に揺られたのだろう？）"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "（魔法学院を出てから　どれぐらい馬車に揺られたのだろう？）" timeout 60.0
        assert "（魔法学院を出てから　どれぐらい馬車に揺られたのだろう？）"
    testcase d_0364:
        description "chapters/4/script-ch4_3.rpy:38 （まだ、空は明るいな。　着くのは夕方くらいかな？）"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "（まだ、空は明るいな。　着くのは夕方くらいかな？）" timeout 60.0
        assert "（まだ、空は明るいな。　着くのは夕方くらいかな？）"
    testcase d_0365:
        description "chapters/4/script-ch4_3.rpy:41 ……すぅ……すぅ。"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "……すぅ……すぅ。" timeout 60.0
        assert "……すぅ……すぅ。"
    testcase d_0366:
        description "chapters/4/script-ch4_3.rpy:44 ……んぅ……んっ……。"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "……んぅ……んっ……。" timeout 60.0
        assert "……んぅ……んっ……。"
    testcase d_0367:
        description "chapters/4/script-ch4_3.rpy:46 （２人仲良く寄り添って、眠ってるよ）"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "（２人仲良く寄り添って、眠ってるよ）" timeout 60.0
        assert "（２人仲良く寄り添って、眠ってるよ）"
    testcase d_0368:
        description "chapters/4/script-ch4_3.rpy:48 （朝からずっと馬車の中だもんなぁ。　まぁ、無理もないか……。　俺も、ひと眠りするかなぁ？"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "（朝からずっと馬車の中だもんなぁ。　まぁ、無理もないか……。　俺も、ひと眠りするかなぁ？）" timeout 60.0
        assert "（朝からずっと馬車の中だもんなぁ。　まぁ、無理もないか……。　俺も、ひと眠りするかなぁ？）"
    testcase d_0369:
        description "chapters/4/script-ch4_3.rpy:60 うわっ……なんてひでぇ道なんだっ！！"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "うわっ……なんてひでぇ道なんだっ！！" timeout 60.0
        assert "うわっ……なんてひでぇ道なんだっ！！"
    testcase d_0370:
        description "chapters/4/script-ch4_3.rpy:66 って、置いてあった荷物が倒れてくる……。うわぁ……。"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "って、置いてあった荷物が倒れてくる……。うわぁ……。" timeout 60.0
        assert "って、置いてあった荷物が倒れてくる……。うわぁ……。"
    testcase d_0371:
        description "chapters/4/script-ch4_3.rpy:72 ぐはぁ……ってぇ……。メチャクチャ重いでやんの……。一体、何が入ってんだ、これ？"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "ぐはぁ……ってぇ……。メチャクチャ重いでやんの……。一体、何が入ってんだ、これ？" timeout 60.0
        assert "ぐはぁ……ってぇ……。メチャクチャ重いでやんの……。一体、何が入ってんだ、これ？"
    testcase d_0372:
        description "chapters/4/script-ch4_3.rpy:78 どうしたんだ、相棒？ずいぶんなうめき声を出してたじゃねーか？"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "どうしたんだ、相棒？ずいぶんなうめき声を出してたじゃねーか？" timeout 60.0
        assert "どうしたんだ、相棒？ずいぶんなうめき声を出してたじゃねーか？"
    testcase d_0373:
        description "chapters/4/script-ch4_3.rpy:84 馬車が揺れたと思ったら、立ててあった荷物が俺に倒れてきたんだよ。"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "馬車が揺れたと思ったら、立ててあった荷物が俺に倒れてきたんだよ。" timeout 60.0
        assert "馬車が揺れたと思ったら、立ててあった荷物が俺に倒れてきたんだよ。"
    testcase d_0374:
        description "chapters/4/script-ch4_3.rpy:87 んぁんっ。"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "んぁんっ。" timeout 60.0
        assert "んぁんっ。"
    testcase d_0375:
        description "chapters/4/script-ch4_3.rpy:93 うわわぅわぁ！に、荷物がしゃべった！！"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "うわわぅわぁ！に、荷物がしゃべった！！" timeout 60.0
        assert "うわわぅわぁ！に、荷物がしゃべった！！"
    testcase d_0376:
        description "chapters/4/script-ch4_3.rpy:99 荷物がしゃべる？寝ぼけてるんじゃねーのか、相棒っ？"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "荷物がしゃべる？寝ぼけてるんじゃねーのか、相棒っ？" timeout 60.0
        assert "荷物がしゃべる？寝ぼけてるんじゃねーのか、相棒っ？"
    testcase d_0377:
        description "chapters/4/script-ch4_3.rpy:105 いや、お前に言われたくないって……。それとも、この世界は何でもかんでもしゃべるって世界な"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "いや、お前に言われたくないって……。それとも、この世界は何でもかんでもしゃべるって世界なのか？" timeout 60.0
        assert "いや、お前に言われたくないって……。それとも、この世界は何でもかんでもしゃべるって世界なのか？"
    testcase d_0378:
        description "chapters/4/script-ch4_3.rpy:112 ……うるさいわねぇ。眠れやしないじゃない。"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "……うるさいわねぇ。眠れやしないじゃない。" timeout 60.0
        assert "……うるさいわねぇ。眠れやしないじゃない。"
    testcase d_0379:
        description "chapters/4/script-ch4_3.rpy:115 立ててあった荷物が倒れてきたんだよ。そうしたら、荷物がしゃべるし。なんだか、やわらかいし"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "立ててあった荷物が倒れてきたんだよ。そうしたら、荷物がしゃべるし。なんだか、やわらかいし……。" timeout 60.0
        assert "立ててあった荷物が倒れてきたんだよ。そうしたら、荷物がしゃべるし。なんだか、やわらかいし……。"
    testcase d_0380:
        description "chapters/4/script-ch4_3.rpy:118 サイト、一体何言ってるの？"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "サイト、一体何言ってるの？" timeout 60.0
        assert "サイト、一体何言ってるの？"
    testcase d_0381:
        description "chapters/4/script-ch4_3.rpy:121 と、とにかく、中身を開けて確かめてみようぜ。"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "と、とにかく、中身を開けて確かめてみようぜ。" timeout 60.0
        assert "と、とにかく、中身を開けて確かめてみようぜ。"
    testcase d_0382:
        description "chapters/4/script-ch4_3.rpy:127 あはっ、ついて来ちゃいましたっ。"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "あはっ、ついて来ちゃいましたっ。" timeout 60.0
        assert "あはっ、ついて来ちゃいましたっ。"
    testcase d_0383:
        description "chapters/4/script-ch4_3.rpy:144 ……てへっ。"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "……てへっ。" timeout 60.0
        assert "……てへっ。"
    testcase d_0384:
        description "chapters/4/script-ch4_3.rpy:147 な、なんでお留守番のシエスタさんが、ここに？"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "な、なんでお留守番のシエスタさんが、ここに？" timeout 60.0
        assert "な、なんでお留守番のシエスタさんが、ここに？"
    testcase d_0385:
        description "chapters/4/script-ch4_3.rpy:153 今すぐ、荷物袋の口をしばりなさいっ！"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "今すぐ、荷物袋の口をしばりなさいっ！" timeout 60.0
        assert "今すぐ、荷物袋の口をしばりなさいっ！"
    testcase d_0386:
        description "chapters/4/script-ch4_3.rpy:156 えっ!?"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "えっ!?" timeout 60.0
        assert "えっ!?"
    testcase d_0387:
        description "chapters/4/script-ch4_3.rpy:159 なんでだよっ！？"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "なんでだよっ！？" timeout 60.0
        assert "なんでだよっ！？"
    testcase d_0388:
        description "chapters/4/script-ch4_3.rpy:162 捨てるの。運が良ければ、旅芸人の一行が拾ってくれるわ。"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "捨てるの。運が良ければ、旅芸人の一行が拾ってくれるわ。" timeout 60.0
        assert "捨てるの。運が良ければ、旅芸人の一行が拾ってくれるわ。"
    testcase d_0389:
        description "chapters/4/script-ch4_3.rpy:167 （……ってか、ルイズっ！！　ホントに袋の口を締め上げてるし！！）"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "（……ってか、ルイズっ！！　ホントに袋の口を締め上げてるし！！）" timeout 60.0
        assert "（……ってか、ルイズっ！！　ホントに袋の口を締め上げてるし！！）"
    testcase d_0390:
        description "chapters/4/script-ch4_3.rpy:175 ご、ごめんなさいミス・ヴァリエール！！許してくださいっ……うああああっ！？"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "ご、ごめんなさいミス・ヴァリエール！！許してくださいっ……うああああっ！？" timeout 60.0
        assert "ご、ごめんなさいミス・ヴァリエール！！許してくださいっ……うああああっ！？"
    testcase d_0391:
        description "chapters/4/script-ch4_3.rpy:181 おい、本気かよっ！？落ち着けって、ルイズっ！！"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "おい、本気かよっ！？落ち着けって、ルイズっ！！" timeout 60.0
        assert "おい、本気かよっ！？落ち着けって、ルイズっ！！"
    testcase d_0392:
        description "chapters/4/script-ch4_3.rpy:187 わ、わたし、皆さんのお役に立ちますから。一生懸命に頑張りますから、そのっ……ご、ご一緒さ"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "わ、わたし、皆さんのお役に立ちますから。一生懸命に頑張りますから、そのっ……ご、ご一緒させてくださいっ！！" timeout 60.0
        assert "わ、わたし、皆さんのお役に立ちますから。一生懸命に頑張りますから、そのっ……ご、ご一緒させてくださいっ！！"
    testcase d_0393:
        description "chapters/4/script-ch4_3.rpy:193 シエスタは留守番って言ったじゃないっ！もしかして、サイトの仕業ってことは……！"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "シエスタは留守番って言ったじゃないっ！もしかして、サイトの仕業ってことは……！" timeout 60.0
        assert "シエスタは留守番って言ったじゃないっ！もしかして、サイトの仕業ってことは……！"
    testcase d_0394:
        description "chapters/4/script-ch4_3.rpy:199 ちょ、ちょっと待てよ。俺がそんなことするはずないだろ？"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "ちょ、ちょっと待てよ。俺がそんなことするはずないだろ？" timeout 60.0
        assert "ちょ、ちょっと待てよ。俺がそんなことするはずないだろ？"
    testcase d_0395:
        description "chapters/4/script-ch4_3.rpy:206 ごめんなさい、ミス・ヴァリエール。サイトさんは悪くありません。すべて、わたくしの独断です"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "ごめんなさい、ミス・ヴァリエール。サイトさんは悪くありません。すべて、わたくしの独断です。" timeout 60.0
        assert "ごめんなさい、ミス・ヴァリエール。サイトさんは悪くありません。すべて、わたくしの独断です。"
    testcase d_0396:
        description "chapters/4/script-ch4_3.rpy:212 シエスタ……。"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "シエスタ……。" timeout 60.0
        assert "シエスタ……。"
    testcase d_0397:
        description "chapters/4/script-ch4_3.rpy:215 わたくし、ハルナさんや、サイトさんのことが心配で、それでついつい密航者みたいなまねをして"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "わたくし、ハルナさんや、サイトさんのことが心配で、それでついつい密航者みたいなまねをしてしまったのです。" timeout 60.0
        assert "わたくし、ハルナさんや、サイトさんのことが心配で、それでついつい密航者みたいなまねをしてしまったのです。"
    testcase d_0398:
        description "chapters/4/script-ch4_3.rpy:221 わたしが入っていなかったことが気になるけど……。でも、サイト、一体どうする気？"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "わたしが入っていなかったことが気になるけど……。でも、サイト、一体どうする気？" timeout 60.0
        assert "わたしが入っていなかったことが気になるけど……。でも、サイト、一体どうする気？"
    testcase d_0399:
        description "chapters/4/script-ch4_3.rpy:227 どうするって言われてもなぁ……。でも、このまま学校に戻るわけにもいかないだろ？"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "どうするって言われてもなぁ……。でも、このまま学校に戻るわけにもいかないだろ？" timeout 60.0
        assert "どうするって言われてもなぁ……。でも、このまま学校に戻るわけにもいかないだろ？"
    testcase d_0400:
        description "chapters/4/script-ch4_3.rpy:233 このまま王宮に行くのよ！理由も無いのに連れて行けるわけないでしょ？"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "このまま王宮に行くのよ！理由も無いのに連れて行けるわけないでしょ？" timeout 60.0
        assert "このまま王宮に行くのよ！理由も無いのに連れて行けるわけないでしょ？"
    testcase d_0401:
        description "chapters/4/script-ch4_3.rpy:246 サイト。シエスタの事は、なんて説明する気？"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "サイト。シエスタの事は、なんて説明する気？" timeout 60.0
        assert "サイト。シエスタの事は、なんて説明する気？"
    testcase d_0402:
        description "chapters/4/script-ch4_3.rpy:252 シエスタの事はなぁ……。"
        $ qa_reset_state()
        run Jump("ch4_3")
        advance until "シエスタの事はなぁ……。" timeout 60.0
        assert "シエスタの事はなぁ……。"
    testcase d_0403:
        description "chapters/4/script-ch4_3.rpy:274 俺の妹って説明するのは？"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "俺の妹って説明するのは？" timeout 60.0
        assert "俺の妹って説明するのは？"
    testcase d_0404:
        description "chapters/4/script-ch4_3.rpy:280 ……はあっ！？"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "……はあっ！？" timeout 60.0
        assert "……はあっ！？"
    testcase d_0405:
        description "chapters/4/script-ch4_3.rpy:289 えっ!?"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "えっ!?" timeout 60.0
        assert "えっ!?"
    testcase d_0406:
        description "chapters/4/script-ch4_3.rpy:295 ほら、シエスタって、黒い髪で、黒い瞳だろ？俺の妹って言っても通るんじゃないかなぁ？"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "ほら、シエスタって、黒い髪で、黒い瞳だろ？俺の妹って言っても通るんじゃないかなぁ？" timeout 60.0
        assert "ほら、シエスタって、黒い髪で、黒い瞳だろ？俺の妹って言っても通るんじゃないかなぁ？"
    testcase d_0407:
        description "chapters/4/script-ch4_3.rpy:298 え、ええっと……。お兄ちゃんがいいかしら？それともお兄様かしら？"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "え、ええっと……。お兄ちゃんがいいかしら？それともお兄様かしら？" timeout 60.0
        assert "え、ええっと……。お兄ちゃんがいいかしら？それともお兄様かしら？"
    testcase d_0408:
        description "chapters/4/script-ch4_3.rpy:304 ああっ、どれにしましょう！悩んでしまいます……。"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "ああっ、どれにしましょう！悩んでしまいます……。" timeout 60.0
        assert "ああっ、どれにしましょう！悩んでしまいます……。"
    testcase d_0409:
        description "chapters/4/script-ch4_3.rpy:313 そんなこと悩まなくていい！もっと別な案はないの？"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "そんなこと悩まなくていい！もっと別な案はないの？" timeout 60.0
        assert "そんなこと悩まなくていい！もっと別な案はないの？"
    testcase d_0410:
        description "chapters/4/script-ch4_3.rpy:319 それじゃ、ルイズのメイドっていうのはどうだ？"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "それじゃ、ルイズのメイドっていうのはどうだ？" timeout 60.0
        assert "それじゃ、ルイズのメイドっていうのはどうだ？"
    testcase d_0411:
        description "chapters/4/script-ch4_3.rpy:325 ま、まぁ、妥当な案ね。それでいいんじゃない？"
        $ qa_reset_state()
        run Jump("ch4_3_237")
        advance until "ま、まぁ、妥当な案ね。それでいいんじゃない？" timeout 60.0
        assert "ま、まぁ、妥当な案ね。それでいいんじゃない？"
    testcase d_0412:
        description "chapters/4/script-ch4_3.rpy:340 ルイズのメイドっていうのはどうだ？"
        $ qa_reset_state()
        run Jump("ch4_3_238")
        advance until "ルイズのメイドっていうのはどうだ？" timeout 60.0
        assert "ルイズのメイドっていうのはどうだ？"
    testcase d_0413:
        description "chapters/4/script-ch4_3.rpy:353 はいっ！サイトさんに代わって、色々と身の回りのお世話をいたしますわっ。"
        $ qa_reset_state()
        run Jump("ch4_3_238")
        advance until "はいっ！サイトさんに代わって、色々と身の回りのお世話をいたしますわっ。" timeout 60.0
        assert "はいっ！サイトさんに代わって、色々と身の回りのお世話をいたしますわっ。"
    testcase d_0414:
        description "chapters/4/script-ch4_3.rpy:359 何かひっかかる言い方だけど……。まぁいいわ。"
        $ qa_reset_state()
        run Jump("ch4_3_238")
        advance until "何かひっかかる言い方だけど……。まぁいいわ。" timeout 60.0
        assert "何かひっかかる言い方だけど……。まぁいいわ。"
    testcase d_0415:
        description "chapters/4/script-ch4_3.rpy:374 素直に話せばいいんじゃないか。お姫さまなら、きっと分かってくれるさ。"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "素直に話せばいいんじゃないか。お姫さまなら、きっと分かってくれるさ。" timeout 60.0
        assert "素直に話せばいいんじゃないか。お姫さまなら、きっと分かってくれるさ。"
    testcase d_0416:
        description "chapters/4/script-ch4_3.rpy:380 ……それしかないのは、分かってるけど……。ウソついたって仕方がないわけだし。"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "……それしかないのは、分かってるけど……。ウソついたって仕方がないわけだし。" timeout 60.0
        assert "……それしかないのは、分かってるけど……。ウソついたって仕方がないわけだし。"
    testcase d_0417:
        description "chapters/4/script-ch4_3.rpy:389 そうかっ……良かったなシエスタ。"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "そうかっ……良かったなシエスタ。" timeout 60.0
        assert "そうかっ……良かったなシエスタ。"
    testcase d_0418:
        description "chapters/4/script-ch4_3.rpy:395 でもダメ。"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "でもダメ。" timeout 60.0
        assert "でもダメ。"
    testcase d_0419:
        description "chapters/4/script-ch4_3.rpy:401 えっ!?"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "えっ!?" timeout 60.0
        assert "えっ!?"
    testcase d_0420:
        description "chapters/4/script-ch4_3.rpy:407 一応わたしのメイドってことにしておいて。じゃないといろいろ問題が起きそうだし……。"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "一応わたしのメイドってことにしておいて。じゃないといろいろ問題が起きそうだし……。" timeout 60.0
        assert "一応わたしのメイドってことにしておいて。じゃないといろいろ問題が起きそうだし……。"
    testcase d_0421:
        description "chapters/4/script-ch4_3.rpy:413 はい、分かりました！"
        $ qa_reset_state()
        run Jump("ch4_3_239")
        advance until "はい、分かりました！" timeout 60.0
        assert "はい、分かりました！"
    testcase d_0422:
        description "chapters/4/script-ch4_3.rpy:424 （まぁ、そんなわけで……。　結局、ルイズ、春奈、シエスタの３人と　王宮に向かうことになっ"
        $ qa_reset_state()
        run Jump("ch4_3_240")
        advance until "（まぁ、そんなわけで……。　結局、ルイズ、春奈、シエスタの３人と　王宮に向かうことになった）" timeout 60.0
        assert "（まぁ、そんなわけで……。　結局、ルイズ、春奈、シエスタの３人と　王宮に向かうことになった）"
    testcase d_0423:
        description "chapters/4/script-ch4_3.rpy:440 ……平賀くん。"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "……平賀くん。" timeout 60.0
        assert "……平賀くん。"
    testcase d_0424:
        description "chapters/4/script-ch4_3.rpy:443 んんっ……。"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "んんっ……。" timeout 60.0
        assert "んんっ……。"
    testcase d_0425:
        description "chapters/4/script-ch4_3.rpy:446 平賀くんってば。"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "平賀くんってば。" timeout 60.0
        assert "平賀くんってば。"
    testcase d_0426:
        description "chapters/4/script-ch4_3.rpy:449 ああっ、ごめん……。トリスタニアに着いたんだね？"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "ああっ、ごめん……。トリスタニアに着いたんだね？" timeout 60.0
        assert "ああっ、ごめん……。トリスタニアに着いたんだね？"
    testcase d_0427:
        description "chapters/4/script-ch4_3.rpy:455 まったく……。何を寝ぼけてるの？もう下校時間でしょ。"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "まったく……。何を寝ぼけてるの？もう下校時間でしょ。" timeout 60.0
        assert "まったく……。何を寝ぼけてるの？もう下校時間でしょ。"
    testcase d_0428:
        description "chapters/4/script-ch4_3.rpy:458 ……！？"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "……！？" timeout 60.0
        assert "……！？"
    testcase d_0429:
        description "chapters/4/script-ch4_3.rpy:461 あれ……。ここは学校じゃないか。"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "あれ……。ここは学校じゃないか。" timeout 60.0
        assert "あれ……。ここは学校じゃないか。"
    testcase d_0430:
        description "chapters/4/script-ch4_3.rpy:463 （辺りをグルリと見渡してみると、　馴染みのクラスメイトを何人か　見つけることができた）"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "（辺りをグルリと見渡してみると、　馴染みのクラスメイトを何人か　見つけることができた）" timeout 60.0
        assert "（辺りをグルリと見渡してみると、　馴染みのクラスメイトを何人か　見つけることができた）"
    testcase d_0431:
        description "chapters/4/script-ch4_3.rpy:466 放課後になっても、平賀くんずっと寝てるんだもん。授業全部寝てたんじゃない？"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "放課後になっても、平賀くんずっと寝てるんだもん。授業全部寝てたんじゃない？" timeout 60.0
        assert "放課後になっても、平賀くんずっと寝てるんだもん。授業全部寝てたんじゃない？"
    testcase d_0432:
        description "chapters/4/script-ch4_3.rpy:469 え、そんなに寝てた？参ったな。"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "え、そんなに寝てた？参ったな。" timeout 60.0
        assert "え、そんなに寝てた？参ったな。"
    testcase d_0433:
        description "chapters/4/script-ch4_3.rpy:472 それに平賀くん、今日の日直でしょ？早く学級日誌を書かないと。"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "それに平賀くん、今日の日直でしょ？早く学級日誌を書かないと。" timeout 60.0
        assert "それに平賀くん、今日の日直でしょ？早く学級日誌を書かないと。"
    testcase d_0434:
        description "chapters/4/script-ch4_3.rpy:475 あれ、そうだっけ？"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "あれ、そうだっけ？" timeout 60.0
        assert "あれ、そうだっけ？"
    testcase d_0435:
        description "chapters/4/script-ch4_3.rpy:481 そうだっけって……、今日は私と日直だったじゃないっ！仕事、ほとんど私がやったんだからね。"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "そうだっけって……、今日は私と日直だったじゃないっ！仕事、ほとんど私がやったんだからね。" timeout 60.0
        assert "そうだっけって……、今日は私と日直だったじゃないっ！仕事、ほとんど私がやったんだからね。"
    testcase d_0436:
        description "chapters/4/script-ch4_3.rpy:484 そうだったんだ……ごめん。なんだかちょっと、調子が悪いみたいで。"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "そうだったんだ……ごめん。なんだかちょっと、調子が悪いみたいで。" timeout 60.0
        assert "そうだったんだ……ごめん。なんだかちょっと、調子が悪いみたいで。"
    testcase d_0437:
        description "chapters/4/script-ch4_3.rpy:490 もう……。ここで見ててあげるから。"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "もう……。ここで見ててあげるから。" timeout 60.0
        assert "もう……。ここで見ててあげるから。"
    testcase d_0438:
        description "chapters/4/script-ch4_3.rpy:493 学級日誌だけはちゃんと書いてもらいますからね。"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "学級日誌だけはちゃんと書いてもらいますからね。" timeout 60.0
        assert "学級日誌だけはちゃんと書いてもらいますからね。"
    testcase d_0439:
        description "chapters/4/script-ch4_3.rpy:496 うー。"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "うー。" timeout 60.0
        assert "うー。"
    testcase d_0440:
        description "chapters/4/script-ch4_3.rpy:499 ほーら、ボサッとしない。平賀くん、早く書いてよっ。一緒に帰れないでしょ？"
        $ qa_reset_state()
        run Jump("ch4_3_241")
        advance until "ほーら、ボサッとしない。平賀くん、早く書いてよっ。一緒に帰れないでしょ？" timeout 60.0
        assert "ほーら、ボサッとしない。平賀くん、早く書いてよっ。一緒に帰れないでしょ？"
    testcase d_0441:
        description "chapters/4/script-ch4_3.rpy:518 なあ、その勢いで学級日誌も頼むっ！"
        $ qa_reset_state()
        run Jump("ch4_3_242")
        advance until "なあ、その勢いで学級日誌も頼むっ！" timeout 60.0
        assert "なあ、その勢いで学級日誌も頼むっ！"
    testcase d_0442:
        description "chapters/4/script-ch4_3.rpy:524 ダメよそんなの。私ばっかり、ずるいじゃないっ！！"
        $ qa_reset_state()
        run Jump("ch4_3_242")
        advance until "ダメよそんなの。私ばっかり、ずるいじゃないっ！！" timeout 60.0
        assert "ダメよそんなの。私ばっかり、ずるいじゃないっ！！"
    testcase d_0443:
        description "chapters/4/script-ch4_3.rpy:538 俺、気分が悪くってさぁ。保健室へ行かせてくれない？"
        $ qa_reset_state()
        run Jump("ch4_3_243")
        advance until "俺、気分が悪くってさぁ。保健室へ行かせてくれない？" timeout 60.0
        assert "俺、気分が悪くってさぁ。保健室へ行かせてくれない？"
    testcase d_0444:
        description "chapters/4/script-ch4_3.rpy:541 うーん、でも寝言が結構楽しそうだったよ。女の子に囲まれてる夢だったみたいだし。"
        $ qa_reset_state()
        run Jump("ch4_3_243")
        advance until "うーん、でも寝言が結構楽しそうだったよ。女の子に囲まれてる夢だったみたいだし。" timeout 60.0
        assert "うーん、でも寝言が結構楽しそうだったよ。女の子に囲まれてる夢だったみたいだし。"
    testcase d_0445:
        description "chapters/4/script-ch4_3.rpy:544 マ……、マジですか！？"
        $ qa_reset_state()
        run Jump("ch4_3_243")
        advance until "マ……、マジですか！？" timeout 60.0
        assert "マ……、マジですか！？"
    testcase d_0446:
        description "chapters/4/script-ch4_3.rpy:547 うん、だから。その申し出は、却下。"
        $ qa_reset_state()
        run Jump("ch4_3_243")
        advance until "うん、だから。その申し出は、却下。" timeout 60.0
        assert "うん、だから。その申し出は、却下。"
    testcase d_0447:
        description "chapters/4/script-ch4_3.rpy:555 今日って何曜日だっけ？もしかして金曜日？"
        $ qa_reset_state()
        run Jump("ch4_3_244")
        advance until "今日って何曜日だっけ？もしかして金曜日？" timeout 60.0
        assert "今日って何曜日だっけ？もしかして金曜日？"
    testcase d_0448:
        description "chapters/4/script-ch4_3.rpy:558 月曜日に決まってるでしょ？もう、平賀くん大丈夫？"
        $ qa_reset_state()
        run Jump("ch4_3_244")
        advance until "月曜日に決まってるでしょ？もう、平賀くん大丈夫？" timeout 60.0
        assert "月曜日に決まってるでしょ？もう、平賀くん大丈夫？"
    testcase d_0449:
        description "chapters/4/script-ch4_3.rpy:568 ………。……。……。"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "………。……。……。" timeout 60.0
        assert "………。……。……。"
    testcase d_0450:
        description "chapters/4/script-ch4_3.rpy:574 ほら、これでいいんだろ？"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "ほら、これでいいんだろ？" timeout 60.0
        assert "ほら、これでいいんだろ？"
    testcase d_0451:
        description "chapters/4/script-ch4_3.rpy:577 どれどれ？うーん、まぁいいんじゃないかな？日誌は全部嘘っぽいけど。"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "どれどれ？うーん、まぁいいんじゃないかな？日誌は全部嘘っぽいけど。" timeout 60.0
        assert "どれどれ？うーん、まぁいいんじゃないかな？日誌は全部嘘っぽいけど。"
    testcase d_0452:
        description "chapters/4/script-ch4_3.rpy:580 そりゃ、一日中寝てましたし。"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "そりゃ、一日中寝てましたし。" timeout 60.0
        assert "そりゃ、一日中寝てましたし。"
    testcase d_0453:
        description "chapters/4/script-ch4_3.rpy:583 明日は気をつけてね。最近、先生に注意されてるんだから。"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "明日は気をつけてね。最近、先生に注意されてるんだから。" timeout 60.0
        assert "明日は気をつけてね。最近、先生に注意されてるんだから。"
    testcase d_0454:
        description "chapters/4/script-ch4_3.rpy:586 はぁい。"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "はぁい。" timeout 60.0
        assert "はぁい。"
    testcase d_0455:
        description "chapters/4/script-ch4_3.rpy:589 そんな平賀くんには、お仕置きしちゃうんだからっ！"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "そんな平賀くんには、お仕置きしちゃうんだからっ！" timeout 60.0
        assert "そんな平賀くんには、お仕置きしちゃうんだからっ！"
    testcase d_0456:
        description "chapters/4/script-ch4_3.rpy:597 お、お仕置きっ！？……って、何？"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "お、お仕置きっ！？……って、何？" timeout 60.0
        assert "お、お仕置きっ！？……って、何？"
    testcase d_0457:
        description "chapters/4/script-ch4_3.rpy:600 だって好きなんでしょ？お仕置き。"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "だって好きなんでしょ？お仕置き。" timeout 60.0
        assert "だって好きなんでしょ？お仕置き。"
    testcase d_0458:
        description "chapters/4/script-ch4_3.rpy:603 平賀くんはいつもお仕置きされて喜んでるってルイズさんに。"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "平賀くんはいつもお仕置きされて喜んでるってルイズさんに。" timeout 60.0
        assert "平賀くんはいつもお仕置きされて喜んでるってルイズさんに。"
    testcase d_0459:
        description "chapters/4/script-ch4_3.rpy:606 ルイズさんって誰？"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "ルイズさんって誰？" timeout 60.0
        assert "ルイズさんって誰？"
    testcase d_0460:
        description "chapters/4/script-ch4_3.rpy:609 え、誰だっけ？"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "え、誰だっけ？" timeout 60.0
        assert "え、誰だっけ？"
    testcase d_0461:
        description "chapters/4/script-ch4_3.rpy:612 い、いや、その光の球ってなんですか？"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "い、いや、その光の球ってなんですか？" timeout 60.0
        assert "い、いや、その光の球ってなんですか？"
    testcase d_0462:
        description "chapters/4/script-ch4_3.rpy:615 えーと、魔法？"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "えーと、魔法？" timeout 60.0
        assert "えーと、魔法？"
    testcase d_0463:
        description "chapters/4/script-ch4_3.rpy:618 ま、魔法？待ってくれ、春奈！！やめるんだぁ！！！"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "ま、魔法？待ってくれ、春奈！！やめるんだぁ！！！" timeout 60.0
        assert "ま、魔法？待ってくれ、春奈！！やめるんだぁ！！！"
    testcase d_0464:
        description "chapters/4/script-ch4_3.rpy:624 問答無用！"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "問答無用！" timeout 60.0
        assert "問答無用！"
    testcase d_0465:
        description "chapters/4/script-ch4_3.rpy:627 うわああああああっ。"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "うわああああああっ。" timeout 60.0
        assert "うわああああああっ。"
    testcase d_0466:
        description "chapters/4/script-ch4_3.rpy:643 サイトっ？どうしたの？寝てたと思ったら、いきなり声を上げて。"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "サイトっ？どうしたの？寝てたと思ったら、いきなり声を上げて。" timeout 60.0
        assert "サイトっ？どうしたの？寝てたと思ったら、いきなり声を上げて。"
    testcase d_0467:
        description "chapters/4/script-ch4_3.rpy:649 ここはどこ？"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "ここはどこ？" timeout 60.0
        assert "ここはどこ？"
    testcase d_0468:
        description "chapters/4/script-ch4_3.rpy:652 まだ、街道よ。それがどうしたの？"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "まだ、街道よ。それがどうしたの？" timeout 60.0
        assert "まだ、街道よ。それがどうしたの？"
    testcase d_0469:
        description "chapters/4/script-ch4_3.rpy:658 サイトさん、汗すごいですよ？どんな悪夢だったんですか？"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "サイトさん、汗すごいですよ？どんな悪夢だったんですか？" timeout 60.0
        assert "サイトさん、汗すごいですよ？どんな悪夢だったんですか？"
    testcase d_0470:
        description "chapters/4/script-ch4_3.rpy:664 い、いやなんでもない……。"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "い、いやなんでもない……。" timeout 60.0
        assert "い、いやなんでもない……。"
    testcase d_0471:
        description "chapters/4/script-ch4_3.rpy:669 （どうして、あんな夢見たんだろう。　それに春奈が魔法？　そんな馬鹿な……）"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "（どうして、あんな夢見たんだろう。　それに春奈が魔法？　そんな馬鹿な……）" timeout 60.0
        assert "（どうして、あんな夢見たんだろう。　それに春奈が魔法？　そんな馬鹿な……）"
    testcase d_0472:
        description "chapters/4/script-ch4_3.rpy:671 （たぶん、いつものルイズのお仕置きと　ごっちゃになっちまったんだろうな）"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "（たぶん、いつものルイズのお仕置きと　ごっちゃになっちまったんだろうな）" timeout 60.0
        assert "（たぶん、いつものルイズのお仕置きと　ごっちゃになっちまったんだろうな）"
    testcase d_0473:
        description "chapters/4/script-ch4_3.rpy:677 ……？"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "……？" timeout 60.0
        assert "……？"
    testcase d_0474:
        description "chapters/4/script-ch4_3.rpy:679 （もう一度寝よう……）"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "（もう一度寝よう……）" timeout 60.0
        assert "（もう一度寝よう……）"
    testcase d_0475:
        description "chapters/4/script-ch4_3.rpy:684 ………。……。……。"
        $ qa_reset_state()
        run Jump("ch4_3_245")
        advance until "………。……。……。" timeout 60.0
        assert "………。……。……。"
    testcase d_0476:
        description "chapters/4/script-ch4_4.rpy:53 ハ、ハルナさん。外、外を見てください。"
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "ハ、ハルナさん。外、外を見てください。" timeout 60.0
        assert "ハ、ハルナさん。外、外を見てください。"
    testcase d_0477:
        description "chapters/4/script-ch4_4.rpy:59 どうしたんですか？シエスタさん。"
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "どうしたんですか？シエスタさん。" timeout 60.0
        assert "どうしたんですか？シエスタさん。"
    testcase d_0478:
        description "chapters/4/script-ch4_4.rpy:65 うわぁ……。すごい景色ですね。ここがその……。"
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "うわぁ……。すごい景色ですね。ここがその……。" timeout 60.0
        assert "うわぁ……。すごい景色ですね。ここがその……。"
    testcase d_0479:
        description "chapters/4/script-ch4_4.rpy:71 そう。王都、トリスタニアよ。"
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "そう。王都、トリスタニアよ。" timeout 60.0
        assert "そう。王都、トリスタニアよ。"
    testcase d_0480:
        description "chapters/4/script-ch4_4.rpy:74 ……あと少しで、王宮に着くのね。"
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "……あと少しで、王宮に着くのね。" timeout 60.0
        assert "……あと少しで、王宮に着くのね。"
    testcase d_0481:
        description "chapters/4/script-ch4_4.rpy:76 （俺達は無事、トリスタニアに　到着した）"
        $ qa_reset_state()
        run Jump("ch4_4")
        advance until "（俺達は無事、トリスタニアに　到着した）" timeout 60.0
        assert "（俺達は無事、トリスタニアに　到着した）"
    testcase d_0482:
        description "chapters/4/script-ch4_4.rpy:99 見渡す限り建物と人であふれてますね。"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "見渡す限り建物と人であふれてますね。" timeout 60.0
        assert "見渡す限り建物と人であふれてますね。"
    testcase d_0483:
        description "chapters/4/script-ch4_4.rpy:105 映画の世界に迷い込んだみたいです。こんなファンタジックな街並みが実在するなんてまるで夢み"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "映画の世界に迷い込んだみたいです。こんなファンタジックな街並みが実在するなんてまるで夢みたいですね。" timeout 60.0
        assert "映画の世界に迷い込んだみたいです。こんなファンタジックな街並みが実在するなんてまるで夢みたいですね。"
    testcase d_0484:
        description "chapters/4/script-ch4_4.rpy:111 まぁ、俺も初めて見たとき、どこのテーマパークかと思ったもんだけどな。"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "まぁ、俺も初めて見たとき、どこのテーマパークかと思ったもんだけどな。" timeout 60.0
        assert "まぁ、俺も初めて見たとき、どこのテーマパークかと思ったもんだけどな。"
    testcase d_0485:
        description "chapters/4/script-ch4_4.rpy:117 テーマパーク？"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "テーマパーク？" timeout 60.0
        assert "テーマパーク？"
    testcase d_0486:
        description "chapters/4/script-ch4_4.rpy:123 うーん。異世界の景色をそれっぽく作ってある公園？かな。"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "うーん。異世界の景色をそれっぽく作ってある公園？かな。" timeout 60.0
        assert "うーん。異世界の景色をそれっぽく作ってある公園？かな。"
    testcase d_0487:
        description "chapters/4/script-ch4_4.rpy:126 はぁ。サイトさんの世界って、何か変わったところですね。"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "はぁ。サイトさんの世界って、何か変わったところですね。" timeout 60.0
        assert "はぁ。サイトさんの世界って、何か変わったところですね。"
    testcase d_0488:
        description "chapters/4/script-ch4_4.rpy:132 ……でも。"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "……でも。" timeout 60.0
        assert "……でも。"
    testcase d_0489:
        description "chapters/4/script-ch4_4.rpy:138 でも？"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "でも？" timeout 60.0
        assert "でも？"
    testcase d_0490:
        description "chapters/4/script-ch4_4.rpy:144 本当に、異世界に来ちゃったんですね。……私って。"
        $ qa_reset_state()
        run Jump("ch4_4_247")
        advance until "本当に、異世界に来ちゃったんですね。……私って。" timeout 60.0
        assert "本当に、異世界に来ちゃったんですね。……私って。"
    testcase d_0491:
        description "chapters/4/script-ch4_4.rpy:164 大丈夫だよ、春奈。俺達がついてるだろう？"
        $ qa_reset_state()
        run Jump("ch4_4_248")
        advance until "大丈夫だよ、春奈。俺達がついてるだろう？" timeout 60.0
        assert "大丈夫だよ、春奈。俺達がついてるだろう？"
    testcase d_0492:
        description "chapters/4/script-ch4_4.rpy:170 もぉ、元気出しなさいよ。みっともないでしょう？"
        $ qa_reset_state()
        run Jump("ch4_4_248")
        advance until "もぉ、元気出しなさいよ。みっともないでしょう？" timeout 60.0
        assert "もぉ、元気出しなさいよ。みっともないでしょう？"
    testcase d_0493:
        description "chapters/4/script-ch4_4.rpy:176 元気出してください、ハルナさんっ！"
        $ qa_reset_state()
        run Jump("ch4_4_248")
        advance until "元気出してください、ハルナさんっ！" timeout 60.0
        assert "元気出してください、ハルナさんっ！"
    testcase d_0494:
        description "chapters/4/script-ch4_4.rpy:182 うん……、ありがとう。"
        $ qa_reset_state()
        run Jump("ch4_4_248")
        advance until "うん……、ありがとう。" timeout 60.0
        assert "うん……、ありがとう。"
    testcase d_0495:
        description "chapters/4/script-ch4_4.rpy:195 大丈夫。俺達が元の世界に帰る方法は、ルイズが探してくれるさ。"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "大丈夫。俺達が元の世界に帰る方法は、ルイズが探してくれるさ。" timeout 60.0
        assert "大丈夫。俺達が元の世界に帰る方法は、ルイズが探してくれるさ。"
    testcase d_0496:
        description "chapters/4/script-ch4_4.rpy:201 わ、私ですか？"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "わ、私ですか？" timeout 60.0
        assert "わ、私ですか？"
    testcase d_0497:
        description "chapters/4/script-ch4_4.rpy:207 探してくれないんですか？"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "探してくれないんですか？" timeout 60.0
        assert "探してくれないんですか？"
    testcase d_0498:
        description "chapters/4/script-ch4_4.rpy:213 んっ……。"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "んっ……。" timeout 60.0
        assert "んっ……。"
    testcase d_0499:
        description "chapters/4/script-ch4_4.rpy:219 さ、探してあげるわよ。ヴァリエール家の力をもってすれば、なんとか見つかるはずよ。"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "さ、探してあげるわよ。ヴァリエール家の力をもってすれば、なんとか見つかるはずよ。" timeout 60.0
        assert "さ、探してあげるわよ。ヴァリエール家の力をもってすれば、なんとか見つかるはずよ。"
    testcase d_0500:
        description "chapters/4/script-ch4_4.rpy:225 良かったな、春奈。"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "良かったな、春奈。" timeout 60.0
        assert "良かったな、春奈。"
    testcase d_0501:
        description "chapters/4/script-ch4_4.rpy:231 はい。"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0502:
        description "chapters/4/script-ch4_4.rpy:237 うー。"
        $ qa_reset_state()
        run Jump("ch4_4_249")
        advance until "うー。" timeout 60.0
        assert "うー。"
    testcase d_0503:
        description "chapters/4/script-ch4_4.rpy:249 大丈夫さ、春奈。いつかきっとなんとかなるよ。"
        $ qa_reset_state()
        run Jump("ch4_4_250")
        advance until "大丈夫さ、春奈。いつかきっとなんとかなるよ。" timeout 60.0
        assert "大丈夫さ、春奈。いつかきっとなんとかなるよ。"
    testcase d_0504:
        description "chapters/4/script-ch4_4.rpy:255 なんとかならなかったら？"
        $ qa_reset_state()
        run Jump("ch4_4_250")
        advance until "なんとかならなかったら？" timeout 60.0
        assert "なんとかならなかったら？"
    testcase d_0505:
        description "chapters/4/script-ch4_4.rpy:261 なんとかなるさ。だって、俺と出会えるくらい幸運なんだろ？きっと帰れる方法もみつかるって。"
        $ qa_reset_state()
        run Jump("ch4_4_250")
        advance until "なんとかなるさ。だって、俺と出会えるくらい幸運なんだろ？きっと帰れる方法もみつかるって。" timeout 60.0
        assert "なんとかなるさ。だって、俺と出会えるくらい幸運なんだろ？きっと帰れる方法もみつかるって。"
    testcase d_0506:
        description "chapters/4/script-ch4_4.rpy:267 うん、そうだね……。"
        $ qa_reset_state()
        run Jump("ch4_4_250")
        advance until "うん、そうだね……。" timeout 60.0
        assert "うん、そうだね……。"
    testcase d_0507:
        description "chapters/4/script-ch4_4.rpy:282 まぁ、とにかく。元の世界に帰れるまでは、この世界で暮らすしかないんだし。"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "まぁ、とにかく。元の世界に帰れるまでは、この世界で暮らすしかないんだし。" timeout 60.0
        assert "まぁ、とにかく。元の世界に帰れるまでは、この世界で暮らすしかないんだし。"
    testcase d_0508:
        description "chapters/4/script-ch4_4.rpy:285 あまり悲観せず、まずはこの世界へ慣れる事だと思うよ。"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "あまり悲観せず、まずはこの世界へ慣れる事だと思うよ。" timeout 60.0
        assert "あまり悲観せず、まずはこの世界へ慣れる事だと思うよ。"
    testcase d_0509:
        description "chapters/4/script-ch4_4.rpy:291 はい……。"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "はい……。" timeout 60.0
        assert "はい……。"
    testcase d_0510:
        description "chapters/4/script-ch4_4.rpy:295 元気出せよ、春奈。"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "元気出せよ、春奈。" timeout 60.0
        assert "元気出せよ、春奈。"
    testcase d_0511:
        description "chapters/4/script-ch4_4.rpy:301 ハルナさんを独りぼっちになんてしませんから。安心してくださいねっ！"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "ハルナさんを独りぼっちになんてしませんから。安心してくださいねっ！" timeout 60.0
        assert "ハルナさんを独りぼっちになんてしませんから。安心してくださいねっ！"
    testcase d_0512:
        description "chapters/4/script-ch4_4.rpy:307 もぉ、せっかく街に出てきたんだから、いろんな所を見て行きなさいよ……。もったいないでしょ"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "もぉ、せっかく街に出てきたんだから、いろんな所を見て行きなさいよ……。もったいないでしょう？" timeout 60.0
        assert "もぉ、せっかく街に出てきたんだから、いろんな所を見て行きなさいよ……。もったいないでしょう？"
    testcase d_0513:
        description "chapters/4/script-ch4_4.rpy:313 はいっ……。みなさん、ありがとうございます。"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "はいっ……。みなさん、ありがとうございます。" timeout 60.0
        assert "はいっ……。みなさん、ありがとうございます。"
    testcase d_0514:
        description "chapters/4/script-ch4_4.rpy:318 （お姫さまとの謁見までにはまだ、　時間があることもあって……）"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "（お姫さまとの謁見までにはまだ、　時間があることもあって……）" timeout 60.0
        assert "（お姫さまとの謁見までにはまだ、　時間があることもあって……）"
    testcase d_0515:
        description "chapters/4/script-ch4_4.rpy:320 （俺達はトリスタニアの街を　散策する事になった）"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "（俺達はトリスタニアの街を　散策する事になった）" timeout 60.0
        assert "（俺達はトリスタニアの街を　散策する事になった）"
    testcase d_0516:
        description "chapters/4/script-ch4_4.rpy:325 （さて、どうするかなぁ？）"
        $ qa_reset_state()
        run Jump("ch4_4_251")
        advance until "（さて、どうするかなぁ？）" timeout 60.0
        assert "（さて、どうするかなぁ？）"
    testcase d_0517:
        description "chapters/4/script-ch4_4.rpy:367 （おっと、春奈がいた。　お店の品を夢中になって眺めてる）"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "（おっと、春奈がいた。　お店の品を夢中になって眺めてる）" timeout 60.0
        assert "（おっと、春奈がいた。　お店の品を夢中になって眺めてる）"
    testcase d_0518:
        description "chapters/4/script-ch4_4.rpy:370 いろいろあるなぁ……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "いろいろあるなぁ……。" timeout 60.0
        assert "いろいろあるなぁ……。"
    testcase d_0519:
        description "chapters/4/script-ch4_4.rpy:376 らっしゃい、お嬢さん。何か用入りで？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "らっしゃい、お嬢さん。何か用入りで？" timeout 60.0
        assert "らっしゃい、お嬢さん。何か用入りで？"
    testcase d_0520:
        description "chapters/4/script-ch4_4.rpy:382 あ、え、ええっと……。あの……そこの赤い果物はなにかなぁって思って。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "あ、え、ええっと……。あの……そこの赤い果物はなにかなぁって思って。" timeout 60.0
        assert "あ、え、ええっと……。あの……そこの赤い果物はなにかなぁって思って。"
    testcase d_0521:
        description "chapters/4/script-ch4_4.rpy:385 嬢ちゃん、こいつは果物じゃないよ。香辛料でさぁ！"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "嬢ちゃん、こいつは果物じゃないよ。香辛料でさぁ！" timeout 60.0
        assert "嬢ちゃん、こいつは果物じゃないよ。香辛料でさぁ！"
    testcase d_0522:
        description "chapters/4/script-ch4_4.rpy:391 え～、これ果物じゃないんですか？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "え～、これ果物じゃないんですか？" timeout 60.0
        assert "え～、これ果物じゃないんですか？"
    testcase d_0523:
        description "chapters/4/script-ch4_4.rpy:394 ばか言っちゃいけませんよ。食べちまったら、耳から煙吹き出すくらい辛い香辛料ですよ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "ばか言っちゃいけませんよ。食べちまったら、耳から煙吹き出すくらい辛い香辛料ですよ。" timeout 60.0
        assert "ばか言っちゃいけませんよ。食べちまったら、耳から煙吹き出すくらい辛い香辛料ですよ。"
    testcase d_0524:
        description "chapters/4/script-ch4_4.rpy:400 そ、そうなんだ……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "そ、そうなんだ……。" timeout 60.0
        assert "そ、そうなんだ……。"
    testcase d_0525:
        description "chapters/4/script-ch4_4.rpy:406 春奈。何を見てたんだい？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "春奈。何を見てたんだい？" timeout 60.0
        assert "春奈。何を見てたんだい？"
    testcase d_0526:
        description "chapters/4/script-ch4_4.rpy:412 ああ、平賀くんっ。これ見て。見たことない食べ物が、いっぱいあるの。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "ああ、平賀くんっ。これ見て。見たことない食べ物が、いっぱいあるの。" timeout 60.0
        assert "ああ、平賀くんっ。これ見て。見たことない食べ物が、いっぱいあるの。"
    testcase d_0527:
        description "chapters/4/script-ch4_4.rpy:415 ふーん。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "ふーん。" timeout 60.0
        assert "ふーん。"
    testcase d_0528:
        description "chapters/4/script-ch4_4.rpy:418 この香辛料を知らないってことは、もしかして、お二人さん、どこか遠くからやって来たのかい？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "この香辛料を知らないってことは、もしかして、お二人さん、どこか遠くからやって来たのかい？" timeout 60.0
        assert "この香辛料を知らないってことは、もしかして、お二人さん、どこか遠くからやって来たのかい？"
    testcase d_0529:
        description "chapters/4/script-ch4_4.rpy:424 あ、あの……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "あ、あの……。" timeout 60.0
        assert "あ、あの……。"
    testcase d_0530:
        description "chapters/4/script-ch4_4.rpy:430 いやー。ちょっと東のほうからだよ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "いやー。ちょっと東のほうからだよ。" timeout 60.0
        assert "いやー。ちょっと東のほうからだよ。"
    testcase d_0531:
        description "chapters/4/script-ch4_4.rpy:433 ほう、そうですかい。そりゃ大変なところから来なすったな。どれ、なんでも聞いておくれ？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "ほう、そうですかい。そりゃ大変なところから来なすったな。どれ、なんでも聞いておくれ？" timeout 60.0
        assert "ほう、そうですかい。そりゃ大変なところから来なすったな。どれ、なんでも聞いておくれ？"
    testcase d_0532:
        description "chapters/4/script-ch4_4.rpy:439 平賀くん、なんかいろいろ面白いね。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "平賀くん、なんかいろいろ面白いね。" timeout 60.0
        assert "平賀くん、なんかいろいろ面白いね。"
    testcase d_0533:
        description "chapters/4/script-ch4_4.rpy:445 野菜を見ることがか？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "野菜を見ることがか？" timeout 60.0
        assert "野菜を見ることがか？"
    testcase d_0534:
        description "chapters/4/script-ch4_4.rpy:448 うん、どんな食べ物なんだろうって想像するだけでも面白いよ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "うん、どんな食べ物なんだろうって想像するだけでも面白いよ。" timeout 60.0
        assert "うん、どんな食べ物なんだろうって想像するだけでも面白いよ。"
    testcase d_0535:
        description "chapters/4/script-ch4_4.rpy:454 それじゃ、何か食べてみる？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "それじゃ、何か食べてみる？" timeout 60.0
        assert "それじゃ、何か食べてみる？"
    testcase d_0536:
        description "chapters/4/script-ch4_4.rpy:460 え、いいの？だって、私お金もってないよ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "え、いいの？だって、私お金もってないよ。" timeout 60.0
        assert "え、いいの？だって、私お金もってないよ。"
    testcase d_0537:
        description "chapters/4/script-ch4_4.rpy:466 俺、実はいくらか持ってるんだ。オジサン、この中でお勧めの果物は？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "俺、実はいくらか持ってるんだ。オジサン、この中でお勧めの果物は？" timeout 60.0
        assert "俺、実はいくらか持ってるんだ。オジサン、この中でお勧めの果物は？"
    testcase d_0538:
        description "chapters/4/script-ch4_4.rpy:472 そうだねぇ。この３つかねぇ……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "そうだねぇ。この３つかねぇ……。" timeout 60.0
        assert "そうだねぇ。この３つかねぇ……。"
    testcase d_0539:
        description "chapters/4/script-ch4_4.rpy:474 （そういうと、オジサンは３つの果物を　取り出した。　どれにしよう）"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_4")
        advance until "（そういうと、オジサンは３つの果物を　取り出した。　どれにしよう）" timeout 60.0
        assert "（そういうと、オジサンは３つの果物を　取り出した。　どれにしよう）"
    testcase d_0540:
        description "chapters/4/script-ch4_4.rpy:494 オジサン、この赤い果物を貰うね。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "オジサン、この赤い果物を貰うね。" timeout 60.0
        assert "オジサン、この赤い果物を貰うね。"
    testcase d_0541:
        description "chapters/4/script-ch4_4.rpy:498 はい、これね。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "はい、これね。" timeout 60.0
        assert "はい、これね。"
    testcase d_0542:
        description "chapters/4/script-ch4_4.rpy:502 平賀くんありがとう。じゃ、食べてみようか。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "平賀くんありがとう。じゃ、食べてみようか。" timeout 60.0
        assert "平賀くんありがとう。じゃ、食べてみようか。"
    testcase d_0543:
        description "chapters/4/script-ch4_4.rpy:504 （どんな味なんだろう……）"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "（どんな味なんだろう……）" timeout 60.0
        assert "（どんな味なんだろう……）"
    testcase d_0544:
        description "chapters/4/script-ch4_4.rpy:510 あれ、これすっぱいよ。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "あれ、これすっぱいよ。" timeout 60.0
        assert "あれ、これすっぱいよ。"
    testcase d_0545:
        description "chapters/4/script-ch4_4.rpy:516 うわ、本当だ。想像してたのとぜんぜん違う。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "うわ、本当だ。想像してたのとぜんぜん違う。" timeout 60.0
        assert "うわ、本当だ。想像してたのとぜんぜん違う。"
    testcase d_0546:
        description "chapters/4/script-ch4_4.rpy:522 うん、不思議だねぇ……。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1368")
        advance until "うん、不思議だねぇ……。" timeout 60.0
        assert "うん、不思議だねぇ……。"
    testcase d_0547:
        description "chapters/4/script-ch4_4.rpy:532 オジサン、この緑の果物を貰うね。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "オジサン、この緑の果物を貰うね。" timeout 60.0
        assert "オジサン、この緑の果物を貰うね。"
    testcase d_0548:
        description "chapters/4/script-ch4_4.rpy:536 はい、これね。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "はい、これね。" timeout 60.0
        assert "はい、これね。"
    testcase d_0549:
        description "chapters/4/script-ch4_4.rpy:540 平賀くんありがとう。じゃ、食べてみようか。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "平賀くんありがとう。じゃ、食べてみようか。" timeout 60.0
        assert "平賀くんありがとう。じゃ、食べてみようか。"
    testcase d_0550:
        description "chapters/4/script-ch4_4.rpy:542 （どんな味なんだろう……）"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "（どんな味なんだろう……）" timeout 60.0
        assert "（どんな味なんだろう……）"
    testcase d_0551:
        description "chapters/4/script-ch4_4.rpy:548 あれ、これ甘いよ。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "あれ、これ甘いよ。" timeout 60.0
        assert "あれ、これ甘いよ。"
    testcase d_0552:
        description "chapters/4/script-ch4_4.rpy:554 うわ、本当だ。想像してたのとぜんぜん違う。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "うわ、本当だ。想像してたのとぜんぜん違う。" timeout 60.0
        assert "うわ、本当だ。想像してたのとぜんぜん違う。"
    testcase d_0553:
        description "chapters/4/script-ch4_4.rpy:560 うん、不思議だねぇ……。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1369")
        advance until "うん、不思議だねぇ……。" timeout 60.0
        assert "うん、不思議だねぇ……。"
    testcase d_0554:
        description "chapters/4/script-ch4_4.rpy:570 オジサン、この黄色の果物を貰うね。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "オジサン、この黄色の果物を貰うね。" timeout 60.0
        assert "オジサン、この黄色の果物を貰うね。"
    testcase d_0555:
        description "chapters/4/script-ch4_4.rpy:574 はい、これね。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "はい、これね。" timeout 60.0
        assert "はい、これね。"
    testcase d_0556:
        description "chapters/4/script-ch4_4.rpy:578 平賀くんありがとう。じゃ、食べてみようか。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "平賀くんありがとう。じゃ、食べてみようか。" timeout 60.0
        assert "平賀くんありがとう。じゃ、食べてみようか。"
    testcase d_0557:
        description "chapters/4/script-ch4_4.rpy:580 （どんな味なんだろう……）"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "（どんな味なんだろう……）" timeout 60.0
        assert "（どんな味なんだろう……）"
    testcase d_0558:
        description "chapters/4/script-ch4_4.rpy:586 あれ、なんか、中身がゼリー状になってる。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "あれ、なんか、中身がゼリー状になってる。" timeout 60.0
        assert "あれ、なんか、中身がゼリー状になってる。"
    testcase d_0559:
        description "chapters/4/script-ch4_4.rpy:592 うわ、本当だ。想像してたのとぜんぜん違う。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "うわ、本当だ。想像してたのとぜんぜん違う。" timeout 60.0
        assert "うわ、本当だ。想像してたのとぜんぜん違う。"
    testcase d_0560:
        description "chapters/4/script-ch4_4.rpy:598 うん、不思議だねぇ……。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1370")
        advance until "うん、不思議だねぇ……。" timeout 60.0
        assert "うん、不思議だねぇ……。"
    testcase d_0561:
        description "chapters/4/script-ch4_4.rpy:609 でもでも、これはこれでおいしいかも。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "でもでも、これはこれでおいしいかも。" timeout 60.0
        assert "でもでも、これはこれでおいしいかも。"
    testcase d_0562:
        description "chapters/4/script-ch4_4.rpy:615 そう？"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "そう？" timeout 60.0
        assert "そう？"
    testcase d_0563:
        description "chapters/4/script-ch4_4.rpy:621 はい。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0564:
        description "chapters/4/script-ch4_4.rpy:627 なら良かった。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "なら良かった。" timeout 60.0
        assert "なら良かった。"
    testcase d_0565:
        description "chapters/4/script-ch4_4.rpy:633 ありがとう、平賀くん！"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "ありがとう、平賀くん！" timeout 60.0
        assert "ありがとう、平賀くん！"
    testcase d_0566:
        description "chapters/4/script-ch4_4.rpy:636 ところで、ずいぶん仲が良いみたいだけど、お二人さんは夫婦なのかい？"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "ところで、ずいぶん仲が良いみたいだけど、お二人さんは夫婦なのかい？" timeout 60.0
        assert "ところで、ずいぶん仲が良いみたいだけど、お二人さんは夫婦なのかい？"
    testcase d_0567:
        description "chapters/4/script-ch4_4.rpy:642 ええっ！？い、いや、そんなことはまったく！！"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "ええっ！？い、いや、そんなことはまったく！！" timeout 60.0
        assert "ええっ！？い、いや、そんなことはまったく！！"
    testcase d_0568:
        description "chapters/4/script-ch4_4.rpy:648 もぉ、オジサンったらっ！！"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "もぉ、オジサンったらっ！！" timeout 60.0
        assert "もぉ、オジサンったらっ！！"
    testcase d_0569:
        description "chapters/4/script-ch4_4.rpy:651 はっはっはっ……。若いもんはいいねぇ、まったく！"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "はっはっはっ……。若いもんはいいねぇ、まったく！" timeout 60.0
        assert "はっはっはっ……。若いもんはいいねぇ、まったく！"
    testcase d_0570:
        description "chapters/4/script-ch4_4.rpy:657 ははははは……。"
        $ qa_reset_state()
        run Jump("ch4_4_haruna_1371")
        advance until "ははははは……。" timeout 60.0
        assert "ははははは……。"
    testcase d_0571:
        description "chapters/4/script-ch4_4.rpy:671 （ルイズがいた……と思ったら、　なにやら熱心に店のウインドウを　覗いてるみたいだな）"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "（ルイズがいた……と思ったら、　なにやら熱心に店のウインドウを　覗いてるみたいだな）" timeout 60.0
        assert "（ルイズがいた……と思ったら、　なにやら熱心に店のウインドウを　覗いてるみたいだな）"
    testcase d_0572:
        description "chapters/4/script-ch4_4.rpy:677 じー。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "じー。" timeout 60.0
        assert "じー。"
    testcase d_0573:
        description "chapters/4/script-ch4_4.rpy:682 （何を真剣に見てるんだ？　こっそりと確かめてやろうっと）"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "（何を真剣に見てるんだ？　こっそりと確かめてやろうっと）" timeout 60.0
        assert "（何を真剣に見てるんだ？　こっそりと確かめてやろうっと）"
    testcase d_0574:
        description "chapters/4/script-ch4_4.rpy:685 じー。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "じー。" timeout 60.0
        assert "じー。"
    testcase d_0575:
        description "chapters/4/script-ch4_4.rpy:687 （店……、自体は普通の店だな。　ウインドウには液体の入ったビンが　飾られてる）"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "（店……、自体は普通の店だな。　ウインドウには液体の入ったビンが　飾られてる）" timeout 60.0
        assert "（店……、自体は普通の店だな。　ウインドウには液体の入ったビンが　飾られてる）"
    testcase d_0576:
        description "chapters/4/script-ch4_4.rpy:689 （うーん。　何の液体なんだろう……）"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "（うーん。　何の液体なんだろう……）" timeout 60.0
        assert "（うーん。　何の液体なんだろう……）"
    testcase d_0577:
        description "chapters/4/script-ch4_4.rpy:691 （あのサイズから考えると、　香辛料とか調味料ではなく、　間違いなく薬……だよな）"
        $ qa_reset_state()
        run Jump("date_louise_ch4_4")
        advance until "（あのサイズから考えると、　香辛料とか調味料ではなく、　間違いなく薬……だよな）" timeout 60.0
        assert "（あのサイズから考えると、　香辛料とか調味料ではなく、　間違いなく薬……だよな）"
    testcase d_0578:
        description "chapters/4/script-ch4_4.rpy:708 （惚れ薬？　いやいや、待て。　誰に使うんだっつーの）"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1373")
        advance until "（惚れ薬？　いやいや、待て。　誰に使うんだっつーの）" timeout 60.0
        assert "（惚れ薬？　いやいや、待て。　誰に使うんだっつーの）"
    testcase d_0579:
        description "chapters/4/script-ch4_4.rpy:710 （え、もしかして、俺？　そんなはずないじゃないですか？　しっかりしろよ、俺）"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1373")
        advance until "（え、もしかして、俺？　そんなはずないじゃないですか？　しっかりしろよ、俺）" timeout 60.0
        assert "（え、もしかして、俺？　そんなはずないじゃないですか？　しっかりしろよ、俺）"
    testcase d_0580:
        description "chapters/4/script-ch4_4.rpy:717 （風邪薬？　ルイズって今、病気だったっけ？）"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1374")
        advance until "（風邪薬？　ルイズって今、病気だったっけ？）" timeout 60.0
        assert "（風邪薬？　ルイズって今、病気だったっけ？）"
    testcase d_0581:
        description "chapters/4/script-ch4_4.rpy:719 （もしかして、病気なんだけど　重要な任務を背負ってるんで、　黙ってますって状態？）"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1374")
        advance until "（もしかして、病気なんだけど　重要な任務を背負ってるんで、　黙ってますって状態？）" timeout 60.0
        assert "（もしかして、病気なんだけど　重要な任務を背負ってるんで、　黙ってますって状態？）"
    testcase d_0582:
        description "chapters/4/script-ch4_4.rpy:721 （うわぁ、それってやばいって。　ルイズしっかりしろ！）"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1374")
        advance until "（うわぁ、それってやばいって。　ルイズしっかりしろ！）" timeout 60.0
        assert "（うわぁ、それってやばいって。　ルイズしっかりしろ！）"
    testcase d_0583:
        description "chapters/4/script-ch4_4.rpy:728 （ノドの薬？　そんなにノド痛んでたっけ？）"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1375")
        advance until "（ノドの薬？　そんなにノド痛んでたっけ？）" timeout 60.0
        assert "（ノドの薬？　そんなにノド痛んでたっけ？）"
    testcase d_0584:
        description "chapters/4/script-ch4_4.rpy:730 （毎日、俺に怒ってばっかりだもんなぁ。　もしかしたら、ノドが痛んでるかも）"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1375")
        advance until "（毎日、俺に怒ってばっかりだもんなぁ。　もしかしたら、ノドが痛んでるかも）" timeout 60.0
        assert "（毎日、俺に怒ってばっかりだもんなぁ。　もしかしたら、ノドが痛んでるかも）"
    testcase d_0585:
        description "chapters/4/script-ch4_4.rpy:732 （そう考えたら、なんか罪の意識に　苛まれて来た……）"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1375")
        advance until "（そう考えたら、なんか罪の意識に　苛まれて来た……）" timeout 60.0
        assert "（そう考えたら、なんか罪の意識に　苛まれて来た……）"
    testcase d_0586:
        description "chapters/4/script-ch4_4.rpy:743 ……サイト。"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "……サイト。" timeout 60.0
        assert "……サイト。"
    testcase d_0587:
        description "chapters/4/script-ch4_4.rpy:745 なあ、ルイズ……。"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "なあ、ルイズ……。" timeout 60.0
        assert "なあ、ルイズ……。"
    testcase d_0588:
        description "chapters/4/script-ch4_4.rpy:751 サイト！"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "サイト！" timeout 60.0
        assert "サイト！"
    testcase d_0589:
        description "chapters/4/script-ch4_4.rpy:757 は、はいいぃぃ！！な、何だよ、いきなり大声上げて。びっくりするじゃねーか。"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "は、はいいぃぃ！！な、何だよ、いきなり大声上げて。びっくりするじゃねーか。" timeout 60.0
        assert "は、はいいぃぃ！！な、何だよ、いきなり大声上げて。びっくりするじゃねーか。"
    testcase d_0590:
        description "chapters/4/script-ch4_4.rpy:763 びっくりしたのはこっちよ。なんで、人の後ろでブツブツつぶやいてるわけ？"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "びっくりしたのはこっちよ。なんで、人の後ろでブツブツつぶやいてるわけ？" timeout 60.0
        assert "びっくりしたのはこっちよ。なんで、人の後ろでブツブツつぶやいてるわけ？"
    testcase d_0591:
        description "chapters/4/script-ch4_4.rpy:769 サイト、そういう趣味でもあるの？"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "サイト、そういう趣味でもあるの？" timeout 60.0
        assert "サイト、そういう趣味でもあるの？"
    testcase d_0592:
        description "chapters/4/script-ch4_4.rpy:775 い、いや……。ルイズがそこの薬をじっと見てたから、何の薬だろうなぁって思って。"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "い、いや……。ルイズがそこの薬をじっと見てたから、何の薬だろうなぁって思って。" timeout 60.0
        assert "い、いや……。ルイズがそこの薬をじっと見てたから、何の薬だろうなぁって思って。"
    testcase d_0593:
        description "chapters/4/script-ch4_4.rpy:781 く、薬？な、なんだっていいじゃない！"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "く、薬？な、なんだっていいじゃない！" timeout 60.0
        assert "く、薬？な、なんだっていいじゃない！"
    testcase d_0594:
        description "chapters/4/script-ch4_4.rpy:787 いや、気になるじゃねーか。ルイズが何をほしがってるのか。"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "いや、気になるじゃねーか。ルイズが何をほしがってるのか。" timeout 60.0
        assert "いや、気になるじゃねーか。ルイズが何をほしがってるのか。"
    testcase d_0595:
        description "chapters/4/script-ch4_4.rpy:793 ほしがってないって。全然、いらない。"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "ほしがってないって。全然、いらない。" timeout 60.0
        assert "ほしがってないって。全然、いらない。"
    testcase d_0596:
        description "chapters/4/script-ch4_4.rpy:799 ……なんか、世も末って感じだな。"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "……なんか、世も末って感じだな。" timeout 60.0
        assert "……なんか、世も末って感じだな。"
    testcase d_0597:
        description "chapters/4/script-ch4_4.rpy:805 な……！"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0598:
        description "chapters/4/script-ch4_4.rpy:811 いや、そのビンの文字が見えたんだが……。ふぅ……。そんなことしたって全然無駄。"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "いや、そのビンの文字が見えたんだが……。ふぅ……。そんなことしたって全然無駄。" timeout 60.0
        assert "いや、そのビンの文字が見えたんだが……。ふぅ……。そんなことしたって全然無駄。"
    testcase d_0599:
        description "chapters/4/script-ch4_4.rpy:817 なっ！"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "なっ！" timeout 60.0
        assert "なっ！"
    testcase d_0600:
        description "chapters/4/script-ch4_4.rpy:823 おい、デルフ。お前、何の薬か分かるのか？"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "おい、デルフ。お前、何の薬か分かるのか？" timeout 60.0
        assert "おい、デルフ。お前、何の薬か分かるのか？"
    testcase d_0601:
        description "chapters/4/script-ch4_4.rpy:829 デルフリンガー……。"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "デルフリンガー……。" timeout 60.0
        assert "デルフリンガー……。"
    testcase d_0602:
        description "chapters/4/script-ch4_4.rpy:835 な……！"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0603:
        description "chapters/4/script-ch4_4.rpy:842 どんな罰がお好み？鉄の塊になるのがいい？それとも、海の底がいいかしら？"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "どんな罰がお好み？鉄の塊になるのがいい？それとも、海の底がいいかしら？" timeout 60.0
        assert "どんな罰がお好み？鉄の塊になるのがいい？それとも、海の底がいいかしら？"
    testcase d_0604:
        description "chapters/4/script-ch4_4.rpy:848 あ、お、俺っちはなんにも見てないし、なんにも知らないぜ。すまんな、相棒。"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "あ、お、俺っちはなんにも見てないし、なんにも知らないぜ。すまんな、相棒。" timeout 60.0
        assert "あ、お、俺っちはなんにも見てないし、なんにも知らないぜ。すまんな、相棒。"
    testcase d_0605:
        description "chapters/4/script-ch4_4.rpy:854 そう、それでいいのよ。"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "そう、それでいいのよ。" timeout 60.0
        assert "そう、それでいいのよ。"
    testcase d_0606:
        description "chapters/4/script-ch4_4.rpy:860 まったく、変なやつらだなぁ。知ってたり、知らなかったり……。結局何の薬なんだろう。"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "まったく、変なやつらだなぁ。知ってたり、知らなかったり……。結局何の薬なんだろう。" timeout 60.0
        assert "まったく、変なやつらだなぁ。知ってたり、知らなかったり……。結局何の薬なんだろう。"
    testcase d_0607:
        description "chapters/4/script-ch4_4.rpy:866 サイトは知らなくてもいいの！"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "サイトは知らなくてもいいの！" timeout 60.0
        assert "サイトは知らなくてもいいの！"
    testcase d_0608:
        description "chapters/4/script-ch4_4.rpy:872 （まさか、胸を大きくする薬なんて、　相棒には教えられねぇぜ）"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "（まさか、胸を大きくする薬なんて、　相棒には教えられねぇぜ）" timeout 60.0
        assert "（まさか、胸を大きくする薬なんて、　相棒には教えられねぇぜ）"
    testcase d_0609:
        description "chapters/4/script-ch4_4.rpy:878 何か言った！？"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "何か言った！？" timeout 60.0
        assert "何か言った！？"
    testcase d_0610:
        description "chapters/4/script-ch4_4.rpy:884 いえいえ、なんでもねーっす。"
        $ qa_reset_state()
        run Jump("ch4_4_louise_1376")
        advance until "いえいえ、なんでもねーっす。" timeout 60.0
        assert "いえいえ、なんでもねーっす。"
    testcase d_0611:
        description "chapters/4/script-ch4_4.rpy:900 あっ……サイトさんっ！！"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "あっ……サイトさんっ！！" timeout 60.0
        assert "あっ……サイトさんっ！！"
    testcase d_0612:
        description "chapters/4/script-ch4_4.rpy:909 あれ、シエスタ。よく分かったね。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "あれ、シエスタ。よく分かったね。" timeout 60.0
        assert "あれ、シエスタ。よく分かったね。"
    testcase d_0613:
        description "chapters/4/script-ch4_4.rpy:915 簡単ですよ。サイトさんの服って、すごく目立ちますからね。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "簡単ですよ。サイトさんの服って、すごく目立ちますからね。" timeout 60.0
        assert "簡単ですよ。サイトさんの服って、すごく目立ちますからね。"
    testcase d_0614:
        description "chapters/4/script-ch4_4.rpy:921 ああ……なるほど。確かに、こんな格好したヤツなんて、俺だけだもんな。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "ああ……なるほど。確かに、こんな格好したヤツなんて、俺だけだもんな。" timeout 60.0
        assert "ああ……なるほど。確かに、こんな格好したヤツなんて、俺だけだもんな。"
    testcase d_0615:
        description "chapters/4/script-ch4_4.rpy:927 そうなんです！わたし、どこにいても、サイトさんをすぐに見つけられる自信があります。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "そうなんです！わたし、どこにいても、サイトさんをすぐに見つけられる自信があります。" timeout 60.0
        assert "そうなんです！わたし、どこにいても、サイトさんをすぐに見つけられる自信があります。"
    testcase d_0616:
        description "chapters/4/script-ch4_4.rpy:933 （そ、そうなのか？）"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "（そ、そうなのか？）" timeout 60.0
        assert "（そ、そうなのか？）"
    testcase d_0617:
        description "chapters/4/script-ch4_4.rpy:939 サイトさん。実はわたし、トリスタニアに来たのは初めてじゃないんですよ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "サイトさん。実はわたし、トリスタニアに来たのは初めてじゃないんですよ。" timeout 60.0
        assert "サイトさん。実はわたし、トリスタニアに来たのは初めてじゃないんですよ。"
    testcase d_0618:
        description "chapters/4/script-ch4_4.rpy:945 え、本当？"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "え、本当？" timeout 60.0
        assert "え、本当？"
    testcase d_0619:
        description "chapters/4/script-ch4_4.rpy:949 ええ、実は叔父がトリスタニアで酒場を経営していまして、何度か、そちらにお邪魔したことがあ"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "ええ、実は叔父がトリスタニアで酒場を経営していまして、何度か、そちらにお邪魔したことがあるんで。" timeout 60.0
        assert "ええ、実は叔父がトリスタニアで酒場を経営していまして、何度か、そちらにお邪魔したことがあるんで。"
    testcase d_0620:
        description "chapters/4/script-ch4_4.rpy:952 ふーん。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "ふーん。" timeout 60.0
        assert "ふーん。"
    testcase d_0621:
        description "chapters/4/script-ch4_4.rpy:958 機会があったら、行ってみたいのですが、ちょっと今回は時間がなさそうですね。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "機会があったら、行ってみたいのですが、ちょっと今回は時間がなさそうですね。" timeout 60.0
        assert "機会があったら、行ってみたいのですが、ちょっと今回は時間がなさそうですね。"
    testcase d_0622:
        description "chapters/4/script-ch4_4.rpy:964 ごめんな。結構大変なときに来てもらって。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "ごめんな。結構大変なときに来てもらって。" timeout 60.0
        assert "ごめんな。結構大変なときに来てもらって。"
    testcase d_0623:
        description "chapters/4/script-ch4_4.rpy:970 いいえ。わたしが勝手についてきたんです。それはかまいません。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "いいえ。わたしが勝手についてきたんです。それはかまいません。" timeout 60.0
        assert "いいえ。わたしが勝手についてきたんです。それはかまいません。"
    testcase d_0624:
        description "chapters/4/script-ch4_4.rpy:976 それより、サイトさん、このトリスタニアはいかがですか？"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_4")
        advance until "それより、サイトさん、このトリスタニアはいかがですか？" timeout 60.0
        assert "それより、サイトさん、このトリスタニアはいかがですか？"
    testcase d_0625:
        description "chapters/4/script-ch4_4.rpy:996 大きい街だなーって素直に思う。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "大きい街だなーって素直に思う。" timeout 60.0
        assert "大きい街だなーって素直に思う。"
    testcase d_0626:
        description "chapters/4/script-ch4_4.rpy:1002 そうですよね。わたし、初めてトリスタニアに来たとき、迷子になってしまいました。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "そうですよね。わたし、初めてトリスタニアに来たとき、迷子になってしまいました。" timeout 60.0
        assert "そうですよね。わたし、初めてトリスタニアに来たとき、迷子になってしまいました。"
    testcase d_0627:
        description "chapters/4/script-ch4_4.rpy:1005 今でこそ、ある程度は迷わずに歩くことができますが、それまでは大変でした。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "今でこそ、ある程度は迷わずに歩くことができますが、それまでは大変でした。" timeout 60.0
        assert "今でこそ、ある程度は迷わずに歩くことができますが、それまでは大変でした。"
    testcase d_0628:
        description "chapters/4/script-ch4_4.rpy:1011 うわ、シエスタで迷子になるんなら、あまり遠くまで行かないほうがいいな。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "うわ、シエスタで迷子になるんなら、あまり遠くまで行かないほうがいいな。" timeout 60.0
        assert "うわ、シエスタで迷子になるんなら、あまり遠くまで行かないほうがいいな。"
    testcase d_0629:
        description "chapters/4/script-ch4_4.rpy:1017 大丈夫です。サイトさんなら、いつでもわたしが見つけて差し上げますから。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1378")
        advance until "大丈夫です。サイトさんなら、いつでもわたしが見つけて差し上げますから。" timeout 60.0
        assert "大丈夫です。サイトさんなら、いつでもわたしが見つけて差し上げますから。"
    testcase d_0630:
        description "chapters/4/script-ch4_4.rpy:1030 思ったより小さい街だね。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1379")
        advance until "思ったより小さい街だね。" timeout 60.0
        assert "思ったより小さい街だね。"
    testcase d_0631:
        description "chapters/4/script-ch4_4.rpy:1036 そうですか？ハルケギニアでは三番目か四番目くらいに大きい街だと聞いていますが。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1379")
        advance until "そうですか？ハルケギニアでは三番目か四番目くらいに大きい街だと聞いていますが。" timeout 60.0
        assert "そうですか？ハルケギニアでは三番目か四番目くらいに大きい街だと聞いていますが。"
    testcase d_0632:
        description "chapters/4/script-ch4_4.rpy:1042 あ、いや、俺の世界の街だと、もっとすごいって意味で。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1379")
        advance until "あ、いや、俺の世界の街だと、もっとすごいって意味で。" timeout 60.0
        assert "あ、いや、俺の世界の街だと、もっとすごいって意味で。"
    testcase d_0633:
        description "chapters/4/script-ch4_4.rpy:1048 そうなんですか……。わたしなんて、トリスタニアより大きい街すら想像できません。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1379")
        advance until "そうなんですか……。わたしなんて、トリスタニアより大きい街すら想像できません。" timeout 60.0
        assert "そうなんですか……。わたしなんて、トリスタニアより大きい街すら想像できません。"
    testcase d_0634:
        description "chapters/4/script-ch4_4.rpy:1061 逆にシエスタはどう思う？"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1380")
        advance until "逆にシエスタはどう思う？" timeout 60.0
        assert "逆にシエスタはどう思う？"
    testcase d_0635:
        description "chapters/4/script-ch4_4.rpy:1067 わたし……ですか？そうですね……。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1380")
        advance until "わたし……ですか？そうですね……。" timeout 60.0
        assert "わたし……ですか？そうですね……。"
    testcase d_0636:
        description "chapters/4/script-ch4_4.rpy:1073 活気があって、にぎやかで、わたしは好き、ですよ。なんだかこっちが楽しくなってきますよね。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1380")
        advance until "活気があって、にぎやかで、わたしは好き、ですよ。なんだかこっちが楽しくなってきますよね。" timeout 60.0
        assert "活気があって、にぎやかで、わたしは好き、ですよ。なんだかこっちが楽しくなってきますよね。"
    testcase d_0637:
        description "chapters/4/script-ch4_4.rpy:1079 うん、そうだね。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1380")
        advance until "うん、そうだね。" timeout 60.0
        assert "うん、そうだね。"
    testcase d_0638:
        description "chapters/4/script-ch4_4.rpy:1090 そうそう。ここらへんにおいしい果物を売っている場所があるんですよ。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1381")
        advance until "そうそう。ここらへんにおいしい果物を売っている場所があるんですよ。" timeout 60.0
        assert "そうそう。ここらへんにおいしい果物を売っている場所があるんですよ。"
    testcase d_0639:
        description "chapters/4/script-ch4_4.rpy:1096 サイトさんも一緒にどうですか？"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1381")
        advance until "サイトさんも一緒にどうですか？" timeout 60.0
        assert "サイトさんも一緒にどうですか？"
    testcase d_0640:
        description "chapters/4/script-ch4_4.rpy:1102 あ、それいいね。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1381")
        advance until "あ、それいいね。" timeout 60.0
        assert "あ、それいいね。"
    testcase d_0641:
        description "chapters/4/script-ch4_4.rpy:1108 それじゃ、一緒に行きましょう。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1381")
        advance until "それじゃ、一緒に行きましょう。" timeout 60.0
        assert "それじゃ、一緒に行きましょう。"
    testcase d_0642:
        description "chapters/4/script-ch4_4.rpy:1114 はい。"
        $ qa_reset_state()
        run Jump("ch4_4_siesta_1381")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0643:
        description "chapters/4/script-ch4_4.rpy:1129 （ここには誰もいないみたいだな）"
        $ qa_reset_state()
        run Jump("date_street_ch4_4")
        advance until "（ここには誰もいないみたいだな）" timeout 60.0
        assert "（ここには誰もいないみたいだな）"
    testcase d_0644:
        description "chapters/4/script-ch4_4.rpy:1134 （まぁ、何をするわけでもないし、　とりあえず、移動しますか）"
        $ qa_reset_state()
        run Jump("date_street_ch4_4")
        advance until "（まぁ、何をするわけでもないし、　とりあえず、移動しますか）" timeout 60.0
        assert "（まぁ、何をするわけでもないし、　とりあえず、移動しますか）"
    testcase d_0645:
        description "chapters/4/script-ch4_5.rpy:41 （集合時間になったので、　俺達はお姫さまの待つ宮殿へと　足を踏み入れた）"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "（集合時間になったので、　俺達はお姫さまの待つ宮殿へと　足を踏み入れた）" timeout 60.0
        assert "（集合時間になったので、　俺達はお姫さまの待つ宮殿へと　足を踏み入れた）"
    testcase d_0646:
        description "chapters/4/script-ch4_5.rpy:46 お姫さま、元気にしてるかなぁ～。ルイズ、こうして会うのも、なんか久しぶりだよなぁ。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "お姫さま、元気にしてるかなぁ～。ルイズ、こうして会うのも、なんか久しぶりだよなぁ。" timeout 60.0
        assert "お姫さま、元気にしてるかなぁ～。ルイズ、こうして会うのも、なんか久しぶりだよなぁ。"
    testcase d_0647:
        description "chapters/4/script-ch4_5.rpy:48 （考えてみればそうだ。　戦争が終わった時に会ったのが最後か……）"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "（考えてみればそうだ。　戦争が終わった時に会ったのが最後か……）" timeout 60.0
        assert "（考えてみればそうだ。　戦争が終わった時に会ったのが最後か……）"
    testcase d_0648:
        description "chapters/4/script-ch4_5.rpy:50 （結局、元の世界に戻る方法ってやつが　本当だったのかどうか、試すことが　できなかったわけ"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "（結局、元の世界に戻る方法ってやつが　本当だったのかどうか、試すことが　できなかったわけだけど）" timeout 60.0
        assert "（結局、元の世界に戻る方法ってやつが　本当だったのかどうか、試すことが　できなかったわけだけど）"
    testcase d_0649:
        description "chapters/4/script-ch4_5.rpy:52 （まぁ、他の方法もいつかは見つかるよな）"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "（まぁ、他の方法もいつかは見つかるよな）" timeout 60.0
        assert "（まぁ、他の方法もいつかは見つかるよな）"
    testcase d_0650:
        description "chapters/4/script-ch4_5.rpy:57 ちょっとサイトっ、静かにしなさいよ。それに姫さまって気安く呼ぶんじゃないの！"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "ちょっとサイトっ、静かにしなさいよ。それに姫さまって気安く呼ぶんじゃないの！" timeout 60.0
        assert "ちょっとサイトっ、静かにしなさいよ。それに姫さまって気安く呼ぶんじゃないの！"
    testcase d_0651:
        description "chapters/4/script-ch4_5.rpy:62 お姫さまとは、もう知り合いみたいなもんじゃないか。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "お姫さまとは、もう知り合いみたいなもんじゃないか。" timeout 60.0
        assert "お姫さまとは、もう知り合いみたいなもんじゃないか。"
    testcase d_0652:
        description "chapters/4/script-ch4_5.rpy:67 バカっ、あんたすっごく失礼よっ！姫さまは今や、一国を支える女王陛下なのよ？"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "バカっ、あんたすっごく失礼よっ！姫さまは今や、一国を支える女王陛下なのよ？" timeout 60.0
        assert "バカっ、あんたすっごく失礼よっ！姫さまは今や、一国を支える女王陛下なのよ？"
    testcase d_0653:
        description "chapters/4/script-ch4_5.rpy:72 わたしの使い魔だからといっても、ほかの人から見ればサイトは平民なんだから。もっと態度を慎"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "わたしの使い魔だからといっても、ほかの人から見ればサイトは平民なんだから。もっと態度を慎みなさいっ！" timeout 60.0
        assert "わたしの使い魔だからといっても、ほかの人から見ればサイトは平民なんだから。もっと態度を慎みなさいっ！"
    testcase d_0654:
        description "chapters/4/script-ch4_5.rpy:77 でないと、女王を侮辱した罪で大変なことになるわよ？"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "でないと、女王を侮辱した罪で大変なことになるわよ？" timeout 60.0
        assert "でないと、女王を侮辱した罪で大変なことになるわよ？"
    testcase d_0655:
        description "chapters/4/script-ch4_5.rpy:82 ああ、分かってるって。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "ああ、分かってるって。" timeout 60.0
        assert "ああ、分かってるって。"
    testcase d_0656:
        description "chapters/4/script-ch4_5.rpy:92 ああっ、久しぶりねっ！ルイズ・フランソワーズ。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "ああっ、久しぶりねっ！ルイズ・フランソワーズ。" timeout 60.0
        assert "ああっ、久しぶりねっ！ルイズ・フランソワーズ。"
    testcase d_0657:
        description "chapters/4/script-ch4_5.rpy:99 女王陛下にはご機嫌うるわしゅう。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "女王陛下にはご機嫌うるわしゅう。" timeout 60.0
        assert "女王陛下にはご機嫌うるわしゅう。"
    testcase d_0658:
        description "chapters/4/script-ch4_5.rpy:102 ルイズ。あなたも、相変わらず元気そうですね。顔をあげてください。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "ルイズ。あなたも、相変わらず元気そうですね。顔をあげてください。" timeout 60.0
        assert "ルイズ。あなたも、相変わらず元気そうですね。顔をあげてください。"
    testcase d_0659:
        description "chapters/4/script-ch4_5.rpy:105 それに、ここでは堅苦しいことはやめて。昔のように気軽に呼びかけてくれないかしら？"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "それに、ここでは堅苦しいことはやめて。昔のように気軽に呼びかけてくれないかしら？" timeout 60.0
        assert "それに、ここでは堅苦しいことはやめて。昔のように気軽に呼びかけてくれないかしら？"
    testcase d_0660:
        description "chapters/4/script-ch4_5.rpy:111 はい……。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "はい……。" timeout 60.0
        assert "はい……。"
    testcase d_0661:
        description "chapters/4/script-ch4_5.rpy:114 そちらの使い魔さんも、変わらないようですね？"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "そちらの使い魔さんも、変わらないようですね？" timeout 60.0
        assert "そちらの使い魔さんも、変わらないようですね？"
    testcase d_0662:
        description "chapters/4/script-ch4_5.rpy:122 あっ……はい。またお会いすることができて、光栄です。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "あっ……はい。またお会いすることができて、光栄です。" timeout 60.0
        assert "あっ……はい。またお会いすることができて、光栄です。"
    testcase d_0663:
        description "chapters/4/script-ch4_5.rpy:127 それと、そちらの女性は？"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "それと、そちらの女性は？" timeout 60.0
        assert "それと、そちらの女性は？"
    testcase d_0664:
        description "chapters/4/script-ch4_5.rpy:132 はい、わたくし。魔法学院で給仕を務めております、シエスタと申します。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "はい、わたくし。魔法学院で給仕を務めております、シエスタと申します。" timeout 60.0
        assert "はい、わたくし。魔法学院で給仕を務めております、シエスタと申します。"
    testcase d_0665:
        description "chapters/4/script-ch4_5.rpy:137 あ、あの……。今回はわたしの給仕としてこの城へと連れてきています。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "あ、あの……。今回はわたしの給仕としてこの城へと連れてきています。" timeout 60.0
        assert "あ、あの……。今回はわたしの給仕としてこの城へと連れてきています。"
    testcase d_0666:
        description "chapters/4/script-ch4_5.rpy:142 シエスタさんとおっしゃるのね、どうぞよろしく。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "シエスタさんとおっしゃるのね、どうぞよろしく。" timeout 60.0
        assert "シエスタさんとおっしゃるのね、どうぞよろしく。"
    testcase d_0667:
        description "chapters/4/script-ch4_5.rpy:147 それと、もうひとかたの彼女は……。あまりこの辺では見かけない顔立ちのようですけど？"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "それと、もうひとかたの彼女は……。あまりこの辺では見かけない顔立ちのようですけど？" timeout 60.0
        assert "それと、もうひとかたの彼女は……。あまりこの辺では見かけない顔立ちのようですけど？"
    testcase d_0668:
        description "chapters/4/script-ch4_5.rpy:152 あ、あのっ、彼女は……。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "あ、あのっ、彼女は……。" timeout 60.0
        assert "あ、あのっ、彼女は……。"
    testcase d_0669:
        description "chapters/4/script-ch4_5.rpy:157 あのっ……。初めてお目にかかります。わたくし、高凪　春奈と申します。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "あのっ……。初めてお目にかかります。わたくし、高凪　春奈と申します。" timeout 60.0
        assert "あのっ……。初めてお目にかかります。わたくし、高凪　春奈と申します。"
    testcase d_0670:
        description "chapters/4/script-ch4_5.rpy:162 タカナギハルナさんとおっしゃるのですね。学院長から報告のあった、異世界から来られた方なの"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "タカナギハルナさんとおっしゃるのですね。学院長から報告のあった、異世界から来られた方なのかしら？" timeout 60.0
        assert "タカナギハルナさんとおっしゃるのですね。学院長から報告のあった、異世界から来られた方なのかしら？"
    testcase d_0671:
        description "chapters/4/script-ch4_5.rpy:167 その事については、これよりわたしがすべてをお話しいたします。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "その事については、これよりわたしがすべてをお話しいたします。" timeout 60.0
        assert "その事については、これよりわたしがすべてをお話しいたします。"
    testcase d_0672:
        description "chapters/4/script-ch4_5.rpy:170 姫さま。どうか落ち着いて耳をお傾けください。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "姫さま。どうか落ち着いて耳をお傾けください。" timeout 60.0
        assert "姫さま。どうか落ち着いて耳をお傾けください。"
    testcase d_0673:
        description "chapters/4/script-ch4_5.rpy:175 分かりました、ルイズ。あなたの告白を、素直に受けとめましょう。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "分かりました、ルイズ。あなたの告白を、素直に受けとめましょう。" timeout 60.0
        assert "分かりました、ルイズ。あなたの告白を、素直に受けとめましょう。"
    testcase d_0674:
        description "chapters/4/script-ch4_5.rpy:180 ………。……。……。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "………。……。……。" timeout 60.0
        assert "………。……。……。"
    testcase d_0675:
        description "chapters/4/script-ch4_5.rpy:186 なるほど、大体のことは分かりました。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "なるほど、大体のことは分かりました。" timeout 60.0
        assert "なるほど、大体のことは分かりました。"
    testcase d_0676:
        description "chapters/4/script-ch4_5.rpy:189 学院長のおっしゃるとおり、タカナギハルナは使い魔としては召喚されておらず……、"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "学院長のおっしゃるとおり、タカナギハルナは使い魔としては召喚されておらず……、" timeout 60.0
        assert "学院長のおっしゃるとおり、タカナギハルナは使い魔としては召喚されておらず……、"
    testcase d_0677:
        description "chapters/4/script-ch4_5.rpy:192 その理由は未だ分かってないというのですね。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "その理由は未だ分かってないというのですね。" timeout 60.0
        assert "その理由は未だ分かってないというのですね。"
    testcase d_0678:
        description "chapters/4/script-ch4_5.rpy:195 はい。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0679:
        description "chapters/4/script-ch4_5.rpy:200 分かりました。タカナギハルナの身柄は、引き続きこのルイズ・フランソワーズに一任します。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "分かりました。タカナギハルナの身柄は、引き続きこのルイズ・フランソワーズに一任します。" timeout 60.0
        assert "分かりました。タカナギハルナの身柄は、引き続きこのルイズ・フランソワーズに一任します。"
    testcase d_0680:
        description "chapters/4/script-ch4_5.rpy:205 ただし、事情が事情ですので、異世界から来たことを公にすることは禁じます。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "ただし、事情が事情ですので、異世界から来たことを公にすることは禁じます。" timeout 60.0
        assert "ただし、事情が事情ですので、異世界から来たことを公にすることは禁じます。"
    testcase d_0681:
        description "chapters/4/script-ch4_5.rpy:210 よからぬ陰謀を抱く人達に利用されるかもしれませんから。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "よからぬ陰謀を抱く人達に利用されるかもしれませんから。" timeout 60.0
        assert "よからぬ陰謀を抱く人達に利用されるかもしれませんから。"
    testcase d_0682:
        description "chapters/4/script-ch4_5.rpy:215 姫さまにご理解を頂けましたことを、深く感謝いたします。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "姫さまにご理解を頂けましたことを、深く感謝いたします。" timeout 60.0
        assert "姫さまにご理解を頂けましたことを、深く感謝いたします。"
    testcase d_0683:
        description "chapters/4/script-ch4_5.rpy:220 女王様、ありがとうございます。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "女王様、ありがとうございます。" timeout 60.0
        assert "女王様、ありがとうございます。"
    testcase d_0684:
        description "chapters/4/script-ch4_5.rpy:225 ハルナさん。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "ハルナさん。" timeout 60.0
        assert "ハルナさん。"
    testcase d_0685:
        description "chapters/4/script-ch4_5.rpy:228 はい。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0686:
        description "chapters/4/script-ch4_5.rpy:233 いきなり異世界での生活。大変かもしれませんが、頑張ってください。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "いきなり異世界での生活。大変かもしれませんが、頑張ってください。" timeout 60.0
        assert "いきなり異世界での生活。大変かもしれませんが、頑張ってください。"
    testcase d_0687:
        description "chapters/4/script-ch4_5.rpy:238 この使い魔さん同様、いつか帰れる日が来るはずです。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "この使い魔さん同様、いつか帰れる日が来るはずです。" timeout 60.0
        assert "この使い魔さん同様、いつか帰れる日が来るはずです。"
    testcase d_0688:
        description "chapters/4/script-ch4_5.rpy:248 良かったですね。これで無事解決でしょうか？"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "良かったですね。これで無事解決でしょうか？" timeout 60.0
        assert "良かったですね。これで無事解決でしょうか？"
    testcase d_0689:
        description "chapters/4/script-ch4_5.rpy:263 ところで、ルイズのことをこうしてわざわざ呼び出したのには、別の理由があります。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "ところで、ルイズのことをこうしてわざわざ呼び出したのには、別の理由があります。" timeout 60.0
        assert "ところで、ルイズのことをこうしてわざわざ呼び出したのには、別の理由があります。"
    testcase d_0690:
        description "chapters/4/script-ch4_5.rpy:268 えっ……。そうなのですかっ！？"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "えっ……。そうなのですかっ！？" timeout 60.0
        assert "えっ……。そうなのですかっ！？"
    testcase d_0691:
        description "chapters/4/script-ch4_5.rpy:273 わたしはてっきり、ハルナの事で呼ばれたのかとばかり……。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "わたしはてっきり、ハルナの事で呼ばれたのかとばかり……。" timeout 60.0
        assert "わたしはてっきり、ハルナの事で呼ばれたのかとばかり……。"
    testcase d_0692:
        description "chapters/4/script-ch4_5.rpy:278 いいえ。ハルナさんのことは今日初めて知りました。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "いいえ。ハルナさんのことは今日初めて知りました。" timeout 60.0
        assert "いいえ。ハルナさんのことは今日初めて知りました。"
    testcase d_0693:
        description "chapters/4/script-ch4_5.rpy:283 これからお話しすることは、ある意味、深刻な問題です。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "これからお話しすることは、ある意味、深刻な問題です。" timeout 60.0
        assert "これからお話しすることは、ある意味、深刻な問題です。"
    testcase d_0694:
        description "chapters/4/script-ch4_5.rpy:288 その深刻な問題って何ですか？"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "その深刻な問題って何ですか？" timeout 60.0
        assert "その深刻な問題って何ですか？"
    testcase d_0695:
        description "chapters/4/script-ch4_5.rpy:293 もぉ、サイトったらっ！！気安く話しかけちゃ駄目って言ったばっかりでしょ？"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "もぉ、サイトったらっ！！気安く話しかけちゃ駄目って言ったばっかりでしょ？" timeout 60.0
        assert "もぉ、サイトったらっ！！気安く話しかけちゃ駄目って言ったばっかりでしょ？"
    testcase d_0696:
        description "chapters/4/script-ch4_5.rpy:296 すみません女王陛下。使い魔の不始末はこのルイズが……。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "すみません女王陛下。使い魔の不始末はこのルイズが……。" timeout 60.0
        assert "すみません女王陛下。使い魔の不始末はこのルイズが……。"
    testcase d_0697:
        description "chapters/4/script-ch4_5.rpy:301 ルイズ、いいのです。では、お話しましょう。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "ルイズ、いいのです。では、お話しましょう。" timeout 60.0
        assert "ルイズ、いいのです。では、お話しましょう。"
    testcase d_0698:
        description "chapters/4/script-ch4_5.rpy:304 ハルナさん、シエスタさん。すみませんが、席をはずしてくださいませんか？"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "ハルナさん、シエスタさん。すみませんが、席をはずしてくださいませんか？" timeout 60.0
        assert "ハルナさん、シエスタさん。すみませんが、席をはずしてくださいませんか？"
    testcase d_0699:
        description "chapters/4/script-ch4_5.rpy:309 はい、分かりました。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "はい、分かりました。" timeout 60.0
        assert "はい、分かりました。"
    testcase d_0700:
        description "chapters/4/script-ch4_5.rpy:314 それでは、失礼いたします。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "それでは、失礼いたします。" timeout 60.0
        assert "それでは、失礼いたします。"
    testcase d_0701:
        description "chapters/4/script-ch4_5.rpy:317 （春奈はちょっと不安そうだったけど、　２人は深く礼をすると、　臣下に連れられて謁見の間を"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "（春奈はちょっと不安そうだったけど、　２人は深く礼をすると、　臣下に連れられて謁見の間を去っていった）" timeout 60.0
        assert "（春奈はちょっと不安そうだったけど、　２人は深く礼をすると、　臣下に連れられて謁見の間を去っていった）"
    testcase d_0702:
        description "chapters/4/script-ch4_5.rpy:327 では、本題に入ります。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "では、本題に入ります。" timeout 60.0
        assert "では、本題に入ります。"
    testcase d_0703:
        description "chapters/4/script-ch4_5.rpy:332 ここ最近、「爆弾使い」と呼ばれる人物が暗躍をしているという話。ルイズや使い魔さんなら、も"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "ここ最近、「爆弾使い」と呼ばれる人物が暗躍をしているという話。ルイズや使い魔さんなら、もうご存じかしら？" timeout 60.0
        assert "ここ最近、「爆弾使い」と呼ばれる人物が暗躍をしているという話。ルイズや使い魔さんなら、もうご存じかしら？"
    testcase d_0704:
        description "chapters/4/script-ch4_5.rpy:338 はい、それなら先日も魔法学院が、爆弾使いと思わしき人物の被害にあいました。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "はい、それなら先日も魔法学院が、爆弾使いと思わしき人物の被害にあいました。" timeout 60.0
        assert "はい、それなら先日も魔法学院が、爆弾使いと思わしき人物の被害にあいました。"
    testcase d_0705:
        description "chapters/4/script-ch4_5.rpy:344 そうですか……。ルイズは、その人物が誰かを見たのですか？"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "そうですか……。ルイズは、その人物が誰かを見たのですか？" timeout 60.0
        assert "そうですか……。ルイズは、その人物が誰かを見たのですか？"
    testcase d_0706:
        description "chapters/4/script-ch4_5.rpy:349 はい……。けれども顔を見ることはできませんでした。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "はい……。けれども顔を見ることはできませんでした。" timeout 60.0
        assert "はい……。けれども顔を見ることはできませんでした。"
    testcase d_0707:
        description "chapters/4/script-ch4_5.rpy:354 それは残念です。我々としても容疑者を割り出すべく、調査を行いました。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "それは残念です。我々としても容疑者を割り出すべく、調査を行いました。" timeout 60.0
        assert "それは残念です。我々としても容疑者を割り出すべく、調査を行いました。"
    testcase d_0708:
        description "chapters/4/script-ch4_5.rpy:359 その結果、犯人の特徴とその被害の発生している地域から、可能性のある人物を割り出す事ができ"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "その結果、犯人の特徴とその被害の発生している地域から、可能性のある人物を割り出す事ができたのです。" timeout 60.0
        assert "その結果、犯人の特徴とその被害の発生している地域から、可能性のある人物を割り出す事ができたのです。"
    testcase d_0709:
        description "chapters/4/script-ch4_5.rpy:364 なんだ、そいつは話が早いや。その犯人を俺達で捜し出して、連れてくればいいってことだな、お"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "なんだ、そいつは話が早いや。その犯人を俺達で捜し出して、連れてくればいいってことだな、お姫さまっ？" timeout 60.0
        assert "なんだ、そいつは話が早いや。その犯人を俺達で捜し出して、連れてくればいいってことだな、お姫さまっ？"
    testcase d_0710:
        description "chapters/4/script-ch4_5.rpy:369 こら、勝手に話をまとめるんじゃないわよっ！"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "こら、勝手に話をまとめるんじゃないわよっ！" timeout 60.0
        assert "こら、勝手に話をまとめるんじゃないわよっ！"
    testcase d_0711:
        description "chapters/4/script-ch4_5.rpy:374 そうですね。大筋は使い魔さんの言うとおりなのですが。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "そうですね。大筋は使い魔さんの言うとおりなのですが。" timeout 60.0
        assert "そうですね。大筋は使い魔さんの言うとおりなのですが。"
    testcase d_0712:
        description "chapters/4/script-ch4_5.rpy:379 犯人の特徴は、比較的小柄ですばしっこく、頭からローブをすっぽりかぶっていたという事です。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "犯人の特徴は、比較的小柄ですばしっこく、頭からローブをすっぽりかぶっていたという事です。" timeout 60.0
        assert "犯人の特徴は、比較的小柄ですばしっこく、頭からローブをすっぽりかぶっていたという事です。"
    testcase d_0713:
        description "chapters/4/script-ch4_5.rpy:384 そこで諜報部は、犯人は小柄な少年と見ているようなのです。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "そこで諜報部は、犯人は小柄な少年と見ているようなのです。" timeout 60.0
        assert "そこで諜報部は、犯人は小柄な少年と見ているようなのです。"
    testcase d_0714:
        description "chapters/4/script-ch4_5.rpy:389 少年……ですか？"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "少年……ですか？" timeout 60.0
        assert "少年……ですか？"
    testcase d_0715:
        description "chapters/4/script-ch4_5.rpy:394 これはわたくしの勝手な考えなのですが。その犯人の容姿からみて、もしかすると女性なのではな"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "これはわたくしの勝手な考えなのですが。その犯人の容姿からみて、もしかすると女性なのではないかとも考えています。" timeout 60.0
        assert "これはわたくしの勝手な考えなのですが。その犯人の容姿からみて、もしかすると女性なのではないかとも考えています。"
    testcase d_0716:
        description "chapters/4/script-ch4_5.rpy:399 そこで、犯人の容姿を女性に照らし合わせて浮かび上がった人物がいたのです。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "そこで、犯人の容姿を女性に照らし合わせて浮かび上がった人物がいたのです。" timeout 60.0
        assert "そこで、犯人の容姿を女性に照らし合わせて浮かび上がった人物がいたのです。"
    testcase d_0717:
        description "chapters/4/script-ch4_5.rpy:404 ふんふん。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "ふんふん。" timeout 60.0
        assert "ふんふん。"
    testcase d_0718:
        description "chapters/4/script-ch4_5.rpy:409 犯人を特定するための特徴は２つあります。ひとつは「爆発」。そして、女性だとすると「胸のな"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "犯人を特定するための特徴は２つあります。ひとつは「爆発」。そして、女性だとすると「胸のない少女」。" timeout 60.0
        assert "犯人を特定するための特徴は２つあります。ひとつは「爆発」。そして、女性だとすると「胸のない少女」。"
    testcase d_0719:
        description "chapters/4/script-ch4_5.rpy:419 い、いえ。まだ、ルイズとは一言も……。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "い、いえ。まだ、ルイズとは一言も……。" timeout 60.0
        assert "い、いえ。まだ、ルイズとは一言も……。"
    testcase d_0720:
        description "chapters/4/script-ch4_5.rpy:424 あっはははははははははっ……！！そいつは確かに、ルイズの他には考えられないな。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "あっはははははははははっ……！！そいつは確かに、ルイズの他には考えられないな。" timeout 60.0
        assert "あっはははははははははっ……！！そいつは確かに、ルイズの他には考えられないな。"
    testcase d_0721:
        description "chapters/4/script-ch4_5.rpy:429 ごごごご主人様の事を、犯人呼ばわりするだなんて、なんて不謹慎な犬なのかしらっ！"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "ごごごご主人様の事を、犯人呼ばわりするだなんて、なんて不謹慎な犬なのかしらっ！" timeout 60.0
        assert "ごごごご主人様の事を、犯人呼ばわりするだなんて、なんて不謹慎な犬なのかしらっ！"
    testcase d_0722:
        description "chapters/4/script-ch4_5.rpy:434 い、いや、ルイズ。ちょっと落ち着け。もう少し考えてみようぜ。"
        $ qa_reset_state()
        run Jump("ch4_5")
        advance until "い、いや、ルイズ。ちょっと落ち着け。もう少し考えてみようぜ。" timeout 60.0
        assert "い、いや、ルイズ。ちょっと落ち着け。もう少し考えてみようぜ。"
    testcase d_0723:
        description "chapters/4/script-ch4_5.rpy:451 ルイズは犯人じゃありません。"
        $ qa_reset_state()
        run Jump("ch4_5_257")
        advance until "ルイズは犯人じゃありません。" timeout 60.0
        assert "ルイズは犯人じゃありません。"
    testcase d_0724:
        description "chapters/4/script-ch4_5.rpy:456 爆弾使いが学院に現れた時、ルイズと一緒にいました。ルイズにはアリバイがあります。"
        $ qa_reset_state()
        run Jump("ch4_5_257")
        advance until "爆弾使いが学院に現れた時、ルイズと一緒にいました。ルイズにはアリバイがあります。" timeout 60.0
        assert "爆弾使いが学院に現れた時、ルイズと一緒にいました。ルイズにはアリバイがあります。"
    testcase d_0725:
        description "chapters/4/script-ch4_5.rpy:465 なるほど。それは重要な証言ですね。"
        $ qa_reset_state()
        run Jump("ch4_5_257")
        advance until "なるほど。それは重要な証言ですね。" timeout 60.0
        assert "なるほど。それは重要な証言ですね。"
    testcase d_0726:
        description "chapters/4/script-ch4_5.rpy:478 爆弾使いはルイズですね。まちがいありません。"
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "爆弾使いはルイズですね。まちがいありません。" timeout 60.0
        assert "爆弾使いはルイズですね。まちがいありません。"
    testcase d_0727:
        description "chapters/4/script-ch4_5.rpy:483 なんですって？使い魔さん、冗談はここだけにしてください。"
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "なんですって？使い魔さん、冗談はここだけにしてください。" timeout 60.0
        assert "なんですって？使い魔さん、冗談はここだけにしてください。"
    testcase d_0728:
        description "chapters/4/script-ch4_5.rpy:491 爆発に胸。この条件がそろってるのは、トリスタニアを探してもルイズしかいません。"
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "爆発に胸。この条件がそろってるのは、トリスタニアを探してもルイズしかいません。" timeout 60.0
        assert "爆発に胸。この条件がそろってるのは、トリスタニアを探してもルイズしかいません。"
    testcase d_0729:
        description "chapters/4/script-ch4_5.rpy:499 う、うぉ……。まじに入れてきたな。"
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "う、うぉ……。まじに入れてきたな。" timeout 60.0
        assert "う、うぉ……。まじに入れてきたな。"
    testcase d_0730:
        description "chapters/4/script-ch4_5.rpy:504 ば、ば、バカなことを言うのも大概にしなさい。女王陛下の御前よ。"
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "ば、ば、バカなことを言うのも大概にしなさい。女王陛下の御前よ。" timeout 60.0
        assert "ば、ば、バカなことを言うのも大概にしなさい。女王陛下の御前よ。"
    testcase d_0731:
        description "chapters/4/script-ch4_5.rpy:513 ルイズ、落ち着いて。わたくしは信じているわ。"
        $ qa_reset_state()
        run Jump("ch4_5_258")
        advance until "ルイズ、落ち着いて。わたくしは信じているわ。" timeout 60.0
        assert "ルイズ、落ち着いて。わたくしは信じているわ。"
    testcase d_0732:
        description "chapters/4/script-ch4_5.rpy:524 他に情報はないんですか？これだけでは、ルイズのことなのか、他の人のことなのか分かりません"
        $ qa_reset_state()
        run Jump("ch4_5_259")
        advance until "他に情報はないんですか？これだけでは、ルイズのことなのか、他の人のことなのか分かりませんよ。" timeout 60.0
        assert "他に情報はないんですか？これだけでは、ルイズのことなのか、他の人のことなのか分かりませんよ。"
    testcase d_0733:
        description "chapters/4/script-ch4_5.rpy:529 わたしじゃないわよ。"
        $ qa_reset_state()
        run Jump("ch4_5_259")
        advance until "わたしじゃないわよ。" timeout 60.0
        assert "わたしじゃないわよ。"
    testcase d_0734:
        description "chapters/4/script-ch4_5.rpy:539 まさにそうですね。使い魔さんのおっしゃるとおりです。"
        $ qa_reset_state()
        run Jump("ch4_5_259")
        advance until "まさにそうですね。使い魔さんのおっしゃるとおりです。" timeout 60.0
        assert "まさにそうですね。使い魔さんのおっしゃるとおりです。"
    testcase d_0735:
        description "chapters/4/script-ch4_5.rpy:550 ルイズ、そして使い魔さん。２人に、爆弾使いの調査、確保をお願いしたいと思います。"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "ルイズ、そして使い魔さん。２人に、爆弾使いの調査、確保をお願いしたいと思います。" timeout 60.0
        assert "ルイズ、そして使い魔さん。２人に、爆弾使いの調査、確保をお願いしたいと思います。"
    testcase d_0736:
        description "chapters/4/script-ch4_5.rpy:555 お願いだなんて、とんでもありません。"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "お願いだなんて、とんでもありません。" timeout 60.0
        assert "お願いだなんて、とんでもありません。"
    testcase d_0737:
        description "chapters/4/script-ch4_5.rpy:560 ラ・ヴァリエール公爵家が三女、ルイズ・フランソワーズが、貴族の名にかけて爆弾使いを姫さま"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "ラ・ヴァリエール公爵家が三女、ルイズ・フランソワーズが、貴族の名にかけて爆弾使いを姫さまの御前に連れてまいります。" timeout 60.0
        assert "ラ・ヴァリエール公爵家が三女、ルイズ・フランソワーズが、貴族の名にかけて爆弾使いを姫さまの御前に連れてまいります。"
    testcase d_0738:
        description "chapters/4/script-ch4_5.rpy:565 本当でしたらこんな危険な事を、友人であるルイズなどには頼みたくないのですが。"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "本当でしたらこんな危険な事を、友人であるルイズなどには頼みたくないのですが。" timeout 60.0
        assert "本当でしたらこんな危険な事を、友人であるルイズなどには頼みたくないのですが。"
    testcase d_0739:
        description "chapters/4/script-ch4_5.rpy:570 もったいないお言葉です。必ず、姫さまのご期待にお応えいたします。"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "もったいないお言葉です。必ず、姫さまのご期待にお応えいたします。" timeout 60.0
        assert "もったいないお言葉です。必ず、姫さまのご期待にお応えいたします。"
    testcase d_0740:
        description "chapters/4/script-ch4_5.rpy:575 お姫さまは、俺達の吉報を楽しみに待っていてください。"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "お姫さまは、俺達の吉報を楽しみに待っていてください。" timeout 60.0
        assert "お姫さまは、俺達の吉報を楽しみに待っていてください。"
    testcase d_0741:
        description "chapters/4/script-ch4_5.rpy:580 まぁ、頼もしいですわ。ルイズと使い魔さんの働き、信じていますよ。"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "まぁ、頼もしいですわ。ルイズと使い魔さんの働き、信じていますよ。" timeout 60.0
        assert "まぁ、頼もしいですわ。ルイズと使い魔さんの働き、信じていますよ。"
    testcase d_0742:
        description "chapters/4/script-ch4_5.rpy:591 んぅ……！！"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "んぅ……！！" timeout 60.0
        assert "んぅ……！！"
    testcase d_0743:
        description "chapters/4/script-ch4_5.rpy:596 きゃあっ！！"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "きゃあっ！！" timeout 60.0
        assert "きゃあっ！！"
    testcase d_0744:
        description "chapters/4/script-ch4_5.rpy:601 いいっ！？"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "いいっ！？" timeout 60.0
        assert "いいっ！？"
    testcase d_0745:
        description "chapters/4/script-ch4_5.rpy:603 （突然、激しい爆発音が聞こえてきた）"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "（突然、激しい爆発音が聞こえてきた）" timeout 60.0
        assert "（突然、激しい爆発音が聞こえてきた）"
    testcase d_0746:
        description "chapters/4/script-ch4_5.rpy:606 噂をすれば影がさす……とは、この事か！"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "噂をすれば影がさす……とは、この事か！" timeout 60.0
        assert "噂をすれば影がさす……とは、この事か！"
    testcase d_0747:
        description "chapters/4/script-ch4_5.rpy:611 ふふっ、上等じゃない。行くわよ、サイトっ！！姫さまは、安全なところに逃げてくださいっ！！"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "ふふっ、上等じゃない。行くわよ、サイトっ！！姫さまは、安全なところに逃げてくださいっ！！" timeout 60.0
        assert "ふふっ、上等じゃない。行くわよ、サイトっ！！姫さまは、安全なところに逃げてくださいっ！！"
    testcase d_0748:
        description "chapters/4/script-ch4_5.rpy:621 ……っ！？"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "……っ！？" timeout 60.0
        assert "……っ！？"
    testcase d_0749:
        description "chapters/4/script-ch4_5.rpy:626 ルイズ。無理だけはしないと約束してね。"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "ルイズ。無理だけはしないと約束してね。" timeout 60.0
        assert "ルイズ。無理だけはしないと約束してね。"
    testcase d_0750:
        description "chapters/4/script-ch4_5.rpy:631 もちろんですとも。さあ、早く奥へっ！！"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "もちろんですとも。さあ、早く奥へっ！！" timeout 60.0
        assert "もちろんですとも。さあ、早く奥へっ！！"
    testcase d_0751:
        description "chapters/4/script-ch4_5.rpy:636 デルフ、ここからは俺達の出番だ。"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "デルフ、ここからは俺達の出番だ。" timeout 60.0
        assert "デルフ、ここからは俺達の出番だ。"
    testcase d_0752:
        description "chapters/4/script-ch4_5.rpy:642 ノって来たな、相棒っ！油断するんじゃねぇぜ？"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "ノって来たな、相棒っ！油断するんじゃねぇぜ？" timeout 60.0
        assert "ノって来たな、相棒っ！油断するんじゃねぇぜ？"
    testcase d_0753:
        description "chapters/4/script-ch4_5.rpy:647 ルイズっ、こっちだっ！"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "ルイズっ、こっちだっ！" timeout 60.0
        assert "ルイズっ、こっちだっ！"
    testcase d_0754:
        description "chapters/4/script-ch4_5.rpy:652 ちょ……。ちょっと、待ちなさいよ！"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "ちょ……。ちょっと、待ちなさいよ！" timeout 60.0
        assert "ちょ……。ちょっと、待ちなさいよ！"
    testcase d_0755:
        description "chapters/4/script-ch4_5.rpy:657 くっ……爆弾使いのヤツ、今に見てなさい。絶対に捕まえてやるんだからっ！！"
        $ qa_reset_state()
        run Jump("ch4_5_260")
        advance until "くっ……爆弾使いのヤツ、今に見てなさい。絶対に捕まえてやるんだからっ！！" timeout 60.0
        assert "くっ……爆弾使いのヤツ、今に見てなさい。絶対に捕まえてやるんだからっ！！"
    testcase d_0756:
        description "chapters/4/script-ch4_6.rpy:56 くそっ……。　どこにいるんだ？　どこにもいねぇぞ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "くそっ……。　どこにいるんだ？　どこにもいねぇぞ。" timeout 60.0
        assert "くそっ……。　どこにいるんだ？　どこにもいねぇぞ。"
    testcase d_0757:
        description "chapters/4/script-ch4_6.rpy:62 とりあえず、爆発があったところへ　行ってみるしかねぇなぁ？"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "とりあえず、爆発があったところへ　行ってみるしかねぇなぁ？" timeout 60.0
        assert "とりあえず、爆発があったところへ　行ってみるしかねぇなぁ？"
    testcase d_0758:
        description "chapters/4/script-ch4_6.rpy:69 ……サイト、そっちじゃないってばっ！　勝手に変な方向に突っ走らないでよっ！　はあっ、はあ"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "……サイト、そっちじゃないってばっ！　勝手に変な方向に突っ走らないでよっ！　はあっ、はあっ……。" timeout 60.0
        assert "……サイト、そっちじゃないってばっ！　勝手に変な方向に突っ走らないでよっ！　はあっ、はあっ……。"
    testcase d_0759:
        description "chapters/4/script-ch4_6.rpy:74 こっちの方に走り去ったと思ったんだけどなぁ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "こっちの方に走り去ったと思ったんだけどなぁ。" timeout 60.0
        assert "こっちの方に走り去ったと思ったんだけどなぁ。"
    testcase d_0760:
        description "chapters/4/script-ch4_6.rpy:79 ははははっ……。　まったく、君達の仕事熱心さには　頭がさがるよ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ははははっ……。　まったく、君達の仕事熱心さには　頭がさがるよ。" timeout 60.0
        assert "ははははっ……。　まったく、君達の仕事熱心さには　頭がさがるよ。"
    testcase d_0761:
        description "chapters/4/script-ch4_6.rpy:84 相棒、屋根の上にいるぜ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "相棒、屋根の上にいるぜ。" timeout 60.0
        assert "相棒、屋根の上にいるぜ。"
    testcase d_0762:
        description "chapters/4/script-ch4_6.rpy:98 何！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "何！" timeout 60.0
        assert "何！"
    testcase d_0763:
        description "chapters/4/script-ch4_6.rpy:101 いたわっ！！　アイツのお陰で、わたしはぁ！！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "いたわっ！！　アイツのお陰で、わたしはぁ！！" timeout 60.0
        assert "いたわっ！！　アイツのお陰で、わたしはぁ！！"
    testcase d_0764:
        description "chapters/4/script-ch4_6.rpy:104 気をつけな、お二人さん。　ヤツは見かけに反してかなりの手練れだ。　オンナ子供となめてかか"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "気をつけな、お二人さん。　ヤツは見かけに反してかなりの手練れだ。　オンナ子供となめてかかっちゃ、命がない。" timeout 60.0
        assert "気をつけな、お二人さん。　ヤツは見かけに反してかなりの手練れだ。　オンナ子供となめてかかっちゃ、命がない。"
    testcase d_0765:
        description "chapters/4/script-ch4_6.rpy:107 ああ、それはなんとなく分かる。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ああ、それはなんとなく分かる。" timeout 60.0
        assert "ああ、それはなんとなく分かる。"
    testcase d_0766:
        description "chapters/4/script-ch4_6.rpy:110 も……もちろんよっ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "も……もちろんよっ。" timeout 60.0
        assert "も……もちろんよっ。"
    testcase d_0767:
        description "chapters/4/script-ch4_6.rpy:126 ……怖いか、ルイズ？"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "……怖いか、ルイズ？" timeout 60.0
        assert "……怖いか、ルイズ？"
    testcase d_0768:
        description "chapters/4/script-ch4_6.rpy:129 ……ん。　……平気。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "……ん。　……平気。" timeout 60.0
        assert "……ん。　……平気。"
    testcase d_0769:
        description "chapters/4/script-ch4_6.rpy:134 サイトが……。　ちゃんと守ってくれるなら平気。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "サイトが……。　ちゃんと守ってくれるなら平気。" timeout 60.0
        assert "サイトが……。　ちゃんと守ってくれるなら平気。"
    testcase d_0770:
        description "chapters/4/script-ch4_6.rpy:138 分かった、それなら戦闘開始だ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "分かった、それなら戦闘開始だ。" timeout 60.0
        assert "分かった、それなら戦闘開始だ。"
    testcase d_0771:
        description "chapters/4/script-ch4_6.rpy:143 ああ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ああ。" timeout 60.0
        assert "ああ。"
    testcase d_0772:
        description "chapters/4/script-ch4_6.rpy:148 さぁ相棒、相手も来るぞ？"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "さぁ相棒、相手も来るぞ？" timeout 60.0
        assert "さぁ相棒、相手も来るぞ？"
    testcase d_0773:
        description "chapters/4/script-ch4_6.rpy:153 あいつの爆弾は、魔法じゃないんだろう。　なんとかなるのか？　いつもの魔法吸収ってわけには"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "あいつの爆弾は、魔法じゃないんだろう。　なんとかなるのか？　いつもの魔法吸収ってわけにはいかないんだろ？" timeout 60.0
        assert "あいつの爆弾は、魔法じゃないんだろう。　なんとかなるのか？　いつもの魔法吸収ってわけにはいかないんだろ？"
    testcase d_0774:
        description "chapters/4/script-ch4_6.rpy:156 とりあえず、相棒は速さでかく乱しな。　貴族の娘っ子はその間に魔法で攻撃。　これしかないな"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "とりあえず、相棒は速さでかく乱しな。　貴族の娘っ子はその間に魔法で攻撃。　これしかないな。" timeout 60.0
        assert "とりあえず、相棒は速さでかく乱しな。　貴族の娘っ子はその間に魔法で攻撃。　これしかないな。"
    testcase d_0775:
        description "chapters/4/script-ch4_6.rpy:163 分かった。　それしかなさそうだな。　ルイズ、それでいくぞ！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "分かった。　それしかなさそうだな。　ルイズ、それでいくぞ！" timeout 60.0
        assert "分かった。　それしかなさそうだな。　ルイズ、それでいくぞ！"
    testcase d_0776:
        description "chapters/4/script-ch4_6.rpy:168 わたしに指図しないでよね。　ちゃんと分かってるわよ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "わたしに指図しないでよね。　ちゃんと分かってるわよ。" timeout 60.0
        assert "わたしに指図しないでよね。　ちゃんと分かってるわよ。"
    testcase d_0777:
        description "chapters/4/script-ch4_6.rpy:171 ……いくぞっ！！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "……いくぞっ！！" timeout 60.0
        assert "……いくぞっ！！"
    testcase d_0778:
        description "chapters/4/script-ch4_6.rpy:179 ……ふっ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "……ふっ。" timeout 60.0
        assert "……ふっ。"
    testcase d_0779:
        description "chapters/4/script-ch4_6.rpy:198 ……くっ！！！！　こんな相手に……。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "……くっ！！！！　こんな相手に……。" timeout 60.0
        assert "……くっ！！！！　こんな相手に……。"
    testcase d_0780:
        description "chapters/4/script-ch4_6.rpy:204 そろそろ……降参したらどうだぁ？　このまま続けても、おまえに勝ち目はない。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "そろそろ……降参したらどうだぁ？　このまま続けても、おまえに勝ち目はない。" timeout 60.0
        assert "そろそろ……降参したらどうだぁ？　このまま続けても、おまえに勝ち目はない。"
    testcase d_0781:
        description "chapters/4/script-ch4_6.rpy:207 ……くらえ！！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "……くらえ！！" timeout 60.0
        assert "……くらえ！！"
    testcase d_0782:
        description "chapters/4/script-ch4_6.rpy:210 ルイズっ、爆弾だ！　隠れろっ！！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ルイズっ、爆弾だ！　隠れろっ！！" timeout 60.0
        assert "ルイズっ、爆弾だ！　隠れろっ！！"
    testcase d_0783:
        description "chapters/4/script-ch4_6.rpy:226 ひゃあっ！！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ひゃあっ！！" timeout 60.0
        assert "ひゃあっ！！"
    testcase d_0784:
        description "chapters/4/script-ch4_6.rpy:229 ぐあっ……！！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ぐあっ……！！" timeout 60.0
        assert "ぐあっ……！！"
    testcase d_0785:
        description "chapters/4/script-ch4_6.rpy:232 くっ……目くらましかっ！？　やっこさん、逃げていくぞっ！？"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "くっ……目くらましかっ！？　やっこさん、逃げていくぞっ！？" timeout 60.0
        assert "くっ……目くらましかっ！？　やっこさん、逃げていくぞっ！？"
    testcase d_0786:
        description "chapters/4/script-ch4_6.rpy:235 ダメだっ……まぶしくて何も見えない！！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ダメだっ……まぶしくて何も見えない！！" timeout 60.0
        assert "ダメだっ……まぶしくて何も見えない！！"
    testcase d_0787:
        description "chapters/4/script-ch4_6.rpy:238 ぅぁ……くううっ！！！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ぅぁ……くううっ！！！" timeout 60.0
        assert "ぅぁ……くううっ！！！"
    testcase d_0788:
        description "chapters/4/script-ch4_6.rpy:262 もおっ！　あと少しで捕まえられたのにぃ！！　今度会ったときは、絶対に逃がさないんだから！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "もおっ！　あと少しで捕まえられたのにぃ！！　今度会ったときは、絶対に逃がさないんだから！" timeout 60.0
        assert "もおっ！　あと少しで捕まえられたのにぃ！！　今度会ったときは、絶対に逃がさないんだから！"
    testcase d_0789:
        description "chapters/4/script-ch4_6.rpy:269 見てなさい！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "見てなさい！" timeout 60.0
        assert "見てなさい！"
    testcase d_0790:
        description "chapters/4/script-ch4_6.rpy:272 捕まえた暁には、　わたしが受けた屈辱を何百倍にもして　返してあげるんだから！！！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "捕まえた暁には、　わたしが受けた屈辱を何百倍にもして　返してあげるんだから！！！" timeout 60.0
        assert "捕まえた暁には、　わたしが受けた屈辱を何百倍にもして　返してあげるんだから！！！"
    testcase d_0791:
        description "chapters/4/script-ch4_6.rpy:281 ルイズ、どこもケガはないか？"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ルイズ、どこもケガはないか？" timeout 60.0
        assert "ルイズ、どこもケガはないか？"
    testcase d_0792:
        description "chapters/4/script-ch4_6.rpy:286 えっ……！？　……うん、平気。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "えっ……！？　……うん、平気。" timeout 60.0
        assert "えっ……！？　……うん、平気。"
    testcase d_0793:
        description "chapters/4/script-ch4_6.rpy:291 そっか……。　それじゃあ、城へ戻ってお姫さまに報告しよう。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "そっか……。　それじゃあ、城へ戻ってお姫さまに報告しよう。" timeout 60.0
        assert "そっか……。　それじゃあ、城へ戻ってお姫さまに報告しよう。"
    testcase d_0794:
        description "chapters/4/script-ch4_6.rpy:296 うん、そうね。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "うん、そうね。" timeout 60.0
        assert "うん、そうね。"
    testcase d_0795:
        description "chapters/4/script-ch4_6.rpy:301 どうやら無事に帰れそうだなぁ。　相棒も娘っ子もご苦労さん。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "どうやら無事に帰れそうだなぁ。　相棒も娘っ子もご苦労さん。" timeout 60.0
        assert "どうやら無事に帰れそうだなぁ。　相棒も娘っ子もご苦労さん。"
    testcase d_0796:
        description "chapters/4/script-ch4_6.rpy:306 ああ……今回も助かったよ、デルフ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ああ……今回も助かったよ、デルフ。" timeout 60.0
        assert "ああ……今回も助かったよ、デルフ。"
    testcase d_0797:
        description "chapters/4/script-ch4_6.rpy:309 まぁ、任せておきなって。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "まぁ、任せておきなって。" timeout 60.0
        assert "まぁ、任せておきなって。"
    testcase d_0798:
        description "chapters/4/script-ch4_6.rpy:316 サイト……。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "サイト……。" timeout 60.0
        assert "サイト……。"
    testcase d_0799:
        description "chapters/4/script-ch4_6.rpy:321 なんだい、ルイズ？"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "なんだい、ルイズ？" timeout 60.0
        assert "なんだい、ルイズ？"
    testcase d_0800:
        description "chapters/4/script-ch4_6.rpy:330 ……あのっ……ううん、その。　……城に帰るわ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "……あのっ……ううん、その。　……城に帰るわ。" timeout 60.0
        assert "……あのっ……ううん、その。　……城に帰るわ。"
    testcase d_0801:
        description "chapters/4/script-ch4_6.rpy:335 ああ、戻るとするか。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ああ、戻るとするか。" timeout 60.0
        assert "ああ、戻るとするか。"
    testcase d_0802:
        description "chapters/4/script-ch4_6.rpy:360 そうでしたか。　ですが、今回は、あなた達の活躍で　無事撃退をすることができました。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "そうでしたか。　ですが、今回は、あなた達の活躍で　無事撃退をすることができました。" timeout 60.0
        assert "そうでしたか。　ですが、今回は、あなた達の活躍で　無事撃退をすることができました。"
    testcase d_0803:
        description "chapters/4/script-ch4_6.rpy:363 市民に成り代わりお礼を言わせてください。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "市民に成り代わりお礼を言わせてください。" timeout 60.0
        assert "市民に成り代わりお礼を言わせてください。"
    testcase d_0804:
        description "chapters/4/script-ch4_6.rpy:369 そんな、もったいないお言葉です。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "そんな、もったいないお言葉です。" timeout 60.0
        assert "そんな、もったいないお言葉です。"
    testcase d_0805:
        description "chapters/4/script-ch4_6.rpy:374 今宵はこの王宮に留まって、　旅の疲れをゆっくりといやしてください。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "今宵はこの王宮に留まって、　旅の疲れをゆっくりといやしてください。" timeout 60.0
        assert "今宵はこの王宮に留まって、　旅の疲れをゆっくりといやしてください。"
    testcase d_0806:
        description "chapters/4/script-ch4_6.rpy:381 ありがとうございます、お姫さま。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ありがとうございます、お姫さま。" timeout 60.0
        assert "ありがとうございます、お姫さま。"
    testcase d_0807:
        description "chapters/4/script-ch4_6.rpy:388 女王様、ありがとうございます。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "女王様、ありがとうございます。" timeout 60.0
        assert "女王様、ありがとうございます。"
    testcase d_0808:
        description "chapters/4/script-ch4_6.rpy:393 そんな、いいのですよルイズ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "そんな、いいのですよルイズ。" timeout 60.0
        assert "そんな、いいのですよルイズ。"
    testcase d_0809:
        description "chapters/4/script-ch4_6.rpy:398 大切な友人までも、危険に晒そうとする　ような愚かなわたくしに、せめてもの償いを　させてち"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "大切な友人までも、危険に晒そうとする　ような愚かなわたくしに、せめてもの償いを　させてちょうだい。" timeout 60.0
        assert "大切な友人までも、危険に晒そうとする　ような愚かなわたくしに、せめてもの償いを　させてちょうだい。"
    testcase d_0810:
        description "chapters/4/script-ch4_6.rpy:403 わたし達は、自分の意思で行動しています。　姫さまが悪いなんて、思ったことはありません。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "わたし達は、自分の意思で行動しています。　姫さまが悪いなんて、思ったことはありません。" timeout 60.0
        assert "わたし達は、自分の意思で行動しています。　姫さまが悪いなんて、思ったことはありません。"
    testcase d_0811:
        description "chapters/4/script-ch4_6.rpy:408 うん……。　ありがとう、ルイズ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "うん……。　ありがとう、ルイズ。" timeout 60.0
        assert "うん……。　ありがとう、ルイズ。"
    testcase d_0812:
        description "chapters/4/script-ch4_6.rpy:411 では、わたくしはいろいろと　後始末をせねばなりませんので。　これで失礼します。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "では、わたくしはいろいろと　後始末をせねばなりませんので。　これで失礼します。" timeout 60.0
        assert "では、わたくしはいろいろと　後始末をせねばなりませんので。　これで失礼します。"
    testcase d_0813:
        description "chapters/4/script-ch4_6.rpy:425 サイトさんっ！！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "サイトさんっ！！" timeout 60.0
        assert "サイトさんっ！！"
    testcase d_0814:
        description "chapters/4/script-ch4_6.rpy:431 平賀くんっ！！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "平賀くんっ！！" timeout 60.0
        assert "平賀くんっ！！"
    testcase d_0815:
        description "chapters/4/script-ch4_6.rpy:440 やあ、２人とも無事だったかい？"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "やあ、２人とも無事だったかい？" timeout 60.0
        assert "やあ、２人とも無事だったかい？"
    testcase d_0816:
        description "chapters/4/script-ch4_6.rpy:446 はい、お城の兵士さんがちゃんと　避難させてくれましたから。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "はい、お城の兵士さんがちゃんと　避難させてくれましたから。" timeout 60.0
        assert "はい、お城の兵士さんがちゃんと　避難させてくれましたから。"
    testcase d_0817:
        description "chapters/4/script-ch4_6.rpy:453 平賀くんは大丈夫だった？"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "平賀くんは大丈夫だった？" timeout 60.0
        assert "平賀くんは大丈夫だった？"
    testcase d_0818:
        description "chapters/4/script-ch4_6.rpy:458 大丈夫。　あってもかすり傷ぐらいだから。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "大丈夫。　あってもかすり傷ぐらいだから。" timeout 60.0
        assert "大丈夫。　あってもかすり傷ぐらいだから。"
    testcase d_0819:
        description "chapters/4/script-ch4_6.rpy:467 でも、ハルナのことじゃなくて、良かったわね。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "でも、ハルナのことじゃなくて、良かったわね。" timeout 60.0
        assert "でも、ハルナのことじゃなくて、良かったわね。"
    testcase d_0820:
        description "chapters/4/script-ch4_6.rpy:473 ありがとうございます、ルイズさん。　お礼だけでも言わせてください。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ありがとうございます、ルイズさん。　お礼だけでも言わせてください。" timeout 60.0
        assert "ありがとうございます、ルイズさん。　お礼だけでも言わせてください。"
    testcase d_0821:
        description "chapters/4/script-ch4_6.rpy:478 別にいいわよ、気にしてないから。　これで、ハルナのことに関して　魔法学院と王宮は解決した"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "別にいいわよ、気にしてないから。　これで、ハルナのことに関して　魔法学院と王宮は解決したわけだけど。" timeout 60.0
        assert "別にいいわよ、気にしてないから。　これで、ハルナのことに関して　魔法学院と王宮は解決したわけだけど。"
    testcase d_0822:
        description "chapters/4/script-ch4_6.rpy:483 でも、問題は、まだ残ってるわ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "でも、問題は、まだ残ってるわ。" timeout 60.0
        assert "でも、問題は、まだ残ってるわ。"
    testcase d_0823:
        description "chapters/4/script-ch4_6.rpy:490 はぁ？　まだ、何かあるのかよ？"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "はぁ？　まだ、何かあるのかよ？" timeout 60.0
        assert "はぁ？　まだ、何かあるのかよ？"
    testcase d_0824:
        description "chapters/4/script-ch4_6.rpy:495 ええ、そうよ。　これはきわめて重大な問題よ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ええ、そうよ。　これはきわめて重大な問題よ。" timeout 60.0
        assert "ええ、そうよ。　これはきわめて重大な問題よ。"
    testcase d_0825:
        description "chapters/4/script-ch4_6.rpy:502 それはいったい何なんですか？"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "それはいったい何なんですか？" timeout 60.0
        assert "それはいったい何なんですか？"
    testcase d_0826:
        description "chapters/4/script-ch4_6.rpy:507 ハッキリ言ってしまえば、それはお金よ。　平民とはいえ、女の子が１人増えたのよ？　今の生活"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ハッキリ言ってしまえば、それはお金よ。　平民とはいえ、女の子が１人増えたのよ？　今の生活費だけじゃとても足りないわ。" timeout 60.0
        assert "ハッキリ言ってしまえば、それはお金よ。　平民とはいえ、女の子が１人増えたのよ？　今の生活費だけじゃとても足りないわ。"
    testcase d_0827:
        description "chapters/4/script-ch4_6.rpy:514 へぇ～。　ボクとはえらい待遇の違いですねぇ、ご主人様。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "へぇ～。　ボクとはえらい待遇の違いですねぇ、ご主人様。" timeout 60.0
        assert "へぇ～。　ボクとはえらい待遇の違いですねぇ、ご主人様。"
    testcase d_0828:
        description "chapters/4/script-ch4_6.rpy:519 あら、何かひどい思い違いをしてるようね？　あなたは使い魔でしょ。　そんなの、当たり前じゃ"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "あら、何かひどい思い違いをしてるようね？　あなたは使い魔でしょ。　そんなの、当たり前じゃないの。" timeout 60.0
        assert "あら、何かひどい思い違いをしてるようね？　あなたは使い魔でしょ。　そんなの、当たり前じゃないの。"
    testcase d_0829:
        description "chapters/4/script-ch4_6.rpy:529 使い魔を養っていくのは飼い主の務めだから。　それはいいんだけど。　でも、ハルナは……。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "使い魔を養っていくのは飼い主の務めだから。　それはいいんだけど。　でも、ハルナは……。" timeout 60.0
        assert "使い魔を養っていくのは飼い主の務めだから。　それはいいんだけど。　でも、ハルナは……。"
    testcase d_0830:
        description "chapters/4/script-ch4_6.rpy:536 そうですね。　早く日本へ帰る方法が見つかれば　いいんですけど。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "そうですね。　早く日本へ帰る方法が見つかれば　いいんですけど。" timeout 60.0
        assert "そうですね。　早く日本へ帰る方法が見つかれば　いいんですけど。"
    testcase d_0831:
        description "chapters/4/script-ch4_6.rpy:543 ホント、そうだよなぁ……。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ホント、そうだよなぁ……。" timeout 60.0
        assert "ホント、そうだよなぁ……。"
    testcase d_0832:
        description "chapters/4/script-ch4_6.rpy:552 あっ、そうですよっ！　ハルナさん、わたし達と一緒に魔法学院で　給仕の仕事を手伝いませんか"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "あっ、そうですよっ！　ハルナさん、わたし達と一緒に魔法学院で　給仕の仕事を手伝いませんか？" timeout 60.0
        assert "あっ、そうですよっ！　ハルナさん、わたし達と一緒に魔法学院で　給仕の仕事を手伝いませんか？"
    testcase d_0833:
        description "chapters/4/script-ch4_6.rpy:558 おおっ……。　そうかっ、その手があったじゃないか！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "おおっ……。　そうかっ、その手があったじゃないか！" timeout 60.0
        assert "おおっ……。　そうかっ、その手があったじゃないか！"
    testcase d_0834:
        description "chapters/4/script-ch4_6.rpy:582 春奈っ！　それは、グッドアイデアだと俺も思うぞ！"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "春奈っ！　それは、グッドアイデアだと俺も思うぞ！" timeout 60.0
        assert "春奈っ！　それは、グッドアイデアだと俺も思うぞ！"
    testcase d_0835:
        description "chapters/4/script-ch4_6.rpy:588 なんでサイトが、そこで喜ぶのよっ？"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "なんでサイトが、そこで喜ぶのよっ？" timeout 60.0
        assert "なんでサイトが、そこで喜ぶのよっ？"
    testcase d_0836:
        description "chapters/4/script-ch4_6.rpy:593 ベツニ、ヨロコンデナンテイマセンヨ。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ベツニ、ヨロコンデナンテイマセンヨ。" timeout 60.0
        assert "ベツニ、ヨロコンデナンテイマセンヨ。"
    testcase d_0837:
        description "chapters/4/script-ch4_6.rpy:598 ……ふん。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "……ふん。" timeout 60.0
        assert "……ふん。"
    testcase d_0838:
        description "chapters/4/script-ch4_6.rpy:607 う～ん、でも私、身の回りのことは、　すべて親に任せっきりだったから。　本当に、何かできる"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "う～ん、でも私、身の回りのことは、　すべて親に任せっきりだったから。　本当に、何かできるかどうか……。" timeout 60.0
        assert "う～ん、でも私、身の回りのことは、　すべて親に任せっきりだったから。　本当に、何かできるかどうか……。"
    testcase d_0839:
        description "chapters/4/script-ch4_6.rpy:613 そんなこと、心配いりませんよ。　みんな優しくて親切な方ばかりですから。　ひとつずつ、丁寧"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "そんなこと、心配いりませんよ。　みんな優しくて親切な方ばかりですから。　ひとつずつ、丁寧に教えてくれます。" timeout 60.0
        assert "そんなこと、心配いりませんよ。　みんな優しくて親切な方ばかりですから。　ひとつずつ、丁寧に教えてくれます。"
    testcase d_0840:
        description "chapters/4/script-ch4_6.rpy:618 ハルナさんがもしその気になったら、　いつでも声をかけてくださいね。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "ハルナさんがもしその気になったら、　いつでも声をかけてくださいね。" timeout 60.0
        assert "ハルナさんがもしその気になったら、　いつでも声をかけてくださいね。"
    testcase d_0841:
        description "chapters/4/script-ch4_6.rpy:623 うん……、ありがとう。"
        $ qa_reset_state()
        run Jump("ch4_6")
        advance until "うん……、ありがとう。" timeout 60.0
        assert "うん……、ありがとう。"
    testcase d_0842:
        description "chapters/4/script-ch4_6.rpy:705 ここにルイズがいるってシエスタに　聞いてきたけど、ずいぶん本が　たくさんあるなぁ。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "ここにルイズがいるってシエスタに　聞いてきたけど、ずいぶん本が　たくさんあるなぁ。" timeout 60.0
        assert "ここにルイズがいるってシエスタに　聞いてきたけど、ずいぶん本が　たくさんあるなぁ。"
    testcase d_0843:
        description "chapters/4/script-ch4_6.rpy:710 ルイズー、いるかー。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "ルイズー、いるかー。" timeout 60.0
        assert "ルイズー、いるかー。"
    testcase d_0844:
        description "chapters/4/script-ch4_6.rpy:719 もうっ。　サイト、図書室は静かにしなさいよね。　マナーでしょ？"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "もうっ。　サイト、図書室は静かにしなさいよね。　マナーでしょ？" timeout 60.0
        assert "もうっ。　サイト、図書室は静かにしなさいよね。　マナーでしょ？"
    testcase d_0845:
        description "chapters/4/script-ch4_6.rpy:725 あ、ごめん。　って、すごい山だな。　これ全部読んでるのか？"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "あ、ごめん。　って、すごい山だな。　これ全部読んでるのか？" timeout 60.0
        assert "あ、ごめん。　って、すごい山だな。　これ全部読んでるのか？"
    testcase d_0846:
        description "chapters/4/script-ch4_6.rpy:729 魔法に関する本よ。　古くは、始祖ブリミル・ヴァルトリの伝承から　書きつづられた貴重な書物"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "魔法に関する本よ。　古くは、始祖ブリミル・ヴァルトリの伝承から　書きつづられた貴重な書物もあるわ。" timeout 60.0
        assert "魔法に関する本よ。　古くは、始祖ブリミル・ヴァルトリの伝承から　書きつづられた貴重な書物もあるわ。"
    testcase d_0847:
        description "chapters/4/script-ch4_6.rpy:732 これらの本は、本来王宮からの許可が　出ないと読めない本なんだけど、　姫さまに許可をいただ"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "これらの本は、本来王宮からの許可が　出ないと読めない本なんだけど、　姫さまに許可をいただいたの。" timeout 60.0
        assert "これらの本は、本来王宮からの許可が　出ないと読めない本なんだけど、　姫さまに許可をいただいたの。"
    testcase d_0848:
        description "chapters/4/script-ch4_6.rpy:735 はぁ、俺にはサッパリ分からないや。　何を調べてるんだ？"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "はぁ、俺にはサッパリ分からないや。　何を調べてるんだ？" timeout 60.0
        assert "はぁ、俺にはサッパリ分からないや。　何を調べてるんだ？"
    testcase d_0849:
        description "chapters/4/script-ch4_6.rpy:738 ……虚無の魔法。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "……虚無の魔法。" timeout 60.0
        assert "……虚無の魔法。"
    testcase d_0850:
        description "chapters/4/script-ch4_6.rpy:744 人の手には余る、その力。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "人の手には余る、その力。" timeout 60.0
        assert "人の手には余る、その力。"
    testcase d_0851:
        description "chapters/4/script-ch4_6.rpy:749 ちょっと、気になるっていうか。　１人で居たりすると……　どうしても、不安になるのよね。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "ちょっと、気になるっていうか。　１人で居たりすると……　どうしても、不安になるのよね。" timeout 60.0
        assert "ちょっと、気になるっていうか。　１人で居たりすると……　どうしても、不安になるのよね。"
    testcase d_0852:
        description "chapters/4/script-ch4_6.rpy:752 だって……気味悪いじゃない。　わたしの場合はまだ、得体の知れない　不完全な魔法だから。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "だって……気味悪いじゃない。　わたしの場合はまだ、得体の知れない　不完全な魔法だから。" timeout 60.0
        assert "だって……気味悪いじゃない。　わたしの場合はまだ、得体の知れない　不完全な魔法だから。"
    testcase d_0853:
        description "chapters/4/script-ch4_6.rpy:757 なにか、新しいことが少しでも分かるなら、　と思って読んでたんだけど……。　でも、ぜ～んぜ"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "なにか、新しいことが少しでも分かるなら、　と思って読んでたんだけど……。　でも、ぜ～んぜん、分かんない。" timeout 60.0
        assert "なにか、新しいことが少しでも分かるなら、　と思って読んでたんだけど……。　でも、ぜ～んぜん、分かんない。"
    testcase d_0854:
        description "chapters/4/script-ch4_6.rpy:772 ルイズって、凄く真面目だよな。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "ルイズって、凄く真面目だよな。" timeout 60.0
        assert "ルイズって、凄く真面目だよな。"
    testcase d_0855:
        description "chapters/4/script-ch4_6.rpy:777 あら、いけないのかしら？"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "あら、いけないのかしら？" timeout 60.0
        assert "あら、いけないのかしら？"
    testcase d_0856:
        description "chapters/4/script-ch4_6.rpy:780 いや、俺なんかじゃ到底マネ　できないっていうか。　ええっと、そうじゃなくって……。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "いや、俺なんかじゃ到底マネ　できないっていうか。　ええっと、そうじゃなくって……。" timeout 60.0
        assert "いや、俺なんかじゃ到底マネ　できないっていうか。　ええっと、そうじゃなくって……。"
    testcase d_0857:
        description "chapters/4/script-ch4_6.rpy:783 何かに取り組んでる時のルイズって、　俺と居る時なんかとイメージが　違ってるなぁって。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "何かに取り組んでる時のルイズって、　俺と居る時なんかとイメージが　違ってるなぁって。" timeout 60.0
        assert "何かに取り組んでる時のルイズって、　俺と居る時なんかとイメージが　違ってるなぁって。"
    testcase d_0858:
        description "chapters/4/script-ch4_6.rpy:786 ホント?"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0859:
        description "chapters/4/script-ch4_6.rpy:804 それで安心できるならいいんだけど……。　やっぱり駄目。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "それで安心できるならいいんだけど……。　やっぱり駄目。" timeout 60.0
        assert "それで安心できるならいいんだけど……。　やっぱり駄目。"
    testcase d_0860:
        description "chapters/4/script-ch4_6.rpy:807 結局この力がどこから来て、　どこに向かうのか……。　わたしだけでは全然分からないもの。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "結局この力がどこから来て、　どこに向かうのか……。　わたしだけでは全然分からないもの。" timeout 60.0
        assert "結局この力がどこから来て、　どこに向かうのか……。　わたしだけでは全然分からないもの。"
    testcase d_0861:
        description "chapters/4/script-ch4_6.rpy:810 そう考えると、わたし……。　虚無の使い手でもなんでもなく、"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "そう考えると、わたし……。　虚無の使い手でもなんでもなく、" timeout 60.0
        assert "そう考えると、わたし……。　虚無の使い手でもなんでもなく、"
    testcase d_0862:
        description "chapters/4/script-ch4_6.rpy:815 ただ、虚無にほんろうされてる　だけかもしれないわ。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "ただ、虚無にほんろうされてる　だけかもしれないわ。" timeout 60.0
        assert "ただ、虚無にほんろうされてる　だけかもしれないわ。"
    testcase d_0863:
        description "chapters/4/script-ch4_6.rpy:827 本のことだったらさ、タバサにでも相談した方が　いいんじゃないのか？"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "本のことだったらさ、タバサにでも相談した方が　いいんじゃないのか？" timeout 60.0
        assert "本のことだったらさ、タバサにでも相談した方が　いいんじゃないのか？"
    testcase d_0864:
        description "chapters/4/script-ch4_6.rpy:832 なるほど、タバサね。　始祖ブリミルについての本を探してるって　言えば何か知ってるかもしれ"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "なるほど、タバサね。　始祖ブリミルについての本を探してるって　言えば何か知ってるかもしれないわね。" timeout 60.0
        assert "なるほど、タバサね。　始祖ブリミルについての本を探してるって　言えば何か知ってるかもしれないわね。"
    testcase d_0865:
        description "chapters/4/script-ch4_6.rpy:836 まぁ、でもタバサに虚無の力について　調べています、って話すわけにもいかないよな。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "まぁ、でもタバサに虚無の力について　調べています、って話すわけにもいかないよな。" timeout 60.0
        assert "まぁ、でもタバサに虚無の力について　調べています、って話すわけにもいかないよな。"
    testcase d_0866:
        description "chapters/4/script-ch4_6.rpy:841 それはそうでしょうけど、まぁいいわ。　魔法学院に帰ったら、一度相談にのってもらう　ことに"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "それはそうでしょうけど、まぁいいわ。　魔法学院に帰ったら、一度相談にのってもらう　ことにする。" timeout 60.0
        assert "それはそうでしょうけど、まぁいいわ。　魔法学院に帰ったら、一度相談にのってもらう　ことにする。"
    testcase d_0867:
        description "chapters/4/script-ch4_6.rpy:849 どうせ明日から、爆弾使いの調査を　始めるんだろ？"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "どうせ明日から、爆弾使いの調査を　始めるんだろ？" timeout 60.0
        assert "どうせ明日から、爆弾使いの調査を　始めるんだろ？"
    testcase d_0868:
        description "chapters/4/script-ch4_6.rpy:852 魔法の研究も程々にしておかないと、　そのうち身が持たなくなるぞ？"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "魔法の研究も程々にしておかないと、　そのうち身が持たなくなるぞ？" timeout 60.0
        assert "魔法の研究も程々にしておかないと、　そのうち身が持たなくなるぞ？"
    testcase d_0869:
        description "chapters/4/script-ch4_6.rpy:857 分かってるわよ。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "分かってるわよ。" timeout 60.0
        assert "分かってるわよ。"
    testcase d_0870:
        description "chapters/4/script-ch4_6.rpy:860 でも俺もさ、ルイズの真面目でひたむきな所を　見習わなくちゃいけないのかもな。　ただ、剣を"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "でも俺もさ、ルイズの真面目でひたむきな所を　見習わなくちゃいけないのかもな。　ただ、剣を振り回してちゃいけないもんな。" timeout 60.0
        assert "でも俺もさ、ルイズの真面目でひたむきな所を　見習わなくちゃいけないのかもな。　ただ、剣を振り回してちゃいけないもんな。"
    testcase d_0871:
        description "chapters/4/script-ch4_6.rpy:863 別にマネしなくたっていいわよ。　それこそ、サイトらしくないわ。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "別にマネしなくたっていいわよ。　それこそ、サイトらしくないわ。" timeout 60.0
        assert "別にマネしなくたっていいわよ。　それこそ、サイトらしくないわ。"
    testcase d_0872:
        description "chapters/4/script-ch4_6.rpy:866 ああ、それじゃあ俺も部屋に帰るよ。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "ああ、それじゃあ俺も部屋に帰るよ。" timeout 60.0
        assert "ああ、それじゃあ俺も部屋に帰るよ。"
    testcase d_0873:
        description "chapters/4/script-ch4_6.rpy:884 サイトっ。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "サイトっ。" timeout 60.0
        assert "サイトっ。"
    testcase d_0874:
        description "chapters/4/script-ch4_6.rpy:889 なんだよぉ、一体？"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "なんだよぉ、一体？" timeout 60.0
        assert "なんだよぉ、一体？"
    testcase d_0875:
        description "chapters/4/script-ch4_6.rpy:894 ありがとう。"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until "ありがとう。" timeout 60.0
        assert "ありがとう。"
    testcase d_0876:
        description "chapters/4/script-ch4_6.rpy:923 こんばんは、シエスタ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "こんばんは、シエスタ。" timeout 60.0
        assert "こんばんは、シエスタ。"
    testcase d_0877:
        description "chapters/4/script-ch4_6.rpy:926 えっ……サイトさん？"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "えっ……サイトさん？" timeout 60.0
        assert "えっ……サイトさん？"
    testcase d_0878:
        description "chapters/4/script-ch4_6.rpy:932 ……わあっ、サイトさんっ！　どうぞ、遠慮なくお入りくださいっ！"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "……わあっ、サイトさんっ！　どうぞ、遠慮なくお入りくださいっ！" timeout 60.0
        assert "……わあっ、サイトさんっ！　どうぞ、遠慮なくお入りくださいっ！"
    testcase d_0879:
        description "chapters/4/script-ch4_6.rpy:947 あ、あのっ、サイトさんゴメンなさい。　今日は、勝手について来てしまったりして。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "あ、あのっ、サイトさんゴメンなさい。　今日は、勝手について来てしまったりして。" timeout 60.0
        assert "あ、あのっ、サイトさんゴメンなさい。　今日は、勝手について来てしまったりして。"
    testcase d_0880:
        description "chapters/4/script-ch4_6.rpy:953 い、いや、もう済んだことだし。　それは大丈夫だよ。　ただ、ビックリしたけどね。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "い、いや、もう済んだことだし。　それは大丈夫だよ。　ただ、ビックリしたけどね。" timeout 60.0
        assert "い、いや、もう済んだことだし。　それは大丈夫だよ。　ただ、ビックリしたけどね。"
    testcase d_0881:
        description "chapters/4/script-ch4_6.rpy:958 一時は、爆弾使いが現われたりして、　どうなるかと思いましたけど。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "一時は、爆弾使いが現われたりして、　どうなるかと思いましたけど。" timeout 60.0
        assert "一時は、爆弾使いが現われたりして、　どうなるかと思いましたけど。"
    testcase d_0882:
        description "chapters/4/script-ch4_6.rpy:963 サイトさんが爆弾使いとの戦いに勝って、　無事で、ホントに良かったです。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "サイトさんが爆弾使いとの戦いに勝って、　無事で、ホントに良かったです。" timeout 60.0
        assert "サイトさんが爆弾使いとの戦いに勝って、　無事で、ホントに良かったです。"
    testcase d_0883:
        description "chapters/4/script-ch4_6.rpy:968 わたし、避難してからもずっとサイトさんが　無事でいますようにって、　お祈りしてたんですよ"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "わたし、避難してからもずっとサイトさんが　無事でいますようにって、　お祈りしてたんですよ？" timeout 60.0
        assert "わたし、避難してからもずっとサイトさんが　無事でいますようにって、　お祈りしてたんですよ？"
    testcase d_0884:
        description "chapters/4/script-ch4_6.rpy:973 いやあ、なんだか照れるなぁ……。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "いやあ、なんだか照れるなぁ……。" timeout 60.0
        assert "いやあ、なんだか照れるなぁ……。"
    testcase d_0885:
        description "chapters/4/script-ch4_6.rpy:978 でも、ミス・ヴァリエールは本当に　女王陛下とお知り合いだったんですね。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "でも、ミス・ヴァリエールは本当に　女王陛下とお知り合いだったんですね。" timeout 60.0
        assert "でも、ミス・ヴァリエールは本当に　女王陛下とお知り合いだったんですね。"
    testcase d_0886:
        description "chapters/4/script-ch4_6.rpy:983 うん、俺もはじめはびっくりしたけど。　何でも幼いときは遊び友達だったんだって。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "うん、俺もはじめはびっくりしたけど。　何でも幼いときは遊び友達だったんだって。" timeout 60.0
        assert "うん、俺もはじめはびっくりしたけど。　何でも幼いときは遊び友達だったんだって。"
    testcase d_0887:
        description "chapters/4/script-ch4_6.rpy:988 わたし、思うんです。　なんで、平民に生まれたんだろうって。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "わたし、思うんです。　なんで、平民に生まれたんだろうって。" timeout 60.0
        assert "わたし、思うんです。　なんで、平民に生まれたんだろうって。"
    testcase d_0888:
        description "chapters/4/script-ch4_6.rpy:998 生まれた時に身分が決まるなんて、　おかしいと思いませんか？"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "生まれた時に身分が決まるなんて、　おかしいと思いませんか？" timeout 60.0
        assert "生まれた時に身分が決まるなんて、　おかしいと思いませんか？"
    testcase d_0889:
        description "chapters/4/script-ch4_6.rpy:1003 いえ、わたしがそんなことを言える立場では　ないのは分かってるつもりです。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "いえ、わたしがそんなことを言える立場では　ないのは分かってるつもりです。" timeout 60.0
        assert "いえ、わたしがそんなことを言える立場では　ないのは分かってるつもりです。"
    testcase d_0890:
        description "chapters/4/script-ch4_6.rpy:1008 でも、そんなわたしだから、　サイトさんに惹かれたのかもしれませんね。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "でも、そんなわたしだから、　サイトさんに惹かれたのかもしれませんね。" timeout 60.0
        assert "でも、そんなわたしだから、　サイトさんに惹かれたのかもしれませんね。"
    testcase d_0891:
        description "chapters/4/script-ch4_6.rpy:1013 俺に？"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "俺に？" timeout 60.0
        assert "俺に？"
    testcase d_0892:
        description "chapters/4/script-ch4_6.rpy:1018 サイトさんは自由なんです。　何にもとらわれない。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "サイトさんは自由なんです。　何にもとらわれない。" timeout 60.0
        assert "サイトさんは自由なんです。　何にもとらわれない。"
    testcase d_0893:
        description "chapters/4/script-ch4_6.rpy:1021 わたし達がこれは普通と思ってちゅうちょ　してることをなんでも乗り越えてしまう。　すごい人"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "わたし達がこれは普通と思ってちゅうちょ　してることをなんでも乗り越えてしまう。　すごい人です。" timeout 60.0
        assert "わたし達がこれは普通と思ってちゅうちょ　してることをなんでも乗り越えてしまう。　すごい人です。"
    testcase d_0894:
        description "chapters/4/script-ch4_6.rpy:1031 そうです。　そうに決まってます。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "そうです。　そうに決まってます。" timeout 60.0
        assert "そうです。　そうに決まってます。"
    testcase d_0895:
        description "chapters/4/script-ch4_6.rpy:1051 そんなことないよ。　それはシエスタの買いかぶりさ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "そんなことないよ。　それはシエスタの買いかぶりさ。" timeout 60.0
        assert "そんなことないよ。　それはシエスタの買いかぶりさ。"
    testcase d_0896:
        description "chapters/4/script-ch4_6.rpy:1056 ホント?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0897:
        description "chapters/4/script-ch4_6.rpy:1059 そうだよ。　俺はスーパーマンでもなければ、　魔法使いでもないんだ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "そうだよ。　俺はスーパーマンでもなければ、　魔法使いでもないんだ。" timeout 60.0
        assert "そうだよ。　俺はスーパーマンでもなければ、　魔法使いでもないんだ。"
    testcase d_0898:
        description "chapters/4/script-ch4_6.rpy:1064 そうだなぁ。　ただの常識知らずってところかな？"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "そうだなぁ。　ただの常識知らずってところかな？" timeout 60.0
        assert "そうだなぁ。　ただの常識知らずってところかな？"
    testcase d_0899:
        description "chapters/4/script-ch4_6.rpy:1069 常識知らず……ですか。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "常識知らず……ですか。" timeout 60.0
        assert "常識知らず……ですか。"
    testcase d_0900:
        description "chapters/4/script-ch4_6.rpy:1084 俺の世界だったら普通かな？　まぁ、まだ身分制度が残ってる　ところもあるけど、大体普通のこ"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "俺の世界だったら普通かな？　まぁ、まだ身分制度が残ってる　ところもあるけど、大体普通のことだよ。" timeout 60.0
        assert "俺の世界だったら普通かな？　まぁ、まだ身分制度が残ってる　ところもあるけど、大体普通のことだよ。"
    testcase d_0901:
        description "chapters/4/script-ch4_6.rpy:1089 そうなんですか……。　サイトさんの世界に生まれてみたかったです。　きっとすばらしい世界な"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "そうなんですか……。　サイトさんの世界に生まれてみたかったです。　きっとすばらしい世界なんでしょうね？" timeout 60.0
        assert "そうなんですか……。　サイトさんの世界に生まれてみたかったです。　きっとすばらしい世界なんでしょうね？"
    testcase d_0902:
        description "chapters/4/script-ch4_6.rpy:1095 そうかな？　俺の世界は俺の世界で、別の問題はあるよ。　問題があるのは、どこでも同じだと思"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "そうかな？　俺の世界は俺の世界で、別の問題はあるよ。　問題があるのは、どこでも同じだと思うんだ。" timeout 60.0
        assert "そうかな？　俺の世界は俺の世界で、別の問題はあるよ。　問題があるのは、どこでも同じだと思うんだ。"
    testcase d_0903:
        description "chapters/4/script-ch4_6.rpy:1100 どこでも同じ……ですか。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "どこでも同じ……ですか。" timeout 60.0
        assert "どこでも同じ……ですか。"
    testcase d_0904:
        description "chapters/4/script-ch4_6.rpy:1115 ルイズの力があったからだと思う。　正直、ここまで生きてこれたのも、　ルイズの力があるから"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "ルイズの力があったからだと思う。　正直、ここまで生きてこれたのも、　ルイズの力があるからだし。" timeout 60.0
        assert "ルイズの力があったからだと思う。　正直、ここまで生きてこれたのも、　ルイズの力があるからだし。"
    testcase d_0905:
        description "chapters/4/script-ch4_6.rpy:1120 ミス・ヴァリエールの力……ですか。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "ミス・ヴァリエールの力……ですか。" timeout 60.0
        assert "ミス・ヴァリエールの力……ですか。"
    testcase d_0906:
        description "chapters/4/script-ch4_6.rpy:1134 でも、シエスタだって、　すごい力を持ってるんだぜ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "でも、シエスタだって、　すごい力を持ってるんだぜ。" timeout 60.0
        assert "でも、シエスタだって、　すごい力を持ってるんだぜ。"
    testcase d_0907:
        description "chapters/4/script-ch4_6.rpy:1139 ホント?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0908:
        description "chapters/4/script-ch4_6.rpy:1144 笑顔。　それはもう、魅力たっぷりだよ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "笑顔。　それはもう、魅力たっぷりだよ。" timeout 60.0
        assert "笑顔。　それはもう、魅力たっぷりだよ。"
    testcase d_0909:
        description "chapters/4/script-ch4_6.rpy:1147 そうなんですか?"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "そうなんですか?" timeout 60.0
        assert "そうなんですか?"
    testcase d_0910:
        description "chapters/4/script-ch4_6.rpy:1152 自信もっていいよ。　俺が保証する。　シエスタの笑顔は世界一だって。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "自信もっていいよ。　俺が保証する。　シエスタの笑顔は世界一だって。" timeout 60.0
        assert "自信もっていいよ。　俺が保証する。　シエスタの笑顔は世界一だって。"
    testcase d_0911:
        description "chapters/4/script-ch4_6.rpy:1157 まぁ……、サイトさんったら。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "まぁ……、サイトさんったら。" timeout 60.0
        assert "まぁ……、サイトさんったら。"
    testcase d_0912:
        description "chapters/4/script-ch4_6.rpy:1162 身分なんて気にしなくたって、　シエスタはすごいものを持ってるんだから、　安心していいよ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "身分なんて気にしなくたって、　シエスタはすごいものを持ってるんだから、　安心していいよ。" timeout 60.0
        assert "身分なんて気にしなくたって、　シエスタはすごいものを持ってるんだから、　安心していいよ。"
    testcase d_0913:
        description "chapters/4/script-ch4_6.rpy:1167 絶対に幸せになれる。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "絶対に幸せになれる。" timeout 60.0
        assert "絶対に幸せになれる。"
    testcase d_0914:
        description "chapters/4/script-ch4_6.rpy:1172 はい、分かりました。　ありがとうございます。"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until "はい、分かりました。　ありがとうございます。" timeout 60.0
        assert "はい、分かりました。　ありがとうございます。"
    testcase d_0915:
        description "chapters/4/script-ch4_6.rpy:1198 アーアアアーアアアー。　アーアーアーアー。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "アーアアアーアアアー。　アーアーアーアー。" timeout 60.0
        assert "アーアアアーアアアー。　アーアーアーアー。"
    testcase d_0916:
        description "chapters/4/script-ch4_6.rpy:1203 春奈？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "春奈？" timeout 60.0
        assert "春奈？"
    testcase d_0917:
        description "chapters/4/script-ch4_6.rpy:1215 きゃっ。　平賀くん。　そこにいたんだ……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "きゃっ。　平賀くん。　そこにいたんだ……。" timeout 60.0
        assert "きゃっ。　平賀くん。　そこにいたんだ……。"
    testcase d_0918:
        description "chapters/4/script-ch4_6.rpy:1223 ちょっと、様子を見に来たんだけど。　……邪魔だったかな？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "ちょっと、様子を見に来たんだけど。　……邪魔だったかな？" timeout 60.0
        assert "ちょっと、様子を見に来たんだけど。　……邪魔だったかな？"
    testcase d_0919:
        description "chapters/4/script-ch4_6.rpy:1226 ううん。　大丈夫だよ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "ううん。　大丈夫だよ。" timeout 60.0
        assert "ううん。　大丈夫だよ。"
    testcase d_0920:
        description "chapters/4/script-ch4_6.rpy:1229 それで、なんの曲を歌ってたの？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "それで、なんの曲を歌ってたの？" timeout 60.0
        assert "それで、なんの曲を歌ってたの？"
    testcase d_0921:
        description "chapters/4/script-ch4_6.rpy:1232 今度の部活で歌うはずだった曲。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "今度の部活で歌うはずだった曲。" timeout 60.0
        assert "今度の部活で歌うはずだった曲。"
    testcase d_0922:
        description "chapters/4/script-ch4_6.rpy:1237 でも、平賀くんに聞かれるとは　思ってなかったから……。　ちょっと恥ずかしいな。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "でも、平賀くんに聞かれるとは　思ってなかったから……。　ちょっと恥ずかしいな。" timeout 60.0
        assert "でも、平賀くんに聞かれるとは　思ってなかったから……。　ちょっと恥ずかしいな。"
    testcase d_0923:
        description "chapters/4/script-ch4_6.rpy:1242 いや、うまかったよ。　ほら、俺、全然歌が駄目だし。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "いや、うまかったよ。　ほら、俺、全然歌が駄目だし。" timeout 60.0
        assert "いや、うまかったよ。　ほら、俺、全然歌が駄目だし。"
    testcase d_0924:
        description "chapters/4/script-ch4_6.rpy:1245 そんなことないよぅ……。　もう、恥ずかしいなぁ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "そんなことないよぅ……。　もう、恥ずかしいなぁ。" timeout 60.0
        assert "そんなことないよぅ……。　もう、恥ずかしいなぁ。"
    testcase d_0925:
        description "chapters/4/script-ch4_6.rpy:1250 春奈って合唱部だったんだ？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "春奈って合唱部だったんだ？" timeout 60.0
        assert "春奈って合唱部だったんだ？"
    testcase d_0926:
        description "chapters/4/script-ch4_6.rpy:1255 うん、そう。　でも、メインメンバーになれるほど　上手ではないかな？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "うん、そう。　でも、メインメンバーになれるほど　上手ではないかな？" timeout 60.0
        assert "うん、そう。　でも、メインメンバーになれるほど　上手ではないかな？"
    testcase d_0927:
        description "chapters/4/script-ch4_6.rpy:1260 そうかなぁ。　俺だったら、絶対メインメンバーに　入れると思うけどなぁ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "そうかなぁ。　俺だったら、絶対メインメンバーに　入れると思うけどなぁ。" timeout 60.0
        assert "そうかなぁ。　俺だったら、絶対メインメンバーに　入れると思うけどなぁ。"
    testcase d_0928:
        description "chapters/4/script-ch4_6.rpy:1265 ありがとう、平賀くん。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "ありがとう、平賀くん。" timeout 60.0
        assert "ありがとう、平賀くん。"
    testcase d_0929:
        description "chapters/4/script-ch4_6.rpy:1270 合唱って大会があるの？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "合唱って大会があるの？" timeout 60.0
        assert "合唱って大会があるの？"
    testcase d_0930:
        description "chapters/4/script-ch4_6.rpy:1275 うん、大会はいくつかあるよ。　大きな大会だと、地区大会があって、　県大会があって、全国大"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "うん、大会はいくつかあるよ。　大きな大会だと、地区大会があって、　県大会があって、全国大会があるの。" timeout 60.0
        assert "うん、大会はいくつかあるよ。　大きな大会だと、地区大会があって、　県大会があって、全国大会があるの。"
    testcase d_0931:
        description "chapters/4/script-ch4_6.rpy:1278 へー、運動部みたいだな。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "へー、運動部みたいだな。" timeout 60.0
        assert "へー、運動部みたいだな。"
    testcase d_0932:
        description "chapters/4/script-ch4_6.rpy:1281 もちろん、小さい大会もあるけど、　大抵は大きな大会を目標に頑張ってる　って感じかな？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "もちろん、小さい大会もあるけど、　大抵は大きな大会を目標に頑張ってる　って感じかな？" timeout 60.0
        assert "もちろん、小さい大会もあるけど、　大抵は大きな大会を目標に頑張ってる　って感じかな？"
    testcase d_0933:
        description "chapters/4/script-ch4_6.rpy:1286 でも、今年の大会の参加は、無理だよね……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "でも、今年の大会の参加は、無理だよね……。" timeout 60.0
        assert "でも、今年の大会の参加は、無理だよね……。"
    testcase d_0934:
        description "chapters/4/script-ch4_6.rpy:1296 そ、そうだ。　春奈ってカラオケに行くの？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "そ、そうだ。　春奈ってカラオケに行くの？" timeout 60.0
        assert "そ、そうだ。　春奈ってカラオケに行くの？"
    testcase d_0935:
        description "chapters/4/script-ch4_6.rpy:1301 カラオケ？　うーん、たまに……かな。　平賀くんは？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "カラオケ？　うーん、たまに……かな。　平賀くんは？" timeout 60.0
        assert "カラオケ？　うーん、たまに……かな。　平賀くんは？"
    testcase d_0936:
        description "chapters/4/script-ch4_6.rpy:1306 俺もたまに……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "俺もたまに……。" timeout 60.0
        assert "俺もたまに……。"
    testcase d_0937:
        description "chapters/4/script-ch4_6.rpy:1309 平賀くんはどんな歌を歌うの？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "平賀くんはどんな歌を歌うの？" timeout 60.0
        assert "平賀くんはどんな歌を歌うの？"
    testcase d_0938:
        description "chapters/4/script-ch4_6.rpy:1314 そうだなぁ……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "そうだなぁ……。" timeout 60.0
        assert "そうだなぁ……。"
    testcase d_0939:
        description "chapters/4/script-ch4_6.rpy:1330 やっぱり邦楽かなぁ。　みんなで盛り上がれる歌が多いしね。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "やっぱり邦楽かなぁ。　みんなで盛り上がれる歌が多いしね。" timeout 60.0
        assert "やっぱり邦楽かなぁ。　みんなで盛り上がれる歌が多いしね。"
    testcase d_0940:
        description "chapters/4/script-ch4_6.rpy:1335 ふーん、そうなんだ。　私、流行の歌ってどうもついていけなくって。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "ふーん、そうなんだ。　私、流行の歌ってどうもついていけなくって。" timeout 60.0
        assert "ふーん、そうなんだ。　私、流行の歌ってどうもついていけなくって。"
    testcase d_0941:
        description "chapters/4/script-ch4_6.rpy:1340 コンビニだったら有線で曲が流れるし、　それを聞いてれば自然と覚えるって。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "コンビニだったら有線で曲が流れるし、　それを聞いてれば自然と覚えるって。" timeout 60.0
        assert "コンビニだったら有線で曲が流れるし、　それを聞いてれば自然と覚えるって。"
    testcase d_0942:
        description "chapters/4/script-ch4_6.rpy:1345 へー。　それは生活の知恵だね。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "へー。　それは生活の知恵だね。" timeout 60.0
        assert "へー。　それは生活の知恵だね。"
    testcase d_0943:
        description "chapters/4/script-ch4_6.rpy:1350 はははっ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "はははっ。" timeout 60.0
        assert "はははっ。"
    testcase d_0944:
        description "chapters/4/script-ch4_6.rpy:1365 実は洋楽を歌ってるんだ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "実は洋楽を歌ってるんだ。" timeout 60.0
        assert "実は洋楽を歌ってるんだ。"
    testcase d_0945:
        description "chapters/4/script-ch4_6.rpy:1370 え、英語で歌うんだよね。　平賀くん、英語得意なんだ？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "え、英語で歌うんだよね。　平賀くん、英語得意なんだ？" timeout 60.0
        assert "え、英語で歌うんだよね。　平賀くん、英語得意なんだ？"
    testcase d_0946:
        description "chapters/4/script-ch4_6.rpy:1376 いやー。　意味はそれっぽく理解してるつもりだけど……、"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "いやー。　意味はそれっぽく理解してるつもりだけど……、" timeout 60.0
        assert "いやー。　意味はそれっぽく理解してるつもりだけど……、"
    testcase d_0947:
        description "chapters/4/script-ch4_6.rpy:1381 結局はイントネーションをまねしながら、　それっぽく歌ってるだけかな？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "結局はイントネーションをまねしながら、　それっぽく歌ってるだけかな？" timeout 60.0
        assert "結局はイントネーションをまねしながら、　それっぽく歌ってるだけかな？"
    testcase d_0948:
        description "chapters/4/script-ch4_6.rpy:1386 それでもすごいよ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "それでもすごいよ。" timeout 60.0
        assert "それでもすごいよ。"
    testcase d_0949:
        description "chapters/4/script-ch4_6.rpy:1400 実は聞いてるのがほとんど。　あまり歌ってないなぁ……。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "実は聞いてるのがほとんど。　あまり歌ってないなぁ……。" timeout 60.0
        assert "実は聞いてるのがほとんど。　あまり歌ってないなぁ……。"
    testcase d_0950:
        description "chapters/4/script-ch4_6.rpy:1405 それってもったいないよ。　せっかく歌いに来たんだし。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "それってもったいないよ。　せっかく歌いに来たんだし。" timeout 60.0
        assert "それってもったいないよ。　せっかく歌いに来たんだし。"
    testcase d_0951:
        description "chapters/4/script-ch4_6.rpy:1411 歌ってどうも自信がなくて。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "歌ってどうも自信がなくて。" timeout 60.0
        assert "歌ってどうも自信がなくて。"
    testcase d_0952:
        description "chapters/4/script-ch4_6.rpy:1416 他人に合わせて歌うことから始めれば、　音感がついてくるっていうよ。　一緒に歌ってみるのは"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "他人に合わせて歌うことから始めれば、　音感がついてくるっていうよ。　一緒に歌ってみるのはどうかな？" timeout 60.0
        assert "他人に合わせて歌うことから始めれば、　音感がついてくるっていうよ。　一緒に歌ってみるのはどうかな？"
    testcase d_0953:
        description "chapters/4/script-ch4_6.rpy:1435 平賀くん。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "平賀くん。" timeout 60.0
        assert "平賀くん。"
    testcase d_0954:
        description "chapters/4/script-ch4_6.rpy:1440 うん？"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "うん？" timeout 60.0
        assert "うん？"
    testcase d_0955:
        description "chapters/4/script-ch4_6.rpy:1445 日本に帰れたら、一緒にカラオケ行こうね。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "日本に帰れたら、一緒にカラオケ行こうね。" timeout 60.0
        assert "日本に帰れたら、一緒にカラオケ行こうね。"
    testcase d_0956:
        description "chapters/4/script-ch4_6.rpy:1450 ああ。　絶対行こうな。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "ああ。　絶対行こうな。" timeout 60.0
        assert "ああ。　絶対行こうな。"
    testcase d_0957:
        description "chapters/4/script-ch4_6.rpy:1453 うん。　約束だよ。"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until "うん。　約束だよ。" timeout 60.0
        assert "うん。　約束だよ。"
    testcase d_0958:
        description "chapters/4/script-ch4_6.rpy:1481 ……う～ん。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "……う～ん。" timeout 60.0
        assert "……う～ん。"
    testcase d_0959:
        description "chapters/4/script-ch4_6.rpy:1487 どうした、相棒？　同じところをぐるぐる回って。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "どうした、相棒？　同じところをぐるぐる回って。" timeout 60.0
        assert "どうした、相棒？　同じところをぐるぐる回って。"
    testcase d_0960:
        description "chapters/4/script-ch4_6.rpy:1492 自分の部屋にたどり着けない……。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "自分の部屋にたどり着けない……。" timeout 60.0
        assert "自分の部屋にたどり着けない……。"
    testcase d_0961:
        description "chapters/4/script-ch4_6.rpy:1497 おいおいおいおいっ。　相棒、そりゃいくらなんでも情けなさすぎだろ。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "おいおいおいおいっ。　相棒、そりゃいくらなんでも情けなさすぎだろ。" timeout 60.0
        assert "おいおいおいおいっ。　相棒、そりゃいくらなんでも情けなさすぎだろ。"
    testcase d_0962:
        description "chapters/4/script-ch4_6.rpy:1502 そいじゃあ、どこかそこいら辺で　野宿でもすっか？　朝になれば、誰かが拾ってくれるだろ？"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "そいじゃあ、どこかそこいら辺で　野宿でもすっか？　朝になれば、誰かが拾ってくれるだろ？" timeout 60.0
        assert "そいじゃあ、どこかそこいら辺で　野宿でもすっか？　朝になれば、誰かが拾ってくれるだろ？"
    testcase d_0963:
        description "chapters/4/script-ch4_6.rpy:1507 冗談じゃねーって。　せっかくベッドも用意してもらったのに、　野宿なんてありえないだろ？"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "冗談じゃねーって。　せっかくベッドも用意してもらったのに、　野宿なんてありえないだろ？" timeout 60.0
        assert "冗談じゃねーって。　せっかくベッドも用意してもらったのに、　野宿なんてありえないだろ？"
    testcase d_0964:
        description "chapters/4/script-ch4_6.rpy:1516 あら……その声はっ……。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "あら……その声はっ……。" timeout 60.0
        assert "あら……その声はっ……。"
    testcase d_0965:
        description "chapters/4/script-ch4_6.rpy:1521 へ?"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0966:
        description "chapters/4/script-ch4_6.rpy:1527 まぁ、やっぱり！　こんばんは、使い魔さん。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "まぁ、やっぱり！　こんばんは、使い魔さん。" timeout 60.0
        assert "まぁ、やっぱり！　こんばんは、使い魔さん。"
    testcase d_0967:
        description "chapters/4/script-ch4_6.rpy:1533 こんばんは、お姫さま。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "こんばんは、お姫さま。" timeout 60.0
        assert "こんばんは、お姫さま。"
    testcase d_0968:
        description "chapters/4/script-ch4_6.rpy:1538 どうしたんですか？　こんな夜更けに城内を歩いてるなんて。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "どうしたんですか？　こんな夜更けに城内を歩いてるなんて。" timeout 60.0
        assert "どうしたんですか？　こんな夜更けに城内を歩いてるなんて。"
    testcase d_0969:
        description "chapters/4/script-ch4_6.rpy:1543 いえ、その、あの。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "いえ、その、あの。" timeout 60.0
        assert "いえ、その、あの。"
    testcase d_0970:
        description "chapters/4/script-ch4_6.rpy:1548 聞いてくださいよ、女王陛下。　あわれな相棒が、城の中で迷子に　なっちまったみたいなんです"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "聞いてくださいよ、女王陛下。　あわれな相棒が、城の中で迷子に　なっちまったみたいなんです。" timeout 60.0
        assert "聞いてくださいよ、女王陛下。　あわれな相棒が、城の中で迷子に　なっちまったみたいなんです。"
    testcase d_0971:
        description "chapters/4/script-ch4_6.rpy:1553 あらあら。　この剣はしゃべるのかしら？"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "あらあら。　この剣はしゃべるのかしら？" timeout 60.0
        assert "あらあら。　この剣はしゃべるのかしら？"
    testcase d_0972:
        description "chapters/4/script-ch4_6.rpy:1558 俺っちに気をかけてくれるとは　なんとすばらしい。　デルフリンガーと申します。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "俺っちに気をかけてくれるとは　なんとすばらしい。　デルフリンガーと申します。" timeout 60.0
        assert "俺っちに気をかけてくれるとは　なんとすばらしい。　デルフリンガーと申します。"
    testcase d_0973:
        description "chapters/4/script-ch4_6.rpy:1565 こら！　デルフ、余計なことを言うなって。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "こら！　デルフ、余計なことを言うなって。" timeout 60.0
        assert "こら！　デルフ、余計なことを言うなって。"
    testcase d_0974:
        description "chapters/4/script-ch4_6.rpy:1570 まあ、ルイズの周りは面白い人が多くて、　うらやましいです。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "まあ、ルイズの周りは面白い人が多くて、　うらやましいです。" timeout 60.0
        assert "まあ、ルイズの周りは面白い人が多くて、　うらやましいです。"
    testcase d_0975:
        description "chapters/4/script-ch4_6.rpy:1575 分かりました。　それでは案内しますわ。　ちゃんと、わたくしに付いてきてくださいね？"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "分かりました。　それでは案内しますわ。　ちゃんと、わたくしに付いてきてくださいね？" timeout 60.0
        assert "分かりました。　それでは案内しますわ。　ちゃんと、わたくしに付いてきてくださいね？"
    testcase d_0976:
        description "chapters/4/script-ch4_6.rpy:1580 は、はい。　よろしくお願いします。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "は、はい。　よろしくお願いします。" timeout 60.0
        assert "は、はい。　よろしくお願いします。"
    testcase d_0977:
        description "chapters/4/script-ch4_6.rpy:1603 使い魔さん。　ルイズは、ああ見えて誰かが　支えてあげないといけない弱い子だから。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "使い魔さん。　ルイズは、ああ見えて誰かが　支えてあげないといけない弱い子だから。" timeout 60.0
        assert "使い魔さん。　ルイズは、ああ見えて誰かが　支えてあげないといけない弱い子だから。"
    testcase d_0978:
        description "chapters/4/script-ch4_6.rpy:1608 ルイズとは、これからも仲良くしてやって　くださいね？"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "ルイズとは、これからも仲良くしてやって　くださいね？" timeout 60.0
        assert "ルイズとは、これからも仲良くしてやって　くださいね？"
    testcase d_0979:
        description "chapters/4/script-ch4_6.rpy:1613 ……あのルイズが、ですか？　ふーん、どう見ても弱い子には見えないけど。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "……あのルイズが、ですか？　ふーん、どう見ても弱い子には見えないけど。" timeout 60.0
        assert "……あのルイズが、ですか？　ふーん、どう見ても弱い子には見えないけど。"
    testcase d_0980:
        description "chapters/4/script-ch4_6.rpy:1618 本当です。　正直、虚無の力を手にして戸惑っている姿が　見て分かります。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "本当です。　正直、虚無の力を手にして戸惑っている姿が　見て分かります。" timeout 60.0
        assert "本当です。　正直、虚無の力を手にして戸惑っている姿が　見て分かります。"
    testcase d_0981:
        description "chapters/4/script-ch4_6.rpy:1623 ルイズは自らあまり言いませんが、　本当は日々不安と戦ってるはずなのです。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "ルイズは自らあまり言いませんが、　本当は日々不安と戦ってるはずなのです。" timeout 60.0
        assert "ルイズは自らあまり言いませんが、　本当は日々不安と戦ってるはずなのです。"
    testcase d_0982:
        description "chapters/4/script-ch4_6.rpy:1628 分かりました。　お姫さまがそこまでいうのなら、信じる……　ようにしたいなぁ……。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "分かりました。　お姫さまがそこまでいうのなら、信じる……　ようにしたいなぁ……。" timeout 60.0
        assert "分かりました。　お姫さまがそこまでいうのなら、信じる……　ようにしたいなぁ……。"
    testcase d_0983:
        description "chapters/4/script-ch4_6.rpy:1633 まぁ、使い魔さんって正直なんですね。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "まぁ、使い魔さんって正直なんですね。" timeout 60.0
        assert "まぁ、使い魔さんって正直なんですね。"
    testcase d_0984:
        description "chapters/4/script-ch4_6.rpy:1638 いやぁ……。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "いやぁ……。" timeout 60.0
        assert "いやぁ……。"
    testcase d_0985:
        description "chapters/4/script-ch4_6.rpy:1643 ルイズはうらやましいです。　こんな優しい使い魔さんが居てくれて。　わたくしはいつも１人ぼ"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "ルイズはうらやましいです。　こんな優しい使い魔さんが居てくれて。　わたくしはいつも１人ぼっち……。" timeout 60.0
        assert "ルイズはうらやましいです。　こんな優しい使い魔さんが居てくれて。　わたくしはいつも１人ぼっち……。"
    testcase d_0986:
        description "chapters/4/script-ch4_6.rpy:1648 え？　他に友達はいないんですか？"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "え？　他に友達はいないんですか？" timeout 60.0
        assert "え？　他に友達はいないんですか？"
    testcase d_0987:
        description "chapters/4/script-ch4_6.rpy:1653 ええ。　女王ともなると、臣下も含めて、周りのすべてが　敵のようなものですから。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "ええ。　女王ともなると、臣下も含めて、周りのすべてが　敵のようなものですから。" timeout 60.0
        assert "ええ。　女王ともなると、臣下も含めて、周りのすべてが　敵のようなものですから。"
    testcase d_0988:
        description "chapters/4/script-ch4_6.rpy:1656 せめて、気を許せる話し相手でもいれば　気も紛れる事だって、多々あるのですけどね。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "せめて、気を許せる話し相手でもいれば　気も紛れる事だって、多々あるのですけどね。" timeout 60.0
        assert "せめて、気を許せる話し相手でもいれば　気も紛れる事だって、多々あるのですけどね。"
    testcase d_0989:
        description "chapters/4/script-ch4_6.rpy:1661 すべてが敵……かぁ。　なんだかお姫さまも楽じゃないなぁって、　気がしてきますよ。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "すべてが敵……かぁ。　なんだかお姫さまも楽じゃないなぁって、　気がしてきますよ。" timeout 60.0
        assert "すべてが敵……かぁ。　なんだかお姫さまも楽じゃないなぁって、　気がしてきますよ。"
    testcase d_0990:
        description "chapters/4/script-ch4_6.rpy:1666 幼き頃、遊戯にいそしんでいた記憶も　どこかにかすんでしまう程に、　日々がめまぐるしく変わ"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "幼き頃、遊戯にいそしんでいた記憶も　どこかにかすんでしまう程に、　日々がめまぐるしく変わっているのです。" timeout 60.0
        assert "幼き頃、遊戯にいそしんでいた記憶も　どこかにかすんでしまう程に、　日々がめまぐるしく変わっているのです。"
    testcase d_0991:
        description "chapters/4/script-ch4_6.rpy:1671 こんな事をあなたに対して言ったところで、　何にもならないんですけどね。　ごめんなさい、な"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "こんな事をあなたに対して言ったところで、　何にもならないんですけどね。　ごめんなさい、なんだか愚痴っぽくて。" timeout 60.0
        assert "こんな事をあなたに対して言ったところで、　何にもならないんですけどね。　ごめんなさい、なんだか愚痴っぽくて。"
    testcase d_0992:
        description "chapters/4/script-ch4_6.rpy:1689 俺はその、少なくともお姫さまの味方ですから。　何か困ったことがあったら、お力になれますよ"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "俺はその、少なくともお姫さまの味方ですから。　何か困ったことがあったら、お力になれますよ？" timeout 60.0
        assert "俺はその、少なくともお姫さまの味方ですから。　何か困ったことがあったら、お力になれますよ？"
    testcase d_0993:
        description "chapters/4/script-ch4_6.rpy:1694 たぶん、ルイズもそう思っているはずです。　少なくとも、俺はそう信じていますし。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "たぶん、ルイズもそう思っているはずです。　少なくとも、俺はそう信じていますし。" timeout 60.0
        assert "たぶん、ルイズもそう思っているはずです。　少なくとも、俺はそう信じていますし。"
    testcase d_0994:
        description "chapters/4/script-ch4_6.rpy:1699 まぁ、ありがとうございますっ！"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "まぁ、ありがとうございますっ！" timeout 60.0
        assert "まぁ、ありがとうございますっ！"
    testcase d_0995:
        description "chapters/4/script-ch4_6.rpy:1705 でも、使い魔さんに、このとりとめのない話を　聞いていただいただけでも、　随分と気持ちが楽"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "でも、使い魔さんに、このとりとめのない話を　聞いていただいただけでも、　随分と気持ちが楽になりました。" timeout 60.0
        assert "でも、使い魔さんに、このとりとめのない話を　聞いていただいただけでも、　随分と気持ちが楽になりました。"
    testcase d_0996:
        description "chapters/4/script-ch4_6.rpy:1710 そうですか……。　でも、お姫さまが喜んでくれたのならそれで　充分です。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "そうですか……。　でも、お姫さまが喜んでくれたのならそれで　充分です。" timeout 60.0
        assert "そうですか……。　でも、お姫さまが喜んでくれたのならそれで　充分です。"
    testcase d_0997:
        description "chapters/4/script-ch4_6.rpy:1724 ルイズの事を、お姫さまの側近に置いてあげる　というのではダメなんですか？"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "ルイズの事を、お姫さまの側近に置いてあげる　というのではダメなんですか？" timeout 60.0
        assert "ルイズの事を、お姫さまの側近に置いてあげる　というのではダメなんですか？"
    testcase d_0998:
        description "chapters/4/script-ch4_6.rpy:1729 ……本当はそうしたくて仕方がないのですけど。　それは余りにもわたくしの身勝手　というもの"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "……本当はそうしたくて仕方がないのですけど。　それは余りにもわたくしの身勝手　というものです。" timeout 60.0
        assert "……本当はそうしたくて仕方がないのですけど。　それは余りにもわたくしの身勝手　というものです。"
    testcase d_0999:
        description "chapters/4/script-ch4_6.rpy:1734 ルイズには、自由に生活して欲しいのです。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "ルイズには、自由に生活して欲しいのです。" timeout 60.0
        assert "ルイズには、自由に生活して欲しいのです。"
    testcase d_1000:
        description "chapters/4/script-ch4_6.rpy:1739 こうして日々、石壁と魔法の檻に囚われた生活を　ルイズにもさせるなんて、　わたくしにはとて"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "こうして日々、石壁と魔法の檻に囚われた生活を　ルイズにもさせるなんて、　わたくしにはとてもできませんから。" timeout 60.0
        assert "こうして日々、石壁と魔法の檻に囚われた生活を　ルイズにもさせるなんて、　わたくしにはとてもできませんから。"
    testcase d_1001:
        description "chapters/4/script-ch4_6.rpy:1744 そうか。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "そうか。" timeout 60.0
        assert "そうか。"
    testcase d_1002:
        description "chapters/4/script-ch4_6.rpy:1759 俺が言うのも何ですけど、　それはお姫さま自身の考え方次第　じゃないですか？"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "俺が言うのも何ですけど、　それはお姫さま自身の考え方次第　じゃないですか？" timeout 60.0
        assert "俺が言うのも何ですけど、　それはお姫さま自身の考え方次第　じゃないですか？"
    testcase d_1003:
        description "chapters/4/script-ch4_6.rpy:1763 考え方次第……ですか？"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "考え方次第……ですか？" timeout 60.0
        assert "考え方次第……ですか？"
    testcase d_1004:
        description "chapters/4/script-ch4_6.rpy:1768 お姫さまから近寄っていかないと、　いつまでも周りは敵のままじゃないかと　思うんです。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "お姫さまから近寄っていかないと、　いつまでも周りは敵のままじゃないかと　思うんです。" timeout 60.0
        assert "お姫さまから近寄っていかないと、　いつまでも周りは敵のままじゃないかと　思うんです。"
    testcase d_1005:
        description "chapters/4/script-ch4_6.rpy:1779 そりゃ、俺はお姫さまじゃないから、　何が原因なのかは分かりませんけど。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "そりゃ、俺はお姫さまじゃないから、　何が原因なのかは分かりませんけど。" timeout 60.0
        assert "そりゃ、俺はお姫さまじゃないから、　何が原因なのかは分かりませんけど。"
    testcase d_1006:
        description "chapters/4/script-ch4_6.rpy:1784 でも、少なくとも前の戦争で戦ってくれた　人達は、お姫さまのために戦ってくれた　はずです。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "でも、少なくとも前の戦争で戦ってくれた　人達は、お姫さまのために戦ってくれた　はずです。" timeout 60.0
        assert "でも、少なくとも前の戦争で戦ってくれた　人達は、お姫さまのために戦ってくれた　はずです。"
    testcase d_1007:
        description "chapters/4/script-ch4_6.rpy:1789 すいません。　何言ってるんだか俺にも分からないや。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "すいません。　何言ってるんだか俺にも分からないや。" timeout 60.0
        assert "すいません。　何言ってるんだか俺にも分からないや。"
    testcase d_1008:
        description "chapters/4/script-ch4_6.rpy:1794 いいえ。　その気持ち、確かにいただきました。　わたくしも頑張らなければなりませんね。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "いいえ。　その気持ち、確かにいただきました。　わたくしも頑張らなければなりませんね。" timeout 60.0
        assert "いいえ。　その気持ち、確かにいただきました。　わたくしも頑張らなければなりませんね。"
    testcase d_1009:
        description "chapters/4/script-ch4_6.rpy:1805 あ、着きましたね。　ここが使い魔さんのお部屋です。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "あ、着きましたね。　ここが使い魔さんのお部屋です。" timeout 60.0
        assert "あ、着きましたね。　ここが使い魔さんのお部屋です。"
    testcase d_1010:
        description "chapters/4/script-ch4_6.rpy:1810 あれ、もう着いたんですか。　……俺、なんであんなに迷ってたんだろ？"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "あれ、もう着いたんですか。　……俺、なんであんなに迷ってたんだろ？" timeout 60.0
        assert "あれ、もう着いたんですか。　……俺、なんであんなに迷ってたんだろ？"
    testcase d_1011:
        description "chapters/4/script-ch4_6.rpy:1815 はぁ～あ、情けねぇこった。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "はぁ～あ、情けねぇこった。" timeout 60.0
        assert "はぁ～あ、情けねぇこった。"
    testcase d_1012:
        description "chapters/4/script-ch4_6.rpy:1822 ふふ、お城の中は似たような場所が　多いですから、仕方ありませんよ。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "ふふ、お城の中は似たような場所が　多いですから、仕方ありませんよ。" timeout 60.0
        assert "ふふ、お城の中は似たような場所が　多いですから、仕方ありませんよ。"
    testcase d_1013:
        description "chapters/4/script-ch4_6.rpy:1827 それでは使い魔さん、おやすみなさい。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "それでは使い魔さん、おやすみなさい。" timeout 60.0
        assert "それでは使い魔さん、おやすみなさい。"
    testcase d_1014:
        description "chapters/4/script-ch4_6.rpy:1832 どうもありがとうございました。　おやすみなさい、お姫さま。"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until "どうもありがとうございました。　おやすみなさい、お姫さま。" timeout 60.0
        assert "どうもありがとうございました。　おやすみなさい、お姫さま。"
