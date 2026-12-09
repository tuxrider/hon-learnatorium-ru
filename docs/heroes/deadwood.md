<img src="../../images/heroes/3661.webp" alt="Deadwood" width="220">

# Сухостой (Deadwood)

> **Роли:** мид · офлейн · **Классы:** физический · **Сложность:** 2 из 5 · **Команда:** Адские орды

## Легенда

Рождённый на жестоко осквернённых землях Нуэрта, Сухостой — это неживая оболочка первого Хранителя леса. Всё живое вокруг него увядает, и он без колебаний уничтожает деревья или использует их как оружие. Несмотря на стремление к уничтожению Нуэрта, он по-прежнему повелевает невероятной силой и природными способностями лесного стража, сочетая жестокость Адских орд с силами, которые когда-то принадлежали только Звериной орде.

<details><summary>Оригинал (EN)</summary>

Born of the cruelly tainted lands of Newerth, Deadwood is the undead husk of the first Keeper of the Forest. All around him, living things wilt, and he has little hesitation to destroy trees or use them as weapons. Despite seeking the destruction of Newerth, he still commands the incredible strength and natural powers of a forest guardian, thus combining the cruelty of the Hellbourne with the powers that once belonged only to the Beast Horde.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Гнилая хватка (Rotten Grasp) | активная |
| W | Корчевание (Uproot) | активная |
| E | Вырубка (Clearcutting) | активная |
| R | Ивотворец (Willowmaker) | ультимативная |

### Q — Гнилая хватка (Rotten Grasp)

<img src="../../images/abilities/3645.webp" alt="Rotten Grasp" loading="lazy" width="80">

Призовите глубинную скверну из-под земли, накладывая Гнилую хватку на противников в радиусе после задержки в 1.2 секунды, нанося 100 / 150 / 200 / 250 физического урона за время действия, обездвиживая и снижая броню на -1 / -2 / -3 / -4 на 1.5 / 2 / 2.5 / 3 секунды.

<details><summary>Оригинал (EN)</summary>

Call upon the deep corruption underground, applying Rotten Grasp to enemies in the radius after a 1.2 second delay, dealing 100 / 150 / 200 / 250 Physical Damage over its duration, Immobilizing and -1 / -2 / -3 / -4 Armor for 1.5 / 2 / 2.5 / 3 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 13 сек |
| Время произнесения | 1 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Deadwood_Ability1` |

### W — Корчевание (Uproot)

<img src="../../images/abilities/3650.webp" alt="Uproot" loading="lazy" width="80">

Вырвите дерево из земли, получая 15 / 30 / 45 / 60 урона на 4 атаки.

Пока вы держите дерево, выберите вражеского юнита целью, чтобы бросить в него дерево, нанося физический урон, равный вашему урону от атаки, мини-стан и затухающее замедление скорости передвижения на -75%. Дубовый снаряд будет автоматически применён вашей последней атакой, если вы всё ещё держите дерево.

Посох мастера (Staff of the Master): добавляет 50% физического урона по площади к вашим атакам, накладывает мини-стан и замедление на каждой 4-й атаке и даёт постоянное дерево, которое не теряется при броске.

<details><summary>Оригинал (EN)</summary>

Tear a tree of the ground, gaining 15 / 30 / 45 / 60 Damage for 4 attacks.

While holding a tree, target an enemy unit to throw the tree at it, Physical Damage equal to your Attack Damage, a Mini-Stun, and tapering -75% Movement Speed. Oakbolt will automatically be used on your final attack if you are still holding a tree.

Staff of the Master: Adds 50% Physical Splash to your attacks, applies mini-stun and slow on every 4th attack and has a permanent tree that is not lost upon throwing it.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 20 |
| Перезарядка | 15 сек |
| Время произнесения | 0.4 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Deadwood_Ability2` |

### E — Вырубка (Clearcutting)

<img src="../../images/abilities/3654.webp" alt="Clearcutting" loading="lazy" width="80">

Активируйте, чтобы получить 30 / 45 / 60 / 75 к скорости передвижения и возможность проходить сквозь деревья и уничтожать их в течение 10 секунд.

Если Сухостой уничтожает дерево, он получает короткий всплеск 30 / 45 / 60 / 75 к скорости передвижения и 25 / 50 / 75 / 100% сопротивления замедлению.

<details><summary>Оригинал (EN)</summary>

Activate to gain 30 / 45 / 60 / 75 Movement Speed and the ability to walk over and destroy trees for 10 seconds.

If Deadwood destroys a tree, he gains a short burst of 30 / 45 / 60 / 75 Movement Speed and 25 / 50 / 75 / 100% Slow Resistance.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 15 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Deadwood_Ability3` |

### R — Ивотворец (Willowmaker)

<img src="../../images/abilities/3657.webp" alt="Willowmaker" loading="lazy" width="80">

Выберите вражеского юнита целью, чтобы получить 40% его Силы на 7 секунд и нанести 200 / 400 / 600 физического урона плюс дополнительный физический урон, основанный на 40% Силы цели.

Накладывает стан на 1.5 секунды и затухающее замедление скорости передвижения на 100% на 5 секунд.

Эффект Посоха: длительность вытягивания Силы увеличена до 30 секунд. Перезарядка снижена до 85 / 65 / 45 секунд.

<details><summary>Оригинал (EN)</summary>

Target an enemy unit to gain 40% of their Strength for 7 seconds and deal 200 / 400 / 600 Physical Damage plus bonus Physical Damage based on 40% the target's Strength.

Applies a 1.5 second Stun and applies a tapering 100% Movement Speed slow for 5 seconds.

Staff Effect: Strength Sap duration increased to 30 seconds. Cooldown reduced to 85 / 65 / 45 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 100 сек / 80 сек / 60 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Deadwood_Ability4_Tooltip` |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 25 (+2.7 с уровнем) |
| Ловкость | 16 (+1.5 с уровнем) |
| Интеллект | 16 (+1.5 с уровнем) |
| Скорость передвижения | 300 |
| Скорость поворота | 720 |
| Здоровье | 150 |
| Регенерация здоровья | 1 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 0.5 |
| Магическая броня | 5 |
| Дальность атаки | 150 |
| Урон от атаки (мин.) | 31 |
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
| Базовая сила | 25 +2.7 |
| Базовая ловкость | 16 +1.5 |
| Базовый интеллект | 16 +1.5 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | ближний бой |
| Дальность атаки | 150 (Melee) |
| Анимация атаки | 0.40/0.30 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 2.74 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 3.00 |
| Базовая регенерация маны | 0.81 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 300 |
| Скорость поворота | 720 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 0 из 5 |
| мид | 5 из 5 |
| лес | 0 из 5 |
| офлейн | 5 из 5 |
| соло-офлейн | 0 из 5 |
| полный саппорт | 0 из 5 |
| мягкий саппорт | 2 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_Deadwood` · id: `3661`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/deadwood>
- Файл описания способностей: `docs/abilities.md#deadwood`
