# -*- coding: utf-8 -*-
from datetime import date, timedelta
import io, json

LECTURES = [
 (1,'Introduction',66,'Intro','OSTEP 1&ndash;2'),
 (2,'Booting',43,'Virt','&mdash;'),
 (3,'Memory I',69,'Virt','OSTEP 13&ndash;14'),
 (4,'Memory II',73,'Virt','OSTEP 15&ndash;16'),
 (5,'Memory III',66,'Virt','OSTEP 17&ndash;18'),
 (6,'Virtual Memory in Action',74,'Virt','OSTEP 19&ndash;20'),
 (7,'Demand Paging and Page Replacement',80,'Virt','OSTEP 21&ndash;23'),
 (8,'Processes',40,'Virt','OSTEP 3&ndash;5'),
 (9,'Interrupts',42,'Virt','OSTEP 6'),
 (10,'System Calls and Page Faults',31,'Virt','OSTEP 6'),
 (11,'More System Calls and Page Faults',35,'Virt','&mdash;'),
 (12,'Multiprocessing and Scheduling',65,'Virt','OSTEP 7&ndash;8'),
 (13,'More Scheduling and IPC',103,'Virt','OSTEP 9&ndash;10'),
 (14,'Multithreading and Synchronization',44,'Conc','OSTEP 26&ndash;27'),
 (15,'Locks and Semaphores',79,'Conc','OSTEP 28&ndash;31'),
 (16,'Condition Variables and Deadlocks',86,'Conc','OSTEP 30, 32'),
 (17,'Storage Devices',58,'Pers','OSTEP 36&ndash;37'),
 (18,'File System Abstractions',88,'Pers','OSTEP 39&ndash;40'),
 (19,'Linux File Systems',69,'Pers','OSTEP 40&ndash;41'),
 (20,'File System Reliability',88,'Pers','OSTEP 42'),
 (21,'RAID',92,'Pers','OSTEP 38'),
 (22,'Network File System',82,'Pers','OSTEP 48&ndash;49'),
 (23,'Containers and Docker',103,'Beyond','&mdash;'),
]

# ---- calendar ----
MLK=date(2027,1,18); BRK=(date(2027,3,15),date(2027,3,20))
slots=[]; d=date(2027,1,11)
while d<=date(2027,5,1):
    if d.weekday() in (0,2,4):
        off = (d==MLK) or (BRK[0]<=d<=BRK[1])
        slots.append((d,off))
    d+=timedelta(days=1)
teach=[d for d,off in slots if not off]

# The midterm is a COMMON EXAM across both sections, on Tue Mar 9 2027 - confirmed by the
# instructor of record, and matching the date the course site publishes. Tuesday is not an
# MWF day, so the exam is NOT one of this section's teaching slots: it renders as an
# off-grid row, and Fri Mar 12 (which used to hold the exam) goes back to being a lecture.
# The review has to sit BEFORE the exam, so it is the last MWF session preceding it.
MIDREV=date(2027,3,8); MIDTERM=date(2027,3,9); FINREV=date(2027,4,30)
assert MIDTERM.weekday() not in (0,2,4), 'midterm is on the MWF grid; simplify this'
assert MIDREV < MIDTERM, 'the midterm review must come before the midterm'
reserved={MIDREV,MIDTERM,FINREV}
lecture_slots=[d for d in teach if d not in reserved]
N=len(lecture_slots)

# ---- two pools, so no lecture is split across the midterm ----
pre_slots =[d for d in lecture_slots if d < MIDTERM]
post_slots=[d for d in lecture_slots if d > MIDTERM]

def apportion(lecs, n):
    tot=sum(l[2] for l in lecs)
    quota=[l[2]*n/tot for l in lecs]
    a=[max(1,int(q)) for q in quota]
    while sum(a)>n:
        i=max((i for i in range(len(a)) if a[i]>1), key=lambda i: a[i]-quota[i], default=None)
        if i is None: break
        a[i]-=1
    while sum(a)<n:
        i=max(range(len(a)), key=lambda i: quota[i]-a[i]); a[i]+=1
    return a

# pick the cut lecture whose cumulative slide share best matches the session split
best=None
for k in range(1,len(LECTURES)):
    cum=sum(l[2] for l in LECTURES[:k])
    err=abs(cum/sum(l[2] for l in LECTURES) - len(pre_slots)/N)
    if k<=len(pre_slots) and (len(LECTURES)-k)<=len(post_slots):
        if best is None or err<best[1]: best=(k,err)
CUT=best[0]

pre, post = LECTURES[:CUT], LECTURES[CUT:]
alloc = apportion(pre, len(pre_slots)) + apportion(post, len(post_slots))

plan=[]; k=0
for (num,title,ns,unit,read),a in zip(LECTURES,alloc):
    slotset = pre_slots if num<=CUT else post_slots
    base = 0 if num<=CUT else len(pre_slots)
    for part in range(a):
        plan.append({'date':lecture_slots[k],'num':num,'title':title,'unit':unit,
                     'read':read if part==0 else '&mdash;','part':part+1,'of':a,'slides':ns})
        k+=1
assert k==N, (k,N)

bydate={p['date']:p for p in plan}
mid_cut=max(p['num'] for p in plan if p['date']<MIDTERM)

# ---- labs & quizzes -------------------------------------------------------
# SOURCE OF TRUTH for every lab release and deadline shown on the schedule page.
#
# Lab deadlines are COURSE-WIDE, not per-section: both sections share one Piazza
# and one Brightspace, so these come from the course's published dates and are NOT
# derived from this section's MWF grid. A deadline therefore need not fall on a
# Monday, Wednesday or Friday. One that does not still renders, as a deadline row -
# see build_rows() below. Quizzes are given in class, so those MUST fall on a
# teaching session; that is asserted.
#
# Edit these two tables. Do not hand-edit schedule/index.html.

# Lab DUE dates marked confirmed=True are published by the course itself at
# https://purs3lab.github.io/ee469/labs/ and are COURSE-WIDE: both sections share one
# Piazza and one Brightspace, so they are not ours to move. Release dates are legitimately
# per-section - the course releases on its own first class meeting (Tue Jan 12), this
# section releases on ours (Mon Jan 11).
#
# confirmed=False means the course has published NOTHING for that lab yet. As of
# 2026-12-29 only Lab 0 and Lab 1 exist upstream: _assignments/ on the spring2027 branch
# holds just 00, 01, CheckYourC and vscodedebugging, and EE469/jos has only a 'lab1'
# branch. Labs 2-5 dates below are therefore OUR placement, carried over from the
# previous term's shape, and are flagged provisional on the page. Replace them, and flip
# the flag, as upstream publishes each one.

LAB_DATES = [
    # (lab, out, due, due_confirmed)
    (0, date(2027, 1, 11), date(2027, 1, 12), True),
    (1, date(2027, 1, 11), date(2027, 1, 22), True),
    (2, date(2027, 1, 25), date(2027, 2, 12), False),
    (3, date(2027, 2, 15), date(2027, 3,  5), False),
    (4, date(2027, 3,  8), date(2027, 4,  2), False),
    (5, date(2027, 4,  5), date(2027, 4, 30), False),
]

# Setup deliverables that are not labs but carry their own published deadlines. Only the
# due pill is emitted - all of them are released on day one, which the labs page states,
# and four "out" pills on one row is noise.
SETUP_DATES = [
    # (label, due, due_confirmed)
    ('Background self-check', date(2027, 1, 13), True),
    ('Debugging setup',       date(2027, 1, 19), True),
]

# Ten quizzes, given in class. The course publishes the count and the weight (10 quizzes,
# best 5 counted, 5% total) but no dates, so this placement is ours. Quizzes must fall on
# a teaching session; that is asserted below.
QUIZ_DATES = [
    date(2027, 1, 22), date(2027, 1, 29), date(2027, 2,  5), date(2027, 2, 12),
    date(2027, 2, 19), date(2027, 2, 26), date(2027, 3,  5), date(2027, 3, 26),
    date(2027, 4,  2), date(2027, 4,  9),
]

PROV = ('<abbr class="prov" title="Provisional - the course has not published this '
        'date yet; it will not move earlier">*</abbr>')

events = {}
def add(dt, txt): events.setdefault(dt, []).append(txt)

for lab, out_d, due_d, ok in LAB_DATES:
    add(out_d, '<span class="pill">Lab %d out</span>' % lab)
    add(due_d, '<span class="pill due">Lab %d due%s</span>' % (lab, '' if ok else PROV))
for label, due_d, ok in SETUP_DATES:
    add(due_d, '<span class="pill due">%s due%s</span>' % (label, '' if ok else PROV))
for i, qd in enumerate(QUIZ_DATES, 1):
    add(qd, '<span class="pill">Quiz %d</span>' % i)

teach_set = set(teach)
_bad_quiz = [q for q in QUIZ_DATES if q not in teach_set]
assert not _bad_quiz, 'quiz on a non-teaching day: %s' % [str(q) for q in _bad_quiz]

TERM_START, TERM_END = slots[0][0], slots[-1][0]
_outside = [d for d in events if not (TERM_START <= d <= TERM_END)]
assert not _outside, 'event outside the term: %s' % [str(d) for d in _outside]

UNITS=[('Intro','Part&nbsp;I &mdash; Getting Oriented'),
       ('Virt','Part&nbsp;II &mdash; Virtualization'),
       ('Conc','Part&nbsp;III &mdash; Concurrency'),
       ('Pers','Part&nbsp;IV &mdash; Persistence'),
       ('Beyond','Part&nbsp;V &mdash; Beyond the Classical Kernel')]

def fmt(dt): return dt.strftime('%a %b %-d')

# date -> (kind, label). A dict rather than a list so that a special day which is NOT on
# the MWF grid - the common midterm - can be added directly instead of being discovered by
# scanning this section's slots.
special={}
for dt,off in slots:
    if off:
        special[dt]=('break','Martin Luther King Jr. Day &mdash; university closed'
                     if dt==MLK else 'Spring break &mdash; no class')
    elif dt==MIDREV:  special[dt]=('review','Midterm review')
    elif dt==FINREV:  special[dt]=('review','Final exam review')

special[MIDTERM]=('exam','<strong>Midterm exam</strong> <small>&mdash; common to both sections, '
                         '9:00 AM; this section does not otherwise meet on a Tuesday</small>')

# Unit date ranges must TILE the term with no gaps, or an event falling between two
# units (a Tuesday deadline between a Friday and the following Monday, say) would be
# silently dropped. So each unit runs up to the day before the next one starts.
unit_ps = [(key, label, [p for p in plan if p['unit'] == key]) for key, label in UNITS]
unit_ps = [(k, l, ps) for k, l, ps in unit_ps if ps]
ranges = []
for i, (key, label, ps) in enumerate(unit_ps):
    lo = TERM_START if i == 0 else ranges[-1][3] + timedelta(days=1)
    hi = (unit_ps[i + 1][2][0]['date'] - timedelta(days=1)) if i + 1 < len(unit_ps) else TERM_END
    ranges.append((key, label, lo, hi, ps))

rendered = set()
out = []
for key, label, lo, hi, ps in ranges:
    # Build the rows first, so the header's date span is taken from the rows that
    # actually render rather than from the lecture list. Otherwise the header drifts
    # whenever a unit's last row is a review, an exam or an off-grid deadline.
    body = []
    row_dates = []
    cur = lo
    while cur <= hi:
        due = ' '.join(events.get(cur, [])) or '&mdash;'
        if cur in special:
            kind, lbl = special[cur]
            cls = ' class="break-row"' if kind == 'break' else (' class="exam-row"' if kind == 'exam' else '')
            body.append('          <tr%s><td>%s</td><td>&mdash;</td><td colspan="2">%s</td><td>%s</td></tr>' % (cls, fmt(cur), lbl, due))
            row_dates.append(cur); rendered.add(cur)
        elif cur in bydate:
            p = bydate[cur]
            cont = ' <span class="pill">cont.</span>' if p['part'] > 1 else ''
            of = ' <small>(%d of %d)</small>' % (p['part'], p['of']) if p['of'] > 1 else ''
            body.append('          <tr><td>%s</td><td class="num">%d</td><td>%s%s%s</td><td>%s</td><td>%s</td></tr>' % (
                fmt(cur), p['num'], p['title'], of, cont, p['read'], due))
            row_dates.append(cur); rendered.add(cur)
        elif cur in events:
            # A deadline on a day this section does not meet. Show it where it really
            # falls rather than nudging it onto the nearest MWF slot.
            body.append('          <tr class="deadline-row"><td>%s</td><td>&mdash;</td>'
                        '<td colspan="2"><em>No class meeting &mdash; deadline only</em></td>'
                        '<td>%s</td></tr>' % (fmt(cur), due))
            row_dates.append(cur); rendered.add(cur)
        cur += timedelta(days=1)

    lec = ('Lecture %d' % ps[0]['num']) if ps[0]['num'] == ps[-1]['num'] else ('Lectures %d&ndash;%d' % (ps[0]['num'], ps[-1]['num']))
    out.append('  <section>')
    out.append('    <h3>%s</h3>' % label)
    out.append('    <p class="small">%s &ndash; %s &middot; %d session%s &middot; %s</p>' % (
        fmt(row_dates[0]), fmt(row_dates[-1]), len(ps), '' if len(ps) == 1 else 's', lec))
    out.append('    <div class="table-wrap">')
    out.append('      <table>')
    out.append('        <thead><tr><th>Date</th><th>Lecture</th><th>Topic</th><th>Reading</th><th>Due</th></tr></thead>')
    out.append('        <tbody>')
    out.extend(body)
    out.append('        </tbody>')
    out.append('      </table>')
    out.append('    </div>')
    out.append('  </section>')
    out.append('')

_dropped = sorted(d for d in events if d not in rendered)
assert not _dropped, 'event dates that produced no row: %s' % [str(d) for d in _dropped]
_lost = sorted(d for d in special if d not in rendered)
assert not _lost, 'special dates that produced no row: %s' % [str(d) for d in _lost]

io.open('sched_rows.html','w',encoding='utf-8').write('\n'.join(out))
_offgrid = sorted(d for d in events if d not in teach_set)
print('  lecture slots: %d   allocated: %d'%(N,sum(alloc)))
print('  event dates: %d   rows emitted: %d   off-grid (deadline rows): %d'%(len(events),len(rendered),len(_offgrid)))
for d in _offgrid: print('    off-grid %s  %s'%(d.strftime('%a %b %d'), ' '.join(events[d])))
print('  midterm covers through Lecture %d'%mid_cut)
for (num,title,ns,u,r),a in zip(LECTURES,alloc):
    print('   L%-2d %-38s %3d slides -> %d session%s'%(num,title[:38],ns,a,'' if a==1 else 's'))
