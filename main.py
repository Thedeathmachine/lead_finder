from modules.database.storage import init_db
from modules.pipeline.runner import run_pipeline
from modules.gui.server import app


init_db()


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )
