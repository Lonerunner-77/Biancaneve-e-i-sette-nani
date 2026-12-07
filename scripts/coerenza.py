#!/usr/bin/env python3
"""Coerenza interna di una skill dei nani (italiana o inglese, light o FULL).
Uso: python3 scripts/coerenza.py <cartella della skill> [...]   Esce con 1 se trova problemi.
Controlla:
1. le skill precaricate: il campo `skills:` di ogni scheda, la riga «Skill — attive» della scheda,
   la riga «Precaricate» della scheda (se c'è) e la colonna «Precaricate» della tabella delle skill;
2. i rimandi a un paragrafo (§N o §N.M): il paragrafo deve esistere in SKILL.md o in un file delle regole;
3. i rimandi a un file della skill (`regole/x.md`, `schede/x.md`, `modelli/x.md` e gli inglesi).
Limiti dichiarati:
- un rimando §N è valido se il paragrafo N esiste in SKILL.md; un rimando scritto «regole/x.md §N»
  (o «rules/x.md §N») è valido se N esiste in quel file. Non controlla che il paragrafo sia quello giusto;
- i rimandi ai file sono controllati solo se scritti fra apici inversi e con estensione .md;
- le skill vanno scritte fra apici inversi; il campo `skills:` può essere un elenco o `[a, b]`.
"""
import pathlib, re, sys

NOMI = {  # prefisso del file della scheda -> nome del nano come compare nelle tabelle
    "biancaneve": "BIANCANEVE", "dotto": "DOTTO", "brontolo": "BRONTOLO", "mammolo": "MAMMOLO",
    "gongolo": "GONGOLO", "eolo": "EOLO", "pisolo": "PISOLO", "cucciolo": "CUCCIOLO",
    "snow": "SNOW WHITE", "doc": "DOC", "grumpy": "GRUMPY", "bashful": "BASHFUL",
    "happy": "HAPPY", "sneezy": "SNEEZY", "sleepy": "SLEEPY", "dopey": "DOPEY",
}
CARTELLE = ("schede", "regole", "modelli", "cards", "rules", "templates")


def skill_nomi(testo):
    """I nomi fra apici inversi, senza il prefisso del plugin (finance:pricing -> pricing)."""
    return {n.split(":")[-1] for n in re.findall(r"`([a-z0-9:-]+)`", testo)}


def frontmatter_skills(testo):
    m = re.match(r"^---\n(.*?)\n---\n", testo, re.S)
    if not m:
        return set()
    fm = m.group(1)
    riga = re.search(r"^skills:\s*\[(.*)\]\s*$", fm, re.M)
    if riga:
        return {x.strip().strip("'\"").split(":")[-1] for x in riga.group(1).split(",") if x.strip()}
    blocco = re.search(r"^skills:\n((?:  - .*\n?)+)", fm, re.M)
    if not blocco:
        return set()
    return {r.strip()[2:].strip().split(":")[-1] for r in blocco.group(1).splitlines() if r.strip()}


def controlla(cartella):
    cartella = pathlib.Path(cartella)
    errori = []
    schede = next((cartella / c for c in ("schede", "cards") if (cartella / c).is_dir()), None)
    regole = next((cartella / c for c in ("regole", "rules") if (cartella / c).is_dir()), None)
    if schede is None:
        return [f"{cartella}: nessuna cartella schede/ o cards/"]
    testi = {p: p.read_text(encoding="utf-8") for p in cartella.rglob("*.md")}

    # 1. Skill precaricate
    tabella = {}  # nome del nano -> insieme della colonna «Precaricate»
    for p, t in testi.items():
        righe = t.splitlines()
        for i, r in enumerate(righe):
            if not r.startswith("|"):
                continue
            celle = [c.strip() for c in r.strip("|").split("|")]
            col = next((k for k, c in enumerate(celle) if c in ("Precaricate", "Preloaded")), None)
            if col is None:
                continue
            for r2 in righe[i + 2:]:
                if not r2.startswith("|"):
                    break
                c2 = [c.strip() for c in r2.strip("|").split("|")]
                for nome in NOMI.values():
                    if re.search(r"\b" + nome + r"\b", c2[0]):
                        tabella.setdefault(nome, (p, set()))
                        tabella[nome] = (p, tabella[nome][1] | skill_nomi(c2[col]))
    for p in sorted(schede.glob("*.md")):
        t = testi[p]
        nome = NOMI.get(p.name.split("-")[0], "?")
        fm = frontmatter_skills(t)
        rel = p.relative_to(cartella)
        attive = re.search(r"\*\*Skills? — (?:attive|active):\*\*(.*?)\*\*(?:disponibili|available):", t)
        if attive:
            a = skill_nomi(attive.group(1))
            if a != fm:
                errori.append(f"{rel}: «attive» {sorted(a)} diverse dal campo skills: {sorted(fm)}")
        elif fm:
            errori.append(f"{rel}: ha skills: {sorted(fm)} ma nessuna riga «Skill — attive»")
        prec = re.search(r"^(?:- )?\*\*(?:Precaricat[ae]|Preloaded):\*\*", t, re.M)
        if prec:
            # tutto il paragrafo, fino al primo «Su richiesta»/«Sempre», alla riga vuota o al punto elenco seguente
            resto = t[prec.end():]
            fine = re.search(r"\n\s*\n|\n- |\*\*(?:Su richiesta|On request|Sempre|Always)\b", resto)
            pz = skill_nomi(resto[:fine.start()] if fine else resto)
            if pz != fm:
                errori.append(f"{rel}: la riga «Precaricate» {sorted(pz)} non corrisponde al campo skills: {sorted(fm)}")
        if nome in tabella:
            tp, ts = tabella[nome]
            if ts != fm:
                errori.append(f"{tp.relative_to(cartella)}: {nome} nella colonna «Precaricate» ha {sorted(ts)}, la scheda {rel} ha skills: {sorted(fm)}")
        elif fm:
            errori.append(f"{rel}: {nome} ha skill precaricate ma non è nella tabella «Precaricate»")

    # 2. Rimandi ai paragrafi
    def numeri(testo):
        n = set(m.group(1) for m in re.finditer(r"^#{2,4} (\d+(?:\.\d+)*)[.\s–-]", testo, re.M))
        for m in re.finditer(r"^## (\d+)–(\d+)\.", testo, re.M):
            n.update(str(k) for k in range(int(m.group(1)), int(m.group(2)) + 1))
        return n
    della_skill = numeri(testi.get(cartella / "SKILL.md", ""))
    # le regole private continuano la numerazione della skill (es. §11.5 in regole/): quei titoli valgono
    # come paragrafi della skill solo se il loro numero non ricomincia da 1 nel file
    for p in (sorted(regole.glob("*.md")) if regole else []):
        n = numeri(testi.get(p, ""))
        if n and "1" not in n and not any(x.startswith("1.") for x in n):
            della_skill |= n
    for p, t in testi.items():
        if p.name in ("CHANGELOG.md", "CONSUMO.md", "CONSUMPTION.md"):
            continue
        for m in re.finditer(r"(?:`?((?:regole|rules)/[A-Za-z0-9._-]+\.md)`?,?\s+)?§\s?(\d+(?:\.\d+)*)", t):
            file, num = m.group(1), m.group(2)
            validi = numeri(testi.get(cartella / file, "")) if file else della_skill
            if num not in validi:
                dove = f"{file} §{num}" if file else f"§{num} della skill"
                errori.append(f"{p.relative_to(cartella)}: rimanda a {dove}, che non esiste")

    # 3. Rimandi ai file della skill
    for p, t in testi.items():
        if p.name == "CHANGELOG.md":  # la storia può nominare file che non ci sono più
            continue
        for m in re.finditer(r"`((?:" + "|".join(CARTELLE) + r")/[A-Za-z0-9._/-]+\.md)`", t):
            if not (cartella / m.group(1)).exists():
                errori.append(f"{p.relative_to(cartella)}: rimanda a `{m.group(1)}`, che non esiste")
    return sorted(set(errori))


if __name__ == "__main__":
    tutti = []
    for c in sys.argv[1:]:
        e = controlla(c)
        tutti += e
        print(f"{c}: " + ("coerente" if not e else f"{len(e)} problemi"))
        for x in e:
            print("  ✗", x)
    sys.exit(1 if tutti else 0)
