<img src="../../images/heroes/3588.webp" alt="Engineer" width="220">

# Инженер (Engineer)

> **Роли:** керри · **Классы:** контроль · физический · **Сложность:** 3 из 5 · **Команда:** Легион

## Легенда

Инженером движет не одна лишь причуда. Некогда скромный, любящий выпить строитель в Легионе, он со временем освоил всевозможные машины. Вооружённый мушкетоном собственной конструкции и таскающий на спине эль и целый арсенал, он представляет собой странное, но впечатляющее зрелище на поле боя.

<details><summary>Оригинал (EN)</summary>

The Engineer is a man driven by more than mere eccentricity. Once a humble, hard-drinking builder in the Legion, he came to master all manner of machines. Wielding a blunderbuss of his own design and hoisting ale and a veritable armory on his back, he is a strange but impressive sight on the battlefield.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Бочка (The Keg) | активная |
| W | Паровая турель (Steam Turret) | активная |
| E | Разгон (Overdrive) | активная |
| R | Энергетическое поле (Energy Field) | ультимативная |

### Q — Бочка (The Keg)

<img src="../../images/abilities/3556.webp" alt="The Keg" loading="lazy" width="80">

Бросает вашу Бочку в указанную точку, нанося 80 / 150 / 220 / 290 магического урона и стан на 1.6 / 1.9 / 2.2 / 2.5 сек в области вокруг этой точки.

Юниты, поражённые этой способностью, отбрасываются от места удара. Вас может отбросить, но вы не получите урона и не будете оглушены.

<details><summary>Оригинал (EN)</summary>

Throw your Keg at target location, dealing 80 / 150 / 220 / 290 Magic Damage and a 1.6 / 1.9 / 2.2 / 2.5 second Stun in an area around that position.

Units hit with this ability are pushed away from the impact. You can be pushed, but not damaged or Stunned.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 110 / 115 / 120 / 125 |
| Перезарядка | 12 сек |
| Время произнесения | 1 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Паровая турель (Steam Turret)

<img src="../../images/abilities/3559.webp" alt="Steam Turret" loading="lazy" width="80">

Устанавливает Паровую турель в указанной точке, которая наносит 26 / 44 / 62 / 80 физического урона за попадание. Турель имеет 450 / 475 / 500 / 525 дальности атаки и наследует ваш инвентарь и 50% скорости атаки, которую даёт вам Ловкость.

Паровая турель не подвержена действию никаких источников исцеления, регенерации здоровья или маны.

Паровая турель погибает от 3 ударов героев ближнего боя, боссов и вражеских строений (6 от героев дальнего боя и 12 ударов от других юнитов) и не привлекает агро линейных крипов. Её здоровье полностью восстанавливается, если она не получала урон 4 сек.

Вы можете уничтожить собственную турель, атакуя её.

<details><summary>Оригинал (EN)</summary>

Deploy a Steam Turret at target location that deals 26 / 44 / 62 / 80 Physical Damage per hit. The Turret has 450 / 475 / 500 / 525 Attack Range and inherits your Inventory and 50% of the Attack Speed granted by Agility from you.

Steam Turret is unaffected by all sources of heals, Health or Mana Regeneration.

Steam Turret dies in 3 hits from melee heroes, Bosses and enemy buildings ( 6 from ranged heroes and 12 hits from other units) and does not aggro Lane Creeps. Its Health regenerates to full after not taking damage for 4 seconds.

You can destroy your own turret by attacking it.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 40 / 60 / 80 / 100 |
| Перезарядка | 26 сек / 22 сек / 18 сек / 14 сек |
| Время произнесения | 0.3 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Engineer_Ability2_Suppression` |

### E — Разгон (Overdrive)

<img src="../../images/abilities/3571.webp" alt="Overdrive" loading="lazy" width="80">

Накладывает на вас Разгон на 4 / 6 / 8 / 10 сек. Пока эффект активен, вы получаете 25 скорости атаки в секунду до конца действия. Во время действия бонус также получают ближайшие башни и турели.

<details><summary>Оригинал (EN)</summary>

Apply Overdrive to yourself for 4 / 6 / 8 / 10 seconds. While active, gains 25 Attack Speed per second until the end of the effect. During the effect, nearby towers and turrets receive the bonus too.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 / 60 / 70 / 80 |
| Перезарядка | 30 сек |
| Радиус | 900 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Engineer_Ability3` |

### R — Энергетическое поле (Energy Field)

<img src="../../images/abilities/3574.webp" alt="Energy Field" loading="lazy" width="80">

Создаёт вокруг вас Энергетическое поле, которое наносит 50 / 75 / 100 магического урона в секунду в течение 6 / 8 / 10 сек, с Модулятором в центре.

У врагов, которые входят в поле или выходят из него, снимаются все баффы, они получают 100 чистого урона, молчание на 2 сек и Замешательство с постепенно спадающим замедлением скорости передвижения на 100%.

Уничтожение Модулятора останавливает Энергетическое поле.

Посох мастера: Энергетическое поле теперь можно бросить на расстояние до 800 ед. Теперь Энергетическое поле срабатывает сразу при появлении. Также теперь наносит 1.5% макс. здоровья вражеского героя в секунду в виде магического урона.

<details><summary>Оригинал (EN)</summary>

Create an Energy Field around you that deals 50 / 75 / 100 Magic Damage per second for 6 / 8 / 10 seconds with a Modulator at its center.

Enemies who enter or exit the Field have their Buffs purged, take 100 true damage and get a 2 second Silence and Perplex with a tapering 100% Movement Speed Slow.

Killing the Modulator stops the Energy Field.

Staff of the Master: Energy Field can now be thrown up to 800 units away. Energy Field now procs its effects immediately upon spawning. Now also deals 1.5% of the enemy hero's Max Health per second as Magic Damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 |
| Перезарядка | 105 сек / 95 сек / 85 сек |
| Время произнесения | 1 сек |
| Радиус | 475 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Engineer_Ability4_Zap` |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 20 (+2 с уровнем) |
| Ловкость | 18 (+3 с уровнем) |
| Интеллект | 20 (+2.1 с уровнем) |
| Скорость передвижения | 295 |
| Скорость поворота | 630 |
| Здоровье | 150 |
| Регенерация здоровья | 0.25 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 0.8 |
| Магическая броня | 5 |
| Дальность атаки | 500 |
| Урон от атаки (мин.) | 23 |
| Урон от атаки (макс.) | 30 |
| Анимация атаки | 450 |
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
| Базовая сила | 20 +2 |
| Базовая ловкость | 18 +3 |
| Базовый интеллект | 20 +2.1 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | дальний бой |
| Дальность атаки | 500 (Ranged) |
| Анимация атаки | 0.45/0.55 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 3.32 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 1.85 |
| Базовая регенерация маны | 1.01 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 295 |
| Скорость поворота | 630 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 5 из 5 |
| мид | 3 из 5 |
| лес | 0 из 5 |
| офлейн | 2 из 5 |
| соло-офлейн | 0 из 5 |
| полный саппорт | 0 из 5 |
| мягкий саппорт | 0 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_Engineer` · id: `3588`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/engineer>
- Файл описания способностей: `docs/abilities.md#engineer`
