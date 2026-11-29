# Прямая проверка работающего перевода в игре: RU отображается как RU,
# JA как JA, без молчаливого фолбэка на английский.
# Проверяем первые 3 реплики пролога (есть пары old/new в tl).
init python:
    def qa_tl_pair(lang, old):
        """Проверить, что в tl/<lang> есть пара old->new для строки old."""
        import re, os
        base = os.path.join(renpy.game.basepath, "tl", lang)
        for fn in ("dialogs.rpy", "choises.rpy", "common.rpy", "overlays.rpy"):
            p = os.path.join(base, fn)
            if not os.path.exists(p):
                continue
            text = open(p, encoding="utf-8").read()
            pat = r'old\s+"' + re.escape(old) + r'"\s*\n\s*new\s+"([^"]*)"'
            m = re.search(pat, text)
            if m:
                return m.group(1)
        return None

testsuite qa_i18n_live:
    setup:
        skip until screen "main_menu" timeout 30.0

    teardown:
        exit

    testcase live_en:
        description "EN: стартовая реплика отображается на английском"
        run Language(None)
        run Jump("ch0")
        advance until "Where did the explosion happen?" timeout 30.0
        assert "Where did the explosion happen?"

    testcase live_ru:
        description "RU: та же реплика отображается как 'Где произошёл взрыв?'"
        run Language("russian")
        run Jump("ch0")
        advance until "Где произошёл взрыв?" timeout 30.0
        assert "Где произошёл взрыв?"
        assert eval (qa_tl_pair("russian", "Where did the explosion happen?") == "Где произошёл взрыв?")

    testcase live_ja:
        description "JA: та же реплика отображается как 'どこで爆発だ！'"
        run Language("japanese")
        run Jump("ch0")
        advance until "どこで爆発だ！" timeout 30.0
        assert "どこで爆発だ！"
        assert eval (qa_tl_pair("japanese", "Where did the explosion happen?") == "どこで爆発だ！")

    testcase live_crosscheck:
        description "Cross-check: RU и JA пары различны, вторая реплика тоже переводится"
        run Language("japanese")
        run Jump("ch0")
        advance until "どこで爆発だ！" timeout 30.0
        assert eval (qa_tl_pair("russian", "Where did the explosion happen?") != qa_tl_pair("japanese", "Where did the explosion happen?"))
        advance until "は、大通りに面した通りで数回、爆薬による爆発が確認されています。" timeout 30.0
        assert eval (qa_tl_pair("japanese", "Sir—on the street facing the main avenue, multiple explosions involving explosive materials have been confirmed.") == "は、大通りに面した通りで数回、爆薬による爆発が確認されています。")

