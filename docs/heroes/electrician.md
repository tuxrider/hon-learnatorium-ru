<img src="../../images/heroes/700.webp" alt="Electrician" width="220">

# Электрик (Electrician)

> **Роли:** мид · **Классы:** танк · контроль · **Сложность:** 3.5 из 5 · **Команда:** Адские орды

## Легенда

Лучшие шпионы Легиона лишь несколько месяцев назад узнали о безумном археологе, чья противоестественная жажда знаний привела его к запретному союзу с Адскими ордами. Его открытия были использованы для создания Штурмовиков — людей, слитых с Древней технологией и пульсирующих буйной энергией. Эти ужасающие гибриды несут на спине резервуар жидкой молнии и используют его содержимое и как меч, и как щит.

<details><summary>Оригинал (EN)</summary>

The finest Legion spies learned mere months ago of a mad archaeologist whose unnatural thirst for knowledge led him into a forbidden pact with the Hellbourne. His discoveries have been used to forge Shocktroopers, men fused with Ancient technology, pulsing with violent energy. These horrifying hybrids bear a tank of liquid lightning upon their backs, and they wield its contents as both sword and shield.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Статическая хватка (Static Grip) | активная |
| — | Электрический щит (Electric Shield) | пассивная |
| E | Поглощение энергии (Energy Absorption) | активная |
| R | Очищающий разряд (Cleansing Shock) | ультимативная |

### Q — Статическая хватка (Static Grip)

<img src="../../images/abilities/686.webp" alt="Static Grip" loading="lazy" width="80">

Создайте связь с врагом, чтобы держать его Статической хваткой до 2 / 2.4 / 2.8 / 3.2 секунды, нанося 40 / 50 / 60 / 70 магического урона в секунду и оглушая и обездвиживая его.

Связь разрывается, если цель очищается от эффектов или если расстояние между Электриком и целью превышает 750 ед.

<details><summary>Оригинал (EN)</summary>

Create a link with an enemy to Static Grip them for up to 2 / 2.4 / 2.8 / 3.2 seconds, dealing 40 / 50 / 60 / 70 Magic Damage per second and stunning and rooting them.

The link is broken if the target is dispelled or if the distance between Electrician and the target exceeds 750 units.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 14 сек |
| Время произнесения | 0.3 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Electrician_Ability1` |

### • — Электрический щит (Electric Shield)

<img src="../../images/abilities/690.webp" alt="Electric Shield" loading="lazy" width="80">

Создайте щит на 12 секунд, используя до 20% макс. маны (требуется минимум 10 маны), который поглощает 50% входящего урона в объёме до 0.75 / 0.9 / 1.05 / 1.2× от маны, потраченной при применении, и наносит 15 / 30 / 45 / 60 магического урона в секунду ближайшим вражеским юнитам. Можно активировать во время произнесения.

Посох мастера превращает Электрический щит в переключаемый режим. Если мана Электрика достигает 0, эффект ауры урона от Электрического щита остаётся активным.

<details><summary>Оригинал (EN)</summary>

Create a shield for 12 seconds using up to 20% of Max Mana (minimum of 10 Mana required) that absorbs 50% of incoming damage up to 0.75 / 0.9 / 1.05 / 1.2x the Mana used on cast that deals 15 / 30 / 45 / 60 Magic Damage per second to nearby enemy units. Can be activated while channeling.

Staff of the Master changes Electric Shield to a Toggle. If Electrician's Mana reaches 0, the damage aura effect from Electric Shield stays active.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 0.5 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Electrician_Ability2` |

### E — Поглощение энергии (Energy Absorption)

<img src="../../images/abilities/694.webp" alt="Energy Absorption" loading="lazy" width="80">

Высвободите энергию вокруг себя, нанося 85 / 150 / 215 / 280 магического урона ближайшим врагам и отнимая 8 / 10 / 12 / 14% их макс. маны, получая при этом 15 / 20 / 25 / 30 маны за каждого задетого врага (×3 за героев) и 25 скорости передвижения на 7 секунд, если вы кого-то задели, плюс 5 скорости передвижения за каждую задетую цель (макс. 40 бонусной скорости передвижения).

<details><summary>Оригинал (EN)</summary>

Discharge energy around you, dealing 85 / 150 / 215 / 280 Magic Damage to nearby enemies and removing 8 / 10 / 12 / 14% of their Max Mana, while gaining 15 / 20 / 25 / 30 Mana per enemy hit (x3 for heroes) and 25 Movement Speed for 7 seconds if you hit something, plus 5 Movement Speed per target hit ( max 40 bonus Movement Speed ).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 / 100 / 125 / 150 |
| Перезарядка | 13 сек |
| Время произнесения | 0.9 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Electrician_Ability3` |

### R — Очищающий разряд (Cleansing Shock)

<img src="../../images/abilities/697.webp" alt="Cleansing Shock" loading="lazy" width="80">

Отправьте мощный разряд в юнита: если это противник, он снимает баффы и накладывает постепенно ослабевающее замедление скорости передвижения на 40 / 60 / 80%; если это союзник, он снимает дебаффы и увеличивает его скорость передвижения на 30 / 40 / 50%.

Мгновенно убивает вражеские иллюзии и наносит 700 / 850 / 1000 чистого урона призванным вражеским юнитам. Разряд переходит по цепочке к 0 / 1 / 2 дополнительным ближайшим целям.

Посох мастера: радиус эффекта увеличен до 700. Теперь также создаёт союзную область действия Очищающего разряда при нацеливании на врага (и вражескую область действия Очищающего разряда при нацеливании на союзника).

<details><summary>Оригинал (EN)</summary>

Send a powerful shock towards a unit, removing buffs and applying a tapering 40 / 60 / 80% Movement Speed slow if it's an Enemy, removing debuffs and increasing their Movement Speed by 30 / 40 / 50% if it's an Ally.

Instantly kills enemy illusions and deals 700 / 850 / 1000 True Damage to summoned enemy units. Shock chains to 0 / 1 / 2 additional nearby targets.

Staff of the Master: The effect radius is increased to 700. Now also spawns an ally area instance of Cleansing Shock when targeting an enemy (and an enemy instance of Cleansing Shock when targeting an ally).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 25 / 35 / 45 |
| Перезарядка | 9 сек |
| Время произнесения | 0.8 сек |
| Радиус | 0 / 500 / 500 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Electrician_Ability4_Allies` |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 23 (+2.4 с уровнем) |
| Ловкость | 13 (+2 с уровнем) |
| Интеллект | 25 (+1.8 с уровнем) |
| Скорость передвижения | 300 |
| Скорость поворота | 540 |
| Здоровье | 150 |
| Регенерация здоровья | 1 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 0.68 |
| Магическая броня | 5 |
| Дальность атаки | 150 |
| Урон от атаки (мин.) | 30 |
| Урон от атаки (макс.) | 38 |
| Анимация атаки | 500 |
| Перезарядка атаки | 1700 |
| Обзор (день) | 1 800 |
| Обзор (ночь) | 800 |
| Радиус агрессии | 600 |
| Тип боя | Hero |
| Тип атаки | melee |

## Витрина характеристик (со страницы героя)

**Характеристики**

| Параметр | Значение |
| --- | --- |
| Основная характеристика | Strength |
| Базовая сила | 23 +2.4 |
| Базовая ловкость | 13 +2 |
| Базовый интеллект | 25 +1.8 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | ближний бой |
| Дальность атаки | 150 (Melee) |
| Анимация атаки | 0.50/0.45 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 2.50 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 2.84 |
| Базовая регенерация маны | 1.26 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 300 |
| Скорость поворота | 540 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 2 из 5 |
| мид | 5 из 5 |
| лес | 0 из 5 |
| офлейн | 2 из 5 |
| соло-офлейн | 0 из 5 |
| полный саппорт | 0 из 5 |
| мягкий саппорт | 0 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_Electrician` · id: `700`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/electrician>
- Файл описания способностей: `docs/abilities.md#electrician`
