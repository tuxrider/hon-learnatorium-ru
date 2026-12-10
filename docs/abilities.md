# Все способности Heroes of Newerth

Сначала способности героев (по алфавиту имён героев), затем способности нейтральных юнитов, 
предметов и прочего. Формат: **русское название (English)** и текст описания.

<a id="accursed"></a>

## Проклятый (Accursed)

### Q — Прижигание (Cauterize)

<img src="../images/abilities/330.webp" alt="Cauterize" loading="lazy" width="80">

Взорвите воздух вокруг цели ценой 50 / 75 / 100 / 125 магического урона самому себе, нанося 100 / 150 / 200 / 250 магического урона, если это враг, или исцеляя на 100 / 150 / 200 / 250 здоровья, если это союзник.

<details><summary>Оригинал (EN)</summary>

Burst the air around a target at the cost of 50 / 75 / 100 / 125 Magic Damage to yourself, dealing 100 / 150 / 200 / 250 Magic Damage if it's an enemy or healing for 100 / 150 / 200 / 250 Health if it's an ally.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 |
| Перезарядка | 6 сек |
| Время произнесения | 0.7 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Огненный щит (Fire Shield)

<img src="../images/abilities/331.webp" alt="Fire Shield" loading="lazy" width="80">

Окутайте союзника щитом из пламени на 15 сек., снимая дебаффы и станы и поглощая до 110 / 140 / 170 / 200 урона.

Если щит достигает своего предела, он взрывается и наносит 110 / 140 / 170 / 200 магического урона ближайшим врагам.

<details><summary>Оригинал (EN)</summary>

Cover an Ally in a shield of flames for 15 seconds, removing Debuffs and stuns and absorbing up to 110 / 140 / 170 / 200 damage.

If the shield hits its limit, it explodes and deals 110 / 140 / 170 / 200 Magic Damage to nearby enemies.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 105 / 110 / 115 |
| Перезарядка | 18 сек / 15 сек / 12 сек / 9 сек |
| Время произнесения | 0.7 сек |
| Радиус | 700 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Accursed_Ability2` |

### E — Прожигание (Sear)

<img src="../images/abilities/334.webp" alt="Sear" loading="lazy" width="80">

Ваши атаки и способности накладывают на врагов Прожигание, замедляющее их скорость передвижения на -5 / -10 / -15 / -20% на 2 секунды. Союзники, атакующие цель под действием Прожигания, получают 10 / 20 / 30 / 40 скорости атаки и 10% скорости передвижения.

Активируйте, чтобы создать Пылающее пламя на земле на 4 секунды, наносящее 10 / 20 / 30 / 40 магического урона в секунду врагам и исцеляющее вас на 8 / 12 / 16 / 20 + 0.4 / 0.6 / 0.8 / 1% от вашего макс. здоровья в секунду.

<details><summary>Оригинал (EN)</summary>

Your attacks and abilities apply Sear to enemies that slows their Movement Speed by -5 / -10 / -15 / -20% for 2 seconds. Allies who attack a target afflicted with Sear gain 10 / 20 / 30 / 40 Attack Speed and 10% Movement Speed.

Activate to create a Searing Flame on the ground for 4 seconds, dealing 10 / 20 / 30 / 40 Magic Damage per second to enemies and Healing yourself for 8 / 12 / 16 / 20 + 0.4 / 0.6 / 0.8 / 1% of your Max Health per second.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 |
| Перезарядка | 24 сек / 22 сек / 20 сек / 18 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Accursed_Ability3_Debuff` |

### R — Пожирание огня (Flame Consumption)

<img src="../images/abilities/339.webp" alt="Flame Consumption" loading="lazy" width="80">

Окружите себя мощным огненным смерчем, снимающим дебаффы и превращающим 100% получаемого урона в получаемое здоровье на 3 / 4 / 5 секунд.

Посох мастера увеличивает длительность до 5 / 6 / 7 секунд и позволяет применять Пожирание огня под действием молчания или стана.

<details><summary>Оригинал (EN)</summary>

Surround yourself with a powerful fire tornado, removing Debuffs and converting 100% of damage taken to Health gained for 3 / 4 / 5 seconds.

Staff of the Master increases the duration to 5 / 6 / 7 seconds and allows Flame Consumption to be cast while Silenced or Stunned.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 60 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Accursed_Ability4` |

<a id="aluna"></a>

## Алуна (Aluna)

### Q — Изумрудная молния (Emerald Lightning)

<img src="../images/abilities/343.webp" alt="Emerald Lightning" loading="lazy" width="80">

Выпустите молнию во врага: она один раз отскакивает к ближайшему противнику, оглушая их на 1.25 / 1.5 / 1.75 / 2 сек и похищая у каждого 30 / 40 / 50 / 60 скорости атаки на 5 сек.

<details><summary>Оригинал (EN)</summary>

Fire lightning at an enemy, bouncing once to the closest enemy and stunning them for 1.25 / 1.5 / 1.75 / 2 seconds and stealing 30 / 40 / 50 / 60 Attack Speed from each for 5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 95 / 110 / 125 |
| Перезарядка | 15 сек / 14 сек / 13 сек / 12 сек |
| Время произнесения | 1 сек |
| Радиус | 500 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Aluna_Ability1_Self` |

### W — Мощный бросок (Power Throw)

<img src="../images/abilities/348.webp" alt="Power Throw" loading="lazy" width="80">

Метните своё оружие по прямой с убийственной скоростью и точностью, нанося 150 / 220 / 290 / 360 магического урона каждому поражённому врагу.

<details><summary>Оригинал (EN)</summary>

Throw your weapon with deadly speed and accuracy in a line, dealing 150 / 220 / 290 / 360 Magic Damage to every enemy hit.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 95 / 100 / 105 / 110 |
| Перезарядка | 10 сек |
| Время произнесения | 0.8 сек |
| Радиус | 125 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Дежавю (Deja Vu)

<img src="../images/abilities/354.webp" alt="Deja Vu" loading="lazy" width="80">

Можно применить 3 раза.

Первое: вы получаете проход сквозь юнитов и 30 / 35 / 40 / 45% скорости передвижения на 3 / 4 / 5 / 6 сек.

Второе: по пути, который вы прошли с момента активации, отправляется Тень, замедляя поражённых врагов на -25 / -30 / -35 / -40% скорости передвижения на 3 / 3.5 / 4 / 4.5 сек.

Третье: телепортация к местоположению Тени.

<details><summary>Оригинал (EN)</summary>

Can be activated 3 times.

First: Gain unitwalking and 30 / 35 / 40 / 45% Movement Speed for 3 / 4 / 5 / 6 seconds.

Second: Send a Shadow along the path you took from activation, slowing enemies hit by -25 / -30 / -35 / -40% Movement Speed for 3 / 3.5 / 4 / 4.5 seconds.

Third: Teleport to the Shadow's location.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 / 70 / 80 / 90 |
| Перезарядка | 24 сек / 22 сек / 20 сек / 18 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Aluna_Ability3` |

### R — Красный изумруд (Emerald Red)

<img src="../images/abilities/362.webp" alt="Emerald Red" loading="lazy" width="80">

Усиливает ваши способности и увеличивает скорость произнесения на 50 на следующие 10 сек.

Изумрудная молния: длительность баффа и штрафа скорости атаки увеличивается до 10 сек, а значение баффа и штрафа скорости атаки меняется на 75.

Мощный бросок: даёт глобальную дальность применения, и пока активен «Красный изумруд», вы получаете 0 / 1 / 2 заряда, которые можно использовать бесплатно.

Дежавю: бонус скорости передвижения увеличивается до 45 / 50 / 55 / 60%, и вы получаете 100% уклонения. Враги, коснувшиеся вас, также получают замедление скорости передвижения.

Посох мастера ускоряет восстановление перезарядки ваших базовых способностей на 250% на время действия.

<details><summary>Оригинал (EN)</summary>

Powers up your abilities and increases your Casting Speed by 50 for the next 10 seconds.

Emerald Lightning: Increases the Attack Speed buff and penalty durations to 10 seconds, and changes the Attack Speed buff/penalty value to 75.

Power Throw: Gives global cast range and gains 0 / 1 / 2 charges that are free to cast while Emerald Red is active.

Deja Vu: Increases the Movement Speed bonus to 45 / 50 / 55 / 60% and grants you 100% Evasion. Enemies that touch you also receive the Movement Speed Slow.

Staff of the Master causes the cooldowns of your basic abilities to refresh 250% faster for the duration.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 60 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Aluna_Ability4` |

<a id="amun-ra"></a>

## Амун-Ра (Amun-Ra)

### Q — Тропа разрушения (Path of Destruction)

<img src="../images/abilities/367.webp" alt="Path of Destruction" loading="lazy" width="80">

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

<img src="../images/abilities/378.webp" alt="Burning Star" loading="lazy" width="80">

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

<img src="../images/abilities/382.webp" alt="Ashes to Ashes" loading="lazy" width="80">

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

<img src="../images/abilities/387.webp" alt="Pyroclasmic Rebirth" loading="lazy" width="80">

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

<a id="andromeda"></a>

## Андромеда (Andromeda)

### Q — Комета (Comet)

<img src="../images/abilities/392.webp" alt="Comet" loading="lazy" width="80">

Метните комету из вашего измерения во врага, нанося 100 / 175 / 250 / 325 магического урона и оглушая на 1.5 / 1.6 / 1.7 / 1.8 секунды.

<details><summary>Оригинал (EN)</summary>

Hurl a comet from your dimension at an enemy, dealing 100 / 175 / 250 / 325 Magic Damage and stunning for 1.5 / 1.6 / 1.7 / 1.8 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 10 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Полярное сияние (Aurora)

<img src="../images/abilities/395.webp" alt="Aurora" loading="lazy" width="80">

Встряхните магнитное поле Нуэрта, вызывая извержение полярного сияния в линию, нанося 45 / 70 / 95 / 120 магического урона и накладывая -3 / -4 / -5 / -6 брони на 8 секунд на задетых врагов.

Даёт обзор вдоль линии на 5 секунд.

<details><summary>Оригинал (EN)</summary>

Shake the magnetic field of Newerth causing an Aurora to erupt in a line, dealing 45 / 70 / 95 / 120 Magic Damage and applying a -3 / -4 / -5 / -6 Armor for 8 seconds to enemies hit.

Grants vision along the line for 5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 40 |
| Перезарядка | 15 сек |
| Время произнесения | 1 сек |
| Радиус | 275 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Andromeda_Ability2` |

### • — Связь измерений (Dimensional Link)

<img src="../images/abilities/402.webp" alt="Dimensional Link" loading="lazy" width="80">

Даёт ауру базового урона 10 / 14 / 18 / 22% ближайшим союзным существам.

Переключите, чтобы воздействовать только на ближайших союзных героев.

Посох мастера: даёт +1000 дальности атаки на 4 секунды, когда применённая вами способность попадает по вражескому герою.

<details><summary>Оригинал (EN)</summary>

Provides a 10 / 14 / 18 / 22% Base damage aura to nearby allied units.

Toggle to affect only nearby allied heroes.

Staff of the Master: Grants +1000 Attack Range for 4 seconds when an ability you use hits an enemy hero.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Разрыв пустоты (Void Rip)

<img src="../images/abilities/405.webp" alt="Void Rip" loading="lazy" width="80">

Остановите время и пространство, чтобы мгновенно поменяться местами с другим героем и создать свою иллюзию на исходной позиции, накладывая на цель замедление скорости передвижения 10 / 20 / 30% на 3 секунды и мини-стан, если цель — враг. Иллюзия существует 20 секунд, наносит 25% урона и получает 200% урона.

Повышает вашу скорость передвижения на 10 / 20 / 30% и приравнивает дальность применения Кометы к дальности применения Разрыва пустоты на 3 секунды.

Посох мастера уменьшает перезарядку до 20 секунд. Также дарует вам иммунитет к магии на 2 секунды.

<details><summary>Оригинал (EN)</summary>

Pause time and space to instantly switch places with another hero and spawn an illusion of yourself at your original position, applying a 10 / 20 / 30% Movement Speed Slow for 3 seconds to the target and Mini-Stunning if it is an enemy. The illusion lasts 20 seconds, deals 25% Damage and takes 200% Damage.

Increases your Movement Speed by 10 / 20 / 30% and matches Comet's Cast Range to Void Rip's Cast Range for 3 seconds.

Staff of the Master reduces cooldown time to 20 seconds. Also grants you Magic Immunity for 2 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 150 / 200 |
| Перезарядка | 75 сек / 65 сек / 55 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="arachna"></a>

## Арахна (Arachna)

### Q — Паутинный выстрел (Webbed Shot)

<img src="../images/abilities/413.webp" alt="Webbed Shot" loading="lazy" width="80">

Пропитайте ваши атаки паутиной, накладывая Паутинный выстрел на 2 секунды.

Паутинный выстрел накладывает -15 / 25 / 35 / 45% скорости передвижения, -15 / 25 / 35 / 45 скорости атаки и наносит 10 / 20 / 30 / 40 магического урона в секунду.

Нажмите правой кнопкой мыши, чтобы включить автоприменение.

<details><summary>Оригинал (EN)</summary>

Imbue your attacks with webbing, inflicting Webbed Shot for 2 seconds.

Webbed Shot applies -15 / 25 / 35 / 45% Movement Speed, -15 / 25 / 35 / 45 Attack Speed, and deals 10 / 20 / 30 / 40 Magic Damage per second.

Right click to auto-cast.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 16 / 14 / 12 / 10 |
| Перезарядка | 0 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Arachna_Ability1` |

### W — Закалка панциря (Harden Carapace)

<img src="../images/abilities/416.webp" alt="Harden Carapace" loading="lazy" width="80">

Закалите ваш панцирь на короткое время, снимая с себя дебаффы и получая 10 / 20 / 30 / 40 магической брони на 5 секунд. Можно активировать под действием стана или молчания, когда эта способность достигает 4-го уровня.

<details><summary>Оригинал (EN)</summary>

Harden your carapace for a short duration, Dispelling debuffs on yourself and gaining 10 / 20 / 30 / 40 Magic Armor for 5 seconds. Can be activated while Stunned or Silenced when this ability is at level 4.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 20 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Arachna_Ability2` |

### • — Точность (Precision)

<img src="../images/abilities/418.webp" alt="Precision" loading="lazy" width="80">

Повышает ваш урон от атаки до 20 / 40 / 60 / 80% при нанесении урона существу в зависимости от его недостающего здоровья. Минимальный наносимый бонусный урон от атаки — 5%, максимальный урон достигается при 20% от макс. здоровья цели.

Наносит 50% бонусного урона по существам, не являющимся героями.

<details><summary>Оригинал (EN)</summary>

Increases your Attack Damage by up to 20 / 40 / 60 / 80% when damaging a unit based on their missing health. Minimum of 5% bonus Attack Damage dealt, maximum damage achieved at 20% of the target's max Health.

Deals 50% of the bonus damage against non-hero units.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Укус паука (Spider Sting)

<img src="../images/abilities/419.webp" alt="Spider Sting" loading="lazy" width="80">

Метните во врага паучонка. Паучонок замедляет его скорость передвижения на -40 / 60 / 80% и скорость атаки на -40 / 60 / 80, а также наносит до 375 / 750 / 1125 физического урона за 5 атак. Паучонка можно убить 5 / 6 / 7 ударами.

Посох мастера накладывает на цель сковывание, уменьшает перезарядку до 30 / 25 / 20 секунд, увеличивает дальность применения до 900 и при убийстве создаёт дополнительных паучонков.

<details><summary>Оригинал (EN)</summary>

Hurl a Spiderling at an enemy. The Spiderling slows their movement speed by -40 / 60 / 80% and attack speed by -40 / 60 / 80 and deals up to 375 / 750 / 1125 Physical Damage over 5 attacks. The spiderling can be killed with 5 / 6 / 7 hits.

Staff of the Master applies Restrain to the target, reduces cooldown to 30 / 25 / 20 seconds, increases Cast Range to 900, and spawns additional Spiderlings on kill.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 125 / 150 / 175 |
| Перезарядка | 70 сек / 50 сек / 30 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Arachna_Ability4` |

<a id="armadon"></a>

## Армадон (Armadon)

### Q — Буря соплей (Snot Storm)

<img src="../images/abilities/434.webp" alt="Snot Storm" loading="lazy" width="80">

Швыряет ком соплей во вражеский юнит, накладывая складывающееся снижение брони на -1 / -1.5 / -2 / -2.5 и складывающееся замедление скорости передвижения на -3 / -6 / -9 / -12% за каждое применение. Складывается до 5 раз. Начальное замедление — 15% скорости передвижения.

Эффект Посоха: дополнительно «Буря соплей» дважды случайным образом отскакивает к вражеским юнитам, отдавая приоритет героям в радиусе 600 ед. от основной цели.

<details><summary>Оригинал (EN)</summary>

Hurl a wad of Snot at an enemy unit, applying a stacking -1 / -1.5 / -2 / -2.5 Armor and a stacking -3 / -6 / -9 / -12% Movement Speed per use. Stacks up to 5 times. Initial slow is a 15% Movement Speed slow.

Staff Effect: Additionally, Snot Storm randomly bounces twice to enemy units, prioritizing heroes within 600 units of the main target.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 30 |
| Перезарядка | 1.5 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Armadon_Ability1` |

### W — Залп игл (Spine Burst)

<img src="../images/abilities/437.webp" alt="Spine Burst" loading="lazy" width="80">

Осыпает противников иглами, нанося 25 / 45 / 65 / 85 физического урона. Дополнительные 25 физического урона наносятся за каждый полученный «Залп игл» за последние 13 секунд.

Складывается до 6 раз. Можно включить автоприменение щелчком правой кнопкой мыши.

<details><summary>Оригинал (EN)</summary>

Shower your enemies with quills, dealing 25 / 45 / 65 / 85 Physical Damage. An additional 25 bonus Physical Damage is dealt for every Spine Burst received in the last 13 seconds.

Stacks up to 6 times. Can be toggled to auto-cast by right clicking.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 30 |
| Перезарядка | 3 сек |
| Радиус | 650 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Armadon_Ability2` |

### • — Броненосец (Armordillo)

<img src="../images/abilities/441.webp" alt="Armordillo" loading="lazy" width="80">

Снижает урон, получаемый со спины, максимум на 16 / 24 / 32 / 40%, вплоть до 0% на 100 градусах от спины. Выпускает «Залп игл» за каждые 130 урона, сниженного этой способностью.

<details><summary>Оригинал (EN)</summary>

Reduces damage taken from behind up to 16 / 24 / 32 / 40% down to 0% at 100 degrees from the back. Releases a Spine Burst for each 130 damage reduced by this ability.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Неугомонный (Restless)

<img src="../images/abilities/442.webp" alt="Restless" loading="lazy" width="80">

Увеличивает дополнительный урон «Залпа игл» на 10 / 14 / 18.

При применении заклинания дарует 10 / 20 / 30 урона от атаки и 4 / 5 / 6% скорости передвижения, а также складывающийся бонус 8 / 12 / 16 урона от атаки и 1 / 2 / 3% скорости передвижения на 10 секунд.

Эффект Посоха: выберите точку, чтобы свернуться в шар и покатиться туда. В это время вы невосприимчивы к эффектам контроля, и «Броненосец» действует во всех направлениях. По прибытии к цели «Буря соплей» и «Залп игл» применяются к вражеским юнитам в радиусе.

<details><summary>Оригинал (EN)</summary>

Increases Spine Burst's additional damage by 10 / 14 / 18.

On spell cast, grants 10 / 20 / 30 Attack Damage and 4 / 5 / 6% Movement Speed, plus a stacking bonus 8 / 12 / 16 Attack Damage and 1 / 2 / 3% Movement Speed for 10 seconds.

Staff Effect: Target a location to become a ball and roll there. You are immune to Crowd Control effects during this time, and Armordillo applies in all directions during this time. Upon reaching the destination, Snot Storm and Spine Burst are applied to enemy units within radius.

</details>

| Параметр | Значение |
| --- | --- |
| Время произнесения | 0.1 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Armadon_Ability4` |

<a id="artesia"></a>

## Артезия (Artesia)

### Q — Чародейский снаряд (Arcane Missile)

<img src="../images/abilities/4270.webp" alt="Arcane Missile" loading="lazy" width="80">

Выпустите самонаводящийся огонёк в указанную точку. Огонёк пролетает до 1200 ед. от места появления.

При соприкосновении наносит 125 / 150 / 175 / 200 магического урона и накладывает замедление скорости передвижения на 15% на 3 секунды в небольшом радиусе.

<details><summary>Оригинал (EN)</summary>

Fire a homing wisp towards a target location. The wisp travels up to 1200 units from its origin.

On contact, deals 125 / 150 / 175 / 200 Magic Damage and inflicts a 15% Movement Speed Slow for 3 seconds in a small radius.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 90 / 100 / 110 |
| Перезарядка | 4 сек / 3.5 сек / 3 сек / 2.5 сек |
| Время произнесения | 0.5 сек |
| Радиус | 90 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Танец смерти (Dance of Death)

<img src="../images/abilities/4278.webp" alt="Dance of Death" loading="lazy" width="80">

Произносите до 4.5 / 6 / 7.5 / 9 секунд, чтобы создавать и выпускать Чародейские стрелы каждые .4 / .35 / .3 / .25 секунды, получить возможность стрелять Чародейскими снарядами сквозь крипов с удвоенной скоростью, а также получить проход сквозь юнитов и обзор 800 ед.

Применение способностей, предметов и передвижение не прервут произнесение.

<details><summary>Оригинал (EN)</summary>

Channel up to 4.5 / 6 / 7.5 / 9 seconds to generate and fire Arcane Bolts every .4 / .35 / .3 / .25 seconds, be able to shoot Arcane Missiles through creeps at twice the speed and gain Unitwalking and 800 clearvision.

Using abilities, items, and moving will not stop the channel.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 10 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Чародейские стрелы (Arcane Bolts)

<img src="../images/abilities/4283.webp" alt="Arcane Bolts" loading="lazy" width="80">

При применении заклинания выпускает 0 / 4 Чародейские стрелы, которые находят случайных вражеских героев в радиусе 800 и наносят по 0 / 15 / 20 / 25 / 30 магического урона каждая.

Активируйте эту способность, чтобы переключиться в Режим исцеления. В Режиме исцеления Чародейская стрела и Чародейские стрелы исцеляют союзников, а не наносят урон врагам. Перезарядка и стоимость маны Чародейской стрелы также сокращаются вдвое.

<details><summary>Оригинал (EN)</summary>

On spellcast, release 0 / 4 Arcane Bolts that seek out random enemy heroes within 800 distance and deal 0 / 15 / 20 / 25 / 30 Magic Damage each.

Activate this ability to switch into Healing Mode. While in Healing Mode, Arcane Missile and Arcane Bolts will heal allies instead of damaging enemies. The cooldown and mana cost of Arcane Missile are also cut in half.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0.2 сек |
| Радиус | 800 |
| Уровни изучения | 0 / 1 / 3 / 5 / 7 |
| Максимальный уровень | 5 |

### R — Проекция сущности (Essence Projection)

<img src="../images/abilities/4291.webp" alt="Essence Projection" loading="lazy" width="80">

Призывает Проекцию сущности на 20 секунд, которая дарует ближайшим союзным героям 20 / 30 / 40 здоровья или маны в секунду в Режиме исцеления или Режиме урона соответственно.

Кроме того, она повторяет ваши применения Чародейской стрелы и получает заряды Чародейских стрел вместе с вами.

Проекцию можно перемещать с перезарядкой 8 секунд.

Посох мастера увеличивает дальность применения до глобальной, снижает перезарядку до 60 секунд и снижает перезарядку перемещения до 4 секунд (+2 секунды, если она слишком близко к вражескому источнику).

<details><summary>Оригинал (EN)</summary>

Summon an Essence Projection for 20 seconds that grants nearby ally heroes 20 / 30 / 40 Health or Mana per second in Healing or Damage Mode, respectively.

In addition, it will mirror your Arcane Missile casts and gain charges of Arcane Bolts as you do.

The Projection can be moved on an 8 second cooldown.

Staff of the Master increases cast range to Global, reduces cooldown to 60 seconds, and reduces the relocation cooldown to 4 seconds (+2 seconds if too close to enemy Well).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 |
| Перезарядка | 70 сек |
| Время произнесения | 0.5 сек |
| Радиус | 900 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="behemoth"></a>

## Бегемот (Behemoth)

### Q — Разлом (Fissure)

<img src="../images/abilities/447.webp" alt="Fissure" loading="lazy" width="80">

Разорвите землю, создав в указанном направлении непроходимую стену, которая наносит 125 / 175 / 225 / 275 магического урона вражеским юнитам и оглушает их на 1.3 / 1.45 / 1.6 / 1.75 сек.

Стена существует 6.5 / 7 / 7.5 / 8 сек, и её можно обрушить досрочно, активировав способность снова.

<details><summary>Оригинал (EN)</summary>

Rip the earth apart, creating an impassable wall in target direction which deals 125 / 175 / 225 / 275 Magic Damage to enemy units and stuns them for 1.3 / 1.45 / 1.6 / 1.75 seconds.

Wall lasts for 6.5 / 7 / 7.5 / 8 seconds and could be collapsed early by activating the ability again.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 15 сек |
| Время произнесения | 1.19 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Ярость (Enrage)

<img src="../images/abilities/452.webp" alt="Enrage" loading="lazy" width="80">

Усильте вашу следующую атаку в течение 14 секунд, чтобы она нанесла дополнительно 125 / 200 / 275 / 350% базового урона.

Посох мастера: даёт дополнительную способность (Яростный прыжок), которую можно применить, чтобы прыгнуть в указанную точку на расстоянии до 800 ед. от Бегемота, уклонившись от снарядов, и применить Ярость при приземлении. Ярость также даёт точный удар.

Применение любой из двух способностей ставит другую на перезарядку.

<details><summary>Оригинал (EN)</summary>

Empower your next attack within 14 seconds to deal an additional 125 / 200 / 275 / 350% Base Damage.

Staff of the Master: Grants a subability (Enraged Leap) that can be cast to leap to target position at up to 800 Range from Behemoth to disjoint and cast Enrage when landing. Enrage also grants True Strike.

Using any of the two abilities puts the other on cooldown.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 8 сек / 7 сек / 6 сек / 5 сек |
| Время произнесения | 0.7 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Behemoth_Ability2` |

### • — Тяжеловес (Heavyweight)

<img src="../images/abilities/458.webp" alt="Heavyweight" loading="lazy" width="80">

При применении заклинания наносит 40 / 60 / 80 / 100 магического урона ближайшим противникам и оглушает их на 0.6 / 0.9 / 1.2 / 1.5 сек.

<details><summary>Оригинал (EN)</summary>

On spell cast, deals 40 / 60 / 80 / 100 Magic Damage to nearby enemies and stuns them for 0.6 / 0.9 / 1.2 / 1.5 second.

</details>

| Параметр | Значение |
| --- | --- |
| Радиус | 280 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Ударная волна (Shockwave)

<img src="../images/abilities/460.webp" alt="Shockwave" loading="lazy" width="80">

Ударьте по земле изо всех сил, нанеся 200 / 275 / 350 превосходящего магического урона ближайшим противникам. Поражённые противники порождают дополнительную ударную волну, наносящую 30 / 45 / 60 магического урона за каждого вражеского юнита в радиусе действия.

<details><summary>Оригинал (EN)</summary>

Slam the ground with all your might, dealing 200 / 275 / 350 Superior Magic Damage to nearby enemies. Affected enemies spawn an extra shockwave, dealing 30 / 45 / 60 Magic Damage for every enemy unit in range.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 145 / 205 / 265 |
| Перезарядка | 130 сек / 120 сек / 110 сек |
| Время произнесения | 0.7 сек |
| Радиус | 600 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

### • — Яростный прыжок (Enraged Leap*)

<img src="../images/abilities/453.webp" alt="Enraged Leap*" loading="lazy" width="80">

Совершите прыжок в указанную точку, уклонившись от летящих в вас снарядов противников. Ваша следующая атака в течение 14 секунд нанесёт дополнительно 125 / 200 / 275 / 350% базового урона с гарантированным попаданием (True Strike).

<details><summary>Оригинал (EN)</summary>

Leap to target position, disjointing enemy projectiles and empowering your next attack within 14 seconds to deal an additional 125 / 200 / 275 / 350% Base Damage with true strike.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 / 9 / 11 / 13 / 15 / 17 / 19 |
| Максимальный уровень | 10 |

<a id="berzerker"></a>

## Берсерк (Berzerker)

### Q — Цепной шип (Chain Spike)

<img src="../images/abilities/4120.webp" alt="Chain Spike" loading="lazy" width="80">

Бросьте цепь во вражескую цель, нанося 40 / 80 / 120 / 160 физического урона и накладывая постепенно ослабевающее замедление скорости передвижения на 40% и сдерживание на 5 секунд.

Активируйте снова, чтобы нанести ещё 40 / 80 / 120 / 160 физического урона и обездвижить цель на 1 / 1.5 / 2 / 2.5 секунды.

Цепь рвётся на расстоянии 850 или автоматически активируется во второй раз через 5 секунд.

Посох мастера увеличивает длительность цепи до 10 секунд, меняет замедление на постоянные 50% и заставляет вторую активацию добить цель, если её здоровье ниже 20% от макс. здоровья.

<details><summary>Оригинал (EN)</summary>

Throw a chain at target enemy, dealing 40 / 80 / 120 / 160 Physical Damage and applying a Tapering 40% Movement Speed Slow and Restrain for 5 seconds.

Activate again to deal another 40 / 80 / 120 / 160 Physical Damage and immobilize the target for 1 / 1.5 / 2 / 2.5 Seconds.

Chain breaks at 850 distance or automatically activates for a second time after 5 seconds.

Staff of the Master increases chain duration to 10 seconds, changes the slow to a static 50%, and causes the second activation to execute the target if it is below 20% of max health.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 90 / 100 / 110 |
| Перезарядка | 14 сек |
| Время произнесения | 0.2 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Berzerker_Ability1_Enemy` |

### W — Метка смерти (Mark for Death)

<img src="../images/abilities/4126.webp" alt="Mark for Death" loading="lazy" width="80">

Наложите Метку смерти на целевого вражеского героя на 10 секунд, давая вам обзор цели на время действия.

Когда вы обращены к цели или движетесь к ней, вы получаете бонус 15 / 20 / 25 / 30% скорости передвижения и 30 / 40 / 50 / 60 скорости атаки, а также проход сквозь юнитов с остаточным временем 1.5 секунды.

Сбрасывает перезарядку этой способности и Цепного шипа, если цель умирает, пока на ней действует Метка смерти.

<details><summary>Оригинал (EN)</summary>

Apply Marked for Death to target enemy hero for 10 seconds, granting you vision of the target for the duration.

When facing or moving towards the target you gain bonus 15 / 20 / 25 / 30% Movement Speed and 30 / 40 / 50 / 60 Attack Speed as well as Unitwalking with a 1.5 second linger time.

Resets the cooldown of this ability and Chain Spike if the target dies while Mark for Death is active on them.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 55 / 60 / 65 / 70 |
| Перезарядка | 14 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Berzerker_Ability2_Debuff` |

### E — Высасывание силы (Strength Sap)

<img src="../images/abilities/4133.webp" alt="Strength Sap" loading="lazy" width="80">

Активируйте, чтобы красть по одной единице силы и исцелять 10 здоровья каждые 0.5 секунды в течение 1.6 / 2.6 / 3.6 / 4.6 секунды у всех вражеских героев в радиусе 600 ед.

Бафф длится 6 секунд после окончания высасывания.

При активации мгновенно наносит 100 / 150 / 200 / 250 магического урона крипам в радиусе действия.

<details><summary>Оригинал (EN)</summary>

Activate to steal one strength and heal 10 health every 0.5 Seconds for 1.6 / 2.6 / 3.6 / 4.6 Seconds from all enemy heroes in a 600 unit radius.

Buff lasts 6 seconds after sapping is finished.

Instantly deals 100 / 150 / 200 / 250 Magic Damage to creeps within range upon activation.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 15 сек |
| Радиус | 600 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Berzerker_Ability3` |

### R — Бойня (Carnage)

<img src="../images/abilities/4138.webp" alt="Carnage" loading="lazy" width="80">

Активируйте, чтобы получить ненакладывающееся сокращение стана и дебаффов на 40 / 55 / 70%, сопротивление замедлению 100% и бонусный урон, равный 5 / 7 / 9% от вашего макс. здоровья, на 12 секунд.

Можно использовать, находясь под молчанием или станом, чтобы снять эффект контроля.

Вы получаете на 15% больше урона, пока действует этот эффект. Убийство вражеских героев, пока действует Бойня, продлевает длительность Бойни на 5 секунд.

<details><summary>Оригинал (EN)</summary>

Activate to gain unstackable 40 / 55 / 70% Stun and Debuff Reduction, 100% Slow Resistance, and bonus damage equal to 5 / 7 / 9% of your Max Health for 12 seconds.

Can be used while Silenced or Stunned to break the Crowd Control effect.

You take 15% more damage while under this effect. Killing enemy heroes while Carnage is active will extend Carnage's duration by 5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 70 сек / 55 сек / 40 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="blacksmith"></a>

## Кузнец (Blacksmith)

### Q — Огненный шар (Fireball)

<img src="../images/abilities/465.webp" alt="Fireball" loading="lazy" width="80">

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

<img src="../images/abilities/470.webp" alt="Flaming Hammer" loading="lazy" width="80">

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

<img src="../images/abilities/474.webp" alt="Frenzy" loading="lazy" width="80">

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

<img src="../images/abilities/476.webp" alt="Chaotic Flames" loading="lazy" width="80">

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

<a id="blood-hunter"></a>

## Блад Хантер (Blood Hunter)

### Q — Кровавое безумие (Blood Crazy)

<img src="../images/abilities/482.webp" alt="Blood Crazy" loading="lazy" width="80">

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

<img src="../images/abilities/484.webp" alt="Feast" loading="lazy" width="80">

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

<img src="../images/abilities/486.webp" alt="Blood Sense" loading="lazy" width="80">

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

<img src="../images/abilities/490.webp" alt="Hemorrhage" loading="lazy" width="80">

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

<a id="bombardier"></a>

## Бомбардир (Bombardier)

### Q — Липкая бомба (Sticky Bomb)

<img src="../images/abilities/3186.webp" alt="Sticky Bomb" loading="lazy" width="80">

Бросьте Липкую бомбу в указанное место — она прилипает к любому юниту, на которого упадёт. Затем бомбу можно подорвать вручную, нанеся 100 / 180 / 260 / 340 магического урона и стан до 3 сек по области.

Чем дольше вы ждёте подрыва бомбы, тем больше длительность стана. Минимальный стан — 0.2 сек.

<details><summary>Оригинал (EN)</summary>

Throw a Sticky Bomb at target location, attaching to any unit it lands on. The bomb can then be manually detonated to deal 100 / 180 / 260 / 340 Magic Damage and Stun up to 3 seconds in an area.

The longer you wait to detonate the bomb, the higher the stun duration increases. Minimum of a 0.2 second Stun.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 105 / 115 / 125 / 135 |
| Перезарядка | 14 сек |
| Время произнесения | 0.5 сек |
| Радиус | 125 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Бомбардировка (Bombardment)

<img src="../images/abilities/3193.webp" alt="Bombardment" loading="lazy" width="80">

Обрушьте пушечные ядра на указанное место в течение 2 сек, нанося до 100 / 160 / 220 / 280 магического урона и накладывая на вражеских юнитов в области убывающее замедление скорости передвижения на -40 / 50 / 60 / 70%.

Может наносить урон зданиям с коэффициентом 0.5x.

<details><summary>Оригинал (EN)</summary>

Rain down cannonballs over 2 seconds at target location, dealing up to 100 / 160 / 220 / 280 Magic Damage and applying a tapering -40 / 50 / 60 / 70% Movement Speed to enemy units in the area.

Can damage buildings for 0.5x damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 95 / 105 / 115 |
| Перезарядка | 12 сек |
| Время произнесения | 0.8 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Взрывная пыль (Boom Dust)

<img src="../images/abilities/3196.webp" alt="Boom Dust" loading="lazy" width="80">

При нанесении урона врагам на них сбрасываются лишние бомбы, наносящие 20 / 30 / 40 / 50 магического урона в радиусе 250.

На одной цели может срабатывать не более 6 раз каждые 15 сек.

<details><summary>Оригинал (EN)</summary>

Toss excess bombs onto enemies when damaging them, dealing 20 / 30 / 40 / 50 Magic Damage in a 250 radius.

Can only occur 6 times on a single target every 15 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Авиаудар! (Air Strike!)

<img src="../images/abilities/3198.webp" alt="Air Strike!" loading="lazy" width="80">

Вызовите Авиаудар! в указанное место, сбросив 6 бомб, каждая из которых наносит 240 / 300 / 360 магического урона вражеским юнитам по области.

Эффект Посоха: каждая бомба оставляет за собой горящий напалм, наносящий 60 / 90 / 120 магического урона в секунду. Тип урона бомб меняется на урон высшей магии, дальность способности становится глобальной. Каждая бомба даёт обзор вокруг себя.

<details><summary>Оригинал (EN)</summary>

Call in an Air Strike! at target location, dropping 6 bombs that each deal 240 / 300 / 360 Magic Damage to enemy units in an area.

Staff Effect: Causes each bomb to leave burning napalm behind that deals 60 / 90 / 120 Magic Damage per second. Bomb damage type changed to Superior Magic Damage, ability range increased to Global. Each bomb gives vision around itself.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 300 / 400 |
| Перезарядка | 120 сек / 100 сек / 80 сек |
| Время произнесения | 0.6 сек |
| Радиус | 1 100 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Bombardier_Ability4_Napalm` |

<a id="bubbles"></a>

## Баблз (Bubbles)

### Q — Скольжение на панцире (Shell Surf)

<img src="../images/abilities/495.webp" alt="Shell Surf" loading="lazy" width="80">

Бросает ваш панцирь в указанном направлении, нанося 70 / 140 / 210 / 280 магического урона противникам, которых он касается. Примените способность ещё раз, чтобы телепортироваться к панцирю. Он даёт обзор во время полёта и временный обзор после исчезновения.

<details><summary>Оригинал (EN)</summary>

Throw your shell in target direction, dealing 70 / 140 / 210 / 280 Magic Damage to enemies it touches. Use this ability again to teleport to the shell. It gives vision while in flight & temporary vision after it disappears.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 110 / 130 / 150 |
| Перезарядка | 14 сек / 13 сек / 12 сек / 11 сек |
| Время произнесения | 0.6 сек |
| Радиус | 225 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Песнь моря (Song of the Sea)

<img src="../images/abilities/501.webp" alt="Song of the Sea" loading="lazy" width="80">

Извлекает звучную ноту на своей раковине, нанося вражеским юнитам вокруг вас 100 / 160 / 220 / 280 магического урона и накладывая молчание на 1.5 / 2 / 2.5 / 3 сек.

<details><summary>Оригинал (EN)</summary>

Play a resounding note on your conch, dealing 100 / 160 / 220 / 280 Magic Damage and silencing for 1.5 / 2 / 2.5 / 3 seconds to enemy units around you.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 18 сек / 16 сек / 14 сек / 12 сек |
| Время произнесения | 0.6 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Укрытие (Take Cover)

<img src="../images/abilities/503.webp" alt="Take Cover" loading="lazy" width="80">

Прячется в ваш зачарованный панцирь, становясь неуязвимым на 1 / 1.5 / 2 / 2.5 сек. Эта способность является непрерывным произнесением: движение или атака прервут её.

Эту способность можно переключить на автоматическое применение.

<details><summary>Оригинал (EN)</summary>

Retreat into your enchanted shell, becoming invulnerable for 1 / 1.5 / 2 / 2.5 seconds. This ability is channeled: moving or attacking will cancel it.

This ability can be toggled to be autocast.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 20 |
| Перезарядка | 6 сек |
| Время произнесения | 0.5 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Bubbles_Ability3` |

### R — Поле водорослей (Kelp Field)

<img src="../images/abilities/505.webp" alt="Kelp Field" loading="lazy" width="80">

Из земли пробиваются лозы водорослей, цепляясь за вражеских героев, нанося противникам в области 100 / 150 / 200 магического урона и оглушая их на 0.5 сек.

В течение 5 сек противники, отходящие слишком далеко, получают 100 / 150 / 200 магического урона и оглушение на 1.5 / 2.25 / 3 сек.

Посох мастера: сокращает перезарядку до 60 сек. Урон и оглушение за отход дальше 600 ед. от «Поля водорослей» теперь относятся к высшей магии, а урон при разрыве повышается до 200 / 300 / 400.

<details><summary>Оригинал (EN)</summary>

Seaweed vines sproud from the ground latching onto enemy heroes, dealing 100 / 150 / 200 Magic Damage and stunning for 0.5 seconds to enemies in the area.

For 5 seconds, enemies who move too far take 100 / 150 / 200 Magic Damage and are Stunned for 1.5 / 2.25 / 3 seconds.

Staff of the Master: Reduces cooldown to 60 seconds. Damage and Stun from moving more than 600 units from the Kelp Field is now Superior Magic, and the damage when breaking is increased to 200 / 300 / 400.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 150 / 200 |
| Перезарядка | 100 сек / 90 сек / 80 сек |
| Время произнесения | 0.6 сек |
| Радиус | 375 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Bubbles_Ability4` |

<a id="bushwack"></a>

## Бушвэк (Bushwack)

### Q — Парализующий дротик (Crippling Dart)

<img src="../images/abilities/3955.webp" alt="Crippling Dart" loading="lazy" width="80">

Сделайте быстрый выстрел по вражескому юниту, нанося 45 / 75 / 105 / 135 + 100% физического урона и накладывая замедление скорости передвижения на 75% на 1.5 сек.

<details><summary>Оригинал (EN)</summary>

Fire a quick shot at an enemy unit, dealing 45 / 75 / 105 / 135 + 100% Physical Damage and applying a 75% Movement Speed Slow for 1.5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 45 / 50 / 55 / 60 |
| Перезарядка | 13 сек / 11 сек / 9 сек / 7 сек |
| Время произнесения | 0.1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Bushwack_Ability1` |

### W — Шаг в сторону (Side Step)

<img src="../images/abilities/3958.webp" alt="Side Step" loading="lazy" width="80">

Совершите рывок к целевой точке, получая бафф на 3 сек. В течение этого времени, если атакован вражеский юнит, вы получаете обзор на него на 3 сек.

Атаки сокращают перезарядку этой способности на 3 сек.

<details><summary>Оригинал (EN)</summary>

Dash towards target position, granting you a 3 seconds buff. During that duration, if an enemy unit is attacked, get Sight of it for 3 seconds.

Attacks reduce the cooldown of this ability by 3 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 30 |
| Перезарядка | 15 сек / 12 сек / 9 сек / 6 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Bushwack_Ability2_Buff` |

### • — Шипастый дротик (Spiked Dart)

<img src="../images/abilities/3952.webp" alt="Spiked Dart" loading="lazy" width="80">

Даёт вашей следующей атаке критический удар с множителем 1.2 / 1.3 / 1.4 / 1.5x и накладывает 1 / 1 / 2 / 3 (1 / 1 / 2 / 2 для вражеских героев) зарядов периодического урона от дебаффа «Токсин джунглей» на других противников в радиусе 300 от цели.

Использование «Шага в сторону» сбрасывает перезарядку.

<details><summary>Оригинал (EN)</summary>

Grants your next attack a 1.2 / 1.3 / 1.4 / 1.5x Critical Strike and applies 1 / 1 / 2 / 3 (1 / 1 / 2 / 2 for enemy heroes) charges of Jungle Toxin's DoT debuff to other enemies within 300 radius of the target.

Using Side Step resets the cooldown.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 10 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Токсин джунглей (Jungle Toxin)

<img src="../images/abilities/3947.webp" alt="Jungle Toxin" loading="lazy" width="80">

Накладывает «Токсин джунглей» на противников, не являющихся боссами, на 2.5 сек каждый раз, когда вы атакуете или используете «Парализующий дротик». Складывается до 20 раз.

«Токсин джунглей» раскрывает цель, наносит 6 / 10 / 14 физического урона в секунду и крадёт 10 / 15 / 20 скорости атаки за каждый заряд.

Максимальное замедление скорости атаки противников — 50. Максимальный бонус к скорости атаки для вас — 200 / 300 / 400. Бафф к скорости атаки сбрасывается, если поражена другая цель.

Посох мастера: вы больше не теряете бонус к скорости атаки при смене цели атаки. Также даёт обзор на цель.

<details><summary>Оригинал (EN)</summary>

Applies Jungle Toxin to non-boss enemies for 2.5 seconds whenever you attack or use Crippling Dart. Stacks up to 20 times.

Jungle Toxin Reveals the target and deals 6 / 10 / 14 Physical Damage per second, and steals 10 / 15 / 20 Attack Speed per charge.

Max Attack Speed Slow of 50 on enemies. Max bonus Attack Speed bonus of 200 / 300 / 400 on you. Attack speed buff resets if another target is hit.

Staff of the Master: No longer loses bonus Attack Speed when switching attack targets. Also Sights the target.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Bushwack_Ability4_Damage` |

<a id="chronos"></a>

## Хронос (Chronos)

### Q — Прыжок во времени (Time Leap)

<img src="../images/abilities/535.webp" alt="Time Leap" loading="lazy" width="80">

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

<img src="../images/abilities/540.webp" alt="Rewind" loading="lazy" width="80">

Даёт 25% шанс быстро исцелить 50 / 60 / 70 / 80% полученного урона.

<details><summary>Оригинал (EN)</summary>

Grants a 25% chance to quickly Heal 50 / 60 / 70 / 80% of any damage taken.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Проклятие веков (Curse of Ages)

<img src="../images/abilities/541.webp" alt="Curse of Ages" loading="lazy" width="80">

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

<img src="../images/abilities/545.webp" alt="Chronofield" loading="lazy" width="80">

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

<a id="corrupted-disciple"></a>

## Осквернённый ученик (Corrupted Disciple)

### Q — Электрический прилив (Electric Tide)

<img src="../images/abilities/557.webp" alt="Electric Tide" loading="lazy" width="80">

Выпускает электрический прилив, наносящий от 35 / 55 / 75 / 95 до 75 / 115 / 155 / 195 магического урона в области вокруг вас.

Урон тем выше, чем дальше противник от вас, и наносится как при расширении, так и при сжатии прилива. Ненадолго дарует обзор вокруг вас.

<details><summary>Оригинал (EN)</summary>

Unleash an Electric Tide that deals 35 / 55 / 75 / 95 to 75 / 115 / 155 / 195 Magic Damage in an area around you.

Damage is greater the farther the enemy is from you and damage is dealt on both the expansion and contraction of the Tide. Briefly grants vision around you.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 125 |
| Перезарядка | 13 сек |
| Время произнесения | 0.001 сек |
| Радиус | 800 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Осквернённый проводник (Corrupted Conduit)

<img src="../images/abilities/564.webp" alt="Corrupted Conduit" loading="lazy" width="80">

Связывает вас с вражеским героем, похищая его урон от атаки и даруя вам обзор вокруг него. Вытягивает до 65 / 130 / 195 / 260 урона от атаки в течение 10 сек, сохраняя урон ещё 13 сек после окончания вытягивания.

Если цель отдаляется от максимальной дальности применения более чем на 200 ед., вытягивание заканчивается раньше.

<details><summary>Оригинал (EN)</summary>

Link yourself with an enemy hero, stealing their attack damage and granting you vision around them. Drains up to 65 / 130 / 195 / 260 Attack Damage over 10 seconds, maintaining the damage for 13 seconds after the drain ends.

If the target gets more than 200 units away from max Cast Range, the drain ends early.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 35 сек / 30 сек / 25 сек / 20 сек |
| Время произнесения | 0.3 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_CorruptedDisciple_Ability2_Enemy` |

### • — Статический разряд (Static Discharge)

<img src="../images/abilities/571.webp" alt="Static Discharge" loading="lazy" width="80">

Дарует +4 / 8 / 12 / 16% скорости передвижения и поражает разрядом противников, которые применяют по вам заклинания, нанося 40 / 80 / 120 / 160 магического урона и замедляя их на -80% скорости передвижения на 0.6 / 0.9 / 1.2 / 1.5 сек.

<details><summary>Оригинал (EN)</summary>

Grants +4 / 8 / 12 / 16% Movement Speed and zaps enemies who target you with spells for 40 / 80 / 120 / 160 Magic Damage and -80% Movement Speed for 0.6 / 0.9 / 1.2 / 1.5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_CorruptedDisciple_Ability3` |

### R — Перегрузка (Overload)

<img src="../images/abilities/573.webp" alt="Overload" loading="lazy" width="80">

Перегружает вашу броню электричеством на 20 сек, каждые 0.8 / 0.7 / 0.6 сек нанося 37.5 / 50 / 62.5 физического урона и -1 брони цели с наименьшим здоровьем вокруг вас. Всегда отдаёт приоритет противнику, поражённому «Осквернённым проводником».

Посох мастера повышает частоту разрядов до одного раза в 0.7 / 0.6 / 0.5 сек и позволяет перескакивать на 2 дополнительные цели.

<details><summary>Оригинал (EN)</summary>

Overload your armor with electricity for 20 seconds, dealing 37.5 / 50 / 62.5 Physical Damage and -1 Armor every 0.8 / 0.7 / 0.6 seconds to the lowest health target around you. Always prioritizes an enemy affected by Corrupted Conduit.

Staff of the Master increases rate of fire to every 0.7 / 0.6 / 0.5 seconds and allows bouncing to 2 additional targets.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Время произнесения | 1 сек |
| Радиус | 525 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_CorruptedDisciple_Ability4_Enemy` |

<a id="cthulhuphant"></a>

## Ктулхуфант (Cthulhuphant)

### Q — Топот (Trample)

<img src="../images/abilities/3876.webp" alt="Trample" loading="lazy" width="80">

Совершает рывок в указанном направлении, нанося вражеским юнитам 80 / 140 / 200 / 260 магического урона и стан на 1.25 / 1.5 / 1.75 / 2 сек.

Поражённые негероические юниты отбрасываются вперёд, выступая снарядами, которые наносят вражеским героям 12 / 16 / 20 / 24 магического урона и стан на 1.25 / 1.5 / 1.75 / 2 сек.

Посох мастера: сокращает перезарядку на 3 сек.

<details><summary>Оригинал (EN)</summary>

Charge in target direction, dealing 80 / 140 / 200 / 260 Magic Damage and a 1.25 / 1.5 / 1.75 / 2 second Stun to enemy units.

Non-hero units hit will be shot forward, acting as projectiles that deal 12 / 16 / 20 / 24 Magic Damage and a 1.25 / 1.5 / 1.75 / 2 second Stun to enemy heroes.

Staff of the Master: reduces cooldown by 3 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 13 сек |
| Время произнесения | 0.1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Уничтожение (Obliterate)

<img src="../images/abilities/3866.webp" alt="Obliterate" loading="lazy" width="80">

Выпускает залп водяных импульсов перед вами каждую секунду в течение 4 сек.

Урон каждого импульса начинается с 30 / 40 / 50 / 60 магического урона и наносит дополнительно 5 / 10 / 15 / 20 магического урона каждую секунду. Максимальный суммарный магический урон — 200 / 300 / 400 / 500.

Посох мастера сокращает перезарядку на 3 сек.

<details><summary>Оригинал (EN)</summary>

Unleash a salvo of water pulses in front of you every second for 4 seconds.

Damage from each pulse starts at 30 / 40 / 50 / 60 Magic Damage and deals an additional 5 / 10 / 15 / 20 Magic damage every second. Max total Magic Damage of 200 / 300 / 400 / 500.

Staff of the Master reduces cooldown by 3 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 20 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Сводящая с ума месть (Maddening Revenge)

<img src="../images/abilities/3863.webp" alt="Maddening Revenge" loading="lazy" width="80">

Каждый раз, когда вы получаете непериодический физический урон от врага в радиусе, вы наносите атакующему физический урон, равный 20 / 30 / 40 / 50% вашей Силы (2× по негероическим юнитам, у иллюзий сила 0.33×).

Также у атакующих на 0.1 сек после атаки по вам снижается получаемое исцеление на -30 / 40 / 50 / 60%. При получении урона спереди вы получаете 5 / 10 / 15 / 20 регенерации здоровья в секунду на 2 сек.

Посох мастера: увеличивает вашу Силу на 2 на 24 сек каждый раз, когда вы наносите урон вражескому герою способностями Топот, Уничтожение или Грёзы безумия. Эффект складывается, но у каждого заряда свой таймер.

<details><summary>Оригинал (EN)</summary>

Whenever you receive non-DoT Physical Damage from an enemy within radius, you deal Physical Damage to the attacker equal to 20 / 30 / 40 / 50% of your Strength (2x to non-hero units, 0.33x power from illusions).

Attackers also have -30 / 40 / 50 / 60% Healing Received for 0.1 seconds upon attacking you. Gain 5 / 10 / 15 / 20 Health Regeneration per second for 2 seconds upon receiving damage from the front.

Staff of the Master: increases your Strength by 2 for 24 seconds whenever you deal damage to an enemy hero with Trample, Obliterate or Dreams of Madness. This effect stacks, but each stack has a separate timer.

</details>

| Параметр | Значение |
| --- | --- |
| Время произнесения | 0.8 сек |
| Радиус | 2 000 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Сны безумия (Dreams of Madness)

<img src="../images/abilities/3860.webp" alt="Dreams of Madness" loading="lazy" width="80">

Непрерывное произнесение длится до 2 секунд, провоцируя всех противников в радиусе 375 / 425 / 475.

Когда произнесение завершается или прерывается, наносит 120 / 185 / 250 магического урона противникам в радиусе, увеличиваясь на 1% за каждые 0.5% потерянного во время произнесения здоровья, вплоть до 240 / 370 / 500 магического урона. Пока вы произносите, вы получаете на 40 / 45 / 50% меньше урона из всех источников.

<details><summary>Оригинал (EN)</summary>

Channel for up to 2 seconds, taunting all enemies within 375 / 425 / 475 radius.

When the channel finishes or is interrupted, deal 120 / 185 / 250 Magic damage to enemies within radius, increased by 1% per 0.5% of Health lost during the channel, up to 240 / 370 / 500 Magic damage. While channeling, you receive 40 / 45 / 50% less damage from all sources.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 200 / 250 |
| Перезарядка | 120 сек / 110 сек / 100 сек |
| Время произнесения | 0.5 сек |
| Радиус | 375 / 425 / 475 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Cthulhuphant_Ability4` |

<a id="dampeer"></a>

## Дэмпер (Dampeer)

### Q — Устрашение (Terrorize)

<img src="../images/abilities/3779.webp" alt="Terrorize" loading="lazy" width="80">

Вселите ужас в ближайших врагов, нанося 75 / 125 / 175 / 225 магического урона и накладывая страх на 1 сек.

Увеличьте урон на 40, а длительность страха на 0.25 сек. за каждую эссенцию, которой владеет Дэмпер.

<details><summary>Оригинал (EN)</summary>

Instill terror within nearby foes, dealing 75 / 125 / 175 / 225 Magic Damage and applying a 1 second Fear.

Increase the damage by 40 and the fear duration by 0.25 seconds for each Essence Dampeer possesses.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 / 85 / 95 / 105 |
| Перезарядка | 10 сек |
| Время произнесения | 0.8 сек |
| Радиус | 275 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Вампирический полёт (Vampiric Flight)

<img src="../images/abilities/3774.webp" alt="Vampiric Flight" loading="lazy" width="80">

Взлетите к врагу. Каждый раз, проходя сквозь врага, наносите ему 80 / 110 / 140 / 170 магического урона и исцеляетесь на 16 / 22 / 28 / 34.

Увеличивает урон на 30, а исцеление на 10 за каждую имеющуюся у вас эссенцию.

<details><summary>Оригинал (EN)</summary>

Take flight towards an enemy. Every time you pass through an enemy, deal 80 / 110 / 140 / 170 Magic Damage to them and you are healed for 16 / 22 / 28 / 34.

Increases the damage by 30 and heal by 10 for each Essence you possess.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 |
| Перезарядка | 13 сек / 12 сек / 11 сек / 10 сек |
| Время произнесения | 0.2 сек |
| Радиус | 145 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Кровожадность (Bloodthirst)

<img src="../images/abilities/3772.webp" alt="Bloodthirst" loading="lazy" width="80">

Даёт ближайшим союзным юнитам ближнего боя 15 / 20 / 25 / 30% вампиризма. Дальние союзники получают 2.5 / 5 / 7.5 / 10% вампиризма.

Переключите, чтобы действовать только на ближайших союзных героев.

Получите 15 скорости атаки за каждую имеющуюся у вас эссенцию.

<details><summary>Оригинал (EN)</summary>

Grants nearby allied melee units 15 / 20 / 25 / 30% Lifesteal. Ranged allies gain 2.5 / 5 / 7.5 / 10% Lifesteal.

Toggle to affect only nearby allied heroes.

Gain 15 Attack Speed for each Essence you possess.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Dampeer_Ability3_Ally` |

### R — Поглощение (Consume)

<img src="../images/abilities/3769.webp" alt="Consume" loading="lazy" width="80">

Сделайте мощный укус плоти врага, нанося ему 200 / 300 / 400 магического урона, при этом вы исцеляетесь на величину нанесённого урона. Наносит на 30 / 50 / 70 больше урона за каждую имеющуюся у вас эссенцию и мгновенно убивает крипов.

Добавляет эссенцию всякий раз, когда применяется «Поглощение», или 3 эссенции, если оно убивает вражеского героя. Вы можете хранить до 3 эссенций одновременно. После смерти вы теряете 1 эссенцию.

Посох мастера увеличивает предел эссенций с 3 до 6. Если у Дэмпера при смерти больше 3 эссенций, он теряет 2 вместо 1.

<details><summary>Оригинал (EN)</summary>

Take a massive bite of an enemy's flesh, dealing 200 / 300 / 400 Magic Damage to them while you are healed for the damage done. Deals 30 / 50 / 70 more damage for each Essence you possess and kills creeps instantly.

Adds an Essence whenever Consume is used, or 3 Essences if it kills an enemy hero. You may hold up to 3 Essences at a time. Upon death, you lose 1 Essence.

Staff of the Master increases the Essence cap from 3 to 6. If Dampeer has more than 3 Essences on death, he loses 2 instead of 1.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 30 сек |
| Время произнесения | 0.5 сек |
| Заряды | 3 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="deadwood"></a>

## Сухостой (Deadwood)

### Q — Гнилая хватка (Rotten Grasp)

<img src="../images/abilities/3645.webp" alt="Rotten Grasp" loading="lazy" width="80">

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

<img src="../images/abilities/3650.webp" alt="Uproot" loading="lazy" width="80">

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

<img src="../images/abilities/3654.webp" alt="Clearcutting" loading="lazy" width="80">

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

<img src="../images/abilities/3657.webp" alt="Willowmaker" loading="lazy" width="80">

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

<a id="defiler"></a>

## Осквернительница (Defiler)

### Q — Волна смерти (Wave of Death)

<img src="../images/abilities/581.webp" alt="Wave of Death" loading="lazy" width="80">

Выпускает Волну смерти в целевого юнита или точку, нанося противникам в конусе 100 / 175 / 250 / 325 магического урона.

<details><summary>Оригинал (EN)</summary>

Send out a Wave of Death at target unit or location, dealing 100 / 175 / 250 / 325 Magic Damage to enemies in a cone.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 110 / 135 / 160 |
| Перезарядка | 8 сек / 7 сек / 6 сек / 5 сек |
| Время произнесения | 0.8 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Могильное молчание (Grave Silence)

<img src="../images/abilities/583.webp" alt="Grave Silence" loading="lazy" width="80">

Накладывает молчание на вражеских юнитов в целевой области на 1.75 / 2.5 / 3.25 / 4 сек.

<details><summary>Оригинал (EN)</summary>

Silence enemy units in the target area for 1.75 / 2.5 / 3.25 / 4 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 65 |
| Перезарядка | 13 сек |
| Время произнесения | 0.8 сек |
| Радиус | 250 / 300 / 350 / 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Вытягивание души (Siphon Soul)

<img src="../images/abilities/585.webp" alt="Siphon Soul" loading="lazy" width="80">

Цепляется за осколок души противника на срок до 5 сек, каждую секунду нанося магический урон в размере 20 + 1 / 1.5 / 2 / 2.5% макс. здоровья цели и исцеляя вас на 10 + 2 / 3 / 4 / 5% макс. здоровья цели в секунду. Связь душ также снижает скорость передвижения цели на 15 / 30 / 45 / 60 и повышает вашу скорость передвижения на 7 / 14 / 21 / 28%.

Связь душ имеет радиус удержания 800 ед. и разрывается, если цель получает неуязвимость или иммунитет к магии.

<details><summary>Оригинал (EN)</summary>

Latch onto a fragment of an enemy's soul for up to 5 seconds, dealing 20 + 1 / 1.5 / 2 / 2.5% of the target's Max Health Magic Damage per second and healing you for 10 + 2 / 3 / 4 / 5% of the target's Max Health per second. The soul link also reduces the target's Movement Speed by 15 / 30 / 45 / 60 and increases your Movement Speed by 7 / 14 / 21 / 28%.

The soul link has a leash range of 800 units, and it will break if the target gains Invulnerability or Magic Immunity.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 115 / 130 / 145 |
| Перезарядка | 15 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Defiler_Ability1_Enemy` |

### R — Нечестивое изгнание (Unholy Expulsion)

<img src="../images/abilities/588.webp" alt="Unholy Expulsion" loading="lazy" width="80">

Призывает 8 / 15 / 22 неуязвимых духа с 50 урона от атаки на 30 сек, которые атакуют противников вокруг вас, сосредотачиваясь в основном на тех, кого атакуете вы. Когда срок духов истекает, они исцеляют вас.

Посох мастера: призывает 2 / 3 / 4 постоянных великих духа, которые атакуют ближайших противников, нанося 75 урона и немедленно исцеляя вас на 50% нанесённого урона.

<details><summary>Оригинал (EN)</summary>

Spawn 8 / 15 / 22 invulnerable spirits with 50 attack damage for 30 seconds that will attack enemies around you, focusing mainly the enemies that you attack. The spirits will heal you when they expire.

Staff of the Master: Spawns 2 / 3 / 4 Permanent Greater Spirits that attack nearby enemies dealing 75 damage and healing you immediately for 50% damage dealt.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 300 / 400 |
| Перезарядка | 130 сек / 115 сек / 100 сек |
| Радиус | 850 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="demented-shaman"></a>

## Дементед Шаман (Demented Shaman)

### Q — Опутывание (Entangle)

<img src="../images/abilities/603.webp" alt="Entangle" loading="lazy" width="80">

Опутывает противника лозами, накладывая мини-стан и замедление скорости передвижения на 55%, нарастающее до 55 / 70 / 85 / 100% в течение 2 секунд. Затем цель оглушается на 0.3 / 0.6 / 0.9 / 1.2 секунды и получает 80 / 120 / 160 / 200 физического урона в течение 8 секунд.

<details><summary>Оригинал (EN)</summary>

Entangle an enemy in vines, Mini-Stunning them and applying a 55% Movement Speed Slow scaling to 55 / 70 / 85 / 100% Movement Speed Slow over 2 seconds. Afterwards, they are stunned for 0.3 / 0.6 / 0.9 / 1.2 seconds and take 80 / 120 / 160 / 200 Physical Damage over 8 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 90 / 100 / 110 |
| Перезарядка | 15 сек / 13 сек / 11 сек / 9 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_DementedShaman_Ability1_Damage` |

### W — Волна исцеления (Healing Wave)

<img src="../images/abilities/607.webp" alt="Healing Wave" loading="lazy" width="80">

Исцеляет союзника на 80 / 100 / 120 / 140. Исцеление мгновенно переходит к ближайшим 2 / 3 / 4 / 5 союзным целям, нанося вокруг них 80 / 100 / 120 / 140 физического урона.

<details><summary>Оригинал (EN)</summary>

Heal an ally for 80 / 100 / 120 / 140. The heal instantly chains to the nearest 2 / 3 / 4 / 5 friendly targets, dealing 80 / 100 / 120 / 140 Physical Damage around themselves.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 90 / 100 / 110 |
| Перезарядка | 12 сек / 10 сек / 8 сек / 6 сек |
| Время произнесения | 0.8 сек |
| Радиус | 180 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Несокрушимость (Unbreakable)

<img src="../images/abilities/610.webp" alt="Unbreakable" loading="lazy" width="80">

Накладывает «Несокрушимость» на союзника на 5 секунд, даруя ему 20 / 30 / 40 / 50 бонусного урона от атаки. При получении смертельного урона здоровье цели устанавливается на 100 / 180 / 260 / 340 + 3 / 4 / 5 / 6% её макс. здоровья.

Пока способность не на перезарядке, «Несокрушимость» всегда активна на вас, пока вы не получите смертельный урон, срабатывая своими обычными эффектами, но не даруя вам бонусный урон.

<details><summary>Оригинал (EN)</summary>

Apply Unbreakable to an ally for 5 seconds, granting them 20 / 30 / 40 / 50 bonus Attack Damage. When receiving fatal damage, the target has their health set to 100 / 180 / 260 / 340 + 3 / 4 / 5 / 6% of their Max Health.

When off cooldown, Unbreakable is always active on yourself until you take fatal damage, proccing its regular effects, without granting you the bonus damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 50 сек / 40 сек / 30 сек / 20 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_DementedShaman_Ability3` |

### R — Грозовая туча (Storm Cloud)

<img src="../images/abilities/614.webp" alt="Storm Cloud" loading="lazy" width="80">

Создаёт Грозовую тучу в указанной точке, действующую на всех героев в радиусе 575 в течение 10 / 15 / 20 секунд.

Противники теряют по 2 брони в секунду, вплоть до -10 / 15 / 20 брони, а затем восстанавливают эту броню в течение оставшегося времени действия. Союзники получают по 2 брони в секунду, вплоть до 10 / 15 / 20 брони, а затем теряют эту броню в течение оставшегося времени действия.

Посох мастера увеличивает прирост/потерю брони и длительность до 18 / 24 / 30 секунд и увеличивает радиус до 800.

<details><summary>Оригинал (EN)</summary>

Create a Storm Cloud at target location, affecting all heroes for 10 / 15 / 20 seconds in a 575 radius.

Enemies lose 2 Armor per second up to -10 / 15 / 20 Armor, then regain that Armor over the rest of the duration. Allies gain 2 Armor per second up to 10 / 15 / 20 Armor, then lose that Armor over the rest of the duration.

Staff of the Master increases the Armor gain/loss and duration to 18 / 24 / 30 seconds and increases the radius to 800.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 40 сек |
| Время произнесения | 0.8 сек |
| Радиус | 575 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_DementedShaman_Ability4` |

<a id="devourer"></a>

## Пожиратель (Devourer)

### Q — Потрошащий крюк (Guttling Hook)

<img src="../images/abilities/621.webp" alt="Guttling Hook" loading="lazy" width="80">

Запустите свой «Потрошащий крюк» к указанной точке, притягивая к себе первого юнита, за которого он зацепится. Враги получают мини-стан и 135 / 210 / 285 / 360 физического урона.

<details><summary>Оригинал (EN)</summary>

Launch your Guttling Hook towards a target location, pulling the first unit it latches on to you. Enemies are Mini-Stunned and take 135 / 210 / 285 / 360 Physical Damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 15 сек / 14 сек / 13 сек / 12 сек |
| Время произнесения | 0.6 сек |
| Радиус | 70 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Разложение (Decay)

<img src="../images/abilities/626.webp" alt="Decay" loading="lazy" width="80">

Переключаемая.

Позвольте своему телу разлагаться, выпуская ядовитый газ ценой постепенной потери собственного здоровья, нанося 30 / 60 / 90 / 120 магического урона в секунду. Ближайшие враги замедляются на -20% скорости передвижения.

<details><summary>Оригинал (EN)</summary>

Toggleable.

Allow your body to decay to release a poisonous gas at the cost of draining your own health over time, dealing 30 / 60 / 90 / 120 Magic Damage per second. Nearby enemies are slowed by -20% Movement Speed.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Devourer_Ability2_Other` |

### • — Трупная броня (Cadaver Armor)

<img src="../images/abilities/632.webp" alt="Cadaver Armor" loading="lazy" width="80">

Даёт 0 / 2 / 3 / 4 / 5 магической брони.

Постоянно получайте 0 / 1 / 1.25 / 1.5 / 1.75 Силы, когда поблизости умирает вражеский герой.

<details><summary>Оригинал (EN)</summary>

Grants 0 / 2 / 3 / 4 / 5 Magic Armor.

Permanently gain 0 / 1 / 1.25 / 1.5 / 1.75 Strength when a nearby enemy hero dies.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 0 / 1 / 3 / 5 / 7 |
| Максимальный уровень | 5 |

### R — Пожирание (Devour)

<img src="../images/abilities/634.webp" alt="Devour" loading="lazy" width="80">

Пожирайте плоть врага до 3 сек., нанося 75 / 125 / 175 магического урона в секунду, исцеляя вас на эту величину и оглушая его. За каждую секунду произнесения «Пожирания» вы временно получаете увеличенный радиус «Разложения».

Посох мастера: даёт подспособность «Проглатывание», с помощью которой вы можете проглотить врагов целиком, выводя их из строя и заставляя их терять 55 / 95 / 135 здоровья в секунду и исцеляя вас на 55 / 95 / 135 здоровья в секунду, но вы также обездвижены на это время.

<details><summary>Оригинал (EN)</summary>

Feast on an enemy's flesh for up to 3 seconds, dealing 75 / 125 / 175 Magic Damage per second and Healing you for that amount and stunning them. For each second that Devour is channeled, you temporarily gain increased radius on Decay.

Staff of the Master: grants the Gorge subability, which you can use to swallow enemies whole, disabling them and causes them to lose 55 / 95 / 135 Health per second and healing you for 55 / 95 / 135 Health per second, but you are also Restrained for the duration.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 135 / 170 |
| Перезарядка | 30 сек |
| Время произнесения | 0.25 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Devourer_Ability4` |

### • — Проглатывание (Gorge)

<img src="../images/abilities/3553.webp" alt="Gorge" loading="lazy" width="80">

Проглотите врага целиком на 3 сек. Пока враг проглочен таким образом, он не может действовать, теряет 55 / 95 / 135 здоровья в секунду, а вы исцеляетесь на 55 / 95 / 135 здоровья в секунду, но вы также обездвижены на это время. Смерть или телепортация заставят вас выплюнуть врага обратно.

<details><summary>Оригинал (EN)</summary>

Swallow an enemy whole for 3 seconds. While the enemy is swallowed this way, it cannot act, loses 55 / 95 / 135 Health per second and you heal 55 / 95 / 135 Health per second, but you are also Restrained for the duration. Dying or Teleporting causes you to spit the enemy back out.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 / 9 / 11 / 13 / 15 / 17 / 19 |
| Максимальный уровень | 10 |

<a id="doctor-repulsor"></a>

## Доктор Репульсор (Doctor Repulsor)

### Q — Магнитное приспособление (Magnetic Contraption)

<img src="../images/abilities/643.webp" alt="Magnetic Contraption" loading="lazy" width="80">

Создайте приспособление в вашем местоположении с задержкой активации в 1 секунду и длительностью 16 секунд. Когда враг входит в радиус 235 от приспособления, оно взрывается, нанося 105 / 160 / 215 / 270 магического урона в радиусе 260. Даёт 400 чистого обзора вокруг себя.

<details><summary>Оригинал (EN)</summary>

Create a Contraption at your location that has a 1 second activation delay and lasts for 16 seconds. When an enemy gets into a 235 radius of the Contraption, it will explode dealing 105 / 160 / 215 / 270 Magic Damage in a 260 radius. Gives 400 Clearvision around it.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 90 / 95 / 100 |
| Перезарядка | 7 сек / 6 сек / 5 сек / 4 сек |
| Время произнесения | 0.3 сек |
| Радиус | 235 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Противоположные заряды (Opposite Charges)

<img src="../images/abilities/647.webp" alt="Opposite Charges" loading="lazy" width="80">

Намагнитьте вражеское существо, притягивая его к вам и оглушая на 1.2 / 1.5 / 1.8 / 2.1 секунды.

<details><summary>Оригинал (EN)</summary>

Magnetize an enemy unit, pulling them towards you and stunning them for 1.2 / 1.5 / 1.8 / 2.1 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 16 сек / 15 сек / 14 сек / 13 сек |
| Время произнесения | 0.3 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_DoctorRepulsor_Ability2_Self` |

### • — Электрическое неистовство (Electric Frenzy)

<img src="../images/abilities/651.webp" alt="Electric Frenzy" loading="lazy" width="80">

Заряжает вас энергией после применения заклинания, добавляя 40 / 60 / 80 / 100 магического урона к вашей следующей атаке в радиусе 300 и накладывая -80% скорости передвижения и -50 скорости атаки на 0.6 секунды.

Посох мастера увеличивает наносимый урон на 3% от вашей макс. маны.

<details><summary>Оригинал (EN)</summary>

Charges you with energy after casting a spell, adding 40 / 60 / 80 / 100 Magic Damage to your next attack in a 300 radius and apply -80% Movement Speed and -50 Attack Speed for 0.6 seconds.

Staff of the Master increases damage dealt by 3% of your max Mana.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_DoctorRepulsor_Ability3_Slow` |

### R — Нелепая скорость (Ludicrous Speed)

<img src="../images/abilities/654.webp" alt="Ludicrous Speed" loading="lazy" width="80">

Стоимость маны: 11% от макс. маны.

Даёт 2 / 3 / 4 + 0 / 40 / 80% регенерации маны в секунду.

Перемещайтесь к целевой точке со скоростью передвижения 1500 / 2000 / 2500, тратя 10 + 0.9% от его макс. маны за каждые 100 пройденных ед. По остановке вы впадаете в замешательство на 0.8 секунды.

Наносит 10 / 15 / 20 магического урона за каждые 100 пройденных ед.

Посох мастера делает так, что эта способность больше не вызывает замешательство у Доктора Репульсора.

<details><summary>Оригинал (EN)</summary>

Mana cost: 11% of Max Mana.

Grants 2 / 3 / 4 + 0 / 40 / 80% Mana Regeneration per second.

Travel to target location at 1500 / 2000 / 2500 Movement Speed, draining 10 + 0.9% of his Max Mana per 100 units travelled. You become Perplexed for 0.8 seconds upon stopping.

Deals 10 / 15 / 20 Magic Damage for every 100 units traveled.

Staff of the Master causes this ability to no longer Perplex Doctor Repulsor.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 0 сек |
| Время произнесения | 0.8 сек |
| Радиус | 200 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="drunken-master"></a>

## Пьяный мастер (Drunken Master)

### Q — Выпад (Lunge)

<img src="../images/abilities/663.webp" alt="Lunge" loading="lazy" width="80">

Совершите выпад на врага и ударьте его усиленной атакой, нанося 50% вашего урона от атаки + 30 / 50 / 70 / 90 физического урона, а затем кружась вокруг него до 1.5 секунд.

В конце вращения или при повторном применении способности вы нанесёте ещё одну усиленную атаку, оттолкнёте цель на 300 ед. от себя и наложите замедление скорости передвижения на 15 / 20 / 25 / 30% на 2 секунды.

Потребляет 6 зарядов опьянения, чтобы добавить замедление скорости передвижения на 30%.

<details><summary>Оригинал (EN)</summary>

Lunge at an enemy and hit it with an enhanced attack, dealing 50% of your Attack Damage + 30 / 50 / 70 / 90 Physical Damage and then spinning around it for up to 1.5 seconds.

At the end of the spin, or upon using the ability again, you will deal another enhanced attack, push the target 300 units away from you and apply a 15 / 20 / 25 / 30% Movement Speed Slow for 2 seconds.

Consumes 6 Drunk Charges to add 30% Movement Speed Slow.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 |
| Перезарядка | 13 сек / 12 сек / 11 сек / 10 сек |
| Время произнесения | 0.5 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Шатание (Stagger)

<img src="../images/abilities/671.webp" alt="Stagger" loading="lazy" width="80">

Прыгните в указанную точку, нанося 45 / 70 / 95 / 120 физического урона (1.75× по негероическим юнитам) при приземлении и уклоняясь от снарядов.

Добавляет 35 / 50 / 65 / 80 урона от атаки и 15 / 20 / 25 / 30 скорости передвижения на 4 секунды.

Потребляет 4 заряда опьянения, чтобы добавить 50 скорости передвижения.

Применение Выпада сбрасывает перезарядку Шатания.

<details><summary>Оригинал (EN)</summary>

Jump to target location, dealing 45 / 70 / 95 / 120 Physical Damage (1.75x to non-hero units) upon landing and disjointing projectiles.

Adds 35 / 50 / 65 / 80 Attack Damage and 15 / 20 / 25 / 30 Movement Speed for 4 seconds.

Consumes 4 Drunk Charges to add 50 Movement Speed.

Using Lunge resets the cooldown of Stagger.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 |
| Перезарядка | 7 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Выпивка (Drink)

<img src="../images/abilities/675.webp" alt="Drink" loading="lazy" width="80">

Пейте до 2 секунд, чтобы подготовиться к бою, мгновенно получая 3 / 6 / 9 / 12 зарядов опьянения. Кроме того, получайте 8 / 12 / 16 / 20 зарядов опьянения и сокращайте перезарядку Выпада и Шатания на 2 секунды за каждую секунду произнесения. Максимум 18 / 27 / 36 / 45 зарядов опьянения.

Заряды опьянения дают 1% уклонения, 1% сокращения длительности дебаффов и шанс 1% нанести критический удар с уроном 1.3 / 1.4 / 1.5 / 1.6×. Они естественным образом истекают каждые 2 секунды, исцеляя вас на 7 здоровья.

Получайте 10 зарядов опьянения при убийстве вражеского героя или содействии в нём.

<details><summary>Оригинал (EN)</summary>

Drink for up to 2 seconds to prepare yourself for battle, immediately gaining 3 / 6 / 9 / 12 Drunk Charges. In addition, gain 8 / 12 / 16 / 20 Drunk Charges and reduce the cooldown of Lunge and Stagger by 2 seconds per second of channeling. Max of 18 / 27 / 36 / 45 Drunk Charges.

Drunk Charges grant 1% Evasion, 1% Debuff Duration Reduction, and a 1% chance to Critically Strike for 1.3 / 1.4 / 1.5 / 1.6x Damage. They naturally expire every 2 seconds, healing you for 7 Health.

Gain 10 Drunk Charges upon obtaining a Kill/Assist on an enemy hero.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 20 |
| Перезарядка | 20 сек / 16 сек / 12 сек / 8 сек |
| Время произнесения | 0.1 сек |
| Заряды | 18 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Drunkenmaster_Ability2` |

### R — Удар по трём точкам (3 Point Strike)

<img src="../images/abilities/677.webp" alt="3 Point Strike" loading="lazy" width="80">

Создаёт 3 ударные точки на ближайших вражеских героях.

Когда все 3 ударные точки атакованы, наносится удар, который наносит 250 / 375 / 500 физического урона и подбрасывает их в воздух, оглушая на 1 / 1.5 / 2 секунды.

Перезарядка 12 секунд для задетой цели при активации всех ударных точек.

Посох мастера обновляет перезарядки базовых способностей при активации всех ударных точек.

<details><summary>Оригинал (EN)</summary>

Causes 3 strike points to appear on nearby enemy heroes.

When all 3 strike points have been attacked, perform a punch that deals 250 / 375 / 500 Physical Damage and knocks them into the air, stunning them for 1 / 1.5 / 2 seconds.

12 second cooldown for the affected target upon activating all strike points.

Staff of the Master refreshes cooldowns of basic abilities upon activating all strike points.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="electrician"></a>

## Электрик (Electrician)

### Q — Статическая хватка (Static Grip)

<img src="../images/abilities/686.webp" alt="Static Grip" loading="lazy" width="80">

Создайте связь с врагом, чтобы держать его Статической хваткой до 2 / 2.4 / 2.8 / 3.2 секунды, нанося 40 / 50 / 60 / 70 магического урона в секунду и оглушая и обездвиживая его.

Связь разрывается, если цель очищается от эффектов или если расстояние между Электриком и целью превышает 750 ед.

<details><summary>Оригинал (EN)</summary>

Create a link with an enemy to Static Grip them for up to 2 / 2.4 / 2.8 / 3.2 seconds, dealing 40 / 50 / 60 / 70 Magic Damage per second and stunning and rooting them.

The link is broken if the target is dispelled or if the distance between Electrician and the target exceeds 750 units.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 14 сек |
| Время произнесения | 0.3 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Electrician_Ability1` |

### • — Электрический щит (Electric Shield)

<img src="../images/abilities/690.webp" alt="Electric Shield" loading="lazy" width="80">

Создайте щит на 12 секунд, используя до 20% макс. маны (требуется минимум 10 маны), который поглощает 50% входящего урона в объёме до 0.75 / 0.9 / 1.05 / 1.2× от маны, потраченной при применении, и наносит 15 / 30 / 45 / 60 магического урона в секунду ближайшим вражеским юнитам. Можно активировать во время произнесения.

Посох мастера превращает Электрический щит в переключаемый режим. Если мана Электрика достигает 0, эффект ауры урона от Электрического щита остаётся активным.

<details><summary>Оригинал (EN)</summary>

Create a shield for 12 seconds using up to 20% of Max Mana (minimum of 10 Mana required) that absorbs 50% of incoming damage up to 0.75 / 0.9 / 1.05 / 1.2x the Mana used on cast that deals 15 / 30 / 45 / 60 Magic Damage per second to nearby enemy units. Can be activated while channeling.

Staff of the Master changes Electric Shield to a Toggle. If Electrician's Mana reaches 0, the damage aura effect from Electric Shield stays active.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 0.5 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Electrician_Ability2` |

### E — Поглощение энергии (Energy Absorption)

<img src="../images/abilities/694.webp" alt="Energy Absorption" loading="lazy" width="80">

Высвободите энергию вокруг себя, нанося 85 / 150 / 215 / 280 магического урона ближайшим врагам и отнимая 8 / 10 / 12 / 14% их макс. маны, получая при этом 15 / 20 / 25 / 30 маны за каждого задетого врага (×3 за героев) и 25 скорости передвижения на 7 секунд, если вы кого-то задели, плюс 5 скорости передвижения за каждую задетую цель (макс. 40 бонусной скорости передвижения).

<details><summary>Оригинал (EN)</summary>

Discharge energy around you, dealing 85 / 150 / 215 / 280 Magic Damage to nearby enemies and removing 8 / 10 / 12 / 14% of their Max Mana, while gaining 15 / 20 / 25 / 30 Mana per enemy hit (x3 for heroes) and 25 Movement Speed for 7 seconds if you hit something, plus 5 Movement Speed per target hit ( max 40 bonus Movement Speed ).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 / 100 / 125 / 150 |
| Перезарядка | 13 сек |
| Время произнесения | 0.9 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Electrician_Ability3` |

### R — Очищающий разряд (Cleansing Shock)

<img src="../images/abilities/697.webp" alt="Cleansing Shock" loading="lazy" width="80">

Отправьте мощный разряд в юнита: если это противник, он снимает баффы и накладывает постепенно ослабевающее замедление скорости передвижения на 40 / 60 / 80%; если это союзник, он снимает дебаффы и увеличивает его скорость передвижения на 30 / 40 / 50%.

Мгновенно убивает вражеские иллюзии и наносит 700 / 850 / 1000 чистого урона призванным вражеским юнитам. Разряд переходит по цепочке к 0 / 1 / 2 дополнительным ближайшим целям.

Посох мастера: радиус эффекта увеличен до 700. Теперь также создаёт союзную область действия Очищающего разряда при нацеливании на врага (и вражескую область действия Очищающего разряда при нацеливании на союзника).

<details><summary>Оригинал (EN)</summary>

Send a powerful shock towards a unit, removing buffs and applying a tapering 40 / 60 / 80% Movement Speed slow if it's an Enemy, removing debuffs and increasing their Movement Speed by 30 / 40 / 50% if it's an Ally.

Instantly kills enemy illusions and deals 700 / 850 / 1000 True Damage to summoned enemy units. Shock chains to 0 / 1 / 2 additional nearby targets.

Staff of the Master: The effect radius is increased to 700. Now also spawns an ally area instance of Cleansing Shock when targeting an enemy (and an enemy instance of Cleansing Shock when targeting an ally).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 25 / 35 / 45 |
| Перезарядка | 9 сек |
| Время произнесения | 0.8 сек |
| Радиус | 0 / 500 / 500 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Electrician_Ability4_Allies` |

<a id="ellonia"></a>

## Эллония (Ellonia)

### Q — Ледниковый шип (Glacial Spike)

<img src="../images/abilities/702.webp" alt="Glacial Spike" loading="lazy" width="80">

Поражает противников по прямой, нанося 80 / 120 / 160 / 200 магического урона и накладывая 5 Обморожения.

<details><summary>Оригинал (EN)</summary>

Hit enemies in a straight line dealing 80 / 120 / 160 / 200 Magic Damage and applying 5 Frosted.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 70 / 80 / 90 / 100 |
| Перезарядка | 5 сек / 4 сек / 3 сек / 2 сек |
| Время произнесения | 0.2 сек |
| Радиус | 110 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Ellonia_Ability3` |

### W — Ледяное поле (Frigid Field)

<img src="../images/abilities/706.webp" alt="Frigid Field" loading="lazy" width="80">

Покрывает область инеем на 3 сек, нанося 25 / 40 / 55 / 70 магического урона и накладывая 2 Обморожения при применении и каждую секунду в течение 3 сек.

<details><summary>Оригинал (EN)</summary>

Cover an area in frost for 3 seconds, dealing 25 / 40 / 55 / 70 Magic Damage and applying 2 Frosted on cast and every second for 3 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 / 60 / 70 / 80 |
| Перезарядка | 5 сек / 4 сек / 3 сек / 2 сек |
| Время произнесения | 0.2 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Ellonia_Ability3` |

### E — Мгновенная заморозка (Flash Freeze)

<img src="../images/abilities/709.webp" alt="Flash Freeze" loading="lazy" width="80">

Наносит целевому противнику 55 / 80 / 105 / 130 магического урона и накладывает стан на 1 сек. Поглощает все заряды Обморожения и наносит дополнительные 4 / 6 / 8 / 10 магического урона и стан на 0.05 сек за каждое Обморожение.

Макс. длительность стана — 3 сек. Макс. магический урон — 550.

<details><summary>Оригинал (EN)</summary>

Deal 55 / 80 / 105 / 130 Magic Damage and apply a 1 second Stun to target enemy. Consume all stacks of Frosted and deal an additional 4 / 6 / 8 / 10 Magic Damage and 0.05 second Stun per Frosted.

Max Stun duration is 3 seconds. Max Magic Damage of 550.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 70 / 80 / 90 / 100 |
| Перезарядка | 15 сек |
| Время произнесения | 0.25 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Абсолютный ноль (Absolute Zero)

<img src="../images/abilities/712.webp" alt="Absolute Zero" loading="lazy" width="80">

Запускает пульсирующую сферу по прямой, нанося 50 / 100 / 150 высшего магического урона при попадании. Кроме того, она наносит до 350 / 550 / 750 высшего магического урона и 10 / 15 / 20 Обморожения в секунду.

Посох мастера заставляет снаряд вернуться к вам по достижении цели, применяя «Мгновенную заморозку» на обратном пути.

<details><summary>Оригинал (EN)</summary>

Launch a pulsating orb in a straight path, dealing 50 / 100 / 150 Superior Magic Damage on impact. In addition, it deals up to 350 / 550 / 750 Superior Magic Damage and 10 / 15 / 20 Frosted per second.

Staff of the Master makes the projectile return to you upon reaching its destination, applying Flash Freeze on its way back.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 200 / 250 |
| Перезарядка | 100 сек / 80 сек / 60 сек |
| Время произнесения | 0.3 сек |
| Радиус | 400 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Ellonia_Ability3` |

<a id="emerald-warden"></a>

## Изумрудный Страж (Emerald Warden)

### Q — Выстрел молчания (Silencing Shot)

<img src="../images/abilities/3888.webp" alt="Silencing Shot" loading="lazy" width="80">

Выпустите мощную стрелу во врага, нанося 60 + 100 / 120 / 140 / 160% вашего урона от атаки в виде магического урона и накладывая молчание на 1.5 / 2 / 2.5 / 3 секунды.

<details><summary>Оригинал (EN)</summary>

Fire a powerful arrow at an enemy, dealing 60 + 100 / 120 / 140 / 160% of your Attack Damage as Magic Damage and silencing for 1.5 / 2 / 2.5 / 3 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 / 70 / 80 / 90 |
| Перезарядка | 10 сек / 9 сек / 8 сек / 7 сек |
| Время произнесения | 0.7 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Приказ охотника (Hunter's Command)

<img src="../images/abilities/3882.webp" alt="Hunter's Command" loading="lazy" width="80">

Призовите до 2 неуправляемых волков, которые ищут 2 ближайших вражеских героев в радиусе действия, включая тех, кто находится в тумане войны.

Волк сталкивается со своей целью, обнаруживая её, нанося 90 / 155 / 220 / 285 магического урона (0.75x, если цель невидима) и замедляя скорость передвижения на 20% на 4 секунды.

<details><summary>Оригинал (EN)</summary>

Summon up to 2 uncontrollable wolves that seek out the nearest 2 enemy heroes in range, including those in fog.

The wolf will collide with its target, revealing them, dealing 90 / 155 / 220 / 285 Magic Damage (0.75x if target is not visible) and slowing by 20% Movement Speed for 4 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 95 / 110 / 125 |
| Перезарядка | 16 сек |
| Время произнесения | 1 сек |
| Радиус | 2 000 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Разрастание (Overgrowth)

<img src="../images/abilities/3900.webp" alt="Overgrowth" loading="lazy" width="80">

Вырастите невидимый корень в указанной точке. Если противник пройдёт по нему, корень вызывает разрастание, обездвиживая ближайших противников и нанося 60 / 70 / 80 / 90 магического урона в секунду (1.5x против юнитов, не являющихся героями) в течение 1.5 / 2 / 2.5 / 3 секунд.

Разрастание сохраняется 5 минут, и его можно уничтожить, атаковав корень 2 раза. Максимум 2 / 3 / 4 / 5 разрастаний.

<details><summary>Оригинал (EN)</summary>

Grow an invisible root at target location. If an enemy walks over it, the root causes an overgrowth, immobilizing nearby enemies and dealing 60 / 70 / 80 / 90 Magic Damage per second (1.5x against non-hero units) for 1.5 / 2 / 2.5 / 3 seconds.

The overgrowth lasts for 5 minutes and may be destroyed by attacking the root 2 times. Maximum of 2 / 3 / 4 / 5 Overgrowths.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 / 70 / 80 / 90 |
| Перезарядка | 10 сек |
| Время произнесения | 1 сек |
| Радиус | 175 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Призыв Гавейна (Summon Gawain)

<img src="../images/abilities/3905.webp" alt="Summon Gawain" loading="lazy" width="80">

Призовите своего фамильяра Гавейна. Он неуправляем, даёт обзор 600 ед. и изучает новые способности каждый раз, когда его уровень повышается.

Уровень 1: Ныряющий удар: Гавейн наносит 100 / 200 / 300 физического урона ближайшему вражескому герою.

Уровень 2: Прикосновение леса: когда ваше здоровье ниже 40%, Гавейн исцеляет вас на 200 здоровья и дарует 40 к скорости атаки и скорости передвижения на 5 секунд.

Уровень 3: Изумрудная буря: Гавейн произносит бурю, которая наносит урон 2 или более героям в течение до 4 секунд. Буря наносит 50 магического урона в секунду и замедляет скорость передвижения на 30%.

Посох мастера (Staff of the Master) позволяет вам призвать ещё одного Гавейна на союзного героя, а также усиливает способности Гавейна: 1 — добавляет стан на 0.3 секунды. 2 — также исцеляет ближайших союзников. 3 — также обнаруживает противников на 8 секунд.

<details><summary>Оригинал (EN)</summary>

Summon your familiar Gawain. It is uncontrollable, grants 600 Clearvision and learns new abilities each time he is leveled.

Level 1: Diving Strike: Gawain deals 100 / 200 / 300 Physical Damage to a nearby enemy hero

Level 2: Forest's Touch: When you are below 40% Health, Gawain heals you for 200 Health and grants 40 Attack Speed and Movement Speed for 5 seconds

Level 3: Emerald Storm: Gawain channels a storm that damages 2 or more heroes for up to 4 seconds. The storm deals 50 Magic Damage per second and slows Movement Speed by 30%

Staff of the Master allows you to summon another Gawain on an ally hero, and also buffs Gawain's abilities: 1- Adds a 0.3 second stun. 2- Also heals nearby allies. 3- Also reveals enemies for 8 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 0 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="empath"></a>

## Эмпат (Empath)

### Q — Связь сущности (Essence Link)

<img src="../images/abilities/724.webp" alt="Essence Link" loading="lazy" width="80">

Привязывает юнит на 5 секунд. Если это вражеский юнит, наносит 100 / 150 / 200 / 250 чистого урона и исцеляет вас на 100 / 150 / 190 / 230. Если это союзный юнит, исцеляет его до 100 / 150 / 200 / 250, нанося вам до 50 / 75 / 100 / 125 несмертельного чистого урона.

Если активна способность «Как единое целое», она вместо этого исцеляет вашего носителя.

Если вражеская цель удаляется от максимальной дальности применения более чем на 200 ед., связь разрывается, накладывая на цель стан на 1.4 / 1.7 / 2 / 2.3 секунды. Связь с союзной целью в этом случае просто истекает.

<details><summary>Оригинал (EN)</summary>

Tether a unit for 5 seconds. If it's an enemy unit, deal 100 / 150 / 200 / 250 True Damage and heals you for 100 / 150 / 190 / 230. If it's an ally unit, heal it by up to 100 / 150 / 200 / 250 while dealing up to 50 / 75 / 100 / 125 Nonlethal True Damage to yourself.

If As One is active, it will heal your host instead.

If an enemy target gets more than 200 units away from max Cast Range, the tether breaks, applying a 1.4 / 1.7 / 2 / 2.3 second Stun to the target. An ally target's tether simply expires if broken this way.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 120 / 130 / 140 / 150 |
| Перезарядка | 12 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Empath_Ability1_Enemy` |

### W — Иллюзорная завеса (Illusory Veil)

<img src="../images/abilities/727.webp" alt="Illusory Veil" loading="lazy" width="80">

Создаёт стену на 3 / 3.4 / 3.8 / 4.2 секунды, которая блокирует передвижение противников. Противники, оказавшиеся рядом со стеной, получают 30 / 40 / 50 / 60 магического урона в секунду.

<details><summary>Оригинал (EN)</summary>

Create a wall for 3 / 3.4 / 3.8 / 4.2 seconds that blocks enemy movement. Enemies who come near the wall take 30 / 40 / 50 / 60 Magic Damage per second.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 16 сек / 14 сек / 12 сек / 10 сек |
| Время произнесения | 0.5 сек |
| Радиус | 325 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Синергия (Synergy)

<img src="../images/abilities/732.webp" alt="Synergy" loading="lazy" width="80">

Дарует всем союзным героям глобальную ауру регенерации здоровья. Аура исцеляет на 1 / 2 / 3 / 4 здоровья в секунду плюс дополнительно на 0.1 / 0.2 / 0.3 / 0.4% макс. здоровья в секунду.

<details><summary>Оригинал (EN)</summary>

Provides a global health regeneration aura to all allied heroes. The aura heals for 1 / 2 / 3 / 4 Health per second plus an additional 0.1 / 0.2 / 0.3 / 0.4% of Max Health per second.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Как единое целое (As One)

<img src="../images/abilities/734.webp" alt="As One" loading="lazy" width="80">

Становитесь единым целым с союзным героем, проникая в него на срок до 30 секунд. Находясь внутри, вы неуязвимы и получаете 1 / 2 / 3 регенерации маны, а ваш носитель получает 30 / 45 / 60 скорости атаки и 35 / 55 / 75 урона от атаки.

На время действия дарует дополнительное умение, позволяющее на 2 секунды применить к вашему носителю всплеск затухающего бонуса в 200 к скорости передвижения.

Посох мастера снижает время перезарядки до 30 секунд и, пока способность активна, дарует вашему носителю эффекты Посоха мастера.

<details><summary>Оригинал (EN)</summary>

Become One with an allied hero, going inside them for up to 30 seconds. While inside, you are invulnerable and gain 1 / 2 / 3 Mana Regeneration while your host receives 30 / 45 / 60 Attack Speed and 35 / 55 / 75 Attack Damage.

For the duration, grants an additional skill that allows you to apply a burst of a tapering 200 movement speed bonus to your host for 2 seconds.

Staff of the Master decreases cooldown time to 30 seconds and grants your host Staff of the Master's effects while active.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 200 / 250 |
| Перезарядка | 100 сек / 80 сек / 60 сек |
| Время произнесения | 0.5 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="engineer"></a>

## Инженер (Engineer)

### Q — Бочка (The Keg)

<img src="../images/abilities/3556.webp" alt="The Keg" loading="lazy" width="80">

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

<img src="../images/abilities/3559.webp" alt="Steam Turret" loading="lazy" width="80">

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

<img src="../images/abilities/3571.webp" alt="Overdrive" loading="lazy" width="80">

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

<img src="../images/abilities/3574.webp" alt="Energy Field" loading="lazy" width="80">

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

<a id="fayde"></a>

## Фейд (Fayde)

### Q — Жатва (Cull)

<img src="../images/abilities/744.webp" alt="Cull" loading="lazy" width="80">

Взмахните косой вокруг себя, нанося 100 / 160 / 220 / 280 магического урона, открывая обзор и обнаруживая ближайших противников, высасывая 7 / 14 / 21 / 28% их макс. маны. Восстановите половину всей высосанной маны.

<details><summary>Оригинал (EN)</summary>

Swing your scythe around you, dealing 100 / 160 / 220 / 280 Magic Damage, sighting and revealing nearby enemies while draining 7 / 14 / 21 / 28% of their Max Mana. Restore half the total mana drained.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 10 сек |
| Время произнесения | 0.6 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Горящие тени (Burning Shadows)

<img src="../images/abilities/746.webp" alt="Burning Shadows" loading="lazy" width="80">

Призовите волну тьмы в указанном направлении, открывая обзор, обнаруживая и оглушая противников в этой области на 1.6 / 1.9 / 2.2 / 2.5 секунды. Создайте зеркальные образы поражённых вражеских героев, которые наносят в сумме 70 / 140 / 210 / 280 магического урона своим хозяевам.

<details><summary>Оригинал (EN)</summary>

Summon a wave of darkness in target direction, sighting, revealing and stunning enemies in the area for 1.6 / 1.9 / 2.2 / 2.5 seconds. Create mirror images of affected enemy heroes that deal a total of 70 / 140 / 210 / 280 Magic Damage to their owners.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 100 / 115 / 130 |
| Перезарядка | 14 сек |
| Время произнесения | 1 сек |
| Радиус | 150 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Шаг тени (Shadow Walk)

<img src="../images/abilities/752.webp" alt="Shadow Walk" loading="lazy" width="80">

Окутайте себя тьмой, уклоняясь при применении и получая иммунитет к одиночным целям и проход сквозь юнитов на 2.5 секунды, а также оставляя след из теней, который накладывает замедление скорости передвижения на 8 / 12 / 16 / 20% на противников на пути.

<details><summary>Оригинал (EN)</summary>

Shroud yourself in darkness, disjointing on use and gaining Single Target Immunity and unitwalking for 2.5 seconds, while also leaving a trail of shadows that apply 8 / 12 / 16 / 20% Movement Speed Slow to enemies in the path.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 22 сек / 19 сек / 16 сек / 13 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Отражение (Reflection)

<img src="../images/abilities/757.webp" alt="Reflection" loading="lazy" width="80">

Станьте едины с тенями, получая невидимость на 22 / 40 / 55 секунд. Пока вы невидимы, вы получаете проход сквозь деревья, проход сквозь юнитов, 15% к скорости передвижения и обзор 800 / 1000 / 1200 ед.

Ваша первая атака после выхода из невидимости наносит магический урон, равный 150 / 200 / 250 + 10 / 15 / 20% текущего здоровья цели в течение 2 секунд, и снижает получаемое целью исцеление и регенерацию здоровья на 20 / 40 / 60% на 4 секунды.

Эффект Посоха мастера (Staff of the Master): первые эффекты атаки Отражения сохраняются в течение 5 секунд, если Отражение прервано применением способности или предмета. После применения Отражения способность становится Теневым танцем с 3 зарядами, позволяя вам телепортироваться к противникам и накладывать на себя «Шаг тени» на 1 секунду. Также накладывает 0.6x исходного эффекта периодического урона на цель, который не суммируется ни сам с собой, ни с исходным периодическим уроном.

<details><summary>Оригинал (EN)</summary>

Become one with the shadows, gaining Invisibility for 22 / 40 / 55 seconds. While invisible, you gain Treewalking, Unitwalking, 15% Movement Speed and 800 / 1000 / 1200 Clearvision.

Your first attack out of Invisibility inflicts Magic Damage equal to 150 / 200 / 250 + 10 / 15 / 20% of target's Current Health over 2 seconds and reduces the target's Healing Received and Health Regeneration by 20 / 40 / 60% for 4 seconds.

Staff of the Master effect: Reflection's first on-attack effects is preserved for 5 seconds if Reflection is interrupted by using an ability or an item. After using Reflection, the ability becomes Umbral Dance with 3 charges, allowing you to teleport to enemies and apply Shadow Walk to yourself for 1 second. Also applies 0.6x of the original DoT effect to the target that does not stack with itself nor with the original DoT.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 175 / 200 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Заряды | 3 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Fayde_Ability4_Stealth` |

<a id="flint-beastwood"></a>

## Флинт Биствуд (Flint Beastwood)

### Q — Взрывная ракета (Explosive Flare)

<img src="../images/abilities/767.webp" alt="Explosive Flare" loading="lazy" width="80">

Зарядите взрывную ракету в указанную точку, нанося 25 / 50 / 75 / 100 магического урона и дополнительно 50 / 100 / 150 / 200 магического урона в течение 2 сек. поражённым врагам.

Первоначальный урон действует на здания. Замедляет скорость передвижения на 15 / 20 / 25 / 30%. Даёт обзор в области на 4 сек.

<details><summary>Оригинал (EN)</summary>

Load an Explosive Flare at target location, dealing 25 / 50 / 75 / 100 Magic Damage and an additional 50 / 100 / 150 / 200 Magic Damage over 2 seconds to enemies hit.

Initial damage affects buildings. Slows Movement Speed by 15 / 20 / 25 / 30%. Grants vision in the area for 4 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 105 / 110 / 115 / 120 |
| Перезарядка | 13 сек / 12 сек / 11 сек / 10 сек |
| Время произнесения | 0.8 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_FlintBeastwood_Ability1` |

### • — Экспансивные пули (Hollowpoint Shells)

<img src="../images/abilities/773.webp" alt="Hollowpoint Shells" loading="lazy" width="80">

Даёт атакам 40% шанс нанести вражеским юнитам дополнительно 16 / 34 / 52 / 70 физического урона и стан на 0.05 / 0.1 / 0.15 / 0.2 сек.

Иллюзии не могут вызывать срабатывание стана.

<details><summary>Оригинал (EN)</summary>

Grants attacks a 40% chance to apply an additional 16 / 34 / 52 / 70 Physical Damage and 0.05 / 0.1 / 0.15 / 0.2 second Stun to enemy units.

Illusions cannot proc the Stun.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Мёртвый глаз (Dead Eye)

<img src="../images/abilities/774.webp" alt="Dead Eye" loading="lazy" width="80">

Даёт 75 / 150 / 225 / 300 дальности атаки и обзор.

Даёт союзным юнитам в радиусе 30 / 40 / 50 / 60% шанс получить точный удар при своих атаках.

<details><summary>Оригинал (EN)</summary>

Grants 75 / 150 / 225 / 300 attack range and vision.

Provides allied units within radius a 30 / 40 / 50 / 60% Chance to gain True Strike on their attacks.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Денежный выстрел (Money Shot)

<img src="../images/abilities/778.webp" alt="Money Shot" loading="lazy" width="80">

Выберите врага на расстоянии до 2000 / 2500 / 3000 ед. После произнесения в течение 1.7 сек. произведите мощный выстрел, наносящий 350 / 525 / 700 магического урона и оглушающий на 0.2 сек. Произнесение прерывается, если цель отойдёт дальше 4000 ед.

Посох мастера снижает стоимость маны до 100 / 200 / 300 и выпускает второй «Денежный выстрел» с 35% силы по ближайшему вражескому герою в радиусе 1500 от цели. «Денежный выстрел» больше не имеет дальности отмены, а его перезарядка теперь сбрасывается всякий раз, когда вы убиваете вражеского героя.

<details><summary>Оригинал (EN)</summary>

Target an enemy up to 2000 / 2500 / 3000 units away. After channeling for 1.7 seconds, fire a powerful shot that deals 350 / 525 / 700 Magic Damage and stuns for 0.2 seconds. The channel is cancelled if the target moves more than 4000 units away.

Staff of the Master reduces the Mana Cost to 100 / 200 / 300 and shoots a second Money Shot with 35% power to the nearest enemy hero within 1500 radius of the target. Money Shot no longer has a cancel range, and its cooldown now resets whenever you kill an enemy hero.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 250 / 350 |
| Перезарядка | 20 сек / 18 сек / 16 сек |
| Время произнесения | 1.9 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="flux"></a>

## Флакс (Flux)

### Q — Высвобождение (Release)

<img src="../images/abilities/789.webp" alt="Release" loading="lazy" width="80">

Выпустите заряженную волну, наносящую 75 / 150 / 225 / 300 магического урона ближайшим противникам и накладывающую замедление скорости передвижения на 45% на 4 секунды.

Притяжение: противники также получают на 10% больше урона.

Отталкивание: противники также наносят на 10% меньше урона.

<details><summary>Оригинал (EN)</summary>

Release a charged wave that deals 75 / 150 / 225 / 300 Magic Damage to nearby enemies and inflicts a 45% Movement Speed Slow for 4 seconds.

Pull Polarity: Enemies also take 10% more damage.

Push Polarity: Enemies also deal 10% less damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 100 / 115 / 130 |
| Перезарядка | 11 сек |
| Время произнесения | 0.5 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Магнитный импульс (Magnetic Surge)

<img src="../images/abilities/794.webp" alt="Magnetic Surge" loading="lazy" width="80">

Притяните или оттолкните юнита на 200 / 250 / 300 / 350 ед. и нанесите ваш урон от атаки плюс 30 / 60 / 90 / 120% вашей силы в виде физического урона, если это противник.

Щёлкните правой кнопкой мыши для автоприменения.

<details><summary>Оригинал (EN)</summary>

Pull or push a unit for 200 / 250 / 300 / 350 units and deal your Attack Damage plus 30 / 60 / 90 / 120% of your strength in Physical Damage if it's an enemy.

Right click to auto-cast.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 25 |
| Перезарядка | 10 сек / 8 сек / 6 сек / 4 сек |
| Время произнесения | 0.4 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Смена полярности (Polarity Swap)

<img src="../images/abilities/797.webp" alt="Polarity Swap" loading="lazy" width="80">

Смените свою полярность, чтобы переключаться между притяжением и отталкиванием для всех ваших способностей.

Добавляет 0 / 50 / 100 / 150 / 200 к дальности атаки и 0 / 50 / 100 / 150 / 200 к дальности применения способности «Магнитный импульс».

Режим притяжения — нажмите, чтобы переключиться в режим отталкивания.

<details><summary>Оригинал (EN)</summary>

Change your polarity to swap between pulling and pushing on all of your abilities.

Adds 0 / 50 / 100 / 150 / 200 Attack Range and 0 / 50 / 100 / 150 / 200 Cast Range to Magnetic Surge.

Pulling mode - press to switch to Pushing mode.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1 сек |
| Уровни изучения | 0 / 1 / 3 / 5 / 7 |
| Максимальный уровень | 5 |

### R — Разряд (Discharge)

<img src="../images/abilities/800.webp" alt="Discharge" loading="lazy" width="80">

Выпустите огромный магнитный разряд, притягивающий или отталкивающий вражеских героев на 400 / 600 / 800 ед. и открывающий обзор области вокруг них.

Посох мастера увеличивает радиус до глобального, а дальность притяжения/отталкивания увеличивается до 500 / 700 / 900.

<details><summary>Оригинал (EN)</summary>

Release a huge magnetic discharge, pulling or pushing enemy heroes for 400 / 600 / 800 units and revealing an area around them.

Staff of the Master increases radius to Global, and pull/push distance is increased to 500 / 700 / 900.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 125 |
| Перезарядка | 100 сек / 80 сек / 60 сек |
| Время произнесения | 0.5 сек |
| Радиус | 2 000 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="forsaken-archer"></a>

## Отверженная лучница (Forsaken Archer)

### Q — Калечащий залп (Crippling Volley)

<img src="../images/abilities/808.webp" alt="Crippling Volley" loading="lazy" width="80">

Выпускает залп шипастых стрел в указанную точку, нанося противникам 85 / 150 / 215 / 280 магического урона и обездвиживая их на 1.5 / 1.75 / 2 / 2.25 сек.

<details><summary>Оригинал (EN)</summary>

Fire a Volley of barbed arrows on target location, dealing 85 / 150 / 215 / 280 Magic Damage to enemies and immobilizing them for 1.5 / 1.75 / 2 / 2.25 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 95 / 110 / 125 / 140 |
| Перезарядка | 10 сек |
| Время произнесения | 0.8 сек |
| Радиус | 225 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_ForsakenArcher_Ability1` |

### W — Разделённый огонь (Split Fire)

<img src="../images/abilities/814.webp" alt="Split Fire" loading="lazy" width="80">

Переключаемая.

Дарует 15 / 20 / 25 / 30 скорости атаки.

Пока активна, разделяет вашу атаку на 5 отдельных атак, каждая из которых наносит 15 / 30 / 45 / 60% урона. Основная цель получает полный урон.

<details><summary>Оригинал (EN)</summary>

Toggleable.

Grants 15 / 20 / 25 / 30 Attack Speed.

While active, split your attack into 5 separate attacks with each dealing 15 / 30 / 45 / 60% damage. Main target takes full damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Зов проклятых (Call of the Damned)

<img src="../images/abilities/817.webp" alt="Call of the Damned" loading="lazy" width="80">

Дарует 20% шанс призвать скелета-лучника каждый раз, когда вы или ваши юниты наносят непериодический урон. Лучник атакует один раз, нанося 20 / 30 / 40 / 50% вашего урона от атаки как магический урон.

Эффект также срабатывает при атаке, когда способность не на перезарядке.

Посох мастера сокращает перезарядку до 1 сек. Ваши скелеты-лучники теперь наносят высший магический урон и накладывают дебафф, замедляющий атаку и передвижение на 25% на 2 сек.

<details><summary>Оригинал (EN)</summary>

Grants a 20% chance to spawn a skeleton archer every time you or your units deal non-DoT damage. The archer will attack once dealing 20 / 30 / 40 / 50% of your Attack Damage as Magic Damage.

The effect is also triggered on attack whenever the ability is off cooldown.

Staff of the Master reduces cooldown to 1 second. Your skeleton archers now deal Superior Magic Damage and apply a 2 second 25% attack and movement slow debuff.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 5 сек |
| Заряды | 3 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_ForsakenArcher_Ability3` |

### R — Пронзающие стрелы (Piercing Arrows)

<img src="../images/abilities/825.webp" alt="Piercing Arrows" loading="lazy" width="80">

Создаёт в указанной точке неуязвимый образ, который выпускает 2 стрелы в секунду в течение 4 сек.

Каждая стрела наносит 75 / 125 / 175 магического урона.

<details><summary>Оригинал (EN)</summary>

Create an invulnerable image at target location that shoots 2 arrows a second for 4 seconds.

Each arrow deals 75 / 125 / 175 Magic Damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 200 / 300 |
| Перезарядка | 90 сек / 75 сек / 60 сек |
| Радиус | 175 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="gauntlet"></a>

## Перчатка (Gauntlet)

### Q — Инфернальная нестабильность (Infernal Instability)

<img src="../images/abilities/832.webp" alt="Infernal Instability" loading="lazy" width="80">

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

<img src="../images/abilities/834.webp" alt="Grapple" loading="lazy" width="80">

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

<img src="../images/abilities/843.webp" alt="Enfeeble" loading="lazy" width="80">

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

<img src="../images/abilities/847.webp" alt="Gauntlet Blast" loading="lazy" width="80">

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

<a id="gemini"></a>

## Джемини (Gemini)

### Q — Двойное дыхание (Twin Breath)

<img src="../images/abilities/863.webp" alt="Twin Breath" loading="lazy" width="80">

Извергает конус пламени и льда во врага или в точку, нанося 75 / 130 / 185 / 240 магического урона, 15 / 30 / 45 / 60 магического урона в течение 3 секунд и замедление скорости передвижения на 15 / 20 / 25 / 30% на 3 секунды.

<details><summary>Оригинал (EN)</summary>

Spew out a cone of flame and frost at an enemy or location, dealing 75 / 130 / 185 / 240 Magic Damage, 15 / 30 / 45 / 60 Magic Damage over 3 seconds and a 15 / 20 / 25 / 30% Movement Speed Slow for 3 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 90 / 100 / 110 |
| Перезарядка | 13 сек |
| Время произнесения | 0.7 сек |
| Радиус | 500 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Gemini_Ability1` |

### W — Двойные клыки (Twin Fangs)

<img src="../images/abilities/867.webp" alt="Twin Fangs" loading="lazy" width="80">

Разделяетесь на сущности Огня и Льда и перемещаетесь к указанной точке. Две формы наносят по 50 / 85 / 120 / 155 магического урона противникам, которых касаются, и в конце воссоединяются, оглушая их на 1.25 / 1.5 / 1.75 / 2 секунды.

<details><summary>Оригинал (EN)</summary>

Split into your Fire and Ice essences to travel to target location. The two forms each deal 50 / 85 / 120 / 155 Magic Damage to enemies they touch and recombine at the end, stunning them for 1.25 / 1.5 / 1.75 / 2 second.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 |
| Перезарядка | 13 сек |
| Время произнесения | 0.8 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Сила стихий (Elemental Force)

<img src="../images/abilities/879.webp" alt="Elemental Force" loading="lazy" width="80">

Получаете бонусы в зависимости от ваших характеристик.

18 / 15 / 12 / 9 Силы дают 1 пробивание брони

6 / 5 / 4 / 3 Ловкости дают 1 скорости передвижения

4 / 2 / 1.33 / 1 Интеллекта дают 1 скорости произнесения

Огонь и Лёд получают по 60% этих бонусов.

<details><summary>Оригинал (EN)</summary>

Gain bonuses based on your attributes.

18 / 15 / 12 / 9 Strength grants 1 Armor Penetration

6 / 5 / 4 / 3 Agility grants 1 Movement Speed

4 / 2 / 1.33 / 1 Intelligence grants 1 Cast Speed

Fire and Ice each gain 60% of the bonuses.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Огонь и Лёд (Fire and Ice)

<img src="../images/abilities/883.webp" alt="Fire and Ice" loading="lazy" width="80">

Разделитесь на две свои сущности — Огонь и Лёд. Каждый юнит наследует вашу скорость передвижения, получает 6 / 9 / 12 магической брони, а его характеристики равны 100% от ваших. Процентное соотношение здоровья и маны у них будет таким же, как у вас. Если один из них погибнет, вы тоже умрёте. Огонь и Лёд могут снова слиться в Джемини.

Эффект Посоха мастера: перезарядка сокращается до 20 сек. Также призывает третью элементальную сущность — Свет. У Света есть собственные варианты первой и второй способностей других элементальных сущностей; он может вернуться к Огню и Льду после непрерывного произнесения, а также обладает пассивным эффектом, основанным на разведке. Свет наносит на 67% меньше урона, если находится рядом с Огнём и Льдом.

<details><summary>Оригинал (EN)</summary>

Split into your two essences, Fire and Ice. Each unit inherits your Movement Speed, 6 / 9 / 12 Magic Armor, and have Attributes equal to 100% of yours. Their Health and Mana percentages will equal yours. If either dies, you will perish. Fire and Ice may recombine into Gemini.

Staff of the Master effect: Reduces cooldown to 20 seconds. Also spawns a third elemental entity, Light. Light has its own variants of the first and second abilities of the other elemental entities, can return to Fire & Ice after a channel, and has a scouting-based passive. Light deals 67% less damage if near both Fire and Ice.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 45 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="geomancer"></a>

## Геомант (Geomancer)

### Q — Подкоп (Dig)

<img src="../images/abilities/939.webp" alt="Dig" loading="lazy" width="80">

Устремитесь под землёй в целевом направлении, вырываясь обратно на поверхность через 1250 ед. или при повторной активации.

При выходе на поверхность вы наносите 80 / 140 / 200 / 260 магического урона и оглушаете ближайших противников на 1.4 / 1.6 / 1.8 / 2 сек.

<details><summary>Оригинал (EN)</summary>

Charge in target direction underground, exploding back to the surface after 1250 distance or when activated again.

When surfacing, deal 80 / 140 / 200 / 260 Magic Damage and stun nearby enemies for 1.4 / 1.6 / 1.8 / 2 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 11 сек |
| Время произнесения | 1 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Хватка Земли (Earth's Grasp)

<img src="../images/abilities/943.webp" alt="Earth's Grasp" loading="lazy" width="80">

Запустите волну заземлённой энергии в указанном направлении, нанося 65 / 85 / 105 / 125 магического урона при попадании и накладывая «Хватку Земли» на поражённых юнитов на 2 / 3 / 4 / 5 сек.

«Хватка Земли» наносит 35 / 40 / 45 / 50 магического урона каждую секунду, а также даёт обзор на цель и раскрывает её. Наносимый магический урон снижается на 50%, если цель движется.

<details><summary>Оригинал (EN)</summary>

Launch a wave of grounded energy in a targeted vector, dealing 65 / 85 / 105 / 125 Magic Damage on impact and applying Earth's Grasp to units hit for 2 / 3 / 4 / 5 seconds.

Earth's Grasp deals 35 / 40 / 45 / 50 Magic Damage every second and Sights & Reveals the target. The Magic Damage dealt is reduced by 50% if the target is moving.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 110 / 115 / 120 / 125 |
| Перезарядка | 17 сек / 15 сек / 13 сек / 11 сек |
| Время произнесения | 1 сек |
| Радиус | 150 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Гео-выслеживание (Geo Stalk)

<img src="../images/abilities/947.webp" alt="Geo Stalk" loading="lazy" width="80">

Зарывайтесь в землю на время до 30 сек, становясь невидимыми и получая 5 / 10 / 15 / 20 скорости передвижения, а также способность ощущать противников в радиусе 1200 / 1800 / 2400 / 3000 каждые 2 сек.

Пока вы зарыты, у вас дальность атаки ближнего боя, ваша дальность обзора сильно снижена до 425 ед., и вы раскрываетесь, если в радиусе 400 есть противники. Вы можете вырыться раньше, активировав эту способность повторно.

<details><summary>Оригинал (EN)</summary>

Burrow for up to 30 seconds, becoming invisible and gaining 5 / 10 / 15 / 20 Movement Speed, as well as the ability to sense enemies within 1200 / 1800 / 2400 / 3000 radius every 2 seconds.

While burrowed, you have Melee attack range, have your sight range greatly reduced to 425 units, and are revealed if there are enemies within 400 radius. Can unburrow early by activating this skill again.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 40 |
| Перезарядка | 75 сек |
| Время произнесения | 0.15 сек |
| Радиус | 1 200 / 1 800 / 2 400 / 3 000 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Кристальное поле (Crystal Field)

<img src="../images/abilities/956.webp" alt="Crystal Field" loading="lazy" width="80">

Создайте быстро растущее кристальное поле, которое взрывается через 2.5 сек, нанося 300 / 450 / 600 магического урона и оглушая противников на 2 / 2.5 / 3 сек.

Посох мастера: создаёт дополнительное поле в области, наносящее 100 / 120 / 140 магического урона и накладывающее замедление скорости передвижения на 50% на противников в радиусе 600. Также замедляет скорость передвижения противников на 35%, пока поле растёт.

<details><summary>Оригинал (EN)</summary>

Create a rapidly growing crystal field that explodes after 2.5 seconds, dealing 300 / 450 / 600 Magic Damage and stunning enemies for 2 / 2.5 / 3 seconds.

Staff of the Master: Creates an additional field in the area dealing 100 / 120 / 140 Magic Damage and applying a 50% Movement Speed Slow to enemies in a 600 radius. Also slows enemy Movement Speed by 35% while the field is growing.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 250 / 300 |
| Перезарядка | 100 сек / 90 сек / 80 сек |
| Время произнесения | 1 сек |
| Радиус | 350 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="glacius"></a>

## Глаций (Glacius)

### Q — Взрыв тундры (Tundra Blast)

<img src="../images/abilities/966.webp" alt="Tundra Blast" loading="lazy" width="80">

Поразите врагов взрывом льда в указанной точке, нанеся 110 / 160 / 210 / 260 магического урона в области и наложив затухающее замедление скорости передвижения на 25 / 30 / 35 / 40% и -20 к скорости атаки на 3 / 3.5 / 4 / 4.5 сек.

<details><summary>Оригинал (EN)</summary>

Blast your enemies with an explosion of ice at target location, dealing 110 / 160 / 210 / 260 Magic Damage in the area and applying a Tapering 25 / 30 / 35 / 40% Movement Speed Slow and -20 Attack Speed for 3 / 3.5 / 4 / 4.5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 120 / 140 / 160 |
| Перезарядка | 15 сек / 14 сек / 13 сек / 12 сек |
| Время произнесения | 0.54 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Glacius_Ability1` |

### W — Ледяное заточение (Ice Imprisonment)

<img src="../images/abilities/969.webp" alt="Ice Imprisonment" loading="lazy" width="80">

Заключите противника в лёд, нанося 85 магического урона в секунду, накладывая мини-стан, обездвиживание и разоружение на 1.5 / 2 / 2.5 / 3 сек (10 секунд для юнитов, не являющихся героями).

<details><summary>Оригинал (EN)</summary>

Encase an enemy in ice, dealing 85 Magic Damage per second, Mini-Stunning, Immobilizing and Disarming it for 1.5 / 2 / 2.5 / 3 seconds (10 seconds for non-hero units).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 130 / 140 / 150 / 160 |
| Перезарядка | 10 сек |
| Время произнесения | 0.54 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Glacius_Ability2` |

### • — Леденящее присутствие (Chilling Presence)

<img src="../images/abilities/971.webp" alt="Chilling Presence" loading="lazy" width="80">

Даёт вам 1 к регенерации маны. Даёт союзникам 0.5 / 1 / 1.5 / 2 к регенерации маны и 25 / 50 / 75 / 100 к макс. мане.

<details><summary>Оригинал (EN)</summary>

Grants you 1 Mana Regeneration. Provides allies 0.5 / 1 / 1.5 / 2 Mana Regeneration and 25 / 50 / 75 / 100 Max Mana.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Ледниковый ливень (Glacial Downpour)

<img src="../images/abilities/973.webp" alt="Glacial Downpour" loading="lazy" width="80">

Произносите непрерывно до 6 секунд, осыпая область вокруг себя осколками льда. Каждый осколок льда наносит 75 / 100 / 125 магического урона. На всех противников в области накладываются -25% к скорости передвижения и -25 к скорости атаки.

Посох мастера даёт 50% снижения урона во время произнесения и накладывает «Ледяное заточение» на противников, поражённых 3 осколками льда от этой способности.

<details><summary>Оригинал (EN)</summary>

Channel for up to 6 seconds to shower the area around you with shard of ice. Each shard of ice deals 75 / 100 / 125 Magic Damage. All enemies in the area have -25% Movement Speed and -25 Attack Speed applied to them.

Staff of the Master applies 50% damage reduction during the channel and applies Ice Imprisonment to enemies hit by 3 shards of ice from this ability.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 300 / 400 |
| Перезарядка | 120 сек / 105 сек / 90 сек |
| Радиус | 700 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Glacius_Ability4` |

<a id="gravekeeper"></a>

## Могильщик (Gravekeeper)

### Q — Бросок трупа (Corpse Toss)

<img src="../images/abilities/4211.webp" alt="Corpse Toss" loading="lazy" width="80">

Бросьте труп во врага, нанося 50 / 80 / 110 / 140 магического урона и накладывая стан на 0.9 / 1 / 1.1 / 1.2 секунды.

Можно применить 2 раза подряд. Заряды восстанавливаются каждые 10 секунд.

Оставляет труп у ног цели.

Посох мастера (Staff of the Master): труп отскакивает один раз к ближайшему противнику в радиусе 400 от цели, отдавая приоритет героям, нанося тот же урон и стан, а также оставляя там труп, а время восстановления снижается до 6 секунд.

<details><summary>Оригинал (EN)</summary>

Throw a corpse at an enemy, dealing 50 / 80 / 110 / 140 Magic Damage and applying a 0.9 / 1 / 1.1 / 1.2 second Stun.

May be cast 2 times in succession. Charges refresh every 10 seconds.

Leaves a corpse at target's feet.

Staff of the Master: The corpse bounces once to the closest enemy within 400 range of the target, prioritizing heroes, dealing the same damage and Stun and leaving a corpse there too, and the recharge time is reduced to 6 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 55 / 60 / 65 / 70 |
| Перезарядка | 100 сек |
| Время произнесения | 0.2 сек |
| Заряды | 2 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Взрыв трупов (Corpse Explosion)

<img src="../images/abilities/4213.webp" alt="Corpse Explosion" loading="lazy" width="80">

Выберите область целью, чтобы нанести 70 / 90 / 120 / 170 магического урона и взорвать трупы в этой области.

Каждый труп взрывается, нанося дополнительные 10 / 20 / 30 / 50 магического урона в исходной области.

Одновременно можно взорвать максимум 3 / 4 / 5 / 6 трупов.

<details><summary>Оригинал (EN)</summary>

Target an area to deal 70 / 90 / 120 / 170 Magic Damage and detonate corpses in the area.

Each corpse explodes for an additional 10 / 20 / 30 / 50 Magic Damage in the original area.

Maximum of 3 / 4 / 5 / 6 corpses may be detonated at once.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 15 сек |
| Время произнесения | 0.3 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Оскверняющее касание (Defiling Touch)

<img src="../images/abilities/4214.webp" alt="Defiling Touch" loading="lazy" width="80">

Активируйте, чтобы бросать трупы только в героев.

Пройдя по трупу, вы подбираете его и можете бросить его своей следующей атакой. Эта атака наносит дополнительные 20 / 40 / 60 / 80 физического урона и замедляет цель на 25 / 30 / 35 / 40% на 2 секунды.

Атака оставляет 1 труп у ног цели.

<details><summary>Оригинал (EN)</summary>

Activate to only throw corpses at heroes.

Walking over a corpse picks it up and allows you to throw it as your next attack. This attack deals a bonus 20 / 40 / 60 / 80 Physical Damage and slows the target by 25 / 30 / 35 / 40% for 2 seconds.

Attack leaves 1 corpse at target's feet.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1 сек |
| Заряды | 1 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Зомби-апокалипсис (Zombie Apocalypse)

<img src="../images/abilities/4219.webp" alt="Zombie Apocalypse" loading="lazy" width="80">

Призовите в указанной точке смесь из 10 / 16 / 24 нестабильных и жалких зомби. Нестабильные зомби взрываются, нанося 55 / 70 / 85 магического урона, а жалкие зомби атакуют, нанося 30 / 35 / 40 физического урона за атаку, игнорируя отклонение.

У зомби 350 / 500 / 650 здоровья, и они неуправляемы. Жалкие зомби живут 8 секунд, а нестабильные зомби живут 5 секунд.

Посох мастера (Staff of the Master): появляется случайный зомби всякий раз, когда вы применяете «Бросок трупа», «Взрыв трупов» или «Зомби-апокалипсис».

<details><summary>Оригинал (EN)</summary>

Summon a mix of 10 / 16 / 24 Unstable and Wretched Zombies at target location. Unstable Zombies explode, dealing 55 / 70 / 85 Magic Damage, while Wretched Zombies attack for 30 / 35 / 40 Physical Damage per attack, ignoring Deflection.

Zombies have 350 / 500 / 650 Health and are uncontrollable. Wretched Zombies last 8 seconds and Unstable Zombies last 5 seconds.

Staff of the Master: Spawn a random Zombie whenever you cast Corpse Toss, Corpse Explosion or Zombie Apocalypse.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 300 / 400 |
| Перезарядка | 90 сек / 75 сек / 60 сек |
| Радиус | 600 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="gunblade"></a>

## Ганблейд (Gunblade)

### Q — Калечащие заряды (Crippling Slugs)

<img src="../images/abilities/3105.webp" alt="Crippling Slugs" loading="lazy" width="80">

Выпускает 3 Калечащих заряда конусом в указанном направлении. Поражённые враги получают 90 / 150 / 210 / 270 физического урона, а их скорость передвижения замедляется на 15 / 20 / 25 / 30%.

<details><summary>Оригинал (EN)</summary>

Fire 3 Crippling Slugs in a cone at target direction. Enemies hit take 90 / 150 / 210 / 270 Physical Damage and their Movement Speed is slowed by 15 / 20 / 25 / 30%.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 12 сек |
| Время произнесения | 0.4 сек |
| Радиус | 100 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Демонический щит (Demonic Shield)

<img src="../images/abilities/3110.webp" alt="Demonic Shield" loading="lazy" width="80">

Призывает Демонический щит, поглощающий урон, равный 60 / 100 / 140 / 180 + (0.75 / 1 / 1.25 / 1.5 × Ловкость).

Он действует 8 / 9 / 10 / 11 сек и даёт 20 / 40 / 60 / 80 скорости передвижения, пока активен. Можно активировать, будучи оглушённым или молчащим, когда уровень этого умения равен 4.

<details><summary>Оригинал (EN)</summary>

Invoke a Demonic Shield that absorbs Damage equal to 60 / 100 / 140 / 180 + (0.75 / 1 / 1.25 / 1.5 * Agility).

It lasts 8 / 9 / 10 / 11 seconds and grants 20 / 40 / 60 / 80 Movement Speed while active. Can be activated while Stunned or Silenced when this skill is level 4.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 65 |
| Перезарядка | 18 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Смертельная дистанция (Lethal Range)

<img src="../images/abilities/3112.webp" alt="Lethal Range" loading="lazy" width="80">

Переключение для перехода в режим ближнего боя.

Даёт бонусный урон от атаки до 20 / 30 / 40 / 50% вашего базового урона в зависимости от близости к вражеским героям.

Если вы находитесь в пределах 200 ед. от цели, вместо этого вы получаете +30 / 45 / 60 / 75% бонусного базового урона и Точный удар (половина бонусного урона при атаке крипов), а ваши атаки считаются атаками ближнего боя.

<details><summary>Оригинал (EN)</summary>

Toggle to swap to Melee Mode.

Grants bonus Attack Damage of up to 20 / 30 / 40 / 50% of your Base Damage based on your proximity to enemy heroes.

If you are within 200 units of your target, instead you gain +30 / 45 / 60 / 75% Bonus Base Damage and True Strike ( half Bonus Damage when attacking creeps), and your attacks are treated as Melee Attacks.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 0.2 сек |
| Радиус | 600 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Захватный выстрел (Grappling Shot)

<img src="../images/abilities/3114.webp" alt="Grappling Shot" loading="lazy" width="80">

Совершает захват вражеского героя, прикрепляясь к нему и сковывая его на 4 / 5 / 6 сек, нанося 150 / 250 / 350 физического урона и накладывая на него стан на 1 сек и дебафф брони -3 / 5 / 7 на 8 сек. Захваченная цель наносит вам на 25% меньше урона.

Вы можете повторно активировать это умение, чтобы снять захват.

Посох мастера: накладывает страх на всех врагов в радиусе 650 на 1.5 сек при достижении цели и применяет ко всем им тот же дебафф, что и к основной цели. Они также наносят вам на 25% меньше урона.

<details><summary>Оригинал (EN)</summary>

Grapple to an enemy hero, Attaching Yourself and Restraining them for 4 / 5 / 6 seconds, dealing 150 / 250 / 350 Physical Damage and applying a 1 Second Stun and a -3 / 5 / 7 Armor debuff to them for 8 seconds. Grappled target deals 25% less damage to you.

You may activate this skill again to remove the grapple.

Staff of the Master: Fears all enemies in a 650 radius for 1.5 seconds when reaching the target and applies the same debuff of the main target to all of them. They also deal 25% less damage to you.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 125 / 150 |
| Перезарядка | 80 сек / 60 сек / 40 сек |
| Время произнесения | 0.6 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="hammerstorm"></a>

## Молотовая буря (Hammerstorm)

### Q — Бросок молота (Hammer Throw)

<img src="../images/abilities/1011.webp" alt="Hammer Throw" loading="lazy" width="80">

Бросает ваш могучий молот во врага, нанося toolvalue1 магического урона и оглушая на toolvalue2 секунды в области вокруг него.

Посох мастера (Staff of the Master) увеличивает дальность до 900, повышает скорость снаряда и позволяет вам снова активировать эту способность в течение следующих 3 секунд, чтобы телепортироваться к лежащему на земле молоту, нанося ваш урон от атаки в этой области.

<details><summary>Оригинал (EN)</summary>

Throw your mighty hammer at an enemy, dealing toolvalue1 Magic Damage and stunning for toolvalue2 seconds in an area around it.

Staff of the Master increases range to 900, increases projectile speed, and lets you activate this skill again within the next 3 seconds to teleport to the hammer on the ground, dealing your Attack Damage in the area.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 105 / 110 / 115 / 120 |
| Перезарядка | 15 сек / 14 сек / 13 сек / 12 сек |
| Время произнесения | 0.8 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Воодушевление (Galvanize)

<img src="../images/abilities/1017.webp" alt="Galvanize" loading="lazy" width="80">

Даёт toolvalue1 брони.

Воодушевляет ближайших союзников мощным боевым кличем, давая 15% скорости передвижения и toolvalue2 брони на 5 секунд.

<details><summary>Оригинал (EN)</summary>

Grants toolvalue1 Armor.

Rally nearby allies with a powerful battle cry, providing 15% Movement Speed and toolvalue2 Armor for 5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 25 |
| Перезарядка | 18 сек / 16 сек / 14 сек / 12 сек |
| Время произнесения | 0.001 сек |
| Радиус | 600 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Hammerstorm_Ability2` |

### • — Могучий замах (Mighty Swing)

<img src="../images/abilities/1021.webp" alt="Mighty Swing" loading="lazy" width="80">

Наделяет ваши атаки разбросом урона в toolvalue1%. Эту способность можно включать и выключать.

<details><summary>Оригинал (EN)</summary>

Empower your attacks with toolvalue1% Splash. Can toggle this ability on and off.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1 сек |
| Радиус | 450 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Грубая сила (Brute Strength)

<img src="../images/abilities/1022.webp" alt="Brute Strength" loading="lazy" width="80">

Высвобождает дикую ярость внутри вас, добавляя toolvalue1% базового урона к вашим атакам на 30 секунд.

Посох мастера (Staff of the Master): после активации теперь излучает ауру, которая увеличивает базовый урон других союзных героев в радиусе 900 на toolvalue2%.

<details><summary>Оригинал (EN)</summary>

Unleash the savage fury inside you, adding toolvalue1% Base Damage to your attacks for 30 seconds.

Staff of the Master: After activation, now emits an aura that increases the Base Damage of other ally heroes within 900 radius by toolvalue2%.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 150 / 200 |
| Перезарядка | 80 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Hammerstorm_Ability4` |

<a id="hellbringer"></a>

## Хеллбрингер (Hellbringer)

### Q — Удар демона (Demon Strike)

<img src="../images/abilities/1027.webp" alt="Demon Strike" loading="lazy" width="80">

Призывает демона по выбранному вектору, который через небольшую задержку наносит 80 / 120 / 120 / 160 магического урона и накладывает на противников страх на 1 секунду.

Заряды восстанавливаются каждые 15 секунд. Максимум 1 / 1 / 2 / 2 зарядов.

<details><summary>Оригинал (EN)</summary>

Summon a demon in a targeted vector that will deal 80 / 120 / 120 / 160 Magic Damage and apply a 1 second Fear to enemies after a short delay.

Charges refresh every 15 seconds. Max of 1 / 1 / 2 / 2 charges.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 1 сек |
| Время произнесения | 0.75 сек |
| Радиус | 600 |
| Заряды | 1 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Hellbringer_Ability1` |

### W — Демоническая волна (Demonic Wave)

<img src="../images/abilities/1034.webp" alt="Demonic Wave" loading="lazy" width="80">

Посылает волну, несущую болезнь, которая наносит 150 / 210 / 280 / 360 магического урона в течение 5 / 6 / 7 / 8 секунд.

<details><summary>Оригинал (EN)</summary>

Send a disease ridden wave that deals 150 / 210 / 280 / 360 Magic Damage over 5 / 6 / 7 / 8 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 120 / 140 / 160 |
| Перезарядка | 15 сек |
| Время произнесения | 0.75 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Hellbringer_Ability2` |

### E — Зловещее присутствие (Evil Presence)

<img src="../images/abilities/1037.webp" alt="Evil Presence" loading="lazy" width="80">

Отправляет вашего прислужника выполнить вашу волю в указанной точке, накладывая на противников в радиусе замедление скорости передвижения на 25% на 5 секунд. Поражённые противники также получают -1 / 2 / 3 / 4 магической брони и исцеляют Хеллбрингера на 15 / 20 / 25 / 30% получаемого ими урона в течение 5 / 6 / 7 / 8 секунд.

Демон пассивно исцеляет Хеллбрингера на 4 / 8 / 12 / 16% всего нанесённого урона, пока он жив.

<details><summary>Оригинал (EN)</summary>

Send your minion to do your bidding at target location, applying a 25% Movement Speed Slow for 5 seconds to enemies within radius. Affected enemies also receive -1 / 2 / 3 / 4 Magic Armor and heal Hellbringer for 15 / 20 / 25 / 30% of Damage they receive for 5 / 6 / 7 / 8 seconds.

The demon passively heals Hellbringer for 4 / 8 / 12 / 16% of all damage dealt while it is alive.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 65 / 80 / 95 / 110 |
| Перезарядка | 11 сек |
| Время произнесения | 0.75 сек |
| Радиус | 325 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Hellbringer_Ability3` |

### R — Призыв Мальфаса (Summon Malphas)

<img src="../images/abilities/1048.webp" alt="Summon Malphas" loading="lazy" width="80">

Призывает большого демона в указанной точке, нанося 100 магического урона и ещё 50 / 100 / 150 магического урона в течение 3 секунд и накладывая стан на 1 секунду на всех противников в области.

Мальфас наносит 20 / 40 / 60 улучшенного магического урона в секунду противникам в радиусе 225 вокруг себя, имеет 20 / 40 / 60 бонусной скорости атаки и наносит на 25% больше урона по строениям.

Посох мастера: через 0.25 секунды после первого применения в точке назначения происходит второе применение этой способности, призывающее второго Мальфаса. Снижает макс. здоровье и урон от атаки Мальфаса на 25%.

<details><summary>Оригинал (EN)</summary>

Summon a large demon at target location, dealing 100 Magic Damage and another 50 / 100 / 150 Magic Damage over 3 seconds and applying a 1 second Stun to all enemies in the area.

Malphas deals 20 / 40 / 60 Superior Magic Damage per second to enemies in a 225 radius around him, has 20 / 40 / 60 bonus Attack Speed and deals 25% more damage to buildings.

Staff of the Master: A second instance of this ability occurs at the target destination 0.25 seconds after the initial spellcast, spawning a second Malphas. Reduces Malphas Max Health and Attack Damage by 25%.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 300 / 400 |
| Перезарядка | 160 сек / 140 сек / 120 сек |
| Время произнесения | 0.75 сек |
| Радиус | 600 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Hellbringer_Ability4` |

<a id="jeraziah"></a>

## Джеразия (Jeraziah)

### Q — Внутренний свет (Inner Light)

<img src="../images/abilities/1062.webp" alt="Inner Light" loading="lazy" width="80">

Высвобождает внутренний свет союзника, исцеляя его на 90 / 180 / 270 / 360 здоровья и нанося ближайшим противникам 90 / 180 / 270 / 360 магического урона.

<details><summary>Оригинал (EN)</summary>

Unleash an Ally's inner light, healing them for 90 / 180 / 270 / 360 Health and damaging nearby enemies for 90 / 180 / 270 / 360 Magic Damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 / 95 / 115 / 135 |
| Перезарядка | 12 сек |
| Время произнесения | 0.7 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Защитный оберег (Protective Charm)

<img src="../images/abilities/1064.webp" alt="Protective Charm" loading="lazy" width="80">

Испускает ауру, замедляющую скорость передвижения противников вокруг вас на 6 / 12 / 18 / 24%.

Благословляет союзника защитным оберегом, снимающим дебаффы и дарующим иммунитет к магии на 6 сек, и передаёт ему ауру замедления скорости передвижения на время действия.

<details><summary>Оригинал (EN)</summary>

Emit an aura of 6 / 12 / 18 / 24% Movement Speed Slow to enemies around you.

Bless an Ally with a protective charm to remove Debuffs and grant Magic Immunity for 6 seconds and transfer the Movement Speed Slow aura to them for the duration.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 / 70 / 80 / 90 |
| Перезарядка | 24 сек |
| Время произнесения | 0.7 сек |
| Радиус | 350 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Jeraziah_Ability2` |

### • — Праведный удар (Righteous Strike)

<img src="../images/abilities/1068.webp" alt="Righteous Strike" loading="lazy" width="80">

Усиливает вашу следующую атаку, добавляя 100 / 125 / 150 / 175% вашей Силы как бонусный чистый урон (0.33× от иллюзий), и наносит 30% этого урона в виде чистого урона рассечением в радиусе 400 противникам вокруг основной цели.

Также накладывает на поражённых противников замедление скорости передвижения 15% на 2 сек.

<details><summary>Оригинал (EN)</summary>

Empower your next attack with a 100 / 125 / 150 / 175% of your Strength as bonus True Damage (0.33x from illusions), and deals 30% of this damage as a 400 radius True Damage Cleave to enemies around the primary target.

Also applies a 15% Movement Speed Slow for 2 seconds to enemies affected.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 5 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Благословение Сола (Sol's Blessing)

<img src="../images/abilities/1072.webp" alt="Sol's Blessing" loading="lazy" width="80">

Призывает силу Сола, благословляя всех союзников в радиусе снижением урона от физических атак на 40 / 50 / 60%, даря 6 / 10 / 14 Силы и 15 / 20 / 25 регенерации здоровья на 5 / 6 / 7 сек.

Эффект Посоха: увеличивает радиус до 2000 и воздействует на строения по всей карте. Также накладывает «Защитный оберег» на союзных юнитов на 2.5 сек.

<details><summary>Оригинал (EN)</summary>

Call upon the power of Sol to bless all allies within radius with a 40 / 50 / 60% reduced damage from Physical attacks, 6 / 10 / 14 Strength and 15 / 20 / 25 Health Regeneration for 5 / 6 / 7 seconds.

Staff Effect: increases radius to 2000, and globally affects buildings. Also applies Protective Charm to ally units for 2.5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 200 / 250 |
| Перезарядка | 130 сек / 110 сек / 90 сек |
| Время произнесения | 0.7 сек |
| Радиус | 600 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Jeraziah_Ability4` |

<a id="kane"></a>

## Кейн (Kane)

### Q — Засада (Waylay)

<img src="../images/abilities/4080.webp" alt="Waylay" loading="lazy" width="80">

Бросьте свой меч в указанную точку, нанося 110 / 185 / 260 / 335 физического урона, накладывая замедление скорости передвижения на 20% на 4 секунды и притягивая задетых врагов к вам.

<details><summary>Оригинал (EN)</summary>

Throw your sword out at target location, dealing 110 / 185 / 260 / 335 Physical Damage, applying a 20% Movement Speed Slow for 4 seconds and pulling enemies hit to you.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 16 сек / 14 сек / 12 сек / 10 сек |
| Время произнесения | 0.8 сек |
| Радиус | 110 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Баланс сил (Balance of Power)

<img src="../images/abilities/4086.webp" alt="Balance of Power" loading="lazy" width="80">

Переключайтесь между аурами с задержкой 2 секунды:

Наступательная сила: даёт Кейну и ближайшим союзникам шанс 15 / 20 / 25 / 30% нанести критический удар с уроном 1.5×, 6 / 8 / 10 / 12 урона от атаки, 1% недостающей маны в секунду в бою, увеличиваясь до 1 / 1.5 / 2 / 2.5% недостающей маны в секунду вне боя (8 сек).

Оборонительная мощь: даёт Кейну и ближайшим союзникам 1 / 2 / 3 / 4 брони, 0.5 / 1 / 1.5 / 2 магической брони и 0.6 / 0.65 / 0.7 / 0.75% недостающего здоровья в секунду в бою, увеличиваясь до 1 / 1.5 / 2 / 2.5% недостающего здоровья в секунду вне боя (8 сек).

Эффект Посоха мастера: пробуждает боевой дух Кейна, одновременно давая и Наступательную силу, и Оборонительную мощь.

<details><summary>Оригинал (EN)</summary>

Toggle between auras with a 2 second delay:

Offensive Force: grants Kane and nearby allies a 15 / 20 / 25 / 30% chance to critically strike for 1.5x damage, 6 / 8 / 10 / 12 Attack Damage, 1% missing Mana per second during combat, increased to 1 / 1.5 / 2 / 2.5% of missing mana per second while out of combat (8s).

Defensive Might: grants Kane and nearby allies 1 / 2 / 3 / 4 Armor, 0.5 / 1 / 1.5 / 2 Magic Armor and 0.6 / 0.65 / 0.7 / 0.75% missing health per second during combat, increased to 1 / 1.5 / 2 / 2.5% missing health per second while out of combat (8s).

Staff of the Master effect: awakens Kane's fighting spirit granting at the same time both Offensive Force and Defensive Might.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 15 |
| Перезарядка | 2 сек |
| Радиус | 800 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Стальная решимость (Steel Resolve)

<img src="../images/abilities/4093.webp" alt="Steel Resolve" loading="lazy" width="80">

Накладывает заряд Муки Кейна на 4 секунды на врагов или башни, которых вы атакуете или задеваете Засадой.

Мука Кейна заставляет цели наносить на 10% меньше урона от атаки за каждый заряд, а также получать урон, равный 7.5% от их урона от атаки за каждый заряд, когда вы атакуете их. Максимум 1 / 2 / 3 / 4 зарядов.

Накладывает 1 заряд Муки Кейна на цель, когда вы применяете к ней Дуэль.

<details><summary>Оригинал (EN)</summary>

Applies a charge of Kane's Anguish for 4 seconds to enemies or towers you attack or that you hit with Waylay.

Kane's Anguish causes targets to deal 10% less Attack Damage per charge, and also receive damage equal to 7.5% of their Attack Damage per charge when you attack them. Max of 1 / 2 / 3 / 4 charges.

Applies 1 charge of Kane's Anguish to the target when you use Face Off on them.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Kane_Ability3` |

### R — Дуэль (Face Off)

<img src="../images/abilities/4095.webp" alt="Face Off" loading="lazy" width="80">

Выберите вражеского героя или башню, чтобы заставить и вас, и цель атаковать друг друга в течение 3.5 / 4.25 / 5 секунд.

Юниты в дуэли получают обзор, обнаруживаются и получают максимальную скорость передвижения; вы также получаете 25 / 50 / 75 скорости атаки.

Применение этого умения к башне вместо этого ставит умение на перезарядку в 20 секунд. Если ваша цель — вражеский герой (кроме иллюзий) и умирает, пока действует Дуэль, Дуэль получает постоянные 5 / 7 / 9 зарядов, каждый из которых даёт 1 урона от атаки.

Эффект Посоха мастера: во время Дуэли Кейн получает снижение урона на 50% от всех источников урона, кроме его цели.

<details><summary>Оригинал (EN)</summary>

Target an enemy hero or tower to force both you and the target to attack each other for 3.5 / 4.25 / 5 seconds.

Units Facing Off are Sighted, Revealed and receive Maximum Movement Speed, you also gain 25 / 50 / 75 Attack Speed.

Using this skill on a Tower puts the skill on a 20 second cooldown instead. If your target is an enemy hero (excluding illusions) and dies while Face Off is active, Face Off gains a permanent 5 / 7 / 9 charges, each granting 1 Attack Damage.

Staff of the Master effect: during a Face Off, Kane gains 50% Damage Reduction against damage sources other than his target.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 125 / 150 |
| Перезарядка | 70 сек / 65 сек / 60 сек |
| Время произнесения | 0.4 сек |
| Заряды | 250 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Kane_Ability4_Enemy` |

<a id="keeper-of-the-forest"></a>

## Хранитель леса (Keeper of the Forest)

### Q — Наставление природы (Nature's Guidance)

<img src="../images/abilities/1080.webp" alt="Nature's Guidance" loading="lazy" width="80">

Использует ваше влияние над лесом, чтобы наложить бафф на союзный юнит или строение, давая 3 / 4 / 5 / 6 регенерации здоровья, броню и Камуфляж (невидимость с временем проявления 1 сек и +10% скорости передвижения) на 15 / 30 / 45 / 60 сек. Невидимость действует только пока они находятся рядом с деревом.

Следующая атака наложит обездвиживание на 1.25 / 1.5 / 1.75 / 2 сек и нанесёт 70 магического урона в секунду, если юнит с Камуфляжем атакует из скрытности.

<details><summary>Оригинал (EN)</summary>

Use your influence over the forest to buff an allied unit or structure, providing 3 / 4 / 5 / 6 Health Regeneration and Armor and Camouflage (1 second fade time Invisibility with +10% Movement Speed) for 15 / 30 / 45 / 60 seconds. Invisibility only lasts as long as they are near a tree.

The next attack will apply a 1.25 / 1.5 / 1.75 / 2 second Root and deal 70 Magic Damage per second if the unit with Camouflage attacks out of stealth.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 70 |
| Перезарядка | 10 сек |
| Время произнесения | 0.5 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_KeeperOfTheForest_Ability1` |

### W — Оживление леса (Animate Forest)

<img src="../images/abilities/1084.webp" alt="Animate Forest" loading="lazy" width="80">

Связывает ваш разум с ближайшими деревьями, оживляя 4 из них. Оживлённые деревья имеют 18 / 22 / 26 / 30 урона от атаки, 390 / 460 / 530 / 600 здоровья и 300 скорости передвижения плюс 1.75 за уровень героя. Эта способность позволяет вам иметь до 4 оживлённых деревьев.

Оживлённые деревья считаются деревьями для всех ваших способностей.

<details><summary>Оригинал (EN)</summary>

Link your mind with nearby trees, bringing 4 of them to life. Animated Trees have 18 / 22 / 26 / 30 Attack Damage, 390 / 460 / 530 / 600 Health, and 300 Movement Speed plus 1.75 per hero level. This ability allows you to have up to 4 Animated Trees.

Animated Trees are considered trees for all of your abilities.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 17 сек |
| Время произнесения | 1 сек |
| Радиус | 500 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Сила в числе (Strength in Numbers)

<img src="../images/abilities/1086.webp" alt="Strength in Numbers" loading="lazy" width="80">

Даёт 5 / 10 / 15 / 20 скорости атаки за каждое оживлённое дерево в радиусе 900, но не более 25 / 50 / 75 / 100.

Ваши атаки с вероятностью 20% создают малое оживлённое дерево на 20 сек (вероятность снижается на 40% за каждое созданное дерево) или с вероятностью 100% против неподвижных героев. У них 170 / 205 / 240 / 275 здоровья, 18 / 22 / 26 / 30 урона от атаки и 300 скорости передвижения плюс 1.75 за уровень героя.

Иллюзии имеют 33% исходной вероятности срабатывания.

Посох мастера даёт активную способность, которая зачаровывает дерево, давая 800 обзора вокруг области.

<details><summary>Оригинал (EN)</summary>

Gain 5 / 10 / 15 / 20 Attack Speed per Animated Tree within a 900 radius, up to 25 / 50 / 75 / 100.

Your attacks have a 20% chance to spawn a Minor Animated Tree for 20 seconds (40% less likely per spawned tree), or 100% versus stationary heroes. They have 170 / 205 / 240 / 275 Health, 18 / 22 / 26 / 30 Attack Damage, and 300 Movement Speed plus 1.75 per hero level.

Illusions have 33% of the original proc chance.

Staff of the Master grants an active ability that enchants a tree, granting 800 Clearvision around the area.

</details>

| Параметр | Значение |
| --- | --- |
| Радиус | 900 |
| Заряды | 5 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Корни (Root)

<img src="../images/abilities/1091.webp" alt="Root" loading="lazy" width="80">

Призывает корни из-под земли, чтобы обездвижить, разоружить и наносить 125 магического урона в секунду ближайшим врагам в течение 2 / 3 / 4 сек, а также оглушает всех поражённых на 0.5 сек. На время действия вы получаете проход сквозь юнитов.

Эффект также исходит от всех ваших ближайших оживлённых деревьев.

Посох мастера создаёт 3 оживлённых дерева рядом с каждым поражённым вражеским героем на 40 сек.

<details><summary>Оригинал (EN)</summary>

Call upon the roots in the ground to Immobilize, Disarm, and inflict 125 Magic Damage per second on nearby enemies for 2 / 3 / 4 seconds, also stuns everyone hit for 0.5 seconds. You gain unitwalking for the duration.

Effect also emanates from all of your nearby Animated Trees.

Staff of the Master spawns 3 Animated Trees next to each enemy hero hit for 40 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 175 / 200 |
| Перезарядка | 120 сек |
| Время произнесения | 1 сек |
| Радиус | 900 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_KeeperOfTheForest_Ability4` |

<a id="kinesis"></a>

## Кинезис (Kinesis)

### Q — Стазисный удар (Stasis Smash)

<img src="../images/abilities/3800.webp" alt="Stasis Smash" loading="lazy" width="80">

Помещает цель в стазис на время до 1.25 / 1.5 / 1.75 / 2 сек. Пока цель в стазисе, она оглушена, а союзники получают 50% снижения урона на время действия. Повторная активация досрочно завершает стазис.

По истечении стазиса цель, если это враг, получает 100 / 160 / 220 / 280 магического урона. Враги вокруг цели получают до 100 / 160 / 220 / 280 магического урона и оглушаются на срок до 1 / 1.25 / 1.5 / 1.75 сек. Урон по площади и стан зависят от того, как долго цель находилась в стазисе.

<details><summary>Оригинал (EN)</summary>

Places the target in a stasis for up to 1.25 / 1.5 / 1.75 / 2 seconds. The target is Stunned while in stasis, and allies gain 50% damage reduction for the duration. Activate again to end stasis early.

When stasis expires, it takes 100 / 160 / 220 / 280 Magic Damage if it's an enemy. Enemies around the target take up to 100 / 160 / 220 / 280 Magic Damage and are Stunned for up to 1 / 1.25 / 1.5 / 1.75 seconds. AoE damage and Stun scales with how long the target was placed in stasis.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 15 сек / 14 сек / 13 сек / 12 сек |
| Время произнесения | 0.3 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Телекинетический контроль (Telekinetic Control)

<img src="../images/abilities/3810.webp" alt="Telekinetic Control" loading="lazy" width="80">

Поднимает в воздух ближайшее дерево или крипа, делая их неуязвимыми на 8 сек; если подходящего юнита нет, вместо этого поднимает кусок земли.

Вы можете метнуть их, нацелившись на врага, нанося 85 / 90 / 95 / 100 магического урона за объект и накладывая замедление скорости передвижения на 10 / 15 / 20 / 25% на 2 сек.

У этой способности до 1 / 2 / 3 / 4 зарядов, которые восстанавливаются со скоростью один заряд за 4 / 3.3 / 2.6 / 2 сек.

Эффект Посоха мастера: теперь отскакивает дважды во врагов в радиусе 400.

<details><summary>Оригинал (EN)</summary>

Lift the closest tree or creep into the air, making them invulnerable for 8 seconds, if no valid unit is available, lift a piece of ground instead.

You may throw them by targeting an enemy, dealing 85 / 90 / 95 / 100 Magic Damage per object and applying a 10 / 15 / 20 / 25% Movement Speed Slow for 2 Seconds.

This ability holds up to 1 / 2 / 3 / 4 charges, which refresh at a pace of one per 4 / 3.3 / 2.6 / 2 seconds.

Staff of the Master Effect: Now bounces twice to enemies within 400 radius.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Врождённая защита (Inherent Defense)

<img src="../images/abilities/3829.webp" alt="Inherent Defense" loading="lazy" width="80">

Даёт щит, поглощающий урон, равный 20 / 30 / 40 / 50% от непериодического магического урона, наносимого героям, но не более 500.

Пока щит действует, вы получаете (10 + щит/4) скорости передвижения.

<details><summary>Оригинал (EN)</summary>

Provides a Shield that absorbs Damage equal to 20 / 30 / 40 / 50% of non-DoT Magic Damage attempted to heroes, up to a maximum of 500.

While the Shield holds, you gain (10 + Shield/4) Movement Speed.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Массовый контроль (Mass Control)

<img src="../images/abilities/3819.webp" alt="Mass Control" loading="lazy" width="80">

Поднимает ближайшие 4 / 6 / 8 деревьев или крипов на срок до 8 сек; если их недостаточно, вместо этого поднимаются куски земли.

Крипы неуязвимы, пока подняты. Все поднятые в данный момент объекты следуют за вами с максимальной скоростью передвижения.

Повторная активация бросает все поднятые объекты в указанную точку, нанося 100 магического урона за каждый поднятый объект в радиусе 300. Чтобы бросить поднятый объект, нужно находиться в пределах 1200 ед.

<details><summary>Оригинал (EN)</summary>

Lifts the closest 4 / 6 / 8 trees or creeps for up to 8 seconds, if not enough are present, pieces of ground are lifted instead.

Creeps are invulnerable while Lifted. All currently Lifted objects will follow you at Max Movement Speed.

Activate again to throw all Lifted objects at target position, dealing 100 Magic Damage per lifted object in a 300 radius. Must be within 1200 units to throw a Lifted object.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 200 / 250 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Время произнесения | 0.54 сек |
| Радиус | 300 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Kinesis_Ability4` |

<a id="king-klout"></a>

## Король Клаут (King Klout)

### Q — Бросок гоблина (Goblin Toss)

<img src="../images/ui/icon.webp" alt="Goblin Toss" loading="lazy" width="80">

Получите до 7 прислужников, которые следуют за вами, получая по 1 каждые 6 секунд.

Бросьте гоблина во вражескую цель, совершая одно из трёх действий:

- СИНИЙ: наносит 70 / 90 / 110 / 130 магического урона, переходя по цепочке к ближайшим врагам.

- КРАСНЫЙ: наносит 80 / 100 / 120 / 140 магического урона, плюс накапливающийся магический урон 15 / 20 / 25 / 30 (максимум 5 накоплений) и постепенно ослабевающее замедление передвижения на 10 / 15 / 20 / 25% в течение 3 секунд в области действия.

- ЗЕЛЁНЫЙ: как КРАСНЫЙ, но отскакивает к 2 дополнительным ближайшим врагам.

Эффект Посоха мастера: сокращает скорость появления до 3 секунд. Теперь появляются только красные и зелёные гоблины, с шансом появления 50% для каждого.

<details><summary>Оригинал (EN)</summary>

Get up to 7 minions that follow you around, gaining 1 every 6 seconds.

Toss a goblin at target enemy, doing one of three things:

- BLUE: Deals 70 / 90 / 110 / 130 Magic Damage, chaining to nearby enemies.

- RED: Deals 80 / 100 / 120 / 140 Magic Damage, plus a stacking 15 / 20 / 25 / 30 Magic Damage (max 5 stacks) and a 10 / 15 / 20 / 25% Tapering Movespeed Slow over 3 seconds in the AOE.

- GREEN: Same as RED, but bounces to 2 additional nearby enemies.

Staff of the Master Effect: Reduce spawn rate to 3 seconds. Now only spawns Red and Green Goblins, with a 50% spawn chance for each.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 40 / 45 / 50 / 55 |
| Перезарядка | 0.7 сек |
| Время произнесения | 0.5 сек |
| Заряды | 7 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Напор (Bluster)

<img src="../images/abilities/3135.webp" alt="Bluster" loading="lazy" width="80">

При применении и каждые 2 секунды в течение следующих 6 секунд наносите 15 / 30 / 45 / 60 магического урона и накладываете молчание и разоружение на 0.3 / 0.6 / 0.9 / 1.2 секунды на всех врагов вокруг вас.

Каждые 4 раза, когда эта способность воздействует на вражеских героев, один из ваших прислужников улучшается.

<details><summary>Оригинал (EN)</summary>

On use and every 2 seconds for the next 6 seconds, deal 15 / 30 / 45 / 60 Magic Damage and apply a 0.3 / 0.6 / 0.9 / 1.2 second Silence and Disarm to all enemies around you.

Every 4 times this ability affects enemy heroes, one of your Minions gets upgraded.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 |
| Перезарядка | 25 сек / 22 сек / 19 сек / 16 сек |
| Время произнесения | 0.5 сек |
| Радиус | 250 / 275 / 300 / 325 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_KingKlout_Ability2a_CC` |

### • — Призыв (Conscription)

<img src="../images/abilities/3138.webp" alt="Conscription" loading="lazy" width="80">

Нанесение непериодического урона накладывает заряды Призыва на 4 секунды, каждый заряд снижает магическую броню на 0.4 / 0.6 / 0.8 / 1.

Когда вражеский герой накапливает 5 зарядов, он превращается, получает 20 / 40 / 60 / 80 магического урона и замедляется на 1 / 1.5 / 2 / 2.5 секунды. Если эта способность не на перезарядке, один из ваших прислужников улучшается.

Перезарядка применяется только для механики улучшения прислужника.

<details><summary>Оригинал (EN)</summary>

Dealing non-DOT damage applies stacks of Conscription for 4 seconds, each stack lowering Magic Armor by 0.4 / 0.6 / 0.8 / 1.

When an enemy hero accumulates 5 stacks, they get Transformed, take 20 / 40 / 60 / 80 Magic Damage and are Slowed for 1 / 1.5 / 2 / 2.5 seconds. If this ability is not on cooldown, one of your Minions is upgraded.

The cooldown only applies for the Minion upgrading mechanic.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 2.5 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Парад силы (Parade of Power)

<img src="../images/abilities/3142.webp" alt="Parade of Power" loading="lazy" width="80">

Выпустите волну страха, которая проносится по всей карте. Любой задетый враг получает до 200 / 300 / 400 магического урона, а юниты, управляемые игроками, охватываются страхом на срок до 1.5 / 2 / 2.5 секунды.

Активируйте способность снова, чтобы телепортироваться к её местоположению, отправляя ещё один Парад силы обратно туда, откуда вы телепортировались.

Улучшает прислужника за каждого вражеского героя, задетого первой волной.

Эффект Посоха мастера: перезарядка сокращается до 100 / 80 / 60 секунд.

<details><summary>Оригинал (EN)</summary>

Unleash a wave of fear that sweeps across the map. Any enemy hit takes up to 200 / 300 / 400 Magic Damage and player-controlled units are Feared for up to 1.5 / 2 / 2.5 seconds.

Activate the ability again to teleport to its location, sending another Parade of Power back to where you teleported from.

Upgrades a Minion for each enemy hero hit on the first wave.

Staff of the Master Effect: cooldown reduced to 100 / 80 / 60 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 225 / 250 |
| Перезарядка | 120 сек / 100 сек / 80 сек |
| Радиус | 200 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="klanx"></a>

## Кланкс (Klanx)

### Q — B.A.N.G.

<img src="../images/abilities/4231.webp" alt="B.A.N.G." loading="lazy" width="80">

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

<img src="../images/abilities/4235.webp" alt="H.A.W.K." loading="lazy" width="80">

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

<img src="../images/abilities/4242.webp" alt="Lackey" loading="lazy" width="80">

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

<img src="../images/abilities/4253.webp" alt="A.T.K. Drones" loading="lazy" width="80">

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

<a id="kraken"></a>

## Кракен (Kraken)

### Q — Поток (Torrent)

<img src="../images/abilities/1132.webp" alt="Torrent" loading="lazy" width="80">

Топит противника потоком морской воды, нанося 110 / 160 / 210 / 260 магического урона и накладывая на него -2 / -3 / -4 / -5 брони и -30% скорости передвижения на 3 секунды.

<details><summary>Оригинал (EN)</summary>

Drown an enemy with a surge of seawater, dealing 110 / 160 / 210 / 260 Magic Damage and applying -2 / -3 / -4 / -5 Armor and -30% Movement Speed to it for 3 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 12 сек |
| Время произнесения | 0.7 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Kraken_Ability1` |

### W — Рывок цунами (Tsunami Charge)

<img src="../images/abilities/1135.webp" alt="Tsunami Charge" loading="lazy" width="80">

Совершает рывок с большой силой и скоростью в выбранном направлении, нанося 60 / 90 / 120 / 150 магического урона вражеским юнитам, мимо которых вы проноситесь.

Во время рывка вы подхватываете встреченных вражеских героев. Если вы врезаете их в скалу, строение или дерево, наносите 50 / 100 / 150 / 200 бонусного магического урона и оглушаете их на 1 / 1.33 / 1.66 / 2 секунды.

<details><summary>Оригинал (EN)</summary>

Charge with great strength and speed in a target direction, dealing 60 / 90 / 120 / 150 Magic Damage to enemy units charged past.

While charging, pick up any enemy hero encountered. If you slam them into a cliff, building, or tree, deal 50 / 100 / 150 / 200 bonus Magic Damage and stun them for 1 / 1.33 / 1.66 / 2 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 14 сек / 13 сек / 12 сек / 11 сек |
| Время произнесения | 0.1 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Всплеск (Splash)

<img src="../images/abilities/1145.webp" alt="Splash" loading="lazy" width="80">

Совершает сокрушительный удар, наносящий 55 / 110 / 165 / 220 бонусного физического урона целям в радиусе 325. Атака снижает перезарядку на 1 секунду.

Посох мастера снижает перезарядку до 3 секунд и обновляет перезарядку при попадании по юниту под действием «Выпустить Кракена!».

<details><summary>Оригинал (EN)</summary>

Release a devastating slam that deals 55 / 110 / 165 / 220 bonus Physical Damage to targets in a 325 radius. Attacking will reduce cooldown by 1 second.

Staff of the Master reduces cooldown to 3 seconds, and refreshes the cooldown when hitting a unit affected by Release the Kraken.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 9 сек / 8 сек / 7 сек / 6 сек |
| Радиус | 325 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Выпустить Кракена! (Release the Kraken!)

<img src="../images/abilities/1148.webp" alt="Release the Kraken!" loading="lazy" width="80">

Призывает Водоворот в указанной точке на 3 / 4 / 5 секунд после задержки в 1 секунду.

Водоворот наносит 50 / 60 / 70 физического урона в секунду и накладывает на противников -50% скорости передвижения и сковывание, затягивая их к центру. Противники, достигшие центра, получают 200 / 300 / 400 физического урона, дополнительно 10 / 15 / 20% физического урона в течение 3 / 4 / 5 секунд и обездвиживание на 2 / 2.5 / 3 секунды.

Посох мастера: противники затягиваются к центру с большей скоростью — 150 / 175 / 200 ед. в секунду. Достигнув центра, противники получают улучшенный магический стан на 1 секунду.

<details><summary>Оригинал (EN)</summary>

Summon a Whirlpool at target location for 3 / 4 / 5 seconds after a 1 second delay.

The Whirlpool deals 50 / 60 / 70 Physical Damage per second, and applies -50% Movement Speed and Restrain to enemies while pulling them toward the center. Enemies who reach the center suffer 200 / 300 / 400 Physical Damage, additional 10 / 15 / 20% physical damage for 3 / 4 / 5 seconds and a 2 / 2.5 / 3 second Immobilize.

Staff of the Master: Enemies are pulled towards the center at a higher rate of 150 / 175 / 200 units per second. By reaching it, enemies are Superior Magic Stunned for 1 second.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 |
| Перезарядка | 100 сек / 90 сек / 80 сек |
| Радиус | 250 / 275 / 300 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="legionnaire"></a>

## Легионер (Legionnaire)

### Q — Провокация (Taunt)

<img src="../images/abilities/1158.webp" alt="Taunt" loading="lazy" width="80">

Провоцирует ближайших врагов, давая 8 / 12 / 16 / 20 брони и заставляя их атаковать вас в течение 2 / 2.4 / 2.8 / 3.2 секунды.

<details><summary>Оригинал (EN)</summary>

Taunt nearby enemies, gaining 8 / 12 / 16 / 20 Armor and forcing them to attack you for 2 / 2.4 / 2.8 / 3.2 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 65 / 80 / 95 / 110 |
| Перезарядка | 13 сек |
| Время произнесения | 0.8 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Legionnaire_Ability1` |

### W — Ужасающий рывок (Terrifying Charge)

<img src="../images/abilities/1162.webp" alt="Terrifying Charge" loading="lazy" width="80">

Совершает рывок к вражескому юниту с бонусом 100 / 200 / 300 / 400 к скорости передвижения и 0 / 2 / 4 / 6 брони и магической брони. По прибытии наносит врагам в конусе 150 / 200 / 250 / 300% вашего базового урона и накладывает на них -50% урона от атаки и 50% скорости атаки на 4 / 5 / 6 / 7 секунд.

<details><summary>Оригинал (EN)</summary>

Charge at an enemy unit with 100 / 200 / 300 / 400 bonus Movement Speed and 0 / 2 / 4 / 6 Armor and Magic Armor. Upon reaching, deal 150 / 200 / 250 / 300% of your Base Damage to enemies in a cone and apply -50% Attack Damage and 50% Attack Speed to them for 4 / 5 / 6 / 7 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 40 / 50 / 60 / 70 |
| Перезарядка | 30 сек / 26 сек / 22 сек / 18 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Legionnaire_Ability2_Terrify` |

### • — Крутящийся клинок (Whirling Blade)

<img src="../images/abilities/1171.webp" alt="Whirling Blade" loading="lazy" width="80">

При атаке вы получаете заряд, действующий 5 секунд. Каждый заряд даёт 9% шанс раскрутить боевой топор и нанести ближайшим врагам 125 / 155 / 190 / 220 физического урона.

Автоматически раскручивается, если за 9 атак не произошло ни одного вращения.

<details><summary>Оригинал (EN)</summary>

Gain a charge that lasts for 5 seconds when attacked. Each charge gives a 9% chance to spin your battle axe and deal 125 / 155 / 190 / 220 Physical Damage to nearby enemies.

Automatically spins if no spins occur after 9 attacks.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 0.5 сек / 0.4 сек / 0.3 сек / 0.2 сек |
| Радиус | 300 |
| Заряды | 8 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Обезглавливание (Decapitate)

<img src="../images/abilities/1173.webp" alt="Decapitate" loading="lazy" width="80">

Пытается обезглавить раненого вражеского юнита, мгновенно убивая его, если у него меньше 300 / 450 / 600 здоровья.

В противном случае наносит ему 150 / 250 / 350 магического урона.

Посох мастера (Staff of the Master): теперь мгновенно обновляет все ваши способности, когда вы успешно обезглавливаете героя.

<details><summary>Оригинал (EN)</summary>

Attempt to Decapitate an injured enemy unit, Instantly killing them if they have less than 300 / 450 / 600 Health.

Otherwise, deal 150 / 250 / 350 Magic Damage to it.

Staff of the Master Now instantly refreshes all of your abilities whenever you successfully Decapitate a hero.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 120 / 160 / 200 |
| Перезарядка | 75 сек / 65 сек / 55 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="lodestone"></a>

## Магнетит (Lodestone)

### Q — Ракетный бур (Rocket Drill)

<img src="../images/abilities/1176.webp" alt="Rocket Drill" loading="lazy" width="80">

Выстрелите рукой-буром в указанную область, нанося 50 / 90 / 130 / 170 магического урона и накладывая замедление скорости передвижения на 60% на 2 секунды.

Активируйте снова, чтобы устремиться к буру, получая 40 / 60 / 80 / 100 к скорости передвижения на 3 секунды и нанося 50 / 90 / 130 / 170 магического урона и стан на 1.5 секунды противникам, сквозь которых вы пролетели.

Наносит лишь половину урона, если цель поражена дважды.

<details><summary>Оригинал (EN)</summary>

Fire your drill arm at targeted area, dealing 50 / 90 / 130 / 170 Magic Damage and applying a 60% Movement Speed slow for 2 seconds.

Activate again to launch yourself towards the drill, gaining 40 / 60 / 80 / 100 Movement Speed for 3 seconds and dealing 50 / 90 / 130 / 170 Magic Damage and stunning for 1.5 seconds to enemies passed through.

Deals only half damage if the target is hit twice.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 120 |
| Перезарядка | 14 сек |
| Время произнесения | 0.3 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Удар головой (Headsmash)

<img src="../images/abilities/1189.webp" alt="Headsmash" loading="lazy" width="80">

Ударьте головой выбранного противника, нанося 140 / 220 / 300 / 380 смешанного урона ему и окружающим противникам, а также самому себе (несмертельный урон).

<details><summary>Оригинал (EN)</summary>

Headsmash target enemy, dealing 140 / 220 / 300 / 380 Mixed Damage to it and surrounding enemies, as well as to yourself (non-lethal damage).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 40 |
| Перезарядка | 7 сек |
| Время произнесения | 1 сек |
| Радиус | 180 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Пластины магнетита (Lodestone Plates)

<img src="../images/abilities/1190.webp" alt="Lodestone Plates" loading="lazy" width="80">

Блокирует 0 / 15 / 30 / 45 / 60 физического урона от каждой атаки. Не суммируется с другими видами блокирования урона.

Когда доступно, снижает следующий случай урона от героев свыше 150 на 40%. На восстановление требуется 0 / 11 / 9 / 7 / 5 секунд.

Можно активировать Пластины магнетита, чтобы ударить головой ближайшего вражеского героя.

<details><summary>Оригинал (EN)</summary>

Blocks 0 / 15 / 30 / 45 / 60 Physical Damage from every attack. Does not stack with other forms of damage block.

When available, reduces the next instance of hero damage over 150 by 40%. This takes 0 / 11 / 9 / 7 / 5 seconds to recharge.

Can activate Lodestone Plates to Headsmash the closest enemy hero.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 0 / 1 / 3 / 5 / 7 |
| Максимальный уровень | 5 |

### R — Осколочная буря (Shatterstorm)

<img src="../images/abilities/1191.webp" alt="Shatterstorm" loading="lazy" width="80">

Поглотите всю энергию вокруг себя, получая 20% снижения урона в секунду в течение 5 секунд.

Через 5 секунд вы взрываетесь в радиусе 400, нанося 250 / 375 / 500 смешанного урона вражеским юнитам и накладывая Осколочную бурю на них и на себя на 5 секунд.

Осколочная буря снижает и физическую броню, и магическую броню на 100%.

Эффект Посоха мастера (Staff of the Master): теперь можно повторно активировать Осколочную бурю через 2 секунды. Теперь Осколочная буря заставляет вас терять только 50% физической и магической брони.

<details><summary>Оригинал (EN)</summary>

Absorb all energy around you, gaining 20% damage reduction per second for 5 seconds.

After 5 seconds, you explode in a 400 radius, dealing 250 / 375 / 500 Mixed Damage to enemy units and applying Shatterstorm to them and yourself for 5 seconds.

Shatterstorm reduces both Physical Armor and Magic Armor by a 100%.

Staff of the Master effect: can now reactivate Shatterstorm after 2 seconds. Shatterstorm now causes you to only lose 50% Physical Armor and Magic Armor.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 125 / 175 / 225 |
| Перезарядка | 90 сек / 75 сек / 60 сек |
| Время произнесения | 1 сек |
| Радиус | 400 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Lodestone_Ability4_Lodestone` |

<a id="lord-salforis"></a>

## Лорд Салфорис (Lord Salforis)

### Q — Неизбежная смерть (Mors Certissima)

<img src="../images/abilities/3970.webp" alt="Mors Certissima" loading="lazy" width="80">

Взорвите целевую область, нанося 130 / 210 / 290 / 370 магического урона.

В течение следующих 5 сек поражённые цели восстанавливают 40% нанесённого урона в виде регенерации здоровья, но получают на 50% меньше исцеления.

<details><summary>Оригинал (EN)</summary>

Blast target area for 130 / 210 / 290 / 370 Magic Damage.

Over the next 5 seconds, afflicted targets regain 40% of the damage done as health regen but receive -50% reduced healing.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 95 / 100 / 105 |
| Перезарядка | 11 сек / 9 сек / 7 сек / 5 сек |
| Время произнесения | 1 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_LordSalforis_Ability1_Debuff` |

### W — Похищение жизни (Life Tap)

<img src="../images/abilities/3965.webp" alt="Life Tap" loading="lazy" width="80">

Наложите вокруг себя убывающее замедление скорости передвижения на 40% на 2 сек и сбросьте перезарядку своей атаки.

Тем временем на 5 сек или до успешной атаки вы получаете 50 скорости передвижения, а ваша следующая атака заряжается энергиями преисподней: она получает +40 / 60 / 80 / 100 урона, превращается в урон высшей магии и дарует 55 / 70 / 85 / 100% вампиризма.

Посох мастера: перезарядка сокращается до 3 сек.

<details><summary>Оригинал (EN)</summary>

Inflict a tapering 40% Movement Speed Slow around you for 2 seconds and reset your attack cooldown.

Meanwhile, for 5 seconds or until you successfully attack, you gain 50 Movement Speed and your next attack is charged with nether energies, adding 40 / 60 / 80 / 100 Damage, converting it to Superior Magic Damage, and granting it 55 / 70 / 85 / 100% Life Leech.

Staff of the Master: Reduces cooldown to 3 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 |
| Перезарядка | 8 сек / 7 сек / 6 сек / 5 сек |
| Радиус | 275 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_LordSalforis_Ability2` |

### • — Присутствие Тёмного лорда (Dark Lord's Presence)

<img src="../images/abilities/3979.webp" alt="Dark Lord's Presence" loading="lazy" width="80">

Похищайте 30 / 45 / 60 / 75% регенерации здоровья ближайших врагов, забирая её себе.

Ближайшие враги пассивно получают до 15 / 25 / 35 / 45 чистого урона в секунду. Этот урон делится между всеми ближайшими врагами. Минимум 15 урона в секунду.

<details><summary>Оригинал (EN)</summary>

Steal 30 / 45 / 60 / 75% of nearby enemy's Health Regeneration giving it to yourself.

Nearby enemies passively are dealt up to 15 / 25 / 35 / 45 True Damage per second. This damage is split between all nearby enemies. Minimum of 15 damage per second.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Бессмертие (The Undying)

<img src="../images/abilities/3975.webp" alt="The Undying" loading="lazy" width="80">

Вырвите душу врага, наложив на него Бессмертие на 12 сек.

В течение действия цель получает 20 / 35 / 50 урона высшей магии в секунду и не может ни регенерировать, ни восстанавливать здоровье.

Посох мастера: теперь действие приостанавливается, пока вы рядом, а урон увеличивается на 5 за каждого героя, погибшего под действием Бессмертия, вплоть до максимум 50 бонусного урона.

<details><summary>Оригинал (EN)</summary>

Rip the soul of an enemy, inflicting it with The Undying for 12 seconds.

For the duration, the target takes 20 / 35 / 50 Superior Magic Damage per second and it cannot regenerate nor heal health.

Staff of the Master: Now pauses the duration while you are close and increases the damage by 5 for every hero that died with The Undying on, up to a max of 50 bonus damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 150 / 200 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Время произнесения | 1 сек |
| Заряды | 10 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_LordSalforis_Ability4` |

<a id="magebane"></a>

## Погибель магов (Magebane)

### • — Сжигание маны (Mana Combustion)

<img src="../images/abilities/1214.webp" alt="Mana Combustion" loading="lazy" width="80">

Сжигает ману противника при каждой атаке на 10 / 16 / 23 / 30 + 2.4 / 3.6 / 4.8 / 6% от макс. маны цели и наносит физический урон, равный 60% сожжённой маны.

Иллюзии применяют только 33% сжигания маны. Атаки по врагам с иммунитетом к магии также применяют 33% сжигания маны.

<details><summary>Оригинал (EN)</summary>

Burn the enemy's mana with each attack for 10 / 16 / 23 / 30 + 2.4 / 3.6 / 4.8 / 6% of the target's Max Mana and deals Physical Damage equal to 60% of the Mana burned.

Illusions only apply 33% of the mana burn. Attacking Magic-Immune enemies will also apply 33% of the mana burn.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Вспышка антимагии (Flash of Anti-Magic)

<img src="../images/abilities/1215.webp" alt="Flash of Anti-Magic" loading="lazy" width="80">

Мигает в указанную точку, нанося 15 / 35 / 55 / 75 магического урона и накладывая замедление скорости передвижения на 17 / 23 / 29 / 35% на 2.5 сек врагам в радиусе.

Если при телепортации в радиусе есть вражеский герой, перезарядка этой способности сокращается на 4 сек, и вы получаете щит на 40 / 70 / 100 / 130 после снижения урона, который поглощает 50% входящего магического урона на 7 сек. Также срабатывают эффекты «Мастера мантры»: повышение скорости атаки и снижение магического урона для союзников.

<details><summary>Оригинал (EN)</summary>

Blink to target location, dealing 15 / 35 / 55 / 75 Magic Damage and applying a 17 / 23 / 29 / 35% Movement Speed Slow for 2.5 seconds to enemies within radius.

If an enemy hero is within radius upon teleporting, the cooldown of this ability is reduced by 4 seconds, and you gain a 40 / 70 / 100 / 130 post-damage-mitigation shield that absorbs 50% of incoming Magic Damage for 7 seconds. Master of the Mantra's Attack Speed and ally Magic Damage Reduction effects are also triggered.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 65 |
| Перезарядка | 10 сек |
| Время произнесения | 0.65 сек |
| Радиус | 350 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Мастер мантры (Master of the Mantra)

<img src="../images/abilities/1219.webp" alt="Master of the Mantra" loading="lazy" width="80">

Даёт вам снижение магического урона на 10 / 15 / 20 / 25%. Атака вражеского героя повышает вашу скорость атаки на 20 / 30 / 40 / 50 на 7 сек и даёт 6 / 9 / 12 / 15% снижения магического урона другим союзным юнитам под управлением игроков в радиусе 1200.

При активации накладывает на вас Мантру антимагии на 10 сек, которая выпускает Вспышку маны в любого вражеского героя, применившего способность в радиусе 1200 от вас, нанося ему магический урон, равный 30 / 50 / 70 / 90% стоимости маны способности.

<details><summary>Оригинал (EN)</summary>

Grants you 10 / 15 / 20 / 25% Magic Damage reduction. Attacking an enemy hero increases your Attack Speed by 20 / 30 / 40 / 50 for 7 seconds, and provides 6 / 9 / 12 / 15% Magic Damage reduction to other ally player-controlled units within 1200 radius.

Activate to apply Mantra of Anti-Magic on you for 10 seconds that shoots a Mana Flare at any enemy hero that uses an ability within 1200 radius of you, dealing Magic Damage equal to 30 / 50 / 70 / 90% of an ability's Mana Cost to them.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 45 / 60 / 75 / 90 |
| Перезарядка | 35 сек |
| Радиус | 1 200 |
| Заряды | 1 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Разлом маны (Mana Rift)

<img src="../images/abilities/1223.webp" alt="Mana Rift" loading="lazy" width="80">

Разрывает разлом в разуме врага, оглушая его на 0.1 / 0.2 / 0.3 сек, накладывая молчание на 1 сек и замедление скорости передвижения на 90%, и наносит магический урон, равный 90 / 120 / 150% от недостающей маны цели, ей самой и врагам вокруг неё.

Эффект Посоха мастера: 60% урона, нанесённого основной цели, теперь распространяется на 1 другого вражеского героя за пределами начального радиуса и в радиусе 800.

<details><summary>Оригинал (EN)</summary>

Tear a rift in an enemy's mind, stunning them for 0.1 / 0.2 / 0.3 seconds and applying a 1 second Silence and 90% Movement Speed Slow, and dealing 90 / 120 / 150% of the target's missing Mana as Magic Damage to it and enemies around it.

Staff of the Master effect: 60% of the Damage dealt to the main target now propagates to 1 other enemy hero outside of the initial radius & within 800 radius.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 160 / 220 |
| Перезарядка | 105 сек / 90 сек / 75 сек |
| Время произнесения | 1 сек |
| Радиус | 225 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="magmus"></a>

## Магмус (Magmus)

### Q — Лавовый натиск (Lava Surge)

<img src="../images/abilities/1229.webp" alt="Lava Surge" loading="lazy" width="80">

Стремительно несётся к указанной точке, нанося 100 / 160 / 220 / 280 магического урона и оглушая вражеских юнитов на пути на 2.15 сек.

Посох мастера: оставляет за вами лавовый след, который в течение 3 сек наносит находящимся внутри противникам 125 магического урона в секунду. Также увеличивает дальность применения на 400.

<details><summary>Оригинал (EN)</summary>

Surge towards the target location, dealing 100 / 160 / 220 / 280 Magic Damage and stunning enemy units along the way for 2.15 seconds.

Staff of the Master: Leaves a lava trail behind you that deals 125 Magic Damage per second to enemies inside for 3 seconds. Also increases Cast Range by 400.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 110 / 120 / 130 / 140 |
| Перезарядка | 12 сек |
| Время произнесения | 0.1 сек |
| Радиус | 145 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Паровая баня (Steam Bath)

<img src="../images/abilities/1235.webp" alt="Steam Bath" loading="lazy" width="80">

Произносит заклинание, нагревая область вокруг вас и выпуская пар, который наносит ближайшим противникам 30 / 50 / 70 / 90 магического урона в секунду и делает вас невидимым максимум на 60 сек. Невидимость сохраняется 0.6 / 0.9 / 1.2 / 1.5 сек после прерывания произнесения.

<details><summary>Оригинал (EN)</summary>

Channel to heat the area around you, releasing steam that deals 30 / 50 / 70 / 90 Magic Damage per second to nearby enemies and making you invisible for a maximum of 60 seconds. Invisibility lingers for 0.6 / 0.9 / 1.2 / 1.5 seconds after breaking channel.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 / 50 / 40 / 30 |
| Перезарядка | 40 сек / 30 сек / 20 сек / 10 сек |
| Радиус | 450 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Magmus_Ability2` |

### • — Вулканическое прикосновение (Volcanic Touch)

<img src="../images/abilities/1240.webp" alt="Volcanic Touch" loading="lazy" width="80">

Переключаемая.

Накладывает «Вулканическое прикосновение» на атакуемых вами противников на 2.5 сек. Если цель умирает, находясь под эффектом, наносит противникам в радиусе 400 вокруг цели 90 / 130 / 170 / 210 магического урона.

<details><summary>Оригинал (EN)</summary>

Toggleable.

Apply Volcanic Touch to enemies you attack for 2.5 seconds. If the target dies while affected, deal 90 / 130 / 170 / 210 Magic Damage to enemies in a 400 radius around the target.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Magmus_Ability3` |

### R — Извержение (Eruption)

<img src="../images/abilities/1243.webp" alt="Eruption" loading="lazy" width="80">

После произнесения в течение 2 сек выпускает 6 / 8 / 10 импульсов, каждый из которых наносит ближайшим противникам 110 магического урона в течение 1.85 / 2.55 / 3.25 сек и накладывает на них -30% скорости передвижения.

<details><summary>Оригинал (EN)</summary>

After a 2 seconds channel, release 6 / 8 / 10 pulses with each dealing 110 Magic Damage to nearby enemies over 1.85 / 2.55 / 3.25 seconds and applies -30% Movement Speed to nearby enemies.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 175 / 250 / 325 |
| Перезарядка | 140 сек / 120 сек / 100 сек |
| Время произнесения | 2 сек |
| Радиус | 300 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Magmus_Ability4` |

<a id="maliken"></a>

## Маликен (Maliken)

### Q — Бросок меча (Sword Throw)

<img src="../images/abilities/1249.webp" alt="Sword Throw" loading="lazy" width="80">

Бросает ваш меч в указанном направлении, нанося 80 / 140 / 200 / 260 магического урона и накладывая на противников, сквозь которых он проходит, затухающее замедление скорости передвижения -20 / -30 / -40 / -50%.

«Бросок меча» можно активировать, пока меч в полёте, чтобы телепортироваться к его местоположению.

<details><summary>Оригинал (EN)</summary>

Throw your Sword in a targeted direction, dealing 80 / 140 / 200 / 260 Magic Damage and applying a tapering -20 / -30 / -40 / -50% Movement Speed to enemies it passes through.

Sword Throw may be activated while sword is in flight to teleport to its location.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 13 сек |
| Время произнесения | 0.8 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Maliken_Ability1_Slow` |

### W — Меч проклятых (Sword of the Damned)

<img src="../images/abilities/1256.webp" alt="Sword of the Damned" loading="lazy" width="80">

Переключает между 2 режимами.

Зачарованное пламя: 15 / 30 / 45 / 60 бонусного урона от атаки ценой 15 магического урона по вам при каждой атаке.

Жизненная эссенция: исцеляет вас на 10 / 20 / 30 / 40 + 2 / 3 / 4 / 5% вашего урона от атаки за атаку.

<details><summary>Оригинал (EN)</summary>

Toggle between 2 modes.

Enchanted Flames: 15 / 30 / 45 / 60 Bonus Attack Damage at the cost of 15 Magic Damage to yourself on attack.

Life Essence: Heals you for 10 / 20 / 30 / 40 + 2 / 3 / 4 / 5% of your Attack Damage per attack.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Maliken_Ability2_Flame` |

### • — Рвение Адских орд (Hellbourne Zeal)

<img src="../images/abilities/1259.webp" alt="Hellbourne Zeal" loading="lazy" width="80">

Дарует 2 магической брони.

Добавляет 0.5 / 1 / 1.5 / 2 скорости атаки и 0.025 / 0.05 / 0.075 / 0.1 магической брони за каждый недостающий 1% здоровья.

<details><summary>Оригинал (EN)</summary>

Grants 2 Magic Armor.

Adds 0.5 / 1 / 1.5 / 2 Attack Speed and 0.025 / 0.05 / 0.075 / 0.1 Magic Armor for every 1% Health missing.

</details>

| Параметр | Значение |
| --- | --- |
| Заряды | 100 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Maliken_Ability3` |

### R — Одержимость (Possession)

<img src="../images/abilities/1260.webp" alt="Possession" loading="lazy" width="80">

Превращается в полного демона на 30 сек, поглощая 25% вашего текущего здоровья, даруя вам 5 / 10 / 15 брони на 6 сек, дальнюю атаку с уроном по площади и накладывая на ближайших вражеских героев страх на 1.5 / 1.75 / 2 сек. Поражённые противники также становятся видимыми и раскрытыми на время действия.

Посох мастера сокращает перезарядку до 14 сек.

<details><summary>Оригинал (EN)</summary>

Transform into a full daemon for 30 seconds by consuming 25% of your current Health, granting you 5 / 10 / 15 Armor for 6 seconds, a ranged splash attack and applying a 1.5 / 1.75 / 2 second Fear to nearby enemy heroes. Affected enemies are also Sighted and Revealed for the duration.

Staff of the Master reduces the cooldown to 14 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 100 сек / 80 сек / 60 сек |
| Время произнесения | 0.666 сек |
| Радиус | 400 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Maliken_Ability4` |

<a id="martyr"></a>

## Мартир (Martyr)

### Q — Возмездие (Retribution)

<img src="../images/abilities/1269.webp" alt="Retribution" loading="lazy" width="80">

Поражает противника, нанося 75 / 100 / 125 / 150 урона и накладывая замедление скорости передвижения на 15% в радиусе 250 вокруг цели, добавляя до 100 / 200 / 300 / 400 магического урона и замедление скорости передвижения на 35% в зависимости от вашего недостающего здоровья.

Каждое очко вашего Интеллекта увеличивает порог максимальной эффективности на 0.2%.

<details><summary>Оригинал (EN)</summary>

Smite an enemy to deal 75 / 100 / 125 / 150 and apply a 15% Movement Speed Slow in a 250 radius around the target, adding up to 100 / 200 / 300 / 400 Magic Damage and 35% Movement Speed Slow based on your missing health.

Every point of your Intelligence increases the threshold for Max effectiveness by 0.2%.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 10 сек |
| Время произнесения | 0.6 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Ангел-хранитель (Guardian Angel)

<img src="../images/abilities/1272.webp" alt="Guardian Angel" loading="lazy" width="80">

Накладывает на союзного героя бафф на 4 секунды, который поглощает 55 / 70 / 85 / 100% всего получаемого урона. После окончания баффа цель теряет здоровье, равное 100% поглощённого урона (сниженного магической бронёй), но не опускаясь ниже 7% её макс. здоровья.

<details><summary>Оригинал (EN)</summary>

Apply a buff to an allied hero for 4 seconds that absorbs 55 / 70 / 85 / 100% of all Damage taken. After the buff ends, the target loses Health equal to 100% of the absorbed Damage (reduced by Magic Armor), down to a minimum of 7% of their Max Health.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 / 80 / 85 / 90 |
| Перезарядка | 23 сек / 20 сек / 17 сек / 14 сек |
| Время произнесения | 0.6 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Убеждение Сола (Sol's Conviction)

<img src="../images/abilities/1274.webp" alt="Sol's Conviction" loading="lazy" width="80">

Дарует вам до 4 / 8 / 12 / 16 регенерации здоровья по мере снижения вашего здоровья.

Меняет местами ваши текущие проценты здоровья и маны в течение 6 / 5 / 4 / 3 секунд.

Посох мастера позволяет использовать эту способность на союзном герое в радиусе 600.

<details><summary>Оригинал (EN)</summary>

Grants you up to 4 / 8 / 12 / 16 Health Regeneration as your health gets lower.

Swap your current Health and Mana percentages over 6 / 5 / 4 / 3 seconds.

Staff of the Master lets you use this ability on an allied hero within 600 range.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 40 сек / 34 сек / 28 сек / 22 сек |
| Заряды | 100 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Рука об руку (Hand in Hand)

<img src="../images/abilities/1277.webp" alt="Hand in Hand" loading="lazy" width="80">

Выберите героя, чтобы непрерывно произносить способность до 1.5 секунды.

При применении на союзника проценты здоровья вас обоих устанавливаются равными большему из двух.

При применении на противника проценты здоровья вас обоих устанавливаются равными меньшему из двух (минимум 40 / 30 / 20% их макс. здоровья).

Посох мастера: теперь устанавливает здоровье и вашей цели-союзника, и ваше на 100%. Убирает минимум для целей-противников и обездвиживает их на время действия.

<details><summary>Оригинал (EN)</summary>

Target a hero to channel for up to 1.5 seconds.

Targeting an Ally sets the Health percentages of both of you equal to the higher of the two.

Targeting an Enemy sets the Health percentages of both of you equal to the lower of the two (minimum of 40 / 30 / 20% of their Max Health).

Staff of the Master: Now sets both your Ally target and yourself to 100% health. Removes the minimum for Enemy targets and Roots them for the duration.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 175 / 200 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Время произнесения | 0.7 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="master-of-arms"></a>

## Мастер оружия (Master Of Arms)

### Q — Перезаряженный выстрел (Overcharged Shot)

<img src="../images/abilities/3684.webp" alt="Overcharged Shot" loading="lazy" width="80">

Выпустите молнию, которая при попадании в целевого противника раскалывается на 2 разряда: основной цели наносится 90 / 160 / 230 / 300 магического урона и стан на 1.4 / 1.6 / 1.8 / 2 сек, а целям, поражённым расколовшимися снарядами, — 100 магического урона и убывающее замедление на 40% на 1.5 сек.

<details><summary>Оригинал (EN)</summary>

Fire out a lightning that splits on target enemy into 2 bolts upon reaching its target, which inflicts 90 / 160 / 230 / 300 Magic Damage and a 1.4 / 1.6 / 1.8 / 2 second Stun to the main target, and 100 Magic Damage and a 40% Tapering Slow over 1.5 seconds to targets hit by the split projectiles.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 14 сек |
| Время произнесения | 0.6 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Кислотная бомба (Acid Bomb)

<img src="../images/abilities/3693.webp" alt="Acid Bomb" loading="lazy" width="80">

Бросьте в указанное место Кислотную бомбу, которая катится и распыляет кислоту, действующую 6 сек: она снижает броню на 1 / 2 / 3 / 4, накладывает замедление скорости передвижения на 11 / 14 / 17 / 20% и наносит 20 / 35 / 50 / 65 физического урона в секунду стоящим в ней врагам.

<details><summary>Оригинал (EN)</summary>

Lobs an Acid Bomb at the target location that rolls, spraying acid which lasts for 6 seconds that lowers Armor by 1 / 2 / 3 / 4, applies a 11 / 14 / 17 / 20% Movement Speed Slow, and deals 20 / 35 / 50 / 65 Physical Damage per second to enemies which stand in it.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 16 сек |
| Время произнесения | 0.5 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Улучшение оружия (Weapon Enhancement)

<img src="../images/abilities/3704.webp" alt="Weapon Enhancement" loading="lazy" width="80">

Бульдозер

Бульдозер добавляет 0 / 105 / 120 / 135 / 150 дальности атаки и 0 / 8 / 16 / 24 / 32 урона от атаки.

Гепард

Гепард снижает ваш урон от атаки по героям на 10% и увеличивает скорость атаки на 0 / 45 / 70 / 95 / 120.

Посох мастера одновременно даёт эффекты и Бульдозера, и Гепарда.

<details><summary>Оригинал (EN)</summary>

Bulldozer

Bulldozer adds 0 / 105 / 120 / 135 / 150 Attack Range and 0 / 8 / 16 / 24 / 32 Attack Damage.

Cheetah

Cheetah reduces your Attack Damage by 10% against heroes and increases Attack Speed by 0 / 45 / 70 / 95 / 120.

Staff of the Master simultaneously grants the effects of both Bulldozer and Cheetah.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 0.2 сек |
| Уровни изучения | 0 / 1 / 3 / 5 / 7 |
| Максимальный уровень | 5 |

### R — Зов мастера (Master's Call)

<img src="../images/abilities/3698.webp" alt="Master's Call" loading="lazy" width="80">

Примените на союзного героя или на себя щит, поглощающий 200 / 400 / 600 урона после снижений. Действует до 8 сек.

Независимо от щита, на 14 сек вы получаете 100 / 150 / 200 скорости атаки от Гепарда и дополнительные 40 / 50 / 60 урона от атаки от Бульдозера. В первые 6 сек вы также получаете убывающий бонус скорости передвижения 60 / 90 / 120.

Посох мастера вызывает несовершенства. Бонусы скорости атаки и урона от атаки от Зова мастера снижаются до 70% эффективности.

<details><summary>Оригинал (EN)</summary>

Target an ally hero or self to grant them a shield that absorbs 200 / 400 / 600 post-mitigation Damage. Lasts up to 8 seconds.

Independent of the shield, you gain 100 / 150 / 200 Attack Speed on Cheetah and an extra 40 / 50 / 60 Attack Damage on Bulldozer for 14 seconds. You also gain a tapering 60 / 90 / 120 Movement Speed bonus for the first 6 seconds.

Staff of the Master causes imperfections. The Attack Speed and Attack Damage bonuses from Master's Call drops to 70% effectiveness.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 125 / 150 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Время произнесения | 0.5 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="midas"></a>

## Мидас (Midas)

### Q — Золотой залп (Golden Salvo)

<img src="../images/abilities/1284.webp" alt="Golden Salvo" loading="lazy" width="80">

Бросьте 5 колб в указанном направлении.

Первое попадание колбы наносит 100 / 140 / 180 / 220 магического урона и накладывает -10% к скорости передвижения на 4 секунды. Каждая дополнительная колба наносит дополнительные 20 / 40 / 60 / 80 магического урона и -10% к скорости передвижения.

<details><summary>Оригинал (EN)</summary>

Throw 5 flasks in target direction.

The first flask impact deals 100 / 140 / 180 / 220 Magic Damage and inflicts -10% Movement Speed for 4 seconds. Each additional flask inflicts an additional 20 / 40 / 60 / 80 Magic Damage and -10% Movement Speed.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 115 / 130 / 145 |
| Перезарядка | 16 сек |
| Время произнесения | 0.2 сек |
| Радиус | 175 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Гордость льва (Lion's Pride)

<img src="../images/abilities/1295.webp" alt="Lion's Pride" loading="lazy" width="80">

Отправьте волну золотой энергии в указанную точку, исцеляя союзников на 30 / 60 / 90 / 120 здоровья при соприкосновении.

Гордость льва начинается с 75 / 120 / 165 / 210 урона. Каждый исцелённый союзник увеличивает их силу на 15 / 20 / 25 / 30 урона. В точке назначения они взрываются, нанося до 360 магического урона.

<details><summary>Оригинал (EN)</summary>

Send a wave of golden energy to target location, healing allies for 30 / 60 / 90 / 120 Health on contact.

Lion's Pride start with 75 / 120 / 165 / 210 damage. Each ally healed increases their power by 15 / 20 / 25 / 30 damage. At the destination, they explode, dealing up to 360 Magic Damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 95 / 105 / 115 / 125 |
| Перезарядка | 12 сек |
| Время произнесения | 0.25 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Элементальный перенос (Elemental Warp)

<img src="../images/abilities/1301.webp" alt="Elemental Warp" loading="lazy" width="80">

Перенесите себя сквозь пространство, переместившись в указанную точку. При отправлении и прибытии вокруг вас взрывается ударная волна.

Поражённые противники получают 75 / 105 / 135 / 165 магического урона за каждую ударную волну.

<details><summary>Оригинал (EN)</summary>

Carry yourself across space, warping to target location. Detonates a shockwave around you on departure and arrival.

Enemies hit will take 75 / 105 / 135 / 165 Magic Damage per shockwave.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 105 |
| Перезарядка | 15 сек |
| Время произнесения | 0.5 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Превращение (Transmute)

<img src="../images/abilities/1307.webp" alt="Transmute" loading="lazy" width="80">

Это умение можно улучшать на 4, 8 и 12 уровнях.

Уменьшает перезарядку «Золотого залпа» на 2 / 4 / 6 секунд, «Гордости льва» на 1 / 2 / 3 секунды и «Элементального переноса» на 2 / 3 / 4.

Наделяет каждую из ваших трёх базовых способностей реагентом на 4 секунды. Объединение реагентов на противнике наносит 100 / 175 / 250 магического урона, стан на 2 секунды и даёт вам 15 / 30 / 45 золота.

Посох мастера (Staff of the Master): можно активировать, чтобы Превратить героя на 2.5 секунды, давая ему 60% снижения урона и оглушая его на всё время действия. Если цель погибает, будучи Превращённой (кроме вас), вы получаете 40% награды золотом за неё.

<details><summary>Оригинал (EN)</summary>

This skill can be upgraded at levels 4, 8 and 12.

Decreases cooldown of Golden Salvo by 2 / 4 / 6 seconds, Lion's Pride by 1 / 2 / 3 seconds and Elemental Warp by 2 / 3 / 4.

Imbues each of your three basic abilities with a 4 second Reagent. Combining Reagents on an enemy will inflict 100 / 175 / 250 Magic Damage, a 2 second stun and grant you 15 / 30 / 45 Gold.

Staff of the Master: Can be activated to Transmute a hero for 2.5 seconds, granting it 60% damage reduction while stunning it for the duration. If the target dies while Transmuted (except you), gain 40% of their gold bounty.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 4 / 8 / 12 |
| Максимальный уровень | 3 |

<a id="monarch"></a>

## Монарх (Monarch)

### Q — Калечащая пыльца (Crippling Pollen)

<img src="../images/abilities/1312.webp" alt="Crippling Pollen" loading="lazy" width="80">

Поразите глаза врага калечащей пыльцой, накладывая на него мини-стан. Враг также обездвижен и подвержен молчанию в течение 1.5 / 2 / 2.5 / 3 секунд, а также получает до 110 / 150 / 190 / 230 магического урона за это время.

<details><summary>Оригинал (EN)</summary>

Assail an enemy's eyes with Crippling Pollen, Mini-stunning it. Enemy is also Immobilized, Silenced for 1.5 / 2 / 2.5 / 3 seconds and takes up to 110 / 150 / 190 / 230 Magic Damage over its duration.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 12 сек |
| Время произнесения | 0.7 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Monarch_Ability1` |

### W — Куколка (Chrysalis)

<img src="../images/abilities/1315.webp" alt="Chrysalis" loading="lazy" width="80">

Заключите союзного героя в куколку на 3 секунды, исцеляя его на 90 здоровья плюс 15 / 30 / 45 / 60 здоровья в секунду с уменьшением получаемого урона на 35 / 45 / 55 / 65%.

Цель обездвижена и разоружена, пока находится внутри куколки.

Способность можно активировать повторно, чтобы завершить эффект раньше.

<details><summary>Оригинал (EN)</summary>

Encase an allied hero in a chrysalis for 3 seconds, healing them for 90 Health plus 15 / 30 / 45 / 60 Health per second with a 35 / 45 / 55 / 65% Damage Reduction.

The target is immobilized and disarmed while inside the Chrysalis.

Ability can be activated again to end the effect early.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 105 / 110 / 115 |
| Перезарядка | 16 сек |
| Время произнесения | 0.6 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Monarch_Ability2` |

### E — Тлетворное облако (Noxious Cloud)

<img src="../images/abilities/1319.webp" alt="Noxious Cloud" loading="lazy" width="80">

Создайте расширяющееся Тлетворное облако в целевой точке на 6 секунд с начальным радиусом 250, увеличивающимся до 550, нанося 15 / 22 / 28 / 35 магического урона в секунду и накладывая замедление скорости передвижения 20 / 25 / 30 / 35% на вражеские существа.

Тлетворный ползун — это дополнительная способность, позволяющая вместо этого создавать до 1 / 2 / 2 / 3 вардов.

Использование этой способности переводит Тлетворного ползуна на ту же перезарядку, что и у этой способности.

<details><summary>Оригинал (EN)</summary>

Spawn an expanding Noxious Cloud at target location for 6 seconds with a starting 250 radius going up to 550, dealing 15 / 22 / 28 / 35 Magic Damage per second and applying a 20 / 25 / 30 / 35% Movement Speed Slow to enemy units.

Noxious Nightcrawler is a subability that enables the skill to spawn up to 1 / 2 / 2 / 3 Ward(s) instead.

Using this skill places Noxious Nightcrawler on the same cooldown as this skill.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 115 / 130 / 145 |
| Перезарядка | 14 сек |
| Время произнесения | 0.5 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Очищающий ветер (Cleansing Wind)

<img src="../images/abilities/1331.webp" alt="Cleansing Wind" loading="lazy" width="80">

Отправьте порыв ветра по пути, проходящему 1000 / 1150 / 1300 ед. Порыв снимает все дебаффы и станы с союзников и даёт им 50 / 75 / 100 бонусной скорости передвижения на 6 секунд.

Посох мастера увеличивает радиус до 900 и накладывает бафф, дающий вашим союзникам 100% снижения длительности стана и дебаффов на 3 секунды.

<details><summary>Оригинал (EN)</summary>

Send a gust in a path that travels 1000 / 1150 / 1300 units. The gust removes all Debuffs and Stuns from allies and grants them 50 / 75 / 100 bonus Movement Speed for 6 seconds.

Staff of the Master Increases the radius to 900 and applies a buff that gives your allies 100% stun and debuff reduction for 3 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 |
| Перезарядка | 85 сек / 77.5 сек / 70 сек |
| Время произнесения | 0.3 сек |
| Радиус | 50 / 50 / 50 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="monkey-king"></a>

## Царь обезьян (Monkey King)

### Q — Иллюзорный рывок (Illusive Dash)

<img src="../images/abilities/1342.webp" alt="Illusive Dash" loading="lazy" width="80">

Совершите рывок вперёд, нанося 15 / 30 / 45 / 60 + ваш урон от атаки противникам при столкновении.

Если Иллюзорный рывок поражает противника, он может совершить второй рывок в течение следующих 2 секунд.

Посох мастера (Staff of the Master) даёт третье применение Иллюзорного рывка, если первый рывок поражает противника.

<details><summary>Оригинал (EN)</summary>

Dash forward, dealing 15 / 30 / 45 / 60 + your Attack Damage to enemies on impact.

If Illusive Dash hits an enemy, he may perform a second dash within the next 2 seconds.

Staff of the Master grants a third Illusive Dash cast instance if the initial dash hits an enemy.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 |
| Перезарядка | 10 сек / 9 сек / 8 сек / 7 сек |
| Время произнесения | 1 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_MonkeyKing_Ability3_Buff` |

### W — Небесный прыжок (Heavenly Vault)

<img src="../images/abilities/1351.webp" alt="Heavenly Vault" loading="lazy" width="80">

Перепрыгните через юнита или здание, приземляясь на расстоянии 300/600 позади, отталкивая его назад, если это вражеский юнит. Вы можете совершить прыжок второй раз в течение 2.35 секунды.

Противники, которых перепрыгнули или которые находятся в зоне приземления, получают 100 / 150 / 200 / 250 физического урона (50% за каждое последующее применение) и затухающее замедление скорости передвижения на 20 / 40 / 60 / 80% на 2 секунды.

Посох мастера (Staff of the Master) даёт 1 дополнительное применение прыжка и позволяет этой способности также выбирать целью деревья.

<details><summary>Оригинал (EN)</summary>

Vault over a unit or a building, landing 300/600 distance behind while pushing it back if it is an enemy unit. You may vault a second time within 2.35 seconds.

Enemies that are Vaulted or in the landing area receive 100 / 150 / 200 / 250 Physical Damage (50% per subsequent instance) and a tapering 20 / 40 / 60 / 80% Movement Speed Slow for 2 seconds.

Staff of the Master grants 1 extra Vault cast instance, and allows this ability to target trees as well.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 120 |
| Перезарядка | 8 сек |
| Время произнесения | 0.4 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Удар Вань Цзиня (Wan Jin Slam)

<img src="../images/abilities/1364.webp" alt="Wan Jin Slam" loading="lazy" width="80">

Ударьте по земле перед собой, поднимая небольшой камень. Ближайших противников подбросит в воздух на 0.5 секунды, и они получат 70 / 100 / 130 / 160 магического урона.

Через 2 секунды камень схлопывается, снова подбрасывая ближайших противников в воздух и нанося тот же урон.

Вы можете совершить Небесный прыжок на камне, как если бы он был зданием.

<details><summary>Оригинал (EN)</summary>

Slam the ground in front of you, raising a small rock. Nearby enemies will be launched into the air for 0.5 seconds and take 70 / 100 / 130 / 160 Magic Damage.

After 2 seconds, the rock implodes, again launching nearby enemies into the air and dealing the same damage.

You may Heavenly Vault on the rock as if it were a building.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 |
| Перезарядка | 13 сек / 11 сек / 9 сек / 7 сек |
| Время произнесения | 0.2 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Летающее облако (Flying Nimbus)

<img src="../images/abilities/1369.webp" alt="Flying Nimbus" loading="lazy" width="80">

Запрыгните на своё верное Летающее облако, дающее вам бонус 10 / 20 / 30% к скорости передвижения и 3 / 5 / 7 регенерации маны.

Рассеивается и уходит в перезарядку, когда вы получаете урон от героев.

<details><summary>Оригинал (EN)</summary>

Jump upon your trusty Flying Nimbus, granting you 10 / 20 / 30% bonus Movement Speed and 3 / 5 / 7 Mana Regeneration.

Dissipates and goes on cooldown when you take hero damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 5 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="moon-queen"></a>

## Лунная королева (Moon Queen)

### Q — Лунный луч (Moon Beam)

<img src="../images/abilities/1373.webp" alt="Moon Beam" loading="lazy" width="80">

Призывает силу луны, чтобы поразить противника, нанося 75 / 150 / 225 / 300 магического урона и оглушая на 1 сек.

<details><summary>Оригинал (EN)</summary>

Call upon the power of the moon to strike an enemy, dealing 75 / 150 / 225 / 300 Magic Damage and stunning for 1 second.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 95 / 100 / 105 / 110 |
| Перезарядка | 6 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Множественный удар (Multi-Strike)

<img src="../images/abilities/1374.webp" alt="Multi-Strike" loading="lazy" width="80">

Ваши атаки отскакивают до 1 / 2 / 3 / 5 раз. Каждый отскок наносит на 25% меньше урона за отскок или на 50% меньше урона, если попадает по строению. Они не могут отскочить к уже поражённому юниту.

Переключите, чтобы воздействовать только на вражеских героев.

<details><summary>Оригинал (EN)</summary>

Your attacks bounce up to 1 / 2 / 3 / 5 times. Each bounce deals 25% less damage per bounce, or 50% less damage if it hits a building. They cannot bounce to a previously hit unit.

Toggle to affect only enemy heroes.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1 сек |
| Радиус | 500 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Лунное сияние (Lunar Glow)

<img src="../images/abilities/1375.webp" alt="Lunar Glow" loading="lazy" width="80">

Увеличивает ваше ночное зрение на 800 и дарует ближайшим союзным дальнобойным юнитам ауру 5 / 10 / 15 / 20% базового урона. Ночью бонус базового урона повышается до 15 / 20 / 25 / 30%.

Переключите, чтобы воздействовать только на ближайших союзных дальнобойных героев.

<details><summary>Оригинал (EN)</summary>

Increases your night vision by 800 and provides a 5 / 10 / 15 / 20% Base damage aura to nearby allied ranged units. At night, the Base Damage bonus is increased to 15 / 20 / 25 / 30%.

Toggle to affect only nearby allied ranged heroes.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Лунный финал (Moon Finale)

<img src="../images/abilities/1377.webp" alt="Moon Finale" loading="lazy" width="80">

Высвобождает гнев луны, включая ночное время на 6 / 8 / 10 сек и поражая случайных противников вокруг вас 5 / 8 / 11 Лунными лучами, максимум до 4 лучей по одной цели.

Лунные лучи наносят 200 / 250 / 300 магического урона за попадание, но не оглушают.

Посох мастера увеличивает число Лунных лучей до 6 / 12 / 18, повышает максимум попаданий по цели до 6 / 9 / 12, сокращает время между лучами, добавляет мини-оглушение и снижает перезарядку до 90 сек.

<details><summary>Оригинал (EN)</summary>

Unleash the moon's wrath by enabling night time for 6 / 8 / 10 seconds and striking random enemies around you with 5 / 8 / 11 Moon Beams, up to a maximum of 4 beams per target.

Moon beams deal 200 / 250 / 300 Magic Damage per hit but do not stun.

Staff of the Master increases the Moon Beam count to 6 / 12 / 18, increases the max hits per target to 6 / 9 / 12, reduces the time between beams, adds a Mini-Stun, and reduces cooldown to 90 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 200 / 250 |
| Перезарядка | 160 сек / 140 сек / 120 сек |
| Время произнесения | 1 сек |
| Радиус | 700 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="moraxus"></a>

## Мораксус (Moraxus)

### Q — Землетрясение (Quake)

<img src="../images/abilities/1382.webp" alt="Quake" loading="lazy" width="80">

Сотрясите землю под собой, нанося 100 / 150 / 200 / 250 магического урона ближайшим вражеским юнитам и оглушая их на 1.75 / 2 / 2.25 / 2.5 сек.

<details><summary>Оригинал (EN)</summary>

Shake the ground beneath you, dealing 100 / 150 / 200 / 250 Magic Damage to nearby enemy units and stunning them for 1.75 / 2 / 2.25 / 2.5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 105 / 120 / 135 |
| Перезарядка | 12 сек |
| Время произнесения | 0.5 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Магический щит (Arcane Shield)

<img src="../images/abilities/1383.webp" alt="Arcane Shield" loading="lazy" width="80">

Даёт 0 / 2 / 4 / 6 / 8 брони.

В течение следующих 2.5 сек поглощает способность или снаряд, основанный на способности, направленный на вас. Если что-то успешно поглощено, вы получаете 0 / 15 / 20 / 25 / 30% бонуса ко всему наносимому урону, 0 / 200 скорости передвижения и 0 / 40 / 60 / 80 / 100% сопротивления замедлению на 7 сек.

<details><summary>Оригинал (EN)</summary>

Grants 0 / 2 / 4 / 6 / 8 Armor.

Absorb an ability or ability-based projectile targeted against you in the next 2.5 seconds. If something is successfully absorbed, gain a 0 / 15 / 20 / 25 / 30% Bonus to All Damage dealt, 0 / 200 Movement Speed and 0 / 40 / 60 / 80 / 100% Slow Resistance for 7 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 24 сек / 24 сек / 21 сек / 18 сек / 15 сек |
| Уровни изучения | 0 / 1 / 3 / 5 / 7 |
| Максимальный уровень | 5 |
| Накладывает эффекты | `State_Moraxus_Ability2_Buff` |

### E — Больше топоров (More Axes)

<img src="../images/abilities/1386.webp" alt="More Axes" loading="lazy" width="80">

Метните топор в выбранном направлении, нанося 0 / 30 / 40 / 50 / 60 + 0 / 3 / 4 / 5 / 6% от макс. здоровья цели в виде магического урона и накладывая на первого поражённого противника суммируемое замедление скорости передвижения на -15%. Если цель поражена четырьмя топорами, она обездвиживается на 1.5 сек.

Максимум 0 / 2 / 3 / 4 / 5 топоров, которые восстанавливаются каждые 5 сек.

<details><summary>Оригинал (EN)</summary>

Hurl an axe in a targeted direction, dealing 0 / 30 / 40 / 50 / 60 + 0 / 3 / 4 / 5 / 6% of target's Max Health in Magic Damage and applying a stacking -15% Movement Speed to the first enemy it hits. If a target is hit with four axes, it is immobilized for 1.5 seconds.

Maximum of 0 / 2 / 3 / 4 / 5 axes that refresh every 5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 25 |
| Перезарядка | 1.5 сек |
| Радиус | 60 |
| Заряды | 2 |
| Уровни изучения | 0 / 1 / 3 / 5 / 7 |
| Максимальный уровень | 5 |
| Накладывает эффекты | `State_Moraxus_Ability3_Slow` |

### R — Матракса (Matraxe)

<img src="../images/abilities/1391.webp" alt="Matraxe" loading="lazy" width="80">

Создайте защитную матрицу, которая становится сильнее в присутствии врагов. Она начинает с 200 / 300 / 400 здоровья и растёт на 20 / 25 / 30 здоровья в секунду за каждого ближайшего вражеского героя, вплоть до 400 / 600 / 800 здоровья, и поглощает получаемый урон.

Спустя 10 сек или при повторном применении щит взрывается, нанося магический урон, равный его здоровью (минимум 200 / 300 / 400 урона).

Посох мастера: пока активна Матракса, каждые 0.25 сек вокруг вас вылетают топоры способности «Больше топоров».

<details><summary>Оригинал (EN)</summary>

Create a defensive matrix that grows stronger in the presence of enemies. It starts with 200 / 300 / 400 health and grows by 20 / 25 / 30 health per second for each nearby enemy hero up to 400 / 600 / 800 health and absorbs incoming damage.

The shield detonates for Magic Damage equal to its health after 10 seconds or when this ability is activated again for a minimum of 200 / 300 / 400 damage.

Staff of the Master: Shoots More Axes every 0.25 seconds around you while Matraxe is active.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 150 / 200 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Радиус | 400 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Moraxus_Ability4` |

<a id="myrmidon"></a>

## Мирмидон (Myrmidon)

### Q — Поле водорослей (Weed Field)

<img src="../images/abilities/1396.webp" alt="Weed Field" loading="lazy" width="80">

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

<img src="../images/abilities/1401.webp" alt="Magic Carp" loading="lazy" width="80">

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

<img src="../images/abilities/1407.webp" alt="Wave Form" loading="lazy" width="80">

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

<img src="../images/abilities/1413.webp" alt="Forced Evolution" loading="lazy" width="80">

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

<a id="night-hound"></a>

## Ночной пёс (Night Hound)

### Q — Дымовая бомба (Smoke Bomb)

<img src="../images/abilities/3151.webp" alt="Smoke Bomb" loading="lazy" width="80">

Бросает дымовую бомбу в указанную точку, действующую 4 / 4.5 / 5 / 5.5 секунды.

Враги в дыму получают молчание, имеют 40 / 50 / 60 / 70% шанс промаха и -25% скорости передвижения.

<details><summary>Оригинал (EN)</summary>

Throw a Smoke Bomb at target location that lasts for 4 / 4.5 / 5 / 5.5 seconds.

Enemies in the smoke are Silenced, have a 40 / 50 / 60 / 70% Miss chance and -25% Movement Speed.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 / 80 / 85 / 90 |
| Перезарядка | 21 сек / 19 сек / 17 сек / 15 сек |
| Время произнесения | 1 сек |
| Радиус | 325 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_NightHound_Ability1` |

### W — Наскок (Pounce)

<img src="../images/abilities/3154.webp" alt="Pounce" loading="lazy" width="80">

Телепортируется за спину юнита, атакуя с дополнительным физическим уроном 25 / 50 / 75 / 100, если это враг.

Посох мастера (Staff of the Master): даёт 2 заряда и позволяет Наскоку также нацеливаться на область, атакуя всех врагов в радиусе 300 и автоматически срабатывая Ударом в спину.

<details><summary>Оригинал (EN)</summary>

Teleport behind a unit, attacking with bonus 25 / 50 / 75 / 100 Physical Damage if it's an enemy.

Staff of the Master: grants 2 charges and allows Pounce to target an area as well, attacking all enemies within 300 radius and triggering Backstab automatically.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 14 сек / 11 сек / 8 сек / 5 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Удар в спину (Backstab)

<img src="../images/abilities/3155.webp" alt="Backstab" loading="lazy" width="80">

Добавляет 30 / 60 / 90 / 120% Ловкости к вашей атаке как урон при атаке со спины.

<details><summary>Оригинал (EN)</summary>

Adds 30 / 60 / 90 / 120% of Agility to your attack as damage when attacking from behind.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Невидимость (Invisibility)

<img src="../images/abilities/3156.webp" alt="Invisibility" loading="lazy" width="80">

Даёт 6 / 12 / 18 Ловкости и постоянную скрытность со временем исчезновения 4 / 3.25 / 2.5 секунды.

Получение молчания разрушает скрытность. Эту способность можно улучшать на уровнях 1, 6 и 11.

<details><summary>Оригинал (EN)</summary>

Grants 6 / 12 / 18 Agility and permanent stealth with a 4 / 3.25 / 2.5 second fade time.

Getting silenced will break stealth. This skill can be upgraded at levels 1, 6 and 11.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |
| Уровни изучения | 1 / 6 / 11 |
| Максимальный уровень | 3 |

<a id="nomad"></a>

## Номад (Nomad)

### Q — Песчаная буря (Sandstorm)

<img src="../images/abilities/3160.webp" alt="Sandstorm" loading="lazy" width="80">

Окутывает вас Песчаной бурей на 4 сек, давая всем союзникам поблизости 8 / 12 / 16 / 20% скорости передвижения и невидимость с временем проявления 0.5 сек. Враги теряют -15 / -20 / -25 / -30% скорости передвижения.

<details><summary>Оригинал (EN)</summary>

Envelop yourself in a Sandstorm for 4 seconds, granting all Allies within 8 / 12 / 16 / 20% Movement Speed and invisibility with a 0.5 second fade time. Enemies lose -15 / -20 / -25 / -30% Movement Speed.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 |
| Перезарядка | 18 сек / 16 сек / 14 сек / 12 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Nomad_Ability1_Allies` |

### W — Миражный удар (Mirage Strike)

<img src="../images/abilities/3165.webp" alt="Mirage Strike" loading="lazy" width="80">

Даёт Точный удар и Миражный удар, перезарядка которых сбрасывается при гибели ближайшего врага.

- Точный удар: совершает рывок к целевому врагу со скоростью передвижения 600, нанося 80 / 120 / 160 / 200 бонусного урона от атаки и добавляя 20 / 40 / 60 / 80 скорости атаки на 3 сек при попадании.

- Миражный удар: отправляет иллюзию к целевому врагу, пока вы становитесь невидимым на 3 сек, нанося 40 / 60 / 80 / 100 бонусного урона от атаки при попадании.

Посох мастера: даёт Номаду/иллюзии иммунитет к магии и увеличивает длительность баффов, накладываемых на Номада. Также позволяет Номаду телепортироваться к иллюзии Миражного удара.

<details><summary>Оригинал (EN)</summary>

Grants True Strike and Mirage Strike, which have their cooldowns reset upon a nearby enemy death.

- True Strike: Charge at target enemy with 600 Movement Speed, dealing 80 / 120 / 160 / 200 Bonus Attack Damage and adding 20 / 40 / 60 / 80 Attack Speed for 3 seconds on impact.

- Mirage Strike: Send an illusion at target enemy while you go invisible for 3 seconds, dealing 40 / 60 / 80 / 100 Bonus Attack Damage on impact.

Staff of the Master: grants Magic Immunity to Nomad/the illusion and increases the duration of the buffs provided to Nomad. Also allows Nomad to teleport to the Mirage Strike illusion.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 |
| Перезарядка | 16 сек / 14 сек / 12 сек / 10 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Странник (Wanderer)

<img src="../images/abilities/3179.webp" alt="Wanderer" loading="lazy" width="80">

Даёт вашей следующей атаке критический удар до 1.3 / 1.6 / 1.9 / 2.2×, в зависимости от количества зарядов (до 100). Атака крипов тратит только половину зарядов.

Вы получаете заряд за каждые 10 единиц пройденного расстояния. Если у вас меньше 20 зарядов, атака даёт 25.

<details><summary>Оригинал (EN)</summary>

Grants your next attack a critical of up to 1.3 / 1.6 / 1.9 / 2.2x, based on the number of charges of up to a 100. Attacking creeps only spends half the charges.

You gain a charge for every 10 distance traveled. If you have less than 20 charges, attacking grants 25.

</details>

| Параметр | Значение |
| --- | --- |
| Заряды | 100 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Контрудар на острие (Edge Counter)

<img src="../images/abilities/3181.webp" alt="Edge Counter" loading="lazy" width="80">

Входит в состояние вознесения на 1 сек. Если в этом состоянии вас поражает атака или заклинание, вы контратакуете мощной ударной волной, нанося стан на 2 сек и 250 / 450 / 650 магического урона.

Снимает оглушения и дебаффы, когда выпускается ударная волна.

Когда состояние вознесения истекает, вы получаете 25% снижения урона на 5 сек; оно увеличивается на 5% за каждый снятый дебафф.

<details><summary>Оригинал (EN)</summary>

Enter a state of ascension for 1 second. If struck by an attack or spell during this state, counterattack with a massive shockwave, inflicting 2 seconds Stun and 250 / 450 / 650 Magic Damage.

Dispels stuns and debuffs when the shockwave is released.

Gain 25% Damage Reduction for 5 seconds when the state of ascension expires, increased by 5% for each debuff purged.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 125 / 150 |
| Перезарядка | 60 сек / 50 сек / 40 сек |
| Радиус | 200 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="nymphora"></a>

## Нимфора (Nymphora)

### Q — Нестабильный стручок (Volatile Pod)

<img src="../images/abilities/1420.webp" alt="Volatile Pod" loading="lazy" width="80">

Создайте в целевой точке нестабильный стручок, набирающий силу в течение 3 секунд и взрывающийся по истечении времени или при повторной активации, нанося урон врагам и исцеляя союзников.

Наносит 40 + 30 / 50 / 70 / 90 магического урона за каждую секунду роста, исцеляя при этом союзников на такое же значение.

<details><summary>Оригинал (EN)</summary>

Spawn a Volatile Pod at target location that grows in power for 3 seconds, exploding at the end or by activating it again, damaging enemies and healing allies.

Deals 40 + 30 / 50 / 70 / 90 Magic Damage per second of growth, while also healing allies for the same amount.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 140 / 150 / 160 / 170 |
| Перезарядка | 14 сек |
| Время произнесения | 1 сек |
| Радиус | 425 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Рвение Нимфоры (Nymphora's Zeal)

<img src="../images/abilities/1423.webp" alt="Nymphora's Zeal" loading="lazy" width="80">

Выпускает огонёк в указанном направлении, который затем возвращается к вам, нанося 50 / 80 / 110 / 140 магического урона и оглушая на 1 / 1.1 / 1.2 / 1.3 сек каждый раз, когда огонёк касается вражеских юнитов.

<details><summary>Оригинал (EN)</summary>

Shoot forth a wisp in target direction which will then return back to you, dealing 50 / 80 / 110 / 140 Magic Damage and stunning for 1 / 1.1 / 1.2 / 1.3 seconds each time the wisp touches enemy units.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 120 / 135 / 150 / 165 |
| Перезарядка | 15 сек |
| Время произнесения | 0.65 сек |
| Радиус | 120 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Благодать нимфы (Grace of the Nymph)

<img src="../images/abilities/1426.webp" alt="Grace of the Nymph" loading="lazy" width="80">

Благословляет союзника своей благодатью, восстанавливая 85 / 160 / 230 / 300 маны в течение 3 сек и даруя 100 скорости передвижения на время действия.

Прекращается при получении урона от вражеских юнитов, управляемых игроком.

<details><summary>Оригинал (EN)</summary>

Bless an ally with your grace, restoring 85 / 160 / 230 / 300 Mana over 3 seconds and granting 100 Movement Speed for the duration.

Expires upon taking Damage from enemy player-controlled units.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 25 / 40 / 55 / 70 |
| Перезарядка | 19 сек / 17 сек / 15 сек / 13 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Телепортация (Teleport)

<img src="../images/abilities/1429.webp" alt="Teleport" loading="lazy" width="80">

Произносите заклинание 5 сек, чтобы телепортироваться в указанную точку вместе с ближайшими 1 / 2 / 3 союзными героями.

Посох мастера сокращает время применения до 3.5 сек, увеличивает число телепортируемых героев до 3 / 4 / 5 и радиус телепортации, а при завершении произнесения автоматически применяет «Взрывной стручок», «Благодать нимфы» и 4 срабатывания «Рвения Нимфоры» (только оглушение) в радиусе 600 от указанной вами точки.

<details><summary>Оригинал (EN)</summary>

Channel for 5 seconds to teleport to target location with the nearest 1 / 2 / 3 allied heroes.

Staff of the Master reduces cast time to 3.5 seconds, increases the number of teleported heroes to 3 / 4 / 5 & teleport radius, and automatically casts Volatile Pod, Grace of the Nymph and 4 instances of Nymphora's Zeal (stun only) in a 600 radius of your targeted location when the channel finishes.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 120 / 180 / 240 |
| Перезарядка | 100 сек / 85 сек / 70 сек |
| Радиус | 250 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="ophelia"></a>

## Офелия (Ophelia)

### Q — Гнев природы (Nature's Wrath)

<img src="../images/abilities/1439.webp" alt="Nature's Wrath" loading="lazy" width="80">

Обрушьте Гнев природы на вражеского юнита, накладывая на него на 5 сек убывающее замедление скорости передвижения на 16 / 19 / 22 / 25% и усиление получаемого урона на 16 / 19 / 22 / 25%.

<details><summary>Оригинал (EN)</summary>

Unleash Nature's Wrath on an enemy unit, applying a tapering 16 / 19 / 22 / 25% Movement Speed Slow and 16 / 19 / 22 / 25% Damage Amplification to them for 5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 / 90 / 105 / 120 |
| Перезарядка | 14 сек / 13 сек / 12 сек / 11 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Ophelia_Ability1_Enemy` |

### W — Суд Офелии (Ophelia's Judgment)

<img src="../images/abilities/1442.webp" alt="Ophelia's Judgment" loading="lazy" width="80">

Совершите суд над целевым юнитом. Если цель — союзник, телепортируйте его на базу вашей команды через 5.5 / 5 / 4.5 / 4 сек; юнитов, которых вы контролируете, телепортирует мгновенно. Если цель — противник, нанесите 90 / 160 / 230 / 300 магического урона.

Если применить на себя, спустя 3 сек все её миньоны телепортируются к ней.

Нельзя использовать на линейных крипах, но можно телепортировать дружественных осадных юнитов в безопасное место.

<details><summary>Оригинал (EN)</summary>

Judge a target unit. If the target is an ally, teleport them back to your team's base after 5.5 / 5 / 4.5 / 4 seconds, instantly teleport units you control. If the target is an enemy, deal 90 / 160 / 230 / 300 Magic Damage.

If cast on herself, teleports all her minions next to her after 3 seconds.

Cannot be used on lane creeps, but can teleport friendly siege units to safety.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 115 / 130 / 145 |
| Перезарядка | 16 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Ophelia_Ability2` |

### E — Командование (Command)

<img src="../images/abilities/1444.webp" alt="Command" loading="lazy" width="80">

Возьмите нейтрального юнита под постоянное Командование. Вы можете одновременно контролировать 1 / 1 / 2 / 3 юнитов.

Юниты, которых вы контролируете таким образом, имеют минимальное базовое макс. здоровье 600 / 700 / 800 / 900, а также бонус: 0 / 60 / 90 / 120 макс. здоровья, 15 / 20 / 25 / 30 скорости передвижения, 25 / 50 / 75 / 100 макс. маны и 0.5 / 1 / 1.5 / 2 регенерации маны в секунду.

У вас может быть максимум 1 / 1 / 2 / 3 зарядов; 1 заряд восстанавливается каждые 24 / 21 / 18 / 15 сек.

Посох мастера позволяет контролировать Древних, и они получают полный бонус скорости передвижения от Командования.

<details><summary>Оригинал (EN)</summary>

Take Command of a neutral unit permanently. You can control 1 / 1 / 2 / 3 units simultaneously.

The units you control this way have a minimum Base Max Health of 600 / 700 / 800 / 900, and a bonus of 0 / 60 / 90 / 120 Max Health, 15 / 20 / 25 / 30 Movement Speed, 25 / 50 / 75 / 100 Max Mana, and 0.5 / 1 / 1.5 / 2 Mana Regeneration per second.

You can have a maximum of 1 / 1 / 2 / 3 charges, gaining 1 every 24 / 21 / 18 / 15 seconds.

Staff of the Master allows you to control Ancients, and they receive the full Movement Speed bonus from Command.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 95 / 100 / 105 / 110 |
| Перезарядка | 0 сек |
| Время произнесения | 0.8 сек |
| Заряды | 1 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Прикосновение Офелии (Ophelia's Touch)

<img src="../images/abilities/1448.webp" alt="Ophelia's Touch" loading="lazy" width="80">

Призовите могущественную успокаивающую магию, исцеляя всех союзных героев на 250 / 350 / 450 здоровья, а юнитов под вашим контролем — на 600 / 900 / 1200.

<details><summary>Оригинал (EN)</summary>

Conjure powerful soothing magic, healing all allied heroes for 250 / 350 / 450 Health and 600 / 900 / 1200 to units you control.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 300 / 400 |
| Перезарядка | 120 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="pandamonium"></a>

## Пандамоний (Pandamonium)

### Q — Шквал (Flurry)

<img src="../images/abilities/1454.webp" alt="Flurry" loading="lazy" width="80">

Обрушьте сокрушительные атаки на всех врагов перед собой, нанося ваш урон от атаки плюс 15 / 25 / 35 / 45% базового урона. Вы и ваши цели отталкиваются вперёд на 100 ед. Разрушает деревья.

Заряд восстанавливается каждые 3 секунды. Максимум 1 / 2 / 3 / 4 заряда.

Посох мастера: максимум зарядов увеличен до 2 / 3 / 4 / 5, время восстановления заряда сокращено до 2.3 секунды. Срабатывания по вражеским юнитам от Шквала теперь засчитываются как настоящая автоатака.

<details><summary>Оригинал (EN)</summary>

Unleash devastating attacks on all enemies in front of you, dealing your Attack Damage plus 15 / 25 / 35 / 45% Base Damage. You and your targets are Pushed Forward 100 Units. Destroys trees.

A charge is refreshed every 3 seconds. Maximum of 1 / 2 / 3 / 4 charges.

Staff of the Master: Max charges increased to 2 / 3 / 4 / 5, charge refresh time reduced to 2.3 seconds. Procs on enemy units from Flurry now count as a real autoattack.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 30 |
| Перезарядка | 0 сек |
| Радиус | 200 |
| Заряды | 1 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Щелчок (Flick)

<img src="../images/abilities/1460.webp" alt="Flick" loading="lazy" width="80">

Прыгните к противнику и подбросьте его в воздух за свою спину, нанеся 20 физического урона и наложив -2 / -4 / -6 / -8 к броне и затухающее замедление скорости передвижения на -20 / 30 / 40 / 50% на 6 секунд.

<details><summary>Оригинал (EN)</summary>

Leap to an enemy and flick him in the air behind you, dealing 20 Physical Damage and applying -2 / -4 / -6 / -8 Armor and a tapering -20 / 30 / 40 / 50% Movement Speed for 6 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 |
| Перезарядка | 16 сек / 15 сек / 14 сек / 13 сек |
| Время произнесения | 0.65 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Pandamonium_Ability2_Slow` |

### E — Пушечное ядро (Cannon Ball)

<img src="../images/abilities/1470.webp" alt="Cannon Ball" loading="lazy" width="80">

Прыгните в указанную точку, нанеся 100 / 175 / 250 / 325 физического урона ближайшим противникам и оглушив их на 1.5 / 1.75 / 2 / 2.25 сек.

<details><summary>Оригинал (EN)</summary>

Jump to target location, dealing 100 / 175 / 250 / 325 Physical Damage to nearby enemies and stunning them for 1.5 / 1.75 / 2 / 2.25 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 90 / 95 / 100 |
| Перезарядка | 14 сек |
| Время произнесения | 0.2 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Удар в лицо (Face Smash)

<img src="../images/abilities/1473.webp" alt="Face Smash" loading="lazy" width="80">

Выведите из строя вражеского юнита и жестоко избейте его, оглушив на 4.5 секунды и атаковав его 5 раз с 30 / 75 / 120% бонусного базового урона.

Вы получаете на 50% меньше урона, пока наносите эти 5 ударов.

<details><summary>Оригинал (EN)</summary>

Disable an enemy unit and beat them senselessly, Stunning them for 4.5 seconds and attacking them 5 times with 30 / 75 / 120% bonus Base Damage.

You take 50% less damage while unleashing the 5 hits.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 150 / 200 |
| Перезарядка | 100 сек / 90 сек / 80 сек |
| Время произнесения | 0.35 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Pandamonium_Ability4` |

<a id="parasite"></a>

## Паразит (Parasite)

### Q — Пиявка (Leech)

<img src="../images/abilities/4145.webp" alt="Leech" loading="lazy" width="80">

Высасывает сущность противника, нанося 90 / 150 / 210 / 270 магического урона и похищая 50 / 75 / 100 / 125 скорости передвижения на 4 сек.

<details><summary>Оригинал (EN)</summary>

Leech the essence of an enemy, dealing 90 / 150 / 210 / 270 Magic Damage and stealing 50 / 75 / 100 / 125 Movement Speed for 4 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 70 / 85 / 100 / 115 |
| Перезарядка | 9 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Parasite_Ability1_Enemy` |

### W — Вселение (Infest)

<img src="../images/abilities/4149.webp" alt="Infest" loading="lazy" width="80">

Берёт под контроль целевого крипа и прячется внутри него, даруя ему 20 / 40 / 60 / 80 скорости атаки, урон в размере 2 / 3 / 4 / 5 × уровня Паразита и 25 / 50 / 75 / 100 скорости передвижения.

Юнит теряет 2.25 / 1.5 / 0.75 / 0% своего макс. здоровья в секунду и получает +20% урона от вражеских юнитов, управляемых игроком.

Может убить контролируемого крипа и исцелить Паразита на 30 / 40 / 50 / 60% его текущего здоровья.

Имеет минимальную перезарядку 3 сек при выходе из заражённого крипа.

Посох мастера: позволяет вам брать под контроль древних.

<details><summary>Оригинал (EN)</summary>

Take control of target creep and hide yourself within, granting it 20 / 40 / 60 / 80 Attack Speed, 2 / 3 / 4 / 5 times Parasite's level in Damage, and 25 / 50 / 75 / 100 Movement Speed.

The unit loses 2.25 / 1.5 / 0.75 / 0% of its Max Health per second and receives +20% Damage from player-controlled enemy units.

Can kill the controlled creep and heal Parasite for 30 / 40 / 50 / 60% of its current Health.

Has a minimum cooldown of 3 seconds when leaving an infested creep.

Staff of the Master: Allows you to control ancients.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 30 сек |
| Время произнесения | 0.5 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Истощающий яд (Draining Venom)

<img src="../images/abilities/4156.webp" alt="Draining Venom" loading="lazy" width="80">

Атаки и способности по юнитам, не являющимся боссами, накладывают на них «Истощающий яд», снижая весь урон, получаемый от них, и увеличивая весь урон, наносимый вами по ним, на 6 / 12 / 18 / 24%.

«Истощающий яд» также накладывается, когда вы атакуете цель юнитом, в которого вселились, или применяете по цели способность.

<details><summary>Оригинал (EN)</summary>

Attacks and abilities against non-Boss units inflicts them with Draining Venom, reducing all damage taken from it and increasing all damage dealt to it by you by 6 / 12 / 18 / 24%.

Draining Venom is also applied when you attack a target with a unit you Infest, or if you use an ability on a target.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Parasite_Ability3` |

### R — Лицехват (Facehug)

<img src="../images/abilities/4158.webp" alt="Facehug" loading="lazy" width="80">

Прыгает к целевому противнику, обменивая ваши дебаффы на его баффы, нанося 250 / 400 / 550 магического урона и накладывая на него молчание на 2 / 3 / 4 сек.

<details><summary>Оригинал (EN)</summary>

Leap to target enemy, swapping your Debuffs for their Buffs, dealing 250 / 400 / 550 Magic Damage and applying a 2 / 3 / 4 second Silence to it.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 125 / 150 / 175 |
| Перезарядка | 55 сек / 40 сек / 25 сек |
| Время произнесения | 0.7 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Parasite_Ability4` |

<a id="pearl"></a>

## Перл (Pearl)

### Q — Удушение (Asphyxiate)

<img src="../images/abilities/1479.webp" alt="Asphyxiate" loading="lazy" width="80">

Запустите пузырь в юнита. Если цель — союзник, он снимает с неё все дебаффы. Если цель — противник, он снимает баффы, наносит 40 магического урона и накладывает замедление скорости передвижения на 80% на 0.6 секунды.

Через 1.5 секунды он взрывается и снова снимает все баффы, нанося 80 / 120 / 160 / 200 магического урона и накладывая замедление скорости передвижения на 80% на всех вражеских юнитов в радиусе 400 на 0.6 / 0.9 / 1.2 / 1.5 секунды.

<details><summary>Оригинал (EN)</summary>

Launch a bubble at a unit. If the target is an ally, it removes all Debuffs from it. If the target is an enemy, it removes Buffs, deals 40 Magic Damage and applies an 80% Movement Speed slow for 0.6 seconds.

After 1.5 seconds, it explodes and removes all Buffs again, dealing 80 / 120 / 160 / 200 Magic Damage and applying an 80% Movement Speed slow to all enemy units within 400 radius for 0.6 / 0.9 / 1.2 / 1.5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 10 сек |
| Время произнесения | 0.8 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Вихревой пузырь (Whirlbubble)

<img src="../images/abilities/1485.webp" alt="Whirlbubble" loading="lazy" width="80">

Бросьте пузырь в выбранном направлении, увлекая за собой всех вражеских героев. В конце пузырь взрывается, нанося 90 / 150 / 210 / 270 магического урона в радиусе 275.

<details><summary>Оригинал (EN)</summary>

Throw a bubble in target direction, dragging all enemy heroes with it. The bubble explodes at the end dealing 90 / 150 / 210 / 270 Magic Damage in a 275 radius.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 15 сек |
| Время произнесения | 0.7 сек |
| Радиус | 275 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Успокаивающее присутствие (Soothing Presence)

<img src="../images/abilities/1490.webp" alt="Soothing Presence" loading="lazy" width="80">

Даёт 1.2 / 1.6 / 2.0 / 2.4 регенерации здоровья ближайшим союзным героям за каждого ближайшего союзного героя.

Активируйте, чтобы мгновенно исцелить всех ближайших союзников на 100 / 150 / 200 / 250 здоровья, но потерять пассивный эффект на время перезарядки.

<details><summary>Оригинал (EN)</summary>

Provides 1.2 / 1.6 / 2.0 / 2.4 Health Regeneration to nearby allied heroes for each nearby allied hero.

Activate to immediately heal all nearby allies for 100 / 150 / 200 / 250 Health, but lose the passive effect for the duration of the cooldown.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 70 / 80 / 90 / 100 |
| Перезарядка | 25 сек |
| Радиус | 600 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Сохранение (Preservation)

<img src="../images/abilities/1496.webp" alt="Preservation" loading="lazy" width="80">

Оттолкните ближайших врагов, оглушая их на 1 секунду. Создайте область для ваших союзников, которая уменьшает весь входящий урон от врагов с другой стороны на 45 / 60 / 75%. Уменьшение урона также действует, если ваш союзник снаружи, а вражеский герой внутри пузыря.

При применении исцеляет союзников на 150 / 250 / 350 здоровья. Длится 7 / 8.5 / 10 секунд.

Посох мастера: позволяет Перл переместить пузырь один раз после первоначального применения, применив все его эффекты (с меньшим исцелением в 50%).

<details><summary>Оригинал (EN)</summary>

Push nearby enemies away, stunning them over 1 second. Create an area for your allies that reduces all incoming damage from enemies on the other side by 45 / 60 / 75%. The damage reduction also applies if your ally is outside and enemy hero is inside the bubble.

Heals allies for 150 / 250 / 350 Health upon cast. Lasts for 7 / 8.5 / 10 seconds.

Staff of the Master: allows Pearl to reposition the bubble once after the initial cast, applying all of its effects (with a lesser healing amount of 50%).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 175 / 200 |
| Перезарядка | 100 сек / 85 сек / 70 сек |
| Время произнесения | 0.45 сек |
| Радиус | 400 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Pearl_Ability4` |

<a id="pebbles"></a>

## Пебблз (Pebbles)

### Q — Сталагмиты (Stalagmites)

<img src="../images/abilities/1506.webp" alt="Stalagmites" loading="lazy" width="80">

Вызывает извержение сталагмитов в указанной точке, нанося врагам 100 / 160 / 220 / 280 магического урона и оглушая их на 2 секунды. Юниты, поражённые Броском, получают от сталагмитов двойной урон.

Применение в последовательности Сталагмиты -> Бросок даст наибольший потенциальный урон комбинации.

<details><summary>Оригинал (EN)</summary>

Summon forth an eruption of Stalagmites at target location, dealing 100 / 160 / 220 / 280 Magic Damage to enemies and stunning them for 2 seconds. Units affected by Chuck take double damage from Stalagmites.

Casting in the sequence Stalagmites -> Chuck will yield the highest potential combo damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 120 |
| Перезарядка | 21 сек / 19 сек / 17 сек / 15 сек |
| Время произнесения | 0.8 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Бросок (Chuck)

<img src="../images/abilities/1510.webp" alt="Chuck" loading="lazy" width="80">

Бросает ближайший юнит в радиусе действия в другой юнит, нанося ближайшим вражеским юнитам 70 / 140 / 210 / 280 магического урона. Брошенный юнит получает 20% от этого как дополнительный магический урон.

<details><summary>Оригинал (EN)</summary>

Throw the nearest unit within range at another unit, dealing 70 / 140 / 210 / 280 Magic Damage to nearby enemy units. The thrown unit takes 20% of that as additional Magic Damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 13 сек / 12 сек / 11 сек / 10 сек |
| Время произнесения | 0.6 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Каменная кожа (Slab Skin)

<img src="../images/abilities/1516.webp" alt="Slab Skin" loading="lazy" width="80">

Даёт вам 2 / 4 / 6 / 8 брони и -10 / -20 / -30 / -40% длительности дебаффов.

<details><summary>Оригинал (EN)</summary>

Grants you 2 / 4 / 6 / 8 Armor and -10 / -20 / -30 / -40% debuff duration.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Увеличение (Enlarge)

<img src="../images/abilities/1517.webp" alt="Enlarge" loading="lazy" width="80">

Даёт вам 40 / 80 / 120 базового урона, 10 / 20 / 30 скорости передвижения и 50 / 100 / 150 дальности применения Сталагмитов, а также увеличивает урон брошенного юнита от Броска до 35 / 50 / 65% урона по области, но увеличивает ваше базовое время атаки до 1.9 / 2.1 / 2.3.

Посох мастера (Staff of the Master) даёт способность бросать Броском до 3 целей.

<details><summary>Оригинал (EN)</summary>

Grants you 40 / 80 / 120 Base Damage, 10 / 20 / 30 Movement Speed, and 50 / 100 / 150 Cast Range to Stalagmites, and increases Chuck thrown damage to 35 / 50 / 65% of the AoE Damage, but increases your Base Attack Time to 1.9 / 2.1 / 2.3.

Staff of the Master grants the ability to Chuck up to 3 targets.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="pestilence"></a>

## Мор (Pestilence)

### Q — Полёт (Flight)

<img src="../images/abilities/1528.webp" alt="Flight" loading="lazy" width="80">

Взлетите, чтобы увеличить скорость передвижения на 15 / 30 / 45 / 60% и получить проход сквозь юнитов на 10 сек.

Полёт можно активировать ещё раз за 25 маны, чтобы перелететь в указанную точку в радиусе 600 / 750 / 900 / 1050, после чего бонус к скорости передвижения снижается вдвое.

Уходит на перезарядку 3 сек., если по вам нанёс урон юнит, управляемый игроком.

<details><summary>Оригинал (EN)</summary>

Take Flight to increase your Movement Speed by 15 / 30 / 45 / 60% and gain unitwalking for 10 seconds.

Flight can be activated again once for 25 Mana to fly to a target location with 600 / 750 / 900 / 1050 Range, reducing the bonus movement speed by half afterwards.

Goes on a 3 second cooldown if damaged by a player-controlled unit.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 25 |
| Перезарядка | 14 сек / 12 сек / 10 сек / 8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Pestilence_Ability1` |

### W — Пронзание (Impale)

<img src="../images/abilities/1532.webp" alt="Impale" loading="lazy" width="80">

Призовите на помощь своих подземных собратьев-насекомых, чтобы поразить ближайших противников, нанося 75 / 125 / 175 / 225 физического урона и оглушая их на 1.25 / 1.5 / 1.75 / 2 сек., а также накладывая -20% скорости передвижения на 2 сек. после.

<details><summary>Оригинал (EN)</summary>

Call on the aid of your underground insect brethren to strike nearby enemies, dealing 75 / 125 / 175 / 225 Physical Damage and stunning them for 1.25 / 1.5 / 1.75 / 2 seconds and a -20% Movement Speed for 2 seconds afterwards.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 95 / 105 / 115 |
| Перезарядка | 8 сек |
| Время произнесения | 0.5 сек |
| Радиус | 350 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Потрошение (Gore)

<img src="../images/abilities/1536.webp" alt="Gore" loading="lazy" width="80">

Даёт вашим атакам 25% шанс оглушить, оглушая на 0.9 / 1 / 1.1 / 1.2 сек. и нанося 40 / 60 / 80 / 100 дополнительного физического урона.

Если «Потрошение» не на перезарядке, при убийстве линейного крипа его тело отбрасывается на 700 ед. в направлении, куда вы смотрите, нанося 40 / 60 / 80 / 100 физического урона и накладывая стан на 0.5 / 0.55 / 0.6 / 0.65 сек.

Негеройские противники получают стан на 2 сек.

Не суммируется с другими видами оглушения.

<details><summary>Оригинал (EN)</summary>

Grants your attacks a 25% chance to Bash, stunning for 0.9 / 1 / 1.1 / 1.2 seconds and dealing 40 / 60 / 80 / 100 bonus Physical Damage.

If Gore is off-cooldown, when killing a lane creep, their body is launched 700 units in the direction that you are facing, dealing 40 / 60 / 80 / 100 Physical damage and applying a 0.5 / 0.55 / 0.6 / 0.65 second Stun.

Non-hero enemies receive a 2 second Stun.

Does not stack with other forms of Bash.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1.5 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Рой (Swarm)

<img src="../images/abilities/1537.webp" alt="Swarm" loading="lazy" width="80">

Выпустите во врага рой саранчи, чтобы обнаружить его и наложить -7 / -12 / -17 брони на 16 / 20 / 24 сек.

Посох мастера заставляет способность действовать на всех врагов в указанной конусной области и наносит 50 / 100 / 150 физического урона при попадании.

<details><summary>Оригинал (EN)</summary>

Release a swarm of locusts at an enemy to Reveal it and apply -7 / -12 / -17 Armor for 16 / 20 / 24 seconds.

Staff of the Master causes the ability to apply to all enemies in a targeted cone area, and deals 50 / 100 / 150 Physical Damage on impact.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 18 сек / 16 сек / 14 сек |
| Время произнесения | 0.4 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Pestilence_Ability4` |

<a id="pharaoh"></a>

## Фараон (Pharaoh)

### Q — Адское пламя (Hellfire)

<img src="../images/abilities/1544.webp" alt="Hellfire" loading="lazy" width="80">

Вызовите языки пламени, поражающие случайную цель вокруг вас каждые 0.75 секунды в течение 10 секунд.

Каждое попадание наносит 25 / 50 / 75 / 100 магического урона и оглушает на 0.1 секунды.

<details><summary>Оригинал (EN)</summary>

Conjure plumes of fire that hit a random target around you every 0.75 seconds for 10 seconds.

Each impact deals 25 / 50 / 75 / 100 Magic Damage and stuns for 0.1 second Stun.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 32 сек / 28 сек / 24 сек / 20 сек |
| Радиус | 275 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Стена мумий (Wall of Mummies)

<img src="../images/abilities/1546.webp" alt="Wall of Mummies" loading="lazy" width="80">

Призовите 10 мумий кольцом вокруг себя на 3 / 4 / 5 / 6 секунд.

Враги, коснувшиеся мумии, отбрасываются на 250 ед., получают 80 / 120 / 160 / 200 магического урона, теряют 40 / 60 / 80 / 100 маны и получают мини-стан. Мумии погибают от 3 ударов других героев и от 1 вашего удара.

Мумий можно убить раньше, активировав способность повторно.

<details><summary>Оригинал (EN)</summary>

Spawn 10 mummies in a ring around you for 3 / 4 / 5 / 6 seconds.

Enemies that touch a mummy get pushed back by 250 units and take 80 / 120 / 160 / 200 Magic Damage, lose 40 / 60 / 80 / 100 Mana and get Mini-Stunned. Mummies die in 3 hits from other heroes and 1 hit from you.

Mummies can be killed early by activating again.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 / 60 / 70 / 80 |
| Перезарядка | 15 сек |
| Радиус | 240 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Мучимая душа (Tormented Soul)

<img src="../images/abilities/1555.webp" alt="Tormented Soul" loading="lazy" width="80">

Выпустите мучимую душу к целевой точке по всей карте, даруя обзор во время её полёта. При попадании наносит 80 / 120 / 160 / 200 магического урона и накладывает затухающее замедление скорости передвижения 60% на 1.5 секунды.

<details><summary>Оригинал (EN)</summary>

Unleash a tormented soul towards a target location globally, granting vision during its flight. Deals 80 / 120 / 160 / 200 Magic Damage and applies a tapering 60% Movement Speed Slow for 1.5 seconds on impact.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 24 сек / 21 сек / 18 сек / 15 сек |
| Время произнесения | 1 сек |
| Радиус | 600 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Гнев фараона (Wrath of the Pharaoh)

<img src="../images/abilities/1560.webp" alt="Wrath of the Pharaoh" loading="lazy" width="80">

Выпустите снаряд в целевом направлении. Если он попадает во врага, не являющегося нейтральным, вы устремляетесь к нему, оглушая его на 0.5 секунды.

Во время полёта наносите 150 / 225 / 300 магического урона врагам и оглушаете их на 1 / 1.5 / 2 секунды.

Посох мастера уменьшает перезарядку до 25 секунд и даёт дополнительную способность, поражающую только союзных героев. У неё отдельная перезарядка.

<details><summary>Оригинал (EN)</summary>

Shoot a projectile in target direction. If it hits a non-neutral enemy, launch yourself at them, stunning them for 0.5 seconds.

While traveling, deal 150 / 225 / 300 Magic Damage to enemies and stun them for 1 / 1.5 / 2 seconds.

Staff of the Master reduces the Cooldown to 25 seconds and grants a subability that only hits allied heroes. It has a separate cooldown.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 |
| Перезарядка | 90 сек / 70 сек / 50 сек |
| Время произнесения | 0.1 сек |
| Радиус | 125 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="plague-rider"></a>

## Чумной Всадник (Plague Rider)

### Q — Зараза (Contagion)

<img src="../images/abilities/1572.webp" alt="Contagion" loading="lazy" width="80">

Заразите вражеского юнита заразой, нанося цели 120 / 190 / 260 / 330 магического урона, а вражеским юнитам в радиусе 200 вокруг цели — 75 / 100 / 125 / 150 магического урона. Убийство целевого юнита удваивает урон по области против ближайших крипов.

Поражённые враги получают замедление скорости передвижения на 30% на 2.5 / 3 / 3.5 / 4 сек.

<details><summary>Оригинал (EN)</summary>

Infect an enemy unit with contagion, dealing 120 / 190 / 260 / 330 Magic Damage to the target and 75 / 100 / 125 / 150 Magic Damage to enemy units in a 200 radius around the target. Killing the targeted unit will double the area damage against nearby creeps.

Enemies hit receive a 30% Movement Speed Slow for 2.5 / 3 / 3.5 / 4 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 125 / 150 / 175 / 200 |
| Перезарядка | 8 сек |
| Время произнесения | 1.1 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_PlagueRider_Ability1_Slow` |

### W — Осквернение земли (Earthblight)

<img src="../images/abilities/1575.webp" alt="Earthblight" loading="lazy" width="80">

Оскверните землю под врагами в указанном месте, нанося 40 / 60 / 80 / 100 магического урона, снижая их магическую броню на -1 / -2 / -3 / -4, удерживая их и медленно затягивая обратно в исходную точку в течение 2.5 / 3 / 3.5 / 4 сек.

Если цель отойдёт оттуда более чем на 350 ед., её лишь один раз принудительно вернёт в исходную позицию.

<details><summary>Оригинал (EN)</summary>

Blight the earth underneath your enemies at target location, dealing 40 / 60 / 80 / 100 Magic Damage and reducing their magic armor by -1 / -2 / -3 / -4, Restraining them and slowly pulling them back to their starting location for 2.5 / 3 / 3.5 / 4 seconds.

If the target moves more than 350 units away from there, they will be forced back to the original position only once.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 90 / 95 / 100 |
| Перезарядка | 18 сек / 16 сек / 14 сек / 12 сек |
| Время произнесения | 0.3 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_PlagueRider_Ability2_Effect` |

### E — Угасание (Extinguish)

<img src="../images/abilities/1583.webp" alt="Extinguish" loading="lazy" width="80">

Пожертвуйте союзным неигровым крипом, чтобы получить 20 / 40 / 60 / 80% его текущего здоровья в виде маны.

Уровень 4 этой способности можно применять на вражеских и нейтральных неигровых крипах.

<details><summary>Оригинал (EN)</summary>

Sacrifice an ally NPC creep to grant you 20 / 40 / 60 / 80% of its current Health in Mana.

Level 4 of this ability can be cast on enemy and neutral NPC creeps.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 45 сек / 40 сек / 35 сек / 30 сек |
| Время произнесения | 1.1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Чумной носитель (Plague Carrier)

<img src="../images/abilities/1586.webp" alt="Plague Carrier" loading="lazy" width="80">

Выпустите Чумного носителя в целевого вражеского юнита, нанося 280 / 370 / 460 магического урона, накладывая мини-стан и замедление скорости передвижения на 30% на 3 сек. Он отскакивает 10 раз между ближайшими врагами.

Чумной носитель мгновенно убивает неэлитных крипов-питомцев, но вы получаете 60 / 80 / 100% опыта и золота от Древних.

Посох мастера заставляет Чумного носителя отскакивать бесконечно.

<details><summary>Оригинал (EN)</summary>

Let loose a Plague carrier at target enemy unit, dealing 280 / 370 / 460 Magic Damage, applying a Mini-Stun and a 30% Movement Speed Slow for 3 seconds. It bounces 10 times between nearby enemies.

Plague carrier will instantly kill non-Elite Pet creeps, but receive 60 / 80 / 100% Experience and Gold from Ancients.

Staff of the Master causes Plague carrier to bounce infinitely.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 350 / 500 |
| Перезарядка | 90 сек / 75 сек / 60 сек |
| Время произнесения | 1.1 сек |
| Радиус | 600 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_PlagueRider_Ability4` |

<a id="pollywog-priest"></a>

## Жрец-головастик (Pollywog Priest)

### Q — Электрический разряд (Electric Jolt)

<img src="../images/abilities/1592.webp" alt="Electric Jolt" loading="lazy" width="80">

Поражает вражеского юнита разрядом, нанося 105 / 170 / 235 / 300 магического урона ему и всем врагам позади него в конусе.

Посох мастера (Staff of the Master) уменьшает перезарядку до 4 секунд и увеличивает скорость атаки Вуду-вардов в области на 175 на 1 секунду.

<details><summary>Оригинал (EN)</summary>

Jolt an enemy unit dealing 105 / 170 / 235 / 300 Magic Damage to it and all enemies behind it in a cone.

Staff of the Master reduces cooldown to 4 seconds and increases Attack Speed of Voodoo Wards in the area by 175 for 1 second.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 110 / 130 / 150 |
| Перезарядка | 10 сек |
| Время произнесения | 0.6 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Превращение (Morph)

<img src="../images/abilities/1594.webp" alt="Morph" loading="lazy" width="80">

Превращает вражеского юнита в лягушку-быка на 1.25 / 2 / 2.75 / 3.5 секунды, лишая его возможности атаковать, произносить заклинания или использовать предметы. Мгновенно убивает вражеские иллюзии и рассеивает скрытность.

При применении на себя, в течение действия вы не можете атаковать, произносить заклинания или использовать предметы, но получаете 50% уклонения и прибавку к скорости передвижения +35%.

<details><summary>Оригинал (EN)</summary>

Turn an enemy unit into a bullfrog for 1.25 / 2 / 2.75 / 3.5 seconds, leaving it unable to attack, cast spells, or use items. Instantly kills enemy illusions and dispels stealth.

If cast on self, during the duration, you cannot attack, cast spells, or use items but have 50% evasion and a Movement Speed boost of +35%.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 120 / 150 / 180 |
| Перезарядка | 13 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_PollywogPriest_Ability2` |

### E — Связанный язык (Tongue Tied)

<img src="../images/abilities/1596.webp" alt="Tongue Tied" loading="lazy" width="80">

Начинает непрерывное произнесение, удерживая вражеского юнита языком в течение 2.5 / 3.25 / 4.0 / 4.75 секунды, нанося 40 / 50 / 60 / 70 магического урона в секунду и подавляя его.

<details><summary>Оригинал (EN)</summary>

Channel to hold an enemy unit with your tongue for 2.5 / 3.25 / 4.0 / 4.75 seconds, dealing 40 / 50 / 60 / 70 Magic Damage per second and suppressing them.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 110 / 130 / 150 |
| Перезарядка | 16 сек |
| Время произнесения | 0.3 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_PollywogPriest_Ability3` |

### R — Вуду-варды (Voodoo Wards)

<img src="../images/abilities/1599.webp" alt="Voodoo Wards" loading="lazy" width="80">

Призывает 8 управляемых Вуду-вардов в указанную точку. Варды атакуют ближайших врагов, нанося 40 / 65 / 90 физического урона за атаку (на 25% меньше урона по строениям), и погибают от 2 атак.

<details><summary>Оригинал (EN)</summary>

Summon 8 controllable Voodoo Wards at target location. The wards will attack nearby enemies, dealing 40 / 65 / 90 Physical Damage per attack (25% less damage vs. Structures), and die from 2 attacks.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 275 / 400 |
| Перезарядка | 100 сек / 90 сек / 80 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="predator"></a>

## Хищник (Predator)

### Q — Ядовитый прыжок (Venomous Leap)

<img src="../images/abilities/3211.webp" alt="Venomous Leap" loading="lazy" width="80">

Выберите целью вражеского юнита, чтобы прыгнуть к нему, нанеся 100 / 150 / 200 / 250 магического урона, обездвижив на 1.6 / 1.9 / 2.2 / 2.5 сек и наложив замедление скорости передвижения на 40% на 2.5 / 3 / 3.5 / 4 сек.

Также накладывает 1 стак «Ужаса».

<details><summary>Оригинал (EN)</summary>

Target an enemy unit to leap to it, dealing 100 / 150 / 200 / 250 Magic Damage, Restraining for 1.6 / 1.9 / 2.2 / 2.5 seconds, and inflicting a 40% Movement Speed Slow for 2.5 / 3 / 3.5 / 4 seconds.

Also applies 1 Terror stack.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 16 сек / 14 сек / 12 сек / 10 сек |
| Время произнесения | 0.7 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Predator_Ability1` |

### W — Каменная шкура (Stone Hide)

<img src="../images/abilities/3218.webp" alt="Stone Hide" loading="lazy" width="80">

Даёт 1 / 2 / 3 / 4 к броне.

Активируйте, чтобы снять все дебаффы и дать себе иммунитет к магии и 2 / 4 / 6 / 8 к броне на 3.75 / 4.5 / 5.25 / 6 сек.

<details><summary>Оригинал (EN)</summary>

Grants 1 / 2 / 3 / 4 Armor.

Activate to dispel debuffs and grant yourself Magic Immunity and 2 / 4 / 6 / 8 Armor for 3.75 / 4.5 / 5.25 / 6 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 |
| Перезарядка | 16 сек |
| Время произнесения | 0.1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Predator_Ability2` |

### • — Плотоядность (Carnivorous)

<img src="../images/abilities/3221.webp" alt="Carnivorous" loading="lazy" width="80">

Пассивно заставляет вас наносить дополнительный физический урон, равный 2 / 4 / 6 / 8% текущего здоровья вашей цели. Вы исцеляетесь на ту же величину.

<details><summary>Оригинал (EN)</summary>

Passively causes you to deal additional Physical Damage equal to 2 / 4 / 6 / 8% of your target's current HP. You heal for the same amount.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Ужас (Terror)

<img src="../images/abilities/3222.webp" alt="Terror" loading="lazy" width="80">

Атака одной и той же цели или применение к ней «Ядовитого прыжка» 4 раза накладывает на неё -2 / -4 / -6 к броне на 8 секунд.

Когда поражённые противники подвергаются атаке, атакующий получает 25 / 50 / 75 к скорости атаки и 20% к скорости передвижения на 4.25 секунды.

Посох мастера уменьшает количество стаков «Ужаса», увеличивает скорость атаки и обновляет «Ядовитый прыжок» при убийстве.

<details><summary>Оригинал (EN)</summary>

Attacking or Venomous Leaping the same target 4 times inflicts -2 / -4 / -6 Armor for 8 seconds on them.

When affected enemies are attacked, the attacker receives 25 / 50 / 75 Attack Speed and 20% Movement Speed for 4.25 seconds.

Staff of the Master reduces Terror stacks, increases Attack Speed, and refreshes Venomous Leap on kill.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Predator_Ability4` |

<a id="prisoner-945"></a>

## Узник 945 (Prisoner 945)

### Q — Старый добрый шар с цепью (The ol' Ball and Chain)

<img src="../images/abilities/4013.webp" alt="The ol' Ball and Chain" loading="lazy" width="80">

Бросьте ваш шар с цепью в целевую область.

При попадании он возвращается к вам, увлекая за собой всех врагов, которых заденет по пути.

Наносит 100 / 180 / 260 / 340 физического урона и накладывает затухающее замедление на 1 секунду на всех задетых врагов.

<details><summary>Оригинал (EN)</summary>

Throw your Ball and Chain at target area.

On impact, it travels back to you and drags all enemies it hits along the way.

Deals 100 / 180 / 260 / 340 Physical Damage and a 1 second tapering slow to all enemies hit.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 14 сек |
| Время произнесения | 1 сек |
| Радиус | 100 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Оковы (Shackled)

<img src="../images/abilities/4028.webp" alt="Shackled" loading="lazy" width="80">

Закуйте вражеского героя своим любимым шаром с цепью, накладывая замедление скорости передвижения 20 / 25 / 30 / 35% на 3 / 4 / 5 / 6 секунд и сковывание. Наносит 90 / 160 / 250 / 360 физического урона за время действия.

Цель не может использовать способности передвижения, пока скована.

Активируйте горячую клавишу способности «Один в поле воин», чтобы применить Оковы на ближайшего вражеского героя.

<details><summary>Оригинал (EN)</summary>

Shackle an enemy hero with your favorite Ball n' Chain, applying a 3 / 4 / 5 / 6 second 20 / 25 / 30 / 35% Movement Speed Slow and Restrain. Deals 90 / 160 / 250 / 360 Physical Damage over the duration.

Target cannot use movement abilities while Restrained.

Activate the hotkey for One Man Riot to cast Shackled on the closest enemy hero.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 45 / 50 / 55 / 60 |
| Перезарядка | 15 сек |
| Время произнесения | 0.2 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Prisoner_Ability2` |

### • — Один в поле воин (One Man Riot)

<img src="../images/abilities/4032.webp" alt="One Man Riot" loading="lazy" width="80">

Даёт +0 / 15 / 20 / 25 / 30% базового урона, а также дополнительно 0 / 15 / 20 / 25 / 30% за каждого видимого вражеского героя в радиусе.

<details><summary>Оригинал (EN)</summary>

Grants +0 / 15 / 20 / 25 / 30% Base Damage, and an additional 0 / 15 / 20 / 25 / 30% for every visible enemy hero within radius.

</details>

| Параметр | Значение |
| --- | --- |
| Радиус | 700 |
| Уровни изучения | 0 / 1 / 3 / 5 / 7 |
| Максимальный уровень | 5 |

### R — Побег из тюрьмы (Prison Break)

<img src="../images/abilities/4033.webp" alt="Prison Break" loading="lazy" width="80">

Мгновенно свяжите всех ближайших вражеских героев путами, нанося 100 / 150 / 200 физического урона. Через 2.5 секунды враги, всё ещё связанные, притягиваются на 400 ед. к вам, получают 200 / 300 / 400 физического урона и стан на 1.5 / 2 / 2.5 секунды.

Враги, отходящие более чем на 600 ед., немедленно разрывают путы.

Посох мастера: делает способность превосходным физическим уроном, дальнобойной и накладывает на цель Оковы. Уменьшает задержку эффекта на 50% при применении на себя. Увеличивает радиус на 100.

<details><summary>Оригинал (EN)</summary>

Instantly tether all nearby enemy heroes, dealing 100 / 150 / 200 Physical Damage. After a 2.5 second delay, enemies still tethered are pulled 400 units towards you, dealt 200 / 300 / 400 Physical Damage, and receive a 1.5 / 2 / 2.5 second Stun.

Enemies that move more than 600 units away immediately break the tether.

Staff of the Master: Makes the ability SuperiorPhysical, ranged, and applies Shackled to the target. Reduces effect delay by 50% if cast on self. Increases radius by 100.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 125 / 150 |
| Перезарядка | 80 сек |
| Время произнесения | 0.4 сек |
| Радиус | 550 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Prisoner_Ability4` |

<a id="prophet"></a>

## Пророк (Prophet)

### Q — Ослабление (Debilitate)

<img src="../images/abilities/1606.webp" alt="Debilitate" loading="lazy" width="80">

Натравите вашего ворона на противника, нанося 80 / 130 / 180 / 230 магического урона и накладывая постепенно ослабевающее замедление скорости передвижения на 25% на 4 сек. Он получает дополнительно 4 / 8 / 12 / 16% урона от всех источников.

<details><summary>Оригинал (EN)</summary>

Sick your crow at an enemy, dealing 80 / 130 / 180 / 230 Magic Damage and applying a tapering 25% Movement Speed Slow for 4 seconds. They take a bonus 4 / 8 / 12 / 16% Damage from all sources.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 10 сек |
| Время произнесения | 0.2 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Prophet_Ability1` |

### W — Вдохновение (Invigorate)

<img src="../images/abilities/1611.webp" alt="Invigorate" loading="lazy" width="80">

Вдохновите союзного героя и себя на 5 сек, даруя исцеление на 80 / 120 / 140 / 160 здоровья и бафф +110 к скорости атаки на следующие 1 / 2 / 3 / 4 атаки. Если вы применяете на себя, эффект подействует на вас и ближайшего союзного героя в радиусе 800.

Посох мастера: сокращает перезарядку до 4 сек.

<details><summary>Оригинал (EN)</summary>

Invigorate an allied hero and yourself for 5 seconds, granting a 80 / 120 / 140 / 160 Health Heal and a 110 Attack Speed buff for the next 1 / 2 / 3 / 4 attacks. If you target yourself, it will apply to you and the closest ally hero within 800 radius.

Staff of the Master: Reduces cooldown to 4 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 65 |
| Перезарядка | 8 сек |
| Радиус | 800 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Prophet_Ability2` |

### E — Преследование (Persecution)

<img src="../images/abilities/1616.webp" alt="Persecution" loading="lazy" width="80">

Прокляните противника, нанося 50 магического урона и накладывая стан на 0.5 сек и Преследование на 5 сек. Каждый раз, когда противника, затронутого Преследованием, атакует юнит, управляемый игроком, он получает 50 магического урона и стан на 0.25 сек.

Преследование действует до 1 / 2 / 3 / 4 атак.

<details><summary>Оригинал (EN)</summary>

Curse an enemy to deal 50 Magic Damage and apply a 0.5 Second Stun and Persecution to them for 5 Seconds. Every time an enemy affected by Persecution is attacked by a player-controlled unit, the enemy receives 50 Magic Damage and a 0.25 second Stun.

Persecution lasts for up to 1 / 2 / 3 / 4 attacks.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 12 сек |
| Время произнесения | 0.2 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Prophet_Ability3_Debuff` |

### R — Общая судьба (Shared Fate)

<img src="../images/abilities/1621.webp" alt="Shared Fate" loading="lazy" width="80">

Наложите Общую судьбу на всех юнитов в радиусе 800 на 4 / 6 / 8 сек.

Затронутые противники получают замедление скорости передвижения на 40%, которое длится 1 / 1.5 / 2 сек, а затем медленно ослабевает. Кроме того, ваши заклинания, нацеленные на затронутого противника, также подействуют на других подходящих ближайших вражеских героев; ваши атаки также распространятся на них, нанося 50% урона.

Если «Вдохновение» применено на одного затронутого союзника, оно подействует на всех них.

Посох мастера: урон от распространяемых автоатак увеличен с 50% до 100%. Длительность замедления скорости передвижения увеличена до 1.5 / 2 / 2.5 сек.

<details><summary>Оригинал (EN)</summary>

Apply Shared Fate to all units within 800 radius for 4 / 6 / 8 Seconds.

Affected Enemies receive a 40% Movement Speed Slow that lasts for 1 / 1.5 / 2 seconds and then tapers off slowly. In addition, your spells that target an affected enemy will also apply to other valid nearby hero enemies; your attacks will also propagate to them, dealing 50% damage.

Affected Allies will have Invigorate applied on all of them if it is cast on one.

Staff of the Master: Damage from propagated autoattacks increased from 50% to 100%. Movement Speed Slow duration increased to 1.5 / 2 / 2.5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 140 / 245 / 350 |
| Перезарядка | 90 сек / 80 сек / 70 сек |
| Время произнесения | 0.2 сек |
| Радиус | 800 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Prophet_Ability4_Debuff` |

<a id="puppet-master"></a>

## Кукловод (Puppet Master)

### Q — Хватка кукловода (Puppeteer's Hold)

<img src="../images/abilities/1633.webp" alt="Puppeteer's Hold" loading="lazy" width="80">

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

<img src="../images/abilities/1639.webp" alt="Puppet Show" loading="lazy" width="80">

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

<img src="../images/abilities/1646.webp" alt="Whiplash" loading="lazy" width="80">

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

<img src="../images/abilities/1648.webp" alt="Voodoo Puppet" loading="lazy" width="80">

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

<a id="pyromancer"></a>

## Пиромант (Pyromancer)

### Q — Волна феникса (Phoenix Wave)

<img src="../images/abilities/1655.webp" alt="Phoenix Wave" loading="lazy" width="80">

Отправьте вперёд феникса конусом, нанося 110 / 180 / 250 / 320 магического урона противникам, сквозь которых он проходит.

<details><summary>Оригинал (EN)</summary>

Send forth a phoenix in a cone, dealing 110 / 180 / 250 / 320 Magic Damage to enemies it passes through.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 105 / 125 / 140 |
| Перезарядка | 9 сек |
| Время произнесения | 1 сек |
| Радиус | 275 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Драконье пламя (Dragonfire)

<img src="../images/abilities/1658.webp" alt="Dragonfire" loading="lazy" width="80">

Призовите огонь могучего стихийного дракона в указанной точке, нанеся 80 / 130 / 180 / 230 магического урона и оглушив на 1.6 / 1.9 / 2.2 / 2.5 сек противников в радиусе.

<details><summary>Оригинал (EN)</summary>

Conjure the fire of a mighty elemental dragon at target location, dealing 80 / 130 / 180 / 230 Magic Damage and stunning for 1.6 / 1.9 / 2.2 / 2.5 seconds to enemies in the radius.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 95 / 105 / 115 / 125 |
| Перезарядка | 8 сек |
| Время произнесения | 1 сек |
| Радиус | 225 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Пыл (Fervor)

<img src="../images/abilities/1660.webp" alt="Fervor" loading="lazy" width="80">

Даёт 30 / 45 / 60 / 75 к скорости произнесения.

Ваши атаки и способности накладывают заряд «Горения!» на вражеских юнитов и строения на 3 секунды, нанося 1 / 2 / 3 / 4 магического урона в секунду за заряд. Иллюзии накладывают заряд каждые 3 атаки.

При применении заклинания даёт накапливающийся бафф 2 / 3 / 4 / 5% к скорости передвижения и 15 / 30 / 45 / 60 к скорости атаки на 6 секунд. Максимум 3 стака.

При активации мгновенно даёт вам до 3 зарядов «Пыла».

<details><summary>Оригинал (EN)</summary>

Grants 30 / 45 / 60 / 75 Cast Speed.

Your attacks and abilities apply a charge of Burning! to enemy units and buildings for 3 seconds, dealing 1 / 2 / 3 / 4 Magic Damage per second per charge. Illusions apply a charge every 3 attacks.

On spell cast, grants a stacking 2 / 3 / 4 / 5% Movement Speed and 15 / 30 / 45 / 60 Attack Speed buff for 6 seconds. Max of 3 stacks.

On activation, grants you instantly up to 3 Fervor charges.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 30 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Pyromancer_Ability3` |

### R — Пылающий удар (Blazing Strike)

<img src="../images/abilities/1664.webp" alt="Blazing Strike" loading="lazy" width="80">

Швырните пылающий огненный шар во вражеского юнита, нанеся ему 450 / 725 / 1000 магического урона.

Посох мастера увеличивает наносимый урон до 750 / 1000 / 1250 и наносит 50% урона противникам в радиусе 600.

<details><summary>Оригинал (EN)</summary>

Hurl a blazing fireball at an enemy unit, dealing 450 / 725 / 1000 Magic Damage to it.

Staff of the Master increases the damage dealt to 750 / 1000 / 1250 and deals 50% of the damage to enemies within 600 range.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 280 / 430 / 570 |
| Перезарядка | 100 сек / 80 сек / 60 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="rampage"></a>

## Неистовство (Rampage)

### Q — Топот (Stampede)

<img src="../images/abilities/1671.webp" alt="Stampede" loading="lazy" width="80">

Понеситесь к вражескому юниту сквозь любую местность, набрасываясь на него вблизи и нанося 100 / 140 / 180 / 220 физического урона и оглушая на 1 / 1.2 / 1.4 / 1.6 сек., отбрасывая его.

Вражеские герои на вашем пути получат «Роговой удар». Если цель погибнет рано, «Топот» вместо этого уйдёт на перезарядку 10 сек.

Эффекты Посоха мастера: даёт иммунитет к магии, пока способность активна. Перезарядка «Топота» обновится при убийстве героя или помощи в убийстве.

<details><summary>Оригинал (EN)</summary>

Charge towards an enemy unit through all terrains, pouncing on them when close and dealing 100 / 140 / 180 / 220 Physical Damage and stunning for 1 / 1.2 / 1.4 / 1.6 seconds while knocking them back.

Enemy heroes in your way will be Horned Striked. If the target dies early, Stampede will be placed on a 10 second cooldown instead.

Staff of the Master effects: grants Magic Immunity while active. Stampede's cooldown will refresh upon a hero kill/assist.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 20 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Rampage_Ability1_Self` |

### W — Мощь стада (Might of the Herd)

<img src="../images/abilities/1686.webp" alt="Might of the Herd" loading="lazy" width="80">

Даёт 4 / 6 / 8 / 10% скорости передвижения.

Топчите 4 сек., получая проход сквозь юнитов и разоружение, и испуская ударную волну каждые 225 пройденных ед. Каждая ударная волна наносит 15 / 30 / 45 / 60 + 25% вашего урона от атаки как физический урон.

Посох мастера также даёт вам 40% сопротивления стану и дебаффам во время топота.

<details><summary>Оригинал (EN)</summary>

Grants 4 / 6 / 8 / 10% Movement Speed.

Trample for 4 seconds, gaining Unitwalking and disarming yourself and causing you to emit a shockwave every 225 units travelled. Each shockwave deals 15 / 30 / 45 / 60 + 25% of your Attack Damage as Physical Damage.

Staff of the Master also grants you 40% Stun and Debuff Resistance while trampling.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 / 65 / 80 / 95 |
| Перезарядка | 20 сек / 18 сек / 16 сек / 14 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Роговой удар (Horned Strike)

<img src="../images/abilities/1690.webp" alt="Horned Strike" loading="lazy" width="80">

Даёт вашей следующей атаке 60 / 90 / 120 / 150 дополнительного физического урона и накладывает на цель замедление скорости передвижения на 80% на 1.5 / 2 / 2.5 / 3 сек.

После этого даёт прибавку к скорости передвижения на 15% на 1.5 сек. Иллюзии наносят 33% урона при срабатывании. Снижает перезарядку на 1 сек. за каждые 1000 пройденных ед.

<details><summary>Оригинал (EN)</summary>

Grants your next attack 60 / 90 / 120 / 150 bonus Physical Damage and applies a 80% Movement Speed Slow for 1.5 / 2 / 2.5 / 3 seconds to the target.

Grants a 15% Movement Speed boost for 1.5 seconds after. Illusions deal 33% damage upon proccing. Reduces cooldown by 1 second for every 1000 units travelled.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 7 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Связывающие цепи (The Chains That Bind)

<img src="../images/abilities/1693.webp" alt="The Chains That Bind" loading="lazy" width="80">

Прикуйте вражеского героя, чтобы тащить его за собой 3 / 3.5 / 4 сек., давая вам 50 / 75 / 100% сопротивления замедлению. Цель получит 35 / 45 / 55% пройденного расстояния как физический урон, пока её тащат.

<details><summary>Оригинал (EN)</summary>

Chain up an enemy hero to drag them behind you for 3 / 3.5 / 4 seconds, while granting you 50 / 75 / 100% Slow Resistance. The target will take 35 / 45 / 55% of the distance as Physical Damage as it is dragged.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 200 / 250 |
| Перезарядка | 100 сек / 85 сек / 70 сек |
| Время произнесения | 0.47 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="ravenor"></a>

## Рейвенор (Ravenor)

### Q — Шаровая молния (Ball Lightning)

<img src="../images/abilities/3754.webp" alt="Ball Lightning" loading="lazy" width="80">

Выпустите Шаровую молнию в выбранном направлении. Первый вражеский герой, задетый шаром, получает 50 / 80 / 110 / 140 магического урона и оглушается на 0.5 секунды.

Вы можете активировать эту способность снова и телепортироваться к цели, оглушая ближайших врагов на 1.5 секунды и нанося 50 / 80 / 110 / 140 магического урона.

Дебафф длится 4 секунды или до тех пор, пока враг не отойдёт более чем на 3,000 ед.

<details><summary>Оригинал (EN)</summary>

Unleash a Ball Lightning in target direction. The first enemy hero hit by the ball is dealt 50 / 80 / 110 / 140 Magic Damage and Stunned for 0.5 seconds.

You may activate this ability again and teleport to the target stunning nearby enemies for 1.5 seconds dealing 50 / 80 / 110 / 140 Magic Damage.

Debuff lasts for 4 seconds or until the enemy moves more than 3,000 units away.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 110 |
| Перезарядка | 15 сек / 14 сек / 13 сек / 12 сек |
| Время произнесения | 0.6 сек |
| Радиус | 100 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Штормовые клинки (Storm Blades)

<img src="../images/abilities/3748.webp" alt="Storm Blades" loading="lazy" width="80">

Зарядите свои следующие 2 атаки молнией на срок до 6 секунд, давая вам 60 / 90 / 120 / 150 скорости атаки и добавляя бонусный магический урон 50 / 75 / 100 / 125, отскакивающий между 3 / 4 / 5 / 6 ближайшими целями.

Применение этой способности сбрасывает перезарядку вашей атаки.

<details><summary>Оригинал (EN)</summary>

Charge your next 2 attacks with lightning for up to 6 seconds, granting you 60 / 90 / 120 / 150 Attack Speed and adding a bonus 50 / 75 / 100 / 125 Magic Damage bouncing between the closest 3 / 4 / 5 / 6 targets.

Casting this ability resets your attack cooldown.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 12 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Ravenor_Ability2` |

### • — Статический разряд (Static Shock)

<img src="../images/abilities/3745.webp" alt="Static Shock" loading="lazy" width="80">

Поражает цель током каждые 2 автоатаки, нанося 20 магического урона.

Разряды отскакивают к 0 / 1 / 2 / 3 дополнительным ближайшим целям.

Приоритет отдаётся героям и наносит 300% урона по негероическим юнитам.

Разряды исцеляют вас на 30% от нанесённого магического урона.

Посох мастера позволяет вам активировать эту способность, чтобы создать электрическое поле на 7.5 секунды, которое замедляет скорость передвижения врагов на 80% на 1 секунду каждые 2.5 секунды. Также даёт вам 8 зарядов Подавляющей мощи за каждого задетого вражеского героя.

<details><summary>Оригинал (EN)</summary>

Shocks the target every 2 autoattacks, dealing 20 Magic Damage.

Shocks bounce to 0 / 1 / 2 / 3 additional nearby targets.

Prioritizes heroes and deals 300% damage against non-hero units.

Shocks heal you for 30% of Magic Damage dealt.

Staff of the Master allows you to activate this ability to create an electric field for 7.5 seconds which slows enemies' Movement Speed by 80% for 1 second every 2.5 seconds. Also grants you 8 charges of Power Overwhelming for each enemy hero hit.

</details>

| Параметр | Значение |
| --- | --- |
| Радиус | 400 |
| Заряды | 1 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Подавляющая мощь (Power Overwhelming)

<img src="../images/abilities/3742.webp" alt="Power Overwhelming" loading="lazy" width="80">

Преобразует ваш урон от атаки в высшую магию и даёт 8 зарядов при нанесении урона способностями или урона автоатаками вражескому герою.

Даёт бонус 0.33 / 0.66 / 1 скорости передвижения за заряд.

Даёт дополнительный урон высшей магией 0.5 / 1 / 1.5 к вашим автоатакам.

Максимум 160 зарядов, не действует на боссов.

<details><summary>Оригинал (EN)</summary>

Converts your Attack Damage to Superior Magic and grants 8 charges when dealing ability damage or autoattack damage to an enemy hero.

Grants a bonus 0.33 / 0.66 / 1 Movement Speed per charge.

Grants an additional 0.5 / 1 / 1.5 Superior Magic Damage to your autoattacks.

Maximum of 160 charges, does not work on bosses.

</details>

| Параметр | Значение |
| --- | --- |
| Заряды | 160 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="revenant"></a>

## Ревенант (Revenant)

### Q — Осквернение (Defile)

<img src="../images/abilities/3721.webp" alt="Defile" loading="lazy" width="80">

Выберите себя или союзника, чтобы добавить 50 / 80 / 110 / 140 дополнительного магического урона к их следующим 2 атакам. Поражённые враги также получают суммирующееся замедление скорости передвижения на 20% на 4 сек.

Бафф длится 5 сек. за каждую атаку.

<details><summary>Оригинал (EN)</summary>

Target yourself or an ally to add a bonus 50 / 80 / 110 / 140 Magic Damage to their next 2 attacks. Enemies affected also receive a stacking 20%, 4 second Movement Speed Slow.

Buff lasts 5 seconds per attack.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 11 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Умерщвление (Mortification)

<img src="../images/abilities/3730.webp" alt="Mortification" loading="lazy" width="80">

Выберите юнита, чтобы наносить 15 / 25 / 35 / 45 магического урона в секунду в течение 6 сек. врагам в радиусе 300 ед.

Поражённые враги получают -1 / 2 / 3 / 4 магической брони.

<details><summary>Оригинал (EN)</summary>

Target a unit to deal 15 / 25 / 35 / 45 Magic Damage per second for 6 seconds to enemies within a 300 unit radius.

Enemies affected suffer -1 / 2 / 3 / 4 Magic Armor.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 95 / 105 / 115 |
| Перезарядка | 14 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Покров сущности (Essence Shroud)

<img src="../images/abilities/3736.webp" alt="Essence Shroud" loading="lazy" width="80">

Выберите себя или союзника, чтобы даровать им скрытность на 12 / 15 / 18 / 21 сек. с временем исчезновения 1 сек.

Атака из этой скрытности снизит броню цели на 1 / 2 / 3 / 4.

<details><summary>Оригинал (EN)</summary>

Target yourself or an ally to grant them a 12 / 15 / 18 / 21 second Stealth with a 1 second fade time.

Attacking out this stealth will reduce the target's Armor by 1 / 2 / 3 / 4.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 70 / 80 / 90 / 100 |
| Перезарядка | 25 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Проявление (Manifestation)

<img src="../images/abilities/3732.webp" alt="Manifestation" loading="lazy" width="80">

Теперь вы можете применять все свои способности, находясь под действием «Покрова сущности», а с повышением уровня «Проявления» ваши способности улучшаются:

• Уровень 1 — «Покров сущности» увеличивает скорость передвижения на 18%.

• Уровень 2 — «Осквернение» также даёт бафф скорости атаки 120, расходуемый любой атакой.

• Уровень 3 — «Умерщвление» снижает получаемое лечение, вампиризм и регенерацию на 33%.

Повторяет ваши способности на до 0 / 1 / 2 дополнительных целях в радиусе.

Это умение можно улучшать на уровнях 4, 8 и 12.

Посох мастера: уровень этой способности повышается на один, вплоть до 4-го.

На 4-м уровне «Проявления» ваши способности повторяются на до 4 дополнительных целях в радиусе.

<details><summary>Оригинал (EN)</summary>

You may now cast all of your abilities while affected by Essence Shroud and upgrades your abilities as you level up Manifestation:

• Level 1 - Essence Shroud increases Movement Speed by 18%.

• Level 2 - Defile also grants an Attack Speed buff of 120, spent by any attack.

• Level 3 - Mortification reduces healing, lifesteal and regeneration received by 33%.

Replicates your abilities on up to 0 / 1 / 2 additional targets in range.

This skill can be upgraded at levels 4, 8 and 12.

Staff of the Master: The level of this ability is increased by one, up to level 4.

At level 4 of Manifestation, your abilities replicate on up to 4 additional targets in range.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 4 / 8 / 12 |
| Максимальный уровень | 3 |

<a id="rhapsody"></a>

## Рапсодия (Rhapsody)

### Q — Стаккато (Staccato)

<img src="../images/abilities/1703.webp" alt="Staccato" loading="lazy" width="80">

Исполняет вражескому юниту сводящий с ума куплет, нанося 50 / 60 / 65 / 70 магического урона и оглушая на 1 сек. Затем «Стаккато» получает 1 / 2 / 3 / 4 заряда на 5 сек. Расходуйте заряд, чтобы нанести цели 50 магического урона и оглушить её на 0.25 сек.

<details><summary>Оригинал (EN)</summary>

Sing a mind-shattering verse to an enemy unit, dealing 50 / 60 / 65 / 70 Magic Damage and stunning for 1 second. Staccato then gains 1 / 2 / 3 / 4 charges for 5 seconds. Consume a charge to deal 50 Magic Damage and stunning for 0.25 second Stun to the target.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 15 сек |
| Время произнесения | 0.5 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Диско-инферно (Disco Inferno)

<img src="../images/abilities/1707.webp" alt="Disco Inferno" loading="lazy" width="80">

Создаёт танцпол в указанной точке на 6 сек. Противники на танцполе получают 18 / 27 / 36 / 45 магического урона в секунду (0.75× при движении), а союзники восстанавливают 10 / 18 / 26 / 34 здоровья в секунду (1.25× при движении).

<details><summary>Оригинал (EN)</summary>

Create a dance floor at target location for 6 seconds. Enemies on the dance floor take 18 / 27 / 36 / 45 Magic Damage per second (0.75x if moving) and allies heal 10 / 18 / 26 / 34 Health per second (1.25x if moving).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 95 / 105 / 115 |
| Перезарядка | 15 сек |
| Время произнесения | 0.5 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Арканный гимн (Arcane Hymn)

<img src="../images/abilities/1715.webp" alt="Arcane Hymn" loading="lazy" width="80">

Дарует ближайшим союзным героям 0 / 0.5 / 1 / 1.5 / 2 пробивания магической брони, 0 / 8 / 12 / 16 / 20% усиления исходящего лечения и 0 / 20 / 40 / 60 / 80 скорости произнесения.

Активируйте способность, чтобы применить «Диско-инферно» на себя, и его эффекты будут следовать за вами в течение действия.

<details><summary>Оригинал (EN)</summary>

Provides nearby allied heroes 0 / 0.5 / 1 / 1.5 / 2 Magic Armor Penetration, 0 / 8 / 12 / 16 / 20% Healing Output Increase, and 0 / 20 / 40 / 60 / 80 Cast Speed.

Activate this ability to cast Disco Inferno on yourself and have its effects follow you for the duration.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 0 / 1 / 3 / 5 / 7 |
| Максимальный уровень | 5 |

### R — Защитная мелодия (Protective Melody)

<img src="../images/abilities/1717.webp" alt="Protective Melody" loading="lazy" width="80">

Произносите заклинание до 4 / 5 / 6 сек, даруя остальным союзникам 100% снижения физического и магического урона в радиусе 500.

Посох мастера позволяет вам двигаться во время произнесения. Увеличивает длительность до 5 / 6 / 7.

<details><summary>Оригинал (EN)</summary>

Channel for up to 4 / 5 / 6 seconds, granting other allies 100% Physical and Magic Damage Reduction in a 500 radius.

Staff of the Master allows you to move while channeling. Increases duration to 5 / 6 / 7.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 250 / 300 |
| Перезарядка | 120 сек / 110 сек / 100 сек |
| Радиус | 500 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="riftwalker"></a>

## Странница разломов (Riftwalker)

### Q — Каскадное событие (Cascade Event)

<img src="../images/abilities/1724.webp" alt="Cascade Event" loading="lazy" width="80">

Разрывает дыру в реальности, которая схлопывается сама в себя после задержки в 1.5 сек, нанося 120 / 160 / 200 / 240 магического урона и притягивая противников в радиусе к центру. Наносит дополнительные 10 / 12 / 14 / 16 урона за каждого притянутого вражеского героя.

<details><summary>Оригинал (EN)</summary>

Tear a hole in reality, collapsing in on itself after a 1.5 second delay, dealing 120 / 160 / 200 / 240 Magic Damage and pulling enemies in the radius towards the center. Deals an additional 10 / 12 / 14 / 16 damage for every enemy hero pulled.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 120 |
| Перезарядка | 20 сек / 18 сек / 16 сек / 14 сек |
| Время произнесения | 0.4 сек |
| Радиус | 350 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Разделённое существование (Shared Existence)

<img src="../images/abilities/1729.webp" alt="Shared Existence" loading="lazy" width="80">

Накладывает на противника замедление скорости передвижения 30 / 35 / 40 / 45% на 4 сек. Каждый раз, когда цель получает урон, замедление усиливается на 4 / 6 / 8 / 10%, вплоть до 50 / 65 / 80 / 95%.

<details><summary>Оригинал (EN)</summary>

Apply a 30 / 35 / 40 / 45% Movement Speed Slow to an enemy for 4 seconds. Every time the target takes damage, the Slow is increased by 4 / 6 / 8 / 10%, up to 50 / 65 / 80 / 95%.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 |
| Перезарядка | 10 сек |
| Время произнесения | 0.5 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Riftwalker_Ability2` |

### E — Ожог разлома (Rift Burn)

<img src="../images/abilities/1731.webp" alt="Rift Burn" loading="lazy" width="80">

Прорывает временную дыру сквозь космос, мгновенно нанося противникам во внутреннем радиусе 80 / 140 / 170 / 200 магического урона.

Разлом сохраняется 3.6 сек, нанося магический урон каждые 0.6 сек. Урон растёт с каждым импульсом, до максимума 150 / 200 / 250 / 300 магического урона за всё время действия.

<details><summary>Оригинал (EN)</summary>

Rip a temporary hole through the cosmos, instantly damaging enemies inside of the inner radius for 80 / 140 / 170 / 200 Magic Damage.

The Rift lingers for 3.6 seconds, dealing Magic Damage every 0.6 seconds. The damage increases with each pulse, up to a max of 150 / 200 / 250 / 300 Magic Damage over the whole duration.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 110 / 120 / 130 |
| Перезарядка | 15 сек |
| Время произнесения | 1 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Червоточина (Wormhole)

<img src="../images/abilities/1735.webp" alt="Wormhole" loading="lazy" width="80">

Произносите заклинание от 0.5 до 2 сек, чтобы телепортироваться в указанную точку, нанося в области до 250 / 350 / 450 магического урона и оглушение до 2 / 2.25 / 2.5 сек.

Посох мастера: активируйте ещё раз, чтобы телепортироваться обратно, утаскивая за собой всех противников. Увеличивает дальность применения до 1400.

<details><summary>Оригинал (EN)</summary>

Channel for 0.5 to 2 seconds to teleport to target location, dealing up to 250 / 350 / 450 Magic Damage and up to 2 / 2.25 / 2.5 seconds Stun in the area.

Staff of the Master Activate again to teleport back dragging all enemies with you. Increases cast range to 1400.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 125 / 175 / 225 |
| Перезарядка | 70 сек / 60 сек / 50 сек |
| Радиус | 400 |
| Заряды | 4 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="riptide"></a>

## Риптайд (Riptide)

### Q — Водная могила (Watery Grave)

<img src="../images/abilities/3846.webp" alt="Watery Grave" loading="lazy" width="80">

Окатите вражеского юнита потоком воды, нанося 100 / 175 / 250 / 325 магического урона и замедляя его скорость передвижения на 50% и скорость атаки на 20% на 2 / 2.5 / 3 / 3.5 сек.

Посох мастера: отскакивает 2 раза.

<details><summary>Оригинал (EN)</summary>

Drench an enemy unit with a blast of water, dealing 100 / 175 / 250 / 325 Magic Damage and Slowing their Movement Speed by 50% and Attack Speed by 20% for 2 / 2.5 / 3 / 3.5 seconds.

Staff of the Master: Bounces 2 times.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 / 90 / 105 / 120 |
| Перезарядка | 16 сек / 14 сек / 12 сек / 10 сек |
| Время произнесения | 0.5 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Водоворот (Undertow)

<img src="../images/abilities/3848.webp" alt="Undertow" loading="lazy" width="80">

Превратитесь в приливную волну и переместитесь в целевую точку. Во время действия вы неуязвимы.

Достигнув цели, Водоворот создаёт огромную лужу воды на 6 сек и наносит 40 / 60 / 80 / 100 магического урона, а также накладывает молчание на 1.5 / 2 / 2.5 / 3 сек на противников в радиусе.

<details><summary>Оригинал (EN)</summary>

Turn into a tidal wave and travel to target location. You are invulnerable during the effect.

Upon reaching the target, Undertow creates a huge puddle of water for 6 seconds, and deals 40 / 60 / 80 / 100 Magic Damage and applies a 1.5 / 2 / 2.5 / 3 second Silence to enemies within radius.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 |
| Перезарядка | 15 сек / 13 сек / 11 сек / 9 сек |
| Радиус | 350 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — В своей стихии (In My Element)

<img src="../images/abilities/3842.webp" alt="In My Element" loading="lazy" width="80">

Находясь в воде, вы получаете следующие баффы:

- Ловкость: 20 / 30 / 40 / 50

- Скорость передвижения: 15 / 30 / 45 / 60

- Проход сквозь юнитов.

При использовании создаёт постоянную лужу воды с чистым обзором у ваших ног. Одновременно может существовать только 1 постоянная лужа.

Посох мастера: пока вы стоите в воде, создаёт щит со скоростью 20 здоровья в секунду, максимум 340. Пока у вас есть этот щит, считается, что вы находитесь в воде.

<details><summary>Оригинал (EN)</summary>

Gain the following buffs while on water:

- Agility: 20 / 30 / 40 / 50

- Movement Speed: 15 / 30 / 45 / 60

- Unitwalking.

Upon use, spawn a permanent puddle of water with Clearvision at your feet. Can only have 1 permanent puddle at a time.

Staff of the Masters: Generate a shield at a pace of 20 Health per second, up to 340, while standing in the water. While you have this shield, you are considered to be in water.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 20 |
| Перезарядка | 20 сек |
| Время произнесения | 0.5 сек |
| Радиус | 350 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Riptide_Ability3` |

### R — Идеальный шторм (Perfect Storm)

<img src="../images/abilities/3836.webp" alt="Perfect Storm" loading="lazy" width="80">

Призовите Идеальный шторм, покрывая карту водой на 30 сек: вы получаете все баффы «В своей стихии» и становитесь скрытыми на миникарте от противников, пока в радиусе 2000 нет видимых вражеских героев.

Кроме того, все союзные герои в радиусе 1200 получают бонусный урон, равный 15 / 25 / 35% вашей Ловкости, и 20 / 30 / 40 скорости передвижения во время действия. Если вы погибнете, Идеальный шторм завершится раньше.

<details><summary>Оригинал (EN)</summary>

Call down the Perfect Storm, covering the Map in water for 30 seconds, allowing you to receive all the "In My Element" buffs, and become Hidden from the minimap to enemies as long there aren't any visible enemy heroes within 2000 radius.

In addition, all allied heroes within 1200 radius receive Bonus Damage equal to 15 / 25 / 35% of your Agility and 20 / 30 / 40 Movement Speed during the effect. If you die, the Perfect Storm ends early.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 110 сек / 95 сек / 80 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="sand-wraith"></a>

## Песчаный призрак (Sand Wraith)

### Q — Проклятие пустыни (Desert's Curse)

<img src="../images/abilities/1746.webp" alt="Desert's Curse" loading="lazy" width="80">

Призовите бесконечное проклятие Пустыни на врага или точку, выпуская линию песка, наносящую 70 / 120 / 170 / 220 магического урона каждому, кого она заденет.

Враги, задетые или проходящие через песок, получают замедление скорости передвижения 12 / 16 / 20 / 24%.

Находясь на песке или в течение 3 секунд после схода с него, вы можете проходить по любой местности. Заставляет ваши ближайшие иллюзии получить ускорение и атаковать врага, выбранного целью этой способности.

<details><summary>Оригинал (EN)</summary>

Call upon the endless Desert's curse at an enemy or a location, shooting a line of Sand that deals 70 / 120 / 170 / 220 Magic Damage to anyone hit.

Enemies that are hit or walk through the Sand receive a 12 / 16 / 20 / 24% Movement Speed Slow.

While on Sand or for 3 seconds after leaving Sand, you may walk across any terrain. Causes nearby owned illusions to gain Haste & attack the enemy targeted by this ability.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 105 / 110 / 115 / 120 |
| Перезарядка | 16 сек |
| Время произнесения | 0.75 сек |
| Радиус | 150 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_SandWraith_Ability1_Path` |

### W — Песчаные преследователи (Sand Stalkers)

<img src="../images/abilities/1764.webp" alt="Sand Stalkers" loading="lazy" width="80">

Растворитесь в песке на 0.2 секунды, уклоняясь от снарядов и становясь неуязвимым. По возвращении призовите рядом с собой 2 Песчаных преследователя на 20 секунд, наносящих 25 / 30 / 35 / 40% от вашего урона и получающих увеличенный на 400 / 350 / 300 / 250% урон.

<details><summary>Оригинал (EN)</summary>

Dissolve into sand for 0.2 seconds, disjointing projectiles and becoming invulnerable. Upon returning, spawn 2 Sand Stalkers next to you for 20 seconds that deal 25 / 30 / 35 / 40% of your damage and take an increased 400 / 350 / 300 / 250% damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 15 / 25 / 35 / 45 |
| Перезарядка | 30 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Воспламенение (Enkindle)

<img src="../images/abilities/1766.webp" alt="Enkindle" loading="lazy" width="80">

Даёт 15 / 30 / 45 / 60 скорости атаки вам и всем иллюзиям под вашим контролем.

<details><summary>Оригинал (EN)</summary>

Grants 15 / 30 / 45 / 60 Attack Speed to you and all illusions under your control.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Мираж (Mirage)

<img src="../images/abilities/1768.webp" alt="Mirage" loading="lazy" width="80">

Обманите разум всех вражеских героев на карте, создав рядом с каждым из них свою иллюзию. Иллюзии существуют 4 / 5 / 6 секунд.

Вы можете активировать способность повторно, выбрав вражеского героя, чтобы телепортироваться к ближайшей иллюзии и занять её место.

Посох мастера: при телепортации накладывает страх на врагов в большой области на 2 секунды, а затем накладывает на них замедление скорости передвижения 15% на 4 секунды. Также даёт обзор и раскрывает врагов, пока жива иллюзия.

<details><summary>Оригинал (EN)</summary>

Trick the minds of all enemy heroes on the map, spawning an illusion of yourself next to them. Illusions last for 4 / 5 / 6 seconds.

You may activate again by targeting an enemy hero to teleport to the nearest illusion and taking its place.

Staff of the Master: Upon teleporting, fears enemies in a large area for 2 seconds, then applies a 15% Movement Speed Slow to them for 4 seconds. Also Sights and Reveals enemies while the illusion is alive.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 |
| Перезарядка | 130 сек / 120 сек / 110 сек |
| Время произнесения | 0.1 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="scout"></a>

## Разведчик (Scout)

### Q — Исчезновение (Vanish)

<img src="../images/abilities/1780.webp" alt="Vanish" loading="lazy" width="80">

Войдите в скрытность; она действует, пока не закончится мана, пока вы не атакуете, не примените «Выстрел снайпера» или не отключите её.

Скрытность даёт вам невидимость с временем исчезновения 0.5 сек и 10 / 15 / 20 / 25% скорости передвижения, но расходует 4 маны в секунду.

Когда режим скрытности заканчивается, вы получаете 90 / 170 / 250 / 320 скорости атаки на 4 атаки.

<details><summary>Оригинал (EN)</summary>

Enter Stealth until you run out of mana, attack, cast Marksman shot or deactivate.

Stealth grants you Invisiblity with a 0.5 second fade time and 10 / 15 / 20 / 25% Movement Speed, but drains 4 Mana per second.

When Stealth Mode ends, you gain 90 / 170 / 250 / 320 Attack Speed for 4 attacks.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 10 |
| Перезарядка | 6 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Scout_Ability1` |

### W — Электрический глаз (Electric Eye)

<img src="../images/abilities/1783.webp" alt="Electric Eye" loading="lazy" width="80">

Установите Электрический глаз в указанном месте: он даёт обзор и раскрывает невидимых юнитов, но может быть раскрыт ближайшими врагами.

Примените вспомогательную способность, чтобы взорвать ближайший Глаз, накладывая молчание на 3 / 4 / 5 / 6 сек по области.

Можно устанавливать, находясь в скрытности; всего можно установить до 2 / 3 / 4 / 5 Глаз.

<details><summary>Оригинал (EN)</summary>

Place an Electric Eye at target location, granting vision and revealing invisible units but will be Revealed by nearby enemies.

Activate the sub-ability to detonate the nearest Eye, applying a 3 / 4 / 5 / 6 second Silence in the area.

May be placed while in stealth and up to 2 / 3 / 4 / 5 Eyes may be placed.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 25 сек |
| Время произнесения | 0.8 сек |
| Радиус | 450 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Разоружение (Disarm)

<img src="../images/abilities/1790.webp" alt="Disarm" loading="lazy" width="80">

Наделяет вашу следующую атаку критом 1.4 / 1.6 / 1.8 / 2.0x и разоружением на 2 сек. Атаки сокращают перезарядку на 1 сек.

<details><summary>Оригинал (EN)</summary>

Grants your next attack a 1.4 / 1.6 / 1.8 / 2.0x critical and a 2 second Disarm. Attacks reduce the cooldown by 1 second.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 11 сек / 10 сек / 9 сек / 8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Выстрел снайпера (Marksman Shot)

<img src="../images/abilities/1793.webp" alt="Marksman Shot" loading="lazy" width="80">

После непрерывного произнесения в течение 1.5 сек выпустите по врагу разрушительную дальнюю атаку, нанося 250 плюс 16 / 24 / 32% от максимального здоровья цели в виде магического урона, накладывая замедление скорости передвижения на -20 / -30 / -40% на 4 сек и мини-стан.

Посох мастера позволяет использовать способность, не выходя из скрытности, увеличивает её дальность до 3500 ед. и позволяет быстро прыгнуть к цели в течение до 3 сек после попадания.

<details><summary>Оригинал (EN)</summary>

After a 1.5 seconds channel, release a devastating ranged attack on an enemy, dealing 250 plus 16 / 24 / 32% of target's maximum Health in Magic Damage and applying -20 / -30 / -40% Movement Speed for 4 seconds and a mini-stun.

Staff of the Master allows the ability to be used without breaking stealth, increases its range to 3500 units, and allows you to quickly leap towards your target for up to 3 seconds after the shot hits.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 125 / 175 / 225 |
| Перезарядка | 50 сек / 40 сек / 30 сек |
| Время произнесения | 0.3 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Scout_Ability4_Slow` |

<a id="shadowblade"></a>

## Теневой клинок (Shadowblade)

### Q — Взрыв Гаргантюа (Gargantuan's Blast)

<img src="../images/abilities/3944.webp" alt="Gargantuan's Blast" loading="lazy" width="80">

Наносит 70 / 120 / 170 / 220 магического урона и накладывает замедление скорости передвижения на 25% на 2.5 / 3 / 3.5 / 4 сек на противников в радиусе.

Форма Гаргантюа длится 15 сек или до призыва другой формы.

Форма Гаргантюа даёт 4 / 8 / 12 / 16 Силы. Также даёт вам 3 / 6 / 9 / 12 брони и 1 / 2 / 3 / 4 магической брони в первые 3.5 сек формы.

<details><summary>Оригинал (EN)</summary>

Deal 70 / 120 / 170 / 220 Magic Damage and apply a 25% Movement Speed Slow for 2.5 / 3 / 3.5 / 4 seconds to enemies in radius.

Gargantuan form lasts 15 seconds or until another form is summoned.

Gargantuan form grants 4 / 8 / 12 / 16 Strength. Also grants you 3 / 6 / 9 / 12 Armor and 1 / 2 / 3 / 4 Magic Armor for the first 3.5 seconds of the form.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 / 85 / 95 / 105 |
| Перезарядка | 10 сек |
| Время произнесения | 0.1 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_ShadowBlade_Ability1` |

### W — Сифон Финта (Feint's Siphon)

<img src="../images/abilities/3939.webp" alt="Feint's Siphon" loading="lazy" width="80">

Прыгните на целевого юнита. При контакте с противником Финт наносит 70 / 120 / 170 / 220 магического урона и отнимает 10 / 20 / 30 / 40% урона управляемого игроком противника в вашу пользу на 5 сек (0.5x для юнитов-НПС).

Форма Финта длится 15 сек или до призыва другой формы.

Форма Финта даёт 25 / 30 / 35 / 40 скорости передвижения и 4 / 8 / 12 / 16 Ловкости.

<details><summary>Оригинал (EN)</summary>

Leap at target unit. Upon contact with an enemy, Feint deals 70 / 120 / 170 / 220 Magic Damage and drains 10 / 20 / 30 / 40% of a player-controlled enemy's damage to yourself for 5 seconds (0.5x for NPC units).

Feint form lasts 15 seconds or until another form is summoned.

Feint Form grants 25 / 30 / 35 / 40 Movement Speed and 4 / 8 / 12 / 16 Agility.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 / 85 / 95 / 105 |
| Перезарядка | 10 сек |
| Время произнесения | 0.5 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Взгляд Души (Soul's Sight)

<img src="../images/abilities/3934.webp" alt="Soul's Sight" loading="lazy" width="80">

Получите чистый обзор в радиусе 800 ед. вокруг точки применения на 6 сек.

При использовании призывает Душу, которая владеет мечом 15 сек или до призыва другой формы.

Атаки Души имеют дальность 550 и наносят дополнительный магический урон, равный 20 / 40 / 60 / 80% её Интеллекта.

Даёт бонусные 5 / 10 / 15 / 20 Интеллекта, пока действует эта форма.

Ваша первая атака в этой форме в течение следующих 5 сек наносит дополнительно 8 / 16 / 24 / 32 магического урона и накладывает стан на 0.6 / 0.8 / 1 / 1.2 сек. Стоимость маны «Взгляда Души» увеличена, пока действует эта форма.

<details><summary>Оригинал (EN)</summary>

Gain Clearvision in an 800 unit radius around the location on cast for 6 seconds.

Upon use, summons Soul to wield the sword for 15 seconds or until another form is summoned.

Soul's attacks have 550 range and do bonus Magic Damage equal to 20 / 40 / 60 / 80% of his Intelligence.

Grants a bonus 5 / 10 / 15 / 20 Intelligence while in this form.

Your first attack in this form within the next 5 seconds deals a bonus 8 / 16 / 24 / 32 Magic Damage and applies a 0.6 / 0.8 / 1 / 1.2 second Stun. Mana Cost of Soul's Sight is increased while in this form.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 / 60 / 70 / 80 |
| Перезарядка | 10 сек |
| Время произнесения | 0.3 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Сдвиг сущности (Essence Shift)

<img src="../images/abilities/3927.webp" alt="Essence Shift" loading="lazy" width="80">

Примените на героя или на себя, чтобы получить 20 / 25 / 30% базовой характеристики цели. Затем ваша базовая характеристика меняется на ту, которую вы получили. Если ваша базовая характеристика — Сила, ваше макс. здоровье снижается на 2.5 / 1.75 / 1 за каждое очко бонусной Силы, полученной от «Сдвига сущности».

Вы получаете базовую характеристику той формы, которую приняли, применяя на себя.

Посох мастера: сокращает перезарядку до 5 сек и даёт дополнительные уникальные пассивные эффекты в зависимости от вашей базовой характеристики. Сила даёт рассекающий удар, Ловкость даёт проход сквозь юнитов и точный удар, Интеллект даёт вашим атакам кражу маны в зависимости от вашего Интеллекта.

<details><summary>Оригинал (EN)</summary>

Target a hero or yourself to gain 20 / 25 / 30% of the target's primary attribute. Your primary stat then changes to the one that you gained. If Strength is your primary stat, your Max Health is reduced by 2.5 / 1.75 / 1 per point of bonus Strength granted by Essence Shift.

You will gain the primary stat of whatever form you have taken while targetting yourself.

Staff of the Master: Reduces cooldown to 5 seconds and grants additional unique passives based on your primary attribute. Strength grants Cleave, Agility grants UnitWalking & Truestrike, Intelligence gives your attacks Mana Steal based on your Intelligence.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 30 |
| Перезарядка | 30 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="silhouette"></a>

## Силуэт (Silhouette)

### Q — Лотос смерти (Death Lotus)

<img src="../images/abilities/1802.webp" alt="Death Lotus" loading="lazy" width="80">

Пока способность не на перезарядке, 1 / 2 / 3 / 4 клинка вращаются вокруг Силуэт, нанося 45 магического урона вражеским юнитам, сквозь которых они проходят.

Активация выпускает клинки наружу, нанося 75 / 150 / 225 / 300 магического урона врагам, сквозь которых они проходят.

Посох мастера: при атаке вражеского героя клинки летят к цели, нанося 100 магического урона и накладывая 1 заряд Неустанного залпа за каждое попадание клинка, а способность уходит на перезарядку. Каждая автоатака сокращает перезарядку этой способности на 1.5 сек.

<details><summary>Оригинал (EN)</summary>

When off cooldown, 1 / 2 / 3 / 4 blades orbit around Silhouette, dealing 45 Magic Damage to enemy units they pass through.

Activate to shoot the blades outward, dealing 75 / 150 / 225 / 300 Magic Damage to enemies they pass through.

Staff of the Master: when attacking an enemy hero, the blades fly towards the target, dealing 100 Magic Damage and applying 1 stack of Relentless Salvo per blade hit and putting this ability on cooldown. Each autoattack reduces this ability's cooldown by 1.5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 90 / 95 / 100 |
| Перезарядка | 12 сек |
| Время произнесения | 0.5 сек |
| Радиус | 1 000 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Захват дерева (Tree Grapple)

<img src="../images/abilities/1806.webp" alt="Tree Grapple" loading="lazy" width="80">

Укажите точку, чтобы зацепиться и создать цепь к первому встреченному дереву на 6 сек.

Пока Силуэт прикована к дереву, она получает 100 скорости передвижения, а «Захват дерева» заменяется двумя вспомогательными способностями: «Небесный танец» (запускает Силуэт к дереву) и «Болас из бревна» (притягивает дерево к Силуэт).

«Небесный танец» и «Болас из бревна» наносят 80 / 130 / 180 / 230 магического урона и стан на 1 сек юнитам под управлением игроков.

<details><summary>Оригинал (EN)</summary>

Target a location to hook and create a chain to the first tree encountered for 6 seconds.

While Silhouette is chained to a tree, she gains 100 Movement Speed and Tree Grapple is replaced by two sub-abilities, Sky Dance (launches Silhouette to the tree) and Log Bolas (pulling the tree to Silhouette).

Sky Dance and Log Bolas deal 80 / 130 / 180 / 230 Magic Damage and a 1 second Stun to player controlled units.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 120 / 105 / 90 / 75 |
| Перезарядка | 16 сек / 13 сек / 10 сек / 7 сек |
| Время произнесения | 0.25 сек |
| Радиус | 80 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Неустанный залп (Relentless Salvo)

<img src="../images/abilities/1821.webp" alt="Relentless Salvo" loading="lazy" width="80">

Ваши атаки накладывают на цель «Неустанный залп», который действует 10 сек и накапливается до 15 раз. Атаки наносят 4 / 8 / 12 / 16 дополнительного физического урона за каждый заряд «Неустанного залпа» на цели.

После применения умения Силуэт получает 400 скорости атаки на 2 атаки или на 4 сек, если умение не на перезарядке.

Иллюзии могут накладывать заряды «Неустанного залпа», но не наносят дополнительный урон.

<details><summary>Оригинал (EN)</summary>

Your attacks apply Relentless Salvo on the target that lasts 10 seconds and stacks up to 15 times. Attacks deal 4 / 8 / 12 / 16 bonus Physical Damage for each stack of Relentless Salvo on the target.

After activating a skill, Silhouette gains 400 Attack Speed for 2 attacks or 4 seconds if the skill is off cooldown.

Illusions can apply Relentless Salvo charges, but do not deal bonus damage.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 4 сек / 3 сек / 2 сек / 1 сек |
| Заряды | 5 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Тень (Shadow)

<img src="../images/abilities/1825.webp" alt="Shadow" loading="lazy" width="80">

Уклоняется от снарядов, снимает с вас все баффы и дебаффы и создаёт Тень. Тень — это иллюзия, которая существует 20 / 30 / 40 сек, получает 200 / 150 / 100% обычного урона и наносит 100% обычного урона.

Создаёт вспомогательную способность, позволяющую вам поменяться местами с Тенью.

<details><summary>Оригинал (EN)</summary>

Disjoint, dispel all Buffs and Debuffs on yourself and create a Shadow. The Shadow is an illusion that lasts for 20 / 30 / 40 seconds and takes 200 / 150 / 100% of normal damage and deals 100% of normal damage.

Creates a sub-ability which allows you to swap locations with the Shadow.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 100 / 50 |
| Перезарядка | 80 сек |
| Время произнесения | 0.75 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="sir-benzington"></a>

## Сэр Бензингтон (Sir Benzington)

### Q — Рыцарский поединок (Joust)

<img src="../images/abilities/1834.webp" alt="Joust" loading="lazy" width="80">

Ринитесь вперёд в указанном направлении, проходя сквозь первого задетого вражеского героя и останавливаясь, нанося 100 / 170 / 240 / 310 магического урона всем задетым противникам и оглушая их на 1.25 / 1.5 / 1.75 / 2 сек.

<details><summary>Оригинал (EN)</summary>

Charge forward in a target direction passing through the first enemy hero hit and stopping, dealing 100 / 170 / 240 / 310 Magic Damage to all enemies hit and stunning them for 1.25 / 1.5 / 1.75 / 2 seconds .

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 12 сек |
| Время произнесения | 0.6 сек |
| Радиус | 120 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Длинное копьё (Lance-A-Long)

<img src="../images/abilities/1840.webp" alt="Lance-A-Long" loading="lazy" width="80">

Активируйте, чтобы наложить на себя бафф на 4 секунды и сбросить перезарядку вашей атаки. Ваша дальность атаки увеличивается на 150, а ваша следующая атака дополнительно наносит 30 / 60 / 90 / 120 + 15 / 30 / 45 / 60 магического урона за заряд.

Каждая успешная атака добавляет 1 заряд.

Можно переключить на автоприменение при наличии 3 зарядов щелчком правой кнопкой мыши.

Посох мастера пассивно увеличивает дальность атаки на 250 и сокращает перезарядку до 5 секунд.

<details><summary>Оригинал (EN)</summary>

Activate to apply a buff to yourself for 4 seconds and resetting your attack cooldown. Your attack range is increased by 150 and adds 30 / 60 / 90 / 120 + 15 / 30 / 45 / 60 Magic Damage per charge to your next attack.

Each successful attack adds 1 charge.

Can be toggled to auto-cast when at 3 charges by right clicking.

Staff of the Master passively increases Attack Range by 250, and reduces the cooldown to 5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 / 70 / 80 / 90 |
| Перезарядка | 12 сек |
| Заряды | 3 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Пронзатель сердец (Heart Piercer)

<img src="../images/abilities/1843.webp" alt="Heart Piercer" loading="lazy" width="80">

Даёт 100 / 150 / 200 / 250 к дальности атаки и 2 / 3 / 4 / 5 к пробиванию магической брони при нанесении магического урона.

<details><summary>Оригинал (EN)</summary>

Grants 100 / 150 / 200 / 250 Attack Range and 2 / 3 / 4 / 5 Magic Armor Pierce when dealing Magic Damage.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Падение рыцаря (Knightfall)

<img src="../images/abilities/1844.webp" alt="Knightfall" loading="lazy" width="80">

Подпрыгните в воздух после 2 секунд непрерывного произнесения и приземлитесь в указанной точке после секундной задержки.

При приземлении нанесите 300 / 400 / 500 магического урона и наложите затухающее замедление скорости передвижения на 50% на 2 секунды в радиусе 400 / 500 / 600.

<details><summary>Оригинал (EN)</summary>

Leap into the air after a 2 second channel and land at target location after a second delay.

When you land, deal 300 / 400 / 500 Magic Damage and apply a 50% tapering Movement Speed slow for 2 seconds in a 400 / 500 / 600 radius.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 150 / 200 |
| Перезарядка | 120 сек / 110 сек / 100 сек |
| Время произнесения | 0.85 сек |
| Радиус | 400 / 500 / 600 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_SirBenzington_Ability4_Enemy_Slow` |

<a id="slither"></a>

## Слизер (Slither)

### Q — Распыление яда (Poison Spray)

<img src="../images/abilities/1853.webp" alt="Poison Spray" loading="lazy" width="80">

Распылите свои токсины по линии, нанося 75 / 90 / 105 / 120 магического урона и накладывая затухающее замедление скорости передвижения на 50% на 6 сек.

Задетые противники получают дополнительно 15 / 30 / 45 / 60 магического урона каждые 2 секунды в течение 10 секунд.

<details><summary>Оригинал (EN)</summary>

Spray your toxins in a line, dealing 75 / 90 / 105 / 120 Magic Damage and applying a Tapering 50% Movement Speed Slow for 6 Seconds.

Enemies hit take an additional 15 / 30 / 45 / 60 Magic Damage every 2 seconds for 10 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 100 / 115 / 130 |
| Перезарядка | 21 сек / 20 сек / 19 сек / 18 сек |
| Время произнесения | 1 сек |
| Радиус | 125 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Slither_Ability1` |

### W — Токсинный вард (Toxin Ward)

<img src="../images/abilities/1857.webp" alt="Toxin Ward" loading="lazy" width="80">

Призовите токсинный вард в указанной точке на 40 секунд.

Токсинные варды имеют 60 / 110 / 160 / 210 здоровья и наносят 10 / 20 / 30 / 40 физического урона. Атака токсинного варда увеличивает длительность всех периодических дебаффов Слизера на цели на 1 секунду.

Вы можете иметь максимум 1 / 1 / 2 / 3 заряда, получая по 1 каждые 5 секунд.

<details><summary>Оригинал (EN)</summary>

Summon a Toxin Ward at target location for 40 seconds.

Toxin Wards have 60 / 110 / 160 / 210 Health and deal 10 / 20 / 30 / 40 Physical Damage. Toxin ward's attack increases the duration of all of Slither's DoT debuffs on the target by 1 second.

You can have a maximum of 1 / 1 / 2 / 3 charges, gaining 1 every 5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 20 |
| Перезарядка | 0 сек |
| Время произнесения | 1 сек |
| Заряды | 1 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Токсичность (Toxicity)

<img src="../images/abilities/1861.webp" alt="Toxicity" loading="lazy" width="80">

Усиливает ваши атаки, чтобы они наносили дополнительно 48 / 96 / 144 / 192 магического урона в течение 8 секунд. Регенерация здоровья противников снижается на 20 / 40 / 60 / 80% на время действия. Замедляет скорость передвижения на 6 / 9 / 12 / 15%.

<details><summary>Оригинал (EN)</summary>

Enhances your attacks to deal an additional 48 / 96 / 144 / 192 Magic Damage over 8 seconds. Enemies' Health Regeneration is lowered by 20 / 40 / 60 / 80% for the duration. Slows Movement Speed by 6 / 9 / 12 / 15%.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Slither_Ability3` |

### R — Взрыв яда (Poison Burst)

<img src="../images/abilities/1863.webp" alt="Poison Burst" loading="lazy" width="80">

Распространите свой яд на противников в большой области вокруг себя, нанося 420 / 660 / 900 несмертельного магического урона в течение 12 секунд. Даёт обзор вокруг вас при применении.

Посох мастера увеличивает урон до 720 / 1080 / 1440 и делает его смертельным. Сокращает перезарядку до 60 секунд.

<details><summary>Оригинал (EN)</summary>

Spread your poison to enemies in a large area around you, dealing 420 / 660 / 900 non-lethal Magic Damage over 12 seconds. Grants vision around you when cast.

Staff of the Master increases damage to 720 / 1080 / 1440 and makes it lethal. Reduces cooldown to 60 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 175 / 275 / 375 |
| Перезарядка | 110 сек / 95 сек / 80 сек |
| Время произнесения | 1 сек |
| Радиус | 950 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Slither_Ability4` |

<a id="solstice"></a>

## Солнцестояние (Solstice)

### Q — Ослепляющий рывок (Blinding Dash)

<img src="../images/abilities/1871.webp" alt="Blinding Dash" loading="lazy" width="80">

Дневное время

Совершите рывок на врага с бонусом 350 скорости передвижения, 2 / 4 / 6 / 8 брони и 1 / 2 / 3 / 4 магической брони. По достижении цели нанесите 90 / 150 / 210 / 270 магического урона и оглушите на 1.5 секунды.

Ночное время

Совершите рывок на врага с бонусом 350 скорости передвижения, невидимостью и 150 / 200 / 250 / 300 скорости атаки. По достижении цели нанесите 50 / 100 / 150 / 200 магического урона и наложите замедление скорости передвижения на 35% на 3 секунды.

<details><summary>Оригинал (EN)</summary>

Day Time

Charge an enemy with bonus 350 Movement Speed, 2 / 4 / 6 / 8 Armor and 1 / 2 / 3 / 4 Magic Armor. Upon reaching the target, deal 90 / 150 / 210 / 270 Magic Damage and stun for 1.5 seconds.

Night time

Charge an enemy with bonus 350 Movement Speed, invisibility and 150 / 200 / 250 / 300 Attack Speed. Upon reaching the target, deal 50 / 100 / 150 / 200 Magic Damage and apply a 35% Movement Speed Slow for 3 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 12 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Сияющие лучи (Shining Rays)

<img src="../images/abilities/1889.webp" alt="Shining Rays" loading="lazy" width="80">

Дневное время

Призовите солнечные лучи, которые дают вам ясновидение 700 и сжигают ближайших врагов в течение 8 секунд, нанося 15 / 30 / 45 / 60 магического урона в секунду.

Ночное время

Призовите лунный свет, чтобы раскрыть область и дать вам 15 / 30 / 45 / 60 урона от атаки и скорости передвижения на 8 секунд.

<details><summary>Оригинал (EN)</summary>

Day Time

Call down solar rays that grant you 700 Clearvision and burn nearby enemies for 8 seconds, dealing 15 / 30 / 45 / 60 Magic Damage per second.

Night Time

Call down lunar light to reveal an area and grant you 15 / 30 / 45 / 60 Attack Damage and Movement Speed for 8 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 55 / 60 / 65 / 70 |
| Перезарядка | 29 сек / 26 сек / 23 сек / 20 сек |
| Радиус | 700 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Solstice_Ability2_Day` |

### E — Изящные удары (Graceful Strikes)

<img src="../images/abilities/1899.webp" alt="Graceful Strikes" loading="lazy" width="80">

Активируйте, чтобы переключаться между днём и ночью.

Дневное время

Пассивно добавляет к вашей 3-й атаке рассекающий физический урон 65 / 85 / 110 / 135 и вампиризм 10 / 15 / 20 / 25%. Бонусный урон наносит на 120% больше по крипам.

Ночное время

Пассивно добавляет к вашей 3-й атаке 90 / 125 / 160 / 195 физического урона и вампиризм 10 / 15 / 20 / 25%.

Посох мастера убирает перезарядку, увеличивает бонус урона дневного времени на 20 и вампиризм на 15%, а также увеличивает бонус урона ночного времени на 5% от макс. здоровья цели.

<details><summary>Оригинал (EN)</summary>

Activate to switch between Day and Night.

Day Time

Passively adds to your 3rd attack 65 / 85 / 110 / 135 Physical Damage Cleave and 10 / 15 / 20 / 25% Lifesteal. Bonus damage deals 120% more to creeps.

Night Time

Passively adds to your 3rd attack 90 / 125 / 160 / 195 Physical Damage and 10 / 15 / 20 / 25% Lifesteal.

Staff of the Master removes cooldown, increases Day Time Damage Bonus by 20 and Lifesteal by 15% and increases Night Time Damage Bonus by 5% of target's Max Health.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 45 сек |
| Заряды | 3 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Чистый свет (Pure Light)

<img src="../images/abilities/1901.webp" alt="Pure Light" loading="lazy" width="80">

Произносите до 3 секунд, чтобы нанести до 400 / 600 / 800 магического урона в конусе на расстоянии до 1300 ед.

Дневное время

Накладывает постепенно ослабевающее замедление 50% на 6 секунд.

Ночное время

Накладывает страх на 1.5 секунды.

<details><summary>Оригинал (EN)</summary>

Channel for up to 3 seconds to deal up to 400 / 600 / 800 Magic Damage in a cone up to 1300 units away.

Day Time

Applies a 50% tapering slow for 6 seconds.

Night Time

Applies a 1.5 second Fear.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 200 / 250 |
| Перезарядка | 100 сек / 90 сек / 80 сек |
| Время произнесения | 0.1 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Solstice_Ability4_Enemy` |

<a id="soul-reaper"></a>

## Пожинатель душ (Soul Reaper)

### Q — Суд (Judgment)

<img src="../images/abilities/1938.webp" alt="Judgment" loading="lazy" width="80">

Выпускает душу в каждую ближайшую единицу. Души наносят противникам 75 / 150 / 225 / 300 магического урона, а союзников исцеляют на 60 / 85 / 110 / 135.

Посох мастера (Staff of the Master): увеличивает наносимый урон на 10% от текущего здоровья цели, а исцеление — на 5% от недостающего здоровья цели.

<details><summary>Оригинал (EN)</summary>

Release a soul at every nearby unit. Souls deal 75 / 150 / 225 / 300 Magic Damage to enemies while allies are healed for 60 / 85 / 110 / 135.

Staff of the Master: Increases damage dealt by 10% of target's current Health and healing done by 5% of target's missing health.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 120 / 140 / 160 |
| Перезарядка | 9 сек / 8 сек / 7 сек / 6 сек |
| Время произнесения | 1 сек |
| Радиус | 550 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Иссушающее присутствие (Withering Presence)

<img src="../images/abilities/1942.webp" alt="Withering Presence" loading="lazy" width="80">

Медленно истощает жизни врагов вокруг вас, заставляя их терять .4 / .6 / .8 / 1% макс. здоровья в секунду.

Активация удваивает эффект потери здоровья и замедляет врагов на 4 / 6 / 8 / 10% на время действия, но вдвое уменьшает радиус на 10 секунд.

<details><summary>Оригинал (EN)</summary>

Slowly deplete enemies' life totals around you, causing them to lose .4 / .6 / .8 / 1% of their max Health per second.

Activate to double the health loss effect and slow enemies by 4 / 6 / 8 / 10% for the duration but halve the range for 10 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 20 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Нечеловеческая природа (Inhuman Nature)

<img src="../images/abilities/1946.webp" alt="Inhuman Nature" loading="lazy" width="80">

Накапливает до 10 зарядов, когда ближайшие юниты погибают от вас или ваших союзников.

Примените на себя или на союзного героя, чтобы поглотить все заряды и восстановить цели ману в размере 10 / 20 / 30 / 40 за каждый заряд.

Вы можете включить автоприменение этой способности, чтобы всегда поглощать все заряды на себе.

<details><summary>Оригинал (EN)</summary>

Stores up to 10 charges when nearby units are killed by you or your allies.

Target yourself or an allied hero to consume all charges and restore mana equal to 10 / 20 / 30 / 40 per charge to the target.

You may autocast this ability to always consume all charges on yourself.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |
| Время произнесения | 0.5 сек |
| Заряды | 10 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Демоническая казнь (Demonic Execution)

<img src="../images/abilities/1949.webp" alt="Demonic Execution" loading="lazy" width="80">

Проводит демоническую казнь вражеского юнита, оглушая его на 1.5 секунды и нанося 40 / 65 / 90% недостающего здоровья цели как магический урон.

<details><summary>Оригинал (EN)</summary>

Carry out a demonic execution against an enemy unit, stunning them for 1.5 seconds and dealing 40 / 65 / 90% of the target's missing Health as Magic Damage.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 300 / 450 |
| Перезарядка | 100 сек / 85 сек / 70 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="soulstealer"></a>

## Похититель душ (Soulstealer)

### Q — Рука демона (Demon Hand)

<img src="../images/abilities/1923.webp" alt="Demon Hand" loading="lazy" width="80">

Нанесите 100 / 175 / 250 / 325 магического урона каждой цели в радиусе 250 на 3 разных дистанциях.

<details><summary>Оригинал (EN)</summary>

Deal 100 / 175 / 250 / 325 Magic Damage to each target in a 250 radius at 3 different ranges.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 |
| Перезарядка | 10 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Кража душ (Soulsteal)

<img src="../images/abilities/1928.webp" alt="Soulsteal" loading="lazy" width="80">

Даёт душу, когда вы убиваете юнита, вплоть до максимума 10 / 20 / 30 / 40 душ. Каждая душа добавляет 2 к урону от атаки. Убийства героев дают 4 / 6 / 8 / 10 душ.

Смерть заставит вас потерять 40% ваших душ.

Эффект посоха: максимальное число душ увеличено до 20 / 30 / 40 / 50. Также даёт +50 к скорости произнесения.

<details><summary>Оригинал (EN)</summary>

Grants a Soul when you kill a unit, up to a maximum of 10 / 20 / 30 / 40 Souls. Each Soul adds 2 Attack Damage. Hero kills grant 4 / 6 / 8 / 10 Souls.

Dying will cause you to lose 40% of your Souls.

Staff Effect: Max number of Souls increased to 20 / 30 / 40 / 50. Also grants +50 Cast Speed.

</details>

| Параметр | Значение |
| --- | --- |
| Заряды | 10 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Страх (Dread)

<img src="../images/abilities/1929.webp" alt="Dread" loading="lazy" width="80">

Переключаемая.

Даёт 0.5 / 1 / 1.5 / 2 к пробиванию магической брони.

Накладывает -3 / 4 / 5 / 6 к броне на противников рядом с вами.

<details><summary>Оригинал (EN)</summary>

Toggleable.

Grants 0.5 / 1 / 1.5 / 2 Magic Armor Penetration.

Applies -3 / 4 / 5 / 6 Armor to enemies near you.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Взрыв душ (Soul Burst)

<img src="../images/abilities/1931.webp" alt="Soul Burst" loading="lazy" width="80">

Выпустите потоки негативной энергии, питаемые захваченными душами, после 1.4 секунд непрерывного произнесения, нанося до 150 / 225 / 300 + 15 / 22.5 / 30 магического урона за каждую имеющуюся у вас душу противникам в радиусе 100. Урон уменьшается тем сильнее, чем дальше находятся противники.

Накладывает -25% к скорости передвижения и базовому урону на всех поражённых противников на 5 секунд.

<details><summary>Оригинал (EN)</summary>

Release torrents of negative energy fueled by the captured souls after channeling for 1.4 seconds, dealing up to 150 / 225 / 300 + 15 / 22.5 / 30 Magic Damage per Soul you possess to enemies within 100 range. Damage decreases the farther away enemies are.

Applies -25% Movement Speed and Base Damage to all enemies hit for 5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 175 / 200 |
| Перезарядка | 120 сек / 110 сек / 100 сек |
| Время произнесения | 1.4 сек |
| Радиус | 1 000 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Soulstealer_Ability4` |

<a id="succubus"></a>

## Суккуб (Succubus)

### Q — Поражённые (Smitten)

<img src="../images/abilities/4105.webp" alt="Smitten" loading="lazy" width="80">

Поразите вражеских юнитов в радиусе 400 своей красотой, снизив весь их наносимый урон на 20 / 25 / 30 / 35% на 6.25 / 6.5 / 6.75 / 7 сек.

<details><summary>Оригинал (EN)</summary>

Smitten enemy units in a 400 radius with your beauty, reducing all of their damage output by 20 / 25 / 30 / 35% for 6.25 / 6.5 / 6.75 / 7 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 95 / 105 / 115 / 125 |
| Перезарядка | 18 сек |
| Время произнесения | 1 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Сердечная боль (Heartache)

<img src="../images/abilities/4107.webp" alt="Heartache" loading="lazy" width="80">

Разбейте сердце вражеского юнита, нанеся 90 / 160 / 230 / 300 чистого урона и исцелив себя на ту же величину.

<details><summary>Оригинал (EN)</summary>

Break the heart of an enemy unit, dealing 90 / 160 / 230 / 300 True Damage and healing yourself for the same amount.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 110 / 130 / 150 |
| Перезарядка | 15 сек / 14 сек / 13 сек / 12 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Гипноз (Mesmerize)

<img src="../images/abilities/4108.webp" alt="Mesmerize" loading="lazy" width="80">

Загипнотизируйте юнита, наложив сон на 3 / 4 / 5 / 6 сек и отнимая 30 здоровья в секунду, если это противник. Прямой урон снимает сон, а если цель атакуют, сон переносится на атакующего на 3 секунды.

Цель неуязвима в течение первой секунды состояния сна. Вы можете в любой момент снять с себя «Гипноз».

<details><summary>Оригинал (EN)</summary>

Mesmerize a unit, applying a 3 / 4 / 5 / 6 second Sleep, removing 30 Health per second if it's an enemy. Direct damage will remove the Sleep and if attacked, the Sleep is transferred to the attacker for 3 seconds.

The target is invulnerable for the first second of the Sleep state. You can dispel Mesmerize on yourself at any time.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 105 / 110 / 115 / 120 |
| Перезарядка | 15 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Succubus_Ability3` |

### R — Проклятые объятия (Cursed Embrace)

<img src="../images/abilities/4111.webp" alt="Cursed Embrace" loading="lazy" width="80">

Вытягивайте сущность вражеского юнита, непрерывно произнося на нём до 5 секунд, накладывая стан и нанося 100 / 160 / 220 магического урона в секунду. Вытягивает до 25% маны цели и отдаёт её вам в течение действия.

Посох мастера: делает способность не требующей непрерывного произнесения, увеличивает длительность на 1 секунду и сокращает перезарядку на 15 секунд. Имеет дальность привязи 1200 ед.

<details><summary>Оригинал (EN)</summary>

Drain the essence of an enemy unit by channeling on them for up to 5 seconds, applying a Stun and dealing 100 / 160 / 220 Magic Damage per second. Drains up to 25% of the target's mana and gives it to you over the duration.

Staff of the Master: Makes the ability non-channeling, increases duration by 1 second, and reduces cooldown by 15 seconds. Has a leash range of 1200 units.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 250 / 350 |
| Перезарядка | 100 сек / 85 сек / 70 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Succubus_Ability4` |

<a id="swiftblade"></a>

## Быстрый клинок (Swiftblade)

### Q — Бешенство клинка (Blade Frenzy)

<img src="../images/abilities/1956.webp" alt="Blade Frenzy" loading="lazy" width="80">

Впадите в «Бешенство клинка» на 5 сек., нанося 75 / 95 / 115 / 135 магического урона в секунду ближайшим врагам, при этом вы не можете наносить критические удары.

Снимает дебаффы и даёт иммунитет к магии.

<details><summary>Оригинал (EN)</summary>

Work yourself into a Blade Frenzy for 5 seconds, dealing 75 / 95 / 115 / 135 Magic Damage per second to nearby enemies while making you unable to crit.

Dispels debuffs and grants Magic Immunity.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 110 |
| Перезарядка | 33 сек / 28 сек / 23 сек / 18 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Swiftblade_Ability1` |

### W — Контратака (Counter Attack)

<img src="../images/abilities/1962.webp" alt="Counter Attack" loading="lazy" width="80">

Даёт 10 / 15 / 20 / 25% шанс нанести ваш урон от атаки атакующему вражескому герою. Этот эффект отключён, пока активна «Контратака».

Активируйте, чтобы блокировать все входящие автоатаки на 1.6 / 1.9 / 2.2 / 2.5 сек., контратакуя своими автоатаками против следующих 1 / 2 / 3 / 4 атак героев за это время. Эти контратаки срабатывают «Путь меча».

Посох мастера даёт «Контратаке» неуязвимость и эффект «Мигающего удара», когда «Контратака» заканчивается, если вы заблокировали атаку героя, пока она была активна.

<details><summary>Оригинал (EN)</summary>

Grants a 10 / 15 / 20 / 25% chance to deal your Attack Damage to an attacking enemy hero. This effect is disabled while Counter Attack is active.

Activate to block all incoming autoattacks for 1.6 / 1.9 / 2.2 / 2.5 seconds, while countering with your autoattacks against the next 1 / 2 / 3 / 4 hero attacks during this time. These counterattacks proc Way of the Sword.

Staff of the Master grants Counter Attack invulnerability & a Blink Strike effect when Counter Attack expires if you block a hero attack while it was active.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 23 сек / 20 сек / 17 сек / 14 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Путь меча (Way of the Sword)

<img src="../images/abilities/1970.webp" alt="Way of the Sword" loading="lazy" width="80">

Даёт 15 / 20 / 25 / 30% шанс нанести критическую атаку с множителем 1.75x.

<details><summary>Оригинал (EN)</summary>

Grants a 15 / 20 / 25 / 30% chance of dealing a 1.75x critical attack.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Быстрые удары (Swift Slashes)

<img src="../images/abilities/1971.webp" alt="Swift Slashes" loading="lazy" width="80">

Стремительно полосните вражеского юнита и наложите на него мини-стан, а затем вновь полосните его или других ближайших вражеских юнитов, становясь неуязвимым, нанося 200 физического урона и телепортируясь к нему. При применении сбрасывает перезарядку атаки.

«Быстрые удары» наносят до 3 / 5 / 8 ударов, а обычные автоатаки могут срабатывать во время «Быстрых ударов».

Посох мастера увеличивает количество «Быстрых ударов» до 5 / 7 / 10 и снижает перезарядку до 110 / 100 / 90 сек.

<details><summary>Оригинал (EN)</summary>

Swiftly slash an enemy unit and Mini-Stun it and then slash it or other nearby enemy units again, becoming invulnerable and dealing 200 Physical Damage and teleporting to it. Resets attack cooldown when cast.

Swift Slashes up to 3 / 5 / 8 slashes and regular autoattack instances can trigger while Swift Slashing.

Staff of the Master increases the Swift Slashes count to 5 / 7 / 10 and reduces cooldown to 110 / 100 / 90 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 275 / 350 |
| Перезарядка | 130 сек / 120 сек / 110 сек |
| Время произнесения | 1.7 сек / 2.5 сек / 3.7 сек |
| Радиус | 400 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Swiftblade_Ability4` |

<a id="tarot"></a>

## Таро (Tarot)

### Q — Рикошет (Ricochet)

<img src="../images/abilities/4045.webp" alt="Ricochet" loading="lazy" width="80">

Выпустите болт в целевого противника, нанося 75% вашего урона от атаки + 60 / 80 / 100 / 120 физического урона и накладывая постепенно ослабевающее замедление скорости передвижения на 60% на 4 сек на всех юнитов в радиусе от первоначальной цели.

Болт отскочит до 2 / 4 / 6 / 8 раз к ближайшим противникам, нанося им незначительный физический урон.

Если прокачан «Счастливый жребий», первоначальное попадание и отскоки могут нанести критический удар.

<details><summary>Оригинал (EN)</summary>

Fire a bolt at target enemy, dealing 75% of your Attack Damage + 60 / 80 / 100 / 120 Physical Damage and applying a 60% tapering Movement Speed Slow for 4 seconds to all units within radius of the initial target.

The Bolt will bounce up to 2 / 4 / 6 / 8 times to nearby enemies, dealing minor Physical Damage to them.

If Luck of the Draw is leveled, the initial impact and bounces can Crit.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 90 / 95 / 100 |
| Перезарядка | 13 сек |
| Время произнесения | 0.6 сек |
| Радиус | 650 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Дальний взор (Far Scry)

<img src="../images/abilities/4050.webp" alt="Far Scry" loading="lazy" width="80">

Пометьте вражеского героя на 8 / 10 / 12 / 14 сек.

Когда вы атакуете, ваша атака отскакивает к помеченной цели, если она находится в радиусе 800 ед. от вашей основной цели. При атаке помеченной цели она отскочит к ближайшему вражескому герою в радиусе.

Помеченная цель не может уклоняться от атак, имеет -20 / 30 / 40 / 50% брони и становится видимой и раскрытой.

Если прокачан «Счастливый жребий», вы получаете фиксированные +10% шанса критического удара по помеченной цели.

<details><summary>Оригинал (EN)</summary>

Mark an enemy hero for 8 / 10 / 12 / 14 seconds.

When you attack, your Attack will bounce to the Marked Target if they are within a 800 unit radius of your main target. If attacking the Marked target, it will bounce to the closest nearby enemy hero within radius.

A Marked target cannot dodge attacks, has -20 / 30 / 40 / 50% Armor, and becomes Sighted & Revealed.

If Luck of the Draw is leveled, you gain a flat +10% Critical Chance against the Marked target.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 30 / 35 / 40 / 45 |
| Перезарядка | 25 сек / 23 сек / 21 сек / 19 сек |
| Время произнесения | 0.05 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Связанные судьбой (Bound by Fate)

<img src="../images/abilities/4060.webp" alt="Bound by Fate" loading="lazy" width="80">

Примените на вражеского юнита, чтобы наложить замедление скорости передвижения на 30% и связать его с ближайшим вражеским юнитом (приоритет отдаётся героям) на 6 сек.

Если два связанных юнита погибнут или разойдутся дальше чем на 675 ед., связь разрывается и притягивает их друг к другу, накладывая стан на 1.25 / 1.5 / 1.75 / 2 сек и нанося 80 / 160 / 240 / 320 магического урона.

Магический урон и длительность стана снижаются до 50% эффективности для связанного юнита, если другой связанный юнит убит и не является героем.

<details><summary>Оригинал (EN)</summary>

Target an enemy unit to apply a 30% Movement Speed Slow, and Bind it to the closest enemy unit (prioritizes heroes) for 6 seconds.

If the two Bound units die or move further than 675 units apart, the Bind snaps and pulls them together, applying a 1.25 / 1.5 / 1.75 / 2 second Stun and dealing 80 / 160 / 240 / 320 Magic Damage.

Magic Damage and Stun Duration is reduced to 50% effectiveness for the Bound unit if the other Bound unit is killed and is a non-hero unit.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 25 сек / 21 сек / 17 сек / 13 сек |
| Время произнесения | 0.6 сек |
| Радиус | 500 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Счастливый жребий (Luck of the Draw)

<img src="../images/abilities/4069.webp" alt="Luck of the Draw" loading="lazy" width="80">

Даёт 25% шанс совершить критический удар с множителем 2 / 2.8 / 3.6x при атаке.

Посох мастера: позволяет активировать эту способность, чтобы усилить ваше следующее применение базовой способности.

Рикошет: разоружает и накладывает молчание на всех противников, поражённых первоначальным взрывом, на 2 сек.

Дальний взор: следующие 4 атаки по цели получают +165 к скорости атаки.

Связанные судьбой: связывает дополнительную пару противников и сковывает всех противников, затронутых таким образом.

<details><summary>Оригинал (EN)</summary>

Grants a 25% chance to perform a 2 / 2.8 / 3.6x Critical Hit on attack.

Staff of the Master: Allows you to activate this ability to empower your next basic ability cast.

Ricochet: Disarms and Silences all enemies hit by the initial blast for 2 seconds.

Far Scry: The next 4 attacks against the target gain 165 Attack Speed.

Bound by Fate: Binds an additional pair of enemies and restrains all enemies affected this way.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="tempest"></a>

## Темпест (Tempest)

### Q — Ледяные удары (Glacial Blasts)

<img src="../images/abilities/1977.webp" alt="Glacial Blasts" loading="lazy" width="80">

Поразите вражеское существо ледяным холодом 3 раза, нанося 30 / 50 / 70 / 90 магического урона и оглушая на 0.25 / 0.5 / 0.75 / 1 секунды при каждом попадании. Попадания происходят с интервалом в 2 секунды.

Эффект Посоха мастера: тип урона меняется на истинный.

<details><summary>Оригинал (EN)</summary>

Blast an enemy unit with glacial ice 3 times, dealing 30 / 50 / 70 / 90 Magic Damage and stunning for 0.25 / 0.5 / 0.75 / 1 seconds with each instance. Instances occur in 2 second intervals.

Staff of the Master effect: Damage Type is changed to True.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 110 / 130 / 150 / 160 |
| Перезарядка | 15 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Элементаль (Elemental)

<img src="../images/abilities/1979.webp" alt="Elemental" loading="lazy" width="80">

Пожертвуйте крипом, чтобы призвать 3 элементалей, существующих 35 секунд. После того как элементаль атакует 6 раз, он разделится на двух элементалей. Элементали имеют дальнюю атаку с 20 / 26 / 32 / 38 физического урона и 240 / 270 / 300 / 330 здоровья.

Уровень 1 этой способности не может целиться в союзные существа.

Эффект Посоха мастера: тип урона меняется на истинный.

<details><summary>Оригинал (EN)</summary>

Sacrifice a creep to spawn 3 Elementals that last for 35 seconds. After an Elemental attacks 6 times, it will split into two elementals. Elementals have a ranged attack of 20 / 26 / 32 / 38 Physical Damage and 240 / 270 / 300 / 330 Health.

Level 1 of this ability cannot target allied units.

Staff of the Master effect: Damage Type is changed to True.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 |
| Перезарядка | 30 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Метеор (Meteor)

<img src="../images/abilities/1984.webp" alt="Meteor" loading="lazy" width="80">

Переместитесь к целевой точке и призовите метеор при приземлении.

Пламя метеора длится 8 секунд и наносит 2 / 3 / 4 / 5% от макс. здоровья врага в виде истинного урона в секунду.

Уходит в перезарядку на 3 секунды при получении урона от вражеских игроков.

<details><summary>Оригинал (EN)</summary>

Travel to target location and spawn a Meteor on landing.

The Meteor's flames last 8 seconds and deals 2 / 3 / 4 / 5% of the enemy's Max Health as True Damage per second.

Goes on a 3 second cooldown when taking damage from enemy players.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 95 / 110 / 125 / 140 |
| Перезарядка | 40 сек / 35 сек / 30 сек / 25 сек |
| Время произнесения | 0.85 сек |
| Радиус | 400 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Элементальная пустота (Elemental Void)

<img src="../images/abilities/1993.webp" alt="Elemental Void" loading="lazy" width="80">

Создайте канал Элементальной пустоты в целевой точке на срок до 4 секунд. Враги, находящиеся в пустоте, оглушены, притягиваются к центру и получают до 200 / 400 / 600 магического урона.

Эффект Посоха: тип урона меняется на истинный, а перезарядка уменьшается до 120 секунд.

<details><summary>Оригинал (EN)</summary>

Channel an Elemental Void in target location for up to 4 seconds. Enemies who are in the Void are Stunned, pulled towards the center, and take up to 200 / 400 / 600 Magic Damage.

Staff Effect: Damage Type is changed to True, and decreases cooldown to 120 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 275 / 325 / 375 |
| Перезарядка | 180 сек / 160 сек / 140 сек |
| Время произнесения | 0.3 сек |
| Радиус | 420 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Tempest_Ability4_Pull` |

<a id="the-chipper"></a>

## Дробитель (The Chipper)

### Q — Ракетный залп (Rocket Barrage)

<img src="../images/abilities/513.webp" alt="Rocket Barrage" loading="lazy" width="80">

Выпустите ракету в указанном направлении, поражая первого врага, которого она коснётся. Ракета наносит 90 / 100 / 110 / 120 магического урона и накладывает мини-стан. Она наносит дополнительно 7% макс. здоровья небоссовым юнитам, если пролетела 2000 ед. или больше.

Если цель поражена «Смоляным броском», она будет гореть, получая 15 / 20 / 25 / 30 магического урона в секунду за каждое попадание ракеты. Ракета даёт обзор вокруг себя.

Максимум 1 / 2 / 3 / 4 заряда, время восстановления заряда — 3 / 2.66 / 2.33 / 2 сек.

Посох мастера: увеличивает количество зарядов до 3 / 4 / 5 / 6, а урон теперь наносится в радиусе 250.

<details><summary>Оригинал (EN)</summary>

Shoot a rocket in target direction, hitting the first enemy it touches. The rocket deals 90 / 100 / 110 / 120 Magic Damage and applies a Mini-Stun. It deals an additional 7% Max Health to non-boss units if it travelled 2000 units or more.

If the target is affected by Tar Toss, they will burn for 15 / 20 / 25 / 30 Magic Damage per second for each rocket hit. The rocket grants vision around itself.

Max of 1 / 2 / 3 / 4 charges and recharge time of 3 / 2.66 / 2.33 / 2 seconds.

Staff of the Master: Increases number of charges to 3 / 4 / 5 / 6, and damage is now dealt in a 250 radius.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 40 / 50 / 60 / 70 |
| Перезарядка | 0 сек |
| Радиус | 75 |
| Заряды | 1 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Смоляной бросок (Tar Toss)

<img src="../images/abilities/519.webp" alt="Tar Toss" loading="lazy" width="80">

Залейте указанную точку смолой, накладывая на вражеских юнитов в центре до -20 / -40 / -60 / -80% скорости передвижения и -10 / -20 / -30 / -40% скорости атаки на срок до 2 / 3 / 4 / 5 сек.

Чем дальше юнит от центра смолы, тем слабее замедление.

<details><summary>Оригинал (EN)</summary>

Smother target location in tar, applying up to -20 / -40 / -60 / -80% Movement Speed and -10 / -20 / -30 / -40% Attack Speed to enemy units at the center for up to 2 / 3 / 4 / 5 seconds .

The further away a unit is from the center of the tar, the weaker the slow.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 / 65 / 80 / 95 |
| Перезарядка | 18 сек / 15 сек / 12 сек / 9 сек |
| Время произнесения | 0.75 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Chipper_Ability2_Tooltip` |

### E — Фокусный буфер (Focus Buffer)

<img src="../images/abilities/524.webp" alt="Focus Buffer" loading="lazy" width="80">

Направьте энергию нейтронного поля, чтобы защитить союзника на 20 сек., поглощая 105 / 200 / 295 / 380 магического урона.

Вы получаете ману, равную половине поглощённого урона.

<details><summary>Оригинал (EN)</summary>

Channel the energy of a neutron field to shield to an Ally for 20 seconds, absorbing 105 / 200 / 295 / 380 Magic Damage.

You receive mana equal to half the damage absorbed.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 |
| Перезарядка | 15 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Chipper_Ability3_Buff` |

### R — Схватка с пилами (Sawblade Showdown)

<img src="../images/abilities/526.webp" alt="Sawblade Showdown" loading="lazy" width="80">

Создайте в линию пильные лезвия, которые существуют 8 сек.

Наносит 200 / 300 / 400 магического урона врагам, коснувшимся лезвий, после чего — 75 / 125 / 175 магического урона в секунду и обездвиживание, пока они касаются лезвий.

<details><summary>Оригинал (EN)</summary>

Create Saw Blades in a line that last for 8 seconds.

Deals 200 / 300 / 400 Magic Damage to enemies who touch the blades, followed by 75 / 125 / 175 Magic Damage per second and Restrain if they are touching the blades.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 140 / 180 / 220 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Время произнесения | 0.5 сек |
| Радиус | 400 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Chipper_Ability4_DOT` |

<a id="the-dark-lady"></a>

## Тёмная леди (The Dark Lady)

### Q — Тёмные клинки (Dark Blades)

<img src="../images/abilities/3982.webp" alt="Dark Blades" loading="lazy" width="80">

Наделите ваши Тёмные клинки злобной энергией на 3 / 4 / 5 / 6 секунд, даруя вашим атакам бонус 35 / 50 / 65 / 80% базового урона и молчание на 2.5 секунды при попадании.

<details><summary>Оригинал (EN)</summary>

Empower your Dark Blades with malicious energy for 3 / 4 / 5 / 6 seconds, granting your attacks a bonus of 35 / 50 / 65 / 80% Base Damage and a 2.5 seconds Silence on hit.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 / 85 / 95 / 105 |
| Перезарядка | 16 сек / 14 сек / 12 сек / 10 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_DarkLady_Ability1` |

### W — Осквернение души (Taint Soul)

<img src="../images/abilities/3985.webp" alt="Taint Soul" loading="lazy" width="80">

Оскверните душу врага, нанося 75 / 100 / 125 / 150 магического урона и накладывая затухающее замедление скорости передвижения 60% на 2 / 3 / 4 / 5 секунд.

<details><summary>Оригинал (EN)</summary>

Taint an enemy's soul, dealing 75 / 100 / 125 / 150 Magic Damage and applying a tapering 60% Movement Speed Slow for 2 / 3 / 4 / 5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 40 |
| Перезарядка | 6 сек |
| Время произнесения | 0.5 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_DarkLady_Ability2` |

### E — Стремительные удары (Charging Strikes)

<img src="../images/abilities/3987.webp" alt="Charging Strikes" loading="lazy" width="80">

Устремитесь к целевой точке, огибая препятствия и мгновенно атакуя любого врага, нанося на 15% меньше урона каждому последующему задетому врагу.

После рывка вы получаете 30 / 45 / 60 / 75 скорости атаки на 6 секунд.

Посох мастера: увеличивает дальность применения до 750/850/950/1050 и отменяет снижение урона. Убийства обновляют перезарядку этой способности, а непрямые убийства и помощи уменьшают её на 50%.

<details><summary>Оригинал (EN)</summary>

Charge towards target location, pathing around obstacles and instantly attacking any enemy, dealing 15% less damage to each subsequent enemy hit.

After the charge, you gain 30 / 45 / 60 / 75 Attack Speed for 6 seconds.

Staff of the Master: Increases cast range to 750/850/950/1050 and no longer deals reduced damage. Kills refresh the cooldown of this ability, while indirect kills and assists reduce it by 50%.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 |
| Перезарядка | 15 сек / 13 сек / 11 сек / 9 сек |
| Время произнесения | 0.1 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_DarkLady_Ability3_Attackspeed` |

### R — Покров тьмы (Cover of Darkness)

<img src="../images/abilities/3992.webp" alt="Cover of Darkness" loading="lazy" width="80">

Отравите разум вражеских героев в области, накладывая замедление скорости передвижения 20 / 25 / 30% и разобщённый обзор на 4 / 5 / 6 секунд, уменьшая их дальность обзора до 500 / 450 / 400 ед. и убирая любой обзор, получаемый ими из источников, кроме них самих.

<details><summary>Оригинал (EN)</summary>

Poison the minds of enemy heroes in an area, applying 20 / 25 / 30% Movement Speed Slow and Unlinked Vision for 4 / 5 / 6 seconds, reducing their Vision Range to 500 / 450 / 400 units and removing any sight they gain from sources other than themselves.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 125 / 150 |
| Перезарядка | 120 сек |
| Время произнесения | 0.8 сек |
| Радиус | 800 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_DarkLady_Ability4` |

<a id="the-gladiator"></a>

## Гладиатор (The Gladiator)

### Q — Ловушка (Pitfall)

<img src="../images/abilities/985.webp" alt="Pitfall" loading="lazy" width="80">

Призовите Ловушку в указанном месте. Спустя 1.5 сек она подбрасывает вражеских юнитов в воздух на 1.5 сек, накладывает на них замедление скорости передвижения на 30% на 1 / 2 / 3 / 4 сек и наносит 75 / 150 / 225 / 300 магического урона.

После срабатывания даёт временный обзор вокруг Ловушки.

<details><summary>Оригинал (EN)</summary>

Summon a Pitfall at target location. After a 1.5 second delay, tosses enemy units in the air for 1.5 seconds and applies a 30% Movement Speed Slow for 1 / 2 / 3 / 4 seconds while also dealing 75 / 150 / 225 / 300 Magic Damage.

Grants temporary vision around the Pitfall after triggering.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 16 сек / 14 сек / 12 сек / 10 сек |
| Время произнесения | 0.2 сек |
| Радиус | 200 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Gladiator_Ability1` |

### W — Дуэль (Showdown)

<img src="../images/abilities/992.webp" alt="Showdown" loading="lazy" width="80">

Отметьте юнита для Дуэли: если это противник, он вернётся в отмеченную точку через 4 сек, а если союзник — через 7 сек. Способность можно применить повторно, чтобы вернуть юнита раньше. Даёт временный обзор вокруг метки Дуэли.

<details><summary>Оригинал (EN)</summary>

Mark a unit for Showdown, returning it to its marked location after 4 seconds if it's an enemy, or 7 seconds if it's an ally. It can be activated again to return the unit earlier. Grants temporary vision around the Showdown mark.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 |
| Перезарядка | 20 сек / 18 сек / 16 сек / 14 сек |
| Время произнесения | 0.4 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Gladiator_Ability2` |

### • — Бичевание (Flagellation)

<img src="../images/abilities/997.webp" alt="Flagellation" loading="lazy" width="80">

Усильте свою следующую атаку, добавив 20 / 40 / 60 / 80 бонусного урона и 100% чистого урона рассечением в области 380 / 420 / 460 / 500.

При атаке союзных юнитов добавляется лишь 0.5x бонусного урона.

<details><summary>Оригинал (EN)</summary>

Empower your next attack with 20 / 40 / 60 / 80 Bonus Damage and 100% True Damage Cleave in a 380 / 420 / 460 / 500 AoE.

Only adds 0.5x Bonus Damage when attacking ally units.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 10 сек / 8 сек / 6 сек / 4 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Призыв к оружию (Call to Arms)

<img src="../images/abilities/1000.webp" alt="Call to Arms" loading="lazy" width="80">

Призовите Колесницу, которая движется к указанной точке и наделяет союзников на своём пути +10% скорости передвижения и -50% получаемого урона на 6 сек. Сниженный урон наносится как снятие здоровья по окончании действия баффа.

Враги в конечной точке Колесницы получают 300 / 450 / 600 магического урона и оглушаются на 1 сек. Колесница даёт обзор во время движения и временный обзор после столкновения.

Посох мастера: позволяет союзным героям запрыгнуть в Колесницу, увеличивая урон на 10% и радиус на 75 за каждого союзного героя, при этом они больше не получают отложенный урон по окончании действия баффа.

<details><summary>Оригинал (EN)</summary>

Summon a Chariot that travels towards target location buffing allies in its path with 10% Movement Speed and -50% incoming damage for 6 seconds. The reduced damage is dealt as HP removal at the end of the buff.

Enemies at the Chariot's final location receive 300 / 450 / 600 Magic Damage and are stunned for 1 second. The Chariot grants vision while in motion & temporary vision after impact.

Staff of the Master: allows ally heroes to hop into the Chariot, increasing the damage by 10% and radius by 75 per ally hero, while no longer taking the delayed damage at the end of the buff.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 200 / 250 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Время произнесения | 0.4 сек |
| Радиус | 450 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Gladiator_Ability4` |

<a id="the-madman"></a>

## Безумец (The Madman)

### Q — Подкрадывание (Stalk)

<img src="../images/abilities/1196.webp" alt="Stalk" loading="lazy" width="80">

Даёт Подкрадывание на 3.5 секунды, обеспечивая скрытность с временем исчезновения 0.5 секунды и +50 / 75 / 100 / 125% скорости передвижения. Пока действует Подкрадывание, вы наносите 90 / 100 / 110 / 120 магического урона любому врагу, сквозь которого проходите.

<details><summary>Оригинал (EN)</summary>

Gain Stalk for 3.5 seconds, granting you Stealth with a 0.5 second fade time and +50 / 75 / 100 / 125% Movement Speed. While Stalk is active, you deal 90 / 100 / 110 / 120 Magic Damage to any enemy you pass through.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 |
| Перезарядка | 9 сек / 8 сек / 7 сек / 6 сек |
| Радиус | 175 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Madman_Ability1` |

### W — Кувырок (Barrel Roll)

<img src="../images/abilities/1200.webp" alt="Barrel Roll" loading="lazy" width="80">

Быстро катится в указанную точку и обратно, нанося 100 / 165 / 230 / 295 магического урона и замедляя скорость передвижения на -30 / -37 / -44 / -50% на 3.5 секунды врагам, сквозь которых проходите.

<details><summary>Оригинал (EN)</summary>

Quickly roll to target location and back, dealing 100 / 165 / 230 / 295 Magic Damage and slowing Movement Speed by -30 / -37 / -44 / -50% for 3.5 seconds to enemies passed through.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 110 |
| Перезарядка | 13 сек |
| Время произнесения | 0.1 сек |
| Радиус | 175 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Madman_Ability2_Snare` |

### • — Порез (Gash)

<img src="../images/abilities/1207.webp" alt="Gash" loading="lazy" width="80">

Даёт 5 / 6 / 7 / 8% дополнительного урона на 3 секунды при нанесении непериодического урона.

Суммируется до 3 / 4 / 5 / 6 раз на одном и том же враге.

<details><summary>Оригинал (EN)</summary>

Grants 5 / 6 / 7 / 8% bonus damage for 3 seconds when dealing non-DoT Damage.

Stacks up to 3 / 4 / 5 / 6 times on the same enemy.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Madman_Ability3_Enemy` |

### R — Берсерк (Berserk)

<img src="../images/abilities/1209.webp" alt="Berserk" loading="lazy" width="80">

Даёт 5 / 7 / 9% скорости передвижения и 80 / 120 / 160 скорости атаки на 30 секунд.

Посох мастера (Staff of the Master): пока эффект активен, откладывает вашу смерть на 4 секунды и обновляет перезарядку ваших прочих заклинаний при срабатывании. Длительность отсрочки смерти увеличивается на 4 секунды за каждое совершённое вами убийство.

<details><summary>Оригинал (EN)</summary>

Gain 5 / 7 / 9% Movement Speed and 80 / 120 / 160 Attack Speed for 30 seconds.

Staff of the Master Delays your death for 4 seconds while active and refreshes your other spell cooldowns upon triggering. Death delay duration extends by 4 seconds for every kill you get.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 70 / 100 / 130 |
| Перезарядка | 55 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Madman_Ability4` |

<a id="thunderbringer"></a>

## Громовержец (Thunderbringer)

### Q — Цепная молния (Chain Lightning)

<img src="../images/abilities/2001.webp" alt="Chain Lightning" loading="lazy" width="80">

Поражает вражеского юнита молнией, которая перескакивает между 3 / 5 / 7 / 9 ближайшими врагами, нанося каждому 85 / 100 / 115 / 130 магического урона.

<details><summary>Оригинал (EN)</summary>

Zap an enemy unit with lightning, bouncing between the closest 3 / 5 / 7 / 9 enemies, dealing 85 / 100 / 115 / 130 Magic Damage to each.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 65 / 70 / 75 / 80 |
| Перезарядка | 2 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Разряд молнии (Blast of Lightning)

<img src="../images/abilities/2003.webp" alt="Blast of Lightning" loading="lazy" width="80">

Поражает вражеского юнита громовой молнией, нанося 105 / 180 / 255 / 330 магического урона и оглушая на 0.1 / 0.2 / 0.3 / 0.4 секунды. Даёт 1000/700 ясного обзора днём/ночью и раскрывает юнитов в скрытности на 5 секунд.

Можно применить на союзника, чтобы вместо этого дать ему 60 / 75 / 90 / 105 скорости передвижения на 5 секунд.

<details><summary>Оригинал (EN)</summary>

Blast an enemy unit with thunder lightning, dealing 105 / 180 / 255 / 330 Magic Damage and Stunning for 0.1 / 0.2 / 0.3 / 0.4 seconds. Provides 1000/700 day/night clearvision and reveals stealthed units for 5 seconds.

Can target an Ally to instead grant 60 / 75 / 90 / 105 Movement Speed for 5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 105 / 120 / 135 |
| Перезарядка | 6 сек |
| Время произнесения | 1 сек |
| Радиус | 450 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Громоотвод (Lightning Rod)

<img src="../images/abilities/2008.webp" alt="Lightning Rod" loading="lazy" width="80">

Наносит вражеским героям 2.5 / 4 / 5.5 / 7% их текущего здоровья в виде магического урона каждый раз, когда вы наносите им урон способностями. Урон уменьшается вдвое, если поражённый герой находится дальше 1100 ед. от вас.

<details><summary>Оригинал (EN)</summary>

Deals 2.5 / 4 / 5.5 / 7% of their current health in Magic Damage to enemy heroes each time you deal Ability Damage to them. Damage is reduced to half if affected hero is farther than 1100 units from you.

</details>

| Параметр | Значение |
| --- | --- |
| Радиус | 900 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Грозовая туча (Thunder Cloud)

<img src="../images/abilities/2009.webp" alt="Thunder Cloud" loading="lazy" width="80">

Создаёт грозовую тучу в указанной точке на 9 секунд, выпуская 4 / 5 / 6 ударов молнии за время действия, поражая всех вражеских юнитов в радиусе 600, нанося 250 магического урона и накладывая на врагов замедление скорости передвижения 25% на 1 секунду.

<details><summary>Оригинал (EN)</summary>

Spawn a Thunder Cloud at target location for 9 seconds, releasing 4 / 5 / 6 lightning strikes over the duration, hitting all enemy units in a 600 radius, dealing 250 Magic Damage and applying a 25% Movement Speed Slow to enemies for 1 second.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 225 / 325 / 425 |
| Перезарядка | 100 сек / 90 сек / 80 сек |
| Время произнесения | 1 сек |
| Радиус | 600 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="torturer"></a>

## Мучитель (Torturer)

### Q — Цепная реакция (Chain Reaction)

<img src="../images/abilities/2015.webp" alt="Chain Reaction" loading="lazy" width="80">

Призовите могучие цепи, затрудняющие передвижение ближайших противников, нанеся 65 / 130 / 195 / 260 магического урона и оглушив на 1.25 / 1.5 / 1.75 / 2 сек.

<details><summary>Оригинал (EN)</summary>

Summon powerful chains that impede nearby enemies, dealing 65 / 130 / 195 / 260 Magic Damage and stunning for 1.25 / 1.5 / 1.75 / 2 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 105 / 120 / 135 / 150 |
| Перезарядка | 9 сек |
| Время произнесения | 1 сек |
| Радиус | 225 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Пронзание (Impalement)

<img src="../images/abilities/2017.webp" alt="Impalement" loading="lazy" width="80">

Призовите вокруг себя вихрь клинков на 8 секунд, которые поражают одну случайную цель каждые 0.25 секунды, нанося 9.375 / 18.75 / 28.125 / 37.5 физического урона.

Клинки наносят в общей сложности 300 / 600 / 900 / 1200 физического урона, могут поражать строения с 50% урона и не исчезают после вашей смерти.

<details><summary>Оригинал (EN)</summary>

Summon a torment of blades around you for 8 seconds that hit one random target every 0.25 seconds for 9.375 / 18.75 / 28.125 / 37.5 Physical Damage.

The blades deal a total of 300 / 600 / 900 / 1200 Physical Damage, can hit Buildings for 50% damage, and do not stop when you are killed.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 95 / 115 / 135 / 155 |
| Перезарядка | 30 сек / 28 сек / 26 сек / 24 сек |
| Время произнесения | 0.8 сек |
| Радиус | 500 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Мучительные оковы (Agonizing Bonds)

<img src="../images/abilities/2019.webp" alt="Agonizing Bonds" loading="lazy" width="80">

Обвейте вражеского юнита сжимающимися цепями, нанеся 80 / 140 / 200 / 260 магического урона ему и ближайшим 3 / 4 / 5 / 6 противникам.

Все поражённые юниты притягиваются к основной цели.

<details><summary>Оригинал (EN)</summary>

Wrap an enemy unit with constricting chains, dealing 80 / 140 / 200 / 260 Magic Damage to it and the nearest 3 / 4 / 5 / 6 enemies.

All units hit are pulled towards the main target.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 115 / 130 / 145 |
| Перезарядка | 5 сек |
| Время произнесения | 1 сек |
| Радиус | 600 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Мучение (Torment)

<img src="../images/abilities/2023.webp" alt="Torment" loading="lazy" width="80">

Включите, чтобы наносить 65 / 120 / 175 магического урона в секунду всем противникам вокруг вас. Расходует 20 / 35 / 50 маны в секунду.

Применение неультимативной способности даёт Мучителю 4 / 7 / 10 к регенерации здоровья в секунду на 4 секунды.

Посох мастера увеличивает урон до 90 / 165 / 240. Молчание больше не отключает автоматически эту способность.

<details><summary>Оригинал (EN)</summary>

Toggle on to deal 65 / 120 / 175 Magic Damage per second to all enemies around you. Drains 20 / 35 / 50 Mana per second.

Using a non-ultimate ability grants Torturer 4 / 7 / 10 Health Regeneration per second for 4 seconds.

Staff of the Master increases the damage to 90 / 165 / 240. Silences no longer auto-toggle off this skill.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 40 / 70 / 100 |
| Перезарядка | 0.75 сек |
| Радиус | 400 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="tundra"></a>

## Тундра (Tundra)

### Q — Пронзающие осколки (Piercing Shards)

<img src="../images/abilities/2031.webp" alt="Piercing Shards" loading="lazy" width="80">

Бросьте в указанное место две изгибающиеся волны смертоносных Пронзающих осколков, каждая из которых наносит 70 / 105 / 140 / 175 магического урона. Уничтожает деревья.

Посох мастера сокращает перезарядку этой способности до 4 сек.

<details><summary>Оригинал (EN)</summary>

Throw two curving waves of deadly Piercing Shards at target location, with each wave dealing 70 / 105 / 140 / 175 Magic Damage. Destroys trees.

Staff of the Master reduces this ability's cooldown to 4 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 85 / 90 / 95 / 100 |
| Перезарядка | 12 сек |
| Время произнесения | 0.8 сек |
| Радиус | 150 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Холодный приём (Cold Shoulder)

<img src="../images/abilities/2036.webp" alt="Cold Shoulder" loading="lazy" width="80">

Бросьтесь на противника сквозь любой рельеф, атакуя его при столкновении и накладывая замедление скорости передвижения на 40% на 2 сек. В течение следующих 8 сек любой союзник, атакующий цель, получает 0 / 20 / 40 / 60 / 80 скорости атаки на 2 сек.

<details><summary>Оригинал (EN)</summary>

Charge an enemy through any terrain, Attacking it on impact and applying a 40% Movement Speed Slow for 2 seconds. For the next 8 seconds, any ally that attacks the target will be granted 0 / 20 / 40 / 60 / 80 Attack Speed for 2 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 45 / 45 / 50 / 55 / 60 |
| Перезарядка | 14 сек / 14 сек / 12 сек / 10 сек / 8 сек |
| Уровни изучения | 0 / 1 / 3 / 5 / 7 |
| Максимальный уровень | 5 |
| Накладывает эффекты | `State_Tundra_Ability2_Debuff` |

### E — Зов зимы (Call of Winter)

<img src="../images/abilities/2042.webp" alt="Call of Winter" loading="lazy" width="80">

Пассивно призывает летающего разведчика Шивер, который следует за вами со скоростью 300 / 325 / 350 / 375 и ведёт разведку, давая 750 / 900 / 1050 / 1200 ясного обзора. Шивер также невидим для врагов, пока они не подойдут вплотную, и погибает от одного удара.

Призывает Куэрла с 350 / 400 / 450 / 500 здоровья и 15 / 25 / 35 / 45 урона от атаки при дальности атаки 550. Автоатаки Куэрла накладывают замедление скорости атаки на 10 / 20 / 30 / 40 и замедление скорости передвижения на 10 / 20 / 30 / 40% на 3 сек.

Посох мастера: теперь призывает дополнительного Куэрла. Макс. здоровье Куэрла увеличено до 900 / 1000 / 1100 / 1200.

<details><summary>Оригинал (EN)</summary>

Passively summons Shiver the flying scout to follow you around at 300 / 325 / 350 / 375 Speed and scout for you, providing 750 / 900 / 1050 / 1200 Clearvision. Shiver is also invisible to enemies unless they come close and dies in 1 hit.

Summon Coeurl with 350 / 400 / 450 / 500 Health and 15 / 25 / 35 / 45 Attack Damage with 550 Attack Range. Coeurl's autoattacks inflict a 10 / 20 / 30 / 40 Attack Speed Slow and a 10 / 20 / 30 / 40% Movement Speed Slow for 3 seconds.

Staff of the Master: Now spawns an extra Coeurl. Coeurl's Max Health increased to 900 / 1000 / 1100 / 1200.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 40 сек |
| Время произнесения | 0.6 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Лавина (Avalanche)

<img src="../images/abilities/2061.webp" alt="Avalanche" loading="lazy" width="80">

Обрушьте на противника кусок ледника, нанося 200 / 275 / 350 магического урона и оглушая на 3 / 3.5 / 4 сек. Вражеские юниты, оказавшиеся между ними, получают 200 / 275 / 350 магического урона, -50% скорости передвижения и скорости атаки на 2 / 3 / 4 сек и отбрасываются в сторону.

<details><summary>Оригинал (EN)</summary>

Smash an enemy with a piece of glacier, dealing 200 / 275 / 350 Magic Damage and stunning for 3 / 3.5 / 4 seconds. Enemy units caught in between take 200 / 275 / 350 Magic Damage, -50% Movement Speed and Attack Speed for 2 / 3 / 4 seconds, and are pushed to the side.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 130 / 160 / 190 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Время произнесения | 0.6 сек |
| Радиус | 250 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Tundra_Ability4_Slow` |

<a id="valkyrie"></a>

## Валькирия (Valkyrie)

### Q — Зов валькирии (Call of the Valkyrie)

<img src="../images/abilities/2069.webp" alt="Call of the Valkyrie" loading="lazy" width="80">

Призовите нескольких боевых дев, чтобы нанести 75 / 150 / 225 / 300 магического урона видимым ближайшим врагам.

Нанесите дополнительные 50 / 100 / 150 / 200 магического урона ближайшему видимому врагу рядом с вами, отдавая приоритет героям.

<details><summary>Оригинал (EN)</summary>

Call forth several Battle Maidens to deal 75 / 150 / 225 / 300 Magic Damage to visible nearby enemies.

Deal an additional 50 / 100 / 150 / 200 Magic Damage to a close visible enemy near you, prioritizing heroes.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 95 / 110 / 125 |
| Перезарядка | 12 сек |
| Время произнесения | 0.5 сек |
| Радиус | 650 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Valkyrie_Ability1` |

### W — Копьё света (Javelin of Light)

<img src="../images/abilities/2074.webp" alt="Javelin of Light" loading="lazy" width="80">

Метните копьё света в целевом направлении.

Первый враг, задетый копьём, получает 90 / 180 / 270 / 360 магического урона и оглушается на 0.5 секунды. В зависимости от дальности полёта копья цель оглушается на время до 5 секунд и получает дополнительный магический урон до 100 / 200 / 300 / 400.

Посох мастера применяет Зов валькирии вокруг поражённой цели.

<details><summary>Оригинал (EN)</summary>

Hurl a Javelin of light in target direction.

The first enemy hit by the Javelin is dealt 90 / 180 / 270 / 360 Magic Damage and Stunned for 0.5 seconds. Based on the Javelin's travel distance, the target is Stunned for up to 5 seconds and dealt bonus Magic Damage of up to 100 / 200 / 300 / 400.

Staff of the Master applies Call of the Valkyrie around the affected target.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 16 сек |
| Время произнесения | 1.33 сек |
| Радиус | 80 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Отважный прыжок (Courageous Leap)

<img src="../images/abilities/2079.webp" alt="Courageous Leap" loading="lazy" width="80">

Устремитесь в бой, прыгнув вперёд на 600 / 700 / 800 / 900 ед.

При приземлении дайте ближайшим союзникам 5 / 10 / 15 / 20% скорости передвижения и 10 / 20 / 30 / 40 скорости атаки.

<details><summary>Оригинал (EN)</summary>

Charge to battle by leaping forward 600 / 700 / 800 / 900 units.

Upon landing, provide 5 / 10 / 15 / 20% Movement Speed and 10 / 20 / 30 / 40 Attack Speed to nearby allies.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 40 / 35 / 30 / 20 |
| Перезарядка | 18 сек / 17 сек / 16 сек / 15 сек |
| Время произнесения | 1 сек |
| Радиус | 800 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_Valkyrie_Ability3_Buff` |

### R — Призма валькирии (Valkyrie's Prism)

<img src="../images/abilities/2084.webp" alt="Valkyrie's Prism" loading="lazy" width="80">

Преломите сам свет, даруя всем союзным героям скрытность и 10 / 12 / 14% скорости передвижения на 14 / 16 / 18 секунд. Скрытность имеет время проявления 2 / 1.75 / 1.5 секунды. Даёт вам помощи, когда затронутый союзник убивает вражеского героя в радиусе 1700 от вас.

<details><summary>Оригинал (EN)</summary>

Bend light itself, granting all allied heroes Stealth and a 10 / 12 / 14% Movement Speed for 14 / 16 / 18 seconds. Stealth has a 2 / 1.75 / 1.5 second fade time. Grants you assists when an affected Ally kills an enemy hero within 1700 range from you.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 110 сек / 100 сек / 90 сек |
| Время произнесения | 1.33 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Valkyrie_Ability4` |

<a id="vindicator"></a>

## Виндикатор (Vindicator)

### Q — Мудрость мудреца (Sage's Lore)

<img src="../images/abilities/2090.webp" alt="Sage's Lore" loading="lazy" width="80">

Наносит 95 / 150 / 205 / 260 магического урона всем противникам в выбранной точке в радиусе 300 и разоружает вражеские юниты, управляемые игроками, на 1 / 1.25 / 1.5 / 1.75 секунды.

<details><summary>Оригинал (EN)</summary>

Deal 95 / 150 / 205 / 260 Magic Damage to all enemies at target location in a 300 radius and Disarm player-controlled enemy units for 1 / 1.25 / 1.5 / 1.75 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 100 / 120 / 140 |
| Перезарядка | 14 сек / 12 сек / 10 сек / 8 сек |
| Время произнесения | 0.55 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Заклинание мастера (Master's Incantation)

<img src="../images/abilities/2092.webp" alt="Master's Incantation" loading="lazy" width="80">

Усиливает ваши атаки по противникам, нанося дополнительный чистый урон, равный 0 / 26 / 37 / 48 / 59% вашего Интеллекта. При атаке целей под молчанием сжигает 0 / 25 / 30 / 35 / 40 маны за удар, а дополнительный чистый урон умножается на 1.5.

Дарует 1 Интеллект навсегда, когда вы убиваете героя или когда вражеский герой умирает в радиусе 925. Щёлкните правой кнопкой мыши, чтобы включить автоприменение.

Посох мастера увеличивает чистый урон до 0 / 33 / 44 / 55 / 66% вашего Интеллекта и увеличивает множитель чистого урона по целям под молчанием до ×2. Также дарует вам 80 скорости атаки.

<details><summary>Оригинал (EN)</summary>

Enhances your attacks against enemies, dealing bonus True damage equal to 0 / 26 / 37 / 48 / 59% of your Intelligence. When attacking Silenced targets, burn 0 / 25 / 30 / 35 / 40 Mana per hit and bonus True Damage is multiplied by 1.5.

Grants 1 Intelligence permanently when you kill a hero, or if an enemy hero dies within 925 radius. Right click to auto-cast.

Staff of the Master increases True Damage to 0 / 33 / 44 / 55 / 66% of your Intelligence, and increases the True Damage multiplier against Silenced targets to 2x. Also grants you 80 Attack Speed.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 7 |
| Перезарядка | 0 сек |
| Время произнесения | 0.851 сек |
| Уровни изучения | 1 / 1 / 3 / 5 / 7 |
| Максимальный уровень | 5 |

### E — Глиф молчания (Glyph of Silence)

<img src="../images/abilities/2095.webp" alt="Glyph of Silence" loading="lazy" width="80">

Призывает Тотем в указанной точке, который существует до 5 секунд или пока не получит 2 атаки.

Вражеские юниты в радиусе Тотема получают замедление скорости передвижения на 50%. Кроме того, при входе в радиус они получают молчание на 1.5 / 1.9 / 2.3 / 2.7 секунды.

<details><summary>Оригинал (EN)</summary>

Summon a Totem at target location that lasts for up to 5 seconds or until it receives 2 attacks.

Enemy units within the radius of the Totem are slowed by 50% Movement Speed Slow. In addition, they are Silenced for 1.5 / 1.9 / 2.3 / 2.7 seconds upon entering the radius.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 105 / 120 / 135 |
| Перезарядка | 17 сек |
| Время произнесения | 0.35 сек |
| Радиус | 300 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Последняя глава (Final Chapter)

<img src="../images/abilities/2101.webp" alt="Final Chapter" loading="lazy" width="80">

Накладывает молчание на всех вражеских героев по всей карте на (0.1 * зарядов) секунд, максимум на 3 / 4 / 5 секунды. Вражеские герои также получают замедление скорости передвижения на 40% на 1 секунду.

«Последняя глава» получает 20 / 25 / 30 зарядов по окончании перезарядки и 1 заряд каждые 4.5 секунды после этого. Максимум — 30 / 40 / 50 зарядов.

<details><summary>Оригинал (EN)</summary>

Silence all enemy heroes globally for (0.1 * Charges) seconds for a max duration of 3 / 4 / 5 seconds. Enemy heroes also receive a 40% Movement Speed Slow for 1 second.

Final Chapter gains 20 / 25 / 30 charges when coming off cooldown and 1 charge every 4.5 seconds after that. Maximum of 30 / 40 / 50 charges.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 175 / 225 / 275 |
| Перезарядка | 125 сек |
| Время произнесения | 0.5 сек |
| Заряды | 30 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Vindicator_Ability4` |

<a id="voodoo-jester"></a>

## Вуду-шут (Voodoo Jester)

### Q — Кислотный коктейль (Acid Cocktail)

<img src="../images/abilities/2106.webp" alt="Acid Cocktail" loading="lazy" width="80">

Бросьте во вражеского юнита мерзкую смесь проклятых химикатов, оглушая его на 1.5 сек. Отскакивает к случайным ближайшим видимым врагам 2 / 4 / 6 / 8 раз, нанося 50 магического урона и оглушая их на 1 сек.

Крипы оглушаются на 5 сек. и получают 75 / 100 / 125 / 150 магического урона

<details><summary>Оригинал (EN)</summary>

Throw a wretched mix of cursed chemicals at an enemy unit, stunning them for 1.5 seconds. Bounces to random nearby visible enemies 2 / 4 / 6 / 8 times, dealing 50 Magic Damage and stunning them for 1 second.

Creeps are stunned for 5 seconds and take 75 / 100 / 125 / 150 Magic Damage

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 110 / 120 / 130 / 140 |
| Перезарядка | 20 сек / 18 сек / 16 сек / 14 сек |
| Время произнесения | 0.8 сек |
| Радиус | 600 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Моджо (Mojo)

<img src="../images/abilities/2110.webp" alt="Mojo" loading="lazy" width="80">

Выберите союзника, чтобы наложить Добрый моджо, или врага, чтобы наложить Злой моджо на 8 сек.

Добрый моджо исцеляет цель на 15 / 25 / 35 / 45 здоровья в секунду (0.5x для прочих союзников в радиусе).

Злой моджо наносит цели 15 / 25 / 35 / 45 магического урона в секунду (0.5x для прочих врагов в радиусе).

<details><summary>Оригинал (EN)</summary>

Target an ally to apply Good Mojo or an enemy to apply Bad Mojo for 8 seconds.

Good Mojo heals the target for 15 / 25 / 35 / 45 Health per second (0.5x for other allies in radius).

Bad Mojo deals 15 / 25 / 35 / 45 Magic Damage per second to the target (0.5x for other enemies in radius).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 110 / 120 / 130 / 140 |
| Перезарядка | 20 сек / 17 сек / 14 сек / 11 сек |
| Время произнесения | 1 сек |
| Радиус | 500 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_VoodooJester_Ability2_Buff` |

### E — Проклятая земля (Cursed Ground)

<img src="../images/abilities/2117.webp" alt="Cursed Ground" loading="lazy" width="80">

Прокляните саму землю, по которой ходит враг, нанося 8 / 12 / 16 / 20 магического урона в секунду в течение 12 сек.

Кроме того, каждые 4 сек. проклятые цели получают 16 / 24 / 32 / 40% потерянного с момента наложения проклятия здоровья как магический урон.

<details><summary>Оригинал (EN)</summary>

Curse the very ground the enemy walks on, dealing 8 / 12 / 16 / 20 Magic Damage per second for 12 seconds.

In addition, every 4 seconds, Cursed targets take 16 / 24 / 32 / 40% of Health lost in Magic Damage since Cursed was applied.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 100 / 110 / 120 |
| Перезарядка | 35 сек / 32 сек / 29 сек / 26 сек |
| Время произнесения | 0.75 сек |
| Радиус | 185 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_VoodooJester_Ability3` |

### R — Духовный тотем (Spirit Ward)

<img src="../images/abilities/2120.webp" alt="Spirit Ward" loading="lazy" width="80">

Произнесите смертоносный неуязвимый Духовный тотем в указанной точке на срок до 8 сек., который атакует ближайшего вражеского героя, нанося 60 / 90 / 120 физического урона за удар. На 3-м уровне атаки отскакивают к дополнительной цели.

Посох мастера увеличивает урон Духовного тотема до 90 / 120 / 150 и увеличивает количество отскоков до 0 / 1 / 2 дополнительных целей, а способность больше не является произносимой (но всё равно прерывается при стане, молчании или смерти).

<details><summary>Оригинал (EN)</summary>

Channel a deadly invulnerable Spirit Ward at target location for up to 8 seconds that attacks the nearest enemy hero, dealing 60 / 90 / 120 Physical Damage per hit. At level 3, the attacks will bounce to an additional target.

Staff of the Master increases the Spirit Ward's Damage to 90 / 120 / 150 and increases the number of bounces to 0 / 1 / 2 additional targets, and is no longer channeling (but still cancels if Stunned, Silenced or killed).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 / 225 / 300 |
| Перезарядка | 90 сек |
| Время произнесения | 0.2 сек |
| Радиус | 740 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="war-beast"></a>

## Зверь войны (War Beast)

### Q — Призыв адских гончих (Summon Hellhounds)

<img src="../images/abilities/2126.webp" alt="Summon Hellhounds" loading="lazy" width="80">

Призовите из преисподней 2 адских гончих, имеющих 400 / 425 / 450 / 475 здоровья, наносящих 30 / 38 / 46 / 54 урона, с 3 брони и 2 магической брони, наносящих на 10 больше урона от атаки нейтралам и имеющих 30% шанс критического удара с уроном 1.5 / 1.6 / 1.7 / 1.8x.

Адские гончие 4-го уровня невидимы, пока не атакуют.

Посох мастера повышает макс. здоровье адских гончих до 800 / 850 / 900 / 950, а их атаки повышают базовый урон от атаки союзников в радиусе 600 на 4% на 6 секунд, суммируясь до 20 раз.

<details><summary>Оригинал (EN)</summary>

Summon forth 2 Hellhounds from the underworld that have 400 / 425 / 450 / 475 Health, deal 30 / 38 / 46 / 54 Damage, 3 Armor, 2 Magic Armor, deals 10 bonus Attack Damage to neutrals, and have a 30% chance to critical strike for 1.5 / 1.6 / 1.7 / 1.8x damage.

Level 4 Hellhounds are invisible while not attacking.

Staff of the Master increases Hellhounds' Max Health to 800 / 850 / 900 / 950, and causes their attacks to increase Base Attack Damage of allies within 600 range by 4% for 6 seconds, stacking up to 20 times.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 30 сек |
| Время произнесения | 1 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Боевой клич (Battle Cry)

<img src="../images/abilities/2130.webp" alt="Battle Cry" loading="lazy" width="80">

Издайте могучий боевой клич, даруя всем союзным героям 15 / 20 / 25 / 30 урона от атаки и 5 / 10 / 15 / 20 скорости атаки, а все союзные существа под контролем игроков получают 6 / 8 / 10 / 12 урона от атаки и 5 / 10 / 15 / 20 скорости атаки на 20 секунд.

<details><summary>Оригинал (EN)</summary>

Let out a mighty Battle Cry, granting all allied heroes 15 / 20 / 25 / 30 Attack Damage and 5 / 10 / 15 / 20 Attack Speed, while granting all allied player-controlled units receive 6 / 8 / 10 / 12 Attack Damage and 5 / 10 / 15 / 20 Attack Speed for 20 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 55 сек / 50 сек / 45 сек / 40 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_WarBeast_Ability2` |

### • — Первозданная ярость (Primal Rage)

<img src="../images/abilities/2133.webp" alt="Primal Rage" loading="lazy" width="80">

Даёт вам и существам под вашим контролем бонус базового урона 10 / 15 / 20 / 25% и 2 / 4 / 6 / 8 регенерации здоровья.

<details><summary>Оригинал (EN)</summary>

Grants you and units under your control 10 / 15 / 20 / 25% Base Damage Bonus and 2 / 4 / 6 / 8 Health Regeneration.

</details>

| Параметр | Значение |
| --- | --- |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Метаморфоза (Metamorphosis)

<img src="../images/abilities/2135.webp" alt="Metamorphosis" loading="lazy" width="80">

Превратитесь в лейтенанта адских гончих на 20 секунд, получая уменьшенное базовое время атаки с 1.7 до 1.4, критический удар 30% с 1.6 / 1.8 / 2x урона, 100 / 200 / 300 бонусного здоровья, 600 / 800 / 1000 ночного обзора, проход сквозь юнитов и максимальную скорость передвижения 550 / 575 / 600 для вас и всех существ под вашим контролем.

<details><summary>Оригинал (EN)</summary>

Transform into a Hellhound Lieutenant for 20 seconds, granting you reduced base attack time from 1.7 to 1.4, a 30% 1.6 / 1.8 / 2x critical strike, 100 / 200 / 300 bonus Health, 600 / 800 / 1000 night vision, unitwalking, and a maximum Movement Speed of 550 / 575 / 600 to you and all units you control.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 90 сек / 75 сек / 60 сек |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_WarBeast_Ability4` |

<a id="witch-slayer"></a>

## Истребитель ведьм (Witch Slayer)

### Q — Кладбище (Graveyard)

<img src="../images/abilities/2140.webp" alt="Graveyard" loading="lazy" width="80">

Оглушите вражеских юнитов в указанной линии, нанеся 100 / 150 / 200 / 250 магического урона и оглушив на 1.3 / 1.7 / 2.1 / 2.5 сек.

<details><summary>Оригинал (EN)</summary>

Stun enemy units in a targeted line, dealing 100 / 150 / 200 / 250 Magic Damage and stunning for 1.3 / 1.7 / 2.1 / 2.5 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 120 / 140 / 160 |
| Перезарядка | 12 сек |
| Время произнесения | 0.5 сек |
| Радиус | 150 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Миниатюризация (Miniaturization)

<img src="../images/abilities/2144.webp" alt="Miniaturization" loading="lazy" width="80">

Превратите вражеского юнита в его миниатюрную версию на 1.25 / 2 / 2.75 / 3.5 сек, заставляя его двигаться медленнее и лишая возможности атаковать, применять заклинания или использовать предметы. Мгновенно убивает вражеские иллюзии и снимает скрытность.

<details><summary>Оригинал (EN)</summary>

Turn an enemy unit into a miniature version of itself for 1.25 / 2 / 2.75 / 3.5 seconds, causing it to move slower and be unable to attack, cast spells, or use items. Instantly kills enemy illusions and dispels stealth.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 / 120 / 150 / 180 |
| Перезарядка | 25 сек / 21 сек / 17 сек / 13 сек |
| Время произнесения | 0.85 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_WitchSlayer_Ability2` |

### E — Поглощение силы (Power Drain)

<img src="../images/abilities/2146.webp" alt="Power Drain" loading="lazy" width="80">

Вытягивайте ману из вражеского юнита в течение 4 секунд со скоростью 25 / 50 / 75 / 100 маны в секунду.

Мгновенно убивает вражеские иллюзии.

<details><summary>Оригинал (EN)</summary>

Mana drain an enemy unit for 4 seconds at a rate of 25 / 50 / 75 / 100 Mana per second.

Instantly kills enemy illusions.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 10 |
| Перезарядка | 17 сек / 14 сек / 11 сек / 8 сек |
| Время произнесения | 0.85 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_WitchSlayer_Ability3` |

### R — Серебряная пуля (Silver Bullet)

<img src="../images/abilities/2149.webp" alt="Silver Bullet" loading="lazy" width="80">

Выстрелите во вражеского юнита серебряной пулей, нанеся 550 / 750 / 950 магического урона.

Если применить на вражеского героя, который погибает в течение 5 секунд, вы получаете заряд, увеличивающий наносимый урон на 25.

Посох мастера меняет тип урона на превосходящий магический, увеличивает наносимый урон до 750 / 950 / 1150, а пуля пробивает основную цель, нанося на 15% меньше урона каждой цели на линии.

<details><summary>Оригинал (EN)</summary>

Shoot an enemy unit with a Silver Bullet, dealing 550 / 750 / 950 Magic Damage.

If used on an Enemy Hero that gets killed within 5 seconds, gain a charge that increases damage dealt by 25.

Staff of the Master Changes damage type to Superior Magic, increases damage done to 750 / 950 / 1150 and the bullet pierces the main target dealing -15% less damage per target in a line.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 180 / 340 / 500 |
| Перезарядка | 120 сек / 85 сек / 50 сек |
| Время произнесения | 0.85 сек |
| Заряды | 999 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |

<a id="wretched-hag"></a>

## Проклятая карга (Wretched Hag)

### Q — Наваждение (Haunt)

<img src="../images/abilities/2155.webp" alt="Haunt" loading="lazy" width="80">

Насылает на вражеского юнита летучую мышь, нанося 50 / 75 / 100 / 125 магического урона и накладывая убывающее замедление скорости передвижения -20 / -30 / -40 / -50% на 15 секунд. Цель получает 15 / 25 / 40 / 50 магического урона каждые 3 секунды в течение действия.

<details><summary>Оригинал (EN)</summary>

Haunt an enemy unit with a bat, dealing 50 / 75 / 100 / 125 Magic Damage and applying tapering -20 / -30 / -40 / -50% Movement Speed for 15 seconds. The target takes 15 / 25 / 40 / 50 Magic Damage every 3 seconds for the duration.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 100 / 120 / 140 |
| Перезарядка | 15 сек / 12 сек / 9 сек / 6 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |
| Накладывает эффекты | `State_WretchedHag_Ability1` |

### W — Вспышка тьмы (Flash of Darkness)

<img src="../images/abilities/2158.webp" alt="Flash of Darkness" loading="lazy" width="80">

Телепортируется в указанную точку.

<details><summary>Оригинал (EN)</summary>

Teleport to target location.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 60 |
| Перезарядка | 12 сек / 10 сек / 8 сек / 6 сек |
| Время произнесения | 0.8 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### E — Сонарный вопль (Sonar Scream)

<img src="../images/abilities/2159.webp" alt="Sonar Scream" loading="lazy" width="80">

Испускает высокочастотный вопль, наносящий 85 / 165 / 225 / 300 магического урона в области вокруг вас.

<details><summary>Оригинал (EN)</summary>

Unleash a high frequency scream that deals 85 / 165 / 225 / 300 Magic Damage in an area around you.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 80 / 100 / 120 / 140 |
| Перезарядка | 7 сек |
| Время произнесения | 0.8 сек |
| Радиус | 500 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Взрыв летучих мышей (Bat Blast)

<img src="../images/abilities/2161.webp" alt="Bat Blast" loading="lazy" width="80">

Выпускает поток магических летучих мышей в указанном направлении, нанося врагам в конусе 300 / 425 / 550 магического урона. Накладывает на всех поражённых текущий уровень Наваждения.

Посох мастера (Staff of the Master) меняет тип урона на превосходный магический урон, увеличивает наносимый урон до 350 / 550 / 750 и уменьшает перезарядку до 80 секунд.

<details><summary>Оригинал (EN)</summary>

Unleash a torrent of magical bats in a target direction, dealing 300 / 425 / 550 Magic Damage to enemies in a cone. Applies the current level of Haunt to anyone hit.

Staff of the Master changes the damage type to Superior Magic Damage, increases the damage done to 350 / 550 / 750 and decreases the cooldown to 80 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 / 325 / 450 |
| Перезарядка | 135 сек / 120 сек / 105 сек |
| Время произнесения | 1.45 сек |
| Радиус | 300 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_WretchedHag_Ability4` |

<a id="zephyr"></a>

## Зефир (Zephyr)

### Q — Порыв ветра (Gust)

<img src="../images/abilities/2167.webp" alt="Gust" loading="lazy" width="80">

Призовите порыв ветра в указанном направлении, отталкивающий противников, наносящий 70 / 140 / 210 / 280 магического урона и накладывающий на них мини-стан.

<details><summary>Оригинал (EN)</summary>

Summon a Gust of Wind in a target direction, pushing enemies, dealing 70 / 140 / 210 / 280 Magic Damage and Mini-Stunning them.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 120 |
| Перезарядка | 18 сек / 16 сек / 14 сек / 12 сек |
| Время произнесения | 0.5 сек |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### W — Циклоны (Cyclones)

<img src="../images/abilities/2172.webp" alt="Cyclones" loading="lazy" width="80">

Порождает циклон каждые 20 секунд или при убийстве юнита, вплоть до максимума 3 / 5 / 7 / 9 циклонов. Каждый циклон наносит 9 магического урона в секунду вокруг Зефира и существует 40 секунд.

Активируйте, чтобы поглотить один циклон и восстановить 20 здоровья. Лечит на ту же величину, когда циклон исчезает.

Посох мастера увеличивает максимум циклонов до 7 / 9 / 11 / 13 и сокращает интервал появления циклонов до 4 секунд.

<details><summary>Оригинал (EN)</summary>

Spawns a Cyclone every 20 seconds or when you kill a unit, up to a max of 3 / 5 / 7 / 9 Cyclones. Each Cyclone deals 9 Magic Damage per second around Zephyr and lasts 40 seconds.

Activate to consume one Cyclone, restoring 20 Health. Heals for the same amount when a Cyclone expires.

Staff of the Master increases max Cyclone count to 7 / 9 / 11 / 13 and reduces the Cyclone spawn interval to 4 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### • — Ветряной щит (Wind Shield)

<img src="../images/abilities/2178.webp" alt="Wind Shield" loading="lazy" width="80">

Даёт 15 / 25 / 35 / 45% уклонения, если атакующий — дальнего боя и находится за пределами радиуса 250.

<details><summary>Оригинал (EN)</summary>

Grants 15 / 25 / 35 / 45% Evasion if the attacker is ranged and is outside of 250 radius.

</details>

| Параметр | Значение |
| --- | --- |
| Радиус | 250 |
| Уровни изучения | 1 / 3 / 5 / 7 |
| Максимальный уровень | 4 |

### R — Тайфун (Typhoon)

<img src="../images/abilities/2179.webp" alt="Typhoon" loading="lazy" width="80">

Создайте мощный тайфун в указанной точке, наносящий до 60 / 80 / 100 магического урона в секунду ближайшим противникам и замедляющий их скорость передвижения на величину до -99%, тем сильнее, чем ближе они к центру.

Тайфун существует 6 / 8 / 10 секунд и порождает один циклон в секунду.

Посох мастера увеличивает радиус до 825 и увеличивает длительность до 8 / 10 / 12 секунд.

<details><summary>Оригинал (EN)</summary>

Create a mighty Typhoon at target location, dealing up to 60 / 80 / 100 Magic Damage per second to nearby enemies and slowing them by up to -99% Movement Speed, increasing the closer they are to the center.

The Typhoon lasts 6 / 8 / 10 seconds and spawns one Cyclone per second.

Staff of the Master increases radius to 825 and increases duration to 8 / 10 / 12 seconds.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 150 / 200 |
| Перезарядка | 120 сек / 110 сек / 100 сек |
| Время произнесения | 1 сек |
| Радиус | 550 |
| Уровни изучения | 6 / 11 / 16 |
| Максимальный уровень | 3 |
| Накладывает эффекты | `State_Zephyr_Ability4_Debuff` |

## Нейтральные юниты, предметы и служебные способности

### • — Зоргат W (Zorgath W)

<img src="../images/abilities/2898.webp" alt="Zorgath W" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 250 |
| Перезарядка | 17 сек |

### • — Ледяная броня (Icy Cold Armor)

<img src="../images/abilities/2815.webp" alt="Icy Cold Armor" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 40 |
| Перезарядка | 10 сек |
| Максимальный уровень | 4 |

### • — Как ниндзя (Like a Ninja)

<img src="../images/abilities/1826.webp" alt="Like a Ninja" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 / 25 / 0 |
| Перезарядка | 10 сек / 8 сек / 6 сек |
| Максимальный уровень | 3 |

### • — Раскалённые цепи (Hot Chains)

<img src="../images/abilities/2724.webp" alt="Hot Chains" loading="lazy" width="80">

Феникс сбрасывает цепь со своего крыла и пинает её вперёд, нанося 150 магического урона и накладывая стан на 1.5 сек на противников, которых она задевает.

Затем Феникс вздёргивает голову после короткой задержки, замахивая цепь обратно на крыло и нанося те же эффекты противникам, задетым на обратном пути.

<details><summary>Оригинал (EN)</summary>

Phoenix flings the chain off its wing and kicks it forward, dealing 150 Magic Damage and applying a 1.5 second Stun to enemies it hits.

The Phoenix then rears its head after a short delay, swinging the chain back to its wing and dealing the same effects to enemies hit on its return.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 18 сек |
| Максимальный уровень | 1 |

### • — Патруль (пассивный) (Patrol (Passive))

<img src="../images/abilities/2050.webp" alt="Patrol (Passive)" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |

### • — Подрыв (Detonate)

<img src="../images/abilities/1786.webp" alt="Detonate" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Перезарядка | 10 сек |

### • — Присутствие хищнозавра (Predasaur's Presence)

<img src="../images/abilities/2826.webp" alt="Predasaur's Presence" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 4 |

### • — Вместе в духе (Together in Spirit)

<img src="../images/abilities/907.webp" alt="Together in Spirit" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 30 сек |
| Максимальный уровень | 3 |

### • — Топор лесоруба (Logger's Hatchet)

| Параметр | Значение |
| --- | --- |
| Перезарядка | 30 сек |

### • — Возрождение (Rebirth)

<img src="../images/abilities/909.webp" alt="Rebirth" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 3 |

### • — Ярость Феникса (Phoenix Fury)

<img src="../images/abilities/3287.webp" alt="Phoenix Fury" loading="lazy" width="80">

Даёт 5% регенерации здоровья в секунду (отключается на 10 секунд при получении атаки).

Когда Феникс теряет 40% своего макс. здоровья, он отбрасывает ближайших врагов и порождает торнадо за каждого ближайшего врага (макс. 16 торнадо). Для ближайших вражеских героев порождаются более крупные торнадо.

Эти торнадо вылетают от Феникса после короткой задержки, рассеиваются при попадании и наносят 100 магического урона (200 магического урона для крупных торнадо) + 10% от макс. здоровья цели и накладывают замедление скорости передвижения на 40% на 2 секунды.

<details><summary>Оригинал (EN)</summary>

Grants 5% Health Regeneration per second (disabled for 10 seconds upon being attacked).

When Phoenix loses 40% of its Max Health, it knocks back nearby foes and spawns a tornado per nearby (max of 16 tornadoes). Larger tornadoes are spawned for nearby enemy heroes.

These tornadoes shoot outward from the Phoenix after a short delay, dissipating upon impact and dealing 100 Magic Damage (200 Magic Damage for large tornadoes) + 10% of target's max HP and applying a 40% Movement Speed Slow for 2 seconds.

</details>

### • — Превращение (Transmute)

<img src="../images/abilities/2781.webp" alt="Transmute" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 30 сек / 25 сек / 20 сек / 15 сек |
| Максимальный уровень | 4 |

### • — Сила минотавра (Minotaur's Vigor)

<img src="../images/abilities/2812.webp" alt="Minotaur's Vigor" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 4 |

### • — Споромёт (Spore Launcher)

<img src="../images/abilities/2842.webp" alt="Spore Launcher" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1 сек |
| Максимальный уровень | 4 |

### • — Вместе в духе (Together in Spirit)

<img src="../images/abilities/891.webp" alt="Together in Spirit" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 30 сек |
| Максимальный уровень | 3 |

### • — Рука демона (Demon Hand)

<img src="../images/abilities/1925.webp" alt="Demon Hand" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 |
| Перезарядка | 10 сек |
| Максимальный уровень | 4 |

### • — Стойкость (Resilience)

<img src="../images/abilities/3278.webp" alt="Resilience" loading="lazy" width="80">

Даёт 70% сокращения длительности дебаффов, сокращения длительности стана и сопротивления замедлению.

Эти сопротивления увеличиваются на 15% при оглушении, с длительностью 20 сек (перезарядка этого усиления — 6 сек).

Враги, атакующие Конгора, получают на 50% меньше вампиризма.

<details><summary>Оригинал (EN)</summary>

Grants 70% Debuff Duration Reduction, Stun Duration Reduction and Slow Resistance.

These resistances increase by 15% when Stunned, with a 20 second duration (6 second cooldown for this increase).

Enemies attacking Kongor will lifesteal 50% less.

</details>

### • — Дикий удар (Wild Strike)

<img src="../images/abilities/2775.webp" alt="Wild Strike" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 12 сек |
| Максимальный уровень | 4 |

### • — Мания (Mania)

<img src="../images/abilities/2808.webp" alt="Mania" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 4 |

### • — Гейзеры (Geysers)

<img src="../images/abilities/2665.webp" alt="Geysers" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 20 сек |
| Максимальный уровень | 1 |

### • — Раскрывающий глаз (Revealing Eye)

<img src="../images/abilities/2534.webp" alt="Revealing Eye" loading="lazy" width="80">

### • — Рука демона (Demon Hand)

<img src="../images/abilities/1926.webp" alt="Demon Hand" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 |
| Перезарядка | 10 сек |
| Максимальный уровень | 4 |

### • — Присутствие лидера (Presence of a Leader)

<img src="../images/abilities/2854.webp" alt="Presence of a Leader" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 4 |

### • — Испепеляющее пламя (Immolating Flames)

<img src="../images/abilities/2819.webp" alt="Immolating Flames" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 30 сек |
| Максимальный уровень | 4 |

### • — Торнадо (Tornado)

<img src="../images/abilities/2857.webp" alt="Tornado" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 |
| Перезарядка | 120 сек |
| Максимальный уровень | 4 |

### • — Огненный дождь (Fiery Rain)

<img src="../images/abilities/3281.webp" alt="Fiery Rain" loading="lazy" width="80">

Феникс запускает в небо огненный шар, выбирая до 8 точек героев в пределах радиуса 600 и отмечая их на земле.

Наносит 100 магического урона при попадании и поджигает их, нанося постоянно растущий магический урон в секунду, пока юнит не соприкоснётся с водой на земле.

<details><summary>Оригинал (EN)</summary>

Phoenix launches a fireball into the sky, targeting up to 8 hero spots within 600 range and marking them on the ground.

Deals 100 Magic Damage on impact and burning them for continuously increasing Magic Damage per second, until the unit makes contact with water on the ground.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 18 сек |
| Максимальный уровень | 1 |

### • — Аура спешки (Haste Aura)

<img src="../images/abilities/2838.webp" alt="Haste Aura" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 4 |

### • — Миражный удар (Mirage Strike)

<img src="../images/abilities/3167.webp" alt="Mirage Strike" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 |
| Перезарядка | 16 сек / 14 сек / 12 сек / 10 сек |
| Максимальный уровень | 4 |

### • — Несгибаемость (Tenacity)

<img src="../images/abilities/3292.webp" alt="Tenacity" loading="lazy" width="80">

Даёт 70% сокращения длительности дебаффов, сокращения длительности стана и сопротивления замедлению.

Эти сопротивления увеличиваются на 15% при оглушении, с длительностью 20 сек (перезарядка этого усиления — 6 сек).

Враги, атакующие Феникса, получают на 50% меньше вампиризма.

<details><summary>Оригинал (EN)</summary>

Grants 70% Debuff Duration Reduction, Stun Duration Reduction and Slow Resistance.

These resistances increase by 15% when Stunned, with a 20 second duration (6 second cooldown for this increase).

Enemies attacking Phoenix will lifesteal 50% less.

</details>

### • — Возрождение / Форма молнии (Rebirth / Lightning Form)

<img src="../images/abilities/924.webp" alt="Rebirth / Lightning Form" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 3 |

### • — Сжигание маны (Mana Burn)

<img src="../images/abilities/2536.webp" alt="Mana Burn" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 60 сек |

### • — Вместе в светлом духе (Together in Bright Spirit)

<img src="../images/abilities/892.webp" alt="Together in Bright Spirit" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 30 сек |
| Максимальный уровень | 3 |

### • — Хватка короля (The King's Grip)

<img src="../images/abilities/2831.webp" alt="The King's Grip" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 |
| Перезарядка | 20 сек |
| Максимальный уровень | 4 |

### • — Укрепление Сола (Fortification of Sol)

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 300 сек |
| Максимальный уровень | 1 |

### • — Вместе в огненном духе (Together in Fiery Spirit)

<img src="../images/abilities/922.webp" alt="Together in Fiery Spirit" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 30 сек |
| Максимальный уровень | 3 |

### • — Ракетный кулак (Rocket Fist)

<img src="../images/abilities/848.webp" alt="Rocket Fist" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 150 / 200 |
| Перезарядка | 80 сек / 70 сек / 60 сек |
| Максимальный уровень | 3 |

### • — Телепортация наружу (Ability_BlitzMode_TeleportOut)

| Параметр | Значение |
| --- | --- |
| Расход маны | 500 |
| Максимальный уровень | 1 |

### • — Яростный прыжок (^gEnraged Leap*^*)

<img src="../images/abilities/453.webp" alt="^gEnraged Leap*^*" loading="lazy" width="80">

Совершите прыжок в указанную точку, уклонившись от летящих в вас снарядов противников. Ваша следующая атака в течение 14 секунд нанесёт дополнительно 125 / 200 / 275 / 350% базового урона с гарантированным попаданием (True Strike).

<details><summary>Оригинал (EN)</summary>

Leap to target position, disjointing enemy projectiles and empowering your next attack within 14 seconds to deal an additional 125 / 200 / 275 / 350% Base Damage with true strike.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 8 сек / 7 сек / 6 сек / 5 сек |
| Максимальный уровень | 4 |

### • — Следовать за владельцем (Follow Owner)

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |

### • — Подрыв (Detonate)

<img src="../images/abilities/1321.webp" alt="Detonate" loading="lazy" width="80">

### • — Прикосновение убийцы (The Assassin's Touch)

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 |
| Перезарядка | 5 сек |
| Максимальный уровень | 4 |

### • — Зоргат Q (Zorgath Q)

<img src="../images/abilities/2895.webp" alt="Zorgath Q" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 |
| Перезарядка | 18 сек |

### • — Аура урона (Damage Aura)

<img src="../images/abilities/2876.webp" alt="Damage Aura" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 4 |

### • — Репликация (Replicate)

### • — Камикадзе (Kamikaze)

<img src="../images/abilities/2871.webp" alt="Kamikaze" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 1 сек |
| Максимальный уровень | 4 |

### • — Аура спешки (Haste Aura)

<img src="../images/abilities/2537.webp" alt="Haste Aura" loading="lazy" width="80">

### • — Меткость короля (The King's Marksmanship)

<img src="../images/abilities/2834.webp" alt="The King's Marksmanship" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 4 |

### • — Сжигание маны (Manaburn)

<img src="../images/abilities/2532.webp" alt="Manaburn" loading="lazy" width="80">

### • — Удар о землю! (Ground Pound!)

<img src="../images/abilities/2852.webp" alt="Ground Pound!" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 8 сек |
| Максимальный уровень | 4 |

### • — Ледяной клык (Ice Fang)

<img src="../images/abilities/904.webp" alt="Ice Fang" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 |
| Перезарядка | 10 сек |
| Максимальный уровень | 3 |

### • — Дар драконьей чешуи (Dragonscale's Boon)

<img src="../images/abilities/2792.webp" alt="Dragonscale's Boon" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 4 |

### • — Провокация (Taunt)

| Параметр | Значение |
| --- | --- |
| Перезарядка | 60 сек |

### • — Уничтожить электрический глаз (Destroy Electric Eye)

<img src="../images/abilities/1785.webp" alt="Destroy Electric Eye" loading="lazy" width="80">

### • — Водяные струи (Water Spouts)

<img src="../images/abilities/2671.webp" alt="Water Spouts" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 12 сек |
| Максимальный уровень | 1 |

### • — Трансмутанштейн Q (Transmutanstein Q)

<img src="../images/abilities/2880.webp" alt="Transmutanstein Q" loading="lazy" width="80">

### • — Возвращение фараона (Return of the Pharaoh)

<img src="../images/abilities/1561.webp" alt="Return of the Pharaoh" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 150 |
| Перезарядка | 25 сек |
| Максимальный уровень | 3 |

### • — Выпустить рёв! (Release the Roar!)

<img src="../images/abilities/1902.webp" alt="Release the Roar!" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |
| Максимальный уровень | 3 |

### • — Демоническое укрепление (Demonic Fortification)

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 300 сек |
| Максимальный уровень | 1 |

### • — Автоисцеление (герои) (Auto-Heal (Heroes))

<img src="../images/abilities/2764.webp" alt="Auto-Heal (Heroes)" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1 сек |
| Максимальный уровень | 4 |

### • — Удар метеора (Meteor Strike)

<img src="../images/abilities/1985.webp" alt="Meteor Strike" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 95 / 110 / 125 / 140 |
| Перезарядка | 40 сек / 35 сек / 30 сек / 25 сек |
| Максимальный уровень | 4 |

### • — Камень пустоты (Конгор) (Null Stone (Kongor))

<img src="../images/abilities/3277.webp" alt="Null Stone (Kongor)" loading="lazy" width="80">

Даёт 5% регенерации здоровья в секунду (отключается на 10 сек после атаки).

Пока не на перезарядке, блокирует следующее направленное заклинание и уходит на перезарядку.

<details><summary>Оригинал (EN)</summary>

Grants 5% Health Regeneration per second (disabled for 10 seconds upon being attacked).

When not on cooldown, blocks the next targeted spell and goes on cooldown.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 15 сек |

### • — Вместе в светлом духе (Together in Bright Spirit)

<img src="../images/abilities/908.webp" alt="Together in Bright Spirit" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 30 сек |
| Максимальный уровень | 3 |

### • — Огненный клык (Fire Fang)

<img src="../images/abilities/888.webp" alt="Fire Fang" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 |
| Перезарядка | 10 сек |
| Максимальный уровень | 3 |

### • — Ужасающий яд (Dread Venom)

<img src="../images/abilities/2805.webp" alt="Dread Venom" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 120 |
| Перезарядка | 16 сек |
| Максимальный уровень | 4 |

### • — Возрождение (Rebirth)

<img src="../images/abilities/893.webp" alt="Rebirth" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 3 |

### • — Удар телом (Body Slam)

<img src="../images/abilities/2811.webp" alt="Body Slam" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 20 сек |
| Максимальный уровень | 4 |

### • — Рука демона (Demon Hand)

<img src="../images/abilities/1924.webp" alt="Demon Hand" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 |
| Перезарядка | 10 сек |
| Максимальный уровень | 4 |

### • — Огненное дыхание (Fire Breath)

<img src="../images/abilities/885.webp" alt="Fire Breath" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 14 сек |
| Максимальный уровень | 3 |

### • — Призыв зомблингов (Summon Zomblings)

<img src="../images/abilities/2770.webp" alt="Summon Zomblings" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 40 сек |
| Максимальный уровень | 4 |

### • — Точный удар (True Strike)

<img src="../images/abilities/3166.webp" alt="True Strike" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 90 |
| Перезарядка | 16 сек / 14 сек / 12 сек / 10 сек |
| Максимальный уровень | 4 |

### • — Светлый клык (Light Fang)

<img src="../images/abilities/919.webp" alt="Light Fang" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 75 |
| Перезарядка | 10 сек |
| Максимальный уровень | 3 |

### • — Бревенчатое бола (Log Bolas)

<img src="../images/abilities/1808.webp" alt="Log Bolas" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 25 / 50 / 75 / 100 |
| Перезарядка | 0 сек |
| Максимальный уровень | 4 |

### • — Ледяное дыхание (Ice Breath)

<img src="../images/abilities/900.webp" alt="Ice Breath" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 14 сек |
| Максимальный уровень | 3 |

### • — Чары стервятника (Vulture's Enchantment)

<img src="../images/abilities/2863.webp" alt="Vulture's Enchantment" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 4 |

### • — Испепеление (Immolate)

<img src="../images/abilities/1054.webp" alt="Immolate" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 3 |

### • — Приказать дрожать (Command Shiver)

<img src="../images/ui/icon.webp" alt="Command Shiver" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |

### • — Громовое сокрушение (Thundercrush)

<img src="../images/abilities/2824.webp" alt="Thundercrush" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 120 |
| Перезарядка | 8 сек |
| Максимальный уровень | 4 |

### • — Трансмутанштейн W (Transmutanstein W)

<img src="../images/abilities/2885.webp" alt="Transmutanstein W" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 200 |
| Перезарядка | 10 сек |

### • — Лопнуть пузырь (Bubble Pop)

<img src="../images/abilities/1491.webp" alt="Bubble Pop" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 35 сек / 30 сек / 25 сек / 20 сек |
| Максимальный уровень | 4 |

### • — Бросок валуна (Boulder Toss)

<img src="../images/abilities/3274.webp" alt="Boulder Toss" loading="lazy" width="80">

Бросает камень в выбранную точку, который приземляется через 2 сек. Наносит [150 + 10% от макс. здоровья цели] магического урона и оглушает на 2 сек.

Конгор будет случайным образом использовать эту способность, пока сражается хотя бы с 1 вражеским героем (20% шанс каждую секунду).

<details><summary>Оригинал (EN)</summary>

Throws rock at target location that lands after 2 seconds. Deals [150 + 10% of target's Max Health] in Magic Damage and stuns for 2 seconds.

Kongor will randomly use this ability as long as he is fighting at least 1 enemy hero (20% chance every second).

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 5 сек |

### • — Автоисцеление (все юниты) (Auto-Heal (All Units))

<img src="../images/abilities/2766.webp" alt="Auto-Heal (All Units)" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Перезарядка | 1 сек |
| Максимальный уровень | 4 |

### • — Массовая телепортация (Ability_BlitzMode_MassTeleport)

| Параметр | Значение |
| --- | --- |
| Расход маны | 500 |
| Перезарядка | 0 сек |
| Максимальный уровень | 1 |

### • — Использовать курьера (Use Courier)

| Параметр | Значение |
| --- | --- |
| Перезарядка | 500 сек |

### • — Снотворный порошок (Sleeping Powder)

<img src="../images/abilities/2656.webp" alt="Sleeping Powder" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 15 сек |
| Максимальный уровень | 1 |

### • — Удар по земле (Slam)

<img src="../images/abilities/3275.webp" alt="Slam" loading="lazy" width="80">

Бьёт по земле, нанося магический урон, равный [70 + 100 × числу возрождений Конгора за эту игру], и замедляет скорость передвижения и скорость атаки всех ближайших игроков.

Используется только когда 3 или более юнитов находятся в ближнем бою с Конгором.

<details><summary>Оригинал (EN)</summary>

Slams the ground to deal Magic Damage equal to [70 + 100 x the number of times Kongor respawned this game], and slows the Movement Speed and Attack Speed of all nearby players.

Only used when 3 or more units are in melee range of Kongor.

</details>

| Параметр | Значение |
| --- | --- |
| Перезарядка | 6 сек |

### • — Патруль (Patrol)

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |

### • — Критический укус (Critical Bite)

<img src="../images/abilities/2127.webp" alt="Critical Bite" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 4 |

### • — Невидимость (Invisibility)

<img src="../images/abilities/2128.webp" alt="Invisibility" loading="lazy" width="80">

### • — Жертвоприношение (Sacrifice)

<img src="../images/abilities/1445.webp" alt="Sacrifice" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 10 сек |
| Максимальный уровень | 1 |

### • — Вместе в ледяном духе (Together in Icy Spirit)

<img src="../images/abilities/923.webp" alt="Together in Icy Spirit" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 30 сек |
| Максимальный уровень | 3 |

### • — На охоте (On the Hunt)

<img src="../images/abilities/3242.webp" alt="On the Hunt" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 25 сек |
| Максимальный уровень | 4 |

### • — Критический удар (Critical Strike)

<img src="../images/abilities/2878.webp" alt="Critical Strike" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 4 |

### • — Ожог мистической сферы (Mystic Orb's Burn)

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 18 сек |
| Максимальный уровень | 4 |

### • — Эмоция (Emote)

| Параметр | Значение |
| --- | --- |
| Перезарядка | 0 сек |
| Максимальный уровень | 1 |

### • — Последний рубеж (Last Stand)

<img src="../images/abilities/2533.webp" alt="Last Stand" loading="lazy" width="80">

### • — Водяная пушка (Water Cannon)

<img src="../images/abilities/2660.webp" alt="Water Cannon" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 5 сек |
| Максимальный уровень | 1 |

### • — Исцеление (Heal)

<img src="../images/abilities/2763.webp" alt="Heal" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 15 |
| Перезарядка | 1 сек |
| Максимальный уровень | 4 |

### • — Ядовитый ночной ползун (Noxious Nightcrawler)

<img src="../images/abilities/1320.webp" alt="Noxious Nightcrawler" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 70 |
| Перезарядка | 100 сек |
| Максимальный уровень | 4 |

### • — Светлое дыхание (Light Breath)

<img src="../images/abilities/916.webp" alt="Light Breath" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 |
| Перезарядка | 14 сек |
| Максимальный уровень | 3 |

### • — Горящий меч (Burning Sword)

<img src="../images/abilities/1056.webp" alt="Burning Sword" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 3 |

### • — Выжигание (Burnination)

<img src="../images/abilities/2789.webp" alt="Burnination" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 120 |
| Перезарядка | 25 сек |
| Максимальный уровень | 4 |

### • — Зимний укус (Winter's Bite)

<img src="../images/abilities/2047.webp" alt="Winter's Bite" loading="lazy" width="80">

### • — Разрушение (Destruction)

<img src="../images/abilities/1057.webp" alt="Destruction" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 3 |

### • — Мудрость коточеловека (Catman's Wisdom)

<img src="../images/abilities/2778.webp" alt="Catman's Wisdom" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 4 |

### • — Способность безумного охотника 1 (Ability_Crazy_Hunter_Ability1)

<img src="../images/abilities/2784.webp" alt="Ability_Crazy_Hunter_Ability1" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 25 сек |

### • — Вернуться к владельцу (Return to Owner)

<img src="../images/abilities/2045.webp" alt="Return to Owner" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 60 сек |

### • — Свирепые ветра (Fierce Winds)

<img src="../images/abilities/2858.webp" alt="Fierce Winds" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 4 |

### • — Дальний обзор (Far Sight)

<img src="../images/abilities/2867.webp" alt="Far Sight" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 30 сек |
| Максимальный уровень | 4 |

### • — Быстрее! (Faster!)

<img src="../images/abilities/735.webp" alt="Faster!" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 30 |
| Перезарядка | 5 сек |
| Максимальный уровень | 1 |

### • — Небесный танец (Sky Dance)

<img src="../images/abilities/1807.webp" alt="Sky Dance" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |
| Максимальный уровень | 4 |

### • — Питомец Покинутой лучницы 4 (Ability_ForsakenArcher4_Pet)

<img src="../images/abilities/826.webp" alt="Ability_ForsakenArcher4_Pet" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |
| Максимальный уровень | 3 |

### • — Подрыв (Detonate)

<img src="../images/ui/icon.webp" alt="Detonate" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 10 сек |
| Максимальный уровень | 4 |

### • — Проглатывание (^gGorge^*)

<img src="../images/abilities/3553.webp" alt="^gGorge^*" loading="lazy" width="80">

Проглотите врага целиком на 3 сек. Пока враг проглочен таким образом, он не может действовать, теряет 55 / 95 / 135 здоровья в секунду, а вы исцеляетесь на 55 / 95 / 135 здоровья в секунду, но вы также обездвижены на это время. Смерть или телепортация заставят вас выплюнуть врага обратно.

<details><summary>Оригинал (EN)</summary>

Swallow an enemy whole for 3 seconds. While the enemy is swallowed this way, it cannot act, loses 55 / 95 / 135 Health per second and you heal 55 / 95 / 135 Health per second, but you are also Restrained for the duration. Dying or Teleporting causes you to spit the enemy back out.

</details>

| Параметр | Значение |
| --- | --- |
| Расход маны | 100 / 135 / 170 |
| Перезарядка | 30 сек |
| Максимальный уровень | 3 |

### • — Алгоритм наведения (Targeting Algorithm)

<img src="../images/abilities/3560.webp" alt="Targeting Algorithm" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 100 сек |
| Максимальный уровень | 1 |

### • — Рёв (^gRoar^*)

<img src="../images/abilities/3595.webp" alt="^gRoar^*" loading="lazy" width="80">

### • — Турель инженера 1 (Ability_Engineer2_Turret_1)

<img src="../images/abilities/3561.webp" alt="Ability_Engineer2_Turret_1" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 1 |

### • — Странник разломов 4а (Ability_Riftwalker4a)

<img src="../images/abilities/3677.webp" alt="Ability_Riftwalker4a" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |
| Максимальный уровень | 3 |

### • — Подъём (Lift)

<img src="../images/abilities/3813.webp" alt="Lift" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 50 |
| Перезарядка | 0 сек |
| Максимальный уровень | 4 |

### • — Запуск (Launch)

<img src="../images/abilities/3804.webp" alt="Launch" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |
| Максимальный уровень | 4 |

### • — Пикирующий удар (Diving Strike)

<img src="../images/ui/icon.webp" alt="Diving Strike" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Перезарядка | 8 сек / 7 сек / 6 сек |
| Максимальный уровень | 3 |

### • — Увядание (Wilt)

<img src="../images/abilities/3898.webp" alt="Wilt" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 2 сек |
| Максимальный уровень | 4 |

### • — Изумрудная буря (Emerald Storm)

<img src="../images/ui/icon.webp" alt="Emerald Storm" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Перезарядка | 50 сек |
| Максимальный уровень | 3 |

### • — Вызвать буйный рост (Trigger Overgrowth)

<img src="../images/abilities/3895.webp" alt="Trigger Overgrowth" loading="lazy" width="80">

### • — Прикосновение леса (Forest's Touch)

<img src="../images/ui/icon.webp" alt="Forest's Touch" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Перезарядка | 35 сек |
| Максимальный уровень | 3 |

### • — Характеристики огненного кота (Ability_Firecat_Stats)

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 3 |

### • — Характеристики ледяного кота (Ability_Icecat_Stats)

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 3 |

### • — Характеристики кота Посоха мастера (Ability_SotMCat_Stats)

| Параметр | Значение |
| --- | --- |
| Максимальный уровень | 3 |

### • — Поглощение (Consume)

<img src="../images/abilities/4150.webp" alt="Consume" loading="lazy" width="80">

| Параметр | Значение |
| --- | --- |
| Расход маны | 0 |
| Перезарядка | 0 сек |
| Максимальный уровень | 4 |

