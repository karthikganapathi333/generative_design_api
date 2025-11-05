from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({"status": "Generative Design API is running 🚀"})

@app.route('/generate_design', methods=['POST'])
def generate_design():
    data = request.get_json()

    land_size = data.get("land_size", "Unknown")
    budget = float(data.get("budget", 0))
    style = data.get("style", "Modern")
    constraints = data.get("constraints", "")

    # Mock AI design generation (we’ll connect real Blender/ShapeDiver later)
    base_cost = 400000
    factor = 1.0 if style == "Modern" else 0.9 if style == "Minimalist" else 1.2

    designs = [
        {
            "id": 1,
            "name": f"{style} Family Home A",
            "file": "model1.glb",
            "cost": round(base_cost * factor * 0.95, 2),
            "description": "Spacious 4BHK layout optimized for sunlight and airflow."
        },
        {
            "id": 2,
            "name": f"{style} Villa B",
            "file": "model2.glb",
            "cost": round(base_cost * factor * 1.05, 2),
            "description": "Elegant villa design with modular interiors and terrace garden."
        }
    ]

    return jsonify({
        "status": "success",
        "message": "Designs generated successfully!",
        "designs": designs
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
