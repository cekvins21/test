# Ren'Py Options and Configuration
# This file contains game options and build configuration

################################################################################
# Basic Game Configuration
################################################################################

# Game window title
define config.name = _("My Visual Novel")

# Version number
define config.version = "1.0"

# Developer name (shown in About screen)
define config.developer = "Your Name Here"

# Window settings
define config.screen_width = 1280
define config.screen_height = 720

# Enable developer tools (set to False for release)
define config.developer = True

# Enable console (set to False for release)
define config.console = True

################################################################################
# Save Directory
################################################################################

# Where save files are stored
define config.save_directory = "MyVisualNovel-1234567890"

################################################################################
# Transitions
################################################################################

# Transition used for scene changes
define config.enter_transition = dissolve
define config.exit_transition = dissolve

# Transition used when entering/exiting game menu
define config.intra_transition = dissolve

# Transition used when loading a game
define config.after_load_transition = None

# Transition used at end of game
define config.end_game_transition = fade

################################################################################
# Window Management
################################################################################

# Controls whether the window can be resized
define config.window_title = _("My Visual Novel")

# Icon shown in taskbar (place icon.png in game folder)
define config.window_icon = None

################################################################################
# Sound and Music
################################################################################

# Default volumes (0.0 to 1.0)
define config.default_music_volume = 0.7
define config.default_sfx_volume = 0.7
define config.default_voice_volume = 1.0

################################################################################
# Dialogue Settings
################################################################################

# Characters per second for text display
define config.default_text_cps = 30

# Enable auto-forward
define config.default_afm_enable = False
define config.default_afm_time = 15

################################################################################
# Build Configuration
################################################################################

init python:
    # File patterns to include in the build
    build.classify("**~", None)
    build.classify("**.bak", None)
    build.classify("**/.**", None)
    build.classify("**/#**", None)
    build.classify("**/thumbs.db", None)

    # Documentation files
    build.documentation("*.html")
    build.documentation("*.txt")

################################################################################
# Splash Screen
################################################################################

# Show a splashscreen before the main menu (set to image path or None)
define config.splashscreen = None

################################################################################
# Layer Configuration
################################################################################

# The layers used by the game
define config.layers = ["master", "transient", "screens", "overlay"]

################################################################################
# Image Settings
################################################################################

# Directories to search for images
define config.searchpath = ["images"]
