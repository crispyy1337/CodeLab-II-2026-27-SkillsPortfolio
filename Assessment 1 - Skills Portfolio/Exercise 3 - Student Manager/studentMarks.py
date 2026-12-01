import tkinter as tk
from tkinter import messagebox, simpledialog
from pathlib import Path

# File path
file_path = Path(__file__).parent / "studentMarks.txt"

# Calculate student grade

def calculate_grade(percentage):

    if percentage >= 70:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

# Load student records from file

def load_students():

    try:
        with open(file_path, "r", encoding="utf-8") as file:

            number_of_students = int(file.readline().strip())

            students = []

            for line in file:

                data = line.strip().split(",")

                if len(data) != 6:
                    continue

                student = {
                    "number": data[0],
                    "name": data[1],
                    "mark1": int(data[2]),
                    "mark2": int(data[3]),
                    "mark3": int(data[4]),
                    "exam": int(data[5])
                }

                student["coursework"] = (
                    student["mark1"]
                    + student["mark2"]
                    + student["mark3"]
                )

                student["total"] = (
                    student["coursework"]
                    + student["exam"]
                )

                student["percentage"] = (
                    student["total"] / 160 * 100
                )

                student["grade"] = calculate_grade(
                    student["percentage"]
                )

                students.append(student)

            if len(students) != number_of_students:

                messagebox.showwarning(
                    "Warning",
                    f"Expected {number_of_students} students, "
                    f"but loaded {len(students)} records."
                )

            return students

    except FileNotFoundError:

        messagebox.showerror(
            "Error",
            "studentMarks.txt could not be found!"
        )

        return []

    except ValueError:

        messagebox.showerror(
            "Error",
            "Invalid data in studentMarks.txt!"
        )

        return []

# Save student records back to the file

def save_students():

    try:

        with open(file_path, "w", encoding="utf-8") as file:

            # First line = number of students
            file.write(str(len(students)) + "\n")

            # Write each student
            for student in students:

                file.write(
                    f"{student['number']},"
                    f"{student['name']},"
                    f"{student['mark1']},"
                    f"{student['mark2']},"
                    f"{student['mark3']},"
                    f"{student['exam']}\n"
                )

        return True

    except Exception as error:

        messagebox.showerror(
            "Error",
            f"Could not save student records:\n{error}"
        )

        return False

# Format an individual student record

def format_student(student):

    return (
        f"Student Name: {student['name']}\n"
        f"Student Number: {student['number']}\n"
        f"Coursework Mark: {student['coursework']}/60\n"
        f"Exam Mark: {student['exam']}/100\n"
        f"Overall Percentage: {student['percentage']:.2f}%\n"
        f"Grade: {student['grade']}\n"
        f"{'-' * 40}\n"
    )

# Display text in results area

def display_results(text):

    results_box.config(state=tk.NORMAL)

    results_box.delete("1.0", tk.END)

    results_box.insert(tk.END, text)

    results_box.config(state=tk.DISABLED)

# 1. View all student records

def view_all_students():

    if not students:

        display_results("No student records available.")

        return

    output = "ALL STUDENT RECORDS\n"
    output += "=" * 40 + "\n\n"

    total_percentage = 0

    for student in students:

        output += format_student(student)

        total_percentage += student["percentage"]

    average = total_percentage / len(students)

    output += "\nCLASS SUMMARY\n"
    output += "=" * 40 + "\n"

    output += f"Number of students: {len(students)}\n"

    output += f"Class average: {average:.2f}%\n"

    display_results(output)

# 2. View individual student record

def view_individual_student():

    student_number = simpledialog.askstring(
        "Individual Student",
        "Enter the student's number:"
    )

    if student_number is None:
        return

    for student in students:

        if student["number"] == student_number.strip():

            output = "INDIVIDUAL STUDENT RECORD\n"

            output += "=" * 40 + "\n\n"

            output += format_student(student)

            display_results(output)

            return

    messagebox.showerror(
        "Not Found",
        "No student found with that student number."
    )

# 3. Show student with highest overall mark

def view_highest_student():

    if not students:

        display_results("No student records available.")

        return

    highest = max(
        students,
        key=lambda student: student["total"]
    )

    output = "STUDENT WITH HIGHEST OVERALL MARK\n"

    output += "=" * 40 + "\n\n"

    output += format_student(highest)

    display_results(output)

# 4. Show student with lowest overall mark

def view_lowest_student():

    if not students:

        display_results("No student records available.")

        return

    lowest = min(
        students,
        key=lambda student: student["total"]
    )

    output = "STUDENT WITH LOWEST OVERALL MARK\n"

    output += "=" * 40 + "\n\n"

    output += format_student(lowest)

    display_results(output)

# 5. Sort student records

def sort_students():

    if not students:

        display_results("No student records available.")

        return

    sort_window = tk.Toplevel(window)

    sort_window.title("Sort Student Records")

    sort_window.geometry("350x250")

    sort_window.resizable(False, False)

    tk.Label(
        sort_window,
        text="Sort Student Records",
        font=("Arial", 14, "bold")
    ).pack(pady=15)

    tk.Label(
        sort_window,
        text="Sort by:"
    ).pack()

    sort_option = tk.StringVar()

    sort_option.set("Name")

    options = [
        "Name",
        "Student Number",
        "Overall Mark",
        "Percentage"
    ]

    for option in options:

        tk.Radiobutton(
            sort_window,
            text=option,
            variable=sort_option,
            value=option
        ).pack(anchor=tk.W, padx=100)

    tk.Label(
        sort_window,
        text="Order:"
    ).pack(pady=(10, 0))

    order_option = tk.StringVar()

    order_option.set("Ascending")

    tk.Radiobutton(
        sort_window,
        text="Ascending",
        variable=order_option,
        value="Ascending"
    ).pack()

    tk.Radiobutton(
        sort_window,
        text="Descending",
        variable=order_option,
        value="Descending"
    ).pack()

    def perform_sort():

        selected = sort_option.get()

        descending = order_option.get() == "Descending"

        if selected == "Name":

            students.sort(
                key=lambda student: student["name"].lower(),
                reverse=descending
            )

        elif selected == "Student Number":

            students.sort(
                key=lambda student: student["number"],
                reverse=descending
            )

        elif selected == "Overall Mark":

            students.sort(
                key=lambda student: student["total"],
                reverse=descending
            )

        elif selected == "Percentage":

            students.sort(
                key=lambda student: student["percentage"],
                reverse=descending
            )

        sort_window.destroy()

        # Display in same format as menu item 1
        view_all_students()

    tk.Button(
        sort_window,
        text="Sort",
        width=15,
        command=perform_sort
    ).pack(pady=15)

# 6. Add a student record

def add_student():

    add_window = tk.Toplevel(window)

    add_window.title("Add Student")

    add_window.geometry("400x450")

    add_window.resizable(False, False)

    tk.Label(
        add_window,
        text="Add Student Record",
        font=("Arial", 14, "bold")
    ).pack(pady=15)

    # Student number
    tk.Label(
        add_window,
        text="Student Number:"
    ).pack()

    number_entry = tk.Entry(add_window, width=30)

    number_entry.pack(pady=5)

    # Student name
    tk.Label(
        add_window,
        text="Student Name:"
    ).pack()

    name_entry = tk.Entry(add_window, width=30)

    name_entry.pack(pady=5)

    # Coursework 1
    tk.Label(
        add_window,
        text="Coursework Mark 1 (/20):"
    ).pack()

    mark1_entry = tk.Entry(add_window, width=30)

    mark1_entry.pack(pady=5)

    # Coursework 2
    tk.Label(
        add_window,
        text="Coursework Mark 2 (/20):"
    ).pack()

    mark2_entry = tk.Entry(add_window, width=30)

    mark2_entry.pack(pady=5)

    # Coursework 3
    tk.Label(
        add_window,
        text="Coursework Mark 3 (/20):"
    ).pack()

    mark3_entry = tk.Entry(add_window, width=30)

    mark3_entry.pack(pady=5)

    # Exam
    tk.Label(
        add_window,
        text="Exam Mark (/100):"
    ).pack()

    exam_entry = tk.Entry(add_window, width=30)

    exam_entry.pack(pady=5)

    def add_record():

        number = number_entry.get().strip()

        name = name_entry.get().strip()

        if number == "" or name == "":

            messagebox.showerror(
                "Error",
                "Student number and name are required."
            )

            return

        # Check duplicate student number
        for student in students:

            if student["number"] == number:

                messagebox.showerror(
                    "Error",
                    "A student with this number already exists."
                )

                return

        try:

            mark1 = int(mark1_entry.get())

            mark2 = int(mark2_entry.get())

            mark3 = int(mark3_entry.get())

            exam = int(exam_entry.get())

        except ValueError:

            messagebox.showerror(
                "Error",
                "All marks must be numbers."
            )

            return

        # Validate marks
        if not (
            0 <= mark1 <= 20
            and 0 <= mark2 <= 20
            and 0 <= mark3 <= 20
            and 0 <= exam <= 100
        ):

            messagebox.showerror(
                "Error",
                "Marks are outside their allowed ranges."
            )

            return

        # Create student
        student = {
            "number": number,
            "name": name,
            "mark1": mark1,
            "mark2": mark2,
            "mark3": mark3,
            "exam": exam
        }

        student["coursework"] = mark1 + mark2 + mark3

        student["total"] = (
            student["coursework"] + exam
        )

        student["percentage"] = (
            student["total"] / 160 * 100
        )

        student["grade"] = calculate_grade(
            student["percentage"]
        )

        students.append(student)

        # Save to file
        if save_students():

            messagebox.showinfo(
                "Success",
                "Student record added successfully."
            )

            add_window.destroy()

            view_all_students()

    tk.Button(
        add_window,
        text="Add Student",
        width=20,
        command=add_record
    ).pack(pady=20)

# Find a student

def find_student():

    search_window = tk.Toplevel(window)

    search_window.title("Find Student")

    search_window.geometry("400x250")

    search_window.resizable(False, False)

    tk.Label(
        search_window,
        text="Find Student",
        font=("Arial", 14, "bold")
    ).pack(pady=15)

    tk.Label(
        search_window,
        text="Search by student number OR name:"
    ).pack()

    search_entry = tk.Entry(
        search_window,
        width=30
    )

    search_entry.pack(pady=10)

    def search():

        search_value = search_entry.get().strip().lower()

        if search_value == "":
            return

        matches = []

        for student in students:

            if (
                student["number"].lower() == search_value
                or student["name"].lower() == search_value
            ):

                matches.append(student)

        if len(matches) == 0:

            messagebox.showerror(
                "Not Found",
                "No matching student was found."
            )

            return

        search_window.destroy()

        select_student(matches)

    tk.Button(
        search_window,
        text="Search",
        width=15,
        command=search
    ).pack(pady=10)

# Select a student from search results

def select_student(matches):

    if len(matches) == 1:

        return matches[0]

    select_window = tk.Toplevel(window)

    select_window.title("Select Student")

    select_window.geometry("400x300")

    tk.Label(
        select_window,
        text="Select Student",
        font=("Arial", 14, "bold")
    ).pack(pady=15)

    selected_student = tk.StringVar()

    for student in matches:

        tk.Radiobutton(
            select_window,
            text=f"{student['name']} ({student['number']})",
            variable=selected_student,
            value=student["number"]
        ).pack(anchor=tk.W, padx=40, pady=5)

    def choose_student():

        number = selected_student.get()

        if number == "":
            return

        for student in students:

            if student["number"] == number:

                select_window.destroy()

                return student

    tk.Button(
        select_window,
        text="Select",
        width=15,
        command=choose_student
    ).pack(pady=15)

# 7. Delete a student record

def delete_student():

    search_window = tk.Toplevel(window)

    search_window.title("Delete Student")

    search_window.geometry("400x250")

    search_window.resizable(False, False)

    tk.Label(
        search_window,
        text="Delete Student",
        font=("Arial", 14, "bold")
    ).pack(pady=15)

    tk.Label(
        search_window,
        text="Enter student name or number:"
    ).pack()

    search_entry = tk.Entry(
        search_window,
        width=30
    )

    search_entry.pack(pady=10)

    def search():

        search_value = search_entry.get().strip().lower()

        matches = []

        for student in students:

            if (
                student["number"].lower() == search_value
                or student["name"].lower() == search_value
            ):

                matches.append(student)

        if not matches:

            messagebox.showerror(
                "Not Found",
                "No matching student was found."
            )

            return

        search_window.destroy()

        # If exactly one match
        if len(matches) == 1:

            student = matches[0]

            confirm = messagebox.askyesno(
                "Confirm Delete",
                f"Are you sure you want to delete:\n\n"
                f"{student['name']} ({student['number']})?"
            )

            if confirm:

                students.remove(student)

                if save_students():

                    messagebox.showinfo(
                        "Success",
                        "Student deleted successfully."
                    )

                    view_all_students()

            return

        # Multiple matching names
        selection_window = tk.Toplevel(window)

        selection_window.title("Select Student")

        selection_window.geometry("400x300")

        tk.Label(
            selection_window,
            text="Select Student to Delete",
            font=("Arial", 14, "bold")
        ).pack(pady=15)

        selected = tk.StringVar()

        for student in matches:

            tk.Radiobutton(
                selection_window,
                text=f"{student['name']} ({student['number']})",
                variable=selected,
                value=student["number"]
            ).pack(anchor=tk.W, padx=40, pady=5)

        def delete_selected():

            number = selected.get()

            if number == "":
                return

            for student in students:

                if student["number"] == number:

                    confirm = messagebox.askyesno(
                        "Confirm Delete",
                        f"Are you sure you want to delete:\n\n"
                        f"{student['name']} ({student['number']})?"
                    )

                    if confirm:

                        students.remove(student)

                        if save_students():

                            messagebox.showinfo(
                                "Success",
                                "Student deleted successfully."
                            )

                            selection_window.destroy()

                            view_all_students()

                    return

        tk.Button(
            selection_window,
            text="Delete Student",
            width=20,
            command=delete_selected
        ).pack(pady=15)

    tk.Button(
        search_window,
        text="Search",
        width=15,
        command=search
    ).pack(pady=10)

# 8. Update a student record

def update_student():

    search_window = tk.Toplevel(window)

    search_window.title("Update Student")

    search_window.geometry("400x250")

    search_window.resizable(False, False)

    tk.Label(
        search_window,
        text="Update Student",
        font=("Arial", 14, "bold")
    ).pack(pady=15)

    tk.Label(
        search_window,
        text="Enter student name or number:"
    ).pack()

    search_entry = tk.Entry(
        search_window,
        width=30
    )

    search_entry.pack(pady=10)

    def search():

        search_value = search_entry.get().strip().lower()

        matches = []

        for student in students:

            if (
                student["number"].lower() == search_value
                or student["name"].lower() == search_value
            ):

                matches.append(student)

        if not matches:

            messagebox.showerror(
                "Not Found",
                "No matching student was found."
            )

            return

        search_window.destroy()

        if len(matches) == 1:

            open_update_window(matches[0])

        else:

            # Multiple students with same name
            selection_window = tk.Toplevel(window)

            selection_window.title("Select Student")

            selection_window.geometry("400x300")

            tk.Label(
                selection_window,
                text="Select Student to Update",
                font=("Arial", 14, "bold")
            ).pack(pady=15)

            selected = tk.StringVar()

            for student in matches:

                tk.Radiobutton(
                    selection_window,
                    text=f"{student['name']} ({student['number']})",
                    variable=selected,
                    value=student["number"]
                ).pack(anchor=tk.W, padx=40, pady=5)

            def choose():

                number = selected.get()

                if number == "":
                    return

                for student in students:

                    if student["number"] == number:

                        selection_window.destroy()

                        open_update_window(student)

                        return

            tk.Button(
                selection_window,
                text="Select",
                width=15,
                command=choose
            ).pack(pady=15)

    tk.Button(
        search_window,
        text="Search",
        width=15,
        command=search
    ).pack(pady=10)

# Update student window

def open_update_window(student):

    update_window = tk.Toplevel(window)

    update_window.title("Update Student Record")

    update_window.geometry("400x450")

    update_window.resizable(False, False)

    tk.Label(
        update_window,
        text="Update Student Record",
        font=("Arial", 14, "bold")
    ).pack(pady=15)

    # Name
    tk.Label(
        update_window,
        text="Student Name:"
    ).pack()

    name_entry = tk.Entry(
        update_window,
        width=30
    )

    name_entry.insert(0, student["name"])

    name_entry.pack(pady=5)

    # Coursework 1
    tk.Label(
        update_window,
        text="Coursework Mark 1 (/20):"
    ).pack()

    mark1_entry = tk.Entry(
        update_window,
        width=30
    )

    mark1_entry.insert(0, student["mark1"])

    mark1_entry.pack(pady=5)

    # Coursework 2
    tk.Label(
        update_window,
        text="Coursework Mark 2 (/20):"
    ).pack()

    mark2_entry = tk.Entry(
        update_window,
        width=30
    )

    mark2_entry.insert(0, student["mark2"])

    mark2_entry.pack(pady=5)

    # Coursework 3
    tk.Label(
        update_window,
        text="Coursework Mark 3 (/20):"
    ).pack()

    mark3_entry = tk.Entry(
        update_window,
        width=30
    )

    mark3_entry.insert(0, student["mark3"])

    mark3_entry.pack(pady=5)

    # Exam
    tk.Label(
        update_window,
        text="Exam Mark (/100):"
    ).pack()

    exam_entry = tk.Entry(
        update_window,
        width=30
    )

    exam_entry.insert(0, student["exam"])

    exam_entry.pack(pady=5)

    def update_record():

        name = name_entry.get().strip()

        if name == "":

            messagebox.showerror(
                "Error",
                "Student name cannot be empty."
            )

            return

        try:

            mark1 = int(mark1_entry.get())

            mark2 = int(mark2_entry.get())

            mark3 = int(mark3_entry.get())

            exam = int(exam_entry.get())

        except ValueError:

            messagebox.showerror(
                "Error",
                "All marks must be numbers."
            )

            return

        if not (
            0 <= mark1 <= 20
            and 0 <= mark2 <= 20
            and 0 <= mark3 <= 20
            and 0 <= exam <= 100
        ):

            messagebox.showerror(
                "Error",
                "Marks are outside their allowed ranges."
            )

            return

        # Update the student's data
        student["name"] = name

        student["mark1"] = mark1

        student["mark2"] = mark2

        student["mark3"] = mark3

        student["exam"] = exam

        # Recalculate results
        student["coursework"] = (
            mark1 + mark2 + mark3
        )

        student["total"] = (
            student["coursework"] + exam
        )

        student["percentage"] = (
            student["total"] / 160 * 100
        )

        student["grade"] = calculate_grade(
            student["percentage"]
        )

        # Save changes
        if save_students():

            messagebox.showinfo(
                "Success",
                "Student record updated successfully."
            )

            update_window.destroy()

            view_all_students()

    tk.Button(
        update_window,
        text="Update Student",
        width=20,
        command=update_record
    ).pack(pady=20)

# Clear results area

def clear_results():

    display_results(
        "Select an option from the menu to view student records."
    )

# Quit application

def quit_app():

    window.destroy()

# Main window
window = tk.Tk()
window.title("Student Marks Management System")
window.geometry("1280x720")
window.resizable(False, False)

# Colour palette and fonts
BG = "#0f172a"
PANEL = "#1e293b"
DISPLAY = "#111827"
ACCENT = "#3b82f6"
ACCENT_HOVER = "#2563eb"
TEXT = "#f8fafc"
MUTED = "#cbd5e1"
FONT = ("Segoe UI", 10)
HEADING_FONT = ("Segoe UI", 15, "bold")

window.configure(bg=BG)

# Rounded canvas buttons
def create_rounded_button(parent, text, command, width=340, height=44,
                          colour=ACCENT):
    button = tk.Canvas(
        parent, width=width, height=height,
        bg=parent.cget("bg"), highlightthickness=0, bd=0,
        cursor="hand2"
    )

    def draw(fill):
        button.delete("all")
        radius = 14
        points = [
            radius, 0, width-radius, 0, width, 0,
            width, radius, width, height-radius, width, height,
            width-radius, height, radius, height, 0, height,
            0, height-radius, 0, radius, 0, 0
        ]
        button.create_polygon(
            points, smooth=True, splinesteps=24,
            fill=fill, outline=fill
        )
        button.create_text(
            width / 2, height / 2, text=text,
            fill=TEXT, font=("Segoe UI", 10, "bold")
        )

    draw(colour)
    button.bind("<Enter>", lambda event: draw(ACCENT_HOVER))
    button.bind("<Leave>", lambda event: draw(colour))
    button.bind("<Button-1>", lambda event: command())
    return button


students = load_students()

title_label = tk.Label(
    window,
    text="Student Marks Management System",
    font=("Segoe UI", 22, "bold"),
    bg=BG,
    fg=TEXT
)
title_label.pack(pady=(22, 12))

content_frame = tk.Frame(window, bg=BG)
content_frame.pack(fill=tk.BOTH, expand=True, padx=24, pady=12)

menu_frame = tk.Frame(
    content_frame, bg=PANEL, padx=18, pady=18
)
menu_frame.pack(side=tk.LEFT, anchor=tk.N, padx=(0, 16), pady=5)

menu_label = tk.Label(
    menu_frame,
    text="MAIN MENU",
    font=HEADING_FONT,
    bg=PANEL,
    fg=TEXT
)
menu_label.pack(pady=(4, 18))

button_options = [
    ("1.  View all student records", view_all_students),
    ("2.  View individual student record", view_individual_student),
    ("3.  Show student with highest total score", view_highest_student),
    ("4.  Show student with lowest total score", view_lowest_student),
    ("5.  Sort student records", sort_students),
    ("6.  Add a student record", add_student),
    ("7.  Delete a student record", delete_student),
    ("8.  Update a student record", update_student)
]

for button_text, command in button_options:
    create_rounded_button(
        menu_frame, button_text, command, width=370
    ).pack(pady=6)

results_frame = tk.Frame(
    content_frame, bg=PANEL, padx=18, pady=18
)
results_frame.pack(
    side=tk.LEFT, fill=tk.BOTH, expand=True, padx=0, pady=5
)

results_label = tk.Label(
    results_frame,
    text="STUDENT RESULTS",
    font=HEADING_FONT,
    bg=PANEL,
    fg=TEXT
)
results_label.pack(pady=(4, 14))

display_frame = tk.Frame(results_frame, bg=DISPLAY)
display_frame.pack(fill=tk.BOTH, expand=True)

results_box = tk.Text(
    display_frame,
    width=75,
    height=27,
    font=("Consolas", 10),
    wrap=tk.WORD,
    state=tk.DISABLED,
    bg=DISPLAY,
    fg=MUTED,
    insertbackground=TEXT,
    selectbackground=ACCENT,
    relief=tk.FLAT,
    padx=16,
    pady=14,
    borderwidth=0,
    yscrollcommand=None
)

scrollbar = tk.Scrollbar(
    display_frame,
    orient=tk.VERTICAL,
    command=results_box.yview,
    bg=PANEL,
    troughcolor=DISPLAY,
    activebackground=ACCENT,
    relief=tk.FLAT,
    borderwidth=0
)
results_box.configure(yscrollcommand=scrollbar.set)

results_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

bottom_frame = tk.Frame(results_frame, bg=PANEL)
bottom_frame.pack(pady=(16, 2))

create_rounded_button(
    bottom_frame, "Clear Results", clear_results, width=155, height=40
).pack(side=tk.LEFT, padx=8)

create_rounded_button(
    bottom_frame, "Quit", quit_app, width=120, height=40,
    colour="#475569"
).pack(side=tk.LEFT, padx=8)

display_results(
    "Select an option from the menu to view student records."
)

window.mainloop()
