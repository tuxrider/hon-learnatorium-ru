<img src="../../images/heroes/480.webp" alt="Blacksmith" width="220">

# Кузнец (Blacksmith)

> **Роли:** полный саппорт · мягкий саппорт · **Классы:** контроль · магия · **Сложность:** 1 из 5 · **Команда:** Легион

## Легенда

Покрытые копотью литейные Железного города издавна славятся тем, что производят бесконечный поток оружия и доспехов, благодаря которому возможна война Легиона против Адских орд. Но теперь, когда людей стало труднее восполнять, чем припасы, сами Кузнецы вышли на поле боя, принеся с собой силу, накопленную десятилетиями тяжкого труда, и власть над самим огнём.

<details><summary>Оригинал (EN)</summary>

The smoke-blackened foundries of the Iron City have long been known to produce the endless stream of weapons and armor that make the Legion's war against the Hellbourne possible. But now, as manpower becomes harder to replace than supplies, the very Blacksmiths themselves have joined the battlefield, bringing strength earned through decades of toil and a mastery over fire itself.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Огненный шар (Fireball) | активная |
| W | Пылающий молот (Flaming Hammer) | активная |
| E | Ярость (Frenzy) | активная |
| R | Хаотичное пламя (Chaotic Flames) | ультимативная |

### Q — Огненный шар (Fireball)

<img src="../../images/abilities/465.webp" alt="Fireball" loading="lazy" width="80">

Бросьте во врага обжигающий огненный шар, нанося 95 / 155 / 215 / 275 магического урона и оглушая на 1.5 сек. Длительность стана увеличивается на 0.3 за каждое повторное применение.

<details><summary>Оригинал (EN)</summary>

Hurl a scorching Fireball at an enemy, dealing 95 / 155 / 215 / 275 Magic Damage and stunning for 1.5 seconds. Increase stun duration by 0.3 per multicast.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 / 85 / 95 / 105 |
| Перезарядка | 9 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Пылающий молот (Flaming Hammer)

<img src="../../images/abilities/470.webp" alt="Flaming Hammer" loading="lazy" width="80">

Бросьте во врага пылающий молот, чтобы поджечь его, нанося 20 / 25 / 30 / 35 магического урона в секунду и накладывая -15 / -20 / -25 / -30% скорости передвижения и постепенно снижающуюся -1 / -2 / -3 / -4 магической брони на 5 / 6 / 7 / 8 сек.

<details><summary>Оригинал (EN)</summary>

Throw a Flaming hammer at an enemy to light them on fire, dealing 20 / 25 / 30 / 35 Magic Damage per second and applying -15 / -20 / -25 / -30% Movement Speed and tapering -1 / -2 / -3 / -4 Magic Armor for 5 / 6 / 7 / 8 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 95 / 110 / 125 / 140 |
| Перезарядка | 15 сек |
| Время произнесения | 0.8 сек |
| Радиус | 100 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Blacksmith_Ability2` |

### E — Ярость (Frenzy)

<img src="../../images/abilities/474.webp" alt="Frenzy" loading="lazy" width="80">

Наложите на союзника бафф «Ярость» на 30 сек., давая 6 / 9 / 12 / 15% скорости передвижения, 20 / 30 / 40 / 50 скорости атаки и 30 скорости произнесения. Вам дополнительно даётся 10% скорости передвижения и 10 / 15 / 20 / 25 скорости атаки.

<details><summary>Оригинал (EN)</summary>

Buff an ally with Frenzy for 30 seconds, granting 6 / 9 / 12 / 15% Movement Speed, 20 / 30 / 40 / 50 Attack Speed, and 30 Cast Speed. Grants you an additional 10% Movement Speed and 10 / 15 / 20 / 25 Attack Speed.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 20 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Blacksmith_Ability3` |

### R — Хаотичное пламя (Chaotic Flames)

<img src="../../images/abilities/476.webp" alt="Chaotic Flames" loading="lazy" width="80">

Даёт «Огненному шару» и «Ярости» шанс примениться повторно до 2 / 3 / 4 раз.

Снижает перезарядку «Огненного шара» на 1 / 2 / 3 сек., но увеличивает стоимость маны на 10 / 40 / 70.

Увеличивает область действия «Пылающего молота» на 100 / 200 / 300.

Снижает перезарядку «Ярости» на 5 / 10 / 15 сек.

Посох мастера добавляет этой способности «Рискованное заклинание», тратящее 30% вашей макс. маны, чтобы применить «Огненный шар» 4-го уровня по вражескому юниту.

Ваши автоатаки также имеют 15% шанс применить «Огненный шар», «Пылающий молот» и/или «Ярость». Эти применения не могут применяться повторно и не делят перезарядку с вашими обычными способностями.

<details><summary>Оригинал (EN)</summary>

Grants Fireball and Frenzy a chance to multicast up to 2 / 3 / 4 times.

Decreases Fireball's cooldown by 1 / 2 / 3 seconds but increases Mana Cost by 10 / 40 / 70.

Increases Flaming Hammer's AoE by 100 / 200 / 300.

Decreases Frenzy's cooldown by 5 / 10 / 15 seconds.

Staff of the Master adds Risky Cast to this ability, costing 30% of your Max Mana to cast an instance of level 4 Fireball on an enemy unit.

Your auto attacks also have a 15% chance to cast Fireball, Flaming Hammer, and/or Frenzy. These casts cannot multi-cast and do not share cooldown with your normal abilities.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 23 (+3 с уровнем) |
| Ловкость | 14 (+1.5 с уровнем) |
| Интеллект | 19 (+2.1 с уровнем) |
| Скорость передвижения | 295 |
| Скорость поворота | 720 |
| Здоровье | 150 |
| Регенерация здоровья | 1 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 0.7 |
| Магическая броня | 5 |
| Дальность атаки | 150 |
| Урон от атаки (мин.) | 37 |
| Урон от атаки (макс.) | 43 |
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
| Основная характеристика | Intelligence |
| Базовая сила | 23 +3 |
| Базовая ловкость | 14 +1.5 |
| Базовый интеллект | 19 +2.1 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | ближний бой |
| Дальность атаки | 150 (Melee) |
| Анимация атаки | 0.50/0.50 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 2.66 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 2.84 |
| Базовая регенерация маны | 0.96 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 295 |
| Скорость поворота | 720 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 3 из 5 |
| мид | 3 из 5 |
| лес | 0 из 5 |
| офлейн | 3 из 5 |
| соло-офлейн | 2 из 5 |
| полный саппорт | 5 из 5 |
| мягкий саппорт | 5 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_Blacksmith` · id: `480`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/blacksmith>
- Файл описания способностей: `docs/abilities.md#blacksmith`
