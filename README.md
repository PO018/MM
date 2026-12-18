# Jupyter Practical Server

This Flask app serves five uploaded practical scripts at `/t/1` through `/t/5`.
Each endpoint returns the source code and the text printed when the script runs.

## Run locally (Anaconda Prompt)

```bash
cd path\to\Jupyter-Practical-Server
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000/t/1` in a browser, or run in Jupyter:

```python
!curl http://127.0.0.1:5000/t/1
```

## Deploy on Render

- Push the complete project folder to a GitHub repository.
- Create a Render **Web Service** connected to that repository.
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

Then use `!curl https://YOUR-RENDER-SERVICE.onrender.com/t/1` in Jupyter.

## Important notes

- The five source files are stored as `practicals/1.py` through `practicals/5.py`.
- This endpoint runs the stored practical each time it is requested.
- `curl` displays text output. Matplotlib plots cannot be shown as images inside plain-text curl output; the scripts can still execute in the background. A separate browser image endpoint would be needed to display plots.
- Only put code you trust in this service. The endpoint executes the practical scripts on the server.
