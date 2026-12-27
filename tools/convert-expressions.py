#!/usr/bin/env python3
"""Turns the older forms of computing in texish, \\calc and conditions with the command in front, into expressions.

    tools/convert-expressions.py [--also DIR]... FILE...      rewrites the files, and lists on stderr what a person decides
    tools/convert-expressions.py --dry FILE...                prints what would be written

The macros of packages/ and of the files are known by their definitions, since what an argument may be depends on them.
A parameter that is computed with becomes `x=` where every argument given to it in the files read is a number, a
variable or a sum; the others stay. What the tool cannot turn it leaves as it was.
"""
import collections
import glob
import os
import re
import sys

OLD = {'calc', '+', '-', '*', '/', '=', '!=', '<', '>', '<=', '>=', 'round', 'mapget', 'maphas', 'contains', 'nth'}
COMPARE = {'=': '=', '!=': '!=', '<': '<', '>': '>', '<=': '<=', '>=': '>='}
# commands that are functions too, and how many arguments they take
CALLED = {
    'append': 2, 'arabic': 1, 'cat': 2, 'characters': 1, 'chr': 1, 'chunk': 2, 'concat': 2, 'counterexists': 1, 'counterparent': 1,
    'downcase': 1, 'endswith': 2, 'fixed': 2, 'haslabel': 1, 'hasnumber': 1, 'head': 1, 'indexof': 2, 'isvoid': 1, 'join': 2,
    'keys': 1, 'last': 1, 'maximum': 1, 'minimum': 1, 'numeral': 1, 'ord': 1, 'padd': 2, 'pdist': 2, 'pmid': 2,
    'pnormalize': 1, 'pperp': 1, 'prepend': 2, 'pscale': 2, 'psub': 2, 'put': 3, 'range': 2, 'repeat': 2, 'replace': 3,
    'reverse': 1, 'size': 1, 'slice': 3, 'sort': 1, 'split': 2, 'startswith': 2, 'tail': 1, 'total': 1, 'trim': 1,
    'upcase': 1, 'value': 1, 'values': 1, 'words': 1, 'xof': 1, 'yof': 1,
}
# those of them whose arguments are numbers, by position
NUMBERS_OF = {'chunk': {1}, 'fixed': {0, 1}, 'range': {0, 1}, 'repeat': {1}, 'slice': {1, 2}, 'put': {1}, 'chr': {0}}
# those whose arguments are texts, where digits are a text too
TEXTS_OF = {
    'characters': {0}, 'downcase': {0}, 'endswith': {0, 1}, 'join': {1}, 'ord': {0}, 'repeat': {0}, 'replace': {0, 1, 2},
    'split': {0, 1}, 'startswith': {0, 1}, 'trim': {0}, 'upcase': {0}, 'words': {0},
}
# the largest number that an expression takes
LARGEST = 9007199254740991
FUNCTIONS = set('''sin cos tan asin acos atan atan2 sinh cosh tanh sind cosd tand asind acosd atand atan2d deg rad sqrt cbrt
    exp ln log log2 logb pow hypot abs floor ceil trunc round sign mod min max bitand bitor bitxor bitnot shl shr'''.split())
# commands whose next argument is one number
AMOUNT = {
    'vskip', 'hskip', 'kern', 'raise', 'lower', 'vspace', 'hspace', 'linewidth', 'opacity', 'fillopacity', 'strokeopacity',
    'rotate', 'needspace', 'makeroom', 'fontsize', 'raisebox',
}
# commands whose next two arguments are
TWO = {'range', 'cutout'}
# commands whose next argument is a list of numbers and points: how many of its numbers are points, from the left
POINTS = {
    'line': 99, 'polyline': 99, 'polygon': 99, 'curveto': 6, 'quadto': 4, 'moveto': 2, 'lineto': 2, 'at': 2, 'rect': 2,
    'circle': 2, 'arc': 2, 'ellipse': 2, 'arrow': 99, 'curve': 99, 'point': 2, 'translate': 2, 'fontglyph': 2, 'glyph': 2,
    'scale': 0, 'grid': 0, 'dash': 0,
}
# commands of a box, which take its name
OF_A_BOX = {'wd', 'ht', 'dp', 'isvoid'}
RESERVED = {'and', 'or', 'not', 'in', 'true', 'false', 'none', 'given'}
NAME = re.compile(r'[A-Za-z][A-Za-z0-9_]*\Z')
NUMBER = re.compile(r'[+-]?(\d+\.?\d*|\.\d+)(pt|pc|in|cm|mm|em|ex)?\Z')

ATOM, POWER, PRODUCT, SUM, TEST, NOT, ALL = 9, 8, 7, 6, 5, 4, 3


class Group:
    def __init__(self, items, opened='{', closed='}'):
        self.items, self.opened, self.closed = items, opened, closed


def tokens(s):
    """The pieces of a source: commands, braces, white space, comments and runs of other characters."""
    out, i, n = [], 0, len(s)
    depth = []
    while i < n:
        c = s[i]
        if c == '\\':
            m = re.compile(r'\\([A-Za-z]+|!=|<=|>=|.|\Z)', re.S).match(s, i)
            out.append(('cs', m[1]))
            i = m.end()
        elif c in '{}':
            if c == '{':
                depth.append(i)
            elif depth:
                depth.pop()
            out.append((c, c))
            i += 1
        elif c.isspace():
            if c == '\n':
                depth = [-1 for _ in depth]
            m = re.compile(r'[ \t]+|\n').match(s, i)
            out.append(('ws', m[0] if m else c))
            i = m.end() if m else i + 1
        elif s.startswith('//', i) and not (i and s[i - 1] == ':') and not (depth and depth[-1] >= 0 and closes(s, i)):
            j = s.find('\n', i)
            j = n if j < 0 else j
            out.append(('com', s[i:j]))
            i = j
        else:
            m = re.compile(r'/?[^\\{}\s/]*').match(s, i)
            j = max(m.end(), i + 1)
            if out and out[-1][0] == 'txt':
                out[-1] = ('txt', out[-1][1] + s[i:j])
            else:
                out.append(('txt', s[i:j]))
            i = j
    return out


def closes(s, i):
    """Whether a group that is open at `i` ends on the same line."""
    depth = 0
    for c in re.sub(r'\\.', '', s[i:].split('\n', 1)[0]):
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth < 0:
                return True
    return False


def tree(s):
    stack = [[]]
    for kind, text in tokens(s):
        if kind == '{':
            stack.append([])
        elif kind == '}':
            if len(stack) == 1:
                raise ValueError('a brace too many')
            inner = stack.pop()
            stack[-1].append(Group(inner))
        else:
            stack[-1].append((kind, text))
    if len(stack) > 1:
        raise ValueError('a brace is not closed')
    return stack[0]


def shown(items):
    out = []
    for item in items:
        if isinstance(item, Group):
            out.append('{' + shown(item.items) + '}')
        elif item[0] == 'cs':
            out.append('\\' + item[1])
        else:
            out.append(item[1])
    return ''.join(out)


def blank(item):
    return not isinstance(item, Group) and item[0] in ('ws', 'com')


def core(items):
    """The items without the white space at both ends, and out of braces around the whole."""
    items = list(items)
    while items and blank(items[0]):
        items.pop(0)
    while items and blank(items[-1]):
        items.pop()
    return core(items[0].items) if len(items) == 1 and isinstance(items[0], Group) else items


def cs(item, name=None):
    return not isinstance(item, Group) and item[0] == 'cs' and (name is None or item[1] == name)


class Macro:
    def __init__(self, params, file=''):
        self.file = file
        self.params = params  # (name, kind, takes a value)

    @property
    def needed(self):
        return [p for p in self.params if p[1] in ('arg', 'raw')]


def header(items, i):
    """The parameters of a definition from `i`, with where its body is."""
    text, start = '', i
    while i < len(items) and not isinstance(items[i], Group):
        text += shown([items[i]])
        i += 1
    if i >= len(items) or '\n' in text.strip():
        return None
    # a default may be a group
    while text.count('[') > text.count(']') and i < len(items):
        text += shown([items[i]])
        i += 1
        while i < len(items) and not isinstance(items[i], Group):
            text += shown([items[i]])
            i += 1
    if i >= len(items) or not isinstance(items[i], Group):
        return None
    params = []
    for m in re.finditer(r'\[([A-Za-z]\w*)([:=]?)((?:[^\[\]])*)\]|<(\w+)>|(\*)|([A-Za-z]\w*)(=?)', text):
        if m[1]:
            params.append((m[1], 'opt', m[2] == '=', m[3]))
        elif m[4]:
            params.append((m[4], 'raw', False))
        elif m[5]:
            params.append(('star', 'star', False))
        else:
            params.append((m[6], 'arg', bool(m[7])))
    return params, i, start


class Converter:
    def __init__(self):
        self.macros = {}
        self.ambiguous = set()
        self.computed = collections.Counter()  # (macro, parameter) that is computed with
        self.passed = collections.defaultdict(set)  # (macro, parameter) handed on to these
        self.refused = {}  # (macro, parameter): an argument that is no expression
        self.texts = collections.defaultdict(int)
        self.valued = set()
        self.assigned = collections.defaultdict(list)
        self.notes = []
        self.variables = set()  # (file, name)
        self.scope = []  # the definitions around: (name, parameters)
        self.file = ''
        self.quiet = False
        self.in_comment = False

    # --- what is defined

    def learn(self, items):
        for i, item in enumerate(items):
            if isinstance(item, Group):
                self.learn(item.items)
            elif cs(item, 'def') or cs(item, 'newenvironment'):
                j = i + 1
                while j < len(items) and blank(items[j]):
                    j += 1
                if j >= len(items):
                    continue
                name = items[j]
                if isinstance(name, Group):
                    name = shown(name.items)
                elif name[0] in ('cs', 'txt'):
                    name = name[1]
                read = header(items, j + 1)
                if read and re.fullmatch(r'[A-Za-z]+', name):
                    if name in self.macros and [p[0] for p in self.macros[name].params] != [p[0] for p in read[0]]:
                        self.ambiguous.add(name)
                    self.macros[name] = Macro(read[0], self.file)
            elif cs(item) and item[1] in ('for', 'filter', 'transform', 'sortby') and i + 1 < len(items) and cs(items[i + 1]):
                self.assigned[items[i + 1][1]].append('…')
            elif cs(item, 'set'):
                j = i + 1
                while j < len(items) and blank(items[j]):
                    j += 1
                if j + 1 < len(items) and not isinstance(items[j], Group):
                    name = items[j][1]
                    k = j + 1
                    while k < len(items) and blank(items[k]):
                        k += 1
                    if k < len(items) and isinstance(items[k], Group):
                        self.variables.add((self.file, name))
                        self.assigned[name].append(shown(items[k].items).strip())

    def takes_value(self, macro, param):
        found = self.macros.get(macro)
        return bool(found) and ((macro, param) in self.valued or any(p[0] == param and p[2] for p in found.params))

    def note(self, what):
        if not self.quiet:
            self.notes.append(f'{self.file}: {self.scope[-1][0] if self.scope else "-"}: {what}')

    def param_used(self, name, how):
        """`how` is 'computed', 'text' or a (macro, parameter) it is handed on to."""
        for macro, params in reversed(self.scope):
            if any(p[0] == name for p in params):
                if how == 'computed':
                    self.computed[macro, name] += 1
                elif how == 'text':
                    self.texts[macro, name] += 1
                else:
                    self.passed[macro, name].add(how)
                return

    def macro_called(self, name):
        """The macro of the name, which a parameter of the name hides."""
        if any(p[0] == name for s in self.scope for p in s[1]):
            return None
        found = self.macros.get(name)
        # a variable of the file comes before a macro of another
        return None if found and found.file != self.file and (self.file, name) in self.variables else found

    # --- expressions

    def name(self, name, computed=False):
        self.param_used(name, 'computed' if computed else 'compared')
        return (name, ATOM) if NAME.match(name) and name not in RESERVED else ('\\' + name, ATOM)

    @staticmethod
    def within(part, level):
        text, own = part
        return text if own >= level else f'({text})'

    @staticmethod
    def quoted(text):
        if '"' not in text:
            return f'"{text}"', ATOM
        if "'" not in text:
            return f"'{text}'", ATOM
        return None

    @staticmethod
    def of_a_box(items, i):
        """A dimension of a box, `\\wd name`, with the index after it."""
        if items[i][1] in OF_A_BOX and i + 2 < len(items) and blank(items[i + 1]):
            box = items[i + 2]
            if not isinstance(box, Group) and box[0] == 'txt' and NAME.match(box[1]):
                return (f'{items[i][1]}("{box[1]}")', ATOM), i + 3
        return None

    def groups_after(self, items, i):
        found = []
        while i < len(items) and len(found) < 9:
            j = i
            while j < len(items) and blank(items[j]):
                j += 1
            if j < len(items) and isinstance(items[j], Group):
                found.append(items[j])
                i = j + 1
            else:
                break
        return found, i

    def value(self, items, computed=False, texts=False):
        """An argument that is read as a value, as an expression, or None."""
        # the spaces of a text are a part of it
        if items and '\n' not in shown(items) and all(not isinstance(x, Group) and x[0] in ('txt', 'ws') for x in items):
            text = shown(items)
            if text != text.strip() and not NUMBER.match(text.strip()):
                return self.quoted(text)
        items = core(items)
        if not items:
            return ('none', ATOM)
        if len(items) == 1 and cs(items[0]):
            name = items[0][1]
            if name.isalpha():
                return self.name(name, computed)
            return self.quoted('\\' + name)
        if cs(items[0]):
            box = self.of_a_box(items, 0)
            if box and box[1] == len(items):
                return box[0]
            called = self.called(items, 0, computed)
            if called and called[0] and called[1] == len(items):
                return called[0]
            if len(items) > 1 and all(isinstance(x, Group) for x in items[1:]) or cs(items[0], 'if') and (
                    self.parts(items, 0) or (0, 0, 0))[2] == len(items) - 1:
                return (shown(self.text(items)), ATOM)
            if items[0][1] in ('filter', 'transform', 'sortby', 'seq', 'map'):
                return None
            if len(items) == 2 and not isinstance(items[1], Group) and items[1][0] == 'txt':
                if re.fullmatch(r'\.[A-Za-z]\w*', items[1][1]):
                    return (items[0][1] + items[1][1], ATOM)
        if all(not isinstance(x, Group) and x[0] in ('txt', 'ws') for x in items):
            text = shown(items)
            digits = re.match(r'[+-]?(\d+)', text)
            large = digits and int(digits[1]) > LARGEST
            if NUMBER.match(text) and not re.match(r'0\d', text) and not large and not texts:
                return (text, ATOM if text[0] not in '+-' else PRODUCT)
            return self.quoted(text)
        if computed:
            return None
        if any(cs(x) and x[1] in ('if', 'ifx', 'set', 'global') for x in items):
            return None
        return self.quoted(shown(self.text(items)))

    def called(self, items, i, computed=False):
        """The call of the command at `i`, with the index after it, or None."""
        name = items[i][1]
        if name in ('mapget', 'maphas'):
            j = i + 1
            while j < len(items) and blank(items[j]):
                j += 1
            if j >= len(items) or isinstance(items[j], Group) or not re.fullmatch(r'[A-Za-z]+', items[j][1]):
                return None
            holder = self.name(items[j][1])[0]
            groups, end = self.groups_after(items, j + 1)
            if not groups:
                return None
            end = self.end_of(items, j + 1, 1)
            key = self.value(groups[0].items)
            if not key:
                return None
            if name == 'maphas':
                return (f'{self.within(key, SUM)} in {holder}', TEST), end
            word = re.fullmatch(r'"([A-Za-z]\w*)"', key[0])
            return (f'{holder}.{word[1]}' if word else f'{holder}[{key[0]}]', ATOM), end
        groups, end = self.groups_after(items, i + 1)
        if name == 'calc' and groups:
            return self.sum(groups[0].items), self.end_of(items, i + 1, 1)
        if name in ('+', '-', '*', '/') and len(groups) > 1:
            left, right = (self.value(g.items, True) for g in groups[:2])
            if not left or not right:
                return None
            level = SUM if name in '+-' else PRODUCT
            text = f'{self.within(left, level)} {name} {self.within(right, level + 1)}'
            return (text, level), self.end_of(items, i + 1, 2)
        if name in COMPARE and len(groups) > 1:
            return self.comparison(name, groups), self.end_of(items, i + 1, 2)
        if name in ('nth', 'contains', 'round') and len(groups) > 1:
            left, right = self.value(groups[0].items), self.value(groups[1].items, name != 'contains')
            if not left or not right:
                return None
            end = self.end_of(items, i + 1, 2)
            if name == 'nth':
                return (f'{self.within(left, ATOM)}[{right[0]}]', ATOM), end
            if name == 'contains':
                return (f'{self.within(right, SUM)} in {self.within(left, SUM)}', TEST), end
            return (f'round({left[0]}, {right[0]})', ATOM), end
        if name in CALLED and name not in self.macros:
            count = CALLED[name]
            if len(groups) < count:
                return None
            args = [self.value(g.items, k in NUMBERS_OF.get(name, ()), k in TEXTS_OF.get(name, ())) for k, g in enumerate(groups[:count])]
            if name == 'cat' and args[0] and args[1] == ('none', ATOM):
                # joined with nothing, to have a text: an expression compares a number and a text alike
                return args[0], self.end_of(items, i + 1, count)
            if None in args:
                return None
            return (f'{name}({", ".join(a[0] for a in args)})', ATOM), self.end_of(items, i + 1, count)
        macro = self.macro_called(name)
        if macro and name not in self.ambiguous:
            needed = macro.needed
            if len(groups) < len(needed) or any(p[1] in ('raw', 'star') for p in macro.params):
                return None
            if not needed:
                return (self.name(name)[0], ATOM), i + 1
            args = []
            for p, g in zip(needed, groups):
                self.argument(name, p[0], g)
                summed = self.takes_value(name, p[0]) and self.known(shown(core(g.items)))
                args.append(self.sum(core(g.items)) if summed else self.value(g.items))
            if None in args:
                return None
            return (f'{name}({", ".join(a[0] for a in args)})', ATOM), self.end_of(items, i + 1, len(needed))
        if not groups and name.isalpha() and name not in OLD:
            return self.name(name, computed), i + 1
        return None

    @staticmethod
    def end_of(items, i, count):
        while count:
            if isinstance(items[i], Group):
                count -= 1
            i += 1
        return i

    def argument(self, macro, param, group):
        """Notes what is given to a parameter."""
        items = core(group.items)
        text = shown(items)
        if self.in_comment:
            return
        if items and cs(items[0]) and items[0][1] in ('calc', '+', '-', '*', '/'):
            self.computed[macro, param] += 1
        if len(items) == 1 and cs(items[0]):
            self.param_used(items[0][1], (macro, param))
            if any(items[0][1] == p[0] for s in self.scope for p in s[1]):
                self.passed_from(items[0][1], macro, param)
        elif not NUMBER.match(text) and not self.known(text) and not (items and cs(items[0]) and (
                items[0][1] in ('calc', '+', '-', '*', '/', 'nth', 'mapget', 'size', 'round')
                or len(items) > 1 and all(isinstance(x, Group) for x in items[1:]))):
            if not (macro, param) in self.refused:
                self.refused[macro, param] = text

    def known(self, text):
        """Whether a text is a sum, or without a command a variable."""
        if '\\' in text and not re.search(r'[+*/-]', text):
            return False
        text = re.sub(r'\\([A-Za-z]+)', r'\1', text)
        words = re.findall(r'[A-Za-z_]\w*', text)
        around = {p[0] for s in self.scope for p in s[1]}
        return bool(words) and re.fullmatch(r'[\w.+*/() -]+', text) and all(
            w in self.assigned or w in around or w in FUNCTIONS for w in words)

    def passed_from(self, name, macro, param):
        for outer, params in reversed(self.scope):
            if any(p[0] == name for p in params):
                self.received = getattr(self, 'received', collections.defaultdict(set))
                self.received[macro, param].add((outer, name))
                return

    def sum(self, items):
        r"""What stood in a \calc."""
        items = [x for x in items if isinstance(x, Group) or x[0] != 'com']
        out, i = '', 0
        while i < len(items):
            item = items[i]
            if isinstance(item, Group):
                out += '(' + self.sum(item.items)[0] + ')'
                i += 1
            elif item[0] == 'cs' and item[1] in ('if', 'ifx') and self.parts(items, i):
                end = self.parts(items, i)[2] + 1
                out += shown(self.text(items[i:end]))
                i = end
            elif item[0] == 'cs' and self.of_a_box(items, i):
                part, i = self.of_a_box(items, i)
                out += part[0]
            elif item[0] == 'cs' and item[1].isalpha():
                macro = self.macro_called(item[1])
                takes = i + 1 < len(items) and isinstance(items[i + 1], Group)
                if macro and not macro.needed or not macro and not takes and item[1] not in CALLED and item[1] not in OLD:
                    if re.search(r'[\d.]\Z', out):
                        self.param_used(item[1], 'computed')
                        out += '\\' + item[1]
                    else:
                        out += self.name(item[1], True)[0]
                    i += 1
                    continue
                called = self.called(items, i, True)
                if not called and i + 1 < len(items) and isinstance(items[i + 1], Group):
                    # a command that is no function keeps its braces, and is an operand with them
                    end = i + 1
                    while end < len(items) and isinstance(items[end], Group):
                        end += 1
                    called = (shown(self.text(items[i:end])), ATOM), end
                if not called:
                    self.note(f'left in a sum: {shown(items)}')
                    out += '\\' + item[1]
                    i += 1
                    continue
                part, i = called
                alone = not out.strip() and i >= len(items)
                out += part[0] if part[1] == ATOM or alone else f'({part[0]})'
            elif item[0] == 'cs':
                out += '\\' + item[1]
                i += 1
            else:
                text = item[1]
                if item[0] == 'txt':
                    text = re.sub(r'(?<![\w\\])(and|or|xor|not)\(', r'bit\1(', text)
                    for word in re.findall(r'(?<![\w\\.])[A-Za-z_]\w*', text):
                        self.param_used(word, 'computed')
                elif '\n' in text:
                    text = ' '
                out += text
                i += 1
        out = re.sub(r'  +', ' ', out.strip())
        # what an argument needed around it, a variable does not
        while True:
            simpler = re.sub(r'(?<![\w\]])\((\\?[A-Za-z_]\w*|\d+(?:\.\d+)?|\w+\([^()]*\)|\w+\[[^\[\]()]*\])\)', r'\1', out)
            if whole(simpler, '(', ')'):
                simpler = simpler[1:-1].strip()
            simpler = re.sub(r'\A0 ?- ?(?=[\w(\\])', '-', simpler)
            if simpler == out:
                break
            out = simpler
        return out, level(out)

    # --- conditions

    def comparison(self, sign, groups):
        first, second = core(groups[0].items), core(groups[1].items)
        sign = COMPARE[sign]
        if len(first) > 1 and cs(first[0], 'size') and shown(second) in ('0', '1'):
            asks = {('>', '0'): '', ('!=', '0'): '', ('>=', '1'): '', ('=', '0'): 'not ', ('<', '1'): 'not '}
            asked = asks.get((sign, shown(second)))
            held, end = self.groups_after(first, 1)
            if asked is not None and len(held) == 1 and end == len(first):
                left = self.value(held[0].items)
                if left:
                    return f'{asked}given({left[0]})', NOT if asked else ATOM
        if not second and sign in ('=', '!='):
            left = self.value(first)
            return left and ((f'given({left[0]})', ATOM) if sign == '!=' else (f'not given({left[0]})', NOT))
        ordered = sign not in ('=', '!=')
        left, right = self.value(first, ordered), self.value(second, ordered)
        if not left or not right:
            return None
        return f'{self.within(left, SUM)} {sign} {self.within(right, SUM)}', TEST

    def condition(self, items):
        """The condition of an \\if as an expression, or None where it is one already or cannot be turned."""
        inner = core(items)
        if not inner or not cs(inner[0]):
            return None
        if len(inner) == 1:
            name = inner[0][1]
            how = LONE.get(name)
            if not name.isalpha():
                return None
            if how is None:
                self.note(f'a lone name in a condition: \\{name}, set to {sorted(set(self.assigned.get(name, [])))[:6]}')
                return None
            self.param_used(name, 'compared')
            return (how.format(name), ATOM)
        joined = self.logical(inner)
        if joined:
            return joined
        called = self.of_a_box(inner, 0) or self.called(inner, 0)
        if called and called[0] and called[1] == len(inner):
            size = re.fullmatch(r'size\((.*)\)', called[0][0])
            return (f'given({size[1]})', ATOM) if size and whole('(' + size[1] + ')', '(', ')') else called[0]
        value = self.value(inner)
        if value and value[1] == ATOM and value[0][0] not in '"\'':
            return value
        self.note(f'a condition left as it is: {shown(inner)}')
        return None

    def logical(self, items):
        r"""`a and b` for `\\if {a}b\\else 0\\fi`, `not a or b` for `\\if {a}b\\else 1\\fi`, and `not a`."""
        parts = self.parts(items, 0) if cs(items[0], 'if') else None
        if not parts or parts[2] != len(items) - 1 or parts[1] is None:
            return None
        group = items[parts[0] - 1]
        first = self.condition(group.items) or self.kept(group.items)
        then, other = core(items[parts[0]:parts[1]]), core(items[parts[1] + 1:parts[2]])
        answer = {'false': False, '0': False, 'true': True, '1': True}
        if not first or shown(other) not in answer:
            return None
        if shown(then) in answer:
            if answer[shown(then)] == answer[shown(other)]:
                return None
            return first if answer[shown(then)] else (opposite(first), NOT)
        second = self.condition(then)
        if not second:
            return None
        if answer[shown(other)]:
            return f'{opposite(first)} or {self.within(second, NOT)}', 2
        return f'{self.within(first, ALL)} and {self.within(second, ALL)}', ALL

    # --- text

    def has_old(self, items):
        return any(self.has_old(x.items) if isinstance(x, Group) else x[0] == 'cs' and x[1] in OLD for x in items)

    def is_old(self, items, i):
        """Whether the command at `i` is an older form, and not an accent or a hyphen."""
        name = items[i][1]
        if name.isalpha():
            return name in OLD
        return name in OLD and len(self.groups_after(items, i + 1)[0]) > 1

    def text(self, items):
        """`items` as the text of a document or a macro, with what is in it turned."""
        items = self.merged(list(items))
        out, i = [], 0
        while i < len(items):
            item = items[i]
            if isinstance(item, Group):
                out.append(Group(self.option(out, item) or self.text(item.items)))
                i += 1
                continue
            if item[0] == 'com':
                out.append(('com', self.comment(item[1])))
                i += 1
                continue
            if item[0] != 'cs':
                out.append(item)
                i += 1
                continue
            name = item[1]
            if name in ('def', 'newenvironment'):
                done = self.definition(items, i)
                if done:
                    out += done[0]
                    i = done[1]
                    continue
            elif name == 'set':
                done = self.setting(items, i)
                if done:
                    out += done[0]
                    i = done[1]
                    continue
            elif name in ('if', 'while'):
                j = i + 1
                while j < len(items) and blank(items[j]):
                    j += 1
                if j < len(items) and isinstance(items[j], Group):
                    turned = self.condition(items[j].items)
                    out += [item, ('ws', ' '), Group([('txt', turned[0])]) if turned else items[j]]
                    i = j + 1
                    continue
            elif name in ('filter', 'transform', 'sortby'):
                j = i + 1
                while j < len(items) and not isinstance(items[j], Group):
                    j += 1
                groups, end = self.groups_after(items, j)
                if len(groups) > 1 and self.has_old(groups[1].items):
                    turned = self.condition(groups[1].items) or self.value(groups[1].items)
                    if turned:
                        out += items[i:j] + [Group(self.text(groups[0].items)), Group([('txt', turned[0])])]
                        i = self.end_of(items, j, 2)
                        continue
            elif name in AMOUNT or name in POINTS or name in TWO:
                done = self.quantities(items, i, name)
                if done:
                    out += done[0]
                    i = done[1]
                    continue
            elif self.is_old(items, i):
                called = self.called(items, i)
                if called and called[0]:
                    out += [('cs', 'the'), Group([('txt', called[0][0])])]
                    i = called[1]
                    continue
                self.note(f'left as it is: {shown(items[i:i + 4])}')
            elif self.macro_called(name) and name not in self.ambiguous:
                done = self.call(items, i, name)
                out += done[0]
                i = done[1]
                continue
            self.param_used(name, 'text')
            out.append(item)
            i += 1
        return out

    def option(self, before, group):
        """What a group is where it is the value of an option of a command, `width:{…}`."""
        if not before or isinstance(before[-1], Group) or before[-1][0] != 'txt' or not re.search(
                r'(\A|[\s\[,])[a-z]+[:=]\Z', before[-1][1]):
            return None
        inner = core(group.items)
        if inner and cs(inner[0], 'calc'):
            called = self.called(inner, 0)
            if called[1] == len(inner):
                return [('txt', called[0][0])]
        return None

    def merged(self, items):
        r"""One condition in place of `\if {…} \if {…} … \fi \fi`, and a `not` for a branch with nothing in it."""
        i = len(items) - 1
        while i >= 0:
            if cs(items[i], 'if'):
                outer = self.parts(items, i)
                if outer and outer[1] is not None and all(
                        not isinstance(x, Group) and x[0] == 'ws' for x in items[outer[0]:outer[1]]):
                    group = items[outer[0] - 1]
                    asked = self.condition(group.items) or self.kept(group.items)
                    after = outer[1] + 1
                    while after < len(items) and not isinstance(items[after], Group) and items[after] == ('ws', ' '):
                        after += 1
                    if asked:
                        denied = opposite(asked)
                        items = items[:i + 1] + [('ws', ' '), Group([('txt', denied)])] + items[after:]
                        continue
                if outer:
                    j = outer[0]
                    while j < len(items) and not isinstance(items[j], Group) and items[j][0] == 'ws':
                        j += 1
                    if outer[1] is None and j < len(items) and cs(items[j], 'if'):
                        inner = self.parts(items, j)
                        if inner and inner[1] is None and all(
                                not isinstance(x, Group) and x[0] == 'ws' for x in items[inner[2] + 1:outer[2]]):
                            first = self.condition(items[outer[0] - 1].items)
                            second = self.condition(items[inner[0] - 1].items)
                            first = first or self.kept(items[outer[0] - 1].items)
                            second = second or self.kept(items[inner[0] - 1].items)
                            if first and second:
                                joined = chained(self.within(first, ALL), self.within(second, ALL))
                                items = (items[:i + 1] + [('ws', ' '), Group([('txt', joined)])]
                                         + items[inner[0]:inner[2] + 1] + items[outer[2] + 1:])
                                continue
            i -= 1
        return items

    def kept(self, items):
        items = core(items)
        text = shown(items)
        if items and not cs(items[0]) or len(items) == 1 and self.macro_called(text):
            own = 2 if ' or ' in text else ALL if ' and ' in text else NOT if text.startswith('not ') else level(text)
            return text, TEST if own == ATOM and re.search(' in |[<>=]', text) and '(' != text[0] else own
        return None

    @staticmethod
    def parts(items, i):
        r"""Of the \if at `i`: the index after its condition, that of its \else or None, and that of its \fi."""
        j = i + 1
        while j < len(items) and blank(items[j]):
            j += 1
        if j >= len(items) or not isinstance(items[j], Group):
            return None
        depth, other = 1, None
        for k in range(j + 1, len(items)):
            if cs(items[k], 'if') or cs(items[k], 'ifx'):
                depth += 1
            elif cs(items[k], 'else') and depth == 1:
                other = k
            elif cs(items[k], 'fi'):
                depth -= 1
                if depth == 0:
                    return j + 1, other, k
        return None

    def comment(self, text):
        m = re.match(r'//\s*', text)
        inner = text[m.end():]
        if '\\' not in inner:
            return text
        quiet, self.quiet = self.quiet, True
        scope, self.scope = self.scope, []
        self.in_comment = True
        try:
            return m[0] + shown(self.text(tree(inner)))
        except ValueError:
            return text
        finally:
            self.quiet, self.scope = quiet, scope
            self.in_comment = False

    def definition(self, items, i):
        j = i + 1
        while j < len(items) and blank(items[j]):
            j += 1
        if j >= len(items):
            return None
        name = shown(items[j].items) if isinstance(items[j], Group) else items[j][1]
        read = header(items, j + 1)
        if not read:
            return None
        params, body, start = read
        head = shown(items[start:body])
        for p in params:
            if self.takes_value(name, p[0]) and not p[2]:
                if p[1] == 'opt':
                    head = head.replace(f'[{p[0]}:', f'[{p[0]}=')
                if p[1] == 'arg':
                    head = re.sub(rf'(?<![\w\[=:]){p[0]}(?![\w=])', p[0] + '=', head, count=1)
        self.scope.append((name, params))
        out = items[i:start] + [('txt', head)]
        groups = 2 if items[i][1] == 'newenvironment' else 1
        while groups and body < len(items):
            if isinstance(items[body], Group):
                out.append(Group(self.text(items[body].items)))
                groups -= 1
            elif blank(items[body]):
                out.append(items[body])
            else:
                break
            body += 1
        self.scope.pop()
        return out, body

    def setting(self, items, i):
        j = i + 1
        while j < len(items) and blank(items[j]):
            j += 1
        k = j + 1
        while k < len(items) and blank(items[k]):
            k += 1
        if k >= len(items) or isinstance(items[j], Group) or not isinstance(items[k], Group):
            return None
        inner = core(items[k].items)
        if not inner or not cs(inner[0]) or not self.has_old(inner):
            return None
        called = self.called(inner, 0)
        if not called or not called[0] or called[1] != len(inner):
            return None
        name = items[j] if items[j][0] == 'txt' else ('txt', items[j][1])
        return [items[i], ('ws', ' '), name, ('txt', ' = '), Group([('txt', called[0][0])])], k + 1

    def quantities(self, items, i, name):
        """A command with the one argument that is an amount, or the list of numbers and points."""
        out, j = [items[i]], i + 1
        # options before it, `anchor:center`, and an alignment
        while j < len(items) and not isinstance(items[j], Group):
            if items[j][0] == 'cs' and items[j][1] in OLD:
                break
            if items[j][0] == 'cs':
                return None
            if items[j][0] == 'txt' and items[j][1].endswith((':', '=')) and j + 1 < len(items):
                out.append(items[j])
                j += 1
                if isinstance(items[j], Group):
                    out.append(Group(self.option(out, items[j]) or self.text(items[j].items)))
                else:
                    out.append(items[j])
                j += 1
                continue
            if items[j][0] == 'txt' and ':' not in items[j][1] or '\n\n' in items[j][1]:
                return None
            out.append(items[j])
            j += 1
        if j >= len(items):
            return None
        if cs(items[j]):
            called = self.called(items, j)
            if not called or not called[0]:
                return None
            space = [] if out[-1][0] == 'ws' else [('ws', ' ')]
            return out + space + [Group([('txt', called[0][0])])], called[1]
        count = 2 if name in TWO else 1
        for _ in range(count):
            while j < len(items) and blank(items[j]):
                out.append(items[j])
                j += 1
            if j >= len(items) or not isinstance(items[j], Group):
                return None
            group = items[j]
            if name in POINTS:
                turned = self.points(group.items, POINTS[name])
            else:
                inner = core(group.items)
                turned = None
                if inner and cs(inner[0]) and self.has_old(inner):
                    called = self.called(inner, 0, True)
                    if called and called[0] and called[1] == len(inner):
                        turned = [('txt', called[0][0])]
            out.append(Group(turned if turned else self.text(group.items)))
            j += 1
        return out, j

    def points(self, items, paired):
        if not self.has_old(items):
            return None
        parts, i = [], 0
        while i < len(items):
            if blank(items[i]):
                i += 1
                continue
            item = items[i]
            if isinstance(item, Group):
                part = self.value(item.items, True)
                i += 1
            elif item[0] == 'cs':
                called = self.called(items, i, True)
                if not called or not called[0]:
                    return None
                part, i = called
            elif NUMBER.match(item[1]):
                part = (item[1], ATOM)
                i += 1
            else:
                return None
            if not part or i < len(items) and not blank(items[i]):
                return None
            parts.append(part)
        points = min(paired, len(parts)) // 2 * 2
        if paired == 99 and len(parts) % 2:
            return None
        out = [f'({parts[k][0]}, {parts[k + 1][0]})' for k in range(0, points, 2)]
        for text, own in parts[points:]:
            out.append(text if own == ATOM and ' ' not in text else '{' + text + '}')
        return [('txt', ' '.join(out))]

    def call(self, items, i, name):
        """A macro with its arguments."""
        self.param_used(name, 'text')
        out, j = [items[i]], i + 1
        params = self.macros[name].params
        for p in params:
            if p[1] != 'arg':
                if p[1] == 'raw':
                    return out, j
                continue
            k = j
            while k < len(items) and (blank(items[k]) or not isinstance(items[k], Group) and items[k][0] == 'txt'
                                      and re.search(r'[a-z]:\S+\Z', items[k][1])):
                k += 1
            if k >= len(items) or not isinstance(items[k], Group):
                return out, j
            out += items[j:k]
            self.argument(name, p[0], items[k])
            turned = None
            if self.takes_value(name, p[0]) and not (self.in_comment and re.fullmatch(r'\w+', shown(items[k].items))):
                written = shown(core(items[k].items))
                turned = self.sum(core(items[k].items)) if self.known(written) else self.value(items[k].items)
            out.append(Group([('txt', turned[0])] if turned else self.text(items[k].items)))
            j = k + 1
        return out, j

    # --- which parameters take a value

    def decide(self):
        """Parameters that are computed with, here or where they are handed on, and are given only what can be."""
        wanted = {k for k in self.computed}
        received = getattr(self, 'received', {})
        good = {k for k in wanted if k not in self.refused and k[0] in self.macros and k[0] not in self.ambiguous}
        while True:
            # what is handed on from a parameter that is no number is none either
            bad = {k for k in good if any(source not in good and source in self.refused for source in received.get(k, ()))}
            if not bad:
                break
            good -= bad
        good -= AS_WRITTEN
        # the other places and counts of a macro that computes with one of them
        for macro in {m for m, _ in good} - self.ambiguous:
            for p in self.macros[macro].params:
                if p[1] == 'arg' and re.fullmatch(r'[a-z]?[xy][a-z]?|[nij]', p[0]) and (macro, p[0]) not in self.refused:
                    good.add((macro, p[0]))
        self.valued = {k for k in good if any(p[0] == k[1] and (p[1] == 'arg' or p[1] == 'opt' and NUMBER.match(p[3]))
                                              for p in self.macros[k[0]].params)}


def whole(s, opened, closed):
    """Whether the first character of `s` opens what the last closes."""
    if not (s.startswith(opened) and s.endswith(closed)):
        return False
    depth = 0
    for i, c in enumerate(s):
        depth += (c == opened) - (c == closed)
        if depth == 0:
            return i == len(s) - 1
    return False


def level(s):
    """How tightly the outermost operator of an expression binds."""
    depth, quote, found = 0, '', ATOM
    for i, c in enumerate(s):
        if quote:
            quote = '' if c == quote else quote
        elif c in '"\'':
            quote = c
        elif c in '([{':
            depth += 1
        elif c in ')]}':
            depth -= 1
        elif depth == 0:
            if c in '<>=':
                return TEST
            if c in '+-' and i and s[:i].rstrip()[-1:] not in '+-*/%^(,':
                found = min(found, SUM)
            elif c in '*/%+-':
                found = min(found, PRODUCT)
            elif c == '^':
                found = min(found, POWER)
    return found


def opposite(condition):
    text, own = condition
    simple = re.fullmatch(r'([^<>=!"]+) (=|!=|<|<=|>|>=) ([^<>=!"]+|"[^"]*"|\'[^\']*\')', text)
    if simple and own == TEST and ' in ' not in simple[1]:
        turned = {'=': '!=', '!=': '=', '<': '>=', '<=': '>', '>': '<=', '>=': '<'}
        return f'{simple[1]} {turned[simple[2]]} {simple[3]}'
    if own == NOT and text.startswith('not '):
        return text[4:]
    if own == TEST and text.count(' in ') == 1 and not re.search('[<>=]', re.sub(r'\\seq\{[^{}]*\}|"[^"]*"', '', text)):
        return text.replace(' in ', ' not in ')
    return f'not {text}' if own == ATOM else f'not ({text})'


def chained(a, b):
    """`a and b`, as `0 < n < 9` where both ask about the same n."""
    first, second = (re.fullmatch(r'([^<>=]+?) (<=|>=|<|>) ([^<>=]+)', x) for x in (a, b))
    simple = re.compile(r'[^"]*\Z')
    if first and second and first[1] == second[1] and simple.match(a + b):
        turned = {'>': '<', '>=': '<='}
        if first[2] in turned and second[2] in turned.values():
            return f'{first[3]} {turned[first[2]]} {first[1]} {second[2]} {second[3]}'
        if second[2] in turned and first[2] in turned.values():
            return f'{second[3]} {turned[second[2]]} {second[1]} {first[2]} {first[3]}'
    return f'{a} and {b}'


# Parameters that are an expression to be worked out again and again, and so no value.
AS_WRITTEN = {('fnplot', 'expr')}

# How a name that stands alone in a condition is asked for: whether it holds, or whether there is anything.
LONE = {}


def main():
    args = sys.argv[1:]
    dry = '--dry' in args
    also = [args[i + 1] for i, a in enumerate(args) if a == '--also']
    lone = [args[i + 1] for i, a in enumerate(args) if a == '--lone']
    files = [a for i, a in enumerate(args) if not a.startswith('--') and (i == 0 or args[i - 1] not in ('--also', '--lone'))]
    for path in lone:
        for line in open(path):
            how, *names = line.split()
            for name in names:
                LONE[name] = 'given({})' if how == 'given' else '{}'
    here = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'packages', '*.texish')
    converter = Converter()
    trees = {}
    for path in sorted(set(glob.glob(here)) | set(files) | {f for d in also for f in glob.glob(d + '/*') if os.path.isfile(f)}):
        try:
            trees[path] = tree(open(path).read())
            converter.file = os.path.basename(path)
            converter.learn(trees[path])
        except (ValueError, UnicodeDecodeError) as error:
            if path in files:
                print(f'{path}: {error}', file=sys.stderr)
    converter.quiet = True
    for path, items in trees.items():
        converter.file = os.path.basename(path)
        converter.text(items)
    converter.decide()
    converter.quiet = False
    for (macro, param), text in sorted(converter.refused.items()):
        if (macro, param) in converter.computed:
            print(f'\\{macro}: {param} is computed with, but is given {text[:50]!r}', file=sys.stderr)
    for path in files:
        if path not in trees:
            continue
        converter.file = os.path.basename(path)
        written = shown(converter.text(trees[path]))
        if dry:
            print(written)
        else:
            open(path, 'w').write(written)
    for line in converter.notes:
        print(line, file=sys.stderr)
    print('takes a value:', ' '.join(f'{m}.{p}' for m, p in sorted(converter.valued)), file=sys.stderr)


if __name__ == '__main__':
    main()
