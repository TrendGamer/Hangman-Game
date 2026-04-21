import tkinter as tk
from tkinter import messagebox

# Configuration
MAX_WRONG = 6
COLORS = {"bg": "#0f0f1a", "card": "#1a1a2e", "accent": "#e94560", "green": "#0aea8a", "text": "#eaeaea"}

class Hangman:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Simple Hangman")
        self.root.geometry("800x600")
        self.root.configure(bg=COLORS["bg"])
        self.container = tk.Frame(self.root, bg=COLORS["bg"])
        self.container.pack(fill="both", expand=True)
        self.show_setup()
        self.root.mainloop()

    def clear(self):
        for widget in self.container.winfo_children(): widget.destroy()

    def show_setup(self):
        self.clear()
        tk.Label(self.container, text="HANGMAN SETUP", font=("Arial", 24, "bold"), bg=COLORS["bg"], fg=COLORS["accent"]).pack(pady=40)
        
        self.inputs = {}
        for field in ["Word", "Hint"]:
            tk.Label(self.container, text=field, bg=COLORS["bg"], fg="white").pack()
            e = tk.Entry(self.container, font=("Arial", 16), justify="center", bg=COLORS["card"], fg="white", insertbackground="white")
            e.pack(pady=10)
            self.inputs[field] = e

        tk.Button(self.container, text="START GAME", font=("Arial", 12, "bold"), bg=COLORS["green"], 
                  command=self.validate, padx=20, pady=10).pack(pady=20)

    def validate(self):
        w, h = self.inputs["Word"].get().upper(), self.inputs["Hint"].get()
        if w.isalpha() and h:
            self.start_game(w, h)
        else:
            messagebox.showwarning("Invalid Input", "Please enter a valid word (letters only) and a hint.")

    def start_game(self, word, hint):
        self.clear()
        self.word, self.hint, self.guessed, self.wrong = word, hint, set(), 0
        
        # UI Layout
        tk.Label(self.container, text=f"HINT: {self.hint}", bg=COLORS["card"], fg=COLORS["text"], font=("Arial", 12)).pack(fill="x", pady=10)
        
        self.canvas = tk.Canvas(self.container, width=200, height=220, bg=COLORS["bg"], highlightthickness=0)
        self.canvas.pack()
        self.draw_gallows()

        self.word_label = tk.Label(self.container, text="", font=("Arial", 30, "bold"), bg=COLORS["bg"], fg="white")
        self.word_label.pack(pady=20)

        btn_frame = tk.Frame(self.container, bg=COLORS["bg"])
        btn_frame.pack()
        self.btns = {}
        for i, char in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
            b = tk.Button(btn_frame, text=char, width=3, command=lambda c=char: self.handle_guess(c))
            b.grid(row=i//9, column=i%9, padx=2, pady=2)
            self.btns[char] = b
            
        self.root.bind("<Key>", lambda e: self.handle_guess(e.char.upper()) if e.char.upper() in self.btns else None)
        self.update_ui()

    def draw_gallows(self):
        lines = [(20, 200, 180, 200), (50, 200, 50, 20), (50, 20, 140, 20), (140, 20, 140, 50)]
        for l in lines: self.canvas.create_line(*l, fill="white", width=3)

    def draw_man(self):
        # Coordinates for: Head, Body, L-Arm, R-Arm, L-Leg, R-Leg
        parts = [("oval", (120, 50, 160, 90)), ("line", (140, 90, 140, 150)),
                 ("line", (140, 100, 110, 120)), ("line", (140, 100, 170, 120)),
                 ("line", (140, 150, 110, 180)), ("line", (140, 150, 170, 180))]
        
        shape, coords = parts[self.wrong - 1]
        if shape == "oval": self.canvas.create_oval(*coords, outline="white", width=3)
        else: self.canvas.create_line(*coords, fill="white", width=3)

    def handle_guess(self, char):
        if char in self.guessed or self.wrong >= MAX_WRONG: return
        self.guessed.add(char)
        self.btns[char].config(state="disabled")
        
        if char in self.word:
            self.btns[char].config(bg=COLORS["green"])
            self.update_ui()
        else:
            self.btns[char].config(bg=COLORS["accent"])
            self.wrong += 1
            self.draw_man()
            if self.wrong >= MAX_WRONG: self.end_game(False)

    def update_ui(self):
        display = " ".join(c if c in self.guessed else "_" for c in self.word)
        self.word_label.config(text=display)
        if "_" not in display: self.end_game(True)

    def end_game(self, won):
        self.root.unbind("<Key>")
        msg = "Victory! You saved them!" if won else f"Game Over! The word was: {self.word}"
        if messagebox.askyesno("Finished", f"{msg}\n\nPlay again?"):
            self.show_setup()
        else:
            self.root.destroy()

if __name__ == "__main__":
    Hangman()