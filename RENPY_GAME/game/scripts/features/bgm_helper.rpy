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
    def play_bgm(track, fadein=0.0):
        """Воспроизвести BGM; если трек уже играет -- не перезапускать его."""
        filename = getattr(store.audio, track, track) if isinstance(track, str) else track
        renpy.music.play(filename, channel="music", fadein=fadein, if_changed=True)
