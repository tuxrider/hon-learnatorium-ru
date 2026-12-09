// Параллельный перевод пакетов корпуса HoN Learnatorium (EN → RU).
// Каждый ребёнок пишет ровно один файл: build/translations/batch_NN.json
const ROOT = "D:/PROJECT/HoN";

const batches = [
  { n: "01", seg: 114, note: "герои bushwack, prophet, riptide, shadowblade, tarot (их лор и способности) плюс effect-строки предметов" },
  { n: "02", seg: 80, note: "герои berzerker, drunken-master, geomancer, kane, king-klout, pearl, ravenor, solstice (лор + способности)" },
  { n: "03", seg: 88, note: "герои amun-ra, electrician, engineer, gunblade, keeper-of-the-forest, kinesis, magebane, nomad, silhouette (лор + способности)" },
  { n: "04", seg: 98, note: "герои cthulhuphant, deadwood, emerald-warden, fayde, gauntlet, gravekeeper, klanx, lodestone, midas, monkey-king (лор + способности)" },
  { n: "05", seg: 102, note: "герои armadon, artesia, blood-hunter, demented-shaman, empath, hellbringer, kraken, martyr, myrmidon, vindicator (лор + способности); у Artesia единый термин для Arcane Bolts / Arcane Missiles / Healing Mode" },
  { n: "06", seg: 108, note: "герои aluna, bombardier, gemini, lord-salforis, master-of-arms, moraxus, ophelia, plague-rider, scout, the-gladiator, tundra (лор + способности); имена Salforis, Ophelia, Moraxus, Aluna транслитерируй" },
  { n: "07", seg: 112, note: "герои blacksmith, dampeer, devourer (у него 5 способностей — все), flint-beastwood, pestilence, puppet-master, rampage, revenant, swiftblade, the-chipper, voodoo-jester (лор + способности)" },
  { n: "08", seg: 118, note: "герои accursed, andromeda, arachna, doctor-repulsor, monarch, pharaoh, prisoner-945, sand-wraith, tempest, the-dark-lady, valkyrie, war-beast (лор + способности); у Accursed: Cauterize → Прижигание, Sear → Прожигание, Fire Shield → Огненный щит, Flame Consumption → Пожирание огня" },
  { n: "09", seg: 126, note: "герои bubbles, corrupted-disciple, defiler, ellonia, forsaken-archer, jeraziah, maliken, moon-queen, nymphora, parasite, rhapsody, riftwalker (лор + способности); статусы вроде Frosted и Essence Shroud переводи единообразно" },
  { n: "10", seg: 132, note: "герои behemoth (5 способностей), flux, glacius, magmus, pandamonium, predator, pyromancer, sir-benzington, slither, soulstealer, succubus, torturer, witch-slayer, zephyr (лор + способности); у Flux: Pull Polarity → Притяжение, Push Polarity → Отталкивание" },
  { n: "11", seg: 131, note: "герои chronos, hammerstorm, legionnaire, night-hound, pebbles, pollywog-priest, soul-reaper, the-madman, thunderbringer, wretched-hag (лор + способности) плюс предметы Frostwolfs Skull, Icon of the Goddess, Ophelia's Pact, Puzzlebox, Sacrificial Stone, Ward of Revelation" },
  { n: "12", seg: 153, note: "только предметы: 27 названий, 21 полное описание, 27 flavor-текстов, 78 effect-строк (Abyssal Flower, Adeve's Cloak, Alchemist's Bones, Bound Eye, Codex, Daemonic Breastplate, Dawnbringer, Doombringer, Dreamcatcher, Energizer, Frostfield Plate, Helm of the Black Legion, Insanitarius, Kuldra's Sheepstick, Nullfire Blade, Phantasmal Treads, Ring of the Teacher, Runed Cleaver, Savage Mace, Shield of the Five, Sinner's Inscription, Starscribe Boots, Stormspirit и др.)" },
  { n: "13", seg: 197, note: "только предметы: 38 названий, 24 описания, 37 flavor-текстов, 97 effect-строк (Acolyte's Staff, Amulet of Exile, Assassin's Shroud, Astrolabe, Blight Stones, Blood Chalice, Crown Greaves, Desert Scream, Dust of Revelation, Elder Parasite, Flame Belcher, Flayer, Frostburn, Frozenlight, Ghost Marchers, Grimoire of Power, Ioyn Stone, Lex Talionis, Master's Legacy, Mock of Brilliance, Nome's Wisdom, Null Stone, Oblivion Hammer, Portal Key, Psionic Hood и др.)" },
  { n: "14", seg: 221, note: "предметы: 55 названий, 18 описаний, 54 flavor-текста, 91 effect-строка (Abyssal Skull, Arcana, Armor of the Mad Mage, Axe of the Malphai, Barrier Idol, Behemoth's Heart, Blessed Orb, Bottle, Brutalizer, Crushing Claws, Dancing Blade, Devourer's Gauntlet, Duck Boots, Firebrand, Fortified Bracer, Genjuro, Geometer's Bane, Gloves of the Swift, Guardian Ring, Health Potion, Helm of the Victim, Hungry Spirit, Icebrand, Immortal Pride, Inquisitor's Flail и др.) плюс 6 способности нейтральных юнитов" },
  { n: "15", seg: 326, note: "короткие строки: 103 названия предметов (Apprentice's Robe, Barbed Armor, Beastheart, Belt of Vitality, Blood Ruby, Bolstering Armband, Brimstone Plate, Broadsword, Burning Temper, Chaosbrand, Charged Hammer, Cheese, Corrupted Sword, Crimson Guard, Emberstone Bracers, Ether Jewel, Faux Bow, Flamekeeper's Oath, Fleetfeet, Fluffy's Fleeting Feather, Glowstone, Golden Apple, Golden Reach, Halberd и др.), 104 названия способностей нейтралов/предметов, 48 flavor-текстов, 12 описаний, 7 названий ролей, 6 тегов категорий, 2 заголовка разделов" },
];

function brief(b) {
  const f = "build/batches/batch_" + b.n + ".json";
  const o = "build/translations/batch_" + b.n + ".json";
  return [
    "Задача: перевести пакет N" + b.n + " корпуса Heroes of Newerth с английского на русский и записать результат файлом.",
    "Прочитай по порядку, это обязательные входные данные:",
    "1) " + ROOT + "/build/INSTRUCTIONS_TRANSLATE.md — правила работы и формат вывода;",
    "2) " + ROOT + "/GLOSSARY.md — обязательная игровая терминология (применяй точно так же, как в таблице);",
    "3) " + ROOT + "/" + f + " — входной пакет вида {\"batch\",\"count\",\"segments\":[{\"id\",\"en\"}]}. Всего сегментов: " + b.seg + ". В этом пакете: " + b.note + ".",
    "Сделай перевод всех " + b.seg + " сегментов и запиши " + ROOT + "/" + o + " строго как JSON-объект {\"<id>\":\"<перевод>\"} — те же ключи, что во входе, ровно " + b.seg + " штук, без markdown-обёртки, без комментариев, без лишних ключей.",
    "Жёсткие требования к каждому переводу:",
    "- только русский; оригинал в скобках не дублируй;",
    "- числа, проценты и значения по уровням переноси дословно и в том же порядке, разделитель «пробел / пробел»: 110 / 140 / 170 / 200;",
    "- абзацы разделяй escape-последовательностью \\n\\n (одинарный перенос — \\n), как в оригинале; файл обязан парситься как JSON;",
    "- никаких символов ^, {, } и никаких untranslated английских слов, кроме имён собственных и геймерских терминов (стан, дебафф, мид, керри, вард, крип);",
    "- ключи :name — короткое название в именительном падеже без точки на конце; ключи :lore — связный художественный перевод; ключи :desc / :desc_full / :flavor / itemtip — точный перевод игрового текста, ничего не добавлять и не опускать; ключи role: / tag: / heading: — интерфейсные метки со строчной буквы (кроме заголовков разделов и имён команд).",
    "Границы: ты создаёшь ровно один файл — " + o + ". Другие файлы проекта не читай (кроме трёх указанных выше), не меняй и не удаляй, команды не запускай, других агентов не нанимай.",
    "Проверка перед завершением: убедись, что JSON читается и в нём ровно " + b.seg + " ключей, все ключи совпадают с входом.",
    "В ответ пришли: путь к файлу, фактическое число ключей и 3 примера «en → ru» из этого пакета.",
  ].join("\n");
}

const items = batches.map((b) => ({
  key: "tr" + b.n,
  label: "Перевод пакета " + b.n,
  agent: "worker",
  cwd: ROOT,
  task: brief(b),
}));

const results = await runs.all(items);

return results.map((r, i) => ({
  batch: batches[i].n,
  ok: r.ok,
  runId: r.runId,
  output: String(r.output || r.error || "").slice(0, 260),
}));
