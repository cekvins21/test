# Ren'Py GUI Configuration
# This file defines the visual appearance of the game interface

init python:
    # GUI initialization
    gui.init(1280, 720)

################################################################################
# Colors
################################################################################

# Primary accent color
define gui.accent_color = "#00b8ff"

# Text colors
define gui.idle_color = "#aaaaaa"
define gui.idle_small_color = "#888888"
define gui.hover_color = "#ffffff"
define gui.selected_color = "#ffffff"
define gui.insensitive_color = "#555555"

# Muted colors for text that shouldn't stand out
define gui.muted_color = "#6688aa"
define gui.hover_muted_color = "#88aacc"

# Interface text color
define gui.text_color = "#ffffff"
define gui.interface_text_color = "#ffffff"

################################################################################
# Fonts
################################################################################

# Font for in-game dialogue
define gui.text_font = "DejaVuSans.ttf"

# Font for character names
define gui.name_text_font = "DejaVuSans.ttf"

# Font for UI elements
define gui.interface_text_font = "DejaVuSans.ttf"

################################################################################
# Font Sizes
################################################################################

# Size of dialogue text
define gui.text_size = 28

# Size of character names
define gui.name_text_size = 32

# Size of text in UI
define gui.interface_text_size = 28

# Size of labels in UI
define gui.label_text_size = 32

# Size of notification text
define gui.notify_text_size = 20

# Size of title text
define gui.title_text_size = 60

################################################################################
# Main and Game Menus
################################################################################

# Background for main menu
define gui.main_menu_background = "#222222"

# Background for in-game menu
define gui.game_menu_background = "#222222"

################################################################################
# Dialogue Box
################################################################################

# Height of the textbox
define gui.textbox_height = 250

# Textbox position
define gui.textbox_yalign = 1.0

# Name box position (character names)
define gui.name_xpos = 300
define gui.name_ypos = 0
define gui.name_xalign = 0.0

# Dialogue text position
define gui.dialogue_xpos = 300
define gui.dialogue_ypos = 60
define gui.dialogue_width = 700

################################################################################
# Buttons
################################################################################

# Button dimensions
define gui.button_width = None
define gui.button_height = 40

# Button borders
define gui.button_borders = Borders(6, 6, 6, 6)

# Button text font
define gui.button_text_font = gui.interface_text_font

# Button text size
define gui.button_text_size = gui.interface_text_size

################################################################################
# Quick Menu Buttons
################################################################################

define gui.quick_button_borders = Borders(10, 6, 10, 0)
define gui.quick_button_text_size = 18

################################################################################
# Choice Buttons
################################################################################

define gui.choice_button_width = 800
define gui.choice_button_height = None
define gui.choice_button_tile = False
define gui.choice_button_borders = Borders(100, 8, 100, 8)
define gui.choice_button_text_font = gui.text_font
define gui.choice_button_text_size = gui.text_size
define gui.choice_button_text_xalign = 0.5

################################################################################
# Navigation
################################################################################

define gui.navigation_xpos = 50
define gui.navigation_ypos = 0.5
define gui.navigation_spacing = 6

################################################################################
# Slot Buttons (Save/Load)
################################################################################

define gui.slot_button_width = 300
define gui.slot_button_height = 225
define gui.slot_button_borders = Borders(15, 15, 15, 15)

################################################################################
# File Slots
################################################################################

# Number of save slots per page
define gui.file_slot_cols = 3
define gui.file_slot_rows = 2

################################################################################
# Scrollbars
################################################################################

define gui.scrollbar_size = 18
define gui.thumb_size = 12

################################################################################
# Bars
################################################################################

define gui.bar_size = 30
define gui.bar_borders = Borders(6, 6, 6, 6)
define gui.bar_tile = False

################################################################################
# History
################################################################################

# Number of history entries to keep
define config.history_length = 250

# Height of a history entry
define gui.history_height = 200

# Character name position
define gui.history_name_xpos = 200
define gui.history_name_ypos = 0
define gui.history_name_width = 200
define gui.history_name_xalign = 1.0

# Dialogue text position in history
define gui.history_text_xpos = 220
define gui.history_text_ypos = 3
define gui.history_text_width = 700
define gui.history_text_xalign = 0.0
