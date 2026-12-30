from flask import Flask, send_from_directory

app = Flask(__name__, static_folder="site", static_url_path="")


@app.route("/")
def home():
    return send_from_directory("site", "index.html", max_age=0)


@app.after_request
def headers(resp):
    # Keeps the page out of Google until the surprise is over. Delete this line after that.
    resp.headers["X-Robots-Tag"] = "noindex"
    if resp.mimetype != "text/html":
        resp.headers["Cache-Control"] = "public, max-age=86400"
    return resp


application = app
