# Size conversion tables

Six independent tables, one per garment category. Used by step 3 of the procedure. Do not use one
category's table to size another — a bust-based EU 40 and a chest-based EU 40 are different
garments' worth of fabric, and a trouser "EU 50" is on a third scale again.

Four of these tables have a genuine ambiguity in them, marked **AMBIGUOUS** below. Where a table
says that, do not silently pick one convention: state in the output which convention was assumed and
how the user can check which one their retailer uses.

Every band in this file is a body measurement, not a garment measurement, unless the row says
otherwise. Retailer charts vary by two to four centimetres around these midpoints, which is a third
of a size — when a brand publishes its own cm figures, those win over this file.

## Contents

- Women's tops and dresses (bust-based) — **AMBIGUOUS**: what "EU" means, and the JP ladder
- Men's dress shirts (collar-based) — **AMBIGUOUS**: EU 40 and EU 45
- Men's jackets, suits and casual tops (chest-based)
- Trousers, men's (waist-based) — **AMBIGUOUS**: three competing label systems
- Trousers, women's (waist-based) — **AMBIGUOUS**: German charts run one size below US charts
- Shoes (foot-length-based), men's and women's — **AMBIGUOUS**: the US offset

## Women's tops and dresses (bust-based)

The three continental systems are all derived from the same bust measurement in cm, by three
different formulas:

- **IT** = bust / 2
- **FR** = bust / 2 - 4
- **DE** = bust / 2 - 6

So for one body, **IT = FR + 4 = DE + 6**. An 88 cm bust is a DE 38, a FR 40 and an IT 44.
(Formulas: Wikipedia, *Clothing sizes*. Corroborated row-for-row by sizeguide.net and kiwisizing,
both of which give US 8 = UK 12 = DE 38 = FR 40 = IT 44.)

**AMBIGUOUS — "EU" is not one number.** Some retailers print the German number under an "EU"
heading; others print the French/Spanish number under the same heading. How to tell which one you
are looking at:

- If the chart shows **EU 38 = UK 12**, the EU column is the **German** number. Use it as-is.
- If the chart shows **EU 40 = UK 12**, the EU column is the **French/Spanish** number. Read the FR
  column of the table below, not the DE column. Zara's published chart does exactly this: it pairs
  its 40 with UK 12 and its 36 with UK 8, two numbers above the German ladder.
- If the chart gives only "EU" and a bust in cm, apply the formulas above to see which one it fits.

The table below uses **DE** as the EU column, because that is the standards-derived number, and
gives FR separately.

**AMBIGUOUS — the JP column is not on the same ladder as the others.** Japanese women's wear uses
the JIS L 4005 号 (gō) numbers, whose nominal busts step **3 cm**: 3 = 74, 5 = 77, 7 = 80, 9 = 83,
11 = 86, 13 = 89, 15 = 92, 17 = 96, 19 = 100 (JIS L 4005:2001 Table 2.3, A body type, 158 cm
height). The continental ladders step 4 cm. The two cannot stay aligned, so **there is no
arithmetic shortcut from DE to JP** — any rule of the form "JP = DE - 25" drifts a full step within
three rows. The JP column below shows the 号 whose nominal bust falls inside that row's band; where
two fall inside, both are shown.

**Take JP from the bust in cm, not from the row.** Pick the 号 whose nominal bust is nearest the
measured value, and say so. A bust of 91 cm sits in the DE 38 band but is nearest JIS 15 (92 cm),
not the 13 the band contains. Many retailer conversion charts paper over this by printing JP 13
against US 8; if the retailer publishes cm, use the cm.

| Bust (cm) | Bust (in) | US | UK | EU (DE) | FR | IT | JP (JIS 号) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 72-75 | 28.5-29.5 | 0 | 4 | 30 | 32 | 36 | 3 |
| 76-79 | 30-31 | 2 | 6 | 32 | 34 | 38 | 5 |
| 80-83 | 31.5-32.5 | 4 | 8 | 34 | 36 | 40 | 7-9 |
| 84-87 | 33-34.5 | 6 | 10 | 36 | 38 | 42 | 11 |
| 88-91 | 34.5-36 | 8 | 12 | 38 | 40 | 44 | 13 |
| 92-95 | 36-37.5 | 10 | 14 | 40 | 42 | 46 | 15 |
| 96-99 | 38-39 | 12 | 16 | 42 | 44 | 48 | 17 |
| 100-103 | 39.5-40.5 | 14 | 18 | 44 | 46 | 50 | 19 |
| 104-107 | 41-42 | 16 | 20 | 46 | 48 | 52 | (21) |
| 108-111 | 42.5-43.5 | 18 | 22 | 48 | 50 | 54 | (23) |
| 112-115 | 44-45.5 | 20 | 24 | 50 | 52 | 56 | (25) |

Quick rules within this table: **US = DE - 30**, **UK = DE - 26**, **UK = US + 4**, **FR = DE + 2**,
**IT = DE + 6**. There is no quick rule for JP.

The bracketed JP numbers are outside JIS L 4005, which defines the A-body ladder only to 19 (bust
100 cm). Japanese retailers continue 21, 23 and 25 informally and do not agree on the busts behind
them — treat those three rows as unverified and send the user to the retailer's cm chart.

US charts run 0-3 cm larger than the formula at the small end of the range (vanity sizing), so at
US 0-4 treat the bust band as approximate and prefer the retailer's own chart.

## Men's dress shirts (collar-based)

A dress shirt's number is the neck circumference, not the chest — do not read it against the
chest-based table below. **The EU number is the neck measurement in cm**, so the conversion is a
unit change, not a size change: a 41 cm neck is an EU 41 by definition.

The table is therefore built cm-first, because that is the side with no ambiguity. **The rounding
rule, applied uniformly to every row: convert the cm figure to inches and round to the nearest half
inch.** No other tie-break is used anywhere in this table.

| EU (= neck cm) | Neck (in), exact | US/UK size |
| --- | --- | --- |
| 36 | 14.2 | 14 |
| 37 | 14.6 | 14.5 |
| 38 | 15.0 | 15 |
| 39 | 15.4 | 15.5 |
| 40 | 15.7 | 15.5 or 16 |
| 41 | 16.1 | 16 |
| 42 | 16.5 | 16.5 |
| 43 | 16.9 | 17 |
| 44 | 17.3 | 17.5 |
| 45 | 17.7 | 17.5 or 18 |
| 46 | 18.1 | 18 |

**AMBIGUOUS — EU 40 and EU 45 are the two rows published charts disagree on**, and the arithmetic
says why: 40 cm is 15.75 in, an exact tie between 15.5 and 16, and 45 cm is 17.72 in, within 0.03 in
of the tie between 17.5 and 18. Every other row rounds cleanly. So:

- Le Chemiseur charts 40 as 15.5, 45 as 17.5 and 46 as 18.
- sizeguide.net and size.ly skip 40 and 45 entirely and chart 16 as 41 and 18 as 45.
- German shirt retailers commonly ladder one cm per half inch from 37 = 14.5, which puts 16 at 40
  and 18 at 44.

Going the other way, from inches into cm, is not ambiguous: multiply by 2.54 and round to the
nearest whole cm sold. An 18 in neck is 45.7 cm, so **order the 46**; a 45 will be tight, whatever a
US-facing conversion chart prints. Tell the user this rather than picking silently.

If a shirt is only labelled with an alpha size (S/M/L), it was cut on the chest-based block below,
not this one; ask which label is on the tag before converting, since the two systems are not
interchangeable at the same letter.

## Men's jackets, suits and casual tops (chest-based)

US and UK jacket sizes share the same number, and both are the chest in inches. **EU = US/UK + 10**;
**JP = US/UK + 2**. (Confirmed row-for-row by size.ly and wearview men's international charts, and
independently by Uniqlo's own men's chart, which pairs UK 38 with EU 48.) Letter sizes map onto the
same chest bands. A suit is sold under the jacket number in every one of these systems.

| Chest (cm) | Chest (in) | Letter | US/UK | EU | JP |
| --- | --- | --- | --- | --- | --- |
| 86 | 34 | XS | 34 | 44 | 36 |
| 91 | 36 | S | 36 | 46 | 38 |
| 96 | 38 | M | 38 | 48 | 40 |
| 102 | 40 | M/L | 40 | 50 | 42 |
| 107 | 42 | L | 42 | 52 | 44 |
| 112 | 44 | XL | 44 | 54 | 46 |
| 117 | 46 | XXL | 46 | 56 | 48 |
| 122 | 48 | XXXL | 48 | 58 | 50 |

The cm column is the chest inch value converted, rounded to the nearest cm. Letter mappings are the
common retail pairing, not a standard, and brands move them by one step freely — prefer the number.

**Suit trousers are not on this scale.** A suit sold as a 50 has a jacket cut for a 40 in chest and
trousers cut some number of inches smaller at the waist; that gap is the **drop**. Drop 6 (chest
minus 6 in at the waist) is the classic cut, drop 7 and 8 are the slimmer Italian ones. When a user
gives a suit size, the trouser waist that comes with it depends on the drop the maker used, so do
not convert a suit number into a trouser waist without asking which drop, or reading the maker's
chart.

## Trousers, men's (waist-based)

**AMBIGUOUS — European trousers are sold under three different label systems, and only the
magnitude of the number tells you which one.** Never convert a men's trouser size without saying
which system was assumed.

1. **Continental numbered ("Konfektionsgröße", numbers roughly 42-62).** The number is *not* the
   waist in either unit. **EU = waist in cm / 2 + 6.**
2. **Waist in centimetres (numbers roughly 70-115).** The number *is* the waist in cm, as sold by
   many German and French brands and most European workwear. No arithmetic needed.
3. **Waist in inches (numbers roughly 28-44).** The US/UK convention, also used across Europe on
   jeans as W/L.

**How to tell which one you have:** read the magnitude. 28-44 is inches; 42-62 is the continental
number; 70-115 is centimetres. The systems overlap only at 42-44, where the retailer's own cm figure
resolves it — a "44" charted at a 76 cm waist is the continental number, a "44" charted at 112 cm is
inches.

| Waist (cm) | Waist (in), exact | Continental numbered | Waist-cm label |
| --- | --- | --- | --- |
| 70-73 | 27.5-28.5 | 42 | 70-73 |
| 74-77 | 29-30 | 44 | 74-77 |
| 78-81 | 30.5-32 | 46 | 78-81 |
| 82-85 | 32.5-33.5 | 48 | 82-85 |
| 86-89 | 34-35 | 50 | 86-89 |
| 90-93 | 35.5-36.5 | 52 | 90-93 |
| 94-97 | 37-38 | 54 | 94-97 |
| 98-101 | 38.5-40 | 56 | 98-101 |
| 102-105 | 40-41.5 | 58 | 102-105 |
| 106-109 | 41.5-43 | 60 | 106-109 |
| 110-113 | 43.5-44.5 | 62 | 110-113 |

**Do not use the "EU = waist inches + 16" shortcut that US-facing charts publish.** size.ly and
blitzresults both print US 30 = EU 46 and US 32 = EU 48. European retailers' own cm charts do not
agree: Varusteleka puts EU 46 at an 80 cm waist (about 31.5 in) and EU 48 at 84 cm, and
blitzrechner's German chart puts EU 46 at 78-81 cm. The + 16 rule happens to land correctly around
US 34-38 and runs a **full size high** below that. The cm ladder above is the one three European
retailer charts agree on, so it is the one this file uses.

The residual spread between those three sources is about one half-step: Strauss's workwear chart
runs roughly 3 cm above the table (its 46 is 82-84 cm), Varusteleka and blitzrechner sit on it.
Treat any single row as plus or minus one number.

**A jeans "W" number is not the body waist.** It is a garment waistband measured where the jeans
sit, and published charts pair it well below the arithmetic inch conversion, increasingly so at
larger sizes — blitzrechner pairs EU 56 with W36 where the arithmetic gives about W39. Never convert
a body waist straight into a W label; convert into the continental or cm system and let the
retailer's own W chart do the last step.

**French-numbered trousers are a fourth system and sources disagree on it** — at an 86 cm waist,
published French charts give both 44 and 46. If a chart is explicitly French, do not convert; use
that retailer's own cm figures.

## Trousers, women's (waist-based)

Women's trousers carry the same numbers as the women's tops/dresses table above, but the anchor is
the waist and hip, not the bust. The table below is the German ladder, taken from BAUR's published
women's trouser chart and consistent with the tops table on the same body: a DE 38 woman is bust 88,
waist about 72, hip about 96.

| Waist (cm) | Hip (cm) | Waist (in) | US | UK | EU (DE) | FR | IT |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 58-60 | 80-83 | 23-23.5 | 0 | 4 | 30 | 32 | 36 |
| 61-63 | 84-87 | 24-25 | 2 | 6 | 32 | 34 | 38 |
| 64-66 | 88-91 | 25-26 | 4 | 8 | 34 | 36 | 40 |
| 67-70 | 92-95 | 26.5-27.5 | 6 | 10 | 36 | 38 | 42 |
| 71-74 | 96-98 | 28-29 | 8 | 12 | 38 | 40 | 44 |
| 75-78 | 99-101 | 29.5-30.5 | 10 | 14 | 40 | 42 | 46 |
| 79-82 | 102-104 | 31-32 | 12 | 16 | 42 | 44 | 48 |
| 83-87 | 105-108 | 32.5-34.5 | 14 | 18 | 44 | 46 | 50 |
| 88-93 | 109-112 | 34.5-36.5 | 16 | 20 | 46 | 48 | 52 |
| 94-99 | 113-116 | 37-39 | 18 | 22 | 48 | 50 | 54 |

**AMBIGUOUS — German and Anglo-American charts differ by a full size on the waist.** BAUR's German
chart calls a 76 cm waist a DE 40. blitzresults' UK-facing chart calls the same 76 cm waist a UK 12
/ EU 38 — one number lower, because American and British women's numbers have absorbed decades of
vanity sizing while the German ladder has not. Both are in print. How to tell which one a retailer
uses:

- If the chart pairs its EU 38 with a waist near **72 cm**, it is the German ladder — use the table
  above as-is.
- If it pairs EU 38 with a waist near **76 cm**, it is the Anglo-American ladder — its EU column
  runs one number below this table, so add one step before comparing.
- **Prefer the hip column when the two disagree.** Bottoms fit on the hip, hip figures vary far less
  between charts than waist figures, and a hip measurement will usually resolve the conflict.

The "is EU the German or the French number" ambiguity from the tops table applies here too. Use the
same test.

## Shoes (foot-length-based)

**EU shoe numbering is not unisex in practice.** The same foot length is about one EU size lower on
a women's last than on a men's last — a 25.4 cm foot is a women's EU 40 but a men's EU 41. Ask which
gender's shoe is being bought before converting; guessing costs a full size. UK numbering *is*
effectively continuous across both, which is why UK is the safer bridge between the two tables.

JP and Mondopoint state foot length in cm directly and are the most reliable number when available
— if the user has a JP or Mondopoint size from a well-fitting shoe, treat it as the anchor rather
than converting into it.

Both tables below are the agreed rows of two independent retailer charts (Foot Locker UK and Grivet
Outdoors), which match each other size-for-size and centimetre-for-centimetre. Rows on which the two
charts straddle two EU numbers have been left out rather than forced to a whole size.

### Men's

| Foot length (cm) | EU | UK | US men's | JP / Mondopoint |
| --- | --- | --- | --- | --- |
| 23.1 | 38 | 5 | 5.5 | 23 |
| 23.5 | 39 | 5.5 | 6 | 23.5 |
| 24.4 | 40 | 6.5 | 7 | 24.5 |
| 25.4 | 41 | 7.5 | 8 | 25.5 |
| 26.0 | 42 | 8.5 | 9 | 26 |
| 27.0 | 43 | 9.5 | 10 | 27 |
| 27.9 | 44 | 10.5 | 11 | 28 |
| 28.6 | 45 | 11.5 | 12 | 28.5 |
| 29.4 | 46 | 12.5 | 13 | 29.5 |

### Women's

| Foot length (cm) | EU | UK | US women's | JP / Mondopoint |
| --- | --- | --- | --- | --- |
| 20.8 | 35 | 2 | 4 | 21 |
| 22.2 | 36 | 3.5 | 5.5 | 22 |
| 23.0 | 37 | 4.5 | 6.5 | 23 |
| 23.8 | 38 | 5.5 | 7.5 | 24 |
| 24.6 | 39 | 6.5 | 8.5 | 24.5 |
| 25.4 | 40 | 7.5 | 9.5 | 25.5 |
| 26.2 | 41 | 8.5 | 10.5 | 26 |
| 27.1 | 42 | 9.5 | 11.5 | 27 |
| 28.0 | 43 | 10.5 | 12.5 | 28 |

Both tables hold one step per EU number: UK rises 1 per EU number, US rises with it. A **27.6 cm**
foot is not an EU 43 — both source charts put it on the straddle row between 42 and 43, at UK 10 /
US women's 12. Report a straddle as a straddle.

### AMBIGUOUS — the US-to-UK offset

The tables above use the offsets that the major retailer conversion charts use: **US men's = UK +
0.5** and **US women's = UK + 2**. Brands genuinely split on this, and the gap is up to a full size.
Per-brand offsets below are from Achilles Heel's brand-by-brand running-shoe table, cross-checked
against Nike's own chart:

- **US men's = UK + 0.5**: adidas, Hoka, On, Salomon, and most retailer conversion charts.
- **US men's = UK + 1**: Nike, ASICS, Brooks, Saucony, and the traditional Brannock/dress-shoe
  convention. Nike's own chart gives US 8 = UK 7 = EU 41 = 26 cm, which is + 1, not + 0.5 — do not
  file Nike with adidas here. Wikipedia's barleycorn formulas also give + 1
  (UK = 3L/25.4 - 23, US men's = 3L/25.4 - 22).
- **US women's = UK + 1.5**: adidas, Hoka, Salomon.
- **US women's = UK + 2**: ASICS, Brooks, On, Saucony.
- **US women's = UK + 2.5**: Nike.

So when converting *into* a US size, say which offset was used, and say that a Nike or ASICS US size
will read half a size larger than an adidas one for the same foot. When a brand is named, prefer
that brand's own chart over this table.

A foot length that falls between two rows should round to the longer row for anything without
stretch (leather dress shoes, structured boots) and to the nearer row for trainers and anything with
a knit or stretch upper. Measure both feet; most people have one foot slightly longer, and the
longer one sets the size.

## Sources

- JIS L 4005:2001, *Sizing systems for women's garments*, Table 2.3 (A body type, 158 cm) — the 号
  ladder and its nominal busts: https://kikakurui.com/l/L4005-2001-01.html
- Kaken Test Center summary of JIS L 4005 single-size designations:
  https://www.kaken.or.jp/learn/detail/63
- Wikipedia, *Clothing sizes* — IT/FR/DE bust formulas and the US/UK/DE/FR/IT comparison table:
  https://en.wikipedia.org/wiki/Clothing_sizes
- Wikipedia, *Shoe size* — Paris point, barleycorn and Mondopoint formulas:
  https://en.wikipedia.org/wiki/Shoe_size
- sizeguide.net women's international conversion chart:
  https://www.sizeguide.net/womens-clothing-sizes-international-conversion-chart.html
- sizeguide.net men's shirt sizes:
  https://www.sizeguide.net/shirt-sizes-mens.html
- Kiwi Sizing women's international conversion chart:
  https://kiwisizing.com/blog/size-conversion-chart-womens-clothing/
- Le Chemiseur men's shirt collar chart (FR cm against US/UK inches):
  https://lechemiseur.fr/en/shirt-size-chart
- Foot Locker UK, EU/UK/US shoe size guide with foot length in cm:
  https://www.footlocker.co.uk/en/inspiration/a/eu-uk-us-shoe-size-guide.html
- Grivet Outdoors shoe size chart:
  https://www.grivetoutdoors.com/pages/shoe-size-chart
- Achilles Heel per-brand running shoe conversion table:
  https://www.achillesheel.co.uk/pages/shoe-size-conversion-chart
- Nike UK men's footwear size chart: https://www.nike.com/gb/size-fit/mens-footwear
- size.ly men's international size conversion chart (shirts, jackets):
  https://www.size.ly/conversion-charts/mens-international-size-conversion-chart
- wearview men's international size conversion chart (independent corroboration of the jacket
  ladder): https://www.wearview.co/conversion-charts/mens-international-size-conversion-chart
- Varusteleka Europe trousers size chart (continental numbers against waist in cm):
  https://www.varusteleka.com/en/articles/europe-trousers-size-chart/365
- blitzrechner German men's trouser chart (Konfektionsgröße against waist in cm and jeans W):
  https://www.blitzrechner.de/hosengroesse/
- Strauss workwear clothing size table (continental numbers against waist in cm):
  https://www.strauss.com/uk/en/Size_table/Clothing
- BAUR women's trouser size chart (German ladder, waist and hip in cm):
  https://www.baur.de/magazin/hosen-groessentabelle
- blitzresults women's trouser sizes (the Anglo-American ladder, one step below BAUR):
  https://www.blitzresults.com/gb/trouser-sizes/
- blitzresults European sizes (the "waist inches + 16" shortcut this file rejects):
  https://www.blitzresults.com/en/european-sizes/
</content>
</invoke>
