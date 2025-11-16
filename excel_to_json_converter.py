# -*- coding: utf-8 -*-
"""
Конвертер Excel в JSON
Преобразует большие Excel файлы (до 65000+ строк) в формат JSON
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
import json
import os
from pathlib import Path


class ExcelToJsonConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Excel to JSON Converter")
        self.root.geometry("600x550")
        self.root.resizable(False, False)
        
        self.selected_file = None
        self.setup_ui()
    
    def setup_ui(self):
        """Создание интерфейса"""
        # Заголовок
        title_label = tk.Label(
            self.root, 
            text="Конвертер Excel в JSON", 
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=20)
        
        # Фрейм для выбора файла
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
            text="Выбрать Excel файл", 
            command=self.select_file,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=5
        )
        select_btn.pack(side="right")
        
        # Информация о формате
        info_frame = tk.LabelFrame(self.root, text="Требования к Excel файлу", padx=10, pady=10)
        info_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        info_text = """Столбцы в Excel файле (порядок важен):
        
1. title - Название компонента
2. category - Категория
3. description - Описание
4. manufacture - Производитель
5. prices - Цены в формате JSON или пусто
6. mfgdate - Год производства
7. docs - Ссылка на документацию
8. comp_url - Ссылка на страницу компонента
9. stock - Количество на складе
10. stock_remote - Количество на удаленном складе
11. delivery - Срок доставки (недели)"""
        
        info_label = tk.Label(info_frame, text=info_text, justify="left", anchor="w")
        info_label.pack(fill="both", expand=True)
        
        # Прогресс бар
        self.progress = ttk.Progressbar(self.root, mode='indeterminate')
        self.progress.pack(pady=10, padx=20, fill="x")
        
        # Кнопка конвертации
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
        """Выбор Excel файла"""
        filename = filedialog.askopenfilename(
            title="Выберите Excel файл",
            filetypes=[
                ("Excel files", "*.xlsx *.xls"),
                ("All files", "*.*")
            ]
        )
        
        if filename:
            self.selected_file = filename
            self.file_label.config(text=os.path.basename(filename))
    
    def parse_prices(self, prices_value):
        """Парсинг цен из различных форматов"""
        if pd.isna(prices_value) or prices_value == "" or prices_value is None:
            return [{"c": "rur", "n": 1, "p": "0.0000"}]
        
        # Если уже JSON строка
        if isinstance(prices_value, str):
            try:
                parsed = json.loads(prices_value)
                if isinstance(parsed, list):
                    return parsed
            except:
                pass
        
        # Если это список
        if isinstance(prices_value, list):
            return prices_value
        
        # По умолчанию
        return [{"c": "rur", "n": 1, "p": "0.0000"}]
    
    def convert_to_json(self):
        """Конвертация Excel в JSON"""
        if not self.selected_file:
            messagebox.showwarning("Предупреждение", "Пожалуйста, выберите Excel файл!")
            return
        
        try:
            # Запуск прогресс бара
            self.progress.start()
            self.root.update()
            
            # Чтение Excel файла (поддержка .xls и .xlsx)
            file_ext = Path(self.selected_file).suffix.lower()

            if file_ext == ".xls":
                df = pd.read_excel(self.selected_file, engine="xlrd")
            else:
                df = pd.read_excel(self.selected_file, engine="openpyxl")

            # Определение имени выходного файла
            output_file = Path(self.selected_file).stem + ".json"
            output_path = Path(self.selected_file).parent / output_file
            
            # Открываем файл для записи
            with open(output_path, 'w', encoding='utf-8') as f:
                total_rows = len(df)
                
                for idx, row in df.iterrows():
                    # Формирование объекта компонента
                    component = {
                        "title": str(row.get('title')) if pd.notna(row.get('title')) else "",
                        "category": str(row.get('category')) if pd.notna(row.get('category')) else "",
                        "description": str(row.get('description')) if pd.notna(row.get('description')) else "",
                        "manufacture": str(row.get('manufacture')) if pd.notna(row.get('manufacture')) else "",
                        "prices": self.parse_prices(row.get('prices')),
                        "mfgdate": str(int(row.get('mfgdate'))) if pd.notna(row.get('mfgdate')) else "0",
                        "docs": str(row.get('docs')) if pd.notna(row.get('docs')) else "",
                        "comp_url": str(row.get('comp_url')) if pd.notna(row.get('comp_url')) else "",
                        "stock": str(int(row.get('stock'))) if pd.notna(row.get('stock')) else "0",
                        "stock_remote": str(int(row.get('stock_remote'))) if pd.notna(row.get('stock_remote')) else "0",
                        "delivery": str(int(row.get('delivery'))) if pd.notna(row.get('delivery')) else "0"
                    }
                    
                    # Запись в файл (каждый компонент на новой строке)
                    json_line = json.dumps(component, ensure_ascii=False)
                    f.write(json_line)
                    
                    # Добавляем перенос строки, кроме последней строки
                    if idx < total_rows - 1:
                        f.write('\n')
            
            # Остановка прогресс бара
            self.progress.stop()
            
            # Сообщение об успехе
            messagebox.showinfo(
                "Успех!", 
                f"Файл успешно конвертирован!\n\nСохранен как:\n{output_path}\n\nОбработано строк: {total_rows}"
            )
            
        except Exception as e:
            self.progress.stop()
            messagebox.showerror("Ошибка", f"Произошла ошибка при конвертации:\n\n{str(e)}")


def main():
    root = tk.Tk()
    app = ExcelToJsonConverter(root)
    root.mainloop()


if __name__ == "__main__":
    main()
