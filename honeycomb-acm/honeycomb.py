import tkinter as tk
import math
import random
from tkinter import messagebox
from tkinter import simpledialog

# ---------- LETTER QUESTIONS AND ANSWERS ----------
LETTER_QA = {
    "a": [
        ("What does ALU stand for?", "Arithmetic"),
        ("What is the first letter of ASCII?", "A"),
        ("What does API stand for?", "Application"),
        ("What device connects to the internet?", "Adapter"),
        ("What does AI stand for?", "Artificial")
    ],
    "b": [
        ("What do we call an error in a program?", "Bug"),
        ("What is binary made of?", "Bits"),
        ("What device stores data in case of failure?", "Backup"),
        ("What does BIOS stand for?", "Basic"),
        ("What key removes text?", "Backspace")
    ],
    "c": [
        ("What does C in CPU stand for?", "Central"),
        ("What programming language starts with C?", "C"),
        ("What stores temporary data?", "Cache"),
        ("What does CTRL+C do?", "Copy"),
        ("What is a computer brain called?", "CPU")
    ],
    "d": [
        ("What is stored on a hard disk?", "Data"),
        ("What does D in DNS stand for?", "Domain"),
        ("What is used to store files?", "Drive"),
        ("What type of cyber attack floods servers?", "DDoS"),
    ],
    "e": [
        ("What does e in email stand for?", "Electronic"),
        ("What is an executable program?", "Exe"),
        ("What does E in EOF mean?", "End"),
        ("What is the Microsoft main browser called?", "Edge"),
    ],
    "f": [
        ("What does F in FAQ stand for?", "Frequently"),
        ("What stores data?", "Files"),
        ("What is a loop type?", "For"),
        ("What key searches text?", "Find"),
        ("What controls low-level hardware?", "Firmware")
    ],
    "g": [
        ("What do we call a user interface type?", "GUI"),
        ("What does G in GPU stand for?", "Graphics"),
        ("What is used to render games?", "GPU"),
        ("What is the most known search engine?", "Google"),
        ("What stores project versions?", "Git")
    ],
    "h": [
        ("What does software run on?", "Hardware"),
        ("What does H in HTML stand for?", "Hypertext"),
        ("Which data structure heapsort uses?", "Heap"),
        ("What connects devices in a network?", "Hub"),
        ("What data structure uses key-value pairs?", "Hash")
    ],
    "i": [
        ("What does IP stand for?", "Internet"),
        ("What is a conditional statement?", "If"),
        ("What stores numbers in code?", "Integer"),
        ("What is an image symbol called?", "Icon"),
        ("What provides internet service?", "ISP")
    ],
    "j": [
        ("Which programming language runs on JVM?", "Java"),
        ("What runs Java bytecode?", "JVM"),
        ("What format stores data with braces?", "JSON"),
        ("What is a Java file extension?", "Java"),
        ("What tool develops Java apps?", "JDK")
    ],
    "k": [
        ("What comes after byte?", "Kilobyte"),
        ("What device is used to type?", "Keyboard"),
        ("What is a security input called?", "Key"),
        ("What does the kernel manage?", "Kernel"),
        ("What does the parent process do to the child after the process?", "kill")
    ],
    "l": [
        ("What does LAN stand for?", "Local"),
        ("Fill in the blank: ____ gates", "Logic"),
        ("What stores system events?", "Log"),
        ("What OS starts with L?", "Linux"),
        ("What loads the OS?", "Loader")
    ],
    "m": [
        ("What does RAM store?", "Memory"),
        ("What is the mainboard called?", "Motherboard"),
        ("What unit measures frequency?", "MHz"),
        ("What controls the pointer?", "Mouse"),
        ("What stores media files?", "Media")
    ],
    "n": [
        ("What does the N in OS stand for?", "Operating"),
        ("What is half a byte?", "nibble"),
        ("What does null mean?", "Nothing"),
        ("What allows connection between computers from anywhere?", "Network"),
        ("What links devices?", "Network")
    ],
    "o": [
        ("What does OS stand for?", "Operating"),
        ("What opens a file?", "Open"),
        ("What is system software?", "Operating"),
        ("What is the O in OOP?", "Object"),
        ("What is the unit to measure resistance?", "ohm")
    ],
    "p": [
        ("What does PC stand for?", "Personal"),
        ("What is a CPU task called?", "Process"),
        ("What programming language uses .py?", "Python"),
        ("What protects accounts?", "Password"),
        ("What does print show?", "Output")
    ],
    "q": [
        ("What stores tasks to execute?", "Queue"),
        ("What is a database request called?", "Query"),
        ("What does QoS manage?", "Quality"),
        ("What structure follows FIFO?", "Queue"),
        ("What does SQL perform?", "Query")
    ],
    "r": [
        ("What does RAM stand for?", "Random"),
        ("What stores temporary data?", "RAM"),
        ("What restarts a computer?", "Reboot"),
        ("What is read only memory?", "ROM"),
        ("What reads data?", "Read"),
        ("What language is R?", "R")
    ],
    "s": [
        ("What does SQL stand for?", "Structured"),
        ("What protects data?", "Security"),
        ("What stores data permanently?", "Storage"),
        ("What runs programs?", "System"),
        ("What is a data structure type?", "Stack")
    ],
    "t": [
        ("What does TCP stand for?", "Transmission"),
        ("What executes tasks?", "Thread"),
        ("What tests software?", "Test"),
        ("What does terminal handle?", "Text"),
        ("What tracks bugs?", "Tracker")
    ],
    "u": [
        ("What does UI stand for?", "User"),
        ("What is a system operator?", "User"),
        ("What portable storage uses flash?", "USB"),
        ("What installs improvements?", "Update"),
        ("What identifies devices?", "UUID")
    ],
    "v": [
        ("What stores project history?", "Version"),
        ("What is a fake environment called?", "Virtual"),
        ("What runs virtual machines?", "Virtual"),
        ("What stores values?", "Variable"),
        ("What does VPN stand for?", "Virtual")
    ],
    "w": [
        ("What does WWW stand for?", "World"),
        ("What operating system is Windows?", "Windows"),
        ("What displays web pages?", "Web"),
        ("What language runs websites?", "Web"),
        ("What connects without cables?", "Wireless")
    ],
    "y": [
        ("What markup format uses indentation?", "YAML"),
        ("What does YAML store?", "YAML"),
        ("What measures time?", "Year"),
        ("What type of file is YAML?", "YAML"),
        ("What means affirmative?", "Yes")
    ],
    "z": [
        ("What compresses files?", "Zip"),
        ("What file extension compresses data?", "Zip"),
        ("What axis shows depth?", "Z"),
        ("What is a compressed folder called?", "Zip"),
        ("What extracts archives?", "Zip")
    ]
}

# ---------- HEX GEOMETRY ----------
def hex_points(cx, cy, r):
    points = []
    for i in range(6):
        angle = math.pi / 3 * i
        points.append(cx + r * math.cos(angle))
        points.append(cy + r * math.sin(angle))
    return points

# ---------- WINDOW & LAYOUT ----------
root = tk.Tk()
root.title("Honeycomb Letter Picker")

BASE_W, BASE_H = 1000, 700
BASE_R = 45

canvas = tk.Canvas(root, width=BASE_W, height=BASE_H, bg="#ff8c2a")
canvas.pack(side="bottom", expand=True, fill="both")

# toolbar
toolbar = tk.Frame(root)
toolbar.pack(side="top", pady=6)

name1 = tk.Entry(toolbar, width=15)
name1.insert(0, "Player 1")
name1.pack(side="left", padx=5)

name2 = tk.Entry(toolbar, width=15)
name2.insert(0, "Player 2")
name2.pack(side="left", padx=5)

turn_label = tk.Label(toolbar, font=("Arial", 12, "bold"))
turn_label.pack(side="left", padx=15)

score_label = tk.Label(toolbar, font=("Arial", 12, "bold"))
score_label.pack(side="left", padx=15)

# ---------- GRID SETTINGS ----------
ROWS, COLS = 5, 5

INITIAL_LETTERS = [
    ["a","b","c","d","e"],
    ["f","g","h","i","j"],
    ["k","l","m","n","o"],
    ["p","q","r","s","t"],
    ["u","v","w","z","y"]
]

letters = []
hex_items = {}
current_player = 1
score1 = 0
score2 = 0

# layout globals (computed)
R = BASE_R
DX = 1.5 * R
DY = math.sqrt(3) * R
grid_width = 0
grid_height = 0
start_x = 0
start_y = 0
_font_size = 14

# ---------- HELPERS ----------
def get_player_names():
    p1 = name1.get().strip() or "Player 1"
    p2 = name2.get().strip() or "Player 2"
    return p1, p2

def update_turn_label():
    global current_player
    p1, p2 = get_player_names()
    turn_label.config(text=f"Turn: {p1 if current_player == 1 else p2}")

def update_score_label():
    p1, p2 = get_player_names()
    score_label.config(text=f"{p1}: {score1} | {p2}: {score2}")

def reset_letters():
    global letters
    letters = [row[:] for row in INITIAL_LETTERS]

# ---------- LAYOUT / DRAW ----------
def compute_layout(width, height, margin=40, max_R=200):
    global R, DX, DY, grid_width, grid_height, start_x, start_y, _font_size
    if width <= 0 or height <= 0:
        return

    A = ((COLS - 1) * 1.5) + 2
    B = (((ROWS - 1) + 0.5) * math.sqrt(3)) + 2

    avail_w = max(10, width - 2 * margin)
    avail_h = max(10, height - 2 * margin)

    Rw = avail_w / A
    Rh = avail_h / B
    R_new = max(8, min(Rw, Rh, max_R))
    R = R_new

    DX = 1.5 * R
    DY = math.sqrt(3) * R

    grid_width = (COLS - 1) * DX + 2 * R
    grid_height = (ROWS - 1) * DY + DY / 2 + 2 * R

    start_x = (width - grid_width) / 2 + R
    start_y = (height - grid_height) / 2 + R

    _font_size = max(8, int(R * 0.6))

def draw_background():
    canvas.delete("bg")
    Wc = canvas.winfo_width()
    Hc = canvas.winfo_height()
    # decorative scaled polygons
    m = int(0.14 * min(Wc, Hc))
    b1 = m
    b2 = int(m * 1.7)
    canvas.create_polygon(0, 0, b1, 0, b2, Hc // 2, b1, Hc, 0, Hc, fill="#2fb34a", outline="", tags="bg")
    canvas.create_polygon(Wc, 0, Wc - b1, 0, Wc - b2, Hc // 2, Wc - b1, Hc, Wc, Hc, fill="#2fb34a", outline="", tags="bg")

def draw_grid():
    canvas.delete("hex")
    hex_items.clear()

    Wc = canvas.winfo_width()
    Hc = canvas.winfo_height()

    # ensure layout computed
    compute_layout(Wc, Hc)

    font_size = max(8, int(_font_size))
    outline_width = max(1, int(2 if R < 20 else 3))

    for r in range(ROWS):
        for c in range(COLS):
            letter = letters[r][c]
            if letter is None:
                continue

            x = start_x + c * DX
            y = start_y + r * DY
            if c % 2:
                y += DY / 2

            poly = canvas.create_polygon(hex_points(x, y, R), fill="white", outline="black", width=outline_width, tags="hex")
            txt = canvas.create_text(x, y, text=letter.upper(), font=("Arial", font_size, "bold"), tags="hex")
            hex_items[letter] = (poly, txt)

def on_canvas_configure(event):
    compute_layout(event.width, event.height)
    draw_background()
    draw_grid()

canvas.bind("<Configure>", on_canvas_configure)

# ---------- GAME LOGIC ----------
def show_winner_if_done():
    if hex_items:
        return
    p1_name, p2_name = get_player_names()
    if score1 > score2:
        messagebox.showinfo("Game Over", f"{p1_name} wins!\n\nFinal score:\n{p1_name}: {score1}\n{p2_name}: {score2}")
    elif score2 > score1:
        messagebox.showinfo("Game Over", f"{p2_name} wins!\n\nFinal score:\n{p1_name}: {score1}\n{p2_name}: {score2}")
    else:
        messagebox.showinfo("Game Over", f"It's a tie!\n\nFinal score:\n{p1_name}: {score1}\n{p2_name}: {score2}")

def random_select():
    global current_player, score1, score2

    if not hex_items:
        show_winner_if_done()
        return

    update_turn_label()

    keys = list(hex_items.keys())
    sequence = random.choices(keys, k=18)

    def animate(i=0):
        global current_player, score1, score2
        for h, _ in hex_items.values():
            canvas.itemconfig(h, fill="white")

        if i < len(sequence):
            if sequence[i] in hex_items:
                canvas.itemconfig(hex_items[sequence[i]][0], fill="#ffd966")
            root.after(80, animate, i + 1)
        else:
            if not hex_items:
                show_winner_if_done()
                return

            final = random.choice(list(hex_items.keys()))

            qa_list = LETTER_QA.get(final.lower(), [])
            if qa_list:
                question, answer = random.choice(qa_list)
            else:
                question, answer = "No question available.", "NO answer"

            p1_name, p2_name = get_player_names()
            asker_id = current_player
            asker_name = p1_name if asker_id == 1 else p2_name
            other_id = 2 if asker_id == 1 else 1
            other_name = p2_name if asker_id == 1 else p1_name

            def normalize(x):
                return (x or "").strip().lower()

            user_answer = simpledialog.askstring(f"{asker_name}'s Turn", f"Letter: {final.upper()}\nQuestion: {question}")

            def consume_letter(letter, delete_visual=False):
                if letter in hex_items:
                    poly, txt = hex_items[letter]
                    if delete_visual:
                        try:
                            canvas.delete(poly)
                            canvas.delete(txt)
                        except Exception:
                            pass
                    del hex_items[letter]
                for rr in range(ROWS):
                    for cc in range(COLS):
                        if letters[rr][cc] == letter:
                            letters[rr][cc] = None

            if normalize(user_answer) == normalize(answer):
                if asker_id == 1:
                    score1 += 1
                    canvas.itemconfig(hex_items[final][0], fill="#4da6ff")
                    canvas.itemconfig(hex_items[final][1], fill="white")
                else:
                    score2 += 1
                    canvas.itemconfig(hex_items[final][0], fill="#ff6666")
                    canvas.itemconfig(hex_items[final][1], fill="white")

                consume_letter(final)
                update_score_label()
                update_turn_label()
                if hex_items:
                    root.after(300, random_select)
                else:
                    show_winner_if_done()
                return

            user_answer2 = simpledialog.askstring(f"{other_name}'s Turn", f"Letter: {final.upper()}\nQuestion: {question}")

            if normalize(user_answer2) == normalize(answer):
                current_player = other_id
                if other_id == 1:
                    score1 += 1
                    canvas.itemconfig(hex_items[final][0], fill="#4da6ff")
                    canvas.itemconfig(hex_items[final][1], fill="white")
                else:
                    score2 += 1
                    canvas.itemconfig(hex_items[final][0], fill="#ff6666")
                    canvas.itemconfig(hex_items[final][1], fill="white")

                consume_letter(final)
                update_score_label()
                update_turn_label()
                if hex_items:
                    root.after(300, random_select)
                else:
                    show_winner_if_done()
                return
            else:
                messagebox.showinfo("No correct answer", f"Correct answer was:\n{answer}")
                consume_letter(final, delete_visual=True)
                current_player = 2 if current_player == 1 else 1
                update_score_label()
                update_turn_label()
                if not hex_items:
                    show_winner_if_done()
                return

    animate()

def toggle_fullscreen():
    state = root.attributes("-zoomed")
    root.attributes("-zoomed", not state)

# ---------- RESET / BUTTONS ----------
def reset():
    global current_player, score1, score2
    current_player = 1
    score1 = 0
    score2 = 0
    reset_letters()
    compute_layout(canvas.winfo_width() or BASE_W, canvas.winfo_height() or BASE_H)
    draw_background()
    draw_grid()
    update_score_label()
    update_turn_label()

tk.Button(toolbar, text="🎲 Random", command=random_select).pack(side="left", padx=6)
tk.Button(toolbar, text="🔄 Reset", command=reset).pack(side="left", padx=6)
tk.Button(toolbar, text="⛶ Fullscreen", command=toggle_fullscreen).pack(side="left", padx=6)

# ---------- START ----------
reset()
root.mainloop()