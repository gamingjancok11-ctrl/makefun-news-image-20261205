#!/usr/bin/env python3
"""Render the 5 December 2026 world-news summary image (1024x1024 PNG).

Fresh build for news-image-20261205. Deterministic: same input data and
fonts produce byte-identical output. Layout rule learned from the previous
day's entry: headline and body blocks get fixed leading plus a clean gap,
so a two-line headline can never collide with the body text below it.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (13, 27, 48)
CREAM = (247, 243, 234)
CARD = (255, 255, 255)
INK = (24, 28, 36)
MUTED = (92, 99, 112)
AMBER = (245, 176, 65)
OCEAN = (22, 52, 84)
LAND = (214, 196, 158)
LAND_EDGE = (160, 140, 100)

FONT_DIR = "/usr/share/fonts/truetype/liberation/"
def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

F_TITLE = font("LiberationSans-Bold.ttf", 46)
F_DATE = font("LiberationSans-Bold.ttf", 35)
F_SUB = font("LiberationSans-Regular.ttf", 15)
F_TAG = font("LiberationSans-Bold.ttf", 10)
F_LEAD_H = font("LiberationSans-Bold.ttf", 18)
F_LEAD_B = font("LiberationSans-Regular.ttf", 12)
F_H = font("LiberationSans-Bold.ttf", 13)
F_B = font("LiberationSans-Regular.ttf", 10.5)
F_FOOT = font("LiberationSans-Regular.ttf", 12)
F_NUM = font("LiberationSans-Bold.ttf", 8)

REGION_COLORS = {
    "ASIA": (190, 60, 45), "EUROPE": (45, 90, 170), "AFRICA": (205, 130, 30),
    "N. AMERICA": (35, 130, 95), "S. AMERICA": (140, 70, 160),
    "OCEANIA": (20, 140, 160), "CLIMATE": (215, 95, 25), "SPORT": (90, 140, 40),
}

# (region, headline, body, lon, lat) -- marker placed on land at lon/lat.
LEADS = [
    ("ASIA", "3 tankers hit mines in Strait of Hormuz",
     "Iran's Revolutionary Guard says the tankers caught fire after striking mines; oil shipping through the strait is again under threat.", 54, 28),
    ("EUROPE", "Kyiv mourns after 3 days of Russian strikes",
     "Strikes killed dozens and damaged Germany's embassy; Berlin pledges more IRIS-T air-defence missiles for Ukraine.", 31, 50),
    ("ASIA", "Papua unrest death toll rises to 62",
     "Police say 69 were injured and about 11,000 displaced after violence following the 1 December independence anniversary.", 138, -4),
    ("N. AMERICA", "Nvidia tumbles, US markets slide on AI fears",
     "Trump defends CEO Jensen Huang after his Senate grilling over chip smuggling to China; AI stocks drag Wall Street down.", -122, 38),
    ("CLIMATE", "Strongest El Niño on record, WMO warns",
     "The record event is near-certain to last through March 2027, pushing global heat and extreme weather into next year.", 5, 47),
    ("EUROPE", "5 dead in blast at Sarov nuclear centre",
     "A powder charge detonated at Russia's main nuclear-weapons research site; officials say radiation levels are normal.", 44, 55),
]

STORIES = [
    ("N. AMERICA", "US loses 6,000 jobs in November",
     "Hiring stalls unexpectedly; unemployment dips to 4% as people leave the workforce.", -77, 39),
    ("N. AMERICA", "Bolton jailed 6 months over classified diary",
     "Trump's ex-national-security adviser shared diary entries with his family.", -79, 38),
    ("N. AMERICA", "Court won't stop Fort Hood execution",
     "Nidal Hasan, who killed 13 in 2009, faces a firing squad on Saturday.", -98, 31),
    ("N. AMERICA", "Cuba condemns leaflet plane over Havana",
     "Leaflets called for free elections; Cuba calls it an airspace violation.", -79, 22),
    ("N. AMERICA", "Trump pardons Billie Holiday",
     "Posthumous pardon nearly 80 years after the jazz legend's narcotics conviction.", -74, 42),
    ("N. AMERICA", "Bitcoin falls below $50,000",
     "Crypto slides on fears AI could break today's encryption safeguards.", -90, 42),
    ("S. AMERICA", "Lula draws red line at Mercosur summit",
     "Brazil warns it may cut its own trade deals; Argentina takes the bloc presidency.", -59, -31),
    ("S. AMERICA", "González returns to Venezuela from exile",
     "The recognised 2024 election winner lands in Caracas; 300+ political prisoners remain.", -67, 10),
    ("S. AMERICA", "Atacama desert blooms after downpours",
     "El Niño rains bring flowers to one of Earth's driest places in Chile.", -69, -24),
    ("EUROPE", "UK, France slam Russia 'fake' call",
     "Alleged Macron-Burnham transcript is 'a new low'; envoys summoned.", 2, 49),
    ("EUROPE", "Girl dies in Channel small-boat crossing",
     "Another fatal attempt to reach Britain by boat from France.", -2, 53),
    ("EUROPE", "Lagarde proposed as WEF chair",
     "The WEF wants the ECB chief to take its top job after she leaves the bank.", 10, 48),
    ("ASIA", "Hezbollah protests spread in Lebanon",
     "'Day of anger' over the explosives-case referral; the PM calls off a Qatar trip.", 36, 35),
    ("ASIA", "Winter rain floods Gaza displacement camps",
     "Storms inundate tents; emergency officials declare camps disaster areas.", 34, 30),
    ("ASIA", "Israel strikes kill six in southern Syria",
     "The military says armed suspects were hit near the buffer zone.", 38, 34),
    ("ASIA", "Eisenkot works to form Israeli government",
     "The opposition leader seeks a broad coalition to sideline Netanyahu.", 35, 31),
    ("ASIA", "India's RBI hikes repo rate to 6%",
     "A surprise 50-point rise as inflation breaches the 6% upper limit.", 73, 19),
    ("ASIA", "India passes women's reservation bills",
     "Parliament backs 33% seats for women plus constituency delimitation.", 77, 29),
    ("ASIA", "Hostages seized at Pakistan mine",
     "Attackers hit Barrick's Reko Diq copper-gold camp in Balochistan.", 62, 29),
    ("ASIA", "Sara Duterte testifies at impeachment trial",
     "The Philippine VP denies unexplained wealth before the Senate court.", 121, 15),
    ("ASIA", "Abby Choi ex-husband guilty of murder",
     "Hong Kong court also convicts his parents in the influencer's killing.", 114, 22),
    ("ASIA", "Kim Jong Un returns home from China visit",
     "His first state visit to Beijing advanced ties to a 'new stage', KCNA says.", 127, 40),
    ("AFRICA", "Botswana Star diamond to tour world",
     "The 1,098-carat stone tours before being cut up and auctioned.", 25, -24),
    ("AFRICA", "Ethiopia backs Abiy becoming president",
     "Lawmakers approve a presidential system; Abiy would serve from April.", 39, 9),
    ("AFRICA", "Mozambique debt-relief talks advance",
     "Paris Club negotiations aim to free funds for social spending.", 36, -19),
    ("AFRICA", "Former African leaders gather in Accra",
     "Thirteen ex-heads of state chart Africa's place in a changing world order.", -1, 7),
    ("AFRICA", "Probe finds 122 bodies at funeral sites",
     "South Africa investigates storage facilities and mass graves.", 24, -27),
    ("OCEANIA", "NZ poll: 49% want a second election",
     "Voters split over whether Opportunity should trigger a fresh vote.", 172, -40),
    ("OCEANIA", "Woolworths misled shoppers, court rules",
     "Australia's Federal Court finds 'Prices Dropped' discounts were not genuine.", 148, -32),
    ("SPORT", "Sindarov holds Gukesh in chess Game 9",
     "A wild draw in Geneva leaves the challenger leading 5.5-3.5.", 7, 45),
]

# Simplified continent outlines as (lon, lat) polygons.
LAND_POLYS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 62),
     (-78, 58), (-65, 50), (-55, 47), (-65, 44), (-70, 42), (-74, 39), (-76, 35),
     (-80, 32), (-81, 26), (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22),
     (-94, 18), (-90, 21), (-87, 21), (-88, 16), (-83, 9), (-79, 9), (-83, 15),
     (-90, 14), (-95, 16), (-102, 18), (-105, 20), (-110, 24), (-114, 29),
     (-117, 33), (-122, 37), (-124, 46), (-130, 54), (-150, 60), (-165, 60)],
    # South America
    [(-79, 9), (-72, 12), (-64, 10), (-55, 6), (-50, 0), (-44, -3), (-35, -8),
     (-39, -13), (-40, -21), (-48, -26), (-52, -33), (-58, -39), (-62, -41),
     (-65, -45), (-67, -50), (-69, -54), (-71, -54), (-74, -50), (-73, -44),
     (-73, -37), (-71, -30), (-70, -20), (-70, -18), (-75, -15), (-79, -8),
     (-80, -4), (-77, 4)],
    # Africa
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31), (34, 28),
     (38, 22), (40, 15), (43, 12), (48, 11), (51, 12), (48, 5), (42, -2),
     (40, -10), (38, -18), (35, -24), (32, -29), (27, -34), (20, -35), (17, -32),
     (14, -22), (12, -15), (13, -8), (9, -1), (9, 4), (-3, 5), (-8, 5),
     (-13, 8), (-17, 12)],
    # Europe
    [(-9, 37), (-9, 43), (-2, 44), (-1, 46), (-5, 48), (0, 49), (2, 51),
     (5, 53), (8, 55), (8, 57), (12, 56), (18, 56), (21, 55), (24, 58),
     (28, 59), (30, 60), (28, 66), (32, 70), (45, 68), (55, 68), (60, 60),
     (50, 52), (40, 50), (35, 48), (32, 46), (28, 41), (23, 40), (22, 37),
     (19, 40), (15, 38), (16, 40), (12, 44), (8, 44), (3, 43), (3, 42),
     (0, 39), (-2, 37)],
    # Britain
    [(-5, 50), (-3, 53), (-5, 55), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    # Asia
    [(28, 41), (36, 36), (36, 31), (39, 21), (43, 12), (45, 12), (52, 15),
     (55, 17), (59, 22), (57, 27), (61, 25), (66, 25), (72, 20), (73, 16),
     (76, 10), (77, 8), (80, 10), (80, 15), (85, 19), (88, 22), (92, 22),
     (94, 18), (97, 16), (100, 7), (103, 2), (104, 8), (107, 12), (109, 15),
     (106, 20), (110, 20), (114, 23), (118, 25), (122, 30), (120, 34),
     (122, 38), (126, 38), (127, 40), (130, 42), (132, 43), (137, 46),
     (140, 50), (142, 54), (150, 60), (160, 60), (170, 66), (178, 66),
     (178, 70), (160, 70), (140, 72), (120, 73), (100, 77), (80, 73),
     (65, 69), (55, 68), (45, 68), (40, 60), (35, 50), (30, 46)],
    # Indonesia / Papua (rough chain)
    [(95, 5), (102, -2), (106, -6), (112, -7), (119, -8), (125, -9),
     (132, -4), (141, -3), (147, -6), (150, -9), (142, -8), (132, -8),
     (120, -10), (110, -8), (100, -2), (96, 2)],
    # Australia
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32),
     (136, -35), (140, -38), (145, -38), (150, -37), (153, -30), (153, -25),
     (150, -22), (146, -19), (143, -15), (142, -11), (142, -17), (136, -15),
     (135, -12), (132, -11), (126, -14), (122, -17), (118, -20)],
    # New Zealand
    [(173, -35), (176, -38), (178, -38), (174, -41), (172, -43), (168, -46),
     (167, -45), (171, -42), (173, -39)],
    # Japan
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44),
     (140, 44), (139, 38), (135, 34), (131, 32)],
]

def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def draw_card(draw, x, y, w, h, story, lead=False, num=None):
    region, headline, body, _lon, _lat = story
    color = REGION_COLORS[region]
    draw.rounded_rectangle([x, y, x + w, y + h], radius=7, fill=CARD,
                           outline=(222, 216, 200), width=1)
    draw.rounded_rectangle([x, y, x + w, y + 5], radius=2, fill=color)
    pad = 9 if lead else 7
    inner = w - 2 * pad
    ty = y + 7
    draw.text((x + pad, ty), region, font=F_TAG, fill=color)
    if num is not None:
        # Card number matches the numbered dot on the map, so a reader
        # can tie every marker to its story.
        label = f"#{num}"
        lw = draw.textlength(label, font=F_TAG)
        draw.text((x + w - pad - lw, ty), label, font=F_TAG, fill=color)
    ty += 11
    hf, bf = (F_LEAD_H, F_LEAD_B) if lead else (F_H, F_B)
    h_lead = 19 if lead else 14.5
    b_lead = 14 if lead else 12
    h_lines = wrap(draw, headline, hf, inner)
    assert len(h_lines) <= 2, f"headline overflow: {headline!r} -> {h_lines}"
    for line in h_lines:
        draw.text((x + pad, ty), line, font=hf, fill=INK)
        ty += h_lead
    ty += 4  # clean gap: descenders never touch the body block
    b_lines = wrap(draw, body, bf, inner)
    max_b = 3 if lead else 3
    assert len(b_lines) <= max_b, f"body overflow: {body!r} -> {b_lines}"
    assert ty + len(b_lines) * b_lead <= y + h - 4, f"card overflow: {headline!r}"
    for line in b_lines:
        draw.text((x + pad, ty), line, font=bf, fill=MUTED)
        ty += b_lead

def project(lon, lat, mx, my, mw, mh):
    return (mx + (lon + 180) / 360 * mw, my + (76 - lat) / 132 * mh)

def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 86], fill=NAVY)
    d.text((22, 12), "WORLD NEWS", font=F_TITLE, fill=(255, 255, 255))
    d.text((24, 62), "36 stories  -  6 continents  -  one day", font=F_SUB, fill=(180, 195, 220))
    date = "5 DECEMBER 2026"
    dw = d.textlength(date, font=F_DATE)
    d.text((W - 22 - dw, 10), "Saturday", font=F_SUB, fill=AMBER)
    d.text((W - 22 - dw, 30), date, font=F_DATE, fill=AMBER)

    # Map strip: centred map keeps continent proportions readable; the
    # side panels carry the legend instead of stretching the world flat.
    mx, my, mw, mh = 196, 94, 632, 168
    d.rounded_rectangle([14, my, W - 14, my + mh], radius=8, fill=OCEAN)
    land_colors = [(168, 190, 150), (190, 165, 205), (225, 185, 130),
                   (150, 175, 215), (150, 175, 215), (230, 175, 155),
                   (230, 175, 155), (140, 200, 200), (140, 200, 200),
                   (230, 175, 155)]
    for poly, fill in zip(LAND_POLYS, land_colors):
        pts = [project(lon, lat, mx, my, mw, mh) for lon, lat in poly]
        d.polygon(pts, fill=fill, outline=(240, 240, 235))
    # Island landmasses too small for the continent polygons.
    islands = [(-79, 22, 17, 5, land_colors[0]), (122, 13, 8, 15, land_colors[5]),
               (102, -1, 20, 7, land_colors[6]), (114, 1, 15, 11, land_colors[6]),
               (108, -7, 20, 5, land_colors[6]), (120, -2, 9, 10, land_colors[6]),
               (138, -4, 30, 10, land_colors[6]), (174, -40, 8, 14, land_colors[7]),
               (-3, 54, 8, 12, land_colors[3]), (138, 37, 12, 8, land_colors[5])]
    for lon, lat, rx, ry, fill in islands:
        px, py = project(lon, lat, mx, my, mw, mh)
        d.ellipse([px - rx, py - ry, px + rx, py + ry], fill=fill,
                  outline=(240, 240, 235))
    panel_f = font("LiberationSans-Bold.ttf", 15)
    panel_s = font("LiberationSans-Regular.ttf", 12.5)
    d.text((30, my + 16), "ONE DAY,", font=panel_f, fill=(255, 255, 255))
    d.text((30, my + 36), "WHOLE WORLD", font=panel_f, fill=AMBER)
    for j, line in enumerate(["Americas  10", "Europe  7", "Africa  5",
                              "Asia  12", "Oceania  2"]):
        d.text((30, my + 66 + j * 19), line, font=panel_s, fill=(205, 220, 240))
    d.ellipse([852, my + 22, 868, my + 38], fill=AMBER, outline=(255, 255, 255))
    d.text((876, my + 22), "lead story", font=panel_s, fill=(255, 255, 255))
    d.ellipse([854, my + 48, 866, my + 60], fill=(235, 80, 60), outline=(255, 255, 255))
    d.text((876, my + 46), "story", font=panel_s, fill=(255, 255, 255))
    for j, line in enumerate(["War, markets,", "climate, courts,", "sport and more -", "reported for", "5 December 2026."]):
        d.text((852, my + 76 + j * 18), line, font=panel_s, fill=(205, 220, 240))
    all_stories = LEADS + STORIES
    assert len(all_stories) == 36, len(all_stories)
    for i, story in enumerate(all_stories, start=1):
        px, py = project(story[3], story[4], mx, my, mw, mh)
        r = 8 if i <= 6 else 6
        fill = AMBER if i <= 6 else (235, 80, 60)
        d.ellipse([px - r, py - r, px + r, py + r], fill=fill, outline=(255, 255, 255), width=1)
        label = str(i)
        lw = d.textlength(label, font=F_NUM)
        d.text((px - lw / 2, py - 5), label, font=F_NUM, fill=(20, 20, 20) if i <= 6 else (255, 255, 255))

    # Lead cards: 3 x 2
    margin, gap = 14, 8
    lead_w = (W - 2 * margin - 2 * gap) // 3
    lead_h = 106
    y = 270
    for row in range(2):
        for col in range(3):
            x = margin + col * (lead_w + gap)
            draw_card(d, x, y + row * (lead_h + gap), lead_w, lead_h,
                      LEADS[row * 3 + col], lead=True, num=row * 3 + col + 1)

    # Small cards: 6 x 5
    small_w = (W - 2 * margin - 5 * 6) // 6
    small_h = 92
    y0 = 270 + 2 * lead_h + gap + 8
    for idx, story in enumerate(STORIES):
        row, col = divmod(idx, 6)
        x = margin + col * (small_w + 6)
        draw_card(d, x, y0 + row * (small_h + 5), small_w, small_h, story,
                  num=idx + 7)

    footer_y = y0 + 5 * small_h + 4 * 5 + 5
    d.text((margin, footer_y),
           "Saturday 5 December 2026 - the day's world news at a glance. Numbered dots on the map mark each story's location.",
           font=F_FOOT, fill=MUTED)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)

if __name__ == "__main__":
    main()
