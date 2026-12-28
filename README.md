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
| `index.html` — Logistics card | Instructor email | `INSTRUCTOR@purdue.edu` (guessed — replace with the real one) |
| `index.html` — Logistics card | Classroom | `BHEE, Room TBA` |
| `index.html` — Logistics card | Piazza link | Points at `piazza.com/purdue/spring2027/ece469` — **confirm** whether your section shares the course Piazza or needs its own |
| `index.html` — Instructor section | TAs, office hours | "To be announced" |
| `schedule/index.html` | All dates | Assume a **Mon Jan 11, 2027** term start — verify against the [official Purdue academic calendar](https://www.purdue.edu/registrar/calendars/) |
| `labs/index.html` | Late policy | "To be announced" |
| `labs/index.html` | Lab handout links | All five say "TBA" |

Find them all with:

```sh
grep -rn 'TBA\|INSTRUCTOR@\|To be announced' --include='*.html' .
```

### Institutional boilerplate — replace with Purdue's official wording

The four statements near the bottom of `index.html` — **nondiscrimination, students with
disabilities, emergency preparation, and mental health** — are paraphrases. Purdue generally
requires its *official* wording verbatim in a syllabus, and the approved text changes from term
to term. Copy the current versions from the
[Provost's syllabus templates](https://www.purdue.edu/provost/teachinglearning/syllabus-templates.html)
and paste them in before publishing. There is an HTML comment marking the block.

The academic integrity and LLM policies are modelled on the other ECE 469 section's published
policy. Confirm they match what you actually intend to enforce — especially the LLM policy, since
you are the one who will have to apply it.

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
