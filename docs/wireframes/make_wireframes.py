#!/usr/bin/env python3
"""Generates low-fidelity wireframes (editable SVG) for desktop and mobile. Run: python3 make_wireframes.py"""
from pathlib import Path

OUT = Path(__file__).resolve().parent
STYLE = 'fill="#F0EEE6" stroke="#B0AEA5" stroke-width="2"'


def box(x, y, w, h, label="", fill="#F0EEE6", rx=8, size=16, anchor="middle", bold=False):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#B0AEA5" stroke-width="2"/>'
    if label:
        tx = x + w / 2 if anchor == "middle" else x + 12
        s += f'<text x="{tx}" y="{y + h / 2 + 5}" text-anchor="{anchor}" font-family="Arial" font-size="{size}" fill="#141413" font-weight="{700 if bold else 400}">{label}</text>'
    return s


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">'
            f'<rect width="{w}" height="{h}" fill="#FAF9F5"/>{body}</svg>')


def desktop_home():
    b = box(20, 20, 1160, 56, "", rx=0)
    b += box(34, 30, 36, 36, "SN", "#D97757", rx=18, size=13, bold=True)
    for i, n in enumerate(["Home", "Education", "Projects", "About me", "Contact"]):
        b += box(100 + i * 110, 34, 100, 28, n, "#FAF9F5", rx=14, size=13)
    for i, n in enumerate(["EN", "KK", "RU", "PS"]):
        b += box(960 + i * 55, 34, 50, 28, n, "#D97757" if i == 0 else "#FAF9F5", rx=14, size=13)
    b += f'<circle cx="260" cy="260" r="130" {STYLE}/><text x="260" y="266" text-anchor="middle" font-family="Arial" font-size="18" fill="#141413">Photo</text>'
    b += box(470, 140, 120, 22, "Hello, I am", "none", size=15, anchor="start") if False else ""
    b += '<text x="470" y="160" font-family="Arial" font-size="16" fill="#141413">Hello, I am</text>'
    b += '<text x="470" y="215" font-family="Georgia" font-size="46" fill="#141413">Saifi Najibullah</text>'
    b += '<text x="470" y="255" font-family="Georgia" font-size="20" fill="#3D3D3A">Role line (student, future engineer)</text>'
    for i in range(3):
        b += f'<rect x="470" y="{280 + i * 24}" width="{600 - i * 60}" height="12" rx="6" fill="#E8E6DC"/>'
    b += box(470, 365, 160, 44, "My education", "#D97757", rx=22, size=15, bold=True)
    b += box(645, 365, 140, 44, "Contact me", "#FAF9F5", rx=22, size=15)
    b += '<text x="40" y="475" font-family="Georgia" font-size="28" fill="#141413">At a glance</text>'
    for i, n in enumerate(["Education", "Achievements", "Teaching"]):
        x = 40 + i * 385
        b += box(x, 495, 360, 150, "", rx=16)
        b += f'<text x="{x + 20}" y="530" font-family="Georgia" font-size="20" fill="#141413">{n}</text>'
        b += f'<rect x="{x + 20}" y="548" width="300" height="10" rx="5" fill="#E8E6DC"/><rect x="{x + 20}" y="568" width="240" height="10" rx="5" fill="#E8E6DC"/>'
        b += f'<text x="{x + 20}" y="620" font-family="Arial" font-size="14" fill="#141413" text-decoration="underline">Read more</text>'
    b += box(0, 690, 1200, 60, "Footer: copyright · note (no cookies) · back to top", "#F0EEE6", rx=0, size=14)
    return svg(1200, 770, b, "Desktop wireframe of the home page")


def mobile_home():
    b = box(10, 10, 360, 100, "", rx=0)
    b += box(20, 20, 32, 32, "SN", "#D97757", rx=16, size=12, bold=True)
    b += '<text x="62" y="42" font-family="Georgia" font-size="16" fill="#141413">Saifi Najibullah</text>'
    b += box(268, 20, 96, 32, "☰ Menu", "#F0EEE6", rx=16, size=13)
    for i, n in enumerate(["EN", "KK", "RU", "PS"]):
        b += box(20 + i * 56, 66, 50, 30, n, "#D97757" if i == 0 else "#FAF9F5", rx=15, size=13)
    b += f'<circle cx="190" cy="220" r="80" {STYLE}/><text x="190" y="226" text-anchor="middle" font-family="Arial" font-size="16" fill="#141413">Photo</text>'
    b += '<text x="30" y="350" font-family="Georgia" font-size="30" fill="#141413">Saifi Najibullah</text>'
    b += '<text x="30" y="380" font-family="Georgia" font-size="16" fill="#3D3D3A">Role line</text>'
    for i in range(3):
        b += f'<rect x="30" y="{400 + i * 22}" width="{320 - i * 40}" height="11" rx="5" fill="#E8E6DC"/>'
    b += box(30, 480, 150, 42, "My education", "#D97757", rx=21, size=14, bold=True)
    b += box(190, 480, 150, 42, "Contact me", "#FAF9F5", rx=21, size=14)
    for i, n in enumerate(["Education", "Achievements", "Teaching"]):
        y = 560 + i * 120
        b += box(20, y, 340, 105, "", rx=14)
        b += f'<text x="36" y="{y + 30}" font-family="Georgia" font-size="18" fill="#141413">{n}</text>'
        b += f'<rect x="36" y="{y + 44}" width="290" height="9" rx="4" fill="#E8E6DC"/><rect x="36" y="{y + 62}" width="220" height="9" rx="4" fill="#E8E6DC"/>'
    b += box(0, 930, 380, 60, "Footer", "#F0EEE6", rx=0, size=14)
    return svg(380, 1000, b, "Mobile wireframe of the home page")


def desktop_contact():
    b = box(20, 20, 1160, 56, "Header: logo · navigation · language switcher (same as every page)", rx=0, size=14)
    b += '<text x="40" y="140" font-family="Georgia" font-size="40" fill="#141413">Contact</text>'
    b += '<text x="40" y="190" font-family="Arial" font-size="17" fill="#141413"><tspan font-weight="700">Email:</tspan> name@domain (built by JavaScript)</text>'
    b += '<text x="40" y="245" font-family="Georgia" font-size="26" fill="#141413">Write a message</text>'
    for i, n in enumerate(["Your name", "Your email"]):
        b += f'<text x="40" y="{285 + i * 85}" font-family="Arial" font-size="15" font-weight="700" fill="#141413">{n}</text>' + box(40, 295 + i * 85, 520, 42, "", "#FAF9F5", rx=10)
    b += '<text x="40" y="455" font-family="Arial" font-size="15" font-weight="700" fill="#141413">Message</text>' + box(40, 465, 520, 130, "", "#FAF9F5", rx=10)
    b += box(40, 615, 200, 46, "Prepare email", "#D97757", rx=23, size=15, bold=True)
    b += box(640, 285, 500, 210, "", rx=16)
    b += '<text x="664" y="320" font-family="Georgia" font-size="20" fill="#141413">Privacy statement</text>'
    for i in range(4):
        b += f'<circle cx="672" cy="{352 + i * 36}" r="4" fill="#141413"/><rect x="688" y="{346 + i * 36}" width="{420 - i * 30}" height="10" rx="5" fill="#E8E6DC"/>'
    b += box(0, 700, 1200, 50, "Footer", "#F0EEE6", rx=0, size=14)
    return svg(1200, 770, b, "Desktop wireframe of the contact page")


def mobile_contact():
    b = box(10, 10, 360, 100, "Header: logo · Menu button · language switcher", rx=0, size=13)
    b += '<text x="24" y="165" font-family="Georgia" font-size="32" fill="#141413">Contact</text>'
    b += '<text x="24" y="205" font-family="Arial" font-size="15" fill="#141413"><tspan font-weight="700">Email:</tspan> name@domain</text>'
    for i, n in enumerate(["Your name", "Your email"]):
        b += f'<text x="24" y="{260 + i * 80}" font-family="Arial" font-size="14" font-weight="700" fill="#141413">{n}</text>' + box(24, 270 + i * 80, 332, 40, "", "#FAF9F5", rx=10)
    b += '<text x="24" y="420" font-family="Arial" font-size="14" font-weight="700" fill="#141413">Message</text>' + box(24, 430, 332, 120, "", "#FAF9F5", rx=10)
    b += box(24, 570, 332, 46, "Prepare email", "#D97757", rx=23, size=15, bold=True)
    b += box(24, 650, 332, 190, "Privacy statement (4 bullet points)", rx=14, size=14)
    b += box(0, 880, 380, 60, "Footer", "#F0EEE6", rx=0, size=14)
    return svg(380, 960, b, "Mobile wireframe of the contact page")


for name, fn in [("desktop-home", desktop_home), ("mobile-home", mobile_home), ("desktop-contact", desktop_contact), ("mobile-contact", mobile_contact)]:
    (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
    print("wrote", name)
