## sympathy.rpy - Система симпатии (Tsun/Dere)

default louise_sympathy = 0
default haruna_sympathy = 0
default henrietta_sympathy = 0
default siesta_sympathy = 0
default tabitha_sympathy = 0
default kirche_sympathy = 0

# Маршрут главы 5 (route 1-6): вычисляется compute_zero_route() по макс. симпатии
default zero_route = 1

# Отслеживание "известных" персонажей (показываются в меню только после первого взаимодействия)
default known_characters = set()

# ============================================
# ШКАЛА ТУНДЭРЕ (zero_tundele) — механика оригинала PS2, SCENE_0003.txt:
#   tndl():2707-2728 — сброс в 127, шаг ±30, кламп 0..255;
#   date():2551-2585 — < 40 → тундэре-событие (chapter_90),
#                      >= 211 → дэре-событие (chapter_91, кормёжка = слот 0);
#   getTunDeleScene():2485-2529 — выбор слота: event==0 → ×1, event==1 → ×4,
#                      event==2 → приоритет (уровень 2), event>=3 → выбывает.
# Отдельная шкала от zero_likes: в оригинале tndl() вызывается и после
# like() других персонажей (знак может быть обратен знаку like).
# ============================================
default zero_tundele = 127
default zero_tundele_count = 0
default zero_tun_event = [0, 0, 0, 0, 0, 0]
default zero_dele_event = [0, 0, 0, 0, 0, 0]
# Keep future extra draws in the save, independent of the process-wide RNG.
default zero_extra_rng = renpy.random.Random()
# Флаг «extra-сцена показана». Выставляется tndl_call_extra() ДО renpy.call(),
# потому что renpy.call() прерывает текущий Python-блок: присваивание
# `$ tndl_shown = tndl_call_extra(...)` в вызывающем сценарии не успевает
# выполниться и после возврата из extra-сцены даёт NameError.
default tndl_shown = False

# Словарь данных персонажей для системы симпатии
init python:
    sympathy_characters = {
        "louise": {
            "name": "Louise",
            "icon": "gui/system/icons/louise_icon.webp",
            "var": "louise_sympathy",
            "color": "#e9acb3",
            "has_tsun_dere": True  # Только у Louise есть tsun/dere
        },
        "haruna": {
            "name": "Haruna",
            "icon": "gui/system/icons/haruna_icon.webp",
            "var": "haruna_sympathy",
            "color": "#4b4d51",
            "has_tsun_dere": False
        },
        "henrietta": {
            "name": "Henrietta",
            "icon": "gui/system/icons/henrietta_icon.webp",
            "var": "henrietta_sympathy",
            "color": "#782163",
            "has_tsun_dere": False
        },
        "siesta": {
            "name": "Siesta",
            "icon": "gui/system/icons/siesta_icon.webp",
            "var": "siesta_sympathy",
            "color": "#535a6a",
            "has_tsun_dere": False
        },
        "tabitha": {
            "name": "Tabitha",
            "icon": "gui/system/icons/tabitha_icon.webp",
            "var": "tabitha_sympathy",
            "color": "#b4dfec",
            "has_tsun_dere": False
        },
        "kirche": {
            "name": "Kirche",
            "icon": "gui/system/icons/kirche_icon.webp",
            "var": "kirche_sympathy",
            "color": "#e36566",
            "has_tsun_dere": False
        }
    }

    def update_sympathy(value, char_key="louise", min_val=None, max_val=None,
                        up_sound="audio/sfx/sfx_0048.ogg",
                        down_sound="audio/sfx/sfx_0049.ogg"):
        """Apply PS2 points without clipping the route score for display."""
        char_data = sympathy_characters.get(char_key, None)
        if char_data is None:
            var_name = char_key + "_sympathy"
        else:
            var_name = char_data["var"]
        
        # Получаем текущее значение (из store, не persistent - для rollback)
        old_value = getattr(renpy.store, var_name, 0)
        
        # Сохраняем полную сумму для checkRoute, включая баллы сверх края шкалы.
        new_value = old_value + value
        if min_val is not None:
            new_value = max(min_val, new_value)
        if max_val is not None:
            new_value = min(max_val, new_value)
        
        # Сохраняем новое значение в store (поддерживает rollback)
        setattr(renpy.store, var_name, new_value)
        
        # Добавляем персонажа в "известные"
        if new_value != old_value:
            renpy.store.known_characters.add(char_key)
        if char_data and new_value != old_value and journal_unlocked():
            journal_notify(char_key, new_value - old_value, up_sound, down_sound)
        return new_value
    
    def get_sympathy(char_key="louise"):
        """Получить текущее значение симпатии персонажа"""
        char_data = sympathy_characters.get(char_key, None)
        if char_data:
            var_name = char_data["var"]
        else:
            var_name = char_key + "_sympathy"
        
        return getattr(renpy.store, var_name, 0)
    
    def set_sympathy(char_key, value, min_val=None, max_val=None):
        """Установить значение симпатии напрямую (без анимации)"""
        char_data = sympathy_characters.get(char_key, None)
        if char_data:
            var_name = char_data["var"]
        else:
            var_name = char_key + "_sympathy"
        
        if min_val is not None:
            value = max(min_val, value)
        if max_val is not None:
            value = min(max_val, value)
        setattr(renpy.store, var_name, value)
        
        # Добавляем в известные
        if value:
            renpy.store.known_characters.add(char_key)
        
        return value
    
    def is_character_known(char_key):
        """Проверить, известен ли персонаж"""
        return char_key in renpy.store.known_characters

    def compute_zero_route():
        """Маршрут (route) главы 5 — аналог PS2 checkRoute() (SCENE_0003.txt).

        JA-канон (ps2_source/scripts/SCENE_0003.txt, function checkRoute):
        маршрут = девушка с МАКСИМАЛЬНОЙ симпатией; при равенстве побеждает
        более ранняя проверка в порядке PS2. Числовой route:
            1 = Луиза, 2 = Кюрке, 3 = Табаса, 4 = Сиеста,
            5 = Анриетта, 6 = Харуна.
        PS2 дополнительно принудительно ставит route=1 (Луиза) при
        zero_tundele_count >= 4.

        Порядок проверок полностью повторяет checkRoute() из SCENE_0003:
        Haruna (6), Siesta (4), Henrietta (5), Tabitha (3), Kirche (2).
        Louise (1) — fallback, если ни одна из этих проверок не сработала.
        Поэтому при равенстве всех шести значений, включая стартовые нули,
        выбирается route 6: isMax(5) истинно.
        """
        # PS2 checkRoute() (SCENE_0003.txt:2930): при 4+ просмотренных
        # тундэре/дэре-сценах маршрут принудительно Луиза (route 1).
        if store.zero_tundele_count >= 4:
            return 1
        order = [("haruna", 6), ("siesta", 4), ("henrietta", 5),
                 ("tabitha", 3), ("kirche", 2), ("louise", 1)]
        vals = [(name, route, get_sympathy(name)) for name, route in order]
        best = max(v for _, _, v in vals)
        for _, route, v in vals[:-1]:
            if v == best:
                return route
        return 1

# ============================================
# ФУНКЦИИ ШКАЛЫ ТУНДЭРЕ (механика оригинала PS2)
# ============================================
init python:
    def tndl(add=None):
        """Шкала тундэре (SCENE_0003.txt tndl():2707-2728).

        None → сброс в 127 (вызов tndl(null) в начале главы источника),
        иначе прибавить add с клампом 0..255.
        """
        if add is None:
            renpy.store.zero_tundele = 127
        else:
            cur = getattr(renpy.store, "zero_tundele", 127)
            renpy.store.zero_tundele = max(0, min(255, cur + add))
            delta = renpy.store.zero_tundele - cur
            if delta and journal_unlocked():
                UP_SOUND = "audio/sfx/sfx_0048.ogg" ## 51
                DOWN_SOUND = "audio/sfx/sfx_0049.ogg" ## 52
                journal_notify("tundele", delta, UP_SOUND, DOWN_SOUND)

    def tndl_pick(events):
        """Выбор слота extra-сцены (реплика getTunDeleScene():2485-2529 при
        restrict = false): уровень 2 (event == 2) приоритетен, иначе уровень 1
        с весами (event == 0 → ×1, event == 1 → ×4, 確率4倍); event >= 3 →
        слот выбывает. Возвращает номер слота 0..5 или None (показывать
        нечего).
        """
        level1, level2 = [], []
        for i, ev in enumerate(events):
            if ev == 0:
                level1.append(i)
            elif ev == 1:
                level1.extend((i, i, i, i))
            elif ev == 2:
                level2.append(i)
        if level2:
            return store.zero_extra_rng.choice(level2)
        if level1:
            return store.zero_extra_rng.choice(level1)
        return None
# ============================================

# =============================================================================
#  ВЫЗОВ EXTRA-СЦЕНЫ ПО СЛОТУ (2026-11-20)
#  Канон PS2: getTunDeleScene() — SCENE_0003.txt:2485-2529;
#  сцена = base + 2 + slot*3 + event[slot]; date() — :2550-2585:
#    zero_tundele < 40   -> getTunScene()  (тундэре, base 1533 = chapter_90)
#    zero_tundele >= 211 -> getDeleScene() (дэре,   base 1697 = chapter_91)
#  base из ps2_source/README.txt:85-86. Слот 0 дэре = 1699 = sp_l1 (кормёжка).
# =============================================================================
init python:
    DELE_SCENES = {
        # Слот 0 имеет три вариации по event[0]: 1699/1700/1701.
        # 1699 = sp_l1, 1700 = sp_d1_scene_1700, 1701 = sp91_scene_1701 —
        # все три резолвятся tndl_scene_label() и доступны из 7 гейтов даты.
        0: "sp_l1",              # 1699 + 0 — уже подключён в 7 гейтах
        1: "sp91_scene_1702",    # 1697 + 2 + 1*3 + 0
        2: "sp91_scene_1705",
        3: "sp91_scene_1708",
        4: "sp91_scene_1711",
        5: "sp91_scene_1714",
    }
    TUN_SCENES = {
        0: "sp90_scene_1535",    # 1533 + 2 + 0*3 + 0
        1: "sp90_scene_1538",
        2: "sp90_scene_1541",
        3: "sp90_scene_1544",
        4: "sp90_scene_1547",
        5: "sp90_scene_1550",
    }

    def tndl_scene_label(is_tun, slot, event_value=0):
        """Лейбл extra-сцены по канону: base + 2 + slot*3 + event[slot].

        Все 6 слотов × 3 значения event — это 18 самостоятельных входов
        (тундэре: 1535…1552, дэре: 1699…1716). Канон PS2:
        getTunDeleScene() — SCENE_0003.txt:2485-2529.
        """
        base = 1533 if is_tun else 1697
        scene_id = base + 2 + slot * 3 + event_value
        if is_tun:
            return "sp90_scene_" + str(scene_id)
        # Дэре, слот 0: event 0/1/2 → сцены 1699/1700/1701 — три разных входа.
        # 1699 = sp_l1 (кормёжка); 1700 лежит в sp_d1.rpy под префиксом
        # sp_d1_scene_* (в sp91.rpy сцены 1700 нет); 1701 = sp91_scene_1701.
        # Раньше любое event[0] давало sp_l1, из-за чего sp_d1 и 1701 были
        # недостижимы из основной линии (аудит extra, reports/scene_audit_extra.md §5.2).
        if slot == 0:
            if event_value == 0:
                return "sp_l1"
            if event_value == 1:
                return "sp_d1_scene_1700"
        return "sp91_scene_" + str(scene_id)

    def tndl_call_extra(is_tun, events, counter_kind="count"):
        """Выбрать слот и показать extra-сцену; вернуть True, если показана.

        ВАЖНО: renpy.call() переключает контекст через исключение, поэтому
        `$ tndl_shown = tndl_call_extra(...)` в вызывающем сценарии НЕ успевает
        выполнить присваивание. Флаг выставляется здесь, до вызова сцены, — после её
        `return` вызывающий код читает уже установленное значение.
        """
        store.tndl_shown = False
        slot = tndl_pick(events)
        if slot is None:
            return False
        label = tndl_scene_label(is_tun, slot, events[slot])

        if is_tun:
            store.zero_tun_event[slot] += 1
        else:
            store.zero_dele_event[slot] += 1
        store.zero_tundele_count += 1
        store.tndl_shown = True
        renpy.call(label)
        return True

# checkKiss() — PS2 SCENE_0003.txt:2955-2961:
#   zero_kiss = zero_tundele_count >= 4 ? 0 : 1.
# Ветка Kiss: 1 -> сцены 519/864/900/991, 0 -> 520/865/901/992.
init python:
    def check_kiss():
        store.zero_kiss = 0 if store.zero_tundele_count >= 4 else 1
        return store.zero_kiss

default zero_kiss = 1
default zero_tndl_done = None

# tndlEnd() — PS2 SCENE_0003.txt:2904: next(zero_tndl_done, true).
# В порте возврат из extra-сцены делается `return` в конце каждой сцены
# (sp90/sp91/sp_d1), что функционально эквивалентно. Хелпер оставлен для
# прямого соответствия канону и на случай вызова из сценария.
init python:
    def tndlEnd():
        target = store.zero_tndl_done
        if target:
            renpy.jump(target)
        renpy.return_statement()
