<img src="../../images/heroes/1052.webp" alt="Hellbringer" width="220">

# Хеллбрингер (Hellbringer)

> **Роли:** мид · мягкий саппорт · **Классы:** магия · управление юнитами · **Сложность:** 4.5 из 5 · **Команда:** Адские орды

## Легенда

Во время войны со Зверями многие люди стали мастерами призыва демонов, сражающихся на стороне Легиона. Некоторые пристрастились к этому нечестивому действу и, даже когда Адские орды восстали против своих хозяев, продолжали проводить тёмные ритуалы. Один такой чернокнижник известен лишь как Хеллбрингер — ныне капитан армии Адских орд и, пожалуй, самый презираемый человек во всём Нуэрте.

<details><summary>Оригинал (EN)</summary>

During the war against the Beasts, many humans became experts in summoning daemons to fight alongside the Legion. Some became addicted to this unholy act, and even when the Hellbourne turned against their masters, continued to invoke the dark rituals. One such warlock is known only as Hellbringer, now a captain in the Hellbourne army and perhaps the most despised man on Newerth.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Удар демона (Demon Strike) | активная |
| W | Демоническая волна (Demonic Wave) | активная |
| E | Зловещее присутствие (Evil Presence) | активная |
| R | Призыв Мальфаса (Summon Malphas) | ультимативная |

### Q — Удар демона (Demon Strike)

<img src="../../images/abilities/1027.webp" alt="Demon Strike" loading="lazy" width="80">

Призывает демона по выбранному вектору, который через небольшую задержку наносит 80 / 120 / 120 / 160 магического урона и накладывает на противников страх на 1 секунду.

Заряды восстанавливаются каждые 15 секунд. Максимум 1 / 1 / 2 / 2 зарядов.

<details><summary>Оригинал (EN)</summary>

Summon a demon in a targeted vector that will deal 80 / 120 / 120 / 160 Magic Damage and apply a 1 second Fear to enemies after a short delay.

Charges refresh every 15 seconds. Max of 1 / 1 / 2 / 2 charges.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 1 сек |
| Время произнесения | 0.75 сек |
| Радиус | 600 |
| Заряды | 1 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Hellbringer_Ability1` |

### W — Демоническая волна (Demonic Wave)

<img src="../../images/abilities/1034.webp" alt="Demonic Wave" loading="lazy" width="80">

Посылает волну, несущую болезнь, которая наносит 150 / 210 / 280 / 360 магического урона в течение 5 / 6 / 7 / 8 секунд.

<details><summary>Оригинал (EN)</summary>

Send a disease ridden wave that deals 150 / 210 / 280 / 360 Magic Damage over 5 / 6 / 7 / 8 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 120 / 140 / 160 |
| Перезарядка | 15 сек |
| Время произнесения | 0.75 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Hellbringer_Ability2` |

### E — Зловещее присутствие (Evil Presence)

<img src="../../images/abilities/1037.webp" alt="Evil Presence" loading="lazy" width="80">

Отправляет вашего прислужника выполнить вашу волю в указанной точке, накладывая на противников в радиусе замедление скорости передвижения на 25% на 5 секунд. Поражённые противники также получают -1 / 2 / 3 / 4 магической брони и исцеляют Хеллбрингера на 15 / 20 / 25 / 30% получаемого ими урона в течение 5 / 6 / 7 / 8 секунд.

Демон пассивно исцеляет Хеллбрингера на 4 / 8 / 12 / 16% всего нанесённого урона, пока он жив.

<details><summary>Оригинал (EN)</summary>

Send your minion to do your bidding at target location, applying a 25% Movement Speed Slow for 5 seconds to enemies within radius. Affected enemies also receive -1 / 2 / 3 / 4 Magic Armor and heal Hellbringer for 15 / 20 / 25 / 30% of Damage they receive for 5 / 6 / 7 / 8 seconds.

The demon passively heals Hellbringer for 4 / 8 / 12 / 16% of all damage dealt while it is alive.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 65 / 80 / 95 / 110 |
| Перезарядка | 11 сек |
| Время произнесения | 0.75 сек |
| Радиус | 325 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Hellbringer_Ability3` |

### R — Призыв Мальфаса (Summon Malphas)

<img src="../../images/abilities/1048.webp" alt="Summon Malphas" loading="lazy" width="80">

Призывает большого демона в указанной точке, нанося 100 магического урона и ещё 50 / 100 / 150 магического урона в течение 3 секунд и накладывая стан на 1 секунду на всех противников в области.

Мальфас наносит 20 / 40 / 60 улучшенного магического урона в секунду противникам в радиусе 225 вокруг себя, имеет 20 / 40 / 60 бонусной скорости атаки и наносит на 25% больше урона по строениям.

Посох мастера: через 0.25 секунды после первого применения в точке назначения происходит второе применение этой способности, призывающее второго Мальфаса. Снижает макс. здоровье и урон от атаки Мальфаса на 25%.

<details><summary>Оригинал (EN)</summary>

Summon a large demon at target location, dealing 100 Magic Damage and another 50 / 100 / 150 Magic Damage over 3 seconds and applying a 1 second Stun to all enemies in the area.

Malphas deals 20 / 40 / 60 Superior Magic Damage per second to enemies in a 225 radius around him, has 20 / 40 / 60 bonus Attack Speed and deals 25% more damage to buildings.

Staff of the Master: A second instance of this ability occurs at the target destination 0.25 seconds after the initial spellcast, spawning a second Malphas. Reduces Malphas Max Health and Attack Damage by 25%.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 300 / 400 |
| Перезарядка | 160 сек / 140 сек / 120 сек |
| Время произнесения | 0.75 сек |
| Радиус | 600 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Hellbringer_Ability4` |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 17 (+2.2 с уровнем) |
| Ловкость | 12 (+1.4 с уровнем) |
| Интеллект | 20 (+2.8 с уровнем) |
| Скорость передвижения | 295 |
| Скорость поворота | 630 |
| Здоровье | 150 |
| Регенерация здоровья | 0.25 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 0 |
| Магическая броня | 5 |
| Дальность атаки | 550 |
| Урон от атаки (мин.) | 29 |
| Урон от атаки (макс.) | 35 |
| Анимация атаки | 350 |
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
| Базовая сила | 17 +2.2 |
| Базовая ловкость | 12 +1.4 |
| Базовый интеллект | 20 +2.8 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | дальний бой |
| Дальность атаки | 550 (Ranged) |
| Анимация атаки | 0.35/0.85 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 1.68 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 1.61 |
| Базовая регенерация маны | 1.01 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 295 |
| Скорость поворота | 630 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 1 из 5 |
| мид | 5 из 5 |
| лес | 0 из 5 |
| офлейн | 2 из 5 |
| соло-офлейн | 0 из 5 |
| полный саппорт | 3 из 5 |
| мягкий саппорт | 4 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_Hellbringer` · id: `1052`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/hellbringer>
- Файл описания способностей: `docs/abilities.md#hellbringer`
