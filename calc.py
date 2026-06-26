import tkinter as tk
from tkinter import messagebox, filedialog
import math
import json
import os

# Разрешенные математические функции и константы для безопасного eval
SAFE_NAMESPACE = {
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "asin": math.asin,
    "acos": math.acos,
    "atan": math.atan,
    "sinh": math.sinh,
    "cosh": math.cosh,
    "tanh": math.tanh,
    "sqrt": math.sqrt,
    "log": math.log,
    "log10": math.log10,
    "exp": math.exp,
    "pi": math.pi,
    "e": math.e,
    "radians": math.radians,
    "degrees": math.degrees,
    "abs": abs,
    "round": round,
    "pow": pow,
    "fabs": math.fabs,
    "modf": math.modf,
}


class EngineeringCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Инженерный калькулятор")
        self.root.geometry("600x500")
        self.root.resizable(True, True)

        # Список для хранения строк (имя переменной, поле ввода значения)
        self.var_rows = []

        # Переменная для хранения последнего результата (для сохранения)
        self.last_result = None

        # --- Интерфейс ---

        # Заголовок и поле для формулы
        tk.Label(
            root,
            text="Введите формулу (используйте имена переменных):",
            font=("Arial", 10),
        ).pack(pady=5)
        self.formula_entry = tk.Entry(root, width=70)
        self.formula_entry.pack(pady=5, fill="x", padx=10)
        self.formula_entry.insert(0, "sin(a) + b**2 - sqrt(c)")  # пример

        # Рамка для переменных
        var_frame_label = tk.Label(
            root, text="Переменные (имя и значение):", font=("Arial", 10)
        )
        var_frame_label.pack(pady=(10, 0))

        self.var_frame = tk.Frame(root)
        self.var_frame.pack(pady=5, fill="both", expand=True, padx=10)

        # Заголовки колонок
        header = tk.Frame(self.var_frame)
        header.pack(fill="x")
        tk.Label(header, text="Имя", width=12, anchor="w").pack(side="left", padx=5)
        tk.Label(header, text="Значение", width=15, anchor="w").pack(
            side="left", padx=5
        )
        tk.Label(header, text="", width=10).pack(
            side="right", padx=5
        )  # место для кнопки удаления

        # Контейнер для строк переменных (чтобы можно было удалять)
        self.vars_container = tk.Frame(self.var_frame)
        self.vars_container.pack(fill="both", expand=True)

        # Кнопки управления переменными
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        tk.Button(
            btn_frame,
            text="Добавить переменную",
            command=self.add_variable,
            bg="#e0e0e0",
        ).pack(side="left", padx=5)
        tk.Button(
            btn_frame,
            text="Удалить последнюю",
            command=self.remove_last_variable,
            bg="#e0e0e0",
        ).pack(side="left", padx=5)

        # Кнопки действий
        action_frame = tk.Frame(root)
        action_frame.pack(pady=10)

        tk.Button(
            action_frame,
            text="Рассчитать",
            command=self.calculate,
            bg="#aaffaa",
            width=15,
        ).pack(side="left", padx=5)
        tk.Button(
            action_frame,
            text="Сохранить",
            command=self.save_data,
            bg="#aaccff",
            width=15,
        ).pack(side="left", padx=5)
        tk.Button(
            action_frame,
            text="Загрузить",
            command=self.load_data,
            bg="#ffccaa",
            width=15,
        ).pack(side="left", padx=5)
        tk.Button(
            action_frame,
            text="Очистить всё",
            command=self.clear_all,
            bg="#ffaaaa",
            width=15,
        ).pack(side="left", padx=5)

        # Поле для вывода результата
        self.result_label = tk.Label(
            root, text="Результат: ", font=("Arial", 12, "bold"), fg="blue"
        )
        self.result_label.pack(pady=10)

        # Добавим несколько переменных по умолчанию
        self.add_variable()
        self.add_variable()
        self.add_variable()

        # Привязываем обработчик изменения размера окна (для адаптации)
        self.root.bind("<Configure>", self.on_resize)

    def on_resize(self, event):
        # Необязательно, просто чтобы поля ввода растягивались при изменении размера
        pass

    def add_variable(self, name="", value=""):
        """Добавляет новую строку для переменной"""
        row = tk.Frame(self.vars_container)
        row.pack(fill="x", pady=2)

        entry_name = tk.Entry(row, width=12)
        entry_name.pack(side="left", padx=5)
        entry_name.insert(0, name)

        entry_value = tk.Entry(row, width=15)
        entry_value.pack(side="left", padx=5)
        entry_value.insert(0, value)

        # Кнопка удаления этой строки
        del_btn = tk.Button(
            row, text="✕", command=lambda: self.delete_row(row), bg="#ffcccc", width=3
        )
        del_btn.pack(side="right", padx=5)

        self.var_rows.append((entry_name, entry_value, row))

    def delete_row(self, row_widget):
        """Удаляет конкретную строку переменных"""
        for i, (name_entry, value_entry, row) in enumerate(self.var_rows):
            if row == row_widget:
                row.destroy()
                del self.var_rows[i]
                break

    def remove_last_variable(self):
        """Удаляет последнюю добавленную переменную (если их больше одной)"""
        if len(self.var_rows) > 1:
            row_widget = self.var_rows[-1][2]
            row_widget.destroy()
            del self.var_rows[-1]
        else:
            messagebox.showinfo("Информация", "Должна быть хотя бы одна переменная.")

    def get_variables(self):
        """Считывает переменные из полей, возвращает словарь {имя: значение (float)}"""
        vars_dict = {}
        for name_entry, value_entry, _ in self.var_rows:
            name = name_entry.get().strip()
            val_str = value_entry.get().strip()
            if name and val_str:
                try:
                    vars_dict[name] = float(val_str)
                except ValueError:
                    messagebox.showerror(
                        "Ошибка",
                        f"Некорректное значение для переменной '{name}': {val_str}",
                    )
                    return None
        return vars_dict

    def calculate(self):
        """Выполняет вычисление по формуле с текущими переменными"""
        formula = self.formula_entry.get().strip()
        if not formula:
            messagebox.showwarning("Предупреждение", "Формула не введена.")
            return

        vars_dict = self.get_variables()
        if vars_dict is None:
            return

        try:
            # Безопасное вычисление
            namespace = SAFE_NAMESPACE.copy()
            namespace.update(vars_dict)
            result = eval(formula, {"__builtins__": None}, namespace)
            self.last_result = result
            self.result_label.config(text=f"Результат: {result}")
        except Exception as e:
            messagebox.showerror(
                "Ошибка вычисления", f"Проверьте формулу и переменные:\n{e}"
            )

    def save_data(self):
        """Сохраняет текущие данные (формула, переменные, результат) в JSON-файл"""
        if self.last_result is None:
            # Если результат ещё не считан, можно сохранить без него или предупредить
            answer = messagebox.askyesno(
                "Сохранение", "Результат не рассчитан. Сохранить только данные?"
            )
            if not answer:
                return
            result_to_save = None
        else:
            result_to_save = self.last_result

        vars_dict = self.get_variables()
        if vars_dict is None:
            return

        formula = self.formula_entry.get().strip()
        data = {"formula": formula, "variables": vars_dict, "result": result_to_save}

        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON файлы", "*.json"), ("Все файлы", "*.*")],
            title="Сохранить данные",
        )
        if not file_path:
            return

        try:
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            messagebox.showinfo("Успех", f"Данные сохранены в:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Ошибка сохранения", str(e))

    def load_data(self):
        """Загружает данные из JSON-файла и заполняет поля"""
        file_path = filedialog.askopenfilename(
            filetypes=[("JSON файлы", "*.json"), ("Все файлы", "*.*")],
            title="Загрузить данные",
        )
        if not file_path:
            return

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            formula = data.get("formula", "")
            variables = data.get("variables", {})
            result = data.get("result", None)

            # Заполняем формулу
            self.formula_entry.delete(0, tk.END)
            self.formula_entry.insert(0, formula)

            # Очищаем все существующие строки переменных (кроме одной)
            while len(self.var_rows) > 1:
                self.remove_last_variable()
            # Заполняем первую строку
            if self.var_rows:
                name_entry, value_entry, _ = self.var_rows[0]
                name_entry.delete(0, tk.END)
                value_entry.delete(0, tk.END)
                # Если есть переменные, берем первую пару
                if variables:
                    first_name = list(variables.keys())[0]
                    name_entry.insert(0, first_name)
                    value_entry.insert(0, str(variables[first_name]))
                    # Удаляем её из словаря, чтобы добавить остальные
                    del variables[first_name]
                # Добавляем остальные переменные
                for var_name, var_value in variables.items():
                    self.add_variable(var_name, str(var_value))

            # Если результат был сохранён, отображаем его
            if result is not None:
                self.last_result = result
                self.result_label.config(text=f"Результат: {result}")
            else:
                self.last_result = None
                self.result_label.config(text="Результат: ")

            messagebox.showinfo("Успех", "Данные загружены.")

        except Exception as e:
            messagebox.showerror("Ошибка загрузки", str(e))

    def clear_all(self):
        """Очищает все поля, кроме одной пустой переменной"""
        self.formula_entry.delete(0, tk.END)
        # Удаляем все строки переменных, кроме одной
        while len(self.var_rows) > 1:
            self.remove_last_variable()
        # Очищаем оставшуюся
        if self.var_rows:
            name_entry, value_entry, _ = self.var_rows[0]
            name_entry.delete(0, tk.END)
            value_entry.delete(0, tk.END)
        self.result_label.config(text="Результат: ")
        self.last_result = None


if __name__ == "__main__":
    root = tk.Tk()
    app = EngineeringCalculator(root)
    root.mainloop()
