# ВРЕМЕННЫЙ диагностический файл (удалить после разбора)
# Проверяет, реально ли запускается переход dissolve в show_sprites.

init python:
    _probe_log = []

    def _probe_cb():
        try:
            itf = renpy.game.interface
            trans = list(itf.ongoing_transition.keys())
            from_time = bool(itf.transition_from)
            types = [type(t).__name__ for t in itf.ongoing_transition.values()]
        except Exception as e:  # noqa
            types, trans, from_time = [repr(e)], [], False
        _probe_log.append({
            "layers": trans,
            "types": types,
            "from": from_time,
            "skipping": renpy.config.skipping,
            "pref": renpy.game.preferences.transitions,
        })

    config.interact_callbacks.append(_probe_cb)

    def _probe_dump(name):
        import io, json, os
        p = os.path.join(config.basedir, "..", ".tmp", "probe_%s.json" % name)
        with io.open(p, "w", encoding="utf-8") as f:
            f.write(json.dumps(_probe_log, ensure_ascii=False, indent=1))
        del _probe_log[:]

label _probe_isolated:
    scene black
    pause 0.3
    $ show_sprites("soldier 1 angry", mode="tall", anim="dissolve")
    pause 0.6
    $ _probe_dump("isolated")
    return

label _probe_ch0:
    jump ch0

testsuite _tmp_dissolve_probe:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language(None)
        $ _probe_log[:] = []

    teardown:
        exit

    testcase isolated:
        description "show_sprites(anim=dissolve) в чистом окружении"
        run Jump("_probe_isolated")
        pause 1.2
        $ _probe_dump("isolated_test")

    testcase in_ch0:
        description "show_sprites(anim=dissolve) внутри ch0"
        run Jump("ch0")
        pause 3.0
        $ _probe_dump("ch0_test")
