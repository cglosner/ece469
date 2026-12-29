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
edited by [OSU CS 444/544](https://os2.unexploitable.systems/index.html) before being adapted for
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

Checked 2026-12-29. These are links in the handout prose, not ones we added:

| Upstream link | Status | Rewritten to |
|---|---|---|
| `www.delorie.com/.../brennan_att_inline_djgpp.html` | **no DNS** | Wayback snapshot |
| `philipstorr.id.au/pcbook/` (and `/book2/book2.htm`) | **no DNS** | Wayback snapshot |
| `www.logix.cz/michal/doc/i386/` | resolves, **404** | <https://pdos.csail.mit.edu/6.828/2018/readings/i386/toc.htm> |

Two more were unreachable from this machine but resolve in DNS and returned 200 earlier the
same day, so they are treated as flaky rather than dead and are left alone:
`www.cs.yale.edu/flint/cs421/papers/x86-asm/asm.html` and `os2.unexploitable.systems`.
