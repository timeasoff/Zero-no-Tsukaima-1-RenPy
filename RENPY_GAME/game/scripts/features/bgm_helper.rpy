# bgm_helper.rpy -- BGM без перезапуска уже играющего трека.
#
# Канон PS2: `[BGM bgm play=+N]` в начале scene не обрывает тот же трек,
# который уже звучит. Оператор Ren'Py `play music` перезапускает трек с начала
# даже при повторе -- из-за этого музыка дёргалась после каждого выбора сцены
# (например, 163 вызова t29 в sp90.rpy и 153 вызова t3 в sp91.rpy).
#
# Хелпер использует renpy.music.play(..., if_changed=True): трек меняется
# только если он реально отличается от текущего; при повторе музыка продолжает играть.
init python:
    def _bgm_filename(track):
        return getattr(store.audio, track, track) if isinstance(track, str) else track

    def _prepare_bgm(track, stop, restart, fadeout):
        """Return the track to start after the transition, or None to keep silence/playback."""
        if track is None and not stop:
            return None
        current = renpy.music.get_playing(channel="music")
        if track is not None and not (stop or restart) and current == _bgm_filename(track):
            return None
        if stop or (track is not None and current is not None):
            renpy.music.stop(channel="music", fadeout=fadeout)
        return track

    def play_bgm(track, fadein=0.0, restart=False):
        """Воспроизвести BGM; если трек уже играет -- не перезапускать его."""
        renpy.music.play(_bgm_filename(track), channel="music", fadein=fadein, if_changed=not restart)
