import tkinter as tk
from tkinter import messagebox
import random
from pathlib import Path


# Colors

BG_COLOR = "#0f172a"
CARD_COLOR = "#1e293b"
CARD_LIGHT = "#263449"

TEXT_COLOR = "#f8fafc"
SECONDARY_TEXT = "#94a3b8"

BLUE = "#3b82f6"
BLUE_HOVER = "#2563eb"

GREEN = "#22c55e"
GREEN_HOVER = "#16a34a"

YELLOW = "#f59e0b"
YELLOW_HOVER = "#d97706"

RED = "#ef4444"
RED_HOVER = "#dc2626"

BORDER_COLOR = "#334155"


# Load jokes from the text file

def load_jokes():
    file_path = r"C:\Users\lance\OneDrive\Documents\Schoolwork\Code Lab\randomJokes.txt"

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            jokes = []

            for line in file:
                line = line.strip()

                if not line:
                    continue

                line = line.removeprefix("- ").strip()

                setup, separator, punchline = line.partition("?")

                if separator:
                    jokes.append((setup + "?", punchline.strip()))

            return jokes

    except FileNotFoundError:
        messagebox.showerror(
            "Error",
            "randomJokes.txt could not be found!"
        )
        return []


# Create a modern button

def create_button(parent, text, command, bg, hover_bg, width=18):
    button = tk.Button(
        parent,
        text=text,
        command=command,
        bg=bg,
        fg=TEXT_COLOR,
        activebackground=hover_bg,
        activeforeground=TEXT_COLOR,
        font=("Arial", 11, "bold"),
        relief="flat",
        bd=0,
        cursor="hand2",
        width=width,
        padx=10,
        pady=9
    )

    button.bind(
        "<Enter>",
        lambda event: button.config(bg=hover_bg)
    )

    button.bind(
        "<Leave>",
        lambda event: button.config(bg=bg)
    )

    return button


# Select and display a random joke

def tell_joke():
    global current_punchline

    if not jokes:
        return

    current_joke = random.choice(jokes)
    setup, current_punchline = current_joke

    setup_label.config(text=setup)
    punchline_label.config(text="")

    punchline_button.config(
        state=tk.NORMAL,
        bg=YELLOW
    )


# Display the punchline

def show_punchline():
    punchline_label.config(
        text=current_punchline
    )

    punchline_button.config(
        state=tk.DISABLED,
        bg=CARD_LIGHT
    )


# Quit application

def quit_app():
    window.destroy()


# Load jokes

jokes = load_jokes()
current_punchline = ""


# Create main window

window = tk.Tk()
window.title("Joke Telling Assistant")
window.geometry("800x600")
window.resizable(False, False)
window.configure(bg=BG_COLOR)


# Main container

main_frame = tk.Frame(
    window,
    bg=BG_COLOR
)
main_frame.pack(
    fill="both",
    expand=True
)


# Header

header = tk.Frame(
    main_frame,
    bg=BG_COLOR
)
header.pack(
    pady=(30, 5)
)

tk.Label(
    header,
    text="JOKE",
    font=("Arial", 28, "bold"),
    bg=BG_COLOR,
    fg=TEXT_COLOR
).pack()

tk.Label(
    header,
    text="TELLING ASSISTANT",
    font=("Arial", 20, "bold"),
    bg=BG_COLOR,
    fg=BLUE
).pack()


tk.Label(
    main_frame,
    text="Your personal source of questionable humour",
    font=("Arial", 11),
    bg=BG_COLOR,
    fg=SECONDARY_TEXT
).pack(
    pady=(0, 20)
)


# Joke card

joke_card = tk.Frame(
    main_frame,
    bg=CARD_COLOR,
    highlightbackground=BORDER_COLOR,
    highlightthickness=1
)
joke_card.pack(
    padx=40,
    fill="x"
)


# Joke card heading

tk.Label(
    joke_card,
    text="TODAY'S JOKE",
    font=("Arial", 10, "bold"),
    bg=CARD_COLOR,
    fg=SECONDARY_TEXT
).pack(
    pady=(20, 10)
)


# Joke setup

setup_label = tk.Label(
    joke_card,
    text="Click \"Tell Me a Joke\" to get started!",
    font=("Arial", 16, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR,
    wraplength=480,
    justify="center"
)
setup_label.pack(
    padx=25,
    pady=(5, 15)
)


# Punchline

punchline_label = tk.Label(
    joke_card,
    text="",
    font=("Arial", 14, "italic"),
    bg=CARD_COLOR,
    fg=GREEN,
    wraplength=480,
    justify="center"
)
punchline_label.pack(
    padx=25,
    pady=(0, 25)
)


# Button area

button_frame = tk.Frame(
    main_frame,
    bg=BG_COLOR
)
button_frame.pack(
    pady=20
)


# Tell joke button

joke_button = create_button(
    button_frame,
    "TELL ME A JOKE",
    tell_joke,
    BLUE,
    BLUE_HOVER
)
joke_button.grid(
    row=0,
    column=0,
    padx=5
)


# Punchline button

punchline_button = create_button(
    button_frame,
    "SHOW PUNCHLINE",
    show_punchline,
    YELLOW,
    YELLOW_HOVER
)
punchline_button.grid(
    row=0,
    column=1,
    padx=5
)


# Next joke button

next_button = create_button(
    button_frame,
    "NEXT JOKE",
    tell_joke,
    GREEN,
    GREEN_HOVER
)
next_button.grid(
    row=1,
    column=0,
    columnspan=2,
    pady=10
)


# Quit button

quit_button = create_button(
    main_frame,
    "QUIT",
    quit_app,
    RED,
    RED_HOVER,
    width=10
)
quit_button.pack(
    pady=(0, 10)
)


# Run application

window.mainloop()
