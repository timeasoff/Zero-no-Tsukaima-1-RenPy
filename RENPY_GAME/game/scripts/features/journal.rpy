# Route IDs follow checkRoute. Chapter IDs are the actual chN entry labels.
# Set True locally to preview the journal from the first line (including touch).
define journal_debug = False
default journal_preview = False
default journal_last_chapter = None
default journal_changes = {}
default journal_test_routes = None
default persistent.journal_alerts = True
default persistent.journal_sound = True

init python:
    # Display order follows chapter entry points. The first field is the PS2 clear flag.
    journal_routes = (
        (5, "henrietta", 6, 9), (6, "haruna", 10, 12), (2, "kirche", 13, 16),
        (1, "louise", 17, 20), (4, "siesta", 21, 24), (3, "tabitha", 25, 28))

    def journal_visible():
        return tuple(k for _, k, _, _ in journal_routes if is_character_known(k) or get_sympathy(k))

    journal_faces = dict(louise="l", haruna="ha", henrietta="h",
                         siesta="si", tabitha="t", kirche="k")

    def journal_text(en, ru, ja):
        return {"russian": ru, "japanese": ja}.get(_preferences.language, en)

    def journal_completed():
        return persistent.completed_routes if journal_test_routes is None else journal_test_routes

    def journal_unlocked():
        preview = journal_debug or (config.developer and journal_preview)
        return (preview or bool(journal_completed())) and not main_menu and not _in_replay

    def journal_track(label, abnormal):
        if label.startswith("ch") and label[2:].isdigit():
            store.journal_last_chapter = int(label[2:])
        elif label in ("start", "attention", "game_end"):
            store.journal_last_chapter = None

    config.label_callbacks.append(journal_track)
    # Keep the journal available even when a scene suppresses dialogue overlays.
    config.always_shown_screens.append("journal_access")

    def journal_chapter():
        # Old saves have no callback history. Extra scenes retain the parent chapter.
        path = renpy.get_filename_line()[0].replace(chr(92), "/")
        if "/chapters/" in path:
            part = path.split("/chapters/")[-1].split("/")[0]
            if part.isdigit():
                return int(part)
            if part != "extra":
                return None
        return journal_last_chapter

    # Reuse the exact translation keys from the chapter title cards.
    journal_titles = (None,
        "Chapter One: \"Louise of Zero\"",
        "Chapter Two: 'The Black-Haired Visitor'",
        "Chapter Three: 'A Woman's Battle'",
        "Chapter Four: 'Crisis in Tristania'",
        "Chapter Five: 'True Feelings'",
        "Chapter Six: 'Princess Who Left a Home'{#ch6_title}",
        "Chapter Seven: 'The Disappointed Princess'{#ch7_title}",
        "Chapter Eight: 'The Determined Princess'{#ch8_title}",
        "Chapter Nine: 'The Enchanting Princess'{#ch9_title}",
        "Chapter Ten: 'The Sudden Scout'{#ch10_title}",
        "Chapter Eleven: 'Haruna's Decision'{#ch11_title}",
        "Chapter Twelve: 'Another Haruna'{#ch12_title}",
        "Chapter Thirteen: 'Flame Premonition'{#ch13_title}",
        "Chapter Fourteen: 'My Older Brother'{#ch14_title}",
        "Chapter Fifteen: 'Magic Potion'{#ch15_title}",
        "Chapter Sixteen: 'Master of a Slight Fever'{#ch16_title}",
        "Chapter Seventeen: 'The Queen's Decision'{#ch17_title}",
        "Chapter Eighteen: 'Noble's Pride'{#ch18_title}",
        "Chapter Nineteen: 'The Little Devil and Spring Breeze Concerto'{#ch19_title}",
        "Chapter Twenty: 'Punishment of the Little Devil'{#ch20_title}",
        "Chapter Twenty-One: 'Saito's Maid'{#ch21_title}",
        "Chapter Twenty-Two: 'Iron Man of Cooking'{#ch22_title}",
        "Chapter Twenty-Three: 'Silent Support'{#ch23_title}",
        "Chapter Twenty-Four: 'Uniform's Appeal'{#ch24_title}",
        "Chapter Twenty-Five: 'Secret of the Letter'{#ch25_title}",
        "Chapter Twenty-Six: 'Tabitha's Secret'{#ch26_title}",
        "Chapter Twenty-Seven: 'Haruna's Secret'{#ch27_title}",
        "Chapter Twenty-Eight: 'Night's Secret'{#ch28_title}",
    )

    def journal_title(n):
        if not n:
            return journal_text("Prologue", "Пролог", "序章")
        title = __(journal_titles[n]).split("{#")[0]
        for left, right in (("«", "»"), ("「", "」")):
            if left in title:
                return title.split(left, 1)[1].split(right, 1)[0]
        return title.partition(": ")[2].strip("\"'")

    def journal_progress(current):
        # A later chapter implies its linear predecessors, including for old saves.
        completed = journal_completed()
        seen = {n for n in range(29) if renpy.seen_label("ch%d" % n)}
        if current is not None:
            seen.add(current)
        order = ordered_clears(completed)
        rows = []
        for route, key, first, last in sorted(journal_routes, key=lambda row: order.index(row[0]) if row[0] in order else len(order)):
            cleared = route in completed
            reached = last if cleared else max((n for n in seen if first <= n <= last), default=None)
            if reached is not None:
                rows.append((key, first, reached, cleared))
        return (5 if rows else max(seen | {0})), rows

    def journal_score(n):
        return ("%+d" % n) if n else "0"

    # Provisional PS2 cues. SCENE_0003 Like selects by sign, IDs default to zero.
    renpy.music.register_channel("journal_fx", mixer="sfx", loop=False, stop_on_mute=True)

    def journal_notify(key, delta, up_sound, down_sound):
        if not persistent.journal_alerts or renpy.is_skipping():
            return
        old = renpy.get_screen("journal_notice")
        changes = dict(journal_changes) if old else {}
        changes[key] = changes.get(key, 0) + delta
        if not changes[key]:
            del changes[key]
        store.journal_changes = changes
        renpy.hide_screen("journal_notice")
        if changes:
            cue = up_sound if delta > 0 else down_sound
            renpy.show_screen("journal_notice", changes=changes, cue=cue)

    class JournalDisc(renpy.Displayable):
        def __init__(self, side):
            super().__init__()
            self.side = side

        def render(self, width, height, st, at):
            r = renpy.Render(self.side, self.side)
            radius = self.side // 2
            r.canvas().circle("#ffffff", (radius, radius), radius)
            return r

    class JournalHighlight(renpy.Displayable):
        def render(self, width, height, st, at):
            w, h, radius = width, 90, 24
            result = renpy.Render(w, h)
            canvas = result.canvas()
            color = "#f7e8c6"
            canvas.rect(color, (radius, 0, w-2*radius, h))
            canvas.rect(color, (0, radius, w, h-2*radius))
            for x in (radius, w-radius):
                for y in (radius, h-radius):
                    canvas.circle(color, (x, y), radius)
            return result

    class JournalInset(renpy.Displayable):
        """Quarter-circle cutouts matching the parchment frame."""
        def __init__(self, w, h, radius=28):
            super().__init__()
            self.w, self.h, self.radius = w, h, radius

        def render(self, width, height, st, at):
            import math
            w, h = self.w, self.h
            r = renpy.Render(w, h)
            arc = [(round(self.radius * math.cos(i*math.pi/48)),
                    round(self.radius * math.sin(i*math.pi/48))) for i in range(25)]
            corners = ([(w-x,y) for x,y in arc] + [(w-y,h-x) for x,y in arc]
                       + [(x,h-y) for x,y in arc] + [(y,x) for x,y in arc])
            r.canvas().polygon("#ffffff", corners)
            return r

    class JournalCard(renpy.Displayable):
        def __init__(self, w, h, fill="#fff9eb", edge=brass, **kwargs):
            super().__init__(**kwargs)
            self.w, self.h, self.fill, self.edge = w, h, fill, edge

        def render(self, width, height, st, at):
            w, h = self.w, self.h
            r = renpy.Render(w, h)
            c = r.canvas()
            for d, color in ((0, walnut), (2, self.edge), (4, self.fill)):
                b = min(13, h//4)
                c.polygon(color, [(b,d),(w-b,d),(w-d,b),(w-d,h-b),
                    (w-b,h-d),(b,h-d),(d,h-b),(d,b)])
            return r

style journal_text is default:
    font gui.interface_text_font
    color ink
    size 30
    yalign 0.5
    outlines []

style journal_button is button:
    padding (0, 0)
    background None
    hover_background None

style journal_button_text is journal_text:
    align (0.5, 0.5)
    color ink
    hover_color "#ffffff"
    selected_color "#ffffff"
    size 28

transform journal_enter:
    alpha 0.0 xoffset 24
    easeout 0.18 alpha 1.0 xoffset 0

screen journal_face(k, side):
    $ path = sympathy_characters[k]["icon"]
    if renpy.loadable(path):
        add path xysize (side, side) yalign 0.5
    else:
        # Temporary portrait crop for missing icons.
        $ top = dict(louise=205, henrietta=118, siesta=135, tabitha=170, haruna=150).get(k, 150)
        $ face = Transform("gui/system/portraits/choises/" + journal_faces[k] + "_full.webp", crop=(16, top, 320, 320), xysize=(side-4, side-4))
        fixed:
            xysize (side, side) yalign 0.5
            add AlphaMask(Solid(brass, xysize=(side, side)), JournalDisc(side))
            add AlphaMask(face, JournalDisc(side-4)) pos (2, 2)

screen journal_action(caption, command, w, h=68, active=False):
    textbutton caption:
        style "journal_button"
        xysize (w, h)
        text_size (40 if renpy.variant("touch") else 28)
        background menu_button_idle
        hover_background menu_button_hover
        selected_background menu_button_selected
        selected_hover_background menu_button_selected_hover
        selected active
        action command

screen journal_access():
    zorder 175
    if config.developer and not main_menu and not renpy.context()._menu and not renpy.get_screen("journal_panel"):
        key "shift_K_j" action ToggleVariable("journal_preview")
    # A hidden dialogue window still allows navigation. Explicit HideInterface
    # and combat use their own input context.
    $ story_ui = not main_menu and not _windows_hidden and not renpy.context()._menu and not renpy.get_screen("journal_panel") and not getattr(store, "fight", None)
    if story_ui and renpy.variant("touch") and (journal_chapter() is not None or renpy.get_screen("say")):
        use touch_story_controls
    if story_ui and journal_unlocked() and journal_chapter() is not None:
        if renpy.variant("touch"):
            button:
                style "touch_dialogue_icon_button"
                pos (28, 300)
                action Show("journal_panel")
                alt journal_text("Affection", "Симпатии", "好感度")
                text "♥" style "journal_text" size 60 align (0.5, 0.5) color "#793027"
        else:
            fixed:
                xysize (100, 76)
                pos (1796, 22)
                use journal_action("♥", Show("journal_panel"), 100, 76)

transform journal_popup:
    alpha 0.0 yoffset -20
    easeout 0.18 alpha 1.0 yoffset 0
    pause 2.62
    easein 0.38 alpha 0.0 yoffset -20

screen journal_notice(changes, cue):
    zorder 174
    if persistent.journal_sound and cue and renpy.loadable(cue):
        on "show" action Play("journal_fx", cue)
    timer 3.2 action Hide("journal_notice")
    if journal_unlocked() and not renpy.context()._menu and not renpy.get_screen("journal_panel"):
        $ phone = renpy.variant("touch")
        $ paired = "louise" in changes and "tundele" in changes
        $ entries = [(key, value) for key, value in changes.items() if key != "tundele"] if paired else list(changes.items())
        $ card_w = 24 + 184 * len(entries) + (56 if paired else 0)
        fixed at journal_popup:
            xalign (0.5 if phone else 1.0) xoffset (0 if phone else -24) ypos (28 if phone else 112)
            xysize (int(card_w * 1.28) if phone else card_w, 118 if phone else 92)
            fixed:
                xysize (card_w, 92)
                at Transform(zoom=1.28 if phone else 1.0)
                add menu_button_idle xysize (card_w, 92)
                hbox:
                    xpos 12
                    for i, (k, delta) in enumerate(entries):
                        use journal_change(i, k, delta, changes["tundele"] if paired and k == "louise" else None)

screen journal_change(i, k, delta, mood):
    fixed:
        xysize (240 if mood else 184, 92)
        if i:
            add Solid("#ba976c") ypos 16 xysize (2, 60)
        fixed:
            xpos 17 yalign 0.5 xysize (68, 68)
            use journal_face("louise" if k == "tundele" else k, 68)
        if k == "tundele" or mood:
            $ shift = mood or delta
            $ pole = journal_text("Tsun", "Цун", "ツン") if shift < 0 else journal_text("Dere", "Дэре", "デレ")
            $ tint = "#235ba0" if shift < 0 else "#b34251"
            vbox:
                xcenter (160 if mood else 131) yalign 0.5
                if mood:
                    text journal_score(delta) style "journal_text" size 28 xalign 0.5 bold True color ("#155431" if delta > 0 else "#922332")
                    text (pole + " " + str(abs(shift))) style "journal_text" size 23 xalign 0.5 bold True color tint
                else:
                    text pole style "journal_text" size 23 xalign 0.5 bold True color tint
                    text str(abs(delta)) style "journal_text" size 26 xalign 0.5 bold True color tint
        else:
            text journal_score(delta) style "journal_text" xpos 99 bold True color ("#155431" if delta > 0 else "#922332")

screen journal_empty():
    if not journal_visible():
        text journal_text("No changes yet", "Пока нет изменений", "まだ変化はありません") style "journal_text" align (0.5, 0.5) color walnut

screen journal_scores():
    fixed:
        xysize (508, 738)
        add parchment_frame xysize (508, 738)
        add AlphaMask(menu_paper, JournalInset(472, 555)) pos (18, 83) xysize (472, 555)
        text journal_text("Affection", "Симпатии", "好感度") style "journal_text" color title_ink size 36 anchor (0.5, 0.5) pos (254, 40)
        use journal_empty
        for i, k in enumerate(journal_visible()):
            $ score = get_sympathy(k)
            fixed:
                ypos 100 + 87*i
                xysize (508, 86)
                hbox:
                    xpos 52 yalign 0.5 spacing 18
                    use journal_face(k, 70)
                    text __(sympathy_characters[k]["name"]) style "journal_text" size 32
                text journal_score(score) style "journal_text" xalign 1.0 xoffset -52 bold True color ("#ad354b" if score < 0 else ink)
                if i + 1 < len(journal_visible()):
                    add Solid("#ba976c") pos (52, 86) xysize (404, 1)
        if "louise" in journal_visible():
            text journal_text("Louise", "Луиза", "ルイズ") style "journal_text" anchor (0.5, 0.5) pos (254, 660) size 21 color walnut
            text journal_text("Tsun", "Цун", "ツン") style "journal_text" anchor (0.5, 0.5) pos (74, 683) size 24
            text journal_text("Dere", "Дэрэ", "デレ") style "journal_text" anchor (0.5, 0.5) pos (432, 683) size 24
            add Solid("#235ba0") pos (120, 680) xysize (134, 6)
            add Solid("#b34251") pos (254, 680) xysize (134, 6)
            add JournalCard(22, 26, "#fff1bd") anchor (0.5, 0.5) pos (120 + int(268*zero_tundele/255), 683)

screen journal_alert_controls(w, h):
    $ on = journal_text("On", "Вкл.", "オン")
    $ off = journal_text("Off", "Выкл.", "オフ")
    $ alerts = journal_text("Alerts", "Уведомления", "通知")
    $ sound = journal_text("Sound", "Звук", "音")
    $ left = int(w * 0.59)
    hbox:
        spacing 8
        use journal_action(alerts + " · " + (on if persistent.journal_alerts else off), ToggleField(persistent, "journal_alerts"), left, h)
        use journal_action(sound + " · " + (on if persistent.journal_sound else off), ToggleField(persistent, "journal_sound"), w-left-8, h)

screen journal_panel():
    modal True
    zorder 190
    default expanded = False
    key "game_menu" action NullAction()
    add Solid("#27190fcc" if expanded else "#27190f4d")
    if renpy.variant("touch"):
        use journal_phone(expanded)
    else:
        if expanded:
            use journal_map
        fixed at journal_enter:
            pos (1350, 61)
            xysize (508, 960)
            use journal_scores
            fixed:
                ypos 751 xysize (508, 64)
                use journal_alert_controls(508, 64)
            fixed:
                ypos 826 xysize (508, 64)
                use journal_action(journal_text("Back", "Назад", "戻る") if expanded else journal_text("Route map", "Карта прохождения", "攻略マップ"), SetScreenVariable("expanded", not expanded), 508, 64)
            fixed:
                ypos 901 xysize (508, 60)
                use journal_action(journal_text("Close", "Закрыть", "閉じる"), Hide("journal_panel"), 508, 60)

screen journal_phone(expanded):
    $ title = journal_text("Affection", "Симпатии", "好感度")
    $ route_title = journal_text("Route map", "Карта прохождения", "攻略マップ")
    add Solid("#2e1e14e6")
    if expanded:
        use journal_map(origin=(40, 160), phone=True)
    else:
        fixed at journal_enter:
            pos (120, 166) xysize (1680, 854)
            add parchment_frame xysize (1680, 854)
            add AlphaMask(menu_paper, JournalInset(1624, 588)) pos (28, 60) xysize (1624, 588)
            use journal_empty
            for i, k in enumerate(journal_visible()):
                $ score = get_sympathy(k)
                fixed:
                    pos (80 + (i//3)*810, 78 + (i%3)*184) xysize (710, 184)
                    hbox:
                        yalign 0.5 spacing 32
                        use journal_face(k, 144)
                        text __(sympathy_characters[k]["name"]) style "journal_text" size 48
                    text journal_score(score) style "journal_text" size 52 bold True xalign 1.0 color ("#ad354b" if score < 0 else ink)
                    if i % 3 != 2 and i + 1 < len(journal_visible()):
                        add Solid("#ba976c") ypos 183 xysize (710, 2)
            if "louise" in journal_visible():
                text __(sympathy_characters["louise"]["name"]) style "journal_text" size 34 xcenter 412 ycenter 690
                text journal_text("Tsun", "Цун", "ツン") style "journal_text" size 38 xcenter 114 ycenter 770
                text journal_text("Dere", "Дэрэ", "デレ") style "journal_text" size 38 xcenter 706 ycenter 770
                add Solid("#235ba0") pos (200, 765) xysize (212, 10)
                add Solid("#b34251") pos (412, 765) xysize (212, 10)
                add JournalCard(34, 42, "#fff1bd") anchor (0.5, 0.5) pos (200 + int(424*zero_tundele/255), 770)
            fixed:
                pos (878, 680) xysize (740, 124)
                use journal_alert_controls(740, 124)
    hbox:
        pos (120, 26) spacing 30
        use journal_action(title, SetScreenVariable("expanded", False), 540, 116, not expanded)
        use journal_action(route_title, SetScreenVariable("expanded", True), 690, 116, expanded)
        use journal_action(journal_text("Close", "Закрыть", "閉じる"), Hide("journal_panel"), 390, 116)

define journal_thanks_card = Character(None, screen="journal_unlock_notice", statement_name="say-centered")
define journal_unlock_card = Character("unlock_heading", dynamic=True, screen="journal_unlock_notice", statement_name="say-centered")

define journal_invite_card = Character(None, screen="journal_unlock_notice", show_invite=True, statement_name="say-centered")

screen journal_ending_paper(w, h, heading=None, footer=84):
    $ top = 108 if heading else 72
    add parchment_frame xysize (w, h)
    add AlphaMask(menu_paper, JournalInset(w-48, h-top-footer)) pos (24, top) xysize (w-48, h-top-footer)
    if heading:
        text heading style "journal_text" size 42 color title_ink xcenter (w//2) ycenter 57
    else:
        for x in (w//2-202, w//2+26):
            add Solid(title_ink) pos (x, 39) xysize (176, 2)
        add Transform(Solid(title_ink, xysize=(16, 16)), rotate=45) xcenter (w//2) ycenter 40

screen journal_unlock_notice(who, what, invite=False):
    $ w, h, top = (1260, 422, 108) if who else ((1160, 400, 72) if invite else (960, 354, 72))
    fixed:
        align (0.5, 0.5)
        xysize (w, h)
        use journal_ending_paper(w, h, who)
        text what id "what" style "journal_text" size (40 if who or invite else 50) xmaximum (w-180) layout "subtitle" text_align 0.5 line_spacing 6 xcenter (w//2) ycenter ((top+h-84)//2)
        text journal_text("Continue", "Продолжить", "次へ") style "journal_text" size 30 color title_ink xcenter (w//2) ycenter (h-46)

screen journal_ending_choice(items):
    $ h = 228 + 120 * len(items)
    fixed:
        align (0.5, 0.5)
        xysize (1160, h)
        use journal_ending_paper(1160, h, journal_text("What next?", "Что дальше?", "次はどうしますか？"), footer=56)
        vbox:
            xcenter 580 ycenter (h//2+26) spacing 16
            for item in items:
                textbutton item.caption:
                    style "journal_button"
                    xysize (940, 104)
                    text_size 40
                    background menu_button_idle
                    hover_background menu_button_hover
                    action item.action

screen journal_node(n, current, node_w):
    $ active = n == current
    $ caption = journal_title(n)
    add JournalCard(node_w, 86, "#ffe4a0" if active else walnut, "#cc9130" if active else "#cbb790")
    $ title_size = 16 if len(caption) > 32 else (18 if len(caption) > 19 else 20)
    if node_w > 182:
        $ title_size = 19 if len(caption) > 32 else title_size + 6
    text caption style "journal_text" size title_size line_spacing -2 color (ink if active else "#fff6df") xmaximum (node_w-14) text_align 0.5 layout "subtitle" align (0.5, 0.5)

screen journal_map(origin=(62, 61), phone=False):
    $ current = journal_chapter()
    $ common, rows = journal_progress(current)
    $ w = 1840 if phone else min(1258, max(700, 366 + 202 * common))
    $ node_w, step, branch, start = (268, 294, 432, 456) if phone else (182, 195, 306, 326)
    $ center = 50 + node_w//2
    $ shift = 70 if phone else 0
    $ h = 892 if phone else 343 if not rows else 462 + 100 * (len(rows)-1)
    fixed:
        pos (origin if phone else (origin[0] + (1258-w)//2, origin[1] + (961-h)//2))
        xysize (w, h)
        add parchment_frame xysize (w, h)
        $ paper_top = 82 if phone else 96
        add AlphaMask(menu_paper, JournalInset(w-48, h-paper_top-74)) pos (24, paper_top) xysize (w-48, h-paper_top-74)
        if not phone:
            text journal_text("Route map", "Карта прохождения", "攻略マップ") style "journal_text" size 38 color title_ink xcenter (w//2) ycenter 53
        text journal_text("Chapters", "Главы", "章") style "journal_text" xpos (84 if phone else 50) ycenter (46 if phone else 146)
        text (journal_text("Endings unlocked", "Открыто концовок", "クリア済み") + "  %d" % len(journal_completed())) style "journal_text" size (32 if phone else 26) color walnut xalign 1.0 xoffset (-84 if phone else -48) ycenter (46 if phone else 146)
        if common:
            add Solid(brass) pos (center, 212-shift) xysize (step*common, 4)
        for n in range(common+1):
            fixed:
                pos (50 + step*n, 171-shift) xysize (node_w, 86)
                use journal_node(n, current, node_w)
        if rows:
            add Solid(brass) pos (center+5*step-2, 257-shift) xysize (4, 11)
            add Solid(brass) pos (48+branch, 264-shift) xysize (center+5*step+2-48-branch, 4)
            add Solid(brass) pos (48+branch, 264-shift) xysize (4, 61 + 100*(len(rows)-1))
        elif common < 5:
            text "·  ·  ·" style "journal_text" xpos (68 + node_w + step*common) ycenter (214-shift) color brass
        for idx, (k, first, reached, cleared) in enumerate(rows):
            fixed:
                pos (48, 278-shift + idx*100) xysize (w-96, 90)
                if current is not None and first <= current <= reached:
                    add JournalHighlight()
                    add Solid(brass) xpos branch xysize (4, 45 if idx == len(rows)-1 else 90)
                fixed:
                    pos (12, 9) xysize (72, 72)
                    use journal_face(k, 72)
                text __(sympathy_characters[k]["name"]) style "journal_text" xpos 110 size (38 if phone else 30)
                add Solid(brass) pos (branch, 43) xysize (start-branch+node_w//2 + (reached-first)*step, 4)
                for n in range(first, reached+1):
                    fixed:
                        pos (start + (n-first)*step, 2) xysize (node_w, 86)
                        use journal_node(n, current, node_w)
                if cleared:
                    text "✓" style "journal_text" xpos (start + node_w + 12 + (reached-first)*step) color "#185936" size 38
        add Solid("#ba976c") pos (48, h-74) xysize (w-96, 2)
        $ legend = journal_text("Gold · current chapter", "Золотой цвет — текущая глава", "金色 · 現在の章")
        if journal_completed():
            $ legend += journal_text("       ✓ · ending reached", "       ✓ · концовка открыта", "       ✓ · クリア済み")
        text legend style "journal_text" size (30 if phone else 25) anchor (0.5, 0.5) pos (w//2, h-48)
