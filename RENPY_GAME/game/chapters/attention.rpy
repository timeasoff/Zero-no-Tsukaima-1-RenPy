default persistent.completed_routes = set()
default persistent.route_clear_order = ()
default first_game_clear = False

init python:
    def sync_story_rollback():
        # Profile progress survives loading an earlier save. Battle locks still use _rollback.
        config.rollback_enabled = bool(persistent.completed_routes)

    config.interact_callbacks.append(sync_story_rollback)

    def _merge_completed_routes(old, new, current):
        return set(old or ()) | set(new or ()) | set(current or ())

    renpy.register_persistent("completed_routes", _merge_completed_routes)

    def _merge_clear_order(old, new, current):
        return tuple(dict.fromkeys(tuple(current or ()) + tuple(new or ())))

    renpy.register_persistent("route_clear_order", _merge_clear_order)

    def ordered_clears(completed):
        # Legacy profiles have only a set. Keep their previous map order.
        known = [r for r in persistent.route_clear_order if r in completed]
        known.extend(r for r, _, _, _ in journal_routes if r in completed and r not in known)
        return tuple(known)

    def _complete_route(route):
        if _in_replay or route not in (1, 2, 3, 4, 5, 6) or route in persistent.completed_routes:
            return False
        first = not persistent.completed_routes
        persistent.route_clear_order = ordered_clears(persistent.completed_routes) + (route,)
        persistent.completed_routes = persistent.completed_routes | {route}
        renpy.save_persistent()
        return first

    def journal_unlock_message():
        return journal_text(
            "Route map and affection scores unlocked!\n\nDuring the story, select ♥ to see how the heroines feel about you and explore the paths you’ve discovered.\n\nYou can now rewind dialogue, too.",
            "Открыты карта прохождения и счётчик симпатий!\n\nВо время игры нажмите ♥, чтобы посмотреть симпатии героинь и открытые маршруты.\n\nТеперь также можно перематывать диалоги назад.",
            "攻略マップと好感度表示が解放されました！\n\nプレイ中に♥を押すと、ヒロインの好感度やこれまでに進んだルートを確認できます。\n\n会話を巻き戻せるようになりました。")

label game_end:
    $ first_game_clear = _complete_route(zero_route)
    if not first_game_clear:
        return
    jump attention

label attention:

    $ fade_fx("black", new_music="t32")

    journal_thanks_card "{size=+14}Thank you for playing!{/size}"

    if first_game_clear:
        $ renpy.config.skipping = None
        $ unlock_heading, unlock_message = journal_unlock_message().split("\n\n", 1)
        journal_unlock_card "[unlock_message]{fast}"

    if first_game_clear and remark_available:
        journal_invite_card "Want to know how many brain cells it cost me to get this game off the PS2?{#r}"

    menu (screen="journal_ending_choice"):
        "Return to the main menu":
            return

        "How I made the remaster{#r}" if first_game_clear and remark_available:
            call remark from _call_remark
    return
