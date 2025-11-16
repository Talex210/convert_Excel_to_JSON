# -*- coding: utf-8 -*-
"""
Скрипт для создания примера Excel файла для тестирования
"""

import pandas as pd
import json

# Создаем примеры данных
data = [
    {
        'title': 'A20-F3',
        'category': 'Блоки питания',
        'description': '150Вт, 0…+40С',
        'manufacture': 'Manufacture',
        'prices': json.dumps([{"n": 1, "c": "rur", "p": "2804.0000"}]),
        'mfgdate': '2007',
        'docs': 'http://mysite.ru/doc1.pdf',
        'comp_url': 'http://mysite.ru/comp1.html',
        'stock': '5',
        'stock_remote': '10',
        'delivery': '2'
    },
    {
        'title': 'A50-F4',
        'category': 'Блоки питания',
        'description': '150Вт, 0…+40С',
        'manufacture': 'Manufacture',
        'prices': json.dumps([
            {"n": 1, "c": "rur", "p": "2450.0500"},
            {"n": 5, "c": "rur", "p": "2408.6100"},
            {"n": 10, "c": "rur", "p": "2367.1700"},
            {"n": 25, "c": "rur", "p": "2325.7200"}
        ]),
        'mfgdate': '2008',
        'docs': 'http://mysite.ru/doc2.pdf',
        'comp_url': 'http://mysite.ru/comp2.html',
        'stock': '0',
        'stock_remote': '15',
        'delivery': '3'
    },
    {
        'title': 'B100-X1',
        'category': 'Конденсаторы',
        'description': 'Электролитический конденсатор 100мкФ',
        'manufacture': 'Samsung',
        'prices': '',  # Пустое значение для теста
        'mfgdate': '2010',
        'docs': '',
        'comp_url': '',
        'stock': '100',
        'stock_remote': '0',
        'delivery': '0'
    }
]

# Создаем DataFrame
df = pd.DataFrame(data)

# Сохраняем в Excel
output_file = 'example_components.xlsx'
df.to_excel(output_file, index=False, engine='openpyxl')

print(f"Пример Excel файла создан: {output_file}")
print(f"Количество строк: {len(df)}")
print("\nТеперь можешь использовать этот файл для тестирования конвертера!")
