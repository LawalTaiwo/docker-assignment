import os
import redis
from flask import Flask, request, render_template_string

app = Flask(__name__)

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", "6379")),
    decode_responses=True
)


HTML = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Love Calculator</title>
  <style>
    body { font-family: Arial, sans-serif; background: #fff0f5; margin: 0;
           min-height: 100vh; display: grid; place-items: center; color: #333; }
    main { background: white; padding: 2rem; border-radius: 16px; width: min(90%, 420px);
           box-shadow: 0 8px 30px #0001; text-align: center; }
    h1 { color: #d6336c; } input, button { box-sizing: border-box; width: 100%;
           padding: 12px; margin: 8px 0; border-radius: 8px; border: 1px solid #ddd; }
    button { background: #d6336c; color: white; border: 0; cursor: pointer; }
    .result { margin-top: 18px; font-size: 1.2rem; font-weight: bold; }
    small { color: #666; }
  </style>
</head>
<body>
<main>
  <h1>❤️ Love Calculator</h1>
  <p>Enter two names to calculate your compatibility score.</p>
  <form method="post">
    <input name="name1" placeholder="First name" required maxlength="50"
           value="{{ name1 }}">
    <input name="name2" placeholder="Second name" required maxlength="50"
           value="{{ name2 }}">
    <button type="submit">Calculate Love</button>
  </form>
  {% if result is not none %}
    <div class="result">{{ name1 }} + {{ name2 }} = {{ result }}% ❤️</div>
    <p>{{ message }}</p>
  {% endif %}
  <small>Total calculations recorded: {{ total }}</small>
</main>
</body>
</html>
"""

def compatibility(name1, name2):
    # Stable demo score: the same pair always produces the same result.
    pair = "&".join(sorted([name1.strip().lower(), name2.strip().lower()]))
    score = sum((i + 1) * ord(char) for i, char in enumerate(pair)) % 101
    return score

@app.route("/", methods=["GET", "POST"])
def home():
    name1 = ""
    name2 = ""
    result = None
    message = ""
    if request.method == "POST":
        name1 = request.form.get("name1", "").strip()
        name2 = request.form.get("name2", "").strip()
        if name1 and name2:
            result = compatibility(name1, name2)
            redis_client.incr("total_calculations")
            redis_client.lpush("calculation_history", f"{name1} + {name2}: {result}%")
            message = "A perfect match!" if result >= 80 else (
                "There may be a connection!" if result >= 50 else "Keep building your connection!"
            )
    total = redis_client.get("total_calculations") or "0"
    return render_template_string(HTML, name1=name1, name2=name2,
                                  result=result, message=message, total=total)

@app.route("/health")
def health():
    redis_client.ping()
    return {"status": "healthy", "redis": "connected"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

