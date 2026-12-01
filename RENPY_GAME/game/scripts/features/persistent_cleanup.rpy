# persistent_cleanup.rpy -- удаление устаревших ключей persistent.
#
# Причина: в game/saves/persistent лежат ключи от старой версии системы
# симпатии, когда значения писались в persistent. Текущая система
# (scripts/features/sympathy.rpy) хранит симпатию в store-переменных
# (`default louise_sympathy = 0` и т.д.) и в persistent НЕ пишет.
#
# Ключи ниже не читаются ни одним .rpy / .rpyc (проверено 2026-11-30):
#   * saito_sympathy -- Саито главный герой, шкалы симпатии к нему нет;
#   * <heroine>_sympathy -- устаревшие копии store-переменных;
#   * dialogueBoxOpacity / nameboxOpacity -- старые GUI-настройки.
#
# Служебные ключи Ren'Py (начинаются с "_": _seen_ever, _chosen,
# _preferences, ...) НЕ трогаются -- ими управляет движок.
init python:
    def _remove_stale_persistent_keys():
        stale_keys = (
            "saito_sympathy",
            "louise_sympathy",
            "siesta_sympathy",
            "tabitha_sympathy",
            "kirche_sympathy",
            "haruna_sympathy",
            "henrietta_sympathy",
            "dialogueBoxOpacity",
            "nameboxOpacity",
        )
        removed = []
        for key in stale_keys:
            # persistent.__getattr__ возвращает None для любого отсутствующего
            # ключа, поэтому hasattr() здесь бесполезен -- проверяем __dict__.
            if key in persistent.__dict__:
                delattr(persistent, key)
                removed.append(key)
        return removed

    _remove_stale_persistent_keys()
