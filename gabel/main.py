#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Gabel, the static site generator for gabl.ink."""

# Copyright © 2024–2026 gabl.ink

import json
import re
import sys
from decimal import Decimal
from pathlib import Path
from typing import Literal, LiteralString

__author__ = "gabl.ink"
__version__ = "0"

SCRIPT: Path = Path(__file__).resolve(strict=True)
GABEL: Path = SCRIPT.parent.resolve(strict=True)
ROOT: Path = GABEL.parent.resolve(strict=True)
DICTS: Path = Path(GABEL, "dicts").resolve(strict=True)
INDEX: Path = Path(GABEL, "..", "i").resolve(strict=True)

type Format = Literal["H", "i", "L", "T", "t", "X"]
type HtmlFormat = Literal["H", "X"]


class Date:
    """Replacement for ``datetime.date`` and ``datetime.datetime``.

    Supports arbitrary positive or negative years. ``datetime`` only
    supports 1–9999.

    Works perfectly! If the input is already well-formed.
    """

    def __init__(
        self,
        y: int | None = None,
        m: int | None = None,
        d: int | None = None,
        h: int | None = None,
        n: int | None = None,
        s: int | None = None,
        f: int | None = None,
        z: int | None = None,
    ):
        if (m is not None) and (m < 1 or m > 12):
            raise ValueError("Invalid month")
        if (d is not None) and (d < 1 or d > 31):
            raise ValueError("Invalid day")
        if (h is not None) and (h < 0 or h > 23):
            raise ValueError("Invalid hour")
        if (n is not None) and (n < 0 or n > 59):
            raise ValueError("Invalid minute")
        if (s is not None) and (s < 0 or s > 60):
            raise ValueError("Invalid second")
        if (f is not None) and (f < 0 or f > 999):
            raise ValueError("Invalid fractional second")
        if (z is not None) and (z < -720 or z > 840):
            raise ValueError("Invalid time offset")

        self.y: int | None = y
        self.m: int | None = m
        self.d: int | None = d
        self.h: int | None = h
        self.n: int | None = n
        self.s: int | None = s
        self.f: int | None = f
        self.z: int | None = z

    @classmethod
    def make(
        cls,
        y: int | None = None,
        m: int | None = None,
        d: int | None = None,
        h: int | None = None,
        n: int | None = None,
        s: int | None = None,
        f: int | None = None,
        z: int | None = None,
    ) -> "Date":
        return cls(y, m, d, h, n, s, f, z)

    @staticmethod
    def get(dt: "dict | Date") -> "Date":
        if isinstance(dt, Date):
            return dt
        elif not isinstance(dt, dict) or not dt:
            raise ValueError("Invalid datetime object")

        return Date.make(dt)

        # dtdata: dict = {}

        # dstr: str
        # tstr: str

        # if "T" in dt:
        #    dstr=dt.split("T")[0]
        #    tstr=dt.split("T")[1]
        # elif ":" not in dt:
        #    dstr=dt
        # elif ":" in dt:
        #    tstr=dt

        # if dstr:
        #    if dstr.startswith("-"):
        #        dtdata["y"] = -int(dt.split("-")[1])
        #    elif len(dt.split("-")[0]) >= 4:
        #        dtdata["y"] = int(dt.split("-")[0])
        #    else:
        #        raise ValueError("missing year")
        #    if len(dt.split("-")[1]) == 2:
        #        dtdata["m"] = int(dt.split("-")[1])
        #    if dtdata["m"] and len(dt.split("-")[2]) == 2:
        #        dtdata["d"] = int(dt.split("-")[2])

        # if

        # if dstr:
        #    dtdata["y"] = int(dstr[:-6])
        #    dtdata["m"] = int(dstr[-5:-5+2])
        #    dtdata["d"] = int(dstr[-2:])

        # if tstr:

    def say(d: "Date", flang: "Lang | str | None" = None) -> str:
        """Returns word form of date in HTML format."""
        if flang is None:
            flang = lang
        else:
            flang = Lang.get(flang)

        r: list[str] = [f"<time datetime{attr(f'{d}')}>"]

        ad: bool

        if d.y is not None and d.y > 0 and d.y < 1000:
            ad = True
        else:
            ad = False

        if flang.l == "en":
            if d.m is not None:
                if flang.t == "US":
                    r.append(
                        f"{get_l(ddict['month']['months'][d.m - 1]['name'])}"
                        f"{f'\xa0{d.d},' if d.d is not None else ''}"
                        " "
                    )
                elif flang.t == "GB":
                    r.append(
                        f"{f'{d.d}\xa0' if d.d is not None else ''}"
                        f"{get_l(ddict['month']['months'][d.m - 1]['name'])}"
                        " "
                    )
            if ad:
                r.append("AD\xa0")
            r.append(f"{d.y}")
        elif flang.l == "fr":
            if d.m is not None:
                if d.d == 1:
                    r.append("1er\xa0")
                elif d.d is not None:
                    r.append(f"{d.d}\xa0")
                r.append(f"{get_l(ddict['month']['months'][d.m - 1]['name'])} ")
            r.append(f"{d.y}")
            if ad:
                r.append("\xa0ap.\xa0J.‑C.")
        elif flang.l == "es":
            if d.m is not None:
                r.append(
                    f"{f'{d.d}\xa0de\xa0' if d.d is not None else ''}"
                    f"{get_l(ddict['month']['months'][d.m - 1]['name'])}"
                    " de "
                )
            r.append(f"{d.y}")
            if ad:
                r.append("\xa0d.\xa0C.")
        elif flang.l in {"ja", "ko", "zh"}:
            r.append(f"{d.y}{get_l(ddict['string']['say_date_cjk_year'])}")
            # TODO: Korean will have extra space if no month/day
            if d.m is not None:
                r.append(
                    f"{d.m}{get_l(ddict['string']['say_date_cjk_month'])}"
                    f"{f'{d.d}{get_l(ddict["string"]["say_date_cjk_day"])}' if d.d is not None else ''}"
                )

        r.append("</time>")

        return "".join(r)

    def __str__(self) -> str:
        """Returns a string suitable for a ``datetime`` attribute
        in HTML."""

        if not isinstance(self.y, int) or not self.y:
            raise ValueError("Invalid datetime object")

        if self.y <= 0:
            return ""

        r: list[str] = [f"{self.y:04d}"]

        if self.m:
            r.append(f"-{self.m:02d}")

        if self.d:
            r.append(f"-{self.d:02d}")

        if self.h:
            r.append(f"T{self.h:02d}")

        if self.n:
            r.append(f":{self.n:02d}")

        if self.s:
            r.append(f":{self.s:02d}")

        if self.f:
            r.append(f".{self.f:03d}")

        if self.z and self.h and self.n and self.s:
            if self.z == 0:
                r.append("Z")
            else:
                z_symbol: LiteralString
                if self.z < 0:
                    z_symbol = "-"
                else:
                    z_symbol = "+"
                z_hours: str = f"{(abs(self.z) // 60):02d}"
                z_minutes: str = f"{((abs(self.z)) - (abs(int(z_hours)) * 60)):02d}"
                r.append(f"{z_symbol}{z_hours}{z_minutes}")

        return "".join(r)


class Lang:
    """Simpler (worse) replacement for ``langcodes.Language``.

    Supports all subtags except for extensions (``t`` and ``u``).

    Like ``Date``, works perfectly if the input is already well-formed.
    """

    def __init__(
        self,
        l: str,
        i: bool = True,
        s: str | None = None,
        t: str | None = None,
        v: list[str] | None = None,
        x: str | None = None,
    ):
        if not re.fullmatch(r"^[a-z]{2,3}$", l):
            raise ValueError("Invalid language subtag")
        if (s is not None) and not re.fullmatch(r"^[A-Z][a-z]{3}$", s):
            raise ValueError("Invalid script subtag")
        if (t is not None) and not re.fullmatch(r"^[A-Z]{2}$|^[0-9]{3}$", t):
            raise ValueError("Invalid territory subtag")

        # language
        self.l: str = l
        # implicit script used
        self.i: bool = i
        # script
        self.s: str | None = s
        # territory
        self.t: str | None = t
        # variant
        self.v: list[str] | None = v
        # private
        self.x: str | None = x

    @classmethod
    def make(
        cls,
        l: str,
        i: bool = True,
        s: str | None = None,
        t: str | None = None,
        v: list[str] | None = None,
        x: str | None = None,
    ) -> "Lang":
        if s:
            i = False
        else:
            s = ddict["lang"][l]["script"]
        return cls(l, i, s, t, v, x)

    @staticmethod
    def get(tag: "str | Lang") -> "Lang":
        if isinstance(tag, Lang):
            return tag
        elif not isinstance(tag, str) or not tag:
            raise ValueError("Invalid language code")

        langdata: dict = {}
        subtags: list[str] = tag.split("-")
        it: int = 0

        for subtag in subtags:
            if it == 0:
                if re.fullmatch(r"^[A-Za-z]{2,3}$", subtag):
                    langdata["l"] = subtag.lower()
                    it += 1
                else:
                    raise ValueError("Invalid language code")
            # TODO: do this kind of normalization everywhere
            else:
                if re.fullmatch(r"^[A-Za-z]{4}$", subtag):
                    if not langdata.get("t"):
                        langdata["s"] = subtag.capitalize()
                    else:
                        raise ValueError("Invalid language code")
                elif re.fullmatch(r"^[A-Za-z]{2}$|^[0-9]{3}$", subtag):
                    langdata["t"] = subtag.upper()
                elif re.fullmatch(r"^[A-Za-z]{5,8}$|^[0-9][A-Za-z0-9]{3}$", subtag):
                    if not langdata.get("v"):
                        langdata["v"] = [subtag.lower()]
                    else:
                        langdata["v"].append(subtag.lower())
                elif subtag == "x":
                    langdata["x"] = "-".join(subtags[it + 1 :].lower())
                    break
                else:
                    raise ValueError("Invalid or unsupported language code")

        return Lang.make(**langdata)

    def dir(tag: "Lang") -> Literal["ltr", "rtl", "auto"]:
        if ddict["script"].get(tag.s, {}).get("dir"):
            return ddict["script"][tag.s]["dir"]
        else:
            return "auto"

    def __str__(self) -> str:
        if not isinstance(self.l, str) or not self.l:
            raise ValueError("Invalid language code")

        r: list[str] = [self.l]

        # TODO: Redundant?
        if self.s and not self.i:
            r.append(f"-{self.s}")

        if self.t:
            r.append(f"-{self.t}")

        if self.v:
            for v in self.v:
                r.append(f"-{v}")

        if self.x:
            r.append(f"-x-{self.x}")

        return "".join(r)

    @staticmethod
    def say(
        to_say: "Lang", fform: Format | None = None, flang: "Lang | None" = None
    ) -> str:
        """Returns a formatted language name and region."""
        if fform is None:
            fform = form
        if flang is None:
            flang = lang
        else:
            flang = Lang.get(flang)
        if flang.l in {"en", "fr"}:
            return f"{to_sentence_case(get_l(ddict['lang'][to_say.l]['name'], fform, flang), flang)} ({get_l(ddict['region'][f'{to_say.t}']['name'], fform, flang)})"


def amp(fform: Format | None = None) -> str:
    if fform is None:
        fform = form

    if fform == "X":
        return "&amp;"
    else:
        return "&"


def attr(string: str, fform: HtmlFormat | None = None) -> str:
    """Takes a plain text string as input and returns the HTML
    component that comes right after the attribute name. Returns an
    empty string if the input is empty. Returns the equals sign,
    quotation marks as appropriate, and the string with characters
    escapes as necessary if the input is not empty.

    >>> attr("", fform="H")
    ''
    >>> attr("hello, world", fform="H")
    '="hello, world"'
    >>> attr("&", fform="H")
    '=&'
    >>> attr("&amp;", fform="H")
    '=&amp;amp;'
    >>> attr("'", fform="H")
    '="\\'"'
    >>> attr('"', fform="H")
    '=\\'"\\''
    """

    if not isinstance(string, str):
        raise TypeError("Not a string")
    if fform is None:
        fform = form

    if not string:
        if fform == "X":
            return '=""'
        else:
            # In HTML5, `attribute` is equivalent to `attribute=""`
            return ""

    quoted: bool

    if fform == "X" or any(
        c in string
        for c in (" ", '"', "'", "=", "<", ">", "`", "\n", "\r", "\t", "\v", "\f")
    ):
        quoted = True
    else:
        quoted = False

    quote_char: LiteralString

    if quoted:
        if '"' in string and "'" not in string:
            quote_char = "'"
        elif "'" in string and '"' not in string:
            quote_char = '"'
        elif '"' in string and "'" in string:
            if string.count('"') > string.count("'"):
                quote_char = "'"
            else:
                quote_char = '"'
        else:
            quote_char = '"'

    if fform == "H":
        string = re.sub(r"&(?=[#A-Za-z])", "&amp;", string)  # &#38;
    elif fform == "X":
        string = string.replace("&", "&amp;")

    if quoted:
        if quote_char == '"':
            string = string.replace('"', "&#34;")  # &quot;
        else:
            string = string.replace("'", "&#39;")  # &apos;
        return f"={quote_char}{string}{quote_char}"
    else:
        return f"={string}"


#                                   # Major, minor, plain
# def cite(string: str, work: Literal["M", "m", "p"] | None = #None, attrs: list[str] | None = None, fform: Format | None = #None, flang: Lang | str | None = None) -> str:
#    if fform is None:
#        fform = form
#    if flang is None:
#        flang = lang
#    else:
#        flang = Lang.get(flang)
#
#    if not work:
#        work = "p"
#
#    if work not in {"M", "m", "p"}:
#        raise ValueError("Invalid work type given")
#
#    r: list[str] = []
#
#    if work == "p":
#        if fform in {"H", "X"}:
#            return f"<cite>{string}</cite>"
#        else:
#            return string
#    elif work == "M":
#        if flang.l in {"en", "fr"}:
#            if fform in {"H", "X"}:
#                r.append(f"<cite class{attr("i")}")
#                if attrs and "".join(attrs):
#                    r.append(" ".join(attrs))
#                r.append(f">{string}</cite>")
#            elif fform in {"T", "L"}:
#                return italic(string, attrs, fform)
#        if fform == "t":
#            if flang.l == "en":
#                return f"“{string}”"
#            elif flang.l == "fr":
#                return f"«\u202f{string}\u202f»"
#    elif work == "m":
#        if flang.l == "en":
#            if flang.r == "US":
#                r.append("“")
#            elif flang.r == "GB":
#                r.append("‘")
#            if fform in {"H", "X"}:
#
#
#    return "".join(r)


def close(tag: str | None = None, fform: HtmlFormat | None = None):
    if fform is None:
        fform = form
    if tag is None:
        if fform == "X":
            return "/>"
        elif fform == "H":
            return ">"
        else:
            raise ValueError("format must be H or X")
    elif fform == "X":
        return f"</{tag}>"
    elif fform == "H":
        return ""
    else:
        raise ValueError("format must be H or X")


def expand_parts(parts: list[str | int]) -> list[int]:
    """Returns a list of integers from a ``parts`` list.

    >>> expand_parts([1, 2, 3])
    [1, 2, 3]
    >>> expand_parts(["1-3"])
    [1, 2, 3]
    >>> expand_parts([4, 7, "1-5"])
    [1, 2, 3, 4, 5, 7]
    """

    r: set[int] = set()

    for part in parts:
        if isinstance(part, int):
            r.add(part)
        else:
            start, end = map(int, part.split("-"))
            r.update(range(start, end + 1))

    return sorted(r)


def get_i(i_item_file: Path) -> str:
    with open(i_item_file, "r", encoding="utf-8") as f:
        item_obj = json.load(f)
        return item_obj["id"]


FORMATS: set[LiteralString] = {"H", "i", "L", "T", "t", "X"}


def get_l(
    key,
    fform: Format | None = None,
    flang: Lang | str | None = None,
    fargs: list | None = None,
) -> str:
    if fform is None:
        fform = form
    if flang is None:
        flang = lang
    else:
        flang = Lang.get(flang)

    options: list[str] = [f"{flang}", flang.l, f"mul-{flang.s}", "mul", "zxx", "z"]

    if fform not in FORMATS:
        raise ValueError("Invalid format given")

    def find_equals(pointer: str) -> str:
        to_find: tuple = key[o][f"{pointer}e"].split("_")

        # TODO: catch invalid equals
        if to_find[0] and to_find[0] not in FORMATS:
            raise ValueError("Equals does not contain a valid format")
        elif to_find[0] and not to_find[1]:
            return get_l(key, to_find[0], flang, fargs)
        elif to_find[1] and not to_find[0]:
            return get_l(key, fform, to_find[1], fargs)
        else:
            return get_l(key, to_find[0], to_find[1], fargs)

    to_check: dict

    # HTML5
    if fform == "H":
        for o in options:
            if o == "z":
                return ""

            to_check = key.get(o, {})

            if "H" in to_check:
                return to_check["H"]
            elif "Hf" in to_check:
                return eval(f"f{to_check['Hf']!r}")
            elif "He" in to_check:
                return find_equals("H")
            elif "t" in to_check:
                return text_to_html(to_check["t"])
            elif "tf" in to_check:
                # TODO: This is probably correct
                return text_to_html(eval(f"f{to_check['tf']!r}"))
            elif "te" in to_check:
                return text_to_html(find_equals("t"))
            elif "e" in to_check:
                return get_l(key, "H", Lang.get(to_check["e"]), fargs)
    # identifier
    elif fform == "i":
        for o in options:
            if o == "z":
                return ""

            to_check = key.get(o, {})

            if "i" in to_check:
                return to_check["i"]
            elif "if" in to_check:
                return eval(f"f{to_check['if']!r}")
            elif "ie" in to_check:
                return find_equals("i")
            elif "e" in to_check:
                return get_l(key, "i", Lang.get(to_check["e"]), fargs)
    # LaTeX
    elif fform == "L":
        for o in options:
            if o == "z":
                return ""

            to_check = key.get(o, {})

            if "L" in to_check:
                return to_check["L"]
            elif "Lf" in to_check:
                return eval(f"f{to_check['Lf']!r}")
            elif "Le" in to_check:
                return find_equals("L")
            elif "T" in to_check:
                return to_check["T"]
            elif "Tf" in to_check:
                return eval(f"f{to_check['Tf']!r}")
            elif "Te" in to_check:
                return find_equals("T")
            elif "t" in to_check:
                return text_to_latex(to_check["t"])
            elif "tf" in to_check:
                return text_to_latex(eval(f"f{to_check['tf']!r}"))
            elif "te" in to_check:
                return text_to_latex(find_equals("t"))
            elif "e" in to_check:
                return get_l(key, "L", Lang.get(to_check["e"]), fargs)
    # TeX
    elif fform == "T":
        for o in options:
            if o == "z":
                return ""

            to_check = key.get(o, {})

            if "Tf" in to_check:
                return eval(f"f{to_check['Tf']!r}")
            elif "Te" in to_check:
                return find_equals("T")
            elif "t" in to_check:
                return text_to_latex(to_check["t"])
            elif "tf" in to_check:
                return text_to_latex(eval(f"f{to_check['tf']!r}"))
            elif "te" in to_check:
                return text_to_latex(find_equals("t"))
            elif "e" in to_check:
                return get_l(key, "T", Lang.get(to_check["e"]), fargs)
    # text
    elif fform == "t":
        for o in options:
            if o == "z":
                return ""

            to_check = key.get(o, {})

            if "t" in to_check:
                return to_check["t"]
            elif "tf" in to_check:
                return eval(f"f{to_check['tf']!r}")
            elif "te" in to_check:
                return find_equals("t")
            elif "e" in to_check:
                return get_l(key, "t", Lang.get(to_check["e"]), fargs)
    # XML syntax for HTML
    elif fform == "X":
        for o in options:
            if o == "z":
                return ""

            to_check = key.get(o, {})

            if "X" in to_check:
                return to_check["X"]
            elif "Xf" in to_check:
                return eval(f"f{to_check['Xf']!r}")
            elif "Xe" in to_check:
                return find_equals("X")
            elif "H" in to_check:
                return to_check["H"]
            elif "Hf" in to_check:
                return eval(f"f{to_check['Hf']!r}")
            elif "He" in to_check:
                return find_equals("H")
            elif "t" in to_check:
                return text_to_html(to_check["t"])
            elif "tf" in to_check:
                return eval(f"f{to_check['tf']!r}")
            elif "te" in to_check:
                return text_to_html(find_equals("t"))
            elif "e" in to_check:
                return get_l(key, "X", Lang.get(to_check["e"]), fargs)


def head(fform: Format | None = None, flang: Lang | None = None) -> str:
    if fform is None:
        fform = form
    if flang is None:
        flang = lang

    if fform in {"H", "X"}:
        r: list[str] = [
            (
                "<!DOCTYPE html>"
                "<html "
                f"dir{attr(flang.dir())} "
                f"itemscope{attr('')} "
                f"itemtype{attr('https://schema.org/WebPage')} "
                f"{lang_attr(f'{flang}')} "
                f'prefix="og: https://ogp.me/ns#"'
                f"{' xmlns="http://www.w3.org/1999/xhtml"' if fform == 'X' else ''}"
                ">"
                f"{'<head>' if fform == 'X' else ''}"
                f"<meta charset{attr('utf-8')}{close()}"
                f'<meta content="width=device-width" name{attr("viewport")}{close()}'
                f"<title>{get_l(ddict['string']['html_title'], fargs=[get_l(data[i]['title'], 't')])}</title>"
            )
        ]

        if data[i].get("copyright", {}).get("license"):
            r.append("\n<!-- SPDX-License-Identifier: ")
            spdx_license_count: int = len(data[i]["copyright"]["license"])
            spdx_license_num: int = 1
            for license in data[i]["copyright"]["license"]:
                r.append(ddict["license"][license]["spdx"])
                if spdx_license_num < spdx_license_count:
                    r.append(" OR ")
                    spdx_license_num += 1
            r.append(" -->\n")

        r.append(
            f"<meta content{attr(get_l(data[i]['description'], 't'))} name{attr('description')}{close()}"
            f"<meta content{attr('index,follow')} name{attr('robots')}{close()}"
            f"<link href{attr(f'{canonical}')} hreflang{attr(f'{flang}')} rel{attr('canonical')} type{attr('text/html')}{close()}"
            # TODO: `if type != comic_page` (sh:349)
            f"<link href{attr(f'{styles}/mul.css')} hreflang{attr('zxx')} rel{attr('stylesheet')}{close()}"
            f"<link href{attr(f'{styles}/{flang.l}.css')} hreflang{attr('zxx')} rel{attr('stylesheet')}{close()}"
            f"{
                f'<link href{attr(f"{styles}/{data[i]['type']}.css")} hreflang{attr("zxx")} rel{attr("stylesheet")}{close()}'
                if Path(GABEL, 'styles', f'{data[i]["type"]}.css').is_file()
                else ''
            }"
            f"<link href{attr(get_l(ddict['license'][data[i]['copyright']['license'][0]]['url'], 'i'))} rel{attr('external license')}{close()}"
        )

        # TODO: Prefetches (starting at sh:420)

        for o, c, f in (
            ("description", get_l(data[i]["description"], "t"), None),
            (
                "image",
                f"{canonical}image.png",
                Path(INDEX, i, f"{flang}".lower(), "image.png"),
            ),
            ("locale", f"{flang.l}_{flang.t}", None),
            ("site_name", "gabl.ink", None),
            ("title", get_l(data[i]["title"], "t"), None),
            ("type", "article", None),
            ("url", canonical, None),
            (
                "video",
                f"{canonical}video.webm",
                Path(INDEX, i, f"{flang}".lower(), "video.webm"),
            ),
        ):
            if f and not f.is_file():
                continue
            r.append(f"<meta content{attr(c)} property{attr(f'og:{o}')}{close()}")

        r.append(
            f"<script type{attr('application/ld+json')}>"
            f"{text_to_html(Path(INDEX, i, f'{flang}'.lower(), 'index.jsonld').read_text(encoding='utf-8').removesuffix('\n'))}"
            "</script>"
            f"{'</head>' if fform == 'X' else ''}"
        )

    return "".join(r)


def id_base(id_i: str) -> str:
    """Returns the base part of an ID.

    >>> id_base("foo")
    'foo'
    >>> id_base("foo/bar")
    'bar'
    >>> id_base("foo/bar/baz")
    'baz'
    """

    if "/" in id_i:
        return id_i.rpartition("/")[2]
    else:
        return id_i


def id_parent(id_i: str) -> str | None:
    """Returns the non‐base part of an ID.

    >>> id_parent("foo")

    >>> id_parent("foo/bar")
    'foo'
    >>> id_parent("foo/bar/baz")
    'foo/bar'
    """

    if "/" in id_i:
        return id_i.rpartition("/")[0]
    else:
        return None


def italic(
    string: str, attrs: list[str] | None = None, fform: Format | None = None
) -> str:
    if fform is None:
        fform = form

    r: list[str] = []

    if fform == "t":
        return string
    if fform in {"H", "X"}:
        r = ["<i"]
        if attrs and "".join(attrs):
            a: str
            for a in attrs:
                r.append(f" {a}")
        r.append(f">{string}</i>")
        return "".join(r)
    elif fform == "X":
        return Rf"\textit{{{string}}}"
    elif fform == "T":
        return Rf"{{\it {string}}}"


def lang_attr(
    tag: str | Lang, fform: HtmlFormat | None = None, flang: Lang | None = None
) -> str:
    if flang is None:
        flang = lang
    if fform is None:
        fform = form

    tag = Lang.get(tag)

    if fform not in {"H", "X"}:
        raise ValueError("Format must be H or X")

    if fform == "H":
        return (
            f"lang={tag}{f' dir{attr(tag.dir())}' if tag.dir() != lang.dir() else ''}"
        )
    elif fform == "X":
        return f'lang="{tag}" xml:lang="{tag}"{f' dir="{tag.dir()}"' if tag.dir() != lang.dir() else ""}'


def language_list_entry(l: Lang) -> str:
    r: list[str] = ["<li"]

    if l.t is not None:
        r.append(f" style{attr(f"list-style:'{to_regional_indicators(l.t)}'")}>")

    if f"{l}" == f"{lang}":
        r.append("<b>")
    else:
        r.append(
            f"<a lang{attr(f'{l}')} href{attr(f'../{f"{l}".lower()}/')} hreflang{attr(f'{l}')}>"
        )

    r.append(Lang.say(l, None, l))

    if f"{l}" == f"{lang}":
        r.append("</b>")
    else:
        r.append("</a>")

    r.append(close("li"))

    return "".join(r)


def make_jsonld(from_i: dict, flang: Lang | None = None) -> None:
    # TODO: Should we also make a top-level file?
    if flang is None:
        flang = lang

    j: dict = {}

    for k, c in (
        ("@context", "https://schema.org"),
        ("@id", text_to_json(canonical)),
        ("@type", "WebPage"),
        ("abstract", text_to_json(get_l(data[i]["description"], fform="t"))),
        (
            "headline",
            text_to_json(
                f"{get_l(data[i].get('title_unnested', {}), fform='t') if get_l(data[i].get('title_unnested', {}), fform='t') else get_l(data[i]['title'], fform='t')}"
            ),
        ),
        ("isAccessibleForFree", not bool(from_i.get("price", {}).get("n"))),
        ("isFamilyFriendly", True),
    ):
        j[k] = c

    output_file_path: Path = Path(INDEX, i, f"{lang}".lower(), "index.jsonld")
    output_file_path.touch()

    # TODO: Merge with main loop?
    with open(output_file_path, "r+", encoding="utf-8", newline="") as output_file:
        # Only write if there is a change
        if j != output_file.read():
            output_file.seek(0)
            output_file.truncate()
            json.dump(j, output_file, ensure_ascii=False, separators=(",", ":"))
            output_file.write("\n")


def make_nav_button(
    button: Literal["f", "p", "n", "l"], flang: Lang | None = None
) -> str:
    if flang is None:
        flang = lang
    else:
        flang = Lang.get(flang)

    button_arrow, button_id, button_fl = {
        "f": ("⇦", "first", "first"),
        "p": ("←", "prev", "first"),
        "n": ("→", "next", "last"),
        "l": ("⇨", "last", "last"),
    }[button]

    r: list[str] = [f"<div class{attr('B')} title"]

    if data[i]["location"]["page"] == data[data[i]["location"]["series"]].get(
        button_fl
    ):
        r.append(
            f"{attr(get_l(ddict['string']['this_is_x_page'], flang=flang, fargs=[get_l(ddict['string'][f'nav_button_{button_id}_inline'])]))}"
            ">"
        )
    else:
        if button in {"f", "l"}:
            r.append(
                attr(
                    get_l(
                        ddict["string"]["nav_button_page_title"],
                        flang=flang,
                        fargs=[
                            get_l(
                                data[
                                    f"{data[i]['location']['series']}/{data[data[i]['location']['series']][button_id]}"
                                ]["title"],
                                "t",
                            )
                        ],
                    )
                )
            )
        elif button in {"p", "n"}:
            r.append(
                attr(
                    get_l(
                        ddict["string"]["nav_button_page_title"],
                        fargs=[
                            get_l(
                                data[
                                    f"{data[i]['location']['series']}/{data[i]['location'][button_id]}"
                                ]["title"],
                                "t",
                            )
                        ],
                    )
                )
            )
        r.append("><a href")
        if button in {"f", "l"}:
            r.append(
                attr(
                    f"../../{data[data[i]['location']['series']][button_id]}/{f'{flang}'.lower()}/"
                )
            )
        elif button in {"p", "n"}:
            r.append(
                attr(f"../../{data[i]['location'][button_id]}/{f'{flang}'.lower()}/")
            )
        r.append(f" hreflang{attr(f'{flang}')}>")

    r.append(
        f"<span aria-hidden{attr('true')} class{attr('A')}>{button_arrow}</span><br{close()}{get_l(ddict['string'][f'nav_button_{button_id}'])}"
    )

    if data[i]["location"]["page"] != data[data[i]["location"]["series"]].get(
        button_fl, {}
    ):
        r.append("</a>")

    r.append("</div>")

    return "".join(r)


# def make_share_link(name: str) -> str:
#    r: list[str] = [f"<li id=share_link_{name}>"]
#    r.append("<a href")
#
#    query: dict = {}
#    for key in "title", "url", "text", "hashtag":
#        if ddict["share"][name].get(key, {}).get("key"):
#            pass
#
#    r.append(ddict["share"][name]["base"])


def resolve_i(to_resolve: str) -> str:
    t: Path = Path(to_resolve)
    if re.fullmatch(r"^\.\.?(/?|/.*)$", to_resolve):
        return t.resolve(strict=True).relative_to(INDEX).as_posix()
    else:
        return Path(INDEX, t).resolve(strict=True).as_posix()


# def ruby(*args, string: str, attrs: list[str] | None = None, fform: Format | None = None, flang: Lang | str | None = None) -> str:
#    if fform is None:
#        fform = form
#    if flang is None:
#        flang = lang
#    else:
#        flang = Lang.get(flang)
#
#    r: list[str] = []
#
#    if fform in {"H", "X"}:
#        r.append("<ruby")
#        if attrs and "".join(attrs):
#            a: str
#            for a in attrs:
#                r.append(f" {a}")
#        r.append(">")
#
#    for arg in args:
#        if isinstance(arg, str):
#            r.append(arg)
#        elif isinstance(arg,
#
#    if flang.s in {"Bopo", "Hanb", "Hani", "Hans", "Hant", #"Hira", "Jpan", "Kana"}:
#        open = "（"
#        close = "）"
#    else:
#        open = "("
#        close = ")"
#
#    if fform in {"H", "X"}:
#        r.append("</ruby>")


US_SPELLERS: set[LiteralString] = {"FM", "LR", "MH", "PH", "PW", "US"}


def spellvar(string: str, flang: Lang | None = None) -> str:
    if flang is None:
        flang = lang
    else:
        flang = Lang.get(flang)

    if flang.l == "en":
        if string.lower() in {"z", "s"}:
            if (
                flang.t in US_SPELLERS
                or flang.t == "CA"
                or flang.v is not None
                and "oxendict" in flang.v
            ):
                return string.translate(str.maketrans("Ss", "Zz"))
            else:
                return string.translate(str.maketrans("Zz", "Ss"))
        # An exception to the above rule
        elif string.lower() in {"yz", "ys"}:
            if flang.t in US_SPELLERS or flang.t == "CA":
                return string.translate(str.maketrans("Ss", "Zz"))
            else:
                return string.translate(str.maketrans("Zz", "Ss"))
        elif string.lower() in {"se", "ce"}:
            if flang.t in US_SPELLERS:
                return string.translate(str.maketrans("Cc", "Ss"))
            else:
                return string.translate(str.maketrans("Ss", "Cc"))
        elif string.lower() == "o":
            if flang.t in US_SPELLERS:
                return string
            else:
                if string == "O":
                    return "OU"
                else:
                    return "ou"
        elif string.lower() == "ou":
            if flang.t in US_SPELLERS:
                return string[:-1]
            else:
                return string


def text_to_html(string: str, fform: HtmlFormat | None = None) -> str:
    if fform is None:
        fform = form

    if fform == "H":
        string = re.sub(r"&(?=[#A-Za-z])", "&amp;", string)  # &#38;
    elif fform == "X":
        string = string.replace("&", "&amp;")
    string = string.replace("<", "&lt;")  # &#60;
    string = string.replace("\n", f"<br{close()}")
    return string


def text_to_json(string: str) -> str:
    string = string.replace("\\", R"\\")
    string = string.replace('"', R"\"")
    return string


def text_to_latex(string: str) -> str:
    for C, R in (
        ("\\", "textbackslash"),
        ('"', "textquotedbl"),
        ("'", "textquotesingle"),
        ("^", "textasciicircum"),
        ("~", "textasciitilde"),
    ):
        C = re.escape(C)
        string = re.sub(rf"{C}(?=[A-Za-z])", lambda R=R: Rf"\{R} ", string)
        string = re.sub(rf"{C}(?![A-Za-z])(?! )", lambda R=R: Rf"\{R}", string)
        string = re.sub(rf"{C}(?= )", lambda R=R: f"\\{R}\\", string)
    for c in "#", "$", "%", "&", "_", "{", "}":
        string = string.replace(c, Rf"\{c}")
    for q, w in (
        ("\xa0", "~"),
        ("‐", "-"),
        ("–", "--"),
        ("—", "---"),
        ("‘", "`"),
        ("’", "'"),
        ("``", "“"),
        ("''", "”"),
        ("\u202f", R"\,"),
        ("−", R"\(-\)"),
    ):
        string = string.replace(q, w)
    return string


def text_to_tex(string: str) -> str:
    pass


def to_regional_indicators(string: str) -> str:
    """Returns a set of regional indicators from an uppercase string.

    >>> to_regional_indicators("HELLOWORLDS")
    '🇭🇪🇱🇱🇴🇼🇴🇷🇱🇩🇸'
    >>> to_regional_indicators("US")
    '🇺🇸'
    """

    out_chars: list[str] = []
    for ch in string:
        out_chars.append(chr(0x1F1E6 + (ord(ch) - 65)))
    return "".join(out_chars)


def to_sentence_case(string: str, flang: Lang | None = None) -> str:
    """Capitalizes the first character of a string as appropriate for
    the language.

    >>> to_sentence_case("toki pona", Lang.get("tok"))
    'toki pona'
    >>> to_sentence_case("français", Lang.get("fr"))
    'Français'
    """

    if flang is None:
        flang = lang
    else:
        flang = Lang.get(flang)

    if flang.l == "tok":
        return string
    else:
        return f"{string[:1].upper()}{string[1:]}"


def translit(string: str, slang: Lang | str, flang: Lang | None = None) -> str:
    if flang is None:
        flang = lang
    else:
        flang = Lang.get(flang)

    slang = Lang.get(slang)

    if (
        slang.s == flang.s
        or slang.s in {"Bopo", "Hani", "Hans", "Hant"}
        and flang.s == "Hanb"
        or slang.s in {"Hans", "Hant"}
        and flang.s == "Hani"
        or slang.s in {"Hant", "Latn"}
        and flang.s == "Hntl"
        or slang.s in {"Hira", "Kana"}
        and flang.s == "Hrkt"
        or slang.s in {"Hani", "Hira", "Hrkt", "Kana"}
        and flang.s == "Jpan"
        or slang.s in {"Hang", "Hani"}
        and flang.s == "Kore"
    ):
        return string


# def validate_data()->None:
#    for key in data:
#        if not unicodedata.is_normalized("NFC",key):
#            raise SystemExit("Key name not normalized in NFC")
#    for value in data.values():
#        if isinstance(value,str):
#            if not unicodedata.is_normalized("NFC",value):
#                raise SystemExit("String not normalized in NFC")


item_files: list[Path] = [
    path for path in Path(INDEX).rglob("data.json") if path.is_file()
]

ddict: dict = {}

for dictionary in (
    "disclaim",
    "format",
    "lang",
    "license",
    "month",
    "region",
    "script",
    "string",
    "weekday",
):
    with open(Path(DICTS, f"{dictionary}.json"), "r", encoding="utf-8") as f:
        ddict[dictionary] = json.load(f, parse_float=Decimal)

data: dict = {}

for item_file in item_files:
    with open(item_file, "r", encoding="utf-8") as f:
        obj = json.load(f, parse_float=Decimal)
        obj_id = obj.get("id")
        data[obj_id] = obj

if __name__ == "__main__":
    sys.stderr.write("Generating pages…")

    # TODO: Make this a function(s); these variables are global.
    for item_file in item_files:
        i: str = get_i(item_file)

        if data[i]["type"] != "comic_page":
            continue

        lang: Lang
        for lang in data[i]["langs"]:
            lang = Lang.get(lang)

            canonical: str = f"https://gabl.ink/i/{i}/{f'{lang}'.lower()}/"

            make_jsonld(data[i])

            for form in "H", "X":
                if form in {"H", "X"}:
                    # TODO: I don’t think this always works
                    styles: str | list[str]
                    if (
                        data.get("config", {}).get("config", {}).get("relative_paths")
                        is True
                    ):
                        if i == "":
                            styles = "../gabel/styles"
                        else:
                            depth: int = i.count("/") + 2
                            styles = ["../"]
                            for d in range(depth):
                                styles.append("../")
                            styles.append("gabel/styles")
                            styles = "".join(styles)
                    else:
                        styles = "/gabel/styles"

                    F: list[str] = [
                        (
                            f"{head()}"
                            f"{'<body>' if form == 'X' else ''}"
                            "<header>"
                            f"<a href{attr('https://gabl.ink/')} id{attr('gabldotink_logo')}>gabl.ink</a>"
                            f"<details id{attr('L')}>"
                            f"<summary>{get_l(ddict['string']['language_list'])}</summary>"
                            "<ul>"
                        )
                    ]
                    for l in sorted(data[i]["langs"]):
                        l: Lang = Lang.get(l)
                        F.append(language_list_entry(l))
                    F.append(
                        "</ul></details></header>"
                        f"<h1>{get_l(ddict['string']['page_title'], fargs=[get_l(data[i]['title'])])}</h1>"
                        f"<nav class{attr('N')}>"
                        f"{make_nav_button('f')}"
                        f"{make_nav_button('p')}"
                        f"{make_nav_button('n')}"
                        f"{make_nav_button('l')}"
                        "</nav>"
                    )

                    if Path(INDEX, i, f"{lang}".lower(), "video.webm").is_file():
                        F.append(
                            f"<video controls{attr('')} id{attr('M')} poster{attr('image.png')} preload{attr('auto')}>"
                            f"<source src{attr('video.webm')} type{attr('video/webm')}{close()}"
                        )
                        if Path(INDEX, i, f"{lang}".lower(), "subs.vtt").is_file():
                            F.append(
                                f"<track default{attr('')} kind{attr('subtitles')} src{attr('subs.vtt')} srclang{attr(f'{lang}')} "
                                f"label{attr(Lang.say(lang, 't'))}{close()}"
                            )
                        if Path(INDEX, i, f"{lang}".lower(), "cc.vtt").is_file():
                            F.append(
                                f"<track kind{attr('captions')} "
                                f"label{attr(f'{Lang.say(lang, "t")}{get_l(ddict["string"]["cc"])}')} "
                                f"src{attr('cc.vtt')} srclang{attr(f'{lang}')}{close()}"
                            )
                        F.append(
                            f"{get_l(ddict['string']['video_not_supported'], fargs=[lang, get_l(data[data[i]['location']['series']]['title'], 't'), get_l(data[i]['title'], 't'), get_l(data[i]['title'], 't')])}"
                            "</video>"
                        )
                    elif Path(INDEX, i, f"{lang}".lower(), "image.png").is_file():
                        F.append(f"<picture id{attr('M')}")
                        if get_l(data[i].get("tooltip", {})) is not None:
                            F.append(
                                f" title{attr(get_l(data[i].get('tooltip', {}), 't'))}"
                            )
                        F.append(
                            ">"
                            "<img "
                            f"alt{attr(get_l(ddict['string']['see_transcript']))} "
                            # Validator.nu is not up to date with `fetchpriority`(?)
                            # fetchpriority{attr("high")}
                            f"src{attr('image.png')}{close()}"
                            "</picture>"
                        )

                    F.append(
                        f"<nav class{attr('N')}>"
                        f"{make_nav_button('f')}"
                        f"{make_nav_button('p')}"
                        f"{make_nav_button('n')}"
                        f"{make_nav_button('l')}"
                        "</nav><nav><details><summary>"
                    )

                    # TODO: Support multiple container depths

                    F.append(
                        f"{get_l(ddict['string']['series_title'], fargs=[get_l(data[data[i]['location']['series']]['title'])])}"
                        f"{get_l(ddict['string']['comma_page'], fargs=[data[i]['location']['page']])}"
                        f"{get_l(ddict['string']['page_title'], fargs=[get_l(data[i]['title'])])}"
                        "</summary>"
                        f"<ol id{attr('P')}>"
                    )

                    list_page_self: str = f"{data[i]['location']['page']}"

                    for list_page in expand_parts(
                        data[data[i]["location"]["series"]]["parts"]
                    ):
                        F.append("<li>")
                        if not get_l(data[i]["title"]):
                            if data[i]["location"]["page"] == list_page:
                                F.append("<b>")
                            F.append(get_l(ddict["string"]["no_title"]))
                            if data[i]["location"]["page"] == list_page:
                                F.append("</b>")
                        else:
                            if data[i]["location"]["page"] == list_page:
                                if lang.l == "en":
                                    F.append("“<b><cite>")
                                elif lang.l == "fr":
                                    F.append(f"<b><cite class{attr('i')}>")
                                F.append(
                                    get_l(
                                        data[
                                            f"{data[i]['location']['series']}/{list_page}"
                                        ]["title"]
                                    )
                                )
                                if lang.l == "en":
                                    F.append("</cite></b>”")
                                elif lang.l == "fr":
                                    F.append("</cite></b>")
                            else:
                                if lang.l == "en":
                                    F.append(
                                        f"“<a href{attr(f'../../{data[i]["location"]["series"]}/{list_page}/{f"{lang}".lower()}/')} "
                                        f"hreflang{attr(f'{lang}')} "
                                        f"type{attr(ddict['format'][form]['type'])}>"
                                        f"<cite>{get_l(data[f'{data[i]["location"]["series"]}/{list_page}']['title'])}</cite>"
                                        "</a>”"
                                    )
                                elif lang.l == "fr":
                                    F.append(
                                        f"<a href{attr(f'../../{data[i]["location"]["series"]}/{list_page}/{f"{lang}".lower()}/')} "
                                        f"hreflang{attr(f'{lang}')} "
                                        f"type{attr('text/html')}>"
                                        f"<cite class{attr('i')}>{get_l(data[f'{data[i]["location"]["series"]}/{list_page}']['title'])}</cite>"
                                        "</a>"
                                    )
                        F.append(close("li"))

                    F.append(
                        "</ol></details></nav>"
                        "<details>"
                        f"<summary><h2>{get_l(ddict['string']['transcript_name'])}</h2></summary>"
                        f"<table id{attr('T')}>"
                    )

                    for line in data[i]["transcript"]:
                        # TODO: Check encyclopedia item type
                        # line_h_type=data[f"encyclopedia/{line["H"]}"]["type"]
                        F.append(f"<tr><th scope{attr('row')}>")
                        line_h_label: str = get_l(
                            data[f"encyclopedia/{line['H']}"]
                            .get("name", {})
                            .get("label", {})
                        )
                        F.append(f"{line_h_label}{close('th')}<td>")
                        F.append(get_l(line["d"]))
                        F.append(f"{close('td')}{close('tr')}")
                    F.append(
                        f"</table></details><hr{close()}"
                        f"<h2>{get_l(ddict['string']['log'])}</h2>"
                    )

                    for entry in data[i]["log"]:
                        F.append(
                            f"<article id{attr(f'log_{Date.make(**entry["date"])}')}><details>"
                            f"<summary><h3>{Date.say(Date.make(**entry['date']))}</h3></summary>"
                        )
                        for line in entry["content"]:
                            if get_l(line.get("p")):
                                F.append(f"<p>{get_l(line['p'])}{close('p')}")
                            elif get_l(line.get("x")):
                                F.append(get_l(line["x"]))
                        F.append("</details></article>")

                    F.append(
                        f"<hr{close()}"
                        f"<p id{attr('canonical_url')}>"
                        f"{get_l(ddict['string']['canonical_url'], fargs=[canonical])}"
                        f"<a href{attr(f'{canonical}')} hreflang{attr(f'{lang}')} type{attr('text/html')}>"
                        f"{canonical}"
                        "</a>"
                        f"{close('p')}"
                        f"<footer><p><span class{attr('w')}>"
                        f"{get_l(ddict['string']['copyright_notice'])}"
                        f"{data[i]['copyright']['year']['first']}"
                    )
                    if data[i]["copyright"]["year"].get("last"):
                        F.append(
                            f"{get_l(ddict['string']['copyright_year_separator'])}"
                            f"{data[i]['copyright']['year']['last']}"
                        )
                    F.append(
                        "</span> "
                        f"<span translate{attr('no')}>gabl.ink</span>"
                        f"{close('p')}"
                        f"<p>{get_l(ddict['string']['license'])}"
                        f"<a href{attr(get_l(ddict['license'][data[i]['copyright']['license'][0]]['url'], 'i'))} "
                        f"rel{attr('external license')}>"
                        f"{get_l(ddict['license'][data[i]['copyright']['license'][0]]['title'])}"
                    )
                    if ddict["license"][data[i]["copyright"]["license"][0]].get("abbr"):
                        F.append(
                            get_l(
                                ddict["string"]["copyright_license_abbr"],
                                fargs=[
                                    get_l(
                                        ddict["license"][
                                            data[i]["copyright"]["license"][0]
                                        ]["abbr"]
                                    )
                                ],
                            )
                        )
                    F.append(f"</a>{close('p')}")

                    if data[i].get("disclaimer"):
                        F.append("<p>")
                        if len(data[i]["disclaimer"]) == 1:
                            F.append(
                                f"{get_l(ddict['string']['disclaimer'])}"
                                f"{get_l(ddict['disclaim'][data[i]['disclaimer'][0]]['text'])}"
                            )
                        else:
                            F.append(
                                f"{get_l(ddict['string']['disclaimer_plural'])}"
                                f"<ul class{attr('horizontal_list')}>"
                            )
                            for d in data[i]["disclaimer"]:
                                F.append(
                                    f"<li><p>{get_l(ddict['disclaim'][d]['text'])}"
                                )
                            F.append("</ul>")
                        F.append(close("p"))

                    F.append(f"</footer>{close('body')}{close('html')}\n")

                F: str = "".join(F)

                output_file_path: Path = Path(
                    INDEX,
                    i,
                    f"{lang}".lower(),
                    f"index.{ddict['format'][form]['extension']}",
                )
                output_file_path.parent.mkdir(parents=True, exist_ok=True)
                output_file_path.touch()

                with open(
                    output_file_path, "r+", encoding="utf-8", newline=""
                ) as output_file:
                    # Only write if there is a change
                    if F != output_file.read():
                        output_file.seek(0)
                        output_file.truncate()
                        output_file.write(F)

    sys.stderr.write(" done\n")
