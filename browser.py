import asyncio
import time
from playwright.async_api import async_playwright
from urllib.parse import urlparse
import os

class BrowserScanner:
    def __init__(self, screenshot_dir="screenshots"):
        self.screenshot_dir = screenshot_dir
        if not os.path.exists(self.screenshot_dir):
            os.makedirs(self.screenshot_dir)

    async def scan_url(self, url):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(
                viewport={'width': 1280, 'height': 720},
                user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
                ignore_https_errors=True
            )
            page = await context.new_page()
            
            result = {
                "url": url,
                "title": "",
                "status": 0,
                "response_time": 0,
                "html_size": 0,
                "screenshot_path": "",
                "html_content": "",
                "error": None
            }

            try:
                start_time = time.time()
                response = await page.goto(url, wait_until="networkidle", timeout=30000)
                end_time = time.time()
                
                result["response_time"] = round((end_time - start_time) * 1000, 2) # ms
                
                if response:
                    result["status"] = response.status
                
                result["title"] = await page.title()
                content = await page.content()
                result["html_content"] = content
                result["html_size"] = len(content)

                # Generate filename from hostname
                parsed_url = urlparse(url)
                hostname = parsed_url.netloc.replace(":", "_")
                timestamp = int(time.time())
                filename = f"{hostname}_{timestamp}.png"
                filepath = os.path.join(self.screenshot_dir, filename)
                
                await page.screenshot(path=filepath, full_page=True)
                result["screenshot_path"] = filepath

            except Exception as e:
                print(f"Error scanning {url}: {e}")
                result["error"] = str(e)
            finally:
                await browser.close()
            
            return result
