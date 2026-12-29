# -*- coding: utf-8 -*-
"""A small CommonMark-subset converter, scoped to the ECE 469 lab handouts.

This is deliberately NOT a general markdown engine. It implements exactly the
features the upstream handout sources use, which were surveyed before it was
written: ATX headings, fenced and indented code, inline code, links, images,
GFM tables, flat unordered and ordered lists, blockquotes, bold, italic and
horizontal rules, and backslash escapes. There are no nested lists and no code inside
blockquotes in the sources, so neither is supported.

Everything that is not an explicitly handled construct is HTML-escaped. That is
safe here because the sources were checked for raw HTML outside code regions and
contain only <span style="color:blue"> exercise markers and a single <code> pair;
the markers are rewritten by the caller before conversion. The upshot is that a
literal <pid> or <session> in prose renders as text instead of vanishing into a
bogus tag.

Usage:
    from mdconv import split_front_matter, convert
    meta, body = split_front_matter(src)
    html_fragment = convert(body, rewrite=my_url_rewriter)

`rewrite(url, kind)` is called for every link and image URL, with kind in
{'link', 'img'}, and returns the URL to emit.
"""
import re
import html as _html

__all__ = ['split_front_matter', 'convert']

_FENCE = '\x00F%d\x00'
_CODE = '\x00C%d\x00'
_RAW = '\x00R%d\x00'
_B, _BE = '\x01B\x01', '\x01b\x01'
_I, _IE = '\x01I\x01', '\x01i\x01'


def split_front_matter(src):
    """Return (meta, body). Handles the flat and one-level-nested YAML the
    handouts use; it is not a general YAML parser."""
    if not src.startswith('---'):
        return {}, src
    end = src.find('\n---', 3)
    if end < 0:
        return {}, src
    raw, body = src[3:end], src[end + 4:]
    meta, parent = {}, None
    for line in raw.split('\n'):
        if not line.strip() or line.strip().startswith('#'):
            continue
        indented = line[:1] in (' ', '\t')
        m = re.match(r'\s*([A-Za-z0-9_-]+)\s*:\s*(.*)$', line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        val = val.strip('\'"') if val else ''
        if indented and parent is not None:
            meta.setdefault(parent, {})[key] = val
        elif val == '':
            parent = key
            meta.setdefault(key, {})
        else:
            parent = None
            meta[key] = val
    return meta, body.lstrip('\n')


def _inline(text, rewrite):
    codes, raws = [], []

    def keep_code(s):
        codes.append(s)
        return _CODE % (len(codes) - 1)

    def keep_raw(s):
        raws.append(s)
        return _RAW % (len(raws) - 1)

    # Inline code first, so nothing inside it is treated as markup. The (?<!\\) guards stop a
    # backslash-escaped backtick from opening a span.
    text = re.sub(r'<code>([^\x00]*?)</code>', lambda m: keep_code(m.group(1)), text, flags=re.S)
    text = re.sub(r'(?<!\\)``([^\x00]+?)``', lambda m: keep_code(m.group(1).strip()), text, flags=re.S)
    text = re.sub(r'(?<!\\)`([^`\x00\n]+?)`', lambda m: keep_code(m.group(1)), text)

    # Backslash-escaped punctuation becomes an opaque placeholder so it cannot be read as
    # markup, and is restored as the bare character at the end.
    escs = []

    def keep_esc(ch):
        escs.append(ch)
        return '\x03%d\x03' % (len(escs) - 1)

    text = re.sub(r'\\([!-/:-@\[-`{-~])', lambda m: keep_esc(m.group(1)), text)

    def _img(m):
        alt, url = m.group(1), m.group(2)
        return keep_raw('<img src="%s" alt="%s" loading="lazy">'
                        % (_html.escape(rewrite(url, 'img'), quote=True),
                           _html.escape(alt, quote=True)))

    text = re.sub(r'!\[([^\]]*)\]\(\s*([^)\s]+)[^)]*\)', _img, text)

    def _link(m):
        label, url = m.group(1), m.group(2)
        u = rewrite(url, 'link')
        ext = ' target="_blank" rel="noopener"' if u.startswith(('http://', 'https://')) else ''
        return keep_raw('<a href="%s"%s>' % (_html.escape(u, quote=True), ext)) + label + keep_raw('</a>')

    text = re.sub(r'\[([^\]]*)\]\(\s*([^)\s]+)[^)]*\)', _link, text)

    text = re.sub(r'\*\*([^\x00]+?)\*\*', lambda m: _B + m.group(1) + _BE, text, flags=re.S)
    text = re.sub(r'__([^\x00]+?)__', lambda m: _B + m.group(1) + _BE, text, flags=re.S)
    text = re.sub(r'(?<![\w*])\*([^*\n]+?)\*(?![\w*])', lambda m: _I + m.group(1) + _IE, text)
    text = re.sub(r'(?<![\w_])_([^_\n]+?)_(?![\w_])', lambda m: _I + m.group(1) + _IE, text)

    text = _html.escape(text, quote=False)
    for a, b in ((_B, '<strong>'), (_BE, '</strong>'), (_I, '<em>'), (_IE, '</em>')):
        text = text.replace(a, b)
    text = re.sub(r'\x00R(\d+)\x00', lambda m: raws[int(m.group(1))], text)
    text = re.sub(r'\x00C(\d+)\x00',
                  lambda m: '<code>%s</code>' % _html.escape(codes[int(m.group(1))], quote=False), text)
    text = re.sub(r'\x03(\d+)\x03',
                  lambda m: _html.escape(escs[int(m.group(1))], quote=False), text)
    return text


def slug(inner_html):
    """Reproduce kramdown's auto heading id, because the handouts link to them.

    Upstream is a Jekyll site, so `#compiler-tool-chain` style in-page links resolve
    against ids kramdown generated from the heading text. Emitting the same slugs keeps
    those links working here instead of silently going nowhere."""
    txt = re.sub(r'<[^>]+>', '', inner_html)
    txt = _html.unescape(txt).lower()
    txt = re.sub(r'[^a-z0-9 \-]+', '', txt)
    return re.sub(r'[\s-]+', '-', txt).strip('-') or 'section'


_H = re.compile(r'(#{1,6})\s+(.*?)\s*#*\s*$')
_HR = re.compile(r'(?:-{3,}|\*{3,}|_{3,})\s*$')
_UL = re.compile(r'[-*+]\s+(.*)$')
_OL = re.compile(r'\d+[.)]\s+(.*)$')
_TDELIM = re.compile(r'^[\s|:-]+$')


def _is_block_start(ln):
    s = ln.strip()
    return (not s or _H.match(s) or _HR.match(s) or _UL.match(s) or _OL.match(s)
            or s.startswith('>') or re.match(r'\x00F\d+\x00$', s))


def convert(md, rewrite=None):
    """Convert a markdown body to an HTML fragment."""
    rewrite = rewrite or (lambda u, k: u)
    fences = []

    def _take(m):
        fences.append(((m.group(1) or '').strip(), m.group(2)))
        return '\n%s\n' % (_FENCE % (len(fences) - 1))

    md = re.sub(r'(?ms)^```([^\n]*)\n(.*?)^```[ \t]*$', _take, md)
    md = md.replace('\r\n', '\n').replace('\t', '    ')
    lines = md.split('\n')
    out, i, prev_blank = [], 0, True

    def esc(s):
        return _html.escape(s, quote=False)

    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1
            prev_blank = True
            continue

        m = re.match(r'\x00F(\d+)\x00$', s)
        if m:
            lang, body = fences[int(m.group(1))]
            cls = ' class="language-%s"' % lang if re.match(r'^[\w+-]+$', lang) else ''
            out.append('<pre><code%s>%s</code></pre>' % (cls, esc(body.rstrip('\n'))))
            i += 1
            prev_blank = True
            continue

        m = _H.match(s)
        if m:
            lvl = min(len(m.group(1)) + 1, 6)   # demote: the page already owns <h1>/<h2>
            inner = _inline(m.group(2), rewrite)
            out.append('<h%d id="%s">%s</h%d>' % (lvl, slug(inner), inner, lvl))
            i += 1
            prev_blank = True
            continue

        if _HR.match(s) and set(s) <= set('-*_ '):
            out.append('<hr>')
            i += 1
            prev_blank = True
            continue

        if s.startswith('>'):
            buf = []
            while i < len(lines):
                t = lines[i]
                if t.strip().startswith('>'):
                    buf.append(re.sub(r'^\s*>\s?', '', t))
                elif t.strip() and not _is_block_start(t):
                    buf.append(t.strip())          # lazy continuation
                else:
                    break
                i += 1
            out.append('<blockquote>\n%s\n</blockquote>' % convert('\n'.join(buf), rewrite))
            prev_blank = True
            continue

        # GFM table
        if '|' in ln and i + 1 < len(lines) and _TDELIM.match(lines[i + 1]) and '-' in lines[i + 1]:
            def cells(row):
                r = row.strip()
                if r.startswith('|'):
                    r = r[1:]
                if r.endswith('|'):
                    r = r[:-1]
                return [c.strip() for c in r.split('|')]
            head = cells(lines[i])
            i += 2
            rows = []
            while i < len(lines) and '|' in lines[i] and lines[i].strip():
                rows.append(cells(lines[i]))
                i += 1
            t = ['<div class="table-wrap">', '<table>', '<thead><tr>%s</tr></thead>'
                 % ''.join('<th>%s</th>' % _inline(c, rewrite) for c in head), '<tbody>']
            for r in rows:
                t.append('<tr>%s</tr>' % ''.join('<td>%s</td>' % _inline(c, rewrite) for c in r))
            t += ['</tbody>', '</table>', '</div>']
            out.append('\n'.join(t))
            prev_blank = True
            continue

        mu, mo = _UL.match(s), _OL.match(s)
        if mu or mo:
            tag = 'ul' if mu else 'ol'
            pat = _UL if mu else _OL
            items = []
            while i < len(lines):
                t = lines[i]
                mm = pat.match(t.strip())
                if mm:
                    items.append([mm.group(1)])
                    i += 1
                elif t.strip() and not _is_block_start(t) and items:
                    items[-1].append(t.strip())    # lazy continuation
                    i += 1
                else:
                    break
            out.append('<%s>\n%s\n</%s>' % (tag, '\n'.join(
                '  <li>%s</li>' % _inline(' '.join(it), rewrite) for it in items), tag))
            prev_blank = True
            continue

        # Indented code: only when a blank line precedes it. Without that guard an
        # indented paragraph continuation line is mangled into a code block.
        if prev_blank and re.match(r'^ {4}\S', ln):
            buf = []
            while i < len(lines) and (lines[i].startswith('    ') or not lines[i].strip()):
                buf.append(lines[i][4:] if lines[i].startswith('    ') else '')
                i += 1
            while buf and not buf[-1].strip():
                buf.pop()
            out.append('<pre><code>%s</code></pre>' % esc('\n'.join(buf)))
            prev_blank = True
            continue

        para = [s]
        i += 1
        while i < len(lines) and lines[i].strip() and not _is_block_start(lines[i]) \
                and not re.match(r'\x00F\d+\x00$', lines[i].strip()):
            para.append(lines[i].strip())
            i += 1
        out.append('<p>%s</p>' % _inline(' '.join(para), rewrite))
        prev_blank = False

    result = '\n'.join(out)
    # A surviving placeholder means a code span or emphasis run swallowed one. That used to
    # emit raw NUL bytes into the page, which browsers tolerate and grep calls a binary file -
    # i.e. exactly the kind of corruption that ships unnoticed. Fail instead.
    stray = [c for c in ('\x00', '\x01', '\x03') if c in result]
    if stray:
        ctx = result[max(0, result.find(stray[0]) - 80):result.find(stray[0]) + 40]
        raise AssertionError('unrestored placeholder %r near: %r' % (stray[0], ctx))
    return result
