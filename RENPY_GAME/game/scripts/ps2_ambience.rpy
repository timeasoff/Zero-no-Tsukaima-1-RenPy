init -5 python:
    renpy.music.register_channel("se1", mixer="sfx", loop=True, stop_on_mute=True)

    def ps2_ambience(filename):
        # Scene entry and RESET may reassert a loop already playing.
        renpy.music.play(filename, channel="se1", loop=True, if_changed=True, fadeout=0.0)

    def ps2_wait_se0():
        # waitSEStop(null, true) only waits for the one-shot channel.
        if renpy.is_skipping():
            return
        renpy.music.pump()
        # get_duration() can still describe the previous clip after a switch.
        store._window_hide(None, auto=True)
        while renpy.music.is_playing("sound") and not renpy.is_skipping():
            if renpy.pause(0.05, hard=False, checkpoint=False):
                break
