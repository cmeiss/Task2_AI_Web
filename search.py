from typing import List
from whoosh import index
from whoosh.qparser import QueryParser
from whoosh import highlight

def whoosh_search(query_keywords: List[str], index_dir: str = "indexdir"):
    ix = index.open_dir(index_dir)

    with ix.searcher() as searcher:
        query = QueryParser("content", ix.schema).parse(query_keywords)
        results = searcher.search(query)
        urls = [result['url'] for result in results]
        print(urls)
        print("Found", len(urls), "pages containing the keyword(s).")
        titles = [result['title'] for result in results]
        # TODO: might be able to use sth like this to make it print bold instead?
        # maybe just look into HTML formatting, though
        #results.formatter = highlight.HtmlFormatter(tagname="mark")
        teasers = [result.highlights('content') for result in results]
        return urls, titles, teasers



    