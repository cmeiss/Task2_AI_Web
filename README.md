# Task2_AI_Web: Search Engine

Constructs a simple search engine with four components:
- crawler
- index
- query parser and search algorithm
- user frontend

## Quickstart
Create and activate a new Python environment then run 
```bash
# conda (or any pip)
pip install -r requirements.txt

# uv
uv pip install -r requirements.txt
```
After installing the requirements, first start the crawler by running
```bash
python build_index.py
```

To change the page being crawled, modify `ROOT_URL` at the top of that file (for a shorter runtime, also enter the corresponding `SERVER_ADDRESS`). If you change the page being crawled after having run the crawler, make sure to delete the existing `indexdir`.

Then start the enigne by running
```bash
flask --app search_engine run
```
Finally, open the address indicated in the terminal and enter a search term!

## Crawler
Given a start URL, this crawler crawls all reachable HTML pages on a single server without following links on the pages. 

## Index
Using the crawled URLs, we create an index dictionary, where each URL is mapped to the page title and its full content. 
Start the crawler to build or update the index by running
```bash
python build_index.py
```

## Search
The user is then asked for a search term. They get a list of links, with the website's title and a teaser of the context in which the search term occured on the page. For the user to receive more relevant results, we use BMF25F scoring -- if a search term occurs in the title of the page, it is ranked higher in the results, than if it occurs in the teaser, which is again ranked higher than if it occurs in the content.

## App
The search engine is built using flask and it consists of two pages: A starting page, containing the search bar and a results page, where titles, urls, and teaser texts are displayed after a search.
To start the app, please run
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
├── app.py                     # Main entry point containing search engine
│
├── indexdir/                  # Directory for index files created by whoosh 
├── static/                    # Directory containing style sheet for engine
├── templates/                 # Directory for search engine's HTML templates
```