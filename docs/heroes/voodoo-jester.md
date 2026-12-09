<img src="../../images/heroes/2123.webp" alt="Voodoo Jester" width="220">

# Вуду-шут (Voodoo Jester)

> **Роли:** полный саппорт · мягкий саппорт · **Классы:** магия · защитный · **Сложность:** 2 из 5 · **Команда:** Адские орды

## Легенда

Вуду-шут преследует сны бесчисленных воинов своим безумным смехом, светящимися глазами и смертоносной магией. Говорят, что всякий раз, когда плачет ребёнок, его сила растёт, хотя некоторые считают, что эту молву выдумали родители, чтобы утихомирить своих непослушных детей.

<details><summary>Оригинал (EN)</summary>

The Voodoo Jester haunts the dreams of countless warriors with his demented laughter, glowing eyes, and deadly magic. It is said that every time a child weeps, his power grows stronger, though some believe this rumor was invented by parents to quiet their unruly children.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Кислотный коктейль (Acid Cocktail) | активная |
| W | Моджо (Mojo) | активная |
| E | Проклятая земля (Cursed Ground) | активная |
| R | Духовный тотем (Spirit Ward) | ультимативная |

### Q — Кислотный коктейль (Acid Cocktail)

<img src="../../images/abilities/2106.webp" alt="Acid Cocktail" loading="lazy" width="80">

Бросьте во вражеского юнита мерзкую смесь проклятых химикатов, оглушая его на 1.5 сек. Отскакивает к случайным ближайшим видимым врагам 2 / 4 / 6 / 8 раз, нанося 50 магического урона и оглушая их на 1 сек.

Крипы оглушаются на 5 сек. и получают 75 / 100 / 125 / 150 магического урона

<details><summary>Оригинал (EN)</summary>

Throw a wretched mix of cursed chemicals at an enemy unit, stunning them for 1.5 seconds. Bounces to random nearby visible enemies 2 / 4 / 6 / 8 times, dealing 50 Magic Damage and stunning them for 1 second.

Creeps are stunned for 5 seconds and take 75 / 100 / 125 / 150 Magic Damage

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 110 / 120 / 130 / 140 |
| Перезарядка | 20 сек / 18 сек / 16 сек / 14 сек |
| Время произнесения | 0.8 сек |
| Радиус | 600 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Моджо (Mojo)

<img src="../../images/abilities/2110.webp" alt="Mojo" loading="lazy" width="80">

Выберите союзника, чтобы наложить Добрый моджо, или врага, чтобы наложить Злой моджо на 8 сек.

Добрый моджо исцеляет цель на 15 / 25 / 35 / 45 здоровья в секунду (0.5x для прочих союзников в радиусе).

Злой моджо наносит цели 15 / 25 / 35 / 45 магического урона в секунду (0.5x для прочих врагов в радиусе).

<details><summary>Оригинал (EN)</summary>

Target an ally to apply Good Mojo or an enemy to apply Bad Mojo for 8 seconds.

Good Mojo heals the target for 15 / 25 / 35 / 45 Health per second (0.5x for other allies in radius).

Bad Mojo deals 15 / 25 / 35 / 45 Magic Damage per second to the target (0.5x for other enemies in radius).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 110 / 120 / 130 / 140 |
| Перезарядка | 20 сек / 17 сек / 14 сек / 11 сек |
| Время произнесения | 1 сек |
| Радиус | 500 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_VoodooJester_Ability2_Buff` |

### E — Проклятая земля (Cursed Ground)

<img src="../../images/abilities/2117.webp" alt="Cursed Ground" loading="lazy" width="80">

Прокляните саму землю, по которой ходит враг, нанося 8 / 12 / 16 / 20 магического урона в секунду в течение 12 сек.

Кроме того, каждые 4 сек. проклятые цели получают 16 / 24 / 32 / 40% потерянного с момента наложения проклятия здоровья как магический урон.

<details><summary>Оригинал (EN)</summary>

Curse the very ground the enemy walks on, dealing 8 / 12 / 16 / 20 Magic Damage per second for 12 seconds.

In addition, every 4 seconds, Cursed targets take 16 / 24 / 32 / 40% of Health lost in Magic Damage since Cursed was applied.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 35 сек / 32 сек / 29 сек / 26 сек |
| Время произнесения | 0.75 сек |
| Радиус | 185 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_VoodooJester_Ability3` |

### R — Духовный тотем (Spirit Ward)

<img src="../../images/abilities/2120.webp" alt="Spirit Ward" loading="lazy" width="80">

Произнесите смертоносный неуязвимый Духовный тотем в указанной точке на срок до 8 сек., который атакует ближайшего вражеского героя, нанося 60 / 90 / 120 физического урона за удар. На 3-м уровне атаки отскакивают к дополнительной цели.

Посох мастера увеличивает урон Духовного тотема до 90 / 120 / 150 и увеличивает количество отскоков до 0 / 1 / 2 дополнительных целей, а способность больше не является произносимой (но всё равно прерывается при стане, молчании или смерти).

<details><summary>Оригинал (EN)</summary>

Channel a deadly invulnerable Spirit Ward at target location for up to 8 seconds that attacks the nearest enemy hero, dealing 60 / 90 / 120 Physical Damage per hit. At level 3, the attacks will bounce to an additional target.

Staff of the Master increases the Spirit Ward's Damage to 90 / 120 / 150 and increases the number of bounces to 0 / 1 / 2 additional targets, and is no longer channeling (but still cancels if Stunned, Silenced or killed).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 225 / 300 |
| Перезарядка | 90 сек |
| Время произнесения | 0.2 сек |
| Радиус | 740 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 18 (+1.8 с уровнем) |
| Ловкость | 14 (+1.4 с уровнем) |
| Интеллект | 27 (+3 с уровнем) |
| Скорость передвижения | 305 |
| Скорость поворота | 630 |
| Здоровье | 150 |
| Регенерация здоровья | 0.25 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 0.86 |
| Магическая броня | 5 |
| Дальность атаки | 575 |
| Урон от атаки (мин.) | 22 |
| Урон от атаки (макс.) | 28 |
| Анимация атаки | 400 |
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
| Базовая сила | 18 +1.8 |
| Базовая ловкость | 14 +1.4 |
| Базовый интеллект | 27 +3 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | дальний бой |
| Дальность атаки | 575 (Ranged) |
| Анимация атаки | 0.40/0.60 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 2.82 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 1.69 |
| Базовая регенерация маны | 1.36 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 305 |
| Скорость поворота | 630 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 0 из 5 |
| мид | 2 из 5 |
| лес | 0 из 5 |
| офлейн | 2 из 5 |
| соло-офлейн | 0 из 5 |
| полный саппорт | 5 из 5 |
| мягкий саппорт | 5 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_VoodooJester` · id: `2123`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/voodoo-jester>
- Файл описания способностей: `docs/abilities.md#voodoo-jester`
