<img src="../../images/heroes/1417.webp" alt="Myrmidon" width="220">

# Мирмидон (Myrmidon)

> **Роли:** полный саппорт · мягкий саппорт · **Классы:** контроль · магия · **Сложность:** 3 из 5 · **Команда:** Адские орды

## Легенда

Верность Мирмидона Легиону всегда была в лучшем случае шаткой: радость человека-акулы от кровавой резни боя вызывала у многих подозрения. Лишь когда чародей Легиона выяснил, что сам Мирмидон принадлежит к таинственной расе глубоководных демонов, началась настоящая паника, но было уже слишком поздно. Кровавый след и опустошение отметили побег Мирмидона в ряды Адских орд. Теперь, владея разрушительной мощью цунами, он сеет хаос среди тех, кто некогда считал его союзником.

<details><summary>Оригинал (EN)</summary>

Myrmidon's allegiance to the Legion was always tenuous at best; the sharkman's joy in the carnage of combat left many suspicious. It was not until a Legion sorcerer uncovered that Myrmidon was himself a member of a shadowy race of deep-sea daemons that true panic set in, but by then it was too late. A trail of blood and devastation marked Myrmidon's escape to the ranks of the Hellbourne. Now, wielding the destructive might of a tsunami, he wreaks havoc among those who once claimed him as an ally.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Поле водорослей (Weed Field) | активная |
| W | Волшебный карп (Magic Carp) | активная |
| E | Форма волны (Wave Form) | активная |
| R | Принудительная эволюция (Forced Evolution) | ультимативная |

### Q — Поле водорослей (Weed Field)

<img src="../../images/abilities/1396.webp" alt="Weed Field" loading="lazy" width="80">

Создаёт Поле водорослей в выбранном направлении. Через 1 секунду оно взрывается, оглушая на 1 / 1.33 / 1.66 / 2 секунды и нанося 125 магического урона в секунду в течение этого времени.

<details><summary>Оригинал (EN)</summary>

Create a Weed Field in target direction. After a 1 second delay it will explode and stun for 1 / 1.33 / 1.66 / 2 seconds and deal 125 Magic Damage per second for the duration.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 95 / 100 / 105 |
| Перезарядка | 11 сек |
| Время произнесения | 0.5 сек |
| Радиус | 100 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Myrmidon_Ability1` |

### W — Волшебный карп (Magic Carp)

<img src="../../images/abilities/1401.webp" alt="Magic Carp" loading="lazy" width="80">

Бросает Волшебного карпа в каждого вражеского героя в указанной точке, нанося 100 / 150 / 200 / 250 магического урона при попадании.

Если цель движется, она также оглушается на 1 / 1.5 / 2 / 2.5 секунды. В противном случае цель получает замедление скорости передвижения на 40% на 0.6 секунды.

<details><summary>Оригинал (EN)</summary>

Throw a Magic Carp at every enemy hero at target location, dealing 100 / 150 / 200 / 250 Magic Damage on impact.

If the target is moving, they are stunned for 1 / 1.5 / 2 / 2.5 seconds as well. Otherwise, the target receives a 40% Movement Speed Slow for 0.6 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 90 / 95 / 100 |
| Перезарядка | 11 сек |
| Время произнесения | 0.5 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Форма волны (Wave Form)

<img src="../../images/abilities/1407.webp" alt="Wave Form" loading="lazy" width="80">

Совершает рывок к указанной точке, огибая препятствия. Противники, через которых вы прошли, получают -1 / -2 / -3 / -4 магической брони на 6 секунд и замедление скорости передвижения на 15 / 25 / 35 / 45% на 3 секунды.

<details><summary>Оригинал (EN)</summary>

Charge to target location, pathing around obstacles. Enemies passed through receive -1 / -2 / -3 / -4 Magic Armor for 6 seconds and a 15 / 25 / 35 / 45% Movement Speed Slow for 3 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 70 / 75 / 80 / 85 |
| Перезарядка | 24 сек / 20 сек / 16 сек / 12 сек |
| Время произнесения | 0.1 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Myrmidon_Ability3_Slow` |

### R — Принудительная эволюция (Forced Evolution)

<img src="../../images/abilities/1413.webp" alt="Forced Evolution" loading="lazy" width="80">

Превращает вас в ужасающее чудовище на 20 секунд, даруя 150 / 300 / 450 макс. здоровья и 3 / 5 / 7 магической брони, снижая ваше базовое время атаки до 1.6 / 1.5 / 1.4 и делая ваши атаки ближними. Ваши атаки наносят 125 / 175 / 225 урона и 70 / 120 / 170 магического урона по области, при этом 70% избыточного урона от атаки сверх 125 / 175 / 225 добавляется к урону по области, а также накладывают замедление скорости передвижения на 25 / 30 / 35% на 3 секунды.

Посох мастера увеличивает урон по области и основной урон до 140 / 190 / 240 и увеличивает прирост магической брони до 4 / 6 / 8. Способность становится переключаемой с перезарядкой 4 секунды.

<details><summary>Оригинал (EN)</summary>

Evolve into a terrifying monstrosity for 20 seconds, granting you 150 / 300 / 450 Max Health, 3 / 5 / 7 Magic Armor, reducing your Base Attack Time to 1.6 / 1.5 / 1.4, and becoming melee range with your attacks dealing 125 / 175 / 225 and 70 / 120 / 170 Splash Magic Damage, with 70% of excess attack damage above 125 / 175 / 225 added to them, and apply a 25 / 30 / 35% Movement Speed Slow for 3 seconds.

Staff of the Master Increases Splash and main damage done to 140 / 190 / 240, and increases Magic Armor gain to 4 / 6 / 8. Skill becomes a toggle activation with a 4 second cooldown.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 150 / 200 |
| Перезарядка | 50 сек |
| Время произнесения | 0.3 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Myrmidon_Ability4` |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 19 (+1.8 с уровнем) |
| Ловкость | 15 (+1.2 с уровнем) |
| Интеллект | 26 (+2.9 с уровнем) |
| Скорость передвижения | 290 |
| Скорость поворота | 630 |
| Здоровье | 150 |
| Регенерация здоровья | 0.25 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 2.4 |
| Магическая броня | 5 |
| Дальность атаки | 475 |
| Урон от атаки (мин.) | 24 |
| Урон от атаки (макс.) | 31 |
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
| Базовая сила | 19 +1.8 |
| Базовая ловкость | 15 +1.2 |
| Базовый интеллект | 26 +2.9 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | дальний бой |
| Дальность атаки | 475 (Ranged) |
| Анимация атаки | 0.40/0.40 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 4.50 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 1.77 |
| Базовая регенерация маны | 1.31 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 290 |
| Скорость поворота | 630 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 2 из 5 |
| мид | 2 из 5 |
| лес | 0 из 5 |
| офлейн | 3 из 5 |
| соло-офлейн | 2 из 5 |
| полный саппорт | 4 из 5 |
| мягкий саппорт | 5 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_Myrmidon` · id: `1417`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/myrmidon>
- Файл описания способностей: `docs/abilities.md#myrmidon`
