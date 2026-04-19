# WDesign Screenshot Full

> **One command. Every page. Perfectly named.**

A Python + Playwright tool that crawls design systems, documentation sites, or any website — and saves each page as a full-length PNG using the actual navigation title (not the URL slug).

No more `components-button-48392.png`. You get `Button.png`, `Color.png`, `Design tokens.png`.

![Python](https://img.shields.io/badge/python-3.9%2B-blue) ![Playwright](https://img.shields.io/badge/playwright-latest-45ba4b) ![tqdm](https://img.shields.io/badge/progress-tqdm-orange) ![License](https://img.shields.io/badge/license-MIT-lightgrey)

---

## ✨ Features

- **Auto left-nav naming** — reads the site's navigation and names files accordingly
- **True full-page capture** — auto-scrolls, expands `<details>`, unlocks fixed-height containers
- **Live progress bars** — see discovering and capturing in real time, with current page title
- **Interactive prompts** — no hardcoding:
  ```
  Site to crawl [https://website.link/]:
  Output folder [folder_name]:
  ```
- **Sub-path support** — crawl `https://atlassian.design/components` to get only components
- **Zero dependencies** beyond Playwright and tqdm

## 🚀 Quick Start

### 1. Prerequisites
```bash
python3 --version  # 3.9+
```

### 2. Install
```bash
pip3 install playwright tqdm
playwright install chromium
```

### 3. Download
```bash
curl -O https://raw.githubusercontent.com/YOUR_USERNAME/wdesign-screenshot/main/WDesign_Screenshot_full.py
# or clone the repo
```

### 4. Run
```bash
python3 WDesign_Screenshot_full.py
```

You'll see:
```
Site to crawl [https://website.link/]: https://atlassian.design/
Output folder [folder_name]: 
→ Building nav map...
 ✓ 112 titles
Discovering: 100%|██████████| 112/112 [00:12<00:00, 9.1pg/s]
Overall:  45%|████▌     | 51/112 [02:10<02:40, 2.6s/img]
Now: Button
```

## 📖 Usage Examples

**Full Atlassian Design System**
```
Site: https://atlassian.design/
Folder: atlassian_design
```

**Components only**
```
Site: https://atlassian.design/components
Folder: atlassian_components
```

**IBM Carbon**
```
Site: https://carbondesignsystem.com
Folder: carbon
```

**Primer**
```
Site: https://primer.style
Folder: primer
```

## 📁 Output

```
atlassian_design/
├── Home.png
├── Foundations.png
├── Color.png
├── Button.png
├── Icon.png
├── Design tokens.png
└── ...
```

Each PNG is a complete, full-height screenshot ready for Figma, decks, or archives.

## 🛠️ How it works

1. **Build nav map** — opens the site, expands all menu items, extracts `href → title`
2. **Discover pages** — BFS crawl limited to same domain/path
3. **Capture** — for each URL, loads with `networkidle`, scrolls to trigger lazy-load, expands content, screenshots full page

## 💡 Pro Tips

- Run headless (default). For debugging, change `headless=True` to `False` in the script
- Limit crawl: edit `len(seen) < 500` to a lower number for testing
- Need PDF? Run: `img2pdf *.png -o design-system.pdf` (install via `pip install img2pdf`)
- Works great on Docusaurus, Nextra, Storybook docs, and most design systems

## 🐛 Troubleshooting

**`playwright not found`** → Run `playwright install chromium` again
**Blank screenshots** → Site uses heavy JS; increase timeout in `shoot()` from 45000 to 90000
**Missing nav titles** → Some sites don't use `<nav>` — the script falls back to URL-based names

## 📜 Script

Full source is in [`WDesign_Screenshot_full.py`](./WDesign_Screenshot_full.py)

## 📄 License

MIT — free for personal and commercial use. No attribution required, but appreciated.

---

Built for designers and developers who need clean references, fast.
