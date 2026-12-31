#!/usr/bin/env python3
"""The tests of tools/convert-names.py, one for each of its rules and for each thing that it lists.

    tools/convert-names-test.py        a line for each that fails; exit status 1 if one does
"""
import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, 'convert-names.py')
spec = importlib.util.spec_from_file_location('convert_names', TOOL)
tool = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(tool)


def run(source, options=(), name='main.texish', others=()):
    """`source` in the new form, and the reasons that are listed for a person. `others` are files beside it, converted with it."""
    with tempfile.TemporaryDirectory() as folder:
        paths = []
        for path, text in list(others) + [(name, source)]:
            path = os.path.join(folder, path)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'w', encoding='utf-8') as out:
                out.write(text)
            paths.append(path)
        files = tool.Files(options)
        files.learn(paths)
        turned = files.file(paths[-1])
        return turned, [f'{line}: {why}' for path, line, why in files.converter.notes if path == paths[-1]]


class Case(unittest.TestCase):
    maxDiff = None

    def becomes(self, source, wanted, **more):
        """The new form is `wanted`, nothing is listed, and a second run changes nothing."""
        turned, notes = run(source, **more)
        self.assertEqual(turned, wanted)
        self.assertEqual(notes, [])
        self.assertEqual(run(wanted, **more)[0], wanted, 'a second run')

    def stays(self, source, **more):
        self.becomes(source, source, **more)

    def lists(self, source, reason, wanted=None, **more):
        """What is listed has `reason` in it, and the source becomes `wanted`, or stays as it is."""
        turned, notes = run(source, **more)
        self.assertEqual(turned, source if wanted is None else wanted)
        self.assertTrue(any(reason in note for note in notes), f'{reason!r} is not in {notes}')


class Names(Case):
    def test_every_command_with_another_name_alone(self):
        for old, new in tool.NAMES.items():
            if new.isalpha():
                self.becomes(f'a \\{old}{{x}} b', f'a \\{new}{{x}} b')

    def test_hyphens_and_italic_corrections_part_without_a_space(self):
        self.becomes(r'ta\softhyphen ble \italic{f}\italiccorrection{}x', r'ta\-ble \textit{f}\/x')

    def test_functions_in_expressions(self):
        self.becomes(r'\if {upcase(name) = "A"}x\fi', r'\if {MakeUppercase(name) = "A"}x\fi')

    def test_a_command_as_the_argument_of_another(self):
        self.becomes(r'\newcommand{\f}[a]{\a}\f\bold', r'\newcommand{\f}[a]{\a}\f\textbf')

    def test_a_name_that_a_macro_hands_on_is_in_braces(self):
        for old, new in {'usehook': 'UseHook', 'addtohook': 'AddToHook', 'use': 'usepackage', 'include': 'input', 'begin': 'begin',
                         'language': 'selectlanguage', 'stepcounter': 'stepcounter'}.items():
            self.becomes(f'\\newcommand{{\\f}}[name]{{\\{old}\\name}}', f'\\newcommand{{\\f}}[name]{{\\{new}{{\\name}}}}')
        self.becomes(r'\newcommand{\f}[name]{\usehook \name x}', r'\newcommand{\f}[name]{\UseHook{\name} x}')
        self.becomes(r'\newcommand{\f}[name]{\bold\name}', r'\newcommand{\f}[name]{\textbf\name}')

    def test_a_call_by_a_name_that_the_document_uses_itself(self):
        self.lists(r'\set mono {3}\mono{x}', '1: \\mono is a variable here, and stays; if texish\'s is meant, it is \\texttt')
        self.lists(r'\let\bold\bfseries \bold{x}', '\\bold is given a meaning by \\let here, and stays')
        self.stays(r'\set mono {3}\mono and \the{mono}')
        self.stays(r'\let\bold\bfseries {\bold x}')

    def test_the_types_of_a_file_of_data(self):
        self.becomes(r'\readdata types:joined:date {a.csv}', r'\readdata[types={joined=date}]{a.csv}')
        self.becomes(r'\readdata[types={sold:number, Unit price: number}]{a.csv}', r'\readdata[types={sold=number, Unit price=number}]{a.csv}')
        self.becomes(r'\set v = {readdata("a.csv", types: "sold:number")}', r'\set v = {readdata("a.csv", types: "sold=number")}')

    def test_ifx_and_let(self):
        self.becomes(r'\ifx\bold\italic x\fi \let\strong\bold \let\old=\italic',
                     r'\ifx\textbf\textit x\fi \let\strong\textbf \let\old\textit')

    def test_a_macro_of_the_document_by_an_old_name_keeps_it(self):
        self.lists('\\def bold x {[\\x]}\\bold{a}', 'is free for this macro when the old names go', '\\newcommand{\\bold}[x]{[\\x]}\\bold{a}')

    def test_a_parameter_by_an_old_name(self):
        self.becomes(r'\def f mono {\mono}', r'\newcommand{\f}[mono]{\mono}')

    def test_a_parameter_by_a_new_name_hides_the_command(self):
        self.lists(r'\def f em {\emshape \em}', 'is a parameter or a variable here', r'\newcommand{\f}[em]{\emshape \em}')

    def test_text_and_listings_are_no_code(self):
        self.stays('bold \\verb|x \\y| http://bold.org \\begin{verbatim}\n\\x\n\\end{verbatim}')

    def test_printed_code_is_listed_and_converted_when_asked(self):
        self.lists(r'\verb|\bold{x}|', 'the page prints texish code')
        self.becomes(r'\verb|\bold{x}|', r'\verb|\textbf{x}|', options=['printed'])
        self.lists('\\begin{verbatim}\n\\eject\n\\end{verbatim}', 'the page prints texish code')
        self.stays('\\begin{code}[python]\n"\\bold"\n\\end{code}')

    def test_a_name_that_is_printed_after_a_backslash(self):
        self.lists(r'\error{\textbackslash{}eject: no}', 'the text names the command \\eject')

    def test_comments(self):
        self.becomes('// \\bold and \\pageno here\n// \\hskip 3pt x\na', '// \\textbf and \\value{page} here\n// \\hspace{3pt}x\na')


class Special(Case):
    def test_skips(self):
        for old, new in [(r'\vskip 6pt', r'\vspace{6pt}'), (r'\vskip 6pt plus 2pt minus 1pt x', r'\vspace{6pt plus 2pt minus 1pt}x'),
                         (r'a\hskip 1em plus 1fil b', r'a\hspace{1em plus 1fil}b'), (r'\vskip {2 * gap} x', r'\vspace{2 * gap} x'),
                         (r'\vskip{\gap}', r'\vspace{\gap}'), (r'\vskip-\parskip', r'\vspace{-\parskip}'), (r'\vskip 0.5\baselineskip x', r'\vspace{0.5\baselineskip}x'),
                         (r'\vskip 0pt plus 1fil\eject', r'\vspace{0pt plus 1fil}\clearpage')]:
            self.becomes(old, new)

    def test_the_end_of_a_line_after_a_space_across(self):
        self.becomes('a\\hskip 3pt\nb', 'a\\hspace{3pt}//\nb')

    def test_a_number_without_a_unit_before_a_command(self):
        for old, new in [(r'a\hskip 18\par b', r'a\hspace{18}\par b'), (r'\vskip 9\noindent x', r'\vspace{9}\noindent x'),
                         (r'a\hskip -12\hbox{b}', r'a\hspace{-12}\hbox{b}'), (r'a\hskip 3\bold{b}', r'a\hspace{3}\textbf{b}'),
                         (r'a\hskip 3\, b', r'a\hspace{3}\, b'), (r'\vskip 9\eject', r'\vspace{9}\clearpage'),
                         (r'\vskip 2\parskip x', r'\vspace{2\parskip}x'), (r'\vskip 2\gap x', r'\vspace{2\gap}x'), (r'a\hskip 18', r'a\hspace{18}')]:
            self.becomes(old, new)
        self.becomes('\\def x {a\\hskip 18\\par\n  \\vskip 9pt}', '\\newcommand{\\x}{a\\hspace{18}\\par\n  \\vspace{9pt}}')

    def test_a_skip_that_cannot_be_read(self):
        self.lists(r'\vskip x', 'how much it is cannot be read')
        self.lists(r'\vskip 3pt plus x', 'what comes after plus cannot be read')

    def test_a_rule_only_where_its_depth_is_given(self):
        self.becomes(r'\vrule width:1pt height:5pt depth:0pt', r'\rule{1pt}{5pt}')
        self.becomes(r'\vrule width:1pt height:5pt depth:2pt', r'\rule[-2pt]{1pt}{7pt}')
        self.becomes(r'\vrule width:1pt height:5pt', r'\vrule[width=1pt, height=5pt]')
        self.becomes(r'\hrule height:1pt \par', r'\hrule[height=1pt]\par')

    def test_columns(self):
        self.becomes(r'\columns gap:9pt {2}{a b}', r'\begin{multicols}[gap=9pt]{2}a b\end{multicols}')
        self.becomes(r'\columns balance:off 3 {a}', r'\begin{multicols*}{3}a\end{multicols*}')
        self.becomes(r'\columns {2}{[a] b}', r'\begin{multicols}{2}{}[a] b\end{multicols}')
        self.lists(r'\columns 2 \x', 'the environment multicols')

    def test_landscape(self):
        self.becomes(r'\landscape{\eject}', r'\begin{landscape}\clearpage\end{landscape}')
        self.stays(r'\begin{landscape}a\end{landscape}')

    def test_files_and_packages(self):
        self.becomes(r'\use{base}\include{a.texish}\include {b.c.texish}', r'\usepackage{base}\input{a}\input{b.c.texish}')

    def test_facts_of_the_document(self):
        self.becomes(r'\pdfinfo{Title}{A, B}', r'\hypersetup{pdftitle={A, B}}')
        self.lists(r'\pdfinfo{Pages}{x}', 'pdftitle')

    def test_hooks_and_names(self):
        self.becomes(r'\addtohook shipout {\eject}\usehook{shipout}', r'\AddToHook{shipout}{\clearpage}\UseHook{shipout}')
        self.becomes(r'\usename{bold}{x}', r'\UseName{textbf}{x}')

    def test_a_name_that_is_put_together(self):
        self.lists(r'\usename{\cat{\x}{ic}}', 'as italic', r'\UseName{\cat{\x}{ic}}')
        self.lists(r'\usename{\x}', 'puts a name together', r'\UseName{\x}')
        self.becomes(r'\usename{\cat{\x}{style}}', r'\UseName{\cat{\x}{style}}')
        self.becomes(r'\use{document}\usename{\cat{\x}{style}}', r'\usepackage{document}\UseName{\cat{\x}{style}}')

    def test_a_let_of_a_command_with_other_arguments(self):
        self.lists(r'\let\skip\vskip', 'takes its arguments in another way')

    def test_geometry(self):
        self.becomes(r'\geometry paper:a5 margin:15mm twoside:on marks:off ', r'\geometry{a5paper, margin=15mm, twoside, marks=false}')
        self.becomes(r'\geometry[paper=6x9, landscape]', r'\geometry{paper=6x9, landscape}')
        self.becomes('\\geometry paper:a4\n  margin:{2 * gap}\n', '\\geometry{a4paper,\n  margin=2 * gap}\n')

    def test_the_opacity_of_a_color(self):
        self.becomes(r'\textcolor[0.5]{red}{x}', r'\textcolor[opacity=0.5]{red}{x}')
        self.lists(r'\color[rgb]{1,0,0}', 'no model of colors')

    def test_rows_and_numbers(self):
        self.becomes(r'\rowcolors{red}{blue}', r'\rowcolors{1}{red}{blue}')
        self.becomes(r'\newcounter{n}\alph{\value{n}}', r'\newcounter{n}\alph{n}')
        self.stays(r'\newcounter{n}\set n {3}\alph{\value{n}}')
        self.stays(r'\roman{\value{enum\level}}')

    def test_lengths(self):
        self.becomes(r'\newlength{gap}\setlength{gap}{3pt}', r'\newlength{\gap}\setlength{\gap}{3pt}')

    def test_the_width_of_a_pen(self):
        self.becomes(r'\linewidth{0.5}\hbox to:\linewidth {}', r'\linethickness{0.5}\hbox[to=\linewidth]{}')

    def test_the_two_commands_for_a_line_of_contents(self):
        self.becomes(r'\addcontentsline outline:off {rules}{1}{2}{x}', r'\addlistentry[outline=false]{rules}{1}{2}{x}')
        self.stays(r'\addcontentsline{toc}{section}{x}')

    def test_a_number_before_the_end_of_a_row(self):
        self.becomes(r'\halign{#\cr\vrule height:20 depth:5\cr}', r'\halign{#\cr\vrule[height=20, depth=5]\cr}')

    def test_a_key_that_a_macro_is_given(self):
        self.becomes(r'\def m [by:] {\sort by:{\by} {\v}}', r'\newcommand{\m}[by=]{\sort[by={\by}]{\v}}')
        self.becomes(r'\def m [by:] {\sort by:{line \by} {\v}}', r'\newcommand{\m}[by=]{\sort[by=line {\by}]{\v}}')
        self.becomes(r'\def m n {\sort by:{r -> r.a - \n} {\v}}', r'\newcommand{\m}[n]{\sort[by=r -> r.a - \n]{\v}}')

    def test_a_command_with_which_a_string_ends(self):
        self.becomes('val x = raw"\\set raggedbottom {1}" + y', 'val x = raw"\\raggedbottom{}" + y', name='tests/a/x.avin')

    def test_settings_that_are_commands_or_counters(self):
        self.becomes(r'\set raggedbottom {1}\set raggedbottom {0}x', r'\raggedbottom\flushbottom{}x')
        self.becomes(r'— \the\pageno — \pageno x', r'— \arabic{page} — \value{page} x')
        self.becomes(r'\set pageno {3}\the\pageno{} \pageno{} \if {pageno > 1}x\fi',
                     r'\setcounter{page}{3}\arabic{page} \value{page} \if {value("page") > 1}x\fi')
        self.becomes(r'\global\set footnoteno {0}', r'\setcounter{footnote}{0}')
        self.lists(r'\set raggedbottom {\x}', 'raggedbottom')

    def test_a_page_number_in_a_text_that_is_set_later(self):
        self.lists(r'\index{a \pageno}', 'set later', r'\index{a \value{page}}')

    def test_leading_beside_the_size(self):
        self.becomes(r'\fontsize{9}\set baselineskip {11}', r'\fontsize{9}{11}')
        self.lists(r'\fontsize{9}{11}', 'the leading in a second pair of braces')

    def test_a_text_after_a_bookmark(self):
        self.becomes(r'\pdfbookmark level:1 {a}{b}', r'\pdfbookmark[1]{a}{}{b}')
        self.lists(r'\pdfbookmark[1]{a}{b}', 'a name for links')

    def test_a_package_with_options(self):
        self.lists(r'\usepackage[draft]{box}', 'takes no options')

    def test_an_opacity_in_braces(self):
        self.becomes(r'\colorbox[{0.5}]{red}{x}', r'\colorbox[opacity=0.5]{red}{x}')

    def test_brackets_that_begin_a_text(self):
        self.lists(r'\newcounter{n} [text]', 'the counter that it is within')
        self.lists(r'\toprule [a]', 'its thickness')
        self.lists(r'\bold[', 'takes no brackets', r'\textbf[')
        self.becomes(r'\fence[ x \fence size:1 {(}', r'\fence{[} x \fence[size=1]{(}')


class Options(Case):
    def test_brackets(self):
        for old, new in [(r'\hbox to:3cm {a}', r'\hbox[to=3cm]{a}'), (r'\hbox to:0.5\hsize {a}', r'\hbox[to=0.5\hsize]{a}'),
                         (r'\hbox to:{2 * gap} {a}', r'\hbox[to=2 * gap]{a}'), (r'\hbox[to:3cm order:line]{a}', r'\hbox[to=3cm, order=line]{a}'),
                         (r'\rect name:a radius:{1 2 3 4} {0 0 5 5}', r'\rect[name=a, radius=1 2 3 4]{0 0 5 5}'),
                         (r'\hbox to:\the{hsize - 2} {a}', r'\hbox[to=\the{hsize - 2}]{a}'), (r'\hbox to:\wd a {b}', r'\hbox[to=\wd a]{b}')]:
            self.becomes(old, new)

    def test_braces_only_where_a_value_would_be_misread(self):
        self.becomes(r'\hatch color:{rgb(1, 2, 3)} width:{} {x}', r'\hatch[color=rgb(1, 2, 3), width={}]{x}')
        self.becomes(r'\def f [a] [b] {}\f a:{x, y} b:{b=1}', r'\newcommand{\f}[a=, b=]{}\f[a={x, y}, b={b=1}]')

    def test_switches(self):
        self.becomes(r'\spline closed:on monotone:off {1 2}', r'\spline[closed, monotone=false]{1 2}')

    def test_options_without_names(self):
        self.becomes(r'\parbox pos:t height:80pt {9pt}{a}', r'\parbox[t][80pt]{9pt}{a}')
        self.becomes(r'\hline thickness:2pt a', r'\hline[2pt]a')
        self.becomes('\\begin{code} lang:python first:3\nx\n\\end{code}', '\\begin{code}[python, first=3]\nx\n\\end{code}')
        self.becomes(r'\parbox height:80pt {9pt}{a}', r'\parbox[height=80pt]{9pt}{a}')

    def test_the_options_of_a_macro(self):
        self.becomes(r'\def f [size=1] [name] a {\a}\f name:x size:{2} {b}\f [3]{c}',
                     r'\newcommand{\f}[size: value = 1, name=, a]{\a}\f[name=x, size=2]{b}\f [3]{c}')

    def test_an_option_without_a_name_beside_others(self):
        self.becomes(r'\def f [a] [b] c {}\f b:2 [x]{y}\f a:2 [x]{y}', r'\newcommand{\f}[a=, b=, c]{}\f[x, b=2]{y}\f[b=x, a=2]{y}'
                     .replace('[b=x, a=2]', '[a=2, b=x]'))

    def test_a_value_that_ends_before_a_command(self):
        self.becomes(r'\hrule width:70 ascent:1.4\hfil', r'\hrule[width=70, ascent=1.4]\hfil')

    def test_an_argument_with_a_colon(self):
        self.stays(r'\newcommand{\pair}[a, b]{<\a, \b>}\pair a:b {c}')

    def test_an_option_after_an_argument(self):
        self.becomes(r'\def f a [n:1] b {}\f{a} n:2 {b}', r'\newcommand{\f}[a, n=1, b]{}\f{a}[n=2]{b}')

    def test_what_looks_like_an_option_in_a_text(self):
        self.stays(r'\newcommand{\f}[a]{\a}\f{x} to:3 note: b')

    def test_lines_stay(self):
        self.becomes('\\def f [a] [b] w {}\\f a:1\n  b:2 {x}', '\\newcommand{\\f}[a=, b=, w]{}\\f[a=1,\n  b=2]{x}')

    def test_the_name_of_a_box_before_its_options(self):
        self.becomes(r'\vsplit a to:9pt minlines:2', r'\vsplit a [to=9pt, minlines=2]')

    def test_an_option_that_is_an_argument_now(self):
        self.becomes(r'\newenvironment{letter}[to]{\to}{}\begin{letter} to:{Ann, Bob} x\end{letter}',
                     r'\newenvironment{letter}[to]{\to}{}\begin{letter}{Ann, Bob} x\end{letter}')
        self.becomes(r'\newenvironment{wrapfigure}[side, width]{}{}\begin{wrapfigure} side:left width:3cm a\end{wrapfigure}',
                     r'\newenvironment{wrapfigure}[side, width]{}{}\begin{wrapfigure}{l}{3cm}a\end{wrapfigure}')
        self.lists(r'\newenvironment{wrapfigure}[side, width]{}{}\begin{wrapfigure} side:left a\end{wrapfigure}', 'has no width:')

    def test_a_switch_that_a_setting_gives(self):
        self.becomes(r'\newcommand{\f}[grid: switch = lines, a]{\if {grid}A\fi}\f grid:on {x}\f grid:off {y}',
                     r'\newcommand{\f}[grid: switch = lines, a]{\if {grid}A\fi}\f[grid]{x}\f[grid=false]{y}')

    def test_on_for_an_option_that_is_no_switch(self):
        self.lists(r'\def f [grid] a {}\f grid:on {x}', 'grid is not declared as a switch', r'\newcommand{\f}[grid=, a]{}\f[grid=on]{x}')


class Definitions(Case):
    def test_the_kinds_of_parameters(self):
        self.becomes(r'\def f * a b= <c> <d=> [e] [f:1] [g=2] [at place:middle] {x}',
                     r'\newcommand{\f}[*, a, b: value, c: verbatim, d: address, e=, f=1, g: value = 2, at place=middle]{x}')

    def test_a_default_with_a_comma(self):
        self.becomes(r'\def f [a:1, 2] {\a}', r'\newcommand{\f}[a={1, 2}]{\a}')

    def test_a_star_that_is_not_first(self):
        self.lists(r'\def f a * {x}', 'its star is not the first')

    def test_whether_there_is_one(self):
        self.becomes(r'\def f {a}\def f {b}\def par {}', r'\newcommand{\f}{a}\renewcommand{\f}{b}\renewcommand{\par}{}')
        self.becomes(r'\use{base}\def rm {}\use{document}\def section {}', r'\usepackage{base}\newcommand{\rm}{}\usepackage{document}\renewcommand{\section}{}')

    def test_what_texish_runs(self):
        for name in tool.RUN:
            self.becomes(f'\\def {name} {{}}', f'\\renewcommand{{\\{name}}}{{}}')

    def test_in_a_group_and_after_it(self):
        self.becomes(r'{\def f {a}}\def f {b}', r'{\newcommand{\f}{a}}\newcommand{\f}{b}')
        self.becomes(r'{\gdef f {a}}\def f {b}', r'{\global\newcommand{\f}{a}}\renewcommand{\f}{b}')

    def test_in_a_macro(self):
        self.becomes(r'\def g {}\def f {\def g {a}\def g {b}\def line {}}',
                     r'\newcommand{\g}{}\newcommand{\f}{\newcommand{\g}{a}\renewcommand{\g}{b}\renewcommand{\line}{}}')
        self.becomes(r'\def g {}\def f {\keep\def g {a}}', r'\newcommand{\g}{}\newcommand{\f}{\keep\renewcommand{\g}{a}}')

    def test_out_of_a_macro_where_there_is_none(self):
        self.lists(r'\def f {\keep\def g {\bold{a}}}', 'for what is around the macro', r'\newcommand{\f}{\keep\def g {\textbf{a}}}')

    def test_in_branches(self):
        self.becomes(r'\if {1}\def f {a}\else\def f {b}\fi\def f {c}', r'\if {1}\newcommand{\f}{a}\else\newcommand{\f}{b}\fi\renewcommand{\f}{c}')
        self.lists(r'\if {1}\def f {a}\fi\def f {b}', 'in a branch or by a macro before', r'\if {1}\newcommand{\f}{a}\fi\def f {b}')

    def test_after_a_macro_that_may_define_it(self):
        self.lists(r'\def f {\keep\def g {a}}\f\def g {b}', '\\def g: it is defined in a branch or by a macro before', r'\newcommand{\f}{\keep\def g {a}}\f\def g {b}')

    def test_in_a_loop(self):
        self.becomes(r'\for\x{1, 2}{\def f {\x}}', r'\for\x{1, 2}{\newcommand{\f}{\x}}')
        self.lists(r'\for\x{1, 2}{\def f {a}\def f {b}}', 'a loop defines it more than once')

    def test_only_where_there_is_none(self):
        self.becomes(r'\ifx\f\undefined\def f a {\a}\fi', r'\providecommand{\f}[a]{\a}')

    def test_a_name_that_is_given(self):
        self.lists(r'\def f name {\def\name{x}}', 'its name is given to it', r'\newcommand{\f}[name]{\def\name{x}}')

    def test_a_number_after_a_sign_in_the_code(self):
        self.lists(r'\def f {\bold{#1}}', r'the text is \#1', r'\def f {\textbf{#1}}')
        self.becomes(r'\def f {\color{#112233}}', r'\newcommand{\f}{\color{#112233}}')

    def test_a_parameter_with_a_figure(self):
        self.lists(r'\def f a1 {x}', 'a parameter is a name of letters')

    def test_a_definition_that_cannot_be_read(self):
        self.lists(r'\def f a#1 {x}', 'its parameters cannot be read')
        self.lists(r'\def f a', 'without code in braces')

    def test_a_macro_that_a_package_loaded_later_has_too(self):
        self.lists('\\def section {a}\n\\use{document}', '\\usepackage{document} defines \\section', '\\newcommand{\\section}{a}\n\\usepackage{document}')

    def test_environments(self):
        self.becomes(r'\newenvironment q [b:1] a {<}{>}\begin{q} b:2 {x}y\end{q}', r'\newenvironment{q}[b=1, a]{<}{>}\begin{q}[b=2]{x}y\end{q}')
        self.becomes(r'\newenvironment q endinpar:on {<}{>}', r'\newenvironment[endinpar]{q}{<}{>}')
        self.becomes(r'\newrawenvironment q {\rawbody}', r'\newrawenvironment{q}{\rawbody}')
        self.stays(r'\newenvironment{q}{<}{>}')
        self.lists(r'\newenvironment q a1 {<}{>}', 'a parameter is a name of letters')

    def test_adding_to_a_macro(self):
        self.becomes(r'\def f {}\addto f {\bold{x}}', r'\newcommand{\f}{}\addto\f{\textbf{x}}')

    def test_variables_by_the_names_of_new_commands(self):
        for name in ('rule', 'input', 'em'):
            self.lists(f'\\set {name} {{3}}', f'the variable {name} has the name of a command')
        self.lists(r'\newlength{\rule}', 'the length rule has the name of a command')

    def test_a_macro_by_the_name_of_a_new_command(self):
        self.lists(r'\def input {x}', 'is a command of texish now, which this macro replaces', r'\renewcommand{\input}{x}')

    def test_a_variable_of_a_loop_hides_a_command(self):
        self.lists(r'\for\em{1}{\emshape}', 'is a parameter or a variable here')


class Switches(Case):
    def test_a_condition_on_a_switch(self):
        self.becomes(r'\def f [loud:off] {\if {loud = "on"}A\fi\if {"\loud" != "on"}B\fi\if {\loud = "off"}C\fi}\f loud:on',
                     r'\newcommand{\f}[loud=false]{\if {loud}A\fi\if {not loud}B\fi\if {not loud}C\fi}\f[loud]')

    def test_a_check_that_texish_makes_itself(self):
        self.becomes(r'\def f [loud:off] {\if {loud != "on" and loud != "off"}\error{no}\fi\x}', r'\newcommand{\f}[loud=false]{\x}')

    def test_a_switch_that_goes_to_the_engine(self):
        self.becomes(r'\def f [round:off] a {\spline closed:\round {\a}}', r'\newcommand{\f}[round=false, a]{\spline[closed=\round]{\a}}')

    def test_a_switch_that_is_read_otherwise(self):
        self.lists(r'\def f [loud:off] {\loud}', 'in another way than as a condition', r'\newcommand{\f}[loud=off]{\loud}')

    def test_a_switch_that_another_macro_reads(self):
        self.lists(r'\def g {\if {loud = "on"}A\fi}\def f [loud:off] {\g}', 'is read by \\g',
                   r'\newcommand{\g}{\if {loud = "on"}A\fi}\newcommand{\f}[loud=off]{\g}')


    def test_a_variable_that_is_given_to_a_switch(self):
        self.becomes(r'\set wide {off}\if {a > 1}\set wide {on}\fi\hbox reported:\wide {x}',
                     r'\set wide {false}\if {a > 1}\set wide {true}\fi\hbox[reported=\wide]{x}')
        self.lists(r'\set wide {off}\hbox reported:\wide {x}\if {wide = "on"}a\fi', 'the variable wide is given to a switch',
                   r'\set wide {off}\hbox[reported=\wide]{x}\if {wide = "on"}a\fi')


class Packages(Case):
    def test_the_names_of_document(self):
        self.becomes(r'\use{document}\dropcap lines:3 {A}{b}\set dropcapsep {4}\the{dropcapsep}\def seealsoname {cf.}\set captionabove {3}',
                     r'\usepackage{document}\dropcap[lines=3]{A}{b}\set dropcapsep {4}\the{dropcapsep}\renewcommand{\alsoname}{cf.}'
                     r'\set abovecaptionskip {3}')
        self.stays(r'\newcommand{\dropcap}{x}\dropcap')
        self.becomes(r'\use{document}\for\dropcappart{1 2}{\the{dropcappart + 1}}',
                     r'\usepackage{document}\for\dropcappart{1 2}{\the{dropcappart + 1}}')

    def test_what_another_package_uses_of_document(self):
        self.becomes(r'\def listAll {{\def\glossaryname{\acronymsname}\glossaryname}}',
                     r'\newcommand{\listAll}{{\newcommand{\glossaryname}{\acronymname}\glossaryname}}', name='words.texish')

    def test_packages_that_name_one_another(self):
        others = [('one.texish', '// \\use{two} comes after it\n\\def titled {}\n'), ('two.texish', '\\use{one}\n')]
        self.becomes('\\use{one}\n\\use{two}\\def titled {x}', '\\usepackage{one}\n\\usepackage{two}\\renewcommand{\\titled}{x}', others=others)
        with tempfile.TemporaryDirectory() as folder:
            for name, text in others:
                with open(os.path.join(folder, name), 'w', encoding='utf-8') as out:
                    out.write(text)
            c = tool.Converter((), [folder])
            for name in ('one', 'two'):
                self.assertIn('titled', c.analysed(os.path.join(folder, name + '.texish')).names, name)

    def test_the_names_of_other_packages(self):
        for name, (names, _) in tool.PACKAGES.items():
            for old, new in names.items():
                source, wanted = f'\\use{{{name}}}\\{old}', f'\\usepackage{{{name}}}\\{new}'
                is_there = lambda known: [(f'{name}.texish', f'\\def {known} {{x}}')]
                self.assertEqual(run(source, others=is_there(old))[0], wanted, 'the package is converted with it')
                self.assertEqual(run(source, others=is_there(new))[0], wanted, 'the package has the name')
        barcode = [('barcode.texish', r'\def qrcode [correction:medium] t {\t}')]
        self.assertEqual(run(r'\use{barcode}\qrcode correction:low {x}', others=barcode)[0], r'\usepackage{barcode}\qrcode[level=low]{x}')

    def test_a_package_that_has_the_older_names_still(self):
        for wanted, package in ((r'\term{x}\shown[kind=low]{x}', r'\def term k {\k}\def shown [kind:medium] t {\t}'),
                                (r'\gls{x}\shown[type=low]{x}', r'\newcommand{\gls}[k]{\k}\newcommand{\shown}[type=medium, t]{\t}')):
            with tempfile.TemporaryDirectory() as folder, mock.patch.dict(tool.PACKAGES, {'pages': ({'term': 'gls'}, {('shown', 'kind'): 'type'})}):
                with open(os.path.join(folder, 'pages.texish'), 'w', encoding='utf-8') as out:
                    out.write(package.replace(r'\def shown', '\n\\def shown').replace(r'\newcommand{\shown}', '\n\\newcommand{\\shown}'))
                files = tool.Files(packages=[folder])
                self.assertEqual(files.words('\\use{pages}\\term{x}\\shown kind:low {x}', '', lambda at: 0), '\\usepackage{pages}' + wanted)
                # a document of the name of the package that it loads is not that package
                document = os.path.join(folder, 'documents', 'pages.texish')
                os.mkdir(os.path.dirname(document))
                with open(document, 'w', encoding='utf-8') as out:
                    out.write('\\use{pages}\\term{x}\\shown kind:low {x}')
                files = tool.Files(packages=[folder])
                files.learn([document])
                self.assertEqual(files.file(document), '\\usepackage{pages}' + wanted)

    def test_a_command_that_loads_nothing(self):
        self.becomes('// after \\use, a style', '// after \\usepackage, a style')

    def test_a_package_that_the_parameters_hide(self):
        self.becomes(r'\use{units}\def f number {\number}', r'\usepackage{units}\newcommand{\f}[number]{\number}')

    def test_a_file_that_another_reads(self):
        main = ('book.texish', '\\def f a [b:1] {}\n\\include{part}')
        self.becomes('\\def f {x}\\f', '\\renewcommand{\\f}{x}\\f', name='part.texish', others=[main])
        self.becomes('\\f b:2 {x}', '\\f[b=2]{x}', name='part.texish', others=[main])


class Strings(Case):
    def test_strings_of_avin(self):
        for old, new in [(r'raw"\bold{x}"', r'raw"\textbf{x}"'), (r'"\\bold{x}\n\"y\""', r'"\\textbf{x}\n\"y\""'),
                         (r's"\\hbox to:$w {${f("}")}}"', r's"\\hbox[to=$w]{${f("}")}}"'), (r's"\\vskip ${n}pt x"', r's"\\vspace{${n}pt}x"'),
                         ('raw"""\n  \\def f a {\\a}\n  """', 'raw"""\n  \\newcommand{\\f}[a]{\\a}\n  """'),
                         (r'raw"\def f a " + "{\\bold{x}}"', r'raw"\newcommand{\f}[a]" + "{\\textbf{x}}"')]:
            source = f'  assertEq(set({old}), 1)\n'
            self.assertEqual(run(source, name='tests/a/x.avin')[0], f'  assertEq(set({new}), 1)\n')
            self.assertEqual(run(source, name='texish/x.avin')[0], source)

    def test_a_group_that_another_string_ends(self):
        self.becomes('val x = raw"\\def f {\\hbox{a}" + end\n', 'val x = raw"\\newcommand{\\f}{\\hbox{a}" + end\n', name='tests/a/x.avin')
        self.lists('val x = raw"\\landscape{a" + end\n', 'where it ends is not to be seen', name='tests/a/x.avin')

    def test_strings_that_a_plus_joins(self):
        self.becomes('val x = raw"\\def f a {" +\n  raw"\\bold{\\a}}"\n', 'val x = raw"\\newcommand{\\f}[a]{" +\n  raw"\\textbf{\\a}}"\n', name='tests/a/x.avin')

    def test_a_string_that_cannot_hold_the_new_form(self):
        self.lists('val x = raw"\\if {pageno > 1}a\\fi"', 'cannot be written in this string', name='tests/a/x.avin')

    def test_columns_with_options_that_are_not_to_be_seen(self):
        for source in ['s"\\\\columns$options{2}{x}"', 'raw"\\columns balance:no {2}{x}"']:
            self.lists(f'val x = {source}', 'its options cannot be read', name='tests/a/x.avin')

    def test_braces_that_end_in_another_string(self):
        self.lists('val x = raw"\\sort by:{" + key + raw"} {\\v}"', 'do not end in this string', name='tests/a/x.avin')
        for old, new in [('usename', 'UseName'), ('include', 'input'), ('use', 'usepackage')]:
            self.becomes(f'val x = raw"\\{old}{{" + name + "}}"', f'val x = raw"\\{new}{{" + name + "}}"', name='tests/a/x.avin')

    def test_a_message(self):
        self.lists(r'val x = raw"\use: to: is no package"', 'taken to be a message', r'val x = raw"\usepackage: to: is no package"', name='tests/a/x.avin')
        self.lists(r'val x = raw"\include requires a path"', 'taken to be a message', r'val x = raw"\input requires a path"', name='tests/a/x.avin')

    def test_titles_of_avin(self):
        for old, new in [(r'\\include reads a file', r'\\input reads a file'), (r'\\addtohook and \\usehook', r'\\AddToHook and \\UseHook')]:
            for start, end in [('@test("', '")\n'), ('@test(\n  "', '"\n)\n')]:
                self.becomes(start + old + end, start + new + end, name='tests/a/x.avin')

    def test_comments_of_avin(self):
        self.becomes('// `\\bold` and\n// `\\hbox to:3pt {x}`\nval x = "\\\\bold"\n', '// `\\textbf` and\n// `\\hbox[to=3pt]{x}`\nval x = "\\\\bold"\n', name='texish/x.avin')


class Pages(Case):
    def test_blocks_and_code_in_words(self):
        self.becomes('Use `\\bold{x}` and bold.\n\n```texish\n\\use{base}\n\\def f a {\\a}\n```\n\n```text\n\\bold\n```\n',
                     'Use `\\textbf{x}` and bold.\n\n```texish\n\\usepackage{base}\n\\newcommand{\\f}[a]{\\a}\n```\n\n```text\n\\bold\n```\n', name='a.md')
        self.becomes('```avin\nset(raw"\\bold{x}")\n```\n', '```avin\nset(raw"\\textbf{x}")\n```\n', name='a.md')

    def test_what_document_has_is_there(self):
        self.becomes('`\\def sectionstyle {\\bfseries}`', '`\\renewcommand{\\sectionstyle}{\\bfseries}`', name='a.md')

    def test_an_option_alone(self):
        self.becomes('`closed:on` `to:3pt` `by:{a b}` `http://a`', '`closed` `to=3pt` `by={a b}` `http://a`', name='a.md')
        self.lists('the `width:` of it', 'an option is written width=…', name='a.md')

    def test_a_command_that_is_written_otherwise(self):
        self.lists('with `\\def`', 'the words around it', 'with `\\newcommand`', name='a.md')

    def test_an_example_of_a_mistake(self):
        self.lists('```texish error\n\\bold\n```\n', 'an example of a mistake', '```texish error\n\\textbf\n```\n', name='a.md')

    def test_the_package_that_a_page_is_about(self):
        self.becomes('`\\quantity{1}{m}`', '`\\qty{1}{m}`', name='packages/units.md',
                     others=[('packages/units.texish', r'\newcommand{\qty}[n, unit]{\n}')])


class Typefaces(Case):
    def becomes(self, source, wanted):
        super().becomes(source, wanted, options=['typefaces'])

    def lists(self, source, reason, wanted=None):
        super().lists(source, reason, wanted, options=['typefaces'])

    def test_only_when_asked(self):
        self.assertEqual(run(r'\typeface{cinzel}')[0], r'\typeface{cinzel}')

    def test_of_a_document_and_of_some_words(self):
        self.becomes(r'\typeface{ebgaramond}', r'\setmainfont{EB Garamond}')
        self.becomes(r'{\typeface{cinzel}a}', r'{\fontspec{Cinzel}a}')
        self.lists(r'Some words \typeface{cinzel}a', 'after text')
        self.lists(r'\typeface{mine}', 'is not known')

    def test_font(self):
        self.becomes(r'\font ebgaramond 11 regular a', r'\setmainfont{EB Garamond}\fontsize{11}a')
        self.becomes(r'{\font cinzel 14 bold a}', r'{\normalfont\fontspec{Cinzel}\fontsize{14}\bfseries a}')
        self.becomes(r'\newcommand{\f}{\font \docfont 9 italic}', r'\newcommand{\f}{\normalfont\fontsize{9}\itshape}')
        self.becomes(r'\newcommand{\f}{\font \headingfont 14 {sans bold}}', r'\newcommand{\f}{\normalfont\headingfont\fontsize{14}\sffamily\bfseries}')
        self.becomes(r'{\font cinzel 14 {bold  Italic}a}', r'{\normalfont\fontspec{Cinzel}\fontsize{14}\bfseries\itshape a}')
        self.becomes(r'{\font cinzel 14 Regular a}', r'{\normalfont\fontspec{Cinzel}\fontsize{14}a}')
        # one that is left is left as it was written, with its spaces
        self.lists(r'\font mine 14 regular a', 'is not known')
        self.lists(r'{\font mine 11 regular}', 'is not known')
        self.lists('{\\font mine 11 regular a}', 'is not known')
        self.becomes(r'{\font cinzel 22 medium Medium}', r'{\normalfont\fontspec{Cinzel}[UprightFont=Cinzel Medium]\fontsize{22}Medium}')
        self.becomes(r'{\font ebgaramond 22 {semibold italic} a}',
                     r'{\normalfont\fontspec{EB Garamond}[ItalicFont=EB Garamond SemiBold Italic]\fontsize{22}\itshape a}')
        self.lists(r'\newcommand{\f}{\font \headingfont 14 medium}', 'the face of a weight')
        self.lists(r'words \font cinzel 11 regular', 'after text')

    def test_headings_and_the_document(self):
        self.becomes(r'\def headingfont {cinzel}', r'\setfontfamily\headingfont{Cinzel}')
        self.becomes(r'\def headingfont {\docfont}', r'\renewcommand{\headingfont}{\rmfamily}')
        self.lists(r'\def headingfont {mine}', 'which that is, is not known')
        self.lists(r'\def docfont {ebgaramond}', r'\docfont goes')

    def test_monospaced_and_sans(self):
        self.becomes(r'\set monofont {jetbrains}', r'\setmonofont{JetBrains Mono}')
        self.becomes(r'\set monofont {jetbrains}\set monoscale {0.9}', r'\setmonofont{JetBrains Mono}[Scale=0.9]')
        self.becomes(r'\set monoscale {matchlowercase}\set monofont {jetbrains}', r'\setmonofont{JetBrains Mono}[Scale=MatchLowercase]')
        self.becomes(r'\sfdefault{noto}\ttdefault{lmroman}', r'\setsansfont{Noto Sans}\setmonofont{Latin Modern Mono}')
        self.lists(r'\set monoscale {0.9}', 'together')
        self.lists(r'\sfdefault{cinzel}', 'which that is, is not known')

    def test_listings(self):
        self.becomes(r'\set codefont {jetbrains}', r'\setfontfamily\codefont{JetBrains Mono}')
        self.lists(r'\set codefont {mono}', 'which that is, is not known')
        self.lists(r'\set codefeatures {zero}', 'options of')

    def test_features(self):
        self.becomes(r'\fontfeatures{oldstyle ss01 -liga}', r'\addfontfeatures{Numbers=OldStyle, StylisticSet=1, Ligatures=CommonOff}')
        self.becomes(r'\fontfeatures{oldstyle proportional swsh -kern}', r'\addfontfeatures{Numbers={OldStyle, Proportional}, RawFeature={+swsh, -kern}}')
        self.lists(r'\fontfeatures{\x}', 'one is not known')

    def test_a_file_of_a_font(self):
        self.lists(r'\loadfont{harbor}{Harbor.otf}', 'the command for this typeface', r'\newfontfamily\harbor{Harbor.otf}')
        self.lists(r'\loadfont style:bold {harbor}{H.otf}', 'BoldFont')


class Runs(unittest.TestCase):
    def test_dry_and_not(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, 'a.texish')
            with open(path, 'w') as out:
                out.write('\\eject\n\\vskip x\n')
            found = subprocess.run([TOOL, '--dry', path], capture_output=True, text=True)
            self.assertIn('+\\clearpage', found.stdout)
            self.assertIn(f'{path}:2: \\vskip', found.stderr)
            self.assertEqual(open(path).read(), '\\eject\n\\vskip x\n')
            self.assertEqual(subprocess.run([TOOL, '--count', path], capture_output=True, text=True).stdout, f'1\t1\t{path}\n')
            self.assertEqual(open(path).read(), '\\clearpage\n\\vskip x\n')

    def test_a_brace_that_is_not_closed(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, 'a.texish')
            with open(path, 'w') as out:
                out.write('a\n\\bold{x')
            found = subprocess.run([TOOL, path], capture_output=True, text=True)
            self.assertEqual((found.returncode, found.stderr), (1, f'{path}:2: a brace is not closed\n'))


if __name__ == '__main__':
    unittest.main()
