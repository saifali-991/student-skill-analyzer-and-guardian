from flask import Blueprint, request, jsonify
from services.ai_service import analyze_certificate
import fitz
import base64


from services.skill_analyzer import analyze_skills
from services.ai_service import (
    generate_required_skills,
    generate_roadmap
)

analysis_bp = Blueprint("analysis", __name__)


@analysis_bp.route("/api/analyze", methods=["POST"])
def analyze():

    data = request.get_json()

    skills = data.get("skills", [])
    career_goal = data.get("career_goal", "")

    if not career_goal:
        return jsonify({
            "error": "Career goal is required"
        }), 400

    # AI se career ke required skills generate karna
    required_skills = generate_required_skills(
        career_goal
    )

    # Student skills vs AI required skills
    result = analyze_skills(
        skills,
        career_goal,
        required_skills
    )

    # AI personalized roadmap
    roadmap = generate_roadmap(
        career_goal,
        skills,
        result["missing_skills"]
    )

    result["ai_roadmap"] = roadmap

    return jsonify(result)


@analysis_bp.route("/api/certificate-analyze", methods=["POST"])
def certificate_analyze():

    data = request.get_json()

    image_base64 = data.get("image")
    file_type = data.get("file_type", "image")
    career_goal = data.get("career_goal", "")

    if not image_base64:
        return jsonify({"error": "Certificate file is required"}), 400

    if file_type == "pdf":

        try:
            pdf_bytes = base64.b64decode(image_base64)

            pdf_doc = fitz.open(stream=pdf_bytes, filetype="pdf")

            page = pdf_doc[0]

            pix = page.get_pixmap(dpi=200)

            image_bytes = pix.tobytes("png")

            image_base64 = base64.b64encode(image_bytes).decode("utf-8")

            pdf_doc.close()

        except Exception as e:
            return jsonify({"error": f"PDF conversion failed: {str(e)}"}), 400

    result = analyze_certificate(image_base64, career_goal)

    return jsonify({"result": result})