from flask import Flask, Response
from pathlib import Path
import os
import subprocess
import sys
import tempfile

app = Flask(__name__)
PRACTICALS_DIR = Path(__file__).parent / "practicals"

@app.route("/")
def home():
    return "Jupyter Practical Server is running. Try /t/1 through /t/5."

@app.route("/t/<int:practical_id>")
def get_practical(practical_id):
    code_path = PRACTICALS_DIR / f"{practical_id}.py"

    if not code_path.is_file():
        return Response("Practical not found. Available practicals: 1 to 5.",
                        status=404, mimetype="text/plain")

    code = code_path.read_text(encoding="utf-8")

    # Run only the fixed practical file stored in this project.
    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"  # Allows matplotlib scripts to run without a display.

    try:
        result = subprocess.run(
            [sys.executable, str(code_path)],
            capture_output=True,
            text=True,
            timeout=30,
            cwd=str(PRACTICALS_DIR),
            env=env
        )
        output = result.stdout
        if result.stderr:
            output += "\nERRORS / WARNINGS:\n" + result.stderr
        if result.returncode != 0:
            output += f"\nProgram exited with code {result.returncode}."
    except subprocess.TimeoutExpired:
        output = "Execution stopped: practical exceeded the 30-second time limit."
    except Exception as exc:
        output = f"Could not run practical: {exc}"

    response_text = (
        f"PRACTICAL {practical_id}\n"
        f"{'=' * 50}\n\n"
        f"CODE:\n{'-' * 50}\n"
        f"{code}\n\n"
        f"OUTPUT:\n{'-' * 50}\n"
        f"{output if output.strip() else '(No text output. The practical may produce a graph or other visual output.)'}\n"
    )
    return Response(response_text, mimetype="text/plain; charset=utf-8")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
