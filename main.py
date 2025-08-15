import string
import random
import tkinter as tk
from tkinter import messagebox, filedialog

class PasswordGeneratorApp:
    def __init__(self, master):
        self.master = master
        master.title('Advanced Password Generator')
        master.geometry('600x380')
        master.resizable(False, False)

        # Controls
        tk.Label(master, text='Password Length:').pack(pady=(10,0))
        self.length_var = tk.IntVar(value=16)
        tk.Spinbox(master, from_=4, to=128, textvariable=self.length_var, width=6).pack()

        self.include_upper = tk.BooleanVar(value=True)
        self.include_lower = tk.BooleanVar(value=True)
        self.include_digits = tk.BooleanVar(value=True)
        self.include_symbols = tk.BooleanVar(value=True)
        self.avoid_ambiguous = tk.BooleanVar(value=False)

        tk.Checkbutton(master, text='Include Uppercase (A-Z)', variable=self.include_upper).pack(anchor='w', padx=20)
        tk.Checkbutton(master, text='Include Lowercase (a-z)', variable=self.include_lower).pack(anchor='w', padx=20)
        tk.Checkbutton(master, text='Include Digits (0-9)', variable=self.include_digits).pack(anchor='w', padx=20)
        tk.Checkbutton(master, text='Include Symbols (!@#...)', variable=self.include_symbols).pack(anchor='w', padx=20)
        tk.Checkbutton(master, text='Avoid Ambiguous Characters (0,O,l,1)', variable=self.avoid_ambiguous).pack(anchor='w', padx=20)

        tk.Label(master, text='Number of Passwords to Generate:').pack(pady=(10,0))
        self.count_var = tk.IntVar(value=1)
        tk.Spinbox(master, from_=1, to=50, textvariable=self.count_var, width=6).pack()

        tk.Button(master, text='Generate', command=self.generate).pack(pady=8)

        self.output = tk.Text(master, height=6, width=70, wrap='none')
        self.output.pack(padx=10)

        btn_frame = tk.Frame(master)
        btn_frame.pack(pady=8)
        tk.Button(btn_frame, text='Copy Selected', command=self.copy_selected).grid(row=0,column=0,padx=6)
        tk.Button(btn_frame, text='Save to File', command=self.save_to_file).grid(row=0,column=1,padx=6)
        tk.Button(btn_frame, text='Clear', command=lambda: self.output.delete('1.0', tk.END)).grid(row=0,column=2,padx=6)

    def generate(self):
        length = self.length_var.get()
        count = self.count_var.get()
        if length < 4:
            messagebox.showwarning('Length too small', 'Choose length >= 4 for decent strength.')
            return
        charset = ''
        if self.include_upper.get():
            charset += string.ascii_uppercase
        if self.include_lower.get():
            charset += string.ascii_lowercase
        if self.include_digits.get():
            charset += string.digits
        if self.include_symbols.get():
            # A safe set of symbols
            charset += '!@#$%^&*()-_=+[]{};:,.<>?'
        if not charset:
            messagebox.showwarning('No characters selected', 'Select at least one character set.')
            return
        if self.avoid_ambiguous.get():
            for ch in '0O1lI':
                charset = charset.replace(ch, '')
        passwords = []
        for _ in range(count):
            # Ensure at least one character from each selected set
            pw_chars = []
            sets = []
            if self.include_upper.get(): sets.append(string.ascii_uppercase)
            if self.include_lower.get(): sets.append(string.ascii_lowercase)
            if self.include_digits.get(): sets.append(string.digits)
            if self.include_symbols.get(): sets.append('!@#$%^&*()-_=+[]{};:,.<>?')
            # Add one required char from each set
            for s in sets:
                ch = random.choice(s)
                if self.avoid_ambiguous.get() and ch in '0O1lI':
                    # pick again until non-ambiguous
                    while ch in '0O1lI':
                        ch = random.choice(s)
                pw_chars.append(ch)
            # Fill rest
            while len(pw_chars) < length:
                ch = random.choice(charset)
                if self.avoid_ambiguous.get() and ch in '0O1lI':
                    continue
                pw_chars.append(ch)
            random.shuffle(pw_chars)
            passwords.append(''.join(pw_chars[:length]))
        self.output.delete('1.0', tk.END)
        self.output.insert(tk.END, '\n'.join(passwords))

    def copy_selected(self):
        try:
            text = self.output.get(tk.SEL_FIRST, tk.SEL_LAST)
        except tk.TclError:
            # if nothing selected, copy all
            text = self.output.get('1.0', tk.END).strip()
        self.master.clipboard_clear()
        self.master.clipboard_append(text)
        messagebox.showinfo('Copied', 'Password(s) copied to clipboard.')

    def save_to_file(self):
        data = self.output.get('1.0', tk.END).strip()
        if not data:
            messagebox.showwarning('Nothing to save', 'Generate passwords first.')
            return
        filename = filedialog.asksaveasfilename(defaultextension='.txt', filetypes=[('Text files','*.txt'),('CSV','*.csv')])
        if not filename:
            return
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(data + '\n')
        messagebox.showinfo('Saved', f'Saved to {filename}')

if __name__ == '__main__':
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()