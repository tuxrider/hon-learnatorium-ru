<img src="../../images/heroes/555.webp" alt="Chronos" width="220">

# Хронос (Chronos)

> **Роли:** керри · **Классы:** контроль · физический · **Сложность:** 3 из 5 · **Команда:** Адские орды

## Легенда

Величайшие изобретатели Легиона людей мечтали создать армию воинов-машин, чтобы избавить людей от кровавой цены войны. Был создан лишь один, ибо никто так и не смог найти способ оживить его. Когда Адские орды вложили украденную душу в его механическую оболочку, они пробудили Хроноса к жизни и обрели благо от власти этого искусственного чудовища над самим временем.

<details><summary>Оригинал (EN)</summary>

The greatest inventors of the Human Legion dreamed of making an army of machine warriors to spare humans the bloody cost of war. Only one was ever created, for no one could ever find a way to quicken him. When the Hellbourne fed a stolen soul into its mechanical shell, they brought the Chronos to life and gained the benefit of this artificial monster's mastery over time itself.

</details>

## Способности

| Клавиша | Способность | Тип |
| --- | --- | --- |
| Q | Прыжок во времени (Time Leap) | активная |
| — | Отмотка (Rewind) | пассивная |
| — | Проклятие веков (Curse of Ages) | пассивная |
| R | Хронополе (Chronofield) | ультимативная |

### Q — Прыжок во времени (Time Leap)

<img src="../../images/abilities/535.webp" alt="Time Leap" loading="lazy" width="80">

Совершает прыжок в указанную точку, нанося 80 / 120 / 160 / 200 магического урона и накладывая на врагов вокруг вас замедление скорости передвижения 20 / 25 / 30 / 35% на 3 секунды по прибытии.

<details><summary>Оригинал (EN)</summary>

Leap to target location, dealing 80 / 120 / 160 / 200 Magic Damage and applying a 20 / 25 / 30 / 35% Movement Speed Slow for 3 seconds to enemies around you upon arrival.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 90 / 100 / 110 |
| Перезарядка | 14 сек / 13 сек / 12 сек / 11 сек |
| Время произнесения | 0.1 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Chronos_Ability1_Enemy` |

### • — Отмотка (Rewind)

<img src="../../images/abilities/540.webp" alt="Rewind" loading="lazy" width="80">

Даёт 25% шанс быстро исцелить 50 / 60 / 70 / 80% полученного урона.

<details><summary>Оригинал (EN)</summary>

Grants a 25% chance to quickly Heal 50 / 60 / 70 / 80% of any damage taken.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Проклятие веков (Curse of Ages)

<img src="../../images/abilities/541.webp" alt="Curse of Ages" loading="lazy" width="80">

Даёт вашим атакам 25% шанс нанести Сокрушение, оглушая на 1 секунду и нанося 45 / 70 / 95 / 120 дополнительного магического урона.

Шанс срабатывания увеличивается в 3 раза, если цель находится под действием Хронополя.

Не суммируется с другими видами Сокрушения.

<details><summary>Оригинал (EN)</summary>

Grants your attacks a 25% chance to deal Bash, stunning for 1 second and dealing 45 / 70 / 95 / 120 bonus Magic Damage.

Proc chance increases by 3x if the target is affected by Chronofield.

Does not stack with other forms of Bash.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1.3 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Chronos_Ability3` |

### R — Хронополе (Chronofield)

<img src="../../images/abilities/545.webp" alt="Chronofield" loading="lazy" width="80">

Создаёт Хронополе в указанной точке на 3 / 4 / 5 секунды. Все не принадлежащие вам юниты внутри Хронополя заморожены. Находясь внутри Хронополя, вы получаете проход сквозь юнитов и 1000 скорости передвижения.

Посох мастера (Staff of the Master) увеличивает длительность до 4 / 5 / 6 секунд и снижает перезарядку до 120 секунд. Союзники вместо заморозки замедляются.

<details><summary>Оригинал (EN)</summary>

Create a Chronofield at target location for 3 / 4 / 5 seconds. All non-owned units within the Chronofield are Frozen. You gain Unitwalking and 1000 Movement Speed while inside the Chronofield.

Staff of the Master increases duration to 4 / 5 / 6 seconds and lowers the cooldown to 120 seconds. Allies are slowed instead of being frozen.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 175 / 200 |
| Перезарядка | 160 сек |
| Время произнесения | 0.5 сек |
| Радиус | 400 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Chronos_Ability4` |

## Стартовые характеристики

| Параметр | Значение |
| --- | --- |
| Сила | 22 (+1.5 с уровнем) |
| Ловкость | 20 (+3 с уровнем) |
| Интеллект | 15 (+1.5 с уровнем) |
| Скорость передвижения | 305 |
| Скорость поворота | 630 |
| Здоровье | 150 |
| Регенерация здоровья | 1 |
| Мана | 0 |
| Регенерация маны | 0.01 |
| Броня | -0.3 |
| Магическая броня | 5 |
| Дальность атаки | 150 |
| Урон от атаки (мин.) | 33 |
| Урон от атаки (макс.) | 39 |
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
| Базовая сила | 22 +1.5 |
| Базовая ловкость | 20 +3 |
| Базовый интеллект | 15 +1.5 |

**Атака**

| Параметр | Значение |
| --- | --- |
| Тип атаки | ближний бой |
| Дальность атаки | 150 (Melee) |
| Анимация атаки | 0.50/0.30 |

**Живучесть**

| Параметр | Значение |
| --- | --- |
| Броня | 2.50 |
| Магическая броня | 5 |
| Базовая регенерация здоровья | 2.76 |
| Базовая регенерация маны | 0.76 |

**Передвижение**

| Параметр | Значение |
| --- | --- |
| Скорость передвижения | 305 |
| Скорость поворота | 630 |

## Оценки ролей

| Параметр | Значение |
| --- | --- |
| керри | 5 из 5 |
| мид | 1 из 5 |
| лес | 0 из 5 |
| офлейн | 2 из 5 |
| соло-офлейн | 3 из 5 |
| полный саппорт | 0 из 5 |
| мягкий саппорт | 0 из 5 |

---

## Технические данные

- Внутреннее имя: `Hero_Chronos` · id: `555`
- Источник: <https://heroesofnewerth.com/ru/learnatorium/heroes/chronos>
- Файл описания способностей: `docs/abilities.md#chronos`
