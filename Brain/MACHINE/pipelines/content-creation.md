---
type: pipeline-map
project: content-creation
generated: true
---
# content-creation pipelines

Generated from `.claude/pipelines/content-creation/*.yaml` by `.machine/scripts/pipeline-map.py`. Edit the YAML, not this file.

Run order: discover > research > plan-content > draft > review

## discover

**Purpose:** Turn what Rahul did or read into post angles, so every post traces to real work or a real source.

**Trigger:** Rahul gives a link or names something he did and asks for post ideas, or asks what he could post about.

**Upstream:** none

**Reads (inputs):**
- `the chat` (required, from Rahul): Rahul's links or the work he names
- `Work/content-creation/proof-of-work.md` (optional, from Rahul): Proof of work list
- `Work/content-creation/angles.md` (required, from study skill and discover): Angles file

**Skills:**
- study

**Tools:**
- none

**Templates:**
- none

**Steps:**
1. **Collect the candidates** (main session)
   - does: List each link Rahul gave and each piece of work he named. For work, find its record (a chat folder under .machine/chats/ or a built file) and note the path. Work with no record is asked about, never guessed.
   - reads: `the chat`, `Work/content-creation/proof-of-work.md`
   - writes: nothing
   - check: Every candidate has a link or a record path.
2. **Check for repeats** (main session)
   - does: Drop any candidate that already has an angle or a shipped post on the same point, and say which ones were dropped.
   - reads: `Work/content-creation/angles.md`, `Work/content-creation/shipped/`
   - writes: nothing
   - check: No remaining candidate repeats an angle in angles.md or a shipped post.
3. **Write the angles** (main session)
   - does: For a link, hand it to the research pipeline, where the study skill writes the angles. For a piece of work, append one angle block to angles.md with the record path as its source, a format guess and status idea.
   - reads: `the remaining candidates`
   - writes: `Work/content-creation/angles.md`
   - check: Each new angle in angles.md has one sentence, a source (study note or record path), a format and status idea.

**Output:** [{"path": "Work/content-creation/angles.md", "format": "markdown", "versioned": false}]

**Approval:** none; Rahul picks an angle later in plan-content.

**Done when:** Every candidate is either an angle in angles.md, handed to research, or dropped with a reason.

## research

**Purpose:** Study one source in depth so a post's facts come from a note, never from memory.

**Trigger:** discover hands over a link, or Rahul says "study this" with a source.

**Upstream:** discover

**Reads (inputs):**
- `the chat` (required, from Rahul): Source
- `Work/content-creation/angles.md` (required, from study skill and discover): Angles file

**Skills:**
- study

**Tools:**
- none

**Templates:**
- none

**Steps:**
1. **Run the study skill** (main session)
   - does: Run the study skill on the source. It checks for an existing note, writes or updates the study note, appends three angles to angles.md and updates the brain index and log.
   - reads: `the source`
   - writes: `Brain/MACHINE/knowledge/study/<type>--<slug>.md`, `Work/content-creation/angles.md`, `Brain/MACHINE/knowledge/index.md`, `Brain/MACHINE/knowledge/log.md`
   - check: The study note exists with its source and studied date, and three new angles link to it.
2. **Report what is unverified** (main session)
   - does: Tell Rahul the note path, the three angles and anything in the note that could not be checked against the source.
   - reads: `Brain/MACHINE/knowledge/study/<type>--<slug>.md`
   - writes: nothing
   - check: The report names the note path and lists unverified points, or says there are none.

**Output:** [{"path": "Brain/MACHINE/knowledge/study/<type>--<slug>.md", "format": "markdown", "versioned": false}, {"path": "Work/content-creation/angles.md", "format": "markdown", "versioned": false}]

**Approval:** none

**Done when:** The study note exists and its three angles are in angles.md with status idea.

## plan-content

**Purpose:** Fix what one post says, to whom and on which platform before any drafting starts.

**Trigger:** Rahul picks an angle from angles.md, or names one in the chat.

**Upstream:** discover, research

**Reads (inputs):**
- `Work/content-creation/angles.md` (required, from study skill and discover): Angles file
- `Brain/MACHINE/knowledge/study/<type>--<slug>.md or a record path named in the angle` (required, from research or Rahul's work): Angle source
- `Work/content-creation/voice-and-audience.md` (optional, from Rahul): Voice and audience

**Skills:**
- none

**Tools:**
- none

**Templates:**
- .claude/templates/content-brief.template.md

**Steps:**
1. **Read the angle and its source** (main session)
   - does: Read the chosen angle and its source. An angle with no source stops here and Rahul is asked for one.
   - reads: `Work/content-creation/angles.md`, `the angle's study note or record`
   - writes: nothing
   - check: The angle has a source that exists on disk.
2. **Read the voice file** (main session)
   - does: Read Rahul's voice and audience. If the file still holds headings only, say so and use the voice references the draft-post skill loads instead.
   - reads: `Work/content-creation/voice-and-audience.md`
   - writes: nothing
   - check: The brief says which voice source it used.
3. **Write the brief** (main session)
   - does: Fill every heading of the content brief template. The receipt heading holds a question for Rahul, never words written for him. Add the brief path under the angle in angles.md; its status stays as it is.
   - reads: `.claude/templates/content-brief.template.md`
   - writes: `Work/content-creation/drafts/<date>-<slug>-brief.md`, `Work/content-creation/angles.md`
   - check: Every template heading is filled, each fact points to the source, and the receipt is a question.
4. **Rahul picks the platforms** (Rahul)
   - does: Rahul confirms the point of the post and picks LinkedIn, X or both.
   - reads: `Work/content-creation/drafts/<date>-<slug>-brief.md`
   - writes: nothing
   - check: Rahul's choice of platforms is in the chat and copied into the brief.

**Output:** [{"path": "Work/content-creation/drafts/<date>-<slug>-brief.md", "format": "markdown", "versioned": false}]

**Approval:** Rahul confirms the brief and picks the platforms.

**Done when:** The brief is filled and Rahul has picked the platforms.

## draft

**Purpose:** Draft the LinkedIn and X versions of one post with Rahul's own sentences as the base.

**Trigger:** plan-content ends with a brief Rahul confirmed, or Rahul says "draft this angle".

**Upstream:** plan-content

**Reads (inputs):**
- `Work/content-creation/drafts/<date>-<slug>-brief.md` (required, from plan-content): Brief
- `Brain/MACHINE/knowledge/study/<type>--<slug>.md or a record path named in the angle` (required, from research or Rahul's work): Angle source
- `the chat` (required, from Rahul): Rahul's rough draft

**Skills:**
- draft-post

**Tools:**
- none

**Templates:**
- .claude/templates/linkedin-post.template.md
- .claude/templates/x-post.template.md

**Steps:**
1. **Write the spine** (main session)
   - does: Run pass 1 of draft-post. Write the spine of facts from the source plus prompts for Rahul's receipt, bullets only. Set the angle's status in angles.md to drafting.
   - reads: `Work/content-creation/drafts/<date>-<slug>-brief.md`, `the angle's study note or record`
   - writes: `Work/content-creation/drafts/<date>-<slug>.md`, `Work/content-creation/angles.md`
   - check: The spine file has status awaiting-rough-draft, every bullet names where in the source it came from, and the angle shows drafting.
2. **Rahul writes the rough draft** (Rahul)
   - does: Rahul writes or dictates a rough draft from the spine in his own words.
   - reads: `Work/content-creation/drafts/<date>-<slug>.md`
   - writes: nothing
   - check: The rough draft is in the chat in Rahul's words.
3. **Save the rough draft** (main session)
   - does: Copy Rahul's rough draft word for word under a Rough draft heading at the end of the spine file, so a review in any chat can compare against it.
   - reads: `the rough draft in the chat`
   - writes: `Work/content-creation/drafts/<date>-<slug>.md`
   - check: The Rough draft section of the spine file matches Rahul's message word for word.
4. **Interleave and save each platform** (main session)
   - does: Run pass 2 of draft-post. Keep every sentence of Rahul's as written, add Claude sentences only between his, label each sentence, and save one file per platform Rahul picked from its template. Set the angle's status to drafted.
   - reads: `Work/content-creation/drafts/<date>-<slug>.md`, `Work/content-creation/drafts/<date>-<slug>-brief.md`, `.claude/templates/linkedin-post.template.md`, `.claude/templates/x-post.template.md`
   - writes: `Work/content-creation/drafts/<date>-<slug>-linkedin.md`, `Work/content-creation/drafts/<date>-<slug>-x.md`, `Work/content-creation/angles.md`
   - check: Each platform file follows its template, every sentence is labelled, no two Claude sentences sit next to each other and Claude's share is under about 40 percent.

**Output:** [{"path": "Work/content-creation/drafts/<date>-<slug>.md", "format": "markdown", "versioned": false}, {"path": "Work/content-creation/drafts/<date>-<slug>-linkedin.md", "format": "markdown", "versioned": true}, {"path": "Work/content-creation/drafts/<date>-<slug>-x.md", "format": "markdown", "versioned": true}]

**Approval:** Rahul writes the rough draft before any Claude sentence is added.

**Done when:** A labelled draft exists for each platform Rahul picked and the angle shows drafted.

## review

**Purpose:** Check each platform draft for true facts, kept sentences and platform fit, so Rahul signs off on something he can stand behind.

**Trigger:** draft ends with platform drafts saved, or Rahul asks for a review of a draft.

**Upstream:** draft

**Reads (inputs):**
- `Work/content-creation/drafts/<date>-<slug>-linkedin.md or Work/content-creation/drafts/<date>-<slug>-x.md` (required, from draft): Platform drafts
- `Work/content-creation/drafts/<date>-<slug>.md` (required, from draft): Spine file with Rahul's rough draft
- `Brain/MACHINE/knowledge/study/<type>--<slug>.md or a record path named in the angle` (required, from research or Rahul's work): Angle source
- `.claude/docs/human-truth.md` (required, from Rahul): Evidence tiers

**Skills:**
- none

**Tools:**
- none

**Templates:**
- none

**Steps:**
1. **Check facts and claims** (main session)
   - does: Trace every fact, number and outcome to the source. Any claim about a person carries an evidence tier. A claim with no source is marked for removal.
   - reads: `the platform drafts`, `the angle's study note or record`, `.claude/docs/human-truth.md`
   - writes: nothing
   - check: Every fact in the draft points to a line in the source, or is listed as a finding.
2. **Check Rahul's sentences and the rules** (main session)
   - does: Check that every sentence labelled Rahul's matches the Rough draft section of the spine file word for word, that no two Claude sentences sit next to each other, that Claude's share is under about 40 percent, and that there are no em dashes and no clients or results that do not exist.
   - reads: `the platform drafts`, `Work/content-creation/drafts/<date>-<slug>.md`
   - writes: nothing
   - check: Each of these points is listed as passed or as a finding.
3. **Write the review section** (main session)
   - does: Write the findings into the Review section at the end of each platform draft, each with the line it concerns and a suggested fix, and set its status to reviewed. Fix nothing in the post itself without Rahul's word.
   - reads: `the findings`
   - writes: `Work/content-creation/drafts/<date>-<slug>-linkedin.md`, `Work/content-creation/drafts/<date>-<slug>-x.md`
   - check: Each platform draft has a filled Review section, status reviewed, and its post text is unchanged.
4. **Rahul signs off** (Rahul)
   - does: Rahul reads the findings, asks for fixes or runs de-slop, anti-ai or humanizer by name, then signs off. Claude then sets the draft status to approved. Rahul posts. After posting, draft-post step 11 moves each posted file to Work/content-creation/shipped/.
   - reads: `the platform drafts`
   - writes: `Work/content-creation/drafts/<date>-<slug>-linkedin.md`, `Work/content-creation/drafts/<date>-<slug>-x.md`
   - check: Rahul's sign-off is in the chat and the signed-off draft shows status approved.

**Output:** [{"path": "Work/content-creation/drafts/<date>-<slug>-linkedin.md", "format": "markdown", "versioned": true}, {"path": "Work/content-creation/drafts/<date>-<slug>-x.md", "format": "markdown", "versioned": true}]

**Approval:** Rahul signs off on each draft and posts it himself; Claude never posts.

**Done when:** Each platform draft has a Review section and Rahul has signed off.
