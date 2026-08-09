from flask import Blueprint, request, jsonify
from database.database import get_db

student_bp = Blueprint("student", __name__)


@student_bp.route("/api/student", methods=["POST"])
def create_student():

    data = request.get_json()

    name = data.get("name")
    education = data.get("education")
    career_goal = data.get("career_goal")
    skills = data.get("skills")

    if not name:
        return jsonify({
            "error": "Name is required"
        }), 400

    conn = get_db()

    cursor = conn.execute("""
        INSERT INTO students (name, education, career_goal, skills)
        VALUES (?, ?, ?, ?)
    """, (
        name,
        education,
        career_goal,
        ", ".join(skills)
    ))

    conn.commit()

    student_id = cursor.lastrowid

    conn.close()

    return jsonify({
        "message": "Student saved successfully",
        "student_id": student_id
    }), 201