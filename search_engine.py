from flask import Flask, request, render_template
from search import whoosh_search

app = Flask(__name__)

@app.route("/")
def start():
    return render_template('start.html')


@app.route("/search")
def results():
    q = request.args['q']
    results = whoosh_search(q, "indexdir")  # Call the search function to get actual results
    return render_template('search.html', q=q, results=results)



if __name__ == "__main__":
    app.run(debug=True)