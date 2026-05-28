import tkinter
import math

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
thick = ""
timer = None

# ---------------------------- TIMER RESET ------------------------------- #
def reset():
    global reps
    global thick
    window.after_cancel(timer)
    reps = 0
    thick = ""
    canvas.itemconfig(timer_text, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
    text_label.config(text="Timer", fg=GREEN, font=(FONT_NAME, 40, "bold"), bg=YELLOW)
    check.config(text= "",fg=GREEN,bg=YELLOW)

# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps
    work_min_secs = WORK_MIN * 60
    short_brk_secs = SHORT_BREAK_MIN * 60
    long_brk_secs = LONG_BREAK_MIN * 60

    reps += 1
    if reps in [1, 3, 5, 7]:
        text_label.config(text="Work", fg=GREEN, font=(FONT_NAME, 40, "bold"), bg=YELLOW)
        count_down(work_min_secs)
    elif reps in [2, 4, 6]:
        text_label.config(text="Break", fg=PINK, font=(FONT_NAME, 40, "bold"), bg=YELLOW)
        count_down(short_brk_secs)
    elif reps == 8:
        text_label.config(text="Break", fg=RED, font=(FONT_NAME, 40, "bold"), bg=YELLOW)
        count_down(long_brk_secs)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):
    count_min = math.floor(count / 60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(timer_text, text =f"{count_min}:{count_sec}")
    global timer
    if count > 0:
        timer = window.after(1000, count_down, count -1)
    else:
        global reps

        tick = "✔️"
        print(reps)
        if reps % 2 == 0:
            global thick
            thick += tick
            check.config(text=(thick))
        start_timer()

# ---------------------------- UI SETUP ------------------------------- #
# WINDOW
window = tkinter.Tk()
window.title("My work App")
window.config(padx=100, pady=50, bg=YELLOW)

# TIMER TEXT
text_label = tkinter.Label(text="Timer", fg=GREEN, font=(FONT_NAME, 40, "bold"), bg=YELLOW)
text_label.grid(row=0, column=1)

# CANVAS FOR IMAGE
canvas = tkinter.Canvas(width = 200, height=224, bg=YELLOW, highlightthickness=0)
my_img = tkinter.PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=my_img)
timer_text = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=1, row=1)

# BUTTONS

# START BUTTON
start_button = tkinter.Button(text="Start",  highlightthickness=0, command=start_timer)
start_button.grid(row=2, column=0)

# RESET BUTTON
reset_button = tkinter.Button(text="Reset",  highlightthickness=0, command=reset)
reset_button.grid(row=2, column=2)

# CHECKS
check = tkinter.Label(fg=GREEN,bg=YELLOW)
check.grid(row=3, column=1)





window.mainloop()