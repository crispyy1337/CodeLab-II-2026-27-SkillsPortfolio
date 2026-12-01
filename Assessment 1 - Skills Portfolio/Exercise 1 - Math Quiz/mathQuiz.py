import tkinter as tk
import random


# Global variables

score = 0
question_number = 0
difficulty = 1
num1 = 0
num2 = 0
operation = "+"
attempt = 1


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


# Helper functions

def clear_window():
    """Removes all widgets from the window."""

    for widget in root.winfo_children():
        widget.pack_forget()
        widget.place_forget()
        widget.grid_forget()


def create_button(parent, text, command, bg, hover_bg, width=20):
    """Creates a modern-looking button."""

    button = tk.Button(
        parent,
        text=text,
        command=command,
        bg=bg,
        fg=TEXT_COLOR,
        activebackground=hover_bg,
        activeforeground=TEXT_COLOR,
        font=("Arial", 12, "bold"),
        relief="flat",
        bd=0,
        cursor="hand2",
        width=width,
        padx=10,
        pady=10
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


# Menu

def displayMenu():
    """Displays the difficulty selection menu."""

    clear_window()

    main_frame = tk.Frame(
        root,
        bg=BG_COLOR
    )
    main_frame.pack(
        fill="both",
        expand=True
    )

    header = tk.Frame(
        main_frame,
        bg=BG_COLOR
    )
    header.pack(
        pady=(35, 10)
    )

    tk.Label(
        header,
        text="ARITHMETIC",
        font=("Arial", 28, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    ).pack()

    tk.Label(
        header,
        text="QUIZ",
        font=("Arial", 28, "bold"),
        bg=BG_COLOR,
        fg=BLUE
    ).pack()

    tk.Label(
        main_frame,
        text="Test your mathematical skills",
        font=("Arial", 12),
        bg=BG_COLOR,
        fg=SECONDARY_TEXT
    ).pack(pady=(0, 25))

    difficulty_card = tk.Frame(
        main_frame,
        bg=CARD_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    difficulty_card.pack(
        padx=40,
        fill="x"
    )

    tk.Label(
        difficulty_card,
        text="SELECT DIFFICULTY",
        font=("Arial", 11, "bold"),
        bg=CARD_COLOR,
        fg=SECONDARY_TEXT
    ).pack(pady=(20, 15))

    easy_button = create_button(
        difficulty_card,
        "EASY",
        lambda: startQuiz(1),
        GREEN,
        GREEN_HOVER
    )

    easy_button.pack(
        padx=30,
        pady=5,
        fill="x"
    )

    tk.Label(
        difficulty_card,
        text="Single-digit numbers",
        font=("Arial", 9),
        bg=CARD_COLOR,
        fg=SECONDARY_TEXT
    ).pack()

    moderate_button = create_button(
        difficulty_card,
        "MODERATE",
        lambda: startQuiz(2),
        BLUE,
        BLUE_HOVER
    )

    moderate_button.pack(
        padx=30,
        pady=(15, 5),
        fill="x"
    )

    tk.Label(
        difficulty_card,
        text="Double-digit numbers",
        font=("Arial", 9),
        bg=CARD_COLOR,
        fg=SECONDARY_TEXT
    ).pack()

    advanced_button = create_button(
        difficulty_card,
        "ADVANCED",
        lambda: startQuiz(3),
        YELLOW,
        YELLOW_HOVER
    )

    advanced_button.pack(
        padx=30,
        pady=(15, 5),
        fill="x"
    )

    tk.Label(
        difficulty_card,
        text="Four-digit numbers",
        font=("Arial", 9),
        bg=CARD_COLOR,
        fg=SECONDARY_TEXT
    ).pack(pady=(0, 20))


# Random number

def randomInt(level):
    """Returns a random number based on the selected difficulty."""

    if level == 1:
        return random.randint(0, 9)

    elif level == 2:
        return random.randint(10, 99)

    elif level == 3:
        return random.randint(1000, 9999)


# Operation

def decideOperation():
    """Randomly returns + or -."""

    return random.choice(["+", "-"])


# Display problem

def displayProblem():
    """Displays the current arithmetic problem."""

    global num1, num2, operation

    num1 = randomInt(difficulty)
    num2 = randomInt(difficulty)
    operation = decideOperation()

    question_label.config(
        text=f"{num1} {operation} {num2}"
    )

    answer_entry.delete(0, tk.END)
    answer_entry.focus()


# Check answer

def isCorrect():
    """Checks whether the user's answer is correct."""

    try:
        user_answer = int(answer_entry.get())

    except ValueError:
        feedback_label.config(
            text="Please enter a number.",
            fg=RED
        )
        return False

    if operation == "+":
        correct_answer = num1 + num2

    else:
        correct_answer = num1 - num2

    return user_answer == correct_answer


# Submit answer

def submitAnswer():
    """Processes the user's answer."""

    global score, question_number, attempt

    if isCorrect():

        if attempt == 1:
            score += 10

            feedback_label.config(
                text="Correct! +10 points",
                fg=GREEN
            )

        else:
            score += 5

            feedback_label.config(
                text="Correct! +5 points",
                fg=GREEN
            )

        score_label.config(
            text=f"{score} / 100"
        )

        question_number += 1

        if question_number >= 10:
            displayResults()

        else:
            attempt = 1

            question_count_label.config(
                text=f"QUESTION {question_number + 1} OF 10"
            )

            displayProblem()

    else:

        if attempt == 1:

            attempt = 2

            feedback_label.config(
                text="Incorrect. Try again!",
                fg=RED
            )

            answer_entry.delete(0, tk.END)
            answer_entry.focus()

        else:

            feedback_label.config(
                text="Incorrect. Moving to the next question.",
                fg=RED
            )

            question_number += 1
            attempt = 1

            if question_number >= 10:
                displayResults()

            else:

                question_count_label.config(
                    text=f"QUESTION {question_number + 1} OF 10"
                )

                displayProblem()


# Results

def displayResults():
    """Displays the final score and grade."""

    clear_window()

    if score >= 90:
        grade = "A+"
        grade_color = GREEN

    elif score >= 80:
        grade = "A"
        grade_color = GREEN

    elif score >= 70:
        grade = "B"
        grade_color = BLUE

    elif score >= 60:
        grade = "C"
        grade_color = YELLOW

    elif score >= 50:
        grade = "D"
        grade_color = YELLOW

    else:
        grade = "F"
        grade_color = RED

    main_frame = tk.Frame(
        root,
        bg=BG_COLOR
    )
    main_frame.pack(
        fill="both",
        expand=True
    )

    tk.Label(
        main_frame,
        text="QUIZ COMPLETE",
        font=("Arial", 28, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    ).pack(pady=(55, 10))

    tk.Label(
        main_frame,
        text="Great job! Here are your results.",
        font=("Arial", 12),
        bg=BG_COLOR,
        fg=SECONDARY_TEXT
    ).pack(pady=(0, 30))

    results_card = tk.Frame(
        main_frame,
        bg=CARD_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    results_card.pack(
        padx=60,
        fill="x"
    )

    tk.Label(
        results_card,
        text="FINAL SCORE",
        font=("Arial", 11, "bold"),
        bg=CARD_COLOR,
        fg=SECONDARY_TEXT
    ).pack(pady=(25, 5))

    tk.Label(
        results_card,
        text=f"{score} / 100",
        font=("Arial", 32, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).pack()

    tk.Label(
        results_card,
        text=grade,
        font=("Arial", 26, "bold"),
        bg=CARD_COLOR,
        fg=grade_color
    ).pack(pady=(5, 25))

    play_again_button = create_button(
        main_frame,
        "PLAY AGAIN",
        displayMenu,
        BLUE,
        BLUE_HOVER
    )

    play_again_button.pack(
        pady=(25, 8)
    )

    quit_button = create_button(
        main_frame,
        "QUIT",
        root.destroy,
        RED,
        RED_HOVER
    )

    quit_button.pack()


# Start quiz

def startQuiz(level):
    """Starts a new quiz at the selected difficulty."""

    global difficulty, score, question_number, attempt

    difficulty = level
    score = 0
    question_number = 0
    attempt = 1

    clear_window()

    main_frame = tk.Frame(
        root,
        bg=BG_COLOR
    )
    main_frame.pack(
        fill="both",
        expand=True
    )

    header = tk.Frame(
        main_frame,
        bg=BG_COLOR
    )
    header.pack(
        fill="x",
        padx=30,
        pady=(20, 10)
    )

    tk.Label(
        header,
        text="ARITHMETIC QUIZ",
        font=("Arial", 20, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    ).pack(side="left")

    menu_button = create_button(
        header,
        "MENU",
        displayMenu,
        CARD_LIGHT,
        BORDER_COLOR,
        width=8
    )

    menu_button.pack(side="right")

    info_frame = tk.Frame(
        main_frame,
        bg=BG_COLOR
    )
    info_frame.pack(
        fill="x",
        padx=40,
        pady=(10, 15)
    )

    question_count_label.config(
        text="QUESTION 1 OF 10",
        bg=BG_COLOR,
        fg=SECONDARY_TEXT,
        font=("Arial", 11, "bold")
    )
    question_count_label.pack(side="left")

    score_label.config(
        text="0 / 100",
        bg=BG_COLOR,
        fg=TEXT_COLOR,
        font=("Arial", 13, "bold")
    )
    score_label.pack(side="right")

    progress_frame = tk.Frame(
        main_frame,
        bg=CARD_LIGHT,
        height=6
    )
    progress_frame.pack(
        fill="x",
        padx=40
    )
    progress_frame.pack_propagate(False)

    progress_bar = tk.Frame(
        progress_frame,
        bg=BLUE,
        height=6
    )
    progress_bar.place(
        x=0,
        y=0,
        relheight=1,
        relwidth=0.1
    )

    question_card = tk.Frame(
        main_frame,
        bg=CARD_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    question_card.pack(
        fill="x",
        padx=40,
        pady=25
    )

    tk.Label(
        question_card,
        text="SOLVE THE PROBLEM",
        font=("Arial", 10, "bold"),
        bg=CARD_COLOR,
        fg=SECONDARY_TEXT
    ).pack(pady=(25, 10))

    question_label.config(
        bg=CARD_COLOR,
        fg=TEXT_COLOR,
        font=("Arial", 32, "bold")
    )
    question_label.pack(pady=(5, 25))

    answer_entry.config(
        bg="#0f172a",
        fg=TEXT_COLOR,
        insertbackground=TEXT_COLOR,
        font=("Arial", 20),
        justify="center",
        relief="flat",
        bd=0
    )
    answer_entry.pack(
        padx=70,
        pady=(0, 20),
        ipady=8,
        fill="x"
    )

    feedback_label.config(
        text="",
        bg=BG_COLOR,
        fg=SECONDARY_TEXT,
        font=("Arial", 12)
    )
    feedback_label.pack(
        pady=(0, 10)
    )

    submit_button.config(
        text="SUBMIT ANSWER",
        bg=BLUE,
        fg=TEXT_COLOR,
        activebackground=BLUE_HOVER,
        activeforeground=TEXT_COLOR,
        font=("Arial", 12, "bold"),
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=15,
        pady=10
    )
    submit_button.pack()

    submit_button.bind(
        "<Enter>",
        lambda event: submit_button.config(bg=BLUE_HOVER)
    )

    submit_button.bind(
        "<Leave>",
        lambda event: submit_button.config(bg=BLUE)
    )

    displayProblem()


# Enter key

def enterPressed(event):
    """Submits the answer when Enter is pressed."""

    submitAnswer()


# Main program

root = tk.Tk()

root.title("Arithmetic Quiz")
root.geometry("800x600")
root.resizable(False, False)
root.configure(bg=BG_COLOR)


# Quiz widgets

question_count_label = tk.Label(
    root,
    text="",
    bg=BG_COLOR
)

score_label = tk.Label(
    root,
    text="",
    bg=BG_COLOR
)

feedback_label = tk.Label(
    root,
    text="",
    bg=BG_COLOR
)

question_label = tk.Label(
    root,
    text="",
    bg=BG_COLOR
)

answer_entry = tk.Entry(
    root
)

answer_entry.bind(
    "<Return>",
    enterPressed
)

submit_button = tk.Button(
    root
)


# Start program

displayMenu()

root.mainloop()
