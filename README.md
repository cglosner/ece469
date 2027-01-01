# ECE 469 — Operating Systems Engineering (Spring 2027, MWF section)

Static course site for the MWF 2:30–3:20 PM section of ECE 469, AMP 011, at Purdue University in Indianapolis.
No build step, no dependencies, no framework — plain HTML + one CSS file + a small JS file.

**Live URL (once published):** https://cglosner.github.io/ece469/

## Layout

```
index.html              Syllabus: logistics, description, grading, all policies
schedule/index.html     Week-by-week lectures, readings, quizzes, exams, lab deadlines
labs/index.html         The five JOS labs, environment, submission and collaboration rules
materials/index.html    Textbook and reference links
assets/css/style.css    All styling. Purdue palette, light + dark, responsive layouts
assets/js/main.js       Dark-mode toggle (localStorage), section navigation and the footer year
assets/fonts/           Inter variable font (Latin) and its OFL license
assets/img/             Favicon and processor illustration
.nojekyll               Tells GitHub Pages to serve files as-is, no Jekyll processing
```

To preview locally:

```sh
python3 -m http.server 8000 --directory .
# then open http://localhost:8000/
```

## ⚠️ Before you send this to students

### Placeholders that must be filled in

| Where | What | Current value |
|---|---|---|
| `index.html` — Instructor section | TAs, office hours | "To be announced" — still correct; upstream emptied its TA list too and has not refilled it |
| `labs/lab2–5/` | Handouts, dates, exercise counts | Provisional. The course has not published these yet. |
| `materials/index.html` | Slides and handouts | Deliberately empty. Nothing is published yet, upstream included. |

### Resolved — do not re-open these

| Item | Status |
|---|---|
| Classroom | **AMP 011, Purdue University in Indianapolis**, given by the instructor of record 2026-12-28. Read the caveat in the next section before trusting it. |
| Piazza link | **Confirmed correct and confirmed to exist.** See "The Piazza link" below. |
| Term dates | **Verified, and verified as governing Indianapolis.** See "The academic calendar" below. |

Find them all with:

```sh
grep -rn 'TBA\|To be announced' --include='*.html' .
```

### The campus — Purdue University in Indianapolis

This section meets in Indianapolis, not West Lafayette. Purdue's Brand Studio editorial style governs
how to write it:

- **First reference:** "Purdue University in Indianapolis"
- **After that:** "Purdue Indianapolis"
- **Never** "Purdue Indy" (explicitly barred from formal communications), never "IUPUI", never a
  hyphenated "Purdue University-Indianapolis"
- Use the word **campus**, never "location"

What did *not* need to change: ECE degrees in Indianapolis are taught by the **Elmore Family School of
Electrical and Computer Engineering**, the same school named in the header and footer, so that branding
is correct on both campuses.

### ⚠️ The classroom — verify "AMP 011" against the official room assignment

The room came from the instructor of record and is published as given. But it does not survive an
independent check, and whoever maintains this page should know why before a student walks to the wrong
building.

On Purdue's **own** Indianapolis campus map (`indycampusmap.pdf`, artwork dated 2024-08-06), the
building index reads:

> AMP — the AMP at 16 Tech — A4

That is a **food hall, marketplace and event venue** at 1220 Waterway Blvd, in the 16 Tech Innovation
District, northwest of the Michigan St. academic core — not an instructional building. AMP appears in
**none** of these four inventories:

| Inventory | What it returns for Indianapolis |
|---|---|
| Registrar classroom database | `LD 010`, `LE 100`, `LE 101`, `LE 102` — and nothing else |
| Purdue reservable Indianapolis spaces | ET, SL, STT, SCPI codes; no AMP |
| IU statewide building list | no AMP record, no 16 Tech record |
| IU Indianapolis Campus Facility Services | 52 two-letter codes; no AMP |

Purdue also publishes **no Building Emergency Plan for AMP** — `/operations/emergency-preparedness/amp/`
404s, while `/scpi/`, `/etpi/` and `/slpi/` all return 200. So the site cannot state an evacuation
assembly point or severe-weather shelter for this room.

**None of that is proof the room is wrong.** Those inventories are demonstrably incomplete for
Indianapolis: the Registrar database publishes only rooms that have seating charts (four, campus-wide),
and Purdue's brand-new Academic Success Building is missing from all four as well. The campus map is
roughly 2.5 years old relative to a Spring 2027 assignment. The engineering instructional buildings are
**ET, SL, LD and EL**, if the code turns out to have been a slip.

Read the building and room straight off the official assignment in the Schedule of Classes and confirm.

### The Piazza link — confirmed, shared with the other section

`https://piazza.com/purdue/spring2027/ece469` is **byte-identical** to the href published by the other
section at <https://purs3lab.github.io/ee469/>, so linking it joins that Piazza rather than creating a
parallel one. Deliberate: one Piazza for the whole course.

It is also confirmed to **actually exist**, which an HTTP 200 does *not* establish (Piazza returns 200
for fabricated class slugs). Piazza's own embedded school directory on any `purdue` page carries the
record:

```json
{"cn": "ECE 469", "n": "ECE 469: Operating Systems Engineering",
 "terms": {"Spring 2027": {"short_number": "ece469", "id": "mxv6c7n549n3f4",
                           "prof": "Aravind Machiry", "cnt": 4, "auto_join": "no-profs"}}}
```

Four members — a freshly created staff shell, not yet opened to students. The internal class ID for
Spring 2027 is `mxv6c7n549n3f4`.

Two notes. Purdue-in-Indianapolis classes live on the **`purdue`** Piazza school, not `iupui` (the
`purdue` directory contains Indianapolis-labelled entries such as `ECE 27000 - INDY`), so this URL is
right for an Indianapolis section. And the other section's site still carries a **stale** second Piazza
link, `piazza.com/class/mk8ep5tv6w3ec/post/6`, which is the Spring 2026 network — do not copy it.

### The academic calendar — verified, and it governs Indianapolis

Purdue publishes **one** academic calendar for all campuses. Verbatim from the registrar:

> This academic calendar is the official guide for West Lafayette, Indianapolis and Purdue Polytechnic
> Statewide locations

So the move to Indianapolis costs the schedule **nothing**. All five dates were confirmed against the
2026-27 calendar (published Feb. 9, 2026 — current, neither archived nor projected):

| | |
|---|---|
| Spring term classes begin | Mon Jan 11, 2027 |
| Martin Luther King Jr. Day — *university closed* | Mon Jan 18 |
| Spring break | Mar 15–20 |
| Spring term classes end | Sat May 1 |
| Final exams | May 3–8 |

MLK Day is the only no-class day besides spring break; there is no spring reading day. Independently
corroborated for this campus by a Purdue Operations post of 2026-12-07: *"the spring 2027 semester
beginning Monday, Jan. 11."*

**A hazard worth a sentence on the schedule page:** a student taking both IU and Purdue courses on the
shared Indianapolis campus faces two different calendars. IU Indianapolis's Spring 2027 break runs
Sun Mar 14 – Sat Mar 20 and its finals run Apr 30 – May 7, against Purdue's Mar 15–20 and May 3–8.
The same three MWF meetings are lost either way, so the schedule grid is unaffected — but finals week
is not the place to discover the difference.

### Worth adopting from the other section

Published on <https://purs3lab.github.io/ee469/>, currently "To be announced" here:

- **Lab late policy:** 2 free late days, each extending a deadline 24 hours; after both are used, 10%
  per additional late day.
- That section's TAs are also unassigned for Spring 2027, so there is nothing to copy there yet.
- Its meeting pattern for comparison: TTh 9:00–10:15 AM, BHEE 129, West Lafayette.

### Synced from the course site, 2026-12-29

The other section (<https://purs3lab.github.io/ee469/>, TTh, West Lafayette) is the same course: one
Piazza, one Brightspace, one set of labs. Its site is the authority for anything course-wide. Three
commits landed there after the Spring 2027 rollover and changed real things:

| Commit | Date | What |
|---|---|---|
| `fd345c537` | 2026-12-20 | Labs became individual; grading breakdown rewritten; **extra credit removed course-wide** |
| `2c9e5b8e8` | 2026-12-21 | Added Lab 0, Lab 1, the VS Code guide and the C self-check |
| `a1685045e` | 2026-12-21 | Added the midterm |

What that forced here:

- **Lab 1 has 13 required exercises, not 12.** Twelve are numbered; the thirteenth is *Exercise: Colored
  Console*, unnumbered, between Exercise 8 and Exercise 9. It was a 1%-credit challenge in Spring 2026 and
  was converted into a required exercise.
- **There is no extra credit in Spring 2027.** Every "Extra credit: N challenges" line is gone from the lab
  pages and the syllabus section now says so outright. Do not restore that wording from an old handout.
- **Labs are strictly individual.** Upstream changed this deliberately on 2026-12-20, from a 2026 rule that
  allowed pairs with Brightspace group enrolment.
- **The late policy is published**, so it is no longer TBA. Copied with two fixes: their literal
  `[Office of the Dean of Students](...)` markdown-rendering bug, and "will be ignore".
- **Two deliverables we were missing** now appear with their own deadlines: the background self-check
  (due Wed Jan 13) and the VS Code debugging setup (due Tue Jan 19).

**Grading weights were confirmed, not changed.** Upstream's Spring 2027 breakdown is Lab 1 2%, Lab 2 5.5%,
Lab 3 10%, Lab 4 18%, Lab 5 14.5%, labs 50%, quizzes 5%, midterm 22.5%, final 22.5% — exactly what this
site already published. The archive's `ABET/Syllabus.pdf` figures were the stale ones. See "Percentages"
below; that warning stands and is now independently corroborated.

### What is real upstream and what is not

Only **Lab 0 and Lab 1** exist for Spring 2027. The `spring2027` branch's `_assignments/` holds just
`00_assignment.md`, `01_assignment.md`, `CheckYourC.md` and `vscodedebugging.md`, and
[EE469/jos](https://github.com/EE469/jos) has a single `lab1` branch — so labs 2–5 have no handout, no
deadline and no starter code. `spring2026` had all six, so this is genuinely not-yet-published rather than
merely unlinked.

Everything provisional is marked on the site with a `*` carrying a tooltip, and each of `labs/lab2/` through
`labs/lab5/` opens with a "Not released yet" callout. **Dates for labs 2–5 are ours**, carried over from the
previous term's shape. Flip `due_confirmed` in `tools/gensched.py` as each one lands.

Exercise counts for labs 2–5 (5 / 10 / 15 / 10) are Spring 2026 figures and are labelled as such on each
page. Lab 1's count already moved 12 → 13 between terms, so treat the rest as likely to shift.

### Our own handout pages, generated from the shared sources

The handouts are this section's own pages, not links out. They are **generated**, not pasted:

```
tools/upstream/*.md      verbatim upstream sources (see tools/upstream/REFRESH.md)
tools/mdconv.py          CommonMark-subset converter, scoped to what these sources use
tools/genlabpages.py     renders labs/lab0, check-your-c, vscode-debugging, lab1
```

Regenerate with `python3 tools/genlabpages.py` from the repo root. Refresh the sources first, and
`git diff tools/upstream/` shows exactly what upstream changed — which is how drift stays visible
instead of surfacing when a student says our Lab 1 and the course's disagree.

The generator **fails rather than publishes** on: an upstream URL with no rewrite rule, a dead in-page
anchor, a control byte left by the tokenizer, or an erratum that no longer applies.

What it changes from upstream, deliberately:

- **Exercises become semantic callouts.** Upstream marks them `<span style="color:blue">`, a hard-coded
  blue that neither matches this palette nor survives dark mode. Ours are `.exercise` blocks with
  deep-linkable ids (`#exercise-1` … and `#exercise-colored-console`). The generator **counts** them,
  which is where the 13 figure comes from rather than from anyone reading the page.
- **Figures are mirrored** to `labs/assets/`, so the pages do not hot-link another site's images.
- **Three third-party PDFs are not mirrored** — they are other people's documents and the canonical
  sources are better. See `tools/upstream/REFRESH.md`.
- **Four dead reference links are repointed.** `delorie.com` and `philipstorr.id.au` no longer resolve
  at all; `logix.cz` 404s. Repointed to a live canonical copy or a Wayback snapshot.
- **One upstream typo is fixed** via a tracked errata entry, so the cached source stays byte-exact.

Attribution to MIT 6.828 and OSU CS 444/544 is on every generated page, along with a line stating the
course site governs if the two ever disagree.

### The midterm — a common exam, Tue Mar 9

**Settled 2026-12-29 by the instructor of record:** the midterm is a **common exam across both sections**,
on **Tuesday, March 9, 2027 at 9:00 AM**, matching the date the course site publishes.

Tuesday is not an MWF day, so this is not a class session for this section — which is why it is stated
twice on the site, in the syllabus next to the make-up policy and again on the schedule, and why the
schedule row says so explicitly.

Moving it from the old Fri Mar 12 guess cascaded further than a date swap:

| | Before | After |
|---|---|---|
| Midterm | Fri Mar 12, a class session | **Tue Mar 9, off-grid** |
| Midterm review | Wed Mar 10 — *after* the exam | **Mon Mar 8**, the session immediately before it |
| Fri Mar 12 | the exam | back to being a **lecture** |
| Lecture sessions | 41 | **42** |
| Midterm covers through | Lecture 15 | **Lecture 14 — Multithreading and Synchronization** |

The 44-class-session total is unchanged, but its composition is not: it is now 42 lecture sessions plus two
reviews, where it used to be 41 plus two reviews plus the exam.

`tools/gensched.py` asserts both of the things that broke here, so neither can come back silently:

```python
assert MIDTERM.weekday() not in (0,2,4), 'midterm is on the MWF grid; simplify this'
assert MIDREV < MIDTERM, 'the midterm review must come before the midterm'
```

**Still unknown: the exam room, and whether 9:00 AM is confirmed for both sections.** 9:00 AM is the other
section's regular TTh slot, so it is possible that time is theirs rather than a genuinely common one. Nothing
published states a room. Upstream publishes **no final exam date** at all, despite the final being 22.5%; the
Registrar sets it within May 3–8.

### Institutional statements — now Purdue's official wording

The five institutional statements in `index.html` — **academic integrity, nondiscrimination,
accessibility and accommodations, emergency preparedness, and mental health / basic needs** — are
no longer paraphrases. Each was retrieved from its authoritative Purdue source on **2026-12-28**
and byte-compared against the live page or document. Every section carries an HTML comment naming
its source URL, its retrieval date, and any change made to it.

| Statement | Source |
|---|---|
| Academic Integrity | [Simple Syllabus template tips & examples](https://www.purdue.edu/innovativelearning/purdue-simple-syllabus-template-tips-examples/), Office of Innovative Learning |
| Honor Pledge | [OSRR](https://www.purdue.edu/odos/osrr/honor-pledge/index.php) |
| Nondiscrimination | [Nondiscrimination Policy Statement](https://www.purdue.edu/home/ea_eou_statement/) |
| Accessibility and Accommodations | [DRC syllabus statement](https://www.purdue.edu/drc/Instructors/syllabus-statement.php) |
| Emergency Preparedness | [Required Components for a Purdue Syllabus](https://www.purdue.edu/innovativelearning/tools-resources/syllabus-guidelines/), Spring 2023 revision |
| Mental health / basic needs | University Senate 2020 and 2017 (ed. 2024), via the [ICaP boilerplate library](https://www.cla.purdue.edu/academic/english/icap/docs_images/boilerplate-library-fall2025-0813.docx), Fall 2025 |

**Two deliberate departures from the published text,** both to avoid sending students somewhere
broken. Each is marked in an HTML comment at the point of use:

1. Purdue's academic-integrity sample language still prints the reporting number `765-494-8778`,
   which no current Purdue page publishes. OSRR's own page publishes **765-494-1250**, so that is
   used instead.
2. The Basic Needs statement as published points at
   `purdue.edu/caps/students/resources/self-help/basic-needs.php`, now a **404**. The program's
   live home, <https://www.purdue.edu/studentsuccess/basicneeds/>, is used instead.

**Still to do before the term starts.** Purdue requires the *sections*, not the wording — its
guidance says institutional text "may be published as is, edited, or added to." But since Fall
2026, **Simple Syllabus in Brightspace is mandatory** for every instructor-of-record at West
Lafayette (Indiana's public-syllabus law), and it *pre-populates* these components and refreshes
them each semester. That pre-populated text is behind Brightspace authentication and is not public,
so it could not be diffed here — and the Basic Needs wording there is known to differ. **Open the
Spring 2027 Simple Syllabus template in Brightspace and compare it against these sections.**

The academic integrity rules *below* the quoted statement — exam conduct, the discuss-in-general-terms
rule, the two-strike penalty, and the `//LLMPROMPT:` disclosure requirement — are course policy, not
Purdue boilerplate, and are modelled on the other ECE 469 section's published policy. Confirm they
match what you actually intend to enforce, especially the LLM policy, since you are the one who will
have to apply it.

## The uploaded course archive — do NOT publish it

`ECE469-OSE-*.zip` (746 MB) holds the real course material. It is **gitignored** and must stay that way.
It was extracted to `/home/gl055/ece469-source/` (outside this repo) and audited file by file. It is an
**ABET accreditation packet**, and those retain samples of graded student work as evidence.

### Never publish — 51 files

| Files | Why |
|---|---|
| `ABET/Quizzes/{good,average,bad}quizNattempt.pdf` (30) | Graded quiz attempts. **Each student's full name is in the PDF `/Title` metadata** — it shows in the browser tab and in search-engine snippets, so redacting the visible page is not enough. |
| `ABET/Midterm/{Good,Average,Bad}MidtermAttempt.pdf` (3) | Graded midterms, named students. |
| `ABET/Final/{Good,Average,Bad}FinalAttempt.pdf` (3) | Graded finals, named students. |
| `ABET/ECE469_Labs/{good,average,poor}-labN-handin.tar.gz` (15) | Student submissions. `poor-lab5-handin.tar.gz` has a personal POSIX username on every member. Also a complete working solution to all five labs. |
| `ABET/Quizzes/quiz1–10.pdf` (10) | Live quiz instruments, still carrying the Brightspace org-unit/quiz IDs. Reused semester to semester. |
| `ABET/Midterm/Midterm.pdf`, `ABET/Final/Final.pdf` (2) | **Answer keys embedded** — printed from an instructor preview with grading feedback on. |
| `ABET/{Midterm,Final} Exam.docx` (2) | Exam question banks. |
| `MidtermPractice/Midterm Notes.docx` (1) | Instructor exam-blueprint notes. |

The first 51 are student education records — publishing them is a FERPA problem, not untidiness.

### Needs a decision before any of it is published

- **`OSU_Lecturers/` (84 files) is not our material.** It is Oregon State CS444/544, authored by a named
  external faculty member whose `oregonstate.edu` address is embedded in `W1L1.pptx`. Teaching from a
  colleague's slides is normal; rehosting 84 of their files on a search-indexed site is redistribution.
  Needs written permission. (~24 are `-bak` duplicates that should not be published regardless.)
- **`Lectures/Videos/*.mp4`** — two full class recordings **with live audio** from a 240-student section.
  If any student is audible the recording is itself an education record. Nobody has reviewed the audio.
- **Practice exams with worked solutions** — `FinalPractice/*-sol.docx`, `MidtermPractice/jos{1,2}.pdf`.
  Were they ever handed out, and do any questions still appear on the current exams?
- `Lectures/Auxillary/*` — three decks of unknown origin, one created by "setupguy".

### Safe to publish, if you want to

`Lectures/*.pptx` (30, the as-taught set), `New ECE469 Slides/*.pptx` (25), `ABET/ECE469_Labs/lab1–5.pdf`,
`ABET/{Syllabus,CourseOutline}.pdf`, the `memorylayout` demo, `MidtermPractice/mid[1-3]_share.docx`, and
the Lab Etiquette document. **Publish the lab handouts, not their directory** — the 15 student hand-ins
sit beside them.

### Note on the slide sets — the schedule follows `New ECE469 Slides/`

The schedule page is built from **`New ECE469 Slides/`** (23 numbered lectures, created 2026-12-09 to
2026-12-26). That set reorders the course relative to the as-taught `Lectures/` folder: Demand Paging moves
*before* the midterm, and a new *Containers and Docker* lecture takes the end-of-term slot where *OS Designs*
used to sit.

**Two lectures in the old set have no counterpart in the new one** and are therefore not on the schedule:

| Dropped | Was | Note |
|---|---|---|
| *Importance of Secure Code* | mid-term, after More System Calls | No replacement in the new set. Decide whether to port it from `Lectures/` or drop it. |
| *OS Designs* | end of term | Effectively superseded by *Containers and Docker*. |

*Midterm Review* and *Final Exam Review* are scheduled as sessions but **have no deck in the new set** —
they exist only in `Lectures/`. Either port those two or build them fresh.

#### How the session allocation was derived

Sessions are apportioned by **slide count** (1,576 slides over 41 lecture sessions ≈ 38 slides/session),
using largest-remainder apportionment over two separate pools — before and after the midterm — so that
**no lecture is split across the exam**. Regenerate with
`tools/gensched.py`.
Change `LECTURES` or the lab/quiz dates there and re-run rather than hand-editing 48 table rows.

### Percentages

The grading weights on the site are **this semester's**, which differ from the Spring 2025 syllabus in the
archive (that one has labs at 70%, exams at 12.5% each). Do not "correct" the site from `ABET/Syllabus.pdf`.

## Publishing to GitHub Pages

```sh
# 1. Create an empty public repo named `ece469` under the cglosner account (web UI or `gh repo create`)
# 2. Then:
git remote add origin git@github.com:cglosner/ece469.git
git branch -M main
git push -u origin main
# 3. Settings → Pages → Source: "Deploy from a branch" → main / (root) → Save
```

The site is live at `https://cglosner.github.io/ece469/` about a minute later.

## License / reuse

Course content and policies are Connor Glosner's. The structure follows the other ECE 469
section's public site; the design and all prose here are original.
