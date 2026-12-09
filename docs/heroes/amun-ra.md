<img src="../../images/heroes/391.webp" alt="Amun-Ra" width="220">

# Амун-Ра (Amun-Ra)

> **Роли:** офлейн · **Классы:** танк · магия · **Сложность:** 2 из 5 · **Команда:** Адские орды

## Легенда

Осквернённые ученики Сола обуздали блуждающие энергии солнца, и из этого средоточия искажённого низа явился древний демонический бог Амун-Ра — мерзость, оскорбляющая всё светлое и святое. Скованный воедино чёрным огнём и яростью, этот бессмертный конструкт грозит сровнять земли с землёй каждым своим пылающим шагом, оскверняя всё, к чему прикасается, с еретическим рвением.

<details><summary>Оригинал (EN)</summary>

The corrupted disciples of Sol harnessed the errant energies of the sun, and from that culmination of twisted nether emerged the ancient daemon god Amun-Ra, abomination of all that is light and holy. Fused together by black fire and fury, this immortal construct threatens to raze the lands with every burning step, defiling everything he touches with heretical fervor.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Тропа разрушения (Path of Destruction) | активная |
| W | Горящая звезда (Burning Star) | активная |
| — | Пепел к пеплу (Ashes to Ashes) | пассивная |
| R | Пироклазмическое возрождение (Pyroclasmic Rebirth) | ультимативная |

### Q — Тропа разрушения (Path of Destruction)

<img src="../../images/abilities/367.webp" alt="Path of Destruction" loading="lazy" width="80">

Стоимость применения — 20% макс. здоровья. Даёт 0.7 / 1.4 / 2.1 / 2.8 регенерации здоровья.

Создаёт перед вами огненную тропу, завершающуюся метеором. Находясь на пламени, вы получаете прилив скорости передвижения и можете проходить сквозь что угодно.

Метеор наносит врагам стан на 1 сек и 90 / 140 / 190 / 240 магического урона, исцеляя вас на 8% макс. здоровья за каждого вражеского героя.

Если метеор поражает вас, вы получаете 20 / 40 / 60 / 80 скорости передвижения на 6 сек, и восстанавливается 5% макс. здоровья.

<details><summary>Оригинал (EN)</summary>

Costs 20% Max Health to cast. Grants 0.7 / 1.4 / 2.1 / 2.8 Health Regeneration.

Create a path of flames in front of you culminating in a meteor. While on the flames, you receive a burst of Movement Speed and are able to walk through anything.

The meteor inflicts a 1 second Stun and 90 / 140 / 190 / 240 Magic Damage on enemies, healing you for 8% Max Health per enemy hero.

If you are struck by the meteor, gain 20 / 40 / 60 / 80 Movement Speed for 6 seconds and 5% Max Health is restored.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 13 сек / 12 сек / 11 сек / 10 сек |
| Время произнесения | 0.4 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Ra_Ability1` |

### W — Горящая звезда (Burning Star)

<img src="../../images/abilities/378.webp" alt="Burning Star" loading="lazy" width="80">

Стоимость применения — 10% макс. здоровья. Даёт 0.7 / 1.4 / 2.1 / 2.8 регенерации здоровья.

Выпускает 8 снарядов звёздным узором; каждый наносит 10 / 18 / 26 / 34 + 1 / 1.1 / 1.2 / 1.3% вашего макс. здоровья в виде магического урона, снижаемого на 10% за каждый снаряд после первого, и накладывает на врагов, сквозь которых они проходят, накапливающийся дебафф: -0.5 магической брони и -2% скорости передвижения на 3 сек. Затем снаряды остаются там на 2 сек, после чего возвращаются, вновь нанося урон и применяя дебаффы.

<details><summary>Оригинал (EN)</summary>

Costs 10% Max Health to cast. Grants 0.7 / 1.4 / 2.1 / 2.8 Health Regeneration.

Shoot 8 projectiles in a star pattern, each dealing 10 / 18 / 26 / 34 + 1 / 1.1 / 1.2 / 1.3% of your Max Health as Magic Damage, reduced by 10% per projectile after the first, and applying a stacking -0.5 Magic Armor and -2% Movement Speed debuff for 3 seconds to enemies they pass through, then remaining there for 2 seconds, after which they return, dealing damage and applying debuffs again.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 10 сек |
| Радиус | 550 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_AmunRa_Ability2_Enemy` |

### • — Пепел к пеплу (Ashes to Ashes)

<img src="../../images/abilities/382.webp" alt="Ashes to Ashes" loading="lazy" width="80">

Даёт 0.7 / 1.4 / 2.1 / 2.8 регенерации здоровья.

Каждый раз, когда вы получаете урон, вы наносите ближайшим вражеским юнитам до 20 / 30 / 40 / 50 магического урона в секунду в зависимости от полученного урона. Эффект постепенно спадает, если вы не получаете урон 4 сек.

Посох мастера: при полном заряде выпускает один снаряд Горящей звезды в случайного ближайшего врага со скоростью 1 снаряд в 1.5 сек, отдавая приоритет героям.

<details><summary>Оригинал (EN)</summary>

Grants 0.7 / 1.4 / 2.1 / 2.8 Health Regeneration.

Whenever you take damage, you deal up to 20 / 30 / 40 / 50 Magic Damage per second to nearby enemy units, based on the amount of damage taken. Gradually removed after not taking damage for 4 seconds.

Staff of the Master: When fully charged, fire a single Burning Star Projectile at a random nearby enemy at a pace of 1 projectile per 1.5 seconds, prioritizing heroes.

</details>

| Параметр | Значение |
| --- | --- |
| Радиус | 400 |
| Заряды | 20 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Пироклазмическое возрождение (Pyroclasmic Rebirth)

<img src="../../images/abilities/387.webp" alt="Pyroclasmic Rebirth" loading="lazy" width="80">

При смерти тратит до 50% вашей макс. маны, чтобы возродиться, восстанавливая до 80% макс. здоровья в зависимости от процента потраченной маны. В течение 10 сек после возрождения вы наносите на 10 / 15 / 20% больше урона.

<details><summary>Оригинал (EN)</summary>

On death, spend up to 50% of your Max Mana to revive, restoring up to 80% of Max Health based on the percentage of Mana spent. You deal 10 / 15 / 20% extra damage for 10 seconds after reviving.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 210 сек / 150 сек / 90 сек |
| Радиус | 375 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 24 (+3 с уровнем) |
| Ловкость | 15 (+1.5 с уровнем) |
| Интеллект | 10 (+1 с уровнем) |
| Скорость передвижения | 290 |
| Скорость поворота | 1080 |
| Здоровье | 150 |
| Регенерация здоровья | 1 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | -0.1 |
| Магическая броня | 5 |
| Дальность атаки | 150 |
| Урон от атаки (мин.) | 32 |
| Урон от атаки (макс.) | 38 |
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
| Базовая сила | 24 +3 |
| Базовая ловкость | 15 +1.5 |
| Базовый интеллект | 10 +1 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | ближний бой |
| Дальность атаки | 150 (Melee) |
| Анимация атаки | 0.45/0.55 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 2.00 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 2.92 |
| Базовая регенерация маны | 0.51 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 290 |
| Скорость поворота | 1080 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 3 из 5 |
| мид | 3 из 5 |
| лес | 0 из 5 |
| офлейн | 4 из 5 |
| соло-офлейн | 0 из 5 |
| полный саппорт | 0 из 5 |
| мягкий саппорт | 0 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_AmunRa` · id: `391`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/amun-ra>
- Файл описания способностей: `docs/abilities.md#amun-ra`
