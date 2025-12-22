from flask import Flask, request, jsonify
import time

app = Flask(__name__)

@app.route("/")
def home():
    return "Flask CPU load test app is running!"

@app.route("/compute")
def compute():
    # Read query parameter
    n = request.args.get("n", default=1000, type=int)

    start_time = time.time()

    # CPU-intensive loop
    total = 0
    for i in range(n):
        total += i

    end_time = time.time()

    return jsonify({
        "n": n,
        "result": total,
        "time_taken_seconds": round(end_time - start_time, 4)
    })

if __name__ == "__main__":
    app.run(debug=True)