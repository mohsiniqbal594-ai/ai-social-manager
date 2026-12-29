"""Velmore Inn · January 2027 — 20 posts, calendar and Business Suite schedule.

Usage:  python3 velmore-inn/render/build_jan_2027.py   (needs Node + playwright, Pillow, openpyxl)
Output: velmore-inn/posts-jan-2027/  post-XX.png, all-posts.pdf, contact-sheet.jpg,
        business-suite-schedule.csv / .xlsx
        velmore-inn/CONTENT-CALENDAR-JAN-2027.md
Only confirmed facts are advertised (rates, Wi-Fi, parking, AC, lift, CCTV, central G-9).
"""
import csv, pathlib, re
import build_posts as B
from build_posts import (IMG, ico, page, logo, hero, split, trio, cream, newspaper, bubbles,
                         stack, glass, mappost, greeting, ratecard)

ROOT = B.ROOT
OUT = ROOT / "posts-jan-2027"


def versus(a, b, la, lb, pa, pb, head, script):
    """This-or-that poll: two room photos side by side."""
    def card(x, img, lab, price, rot):
        return f"""<div class="tile" style="left:{x}px;top:300px;width:430px;height:560px;transform:rotate({rot}deg)"><img src="{IMG[img]}"></div>
        <div class="abs center" style="left:{x}px;width:430px;top:880px">
          <div class="cinzel" style="font-size:38px">{lab}</div>
          <div style="display:inline-block;margin-top:12px;background:var(--gold);color:var(--esp);font-weight:700;font-size:26px;padding:10px 24px;border-radius:40px">PKR {price}</div></div>"""
    return page(f"""<img class="bg" style="filter:blur(6px) brightness(.35)" src="{IMG['deluxe']}">
    <div class="abs" style="inset:0;background:linear-gradient(rgba(43,29,20,.55),rgba(43,29,20,.9))"></div>{logo()}
    <div class="abs center cinzel" style="top:175px;left:60px;right:60px;font-size:54px">{head}</div>
    {card(70, a, la, pa, -3)}{card(580, b, lb, pb, 3)}
    <div class="abs center" style="left:470px;width:140px;top:510px;height:140px;border-radius:50%;background:var(--esp);border:3px solid var(--gold);
         display:flex;align-items:center;justify-content:center;font-family:'Great Vibes';font-size:72px;color:var(--gold)">or</div>
    <div class="abs center script" style="top:1050px;left:60px;right:60px;font-size:80px">{script}</div>""")


TAGS = "#VelmoreInn #G9Islamabad #IslamabadHotels #StayInIslamabad #BoutiqueHotelPakistan"
SIGN = ("\n\n📞 Call / WhatsApp: 0326 6125000\n📍 Plot 13, Street 54, I&T Center, G-9/4, Islamabad\n" + TAGS)

# date, hook type, on-image hook, layout note, photos, html, caption
CAL = [
 ("Fri 01 Jan 2027", "Relatable", "New year's resolution #1: sleep better.", "Full-bleed hero, script + Cinzel", "deluxe-lounge-room",
  hero("deluxe", "50% 50%", "Resolution #1", "Sleep better<br>in 2027.", "Starting tonight, in G-9.", "bottom"),
  "**New year's resolution #1: sleep better.** Crisp linen, soft headboards and a quiet room in the middle of G-9. We'll help you keep this one. Happy New Year! ✨"),
 ("Sat 02 Jan 2027", "Question", "First trip of 2027? Start it here.", "Room trio tiles + script", "twin, deluxe, family",
  trio(["twin", "deluxe", "family"], "First trip<br>of 2027?", "Rooms from PKR 7,000", "Start it here"),
  "**Where's your first trip of 2027?** If it's Islamabad, start it here. Twin, deluxe or family room, from PKR 7,000. Tell us where you're headed 👇"),
 ("Mon 04 Jan 2027", "Business", "Back to work. Back to Islamabad.", "Hero left + 3 stacked photos", "reception, lift, twin, stair",
  stack("reception", "50% 40%", ["lift", "twin", "stair"], "Back to work.<br>Back to Islamabad.", "Business Stays", "Free Wi-Fi · Parking · G-9"),
  "**Holidays are over. Meetings are back.** Stay central in G-9 with free Wi-Fi, parking and a quiet room to reset between meetings. Blue Area and I&T Center are a short drive away."),
 ("Tue 05 Jan 2027", "Myth-buster", "Boutique doesn't have to mean expensive.", "Split panel + photo", "twin-room-zebra",
  split("twin", "35% 50%", "Boutique doesn't have to mean expensive.", '<span style="font-size:80px;line-height:1.1;display:block">From<br><span style="font-size:60px;white-space:nowrap">PKR 7,000</span></span>'),
  "**Boutique doesn't have to mean expensive.** Designer interiors, real rooms, honest prices. Standard Master Bed from PKR 7,000 a night."),
 ("Thu 07 Jan 2027", "Location", "Stay central. Blue Area, PIMS & G-9 Markaz close by.", "Cream panel + 3 icons", "reception",
  cream("reception", "50% 40%", "Stay central.", "Blue Area, PIMS &amp; G-9 Markaz close by.", [("pin", "Central"), ("car", "Parking"), ("wifi", "Free Wi-Fi")]),
  "**Stay central, save the commute.** From G-9/4 you're close to Blue Area, PIMS, G-9 Markaz and Srinagar Highway. Drop a 📍 and we'll send you the location."),
 ("Fri 08 Jan 2027", "Detail", "Look up. Designed to be noticed.", "Tall hero, script on top", "floating-staircase",
  hero("stair", "50% 55%", "Look up", "Designed to<br>be noticed.", "A floating staircase, lit from within.", "top"),
  "**Look up.** Floating timber treads and hidden LED light: the staircase guests stop to photograph. Details like this are why Velmore feels different."),
 ("Sat 09 Jan 2027", "Weekend / CTA", "Weekend in Islamabad? Pack light.", "Full-bleed hero + Book Now button", "family-room",
  hero("family", "50% 55%", '<span style="text-shadow:0 2px 14px rgba(0,0,0,.95),0 0 46px rgba(0,0,0,.85)">Pack light</span>', "Weekend in<br>Islamabad?", "Rooms from PKR 7,000", "bottom", "Book Now"),
  "**Weekend in Islamabad?** Pack light, we've got the rest: clean rooms, free Wi-Fi and parking. Rooms from PKR 7,000. Call or WhatsApp to book."),
 ("Mon 11 Jan 2027", "Poll / This-or-that", "Twin or Master? Comment your pick.", "Two photos side by side + 'or' badge", "twin-room-zebra, deluxe-lounge-room",
  versus("twin", "deluxe", "Twin Bed", "Deluxe Master", "7,500", "8,000", "Twin or Master?", "Comment your pick"),
  "**Twin or Master? 🤔** Twin Bed PKR 7,500 or Deluxe Master Bed PKR 8,000. Comment TWIN or MASTER and tell us who you're travelling with 👇"),
 ("Tue 12 Jan 2027", "Amenities", "The stress-free stay checklist.", "Floating icon bubbles", "twin-room-zebra",
  bubbles("twin", "40% 55%", "The stress-free<br>stay checklist.", [("wifi", "Free Wi-Fi"), ("car", "Parking"), ("lift", "Lift Access"), ("cam", "CCTV"), ("pin", "Central G-9")]),
  "**The stress-free stay checklist ✅** Free Wi-Fi · Parking · Lift access · CCTV security · Central G-9 location. Save this for your next trip."),
 ("Thu 14 Jan 2027", "Family", "Room for the whole family.", "Room trio + script", "family, deluxe, twin",
  trio(["family", "deluxe", "twin"], "Room for the<br>whole family.", "2 Master Beds · PKR 11,000", "Together", bg="family"),
  "**Room for the whole family.** Two master beds in one room, so everyone stays together. Family room: PKR 11,000 a night. Need one extra bed? Master Bed + Single: PKR 9,000."),
 ("Fri 15 Jan 2027", "Value / Guide", "The Velmore Times: Islamabad winter guide.", "Newspaper mockup", "reception",
  newspaper("reception", "50% 40%", "THE VELMORE TIMES", "Islamabad<br>Winter Guide", "Where to go · Where to stay", "Margalla Hills · Daman-e-Koh · Faisal Mosque", kicker="WINTER EDITION", bg="lift"),
  "**Your Islamabad winter guide 🧣** Sunset at Daman-e-Koh, a walk on the Margalla trails, Faisal Mosque at night. Then back to G-9 for a good night's sleep. Save this for your trip!"),
 ("Sat 16 Jan 2027", "Seasonal travel", "Murree tomorrow? Sleep in Islamabad tonight.", "Hero + script on top", "lobby-lift",
  hero("lift", "50% 50%", "Winter Trips", "Murree tomorrow?<br>Sleep here tonight.", "Start the drive rested.", "top"),
  "**Heading to Murree or the Galiyat this winter?** Arrive in Islamabad, rest in G-9, and start the drive fresh in the morning. Rooms from PKR 7,000."),
 ("Mon 18 Jan 2027", "Price transparency", "Simple pricing. No surprises.", "Rate card on blurred photo", "deluxe-lounge-room",
  ratecard("Simple pricing", "No surprises.", bg="deluxe"),
  "**Simple pricing. No surprises.**\nStandard Master Bed: PKR 7,000\nTwin Bed: PKR 7,500\nDeluxe Master Bed: PKR 8,000\nMaster Bed + Single: PKR 9,000\n2 Master Beds: PKR 11,000\nFree Wi-Fi and parking with every stay."),
 ("Tue 19 Jan 2027", "Detail / mood", "Arrive to calm.", "Frosted-glass amenity card + 3 tiles", "reception, stair, lift, twin",
  glass("reception", "Arrive to calm.", "Travertine, bronze and warm light.", [("wifi", "Free<br>Wi-Fi"), ("car", "Parking<br>Available"), ("lift", "Lift<br>Access"), ("cam", "CCTV<br>Security")], ["stair", "lift", "twin"]),
  "**Arrive to calm.** Travertine walls, bronze details and soft warm light: the lobby sets the tone for the whole stay."),
 ("Thu 21 Jan 2027", "POV", "POV: your road trip ends here.", "Full-bleed hero + script", "reception",
  hero("reception", "50% 40%", "Finally", "POV: your road trip<br>ends here.", "", "bottom"),
  "**POV: six hours on the motorway, and this is your check-in.** Park, drop your bags, take the lift and sleep. Welcome to Velmore."),
 ("Fri 22 Jan 2027", "Pain → relief", "Long day at the hospital? Rest close by.", "Split panel (right) + photo", "deluxe-lounge-room",
  split("deluxe", "50% 50%", "Long day at the hospital?", "Rest close by.", side="right"),
  "**Visiting someone at PIMS?** After a long day on the wards, rest close by in a clean, quiet room. Family rooms available. Call or WhatsApp and we'll help you plan your stay."),
 ("Sat 23 Jan 2027", "Community / UGC", "Stayed with us? Tag @velmoreinn.", "Minimal greeting frame", "family-room",
  greeting("Stayed with us?", "Tag @velmoreinn", "Share your stay and we'll repost our favourites", img="family"),
  "**Stayed with us? 📸** Tag @velmoreinn in your photos and stories. We'll repost our favourites. Thank you for choosing Velmore!"),
 ("Mon 25 Jan 2027", "Business", "Working in Islamabad? Wi-Fi, parking & a quiet room.", "Cream panel + 3 icons", "twin-room-zebra",
  cream("twin", "50% 60%", "Working in Islamabad?", "Wi-Fi, parking &amp; a quiet room.", [("wifi", "Free Wi-Fi"), ("car", "Parking"), ("brief", "Near Offices")]),
  "**Working in Islamabad this week?** Free Wi-Fi for calls, parking for your car and a quiet room to recharge. Close to Blue Area and I&T Center."),
 ("Thu 28 Jan 2027", "Scarcity / early bird", "Long weekend ahead: Kashmir Day, Fri 5 Feb.", "Newspaper 'Breaking' mockup", "family-room",
  newspaper("family", "50% 55%", "THE VELMORE TIMES", "Long Weekend<br>Ahead", "Kashmir Day · Friday 5 February", "Call or WhatsApp to reserve early", kicker="FEB PREVIEW", bg="stair"),
  "**Long weekend ahead 🇵🇰** Kashmir Solidarity Day falls on Friday 5 February. Planning a family trip to Islamabad? Rooms go fast on long weekends: reserve early."),
 ("Sat 30 Jan 2027", "Location / CTA", "Find us in the heart of G-9.", "Map + gold frame", "map of G-9/4",
  mappost(),
  "**Find us in the heart of G-9.** Plot 13, Street 54, I&T Center, G-9/4. Easy to reach, easy to park. Your room is ready: call or WhatsApp to book."),
]

assert len(CAL) == 20


def plain(c):
    return re.sub(r"\*\*", "", c)


def write_calendar():
    rows = "\n".join(f"| {i} | {d.replace(' 2027', '')} | {h} | **{t}** | {l} | {p} |" for i, (d, h, t, l, p, _, _) in enumerate(CAL, 1))
    caps = "\n".join(f"{i}. {c}" for i, (*_, c) in enumerate(CAL, 1))
    md = f"""# Velmore Inn — 20-Post Content Calendar · January 2027

**Ready-made designs:** `posts-jan-2027/post-01.png` … `post-20.png` (numbered to match this table), `posts-jan-2027/all-posts.pdf`, `posts-jan-2027/contact-sheet.jpg`.
**Business Suite schedule:** `posts-jan-2027/business-suite-schedule.csv` / `.xlsx`, every post at **9:00 PM PKT**, Facebook + Instagram.

Same brand frame as December (logo top, phone + address bar bottom). See `BRAND-GUIDELINE.md`.
Format: 1080×1350 portrait. Regenerate everything with `python3 velmore-inn/render/build_jan_2027.py`.

**January themes:** new-year reset · back-to-work business travel · winter trips (Murree/Galiyat stop-over) · families & PIMS visitors · price transparency · engagement (poll, UGC) · early push for the Kashmir Day long weekend (Fri 5 Feb).

**Fact check:** advertises only confirmed details (rates, Free Wi-Fi, parking, lift, CCTV, central G-9). No heating, breakfast, room service or 24/7 desk claims, even though it's winter. Add them once confirmed.

| # | Date (PKT) | Hook type | On-image hook | Layout | Photo |
|---|---|---|---|---|---|
{rows}

---

## Captions (ready to paste)

Every caption ends with this block:

```
📞 Call / WhatsApp: 0326 6125000
📍 Plot 13, Street 54, I&T Center, G-9/4, Islamabad
{TAGS}
```

{caps}

---

## Stories (bonus, 1080×1920)
- Post 8 (Twin or Master?): reshare with a **poll sticker**.
- Post 2 (first trip of 2027): **question sticker** "Where are you headed?".
- Post 17 (tag us): reshare guest tags all week.
- Post 19 (long weekend): **countdown sticker** to Fri 5 Feb + WhatsApp link.
"""
    (ROOT / "CONTENT-CALENDAR-JAN-2027.md").write_text(md)


def write_schedule():
    hdr = ["#", "Date", "Time", "Platforms", "Image file", "Hook type", "Caption (paste as-is)"]
    rows = [[i, d, "9:00 PM PKT", "Facebook + Instagram", f"post-{i:02d}.png", h, plain(c) + SIGN]
            for i, (d, h, _, _, _, _, c) in enumerate(CAL, 1)]
    with open(OUT / "business-suite-schedule.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(hdr); w.writerows(rows)
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    wb = Workbook(); ws = wb.active; ws.title = "January 2027"
    ws.append(hdr); [ws.append(r) for r in rows]
    for c in ws[1]:
        c.font = Font(bold=True, color="F7F4EE"); c.fill = PatternFill("solid", fgColor="2B1D14")
    for col, wd in zip("ABCDEFG", [5, 18, 13, 22, 13, 20, 90]):
        ws.column_dimensions[col].width = wd
    for r in ws.iter_rows(min_row=2):
        for c in r:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
    wb.save(OUT / "business-suite-schedule.xlsx")


if __name__ == "__main__":
    B.main([html for *_, html, _ in CAL], OUT)
    write_calendar()
    write_schedule()
    print("done:", OUT)
