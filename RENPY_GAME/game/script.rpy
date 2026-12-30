transform ps2_film_fade(duration):
    alpha 0.0
    ease 0.65 alpha 1.0
    pause (duration - 1.85)
    ease 1.2 alpha 0.0

screen ps2_film_frame(duration):
    # Both original encodes use 640x448, SAR 597:640 (4:3 display).
    zorder 200
    $ film_width = round(config.screen_height * 4 / 3)
    $ edge = (config.screen_width - film_width) // 2 + round(29 * 0.85)
    add Solid("#000")
    fixed:
        at ps2_film_fade(duration)
        add Movie(channel="movie", size=(640, 448)) xysize (film_width, config.screen_height) align (0.5, 0.5)
        add "border" zoom 0.85 xpos edge xanchor 1.0 yalign 0.5
        add "border" zoom 0.85 xzoom -1.0 xpos (config.screen_width - edge) xanchor 0.0 yalign 0.5

init python:
    def play_ps2_film(filename, track, start, end):
        if renpy.is_skipping():
            return
        renpy.music.stop(channel="voice", fadeout=0)
        renpy.show_screen("ps2_film_frame", duration=end - start)
        try:
            renpy.music.play(track, channel="music", loop=False, fadeout=0, fadein=1.0)
            clip = "<from %.3f to %.3f>%s" % (start, end, filename)
            renpy.movie_cutscene(clip, stop_music=False)
        finally:
            renpy.music.stop(channel="music", fadeout=0)
            renpy.hide_screen("ps2_film_frame")

label intro:
    $ play_ps2_film("video/ZERO.webm", audio.t1, 1.0, 91.535)
    return

label ps2_movie_1:
    window auto hide None
    $ play_ps2_film("video/ZEROED.webm", audio.t32, 0.0, 129.5)
    return

label splashscreen:
    scene black
    pause (0.5)
    scene disclaimer with fade
    pause(2)
    scene black with fade
    call intro from _call_intro
    return       


label start:
    jump ch0
    jump game_end
    return
