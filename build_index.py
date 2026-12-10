from crawler import crawl

#The Cern page seems to have issues with their certificates making them inaccessible. Therefore, we have chosen a different website.
#ROOT_URL = "https://info.cern.ch/hypertext/WWW"       
#SERVER_ADDRESS = "info.cern.ch/hypertext/WWW"

#defining the root url and server address of the website to be crawled and indexed.
ROOT_URL = "https://mic-lab.de/"
SERVER_ADDRESS =  "mic-lab.de"
INDEX_DIR = "indexdir"              #name of the directory for the index

if __name__ == "__main__":
    crawl(ROOT_URL, SERVER_ADDRESS, INDEX_DIR) # Build or Update index
