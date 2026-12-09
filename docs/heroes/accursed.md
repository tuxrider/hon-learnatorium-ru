<img src="../../images/heroes/342.webp" alt="Accursed" width="220">

# Проклятый (Accursed)

> **Роли:** полный саппорт · мягкий саппорт · **Классы:** танк · защитный · **Сложность:** 2.5 из 5 · **Команда:** Адские орды

## Легенда

Многие гадали, какой великий проклятый воин теперь живёт в муках внутри горящей брони, что шагает в рядах армии Адских орд. Проклятый, как его называют, кричит в агонии, обрушивая огненное опустошение на своих врагов, но его действия, кажется, движимы скорее желанием обрести забвение, чем злобой.

<details><summary>Оригинал (EN)</summary>

Many have speculated as to what great, damned warrior now lives in torment within the burning armor that marches alongside the Hellbourne army. The Accursed, as he is known, screams in agony as he brings fiery devastation to his foes, but his actions seem driven more by a desire to find oblivion than by malice.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Прижигание (Cauterize) | активная |
| W | Огненный щит (Fire Shield) | активная |
| E | Прожигание (Sear) | активная |
| R | Пожирание огня (Flame Consumption) | ультимативная |

### Q — Прижигание (Cauterize)

<img src="../../images/abilities/330.webp" alt="Cauterize" loading="lazy" width="80">

Взорвите воздух вокруг цели ценой 50 / 75 / 100 / 125 магического урона самому себе, нанося 100 / 150 / 200 / 250 магического урона, если это враг, или исцеляя на 100 / 150 / 200 / 250 здоровья, если это союзник.

<details><summary>Оригинал (EN)</summary>

Burst the air around a target at the cost of 50 / 75 / 100 / 125 Magic Damage to yourself, dealing 100 / 150 / 200 / 250 Magic Damage if it's an enemy or healing for 100 / 150 / 200 / 250 Health if it's an ally.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 |
| Перезарядка | 6 сек |
| Время произнесения | 0.7 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Огненный щит (Fire Shield)

<img src="../../images/abilities/331.webp" alt="Fire Shield" loading="lazy" width="80">

Окутайте союзника щитом из пламени на 15 сек., снимая дебаффы и станы и поглощая до 110 / 140 / 170 / 200 урона.

Если щит достигает своего предела, он взрывается и наносит 110 / 140 / 170 / 200 магического урона ближайшим врагам.

<details><summary>Оригинал (EN)</summary>

Cover an Ally in a shield of flames for 15 seconds, removing Debuffs and stuns and absorbing up to 110 / 140 / 170 / 200 damage.

If the shield hits its limit, it explodes and deals 110 / 140 / 170 / 200 Magic Damage to nearby enemies.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 105 / 110 / 115 |
| Перезарядка | 18 сек / 15 сек / 12 сек / 9 сек |
| Время произнесения | 0.7 сек |
| Радиус | 700 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Accursed_Ability2` |

### E — Прожигание (Sear)

<img src="../../images/abilities/334.webp" alt="Sear" loading="lazy" width="80">

Ваши атаки и способности накладывают на врагов Прожигание, замедляющее их скорость передвижения на -5 / -10 / -15 / -20% на 2 секунды. Союзники, атакующие цель под действием Прожигания, получают 10 / 20 / 30 / 40 скорости атаки и 10% скорости передвижения.

Активируйте, чтобы создать Пылающее пламя на земле на 4 секунды, наносящее 10 / 20 / 30 / 40 магического урона в секунду врагам и исцеляющее вас на 8 / 12 / 16 / 20 + 0.4 / 0.6 / 0.8 / 1% от вашего макс. здоровья в секунду.

<details><summary>Оригинал (EN)</summary>

Your attacks and abilities apply Sear to enemies that slows their Movement Speed by -5 / -10 / -15 / -20% for 2 seconds. Allies who attack a target afflicted with Sear gain 10 / 20 / 30 / 40 Attack Speed and 10% Movement Speed.

Activate to create a Searing Flame on the ground for 4 seconds, dealing 10 / 20 / 30 / 40 Magic Damage per second to enemies and Healing yourself for 8 / 12 / 16 / 20 + 0.4 / 0.6 / 0.8 / 1% of your Max Health per second.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 |
| Перезарядка | 24 сек / 22 сек / 20 сек / 18 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Accursed_Ability3_Debuff` |

### R — Пожирание огня (Flame Consumption)

<img src="../../images/abilities/339.webp" alt="Flame Consumption" loading="lazy" width="80">

Окружите себя мощным огненным смерчем, снимающим дебаффы и превращающим 100% получаемого урона в получаемое здоровье на 3 / 4 / 5 секунд.

Посох мастера увеличивает длительность до 5 / 6 / 7 секунд и позволяет применять Пожирание огня под действием молчания или стана.

<details><summary>Оригинал (EN)</summary>

Surround yourself with a powerful fire tornado, removing Debuffs and converting 100% of damage taken to Health gained for 3 / 4 / 5 seconds.

Staff of the Master increases the duration to 5 / 6 / 7 seconds and allows Flame Consumption to be cast while Silenced or Stunned.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 60 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Accursed_Ability4` |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 23 (+2.7 с уровнем) |
| Ловкость | 17 (+1.5 с уровнем) |
| Интеллект | 26 (+2 с уровнем) |
| Скорость передвижения | 300 |
| Скорость поворота | 630 |
| Здоровье | 150 |
| Регенерация здоровья | 1 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 1.12 |
| Магическая броня | 5 |
| Дальность атаки | 150 |
| Урон от атаки (мин.) | 31 |
| Урон от атаки (макс.) | 33 |
| Анимация атаки | 450 |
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
| Базовая сила | 23 +2.7 |
| Базовая ловкость | 17 +1.5 |
| Базовый интеллект | 26 +2 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | ближний бой |
| Дальность атаки | 150 (Melee) |
| Анимация атаки | 0.45/0.55 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 3.50 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 2.84 |
| Базовая регенерация маны | 1.31 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 300 |
| Скорость поворота | 630 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 3 из 5 |
| мид | 2 из 5 |
| лес | 0 из 5 |
| офлейн | 3 из 5 |
| соло-офлейн | 2 из 5 |
| полный саппорт | 4 из 5 |
| мягкий саппорт | 5 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_Accursed` · id: `342`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/accursed>
- Файл описания способностей: `docs/abilities.md#accursed`
