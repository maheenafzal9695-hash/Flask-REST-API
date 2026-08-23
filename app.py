from flask import Flask, jsonify, request
from flask_cors import CORS
from models import db, Project, User
import os

app = Flask(__name__)
CORS(app)

# SQLite database configuration
database_url = os.environ.get(
    "DATABASE_URL",
    "sqlite:///database.db"
)

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize database
db.init_app(app)


# Create database tables
with app.app_context():
    db.create_all()


# Home endpoint
@app.route("/")
def home():
    return jsonify({
        "message": "Flask REST API is running successfully!",
        "status": "online"
    })


# Health check endpoint
@app.route("/api/health")
def health():
    return jsonify({
        "status": "healthy",
        "message": "API is working correctly"
    })


# -------------------------
# PROJECT API
# -------------------------

# Get all projects
@app.route("/api/projects", methods=["GET"])
def get_projects():

    projects = Project.query.all()

    return jsonify([
        project.to_dict()
        for project in projects
    ])


# Get one project
@app.route("/api/projects/<int:project_id>", methods=["GET"])
def get_project(project_id):

    project = db.session.get(Project, project_id)

    if project is None:
        return jsonify({
            "error": "Project not found"
        }), 404

    return jsonify(project.to_dict())


# Add project
@app.route("/api/projects", methods=["POST"])
def add_project():

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Request body is required"
        }), 400

    if not data.get("name") or not data.get("description") or not data.get("technology"):
        return jsonify({
            "error": "name, description and technology are required"
        }), 400

    project = Project(
        name=data["name"],
        description=data["description"],
        technology=data["technology"]
    )

    db.session.add(project)
    db.session.commit()

    return jsonify({
        "message": "Project added successfully",
        "project": project.to_dict()
    }), 201


# Update project
@app.route("/api/projects/<int:project_id>", methods=["PUT"])
def update_project(project_id):

    project = db.session.get(Project, project_id)

    if project is None:
        return jsonify({
            "error": "Project not found"
        }), 404

    data = request.get_json()

    if "name" in data:
        project.name = data["name"]

    if "description" in data:
        project.description = data["description"]

    if "technology" in data:
        project.technology = data["technology"]

    db.session.commit()

    return jsonify({
        "message": "Project updated successfully",
        "project": project.to_dict()
    })


# Delete project
@app.route("/api/projects/<int:project_id>", methods=["DELETE"])
def delete_project(project_id):

    project = db.session.get(Project, project_id)

    if project is None:
        return jsonify({
            "error": "Project not found"
        }), 404

    db.session.delete(project)
    db.session.commit()

    return jsonify({
        "message": "Project deleted successfully"
    })


# -------------------------
# USER API
# -------------------------

# Get all users
@app.route("/api/users", methods=["GET"])
def get_users():

    users = User.query.all()

    return jsonify([
        user.to_dict()
        for user in users
    ])


# Add user
@app.route("/api/users", methods=["POST"])
def add_user():

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Request body is required"
        }), 400

    if not data.get("name") or not data.get("email"):
        return jsonify({
            "error": "name and email are required"
        }), 400

    existing_user = User.query.filter_by(
        email=data["email"]
    ).first()

    if existing_user:
        return jsonify({
            "error": "Email already exists"
        }), 409

    user = User(
        name=data["name"],
        email=data["email"]
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({
        "message": "User added successfully",
        "user": user.to_dict()
    }), 201


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)