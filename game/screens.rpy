# Ren'Py Screens - Custom UI Definitions
# This file contains the main menu and other UI screens

################################################################################
# Main Menu Screen
################################################################################

screen main_menu():
    # This ensures that any other menu screen is replaced.
    tag menu

    style_prefix "main_menu"

    add gui.main_menu_background

    # Main menu frame
    frame:
        xalign 0.5
        yalign 0.5
        xpadding 50
        ypadding 50

        vbox:
            spacing 20

            # Game title
            text "My Visual Novel":
                xalign 0.5
                size 60
                color "#ffffff"
                outlines [(3, "#000000")]

            null height 30

            # Menu buttons
            textbutton _("Start Game"):
                action Start()
                xalign 0.5

            textbutton _("Load Game"):
                action ShowMenu("load")
                xalign 0.5

            textbutton _("Preferences"):
                action ShowMenu("preferences")
                xalign 0.5

            textbutton _("About"):
                action ShowMenu("about")
                xalign 0.5

            textbutton _("Quit"):
                action Quit(confirm=not main_menu)
                xalign 0.5

style main_menu_frame:
    background Frame("gui/frame.png", 20, 20) if renpy.loadable("gui/frame.png") else "#000000aa"

style main_menu_vbox:
    xalign 0.5

style main_menu_text:
    xalign 0.5

style main_menu_button:
    xalign 0.5
    xsize 300

style main_menu_button_text:
    xalign 0.5
    size 30
    color "#aaaaaa"
    hover_color "#ffffff"
    selected_color "#ffffff"

################################################################################
# Navigation Screen
################################################################################

screen navigation():
    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos if "gui" in dir() and hasattr(gui, "navigation_xpos") else 50
        yalign 0.5

        spacing gui.navigation_spacing if "gui" in dir() and hasattr(gui, "navigation_spacing") else 10

        if main_menu:
            textbutton _("Start") action Start()
        else:
            textbutton _("History") action ShowMenu("history")
            textbutton _("Save") action ShowMenu("save")

        textbutton _("Load") action ShowMenu("load")
        textbutton _("Preferences") action ShowMenu("preferences")

        if _in_replay:
            textbutton _("End Replay") action EndReplay(confirm=True)

        elif not main_menu:
            textbutton _("Main Menu") action MainMenu()

        textbutton _("About") action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
            textbutton _("Quit") action Quit(confirm=not main_menu)

style navigation_button:
    size_group "navigation"

style navigation_button_text:
    size 24
    color "#aaaaaa"
    hover_color "#ffffff"

################################################################################
# About Screen
################################################################################

screen about():
    tag menu

    use game_menu(_("About"), scroll="viewport"):
        style_prefix "about"

        vbox:
            spacing 20

            text "My Visual Novel"
            text "Version 1.0"
            text ""
            text "Created with Ren'Py Visual Novel Engine"
            text "https://www.renpy.org/"

style about_text:
    size 24
    color "#ffffff"

################################################################################
# Game Menu Base Screen
################################################################################

screen game_menu(title, scroll=None, yinitial=0.0):
    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background if "gui" in dir() and hasattr(gui, "main_menu_background") else "#000000"
    else:
        add gui.game_menu_background if "gui" in dir() and hasattr(gui, "game_menu_background") else "#000000"

    frame:
        xsize 900
        ysize 600
        xalign 0.5
        yalign 0.5

        vbox:
            xfill True
            yfill True

            # Title bar
            hbox:
                xfill True
                ysize 60

                text title:
                    xalign 0.5
                    yalign 0.5
                    size 40
                    color "#ffffff"

            # Content area
            if scroll == "viewport":
                viewport:
                    yinitial yinitial
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True

                    side_yfill True

                    transclude

            elif scroll == "vpgrid":
                vpgrid:
                    cols 1
                    yinitial yinitial
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True

                    side_yfill True

                    transclude

            else:
                transclude

    # Return button
    textbutton _("Return"):
        style "return_button"
        action Return()

style game_menu_frame:
    background "#000000cc"
    padding (20, 20)

style return_button:
    xalign 0.95
    yalign 0.95

style return_button_text:
    size 24
    color "#aaaaaa"
    hover_color "#ffffff"

################################################################################
# Preferences Screen
################################################################################

screen preferences():
    tag menu

    use game_menu(_("Preferences"), scroll="viewport"):
        vbox:
            spacing 20

            hbox:
                box_wrap True
                spacing 40

                vbox:
                    style_prefix "radio"
                    label _("Display")
                    textbutton _("Window") action Preference("display", "window")
                    textbutton _("Fullscreen") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "radio"
                    label _("Skip")
                    textbutton _("Unseen Text") action Preference("skip", "toggle")
                    textbutton _("After Choices") action Preference("after choices", "toggle")

            null height 20

            vbox:
                style_prefix "slider"
                label _("Text Speed")
                bar value Preference("text speed")

            vbox:
                style_prefix "slider"
                label _("Auto-Forward Time")
                bar value Preference("auto-forward time")

            vbox:
                style_prefix "slider"
                label _("Music Volume")
                bar value Preference("music volume")

            vbox:
                style_prefix "slider"
                label _("Sound Volume")
                bar value Preference("sound volume")

style radio_label_text:
    size 24
    color "#ffffff"

style radio_button_text:
    size 20
    color "#aaaaaa"
    hover_color "#ffffff"

style slider_label_text:
    size 24
    color "#ffffff"

style slider_slider:
    xsize 400

style slider_bar:
    xsize 400
