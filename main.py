import tkinter as tk
from tkinter import messagebox

class MathApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Темы для повторения алгоритмической части")
        self.root.geometry("600x500")
        self.names = ["Алексей", "Андрей", "Варвара"]
        
        self.create_nav()
        self.calc_frame = self.create_calc()
        self.names_frame = self.create_names()
        self.show_calc()
    
    def create_nav(self):
        nav = tk.Frame(self.root)
        nav.pack(pady=10)
        tk.Button(nav, text="1. Калькулятор", command=self.show_calc, width=15).pack(side="left", padx=5)
        tk.Button(nav, text="2. Список имен", command=self.show_names, width=15).pack(side="left", padx=5)
    
    def create_calc(self):
        f = tk.Frame(self.root)
        tk.Label(f, text="Отработка Ввода/Вывода", font=("Arial", 12, "bold")).pack(pady=10)
        
        # Поля ввода
        inp = tk.Frame(f)
        inp.pack(pady=10)
        self.arg1 = tk.Entry(inp, width=10); self.arg1.grid(row=0, column=1, padx=5)
        self.arg2 = tk.Entry(inp, width=10); self.arg2.grid(row=0, column=3, padx=5)
        tk.Label(inp, text="Аргумент 1:").grid(row=0, column=0, padx=5)
        tk.Label(inp, text="Аргумент 2:").grid(row=0, column=2, padx=5)
        
        # Кнопки операций
        btn_frame = tk.Frame(f)
        btn_frame.pack(pady=10)
        for op in ["+", "-", "*"]: 
            tk.Button(btn_frame, text=op, command=lambda o=op: self.calc(o), width=5).pack(side="left", padx=5)
        
        self.result_text = tk.Text(f, height=8, width=50)
        self.result_text.pack(pady=10)
        return f
    
    def create_names(self):
        f = tk.Frame(self.root)
        tk.Label(f, text="Отработка списка", font=("Arial", 12, "bold")).pack(pady=10)
        
        # Ввод имени
        inp = tk.Frame(f)
        inp.pack(pady=10)
        self.name_entry = tk.Entry(inp, width=20); self.name_entry.pack(side="left", padx=5)
        tk.Label(inp, text="Введите имя:").pack(side="left")
        
        # Listbox
        self.names_listbox = tk.Listbox(f, width=25, height=8)
        self.names_listbox.pack(pady=5)
        self.update_list()
        
        # Кнопки
        btn_frame = tk.Frame(f)
        btn_frame.pack(pady=10)
        for t,c in [("Добавить", self.add_name), ("Удалить", self.del_name), ("Проверить", self.check_sym)]:
            tk.Button(btn_frame, text=t, command=c).pack(side="left", padx=5)
        return f
    
    def show_calc(self): self.names_frame.pack_forget(); self.calc_frame.pack(fill="both", expand=True, padx=20, pady=10)
    def show_names(self): self.calc_frame.pack_forget(); self.names_frame.pack(fill="both", expand=True, padx=20, pady=10)
    
    def calc(self, op):
        try:
            a,b = float(self.arg1.get()), float(self.arg2.get())
            r = a+b if op=="+" else a-b if op=="-" else a*b
            self.result_text.insert("end", f"{a} {op} {b} = {r}\n")
            self.arg1.delete(0, "end"); self.arg2.delete(0, "end")
        except: messagebox.showerror("Ошибка", "Введите числа!")
    
    def update_list(self):
        self.names_listbox.delete(0, "end")
        for n in self.names: self.names_listbox.insert("end", n)
    
    def add_name(self):
        if name := self.name_entry.get().strip():
            norm = name[0].upper() + name[1:].lower()
            if norm in self.names: messagebox.showinfo("Инфо", "Уже есть")
            else: 
                if any(c in '!@#$%^&*()_+1234567890' for c in norm):
                    if messagebox.askyesno("Внимание", "Очистить символы?"):
                        norm = ''.join(c for c in norm if c.isalpha() or c.isspace())
                        norm = norm[0].upper() + norm[1:].lower() if norm else ""
                if norm: self.names.append(norm); self.update_list()
            self.name_entry.delete(0, "end")
    
    def del_name(self):
        if s := self.names_listbox.curselection(): self.names.pop(s[0]); self.update_list()
        else: messagebox.showwarning("Ошибка", "Выберите имя!")
    
    def check_sym(self):
        if name := self.name_entry.get().strip():
            msg = "Есть спецсимволы!" if any(c in '!@#$%^&*()_+1234567890' for c in name) else "Нет спецсимволов"
            messagebox.showinfo("Проверка", msg)

if __name__ == "__main__":
    MathApp(tk.Tk()).root.mainloop()