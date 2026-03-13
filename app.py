import socket
import requests
from flask import Flask, jsonify, render_template, send_from_directory

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/sw.js")
def sw():
    return send_from_directory("static", "sw.js", mimetype="application/javascript")


@app.route("/api/draws")
def draws():
    try:
        resp = requests.get(
            "https://euromillions.api.pedromealha.dev/v1/draws", timeout=60
        )
        resp.raise_for_status()
        all_draws = resp.json()
        # Envia apenas numbers e stars — elimina prizes e outros campos desnecessários
        slim = [
            {"numbers": d["numbers"], "stars": d["stars"], "date": d["date"]}
            for d in all_draws
        ]
        return jsonify(slim)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    finally:
        s.close()


if __name__ == "__main__":
    ip = get_local_ip()
    print("\n" + "=" * 52)
    print("  ***  Euromilhoes - Web App  ***")
    print("=" * 52)
    print(f"  Local:      http://localhost:5000")
    print(f"  Telemóvel:  http://{ip}:5000")
    print("  (Mesmo Wi-Fi — abre este link no telemóvel)")
    print("=" * 52 + "\n")
    app.run(host="0.0.0.0", port=5000, debug=False)
