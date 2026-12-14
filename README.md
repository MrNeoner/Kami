<div align="center">

<img src="icon.png" width="76" alt="Kami">

# 紙 Kami

Минималистичный блокнот и Markdown-редактор для Windows.  
[Скачать v1.0.0](https://github.com/MrNeoner/Kami/releases/latest/download/Kami_Setup.exe) · [Все релизы](https://github.com/MrNeoner/Kami/releases) · [English version](#english)

<br>

<img src="docs/preview.png" width="840" alt="Kami Markdown Preview">

</div>

---

## Скачать

Готовый установщик Windows (`Kami_Setup.exe`, ~17 МБ, не требует Python):

- [Скачать Kami v1.0.0 для Windows](https://github.com/MrNeoner/Kami/releases/latest/download/Kami_Setup.exe)
- [Все релизы](https://github.com/MrNeoner/Kami/releases)

Установщик добавляет **Kami** в поиск Windows (`Win -> Kami`) и по желанию привязывает `.md` и `.txt` файлы.

## Возможности

- **Безрамочный интерфейс** — чистый лист, кастомные векторные иконки, сворачиваемый сайдбар заметок с закреплением и дзен-режим (`F11`).
- **Шесть тем оформления** — Сакура, Керамика, Тёплый крем, Матча, Эспрессо и Сумерки.
- **Типографика** — встроенные шрифты Unbounded, Onest, Manrope, Inter, Montserrat и JetBrains Mono со сглаживанием FreeType (без цветной бахромы ClearType), регулировка кегля и прозрачности окна.
- **Предпросмотр Markdown** — встроенный рендер `.md` файлов (`Ctrl + P`) с подсветкой синтаксиса блоков кода, таблицами и цитатами.
- **Живой ASCII-фон** — четыре ненавязчивых фоновых стиля (Токио Сакура, Неон-дождь, Космос, Волны Дзен), подстраивающихся под цвета темы и уходящих на паузу в фоне.
- **Работа с файлами** — мгновенное автосохранение, поиск и замена (`Ctrl + F` / `Ctrl + H`), Drag & Drop, экспорт в PDF и PNG, поддержка `.txt`, `.md`, `.py`, `.js`, `.json` и других текстовых форматов.
- **Два языка интерфейса** — мгновенное переключение между русским и английским.

## Скриншоты

<div align="center">
<table>
  <tr>
    <td align="center"><img src="docs/editor.png" width="420" alt="Kami Editor"><br><sub>Чистый редактор</sub></td>
    <td align="center"><img src="docs/settings.png" width="420" alt="Kami Settings"><br><sub>Настройки тем, шрифтов и ASCII-фона</sub></td>
  </tr>
  <tr>
    <td colspan="2" align="center"><img src="docs/zen.png" width="680" alt="Kami Zen Mode"><br><sub>Дзен-режим (F11)</sub></td>
  </tr>
</table>
</div>

## Горячие клавиши

| Сочетание | Действие |
| --- | --- |
| `Ctrl + N` | Новая заметка |
| `Ctrl + O` | Открыть файл |
| `Ctrl + S` | Сохранить |
| `Ctrl + Shift + S` | Сохранить как |
| `Ctrl + P` | Превью Markdown (для `.md`) |
| `Ctrl + F` / `Ctrl + H` | Поиск / Поиск и замена |
| `Ctrl + B` | Показать или скрыть сайдбар |
| `F11` | Дзен-режим |
| `Ctrl + ,` | Открыть настройки |
| `Ctrl + Scroll` | Изменить размер шрифта |

## Запуск из исходников

```bash
pip install -r requirements.txt
python notepad.py
```

---

<a id="english"></a>

<div align="center">

# 紙 Kami

A minimal, distraction-free notes and Markdown editor for Windows.  
[Download v1.0.0](https://github.com/MrNeoner/Kami/releases/latest/download/Kami_Setup.exe) · [All Releases](https://github.com/MrNeoner/Kami/releases)

</div>

## Download

Standalone Windows installer (`Kami_Setup.exe`, ~17 MB, no Python required):

- [Download Kami v1.0.0 for Windows](https://github.com/MrNeoner/Kami/releases/latest/download/Kami_Setup.exe)
- [All Releases](https://github.com/MrNeoner/Kami/releases)

The installer registers **Kami** in Windows Search (`Win -> Kami`) and optionally associates `.md` and `.txt` files.

## Features

- **Frameless interface** — clean canvas, custom vector icons, collapsible notes sidebar with pinning, and distraction-free Focus mode (`F11`).
- **Six curated themes** — Sakura, Ceramic, Warm Cream, Matcha, Espresso, and Nord Dusk.
- **Typography** — bundled Unbounded, Onest, Manrope, Inter, Montserrat, and JetBrains Mono with crisp FreeType rendering, live font size, and window opacity controls.
- **Markdown preview** — instant `.md` rendering (`Ctrl + P`) with styled syntax-highlighted code blocks, tables, and blockquotes.
- **Ambient ASCII backdrops** — four subtle animated styles (Tokyo Sakura, Neon Rain, Starfield, Zen Waves) synced to the active theme palette and paused automatically in the background.
- **Notes & files** — instant autosave, Find & Replace (`Ctrl + F` / `Ctrl + H`), drag-and-drop opening, PDF and PNG export, and support for `.txt`, `.md`, `.py`, `.js`, `.json`, and other plain-text files.
- **Bilingual UI** — instant switching between Russian and English.

## Shortcuts

| Shortcut | Action |
| --- | --- |
| `Ctrl + N` | New note |
| `Ctrl + O` | Open file |
| `Ctrl + S` | Save |
| `Ctrl + Shift + S` | Save as |
| `Ctrl + P` | Markdown preview (for `.md`) |
| `Ctrl + F` / `Ctrl + H` | Find / Find & Replace |
| `Ctrl + B` | Toggle sidebar |
| `F11` | Focus mode |
| `Ctrl + ,` | Open settings |
| `Ctrl + Scroll` | Adjust font size |

## Run from Source

```bash
pip install -r requirements.txt
python notepad.py
```

## License

MIT — see [LICENSE](LICENSE).
