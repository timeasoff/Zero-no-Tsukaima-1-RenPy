# Story artwork only. The GUI, text and movies retain the project resolution.
default persistent.ps2_art = False

transform ps2_choice_stage:
    crop (0, 0, 640, 448)
    mesh True
    nearest True
    zoom (config.screen_height / 448.0)

init 900 python:
    import json
    with renpy.file("ps2_images.json") as _art_file:
        _art_index = json.load(_art_file)

    def _art_switch(original, upscale):
        return ConditionSwitch("persistent.ps2_art", original, "True", upscale,
                               predict_all=False)

    def _original_bg(name):
        key = name.rsplit("/", 1)[-1].removesuffix(".webp")
        if key.startswith(("bg ", "cg ")):
            key = key.split(" ", 1)[1]
        pair = _art_index.get(key)
        if not pair:
            return Transform(name, xysize=(640, 448))
        return Transform("images/" + (pair[1] or pair[0]), xysize=(640, 448), nearest=True)

    def _story_background(name, position):
        return _art_switch(Fixed(_original_bg(name), xysize=(640, 448)), Fixed(At(name, position)))

    def _ps2_frame(child):
        # Compose sprites and scenery together before scaling. Crop moving
        # sprites at the edge of the PS2 stage, never at the edge of the GUI.
        stage = Fixed(Solid("#000"), child, xysize=(640, 448))
        frame = Transform(stage, crop=(0, 0, 640, 448), mesh=True, nearest=True,
                          zoom=config.screen_height / 448.0, align=(0.5, 0.5))
        margin = round((config.screen_width - 640 * config.screen_height / 448.0) / 2)
        # border.png has 29 transparent pixels on its inner side. Cover those
        # and overlap the scene slightly to avoid a seam at fractional scales.
        edge = margin + round(29 * 0.85) + 4
        left = Transform("border", zoom=0.85, xpos=edge, xanchor=1.0, yalign=0.5)
        right = Transform("border", zoom=0.85, xzoom=-1.0, xpos=config.screen_width-edge,
                          xanchor=0.0, yalign=0.5)
        return Fixed(Solid("#000"), frame, left, right)

    def _story_layer(child):
        if persistent.ps2_art and not main_menu and renpy.showing("bg", layer="master"):
            return _ps2_frame(child)
        return child

    config.layer_transforms.setdefault("master", []).append(_story_layer)

    def _register_story_sprites():
        for name, (up, raw) in _art_index.items():
            if not up.startswith(("chara/", "original/chara/")):
                continue
            # Retain the same ATL slot footprint for slides and swaps. The
            # inner image cancels the normal ATL zoom so PS2 pixels stay 1:1.
            art = "images/" + raw
            scale = 1.0 / CHARA_GEOM[("normal", "center")][0]
            tall = name.startswith(("mage", "knight", "soldier"))
            sprite = Transform(art, zoom=scale, nearest=True, align=(0.5, 1.0))
            slot = Fixed(sprite, xysize=(784 if tall else 514, round(448 * scale)))
            # Source-only expressions use the same height as the other 3x sprites.
            upscale = Transform(art, zoom=3.0) if up == raw else "images/" + up
            renpy.image(name, _art_switch(slot, upscale))

    _register_story_sprites()
