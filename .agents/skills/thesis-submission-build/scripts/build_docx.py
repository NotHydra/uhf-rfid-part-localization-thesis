#!/usr/bin/env python3
"""Build Final Tugas Akhir DOCX via semantic OOXML component-cloning and native LaTeX-to-OMML."""

import argparse
import copy
import glob
import json
import re
import sys
import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET
from PIL import Image

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
PIC_NS = "http://schemas.openxmlformats.org/drawingml/2006/picture"
W14_NS = "http://schemas.microsoft.com/office/word/2010/wordml"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"

NAMESPACES = {
    "w": W_NS,
    "m": M_NS,
    "r": R_NS,
    "wp": WP_NS,
    "a": A_NS,
    "pic": PIC_NS,
    "w14": W14_NS,
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
    "o": "urn:schemas-microsoft-com:office:office",
    "v": "urn:schemas-microsoft-com:vml",
    "w10": "urn:schemas-microsoft-com:office:word",
    "wne": "http://schemas.microsoft.com/office/word/2006/wordml",
    "w15": "http://schemas.microsoft.com/office/2012/wordml",
    "w16": "http://schemas.microsoft.com/office/2018/wordml",
    "w16cex": "http://schemas.microsoft.com/office/2018/wordml/cex",
    "w16cid": "http://schemas.microsoft.com/office/2016/wordml/cid",
}
for _pfx, _uri in NAMESPACES.items():
    ET.register_namespace(_pfx, _uri)

W = f"{{{W_NS}}}"
M = f"{{{M_NS}}}"
R = f"{{{R_NS}}}"
WP = f"{{{WP_NS}}}"
A = f"{{{A_NS}}}"
PIC = f"{{{PIC_NS}}}"
W14 = f"{{{W14_NS}}}"

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[3]
DEFAULT_MS_DIR = REPO_ROOT / "thesis" / "manuscript"

# ---------------------------------------------------------------------------
# Deterministic LaTeX -> OMML (<m:oMath>) converter
# ---------------------------------------------------------------------------

LATEX_SYMBOLS = {
    "alpha": "α",
    "beta": "β",
    "gamma": "γ",
    "delta": "δ",
    "Delta": "Δ",
    "epsilon": "ε",
    "theta": "θ",
    "lambda": "λ",
    "mu": "μ",
    "pi": "π",
    "rho": "ρ",
    "sigma": "σ",
    "chi": "χ",
    "Omega": "Ω",
    "pm": "±",
    "times": "×",
    "cdot": "·",
    "le": "≤",
    "ge": "≥",
    "ne": "≠",
    "approx": "≈",
    "sim": "∼",
    "in": "∈",
    "implies": "⟹",
    "circ": "°",
    ",": " ",
    ";": " ",
    ":": " ",
    " ": " ",
    "!": "",
    "quad": "    ",
}

UPRIGHT_FUNCS = {"log", "ln", "max", "min", "det", "sin", "cos", "tan", "exp"}


def _make_m_rpr(sty="p", bold=False, scr=None, font="Cambria Math", sz=24):
    rpr = ET.Element(f"{M}rPr")
    if scr:
        sc = ET.SubElement(rpr, f"{M}scr")
        sc.set(f"{M}val", scr)
    if bold and sty == "p":
        st = ET.SubElement(rpr, f"{M}sty")
        st.set(f"{M}val", "b")
    elif sty != "i":
        st = ET.SubElement(rpr, f"{M}sty")
        st.set(f"{M}val", sty)
    wrpr = ET.SubElement(rpr, f"{W}rPr")
    rf = ET.SubElement(wrpr, f"{W}rFonts")
    rf.set(f"{W}ascii", font)
    rf.set(f"{W}hAnsi", font)
    if bold:
        b = ET.SubElement(wrpr, f"{W}b")
        b.set(f"{W}val", "1")
    if sz is not None and sz != 24:
        ET.SubElement(wrpr, f"{W}sz").set(f"{W}val", str(sz))
        ET.SubElement(wrpr, f"{W}szCs").set(f"{W}val", str(sz))
    sp = ET.SubElement(wrpr, f"{W}spacing")
    sp.set(f"{W}val", "0")
    return rpr


def _make_m_run(text, sty="i", bold=False, scr=None, sz=24):
    r = ET.Element(f"{M}r")
    if sty != "i" or bold or scr or (sz is not None and sz != 24):
        r.append(_make_m_rpr(sty=sty, bold=bold, scr=scr, sz=sz))
    else:
        rpr = ET.Element(f"{M}rPr")
        wrpr = ET.SubElement(rpr, f"{W}rPr")
        sp = ET.SubElement(wrpr, f"{W}spacing")
        sp.set(f"{W}val", "0")
        r.append(rpr)
    t = ET.SubElement(r, f"{M}t")
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    t.text = text
    return r


def _tokenize_latex(s):
    tokens = []
    i = 0
    n = len(s)
    while i < n:
        ch = s[i]
        if ch.isspace():
            i += 1
            continue
        if ch == "\\":
            if i + 1 < n and s[i + 1] in (",", ";", ":", "!", " ", "{", "}", "\\", "|"):
                tokens.append("\\" + s[i + 1])
                i += 2
            else:
                j = i + 1
                while j < n and s[j].isalpha():
                    j += 1
                tokens.append(s[i:j])
                i = j
        elif ch in "{}_^&":
            tokens.append(ch)
            i += 1
        elif ch.isdigit() or ch == ".":
            j = i
            while j < n and (s[j].isdigit() or s[j] == "."):
                j += 1
            tokens.append(s[i:j])
            i = j
        else:
            tokens.append(ch)
            i += 1
    return tokens


class LatexParser:
    def __init__(self, tokens):
        self.toks = tokens
        self.pos = 0

    def peek(self):
        return self.toks[self.pos] if self.pos < len(self.toks) else None

    def pop(self):
        t = self.toks[self.pos]
        self.pos += 1
        return t

    def parse_group_nodes(self):
        if self.peek() == "{":
            self.pop()
            if self.peek() == "," and self.pos + 1 < len(self.toks) and self.toks[self.pos + 1] == "}":
                self.pop()
                self.pop()
                return [_make_m_run(",", sty="p")]
            nodes = self.parse_expr(stop={"}"})
            if self.peek() == "}":
                self.pop()
            return nodes
        node = self.parse_atom()
        return [node] if node is not None else []

    def parse_text_group(self):
        """Read raw text inside \\text{...}, \\mathrm{...}, \\mathbf{...}, or \\mathcal{...}."""
        if self.peek() == "{":
            self.pop()
            depth = 1
            parts = []
            while self.pos < len(self.toks) and depth > 0:
                t = self.pop()
                if t == "{":
                    depth += 1
                elif t == "}":
                    depth -= 1
                elif t in ("\\,", "\\;", "\\:", "\\ "):
                    parts.append(" ")
                elif t == "\\!":
                    continue
                elif t.startswith("\\") and t[1:] in LATEX_SYMBOLS:
                    parts.append(LATEX_SYMBOLS[t[1:]])
                else:
                    parts.append(t)
            return "".join(parts).replace("--", "-")
        return (self.pop() if self.peek() else "").replace("--", "-")

    def parse_atom(self):
        t = self.peek()
        if t is None:
            return None
        if t == "{":
            nodes = self.parse_group_nodes()
            if len(nodes) == 1:
                return nodes[0]
            e = ET.Element(f"{M}e")
            for nd in nodes:
                e.append(nd)
            return e
        if t in ("^", "_"):
            return _make_m_run("", sty="p")
        self.pop()

        if t == "\\frac":
            num_nodes = self.parse_group_nodes()
            den_nodes = self.parse_group_nodes()
            f = ET.Element(f"{M}f")
            num = ET.SubElement(f, f"{M}num")
            den = ET.SubElement(f, f"{M}den")
            for nd in num_nodes:
                num.append(nd)
            for nd in den_nodes:
                den.append(nd)
            return f

        if t == "\\sqrt":
            arg_nodes = self.parse_group_nodes()
            rad = ET.Element(f"{M}rad")
            rpr = ET.SubElement(rad, f"{M}radPr")
            dh = ET.SubElement(rpr, f"{M}degHide")
            dh.set(f"{M}val", "1")
            ET.SubElement(rad, f"{M}deg")
            e = ET.SubElement(rad, f"{M}e")
            for nd in arg_nodes:
                e.append(nd)
            return rad

        if t == "\\sum":
            sub_nodes, sup_nodes = [], []
            for _ in range(2):
                if self.peek() == "_":
                    self.pop()
                    sub_nodes = self.parse_group_nodes()
                elif self.peek() == "^":
                    self.pop()
                    sup_nodes = self.parse_group_nodes()
            nary = ET.Element(f"{M}nary")
            npr = ET.SubElement(nary, f"{M}naryPr")
            chr_el = ET.SubElement(npr, f"{M}chr")
            chr_el.set(f"{M}val", "∑")
            ll = ET.SubElement(npr, f"{M}limLoc")
            ll.set(f"{M}val", "undOvr")
            if not sub_nodes:
                ET.SubElement(npr, f"{M}subHide").set(f"{M}val", "1")
            if not sup_nodes:
                ET.SubElement(npr, f"{M}supHide").set(f"{M}val", "1")
            sub = ET.SubElement(nary, f"{M}sub")
            for nd in sub_nodes:
                sub.append(nd)
            sup = ET.SubElement(nary, f"{M}sup")
            for nd in sup_nodes:
                sup.append(nd)
            e = ET.SubElement(nary, f"{M}e")
            body_nodes = self.parse_expr(stop={"+", "-", "=", ",", "}", ")", "]", "\\right"})
            for nd in body_nodes:
                e.append(nd)
            return nary

        if t in ("\\lceil", "\\lfloor"):
            close_tok = "\\rceil" if t == "\\lceil" else "\\rfloor"
            beg = "⌈" if t == "\\lceil" else "⌊"
            end = "⌉" if t == "\\lceil" else "⌋"
            inner = self.parse_expr(stop={close_tok})
            if self.peek() == close_tok:
                self.pop()
            return self._wrap_delim(inner, beg, end)

        if t == "\\left":
            beg = self.pop() if self.peek() else "("
            if beg in ("\\{", "\\["):
                beg = beg[1:]
            inner = self.parse_expr(stop={"\\right"})
            end = ")"
            if self.peek() == "\\right":
                self.pop()
                end = self.pop() if self.peek() else ")"
                if end in ("\\}", "\\]"):
                    end = end[1:]
            return self._wrap_delim(inner, beg, end)

        if t == "\\begin":
            _env = self.parse_text_group()
            rows = [[]]
            while self.pos < len(self.toks):
                if self.peek() == "\\end":
                    self.pop()
                    self.parse_text_group()
                    break
                if self.peek() == "\\\\":
                    self.pop()
                    rows.append([])
                    continue
                if self.peek() == "&":
                    self.pop()
                    continue
                cell_nodes = self.parse_expr(stop={"&", "\\\\", "\\end"})
                rows[-1].append(cell_nodes)
            m_el = ET.Element(f"{M}m")
            for row in rows:
                mr = ET.SubElement(m_el, f"{M}mr")
                for cell in row:
                    me = ET.SubElement(mr, f"{M}e")
                    for nd in cell:
                        me.append(nd)
            return self._wrap_delim([m_el], "[", "]")

        if t in ("\\text", "\\mathrm"):
            return _make_m_run(self.parse_text_group(), sty="p")

        if t == "\\mathbf":
            return _make_m_run(self.parse_text_group(), sty="p", bold=True)

        if t == "\\mathcal":
            return _make_m_run(self.parse_text_group(), sty="i", scr="script")

        if t in ("\\hat", "\\tilde", "\\bar", "\\overline"):
            inner = self.parse_group_nodes()
            if t in ("\\bar", "\\overline"):
                bar = ET.Element(f"{M}bar")
                bpr = ET.SubElement(bar, f"{M}barPr")
                ET.SubElement(bpr, f"{M}pos").set(f"{M}val", "top")
                e = ET.SubElement(bar, f"{M}e")
                for nd in inner:
                    e.append(nd)
                return bar
            acc = ET.Element(f"{M}acc")
            apr = ET.SubElement(acc, f"{M}accPr")
            ET.SubElement(apr, f"{M}chr").set(f"{M}val", "̂" if t == "\\hat" else "̃")
            e = ET.SubElement(acc, f"{M}e")
            for nd in inner:
                e.append(nd)
            return acc

        if t == "\\tag":
            self.parse_text_group()
            return None

        if t.startswith("\\"):
            name = t[1:]
            if name in UPRIGHT_FUNCS:
                return _make_m_run(name, sty="p")
            if name in LATEX_SYMBOLS:
                sym = LATEX_SYMBOLS[name]
                return _make_m_run(sym, sty="p") if sym else None
            return _make_m_run(name, sty="p")

        if t == "[":
            inner = self.parse_expr(stop={"]", "}"})
            if self.peek() == "]":
                self.pop()
                return self._wrap_delim(inner, "[", "]")
            e = ET.Element(f"{M}e")
            e.append(_make_m_run("[", sty="p"))
            for nd in inner:
                e.append(nd)
            return e

        if t[0].isdigit() or t in "+-=(),.;:/|<>!~":
            return _make_m_run(t, sty="p")
        return _make_m_run(t, sty="i")

    def _wrap_delim(self, inner_nodes, beg, end):
        d = ET.Element(f"{M}d")
        dpr = ET.SubElement(d, f"{M}dPr")
        ET.SubElement(dpr, f"{M}begChr").set(f"{M}val", beg)
        ET.SubElement(dpr, f"{M}endChr").set(f"{M}val", end)
        e = ET.SubElement(d, f"{M}e")
        for nd in inner_nodes:
            e.append(nd)
        return d

    def parse_scripted(self):
        base = self.parse_atom()
        if base is None:
            return None
        sub_nodes = None
        sup_nodes = None
        while self.peek() in ("_", "^"):
            op = self.pop()
            nodes = self.parse_group_nodes()
            if op == "_":
                sub_nodes = nodes
            else:
                sup_nodes = nodes
        if sub_nodes is not None and sup_nodes is not None:
            el = ET.Element(f"{M}sSubSup")
            e = ET.SubElement(el, f"{M}e")
            self._append_base(e, base)
            sub = ET.SubElement(el, f"{M}sub")
            for nd in sub_nodes:
                sub.append(nd)
            sup = ET.SubElement(el, f"{M}sup")
            for nd in sup_nodes:
                sup.append(nd)
            return el
        if sub_nodes is not None:
            el = ET.Element(f"{M}sSub")
            e = ET.SubElement(el, f"{M}e")
            self._append_base(e, base)
            sub = ET.SubElement(el, f"{M}sub")
            for nd in sub_nodes:
                sub.append(nd)
            return el
        if sup_nodes is not None:
            el = ET.Element(f"{M}sSup")
            e = ET.SubElement(el, f"{M}e")
            self._append_base(e, base)
            sup = ET.SubElement(el, f"{M}sup")
            for nd in sup_nodes:
                sup.append(nd)
            return el
        return base

    def _append_base(self, parent_e, base):
        if base.tag == f"{M}e":
            for ch in list(base):
                parent_e.append(ch)
        else:
            parent_e.append(base)

    def parse_expr(self, stop=None):
        stop = stop or set()
        nodes = []
        while self.pos < len(self.toks):
            if self.peek() in stop:
                break
            nd = self.parse_scripted()
            if nd is not None:
                if nd.tag == f"{M}e":
                    nodes.extend(list(nd))
                else:
                    nodes.append(nd)
        return nodes


def latex_to_omath(latex_str, sz=24):
    latex_str = re.sub(r"\\tag\{[^}]*\}", "", latex_str).strip()
    if latex_str == "^\\circ":
        omath = ET.Element(f"{M}oMath")
        omath.append(_make_m_run("°", sty="p", sz=sz))
        return omath
    tokens = _tokenize_latex(latex_str)
    parser = LatexParser(tokens)
    nodes = parser.parse_expr()
    omath = ET.Element(f"{M}oMath")
    for nd in nodes:
        omath.append(nd)
    if sz is not None and sz != 24:
        for mr in omath.findall(f".//{M}r"):
            rpr = mr.find(f"{M}rPr")
            if rpr is None:
                rpr = ET.Element(f"{M}rPr")
                mr.insert(0, rpr)
            wrpr = rpr.find(f"{W}rPr")
            if wrpr is None:
                wrpr = ET.SubElement(rpr, f"{W}rPr")
            if wrpr.find(f"{W}sz") is None:
                ET.SubElement(wrpr, f"{W}sz").set(f"{W}val", str(sz))
                ET.SubElement(wrpr, f"{W}szCs").set(f"{W}val", str(sz))
    return omath


# ---------------------------------------------------------------------------
# Inline Markdown -> Word runs / OMML
# ---------------------------------------------------------------------------

INLINE_TOKEN_RE = re.compile(
    r"(\$\$.*?\$\$|\$[^$\n]+?\$|\*\*\*[^*]+?\*\*\*|\*\*[^*]+?\*\*|\*[^*\n]+?\*|`[^`\n]+?`|_[^_\n]+?_)"
)


def make_run(text, bold=False, italic=False, sz=24, font="Times New Roman", color=None, vert_align=None):
    r = ET.Element(f"{W}r")
    rpr = ET.SubElement(r, f"{W}rPr")
    rf = ET.SubElement(rpr, f"{W}rFonts")
    rf.set(f"{W}ascii", font)
    rf.set(f"{W}cs", font)
    rf.set(f"{W}eastAsia", font)
    rf.set(f"{W}hAnsi", font)
    if bold:
        ET.SubElement(rpr, f"{W}b").set(f"{W}val", "1")
        ET.SubElement(rpr, f"{W}bCs").set(f"{W}val", "1")
    if italic:
        ET.SubElement(rpr, f"{W}i").set(f"{W}val", "1")
        ET.SubElement(rpr, f"{W}iCs").set(f"{W}val", "1")
    if color:
        ET.SubElement(rpr, f"{W}color").set(f"{W}val", color)
    if vert_align:
        ET.SubElement(rpr, f"{W}vertAlign").set(f"{W}val", vert_align)
    ET.SubElement(rpr, f"{W}spacing").set(f"{W}val", "0")
    if sz is not None and sz != 24:
        ET.SubElement(rpr, f"{W}sz").set(f"{W}val", str(sz))
        ET.SubElement(rpr, f"{W}szCs").set(f"{W}val", str(sz))
    ET.SubElement(rpr, f"{W}rtl").set(f"{W}val", "0")
    t = ET.SubElement(r, f"{W}t")
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    t.text = text
    return r


_COMPLEX_TABLE_MATH_CMDS = (
    "\\frac",
    "\\sqrt",
    "\\sum",
    "\\hat",
    "\\bar",
    "\\tilde",
    "\\overline",
    "\\lceil",
    "\\lfloor",
    "\\mathcal",
    "\\begin",
)

_TABLE_MATH_BINARY_OPS = {"=", "+", "-", "×", "·", "≤", "≥", "≠", "≈", "∼", "∈", "±", "<", ">"}


def _is_linear_table_math(latex_str):
    return not any(cmd in latex_str for cmd in _COMPLEX_TABLE_MATH_CMDS)


def append_table_math_runs(p_el, latex_str, base_bold=False, sz=20):
    """Render linear LaTeX math as native Times New Roman Word runs at exact table font size & weight."""
    s = latex_str.replace("\u2060", "").strip()
    s = re.sub(r"\\tag\{[^}]*\}", "", s).strip()
    s = re.sub(r"\^\{\\circ\}|\^\\circ", "°", s)
    runs = []  # list of [text, bold, italic, vert_align]

    def emit(txt, bold=base_bold, italic=False, vert=None):
        if not txt:
            return
        if runs and runs[-1][1] == bold and runs[-1][2] == italic and runs[-1][3] == vert:
            runs[-1][0] += txt
        else:
            runs.append([txt, bold, italic, vert])

    def read_braced_raw(src, idx):
        while idx < len(src) and src[idx].isspace():
            idx += 1
        if idx >= len(src):
            return "", idx
        if src[idx] != "{":
            return src[idx], idx + 1
        idx += 1
        depth = 1
        start = idx
        while idx < len(src) and depth > 0:
            if src[idx] == "\\" and idx + 1 < len(src):
                idx += 2
                continue
            if src[idx] == "{":
                depth += 1
            elif src[idx] == "}":
                depth -= 1
                if depth == 0:
                    return src[start:idx], idx + 1
            idx += 1
        return src[start:idx], idx

    def render_src(src, vert=None, forced_bold=None, forced_italic=None, in_sub=False):
        i = 0
        n = len(src)
        prev_kind = "START"  # START, OP, OPEN, VALUE, COMMA, FUNC
        while i < n:
            ch = src[i]
            eff_bold = base_bold if forced_bold is None else forced_bold
            if ch.isspace():
                i += 1
                continue
            if ch == "{":
                inner, i = read_braced_raw(src, i)
                if inner == ",":
                    emit(",", bold=eff_bold, italic=False, vert=vert)
                    prev_kind = "VALUE"
                else:
                    render_src(inner, vert=vert, forced_bold=forced_bold, forced_italic=forced_italic, in_sub=in_sub)
                    prev_kind = "VALUE"
                continue
            if ch in ("^", "_"):
                target_vert = vert if vert is not None else ("superscript" if ch == "^" else "subscript")
                i += 1
                while i < n and src[i].isspace():
                    i += 1
                if i < n:
                    if src[i] == "{":
                        inner, i = read_braced_raw(src, i)
                    elif src[i] == "\\":
                        j = i + 1
                        while j < n and src[j].isalpha():
                            j += 1
                        inner = src[i:j] if j > i + 1 else src[i:min(n, i + 2)]
                        i = len(inner) + i
                    else:
                        inner = src[i]
                        i += 1
                    render_src(
                        inner,
                        vert=target_vert,
                        forced_bold=forced_bold,
                        forced_italic=forced_italic,
                        in_sub=True,
                    )
                prev_kind = "VALUE"
                continue
            if ch == "\\":
                if i + 1 < n and not src[i + 1].isalpha():
                    cmd = src[i + 1]
                    i += 2
                    if cmd == "%":
                        emit("\u2060%", bold=eff_bold, italic=False, vert=vert)
                        prev_kind = "VALUE"
                    elif cmd in ("{", "}"):
                        emit(cmd, bold=eff_bold, italic=False, vert=vert)
                        prev_kind = "OPEN" if cmd == "{" else "VALUE"
                    elif cmd in (" ", ",", ";", ":"):
                        emit("" if in_sub else "\u00a0", bold=eff_bold, italic=False, vert=vert)
                    elif cmd == "!":
                        pass
                    else:
                        emit(cmd, bold=eff_bold, italic=False, vert=vert)
                        prev_kind = "VALUE"
                    continue
                j = i + 1
                while j < n and src[j].isalpha():
                    j += 1
                cmd = src[i + 1:j]
                i = j
                if cmd in ("text", "mathrm", "operatorname"):
                    txt_val, i = read_braced_raw(src, i)
                    if txt_val == "-":
                        emit("\u2060-\u2060", bold=eff_bold, italic=False, vert=vert)
                        prev_kind = "OP"
                    else:
                        # Preserve leading space as non-breaking unit separator (e.g. "\text{ m}" -> "\u00a0m")
                        if txt_val.startswith(" "):
                            txt_val = "\u00a0" + txt_val.lstrip(" ")
                        emit(txt_val, bold=eff_bold, italic=False, vert=vert)
                        prev_kind = "VALUE"
                    continue
                if cmd in ("mathbf", "boldsymbol"):
                    txt_val, i = read_braced_raw(src, i)
                    emit(txt_val, bold=True, italic=False, vert=vert)
                    prev_kind = "VALUE"
                    continue
                if cmd in ("left", "right"):
                    continue
                if cmd in UPRIGHT_FUNCS:
                    emit(cmd, bold=eff_bold, italic=False, vert=vert)
                    prev_kind = "FUNC"
                    continue
                sym = LATEX_SYMBOLS.get(cmd, cmd)
                if sym in _TABLE_MATH_BINARY_OPS and not in_sub:
                    if prev_kind in ("START", "OP", "OPEN", "COMMA"):
                        emit(sym + "\u00a0" if sym in ("≤", "≥", "±") else sym, bold=eff_bold, italic=False, vert=vert)
                    else:
                        emit(f" {sym} ", bold=eff_bold, italic=False, vert=vert)
                    prev_kind = "OP"
                else:
                    emit(sym, bold=eff_bold, italic=False, vert=vert)
                    prev_kind = "VALUE"
                continue
            if ch.isdigit() or (ch == "." and i + 1 < n and src[i + 1].isdigit()):
                j = i
                while j < n and (src[j].isdigit() or src[j] == "."):
                    j += 1
                if prev_kind == "FUNC":
                    emit(" ", bold=eff_bold, italic=False, vert=vert)
                emit(src[i:j], bold=eff_bold, italic=False, vert=vert)
                prev_kind = "VALUE"
                i = j
                continue
            if ch.isalpha():
                if prev_kind == "FUNC":
                    emit(" ", bold=eff_bold, italic=False, vert=vert)
                elif prev_kind == "VALUE" and not in_sub and runs and runs[-1][0][-1].isdigit():
                    if ch.isupper():
                        emit(" ", bold=eff_bold, italic=False, vert=vert)
                is_it = forced_italic if forced_italic is not None else True
                emit(ch, bold=eff_bold, italic=is_it, vert=vert)
                prev_kind = "VALUE"
                i += 1
                continue
            if ch == ",":
                emit("," if in_sub else ",\u00a0", bold=eff_bold, italic=False, vert=vert)
                prev_kind = "COMMA"
                i += 1
                continue
            if ch == ";":
                emit(";" if in_sub else "; ", bold=eff_bold, italic=False, vert=vert)
                prev_kind = "COMMA"
                i += 1
                continue
            if ch in ("(", "["):
                emit(ch, bold=eff_bold, italic=False, vert=vert)
                prev_kind = "OPEN"
                i += 1
                continue
            if ch in (")", "]"):
                emit(ch, bold=eff_bold, italic=False, vert=vert)
                prev_kind = "VALUE"
                i += 1
                continue
            if ch == "/":
                emit("/", bold=eff_bold, italic=False, vert=vert)
                prev_kind = "OP"
                i += 1
                continue
            if ch in ("-", "+"):
                if in_sub:
                    emit(ch, bold=eff_bold, italic=False, vert=vert)
                elif prev_kind in ("START", "OP", "OPEN", "COMMA"):
                    emit("-\u2060" if ch == "-" else "+", bold=eff_bold, italic=False, vert=vert)
                else:
                    emit(f" {ch} ", bold=eff_bold, italic=False, vert=vert)
                prev_kind = "OP"
                i += 1
                continue
            if ch in _TABLE_MATH_BINARY_OPS and not in_sub:
                if prev_kind in ("START", "OP", "OPEN", "COMMA"):
                    emit(ch + "\u00a0", bold=eff_bold, italic=False, vert=vert)
                else:
                    emit(f" {ch} ", bold=eff_bold, italic=False, vert=vert)
                prev_kind = "OP"
                i += 1
                continue
            emit(ch, bold=eff_bold, italic=False, vert=vert)
            prev_kind = "VALUE"
            i += 1

    render_src(s)
    for txt, b, it, va in runs:
        p_el.append(make_run(txt, bold=b, italic=it, sz=sz, vert_align=va))


CITATION_LOCATOR_RE = re.compile(
    r"(\((?:[^()\n]*?,\s*)?(?:19|20)\d\d[a-z]?)"
    r",\s*(?:pp?\.|Sec\.|Ch\.|Fig\.|Tab\.|Table|Eq\.|Art\.|hlm\.|hal\.|Bab|§)\s*[^()\n]*"
    r"(\))",
    flags=re.IGNORECASE,
)


def strip_citation_locators(text):
    """Strip page/section locators from parenthetical & narrative Harvard citations for submission output."""
    return CITATION_LOCATOR_RE.sub(r"\1\2", text)


def _insert_soft_breaks(text):
    """Allow clean line breaks after '_' and '/' in long identifiers/paths (outside math)."""
    text = re.sub(
        r"\b[A-Za-z0-9]+(?:_[A-Za-z0-9]+)+\b",
        lambda m: m.group(0).replace("_", "_\u200b") if len(m.group(0)) >= 10 else m.group(0),
        text,
    )
    text = re.sub(
        r"/[A-Za-z0-9._-]+(?:/[A-Za-z0-9._-]+)+",
        lambda m: m.group(0).replace("/", "/\u200b"),
        text,
    )
    return text


def append_inline_markdown(p_el, text, base_bold=False, base_italic=False, sz=24, table_math=False):
    lines = text.split("<br>")
    for li, segment in enumerate(lines):
        if li > 0:
            r_br = ET.Element(f"{W}r")
            ET.SubElement(r_br, f"{W}br")
            p_el.append(r_br)
        segment = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", segment)
        # Absorb tight outer parentheses around inline math so LibreOffice never strands '(' at line end
        if not table_math:
            segment = re.sub(r"\(\$([^$\n]+?)\$\)", r"$(\1)$", segment)
        pos = 0
        prev_was_special = False
        for m in INLINE_TOKEN_RE.finditer(segment):
            tok = m.group(0)
            is_math = (tok.startswith("$$") and tok.endswith("$$")) or (tok.startswith("$") and tok.endswith("$"))
            if m.start() > pos:
                plain = _insert_soft_breaks(segment[pos:m.start()])
                if prev_was_special and plain and plain[0] in ",.;:)":
                    plain = "\u2060" + plain
                if is_math and plain and plain[-1] in "([":
                    plain = plain + "\u2060"
                p_el.append(make_run(plain, bold=base_bold, italic=base_italic, sz=sz))
            if tok.startswith("$$") and tok.endswith("$$"):
                inner_m = tok[2:-2]
                if table_math and _is_linear_table_math(inner_m):
                    append_table_math_runs(p_el, inner_m, base_bold=base_bold, sz=sz)
                else:
                    p_el.append(latex_to_omath(inner_m, sz=sz))
                prev_was_special = True
            elif tok.startswith("$") and tok.endswith("$"):
                inner_m = tok[1:-1]
                if table_math and _is_linear_table_math(inner_m):
                    append_table_math_runs(p_el, inner_m, base_bold=base_bold, sz=sz)
                else:
                    p_el.append(latex_to_omath(inner_m, sz=sz))
                prev_was_special = True
            elif tok.startswith("***") and tok.endswith("***"):
                append_inline_markdown(p_el, tok[3:-3], base_bold=True, base_italic=True, sz=sz, table_math=table_math)
                prev_was_special = False
            elif tok.startswith("**") and tok.endswith("**"):
                append_inline_markdown(p_el, tok[2:-2], base_bold=True, base_italic=base_italic, sz=sz, table_math=table_math)
                prev_was_special = False
            elif tok.startswith("*") and tok.endswith("*"):
                append_inline_markdown(p_el, tok[1:-1], base_bold=base_bold, base_italic=True, sz=sz, table_math=table_math)
                prev_was_special = False
            elif tok.startswith("_") and tok.endswith("_"):
                inner = tok[1:-1]
                if " " in inner or all(c.isalpha() or c == "-" for c in inner):
                    append_inline_markdown(p_el, inner, base_bold=base_bold, base_italic=True, sz=sz, table_math=table_math)
                else:
                    p_el.append(make_run(_insert_soft_breaks(tok), bold=base_bold, italic=base_italic, sz=sz))
                prev_was_special = False
            elif tok.startswith("`") and tok.endswith("`"):
                p_el.append(make_run(_insert_soft_breaks(tok[1:-1]), bold=base_bold, italic=base_italic, sz=sz))
                prev_was_special = True
            pos = m.end()
        if pos < len(segment):
            plain = _insert_soft_breaks(segment[pos:])
            if prev_was_special and plain and plain[0] in ",.;:)":
                plain = "\u2060" + plain
            p_el.append(make_run(plain, bold=base_bold, italic=base_italic, sz=sz))


def clear_para_content(p_el):
    pPr = p_el.find(f"{W}pPr")
    for ch in list(p_el):
        if ch is not pPr:
            p_el.remove(ch)


def set_para_text(p_el, md_text, base_bold=False, base_italic=False, sz=24, table_math=False):
    clear_para_content(p_el)
    append_inline_markdown(p_el, md_text, base_bold=base_bold, base_italic=base_italic, sz=sz, table_math=table_math)


def el_text(el):
    return "".join(t.text for t in el.findall(f".//{W}t") if t.text).strip()


def p_style(el):
    if el.tag != f"{W}p":
        return ""
    ps = el.find(f"{W}pPr/{W}pStyle")
    return ps.attrib.get(f"{W}val", "") if ps is not None else ""


# ---------------------------------------------------------------------------
# Numbering Manager (Idempotent Lookup + Cloning)
# ---------------------------------------------------------------------------

class NumberingManager:
    def __init__(self, num_root):
        self.root = num_root
        self.max_abs = max(
            int(a.attrib.get(f"{W}abstractNumId", 0))
            for a in num_root.findall(f"{W}abstractNum")
        )
        self.max_num = max(
            int(n.attrib.get(f"{W}numId", 0))
            for n in num_root.findall(f"{W}num")
        )

    def _abs_by_id(self, aid):
        for a in self.root.findall(f"{W}abstractNum"):
            if a.attrib.get(f"{W}abstractNumId") == str(aid):
                return a
        return None

    def find_num_by_lvl_text(self, target_lvl_text, ilvl="0", fmt=None):
        """Return existing (numId, ilvl) if a numbering definition already matches lvlText."""
        for n in self.root.findall(f"{W}num"):
            aid_el = n.find(f"{W}abstractNumId")
            if aid_el is None:
                continue
            abs_el = self._abs_by_id(aid_el.attrib.get(f"{W}val"))
            if abs_el is None:
                continue
            for lvl in abs_el.findall(f"{W}lvl"):
                if ilvl is not None and lvl.attrib.get(f"{W}ilvl") != str(ilvl):
                    continue
                lt = lvl.find(f"{W}lvlText")
                nf = lvl.find(f"{W}numFmt")
                if lt is not None and lt.attrib.get(f"{W}val") == target_lvl_text:
                    if fmt is None or (nf is not None and nf.attrib.get(f"{W}val") == fmt):
                        return n.attrib.get(f"{W}numId"), lvl.attrib.get(f"{W}ilvl", "0")
        return None

    def clone_num_with_prefix(self, template_num_id, lvl0_text, bullet=False):
        tpl_abs_id = None
        for n in self.root.findall(f"{W}num"):
            if n.attrib.get(f"{W}numId") == str(template_num_id):
                tpl_abs_id = n.find(f"{W}abstractNumId").attrib.get(f"{W}val")
                break
        tpl_abs = self._abs_by_id(tpl_abs_id)
        if tpl_abs is None:
            raise RuntimeError(f"Template numId={template_num_id} not found in numbering.xml")
        new_abs = copy.deepcopy(tpl_abs)
        self.max_abs += 1
        new_abs.set(f"{W}abstractNumId", str(self.max_abs))
        for lvl in new_abs.findall(f"{W}lvl"):
            if lvl.attrib.get(f"{W}ilvl") == "0":
                lt = lvl.find(f"{W}lvlText")
                if lt is not None and lvl0_text is not None:
                    lt.set(f"{W}val", lvl0_text)
                if bullet:
                    nf = lvl.find(f"{W}numFmt")
                    if nf is not None:
                        nf.set(f"{W}val", "bullet")
        first_num_idx = next(i for i, ch in enumerate(self.root) if ch.tag == f"{W}num")
        self.root.insert(first_num_idx, new_abs)

        self.max_num += 1
        new_num = ET.Element(f"{W}num")
        new_num.set(f"{W}numId", str(self.max_num))
        ET.SubElement(new_num, f"{W}abstractNumId").set(f"{W}val", str(self.max_abs))
        self.root.append(new_num)
        return str(self.max_num)

    def ensure_heading_num(self, pattern, template_num_id):
        """Find or clone a clean ilvl=0/1 numbering definition for pattern (e.g., '4.%1.')."""
        hit = self.find_num_by_lvl_text(pattern, ilvl=None)
        if hit is not None:
            return hit
        nid = self.clone_num_with_prefix(template_num_id, pattern)
        return nid, "0"

    def fresh_list_num(self, template_num_id):
        return self.clone_num_with_prefix(template_num_id, None)


# ---------------------------------------------------------------------------
# Element Builders
# ---------------------------------------------------------------------------

def build_caption_para(tpl_cap, label_bold, title_md, keep_next=False):
    p = copy.deepcopy(tpl_cap)
    clear_para_content(p)
    pPr = p.find(f"{W}pPr")
    if pPr is not None:
        sp = pPr.find(f"{W}spacing")
        if sp is not None:
            sp.set(f"{W}line", "240")
            sp.set(f"{W}before", "60")
            sp.set(f"{W}after", "60")
        if pPr.find(f"{W}keepLines") is None:
            ET.SubElement(pPr, f"{W}keepLines")
        if keep_next and pPr.find(f"{W}keepNext") is None:
            ET.SubElement(pPr, f"{W}keepNext")
    p.append(make_run(label_bold, bold=True, sz=24))
    append_inline_markdown(p, " " + title_md, sz=24)
    return p


# Semantic per-figure width caps (inches, within 5.46 in portrait body width) so product
# cutouts, standalone site photos, low-res conceptual diagrams, and airy schematics render at
# proportionate academic scale while dense floorplans, multi-panel charts, and UI captures stay
# full-width for print legibility.
FIGURE_MAX_WIDTH_IN = {
    "gambar-1.1-fasilitas-pt-komatsu-remanufacturing-asia.jpg": 4.80,
    "gambar-2.1-prinsip-komunikasi-rfid-kommey-2023.png": 4.45,
    "gambar-2.3-chainway-ura4-fixed-reader.png": 2.75,
    "gambar-2.4-chainway-ant-rc05-antenna.png": 2.17,
    "gambar-2.4-pola-radiasi-chainway-ant-rc05.png": 5.20,
    "gambar-2.5-electron-el-uhf-mt05-tag.png": 2.45,
    "gambar-2.5-arsitektur-empat-lapisan-standar-internet-of-things.png": 2.05,
    "part-associated-tag-carrier-pt-kra.jpeg": 3.00,
    "gambar-2.8-skenario-propagasi-multipath-zhang-2021.png": 3.85,
    "gambar-2.9-irisan-waktu-berjalan-tong-2018.png": 3.60,
    "gambar-2.10-geometri-trilaterasi-cannizzaro-2020.png": 3.00,
    "gambar-3.1-diagram-alir-proyek.png": 4.70,
    "gambar-3.2-diagram-arsitektur-sistem.png": 4.90,
    "gambar-3.3-tata-letak-antena.png": 4.65,
    "gambar-3.4-penampang-vertikal-antena.png": 4.10,
    "gambar-3.5-erd-database.png": 5.35,
    "gambar-3.6-mockup-dasbor-pemantauan-spasial-2d.png": 5.20,
    "gambar-3.7-mockup-riwayat-pelacakan-spasial-part.png": 5.20,
    "gambar-4.1-realisasi-instalasi-fisik.jpg": 4.85,
    "gambar-4.3-peta-2d-pengujian-black-box.png": 4.60,
    "gambar-4.8-kurva-teoretis-friis-backscatter-per-antena.png": 4.55,
    "gambar-4.9-kurva-kalibrasi-penuh-3d-ldpl-per-antena.png": 4.85,
    "gambar-4.10-lanskap-pencarian-kombinasi-titik.png": 4.85,
    "gambar-4.11-kurva-kalibrasi-terbaik-3d-ldpl-per-antena.png": 4.85,
    "gambar-4.12-perbandingan-tiga-model-dan-friis-backscatter.png": 4.85,
    "gambar-4.16-peta-vektor-galat-3-model.png": 5.10,
    "gambar-4.20-antarmuka-pemantauan-status-ditahan.png": 4.85,
    "gambar-4.21-status-terkini-3-model.png": 4.40,
    "gambar-4.22-distribusi-status-konfigurasi-final.png": 4.80,
    "gambar-4.23-konfigurasi-model-spasial-aktif.png": 5.20,
}


def _calc_image_emu(img_path, max_cx=4991100, max_cy=4755000):
    p = Path(img_path)
    override_in = FIGURE_MAX_WIDTH_IN.get(p.name)
    if override_in is not None:
        max_cx = min(max_cx, int(round(override_in * 914400)))
    with Image.open(p) as im:
        w_px, h_px = im.size
    scale = min(max_cx / w_px, max_cy / h_px)
    return int(round(w_px * scale)), int(round(h_px * scale))


def build_image_para(tpl_img_p, img_path, rId, doc_pr_id):
    p = copy.deepcopy(tpl_img_p)
    pPr = p.find(f"{W}pPr")
    if pPr is not None and pPr.find(f"{W}keepNext") is None:
        ET.SubElement(pPr, f"{W}keepNext")
    cx, cy = _calc_image_emu(img_path)

    for ext in p.findall(f".//{WP}extent"):
        ext.set("cx", str(cx))
        ext.set("cy", str(cy))
    for ext in p.findall(f".//{A}ext"):
        ext.set("cx", str(cx))
        ext.set("cy", str(cy))
    for dp in p.findall(f".//{WP}docPr"):
        dp.set("id", str(doc_pr_id))
        dp.set("name", img_path.name)
    for blip in p.findall(f".//{A}blip"):
        blip.set(f"{R}embed", rId)
    return p


def _visible_table_text(s):
    s = re.sub(
        r"\\(?:text|mathrm|mathbf|mathcal)\{([^}]*)\}",
        lambda m: m.group(1),
        s,
    )
    s = s.replace("{,}", ",").replace("\\,", " ").replace("\\;", " ").replace("\\:", " ").replace("\\ ", " ").replace("\\!", "").replace("--", "-")
    for k, v in (
        ("\\le", "≤"),
        ("\\ge", "≥"),
        ("\\ne", "≠"),
        ("\\approx", "≈"),
        ("\\sim", "∼"),
        ("\\times", "×"),
        ("\\cdot", "·"),
        ("\\mu", "μ"),
        ("\\pi", "π"),
        ("\\rho", "ρ"),
        ("\\sigma", "σ"),
        ("\\lambda", "λ"),
        ("\\Omega", "Ω"),
        ("\\omega", "ω"),
        ("\\theta", "θ"),
        ("\\phi", "φ"),
        ("\\beta", "β"),
        ("\\delta", "δ"),
        ("\\eta", "η"),
        ("\\tau", "τ"),
        ("\\in", "∈"),
        ("\\infty", "∞"),
        ("\\pm", "±"),
        ("\\circ", "°"),
    ):
        s = s.replace(k, v)
    s = s.replace("$", "")
    s = re.sub(r"\*\*|\*|`|\{|\}|\\", "", s)
    return s


_NUMERIC_SLASH_TRIPLE_RE = re.compile(
    r"^-?\d[\d.,]*(?:\s*/\s*-?\d[\d.,]*){2}(?:\s*[a-zA-Z%°]+)?$"
)


def _tnr_text_width_dxa(text, font_sz, bold=False):
    """Estimate conservative single-line Times New Roman width in dxa for atomic table tokens."""
    em_dxa = font_sz * 10.0  # 1 pt = 20 dxa; font_sz is half-pt -> 1 em = font_sz * 10 dxa
    em_sum = 0.0
    for ch in text:
        if ch in " \u00a0.,;:'!|":
            em_sum += 0.26
        elif ch in "ilIjtfr":
            em_sum += 0.31
        elif ch in "/-()[]":
            em_sum += 0.31
        elif ch.isdigit():
            em_sum += 0.50
        elif ch in "mw":
            em_sum += 0.78
        elif ch in "MW":
            em_sum += 0.90
        elif ch.isupper():
            em_sum += 0.72
        else:
            em_sum += 0.48
    if bold:
        em_sum *= 1.14
    return int(em_sum * em_dxa * 1.05 + 0.99)


def build_table(tpl_tbl, headers, rows, alignments=None, font_sz=20, landscape=False):
    tbl = copy.deepcopy(tpl_tbl)
    tblPr = tbl.find(f"{W}tblPr")
    ncols = len(headers)
    total_w = 12780 if landscape else 7860
    tbl_ind = 2058

    tblW = tblPr.find(f"{W}tblW")
    if tblW is not None:
        tblW.set(f"{W}w", str(total_w))
    tblInd_el = tblPr.find(f"{W}tblInd")
    if tblInd_el is not None:
        tblInd_el.set(f"{W}w", str(tbl_ind))
    tblLay = tblPr.find(f"{W}tblLayout")
    if tblLay is not None:
        tblLay.set(f"{W}type", "fixed")

    # Proportional Times New Roman average character width (dxa):
    # Use tighter proportional widths for desired_w, and safe conservative widths for floor_w so no word ever splits
    char_dxa = 76 if font_sz <= 16 else (84 if font_sz <= 17 else (88 if font_sz <= 18 else 96))
    floor_dxa = 86 if font_sz <= 16 else (95 if font_sz <= 17 else (98 if font_sz <= 18 else 104))
    has_heavy_prose = (not landscape) and ncols >= 5 and any(
        len(_visible_table_text(cell)) >= 200 for row in rows for cell in row
    )
    has_wide_linear_math = (not landscape) and ncols >= 5 and any(
        len(_visible_table_text(m)) >= 42
        for row in rows
        for cell in row
        for m in re.findall(r"\$([^$\n]+?)\$", cell)
    )
    has_dense_3col_math = (not landscape) and ncols == 3 and len(rows) >= 10 and font_sz <= 17
    col_mins = []
    col_desired = []
    col_compact = []
    for ci in range(ncols):
        h_clean = _visible_table_text(headers[ci])
        h_toks = [tk for tk in re.split(r"[\s/_]+", h_clean) if tk]
        max_tok = max(
            ((int(len(tk) * 1.45 + 0.99) if tk.isupper() else int(len(tk) * 1.22 + 0.99)) for tk in h_toks),
            default=3,
        )
        max_tok_dxa = max(
            (_tnr_text_width_dxa(tk, font_sz, bold=True) for tk in h_toks),
            default=260,
        )
        max_math = max((len(_visible_table_text(m)) for m in re.findall(r"\$([^$\n]+?)\$", headers[ci])), default=0)
        row_lens = []
        triple_dxa = 0
        for row in rows:
            if ci < len(row):
                c_clean = _visible_table_text(row[ci]).strip()
                row_lens.append(len(c_clean))
                seg_max = max((len(_visible_table_text(m)) for m in re.findall(r"\$([^$\n]+?)\$", row[ci])), default=0)
                max_math = max(max_math, seg_max)
                # Keep slash-separated antenna numeric triples (e.g. "1.412 / 1.342 / 1.389", "-76,53 / -76,75 / -76,49")
                # atomic on 1 single line across portrait tables (Tabel 4.9, Tabel 4.15)
                if _NUMERIC_SLASH_TRIPLE_RE.match(c_clean):
                    triple_dxa = max(triple_dxa, _tnr_text_width_dxa(c_clean, font_sz, bold=False))
                # Preserve atomic numeric+unit strings (e.g. "+30 dBm", "-46,7098 dBm", "3,058 m", "36,33%")
                elif len(c_clean) <= 14 and re.search(r"\d", c_clean) and not re.search(r"\s/\s", c_clean):
                    max_tok = max(max_tok, int(len(c_clean) * 1.15 + 0.99))
                    max_tok_dxa = max(max_tok_dxa, _tnr_text_width_dxa(c_clean, font_sz, bold=False))
                for tk in re.split(r"[\s/_]+", c_clean):
                    if not tk:
                        continue
                    tl = int(len(tk) * 1.42 + 0.99) if tk.isupper() else int(len(tk) * 1.18 + 0.99)
                    max_tok = max(max_tok, min(tl, 15))
                    if len(tk) <= 15:
                        max_tok_dxa = max(max_tok_dxa, _tnr_text_width_dxa(tk, font_sz, bold=False))
        max_len = max(row_lens + [len(h_clean)], default=4)
        avg_len = (sum(row_lens) / len(row_lens)) if row_lens else len(h_clean)
        # Weight multi-line columns by effective length (no artificial 24-char cap)
        eff_len = 0.65 * avg_len + 0.35 * max_len
        if not landscape and max_math >= 6 and ncols == 3 and ci == 0:
            eff_len += 3.0

        pad_dxa = 52 if ncols >= 7 else (70 if has_wide_linear_math else 125)
        if (landscape and max_math >= 35) or (has_wide_linear_math and max_math >= 42):
            # Linear table math renders at exact table font_sz in Times New Roman (subscripts ~0.78x width)
            eq_dxa = max((int(_tnr_text_width_dxa(_visible_table_text(r[ci]), font_sz) * 0.83) for r in rows if ci < len(r)), default=0)
            eq_cap = 0.42 if landscape else 0.44
            floor_w = min(max(max_tok_dxa, eq_dxa) + pad_dxa + 40, int(total_w * eq_cap))
            desired_w = min(max(floor_w, eq_dxa + pad_dxa + 90), int(total_w * (eq_cap + 0.01)))
            is_compact = False
        elif triple_dxa > 0:
            # Guarantee single-line width for slash-separated antenna numeric triples
            triple_cap = 0.30 if ncols <= 6 else 0.24
            floor_w = min(max(max_tok_dxa, triple_dxa) + pad_dxa + 16, int(total_w * triple_cap))
            desired_w = min(max(floor_w, triple_dxa + pad_dxa + 40), int(total_w * (triple_cap + 0.02)))
            is_compact = True
        else:
            floor_cap = 0.30 if ncols <= 3 else (0.26 if ncols <= 6 else 0.21)
            if ncols >= 8 or has_heavy_prose or has_wide_linear_math:
                floor_w = min(max(max_tok_dxa, 3 * floor_dxa) + pad_dxa, int(total_w * floor_cap))
            else:
                floor_w = min(max(max_tok * floor_dxa, max_tok_dxa, min(max_math, 11) * floor_dxa, 3 * floor_dxa) + pad_dxa, int(total_w * floor_cap))
            is_compact = max_len <= (10 if (has_heavy_prose or has_wide_linear_math) else 34)
            if is_compact:
                full_line_dxa = max(
                    _tnr_text_width_dxa(h_clean, font_sz, bold=True),
                    max((_tnr_text_width_dxa(_visible_table_text(r[ci]), font_sz) for r in rows if ci < len(r)), default=0),
                )
                if has_dense_3col_math and ci == 1:
                    desired_w = full_line_dxa + 120
                else:
                    desired_w = max(floor_w, min(int(max_len * 1.08) * char_dxa, full_line_dxa) + pad_dxa + 40)
                    if ncols <= 6 and len(h_clean) <= 18:
                        # Keep compact multi-word headers & short model labels (e.g. Tabel 4.10) on 1 clean line
                        desired_w = max(desired_w, full_line_dxa + pad_dxa + 40)
                    if ncols == 2 and ci == 0:
                        desired_w = min(desired_w, int(total_w * 0.375))
            else:
                if (has_heavy_prose or has_wide_linear_math) and max_len <= 34:
                    # Keep short label/citation column compact (2 lines) so dense prose/equation columns breathe
                    desired_w = max(floor_w, int(max_len * 0.58) * char_dxa + pad_dxa)
                else:
                    desired_w = max(floor_w, int(eff_len * 1.10) * char_dxa + pad_dxa + 60)
        col_mins.append(floor_w)
        col_desired.append(desired_w)
        col_compact.append(is_compact)

    if sum(col_desired) <= total_w:
        col_widths = list(col_desired)
        extra = total_w - sum(col_widths)
        # For 2-col spec/config tables, keep Col 0 crisp at its 1-line width and give leftover room to Col 1
        if ncols == 2 and col_compact[0]:
            col_widths[1] += extra
        elif has_dense_3col_math and col_compact[1]:
            # Keep compact numeric Nilai column crisp at 1-line width and split leftover space across Col 0 & Col 2
            w0 = max(1, col_desired[0])
            w2 = max(1, col_desired[2])
            add0 = int(round(extra * w0 / (w0 + w2)))
            col_widths[0] += add0
            col_widths[2] += extra - add0
        else:
            weights = [max(1, d - 400) for d in col_desired]
            wsum = sum(weights)
            col_widths = [d + int(round(extra * w / wsum)) for d, w in zip(col_desired, weights)]
    elif sum(col_mins) <= total_w:
        col_widths = list(col_mins)
        extra = total_w - sum(col_widths)
        # First satisfy compact single-line columns (up to 40% of available extra) so short labels/triples don't wrap
        compact_needs = [
            max(0, d - m) if is_c else 0
            for d, m, is_c in zip(col_desired, col_widths, col_compact)
        ]
        c_sum = sum(compact_needs)
        if c_sum > 0:
            c_budget = min(c_sum, int(extra * (0.38 if ncols <= 4 else (0.50 if ncols <= 7 else 0.15))))
            for i in range(ncols):
                if compact_needs[i] > 0:
                    col_widths[i] += int(round(c_budget * compact_needs[i] / c_sum))
            extra = total_w - sum(col_widths)
        # Distribute all remaining width proportionally to unsatisfied desired widths
        deltas = [max(0, d - w) for d, w in zip(col_desired, col_widths)]
        dsum = sum(deltas)
        if dsum > 0 and extra > 0:
            col_widths = [w + int(round(extra * d / dsum)) for w, d in zip(col_widths, deltas)]
        elif extra > 0:
            col_widths = [w + extra // ncols for w in col_widths]
    else:
        msum = sum(col_mins)
        col_widths = [int(round(total_w * m / msum)) for m in col_mins]
    col_widths[-1] += total_w - sum(col_widths)

    tblGrid = tbl.find(f"{W}tblGrid")
    for ch in list(tblGrid):
        tblGrid.remove(ch)
    for cw in col_widths:
        ET.SubElement(tblGrid, f"{W}gridCol").set(f"{W}w", str(cw))

    existing_rows = tbl.findall(f"{W}tr")
    hdr_tpl = copy.deepcopy(existing_rows[0])
    body_tpl = copy.deepcopy(existing_rows[1])
    for r in existing_rows:
        tbl.remove(r)

    hpad = "25" if ncols >= 7 else ("34" if has_wide_linear_math else ("42" if (has_heavy_prose or has_dense_3col_math) else "60"))
    vpad = "26" if (has_heavy_prose or has_dense_3col_math) else ("32" if (len(rows) >= 15 or has_wide_linear_math) else ("36" if len(rows) >= 10 else "45"))
    # Always keep cell line spacing >= 240 (1.0x) because LibreOffice Writer drops subsequent rows
    # when a <w:cantSplit/> table row with line < 240 splits right against a page bottom margin.
    cell_line = "240"

    def make_row(tr_tpl, cells, is_hdr=False, is_last=False, keep_next=False):
        tr = copy.deepcopy(tr_tpl)
        trPr = tr.find(f"{W}trPr")
        if trPr is None:
            trPr = ET.Element(f"{W}trPr")
            tr.insert(0, trPr)
        cs = trPr.find(f"{W}cantSplit")
        if cs is None:
            cs = ET.SubElement(trPr, f"{W}cantSplit")
        cs.set(f"{W}val", "1")
        if is_hdr and trPr.find(f"{W}tblHeader") is None:
            ET.SubElement(trPr, f"{W}tblHeader")
        elif not is_hdr and trPr.find(f"{W}tblHeader") is not None:
            trPr.remove(trPr.find(f"{W}tblHeader"))
        th = trPr.find(f"{W}trHeight")
        if th is not None:
            th.set(f"{W}val", "260" if is_hdr else "0")

        tcs = tr.findall(f"{W}tc")
        tc_tpl = copy.deepcopy(tcs[0])
        for tc in tcs:
            tr.remove(tc)
        for ci, txt in enumerate(cells[:ncols]):
            tc = copy.deepcopy(tc_tpl)
            tcPr = tc.find(f"{W}tcPr")
            if tcPr is None:
                tcPr = ET.Element(f"{W}tcPr")
                tc.insert(0, tcPr)
            tcW = tcPr.find(f"{W}tcW")
            if tcW is None:
                tcW = ET.SubElement(tcPr, f"{W}tcW")
            tcW.set(f"{W}w", str(col_widths[ci]))
            tcW.set(f"{W}type", "dxa")

            borders = tcPr.find(f"{W}tcBorders")
            if borders is None:
                borders = ET.SubElement(tcPr, f"{W}tcBorders")
            for bname in list(borders):
                borders.remove(bname)
            if is_hdr:
                for bn in ("top", "bottom"):
                    b = ET.SubElement(borders, f"{W}{bn}")
                    b.set(f"{W}val", "single")
                    b.set(f"{W}sz", "6")
                    b.set(f"{W}space", "0")
                    b.set(f"{W}color", "000000")
            else:
                for bn, bsz in (("top", "4"), ("bottom", "6" if is_last else "4")):
                    b = ET.SubElement(borders, f"{W}{bn}")
                    b.set(f"{W}val", "single")
                    b.set(f"{W}sz", bsz)
                    b.set(f"{W}space", "0")
                    b.set(f"{W}color", "000000")

            tcMar = tcPr.find(f"{W}tcMar")
            if tcMar is None:
                tcMar = ET.SubElement(tcPr, f"{W}tcMar")
            for side, val in (("top", vpad), ("bottom", vpad), ("left", hpad), ("right", hpad)):
                el_m = tcMar.find(f"{W}{side}")
                if el_m is None:
                    el_m = ET.SubElement(tcMar, f"{W}{side}")
                el_m.set(f"{W}w", val)
                el_m.set(f"{W}type", "dxa")

            p = tc.find(f"{W}p")
            pPr = p.find(f"{W}pPr")
            if pPr is not None:
                ind = pPr.find(f"{W}ind")
                if ind is not None:
                    pPr.remove(ind)
                sp = pPr.find(f"{W}spacing")
                if sp is not None:
                    sp.set(f"{W}line", cell_line)
                    sp.set(f"{W}before", "0")
                    sp.set(f"{W}after", "0")
                jc = pPr.find(f"{W}jc")
                if jc is None:
                    jc = ET.SubElement(pPr, f"{W}jc")
                if is_hdr:
                    jc.set(f"{W}val", "center")
                elif alignments and ci < len(alignments):
                    jc.set(f"{W}val", alignments[ci])
                else:
                    jc.set(f"{W}val", "left")
                if keep_next and pPr.find(f"{W}keepNext") is None:
                    ET.SubElement(pPr, f"{W}keepNext")
                elif not keep_next and pPr.find(f"{W}keepNext") is not None:
                    pPr.remove(pPr.find(f"{W}keepNext"))

            cell_txt = re.sub(r"(?<![\w,])-(?=\d)", "-\u2060", txt)

            # Keep slash-separated antenna numeric triples (e.g. "1.412 / 1.342 / 1.389", "-76,53 / -76,75 / -76,49")
            # atomic on 1 single line with non-breaking spaces around '/'
            if not is_hdr and _NUMERIC_SLASH_TRIPLE_RE.match(_visible_table_text(txt).strip()):
                cell_txt = re.sub(r"\s*/\s*", "\u00a0/\u00a0", cell_txt)
            # Keep compact numeric ranges (e.g. 1,00-3,50 m, 865-868 MHz, 500-60.000 ms) atomic on one line
            cell_txt = re.sub(r"(?<=\d)-(?=\d)", "\u2060-\u2060", cell_txt)
            # Keep short measurement units attached to numbers or closing parens in table cells
            cell_txt = re.sub(
                r"([\d)])\s+(%|m|s|cm|mm|ms|dBm|dBi|dB|Hz|MHz|mW|Ω|°C|μm)\b",
                lambda m: f"{m.group(1)}\u00a0{m.group(2)}",
                cell_txt,
            )
            cell_txt = re.sub(r"(\d)\s*(%)", lambda m: f"{m.group(1)}\u2060{m.group(2)}", cell_txt)
            # Keep 2D coordinate pairs atomic so (x, y) never splits mid-coordinate
            cell_txt = re.sub(
                r"\((\s*-?\d[^()]{0,20}),\s+(-?\d[^()]{0,20})\)",
                lambda m: f"({m.group(1)},\u00a0{m.group(2)})",
                cell_txt,
            )
            # Prevent awkward breaks inside short hyphenated model/test codes
            cell_txt = re.sub(r"\b(EL|Ant|BB|FR|NFR|UHF)-", lambda m: m.group(1) + "\u2011", cell_txt)
            if is_hdr:
                cell_txt = cell_txt.replace("1 / 2 / 3", "1/\u20602/\u20603")
                cell_txt = re.sub(r"(\$s_\{xy\}\$)\s+(\d)", r"\1<br>\2", cell_txt)
            set_para_text(p, cell_txt, base_bold=is_hdr, sz=font_sz, table_math=True)
            tr.append(tc)
        return tr

    tbl.append(make_row(hdr_tpl, headers, is_hdr=True, keep_next=True))
    hpad_int = int(hpad)
    est_row_lines = [
        max(
            (
                max(
                    1,
                    int(
                        (len(_visible_table_text(cell)) + max(1, (cw - 2 * hpad_int) // max(1, char_dxa)) - 1)
                        // max(1, (cw - 2 * hpad_int) // max(1, char_dxa))
                    ),
                )
                for cell, cw in zip(row, col_widths)
            ),
            default=1,
        )
        for row in rows
    ]
    est_total_lines = sum(est_row_lines)
    keep_all = len(rows) <= 5 and est_total_lines <= 10
    keep_first_pair = len(rows) > 1 and (est_row_lines[0] + est_row_lines[1] <= 5)
    for ri, row in enumerate(rows):
        tbl.append(
            make_row(
                body_tpl,
                row,
                is_hdr=False,
                is_last=(ri == len(rows) - 1),
                keep_next=((ri < len(rows) - 1) if keep_all else (ri == 0 and keep_first_pair)),
            )
        )
    return tbl


def build_pseudocode_box(tpl_tbl, code_lines):
    """Multi-row 1-column shaded code frame so long listings split cleanly across pages without sparse intro pages."""
    tbl = copy.deepcopy(tpl_tbl)
    tblPr = tbl.find(f"{W}tblPr")
    tblW = tblPr.find(f"{W}tblW")
    if tblW is not None:
        tblW.set(f"{W}w", "7860")
    tblInd_el = tblPr.find(f"{W}tblInd")
    if tblInd_el is not None:
        tblInd_el.set(f"{W}w", "2070")
    tblBorders = tblPr.find(f"{W}tblBorders")
    if tblBorders is None:
        tblBorders = ET.SubElement(tblPr, f"{W}tblBorders")
    for ch in list(tblBorders):
        tblBorders.remove(ch)
    for bn in ("top", "bottom", "left", "right"):
        b = ET.SubElement(tblBorders, f"{W}{bn}")
        b.set(f"{W}val", "single")
        b.set(f"{W}sz", "4")
        b.set(f"{W}space", "0")
        b.set(f"{W}color", "BFBFBF")
    for bn in ("insideH", "insideV"):
        ET.SubElement(tblBorders, f"{W}{bn}").set(f"{W}val", "none")

    tblGrid = tbl.find(f"{W}tblGrid")
    for ch in list(tblGrid):
        tblGrid.remove(ch)
    ET.SubElement(tblGrid, f"{W}gridCol").set(f"{W}w", "7860")

    rows = tbl.findall(f"{W}tr")
    row_tpl = copy.deepcopy(rows[1])
    for r in rows:
        tbl.remove(r)

    n_lines = len(code_lines)
    for li, line in enumerate(code_lines):
        tr = copy.deepcopy(row_tpl)
        trPr = tr.find(f"{W}trPr")
        if trPr is not None:
            th = trPr.find(f"{W}tblHeader")
            if th is not None:
                trPr.remove(th)
            cs = trPr.find(f"{W}cantSplit")
            if cs is None:
                cs = ET.SubElement(trPr, f"{W}cantSplit")
            cs.set(f"{W}val", "1")
            trH = trPr.find(f"{W}trHeight")
            if trH is not None:
                trH.set(f"{W}val", "0")
        tcs = tr.findall(f"{W}tc")
        tc = copy.deepcopy(tcs[0])
        for old_tc in tcs:
            tr.remove(old_tc)
        tcPr = tc.find(f"{W}tcPr")
        tcW = tcPr.find(f"{W}tcW")
        if tcW is None:
            tcW = ET.SubElement(tcPr, f"{W}tcW")
        tcW.set(f"{W}w", "7860")
        tcW.set(f"{W}type", "dxa")
        borders = tcPr.find(f"{W}tcBorders")
        if borders is None:
            borders = ET.SubElement(tcPr, f"{W}tcBorders")
        for ch in list(borders):
            borders.remove(ch)
        for bn in ("left", "right"):
            b = ET.SubElement(borders, f"{W}{bn}")
            b.set(f"{W}val", "single")
            b.set(f"{W}sz", "4")
            b.set(f"{W}space", "0")
            b.set(f"{W}color", "BFBFBF")
        for bn, show in (("top", li == 0), ("bottom", li == n_lines - 1)):
            b = ET.SubElement(borders, f"{W}{bn}")
            if show:
                b.set(f"{W}val", "single")
                b.set(f"{W}sz", "4")
                b.set(f"{W}space", "0")
                b.set(f"{W}color", "BFBFBF")
            else:
                b.set(f"{W}val", "none")
        tcMar = tcPr.find(f"{W}tcMar")
        if tcMar is None:
            tcMar = ET.SubElement(tcPr, f"{W}tcMar")
        for side, mval in (
            ("top", "70" if li == 0 else "0"),
            ("bottom", "70" if li == n_lines - 1 else "0"),
            ("left", "100"),
            ("right", "100"),
        ):
            sm = tcMar.find(f"{W}{side}")
            if sm is None:
                sm = ET.SubElement(tcMar, f"{W}{side}")
            sm.set(f"{W}w", mval)
            sm.set(f"{W}type", "dxa")
        shd = tcPr.find(f"{W}shd")
        if shd is None:
            shd = ET.SubElement(tcPr, f"{W}shd")
        shd.set(f"{W}val", "clear")
        shd.set(f"{W}color", "auto")
        shd.set(f"{W}fill", "F7F7F7")

        p = tc.find(f"{W}p")
        pPr = p.find(f"{W}pPr")
        if pPr is not None:
            ind = pPr.find(f"{W}ind")
            if ind is not None:
                pPr.remove(ind)
            jc = pPr.find(f"{W}jc")
            if jc is None:
                jc = ET.SubElement(pPr, f"{W}jc")
            jc.set(f"{W}val", "left")
            sp = pPr.find(f"{W}spacing")
            if sp is not None:
                sp.set(f"{W}line", "240")
                sp.set(f"{W}before", "0")
                sp.set(f"{W}after", "0")
            if li < min(3, n_lines - 1):
                if pPr.find(f"{W}keepNext") is None:
                    ET.SubElement(pPr, f"{W}keepNext")
            elif pPr.find(f"{W}keepNext") is not None:
                pPr.remove(pPr.find(f"{W}keepNext"))
        clear_para_content(p)
        p.append(make_run(line if line else " ", sz=20))
        tr.append(tc)
        tbl.append(tr)
    return tbl


# ---------------------------------------------------------------------------
# Markdown Parsing
# ---------------------------------------------------------------------------

def parse_md_table(lines, start_idx):
    hdr = [c.strip() for c in lines[start_idx].strip().strip("|").split("|")]
    sep = [c.strip() for c in lines[start_idx + 1].strip().strip("|").split("|")]
    aligns = []
    for s in sep:
        if s.startswith(":") and s.endswith(":"):
            aligns.append("center")
        elif s.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")
    rows = []
    idx = start_idx + 2
    while idx < len(lines) and lines[idx].strip().startswith("|"):
        row = [c.strip() for c in lines[idx].strip().strip("|").split("|")]
        rows.append(row)
        idx += 1
    return hdr, aligns, rows, idx


def parse_md_lines(lines):
    """Parse markdown lines into structured blocks."""
    blocks = []
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        s = line.strip()
        if not s:
            i += 1
            continue
        if s.startswith("# "):
            blocks.append(("h1", s[2:].strip()))
            i += 1
        elif s.startswith("## "):
            blocks.append(("h2", s[3:].strip()))
            i += 1
        elif s.startswith("### "):
            blocks.append(("h3", s[4:].strip()))
            i += 1
        elif s.startswith("$$"):
            if s.endswith("$$") and len(s) > 4:
                blocks.append(("display_eq", s[2:-2].strip()))
                i += 1
            else:
                eq_lines = [s[2:]]
                i += 1
                while i < len(lines) and not lines[i].strip().endswith("$$"):
                    eq_lines.append(lines[i])
                    i += 1
                if i < len(lines):
                    eq_lines.append(lines[i].strip()[:-2])
                    i += 1
                blocks.append(("display_eq", "\n".join(eq_lines).strip()))
        elif s.startswith("```"):
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i].rstrip())
                i += 1
            if i < len(lines):
                i += 1
            blocks.append(("code", code_lines))
        elif s.startswith("!["):
            m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", s)
            if m:
                blocks.append(("image", (m.group(1), m.group(2))))
            i += 1
        elif re.match(r"^\*\*Gambar \d+\.\d+\.\*\*", s):
            m = re.match(r"^\*\*(Gambar \d+\.\d+\.)\*\*\s*(.+)$", s)
            if m:
                blocks.append(("fig_cap", (m.group(1), m.group(2))))
            i += 1
        elif re.match(r"^\*\*Tabel \d+\.\d+\.\*\*", s):
            m = re.match(r"^\*\*(Tabel \d+\.\d+\.)\*\*\s*(.+)$", s)
            if m:
                blocks.append(("tbl_cap", (m.group(1), m.group(2))))
            i += 1
        elif s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
            hdr, aligns, rows, next_i = parse_md_table(lines, i)
            blocks.append(("table", (hdr, aligns, rows)))
            i = next_i
        elif re.match(r"^\d+\.\s+", s) or s.startswith("- "):
            items = []
            ordered = bool(re.match(r"^\d+\.\s+", s))
            while i < len(lines):
                cur = lines[i].strip()
                if ordered and re.match(r"^\d+\.\s+", cur):
                    item_txt = re.sub(r"^\d+\.\s+", "", cur)
                    sub_paras = []
                    i += 1
                    while (
                        i < len(lines)
                        and lines[i].startswith("   ")
                        and lines[i].strip()
                        and not re.match(r"^\d+\.\s+", lines[i].strip())
                    ):
                        sub_paras.append(lines[i].strip())
                        i += 1
                    items.append((item_txt, sub_paras))
                elif not ordered and cur.startswith("- "):
                    items.append((cur[2:].strip(), []))
                    i += 1
                elif cur == "" and i + 1 < len(lines) and (
                    (ordered and re.match(r"^\d+\.\s+", lines[i + 1].strip()))
                    or (not ordered and lines[i + 1].strip().startswith("- "))
                ):
                    i += 1
                else:
                    break
            blocks.append(("list", (ordered, items)))
        else:
            para_lines = [s]
            i += 1
            while i < len(lines):
                nxt = lines[i].strip()
                if (
                    not nxt
                    or nxt.startswith("#")
                    or nxt.startswith("$$")
                    or nxt.startswith("```")
                    or nxt.startswith("![")
                    or nxt.startswith("|")
                    or re.match(r"^\*\*(Gambar|Tabel) \d+\.\d+\.\*\*", nxt)
                    or re.match(r"^\d+\.\s+", nxt)
                    or nxt.startswith("- ")
                ):
                    break
                para_lines.append(nxt)
                i += 1
            blocks.append(("para", " ".join(para_lines)))
    return blocks


def parse_md_blocks(md_path):
    return parse_md_lines(Path(md_path).read_text(encoding="utf-8").splitlines())


def clean_heading_title(raw_title):
    return re.sub(r"^\d+(?:\.\d+)*\.\s*", "", raw_title).strip()


def iter_chapter_indices(ms_dir):
    """Discover BAB_1.md .. BAB_N.md in ascending numeric order."""
    found = []
    for p in Path(ms_dir).glob("BAB_*.md"):
        m = re.match(r"^BAB_(\d+)\.md$", p.name)
        if m:
            found.append((int(m.group(1)), p.name))
    return sorted(found, key=lambda x: x[0])


def _make_tnr_rpr(bold=False, sz=24):
    rpr = ET.Element(f"{W}rPr")
    rf = ET.SubElement(rpr, f"{W}rFonts")
    rf.set(f"{W}ascii", "Times New Roman")
    rf.set(f"{W}cs", "Times New Roman")
    rf.set(f"{W}eastAsia", "Times New Roman")
    rf.set(f"{W}hAnsi", "Times New Roman")
    ET.SubElement(rpr, f"{W}b").set(f"{W}val", "1" if bold else "0")
    ET.SubElement(rpr, f"{W}bCs").set(f"{W}val", "1" if bold else "0")
    ET.SubElement(rpr, f"{W}sz").set(f"{W}val", str(sz))
    ET.SubElement(rpr, f"{W}szCs").set(f"{W}val", str(sz))
    return rpr


def make_tab_run(sz=24):
    r = ET.Element(f"{W}r")
    r.append(_make_tnr_rpr(bold=False, sz=sz))
    ET.SubElement(r, f"{W}tab")
    return r


def _normalize_index_ppr(pPr, tab_pos="9900", bold=False, sz=24):
    if pPr is None:
        return
    tabs = pPr.find(f"{W}tabs")
    if tabs is not None:
        for t in tabs.findall(f"{W}tab"):
            if t.get(f"{W}val") == "right":
                t.set(f"{W}pos", str(tab_pos))
                t.set(f"{W}leader", "dot")
    old_rpr = pPr.find(f"{W}rPr")
    if old_rpr is not None:
        pPr.remove(old_rpr)
    rpr = _make_tnr_rpr(bold=bold, sz=sz)
    ET.SubElement(rpr, f"{W}color").set(f"{W}val", "000000")
    ET.SubElement(rpr, f"{W}spacing").set(f"{W}val", "0")
    ET.SubElement(rpr, f"{W}u").set(f"{W}val", "none")
    pPr.append(rpr)


def _normalize_styles_xml(xml_bytes):
    """Replace template Calibri defaults with Times New Roman so dynamic fields/tabs never fall back to sans-serif."""
    root = ET.fromstring(xml_bytes)
    for rf in root.iter(f"{W}rFonts"):
        for attr in (f"{W}ascii", f"{W}cs", f"{W}eastAsia", f"{W}hAnsi"):
            if rf.attrib.get(attr) == "Calibri":
                rf.set(attr, "Times New Roman")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def _normalize_page_footer_xml(xml_bytes):
    """Ensure PAGE field runs in footers are split cleanly with explicit Times New Roman 12 pt formatting."""
    root = ET.fromstring(xml_bytes)
    p = root.find(f"{W}p")
    if p is None:
        return xml_bytes
    pPr = p.find(f"{W}pPr")
    for ch in list(p):
        if ch is not pPr:
            p.remove(ch)
    if pPr is not None:
        old_rpr = pPr.find(f"{W}rPr")
        if old_rpr is not None:
            pPr.remove(old_rpr)
        pPr.append(_make_tnr_rpr(bold=False, sz=24))
    for ftype in ("begin", "separate", "end"):
        r = ET.Element(f"{W}r")
        r.append(_make_tnr_rpr(bold=False, sz=24))
        ET.SubElement(r, f"{W}fldChar").set(f"{W}fldCharType", ftype)
        p.append(r)
        if ftype == "begin":
            ri = ET.Element(f"{W}r")
            ri.append(_make_tnr_rpr(bold=False, sz=24))
            it = ET.SubElement(ri, f"{W}instrText")
            it.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            it.text = " PAGE "
            p.append(ri)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def make_pageref_runs(bookmark_name, cached_text="—", bold=False, sz=24):
    runs = []
    for ftype in ("begin", "separate", "end"):
        r = ET.Element(f"{W}r")
        r.append(_make_tnr_rpr(bold=bold, sz=sz))
        ET.SubElement(r, f"{W}fldChar").set(f"{W}fldCharType", ftype)
        runs.append(r)
        if ftype == "begin":
            ri = ET.Element(f"{W}r")
            ri.append(_make_tnr_rpr(bold=bold, sz=sz))
            it = ET.SubElement(ri, f"{W}instrText")
            it.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            it.text = f" PAGEREF {bookmark_name} \\h "
            runs.append(ri)
        elif ftype == "separate":
            runs.append(make_run(cached_text, bold=bold, sz=sz))
    return runs


def make_toc_entry(tpl_p, text, page_str, bookmark_name, indent_left, bold=False, use_pageref=True):
    p = copy.deepcopy(tpl_p)
    pPr = p.find(f"{W}pPr")
    if pPr is not None:
        ind = pPr.find(f"{W}ind")
        if ind is not None:
            ind.set(f"{W}left", str(indent_left))
            ind.set(f"{W}right", "1150")
            ind.set(f"{W}firstLine", "0")
        sp = pPr.find(f"{W}spacing")
        if sp is not None:
            sp.set(f"{W}before", "0")
            sp.set(f"{W}after", "0")
            sp.set(f"{W}line", "188")
        if pPr.find(f"{W}keepLines") is None:
            ET.SubElement(pPr, f"{W}keepLines")
        _normalize_index_ppr(pPr, tab_pos="9900", bold=False, sz=24)
    clear_para_content(p)
    if bookmark_name:
        hl = ET.Element(f"{W}hyperlink")
        hl.set(f"{W}anchor", bookmark_name)
        append_inline_markdown(hl, text, base_bold=bold, sz=24)
        hl.append(make_tab_run(sz=24))
        p.append(hl)
    else:
        append_inline_markdown(p, text, base_bold=bold, sz=24)
        p.append(make_tab_run(sz=24))
    if use_pageref and bookmark_name:
        for r_pg in make_pageref_runs(bookmark_name, cached_text=page_str, bold=bold, sz=24):
            p.append(r_pg)
    else:
        p.append(make_run(page_str, bold=bold, sz=24))
    return p


# ---------------------------------------------------------------------------
# Semantic Prototype & Front-Matter Discovery
# ---------------------------------------------------------------------------

def discover_latest_seed_docx(repo_root=REPO_ROOT):
    pattern = str(repo_root / "thesis" / "submissions" / "final-report" / "*" / "11231089_Tugas Akhir_Skema Proyek.docx")
    matches = sorted(
        m for m in glob.glob(pattern)
        if not Path(m).parent.name.endswith("-signed")
    )
    if not matches:
        raise FileNotFoundError(f"No seed DOCX found matching {pattern}")
    return Path(matches[-1])


def find_heading_idx(children, prefix, start=0, end=None, exact=False):
    stop = len(children) if end is None else end
    p_up = prefix.upper()
    for i in range(start, stop):
        ch = children[i]
        if p_style(ch) == "Heading1":
            t = el_text(ch).upper()
            if (exact and t == p_up) or (not exact and t.startswith(p_up)):
                return i
    return None


def find_next_sect_idx(children, start):
    for i in range(start, len(children)):
        if children[i].tag == f"{W}p" and children[i].find(f"{W}pPr/{W}sectPr") is not None:
            return i
    return None


def extract_semantic_templates(body_children, bab1_idx, daftar_isi_idx, daftar_gambar_idx, daftar_notasi_idx):
    """Extract canonical OOXML prototypes semantically (zero hardcoded body indices)."""
    tpl = {}
    tpl["h1"] = copy.deepcopy(body_children[bab1_idx])
    nxt = body_children[bab1_idx + 1]
    if nxt.tag == f"{W}p" and not el_text(nxt):
        tpl["h1_spacer"] = copy.deepcopy(nxt)
    else:
        p_sp = ET.Element(f"{W}p")
        pPr = ET.SubElement(p_sp, f"{W}pPr")
        sp = ET.SubElement(pPr, f"{W}spacing")
        sp.set(f"{W}before", "0")
        sp.set(f"{W}after", "0")
        sp.set(f"{W}line", "240")
        tpl["h1_spacer"] = p_sp

    dp_idx = find_heading_idx(body_children, "DAFTAR PUSTAKA", start=bab1_idx) or len(body_children)

    for i in range(bab1_idx, len(body_children)):
        ch = body_children[i]
        st = p_style(ch)
        if "h2" not in tpl and st == "Heading2":
            tpl["h2"] = copy.deepcopy(ch)
        if "h3" not in tpl and st == "Heading3":
            tpl["h3"] = copy.deepcopy(ch)
        if (
            "body_p" not in tpl
            and ch.tag == f"{W}p"
            and not st
            and ch.find(f"{W}pPr/{W}numPr") is None
            and ch.find(f"{W}pPr/{W}ind") is not None
            and ch.find(f"{W}pPr/{W}ind").attrib.get(f"{W}firstLine") == "630"
            and len(el_text(ch)) > 80
        ):
            tpl["body_p"] = copy.deepcopy(ch)
        if "list_num" not in tpl and ch.tag == f"{W}p" and not st and ch.find(f"{W}pPr/{W}numPr") is not None:
            tpl["list_num"] = copy.deepcopy(ch)
        if (
            "eq" not in tpl
            and ch.tag == f"{W}p"
            and ch.find(f".//{M}oMath") is not None
            and ch.find(f"{W}pPr/{W}tabs") is not None
        ):
            tpl["eq"] = copy.deepcopy(ch)
        if "img_p" not in tpl and ch.tag == f"{W}p" and ch.find(f".//{W}drawing") is not None:
            tpl["img_p"] = copy.deepcopy(ch)
        if "cap" not in tpl and ch.tag == f"{W}p" and el_text(ch).startswith("Gambar "):
            tpl["cap"] = copy.deepcopy(ch)
        if "tbl" not in tpl and ch.tag == f"{W}tbl":
            tpl["tbl"] = copy.deepcopy(ch)
        if (
            "pagebreak" not in tpl
            and ch.tag == f"{W}p"
            and any(b.attrib.get(f"{W}type") == "page" for b in ch.findall(f".//{W}br"))
        ):
            tpl["pagebreak"] = copy.deepcopy(ch)

    for i in range(dp_idx + 1, len(body_children)):
        ch = body_children[i]
        ind = ch.find(f"{W}pPr/{W}ind")
        if ch.tag == f"{W}p" and ind is not None and ind.attrib.get(f"{W}hanging") == "630" and el_text(ch):
            tpl["bib"] = copy.deepcopy(ch)
            break

    # Front-matter templates
    sdt = next((body_children[i] for i in range(daftar_isi_idx, daftar_gambar_idx) if body_children[i].tag == f"{W}sdt"), None)
    if sdt is None:
        raise RuntimeError("Could not locate DAFTAR ISI <w:sdt> in seed DOCX")
    tpl["toc_p"] = copy.deepcopy(sdt.find(f".//{W}sdtContent/{W}p"))

    dg_end = find_next_sect_idx(body_children, daftar_gambar_idx)
    list_fig_p = next(
        (body_children[i] for i in range(daftar_gambar_idx + 1, dg_end) if body_children[i].tag == f"{W}p" and el_text(body_children[i])),
        None,
    )
    if list_fig_p is None:
        raise RuntimeError("Could not locate DAFTAR GAMBAR entry prototype in seed DOCX")
    tpl["list_fig_p"] = copy.deepcopy(list_fig_p)

    notasi_tbl = next((body_children[i] for i in range(daftar_notasi_idx + 1, bab1_idx) if body_children[i].tag == f"{W}tbl"), None)
    if notasi_tbl is None:
        raise RuntimeError("Could not locate DAFTAR NOTASI <w:tbl> in seed DOCX")
    tpl["notasi_tbl"] = copy.deepcopy(notasi_tbl)

    # Final Arabic Portrait sectPr (ensure portrait A4 even if seed ended after landscape)
    sect_el = copy.deepcopy(body_children[-1])
    if sect_el.tag != f"{W}sectPr":
        raise RuntimeError("Seed DOCX body does not end with <w:sectPr>")
    pgSz = sect_el.find(f"{W}pgSz")
    if pgSz is not None:
        pgSz.set(f"{W}w", "11920")
        pgSz.set(f"{W}h", "16840")
        if f"{W}orient" in pgSz.attrib:
            del pgSz.attrib[f"{W}orient"]
    pgn = sect_el.find(f"{W}pgNumType")
    if pgn is None:
        pgn = ET.SubElement(sect_el, f"{W}pgNumType")
    pgn.set(f"{W}start", "1")
    if f"{W}fmt" in pgn.attrib:
        del pgn.attrib[f"{W}fmt"]
    tpl["final_sectPr"] = sect_el

    required = ("h1", "h1_spacer", "h2", "h3", "body_p", "list_num", "eq", "img_p", "cap", "tbl", "bib")
    missing = [k for k in required if k not in tpl]
    if missing:
        raise RuntimeError(f"Missing required OOXML prototypes in seed DOCX: {missing}")
    return tpl


def _extract_date_from_md(md_path):
    txt = Path(md_path).read_text(encoding="utf-8")
    m = re.search(r"Balikpapan,\s*\d{1,2}\s+[A-Za-z]+\s+\d{4}", txt)
    return m.group(0) if m else None


def _extract_month_year_from_pengesahan(md_path):
    txt = Path(md_path).read_text(encoding="utf-8")
    m = re.search(r"\*\*([A-Z]+,\s*\d{4})\*\*", txt)
    return m.group(1) if m else None


def _replace_balikpapan_date(el, new_date):
    if not new_date:
        return
    for t in el.findall(f".//{W}t"):
        if t.text and re.search(r"Balikpapan,\s*\d{1,2}\s+[A-Za-z]+\s+\d{4}", t.text):
            t.text = re.sub(r"Balikpapan,\s*\d{1,2}\s+[A-Za-z]+\s+\d{4}", new_date, t.text)


# ---------------------------------------------------------------------------
# Built-In OOXML Package Validator
# ---------------------------------------------------------------------------

def validate_docx(docx_path):
    """Verify XML well-formedness, relationship resolution, and zero raw syntax leaks."""
    errors = []
    with zipfile.ZipFile(docx_path, "r") as zin:
        names = set(zin.namelist())
        for name in sorted(names):
            if name.endswith(".xml") or name.endswith(".rels"):
                try:
                    ET.fromstring(zin.read(name))
                except ET.ParseError as exc:
                    errors.append(f"Malformed XML in {name}: {exc}")

        doc_root = ET.fromstring(zin.read("word/document.xml"))
        rels_root = ET.fromstring(zin.read("word/_rels/document.xml.rels"))
        rel_map = {r.attrib["Id"]: r.attrib for r in rels_root}

        # Verify all image blips and external hyperlinks resolve
        for blip in doc_root.findall(f".//{A}blip"):
            rid = blip.attrib.get(f"{R}embed")
            if rid not in rel_map:
                errors.append(f"Unresolved image r:embed={rid}")
            else:
                target = "word/" + rel_map[rid]["Target"]
                if target not in names:
                    errors.append(f"Missing media file {target} for {rid}")

        bookmark_names = {
            bm.attrib.get(f"{W}name")
            for bm in doc_root.findall(f".//{W}bookmarkStart")
            if bm.attrib.get(f"{W}name")
        }
        for hl in doc_root.findall(f".//{W}hyperlink"):
            rid = hl.attrib.get(f"{R}id")
            if rid and rid not in rel_map:
                errors.append(f"Unresolved hyperlink r:id={rid}")
            anchor = hl.attrib.get(f"{W}anchor")
            if anchor and anchor not in bookmark_names:
                errors.append(f"Unresolved internal hyperlink w:anchor={anchor}")

        # Check raw Markdown/LaTeX leaks in text nodes
        for tag in (f"{W}t", f"{M}t"):
            for t in doc_root.findall(f".//{tag}"):
                txt = t.text or ""
                if "$" in txt or "**" in txt or "`" in txt:
                    errors.append(f"Raw syntax leak in {tag}: {txt[:80]!r}")
                if tag == f"{M}t" and "\\" in txt:
                    errors.append(f"Unhandled LaTeX backslash in m:t: {txt[:80]!r}")

        # Verify zero in-text citation locators before DAFTAR PUSTAKA and zero en-dashes outside DAFTAR PUSTAKA
        body_el = doc_root.find(f"{W}body")
        if body_el is not None:
            in_dp = False
            passed_dp = False
            for ch in body_el:
                if ch.tag == f"{W}p" and p_style(ch) == "Heading1":
                    h_up = el_text(ch).strip().upper()
                    if h_up == "DAFTAR PUSTAKA":
                        in_dp = True
                        passed_dp = True
                    elif in_dp:
                        in_dp = False
                for p_node in ([ch] if ch.tag == f"{W}p" else ch.findall(f".//{W}p")):
                    ptxt = el_text(p_node)
                    if not passed_dp:
                        m_loc = CITATION_LOCATOR_RE.search(ptxt)
                        if m_loc:
                            errors.append(f"Citation locator leak in body/table: {m_loc.group(0)!r}")
                    if not in_dp and "\u2013" in ptxt:
                        errors.append(f"En-dash (U+2013) leak outside DAFTAR PUSTAKA: {ptxt[:80]!r}")

    return errors


# ---------------------------------------------------------------------------
# Main Document Builder
# ---------------------------------------------------------------------------

def build_docx(source_docx, out_docx, ms_dir=DEFAULT_MS_DIR, page_map_path=None, validate=True, signature_path=None):
    source_docx = Path(source_docx)
    out_docx = Path(out_docx)
    ms_dir = Path(ms_dir)
    page_map = json.loads(Path(page_map_path).read_text(encoding="utf-8")) if page_map_path else {}

    with zipfile.ZipFile(source_docx, "r") as zin:
        entries = {name: zin.read(name) for name in zin.namelist()}

    doc_root = ET.fromstring(entries["word/document.xml"])
    num_root = ET.fromstring(entries["word/numbering.xml"])
    rels_root = ET.fromstring(entries["word/_rels/document.xml.rels"])
    ct_root = ET.fromstring(entries["[Content_Types].xml"])

    body = doc_root.find(f"{W}body")
    body_children = list(body)

    # Locate front-matter landmarks semantically
    idx_oris = find_heading_idx(body_children, "PERNYATAAN ORISINALITAS")
    idx_publ = find_heading_idx(body_children, "PERNYATAAN PERSETUJUAN PUBLIKASI")
    idx_peng = find_heading_idx(body_children, "LEMBAR PENGESAHAN")
    idx_pers = find_heading_idx(body_children, "LEMBAR PERSETUJUAN")  # Proposal-only, removed if present
    idx_kp = find_heading_idx(body_children, "KATA PENGANTAR")
    idx_abs_id = find_heading_idx(body_children, "ABSTRAK", exact=True)
    idx_abs_en = find_heading_idx(body_children, "ABSTRACT", exact=True)
    idx_toc = find_heading_idx(body_children, "DAFTAR ISI", exact=True)
    idx_lof = find_heading_idx(body_children, "DAFTAR GAMBAR", exact=True)
    idx_lot = find_heading_idx(body_children, "DAFTAR TABEL", exact=True)
    idx_not = find_heading_idx(body_children, "DAFTAR NOTASI", exact=True)
    idx_bab1 = find_heading_idx(body_children, "BAB 1")

    for name, val in (
        ("PERNYATAAN ORISINALITAS", idx_oris),
        ("PERNYATAAN PERSETUJUAN PUBLIKASI", idx_publ),
        ("LEMBAR PENGESAHAN", idx_peng),
        ("KATA PENGANTAR", idx_kp),
        ("ABSTRAK", idx_abs_id),
        ("ABSTRACT", idx_abs_en),
        ("DAFTAR ISI", idx_toc),
        ("DAFTAR GAMBAR", idx_lof),
        ("DAFTAR TABEL", idx_lot),
        ("DAFTAR NOTASI", idx_not),
        ("BAB 1", idx_bab1),
    ):
        if val is None:
            raise RuntimeError(f"Required section '{name}' not found in seed DOCX {source_docx}")

    tpl = extract_semantic_templates(body_children, idx_bab1, idx_toc, idx_lof, idx_not)

    # Ensure Content_Types has png/jpg/jpeg
    existing_exts = {el.attrib.get("Extension", "").lower() for el in ct_root.findall(f"{{{CT_NS}}}Default")}
    for ext, ctype in (("png", "image/png"), ("jpg", "image/jpeg"), ("jpeg", "image/jpeg")):
        if ext not in existing_exts:
            d_el = ET.SubElement(ct_root, f"{{{CT_NS}}}Default")
            d_el.set("Extension", ext)
            d_el.set("ContentType", ctype)

    # Relationships helper
    max_rid = max((int(r.attrib["Id"][3:]) for r in rels_root if r.attrib.get("Id", "").startswith("rId")), default=0)

    def add_rel(rel_type, target, target_mode=None):
        nonlocal max_rid
        max_rid += 1
        rid = f"rId{max_rid}"
        rel = ET.SubElement(rels_root, f"{{{REL_NS}}}Relationship")
        rel.set("Id", rid)
        rel.set("Type", rel_type)
        rel.set("Target", target)
        if target_mode:
            rel.set("TargetMode", target_mode)
        return rid

    # 0. Sanitize default style fonts (Calibri -> Times New Roman) and normalize PAGE footers
    if "word/styles.xml" in entries:
        entries["word/styles.xml"] = _normalize_styles_xml(entries["word/styles.xml"])
    if "word/footer13.xml" in entries:
        entries["word/footer13.xml"] = _normalize_page_footer_xml(entries["word/footer13.xml"])

    # 1. Dynamic Roman footer for Front Matter (idempotent)
    roman_ftr_rid = None
    for rel in rels_root:
        if rel.attrib.get("Target") == "footer_roman.xml":
            roman_ftr_rid = rel.attrib["Id"]
            break
    entries["word/footer_roman.xml"] = _normalize_page_footer_xml(entries["word/footer13.xml"])
    if not any(el.attrib.get("PartName") == "/word/footer_roman.xml" for el in ct_root.findall(f"{{{CT_NS}}}Override")):
        ov = ET.SubElement(ct_root, f"{{{CT_NS}}}Override")
        ov.set("PartName", "/word/footer_roman.xml")
        ov.set("ContentType", "application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml")
    if roman_ftr_rid is None:
        roman_ftr_rid = add_rel(
            "http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer",
            "footer_roman.xml",
        )

    # Enable updateFields in word/settings.xml
    settings_root = ET.fromstring(entries["word/settings.xml"])
    if settings_root.find(f"{W}updateFields") is None:
        uf = ET.Element(f"{W}updateFields")
        uf.set(f"{W}val", "true")
        settings_root.insert(0, uf)
    entries["word/settings.xml"] = ET.tostring(settings_root, encoding="utf-8", xml_declaration=True)

    first_roman_set = False
    for idx in range(0, idx_bab1):
        sp = body_children[idx].find(f"{W}pPr/{W}sectPr")
        if sp is None:
            continue
        ftrs = sp.findall(f"{W}footerReference")
        if not ftrs:
            continue
        for ftr in ftrs:
            ftr.set(f"{R}id", roman_ftr_rid)
        pgn = sp.find(f"{W}pgNumType")
        if pgn is None:
            pgn = ET.SubElement(sp, f"{W}pgNumType")
        pgn.set(f"{W}fmt", "lowerRoman")
        if not first_roman_set:
            pgn.set(f"{W}start", "1")
            first_roman_set = True
        elif f"{W}start" in pgn.attrib:
            del pgn.attrib[f"{W}start"]

    def _strip_front_matter_drawings(el):
        removed = False
        for parent in el.iter():
            for child in list(parent):
                if child.tag in (f"{W}drawing", f"{W}pict"):
                    parent.remove(child)
                    removed = True
        return removed

    def _append_signature_anchor(p_el, rid, d_id, name, cx, cy, pos_h, pos_v):
        run = ET.SubElement(p_el, f"{W}r")
        drw = ET.SubElement(run, f"{W}drawing")
        anc = ET.SubElement(drw, f"{WP}anchor", {
            "allowOverlap": "1",
            "behindDoc": "0",
            "distB": "114300",
            "distT": "114300",
            "distL": "114300",
            "distR": "114300",
            "hidden": "0",
            "layoutInCell": "1",
            "locked": "0",
            "relativeHeight": "0",
            "simplePos": "0",
        })
        ET.SubElement(anc, f"{WP}simplePos", {"x": "0", "y": "0"})
        ph = ET.SubElement(anc, f"{WP}positionH", {"relativeFrom": "column"})
        ET.SubElement(ph, f"{WP}posOffset").text = str(pos_h)
        pv = ET.SubElement(anc, f"{WP}positionV", {"relativeFrom": "paragraph"})
        ET.SubElement(pv, f"{WP}posOffset").text = str(pos_v)
        ET.SubElement(anc, f"{WP}extent", {"cx": str(cx), "cy": str(cy)})
        ET.SubElement(anc, f"{WP}effectExtent", {"b": "0", "l": "0", "r": "0", "t": "0"})
        ET.SubElement(anc, f"{WP}wrapNone")
        ET.SubElement(anc, f"{WP}docPr", {"id": str(d_id), "name": name})
        gr = ET.SubElement(anc, f"{A}graphic")
        gd = ET.SubElement(gr, f"{A}graphicData", {"uri": PIC_NS})
        pic = ET.SubElement(gd, f"{PIC}pic")
        nv = ET.SubElement(pic, f"{PIC}nvPicPr")
        ET.SubElement(nv, f"{PIC}cNvPr", {"id": "0", "name": name})
        ET.SubElement(nv, f"{PIC}cNvPicPr", {"preferRelativeResize": "0"})
        bf = ET.SubElement(pic, f"{PIC}blipFill")
        ET.SubElement(bf, f"{A}blip", {f"{R}embed": rid})
        ET.SubElement(bf, f"{A}srcRect", {"b": "0", "l": "0", "r": "0", "t": "0"})
        st = ET.SubElement(bf, f"{A}stretch")
        ET.SubElement(st, f"{A}fillRect")
        sp = ET.SubElement(pic, f"{PIC}spPr")
        xf = ET.SubElement(sp, f"{A}xfrm")
        ET.SubElement(xf, f"{A}off", {"x": "0", "y": "0"})
        ET.SubElement(xf, f"{A}ext", {"cx": str(cx), "cy": str(cy)})
        ET.SubElement(sp, f"{A}prstGeom", {"prst": "rect"})
        ET.SubElement(sp, f"{A}ln")

    sig_rid = None
    sig_aspect = None
    if signature_path:
        sig_file = Path(signature_path).resolve()
        if not sig_file.is_file():
            raise FileNotFoundError(f"Signature image not found: {sig_file}")
        with Image.open(sig_file) as im:
            sig_w, sig_h = im.size
        sig_aspect = sig_w / sig_h
        sig_ext = sig_file.suffix.lower() if sig_file.suffix else ".png"
        sig_media = f"media/signature{sig_ext}"
        entries[f"word/{sig_media}"] = sig_file.read_bytes()
        existing_sig_rid = next(
            (r.attrib["Id"] for r in rels_root if r.attrib.get("Target") == sig_media),
            None,
        )
        sig_rid = existing_sig_rid or add_rel(
            "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image",
            sig_media,
        )

    # 2. Update Front Matter content dynamically from thesis/manuscript/*.md
    oris_date = _extract_date_from_md(ms_dir / "PERNYATAAN_ORISINALITAS.md")
    for idx in range(idx_oris, idx_publ):
        el_or = body_children[idx]
        _replace_balikpapan_date(el_or, oris_date)
        _strip_front_matter_drawings(el_or)
        if sig_rid and el_text(el_or).startswith("Balikpapan,"):
            _append_signature_anchor(
                el_or, sig_rid, 18, "signature_orisinalitas.png",
                round(1750000 * sig_aspect), 1750000, pos_h=3516000, pos_v=233000,
            )

    publ_date = _extract_date_from_md(ms_dir / "PERNYATAAN_PUBLIKASI.md")
    seen_publ_date = False
    publ_date_idx = None
    for idx in range(idx_publ, idx_peng):
        el_pub = body_children[idx]
        _replace_balikpapan_date(el_pub, publ_date)
        t_pub = el_text(el_pub)
        _strip_front_matter_drawings(el_pub)
        if t_pub.startswith("Balikpapan,"):
            seen_publ_date = True
            publ_date_idx = idx
        elif seen_publ_date and not t_pub:
            sp_gap = el_pub.find(f"{W}pPr/{W}spacing")
            if sp_gap is not None:
                sp_gap.set(f"{W}line", "380")
        elif seen_publ_date and "Rizky Irswanda" in t_pub:
            sp_nm = el_pub.find(f"{W}pPr/{W}spacing")
            if sp_nm is not None:
                sp_nm.set(f"{W}before", "140")
    if sig_rid and publ_date_idx is not None:
        publ_anchor_el = (
            body_children[publ_date_idx - 1]
            if publ_date_idx > idx_publ and not el_text(body_children[publ_date_idx - 1])
            else body_children[publ_date_idx]
        )
        _append_signature_anchor(
            publ_anchor_el, sig_rid, 11, "signature_publikasi.png",
            round(1580000 * sig_aspect), 1580000, pos_h=3643000, pos_v=253000,
        )

    # LEMBAR PENGESAHAN normalization & examiner table sync
    peng_end = find_next_sect_idx(body_children, idx_peng)
    peng_month_year = _extract_month_year_from_pengesahan(ms_dir / "LEMBAR_PENGESAHAN.md")
    peng_blocks = parse_md_blocks(ms_dir / "LEMBAR_PENGESAHAN.md")
    peng_tbl_data = next((b[1] for b in peng_blocks if b[0] == "table"), None)
    for idx in range(idx_peng, peng_end + 1):
        el_lp = body_children[idx]
        if el_lp.tag == f"{W}p":
            for r in el_lp.findall(f".//{W}r"):
                c = r.find(f"{W}rPr/{W}color")
                if c is not None:
                    r.find(f"{W}rPr").remove(c)
            pPr_lp = el_lp.find(f"{W}pPr")
            t_lp = el_text(el_lp)
            if pPr_lp is not None and t_lp:
                ind_lp = pPr_lp.find(f"{W}ind")
                if ind_lp is None:
                    ind_lp = ET.SubElement(pPr_lp, f"{W}ind")
                ind_lp.set(f"{W}left", "2058")
                ind_lp.set(f"{W}right", "720")
                ind_lp.set(f"{W}firstLine", "0")
                if f"{W}hanging" in ind_lp.attrib:
                    del ind_lp.attrib[f"{W}hanging"]
                jc_lp = pPr_lp.find(f"{W}jc")
                if jc_lp is None:
                    jc_lp = ET.SubElement(pPr_lp, f"{W}jc")
                jc_lp.set(f"{W}val", "center")
            for t in el_lp.findall(f".//{W}t"):
                if t.text and "NIM." in t.text:
                    t.text = re.sub(r"NIM\.\s*", "NIM. ", t.text)
                if peng_month_year and t.text and re.search(r"[A-Z]+,\s*\d{4}", t.text):
                    t.text = re.sub(r"[A-Z]+,\s*\d{4}", peng_month_year, t.text)
        elif el_lp.tag == f"{W}tbl":
            lp_cols = (5400, 2560, 700)
            lp_tblPr = el_lp.find(f"{W}tblPr")
            if lp_tblPr is not None:
                if lp_tblPr.find(f"{W}tblW") is not None:
                    lp_tblPr.find(f"{W}tblW").set(f"{W}w", str(sum(lp_cols)))
                if lp_tblPr.find(f"{W}tblInd") is not None:
                    lp_tblPr.find(f"{W}tblInd").set(f"{W}w", "1600")
            lp_grid = el_lp.find(f"{W}tblGrid")
            if lp_grid is not None:
                for ch in list(lp_grid):
                    lp_grid.remove(ch)
                for cw in lp_cols:
                    ET.SubElement(lp_grid, f"{W}gridCol").set(f"{W}w", str(cw))
            trs = el_lp.findall(f"{W}tr")
            if peng_tbl_data is not None and trs:
                _hdr, _al, peng_rows = peng_tbl_data
                row_tpl_lp = copy.deepcopy(trs[0])
                for tr in trs:
                    el_lp.remove(tr)
                for prow in peng_rows:
                    tr = copy.deepcopy(row_tpl_lp)
                    th = tr.find(f"{W}trPr/{W}trHeight")
                    if th is not None:
                        th.set(f"{W}val", "520")
                    for ci, tc in enumerate(tr.findall(f"{W}tc")[:3]):
                        tcPr = tc.find(f"{W}tcPr")
                        if tcPr is None:
                            tcPr = ET.Element(f"{W}tcPr")
                            tc.insert(0, tcPr)
                        tcW = tcPr.find(f"{W}tcW")
                        if tcW is None:
                            tcW = ET.SubElement(tcPr, f"{W}tcW")
                        tcW.set(f"{W}w", str(lp_cols[ci]))
                        tcW.set(f"{W}type", "dxa")
                        tcMar = tcPr.find(f"{W}tcMar")
                        if tcMar is None:
                            tcMar = ET.SubElement(tcPr, f"{W}tcMar")
                        for side, mval in (("left", "0"), ("right", "60")):
                            sm = tcMar.find(f"{W}{side}")
                            if sm is None:
                                sm = ET.SubElement(tcMar, f"{W}{side}")
                            sm.set(f"{W}w", mval)
                            sm.set(f"{W}type", "dxa")
                        p_cell = tc.find(f"{W}p")
                        if p_cell is not None:
                            sp_c = p_cell.find(f"{W}pPr/{W}spacing")
                            if sp_c is not None:
                                sp_c.set(f"{W}line", "240")
                                sp_c.set(f"{W}before", "60")
                                sp_c.set(f"{W}after", "60")
                            set_para_text(p_cell, prow[ci] if ci < len(prow) else "", sz=24)
                    el_lp.append(tr)

    # KATA PENGANTAR (dynamic 1..N items, atomic signature block)
    kp_end = find_next_sect_idx(body_children, idx_kp)
    kp_lines = (ms_dir / "KATA_PENGANTAR.md").read_text(encoding="utf-8").splitlines()
    kp_nonempty = [
        l.strip()
        for l in kp_lines
        if l.strip() and not l.strip().startswith("#") and not l.strip().startswith("<")
    ]
    kp_intro = kp_nonempty[0]
    kp_items = [re.sub(r"^\d+\.\s*", "", l) for l in kp_nonempty if re.match(r"^\d+\.\s*", l)]
    kp_outro = next(
        l
        for l in kp_nonempty[1:]
        if not re.match(r"^\d+\.\s*", l)
        and not l.startswith("Balikpapan")
        and l not in ("Penulis,", "Rizky Irswanda Ramadhana")
    )
    kp_date = _extract_date_from_md(ms_dir / "KATA_PENGANTAR.md")

    kp_list_indices = [
        i
        for i in range(idx_kp + 1, kp_end + 1)
        if body_children[i].tag == f"{W}p" and body_children[i].find(f"{W}pPr/{W}numPr") is not None
    ]
    kp_intro_idx = next(
        i
        for i in range(idx_kp + 1, kp_list_indices[0])
        if body_children[i].tag == f"{W}p" and el_text(body_children[i])
    )
    kp_outro_idx = next(
        i
        for i in range(kp_list_indices[-1] + 1, kp_end + 1)
        if body_children[i].tag == f"{W}p" and el_text(body_children[i])
    )
    set_para_text(body_children[kp_intro_idx], kp_intro)
    set_para_text(body_children[kp_outro_idx], kp_outro)
    sp_kp_outro = body_children[kp_outro_idx].find(f"{W}pPr/{W}spacing")
    if sp_kp_outro is not None:
        sp_kp_outro.set(f"{W}after", "120")

    kp_extra_blanks = []
    # Keep at most 1 blank spacer between KATA PENGANTAR heading and intro paragraph
    kp_head_blanks = [
        body_children[i]
        for i in range(idx_kp + 1, kp_intro_idx)
        if body_children[i].tag == f"{W}p" and not el_text(body_children[i]) and body_children[i].find(f".//{W}drawing") is None
    ]
    if len(kp_head_blanks) > 1:
        kp_extra_blanks.extend(kp_head_blanks[1:])
    # Remove extra blank spacer between closing paragraph and Balikpapan date line (replaced by after="120")
    kp_date_idx = next(
        (i for i in range(kp_outro_idx + 1, kp_end + 1) if "Balikpapan" in el_text(body_children[i])),
        kp_end,
    )
    for i in range(kp_outro_idx + 1, kp_date_idx):
        if body_children[i].tag == f"{W}p" and not el_text(body_children[i]) and body_children[i].find(f".//{W}drawing") is None:
            kp_extra_blanks.append(body_children[i])

    kp_list_tpl = copy.deepcopy(body_children[kp_list_indices[0]])
    kp_new_list_els = []
    for li, item_txt in enumerate(kp_items):
        ep = copy.deepcopy(kp_list_tpl)
        sp_ep = ep.find(f"{W}pPr/{W}spacing")
        if sp_ep is not None:
            sp_ep.set(f"{W}after", "100" if li == len(kp_items) - 1 else "0")
        ind_ep = ep.find(f"{W}pPr/{W}ind")
        if ind_ep is not None:
            ind_ep.set(f"{W}left", "1211")
            ind_ep.set(f"{W}hanging", "360")
        set_para_text(ep, item_txt)
        kp_new_list_els.append(ep)

    seen_kp_penulis = False
    for idx_k in range(kp_outro_idx, kp_end + 1):
        el_k = body_children[idx_k]
        _replace_balikpapan_date(el_k, kp_date)
        t_k = el_text(el_k)
        _strip_front_matter_drawings(el_k)
        if sig_rid and t_k.startswith("Balikpapan,"):
            _append_signature_anchor(
                el_k, sig_rid, 14, "signature_kata_pengantar.png",
                round(1480000 * sig_aspect), 1480000, pos_h=3580000, pos_v=225000,
            )
        if t_k.startswith("Penulis"):
            seen_kp_penulis = True
        elif seen_kp_penulis and not t_k and idx_k < kp_end:
            sp_k_gap = el_k.find(f"{W}pPr/{W}spacing")
            if sp_k_gap is not None:
                sp_k_gap.set(f"{W}line", "410")
        pPr_k = el_k.find(f"{W}pPr")
        if pPr_k is None:
            pPr_k = ET.Element(f"{W}pPr")
            el_k.insert(0, pPr_k)
        if idx_k < kp_end:
            if pPr_k.find(f"{W}keepNext") is None:
                ET.SubElement(pPr_k, f"{W}keepNext")
        if pPr_k.find(f"{W}keepLines") is None:
            ET.SubElement(pPr_k, f"{W}keepLines")
    sp_kp_name = body_children[kp_end].find(f"{W}pPr/{W}spacing")
    if sp_kp_name is not None:
        sp_kp_name.set(f"{W}before", "300")

    # ABSTRAK & ABSTRACT
    abs_id_end = find_next_sect_idx(body_children, idx_abs_id)
    abs_id_lines = (ms_dir / "ABSTRAK.md").read_text(encoding="utf-8").splitlines()
    abs_id_body = next(l.strip() for l in abs_id_lines[5:] if l.strip() and not l.startswith("**Kata") and not l.startswith("#") and not l.startswith("|") and not l.startswith("**RANCANG") and not l.startswith("Nama") and not l.startswith("NIM") and not l.startswith("Pembimbing"))
    abs_id_kw = next(l.strip() for l in abs_id_lines if l.strip().startswith("**Kata"))
    abs_id_body_idx = next(i for i in range(idx_abs_id + 1, abs_id_end + 1) if body_children[i].tag == f"{W}p" and el_text(body_children[i]) and not el_text(body_children[i]).startswith("Kata kunci"))
    abs_id_kw_idx = next(i for i in range(idx_abs_id + 1, abs_id_end + 1) if body_children[i].tag == f"{W}p" and el_text(body_children[i]).startswith("Kata kunci"))
    set_para_text(body_children[abs_id_body_idx], abs_id_body)
    set_para_text(body_children[abs_id_kw_idx], abs_id_kw)
    for abs_el, set_first in (
        (body_children[abs_id_body_idx], True),
        (body_children[abs_id_kw_idx], False),
    ):
        pPr_ab = abs_el.find(f"{W}pPr")
        if pPr_ab is None:
            pPr_ab = ET.Element(f"{W}pPr")
            abs_el.insert(0, pPr_ab)
        ind_ab = pPr_ab.find(f"{W}ind")
        if ind_ab is None:
            ind_ab = ET.SubElement(pPr_ab, f"{W}ind")
        if f"{W}hanging" in ind_ab.attrib:
            del ind_ab.attrib[f"{W}hanging"]
        ind_ab.set(f"{W}right", "730")
        if set_first:
            ind_ab.set(f"{W}firstLine", "630")

    abs_en_end = find_next_sect_idx(body_children, idx_abs_en)
    abs_en_lines = (ms_dir / "ABSTRACT.md").read_text(encoding="utf-8").splitlines()
    abs_en_body = next(l.strip() for l in abs_en_lines[5:] if l.strip() and not l.startswith("***Keywords") and not l.startswith("**Keywords") and not l.startswith("#") and not l.startswith("|") and not l.startswith("**DESIGN") and not l.startswith("Student") and not l.startswith("NIM") and not l.startswith("Supervisor") and not l.startswith("Primary") and not l.startswith("Secondary"))
    abs_en_kw = next(l.strip() for l in abs_en_lines if l.strip().startswith("***Keywords") or l.strip().startswith("**Keywords"))
    abs_en_body_idx = next(i for i in range(idx_abs_en + 1, abs_en_end + 1) if body_children[i].tag == f"{W}p" and el_text(body_children[i]) and not el_text(body_children[i]).startswith("Keywords"))
    abs_en_kw_idx = next(i for i in range(idx_abs_en + 1, abs_en_end + 1) if body_children[i].tag == f"{W}p" and el_text(body_children[i]).startswith("Keywords"))
    set_para_text(body_children[abs_en_body_idx], abs_en_body)
    set_para_text(body_children[abs_en_kw_idx], abs_en_kw)
    pPr_aen = body_children[abs_en_body_idx].find(f"{W}pPr")
    if pPr_aen is None:
        pPr_aen = ET.Element(f"{W}pPr")
        body_children[abs_en_body_idx].insert(0, pPr_aen)
    ind_aen = pPr_aen.find(f"{W}ind")
    if ind_aen is None:
        ind_aen = ET.SubElement(pPr_aen, f"{W}ind")
    if f"{W}hanging" in ind_aen.attrib:
        del ind_aen.attrib[f"{W}hanging"]
    ind_aen.set(f"{W}firstLine", "630")
    for idx_a in range(kp_end + 1, idx_toc):
        for t_el in body_children[idx_a].findall(f".//{W}t"):
            if t_el.text and "Ph.D" in t_el.text:
                t_el.text = re.sub(r"Ph\.D(?!\.)", "Ph.D.", t_el.text)

    # 3. Rebuild DAFTAR NOTASI as one unified Table2 with tblHeader (rebalanced 16%/69%/15% across 7860 dxa)
    notasi_blocks = parse_md_blocks(ms_dir / "DAFTAR_NOTASI.md")
    notasi_hdr, _notasi_aligns, notasi_rows = next(b[1] for b in notasi_blocks if b[0] == "table")
    new_notasi_tbl = copy.deepcopy(tpl["notasi_tbl"])
    notasi_cols = (1240, 5440, 1180)
    n_tblPr = new_notasi_tbl.find(f"{W}tblPr")
    if n_tblPr is not None:
        if n_tblPr.find(f"{W}tblW") is not None:
            n_tblPr.find(f"{W}tblW").set(f"{W}w", str(sum(notasi_cols)))
        if n_tblPr.find(f"{W}tblInd") is not None:
            n_tblPr.find(f"{W}tblInd").set(f"{W}w", "2058")
        # Override Table2 default vertical cell padding at tblPr level so LibreOffice compacts cleanly onto 3 pages
        tcm = n_tblPr.find(f"{W}tblCellMar")
        if tcm is None:
            tcm = ET.SubElement(n_tblPr, f"{W}tblCellMar")
        for side, mval in (("top", "10"), ("bottom", "10"), ("left", "55"), ("right", "55")):
            sm = tcm.find(f"{W}{side}")
            if sm is None:
                sm = ET.SubElement(tcm, f"{W}{side}")
            sm.set(f"{W}w", mval)
            sm.set(f"{W}type", "dxa")
    n_grid = new_notasi_tbl.find(f"{W}tblGrid")
    if n_grid is not None:
        for ch in list(n_grid):
            n_grid.remove(ch)
        for cw in notasi_cols:
            ET.SubElement(n_grid, f"{W}gridCol").set(f"{W}w", str(cw))
    n_rows_old = new_notasi_tbl.findall(f"{W}tr")
    n_hdr_tpl = copy.deepcopy(n_rows_old[0])
    n_body_tpl = copy.deepcopy(n_rows_old[1])
    for r in n_rows_old:
        new_notasi_tbl.remove(r)

    def make_notasi_row(tpl_r, cells, is_hdr=False, is_last=False):
        tr = copy.deepcopy(tpl_r)
        trPr = tr.find(f"{W}trPr")
        if trPr is None:
            trPr = ET.Element(f"{W}trPr")
            tr.insert(0, trPr)
        if is_hdr and trPr.find(f"{W}tblHeader") is None:
            ET.SubElement(trPr, f"{W}tblHeader")
        elif not is_hdr and trPr.find(f"{W}tblHeader") is not None:
            trPr.remove(trPr.find(f"{W}tblHeader"))
        trH = trPr.find(f"{W}trHeight")
        if trH is not None:
            trH.set(f"{W}val", "260" if is_hdr else "0")
        for ci, tc in enumerate(tr.findall(f"{W}tc")):
            tcPr = tc.find(f"{W}tcPr")
            if tcPr is not None and ci < len(notasi_cols):
                tcW = tcPr.find(f"{W}tcW")
                if tcW is None:
                    tcW = ET.SubElement(tcPr, f"{W}tcW")
                tcW.set(f"{W}w", str(notasi_cols[ci]))
                tcW.set(f"{W}type", "dxa")
                tcMar = tcPr.find(f"{W}tcMar")
                if tcMar is None:
                    tcMar = ET.SubElement(tcPr, f"{W}tcMar")
                for side, mval in (("top", "10"), ("bottom", "10"), ("left", "55"), ("right", "55")):
                    sm = tcMar.find(f"{W}{side}")
                    if sm is None:
                        sm = ET.SubElement(tcMar, f"{W}{side}")
                    sm.set(f"{W}w", mval)
                    sm.set(f"{W}type", "dxa")
            if is_last and tcPr is not None:
                borders = tcPr.find(f"{W}tcBorders")
                if borders is None:
                    borders = ET.SubElement(tcPr, f"{W}tcBorders")
                for old_b in list(borders.findall(f"{W}bottom")):
                    borders.remove(old_b)
                b = ET.SubElement(borders, f"{W}bottom")
                b.set(f"{W}val", "single")
                b.set(f"{W}sz", "6")
                b.set(f"{W}space", "0")
                b.set(f"{W}color", "000000")
            p = tc.find(f"{W}p")
            sp_n = p.find(f"{W}pPr/{W}spacing")
            if sp_n is not None:
                sp_n.set(f"{W}line", "205")
                sp_n.set(f"{W}before", "0")
                sp_n.set(f"{W}after", "0")
            set_para_text(p, cells[ci], base_bold=is_hdr, sz=20 if is_hdr else 19, table_math=True)
        return tr

    new_notasi_tbl.append(make_notasi_row(n_hdr_tpl, notasi_hdr, is_hdr=True))
    for ri, row in enumerate(notasi_rows):
        new_notasi_tbl.append(make_notasi_row(n_body_tpl, row, is_last=(ri == len(notasi_rows) - 1)))

    # 4. Numbering manager (dynamic, idempotent)
    num_mgr = NumberingManager(num_root)
    list_tpl_num_id = tpl["list_num"].find(f"{W}pPr/{W}numPr/{W}numId").attrib.get(f"{W}val")
    h2_tpl_num_id = tpl["h2"].find(f"{W}pPr/{W}numPr/{W}numId").attrib.get(f"{W}val")
    h3_tpl_num_id = tpl["h3"].find(f"{W}pPr/{W}numPr/{W}numId").attrib.get(f"{W}val")

    bul_hit = num_mgr.find_num_by_lvl_text("•", ilvl="0", fmt="bullet")
    bullet_num_id = bul_hit[0] if bul_hit else num_mgr.clone_num_with_prefix(list_tpl_num_id, "•", bullet=True)

    h2_num_cache = {}
    h3_num_cache = {}

    def get_h2_num(chap_num):
        if chap_num not in h2_num_cache:
            pat = f"{chap_num}.%2." if chap_num == 2 and num_mgr.find_num_by_lvl_text("2.%2.", ilvl="1") else f"{chap_num}.%1."
            h2_num_cache[chap_num] = num_mgr.ensure_heading_num(pat, h2_tpl_num_id)
        return h2_num_cache[chap_num]

    def get_h3_num(sec_pfx):
        if sec_pfx not in h3_num_cache:
            h3_num_cache[sec_pfx] = num_mgr.ensure_heading_num(f"{sec_pfx}.%1.", h3_tpl_num_id)
        return h3_num_cache[sec_pfx]

    # 5. Build Body Chapters (BAB 1..N), DAFTAR PUSTAKA, LAMPIRAN
    new_body_elements = []
    toc_headings = []
    fig_list_entries = []
    tbl_list_entries = []
    bookmark_id = 100
    doc_pr_id = 50
    image_rel_cache = {}
    used_media_targets = set()

    # Retain only active front-matter media referenced after stripping signature drawings
    rel_id_to_target = {r.attrib["Id"]: r.attrib.get("Target", "") for r in rels_root}
    for idx in range(0, idx_bab1):
        for blip in body_children[idx].findall(f".//{A}blip"):
            rid = blip.attrib.get(f"{R}embed")
            if rid in rel_id_to_target:
                used_media_targets.add(rel_id_to_target[rid])

    def add_bookmark(p_el, bname):
        nonlocal bookmark_id
        bookmark_id += 1
        bs = ET.Element(f"{W}bookmarkStart")
        bs.set(f"{W}id", str(bookmark_id))
        bs.set(f"{W}name", bname)
        be = ET.Element(f"{W}bookmarkEnd")
        be.set(f"{W}id", str(bookmark_id))
        pPr = p_el.find(f"{W}pPr")
        ins = list(p_el).index(pPr) + 1 if pPr is not None else 0
        p_el.insert(ins, bs)
        p_el.insert(ins + 1, be)

    def get_image_rel(img_rel_path):
        resolved = (ms_dir / img_rel_path).resolve()
        key = str(resolved)
        if key in image_rel_cache:
            return resolved, image_rel_cache[key]
        media_name = f"media/{resolved.name}"
        entries[f"word/{media_name}"] = resolved.read_bytes()
        used_media_targets.add(media_name)
        existing_rid = next(
            (r.attrib["Id"] for r in rels_root if r.attrib.get("Target") == media_name),
            None,
        )
        rid = existing_rid or add_rel(
            "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image",
            media_name,
        )
        image_rel_cache[key] = rid
        return resolved, rid

    arabic_started = False

    def emit_blocks(blocks, chap_num=None, section_prefix=None):
        nonlocal arabic_started, doc_pr_id
        skip_next = False
        for bi, (btype, val) in enumerate(blocks):
            if skip_next:
                skip_next = False
                continue
            if btype == "h1":
                p = copy.deepcopy(tpl["h1"])
                pPr_h1 = p.find(f"{W}pPr")
                if pPr_h1 is None:
                    pPr_h1 = ET.Element(f"{W}pPr")
                    p.insert(0, pPr_h1)
                if (chap_num and chap_num > 1) or chap_num is None:
                    if pPr_h1.find(f"{W}pageBreakBefore") is None:
                        ET.SubElement(pPr_h1, f"{W}pageBreakBefore")
                m_bab = re.match(r"^(BAB\s+\d+)\s+(.+)$", val.strip(), re.IGNORECASE)
                if m_bab:
                    sp_h1 = pPr_h1.find(f"{W}spacing")
                    if sp_h1 is not None:
                        sp_h1.set(f"{W}line", "276")
                    clear_para_content(p)
                    append_inline_markdown(p, m_bab.group(1), base_bold=True, sz=28)
                    r_br = make_run("", bold=True, sz=28)
                    for t_el in list(r_br.findall(f"{W}t")):
                        r_br.remove(t_el)
                    r_br.append(ET.Element(f"{W}br"))
                    p.append(r_br)
                    append_inline_markdown(p, m_bab.group(2), base_bold=True, sz=28)
                else:
                    set_para_text(p, val, base_bold=True, sz=28)
                bname = f"_sec_{re.sub(r'[^a-zA-Z0-9]+', '_', val).strip('_')}"
                add_bookmark(p, bname)
                new_body_elements.append(p)
                new_body_elements.append(copy.deepcopy(tpl["h1_spacer"]))
                toc_headings.append((1, val, bname))
            elif btype == "h2":
                if chap_num is not None:
                    p = copy.deepcopy(tpl["h2"])
                    nid, ilvl = get_h2_num(chap_num)
                    np = p.find(f"{W}pPr/{W}numPr")
                    np.find(f"{W}numId").set(f"{W}val", nid)
                    np.find(f"{W}ilvl").set(f"{W}val", ilvl)
                    set_para_text(p, clean_heading_title(val), base_bold=True, sz=24)
                    bname = f"_sec_{re.sub(r'[^a-zA-Z0-9]+', '_', val).strip('_')}"
                    add_bookmark(p, bname)
                    new_body_elements.append(p)
                    toc_headings.append((2, val, bname))
                else:
                    p = copy.deepcopy(tpl["body_p"])
                    pPr = p.find(f"{W}pPr")
                    pPr.find(f"{W}ind").set(f"{W}firstLine", "0")
                    jc = pPr.find(f"{W}jc")
                    if jc is None:
                        jc = ET.SubElement(pPr, f"{W}jc")
                    jc.set(f"{W}val", "left")
                    sp = pPr.find(f"{W}spacing")
                    sp.set(f"{W}before", "160")
                    sp.set(f"{W}after", "40")
                    sp.set(f"{W}line", "240")
                    if pPr.find(f"{W}keepNext") is None:
                        ET.SubElement(pPr, f"{W}keepNext")
                    set_para_text(p, val, base_bold=True, sz=24)
                    bname = f"_sec_{re.sub(r'[^a-zA-Z0-9]+', '_', val).strip('_')}"
                    add_bookmark(p, bname)
                    new_body_elements.append(p)
                    toc_headings.append((2, val, bname))
            elif btype == "h3":
                p = copy.deepcopy(tpl["h3"])
                nid, ilvl = get_h3_num(section_prefix)
                np = p.find(f"{W}pPr/{W}numPr")
                np.find(f"{W}numId").set(f"{W}val", nid)
                np.find(f"{W}ilvl").set(f"{W}val", ilvl)
                set_para_text(p, clean_heading_title(val), base_bold=True, sz=24)
                bname = f"_sec_{re.sub(r'[^a-zA-Z0-9]+', '_', val).strip('_')}"
                add_bookmark(p, bname)
                new_body_elements.append(p)
                toc_headings.append((3, val, bname))
            elif btype == "para":
                val = strip_citation_locators(val)
                p = copy.deepcopy(tpl["body_p"])
                pPr = p.find(f"{W}pPr")
                if pPr is not None:
                    wc = pPr.find(f"{W}widowControl")
                    if wc is None:
                        wc = ET.SubElement(pPr, f"{W}widowControl")
                    wc.set(f"{W}val", "1")
                    prev_bt_para = blocks[bi - 1][0] if bi > 0 else None
                    if prev_bt_para == "display_eq":
                        ind_eq = pPr.find(f"{W}ind")
                        if ind_eq is not None:
                            ind_eq.set(f"{W}firstLine", "0")
                    next_bt = blocks[bi + 1][0] if bi + 1 < len(blocks) else None
                    if (chap_num is None and next_bt == "code") or (
                        val.strip().endswith(":") and next_bt == "code"
                    ) or (
                        val.strip().endswith(":") and next_bt == "display_eq" and len(val) <= 180
                    ) or (
                        val.strip().endswith(":") and next_bt == "list" and len(val) <= 200
                    ):
                        if pPr.find(f"{W}keepNext") is None:
                            ET.SubElement(pPr, f"{W}keepNext")
                    elif next_bt == "image":
                        # Only pair a paragraph with its following image inside dedicated sequential
                        # single-figure galleries (preceded by a figure caption, tall figure >= 4.4 in,
                        # short dedicated paragraph <= 780 chars that does not discuss the preceding
                        # figure or any table) so general academic prose flows naturally without voids.
                        nxt_img_path = (ms_dir / blocks[bi + 1][1][1]).resolve()
                        prev_bt = blocks[bi - 1][0] if bi > 0 else None
                        prev_fig_num = blocks[bi - 1][1][0].rstrip(".") if prev_bt == "fig_cap" else None
                        starts_gallery = (
                            bi + 4 < len(blocks)
                            and blocks[bi + 2][0] == "fig_cap"
                            and blocks[bi + 3][0] == "para"
                            and blocks[bi + 4][0] == "image"
                        )
                        refs_prev = bool(
                            (prev_fig_num and prev_fig_num in val)
                            or re.search(r"\bTabel\s+\d+\.\d+", val)
                        )
                        if (prev_bt == "fig_cap" or starts_gallery) and not refs_prev and len(val) <= 780 and nxt_img_path.is_file():
                            _, nxt_cy = _calc_image_emu(nxt_img_path)
                            img_h_in = nxt_cy / 914400.0
                            est_lines = max(1, int((len(val) + 83) // 84))
                            est_para_in = est_lines * 0.25
                            if img_h_in >= 4.40 and (est_para_in + img_h_in <= 8.95):
                                if pPr.find(f"{W}keepNext") is None:
                                    ET.SubElement(pPr, f"{W}keepNext")
                                if pPr.find(f"{W}keepLines") is None:
                                    ET.SubElement(pPr, f"{W}keepLines")
                m_url = re.search(r"(https?://[^\s<>]+?)([.,;:)]*)$", val.strip())
                if m_url:
                    clear_para_content(p)
                    before = val.strip()[:m_url.start()]
                    url = m_url.group(1)
                    trail = m_url.group(2)
                    if before:
                        append_inline_markdown(p, before, sz=24)
                    else:
                        ind = p.find(f"{W}pPr/{W}ind")
                        if ind is not None:
                            ind.set(f"{W}firstLine", "0")
                        jc = p.find(f"{W}pPr/{W}jc")
                        if jc is not None:
                            jc.set(f"{W}val", "left")
                    rid = add_rel(
                        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
                        url,
                        target_mode="External",
                    )
                    hl = ET.Element(f"{W}hyperlink")
                    hl.set(f"{R}id", rid)
                    hl.append(make_run(url, sz=24))
                    p.append(hl)
                    if trail:
                        p.append(make_run(trail, sz=24))
                else:
                    set_para_text(p, val, sz=24)
                new_body_elements.append(p)
            elif btype == "list":
                ordered, items = val
                nid = num_mgr.fresh_list_num(list_tpl_num_id) if ordered else bullet_num_id
                for item_txt, sub_paras in items:
                    item_txt = strip_citation_locators(item_txt)
                    p = copy.deepcopy(tpl["list_num"])
                    p.find(f"{W}pPr/{W}numPr/{W}numId").set(f"{W}val", nid)
                    if sub_paras:
                        pPr_l = p.find(f"{W}pPr")
                        if pPr_l is not None and pPr_l.find(f"{W}keepNext") is None:
                            ET.SubElement(pPr_l, f"{W}keepNext")
                    set_para_text(p, item_txt, sz=24)
                    new_body_elements.append(p)
                    for sp_txt in sub_paras:
                        sp_txt = strip_citation_locators(sp_txt)
                        sp_p = copy.deepcopy(tpl["body_p"])
                        ind = sp_p.find(f"{W}pPr/{W}ind")
                        if ind is not None:
                            ind.set(f"{W}left", "2700")
                            ind.set(f"{W}firstLine", "0")
                        set_para_text(sp_p, sp_txt, sz=24)
                        new_body_elements.append(sp_p)
            elif btype == "display_eq":
                m_tag = re.search(r"\\tag\{([^}]+)\}", val)
                eq_clean = re.sub(r"\\tag\{[^}]*\}", "", val).strip()
                vis_len = len(_visible_table_text(eq_clean))
                if vis_len > 60 and "\\quad" in eq_clean:
                    # Borderless 2-col table (7060 + 800 = 7860 dxa aligned with body margins)
                    # splits multi-clause display equations cleanly across 2 lines with vertically centered tag
                    parts = [pt.strip() for pt in eq_clean.split("\\quad") if pt.strip()]
                    eq_tbl = copy.deepcopy(tpl["tbl"])
                    et_pr = eq_tbl.find(f"{W}tblPr")
                    if et_pr.find(f"{W}tblW") is not None:
                        et_pr.find(f"{W}tblW").set(f"{W}w", "7860")
                    if et_pr.find(f"{W}tblInd") is not None:
                        et_pr.find(f"{W}tblInd").set(f"{W}w", "2058")
                    et_bdr = et_pr.find(f"{W}tblBorders")
                    if et_bdr is None:
                        et_bdr = ET.SubElement(et_pr, f"{W}tblBorders")
                    for ch in list(et_bdr):
                        et_bdr.remove(ch)
                    for bn in ("top", "left", "bottom", "right", "insideH", "insideV"):
                        ET.SubElement(et_bdr, f"{W}{bn}").set(f"{W}val", "none")
                    et_grid = eq_tbl.find(f"{W}tblGrid")
                    for ch in list(et_grid):
                        et_grid.remove(ch)
                    for cw in (7060, 800):
                        ET.SubElement(et_grid, f"{W}gridCol").set(f"{W}w", str(cw))
                    old_trs = eq_tbl.findall(f"{W}tr")
                    tr_eq = copy.deepcopy(old_trs[1])
                    for r in old_trs:
                        eq_tbl.remove(r)
                    trPr = tr_eq.find(f"{W}trPr")
                    if trPr is not None:
                        if trPr.find(f"{W}tblHeader") is not None:
                            trPr.remove(trPr.find(f"{W}tblHeader"))
                        if trPr.find(f"{W}trHeight") is not None:
                            trPr.find(f"{W}trHeight").set(f"{W}val", "0")
                    tcs = tr_eq.findall(f"{W}tc")
                    tc_tpl_eq = copy.deepcopy(tcs[0])
                    for tc in tcs:
                        tr_eq.remove(tc)
                    for ci, cw in enumerate((7060, 800)):
                        tc = copy.deepcopy(tc_tpl_eq)
                        tcPr = tc.find(f"{W}tcPr")
                        tcPr.find(f"{W}tcW").set(f"{W}w", str(cw))
                        bdrs = tcPr.find(f"{W}tcBorders")
                        if bdrs is None:
                            bdrs = ET.SubElement(tcPr, f"{W}tcBorders")
                        for ch in list(bdrs):
                            bdrs.remove(ch)
                        for bn in ("top", "left", "bottom", "right"):
                            ET.SubElement(bdrs, f"{W}{bn}").set(f"{W}val", "none")
                        va = tcPr.find(f"{W}vAlign")
                        if va is None:
                            va = ET.SubElement(tcPr, f"{W}vAlign")
                        va.set(f"{W}val", "center")
                        tcMar = tcPr.find(f"{W}tcMar")
                        if tcMar is None:
                            tcMar = ET.SubElement(tcPr, f"{W}tcMar")
                        for side, mval in (("top", "40"), ("bottom", "40"), ("left", "0"), ("right", "0")):
                            sm = tcMar.find(f"{W}{side}")
                            if sm is None:
                                sm = ET.SubElement(tcMar, f"{W}{side}")
                            sm.set(f"{W}w", mval)
                            sm.set(f"{W}type", "dxa")
                        p_tpl_c = copy.deepcopy(tc.find(f"{W}p"))
                        for ch in list(tc):
                            if ch is not tcPr:
                                tc.remove(ch)
                        if ci == 0:
                            for seg in parts:
                                pc = copy.deepcopy(p_tpl_c)
                                clear_para_content(pc)
                                pPr_c = pc.find(f"{W}pPr")
                                if pPr_c is not None:
                                    if pPr_c.find(f"{W}ind") is not None:
                                        pPr_c.remove(pPr_c.find(f"{W}ind"))
                                    jc = pPr_c.find(f"{W}jc")
                                    if jc is None:
                                        jc = ET.SubElement(pPr_c, f"{W}jc")
                                    jc.set(f"{W}val", "center")
                                    sp = pPr_c.find(f"{W}spacing")
                                    if sp is not None:
                                        sp.set(f"{W}line", "280")
                                        sp.set(f"{W}before", "20")
                                        sp.set(f"{W}after", "20")
                                pc.append(latex_to_omath(seg))
                                tc.append(pc)
                        else:
                            pc = copy.deepcopy(p_tpl_c)
                            clear_para_content(pc)
                            pPr_c = pc.find(f"{W}pPr")
                            if pPr_c is not None:
                                if pPr_c.find(f"{W}ind") is not None:
                                    pPr_c.remove(pPr_c.find(f"{W}ind"))
                                jc = pPr_c.find(f"{W}jc")
                                if jc is None:
                                    jc = ET.SubElement(pPr_c, f"{W}jc")
                                jc.set(f"{W}val", "right")
                                sp = pPr_c.find(f"{W}spacing")
                                if sp is not None:
                                    sp.set(f"{W}line", "240")
                                    sp.set(f"{W}before", "0")
                                    sp.set(f"{W}after", "0")
                            if m_tag:
                                pc.append(make_run(f"({m_tag.group(1)})", sz=24))
                            tc.append(pc)
                        tr_eq.append(tc)
                    eq_tbl.append(tr_eq)
                    new_body_elements.append(eq_tbl)
                else:
                    p = copy.deepcopy(tpl["eq"])
                    clear_para_content(p)
                    r_tab1 = ET.Element(f"{W}r")
                    ET.SubElement(r_tab1, f"{W}tab")
                    p.append(r_tab1)
                    p.append(latex_to_omath(eq_clean))
                    if m_tag:
                        r_tab2 = ET.Element(f"{W}r")
                        ET.SubElement(r_tab2, f"{W}tab")
                        p.append(r_tab2)
                        p.append(make_run(f"({m_tag.group(1)})", sz=24))
                    new_body_elements.append(p)
            elif btype == "image":
                doc_pr_id += 1
                img_path, rid = get_image_rel(val[1])
                new_body_elements.append(build_image_para(tpl["img_p"], img_path, rid, doc_pr_id))
            elif btype == "fig_cap":
                label, title = val
                title = strip_citation_locators(title)
                cap_title_doc = title
                if bi + 1 < len(blocks) and blocks[bi + 1][0] == "para":
                    nxt_s = blocks[bi + 1][1].strip()
                    m_src = re.match(r"^[*_]\(Sumber:\s*([^)]+)\)[*_]$", nxt_s)
                    if m_src:
                        src_inner = strip_citation_locators(f"({m_src.group(1)})")[1:-1]
                        src_inner = re.sub(r",?\s*telah diolah\b", "", src_inner, flags=re.IGNORECASE).strip()
                        cap_title_doc = f"{title} ({src_inner})"
                        skip_next = True
                cap_p = build_caption_para(tpl["cap"], label, cap_title_doc)
                sp_cap = cap_p.find(f"{W}pPr/{W}spacing")
                if sp_cap is not None:
                    sp_cap.set(f"{W}after", "120")
                bname = f"_fig_{re.sub(r'[^0-9]+', '_', label).strip('_')}"
                if new_body_elements and new_body_elements[-1].find(f".//{W}drawing") is not None:
                    add_bookmark(new_body_elements[-1], bname)
                else:
                    add_bookmark(cap_p, bname)
                new_body_elements.append(cap_p)
                fig_list_entries.append((label, title, bname))
            elif btype == "tbl_cap":
                label, title = val
                title = strip_citation_locators(title)
                if bi + 1 < len(blocks) and blocks[bi + 1][0] == "para":
                    nxt_s = blocks[bi + 1][1].strip()
                    if re.match(r"^[*_]\(Sumber:\s*[^)]+\)[*_]$", nxt_s):
                        skip_next = True
                cap_p = build_caption_para(tpl["cap"], label, title, keep_next=True)
                bname = f"_tbl_{re.sub(r'[^0-9]+', '_', label).strip('_')}"
                add_bookmark(cap_p, bname)
                new_body_elements.append(cap_p)
                tbl_list_entries.append((label, title, bname))
            elif btype == "table":
                hdr, aligns, rows = val
                hdr = [strip_citation_locators(c) for c in hdr]
                rows = [[strip_citation_locators(c) for c in row] for row in rows]
                max_single_math = max(
                    (
                        len(_visible_table_text(m))
                        for row in rows
                        for cell in row
                        for m in re.findall(r"\$([^$\n]+?)\$", cell)
                    ),
                    default=0,
                )
                max_single_omath = max(
                    (
                        len(_visible_table_text(m))
                        for row in rows
                        for cell in row
                        for m in re.findall(r"\$([^$\n]+?)\$", cell)
                        if not _is_linear_table_math(m)
                    ),
                    default=0,
                )
                max_cell_len = max(
                    (len(_visible_table_text(cell)) for row in rows for cell in row),
                    default=0,
                )
                is_land = len(hdr) >= 10 or (max_single_omath >= 42 and len(hdr) >= 4)
                if is_land:
                    fsz = 17
                elif len(hdr) >= 8 or (max_single_math >= 42 and len(hdr) >= 5):
                    fsz = 16
                elif len(hdr) == 7 or (len(hdr) >= 5 and max_cell_len >= 200):
                    fsz = 17
                elif len(hdr) == 3 and len(rows) >= 10 and max_single_math >= 6:
                    fsz = 17
                else:
                    fsz = 20
                if is_land:
                    p_port = ET.Element(f"{W}p")
                    pPr_s = ET.SubElement(p_port, f"{W}pPr")
                    port_sp = copy.deepcopy(tpl["final_sectPr"])
                    pgn_p = port_sp.find(f"{W}pgNumType")
                    if not arabic_started:
                        arabic_started = True
                    elif pgn_p is not None:
                        port_sp.remove(pgn_p)
                    pPr_s.append(port_sp)
                    cap_el = new_body_elements.pop()
                    new_body_elements.append(p_port)
                    new_body_elements.append(cap_el)
                    new_body_elements.append(build_table(tpl["tbl"], hdr, rows, aligns, font_sz=fsz, landscape=True))
                    p_land = ET.Element(f"{W}p")
                    pPr_l = ET.SubElement(p_land, f"{W}pPr")
                    land_sp = copy.deepcopy(tpl["final_sectPr"])
                    pgn = land_sp.find(f"{W}pgNumType")
                    if pgn is not None:
                        land_sp.remove(pgn)
                    pgSz = land_sp.find(f"{W}pgSz")
                    pgSz.set(f"{W}w", "16840")
                    pgSz.set(f"{W}h", "11920")
                    pgSz.set(f"{W}orient", "landscape")
                    pPr_l.append(land_sp)
                    new_body_elements.append(p_land)
                else:
                    new_body_elements.append(build_table(tpl["tbl"], hdr, rows, aligns, font_sz=fsz))
                tbl_sp = copy.deepcopy(tpl["h1_spacer"])
                sp_el = tbl_sp.find(f"{W}pPr/{W}spacing")
                if sp_el is not None:
                    sp_el.set(f"{W}before", "0")
                    sp_el.set(f"{W}after", "0")
                    sp_el.set(f"{W}line", "200")
                new_body_elements.append(tbl_sp)
            elif btype == "code":
                new_body_elements.append(build_pseudocode_box(tpl["tbl"], val))

    # Dynamic chapter traversal from BAB_1.md .. BAB_N.md
    for chap_num, idx_name in iter_chapter_indices(ms_dir):
        idx_lines = (ms_dir / idx_name).read_text(encoding="utf-8").splitlines()
        intro_lines = []
        sub_links = []
        in_list = False
        for line in idx_lines:
            if line.strip() == "## Daftar Subbab":
                in_list = True
                continue
            if not in_list:
                intro_lines.append(line)
            else:
                m = re.match(r"^\s*-\s+\[[^\]]+\]\(([^)]+)\)", line)
                if m:
                    sub_links.append(m.group(1))
        emit_blocks(parse_md_lines(intro_lines), chap_num=chap_num)
        for rel_file in sub_links:
            m_sub = re.match(r"^(\d+\.\d+)(?:\.\d+)?_", rel_file)
            sec_pfx = m_sub.group(1) if m_sub else None
            emit_blocks(parse_md_blocks(ms_dir / rel_file), chap_num=chap_num, section_prefix=sec_pfx)

    # DAFTAR PUSTAKA
    dp_h1 = copy.deepcopy(tpl["h1"])
    pPr_dp = dp_h1.find(f"{W}pPr")
    if pPr_dp is None:
        pPr_dp = ET.Element(f"{W}pPr")
        dp_h1.insert(0, pPr_dp)
    if pPr_dp.find(f"{W}pageBreakBefore") is None:
        ET.SubElement(pPr_dp, f"{W}pageBreakBefore")
    set_para_text(dp_h1, "DAFTAR PUSTAKA", base_bold=True, sz=28)
    add_bookmark(dp_h1, "_sec_DAFTAR_PUSTAKA")
    new_body_elements.append(dp_h1)
    new_body_elements.append(copy.deepcopy(tpl["h1_spacer"]))
    toc_headings.append((1, "DAFTAR PUSTAKA", "_sec_DAFTAR_PUSTAKA"))

    for line in (ms_dir / "DAFTAR_PUSTAKA.md").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        p = copy.deepcopy(tpl["bib"])
        pPr_b = p.find(f"{W}pPr")
        if pPr_b is not None:
            if pPr_b.find(f"{W}keepLines") is None:
                ET.SubElement(pPr_b, f"{W}keepLines")
            wc = pPr_b.find(f"{W}widowControl")
            if wc is None:
                wc = ET.SubElement(pPr_b, f"{W}widowControl")
            wc.set(f"{W}val", "1")
        clear_para_content(p)
        m_url = re.search(r"(https?://[^\s]+?)(\.?)$", s)
        if m_url:
            before, url, trail = s[:m_url.start()], m_url.group(1), m_url.group(2)
            append_inline_markdown(p, before, sz=24)
            rid = add_rel(
                "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
                url,
                target_mode="External",
            )
            hl = ET.Element(f"{W}hyperlink")
            hl.set(f"{R}id", rid)
            # Soft breaks in URL display text prevent stretched justification rivers while keeping URI intact
            url_disp = re.sub(r"(://|[/-])", lambda m: m.group(1) + "\u200b", url)
            hl.append(make_run(url_disp, sz=24))
            p.append(hl)
            if trail:
                p.append(make_run("\u2060" + trail, sz=24))
        else:
            append_inline_markdown(p, s, sz=24)
        new_body_elements.append(p)

    # LAMPIRAN
    emit_blocks(parse_md_blocks(ms_dir / "LAMPIRAN.md"), chap_num=None)

    # 6. Populate DAFTAR ISI (Front Matter + Body + Back Matter incl. RIWAYAT PENULIS)
    sdt_el = next(body_children[i] for i in range(idx_toc, idx_lof) if body_children[i].tag == f"{W}sdt")
    sdt_content = sdt_el.find(f"{W}sdtContent")
    for ch in list(sdt_content):
        sdt_content.remove(ch)

    front_toc = [
        ("PERNYATAAN ORISINALITAS TUGAS AKHIR", "PERNYATAAN ORISINALITAS TUGAS AKHIR", "_toc_pernyataan_orisinalitas", idx_oris, "i"),
        ("PERNYATAAN PERSETUJUAN PUBLIKASI TUGAS AKHIR UNTUK KEPENTINGAN AKADEMIS", "PERNYATAAN PERSETUJUAN PUBLIKASI TUGAS AKHIR UNTUK KEPENTINGAN AKADEMIS", "_toc_pernyataan_publikasi", idx_publ, "ii"),
        ("LEMBAR PENGESAHAN", "LEMBAR PENGESAHAN", "_toc_lembar_pengesahan", idx_peng, "iii"),
        ("KATA PENGANTAR", "KATA PENGANTAR", "_toc_kata_pengantar", idx_kp, "iv"),
        ("ABSTRAK", "ABSTRAK", "_toc_abstrak", idx_abs_id, "vi"),
        ("ABSTRACT", "*ABSTRACT*", "_toc_abstract", idx_abs_en, "vii"),
        ("DAFTAR ISI", "DAFTAR ISI", "_toc_daftar_isi", idx_toc, "viii"),
        ("DAFTAR GAMBAR", "DAFTAR GAMBAR", "_toc_daftar_gambar", idx_lof, "xi"),
        ("DAFTAR TABEL", "DAFTAR TABEL", "_toc_daftar_tabel", idx_lot, "xiii"),
        ("DAFTAR NOTASI", "DAFTAR NOTASI", "_toc_daftar_notasi", idx_not, "xiv"),
    ]
    for title_key, title_disp, bname, h_idx, default_pg in front_toc:
        existing_bms = {b.attrib.get(f"{W}name") for b in body_children[h_idx].findall(f"{W}bookmarkStart")}
        if bname not in existing_bms:
            add_bookmark(body_children[h_idx], bname)
        pg = page_map.get("front", {}).get(title_key, default_pg)
        sdt_content.append(make_toc_entry(tpl["toc_p"], title_disp, pg, bname, indent_left=1980, bold=True, use_pageref=False))

    for lvl, title, bname in toc_headings:
        pg = page_map.get("headings", {}).get(title, "—")
        indent = 1980 if lvl == 1 else (2180 if lvl == 2 else 2430)
        sdt_content.append(make_toc_entry(tpl["toc_p"], title, pg, bname, indent_left=indent, bold=(lvl == 1)))

    # Append RIWAYAT PENULIS to DAFTAR ISI (rendered as Page 3 of Cover TA.pdf, merged at last_body_page + 1)
    if (ms_dir / "RIWAYAT_PENULIS.md").is_file():
        rp_pg = page_map.get("back", {}).get("RIWAYAT PENULIS", "—")
        sdt_content.append(
            make_toc_entry(tpl["toc_p"], "RIWAYAT PENULIS", rp_pg, None, indent_left=1980, bold=True, use_pageref=False)
        )

    # 7. Assemble final body cleanly (preserving section breaks)
    for el in body_children[idx_bab1:]:
        body.remove(el)

    # Replace KATA PENGANTAR numbered list items in-place & prune excess blank spacers for 1-page fit
    kp_insert_pos = list(body).index(body_children[kp_list_indices[0]])
    for i in kp_list_indices:
        body.remove(body_children[i])
    for ep in kp_new_list_els:
        body.insert(kp_insert_pos, ep)
        kp_insert_pos += 1
    for bl in kp_extra_blanks:
        if bl in list(body):
            body.remove(bl)

    # Rebuild DAFTAR GAMBAR between heading and its section-break paragraph
    lof_end_el = body_children[find_next_sect_idx(body_children, idx_lof)]
    lof_cur = list(body)
    lof_start_pos = lof_cur.index(body_children[idx_lof]) + 1
    lof_end_pos = lof_cur.index(lof_end_el)
    # Keep single blank spacer right after heading if present
    if lof_start_pos < lof_end_pos and not el_text(lof_cur[lof_start_pos]):
        lof_start_pos += 1
    for el in lof_cur[lof_start_pos:lof_end_pos]:
        body.remove(el)
    ins_pos = list(body).index(lof_end_el)
    for label, title, bname in fig_list_entries:
        p = copy.deepcopy(tpl["list_fig_p"])
        pPr_fg = p.find(f"{W}pPr")
        if pPr_fg is not None:
            ind = pPr_fg.find(f"{W}ind")
            if ind is not None:
                ind.set(f"{W}right", "1150")
            if pPr_fg.find(f"{W}keepLines") is None:
                ET.SubElement(pPr_fg, f"{W}keepLines")
            _normalize_index_ppr(pPr_fg, tab_pos="9900", bold=False, sz=24)
        clear_para_content(p)
        hl_fg = ET.Element(f"{W}hyperlink")
        hl_fg.set(f"{W}anchor", bname)
        hl_fg.append(make_run(label, bold=True, sz=24))
        append_inline_markdown(hl_fg, " " + title, sz=24)
        hl_fg.append(make_tab_run(sz=24))
        p.append(hl_fg)
        pg = page_map.get("figures", {}).get(label, "—")
        for r_pg in make_pageref_runs(bname, cached_text=pg, sz=24):
            p.append(r_pg)
        body.insert(ins_pos, p)
        ins_pos += 1

    # Rebuild DAFTAR TABEL between heading and its section-break paragraph
    lot_end_el = body_children[find_next_sect_idx(body_children, idx_lot)]
    lot_cur = list(body)
    lot_start_pos = lot_cur.index(body_children[idx_lot]) + 1
    lot_end_pos = lot_cur.index(lot_end_el)
    if lot_start_pos < lot_end_pos and not el_text(lot_cur[lot_start_pos]):
        lot_start_pos += 1
    for el in lot_cur[lot_start_pos:lot_end_pos]:
        body.remove(el)
    ins_pos = list(body).index(lot_end_el)
    for label, title, bname in tbl_list_entries:
        p = copy.deepcopy(tpl["list_fig_p"])
        pPr_tb = p.find(f"{W}pPr")
        if pPr_tb is not None:
            ind = pPr_tb.find(f"{W}ind")
            if ind is not None:
                ind.set(f"{W}right", "1150")
            if pPr_tb.find(f"{W}keepLines") is None:
                ET.SubElement(pPr_tb, f"{W}keepLines")
            _normalize_index_ppr(pPr_tb, tab_pos="9900", bold=False, sz=24)
        clear_para_content(p)
        hl_tb = ET.Element(f"{W}hyperlink")
        hl_tb.set(f"{W}anchor", bname)
        hl_tb.append(make_run(label, bold=True, sz=24))
        append_inline_markdown(hl_tb, " " + title, sz=24)
        hl_tb.append(make_tab_run(sz=24))
        p.append(hl_tb)
        pg = page_map.get("tables", {}).get(label, "—")
        for r_pg in make_pageref_runs(bname, cached_text=pg, sz=24):
            p.append(r_pg)
        body.insert(ins_pos, p)
        ins_pos += 1

    # Replace DAFTAR NOTASI table(s) cleanly
    not_end_el = body_children[find_next_sect_idx(body_children, idx_not)]
    not_cur = list(body)
    not_start_pos = not_cur.index(body_children[idx_not]) + 1
    not_end_pos = not_cur.index(not_end_el)
    if not_start_pos < not_end_pos and not el_text(not_cur[not_start_pos]):
        not_start_pos += 1
    for el in not_cur[not_start_pos:not_end_pos]:
        body.remove(el)
    body.insert(list(body).index(not_end_el), new_notasi_tbl)

    # Remove Proposal-only LEMBAR PERSETUJUAN if present in an older seed
    if idx_pers is not None:
        pers_end = find_next_sect_idx(body_children, idx_pers)
        for i in range(idx_pers, pers_end + 1):
            if body_children[i] in list(body):
                body.remove(body_children[i])

    # Append rebuilt body elements + final sectPr
    for el in new_body_elements:
        body.append(el)
    final_sp = copy.deepcopy(tpl["final_sectPr"])
    if arabic_started:
        pgn_f = final_sp.find(f"{W}pgNumType")
        if pgn_f is not None:
            final_sp.remove(pgn_f)
    body.append(final_sp)

    # Prune unused media, stale image rels, and orphaned external hyperlink rels
    active_hl_rids = {
        hl.attrib.get(f"{R}id")
        for hl in doc_root.findall(f".//{W}hyperlink")
        if hl.attrib.get(f"{R}id")
    }
    for rel in list(rels_root):
        rtype = rel.attrib.get("Type", "")
        if rtype.endswith("/image"):
            if rel.attrib.get("Target") not in used_media_targets:
                rels_root.remove(rel)
        elif rtype.endswith("/hyperlink"):
            if rel.attrib.get("Id") not in active_hl_rids:
                rels_root.remove(rel)
    for k in list(entries.keys()):
        if k.startswith("word/media/") and k[5:] not in used_media_targets:
            del entries[k]

    entries["word/document.xml"] = ET.tostring(doc_root, encoding="utf-8", xml_declaration=True)
    entries["word/numbering.xml"] = ET.tostring(num_root, encoding="utf-8", xml_declaration=True)
    ET.register_namespace("", REL_NS)
    entries["word/_rels/document.xml.rels"] = ET.tostring(rels_root, encoding="utf-8", xml_declaration=True)
    ET.register_namespace("", CT_NS)
    entries["[Content_Types].xml"] = ET.tostring(ct_root, encoding="utf-8", xml_declaration=True)

    out_docx.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_docx, "w", zipfile.ZIP_DEFLATED) as zout:
        for name, data in entries.items():
            zout.writestr(name, data)

    print(
        f"Wrote {out_docx} ({len(new_body_elements)} body elements, "
        f"{len(fig_list_entries)} figures, {len(tbl_list_entries)} tables)"
    )

    if validate:
        errs = validate_docx(out_docx)
        if errs:
            print("DOCX VALIDATION FAILED:", file=sys.stderr)
            for e in errs[:20]:
                print(f"  - {e}", file=sys.stderr)
            sys.exit(1)
        print("DOCX validation PASSED (0 XML, relationship, or raw-syntax errors).")


def main():
    ap = argparse.ArgumentParser(description="Build Final TA DOCX via semantic OOXML component-cloning.")
    ap.add_argument("--source", default=None, help="Seed DOCX path (defaults to latest tracked final-report DOCX)")
    ap.add_argument("--output", required=True, help="Output DOCX path")
    ap.add_argument("--manuscript-dir", default=str(DEFAULT_MS_DIR), help="Path to thesis/manuscript directory")
    ap.add_argument("--page-map", default=None, help="Optional JSON page map from extract_page_map.py")
    ap.add_argument("--signature", default=None, help="Optional transparent PNG signature image for front-matter signing blocks (omit for unsigned public builds)")
    ap.add_argument("--no-validate", action="store_true", help="Skip post-write XML/asset validation")
    args = ap.parse_args()

    src = Path(args.source) if args.source else discover_latest_seed_docx()
    build_docx(
        src,
        args.output,
        ms_dir=args.manuscript_dir,
        page_map_path=args.page_map,
        validate=not args.no_validate,
        signature_path=args.signature,
    )


if __name__ == "__main__":
    main()
