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
    print(zip(titles, urls, teasers))  # Debugging: print the zipped results to console
    # Display titles, urls, and teaser text
    # NOTE: title is currently displayed automatically as the "name" of the URL if I put
    # <a href="{{url}}">{{url}}</a>
    # but NOT if I put <a href="{{url}}">{{title}}</a>???
    # TODO: currently cannot follow urls get "404 not found on server"
    return render_template('deep_search.html', q=q, results=zip(titles,urls,teasers))



if __name__ == "__main__":
    app.run(debug=True)