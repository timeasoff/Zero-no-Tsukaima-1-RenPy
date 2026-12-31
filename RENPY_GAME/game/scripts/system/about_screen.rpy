
## About screen ################################################################
##
## This screen gives credit and copyright information about the game and Ren'Py.
##
## There's nothing special about this screen, and hence it also serves as an
## example of how to make a custom screen.

# ==== ABOUT ====
define gui.about = """Zero no Tsukaima: Koakuma to Harukaze no Concerto is a visual novel released by Marvelous Entertainment on February 15, 2007, exclusively for PlayStation 2. It was officially released only in Japan and only in Japanese.
This noncommercial fan remaster is independent of Marvelous and the other rights holders.
All rights to the characters, setting, names, and other elements of Zero no tsukaima belong to their respective owners."""

define gui.credits_text = """Prepared by {a=https://t.me/timeasoff}timeasoff{/a}. Translation assistance provided by {a=https://t.me/Alex_Hrst}Alex_Hrst{/a}."""

define gui.support = """You can leave your thanks {a=https://t.me/timeasoff_support}here{/a} ☕"""

define gui.about_links = """Follow {a=https://timeasoff.itch.io}my itch.io profile{/a} for new Zero no Tsukaima ports and releases.
My Telegram channel: {a=https://t.me/halkeginia}Halkeginia Archives{/a}.
A guide to all Zero no Tsukaima channels and projects can be found on the {a=https://t.me/ZeroNoTsukaima_RU}Halkeginia Map{/a}."""

screen about():

    tag menu

    use game_menu(_("About"), scroll="viewport" if renpy.variant("small") else None):
        style_prefix "about"

        vbox:
            spacing 8
            label "[config.name!t]"
            hbox:
                spacing 24
                text renpy.translate_string(_("Version [config.version!t]\n")).rstrip() yalign 0.5
                imagebutton:
                    yalign 0.5
                    idle Transform("scripts/system/github.svg", xysize=(36, 36))
                    hover Transform("scripts/system/github.svg", xysize=(36, 36), matrixcolor=BrightnessMatrix(0.18))
                    alt "GitHub"
                    action OpenURL("https://github.com/timeasoff/Zero-no-Tsukaima-1-RenPy")
                imagebutton:
                    yalign 0.5
                    idle "scripts/system/itch.svg"
                    hover Transform("scripts/system/itch.svg", matrixcolor=BrightnessMatrix(0.18))
                    alt _("Game page on itch.io")
                    action OpenURL("https://timeasoff.itch.io/zero-no-tsukaima-remaster-1")
                imagebutton:
                    yalign 0.5
                    idle "scripts/system/telegram.svg"
                    hover Transform("scripts/system/telegram.svg", matrixcolor=BrightnessMatrix(0.18))
                    alt "Telegram"
                    action OpenURL("https://t.me/halkeginia")
                imagebutton:
                    yalign 0.5
                    idle "scripts/system/gmail.svg"
                    hover Transform("scripts/system/gmail.svg", matrixcolor=BrightnessMatrix(0.18))
                    alt "Gmail: timeasoff@gmail.com"
                    action OpenURL("mailto:timeasoff@gmail.com")

            null height 6
            for paragraph in renpy.translate_string(gui.about).split("\n", 1):
                text paragraph
            null height 6
            text "[gui.credits_text!t]"

            frame:
                background Solid("#f7e4ba")
                padding (16, 6)
                xfill False
                text "[gui.support!t]" color "#663817" bold False
            null height 6
            text "[gui.about_links!t]"

            if remark_available:
                textbutton _("An interactive story about the remaster"):
                    style "navigation_button"
                    size_group None
                    xsize None
                    ysize None
                    xfill False
                    padding (30, 10)
                    text_style "navigation_button_text"
                    text_size (gui.text_size if renpy.variant("small") else 28)
                    action Confirm(
                        _("Start the interactive story?\n\nUnsaved progress will be lost."),
                        Start("remark")
                    )

style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size (gui.label_text_size if renpy.variant("small") else 40)

style about_text:
    size (gui.text_size if renpy.variant("small") else 28)

