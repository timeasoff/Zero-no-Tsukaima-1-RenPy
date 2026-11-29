# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава 5.
testsuite qa_i18n_dialog_japanese_ch5:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/5/script-ch5_1.rpy:74 ん、ん～～っ！　いいお天気！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ん、ん～～っ！　いいお天気！" timeout 60.0
        assert "ん、ん～～っ！　いいお天気！"
    testcase d_0001:
        description "chapters/5/script-ch5_1.rpy:77 今日も一日良い日でありますように。　って思ったのに……。　……ううっ、結局３人で寝てる…"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "今日も一日良い日でありますように。　って思ったのに……。　……ううっ、結局３人で寝てる……。" timeout 60.0
        assert "今日も一日良い日でありますように。　って思ったのに……。　……ううっ、結局３人で寝てる……。"
    testcase d_0002:
        description "chapters/5/script-ch5_1.rpy:87 ルイズさんや、シエスタさんも、　朝から平賀くんにベタベタしちゃって！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ルイズさんや、シエスタさんも、　朝から平賀くんにベタベタしちゃって！" timeout 60.0
        assert "ルイズさんや、シエスタさんも、　朝から平賀くんにベタベタしちゃって！"
    testcase d_0003:
        description "chapters/5/script-ch5_1.rpy:90 ……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0004:
        description "chapters/5/script-ch5_1.rpy:93 うらやましいなぁ…。　私も入ってみようかな。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "うらやましいなぁ…。　私も入ってみようかな。" timeout 60.0
        assert "うらやましいなぁ…。　私も入ってみようかな。"
    testcase d_0005:
        description "chapters/5/script-ch5_1.rpy:96 まずはシエスタさんを横にずらしてっと。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "まずはシエスタさんを横にずらしてっと。" timeout 60.0
        assert "まずはシエスタさんを横にずらしてっと。"
    testcase d_0006:
        description "chapters/5/script-ch5_1.rpy:102 あ、あら、シエスタさん。　起きていたんですか？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "あ、あら、シエスタさん。　起きていたんですか？" timeout 60.0
        assert "あ、あら、シエスタさん。　起きていたんですか？"
    testcase d_0007:
        description "chapters/5/script-ch5_1.rpy:108 くっ。　なら、ルイズさんを……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "くっ。　なら、ルイズさんを……。" timeout 60.0
        assert "くっ。　なら、ルイズさんを……。"
    testcase d_0008:
        description "chapters/5/script-ch5_1.rpy:114 え、ルイズさんも起きてたんですか？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "え、ルイズさんも起きてたんですか？" timeout 60.0
        assert "え、ルイズさんも起きてたんですか？"
    testcase d_0009:
        description "chapters/5/script-ch5_1.rpy:132 ま、負けないもん。　明日こそは平賀くんの隣に寝てみるんだから！　……勇気が出たらね。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ま、負けないもん。　明日こそは平賀くんの隣に寝てみるんだから！　……勇気が出たらね。" timeout 60.0
        assert "ま、負けないもん。　明日こそは平賀くんの隣に寝てみるんだから！　……勇気が出たらね。"
    testcase d_0010:
        description "chapters/5/script-ch5_1.rpy:150 今日からさっそく調査開始ね！　あのにっくき爆弾使いを捕まえて　みせるんだから！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "今日からさっそく調査開始ね！　あのにっくき爆弾使いを捕まえて　みせるんだから！" timeout 60.0
        assert "今日からさっそく調査開始ね！　あのにっくき爆弾使いを捕まえて　みせるんだから！"
    testcase d_0011:
        description "chapters/5/script-ch5_1.rpy:155 そして、わたしが受けた屈辱を倍にして　返してあげるわ！　くくっ、くくくくくく……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "そして、わたしが受けた屈辱を倍にして　返してあげるわ！　くくっ、くくくくくく……。" timeout 60.0
        assert "そして、わたしが受けた屈辱を倍にして　返してあげるわ！　くくっ、くくくくくく……。"
    testcase d_0012:
        description "chapters/5/script-ch5_1.rpy:161 ……まったく、安請け合いなんかしやがって。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……まったく、安請け合いなんかしやがって。" timeout 60.0
        assert "……まったく、安請け合いなんかしやがって。"
    testcase d_0013:
        description "chapters/5/script-ch5_1.rpy:166 な、なによ。　その不満そうな顔は！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "な、なによ。　その不満そうな顔は！" timeout 60.0
        assert "な、なによ。　その不満そうな顔は！"
    testcase d_0014:
        description "chapters/5/script-ch5_1.rpy:191 煮え切らないわね。　男の子だったら、はっきり言いなさいよ！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "煮え切らないわね。　男の子だったら、はっきり言いなさいよ！" timeout 60.0
        assert "煮え切らないわね。　男の子だったら、はっきり言いなさいよ！"
    testcase d_0015:
        description "chapters/5/script-ch5_1.rpy:242 そんなはずないでしょ？　はっきり言いなさい。　男の子でしょ？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "そんなはずないでしょ？　はっきり言いなさい。　男の子でしょ？" timeout 60.0
        assert "そんなはずないでしょ？　はっきり言いなさい。　男の子でしょ？"
    testcase d_0016:
        description "chapters/5/script-ch5_1.rpy:269 そ、それは……えっと……。　爆発が起きたときに捕まえに行くに　決まってるでしょ？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "そ、それは……えっと……。　爆発が起きたときに捕まえに行くに　決まってるでしょ？" timeout 60.0
        assert "そ、それは……えっと……。　爆発が起きたときに捕まえに行くに　決まってるでしょ？"
    testcase d_0017:
        description "chapters/5/script-ch5_1.rpy:274 ……はぁ、ホントになにも考えて　なかったのかよ。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……はぁ、ホントになにも考えて　なかったのかよ。" timeout 60.0
        assert "……はぁ、ホントになにも考えて　なかったのかよ。"
    testcase d_0018:
        description "chapters/5/script-ch5_1.rpy:279 な、なによ！　バカにして。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "な、なによ！　バカにして。" timeout 60.0
        assert "な、なによ！　バカにして。"
    testcase d_0019:
        description "chapters/5/script-ch5_1.rpy:284 爆発がいつ起こるのか分からないから、　誰も捕まえられないんだろ？　もう少し考えろよ。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "爆発がいつ起こるのか分からないから、　誰も捕まえられないんだろ？　もう少し考えろよ。" timeout 60.0
        assert "爆発がいつ起こるのか分からないから、　誰も捕まえられないんだろ？　もう少し考えろよ。"
    testcase d_0020:
        description "chapters/5/script-ch5_1.rpy:287 な、なんですってぇっ！　文句を言う前に自分で考えたらどうなの！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "な、なんですってぇっ！　文句を言う前に自分で考えたらどうなの！" timeout 60.0
        assert "な、なんですってぇっ！　文句を言う前に自分で考えたらどうなの！"
    testcase d_0021:
        description "chapters/5/script-ch5_1.rpy:290 な、なんだよ！　安請け合いしたのはルイズだろ？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "な、なんだよ！　安請け合いしたのはルイズだろ？" timeout 60.0
        assert "な、なんだよ！　安請け合いしたのはルイズだろ？"
    testcase d_0022:
        description "chapters/5/script-ch5_1.rpy:293 うるさいうるさい！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "うるさいうるさい！" timeout 60.0
        assert "うるさいうるさい！"
    testcase d_0023:
        description "chapters/5/script-ch5_1.rpy:300 ちょ、ちょっと２人とも！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ちょ、ちょっと２人とも！" timeout 60.0
        assert "ちょ、ちょっと２人とも！"
    testcase d_0024:
        description "chapters/5/script-ch5_1.rpy:307 こんなところで喧嘩をしても何も　始まりませんよ。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "こんなところで喧嘩をしても何も　始まりませんよ。" timeout 60.0
        assert "こんなところで喧嘩をしても何も　始まりませんよ。"
    testcase d_0025:
        description "chapters/5/script-ch5_1.rpy:314 そりゃそうだけど……。　だって、サイトが……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "そりゃそうだけど……。　だって、サイトが……。" timeout 60.0
        assert "そりゃそうだけど……。　だって、サイトが……。"
    testcase d_0026:
        description "chapters/5/script-ch5_1.rpy:321 ほら見ろ。　周りのご婦人方はいたって冷静ですよ？　それに比べてウチのご主人様ときたら……"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ほら見ろ。　周りのご婦人方はいたって冷静ですよ？　それに比べてウチのご主人様ときたら……。" timeout 60.0
        assert "ほら見ろ。　周りのご婦人方はいたって冷静ですよ？　それに比べてウチのご主人様ときたら……。"
    testcase d_0027:
        description "chapters/5/script-ch5_1.rpy:326 うるさい！　分かったわよ。　もう少し考えればいいんでしょ？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "うるさい！　分かったわよ。　もう少し考えればいいんでしょ？" timeout 60.0
        assert "うるさい！　分かったわよ。　もう少し考えればいいんでしょ？"
    testcase d_0028:
        description "chapters/5/script-ch5_1.rpy:333 ……ふぅ。　私、どうなっちゃうんだろう……。　平賀くんもこの調子だし……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……ふぅ。　私、どうなっちゃうんだろう……。　平賀くんもこの調子だし……。" timeout 60.0
        assert "……ふぅ。　私、どうなっちゃうんだろう……。　平賀くんもこの調子だし……。"
    testcase d_0029:
        description "chapters/5/script-ch5_1.rpy:338 あ、あの鞄！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "あ、あの鞄！" timeout 60.0
        assert "あ、あの鞄！"
    testcase d_0030:
        description "chapters/5/script-ch5_1.rpy:345 ……えっ、ハルナさんどちらへ？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……えっ、ハルナさんどちらへ？" timeout 60.0
        assert "……えっ、ハルナさんどちらへ？"
    testcase d_0031:
        description "chapters/5/script-ch5_1.rpy:350 ちょ、ちょっと！　ハルナ、どうしたの？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ちょ、ちょっと！　ハルナ、どうしたの？" timeout 60.0
        assert "ちょ、ちょっと！　ハルナ、どうしたの？"
    testcase d_0032:
        description "chapters/5/script-ch5_1.rpy:353 ごめんなさい。　すぐに戻ります！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ごめんなさい。　すぐに戻ります！" timeout 60.0
        assert "ごめんなさい。　すぐに戻ります！"
    testcase d_0033:
        description "chapters/5/script-ch5_1.rpy:362 どうしたんだよ？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "どうしたんだよ？" timeout 60.0
        assert "どうしたんだよ？"
    testcase d_0034:
        description "chapters/5/script-ch5_1.rpy:368 はい、ハルナさんが、いきなり走って行って　しまいまして……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "はい、ハルナさんが、いきなり走って行って　しまいまして……。" timeout 60.0
        assert "はい、ハルナさんが、いきなり走って行って　しまいまして……。"
    testcase d_0035:
        description "chapters/5/script-ch5_1.rpy:375 もしかして、脱走？　敵前逃亡は重罪なのよ。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "もしかして、脱走？　敵前逃亡は重罪なのよ。" timeout 60.0
        assert "もしかして、脱走？　敵前逃亡は重罪なのよ。"
    testcase d_0036:
        description "chapters/5/script-ch5_1.rpy:380 なんで、そうなるんだよ……。　とにかく、追いかけるぞ。　シエスタは宿に戻ってて。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "なんで、そうなるんだよ……。　とにかく、追いかけるぞ。　シエスタは宿に戻ってて。" timeout 60.0
        assert "なんで、そうなるんだよ……。　とにかく、追いかけるぞ。　シエスタは宿に戻ってて。"
    testcase d_0037:
        description "chapters/5/script-ch5_1.rpy:389 は、はい……。　分かりました。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "は、はい……。　分かりました。" timeout 60.0
        assert "は、はい……。　分かりました。"
    testcase d_0038:
        description "chapters/5/script-ch5_1.rpy:410 やっと追いついた……。　……はぁはぁ、どうしたんだよ春奈？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "やっと追いついた……。　……はぁはぁ、どうしたんだよ春奈？" timeout 60.0
        assert "やっと追いついた……。　……はぁはぁ、どうしたんだよ春奈？"
    testcase d_0039:
        description "chapters/5/script-ch5_1.rpy:413 わ、私のバッグを持っていた人がいたの！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "わ、私のバッグを持っていた人がいたの！" timeout 60.0
        assert "わ、私のバッグを持っていた人がいたの！"
    testcase d_0040:
        description "chapters/5/script-ch5_1.rpy:420 バッグ？　それがどうしたのよ？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "バッグ？　それがどうしたのよ？" timeout 60.0
        assert "バッグ？　それがどうしたのよ？"
    testcase d_0041:
        description "chapters/5/script-ch5_1.rpy:425 ただのバッグじゃないの。　……私がこの世界に来たときに　持ってきていた唯一のバッグなの！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ただのバッグじゃないの。　……私がこの世界に来たときに　持ってきていた唯一のバッグなの！" timeout 60.0
        assert "ただのバッグじゃないの。　……私がこの世界に来たときに　持ってきていた唯一のバッグなの！"
    testcase d_0042:
        description "chapters/5/script-ch5_1.rpy:432 そ、それを早く言えよ。　どっち行ったんだよ！　そのバッグを持った奴って！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "そ、それを早く言えよ。　どっち行ったんだよ！　そのバッグを持った奴って！" timeout 60.0
        assert "そ、それを早く言えよ。　どっち行ったんだよ！　そのバッグを持った奴って！"
    testcase d_0043:
        description "chapters/5/script-ch5_1.rpy:437 ええと……。　あ、あっちのほう！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ええと……。　あ、あっちのほう！" timeout 60.0
        assert "ええと……。　あ、あっちのほう！"
    testcase d_0044:
        description "chapters/5/script-ch5_1.rpy:443 ま、待てって！　春奈っ！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ま、待てって！　春奈っ！" timeout 60.0
        assert "ま、待てって！　春奈っ！"
    testcase d_0045:
        description "chapters/5/script-ch5_1.rpy:463 く、くそぅ！　どこ行ったんだよ！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "く、くそぅ！　どこ行ったんだよ！" timeout 60.0
        assert "く、くそぅ！　どこ行ったんだよ！"
    testcase d_0046:
        description "chapters/5/script-ch5_1.rpy:469 ……ちょっと待って。　サイト。　何か様子が変よ。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……ちょっと待って。　サイト。　何か様子が変よ。" timeout 60.0
        assert "……ちょっと待って。　サイト。　何か様子が変よ。"
    testcase d_0047:
        description "chapters/5/script-ch5_1.rpy:474 ……おい、相棒。　こいつはどうも囲まれたみたいだぞ。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……おい、相棒。　こいつはどうも囲まれたみたいだぞ。" timeout 60.0
        assert "……おい、相棒。　こいつはどうも囲まれたみたいだぞ。"
    testcase d_0048:
        description "chapters/5/script-ch5_1.rpy:486 あなた達、何者っ……。　って聞いて答えるとは思えないわね。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "あなた達、何者っ……。　って聞いて答えるとは思えないわね。" timeout 60.0
        assert "あなた達、何者っ……。　って聞いて答えるとは思えないわね。"
    testcase d_0049:
        description "chapters/5/script-ch5_1.rpy:489 ちくしょう！　こんなときに……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ちくしょう！　こんなときに……。" timeout 60.0
        assert "ちくしょう！　こんなときに……。"
    testcase d_0050:
        description "chapters/5/script-ch5_1.rpy:563 相棒、相手が多すぎる。　一度引き上げたほうが良くねーか？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "相棒、相手が多すぎる。　一度引き上げたほうが良くねーか？" timeout 60.0
        assert "相棒、相手が多すぎる。　一度引き上げたほうが良くねーか？"
    testcase d_0051:
        description "chapters/5/script-ch5_1.rpy:566 それに市街地だ。　派手に魔法は使えないぞ。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "それに市街地だ。　派手に魔法は使えないぞ。" timeout 60.0
        assert "それに市街地だ。　派手に魔法は使えないぞ。"
    testcase d_0052:
        description "chapters/5/script-ch5_1.rpy:569 そんなことできるはずねーだろ？　春奈が襲われてるかもしれないのに。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "そんなことできるはずねーだろ？　春奈が襲われてるかもしれないのに。" timeout 60.0
        assert "そんなことできるはずねーだろ？　春奈が襲われてるかもしれないのに。"
    testcase d_0053:
        description "chapters/5/script-ch5_1.rpy:597 あーら。　やっぱり、面白そうなことになってるじゃない！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "あーら。　やっぱり、面白そうなことになってるじゃない！" timeout 60.0
        assert "あーら。　やっぱり、面白そうなことになってるじゃない！"
    testcase d_0054:
        description "chapters/5/script-ch5_1.rpy:600 キュルケ！　タバサ！　モンモランシー！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "キュルケ！　タバサ！　モンモランシー！" timeout 60.0
        assert "キュルケ！　タバサ！　モンモランシー！"
    testcase d_0055:
        description "chapters/5/script-ch5_1.rpy:603 ぼ、ぼくもいるぞ！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ぼ、ぼくもいるぞ！" timeout 60.0
        assert "ぼ、ぼくもいるぞ！"
    testcase d_0056:
        description "chapters/5/script-ch5_1.rpy:606 ……ああ、ギーシュもいたの？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……ああ、ギーシュもいたの？" timeout 60.0
        assert "……ああ、ギーシュもいたの？"
    testcase d_0057:
        description "chapters/5/script-ch5_1.rpy:609 そ、その扱いは……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "そ、その扱いは……。" timeout 60.0
        assert "そ、その扱いは……。"
    testcase d_0058:
        description "chapters/5/script-ch5_1.rpy:623 あなた達がなかなか学院に戻ってこないから、　何か面白そうなことに、巻き込まれてるのに　違"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "あなた達がなかなか学院に戻ってこないから、　何か面白そうなことに、巻き込まれてるのに　違いないって思ったんだけど。" timeout 60.0
        assert "あなた達がなかなか学院に戻ってこないから、　何か面白そうなことに、巻き込まれてるのに　違いないって思ったんだけど。"
    testcase d_0059:
        description "chapters/5/script-ch5_1.rpy:626 ドンピシャだったみたいね。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ドンピシャだったみたいね。" timeout 60.0
        assert "ドンピシャだったみたいね。"
    testcase d_0060:
        description "chapters/5/script-ch5_1.rpy:633 大当たり。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "大当たり。" timeout 60.0
        assert "大当たり。"
    testcase d_0061:
        description "chapters/5/script-ch5_1.rpy:638 お、面白そうなことってなによ！　他人事だと思って！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "お、面白そうなことってなによ！　他人事だと思って！" timeout 60.0
        assert "お、面白そうなことってなによ！　他人事だと思って！"
    testcase d_0062:
        description "chapters/5/script-ch5_1.rpy:645 はいはい、ぼやかないぼやかない。　この微熱のキュルケがお手伝いして　あげようっていうんじ"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "はいはい、ぼやかないぼやかない。　この微熱のキュルケがお手伝いして　あげようっていうんじゃない。" timeout 60.0
        assert "はいはい、ぼやかないぼやかない。　この微熱のキュルケがお手伝いして　あげようっていうんじゃない。"
    testcase d_0063:
        description "chapters/5/script-ch5_1.rpy:650 ……タバサ！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……タバサ！" timeout 60.0
        assert "……タバサ！"
    testcase d_0064:
        description "chapters/5/script-ch5_1.rpy:657 いくよ。　シルフィード。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "いくよ。　シルフィード。" timeout 60.0
        assert "いくよ。　シルフィード。"
    testcase d_0065:
        description "chapters/5/script-ch5_1.rpy:685 まったく、なんだっていうのよ！　連中は！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "まったく、なんだっていうのよ！　連中は！" timeout 60.0
        assert "まったく、なんだっていうのよ！　連中は！"
    testcase d_0066:
        description "chapters/5/script-ch5_1.rpy:692 どうしたの、ダーリン。　ずいぶん大事になってるみたいじゃない？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "どうしたの、ダーリン。　ずいぶん大事になってるみたいじゃない？" timeout 60.0
        assert "どうしたの、ダーリン。　ずいぶん大事になってるみたいじゃない？"
    testcase d_0067:
        description "chapters/5/script-ch5_1.rpy:698 詳しく説明してあげたいのは山々なんだが……、　今は時間がないんだ。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "詳しく説明してあげたいのは山々なんだが……、　今は時間がないんだ。" timeout 60.0
        assert "詳しく説明してあげたいのは山々なんだが……、　今は時間がないんだ。"
    testcase d_0068:
        description "chapters/5/script-ch5_1.rpy:701 先を急ごう。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "先を急ごう。" timeout 60.0
        assert "先を急ごう。"
    testcase d_0069:
        description "chapters/5/script-ch5_1.rpy:706 分かったわダーリン。　その代わり、後でじっくり教えてもらうからね。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "分かったわダーリン。　その代わり、後でじっくり教えてもらうからね。" timeout 60.0
        assert "分かったわダーリン。　その代わり、後でじっくり教えてもらうからね。"
    testcase d_0070:
        description "chapters/5/script-ch5_1.rpy:723 あら、劇場の前ね。　ここは市街歌劇場よ。　よく旅回りの劇団が演劇をしてるわ。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "あら、劇場の前ね。　ここは市街歌劇場よ。　よく旅回りの劇団が演劇をしてるわ。" timeout 60.0
        assert "あら、劇場の前ね。　ここは市街歌劇場よ。　よく旅回りの劇団が演劇をしてるわ。"
    testcase d_0071:
        description "chapters/5/script-ch5_1.rpy:730 ……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0072:
        description "chapters/5/script-ch5_1.rpy:736 いた。　春奈！　無事だったんだな。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "いた。　春奈！　無事だったんだな。" timeout 60.0
        assert "いた。　春奈！　無事だったんだな。"
    testcase d_0073:
        description "chapters/5/script-ch5_1.rpy:740 ひ、平賀くん……！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ひ、平賀くん……！" timeout 60.0
        assert "ひ、平賀くん……！"
    testcase d_0074:
        description "chapters/5/script-ch5_1.rpy:747 もう、大変だったんだからね。　大切なのは分かったから、　いきなり走り出さないでよ。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "もう、大変だったんだからね。　大切なのは分かったから、　いきなり走り出さないでよ。" timeout 60.0
        assert "もう、大変だったんだからね。　大切なのは分かったから、　いきなり走り出さないでよ。"
    testcase d_0075:
        description "chapters/5/script-ch5_1.rpy:750 ご、ごめんなさい……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ご、ごめんなさい……。" timeout 60.0
        assert "ご、ごめんなさい……。"
    testcase d_0076:
        description "chapters/5/script-ch5_1.rpy:757 で、どこに行ったんだ？　そのバッグを持った人。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "で、どこに行ったんだ？　そのバッグを持った人。" timeout 60.0
        assert "で、どこに行ったんだ？　そのバッグを持った人。"
    testcase d_0077:
        description "chapters/5/script-ch5_1.rpy:760 私のバッグをもった人はこの中に入って　いってしまって、出てこないの……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "私のバッグをもった人はこの中に入って　いってしまって、出てこないの……。" timeout 60.0
        assert "私のバッグをもった人はこの中に入って　いってしまって、出てこないの……。"
    testcase d_0078:
        description "chapters/5/script-ch5_1.rpy:767 ……確かにここに入っていったっていうのね？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……確かにここに入っていったっていうのね？" timeout 60.0
        assert "……確かにここに入っていったっていうのね？"
    testcase d_0079:
        description "chapters/5/script-ch5_1.rpy:770 （……こくん）"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "（……こくん）" timeout 60.0
        assert "（……こくん）"
    testcase d_0080:
        description "chapters/5/script-ch5_1.rpy:779 ……おや、どうかされましたか？　今日は劇場は休演なのですが……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……おや、どうかされましたか？　今日は劇場は休演なのですが……。" timeout 60.0
        assert "……おや、どうかされましたか？　今日は劇場は休演なのですが……。"
    testcase d_0081:
        description "chapters/5/script-ch5_1.rpy:785 あなたは？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "あなたは？" timeout 60.0
        assert "あなたは？"
    testcase d_0082:
        description "chapters/5/script-ch5_1.rpy:788 これは失礼しました。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "これは失礼しました。" timeout 60.0
        assert "これは失礼しました。"
    testcase d_0083:
        description "chapters/5/script-ch5_1.rpy:791 わたしはこの劇場で芝居をやらせて　もらっている、旅の一座の座長、　ウェザリーと申します。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "わたしはこの劇場で芝居をやらせて　もらっている、旅の一座の座長、　ウェザリーと申します。" timeout 60.0
        assert "わたしはこの劇場で芝居をやらせて　もらっている、旅の一座の座長、　ウェザリーと申します。"
    testcase d_0084:
        description "chapters/5/script-ch5_1.rpy:798 そのバッグ！　私のバッグです。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "そのバッグ！　私のバッグです。" timeout 60.0
        assert "そのバッグ！　私のバッグです。"
    testcase d_0085:
        description "chapters/5/script-ch5_1.rpy:805 この方はどうかされたのですか？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "この方はどうかされたのですか？" timeout 60.0
        assert "この方はどうかされたのですか？"
    testcase d_0086:
        description "chapters/5/script-ch5_1.rpy:812 ああ、ごめんなさい。　わたしはルイズ。　そして、彼女はハルナ。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "ああ、ごめんなさい。　わたしはルイズ。　そして、彼女はハルナ。" timeout 60.0
        assert "ああ、ごめんなさい。　わたしはルイズ。　そして、彼女はハルナ。"
    testcase d_0087:
        description "chapters/5/script-ch5_1.rpy:815 彼女はあなたの持ってるバッグが　自分のものであるといってるの。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "彼女はあなたの持ってるバッグが　自分のものであるといってるの。" timeout 60.0
        assert "彼女はあなたの持ってるバッグが　自分のものであるといってるの。"
    testcase d_0088:
        description "chapters/5/script-ch5_1.rpy:822 わ、私の大切なバッグなんです！　返してください！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "わ、私の大切なバッグなんです！　返してください！" timeout 60.0
        assert "わ、私の大切なバッグなんです！　返してください！"
    testcase d_0089:
        description "chapters/5/script-ch5_1.rpy:827 ……なんだかおだやかじゃない物言いね。　まるで、わたしがこのバッグを奪った　みたいじゃな"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……なんだかおだやかじゃない物言いね。　まるで、わたしがこのバッグを奪った　みたいじゃない？" timeout 60.0
        assert "……なんだかおだやかじゃない物言いね。　まるで、わたしがこのバッグを奪った　みたいじゃない？"
    testcase d_0090:
        description "chapters/5/script-ch5_1.rpy:832 そ、そうじゃないけど……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "そ、そうじゃないけど……。" timeout 60.0
        assert "そ、そうじゃないけど……。"
    testcase d_0091:
        description "chapters/5/script-ch5_1.rpy:835 これは、旅の途中で拾ったものなの。　きみはこれが自分のものだというけど、　その証拠は？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "これは、旅の途中で拾ったものなの。　きみはこれが自分のものだというけど、　その証拠は？" timeout 60.0
        assert "これは、旅の途中で拾ったものなの。　きみはこれが自分のものだというけど、　その証拠は？"
    testcase d_0092:
        description "chapters/5/script-ch5_1.rpy:838 そ、そんな……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "そ、そんな……。" timeout 60.0
        assert "そ、そんな……。"
    testcase d_0093:
        description "chapters/5/script-ch5_1.rpy:865 ……ちょっと、サイト。　なにボーっと見てるのよ！　助けてあげたらどうなの？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……ちょっと、サイト。　なにボーっと見てるのよ！　助けてあげたらどうなの？" timeout 60.0
        assert "……ちょっと、サイト。　なにボーっと見てるのよ！　助けてあげたらどうなの？"
    testcase d_0094:
        description "chapters/5/script-ch5_1.rpy:875 いや、どう助けたらいいのかなぁって、　考えてたんだけど……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "いや、どう助けたらいいのかなぁって、　考えてたんだけど……。" timeout 60.0
        assert "いや、どう助けたらいいのかなぁって、　考えてたんだけど……。"
    testcase d_0095:
        description "chapters/5/script-ch5_1.rpy:903 でも、あなたのバッグだという　証明もないわけですが……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "でも、あなたのバッグだという　証明もないわけですが……。" timeout 60.0
        assert "でも、あなたのバッグだという　証明もないわけですが……。"
    testcase d_0096:
        description "chapters/5/script-ch5_1.rpy:909 かなり前に拾ったの。　証人なら劇団に何人もいるわ。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "かなり前に拾ったの。　証人なら劇団に何人もいるわ。" timeout 60.0
        assert "かなり前に拾ったの。　証人なら劇団に何人もいるわ。"
    testcase d_0097:
        description "chapters/5/script-ch5_1.rpy:914 いや、それはその……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "いや、それはその……。" timeout 60.0
        assert "いや、それはその……。"
    testcase d_0098:
        description "chapters/5/script-ch5_1.rpy:934 ……春奈……あきらめよう。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "……春奈……あきらめよう。" timeout 60.0
        assert "……春奈……あきらめよう。"
    testcase d_0099:
        description "chapters/5/script-ch5_1.rpy:939 い、いやよ！　絶対！　平賀くんからもお願いして！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "い、いやよ！　絶対！　平賀くんからもお願いして！" timeout 60.0
        assert "い、いやよ！　絶対！　平賀くんからもお願いして！"
    testcase d_0100:
        description "chapters/5/script-ch5_1.rpy:961 あ、あの……座長さん……。　そのバッグはとても大切なものなんです。　なんとか返してもらえ"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "あ、あの……座長さん……。　そのバッグはとても大切なものなんです。　なんとか返してもらえませんか？" timeout 60.0
        assert "あ、あの……座長さん……。　そのバッグはとても大切なものなんです。　なんとか返してもらえませんか？"
    testcase d_0101:
        description "chapters/5/script-ch5_1.rpy:964 こちらも気に入ってるんだ。　仮にあなた達のものであっても、　簡単には返せないな。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "こちらも気に入ってるんだ。　仮にあなた達のものであっても、　簡単には返せないな。" timeout 60.0
        assert "こちらも気に入ってるんだ。　仮にあなた達のものであっても、　簡単には返せないな。"
    testcase d_0102:
        description "chapters/5/script-ch5_1.rpy:967 そ、そんな！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "そ、そんな！" timeout 60.0
        assert "そ、そんな！"
    testcase d_0103:
        description "chapters/5/script-ch5_1.rpy:972 とりあえず、駄目なものは駄目だ！"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "とりあえず、駄目なものは駄目だ！" timeout 60.0
        assert "とりあえず、駄目なものは駄目だ！"
    testcase d_0104:
        description "chapters/5/script-ch5_1.rpy:981 とりあえずいったん引き上げよう。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "とりあえずいったん引き上げよう。" timeout 60.0
        assert "とりあえずいったん引き上げよう。"
    testcase d_0105:
        description "chapters/5/script-ch5_1.rpy:984 う、うん……。"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "う、うん……。" timeout 60.0
        assert "う、うん……。"
    testcase d_0106:
        description "chapters/5/script-ch5_10.rpy:94 うん……。"
        $ qa_reset_state()
        run Jump("ch5_10_date_louise")
        advance until "うん……。" timeout 60.0
        assert "うん……。"
    testcase d_0107:
        description "chapters/5/script-ch5_10.rpy:113 サイト？"
        $ qa_reset_state()
        run Jump("ch5_10_date_louise")
        advance until "サイト？" timeout 60.0
        assert "サイト？"
    testcase d_0108:
        description "chapters/5/script-ch5_10.rpy:115 うん？"
        $ qa_reset_state()
        run Jump("ch5_10_date_louise")
        advance until "うん？" timeout 60.0
        assert "うん？"
    testcase d_0109:
        description "chapters/5/script-ch5_10.rpy:156 うわっ！"
        $ qa_reset_state()
        run Jump("ch5_10_date_siesta")
        advance until "うわっ！" timeout 60.0
        assert "うわっ！"
    testcase d_0110:
        description "chapters/5/script-ch5_10.rpy:216 ああ。"
        $ qa_reset_state()
        run Jump("ch5_10_date_kirche")
        advance until "ああ。" timeout 60.0
        assert "ああ。"
    testcase d_0111:
        description "chapters/5/script-ch5_10.rpy:222 ホント?"
        $ qa_reset_state()
        run Jump("ch5_10_date_kirche")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0112:
        description "chapters/5/script-ch5_11.rpy:44 はい。"
        $ qa_reset_state()
        run Jump("ch5_11_date_tabitha")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0113:
        description "chapters/5/script-ch5_11.rpy:50 うん？"
        $ qa_reset_state()
        run Jump("ch5_11_date_tabitha")
        advance until "うん？" timeout 60.0
        assert "うん？"
    testcase d_0114:
        description "chapters/5/script-ch5_11.rpy:93 そうか。"
        $ qa_reset_state()
        run Jump("ch5_11_date_tabitha_1120")
        advance until "そうか。" timeout 60.0
        assert "そうか。"
    testcase d_0115:
        description "chapters/5/script-ch5_11.rpy:116 ホント?"
        $ qa_reset_state()
        run Jump("ch5_11_date_tabitha_1121")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0116:
        description "chapters/5/script-ch5_11.rpy:133 ふーん。"
        $ qa_reset_state()
        run Jump("ch5_11_date_tabitha_1122")
        advance until "ふーん。" timeout 60.0
        assert "ふーん。"
    testcase d_0117:
        description "chapters/5/script-ch5_11.rpy:166 そう……だね。"
        $ qa_reset_state()
        run Jump("ch5_11_date_haruna")
        advance until "そう……だね。" timeout 60.0
        assert "そう……だね。"
    testcase d_0118:
        description "chapters/5/script-ch5_11.rpy:204 ......いい。"
        $ qa_reset_state()
        run Jump("ch5_11_date_haruna_1125")
        advance until "......いい。" timeout 60.0
        assert "......いい。"
    testcase d_0119:
        description "chapters/5/script-ch5_11.rpy:284 なあに?"
        $ qa_reset_state()
        run Jump("ch5_11_date_henrietta")
        advance until "なあに?" timeout 60.0
        assert "なあに?"
    testcase d_0120:
        description "chapters/5/script-ch5_11.rpy:305 ……。"
        $ qa_reset_state()
        run Jump("ch5_11_date_henrietta_1130")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0121:
        description "chapters/5/script-ch5_11.rpy:318 ……。"
        $ qa_reset_state()
        run Jump("ch5_11_date_henrietta_1131")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0122:
        description "chapters/5/script-ch5_11.rpy:333 ……。"
        $ qa_reset_state()
        run Jump("ch5_11_date_henrietta_1132")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0123:
        description "chapters/5/script-ch5_11.rpy:350 分かったわ。"
        $ qa_reset_state()
        run Jump("ch5_11_date_henrietta_1133")
        advance until "分かったわ。" timeout 60.0
        assert "分かったわ。"
    testcase d_0124:
        description "chapters/5/script-ch5_11.rpy:383 ホント?"
        $ qa_reset_state()
        run Jump("ch5_11_date_louise_1105")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0125:
        description "chapters/5/script-ch5_11.rpy:393 ホント?"
        $ qa_reset_state()
        run Jump("ch5_11_date_louise_1106")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0126:
        description "chapters/5/script-ch5_11.rpy:451 ホント?"
        $ qa_reset_state()
        run Jump("ch5_11_date_siesta_1111")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0127:
        description "chapters/5/script-ch5_11.rpy:494 は、はい。"
        $ qa_reset_state()
        run Jump("ch5_11_date_kirche_1116")
        advance until "は、はい。" timeout 60.0
        assert "は、はい。"
    testcase d_0128:
        description "chapters/5/script-ch5_11.rpy:496 ホント?"
        $ qa_reset_state()
        run Jump("ch5_11_date_kirche_1116")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0129:
        description "chapters/5/script-ch5_11.rpy:506 駄目。"
        $ qa_reset_state()
        run Jump("ch5_11_date_kirche_1117")
        advance until "駄目。" timeout 60.0
        assert "駄目。"
    testcase d_0130:
        description "chapters/5/script-ch5_2.rpy:39 ふーん。　そういうことがあったのね。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "ふーん。　そういうことがあったのね。" timeout 60.0
        assert "ふーん。　そういうことがあったのね。"
    testcase d_0131:
        description "chapters/5/script-ch5_2.rpy:57 まぁ、そういうこと。　ただし、内緒にしてくれよ。　一応、秘密任務ってことになってるんだ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "まぁ、そういうこと。　ただし、内緒にしてくれよ。　一応、秘密任務ってことになってるんだ。" timeout 60.0
        assert "まぁ、そういうこと。　ただし、内緒にしてくれよ。　一応、秘密任務ってことになってるんだ。"
    testcase d_0132:
        description "chapters/5/script-ch5_2.rpy:62 うーん、ダーリンのお願いなら、　聞いちゃおうかな？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "うーん、ダーリンのお願いなら、　聞いちゃおうかな？" timeout 60.0
        assert "うーん、ダーリンのお願いなら、　聞いちゃおうかな？"
    testcase d_0133:
        description "chapters/5/script-ch5_2.rpy:69 ……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0134:
        description "chapters/5/script-ch5_2.rpy:74 それにしても、ルイズが女王様と幼馴染　とはねぇ。　人は見かけによらないわね。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "それにしても、ルイズが女王様と幼馴染　とはねぇ。　人は見かけによらないわね。" timeout 60.0
        assert "それにしても、ルイズが女王様と幼馴染　とはねぇ。　人は見かけによらないわね。"
    testcase d_0135:
        description "chapters/5/script-ch5_2.rpy:79 そのことも秘密だからね。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "そのことも秘密だからね。" timeout 60.0
        assert "そのことも秘密だからね。"
    testcase d_0136:
        description "chapters/5/script-ch5_2.rpy:82 はいはい……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "はいはい……。" timeout 60.0
        assert "はいはい……。"
    testcase d_0137:
        description "chapters/5/script-ch5_2.rpy:89 後はバッグのことよね？　本当にハルナのバッグだったの？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "後はバッグのことよね？　本当にハルナのバッグだったの？" timeout 60.0
        assert "後はバッグのことよね？　本当にハルナのバッグだったの？"
    testcase d_0138:
        description "chapters/5/script-ch5_2.rpy:96 ええ、そうなんですよ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "ええ、そうなんですよ。" timeout 60.0
        assert "ええ、そうなんですよ。"
    testcase d_0139:
        description "chapters/5/script-ch5_2.rpy:103 はぁ……。　それにしても、証拠って言われてもねぇ……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "はぁ……。　それにしても、証拠って言われてもねぇ……。" timeout 60.0
        assert "はぁ……。　それにしても、証拠って言われてもねぇ……。"
    testcase d_0140:
        description "chapters/5/script-ch5_2.rpy:106 もう一度お願いにいきませんか？　バッグの中に隠しポケットがあるんです。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "もう一度お願いにいきませんか？　バッグの中に隠しポケットがあるんです。" timeout 60.0
        assert "もう一度お願いにいきませんか？　バッグの中に隠しポケットがあるんです。"
    testcase d_0141:
        description "chapters/5/script-ch5_2.rpy:109 その中に私のものが入っていれば、　それが証拠になると思うんです。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "その中に私のものが入っていれば、　それが証拠になると思うんです。" timeout 60.0
        assert "その中に私のものが入っていれば、　それが証拠になると思うんです。"
    testcase d_0142:
        description "chapters/5/script-ch5_2.rpy:114 なるほどね……。　確かに隠しポケットだったら、　よほどのことが無い限りばれてないと。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "なるほどね……。　確かに隠しポケットだったら、　よほどのことが無い限りばれてないと。" timeout 60.0
        assert "なるほどね……。　確かに隠しポケットだったら、　よほどのことが無い限りばれてないと。"
    testcase d_0143:
        description "chapters/5/script-ch5_2.rpy:121 大丈夫なの？　旅役者に会うなんて危険よ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "大丈夫なの？　旅役者に会うなんて危険よ。" timeout 60.0
        assert "大丈夫なの？　旅役者に会うなんて危険よ。"
    testcase d_0144:
        description "chapters/5/script-ch5_2.rpy:126 旅役者って何が危険なんだよ。　芸能人だろ？　凄いじゃないか？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "旅役者って何が危険なんだよ。　芸能人だろ？　凄いじゃないか？" timeout 60.0
        assert "旅役者って何が危険なんだよ。　芸能人だろ？　凄いじゃないか？"
    testcase d_0145:
        description "chapters/5/script-ch5_2.rpy:133 ……駄目よ。　あんな得体の知れない流れ者が何もないはずが　ないじゃない。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……駄目よ。　あんな得体の知れない流れ者が何もないはずが　ないじゃない。" timeout 60.0
        assert "……駄目よ。　あんな得体の知れない流れ者が何もないはずが　ないじゃない。"
    testcase d_0146:
        description "chapters/5/script-ch5_2.rpy:140 子供の頃……。　お祭りで村に一座が来るのは楽しみにして　ましたけど……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "子供の頃……。　お祭りで村に一座が来るのは楽しみにして　ましたけど……。" timeout 60.0
        assert "子供の頃……。　お祭りで村に一座が来るのは楽しみにして　ましたけど……。"
    testcase d_0147:
        description "chapters/5/script-ch5_2.rpy:143 ああいう旅の人達は危ないって。　かわいい子供をさらったりするから　気をつけろって……よく"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "ああいう旅の人達は危ないって。　かわいい子供をさらったりするから　気をつけろって……よく脅かされました。" timeout 60.0
        assert "ああいう旅の人達は危ないって。　かわいい子供をさらったりするから　気をつけろって……よく脅かされました。"
    testcase d_0148:
        description "chapters/5/script-ch5_2.rpy:150 まぁ、常識よね。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "まぁ、常識よね。" timeout 60.0
        assert "まぁ、常識よね。"
    testcase d_0149:
        description "chapters/5/script-ch5_2.rpy:159 もうっ、いいじゃない！　バッグも旅役者も！"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "もうっ、いいじゃない！　バッグも旅役者も！" timeout 60.0
        assert "もうっ、いいじゃない！　バッグも旅役者も！"
    testcase d_0150:
        description "chapters/5/script-ch5_2.rpy:166 よ、よくありません！　私にとっては……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "よ、よくありません！　私にとっては……。" timeout 60.0
        assert "よ、よくありません！　私にとっては……。"
    testcase d_0151:
        description "chapters/5/script-ch5_2.rpy:171 も、元の世界の……日本の……。　たったひとつのつながりなんです。　……私、今からもう一度"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "も、元の世界の……日本の……。　たったひとつのつながりなんです。　……私、今からもう一度頼んできます。" timeout 60.0
        assert "も、元の世界の……日本の……。　たったひとつのつながりなんです。　……私、今からもう一度頼んできます。"
    testcase d_0152:
        description "chapters/5/script-ch5_2.rpy:178 元の世界……日本との絆か……。　……そうだよな。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "元の世界……日本との絆か……。　……そうだよな。" timeout 60.0
        assert "元の世界……日本との絆か……。　……そうだよな。"
    testcase d_0153:
        description "chapters/5/script-ch5_2.rpy:199 ……俺も行くよ。　夜はいろいろ危険だからな。　１人で行かせるわけにはいかないだろ？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……俺も行くよ。　夜はいろいろ危険だからな。　１人で行かせるわけにはいかないだろ？" timeout 60.0
        assert "……俺も行くよ。　夜はいろいろ危険だからな。　１人で行かせるわけにはいかないだろ？"
    testcase d_0154:
        description "chapters/5/script-ch5_2.rpy:204 平賀くん……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "平賀くん……。" timeout 60.0
        assert "平賀くん……。"
    testcase d_0155:
        description "chapters/5/script-ch5_2.rpy:224 気をつけて行くんだぞ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "気をつけて行くんだぞ。" timeout 60.0
        assert "気をつけて行くんだぞ。"
    testcase d_0156:
        description "chapters/5/script-ch5_2.rpy:231 サイトさん。　ハルナさんを守ってあげないんですか？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "サイトさん。　ハルナさんを守ってあげないんですか？" timeout 60.0
        assert "サイトさん。　ハルナさんを守ってあげないんですか？"
    testcase d_0157:
        description "chapters/5/script-ch5_2.rpy:236 えっ？　あ……訂正、訂正！　俺も行かせていただきます。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "えっ？　あ……訂正、訂正！　俺も行かせていただきます。" timeout 60.0
        assert "えっ？　あ……訂正、訂正！　俺も行かせていただきます。"
    testcase d_0158:
        description "chapters/5/script-ch5_2.rpy:243 平賀くん！"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "平賀くん！" timeout 60.0
        assert "平賀くん！"
    testcase d_0159:
        description "chapters/5/script-ch5_2.rpy:262 同じ女の子だろ？　シエスタが付いていったらどうだ？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "同じ女の子だろ？　シエスタが付いていったらどうだ？" timeout 60.0
        assert "同じ女の子だろ？　シエスタが付いていったらどうだ？"
    testcase d_0160:
        description "chapters/5/script-ch5_2.rpy:269 わ、わたしではいざというとき、　ハルナさんを守れません。　だから、サイトさん……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "わ、わたしではいざというとき、　ハルナさんを守れません。　だから、サイトさん……。" timeout 60.0
        assert "わ、わたしではいざというとき、　ハルナさんを守れません。　だから、サイトさん……。"
    testcase d_0161:
        description "chapters/5/script-ch5_2.rpy:274 そ、そうだよな。　夜道は危ないので、俺が付いてくよ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "そ、そうだよな。　夜道は危ないので、俺が付いてくよ。" timeout 60.0
        assert "そ、そうだよな。　夜道は危ないので、俺が付いてくよ。"
    testcase d_0162:
        description "chapters/5/script-ch5_2.rpy:281 平賀くん……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "平賀くん……。" timeout 60.0
        assert "平賀くん……。"
    testcase d_0163:
        description "chapters/5/script-ch5_2.rpy:300 もう、しょうがないわね。　わたしもついていくわよ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "もう、しょうがないわね。　わたしもついていくわよ。" timeout 60.0
        assert "もう、しょうがないわね。　わたしもついていくわよ。"
    testcase d_0164:
        description "chapters/5/script-ch5_2.rpy:307 ルイズがついていくって言うなら、　わたしもついていかないとね。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "ルイズがついていくって言うなら、　わたしもついていかないとね。" timeout 60.0
        assert "ルイズがついていくって言うなら、　わたしもついていかないとね。"
    testcase d_0165:
        description "chapters/5/script-ch5_2.rpy:313 ……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0166:
        description "chapters/5/script-ch5_2.rpy:324 ……わたし達はどうするの？　ギーシュ？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……わたし達はどうするの？　ギーシュ？" timeout 60.0
        assert "……わたし達はどうするの？　ギーシュ？"
    testcase d_0167:
        description "chapters/5/script-ch5_2.rpy:329 ……い、行くさ。　行くに決まってるだろう？　モンモランシー。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……い、行くさ。　行くに決まってるだろう？　モンモランシー。" timeout 60.0
        assert "……い、行くさ。　行くに決まってるだろう？　モンモランシー。"
    testcase d_0168:
        description "chapters/5/script-ch5_2.rpy:338 わ、わたしはどうしましょう？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "わ、わたしはどうしましょう？" timeout 60.0
        assert "わ、わたしはどうしましょう？"
    testcase d_0169:
        description "chapters/5/script-ch5_2.rpy:344 うーん、部屋で１人ってわけにもいかないし、　みんなで行こうか。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "うーん、部屋で１人ってわけにもいかないし、　みんなで行こうか。" timeout 60.0
        assert "うーん、部屋で１人ってわけにもいかないし、　みんなで行こうか。"
    testcase d_0170:
        description "chapters/5/script-ch5_2.rpy:349 はい、サイトさん。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "はい、サイトさん。" timeout 60.0
        assert "はい、サイトさん。"
    testcase d_0171:
        description "chapters/5/script-ch5_2.rpy:358 みなさん。　ありがとうございます。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "みなさん。　ありがとうございます。" timeout 60.0
        assert "みなさん。　ありがとうございます。"
    testcase d_0172:
        description "chapters/5/script-ch5_2.rpy:367 べ、べつにハルナのためじゃないんだからね。　面倒なことは早く済ませたいだけよ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "べ、べつにハルナのためじゃないんだからね。　面倒なことは早く済ませたいだけよ。" timeout 60.0
        assert "べ、べつにハルナのためじゃないんだからね。　面倒なことは早く済ませたいだけよ。"
    testcase d_0173:
        description "chapters/5/script-ch5_2.rpy:387 さて、劇場の前に来たわけだけど、どうしよう？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "さて、劇場の前に来たわけだけど、どうしよう？" timeout 60.0
        assert "さて、劇場の前に来たわけだけど、どうしよう？"
    testcase d_0174:
        description "chapters/5/script-ch5_2.rpy:393 正面から行きましょう。　別にやましいことをするわけじゃないん　でしょ？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "正面から行きましょう。　別にやましいことをするわけじゃないん　でしょ？" timeout 60.0
        assert "正面から行きましょう。　別にやましいことをするわけじゃないん　でしょ？"
    testcase d_0175:
        description "chapters/5/script-ch5_2.rpy:416 キュルケ、鍵はどうする？　当然かかってるよな。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "キュルケ、鍵はどうする？　当然かかってるよな。" timeout 60.0
        assert "キュルケ、鍵はどうする？　当然かかってるよな。"
    testcase d_0176:
        description "chapters/5/script-ch5_2.rpy:421 開錠の魔法で開けるに決まってるじゃない。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "開錠の魔法で開けるに決まってるじゃない。" timeout 60.0
        assert "開錠の魔法で開けるに決まってるじゃない。"
    testcase d_0177:
        description "chapters/5/script-ch5_2.rpy:428 ……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0178:
        description "chapters/5/script-ch5_2.rpy:435 それって、不法侵入になるんじゃないのか？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "それって、不法侵入になるんじゃないのか？" timeout 60.0
        assert "それって、不法侵入になるんじゃないのか？"
    testcase d_0179:
        description "chapters/5/script-ch5_2.rpy:440 別に物取りってわけじゃないんだから、　細かいことは言わないの。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "別に物取りってわけじゃないんだから、　細かいことは言わないの。" timeout 60.0
        assert "別に物取りってわけじゃないんだから、　細かいことは言わないの。"
    testcase d_0180:
        description "chapters/5/script-ch5_2.rpy:447 いや、ある意味物取りに来たわけなんだけど。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "いや、ある意味物取りに来たわけなんだけど。" timeout 60.0
        assert "いや、ある意味物取りに来たわけなんだけど。"
    testcase d_0181:
        description "chapters/5/script-ch5_2.rpy:469 春奈。　今日はあきらめるってどうだ？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "春奈。　今日はあきらめるってどうだ？" timeout 60.0
        assert "春奈。　今日はあきらめるってどうだ？"
    testcase d_0182:
        description "chapters/5/script-ch5_2.rpy:476 平賀くん、ひどいよ。　確かに危険なのは分かるけど、　簡単にあきらめられるはずがない……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "平賀くん、ひどいよ。　確かに危険なのは分かるけど、　簡単にあきらめられるはずがない……。" timeout 60.0
        assert "平賀くん、ひどいよ。　確かに危険なのは分かるけど、　簡単にあきらめられるはずがない……。"
    testcase d_0183:
        description "chapters/5/script-ch5_2.rpy:485 もう、ダーリン。　開錠の魔法で開けてあげるわ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "もう、ダーリン。　開錠の魔法で開けてあげるわ。" timeout 60.0
        assert "もう、ダーリン。　開錠の魔法で開けてあげるわ。"
    testcase d_0184:
        description "chapters/5/script-ch5_2.rpy:490 いや、それって違法……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "いや、それって違法……。" timeout 60.0
        assert "いや、それって違法……。"
    testcase d_0185:
        description "chapters/5/script-ch5_2.rpy:495 なるようになるわよ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "なるようになるわよ。" timeout 60.0
        assert "なるようになるわよ。"
    testcase d_0186:
        description "chapters/5/script-ch5_2.rpy:516 デルフ。　あの扉、ぶちやぶれるか？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "デルフ。　あの扉、ぶちやぶれるか？" timeout 60.0
        assert "デルフ。　あの扉、ぶちやぶれるか？"
    testcase d_0187:
        description "chapters/5/script-ch5_2.rpy:521 まぁ、なんとかなるんじゃねーの？　相棒の腕次第だろうけどな。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "まぁ、なんとかなるんじゃねーの？　相棒の腕次第だろうけどな。" timeout 60.0
        assert "まぁ、なんとかなるんじゃねーの？　相棒の腕次第だろうけどな。"
    testcase d_0188:
        description "chapters/5/script-ch5_2.rpy:532 ……そんなことしなくてもいいわ。　開錠の魔法で開ければいいんでしょ？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……そんなことしなくてもいいわ。　開錠の魔法で開ければいいんでしょ？" timeout 60.0
        assert "……そんなことしなくてもいいわ。　開錠の魔法で開ければいいんでしょ？"
    testcase d_0189:
        description "chapters/5/script-ch5_2.rpy:538 あら、ルイズって開錠の魔法を使えたのかしら？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "あら、ルイズって開錠の魔法を使えたのかしら？" timeout 60.0
        assert "あら、ルイズって開錠の魔法を使えたのかしら？"
    testcase d_0190:
        description "chapters/5/script-ch5_2.rpy:543 使えるようになったの！"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "使えるようになったの！" timeout 60.0
        assert "使えるようになったの！"
    testcase d_0191:
        description "chapters/5/script-ch5_2.rpy:550 まぁまぁ。　ゼロのルイズじゃ、扉を破壊しそうだから、　わたしが開けてあげるわ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "まぁまぁ。　ゼロのルイズじゃ、扉を破壊しそうだから、　わたしが開けてあげるわ。" timeout 60.0
        assert "まぁまぁ。　ゼロのルイズじゃ、扉を破壊しそうだから、　わたしが開けてあげるわ。"
    testcase d_0192:
        description "chapters/5/script-ch5_2.rpy:555 ……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0193:
        description "chapters/5/script-ch5_2.rpy:572 ……静かに。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……静かに。" timeout 60.0
        assert "……静かに。"
    testcase d_0194:
        description "chapters/5/script-ch5_2.rpy:579 はいはい。　開錠っと。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "はいはい。　開錠っと。" timeout 60.0
        assert "はいはい。　開錠っと。"
    testcase d_0195:
        description "chapters/5/script-ch5_2.rpy:585 サンキュ！　キュルケ……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "サンキュ！　キュルケ……。" timeout 60.0
        assert "サンキュ！　キュルケ……。"
    testcase d_0196:
        description "chapters/5/script-ch5_2.rpy:594 むぅ、わたしだってそれぐらい……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "むぅ、わたしだってそれぐらい……。" timeout 60.0
        assert "むぅ、わたしだってそれぐらい……。"
    testcase d_0197:
        description "chapters/5/script-ch5_2.rpy:613 舞台は明かりがついたままよ。　それに声が聞こえるわ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "舞台は明かりがついたままよ。　それに声が聞こえるわ。" timeout 60.0
        assert "舞台は明かりがついたままよ。　それに声が聞こえるわ。"
    testcase d_0198:
        description "chapters/5/script-ch5_2.rpy:616 ……ああ、愛しい人よ。　僕がどれほどきみを愛したことか。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……ああ、愛しい人よ。　僕がどれほどきみを愛したことか。" timeout 60.0
        assert "……ああ、愛しい人よ。　僕がどれほどきみを愛したことか。"
    testcase d_0199:
        description "chapters/5/script-ch5_2.rpy:636 ……愛は誰もを盲目にし狂わせる。　きみに愛を囁いた貴公子達は、きみの謎かけに　答えようと"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……愛は誰もを盲目にし狂わせる。　きみに愛を囁いた貴公子達は、きみの謎かけに　答えようとしてみな破滅していった。" timeout 60.0
        assert "……愛は誰もを盲目にし狂わせる。　きみに愛を囁いた貴公子達は、きみの謎かけに　答えようとしてみな破滅していった。"
    testcase d_0200:
        description "chapters/5/script-ch5_2.rpy:639 だが、僕はもうその愚を笑うことはすまい。　……僕自身もきみのためにこの王国を賭け、　そし"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "だが、僕はもうその愚を笑うことはすまい。　……僕自身もきみのためにこの王国を賭け、　そして滅ぼしたからだ！" timeout 60.0
        assert "だが、僕はもうその愚を笑うことはすまい。　……僕自身もきみのためにこの王国を賭け、　そして滅ぼしたからだ！"
    testcase d_0201:
        description "chapters/5/script-ch5_2.rpy:642 ……さあ、城が落ちる。　去りたまえ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……さあ、城が落ちる。　去りたまえ。" timeout 60.0
        assert "……さあ、城が落ちる。　去りたまえ。"
    testcase d_0202:
        description "chapters/5/script-ch5_2.rpy:645 あの寄せ手の兵どもは、きみを新しい女王　として歓喜の声で迎えるだろう！"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "あの寄せ手の兵どもは、きみを新しい女王　として歓喜の声で迎えるだろう！" timeout 60.0
        assert "あの寄せ手の兵どもは、きみを新しい女王　として歓喜の声で迎えるだろう！"
    testcase d_0203:
        description "chapters/5/script-ch5_2.rpy:648 ……ああ愛しい人。　だが、後悔はすまい。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……ああ愛しい人。　だが、後悔はすまい。" timeout 60.0
        assert "……ああ愛しい人。　だが、後悔はすまい。"
    testcase d_0204:
        description "chapters/5/script-ch5_2.rpy:651 きみへの愛にはそれだけの価値があった。　ただ、願わくば……ただ一度……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "きみへの愛にはそれだけの価値があった。　ただ、願わくば……ただ一度……。" timeout 60.0
        assert "きみへの愛にはそれだけの価値があった。　ただ、願わくば……ただ一度……。"
    testcase d_0205:
        description "chapters/5/script-ch5_2.rpy:654 あなたの口唇に愛の言葉を……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "あなたの口唇に愛の言葉を……。" timeout 60.0
        assert "あなたの口唇に愛の言葉を……。"
    testcase d_0206:
        description "chapters/5/script-ch5_2.rpy:658 ……うわっ、しまった。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……うわっ、しまった。" timeout 60.0
        assert "……うわっ、しまった。"
    testcase d_0207:
        description "chapters/5/script-ch5_2.rpy:663 誰だ！　って、きみ達は昼間の……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "誰だ！　って、きみ達は昼間の……。" timeout 60.0
        assert "誰だ！　って、きみ達は昼間の……。"
    testcase d_0208:
        description "chapters/5/script-ch5_2.rpy:666 ご、ごめんなさい。　覗くつもりは……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "ご、ごめんなさい。　覗くつもりは……。" timeout 60.0
        assert "ご、ごめんなさい。　覗くつもりは……。"
    testcase d_0209:
        description "chapters/5/script-ch5_2.rpy:680 覗くつもりはないようだが、　忍び込んできたことについては　どう謝罪するつもりなんだ？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "覗くつもりはないようだが、　忍び込んできたことについては　どう謝罪するつもりなんだ？" timeout 60.0
        assert "覗くつもりはないようだが、　忍び込んできたことについては　どう謝罪するつもりなんだ？"
    testcase d_0210:
        description "chapters/5/script-ch5_2.rpy:686 あの、ルイズさん達が悪いのではありません。　私が無理やりお願いしたんです。　ウェザリーさ"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "あの、ルイズさん達が悪いのではありません。　私が無理やりお願いしたんです。　ウェザリーさんに用があったので……。" timeout 60.0
        assert "あの、ルイズさん達が悪いのではありません。　私が無理やりお願いしたんです。　ウェザリーさんに用があったので……。"
    testcase d_0211:
        description "chapters/5/script-ch5_2.rpy:689 なるほど、盗賊の真似事をするほどの　緊急の用事があるとは思えませんが、　こんな夜更けに何"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "なるほど、盗賊の真似事をするほどの　緊急の用事があるとは思えませんが、　こんな夜更けに何の御用で？" timeout 60.0
        assert "なるほど、盗賊の真似事をするほどの　緊急の用事があるとは思えませんが、　こんな夜更けに何の御用で？"
    testcase d_0212:
        description "chapters/5/script-ch5_2.rpy:712 バッグの件でもう一度相談に来たんだ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "バッグの件でもう一度相談に来たんだ。" timeout 60.0
        assert "バッグの件でもう一度相談に来たんだ。"
    testcase d_0213:
        description "chapters/5/script-ch5_2.rpy:717 きみ達も懲りないな。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "きみ達も懲りないな。" timeout 60.0
        assert "きみ達も懲りないな。"
    testcase d_0214:
        description "chapters/5/script-ch5_2.rpy:742 ……忘れ物……ね？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……忘れ物……ね？" timeout 60.0
        assert "……忘れ物……ね？"
    testcase d_0215:
        description "chapters/5/script-ch5_2.rpy:747 まさか、あのバッグのことを　言ってるんだったら、お門違いも　いいところなんだけど……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "まさか、あのバッグのことを　言ってるんだったら、お門違いも　いいところなんだけど……。" timeout 60.0
        assert "まさか、あのバッグのことを　言ってるんだったら、お門違いも　いいところなんだけど……。"
    testcase d_0216:
        description "chapters/5/script-ch5_2.rpy:767 ……も、黙秘する！"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……も、黙秘する！" timeout 60.0
        assert "……も、黙秘する！"
    testcase d_0217:
        description "chapters/5/script-ch5_2.rpy:771 そうか、じゃあ監禁だな。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "そうか、じゃあ監禁だな。" timeout 60.0
        assert "そうか、じゃあ監禁だな。"
    testcase d_0218:
        description "chapters/5/script-ch5_2.rpy:776 か、監禁？　そんなのが劇場にあるのかよ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "か、監禁？　そんなのが劇場にあるのかよ。" timeout 60.0
        assert "か、監禁？　そんなのが劇場にあるのかよ。"
    testcase d_0219:
        description "chapters/5/script-ch5_2.rpy:781 ……冗談よ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……冗談よ。" timeout 60.0
        assert "……冗談よ。"
    testcase d_0220:
        description "chapters/5/script-ch5_2.rpy:798 昼も言ったはずだ。　このバッグについてはわたしのものだと。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "昼も言ったはずだ。　このバッグについてはわたしのものだと。" timeout 60.0
        assert "昼も言ったはずだ。　このバッグについてはわたしのものだと。"
    testcase d_0221:
        description "chapters/5/script-ch5_2.rpy:805 ウェザリーさん。　バッグを少しだけ、見せてくれませんか？　私のものだと証明できます。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "ウェザリーさん。　バッグを少しだけ、見せてくれませんか？　私のものだと証明できます。" timeout 60.0
        assert "ウェザリーさん。　バッグを少しだけ、見せてくれませんか？　私のものだと証明できます。"
    testcase d_0222:
        description "chapters/5/script-ch5_2.rpy:810 ふーん？　それは面白い。　そこまで言い切るのなら見せてあげてもいい。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "ふーん？　それは面白い。　そこまで言い切るのなら見せてあげてもいい。" timeout 60.0
        assert "ふーん？　それは面白い。　そこまで言い切るのなら見せてあげてもいい。"
    testcase d_0223:
        description "chapters/5/script-ch5_2.rpy:822 けど?"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "けど?" timeout 60.0
        assert "けど?"
    testcase d_0224:
        description "chapters/5/script-ch5_2.rpy:827 タダ…というわけには行かないだろ？　それが交渉ってもんだ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "タダ…というわけには行かないだろ？　それが交渉ってもんだ。" timeout 60.0
        assert "タダ…というわけには行かないだろ？　それが交渉ってもんだ。"
    testcase d_0225:
        description "chapters/5/script-ch5_2.rpy:834 見せるだけなのになんで、　そんなにえらそうなのよ。　いいじゃないバッグを見せてくれるくら"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "見せるだけなのになんで、　そんなにえらそうなのよ。　いいじゃないバッグを見せてくれるくらい。" timeout 60.0
        assert "見せるだけなのになんで、　そんなにえらそうなのよ。　いいじゃないバッグを見せてくれるくらい。"
    testcase d_0226:
        description "chapters/5/script-ch5_2.rpy:839 バ、バカ、興奮するんじゃねーよ。　ルイズ、ここは頭を下げるところだろ？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "バ、バカ、興奮するんじゃねーよ。　ルイズ、ここは頭を下げるところだろ？" timeout 60.0
        assert "バ、バカ、興奮するんじゃねーよ。　ルイズ、ここは頭を下げるところだろ？"
    testcase d_0227:
        description "chapters/5/script-ch5_2.rpy:851 なら、こうしよう。　ひとつ条件がある！"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "なら、こうしよう。　ひとつ条件がある！" timeout 60.0
        assert "なら、こうしよう。　ひとつ条件がある！"
    testcase d_0228:
        description "chapters/5/script-ch5_2.rpy:856 条件？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "条件？" timeout 60.0
        assert "条件？"
    testcase d_0229:
        description "chapters/5/script-ch5_2.rpy:859 簡単なことだ。　キミ達に舞台の手伝いをしてほしい。　内容はさっきの演目だ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "簡単なことだ。　キミ達に舞台の手伝いをしてほしい。　内容はさっきの演目だ。" timeout 60.0
        assert "簡単なことだ。　キミ達に舞台の手伝いをしてほしい。　内容はさっきの演目だ。"
    testcase d_0230:
        description "chapters/5/script-ch5_2.rpy:862 キミ達を見て、インスピレーションが　ひらめいた。　それなら、バッグを見せてやってもいい。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "キミ達を見て、インスピレーションが　ひらめいた。　それなら、バッグを見せてやってもいい。" timeout 60.0
        assert "キミ達を見て、インスピレーションが　ひらめいた。　それなら、バッグを見せてやってもいい。"
    testcase d_0231:
        description "chapters/5/script-ch5_2.rpy:869 な、何言ってるの？　貴族なのよ、わたし達。　そんなことできるはずないでしょ？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "な、何言ってるの？　貴族なのよ、わたし達。　そんなことできるはずないでしょ？" timeout 60.0
        assert "な、何言ってるの？　貴族なのよ、わたし達。　そんなことできるはずないでしょ？"
    testcase d_0232:
        description "chapters/5/script-ch5_2.rpy:876 やります。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "やります。" timeout 60.0
        assert "やります。"
    testcase d_0233:
        description "chapters/5/script-ch5_2.rpy:879 ほぅ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "ほぅ。" timeout 60.0
        assert "ほぅ。"
    testcase d_0234:
        description "chapters/5/script-ch5_2.rpy:882 手伝いをすればバッグを見せてくれるんですね。　やります。　やらせてください。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "手伝いをすればバッグを見せてくれるんですね。　やります。　やらせてください。" timeout 60.0
        assert "手伝いをすればバッグを見せてくれるんですね。　やります。　やらせてください。"
    testcase d_0235:
        description "chapters/5/script-ch5_2.rpy:889 春奈……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "春奈……。" timeout 60.0
        assert "春奈……。"
    testcase d_0236:
        description "chapters/5/script-ch5_2.rpy:896 ちょっと、勝手に人を巻き込まないでよ！"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "ちょっと、勝手に人を巻き込まないでよ！" timeout 60.0
        assert "ちょっと、勝手に人を巻き込まないでよ！"
    testcase d_0237:
        description "chapters/5/script-ch5_2.rpy:901 ルイズ、俺からも頼む。　これしかないんだ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "ルイズ、俺からも頼む。　これしかないんだ。" timeout 60.0
        assert "ルイズ、俺からも頼む。　これしかないんだ。"
    testcase d_0238:
        description "chapters/5/script-ch5_2.rpy:908 まぁ、ダーリンがそういうなら、　わたしはいいけど……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "まぁ、ダーリンがそういうなら、　わたしはいいけど……。" timeout 60.0
        assert "まぁ、ダーリンがそういうなら、　わたしはいいけど……。"
    testcase d_0239:
        description "chapters/5/script-ch5_2.rpy:915 右に同じ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "右に同じ。" timeout 60.0
        assert "右に同じ。"
    testcase d_0240:
        description "chapters/5/script-ch5_2.rpy:924 もう、勝手にしなさい！"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "もう、勝手にしなさい！" timeout 60.0
        assert "もう、勝手にしなさい！"
    testcase d_0241:
        description "chapters/5/script-ch5_2.rpy:931 なら、交渉成立だ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "なら、交渉成立だ。" timeout 60.0
        assert "なら、交渉成立だ。"
    testcase d_0242:
        description "chapters/5/script-ch5_2.rpy:936 ちなみにわたしは過去、貴族の名を　持っていた者だ。　できないとは言わせないぞ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "ちなみにわたしは過去、貴族の名を　持っていた者だ。　できないとは言わせないぞ。" timeout 60.0
        assert "ちなみにわたしは過去、貴族の名を　持っていた者だ。　できないとは言わせないぞ。"
    testcase d_0243:
        description "chapters/5/script-ch5_2.rpy:942 さっきの演目……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "さっきの演目……。" timeout 60.0
        assert "さっきの演目……。"
    testcase d_0244:
        description "chapters/5/script-ch5_2.rpy:947 『双月天女』っていう、次のお芝居の演目として　まとめていたものだ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "『双月天女』っていう、次のお芝居の演目として　まとめていたものだ。" timeout 60.0
        assert "『双月天女』っていう、次のお芝居の演目として　まとめていたものだ。"
    testcase d_0245:
        description "chapters/5/script-ch5_2.rpy:950 ……運命に翻弄される王族の少女と、　彼女に恋をし破滅していく貴公子達との　国家の物語。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……運命に翻弄される王族の少女と、　彼女に恋をし破滅していく貴公子達との　国家の物語。" timeout 60.0
        assert "……運命に翻弄される王族の少女と、　彼女に恋をし破滅していく貴公子達との　国家の物語。"
    testcase d_0246:
        description "chapters/5/script-ch5_2.rpy:953 こんなご時世にお似合いでしょう？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "こんなご時世にお似合いでしょう？" timeout 60.0
        assert "こんなご時世にお似合いでしょう？"
    testcase d_0247:
        description "chapters/5/script-ch5_2.rpy:960 不謹慎だわ。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "不謹慎だわ。" timeout 60.0
        assert "不謹慎だわ。"
    testcase d_0248:
        description "chapters/5/script-ch5_2.rpy:965 ……不謹慎？　貴族が身分を捨てて己の恋に生きる。　これほど民衆の興味を引ける題材もないだ"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……不謹慎？　貴族が身分を捨てて己の恋に生きる。　これほど民衆の興味を引ける題材もないだろ？" timeout 60.0
        assert "……不謹慎？　貴族が身分を捨てて己の恋に生きる。　これほど民衆の興味を引ける題材もないだろ？"
    testcase d_0249:
        description "chapters/5/script-ch5_2.rpy:972 ……ところで、舞台の手伝いって　大道具とかをすればいいのか？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……ところで、舞台の手伝いって　大道具とかをすればいいのか？" timeout 60.0
        assert "……ところで、舞台の手伝いって　大道具とかをすればいいのか？"
    testcase d_0250:
        description "chapters/5/script-ch5_2.rpy:977 いや、役者としても舞台に立ってもらう。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "いや、役者としても舞台に立ってもらう。" timeout 60.0
        assert "いや、役者としても舞台に立ってもらう。"
    testcase d_0251:
        description "chapters/5/script-ch5_2.rpy:982 ……えっ！"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……えっ！" timeout 60.0
        assert "……えっ！"
    testcase d_0252:
        description "chapters/5/script-ch5_2.rpy:989 ……え、ちょっと！"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……え、ちょっと！" timeout 60.0
        assert "……え、ちょっと！"
    testcase d_0253:
        description "chapters/5/script-ch5_2.rpy:997 ……。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0254:
        description "chapters/5/script-ch5_2.rpy:1002 ……あの、ウェザリーさん？　どこかでお会いしたことありませんか？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "……あの、ウェザリーさん？　どこかでお会いしたことありませんか？" timeout 60.0
        assert "……あの、ウェザリーさん？　どこかでお会いしたことありませんか？"
    testcase d_0255:
        description "chapters/5/script-ch5_2.rpy:1005 こういう役者商売だからね。　見かけたこともあるんじゃない？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "こういう役者商売だからね。　見かけたこともあるんじゃない？" timeout 60.0
        assert "こういう役者商売だからね。　見かけたこともあるんじゃない？"
    testcase d_0256:
        description "chapters/5/script-ch5_2.rpy:1010 そう……、ですか。"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until "そう……、ですか。" timeout 60.0
        assert "そう……、ですか。"
    testcase d_0257:
        description "chapters/5/script-ch5_3.rpy:39 はぁ～～っ！　この、バカ犬は……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "はぁ～～っ！　この、バカ犬は……。" timeout 60.0
        assert "はぁ～～っ！　この、バカ犬は……。"
    testcase d_0258:
        description "chapters/5/script-ch5_3.rpy:42 ……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0259:
        description "chapters/5/script-ch5_3.rpy:54 「まったく、安請け合いなんかしやがって」　そういったのは誰かしら？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "「まったく、安請け合いなんかしやがって」　そういったのは誰かしら？" timeout 60.0
        assert "「まったく、安請け合いなんかしやがって」　そういったのは誰かしら？"
    testcase d_0260:
        description "chapters/5/script-ch5_3.rpy:59 な、なんだよ。　その不機嫌そうな顔は！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "な、なんだよ。　その不機嫌そうな顔は！" timeout 60.0
        assert "な、なんだよ。　その不機嫌そうな顔は！"
    testcase d_0261:
        description "chapters/5/script-ch5_3.rpy:64 な・ん・で、わたし達が旅芸人のマネゴト　なんてしなくちゃいけないのかなーって。　そう思っ"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "な・ん・で、わたし達が旅芸人のマネゴト　なんてしなくちゃいけないのかなーって。　そう思っただけよ。" timeout 60.0
        assert "な・ん・で、わたし達が旅芸人のマネゴト　なんてしなくちゃいけないのかなーって。　そう思っただけよ。"
    testcase d_0262:
        description "chapters/5/script-ch5_3.rpy:69 ……うう、ごめんなしゃい。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……うう、ごめんなしゃい。" timeout 60.0
        assert "……うう、ごめんなしゃい。"
    testcase d_0263:
        description "chapters/5/script-ch5_3.rpy:76 まぁ、実家に知れたら勘当ものよね……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "まぁ、実家に知れたら勘当ものよね……。" timeout 60.0
        assert "まぁ、実家に知れたら勘当ものよね……。"
    testcase d_0264:
        description "chapters/5/script-ch5_3.rpy:82 ……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0265:
        description "chapters/5/script-ch5_3.rpy:89 わ、わたしは別にかまいませんよ。　サイトさん。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "わ、わたしは別にかまいませんよ。　サイトさん。" timeout 60.0
        assert "わ、わたしは別にかまいませんよ。　サイトさん。"
    testcase d_0266:
        description "chapters/5/script-ch5_3.rpy:96 ど、どうするんだよ！　父上に知られたら！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ど、どうするんだよ！　父上に知られたら！" timeout 60.0
        assert "ど、どうするんだよ！　父上に知られたら！"
    testcase d_0267:
        description "chapters/5/script-ch5_3.rpy:103 ちょっとギーシュ……泣くのはやめなさいよ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ちょっとギーシュ……泣くのはやめなさいよ。" timeout 60.0
        assert "ちょっとギーシュ……泣くのはやめなさいよ。"
    testcase d_0268:
        description "chapters/5/script-ch5_3.rpy:110 そ、そんなオーバーな……。　なんでそこまで落ち込むんだよ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "そ、そんなオーバーな……。　なんでそこまで落ち込むんだよ。" timeout 60.0
        assert "そ、そんなオーバーな……。　なんでそこまで落ち込むんだよ。"
    testcase d_0269:
        description "chapters/5/script-ch5_3.rpy:117 ダーリンには分からないかもしれないけど、　平民のために芝居を演じるなんて、　貴族の権威に"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ダーリンには分からないかもしれないけど、　平民のために芝居を演じるなんて、　貴族の権威にかかわるのよ。" timeout 60.0
        assert "ダーリンには分からないかもしれないけど、　平民のために芝居を演じるなんて、　貴族の権威にかかわるのよ。"
    testcase d_0270:
        description "chapters/5/script-ch5_3.rpy:122 まじかよ……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "まじかよ……。" timeout 60.0
        assert "まじかよ……。"
    testcase d_0271:
        description "chapters/5/script-ch5_3.rpy:129 それが現実よ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "それが現実よ。" timeout 60.0
        assert "それが現実よ。"
    testcase d_0272:
        description "chapters/5/script-ch5_3.rpy:136 ごめんなさい。　皆さんにご迷惑までかけて……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ごめんなさい。　皆さんにご迷惑までかけて……。" timeout 60.0
        assert "ごめんなさい。　皆さんにご迷惑までかけて……。"
    testcase d_0273:
        description "chapters/5/script-ch5_3.rpy:158 シエスタを説得する"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "シエスタを説得する" timeout 60.0
        assert "シエスタを説得する"
    testcase d_0274:
        description "chapters/5/script-ch5_3.rpy:163 シエスタはどうなんだ？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "シエスタはどうなんだ？" timeout 60.0
        assert "シエスタはどうなんだ？"
    testcase d_0275:
        description "chapters/5/script-ch5_3.rpy:170 サイトさん。　さっきも言いましたとおり、　わたしは大丈夫ですよ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "サイトさん。　さっきも言いましたとおり、　わたしは大丈夫ですよ。" timeout 60.0
        assert "サイトさん。　さっきも言いましたとおり、　わたしは大丈夫ですよ。"
    testcase d_0276:
        description "chapters/5/script-ch5_3.rpy:175 あれ、そうだっけ？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "あれ、そうだっけ？" timeout 60.0
        assert "あれ、そうだっけ？"
    testcase d_0277:
        description "chapters/5/script-ch5_3.rpy:180 サイトさん、ちゃんと話を聞いてください。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "サイトさん、ちゃんと話を聞いてください。" timeout 60.0
        assert "サイトさん、ちゃんと話を聞いてください。"
    testcase d_0278:
        description "chapters/5/script-ch5_3.rpy:198 ルイズを説得する"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ルイズを説得する" timeout 60.0
        assert "ルイズを説得する"
    testcase d_0279:
        description "chapters/5/script-ch5_3.rpy:203 あのー、ご主人様……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "あのー、ご主人様……。" timeout 60.0
        assert "あのー、ご主人様……。"
    testcase d_0280:
        description "chapters/5/script-ch5_3.rpy:210 駄目です！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "駄目です！" timeout 60.0
        assert "駄目です！"
    testcase d_0281:
        description "chapters/5/script-ch5_3.rpy:217 まだ、何も言ってねーじゃねーか！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "まだ、何も言ってねーじゃねーか！" timeout 60.0
        assert "まだ、何も言ってねーじゃねーか！"
    testcase d_0282:
        description "chapters/5/script-ch5_3.rpy:220 駄目なものは駄目なの！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "駄目なものは駄目なの！" timeout 60.0
        assert "駄目なものは駄目なの！"
    testcase d_0283:
        description "chapters/5/script-ch5_3.rpy:237 キュルケを説得する"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "キュルケを説得する" timeout 60.0
        assert "キュルケを説得する"
    testcase d_0284:
        description "chapters/5/script-ch5_3.rpy:242 キュルケはどうなんだ？　面白そうに感じないか？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "キュルケはどうなんだ？　面白そうに感じないか？" timeout 60.0
        assert "キュルケはどうなんだ？　面白そうに感じないか？"
    testcase d_0285:
        description "chapters/5/script-ch5_3.rpy:249 うーん、まぁダーリンと一緒の舞台だったら　考えてもいいけど……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "うーん、まぁダーリンと一緒の舞台だったら　考えてもいいけど……。" timeout 60.0
        assert "うーん、まぁダーリンと一緒の舞台だったら　考えてもいいけど……。"
    testcase d_0286:
        description "chapters/5/script-ch5_3.rpy:254 また、難しいことを言うなよ。　そんなこと絶対無理だって。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "また、難しいことを言うなよ。　そんなこと絶対無理だって。" timeout 60.0
        assert "また、難しいことを言うなよ。　そんなこと絶対無理だって。"
    testcase d_0287:
        description "chapters/5/script-ch5_3.rpy:257 だったら、つまらないかなぁ……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "だったら、つまらないかなぁ……。" timeout 60.0
        assert "だったら、つまらないかなぁ……。"
    testcase d_0288:
        description "chapters/5/script-ch5_3.rpy:276 とほほ……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "とほほ……。" timeout 60.0
        assert "とほほ……。"
    testcase d_0289:
        description "chapters/5/script-ch5_3.rpy:282 まぁ、なってしまったものはしょうがないわ。　わたし達が協力すればいいんでしょ？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "まぁ、なってしまったものはしょうがないわ。　わたし達が協力すればいいんでしょ？" timeout 60.0
        assert "まぁ、なってしまったものはしょうがないわ。　わたし達が協力すればいいんでしょ？"
    testcase d_0290:
        description "chapters/5/script-ch5_3.rpy:287 本当にいいのか？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "本当にいいのか？" timeout 60.0
        assert "本当にいいのか？"
    testcase d_0291:
        description "chapters/5/script-ch5_3.rpy:292 か、勘違いしないでよね。　劇場っていったら、平民がたくさん集まる　場所なんでしょ？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "か、勘違いしないでよね。　劇場っていったら、平民がたくさん集まる　場所なんでしょ？" timeout 60.0
        assert "か、勘違いしないでよね。　劇場っていったら、平民がたくさん集まる　場所なんでしょ？"
    testcase d_0292:
        description "chapters/5/script-ch5_3.rpy:297 だったら、爆弾使いの情報も集まるってこと　じゃない。　そういう理由だったら、まぁ、なんと"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "だったら、爆弾使いの情報も集まるってこと　じゃない。　そういう理由だったら、まぁ、なんとかなるわ。" timeout 60.0
        assert "だったら、爆弾使いの情報も集まるってこと　じゃない。　そういう理由だったら、まぁ、なんとかなるわ。"
    testcase d_0293:
        description "chapters/5/script-ch5_3.rpy:302 さすが、ご主人様。　やるときはやるぜ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "さすが、ご主人様。　やるときはやるぜ。" timeout 60.0
        assert "さすが、ご主人様。　やるときはやるぜ。"
    testcase d_0294:
        description "chapters/5/script-ch5_3.rpy:307 ふん。　褒めたって何もでないんだから。　みんな、それでどう？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ふん。　褒めたって何もでないんだから。　みんな、それでどう？" timeout 60.0
        assert "ふん。　褒めたって何もでないんだから。　みんな、それでどう？"
    testcase d_0295:
        description "chapters/5/script-ch5_3.rpy:314 しょうがないわね。　まぁ、なるようになるわ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "しょうがないわね。　まぁ、なるようになるわ。" timeout 60.0
        assert "しょうがないわね。　まぁ、なるようになるわ。"
    testcase d_0296:
        description "chapters/5/script-ch5_3.rpy:321 ……了解。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……了解。" timeout 60.0
        assert "……了解。"
    testcase d_0297:
        description "chapters/5/script-ch5_3.rpy:328 まぁ、バレないようにしてね。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "まぁ、バレないようにしてね。" timeout 60.0
        assert "まぁ、バレないようにしてね。"
    testcase d_0298:
        description "chapters/5/script-ch5_3.rpy:335 あ、あれ？　反対なのはぼくだけなのかい？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "あ、あれ？　反対なのはぼくだけなのかい？" timeout 60.0
        assert "あ、あれ？　反対なのはぼくだけなのかい？"
    testcase d_0299:
        description "chapters/5/script-ch5_3.rpy:346 ギーシュ様の美貌をもってすれば、　平民の女の子が寄ってくるかもよ？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ギーシュ様の美貌をもってすれば、　平民の女の子が寄ってくるかもよ？" timeout 60.0
        assert "ギーシュ様の美貌をもってすれば、　平民の女の子が寄ってくるかもよ？"
    testcase d_0300:
        description "chapters/5/script-ch5_3.rpy:351 あ、そうかな？　いや、平民の女の子なんて、　特に興味はないんだけどね。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "あ、そうかな？　いや、平民の女の子なんて、　特に興味はないんだけどね。" timeout 60.0
        assert "あ、そうかな？　いや、平民の女の子なんて、　特に興味はないんだけどね。"
    testcase d_0301:
        description "chapters/5/script-ch5_3.rpy:356 あははははっ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "あははははっ。" timeout 60.0
        assert "あははははっ。"
    testcase d_0302:
        description "chapters/5/script-ch5_3.rpy:363 もー。　ギーシュったら……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "もー。　ギーシュったら……。" timeout 60.0
        assert "もー。　ギーシュったら……。"
    testcase d_0303:
        description "chapters/5/script-ch5_3.rpy:372 皆さん。　ありがとうございます。　これで、なんとかなります。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "皆さん。　ありがとうございます。　これで、なんとかなります。" timeout 60.0
        assert "皆さん。　ありがとうございます。　これで、なんとかなります。"
    testcase d_0304:
        description "chapters/5/script-ch5_3.rpy:378 いい、みんな。　明日から頑張るんだからね！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "いい、みんな。　明日から頑張るんだからね！" timeout 60.0
        assert "いい、みんな。　明日から頑張るんだからね！"
    testcase d_0305:
        description "chapters/5/script-ch5_3.rpy:407 それじゃあ、みんな、集まって。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "それじゃあ、みんな、集まって。" timeout 60.0
        assert "それじゃあ、みんな、集まって。"
    testcase d_0306:
        description "chapters/5/script-ch5_3.rpy:410 それでは練習の説明に入る前に　『双月天女』のもう少し細かい内容の　説明をするわ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "それでは練習の説明に入る前に　『双月天女』のもう少し細かい内容の　説明をするわ。" timeout 60.0
        assert "それでは練習の説明に入る前に　『双月天女』のもう少し細かい内容の　説明をするわ。"
    testcase d_0307:
        description "chapters/5/script-ch5_3.rpy:413 今は昔の物語。　ある国で、年老いた貴族が、狩猟の途中の森で　幼い少女を拾ったの。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "今は昔の物語。　ある国で、年老いた貴族が、狩猟の途中の森で　幼い少女を拾ったの。" timeout 60.0
        assert "今は昔の物語。　ある国で、年老いた貴族が、狩猟の途中の森で　幼い少女を拾ったの。"
    testcase d_0308:
        description "chapters/5/script-ch5_3.rpy:416 子供に恵まれていなかった老貴族夫婦は、　その少女ノエルをわが子として育てることに　したわ"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "子供に恵まれていなかった老貴族夫婦は、　その少女ノエルをわが子として育てることに　したわ。" timeout 60.0
        assert "子供に恵まれていなかった老貴族夫婦は、　その少女ノエルをわが子として育てることに　したわ。"
    testcase d_0309:
        description "chapters/5/script-ch5_3.rpy:419 それから１０年……。　ノエルは美しい貴婦人に成長し、　多くの求婚者が現れるの。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "それから１０年……。　ノエルは美しい貴婦人に成長し、　多くの求婚者が現れるの。" timeout 60.0
        assert "それから１０年……。　ノエルは美しい貴婦人に成長し、　多くの求婚者が現れるの。"
    testcase d_0310:
        description "chapters/5/script-ch5_3.rpy:422 けれども、彼女はその求婚をさまざまな理由　で断り続け、誰の妻にもなろうとしません。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "けれども、彼女はその求婚をさまざまな理由　で断り続け、誰の妻にもなろうとしません。" timeout 60.0
        assert "けれども、彼女はその求婚をさまざまな理由　で断り続け、誰の妻にもなろうとしません。"
    testcase d_0311:
        description "chapters/5/script-ch5_3.rpy:425 なぜなら、彼女は幼い頃の記憶を　取り戻していたの。　そして、彼女は知ったわ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "なぜなら、彼女は幼い頃の記憶を　取り戻していたの。　そして、彼女は知ったわ。" timeout 60.0
        assert "なぜなら、彼女は幼い頃の記憶を　取り戻していたの。　そして、彼女は知ったわ。"
    testcase d_0312:
        description "chapters/5/script-ch5_3.rpy:428 自分が敵国の王の隠し子だったことを……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "自分が敵国の王の隠し子だったことを……。" timeout 60.0
        assert "自分が敵国の王の隠し子だったことを……。"
    testcase d_0313:
        description "chapters/5/script-ch5_3.rpy:434 そ、それで彼女はどうなるのですか？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "そ、それで彼女はどうなるのですか？" timeout 60.0
        assert "そ、それで彼女はどうなるのですか？"
    testcase d_0314:
        description "chapters/5/script-ch5_3.rpy:437 とりあえず、今出来てるのはこのあたり　までなの。　最後はもう少し悩んでるところかな？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "とりあえず、今出来てるのはこのあたり　までなの。　最後はもう少し悩んでるところかな？" timeout 60.0
        assert "とりあえず、今出来てるのはこのあたり　までなの。　最後はもう少し悩んでるところかな？"
    testcase d_0315:
        description "chapters/5/script-ch5_3.rpy:440 昨日演じていたクライマックスのシーンは　あくまで、ひとつの案なのよ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "昨日演じていたクライマックスのシーンは　あくまで、ひとつの案なのよ。" timeout 60.0
        assert "昨日演じていたクライマックスのシーンは　あくまで、ひとつの案なのよ。"
    testcase d_0316:
        description "chapters/5/script-ch5_3.rpy:443 そうなんですか……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "そうなんですか……。" timeout 60.0
        assert "そうなんですか……。"
    testcase d_0317:
        description "chapters/5/script-ch5_3.rpy:446 当分は基礎練習を中心に始めてもらうわ。　実際の練習までには本を完成させておくから、　待っ"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "当分は基礎練習を中心に始めてもらうわ。　実際の練習までには本を完成させておくから、　待っててね。" timeout 60.0
        assert "当分は基礎練習を中心に始めてもらうわ。　実際の練習までには本を完成させておくから、　待っててね。"
    testcase d_0318:
        description "chapters/5/script-ch5_3.rpy:472 ……なによこれ！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……なによこれ！" timeout 60.0
        assert "……なによこれ！"
    testcase d_0319:
        description "chapters/5/script-ch5_3.rpy:475 なんでいちいち歩き方や、　大げさな身振り手振りの練習をしなくちゃ　いけないの！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "なんでいちいち歩き方や、　大げさな身振り手振りの練習をしなくちゃ　いけないの！" timeout 60.0
        assert "なんでいちいち歩き方や、　大げさな身振り手振りの練習をしなくちゃ　いけないの！"
    testcase d_0320:
        description "chapters/5/script-ch5_3.rpy:478 それに腹式呼吸に発声練習って！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "それに腹式呼吸に発声練習って！" timeout 60.0
        assert "それに腹式呼吸に発声練習って！"
    testcase d_0321:
        description "chapters/5/script-ch5_3.rpy:484 発声は苦手。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "発声は苦手。" timeout 60.0
        assert "発声は苦手。"
    testcase d_0322:
        description "chapters/5/script-ch5_3.rpy:491 動きをオーバーにしたりメリハリをつけるのは　ちゃんと理由があるのよ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "動きをオーバーにしたりメリハリをつけるのは　ちゃんと理由があるのよ。" timeout 60.0
        assert "動きをオーバーにしたりメリハリをつけるのは　ちゃんと理由があるのよ。"
    testcase d_0323:
        description "chapters/5/script-ch5_3.rpy:494 客席から舞台を見た時、結構遠かったり　暗かったりするでしょ？　あまり動きが小さいと客席か"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "客席から舞台を見た時、結構遠かったり　暗かったりするでしょ？　あまり動きが小さいと客席から見えないのよ。" timeout 60.0
        assert "客席から舞台を見た時、結構遠かったり　暗かったりするでしょ？　あまり動きが小さいと客席から見えないのよ。"
    testcase d_0324:
        description "chapters/5/script-ch5_3.rpy:497 ちなみに、舞台衣装や化粧が派手なのも　同じ理由。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ちなみに、舞台衣装や化粧が派手なのも　同じ理由。" timeout 60.0
        assert "ちなみに、舞台衣装や化粧が派手なのも　同じ理由。"
    testcase d_0325:
        description "chapters/5/script-ch5_3.rpy:504 ふ～～ん。　確かに、小さいと遠目では判らないものね。　ね、ルイズ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ふ～～ん。　確かに、小さいと遠目では判らないものね。　ね、ルイズ。" timeout 60.0
        assert "ふ～～ん。　確かに、小さいと遠目では判らないものね。　ね、ルイズ。"
    testcase d_0326:
        description "chapters/5/script-ch5_3.rpy:509 ど、どこを見て言ってるのよ！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ど、どこを見て言ってるのよ！" timeout 60.0
        assert "ど、どこを見て言ってるのよ！"
    testcase d_0327:
        description "chapters/5/script-ch5_3.rpy:516 それに、劇場は広いのよ。　客席全体に声を届かせようと思ったら　大変な声量が必要なの。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "それに、劇場は広いのよ。　客席全体に声を届かせようと思ったら　大変な声量が必要なの。" timeout 60.0
        assert "それに、劇場は広いのよ。　客席全体に声を届かせようと思ったら　大変な声量が必要なの。"
    testcase d_0328:
        description "chapters/5/script-ch5_3.rpy:521 毎日公演してごらんなさい。　のどで声を出してると、アッという間に　のどが潰れちゃうんだか"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "毎日公演してごらんなさい。　のどで声を出してると、アッという間に　のどが潰れちゃうんだから！" timeout 60.0
        assert "毎日公演してごらんなさい。　のどで声を出してると、アッという間に　のどが潰れちゃうんだから！"
    testcase d_0329:
        description "chapters/5/script-ch5_3.rpy:528 そりゃ分かるけど……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "そりゃ分かるけど……。" timeout 60.0
        assert "そりゃ分かるけど……。"
    testcase d_0330:
        description "chapters/5/script-ch5_3.rpy:535 な、なんで平民なんかのために……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "な、なんで平民なんかのために……。" timeout 60.0
        assert "な、なんで平民なんかのために……。"
    testcase d_0331:
        description "chapters/5/script-ch5_3.rpy:540 休憩の前にひとつ話しがあるの。　ミス・ヴァリエール！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "休憩の前にひとつ話しがあるの。　ミス・ヴァリエール！" timeout 60.0
        assert "休憩の前にひとつ話しがあるの。　ミス・ヴァリエール！"
    testcase d_0332:
        description "chapters/5/script-ch5_3.rpy:547 もう、なによ！　また演技指導！？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "もう、なによ！　また演技指導！？" timeout 60.0
        assert "もう、なによ！　また演技指導！？"
    testcase d_0333:
        description "chapters/5/script-ch5_3.rpy:550 いいえ、ミス・ヴァリエールの知り合いだと　いう方が、飛び入り参加を希望されてるの　だけれ"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "いいえ、ミス・ヴァリエールの知り合いだと　いう方が、飛び入り参加を希望されてるの　だけれど……。" timeout 60.0
        assert "いいえ、ミス・ヴァリエールの知り合いだと　いう方が、飛び入り参加を希望されてるの　だけれど……。"
    testcase d_0334:
        description "chapters/5/script-ch5_3.rpy:555 ……知り合い？　誰？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……知り合い？　誰？" timeout 60.0
        assert "……知り合い？　誰？"
    testcase d_0335:
        description "chapters/5/script-ch5_3.rpy:567 わたくしよ。　ルイズ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "わたくしよ。　ルイズ。" timeout 60.0
        assert "わたくしよ。　ルイズ。"
    testcase d_0336:
        description "chapters/5/script-ch5_3.rpy:570 ……えっ？　あ、あああっ！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……えっ？　あ、あああっ！" timeout 60.0
        assert "……えっ？　あ、あああっ！"
    testcase d_0337:
        description "chapters/5/script-ch5_3.rpy:575 『お友達』に意外なところで会ったからって、　そんなに驚かなくてもいいのに……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "『お友達』に意外なところで会ったからって、　そんなに驚かなくてもいいのに……。" timeout 60.0
        assert "『お友達』に意外なところで会ったからって、　そんなに驚かなくてもいいのに……。"
    testcase d_0338:
        description "chapters/5/script-ch5_3.rpy:578 え～っと……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "え～っと……。" timeout 60.0
        assert "え～っと……。"
    testcase d_0339:
        description "chapters/5/script-ch5_3.rpy:585 こちらも魔法学院の生徒？　どこかでお見かけしたような気が？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "こちらも魔法学院の生徒？　どこかでお見かけしたような気が？" timeout 60.0
        assert "こちらも魔法学院の生徒？　どこかでお見かけしたような気が？"
    testcase d_0340:
        description "chapters/5/script-ch5_3.rpy:588 え、ええ。　魔法学院の生徒ではないのですが、　わたしの、幼馴染……というか親友です。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "え、ええ。　魔法学院の生徒ではないのですが、　わたしの、幼馴染……というか親友です。" timeout 60.0
        assert "え、ええ。　魔法学院の生徒ではないのですが、　わたしの、幼馴染……というか親友です。"
    testcase d_0341:
        description "chapters/5/script-ch5_3.rpy:591 ふーん。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ふーん。" timeout 60.0
        assert "ふーん。"
    testcase d_0342:
        description "chapters/5/script-ch5_3.rpy:594 名前は……、聞いたとおり「リエッタ」で　いいんですね？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "名前は……、聞いたとおり「リエッタ」で　いいんですね？" timeout 60.0
        assert "名前は……、聞いたとおり「リエッタ」で　いいんですね？"
    testcase d_0343:
        description "chapters/5/script-ch5_3.rpy:597 はい。　今後、リエッタとお呼びください。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "はい。　今後、リエッタとお呼びください。" timeout 60.0
        assert "はい。　今後、リエッタとお呼びください。"
    testcase d_0344:
        description "chapters/5/script-ch5_3.rpy:602 使い魔さん。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "使い魔さん。" timeout 60.0
        assert "使い魔さん。"
    testcase d_0345:
        description "chapters/5/script-ch5_3.rpy:605 は、はいっ！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "は、はいっ！" timeout 60.0
        assert "は、はいっ！"
    testcase d_0346:
        description "chapters/5/script-ch5_3.rpy:608 ……顔が多少知られていても、　意外とバレないものですね。　ふふふっ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……顔が多少知られていても、　意外とバレないものですね。　ふふふっ。" timeout 60.0
        assert "……顔が多少知られていても、　意外とバレないものですね。　ふふふっ。"
    testcase d_0347:
        description "chapters/5/script-ch5_3.rpy:623 ……そ、そうですね。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……そ、そうですね。" timeout 60.0
        assert "……そ、そうですね。"
    testcase d_0348:
        description "chapters/5/script-ch5_3.rpy:626 それとも服のせいかしら？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "それとも服のせいかしら？" timeout 60.0
        assert "それとも服のせいかしら？"
    testcase d_0349:
        description "chapters/5/script-ch5_3.rpy:629 は、はい……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "は、はい……。" timeout 60.0
        assert "は、はい……。"
    testcase d_0350:
        description "chapters/5/script-ch5_3.rpy:651 ……そりゃだって。　まさかこんな場所におられるなんて　誰も思いませんよ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……そりゃだって。　まさかこんな場所におられるなんて　誰も思いませんよ。" timeout 60.0
        assert "……そりゃだって。　まさかこんな場所におられるなんて　誰も思いませんよ。"
    testcase d_0351:
        description "chapters/5/script-ch5_3.rpy:654 それに、ここまで近くで見たことが　ある人なんて、本当に地位のある人　だけなんでしょ？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "それに、ここまで近くで見たことが　ある人なんて、本当に地位のある人　だけなんでしょ？" timeout 60.0
        assert "それに、ここまで近くで見たことが　ある人なんて、本当に地位のある人　だけなんでしょ？"
    testcase d_0352:
        description "chapters/5/script-ch5_3.rpy:657 ウフフフフ……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ウフフフフ……。" timeout 60.0
        assert "ウフフフフ……。"
    testcase d_0353:
        description "chapters/5/script-ch5_3.rpy:681 だ、大丈夫なんですか？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "だ、大丈夫なんですか？" timeout 60.0
        assert "だ、大丈夫なんですか？"
    testcase d_0354:
        description "chapters/5/script-ch5_3.rpy:684 大丈夫です。　お城には許可を取っています。　もちろん、上層部だけですけど。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "大丈夫です。　お城には許可を取っています。　もちろん、上層部だけですけど。" timeout 60.0
        assert "大丈夫です。　お城には許可を取っています。　もちろん、上層部だけですけど。"
    testcase d_0355:
        description "chapters/5/script-ch5_3.rpy:687 これは、ひ・み・つ。　ですからね！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "これは、ひ・み・つ。　ですからね！" timeout 60.0
        assert "これは、ひ・み・つ。　ですからね！"
    testcase d_0356:
        description "chapters/5/script-ch5_3.rpy:692 は、はいっ！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "は、はいっ！" timeout 60.0
        assert "は、はいっ！"
    testcase d_0357:
        description "chapters/5/script-ch5_3.rpy:714 隣国での権力争いに巻き込まれた　幼いノエル王女は、忠臣の手で密かに　逃がされた。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "隣国での権力争いに巻き込まれた　幼いノエル王女は、忠臣の手で密かに　逃がされた。" timeout 60.0
        assert "隣国での権力争いに巻き込まれた　幼いノエル王女は、忠臣の手で密かに　逃がされた。"
    testcase d_0358:
        description "chapters/5/script-ch5_3.rpy:717 しかし、深い森の中で迷う中で、　記憶を失い捨て子同然の姿で老貴族に拾われた。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "しかし、深い森の中で迷う中で、　記憶を失い捨て子同然の姿で老貴族に拾われた。" timeout 60.0
        assert "しかし、深い森の中で迷う中で、　記憶を失い捨て子同然の姿で老貴族に拾われた。"
    testcase d_0359:
        description "chapters/5/script-ch5_3.rpy:720 ……毎夜、天空の二つの月を眺めては　ため息をつく少女。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……毎夜、天空の二つの月を眺めては　ため息をつく少女。" timeout 60.0
        assert "……毎夜、天空の二つの月を眺めては　ため息をつく少女。"
    testcase d_0360:
        description "chapters/5/script-ch5_3.rpy:723 自分に関われば良くないことが起こる。　失われた記憶の中で、少女はそれを　自覚していた。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "自分に関われば良くないことが起こる。　失われた記憶の中で、少女はそれを　自覚していた。" timeout 60.0
        assert "自分に関われば良くないことが起こる。　失われた記憶の中で、少女はそれを　自覚していた。"
    testcase d_0361:
        description "chapters/5/script-ch5_3.rpy:726 無理難題を言って求婚を断り続けるノエル。　しかし、噂を聞きつけた王子ケインとの　出会いが"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "無理難題を言って求婚を断り続けるノエル。　しかし、噂を聞きつけた王子ケインとの　出会いが、悲劇の始まりだった。" timeout 60.0
        assert "無理難題を言って求婚を断り続けるノエル。　しかし、噂を聞きつけた王子ケインとの　出会いが、悲劇の始まりだった。"
    testcase d_0362:
        description "chapters/5/script-ch5_3.rpy:729 そう、２人は恋に落ちてしまった。　というのが前回の続きね。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "そう、２人は恋に落ちてしまった。　というのが前回の続きね。" timeout 60.0
        assert "そう、２人は恋に落ちてしまった。　というのが前回の続きね。"
    testcase d_0363:
        description "chapters/5/script-ch5_3.rpy:735 それはいいんだけど、　もう発声練習は飽き飽きよ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "それはいいんだけど、　もう発声練習は飽き飽きよ。" timeout 60.0
        assert "それはいいんだけど、　もう発声練習は飽き飽きよ。"
    testcase d_0364:
        description "chapters/5/script-ch5_3.rpy:742 舞台の上で飛んだり跳ねたりとか、　まさかこんなに運動量が必要だなんて……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "舞台の上で飛んだり跳ねたりとか、　まさかこんなに運動量が必要だなんて……。" timeout 60.0
        assert "舞台の上で飛んだり跳ねたりとか、　まさかこんなに運動量が必要だなんて……。"
    testcase d_0365:
        description "chapters/5/script-ch5_3.rpy:748 ……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0366:
        description "chapters/5/script-ch5_3.rpy:755 ……お芝居って意外と大変なんですねぇ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……お芝居って意外と大変なんですねぇ。" timeout 60.0
        assert "……お芝居って意外と大変なんですねぇ。"
    testcase d_0367:
        description "chapters/5/script-ch5_3.rpy:762 ほらほら！　無駄口を叩かない！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ほらほら！　無駄口を叩かない！" timeout 60.0
        assert "ほらほら！　無駄口を叩かない！"
    testcase d_0368:
        description "chapters/5/script-ch5_3.rpy:765 文句を言ってる暇があったら、みっちりと　基礎を身につけることよ！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "文句を言ってる暇があったら、みっちりと　基礎を身につけることよ！" timeout 60.0
        assert "文句を言ってる暇があったら、みっちりと　基礎を身につけることよ！"
    testcase d_0369:
        description "chapters/5/script-ch5_3.rpy:768 舞台の上では、貴族だ、平民だ、　なんていう肩書きは役に立たないんだからね！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "舞台の上では、貴族だ、平民だ、　なんていう肩書きは役に立たないんだからね！" timeout 60.0
        assert "舞台の上では、貴族だ、平民だ、　なんていう肩書きは役に立たないんだからね！"
    testcase d_0370:
        description "chapters/5/script-ch5_3.rpy:775 今日は気が乗らないの。　先に上がらせてもらうわ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "今日は気が乗らないの。　先に上がらせてもらうわ。" timeout 60.0
        assert "今日は気が乗らないの。　先に上がらせてもらうわ。"
    testcase d_0371:
        description "chapters/5/script-ch5_3.rpy:782 ちょ、ちょっと！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ちょ、ちょっと！" timeout 60.0
        assert "ちょ、ちょっと！"
    testcase d_0372:
        description "chapters/5/script-ch5_3.rpy:787 基礎をつけるなら、別にここで練習しなくても　いいじゃない。　自主練習よ、自主練習。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "基礎をつけるなら、別にここで練習しなくても　いいじゃない。　自主練習よ、自主練習。" timeout 60.0
        assert "基礎をつけるなら、別にここで練習しなくても　いいじゃない。　自主練習よ、自主練習。"
    testcase d_0373:
        description "chapters/5/script-ch5_3.rpy:792 いいわ、出て行きなさい。　やる気がないのなら、いなくてもいいわ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "いいわ、出て行きなさい。　やる気がないのなら、いなくてもいいわ。" timeout 60.0
        assert "いいわ、出て行きなさい。　やる気がないのなら、いなくてもいいわ。"
    testcase d_0374:
        description "chapters/5/script-ch5_3.rpy:799 じゃあ、ぼくも……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "じゃあ、ぼくも……。" timeout 60.0
        assert "じゃあ、ぼくも……。"
    testcase d_0375:
        description "chapters/5/script-ch5_3.rpy:806 ……ちょっと、待ちなさいよ！　ギーシュ！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……ちょっと、待ちなさいよ！　ギーシュ！" timeout 60.0
        assert "……ちょっと、待ちなさいよ！　ギーシュ！"
    testcase d_0376:
        description "chapters/5/script-ch5_3.rpy:813 み、みなさん、落ち着いてください！　ここまで頑張ってやってきたのに。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "み、みなさん、落ち着いてください！　ここまで頑張ってやってきたのに。" timeout 60.0
        assert "み、みなさん、落ち着いてください！　ここまで頑張ってやってきたのに。"
    testcase d_0377:
        description "chapters/5/script-ch5_3.rpy:840 キュルケ！　ちょ、ちょっと……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "キュルケ！　ちょ、ちょっと……。" timeout 60.0
        assert "キュルケ！　ちょ、ちょっと……。"
    testcase d_0378:
        description "chapters/5/script-ch5_3.rpy:845 ……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0379:
        description "chapters/5/script-ch5_3.rpy:850 タ、タバサ！　キュルケを止めないと……。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "タ、タバサ！　キュルケを止めないと……。" timeout 60.0
        assert "タ、タバサ！　キュルケを止めないと……。"
    testcase d_0380:
        description "chapters/5/script-ch5_3.rpy:855 大丈夫。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "大丈夫。" timeout 60.0
        assert "大丈夫。"
    testcase d_0381:
        description "chapters/5/script-ch5_3.rpy:859 で、でも！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "で、でも！" timeout 60.0
        assert "で、でも！"
    testcase d_0382:
        description "chapters/5/script-ch5_3.rpy:883 モ、モンモン！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "モ、モンモン！" timeout 60.0
        assert "モ、モンモン！"
    testcase d_0383:
        description "chapters/5/script-ch5_3.rpy:888 緊急なのは分かるけど、　その呼び方、そろそろ直してくださらない？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "緊急なのは分かるけど、　その呼び方、そろそろ直してくださらない？" timeout 60.0
        assert "緊急なのは分かるけど、　その呼び方、そろそろ直してくださらない？"
    testcase d_0384:
        description "chapters/5/script-ch5_3.rpy:893 ご、ごめん！"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "ご、ごめん！" timeout 60.0
        assert "ご、ごめん！"
    testcase d_0385:
        description "chapters/5/script-ch5_3.rpy:898 ……言いたいことは分かってるわ。　安心なさい。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……言いたいことは分かってるわ。　安心なさい。" timeout 60.0
        assert "……言いたいことは分かってるわ。　安心なさい。"
    testcase d_0386:
        description "chapters/5/script-ch5_3.rpy:903 ……は、はい。　お願いしましゅ。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……は、はい。　お願いしましゅ。" timeout 60.0
        assert "……は、はい。　お願いしましゅ。"
    testcase d_0387:
        description "chapters/5/script-ch5_3.rpy:945 ……あら、ルイズは残るの？　意外ね。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……あら、ルイズは残るの？　意外ね。" timeout 60.0
        assert "……あら、ルイズは残るの？　意外ね。"
    testcase d_0388:
        description "chapters/5/script-ch5_3.rpy:951 ……あなたみたいに途中で音をあげるのは、　逃げ出すみたいで嫌いだし。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……あなたみたいに途中で音をあげるのは、　逃げ出すみたいで嫌いだし。" timeout 60.0
        assert "……あなたみたいに途中で音をあげるのは、　逃げ出すみたいで嫌いだし。"
    testcase d_0389:
        description "chapters/5/script-ch5_3.rpy:956 ……ふん、だ。　それじゃ、せいぜい頑張りなさい。"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until "……ふん、だ。　それじゃ、せいぜい頑張りなさい。" timeout 60.0
        assert "……ふん、だ。　それじゃ、せいぜい頑張りなさい。"
    testcase d_0390:
        description "chapters/5/script-ch5_4.rpy:134 どうして最近の若い子はみんなこうなの！　せっかくいい才能を持ってるのに、　もったいないわ"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "どうして最近の若い子はみんなこうなの！　せっかくいい才能を持ってるのに、　もったいないわ。" timeout 60.0
        assert "どうして最近の若い子はみんなこうなの！　せっかくいい才能を持ってるのに、　もったいないわ。"
    testcase d_0391:
        description "chapters/5/script-ch5_4.rpy:143 サイトさん……。　わたし、あの調子でずっとみんなの愚痴を　聞いてるんです……。"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "サイトさん……。　わたし、あの調子でずっとみんなの愚痴を　聞いてるんです……。" timeout 60.0
        assert "サイトさん……。　わたし、あの調子でずっとみんなの愚痴を　聞いてるんです……。"
    testcase d_0392:
        description "chapters/5/script-ch5_4.rpy:159 ちょっと、聞いてるの！　ホントに今の若い子達は！"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "ちょっと、聞いてるの！　ホントに今の若い子達は！" timeout 60.0
        assert "ちょっと、聞いてるの！　ホントに今の若い子達は！"
    testcase d_0393:
        description "chapters/5/script-ch5_4.rpy:185 あいつらは最高の仲間達です。　そりゃ、ワガママだったり、　鼻持ちならなかったりするけど…"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "あいつらは最高の仲間達です。　そりゃ、ワガママだったり、　鼻持ちならなかったりするけど……。" timeout 60.0
        assert "あいつらは最高の仲間達です。　そりゃ、ワガママだったり、　鼻持ちならなかったりするけど……。"
    testcase d_0394:
        description "chapters/5/script-ch5_4.rpy:188 でも、いいかげんなことをする奴らじゃ　ないです。"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "でも、いいかげんなことをする奴らじゃ　ないです。" timeout 60.0
        assert "でも、いいかげんなことをする奴らじゃ　ないです。"
    testcase d_0395:
        description "chapters/5/script-ch5_4.rpy:208 い、いや今回はあいつらのワガママも　悪いとは思うんですよ。"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "い、いや今回はあいつらのワガママも　悪いとは思うんですよ。" timeout 60.0
        assert "い、いや今回はあいつらのワガママも　悪いとは思うんですよ。"
    testcase d_0396:
        description "chapters/5/script-ch5_4.rpy:211 まあ、実家の体面とかいろいろ難しいことを　考えすぎてるんだと思うんです。"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "まあ、実家の体面とかいろいろ難しいことを　考えすぎてるんだと思うんです。" timeout 60.0
        assert "まあ、実家の体面とかいろいろ難しいことを　考えすぎてるんだと思うんです。"
    testcase d_0397:
        description "chapters/5/script-ch5_4.rpy:214 まぁ、貴族とはそういう生き物だからね。"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "まぁ、貴族とはそういう生き物だからね。" timeout 60.0
        assert "まぁ、貴族とはそういう生き物だからね。"
    testcase d_0398:
        description "chapters/5/script-ch5_4.rpy:234 まぁ、そうですね。　確かにワガママだし、人の話を聞かないし。　すぐ、平民だと言い出す。"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "まぁ、そうですね。　確かにワガママだし、人の話を聞かないし。　すぐ、平民だと言い出す。" timeout 60.0
        assert "まぁ、そうですね。　確かにワガママだし、人の話を聞かないし。　すぐ、平民だと言い出す。"
    testcase d_0399:
        description "chapters/5/script-ch5_4.rpy:237 でも、途中で投げ出すような　人達じゃないんです。　それだけは信じてもらえますか？"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "でも、途中で投げ出すような　人達じゃないんです。　それだけは信じてもらえますか？" timeout 60.0
        assert "でも、途中で投げ出すような　人達じゃないんです。　それだけは信じてもらえますか？"
    testcase d_0400:
        description "chapters/5/script-ch5_4.rpy:271 お、俺に言われても困りますよ。　あいつらのワガママにいつも振り回されてる　のは俺なんです"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "お、俺に言われても困りますよ。　あいつらのワガママにいつも振り回されてる　のは俺なんですから！" timeout 60.0
        assert "お、俺に言われても困りますよ。　あいつらのワガママにいつも振り回されてる　のは俺なんですから！"
    testcase d_0401:
        description "chapters/5/script-ch5_4.rpy:277 サイトも苦労してるようだな。"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "サイトも苦労してるようだな。" timeout 60.0
        assert "サイトも苦労してるようだな。"
    testcase d_0402:
        description "chapters/5/script-ch5_4.rpy:296 そういえば。　他の役者さんはどうされたんですか？　あまりお見かけしないんですけど。"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "そういえば。　他の役者さんはどうされたんですか？　あまりお見かけしないんですけど。" timeout 60.0
        assert "そういえば。　他の役者さんはどうされたんですか？　あまりお見かけしないんですけど。"
    testcase d_0403:
        description "chapters/5/script-ch5_4.rpy:308 今回はイメージに合う役者がいなくてね。"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "今回はイメージに合う役者がいなくてね。" timeout 60.0
        assert "今回はイメージに合う役者がいなくてね。"
    testcase d_0404:
        description "chapters/5/script-ch5_4.rpy:313 きみ達は素人ながら今回の芝居のイメージと　ぴったりで……それで是非とも使いたいと　声をか"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "きみ達は素人ながら今回の芝居のイメージと　ぴったりで……それで是非とも使いたいと　声をかけたのだけど。" timeout 60.0
        assert "きみ達は素人ながら今回の芝居のイメージと　ぴったりで……それで是非とも使いたいと　声をかけたのだけど。"
    testcase d_0405:
        description "chapters/5/script-ch5_4.rpy:319 そ、そうだったんですか！"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until "そ、そうだったんですか！" timeout 60.0
        assert "そ、そうだったんですか！"
    testcase d_0406:
        description "chapters/5/script-ch5_4.rpy:351 ……。"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0407:
        description "chapters/5/script-ch5_4.rpy:379 うわっ、わわっ！　気付いてたのか！"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "うわっ、わわっ！　気付いてたのか！" timeout 60.0
        assert "うわっ、わわっ！　気付いてたのか！"
    testcase d_0408:
        description "chapters/5/script-ch5_4.rpy:403 うわっ！　気付いてたのか！"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "うわっ！　気付いてたのか！" timeout 60.0
        assert "うわっ！　気付いてたのか！"
    testcase d_0409:
        description "chapters/5/script-ch5_4.rpy:433 うわわっ！　びっ、びっくりしたぁ！"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "うわわっ！　びっ、びっくりしたぁ！" timeout 60.0
        assert "うわわっ！　びっ、びっくりしたぁ！"
    testcase d_0410:
        description "chapters/5/script-ch5_4.rpy:450 統率術の本？"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "統率術の本？" timeout 60.0
        assert "統率術の本？"
    testcase d_0411:
        description "chapters/5/script-ch5_4.rpy:453 タイトルは「理想の上司になるための本」。"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "タイトルは「理想の上司になるための本」。" timeout 60.0
        assert "タイトルは「理想の上司になるための本」。"
    testcase d_0412:
        description "chapters/5/script-ch5_4.rpy:458 そ、そうなんだ。"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "そ、そうなんだ。" timeout 60.0
        assert "そ、そうなんだ。"
    testcase d_0413:
        description "chapters/5/script-ch5_4.rpy:463 大丈夫、あなたならできるわ。"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "大丈夫、あなたならできるわ。" timeout 60.0
        assert "大丈夫、あなたならできるわ。"
    testcase d_0414:
        description "chapters/5/script-ch5_4.rpy:466 な……！"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0415:
        description "chapters/5/script-ch5_4.rpy:471 自分を信じて。"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "自分を信じて。" timeout 60.0
        assert "自分を信じて。"
    testcase d_0416:
        description "chapters/5/script-ch5_4.rpy:476 あ、ああ！　分かった！"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "あ、ああ！　分かった！" timeout 60.0
        assert "あ、ああ！　分かった！"
    testcase d_0417:
        description "chapters/5/script-ch5_4.rpy:479 ありがとう、タバサ！　頑張ってみるよ！"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "ありがとう、タバサ！　頑張ってみるよ！" timeout 60.0
        assert "ありがとう、タバサ！　頑張ってみるよ！"
    testcase d_0418:
        description "chapters/5/script-ch5_4.rpy:487 本当に効いた。"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "本当に効いた。" timeout 60.0
        assert "本当に効いた。"
    testcase d_0419:
        description "chapters/5/script-ch5_4.rpy:499 タバサがあんなに励ましてくれるなんて。　頑張らないとな。"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "タバサがあんなに励ましてくれるなんて。　頑張らないとな。" timeout 60.0
        assert "タバサがあんなに励ましてくれるなんて。　頑張らないとな。"
    testcase d_0420:
        description "chapters/5/script-ch5_4.rpy:506 （……あ、相棒。　ちと、単純すぎねーか？）"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until "（……あ、相棒。　ちと、単純すぎねーか？）" timeout 60.0
        assert "（……あ、相棒。　ちと、単純すぎねーか？）"
    testcase d_0421:
        description "chapters/5/script-ch5_4.rpy:535 なんで、こんな劇団においでに　なったんですか！？"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "なんで、こんな劇団においでに　なったんですか！？" timeout 60.0
        assert "なんで、こんな劇団においでに　なったんですか！？"
    testcase d_0422:
        description "chapters/5/script-ch5_4.rpy:538 あら、わたくしだって劇団に興味があるのよ。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "あら、わたくしだって劇団に興味があるのよ。" timeout 60.0
        assert "あら、わたくしだって劇団に興味があるのよ。"
    testcase d_0423:
        description "chapters/5/script-ch5_4.rpy:541 だ、だからって舞台にまで立つ必要なんて！"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "だ、だからって舞台にまで立つ必要なんて！" timeout 60.0
        assert "だ、だからって舞台にまで立つ必要なんて！"
    testcase d_0424:
        description "chapters/5/script-ch5_4.rpy:552 あ、平賀くん！"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "あ、平賀くん！" timeout 60.0
        assert "あ、平賀くん！"
    testcase d_0425:
        description "chapters/5/script-ch5_4.rpy:558 ……ど、どもッス。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "……ど、どもッス。" timeout 60.0
        assert "……ど、どもッス。"
    testcase d_0426:
        description "chapters/5/script-ch5_4.rpy:565 お疲れさまです。　使い魔さん。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "お疲れさまです。　使い魔さん。" timeout 60.0
        assert "お疲れさまです。　使い魔さん。"
    testcase d_0427:
        description "chapters/5/script-ch5_4.rpy:571 本当に大丈夫なんですか？　こんなことをしてて。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "本当に大丈夫なんですか？　こんなことをしてて。" timeout 60.0
        assert "本当に大丈夫なんですか？　こんなことをしてて。"
    testcase d_0428:
        description "chapters/5/script-ch5_4.rpy:578 だ、大丈夫なワケないでしょ！"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "だ、大丈夫なワケないでしょ！" timeout 60.0
        assert "だ、大丈夫なワケないでしょ！"
    testcase d_0429:
        description "chapters/5/script-ch5_4.rpy:583 大丈夫ですよ……。　民衆にバレなければ。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "大丈夫ですよ……。　民衆にバレなければ。" timeout 60.0
        assert "大丈夫ですよ……。　民衆にバレなければ。"
    testcase d_0430:
        description "chapters/5/script-ch5_4.rpy:588 そ、そんないい加減な！"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "そ、そんないい加減な！" timeout 60.0
        assert "そ、そんないい加減な！"
    testcase d_0431:
        description "chapters/5/script-ch5_4.rpy:595 あ、で、でも。　皆さんダンスや、演技がとても上手なんですね。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "あ、で、でも。　皆さんダンスや、演技がとても上手なんですね。" timeout 60.0
        assert "あ、で、でも。　皆さんダンスや、演技がとても上手なんですね。"
    testcase d_0432:
        description "chapters/5/script-ch5_4.rpy:598 ま、まぁ、ダンスは貴族のたしなみだし……。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "ま、まぁ、ダンスは貴族のたしなみだし……。" timeout 60.0
        assert "ま、まぁ、ダンスは貴族のたしなみだし……。"
    testcase d_0433:
        description "chapters/5/script-ch5_4.rpy:603 はあ……貴族のたしなみかぁ……。　それにひきかえ私なんか……。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "はあ……貴族のたしなみかぁ……。　それにひきかえ私なんか……。" timeout 60.0
        assert "はあ……貴族のたしなみかぁ……。　それにひきかえ私なんか……。"
    testcase d_0434:
        description "chapters/5/script-ch5_4.rpy:608 （相棒、何か言ってやれ……。　何か本気で落ち込んでるぞ？）"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "（相棒、何か言ってやれ……。　何か本気で落ち込んでるぞ？）" timeout 60.0
        assert "（相棒、何か言ってやれ……。　何か本気で落ち込んでるぞ？）"
    testcase d_0435:
        description "chapters/5/script-ch5_4.rpy:621 そ、そんなこといわれても。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "そ、そんなこといわれても。" timeout 60.0
        assert "そ、そんなこといわれても。"
    testcase d_0436:
        description "chapters/5/script-ch5_4.rpy:641 女の子の価値はダンスとかじゃないって！"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "女の子の価値はダンスとかじゃないって！" timeout 60.0
        assert "女の子の価値はダンスとかじゃないって！"
    testcase d_0437:
        description "chapters/5/script-ch5_4.rpy:647 え、本当？"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "え、本当？" timeout 60.0
        assert "え、本当？"
    testcase d_0438:
        description "chapters/5/script-ch5_4.rpy:650 ちょっとダンスが出来たからって　なんだっていうんだ！　春奈にはルイズにないものがあるさ！"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "ちょっとダンスが出来たからって　なんだっていうんだ！　春奈にはルイズにないものがあるさ！" timeout 60.0
        assert "ちょっとダンスが出来たからって　なんだっていうんだ！　春奈にはルイズにないものがあるさ！"
    testcase d_0439:
        description "chapters/5/script-ch5_4.rpy:657 サイト、参考までに聞くけど。　わたしになくてハルナが持ってる　ものってなぁに？"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "サイト、参考までに聞くけど。　わたしになくてハルナが持ってる　ものってなぁに？" timeout 60.0
        assert "サイト、参考までに聞くけど。　わたしになくてハルナが持ってる　ものってなぁに？"
    testcase d_0440:
        description "chapters/5/script-ch5_4.rpy:664 そ、そりゃ、その……。　なんだろうねぇ。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "そ、そりゃ、その……。　なんだろうねぇ。" timeout 60.0
        assert "そ、そりゃ、その……。　なんだろうねぇ。"
    testcase d_0441:
        description "chapters/5/script-ch5_4.rpy:671 平賀くん……。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "平賀くん……。" timeout 60.0
        assert "平賀くん……。"
    testcase d_0442:
        description "chapters/5/script-ch5_4.rpy:687 教えてもらえばいいんじゃないか？　ルイズにダンスとか……。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "教えてもらえばいいんじゃないか？　ルイズにダンスとか……。" timeout 60.0
        assert "教えてもらえばいいんじゃないか？　ルイズにダンスとか……。"
    testcase d_0443:
        description "chapters/5/script-ch5_4.rpy:693 へ?"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0444:
        description "chapters/5/script-ch5_4.rpy:696 この機会に、貴族のたしなみっていうのを　勉強したらいいじゃん。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "この機会に、貴族のたしなみっていうのを　勉強したらいいじゃん。" timeout 60.0
        assert "この機会に、貴族のたしなみっていうのを　勉強したらいいじゃん。"
    testcase d_0445:
        description "chapters/5/script-ch5_4.rpy:701 そ、そうだよね。　これを良い機会と思わなくちゃ。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "そ、そうだよね。　これを良い機会と思わなくちゃ。" timeout 60.0
        assert "そ、そうだよね。　これを良い機会と思わなくちゃ。"
    testcase d_0446:
        description "chapters/5/script-ch5_4.rpy:717 春奈には春奈の良いところがあるって！"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "春奈には春奈の良いところがあるって！" timeout 60.0
        assert "春奈には春奈の良いところがあるって！"
    testcase d_0447:
        description "chapters/5/script-ch5_4.rpy:723 ……そ、そうかな？"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "……そ、そうかな？" timeout 60.0
        assert "……そ、そうかな？"
    testcase d_0448:
        description "chapters/5/script-ch5_4.rpy:728 た、たぶん。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "た、たぶん。" timeout 60.0
        assert "た、たぶん。"
    testcase d_0449:
        description "chapters/5/script-ch5_4.rpy:733 ふふふ……ありがとう、平賀くん。　励ましてくれて。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "ふふふ……ありがとう、平賀くん。　励ましてくれて。" timeout 60.0
        assert "ふふふ……ありがとう、平賀くん。　励ましてくれて。"
    testcase d_0450:
        description "chapters/5/script-ch5_4.rpy:754 とりあえず、サイトにもダンスが　上手くなってもらわないとね。　このままじゃ、ぜんぜん駄目"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "とりあえず、サイトにもダンスが　上手くなってもらわないとね。　このままじゃ、ぜんぜん駄目だわ。" timeout 60.0
        assert "とりあえず、サイトにもダンスが　上手くなってもらわないとね。　このままじゃ、ぜんぜん駄目だわ。"
    testcase d_0451:
        description "chapters/5/script-ch5_4.rpy:759 げ、げぇっ！　やっぱりそうなる？"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "げ、げぇっ！　やっぱりそうなる？" timeout 60.0
        assert "げ、げぇっ！　やっぱりそうなる？"
    testcase d_0452:
        description "chapters/5/script-ch5_4.rpy:766 そ、そうですね。　平賀くんにも頑張ってもらわないと！"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "そ、そうですね。　平賀くんにも頑張ってもらわないと！" timeout 60.0
        assert "そ、そうですね。　平賀くんにも頑張ってもらわないと！"
    testcase d_0453:
        description "chapters/5/script-ch5_4.rpy:773 じゃあ、わたくしもお手伝いするわ。"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "じゃあ、わたくしもお手伝いするわ。" timeout 60.0
        assert "じゃあ、わたくしもお手伝いするわ。"
    testcase d_0454:
        description "chapters/5/script-ch5_4.rpy:785 た、助けてぇぇぇっ！"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until "た、助けてぇぇぇっ！" timeout 60.0
        assert "た、助けてぇぇぇっ！"
    testcase d_0455:
        description "chapters/5/script-ch5_4.rpy:808 やぁ、キュルケ。"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "やぁ、キュルケ。" timeout 60.0
        assert "やぁ、キュルケ。"
    testcase d_0456:
        description "chapters/5/script-ch5_4.rpy:814 ……キャッ！　あら、どうしたの？　ダーリン？"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "……キャッ！　あら、どうしたの？　ダーリン？" timeout 60.0
        assert "……キャッ！　あら、どうしたの？　ダーリン？"
    testcase d_0457:
        description "chapters/5/script-ch5_4.rpy:820 えっと、だな……。"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "えっと、だな……。" timeout 60.0
        assert "えっと、だな……。"
    testcase d_0458:
        description "chapters/5/script-ch5_4.rpy:825 ……練習には戻らないのか、でしょう？"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "……練習には戻らないのか、でしょう？" timeout 60.0
        assert "……練習には戻らないのか、でしょう？"
    testcase d_0459:
        description "chapters/5/script-ch5_4.rpy:828 うっ……いや、まあ……。　……そうです。"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "うっ……いや、まあ……。　……そうです。" timeout 60.0
        assert "うっ……いや、まあ……。　……そうです。"
    testcase d_0460:
        description "chapters/5/script-ch5_4.rpy:833 え～～。　だって、面倒くさいし……。"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "え～～。　だって、面倒くさいし……。" timeout 60.0
        assert "え～～。　だって、面倒くさいし……。"
    testcase d_0461:
        description "chapters/5/script-ch5_4.rpy:854 め、面倒くさいって……そんないい加減な！"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "め、面倒くさいって……そんないい加減な！" timeout 60.0
        assert "め、面倒くさいって……そんないい加減な！"
    testcase d_0462:
        description "chapters/5/script-ch5_4.rpy:859 もう、いいじゃない。　そんなこと……。　飽きちゃったんだし。"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "もう、いいじゃない。　そんなこと……。　飽きちゃったんだし。" timeout 60.0
        assert "もう、いいじゃない。　そんなこと……。　飽きちゃったんだし。"
    testcase d_0463:
        description "chapters/5/script-ch5_4.rpy:862 そうはいってもさ！"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "そうはいってもさ！" timeout 60.0
        assert "そうはいってもさ！"
    testcase d_0464:
        description "chapters/5/script-ch5_4.rpy:865 ウフフフフ……。"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "ウフフフフ……。" timeout 60.0
        assert "ウフフフフ……。"
    testcase d_0465:
        description "chapters/5/script-ch5_4.rpy:882 なあ、戻ってこいよ……。"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "なあ、戻ってこいよ……。" timeout 60.0
        assert "なあ、戻ってこいよ……。"
    testcase d_0466:
        description "chapters/5/script-ch5_4.rpy:887 どうしようかな～～？"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "どうしようかな～～？" timeout 60.0
        assert "どうしようかな～～？"
    testcase d_0467:
        description "chapters/5/script-ch5_4.rpy:892 やっぱり舞台で映えるのは　キュルケじゃないと無理だって！"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "やっぱり舞台で映えるのは　キュルケじゃないと無理だって！" timeout 60.0
        assert "やっぱり舞台で映えるのは　キュルケじゃないと無理だって！"
    testcase d_0468:
        description "chapters/5/script-ch5_4.rpy:897 ……あらあら、ダーリンもそう思う？"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "……あらあら、ダーリンもそう思う？" timeout 60.0
        assert "……あらあら、ダーリンもそう思う？"
    testcase d_0469:
        description "chapters/5/script-ch5_4.rpy:904 思う！　思う！"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "思う！　思う！" timeout 60.0
        assert "思う！　思う！"
    testcase d_0470:
        description "chapters/5/script-ch5_4.rpy:921 そ、そりゃ俺もサボりたいけどさ……。"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "そ、そりゃ俺もサボりたいけどさ……。" timeout 60.0
        assert "そ、そりゃ俺もサボりたいけどさ……。"
    testcase d_0471:
        description "chapters/5/script-ch5_4.rpy:926 む、別にあたしはサボってるわけじゃないわよ。"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "む、別にあたしはサボってるわけじゃないわよ。" timeout 60.0
        assert "む、別にあたしはサボってるわけじゃないわよ。"
    testcase d_0472:
        description "chapters/5/script-ch5_4.rpy:938 あ！　い、いいじゃない！　気にしないで！"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "あ！　い、いいじゃない！　気にしないで！" timeout 60.0
        assert "あ！　い、いいじゃない！　気にしないで！"
    testcase d_0473:
        description "chapters/5/script-ch5_4.rpy:955 ダーリン、安心して。　戻らないのにはちゃんと理由があるのよ。　それで、今はちょっと忙しい"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "ダーリン、安心して。　戻らないのにはちゃんと理由があるのよ。　それで、今はちょっと忙しいだけ。" timeout 60.0
        assert "ダーリン、安心して。　戻らないのにはちゃんと理由があるのよ。　それで、今はちょっと忙しいだけ。"
    testcase d_0474:
        description "chapters/5/script-ch5_4.rpy:963 はいはい！　この続きはまたこんどね！"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "はいはい！　この続きはまたこんどね！" timeout 60.0
        assert "はいはい！　この続きはまたこんどね！"
    testcase d_0475:
        description "chapters/5/script-ch5_4.rpy:968 ちょ、ちょっと！　キュルケ！"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "ちょ、ちょっと！　キュルケ！" timeout 60.0
        assert "ちょ、ちょっと！　キュルケ！"
    testcase d_0476:
        description "chapters/5/script-ch5_4.rpy:973 じゃあね～～。　ダーリン～～。"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "じゃあね～～。　ダーリン～～。" timeout 60.0
        assert "じゃあね～～。　ダーリン～～。"
    testcase d_0477:
        description "chapters/5/script-ch5_4.rpy:979 お、おいっ！"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "お、おいっ！" timeout 60.0
        assert "お、おいっ！"
    testcase d_0478:
        description "chapters/5/script-ch5_4.rpy:984 あ～あ、なんだか煙にまかれちゃったな。"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until "あ～あ、なんだか煙にまかれちゃったな。" timeout 60.0
        assert "あ～あ、なんだか煙にまかれちゃったな。"
    testcase d_0479:
        description "chapters/5/script-ch5_4.rpy:1013 よう、モンモン。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "よう、モンモン。" timeout 60.0
        assert "よう、モンモン。"
    testcase d_0480:
        description "chapters/5/script-ch5_4.rpy:1018 あら、サイト。　こんなところで奇遇ね。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "あら、サイト。　こんなところで奇遇ね。" timeout 60.0
        assert "あら、サイト。　こんなところで奇遇ね。"
    testcase d_0481:
        description "chapters/5/script-ch5_4.rpy:1025 おい、ぼくのことは無視かい！"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "おい、ぼくのことは無視かい！" timeout 60.0
        assert "おい、ぼくのことは無視かい！"
    testcase d_0482:
        description "chapters/5/script-ch5_4.rpy:1030 ああ、ギーシュもいたのか……。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "ああ、ギーシュもいたのか……。" timeout 60.0
        assert "ああ、ギーシュもいたのか……。"
    testcase d_0483:
        description "chapters/5/script-ch5_4.rpy:1033 なんなんだい、そのあからさまな扱いの悪さは！"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "なんなんだい、そのあからさまな扱いの悪さは！" timeout 60.0
        assert "なんなんだい、そのあからさまな扱いの悪さは！"
    testcase d_0484:
        description "chapters/5/script-ch5_4.rpy:1054 気のせいだって。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "気のせいだって。" timeout 60.0
        assert "気のせいだって。"
    testcase d_0485:
        description "chapters/5/script-ch5_4.rpy:1059 そうなのかなぁ、やっぱり？"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "そうなのかなぁ、やっぱり？" timeout 60.0
        assert "そうなのかなぁ、やっぱり？"
    testcase d_0486:
        description "chapters/5/script-ch5_4.rpy:1064 まさか、きみはぼくのモンモランシーまで　狙ってるのではあるまいな？"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "まさか、きみはぼくのモンモランシーまで　狙ってるのではあるまいな？" timeout 60.0
        assert "まさか、きみはぼくのモンモランシーまで　狙ってるのではあるまいな？"
    testcase d_0487:
        description "chapters/5/script-ch5_4.rpy:1071 えー！"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "えー！" timeout 60.0
        assert "えー！"
    testcase d_0488:
        description "chapters/5/script-ch5_4.rpy:1077 な、何を頬を赤らめてるんだい？　モンモランシー？"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "な、何を頬を赤らめてるんだい？　モンモランシー？" timeout 60.0
        assert "な、何を頬を赤らめてるんだい？　モンモランシー？"
    testcase d_0489:
        description "chapters/5/script-ch5_4.rpy:1082 そ、そんな……。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "そ、そんな……。" timeout 60.0
        assert "そ、そんな……。"
    testcase d_0490:
        description "chapters/5/script-ch5_4.rpy:1089 そ、そんなことより！"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "そ、そんなことより！" timeout 60.0
        assert "そ、そんなことより！"
    testcase d_0491:
        description "chapters/5/script-ch5_4.rpy:1107 ……気にするなって！"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "……気にするなって！" timeout 60.0
        assert "……気にするなって！"
    testcase d_0492:
        description "chapters/5/script-ch5_4.rpy:1112 否定しろよ！"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "否定しろよ！" timeout 60.0
        assert "否定しろよ！"
    testcase d_0493:
        description "chapters/5/script-ch5_4.rpy:1119 なんだか妥当な扱いのような気もするけど。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "なんだか妥当な扱いのような気もするけど。" timeout 60.0
        assert "なんだか妥当な扱いのような気もするけど。"
    testcase d_0494:
        description "chapters/5/script-ch5_4.rpy:1124 モンモランシー！"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "モンモランシー！" timeout 60.0
        assert "モンモランシー！"
    testcase d_0495:
        description "chapters/5/script-ch5_4.rpy:1131 そ、そんなことよりも！"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "そ、そんなことよりも！" timeout 60.0
        assert "そ、そんなことよりも！"
    testcase d_0496:
        description "chapters/5/script-ch5_4.rpy:1153 きみは今、なにかとんでもないことを　言わなかったか？"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "きみは今、なにかとんでもないことを　言わなかったか？" timeout 60.0
        assert "きみは今、なにかとんでもないことを　言わなかったか？"
    testcase d_0497:
        description "chapters/5/script-ch5_4.rpy:1158 あ、いや。　なにも言ってないぞ。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "あ、いや。　なにも言ってないぞ。" timeout 60.0
        assert "あ、いや。　なにも言ってないぞ。"
    testcase d_0498:
        description "chapters/5/script-ch5_4.rpy:1163 そうか。聞き違いか。　ははは、良かった。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "そうか。聞き違いか。　ははは、良かった。" timeout 60.0
        assert "そうか。聞き違いか。　ははは、良かった。"
    testcase d_0499:
        description "chapters/5/script-ch5_4.rpy:1170 そんなことよりも。　なにか用事があったのではなくて？"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "そんなことよりも。　なにか用事があったのではなくて？" timeout 60.0
        assert "そんなことよりも。　なにか用事があったのではなくて？"
    testcase d_0500:
        description "chapters/5/script-ch5_4.rpy:1177 ああ。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "ああ。" timeout 60.0
        assert "ああ。"
    testcase d_0501:
        description "chapters/5/script-ch5_4.rpy:1192 なあ、舞台の練習に戻らないのか？"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "なあ、舞台の練習に戻らないのか？" timeout 60.0
        assert "なあ、舞台の練習に戻らないのか？"
    testcase d_0502:
        description "chapters/5/script-ch5_4.rpy:1197 やっぱり、その話ね。　ごめんなさい。　もうしばらくはダメよ。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "やっぱり、その話ね。　ごめんなさい。　もうしばらくはダメよ。" timeout 60.0
        assert "やっぱり、その話ね。　ごめんなさい。　もうしばらくはダメよ。"
    testcase d_0503:
        description "chapters/5/script-ch5_4.rpy:1202 まぁ、貴族だからいろいろ大変だと　思うんだけどさ……。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "まぁ、貴族だからいろいろ大変だと　思うんだけどさ……。" timeout 60.0
        assert "まぁ、貴族だからいろいろ大変だと　思うんだけどさ……。"
    testcase d_0504:
        description "chapters/5/script-ch5_4.rpy:1209 あ、いや！　それは別にもういいんだ。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "あ、いや！　それは別にもういいんだ。" timeout 60.0
        assert "あ、いや！　それは別にもういいんだ。"
    testcase d_0505:
        description "chapters/5/script-ch5_4.rpy:1214 じ、じゃあ。　なんで……！"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "じ、じゃあ。　なんで……！" timeout 60.0
        assert "じ、じゃあ。　なんで……！"
    testcase d_0506:
        description "chapters/5/script-ch5_4.rpy:1219 いやその、なんだ。　キュ、キュルケが……。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "いやその、なんだ。　キュ、キュルケが……。" timeout 60.0
        assert "いやその、なんだ。　キュ、キュルケが……。"
    testcase d_0507:
        description "chapters/5/script-ch5_4.rpy:1224 へ？　キュルケが？"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "へ？　キュルケが？" timeout 60.0
        assert "へ？　キュルケが？"
    testcase d_0508:
        description "chapters/5/script-ch5_4.rpy:1231 バカっ！"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "バカっ！" timeout 60.0
        assert "バカっ！"
    testcase d_0509:
        description "chapters/5/script-ch5_4.rpy:1240 ぐはっ！"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "ぐはっ！" timeout 60.0
        assert "ぐはっ！"
    testcase d_0510:
        description "chapters/5/script-ch5_4.rpy:1243 ホントにもう！　口が軽いんだから！"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "ホントにもう！　口が軽いんだから！" timeout 60.0
        assert "ホントにもう！　口が軽いんだから！"
    testcase d_0511:
        description "chapters/5/script-ch5_4.rpy:1250 モ、モンモランシー！？"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "モ、モンモランシー！？" timeout 60.0
        assert "モ、モンモランシー！？"
    testcase d_0512:
        description "chapters/5/script-ch5_4.rpy:1255 こちらの都合がつき次第、劇場には戻りますから、　安心してください。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "こちらの都合がつき次第、劇場には戻りますから、　安心してください。" timeout 60.0
        assert "こちらの都合がつき次第、劇場には戻りますから、　安心してください。"
    testcase d_0513:
        description "chapters/5/script-ch5_4.rpy:1260 は、はい……。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "は、はい……。" timeout 60.0
        assert "は、はい……。"
    testcase d_0514:
        description "chapters/5/script-ch5_4.rpy:1267 それでは、わたし達は急ぎますので。　で、では～～。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "それでは、わたし達は急ぎますので。　で、では～～。" timeout 60.0
        assert "それでは、わたし達は急ぎますので。　で、では～～。"
    testcase d_0515:
        description "chapters/5/script-ch5_4.rpy:1274 ひ、ひっぱらないで。　モンモランシー～～～。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "ひ、ひっぱらないで。　モンモランシー～～～。" timeout 60.0
        assert "ひ、ひっぱらないで。　モンモランシー～～～。"
    testcase d_0516:
        description "chapters/5/script-ch5_4.rpy:1281 ああっ！　逃げられた。"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until "ああっ！　逃げられた。" timeout 60.0
        assert "ああっ！　逃げられた。"
    testcase d_0517:
        description "chapters/5/script-ch5_5.rpy:43 はぁ、今日も練習。　明日も練習……。　それにしても、なにか釈然としないわね。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "はぁ、今日も練習。　明日も練習……。　それにしても、なにか釈然としないわね。" timeout 60.0
        assert "はぁ、今日も練習。　明日も練習……。　それにしても、なにか釈然としないわね。"
    testcase d_0518:
        description "chapters/5/script-ch5_5.rpy:55 ……あ、あれ？　ハルナ、いたんだ？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……あ、あれ？　ハルナ、いたんだ？" timeout 60.0
        assert "……あ、あれ？　ハルナ、いたんだ？"
    testcase d_0519:
        description "chapters/5/script-ch5_5.rpy:58 き、きゃあっ！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "き、きゃあっ！" timeout 60.0
        assert "き、きゃあっ！"
    testcase d_0520:
        description "chapters/5/script-ch5_5.rpy:61 な、なによ！　わたしよ！　わたし！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "な、なによ！　わたしよ！　わたし！" timeout 60.0
        assert "な、なによ！　わたしよ！　わたし！"
    testcase d_0521:
        description "chapters/5/script-ch5_5.rpy:64 ……って！　え？　なんで、ムネがないの？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……って！　え？　なんで、ムネがないの？" timeout 60.0
        assert "……って！　え？　なんで、ムネがないの？"
    testcase d_0522:
        description "chapters/5/script-ch5_5.rpy:67 い、いやっ！　み、見ないでください！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "い、いやっ！　み、見ないでください！" timeout 60.0
        assert "い、いやっ！　み、見ないでください！"
    testcase d_0523:
        description "chapters/5/script-ch5_5.rpy:70 ……な、なによそれ！　ハルナのムネは上げ底だったの？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……な、なによそれ！　ハルナのムネは上げ底だったの？" timeout 60.0
        assert "……な、なによそれ！　ハルナのムネは上げ底だったの？"
    testcase d_0524:
        description "chapters/5/script-ch5_5.rpy:73 ご、ごめん！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "ご、ごめん！" timeout 60.0
        assert "ご、ごめん！"
    testcase d_0525:
        description "chapters/5/script-ch5_5.rpy:76 ごめんなさいじゃないわよ！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "ごめんなさいじゃないわよ！" timeout 60.0
        assert "ごめんなさいじゃないわよ！"
    testcase d_0526:
        description "chapters/5/script-ch5_5.rpy:79 そ、その詰め物のせいで、　どれだけわたしが小さな胸を痛めて……、　もとい肩身の狭い思いを"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "そ、その詰め物のせいで、　どれだけわたしが小さな胸を痛めて……、　もとい肩身の狭い思いをしたと思ってるのよ！" timeout 60.0
        assert "そ、その詰め物のせいで、　どれだけわたしが小さな胸を痛めて……、　もとい肩身の狭い思いをしたと思ってるのよ！"
    testcase d_0527:
        description "chapters/5/script-ch5_5.rpy:82 お願い！　みんなには黙っていて！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "お願い！　みんなには黙っていて！" timeout 60.0
        assert "お願い！　みんなには黙っていて！"
    testcase d_0528:
        description "chapters/5/script-ch5_5.rpy:85 ……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0529:
        description "chapters/5/script-ch5_5.rpy:88 ……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0530:
        description "chapters/5/script-ch5_5.rpy:91 ……まったく、仕方ないわね。　分かったわよ。　黙っててあげる。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……まったく、仕方ないわね。　分かったわよ。　黙っててあげる。" timeout 60.0
        assert "……まったく、仕方ないわね。　分かったわよ。　黙っててあげる。"
    testcase d_0531:
        description "chapters/5/script-ch5_5.rpy:94 ……あ、ありがとう……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……あ、ありがとう……。" timeout 60.0
        assert "……あ、ありがとう……。"
    testcase d_0532:
        description "chapters/5/script-ch5_5.rpy:97 ……昔、見栄をはって……パッドを一枚、　また一枚と入れていくうちに後戻り　できなくなって"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……昔、見栄をはって……パッドを一枚、　また一枚と入れていくうちに後戻り　できなくなって……とうとう……。" timeout 60.0
        assert "……昔、見栄をはって……パッドを一枚、　また一枚と入れていくうちに後戻り　できなくなって……とうとう……。"
    testcase d_0533:
        description "chapters/5/script-ch5_5.rpy:100 ……ふ、ふぅん。　パッドってこれのこと？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……ふ、ふぅん。　パッドってこれのこと？" timeout 60.0
        assert "……ふ、ふぅん。　パッドってこれのこと？"
    testcase d_0534:
        description "chapters/5/script-ch5_5.rpy:103 ……う、うん。　こうやってつける……、上げ底というか……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……う、うん。　こうやってつける……、上げ底というか……。" timeout 60.0
        assert "……う、うん。　こうやってつける……、上げ底というか……。"
    testcase d_0535:
        description "chapters/5/script-ch5_5.rpy:106 ……私達の世界にある、女の子の秘密道具なの。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……私達の世界にある、女の子の秘密道具なの。" timeout 60.0
        assert "……私達の世界にある、女の子の秘密道具なの。"
    testcase d_0536:
        description "chapters/5/script-ch5_5.rpy:109 ……ふ、ふ～ん。　変な形ね。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……ふ、ふ～ん。　変な形ね。" timeout 60.0
        assert "……ふ、ふ～ん。　変な形ね。"
    testcase d_0537:
        description "chapters/5/script-ch5_5.rpy:112 ……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0538:
        description "chapters/5/script-ch5_5.rpy:115 ……で、でも。　すばらしいわ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……で、でも。　すばらしいわ。" timeout 60.0
        assert "……で、でも。　すばらしいわ。"
    testcase d_0539:
        description "chapters/5/script-ch5_5.rpy:118 いま初めて、サイトがいた世界に興味と　尊敬を感じたわ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "いま初めて、サイトがいた世界に興味と　尊敬を感じたわ。" timeout 60.0
        assert "いま初めて、サイトがいた世界に興味と　尊敬を感じたわ。"
    testcase d_0540:
        description "chapters/5/script-ch5_5.rpy:121 最近はつける必要ないと思ってたんだけど、　平賀くん、胸の大きい女の子が　好きみたいだし…"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "最近はつける必要ないと思ってたんだけど、　平賀くん、胸の大きい女の子が　好きみたいだし……。" timeout 60.0
        assert "最近はつける必要ないと思ってたんだけど、　平賀くん、胸の大きい女の子が　好きみたいだし……。"
    testcase d_0541:
        description "chapters/5/script-ch5_5.rpy:124 そうよね。　本人は興味なさそうなふりをしてる　みたいだけど、バレバレよ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "そうよね。　本人は興味なさそうなふりをしてる　みたいだけど、バレバレよ。" timeout 60.0
        assert "そうよね。　本人は興味なさそうなふりをしてる　みたいだけど、バレバレよ。"
    testcase d_0542:
        description "chapters/5/script-ch5_5.rpy:127 ルイズさん、ごめんなさい。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "ルイズさん、ごめんなさい。" timeout 60.0
        assert "ルイズさん、ごめんなさい。"
    testcase d_0543:
        description "chapters/5/script-ch5_5.rpy:130 いえ、いいのよハルナ。　すべてはあのバカ犬が悪いのよ。　女の子の気持ち、分かってくれない"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "いえ、いいのよハルナ。　すべてはあのバカ犬が悪いのよ。　女の子の気持ち、分かってくれないんだから。" timeout 60.0
        assert "いえ、いいのよハルナ。　すべてはあのバカ犬が悪いのよ。　女の子の気持ち、分かってくれないんだから。"
    testcase d_0544:
        description "chapters/5/script-ch5_5.rpy:133 そうよ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "そうよ。" timeout 60.0
        assert "そうよ。"
    testcase d_0545:
        description "chapters/5/script-ch5_5.rpy:136 ……プッ、くすくすくす。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……プッ、くすくすくす。" timeout 60.0
        assert "……プッ、くすくすくす。"
    testcase d_0546:
        description "chapters/5/script-ch5_5.rpy:139 あは、あはははは……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "あは、あはははは……。" timeout 60.0
        assert "あは、あはははは……。"
    testcase d_0547:
        description "chapters/5/script-ch5_5.rpy:154 なんか、楽しそうに笑ってるぞ？　……あの２人……何を話してたんだ？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "なんか、楽しそうに笑ってるぞ？　……あの２人……何を話してたんだ？" timeout 60.0
        assert "なんか、楽しそうに笑ってるぞ？　……あの２人……何を話してたんだ？"
    testcase d_0548:
        description "chapters/5/script-ch5_5.rpy:159 相棒。　まぁ、聞かぬが華ってヤツだよ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "相棒。　まぁ、聞かぬが華ってヤツだよ。" timeout 60.0
        assert "相棒。　まぁ、聞かぬが華ってヤツだよ。"
    testcase d_0549:
        description "chapters/5/script-ch5_5.rpy:164 なによ、それ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "なによ、それ。" timeout 60.0
        assert "なによ、それ。"
    testcase d_0550:
        description "chapters/5/script-ch5_5.rpy:197 諸君、注目っ！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "諸君、注目っ！" timeout 60.0
        assert "諸君、注目っ！"
    testcase d_0551:
        description "chapters/5/script-ch5_5.rpy:200 台本も上がったし、基礎も大分出来るように　なってきたので、本格的に立ち稽古に　入ろうと思"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "台本も上がったし、基礎も大分出来るように　なってきたので、本格的に立ち稽古に　入ろうと思います。" timeout 60.0
        assert "台本も上がったし、基礎も大分出来るように　なってきたので、本格的に立ち稽古に　入ろうと思います。"
    testcase d_0552:
        description "chapters/5/script-ch5_5.rpy:206 え、ついに……ですか？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "え、ついに……ですか？" timeout 60.0
        assert "え、ついに……ですか？"
    testcase d_0553:
        description "chapters/5/script-ch5_5.rpy:213 やりましたね、みなさん。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "やりましたね、みなさん。" timeout 60.0
        assert "やりましたね、みなさん。"
    testcase d_0554:
        description "chapters/5/script-ch5_5.rpy:216 ……まあ、いない人達はしょうがないので、　それでは現時点でイメージしてる　主な配役を発表"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……まあ、いない人達はしょうがないので、　それでは現時点でイメージしてる　主な配役を発表します。" timeout 60.0
        assert "……まあ、いない人達はしょうがないので、　それでは現時点でイメージしてる　主な配役を発表します。"
    testcase d_0555:
        description "chapters/5/script-ch5_5.rpy:219 っと、その前に後半の筋ね……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "っと、その前に後半の筋ね……。" timeout 60.0
        assert "っと、その前に後半の筋ね……。"
    testcase d_0556:
        description "chapters/5/script-ch5_5.rpy:225 ２人の恋が王子の求婚にまで進展していた頃、　少女の故郷である敵国で疫病が流行り、王族が　"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "２人の恋が王子の求婚にまで進展していた頃、　少女の故郷である敵国で疫病が流行り、王族が　すべて倒れるという事件が起こるの。" timeout 60.0
        assert "２人の恋が王子の求婚にまで進展していた頃、　少女の故郷である敵国で疫病が流行り、王族が　すべて倒れるという事件が起こるの。"
    testcase d_0557:
        description "chapters/5/script-ch5_5.rpy:228 慌てた敵国は後継者を探し、とうとうノエルを　見つけだした。敵国はすぐさま少女を　帰国させ"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "慌てた敵国は後継者を探し、とうとうノエルを　見つけだした。敵国はすぐさま少女を　帰国させるよう、圧力をかけてくる。" timeout 60.0
        assert "慌てた敵国は後継者を探し、とうとうノエルを　見つけだした。敵国はすぐさま少女を　帰国させるよう、圧力をかけてくる。"
    testcase d_0558:
        description "chapters/5/script-ch5_5.rpy:231 また、敵の王族である王子との結婚は許さない　とも主張してきたの。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "また、敵の王族である王子との結婚は許さない　とも主張してきたの。" timeout 60.0
        assert "また、敵の王族である王子との結婚は許さない　とも主張してきたの。"
    testcase d_0559:
        description "chapters/5/script-ch5_5.rpy:234 で、どうなるんですか？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "で、どうなるんですか？" timeout 60.0
        assert "で、どうなるんですか？"
    testcase d_0560:
        description "chapters/5/script-ch5_5.rpy:237 王国とケイン王子は要求を断り続けるけど、　怒った敵国は、とうとう軍隊を使ってノエルを　取"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "王国とケイン王子は要求を断り続けるけど、　怒った敵国は、とうとう軍隊を使ってノエルを　取り戻そうとする。" timeout 60.0
        assert "王国とケイン王子は要求を断り続けるけど、　怒った敵国は、とうとう軍隊を使ってノエルを　取り戻そうとする。"
    testcase d_0561:
        description "chapters/5/script-ch5_5.rpy:240 圧倒的な敵軍。　ついに落とされる王城……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "圧倒的な敵軍。　ついに落とされる王城……。" timeout 60.0
        assert "圧倒的な敵軍。　ついに落とされる王城……。"
    testcase d_0562:
        description "chapters/5/script-ch5_5.rpy:243 殺到する敵兵を食い止めながら、騎士達は　王国万歳を叫び次々と死んでいく。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "殺到する敵兵を食い止めながら、騎士達は　王国万歳を叫び次々と死んでいく。" timeout 60.0
        assert "殺到する敵兵を食い止めながら、騎士達は　王国万歳を叫び次々と死んでいく。"
    testcase d_0563:
        description "chapters/5/script-ch5_5.rpy:246 戦いで傷ついたケイン王子は、ノエルを連れて　塔へと登り、最後の告白をするの……。　そして"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "戦いで傷ついたケイン王子は、ノエルを連れて　塔へと登り、最後の告白をするの……。　そして、同時に城を出るように告げた。" timeout 60.0
        assert "戦いで傷ついたケイン王子は、ノエルを連れて　塔へと登り、最後の告白をするの……。　そして、同時に城を出るように告げた。"
    testcase d_0564:
        description "chapters/5/script-ch5_5.rpy:249 けれど、少女は首を振る。　王位と命を捨てても、少女は王子の告白に　応えた。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "けれど、少女は首を振る。　王位と命を捨てても、少女は王子の告白に　応えた。" timeout 60.0
        assert "けれど、少女は首を振る。　王位と命を捨てても、少女は王子の告白に　応えた。"
    testcase d_0565:
        description "chapters/5/script-ch5_5.rpy:252 そして、敵兵に囲まれた２人は、塔から身を投げ、　自らの命を絶つのでした。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "そして、敵兵に囲まれた２人は、塔から身を投げ、　自らの命を絶つのでした。" timeout 60.0
        assert "そして、敵兵に囲まれた２人は、塔から身を投げ、　自らの命を絶つのでした。"
    testcase d_0566:
        description "chapters/5/script-ch5_5.rpy:255 ２人が落ちた場所からは、美しい白い花が　咲くようになった。　……ってお話。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "２人が落ちた場所からは、美しい白い花が　咲くようになった。　……ってお話。" timeout 60.0
        assert "２人が落ちた場所からは、美しい白い花が　咲くようになった。　……ってお話。"
    testcase d_0567:
        description "chapters/5/script-ch5_5.rpy:261 そ、それでおしまい？　バッドエンドかよ？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "そ、それでおしまい？　バッドエンドかよ？" timeout 60.0
        assert "そ、それでおしまい？　バッドエンドかよ？"
    testcase d_0568:
        description "chapters/5/script-ch5_5.rpy:266 なにか不満でも？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "なにか不満でも？" timeout 60.0
        assert "なにか不満でも？"
    testcase d_0569:
        description "chapters/5/script-ch5_5.rpy:287 ひどい話だな。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "ひどい話だな。" timeout 60.0
        assert "ひどい話だな。"
    testcase d_0570:
        description "chapters/5/script-ch5_5.rpy:294 なによ、いいお話じゃない！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "なによ、いいお話じゃない！" timeout 60.0
        assert "なによ、いいお話じゃない！"
    testcase d_0571:
        description "chapters/5/script-ch5_5.rpy:303 そうですよ、サイトさん！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "そうですよ、サイトさん！" timeout 60.0
        assert "そうですよ、サイトさん！"
    testcase d_0572:
        description "chapters/5/script-ch5_5.rpy:311 だって悲劇だろ！　物語はハッピーエンドに限るって！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "だって悲劇だろ！　物語はハッピーエンドに限るって！" timeout 60.0
        assert "だって悲劇だろ！　物語はハッピーエンドに限るって！"
    testcase d_0573:
        description "chapters/5/script-ch5_5.rpy:316 理由の無いハッピーエンドなんて　喜劇じゃないの！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "理由の無いハッピーエンドなんて　喜劇じゃないの！" timeout 60.0
        assert "理由の無いハッピーエンドなんて　喜劇じゃないの！"
    testcase d_0574:
        description "chapters/5/script-ch5_5.rpy:323 サイトは、喜劇じみたハッピーエンドが　好みなのは解ったけど。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "サイトは、喜劇じみたハッピーエンドが　好みなのは解ったけど。" timeout 60.0
        assert "サイトは、喜劇じみたハッピーエンドが　好みなのは解ったけど。"
    testcase d_0575:
        description "chapters/5/script-ch5_5.rpy:326 でも、それはまた別の公演にして欲しいな。　今回の芝居は『悲劇』なんだよ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "でも、それはまた別の公演にして欲しいな。　今回の芝居は『悲劇』なんだよ。" timeout 60.0
        assert "でも、それはまた別の公演にして欲しいな。　今回の芝居は『悲劇』なんだよ。"
    testcase d_0576:
        description "chapters/5/script-ch5_5.rpy:344 いや、いい話だと思うけど。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "いや、いい話だと思うけど。" timeout 60.0
        assert "いや、いい話だと思うけど。"
    testcase d_0577:
        description "chapters/5/script-ch5_5.rpy:351 あら？　サイトにお話の良し悪しが分かるの？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "あら？　サイトにお話の良し悪しが分かるの？" timeout 60.0
        assert "あら？　サイトにお話の良し悪しが分かるの？"
    testcase d_0578:
        description "chapters/5/script-ch5_5.rpy:356 結構、本を読んでるんでね。　ま、まあ、そんなわけで、　それなりに目は肥えてるつもりだ！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "結構、本を読んでるんでね。　ま、まあ、そんなわけで、　それなりに目は肥えてるつもりだ！" timeout 60.0
        assert "結構、本を読んでるんでね。　ま、まあ、そんなわけで、　それなりに目は肥えてるつもりだ！"
    testcase d_0579:
        description "chapters/5/script-ch5_5.rpy:366 へえ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "へえ。" timeout 60.0
        assert "へえ。"
    testcase d_0580:
        description "chapters/5/script-ch5_5.rpy:384 いや、よく分かんない。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "いや、よく分かんない。" timeout 60.0
        assert "いや、よく分かんない。"
    testcase d_0581:
        description "chapters/5/script-ch5_5.rpy:389 おいおい。　サイト、それでは困るよ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "おいおい。　サイト、それでは困るよ。" timeout 60.0
        assert "おいおい。　サイト、それでは困るよ。"
    testcase d_0582:
        description "chapters/5/script-ch5_5.rpy:392 まぁ、今度嫌というほど、　本を読んでもらわないといけないかな？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "まぁ、今度嫌というほど、　本を読んでもらわないといけないかな？" timeout 60.0
        assert "まぁ、今度嫌というほど、　本を読んでもらわないといけないかな？"
    testcase d_0583:
        description "chapters/5/script-ch5_5.rpy:397 い、いや……。　その……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "い、いや……。　その……。" timeout 60.0
        assert "い、いや……。　その……。"
    testcase d_0584:
        description "chapters/5/script-ch5_5.rpy:415 さて、配役だけど……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "さて、配役だけど……。" timeout 60.0
        assert "さて、配役だけど……。"
    testcase d_0585:
        description "chapters/5/script-ch5_5.rpy:417 ……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0586:
        description "chapters/5/script-ch5_5.rpy:420 まず、自国の王子ケインは……サイト！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "まず、自国の王子ケインは……サイト！" timeout 60.0
        assert "まず、自国の王子ケインは……サイト！"
    testcase d_0587:
        description "chapters/5/script-ch5_5.rpy:426 ……ええっ！　お、俺？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……ええっ！　お、俺？" timeout 60.0
        assert "……ええっ！　お、俺？"
    testcase d_0588:
        description "chapters/5/script-ch5_5.rpy:429 ヒロインの少女ノエルは……ルイズ！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "ヒロインの少女ノエルは……ルイズ！" timeout 60.0
        assert "ヒロインの少女ノエルは……ルイズ！"
    testcase d_0589:
        description "chapters/5/script-ch5_5.rpy:436 ……うふふ、当然ね！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……うふふ、当然ね！" timeout 60.0
        assert "……うふふ、当然ね！"
    testcase d_0590:
        description "chapters/5/script-ch5_5.rpy:441 ただし、暫定！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "ただし、暫定！" timeout 60.0
        assert "ただし、暫定！"
    testcase d_0591:
        description "chapters/5/script-ch5_5.rpy:446 ……え？　ち、ちょっと！　暫定って何よ！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……え？　ち、ちょっと！　暫定って何よ！" timeout 60.0
        assert "……え？　ち、ちょっと！　暫定って何よ！"
    testcase d_0592:
        description "chapters/5/script-ch5_5.rpy:451 まだ、みんな荒削りだが筋はいい。　他の候補の仕上がり次第では　差し替えるかもしれない。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "まだ、みんな荒削りだが筋はいい。　他の候補の仕上がり次第では　差し替えるかもしれない。" timeout 60.0
        assert "まだ、みんな荒削りだが筋はいい。　他の候補の仕上がり次第では　差し替えるかもしれない。"
    testcase d_0593:
        description "chapters/5/script-ch5_5.rpy:454 もう少し決定まで時間がほしいんだ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "もう少し決定まで時間がほしいんだ。" timeout 60.0
        assert "もう少し決定まで時間がほしいんだ。"
    testcase d_0594:
        description "chapters/5/script-ch5_5.rpy:463 あら？　じゃあまだ主役を狙えたりするの？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "あら？　じゃあまだ主役を狙えたりするの？" timeout 60.0
        assert "あら？　じゃあまだ主役を狙えたりするの？"
    testcase d_0595:
        description "chapters/5/script-ch5_5.rpy:471 キュルケ！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "キュルケ！" timeout 60.0
        assert "キュルケ！"
    testcase d_0596:
        description "chapters/5/script-ch5_5.rpy:478 わたしを差し置いて、　ルイズが主役なんてありえないわよ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "わたしを差し置いて、　ルイズが主役なんてありえないわよ。" timeout 60.0
        assert "わたしを差し置いて、　ルイズが主役なんてありえないわよ。"
    testcase d_0597:
        description "chapters/5/script-ch5_5.rpy:485 き、きみが主役だと……。　ゆ、許せん！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "き、きみが主役だと……。　ゆ、許せん！" timeout 60.0
        assert "き、きみが主役だと……。　ゆ、許せん！"
    testcase d_0598:
        description "chapters/5/script-ch5_5.rpy:492 みんな！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "みんな！" timeout 60.0
        assert "みんな！"
    testcase d_0599:
        description "chapters/5/script-ch5_5.rpy:499 ……まあいいわ。　全ては実力で決める。　確かにあなた達にもチャンスはあるわよ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……まあいいわ。　全ては実力で決める。　確かにあなた達にもチャンスはあるわよ。" timeout 60.0
        assert "……まあいいわ。　全ては実力で決める。　確かにあなた達にもチャンスはあるわよ。"
    testcase d_0600:
        description "chapters/5/script-ch5_5.rpy:506 さすが、寛大な処置ね。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "さすが、寛大な処置ね。" timeout 60.0
        assert "さすが、寛大な処置ね。"
    testcase d_0601:
        description "chapters/5/script-ch5_5.rpy:531 良かったな。　キュルケ、モンモン！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "良かったな。　キュルケ、モンモン！" timeout 60.0
        assert "良かったな。　キュルケ、モンモン！"
    testcase d_0602:
        description "chapters/5/script-ch5_5.rpy:536 あら、ありがと。　ダーリン。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "あら、ありがと。　ダーリン。" timeout 60.0
        assert "あら、ありがと。　ダーリン。"
    testcase d_0603:
        description "chapters/5/script-ch5_5.rpy:544 まあ、遅れを取り戻すぶん大変ですけどね。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "まあ、遅れを取り戻すぶん大変ですけどね。" timeout 60.0
        assert "まあ、遅れを取り戻すぶん大変ですけどね。"
    testcase d_0604:
        description "chapters/5/script-ch5_5.rpy:551 ……ちょっと、サイト。　それはわたしがヒロインでは不満ってこと　かしら？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……ちょっと、サイト。　それはわたしがヒロインでは不満ってこと　かしら？" timeout 60.0
        assert "……ちょっと、サイト。　それはわたしがヒロインでは不満ってこと　かしら？"
    testcase d_0605:
        description "chapters/5/script-ch5_5.rpy:560 い、いや、そういうわけでは決して……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "い、いや、そういうわけでは決して……。" timeout 60.0
        assert "い、いや、そういうわけでは決して……。"
    testcase d_0606:
        description "chapters/5/script-ch5_5.rpy:586 ずっとつらい基礎ばかりやらされていた　俺達を舐めるなよ！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "ずっとつらい基礎ばかりやらされていた　俺達を舐めるなよ！" timeout 60.0
        assert "ずっとつらい基礎ばかりやらされていた　俺達を舐めるなよ！"
    testcase d_0607:
        description "chapters/5/script-ch5_5.rpy:592 あら、なかなかたいした自信ね。　ダーリン。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "あら、なかなかたいした自信ね。　ダーリン。" timeout 60.0
        assert "あら、なかなかたいした自信ね。　ダーリン。"
    testcase d_0608:
        description "chapters/5/script-ch5_5.rpy:618 あ、あの。　俺の役も交替の可能性が？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "あ、あの。　俺の役も交替の可能性が？" timeout 60.0
        assert "あ、あの。　俺の役も交替の可能性が？"
    testcase d_0609:
        description "chapters/5/script-ch5_5.rpy:623 もちろんありうるわよ。　さっきも言ったとおりよ。　あくまで暫定。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "もちろんありうるわよ。　さっきも言ったとおりよ。　あくまで暫定。" timeout 60.0
        assert "もちろんありうるわよ。　さっきも言ったとおりよ。　あくまで暫定。"
    testcase d_0610:
        description "chapters/5/script-ch5_5.rpy:626 それに女性が演じる場合もあるの。　うかうかしないでね。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "それに女性が演じる場合もあるの。　うかうかしないでね。" timeout 60.0
        assert "それに女性が演じる場合もあるの。　うかうかしないでね。"
    testcase d_0611:
        description "chapters/5/script-ch5_5.rpy:642 ……その他のキャストを含めた最終的な役は、　後日発表します。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……その他のキャストを含めた最終的な役は、　後日発表します。" timeout 60.0
        assert "……その他のキャストを含めた最終的な役は、　後日発表します。"
    testcase d_0612:
        description "chapters/5/script-ch5_5.rpy:647 では稽古に精を出すように。　解散！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "では稽古に精を出すように。　解散！" timeout 60.0
        assert "では稽古に精を出すように。　解散！"
    testcase d_0613:
        description "chapters/5/script-ch5_5.rpy:673 それじゃ、おつかれさまーっ！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "それじゃ、おつかれさまーっ！" timeout 60.0
        assert "それじゃ、おつかれさまーっ！"
    testcase d_0614:
        description "chapters/5/script-ch5_5.rpy:679 ……なによ、キュルケ。　あんなにぶつぶつ文句ばかり言ってたのに、　最近はすっかり熱心じゃ"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……なによ、キュルケ。　あんなにぶつぶつ文句ばかり言ってたのに、　最近はすっかり熱心じゃない？" timeout 60.0
        assert "……なによ、キュルケ。　あんなにぶつぶつ文句ばかり言ってたのに、　最近はすっかり熱心じゃない？"
    testcase d_0615:
        description "chapters/5/script-ch5_5.rpy:684 ……あら、だってあたしはもともと　こーゆーの嫌いじゃないし。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……あら、だってあたしはもともと　こーゆーの嫌いじゃないし。" timeout 60.0
        assert "……あら、だってあたしはもともと　こーゆーの嫌いじゃないし。"
    testcase d_0616:
        description "chapters/5/script-ch5_5.rpy:689 ふん、よくいうわよ。　途中で一度逃げだしたくせに……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "ふん、よくいうわよ。　途中で一度逃げだしたくせに……。" timeout 60.0
        assert "ふん、よくいうわよ。　途中で一度逃げだしたくせに……。"
    testcase d_0617:
        description "chapters/5/script-ch5_5.rpy:694 それは……！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "それは……！" timeout 60.0
        assert "それは……！"
    testcase d_0618:
        description "chapters/5/script-ch5_5.rpy:699 （くいくい）"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "（くいくい）" timeout 60.0
        assert "（くいくい）"
    testcase d_0619:
        description "chapters/5/script-ch5_5.rpy:706 それは、そうね。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "それは、そうね。" timeout 60.0
        assert "それは、そうね。"
    testcase d_0620:
        description "chapters/5/script-ch5_5.rpy:709 ……ところで。　ねえ、ダーリン。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……ところで。　ねえ、ダーリン。" timeout 60.0
        assert "……ところで。　ねえ、ダーリン。"
    testcase d_0621:
        description "chapters/5/script-ch5_5.rpy:716 なんだ、キュルケ？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "なんだ、キュルケ？" timeout 60.0
        assert "なんだ、キュルケ？"
    testcase d_0622:
        description "chapters/5/script-ch5_5.rpy:719 『何か忘れてること』ないかしら？　とても大切なこと。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "『何か忘れてること』ないかしら？　とても大切なこと。" timeout 60.0
        assert "『何か忘れてること』ないかしら？　とても大切なこと。"
    testcase d_0623:
        description "chapters/5/script-ch5_5.rpy:724 へ？　忘れてること？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "へ？　忘れてること？" timeout 60.0
        assert "へ？　忘れてること？"
    testcase d_0624:
        description "chapters/5/script-ch5_5.rpy:745 それってもしかして、女王様から頼まれた　「爆弾使い」を探すこと？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "それってもしかして、女王様から頼まれた　「爆弾使い」を探すこと？" timeout 60.0
        assert "それってもしかして、女王様から頼まれた　「爆弾使い」を探すこと？"
    testcase d_0625:
        description "chapters/5/script-ch5_5.rpy:750 そう、正解。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "そう、正解。" timeout 60.0
        assert "そう、正解。"
    testcase d_0626:
        description "chapters/5/script-ch5_5.rpy:770 それってもしかして、　今日がキュルケの誕生日ってこと？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "それってもしかして、　今日がキュルケの誕生日ってこと？" timeout 60.0
        assert "それってもしかして、　今日がキュルケの誕生日ってこと？"
    testcase d_0627:
        description "chapters/5/script-ch5_5.rpy:775 ごめんなさい。　今日はその日ではないの。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "ごめんなさい。　今日はその日ではないの。" timeout 60.0
        assert "ごめんなさい。　今日はその日ではないの。"
    testcase d_0628:
        description "chapters/5/script-ch5_5.rpy:799 もしかして、ダンスの足さばきが　今日は上手くなかったとか？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "もしかして、ダンスの足さばきが　今日は上手くなかったとか？" timeout 60.0
        assert "もしかして、ダンスの足さばきが　今日は上手くなかったとか？"
    testcase d_0629:
        description "chapters/5/script-ch5_5.rpy:804 うーん。　そうじゃないのよ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "うーん。　そうじゃないのよ。" timeout 60.0
        assert "うーん。　そうじゃないのよ。"
    testcase d_0630:
        description "chapters/5/script-ch5_5.rpy:825 やばっ。　ここ最近練習に忙しくて、　ぜんぜん見て回れていないよ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "やばっ。　ここ最近練習に忙しくて、　ぜんぜん見て回れていないよ。" timeout 60.0
        assert "やばっ。　ここ最近練習に忙しくて、　ぜんぜん見て回れていないよ。"
    testcase d_0631:
        description "chapters/5/script-ch5_5.rpy:830 ル、ル、ルイズにこのことを知らせないと……。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "ル、ル、ルイズにこのことを知らせないと……。" timeout 60.0
        assert "ル、ル、ルイズにこのことを知らせないと……。"
    testcase d_0632:
        description "chapters/5/script-ch5_5.rpy:837 ……大丈夫。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……大丈夫。" timeout 60.0
        assert "……大丈夫。"
    testcase d_0633:
        description "chapters/5/script-ch5_5.rpy:842 ……えっ？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……えっ？" timeout 60.0
        assert "……えっ？"
    testcase d_0634:
        description "chapters/5/script-ch5_5.rpy:851 ……ああ、そんなにすぐにバラさなくても。　もう少し、ダーリンがあわてるところを　見たかっ"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "……ああ、そんなにすぐにバラさなくても。　もう少し、ダーリンがあわてるところを　見たかったのに……。" timeout 60.0
        assert "……ああ、そんなにすぐにバラさなくても。　もう少し、ダーリンがあわてるところを　見たかったのに……。"
    testcase d_0635:
        description "chapters/5/script-ch5_5.rpy:856 キュルケ。　そうならそうと言ってくれれば良かったのに。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "キュルケ。　そうならそうと言ってくれれば良かったのに。" timeout 60.0
        assert "キュルケ。　そうならそうと言ってくれれば良かったのに。"
    testcase d_0636:
        description "chapters/5/script-ch5_5.rpy:861 まあ、ほら、ルイズって、　入れ込むと一直線でしょ？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "まあ、ほら、ルイズって、　入れ込むと一直線でしょ？" timeout 60.0
        assert "まあ、ほら、ルイズって、　入れ込むと一直線でしょ？"
    testcase d_0637:
        description "chapters/5/script-ch5_5.rpy:864 それにあの子、他人にお願いするのが　苦手みたいだし。　だから、黙ってただけよ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "それにあの子、他人にお願いするのが　苦手みたいだし。　だから、黙ってただけよ。" timeout 60.0
        assert "それにあの子、他人にお願いするのが　苦手みたいだし。　だから、黙ってただけよ。"
    testcase d_0638:
        description "chapters/5/script-ch5_5.rpy:869 照れ隠し。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "照れ隠し。" timeout 60.0
        assert "照れ隠し。"
    testcase d_0639:
        description "chapters/5/script-ch5_5.rpy:876 ち、違うわよ！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "ち、違うわよ！" timeout 60.0
        assert "ち、違うわよ！"
    testcase d_0640:
        description "chapters/5/script-ch5_5.rpy:882 キュルケ、ありがとうな。　ルイズの代わりに言っておくよ。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "キュルケ、ありがとうな。　ルイズの代わりに言っておくよ。" timeout 60.0
        assert "キュルケ、ありがとうな。　ルイズの代わりに言っておくよ。"
    testcase d_0641:
        description "chapters/5/script-ch5_5.rpy:887 もう、ダーリンったら。"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until "もう、ダーリンったら。" timeout 60.0
        assert "もう、ダーリンったら。"
    testcase d_0642:
        description "chapters/5/script-ch5_6.rpy:248 すみません。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "すみません。" timeout 60.0
        assert "すみません。"
    testcase d_0643:
        description "chapters/5/script-ch5_6.rpy:305 はい……。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "はい……。" timeout 60.0
        assert "はい……。"
    testcase d_0644:
        description "chapters/5/script-ch5_6.rpy:580 あ、サイトさん！"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "あ、サイトさん！" timeout 60.0
        assert "あ、サイトさん！"
    testcase d_0645:
        description "chapters/5/script-ch5_6.rpy:750 そうよ。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "そうよ。" timeout 60.0
        assert "そうよ。"
    testcase d_0646:
        description "chapters/5/script-ch5_6.rpy:783 はい。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0647:
        description "chapters/5/script-ch5_6.rpy:792 ……。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0648:
        description "chapters/5/script-ch5_6.rpy:794 ……。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0649:
        description "chapters/5/script-ch5_6.rpy:827 ……。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0650:
        description "chapters/5/script-ch5_6.rpy:855 分からない"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "分からない" timeout 60.0
        assert "分からない"
    testcase d_0651:
        description "chapters/5/script-ch5_6.rpy:868 ……。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0652:
        description "chapters/5/script-ch5_6.rpy:875 ……。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0653:
        description "chapters/5/script-ch5_6.rpy:931 ……。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0654:
        description "chapters/5/script-ch5_6.rpy:1009 はい。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0655:
        description "chapters/5/script-ch5_6.rpy:1024 ……。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0656:
        description "chapters/5/script-ch5_6.rpy:1056 そ、そうか?"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "そ、そうか?" timeout 60.0
        assert "そ、そうか?"
    testcase d_0657:
        description "chapters/5/script-ch5_6.rpy:1063 すみません。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "すみません。" timeout 60.0
        assert "すみません。"
    testcase d_0658:
        description "chapters/5/script-ch5_6.rpy:1073 はい。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0659:
        description "chapters/5/script-ch5_6.rpy:1130 す、すみません。"
        $ qa_reset_state()
        run Jump("ch5_6")
        advance until "す、すみません。" timeout 60.0
        assert "す、すみません。"
    testcase d_0660:
        description "chapters/5/script-ch5_7.rpy:37 ……。"
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0661:
        description "chapters/5/script-ch5_7.rpy:41 ……。"
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0662:
        description "chapters/5/script-ch5_7.rpy:45 ……。"
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0663:
        description "chapters/5/script-ch5_7.rpy:48 ……。"
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0664:
        description "chapters/5/script-ch5_7.rpy:51 ……。"
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0665:
        description "chapters/5/script-ch5_7.rpy:55 ……。"
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0666:
        description "chapters/5/script-ch5_7.rpy:59 ……。"
        $ qa_reset_state()
        run Jump("ch5_7")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0667:
        description "chapters/5/script-ch5_7.rpy:170 ……。"
        $ qa_reset_state()
        run Jump("ch5_7_r1_louise")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0668:
        description "chapters/5/script-ch5_7.rpy:214 な……！"
        $ qa_reset_state()
        run Jump("ch5_7_r1_louise")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0669:
        description "chapters/5/script-ch5_7.rpy:345 ……。"
        $ qa_reset_state()
        run Jump("ch5_7_r4_siesta")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0670:
        description "chapters/5/script-ch5_8.rpy:87 ……。"
        $ qa_reset_state()
        run Jump("ch5_8_kirche_play")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0671:
        description "chapters/5/script-ch5_8.rpy:147 ……。"
        $ qa_reset_state()
        run Jump("ch5_8_r3_tabitha")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0672:
        description "chapters/5/script-ch5_8.rpy:156 本当ですか！"
        $ qa_reset_state()
        run Jump("ch5_8_r3_tabitha")
        advance until "本当ですか！" timeout 60.0
        assert "本当ですか！"
    testcase d_0673:
        description "chapters/5/script-ch5_8.rpy:198 ……。"
        $ qa_reset_state()
        run Jump("ch5_8_tabitha_play")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0674:
        description "chapters/5/script-ch5_8.rpy:232 ……。"
        $ qa_reset_state()
        run Jump("ch5_8_tabitha_play")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0675:
        description "chapters/5/script-ch5_8.rpy:247 はい。"
        $ qa_reset_state()
        run Jump("ch5_8_tabitha_play")
        advance until "はい。" timeout 60.0
        assert "はい。"
    testcase d_0676:
        description "chapters/5/script-ch5_8.rpy:262 ……。"
        $ qa_reset_state()
        run Jump("ch5_8_tabitha_play")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0677:
        description "chapters/5/script-ch5_9.rpy:80 ……。"
        $ qa_reset_state()
        run Jump("ch5_9_r6_haruna")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0678:
        description "chapters/5/script-ch5_9.rpy:111 な……！"
        $ qa_reset_state()
        run Jump("ch5_9_r6_haruna_1155")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0679:
        description "chapters/5/script-ch5_9.rpy:220 ……。"
        $ qa_reset_state()
        run Jump("ch5_9_r5_henrietta")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0680:
        description "chapters/5/script-ch5_9.rpy:229 ……。"
        $ qa_reset_state()
        run Jump("ch5_9_r5_henrietta")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0681:
        description "chapters/5/script-ch5_9.rpy:235 ……。"
        $ qa_reset_state()
        run Jump("ch5_9_r5_henrietta")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0682:
        description "chapters/5/script-ch5_9.rpy:241 な……！"
        $ qa_reset_state()
        run Jump("ch5_9_r5_henrietta")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0683:
        description "chapters/5/script-ch5_9.rpy:259 な……！"
        $ qa_reset_state()
        run Jump("ch5_9_r5_henrietta_1160")
        advance until "な……！" timeout 60.0
        assert "な……！"
