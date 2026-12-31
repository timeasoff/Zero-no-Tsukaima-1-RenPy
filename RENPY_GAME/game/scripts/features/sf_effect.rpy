# ==== IMAGES ====
image black = "#000"
image white = "#fff"

image border = "gui/border.png"

transform border_left:
    zoom 0.85
    xalign 0.05
    yalign 0.5

    
transform border_right:
    zoom 0.85
    xzoom -1
    xalign 0.95
    yalign 0.5


# =============================================================================
#  ПОЗИЦИЯ ФОНА
# =============================================================================
transform bg_center:
    zoom 0.85
    xalign 0.5
    yalign 0.5

transform bg_default:
    zoom 1
    xalign 0.5
    yalign 0.5

transform bg_vignette:
    zoom 0.65
    xalign 0.5
    yalign 0.5

transform cg_vignette:
    # CG ужат 2560x1792 -> 1920x1344 (x0.75).
    # 0.65 / 0.75 сохраняет прежний размер на экране: 1664x1165.
    zoom 0.8666666666666667
    xalign 0.5
    yalign 0.5

transform color_cover:
    zoom 2.0
    xalign 0.5
    yalign 0.5

transform fullscreen:
    xysize (config.screen_width, config.screen_height)

transform cover:
    xalign 0.5
    yalign 0.5
    fit "cover"

# =============================================================================
#  БАЗОВЫЕ ПЕРЕХОДЫ (используются в обычных scene ... with fade / with flash)
# =============================================================================

define flash = Fade(0.1, 0.5, 0.5, color="#fff")
define fade  = Fade(0.5, 0.0, 0.5)

# Имя последнего показанного через эффекты фона. Нужно, чтобы новый фон
# с ДРУГИМ тегом ("bg ..." -> "cg ...") надёжно заменял предыдущий, а не
# оставался лежать под ним. (см. фикс бага 2)
default _fx_bg_name = None

# =============================================================================
#  ГЕНЕРАТОР СЛУЧАЙНОЙ ТРЯСКИ (для blow)
#  Каждый кадр вычисляет новое случайное смещение — резкая, неравномерная
#  тряска (взрыв), а не плавное качание.
# =============================================================================
init python:
    import random as _fx_random

    def _make_blow_shaker(strength, duration):
        s = int(strength)
        dur = float(duration)
        def _shaker(trans, st, at):
            if st >= dur:
                trans.xoffset = 0
                trans.yoffset = 0
                return None
            # резкое случайное смещение на каждом кадре
            trans.xoffset = _fx_random.randint(-s, s)
            trans.yoffset = _fx_random.randint(-s, s)
            return 0   # перерисовать на следующем кадре
        return _shaker

# =============================================================================
#  ТРАНСФОРМЫ ТРЯСКИ (единственный источник истины)
#    hit_shake  — плавная, быстрая тряска (затухающие колебания)
#    blow_shake — резкие случайные рывки (взрыв)
# =============================================================================
transform hit_shake(duration=0.35, strength=25, *, old_widget=None, new_widget=None):
    delay duration
    new_widget
    events False
    stage_hit(duration, strength)
    events True

transform stage_hit(duration, strength):
    linear (duration * 0.15) xoffset strength
    linear (duration * 0.20) xoffset -(strength * 0.7)
    linear (duration * 0.20) xoffset (strength * 0.45)
    linear (duration * 0.20) xoffset -(strength * 0.25)
    linear (duration * 0.25) xoffset 0

transform blow_shake(duration=0.7, strength=30, *, old_widget=None, new_widget=None):
    delay duration
    new_widget
    events False
    stage_blow(duration, strength)
    events True

transform stage_blow(duration, strength):
    function _make_blow_shaker(strength, duration)
    xoffset 0
    yoffset 0

# =============================================================================
#  ЭФФЕКТЫ СЦЕНЫ
#
#  Публичные функции (первый аргумент — фон, без ключа):
#      fade_fx(bg=None, ...)   — обычное затухание в чёрный и проявление
#      flash_fx(bg=None, ...)  — мягкая матовая вспышка (полностью перекрывает)
#      hit_fx(bg=None, ...)    — плавная быстрая тряска
#      blow_fx(bg=None, ...)   — резкая случайная тряска (взрыв)
#
#  Комбинирование через scene_fx (порядок задаётся кортежем/строкой):
#      $ scene_fx(("flash", "blow"), "town_square_night")   # сначала вспышка, потом тряска
#      $ scene_fx("hit fade", "bg forest")                  # то же строкой

#      $ scene_fx(("hit", "fade"), "town_square_night", duration=(0.3, 2)) - удар с затемнением , у каждого своя длительность анимации
#
#  Общие параметры: duration, sprites, mode, side, center_front, sound,
#  hide, window_hide, new_music, music_fadein, stop_music, music_fadeout,
#  strength.
#
#  window_hide — скрывает диалоговое окно вместе с эффектом.
#      По умолчанию True для fade/flash, False для hit/blow/dissolve.
#      Обратно окно возвращать не нужно — следующая реплика покажет его сама.
# =============================================================================
init -1 python:

    _FX_COVERING = ("fade", "flash")            # прячут персонажей по умолчанию
    _FX_SCENE    = ("fade", "flash", "dissolve") # меняют сцену -> commit до эффекта
    _FX_KNOWN    = ("fade", "flash", "hit", "blow", "dissolve")
    _FX_DEFAULT_DUR = {"fade": 1.0, "flash": 1.0, "hit": 0.35, "blow": 0.7, "dissolve": 0.5}

    def _show_vignette():
        renpy.show(
            "border", what=_art_switch(Null(), "border"),
            at_list=[border_left],
            tag="_fx_border_left",
            layer="master",
            zorder=1000
        )

        renpy.show(
            "border", what=_art_switch(Null(), "border"),
            at_list=[border_right],
            tag="_fx_border_right",
            layer="master",
            zorder=1000
        )
    def _hide_vignette():
        renpy.hide("_fx_border_left", layer="master")
        renpy.hide("_fx_border_right", layer="master")

    # --- ФИКС БАГА 2 ---
    # Единый тег для ВСЕХ фонов/CG, которые показываются через эффекты.
    # Ren'Py заменяет изображение только в пределах одного тега. Раньше
    # "bg forest" имел тег "bg", а "cg ha_forest" — тег "cg", поэтому новый
    # CG показывался ПОВЕРХ (или под) старого фона, и визуально фон «не менялся».
    # Показывая любой фон под одним и тем же тегом, мы гарантируем, что новый
    # фон (bg ИЛИ cg) всегда полностью заменяет предыдущий.
    _FX_BG_TAG = "bg"

    def _parse_effects(effect):
        """Строку/кортеж эффектов -> упорядоченный список известных эффектов."""
        if not effect:
            return []
        if isinstance(effect, (tuple, list)):
            out = []
            for e in effect:
                out += _parse_effects(e)
            return out
        return [e for e in str(effect).lower().split() if e in _FX_KNOWN]

    def _dur_for(duration, index, default):
        """Длительность конкретного эффекта. duration может быть числом или
        кортежем/списком (своя длительность на каждый эффект)."""
        if isinstance(duration, (tuple, list)):
            if index < len(duration) and duration[index] is not None:
                return float(duration[index])
            return default
        if duration is None:
            return default
        return float(duration)

    def _fx_transition(effect, duration, strength):
        """Возвращает переход для одного эффекта (duration уже вычислен)."""
        if effect == "fade":
            # обычное затухание в чёрный (полностью перекрывает экран)
            return Fade(duration * 0.45, duration * 0.10, duration * 0.45, color="#000000")
        if effect == "flash":
            # мягкая матовая вспышка в белый (полностью перекрывает экран)
            return Fade(duration * 0.30, duration * 0.10, duration * 0.60, color="#ffffff")
        if effect == "dissolve":
            return Dissolve(duration)
        if effect == "hit":
            return hit_shake(duration=duration, strength=(25 if strength is None else strength))
        if effect == "blow":
            return blow_shake(duration=duration, strength=(30 if strength is None else strength))
        return None

    # -------------------------------------------------------------------------
    #  ФИКС БАГА 1: показ персонажей ВНУТРИ эффекта БЕЗ собственного
    #  renpy.with_statement.
    #
    #  Раньше _commit() звал show_sprites(..., anim=None). Но show_sprites
    #  внутри себя выполняет renpy.with_statement(None) — это НЕМЕДЛЕННО
    #  «фиксирует» текущее состояние экрана (гасит mage) ещё ДО того, как
    #  запустится переход flash/fade. Поэтому mage пропадал ДО вспышки.
    #
    #  Здесь мы только СТАВИМ картинки в очередь (renpy.show/renpy.hide) и
    #  обновляем состояние слотов, НО не вызываем with_statement. Тогда все
    #  изменения (гашение mage + показ новых) попадают в один переход
    #  flash/fade, который вызывается уже в scene_fx после _commit().
    # -------------------------------------------------------------------------
    def _stage_sprites_instant(chars, mode="normal", side=None, center_front=None):
        # [ЗАДАЧА 4] fade/dissolve сами управляют сценой — снимаем "ожидание
        # полной замены", выставленное предыдущим show_sprites(None).
        store._sprite_full_replace_pending = False
        if chars is None:
            return

        if isinstance(chars, str):
            chars = [chars]
        chars = list(chars)
        n = len(chars)

        if n == 0:
            return
        elif n == 1:
            slots_order = [side or "center"]
        elif n == 2:
            slots_order = ["left", "right"]
        elif n == 3:
            slots_order = ["left", "center", "right"]
        else:
            raise Exception("scene_fx: поддерживается от 1 до 3 персонажей")

        # None обозначает пустую позицию, не сдвигая остальные спрайты.
        layout = {
            slots_order[i]: img
            for i, img in enumerate(chars)
            if img is not None
        }

        # уникализация тегов при коллизии (как в show_sprites)
        base_tags = {s: _tag_of(img) for s, img in layout.items()}
        tag_counts = {}
        for _bt in base_tags.values():
            tag_counts[_bt] = tag_counts.get(_bt, 0) + 1

        # порядок наложения центрального относительно боковых
        def _order_key(s):
            if s != "center":
                return 1
            if center_front is True:
                return 2
            if center_front is False:
                return 0
            return 1

        new_state = {}
        _defined_images = renpy.list_images()
        for s in sorted(layout.keys(), key=_order_key):
            img = layout[s]
            # Деградация при отсутствующей эмоции (как в show_sprites):
            # "l 3 angry" -> "l 3", если базовая поза определена.
            if isinstance(img, str) and img not in _defined_images:
                _parts = img.split()
                if len(_parts) > 2 and " ".join(_parts[:2]) in _defined_images:
                    img = " ".join(_parts[:2])
                    layout[s] = img
                    bt = img.split()[0]
            bt = base_tags[s]
            tag = bt if tag_counts[bt] == 1 else (bt + "__" + s)
            store._sprite_z += 1
            z, xa, ya, xo = _geom_for(img, mode, s)
            renpy.show(img, at_list=[chara_at(z, xa, ya, xo)],
                       tag=tag, zorder=store._sprite_z)
            new_state[s] = (tag, img, mode, store._sprite_z)
        store._sprite_slots = new_state

    def scene_fx(effect="fade", new_bg=None, duration=None, hide=None, window_hide=None, sprites=None, mode="normal", side=None, center_front=None, sound=None, hud=None, stop_music=False, music_fadeout=1.0, new_music=None, music_fadein=1.0, strength=None, bg_position="fullscreen", type="bg", restart_music=False, flash_timing=None):
        effects = _parse_effects(effect)
        has_cover = any(e in _FX_COVERING for e in effects)

        renpy.show(
            "black",
            at_list=[color_cover],
            tag="_fx_black",
            layer="master",
            zorder=-100
        )
        if type == "cg":
            bg_position = "cg_vignette"

        # По умолчанию перекрывающие эффекты (fade/flash) убирают персонажей,
        # тряска (hit/blow) — оставляет.
        if hide is None:
            # A full CG replaces the previous cast even on a crossfade.
            # Explicit hide=False and sprites supplied for the new scene still win.
            hide = has_cover or (type == "cg" and new_bg is not None and "dissolve" in effects)

        # window hide (скрытие диалогового окна).
        # По умолчанию: для fade/flash — True, для остальных (hit/blow/dissolve) — False.
        # Окно не возвращаем обратно вручную: следующая реплика (window auto)
        # покажет его сама.
        if window_hide is None:
            window_hide = has_cover or type == "cg"
        if window_hide:
            # window auto hide None: restore the window on the next line.
            store._window_hide(None, auto=True)
        
        if "flash" in effect and "blow" in effect and sound is None:
            sound = "blow" 

        # 1) Звук
        if sound is not None:
            renpy.sound.play(getattr(store.audio, sound, sound))

        # 2) Остановка музыки
        pending_music = _prepare_bgm(new_music, stop_music, restart_music, music_fadeout)

        # 3) HUD / quick menu
        if hud is None:
            hud = hide
        if hud:
            store.quick_menu = False
            if hasattr(store, "sympathy_hud_visible"):
                store._fade_hud_was = store.sympathy_hud_visible
                store.sympathy_hud_visible = False

        # 4) Смена сцены (фон/персонажи) — применяется один раз.
        _state = {"done": False}
        def _commit():
            if _state["done"]:
                return
            _state["done"] = True
            # [ЗАДАЧА 4] смена сцены эффектом прерывает "ожидание замены"
            store._sprite_full_replace_pending = False
            if hide:
                for tag in _all_hide_tags():
                    renpy.hide(tag)
                store._sprite_slots = {}
                store._sprite_z = 0
            if new_bg is not None:
                _hide_vignette()

                # --- ФИКС БАГА 2 ---
                # На случай, если предыдущий фон был показан кем-то ещё под
                # СВОИМ естественным тегом ("cg ..." -> "cg"), отличным от
                # нашего единого _FX_BG_TAG, — гасим его явно.
                _prev = getattr(store, "_fx_bg_name", None)
                if _prev:
                    _ptag = _prev.split()[0]
                    if _ptag != _FX_BG_TAG:
                        renpy.hide(_ptag, layer="master")
                # Показываем ЛЮБОЙ фон (bg или cg) под одним фиксированным тегом,
                # поэтому новый фон всегда полностью заменяет предыдущий.
                if new_bg == "black" or new_bg == "white":
                    position = color_cover
                elif bg_position == "center":
                    position = bg_center
                elif bg_position == "default":
                    position = bg_default
                elif bg_position == "vignette":
                    _show_vignette()
                    position = bg_vignette
                elif bg_position == "cg_vignette":
                    _show_vignette()
                    position = cg_vignette
                elif bg_position == "fullscreen":
                    position = fullscreen
                elif bg_position == "cover":
                    position = cover

                renpy.hide(_FX_BG_TAG, layer="master")

                renpy.show(
                    new_bg,
                    what=_story_background(new_bg, position),
                    at_list=[],
                    tag=_FX_BG_TAG,
                    layer="master"
                )

                #renpy.show(new_bg, at_list=[position], tag=_FX_BG_TAG, layer="master")
                store._fx_bg_name = new_bg
            if sprites is not None:
                if hide:
                    # Состояние уже очищено выше -> ставим новых персонажей
                    # в очередь БЕЗ собственного with_statement, чтобы их
                    # появление/исчезновение старых попало в переход эффекта.
                    _stage_sprites_instant(sprites, mode, side, center_front)
                else:
                    # Персонажи остаются на экране (тряска и т.п.) — обычный путь.
                    show_sprites(sprites, mode=mode, anim=None, side=side, center_front=center_front)

        # Сцену меняем прямо перед первым «сценовым» эффектом (fade/flash/
        # dissolve), чтобы смена была скрыта переходом. Иначе — перед первым.
        commit_at = 0
        for i, e in enumerate(effects):
            if e in _FX_SCENE:
                commit_at = i
                break

        # 5) Применение эффектов по порядку (у каждого своя длительность)
        if not effects:
            _commit()
            renpy.with_statement(None)
        else:
            for i, e in enumerate(effects):
                if i == commit_at:
                    _commit()
                dur = _dur_for(duration, i, _FX_DEFAULT_DUR.get(e, 0.7))
                if persistent.ps2_art and e in ("hit", "blow") and renpy.showing("bg", layer="master"):
                    # Animate the native scene inside its crop. The matte, frames
                    # and GUI stay in screen coordinates throughout the transition.
                    pixels = strength if strength is not None else (25 if e == "hit" else 30)
                    native = round(pixels * 448.0 / config.screen_height)
                    motion = stage_hit if e == "hit" else stage_blow
                    renpy.show_layer_at([motion(dur, native)], layer="master")
                    try:
                        renpy.with_statement(Pause(dur))
                    finally:
                        renpy.show_layer_at([], layer="master")
                elif e == "flash" and flash_timing is not None:
                    # PS2 white layer: cover, hold while swapping the scene, reveal.
                    cover, hold, reveal = flash_timing
                    renpy.with_statement(Fade(cover, hold, reveal, color="#ffffff"))
                else:
                    renpy.with_statement(_fx_transition(e, dur, strength))
        _commit()

        # 6) Новый трек
        if pending_music is not None:
            play_bgm(pending_music, fadein=music_fadein, restart=restart_music or stop_music)

    # -------------------------------------------------------------------------
    #  ПУБЛИЧНЫЕ ФУНКЦИИ (первый аргумент — фон, без ключа)
    # -------------------------------------------------------------------------
    def _run_fx(effect, bg, duration, kwargs):
        # поддержка и позиционного bg, и старого new_bg=...
        if bg is None:
            bg = kwargs.pop("new_bg", None)
        else:
            kwargs.pop("new_bg", None)
        scene_fx(effect, new_bg=bg, duration=duration, **kwargs)

    def fade_fx(bg=None, duration=1.0, window_hide=True, **kwargs):
        """Обычное затухание в чёрный и проявление нового фона/персонажей."""
        kwargs.setdefault("window_hide", window_hide)
        _run_fx("fade", bg, duration, kwargs)

    def flash_fx(bg=None, duration=2.0, window_hide=True, **kwargs):
        """Мягкая матовая вспышка, полностью перекрывающая изображение."""
        kwargs.setdefault("window_hide", window_hide)
        _run_fx("flash", bg, duration, kwargs)

    def hit_fx(bg=None, duration=0.35, **kwargs):
        """Плавная быстрая тряска (удар)."""
        kwargs.setdefault("sound", "punch")
        _run_fx("hit", bg, duration, kwargs)

    def blow_fx(bg=None, duration=0.7, **kwargs):
        """Резкая случайная тряска (взрыв)."""
        kwargs.setdefault("sound", "blow")
        _run_fx("blow", bg, duration, kwargs)

    def shake_fx(bg=None, duration=0.7, **kwargs):
        """Маленькая тряска """
        kwargs.setdefault("sound", None)
        kwargs.setdefault("strength", 5)
        _run_fx("blow", bg, duration, kwargs)

    def dissolve_fx(bg=None, duration=0.5, **kwargs):
        """Смена с прозрачностью"""
        _run_fx("dissolve", bg, duration, kwargs)
