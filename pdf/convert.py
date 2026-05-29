#!/usr/bin/env python3
# Converte os .md do projeto (plano + sprints + tasks) em um documento LaTeX.
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------- sanitização de unicode (vale para prosa e código) ----------
UNI = {
    '→': '->', '←': '<-', '↔': '<->', '↑': '^', '↓': 'v',
    '⇒': '=>', '–': '--', '—': '---', '…': '...',
    '×': 'x', '•': '-', '°': 'o', '≈': '~',
    '≥': '>=', '≤': '<=', '−': '-',
    '“': '"', '”': '"', '‘': "'", '’': "'",
    ' ': ' ', '│': '|', '─': '-',
    '├': '+-', '└': '+-', '┌': '+-', '┐': '-+',
    '┘': '-+', '┤': '+', '┬': '+', '┴': '+', '┼': '+',
    '✓': '[x]', '✔': '[x]', '✕': 'x', '✗': 'x', '√': '[x]',
    '′': "'", '≡': '==', '�': '',
}
def sanitize(s):
    for k, v in UNI.items():
        s = s.replace(k, v)
    return s

# ---------- escape de texto LaTeX ----------
def esc(s):
    s = s.replace('\\', '\x00BS\x00')
    s = s.replace('{', '\x00LB\x00').replace('}', '\x00RB\x00')
    s = s.replace('&', r'\&').replace('%', r'\%').replace('$', r'\$')
    s = s.replace('#', r'\#').replace('_', r'\_')
    s = s.replace('~', '\x00TT\x00').replace('^', '\x00TC\x00')
    s = s.replace('\x00BS\x00', r'\textbackslash{}')
    s = s.replace('\x00LB\x00', r'\{').replace('\x00RB\x00', r'\}')
    s = s.replace('\x00TT\x00', r'\textasciitilde{}')
    s = s.replace('\x00TC\x00', r'\textasciicircum{}')
    return s

# ---------- formatação inline (negrito, código, escape) ----------
def fmt_bold(s):
    out = ''
    for seg in re.split(r'(\*\*[^*]+\*\*)', s):
        if seg.startswith('**') and seg.endswith('**') and len(seg) > 4:
            out += r'\textbf{' + esc(seg[2:-2]) + '}'
        else:
            out += esc(seg)
    return out

def inline(s):
    s = sanitize(s)
    out = ''
    for p in re.split(r'(`[^`]*`)', s):
        if p.startswith('`') and p.endswith('`') and len(p) >= 2:
            out += r'\texttt{' + esc(p[1:-1]) + '}'
        else:
            out += fmt_bold(p)
    return out

# ---------- parser de blocos ----------
LIST_RE = re.compile(r'^(\s*)([-*+]|\d+\.)\s+(.*)$')
HEAD_RE = re.compile(r'^(#{1,6})\s+(.*)$')

def emit_list(items):
    out, stack = '', []
    for indent, marker, text in items:
        typ = 'enumerate' if marker[0].isdigit() else 'itemize'
        while stack and indent < stack[-1][0]:
            out += '\\end{%s}\n' % stack.pop()[1]
        if not stack or indent > stack[-1][0]:
            out += '\\begin{%s}\n' % typ
            stack.append((indent, typ))
        elif indent == stack[-1][0] and typ != stack[-1][1]:
            out += '\\end{%s}\n' % stack.pop()[1]
            out += '\\begin{%s}\n' % typ
            stack.append((indent, typ))
        cb = ''
        m = re.match(r'\[([ xX])\]\s+(.*)$', text)
        if m:
            cb = r'$\square$\ ' if m.group(1) == ' ' else r'$\boxtimes$\ '
            text = m.group(2)
        out += r'\item ' + cb + inline(text) + '\n'
    while stack:
        out += '\\end{%s}\n' % stack.pop()[1]
    return out

def emit_table(rows):
    cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
    header, body = cells[0], cells[2:]
    n = len(header)
    spec = '*{%d}{>{\\raggedright\\arraybackslash}X|}' % n
    out = '\\begin{center}\\footnotesize\n\\begin{tabularx}{\\linewidth}{|%s}\n\\hline\n' % spec
    out += ' & '.join(r'\textbf{%s}' % inline(c) for c in header) + ' \\\\ \\hline\n'
    for row in body:
        row = (row + [''] * n)[:n]
        out += ' & '.join(inline(c) for c in row) + ' \\\\ \\hline\n'
    out += '\\end{tabularx}\\end{center}\n'
    return out

def emit_code(lines):
    body = '\n'.join(sanitize(l) for l in lines)
    return ('\\begin{Verbatim}[frame=single,fontsize=\\footnotesize,'
            'breaklines=true,breakanywhere=true,xleftmargin=1em,'
            'rulecolor=\\color{codeborder},formatcom=\\color{codetext}]\n'
            + body + '\n\\end{Verbatim}\n')

HHEAD = {1: 'chapter', 2: 'section', 3: 'subsection', 4: 'subsubsection',
         5: 'paragraph', 6: 'subparagraph'}

def convert(text):
    lines = text.split('\n')
    out, i, n = '', 0, len(lines)
    while i < n:
        line = lines[i]
        s = line.strip()
        # bloco de código
        if s.startswith('```'):
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith('```'):
                buf.append(lines[i]); i += 1
            i += 1
            out += emit_code(buf); continue
        # linha em branco
        if s == '':
            out += '\n'; i += 1; continue
        # tabela
        if s.startswith('|'):
            buf = []
            while i < n and lines[i].strip().startswith('|'):
                buf.append(lines[i]); i += 1
            if len(buf) >= 2:
                out += emit_table(buf)
            continue
        # título
        m = HEAD_RE.match(s)
        if m:
            lvl = len(m.group(1))
            out += '\\%s{%s}\n' % (HHEAD[lvl], inline(m.group(2)))
            i += 1; continue
        # régua horizontal
        if re.fullmatch(r'(-{3,}|\*{3,}|_{3,})', s):
            out += '\\par\\vspace{2pt}\\noindent\\rule{\\linewidth}{0.4pt}\\par\\vspace{4pt}\n'
            i += 1; continue
        # citação / nota
        if s.startswith('>'):
            buf = []
            while i < n and lines[i].strip().startswith('>'):
                buf.append(re.sub(r'^\s*>\s?', '', lines[i])); i += 1
            inner = ' '.join(x for x in buf if x.strip())
            out += '\\begin{quote}\\itshape ' + inline(inner) + '\\end{quote}\n'
            continue
        # lista
        if LIST_RE.match(line):
            items = []
            while i < n and LIST_RE.match(lines[i]):
                mm = LIST_RE.match(lines[i])
                items.append((len(mm.group(1)), mm.group(2), mm.group(3)))
                i += 1
            out += emit_list(items); continue
        # parágrafo
        buf = []
        while i < n and lines[i].strip() != '' and not lines[i].strip().startswith(('#', '|', '>', '```')) \
                and not LIST_RE.match(lines[i]) and not re.fullmatch(r'(-{3,}|\*{3,}|_{3,})', lines[i].strip()):
            buf.append(lines[i].strip()); i += 1
        out += inline(' '.join(buf)) + '\n\n'
    return out

# ---------- ordem dos arquivos ----------
PART_TITLES = {
    1: 'Sprint 1 --- Fundação isométrica + personagem',
    2: 'Sprint 2 --- Plantio e crescimento do cacau',
    3: 'Sprint 3 --- Colheita e armazenamento',
    4: 'Sprint 4 --- Processamento até chocolate',
    5: 'Sprint 5 --- Economia, crescimento da fábrica e build',
}

def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()

body = ''
body += '\\part{Visão Geral do Projeto}\n'
body += convert(read('PLANO_DE_IMPLEMENTACAO.md'))
for sp in range(1, 6):
    body += '\\part{%s}\n' % PART_TITLES[sp]
    body += convert(read('sprint_%d/SPRINT_%d_PLAN.md' % (sp, sp)))
    for tf in sorted(glob.glob(os.path.join(ROOT, 'sprint_%d' % sp, 'TASK_*.md'))):
        body += convert(read(os.path.relpath(tf, ROOT)))

PREAMBLE = r'''\documentclass[11pt,a4paper,oneside]{report}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[brazil]{babel}
\usepackage[margin=2.3cm]{geometry}
\usepackage{xcolor}
\usepackage{array}
\usepackage{tabularx}
\usepackage{amssymb}
\usepackage{fancyvrb}
\usepackage{fvextra}
\usepackage{microtype}
\usepackage{fancyhdr}
\usepackage[hidelinks,colorlinks=true,linkcolor=cacao,urlcolor=cacao,
            pdftitle={Fabrica de Chocolate - Plano de Implementacao e Tasks},
            pdfauthor={Projeto da Bea}]{hyperref}

\definecolor{cacao}{HTML}{6F4E37}
\definecolor{codeborder}{HTML}{B0A090}
\definecolor{codetext}{HTML}{2B2B2B}

\setcounter{secnumdepth}{2}
\setcounter{tocdepth}{1}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\itshape Fábrica de Chocolate (GDevelop)}
\fancyhead[R]{\small\thepage}
\renewcommand{\headrulewidth}{0.4pt}

\begin{document}
\begin{titlepage}
\centering
\vspace*{3cm}
{\Huge\bfseries Fábrica de Chocolate\par}
\vspace{0.6cm}
{\Large Jogo isométrico 8-bit em GDevelop\par}
\vspace{1.4cm}
{\large\itshape Plano de Implementação e Tasks\par}
\vspace{0.4cm}
{\large Simulação ativa --- do cacau ao chocolate\par}
\vfill
{\large Projeto/Relatório acadêmico\par}
\vspace{0.4cm}
{\large \today\par}
\end{titlepage}

\tableofcontents
\clearpage
'''

doc = PREAMBLE + body + '\n\\end{document}\n'
out_path = os.path.join(ROOT, 'pdf', 'Projeto_Fabrica_de_Chocolate.tex')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(doc)
print('TEX gerado:', out_path, '(%d chars)' % len(doc))
