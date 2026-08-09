from flask import Flask, jsonify, render_template

from routes.student_routes import student_bp
from routes.analysis_routes import analysis_bp
from database.database import init_db

app = Flask(__name__)

app.register_blueprint(student_bp)
app.register_blueprint(analysis_bp)

init_db()


@app.route("/")
def home():
    return render_template("index.html")




if __name__ == "__main__":
    app.run(debug=True)