# -*- coding: utf-8 -*-
"""Render this section's own lab handout pages from the shared upstream sources.

Reads tools/upstream/*.md (see tools/upstream/REFRESH.md), converts with mdconv,
rewrites every upstream URL to point at our own assets or at a canonical third-party
source, and wraps the result in this site's chrome.

Run from the repository root:  python3 tools/genlabpages.py
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mdconv import split_front_matter, convert            # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'tools', 'upstream')

# Pages we render, in site order. 'out' is relative to labs/.
PAGES = [
    dict(src='00_assignment.md', out='lab0', nav='Lab 0', title='Lab 0 &mdash; Setup',
         tab='Lab 0 - Setup', weight='ungraded', due='Tue Jan 12, 11:59 PM',
         blurb='Get the JOS tree, the 32-bit toolchain and QEMU building and running.'),
    dict(src='CheckYourC.md', out='check-your-c', nav='C self-check',
         title='Background Self-Check', tab='Background Self-Check', weight='ungraded',
         due='Wed Jan 13, 11:59 PM',
         blurb='A short diagnostic on the C you are assumed to already have.'),
    dict(src='vscodedebugging.md', out='vscode-debugging', nav='Debugging setup',
         title='VS Code Debugging Setup', tab='VS Code Debugging Setup', weight='ungraded',
         due='Tue Jan 19, 11:59 PM',
         blurb='Attach a debugger to the kernel running under QEMU.'),
    dict(src='01_assignment.md', out='lab1', nav='Lab 1', title='Lab 1 &mdash; Booting a PC',
         tab='Lab 1 - Booting a PC', weight='2%', due='Fri Jan 22, 11:59 PM',
         blurb='x86 assembly, the QEMU emulator, and the PC boot process.'),
]

# Upstream URL -> ours. Exact matches first, then prefix rules.
EXACT = {
    '/ee469/materials/': '../../materials/',
    '/ee469/assignments/00_assignment': '../lab0/',
    '/ee469/assignments/01_assignment': '../lab1/',
    '/ee469/assignments/CheckYourC': '../check-your-c/',
    '/ee469/assignments/vscodedebugging': '../vscode-debugging/',
    '../assignments/00_assignment': '../lab0/',
    '../assignments/01_assignment': '../lab1/',
    '../assignments/vscodedebugging': '../vscode-debugging/',
    # Third-party PDFs we deliberately do not mirror - canonical sources instead.
    '/ee469/static_files/read/elf.pdf': 'https://refspecs.linuxfoundation.org/elf/elf.pdf',
    '/ee469/static_files/read/pcasm-book.pdf': 'https://pacman128.github.io/pcasm/',
    '/ee469/static_files/read/pointers.pdf': 'https://pdos.csail.mit.edu/6.828/2018/readings/pointers.pdf',

    # Redirect stale references without modifying the upstream handouts.
    'http://wiki.qemu.org/download/qemu-doc.html#pcsys_005fmonitor':
        'https://www.qemu.org/docs/master/system/monitor.html',
    'https://www.cs.yale.edu/flint/cs421/papers/x86-asm/asm.html':
        'https://sourceware.org/binutils/docs/as/i386_002dVariations.html',
    'https://www.amd.com/system/files/TechDocs/24592.pdf':
        'https://kib.kiev.ua/x86docs/AMD/AMD64/24592_APM_v1-r3.25.pdf',
    'https://github.com/coreboot/seabios/blob/master/src/boot.c#L628':
        'https://github.com/coreboot/seabios/blob/28aa46349b97ef0ebf742ae4fb9f9fad03578670/src/boot.c#L882',
    'http://www.logix.cz/michal/doc/i386/':
        'https://pdos.csail.mit.edu/6.828/2018/readings/i386/toc.htm',
    'http://www.delorie.com/djgpp/doc/brennan/brennan_att_inline_djgpp.html':
        'https://www.delorie.com/djgpp/doc/brennan/brennan_att_inline_djgpp.html',
    'http://philipstorr.id.au/pcbook/':
        'https://www.infania.net/misc/PSBOOK/',
    'http://philipstorr.id.au/pcbook/book2/book2.htm':
        'https://www.infania.net/misc/PSBOOK/book2/ioports.htm',
}
PREFIX = [
    ('/ee469/static_files/fig/', '../assets/fig/'),
    ('/ee469/_images/debugging/', '../assets/debugging/'),
    ('/ee469/static_files/code/', '../assets/code/'),
]

# Known upstream typos, fixed in OUR rendering only. tools/upstream/*.md is kept verbatim so
# `git diff` still shows real upstream change; patching here instead means our pages read
# correctly without hiding drift. Each entry MUST still apply - if upstream fixes one, this
# raises and the entry should be deleted.
ERRATA = {
    'vscodedebugging.md': [
        ('navigating to to the path', 'navigating to the path'),
        ('  . You can also', '  You can also'),
        ('rundebug.png).', 'rundebug.png)'),
        ('![alt text](/ee469/_images/debugging/extensions.png)',
         '![Recommended VS Code extensions](/ee469/_images/debugging/extensions.png)'),
        ('![alt text](/ee469/_images/debugging/debug.png)',
         '![VS Code debugger and Breakpoints panel](/ee469/_images/debugging/debug.png)'),
    ],
    # Unbalanced backtick: one to open, two to close, so the span never closes properly.
    '01_assignment.md': [
        ('set of manuals is [available from AMD]', 'reference is [AMD64 Architecture Programmer’s Manual, Volume 1 (archived PDF)]'),
        ('[at&t_asm]', '[GNU assembler: AT&T syntax]'),
        ('the address of the `test_backtrace`` function in',
         'the address of the ``test_backtrace`` function in'),
    ],
}

unresolved = []


def rewrite(url, kind):
    u = url.strip()
    if u in EXACT:
        return EXACT[u]
    for pre, dest in PREFIX:
        if u.startswith(pre):
            return dest + u[len(pre):]
    if u.startswith('#') or u.startswith(('http://', 'https://', 'mailto:')):
        return u
    # Anything still pointing into the course site is a rule we forgot.
    if u.startswith('/ee469') or u.startswith('../assignments'):
        unresolved.append((kind, u))
    return u


def chrome(tab, desc, prev_, next_, nav_label):
    head = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%s | ECE 469 - Spring 2027</title>
<meta name="description" content="%s">
<link rel="stylesheet" href="../../assets/css/style.css">
<link rel="icon" type="image/svg+xml" href="../../assets/img/favicon.svg">
</head>
<body>

<header class="topbar">
  <div class="topbar-inner">
    <p class="term"><strong>ECE 469</strong> Spring 2027 &middot; MWF Section</p>
    <h1 class="course-title"><a href="../../index.html">Operating Systems Engineering</a></h1>
    <p class="eyebrow"><a href="https://engineering.purdue.edu/ECE" target="_blank" rel="noopener">Purdue University &middot; Elmore Family School of ECE</a></p>
  </div>
</header>

<nav class="nav" aria-label="Main"><div class="nav-inner">
  <a href="../../index.html">Home</a>
  <a href="../../schedule/">Schedule</a>
  <a href="../" class="active" aria-current="page">Labs</a>
  <a href="../../materials/"><span class="full-label">Reference</span>Materials</a>
  <span class="spacer"></span>
  <button id="theme-toggle" class="theme-toggle" aria-label="Toggle dark mode">&#9680;</button>
</div></nav>

''' % (tab, desc)
    steps = []
    if prev_:
        steps.append('<a href="../%s/">&larr; %s</a>' % (prev_[0], prev_[1]))
    steps.append('<a href="../">All labs</a>')
    if next_:
        steps.append('<a href="../%s/">%s &rarr;</a>' % (next_[0], next_[1]))
    foot = '''
  <nav class="lab-nav" aria-label="Lab navigation">%s</nav>

</main>

<footer class="site-footer"><div class="footer-inner">
  <div>
    <p><strong>ECE 469 &mdash; Operating Systems Engineering</strong></p>
    <p>Elmore Family School of Electrical and Computer Engineering</p>
    <p>Purdue University &middot; Indianapolis, IN, USA</p>
  </div>
  <div>
    <p>&copy; <span id="year">2027</span> Connor Glosner</p>
    <p><a href="https://engineering.purdue.edu/ECE" target="_blank" rel="noopener">Purdue ECE</a></p>
  </div>
</div></footer>

<script src="../../assets/js/main.js"></script>
</body>
</html>
''' % (' '.join(steps),)
    return head, foot


ATTRIB = '''    <p class="src attrib">Adapted for this section from the shared ECE&nbsp;469 handout. The labs
      originate with <a href="https://pdos.csail.mit.edu/6.828/2014/index.html" target="_blank" rel="noopener">MIT
      6.828</a> and were edited by <a href="https://sibin.github.io/teaching/cs444-osu-operating-systems/spring_2022/lab.html" target="_blank" rel="noopener">OSU
      CS&nbsp;444/544</a>. Deadlines are course-wide; if this page and the course site ever disagree, the course
      site governs &mdash; tell me and I will fix it here.</p>
'''


def build():
    total_ex = {}
    for idx, pg in enumerate(PAGES):
        raw = io.open(os.path.join(SRC, pg['src']), encoding='utf-8').read()
        for find, repl in ERRATA.get(pg['src'], []):
            if find not in raw:
                raise SystemExit('errata no longer applies in %s (upstream fixed it?): %r'
                                 % (pg['src'], find))
            raw = raw.replace(find, repl)
        meta, body = split_front_matter(raw)

        # Exercise headings upstream are `## <span style="color:blue">Exercise N</span>`.
        # Turn them into a marker before conversion (which escapes raw HTML), so they can
        # become semantic callouts instead of a hard-coded blue that ignores dark mode.
        body, n_ex = re.subn(
            r'(?m)^(#{1,6})\s*<span style="color:blue">\s*(.*?)\s*</span>\s*$',
            lambda m: '%s \x02%s' % (m.group(1), m.group(2)), body)
        total_ex[pg['out']] = n_ex

        frag = convert(body, rewrite=rewrite)

        # Marker -> exercise heading, then absorb the blockquote(s) that follow it.
        # Headings carry an id, so this must tolerate attributes. Keep the id: the exercise
        # headings are exactly what someone wants to deep-link to.
        frag = re.sub(r'<h(\d)([^>]*)>\x02(.*?)</h\1>',
                      lambda m: '<h3%s class="ex-head">%s</h3>' % (m.group(2), m.group(3)), frag)
        frag = re.sub(
            r'(<h3 class="ex-head">.*?</h3>)\n((?:<blockquote>\n.*?\n</blockquote>\n?)+)',
            lambda m: '<div class="exercise">\n%s\n%s</div>' % (m.group(1), m.group(2)),
            frag, flags=re.S)

        prev_ = (PAGES[idx - 1]['out'], PAGES[idx - 1]['nav']) if idx else None
        # The chain continues into the placeholder pages, which this script does not own.
        next_ = (PAGES[idx + 1]['out'], PAGES[idx + 1]['nav']) if idx + 1 < len(PAGES) \
            else ('lab2', 'Lab 2')
        head, foot = chrome(pg['tab'], '%s ECE 469 Spring 2027, MWF section.' % pg['blurb'],
                            prev_, next_, pg['nav'])

        meta_rows = [
            '<tr><th scope="row">Released</th><td>Mon Jan 11</td></tr>',
            '<tr><th scope="row">Due</th><td>%s</td></tr>' % pg['due'],
            '<tr><th scope="row">Weight</th><td>%s</td></tr>' % pg['weight'],
        ]
        if n_ex:
            meta_rows.append('<tr><th scope="row">Exercises</th><td>%d required</td></tr>' % n_ex)

        out = [head, '<main>', '', '  <section>',
               '    <h2>%s <span class="weight">%s</span></h2>' % (pg['title'], pg['weight']),
               '    <p>%s</p>' % pg['blurb'],
               '    <div class="table-wrap">', '      <table class="meta">', '        <tbody>']
        out += ['          ' + r for r in meta_rows]
        out += ['        </tbody>', '      </table>', '    </div>', ATTRIB, '  </section>', '',
                '  <section class="handout">']
        out += ['    ' + l if l.strip() else l for l in frag.split('\n')]
        out += ['  </section>']

        d = os.path.join(ROOT, 'labs', pg['out'])
        if not os.path.isdir(d):
            os.makedirs(d)
        io.open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(
            '\n'.join(out) + '\n' + foot)
        print('  wrote labs/%s/index.html  (%d exercises, %d chars)'
              % (pg['out'], n_ex, len(frag)))

    for pg in PAGES:
        blob = io.open(os.path.join(ROOT, 'labs', pg['out'], 'index.html'), encoding='utf-8').read()
        bad = [c for c in ('\x00', '\x01', '\x02', '\x03') if c in blob]
        if bad:
            raise SystemExit('control bytes %r left in labs/%s' % (bad, pg['out']))
        # In-page links in the handouts resolve against kramdown-style heading ids. If a
        # slug drifts, the link dies quietly - so fail the build instead.
        ids = set(re.findall(r'id="([^"]+)"', blob))
        dead = sorted(set(a for a in re.findall(r'href="#([^"]+)"', blob) if a not in ids))
        if dead:
            raise SystemExit('dead in-page anchors in labs/%s: %s' % (pg['out'], dead))
    if unresolved:
        raise SystemExit('UNRESOLVED upstream URLs (add a rule): %s' % sorted(set(unresolved)))
    print('  all upstream URLs rewritten')
    return total_ex


if __name__ == '__main__':
    build()
