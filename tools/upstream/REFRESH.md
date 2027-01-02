# Upstream handout sources

These are the Jekyll markdown sources for the shared lab handouts, fetched verbatim from the
course site's repository. They are kept here **only as the input to `tools/genlabpages.py`**,
which renders this section's own pages from them.

Committing them is deliberate: it makes regeneration reproducible, and it makes upstream drift
visible as a `git diff` instead of something you discover when a student asks why our Lab 1 and
the course's Lab 1 disagree.

## Refreshing

```sh
cd tools/upstream
for f in 00_assignment 01_assignment CheckYourC vscodedebugging; do
  curl -sSf -o "$f.md" \
    "https://raw.githubusercontent.com/purs3lab/ee469/spring2027/_assignments/$f.md"
done
git diff --stat .          # what changed upstream
cd ../.. && python3 tools/genlabpages.py
```

Last fetched: **2026-12-29**, from branch `spring2027`
(last upstream push 2026-12-21, commit `a1685045e`).

## Provenance

The labs are based on [MIT 6.828](https://pdos.csail.mit.edu/6.828/2014/index.html) and were
edited by [OSU CS 444/544](https://sibin.github.io/teaching/cs444-osu-operating-systems/spring_2022/lab.html) before being adapted for
Purdue ECE 469. Both are credited on every page this generates.

## Not mirrored

Three third-party PDFs the sources link from the course site are **not** copied into this repo.
They are other people's documents, and the canonical sources are better anyway:

| Upstream path | Rewritten to |
|---|---|
| `static_files/read/elf.pdf` | <https://refspecs.linuxfoundation.org/elf/elf.pdf> |
| `static_files/read/pcasm-book.pdf` | <https://pacman128.github.io/pcasm/> (Paul Carter's own site) |
| `static_files/read/pointers.pdf` | <https://pdos.csail.mit.edu/6.828/2018/readings/pointers.pdf> |

Figures and `pointers.c` **are** mirrored, under `labs/assets/`, because the handouts are
unusable without them.

## Dead reference links, repointed

The `EXACT` mapping in `tools/genlabpages.py` redirects retired and unreliable
references to working copies. Keep upstream Markdown unchanged. In particular,
the SeaBIOS link pins the commit containing `boot_disk` so subsequent edits
cannot shift the line number. Check the destination text as well as HTTP status
when refreshing these links.
