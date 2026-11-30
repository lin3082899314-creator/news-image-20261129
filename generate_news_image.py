#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page as a 1024x1024 PNG.

One newspaper page: masthead, two lead stories, 22 regional stories in
four columns, an "Also today" strip and a sources footer. The story data
is embedded below; the program is deterministic (no network, no random
numbers, no timestamps), so repeated runs write byte-identical files.

Fonts are loaded from the fonts/ directory next to this script.
Run:  python3 generate_news_image.py   (writes entry.png next to itself)
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE_W, PAGE_H = 1024, 1024

PAPER = (251, 250, 244)      # warm newsprint
INK = (17, 17, 17)           # near-black text
SOFT = (74, 74, 74)          # grey body text
ACCENT = (139, 26, 26)       # dark-red rules and labels
RULE = (120, 120, 116)       # light rule grey
MARGIN = 29


def font(name, size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)


F_TITLE = lambda: font("DejaVuSans-Bold.ttf", 54)
F_DATE = lambda: font("DejaVuSans-Bold.ttf", 16)
F_KICK = lambda: font("DejaVuSans-Bold.ttf", 11)
F_LEAD_HEAD = lambda: font("DejaVuSans-Bold.ttf", 22)
F_LEAD_BODY = lambda: font("DejaVuSans.ttf", 13)
F_REGION = lambda: font("DejaVuSans-Bold.ttf", 13)
F_HEAD = lambda: font("DejaVuSans-Bold.ttf", 13)
F_BODY = lambda: font("DejaVuSans.ttf", 11)
F_ALSO_HEAD = lambda: font("DejaVuSans-Bold.ttf", 11)
F_ALSO_BODY = lambda: font("DejaVuSans.ttf", 10)
F_FOOT = lambda: font("DejaVuSans.ttf", 9)


# ---------------------------------------------------------------- stories
LEADS = [
    {
        "kicker": "SPAIN DECIDES",
        "headline": "Spain turns right as PP and Vox win a majority",
        "body": (
            "Provisional count: PP 133, PSOE 115, Vox 52. With Navarre ally UPN "
            "the right bloc holds 187 of 350 seats, above the 176 needed. "
            "S\u00e1nchez conceded on Sunday night, ending eight years in office; "
            "Feij\u00f3o is set to lead the next government with Vox support \u2014 "
            "the far right's first share of national government since Franco. "
            "Turnout near 80%, a record."
        ),
    },
    {
        "kicker": "TAIWAN VOTES",
        "headline": "Taiwan votes: DPP gains ground, KMT holds Taipei",
        "body": (
            "The DPP flipped six executive seats \u2014 Taichung, Hsinchu County, "
            "Changhua, Yunlin, Chiayi City and Yilan \u2014 while the KMT won 11 "
            "of 22 executives and kept Taipei, New Taipei and Taoyuan. The DPP "
            "led council seats in the six big cities, 166 to 157. The "
            "nuclear-power referendum passed."
        ),
    },
]

# (region, [(headline, body), ...]) — four columns, in reading order.
COLUMNS = [
    ("NORTH AMERICA", [
        ("El Ni\u00f1o floods kill 34 in Ecuador",
         "Heavy rain swamped coastal Ecuador and northern Peru; 34 dead "
         "in Ecuador."),
        ("Costa Rica bars UN rapporteur Albanese",
         "Denied entry over her Israel remarks; she landed in Mexico "
         "instead."),
        ("Amazon workers strike in 20 countries",
         "Employees protest in a global labour strike spanning 20 countries."),
        ("Truck left hanging between overpasses",
         "A semi jackknifed on an Ohio highway and ended up hanging "
         "in mid-air."),
        ("Bangladesh garment workers protest",
         "Garment workers took to the streets in Bangladesh."),
    ]),
    ("EUROPE", [
        ("US forces down six drones over UK base",
         "Six drones downed over a British base; a possible Iran link "
         "is probed."),
        ("Zelenskyy offers front-line ceasefire",
         "Kyiv will stop fighting where the armies stand and turn to "
         "diplomacy."),
        ("Russia claims 1,017 drones shot down",
         "Moscow says it downed 1,017 drones overnight, the second "
         "night over 1,000."),
        ("Thousands rally in Tbilisi for Europe",
         "Thousands marched in Georgia's capital backing the "
         "pro-European course."),
        ("Russian sabotage in Europe up 16%",
         "A new report finds Russian sabotage activity across Europe "
         "rose 16%."),
    ]),
    ("MIDDLE EAST", [
        ("Pakistan to send troops to Saudi Arabia",
         "Islamabad will send troops to defend the kingdom against "
         "the Houthis."),
        ("Iran \u2018used Starlink\u2019 to hit US forces",
         "Iran used Starlink in operations against US personnel, The "
         "Guardian says."),
        ("Eight Palestinians killed in Gaza",
         "Eight people were killed and many wounded in Israeli attacks "
         "in Gaza."),
        ("Iraq jails seven French ISIS members",
         "Seven French members of ISIS were sentenced to life in prison "
         "in Iraq."),
        ("Eight nations urge Palestinian elections",
         "Canada, the UK and six others urge Palestinian elections in "
         "early 2027."),
    ]),
    ("ASIA-PACIFIC & AFRICA", [
        ("Myanmar airstrike toll rises to about 50",
         "The toll from Saturday's strikes in Moe Bye and Mrauk-U rose "
         "to about 50."),
        ("North Korea leader may visit China",
         "Kim may visit Beijing for an early-December summit, a report "
         "says."),
        ("Shenzhou 23 returns to Earth",
         "Shenzhou 23 returned to Earth carrying a Pakistani astronaut."),
        ("Philippines acts on Chinese survey ship",
         "Manila acted on a Chinese vessel's \u2018illegal\u2019 survey off "
         "its northern coast."),
        ("Uganda trials first mRNA Ebola vaccine",
         "First mRNA Ebola vaccine trial under way in Uganda, with 224 "
         "volunteers."),
        ("Sudan army seizes Samsour in Blue Nile",
         "The army took Samsour; a drone strike killed eight "
         "market-bound villagers."),
        ("DRC cobalt rush \u2018poisoning residents\u2019",
         "Locals say the rush for cobalt is poisoning their lives in "
         "the DR Congo."),
    ]),
]

ALSO = [
    ("Magnitude 6.2 quake hits Kamchatka",
     "A magnitude 6.2 earthquake struck.", "Anadolu"),
    ("World remembers the Holodomor",
     "The 1932\u201333 famine is commemorated.", "Anadolu"),
    ("Bangladesh, Pakistan sign trade deal",
     "A five-year trade agreement was signed.", "News feeds"),
    ("Bondi hero receives top bravery medal",
     "He was honoured in Australia.", "News feeds"),
]

FOOTER = (
    "Sources: RNZ \u00b7 RTVE \u00b7 El Pa\u00eds \u00b7 Focus Taiwan (CNA) \u00b7 "
    "Taiwan News \u00b7 Taipei Times \u00b7 Al Jazeera \u00b7 AFP \u00b7 AP \u00b7 "
    "Reuters \u00b7 Anadolu \u00b7 NDTV \u00b7 The Guardian \u00b7 Financial "
    "Times \u00b7 Malay Mail \u00b7 Straits Times \u00b7 Gulf News. Spain seat "
    "counts are the provisional Interior Ministry count. One-page summary "
    "of world news on Sunday, 29 November 2026."
)


# ---------------------------------------------------------------- helpers
def wrap(text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_para(draw, x, y, text, fnt, width, max_lines, line_h, fill):
    """Draw wrapped text, truncating with an ellipsis if it overflows.

    Returns the height used. Never raises for long text.
    """
    lines = wrap(text, fnt, width)[:max_lines]
    if len(wrap(text, fnt, width)) > max_lines and lines:
        last = lines[-1]
        while last and fnt.getlength(last + " \u2026") > width:
            last = last.rsplit(" ", 1)[0] if " " in last else ""
        lines[-1] = (last + " \u2026") if last else "\u2026"
    for i, line in enumerate(lines):
        draw.text((x, y + i * line_h), line, font=fnt, fill=fill)
    return len(lines) * line_h


def centre(draw, y, text, fnt, fill):
    w = fnt.getlength(text)
    draw.text(((PAGE_W - w) / 2, y), text, font=fnt, fill=fill)
    return fnt.getbbox(text)[3] if hasattr(fnt, "getbbox") else 0


# ---------------------------------------------------------------- drawing
def draw_masthead(draw):
    centre(draw, 14, "WORLD NEWS IN ONE PAGE", F_KICK(), ACCENT)
    centre(draw, 34, "THE WORLD TODAY", F_TITLE(), INK)
    centre(draw, 96, "SUNDAY, 29 NOVEMBER 2026", F_DATE(), INK)
    draw.line([(MARGIN, 122), (PAGE_W - MARGIN, 122)], fill=INK, width=3)
    draw.line([(MARGIN, 127), (PAGE_W - MARGIN, 127)], fill=INK, width=1)


def draw_leads(draw):
    gap = 16
    col_w = (PAGE_W - 2 * MARGIN - gap) // 2
    top = 140
    for i, lead in enumerate(LEADS):
        x = MARGIN + i * (col_w + gap)
        y = top
        draw.text((x, y), lead["kicker"], font=F_KICK(), fill=ACCENT)
        y += 18
        y += draw_para(draw, x, y, lead["headline"], F_LEAD_HEAD(),
                       col_w, 2, 26, INK)
        y += 6
        draw_para(draw, x, y, lead["body"], F_LEAD_BODY(),
                  col_w, 5, 17, SOFT)
    mid = PAGE_W // 2
    draw.line([(mid, top), (mid, 296)], fill=RULE, width=1)
    draw.line([(MARGIN, 306), (PAGE_W - MARGIN, 306)], fill=INK, width=2)


def draw_regions(draw):
    gap = 14
    col_w = (PAGE_W - 2 * MARGIN - 3 * gap) // 4
    top, bottom = 320, 856
    for i, (region, stories) in enumerate(COLUMNS):
        x = MARGIN + i * (col_w + gap)
        y = top
        draw.text((x, y), region, font=F_REGION(), fill=ACCENT)
        y += 17
        draw.line([(x, y), (x + col_w, y)], fill=ACCENT, width=2)
        y += 8
        for headline, body in stories:
            # Estimate the block height first; stop the column if it
            # would run past the bottom instead of overflowing.
            head_lines = wrap(headline, F_HEAD(), col_w)[:2]
            body_lines = wrap(body, F_BODY(), col_w)[:2]
            need = len(head_lines) * 16 + 3 + len(body_lines) * 14 + 8
            if y + need > bottom:
                break
            y += draw_para(draw, x, y, headline, F_HEAD(),
                           col_w, 2, 16, INK)
            y += 3
            y += draw_para(draw, x, y, body, F_BODY(),
                           col_w, 2, 14, SOFT)
            y += 8
        if i < len(COLUMNS) - 1:
            draw.line([(x + col_w + gap // 2, top),
                       (x + col_w + gap // 2, bottom)], fill=RULE, width=1)


def draw_also(draw):
    gap = 14
    col_w = (PAGE_W - 2 * MARGIN - 3 * gap) // 4
    top = 868
    draw.line([(MARGIN, top), (PAGE_W - MARGIN, top)], fill=INK, width=2)
    draw.text((MARGIN, top + 8), "ALSO TODAY", font=F_REGION(), fill=ACCENT)
    y = top + 30
    for i, (headline, body, source) in enumerate(ALSO):
        x = MARGIN + i * (col_w + gap)
        yy = y
        yy += draw_para(draw, x, yy, headline, F_ALSO_HEAD(),
                        col_w, 2, 14, INK)
        yy += 2
        yy += draw_para(draw, x, yy, body, F_ALSO_BODY(),
                        col_w, 1, 13, SOFT)
        yy += 2
        draw.text((x, yy), "\u2014 " + source, font=F_ALSO_BODY(),
                  fill=ACCENT)


def draw_footer(draw):
    top = 962
    draw.line([(MARGIN, top), (PAGE_W - MARGIN, top)], fill=RULE, width=1)
    draw_para(draw, MARGIN, top + 8, FOOTER, F_FOOT(),
              PAGE_W - 2 * MARGIN, 3, 12, SOFT)


def main():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_leads(draw)
    draw_regions(draw)
    draw_also(draw)
    draw_footer(draw)
    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG")
    print("wrote", out)


if __name__ == "__main__":
    main()
