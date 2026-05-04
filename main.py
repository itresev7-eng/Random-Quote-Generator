import tkinter as tk
from tkinter import ttk, messagebox
import json
import random
import os

class QuoteGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.geometry("850x680")
        self.history_file = "quotes_history.json"

        # 1. Предопределённые цитаты
        self.quotes_db = [
            {"text": "Жизнь — это то, что с тобой происходит, пока ты строишь другие планы.", "author": "Джон Леннон", "topic": "Жизнь"},
            {"text": "Единственный способ делать великие дела — любить то, что вы делаете.", "author": "Стив Джобс", "topic": "Успех"},
            {"text": "Будьте собой; прочие роли уже заняты.", "author": "Оскар Уайльд", "topic": "Саморазвитие"},
            {"text": "Не бойтесь идти медленно, бойтесь стоять на месте.", "author": "Китайская пословица", "topic": "Мудрость"},
            {"text": "Успех — это не конец, неудача — не конец. Значение имеет только мужество продолжать.", "author": "Уинстон Черчилль", "topic": "Успех"}
        ]
        self.history = []

        self.create_widgets()
        self.load_history()

    def create_widgets(self):
        # --- Текущая цитата ---
        self.lbl_current = tk.Label(self.root, text="Нажмите кнопку, чтобы получить цитату...", 
                                    wraplength=750, font=("Georgia", 14, "italic"), justify="center")
        self.lbl_current.pack(pady=15)

        self.btn_generate = ttk.Button(self.root, text="🎲 Сгенерировать цитату", command=self.generate_quote)
        self.btn_generate.pack(pady=5)

        # --- Добавление новой цитаты ---
        add_frame = ttk.LabelFrame(self.root, text="Добавить свою цитату")
        add_frame.pack(fill="x", padx=10, pady=8)

        tk.Label(add_frame, text="Текст:").grid(row=0, column=0, padx=5, pady=4, sticky="w")
        self.ent_text = ttk.Entry(add_frame, width=50)
        self.ent_text.grid(row=0, column=1, padx=5)

        tk.Label(add_frame, text="Автор:").grid(row=0, column=2, padx=5, pady=4, sticky="w")
        self.ent_author = ttk.Entry(add_frame, width=15)
        self.ent_author.grid(row=0, column=3, padx=5)

        tk.Label(add_frame, text="Тема:").grid(row=0, column=4, padx=5, pady=4, sticky="w")
        self.ent_topic = ttk.Entry(add_frame, width=12)
        self.ent_topic.grid(row=0, column=5, padx=5)

        ttk.Button(add_frame, text="➕ Добавить", command=self.add_quote).grid(row=0, column=6, padx=10)

        # --- Фильтрация истории ---
        filter_frame = ttk.LabelFrame(self.root, text="Фильтр истории")
        filter_frame.pack(fill="x", padx=10, pady=8)

        tk.Label(filter_frame, text="По автору:").grid(row=0, column=0, padx=5, pady=4, sticky="w")
        self.filt_author = ttk.Entry(filter_frame, width=15)
        self.filt_author.grid(row=0, column=1, padx=5)

        tk.Label(filter_frame, text="По теме:").grid(row=0, column=2, padx=5, pady=4, sticky="w")
        self.filt_topic = ttk.Entry(filter_frame, width=12)
        self.filt_topic.grid(row=0, column=3, padx=5)

        ttk.Button(filter_frame, text="🔍 Применить", command=self.apply_filter).grid(row=0, column=4, padx=5)
        ttk.Button(filter_frame, text="🔄 Сбросить", command=self.reset_filter).grid(row=0, column=5, padx=5)

        # --- История (Таблица) ---
        hist_frame = ttk.Frame(self.root)
        hist_frame.pack(fill="both", expand=True, padx=10, pady=5)

        self.tree = ttk.Treeview(hist_frame, columns=("text", "author", "topic"), show="headings")
        self.tree.heading("text", text="Текст цитаты")
        self.tree.heading("author", text="Автор")
        self.tree.heading("topic", text="Тема")
        self.tree.column("text", width=400)
        self.tree.column("author", width=150, anchor="center")
        self.tree.column("topic", width=120, anchor="center")

        scroll = ttk.Scrollbar(hist_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        # --- Сохранение/Загрузка ---
        io_frame = ttk.Frame(self.root)
        io_frame.pack(fill="x", padx=10, pady=5)
        ttk.Button(io_frame, text="💾 Сохранить историю", command=self.save_history).pack(side="left", padx=10)
        ttk.Button(io_frame, text="📂 Загрузить историю", command=self.load_history).pack(side="left", padx=10)

    def generate_quote(self):
        quote = random.choice(self.quotes_db)
        # Отображение
        self.lbl_current.config(text=f"«{quote['text']}»\n— {quote['author']} ({quote['topic']})")
        # Добавление в историю
        self.history.append(quote.copy())
        self.reset_filter()
        messagebox.showinfo("Цитата", "Новая цитата сгенерирована и добавлена в историю!")

    def add_quote(self):
        text = self.ent_text.get().strip()
        author = self.ent_author.get().strip()
        topic = self.ent_topic.get().strip()

        # 6. Валидация ввода
        if not text or not author or not topic:
            messagebox.showwarning("Ошибка ввода", "Все поля (Текст, Автор, Тема) должны быть заполнены.")
            return

        new_quote = {"text": text, "author": author, "topic": topic}
        self.quotes_db.append(new_quote)
        self.ent_text.delete(0, tk.END)
        self.ent_author.delete(0, tk.END)
        self.ent_topic.delete(0, tk.END)
        messagebox.showinfo("Успех", "Цитата успешно добавлена в базу!")

    def apply_filter(self):
        f_author = self.filt_author.get().strip().lower()
        f_topic = self.filt_topic.get().strip().lower()

        filtered = []
        for q in self.history:
            match_author = (f_author == "") or (f_author in q["author"].lower())
            match_topic = (f_topic == "") or (f_topic in q["topic"].lower())
            if match_author and match_topic:
                filtered.append(q)
        self.refresh_tree(filtered)

    def reset_filter(self):
        self.filt_author.delete(0, tk.END)
        self.filt_topic.delete(0, tk.END)
        self.refresh_tree(self.history)

    def refresh_tree(self, data):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for q in data:
            self.tree.insert("", tk.END, values=(q["text"], q["author"], q["topic"]))

    def save_history(self):
        try:
            with open(self.history_file, "w", encoding="utf-8") as f:
                json.dump(self.history, f, indent=4, ensure_ascii=False)
            messagebox.showinfo("Сохранение", f"История сохранена в {self.history_file}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить: {e}")

    def load_history(self):
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                if isinstance(loaded, list):
                    self.history = loaded
                    self.refresh_tree(self.history)
                    messagebox.showinfo("Загрузка", "История успешно загружена.")
                else:
                    raise ValueError("Неверный формат данных.")
            except json.JSONDecodeError:
                messagebox.showerror("Ошибка", "Файл истории повреждён.")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось загрузить: {e}")
        else:
            self.history = []
            self.refresh_tree([])

if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteGeneratorApp(root)
    root.mainloop()