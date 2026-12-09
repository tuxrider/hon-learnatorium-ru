<img src="../../images/heroes/618.webp" alt="Demented Shaman" width="220">

# Дементед Шаман (Demented Shaman)

> **Роли:** полный саппорт · **Классы:** защитный · **Сложность:** 3.5 из 5 · **Команда:** Адские орды

## Легенда

Нет для Звериной Орды большего позора, чем Дементед Шаман: один из её святейших жрецов, посвящённый в её сокровеннейшие тайны и величайшие предания, он предал свой народ и перешёл на сторону Адских орд. Он — сила порчи и негодования, высасывающий жизнь из земли, чтобы исцелять тех, кто её уничтожает, и побеждать тех, кто её защищает.

<details><summary>Оригинал (EN)</summary>

No greater shame has the Beast Horde than the Demented Shaman: one of their holiest priests, an initiate into their deepest secrets and greatest lore, who betrayed his people and turned to join the Hellbourne. He is a force of corruption and outrage, draining the life of the land to heal those who would destroy it and defeat those who would defend it.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Опутывание (Entangle) | активная |
| W | Волна исцеления (Healing Wave) | активная |
| E | Несокрушимость (Unbreakable) | активная |
| R | Грозовая туча (Storm Cloud) | ультимативная |

### Q — Опутывание (Entangle)

<img src="../../images/abilities/603.webp" alt="Entangle" loading="lazy" width="80">

Опутывает противника лозами, накладывая мини-стан и замедление скорости передвижения на 55%, нарастающее до 55 / 70 / 85 / 100% в течение 2 секунд. Затем цель оглушается на 0.3 / 0.6 / 0.9 / 1.2 секунды и получает 80 / 120 / 160 / 200 физического урона в течение 8 секунд.

<details><summary>Оригинал (EN)</summary>

Entangle an enemy in vines, Mini-Stunning them and applying a 55% Movement Speed Slow scaling to 55 / 70 / 85 / 100% Movement Speed Slow over 2 seconds. Afterwards, they are stunned for 0.3 / 0.6 / 0.9 / 1.2 seconds and take 80 / 120 / 160 / 200 Physical Damage over 8 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 90 / 100 / 110 |
| Перезарядка | 15 сек / 13 сек / 11 сек / 9 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_DementedShaman_Ability1_Damage` |

### W — Волна исцеления (Healing Wave)

<img src="../../images/abilities/607.webp" alt="Healing Wave" loading="lazy" width="80">

Исцеляет союзника на 80 / 100 / 120 / 140. Исцеление мгновенно переходит к ближайшим 2 / 3 / 4 / 5 союзным целям, нанося вокруг них 80 / 100 / 120 / 140 физического урона.

<details><summary>Оригинал (EN)</summary>

Heal an ally for 80 / 100 / 120 / 140. The heal instantly chains to the nearest 2 / 3 / 4 / 5 friendly targets, dealing 80 / 100 / 120 / 140 Physical Damage around themselves.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 90 / 100 / 110 |
| Перезарядка | 12 сек / 10 сек / 8 сек / 6 сек |
| Время произнесения | 0.8 сек |
| Радиус | 180 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Несокрушимость (Unbreakable)

<img src="../../images/abilities/610.webp" alt="Unbreakable" loading="lazy" width="80">

Накладывает «Несокрушимость» на союзника на 5 секунд, даруя ему 20 / 30 / 40 / 50 бонусного урона от атаки. При получении смертельного урона здоровье цели устанавливается на 100 / 180 / 260 / 340 + 3 / 4 / 5 / 6% её макс. здоровья.

Пока способность не на перезарядке, «Несокрушимость» всегда активна на вас, пока вы не получите смертельный урон, срабатывая своими обычными эффектами, но не даруя вам бонусный урон.

<details><summary>Оригинал (EN)</summary>

Apply Unbreakable to an ally for 5 seconds, granting them 20 / 30 / 40 / 50 bonus Attack Damage. When receiving fatal damage, the target has their health set to 100 / 180 / 260 / 340 + 3 / 4 / 5 / 6% of their Max Health.

When off cooldown, Unbreakable is always active on yourself until you take fatal damage, proccing its regular effects, without granting you the bonus damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 50 сек / 40 сек / 30 сек / 20 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_DementedShaman_Ability3` |

### R — Грозовая туча (Storm Cloud)

<img src="../../images/abilities/614.webp" alt="Storm Cloud" loading="lazy" width="80">

Создаёт Грозовую тучу в указанной точке, действующую на всех героев в радиусе 575 в течение 10 / 15 / 20 секунд.

Противники теряют по 2 брони в секунду, вплоть до -10 / 15 / 20 брони, а затем восстанавливают эту броню в течение оставшегося времени действия. Союзники получают по 2 брони в секунду, вплоть до 10 / 15 / 20 брони, а затем теряют эту броню в течение оставшегося времени действия.

Посох мастера увеличивает прирост/потерю брони и длительность до 18 / 24 / 30 секунд и увеличивает радиус до 800.

<details><summary>Оригинал (EN)</summary>

Create a Storm Cloud at target location, affecting all heroes for 10 / 15 / 20 seconds in a 575 radius.

Enemies lose 2 Armor per second up to -10 / 15 / 20 Armor, then regain that Armor over the rest of the duration. Allies gain 2 Armor per second up to 10 / 15 / 20 Armor, then lose that Armor over the rest of the duration.

Staff of the Master increases the Armor gain/loss and duration to 18 / 24 / 30 seconds and increases the radius to 800.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 40 сек |
| Время произнесения | 0.8 сек |
| Радиус | 575 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_DementedShaman_Ability4` |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 16 (+1.8 с уровнем) |
| Ловкость | 21 (+1.8 с уровнем) |
| Интеллект | 22 (+2.5 с уровнем) |
| Скорость передвижения | 305 |
| Скорость поворота | 630 |
| Здоровье | 150 |
| Регенерация здоровья | 0.25 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 0.5 |
| Магическая броня | 5 |
| Дальность атаки | 550 |
| Урон от атаки (мин.) | 26 |
| Урон от атаки (макс.) | 30 |
| Анимация атаки | 300 |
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
| Базовая сила | 16 +1.8 |
| Базовая ловкость | 21 +1.8 |
| Базовый интеллект | 22 +2.5 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | дальний бой |
| Дальность атаки | 550 (Ranged) |
| Анимация атаки | 0.30/0.30 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 3.44 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 1.53 |
| Базовая регенерация маны | 1.11 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 305 |
| Скорость поворота | 630 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 0 из 5 |
| мид | 1 из 5 |
| лес | 0 из 5 |
| офлейн | 2 из 5 |
| соло-офлейн | 0 из 5 |
| полный саппорт | 5 из 5 |
| мягкий саппорт | 3 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_DementedShaman` · id: `618`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/demented-shaman>
- Файл описания способностей: `docs/abilities.md#demented-shaman`
