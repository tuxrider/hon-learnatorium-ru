<img src="../../images/heroes/4264.webp" alt="Klanx" width="220">

# Кланкс (Klanx)

> **Роли:** керри · **Классы:** физический · магия · **Сложность:** 3.5 из 5 · **Команда:** Адские орды

## Легенда

Ликуйте все! Кланкс здесь — самый дьявольский злодей, когда-либо украшавший мир Нуэрта! Ни один другой разум не способен постичь его гениальность, и даже героические глаза едва могут взглянуть на его суровый лик, не рухнув в восхищении. Забудьте Торка-инженера с его убогим интеллектом и мнимой изобретательностью. Кланкс расхаживает по полю боя, вооружённый новейшим и величайшим оружием — которое, разумеется, построил сам, — а также полным запасом верных прислужников и головорезов. Победы сами идут к нему в руки, и им стоит считать себя счастливчиками, что они принадлежат к столь поразительной силе блистательного разрушения.

<details><summary>Оригинал (EN)</summary>

All rejoice! Klanx is here, the most diabolical villain to ever grace the world of Newerth! No other minds can comprehend his genius, and even heroic eyes can barely gaze upon his rugged visage without collapsing in admiration. Forget Tork the Engineer and his inferior intellect and supposed ingenuity. Klanx swaggers across the battlefield equipped with the latest and greatest weaponryâwhich he built, of courseâas well as a full supply of faithful lackeys and goons. Victories are his for the taking, and they should feel lucky to belong to such a stunning force of brilliant destruction.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | B.A.N.G. | активная |
| W | H.A.W.K. | активная |
| — | Прислужник (Lackey) | пассивная |
| R | Дроны A.T.K. (A.T.K. Drones) | ультимативная |

### Q — B.A.N.G.

<img src="../../images/abilities/4231.webp" alt="B.A.N.G." loading="lazy" width="80">

Бросьте светошумовую гранату в указанную точку, которая взрывается после короткой задержки.

Противники, смотрящие на вспышку, получают 70 / 100 / 130 / 160 магического урона, затухающее замедление скорости передвижения на 90% и шанс промаха 15 / 20 / 25 / 30% на 2 секунды. Противники, не смотрящие на вспышку, вместо этого получают 35 / 50 / 65 / 80 магического урона без дополнительных эффектов.

У этой способности 2 заряда, которые восстанавливаются раз в 6 секунд.

<details><summary>Оригинал (EN)</summary>

Throw a flashbang to target location, exploding after a short delay.

Enemies facing the flash will receive 70 / 100 / 130 / 160 Magic Damage and a tapering 90% Movement Speed Slow and 15 / 20 / 25 / 30% Miss Chance for 2 seconds. Enemies not facing the flash take 35 / 50 / 65 / 80 Magic Damage instead with no additional effects.

This ability has 2 charges that refresh once every 6 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 0 сек |
| Радиус | 350 |
| Заряды | 2 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Klanx_Ability1_Slow` |

### W — H.A.W.K.

<img src="../../images/abilities/4235.webp" alt="H.A.W.K." loading="lazy" width="80">

Вы получаете возможность ходить по любой местности и +5 / 10 / 15 / 20% к скорости передвижения на 10 / 20 / 30 / 40 секунд.

Если вы получите 3 удара от вражеских героев, пока H.A.W.K. активен, вы будете приземлены.

Щёлкните правой кнопкой мыши для автоприменения.

Посох мастера (Staff of the Master): число ударов до приземления увеличено до 5, а длительность увеличена до 30 / 60 / 90 / 120 секунд. Теперь на время действия появляется дополнительный прислужник.

<details><summary>Оригинал (EN)</summary>

Gain all terrain walking and +5 / 10 / 15 / 20% Movement Speed for 10 / 20 / 30 / 40 seconds.

If you take 3 hits from enemy heroes while H.A.W.K. is active, you will be grounded.

Right-click to autocast.

Staff of the Master: Number of hits to ground increased to 5 and duration increased to 30 / 60 / 90 / 120 seconds. Now spawns an additional Lackey for the duration.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 30 |
| Перезарядка | 10 сек |
| Заряды | 3 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Klanx_Ability2` |

### • — Прислужник (Lackey)

<img src="../../images/abilities/4242.webp" alt="Lackey" loading="lazy" width="80">

Каждый раз, когда вы атакуете, ваш прислужник выпускает ракету по той же цели, нанося 30 / 40 / 50 / 60 магического урона и 0.33x этого урона другим противникам вокруг неё.

Посох мастера (Staff of the Master): меняет тип урона прислужников на превосходящую магию.

<details><summary>Оригинал (EN)</summary>

Whenever you attack, your Lackey fires a rocket at the same target dealing 30 / 40 / 50 / 60 Magic Damage and 0.33x the damage to other enemies around it.

Staff of the Master: Changes damage type of Lackeys to Superior Magic.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 3 сек / 2.25 сек / 1.5 сек / 0 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Дроны A.T.K. (A.T.K. Drones)

<img src="../../images/abilities/4253.webp" alt="A.T.K. Drones" loading="lazy" width="80">

Активируйте, чтобы призвать 1 / 2 / 3 дронов, которые атакуют вместе с вами в течение 20 секунд.

Первый дрон: наносит 30 магического урона, поражая 3 цели.

Второй дрон: наносит 20 магического урона и накладывает замедление скорости передвижения на 20% на 2 секунды.

Третий дрон: наносит 20% базового урона Кланкса в виде урона превосходящей магией.

<details><summary>Оригинал (EN)</summary>

Activate to spawn 1 / 2 / 3 Drones that attack with you for 20 seconds.

First Drone: Deals 30 Magic Damage that hits 3 targets.

Second Drone: Deals 20 Magic Damage and applies a 20% Movement Speed Slow for 2 seconds.

Third Drone: Deals 20% of Klanx's Base Damage as Superior Magic Damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 100 сек / 80 сек / 60 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 16 (+2 с уровнем) |
| Ловкость | 22 (+3 с уровнем) |
| Интеллект | 18 (+1.5 с уровнем) |
| Скорость передвижения | 295 |
| Скорость поворота | 900 |
| Здоровье | 150 |
| Регенерация здоровья | 0.25 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | -0.58 |
| Магическая броня | 5 |
| Дальность атаки | 500 |
| Урон от атаки (мин.) | 19 |
| Урон от атаки (макс.) | 21 |
| Анимация атаки | 250 |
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
| Основная характеристика | Agility |
| Базовая сила | 16 +2 |
| Базовая ловкость | 22 +3 |
| Базовый интеллект | 18 +1.5 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | дальний бой |
| Дальность атаки | 500 (Ranged) |
| Анимация атаки | 0.25/0.75 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 2.50 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 1.53 |
| Базовая регенерация маны | 0.91 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 295 |
| Скорость поворота | 900 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 5 из 5 |
| мид | 1 из 5 |
| лес | 0 из 5 |
| офлейн | 0 из 5 |
| соло-офлейн | 0 из 5 |
| полный саппорт | 0 из 5 |
| мягкий саппорт | 0 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_Klanx` · id: `4264`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/klanx>
- Файл описания способностей: `docs/abilities.md#klanx`
