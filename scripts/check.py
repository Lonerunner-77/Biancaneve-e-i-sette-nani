#!/usr/bin/env python3
"""Controlli del pacchetto. Esce con 1 se qualcosa non va. Uso: python3 scripts/check.py"""
import json, re, sys, zipfile, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "biancaneve-e-i-sette-nani"
EN = ROOT / "en" / "skills" / "snow-white-and-the-seven-dwarfs"
NS = ROOT / "strumenti" / "skills" / "nani-strumenti"
NSE = ROOT / "en" / "tools" / "skills" / "dwarves-tools"
AMMESSI = {"name", "description", "license", "metadata", "compatibility", "allowed-tools"}
errors = []


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        out[k.strip()] = v.strip().strip('"')
    return out


def controlla_skill(cartella, etichetta):
    """Regole di caricamento su claude.ai per il SKILL.md di una skill."""
    fm = frontmatter((cartella / "SKILL.md").read_text(encoding="utf-8"))
    if fm is None:
        errors.append(f"{etichetta}: manca il frontmatter")
        return
    extra = set(fm) - AMMESSI
    if extra:
        errors.append(f"{etichetta}: campi non ammessi su claude.ai: {sorted(extra)}")
    name = fm.get("name", "")
    if name != cartella.name or not re.fullmatch(r"[a-z0-9-]{1,64}", name) or re.search("claude|anthropic", name):
        errors.append(f"{etichetta}: name non valido: {name!r}")
    d = fm.get("description", "")
    if not 0 < len(d) <= 1024 or re.search(r"[<>]", d):
        errors.append(f"{etichetta}: description vuota, oltre 1024 caratteri ({len(d)}) o con < >")


def controlla_zip(zp, cartella):
    """Lo zip contiene la voce della cartella ed è identico, file per file, alla cartella."""
    rel = zp.relative_to(ROOT)
    if not zp.exists():
        errors.append(f"{rel} manca: esegui scripts/build.sh")
        return
    with zipfile.ZipFile(zp) as zf:
        nomi = zf.namelist()
        inzip = {n: zf.read(n) for n in nomi if not n.endswith("/")}
    if f"{cartella.name}/" not in nomi:
        errors.append(f"{rel}: manca la voce della cartella: claude.ai lo rifiuta; esegui scripts/build.sh")
    nascosti = [n for n in nomi if any(p.startswith(".") for p in n.split("/"))]
    if nascosti:
        errors.append(f"{rel}: contiene file nascosti: {nascosti}")
    ondisk = {str(p.relative_to(cartella.parent)): p.read_bytes() for p in cartella.rglob("*")
              if p.is_file() and not any(x.startswith(".") for x in p.relative_to(cartella).parts)}
    if inzip != ondisk:
        errors.append(f"{rel} non corrisponde a {cartella.relative_to(ROOT)}: esegui scripts/build.sh")


# 1. SKILL.md della skill principale
controlla_skill(SKILL, "SKILL.md")

# 2. agents/ uguale alle schede, BIANCANEVE esclusa; nessun nano può lanciare agenti
def controlla_agenti(cartella_schede, cartella_agenti, esclusa):
    schede = {p.name for p in cartella_schede.glob("*.md")} - {esclusa}
    agenti = {p.name for p in cartella_agenti.glob("*.md")}
    ra = cartella_agenti.relative_to(ROOT)
    if schede != agenti:
        errors.append(f"{ra}/ diverso dalle schede: mancano {sorted(schede - agenti)}, in più {sorted(agenti - schede)}")
    for n in schede & agenti:
        a, s = (cartella_agenti / n).read_text(encoding="utf-8"), (cartella_schede / n).read_text(encoding="utf-8")
        if a != s:
            errors.append(f"{ra}/{n} non è uguale alla scheda: esegui scripts/build.sh")
        fa = frontmatter(a) or {}
        if fa.get("name") != n[:-3]:
            errors.append(f"{ra}/{n}: name {fa.get('name')!r} diverso dal nome del file")
        tools = [t.strip() for t in fa.get("tools", "").split(",")]
        if not fa.get("tools") or "Agent" in tools or "Task" in tools:
            errors.append(f"{ra}/{n}: tools deve essere un elenco esplicito senza Agent")


controlla_agenti(SKILL / "schede", ROOT / "agents", "biancaneve-bianca.md")

# 2b. Edizione inglese: stesse regole, stessi nani, stessa versione
controlla_skill(EN, "en SKILL.md")
controlla_agenti(EN / "cards", ROOT / "en" / "agents", "snow-white.md")
INGLESI = {"biancaneve": "snow", "dotto": "doc", "brontolo": "grumpy", "mammolo": "bashful",
           "gongolo": "happy", "eolo": "sneezy", "pisolo": "sleepy", "cucciolo": "dopey"}
nomi_it = sorted(INGLESI.get(p.name.split("-")[0], "?") for p in (SKILL / "schede").glob("*.md"))
nomi_en = sorted(p.name.split("-")[0] for p in (EN / "cards").glob("*.md"))
if nomi_it != nomi_en:
    errors.append(f"en: le schede non corrispondono ai nani italiani: {nomi_en} invece di {nomi_it}")

# 3. Nessun dato personale. Si guardano i file di testo e il contenuto degli zip.
#    Parole in più da vietare: una per riga in scripts/parole-vietate.txt (file locale, fuori da git).
SPIE = [
    (r"\b[A-Za-z0-9_-]{40,}\b", "una stringa lunga, in stile id"),
    (r"\b(?=[A-Za-z0-9_-]*[A-Z])(?=[A-Za-z0-9_-]*[a-z])(?=[A-Za-z0-9_-]*\d)1[A-Za-z0-9_-]{24,}\b", "un id in stile Google Drive"),
    (r"[A-Za-z0-9._%+-]+@(?!users\.noreply\.github\.com)[A-Za-z0-9-]+\.[a-z]{2,}", "un indirizzo email"),
    (r"/Users/[A-Za-z]|/home/[a-z]+/|[A-Z]:\\\\Users", "un percorso personale"),
    (r"Il mio Drive|My Drive/", "un percorso di Drive personale"),
]
vietate = ROOT / "scripts" / "parole-vietate.txt"
if vietate.exists():
    for w in vietate.read_text(encoding="utf-8").split("\n"):
        if w.strip():
            SPIE.append((r"(?i)\b" + re.escape(w.strip()) + r"\b", "una parola vietata"))


# Il nome del repository è lungo ma non è un dato personale: si toglie prima di cercare.
NOME_REPO = "Biancaneve-e-i-sette-nani-the-perfect-agent-s-team"


def cerca_spie(nome, testo):
    testo = testo.replace(NOME_REPO, "")
    for regex, cosa in SPIE:
        m = re.search(regex, testo)
        if m:
            errors.append(f"{nome}: sembra contenere {cosa} («{m.group(0)[:12]}…»)")


TESTO = {".md", ".json", ".sh", ".yml", ".yaml", ".txt", ".py"}
for p in sorted(ROOT.rglob("*")):
    rel = p.relative_to(ROOT)
    if not p.is_file() or rel.parts[0] == ".git" or p == vietate:
        continue
    if (p.suffix in TESTO or p.name.startswith("LICENSE")) and p.name != "check.py":
        cerca_spie(str(rel), p.read_text(encoding="utf-8"))
    elif p.suffix == ".zip":
        try:
            with zipfile.ZipFile(p) as zf:
                for n in zf.namelist():
                    if pathlib.PurePosixPath(n).suffix in TESTO:
                        cerca_spie(f"{rel}!{n}", zf.read(n).decode("utf-8", "replace"))
        except zipfile.BadZipFile:
            errors.append(f"{rel}: non è uno zip valido")

# 4. Lo zip della skill principale
controlla_zip(ROOT / "dist" / "biancaneve-e-i-sette-nani.zip", SKILL)
controlla_zip(ROOT / "dist" / "snow-white-and-the-seven-dwarfs.zip", EN)

# 5. nani-strumenti (e dwarves-tools): una skill sola, con un file per strumento
def controlla_strumenti(NS, cartella_strumenti, etichetta, intestazione, prefisso):
    controlla_skill(NS, etichetta)
    altre = sorted(p.name for p in NS.parent.iterdir() if p.name != NS.name)
    if altre:
        errors.append(f"{NS.parent.relative_to(ROOT)}: deve contenere solo {NS.name}, trovate anche {altre}")
    for lic in ("LICENSE", "LICENSE-OMC.txt", "LICENSE-PSTACK.txt"):
        for dove in (NS, NS.parent.parent):
            if not (dove / lic).exists():
                errors.append(f"{dove.relative_to(ROOT)}: manca {lic}")
    indice = (NS / "SKILL.md").read_text(encoding="utf-8")
    file_strumenti = {p.name for p in (NS / cartella_strumenti).glob("*.md")}
    citati = set(re.findall(r"`" + cartella_strumenti + r"/([a-z0-9-]+\.md)`", indice))
    if file_strumenti != citati:
        errors.append(f"{etichetta}: indice e file diversi: senza file {sorted(citati - file_strumenti)}, fuori dall'indice {sorted(file_strumenti - citati)}")
    LANCIA = r"subagent_type|\bTask\(|\bAgent\(|strumento Agent|Agent tool|\bspawn (a|an|the) |/team\b"
    for p in sorted((NS / cartella_strumenti).glob("*.md")):
        c = p.read_text(encoding="utf-8")
        if c.startswith("---"):
            errors.append(f"{etichetta}/{p.name}: non deve avere frontmatter (non è una skill a sé)")
        if intestazione not in c or "LICENSE-OMC.txt" not in c:
            errors.append(f"{etichetta}/{p.name}: manca la sezione «Come la usa» o la riga della licenza")
        if "§" in re.sub(r"Karpathy §\d", "", c):
            errors.append(f"{etichetta}/{p.name}: cita un paragrafo per numero (§): i numeri cambiano fra le versioni, usa il titolo")
        m = re.search(r"regol[ae] (di onestà )?\d|\brules? \d|compito \d", c)
        if m:
            errors.append(f"{etichetta}/{p.name}: cita una regola per numero («{m.group(0)}»): usa il titolo")
        m = re.search(r"\b(engineering|superpowers|operations|productivity|design|finance|sales|data|marketing-skills|context-engineering|legal):[a-z]", c)
        if m:
            errors.append(f"{etichetta}/{p.name}: nomina una skill con il prefisso di un plugin («{m.group(0)}»): non tutti lo hanno")
        for riga in c.splitlines():
            # Le righe che dicono cosa è stato tolto o vietato possono nominare gli agenti.
            if re.search(LANCIA, riga) and not re.search(r"rimosso per i nani|\[nani:|Non lancia|non lancia|Modifiche:|removed for the dwarves|\[dwarves:|Does not launch|does not launch|Changes:", riga):
                errors.append(f"{etichetta}/{p.name}: sembra lanciare agenti: «{riga.strip()[:60]}…»")


controlla_strumenti(NS, "strumenti", "nani-strumenti", "## Come la usa", "nani-")
controlla_strumenti(NSE, "tools", "dwarves-tools", "## How ", "dwarves-")
controlla_zip(ROOT / "dist" / "nani-strumenti.zip", NS)
controlla_zip(ROOT / "dist" / "dwarves-tools.zip", NSE)

# 5b. Nessun file nascosto dentro le skill (un .env o una bozza finirebbero nel repository)
for cartella in (SKILL, EN, NS, NSE):
    nascosti = sorted(str(p.relative_to(ROOT)) for p in cartella.rglob("*")
                      if any(x.startswith(".") for x in p.relative_to(cartella).parts) and p.name != ".DS_Store")
    if nascosti:
        errors.append(f"file nascosti dentro una skill: {nascosti}")

# 5c. Ogni skill porta con sé licenza, istruzioni e versione: lo zip viaggia da solo
def versione_di(rel):
    try:
        return json.loads((ROOT / rel).read_text(encoding="utf-8")).get("version", "?")
    except (OSError, ValueError):
        return "?"

for cartella, richiesti, manifest in (
    (SKILL, ("LICENSE", "LEGGIMI.md", "LICENSE-KARPATHY-SKILLS.txt"), ".claude-plugin/plugin.json"),
    (EN, ("LICENSE", "README.md", "LICENSE-KARPATHY-SKILLS.txt"), "en/.claude-plugin/plugin.json"),
    (NS, ("LICENSE", "LEGGIMI.md"), "strumenti/.claude-plugin/plugin.json"),
    (NSE, ("LICENSE", "README.md"), "en/tools/.claude-plugin/plugin.json"),
):
    for nome in richiesti:
        if not (cartella / nome).exists():
            errors.append(f"{cartella.relative_to(ROOT)}: manca {nome}")
    testo = (cartella / "SKILL.md").read_text(encoding="utf-8")
    if not (frontmatter(testo) or {}).get("license"):
        errors.append(f"{cartella.relative_to(ROOT)}/SKILL.md: manca il campo license nel frontmatter")
    v = versione_di(manifest)
    if f"_Versione {v}" not in testo and f"_Version {v}" not in testo:
        errors.append(f"{cartella.relative_to(ROOT)}/SKILL.md: non dichiara la versione {v} di {manifest}")

# 5d. Coerenza interna: skill precaricate, rimandi ai paragrafi e ai file (scripts/coerenza.py)
sys.path.insert(0, str(ROOT / "scripts"))
import coerenza
for cartella in (SKILL, EN):
    errors.extend(f"{cartella.relative_to(ROOT)}: {e}" for e in coerenza.controlla(cartella))

# 6. Manifest, catalogo e versioni
orfani = sorted(p.name for p in (ROOT / "dist").iterdir() if p.name not in {"biancaneve-e-i-sette-nani.zip", "snow-white-and-the-seven-dwarfs.zip", "nani-strumenti.zip", "dwarves-tools.zip"})
if orfani:
    errors.append(f"dist/: file non previsti: {orfani}")
manifest = {}
for rel in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "en/.claude-plugin/plugin.json", "strumenti/.claude-plugin/plugin.json", "en/tools/.claude-plugin/plugin.json"):
    try:
        manifest[rel] = json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        errors.append(f"{rel}: non si legge come JSON ({e})")
for pl in manifest.get(".claude-plugin/marketplace.json", {}).get("plugins", []):
    if not (ROOT / pl.get("source", "?") / ".claude-plugin" / "plugin.json").exists():
        errors.append(f"marketplace.json: la source {pl.get('source')!r} di {pl.get('name')!r} non contiene .claude-plugin/plugin.json")
versione = manifest.get(".claude-plugin/plugin.json", {}).get("version", "?")
for readme, parola in (("README.md", "versione"), ("README.en.md", "version")):
    if not (ROOT / readme).exists() or f"{parola}-{versione}-" not in (ROOT / readme).read_text(encoding="utf-8"):
        errors.append(f"{readme}: manca o il distintivo della versione non dice {versione}")
if manifest.get("en/.claude-plugin/plugin.json", {}).get("version") != versione:
    errors.append("en/.claude-plugin/plugin.json: la versione non è uguale a quella italiana")
prima = re.search(r"^## (\S+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
if not prima or prima.group(1) != versione:
    errors.append(f"CHANGELOG.md: la prima voce è {prima.group(1) if prima else None!r}, plugin.json dice {versione!r}")

# 7. Nessun indirizzo email personale nei dati dei commit (autore e chi ha registrato).
import subprocess
COMMIT_NOTI = set()  # commit con un indirizzo non anonimo accettato: nessuno
ANONIMI = {"noreply@github.com", "noreply@anthropic.com"}
if (ROOT / ".git").exists():  # da uno zip, senza storia, il controllo non ha senso
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "log", "--format=%H %ae %ce"], capture_output=True, text=True, timeout=60)
        if out.returncode != 0:
            errors.append("dati dei commit: git log è fallito, il controllo degli indirizzi non è stato fatto")
        for riga in out.stdout.splitlines():
            sha, *indirizzi = riga.split()
            for addr in indirizzi:
                anonimo = addr in ANONIMI or addr.endswith("@users.noreply.github.com")
                if not anonimo and sha not in COMMIT_NOTI:
                    errors.append(f"dati del commit {sha[:7]}: un indirizzo email non anonimo («{addr[:3]}…@{addr.split('@')[-1]}»)")
        tronca = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--is-shallow-repository"], capture_output=True, text=True, timeout=30)
        if tronca.stdout.strip() == "true":
            print("! storia troncata: il controllo degli indirizzi ha guardato solo i commit scaricati")
    except (OSError, subprocess.SubprocessError) as e:
        errors.append(f"dati dei commit: controllo degli indirizzi non riuscito ({e})")

for e in errors:
    print("✗", e)
print("✓ tutto a posto" if not errors else f"{len(errors)} problemi")
sys.exit(1 if errors else 0)
