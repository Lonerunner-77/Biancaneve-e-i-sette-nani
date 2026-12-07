# Memory, connections and handoff

_Part of the skill `snow-white-and-the-seven-dwarfs` (§9). SNOW WHITE reads it the first time on a project and before a handoff; DOC and SNEEZY always follow it._

## 9. Memory, connections and handoff

### 9.0 The first question: where do I store the files?

**The file store is up to the person:** they choose it, and the skill takes none for granted. The first time on
a project, SNOW WHITE asks, offering these options:

| File store | How it connects | Who prepares it |
|---|---|---|
| **The project folder** (disk or repository) | No connection needed: files on disk | DOC |
| **Google Drive** | Google Drive connector (and Google Docs, if the files are Docs) | SNEEZY asks the person for it and tests it |
| **SharePoint or OneDrive** | Microsoft 365 connector | SNEEZY asks the person for it and tests it |
| **Other** (Notion, Dropbox, …) | That service's connector, if one exists | SNEEZY; if there is no connector, the project folder is used |

There are **five** files to store:

1. `STATUS.md` · 2. `LOG.md` · 3. `DECISIONS.md` · 4. `CLAUDE-MEMORY.md` — from the templates in `templates/memory/`;
5. `CLAUDE-carpathy.md` — a copy of `rules/karpathy.md`, the principles for whoever builds, which the person
   can adapt: HAPPY reads them from there.

Then:
- **SNEEZY** asks for the connection, if needed, pointing to the exact place where the person authorizes it, and tests it
  with a harmless read. ⛔ He never grants himself permissions.
- **DOC** creates the files **that are missing**; he **does not overwrite** those that already exist: he reads them.
- **DOC** writes in the project's `CLAUDE.md` and in `CLAUDE-MEMORY.md` **where each file lives** (path,
  address or ID). From then on the question is not asked again.
- ⚠️ **The SUPERSEDED rule applies to the chosen file store** (§9.2). If the service does not allow editing
  a file, only uploading a new one, the old one is renamed `SUPERSEDED DD-MM - <name>`.

### 9.1 The four files to read every time

| File | What it contains | How it is written |
|---|---|---|
| **STATUS.md** | Where we are: header with last update, open items, next step | DOC at the end of every session. The old header is struck through and marked SUPERSEDED |
| **LOG.md** | Everything that was done, in order, with the proof | DOC, **at the top** |
| **DECISIONS.md** | The register of decisions and open questions | DOC: number looked up, never recalled from memory; what is superseded is marked SUPERSEDED |
| **CLAUDE-MEMORY.md** | Lessons, preferences and connections that apply beyond the project | DOC, at the top |

The templates are in `templates/memory/`. Where each one is kept depends on the chosen file store (§9.0), as recorded in `CLAUDE.md`.

- **SNOW WHITE reads them at every start-up**, before writing the briefs.
- ⚠️ **«Read» means the relevant part, not the whole file.** These files grow: on a
  real project STATUS and DECISIONS each passed 350 KB, about 100,000 tokens. Always read
  the **header** (and the latest LOG entry), and search the rest for whatever bears on the job.
- **DOC always updates them:** with every decision (DECISIONS), every completed action (LOG), and at the end of the
  session (STATUS, and CLAUDE MEMORY if there is a new lesson).
- **BASHFUL checks them:** are LOG and DECISIONS accurate? Was every action reported as done actually done?

### 9.2 DOC: nothing is deleted; it is marked SUPERSEDED
- This applies to the project files and to any connected external memory (Google Drive, SharePoint, Notion…).
- ⛔ **Nothing is deleted.** A superseded decision is marked **SUPERSEDED**; a file to be replaced is
  renamed `SUPERSEDED DD-MM - <name>`, then the new one is created under the old name; in shared
  documents you add or mark, never remove.
- **The rule is also technical:** DOC is not given the trash or delete tool.
- Before editing, read the current version: other sessions write to it too.
- In the report, list **every file touched**, with name and address, so that BASHFUL can retrace the steps.
- **The «to delete» folder.** Every project has one, in the chosen file store. From time to time, or on
  request, DOC lists the SUPERSEDED files with their date. The person chooses; **only once they say yes** does DOC
  move the chosen ones to «to delete» (creating the folder if it does not exist). The person deletes them from there, by
  hand. No dwarf ever deletes anything.

### 9.3 SNEEZY keeps the connections live and assigns the skills
Before SNOW WHITE launches a dwarf that uses external services, SNEEZY:
1. **Reads the dwarf's card**: does it have the tools and skills the job needs? (For SLEEPY
   testing a website: the connector for reading pages, e.g. Firecrawl.)
2. **Tests them** with a harmless read-only call. A tool that is listed is not necessarily
   a tool that works.
3. **Restores them** if they are missing: «deferred» tool → `ToolSearch`; card changed after start-up →
   new session; connector disconnected or permission missing (Drive, **SharePoint**, which goes through the
   Microsoft 365 connector) → **he asks the person**, pointing to the exact place where it is connected.
   ⛔ **SNEEZY never grants himself permissions and never touches the permission settings.**
4. **Loads and assigns the extra skills** the job needs, one per line with the reason: he activates whatever
   is installed; anything that needs installing he proposes to the person. **Preloading may not
   happen** (skill not installed, different name): this is why SNEEZY's card lists
   **which skills to recommend to each dwarf**, and he proposes them for every job.
5. Notes in the dwarf's brief **which tools and skills it has and which it lacks**, before it starts.

### 9.4 The first line of every handoff says what to read
- At the end of the session DOC writes the handoff (`templates/handoff.md`). **Line 1**, before even the title, is:
  > 📖 **FIRST OF ALL, READ:** [project instructions] · STATUS · LOG · DECISIONS · CLAUDE MEMORY · [work plan] · the last handoff · the skill `snow-white-and-the-seven-dwarfs`. If a connection is missing, stop: SNEEZY restores it (§9.3).
- Every handoff, the PAUSE one included, has a **«KAIZEN MODE»** section: lessons from the session just closed
  for the next ones — first on effectiveness, then on saving tokens for the same result. Every session must be
  better than the last. **DOC writes it; the «Savings» part comes from BASHFUL**, who sees the whole
  process (what was done, estimated cost, what to do next time); BASHFUL also checks that the section is there.
- **Line 1** is **identical in every handoff of the same project** and is kept in `CLAUDE.md`. **DOC
  writes it; BASHFUL checks that it is there** and that the files it names exist.
