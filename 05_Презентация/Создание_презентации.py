from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

slides = [
    ("Основы информационных технологий", ["Промежуточные итоги обучения", "Алексеев Вячеслав Константинович", "Группа 26рпо3"]),
    ("Что изучают в ОИТ", ["Работа с программами и файлами", "Создание документов и таблиц", "Компьютерное оборудование и цифровые инструменты"]),
    ("Техническая документация", ["Понятные заголовки и структура", "Последовательные инструкции", "Иллюстрации и примеры помогают пользователю"]),
    ("Работа с Excel", ["Таблицы помогают хранить и сортировать данные", "Формулы автоматически выполняют расчёты", "Диаграммы показывают результаты наглядно"]),
    ("Презентации и схемы", ["Один слайд — одна основная мысль", "Короткие подписи легче читать", "Схемы показывают связи между элементами"]),
    ("Устройство компьютера", ["Процессор выполняет вычисления", "ОЗУ хранит данные во время работы", "Накопитель хранит файлы", "Видеокарта обрабатывает графику"]),
    ("Мой компьютер", ["MSI Vector GP76", "Intel Core i7-12700H", "NVIDIA GeForce RTX 3080", "32 ГБ ОЗУ · накопитель около 1 ТБ · Windows 11"]),
    ("Диагностика ПК", ["Диспетчер задач показывает загрузку компонентов", "msinfo32 выводит сведения о системе", "dxdiag помогает проверить графическую подсистему"]),
    ("Arduino", ["Arduino UNO — учебная платформа", "Программа выводит числа от 5 до 0", "Интервал между числами — 1 секунда"]),
    ("Итоги", ["Освоены базовые офисные инструменты", "Подготовлены инструкции и схемы", "Получены практические навыки работы с ПК и Arduino"])
]

for index, (title, bullets) in enumerate(slides):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = RGBColor(17, 29, 48)
    bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(0.18), Inches(7.5))
    bar.fill.solid(); bar.fill.fore_color.rgb = RGBColor(40, 170, 140); bar.line.fill.background()
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.65), Inches(11.8), Inches(1.0))
    p = title_box.text_frame.paragraphs[0]
    p.text = title; p.font.size = Pt(30); p.font.bold = True; p.font.color.rgb = RGBColor(245, 248, 252)
    body = slide.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(11.2), Inches(4.5))
    tf = body.text_frame; tf.word_wrap = True
    for i, line in enumerate(bullets):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.text = ("• " if len(bullets) > 1 else "") + line
        para.font.size = Pt(23); para.font.color.rgb = RGBColor(218, 229, 241)
        para.space_after = Pt(18)
    foot = slide.shapes.add_textbox(Inches(0.85), Inches(7.05), Inches(11.6), Inches(0.25))
    fp = foot.text_frame.paragraphs[0]
    fp.text = f"ОИТ · 26рпо3                                                     {index + 1:02d} / {len(slides):02d}"
    fp.font.size = Pt(10); fp.font.color.rgb = RGBColor(140, 160, 180)

prs.save("05_Презентация/Итоги_обучения_ОИТ.pptx")
