from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# =========================
# PHISHING DETECTION LOGIC
# =========================
def check_phishing(input_text, mode):
    input_text = input_text.lower()
    score = 0

    # ================= URL MODE =================
    if mode == "url":

        if "login" in input_text or "secure" in input_text or "verify" in input_text:
            score += 1

        if len(input_text) > 50:
            score += 1

        if "http://" in input_text:
            score += 2

        if ".xyz" in input_text or ".ru" in input_text:
            score += 2

        return "Phishing" if score >= 2 else "Safe"


    # ================= EMAIL MODE =================
    elif mode == "email":

        # Suspicious keywords
        if "urgent" in input_text:
            score += 1
        if "click here" in input_text:
            score += 1
        if "verify" in input_text:
            score += 1
        if "password" in input_text:
            score += 1

        # URL checks
        if "http://" in input_text:
            score += 2

        # Suspicious domains
        if ".xyz" in input_text or ".ru" in input_text:
            score += 2

        # Bank / account related scam
        if "bank" in input_text and "http://" in input_text:
            score += 1

        # Length check
        if len(input_text) > 300:
            score += 1

        return "Phishing" if score >= 3 else "Safe"


    # ================= HEADER MODE =================
    elif mode == "header":

        if "spf=fail" in input_text:
            score += 2
        if "dkim=fail" in input_text:
            score += 2
        if "dmarc=fail" in input_text:
            score += 2

        if "unknown" in input_text:
            score += 1

        return "Phishing" if score >= 2 else "Safe"


# =========================
# API ROUTE
# =========================
@app.route('/check', methods=['POST'])
def check():
    data = request.json
    input_text = data.get("input")
    mode = data.get("mode")

    result = check_phishing(input_text, mode)

    return jsonify({"result": result})


# =========================
# RUN SERVER
# =========================
if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5000, debug=False)