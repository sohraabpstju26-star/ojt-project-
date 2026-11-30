"""Generate the PAYFLOW viva PPT directly from the landing-page story.

Run:  python3 build_ppt.py
Out:  PAYFLOW_Viva_Deck.pptx  (also copied to Desktop)
"""
from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "PAYFLOW_Viva_Deck.pptx"

BLACK = RGBColor(0x08, 0x08, 0x08)
SURFACE = RGBColor(0x10, 0x10, 0x10)
CARD = RGBColor(0x17, 0x17, 0x17)
ELEV = RGBColor(0x20, 0x20, 0x20)
BORDER = RGBColor(0x29, 0x29, 0x29)
ORANGE = RGBColor(0xFF, 0x79, 0x00)
ORANGE2 = RGBColor(0xFF, 0x9F, 0x43)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GREY = RGBColor(0xB0, 0xB0, 0xB0)
MUTED = RGBColor(0x85, 0x85, 0x85)
GREEN = RGBColor(0x22, 0xC5, 0x5E)
RED = RGBColor(0xEF, 0x44, 0x44)

SW, SH = 13.333, 7.5
prs = Presentation()
prs.slide_width = Inches(SW)
prs.slide_height = Inches(SH)
BLANK = prs.slide_layouts[6]


def slide(bg=BLACK):
    s = prs.slides.add_slide(BLANK)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = bg
    return s


def rect(s, x, y, w, h, fill=CARD, line=BORDER, line_w=1):
    shp = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    shp.line.color.rgb = line
    shp.line.width = Pt(line_w)
    return shp


def text(s, x, y, w, h, value, size=18, color=WHITE, bold=False,
         align=PP_ALIGN.LEFT, font="Arial", valign=MSO_ANCHOR.TOP, spacing=1.0):
    box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.04)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = valign
    for i, line in enumerate(str(value).split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.alignment = align
        p.line_spacing = spacing
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.name = font
        p.font.color.rgb = color
    return box


def kicker(s, label, x=0.8, y=0.45):
    rect(s, x, y, 0.06, 0.32, ORANGE, ORANGE, 0)
    text(s, x + 0.18, y - 0.03, 8, 0.4, label.upper(), 12, ORANGE, True)


def heading(s, title, subtitle=None, y=0.95):
    text(s, 0.8, y, 11.8, 0.8, title, 34, WHITE, True)
    if subtitle:
        text(s, 0.8, y + 0.72, 11.8, 0.5, subtitle, 15, GREY)


def footer(s, n):
    rect(s, 0, SH - 0.32, SW, 0.02, BORDER, BORDER, 0)
    text(s, 0.8, SH - 0.28, 9, 0.22, "PAYFLOW  ·  Simulated environment · no real money or banking credentials", 9, MUTED)
    text(s, SW - 1.4, SH - 0.28, 0.6, 0.22, f"{n:02d}", 9, ORANGE, True, PP_ALIGN.RIGHT)


def card(s, x, y, w, h, title, body, accent=ORANGE, icon=""):
    rect(s, x, y, w, h, CARD)
    rect(s, x, y, w, 0.045, accent, accent, 0)
    if icon:
        text(s, x + 0.22, y + 0.18, 0.5, 0.45, icon, 22, accent, True)
        ty = y + 0.68
    else:
        ty = y + 0.22
    text(s, x + 0.22, ty, w - 0.44, 0.42, title, 17, WHITE, True)
    text(s, x + 0.22, ty + 0.46, w - 0.44, h - (ty - y) - 0.55, body, 13, GREY, spacing=1.12)


def badge(s, x, y, w, label, color=ORANGE):
    rect(s, x, y, w, 0.32, ELEV, color, 1)
    text(s, x + 0.06, y + 0.04, w - 0.12, 0.24, label, 10, color, True, PP_ALIGN.CENTER)


# ---------------------------------------------------------------- 1. Title
s = slide()
rect(s, 0.8, 1.15, 0.95, 0.95, ORANGE, ORANGE, 0)
text(s, 0.8, 1.28, 0.95, 0.6, "P", 40, BLACK, True, PP_ALIGN.CENTER)
text(s, 1.95, 1.38, 6, 0.6, "PAYFLOW", 30, WHITE, True)
text(s, 1.97, 1.92, 6, 0.3, "UNIFIED PAYMENTS & IMMUTABLE LEDGER", 11, ORANGE2, True)
kicker(s, "Simulated payments infrastructure", 0.8, 2.5)
text(s, 0.8, 3.05, 11.6, 1.7, "Move money fast.\nKeep the books honest.", 46, WHITE, True, spacing=1.02)
text(s, 0.8, 4.95, 8.2, 0.8,
     "UPI-style payments backed by a permanent, balanced, double-entry ledger.", 17, GREY)
rect(s, 0.8, 5.9, 3.3, 0.55, ORANGE, ORANGE, 0)
text(s, 0.8, 6.02, 3.3, 0.3, "Get Started  →", 15, BLACK, True, PP_ALIGN.CENTER)
footer(s, 1)

# ---------------------------------------------------------------- 2. What is it
s = slide()
kicker(s, "The product")
heading(s, "A payments app with an accountant inside",
        "Every rupee has a source and a destination — written down permanently.")
card(s, 0.8, 2.0, 3.75, 2.0, "Send & receive", "Pay by VPA, phone number, username or a saved beneficiary.", ORANGE, "⌁")
card(s, 4.78, 2.0, 3.75, 2.0, "Collect & checkout", "Raise approval-based collect requests; scan merchant QR codes.", ORANGE2, "▣")
card(s, 8.76, 2.0, 3.75, 2.0, "Bills & records", "Eight simulated biller categories with instant digital receipts.", GREEN, "⚡")
rect(s, 0.8, 4.4, 11.7, 1.5, SURFACE)
text(s, 1.05, 4.62, 11.2, 0.4, "Built on three promises", 18, WHITE, True)
for i, (a, b) in enumerate([
    ("01  Precise to the paise", "No floating-point money maths"),
    ("02  Append-only journal", "Corrections are linked entries"),
    ("03  Zero-sum by design", "Trial balance always equals zero"),
]):
    text(s, 1.05 + i * 3.85, 5.1, 3.6, 0.32, a, 13, ORANGE, True)
    text(s, 1.05 + i * 3.85, 5.42, 3.6, 0.3, b, 11, GREY)
footer(s, 2)

# ---------------------------------------------------------------- 3. Problem -> solution
s = slide()
kicker(s, "Why it exists")
heading(s, "Payments are easy. Proof is hard.")
rect(s, 0.8, 2.0, 5.65, 3.9, CARD)
text(s, 1.1, 2.25, 5, 0.4, "WITHOUT A LEDGER", 16, RED, True)
for i, t in enumerate([
    "A number can change silently",
    "A wrong payment can be deleted",
    "Nobody can prove the books balance",
    "Two spends can use the same balance",
]):
    text(s, 1.1, 2.9 + i * 0.62, 5.0, 0.4, "✕   " + t, 15, GREY)
rect(s, 6.85, 2.0, 5.65, 3.9, CARD)
rect(s, 6.85, 2.0, 5.65, 0.045, ORANGE, ORANGE, 0)
text(s, 7.15, 2.25, 5, 0.4, "WITH PAYFLOW", 16, ORANGE, True)
for i, t in enumerate([
    "Every entry is permanent and linked",
    "Debits always equal credits",
    "Reconciliation proves expected = cached",
    "Locks serialize every posting",
]):
    text(s, 7.15, 2.9 + i * 0.62, 5.0, 0.4, "✓   " + t, 15, WHITE)
footer(s, 3)

# ---------------------------------------------------------------- 4. Features
s = slide()
kicker(s, "One platform")
heading(s, "Every payment flow, one calm workspace")
features = [
    ("Send & receive", "Pay any VPA, phone or saved contact in one balanced posting.", "⌁"),
    ("QR checkout", "Static or amount-specific QR with verified merchant directory.", "▣"),
    ("Collect requests", "Pull payments that need explicit payer approval.", "⇄"),
    ("Bills & recharges", "Eight simulated categories with instant receipts.", "⚡"),
    ("Transaction history", "Search, filter, CSV export and downloadable receipts.", "≡"),
    ("Live analytics", "Pandas + Matplotlib charts computed from the journal.", "▥"),
]
for i, (t, b, ic) in enumerate(features):
    x = 0.8 + (i % 3) * 4.0
    y = 2.0 + (i // 3) * 2.15
    card(s, x, y, 3.75, 1.9, t, b, ORANGE if i % 2 == 0 else ORANGE2, ic)
footer(s, 4)

# ---------------------------------------------------------------- 5. Flow diagram
s = slide()
kicker(s, "Under the hood")
heading(s, "A payment becomes a permanent record")
steps = [
    ("01", "Initiate", "VPA, QR or request"),
    ("02", "Validate", "Funds, limits, roles"),
    ("03", "Post", "Balanced journal lines"),
    ("04", "Reconcile", "Balances + receipts"),
]
for i, (n, t, b) in enumerate(steps):
    x = 0.8 + i * 3.1
    rect(s, x, 2.35, 2.75, 1.75, CARD)
    rect(s, x, 2.35, 2.75, 0.045, ORANGE, ORANGE, 0)
    text(s, x + 0.2, 2.55, 2.3, 0.4, n, 20, ORANGE, True)
    text(s, x + 0.2, 3.0, 2.3, 0.35, t, 17, WHITE, True)
    text(s, x + 0.2, 3.42, 2.3, 0.5, b, 12, GREY)
    if i < 3:
        text(s, x + 2.78, 3.0, 0.35, 0.4, "→", 22, ORANGE2, True, PP_ALIGN.CENTER)
rect(s, 0.8, 4.55, 11.7, 1.35, SURFACE)
text(s, 1.1, 4.8, 11.1, 0.7, "Σ Debits   =   Σ Credits", 32, ORANGE, True, PP_ALIGN.CENTER)
text(s, 1.1, 5.45, 11.1, 0.3, "Checked before every write. Always zero difference.", 13, GREY, align=PP_ALIGN.CENTER)
footer(s, 5)

# ---------------------------------------------------------------- 6. Ledger rules
s = slide()
kicker(s, "The core engine")
heading(s, "An honest ledger, by construction")
rules = [
    ("Integer paise", "₹100.50 is stored as 10050 — no floating-point drift."),
    ("Append-only", "Entries are never edited or deleted; corrections are new linked entries."),
    ("Reversals & refunds", "Invert or return funds with a new balanced entry tied to the original."),
    ("No overdraft", "Projected balance is validated inside the locked critical section."),
    ("Atomic writes", "Temp file → fsync → replace → directory fsync."),
    ("Zero-sum", "Trial balance difference is 0 across all accounts."),
]
for i, (t, b) in enumerate(rules):
    x = 0.8 + (i % 2) * 6.05
    y = 2.0 + (i // 2) * 1.5
    card(s, x, y, 5.75, 1.3, t, b, ORANGE if i % 2 == 0 else GREEN)
footer(s, 6)

# ---------------------------------------------------------------- 7. Reconciliation
s = slide()
kicker(s, "Proof over promises")
heading(s, "Reconciliation you can trust")
rows = [
    ("Customer wallet", "payment", "—", "BALANCED"),
    ("Merchant settlement", "—", "payment", "BALANCED"),
    ("Platform fees", "fee", "—", "BALANCED"),
    ("Utility settlement", "—", "bill", "BALANCED"),
]
cols = [0.9, 4.4, 7.2, 9.2, 11.3]
text(s, cols[1], 2.05, 3, 0.3, "ACCOUNT", 11, MUTED, True)
text(s, cols[2], 2.05, 2, 0.3, "DEBIT", 11, MUTED, True)
text(s, cols[3], 2.05, 2, 0.3, "CREDIT", 11, MUTED, True)
text(s, cols[4], 2.05, 2, 0.3, "STATUS", 11, MUTED, True)
for i, (name, dr, cr, st) in enumerate(rows):
    y = 2.5 + i * 0.78
    rect(s, 0.8, y, 11.7, 0.66, CARD if i % 2 == 0 else SURFACE, BORDER)
    text(s, cols[1], y + 0.16, 3, 0.3, name, 14, WHITE)
    text(s, cols[2], y + 0.16, 2, 0.3, dr, 13, ORANGE2)
    text(s, cols[3], y + 0.16, 2, 0.3, cr, 13, ORANGE2)
    badge(s, cols[4], y + 0.15, 1.1, st, GREEN)
rect(s, 0.8, 5.85, 11.7, 0.6, ELEV)
text(s, 1.0, 6.0, 11.2, 0.3, "Expected balance = Opening + Debits − Credits   must equal cached balance", 14, WHITE, align=PP_ALIGN.CENTER)
footer(s, 7)

# ---------------------------------------------------------------- 8. Security
s = slide()
kicker(s, "Security")
heading(s, "Quietly strict where it matters")
sec = [
    ("Argon2id passwords", "64 MB memory cost, unique 16-byte salt, no plaintext."),
    ("TOTP MFA", "RFC 6238 codes; secrets encrypted with AES-256-GCM."),
    ("Server-side sessions", "Opaque token in HttpOnly cookie; only SHA-256 digest stored."),
    ("Role-based access", "Customer, Merchant, Operator, Auditor, Admin — enforced server-side."),
]
for i, (t, b) in enumerate(sec):
    card(s, 0.8 + (i % 2) * 6.05, 2.0 + (i // 2) * 1.9, 5.75, 1.7, t, b,
         ORANGE if i % 2 == 0 else GREEN)
text(s, 0.8, 6.05, 11.7, 0.4,
     "JWT is intentionally not used — opaque sessions allow instant revocation.", 13, ORANGE2)
footer(s, 8)

# ---------------------------------------------------------------- 9. Stack
s = slide()
kicker(s, "Technology")
heading(s, "A self-contained, industry-shaped stack")
cols = [
    ("BACKEND", ["Python 3 + OOP", "FastAPI + Uvicorn", "Pydantic v2 validation", "59 REST endpoints"]),
    ("STORAGE & SAFETY", ["13 JSON stores", "Atomic writes + fsync", "fcntl locks + RLock", "Append-only journal"]),
    ("FRONTEND & DATA", ["HTML5 + CSS3 + Vanilla JS", "Black/orange design system", "Pandas + Matplotlib SVG", "Pytest · 27 tests"]),
]
for i, (title, items) in enumerate(cols):
    x = 0.8 + i * 4.0
    rect(s, x, 2.0, 3.75, 3.7, CARD)
    rect(s, x, 2.0, 3.75, 0.045, ORANGE, ORANGE, 0)
    text(s, x + 0.22, 2.25, 3.3, 0.4, title, 15, ORANGE, True)
    for j, it in enumerate(items):
        text(s, x + 0.22, 2.85 + j * 0.6, 3.3, 0.45, "›  " + it, 14, WHITE if j % 2 == 0 else GREY)
footer(s, 9)

# ---------------------------------------------------------------- 10. Architecture
s = slide()
kicker(s, "Architecture")
heading(s, "One request, end to end")
layers = [
    ("BROWSER", "HTML · CSS · Vanilla JS  —  fetch('/api/...') + HttpOnly cookie"),
    ("UVICORN → FASTAPI", "Pydantic validation  →  session check  →  role check"),
    ("SERVICES", "auth · wallet · payment · ledger · request · bill · analytics"),
    ("CORE", "file_lock ( flock )  +  json_store ( atomic write )"),
    ("DATA", "13 JSON stores  —  entries.json is the source of truth"),
]
for i, (t, b) in enumerate(layers):
    y = 1.95 + i * 0.92
    rect(s, 1.5, y, 10.3, 0.72, CARD if i % 2 == 0 else SURFACE)
    text(s, 1.75, y + 0.08, 2.5, 0.3, t, 13, ORANGE, True)
    text(s, 4.3, y + 0.08, 7.2, 0.45, b, 13, WHITE)
    if i < 4:
        text(s, 6.4, y + 0.72, 0.5, 0.2, "↓", 14, ORANGE2, True, PP_ALIGN.CENTER)
footer(s, 10)

# ---------------------------------------------------------------- 11. Analytics
s = slide()
kicker(s, "Analytics")
heading(s, "Charts that come from the journal, not imagination")
card(s, 0.8, 2.0, 5.75, 1.7, "Interactive charts", "6M/12M cash flow, 7/14/30D velocity, category donut, status mix.", ORANGE, "▥")
card(s, 6.85, 2.0, 5.75, 1.7, "Expense & oddities", "Money out, corrections, large outflows, off-hours and unusual activity.", ORANGE2, "◎")
card(s, 0.8, 4.0, 5.75, 1.7, "Reconciliation", "Searchable, sortable table — expected vs cached for every account.", GREEN, "✓")
card(s, 6.85, 4.0, 5.75, 1.7, "Downloads", "Chart SVG, receipts HTML and reconciliation CSV exports.", ORANGE, "⇩")
text(s, 0.8, 6.1, 11.7, 0.35, "Pandas aggregates raw lines; Matplotlib (Agg) renders base64 SVG on the server.", 13, GREY)
footer(s, 11)

# ---------------------------------------------------------------- 12. Live facts
s = slide()
kicker(s, "Live system facts")
heading(s, "Small system, real engineering")
facts = [("19", "demo users"), ("59", "API endpoints"), ("13", "JSON stores"),
         ("5", "roles"), ("27", "passing tests"), ("0", "trial-balance difference")]
for i, (n, l) in enumerate(facts):
    x = 0.8 + (i % 3) * 4.0
    y = 2.15 + (i // 3) * 2.1
    rect(s, x, y, 3.75, 1.8, CARD)
    text(s, x + 0.25, y + 0.22, 3.2, 0.85, n, 44, ORANGE if i % 2 == 0 else GREEN, True)
    text(s, x + 0.25, y + 1.15, 3.2, 0.35, l, 14, GREY)
footer(s, 12)

# ---------------------------------------------------------------- 13. How it works
s = slide()
kicker(s, "Getting started")
heading(s, "From zero to settled in three steps")
for i, (t, b) in enumerate([
    ("Create your account", "Register as customer or merchant — wallet and ledger account are provisioned together."),
    ("Move money", "Send to a VPA, scan a merchant QR, approve a collect request or pay a simulated bill."),
    ("See the whole picture", "Review receipts, charts and reconciliation built from the immutable journal."),
]):
    x = 0.8 + i * 4.0
    rect(s, x, 2.2, 3.75, 2.7, CARD)
    text(s, x + 0.25, 2.45, 3.2, 0.6, f"0{i+1}", 34, ORANGE, True)
    text(s, x + 0.25, 3.15, 3.2, 0.4, t, 17, WHITE, True)
    text(s, x + 0.25, 3.65, 3.2, 1.0, b, 13, GREY, spacing=1.1)
rect(s, 0.8, 5.35, 11.7, 0.85, ELEV)
text(s, 1.05, 5.6, 11.2, 0.4, "Demo login:  aditi_sharma / Customer@123      ·      admin / Admin@12345", 16, WHITE, align=PP_ALIGN.CENTER)
footer(s, 13)

# ---------------------------------------------------------------- 14. Closing CTA
s = slide()
rect(s, 0.8, 1.0, 11.7, 5.6, CARD, ORANGE, 1)
text(s, 0.8, 1.5, 11.7, 0.35, "READY WHEN YOU ARE", 12, ORANGE, True, PP_ALIGN.CENTER)
text(s, 0.8, 2.1, 11.7, 1.4, "See what a ledger that always balances feels like.", 36, WHITE, True, PP_ALIGN.CENTER)
text(s, 1.6, 3.7, 10.1, 0.9,
     "Create an account and make your first simulated payment in minutes.\nNo real money, no real credentials — just a clean payments workspace.",
     15, GREY, align=PP_ALIGN.CENTER, spacing=1.2)
rect(s, 4.55, 4.95, 4.2, 0.6, ORANGE, ORANGE, 0)
text(s, 4.55, 5.1, 4.2, 0.32, "Create your account  →", 15, BLACK, True, PP_ALIGN.CENTER)
text(s, 0.8, 5.95, 11.7, 0.35, "PAYFLOW · github.com/sohraabpstju26-star/ojt-project-", 12, ORANGE2, align=PP_ALIGN.CENTER)
footer(s, 14)

prs.save(OUT)
print(f"Created: {OUT}")
