from flask import Flask, request, render_template
from search import whoosh_search

app = Flask(__name__)

@app.route("/")
def start():
    return render_template('start.html')


@app.route("/search")
def results():
    q = request.args['q']
    # Call the search function to get actual results
    urls, titles, teasers = whoosh_search(q, "indexdir")  
    # Display titles, urls, and teaser text
    return render_template('deep_search.html', q=q, results=zip(titles,urls,teasers))



if __name__ == "__main__":
    app.run(debug=True)