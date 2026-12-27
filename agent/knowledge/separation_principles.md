# Физические противоречия (ФП)

По материалам triz-skills (truinorva), technical-triz/skills/physical-contradictions (MIT; авторы: Tanasak Pheunghua; стратегия/принцип: S. Litvin 1993; Zlotin/Zusman).

**Назначение:** этап 2 LITE (`03_ikr.md`): развести ФП, а не торговаться с физикой.

**Терминологию двух вариантов СМЕШИВАТЬ НЕЛЬЗЯ.** Литвин (1993) — 6 методов; Злотин/Зусман (З/З) — 5 стратегий. «Separation on Condition» (З/З) ≠ «Separation in relation» (Литвин); «Separation between the parts and the whole» (З/З) ≠ «Separation in system level» (Литвин); Satisfy и Bypass — только у Литвина.

## 1. Форма ФП

> [Параметр] компонента [X] должен быть [значение 1], чтобы [обоснование 1], И должен быть [значение 2], чтобы [обоснование 2].

Ключевая задача: «Как получить [+] без [−]?»

Обоснование нужно ОБОИМ значениям: цель/требование ИЛИ закон природы / присущее свойство. Требование без обоснования — не противоречие, а указание на решение.

## 2. Литвин — дословно, порядок источника

| № | Метод | Рекомендованные принципы |
|---|---|---|
| 1 | Separation in space | IP #1 Segmentation · IP #2 Taking away (Separation) · IP #3 Local conditions (Local Quality) · IP #7 Nesting · IP #4 Asymmetry · IP #17 Transition into new dimension (Transition to Another Dimension) |
| 2 | Separation in time | IP #15 Dynamics, adjustability (Dynamization) · IP #34 Rejection and regeneration (Discarding and Recovering) · IP #10 Prior action (Preliminary Action) · IP #9 Prior counteraction (Preliminary Anti-action) · IP #11 Beforehand compensation (In-advance Cushioning) |
| 3 | Separation in relation | IP #40 Composite materials · IP #31 Porous materials · IP #32 Optical property changes (Color Changes) · IP #3 Local conditions (Local Quality) · IP #19 Periodic action · IP #17 Transition into new dimension (Transition to Another Dimension) |
| 4 | Separation in system level | IP #1 Segmentation · IP #5 Merging · IP #33 Homogeneity · IP #12 Equipotentiality |
| 5 | Satisfy | IP #36 Phase transition (Phase Transitions) · IP #37 Thermal expansion · IP #28 Replace mechanical system with fields (Mechanics Substitution) · IP #35 Changing properties (Parameter Changes) · IP #38 Use strong oxidizers (Strong Oxidants) · IP #39 Inert environment (Inert Atmosphere) |
| 6 | Bypass | IP #25 Self service (Self-service) · IP #6 Multi-functionality (Universality) · IP #13 The other way round (The Other Way Around) |

## 3. Злотин/Зусман — дословно

| № | Стратегия | Принципы |
|---|---|---|
| 1 | Separation in Space | IP #1 Segmentation · IP #2 Taking out (Separation) · IP #3 Local Quality · IP #17 Another Dimension (Transition to Another Dimension) · IP #13 Other Way Around (The Other Way Around) · IP #14 Curvature (Spheroidality and Curvature) · IP #7 Nested Doll (Nesting) · IP #30 Flexible Shells/Thin Films (Flexible Shells and Thin Films) · IP #4 Asymmetry · IP #24 Intermediary · IP #26 Copying |
| 2 | Separation in Time | IP #15 Dynamics (Dynamization) · IP #10 Prior Action (Preliminary Action) · IP #19 Periodic Action · IP #11 Beforehand Cushioning (In-advance Cushioning) · IP #16 Partial or Excessive Action (Partial or Excessive Actions) · IP #21 Skipping · IP #26 Copying · IP #18 Mechanical Vibration · IP #37 Thermal Expansion · IP #34 Discarding & Recovering (Discarding and Recovering) · IP #9 Prior Counter-Action (Preliminary Anti-action) · IP #20 Continuity of Useful Action |
| 3 | Separation on Condition | IP #35 Parameter Changes · IP #32 Colour Changes (Color Changes) · IP #36 Phase Transition (Phase Transitions) · IP #31 Porous Materials · IP #38 Strong Oxidants · IP #39 Inert Atmosphere · IP #28 Mechanics Substitution · IP #29 Pneumatics & Hydraulics (Pneumatics and Hydraulics) |
| 4 | Separation between the parts and the whole | IP #1 Segmentation · IP #3 Local Quality · IP #5 Combining (Merging) |
| 5 | Transition to Alternative System | см. 5.1–5.4 |
| 5.1 | Transition to Sub-System | IP #1 Segmentation · IP #25 Self-Service (Self-service) · IP #40 Composite Materials · IP #33 Homogeneity · IP #12 Equi-Potentiality (Equipotentiality) |
| 5.2 | Transition to Super-System | IP #5 Merging · IP #6 Universality · IP #23 Feedback · IP #22 Blessing In Disguise |
| 5.3 | Transition to Alternative System | IP #27 Cheap/Short Living (Cheap Short-living Objects) |
| 5.4 | Transition to Inverse System | IP #13 Other Way Around (The Other Way Around) · IP #8 Counter-Weight (Anti-weight) |

В `40_principles.yaml` иначе: #2 Taking out · #11 Beforehand cushioning · #15 Dynamics · #17 Another dimension · #21 Skipping / Rushing · #22 Blessing in disguise / Convert harm into benefit.

## 4. Применимость (Terminology §5; Л — Литвин, З — З/З)

| Стратегия | Условие и проверка |
|---|---|
| Space (Л1, З1) | Места требований НЕ пересекаются (разметить области; общая точка — неприменима). |
| Time (Л2, З2) | Периоды НЕ пересекаются: разные, но пересекающиеся не годятся (дверь — компромисс, а не решение). |
| Relation (Л3) · Condition (З3) | Обоснования — от РАЗНЫХ компонентов (надсистема считается: собака vs вор) И найдено различающее свойство. |
| System level (Л4) · parts and whole (З4) | Применима в принципе всегда; «неприменимо» — только после неудачной попытки вывести решение. |
| Satisfy (Л5) | Требования относятся почти, но не точно к одному свойству. |
| Bypass (Л6) · Transition to Alternative System (З5) | Противоречие следует из принципа действия (operating principle), а не из назначения (purpose). |

## 5. Порядок работы

1. ФП в полной форме, оба обоснования, ключевая задача.
2. Проверить каждую стратегию обоих вариантов по §4; «неприменима» — с причиной.
3. Применимость определяется УСЛОВИЕМ (разд. 4), а не наличием идеи: сначала проверка — идея рождается только
   для стратегии, чьё условие выполнено. На каждую применимую — ≥1 идея на каждый используемый принцип (`IP #N Name`); для ВСЕХ применимых.
4. Bypass / Transition to Alternative System — последнее средство.
5. Рекомендованные принципы — короткий путь, не ограничение: все 40 разрешены.

## 6. Примеры (Litvin §4)

| Противоречие | Стратегия | Идея |
|---|---|---|
| Ликёр: горячий, чтобы снизить вязкость, И холодный, чтобы не расплавить оболочку конфеты | Time: разные моменты | #15 Dynamization, #10 Preliminary Action, #34 Discarding and Recovering: замороженная начинка, оболочка отлита вокруг |
| Гараж: закрыт, чтобы машина не намокла, И открыт, чтобы заехать | Space: области не пересекаются | #1 Segmentation, #2 Separation, #3 Local Quality: навес. Обоснование «от воров» — области пересекаются, навес не решение |
| Ремень: мягкий, чтобы идти вокруг шкива, И жёсткий, чтобы передать силу | System level | звенья жёсткие, цепь в целом гибкая |
| Котёл паровоза: стенка толстая, чтобы держать давление пара, И тонкая, чтобы локомотив был лёгким | Bypass (принцип действия «пар») | электро- или дизельная тяга |

## 7. Как агент использует файл

1. Этап 2 LITE: в `03_ikr.md` — ФП по §1.
2. Туда же таблицу «стратегия | применима? почему | принципы | идея» — по строке на каждую стратегию обоих вариантов.
3. «Неприменима» — только с причиной.
4. Идеи — вход для `04_principles.md`, `05_concepts.md`; компромисс запрещён.
