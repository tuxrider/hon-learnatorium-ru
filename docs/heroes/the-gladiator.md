<img src="../../images/heroes/1010.webp" alt="The Gladiator" width="220">

# Гладиатор (The Gladiator)

> **Роли:** мид · офлейн · **Классы:** физический · контроль · **Сложность:** 4 из 5 · **Команда:** Легион

## Легенда

Хотя судебный поединок уже давно был объявлен вне закона в Легионе людей, на окраинах цивилизации остались те, кто всё ещё практикует его. Когда между Легионом и Адскими ордами вспыхнула война, Гладиатор отправился в путь в поисках достойных противников, и каждый щелчок его могучего кнута звучал погребальным звоном для очередного демона.

<details><summary>Оригинал (EN)</summary>

Although trial by combat was long ago outlawed in the Legion of Man, on the fringes of civilization there are several who still practice it. When the war between the Legion and the Hellbourne broke out The Gladiator ventured forth in search of worthy opponents, each crack of his mighty whip sounding the death knell for another daemon.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Ловушка (Pitfall) | активная |
| W | Дуэль (Showdown) | активная |
| — | Бичевание (Flagellation) | пассивная |
| R | Призыв к оружию (Call to Arms) | ультимативная |

### Q — Ловушка (Pitfall)

<img src="../../images/abilities/985.webp" alt="Pitfall" loading="lazy" width="80">

Призовите Ловушку в указанном месте. Спустя 1.5 сек она подбрасывает вражеских юнитов в воздух на 1.5 сек, накладывает на них замедление скорости передвижения на 30% на 1 / 2 / 3 / 4 сек и наносит 75 / 150 / 225 / 300 магического урона.

После срабатывания даёт временный обзор вокруг Ловушки.

<details><summary>Оригинал (EN)</summary>

Summon a Pitfall at target location. After a 1.5 second delay, tosses enemy units in the air for 1.5 seconds and applies a 30% Movement Speed Slow for 1 / 2 / 3 / 4 seconds while also dealing 75 / 150 / 225 / 300 Magic Damage.

Grants temporary vision around the Pitfall after triggering.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 16 сек / 14 сек / 12 сек / 10 сек |
| Время произнесения | 0.2 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Gladiator_Ability1` |

### W — Дуэль (Showdown)

<img src="../../images/abilities/992.webp" alt="Showdown" loading="lazy" width="80">

Отметьте юнита для Дуэли: если это противник, он вернётся в отмеченную точку через 4 сек, а если союзник — через 7 сек. Способность можно применить повторно, чтобы вернуть юнита раньше. Даёт временный обзор вокруг метки Дуэли.

<details><summary>Оригинал (EN)</summary>

Mark a unit for Showdown, returning it to its marked location after 4 seconds if it's an enemy, or 7 seconds if it's an ally. It can be activated again to return the unit earlier. Grants temporary vision around the Showdown mark.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 |
| Перезарядка | 20 сек / 18 сек / 16 сек / 14 сек |
| Время произнесения | 0.4 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Gladiator_Ability2` |

### • — Бичевание (Flagellation)

<img src="../../images/abilities/997.webp" alt="Flagellation" loading="lazy" width="80">

Усильте свою следующую атаку, добавив 20 / 40 / 60 / 80 бонусного урона и 100% чистого урона рассечением в области 380 / 420 / 460 / 500.

При атаке союзных юнитов добавляется лишь 0.5x бонусного урона.

<details><summary>Оригинал (EN)</summary>

Empower your next attack with 20 / 40 / 60 / 80 Bonus Damage and 100% True Damage Cleave in a 380 / 420 / 460 / 500 AoE.

Only adds 0.5x Bonus Damage when attacking ally units.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 10 сек / 8 сек / 6 сек / 4 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Призыв к оружию (Call to Arms)

<img src="../../images/abilities/1000.webp" alt="Call to Arms" loading="lazy" width="80">

Призовите Колесницу, которая движется к указанной точке и наделяет союзников на своём пути +10% скорости передвижения и -50% получаемого урона на 6 сек. Сниженный урон наносится как снятие здоровья по окончании действия баффа.

Враги в конечной точке Колесницы получают 300 / 450 / 600 магического урона и оглушаются на 1 сек. Колесница даёт обзор во время движения и временный обзор после столкновения.

Посох мастера: позволяет союзным героям запрыгнуть в Колесницу, увеличивая урон на 10% и радиус на 75 за каждого союзного героя, при этом они больше не получают отложенный урон по окончании действия баффа.

<details><summary>Оригинал (EN)</summary>

Summon a Chariot that travels towards target location buffing allies in its path with 10% Movement Speed and -50% incoming damage for 6 seconds. The reduced damage is dealt as HP removal at the end of the buff.

Enemies at the Chariot's final location receive 300 / 450 / 600 Magic Damage and are stunned for 1 second. The Chariot grants vision while in motion & temporary vision after impact.

Staff of the Master: allows ally heroes to hop into the Chariot, increasing the damage by 10% and radius by 75 per ally hero, while no longer taking the delayed damage at the end of the buff.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 200 / 250 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Время произнесения | 0.4 сек |
| Радиус | 450 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Gladiator_Ability4` |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 24 (+3 с уровнем) |
| Ловкость | 14 (+1.2 с уровнем) |
| Интеллект | 18 (+2 с уровнем) |
| Скорость передвижения | 300 |
| Скорость поворота | 720 |
| Здоровье | 150 |
| Регенерация здоровья | 1 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 1.5 |
| Магическая броня | 5 |
| Дальность атаки | 150 |
| Урон от атаки (мин.) | 26 |
| Урон от атаки (макс.) | 36 |
| Анимация атаки | 400 |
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
| Базовая сила | 24 +3 |
| Базовая ловкость | 14 +1.2 |
| Базовый интеллект | 18 +2 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | ближний бой |
| Дальность атаки | 150 (Melee) |
| Анимация атаки | 0.40/0.50 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 3.46 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 2.92 |
| Базовая регенерация маны | 0.91 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 300 |
| Скорость поворота | 720 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 2 из 5 |
| мид | 5 из 5 |
| лес | 0 из 5 |
| офлейн | 4 из 5 |
| соло-офлейн | 1 из 5 |
| полный саппорт | 0 из 5 |
| мягкий саппорт | 0 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_Gladiator` · id: `1010`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/the-gladiator>
- Файл описания способностей: `docs/abilities.md#the-gladiator`
