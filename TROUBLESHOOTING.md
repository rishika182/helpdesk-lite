# Troubleshooting
| Problem | Likely cause | Fix |
|---|---|---|
| Unable to connect | Server not running | Run `python api.py` and leave it open |
| No module named flask | Installed outside .venv | `python -m pip install -r requirements.txt` in the .venv terminal |
| 405 Method Not Allowed | Wrong method for that address | Check the API table in README.md |
| 404 on /tickets/ | Extra slash | Use /tickets |
