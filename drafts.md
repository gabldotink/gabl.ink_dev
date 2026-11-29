<!-- SPDX-License-Identifier: CC0-1.0 -->
<!-- markdownlint-disable MD033 -->
# Drafts (e.g. for documentation)

## The `i`, `em`, and `cite` Elements

The `i`, `em`, and `cite` elements in HTML are all usually rendered by browsers in italics by default. However, they all have different semantic meanings, which should be used correctly. gabl.ink’s default CSS stylesheets remove italics from `cite` by default.

## The `cite` Element

<!-- markdownlint-disable-next-line MD036 -->
**ignore this actually**

The `cite` element in HTML semantically represents the title of a work. Most browsers display the element’s contents in italics by default.

However, we don’t always want italics there. The standard for standalone or otherwise “major” works is italicization, but for parts or otherwise “minor” works the standard is wrapping the title in quotation marks. For websites and some other things, no formatting at all is used.

gabl.ink’s default CSS stylesheets remove all browser&dash;default styling from `cite`, so we don’t need to worry about that.

For italicized works, we explicitly place the `cite` element inside the `i` element:

```HTML
<i><cite>JoeRunner and Co.</cite></i>
```

This is a little bit dubious semantically, but it ensures that the title appears in italics for copy and paste into rich text documents. It is also consistent with what we do with quotation marks for titles. For both these reasons, we don’t just italicize with CSS for `cite`.

For works with quotation marks, we place the `cite` element inside the marks:

```HTML
“<cite>Thursday</cite>”
```

We could insert the quotation marks using CSS, but they wouldn’t appear in the DOM, nor would they work with copy and paste.

For titles with no styling, we just use the element by itself, because we removed the default styling earlier:

```HTML
<cite>gabl.ink</cite>
```

Embedding `cite` elements is also allowed:

```HTML
“<cite>‘<cite>Thursday</cite>’ title page</cite>”
```

In Markdown, we only use `i` and `cite` for italicized titles, since Markdown doesn’t usually support CSS and `_underscores_` usually create the `em` element.

## _The Chicago Manual of Style_ (_CMOS_)

gabl.ink mostly defers to _The Chicago Manual of Style_ (_CMOS_) as its default English style guide. This includes using American English conventions. Already&dash;written text, including quotations, generally does not need to be changed aside from minor typographical formatting and/or for accessibility.

### Exceptions and annotations to _CMOS_

* T.T.’s name is an initialism of his full name, so it would normally be written _TT_. However, I don’t like how that looks, so this is an exception. That’s basically the only reason.
  * When I restart _JoeRunner & Co._, I’ll make his name t.t., where _CMOS_ would allow the periods, although it would surely still make copyeditors groan for obvious reasons. Too bad, there’ll be an in&dash;universe reason for it so they can’t do anything about it. Also, I’m the copyeditor myself anyway.
* In cases where text formatting is not supported (`text`):
  * Italics for emphasis should use surrounding underscores. This is supported by the _Chicago Manual of Style_ Q&A.
  * Titles should be put in quotation marks. [This is supported by _CMOS_ Q&A, although another option mentioned is to use no markup at all.](https://www.chicagomanualofstyle.org/qanda/data/faq/topics/CapitalizationTitles/faq0085.html)
* _CMOS_ says that in cases of italicized titles within italicized titles, quotation marks should be used. [An example given by _CMOS_ Q&A](https://www.chicagomanualofstyle.org/qanda/data/faq/topics/CapitalizationTitles/faq0088.html) is _In Search of “The Stranger,”_ where the title _The Stranger_ is italicized on the book’s cover. (Unrelatedly, note the comma added before the closing quotation mark, which is annoying; this is how it was formatted in the Q&A in the context of a citation, where the period after the title was italicized when it is normally roman.)

  However, I don’t think it’s needed to do this _all_ the time. This is how I would intuitively think to do these examples:
  * _The Art of “Super Mario Odyssey”_ (art book)
  * _The Legend of Zelda: Breath of the Wild&nbsp;&ndash; Creating a Champion_ (art book; _Creating a Champion_ is clearly a subtitle here)
  * _Super Mario Advance&nbsp;4: Super Mario Bros.&nbsp;3_ (remake; not only a subtitle, but I’m less inclined to do it for fictional works)
  * _DuckTales Remastered_ (somewhat annoyingly, this is a remake!)

  idk, these are the only kinds of things I know about.

## Why program in shell? Not even a reasonable one, the standard POSIX shell?

im dumb

## CSS&dash;Generated Quotation Marks

### The `q` Element

<!-- markdownlint-disable-next-line MD036 -->
_Note: Somewhat outdated_

The `q` element represents an inline quotation. Most browsers insert quotation marks before and after its content. However, the marks do not appear in the DOM. The HTML spec says it is incorrect to use both quotation marks in HTML and `q`, but it _is_ correct to not use `q` at all and instead use the marks.

Since this is considered “okay,” I initially wanted to do this with the `cite` element for titles that use quotation marks, but there are a few problems:

* The types of quotation marks can be defined using the `quote` property in CSS, and it even handles nesting; a value of `"“" "”" "‘" "’"` will use the first two marks first and the last two inside those. However, while a third nested quote _should_ go back to the double marks, it instead stays on the single.
* In American English, periods and commas are usually put inside quotation marks when they end, e.g. `My favorite episode is “Pilot.”` However, it would not be semantically correct to write `<cite>Pilot.</cite>`, since the period is not part of the actual title. We also can’t add the period with CSS, since it is definitely semantically important, unlike the quotation marks which are considered styling. We could do something awkward like move the CSS quotation marks to the right and move the HTML period to the left, but this is inconsistent between fonts. We could insert a period and ending mark with CSS, and then add a period with a font size of zero after it, but at that point we’re just being silly.

For these reasons, we don’t use the `q` element at all, and we put the `cite` element inside HTML quotation marks but before the period, e.g. `My favorite episode is “<cite>Pilot</cite>.”` Since we do this with quotation marks, we also consider titles being italicized to be semantically important, and use both `i` and `cite`. While just using CSS would have pros if it worked better for this use case, putting them in the HTML also has many pros.

## Pronounciations

### French

_gabl.ink_: /ˈɡabœl dɔt ink/

## Localization data types

A localized JSON value must have at least one of the `text`, `html`, `id`, `printf`, or `equal` keys.

* `text`: Plain text (Unicode), with no rich formatting
* `html`: Should be valid HTML5 and XML
* `id`: Localized, but does not contain linguistic content (e.g. URLs, hashtags), mutually exclusive
* `printf`: Only used in `strings.json`, mutually exclusive
* `equal`: A language code with defined values to use, mutually exclusive

## Characters to use entities or escape sequences for

Several Unicode characters are invisible or easily confusable with other characters. Many languages allow the use of character entities or escape sequences to make these more obvious, or to allow data transfer in ASCII. We’re more concerned about the former.

The following characters are invisible, and should usually be escaped:

| Character   | Codepoint | Name                       | Decimal | HTML               | printf         | Control |
|-------------|-----------|----------------------------|---------|--------------------|----------------|---------|
| ]&#8;[      | U+0008    | BACKSPACE                  | 8       |                    | `\10`          | `\b`    |
| ]&Tab;[     | U+0009    | CHARACTER TABULATION       | 9       | `&Tab;`            | `\11`          | `\t`    |
| ]&NewLine;[ | U+000A    | LINE FEED                  | 10      | `&NewLine;`        | `\12`          | `\n`    |
| ]&#12;[     | U+000C    | FORM FEED                  | 12      |                    | `\14`          | `\f`    |
| ]&#13;[     | U+000D    | CARRIAGE RETURN            | 13      |                    | `\15`          | `\r`    |
| ] [         | U+00A0    | NO-BREAK SPACE             | 160     | `&nbsp;`           | `\302\240`     |         |
| ]­[          | U+00AD    | SOFT HYPHEN                | 173     | `&shy;`            | `\302\255`     |         |
| ] [         | U+2000    | EN QUAD                    | 8192    |                    | `\342\200\200` |         |
| ] [         | U+2001    | EM QUAD                    | 8193    |                    | `\342\200\201` |         |
| ] [         | U+2002    | EN SPACE                   | 8194    | `&ensp;`           | `\342\200\202` |         |
| ] [         | U+2003    | EM SPACE                   | 8195    | `&emsp;`           | `\342\200\203` |         |
| ] [         | U+2004    | THREE-PER-EM SPACE         | 8196    | `&emsp13;`         | `\342\200\204` |         |
| ] [         | U+2005    | FOUR-PER-EM SPACE          | 8197    | `&emsp14;`         | `\342\200\205` |         |
| ] [         | U+2006    | SIX-PER-EM SPACE           | 8198    |                    | `\342\200\206` |         |
| ] [         | U+2007    | FIGURE SPACE               | 8199    | `&numsp;`          | `\342\200\207` |         |
| ] [         | U+2008    | PUNCTUATION SPACE          | 8200    | `&puncsp;`         | `\342\200\210` |         |
| ] [         | U+2009    | THIN SPACE                 | 8201    | `&thinsp;`         | `\342\200\211` |         |
| ] [         | U+200A    | HAIR SPACE                 | 8202    | `&hairsp;`         | `\342\200\212` |         |
| ]​[          | U+200B    | ZERO WIDTH SPACE           | 8203    | `&ZeroWidthSpace;` | `\342\200\213` |         |
| ]‌[          | U+200C    | ZERO WIDTH NON-JOINER      | 8204    | `&zwnj;`           | `\342\200\214` |         |
| ]‍[          | U+200D    | ZERO WIDTH JOINER          | 8205    | `&zwj;`            | `\342\200\215` |         |
| ]‎[          | U+200E    | LEFT-TO-RIGHT MARK         | 8206    | `&lrm;`            | `\342\200\216` |         |
| ]‏[          | U+200F    | RIGHT-TO-LEFT MARK         | 8207    | `&rlm;`            | `\342\200\217` |         |
| ]‪[          | U+202A    | LEFT-TO-RIGHT EMBEDDING    | 8234    |                    | `\342\200\252` |         |
| ]‫[          | U+202B    | RIGHT-TO-LEFT EMBEDDING    | 8235    |                    | `\342\200\253` |         |
| ]‬[          | U+202C    | POP DIRECTIONAL FORMATTING | 8236    |                    | `\342\200\254` |         |
| ]‭[          | U+202D    | LEFT-TO-RIGHT OVERRIDE     | 8237    |                    | `\342\200\255` |         |
| ]‮[          | U+202E    | RIGHT-TO-LEFT OVERRIDE     | 8238    |                    | `\342\200\256` |         |
| ] [         | U+202F    | NARROW NO-BREAK SPACE      | 8239    |                    | `\342\200\257` |         |
| ]⁠[          | U+2060    | WORD JOINER                | 8288    | `&NoBreak;`        | `\342\206\200` |         |
| ]⁦[          | U+2066    | LEFT-TO-RIGHT ISOLATE      | 8294    |                    | `\342\201\246` |         |
| ]⁧[          | U+2067    | RIGHT-TO-LEFT ISOLATE      | 8295    |                    | `\342\201\247` |         |
| ]︀[          | U+FE00    | VARIATION SELECTOR-1       | 65024   |                    | `\357\270\200` |         |
| ]︁[          | U+FE01    | VARIATION SELECTOR-2       | 65025   |                    | `\357\270\201` |         |
| ]︂[          | U+FE02    | VARIATION SELECTOR-3       | 65026   |                    | `\357\270\202` |         |
| ]︃[          | U+FE03    | VARIATION SELECTOR-4       | 65027   |                    | `\357\270\203` |         |
| ]︄[          | U+FE04    | VARIATION SELECTOR-5       | 65028   |                    | `\357\270\204` |         |
| ]︅[          | U+FE05    | VARIATION SELECTOR-6       | 65029   |                    | `\357\270\205` |         |
| ]︆[          | U+FE06    | VARIATION SELECTOR-7       | 65030   |                    | `\357\270\206` |         |
| ]︇[          | U+FE07    | VARIATION SELECTOR-8       | 65031   |                    | `\357\270\207` |         |
| ]︈[          | U+FE08    | VARIATION SELECTOR-9       | 65032   |                    | `\357\270\210` |         |
| ]︉[          | U+FE09    | VARIATION SELECTOR-10      | 65033   |                    | `\357\270\211` |         |
| ]︊[          | U+FE0A    | VARIATION SELECTOR-11      | 65034   |                    | `\357\270\212` |         |
| ]︋[          | U+FE0B    | VARIATION SELECTOR-12      | 65035   |                    | `\357\270\213` |         |
| ]︌[          | U+FE0C    | VARIATION SELECTOR-13      | 65036   |                    | `\357\270\214` |         |
| ]︍[          | U+FE0D    | VARIATION SELECTOR-14      | 65037   |                    | `\357\270\215` |         |
| ]︎[          | U+FE0E    | VARIATION SELECTOR-15      | 65038   |                    | `\357\270\216` |         |
| ]️[          | U+FE0F    | VARIATION SELECTOR-16      | 65039   |                    | `\357\270\217` |         |

These characters may be confused with more common characters, in either proportional or monospace fonts; they are not required to be escaped:

| Character | Codepoint | Name                        | Decimal | HTML       |
|-----------|-----------|-----------------------------|---------|------------|
| ‐         | U+2010    | HYPHEN                      | 8208    | `&dash;`   |
| ‑         | U+2011    | NON-BREAKING HYPHEN         | 8209    |            |
| ‒         | U+2012    | FIGURE DASH                 | 8210    |            |
| –         | U+2013    | EN DASH                     | 8211    | `&ndash;`  |
| —         | U+2014    | EM DASH                     | 8212    | `&mdash;`  |
| ―         | U+2015    | HORIZONTAL BAR              | 8213    | `&horbar;` |
| ‘         | U+2018    | LEFT SINGLE QUOTATION MARK  | 8216    |            |
| ’         | U+2019    | RIGHT SINGLE QUOTATION MARK | 8217    |            |
| “         | U+201C    | LEFT DOUBLE QUOTATION MARK  | 8220    |            |
| ”         | U+201D    | RIGHT DOUBLE QUOTATION MARK | 8221    |            |
| …         | U+2026    | HORIZONTAL ELLIPSIS         | 8226    | `&hellip;` |
| −         | U+2212    | MINUS SIGN                  | 8722    | `&minus;`  |

The following ASCII characters may need to be escaped for technical reasons, depending on context:

| Character | Codepoint | Name              | HTML/XML |
|-----------|-----------|-------------------|----------|
| "         | U+0022    | QUOTATION MARK    | `&quot;` |
| &         | U+0026    | AMPERSAND         | `&amp;`  |
| '         | U+0027    | APOSTROPHE        | `&apos;` |
| <         | U+003C    | LESS-THAN SIGN    | `&lt;`   |
| >         | U+003E    | GREATER-THAN SIGN | `&gt;`   |

### HTML/XML

All HTML in gabl.ink should also be valid XML (XHTML). Named character entities (e.g. `&nbsp;` [<code>&nbsp;</code>]) cannot be used in XML, aside from `&amp;` (<code>&</code>), `&apos;` (`'`), `&gt;` (`>`), `&lt;` (`<`), and `&quot;` (`"`), which are included to guarantee printing all characters is possible. These should be used sparingly, however:

* `&amp;` is only necessary if the content after it could be interpreted as a character reference (i.e. followed by `[A-Za-z#]`).
* `&apos;` is only necessary inside single quotes wrapping an attribute.
* `&gt;` is only necessary if a literal `<` precedes it outside an attribute value.
* `&lt;` is only necessary outside an attribute value.

Some of those aren’t even fully true. Whatever. Point is, if it displays correctly and validates as HTML and XML, it’s fine.

Numeric character entities are supported in XML (e.g. `&#x00a0;`/`&#160;`). However, for simplicity and file size, generated HTML pages should use the actual characters instead of entities.

### CSS

Example: for U+00A0 NO-BREAK SPACE, use `\a0` or `\00a0`. If the escape is followed by `[A-Za-z0-9]`, use <code>\a0 </code>. The space will be interpreted as part of the escape. There’s no real reason to use the alternate syntax `\0000a0`, which never requires a space but is always longer. Escapes like `\n` are not supported.

### JSON

Example: for U+00A0 NO-BREAK SPACE, use `\u00a0`. `jq -r` will interpret this and print the actual character. Escapes like `\n` are supported.

### Markdown

You may use character entities from the HTML5 Living Standard. Prefer terminating with semicolons, even if they are optional. If an entity is not predefined, use a decimal entity (e.g. `&#160;`).

### Shell

Example: for U+00A0 NO-BREAK SPACE, use `\302\240`. POSIX does not define escape sequences for special characters without extensions, _except_ in specific utilities (most notably printf), where arbitrary byte sequences can be written in octal format. Leading zeros can be omitted, but not if the character after is a digit. Escapes like `\n` are supported and preferred.

### WebVTT

WebVTT supports HTML5 character entities in cues.

## Filename requirements

_All_ filenames must:

* Contain only the characters `[A-Za-z0-9._-]` (POSIX Portable Filename Character Set)
* Not start with a hyphen&dash;minus (`-`) (POSIX Portable Filename)
* Not end with a period (`.`) (Windows)
* Not differ from another filename solely by case (Windows)
* Not be one of the following (case insensitive), nor start with any of the following plus a period: `AUX CON NUL PRN COM[0-9] LPT[0-9]` (Windows)

The maximum length is defined as 255&nbsp;bytes, although it could and probably should be lower. 255 is the maximum for most Unix-like systems. The limit on Windows is 260. Some old versions of `tar` limit lengths inside tarballs to 99. POSIX says portable filenames should be 14&nbsp;bytes or less. That limit is probably achievable for repository files. Filenames for downloads are less restrictive.

Must match regex (BRE): `^[A-Za-z0-9._-]\{1,14\}$`\
Must not match regex: `^\(-.*\)|\(.*\.\)|\(\([Aa][Uu][Xx]|[Cc][Oo][Nn]|[Nn][Uu][Ll]|[Pp][Rr][Nn]|[Cc][Oo][Mm][0-9]|[Ll][Pp][Tt][0-9]\)\.\{0,1\}.*\)$`

## Character name formatting

For items with type `character`, `.name.format` is special. It overrides how the character’s name will be presented on their index page. Below is a table of the defaults.

| Defined values                 | `en-US`/`mul`         | `fr`                                |
|--------------------------------|-----------------------|-------------------------------------|
| `label`                        | `%label`              |                                     |
| `label` and `given` or `sur`   | `%label`              |                                     |
| `given` and `sur` and? `label` | `%given %sur`         |                                     |
| `given` and `sur` and `nick`   | `%given “%nick” %sur` | `%given « %nick » %sur`             |
| `label` and `nick`             | `%label`              |                                     |
| `nick`                         | `%nick`               |                                     |
| `given` and `nick`             | `%given (%nick)`      |                                     |

## ID requirements, RFC-style

### List

1. IDs SHOULD contain only the characters `A`–`Z`, `a`–`z`, `0`–`9`, `-`, and `_`.
2. IDs MUST NOT contain the characters `/` or `\`.
3. IDs SHOULD NOT start with a period (`.`).
4. IDs SHOULD NOT end with a period (`.`).
5. IDs MUST NOT be `.` or `..`.

### Rationale

_This section is informative._

1. These are the characters in the POSIX Portable Filename Character Set. This ensures that all filesystems can store the filenames. However, almost all realistic uses support most Unicode characters.
2. These are path separators on Unix and Unix-like systems and Windows, respectively, causing technical issues when resolving paths.
3. This hides files on Unix and Unix-like systems, which is likely not wanted.
4. This can cause various technical issues on Windows systems.
5. These stand for the current and parent directories, respectively, on all major systems.
