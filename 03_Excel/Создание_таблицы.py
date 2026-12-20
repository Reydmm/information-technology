import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter

# Импортируем строки из CSV-файла, который лежит рядом с этим скриптом.
folder = Path(__file__).resolve().parent
csv_path = folder / "Данные_проекта.csv"

with csv_path.open("r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file, delimiter=";")
    rows = [
        [
            int(row["№"]),
            row["Устройство"],
            row["Категория"],
            int(row["Количество"]),
            float(row["Цена за ед., EUR"].replace(",", ".")),
        ]
        for row in reader
    ]

wb = Workbook()
ws = wb.active
ws.title = "Оборудование"
ws.append(["№", "Устройство", "Категория", "Количество", "Цена за ед., EUR", "Сумма, EUR"])

for row in rows:
    next_row = ws.max_row + 1
    ws.append(row + [f"=D{next_row}*E{next_row}"])

last_data_row = ws.max_row
total_row = last_data_row + 1
ws.cell(total_row, 5, "ИТОГО:")
ws.cell(total_row, 6, f"=SUM(F2:F{last_data_row})")

ws.freeze_panes = "A2"
table = Table(displayName="EquipmentTable", ref=f"A1:F{last_data_row}")
table.tableStyleInfo = TableStyleInfo(
    name="TableStyleMedium2",
    showRowStripes=True,
    showColumnStripes=False,
)
ws.add_table(table)

for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="17365D")
    cell.alignment = Alignment(horizontal="center", vertical="center")

for column, width in enumerate([8, 25, 22, 16, 20, 18], 1):
    ws.column_dimensions[get_column_letter(column)].width = width

for cell in ws[total_row]:
    cell.font = Font(bold=True)
for row in ws.iter_rows(min_row=2, max_row=total_row, min_col=5, max_col=6):
    for cell in row:
        cell.number_format = '#,##0.00 "€"'

chart = BarChart()
chart.type = "col"
chart.style = 10
chart.title = "Стоимость оборудования"
chart.y_axis.title = "Сумма, EUR"
chart.x_axis.title = "Устройство"
data = Reference(ws, min_col=6, min_row=1, max_row=last_data_row)
categories = Reference(ws, min_col=2, min_row=2, max_row=last_data_row)
chart.add_data(data, titles_from_data=True)
chart.set_categories(categories)
chart.height = 9
chart.width = 18
ws.add_chart(chart, "H2")

info = wb.create_sheet("Пояснения")
info.append(["Показатель", "Описание"])
info.append(["Источник данных", "Данные импортированы из файла Данные_проекта.csv"])
info.append(["Сумма", "Количество × цена за единицу"])
info.append(["Итого", "Сумма всех значений в столбце «Сумма, EUR»"])
info.append(["Диаграмма", "Сравнивает общую стоимость каждой позиции"])
info.column_dimensions["A"].width = 22
info.column_dimensions["B"].width = 75
for cell in info[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="17365D")

output_path = folder / "Оборудование_и_расчёты.xlsx"
wb.save(output_path)
print(f"Книга создана: {output_path}")
