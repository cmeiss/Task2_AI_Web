from typing import List
from whoosh import index
from whoosh.qparser import MultifieldParser
from whoosh import scoring

def whoosh_search(query_keywords: List[str], index_dir: str = "indexdir"):
    ix = index.open_dir(index_dir)

    with ix.searcher(weighting=scoring.BM25F()) as searcher:            # Use BM25F scoring to improve relevance of ranking

        query = MultifieldParser(                                           # Set up the multifield parser to search in title, content and teaser
            ["title", "content", "teaser"], 
            schema=ix.schema,
            fieldboosts={"title": 2.0, "content": 1.0, "teaser": 1.5})      # Set fieldboosts to give more weight to title and teaser fields
        
        query = query.parse(query_keywords)                                 # Parse the query keywords
        
        results = searcher.search(query)                                    # Get weighted search results from searcher
        
        # Split results into urls, titles and extract teasers while reader is open
        urls = [result['url'] for result in results]
        titles = [result['title'] for result in results]
        teasers = [result.highlights('content') for result in results]
        return urls, titles, teasers