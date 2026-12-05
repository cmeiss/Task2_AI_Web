from typing import List
from whoosh import index
from whoosh.qparser import QueryParser
from whoosh import highlight

def whoosh_search(query_keywords: List[str], index_dir: str = "indexdir"):
    ix = index.open_dir(index_dir)

    with ix.searcher() as searcher:
        # Use QueryParser to get results from searcher
        query = QueryParser("content", ix.schema).parse(query_keywords)
        results = searcher.search(query)
        # Split results into urls, titles and extract teasers while reader is open
        urls = [result['url'] for result in results]
        titles = [result['title'] for result in results]
        teasers = [result.highlights('content') for result in results]
        return urls, titles, teasers