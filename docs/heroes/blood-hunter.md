<img src="../../images/heroes/493.webp" alt="Blood Hunter" width="220">

# Блад Хантер (Blood Hunter)

> **Роли:** керри · **Классы:** физический · магия · **Сложность:** 3.5 из 5 · **Команда:** Адские орды

## Легенда

Хотя Охотники состояли в Звериной Орде в её войне против людей, они всегда предпочитали тьму свету, и их склонили на сторону Адских орд обещанием человеческой крови. Их возглавляет предатель Блад Хантер — стремительный и смертоносный воин, который питается кровью своих врагов и исцеляется с ужасающей скоростью.

<details><summary>Оригинал (EN)</summary>

Although the Hunters were members of the Beast Horde in its war against the humans, they always preferred the darkness to the light, and were won over to the Hellbourne with the promise of human blood. They are led by the traitor Blood Hunter, a swift and deadly warrior who feeds on the blood of his enemies and heals with horrifying speed.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Кровавое безумие (Blood Crazy) | активная |
| W | Пиршество (Feast) | активная |
| — | Чутьё крови (Blood Sense) | пассивная |
| R | Кровоизлияние (Hemorrhage) | ультимативная |

### Q — Кровавое безумие (Blood Crazy)

<img src="../../images/abilities/482.webp" alt="Blood Crazy" loading="lazy" width="80">

Накладывает молчание на противника и противников вокруг основной цели на 4 секунды, нанося 60 магического урона и 10 / 20 / 30 / 40 магического урона в секунду.

Ваши обычные атаки по поражённым целям увеличивают длительность молчания на 0.5 секунды.

<details><summary>Оригинал (EN)</summary>

Silence an enemy and enemies around the main target for 4 seconds, dealing 60 Magic Damage and 10 / 20 / 30 / 40 Magic Damage per second.

Your autoattacks against affected targets increase the duration of the Silence by 0.5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 / 70 / 80 / 90 |
| Перезарядка | 15 сек / 13 сек / 11 сек / 9 сек |
| Время произнесения | 1 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_BloodHunter_Ability1_Debuff` |

### W — Пиршество (Feast)

<img src="../../images/abilities/484.webp" alt="Feast" loading="lazy" width="80">

Исцеляет вас каждый раз, когда вы убиваете юнит, на 10 / 15 / 20 / 25% его макс. здоровья (15 / 30 / 45 / 60% для вражеских героев).

Выберите вражеского крипа, чтобы убить его, — срабатывает часть исцеления «Пиршества».

На 4 уровне способности, если использовать её на определённых нейтральных крипах, Блад Хантер наследует их способность-ауру. Способность-аура теряется при получении другой или если Блад Хантер погибает.

<details><summary>Оригинал (EN)</summary>

Heals you each time you kill a unit for 10 / 15 / 20 / 25% of their max health (15 / 30 / 45 / 60% for enemy heroes).

Target an enemy creep to Kill it, triggering the heal portion on Feast.

At ability level 4, if used on certain Neutral Creeps, Blood Hunter inherits their aura ability. The aura ability is lost upon gaining another one, or if Blood Hunter dies.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 / 55 / 60 / 65 |
| Перезарядка | 45 сек / 40 сек / 35 сек / 30 сек |
| Время произнесения | 0.3 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Чутьё крови (Blood Sense)

<img src="../../images/abilities/486.webp" alt="Blood Sense" loading="lazy" width="80">

Раскрывает вражеских героев, чьё здоровье падает ниже 25 / 30 / 35 / 40%, и даёт обзор на них в радиусе 1500 / 3000 / 4500 / по всей карте. Ваши обычные атаки наносят поражённым целям дополнительно 10 / 20 / 30 / 40% его базового урона.

Если союзный или вражеский герой находится в этих условиях, Блад Хантер получает 10 / 20 / 30 / 40% скорости передвижения.

<details><summary>Оригинал (EN)</summary>

Reveal and gain Sighted of enemy heroes who fall below 25 / 30 / 35 / 40% Health within 1500 / 3000 / 4500 / global range. Your autoattacks deal a bonus 10 / 20 / 30 / 40% of his Base Damage to affected targets.

If an ally or enemy hero are under these conditions, Blood Hunter gains 10 / 20 / 30 / 40% Movement Speed.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_BloodHunter_Ability3_Self` |

### R — Кровоизлияние (Hemorrhage)

<img src="../../images/abilities/490.webp" alt="Hemorrhage" loading="lazy" width="80">

Выпускает острый шип в главную артерию противника, нанося 250 / 375 / 500 улучшенного магического урона и накладывая «Кровоизлияние» на 5 / 7 / 9 секунд.

Наносит улучшенный магический урон, равный 40 / 60 / 80% пройденного ими расстояния за время действия.

Телепортация не вызывает урон от «Кровоизлияния» при перемещении юнита.

Посох мастера заставляет «Кровоизлияние» действовать в радиусе вокруг цели.

<details><summary>Оригинал (EN)</summary>

Shoot out a sharp spike at an enemy's major artery, dealing 250 / 375 / 500 Superior Magic Damage and applying Hemorrhage for 5 / 7 / 9 seconds.

Deals Superior Magic Damage equal to 40 / 60 / 80% of the distance they move over the duration.

Teleporting will not trigger the damage caused by Hemorrhage when the unit is displaced.

Staff of the Master causes Hemorrhage to apply in a radius around the target.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 200 / 250 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_BloodHunter_Ability4` |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 22 (+2 с уровнем) |
| Ловкость | 24 (+3 с уровнем) |
| Интеллект | 18 (+1.7 с уровнем) |
| Скорость передвижения | 295 |
| Скорость поворота | 630 |
| Здоровье | 150 |
| Регенерация здоровья | 1 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 0 |
| Магическая броня | 5 |
| Дальность атаки | 150 |
| Урон от атаки (мин.) | 29 |
| Урон от атаки (макс.) | 35 |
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
| Основная характеристика | Agility |
| Базовая сила | 22 +2 |
| Базовая ловкость | 24 +3 |
| Базовый интеллект | 18 +1.7 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | ближний бой |
| Дальность атаки | 150 (Melee) |
| Анимация атаки | 0.50/0.50 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 3.36 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 2.76 |
| Базовая регенерация маны | 0.91 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 295 |
| Скорость поворота | 630 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 5 из 5 |
| мид | 2 из 5 |
| лес | 3 из 5 |
| офлейн | 1 из 5 |
| соло-офлейн | 0 из 5 |
| полный саппорт | 0 из 5 |
| мягкий саппорт | 0 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_BloodHunter` · id: `493`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/blood-hunter>
- Файл описания способностей: `docs/abilities.md#blood-hunter`
