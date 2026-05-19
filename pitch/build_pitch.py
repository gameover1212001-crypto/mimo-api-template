"""
MiMo Agent Stack - Pitch Deck PDF Generator
Generates a professional pitch deck for Xiaomi MiMo 100T application
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, KeepTogether
)
from reportlab.pdfgen import canvas
from reportlab.platypus.flowables import HRFlowable, Flowable

# ─── COLORS ───
BG = HexColor("#0A0B0F")
PANEL = HexColor("#13151B")
ACCENT = HexColor("#FF6B00")  # Xiaomi orange
ACCENT_2 = HexColor("#7170FF")
TEXT = HexColor("#F5F6F8")
MUTED = HexColor("#9CA3AF")
SUBTLE = HexColor("#6B7280")
SUCCESS = HexColor("#10B981")
LINE = HexColor("#1F2230")

OUTPUT = "/home/ubuntu/mimo-api-template/pitch/MiMo_Agent_Stack_Pitch.pdf"

# ─── PAGE BG ───
def draw_bg(canv, doc):
    canv.saveState()
    canv.setFillColor(BG)
    canv.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    # decorative side bar
    canv.setFillColor(ACCENT)
    canv.rect(0, A4[1] - 8, A4[0], 8, fill=1, stroke=0)
    # footer
    canv.setFillColor(MUTED)
    canv.setFont("Helvetica", 8)
    canv.drawString(2 * cm, 1 * cm, "MiMo Agent Stack — by gameover1212001-crypto")
    canv.drawRightString(A4[0] - 2 * cm, 1 * cm, f"Page {canv.getPageNumber()}")
    canv.restoreState()

# ─── STYLES ───
styles = getSampleStyleSheet()

H1 = ParagraphStyle('H1', parent=styles['Heading1'],
    fontName='Helvetica-Bold', fontSize=32, leading=38,
    textColor=TEXT, spaceAfter=10, alignment=TA_LEFT)

H2 = ParagraphStyle('H2', parent=styles['Heading2'],
    fontName='Helvetica-Bold', fontSize=20, leading=24,
    textColor=TEXT, spaceAfter=8, alignment=TA_LEFT)

H3 = ParagraphStyle('H3', parent=styles['Heading3'],
    fontName='Helvetica-Bold', fontSize=14, leading=18,
    textColor=ACCENT, spaceAfter=6, alignment=TA_LEFT)

BODY = ParagraphStyle('BODY', parent=styles['BodyText'],
    fontName='Helvetica', fontSize=11, leading=16,
    textColor=TEXT, spaceAfter=6, alignment=TA_LEFT)

MUTED_S = ParagraphStyle('MUTED', parent=BODY,
    textColor=MUTED, fontSize=10, leading=14)

ACCENT_S = ParagraphStyle('ACCENT', parent=BODY,
    textColor=ACCENT, fontSize=11, fontName='Helvetica-Bold')

CODE = ParagraphStyle('CODE', parent=styles['Code'],
    fontName='Courier', fontSize=9, leading=12,
    textColor=HexColor("#A5B4FC"), backColor=PANEL,
    borderColor=LINE, borderWidth=1, borderPadding=8,
    spaceAfter=8)

TITLE = ParagraphStyle('TITLE', parent=styles['Title'],
    fontName='Helvetica-Bold', fontSize=44, leading=52,
    textColor=TEXT, alignment=TA_LEFT, spaceAfter=4)

SUBTITLE = ParagraphStyle('SUBTITLE', parent=styles['Title'],
    fontName='Helvetica', fontSize=18, leading=24,
    textColor=ACCENT, alignment=TA_LEFT, spaceAfter=20)

# ─── HELPERS ───
def hr():
    return HRFlowable(width="100%", thickness=0.6, color=LINE, spaceBefore=8, spaceAfter=10)

def chip(text, color=ACCENT):
    return Paragraph(
        f'<font color="{color.hexval()}" size="10"><b>{text}</b></font>',
        BODY
    )

def panel(content_paragraphs):
    """Wrap content in a panel-like Table."""
    tbl = Table([[content_paragraphs]], colWidths=[16*cm])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PANEL),
        ('BOX', (0,0), (-1,-1), 0.6, LINE),
        ('LEFTPADDING', (0,0), (-1,-1), 14),
        ('RIGHTPADDING', (0,0), (-1,-1), 14),
        ('TOPPADDING', (0,0), (-1,-1), 12),
        ('BOTTOMPADDING', (0,0), (-1,-1), 12),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    return tbl

def kv_table(rows):
    """Two-column key-value styled table."""
    data = []
    for k, v in rows:
        data.append([
            Paragraph(f'<font color="{MUTED.hexval()}">{k}</font>', BODY),
            Paragraph(f'<font color="{TEXT.hexval()}"><b>{v}</b></font>', BODY),
        ])
    tbl = Table(data, colWidths=[5*cm, 11*cm])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PANEL),
        ('BOX', (0,0), (-1,-1), 0.6, LINE),
        ('LINEBELOW', (0,0), (-1,-2), 0.4, LINE),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    return tbl

# ─── BUILD ───
import os
os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)

doc = SimpleDocTemplate(
    OUTPUT, pagesize=A4,
    leftMargin=2.5*cm, rightMargin=2.5*cm,
    topMargin=2.5*cm, bottomMargin=2*cm,
    title="MiMo Agent Stack — Pitch Deck",
    author="gameover1212001-crypto",
)

story = []

# ── COVER ──
story.append(Spacer(1, 3*cm))
story.append(Paragraph("MiMo Agent Stack", TITLE))
story.append(Paragraph("Production-grade Python toolkit for Xiaomi MiMo V2.5", SUBTITLE))
story.append(hr())
story.append(Paragraph(
    '<font color="#9CA3AF" size="11">'
    'A bilingual, fully-tested SDK + CLI + closed-loop agent template — '
    'built to ship real workloads on the MiMo Open Platform.</font>',
    BODY))
story.append(Spacer(1, 0.6*cm))
story.append(panel([
    Paragraph(f'<font color="{ACCENT.hexval()}" size="11"><b>Submission for:</b></font>', BODY),
    Spacer(1, 4),
    Paragraph(f'<font color="{TEXT.hexval()}" size="14"><b>Xiaomi MiMo Orbit 100T Token Plan</b></font>', BODY),
    Spacer(1, 6),
    Paragraph(f'<font color="{MUTED.hexval()}" size="10">'
              f'Window: 28 Apr 2026 – 28 May 2026 · Total Pool: 100T tokens</font>', BODY),
]))
story.append(Spacer(1, 1.5*cm))
story.append(kv_table([
    ("Submitter", "gameover1212001-crypto"),
    ("Email", "gameover1212001@gmail.com"),
    ("Repository", "github.com/gameover1212001-crypto/mimo-api-template"),
    ("Status", "Production-ready · 3/3 tests passing"),
    ("Stack", "Python 3.11 · MIT license · MiMo V2.5"),
]))
story.append(PageBreak())

# ── 01 PROBLEM ──
story.append(Paragraph("01 · The Problem", H1))
story.append(hr())
story.append(Paragraph(
    "Most teams that want to ship with a frontier reasoning model still hit the same three walls.",
    MUTED_S))
story.append(Spacer(1, 6))
story.append(panel([
    Paragraph('<b><font color="#FF6B00">1. Glue-code overhead</font></b>', BODY),
    Paragraph("Every team rebuilds the same HTTP client, retry logic, "
              "streaming parser, and config loader before touching real product code.", BODY),
    Spacer(1, 6),
    Paragraph('<b><font color="#FF6B00">2. Closed-loop is hard</font></b>', BODY),
    Paragraph("Agentic workflows look great in demos, then break in production "
              "because validation, sandboxing and rollback are bolted on, not designed in.", BODY),
    Spacer(1, 6),
    Paragraph('<b><font color="#FF6B00">3. Multimodal + TTS = three SDKs</font></b>', BODY),
    Paragraph("Reasoning, vision, and audio are usually three separate libraries with "
              "incompatible types. Devs ship one of them and skip the rest.", BODY),
]))
story.append(PageBreak())

# ── 02 SOLUTION ──
story.append(Paragraph("02 · The Solution", H1))
story.append(hr())
story.append(Paragraph(
    "<b>MiMo Agent Stack</b> is a single, opinionated, typed Python package that "
    "covers chat, multimodal, TTS, and a worked closed-loop agent example — "
    "ready to be forked and shipped.",
    BODY))
story.append(Spacer(1, 6))
story.append(panel([
    Paragraph('<b><font color="#10B981">✓ Typed MiMo client</font></b> — chat, vision, TTS in one SDK.', BODY),
    Paragraph('<b><font color="#10B981">✓ Productive CLI</font></b> — <font face="Courier">mimo ask · mimo tts · mimo ingest</font>.', BODY),
    Paragraph('<b><font color="#10B981">✓ Closed-loop refactor agent</font></b> — generates patches, runs tests, retries on red.', BODY),
    Paragraph('<b><font color="#10B981">✓ Bilingual docs (EN + ID)</font></b> — onboarding under 5 minutes.', BODY),
    Paragraph('<b><font color="#10B981">✓ Pytest suite hijau</font></b> — every release ships green.', BODY),
    Paragraph('<b><font color="#10B981">✓ MIT license</font></b> — drop-in for internal and OSS teams.', BODY),
]))
story.append(PageBreak())

# ── 03 ARCHITECTURE ──
story.append(Paragraph("03 · Architecture", H1))
story.append(hr())
story.append(Paragraph(
    "Three layers, no surprises. Each layer is independently testable and swappable.",
    MUTED_S))
story.append(Spacer(1, 8))
arch_data = [
    ["Layer", "Module", "Responsibility"],
    ["Transport", "mimo.client", "HTTP, auth, retries, streaming, errors"],
    ["Domain", "mimo.cli", "Chat / TTS / multimodal commands"],
    ["Agentic", "examples.refactor_agent", "Closed-loop: propose → validate → ship"],
]
tbl = Table(arch_data, colWidths=[3.5*cm, 5*cm, 8.5*cm])
tbl.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), ACCENT),
    ('TEXTCOLOR', (0,0), (-1,0), white),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,0), 10),
    ('BACKGROUND', (0,1), (-1,-1), PANEL),
    ('TEXTCOLOR', (0,1), (-1,-1), TEXT),
    ('FONTSIZE', (0,1), (-1,-1), 10),
    ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
    ('GRID', (0,0), (-1,-1), 0.4, LINE),
    ('LEFTPADDING', (0,0), (-1,-1), 10),
    ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ('TOPPADDING', (0,0), (-1,-1), 8),
    ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
]))
story.append(tbl)
story.append(Spacer(1, 14))
story.append(Paragraph("Code surface example", H3))
story.append(Paragraph(
    "<font face='Courier'>"
    "from mimo import MiMoClient<br/>"
    "client = MiMoClient.from_env()<br/>"
    "reply = client.chat(messages=[{'role':'user','content':'Refactor this fn'}])<br/>"
    "print(reply.content)"
    "</font>",
    CODE))
story.append(PageBreak())

# ── 04 USE CASES ──
story.append(Paragraph("04 · Real Use Cases", H1))
story.append(hr())
story.append(panel([
    Paragraph('<b><font color="#FF6B00">A. Code analysis &amp; refactor PRs</font></b>', BODY),
    Paragraph("Scan repos for technical debt, propose patches, run unit tests, open PRs only when green.", BODY),
    Spacer(1, 6),
    Paragraph('<b><font color="#FF6B00">B. Multimodal doc ingestion</font></b>', BODY),
    Paragraph("Parse architecture diagrams + spec PDFs into structured JSON for downstream agents.", BODY),
    Spacer(1, 6),
    Paragraph('<b><font color="#FF6B00">C. TTS developer briefings</font></b>', BODY),
    Paragraph("Daily summary of incidents, deploys, and PR queue, voiced via MiMo TTS for async standups.", BODY),
]))
story.append(PageBreak())

# ── 05 TOKEN PLAN ──
story.append(Paragraph("05 · Token Consumption Plan", H1))
story.append(hr())
story.append(kv_table([
    ("Current daily usage", "~3,000,000 tokens / day"),
    ("Phase 1 (week 1–2)", "Refactor agent on 5 OSS repos · 50M tokens"),
    ("Phase 2 (week 3–4)", "Multimodal ingestion suite · 80M tokens"),
    ("Phase 3 (post-100T)", "Benchmark publication: MiMo vs Claude vs GPT · 200M tokens"),
    ("Target steady-state", "50,000,000 tokens / month sustained"),
]))
story.append(Spacer(1, 14))
story.append(Paragraph(
    "Every phase produces a public artefact (repo branch, blog post, benchmark CSV) so "
    "Xiaomi can verify how the allocation was spent.",
    MUTED_S))
story.append(PageBreak())

# ── 06 DELIVERABLES ──
story.append(Paragraph("06 · What You Get Back", H1))
story.append(hr())
story.append(panel([
    Paragraph('<b><font color="#10B981">→ Open-source SDK + CLI</font></b> — MIT, indexable on PyPI.', BODY),
    Paragraph('<b><font color="#10B981">→ Public benchmark suite</font></b> — MiMo vs frontier models on agentic coding.', BODY),
    Paragraph('<b><font color="#10B981">→ Tutorials</font></b> — bilingual EN + ID, video walkthroughs.', BODY),
    Paragraph('<b><font color="#10B981">→ Case study</font></b> — written report on closed-loop refactor wins.', BODY),
    Paragraph('<b><font color="#10B981">→ Integrations</font></b> — Claude Code, Cursor, OpenClaw recipes.', BODY),
]))
story.append(PageBreak())

# ── 07 ABOUT ──
story.append(Paragraph("07 · About", H1))
story.append(hr())
story.append(kv_table([
    ("Lead", "gameover1212001-crypto"),
    ("Background", "Independent dev · agent infra · LLM tooling"),
    ("Contact", "gameover1212001@gmail.com"),
    ("Repository", "github.com/gameover1212001-crypto/mimo-api-template"),
    ("License", "MIT"),
    ("Tools used", "Cursor · Claude Code · OpenClaw · Playwright · pytest"),
]))
story.append(Spacer(1, 12))
story.append(Paragraph(
    "Independent builder shipping real Python infra. Strong preference for typed, "
    "tested, boring code that survives production. Comfortable with multi-agent "
    "orchestration, closed-loop validation, and Linux ops.",
    BODY))
story.append(Spacer(1, 16))
story.append(panel([
    Paragraph(f'<font color="{ACCENT.hexval()}" size="14"><b>Ready to ship · Ready to scale</b></font>', BODY),
    Paragraph(f'<font color="{MUTED.hexval()}" size="10">Allocation requested: tier appropriate to phase plan above.</font>', BODY),
]))

# ─── RENDER ───
doc.build(story, onFirstPage=draw_bg, onLaterPages=draw_bg)
print("PDF generated:", OUTPUT)
import os
print("Size:", os.path.getsize(OUTPUT), "bytes")
