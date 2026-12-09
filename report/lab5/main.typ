#import "@preview/typo-stp:0.2.1": *

#show: template

// Титульный лист не нумеруется, но входит в общую нумерацию.
#let unnumbered-pages = 1
#set page(footer: context {
  let p = counter(page).get().first()
  if p > unnumbered-pages {
    place(bottom + right, dy: -1cm + right-leading, str(p))
  }
})

#page[
  #set align(center)
  #set text(hyphenate: false, weight: "regular")
  #show strong: set text(weight: "regular")
  #set par(first-line-indent: 0pt, justify: false, leading: 2pt, spacing: 0pt)
  Министерство образования Республики Беларусь \
  Учреждение образования \
  «БЕЛОРУССКИЙ ГОСУДАРСТВЕННЫЙ УНИВЕРСИТЕТ \
  ИНФОРМАТИКИ И РАДИОЭЛЕКТРОНИКИ»
  #v(0.7cm)
  #align(left)[
    Факультет: Компьютерных систем и сетей \
    #v(0.45cm)
    Кафедра: Электронных вычислительных машин \
    #v(0.45cm)
    Дисциплина: Жизненный цикл разработки программного обеспечения
  ]
  #v(4.5cm)
  ОТЧЁТ \
  ПО ЛАБОРАТОРНОЙ РАБОТЕ № 5 \
  на тему \
  «МОДЕЛИРОВАНИЕ ДИНАМИЧЕСКОГО ПОВЕДЕНИЯ СИСТЕМЫ НА ЯЗЫКЕ UML»
  #v(7.1cm)
  #align(left)[
    #grid(
      columns: (1fr, auto),
      row-gutter: 0.5cm,
      [Студент:], [М.А. Белугин],
      [Преподаватель:], [Д.В. Куприянова],
    )
  ]
  #place(bottom + center, dy: -0.6cm)[Минск 2026]
]

#include "sections/01-goals.typ"
#include "sections/02-description.typ"
#include "sections/03-use-cases.typ"
#include "sections/04-dynamics.typ"
#include "sections/05-results.typ"
#include "sections/06-questions.typ"
#include "sections/07-conclusion.typ"
