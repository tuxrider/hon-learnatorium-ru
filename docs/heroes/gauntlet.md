<img src="../../images/heroes/860.webp" alt="Gauntlet" width="220">

# Перчатка (Gauntlet)

> **Роли:** мид · офлейн · **Классы:** контроль · магия · **Сложность:** 4.5 из 5 · **Команда:** Адские орды

## Легенда

Огр Недд был схвачен Адскими ордами, когда их война с Легионом захлестнула его дом. Адские орды использовали свою демоническую магию, чтобы изменить Недда, срастив его с мощным оружием и лоботомировав, чтобы обеспечить полное послушание. Теперь мало что осталось от мирного огра, которым он когда-то был. Он — мерзость, живое оружие, крепко сдерживаемая разрушительная сила: он — Перчатка.

<details><summary>Оригинал (EN)</summary>

Nedd the ogre was captured by the Hellbourne when their war with the legion overran his home. The Hellbourne used their demonic magic to alter Nedd, fusing him with powerful weapons, and lobotomizing him to ensure complete obedience. Now little remains of the peaceful ogre he once was. He's an abomination, a living weapon, a tightly-reined destructive force: He is Gauntlet.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Инфернальная нестабильность (Infernal Instability) | активная |
| W | Захват (Grapple) | активная |
| — | Обессиливание (Enfeeble) | пассивная |
| R | Взрыв перчатки (Gauntlet Blast) | ультимативная |

### Q — Инфернальная нестабильность (Infernal Instability)

<img src="../../images/abilities/832.webp" alt="Infernal Instability" loading="lazy" width="80">

Заряжайте кулак в течение 4 секунд и сбросьте перезарядку атаки.

Пока кулак заряжен, вы получаете 60 / 80 / 100 / 120 к скорости передвижения, а ваша следующая атака наносит 115 / 180 / 245 / 310 магического урона в радиусе вокруг цели. 50% перезарядки и стоимости маны возвращается, если вы не попали по противнику.

<details><summary>Оригинал (EN)</summary>

Charge up your fist for 4 seconds and reset your Attack Cooldown.

While charged up, gain 60 / 80 / 100 / 120 Movement Speed and your next attack deals 115 / 180 / 245 / 310 Magic Damage in a radius around the target. 50% of the cooldown and mana cost is refunded if you do not hit an enemy.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 95 / 110 / 125 |
| Перезарядка | 12 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Gauntlet_Ability1` |

### W — Захват (Grapple)

<img src="../../images/abilities/834.webp" alt="Grapple" loading="lazy" width="80">

Запустите кулак в указанном направлении.

Если кулак встретит на пути героя, вы и этот герой перемещаетесь в указанную точку. Если цель — противник, Захват наносит 100 / 160 / 220 / 280 магического урона и стан на 1.1 / 1.4 / 1.7 / 2 секунды.

<details><summary>Оригинал (EN)</summary>

Launch your fist in target direction.

If the fist encounters a hero in its path, both you and that hero are moved to the targeted location. If the target is an enemy, Grapple inflicts 100 / 160 / 220 / 280 Magic Damage and a 1.1 / 1.4 / 1.7 / 2 second Stun.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 16 сек |
| Время произнесения | 0.8 сек |
| Радиус | 80 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Обессиливание (Enfeeble)

<img src="../../images/abilities/843.webp" alt="Enfeeble" loading="lazy" width="80">

Получает заряд каждые 0 / 0.8 / 0.6 / 0.4 / 0.2 секунды, когда вы не атакуете, вплоть до максимума 0 / 25 / 30 / 35 / 40 зарядов.

При атаке вражеского героя или босса расходуются все заряды, чтобы замедлить скорость передвижения и скорость атаки цели и украсть урон по 1% за каждый использованный заряд. Также замедляет скорость произнесения цели на 1 за заряд.

<details><summary>Оригинал (EN)</summary>

Gains a charge every 0 / 0.8 / 0.6 / 0.4 / 0.2 seconds when you are not attacking up to a maximum of 0 / 25 / 30 / 35 / 40 charges.

On attacking an enemy hero or Boss, consume all charges to slow target's Movement Speed, Attack Speed, and steal Damage by 1% per charge used. Also slows target's Cast Speed by 1 per charge.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 0 / 1 / 3 / 5 / 7 |
| Максимальный уровень | 5 |
| Накладывает эффекты | `State_Gauntlet_Ability3` |

### R — Взрыв перчатки (Gauntlet Blast)

<img src="../../images/abilities/847.webp" alt="Gauntlet Blast" loading="lazy" width="80">

Выстрелите кулаком во врага, нанося 300 / 450 / 600 магического урона и накладывая стан на 1.5 секунды.

Во время полёта кулак накладывает стазис на 4 секунды на вражеских юнитов, сквозь которых он проходит.

Посох мастера (Staff of the Master): увеличивает урон по основной цели до 450 / 600 / 750 магического урона. Также даёт новую вспомогательную способность, которая запускает ваш кулак в небо, немедленно предоставляя обзор над целевой областью и поражая её после задержки в 1 секунду. Поражённые вражеские юниты получают 300 / 450 / 600 магического урона, оглушаются на 2 секунды (эффект превосходящей магии) и обнаруживаются.

<details><summary>Оригинал (EN)</summary>

Fire your fist at an enemy, dealing 300 / 450 / 600 Magic Damage and applying a 1.5 second Stun.

While flying, the fist applies a 4 second Stasis to enemy units it passes through.

Staff of the Master: Increases the main-target damage to 450 / 600 / 750 Magic Damage. Also grants a new sub-ability that launches your fist into the sky, providing vision over the target area immediately and striking it after a 1-second delay. Enemy units hit receive 300 / 450 / 600 Magic Damage, are stunned for 2 seconds (Superior Magic effect), and are revealed.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 150 / 200 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Время произнесения | 0.6 сек |
| Радиус | 200 / 225 / 250 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Gauntlet_Ability4_Stasis` |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 24 (+2.9 с уровнем) |
| Ловкость | 15 (+1.4 с уровнем) |
| Интеллект | 16 (+2.2 с уровнем) |
| Скорость передвижения | 295 |
| Скорость поворота | 720 |
| Здоровье | 150 |
| Регенерация здоровья | 1 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 0.92 |
| Магическая броня | 5 |
| Дальность атаки | 150 |
| Урон от атаки (мин.) | 31 |
| Урон от атаки (макс.) | 33 |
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
| Базовая сила | 24 +2.9 |
| Базовая ловкость | 15 +1.4 |
| Базовый интеллект | 16 +2.2 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | ближний бой |
| Дальность атаки | 150 (Melee) |
| Анимация атаки | 0.50/0.50 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 3.02 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 2.92 |
| Базовая регенерация маны | 0.81 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 295 |
| Скорость поворота | 720 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 2 из 5 |
| мид | 5 из 5 |
| лес | 0 из 5 |
| офлейн | 5 из 5 |
| соло-офлейн | 1 из 5 |
| полный саппорт | 0 из 5 |
| мягкий саппорт | 3 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_Gauntlet` · id: `860`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/gauntlet>
- Файл описания способностей: `docs/abilities.md#gauntlet`
