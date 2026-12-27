#show overlay img with text

# styles presets
default overlay_styles = {
    'black': {
        'title': { 'size': 78, 'color': "#000000", 'outlines': [(2, "#ffffff", 0, 0), (1, "#ffffff", 2, 2)] },
        'subtitle': { 'size': 50, 'color': "#000000", 'outlines': [(1, "#ffffff", 0, 0)] },
        'line': { 'color': "#000000", 'outline_color': "#ffffff", 'thickness': 6, 'width': 1000 }
    },
    'white': {
        'title': { 'size': 55, 'color': "#ffffff", 'outlines': [(2, "#333333", 0, 0), (1, "#333333", 2, 2)] },
        'subtitle': { 'size': 55, 'color': "#ffffff", 'outlines': [(1, "#333333", 0, 0)] },
        'line': { 'color': "#ffffff", 'outline_color': "#333333", 'thickness': 6, 'width': 1000 }
    },
    'beige': {
        'title': { 'size': 78, 'color': "#000000", 'outlines': [(2, "#d9dac6", 0, 0), (1, "#d9dac6", 2, 2)] },
        'subtitle': { 'size': 50, 'color': "#000000", 'outlines': [(1, "#d9dac6", 0, 0)] },
        'line': { 'color': "#000000", 'outline_color': "#d9dac6", 'thickness': 6, 'width': 1000 }
    },
    'orange': {
        'title': { 'size': 78, 'color': "#fe9e5e", 'outlines': [(2, "#542d12", 0, 0), (1, "#542d12", 2, 2)] },
        'subtitle': { 'size': 50, 'color': "#fe9e5e", 'outlines': [(1, "#542d12", 0, 0)] },
        'line': { 'color': "#fd9754", 'outline_color': "#542d12", 'thickness': 6, 'width': 1000 }
    },
}


# overlay screen
screen chapter_title_overlay(title_text, show_subtitle=False, style_dict={}):
    zorder 100
    vbox:
        align (0.5, 0.5)  # Центрируем по X и сдвигаем на 40% по Y
        xfill False        # Запрещаем растягивать vbox на всю ширину экрана
        spacing 20         # Отступы между заголовком, линией и подзаголовком

        # Заголовок
        text title_text:
            xmaximum 1440
            xalign 0.5
            text_align 0.5
            antialias True
            size (min(style_dict['title']['size'], 62) if persistent.ps2_art else style_dict['title']['size'])
            color style_dict['title']['color']
            outlines style_dict['title']['outlines']

        # Линия и подзаголовок
        if show_subtitle:
            $ line_width = style_dict['line']['width']
            $ line_thickness = style_dict['line']['thickness']
            $ glow_color = style_dict['line']['outline_color']

            # Контейнер для линии. Убран yalign 0.5, добавлены фиксированные размеры
            fixed:
                xalign 0.5
                xsize line_width + 14
                ysize line_thickness + 14
                
                # Основная линия
                add Solid(style_dict['line']['color']) xysize (line_width, line_thickness) xalign 0.5 yalign 0.5

            # Подзаголовок
            text "The Familiar of Zero":
                xalign 0.5
                text_align 0.5
                antialias True
                size style_dict['subtitle']['size']
                color style_dict['subtitle']['color']
                outlines style_dict['subtitle']['outlines']


# overlay func
label overlay_screen(scene_name=None, title_text="", show_subtitle=False, text_mode='beige', delay=2.0, isUseBlur=True, sound_path=None, ps2_title=False, ps2_location=False):
    # get Style from presets
    $ current_style = overlay_styles.get(text_mode, overlay_styles['beige'])

    if ps2_location:
        window auto hide None
        $ current_style = overlay_styles["white"]
        hide screen chapter_title_overlay
        if scene_name == "town_square_ruined" and renpy.loadable("images/bg/ps2_1150.webp"):
            scene expression _story_background("images/bg/ps2_1150.webp", fullscreen) as bg with Dissolve(0.5)
        elif renpy.has_image("bg " + scene_name + "_blurred", exact=True):
            scene expression _story_background("bg " + scene_name + "_blurred", fullscreen) as bg with Dissolve(0.5)
        else:
            scene expression Transform(_story_background("bg " + scene_name, fullscreen), blur=8.0) as bg with Dissolve(0.5)
        if scene_name == "town_square_ruined" and renpy.loadable("images/bg/ps2_1141.webp"):
            show expression _story_background("images/bg/ps2_1141.webp", fullscreen) as ps2_card with Dissolve(0.5)
            pause 1.2
            hide ps2_card with Dissolve(0.75)
        elif title_text or scene_name == "town_square_ruined":
            if not title_text:
                $ title_text = "Tristania"
            show screen chapter_title_overlay(title_text=title_text, show_subtitle=False, style_dict=current_style)
            with Dissolve(0.5)
            pause 1.2
            hide screen chapter_title_overlay
            with Dissolve(0.75)
        else:
            # Keep the transition duration for unnamed locations.
            pause 2.45
        scene expression _story_background("bg " + scene_name, fullscreen) as bg with Dissolve(2.0)
        if scene_name == "town_square_ruined":
            # endSkip: stage 61 is repeated for 1000 ms before the audio cue.
            pause 1.0
        return

    if ps2_title:
        window auto hide None
        hide screen chapter_title_overlay
        $ dissolve_fx("white", duration=0.5, window_hide=True, hide=True)
        $ dissolve_fx("overlay", duration=1.0, window_hide=True)
        show screen chapter_title_overlay(title_text=title_text, show_subtitle=False, style_dict=current_style)
        with Dissolve(1.0)
        $ renpy.pause(delay)
        hide screen chapter_title_overlay
        with Dissolve(1.0)
        $ dissolve_fx("white", duration=2.0, window_hide=True)
        return

    # clear old
    hide screen chapter_title_overlay
    pause 0.05

    # show bg
    if scene_name is None:
        scene black with dissolve
        $ show_subtitle = False ## no need
    elif isUseBlur is True:
        scene expression _story_background("bg " + scene_name + "_blurred", fullscreen) as bg with dissolve
    else:
        scene expression _story_background("bg " + scene_name, fullscreen) as bg with dissolve
    pause 0.2

    # show title
    show screen chapter_title_overlay(
        title_text=title_text,
        show_subtitle=show_subtitle,
        style_dict=current_style
    )
    with dissolve

    if sound_path is not None:
        voice sound_path
    
    # pause
    $ renpy.pause(delay, hard=True)
    if sound_path is not None:
        # Prologue: delay covers the recording even when muted. PS2 then waits 500 ms.
        while renpy.music.is_playing("voice") and not renpy.is_skipping():
            voice sustain
            $ renpy.pause(0.05, hard=True, checkpoint=False)
        $ renpy.pause(0.5, hard=True, checkpoint=False)

    # hide title
    hide screen chapter_title_overlay
    with dissolve
    pause 0.2

    # return original scene
    if scene_name is not None and isUseBlur is True:
        scene expression _story_background("bg " + scene_name, fullscreen) as bg with dissolve
        pause 0.2
    return
