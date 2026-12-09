# -*- coding: utf-8 -*-
"""Генератор диаграммы состояний сессии мастера (SVG).

Все состояния имеют одинаковый размер, все переходы состоят только из
горизонтальных и вертикальных отрезков.
"""
from pathlib import Path

W, H = 1050, 620
BW, BH, R = 230, 120, 16          # размеры и радиус скругления состояний
FONT = "Times New Roman"


def state_box(x, y, name, desc=None, do_lines=None):
    parts = [
        f'<rect x="{x}" y="{y}" width="{BW}" height="{BH}" rx="{R}" ry="{R}" '
        f'fill="#FFFFFF" stroke="#000000" stroke-width="1.4"/>'
    ]
    cx = x + BW / 2
    if do_lines:
        parts.append(
            f'<text x="{cx}" y="{y + 34}" text-anchor="middle" '
            f'font-family="{FONT}" font-size="16" font-weight="bold">{name}</text>'
        )
        sep = y + 47
        parts.append(
            f'<line x1="{x}" y1="{sep}" x2="{x + BW}" y2="{sep}" '
            f'stroke="#000000" stroke-width="1"/>'
        )
        parts.append(
            f'<text x="{cx}" y="{sep + 25}" text-anchor="middle" '
            f'font-family="{FONT}" font-size="14">{do_lines[0]}</text>'
        )
        if len(do_lines) > 1:
            parts.append(
                f'<text x="{cx}" y="{sep + 45}" text-anchor="middle" '
                f'font-family="{FONT}" font-size="14">{do_lines[1]}</text>'
            )
    else:
        parts.append(
            f'<text x="{cx}" y="{y + 55}" text-anchor="middle" '
            f'font-family="{FONT}" font-size="16" font-weight="bold">{name}</text>'
        )
        if desc:
            parts.append(
                f'<text x="{cx}" y="{y + 82}" text-anchor="middle" '
                f'font-family="{FONT}" font-size="14">{desc}</text>'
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


svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" version="1.1"
     width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5"
          markerWidth="7" markerHeight="7" orient="auto">
    <path d="M 0 0 L 10 5 L 0 10 z" fill="#000000"/>
  </marker>
</defs>
<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>''']

# начальное и конечное состояния
svg.append('<circle cx="430" cy="20" r="8" fill="#000000"/>')
svg.append('<circle cx="150" cy="310" r="13" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>')
svg.append('<circle cx="150" cy="310" r="6" fill="#000000"/>')

# состояния
svg.append(state_box(315, 60, "Пусто", "карта не загружена"))
svg.append(state_box(315, 250, "Редактирование", do_lines=["do / автосохранение", "каждые 30 с"]))
svg.append(state_box(760, 250, "Показ", "демонстрация игрокам"))
svg.append(state_box(315, 440, "Нет связи", "ожидание переподключения"))

# переходы
svg.append(line(430, 28, 430, 60))
svg.append(label(443, 48, "запуск", "start"))

svg.append(line(430, 180, 430, 250))
svg.append(label(443, 220, "карта загружена", "start"))

svg.append(poly([(545, 100), (595, 100), (595, 140), (545, 140)]))
svg.append(label(608, 112, "ошибка загрузки", "start"))
svg.append(label(608, 132, "/ сообщение", "start"))

svg.append(line(545, 285, 760, 285))
svg.append(label(652, 273, "открыто окно игроков"))

svg.append(line(760, 335, 545, 335))
svg.append(label(652, 352, "окно игроков закрыто"))

svg.append(line(400, 370, 400, 440))
svg.append(label(388, 410, "обрыв WebSocket", "end"))

svg.append(line(460, 440, 460, 370))
svg.append(label(472, 400, "связь восстановлена", "start"))
svg.append(label(472, 420, "/ scene.state", "start"))

svg.append(poly([(800, 370), (800, 500), (545, 500)]))
svg.append(label(672, 490, "обрыв WebSocket"))

svg.append(line(315, 310, 163, 310))
svg.append(label(240, 298, "закрытие"))

svg.append('</svg>')

out = Path(__file__).resolve().parent.parent / "img" / "state.svg"
out.write_text("\n".join(svg), encoding="utf-8")
print(out)
