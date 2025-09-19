from flask import Flask, request, jsonify, render_template_string
import re

app = Flask(__name__)

# HTML giao diện
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Phone Extractor</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        h1 { color: #333; }
        textarea { width: 100%; height: 150px; margin-bottom: 10px; }
        button { padding: 10px 20px; background: #007bff; color: white; border: none; cursor: pointer; }
        button:hover { background: #0056b3; }
        .result { margin-top: 20px; padding: 10px; border: 1px solid #ccc; background: #f9f9f9; }
    </style>
</head>
<body>
    <h1>📱 Phone Extractor</h1>
    <form method="post" action="/extract">
        <textarea name="text" placeholder="Nhập nội dung có số điện thoại..."></textarea><br>
        <button type="submit">Extract</button>
    </form>
    {% if phones %}
    <div class="result">
        <h3>✅ Kết quả:</h3>
        <ul>
        {% for p in phones %}
            <li>{{ p }}</li>
        {% endfor %}
        </ul>
    </div>
    {% endif %}
</body>
</html>
"""

# Route trang chủ
@app.route("/", methods=["GET"])
def home():
    return render_template_string(HTML_PAGE)

# Route Extract (form & API)
@app.route("/extract", methods=["POST"])
def extract():
    try:
        text = request.form.get("text") or request.json.get("text", "")
    except:
        text = ""

    # Regex số điện thoại VN (09, 03, 07, 08, 05...) hoặc quốc tế
    phones = re.findall(r"(?:\+84|0)(?:\d{9,10})", text)

    if request.is_json:
        return jsonify({"phones": phones})
    else:
        return render_template_string(HTML_PAGE, phones=phones)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
