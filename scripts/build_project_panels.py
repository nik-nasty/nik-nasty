"""Draws the glass panels for my project pages, each in a wide and a phone version.

Same style and lettering as the profile panels (scripts/build_panels.py). Run by hand when the words change:
    python scripts/build_project_panels.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_panels import (T, para, head, head_phone, width, wrap, tile, panel, defs, BLUE, PINK, GREEN, ORANGE, SOFT, BODY, W, M, P)

REDUCE = "@media(prefers-reduced-motion:reduce){.d,.p,.g{animation:none!important}.d{display:none}}"

def save(folder, name, h, title, colours, body, css="", phone=False):
    vw, H = (440, h + 22) if phone else (900, h + 72)
    p = panel(10, 10, 420, h, 30, *colours, True) if phone else panel(24, 14, 852, h, 34, *colours, False)
    os.makedirs(f"projects/{folder}/panels", exist_ok=True)
    with open(f"projects/{folder}/panels/{name}{'_phone' if phone else ''}.svg", "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {H}" width="{vw}" height="{H}" role="img"><title>{title}</title>'
                f'<style>{css}{REDUCE}</style>{defs(*colours)}{p}{body}</svg>\n')

def solid(x, y, w, h, r=18):
    """A glass tile with a solid back, so lines behind it do not show through."""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#24134A"/>' + tile(x, y, w, h, r)

def dots(paths, secs, colour):
    """Small lights that travel along each path."""
    b = css = ""
    for i, path in enumerate(paths):
        b += f'<path d="{path}" fill="none" stroke="{colour}" stroke-opacity=".6" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>'
        b += f'<g class="d d{i}"><circle r="18" fill="{colour}" opacity=".16"/><circle r="11" fill="{colour}" opacity=".36"/><circle r="6" fill="#fff"/></g>'
        css += f'.d{i}{{offset-path:path("{path}");animation-delay:{-i*secs/len(paths):.2f}s}}'
    return b, css + f'@keyframes m{{to{{offset-distance:100%}}}}.d{{offset-rotate:0deg;animation:m {secs}s linear infinite}}'

# ---------- live dashboard ----------
LD = "live-dashboard"
FIVE = [("Who", "A UK outdoor wellness manufacturer that builds to order. I was the only systems person, working from South Africa."),
        ("What", "A daily dashboard and a build calendar that show where every sale and every build stands."),
        ("When", "October to December 2026"),
        ("How", "AI agents read the chats the team already has. Sync jobs bring in the order spreadsheets."),
        ("Why", "The team did not update records, so any normal dashboard would have shown the wrong numbers.")]

def ld_banner(phone):
    A, _ = BLUE
    if phone:
        b, y = head_phone("A live dashboard,", "built from chat.", A), 134
        for k, v in FIVE:
            n = len(wrap(v, 16, 300, 326))
            h = 52 + n * 22
            b += tile(P, y, 364, h) + T(P + 18, y + 32, k, 18, 700, A) + para(P + 18, y + 58, v, 16, 300, BODY, 330, 22)
            y += h + 12
        return save(LD, "banner", y + 10, "Who, what, when, how and why", BLUE, b, phone=True)
    b = head(M, 84, "A live dashboard,", "built from chat.", A)
    boxes = [(M, 118, 384), (456, 118, 384), (M, 252, 180), (252, 252, 286), (550, 252, 290)]
    for (k, v), (x, y, w) in zip(FIVE, boxes):
        h = 122 if y == 118 else 140
        b += tile(x, y, w, h) + T(x + 18, y + 34, k, 18, 700, A) + para(x + 18, y + 60, v, 15.5, 300, BODY, w - 34, 22)
    save(LD, "banner", 408, "Who, what, when, how and why", BLUE, b)

LANES = [("WhatsApp build chat", "Build chat agent", "Reads the chat and suggests changes, with a quote as proof"),
         ("CRM conversations", "Conversation agent", "Pulls install dates and windows out of customer messages"),
         ("Order spreadsheets", "Sync jobs", "Match each row to the right customer")]
YES = ("I approve or reject", "No change without my yes")
CHECK = ("Cross-check", "Has it sold? Is the deposit paid? Which date is right?")
OUT = [("Build calendar", "Firm dates and estimates in different colours"), ("Daily dashboard", "Where every sale and build stands")]

def ld_flow(phone):
    A, B = PINK
    ask = lambda x, y, w, h: (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#3A1650"/>'
                              f'<rect class="g" x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{B}" fill-opacity=".45" stroke="{A}" stroke-width="2"/>')
    glow = "@keyframes g{0%,100%{fill-opacity:.25}50%{fill-opacity:.65}}.g{animation:g 3s ease-in-out infinite}"
    if phone:
        b = head_phone("Three sources in,", "one true date.", A)
        y, cards, links = 134, "", []
        for i, (src, who, does) in enumerate(LANES):
            n = len(wrap(does, 16, 300, 326))
            h = 78 + n * 22 + (84 if i == 0 else 0)
            cards += solid(P, y, 364, h) + T(P + 18, y + 32, src, 15, 600, A) + T(P + 18, y + 58, who, 20, 700) + para(P + 18, y + 84, does, 16, 300, BODY, 330, 22)
            if i == 0:
                cards += ask(P + 14, y + h - 80, 336, 66) + T(P + 30, y + h - 52, YES[0], 17, 700) + T(P + 30, y + h - 28, YES[1], 15, 300, BODY)
            y += h
            if i < 2:
                cards += T(220, y + 26, "+", 26, 700, A, "middle"); y += 36
        path = f"M220 {y}V{y+46}"
        y += 46
        cards += solid(P, y, 364, 110) + T(P + 18, y + 36, CHECK[0], 21, 800, A) + para(P + 18, y + 64, CHECK[1], 16, 300, BODY, 330, 22)
        y += 110
        path2 = f"M220 {y}V{y+46}"
        y += 46
        for t, s in OUT:
            n = len(wrap(s, 16, 300, 326))
            cards += solid(P, y, 364, 46 + n * 22 + 10) + T(P + 18, y + 34, t, 19, 700) + para(P + 18, y + 60, s, 16, 300, BODY, 330, 22)
            y += 46 + n * 22 + 22
        d, css = dots([path, path2], 2.4, A)
        return save(LD, "flow", y + 12, "How the live dashboard works", PINK, b + d + cards, css + glow, True)
    b = head(M, 84, "Three sources in,", "one true date.", A)
    w, xs = 246, [M, 327, 594]
    y1, y2, y3, y4, y5 = 116, 214, 382, 498, 634
    mid = [x + w / 2 for x in xs]
    paths = [f"M{c:.0f} {y1+30}V{y4+46}" for c in mid] + [f"M{c:.0f} {y4+46}V{y5+46}" for c in (250.5, 649.5)]
    d, css = dots(paths, 6, A)
    cards = ""
    for i, ((src, who, does), x) in enumerate(zip(LANES, xs)):
        cards += solid(x, y1, w, 58) + T(x + w / 2, y1 + 36, src, 18, 600, W, "middle")
        cards += solid(x, y2, w, 128) + T(x + 18, y2 + 36, who, 18, 700, A) + para(x + 18, y2 + 62, does, 15.5, 300, BODY, w - 32, 21)
    cards += ask(M, y3, w, 76) + T(M + 18, y3 + 33, YES[0], 17, 700) + T(M + 18, y3 + 57, YES[1], 13.5, 300, BODY)
    cards += solid(M, y4, 780, 92) + T(450, y4 + 40, CHECK[0], 24, 800, A, "middle") + T(450, y4 + 69, CHECK[1], 16, 300, BODY, "middle")
    for (t, s), x in zip(OUT, (M, 459)):
        cards += solid(x, y5, 381, 92) + T(x + 22, y5 + 39, t, 20, 700) + T(x + 22, y5 + 67, s, 15.5, 300, BODY)
    save(LD, "flow", 744, "How the live dashboard works", PINK, b + d + cards, css + glow)

def ld_result(phone):
    A, B = GREEN
    a, c = "The order book total became", "12 times higher."
    note = "The real totals are private to the client."
    big = "Every deal now carries its full value, and not only the deposit. The dashboard total went from far too low to the real picture."
    if phone:
        b = head_phone(a, c, A) + para(P, 142, big, 16, 300, BODY, 364, 23)
        x0, base, bw, top = P + 40, 520, 118, 250
        b += T(x0 + bw / 2, base + 28, "Before", 17, 700, W, "middle") + T(x0 + bw / 2, base + 50, "deposit only", 15, 300, SOFT, "middle")
        x1 = x0 + 166
        b += T(x1 + bw / 2, base + 28, "After", 17, 700, W, "middle") + T(x1 + bw / 2, base + 50, "full deal value", 15, 300, SOFT, "middle")
        end = 616
        b += para(P, end - 4, note, 15, 300, SOFT, 364, 21)
        H = end + 40
    else:
        b = head(M, 84, a, c, A)
        x0, base, bw, top = M + 24, 352, 120, 124
        x1 = x0 + 180
        for x, t, s in ((x0, "Before", "deposit only"), (x1, "After", "full deal value")):
            b += T(x + bw / 2, base + 27, t, 17, 700, W, "middle") + T(x + bw / 2, base + 48, s, 14.5, 300, SOFT, "middle")
        b += tile(440, 122, 400, 132) + T(460, 158, "What changed", 19, 700, A) + para(460, 184, big, 15.5, 300, BODY, 364, 22)
        b += tile(440, 270, 400, 96) + T(460, 305, "For the founder", 19, 700, A) + para(460, 331, "Progress in one place, without asking anyone.", 15.5, 300, BODY, 364, 22)
        b += T(440, 400, note, 13, 300, SOFT) if width(note, 13, 300) <= 402 else para(440, 392, note, 13, 300, SOFT, 400, 18)
        H = 428
    hi = base - top
    lo = hi / 12
    b += f'<path d="M{x0-20} {base}H{x1+bw+20}" stroke="#fff" stroke-opacity=".3" stroke-width="2" stroke-linecap="round"/>'
    b += f'<rect x="{x0}" y="{base-lo:.1f}" width="{bw}" height="{lo:.1f}" rx="6" fill="#9B6BFF"/>' + T(x0 + bw / 2, base - lo - 12, "1x", 22, 800, W, "middle")
    b += f'<rect x="{x1}" y="{top}" width="{bw}" height="{hi}" rx="16" fill="url(#br)"/>' + T(x1 + bw / 2, top + 44, "12x", 36, 800, "#0E2A20", "middle")
    save(LD, "result", H, "The order book total became 12 times higher", GREEN, b, phone=phone)

# ---------- shared by the other two pages ----------
def lines(s, size, w):
    return len(wrap(s, size, 300, w))

def banner(folder, a, b_, five, widths, phone):
    """Who, what, when, how and why. widths = the three tiles in the second row."""
    A, _ = BLUE
    if phone:
        b, y = head_phone(a, b_, A), 134
        for k, v in five:
            h = 52 + lines(v, 16, 330) * 22
            b += tile(P, y, 364, h) + T(P + 18, y + 32, k, 18, 700, A) + para(P + 18, y + 58, v, 16, 300, BODY, 330, 22)
            y += h + 12
        return save(folder, "banner", y + 10, "Who, what, when, how and why", BLUE, b, phone=True)
    b, y = head(M, 84, a, b_, A), 118
    for row, ws in ((five[:2], (384, 384)), (five[2:], widths)):
        h, x = 56 + 22 * max(lines(v, 15.5, w - 34) for (_, v), w in zip(row, ws)), M
        for (k, v), w in zip(row, ws):
            b += tile(x, y, w, h) + T(x + 18, y + 34, k, 18, 700, A) + para(x + 18, y + 60, v, 15.5, 300, BODY, w - 34, 22)
            x += w + 12
        y += h + 12
    save(folder, "banner", y + 14, "Who, what, when, how and why", BLUE, b)

def edge(x, y, w, h, colour, r=18):
    """A glass tile outlined in its own colour."""
    return solid(x, y, w, h, r) + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{colour}" fill-opacity=".10" stroke="{colour}" stroke-width="2"/>'

# ---------- call outcomes ----------
CO = "call-outcome-routing"
CO_FIVE = [("Who", "The sales team at a UK outdoor wellness manufacturer. I designed and built it."),
           ("What", "It reads every sales call, decides how it ended and writes it up in the CRM."),
           ("When", "July to December 2026. On my own server from October."),
           ("How", "AI gets written rules and a fixed list of outcomes to choose from."),
           ("Why", "Calls were not written up, so promises were forgotten and leads went cold.")]
ENDS = [("Confirmed", GREEN[0], "They agreed to a real step, such as a design call or a deposit", "A thank you, then the deposit link"),
        ("Thinking", ORANGE[0], "Still interested, but nothing is booked yet", "Two days to think, then a friendly WhatsApp"),
        ("No", PINK[0], "Not interested, or bought somewhere else", "Offer something else, then emails at 8 and 12 weeks"),
        ("Unclear", BLUE[0], "No next step was agreed, or the line dropped", "A person is told, so nobody has to guess")]

def co_flow(phone):
    A, B = PINK
    s1, s2 = "Call ends and is transcribed", "AI applies the written rules"
    v = "Voicemails skip the AI and go back on the call list"
    if phone:
        b = head_phone("Four endings,", "four follow-ups.", A)
        d, css = dots(["M220 190V236", "M220 330V376"], 2.4, A)
        b += d + solid(P, 134, 364, 58) + T(220, 170, s1, 18, 600, W, "middle")
        b += solid(P, 236, 364, 96) + T(220, 272, s2, 19, 700, A, "middle")
        for i, l in enumerate(wrap(v, 15, 300, 330)):
            b += T(220, 297 + i * 20, l, 15, 300, BODY, "middle")
        y = 376
        for name, col, must, then in ENDS:
            n1, n2 = lines(must, 16, 330), lines(then, 16, 330)
            h = 44 + n1 * 22 + 34 + n2 * 22 + 8
            b += edge(P, y, 364, h, col) + T(P + 18, y + 36, name, 21, 800, col) + para(P + 18, y + 62, must, 16, 300, BODY, 330, 22)
            z = y + 62 + n1 * 22
            b += T(P + 18, z + 6, "Then", 14, 600, SOFT) + para(P + 18, z + 30, then, 16, 300, W, 330, 22)
            y += h + 14
        return save(CO, "flow", y + 10, "Four outcomes and what happens after each one", PINK, b, css, True)
    b = head(M, 84, "Four endings,", "four follow-ups.", A)
    w, xs = 186, [M + i * 198 for i in range(4)]
    paths = [f"M450 150V256H{x + w / 2:.0f}V330" for x in xs]
    d, css = dots(paths, 8, A)
    b += d + solid(270, 116, 360, 58) + T(450, 152, s1, 18, 600, W, "middle")
    b += solid(M, 208, 780, 86) + T(450, 244, s2, 22, 800, A, "middle") + T(450, 272, v, 15.5, 300, BODY, "middle")
    for (name, col, must, then), x in zip(ENDS, xs):
        b += edge(x, 330, w, 258, col) + T(x + 16, 366, name, 20, 800, col) + para(x + 16, 392, must, 15, 300, BODY, w - 28, 21)
        b += f'<path d="M{x+16} 482H{x+w-16}" stroke="{col}" stroke-width="2" stroke-linecap="round"/>'
        b += T(x + 16, 508, "Then", 14, 600, SOFT) + para(x + 16, 531, then, 15, 300, W, w - 28, 21)
    save(CO, "flow", 606, "Four outcomes and what happens after each one", PINK, b, css)

CO_COST = [("Before", "$60 a day", "extra Zapier charges it was heading for"),
           ("After", "Free plan", "on my own server, after I rebuilt it")]

def co_result(phone):
    A, B = GREEN
    a, c = "On day one, the new server got", "59 of 59."
    note = "59 calls came in on the first day, and all 59 were written up correctly."
    X, Y, r = (220, 252, 88) if phone else (164, 232, 88)
    b = head_phone(a, c, A) if phone else head(M, 84, a, c, A)
    b += f'<circle cx="{X}" cy="{Y}" r="{r}" fill="none" stroke="#fff" stroke-opacity=".08" stroke-width="40"/><circle cx="{X}" cy="{Y}" r="{r}" fill="none" stroke="url(#br)" stroke-width="30"/>'
    b += T(X, Y + 8, "59", 46, 800, W, "middle") + T(X, Y + 32, "out of 59", 15, 300, SOFT, "middle")
    if phone:
        b += para(P, 392, note, 16, 300, BODY, 364, 22)
        y = 446
        for t, n, s in CO_COST:
            b += tile(P, y, 364, 122) + T(P + 18, y + 32, t, 14, 600, SOFT) + T(P + 18, y + 72, n, 34, 800, A) + para(P + 18, y + 100, s, 15, 300, BODY, 336, 20)
            y += 136
        H = y + 8
    else:
        b += tile(312, 122, 528, 66) + para(332, 150, note, 15.5, 300, BODY, 492, 22)
        for (t, n, s), x in zip(CO_COST, (312, 582)):
            b += tile(x, 204, 258, 150) + T(x + 20, 236, t, 14, 600, SOFT) + T(x + 20, 280, n, 36, 800, A) + para(x + 20, 310, s, 15.5, 300, BODY, 222, 22)
        H = 372
    save(CO, "result", H, "59 of 59 calls written up correctly on day one", GREEN, b, phone=phone)

# ---------- promises kept ----------
PK = "promises-kept"
PK_FIVE = [("Who", "The sales team at a UK outdoor wellness manufacturer. I designed and built it."),
           ("What", "An agent that lists what we promised on each call, then checks whether we did it."),
           ("When", "Started August 2026. This version, December 2026."),
           ("How", "AI must quote the words that prove each promise. Then it looks for the message or call that kept it."),
           ("Why", "A small promise is easy to make on a call, and easy to forget.")]
PK_STEPS = [("Read the call", "The transcript goes to the AI"),
            ("List each promise", "With the exact words as proof"),
            ("Check the quote", "Is it really in the transcript?"),
            ("Look for the follow-up", "What did a person send or do after the call?")]
PK_ENDS = [("Thrown away", PINK[0], "The quote was not in the transcript"),
           ("Kept", GREEN[0], "Marked done, with how and when"),
           ("Not seen", ORANGE[0], "Reported after a full working day")]

def pk_flow(phone):
    A, B = PINK
    if phone:
        b, y = head_phone("No proof,", "no promise.", A), 134
        cards, ys = "", []
        for i, (t, s) in enumerate(PK_STEPS):
            h = 58 + lines(s, 16, 280) * 22
            cards += solid(P, y, 364, h) + T(P + 34, y + h / 2 + 11, str(i + 1), 30, 800, A, "middle") + T(P + 66, y + 34, t, 19, 700) + para(P + 66, y + 60, s, 16, 300, BODY, 284, 22)
            ys.append(y); y += h + 30
        d, css = dots([f"M220 {ys[0]+40}V{y+20}"], 6, A)
        for t, col, s in PK_ENDS:
            cards += edge(P, y, 364, 78, col) + T(P + 18, y + 34, t, 19, 800, col) + T(P + 18, y + 59, s, 16, 300, BODY)
            y += 90
        return save(PK, "flow", y + 10, "How a promise is found, proved and checked", PINK, b + d + cards, css, True)
    b = head(M, 84, "No proof,", "no promise.", A)
    w, xs = 186, [M + i * 198 for i in range(4)]
    m = [x + w / 2 for x in xs]
    cards = ""
    for i, ((t, s), x) in enumerate(zip(PK_STEPS, xs)):
        cards += solid(x, 116, w, 156) + T(x + 16, 146, str(i + 1), 17, 800, A) + para(x + 16, 174, t, 17, 700, W, w - 24, 22)
        n = len(wrap(t, 17, 700, w - 24))
        cards += para(x + 16, 176 + n * 22, s, 15, 300, BODY, w - 28, 20)
    d, css = dots([f"M{m[0]:.0f} 194H{m[2]:.0f}V318", f"M{m[2]:.0f} 194H{m[3]:.0f}V440"], 6, A)
    ex = [("They hear", "\u201cI\u2019ll send you those photos this afternoon.\u201d"), ("It lists", "Send the photos"), ("It looks for", "A message from a person with photos attached")]
    cards += tile(M, 318, 384, 212) + T(M + 20, 352, "A made-up example", 18, 700, A)
    y = 384
    for k, v in ex:
        cards += T(M + 20, y, k, 14, 600, SOFT) + para(M + 122, y, v, 15.5, 300, W, 246, 21)
        y += 21 * lines(v, 15.5, 246) + 15
    boxes = [(xs[2], 318, 212, "The quote was not in the transcript, so it never reaches the list"), (xs[3], 318, 98, PK_ENDS[1][2]), (xs[3], 432, 98, PK_ENDS[2][2])]
    for (t, col, _), (x, y, h, s) in zip(PK_ENDS, boxes):
        cards += edge(x, y, w, h, col) + T(x + 16, y + 34, t, 19, 800, col) + para(x + 16, y + 59, s, 15, 300, BODY, w - 28, 20)
    save(PK, "flow", 552, "How a promise is found, proved and checked", PINK, b + d + cards, css)

PK_CHECKS = [("The quote must match", "No match in the transcript, no promise on the list."),
             ("A person must do it", "Automatic messages do not count as keeping a promise."),
             ("A file means a file", "Promised photos need an attachment or a real link."),
             ("A call means a call", "It must be a later call that lasts at least a minute.")]

def pk_result(phone):
    A, B = GREEN
    a, c = "Four checks against", "false alarms."
    b = head_phone(a, c, A) if phone else head(M, 84, a, c, A)
    y0 = 134 if phone else 118
    y = y0
    for i, (t, s) in enumerate(PK_CHECKS):
        x, yy, w, h = (P, y0 + i * 120, 364, 108) if phone else (M + i % 2 * 396, y0 + i // 2 * 112, 384, 100)
        cx, cy = x + 32, yy + h / 2
        b += tile(x, yy, w, h) + f'<circle cx="{cx}" cy="{cy}" r="16" fill="url(#br)"/><path d="M{cx-7} {cy}l5 5.5l9.5-10.5" fill="none" stroke="#0E2A20" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
        b += T(x + 62, yy + 36, t, 18, 700) + para(x + 62, yy + 61, s, 15.5, 300, BODY, w - 78, 21)
        y = yy + h
    note = "It reports a promise as not seen, never as not done. Someone may have replied from their own phone."
    b += para(P, y + 32, note, 15, 300, SOFT, 364, 21) if phone else para(M, y + 32, note, 15, 300, SOFT, 780, 21)
    save(PK, "result", y + (104 if phone else 44), "Four checks against false alarms", GREEN, b, phone=phone)

if __name__ == "__main__":
    for phone in (False, True):
        ld_banner(phone); ld_flow(phone); ld_result(phone)
        banner(CO, "Sales calls,", "sorted by AI.", CO_FIVE, (230, 252, 274), phone); co_flow(phone); co_result(phone)
        banner(PK, "Promises made,", "promises kept.", PK_FIVE, (200, 316, 240), phone); pk_flow(phone); pk_result(phone)
