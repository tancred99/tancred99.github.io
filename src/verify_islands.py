# Checks src/islands_data.py: stable id format, no duplicates, required phrases, basic text hygiene.
# Run from the repo root or src/: python3 src/verify_islands.py
import os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import islands_data as d
errs = []
f = d.flat()
ids = collections.Counter(p["id"] for p in f)
for k, v in ids.items():
    if v > 1: errs.append("duplicate id " + k)
isl_ids = collections.Counter(i["id"] for i in d.ISLANDS)
for k, v in isl_ids.items():
    if v > 1: errs.append("duplicate island " + k)
for i in d.ISLANDS:
    for p in i["phrases"]:
        pid, ru, en, note, alts = p
        if not re.fullmatch(re.escape(i["id"]) + r"-\d\d", pid): errs.append("bad id " + pid)
        if not re.search(r"[А-Яа-яЁё]", ru): errs.append("no Cyrillic: " + pid)
        if re.search(r"[A-Za-z]", ru): errs.append("Latin letters in Russian: " + pid)
        if "  " in ru or ru != ru.strip(): errs.append("spacing: " + pid)
        if not en.strip(): errs.append("no English: " + pid)
        if not isinstance(alts, list): errs.append("alts not list: " + pid)
        for a in alts:
            if re.search(r"[A-Za-z]", a): errs.append("Latin letters in alt: " + pid)
            if a == ru: errs.append("alt equals main: " + pid)
REQUIRED = ["Простите, а на каком языке вы говорите?", "Я учу русский язык. Можно немного попрактиковаться?",
            "Я из Америки.", "Я плохо говорю по-русски, но стараюсь.", "Повторите, пожалуйста, медленнее.",
            "С Рождеством!", "Хорошего вечера! — И тебе того же!", "Счастливого пути!", "Удачи!", "Пока не знаю."]
have = {p["ru"] for p in f}
for r in REQUIRED:
    if r not in have: errs.append("missing required phrase: " + r)
# words that must carry ё in this data set
for w in ["зелёный", "счёт", "всё", "живём", "заведём", "семьёй", "днём", "идёт", "живёте"]:
    for p in f:
        if re.search(r"\b" + w.replace("ё", "е") + r"\b", p["ru"].lower()): errs.append("missing ё (%s): %s" % (w, p["id"]))
print(len(d.ISLANDS), "islands", len(f), "phrases;", "per island:", sorted(set(len(i["phrases"]) for i in d.ISLANDS)))
for e in errs: print("ERROR", e)
print("ERRORS:", len(errs))
sys.exit(1 if errs else 0)
