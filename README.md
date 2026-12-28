# ECE 469 — Operating Systems Engineering (Spring 2027, MWF section)

Static course site for the MWF 2:30–3:20 PM section of ECE 469 at Purdue.
No build step, no dependencies, no framework — plain HTML + one CSS file + 30 lines of JS.

**Live URL (once published):** https://cglosner.github.io/ece469/

## Layout

```
index.html              Syllabus: logistics, description, grading, all policies
schedule/index.html     Week-by-week lectures, readings, quizzes, exams, lab deadlines
labs/index.html         The five JOS labs, environment, submission and collaboration rules
materials/index.html    Textbook and reference links
assets/css/style.css    All styling. Purdue palette, light + dark, one breakpoint at 600px
assets/js/main.js       Dark-mode toggle (localStorage) and the footer year
assets/img/favicon.svg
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
| `index.html` — Logistics card | Classroom | `BHEE, Room TBA` |
| `index.html` — Logistics card | Piazza link | Points at `piazza.com/purdue/spring2027/ece469` — **confirm** whether your section shares the course Piazza or needs its own |
| `index.html` — Instructor section | TAs, office hours | "To be announced" |
| `schedule/index.html` | All dates | Assume a **Mon Jan 11, 2027** term start — verify against the [official Purdue academic calendar](https://www.purdue.edu/registrar/calendars/) |
| `labs/index.html` | Late policy | "To be announced" |
| `labs/index.html` | Lab handout links | All five say "TBA" |

Find them all with:

```sh
grep -rn 'TBA\|To be announced' --include='*.html' .
```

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
