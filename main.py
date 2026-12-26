import tkinter as tk
from tkinter import messagebox

# Главное приложение для исправления раскладки \ # Main layout fixing application
class LayoutConverterApp:
    
    # Инициализация окна и всех компонентов \ # Window and all components initialization
    def __init__(self, root):
        self.root = root
        self.root.title("NEW PAGE INC UNIFIED OS // LAYOUT FIXER v1.0")
        self.root.geometry("720x600")
        self.root.minsize(600, 500)
        self.root.configure(bg="#0a0f0a")
        
        # Цветовая палитра терминала \ # Terminal color palette
        self.bg_dark = "#0a0f0a"
        self.bg_input = "#050a05"
        self.fg_main = "#33ff33"
        self.fg_dim = "#1a8a1a"
        self.fg_bright = "#66ff66"
        self.highlight = "#003300"
        
        # Шрифты в стиле старого терминала \ # Fonts in old terminal style
        self.font_main = ("Courier New", 12)
        self.font_title = ("Courier New", 16, "bold")
        self.font_ui = ("Courier New", 11, "bold")
        self.font_small = ("Courier New", 9)

        self.setup_dictionaries()
        self.setup_ui()
        self.start_cursor_blink()

        self.root.bind('<Control-Return>', lambda event: self.convert_text())

    # Создание таблиц замены символов для перевода \ # Creating character replacement tables for translation
    def setup_dictionaries(self):
        # Английская и русская раскладки (нижний регистр) \ # English and Russian layouts (lowercase)
        en_lower = "qwertyuiop[]asdfghjkl;'zxcvbnm,./"
        ru_lower = "йцукенгшщзхъфывапролджэячсмитьбю."
        en_upper = en_lower.upper()
        ru_upper = ru_lower.upper()

        # Таблицы для перевода EN->RU и RU->EN \ # Tables for EN->RU and RU->EN translation
        self.trans_en_to_ru = str.maketrans(en_lower + en_upper, ru_lower + ru_upper)
        self.trans_ru_to_en = str.maketrans(ru_lower + ru_upper, en_lower + en_upper)
        
        # Таблица для режима "Фулл хаус" (меняет всё одновременно) \ # Table for "Full House" mode (swaps everything at once)
        self.trans_swap = str.maketrans(
            en_lower + en_upper + ru_lower + ru_upper,
            ru_lower + ru_upper + en_lower + en_upper
        )

        # Наборы букв для определения языка (только буквы, без знаков препинания) \ # Letter sets for language detection (letters only, no punctuation)
        self.ru_letters = set("йцукенгшщзхъфывапролджэячсмитьбюЙЦУКЕНГШЩЗХЪФЫВАПРОЛДЖЭЯЧСМИТЬБЮ")
        self.en_letters = set("qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM")

    # Создание графического интерфейса \ # Building the graphical user interface
    def setup_ui(self):
        # Заголовок с информацией о системе \ # Header with system information
        header = tk.Frame(self.root, bg=self.bg_dark)
        header.pack(fill='x', padx=10, pady=(10, 5))
        
        tk.Label(header, text="> NEW PAGE INC UNIFIED OPERATING SYSTEM",
                 font=self.font_title, bg=self.bg_dark, fg=self.fg_main, anchor='w').pack(fill='x', padx=10, pady=5)
        tk.Label(header, text="  COPYRIGHT 2075-2077 NEW PAGE INC -Server 1-",
                 font=self.font_small, bg=self.bg_dark, fg=self.fg_dim, anchor='w').pack(fill='x', padx=10)
        tk.Label(header, text="  > LAYOUT FIXER MODULE LOADED...",
                 font=self.font_small, bg=self.bg_dark, fg=self.fg_dim, anchor='w').pack(fill='x', padx=10, pady=(0, 5))

        # Мигающий курсор под заголовком \ # Blinking cursor under the header
        self.cursor_label = tk.Label(self.root, text="█",
                                     font=self.font_main, bg=self.bg_dark, fg=self.fg_main)
        self.cursor_label.pack(anchor='w', padx=15)

        # Поле ввода текста \ # Text input field
        tk.Label(self.root, text="> INPUT TEXT:", font=self.font_ui,
                 bg=self.bg_dark, fg=self.fg_main, anchor='w').pack(fill='x', padx=15, pady=(10, 0))
        self.input_text = tk.Text(self.root, height=7, font=self.font_main,
                                  bg=self.bg_input, fg=self.fg_bright, insertbackground=self.fg_main,
                                  selectbackground=self.highlight, selectforeground=self.fg_main,
                                  relief='flat', padx=10, pady=10,
                                  highlightbackground=self.fg_dim, highlightthickness=1)
        self.input_text.pack(fill='x', padx=15, pady=5)

        # Поле вывода текста \ # Text output field
        tk.Label(self.root, text="> OUTPUT TEXT:", font=self.font_ui,
                 bg=self.bg_dark, fg=self.fg_main, anchor='w').pack(fill='x', padx=15, pady=(10, 0))
        self.output_text = tk.Text(self.root, height=7, font=self.font_main,
                                   bg=self.bg_input, fg=self.fg_bright, insertbackground=self.fg_main,
                                   selectbackground=self.highlight, selectforeground=self.fg_main,
                                   relief='flat', padx=10, pady=10,
                                   highlightbackground=self.fg_dim, highlightthickness=1)
        self.output_text.pack(fill='x', padx=15, pady=5)

        # Блок кнопок управления \ # Control buttons block
        btn_frame = tk.Frame(self.root, bg=self.bg_dark)
        btn_frame.pack(pady=20)

        btn_style = {'font': self.font_ui, 'bg': self.bg_dark, 'fg': self.fg_main,
                     'activebackground': self.fg_main, 'activeforeground': self.bg_dark,
                     'relief': 'flat', 'bd': 0, 'padx': 12, 'pady': 6, 'cursor': 'hand2',
                     'highlightthickness': 0}

        tk.Button(btn_frame, text="[ DECRYPT ]", command=self.convert_text, **btn_style).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="[ PASTE ]", command=self.paste_from_clipboard, **btn_style).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="[ COPY ]", command=self.copy_to_clipboard, **btn_style).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="[ CLEAR ]", command=self.clear_fields, **btn_style).grid(row=0, column=3, padx=5)

        # Строка статуса внизу окна \ # Status bar at the bottom of the window
        status_bar = tk.Frame(self.root, bg=self.bg_dark)
        status_bar.pack(fill='x', padx=10, pady=(5, 10))
        self.status_label = tk.Label(status_bar, text="> READY. PRESS [DECRYPT] OR CTRL+ENTER",
                                     font=self.font_small, bg=self.bg_dark, fg=self.fg_dim, anchor='w')
        self.status_label.pack(fill='x', padx=10, pady=4)

    # Запуск анимации мигающего курсора \ # Start blinking cursor animation
    def start_cursor_blink(self):
        self.cursor_visible = True
        self.blink_cursor()

    # Анимация мигания курсора (каждые 500мс) \ # Cursor blink animation (every 500ms)
    def blink_cursor(self):
        self.cursor_visible = not self.cursor_visible
        if self.cursor_visible:
            self.cursor_label.config(text="█")
        else:
            self.cursor_label.config(text=" ")
        self.root.after(500, self.blink_cursor)

    # Обновление текста в строке статуса \ # Update status bar text
    def set_status(self, msg):
        self.status_label.config(text=f"> {msg}")

    # Главная функция перевода текста \ # Main text translation function
    def convert_text(self, event=None):
        text = self.input_text.get("1.0", tk.END).strip()
        if not text:
            self.set_status("ERROR: NO INPUT DETECTED")
            return

        # Определение наличия русских и английских букв \ # Detecting Russian and English letters
        has_ru = any(char in self.ru_letters for char in text)
        has_en = any(char in self.en_letters for char in text)

        # Выбор режима перевода \ # Choosing translation mode
        mode = None
        if has_ru and has_en:
            mode = self.show_mixed_dialog()
        elif has_ru:
            mode = 'ru_to_en'
            self.set_status("DETECTING: RUSSIAN LAYOUT -> ENGLISH")
        elif has_en:
            mode = 'en_to_ru'
            self.set_status("DETECTING: ENGLISH LAYOUT -> RUSSIAN")
        else:
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", text)
            self.set_status("NO ALPHABET DETECTED. OUTPUT UNCHANGED.")
            return

        # Применение нужной таблицы перевода \ # Applying the required translation table
        if mode == 'en_to_ru':
            result = text.translate(self.trans_en_to_ru)
        elif mode == 'ru_to_en':
            result = text.translate(self.trans_ru_to_en)
        elif mode == 'swap':
            result = text.translate(self.trans_swap)
        else:
            self.set_status("OPERATION CANCELLED BY USER")
            return

        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", result)
        self.set_status(f"TRANSLATION COMPLETE. MODE: {mode.upper()}")

    # Диалог выбора режима для смешанного текста \ # Mode selection dialog for mixed text
    def show_mixed_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title(">> MIXED LAYOUT DETECTED")
        dialog.geometry("480x240")
        dialog.resizable(False, False)
        dialog.configure(bg=self.bg_dark)
        dialog.transient(self.root)
        dialog.grab_set()

        # Центрирование диалога относительно главного окна \ # Centering dialog relative to main window
        dialog.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() - 480) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - 240) // 2
        dialog.geometry(f"+{x}+{y}")

        tk.Label(dialog, text="> WARNING: MIXED LAYOUT DETECTED",
                 font=self.font_title, bg=self.bg_dark, fg=self.fg_main).pack(pady=(15, 5))
        tk.Label(dialog, text="  SELECT TRANSLATION MODE:",
                 font=self.font_ui, bg=self.bg_dark, fg=self.fg_dim).pack(pady=(0, 15))

        self.dialog_result = None

        def set_result(res):
            self.dialog_result = res
            dialog.destroy()

        btn_opts = {'font': self.font_ui, 'relief': 'flat', 'bd': 0,
                    'padx': 15, 'pady': 8, 'cursor': 'hand2',
                    'bg': self.bg_dark, 'fg': self.fg_main,
                    'activebackground': self.fg_main, 'activeforeground': self.bg_dark,
                    'highlightthickness': 0}

        # Кнопки выбора режима перевода \ # Translation mode selection buttons
        btn_frame1 = tk.Frame(dialog, bg=self.bg_dark)
        btn_frame1.pack(pady=5)
        tk.Button(btn_frame1, text="[1] EN -> RU ONLY", command=lambda: set_result('en_to_ru'), **btn_opts).pack(side='left', padx=5)
        tk.Button(btn_frame1, text="[2] RU -> EN ONLY", command=lambda: set_result('ru_to_en'), **btn_opts).pack(side='left', padx=5)

        btn_frame2 = tk.Frame(dialog, bg=self.bg_dark)
        btn_frame2.pack(pady=5)
        tk.Button(btn_frame2, text="[3] FULL HOUSE (ALL <-> ALL)", command=lambda: set_result('swap'), **btn_opts).pack(side='left', padx=5)
        tk.Button(btn_frame2, text="[0] CANCEL", command=lambda: set_result(None), **btn_opts).pack(side='left', padx=5)

        self.root.wait_window(dialog)
        return self.dialog_result

    # Копирование результата в буфер обмена \ # Copy result to clipboard
    def copy_to_clipboard(self):
        text = self.output_text.get("1.0", tk.END).strip()
        if text:
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            self.set_status("TEXT COPIED TO CLIPBOARD")
        else:
            self.set_status("ERROR: OUTPUT BUFFER EMPTY")

    # Вставка текста из буфера обмена \ # Paste text from clipboard
    def paste_from_clipboard(self):
        try:
            text = self.root.clipboard_get()
            self.input_text.delete("1.0", tk.END)
            self.input_text.insert("1.0", text)
            self.set_status("TEXT PASTED FROM CLIPBOARD")
        except tk.TclError:
            self.set_status("ERROR: CLIPBOARD EMPTY")

    # Очистка обоих полей \ # Clear both fields
    def clear_fields(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)
        self.set_status("BUFFERS CLEARED")

# Точка входа в приложение \ # Application entry point
if __name__ == "__main__":
    root = tk.Tk()
    app = LayoutConverterApp(root)
    root.mainloop()
