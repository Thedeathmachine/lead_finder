from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>🚀 Lead Finder V2</h1>
    <p>Backend rewrite in progress.</p>

    <ul>
        <li><a href="/pending">📥 Pending Queue</a></li>
        <li><a href="/review">🔍 Review Queue</a></li>
        <li><a href="/rejected">🗑 Recycle Bin</a></li>
        <li><a href="/phase2">✅ Phase 2</a></li>
        <li><a href="/final">🎯 Final</a></li>
        <li><a href="/admin">⚙ Super Admin</a></li>
    </ul>
    """

@app.route("/pending")
def pending():
    return "<h2>Pending Queue</h2>"

@app.route("/review")
def review():
    return "<h2>Review Queue</h2>"

@app.route("/rejected")
def rejected():
    return "<h2>Recycle Bin</h2>"

@app.route("/phase2")
def phase2():
    return "<h2>Phase 2</h2>"

@app.route("/final")
def final():
    return "<h2>Final Export</h2>"

@app.route("/admin")
def admin():
    return "<h2>Super Admin</h2>"
