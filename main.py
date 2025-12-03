import argparse
import asyncio
import sys
import os

# Add current directory to path so imports work
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from browser import BrowserScanner
from classifier import PageClassifier
from utils import generate_html_report

def load_urls(args):
    urls = []
    if args.url:
        urls.append(args.url)
    
    if args.file:
        if not os.path.exists(args.file):
            print(f"Error: File {args.file} not found.")
            sys.exit(1)
        with open(args.file, 'r') as f:
            for line in f:
                line = line.strip()
                if line:
                    urls.append(line)
    
    # Ensure URLs have schema
    cleaned_urls = []
    for url in urls:
        if not url.startswith('http://') and not url.startswith('https://'):
            cleaned_urls.append('http://' + url)
            cleaned_urls.append('https://' + url)
        else:
            cleaned_urls.append(url)
            
    return list(set(cleaned_urls)) # Remove duplicates

async def process_urls(urls):
    scanner = BrowserScanner()
    classifier = PageClassifier()
    results = []

    print(f"[*] Starting scan of {len(urls)} URLs...")

    for i, url in enumerate(urls):
        print(f"[{i+1}/{len(urls)}] Scanning: {url}")
        data = await scanner.scan_url(url)
        
        # Classify
        classification = classifier.classify(
            data.get("html_content", ""),
            data.get("url", ""),
            data.get("title", ""),
            data.get("status", 0)
        )
        data["classification"] = classification
        
        print(f"    -> Status: {data['status']}, Title: {data['title'][:30]}..., Type: {classification}")
        results.append(data)

    return results

def main():
    parser = argparse.ArgumentParser(description="Screenshot Recon Tool")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-u", "--url", help="Single URL to scan")
    group.add_argument("-f", "--file", help="File containing list of URLs")
    
    args = parser.parse_args()
    
    urls = load_urls(args)
    if not urls:
        print("No URLs provided.")
        return

    try:
        results = asyncio.run(process_urls(urls))
        report_path = generate_html_report(results)
        print(f"\n[+] Scan complete! Report generated at: {report_path}")
    except KeyboardInterrupt:
        print("\n[-] Scan interrupted by user.")
    except Exception as e:
        print(f"\n[-] An error occurred: {e}")

if __name__ == "__main__":
    main()
