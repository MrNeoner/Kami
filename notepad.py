import html
import json
import math
import os
import random
import re
import sys
import uuid

from PyQt6.QtCore import (
    QByteArray,
    QEasingCurve,
    QEvent,
    QPoint,
    QPointF,
    QPropertyAnimation,
    QRectF,
    Qt,
    QTimer,
    QUrl,
)
from PyQt6.QtSvg import QSvgRenderer
from PyQt6.QtGui import (
    QColor,
    QCursor,
    QDesktopServices,
    QFont,
    QFontDatabase,
    QIcon,
    QImage,
    QKeySequence,
    QPainter,
    QPainterPath,
    QPen,
    QPixmap,
    QShortcut,
    QTextCursor,
    QTextDocument,
)
from PyQt6.QtWidgets import (
    QApplication,
    QFileDialog,
    QFrame,
    QGraphicsOpacityEffect,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMenu,
    QPlainTextEdit,
    QPushButton,
    QScrollArea,
    QSizeGrip,
    QSlider,
    QStackedWidget,
    QTextBrowser,
    QVBoxLayout,
    QWidget,
)


IS_FROZEN = getattr(sys, "frozen", False)
BUNDLE_DIR = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
EXE_DIR = os.path.dirname(sys.executable) if IS_FROZEN else os.path.dirname(os.path.abspath(__file__))


def _resolve_data_dir() -> str:
    try:
        test_f = os.path.join(EXE_DIR, ".kami_write_test")
        with open(test_f, "w") as f:
            f.write("1")
        os.remove(test_f)
        return EXE_DIR
    except Exception:
        d = os.path.join(os.environ.get("APPDATA", EXE_DIR), "KAMI")
        os.makedirs(d, exist_ok=True)
        return d


APP_DIR = BUNDLE_DIR
DATA_DIR = _resolve_data_dir()
CONFIG_PATH = os.path.join(DATA_DIR, "config.json")
NOTES_PATH = os.path.join(DATA_DIR, "notes.json")
BUNDLED_FONTS = os.path.join(BUNDLE_DIR, "fonts")
SHARED_FONTS = BUNDLED_FONTS if os.path.isdir(BUNDLED_FONTS) else r"D:\liquid-island\fonts"

FONT_ORDER = ["Unbounded", "Onest", "Manrope", "Inter", "Montserrat", "JetBrains Mono"]
FONT_PREFIX = {
    "Unbounded": "Unbounded-",
    "Onest": "Onest-",
    "Manrope": "Manrope-",
    "Inter": "Inter-",
    "Montserrat": "Montserrat-",
    "JetBrains Mono": "JetBrainsMono-",
}

THEMES = {
    "sakura": {
        "name_ru": "Сакура",
        "name_en": "Sakura",
        "swatch": "#E57CA4",
        "window": "#FDF4F7",
        "sidebar": "#F7E5EC",
        "card_act": "#FFFFFF",
        "card_hov": "#F1D6E1",
        "border": "#E9CED9",
        "text": "#351D28",
        "muted": "#9A7485",
        "accent": "#D65A8A",
        "pill": "#FFFFFF",
        "scroll": "#DFBCCC",
    },
    "ceramic": {
        "name_ru": "Керамика",
        "name_en": "Ceramic",
        "swatch": "#2563EB",
        "window": "#FAFBFD",
        "sidebar": "#F0F2F7",
        "card_act": "#FFFFFF",
        "card_hov": "#E5E9F2",
        "border": "#DFE3ED",
        "text": "#161922",
        "muted": "#7D8598",
        "accent": "#2563EB",
        "pill": "#FFFFFF",
        "scroll": "#CFD5E2",
    },
    "cream": {
        "name_ru": "Тёплый крем",
        "name_en": "Warm Cream",
        "swatch": "#C96A2B",
        "window": "#FAF6EF",
        "sidebar": "#F1E8DD",
        "card_act": "#FFFFFF",
        "card_hov": "#E8DDD0",
        "border": "#E2D6C5",
        "text": "#2B2118",
        "muted": "#8F7F6E",
        "accent": "#C96A2B",
        "pill": "#FFFFFF",
        "scroll": "#D6C8B6",
    },
    "matcha": {
        "name_ru": "Матча",
        "name_en": "Matcha",
        "swatch": "#4A8B5C",
        "window": "#F3F6F0",
        "sidebar": "#E6ECE1",
        "card_act": "#FFFFFF",
        "card_hov": "#DAE4D3",
        "border": "#D1DCC9",
        "text": "#1D2B22",
        "muted": "#6E8474",
        "accent": "#4A8B5C",
        "pill": "#FFFFFF",
        "scroll": "#BFCDB7",
    },
    "espresso": {
        "name_ru": "Эспрессо",
        "name_en": "Espresso",
        "swatch": "#D4845A",
        "window": "#1A1614",
        "sidebar": "#13100E",
        "card_act": "#26201D",
        "card_hov": "#201B18",
        "border": "#302823",
        "text": "#EFE6DC",
        "muted": "#928173",
        "accent": "#D4845A",
        "pill": "#241E1B",
        "scroll": "#3E342E",
    },
    "dusk": {
        "name_ru": "Сумерки",
        "name_en": "Nord Dusk",
        "swatch": "#7FA4E8",
        "window": "#171A23",
        "sidebar": "#11141C",
        "card_act": "#222736",
        "card_hov": "#1C202D",
        "border": "#2A3042",
        "text": "#E9EEF7",
        "muted": "#7D87A0",
        "accent": "#7FA4E8",
        "pill": "#202533",
        "scroll": "#384056",
    },
}

STRINGS = {
    "ru": {
        "search": "Поиск...",
        "delete": "Удалить",
        "delete_note": "Удалить заметку",
        "pin_note": "Закрепить заметку",
        "unpin_note": "Открепить заметку",
        "file": "Файл",
        "new_note": "Новая заметка",
        "open": "Открыть...",
        "save": "Сохранить",
        "save_as": "Сохранить как...",
        "export_pdf": "Экспорт в PDF...",
        "export_png": "Экспорт в PNG...",
        "find": "Найти в тексте",
        "replace_menu": "Найти и заменить",
        "zen": "Режим фокуса",
        "settings": "Настройки",
        "exit": "Выход",
        "find_ph": "Найти в тексте... (Enter — далее, Esc — закрыть)",
        "replace_ph": "Заменить на...",
        "replace_one": "Заменить",
        "replace_all": "Все",
        "next": "Далее",
        "untitled": "Без названия",
        "body_ph": "Начни писать...",
        "sec_theme": "ТЕМА ОФОРМЛЕНИЯ",
        "sec_font": "ШРИФТ",
        "sec_lang": "ЯЗЫК / LANGUAGE",
        "font_size": "Размер шрифта",
        "opacity": "Прозрачность окна",
        "on_top": "Поверх всех окон",
        "word_wrap": "Перенос по словам",
        "sec_ascii": "ASCII-ФОН",
        "ascii_off": "Выкл",
        "ascii_sakura": "Токио Сакура",
        "ascii_rain": "Неон-дождь",
        "ascii_stars": "Космос",
        "ascii_waves": "Волны Дзен",
        "words": "слов",
        "chars": "симв.",
        "open_dlg": "Открыть файл",
        "save_dlg": "Сохранить заметку",
        "open_filter": "Текстовые и код (*.txt *.md *.py *.js *.ts *.tsx *.jsx *.json *.yaml *.yml *.toml *.ini *.cfg *.env *.html *.css *.scss *.xml *.csv *.sql *.sh *.bat *.ps1 *.c *.cpp *.h *.rs *.go *.java *.kt *.log);;Все файлы (*.*)",
        "save_filter": "Текстовый документ (*.txt);;Markdown (*.md);;Код / Все файлы (*.*)",
        "tip_new": "Новая заметка (Ctrl+N)",
        "tip_sb": "Список заметок (Ctrl+B)",
        "tip_set": "Настройки (Ctrl+,)",
        "tip_md": "Превью Markdown (Ctrl+P)",
        "drop_title": "Отпусти файл, чтобы открыть в KAMI",
        "drop_sub": ".txt, .md, .py, .json и любые текстовые файлы",
    },
    "en": {
        "search": "Search...",
        "delete": "Delete",
        "delete_note": "Delete note",
        "pin_note": "Pin note",
        "unpin_note": "Unpin note",
        "file": "File",
        "new_note": "New note",
        "open": "Open...",
        "save": "Save",
        "save_as": "Save as...",
        "export_pdf": "Export to PDF...",
        "export_png": "Export to PNG...",
        "find": "Find in text",
        "replace_menu": "Find & Replace",
        "zen": "Focus mode",
        "settings": "Settings",
        "exit": "Exit",
        "find_ph": "Find in text... (Enter — next, Esc — close)",
        "replace_ph": "Replace with...",
        "replace_one": "Replace",
        "replace_all": "All",
        "next": "Next",
        "untitled": "Untitled",
        "body_ph": "Start writing...",
        "sec_theme": "THEME",
        "sec_font": "FONT",
        "sec_lang": "LANGUAGE / ЯЗЫК",
        "font_size": "Font size",
        "opacity": "Window opacity",
        "on_top": "Always on top",
        "word_wrap": "Word wrap",
        "sec_ascii": "ASCII BACKGROUND",
        "ascii_off": "Off",
        "ascii_sakura": "Tokyo Sakura",
        "ascii_rain": "Neon Rain",
        "ascii_stars": "Starfield",
        "ascii_waves": "Zen Waves",
        "words": "words",
        "chars": "chars",
        "open_dlg": "Open file",
        "save_dlg": "Save note",
        "open_filter": "Text & Code (*.txt *.md *.py *.js *.ts *.tsx *.jsx *.json *.yaml *.yml *.toml *.ini *.cfg *.env *.html *.css *.scss *.xml *.csv *.sql *.sh *.bat *.ps1 *.c *.cpp *.h *.rs *.go *.java *.kt *.log);;All files (*.*)",
        "save_filter": "Text file (*.txt);;Markdown (*.md);;All files (*.*)",
        "tip_new": "New note (Ctrl+N)",
        "tip_sb": "Toggle sidebar (Ctrl+B)",
        "tip_set": "Settings (Ctrl+,)",
        "tip_md": "Markdown preview (Ctrl+P)",
        "drop_title": "Drop file to open in KAMI",
        "drop_sub": ".txt, .md, .py, .json and any text or code files",
    },
}


def load_json(path: str, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save_json(path: str, data):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


_LOADED_FAMILIES: dict[str, str] = {}


def discover_fonts() -> list[str]:
    if not os.path.isdir(SHARED_FONTS):
        return ["Segoe UI"]
    files = os.listdir(SHARED_FONTS)
    found = [fam for fam in FONT_ORDER if any(fn.startswith(FONT_PREFIX[fam]) and fn.endswith(".ttf") for fn in files)]
    return found or ["Segoe UI"]


def ensure_font_loaded(fam: str) -> str:
    if fam in _LOADED_FAMILIES:
        return _LOADED_FAMILIES[fam]
    if not os.path.isdir(SHARED_FONTS) or fam not in FONT_PREFIX:
        return fam
    prefix = FONT_PREFIX[fam]
    resolved = fam
    for fn in sorted(os.listdir(SHARED_FONTS)):
        if fn.startswith(prefix) and fn.endswith(".ttf"):
            fid = QFontDatabase.addApplicationFont(os.path.join(SHARED_FONTS, fn))
            if fid != -1:
                fams = QFontDatabase.applicationFontFamilies(fid)
                if fams:
                    resolved = fams[0]
    _LOADED_FAMILIES[fam] = resolved
    return resolved


EYE_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 '
    '10.75 10.75 0 0 1-19.876 0"/>'
    '<circle cx="12" cy="12" r="3"/></svg>'
)


def _trim_memory():
    try:
        import ctypes
        h = ctypes.windll.kernel32.GetCurrentProcess()
        ctypes.windll.psapi.EmptyWorkingSet(h)
    except Exception:
        pass


ASCII_STYLES = ("off", "sakura", "rain", "stars", "waves")


class AmbientAsciiBg(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground, True)
        self._style = "sakura"
        self._t = 0.0
        self._cell = 11
        self._static_pm: QPixmap | None = None
        self._theme = THEMES["sakura"]
        self._font = QFont("JetBrains Mono", 8)
        self._font.setStyleHint(QFont.StyleHint.Monospace)
        self._font.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
        self._rng = random.Random(202604)
        self._clouds: list[dict] = []
        self._petals: list[dict] = []
        self._sparks: list[dict] = []
        self._drops: list[dict] = []
        self._stars: list[dict] = []
        self._comets: list[dict] = []
        self._tower_pos = (0.0, 0.0)
        self._init_particles(760, 560)
        self._timer = QTimer(self)
        self._timer.setInterval(50)
        self._timer.timeout.connect(self._tick)

    def set_theme(self, th: dict):
        self._theme = th
        self._static_pm = None
        self.update()

    def set_style(self, style: str):
        if style not in ASCII_STYLES:
            style = "off"
        self._style = style
        on = style != "off"
        self.setVisible(on)
        self._static_pm = None
        if on:
            if not self._timer.isActive():
                self._timer.start()
            self.update()
        else:
            self._timer.stop()

    def set_paused(self, paused: bool):
        if paused or self._style == "off":
            self._timer.stop()
        elif not self._timer.isActive():
            self._timer.start()

    def _init_particles(self, w: int, h: int):
        r = random.Random(202604)
        self._clouds = [
            {"x": r.uniform(0, max(200, w)), "y": r.uniform(18, max(80, h * 0.34)),
             "w": r.randint(6, 11), "h": r.randint(2, 3), "spd": r.uniform(6.0, 14.0)}
            for _ in range(4)
        ]
        petal_chars = ["*", "·", "+", "°", ""]
        self._petals = [
            {"x": r.uniform(0, max(200, w)), "y": r.uniform(0, max(200, h)),
             "vx": r.uniform(10.0, 26.0), "vy": r.uniform(14.0, 30.0),
             "size": r.uniform(5.0, 8.5), "phase": r.uniform(0, 6.28),
             "spin": r.uniform(1.5, 3.2), "tone": r.randint(0, 2),
             "ch": r.choice(petal_chars)}
            for _ in range(24)
        ]
        spark_chars = ["·", ":", "~", "+", "°"]
        self._sparks = [
            {"x": r.uniform(0, max(200, w)), "y": r.uniform(30, max(160, h * 0.85)),
             "vx": r.uniform(22.0, 48.0), "phase": r.uniform(0, 6.28),
             "ch": r.choice(spark_chars)}
            for _ in range(12)
        ]
        rain_glyphs = list("|¦:.") + list("ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾅﾆﾇﾈﾉ")
        self._drops = [
            {"x": r.uniform(0, max(200, w)), "y": r.uniform(0, max(200, h)),
             "vy": r.uniform(75.0, 165.0), "len": r.randint(3, 6),
             "ch": r.choice(rain_glyphs), "accent": r.random() < 0.32}
            for _ in range(34)
        ]
        star_glyphs = [".", "·", "·", "*", "+", "✦"]
        self._stars = [
            {"nx": r.uniform(0.03, 0.97), "ny": r.uniform(0.04, 0.94),
             "phase": r.uniform(0, 6.28), "spd": r.uniform(0.9, 2.6),
             "ch": r.choice(star_glyphs), "accent": r.random() < 0.25}
            for _ in range(52)
        ]
        self._comets = [
            {"x": r.uniform(w * 0.3, w * 1.1), "y": r.uniform(10, h * 0.35),
             "vx": -r.uniform(140.0, 220.0), "vy": r.uniform(60.0, 100.0),
             "wait": r.uniform(1.0, 5.0)}
            for _ in range(2)
        ]

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._static_pm = None

    def _rebuild_static(self):
        w, h = self.width(), self.height()
        if w < 40 or h < 40 or self._style != "sakura":
            return
        pm = QPixmap(w, h)
        pm.fill(Qt.GlobalColor.transparent)
        p = QPainter(pm)
        p.setFont(self._font)

        cell = max(10, min(14, w // 68))
        self._cell = cell
        cols = w // cell + 1
        rows = h // cell + 1

        accent = QColor(self._theme["accent"])
        muted = QColor(self._theme["muted"])
        border = QColor(self._theme["border"])
        is_dark = QColor(self._theme["window"]).lightness() < 128

        fuji_col = QColor(accent if not is_dark else muted)
        fuji_col.setAlpha(28 if not is_dark else 24)
        snow_col = QColor("#FFFFFF" if not is_dark else accent)
        snow_col.setAlpha(46 if not is_dark else 36)
        glyph_col = QColor(muted)
        glyph_col.setAlpha(45 if not is_dark else 42)

        peak_c = int(cols * 0.36)
        peak_r = int(rows * 0.64)
        base_r = rows - 1
        height = max(1, base_r - peak_r)
        snow_line = peak_r + int(height * 0.34)
        for rr in range(peak_r, base_r + 1):
            prog = (rr - peak_r) / height
            half_w = int(3 + (prog ** 1.25) * (cols * 0.24))
            for cc in range(max(0, peak_c - half_w), min(cols, peak_c + half_w + 1)):
                x, y = cc * cell, rr * cell
                is_snow = rr < snow_line + math.sin(cc * 0.7) * 1.3
                p.fillRect(x, y, cell - 1, cell - 1, snow_col if is_snow else fuji_col)
                if not is_snow and (cc + rr) % 3 == 0:
                    p.setPen(glyph_col)
                    p.drawText(x, y, cell, cell, Qt.AlignmentFlag.AlignCenter, ":" if (cc + rr) % 2 == 0 else ".")

        rng = random.Random(202604)
        b_glyphs = ["%", "#", "+", "=", ":", "."]
        c_pos = 0
        while c_pos < cols:
            bw = rng.randint(2, 5)
            bh = rng.randint(3, max(4, int(rows * 0.22)))
            layer = rng.randint(0, 2)
            col = QColor(accent if layer == 2 else (muted if layer == 1 else border))
            col.setAlpha(20 + layer * 10)
            top_r = rows - bh
            for rr in range(top_r, rows):
                for dx in range(bw):
                    cc = c_pos + dx
                    if cc >= cols:
                        continue
                    x, y = cc * cell, rr * cell
                    p.fillRect(x, y, cell - 1, cell - 1, col)
                    if (cc + rr) % 4 == 0:
                        p.setPen(glyph_col)
                        p.drawText(x, y, cell, cell, Qt.AlignmentFlag.AlignCenter, b_glyphs[(cc + rr) % 6])
            c_pos += bw + rng.randint(0, 2)

        tc = int(cols * 0.76)
        tower_h = max(8, int(rows * 0.36))
        top_r = rows - tower_h
        tower_col = QColor(accent)
        tower_col.setAlpha(46 if not is_dark else 42)
        deck_col = QColor("#FFFFFF" if not is_dark else accent)
        deck_col.setAlpha(68)
        for i in range(tower_h):
            rr = top_r + i
            prog = i / tower_h
            half = 0 if prog < 0.24 else int(((prog - 0.2) * 1.35) ** 1.55 * 6.5)
            is_deck = abs(prog - 0.48) < 0.035 or abs(prog - 0.26) < 0.03
            for dc in range(-half, half + 1):
                if prog > 0.72 and abs(dc) < half - 1:
                    continue
                cc = tc + dc
                if 0 <= cc < cols:
                    x, y = cc * cell, rr * cell
                    p.fillRect(x, y, cell - 1, cell - 1, deck_col if is_deck else tower_col)
                    if not is_deck and (i + dc) % 2 == 0:
                        p.setPen(glyph_col)
                        p.drawText(x, y, cell, cell, Qt.AlignmentFlag.AlignCenter, "×")

        self._tower_pos = (tc * cell + cell * 0.5, top_r * cell)
        p.end()
        self._static_pm = pm

    def _tick(self):
        if self._style == "off" or not self.isVisible():
            return
        dt = 0.05
        self._t += dt
        w, h = max(100, self.width()), max(100, self.height())
        if self._style == "sakura":
            for cl in self._clouds:
                cl["x"] += cl["spd"] * dt
                if cl["x"] > w + 120:
                    cl["x"] = -cl["w"] * self._cell - 20
            for sp in self._sparks:
                sp["x"] += sp["vx"] * dt
                if sp["x"] > w + 20:
                    sp["x"] = -20.0
            for pt in self._petals:
                gust = math.sin(self._t * 0.7 + pt["phase"]) * 12.0
                pt["x"] += (pt["vx"] + gust) * dt
                pt["y"] += (pt["vy"] + math.cos(self._t * 1.2 + pt["phase"]) * 6.0) * dt
                if pt["y"] > h + 20 or pt["x"] > w + 40:
                    pt["x"] = self._rng.uniform(-40, w * 0.85)
                    pt["y"] = self._rng.uniform(-30, -5)
        elif self._style == "rain":
            for d in self._drops:
                d["y"] += d["vy"] * dt
                if d["y"] > h + 80:
                    d["y"] = self._rng.uniform(-90, -10)
                    d["x"] = self._rng.uniform(8, w - 8)
        elif self._style == "stars":
            for cm in self._comets:
                if cm["wait"] > 0:
                    cm["wait"] -= dt
                else:
                    cm["x"] += cm["vx"] * dt
                    cm["y"] += cm["vy"] * dt
                    if cm["x"] < -120 or cm["y"] > h + 80:
                        cm["x"] = self._rng.uniform(w * 0.45, w + 40)
                        cm["y"] = self._rng.uniform(10, h * 0.35)
                        cm["wait"] = self._rng.uniform(2.5, 6.5)
        self.update()

    def paintEvent(self, event):
        if self._style == "off":
            return
        p = QPainter(self)
        p.setFont(self._font)
        accent = QColor(self._theme["accent"])
        muted = QColor(self._theme["muted"])
        is_dark = QColor(self._theme["window"]).lightness() < 128

        if self._style == "sakura":
            if self._static_pm is None:
                self._rebuild_static()
            if self._static_pm is not None:
                p.drawPixmap(0, 0, self._static_pm)
            cell = self._cell
            cl_bg = QColor("#FFFFFF" if not is_dark else muted)
            cl_bg.setAlpha(30 if not is_dark else 20)
            cl_ch = QColor(muted)
            cl_ch.setAlpha(44)
            cloud_glyphs = ["~", ".", ":", "-"]
            for cl in self._clouds:
                cx0, cy0 = int(cl["x"]), int(cl["y"])
                for rr in range(cl["h"]):
                    for cc in range(cl["w"]):
                        if rr == 0 and (cc == 0 or cc == cl["w"] - 1):
                            continue
                        x, y = cx0 + cc * cell, cy0 + rr * cell
                        p.fillRect(x, y, cell - 1, cell - 1, cl_bg)
                        if (cc + rr) % 2 == 0:
                            p.setPen(cl_ch)
                            p.drawText(x, y, cell, cell, Qt.AlignmentFlag.AlignCenter, cloud_glyphs[(cc + rr) & 3])
            bx, by = self._tower_pos
            if bx > 0:
                beacon = QColor(accent)
                beacon.setAlpha(int(65 + 75 * (0.5 + 0.5 * math.sin(self._t * 3.4))))
                p.setPen(Qt.PenStyle.NoPen)
                p.setBrush(beacon)
                p.drawEllipse(QPointF(bx, by), cell * 0.45, cell * 0.45)
            sp_col = QColor(accent)
            sp_col.setAlpha(62)
            p.setPen(sp_col)
            for sp in self._sparks:
                sy = sp["y"] + math.sin(self._t * 1.6 + sp["phase"]) * 8.0
                p.drawText(QPointF(sp["x"], sy), sp["ch"])
            p_glyph = QColor(muted)
            p_glyph.setAlpha(55)
            for pt in self._petals:
                flip = 0.52 + 0.48 * abs(math.sin(self._t * pt["spin"] + pt["phase"]))
                pw = pt["size"]
                ph = max(2.5, pt["size"] * flip)
                pc = QColor(accent)
                pc.setAlpha(48 + pt["tone"] * 18)
                p.fillRect(QRectF(pt["x"], pt["y"], pw, ph), pc)
                if pt["ch"] and pw >= 7.0:
                    p.setPen(p_glyph)
                    p.drawText(QRectF(pt["x"], pt["y"], pw, ph), Qt.AlignmentFlag.AlignCenter, pt["ch"])

        elif self._style == "rain":
            w, h = self.width(), self.height()
            step = 13
            for d in self._drops:
                base = QColor(accent if d["accent"] else muted)
                for k in range(d["len"]):
                    yy = d["y"] - k * step
                    if 0 <= yy <= h:
                        a = max(12, int((78 if d["accent"] else 54) * (1.0 - k / (d["len"] + 0.5))))
                        base.setAlpha(a)
                        p.setPen(base)
                        ch = d["ch"] if k == 0 else (":" if k == d["len"] - 1 else "|")
                        p.drawText(QPointF(d["x"], yy), ch)
            rip = QColor(accent)
            rip.setAlpha(40)
            p.setPen(rip)
            for i in range(6):
                rx = ((i * 137 + int(self._t * 18)) % max(100, w - 40)) + 20
                phase = (self._t * 1.4 + i * 0.9) % 1.0
                glyph = "·" if phase < 0.35 else ("(·)" if phase < 0.7 else "( ~ )")
                p.drawText(QPointF(rx, h - 14 - (i % 2) * 10), glyph)

        elif self._style == "stars":
            w, h = self.width(), self.height()
            for st in self._stars:
                tw = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(self._t * st["spd"] + st["phase"]))
                col = QColor(accent if st["accent"] else muted)
                col.setAlpha(int((85 if st["accent"] else 62) * tw))
                p.setPen(col)
                p.drawText(QPointF(st["nx"] * w, st["ny"] * h), st["ch"])
            moon = ["   _.._  ", " .' .-'` ", "/  /     ", "|  |     ", "\\  \\     ", " '._'-._ ", "    ```  "]
            mc = QColor(accent)
            mc.setAlpha(58 if not is_dark else 68)
            p.setPen(mc)
            mx, my = w - 108, 42
            for idx, line in enumerate(moon):
                p.drawText(QPointF(mx, my + idx * 12), line)
            for cm in self._comets:
                if cm["wait"] <= 0:
                    cc = QColor(accent)
                    for k, ch in enumerate(["✦", "*", "·", "."]):
                        cc.setAlpha(max(15, 95 - k * 24))
                        p.setPen(cc)
                        p.drawText(QPointF(cm["x"] + k * 14, cm["y"] - k * 6), ch)

        elif self._style == "waves":
            w, h = self.width(), self.height()
            gx, gy = 18, 22
            glyphs = [" ", "·", ":", "-", "~", "≈", "+"]
            n_g = len(glyphs) - 1
            col_m = QColor(muted)
            col_a = QColor(accent)
            t = self._t
            for y in range(24, h - 10, gy):
                ny = y / max(1, h)
                for x in range(14, w - 14, gx):
                    nx = x / max(1, w)
                    v = (
                        math.sin(nx * 6.5 + t * 1.1 + math.cos(ny * 3.5 - t * 0.5))
                        + math.cos(ny * 5.2 - t * 0.8 + nx * 2.2)
                    ) * 0.25 + 0.5
                    idx = max(0, min(n_g, int(v * (n_g + 0.9))))
                    if idx == 0:
                        continue
                    if idx >= 5:
                        col_a.setAlpha(38 + (idx - 4) * 16)
                        p.setPen(col_a)
                    else:
                        col_m.setAlpha(22 + idx * 9)
                        p.setPen(col_m)
                    p.drawText(QPointF(x, y), glyphs[idx])

        p.end()


class VectorIconButton(QPushButton):
    def __init__(self, icon_kind: str, size: int = 30, danger: bool = False, svg_path: str = "", svg_raw: str = ""):
        super().__init__()
        self.icon_kind = icon_kind
        self.danger = danger
        self._svg_raw = svg_raw
        self._svg_cache: dict[str, QSvgRenderer] = {}
        if not self._svg_raw and svg_path and os.path.exists(svg_path):
            try:
                with open(svg_path, "r", encoding="utf-8") as f:
                    self._svg_raw = f.read()
            except Exception:
                self._svg_raw = ""
        self._hovered = False
        self._fg = QColor("#351D28")
        self._bg = QColor("#FFFFFF")
        self._hov_bg = QColor("#F1D6E1")
        self._border = QColor("#E9CED9")
        self._accent = QColor("#D65A8A")
        self._frameless = icon_kind in ("min", "max", "restore", "close")
        self.setFixedSize(size, size)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def set_theme_colors(self, fg: str, bg: str, hov_bg: str, border: str, accent: str):
        self._fg = QColor(fg)
        self._bg = QColor(bg)
        self._hov_bg = QColor(hov_bg)
        self._border = QColor(border)
        self._accent = QColor(accent)
        self.update()

    def enterEvent(self, event):
        self._hovered = True
        self.update()

    def leaveEvent(self, event):
        self._hovered = False
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)

        r = QRectF(0.5, 0.5, self.width() - 1.0, self.height() - 1.0)
        checked = self.isCheckable() and self.isChecked()

        if self.danger and self._hovered:
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(QColor("#EF4444"))
            p.drawRoundedRect(r, 9, 9)
            fg = QColor("#FFFFFF")
        elif checked:
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(self._accent)
            p.drawRoundedRect(r, 9, 9)
            fg = QColor("#FFFFFF")
        elif self._frameless:
            if self._hovered:
                p.setPen(Qt.PenStyle.NoPen)
                p.setBrush(self._hov_bg)
                p.drawRoundedRect(r, 9, 9)
            fg = self._fg
        else:
            p.setPen(QPen(self._border, 1.0))
            p.setBrush(self._hov_bg if self._hovered else self._bg)
            p.drawRoundedRect(r, 9, 9)
            fg = self._fg

        cx, cy = self.width() * 0.5, self.height() * 0.5
        pen = QPen(fg, 1.55, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
        p.setPen(pen)
        p.setBrush(Qt.BrushStyle.NoBrush)

        k = self.icon_kind
        if self._svg_raw:
            cname = fg.name()
            renderer = self._svg_cache.get(cname)
            if renderer is None:
                tinted = self._svg_raw.replace("currentColor", cname)
                renderer = QSvgRenderer(QByteArray(tinted.encode("utf-8")))
                self._svg_cache[cname] = renderer
            renderer.render(p, QRectF(cx - 8.0, cy - 8.0, 16.0, 16.0))
            p.end()
            return

        if k == "plus":
            p.drawLine(QPointF(cx - 4.8, cy), QPointF(cx + 4.8, cy))
            p.drawLine(QPointF(cx, cy - 4.8), QPointF(cx, cy + 4.8))
        elif k == "sidebar":
            p.drawRoundedRect(QRectF(cx - 6.2, cy - 5.2, 12.4, 10.4), 2.2, 2.2)
            p.drawLine(QPointF(cx - 2.0, cy - 5.0), QPointF(cx - 2.0, cy + 5.0))
        elif k == "settings":
            p.drawLine(QPointF(cx - 6.0, cy - 3.2), QPointF(cx + 6.0, cy - 3.2))
            p.drawLine(QPointF(cx - 6.0, cy + 3.2), QPointF(cx + 6.0, cy + 3.2))
            p.setBrush(self._bg if not checked else self._accent)
            p.drawEllipse(QPointF(cx - 2.2, cy - 3.2), 2.2, 2.2)
            p.drawEllipse(QPointF(cx + 2.2, cy + 3.2), 2.2, 2.2)
        elif k == "min":
            p.drawLine(QPointF(cx - 5.0, cy + 0.5), QPointF(cx + 5.0, cy + 0.5))
        elif k == "max":
            p.drawRoundedRect(QRectF(cx - 4.6, cy - 4.6, 9.2, 9.2), 2.0, 2.0)
        elif k == "restore":
            p.drawRoundedRect(QRectF(cx - 5.2, cy - 3.2, 7.6, 7.6), 1.6, 1.6)
            path = QPainterPath()
            path.moveTo(cx - 2.4, cy - 3.2)
            path.lineTo(cx - 2.4, cy - 5.2)
            path.lineTo(cx + 4.8, cy - 5.2)
            path.lineTo(cx + 4.8, cy + 2.0)
            path.lineTo(cx + 2.6, cy + 2.0)
            p.drawPath(path)
        elif k == "close":
            p.drawLine(QPointF(cx - 4.4, cy - 4.4), QPointF(cx + 4.4, cy + 4.4))
            p.drawLine(QPointF(cx + 4.4, cy - 4.4), QPointF(cx - 4.4, cy + 4.4))
        elif k == "back":
            p.drawLine(QPointF(cx + 2.0, cy - 4.5), QPointF(cx - 2.5, cy))
            p.drawLine(QPointF(cx - 2.5, cy), QPointF(cx + 2.0, cy + 4.5))
        elif k == "eye":
            eye = QPainterPath()
            eye.moveTo(cx - 6.8, cy)
            eye.quadTo(cx, cy - 5.8, cx + 6.8, cy)
            eye.quadTo(cx, cy + 5.8, cx - 6.8, cy)
            p.drawPath(eye)
            p.setBrush(fg)
            p.setPen(Qt.PenStyle.NoPen)
            p.drawEllipse(QPointF(cx, cy), 2.1, 2.1)

        p.end()


class ModernEditor(QPlainTextEdit):
    def __init__(self):
        super().__init__()
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.setTabStopDistance(28.0)
        self.setPlaceholderText("Начни писать...")

    def wheelEvent(self, event):
        if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
            win = self.window()
            if hasattr(win, "adjust_font_size"):
                win.adjust_font_size(1 if event.angleDelta().y() > 0 else -1)
                event.accept()
                return
        super().wheelEvent(event)


class ModernNotepad(QWidget):
    def __init__(self, fonts: list[str]):
        super().__init__()
        self.fonts = fonts
        self.cfg = load_json(CONFIG_PATH, {})
        self.theme_key = self.cfg.get("theme", "sakura")
        if self.theme_key not in THEMES:
            self.theme_key = "sakura"
        self.font_family = self.cfg.get("font", "Unbounded")
        if self.font_family not in fonts:
            self.font_family = fonts[0]
        self.font_family = ensure_font_loaded(self.font_family)
        self.font_size = int(self.cfg.get("font_size", 11))
        self.opacity_pct = int(self.cfg.get("opacity", 100))
        self.word_wrap = bool(self.cfg.get("word_wrap", True))
        self.ascii_style = self.cfg.get("ascii_style", "sakura" if self.cfg.get("ascii_bg", True) else "off")
        if self.ascii_style not in ASCII_STYLES:
            self.ascii_style = "sakura"
        self.lang = self.cfg.get("lang", "ru")
        if self.lang not in STRINGS:
            self.lang = "ru"
        self.on_top = False
        self.sidebar_visible = True
        self._is_max = False
        self.zen_mode = False
        self._pre_zen_max = False
        self._pre_zen_sb = True
        self._dirty = False

        self._drag_pos: QPoint | None = None
        self._loading_note = False
        self.notes: list[dict] = []
        self.active_id: str | None = None

        self.setWindowTitle("Kami")
        icon_path = os.path.join(APP_DIR, "icon.png")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Window)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setAcceptDrops(True)
        self.resize(960, 630)
        self.setMinimumSize(640, 440)

        self._build_ui()
        self._setup_shortcuts()
        self._apply_language()
        self._apply_theme()
        self._load_notes()

        self.setWindowOpacity(0.0)
        self._fade_anim = QPropertyAnimation(self, b"windowOpacity")
        self._fade_anim.setDuration(220)
        self._fade_anim.setStartValue(0.0)
        self._fade_anim.setEndValue(self.opacity_pct / 100.0)
        self._fade_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        QTimer.singleShot(10, self._fade_anim.start)

        self._edit_timer = QTimer(self)
        self._edit_timer.setSingleShot(True)
        self._edit_timer.setInterval(120)
        self._edit_timer.timeout.connect(self._flush_content_edited)

        self._trim_timer = QTimer(self)
        self._trim_timer.setSingleShot(True)
        self._trim_timer.setInterval(3000)
        self._trim_timer.timeout.connect(_trim_memory)

        self.autosave_timer = QTimer(self)
        self.autosave_timer.timeout.connect(self._autosave_if_dirty)
        self.autosave_timer.start(3500)

    def _build_ui(self):
        self.outer = QVBoxLayout(self)
        self.outer.setContentsMargins(10, 10, 10, 10)

        self.shell = QFrame()
        self.shell.setObjectName("shell")
        self.outer.addWidget(self.shell)

        shell_lay = QHBoxLayout(self.shell)
        shell_lay.setContentsMargins(0, 0, 0, 0)
        shell_lay.setSpacing(0)

        self.sidebar = QFrame()
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setMinimumWidth(0)
        self.sidebar.setMaximumWidth(242)
        self.sidebar.resize(242, self.height())
        self._sb_anim = None
        sb = QVBoxLayout(self.sidebar)
        sb.setContentsMargins(14, 16, 14, 6)
        sb.setSpacing(10)

        brand_row = QHBoxLayout()
        brand_row.setSpacing(0)
        self.lbl_kanji = QLabel("紙")
        self.lbl_kanji.setObjectName("kanjiBadge")
        self.lbl_kanji.setFixedSize(28, 28)
        self.lbl_kanji.setAlignment(Qt.AlignmentFlag.AlignCenter)
        brand_row.addWidget(self.lbl_kanji)

        brand_row.addSpacing(12)
        for idx, ch in enumerate("KAMI"):
            lbl_ch = QLabel(ch)
            lbl_ch.setObjectName("brand")
            lbl_ch.setAlignment(Qt.AlignmentFlag.AlignCenter)
            brand_row.addWidget(lbl_ch)
            if idx < 3:
                brand_row.addStretch(1)
        brand_row.addSpacing(12)

        self.btn_new = VectorIconButton("plus", 30)
        self.btn_new.setToolTip("Новая заметка (Ctrl+N)")
        self.btn_new.clicked.connect(self.create_note)
        brand_row.addWidget(self.btn_new)
        sb.addLayout(brand_row)

        self.inp_search = QLineEdit()
        self.inp_search.setObjectName("searchBox")
        self.inp_search.setPlaceholderText("Поиск...")
        self.inp_search.textChanged.connect(self._refresh_list)
        sb.addWidget(self.inp_search)

        self.note_list = QListWidget()
        self.note_list.setObjectName("noteList")
        self.note_list.setFrameShape(QFrame.Shape.NoFrame)
        self.note_list.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.note_list.setSpacing(4)
        self.note_list.currentRowChanged.connect(self._on_select_row)
        self.note_list.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.note_list.customContextMenuRequested.connect(self._on_list_menu)
        sb.addWidget(self.note_list, 1)

        sb_foot = QHBoxLayout()
        sb_foot.setContentsMargins(0, 0, 0, 0)
        self.btn_del = QPushButton("Удалить")
        self.btn_del.setObjectName("ghostBtn")
        self.btn_del.setFixedHeight(26)
        self.btn_del.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_del.clicked.connect(self.delete_current_note)
        sb_foot.addWidget(self.btn_del)
        sb_foot.addStretch(1)
        sb.addLayout(sb_foot)

        shell_lay.addWidget(self.sidebar)

        self.right = QWidget()
        self.right.setObjectName("editorArea")
        self.ascii_layer = AmbientAsciiBg(self.right)
        self.ascii_layer.lower()
        self.ascii_layer.set_style(self.ascii_style)
        _orig_right_resize = self.right.resizeEvent
        def _right_resize(ev):
            _orig_right_resize(ev)
            self.ascii_layer.setGeometry(self.right.rect())
            self.ascii_layer.lower()
        self.right.resizeEvent = _right_resize
        rl = QVBoxLayout(self.right)
        rl.setContentsMargins(0, 0, 0, 0)
        rl.setSpacing(0)

        self.topbar = QFrame()
        self.topbar.setObjectName("topbar")
        self.topbar.setFixedHeight(48)
        tb = QHBoxLayout(self.topbar)
        tb.setContentsMargins(16, 10, 14, 0)
        tb.setSpacing(6)

        self.btn_toggle_sb = VectorIconButton("sidebar", 30)
        self.btn_toggle_sb.setToolTip("Список заметок (Ctrl+B)")
        self.btn_toggle_sb.clicked.connect(self._toggle_sidebar)
        tb.addWidget(self.btn_toggle_sb)

        self.lbl_ext_badge = QLabel("")
        self.lbl_ext_badge.setObjectName("extBadge")
        self.lbl_ext_badge.setVisible(False)
        tb.addWidget(self.lbl_ext_badge)

        self.lbl_meta = QLabel("0 слов · 0 симв.")
        self.lbl_meta.setObjectName("meta")
        tb.addWidget(self.lbl_meta)
        tb.addStretch(1)

        self.btn_md = VectorIconButton("svg", 30, svg_raw=EYE_SVG)
        self.btn_md.setCheckable(True)
        self.btn_md.setVisible(False)
        self.btn_md.setToolTip("Превью Markdown (Ctrl+P)")
        self.btn_md.clicked.connect(self._toggle_md_preview)
        tb.addWidget(self.btn_md)

        self.btn_file = QPushButton("Файл")
        self.btn_file.setObjectName("pillBtn")
        self.btn_file.setFixedHeight(30)
        self.btn_file.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_file.clicked.connect(self._open_file_menu)
        tb.addWidget(self.btn_file)

        self.btn_settings = VectorIconButton("settings", 30)
        self.btn_settings.setCheckable(True)
        self.btn_settings.setToolTip("Настройки (Ctrl+,)")
        self.btn_settings.clicked.connect(self._toggle_settings)
        tb.addWidget(self.btn_settings)

        tb.addSpacing(8)

        self.btn_min = VectorIconButton("min", 30)
        self.btn_min.clicked.connect(self.showMinimized)
        tb.addWidget(self.btn_min)

        self.btn_max = VectorIconButton("max", 30)
        self.btn_max.clicked.connect(self._toggle_maximize)
        tb.addWidget(self.btn_max)

        self.btn_close = VectorIconButton("close", 30, danger=True)
        self.btn_close.clicked.connect(self.close)
        tb.addWidget(self.btn_close)

        rl.addWidget(self.topbar)

        self.stack = QStackedWidget()
        rl.addWidget(self.stack, 1)

        editor_page = QWidget()
        ep = QVBoxLayout(editor_page)
        ep.setContentsMargins(0, 0, 0, 0)
        ep.setSpacing(0)

        self.find_bar = QFrame()
        self.find_bar.setVisible(False)
        fb_outer = QVBoxLayout(self.find_bar)
        fb_outer.setContentsMargins(38, 8, 38, 0)
        fb_outer.setSpacing(6)

        fb = QHBoxLayout()
        fb.setSpacing(6)
        self.inp_find = QLineEdit()
        self.inp_find.setObjectName("searchBox")
        self.inp_find.setPlaceholderText("Найти в тексте... (Enter — далее, Esc — закрыть)")
        self.inp_find.returnPressed.connect(self._find_next)
        fb.addWidget(self.inp_find, 1)
        self.b_fn = QPushButton("Далее")
        self.b_fn.setObjectName("pillBtn")
        self.b_fn.setFixedHeight(30)
        self.b_fn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.b_fn.clicked.connect(self._find_next)
        fb.addWidget(self.b_fn)
        b_fc = VectorIconButton("close", 30)
        b_fc.clicked.connect(self._close_find_bar)
        fb.addWidget(b_fc)
        fb_outer.addLayout(fb)

        self.replace_wrap = QWidget()
        self.replace_wrap.setVisible(False)
        rb = QHBoxLayout(self.replace_wrap)
        rb.setContentsMargins(0, 0, 0, 0)
        rb.setSpacing(6)
        self.inp_replace = QLineEdit()
        self.inp_replace.setObjectName("searchBox")
        self.inp_replace.setPlaceholderText("Заменить на...")
        self.inp_replace.returnPressed.connect(self._replace_one)
        rb.addWidget(self.inp_replace, 1)
        self.b_rep_one = QPushButton("Заменить")
        self.b_rep_one.setObjectName("pillBtn")
        self.b_rep_one.setFixedHeight(30)
        self.b_rep_one.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.b_rep_one.clicked.connect(self._replace_one)
        rb.addWidget(self.b_rep_one)
        self.b_rep_all = QPushButton("Все")
        self.b_rep_all.setObjectName("pillBtn")
        self.b_rep_all.setFixedHeight(30)
        self.b_rep_all.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.b_rep_all.clicked.connect(self._replace_all)
        rb.addWidget(self.b_rep_all)
        fb_outer.addWidget(self.replace_wrap)
        ep.addWidget(self.find_bar)

        self.canvas_wrap = QWidget()
        self.canvas_lay = QVBoxLayout(self.canvas_wrap)
        self.canvas_lay.setContentsMargins(40, 18, 40, 8)
        self.canvas_lay.setSpacing(10)

        self.inp_title = QLineEdit()
        self.inp_title.setObjectName("noteTitle")
        self.inp_title.setPlaceholderText("Без названия")
        self.inp_title.textChanged.connect(self._on_content_edited)
        self.canvas_lay.addWidget(self.inp_title)

        self.editor_stack = QStackedWidget()
        self.editor = ModernEditor()
        self.editor.setObjectName("editor")
        self.editor.setLineWrapMode(
            QPlainTextEdit.LineWrapMode.WidgetWidth if self.word_wrap else QPlainTextEdit.LineWrapMode.NoWrap
        )
        self.editor.textChanged.connect(self._on_content_edited)
        self.editor_stack.addWidget(self.editor)

        self.md_preview = QTextBrowser()
        self.md_preview.setObjectName("mdPreview")
        self.md_preview.setFrameShape(QFrame.Shape.NoFrame)
        self.md_preview.setOpenLinks(False)
        self.md_preview.anchorClicked.connect(self._on_md_link_clicked)
        self.editor_stack.addWidget(self.md_preview)

        self.canvas_lay.addWidget(self.editor_stack, 1)

        ep.addWidget(self.canvas_wrap, 1)
        self.stack.addWidget(editor_page)

        self.stack.addWidget(self._build_settings_page())

        bottom_bar = QHBoxLayout()
        bottom_bar.setContentsMargins(40, 0, 5, 6)
        self.lbl_file_info = QLabel("")
        self.lbl_file_info.setObjectName("meta")
        self.lbl_file_info.setFixedHeight(26)
        self.lbl_file_info.setAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
        bottom_bar.addWidget(self.lbl_file_info)
        bottom_bar.addStretch(1)
        self.grip = QSizeGrip(self)
        self.grip.setFixedSize(14, 14)
        bottom_bar.addWidget(self.grip, 0, Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignRight)
        rl.addLayout(bottom_bar)

        shell_lay.addWidget(self.right, 1)

        self.drop_overlay = QFrame(self.shell)
        self.drop_overlay.setObjectName("dropOverlay")
        self.drop_overlay.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        self.drop_overlay.setVisible(False)
        dl = QVBoxLayout(self.drop_overlay)
        dl.setContentsMargins(24, 24, 24, 24)
        self.drop_box = QFrame()
        self.drop_box.setObjectName("dropBox")
        dbl = QVBoxLayout(self.drop_box)
        dbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        dbl.setSpacing(8)
        self.lbl_drop_kanji = QLabel("紙")
        self.lbl_drop_kanji.setObjectName("dropKanji")
        self.lbl_drop_kanji.setAlignment(Qt.AlignmentFlag.AlignCenter)
        dbl.addWidget(self.lbl_drop_kanji)
        self.lbl_drop_title = QLabel("")
        self.lbl_drop_title.setObjectName("dropTitle")
        self.lbl_drop_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        dbl.addWidget(self.lbl_drop_title)
        self.lbl_drop_sub = QLabel("")
        self.lbl_drop_sub.setObjectName("meta")
        self.lbl_drop_sub.setAlignment(Qt.AlignmentFlag.AlignCenter)
        dbl.addWidget(self.lbl_drop_sub)
        dl.addWidget(self.drop_box)

    def _build_settings_page(self) -> QWidget:
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")
        scroll.viewport().setObjectName("settingsVp")
        scroll.viewport().setStyleSheet("QWidget#settingsVp { background: transparent; }")

        page = QWidget()
        page.setObjectName("settingsPage")
        page.setStyleSheet("QWidget#settingsPage { background: transparent; }")
        lay = QVBoxLayout(page)
        lay.setContentsMargins(36, 14, 36, 20)
        lay.setSpacing(12)

        hdr = QHBoxLayout()
        btn_back = VectorIconButton("back", 30)
        btn_back.clicked.connect(lambda: self._set_settings_open(False))
        hdr.addWidget(btn_back)
        hdr.addSpacing(8)
        self.lbl_settings_h = QLabel("Настройки  紙")
        self.lbl_settings_h.setObjectName("settingsTitle")
        hdr.addWidget(self.lbl_settings_h)
        hdr.addStretch(1)
        lay.addLayout(hdr)

        self.lbl_sec_th = QLabel("ТЕМА ОФОРМЛЕНИЯ")
        self.lbl_sec_th.setObjectName("sectionLabel")
        lay.addWidget(self.lbl_sec_th)

        th_grid = QGridLayout()
        th_grid.setSpacing(8)
        self.theme_btns: dict[str, QPushButton] = {}
        for idx, (k, v) in enumerate(THEMES.items()):
            b = QPushButton(v["name_ru"])
            b.setObjectName("choiceCard")
            b.setCheckable(True)
            b.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            b.clicked.connect(lambda ch, tk=k: self._set_theme(tk))
            self.theme_btns[k] = b
            th_grid.addWidget(b, idx // 3, idx % 3)
        lay.addLayout(th_grid)

        self.lbl_sec_f = QLabel("ШРИФТ")
        self.lbl_sec_f.setObjectName("sectionLabel")
        lay.addWidget(self.lbl_sec_f)

        f_grid = QGridLayout()
        f_grid.setSpacing(8)
        self.font_btns: dict[str, QPushButton] = {}
        for idx, fam in enumerate(self.fonts):
            b = QPushButton(fam)
            b.setObjectName("choiceCard")
            b.setCheckable(True)
            b.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            b.clicked.connect(lambda ch, fm=fam: self._set_font(fm))
            self.font_btns[fam] = b
            f_grid.addWidget(b, idx // 3, idx % 3)
        lay.addLayout(f_grid)

        sliders_box = QFrame()
        sliders_box.setObjectName("settingsCard")
        sbl = QGridLayout(sliders_box)
        sbl.setContentsMargins(18, 16, 18, 16)
        sbl.setHorizontalSpacing(18)
        sbl.setVerticalSpacing(14)

        self.lbl_size_val = QLabel(f"Размер шрифта: {self.font_size} pt")
        self.lbl_size_val.setObjectName("cardLabel")
        sbl.addWidget(self.lbl_size_val, 0, 0)
        self.sld_size = QSlider(Qt.Orientation.Horizontal)
        self.sld_size.setRange(8, 24)
        self.sld_size.setValue(self.font_size)
        self.sld_size.valueChanged.connect(self._on_size_slider)
        sbl.addWidget(self.sld_size, 0, 1)

        self.lbl_op_val = QLabel(f"Прозрачность окна: {self.opacity_pct}%")
        self.lbl_op_val.setObjectName("cardLabel")
        sbl.addWidget(self.lbl_op_val, 1, 0)
        self.sld_op = QSlider(Qt.Orientation.Horizontal)
        self.sld_op.setRange(65, 100)
        self.sld_op.setValue(self.opacity_pct)
        self.sld_op.valueChanged.connect(self._on_opacity_slider)
        sbl.addWidget(self.sld_op, 1, 1)
        lay.addWidget(sliders_box)

        self.lbl_sec_lang = QLabel("ЯЗЫК / LANGUAGE")
        self.lbl_sec_lang.setObjectName("sectionLabel")
        lay.addWidget(self.lbl_sec_lang)

        lang_row = QHBoxLayout()
        lang_row.setSpacing(8)
        self.btn_lang_ru = QPushButton("Русский")
        self.btn_lang_ru.setObjectName("choiceCard")
        self.btn_lang_ru.setCheckable(True)
        self.btn_lang_ru.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_lang_ru.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_lang_ru.clicked.connect(lambda: self._set_lang("ru"))
        lang_row.addWidget(self.btn_lang_ru)

        self.btn_lang_en = QPushButton("English")
        self.btn_lang_en.setObjectName("choiceCard")
        self.btn_lang_en.setCheckable(True)
        self.btn_lang_en.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_lang_en.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_lang_en.clicked.connect(lambda: self._set_lang("en"))
        lang_row.addWidget(self.btn_lang_en)

        lang_row.addSpacing(12)

        self.btn_opt_top = QPushButton("Поверх всех окон")
        self.btn_opt_top.setObjectName("choiceCard")
        self.btn_opt_top.setCheckable(True)
        self.btn_opt_top.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_opt_top.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_opt_top.clicked.connect(self._toggle_on_top)
        lang_row.addWidget(self.btn_opt_top)

        self.btn_opt_wrap = QPushButton("Перенос по словам")
        self.btn_opt_wrap.setObjectName("choiceCard")
        self.btn_opt_wrap.setCheckable(True)
        self.btn_opt_wrap.setChecked(self.word_wrap)
        self.btn_opt_wrap.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_opt_wrap.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_opt_wrap.clicked.connect(self._toggle_word_wrap)
        lang_row.addWidget(self.btn_opt_wrap)

        lang_row.addStretch(1)
        lay.addLayout(lang_row)

        self.lbl_sec_ascii = QLabel("ASCII-ФОН")
        self.lbl_sec_ascii.setObjectName("sectionLabel")
        lay.addWidget(self.lbl_sec_ascii)

        ascii_row = QHBoxLayout()
        ascii_row.setSpacing(8)
        self.ascii_btns: dict[str, QPushButton] = {}
        for sk in ASCII_STYLES:
            b = QPushButton(sk)
            b.setObjectName("choiceCard")
            b.setCheckable(True)
            b.setChecked(sk == self.ascii_style)
            b.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            b.clicked.connect(lambda ch, st=sk: self._set_ascii_style(st))
            self.ascii_btns[sk] = b
            ascii_row.addWidget(b)
        ascii_row.addStretch(1)
        lay.addLayout(ascii_row)

        lay.addStretch(1)

        self._vec_btns = [
            self.btn_new,
            self.btn_toggle_sb,
            self.btn_md,
            self.btn_settings,
            self.btn_min,
            self.btn_max,
            self.btn_close,
            btn_back,
        ]
        scroll.setWidget(page)
        return scroll

    def _setup_shortcuts(self):
        QShortcut(QKeySequence("Ctrl+N"), self, self.create_note)
        QShortcut(QKeySequence("Ctrl+S"), self, self.export_note)
        QShortcut(QKeySequence("Ctrl+Shift+S"), self, self.save_note_as)
        QShortcut(QKeySequence("Ctrl+O"), self, self.import_file)
        QShortcut(QKeySequence("Ctrl+F"), self, lambda: self._open_find_bar(False))
        QShortcut(QKeySequence("Ctrl+H"), self, lambda: self._open_find_bar(True))
        QShortcut(QKeySequence("Ctrl+P"), self, self._toggle_md_preview)
        QShortcut(QKeySequence("F11"), self, self._toggle_zen_mode)
        QShortcut(QKeySequence("Ctrl+,"), self, self._toggle_settings)
        QShortcut(QKeySequence("Escape"), self, self._on_escape)
        QShortcut(QKeySequence("Ctrl+B"), self, self._toggle_sidebar)
        QShortcut(QKeySequence("Ctrl+="), self, lambda: self.adjust_font_size(1))
        QShortcut(QKeySequence("Ctrl+-"), self, lambda: self.adjust_font_size(-1))

    def _on_escape(self):
        if self.zen_mode:
            self._toggle_zen_mode()
        elif self.stack.currentIndex() == 1:
            self._set_settings_open(False)
        elif self.find_bar.isVisible():
            self._close_find_bar()

    def _toggle_zen_mode(self):
        self.zen_mode = not self.zen_mode
        if self.zen_mode:
            self._set_settings_open(False)
            self._pre_zen_max = self._is_max
            self._pre_zen_sb = self.sidebar_visible
            self.sidebar.setVisible(False)
            self.topbar.setVisible(False)
            self.grip.setVisible(False)
            self._is_max = True
            self.outer.setContentsMargins(0, 0, 0, 0)
            self.showFullScreen()
            self._apply_zen_margins()
        else:
            self.sidebar.setVisible(self._pre_zen_sb)
            self.topbar.setVisible(True)
            self.canvas_lay.setContentsMargins(40, 18, 40, 8)
            if self._pre_zen_max:
                self._is_max = True
                self.outer.setContentsMargins(0, 0, 0, 0)
                self.grip.setVisible(False)
                self.showMaximized()
            else:
                self._is_max = False
                self.outer.setContentsMargins(10, 10, 10, 10)
                self.grip.setVisible(True)
                self.showNormal()
        self._apply_theme()

    def _apply_zen_margins(self):
        if self.zen_mode:
            side = max(48, (self.width() - 760) // 2)
            self.canvas_lay.setContentsMargins(side, 44, side, 16)

    def _on_md_link_clicked(self, url: QUrl):
        QDesktopServices.openUrl(url)

    def _is_current_md(self) -> bool:
        note = self._get_note(self.active_id)
        if not note:
            return False
        return (note.get("file") or "").lower().endswith(".md")

    def _animate_fade(self, widget: QWidget, duration: int = 160):
        eff = QGraphicsOpacityEffect(widget)
        widget.setGraphicsEffect(eff)
        anim = QPropertyAnimation(eff, b"opacity", widget)
        anim.setDuration(duration)
        anim.setStartValue(0.25)
        anim.setEndValue(1.0)
        anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        anim.finished.connect(lambda: widget.setGraphicsEffect(None))
        anim.start()
        widget._active_fade = anim

    def _toggle_md_preview(self):
        if not self._is_current_md():
            return
        self._set_settings_open(False)
        show_md = self.editor_stack.currentIndex() == 0
        self.btn_md.setChecked(show_md)
        if show_md:
            self._render_markdown()
            self.editor_stack.setCurrentIndex(1)
            self._animate_fade(self.md_preview, 170)
        else:
            self.editor_stack.setCurrentIndex(0)
            self._animate_fade(self.editor, 150)
            self.editor.setFocus()

    def _highlight_code(self, code: str, th: dict) -> str:
        esc = html.escape(code)
        kw = r"\b(def|class|return|import|from|as|if|elif|else|for|while|in|not|and|or|try|except|with|async|await|const|let|var|function|true|false|null|None|True|False)\b"
        str_col = "#C96A2B" if self.theme_key in ("sakura", "ceramic", "cream", "matcha") else "#E5B567"
        out_lines = []
        for line in esc.splitlines():
            comment = ""
            m_com = re.search(r"(#.*|//.*)$", line)
            if m_com and not ("&quot;" in line[: m_com.start()] and line[: m_com.start()].count("&quot;") % 2 == 1):
                comment = f'<span style="color:{th["muted"]};">{m_com.group(0)}</span>'
                line = line[: m_com.start()]
            line = re.sub(r'(&quot;[^&]*?&quot;|&#x27;[^&]*?&#x27;)', rf'<span style="color:{str_col};">\1</span>', line)
            parts = re.split(r"(<[^>]+>)", line)
            for i in range(0, len(parts), 2):
                parts[i] = re.sub(kw, rf'<span style="color:{th["accent"]}; font-weight:600;">\1</span>', parts[i])
            out_lines.append("".join(parts) + comment)
        return "<br>".join(out_lines)

    def _render_markdown(self):
        ensure_font_loaded("JetBrains Mono")
        th = THEMES[self.theme_key]
        raw = self.editor.toPlainText()

        code_blocks: list[str] = []

        def _repl_fence(m):
            lang = (m.group(1) or "").strip()
            body = m.group(2).rstrip("\n")
            highlighted = self._highlight_code(body, th)
            lang_row = (
                f'<tr><td style="padding:5px 14px 2px 14px; font-size:8pt; color:{th["muted"]}; font-family:\'{self.font_family}\',sans-serif; border-bottom:1px solid {th["border"]};">{html.escape(lang.upper())}</td></tr>'
                if lang
                else ""
            )
            box = (
                f'<table width="100%" cellspacing="0" cellpadding="0" style="background-color:{th["sidebar"]}; border:1px solid {th["border"]}; margin:10px 0px;">'
                f"{lang_row}"
                f'<tr><td style="padding:11px 14px; font-family:\'JetBrains Mono\',Consolas,monospace; font-size:{max(9, self.font_size - 1)}pt; color:{th["text"]}; white-space:pre-wrap;">{highlighted}</td></tr>'
                f"</table>"
            )
            idx = len(code_blocks)
            code_blocks.append(box)
            return f"\n\nKAMI_CODE_BLOCK_{idx}\n\n"

        processed = re.sub(r"```([a-zA-Z0-9_+-]*)\n(.*?)```", _repl_fence, raw, flags=re.DOTALL)

        self.md_preview.document().setDefaultStyleSheet(
            f"""
            body {{ color: {th['text']}; font-family: '{self.font_family}', 'Segoe UI'; font-size: {self.font_size}pt; }}
            a {{ color: {th['accent']}; text-decoration: none; }}
            code {{ background-color: {th['sidebar']}; padding: 2px 5px; font-family: 'JetBrains Mono', Consolas, monospace; font-size: {max(9, self.font_size - 1)}pt; }}
            blockquote {{ color: {th['muted']}; border-left: 3px solid {th['accent']}; padding-left: 10px; margin-left: 4px; }}
            table {{ border-collapse: collapse; margin: 10px 0px; }}
            th, td {{ border: 1px solid {th['border']}; padding: 6px 12px; }}
            th {{ background-color: {th['sidebar']}; font-weight: 600; }}
            hr {{ border: none; border-top: 1px solid {th['border']}; }}
            """
        )
        self.md_preview.setMarkdown(processed)
        if code_blocks:
            rendered_html = self.md_preview.toHtml()
            for idx, box in enumerate(code_blocks):
                rendered_html = rendered_html.replace(f"<p>KAMI_CODE_BLOCK_{idx}</p>", box)
                rendered_html = rendered_html.replace(f"KAMI_CODE_BLOCK_{idx}", box)
            self.md_preview.setHtml(rendered_html)

    def _toggle_settings(self):
        self._set_settings_open(self.stack.currentIndex() == 0)

    def _set_settings_open(self, open_: bool):
        target_idx = 1 if open_ else 0
        if self.stack.currentIndex() != target_idx:
            self.stack.setCurrentIndex(target_idx)
            self._animate_fade(self.stack.currentWidget(), 170)
        self.btn_settings.setChecked(open_)

    def _open_find_bar(self, with_replace: bool = False):
        self._set_settings_open(False)
        if self.editor_stack.currentIndex() == 1:
            self.editor_stack.setCurrentIndex(0)
            self.btn_md.setChecked(False)
        self.find_bar.setVisible(True)
        self.replace_wrap.setVisible(with_replace)
        self.inp_find.setFocus()
        self.inp_find.selectAll()

    def _close_find_bar(self):
        self.find_bar.setVisible(False)
        self.replace_wrap.setVisible(False)

    def _find_next(self):
        q = self.inp_find.text()
        if not q:
            return False
        if not self.editor.find(q):
            cur = self.editor.textCursor()
            cur.movePosition(QTextCursor.MoveOperation.Start)
            self.editor.setTextCursor(cur)
            return self.editor.find(q)
        return True

    def _replace_one(self):
        q = self.inp_find.text()
        rep = self.inp_replace.text()
        if not q:
            return
        cur = self.editor.textCursor()
        if cur.hasSelection() and cur.selectedText() == q:
            cur.insertText(rep)
        self._find_next()

    def _replace_all(self):
        q = self.inp_find.text()
        rep = self.inp_replace.text()
        if not q:
            return
        txt = self.editor.toPlainText()
        if q in txt:
            self.editor.setPlainText(txt.replace(q, rep))

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and event.position().y() <= 60:
            self._drag_pos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if self._drag_pos is not None and event.buttons() & Qt.MouseButton.LeftButton:
            if not self._is_max:
                self.move(event.globalPosition().toPoint() - self._drag_pos)
            event.accept()

    def mouseReleaseEvent(self, event):
        self._drag_pos = None

    def mouseDoubleClickEvent(self, event):
        if event.position().y() <= 56:
            self._toggle_maximize()

    def _toggle_maximize(self):
        if self._is_max:
            self._is_max = False
            self.btn_max.icon_kind = "max"
            self.outer.setContentsMargins(10, 10, 10, 10)
            self.grip.setVisible(True)
            self.showNormal()
        else:
            self._is_max = True
            self.btn_max.icon_kind = "restore"
            self.outer.setContentsMargins(0, 0, 0, 0)
            self.grip.setVisible(False)
            self.showMaximized()
        self._apply_theme()

    def _toggle_sidebar(self):
        self.sidebar_visible = not self.sidebar_visible
        start_w = self.sidebar.maximumWidth() if self.sidebar.isVisible() else 0
        end_w = 242 if self.sidebar_visible else 0
        if self.sidebar_visible:
            self.sidebar.setVisible(True)
        self._sb_anim = QPropertyAnimation(self.sidebar, b"maximumWidth")
        self._sb_anim.setDuration(220)
        self._sb_anim.setStartValue(start_w)
        self._sb_anim.setEndValue(end_w)
        self._sb_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        if not self.sidebar_visible:
            self._sb_anim.finished.connect(lambda: self.sidebar.setVisible(False))
        self._sb_anim.start()

    def _toggle_on_top(self, checked: bool):
        self.on_top = checked
        self.btn_opt_top.setChecked(checked)
        self.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint, checked)
        self.show()

    def _toggle_word_wrap(self, checked: bool):
        self.word_wrap = checked
        self.editor.setLineWrapMode(
            QPlainTextEdit.LineWrapMode.WidgetWidth if checked else QPlainTextEdit.LineWrapMode.NoWrap
        )
        self._save_cfg()

    def _set_ascii_style(self, style: str):
        self.ascii_style = style
        for sk, b in self.ascii_btns.items():
            b.setChecked(sk == style)
        if hasattr(self, "ascii_layer"):
            self.ascii_layer.set_style(style)
            self.ascii_layer.setGeometry(self.right.rect())
            self.ascii_layer.lower()
        self._save_cfg()

    def _tr(self, key: str) -> str:
        return STRINGS[self.lang][key]

    def _set_lang(self, lang: str):
        if lang in STRINGS:
            self.lang = lang
            self._apply_language()
            self._save_cfg()

    def _apply_language(self):
        self.inp_search.setPlaceholderText(self._tr("search"))
        self.btn_del.setText(self._tr("delete"))
        self.btn_file.setText(self._tr("file"))
        self.inp_find.setPlaceholderText(self._tr("find_ph"))
        self.inp_replace.setPlaceholderText(self._tr("replace_ph"))
        self.b_rep_one.setText(self._tr("replace_one"))
        self.b_rep_all.setText(self._tr("replace_all"))
        self.b_fn.setText(self._tr("next"))
        self.inp_title.setPlaceholderText(self._tr("untitled"))
        self.editor.setPlaceholderText(self._tr("body_ph"))
        self.lbl_settings_h.setText(f"{self._tr('settings')}  紙")
        self.lbl_sec_th.setText(self._tr("sec_theme"))
        self.lbl_sec_f.setText(self._tr("sec_font"))
        self.lbl_sec_lang.setText(self._tr("sec_lang"))
        self.lbl_size_val.setText(f"{self._tr('font_size')}: {self.font_size} pt")
        self.lbl_op_val.setText(f"{self._tr('opacity')}: {self.opacity_pct}%")
        self.btn_opt_top.setText(self._tr("on_top"))
        self.btn_opt_wrap.setText(self._tr("word_wrap"))
        self.lbl_sec_ascii.setText(self._tr("sec_ascii"))
        for sk, b in self.ascii_btns.items():
            b.setText(self._tr(f"ascii_{sk}"))
        self.btn_new.setToolTip(self._tr("tip_new"))
        self.btn_toggle_sb.setToolTip(self._tr("tip_sb"))
        self.btn_settings.setToolTip(self._tr("tip_set"))
        self.btn_md.setToolTip(self._tr("tip_md"))
        self.lbl_drop_title.setText(self._tr("drop_title"))
        self.lbl_drop_sub.setText(self._tr("drop_sub"))
        self.btn_lang_ru.setChecked(self.lang == "ru")
        self.btn_lang_en.setChecked(self.lang == "en")
        name_key = "name_ru" if self.lang == "ru" else "name_en"
        for tk, b in self.theme_btns.items():
            b.setText(THEMES[tk][name_key])
        self._update_meta()
        if self.notes:
            self._refresh_list()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if hasattr(self, "drop_overlay"):
            self.drop_overlay.setGeometry(self.shell.rect())
        if hasattr(self, "ascii_layer"):
            self.ascii_layer.setGeometry(self.right.rect())
            self.ascii_layer.lower()
        if self.zen_mode:
            self._apply_zen_margins()

    def changeEvent(self, event):
        super().changeEvent(event)
        et = event.type()
        if et == QEvent.Type.WindowStateChange:
            minimized = bool(self.windowState() & Qt.WindowState.WindowMinimized)
            if hasattr(self, "ascii_layer"):
                self.ascii_layer.set_paused(minimized)
            if minimized:
                self._trim_timer.stop()
                QTimer.singleShot(150, _trim_memory)
        elif et == QEvent.Type.ActivationChange:
            active = self.isActiveWindow()
            if hasattr(self, "ascii_layer"):
                self.ascii_layer.set_paused(not active)
            if active:
                self._trim_timer.stop()
            else:
                self._trim_timer.start()

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
            self.drop_overlay.setGeometry(self.shell.rect())
            self.drop_overlay.raise_()
            self.drop_overlay.setVisible(True)

    def dragLeaveEvent(self, event):
        self.drop_overlay.setVisible(False)

    def dropEvent(self, event):
        self.drop_overlay.setVisible(False)
        for url in event.mimeData().urls():
            if url.isLocalFile():
                self.open_path(url.toLocalFile())
        event.acceptProposedAction()

    def _on_size_slider(self, val: int):
        self.font_size = val
        self.lbl_size_val.setText(f"{self._tr('font_size')}: {val} pt")
        self._apply_theme()
        self._save_cfg()

    def _on_opacity_slider(self, val: int):
        self.opacity_pct = val
        self.lbl_op_val.setText(f"{self._tr('opacity')}: {val}%")
        self.setWindowOpacity(val / 100.0)
        self._save_cfg()

    def _make_clean_menu(self) -> QMenu:
        th = THEMES[self.theme_key]
        menu = QMenu(self)
        menu.setWindowFlags(
            menu.windowFlags()
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.NoDropShadowWindowHint
        )
        menu.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        menu.setStyleSheet(
            f"""
            QMenu {{
                background-color: {th['pill']};
                color: {th['text']};
                border: 1px solid {th['border']};
                border-radius: 12px;
                padding: 6px;
                font-family: '{self.font_family}', 'Segoe UI';
                font-size: 10px;
            }}
            QMenu::item {{
                padding: 8px 16px;
                border-radius: 8px;
            }}
            QMenu::item:selected {{
                background-color: {th['card_hov']};
            }}
            QMenu::separator {{
                height: 1px;
                background: {th['border']};
                margin: 4px 10px;
            }}
            """
        )
        return menu

    def _open_file_menu(self):
        menu = self._make_clean_menu()
        menu.addAction(f"{self._tr('new_note')}\tCtrl+N").triggered.connect(self.create_note)
        menu.addAction(f"{self._tr('open')}\tCtrl+O").triggered.connect(self.import_file)
        menu.addSeparator()
        menu.addAction(f"{self._tr('save')}\tCtrl+S").triggered.connect(self.export_note)
        menu.addAction(f"{self._tr('save_as')}\tCtrl+Shift+S").triggered.connect(self.save_note_as)
        menu.addAction(self._tr("export_pdf")).triggered.connect(self.export_pdf)
        menu.addAction(self._tr("export_png")).triggered.connect(self.export_png)
        menu.addSeparator()
        menu.addAction(f"{self._tr('find')}\tCtrl+F").triggered.connect(lambda: self._open_find_bar(False))
        menu.addAction(f"{self._tr('replace_menu')}\tCtrl+H").triggered.connect(lambda: self._open_find_bar(True))
        menu.addAction(f"{self._tr('zen')}\tF11").triggered.connect(self._toggle_zen_mode)
        menu.addAction(f"{self._tr('settings')}\tCtrl+,").triggered.connect(lambda: self._set_settings_open(True))
        menu.addSeparator()
        menu.addAction(self._tr("exit")).triggered.connect(self.close)
        menu.exec(self.btn_file.mapToGlobal(QPoint(0, self.btn_file.height() + 6)))
        self.btn_file.setAttribute(Qt.WidgetAttribute.WA_UnderMouse, False)
        QApplication.sendEvent(self.btn_file, QEvent(QEvent.Type.Leave))
        self.btn_file.update()

    def _on_list_menu(self, pos):
        item = self.note_list.itemAt(pos)
        if not item:
            return
        nid = item.data(Qt.ItemDataRole.UserRole)
        note = self._get_note(nid)
        if not note:
            return
        menu = self._make_clean_menu()
        is_pinned = bool(note.get("pinned", False))
        a_pin = menu.addAction(self._tr("unpin_note") if is_pinned else self._tr("pin_note"))
        a_del = menu.addAction(self._tr("delete_note"))
        chosen = menu.exec(self.note_list.mapToGlobal(pos))
        if chosen == a_pin:
            note["pinned"] = not is_pinned
            self._refresh_list()
            self._save_notes()
        elif chosen == a_del:
            self.active_id = nid
            self.delete_current_note()

    def _set_theme(self, key: str):
        self.theme_key = key
        self._apply_theme()
        self._save_cfg()

    def _set_font(self, fam: str):
        self.font_family = ensure_font_loaded(fam)
        self._apply_theme()
        self._save_cfg()

    def adjust_font_size(self, delta: int):
        v = max(8, min(24, self.font_size + delta))
        self.sld_size.setValue(v)

    def _apply_theme(self):
        th = THEMES[self.theme_key]
        rad = 0 if self._is_max else 18
        sb_rad = 0 if self._is_max else 18
        shell_border = "none" if self._is_max else f"1px solid {th['border']}"

        f_title = QFont(self.font_family, max(14, self.font_size + 7), QFont.Weight.DemiBold)
        f_title.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
        f_title.setStyleStrategy(QFont.StyleStrategy.PreferAntialias)
        self.inp_title.setFont(f_title)
        f_body = QFont(self.font_family, self.font_size)
        f_body.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
        f_body.setStyleStrategy(QFont.StyleStrategy.PreferAntialias)
        self.editor.setFont(f_body)
        self.md_preview.setFont(f_body)
        app = QApplication.instance()
        if app:
            f_ui = QFont(self.font_family, 10)
            f_ui.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
            f_ui.setStyleStrategy(QFont.StyleStrategy.PreferAntialias)
            app.setFont(f_ui)
        if self.editor_stack.currentIndex() == 1:
            self._render_markdown()

        for tk, b in self.theme_btns.items():
            b.setChecked(tk == self.theme_key)
        for fm, b in self.font_btns.items():
            b.setChecked(fm == self.font_family)

        for vb in self._vec_btns:
            vb.set_theme_colors(th["text"], th["pill"], th["card_hov"], th["border"], th["accent"])
        if hasattr(self, "ascii_layer"):
            self.ascii_layer.set_theme(th)
            self.ascii_layer.setGeometry(self.right.rect())
            self.ascii_layer.lower()

        self.setStyleSheet(
            f"""
            QWidget {{
                font-family: '{self.font_family}', 'Segoe UI';
                color: {th['text']};
            }}
            QFrame#shell {{
                background-color: {th['window']};
                border: {shell_border};
                border-radius: {rad}px;
            }}
            QFrame#sidebar {{
                background-color: {th['sidebar']};
                border-right: 1px solid {th['border']};
                border-top-left-radius: {sb_rad}px;
                border-bottom-left-radius: {sb_rad}px;
            }}
            QWidget#editorArea, QFrame#topbar, QStackedWidget {{
                background: transparent;
            }}
            QLabel#kanjiBadge {{
                background: transparent;
                color: {th['accent']};
                font-size: 17px;
                font-weight: 700;
            }}
            QLabel#brand {{
                font-size: 13px;
                font-weight: 700;
                color: {th['text']};
                background: transparent;
            }}
            QLabel#settingsTitle {{
                font-size: 16px;
                font-weight: 700;
                color: {th['text']};
                background: transparent;
            }}
            QLabel#sectionLabel {{
                font-size: 9px;
                font-weight: 700;
                letter-spacing: 1.4px;
                color: {th['muted']};
                background: transparent;
            }}
            QLabel#cardLabel {{
                font-size: 10px;
                color: {th['text']};
                background: transparent;
            }}
            QLabel#extBadge {{
                background-color: {th['pill']};
                border: 1px solid {th['border']};
                border-radius: 7px;
                padding: 2px 7px;
                font-size: 9px;
                font-weight: 600;
                color: {th['accent']};
            }}
            QLabel#meta {{
                font-size: 10px;
                color: {th['muted']};
                background: transparent;
            }}
            QFrame#dropOverlay {{
                background-color: {th['window']}E6;
                border-radius: {rad}px;
            }}
            QFrame#dropBox {{
                background-color: {th['sidebar']};
                border: 2px dashed {th['accent']};
                border-radius: 16px;
            }}
            QLabel#dropKanji {{
                font-size: 32px;
                font-weight: 700;
                color: {th['accent']};
                background: transparent;
            }}
            QLabel#dropTitle {{
                font-size: 14px;
                font-weight: 600;
                color: {th['text']};
                background: transparent;
            }}
            QFrame#settingsCard {{
                background-color: {th['pill']};
                border: 1px solid {th['border']};
                border-radius: 14px;
            }}
            QPushButton#choiceCard {{
                background-color: {th['pill']};
                border: 1px solid {th['border']};
                border-radius: 11px;
                padding: 8px 14px;
                min-height: 20px;
                font-size: 10px;
                font-weight: 500;
                color: {th['text']};
            }}
            QPushButton#choiceCard:hover {{
                background-color: {th['card_hov']};
            }}
            QPushButton#choiceCard:checked {{
                background-color: {th['accent']};
                border-color: {th['accent']};
                color: #FFFFFF;
                font-weight: 500;
            }}
            QLineEdit#searchBox {{
                background-color: {th['pill']};
                border: 1px solid {th['border']};
                border-radius: 10px;
                padding: 7px 11px;
                font-size: 10px;
                color: {th['text']};
            }}
            QLineEdit#searchBox:focus {{
                border-color: {th['accent']};
            }}
            QListWidget#noteList {{
                background: transparent;
                outline: none;
            }}
            QListWidget#noteList::item {{
                background: transparent;
                color: {th['text']};
                border-radius: 11px;
                padding: 10px 12px;
                font-size: 10px;
            }}
            QListWidget#noteList::item:hover {{
                background-color: {th['card_hov']};
            }}
            QListWidget#noteList::item:selected {{
                background-color: {th['card_act']};
                color: {th['text']};
                font-weight: 600;
            }}
            QLineEdit#noteTitle {{
                background: transparent;
                border: none;
                color: {th['text']};
                padding: 4px 0px;
            }}
            QPlainTextEdit#editor, QTextBrowser#mdPreview {{
                background: transparent;
                color: {th['text']};
                selection-background-color: {th['accent']};
                selection-color: #ffffff;
            }}
            QPushButton#pillBtn {{
                background-color: {th['pill']};
                border: 1px solid {th['border']};
                border-radius: 9px;
                color: {th['text']};
                font-size: 10px;
                padding: 0px 12px;
            }}
            QPushButton#pillBtn:hover {{
                background-color: {th['card_hov']};
            }}
            QPushButton#pillBtn:checked {{
                background-color: {th['accent']};
                border-color: {th['accent']};
                color: #FFFFFF;
            }}
            QPushButton#ghostBtn {{
                background: transparent;
                border: none;
                border-radius: 8px;
                padding: 5px 9px;
                font-size: 10px;
                color: {th['muted']};
            }}
            QPushButton#ghostBtn:hover {{
                background-color: {th['card_hov']};
                color: {th['text']};
            }}
            QSlider::groove:horizontal {{
                height: 5px;
                background: {th['border']};
                border-radius: 2px;
            }}
            QSlider::handle:horizontal {{
                background: {th['accent']};
                width: 14px;
                margin: -5px 0;
                border-radius: 7px;
            }}
            QScrollBar:vertical {{
                background: transparent;
                width: 6px;
                margin: 4px 0;
            }}
            QScrollBar::handle:vertical {{
                background: {th['scroll']};
                border-radius: 3px;
                min-height: 24px;
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
                height: 0px;
                background: transparent;
            }}
            QScrollBar:horizontal {{
                background: transparent;
                height: 6px;
                margin: 0 4px;
            }}
            QScrollBar::handle:horizontal {{
                background: {th['scroll']};
                border-radius: 3px;
                min-width: 24px;
            }}
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal,
            QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {{
                width: 0px;
                background: transparent;
            }}
            """
        )
        self._update_meta()

    def _load_notes(self):
        data = load_json(NOTES_PATH, None)
        if data and data.get("notes"):
            self.notes = data["notes"]
            self.active_id = data.get("active_id") or self.notes[0]["id"]
        else:
            nid = uuid.uuid4().hex[:8]
            self.notes = [{"id": nid, "title": "", "body": "", "file": ""}]
            self.active_id = nid
        self._refresh_list()

    def _autosave_if_dirty(self):
        if self._dirty:
            self._save_notes()

    def _save_notes(self):
        self._dirty = False
        save_json(NOTES_PATH, {"active_id": self.active_id, "notes": self.notes})

    def _save_cfg(self):
        save_json(
            CONFIG_PATH,
            {
                "theme": self.theme_key,
                "font": self.font_family,
                "font_size": self.font_size,
                "opacity": self.opacity_pct,
                "word_wrap": self.word_wrap,
                "ascii_style": self.ascii_style,
                "lang": self.lang,
            },
        )

    def _get_note(self, nid: str) -> dict | None:
        for n in self.notes:
            if n["id"] == nid:
                return n
        return None

    def _refresh_list(self):
        q = self.inp_search.text().strip().lower()
        self.note_list.blockSignals(True)
        self.note_list.clear()
        sel_row = 0
        shown_idx = 0
        ordered = [n for n in self.notes if n.get("pinned")] + [n for n in self.notes if not n.get("pinned")]
        self.notes = ordered

        for n in self.notes:
            title = (n.get("title") or "").strip() or self._tr("untitled")
            body = (n.get("body") or "").strip()
            if q and q not in title.lower() and q not in body.lower():
                continue
            prefix = "◆  " if n.get("pinned") else ""
            preview = " ".join(body.split())[:30]
            display = f"{prefix}{title}\n{preview}" if preview else f"{prefix}{title}"
            item = QListWidgetItem(display)
            item.setData(Qt.ItemDataRole.UserRole, n["id"])
            self.note_list.addItem(item)
            if n["id"] == self.active_id:
                sel_row = shown_idx
            shown_idx += 1

        self.note_list.blockSignals(False)
        if self.note_list.count() > 0:
            self.note_list.setCurrentRow(sel_row)
            self._load_active_into_editor()

    def _on_select_row(self, row: int):
        if row < 0:
            return
        item = self.note_list.item(row)
        if not item:
            return
        self.active_id = item.data(Qt.ItemDataRole.UserRole)
        self._set_settings_open(False)
        self._load_active_into_editor()

    def _load_active_into_editor(self):
        note = self._get_note(self.active_id)
        if not note:
            return
        self._loading_note = True
        self.inp_title.setText(note.get("title", ""))
        self.editor.setPlainText(note.get("body", ""))
        self._loading_note = False
        is_md = self._is_current_md()
        self.btn_md.setVisible(is_md)
        if not is_md and self.editor_stack.currentIndex() == 1:
            self.editor_stack.setCurrentIndex(0)
            self.btn_md.setChecked(False)
        elif is_md and self.editor_stack.currentIndex() == 1:
            self._render_markdown()
        self._update_meta()

    def _on_content_edited(self):
        if self._loading_note:
            return
        self._dirty = True
        self._edit_timer.start()

    def _flush_content_edited(self):
        if self._loading_note:
            return
        note = self._get_note(self.active_id)
        if not note:
            return
        note["title"] = self.inp_title.text()
        note["body"] = self.editor.toPlainText()
        row = self.note_list.currentRow()
        if row >= 0:
            item = self.note_list.item(row)
            if item and item.data(Qt.ItemDataRole.UserRole) == note["id"]:
                t = note["title"].strip() or self._tr("untitled")
                prefix = "◆  " if note.get("pinned") else ""
                prev = " ".join(note["body"].split())[:30]
                item.setText(f"{prefix}{t}\n{prev}" if prev else f"{prefix}{t}")
        self._update_meta()

    def _update_meta(self):
        txt = self.editor.toPlainText()
        words = len(txt.split()) if txt.strip() else 0
        chars = len(txt)
        self.lbl_meta.setText(f"{words} {self._tr('words')} · {chars} {self._tr('chars')}")
        note = self._get_note(self.active_id)
        if note and note.get("file"):
            fpath = note["file"]
            self.lbl_file_info.setText(os.path.basename(fpath))
            ext = os.path.splitext(fpath)[1].lstrip(".").upper()
            if ext:
                self.lbl_ext_badge.setText(f".{ext}")
                self.lbl_ext_badge.setVisible(True)
            else:
                self.lbl_ext_badge.setVisible(False)
        else:
            self.lbl_file_info.setText(f"紙  {self.font_family} · {self.font_size}pt")
            self.lbl_ext_badge.setVisible(False)
        self.btn_md.setVisible(self._is_current_md())

    def create_note(self):
        nid = uuid.uuid4().hex[:8]
        self.notes.insert(0, {"id": nid, "title": "", "body": "", "file": ""})
        self.active_id = nid
        self._set_settings_open(False)
        self._refresh_list()
        self.inp_title.setFocus()
        self._save_notes()

    def delete_current_note(self):
        if len(self.notes) <= 1:
            self.notes[0]["title"] = ""
            self.notes[0]["body"] = ""
            self._load_active_into_editor()
            self._refresh_list()
            return
        self.notes = [n for n in self.notes if n["id"] != self.active_id]
        self.active_id = self.notes[0]["id"]
        self._refresh_list()
        self._save_notes()

    def open_path(self, path: str):
        if not path or not os.path.isfile(path):
            return
        norm = os.path.abspath(path)
        for n in self.notes:
            if n.get("file") and os.path.abspath(n["file"]) == norm:
                try:
                    with open(norm, "r", encoding="utf-8", errors="replace") as f:
                        disk_body = f.read()
                    if disk_body:
                        n["body"] = disk_body
                except Exception:
                    pass
                self.active_id = n["id"]
                self._refresh_list()
                self._save_notes()
                return
        try:
            with open(norm, "r", encoding="utf-8", errors="replace") as f:
                body = f.read()
            nid = uuid.uuid4().hex[:8]
            self.notes.insert(0, {"id": nid, "title": os.path.splitext(os.path.basename(norm))[0], "body": body, "file": norm})
            self.active_id = nid
            self._refresh_list()
            self._save_notes()
        except Exception:
            pass

    def import_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self,
            self._tr("open_dlg"),
            "",
            self._tr("open_filter"),
        )
        if path:
            self.open_path(path)

    def save_note_as(self):
        note = self._get_note(self.active_id)
        if not note:
            return
        default_name = (note.get("title") or "note").strip() or "note"
        if not default_name.lower().endswith((".txt", ".md")):
            default_name += ".txt"
        path, _ = QFileDialog.getSaveFileName(
            self,
            self._tr("save_dlg"),
            note.get("file") or default_name,
            self._tr("save_filter"),
        )
        if not path:
            return
        note["file"] = path
        note["title"] = os.path.splitext(os.path.basename(path))[0]
        self.export_note()
        self._refresh_list()

    def export_pdf(self):
        from PyQt6.QtPrintSupport import QPrinter
        note = self._get_note(self.active_id)
        if not note:
            return
        default_name = ((note.get("title") or "kami-note").strip() or "kami-note") + ".pdf"
        path, _ = QFileDialog.getSaveFileName(self, self._tr("export_pdf"), default_name, "PDF (*.pdf)")
        if not path:
            return
        printer = QPrinter(QPrinter.PrinterMode.HighResolution)
        printer.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
        printer.setOutputFileName(path)
        doc = QTextDocument()
        title_html = f"<h1 style='margin-bottom:12px;'>{html.escape(note.get('title') or '')}</h1>" if note.get("title") else ""
        if self._is_current_md():
            self._render_markdown()
            doc.setHtml(self.md_preview.toHtml())
        else:
            body_html = html.escape(note.get("body") or "").replace("\n", "<br>")
            doc.setHtml(f"<div style='font-family:\"{self.font_family}\",sans-serif; font-size:{self.font_size}pt;'>{title_html}{body_html}</div>")
        doc.print(printer)

    def export_png(self):
        note = self._get_note(self.active_id)
        if not note:
            return
        default_name = ((note.get("title") or "kami-note").strip() or "kami-note") + ".png"
        path, _ = QFileDialog.getSaveFileName(self, self._tr("export_png"), default_name, "PNG (*.png)")
        if not path:
            return
        th = THEMES[self.theme_key]
        card_w = 820
        pad = 44
        doc = QTextDocument()
        doc.setTextWidth(card_w - pad * 2)
        if self._is_current_md():
            self._render_markdown()
            doc.setHtml(self.md_preview.toHtml())
        else:
            title_h = f"<h2 style='color:{th['text']}; margin:0 0 12px 0;'>{html.escape(note.get('title') or '')}</h2>" if note.get("title") else ""
            body_h = html.escape(note.get("body") or "").replace("\n", "<br>")
            doc.setHtml(
                f"<div style='font-family:\"{self.font_family}\",sans-serif; font-size:{self.font_size}pt; color:{th['text']}; line-height:1.55;'>{title_h}{body_h}</div>"
            )
        doc_h = int(doc.size().height())
        card_h = max(240, min(2200, doc_h + pad * 2 + 34))
        outer = 36
        W, H = (card_w + outer * 2) * 2, (card_h + outer * 2) * 2
        img = QImage(W, H, QImage.Format.Format_ARGB32_Premultiplied)
        img.setDevicePixelRatio(2.0)
        img.fill(QColor(th["sidebar"]))

        p = QPainter(img)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        card_r = QRectF(outer, outer, card_w, card_h)
        p.setPen(QPen(QColor(th["border"]), 1.5))
        p.setBrush(QColor(th["window"]))
        p.drawRoundedRect(card_r, 22, 22)

        p.save()
        p.translate(outer + pad, outer + pad)
        doc.drawContents(p)
        p.restore()

        p.setFont(QFont(self.font_family, 8))
        p.setPen(QColor(th["muted"]))
        p.drawText(QRectF(outer + pad, outer + card_h - 30, card_w - pad * 2, 20), Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter, "紙  KAMI")
        p.end()
        img.save(path, "PNG")

    def export_note(self):
        note = self._get_note(self.active_id)
        if not note:
            return
        path = note.get("file")
        if not path:
            self.save_note_as()
            return
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(note.get("body", ""))
            self._update_meta()
            self._save_notes()
        except Exception:
            pass

    def closeEvent(self, event):
        if self._dirty:
            self._flush_content_edited()
        self._save_cfg()
        self._save_notes()
        event.accept()


def main():
    os.environ.setdefault("QT_QPA_PLATFORM", "windows:fontengine=freetype")
    try:
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("MrNeoner.KAMI.Notepad.1")
    except Exception:
        pass
    app = QApplication(sys.argv)
    icon_path = os.path.join(APP_DIR, "icon.png")
    if os.path.exists(icon_path):
        app.setWindowIcon(QIcon(icon_path))
    fonts = discover_fonts()
    win = ModernNotepad(fonts)
    if len(sys.argv) > 1 and os.path.isfile(sys.argv[1]):
        win.open_path(sys.argv[1])
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
