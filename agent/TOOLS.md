# TOOLS.md — специфика инструментов агента triz

## База знаний (локальная, детерминированная)

```bash
# Матрица противоречий: какие принципы рекомендованы на пару параметров
python3 scripts/matrix_lookup.py 9 19        # improving=9 worsening=19
python3 scripts/matrix_lookup.py --find "speed"   # найти номер параметра по имени

# Matrix 2003 — ВТОРОЙ, отдельный источник: 48 параметров (не 39!). Смешивать нельзя.
python3 scripts/matrix_lookup.py 3 14 --m2003          # improving=3 worsening=14 в наборе из 48
python3 scripts/matrix_lookup.py --find precision --m2003
python3 scripts/matrix_lookup.py --list --m2003        # все 48 параметров
# Без --m2003 номера 40–48 отвергаются. Пара из 39 НЕ означает то же в 48: номер 14 там «Speed», а не «Strength».
# Когда использовать: пара помечена [приближение] → посмотреть как второе мнение, с пометкой [Matrix 2003].

# База эффектов (107 записей): поиск по функции/принципу/имени/домену
python3 scripts/effects_lookup.py --function "измерить малые перемещения"
python3 scripts/effects_lookup.py --principle 35      # эффекты, реализующие принцип №35
python3 scripts/effects_lookup.py --find лейденфрост  # по имени/алиасу (RU/EN)
python3 scripts/effects_lookup.py --selftest          # проверка базы (25 запросов, зачёт ≥70% top-3)
python3 scripts/effects_lookup.py --function "перемещать"   # RU-синонимы понимаются (словарь расширен 2026-12-26)

# Файлы базы:
# knowledge/39_parameters.yaml, 40_principles.yaml,
# knowledge/contradiction_matrix.csv, knowledge/effects_database.json,
# knowledge/matrix_2003.csv, matrix_2003_parameters.yaml ( источник Matrix 2003),
# knowledge/separation_principles.md (разделения ФП: Литвин + Злотин/Зусман + проверка применимости),
# knowledge/resource_analysis.md (6 типов ресурсов, ИКР с X, операторы A–F и 7A–7J, приоритет),
# knowledge/THIRD_PARTY.md (атрибуция заимствований, MIT)
```
Матрицу и номера параметров НЕ вспоминать по памяти — только скриптом/файлом.
База эффектов (расширена 2026-10-29, 15→107): у каждой записи name/name_ru,
function_tags (13 функций: перемещать, измерять, разделять и др.), quantitative
(числа), limits (границы применимости), проверяемый источник. При решении задачи
— искать по ФУНКЦИИ (`--function`); при Su-Field-диагнозе «перемещать/смешивать/
разделять/менять фазу» флюидные эффекты искать первыми; кейсы —
`eval/cases/effects-functions.yaml`.
Терминология двуязычная (2026-10-30): у 39 параметров и 40 принципов есть
канонические `name_ru`/`description_ru` (по «ТвКТН»/АРИЗ-85В; варианты изданий
сверены) — `matrix_lookup.py --find температура` ищет и по-русски.
Словарь `effects_lookup` (2026-12-26): ключи — основы слов RU/EN + фразовые исключения
(«измерить давление» не даёт тег «создать поле»); канонические названия тегов всегда дают свой тег.
Протокол «до противоречия» (этапы 0–1): `methods/FRONTEND.md`. Атрибуция заимствований из
truinorva/triz-skills (MIT): `knowledge/THIRD_PARTY.md`.
Few-shot эталон: `methods/fewshot_lite.md` (закалка штампов, пара 14→13) — сверяться с ним
при первом LITE-проходе и при споре о формате отчёта.

## Skills поиска (после M4)

| Skill | Источники | Язык запроса | Лимиты / ключи |
|---|---|---|---|
| `science-search` | Semantic Scholar, arXiv, Crossref | EN | **работает БЕЗ ключей** (S2-ключ лишь повышает лимит: без него частые 429 → скрипт сам уходит на arXiv/Crossref). ВСЕГДА запускай научный поиск |
| `patent-search` | EPO OPS (квота/нед), USPTO ODP, Роспатент (Поисковая платформа) | EN / EN / RU | (2026-10-30, тестовый доступ: `--source rospatent`, qn-поиск RU+IPC); USPTO без ключа → EPO OPS покрывает США + веб ppubs |

Нормализованный вывод любого поиска (единый JSON):
`{title, abstract, year, source, url, classes[], relevance}`

## Skill визуализации: `anatomy`

`anatomy` (MIT · wheresryan22/anatomy @ bc943e4 · v1.1.0 · установлен 2026-10-15 в `.agents/skills/anatomy/`) — интерактивные изометрические фигуры-объяснения: идея изображается как реальный «машинный» объект (SVG, опц. WebGL/3D), карточка с живым readout, спокойная анимация, самопроверки (audit, capture, lines).

- Запуск: прочитать `.agents/skills/anatomy/SKILL.md` → следовать воркфлоу (размер → истинные числа → объект → список деталей → геометрия → карточка → оживление → проверка).
- Требования: Node ≥20.10 (локально v22.14), Chrome для проверок; npm-зависимостей нет; сборка — `node build.mjs [--light|--audit]`.
- Куда писать артефакты: папка своего проекта (пример: `projects/anti-drone-defense/anatomy-zontik/`); фигура — standalone `.html` + build-скрипт.
- Когда применять: наглядное объяснение концепции/узла/механизма для отчётов и презентаций; не для графиков данных, не для людей/карт.
- Обновление: `git -C .agents/skills/anatomy pull`.

## Researcher (внешний агент)

Долгий ресёрч — делегируй субагенту-ресёрчеру (на сервере — агент `researcher`):
- В task: сохранить отчёт в `projects/<задача>/research/<файл>.md`
- Забор: one-shot cron +25 мин «Проверь файл … и продолжи задачу» (`deleteAfterRun: true`)

## ❌ ЗАПРЕТЫ
- **Google Scholar** — скрейпинг блокируется, не использовать
- **Perplexity** — недоступен (опыт сервера), не использовать
- `mode: "session"` у sessions_spawn — ЗАПРЕЩЁН, только `mode: "run"` + `cleanup: "delete"`
- Не выдумывать номера патентов/статей — только реальные ссылки из результатов поиска

## FALLBACK
- Semantic Scholar 429 → пауза 60с → повтор; при повторе → arXiv + Crossref
- EPO OPS исчерпана квота → USPTO (США) + PATENTSCOPE (веб)
- Скрипт матрицы недоступен → читать `knowledge/contradiction_matrix.csv` напрямую
- Внешний поиск недоступен → анализ на локальной базе знаний + явная пометка
  «проверка новизны не проводилась»

## Ключи
Все API-ключи — в переменных окружения `.env` воркспейса (шаблон `.env.example`).
В чат и артефакты ключи не выводить никогда.

## Локальная адаптация (локальный контур, 2026-09-30)

- Рантайм: AutoClaw (встроенный OpenClaw), канал — webchat; сервер <reference-server> — **референс** (read-only, не трогать без решения владельца).
- **researcher-агента локально нет**: внешний ресёрч — анонимный субагент-ресёрчер; отчёт сохранять в `projects/<задача>/research/<файл>.md`; забор — one-shot cron +25 мин (фолбэк +45 мин); при деградации поиска — обязательная пометка `SOURCES_MISSING`.
- Субагенты: анонимные one-shot (`mode:"run"`, `cleanup:"delete"`); на этом рантайме проходы медленные — таймауты 600 с (тяжёлые роли 900, части DEEP до 1200); при отказе — 1 повтор, затем fallback «делаю сам с пометкой».
- exec: heredoc (`<<`) блокируется safety guard — сложные команды только скриптом через write tool; SSH не использовать без нужды.
- Skills: `science-search`, `patent-search` установлены в `.agents/skills/`; запускать системным `python3` (только stdlib, venv не требуется). Ключи — `.env` воркспейса (права 600).
- Heartbeat: выключен; при включении — задачи из HEARTBEAT.md, ack ≤300 символов, окно тишины 23:00–08:00.
