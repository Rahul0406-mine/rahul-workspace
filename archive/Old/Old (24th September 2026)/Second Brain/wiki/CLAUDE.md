## Second Brain — wiki schema

This folder is the LLM-owned half of the Second Brain (Karpathy LLM Wiki pattern, adapted from `Second Brain/raw/`, which is human-owned and never edited by Claude). Everything in `wiki/` — including dead ends, wrong guesses, and abandoned lines of thought — stays. This is not the shareable layer; see "Graduating to Published" below for what leaves here.

### Layers

- **`../raw/`** — immutable source material (research pulls, saved articles, study notes, prior IDENTITY/OPERATIONS work). Read, never edit.
- **`wiki/`** (this folder) — synthesized, cross-linked knowledge. Claude owns it: creates pages, updates them as understanding changes, maintains links.
- **`Automations Pal — Published`** (Notion, top-level page; name is a holdover from the dropped company, pending rename — see root `CLAUDE.md`) — the shareable output. Finished playbooks, published posts, reusable prompts, distilled learnings. Nothing lands there until it's genuinely done and Rahul has said so.

### Folder layout

- `index.md` — catalog of every page in this wiki, one line each, grouped by section. Updated on every ingest.
- `log.md` — append-only. One line per operation: `## [YYYY-MM-DD] ingest|query|lint | what happened`.
- `sources/` — one page per raw source (a YouTube video, blog post, PDF, image, saved article). Extraction + citation, not synthesis — see "Inbox workflow" below.
- `concepts/` — GTM engineering topic pages (both lanes: B2B cold-email/ops, and SaaS GTM), as they're studied. One page per concept. Synthesizes across multiple `sources/` pages.
- `companies/` — one page per Dream 100 target: research findings, contact status, outreach history.
- `content-pipeline/` — `ideas.md` (running list), `drafts/` (in-progress post drafts), tracking toward LinkedIn/X publication.

### Inbox workflow (mixed-media sources: YouTube, blogs, PDFs, images, websites)

Rahul dumps raw finds into `raw/inbox/` — actual files (PDFs, screenshots, saved articles) go straight in; URLs (YouTube, blog posts, websites) get a line in `raw/inbox/links.md`. Nothing needs pre-sorting — that's the point of an inbox.

On "process the inbox":
1. For each item, extract the content:
   - **Blog/website URL** → `WebFetch`.
   - **YouTube URL** → `yt-dlp --write-auto-sub --skip-download` for the transcript (installed on this machine; confirm with `command -v yt-dlp` if unsure). If no captions exist, ask Rahul for notes instead of guessing at content.
   - **PDF/image file** → `Read` directly.
2. Write one page to `wiki/sources/<type>--<kebab-slug>.md` (e.g. `youtube--maja-voje-100-gtm-tasks.md`, `pdf--clay-university-tam-sourcing.md`) — frontmatter (source URL/filename, type, date added, date processed) + extracted key points + citation. This page is extraction, not opinion — save synthesis for the concept page.
3. Create or update the relevant `concepts/` (or `companies/`/`content-pipeline/`) page(s) that this source feeds, linking back to the `sources/` page.
4. Move the processed file into `raw/inbox/processed/`; move the corresponding link line from `links.md` to `processed-links.md`.
5. Update `index.md` and append a line to `log.md`.

### Ingest workflow (material already in `raw/research/`, `raw/learning/`, etc.)

When new material lands in a categorized `raw/` subfolder directly (not via inbox):
1. Read it.
2. Write or update the relevant page(s) in `concepts/`, `companies/`, or `content-pipeline/`. One source can touch several pages — that's expected, not a sign of doing it wrong.
3. Update `index.md`.
4. Append one line to `log.md`.

### Query workflow

When asked a question, search `wiki/` first (it's small enough to read directly — no embeddings needed). Answer with citations back to the specific wiki page and, where relevant, the raw source. If the answer surfaces something new, file it back into the wiki as part of answering.

### Lint workflow

On request ("lint the wiki" / periodically): check for contradictions between pages, orphaned pages nothing links to, and claims that look stale against newer raw material. Report findings; don't auto-fix without confirming.

### Graduating to Published

A wiki page moves to Notion's "Automations Pal — Published" only when:
- It's finished, not a work-in-progress fragment.
- Rahul has confirmed it should be shared (never push to Published unilaterally).
- It gets rewritten clean for an outside reader — Published is not a copy-paste of the working wiki page, since the wiki page includes reasoning, dead ends, and internal shorthand that a reader doesn't need.

### Philosophy

Rahul curates raw sources, directs what to study, and decides what's worth sharing. Claude does the bookkeeping: organizing, cross-linking, keeping the wiki internally consistent, and flagging contradictions before they compound.
