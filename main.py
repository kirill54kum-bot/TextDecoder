import tkinter as tk
from tkinter import messagebox


class LayoutConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ROBCO UNIFIED OS // LAYOUT FIXER v1.0")
        self.root.geometry("720x600")
        self.root.minsize(600, 500)
        self.root.configure(bg="#0a0f0a")

        self.bg_dark = "#0a0f0a"
        self.bg_input = "#050a05"
        self.fg_main = "#33ff33"
        self.fg_dim = "#1a8a1a"
        self.fg_bright = "#66ff66"
        self.highlight = "#003300"

        self.font_main = ("Courier New", 12)
        self.font_title = ("Courier New", 16, "bold")
        self.font_ui = ("Courier New", 11, "bold")
        self.font_small = ("Courier New", 9)

        self.setup_dictionaries()
        self.setup_ui()
        self.start_cursor_blink()

        self.root.bind('<Control-Return>', lambda event: self.convert_text())

    def setup_dictionaries(self):
        en_lower = "qwertyuiop[]asdfghjkl;'zxcvbnm,./"
        ru_lower = "йцукенгшщзхъфывапролджэячсмитьбю."
        en_upper = en_lower.upper()
        ru_upper = ru_lower.upper()

        self.trans_en_to_ru = str.maketrans(en_lower + en_upper, ru_lower + ru_upper)
        self.trans_ru_to_en = str.maketrans(ru_lower + ru_upper, en_lower + en_upper)
        self.trans_swap = str.maketrans(
            en_lower + en_upper + ru_lower + ru_upper,
            ru_lower + ru_upper + en_lower + en_upper
        )

        self.ru_letters = set("йцукенгшщзхъфывапролджэячсмитьбюЙЦУКЕНГШЩЗХЪФЫВАПРОЛДЖЭЯЧСМИТЬБЮ")
        self.en_letters = set("qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM")

    def setup_ui(self):
        header = tk.Frame(self.root, bg=self.bg_dark)
        header.pack(fill='x', padx=10, pady=(10, 5))

        tk.Label(header, text="> ROBCO INDUSTRIES UNIFIED OPERATING SYSTEM",
                 font=self.font_title, bg=self.bg_dark, fg=self.fg_main, anchor='w').pack(fill='x', padx=10, pady=5)
        tk.Label(header, text="  COPYRIGHT 2075-2077 ROBCO INDUSTRIES -Server 1-",
                 font=self.font_small, bg=self.bg_dark, fg=self.fg_dim, anchor='w').pack(fill='x', padx=10)
        tk.Label(header, text="  > LAYOUT FIXER MODULE LOADED...",
                 font=self.font_small, bg=self.bg_dark, fg=self.fg_dim, anchor='w').pack(fill='x', padx=10, pady=(0, 5))

        self.cursor_label = tk.Label(self.root, text="█",
                                     font=self.font_main, bg=self.bg_dark, fg=self.fg_main)
        self.cursor_label.pack(anchor='w', padx=15)

        tk.Label(self.root, text="> INPUT TEXT:", font=self.font_ui,
                 bg=self.bg_dark, fg=self.fg_main, anchor='w').pack(fill='x', padx=15, pady=(10, 0))
        self.input_text = tk.Text(self.root, height=7, font=self.font_main,
                                  bg=self.bg_input, fg=self.fg_bright, insertbackground=self.fg_main,
                                  selectbackground=self.highlight, selectforeground=self.fg_main,
                                  relief='flat', padx=10, pady=10,
                                  highlightbackground=self.fg_dim, highlightthickness=1)
        self.input_text.pack(fill='x', padx=15, pady=5)

        tk.Label(self.root, text="> OUTPUT TEXT:", font=self.font_ui,
                 bg=self.bg_dark, fg=self.fg_main, anchor='w').pack(fill='x', padx=15, pady=(10, 0))
        self.output_text = tk.Text(self.root, height=7, font=self.font_main,
                                   bg=self.bg_input, fg=self.fg_bright, insertbackground=self.fg_main,
                                   selectbackground=self.highlight, selectforeground=self.fg_main,
                                   relief='flat', padx=10, pady=10,
                                   highlightbackground=self.fg_dim, highlightthickness=1)
        self.output_text.pack(fill='x', padx=15, pady=5)

        btn_frame = tk.Frame(self.root, bg=self.bg_dark)
        btn_frame.pack(pady=20)

        btn_style = {'font': self.font_ui, 'bg': self.bg_dark, 'fg': self.fg_main,
                     'activebackground': self.fg_main, 'activeforeground': self.bg_dark,
                     'relief': 'flat', 'bd': 0, 'padx': 12, 'pady': 6, 'cursor': 'hand2',
                     'highlightthickness': 0}

        tk.Button(btn_frame, text="[ DECRYPT ]", command=self.convert_text, **btn_style).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="[ PASTE ]", command=self.paste_from_clipboard, **btn_style).grid(row=0, column=1,
                                                                                                    padx=5)
        tk.Button(btn_frame, text="[ COPY ]", command=self.copy_to_clipboard, **btn_style).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="[ CLEAR ]", command=self.clear_fields, **btn_style).grid(row=0, column=3, padx=5)

        status_bar = tk.Frame(self.root, bg=self.bg_dark)
        status_bar.pack(fill='x', padx=10, pady=(5, 10))
        self.status_label = tk.Label(status_bar, text="> READY. PRESS [DECRYPT] OR CTRL+ENTER",
                                     font=self.font_small, bg=self.bg_dark, fg=self.fg_dim, anchor='w')
        self.status_label.pack(fill='x', padx=10, pady=4)

    def start_cursor_blink(self):
        self.cursor_visible = True
        self.blink_cursor()

    def blink_cursor(self):
        self.cursor_visible = not self.cursor_visible
        if self.cursor_visible:
            self.cursor_label.config(text="█")
        else:
            self.cursor_label.config(text=" ")
        self.root.after(500, self.blink_cursor)

    def set_status(self, msg):
        self.status_label.config(text=f"> {msg}")

    def convert_text(self, event=None):
        text = self.input_text.get("1.0", tk.END).strip()
        if not text:
            self.set_status("ERROR: NO INPUT DETECTED")
            return

        has_ru = any(char in self.ru_letters for char in text)
        has_en = any(char in self.en_letters for char in text)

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

    def show_mixed_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title(">> MIXED LAYOUT DETECTED")
        dialog.geometry("480x240")
        dialog.resizable(False, False)
        dialog.configure(bg=self.bg_dark)
        dialog.transient(self.root)
        dialog.grab_set()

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

        btn_frame1 = tk.Frame(dialog, bg=self.bg_dark)
        btn_frame1.pack(pady=5)
        tk.Button(btn_frame1, text="[1] EN -> RU ONLY", command=lambda: set_result('en_to_ru'), **btn_opts).pack(
            side='left', padx=5)
        tk.Button(btn_frame1, text="[2] RU -> EN ONLY", command=lambda: set_result('ru_to_en'), **btn_opts).pack(
            side='left', padx=5)

        btn_frame2 = tk.Frame(dialog, bg=self.bg_dark)
        btn_frame2.pack(pady=5)
        tk.Button(btn_frame2, text="[3] FULL HOUSE (ALL <-> ALL)", command=lambda: set_result('swap'), **btn_opts).pack(
            side='left', padx=5)
        tk.Button(btn_frame2, text="[0] CANCEL", command=lambda: set_result(None), **btn_opts).pack(side='left', padx=5)

        self.root.wait_window(dialog)
        return self.dialog_result

    def copy_to_clipboard(self):
        text = self.output_text.get("1.0", tk.END).strip()
        if text:
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            self.set_status("TEXT COPIED TO CLIPBOARD")
        else:
            self.set_status("ERROR: OUTPUT BUFFER EMPTY")

    def paste_from_clipboard(self):
        try:
            text = self.root.clipboard_get()
            self.input_text.delete("1.0", tk.END)
            self.input_text.insert("1.0", text)
            self.set_status("TEXT PASTED FROM CLIPBOARD")
        except tk.TclError:
            self.set_status("ERROR: CLIPBOARD EMPTY")

    def clear_fields(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)
        self.set_status("BUFFERS CLEARED")


if __name__ == "__main__":
    root = tk.Tk()
    app = LayoutConverterApp(root)
    root.mainloop()