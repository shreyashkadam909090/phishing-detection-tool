from flask import Flask, request, jsonify
from flask_cors import CORS
import re

app = Flask(__name__)
CORS(app)

# =========================
# HOME ROUTE (IMPORTANT)
# =========================
@app.route("/")
def home():
    return "Backend is running"

# =========================
# MAIN CHECK ROUTE
# =========================
@app.route("/check", methods=["POST"])
def check():
    data = request.get_json()

    if not data:
        return jsonify({"result": "Error", "reasons": ["No data received"]})

    text = data.get("input", "").lower()
    mode = data.get("mode", "")

    reasons = []
    score = 0

    # =========================
    # URL CHECK
    # =========================
    if mode == "url":
        if "http://" in text:
            score += 2
            reasons.append("Uses HTTP (not secure)")

        if re.search(r"\d+\.\d+\.\d+\.\d+", text):
            score += 2
            reasons.append("Uses IP address instead of domain")

        if any(x in text for x in ["verify", "login", "secure", "account"]):
            score += 2
            reasons.append("Contains phishing keywords")

        if len(text) > 75:
            score += 1
            reasons.append("Very long URL")

        if any(tld in text for tld in [".ru", ".tk", ".xyz", ".top"]):
            score += 2
            reasons.append("Suspicious domain")

        if "@" in text:
            score += 2
            reasons.append("Contains @ symbol")

        # Homograph attack detection
        if any(char in text for char in ["0", "1"]):
            score += 2
            reasons.append("Possible fake characters (0 instead of o)")

        # Fake subdomain trick
        if "amazon." in text and "verify" in text:
            score += 2
            reasons.append("Fake subdomain trick")

    # =========================
    # EMAIL CHECK
    # =========================
    elif mode == "email":
        if any(x in text for x in ["urgent", "verify", "immediately"]):
            score += 2
            reasons.append("Urgent language used")

        if any(x in text for x in ["password", "bank", "account"]):
            score += 2
            reasons.append("Sensitive info request")

        if "http://" in text:
            score += 2
            reasons.append("Unsafe link")

        if ".ru" in text or ".tk" in text:
            score += 2
            reasons.append("Suspicious domain")

        if "@" in text and not "gmail.com" in text:
            score += 1
            reasons.append("Unknown sender domain")

    # =========================
    # HEADER CHECK
    # =========================
    elif mode == "header":
        if "spf=fail" in text:
            score += 3
            reasons.append("SPF failed")

        if "dkim=fail" in text or "dkim-signature: not found" in text:
            score += 3
            reasons.append("DKIM failed")

        if "dmarc=fail" in text:
            score += 3
            reasons.append("DMARC failed")

        if "unknown" in text:
            score += 2
            reasons.append("Unknown server")

        if ".ru" in text:
            score += 2
            reasons.append("Suspicious server country")

    # =========================
    # FINAL RESULT
    # =========================
    if score >= 3:
        return jsonify({
            "result": "Phishing",
            "reasons": reasons
        })
    else:
        return jsonify({
            "result": "Safe",
            "reasons": ["No major threat detected"]
        })


# =========================
# RUN SERVER
# =========================
if __name__ == "__main__":
    app.run(debug=True)