from flask import Flask, jsonify, request, send_from_directory
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()


@app.get("/jobs")
def get_jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    fresher_param = request.args.get("fresher_only", "true").strip().lower()
    fresher_only = fresher_param not in ("false", "0", "no")
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return jsonify(results)


@app.get("/")
def index():
    return send_from_directory(".", "index.html")


@app.get("/data/<path:filename>")
def data_files(filename):
    return send_from_directory("data", filename)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
