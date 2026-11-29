# Exercise 3 Codelab 2
from tkinter import *
from tkinter import messagebox, simpledialog
import os

FILE = "studentMarks.txt"# name of the text file with the student marks

#Created to store colors intead of constantly applying colors always.
BG        = "#1f4d2e"      # dark forest green (main background)
BG_DARK   = "#173a22"      # slightly darker (panels / text area)
BG_LIGHT  = "#2a6440"      # lighter green (buttons)
ACCENT    = "#c8e6c9"      # pale green (extension buttons)
FIELD_BG  = "#e8f5e9"      # pale off-white for entry fields

students = []# will hold each student as [code, name, c1, c2, c3, exam]


#Function Keys Section
def totalMarks(s): #Adds up the three coursework marks and the exam mark for one student
    return s[2] + s[3] + s[4] + s[5]


def overallPercentage(s): #Turns the total into a percentage, since the potential total is 160 marks
    return totalMarks(s) / 160 * 100


def grade(p): #Checks the percentage against the grade boundaries from the brief
    if p >= 70: return 'A' #70% or above is an A
    if p >= 60: return 'B' #60-69% is a B
    if p >= 50: return 'C' #50-59% is a C
    if p >= 40: return 'D' #40-49% is a D
    return 'F'             #anything under 40% is an F


def displayStudentDetails(s): #Builds the whole record block for one student so every menu item shows the same format
    return (f"Name: {s[1]}\n"
            f"Student Number: {s[0]}\n"
            f"Total Coursework: {s[2]+s[3]+s[4]}/60\n"
            f"Exam Mark: {s[5]}/100\n"
            f"Overall Percentage: {overallPercentage(s):.2f}%\n"
            f"Grade: {grade(overallPercentage(s))}\n"
            f"{'-'*40}\n")


def say(msg):#Locks the text widget, clears it, writes the new message, then locks it again
    output.config(state="normal")
    output.delete("1.0", END)
    output.insert(END, msg)
    output.config(state="disabled")


def refreshListbox():#Clears the listbox then rebuilds it from the students list
    studentList.delete(0, END)
    for s in students:
        studentList.insert(END, f"{s[0]}  {s[1]}")


def onSelect(event):#When the user clicks a name on the left, show that student's record on the right
    sel = studentList.curselection()
    if sel:
        say(displayStudentDetails(students[sel[0]]))


def findStudentByNumber():#Always asks for a student number and returns that record (or None)
    n = simpledialog.askinteger("Select Student", "Enter student number:")
    if n is None:
        return None
    for s in students:
        if s[0] == n:
            return s
    messagebox.showerror("Not found", f"No student with number {n}.")
    return None


def pickStudent():#Uses the highlighted student if there is one; otherwise asks for a number
    sel = studentList.curselection()
    if sel:
        return students[sel[0]]
    return findStudentByNumber()


def save():#Rewrites studentMarks.txt so any add/delete/update/sort is reflected in the file
    with open(FILE, "w") as f:
        f.write(f"{len(students)}\n") #first line is always the number of students
        for s in students:
            f.write(",".join(map(str, s)) + "\n")


def load():#Reads studentMarks.txt on startup and turns each line into a list of values
    global students
    if not os.path.isfile(FILE):
        say(f"'{FILE}' not found.\n"
            "Place it in the same folder as this script and restart.")
        return
    with open(FILE) as f:
        lines = [l.strip() for l in f if l.strip()]
    students = []
    for line in lines[1:]: #skip the first line (the count)
        p = [x.strip() for x in line.split(",")]
        if len(p) == 6:
            students.append([int(p[0]), p[1]] + [int(x) for x in p[2:]])
    refreshListbox()
    viewAll()


#Main Functions for each button used for the Student manager
def viewAll(): #Menu 1: prints every student then the class summary underneath
    if not students:
        say("No students loaded."); return
    out = "".join(displayStudentDetails(s) for s in students)
    avg = sum(overallPercentage(s) for s in students) / len(students)
    say(out + f"\nNumber of students: {len(students)}\n"
              f"Average percentage: {avg:.2f}%")


def viewOne(): #Menu 2: always asks for a student number, then shows that record
    s = findStudentByNumber()
    if s:
        say(displayStudentDetails(s))


def highest(): #Menu 3: finds the student with the biggest total and prints them
    if not students:
        messagebox.showinfo("Empty", "No students loaded."); return
    say("HIGHEST SCORING STUDENT\n\n" + displayStudentDetails(max(students, key=totalMarks)))


def lowest(): #Menu 4: finds the student with the smallest total and prints them
    if not students:
        messagebox.showinfo("Empty", "No students loaded."); return
    say("LOWEST SCORING STUDENT\n\n" + displayStudentDetails(min(students, key=totalMarks)))


#Extension problem: Additional function for buttons to call out
def askSortOrder(): #Opens a small window with radio buttons for ascending / descending
    choice = {"order": None}   # small dict so nested funcs can share state

    win = Toplevel(root)
    win.title("Sort Students")
    win.geometry("320x180")
    win.config(bg=BG)
    win.transient(root)
    win.grab_set()

    Label(win, text="Choose sort order:", font=("Tahoma", 14, "bold"),
          bg=BG, fg="white").pack(pady=(15, 10))

    order = StringVar(value="ascending")   # default selection

    Radiobutton(win, text="Ascending (low -> high)", variable=order, value="ascending", font=("Tahoma", 11), bg=BG, fg="white", selectcolor=BG_DARK, activebackground=BG, activeforeground="white", highlightthickness=0, borderwidth=0, anchor="w").pack(fill="x", padx=30, pady=2)

    Radiobutton(win, text="Descending (high -> low)", variable=order, value="descending", font=("Tahoma", 11), bg=BG, fg="white", selectcolor=BG_DARK, activebackground=BG, activeforeground="white", highlightthickness=0, borderwidth=0, anchor="w").pack(fill="x", padx=30, pady=2)

    def confirm():
        choice["order"] = order.get()
        win.destroy()

    def cancel():
        win.destroy()

    btns = Frame(win, bg=BG)
    btns.pack(pady=15)
    Button(btns, text="Sort", command=confirm, bg=ACCENT, fg="black", activebackground=BG_LIGHT, activeforeground="black", relief="flat", bd=0, highlightthickness=0, width=10).pack(side="left", padx=5)
    Button(btns, text="Cancel", command=cancel, bg=BG_LIGHT, fg="black", activebackground=ACCENT, activeforeground=BG_DARK, relief="flat", bd=0, highlightthickness=0, width=10).pack(side="left", padx=5)

    root.wait_window(win)
    return choice["order"]


def sortRecords(): #Menu 5: asks order with radio buttons, sorts by percentage, saves, redraws
    if not students:
        return
    order = askSortOrder()
    if order is None:
        return   # user cancelled
    students.sort(key=overallPercentage, reverse=(order == "descending"))
    save()
    refreshListbox()
    viewAll()


def addStudent(): #Menu 6: opens a single form window to enter all fields then saves
    form = Toplevel(root)
    form.title("Add Student")
    form.geometry("360x380")
    form.config(bg=BG)
    form.transient(root)
    form.grab_set()

    Label(form, text="Add New Student", font=("Tahoma", 16, "bold"),
          bg=BG, fg="white").pack(pady=(15, 10))

    fields = {}   # store the entry widgets by name

    labels = [
        ("code", "Student Number (1000-9999):"),
        ("name", "Name:"),
        ("c1",   "Coursework 1 (0-20):"),
        ("c2",   "Coursework 2 (0-20):"),
        ("c3",   "Coursework 3 (0-20):"),
        ("exam", "Exam Mark (0-100):"),
    ]

    f = Frame(form, bg=BG)
    f.pack(padx=20, pady=5, fill="x")

    for i, (key, text) in enumerate(labels):
        Label(f, text=text, bg=BG, fg="white", font=("Tahoma", 10), anchor="w").grid(row=i, column=0, sticky="w", pady=4)
        e = Entry(f, font=("Tahoma", 10), bg=FIELD_BG, fg="black", relief="flat", highlightthickness=0, width=20)
        e.grid(row=i, column=1, padx=(10, 0), pady=4)
        fields[key] = e

    fields["code"].focus_set()

    def submit():
        try:
            code = int(fields["code"].get())
            c1   = int(fields["c1"].get())
            c2   = int(fields["c2"].get())
            c3   = int(fields["c3"].get())
            exam = int(fields["exam"].get())
            name = fields["name"].get().strip()
        except ValueError:
            messagebox.showerror("Invalid", "Numbers must be whole numbers.", parent=form)
            return

        if not (1000 <= code <= 9999):
            messagebox.showerror("Invalid", "Student number must be 1000-9999.", parent=form); return
        if not name:
            messagebox.showerror("Invalid", "Name cannot be empty.", parent=form); return
        for c in (c1, c2, c3):
            if not (0 <= c <= 20):
                messagebox.showerror("Invalid", "Coursework marks must be 0-20.", parent=form); return
        if not (0 <= exam <= 100):
            messagebox.showerror("Invalid", "Exam mark must be 0-100.", parent=form); return

        students.append([code, name, c1, c2, c3, exam])
        save()
        refreshListbox()
        viewAll()
        form.destroy()

    def cancel():
        form.destroy()

    btns = Frame(form, bg=BG)
    btns.pack(pady=15)
    Button(btns, text="Add Student", command=submit, bg=ACCENT, fg="black", activebackground=BG_LIGHT, activeforeground="black", relief="flat", bd=0, highlightthickness=0, width=12).pack(side="left", padx=5)
    Button(btns, text="Cancel", command=cancel, bg=BG_LIGHT, fg="black", activebackground=ACCENT, activeforeground=BG_DARK, relief="flat", bd=0, highlightthickness=0, width=12).pack(side="left", padx=5)

    form.bind("<Return>", lambda e: submit())
    root.wait_window(form)


def deleteStudent(): #Menu 7: picks a student, confirms, removes them and saves
    s = pickStudent()
    if s and messagebox.askyesno("Delete", f"Delete {s[1]} ({s[0]})?"):
        students.remove(s)
        save()
        refreshListbox()
        viewAll()


def updateStudent(): #Menu 8: opens a form pre-filled with the selected student's data, but the ID is locked
    s = pickStudent()
    if not s:
        return

    form = Toplevel(root)
    form.title("Update Student")
    form.geometry("360x380")
    form.config(bg=BG)
    form.transient(root)
    form.grab_set()

    Label(form, text="Update Student", font=("Tahoma", 16, "bold"), bg=BG, fg="white").pack(pady=(15, 10))

    fields = {}   # store the entry widgets by name

    # (key, label, current value, editable?)
    rows = [
        ("code", "Student Number:",                  str(s[0]), False),
        ("name", "Name:",                            s[1],      True),
        ("c1",   "Coursework 1 (0-20):",             str(s[2]), True),
        ("c2",   "Coursework 2 (0-20):",             str(s[3]), True),
        ("c3",   "Coursework 3 (0-20):",             str(s[4]), True),
        ("exam", "Exam Mark (0-100):",               str(s[5]), True),
    ]

    f = Frame(form, bg=BG)
    f.pack(padx=20, pady=5, fill="x")

    for i, (key, text, value, editable) in enumerate(rows):
        Label(f, text=text, bg=BG, fg="white", font=("Tahoma", 10), anchor="w").grid(row=i, column=0, sticky="w", pady=4)
        e = Entry(f, font=("Tahoma", 10), bg=FIELD_BG, fg="black", relief="flat", highlightthickness=0, width=20)
        e.insert(0, value)
        e.grid(row=i, column=1, padx=(10, 0), pady=4)
        if not editable:
            e.config(state="disabled", disabledbackground=BG_DARK,
                     disabledforeground="white")# ID looks greyed out
        fields[key] = e

    fields["name"].focus_set()

    def submit():
        try:
            c1   = int(fields["c1"].get())
            c2   = int(fields["c2"].get())
            c3   = int(fields["c3"].get())
            exam = int(fields["exam"].get())
            name = fields["name"].get().strip()
        except ValueError:
            messagebox.showerror("Invalid", "Numbers must be whole numbers.", parent=form)
            return

        if not name:
            messagebox.showerror("Invalid", "Name cannot be empty.", parent=form); return
        for c in (c1, c2, c3):
            if not (0 <= c <= 20):
                messagebox.showerror("Invalid", "Coursework marks must be 0-20.", parent=form); return
        if not (0 <= exam <= 100):
            messagebox.showerror("Invalid", "Exam mark must be 0-100.", parent=form); return

        # update the student in place — ID is not touched
        s[1] = name
        s[2] = c1
        s[3] = c2
        s[4] = c3
        s[5] = exam

        save()
        refreshListbox()
        viewAll()
        form.destroy()

    def cancel():
        form.destroy()

    btns = Frame(form, bg=BG)
    btns.pack(pady=15)
    Button(btns, text="Save Changes", command=submit, bg=ACCENT, fg="black", activebackground=BG_LIGHT, activeforeground="black", relief="flat", bd=0, highlightthickness=0, width=12).pack(side="left", padx=5)
    Button(btns, text="Cancel", command=cancel, bg=BG_LIGHT, fg="black", activebackground=ACCENT, activeforeground=BG_DARK, relief="flat", bd=0, highlightthickness=0, width=12).pack(side="left", padx=5)

    form.bind("<Return>", lambda e: submit())
    root.wait_window(form)


def destroy(): #Asks before closing the app
    answer = messagebox.askyesno("Exit", "Would you like to close the app?")
    if answer:
        root.destroy()


#Set output window
root = Tk()
root.title("Student Manager")
root.geometry("1000x680")
root.minsize(700, 500)
root.config(bg=BG)

#A title label shown at the center top on the application
Label(root, text="Student Manager", font=("Tahoma", 22, "bold"),bg=BG, fg="white").pack(pady=(10, 0))

# A container for the buttons
bar = Frame(root, bg=BG)
bar.pack(fill="x", padx=8, pady=6)

main_buttons = [
    ("1. View All Students", viewAll),
    ("2. View Individual Student Record", viewOne),
    ("3. Highest Graded Student",  highest),
    ("4. Lowest Graded Student",   lowest),
]
extension_buttons = [
    ("5. Sort Students", sortRecords),
    ("6. Add Students", addStudent),
    ("7. Delete Student Data", deleteStudent),
    ("8. Update Student Data", updateStudent),
]

#A label to display functionalities for the student manager
Label(bar, text="Functionalities:", fg="white", bg=BG, anchor="w", font=("Arial", 9, "bold")).grid(row=0, column=0, columnspan=4, sticky="w", padx=4)

#The area for which the buttons will be placed on display
for col, (label, cmd) in enumerate(main_buttons):
    bar.columnconfigure(col, weight=1, uniform="btn")
    Button(bar, text=label, command=cmd, bg=BG_LIGHT, fg="black", activebackground=ACCENT, activeforeground=BG_DARK, relief="flat", bd=0, highlightthickness=0).grid(row=1, column=col, sticky="ew", padx=2, pady=2)

#Another label that displays the extension problem
Label(bar, text="Extension:", fg="white", bg=BG, anchor="w", font=("Arial", 9, "bold")).grid(row=2, column=0, columnspan=4, sticky="w", padx=4, pady=(8, 0))

#The extension problem buttons to be displayed in a column for the user to interact with
for col, (label, cmd) in enumerate(extension_buttons):
    Button(bar, text=label, command=cmd, bg=ACCENT, fg="black", activebackground=BG_LIGHT, activeforeground="black", relief="flat", bd=0, highlightthickness=0).grid(row=3, column=col, sticky="ew", padx=2, pady=2)

#Split plane: referenced from: https://www.tutorialspoint.com/python/tk_panedwindow.htm
pane = PanedWindow(root, orient="horizontal", bg=BG)
pane.pack(fill="both", expand=True, padx=8, pady=(0, 4))

left = Frame(pane, bg=BG)#a frame that displays students number along with their name
Label(left, text="Students", anchor="w", bg=BG, fg="white").pack(fill="x")
studentList = Listbox(left, font=("Courier", 10), bg=BG_DARK, fg="white", selectbackground=ACCENT, selectforeground="black", highlightthickness=0, bd=0)
studentList.pack(fill="both", expand=True)
studentList.bind("<<ListboxSelect>>", onSelect)
pane.add(left, minsize=280)

right = Frame(pane, bg=BG)#Another pane but on the right that shows student details
Label(right, text="Details", anchor="w", bg=BG, fg="white").pack(fill="x")
output = Text(right, font=("Courier", 10), wrap="word", bg=BG_DARK, fg="white", insertbackground="white", highlightthickness=0, bd=0)
output.pack(fill="both", expand=True)
output.config(state="disabled")
pane.add(right, minsize=450)

#An extra button made at the bottom right to exit app for convenience
bottom = Frame(root, bg=BG)
bottom.pack(fill="x", padx=8, pady=(0, 8))
Button(bottom, text="Quit", command=destroy, bg=BG_LIGHT, fg="black", activebackground=ACCENT, activeforeground=BG_DARK, relief="flat", bd=0, highlightthickness=0, width=12).pack(side="right")

# ---- Automatic load on startup ----
load()

root.mainloop()
