#!/usr/bin/env python3
"""Erzat Academy сайтын құрастыру.

Іске қосу (репозиторий түбінен):  python3 _build/build.py
Сайтта электрондық пошта көрсету үшін: _build/email.txt файлына мекенжайды жазыңыз (немесе SITE_EMAIL айнымалысы).
Барлық HTML беттері осы файлдағы мәтіннен жасалады.
"""
import os, urllib.parse as up
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "_build")
SITE = "https://erzat-academy.asia/"
PHONE = "+7 707 021 37 67"
WA = "77070213767"
MAIL = os.environ.get("SITE_EMAIL", "").strip()
_mail_file = os.path.join(B, "email.txt")  # сайт иесі GitHub арқылы өзі жазатын файл
if not MAIL and os.path.exists(_mail_file):
    MAIL = open(_mail_file, encoding="utf8").read().strip()
IG = "https://www.instagram.com/erzat_nusyratuly/"
IGNAME = "@erzat_nusyratuly"
PORTRAIT = "assets/erzat-portrait-2.webp"

def wa(text):
    return f"https://wa.me/{WA}?text=" + up.quote(text)

I = {
 "brain": '<path d="M9 4a3 3 0 0 0-3 3v.2A3 3 0 0 0 4 10a3 3 0 0 0 1 2.2A3 3 0 0 0 6 17a3 3 0 0 0 3 3V4zM15 4a3 3 0 0 1 3 3v.2A3 3 0 0 1 20 10a3 3 0 0 1-1 2.2A3 3 0 0 1 18 17a3 3 0 0 1-3 3V4z"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8M8 13h5"/>',
 "doc": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h7"/>',
 "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 17-5-5-9 8"/>',
 "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 "bot": '<rect x="4" y="8" width="16" height="11" rx="3"/><path d="M12 4v4"/><circle cx="9" cy="13" r="1"/><circle cx="15" cy="13" r="1"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
 "bricks": '<rect x="3" y="10" width="18" height="10" rx="1"/><path d="M7 10V7h4v3M13 10V7h4v3"/>',
 "sensor": '<circle cx="12" cy="12" r="2"/><path d="M8.5 8.5a5 5 0 0 0 0 7M15.5 8.5a5 5 0 0 1 0 7M5.6 5.6a9 9 0 0 0 0 12.8M18.4 5.6a9 9 0 0 1 0 12.8"/>',
 "code": '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>',
 "trophy": '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8 21h8M9 17h6"/>',
 "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 "db": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "cloud": '<path d="M7 18a4 4 0 0 1-.5-8A6 6 0 0 1 18 9a4.5 4.5 0 0 1-.5 9z"/>',
 "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
}
def ic(name):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>'

SOC = {
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 "tel": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 21l1.7-5A9 9 0 1 1 8 19.3z"/></svg>',
 "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
}
def contacts(light=False):
    c = "cl light" if light else "cl"
    mail = f'<a href="mailto:{MAIL}">{SOC["mail"]}<span><small>Электрондық пошта</small>{MAIL}</span></a>' if MAIL else ""
    return f'''<div class="{c}">{mail}
  <a href="https://wa.me/{WA}">{SOC["wa"]}<span><small>WhatsApp</small>{PHONE}</span></a>
  <a href="tel:+{WA}">{SOC["tel"]}<span><small>Телефон</small>{PHONE}</span></a>
  <a href="{IG}">{SOC["ig"]}<span><small>Instagram</small>{IGNAME}</span></a>
 </div>'''

from content import COURSES, WORK, EDU, PUBS, BOOKS, PROJECTS, AWARDS, AWARD_CATS, STUD, DIRS  # noqa: E402
from pages import build_all  # noqa: E402

if __name__ == "__main__":
    build_all(globals())
