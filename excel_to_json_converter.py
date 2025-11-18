# -*- coding: utf-8 -*-
"""
Конвертер CSV в JSON (до 800 000 строк)
Использует минимальную память, работает быстро.
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import json
import os
from pathlib import Path


class CsvToJsonConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("CSV to JSON Converter")
        self.root.geometry("600x350")
        self.root.resizable(False, False)

        self.selected_file = None
        self.setup_ui()

    def setup_ui(self):
        """Создание интерфейса"""
        title_label = tk.Label(
            self.root,
            text="Конвертер CSV → JSON",
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=20)

        file_frame = tk.Frame(self.root)
        file_frame.pack(pady=10, padx=20, fill="x")

        self.file_label = tk.Label(
            file_frame,
            text="Файл не выбран",
            bg="white",
            relief="sunken",
            anchor="w",
            padx=10,
            pady=5
        )
        self.file_label.pack(side="left", fill="x", expand=True, padx=(0, 10))

        select_btn = tk.Button(
            file_frame,
            text="Выбрать CSV",
            command=self.select_file,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=5
        )
        select_btn.pack(side="right")

        # Прогрессбар
        self.progress = ttk.Progressbar(self.root, mode='determinate')
        self.progress.pack(pady=10, padx=20, fill="x")

        convert_btn = tk.Button(
            self.root,
            text="Конвертировать в JSON",
            command=self.convert_to_json,
            bg="#2196F3",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10
        )
        convert_btn.pack(pady=10)

    def select_file(self):
        filename = filedialog.askopenfilename(
            title="Выберите CSV файл",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )

        if filename:
            self.selected_file = filename
            self.file_label.config(text=os.path.basename(filename))

    def convert_to_json(self):
        if not self.selected_file:
            messagebox.showwarning("Предупреждение", "Выберите CSV файл!")
            return

        try:
            output_file = Path(self.selected_file).stem + ".json"
            output_path = Path(self.selected_file).parent / output_file

            # считаем количество строк для прогрессбара
            with open(self.selected_file, "r", encoding="utf-8") as f:
                total_lines = sum(1 for _ in f)

            self.progress["maximum"] = total_lines

            with open(self.selected_file, "r", encoding="utf-8") as infile, \
                    open(output_path, "w", encoding="utf-8") as outfile:

                for idx, line in enumerate(infile):

                    parts = line.strip().split(";")

                    # Обработка только первой тройки полей
                    manufacture = parts[0] if len(parts) > 0 else ""
                    description = parts[1] if len(parts) > 1 else ""
                    title = parts[2] if len(parts) > 2 else ""

                    component = {
                        "title": title,
                        "category": "",
                        "description": description,
                        "manufacture": manufacture,
                        # минимальная цена по правилам
                        "prices": [{"n": 1, "c": "rur", "p": 0.0000}],
                        "mfgdate": 0,
                        "docs": "",
                        "comp_url": "",
                        "stock": 0,
                        "stock_remote": 0,
                        "delivery": 0
                    }

                    json_line = json.dumps(component, ensure_ascii=False)
                    outfile.write(json_line)

                    if idx < total_lines - 1:
                        outfile.write("\n")

                    # прогрессбар
                    self.progress["value"] = idx + 1
                    self.root.update_idletasks()

            messagebox.showinfo(
                "Успех!",
                f"Готово!\n\nСохранено как:\n{output_path}\n\nСтрок обработано: {total_lines}"
            )

        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при конвертации:\n\n{str(e)}")


def main():
    root = tk.Tk()
    app = CsvToJsonConverter(root)
    root.mainloop()


if __name__ == "__main__":
    main()
