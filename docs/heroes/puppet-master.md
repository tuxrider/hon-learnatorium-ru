<img src="../../images/heroes/1653.webp" alt="Puppet Master" width="220">

# Кукловод (Puppet Master)

> **Роли:** керри · **Классы:** контроль · физический · **Сложность:** 3 из 5 · **Команда:** Адские орды

## Легенда

Хотя все демоны в рядах Адских орд внушают ужас, лишь немногие заслуживают называться «жуткими». Но именно это слово лучше всего подходит Кукловоду, чьи ухмылки, бормотание и ликующий хохот говорят не просто о призраке смерти, а о чём-то худшем. Его марионетки — оскорбление жизни: либо фальшивые существа, наполненные украденной жизнью, либо живые создания, искорёженные его волей.

<details><summary>Оригинал (EN)</summary>

Although all the daemons of the Hellbourne ranks are terrifying, few deserve to be called "creepy." Yet that is the best word for the Puppet Master, whose smirks and gibbers and cackles of glee bespeak not just the specter of death, but something worse. His puppets are offenses to life -- either false things imbued with stolen life, or living things twisted to his will.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Хватка кукловода (Puppeteer's Hold) | активная |
| W | Кукольное представление (Puppet Show) | активная |
| — | Хлыст (Whiplash) | пассивная |
| R | Кукла вуду (Voodoo Puppet) | ультимативная |

### Q — Хватка кукловода (Puppeteer's Hold)

<img src="../../images/abilities/1633.webp" alt="Puppeteer's Hold" loading="lazy" width="80">

Свяжите вражеского юнита нитями своей марионетки, накладывая Узы на 2.6 / 3.3 / 3.9 / 4.5 сек с силой притяжения 80 / 100 / 120 / 140. Если цель отойдёт от центра, её притянет обратно.

<details><summary>Оригинал (EN)</summary>

Tie up an enemy unit with your puppet strings, applying a 2.6 / 3.3 / 3.9 / 4.5 second Bind with a 80 / 100 / 120 / 140 Pull Force. If the target moves away from the center they will be pulled back.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 115 / 130 / 145 |
| Перезарядка | 14 сек |
| Время произнесения | 0.6 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_PuppetMaster_Ability1` |

### W — Кукольное представление (Puppet Show)

<img src="../../images/abilities/1639.webp" alt="Puppet Show" loading="lazy" width="80">

Заставьте вражеского юнита атаковать любой ближайший юнит в течение 2 / 2.5 / 3 / 3.5 сек.

В первую очередь в качестве целей атаки будут выбираться вражеские герои и юниты. Кукольное представление остаётся активным даже после гибели первой принудительно атакованной цели.

<details><summary>Оригинал (EN)</summary>

Force an enemy unit to attack any nearby unit for 2 / 2.5 / 3 / 3.5 seconds.

Will prioritize enemy heroes and units first as targets of the attack. Puppet Show remains active even after the initial force-attacked target dies.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 115 / 130 / 145 / 160 |
| Перезарядка | 20 сек |
| Время произнесения | 0.6 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_PuppetMaster_Ability2_Expire` |

### • — Хлыст (Whiplash)

<img src="../../images/abilities/1646.webp" alt="Whiplash" loading="lazy" width="80">

Даёт каждой 4-й атаке критический удар с множителем 1.5 / 1.75 / 2 / 2.25x и урон по области 25 / 50 / 75 / 100%.

Если не атаковать в течение 12 / 10 / 8 / 6 сек., снимается 1 заряд способности, уменьшая количество атак до срабатывания следующего «Хлыста».

<details><summary>Оригинал (EN)</summary>

Grants every 4th Attack a 1.5 / 1.75 / 2 / 2.25x Critical Strike with 25 / 50 / 75 / 100% Splash Damage.

Not attacking for 12 / 10 / 8 / 6 seconds removes 1 charge on the skill, reducing the number of attacks to proc the next Whiplash instance.

</details>

| Параметр | Значение |
| --- | --- |
| Заряды | 4 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Кукла вуду (Voodoo Puppet)

<img src="../../images/abilities/1648.webp" alt="Voodoo Puppet" loading="lazy" width="80">

Даёт 15 / 30 / 45 скорости атаки.

Выберите вражеского юнита, чтобы создать атакуемую куклу с 500 / 750 / 1000 здоровья, привязанную к нему с дальностью привязи 1500. Кукла наносит цели магический урон, равный 110 / 120 / 130% получаемого урона.

Все дебаффы и станы, наложенные на куклу, переносятся на привязанную цель. При достижении 0 здоровья Кукла вуду сохраняется ещё 1.5 / 2.25 / 3 сек.

Посох мастера увеличивает получаемый магический урон до 130 / 155 / 180%. Дальность привязи увеличена до 2000 ед.

<details><summary>Оригинал (EN)</summary>

Grants 15 / 30 / 45 Attack Speed.

Target an enemy unit to spawn an attackable 500 / 750 / 1000 Health Puppet linked to them with a leash range of 1500. The Puppet deals Magic Damage to the target equal to 110 / 120 / 130% of the incoming damage.

All Debuffs and Stuns applied to the Puppet are transferred to the linked target. Upon reaching 0 HP, Voodoo Puppet persists for another 1.5 / 2.25 / 3 seconds.

Staff of the Master increases the Magic Damage taken to 130 / 155 / 180%. Leash range increased to 2000 units.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 200 / 250 |
| Перезарядка | 120 сек / 110 сек / 100 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 18 (+1.9 с уровнем) |
| Ловкость | 20 (+2 с уровнем) |
| Интеллект | 21 (+3.1 с уровнем) |
| Скорость передвижения | 295 |
| Скорость поворота | 720 |
| Здоровье | 150 |
| Регенерация здоровья | 0.25 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | 0 |
| Магическая броня | 5 |
| Дальность атаки | 575 |
| Урон от атаки (мин.) | 28 |
| Урон от атаки (макс.) | 36 |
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
| Базовая сила | 18 +1.9 |
| Базовая ловкость | 20 +2 |
| Базовый интеллект | 21 +3.1 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | дальний бой |
| Дальность атаки | 575 (Ranged) |
| Анимация атаки | 0.40/0.97 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 2.80 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 1.69 |
| Базовая регенерация маны | 1.06 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 295 |
| Скорость поворота | 720 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 5 из 5 |
| мид | 3 из 5 |
| лес | 0 из 5 |
| офлейн | 3 из 5 |
| соло-офлейн | 0 из 5 |
| полный саппорт | 0 из 5 |
| мягкий саппорт | 1 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_PuppetMaster` · id: `1653`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/puppet-master>
- Файл описания способностей: `docs/abilities.md#puppet-master`
