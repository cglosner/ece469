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
