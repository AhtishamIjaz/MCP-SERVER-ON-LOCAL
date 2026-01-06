# Math MCP Server (FastMCP)

A simple, deployable Model Context Protocol (MCP) server built with Python and `fastmcp`.

## Local Development

1.  **Install requirements**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the server**:
    ```bash
    python server.py
    ```
    The server works on port 8000.
    SSE Endpoint: `http://localhost:8000/sse`

## Deployment (Render)

You can deploy this on [Render](https://render.com) for free.

1.  **Push to GitHub**:
    *   Initialize git: `git init`
    *   Add files: `git add .`
    *   Commit: `git commit -m "Initial commit"`
    *   Create a GitHub repo and push.

2.  **Deploy on Render**:
    *   Create a **Web Service**.
    *   Connect your repo.
    *   **Runtime**: Python 3
    *   **Build Command**: `pip install -r requirements.txt`
    *   **Start Command**: `python server.py`
    *   Select **Free** plan.

3.  **Use it**:
    *   Your SSE URL will be: `https://<your-app>.onrender.com/sse`
