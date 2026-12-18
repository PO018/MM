
from flask import Flask, Response
from pathlib import Path
import subprocess
import sys
import os

app = Flask(__name__)

BASE_DIR = Path(__file__).parent

@app.route("/")
def home():
    return "Jupyter Practical Server is running!"

@app.route("/t/<int:practical_id>")
def get_practical(practical_id):

    code_path = BASE_DIR / f"{practical_id}.py"

    if not code_path.is_file():
        return "Practical not found", 404

    code = code_path.read_text(encoding="utf-8")

    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"

    try:
        result = subprocess.run(
            [sys.executable, str(code_path)],
            capture_output=True,
            text=True,
            timeout=30,
            cwd=str(BASE_DIR),
            env=env
        )

        output = result.stdout

        if result.stderr:
            output += "\nERRORS:\n" + result.stderr

    except Exception as e:
        output = str(e)

    response = (
        "CODE:\n\n"
        + code
        + "\n\nOUTPUT:\n\n"
        + output
    )

    return Response(response, mimetype="text/plain")

if __name__ == "__main__":
    app.run(debug=True)
