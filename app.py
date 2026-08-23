from flask import Flask, jsonify, request, render_template_string
from flask_cors import CORS
from models import db, Project, User
import os

app = Flask(__name__)
CORS(app)

# =========================================================
# DATABASE CONFIGURATION
# =========================================================

database_url = os.environ.get(
    "DATABASE_URL",
    "sqlite:///database.db"
)

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()


# =========================================================
# VISUAL API DASHBOARD
# =========================================================

@app.route("/")
def home():

    projects = Project.query.all()

    project_cards = ""

    for project in projects:
        project_cards += f"""
        <div class="project-card">
            <div class="project-number">PROJECT {project.id}</div>
            <h2>{project.name}</h2>
            <p>{project.description}</p>
            <div class="technology">{project.technology}</div>
        </div>
        """

    return render_template_string("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Flask REST API | Maheen Afzal</title>

    <style>

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: Arial, Helvetica, sans-serif;
            background:
                radial-gradient(
                    circle at top left,
                    rgba(124, 58, 237, 0.25),
                    transparent 35%
                ),
                radial-gradient(
                    circle at bottom right,
                    rgba(168, 85, 247, 0.15),
                    transparent 35%
                ),
                #050511;

            color: white;
            min-height: 100vh;
        }

        .container {
            width: 90%;
            max-width: 1100px;
            margin: auto;
            padding: 60px 0;
        }

        .hero {
            text-align: center;
            padding: 40px 20px 55px;
        }

        .status {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 8px 16px;
            border-radius: 30px;
            background: rgba(34, 197, 94, 0.12);
            border: 1px solid rgba(34, 197, 94, 0.4);
            color: #86efac;
            font-size: 13px;
            margin-bottom: 22px;
        }

        .status-dot {
            width: 9px;
            height: 9px;
            background: #22c55e;
            border-radius: 50%;
            box-shadow: 0 0 12px #22c55e;
        }

        h1 {
            font-size: clamp(38px, 7vw, 68px);
            font-weight: 800;
            background: linear-gradient(
                90deg,
                #ffffff,
                #c4b5fd,
                #a855f7
            );
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 18px;
        }

        .subtitle {
            max-width: 700px;
            margin: auto;
            color: #a1a1aa;
            line-height: 1.7;
            font-size: 16px;
        }

        .section-title {
            margin: 35px 0 20px;
            font-size: 25px;
        }

        .projects {
            display: grid;
            grid-template-columns:
                repeat(auto-fit, minmax(280px, 1fr));
            gap: 22px;
        }

        .project-card {
            background:
                linear-gradient(
                    145deg,
                    rgba(17, 24, 39, 0.95),
                    rgba(7, 10, 25, 0.95)
                );

            border: 1px solid rgba(168, 85, 247, 0.35);
            border-radius: 18px;
            padding: 25px;

            transition: 0.3s ease;

            box-shadow:
                0 10px 35px rgba(0, 0, 0, 0.25);
        }

        .project-card:hover {
            transform: translateY(-6px);
            border-color: rgba(168, 85, 247, 0.8);
            box-shadow:
                0 15px 45px rgba(124, 58, 237, 0.2);
        }

        .project-number {
            color: #a855f7;
            font-size: 11px;
            font-weight: bold;
            letter-spacing: 2px;
            margin-bottom: 12px;
        }

        .project-card h2 {
            font-size: 22px;
            margin-bottom: 12px;
        }

        .project-card p {
            color: #a1a1aa;
            font-size: 14px;
            line-height: 1.7;
            margin-bottom: 18px;
        }

        .technology {
            display: inline-block;
            padding: 7px 12px;
            border-radius: 20px;
            background: rgba(124, 58, 237, 0.15);
            border: 1px solid rgba(168, 85, 247, 0.35);
            color: #c4b5fd;
            font-size: 12px;
        }

        .api-section {
            margin-top: 50px;
            padding: 30px;
            background: rgba(10, 10, 30, 0.8);
            border: 1px solid rgba(168, 85, 247, 0.25);
            border-radius: 20px;
        }

        .endpoint {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 15px;
            padding: 14px 0;
            border-bottom: 1px solid rgba(255,255,255,0.08);
        }

        .endpoint:last-child {
            border-bottom: none;
        }

        .method {
            min-width: 65px;
            text-align: center;
            padding: 5px 8px;
            border-radius: 6px;
            font-size: 11px;
            font-weight: bold;
        }

        .get {
            background: rgba(34, 197, 94, 0.15);
            color: #86efac;
        }

        .post {
            background: rgba(59, 130, 246, 0.15);
            color: #93c5fd;
        }

        .put {
            background: rgba(234, 179, 8, 0.15);
            color: #fde047;
        }

        .delete {
            background: rgba(239, 68, 68, 0.15);
            color: #fca5a5;
        }

        .path {
            flex: 1;
            color: #d4d4d8;
            font-family: monospace;
            font-size: 14px;
        }

        .api-link {
            display: inline-block;
            margin-top: 25px;
            padding: 12px 20px;
            border-radius: 10px;
            background: linear-gradient(
                135deg,
                #7c3aed,
                #a855f7
            );
            color: white;
            text-decoration: none;
            font-weight: bold;
            transition: 0.3s;
        }

        .api-link:hover {
            transform: translateY(-2px);
            box-shadow:
                0 8px 25px rgba(124, 58, 237, 0.35);
        }

        footer {
            text-align: center;
            margin-top: 50px;
            padding-top: 25px;
            border-top: 1px solid rgba(255,255,255,0.08);
            color: #71717a;
            font-size: 13px;
        }

        @media (max-width: 600px) {

            .container {
                width: 92%;
                padding: 35px 0;
            }

            .hero {
                padding-top: 20px;
            }

            .api-section {
                padding: 20px;
            }

            .endpoint {
                align-items: flex-start;
                flex-direction: column;
                gap: 7px;
            }

            .method {
                min-width: 60px;
            }
        }

    </style>
</head>

<body>

<div class="container">

    <div class="hero">

        <div class="status">
            <span class="status-dot"></span>
            API ONLINE
        </div>

        <h1>Flask REST API</h1>

        <p class="subtitle">
            A RESTful backend developed with Flask, SQLAlchemy,
            SQLite and CORS. This API provides project management
            and user management through CRUD operations.
        </p>

    </div>


    <h2 class="section-title">Projects</h2>

    <div class="projects">
        {project_cards}
    </div>


    <div class="api-section">

        <h2 class="section-title">
            API Endpoints
        </h2>

        <div class="endpoint">
            <span class="method get">GET</span>
            <span class="path">/api/projects</span>
        </div>

        <div class="endpoint">
            <span class="method get">GET</span>
            <span class="path">/api/projects/&lt;id&gt;</span>
        </div>

        <div class="endpoint">
            <span class="method post">POST</span>
            <span class="path">/api/projects</span>
        </div>

        <div class="endpoint">
            <span class="method put">PUT</span>
            <span class="path">/api/projects/&lt;id&gt;</span>
        </div>

        <div class="endpoint">
            <span class="method delete">DELETE</span>
            <span class="path">/api/projects/&lt;id&gt;</span>
        </div>

        <div class="endpoint">
            <span class="method get">GET</span>
            <span class="path">/api/users</span>
        </div>

        <div class="endpoint">
            <span class="method post">POST</span>
            <span class="path">/api/users</span>
        </div>

        <div class="endpoint">
            <span class="method get">GET</span>
            <span class="path">/api/health</span>
        </div>

        <a
            class="api-link"
            href="/api/projects"
            target="_blank"
        >
            View Raw JSON API →
        </a>

    </div>


    <footer>
        Flask REST API • Python • SQLAlchemy • SQLite
        <br><br>
        Developed by Maheen Afzal
    </footer>

</div>

</body>
</html>
""".replace("{project_cards}", project_cards))


# =========================================================
# HEALTH CHECK
# =========================================================

@app.route("/api/health")
def health():

    return jsonify({
        "status": "healthy",
        "message": "API is working correctly"
    })


# =========================================================
# PROJECT API
# =========================================================

@app.route("/api/projects", methods=["GET"])
def get_projects():

    projects = Project.query.all()

    return jsonify([
        project.to_dict()
        for project in projects
    ])


@app.route("/api/projects/<int:project_id>", methods=["GET"])
def get_project(project_id):

    project = db.session.get(Project, project_id)

    if project is None:
        return jsonify({
            "error": "Project not found"
        }), 404

    return jsonify(project.to_dict())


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


# =========================================================
# USER API
# =========================================================

@app.route("/api/users", methods=["GET"])
def get_users():

    users = User.query.all()

    return jsonify([
        user.to_dict()
        for user in users
    ])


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


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=True
    )