from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import json
import requests
from datetime import datetime

app = Flask(__name__)
CORS(app)

OUTPUT_FOLDER = "results"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["GET", "POST"])
def generate_page():
    if request.method == "POST":
        data = request.get_json()
        config_path = data.get("config_path", "configs/ssdnerf_avatar_uncond_thuman_conv_16bit.py")
        checkpoint_path = data.get("checkpoint_path")

        if not checkpoint_path:
            return jsonify({"error": "Missing checkpoint path"}), 400

        job_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_dir = os.path.join(OUTPUT_FOLDER, job_id)
        os.makedirs(output_dir, exist_ok=True)

        return jsonify({
            "job_id": job_id,
            "status": "queued",
            "message": "Avatar generation queued."
        })

    return render_template("generate.html")

@app.route("/backend-url-proxy")
def backend_url_proxy():
    colab_url = os.environ.get("COLAB_BACKEND_URL")
    if not colab_url:
        return jsonify({"error": "COLAB_BACKEND_URL not set"}), 500

    try:
        r = requests.get(colab_url + "/backend-url")
        return jsonify(r.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/results/<path:filename>")
def serve_results(filename):
    return send_from_directory("results", filename)

@app.route("/results")
def results_page():
    job_ids = []
    if os.path.exists(OUTPUT_FOLDER):
        job_ids = [
            d for d in os.listdir(OUTPUT_FOLDER)
            if os.path.isdir(os.path.join(OUTPUT_FOLDER, d))
        ]
        job_ids.sort(reverse=True)

    return render_template("results.html", job_ids=job_ids[:10])

@app.route("/gallery")
def gallery_page():
    results_data = []

    if os.path.exists(OUTPUT_FOLDER):
        for job_id in os.listdir(OUTPUT_FOLDER):
            job_path = os.path.join(OUTPUT_FOLDER, job_id)
            if os.path.isdir(job_path):
                files = os.listdir(job_path)
                images = [f for f in files if f.lower().endswith((".png", ".jpg", ".jpeg"))]

                if images:
                    results_data.append({
                        "job_id": job_id,
                        "images": images[:6],
                        "count": len(images),
                        "path": f"/results/{job_id}"
                    })

    return render_template("gallery.html", results=results_data[:20])

@app.route("/docs")
def docs_page():
    return render_template("docs.html")

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
