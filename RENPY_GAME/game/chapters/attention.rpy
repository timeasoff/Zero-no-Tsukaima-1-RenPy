label game_end:
    # Единственная точка входа в финальный экран: все руты сходятся сюда.
    jump attention

label attention:

    $ fade_fx("black", new_music="t32")

    centered "{size=+14}Thank you for playing!{/size}"

    menu:
        "Return to the main menu":
            return

        "An interactive story about the remaster ⬅️⬅️⬅️":
            call remark from _call_remark
    return