#!/usr/bin/env python3
"""Gives texish sources LaTeX's names, and LaTeX's way to write options and definitions, as docs/latex-names.md has them.

    tools/convert-names.py [options] FILE...      rewrites the files, and lists on stderr what a person decides
    tools/convert-names.py --dry FILE...          the same without writing: the changed lines on stdout, the list on stderr

    --typefaces        the commands of typefaces too, \\setmainfont and its kin, as docs/document-typefaces.md has them
    --printed          texish code that a page prints too: \\verb|…|, \\code{…} and listings in the language texish
    --packages DIR     where \\usepackage finds the packages; the folder packages/ of this repository is asked after it
    --count            a line for each file with how many lines are changed and how many things are listed

A FILE is a source of texish, avin code (.avin), whose strings and comments are read, or Markdown (.md), whose blocks of texish and avin and
whose code between backticks are. A document and the files that it reads are given together, so that what is defined where a file is read is
known.

What a name is, is known from the definitions in the file, in the packages that it loads and in the files that it reads, in the old form and in
the new. What the tool cannot decide it leaves as it is and lists, `file:line: reason`. A second run changes nothing.
"""
import collections
import difflib
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --- what there is ------------------------------------------------------------------------------------------------------

# Commands that have another name and nothing else.
NAMES = {
    'bold': 'textbf', 'italic': 'textit', 'slanted': 'textsl', 'smallcaps': 'textsc', 'mono': 'texttt', 'sans': 'textsf', 'serif': 'textrm',
    'emshape': 'em', 'eject': 'clearpage', 'softhyphen': '-', 'italiccorrection': '/', 'language': 'selectlanguage',
    'foreign': 'foreignlanguage', 'thelanguage': 'languagename', 'message': 'typeout', 'upcase': 'MakeUppercase',
    'downcase': 'MakeLowercase', 'verbatimfile': 'verbatiminput', 'breakaddress': 'nolinkurl', 'image': 'includegraphics',
}
# Those that have more than another name, each with a rule of its own below.
OWN = {
    'vskip': 'vspace', 'hskip': 'hspace', 'include': 'input', 'use': 'usepackage', 'usename': 'UseName', 'addtohook': 'AddToHook',
    'usehook': 'UseHook', 'columns': 'multicols', 'pdfinfo': 'hypersetup', 'def': 'newcommand', 'gdef': 'newcommand',
}
# Commands whose first argument is a name, which stands in braces also where a macro hands it on, `\\UseHook{\\name}`.
NAMED = set("""usehook UseHook addtohook AddToHook use usepackage include input begin end language selectlanguage foreign foreignlanguage
    newcounter stepcounter setcounter addtocounter value""".split())
FUNCTIONS = {'upcase': 'MakeUppercase', 'downcase': 'MakeLowercase'}
# Commands that are new. A variable of a document that has one of these names is not what `\name` is any more.
TAKEN = {name for name in list(NAMES.values()) + list(OWN.values()) if name.isalpha()} | {
    'rule', 'raggedbottom', 'flushbottom', 'linethickness', 'addlistentry'}

# Of the package `document`: its commands and settings.
DOCUMENT = {
    'itemizelabeli': 'labelitemi', 'itemizelabelii': 'labelitemii', 'itemizelabeliii': 'labelitemiii', 'itemizelabeliv': 'labelitemiv',
    'enumeratelabeli': 'labelenumi', 'enumeratelabelii': 'labelenumii', 'enumeratelabeliii': 'labelenumiii',
    'enumeratelabeliv': 'labelenumiv', 'bibliographyname': 'refname', 'listoffiguresname': 'listfigurename',
    'listoftablesname': 'listtablename', 'seealsoname': 'alsoname', 'acronymsname': 'acronymname', 'captionabove': 'abovecaptionskip',
    'captionbelow': 'belowcaptionskip', 'itemlabelsep': 'labelsep',
}
DOCUMENT_WORDS = re.compile(r'(?<![\w\\])(?:captionabove|captionbelow|itemlabelsep)(?![\w])')

# Of the packages in repositories of their own: commands that have another name, and options of a command.
PACKAGES = {
    'bibliography': ({'bibliographydata': 'addbibresource'}, {('printbibliography', 'kind'): 'type', ('printbibliography', 'without'): 'notkeyword'}),
    'glossary': ({'term': 'gls', 'terms': 'glspl', 'resetterms': 'glsresetall', 'glossaryentry': 'newglossaryentry'}, {}),
    'letter': ({'sender': 'address'}, {}),
    'slides': ({'notes': 'note', 'titleslide': 'titlepage'}, {}),
    'units': ({'quantity': 'qty', 'number': 'num'}, {}),
    'barcode': ({}, {('qrcode', 'correction'): 'level'}),
}

# What comes after the options of a command: arguments in braces, or the text of the document.
ARGUMENTS, TEXT = 'arguments', 'text'
FRAME = 'name border padding radius minwidth minheight'
LINES = 'numbers first step mark'


def table(rows):
    found = {}
    for names, options, after in rows:
        for name in names.split():
            found[name] = (options.split(), after)
    return found


# The options of the engine's commands, and what comes after them.
OPTIONS = table([
    ('scantokens', 'dir', ARGUMENTS), ('usfm', 'chapters', ARGUMENTS), ('numeral', 'in', ARGUMENTS), ('sort', 'by order', ARGUMENTS),
    ('minimum maximum total groupby', 'by', ARGUMENTS), ('column fieldname', 'by command option', ARGUMENTS),
    ('readdata', 'as header types', ARGUMENTS), ('arrowhead', 'head size', ARGUMENTS), ('arrow', 'heads head size', ARGUMENTS),
    ('stepmark', 'from to', TEXT), ('parbox beginminipage', 'pos height inner', ARGUMENTS),
    ('connector', 'route turn radius bend out in loop reach shift gap arrow head size name', ARGUMENTS),
    ('beside', 'at side gap of ' + FRAME, ARGUMENTS), ('contentslist', 'optional', ARGUMENTS), ('carryover', 'level', ARGUMENTS),
    ('contentsentry addcontentsline addlistentry', 'outline', ARGUMENTS),
    ('indexlist', 'group continued levelsep ranges optional', ARGUMENTS), ('group', 'opacity blend', ARGUMENTS),
    ('fade', 'from to center radius focus opacity', ARGUMENTS), ('fadebox', 'opacity toward blend', ARGUMENTS),
    ('beginfloat', 'placement kind', TEXT), ('lineargradient', 'from to', ARGUMENTS), ('radialgradient', 'center radius focus', ARGUMENTS),
    ('hatch', 'angle spacing width color background', ARGUMENTS), ('loadfont', 'style', ARGUMENTS),
    ('readgeojson', 'west south east north width detail only by', ARGUMENTS),
    ('geometry', 'paper paperwidth paperheight margin hmargin vmargin left right inner outer top bottom textwidth width textheight height '
     'headsep footskip bleed innerbleed landscape portrait centering hcentering vcentering twoside marks turnpages binding', TEXT),
    ('arrange', 'signature duplexshift binding rows cols', TEXT), ('includegraphics image', 'width height scale', ARGUMENTS),
    ('usebitmap', 'width height', ARGUMENTS), ('pdfbookmark', 'level', ARGUMENTS), ('hyperlink', 'optional', ARGUMENTS),
    ('code', 'lang notes ' + LINES, ARGUMENTS), ('codefile', 'lang lines region notes ' + LINES, ARGUMENTS),
    ('verbatimfile verbatiminput', 'lines region notes ' + LINES, ARGUMENTS), ('frac', 'rule left right style', ARGUMENTS),
    ('fence', 'size class', ARGUMENTS), ('columns', 'gap balance', ARGUMENTS), ('multicols', 'gap', ARGUMENTS),
    ('shipout', 'label folds', ARGUMENTS), ('closeup', 'stops', ARGUMENTS), ('marginalnote', 'rise above', ARGUMENTS),
    ('textonpath', 'start center end offset', ARGUMENTS), ('subpath', 'from to', ARGUMENTS), ('offsetpath', 'join', ARGUMENTS),
    ('wavyline zigzag coil', 'length turns height ends', ARGUMENTS), ('curlybrace', 'height at', ARGUMENTS), ('grid', 'step', ARGUMENTS),
    ('glyph fontglyph textpath textoutline', 'anchor', ARGUMENTS), ('picture', 'width height minwidth minheight padding cut baseline', ARGUMENTS),
    ('dash', 'offset', ARGUMENTS), ('line circle ellipse arc arcn', 'name', ARGUMENTS), ('rect', 'name radius', ARGUMENTS),
    ('spline', 'name closed tension monotone', ARGUMENTS), ('polygon polyline', 'radius name', ARGUMENTS),
    ('path', 'name radius arrow head size', ARGUMENTS), ('at', 'anchor halo halosize ' + FRAME, ARGUMENTS),
    ('vsplit', 'to minlines room', ARGUMENTS), ('addvspace', 'more', ARGUMENTS), ('rule', 'raise', ARGUMENTS),
    ('vrule hrule', 'width height depth ascent descent', TEXT), ('hline toprule midrule bottomrule', 'thickness', TEXT),
    ('halign vbox vtop', 'to spread', ARGUMENTS), ('hbox', 'to spread within order reported', ARGUMENTS), ('tabular', 'pos width', ARGUMENTS),
    ('longtable', 'pos', ARGUMENTS), ('scale rotate skew reflect', 'about', ARGUMENTS), ('bend', 'origin', ARGUMENTS),
    ('cutout', 'from below for', ARGUMENTS), ('text', 'to', ARGUMENTS),
])
SWITCHES = {
    'readdata': ['header'], 'contentslist': ['optional'], 'contentsentry': ['outline'], 'addcontentsline': ['outline'],
    'addlistentry': ['outline'], 'indexlist': ['optional'], 'hyperlink': ['optional'], 'columns': ['balance'],
    'hbox': ['reported'], 'spline': ['closed', 'monotone'], 'geometry': 'landscape portrait centering hcentering vcentering twoside marks turnpages'.split(),
}
# Options that LaTeX writes without their names, as far as they are given in this order, each in a bracket of its own.
UNNAMED = {
    'parbox': ['pos', 'height', 'inner'], 'pdfbookmark': ['level'], 'hline': ['thickness'], 'toprule': ['thickness'],
    'midrule': ['thickness'], 'bottomrule': ['thickness'], 'tabular': ['pos'], 'longtable': ['pos'], 'codefile': ['lang'], 'code': ['lang'],
    'beginfloat': ['placement'],
}
# Commands whose first arguments are expressions or amounts, and how many of them are.
AMOUNTS = {
    'the': 1, 'kern': 1, 'raise': 1, 'lower': 1, 'vspace': 1, 'hspace': 1, 'opacity': 1, 'rotate': 1, 'linethickness': 1, 'addvspace': 1,
    'penalty': 1, 'numeral': 1, 'atstep': 1,
}
# Commands whose text is set later than where it stands.
LATER = {'addcontentsline', 'addlistentry', 'contentsentry', 'index', 'mark', 'markboth', 'markright', 'carryover'}
NUMBERING = {'arabic', 'roman', 'Roman', 'alph', 'Alph', 'fnsymbol'}
TINTS = {'color', 'textcolor', 'colorbox', 'fcolorbox', 'pagecolor', 'rowcolor', 'cellcolor', 'columncolor'}
# Functions, and how many arguments in braces a call has.
CALLED = {name: count for count, names in {
    1: 'boxparts characters chr isoneline keys last head map maximum minimum numeral oklchof reverse seq size sort tail the total trim upcase '
       'downcase value values widthof words MakeUppercase MakeLowercase usename UseName detokenize arabic roman Roman alph Alph fnsymbol',
    2: 'append cat chunk concat fixed indexof join nth prepend range repeat split',
    3: 'mixcolor oklch put replace rgb slice inkleft inkright'}.items() for name in names.split()}
OF_A_BOX = {'wd', 'ht', 'dp'}
# Commands that no amount goes on with, `width:70\hfil`, as it does with a length, `0.5\gap`.
NO_AMOUNT = set('''hfil hfill hss vfil vfill vss hskip vskip hspace vspace kern penalty par quad qquad hrule vrule rule hbox vbox vtop
    eject clearpage newpage indent noindent hrulefill dotfill color textcolor fi else if ifx cr \\ , ; : ! /'''.split()) | {' '}
# The macros of packages that take as an argument what was an option.
NOW_ARGUMENTS = {'letter', 'wrapfigure', 'wraptable', 'newtheorem', 'glossaryentry', 'newglossaryentry', 'printbibliography'}
# Macros that texish runs. They have a meaning from the beginning.
RUN = {'footline', 'headline', 'longtableclose', 'longtablecontinued', 'longtableopen', 'longtabletobecontinued', 'rubystyle', 'thepage',
       'codenumberstyle', 'verbatimnumberstyle'}
DEFINERS = {'def', 'gdef', 'newcommand', 'renewcommand', 'providecommand'}
RAW_ENVIRONMENTS = {'verbatim', 'code'}
PAPERS = {'letter', 'legal', 'a3', 'a4', 'a5', 'a6', 'executive'}

LETTERS = r'[^\W\d_]+'
WORD = r'[^\W\d]\w*'
UNIT = r'(?:pt|pc|in|cm|mm|bp|dd|cc|sp|em|ex|mu)'
HOLE = '[\ue000-\uf8fe]'  # a character that stands for what is not known of a string of avin
NUMBER = r'(?:\d+\.?\d*|\.\d+|%s+(?:\.\d+)?)' % HOLE
FIRST_HOLE, LAST_HOLE = 0xE000, 0xF8FF  # characters that stand for what is not known of a string of avin
JOIN = chr(LAST_HOLE)  # the one that stands where two strings meet
MOST_LINES = 1 # how many line ends may stand between a command and what belongs to it

# --- the reader ---------------------------------------------------------------------------------------------------------


class Node:
    """A piece of a source: a command `cs`, a `group`, white space `ws`, a comment `com`, text `txt`, or what is read as written, `raw`."""
    __slots__ = ('kind', 'text', 'items', 'at', 'closed')

    def __init__(self, kind, text='', at=0, items=None, closed=True):
        self.kind, self.text, self.at, self.items, self.closed = kind, text, at, items, closed


def group(items, at=0):
    return Node('group', at=at, items=items)


def text(s, at=0):
    return Node('txt', s, at)


def command(name, at=0):
    return Node('cs', name, at)


CONTROL = re.compile(r'\\(%s|.|\Z)' % LETTERS, re.S)
BEFORE_CODE = re.compile(r'(?:\s*(?:\[[^\]\n]*\]|[a-z]+:(?:\{[^{}\n]*\}|[^\s{}\\]+)))*[ \t]*(?=\{)')


def read(s, strict=True, raws=frozenset(RAW_ENVIRONMENTS), base=0):
    """The pieces of a source, with groups as trees. Without `strict` a brace that has no partner stays a character."""
    stack, opened = [[]], []
    i, n, line, code = 0, len(s), 0, -1
    while i < n:
        c = s[i]
        here = stack[-1]
        if c == '\\':
            m = CONTROL.match(s, i)
            here.append(Node('cs', m[1], base + i))
            i = m.end()
            if m[1] == 'verb' and i < n and not s[i].isspace() and s[i] != '}':
                end = s.find(s[i], i + 1)
                if end > 0 and '\n' not in s[i:end]:
                    here.append(Node('raw', s[i:end + 1], base + i))
                    i = end + 1
            elif m[1] == 'code':
                found = BEFORE_CODE.match(s, i)
                code = found.end() if found else -1
        elif c == '{' and i == code:
            depth, j = 1, i + 1
            while j < n and depth:
                depth += (s[j] == '{') - (s[j] == '}')
                j += 1
            code = -1
            if not depth:
                here.append(group([Node('raw', s[i + 1:j - 1], base + i + 1)], base + i))
                i = j
        elif c == '{':
            stack.append([])
            opened.append(i)
            line += 1
            i += 1
        elif c == '}':
            line = max(0, line - 1)
            i += 1
            if len(stack) == 1:
                if strict:
                    raise ValueError(f'{s.count(chr(10), 0, i) + 1}: a brace too many')
                here.append(text('}', base + i - 1))
                continue
            inner = stack.pop()
            outer = stack[-1]
            outer.append(group(inner, base + opened.pop()))
            name = show(inner).strip()
            before = next((x for x in reversed(outer[:-1]) if x.kind != 'ws'), None)
            if name in raws and before and is_cs(before, 'begin'):
                end = re.compile(r'\\end[ \t]*\{[ \t]*%s[ \t]*\}' % re.escape(name)).search(s, i)
                if end:
                    outer.append(Node('raw', s[i:end.start()], base + i))
                    i, line = end.start(), 0
        elif c.isspace():
            m = re.compile(r'\n|[^\S\n]+').match(s, i)
            line = 0 if c == '\n' else line
            here.append(Node('ws', m[0], base + i))
            i = m.end()
        elif s.startswith('//', i) and not re.search(r'[^\W\d_]:/*\Z', s[max(0, i - 9):i]) and not (line and closes(s, i)):
            j = s.find('\n', i)
            j = n if j < 0 else j
            here.append(Node('com', s[i:j], base + i))
            i = j
        else:
            j = max(re.compile(r'/?[^\\{}\s/]*').match(s, i).end(), i + 1)
            if here and here[-1].kind == 'txt' and here[-1].at + len(here[-1].text) == base + i:
                here[-1].text += s[i:j]
            else:
                here.append(text(s[i:j], base + i))
            i = j
    if len(stack) > 1 and strict:
        raise ValueError(f'{s.count(chr(10), 0, opened[-1]) + 1}: a brace is not closed')
    while len(stack) > 1:
        inner = stack.pop()
        stack[-1].append(Node('group', at=base + opened.pop(), items=inner, closed=False))
    return stack[0]


def closes(s, i):
    """Whether a group that is open at `i` ends on the same line."""
    depth = 0
    for c in re.sub(r'\\.', '', s[i:].split('\n', 1)[0]):
        depth += (c == '{') - (c == '}')
        if depth < 0:
            return True
    return False


def show(items):
    out = []
    for node in items:
        if node.kind == 'group':
            out.append('{' + show(node.items) + ('}' if node.closed else ''))
        elif node.kind == 'cs':
            out.append('\\' + node.text)
        else:
            out.append(node.text)
    return ''.join(out)


def is_cs(node, *names):
    return node.kind == 'cs' and (not names or node.text in names)


def blank(node):
    return node.kind in ('ws', 'com')


def is_space(items, i):
    return i < len(items) and items[i].kind == 'ws' and items[i].text != '\n'


def is_group(items, i):
    return i < len(items) and items[i].kind == 'group'


def past(items, i, lines=MOST_LINES):
    """The index after the white space at `i`, or `i` where that has more than `lines` line ends in it."""
    j, ends = i, 0
    while j < len(items) and blank(items[j]):
        ends += items[j].text == '\n'
        if ends > lines:
            return i
        j += 1
    return j


def split_text(items, i, cut):
    """Parts the text at `i` into two after `cut` characters."""
    node = items[i]
    if 0 < cut < len(node.text):
        items[i:i + 1] = [text(node.text[:cut], node.at), text(node.text[cut:], node.at + cut)]


def partner(s, i):
    """The index of what closes the bracket, brace or parenthesis at `i`, or None. A parenthesis without its partner counts for nothing."""
    pairs, stack = {'(': ')', '[': ']', '{': '}'}, []
    while i < len(s):
        c = s[i]
        if c == '\\':
            i += 1
        elif c in pairs:
            stack.append(c)
        elif c in ')]}':
            while len(stack) > 1 and stack[-1] == '(' and c != ')':
                stack.pop()
            if pairs[stack[-1]] == c:
                stack.pop()
                if not stack:
                    return i
            elif c != ')':
                return None
        i += 1
    return None


def parted(s):
    """`s` at its commas that stand in no braces, parentheses, brackets or formula."""
    out, start, i = [], 0, 0
    while i < len(s):
        c = s[i]
        if c == '\\':
            i += 1
        elif c == '$' and s.find('$', i + 1) > 0:
            i = s.find('$', i + 1)
        elif c in '{[(':
            i = partner(s, i) or i
        elif c == ',':
            out.append(s[start:i])
            start = i + 1
        i += 1
    return out + [s[start:]]


def bare(s):
    """`s` without the white space around it, and without braces around the whole of it."""
    s = s.strip()
    return s[1:-1] if s.startswith('{') and partner(s, 0) == len(s) - 1 else s


def typed(fields):
    """The types of the `fields` of a file of data, `sold=number, opened=date`, whatever stands between a field and its type."""
    return re.sub(r'\s*:\s*(?=(?:number|text|truth|date)\s*(?:,|$))', '=', fields)


def held(value, names=()):
    """The value of an option as it stands in brackets: in braces only where it would be misread without."""
    plain = re.sub(r'\\.', '', value)
    is_misread = (
        not value or value != value.strip() or value.startswith('{') and partner(value, 0) == len(value) - 1 or len(parted(value)) > 1
        or any(plain.count(a) != plain.count(b) for a, b in ('[]', '()')) or '//' in plain or '\n' in plain
        or any(re.search(r'(?<![\w\\])%s\s*[:=]' % re.escape(name), plain) for name in names))
    return '{' + value + '}' if is_misread else value


# --- what is defined ----------------------------------------------------------------------------------------------------


class Param:
    """A parameter: `kind` is arg, opt, raw, address or star. A call gives an option by `call`, and the body names it by `name`."""

    def __init__(self, name, kind, value=False, default='', call=None, is_called_switch=False):
        self.name, self.kind, self.value, self.default, self.call = name, kind, value, default, call or name
        self.is_called_switch = is_called_switch

    @property
    def is_switch(self):
        return self.kind == 'opt' and (self.is_called_switch or self.default.strip() in ('on', 'off', 'true', 'false'))

    def listed(self):
        """As it stands in the list of a \\newcommand."""
        if self.kind == 'star':
            return '*'
        if self.kind in ('raw', 'address'):
            return f'{self.name}: {"verbatim" if self.kind == "raw" else "address"}'
        if self.kind == 'arg':
            return self.name + (': value' if self.value else '')
        name = self.name if self.call == self.name else f'{self.call} {self.name}'
        default = held(self.default) if self.default else ''
        if self.is_called_switch:
            return f'{name}: switch = {default}'
        return f'{name}: value = {default or "{}"}' if self.value else f'{name}={default}'


class Macro:
    def __init__(self, params):
        self.params = params
        self.options = [p.call for p in params if p.kind == 'opt']
        self.switches = [p.call for p in params if p.is_switch]


def old_params(header):
    """The parameters that stand one after another in `header`, each with the white space before it, or None where it is something else."""
    found, i = [], 0
    while header[i:].strip():
        space = re.compile(r'\s*').match(header, i)
        i = space.end()
        if header[i] == '[':
            end = partner(header, i)
            m = end and re.match(r'\s*(%s)(?:\s+(%s))?\s*(?:([:=])(.*))?\Z' % (WORD, WORD), header[i + 1:end], re.S)
            if not m:
                return None
            i = end + 1
            found.append((space[0], Param(m[2] or m[1], 'opt', m[3] == '=', bare(m[4] or ''), m[1])))
            continue
        m = re.compile(r'(\*)|<\s*(%s)\s*(=?)\s*>|(%s)(=?)' % (WORD, WORD)).match(header, i)
        if not m:
            return None
        i = m.end()
        if m[1]:
            param = Param('star', 'star')
        elif m[2]:
            param = Param(m[2], 'address' if m[3] else 'raw')
        else:
            param = Param(m[4], 'arg', bool(m[5]))
        found.append((space[0], param))
    return found


def new_params(inside, second=None):
    """The parameters that the brackets of a \\newcommand list, or as many as they say."""
    if inside.strip().isdigit():
        params = [Param('#' + str(k + 1), 'arg') for k in range(int(inside))]
        if second is not None and params:
            params[0] = Param('#1', 'opt', default=bare(second))
        return params
    params = []
    for piece in parted(re.sub(r'(?m)//.*$', '', inside)):
        piece = piece.strip()
        if piece == '*':
            params.append(Param('star', 'star'))
        m = re.match(r'(%s)(?:\s+(%s))?\s*(?::\s*(value|switch|verbatim|address)\s*)?(?:(=)(.*))?\Z' % (WORD, WORD), piece, re.S)
        if m:
            kind = 'opt' if m[4] else {'verbatim': 'raw', 'address': 'address'}.get(m[3], 'arg')
            params.append(Param(m[2] or m[1], kind, m[3] == 'value', bare(m[5] or ''), m[1], m[3] == 'switch'))
    return params


class Scope:
    """What a group, the code of a macro or a whole document has given a name: `names` says for each that it is a `macro`, a `param` or a
    `variable`, or `maybe` where it is not sure that it has a meaning. `twice` are those that a loop defines more than once."""

    def __init__(self, kind, params=(), owner=None):
        self.kind, self.owner = kind, owner
        self.names = {p.name: 'param' for p in params}
        self.macros = {}
        self.twice = set()


class Learned:
    """What a file defines: `names` as in a [Scope], `macros` and `environments` with their parameters, `inner` for the macros that are
    defined in the code of others, `effects` for what a macro defines around itself, and `free` for the names that macros read and are not
    theirs. `inputs` are the files that it reads, each with the names that there are then."""

    def __init__(self):
        self.names, self.macros, self.environments, self.inner, self.effects, self.inputs = {}, {}, {}, {}, {}, {}
        self.packages, self.raws = set(), set()
        self.doubtful = set()  # names that a macro may have defined before the file does
        self.free = collections.defaultdict(set)

    def take(self, other, with_free=False):
        for mine, theirs in ((self.names, other.names), (self.macros, other.macros), (self.environments, other.environments),
                             (self.inner, other.inner), (self.effects, other.effects)):
            mine.update(theirs)
        self.packages |= other.packages
        self.raws |= other.raws
        self.doubtful |= other.doubtful
        if with_free:
            for name, owners in other.free.items():
                self.free[name] |= owners


def contents(path):
    with open(path, encoding='utf-8') as file:
        return file.read()


def engine_names():
    """The commands of texish, from the page that lists them all."""
    page = contents(os.path.join(HERE, 'docs', 'reference', 'commands.md'))
    commands = ''.join(page.split(f'\n## {part}\n')[1].split('\n## ')[0] for part in ('Commands', 'Settings that are macros'))
    return set(re.findall(r'\[`+ ?\\([A-Za-z]+|[^A-Za-z])', commands)) | RUN


class Skip(Exception):
    """The construct at hand stays as it is, for the reason given."""


# --- the conversion -----------------------------------------------------------------------------------------------------


class Converter:
    engine = None

    def __init__(self, options=(), packages=(), known=None, reading=(), given=None):
        self.lets = set()
        self.options = set(options)
        self.given = given or {}  # the files that are converted together, by their names, the packages among them
        self.folders = [os.path.abspath(p) for p in packages]
        self.known = {} if known is None else known  # path: Learned
        self.reading = list(reading)
        self.cut = set()  # the files that were not read again, since they are being read
        Converter.engine = Converter.engine or engine_names()
        self.notes, self.quiet = [], 0
        self.path, self.place = '', lambda at: 0
        self.scopes, self.learned, self.here = [Scope('document')], Learned(), Learned()
        self.fragment, self.beside = False, {}  # names that what stands beside this source defines, as in a test
        self.branches, self.switches = [], [[]]
        self.expression = self.later = False
        self.reach, self.mine = None, set()

    def note(self, at, why):
        found = (self.path, self.place(at), why)
        if not self.quiet and found not in self.notes:
            self.notes.append(found)

    # --- names

    @property
    def package(self):
        name = os.path.basename(self.path)
        return name[:-7] if name.endswith('.texish') else ''

    def has(self, package):
        return package in self.learned.packages or package in self.here.packages or package == self.package

    def newer(self, name, is_setting=False):
        """The name that a command, a setting or an environment of a package has now. A parameter keeps its own."""
        if any(s.names.get(name) in ('param', 'variable') for s in self.scopes):
            return name
        # another package may use what `document` has, and leave it to the one who writes to load that
        if name in DOCUMENT and (self.has('document') or self.package):
            return DOCUMENT[name]
        for package, (names, _) in PACKAGES.items():
            if name in names and self.has(package) and not is_setting and not self.is_behind(package, name, names[name]):
                return names[name]
        return name

    def is_behind(self, package, name, new, option=None):
        """Whether a package has the older name still, of a command or of an option of one, and is not converted now: then what uses it has
        that too."""
        own = self.given.get(package)
        if own and self.definition_in(contents(own), name):
            return False
        path = self.package_path(package)
        source = contents(path) if path else ''
        if option is None:
            return bool(self.definition_in(source, name)) and not self.definition_in(source, new)
        written = self.definition_in(source, name)
        return any(re.search(r'[\[,\s]%s\s*[:=]' % option, header) for header in written) and not any(
            re.search(r'[\[,\s]%s\s*[:=]' % new, header) for header in written)

    @staticmethod
    def definition_in(source, name):
        """The parameters of each definition of the macro `name`, on the line of it."""
        return re.findall(r'\\(?:def[ ]+|(?:new|renew|provide)command[ ]*\{?\\)%s(?![^\W\d_])(.*)' % name, source)

    def option_now(self, name, option):
        """The name that an option of a command of a package has now."""
        return next((new[name, option] for package, (_, new) in PACKAGES.items()
                     if self.has(package) and (name, option) in new and not self.is_behind(package, name, new[name, option], option)), option)

    def frame(self):
        """The index of the scope with which the code of the innermost macro begins, 0 for that of a document."""
        return next((i for i in range(len(self.scopes) - 1, 0, -1) if self.scopes[i].kind == 'macro'), 0)

    def kind_of(self, name):
        """What `name` is by the definitions around: `macro`, `param`, `variable`, `maybe` or None."""
        name = self.newer(name)
        return next((s.names[name] for s in reversed(self.scopes) if name in s.names), None)

    def is_value(self, name):
        return self.kind_of(name) in ('param', 'variable')

    def is_own(self, name):
        """Whether the source has a macro of its own by the name of a command of texish."""
        return self.kind_of(name) in ('macro', 'maybe') and self.newer(name) == name

    def standing(self, name, reach=None):
        """Whether a definition of `name` finds a meaning of it: 'yes', 'no' or 'maybe'."""
        name = self.newer(name)
        start = self.frame()
        for scope in reversed(self.scopes[start:]):
            if name in scope.twice or scope.names.get(name) == 'maybe':
                return 'maybe'
            if name in scope.names:
                return 'yes'
        if name in self.engine:
            return 'yes'
        if not start:
            return 'yes' if name in self.beside else 'no'
        if not reach:
            return 'no'
        for scope in reversed(self.scopes[:start]):
            if name in scope.names:
                return 'yes' if scope.names[name] in ('macro', 'variable') else 'maybe'
        return 'yes' if self.learned.names.get(name) in ('macro', 'variable') and name not in self.learned.doubtful else 'maybe'

    def define(self, name, reach=None, what='macro', macro=None):
        name = self.newer(name, what == 'variable')
        if macro:
            self.here.inner[name] = macro
        start, scope = self.frame(), self.scopes[-1]
        if start and reach:
            owner = self.scopes[start].owner
            if owner and self.kind_of(name) != 'param':
                self.here.effects.setdefault(owner, {})[name] = what
        elif not start and reach == 'global':
            scope = self.scopes[0]
        elif not start and reach == 'keep':
            scope = self.scopes[max(0, len(self.scopes) - 2)]
        if scope is self.scopes[0] and what == 'macro' and name not in scope.names and name not in self.engine:
            self.mine.add(name)
        scope.names[name] = what
        scope.macros.pop(name, None)
        if macro:
            scope.macros[name] = macro

    def macro(self, name):
        """The macro that `name` is, or None. One that is defined later in the file or in the code of another macro counts too."""
        name = self.newer(name)
        for scope in reversed(self.scopes):
            if name in scope.names:
                if scope.names[name] in ('param', 'variable'):
                    return None
                if name in scope.macros:
                    return scope.macros[name]
        return next((d[name] for d in (self.learned.macros, self.here.inner, self.learned.inner) if name in d), None)

    def is_defined_outright(self, name):
        """Whether the macro of the name takes the place of a command of the engine everywhere, and not in the code of another alone."""
        name = self.newer(name)
        return any(name in s.macros for s in self.scopes) or name in self.learned.macros

    def happened(self, name):
        """What the macro `name` defines around itself may be there after it is called."""
        name = self.newer(name)
        for other, what in (self.here.effects.get(name) or self.learned.effects.get(name) or {}).items():
            if self.standing(other) == 'no':
                self.scopes[-1].names[other] = 'variable' if what == 'variable' else 'maybe'

    def free_to_use(self, new, node):
        """Fails where a parameter or a variable has the name that a command is to have."""
        if self.is_value(new):
            raise Skip(f'\\{node.text} would be \\{new}, which is a parameter or a variable here; give that another name')

    # --- files

    def convert(self, source, path='', learned=None, strict=True, start=None, known_packages=()):
        """`source` in the new form. It is read twice: what it defines may be used before the definition."""
        self.path = path
        found = learned or Learned()
        found.packages |= set(known_packages)
        raws = RAW_ENVIRONMENTS | set(re.findall(r'\\newrawenvironment\s*\{?\s*(%s)' % LETTERS, source)) | found.raws
        for names in re.findall(r'\\use(?:package)?\s*\{([^{}]*)\}', source):
            for name in names.split(','):
                raws |= self.analysed(self.package_path(name.strip())).raws
        self.flags, self.mixed = self.switch_variables(source)
        self.quiet += 1
        first = self.pass_over(source, found, strict, raws, start)[1]
        self.quiet -= 1
        out, self.last = self.pass_over(source, first, strict, raws, start)
        # in an expression they are a text in quotes, `readdata("lines.csv", types: "opened=date")`
        out = re.sub(r'''(\btypes:\s*(["']))([^"'\n]*)(?=\2)''', lambda m: m[1] + typed(m[3]), out)
        return self.in_comments(out) if strict else out

    @staticmethod
    def switch_variables(source):
        """The variables that are given to a switch of a command: those that are nothing else than that, and those that are."""
        given = r'(?<![\w\\])(?:%s)\s*[:=]\s*\\' % '|'.join(sorted({n for names in SWITCHES.values() for n in names}))
        flags, mixed = set(), set()
        for name in set(re.findall(given + '(%s)' % LETTERS, source)):
            uses = len(re.findall(r'(?<![^\W\d_])%s(?![^\W\d_])' % name, source))
            sets = len(re.findall(r'\\set\s*\\?%s\s*\{\s*(?:on|off|true|false)\s*\}' % name, source))
            options = len(re.findall(given + r'%s(?![^\W\d_])' % name, source))
            if sets:
                (flags if uses == sets + options else mixed).add(name)
        return flags, mixed

    def pass_over(self, source, learned, strict, raws, start):
        self.scopes, self.learned, self.here = [Scope('document')], learned, Learned()
        self.branches, self.switches, self.reach = [], [[]], None
        self.mine = set()  # the macros that this source has defined first
        self.lets = set()  # the names that \let has given a meaning
        self.scopes[0].names.update(start or {})
        out = show(self.run(read(source, strict, raws)))
        done = Learned()
        done.take(learned)
        done.take(self.here, with_free=True)
        done.names.update(self.scopes[0].names)
        done.macros.update(self.scopes[0].macros)
        done.inputs = self.here.inputs
        done.raws = raws - RAW_ENVIRONMENTS
        return out, done

    def analysed(self, path):
        """What the file defines."""
        path = os.path.realpath(path) if path else None
        if not path or path in self.reading:
            self.cut |= {path} if path else set()
            return Learned()
        if path in self.known:
            return self.known[path]
        try:
            source = contents(path)
        except (OSError, UnicodeDecodeError):
            return self.known.setdefault(path, Learned())
        inner = Converter((), self.folders, self.known, self.reading + [path], self.given)
        inner.quiet = 1
        inner.convert(source, path, strict=False)
        # what was read without a file that is being read around it is not all there is, and holds only here
        cut = inner.cut - {path}
        self.cut |= cut
        if not cut:
            self.known[path] = inner.last
        return inner.last

    def package_path(self, name):
        beside = [os.path.dirname(os.path.abspath(p)) for p in [self.path] + self.reading[::-1] if p]
        for folder in self.folders + [os.path.join(b, 'packages') for b in beside] + beside + [os.path.join(HERE, 'packages')]:
            path = os.path.join(folder, name + '.texish')
            if os.path.isfile(path):
                return path
        return None

    def file_path(self, name):
        """The file that a document reads by `name`, beside it or in a folder around it."""
        for path in [self.path] + self.reading[::-1]:
            folder = os.path.dirname(os.path.abspath(path)) if path else None
            for _ in range(4 if folder else 0):
                for named in (name, name + '.texish'):
                    if os.path.isfile(os.path.join(folder, named)):
                        return os.path.realpath(os.path.join(folder, named))
                folder = os.path.dirname(folder)
        return None

    def load(self, learned):
        self.scopes[0].names.update(learned.names)
        self.scopes[0].macros.update(learned.macros)
        for name in learned.names:
            if name not in learned.macros:
                self.scopes[0].macros.pop(name, None)
        found = Learned()
        found.take(learned)
        found.names, found.macros = {}, {}
        self.here.take(found)

    # --- comments and code in words

    def in_comments(self, source):
        """The code in the comments. Those on lines one after another are read together."""
        lines, i = source.split('\n'), 0
        comment = re.compile(r'(\s*//)(.*)$')
        while i < len(lines):
            marks = []
            while i + len(marks) < len(lines) and comment.match(lines[i + len(marks)]):
                marks.append(comment.match(lines[i + len(marks)]))
            if marks:
                turned = self.in_words('\n'.join(m[2] for m in marks)).split('\n')
                if len(turned) == len(marks):
                    lines[i:i + len(marks)] = [m[1] + t for m, t in zip(marks, turned)]
                i += len(marks)
            else:
                i += 1
        return '\n'.join(lines)

    def in_words(self, words):
        """Words about texish with code in them. What is defined at the end of the source is known, and nothing is listed."""
        if '\\' not in words:
            return words
        kept = self.scopes, self.here, self.branches, self.fragment, self.learned
        self.scopes = [Scope('document')]
        self.scopes[0].names = {name: 'macro' if what == 'maybe' else what for name, what in {**self.learned.names, **kept[0][0].names}.items()}
        self.scopes[0].macros = dict(kept[0][0].macros)
        self.here, self.branches, self.fragment = Learned(), [], True
        self.here.packages |= kept[1].packages
        self.quiet += 1
        try:
            return show(self.run(read(words, strict=False)))
        finally:
            self.quiet -= 1
            self.scopes, self.here, self.branches, self.fragment, self.learned = kept

    # --- the walk

    def run(self, items, expression=False):
        was, self.expression = self.expression, expression
        if expression and self.switches[-1]:
            items = self.asked(items)
        out, i, items, depth = [], 0, list(items), len(self.branches)
        while i < len(items):
            node = items[i]
            if node.kind == 'cs':
                try:
                    new, i = self.command(items, i)
                except Skip as why:
                    self.note(node.at, str(why))
                    new, i = [node], i + 1
                out += new
            else:
                if node.kind == 'group':
                    node = self.grouped(node, expression)
                elif node.kind == 'txt':
                    if re.search(r'\\(textbackslash|chr\{92\})(\{\})?\Z', show(out[-2:])):
                        named = re.match(LETTERS, node.text)
                        now = named and (NAMES.get(named[0]) or OWN.get(named[0]) or self.newer(named[0]))
                        if named and now != named[0]:
                            self.note(node.at, f'the text names the command \\{named[0]}, which is \\{now} now')
                    node = text(self.words(node), node.at)
                out.append(node)
                i += 1
        del self.branches[depth:]
        self.expression = was
        return out

    def grouped(self, node, expression=False):
        depth = len(self.scopes)
        self.scopes.append(Scope('group'))
        inner = self.run(node.items, expression)
        del self.scopes[depth:]
        return Node('group', at=node.at, items=inner, closed=node.closed)

    def words(self, node):
        s = node.text
        for old, new in FUNCTIONS.items():
            s = re.sub(r'(?<![\w\\.])%s\(' % old, new + '(', s)
        if self.has('document') or self.package:
            s = DOCUMENT_WORDS.sub(lambda m: self.newer(m[0]), s)
        for name, counter in (('pageno', 'page'), ('footnoteno', 'footnote')):
            word = r'(?<![\w\\."])%s(?!\w)' % name
            if self.expression and re.search(word, s):
                s = re.sub(word, f'value("{counter}")', s)
                if self.later:
                    self.note(node.at, f'{name} in a text that is set later: value("{counter}") is asked then')
            elif re.search(word, s):
                self.note(node.at, f'the setting {name} is the counter {counter} now')
        return s

    def asked(self, items):
        """An expression with the comparisons of a switch with "on" and "off" as the switch itself."""
        turned = s = show(items)
        for name in self.switches[-1]:
            turned = re.sub(COMPARED % (name, name, name), lambda m: name if (m[1] == '=') == (m[2] == 'on') else f'not {name}', turned)
        return read(turned, strict=False, base=items[0].at if items else 0) if turned != s else items

    def command(self, items, i):
        """What stands for the command at `i` and what belongs to it, with the index after that."""
        node = items[i]
        name = node.text
        kind = self.kind_of(name)
        if name in NAMED and kind is None:
            self.brace_name(items, i + 1)
        if name in ('pageno', 'footnoteno') and kind in (None, 'variable'):
            return self.page_number(items, i)
        if kind in ('param', 'variable'):
            if kind == 'variable' and name in TAKEN and not self.frame():
                self.note(node.at, f'\\{name} is a command of texish now, and no more the variable {name}; give that another name')
            if kind == 'variable':
                self.not_sure(items, i, 'a variable')
            return [command(self.newer(name), node.at)], i + 1
        if name in self.lets and self.is_own(name):
            self.not_sure(items, i, 'given a meaning by \\let')
        if name.isalpha() and not (self.is_own(name) and name not in RUN):
            rule = getattr(self, 'do_' + name, None)
            if rule:
                return rule(items, i)
            if 'typefaces' in self.options and name in FACES:
                return FACES[name](self, items, i)
            if name in TINTS:
                return self.tint(items, i)
            if name in NUMBERING:
                return self.numbering(items, i)
        macro = self.macro(name)
        if macro or name in OPTIONS and not self.is_own(name):
            self.happened(name)
            return self.call(items, i, name, macro)
        if name in NAMES and not self.is_own(name):
            return self.renamed(items, i)
        return self.with_amounts(items, i, command(self.newer(name), node.at))

    def brace_name(self, items, i):
        """Puts the parameter or variable that comes next, and stands for a name, in braces."""
        k = past(items, i, 0)
        if k < len(items) and items[k].kind == 'cs' and self.is_value(items[k].text):
            items[i:k + 1] = [group([items[k]], items[k].at)]

    def not_sure(self, items, i, what):
        """Lists a call by the name of a command that has changed, where the name is something of the document's own."""
        name = items[i].text
        k = past(items, i + 1, 0)
        if name in NAMES and is_group(items, k):
            self.note(items[i].at, f'\\{name} is {what} here, and stays; if texish\'s is meant, it is \\{NAMES[name]}')
        elif name in OWN and (is_group(items, k) or name in ('def', 'gdef')):
            self.note(items[i].at, f'\\{name} is {what} here, and stays; if texish\'s is meant, it is \\{OWN[name]}')

    def renamed(self, items, i):
        node, new = items[i], NAMES[items[i].text]
        i += 1
        if i < len(items) and items[i].kind == 'txt' and is_hole(items[i].text[0]):
            raise Skip(f'\\{node.text} goes on with what is put in there')
        self.free_to_use(new, node)
        k = past(items, i)
        if k < len(items) and items[k].kind == 'txt' and items[k].text[0] == '[' and new not in ('clearpage', 'em', '-', '/', 'languagename'):
            self.note(node.at, f'\\{new} takes no brackets, and a [ where its argument is wanted is an error; the bracket itself is {{[}}')
        if not new.isalpha():
            # the white space after a word belongs to it, and stands for itself after a sign
            if is_space(items, i):
                i += 1
            elif is_group(items, i) and not items[i].items:
                i += 1
        return [command(new, node.at)], i

    def with_amounts(self, items, i, node):
        """A command with those of its arguments that are expressions, or that are set later."""
        out, j = [node], i + 1
        if node.text in LATER:
            while j < len(items) and (is_group(items, past(items, j, 0)) or blank(items[j]) and is_group(items, j + 1)):
                j += 1
            was, self.later = self.later, True
            out += self.run(items[i + 1:j])
            self.later = was
            return out, j
        for _ in range(AMOUNTS.get(node.text, 0)):
            k = past(items, j)
            if is_group(items, k):
                out += items[j:k] + [self.grouped(items[k], True)]
                j = k + 1
            elif node.text == 'the' and k < len(items) and is_cs(items[k], 'pageno', 'footnoteno') and not self.kind_of(items[k].text):
                return [command('arabic', node.at), self.page_number(items, k)[0][1]], self.page_number(items, k)[1]
            else:
                break
        return out, j

    def page_number(self, items, i):
        node, j = items[i], i + 1
        counter = 'page' if node.text == 'pageno' else 'footnote'
        if self.later:
            self.note(node.at, f'\\{node.text} in a text that is set later: \\value{{{counter}}} is asked then')
        if is_group(items, j) and not items[j].items:
            j += 1
        return [command('value', node.at), group([text(counter)])], j

    # --- options

    def value_at(self, items, i, runs):
        """The value of an option with a colon that begins at `i`, the index after it, and whether it was a group. A command that `runs` there
        takes its arguments."""
        node, j = items[i], i + 1
        if node.kind == 'group':
            return node.items, j, True
        if node.kind == 'txt':
            if re.fullmatch(r'[+-]*%s?' % NUMBER, node.text) and j < len(items) and items[j].kind in ('cs', 'group') and (
                    items[j].kind == 'cs' and items[j].text not in NO_AMOUNT or items[j].kind == 'group' and not node.text[-1:].isdigit()):
                value, j, was_group = self.value_at(items, j, runs)
                return [node] + ([group(value)] if was_group else value), j, False
            return [node], j, False
        if node.kind != 'cs':
            return [], i, False
        if node.text == 'if':
            depth = 1
            while j < len(items) and depth:
                depth += is_cs(items[j], 'if', 'ifx') - is_cs(items[j], 'fi')
                j += 1
            return items[i:j], j, False
        if node.text in OF_A_BOX and past(items, j, 0) < len(items) and items[past(items, j, 0)].kind == 'txt':
            j = past(items, j, 0) + 1
            return items[i:j], j, False
        macro = self.macro(node.text) if runs else None
        count = sum(p.kind == 'arg' for p in macro.params) if macro else CALLED.get(node.text, 0) if self.kind_of(node.text) is None else 0
        while count and is_group(items, j):
            j, count = j + 1, count - 1
        if j < len(items) and items[j].kind == 'txt':
            m = re.match(r'(?:\[[^\[\]]*\]|\.%s)+' % WORD, items[j].text)
            if m:
                split_text(items, j, m.end())
                j += 1
        return items[i:j], j, False

    def bracket(self, items, k):
        """What is in the brackets that open with the text at `k`, and the index after them. What comes after the `]` is parted from it."""
        s = ''
        for j in range(k, len(items)):
            before = len(s)
            s += show([items[j]])
            if items[j].kind == 'ws' and re.search(r'\n[^\S\n]*\n\Z', s):
                return None
            if items[j].kind == 'txt' and ']' in items[j].text:
                end = partner(s, 0)
                if end is not None:
                    split_text(items, j, end + 1 - before)
                    return s[1:end], j + 1
        return None

    def options_in(self, inside, names, at):
        """The options that stand in brackets, as [Option]s. An old one has a colon, or a space before it in place of a comma."""
        pieces = parted(inside)
        begun = [re.match(r'\s*(%s)\s*([:=])' % WORD, p) for p in pieces]
        is_old = any(m and m[2] == ':' and m[1] in names for m in begun) and (begun[0] is None or begun[0][1] in names)
        out = []
        for n, (piece, m) in enumerate(zip(pieces, begun)):
            gap = re.match(r'\s*', piece)[0]
            if not m or m[1] not in names:
                if n and not piece.strip() and n == len(pieces) - 1:
                    continue
                if out and piece.strip() not in names:
                    out[-1].value += read(',' + piece.rstrip(), strict=False, base=at)
                else:
                    word = piece.strip() if piece.strip() in names else None
                    out.append(Option(word, None if word else read(bare(piece), strict=False, base=at), gap, at))
                continue
            name, sign, rest = m[1], m[2], piece[m.end():]
            while is_old:
                more = next((x for x in re.finditer(r'\s+(%s)\s*([:=])' % WORD, rest) if x[1] in names and all(
                    rest[:x.start()].count(a) == rest[:x.start()].count(b) for a, b in ('{}', '()'))), None)
                if not more:
                    break
                out.append(Option(name, read(bare(rest[:more.start()]), strict=False, base=at), gap, at, True))
                name, sign, rest, gap = more[1], ':', rest[more.end():], ' '
            out.append(Option(name, read(bare(rest), strict=False, base=at), gap, at, sign == ':'))
        return out

    def gather(self, items, i, names, after, runs):
        """The options that begin at `i`, the index after them, how many brackets they stand in, and whether the last ended with a group."""
        found, brackets, j, ended = [], 0, i, False
        while True:
            k = past(items, j)
            if k >= len(items) or items[k].kind != 'txt':
                break
            node, gap = items[k], show(items[j:k])
            m = re.match(r'(%s):(?!//)' % WORD, node.text)
            if m and m[1] in names and not ('\n' in gap and after == TEXT and not found and names != OPTIONS['geometry'][0]):
                at = k + 1
                if m.end() == len(node.text):
                    at = at if self.fragment else past(items, at, 0)
                    if at >= len(items) or blank(items[at]):
                        break
                else:
                    split_text(items, k, m.end())
                value, j, ended = self.value_at(items, at, runs)
                if any(x.kind == 'group' and not x.closed for x in items[at:j]):
                    raise Skip(f'{m[1]}: has braces that do not end in this string')
                found.append(Option(m[1], value, gap, node.at, True))
            elif node.text[0] == '[' and not (gap and after == TEXT and (ended if found else i and not is_cs(items[i - 1]))):
                closed = self.bracket(items, k)
                if not closed:
                    break
                inside, j = closed
                found += self.options_in(inside, names, node.at)
                brackets, ended = brackets + 1, True
            else:
                break
        return found, j, brackets, ended

    def call(self, items, i, name, macro, begins=None):
        """A command, a macro or, with `begins`, the \\begin of an environment: its options, and the arguments of a macro."""
        node, j = items[i], i + 1
        head = begins or [command(NAMES.get(name, name) if not macro and not self.is_own(name) else self.newer(name), node.at)]
        if not begins and head[0].text != name and not macro:
            self.free_to_use(head[0].text, node)
        names, after, switches = [], ARGUMENTS, []
        is_engine = name in OPTIONS and not (macro and self.is_defined_outright(name))
        if is_engine:
            names, after = OPTIONS[name]
            switches = SWITCHES.get(name, [])
        params = macro.params if macro else []
        if macro:
            older = [option for _, new in PACKAGES.values() for (named, option), now in new.items() if named == name and now in macro.options]
            names = list(dict.fromkeys(macro.options + list(names) + older))
            switches = list(dict.fromkeys(macro.switches + list(switches)))
            if not any(p.kind in ('arg', 'raw', 'address') for p in params):
                after = TEXT
        if params and params[0].kind == 'star' and j < len(items) and items[j].kind == 'txt' and items[j].text[0] == '*':
            split_text(items, j, 1)
            head.append(items[j])
            j += 1
        needed = [p.call for p in params if p.kind == 'arg']
        known = names + [n for n in needed if n not in names and name in NOW_ARGUMENTS]
        found, end, brackets, ended = self.gather(items, j, known, after, is_engine)
        moved = [o for o in found if o.name in needed and o.name not in names]
        found = [o for o in found if o not in moved]
        out = head + self.in_brackets(items, j, end, name, macro if not is_engine else None, found, names, switches, brackets, bool(moved))
        if found or moved:
            is_last = not any(p.kind != 'opt' and p.call not in [o.name for o in moved] for p in params)
            self.drop_space(items, end, TEXT if moved and is_last else after, ended)
        j = end
        if moved:
            out += self.moved_arguments(name, macro, moved)
            params = [p for p in params if p.kind != 'arg' or p.call not in [o.name for o in moved]]
        if macro and not is_engine:
            return self.arguments(items, j, params, out, name, names, switches)
        if begins:
            return out, j
        rest, j = self.with_amounts(items, j - 1, command(name))
        return out + rest[1:], j

    def moved_arguments(self, name, macro, moved):
        """The arguments of a macro that a call gives by name, as an option, since they were one."""
        values = {o.name: show(self.run(o.value)) for o in moved}
        if name in ('wrapfigure', 'wraptable') and 'side' in [p.call for p in macro.params]:
            values['side'] = {'left': 'l', 'right': 'r'}.get(values.get('side', 'right').strip(), values.get('side'))
            if 'width' not in values:
                raise Skip(f'\\begin{{{name}}} has no width:, which is an argument now')
        needed = [p for p in macro.params if p.kind == 'arg']
        order = [p.call for p in needed if p.call in values]
        if order != [p.call for p in needed][:len(order)]:
            raise Skip(f'\\{name} gives {", ".join(order)} by name, which are arguments now')
        return [group([text(values[n])]) for n in order]

    def in_brackets(self, items, start, end, name, macro, found, names, switches, brackets, was_moved):
        """The options in brackets, or as they stand where nothing about them changes."""
        if start == end or not found and was_moved:
            return []
        turned, is_new = [], was_moved
        for option in found:
            param = next((p for p in macro.params if p.call == option.name), None) if macro else None
            value = None if option.value is None else show(self.run(option.value, param.value if param else not macro))
            now = self.option_now(name, option.name)
            word = value.strip() if value is not None else ''
            if option.name in switches and word in ('on', 'true') and (word == 'on' or option.is_old):
                value = None
            elif option.name in switches and word == 'off':
                value = 'false'
            elif word in ('on', 'off') and option.name and macro:
                self.note(option.at, f'\\{name}: {option.name}={word}, but {option.name} is not declared as a switch, with true or false')
            is_new |= option.is_old or now != option.name or value != (None if option.value is None else show(option.value))
            if now == 'by' and option.is_old:
                value = self.keyed(value)
            elif name == 'readdata' and now == 'types' and value is not None:
                was, value = bare(value), '{' + typed(bare(value)) + '}'
                is_new |= value != '{' + was + '}'
            turned.append(Option(now, value, option.gap, option.at))
        if not is_new:
            return items[start:end]
        lead, turned = self.unnamed(name if not macro else '', turned) if any(o.is_old for o in found) else ('', turned)
        if brackets > 1 and len(turned) > 1 and all(o.name is None for o in turned):
            return [text(''.join('[' + held(o.value, names) + ']' for o in turned), items[start].at)]
        if any(o.is_old for o in found) and [o.name for o in turned].count(None) == 1 and turned[0].name is not None:
            # what has no name comes first, and is the first option; where that is given by its name, it is the next one that is not
            given, defined = [o.name for o in found], self.macro(name)
            free = [n for n in (defined.options if defined else []) if n not in given]
            if defined and defined.options and defined.options[0] in given and free:
                next(o for o in turned if o.name is None).name = free[0]
            turned.sort(key=lambda o: o.name is not None)
        shown = ''
        for n, option in enumerate(turned):
            separator = '' if not n else ',' + option.gap if '\n' in option.gap else ', '
            is_key = (option.name == 'by' and re.fullmatch(r'\{\\\w+\}', option.value or '')
                      or name == 'readdata' and option.name == 'types' and option.value is not None)
            value = option.value if option.value is None or is_key else held(option.value, names)
            shown += separator + (option.name if value is None else value if option.name is None else f'{option.name}={value}')
        return [text(lead + ('[' + shown + ']' if turned else ''), items[start].at)]

    def keyed(self, value):
        """The keys that `by` says, each parameter among them in braces: brackets have what was given for it, whose words would be keys of their own."""
        words = value.split()
        is_given = lambda word: re.fullmatch(r'\\[A-Za-z]+', word) and self.kind_of(word[1:]) == 'param'
        if not all(is_given(word) or re.fullmatch(r'\w+', word) for word in words):
            return value
        return ' '.join('{' + word + '}' if is_given(word) else word for word in words)

    def unnamed(self, name, options):
        """The options without the names that LaTeX does not write, in brackets of their own, and the others."""
        order, by = UNNAMED.get(name, []), {o.name: o for o in options}
        count = 0
        while count < len(order) and order[count] in by:
            count += 1
        rest = [o for o in options if o.name not in order[:count]]
        if not count or None in by or any(o.name in order for o in rest) or rest and count > 1:
            return '', options
        if rest:
            return '', [Option(None, by[order[0]].value, '', 0)] + rest
        return ''.join('[' + held(by[o].value) + ']' for o in order[:count]), []

    def drop_space(self, items, i, after, ended):
        """Takes the white space at `i` away that a command took after its last option. Before an argument there is none."""
        if is_space(items, i) and (is_group(items, i + 1) if after != TEXT or self.fragment else not ended):
            del items[i]

    def arguments(self, items, j, params, out, name, names, switches):
        """The arguments of a macro after its first options, each read as what it is, and the options between them."""
        macro, started = Macro(params), False
        for n, p in enumerate(params):
            if p.kind == 'star':
                continue
            if p.kind == 'opt':
                if started and params[n - 1].kind != 'opt':
                    after = ARGUMENTS if any(q.kind != 'opt' for q in params[n:]) else TEXT
                    found, end, brackets, ended = self.gather(items, j, names, after, False)
                    out += self.in_brackets(items, j, end, name, macro, found, names, switches, brackets, False)
                    if found:
                        self.drop_space(items, end, after, ended)
                    j = end
                continue
            started = True
            k = past(items, j)
            if k >= len(items) or items[k].kind == 'txt' or blank(items[k]) or items[k].kind == 'raw':
                break
            out += items[j:k]
            if items[k].kind == 'cs':
                new = NAMES.get(items[k].text, items[k].text) if self.kind_of(items[k].text) is None else items[k].text
                out.append(command(new if new.isalpha() else items[k].text, items[k].at))
            else:
                out.append(items[k] if p.kind in ('raw', 'address') else self.grouped(items[k], p.value))
            j = k + 1
        return out, j

    # --- definitions

    def target(self, items, j):
        """The name that a definition gives, in braces, with a backslash or without, and the index after it."""
        j = past(items, j)
        if j >= len(items):
            return None, j
        node = items[j]
        if node.kind == 'cs':
            return node.text, j + 1
        if node.kind == 'group':
            inner = [x for x in node.items if not blank(x)]
            return (inner[0].text if len(inner) == 1 and inner[0].kind in ('cs', 'txt') else None), j + 1
        m = re.match(r'(?:%s|[%s-%s])+' % (LETTERS, chr(FIRST_HOLE), chr(LAST_HOLE)), node.text) if node.kind == 'txt' else None
        if not m:
            return None, j
        split_text(items, j, m.end())
        return m[0], j + 1

    def header(self, items, j):
        """The text between the name and the code of a definition, and the index of the code."""
        written = ''
        while j < len(items):
            is_open = re.sub(r'\\.', '', written).count('[') > re.sub(r'\\.', '', written).count(']')
            if items[j].kind == 'group' and not is_open:
                return written, j
            if items[j].text == '\n' and written.endswith('\n'):
                break
            written += show([items[j]])
            j += 1
        return None, j

    def code_of(self, node, params, name, switches=()):
        """The code of a definition in the new form."""
        depth = len(self.scopes)
        self.scopes.append(Scope('macro', params, name))
        self.switches.append(list(switches))
        inner = self.run(node.items)
        self.switches.pop()
        del self.scopes[depth:]
        if name:
            source = show(node.items)
            own = {p.name for p in params}
            read_there = set(re.findall(r'\\(%s)' % LETTERS, source))
            for expression in self.expressions(node.items):
                read_there |= set(re.findall(r'(?<![\w\\."])(%s)' % WORD, expression))
            for word in read_there - own - set(re.findall(r'\\set\s*\\?(%s)' % LETTERS, source)):
                self.here.free[word].add(name)
        return Node('group', at=node.at, items=inner, closed=node.closed)

    def expressions(self, items):
        """The expressions in a source, as they are written."""
        for i, node in enumerate(items):
            if is_cs(node, 'if', 'while', 'the', 'set'):
                j = i + 1
                while j < len(items) and items[j].kind != 'group':
                    j += 1
                if j < len(items) and (node.text != 'set' or '=' in show(items[i + 1:j])):
                    yield show(items[j].items)
            if node.kind == 'group':
                yield from self.expressions(node.items)

    def turned_switches(self, params, body, name):
        """The options that are `on` or `off` by themselves of which the code asks nothing but which of the two they are. The others are
        listed."""
        found = []
        source = re.sub(r'(?m)//.*$', '', show(body.items))
        for p in params:
            if p.kind != 'opt' or p.default.strip() not in ('on', 'off'):
                continue
            rest = re.sub(COMPARED % (p.name, p.name, p.name), '', source)
            for owner, names in SWITCHES.items():
                rest = re.sub(r'(\\%s\s(?:[^{}]*\s)?(?:%s)):\\%s(?![^\W\d_])' % (owner, '|'.join(names), p.name), r'\1:', rest)
            is_read = re.search(r'\\%s(?![^\W\d_])' % p.name, rest) or any(
                re.search(r'(?<![\w\\."])%s(?![\w(])' % p.name, e) for e in self.expressions(read(rest, strict=False)))
            others = self.learned.free.get(p.name, set()) - {name}
            if is_read or others:
                now = 'true' if p.default.strip() == 'on' else 'false'
                where = f'by \\{sorted(others)[0]}' if others and not is_read else 'here'
                self.note(body.at, f'\\{name}: the option {p.call} is on or off, and is read {where} in another way than as a condition; '
                          f'{p.call}={now} makes it a switch that \\if {{{p.name}}} asks for')
            else:
                found.append(p.name)
        return found

    def listed(self, spaced, switches):
        """The parameters `spaced`, each with the white space before it, as one list."""
        out = ''
        for n, (gap, p) in enumerate(spaced):
            if p.kind == 'opt':
                default = p.default
                if p.name in switches:
                    default = 'true' if default.strip() == 'on' else 'false'
                option = self.option_now(p.owner, p.call)
                p = Param(p.name, 'opt', p.value, show(self.run(read(default, strict=False), p.value)), option)
            out += ('' if not n else ',' + gap if '\n' in gap else ', ') + p.listed()
        return '[' + out + ']' if out else ''

    def do_def(self, items, i, is_global=False):
        node = items[i]
        reach, self.reach = self.reach, None
        name, j = self.target(items, i + 1)
        written, k = self.header(items, j) if name else (None, i)
        if written is None:
            if self.fragment and not name:
                return [command('newcommand', node.at)], i + 1
            raise Skip(f'\\{node.text} without a name or without code in braces')
        reach = 'global' if is_global else reach
        if 'typefaces' in self.options and name in ('docfont', 'headingfont') and not written.strip():
            found = Faces.definition(self, items, i, name, items[k], k + 1)
            if found:
                return found
        now, body = self.newer(name), items[k]
        joined = re.search(r'\s*%s\s*\Z' % JOIN, written)  # where two strings of avin meet
        written = written[:joined.start()] if joined else written
        spaced = old_params(written)
        params = [p for _, p in spaced or []]
        for p in params:
            p.owner = name
        standing = self.standing(name, reach)
        is_dynamic = is_hole(name[0]) or self.kind_of(name) == 'param' and name not in self.engine
        why = None
        if spaced is None:
            why = 'its parameters cannot be read'
        elif any(p.kind == 'star' for p in params[1:]):
            why = 'its star is not the first of its parameters, as it is in \\newcommand'
        elif any(re.search(r'\d', p.name + p.call) for p in params):
            why = 'a parameter is a name of letters: ' + ', '.join(p.name for p in params if re.search(r'\d', p.name + p.call))
        elif LONE_NUMBER.search(show(body.items)):
            why = f'{LONE_NUMBER.search(show(body.items))[0]} in its code would be a parameter; the text is \\{LONE_NUMBER.search(show(body.items))[0]}'
        elif is_dynamic:
            why = 'its name is given to it, so whether there is one already is not known'
        elif standing == 'maybe':
            why = self.doubt(name, reach)
            if not self.frame():
                self.here.doubtful.add(now)
        switches = self.turned_switches(params, body, name) if not why else []
        code = self.code_of(body, params, now, switches)
        self.define(name, reach, 'macro', Macro(params))
        if why:
            self.note(node.at, f'\\{node.text} {shown_name(name)}: {why}')
            return items[i:k] + [code], k + 1
        if now in NAMES or now in OWN:
            self.note(node.at, f'\\{now} has another name in texish now, and is free for this macro when the old names go')
        elif now in TAKEN:
            self.note(node.at, f'\\{now} is a command of texish now, which this macro replaces')
        out = [command('global', node.at)] if is_global else []
        out += [command('newcommand' if standing == 'no' else 'renewcommand', node.at), group([command(now)])]
        out.append(text(self.listed(spaced, switches)))
        gap = re.search(r'\s*\Z', written)[0]
        return out + ([text(JOIN)] if joined else [text(gap)] if '\n' in gap else []) + [code], k + 1

    def doubt(self, name, reach):
        """Why it is not sure whether there is a command `name` already."""
        end = f'\\newcommand{{\\{name}}} where there is no \\{name} yet, \\renewcommand where there is'
        if self.frame() and reach:
            return f'it is defined for what is around the macro, where there may be one already; {end}'
        if any(name in s.twice for s in self.scopes):
            return f'a loop defines it more than once; {end}'
        return f'it is defined in a branch or by a macro before; {end}'

    def do_gdef(self, items, i):
        return self.do_def(items, i, is_global=True)

    def do_newcommand(self, items, i):
        """A definition in the new form: its code alone is read."""
        reach, self.reach = self.reach, None
        name, j = self.target(items, i + 1)
        if not name:
            return [items[i]], i + 1
        k, params = past(items, j), []
        if k < len(items) and items[k].kind == 'txt' and items[k].text[0] == '[':
            inside, k = self.bracket(items, k) or ('', k + 1)
            second = past(items, k)
            if inside.strip().isdigit() and second < len(items) and items[second].kind == 'txt' and items[second].text[0] == '[':
                usual, k = self.bracket(items, second) or ('', second + 1)
                params = new_params(inside, usual)
            else:
                params = new_params(inside)
        k = past(items, k)
        if 'typefaces' in self.options and name in ('docfont', 'headingfont') and is_group(items, k) and not params:
            found = Faces.definition(self, items, i, name, items[k], k + 1)
            if found:
                return found
        code = self.code_of(items[k], params, self.newer(name)) if is_group(items, k) else None
        if not (is_cs(items[i], 'providecommand') and self.standing(name, reach) == 'yes'):
            self.define(name, reach, 'macro', Macro(params))
        return items[i:k] + ([code] if code else []), k + 1 if code else k

    do_renewcommand = do_providecommand = do_newcommand

    def do_newenvironment(self, items, i):
        node, j, option = items[i], i + 1, []
        if j < len(items) and items[j].kind == 'txt' and items[j].text[0] == '[':
            j = (self.bracket(items, j) or ('', j + 1))[1]
            option = items[i + 1:j]
        k = past(items, j)
        in_braces = is_group(items, k)
        if in_braces:
            name, j = show(items[k].items).strip(), k + 1
        else:
            m = re.match(r'[^\s\[<{]+', items[k].text) if k < len(items) and items[k].kind == 'txt' else None
            if not m:
                if self.fragment:
                    return [node], i + 1
                raise Skip(f'\\{node.text} without a name')
            split_text(items, k, m.end())
            name, j = m[0], k + 1
        written, k = self.header(items, j)
        if written is None or not is_group(items, past(items, k + 1)):
            if self.fragment:
                return [node, group([text(name)])] if not in_braces else items[i:j], j
            raise Skip(f'\\{node.text} {name} without its two codes in braces')
        is_new = in_braces and is_one_list(written)
        in_paragraph = re.search(r'(?:^|\s)endinpar:\s*\{?(on|off)\}?', written) if not is_new else None
        if in_paragraph:
            written = written[:in_paragraph.start()] + written[in_paragraph.end():]
            option = [text('[endinpar]')] if in_paragraph[1] == 'on' else []
        spaced = None if is_new else old_params(written)
        params = new_params(written.strip()[1:-1]) if is_new else [p for _, p in spaced or []]
        end = past(items, k + 1)
        for p in params:
            p.owner = name
        if any(re.search(r'\d', p.name + p.call) for p in params) or spaced is None and not is_new:
            self.note(node.at, f'\\{node.text} {name}: a parameter is a name of letters')
            is_new = True
        both = group(items[k].items + [text(' ')] + items[end].items, node.at)
        switches = self.turned_switches(params, both, name) if not is_new else []
        codes = [self.code_of(items[n], params, name, switches) for n in (k, end)]
        self.here.environments[self.newer(name)] = Macro(params)
        between = items[k + 1:end]
        if is_new:
            return items[i:k] + [codes[0]] + between + [codes[1]], end + 1
        gap = re.search(r'\s*\Z', written)[0]
        out = [node] + option + [group([text(self.newer(name))]), text(self.listed(spaced, switches) + (gap if '\n' in gap else ''))]
        return out + [codes[0]] + (between if '\n' in show(between) else []) + [codes[1]], end + 1

    do_renewenvironment = do_newenvironment

    def do_newrawenvironment(self, items, i):
        name, j = self.target(items, i + 1)
        k = past(items, j)
        if not name or not is_group(items, k):
            return [items[i]], i + 1
        return [items[i], group([text(name)]), self.code_of(items[k], [], None)], k + 1

    def reaching(self, items, i):
        """\\keep and \\global, with the command after them that they are for."""
        k = past(items, i + 1)
        if k >= len(items) or items[k].kind != 'cs':
            return [items[i]], i + 1
        self.reach = items[i].text
        try:
            new, end = self.command(items, k)
        except Skip as why:
            self.note(items[k].at, str(why))
            new, end = [items[k]], k + 1
        self.reach = None
        if new and is_cs(new[0], 'setcounter'):
            return new, end
        return [items[i]] + items[i + 1:k] + new, end

    do_keep = do_global = reaching

    def do_let(self, items, i):
        reach, self.reach = self.reach, None
        new, j = self.target(items, i + 1)
        k = past(items, j, 0)
        if k < len(items) and items[k].kind == 'txt' and items[k].text[0] == '=':
            split_text(items, k, 1)
            k = past(items, k + 1, 0)
        old, end = self.target(items, k)
        if not new or not old:
            if self.fragment:
                return [items[i]], i + 1
            raise Skip('\\let without its two names')
        self.define(new, reach, 'macro', self.macro(old))
        self.lets.add(self.newer(new))
        now = old
        if self.kind_of(old) is None or self.newer(old) != old:
            now = NAMES.get(old, self.newer(old))
            if old in OWN and old not in ('usename',):
                raise Skip(f'\\let gives \\{old} another name, and \\{OWN[old]} takes its arguments in another way')
        if is_hole(new[0]) or is_hole(old[0]):
            return items[i:end], end
        return [items[i], command(self.newer(new), items[i].at), command(now)], end

    def do_addto(self, items, i):
        name, j = self.target(items, i + 1)
        k = past(items, j)
        if not name or is_hole(name[0]):
            return [items[i]], i + 1
        out = [items[i], command(self.newer(name), items[i].at)]
        if not is_group(items, k):
            return out, j
        return out + [self.code_of(items[k], [], None)], k + 1

    def do_set(self, items, i):
        reach, self.reach = self.reach, None
        j = past(items, i + 1, 0)
        if j >= len(items) or items[j].kind not in ('cs', 'txt') or not re.match(WORD, items[j].text):
            return [items[i]], i + 1
        m = re.match(WORD, items[j].text)
        name = m[0]
        split_text(items, j, m.end())
        k = past(items, j + 1, 0)
        is_computed = k < len(items) and items[k].text == '='
        end = past(items, k + 1) if is_computed else k
        if name in TAKEN | {'rule'} and name != 'raggedbottom' and self.kind_of(name) != 'param':
            self.note(items[i].at, f'the variable {name} has the name of a command that texish has now; give it another')
        value = items[end] if is_group(items, end) else None
        if 'typefaces' in self.options and self.kind_of(name) != 'param':
            found = Faces.setting(self, items, i, name, value, end + 1)
            if found:
                return found
        if name == 'raggedbottom' and self.kind_of(name) is None:
            word = show(value.items).strip() if value else ''
            if word not in ('0', '1'):
                raise Skip('\\set raggedbottom is \\raggedbottom or \\flushbottom now, and which of them is not to be seen')
            return [command('raggedbottom' if word == '1' else 'flushbottom', items[i].at)], self.after_name(items, end + 1)
        if name in ('pageno', 'footnoteno') and self.kind_of(name) != 'param' and value:
            counter = 'page' if name == 'pageno' else 'footnote'
            return [command('setcounter', items[i].at), group([text(counter)]), self.grouped(value, True)], end + 1
        self.define(name, reach, 'variable')
        word = show(value.items).strip() if value else ''
        if word in ('on', 'off') and name in self.flags:
            value.items = [text('true' if word == 'on' else 'false', value.at)]
        elif word in ('on', 'off') and name in self.mixed:
            self.note(items[i].at, f'the variable {name} is given to a switch, which is true or false now, and is used elsewhere too')
        items[j] = Node(items[j].kind, self.newer(name, True), items[j].at)
        if not value:
            return items[i:j + 1], j + 1
        return items[i:end] + [self.grouped(value, is_computed)], end + 1

    def after_name(self, items, i):
        """The index after a command that ends with its name: what comes next is parted from it."""
        if i < len(items) and items[i].kind == 'txt' and items[i].text[:1].isalpha():
            items.insert(i, text('{}'))
        return i

    def do_newlength(self, items, i):
        reach, self.reach = self.reach, None
        k = past(items, i + 1)
        if not is_group(items, k):
            return [items[i]], i + 1
        written = show(items[k].items).strip()
        name = written.lstrip('\\')
        if not re.fullmatch(LETTERS, name):
            return [items[i]], i + 1
        if is_cs(items[i], 'newlength') or self.kind_of(name) is None:
            self.define(name, reach, 'variable')
        if name in TAKEN:
            self.note(items[i].at, f'the length {name} has the name of a command that texish has now; give it another')
        out, j = [items[i], group([command(self.newer(name))], items[k].at)], k + 1
        k = past(items, j)
        if not is_cs(items[i], 'newlength') and is_group(items, k):
            return out + items[j:k] + [self.grouped(items[k], True)], k + 1
        return out, j

    do_setlength = do_addtolength = do_newlength

    # --- conditions and loops

    def do_if(self, items, i):
        k = past(items, i + 1)
        self.branches.append((len(self.scopes), dict(self.scopes[-1].names), None))
        if not is_group(items, k):
            return [items[i]], i + 1
        condition = show(items[k].items)
        for name in self.switches[-1]:
            word = r'(?:"\\%s"|\\%s|%s)' % (name, name, name)
            if re.fullmatch(r'\s*%s\s*!=\s*"(?:on|off)"\s*and\s*%s\s*!=\s*"(?:on|off)"\s*' % (word, word), condition):
                # whether it is one of the two is asked by texish itself
                end, depth = k + 1, 1
                while end < len(items) and depth:
                    depth += is_cs(items[end], 'if', 'ifx') - is_cs(items[end], 'fi')
                    if depth == 1 and is_cs(items[end], 'else'):
                        break
                    end += 1
                if not depth:
                    self.branches.pop()
                    return [], past(items, end) if '\n' in show(items[end:past(items, end)]) else end
        return items[i:k] + [self.grouped(items[k], True)], k + 1

    def do_ifx(self, items, i):
        k = past(items, i + 1, 0)
        rest = [n for n in range(k, len(items)) if not blank(items[n])][:4]
        # \ifx\name\undefined\def name {…}\fi
        if len(rest) == 4 and is_cs(items[rest[0]]) and is_cs(items[rest[1]], 'undefined') and is_cs(items[rest[2]], 'def'):
            name, j = self.target(items, rest[2] + 1)
            written, body = self.header(items, j) if name else (None, 0)
            end = past(items, body + 1) if written is not None else 0
            if name == items[rest[0]].text and end and end < len(items) and is_cs(items[end], 'fi') and old_params(written) is not None:
                spaced = old_params(written)
                params = [p for _, p in spaced]
                for p in params:
                    p.owner = name
                code = self.code_of(items[body], params, name)
                self.define(name, None, 'macro', Macro(params))
                return [command('providecommand', items[i].at), group([command(self.newer(name))]), text(self.listed(spaced, ())), code], end + 1
        self.branches.append((len(self.scopes), dict(self.scopes[-1].names), None))
        out, j = [items[i]], i + 1
        for _ in range(2):
            if j < len(items) and is_cs(items[j]):
                name = items[j].text
                new = self.newer(name) if self.kind_of(name) else NAMES.get(name, OWN.get(name, self.newer(name)))
                if self.kind_of(name) is None and name in OWN and name != 'usename':
                    self.note(items[j].at, f'\\ifx asks whether something is \\{name}, which is \\{new} now')
                    new = name
                out.append(command(new, items[j].at))
                j += 1
        return out, j

    def do_else(self, items, i):
        if self.branches and self.branches[-1][0] == len(self.scopes) and self.branches[-1][2] is None:
            depth, before, _ = self.branches.pop()
            self.branches.append((depth, before, dict(self.scopes[-1].names)))
            self.scopes[-1].names = dict(before)
        return [items[i]], i + 1

    def do_fi(self, items, i):
        if self.branches:
            depth, before, first = self.branches.pop()
            if depth == len(self.scopes):
                self.scopes[-1].names = merged(self.scopes[-1].names, before if first is None else first)
        return [items[i]], i + 1

    def do_for(self, items, i):
        j = past(items, i + 1, 0)
        out, name = items[i:j], None
        if is_cs(items[i], 'for') and j < len(items) and items[j].kind in ('cs', 'txt'):
            name = items[j].text
            out.append(items[j])
            j += 1
        k = past(items, j)
        if not is_group(items, k) or not is_group(items, past(items, k + 1)):
            return out, j
        body = past(items, k + 1)
        out += items[j:k] + [self.grouped(items[k], is_cs(items[i], 'while'))] + items[k + 1:body]
        before = dict(self.scopes[-1].names)
        depth = len(self.scopes)
        inside = Scope('group')
        if name:
            inside.names[name] = 'variable'
        defined = collections.Counter(re.findall(r'\\g?def\s*\\?(%s)' % LETTERS, show(items[body].items)))
        inside.twice = {self.newer(n) for n, count in defined.items() if count > 1}
        self.scopes.append(inside)
        new = self.run(items[body].items)
        del self.scopes[depth:]
        inside.names.pop(name, None)
        self.scopes[-1].names = merged({**self.scopes[-1].names, **inside.names}, before)
        return out + [Node('group', at=items[body].at, items=new, closed=items[body].closed)], body + 1

    do_while = do_for

    def do_transform(self, items, i):
        """\\transform and \\filter, with their variable: it hides a command in the code."""
        j = past(items, i + 1, 0)
        if j >= len(items) or not is_cs(items[j]):
            return [items[i]], i + 1
        k = past(items, j + 1)
        end = past(items, k + 1) if is_group(items, k) else k
        if not is_group(items, k) or not is_group(items, end):
            return items[i:j + 1], j + 1
        depth = len(self.scopes)
        first = self.grouped(items[k])
        self.scopes.append(Scope('group'))
        self.scopes[-1].names[items[j].text] = 'variable'
        inner = self.run(items[end].items, True)
        del self.scopes[depth:]
        return items[i:k] + [first] + items[k + 1:end] + [Node('group', at=items[end].at, items=inner, closed=items[end].closed)], end + 1

    do_filter = do_transform

    # --- files and packages

    def in_one_group(self, items, i):
        """The name after a command, in braces or as one word, and the index after it."""
        k = past(items, i + 1, 0)
        if is_group(items, k):
            return (show(items[k].items), k + 1) if items[k].closed else (None, i + 1)
        if k < len(items) and items[k].kind == 'txt' and not is_hole(items[k].text[0]):
            return items[k].text, k + 1
        return None, i + 1

    def do_use(self, items, i):
        k = past(items, i + 1, 0)
        if k < len(items) and items[k].kind == 'txt' and items[k].text[0] == '[':
            self.note(items[i].at, 'a package takes no options')
            return [command('usepackage', items[i].at)], i + 1
        names, end = self.in_one_group(items, i)
        if names is None:
            return [command('usepackage', items[i].at)], i + 1
        if not re.search(r'\w', names):
            return [command('usepackage', items[i].at)] + items[i + 1:end], end
        for name in names.split(','):
            path = self.package_path(name.strip())
            learned = self.analysed(path)
            for own in sorted(self.mine & set(learned.macros)):
                self.note(items[i].at, f'\\usepackage{{{name.strip()}}} defines \\{own}, which the document has defined before it: an error, '
                          f'unless the document does so after it, with \\renewcommand')
            self.load(learned)
            self.here.packages.add(name.strip())
        return [command('usepackage', items[i].at), group([text(names)])], end

    do_usepackage = do_use

    def do_include(self, items, i):
        name, end = self.in_one_group(items, i)
        if name is None:
            return [command('input', items[i].at)], i + 1
        path = self.file_path(name.strip()) if '\\' not in name else None
        if path:
            names = {n: what for s in self.scopes for n, what in s.names.items()}
            before = self.here.inputs.get(path)
            self.here.inputs[path] = names if before is None else merged(names, before)
            learned = self.analysed(path)
            self.load(learned)
            self.here.inputs = {**{p: {**names, **found} for p, found in learned.inputs.items()}, **self.here.inputs}
        now = name[:-7] if name.endswith('.texish') and '.' not in name[:-7] else name
        return [command('input', items[i].at), group(self.run(read(now, strict=False)))], end

    do_input = do_include

    # --- commands with rules of their own

    def amount(self, items, i):
        """An amount that begins at `i`: how it is written, the index after it, and whether it ends with a number, which takes the space after it.
        None where there is none."""
        k = past(items, i, 0)
        if k >= len(items):
            return None
        node = items[k]
        if node.kind == 'group':
            return show(self.run(node.items, True)), k + 1, 'group'
        if node.kind == 'cs':
            if node.text not in OF_A_BOX | {'the', 'if'} and self.kind_of(node.text) is None and not self.macro(node.text) and (
                    node.text in NAMES or node.text in OPTIONS or not node.text.isalpha()):
                return None
            value, end, _ = self.value_at(items, k, True)
            # the white space after a word belongs to it
            return show(self.run(value)), end, 'number' if value[-1].kind == 'cs' else 'command'
        if node.kind != 'txt':
            return None
        m = re.match(r'([+-]*)(%s)?(?:(%s)(?![^\W\d_]))?' % (NUMBER, UNIT), node.text)
        sign, number, unit = m.groups()
        if unit and number:
            split_text(items, k, m.end())
            return m[0], k + 1, 'number'
        if m.end() < len(node.text) or not m[0]:
            return None
        after = items[k + 1] if k + 1 < len(items) else None
        if after and (after.kind == 'cs' and not (number and after.text in NO_AMOUNT) or not number and is_group(items, k + 1)):
            rest = self.amount(items, k + 1)
            if number and not rest:
                # a number without a unit, and a command that is no length
                return m[0], k + 1, 'number'
            return rest and (m[0] + ('{' + rest[0] + '}' if rest[2] == 'group' else rest[0]), rest[1], 'command' if rest[2] == 'group' else rest[2])
        return (m[0], k + 1, 'number') if number else None

    def do_vskip(self, items, i):
        node, new = items[i], OWN[items[i].text]
        j = i + 1
        star = j < len(items) and items[j].kind == 'txt' and items[j].text[0] == '*'
        if star:
            split_text(items, j, 1)
            j += 1
        k = past(items, j, 0)
        found = self.amount(items, k)
        if not found:
            if self.fragment:
                return [command(new, node.at)], i + 1
            raise Skip(f'\\{node.text}: how much it is cannot be read')
        self.free_to_use(new, node)
        written, end, ends = found
        flexed = False
        for word in ('plus', 'minus'):
            at = past(items, end)
            if at < len(items) and items[at].kind == 'txt' and re.match(word + r'(?![^\W\d_])', items[at].text):
                rest = items[at].text[len(word):]
                if rest:
                    split_text(items, at, len(word))
                    k = at + 1
                else:
                    k = past(items, at + 1)
                m = re.match(r'[+-]?%s(?:fil+|%s)?(?![^\W\d_])' % (NUMBER, UNIT), items[k].text) if k < len(items) and items[k].kind == 'txt' else None
                if not m:
                    raise Skip(f'\\{node.text}: what comes after {word} cannot be read')
                split_text(items, k, m.end())
                if ends == 'group' and not flexed:
                    written = '{' + written + '}'
                written, end, ends, flexed = f'{written} {word} {m[0]}', k + 1, 'number', True
        if ends == 'number' and end < len(items) and items[end].kind == 'ws':
            if items[end].text != '\n':
                del items[end]
            elif new == 'hspace' and end + 1 < len(items) and past(items, end) > end:
                # the end of the line belongs to the number, and would be a space after a brace
                items.insert(end, Node('com', '//', items[end].at))
        return [command(new, node.at)] + ([text('*')] if star else []) + [group([text(written)])], end

    do_hskip = do_vskip

    def do_columns(self, items, i):
        node = items[i]
        found, j, _, _ = self.gather(items, i + 1, OPTIONS['columns'][0], ARGUMENTS, True)
        count = past(items, j)
        if any(o.name == 'balance' and show(o.value).strip() not in ('on', 'off', 'true', 'false') for o in found) or (
                count < len(items) and items[count].text and is_hole(items[count].text[0])):
            raise Skip('\\columns is the environment multicols now, and its options cannot be read')
        is_bare = count < len(items) and (is_cs(items[count]) or re.fullmatch(NUMBER, items[count].text))
        body = past(items, count + 1) if is_bare or is_group(items, count) else count
        if is_bare and is_group(items, body):
            items[count] = group([items[count]], items[count].at)
        if not is_group(items, body) or body == count or not items[body].closed:
            if self.fragment:
                return [node], i + 1
            raise Skip('\\columns is the environment multicols now, and what it has cannot be read')
        name = 'multicols*' if any(o.name == 'balance' and show(o.value).strip() in ('off', 'false') for o in found) else 'multicols'
        gap = [f'[gap={held(show(self.run(o.value, True)))}]' for o in found if o.name == 'gap']
        out = [command('begin', node.at), group([text(name)]), text(''.join(gap)), self.grouped(items[count], True)]
        inner = self.grouped(items[body]).items
        first = next((x for x in inner if not blank(x)), None)
        if first and first.kind == 'txt' and first.text[0] == '[':
            inner.insert(0, group([]))
        return out + inner + [command('end'), group([text(name)])], body + 1

    def do_landscape(self, items, i):
        k = past(items, i + 1)
        if not is_group(items, k):
            return [items[i]], i + 1
        if not items[k].closed:
            raise Skip('\\landscape is the environment landscape now, and where it ends is not to be seen')
        return [command('begin', items[i].at), group([text('landscape')])] + self.grouped(items[k]).items + [
            command('end'), group([text('landscape')])], k + 1

    def do_pdfinfo(self, items, i):
        k = past(items, i + 1)
        value = past(items, k + 1) if is_group(items, k) else k
        key = show(items[k].items).strip().lower() if is_group(items, k) else ''
        if not is_group(items, value) or key not in ('title', 'author', 'subject', 'keywords', 'creator'):
            if self.fragment and not key:
                return [command('hypersetup', items[i].at)], i + 1
            raise Skip(f'\\pdfinfo is \\hypersetup{{pdftitle={{…}}}} now, with pdfauthor, pdfsubject, pdfkeywords and pdfcreator, not {key or "this"}')
        return [command('hypersetup', items[i].at), group([text(f'pdf{key}='), self.grouped(items[value])])], value + 1

    def do_linewidth(self, items, i):
        k = past(items, i + 1, 0)
        return [command('linethickness' if is_group(items, k) and self.kind_of('linewidth') is None else 'linewidth', items[i].at)], i + 1

    def do_addcontentsline(self, items, i):
        found, j, _, _ = self.gather(items, i + 1, ['outline'], ARGUMENTS, True)
        k = past(items, j)
        if is_group(items, k) and show(items[k].items).strip() in ('toc', 'lof', 'lot'):
            return self.with_amounts(items, i, items[i])
        out, j = self.call(items, i, 'addcontentsline', None)
        out[0] = command('addlistentry', items[i].at)
        return out, j

    def do_vrule(self, items, i):
        name = items[i].text
        found, j, _, ended = self.gather(items, i + 1, OPTIONS[name][0], TEXT, True)
        sizes = {{'ascent': 'height', 'descent': 'depth'}.get(o.name, o.name): show(o.value) for o in found if o.value is not None}
        if name == 'vrule' and set(sizes) == {'width', 'height', 'depth'} and len(found) == 3 and self.kind_of('rule') is None:
            box = rule_of(sizes['width'], sizes['height'], sizes['depth'])
            if box:
                self.drop_space(items, j, TEXT, ended)
                return self.run(read(box, strict=False)), j
        return self.call(items, i, name, None)

    do_hrule = do_vrule

    def do_geometry(self, items, i):
        found, j, brackets, ended = self.gather(items, i + 1, OPTIONS['geometry'][0], TEXT, True)
        if not found:
            return [items[i]], i + 1
        shown = ''
        for n, option in enumerate(found):
            value = 'true' if option.value is None else show(self.run(option.value, True)).strip()
            if option.name in SWITCHES['geometry']:
                piece = option.name if value in ('on', 'true') else f'{option.name}={"false" if value == "off" else value}'
            elif option.name == 'paper' and value in PAPERS:
                piece = value + 'paper'
            else:
                piece = f'{option.name}={held(value)}'
            shown += ('' if not n else ',' + option.gap if '\n' in option.gap else ', ') + piece
        self.drop_space(items, j, TEXT, ended)
        return [command('geometry', items[i].at), group([text(shown)])], j

    def do_fontsize(self, items, i):
        k = past(items, i + 1)
        if not is_group(items, k):
            return [items[i]], i + 1
        out, j = [items[i], self.grouped(items[k], True)], k + 1
        n = past(items, j)
        after = [m for m in range(n, len(items)) if not blank(items[m])][:3]
        if (len(after) == 3 and is_cs(items[after[0]], 'set') and items[after[1]].text == 'baselineskip' and is_group(items, after[2])
                and re.fullmatch(r'%s(pt|mm|cm|in|pc)?' % NUMBER, show(items[after[2]].items).strip())):
            return out + [items[after[2]]], after[2] + 1
        if is_group(items, j) and re.fullmatch(r'\s*%s\s*%s?\s*|\s*%s?\\%s\s*' % (NUMBER, UNIT, NUMBER, LETTERS), show(items[j].items)):
            self.note(items[i].at, '\\fontsize has the leading in a second pair of braces now; where this is text, {} stands before it')
        return out, j

    def do_vsplit(self, items, i):
        """Its options stand after the name of the box."""
        name, j = self.in_one_group(items, i)
        if name is None:
            return [items[i]], i + 1
        found, end, brackets, _ = self.gather(items, j, OPTIONS['vsplit'][0], ARGUMENTS, True)
        written = self.in_brackets(items, j, end, 'vsplit', None, found, OPTIONS['vsplit'][0], [], brackets, False)
        return items[i:j] + ([text(' ')] if written and not blank(written[0]) else []) + written, end

    def do_rowcolors(self, items, i):
        found, j = [], i + 1
        while is_group(items, past(items, j, 0)):
            j = past(items, j, 0) + 1
            found.append(items[j - 1])
        if len(found) != 2:
            return [items[i]], i + 1
        return [items[i], group([text('1')])] + self.run(items[i + 1:j]), j

    def numbering(self, items, i):
        """\\arabic{\\value{line}} is \\arabic{line}, unless a variable goes before the counter."""
        k = past(items, i + 1)
        inner = [x for x in items[k].items if not blank(x)] if is_group(items, k) else []
        if len(inner) == 2 and is_cs(inner[0], 'value') and inner[1].kind == 'group' and self.kind_of('value') is None:
            name = show(inner[1].items).strip()
            if re.fullmatch(LETTERS, name) and self.kind_of(name) in (None, 'macro', 'maybe'):
                return [items[i], group([text(name)], items[k].at)], k + 1
        if is_group(items, k):
            return items[i:k] + [self.grouped(items[k], True)], k + 1
        return [items[i]], i + 1

    def tint(self, items, i):
        """The opacity of a color, which had no name."""
        k = past(items, i + 1, 0)
        if k < len(items) and items[k].kind == 'txt' and items[k].text[0] == '[':
            inside, end = self.bracket(items, k) or ('', 0)
            inside = re.sub(r'\A\s*\{([^{}]*)\}\s*\Z', r'\1', inside)
            if end and is_group(items, past(items, end)) and '=' not in inside:
                if re.fullmatch(r'\s*[A-Za-z]+\s*', inside):
                    self.note(items[i].at, f'\\{items[i].text} has no model of colors in brackets')
                    return items[i:end], end
                return [items[i], text(f'[opacity={held(show(self.run(read(inside, strict=False), True)))}]')], past(items, end, 0)
        return [items[i]], i + 1

    def do_pdfbookmark(self, items, i):
        out, j = self.call(items, i, 'pdfbookmark', None)
        k = past(items, j)
        if is_group(items, k):
            out += [self.grouped(items[k])]
            j = k + 1
            if is_group(items, j) and items[j].items:
                if re.match(r'\[\s*[^\s=:\[\]]+\s*\]', ''.join(show([x]) for x in items[i + 1:j])):
                    self.note(items[i].at, 'what is in the braces after its title is a name for links; where it is text, {} stands before it')
                else:
                    out.append(group([]))
        return out, j

    def do_newcounter(self, items, i):
        k = past(items, i + 1)
        n = past(items, k + 1) if is_group(items, k) else k
        if n > k + 1 and n < len(items) and items[n].kind == 'txt' and items[n].text[0] == '[':
            self.note(items[i].at, '\\newcounter reads a [ after it as the counter that it is within; text is written {[}')
        return [items[i]], i + 1

    def do_toprule(self, items, i):
        k = past(items, i + 1)
        if k > i + 1 and k < len(items) and items[k].kind == 'txt' and items[k].text[0] == '[':
            self.note(items[i].at, f'\\{items[i].text} reads a [ after it as its thickness; one that begins the row is written {{[}}')
        return self.call(items, i, items[i].text, None)

    do_midrule = do_bottomrule = do_toprule

    def do_fence(self, items, i):
        k = past(items, i + 1)
        if k < len(items) and items[k].kind == 'txt' and items[k].text.startswith('[') and not re.match(r'\[\s*(size|class)\s*=', show(items[k:k + 3])):
            return [items[i], text('{[}')] + ([text(items[k].text[1:])] if len(items[k].text) > 1 else []), k + 1
        return self.call(items, i, 'fence', None)

    def do_usename(self, items, i):
        node = items[i]
        k = past(items, i + 1, 0)
        if k >= len(items) or items[k].kind not in ('group', 'cs') or not items[k].closed:
            return [command('UseName', node.at)], i + 1
        inner = items[k].items if items[k].kind == 'group' else [items[k]]
        written = show(inner).strip()
        if re.fullmatch(LETTERS, written):
            if written in OWN:
                raise Skip(f'\\usename{{{written}}}: \\{OWN[written]} takes its arguments in another way')
            return [command('UseName', node.at), group([text(NAMES.get(written, self.newer(written)))])], k + 1
        pieces = [re.escape(x) for x in re.findall(r'(?<![\w\\])%s' % LETTERS, re.sub(r'\\%s' % LETTERS, ' ', written))]
        changed = [n for n in list(NAMES) + list(OWN) + (list(DOCUMENT) if self.has('document') else [])
                   if n != 'thelanguage']
        meant = [n for n in changed if re.search('.*'.join(pieces), n)]
        if (meant or not pieces) and '\\if' not in written:
            self.note(node.at, f'\\usename puts a name together, {written}; is it one that has changed'
                      + (f', as {", ".join(meant[:3])}?' if pieces else '?'))
        return [command('UseName', node.at), group(self.grouped(group(inner)).items)], k + 1

    do_UseName = do_usename

    def do_addtohook(self, items, i):
        new = {'addtohook': 'AddToHook', 'usehook': 'UseHook'}.get(items[i].text, items[i].text)
        name, j = self.in_one_group(items, i)
        if name is None:
            return [command(new, items[i].at)], i + 1
        out = [command(new, items[i].at), group(read(name, strict=False))]
        k = past(items, j)
        if new == 'AddToHook' and is_group(items, k):
            return out + [self.code_of(items[k], [], None)], k + 1
        return out, j

    do_AddToHook = do_usehook = do_addtohook

    def do_begin(self, items, i):
        k = past(items, i + 1, 0)
        if not is_group(items, k):
            return [items[i]], i + 1
        name = show(items[k].items).strip()
        head = [items[i], group([text(self.newer(name))], items[k].at)]
        macro = self.here.environments.get(self.newer(name)) or self.learned.environments.get(self.newer(name))
        if k + 1 < len(items) and items[k + 1].kind == 'raw':
            return head + [Node('raw', self.listing(name, items[k + 1]), items[k + 1].at)], k + 2
        if not macro and name not in ('tabular', 'longtable', 'multicols', 'multicols*'):
            out, j = head, k + 1
        elif macro and name == 'thebibliography' and any(p.kind == 'arg' for p in macro.params) and not is_group(items, past(items, k + 1)):
            out, j = head + [group([text('99')])], k + 1
        else:
            out, j = self.call(items, k, name.rstrip('*') if not macro else name, macro, head)
        self.scopes.append(Scope('group'))
        return out, j

    def do_end(self, items, i):
        if self.scopes[-1].kind == 'group' and len(self.scopes) > 1:
            self.scopes.pop()
        return [items[i]], i + 1

    def listing(self, name, node):
        """The words of a listing, with the options that stand on its first line."""
        source = node.text
        if name == 'code':
            m = re.match(r'([ \t]*)((?:(?:%s):(?:\{[^{}\n]*\}|[^\s{}]+)[ \t]*)+)(?=\n)' % '|'.join(OPTIONS['code'][0]), source)
            if m:
                found = self.gather(read(m[2], strict=False), 0, OPTIONS['code'][0], ARGUMENTS, False)[0]
                lead, rest = self.unnamed('code', [Option(o.name, show(o.value), '', 0) for o in found])
                parts = ', '.join(held(o.value) if o.name is None else f'{o.name}={held(o.value)}' for o in rest)
                source = lead + ('[' + parts + ']' if parts else '') + source[m.end():]
        if '\\' in source and re.match(r'\s*\[(?:lang\s*=\s*)?texish\b', source) or name == 'verbatim':
            return self.printed(source, node.at)
        return source

    def printed(self, source, at):
        """texish code that the page prints."""
        turned = self.in_words(source) if '\\' in source else source
        if turned != source and 'printed' in self.options:
            return turned
        if turned != source:
            self.note(at, 'the page prints texish code with names that have changed; --printed converts it')
        return source

    def do_verb(self, items, i):
        if i + 1 < len(items) and items[i + 1].kind == 'raw':
            raw = items[i + 1]
            inner = self.printed(raw.text[1:-1], raw.at)
            if raw.text[0] in inner:
                self.note(raw.at, 'the page prints texish code that has the sign in it now that ends the \\verb')
                inner = raw.text[1:-1]
            return [items[i], Node('raw', raw.text[0] + inner + raw.text[-1], raw.at)], i + 2
        return [items[i]], i + 1

    def do_code(self, items, i):
        out, j = self.call(items, i, 'code', None)
        k = past(items, j, 0)
        if is_group(items, k) and len(items[k].items) == 1 and items[k].items[0].kind == 'raw':
            raw = items[k].items[0]
            if re.search(r'\[(?:lang\s*=\s*)?texish\b|lang:texish', show(out)) or '[' not in show(out):
                raw = Node('raw', self.printed(raw.text, raw.at), raw.at)
            return out + items[j:k] + [group([raw], items[k].at)], k + 1
        return out, j


class Option:
    """An option of a call: its name, or None, its value, or None for a name alone, the white space before it, and whether it `is_old`."""

    def __init__(self, name, value, gap, at, is_old=False):
        self.name, self.value, self.gap, self.at, self.is_old = name, value, gap, at, is_old


COMPARED = r'(?<![\w\\.":])(?:"\\%s"|\\%s|%s)\s*(!?=)\s*"(on|off)"'
# A number after a sign, as a parameter by its number is, and no color.
LONE_NUMBER = re.compile(r'(?<![\\#])#(?![0-9a-fA-F]{6}(?![0-9A-Za-z]))[1-9](?!\d)')


def is_hole(c):
    return FIRST_HOLE <= ord(c) <= LAST_HOLE


def shown_name(name):
    return ''.join('…' if is_hole(c) else c for c in name)


def merged(one, other):
    """What is sure after one of two ways has been taken."""
    out = {}
    for name in {**one, **other}:
        a, b = one.get(name), other.get(name)
        out[name] = a if a == b else b or a if (a is None or b is None) and 'variable' in (a, b) else 'maybe' if None in (a, b) or 'maybe' in (a, b) else a
    return out


def is_one_list(header):
    """Whether the parameters of an environment are listed in one pair of brackets, or are none."""
    header = header.strip()
    if not header:
        return True
    if header[0] != '[' or partner(header, 0) != len(header) - 1:
        return re.fullmatch(r'\[\s*\d\s*\]\s*\[.*\]', header, re.S) is not None
    return not any(re.match(r'\s*%s(?:\s+%s)?\s*:(?!\s*(?:value|verbatim|address)\s*(?:=|\Z))' % (WORD, WORD), p) for p in parted(header[1:-1]))


def rule_of(width, height, depth):
    """The \\rule that is a \\vrule of these sizes, or None where it has to be worked out."""
    amount = re.compile(r'\s*(-?(?:\d+\.?\d*|\.\d+))(%s)?\s*\Z' % UNIT)
    down, high = amount.match(depth), amount.match(height)
    if down and float(down[1]) == 0:
        return f'\\rule{{{width.strip()}}}{{{height.strip()}}}'
    if not down or not high or down[2] != high[2]:
        return None
    whole = ('%.6f' % (float(high[1]) + float(down[1]))).rstrip('0').rstrip('.')
    under = down[1][1:] if down[1][0] == '-' else '-' + down[1]
    return f'\\rule[{under}{down[2] or ""}]{{{width.strip()}}}{{{whole}{down[2] or ""}}}'


# --- typefaces ----------------------------------------------------------------------------------------------------------

TITLES = {
    'alegreya': 'Alegreya', 'alegreyasans': 'Alegreya Sans', 'amharic': 'Noto Serif Ethiopic', 'amiri': 'Amiri', 'arabic': 'Noto Naskh Arabic',
    'assamese': 'Noto Serif Bengali', 'bengali': 'Noto Serif Bengali', 'bravura': 'Bravura', 'charis': 'Charis SIL', 'charm': 'Charm',
    'chess': 'Noto Sans Symbols 2', 'cinzel': 'Cinzel', 'cjkjp': 'Noto Serif JP', 'cjkkr': 'Noto Serif KR', 'cjksc': 'Noto Serif SC',
    'cjktc': 'Noto Serif TC', 'devanagari': 'Noto Serif Devanagari', 'ebgaramond': 'EB Garamond', 'emoji': 'Noto Emoji',
    'ethiopic': 'Noto Serif Ethiopic', 'ezra': 'Ezra SIL', 'galatia': 'Galatia SIL', 'gentium': 'Gentium Plus',
    'gentiumbook': 'Gentium Book Plus', 'greatvibes': 'Great Vibes', 'gujarati': 'Noto Serif Gujarati', 'gurmukhi': 'Noto Serif Gurmukhi',
    'hebrew': 'Noto Serif Hebrew', 'hindi': 'Noto Serif Devanagari', 'japanese': 'Noto Serif JP', 'jetbrains': 'JetBrains Mono',
    'kannada': 'Noto Serif Kannada', 'korean': 'Noto Serif KR', 'lmmono': 'Latin Modern Mono', 'lmroman': 'Latin Modern Roman',
    'lmsans': 'Latin Modern Sans', 'montecarlo': 'MonteCarlo', 'newcm': 'New Computer Modern', 'nosifer': 'Nosifer', 'noto': 'Noto Serif',
    'notosans': 'Noto Sans', 'petaluma': 'Petaluma', 'petrona': 'Petrona', 'playfair': 'Playfair Display', 'pt': 'PT Sans Narrow',
    'punjabi': 'Noto Serif Gurmukhi', 'roboto': 'Roboto', 'rubik-wet-paint': 'Rubik Wet Paint', 'tamil': 'Noto Serif Tamil',
    'telugu': 'Noto Serif Telugu', 'thai': 'Charm', 'tigrinya': 'Noto Serif Ethiopic',
}
# What stands for the sans-serif and the monospaced letters of a typeface that has such a companion.
SANS = {'noto': 'Noto Sans', 'lmroman': 'Latin Modern Sans', 'alegreya': 'Alegreya Sans'}
MONO = {'lmroman': 'Latin Modern Mono'}
IS_SANS = {'alegreyasans', 'lmsans', 'notosans', 'pt', 'roboto'}
IS_MONO = {'jetbrains', 'lmmono'}
STYLES = {'regular': '', 'bold': r'\bfseries', 'italic': r'\itshape', 'slanted': r'\slshape', 'smallcaps': r'\scshape',
          'sans': r'\sffamily', 'mono': r'\ttfamily', 'bolditalic': r'\bfseries\itshape'}
WEIGHTS = {'thin': 'Thin', 'extralight': 'ExtraLight', 'light': 'Light', 'medium': 'Medium', 'semibold': 'SemiBold', 'demibold': 'SemiBold',
           'extrabold': 'ExtraBold', 'black': 'Black'}
NUMBERS = {'oldstyle': 'OldStyle', 'onum': 'OldStyle', 'lining': 'Lining', 'lnum': 'Lining', 'proportional': 'Proportional',
           'pnum': 'Proportional', 'tabular': 'Monospaced', 'tnum': 'Monospaced', 'zero': 'SlashedZero'}
LIGATURES = {'liga': 'Common', 'dlig': 'Rare', 'hlig': 'Historic', 'calt': 'Contextual'}


def features_of(words):
    """The options of \\addfontfeatures for the words of a \\fontfeatures, or None where one is not known."""
    found = collections.OrderedDict()
    for word in re.split(r'[\s,]+', words.strip()):
        m = re.fullmatch(r'([+-]?)([a-z]+|[a-z]{2}\d\d)', word)
        if not m:
            return None
        off, name = m[1] == '-', m[2]
        if name in NUMBERS and not off:
            found.setdefault('Numbers', []).append(NUMBERS[name])
        elif name in LIGATURES:
            found.setdefault('Ligatures', []).append(LIGATURES[name] + ('Off' if off else ''))
        elif re.fullmatch(r'(ss|cv)\d\d', name) and not off:
            found.setdefault('StylisticSet' if name[0] == 's' else 'CharacterVariant', []).append(str(int(name[2:])))
        elif len(name) == 4:
            found.setdefault('RawFeature', []).append(('-' if off else '+') + name)
        else:
            return None
    return ', '.join(f'{k}={v[0] if len(v) == 1 and k != "RawFeature" else "{" + ", ".join(v) + "}"}' for k, v in found.items())


class Faces:
    """The commands of typefaces, as docs/document-typefaces.md has them. Each rule takes the pieces and the index of its command."""

    @staticmethod
    def title(c, written):
        """The name of a typeface that is on every machine, in the form of the new commands, or None."""
        return TITLES.get(written.strip())

    @staticmethod
    def is_begin(c, items, i):
        """Whether nothing has been set yet: the command stands outside every group, and no text is before it."""
        if len(c.scopes) > 1:
            return False
        return not any(x.kind == 'txt' and re.search(r'\w', x.text) and not is_cs(items[max(0, n - 2)], 'set')
                       and not is_cs(items[max(0, n - 1)]) for n, x in enumerate(items[:i]))

    @staticmethod
    def typeface(c, items, i):
        node = items[i]
        k = past(items, i + 1)
        if not is_group(items, k):
            return [node], i + 1
        written = show(items[k].items)
        title = Faces.title(c, written)
        if written.strip() in ('\\docfont', 'docfont'):
            return [command('normalfont', node.at)], k + 1
        if not title:
            raise Skip(f'\\typeface{{{written}}}: the name that this typeface has in \\setmainfont or \\fontspec is not known')
        if len(c.scopes) > 1:
            return [command('fontspec', node.at), group([text(title)])], k + 1
        if Faces.is_begin(c, items, i):
            return [command('setmainfont', node.at), group([text(title)])], k + 1
        raise Skip(f'\\typeface{{{written}}} after text: \\setmainfont{{{title}}} is for the document from here on, \\fontspec{{{title}}} for these words')

    @staticmethod
    def font(c, items, i):
        node = items[i]
        k = past(items, i + 1, 0)
        if k >= len(items) or items[k].kind not in ('txt', 'cs', 'group'):
            return [node], i + 1
        written = show(items[k].items) if items[k].kind == 'group' else show([items[k]])
        n = past(items, k + 1, 0)
        size = None
        if is_group(items, n):
            size, end = show(items[n].items).strip(), n + 1
        elif n < len(items) and items[n].kind == 'txt' and re.fullmatch(NUMBER + UNIT + '?', items[n].text):
            size, end = items[n].text, n + 1
        elif n < len(items) and is_cs(items[n]) and c.is_value(items[n].text):
            size, end = show([items[n]]), n + 1
        if size is None:
            if c.fragment:
                return [node], i + 1
            raise Skip(f'\\font {written}: its size cannot be read')
        s = past(items, end, 0)
        style, weight = '', None
        words = show([items[s]]).strip('{}').lower().split() if s < len(items) and (items[s].kind == 'txt' or is_group(items, s)) else []
        if words and all(w in STYLES or w in WEIGHTS for w in words):
            weight = next((WEIGHTS[w] for w in words if w in WEIGHTS), None)
            style, end = ''.join(STYLES.get(w, '') for w in words), s + 1
        elif s < len(items) and is_cs(items[s]) and c.is_value(items[s].text):
            raise Skip(f'\\font {written}: its style is given to it')
        after = f'\\fontsize{{{size}}}{style}'
        name = written.strip()
        title = Faces.title(c, name)
        face = f'{{{title}}}'
        if weight:
            if not title or style not in ('', '\\itshape'):
                raise Skip(f'\\font {written} {" ".join(words)}: the options of \\fontspec name the face of a weight, as in [UprightFont=Cinzel Medium]')
            face += f'[ItalicFont={title} {weight} Italic]' if style else f'[UprightFont={title} {weight}]'
        if name in ('\\docfont', 'docfont'):
            now = '\\normalfont' + after
        elif name in ('\\headingfont', 'headingfont'):
            now = '\\normalfont\\headingfont' + after
        elif not title:
            raise Skip(f'\\font {written}: the name that this typeface has in \\setmainfont or \\fontspec is not known')
        elif len(c.scopes) > 1:
            now = f'\\normalfont\\fontspec{face}{after}'
        elif Faces.is_begin(c, items, i):
            now = f'\\setmainfont{face}{after}'
        else:
            raise Skip(f'\\font {written} after text: \\setmainfont is for the document from here on, \\fontspec for these words')
        if style and end < len(items) and items[end].kind == 'txt' and items[end].text[:1].isalpha():
            now += ' '
        # the space after a size or a style that is not there any more would be one of the text
        if is_space(items, end) and not style:
            del items[end]
        return read(now, strict=False, base=node.at), end

    @staticmethod
    def family(c, items, i):
        """\\sfdefault and \\ttdefault: the letters that a typeface has for the sans-serif or the monospaced."""
        node = items[i]
        k = past(items, i + 1)
        if not is_group(items, k):
            return [node], i + 1
        written = show(items[k].items).strip()
        is_sans = node.text == 'sfdefault'
        title = (SANS if is_sans else MONO).get(written) or (TITLES.get(written) if written in (IS_SANS if is_sans else IS_MONO) else None)
        now = 'setsansfont' if is_sans else 'setmonofont'
        if not title:
            raise Skip(f'\\{node.text}{{{written}}}: \\{now} takes the typeface itself, and which that is, is not known')
        return [command(now, node.at), group([text(title)])], k + 1

    @staticmethod
    def fontfeatures(c, items, i):
        node = items[i]
        k = past(items, i + 1)
        if not is_group(items, k):
            return [node], i + 1
        written = show(items[k].items)
        found = features_of(written) if written.strip() else None
        if not found:
            raise Skip(f'\\fontfeatures{{{written}}}: \\addfontfeatures has these by other names, and one is not known')
        return [command('addfontfeatures', node.at), group([text(found)])], k + 1

    @staticmethod
    def loadfont(c, items, i):
        node = items[i]
        k = past(items, i + 1)
        file = past(items, k + 1) if is_group(items, k) else k
        name = show(items[k].items).strip() if is_group(items, k) else ''
        if not is_group(items, file):
            if c.fragment and not name:
                return [node], i + 1
            raise Skip('\\loadfont with a style: \\newfontfamily has BoldFont, ItalicFont and the others for the files of one family')
        if not re.fullmatch(LETTERS, name):
            raise Skip(f'\\loadfont{{{name}}}: \\newfontfamily makes a command of the name, which is of letters')
        c.note(node.at, f'\\{name} is the command for this typeface now, in the place of \\typeface{{{name}}} and \\font {name}')
        return [command('newfontfamily', node.at), command(name), group(items[file].items)], file + 1

    @staticmethod
    def setting(c, items, i, name, value, end):
        """\\set of a typeface: `monofont` with a `monoscale` beside it, `codefont` and `verbatimfont`. None for another."""
        at = items[i].at
        if name in ('monofont', 'monoscale'):
            given = {name: show(value.items).strip() if value else None}
            k = past(items, end)
            m = past(items, k + 1, 0) if k < len(items) else k
            if k < len(items) and is_cs(items[k], 'set') and m < len(items) and items[m].kind in ('txt', 'cs') and items[m].text in (
                    'monofont', 'monoscale') and items[m].text != name and is_group(items, past(items, m + 1, 0)):
                other = past(items, m + 1, 0)
                given[items[m].text] = show(items[other].items).strip()
                end = other + 1
            title, scale = TITLES.get(given.get('monofont') or ''), given.get('monoscale')
            if not title:
                raise Skip(f'\\set {name}: \\setmonofont{{…}}[Scale=…] has the typeface and its size together')
            if scale is not None and not re.fullmatch(NUMBER + '|matchlowercase', scale):
                raise Skip(f'\\set monoscale {{{scale}}}: Scale is a number or MatchLowercase')
            scale = {'matchlowercase': 'MatchLowercase'}.get(scale, scale)
            return [command('setmonofont', at), group([text(title)]), text(f'[Scale={scale}]' if scale else '')], end
        if name in ('codefont', 'verbatimfont'):
            title = TITLES.get(show(value.items).strip()) if value else None
            if not title:
                raise Skip(f'\\set {name}: \\setfontfamily\\{name}{{…}} takes the typeface itself, and which that is, is not known')
            return [command('setfontfamily', at), command(name), group([text(title)])], end
        if name in ('codefeatures', 'verbatimfeatures'):
            raise Skip(f'\\set {name}: they are options of \\setfontfamily\\{name[:-8]}font now')
        return None

    @staticmethod
    def definition(c, items, i, name, body, end):
        """A definition of \\docfont or \\headingfont."""
        written = show(body.items).strip()
        if name == 'docfont':
            raise Skip(f'\\docfont goes: \\setmainfont says what \\normalfont is, and here it would be {TITLES.get(written, written)}')
        if written in ('\\docfont', 'docfont'):
            c.define(name)
            return [command('renewcommand', items[i].at), group([command(name)]), group([command('rmfamily')])], end
        if written in ('\\rmfamily', '\\sffamily', '\\ttfamily') or written.startswith('\\fontspec'):
            return None
        if written not in TITLES:
            raise Skip(f'\\headingfont is {written}: \\setfontfamily\\headingfont{{…}} takes the typeface itself, and which that is, is not known')
        return [command('setfontfamily', items[i].at), command(name), group([text(TITLES[written])])], end


FACES = {'typeface': Faces.typeface, 'font': Faces.font, 'sfdefault': Faces.family, 'ttdefault': Faces.family,
         'fontfeatures': Faces.fontfeatures, 'loadfont': Faces.loadfont}

# --- avin and Markdown --------------------------------------------------------------------------------------------------

STRING = re.compile(r'//[^\n]*|(?:\b(raw|s|f))?("""|")|\'(?:\\.[^\'\n]*|[^\'\\\n])\'')
IS_CODE = re.compile(r'\\%s|\\[-/]' % LETTERS)
# What stands before the title of a test, which is prose.
TITLE = re.compile(r'@test\(\s*\Z')
# A sentence about a command, and no code.
MESSAGE = re.compile(r'(?:[^\\\n{}]*: )?\\%s: |[A-Z][^\\{}]*\s\\%s[^{}\\]*\Z|(?:the|a|an|[a-z]+ing) [^\\{}]*\s\\%s[^{}\\]*\Z|'
                     r'\\%s\b[^{}\\\n]*\s(?:is|are|needs?|takes?|cannot|not|must|expects?|requires?|wants?|unknown|has|have|paints)\s' % ((LETTERS,) * 4))
OPTION_NAMES = {name for names, _ in OPTIONS.values() for name in names}


def renamed_in(sentence):
    """A sentence about commands with the names that they have now, and nothing else changed."""
    return re.sub(r'\\(%s)' % LETTERS, lambda m: '\\' + (NAMES.get(m[1]) or OWN.get(m[1]) or m[1]), sentence)


class Literal:
    """A string of avin: its words as texish reads them, in which one character stands for each hole and for what is written in another way than
    `written` would write it."""

    def __init__(self, source, start, prefix, quotes, body, end):
        self.start, self.end, self.prefix, self.quotes, self.body = start, end, prefix, quotes, body
        self.spelling = {}
        out, i = [], 0
        has_holes = prefix in ('s', 'f')
        first = body[:re.match(r'\n?', body).end()] if quotes == '"""' else ''

        def hold(piece):
            c = chr(FIRST_HOLE + len(self.spelling))
            self.spelling[c] = piece
            out.append(c)

        while i < len(body):
            c = body[i]
            if c == '\\' and prefix != 'raw':
                m = re.compile(r'\\(u\{[^}]*\}|.)', re.S).match(body, i)
                simple = {'\\': '\\', '"': '"', 'n': '\n', 't': '\t'}.get(m[1])
                if simple and self.spelled(simple) == m[0]:
                    out.append(simple)
                else:
                    hold(m[0])
                i = m.end()
            elif c == '$' and has_holes:
                m = re.compile(r'\$(?:\$|"|%s)' % WORD).match(body, i)
                if body.startswith('${', i):
                    end = hole_end(body, i + 1)
                    hold(body[i:end])
                    i = end
                elif m:
                    hold(m[0])
                    i = m.end()
                else:
                    out.append(c)
                    i += 1
            else:
                if self.spelled(c) != c:
                    hold(c)
                else:
                    out.append(c)
                i += 1
        self.words = ''.join(out)

    def spelled(self, c):
        """How the string has to write a character, or None where it cannot."""
        if self.prefix == 'raw':
            return None if c == '"' and self.quotes == '"' else c
        if c == '\\':
            return '\\\\'
        if c == '"' and self.quotes == '"':
            return '\\"'
        if c == '\n' and self.quotes == '"':
            return '\\n'
        if c == '\t' and self.quotes == '"':
            return '\\t'
        return c

    def written(self, words):
        """The body of the string for these words, or None where they cannot be written in it."""
        if [c for c in words if is_hole(c)] != [c for c in self.words if is_hole(c)]:
            return None
        out = []
        for c in words:
            piece = self.spelling.get(c) if is_hole(c) else self.spelled(c)
            if piece is None:
                return None
            if c == '$' and self.prefix in ('s', 'f') and not is_hole(c):
                piece = '$$' if '$' not in self.words else '$'
            out.append(piece)
        return ''.join(out)


def hole_end(s, i):
    """The index after the hole of a string that opens with the brace at `i`."""
    depth = 0
    while i < len(s):
        if s[i] == '"':
            i += 1
            while i < len(s) and s[i] != '"':
                i += 2 if s[i] == '\\' else 1
        depth += (s[i:i + 1] == '{') - (s[i:i + 1] == '}')
        i += 1
        if not depth:
            break
    return i


def literals(source):
    """The strings and the comments of an avin source, in their order: (start, end, Literal or None)."""
    i = 0
    while True:
        m = STRING.search(source, i)
        if not m:
            return
        i = m.end()
        if m[0].startswith('//'):
            yield m.start(), i, None
        elif m[2]:
            start = i
            while i < len(source) and not source.startswith(m[2], i):
                if source[i] == '\\' and not (m[1] == 'raw' and m[2] == '"""'):
                    i += 2
                elif source.startswith('$"', i) and m[1] in ('s', 'f') and m[2] == '"':
                    i += 2
                elif source.startswith('${', i) and m[1] in ('s', 'f'):
                    i = hole_end(source, i + 1)
                else:
                    i += 1
            body, i = source[start:i], i + len(m[2])
            yield m.start(), i, Literal(source, start, m[1] or '', m[2], body, i)


class Files:
    """The conversion of files, each by its sort."""

    def __init__(self, options=(), packages=()):
        self.options = set(options)
        self.converter = Converter(options, packages)
        self.inputs = {}  # file: the names that there are where it is read, and what its reader defines

    def note(self, at, why):
        self.converter.note(at, why)

    def learn(self, paths):
        """Reads the files first, for those that others read."""
        self.converter.given = {os.path.basename(path)[:-7]: path for path in paths if path.endswith('.texish')}
        for path in paths:
            if path.endswith(('.avin', '.md')):
                continue
            learned = self.converter.analysed(path)
            for read_there, names in learned.inputs.items():
                before = self.inputs.get(read_there)
                self.inputs[read_there] = (names if before is None else merged(names, before[0]), learned)

    def file(self, path):
        source = contents(path)
        self.converter.path = path
        self.converter.place = lambda at: source.count('\n', 0, at) + 1
        if path.endswith('.avin'):
            return self.avin(source, path)
        if path.endswith('.md'):
            return self.markdown(source, path)
        names, reader = self.inputs.get(os.path.realpath(path), ({}, None))
        found = Learned()
        if reader:
            found.take(reader)
            found.names = {}
        return self.converter.convert(source, path, found, start=names)

    def words(self, source, path, place, known_packages=()):
        """Code between backticks and bare commands in prose."""
        self.converter.path, self.converter.place = path, place
        self.converter.scopes, self.converter.learned = [Scope('document')], Learned()
        self.converter.here = Learned()
        for name in known_packages:
            self.converter.load(self.converter.analysed(self.converter.package_path(name)))
            self.converter.here.packages.add(name)
        return self.converter.in_words(source)

    # --- avin

    def avin(self, source, path, first_line=0):
        """The strings of the tests, and the comments of every file."""
        is_test = '/tests/' in os.path.abspath(path) or path.endswith('.md')
        lines = lambda at: source.count('\n', 0, at) + 1 + first_line
        out, i, found = [], 0, list(literals(source))
        n = 0
        self.around = Learned()
        loaded = {x.strip() for _, _, literal in found if literal
                  for names in re.findall(r'\\use(?:package)?\s*\{([^{}]*)\}', literal.words) for x in names.split(',')}
        for name in sorted(loaded | {p for p in re.findall(r'/tests/([^/]+)/', os.path.abspath(path))}):
            self.around.take(self.converter.analysed(self.converter.package_path(name)))
            self.around.packages.add(name)
        while n < len(found):
            start, end, literal = found[n]
            out.append(source[i:start])
            if literal is None:
                stop = n
                while stop + 1 < len(found) and found[stop + 1][2] is None and re.fullmatch(r'\n[ \t]*', source[found[stop][1]:found[stop + 1][0]]):
                    stop += 1
                block = source[start:found[stop][1]]
                words = self.words(re.sub(r'(?m)^[ \t]*//', '', block), path, lambda at: lines(start))
                marks = re.findall(r'(?m)^[ \t]*//', block)
                turned = words.split('\n')
                out.append('\n'.join(m + t for m, t in zip(marks, turned)) if len(marks) == len(turned) else block)
                i, n = found[stop][1], stop + 1
                continue
            together = [literal]
            while n + len(together) < len(found) and found[n + len(together)][2] and re.fullmatch(
                    r'\s*\+\s*', source[together[-1].end:found[n + len(together)][0]]):
                together.append(found[n + len(together)][2])
            last = together[-1].end
            if is_test and any(IS_CODE.search(x.words) for x in together):
                out.append(self.strings(source, start, together, path, lines))
            else:
                out.append(source[start:last])
            i, n = last, n + len(together)
        return ''.join(out) + source[i:]

    def strings(self, source, start, together, path, lines):
        """Strings that a `+` joins, converted as one document."""
        words, taken = '', []
        for literal in together:
            own = literal.words
            shift = len(''.join(taken))
            if shift:
                own = ''.join(chr(ord(c) + shift) if is_hole(c) else c for c in own)
                literal.spelling = {chr(ord(c) + shift): v for c, v in literal.spelling.items()}
                literal.words = own
            taken += list(literal.spelling)
            words += (JOIN if words else '') + own
        c = self.converter
        at_line = lines(start)
        c.path = path
        c.place = lambda at: at_line + words.count('\n', 0, at) if together[0].quotes == '"""' else at_line
        whole = source[start:together[-1].end]
        if TITLE.search(source, 0, start):
            turned = renamed_in(words)
        elif MESSAGE.match(words):
            turned = renamed_in(words)
            if turned != words:
                c.note(0, f'taken to be a message of texish, about {IS_CODE.search(words)[0]}: the name in it is changed, and nothing else')
        else:
            found = Learned()
            found.take(self.around)
            found.names = {}
            c.beside = self.around.names
            turned = c.convert(words, path, found, strict=False, known_packages=['document'])
            c.beside = {}
            if turned != words and re.search(r'\\(?:raggedbottom|flushbottom)\Z', turned) and re.match(r'\s*\+', source[together[-1].end:]):
                turned += '{}'
        if turned == words:
            return whole
        pieces = turned.split(JOIN)
        bodies = [x.written(p) for x, p in zip(together, pieces)] if len(pieces) == len(together) else [None]
        if None in bodies:
            c.note(0, 'the new form cannot be written in this string, as what is put in would move or a " would end it')
            return whole
        out, i = '', start
        for literal, body in zip(together, bodies):
            out += source[i:literal.start] + body
            i = literal.start + len(literal.body)
        return out + source[i:together[-1].end]

    # --- Markdown

    def package_of(self, path):
        """The package that a page is about."""
        folder, file = os.path.split(os.path.abspath(path))
        manifest = os.path.join(folder, 'texish.hocon')
        if file == 'README.md' and os.path.isfile(manifest):
            m = re.search(r'^\s*name = "([^"]+)"', contents(manifest), re.M)
            return [m[1]] if m else []
        return [file[:-3]] if os.path.basename(folder) == 'packages' and file != 'README.md' else []

    def markdown(self, source, path):
        packages = self.package_of(path)
        out, words, first, i = [], [], 1, 0
        lines = source.split('\n')

        # what a page speaks of is what `document` and the packages in its examples have
        around = {}
        for name in ['document'] + [x.strip() for names in re.findall(r'\\use(?:package)?\s*\{([^{}]*)\}', source) for x in names.split(',')]:
            around.update(self.converter.analysed(self.converter.package_path(name)).names)

        def flush():
            if words:
                self.converter.beside = around
                out.extend(self.prose('\n'.join(words), path, first, packages).split('\n'))
                self.converter.beside = {}
                words.clear()

        while i < len(lines):
            fence = re.match(r'( *)(```+)\s*(\w*)(.*)$', lines[i])
            if not fence:
                if not words:
                    first = i + 1
                words.append(lines[i])
                i += 1
                continue
            flush()
            j = i + 1
            while j < len(lines) and lines[j].strip() != fence[2]:
                j += 1
            body = lines[i + 1:j]
            indent = fence[1]
            if fence[3] in ('texish', 'avin') and all(x.startswith(indent) or not x.strip() for x in body):
                inner = '\n'.join(x[len(indent):] for x in body)
                at = i + 2
                c = self.converter
                c.path, c.place = path, lambda offset: at + inner.count('\n', 0, offset)
                if fence[3] == 'avin':
                    turned = self.avin(inner, path, at - 1)
                else:
                    found = Learned()
                    start = {}
                    for name in packages:
                        learned = c.analysed(c.package_path(name) or os.path.join(os.path.dirname(os.path.abspath(path)), name + '.texish'))
                        found.take(learned)
                        if not re.search(r'\\use(?:package)?\s*\{\s*%s\s*\}' % name, inner):
                            start.update(learned.names)
                    turned = c.convert(inner, path, found, strict=False, start=start, known_packages=packages)
                    turned = c.in_comments(turned)
                    if fence[4].strip() == 'error' and turned != inner:
                        c.note(0, 'an example of a mistake has changed: is it the mistake still, and the message below the same?')
                body = [indent + x if x else x for x in turned.split('\n')] if body else body
            out += [lines[i]] + body + lines[j:j + 1]
            i = j + 1
        flush()
        return '\n'.join(out)

    def prose(self, source, path, first, packages):
        """What stands between backticks. A name of an option with a colon, alone, is listed: whose option it is, is not said."""
        out, i = [], 0
        for m in re.finditer(r'(`+)(?!`)(.+?)(?<!`)\1(?!`)', source, re.S):
            line = first + source.count('\n', 0, m.start())
            code = m[2].replace(r'\|', '|') if '|' in m[2] else m[2]
            alone = re.fullmatch(r'(%s):(?!//)(\{.*\}|[^\s:{}]+)?' % WORD, code)
            alone = alone if alone and alone[1] in OPTION_NAMES else None
            if MESSAGE.match(code + ' '):
                turned = renamed_in(code)
            elif alone and alone[2]:
                is_switch = any(alone[1] in names for names in SWITCHES.values())
                turned = f'{alone[1]}={self.words(alone[2], path, lambda at: line, packages)}'
                if is_switch and alone[2] in ('on', 'off'):
                    turned = alone[1] + ('' if alone[2] == 'on' else '=false')
                for old, new in FUNCTIONS.items():
                    turned = re.sub(r'(?<![\w\\.])%s\(' % old, new + '(', turned)
            else:
                turned = self.words(code, path, lambda at: line, packages)
            self.converter.place = lambda at: line
            if code != m[2] and turned != code:
                turned = turned.replace('|', r'\|')
            elif turned == code:
                turned = m[2]
            if alone and not alone[2]:
                self.note(0, f'`{code}`: an option is written {alone[1]}=… in brackets now')
            for name in ('def', 'gdef', 'vskip', 'hskip', 'columns', 'pdfinfo'):
                if turned != code and re.fullmatch(r'\\%s' % name, code):
                    self.note(0, f'`{code}` is `{turned}` now; the words around it may have to say it otherwise')
            out += [source[i:m.start()], m[1], turned, m[1]]
            i = m.end()
        return ''.join(out) + source[i:]


def main():
    arguments, options, packages, files, dry, count = sys.argv[1:], set(), [], [], False, False
    while arguments:
        a = arguments.pop(0)
        if a == '--dry':
            dry = True
        elif a == '--count':
            count = True
        elif a in ('--typefaces', '--printed'):
            options.add(a[2:])
        elif a == '--packages' and arguments:
            packages.append(arguments.pop(0))
        elif a.startswith('-'):
            sys.exit(__doc__.split('\n\n')[1])
        else:
            files.append(a)
    if not files:
        sys.exit(__doc__.split('\n\n')[1])
    sys.setrecursionlimit(20000)
    converter = Files(options, packages)
    converter.learn(files)
    results, failed = [], False
    for path in files:
        listed = len(converter.converter.notes)
        try:
            source = contents(path)
            turned = converter.file(path)
        except (ValueError, OSError) as error:
            print(f'{path}:{error}', file=sys.stderr)
            failed = True
            continue
        difference = list(difflib.unified_diff(source.split('\n'), turned.split('\n'), path, path, n=0, lineterm=''))
        changed = sum(line[0] == '+' for line in difference[2:])
        if count:
            print(f'{changed}\t{len(converter.converter.notes) - listed}\t{path}')
        elif dry and difference:
            print('\n'.join(difference))
        if turned != source:
            results.append((path, turned))
    if not dry:
        for path, turned in results:
            with open(path, 'w', encoding='utf-8') as out:
                out.write(turned)
    for path, line, why in converter.converter.notes:
        print(f'{path}:{line}: {why}', file=sys.stderr)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
