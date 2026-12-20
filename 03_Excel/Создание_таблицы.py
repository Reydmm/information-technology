from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter

rows = [
    [1, "Клавиатура", "Периферия", 2, 25],
    [2, "Мышь", "Периферия", 3, 15],
    [3, "Монитор", "Периферия", 2, 145],
    [4, "SSD 1 ТБ", "Накопители", 2, 72],
    [5, "ОЗУ 16 ГБ", "Память", 2, 48],
    [6, "Процессор", "Комплектующие", 1, 210],
    [7, "Материнская плата", "Комплектующие", 1, 135],
    [8, "Видеокарта", "Комплектующие", 1, 360],
]
wb = Workbook()
ws = wb.active
ws.title = "Оборудование"
ws.append(["№", "Устройство", "Категория", "Количество", "Цена за ед., EUR", "Сумма, EUR"])
for row in rows:
    ws.append(row + [f"=D{ws.max_row + 1}*E{ws.max_row + 1}"])
ws.append(["", "", "", "", "ИТОГО:", "=SUM(F2:F9)"])
ws.freeze_panes = "A2"
ws.auto_filter.ref = "A1:F9"
tab = Table(displayName="EquipmentTable", ref="A1:F9")
tab.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True, showColumnStripes=False)
ws.add_table(tab)
for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="17365D")
    cell.alignment = Alignment(horizontal="center")
for col, width in enumerate([8, 25, 22, 16, 20, 18], 1):
    ws.column_dimensions[get_column_letter(col)].width = width
ws["E10"].font = Font(bold=True)
ws["F10"].font = Font(bold=True)
for row in ws.iter_rows(min_row=2, max_row=10, min_col=5, max_col=6):
    for cell in row:
        cell.number_format = '#,##0.00 "€"'
chart = BarChart()
chart.type = "col"
chart.style = 10
chart.title = "Стоимость оборудования"
chart.y_axis.title = "Сумма, EUR"
chart.x_axis.title = "Устройство"
data = Reference(ws, min_col=6, min_row=1, max_row=9)
cats = Reference(ws, min_col=2, min_row=2, max_row=9)
chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)
chart.height = 9
chart.width = 18
ws.add_chart(chart, "H2")
info = wb.create_sheet("Пояснения")
info.append(["Показатель", "Описание"])
info.append(["Сумма", "Количество × цена за единицу"])
info.append(["Итого", "Сумма всех значений в столбце «Сумма, EUR»"])
info.append(["Диаграмма", "Сравнивает общую стоимость каждой позиции"])
info.column_dimensions["A"].width = 22
info.column_dimensions["B"].width = 70
for c in info[1]:
    c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="17365D")
wb.save("03_Excel/Оборудование_и_расчёты.xlsx")
