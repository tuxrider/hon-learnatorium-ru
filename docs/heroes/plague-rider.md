<img src="../../images/heroes/1589.webp" alt="Plague Rider" width="220">

# Чумной Всадник (Plague Rider)

> **Роли:** соло-офлейн · мягкий саппорт · **Классы:** магия · **Сложность:** 1 из 5 · **Команда:** Адские орды

## Легенда

Чумного Всадника выдаёт зловоние заразы, ощутимое за много миль, — зловещее предупреждение о болезнях, следующих по его пятам. Восседая на своём неживом скакуне и вознесённый над землёй облаком зловонных мух, Чумной Всадник сеет недуги в равной мере среди друзей и врагов, и всё это ради того, чтобы распространить болезнь по землям Нуэрта.

<details><summary>Оригинал (EN)</summary>

The pestilential stench of the Plague Rider can be smelled for miles, a foul warning of the diseases following in its wake. Mounted atop his undead steed, carried aloft on a stinking cloud of flies, the Plague Rider sows sickness among friends and enemies alike, all with the end of spreading disease across the lands of Newerth.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Зараза (Contagion) | активная |
| W | Осквернение земли (Earthblight) | активная |
| E | Угасание (Extinguish) | активная |
| R | Чумной носитель (Plague Carrier) | ультимативная |

### Q — Зараза (Contagion)

<img src="../../images/abilities/1572.webp" alt="Contagion" loading="lazy" width="80">

Заразите вражеского юнита заразой, нанося цели 120 / 190 / 260 / 330 магического урона, а вражеским юнитам в радиусе 200 вокруг цели — 75 / 100 / 125 / 150 магического урона. Убийство целевого юнита удваивает урон по области против ближайших крипов.

Поражённые враги получают замедление скорости передвижения на 30% на 2.5 / 3 / 3.5 / 4 сек.

<details><summary>Оригинал (EN)</summary>

Infect an enemy unit with contagion, dealing 120 / 190 / 260 / 330 Magic Damage to the target and 75 / 100 / 125 / 150 Magic Damage to enemy units in a 200 radius around the target. Killing the targeted unit will double the area damage against nearby creeps.

Enemies hit receive a 30% Movement Speed Slow for 2.5 / 3 / 3.5 / 4 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 125 / 150 / 175 / 200 |
| Перезарядка | 8 сек |
| Время произнесения | 1.1 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_PlagueRider_Ability1_Slow` |

### W — Осквернение земли (Earthblight)

<img src="../../images/abilities/1575.webp" alt="Earthblight" loading="lazy" width="80">

Оскверните землю под врагами в указанном месте, нанося 40 / 60 / 80 / 100 магического урона, снижая их магическую броню на -1 / -2 / -3 / -4, удерживая их и медленно затягивая обратно в исходную точку в течение 2.5 / 3 / 3.5 / 4 сек.

Если цель отойдёт оттуда более чем на 350 ед., её лишь один раз принудительно вернёт в исходную позицию.

<details><summary>Оригинал (EN)</summary>

Blight the earth underneath your enemies at target location, dealing 40 / 60 / 80 / 100 Magic Damage and reducing their magic armor by -1 / -2 / -3 / -4, Restraining them and slowly pulling them back to their starting location for 2.5 / 3 / 3.5 / 4 seconds.

If the target moves more than 350 units away from there, they will be forced back to the original position only once.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 90 / 95 / 100 |
| Перезарядка | 18 сек / 16 сек / 14 сек / 12 сек |
| Время произнесения | 0.3 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_PlagueRider_Ability2_Effect` |

### E — Угасание (Extinguish)

<img src="../../images/abilities/1583.webp" alt="Extinguish" loading="lazy" width="80">

Пожертвуйте союзным неигровым крипом, чтобы получить 20 / 40 / 60 / 80% его текущего здоровья в виде маны.

Уровень 4 этой способности можно применять на вражеских и нейтральных неигровых крипах.

<details><summary>Оригинал (EN)</summary>

Sacrifice an ally NPC creep to grant you 20 / 40 / 60 / 80% of its current Health in Mana.

Level 4 of this ability can be cast on enemy and neutral NPC creeps.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 45 сек / 40 сек / 35 сек / 30 сек |
| Время произнесения | 1.1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Чумной носитель (Plague Carrier)

<img src="../../images/abilities/1586.webp" alt="Plague Carrier" loading="lazy" width="80">

Выпустите Чумного носителя в целевого вражеского юнита, нанося 280 / 370 / 460 магического урона, накладывая мини-стан и замедление скорости передвижения на 30% на 3 сек. Он отскакивает 10 раз между ближайшими врагами.

Чумной носитель мгновенно убивает неэлитных крипов-питомцев, но вы получаете 60 / 80 / 100% опыта и золота от Древних.

Посох мастера заставляет Чумного носителя отскакивать бесконечно.

<details><summary>Оригинал (EN)</summary>

Let loose a Plague carrier at target enemy unit, dealing 280 / 370 / 460 Magic Damage, applying a Mini-Stun and a 30% Movement Speed Slow for 3 seconds. It bounces 10 times between nearby enemies.

Plague carrier will instantly kill non-Elite Pet creeps, but receive 60 / 80 / 100% Experience and Gold from Ancients.

Staff of the Master causes Plague carrier to bounce infinitely.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 350 / 500 |
| Перезарядка | 90 сек / 75 сек / 60 сек |
| Время произнесения | 1.1 сек |
| Радиус | 600 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_PlagueRider_Ability4` |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 19 (+1.6 с уровнем) |
| Ловкость | 15 (+1.8 с уровнем) |
| Интеллект | 20 (+3.3 с уровнем) |
| Скорость передвижения | 300 |
| Скорость поворота | 630 |
| Здоровье | 150 |
| Регенерация здоровья | 0.25 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 1.4 |
| Магическая броня | 5 |
| Дальность атаки | 600 |
| Урон от атаки (мин.) | 24 |
| Урон от атаки (макс.) | 33 |
| Анимация атаки | 460 |
| Перезарядка атаки | 1700 |
| Обзор (день) | 1 800 |
| Обзор (ночь) | 800 |
| Радиус агрессии | 800 |
| Тип боя | Hero |
| Тип атаки | ranged |

## Витрина характеристик (со страницы героя)

**Характеристики**

| Параметр | Значение |
| --- | --- |
| Основная характеристика | Intelligence |
| Базовая сила | 19 +1.6 |
| Базовая ловкость | 15 +1.8 |
| Базовый интеллект | 20 +3.3 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | дальний бой |
| Дальность атаки | 600 (Ranged) |
| Анимация атаки | 0.46/0.54 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 3.50 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 1.77 |
| Базовая регенерация маны | 1.01 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 300 |
| Скорость поворота | 630 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 0 из 5 |
| мид | 2 из 5 |
| лес | 0 из 5 |
| офлейн | 2 из 5 |
| соло-офлейн | 5 из 5 |
| полный саппорт | 3 из 5 |
| мягкий саппорт | 5 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_PlagueRider` · id: `1589`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/plague-rider>
- Файл описания способностей: `docs/abilities.md#plague-rider`
