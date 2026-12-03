from flask import Flask, request, render_template
from search import whoosh_search

app = Flask(__name__)

@app.route("/")
def start():
    return render_template('start.html')


@app.route("/search")
def results():
    q = request.args['q']
    urls, titles, teasers = whoosh_search(q, "indexdir")  # Call the search function to get actual results
    # TODO: figure out how to display teaser text properly
    # currently: HTML format
    # ideally: use match_term tag to display bold?
    # Display titles, urls, and teaser text
    return render_template('deep_search.html', q=q, results=zip(titles,urls,teasers))



if __name__ == "__main__":
    app.run(debug=True)