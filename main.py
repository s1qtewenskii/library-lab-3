import random
import tkinter as tk
from tkinter import messagebox, ttk


class GuessNumberGame:
    def __init__(self, window):
        self.window = window
        window.title("Угадай число")
        window.geometry("400x250")
        window.minsize(320, 220)

        menu = tk.Menu(window)
        game_menu = tk.Menu(menu, tearoff=False)
        game_menu.add_command(label="Новая игра", command=self.new_game)
        game_menu.add_separator()
        game_menu.add_command(label="Выход", command=window.destroy)
        menu.add_cascade(label="Игра", menu=game_menu)

        view_menu = tk.Menu(menu, tearoff=False)
        view_menu.add_command(
            label="Обычный размер", command=lambda: window.geometry("400x250")
        )
        view_menu.add_command(
            label="Большой размер", command=lambda: window.geometry("600x350")
        )
        menu.add_cascade(label="Вид", menu=view_menu)

        help_menu = tk.Menu(menu, tearoff=False)
        help_menu.add_command(label="Правила", command=self.show_rules)
        menu.add_cascade(label="Справка", menu=help_menu)
        window.config(menu=menu)

        panel = ttk.Frame(window, padding=16)
        panel.place(relx=0.5, rely=0.5, anchor="center")
        ttk.Label(panel, text="Введите целое число от 1 до 100").pack()
        self.entry = ttk.Entry(panel, width=18, justify="center")
        self.entry.pack(pady=8)
        self.entry.bind("<Return>", self.check_guess)

        self.button = ttk.Button(panel, text="Проверить", command=self.check_guess)
        self.button.pack()
        self.hint = ttk.Label(panel)
        self.hint.pack(pady=(12, 4))
        self.counter = ttk.Label(panel)
        self.counter.pack()
        self.new_game()

    def new_game(self):
        self.secret = random.randint(1, 100)
        self.attempts = 0
        self.entry.config(state="normal")
        self.button.config(state="normal")
        self.entry.delete(0, tk.END)
        self.entry.focus_set()
        self.hint.config(text="Число загадано")
        self.counter.config(text="Попыток: 0")

    def check_guess(self, event=None):
        if self.button.instate(("disabled",)):
            return

        try:
            guess = int(self.entry.get())
        except ValueError:
            messagebox.showwarning(
                "Ошибка ввода", "Введите целое число.", parent=self.window
            )
            return

        if not 1 <= guess <= 100:
            messagebox.showwarning(
                "Ошибка ввода", "Число должно быть от 1 до 100.", parent=self.window
            )
            return

        # Засчитываем только числа из диапазона игры.
        self.attempts += 1
        self.counter.config(text=f"Попыток: {self.attempts}")
        if guess == self.secret:
            self.hint.config(text="Вы угадали!")
            self.entry.config(state="disabled")
            self.button.config(state="disabled")
        else:
            if guess < self.secret:
                self.hint.config(text="Загаданное число больше")
            else:
                self.hint.config(text="Загаданное число меньше")
            self.entry.selection_range(0, tk.END)
            self.entry.focus_set()

    def show_rules(self):
        messagebox.showinfo(
            "Правила",
            "Угадайте загаданное число от 1 до 100.\n"
            "После каждой попытки появится подсказка.",
            parent=self.window,
        )


if __name__ == "__main__":
    root = tk.Tk()
    GuessNumberGame(root)
    root.mainloop()
