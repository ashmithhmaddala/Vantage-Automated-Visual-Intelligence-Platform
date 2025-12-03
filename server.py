import sys
import asyncio

# Fix for Windows asyncio loop policy - MUST BE AT THE VERY TOP
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import uvicorn
import os
from typing import List

# Import our existing modules
from browser import BrowserScanner
from classifier import PageClassifier

app = FastAPI(title="Vantage")

# Mount static directories
# 'screenshots' for the captured images
# 'static' for any other assets (css/js if we separate them)
if not os.path.exists("screenshots"):
    os.makedirs("screenshots")

app.mount("/screenshots", StaticFiles(directory="screenshots"), name="screenshots")
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# Initialize our tools
scanner = BrowserScanner()
classifier = PageClassifier()

class UrlRequest(BaseModel):
    url: str

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/scan")
async def scan_endpoint(request: UrlRequest):
    url = request.url
    if not url.startswith("http"):
        url = "http://" + url
        
    # Run the scan
    # Note: BrowserScanner.scan_url is async
    data = await scanner.scan_url(url)
    
    # Classify
    classification = classifier.classify(
        data.get("html_content", ""),
        data.get("url", ""),
        data.get("title", ""),
        data.get("status", 0)
    )
    data["classification"] = classification
    
    # Remove raw HTML content to keep response light
    if "html_content" in data:
        del data["html_content"]
        
    return JSONResponse(content=data)

if __name__ == "__main__":
    # Run without reload to ensure the event loop policy is respected on Windows
    uvicorn.run(app, host="127.0.0.1", port=8000)
