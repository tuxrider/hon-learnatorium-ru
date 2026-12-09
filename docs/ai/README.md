# Машинный слой справочника Heroes of Newerth (RU)

Данные выгружены из <https://heroesofnewerth.com/ru/learnatorium/> 2026-12-09.
Игровые тексты на сайте англоязычные (русская локализация сайта переводит только интерфейс),
поэтому русские строки получены переводом по фиксированному словарю терминов (`../GLOSSARY.md`).

## Файлы

| Файл | Что внутри |
| --- | --- |
| `heroes.json` | массив из 112 объектов героя |
| `items.json` | массив из 230 объектов предмета (196 с страницей в обучении) |
| `abilities_all.json` | плоский список всех способностей (450 у героев + 128 у нейтралов/предметов) |
| `corpus.jsonl` | параллельный корпус: по строке на текстовый сегмент |
| `en2ru.json`, `ru2en.json` | соответствие нормализованных текстов |
| `index.json` | счётчики и карты имён (EN/RU → slug / game name) |

## Схема записи героя (`heroes.json`)

- `slug` — адрес страницы: `docs/heroes/<slug>.md`, `site/heroes/<slug>.html`;
- `name_ru`, `name_en`, `game_name` (`Hero_Accursed`), `id` — числовой id в игре;
- `team` — `Hellbourne` / `Legion`; `roles[]`, `tags[]` — русские названия, `roles_en`, `tags_en` — оригинал;
- `difficulty` — оценка сложности от 0 до `difficulty_max`;
- `attributes` — `{"strength": [база, прирост_за_уровень], ...}`;
- `base` — стартовые показатели из игровых данных (скорость, броня, урон и т. д.);
- `lore_ru` / `lore_en` — сюжетный текст страницы героя;
- `abilities[]` — см. схему способности ниже, порядок = Q, W, E, R (у Behemoth и Devourer пять способностей);
- `stat_cards[]`, `role_ratings[]` — витрина характеристик и оценки ролей со страницы сайта;
- `icon_file` — локальный путь к иконке (`images/heroes/342.webp`), `icon_url` — оригинальный адрес.

## Схема способности (`abilities_all.json`)

`key` (имя в игровых данных, например `Ability_Accursed1`), `slot`, `name_ru`, `name_en`,
`hero` (slug владельца, `null` для нейтралов и предметов), `kind` (`active` / `passive` / `ultimate`),
`desc_ru`, `desc_en`, `mana_cost[]`, `cooldown[]` (секунды), `cast_time[]` (миллисекунды) и
`cast_time_text[]` (готовая строка), `range[]`, `target_radius[]`, `max_charges`, `max_level`,
`required_level[]` (уровни героя для изучения), `status_effects[]` (внутренние имена `State_*`),
`icon_file`, `icon_url`, `translated`.

Числовые массивы идут по уровням способности: первый элемент — уровень 1. Пустой массив — поле не задано.

## Схема предмета (`items.json`)

`slug`, `name_ru`, `name_en`, `game_name` (`Item_AbyssalSkull`), `id`, `cost` (золото),
`cost_text` (строка цены с страницы), `shop_categories[]` (где продаётся), `tags[]`,
`desc_ru`/`desc_en` (служебное описание, например про разборку), `flavor_ru`/`flavor_en`
(то, что показывает игра в описании), `tooltips[]` — блоки тултипа с построчным переводом
(`heading_en`/`heading_ru`, `lines[]` с `en`, `ru`, `class`), `bonuses{}` — числовые бонусы из
игровых данных с русскими подписями, `components[]` (из чего собирается, включая рецепт; `name_en` + `name_ru`),
`upgrades[]` (во что собирается), `mana_cost`, `cooldown`, `charge_cost`, `stock`,
`action_type` (код из игры), `icon_file`, `listed`.

## Как искать

1. Название: таблицы `hero_by_en`, `hero_by_ru`, `item_by_*`, `ability_by_*` в `index.json`.
2. По смыслу: читать `corpus.jsonl` (`kind` = `ability_desc`, `item_tip`, `hero_lore`, …) и контекст в поле `context`.
3. Если `translated: false` — перевод сегмента не загружен, в `ru` лежит оригинал; полный список в `../docs/_coverage.md`.

## Ограничения

- Числа соответствуют игре на дату выгрузки; баланс меняется с патчами.
- Гайды-сборки игроков (99 штук) в слой не включены намеренно.
- Строки интерфейса (например `+24 Attack Damage`) переведены по словарю терминов, а не взяты из русской
  локализации игры — её у этой версии клиента нет.
