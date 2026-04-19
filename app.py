from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from rag import RAG

app = Flask(__name__)

# ✅ FIX: Proper CORS configuration
CORS(app, resources={r"/*": {"origins": "*"}})

rag_instance = None

UPLOAD_FOLDER = "data"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return "RAG Backend Running"


@app.route("/upload", methods=["POST"])
def upload_file():
    global rag_instance

    print("📥 Upload endpoint hit")

    if "file" not in request.files:
        print("❌ No file in request")
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]

    if file.filename == "":
        print("❌ Empty filename")
        return jsonify({"error": "Empty filename"}), 400

    print(f"📄 Received file: {file.filename}")

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    try:
        print("📥 Saving file...")
        file.save(file_path)
        print("📄 File saved at:", file_path)

        print("⚙️ Initializing RAG...")
        rag_instance = RAG(file_path)
        print("✅ RAG initialized")

        return jsonify({"message": "File processed successfully"})

    except Exception as e:
        print("🔥 ERROR:", str(e))
        return jsonify({"error": str(e)}), 500


@app.route("/ask", methods=["POST"])
def ask():
    global rag_instance

    print("💬 Ask endpoint hit")

    if rag_instance is None:
        print("❌ No document uploaded yet")
        return jsonify({"error": "Upload a document first"}), 400

    data = request.get_json()

    if not data or "query" not in data:
        print("❌ No query provided")
        return jsonify({"error": "No query provided"}), 400

    query = data["query"]
    print(f"❓ Query: {query}")

    try:
        answer = rag_instance.ask(query)
        print("✅ Answer generated")

        return jsonify({"answer": answer})

    except Exception as e:
        print("🔥 ERROR:", str(e))
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    print("🔥 Starting Flask server...")
    app.run(host="0.0.0.0", port=8000, debug=True)