"""Lanceur multiplateforme du panel (Windows / Linux / macOS) : python run.py"""
import os
import threading
import webbrowser

import uvicorn

if __name__ == "__main__":
    if os.environ.get("OPEN_BROWSER") == "1":
        # ouvre le navigateur une fois le serveur démarré
        threading.Timer(3, webbrowser.open, args=[f"http://localhost:{os.environ.get('PORT', '8080')}/admin"]).start()
    uvicorn.run(
        "app.main:app",
        host=os.environ.get("HOST", "0.0.0.0"),
        port=int(os.environ.get("PORT", "8080")),
        proxy_headers=True,
        forwarded_allow_ips="*",
    )
