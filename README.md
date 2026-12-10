# Task2_AI_Web: Search Engine

**Submitted by:** Marieke-Kristin Schmiesing, Cornelia Meiss

**Seminar:** Artificial Intelligence and the web, Universität Osnabrück, WiSe2026/27

Constructs a simple search engine with four components:
- crawler
- index
- query parser and search algorithm
- user frontend

## Quickstart
Create and activate a new Python environment. Then run: 
```bash
# conda (or any pip)
pip install -r requirements.txt

# uv
uv pip install -r requirements.txt
```
After installing the requirements, first start the crawler:
```bash
python build_index.py
```

To change the page being crawled, modify `ROOT_URL` at the top of that file (for a shorter runtime, also enter the corresponding `SERVER_ADDRESS`). 

If you change the page being crawled after having run the crawler, please make sure to delete the existing `indexdir`.

Then start the engine:
```bash
flask --app search_engine run
```
Finally, open the address indicated in the terminal and enter a search term!



## Crawler
Given a start URL, this crawler crawls all reachable HTML pages on a single server without following links on the pages. 

## Index
Using the crawled URLs, we create an index dictionary, where each URL is mapped to the page title and its full content. 
To build or update the index, start the crawler; please run:
```bash
python build_index.py
```

## Search
You are then asked for a search term. You get a list of links, with the website's title and a teaser of the context in which the search term occured on the page. For you to receive more relevant results, we use BMF25F scoring. Within BMF25 scoring, we give higher relevance to a search term occurring in the title of the page than if it occurs in the teaser, a search term occuring in the teaser is in turn ranked higher than if it occurs in the content.

## App
The search engine is built using Flask and it consists of two pages: A starting page, containing the search bar and a results page, where titles, URLs, and teaser texts are displayed after a search.
To start the app, please run:
```bash
flask --app search_engine run
```
and open the address indicated in the terminal.

## Structure
```
Task2_AI_Web/
├── requirements.txt        
│   
├── crawler.py                 # Contains crawler
├── index.py                   # Uses whoosh to update the index given a url
├── search.py                  # Contains query parser and search algorithm
│
├── build_index.py             # Main entry point to start crawler
├── search_engine.py           # Main entry point containing search engine
│
├── indexdir/                  # Directory for index files created by whoosh 
├── static/                    # Directory containing style sheet for engine
├── templates/                 # Directory for search engine's HTML templates
```