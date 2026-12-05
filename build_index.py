from crawler import crawl

# ROOT_URL = "https://info.cern.ch/hypertext/WWW"
# SERVER_ADDRESS = "info.cern.ch/hypertext/WWW"
ROOT_URL = "https://mic-lab.de/"
SERVER_ADDRESS = "mic-lab.de"
INDEX_DIR = "indexdir"

if __name__ == "__main__":
    crawl(ROOT_URL, SERVER_ADDRESS, INDEX_DIR) # Build or Update index
