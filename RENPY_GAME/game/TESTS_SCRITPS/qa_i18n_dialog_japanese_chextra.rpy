# Сгенерировано tools/qa_generate_i18n_dialogs.py — japanese, глава extra.
testsuite qa_i18n_dialog_japanese_chextra:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("japanese")
    teardown:
        exit

    testcase d_0000:
        description "chapters/extra/sp90.rpy:500 な……！"
        $ qa_reset_state()
        run Jump("sp90_scene_1543")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0001:
        description "chapters/extra/sp90.rpy:764 な……！"
        $ qa_reset_state()
        run Jump("sp90_scene_1547")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0002:
        description "chapters/extra/sp90.rpy:1086 きゃあっ！"
        $ qa_reset_state()
        run Jump("sp90_scene_1550")
        advance until "きゃあっ！" timeout 60.0
        assert "きゃあっ！"
    testcase d_0003:
        description "chapters/extra/sp90.rpy:1189 けど?"
        $ qa_reset_state()
        run Jump("sp90_scene_1552")
        advance until "けど?" timeout 60.0
        assert "けど?"
    testcase d_0004:
        description "chapters/extra/sp90.rpy:1227 問答無用ー!"
        $ qa_reset_state()
        run Jump("sp90_scene_1553")
        advance until "問答無用ー!" timeout 60.0
        assert "問答無用ー!"
    testcase d_0005:
        description "chapters/extra/sp90.rpy:1298 ……。"
        $ qa_reset_state()
        run Jump("sp90_scene_1555")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0006:
        description "chapters/extra/sp90.rpy:1454 えっ!?"
        $ qa_reset_state()
        run Jump("sp90_scene_1557")
        advance until "えっ!?" timeout 60.0
        assert "えっ!?"
    testcase d_0007:
        description "chapters/extra/sp90.rpy:1828 で、でも！"
        $ qa_reset_state()
        run Jump("sp90_scene_1565")
        advance until "で、でも！" timeout 60.0
        assert "で、でも！"
    testcase d_0008:
        description "chapters/extra/sp90.rpy:2064 ……。"
        $ qa_reset_state()
        run Jump("sp90_scene_1571")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0009:
        description "chapters/extra/sp90.rpy:3477 な……！"
        $ qa_reset_state()
        run Jump("sp90_scene_1602")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0010:
        description "chapters/extra/sp90.rpy:4287 ……。"
        $ qa_reset_state()
        run Jump("sp90_scene_1622")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0011:
        description "chapters/extra/sp90.rpy:4299 ……。"
        $ qa_reset_state()
        run Jump("sp90_scene_1622")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0012:
        description "chapters/extra/sp90.rpy:4345 ……。"
        $ qa_reset_state()
        run Jump("sp90_scene_1624")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0013:
        description "chapters/extra/sp90.rpy:6622 何か言ったかい？"
        $ qa_reset_state()
        run Jump("sp90_scene_1681")
        advance until "何か言ったかい？" timeout 60.0
        assert "何か言ったかい？"
    testcase d_0014:
        description "chapters/extra/sp90.rpy:7223 ぐはっ！"
        $ qa_reset_state()
        run Jump("sp90_scene_1694")
        advance until "ぐはっ！" timeout 60.0
        assert "ぐはっ！"
    testcase d_0015:
        description "chapters/extra/sp91.rpy:296 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1706")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0016:
        description "chapters/extra/sp91.rpy:351 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1707")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0017:
        description "chapters/extra/sp91.rpy:466 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1709")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0018:
        description "chapters/extra/sp91.rpy:551 サイト！"
        $ qa_reset_state()
        run Jump("sp91_scene_1711")
        advance until "サイト！" timeout 60.0
        assert "サイト！"
    testcase d_0019:
        description "chapters/extra/sp91.rpy:642 な……！"
        $ qa_reset_state()
        run Jump("sp91_scene_1712")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0020:
        description "chapters/extra/sp91.rpy:928 ホント?"
        $ qa_reset_state()
        run Jump("sp91_scene_1719")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0021:
        description "chapters/extra/sp91.rpy:934 よろしい。"
        $ qa_reset_state()
        run Jump("sp91_scene_1719")
        advance until "よろしい。" timeout 60.0
        assert "よろしい。"
    testcase d_0022:
        description "chapters/extra/sp91.rpy:954 な……！"
        $ qa_reset_state()
        run Jump("sp91_scene_1720")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0023:
        description "chapters/extra/sp91.rpy:975 へっ?なにこれ?"
        $ qa_reset_state()
        run Jump("sp91_scene_1720")
        advance until "へっ?なにこれ?" timeout 60.0
        assert "へっ?なにこれ?"
    testcase d_0024:
        description "chapters/extra/sp91.rpy:1000 ？"
        $ qa_reset_state()
        run Jump("sp91_scene_1720")
        advance until "？" timeout 60.0
        assert "？"
    testcase d_0025:
        description "chapters/extra/sp91.rpy:1031 はい、あーん。"
        $ qa_reset_state()
        run Jump("sp91_scene_1720")
        advance until "はい、あーん。" timeout 60.0
        assert "はい、あーん。"
    testcase d_0026:
        description "chapters/extra/sp91.rpy:1155 おいしい?"
        $ qa_reset_state()
        run Jump("sp91_scene_1724")
        advance until "おいしい?" timeout 60.0
        assert "おいしい?"
    testcase d_0027:
        description "chapters/extra/sp91.rpy:1161 ホント!?"
        $ qa_reset_state()
        run Jump("sp91_scene_1724")
        advance until "ホント!?" timeout 60.0
        assert "ホント!?"
    testcase d_0028:
        description "chapters/extra/sp91.rpy:1192 な……！"
        $ qa_reset_state()
        run Jump("sp91_scene_1724")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0029:
        description "chapters/extra/sp91.rpy:1580 えっ、今なんか言った？"
        $ qa_reset_state()
        run Jump("sp91_scene_1739")
        advance until "えっ、今なんか言った？" timeout 60.0
        assert "えっ、今なんか言った？"
    testcase d_0030:
        description "chapters/extra/sp91.rpy:1621 へ?"
        $ qa_reset_state()
        run Jump("sp91_scene_1740")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0031:
        description "chapters/extra/sp91.rpy:1905 ホント?"
        $ qa_reset_state()
        run Jump("sp91_scene_1749")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0032:
        description "chapters/extra/sp91.rpy:2420 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1765")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0033:
        description "chapters/extra/sp91.rpy:2475 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1767")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0034:
        description "chapters/extra/sp91.rpy:2502 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1768")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0035:
        description "chapters/extra/sp91.rpy:2552 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1769")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0036:
        description "chapters/extra/sp91.rpy:2560 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1769")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0037:
        description "chapters/extra/sp91.rpy:2621 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1770")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0038:
        description "chapters/extra/sp91.rpy:2670 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1771")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0039:
        description "chapters/extra/sp91.rpy:3275 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1787")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0040:
        description "chapters/extra/sp91.rpy:3377 はい……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1790")
        advance until "はい……。" timeout 60.0
        assert "はい……。"
    testcase d_0041:
        description "chapters/extra/sp91.rpy:3400 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1791")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0042:
        description "chapters/extra/sp91.rpy:3404 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1791")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0043:
        description "chapters/extra/sp91.rpy:3453 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1792")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0044:
        description "chapters/extra/sp91.rpy:3460 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1792")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0045:
        description "chapters/extra/sp91.rpy:4250 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1808")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0046:
        description "chapters/extra/sp91.rpy:4400 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1811")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0047:
        description "chapters/extra/sp91.rpy:4404 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1811")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0048:
        description "chapters/extra/sp91.rpy:4939 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1824")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0049:
        description "chapters/extra/sp91.rpy:5373 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1833")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0050:
        description "chapters/extra/sp91.rpy:5627 すみません。"
        $ qa_reset_state()
        run Jump("sp91_scene_1839")
        advance until "すみません。" timeout 60.0
        assert "すみません。"
    testcase d_0051:
        description "chapters/extra/sp91.rpy:5848 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1845")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0052:
        description "chapters/extra/sp91.rpy:5887 え？なんのこと？"
        $ qa_reset_state()
        run Jump("sp91_scene_1846")
        advance until "え？なんのこと？" timeout 60.0
        assert "え？なんのこと？"
    testcase d_0053:
        description "chapters/extra/sp91.rpy:5918 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1847")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0054:
        description "chapters/extra/sp91.rpy:5947 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1848")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0055:
        description "chapters/extra/sp91.rpy:5951 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1848")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0056:
        description "chapters/extra/sp91.rpy:6158 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1853")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0057:
        description "chapters/extra/sp91.rpy:6262 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1856")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0058:
        description "chapters/extra/sp91.rpy:6266 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1856")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0059:
        description "chapters/extra/sp91.rpy:6340 うわっ！"
        $ qa_reset_state()
        run Jump("sp91_scene_1857")
        advance until "うわっ！" timeout 60.0
        assert "うわっ！"
    testcase d_0060:
        description "chapters/extra/sp91.rpy:6356 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1857")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0061:
        description "chapters/extra/sp91.rpy:6411 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1858")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0062:
        description "chapters/extra/sp91.rpy:6415 ……。"
        $ qa_reset_state()
        run Jump("sp91_scene_1858")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0063:
        description "chapters/extra/sp_d1.rpy:71 何か言ったかい？"
        $ qa_reset_state()
        run Jump("sp_d1_scene_1725")
        advance until "何か言ったかい？" timeout 60.0
        assert "何か言ったかい？"
    testcase d_0064:
        description "chapters/extra/sp_d1.rpy:143 ……。"
        $ qa_reset_state()
        run Jump("sp_d1_scene_1727")
        advance until "……。" timeout 60.0
        assert "……。"
    testcase d_0065:
        description "chapters/extra/sp_d1.rpy:154 ホント?"
        $ qa_reset_state()
        run Jump("sp_d1_scene_1727")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0066:
        description "chapters/extra/sp_d1.rpy:189 な……！"
        $ qa_reset_state()
        run Jump("sp_d1_scene_1728")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0067:
        description "chapters/extra/sp_d1.rpy:400 おいしい?"
        $ qa_reset_state()
        run Jump("sp_d1_scene_1732")
        advance until "おいしい?" timeout 60.0
        assert "おいしい?"
    testcase d_0068:
        description "chapters/extra/sp_d1.rpy:412 ……えっ？"
        $ qa_reset_state()
        run Jump("sp_d1_scene_1732")
        advance until "……えっ？" timeout 60.0
        assert "……えっ？"
    testcase d_0069:
        description "chapters/extra/sp_l1.rpy:7 ね、ねえ、サイト。おなか、空いてない？"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "ね、ねえ、サイト。おなか、空いてない？" timeout 60.0
        assert "ね、ねえ、サイト。おなか、空いてない？"
    testcase d_0070:
        description "chapters/extra/sp_l1.rpy:10 えっ?な、なんだよ、いきなり。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "えっ?な、なんだよ、いきなり。" timeout 60.0
        assert "えっ?な、なんだよ、いきなり。"
    testcase d_0071:
        description "chapters/extra/sp_l1.rpy:13 す・い・て・る・わ・よ・ね?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "す・い・て・る・わ・よ・ね?" timeout 60.0
        assert "す・い・て・る・わ・よ・ね?"
    testcase d_0072:
        description "chapters/extra/sp_l1.rpy:15 あ......ええっと......。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "あ......ええっと......。" timeout 60.0
        assert "あ......ええっと......。"
    testcase d_0073:
        description "chapters/extra/sp_l1.rpy:20 なんか、空いてる気がしてきた"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "なんか、空いてる気がしてきた" timeout 60.0
        assert "なんか、空いてる気がしてきた"
    testcase d_0074:
        description "chapters/extra/sp_l1.rpy:22 (ここは逆らわない方が良さそうだ。 怒らせるとやっかいだし)"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "(ここは逆らわない方が良さそうだ。 怒らせるとやっかいだし)" timeout 60.0
        assert "(ここは逆らわない方が良さそうだ。 怒らせるとやっかいだし)"
    testcase d_0075:
        description "chapters/extra/sp_l1.rpy:25 うん、そうよね。使い魔だからって、遠慮することはないのよ。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "うん、そうよね。使い魔だからって、遠慮することはないのよ。" timeout 60.0
        assert "うん、そうよね。使い魔だからって、遠慮することはないのよ。"
    testcase d_0076:
        description "chapters/extra/sp_l1.rpy:29 うん！ 空いてる空いてる！！"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "うん！ 空いてる空いてる！！" timeout 60.0
        assert "うん！ 空いてる空いてる！！"
    testcase d_0077:
        description "chapters/extra/sp_l1.rpy:31 (なんかよく分かんないけど...... ここはご機嫌とっとくべきだよな)"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "(なんかよく分かんないけど...... ここはご機嫌とっとくべきだよな)" timeout 60.0
        assert "(なんかよく分かんないけど...... ここはご機嫌とっとくべきだよな)"
    testcase d_0078:
        description "chapters/extra/sp_l1.rpy:34 もう俺、腹ぺこぺこ!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "もう俺、腹ぺこぺこ!!" timeout 60.0
        assert "もう俺、腹ぺこぺこ!!"
    testcase d_0079:
        description "chapters/extra/sp_l1.rpy:37 そう。良かった。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "そう。良かった。" timeout 60.0
        assert "そう。良かった。"
    testcase d_0080:
        description "chapters/extra/sp_l1.rpy:40 良かった?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "良かった?" timeout 60.0
        assert "良かった?"
    testcase d_0081:
        description "chapters/extra/sp_l1.rpy:43 あ、ううん。なんでもないの。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "あ、ううん。なんでもないの。" timeout 60.0
        assert "あ、ううん。なんでもないの。"
    testcase d_0082:
        description "chapters/extra/sp_l1.rpy:47 断固空いてない"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "断固空いてない" timeout 60.0
        assert "断固空いてない"
    testcase d_0083:
        description "chapters/extra/sp_l1.rpy:49 (ここで負けてなるものかっ!)"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "(ここで負けてなるものかっ!)" timeout 60.0
        assert "(ここで負けてなるものかっ!)"
    testcase d_0084:
        description "chapters/extra/sp_l1.rpy:52 全然!全く!完璧に!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "全然!全く!完璧に!!" timeout 60.0
        assert "全然!全く!完璧に!!"
    testcase d_0085:
        description "chapters/extra/sp_l1.rpy:54 (俺は断固として自分の意志を......)"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "(俺は断固として自分の意志を......)" timeout 60.0
        assert "(俺は断固として自分の意志を......)"
    testcase d_0086:
        description "chapters/extra/sp_l1.rpy:57 ......。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0087:
        description "chapters/extra/sp_l1.rpy:59 (って、なんか怒ってるし!!)"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "(って、なんか怒ってるし!!)" timeout 60.0
        assert "(って、なんか怒ってるし!!)"
    testcase d_0088:
        description "chapters/extra/sp_l1.rpy:62 あ、いや......。やっぱり......空いてるかも......。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "あ、いや......。やっぱり......空いてるかも......。" timeout 60.0
        assert "あ、いや......。やっぱり......空いてるかも......。"
    testcase d_0089:
        description "chapters/extra/sp_l1.rpy:65 ホント?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "ホント?" timeout 60.0
        assert "ホント?"
    testcase d_0090:
        description "chapters/extra/sp_l1.rpy:68 う、うん。ホントホント。あー、腹減ったなぁ!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "う、うん。ホントホント。あー、腹減ったなぁ!!" timeout 60.0
        assert "う、うん。ホントホント。あー、腹減ったなぁ!!"
    testcase d_0091:
        description "chapters/extra/sp_l1.rpy:71 良かった。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "良かった。" timeout 60.0
        assert "良かった。"
    testcase d_0092:
        description "chapters/extra/sp_l1.rpy:74 へっ?良かったって?何が?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "へっ?良かったって?何が?" timeout 60.0
        assert "へっ?良かったって?何が?"
    testcase d_0093:
        description "chapters/extra/sp_l1.rpy:77 じゃあ、今から食堂に行きましょう!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "じゃあ、今から食堂に行きましょう!" timeout 60.0
        assert "じゃあ、今から食堂に行きましょう!"
    testcase d_0094:
        description "chapters/extra/sp_l1.rpy:80 な……！"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "な……！" timeout 60.0
        assert "な……！"
    testcase d_0095:
        description "chapters/extra/sp_l1.rpy:83 ほらっ、早く!行くわよっ!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "ほらっ、早く!行くわよっ!" timeout 60.0
        assert "ほらっ、早く!行くわよっ!"
    testcase d_0096:
        description "chapters/extra/sp_l1.rpy:86 お、おいおい。なんだよ、急に......。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "お、おいおい。なんだよ、急に......。" timeout 60.0
        assert "お、おいおい。なんだよ、急に......。"
    testcase d_0097:
        description "chapters/extra/sp_l1.rpy:93 ほら......食べなさいよ。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "ほら......食べなさいよ。" timeout 60.0
        assert "ほら......食べなさいよ。"
    testcase d_0098:
        description "chapters/extra/sp_l1.rpy:97 へっ?なにこれ?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "へっ?なにこれ?" timeout 60.0
        assert "へっ?なにこれ?"
    testcase d_0099:
        description "chapters/extra/sp_l1.rpy:100 何って、シチューよ。これが本に見える?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "何って、シチューよ。これが本に見える?" timeout 60.0
        assert "何って、シチューよ。これが本に見える?"
    testcase d_0100:
        description "chapters/extra/sp_l1.rpy:104 いや、見えないけど。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "いや、見えないけど。" timeout 60.0
        assert "いや、見えないけど。"
    testcase d_0101:
        description "chapters/extra/sp_l1.rpy:107 でも、どうして?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "でも、どうして?" timeout 60.0
        assert "でも、どうして?"
    testcase d_0102:
        description "chapters/extra/sp_l1.rpy:109 (シチューだよな......。 どうして俺に?)"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "(シチューだよな......。 どうして俺に?)" timeout 60.0
        assert "(シチューだよな......。 どうして俺に?)"
    testcase d_0103:
        description "chapters/extra/sp_l1.rpy:113 あ......え、えっと、か、勘違いしないでよね!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "あ......え、えっと、か、勘違いしないでよね!" timeout 60.0
        assert "あ......え、えっと、か、勘違いしないでよね!"
    testcase d_0104:
        description "chapters/extra/sp_l1.rpy:116 別にあんたに食べさせようってだけで用意したわけじゃないんだから!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "別にあんたに食べさせようってだけで用意したわけじゃないんだから!!" timeout 60.0
        assert "別にあんたに食べさせようってだけで用意したわけじゃないんだから!!"
    testcase d_0105:
        description "chapters/extra/sp_l1.rpy:120 た、ただ、その......。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "た、ただ、その......。" timeout 60.0
        assert "た、ただ、その......。"
    testcase d_0106:
        description "chapters/extra/sp_l1.rpy:123 ？"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "？" timeout 60.0
        assert "？"
    testcase d_0107:
        description "chapters/extra/sp_l1.rpy:127 そ、そう!余っちゃったからっ!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "そ、そう!余っちゃったからっ!" timeout 60.0
        assert "そ、そう!余っちゃったからっ!"
    testcase d_0108:
        description "chapters/extra/sp_l1.rpy:130 あ......うん。分かった分かった。別にそんな、怒んなくても。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "あ......うん。分かった分かった。別にそんな、怒んなくても。" timeout 60.0
        assert "あ......うん。分かった分かった。別にそんな、怒んなくても。"
    testcase d_0109:
        description "chapters/extra/sp_l1.rpy:134 べ、別に怒ってはないけど。それで......どう?食べる?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "べ、別に怒ってはないけど。それで......どう?食べる?" timeout 60.0
        assert "べ、別に怒ってはないけど。それで......どう?食べる?"
    testcase d_0110:
        description "chapters/extra/sp_l1.rpy:138 あ、うん。もらう。美味そうだし。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "あ、うん。もらう。美味そうだし。" timeout 60.0
        assert "あ、うん。もらう。美味そうだし。"
    testcase d_0111:
        description "chapters/extra/sp_l1.rpy:142 そ、それじゃあ。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "そ、それじゃあ。" timeout 60.0
        assert "そ、それじゃあ。"
    testcase d_0112:
        description "chapters/extra/sp_l1.rpy:145 うん。スプーンを。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "うん。スプーンを。" timeout 60.0
        assert "うん。スプーンを。"
    testcase d_0113:
        description "chapters/extra/sp_l1.rpy:149 はい、あーん。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "はい、あーん。" timeout 60.0
        assert "はい、あーん。"
    testcase d_0114:
        description "chapters/extra/sp_l1.rpy:155 だから、あーん。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "だから、あーん。" timeout 60.0
        assert "だから、あーん。"
    testcase d_0115:
        description "chapters/extra/sp_l1.rpy:158 ......。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0116:
        description "chapters/extra/sp_l1.rpy:163 何の罰ゲーム？"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "何の罰ゲーム？" timeout 60.0
        assert "何の罰ゲーム？"
    testcase d_0117:
        description "chapters/extra/sp_l1.rpy:167 な、なによそれっ!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "な、なによそれっ!" timeout 60.0
        assert "な、なによそれっ!"
    testcase d_0118:
        description "chapters/extra/sp_l1.rpy:170 いや、だから、キュルケと賭けでもして負けたとか。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "いや、だから、キュルケと賭けでもして負けたとか。" timeout 60.0
        assert "いや、だから、キュルケと賭けでもして負けたとか。"
    testcase d_0119:
        description "chapters/extra/sp_l1.rpy:173 そんなことしないわよっ!馬鹿っ!いいから食べなさいっっ!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "そんなことしないわよっ!馬鹿っ!いいから食べなさいっっ!!" timeout 60.0
        assert "そんなことしないわよっ!馬鹿っ!いいから食べなさいっっ!!"
    testcase d_0120:
        description "chapters/extra/sp_l1.rpy:176 お、怒んなくてもいいだろ。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "お、怒んなくてもいいだろ。" timeout 60.0
        assert "お、怒んなくてもいいだろ。"
    testcase d_0121:
        description "chapters/extra/sp_l1.rpy:179 あ、あーん......。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "あ、あーん......。" timeout 60.0
        assert "あ、あーん......。"
    testcase d_0122:
        description "chapters/extra/sp_l1.rpy:186 あーん"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "あーん" timeout 60.0
        assert "あーん"
    testcase d_0123:
        description "chapters/extra/sp_l1.rpy:188 (何たくらんでるのか知らないけど......、 逆らわない方が身のためだよな)"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "(何たくらんでるのか知らないけど......、 逆らわない方が身のためだよな)" timeout 60.0
        assert "(何たくらんでるのか知らないけど......、 逆らわない方が身のためだよな)"
    testcase d_0124:
        description "chapters/extra/sp_l1.rpy:191 あ、あら、今日は素直じゃない。いつもこうだったらいいのに。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "あ、あら、今日は素直じゃない。いつもこうだったらいいのに。" timeout 60.0
        assert "あ、あら、今日は素直じゃない。いつもこうだったらいいのに。"
    testcase d_0125:
        description "chapters/extra/sp_l1.rpy:195 これ、毒でも入ってる？"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "これ、毒でも入ってる？" timeout 60.0
        assert "これ、毒でも入ってる？"
    testcase d_0126:
        description "chapters/extra/sp_l1.rpy:199 な、なんてこと言うのよっ!わたしがそんなことするわけないでしょっ!?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "な、なんてこと言うのよっ!わたしがそんなことするわけないでしょっ!?" timeout 60.0
        assert "な、なんてこと言うのよっ!わたしがそんなことするわけないでしょっ!?"
    testcase d_0127:
        description "chapters/extra/sp_l1.rpy:202 あ、い、いや、ごめん。冗談。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "あ、い、いや、ごめん。冗談。" timeout 60.0
        assert "あ、い、いや、ごめん。冗談。"
    testcase d_0128:
        description "chapters/extra/sp_l1.rpy:205 まったく、あんたってホント馬鹿。女心を分かってないんだから......。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "まったく、あんたってホント馬鹿。女心を分かってないんだから......。" timeout 60.0
        assert "まったく、あんたってホント馬鹿。女心を分かってないんだから......。"
    testcase d_0129:
        description "chapters/extra/sp_l1.rpy:208 え?女心って?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "え?女心って?" timeout 60.0
        assert "え?女心って?"
    testcase d_0130:
        description "chapters/extra/sp_l1.rpy:211 なんでもないわよっ!いいから食べなさいっ!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "なんでもないわよっ!いいから食べなさいっ!!" timeout 60.0
        assert "なんでもないわよっ!いいから食べなさいっ!!"
    testcase d_0131:
        description "chapters/extra/sp_l1.rpy:214 わ、分かったよ。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "わ、分かったよ。" timeout 60.0
        assert "わ、分かったよ。"
    testcase d_0132:
        description "chapters/extra/sp_l1.rpy:218 もぐもぐもぐ……。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "もぐもぐもぐ……。" timeout 60.0
        assert "もぐもぐもぐ……。"
    testcase d_0133:
        description "chapters/extra/sp_l1.rpy:221 おいしい?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "おいしい?" timeout 60.0
        assert "おいしい?"
    testcase d_0134:
        description "chapters/extra/sp_l1.rpy:224 うん!美味い!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "うん!美味い!!" timeout 60.0
        assert "うん!美味い!!"
    testcase d_0135:
        description "chapters/extra/sp_l1.rpy:227 ホント!?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "ホント!?" timeout 60.0
        assert "ホント!?"
    testcase d_0136:
        description "chapters/extra/sp_l1.rpy:230 いやー、やっぱ美味いよなあ、この食堂の料理!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "いやー、やっぱ美味いよなあ、この食堂の料理!" timeout 60.0
        assert "いやー、やっぱ美味いよなあ、この食堂の料理!"
    testcase d_0137:
        description "chapters/extra/sp_l1.rpy:234 ......。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0138:
        description "chapters/extra/sp_l1.rpy:237 いやー、もう、俺のたったひとつの楽しみなんだよなあ、メシ喰うのはっ!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "いやー、もう、俺のたったひとつの楽しみなんだよなあ、メシ喰うのはっ!!" timeout 60.0
        assert "いやー、もう、俺のたったひとつの楽しみなんだよなあ、メシ喰うのはっ!!"
    testcase d_0139:
        description "chapters/extra/sp_l1.rpy:240 ......。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0140:
        description "chapters/extra/sp_l1.rpy:243 って......あれ?どうした?ルイズ?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "って......あれ?どうした?ルイズ?" timeout 60.0
        assert "って......あれ?どうした?ルイズ?"
    testcase d_0141:
        description "chapters/extra/sp_l1.rpy:246 ......。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "......。" timeout 60.0
        assert "......。"
    testcase d_0142:
        description "chapters/extra/sp_l1.rpy:249 もしもーし。ルイズさーん。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "もしもーし。ルイズさーん。" timeout 60.0
        assert "もしもーし。ルイズさーん。"
    testcase d_0143:
        description "chapters/extra/sp_l1.rpy:254 ......なによ。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "......なによ。" timeout 60.0
        assert "......なによ。"
    testcase d_0144:
        description "chapters/extra/sp_l1.rpy:257 へ?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "へ?" timeout 60.0
        assert "へ?"
    testcase d_0145:
        description "chapters/extra/sp_l1.rpy:260 なによなによっ!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "なによなによっ!" timeout 60.0
        assert "なによなによっ!"
    testcase d_0146:
        description "chapters/extra/sp_l1.rpy:263 いや......何が?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "いや......何が?" timeout 60.0
        assert "いや......何が?"
    testcase d_0147:
        description "chapters/extra/sp_l1.rpy:266 どうせ......、どうせ、わたしなんてっっ!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "どうせ......、どうせ、わたしなんてっっ!!" timeout 60.0
        assert "どうせ......、どうせ、わたしなんてっっ!!"
    testcase d_0148:
        description "chapters/extra/sp_l1.rpy:269 い、いや、だから、何が?"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "い、いや、だから、何が?" timeout 60.0
        assert "い、いや、だから、何が?"
    testcase d_0149:
        description "chapters/extra/sp_l1.rpy:272 サイトのばかぁぁぁっ!!"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "サイトのばかぁぁぁっ!!" timeout 60.0
        assert "サイトのばかぁぁぁっ!!"
    testcase d_0150:
        description "chapters/extra/sp_l1.rpy:277 あ......。行っちゃった。"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "あ......。行っちゃった。" timeout 60.0
        assert "あ......。行っちゃった。"
    testcase d_0151:
        description "chapters/extra/sp_l1.rpy:279 (何怒ってるんだよ、変な奴......)"
        $ qa_reset_state()
        run Jump("sp_l1")
        advance until "(何怒ってるんだよ、変な奴......)" timeout 60.0
        assert "(何怒ってるんだよ、変な奴......)"
