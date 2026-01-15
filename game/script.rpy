# Ren'Py Visual Novel - Main Script
# This is the main game script with character definitions and story

init python:
    # Game configuration
    config.name = "My Visual Novel"
    config.version = "1.0"

# Character Definitions
# Each character has a name, color, and optional image tag

define narrator = Character(None, kind=nvl)

define alice = Character(
    "Alice",
    color="#c8ffc8",
    who_outlines=[(2, "#006600")],
    image="alice"
)

define bob = Character(
    "Bob",
    color="#c8c8ff",
    who_outlines=[(2, "#000066")],
    image="bob"
)

define clara = Character(
    "Clara",
    color="#ffc8c8",
    who_outlines=[(2, "#660000")],
    image="clara"
)

# Default character images (placeholders)
image alice neutral = Placeholder("girl", text="Alice")
image alice happy = Placeholder("girl", text="Alice Happy")
image alice sad = Placeholder("girl", text="Alice Sad")

image bob neutral = Placeholder("boy", text="Bob")
image bob happy = Placeholder("boy", text="Bob Happy")
image bob thinking = Placeholder("boy", text="Bob Thinking")

image clara neutral = Placeholder("girl", text="Clara")
image clara smile = Placeholder("girl", text="Clara Smile")
image clara serious = Placeholder("girl", text="Clara Serious")

# Background placeholders
image bg park = Placeholder("bg", text="Park")
image bg room = Placeholder("bg", text="Room")
image bg school = Placeholder("bg", text="School")

# The game starts here
label start:
    scene bg room

    "Welcome to My Visual Novel!"
    "This is a template project with three characters."

    show alice neutral at left
    alice "Hello! I'm Alice."

    show bob neutral at right
    bob "And I'm Bob. Nice to meet you!"

    hide alice
    hide bob

    show clara neutral at center
    clara "I'm Clara. Welcome to our story!"

    hide clara

    "This is where your story begins..."
    "You can edit this script to create your own visual novel."

    menu:
        "What would you like to do?"

        "Talk to Alice":
            jump talk_alice

        "Talk to Bob":
            jump talk_bob

        "Talk to Clara":
            jump talk_clara

label talk_alice:
    scene bg park
    show alice happy at center

    alice "You wanted to talk to me?"
    alice "That's so nice of you!"

    jump ending

label talk_bob:
    scene bg school
    show bob thinking at center

    bob "Oh, you chose to talk to me?"
    bob "I have so many things to tell you!"

    jump ending

label talk_clara:
    scene bg room
    show clara smile at center

    clara "I'm glad you came to talk to me."
    clara "Let me tell you a secret..."

    jump ending

label ending:
    scene bg room

    "Thank you for playing this demo!"
    "Edit the script.rpy file to create your own story."

    return
