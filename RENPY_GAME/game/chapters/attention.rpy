default persistent.completed_routes = set()

init python:
    def _merge_completed_routes(old, new, current):
        return set(old or ()) | set(new or ()) | set(current or ())

    renpy.register_persistent("completed_routes", _merge_completed_routes)

    def _complete_route(route):
        if _in_replay or route not in (1, 2, 3, 4, 5, 6):
            return
        if route not in persistent.completed_routes:
            persistent.completed_routes = persistent.completed_routes | {route}
            renpy.save_persistent()

label game_end:
    $ _complete_route(zero_route)
    # Единственная точка входа в финальный экран: все руты сходятся сюда.
    jump attention

label attention:

    $ fade_fx("black", new_music="t32")

    remark_card "{size=+14}Thank you for playing!{/size}"

    if remark_available:
        remark_card "Want to know how many brain cells it cost me to get this game off the PS2?{#r}"

    menu:
        "Return to the main menu":
            return

        "How I made the remaster{#r}" if remark_available:
            call remark from _call_remark
    return
