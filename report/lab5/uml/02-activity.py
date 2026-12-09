# -*- coding: utf-8 -*-
"""Генератор диаграммы активности подготовки сцены (SVG).

Три дорожки, одинаковые по размеру блоки действий и только прямые
(горизонтальные и вертикальные) отрезки переходов.
"""
from pathlib import Path

W, H = 900, 980
BW, BH, BR = 230, 60, 14
FONT = "Times New Roman"

svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" version="1.1"
     width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5"
          markerWidth="7" markerHeight="7" orient="auto">
    <path d="M 0 0 L 10 5 L 0 10 z" fill="#000000"/>
  </marker>
</defs>
<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>
<rect x="20" y="20" width="860" height="940" fill="none" stroke="#000000" stroke-width="1.2"/>
<line x1="300" y1="20" x2="300" y2="960" stroke="#000000" stroke-width="1.2"/>
<line x1="580" y1="20" x2="580" y2="960" stroke="#000000" stroke-width="1.2"/>
<line x1="20" y1="55" x2="880" y2="55" stroke="#000000" stroke-width="1.2"/>''']

for cx, name in [(160, "Мастер"), (440, "Клиент"), (730, "Сервер")]:
    svg.append(
        f'<text x="{cx}" y="41" text-anchor="middle" font-family="{FONT}" '
        f'font-size="15" font-weight="bold">{name}</text>'
    )


def action(cx, cy, text):
    x, y = cx - BW / 2, cy - BH / 2
    lines = text.split("\n")
    parts = [
        f'<rect x="{x}" y="{y}" width="{BW}" height="{BH}" rx="{BR}" ry="{BR}" '
        f'fill="#FFFFFF" stroke="#000000" stroke-width="1.2"/>'
    ]
    base = cy - (len(lines) - 1) * 9 + 5
    for i, line in enumerate(lines):
        parts.append(
            f'<text x="{cx}" y="{base + i * 18}" text-anchor="middle" '
            f'font-family="{FONT}" font-size="14">{line}</text>'
        )
    return "\n".join(parts)


def line(x1, y1, x2, y2, marker=True):
    m = ' marker-end="url(#arrow)"' if marker else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="#000000" stroke-width="1.2"{m}/>')


def poly(points, marker=True):
    pts = " ".join(f"{x},{y}" for x, y in points)
    m = ' marker-end="url(#arrow)"' if marker else ""
    return (f'<polyline points="{pts}" fill="none" stroke="#000000" '
            f'stroke-width="1.2"{m}/>')


def label(x, y, text, anchor="middle", size=13):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" '
            f'font-family="{FONT}" font-size="{size}" fill="#000000">{text}</text>')


# начальное и конечные состояния
svg.append('<circle cx="160" cy="70" r="9" fill="#000000"/>')
svg.append('<circle cx="440" cy="470" r="11" fill="none" stroke="#000000" stroke-width="1.2"/>')
svg.append('<circle cx="440" cy="470" r="6" fill="#000000"/>')
svg.append('<circle cx="440" cy="940" r="11" fill="none" stroke="#000000" stroke-width="1.2"/>')
svg.append('<circle cx="440" cy="940" r="6" fill="#000000"/>')

# блоки действий
svg.append(action(160, 130, "Выбрать файл\nкарты"))
svg.append(action(440, 220, "Проверить тип, размер\nи разрешение"))
svg.append(action(440, 400, "Показать сообщение\nоб ошибке"))
svg.append(action(440, 530, "Отправить файл\nна сервер"))
svg.append(action(730, 530, "Сохранить карту\nи вернуть идентификатор"))
svg.append(action(440, 620, "Показать карту\nи сетку по умолчанию"))
svg.append(action(160, 700, "Настроить сетку,\nтокены и туман"))
svg.append(action(160, 790, "Открыть окно\nигроков"))
svg.append(action(730, 790, "Отправить scene.state\nв аудиторию игроков"))
svg.append(action(440, 880, "Отобразить сцену\nв окне игроков"))

# ромб решения
svg.append('<polygon points="440,300 525,330 440,360 355,330" fill="#FFFFFF" '
           'stroke="#000000" stroke-width="1.2"/>')
svg.append(label(440, 335, "Файл допустим?", size=13))

# переходы
svg.append(line(160, 79, 160, 100))
svg.append(poly([(160, 160), (160, 175), (440, 175), (440, 190)]))
svg.append(line(440, 250, 440, 300))
svg.append(line(440, 360, 440, 370))
svg.append(label(452, 366, "нет", "start"))
svg.append(line(440, 430, 440, 459))
svg.append(poly([(525, 330), (565, 330), (565, 490), (440, 490), (440, 500)]))
svg.append(label(535, 320, "да", "start"))
svg.append(line(555, 530, 615, 530))
svg.append(poly([(730, 560), (730, 578), (440, 578), (440, 590)]))
svg.append(poly([(440, 650), (440, 662), (160, 662), (160, 670)]))
svg.append(line(160, 730, 160, 760))
svg.append(line(275, 790, 615, 790))
svg.append(poly([(730, 820), (730, 838), (440, 838), (440, 850)]))
svg.append(line(440, 910, 440, 929))

svg.append('</svg>')

out = Path(__file__).resolve().parent.parent / "img" / "activity.svg"
out.write_text("\n".join(svg), encoding="utf-8")
print(out)
