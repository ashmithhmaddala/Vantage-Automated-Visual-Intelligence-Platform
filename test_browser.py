import asyncio
from playwright.async_api import async_playwright
import sys

if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

async def main():
    async with async_playwright() as p:
        print("Launching browser...")
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        print("Navigating to https://example.com...")
        await page.goto("https://example.com")
        print("Title:", await page.title())
        await browser.close()
        print("Done.")

if __name__ == "__main__":
    asyncio.run(main())
