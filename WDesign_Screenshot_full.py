#!/usr/bin/env python3
import asyncio, os, re
from urllib.parse import urlparse
from playwright.async_api import async_playwright
from tqdm import tqdm

def safe(name):
    return re.sub(r'[\\/:*?"<>|]+', '-', name).strip()[:100] or "untitled"

async def build_nav_map(page, start):
    await page.goto(start, wait_until="domcontentloaded")
    await page.wait_for_selector("nav", timeout=15000)
    for _ in range(15):
        btns = await page.locator('nav button[aria-expanded="false"]').all()
        if not btns: break
        for b in btns:
            try: await b.click(timeout=250)
            except: pass
    items = await page.eval_on_selector_all(
        "nav a[href]",
        "els => els.map(e => ({href: e.href.split('#')[0].split('?')[0], text: e.innerText.trim()}))"
    )
    nav = {}
    for it in items:
        if it['href'].startswith(start):
            url = it['href'].rstrip('/') + '/'
            nav[url] = it['text']
    return nav

async def get_links(page, url, start):
    await page.goto(url, wait_until="domcontentloaded", timeout=30000)
    await page.wait_for_timeout(400)
    hrefs = await page.eval_on_selector_all("a[href]", "els=>els.map(e=>e.href)")
    return {h.split('#')[0].split('?')[0].rstrip('/')+'/' for h in hrefs if h.startswith(start)}

async def shoot(browser, url, title, out):
    page = await browser.new_page(viewport={"width":1440,"height":900})
    try:
        await page.goto(url, wait_until="networkidle", timeout=45000)
        for _ in range(8):
            await page.evaluate("window.scrollBy(0,1800)")
            await page.wait_for_timeout(100)
        await page.evaluate("""() => {
            document.querySelectorAll('details').forEach(d=>d.open=true);
            ['main','[role=main]','#__next','body','html'].forEach(s=>{
                const el=document.querySelector(s);
                if(el){el.style.height='auto';el.style.maxHeight='none';el.style.overflow='visible';}
            });
            window.scrollTo(0,0);
        }""")
        fname = safe(title) + ".png"
        path = os.path.join(out, fname)
        i = 2
        while os.path.exists(path):
            path = os.path.join(out, f"{safe(title)} {i}.png"); i+=1
        await page.screenshot(path=path, full_page=True)
        return True
    except:
        return False
    finally:
        await page.close()

async def main(start, out):
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        print("→ Building nav map...")
        nav = await build_nav_map(page, start)
        print(f" ✓ {len(nav)} titles")

        to_visit, seen, urls = [start], set(), []
        with tqdm(desc="Discovering", unit="pg", ncols=80) as disc:
            while to_visit and len(seen) < 500:
                url = to_visit.pop(0)
                if url in seen: continue
                seen.add(url); urls.append(url)
                disc.update(1)
                disc.set_postfix_str(urlparse(url).path[:25], refresh=True)
                try:
                    for l in await get_links(page, url, start):
                        if l not in seen: to_visit.append(l)
                except: pass
        await page.close()

        print(f"→ Capturing {len(urls)} pages →./{out}/")
        overall = tqdm(total=len(urls), desc="Overall", unit="img", position=0, ncols=80)
        for url in urls:
            title = nav.get(url) or urlparse(url).path.strip('/').replace('-',' ').title() or "Home"
            overall.set_description(f"Now: {title[:35]}")
            overall.update(1)
            await shoot(browser, url, title, out)
        overall.close()
        await browser.close()
    print(f"\n✓ Done! Images in ./{out}/")

if __name__ == "__main__":
    # --- generic prompts, exactly like your screenshot ---
    site = input("Site to crawl [https://website.link/]: ").strip()
    if not site:
        site = "https://atlassian.design/"
    if not site.startswith("http"):
        site = "https://" + site
    if not site.endswith("/"):
        site += "/"

    # auto-suggest folder from the URL you typed
    from urllib.parse import urlparse
    parsed = urlparse(site)
    default_folder = parsed.netloc.replace('.', '_')
    if parsed.path.strip('/'):
        default_folder += "_" + parsed.path.strip('/').replace('/', '_')

    folder = input(f"Output folder [folder_name]: ").strip() or default_folder

    asyncio.run(main(site, folder))
