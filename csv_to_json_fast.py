from tkinter import messagebox
from pathlib import Path

def convert_to_json(self):
    if not self.selected_file:
        messagebox.showwarning("Предупреждение", "Выберите CSV файл!")
        return

    self.is_converting = True

    try:
        output_file = Path(self.selected_file).stem + ".json"
        output_path = Path(self.selected_file).parent / output_file

        # считаем количество строк
        with open(self.selected_file, "r", encoding="utf-8") as f:
            total_lines = sum(1 for _ in f)

        self.progress["maximum"] = total_lines

        BATCH_SIZE = 500          # сколько строк копим перед записью
        GUI_UPDATE_EVERY = 500    # как часто обновлять прогрессбар

        buffer = []               # буфер строк JSON

        with open(self.selected_file, "r", encoding="utf-8") as infile, \
             open(output_path, "w", encoding="utf-8") as outfile:

            for idx, line in enumerate(infile):

                parts = line.strip().split(";")

                manufacture = parts[0] if len(parts) > 0 else ""
                description = parts[1] if len(parts) > 1 else ""
                title = parts[2] if len(parts) > 2 else ""

                # Формируем JSON вручную (x5 быстрее)
                json_line = (
                    f'{{"title":"{title}",'
                    f'"category":"",'
                    f'"description":"{description}",'
                    f'"manufacture":"{manufacture}",'
                    f'"prices":[{{"n":1,"c":"rur","p":0.0000}}],'
                    f'"mfgdate":0,'
                    f'"docs":"",'
                    f'"comp_url":"",'
                    f'"stock":0,'
                    f'"stock_remote":0,'
                    f'"delivery":0}}'
                )

                buffer.append(json_line)

                # Записываем пакетно
                if len(buffer) >= BATCH_SIZE:
                    outfile.write("\n".join(buffer) + "\n")
                    buffer.clear()

                # Обновляем GUI редко
                if idx % GUI_UPDATE_EVERY == 0:
                    self.progress["value"] = idx
                    self.root.update_idletasks()

            # Записываем оставшееся
            if buffer:
                outfile.write("\n".join(buffer))

        self.is_converting = False

        messagebox.showinfo(
            "Успех!",
            f"Готово!\n\nСохранено как:\n{output_path}\n\nСтрок обработано: {total_lines}"
        )

    except Exception as e:
        self.is_converting = False
        messagebox.showerror("Ошибка", f"Ошибка при конвертации:\n\n{str(e)}")
