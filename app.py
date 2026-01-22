from flask import Flask, render_template, request

app = Flask(__name__)


@app.get("/")
def index():
    min_points = request.args.get("min_points", default=200, type=int)

    try:
        from hn import get_top_hn

        stories = get_top_hn(min_points=min_points)
        error = None
    except Exception as e:
        stories = []
        error = str(e)

    return render_template(
        "index.html",
        stories=stories,
        min_points=min_points,
        error=error,
    )
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)