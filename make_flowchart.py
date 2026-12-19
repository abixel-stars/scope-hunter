#!/usr/bin/env python3
"""scope-hunter flowchart renderer. Output: flowchart.jpg"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1800, 3650
BG = (248, 249, 251)
INK = (23, 32, 48)
MUTED = (96, 110, 130)
NAVY = (22, 42, 74)
TEAL = (13, 122, 120)
TEAL_BG = (232, 245, 244)
AMBER = (180, 110, 10)
AMBER_BG = (253, 243, 226)
RED = (176, 42, 42)
RED_BG = (252, 236, 236)
GREEN = (27, 122, 62)
GREEN_BG = (233, 247, 238)
LINE = (148, 163, 184)
WHITE = (255, 255, 255)
BORDER = (203, 213, 225)

FD = "/usr/share/fonts/truetype/noto/"
def font(size, bold=False):
    return ImageFont.truetype(FD + ("NotoSans-Bold.ttf" if bold else "NotoSans-Regular.ttf"), size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

d.rectangle([0, 0, W, 190], fill=NAVY)
d.rectangle([0, 190, W, 198], fill=TEAL)
d.text((90, 48), "scope-hunter", font=font(72, True), fill=WHITE)
d.text((92, 132), "BUG BOUNTY WORKFLOW  ·  12 SKILLS  ·  SCOPE FIRST, PAYOUT CHECKED", font=font(27), fill=(168, 196, 222))
d.text((W - 90, 62), "v1.0", font=font(34, True), fill=(168, 196, 222), anchor="ra")
d.text((W - 90, 108), "2026-12-19", font=font(27), fill=(168, 196, 222), anchor="ra")

CX = 760

def center_text(x, y, text, f, fill=INK):
    d.text((x, y), text, font=f, fill=fill, anchor="mm")

def arrow(x1, y1, x2, y2, color=LINE, width=4):
    d.line([x1, y1, x2, y2], fill=color, width=width)
    ang = math.atan2(y2 - y1, x2 - x1)
    for da in (2.75, -2.75):
        d.line([x2, y2, x2 + 20 * math.cos(ang + da), y2 + 20 * math.sin(ang + da)], fill=color, width=width)

def elbow(points, color=LINE, width=4):
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        d.line([x1, y1, x2, y2], fill=color, width=width)
    (x1, y1), (x2, y2) = points[-2], points[-1]
    ang = math.atan2(y2 - y1, x2 - x1)
    for da in (2.75, -2.75):
        d.line([x2, y2, x2 + 20 * math.cos(ang + da), y2 + 20 * math.sin(ang + da)], fill=color, width=width)

def node(cx, cy, w, h, num, title, sub, fill=WHITE, edge=BORDER, badge=TEAL):
    d.rounded_rectangle([cx - w/2 + 4, cy - h/2 + 6, cx + w/2 + 4, cy + h/2 + 6], 22, fill=(226, 232, 240))
    d.rounded_rectangle([cx - w/2, cy - h/2, cx + w/2, cy + h/2], 22, fill=fill, outline=edge, width=3)
    if num:
        bx, by = cx - w/2 + 52, cy
        d.ellipse([bx - 30, by - 30, bx + 30, by + 30], fill=badge)
        center_text(bx, by + 2, str(num), font(32, True), WHITE)
        tx = cx + 42
    else:
        tx = cx
    center_text(tx, cy - 24, title, font(37, True))
    center_text(tx, cy + 28, sub, font(26), MUTED)

def diamond(cx, cy, w, h, lines):
    pts = [(cx, cy - h/2), (cx + w/2, cy), (cx, cy + h/2), (cx - w/2, cy)]
    d.polygon([(x + 4, y + 6) for x, y in pts], fill=(226, 232, 240))
    d.polygon(pts, fill=AMBER_BG, outline=AMBER, width=3)
    n = len(lines)
    for i, t in enumerate(lines):
        center_text(cx, cy + (i - (n - 1) / 2) * 40, t, font(32, True), (120, 72, 6))

def label(x, y, text, color=MUTED, anchor="mm"):
    d.text((x, y), text, font=font(27, True), fill=color, anchor=anchor)

y = 300
node(CX, y, 620, 104, None, "MULAI · target dari Abi", "satu target, satu sesi", fill=NAVY, edge=NAVY)
d.rounded_rectangle([CX - 310, y - 52, CX + 310, y + 52], 22, fill=NAVY)
center_text(CX, y - 24, "MULAI · target dari Abi", font(37, True), WHITE)
center_text(CX, y + 28, "satu target, satu sesi", font(26), (168, 196, 222))

steps = [
    (1, "scope-check", "scope · reward · KYC · umur · payout"),
    (2, "recon", "route · JS bundle · API map"),
    (3, "js-analysis", "endpoint · sink · postMessage · parameter"),
]
y += 108
arrow(CX, y - 56, CX, y + 6)
node(CX, y + 58, 760, 104, *steps[0])
y1 = y + 58
arrow(CX, y1 + 52, CX, y1 + 118)
diamond(CX, y1 + 218, 520, 200, ["In scope &", "payout aman?"])
dy = y1 + 218
elbow([(CX + 260, dy), (1400, dy)])
label(CX + 330, dy - 34, "TIDAK", RED)
node(1520, dy, 360, 104, None, "STOP", "cari target lain", fill=RED_BG, edge=RED)
label(CX + 44, dy + 138, "YA", GREEN)
arrow(CX, dy + 100, CX, dy + 176)
node(CX, dy + 228, 760, 104, *steps[1])
y2 = dy + 228
arrow(CX, y2 + 52, CX, y2 + 112)
node(CX, y2 + 164, 760, 104, *steps[2])
y3 = y2 + 164

by = y3 + 250
label(CX, y3 + 96, "PILIH JALUR SERANGAN · satu bug class sekali jalan", NAVY)
branches = [
    (4, "web-vuln", "XSS · injection\nredirect · cache"),
    (5, "api-audit", "IDOR · authz\nrate limit · leak"),
    (6, "auth-session", "login · signature\nreplay · fixation"),
    (7, "wallet-web3", "parameter tx\ncontract swap"),
    (8, "smart-contract", "audit kode\nfork lokal · PoC"),
]
bw, gap = 318, 22
total = bw * 5 + gap * 4
x0 = (W - total) / 2
centers = []
for i, (num, title, sub) in enumerate(branches):
    cx = x0 + bw / 2 + i * (bw + gap)
    centers.append(cx)
    elbow([(CX, y3 + 52), (CX, by - 108), (cx, by - 108), (cx, by - 74)])
    d.rounded_rectangle([cx - bw/2 + 4, by - 70 + 6, cx + bw/2 + 4, by + 150 + 6], 20, fill=(226, 232, 240))
    d.rounded_rectangle([cx - bw/2, by - 70, cx + bw/2, by + 150], 20, fill=TEAL_BG, outline=TEAL, width=3)
    d.ellipse([cx - 28, by - 52, cx + 28, by + 4], fill=TEAL)
    center_text(cx, by - 22, str(num), font(30, True), WHITE)
    center_text(cx, by + 30, title, font(31, True))
    for j, line in enumerate(sub.split("\n")):
        center_text(cx, by + 66 + j * 0, "", font(10))
for i, (num, title, sub) in enumerate(branches):
    cx = centers[i]
    for j, line in enumerate(sub.split("\n")):
        center_text(cx, by + 78 + j * 34, line, font(24), MUTED)

my = by + 370
for cx in centers:
    elbow([(cx, by + 150), (cx, my - 130), (CX, my - 130)])
arrow(CX, my - 130, CX, my - 100)
diamond(CX, my, 460, 190, ["Ada", "temuan?"])
elbow([(CX + 230, my), (1660, my), (1660, by - 108), (centers[-1] + 90, by - 108)], color=AMBER)
label(CX + 300, my - 34, "TIDAK · rotasi bug class, catat dead end", AMBER, anchor="lm")
label(CX + 44, my + 128, "YA", GREEN)
arrow(CX, my + 95, CX, my + 168)
node(CX, my + 220, 760, 104, 9, "chaining", "gabung A ke B ke C, naikkan impact")
cy9 = my + 220
arrow(CX, cy9 + 52, CX, cy9 + 112)
node(CX, cy9 + 164, 760, 104, 10, "validation", "7-question gate · known issue · duplicate")
cy10 = cy9 + 164
arrow(CX, cy10 + 52, CX, cy10 + 116)
diamond(CX, cy10 + 212, 440, 190, ["Lolos", "gate?"])
gy = cy10 + 212
elbow([(CX + 220, gy), (1660, gy), (1660, by - 108)], color=AMBER)
label(CX + 290, gy - 34, "TIDAK · balik hunt, jangan maksa report", AMBER, anchor="lm")
label(CX + 44, gy + 128, "YA", GREEN)
arrow(CX, gy + 95, CX, gy + 168)
node(CX, gy + 220, 760, 104, 11, "report-writing", "PoC · impact · reproduksi · fix")
ry = gy + 220
arrow(CX, ry + 52, CX, ry + 112)
node(CX, ry + 164, 760, 104, 12, "payout-check", "wallet · KYC · umur · metode bayar")
py = ry + 164
arrow(CX, py + 52, CX, py + 112)
node(CX, py + 164, 760, 104, None, "SUBMIT oleh Abi", "pantau triage, jawab pertanyaan", fill=NAVY, edge=NAVY)
d.rounded_rectangle([CX - 380, py + 112, CX + 380, py + 216], 22, fill=NAVY)
center_text(CX, py + 140, "SUBMIT oleh Abi", font(37, True), WHITE)
center_text(CX, py + 192, "pantau triage, jawab pertanyaan", font(26), (168, 196, 222))
sy = py + 164
arrow(CX, sy + 52, CX, sy + 116)
diamond(CX, sy + 212, 440, 190, ["Hasil?"])
hy = sy + 212
elbow([(CX + 220, hy), (1660, hy), (1660, by - 108)], color=RED)
label(CX + 290, hy - 34, "DITOLAK · catat alasan, balik hunt", RED, anchor="lm")
label(CX + 56, hy + 128, "DIBAYAR", GREEN)
arrow(CX, hy + 95, CX, hy + 168)
node(CX, hy + 220, 760, 104, None, "CATAT HASIL", "update skill dari temuan nyata", fill=GREEN_BG, edge=GREEN)

fy = H - 118
d.line([90, fy - 34, W - 90, fy - 34], fill=BORDER, width=3)
d.text((90, fy), "ATURAN:  scope selalu pertama  ·  validation gagal = balik hunt  ·  payout dicek sebelum submit  ·  submit akun Abi sendiri",
       font=font(27, True), fill=NAVY)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "flowchart.jpg")
img.save(out, "JPEG", quality=92)
print(out, img.size)
