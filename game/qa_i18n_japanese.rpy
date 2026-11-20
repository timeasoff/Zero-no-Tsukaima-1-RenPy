# Сгенерировано tools/qa_generate_i18n_tests.py — japanese: перевод варианта обязан отображаться.
testsuite qa_i18n_japanese:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase i18n_0000:
        description "chapters/1/script-ch1_1.rpy:125 [japanese] いいと思うぜ"
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        assert "いいと思うぜ"
        click "いいと思うぜ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0001:
        description "chapters/1/script-ch1_1.rpy:125 [japanese] どっちでもいい"
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        assert "どっちでもいい"
        click "どっちでもいい"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0002:
        description "chapters/1/script-ch1_1.rpy:125 [japanese] 悪い！"
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        assert "悪い！"
        click "悪い！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0003:
        description "chapters/1/script-ch1_1.rpy:375 [japanese] ちょっと考えさせてくれ"
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "ちょっと考えさせてくれ"
        click "ちょっと考えさせてくれ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0004:
        description "chapters/1/script-ch1_1.rpy:375 [japanese] そんなことできるか"
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "そんなことできるか"
        click "そんなことできるか"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0005:
        description "chapters/1/script-ch1_1.rpy:375 [japanese] 分かった、渡そう"
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "分かった、渡そう"
        click "分かった、渡そう"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0006:
        description "chapters/1/script-ch1_1.rpy:582 [japanese] 記憶にありません"
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "記憶にありません"
        click "記憶にありません"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0007:
        description "chapters/1/script-ch1_1.rpy:582 [japanese] なにもしていない！"
        $ qa_reset_state()
        run Jump("ch1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "なにもしていない！"
        click "なにもしていない！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0008:
        description "chapters/1/script-ch1_10.rpy:93 [japanese] すっごくきれいだ"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until screen "choice" timeout 30.0
        assert "すっごくきれいだ"
        click "すっごくきれいだ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0009:
        description "chapters/1/script-ch1_10.rpy:93 [japanese] よく分かんねえ"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until screen "choice" timeout 30.0
        assert "よく分かんねえ"
        click "よく分かんねえ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0010:
        description "chapters/1/script-ch1_10.rpy:93 [japanese] ルイズじゃないみたいだ"
        $ qa_reset_state()
        run Jump("date_louise_1")
        advance until screen "choice" timeout 30.0
        assert "ルイズじゃないみたいだ"
        click "ルイズじゃないみたいだ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0011:
        description "chapters/1/script-ch1_10.rpy:239 [japanese] いいお嫁さんになれるよ"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until screen "choice" timeout 30.0
        assert "いいお嫁さんになれるよ"
        click "いいお嫁さんになれるよ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0012:
        description "chapters/1/script-ch1_10.rpy:239 [japanese] それ、おいしいの？"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until screen "choice" timeout 30.0
        assert "それ、おいしいの？"
        click "それ、おいしいの？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0013:
        description "chapters/1/script-ch1_10.rpy:239 [japanese] 節約家なんだね"
        $ qa_reset_state()
        run Jump("date_siesta_1")
        advance until screen "choice" timeout 30.0
        assert "節約家なんだね"
        click "節約家なんだね"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0014:
        description "chapters/1/script-ch1_10.rpy:391 [japanese] 本をめくってあげよう"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until screen "choice" timeout 30.0
        assert "本をめくってあげよう"
        click "本をめくってあげよう"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0015:
        description "chapters/1/script-ch1_10.rpy:391 [japanese] 肩を揉んであげよう"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until screen "choice" timeout 30.0
        assert "肩を揉んであげよう"
        click "肩を揉んであげよう"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0016:
        description "chapters/1/script-ch1_10.rpy:391 [japanese] 抱っこしてあげよう"
        $ qa_reset_state()
        run Jump("date_tabitha_1")
        advance until screen "choice" timeout 30.0
        assert "抱っこしてあげよう"
        click "抱っこしてあげよう"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0017:
        description "chapters/1/script-ch1_10.rpy:695 [japanese] どんな男性が好みなんだ？"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until screen "choice" timeout 30.0
        assert "どんな男性が好みなんだ？"
        click "どんな男性が好みなんだ？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0018:
        description "chapters/1/script-ch1_10.rpy:695 [japanese] 俺のこと、どう思ってる？"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until screen "choice" timeout 30.0
        assert "俺のこと、どう思ってる？"
        click "俺のこと、どう思ってる？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0019:
        description "chapters/1/script-ch1_10.rpy:695 [japanese] 本気で人を好きになったことは？"
        $ qa_reset_state()
        run Jump("date_kirche_1")
        advance until screen "choice" timeout 30.0
        assert "本気で人を好きになったことは？"
        click "本気で人を好きになったことは？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0020:
        description "chapters/1/script-ch1_10.rpy:866 [japanese] 外を歩いてた"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until screen "choice" timeout 30.0
        assert "外を歩いてた"
        click "外を歩いてた"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0021:
        description "chapters/1/script-ch1_10.rpy:866 [japanese] 分からない"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until screen "choice" timeout 30.0
        assert "分からない"
        click "分からない"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0022:
        description "chapters/1/script-ch1_10.rpy:866 [japanese] 夜空を見てた"
        $ qa_reset_state()
        run Jump("date_haruna_1")
        advance until screen "choice" timeout 30.0
        assert "夜空を見てた"
        click "夜空を見てた"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0023:
        description "chapters/1/script-ch1_2.rpy:85 [japanese] ルイズに振る"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until screen "choice" timeout 30.0
        assert "ルイズに振る"
        click "ルイズに振る"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0024:
        description "chapters/1/script-ch1_2.rpy:85 [japanese] 自分でごまかしてみる"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until screen "choice" timeout 30.0
        assert "自分でごまかしてみる"
        click "自分でごまかしてみる"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0025:
        description "chapters/1/script-ch1_2.rpy:85 [japanese] シエスタに振る"
        $ qa_reset_state()
        run Jump("ch1_2")
        advance until screen "choice" timeout 30.0
        assert "シエスタに振る"
        click "シエスタに振る"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0026:
        description "chapters/1/script-ch1_3.rpy:90 [japanese] たぶん、そうかもしれない"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "たぶん、そうかもしれない"
        click "たぶん、そうかもしれない"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0027:
        description "chapters/1/script-ch1_3.rpy:90 [japanese] 偶然じゃないかな"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "偶然じゃないかな"
        click "偶然じゃないかな"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0028:
        description "chapters/1/script-ch1_3.rpy:90 [japanese] よく分からない"
        $ qa_reset_state()
        run Jump("si_room_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "よく分からない"
        click "よく分からない"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0029:
        description "chapters/1/script-ch1_3.rpy:239 [japanese] ああ、帰りたいね"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "ああ、帰りたいね"
        click "ああ、帰りたいね"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0030:
        description "chapters/1/script-ch1_3.rpy:239 [japanese] 元の世界なんて忘れたよ"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "元の世界なんて忘れたよ"
        click "元の世界なんて忘れたよ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0031:
        description "chapters/1/script-ch1_3.rpy:239 [japanese] よく分からない"
        $ qa_reset_state()
        run Jump("l_room_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "よく分からない"
        click "よく分からない"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0032:
        description "chapters/1/script-ch1_3.rpy:379 [japanese] どうして分かったんだ!?"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "どうして分かったんだ!?"
        click "どうして分かったんだ!?"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0033:
        description "chapters/1/script-ch1_3.rpy:379 [japanese] なんでそう思うんだ？"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "なんでそう思うんだ？"
        click "なんでそう思うんだ？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0034:
        description "chapters/1/script-ch1_3.rpy:379 [japanese] そ、そんなはずないだろ？"
        $ qa_reset_state()
        run Jump("hallway_ch1_3")
        advance until screen "choice" timeout 30.0
        assert "そ、そんなはずないだろ？"
        click "そ、そんなはずないだろ？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0035:
        description "chapters/1/script-ch1_5.rpy:89 [japanese] ルイスが寝ぼけたんだ！"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until screen "choice" timeout 30.0
        assert "ルイスが寝ぼけたんだ！"
        click "ルイスが寝ぼけたんだ！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0036:
        description "chapters/1/script-ch1_5.rpy:89 [japanese] ここは第三者の証言を！"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until screen "choice" timeout 30.0
        assert "ここは第三者の証言を！"
        click "ここは第三者の証言を！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0037:
        description "chapters/1/script-ch1_5.rpy:89 [japanese] ルイスを起こして説明させよう"
        $ qa_reset_state()
        run Jump("ch1_5")
        advance until screen "choice" timeout 30.0
        assert "ルイスを起こして説明させよう"
        click "ルイスを起こして説明させよう"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0038:
        description "chapters/1/script-ch1_6.rpy:67 [japanese] タバサに訊ねる"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until screen "choice" timeout 30.0
        assert "タバサに訊ねる"
        click "タバサに訊ねる"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0039:
        description "chapters/1/script-ch1_6.rpy:67 [japanese] シエスタに訊ねる"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until screen "choice" timeout 30.0
        assert "シエスタに訊ねる"
        click "シエスタに訊ねる"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0040:
        description "chapters/1/script-ch1_6.rpy:67 [japanese] ルイズに訊ねる"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until screen "choice" timeout 30.0
        assert "ルイズに訊ねる"
        click "ルイズに訊ねる"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0041:
        description "chapters/1/script-ch1_6.rpy:67 [japanese] キュルケに訊ねる"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until screen "choice" timeout 30.0
        assert "キュルケに訊ねる"
        click "キュルケに訊ねる"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0042:
        description "chapters/1/script-ch1_6.rpy:434 [japanese] ああ。"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "ああ。"
        click "ああ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0043:
        description "chapters/1/script-ch1_6.rpy:434 [japanese] いいえ"
        $ qa_reset_state()
        run Jump("ch1_6")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "いいえ"
        click "いいえ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0044:
        description "chapters/1/script-ch1_7.rpy:123 [japanese] なんとかなりませんか学院長"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until screen "choice" timeout 30.0
        assert "なんとかなりませんか学院長"
        click "なんとかなりませんか学院長"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0045:
        description "chapters/1/script-ch1_7.rpy:123 [japanese] キュルケの部屋はどうだ"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until screen "choice" timeout 30.0
        assert "キュルケの部屋はどうだ"
        click "キュルケの部屋はどうだ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0046:
        description "chapters/1/script-ch1_7.rpy:123 [japanese] 俺の部屋に来るといいよ"
        $ qa_reset_state()
        run Jump("ch1_7")
        advance until screen "choice" timeout 30.0
        assert "俺の部屋に来るといいよ"
        click "俺の部屋に来るといいよ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0047:
        description "chapters/1/script-ch1_8.rpy:168 [japanese] 本をのぞきこむ"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "本をのぞきこむ"
        click "本をのぞきこむ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0048:
        description "chapters/1/script-ch1_8.rpy:168 [japanese] 本を取り上げる"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "本を取り上げる"
        click "本を取り上げる"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0049:
        description "chapters/1/script-ch1_8.rpy:168 [japanese] 本の内容を訊ねる"
        $ qa_reset_state()
        run Jump("library_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "本の内容を訊ねる"
        click "本の内容を訊ねる"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0050:
        description "chapters/1/script-ch1_8.rpy:347 [japanese] 紳士らしく目を閉じる"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "紳士らしく目を閉じる"
        click "紳士らしく目を閉じる"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0051:
        description "chapters/1/script-ch1_8.rpy:347 [japanese] この際じっくりと観察する"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "この際じっくりと観察する"
        click "この際じっくりと観察する"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0052:
        description "chapters/1/script-ch1_8.rpy:347 [japanese] お説教する"
        $ qa_reset_state()
        run Jump("k_room_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "お説教する"
        click "お説教する"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0053:
        description "chapters/1/script-ch1_8.rpy:598 [japanese] 部屋の片付けでもしようかと"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "部屋の片付けでもしようかと"
        click "部屋の片付けでもしようかと"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0054:
        description "chapters/1/script-ch1_8.rpy:598 [japanese] なんとなく"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "なんとなく"
        click "なんとなく"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0055:
        description "chapters/1/script-ch1_8.rpy:598 [japanese] 春奈に一刻も早く聞きたいことが"
        $ qa_reset_state()
        run Jump("l_room_ch1_8")
        advance until screen "choice" timeout 30.0
        assert "春奈に一刻も早く聞きたいことが"
        click "春奈に一刻も早く聞きたいことが"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0056:
        description "chapters/1/script-ch1_9.rpy:83 [japanese] そこをなんとかならないか？"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until screen "choice" timeout 30.0
        assert "そこをなんとかならないか？"
        click "そこをなんとかならないか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0057:
        description "chapters/1/script-ch1_9.rpy:83 [japanese] そんなひどいこと言うなよ！"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until screen "choice" timeout 30.0
        assert "そんなひどいこと言うなよ！"
        click "そんなひどいこと言うなよ！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0058:
        description "chapters/1/script-ch1_9.rpy:267 [japanese] 見落としたってことはないのか？"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "見落としたってことはないのか？"
        click "見落としたってことはないのか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0059:
        description "chapters/1/script-ch1_9.rpy:267 [japanese] 彼女がこの世界に来たのは偶然？"
        $ qa_reset_state()
        run Jump("ch1_9")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "彼女がこの世界に来たのは偶然？"
        click "彼女がこの世界に来たのは偶然？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0060:
        description "chapters/11/script-ch11_2.rpy:397 [japanese] じゃあ、頑張ってな。"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until screen "choice" timeout 30.0
        assert "じゃあ、頑張ってな。"
        click "じゃあ、頑張ってな。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0061:
        description "chapters/11/script-ch11_2.rpy:397 [japanese] 手紙、書くよ。"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until screen "choice" timeout 30.0
        assert "手紙、書くよ。"
        click "手紙、書くよ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0062:
        description "chapters/11/script-ch11_2.rpy:397 [japanese] 大丈夫、また会えるさ。"
        $ qa_reset_state()
        run Jump("ch11_2")
        advance until screen "choice" timeout 30.0
        assert "大丈夫、また会えるさ。"
        click "大丈夫、また会えるさ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0063:
        description "chapters/13/script-ch13_1.rpy:954 [japanese] 城前"
        $ qa_reset_state()
        run Jump("ch13_1_scene_563")
        advance until screen "choice" timeout 30.0
        assert "城前"
        click "城前"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0064:
        description "chapters/14/script-ch14_1.rpy:562 [japanese] 城前"
        $ qa_reset_state()
        run Jump("ch14_1_scene_588")
        advance until screen "choice" timeout 30.0
        assert "城前"
        click "城前"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0065:
        description "chapters/2/script-ch2_1.rpy:88 [japanese] 徹夜とかして眠れなかった"
        $ qa_reset_state()
        run Jump("ch2")
        advance until screen "choice" timeout 30.0
        assert "徹夜とかして眠れなかった"
        click "徹夜とかして眠れなかった"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0066:
        description "chapters/2/script-ch2_1.rpy:88 [japanese] 女性客が気になって眠れなかった"
        $ qa_reset_state()
        run Jump("ch2")
        advance until screen "choice" timeout 30.0
        assert "女性客が気になって眠れなかった"
        click "女性客が気になって眠れなかった"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0067:
        description "chapters/2/script-ch2_1.rpy:88 [japanese] 俺を見張って眠れなかった"
        $ qa_reset_state()
        run Jump("ch2")
        advance until screen "choice" timeout 30.0
        assert "俺を見張って眠れなかった"
        click "俺を見張って眠れなかった"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0068:
        description "chapters/2/script-ch2_1.rpy:399 [japanese] 俺達も捕まえに行くか？"
        $ qa_reset_state()
        run Jump("ch2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "俺達も捕まえに行くか？"
        click "俺達も捕まえに行くか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0069:
        description "chapters/2/script-ch2_1.rpy:399 [japanese] 朝食食べたいんだけど"
        $ qa_reset_state()
        run Jump("ch2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "朝食食べたいんだけど"
        click "朝食食べたいんだけど"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0070:
        description "chapters/2/script-ch2_2.rpy:30 [japanese] 部屋に戻る"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until screen "choice" timeout 30.0
        assert "部屋に戻る"
        click "部屋に戻る"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0071:
        description "chapters/2/script-ch2_2.rpy:30 [japanese] 部屋に戻らない"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until screen "choice" timeout 30.0
        assert "部屋に戻らない"
        click "部屋に戻らない"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0072:
        description "chapters/2/script-ch2_2.rpy:30 [japanese] どうしよう……"
        $ qa_reset_state()
        run Jump("ch2_2")
        advance until screen "choice" timeout 30.0
        assert "どうしよう……"
        click "どうしよう……"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0073:
        description "chapters/2/script-ch2_2.rpy:275 [japanese] 春奈の様子が気になって"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until screen "choice" timeout 30.0
        assert "春奈の様子が気になって"
        click "春奈の様子が気になって"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0074:
        description "chapters/2/script-ch2_2.rpy:275 [japanese] 忘れ物をしたんで、取りに来た"
        $ qa_reset_state()
        run Jump("l_room_ch2_2")
        advance until screen "choice" timeout 30.0
        assert "忘れ物をしたんで、取りに来た"
        click "忘れ物をしたんで、取りに来た"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0075:
        description "chapters/2/script-ch2_2.rpy:435 [japanese] 春奈の様子を見に行ってた"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until screen "choice" timeout 30.0
        assert "春奈の様子を見に行ってた"
        click "春奈の様子を見に行ってた"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0076:
        description "chapters/2/script-ch2_2.rpy:435 [japanese] デルフリンガーを取りに行ってた"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until screen "choice" timeout 30.0
        assert "デルフリンガーを取りに行ってた"
        click "デルフリンガーを取りに行ってた"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0077:
        description "chapters/2/script-ch2_2.rpy:435 [japanese] トイレに行ってた"
        $ qa_reset_state()
        run Jump("back_class_ch2_2")
        advance until screen "choice" timeout 30.0
        assert "トイレに行ってた"
        click "トイレに行ってた"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0078:
        description "chapters/2/script-ch2_3.rpy:82 [japanese] やめろよ、ルイズ"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until screen "choice" timeout 30.0
        assert "やめろよ、ルイズ"
        click "やめろよ、ルイズ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0079:
        description "chapters/2/script-ch2_3.rpy:82 [japanese] やめろよ、キュルケ"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until screen "choice" timeout 30.0
        assert "やめろよ、キュルケ"
        click "やめろよ、キュルケ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0080:
        description "chapters/2/script-ch2_3.rpy:82 [japanese] やめさせてください、先生"
        $ qa_reset_state()
        run Jump("ch2_3")
        advance until screen "choice" timeout 30.0
        assert "やめさせてください、先生"
        click "やめさせてください、先生"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0081:
        description "chapters/2/script-ch2_4b.rpy:69 [japanese] 俺が知ってるから。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "俺が知ってるから。"
        click "俺が知ってるから。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0082:
        description "chapters/2/script-ch2_4b.rpy:69 [japanese] そんなこと気にすんな。"
        $ qa_reset_state()
        run Jump("hallway_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "そんなこと気にすんな。"
        click "そんなこと気にすんな。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0083:
        description "chapters/2/script-ch2_4b.rpy:231 [japanese] 怪しい奴が侵入したんだ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "怪しい奴が侵入したんだ。"
        click "怪しい奴が侵入したんだ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0084:
        description "chapters/2/script-ch2_4b.rpy:231 [japanese] ルイズの奴がまたやらかしたんだ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "ルイズの奴がまたやらかしたんだ。"
        click "ルイズの奴がまたやらかしたんだ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0085:
        description "chapters/2/script-ch2_4b.rpy:231 [japanese] 俺にも分からないんだ。"
        $ qa_reset_state()
        run Jump("kitchen_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "俺にも分からないんだ。"
        click "俺にも分からないんだ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0086:
        description "chapters/2/script-ch2_4c.rpy:58 [japanese] 誰がいたって心配するさ。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "誰がいたって心配するさ。"
        click "誰がいたって心配するさ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0087:
        description "chapters/2/script-ch2_4c.rpy:58 [japanese] 別にキュルケの心配はしてない。"
        $ qa_reset_state()
        run Jump("yard_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "別にキュルケの心配はしてない。"
        click "別にキュルケの心配はしてない。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0088:
        description "chapters/2/script-ch2_4c.rpy:209 [japanese] 特に意味はない。"
        $ qa_reset_state()
        run Jump("classroom_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "特に意味はない。"
        click "特に意味はない。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0089:
        description "chapters/2/script-ch2_4c.rpy:400 [japanese] ほかの人に見つからないようにな。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "ほかの人に見つからないようにな。"
        click "ほかの人に見つからないようにな。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0090:
        description "chapters/2/script-ch2_4c.rpy:400 [japanese] おとなしくしててくれよ。"
        $ qa_reset_state()
        run Jump("l_room_ch2_4")
        advance until screen "choice" timeout 30.0
        assert "おとなしくしててくれよ。"
        click "おとなしくしててくれよ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0091:
        description "chapters/2/script-ch2_5b.rpy:46 [japanese] 俺、なんかまずいこと言ったかな？"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "俺、なんかまずいこと言ったかな？"
        click "俺、なんかまずいこと言ったかな？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0092:
        description "chapters/2/script-ch2_5b.rpy:46 [japanese] １人になるのが怖いのか？"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "１人になるのが怖いのか？"
        click "１人になるのが怖いのか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0093:
        description "chapters/2/script-ch2_5b.rpy:46 [japanese] 体がどこか痛むのか？"
        $ qa_reset_state()
        run Jump("l_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "体がどこか痛むのか？"
        click "体がどこか痛むのか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0094:
        description "chapters/2/script-ch2_5b.rpy:196 [japanese] 春奈のことで怒らせたみたいで。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "春奈のことで怒らせたみたいで。"
        click "春奈のことで怒らせたみたいで。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0095:
        description "chapters/2/script-ch2_5b.rpy:196 [japanese] ルイズのいつものかんしゃくだ。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "ルイズのいつものかんしゃくだ。"
        click "ルイズのいつものかんしゃくだ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0096:
        description "chapters/2/script-ch2_5b.rpy:196 [japanese] 俺にもよく分からない。"
        $ qa_reset_state()
        run Jump("kirche_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "俺にもよく分からない。"
        click "俺にもよく分からない。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0097:
        description "chapters/2/script-ch2_5b.rpy:387 [japanese] 何をしてたんだ？"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "何をしてたんだ？"
        click "何をしてたんだ？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0098:
        description "chapters/2/script-ch2_5b.rpy:387 [japanese] どうして鍵を開けてくれたんだ？"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "どうして鍵を開けてくれたんだ？"
        click "どうして鍵を開けてくれたんだ？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0099:
        description "chapters/2/script-ch2_5b.rpy:387 [japanese] 本当にルイズを知らないか？"
        $ qa_reset_state()
        run Jump("tabitha_room_ch2_5")
        advance until screen "choice" timeout 30.0
        assert "本当にルイズを知らないか？"
        click "本当にルイズを知らないか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0100:
        description "chapters/2/script-ch2_6.rpy:88 [japanese] ルイズに、なにかあった？"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until screen "choice" timeout 30.0
        assert "ルイズに、なにかあった？"
        click "ルイズに、なにかあった？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0101:
        description "chapters/2/script-ch2_6.rpy:88 [japanese] さっきは何の話をしたの？"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until screen "choice" timeout 30.0
        assert "さっきは何の話をしたの？"
        click "さっきは何の話をしたの？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0102:
        description "chapters/2/script-ch2_6.rpy:88 [japanese] 食器、戻しておいてくれない？"
        $ qa_reset_state()
        run Jump("ch2_6")
        advance until screen "choice" timeout 30.0
        assert "食器、戻しておいてくれない？"
        click "食器、戻しておいてくれない？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0103:
        description "chapters/2/script-ch2_6.rpy:315 [japanese] 大きくって、どこが？"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until screen "choice" timeout 30.0
        assert "大きくって、どこが？"
        click "大きくって、どこが？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0104:
        description "chapters/2/script-ch2_6.rpy:315 [japanese] 俺にもくれ。"
        $ qa_reset_state()
        run Jump("date_louise_ch2_6")
        advance until screen "choice" timeout 30.0
        assert "俺にもくれ。"
        click "俺にもくれ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0105:
        description "chapters/2/script-ch2_7.rpy:58 [japanese] いや、遠慮しておくよ。"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until screen "choice" timeout 30.0
        assert "いや、遠慮しておくよ。"
        click "いや、遠慮しておくよ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0106:
        description "chapters/2/script-ch2_7.rpy:58 [japanese] 面白そうだな、やろうか。"
        $ qa_reset_state()
        run Jump("date_siesta_ch2_7")
        advance until screen "choice" timeout 30.0
        assert "面白そうだな、やろうか。"
        click "面白そうだな、やろうか。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0107:
        description "chapters/2/script-ch2_7.rpy:302 [japanese] なんかおごってやるよ。"
        $ qa_reset_state()
        run Jump("date_tabitha_ch2_7")
        advance until screen "choice" timeout 30.0
        assert "なんかおごってやるよ。"
        click "なんかおごってやるよ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0108:
        description "chapters/2/script-ch2_8.rpy:111 [japanese] 釣りか！"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until screen "choice" timeout 30.0
        assert "釣りか！"
        click "釣りか！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0109:
        description "chapters/2/script-ch2_8.rpy:111 [japanese] 泳ぐか！"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until screen "choice" timeout 30.0
        assert "泳ぐか！"
        click "泳ぐか！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0110:
        description "chapters/2/script-ch2_8.rpy:111 [japanese] 木陰でアバンチュール！"
        $ qa_reset_state()
        run Jump("date_kirche_ch2_8")
        advance until screen "choice" timeout 30.0
        assert "木陰でアバンチュール！"
        click "木陰でアバンチュール！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0111:
        description "chapters/2/script-ch2_8.rpy:261 [japanese] ずばり、日記とか。"
        $ qa_reset_state()
        run Jump("date_haruna_ch2_8")
        advance until screen "choice" timeout 30.0
        assert "ずばり、日記とか。"
        click "ずばり、日記とか。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0112:
        description "chapters/28/script-ch28.rpy:256 [japanese] ボクのこと嫌いですか？"
        $ qa_reset_state()
        run Jump("ch28_1_scene_999")
        advance until screen "choice" timeout 30.0
        assert "ボクのこと嫌いですか？"
        click "ボクのこと嫌いですか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0113:
        description "chapters/3/script-ch3_1.rpy:97 [japanese] 迷惑だなんて思わなかったよ。"
        $ qa_reset_state()
        run Jump("ch3")
        advance until screen "choice" timeout 30.0
        assert "迷惑だなんて思わなかったよ。"
        click "迷惑だなんて思わなかったよ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0114:
        description "chapters/3/script-ch3_2.rpy:102 [japanese] もしかして、体調が悪いのか？"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until screen "choice" timeout 30.0
        assert "もしかして、体調が悪いのか？"
        click "もしかして、体調が悪いのか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0115:
        description "chapters/3/script-ch3_2.rpy:102 [japanese] もしかして、眠いのか？"
        $ qa_reset_state()
        run Jump("ch3_2")
        advance until screen "choice" timeout 30.0
        assert "もしかして、眠いのか？"
        click "もしかして、眠いのか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0116:
        description "chapters/3/script-ch3_3.rpy:69 [japanese] 俺がいると邪魔？"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "俺がいると邪魔？"
        click "俺がいると邪魔？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0117:
        description "chapters/3/script-ch3_3.rpy:69 [japanese] お風呂に行くつもりとか？"
        $ qa_reset_state()
        run Jump("hallway_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "お風呂に行くつもりとか？"
        click "お風呂に行くつもりとか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0118:
        description "chapters/3/script-ch3_3.rpy:216 [japanese] 俺が触ったら困る荷物だとか？"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "俺が触ったら困る荷物だとか？"
        click "俺が触ったら困る荷物だとか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0119:
        description "chapters/3/script-ch3_3.rpy:216 [japanese] 何か嫌われるようなことした？"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "何か嫌われるようなことした？"
        click "何か嫌われるようなことした？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0120:
        description "chapters/3/script-ch3_3.rpy:216 [japanese] 体を鍛えてるとか？"
        $ qa_reset_state()
        run Jump("siesta_hallway_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "体を鍛えてるとか？"
        click "体を鍛えてるとか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0121:
        description "chapters/3/script-ch3_3.rpy:433 [japanese] なんだかんだでルイズ？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "なんだかんだでルイズ？"
        click "なんだかんだでルイズ？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0122:
        description "chapters/3/script-ch3_3.rpy:433 [japanese] 直接的にはシエスタ？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "直接的にはシエスタ？"
        click "直接的にはシエスタ？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0123:
        description "chapters/3/script-ch3_3.rpy:433 [japanese] もしかしてキュルケ？"
        $ qa_reset_state()
        run Jump("classroom_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "もしかしてキュルケ？"
        click "もしかしてキュルケ？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0124:
        description "chapters/3/script-ch3_3.rpy:641 [japanese] ボクのこと嫌いですか？"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "ボクのこと嫌いですか？"
        click "ボクのこと嫌いですか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0125:
        description "chapters/3/script-ch3_3.rpy:641 [japanese] 本当にルイズ見かけてないの？"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "本当にルイズ見かけてないの？"
        click "本当にルイズ見かけてないの？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0126:
        description "chapters/3/script-ch3_3.rpy:641 [japanese] 本読むのに忙しいですか？"
        $ qa_reset_state()
        run Jump("courtyard_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "本読むのに忙しいですか？"
        click "本読むのに忙しいですか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0127:
        description "chapters/3/script-ch3_3.rpy:842 [japanese] 俺に遠慮とかすんなよな。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "俺に遠慮とかすんなよな。"
        click "俺に遠慮とかすんなよな。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0128:
        description "chapters/3/script-ch3_3.rpy:842 [japanese] 今はゆっくり休まなきゃダメだぞ。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "今はゆっくり休まなきゃダメだぞ。"
        click "今はゆっくり休まなきゃダメだぞ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0129:
        description "chapters/3/script-ch3_3.rpy:842 [japanese] 言いたいことがあるなら言えって。"
        $ qa_reset_state()
        run Jump("l_room_ch3_3")
        advance until screen "choice" timeout 30.0
        assert "言いたいことがあるなら言えって。"
        click "言いたいことがあるなら言えって。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0130:
        description "chapters/3/script-ch3_4.rpy:185 [japanese] 大丈夫か、春奈？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until screen "choice" timeout 30.0
        assert "大丈夫か、春奈？"
        click "大丈夫か、春奈？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0131:
        description "chapters/3/script-ch3_4.rpy:185 [japanese] シエスタ、大丈夫？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until screen "choice" timeout 30.0
        assert "シエスタ、大丈夫？"
        click "シエスタ、大丈夫？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0132:
        description "chapters/3/script-ch3_4.rpy:185 [japanese] ……ルイズは！？"
        $ qa_reset_state()
        run Jump("ch3_4")
        advance until screen "choice" timeout 30.0
        assert "……ルイズは！？"
        click "……ルイズは！？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0133:
        description "chapters/3/script-ch3_4.rpy:463 [japanese] いつものシエスタらしくないぞ。"
        $ qa_reset_state()
        run Jump("ch3_4_168")
        advance until screen "choice" timeout 30.0
        assert "いつものシエスタらしくないぞ。"
        click "いつものシエスタらしくないぞ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0134:
        description "chapters/3/script-ch3_5.rpy:564 [japanese] 春奈に部屋を占領されてるからとか？"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until screen "choice" timeout 30.0
        assert "春奈に部屋を占領されてるからとか？"
        click "春奈に部屋を占領されてるからとか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0135:
        description "chapters/3/script-ch3_5.rpy:564 [japanese] 実は、ルイズ達なりの治療法とか？"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until screen "choice" timeout 30.0
        assert "実は、ルイズ達なりの治療法とか？"
        click "実は、ルイズ達なりの治療法とか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0136:
        description "chapters/3/script-ch3_5.rpy:564 [japanese] んー、俺には分からないよ。"
        $ qa_reset_state()
        run Jump("ch3_5_1322")
        advance until screen "choice" timeout 30.0
        assert "んー、俺には分からないよ。"
        click "んー、俺には分からないよ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0137:
        description "chapters/3/script-ch3_5.rpy:730 [japanese] はい、ぜひ寄らせていただきます。"
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until screen "choice" timeout 30.0
        assert "はい、ぜひ寄らせていただきます。"
        click "はい、ぜひ寄らせていただきます。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0138:
        description "chapters/3/script-ch3_5.rpy:730 [japanese] 落ち着いたら、ぜひ。"
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until screen "choice" timeout 30.0
        assert "落ち着いたら、ぜひ。"
        click "落ち着いたら、ぜひ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0139:
        description "chapters/3/script-ch3_5.rpy:730 [japanese] なるべく時間を作っておうかがいします。"
        $ qa_reset_state()
        run Jump("ch3_5_1327")
        advance until screen "choice" timeout 30.0
        assert "なるべく時間を作っておうかがいします。"
        click "なるべく時間を作っておうかがいします。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0140:
        description "chapters/3/script-ch3_5.rpy:861 [japanese] ごめん。モンモンには言えないんだ。"
        $ qa_reset_state()
        run Jump("ch3_5_1332")
        advance until screen "choice" timeout 30.0
        assert "ごめん。モンモンには言えないんだ。"
        click "ごめん。モンモンには言えないんだ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0141:
        description "chapters/3/script-ch3_5.rpy:1021 [japanese] いや、やっぱり気にしなくていいよ。"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until screen "choice" timeout 30.0
        assert "いや、やっぱり気にしなくていいよ。"
        click "いや、やっぱり気にしなくていいよ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0142:
        description "chapters/3/script-ch3_5.rpy:1021 [japanese] うん、ちょっと用があるだけ。"
        $ qa_reset_state()
        run Jump("ch3_5_1337")
        advance until screen "choice" timeout 30.0
        assert "うん、ちょっと用があるだけ。"
        click "うん、ちょっと用があるだけ。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0143:
        description "chapters/3/script-ch3_6.rpy:477 [japanese] 女の子が決闘しちゃまずいもんな。"
        $ qa_reset_state()
        run Jump("ch3_6_192")
        advance until screen "choice" timeout 30.0
        assert "女の子が決闘しちゃまずいもんな。"
        click "女の子が決闘しちゃまずいもんな。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0144:
        description "chapters/3/script-ch3_7.rpy:371 [japanese] ごめん、ちょっとショック……。"
        $ qa_reset_state()
        run Jump("ch3_7_197")
        advance until screen "choice" timeout 30.0
        assert "ごめん、ちょっとショック……。"
        click "ごめん、ちょっとショック……。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0145:
        description "chapters/3/script-ch3_7.rpy:560 [japanese] 今度お菓子でもおごってみたら？"
        $ qa_reset_state()
        run Jump("ch3_7_202")
        advance until screen "choice" timeout 30.0
        assert "今度お菓子でもおごってみたら？"
        click "今度お菓子でもおごってみたら？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0146:
        description "chapters/3/script-ch3_8.rpy:106 [japanese] かばいたくなるんだよね。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until screen "choice" timeout 30.0
        assert "かばいたくなるんだよね。"
        click "かばいたくなるんだよね。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0147:
        description "chapters/3/script-ch3_8.rpy:106 [japanese] 無条件に信じてあげたくなっちゃう。"
        $ qa_reset_state()
        run Jump("ch3_8")
        advance until screen "choice" timeout 30.0
        assert "無条件に信じてあげたくなっちゃう。"
        click "無条件に信じてあげたくなっちゃう。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0148:
        description "chapters/4/script-ch4_6.rpy:764 [japanese] ルイズは努力家なんだな"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "ルイズは努力家なんだな"
        click "ルイズは努力家なんだな"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0149:
        description "chapters/4/script-ch4_6.rpy:764 [japanese] タバサに聞いてみるのは？"
        $ qa_reset_state()
        run Jump("date_louise_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "タバサに聞いてみるのは？"
        click "タバサに聞いてみるのは？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0150:
        description "chapters/4/script-ch4_6.rpy:1039 [japanese] そんなことないよ"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "そんなことないよ"
        click "そんなことないよ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0151:
        description "chapters/4/script-ch4_6.rpy:1039 [japanese] 俺の世界だったら普通かな？"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "俺の世界だったら普通かな？"
        click "俺の世界だったら普通かな？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0152:
        description "chapters/4/script-ch4_6.rpy:1039 [japanese] ルイズの力があったからだよ"
        $ qa_reset_state()
        run Jump("date_siesta_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "ルイズの力があったからだよ"
        click "ルイズの力があったからだよ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0153:
        description "chapters/4/script-ch4_6.rpy:1318 [japanese] 邦楽かなぁ"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "邦楽かなぁ"
        click "邦楽かなぁ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0154:
        description "chapters/4/script-ch4_6.rpy:1318 [japanese] 洋楽かな"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "洋楽かな"
        click "洋楽かな"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0155:
        description "chapters/4/script-ch4_6.rpy:1318 [japanese] 実は聞いてるだけ"
        $ qa_reset_state()
        run Jump("date_haruna_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "実は聞いてるだけ"
        click "実は聞いてるだけ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0156:
        description "chapters/4/script-ch4_6.rpy:1677 [japanese] 俺はお姫さまの味方だ"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "俺はお姫さまの味方だ"
        click "俺はお姫さまの味方だ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0157:
        description "chapters/4/script-ch4_6.rpy:1677 [japanese] ルイズを側近に迎えたら？"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "ルイズを側近に迎えたら？"
        click "ルイズを側近に迎えたら？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0158:
        description "chapters/4/script-ch4_6.rpy:1677 [japanese] 自分の身は自分で守らないと"
        $ qa_reset_state()
        run Jump("date_henrietta_ch4_6")
        advance until screen "choice" timeout 30.0
        assert "自分の身は自分で守らないと"
        click "自分の身は自分で守らないと"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0159:
        description "chapters/5/script-ch5_1.rpy:493 [japanese] 春奈は大丈夫か？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "春奈は大丈夫か？"
        click "春奈は大丈夫か？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0160:
        description "chapters/5/script-ch5_1.rpy:493 [japanese] ルイズは大丈夫か？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "ルイズは大丈夫か？"
        click "ルイズは大丈夫か？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0161:
        description "chapters/5/script-ch5_1.rpy:493 [japanese] シエスタは大丈夫か？"
        $ qa_reset_state()
        run Jump("ch5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "シエスタは大丈夫か？"
        click "シエスタは大丈夫か？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0162:
        description "chapters/5/script-ch5_1.rpy:842 [japanese] 見守る"
        $ qa_reset_state()
        run Jump("ch5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "見守る"
        click "見守る"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0163:
        description "chapters/5/script-ch5_1.rpy:842 [japanese] 助け舟をだす"
        $ qa_reset_state()
        run Jump("ch5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "助け舟をだす"
        click "助け舟をだす"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0164:
        description "chapters/5/script-ch5_1.rpy:842 [japanese] 春奈にあきらめさせる"
        $ qa_reset_state()
        run Jump("ch5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "春奈にあきらめさせる"
        click "春奈にあきらめさせる"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0165:
        description "chapters/5/script-ch5_10.rpy:252 [japanese] はい。"
        $ qa_reset_state()
        run Jump("ch5_10_date_kirche")
        advance until screen "choice" timeout 30.0
        assert "はい。"
        click "はい。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0166:
        description "chapters/5/script-ch5_10.rpy:252 [japanese] 駄目。"
        $ qa_reset_state()
        run Jump("ch5_10_date_kirche")
        advance until screen "choice" timeout 30.0
        assert "駄目。"
        click "駄目。"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0167:
        description "chapters/5/script-ch5_2.rpy:182 [japanese] 俺も行くよ"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        assert "俺も行くよ"
        click "俺も行くよ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0168:
        description "chapters/5/script-ch5_2.rpy:182 [japanese] 気をつけてな"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        assert "気をつけてな"
        click "気をつけてな"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0169:
        description "chapters/5/script-ch5_2.rpy:182 [japanese] シエスタが付いていったら？"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        assert "シエスタが付いていったら？"
        click "シエスタが付いていったら？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0170:
        description "chapters/5/script-ch5_2.rpy:399 [japanese] キュルケに相談する"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "キュルケに相談する"
        click "キュルケに相談する"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0171:
        description "chapters/5/script-ch5_2.rpy:399 [japanese] あきらめる"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "あきらめる"
        click "あきらめる"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0172:
        description "chapters/5/script-ch5_2.rpy:399 [japanese] 扉を破壊する"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "扉を破壊する"
        click "扉を破壊する"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0173:
        description "chapters/5/script-ch5_2.rpy:693 [japanese] もう一度相談に来た"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "もう一度相談に来た"
        click "もう一度相談に来た"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0174:
        description "chapters/5/script-ch5_2.rpy:693 [japanese] も、黙秘する"
        $ qa_reset_state()
        run Jump("ch5_2")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "も、黙秘する"
        click "も、黙秘する"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0175:
        description "chapters/5/script-ch5_3.rpy:144 [japanese] シエスタを説得する"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        assert "シエスタを説得する"
        click "シエスタを説得する"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0176:
        description "chapters/5/script-ch5_3.rpy:144 [japanese] ルイズを説得する"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        assert "ルイズを説得する"
        click "ルイズを説得する"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0177:
        description "chapters/5/script-ch5_3.rpy:144 [japanese] キュルケを説得する"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        assert "キュルケを説得する"
        click "キュルケを説得する"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0178:
        description "chapters/5/script-ch5_3.rpy:612 [japanese] そ、そうですね"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "そ、そうですね"
        click "そ、そうですね"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0179:
        description "chapters/5/script-ch5_3.rpy:612 [japanese] そりゃだって……"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "そりゃだって……"
        click "そりゃだって……"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0180:
        description "chapters/5/script-ch5_3.rpy:612 [japanese] 大丈夫なんですか？"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "大丈夫なんですか？"
        click "大丈夫なんですか？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0181:
        description "chapters/5/script-ch5_3.rpy:819 [japanese] キュルケを止める"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "キュルケを止める"
        click "キュルケを止める"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0182:
        description "chapters/5/script-ch5_3.rpy:819 [japanese] モンモンを止める"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "モンモンを止める"
        click "モンモンを止める"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0183:
        description "chapters/5/script-ch5_3.rpy:819 [japanese] 去るものは追わない"
        $ qa_reset_state()
        run Jump("ch5_3")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "去るものは追わない"
        click "去るものは追わない"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0184:
        description "chapters/5/script-ch5_4.rpy:163 [japanese] まあ、そうですね"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until screen "choice" timeout 30.0
        assert "まあ、そうですね"
        click "まあ、そうですね"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0185:
        description "chapters/5/script-ch5_4.rpy:163 [japanese] 俺に言われても困る！"
        $ qa_reset_state()
        run Jump("ch5_4_a")
        advance until screen "choice" timeout 30.0
        assert "俺に言われても困る！"
        click "俺に言われても困る！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0186:
        description "chapters/5/script-ch5_4.rpy:358 [japanese] どんな本を読んでるんだろう？"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until screen "choice" timeout 30.0
        assert "どんな本を読んでるんだろう？"
        click "どんな本を読んでるんだろう？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0187:
        description "chapters/5/script-ch5_4.rpy:358 [japanese] 邪魔をしたら悪いな"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until screen "choice" timeout 30.0
        assert "邪魔をしたら悪いな"
        click "邪魔をしたら悪いな"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0188:
        description "chapters/5/script-ch5_4.rpy:358 [japanese] いたずらしてみよう"
        $ qa_reset_state()
        run Jump("ch5_4_b")
        advance until screen "choice" timeout 30.0
        assert "いたずらしてみよう"
        click "いたずらしてみよう"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0189:
        description "chapters/5/script-ch5_4.rpy:625 [japanese] 女の子の価値はダンスじゃない！"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until screen "choice" timeout 30.0
        assert "女の子の価値はダンスじゃない！"
        click "女の子の価値はダンスじゃない！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0190:
        description "chapters/5/script-ch5_4.rpy:625 [japanese] ルイズに教えてもらえば？"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until screen "choice" timeout 30.0
        assert "ルイズに教えてもらえば？"
        click "ルイズに教えてもらえば？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0191:
        description "chapters/5/script-ch5_4.rpy:625 [japanese] 春奈には春奈の良さがある！"
        $ qa_reset_state()
        run Jump("ch5_4_c")
        advance until screen "choice" timeout 30.0
        assert "春奈には春奈の良さがある！"
        click "春奈には春奈の良さがある！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0192:
        description "chapters/5/script-ch5_4.rpy:837 [japanese] め、面倒くさいって"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until screen "choice" timeout 30.0
        assert "め、面倒くさいって"
        click "め、面倒くさいって"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0193:
        description "chapters/5/script-ch5_4.rpy:837 [japanese] なあ、戻ってこいよ"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until screen "choice" timeout 30.0
        assert "なあ、戻ってこいよ"
        click "なあ、戻ってこいよ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0194:
        description "chapters/5/script-ch5_4.rpy:837 [japanese] 俺もサボりたいけどさ"
        $ qa_reset_state()
        run Jump("ch5_4_d")
        advance until screen "choice" timeout 30.0
        assert "俺もサボりたいけどさ"
        click "俺もサボりたいけどさ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0195:
        description "chapters/5/script-ch5_4.rpy:1037 [japanese] 気のせいだって"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until screen "choice" timeout 30.0
        assert "気のせいだって"
        click "気のせいだって"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0196:
        description "chapters/5/script-ch5_4.rpy:1037 [japanese] 気にするな"
        $ qa_reset_state()
        run Jump("ch5_4_e")
        advance until screen "choice" timeout 30.0
        assert "気にするな"
        click "気にするな"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0197:
        description "chapters/5/script-ch5_5.rpy:270 [japanese] ひどい話だ"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        assert "ひどい話だ"
        click "ひどい話だ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0198:
        description "chapters/5/script-ch5_5.rpy:270 [japanese] いい話だ"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        assert "いい話だ"
        click "いい話だ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0199:
        description "chapters/5/script-ch5_5.rpy:270 [japanese] よく分かんない"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        assert "よく分かんない"
        click "よく分かんない"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0200:
        description "chapters/5/script-ch5_5.rpy:512 [japanese] 良かったな！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "良かったな！"
        click "良かったな！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0201:
        description "chapters/5/script-ch5_5.rpy:512 [japanese] 俺達を甘く見るなよ！"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "俺達を甘く見るなよ！"
        click "俺達を甘く見るなよ！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0202:
        description "chapters/5/script-ch5_5.rpy:512 [japanese] 俺の役も交替の可能性が？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "俺の役も交替の可能性が？"
        click "俺の役も交替の可能性が？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0203:
        description "chapters/5/script-ch5_5.rpy:728 [japanese] 爆弾使い探し？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "爆弾使い探し？"
        click "爆弾使い探し？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0204:
        description "chapters/5/script-ch5_5.rpy:728 [japanese] キュルケの誕生日？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "キュルケの誕生日？"
        click "キュルケの誕生日？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0205:
        description "chapters/5/script-ch5_5.rpy:728 [japanese] ダンスの足さばき？"
        $ qa_reset_state()
        run Jump("ch5_5")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "ダンスの足さばき？"
        click "ダンスの足さばき？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0206:
        description "chapters/6/script-ch6_1.rpy:102 [japanese] お姫さま！？"
        $ qa_reset_state()
        run Jump("ch6")
        advance until screen "choice" timeout 30.0
        assert "お姫さま！？"
        click "お姫さま！？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0207:
        description "chapters/6/script-ch6_1.rpy:102 [japanese] 宿屋の親父が声変わり！？"
        $ qa_reset_state()
        run Jump("ch6")
        advance until screen "choice" timeout 30.0
        assert "宿屋の親父が声変わり！？"
        click "宿屋の親父が声変わり！？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0208:
        description "chapters/6/script-ch6_1.rpy:102 [japanese] ワタクシさんって誰！？"
        $ qa_reset_state()
        run Jump("ch6")
        advance until screen "choice" timeout 30.0
        assert "ワタクシさんって誰！？"
        click "ワタクシさんって誰！？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0209:
        description "chapters/6/script-ch6_1.rpy:262 [japanese] 仕事を作るために事件を起こした？"
        $ qa_reset_state()
        run Jump("ch6_s349")
        advance until screen "choice" timeout 30.0
        assert "仕事を作るために事件を起こした？"
        click "仕事を作るために事件を起こした？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0210:
        description "chapters/6/script-ch6_1.rpy:262 [japanese] 工作員を誘導するために事件を？"
        $ qa_reset_state()
        run Jump("ch6_s349")
        advance until screen "choice" timeout 30.0
        assert "工作員を誘導するために事件を？"
        click "工作員を誘導するために事件を？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0211:
        description "chapters/6/script-ch6_1.rpy:262 [japanese] ただの爆破マニア"
        $ qa_reset_state()
        run Jump("ch6_s349")
        advance until screen "choice" timeout 30.0
        assert "ただの爆破マニア"
        click "ただの爆破マニア"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0212:
        description "chapters/6/script-ch6_1.rpy:482 [japanese] 城前"
        $ qa_reset_state()
        run Jump("ch6_s355")
        advance until screen "choice" timeout 30.0
        assert "城前"
        click "城前"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0213:
        description "chapters/6/script-ch6_1.rpy:482 [japanese] 裏通り"
        $ qa_reset_state()
        run Jump("ch6_s355")
        advance until screen "choice" timeout 30.0
        assert "裏通り"
        click "裏通り"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0214:
        description "chapters/6/script-ch6_1.rpy:482 [japanese] 街道"
        $ qa_reset_state()
        run Jump("ch6_s355")
        advance until screen "choice" timeout 30.0
        assert "街道"
        click "街道"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0215:
        description "chapters/6/script-ch6_1.rpy:482 [japanese] 表通り"
        $ qa_reset_state()
        run Jump("ch6_s355")
        advance until screen "choice" timeout 30.0
        assert "表通り"
        click "表通り"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0216:
        description "chapters/6/script-ch6_1.rpy:524 [japanese] 俺のいとこがどうかしましたか"
        $ qa_reset_state()
        run Jump("ch6_s1429")
        advance until screen "choice" timeout 30.0
        assert "俺のいとこがどうかしましたか"
        click "俺のいとこがどうかしましたか"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0217:
        description "chapters/6/script-ch6_1.rpy:524 [japanese] 俺の義姉がどうかしましたか"
        $ qa_reset_state()
        run Jump("ch6_s1429")
        advance until screen "choice" timeout 30.0
        assert "俺の義姉がどうかしましたか"
        click "俺の義姉がどうかしましたか"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0218:
        description "chapters/6/script-ch6_1.rpy:524 [japanese] 俺の許嫁がどうかしましたか"
        $ qa_reset_state()
        run Jump("ch6_s1429")
        advance until screen "choice" timeout 30.0
        assert "俺の許嫁がどうかしましたか"
        click "俺の許嫁がどうかしましたか"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0219:
        description "chapters/6/script-ch6_1.rpy:631 [japanese] キュルケみたいな子"
        $ qa_reset_state()
        run Jump("ch6_s1434")
        advance until screen "choice" timeout 30.0
        assert "キュルケみたいな子"
        click "キュルケみたいな子"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0220:
        description "chapters/6/script-ch6_1.rpy:631 [japanese] 俺みたいなやつ"
        $ qa_reset_state()
        run Jump("ch6_s1434")
        advance until screen "choice" timeout 30.0
        assert "俺みたいなやつ"
        click "俺みたいなやつ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0221:
        description "chapters/6/script-ch6_1.rpy:631 [japanese] どんな子でもだめです"
        $ qa_reset_state()
        run Jump("ch6_s1434")
        advance until screen "choice" timeout 30.0
        assert "どんな子でもだめです"
        click "どんな子でもだめです"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0222:
        description "chapters/6/script-ch6_1.rpy:738 [japanese] いつか、自由に行けますよ"
        $ qa_reset_state()
        run Jump("ch6_s1439")
        advance until screen "choice" timeout 30.0
        assert "いつか、自由に行けますよ"
        click "いつか、自由に行けますよ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0223:
        description "chapters/6/script-ch6_1.rpy:738 [japanese] 逃げちゃ駄目です"
        $ qa_reset_state()
        run Jump("ch6_s1439")
        advance until screen "choice" timeout 30.0
        assert "逃げちゃ駄目です"
        click "逃げちゃ駄目です"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0224:
        description "chapters/6/script-ch6_1.rpy:738 [japanese] 道に迷うと大変ですよ"
        $ qa_reset_state()
        run Jump("ch6_s1439")
        advance until screen "choice" timeout 30.0
        assert "道に迷うと大変ですよ"
        click "道に迷うと大変ですよ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0225:
        description "chapters/6/script-ch6_1.rpy:842 [japanese] 偶然だって結果が良ければＯＫ"
        $ qa_reset_state()
        run Jump("ch6_s1444")
        advance until screen "choice" timeout 30.0
        assert "偶然だって結果が良ければＯＫ"
        click "偶然だって結果が良ければＯＫ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0226:
        description "chapters/6/script-ch6_1.rpy:842 [japanese] 俺達の努力は偶然じゃない"
        $ qa_reset_state()
        run Jump("ch6_s1444")
        advance until screen "choice" timeout 30.0
        assert "俺達の努力は偶然じゃない"
        click "俺達の努力は偶然じゃない"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0227:
        description "chapters/6/script-ch6_1.rpy:842 [japanese] 今度は大丈夫"
        $ qa_reset_state()
        run Jump("ch6_s1444")
        advance until screen "choice" timeout 30.0
        assert "今度は大丈夫"
        click "今度は大丈夫"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0228:
        description "chapters/6/script-ch6_2.rpy:59 [japanese] 気にしないでください"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until screen "choice" timeout 30.0
        assert "気にしないでください"
        click "気にしないでください"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0229:
        description "chapters/6/script-ch6_2.rpy:59 [japanese] これからどうするかですよ"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until screen "choice" timeout 30.0
        assert "これからどうするかですよ"
        click "これからどうするかですよ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0230:
        description "chapters/6/script-ch6_2.rpy:59 [japanese] いろんな人がいますから"
        $ qa_reset_state()
        run Jump("ch6_2")
        advance until screen "choice" timeout 30.0
        assert "いろんな人がいますから"
        click "いろんな人がいますから"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0231:
        description "chapters/6/script-ch6_2.rpy:186 [japanese] 王様のいない世界"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until screen "choice" timeout 30.0
        assert "王様のいない世界"
        click "王様のいない世界"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0232:
        description "chapters/6/script-ch6_2.rpy:186 [japanese] 魔法のない世界"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until screen "choice" timeout 30.0
        assert "魔法のない世界"
        click "魔法のない世界"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0233:
        description "chapters/6/script-ch6_2.rpy:186 [japanese] 夜のない世界"
        $ qa_reset_state()
        run Jump("ch6_2_s365")
        advance until screen "choice" timeout 30.0
        assert "夜のない世界"
        click "夜のない世界"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0234:
        description "chapters/6/script-ch6_2.rpy:311 [japanese] 俺は悪くないんだ！"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until screen "choice" timeout 30.0
        assert "俺は悪くないんだ！"
        click "俺は悪くないんだ！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0235:
        description "chapters/6/script-ch6_2.rpy:311 [japanese] お姫さまとのデートに悔いなし！"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until screen "choice" timeout 30.0
        assert "お姫さまとのデートに悔いなし！"
        click "お姫さまとのデートに悔いなし！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0236:
        description "chapters/6/script-ch6_2.rpy:311 [japanese] 街の様子を見てきたんだが……"
        $ qa_reset_state()
        run Jump("ch6_2_s370")
        advance until screen "choice" timeout 30.0
        assert "街の様子を見てきたんだが……"
        click "街の様子を見てきたんだが……"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0237:
        description "chapters/6/script-ch6_3.rpy:115 [japanese] 俺が買ってあげますよ"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until screen "choice" timeout 30.0
        assert "俺が買ってあげますよ"
        click "俺が買ってあげますよ"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0238:
        description "chapters/6/script-ch6_3.rpy:115 [japanese] もっといいのを持ってるでしょう"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until screen "choice" timeout 30.0
        assert "もっといいのを持ってるでしょう"
        click "もっといいのを持ってるでしょう"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0239:
        description "chapters/6/script-ch6_3.rpy:115 [japanese] ほかの店も見ませんか"
        $ qa_reset_state()
        run Jump("ch6_3_s1164")
        advance until screen "choice" timeout 30.0
        assert "ほかの店も見ませんか"
        click "ほかの店も見ませんか"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0240:
        description "chapters/attention.rpy:15 [japanese] メインメニューに戻る"
        $ qa_reset_state()
        run Jump("attention")
        advance until screen "choice" timeout 30.0
        assert "メインメニューに戻る"
        click "メインメニューに戻る"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0241:
        description "chapters/attention.rpy:15 [japanese] リマスター版をテーマにしたインタラクティブストーリー ⬅️⬅️⬅️"
        $ qa_reset_state()
        run Jump("attention")
        advance until screen "choice" timeout 30.0
        assert "リマスター版をテーマにしたインタラクティブストーリー ⬅️⬅️⬅️"
        click "リマスター版をテーマにしたインタラクティブストーリー ⬅️⬅️⬅️"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0242:
        description "chapters/extra/sp_l1.rpy:17 [japanese] なんか、空いてる気がしてきた"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until screen "choice" timeout 30.0
        assert "なんか、空いてる気がしてきた"
        click "なんか、空いてる気がしてきた"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0243:
        description "chapters/extra/sp_l1.rpy:17 [japanese] うん！ 空いてる空いてる！！"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until screen "choice" timeout 30.0
        assert "うん！ 空いてる空いてる！！"
        click "うん！ 空いてる空いてる！！"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0244:
        description "chapters/extra/sp_l1.rpy:17 [japanese] 断固空いてない"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until screen "choice" timeout 30.0
        assert "断固空いてない"
        click "断固空いてない"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0245:
        description "chapters/extra/sp_l1.rpy:160 [japanese] 何の罰ゲーム？"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "何の罰ゲーム？"
        click "何の罰ゲーム？"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0246:
        description "chapters/extra/sp_l1.rpy:160 [japanese] あーん"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "あーん"
        click "あーん"
        assert eval (not renpy.get_screen("choice"))

    testcase i18n_0247:
        description "chapters/extra/sp_l1.rpy:160 [japanese] これ、毒でも入ってる？"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until screen "choice" timeout 30.0
        click pos (0.5, 0.97)
        advance until screen "choice" timeout 30.0
        assert "これ、毒でも入ってる？"
        click "これ、毒でも入ってる？"
        assert eval (not renpy.get_screen("choice"))
