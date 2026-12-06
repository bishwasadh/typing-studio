"""Smoke test for Typing Studio: types into every view and fails on page errors.
Usage: python3 tools/smoke_test.py   (needs: pip install playwright && playwright install chromium)
"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright

URL = pathlib.Path(__file__).resolve().parent.parent.joinpath("index.html").as_uri()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1200, "height": 1300})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(600)
        await pg.keyboard.type("f"); await pg.keyboard.type("j")          # finish warm-up
        t = await pg.evaluate("document.querySelector('#tx').textContent")
        for ch in t: await pg.keyboard.type(ch, delay=20)                  # one practice line
        assert await pg.inner_text("#kT") == "1", "practice line did not finish"
        for c in ["words", "numbers", "symbols", "code", "pairs"]:
            await pg.click(f"#courses [data-c={c}]")
            t = await pg.evaluate("document.querySelector('#tx').textContent")
            assert t.strip(), f"course {c} produced no text"
        await pg.goto(URL + "#test"); await pg.wait_for_timeout(300)
        await pg.click('#tests [data-d="15"]'); await pg.mouse.click(3, 300)
        t = await pg.evaluate("document.querySelector('#tx').textContent")
        for ch in t[:40]: await pg.keyboard.type(ch, delay=30)
        await pg.wait_for_timeout(15000)
        assert not await pg.evaluate("document.querySelector('#res').hidden"), "test results did not show"
        await pg.goto(URL + "#games"); await pg.wait_for_timeout(300)
        await pg.click("#gStart"); await pg.wait_for_timeout(2500)
        for v in ["stats", "awards"]:
            await pg.goto(URL + "#" + v); await pg.wait_for_timeout(300)
        await pg.set_viewport_size({"width": 380, "height": 800})
        w = await pg.evaluate("document.documentElement.scrollWidth")
        assert w <= 380, f"page overflows phone width: {w}px"
        await b.close()
        if errs:
            print("PAGE ERRORS:", errs); sys.exit(1)
        print("OK")

asyncio.run(main())
