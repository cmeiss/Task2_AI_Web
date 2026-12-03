from crawler import crawl
from search import whoosh_search

# ROOT_URL = "https://info.cern.ch/hypertext/WWW"
# SERVER_ADDRESS = "info.cern.ch/hypertext/WWW"
ROOT_URL = "https://mic-lab.de/"
SERVER_ADDRESS = "mic-lab.de"
INDEX_DIR = "indexdir"

if __name__ == "__main__":
    crawl(ROOT_URL, SERVER_ADDRESS, INDEX_DIR) # Update index

    query = input("Enter your search: ")        # Get search keywords from user
    urls, titles, teasers = whoosh_search(query, INDEX_DIR) # perform search

    # Display results
    print("Found", len(urls), "pages containing the keyword(s).")
    for url, title, teaser in zip(urls, titles, teasers):
        print(f"{title} - {url}:")
        # print(teaser)


