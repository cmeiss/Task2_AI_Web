import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin

from index import update_index

def crawl(root: str, server: str = None, index_dir: str = "indexdir"):
    print("Crawling...")
    agenda = [root] # Pages that need to be crawled
    visited = set() # Pages that have already been crawled
    if not server:
        server = root.split("/")[2]     # The server that is being crawled 

    while agenda:
        url = agenda.pop()
        if url in visited:              #check if URL has already been visited, if yes, skip to next URL in agenda
            continue

        visited.add(url)                #add the URL to the visited set

        # Get the page
        r = requests.get(
            url,
            headers={"User-Agent": "AIWebPageCheck/1.0"},
            timeout=15,
        )
        # Check the status code and skip if not 200 OK or not HTML
        if r.status_code !=200 or "text/html" not in r.headers.get("Content-Type", ""):
            continue

        soup = BeautifulSoup(r.content, "html.parser")
        for link in soup.select("a[href]"):
            # Get the absolute URL of the link, and remove any fragment (the part after #) and last "/"
            target, _ = urldefrag(urljoin(r.url, link["href"]))
            target = target.rstrip("/")
            if (target.startswith(f"https://{server}/")):       # Check that link is on the same server
                # Add links yet to be visited and not already in agenda to agenda to make sure they get crawled later
                if target not in visited and target not in agenda:  
                    agenda.append(target)          
        update_index(soup, url, index_dir)
        
    print("Crawling finished. Visited", len(visited), "pages.")

