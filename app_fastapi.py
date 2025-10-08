"""
This module sets up a FastAPI application that serves a Dash dashboard.

It defines a few API endpoints, including a root endpoint to list available routes,
a status endpoint, and mounts the Dash application created in
`Bank_cust_dash_FastAPI.py` under the `/dash` path.
"""
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.wsgi import WSGIMiddleware

from Bank_cust_dash_FastAPI import create_dash_app

app = FastAPI()


@app.get("/")
def read_main():
    """
    Provides a list of available API routes.

    Returns:
        dict: A dictionary containing a list of routes, with each route's
              method, path, and summary.
    """
    return {
        "routes": [
            {"method": "GET", "path": "/", "summary": "Landing"},
            {"method": "GET", "path": "/status", "summary": "App status"},
            {"method": "GET", "path": "/dash", "summary": "Sub-mounted Dash application"},
        ]
    }


@app.get("/status")
def get_status():
    """
    Returns the current status of the application.

    Returns:
        dict: A dictionary with a single key "status" indicating the app is "ok".
    """
    return {"status": "ok"}


# Mount the Dash application
# The Dash app's server is wrapped in WSGIMiddleware to be compatible with FastAPI.
# The `requests_pathname_prefix` is set in `create_dash_app` to ensure Dash
# generates correct asset paths when served under a sub-path.
dash_app = create_dash_app(requests_pathname_prefix="/dash/")
app.mount("/dash", WSGIMiddleware(dash_app.server))


if __name__ == "__main__":
    uvicorn.run(app, port=8000)