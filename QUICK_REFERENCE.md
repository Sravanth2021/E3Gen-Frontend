# Quick Reference

## 🚀 Get Started in 2 Minutes

### Windows
```powershell
.\run.bat
# Then open http://localhost:5000
```

### macOS/Linux
```bash
bash run.sh
# Then open http://localhost:5000
```

## Manual Setup (If Scripts Don't Work)

### All Platforms
```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Install packages
pip install -r requirements.txt

# 4. Run app
python app.py

# 5. Open browser
# http://localhost:5000
```

## 📍 Key Files

- **app.py** - Main application
- **templates/** - HTML pages
- **static/** - CSS & JavaScript
- **uploads/** - Uploaded images go here
- **results/** - Generated avatars here

## ⌨️ Shortcuts

| Key | Action |
|-----|--------|
| Ctrl+G | Generate page |
| Ctrl+L | Gallery |

## 🔧 Stop the Server

- Press `Ctrl+C` in terminal
- Or close the terminal window

## 💡 Troubleshooting

| Issue | Solution |
|-------|----------|
| Python not found | Install from python.org |
| Port 5000 in use | Kill other app or change port in .env |
| Module not found | Activate venv, then pip install -r requirements.txt |
| Permission denied | On Mac/Linux: `chmod +x run.sh` |

## 📁 Environment Variables (.env)

```env
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_PORT=5000
```

## 🌐 Access Points

- **Local**: http://localhost:5000
- **Network**: http://<your-ip>:5000

## 📦 Dependencies

- Flask - Web framework
- Flask-CORS - Cross-origin requests
- Pillow - Image processing
- Werkzeug - Utilities
- numpy - Math operations

## 🔑 Default Configuration

- Port: 5000
- Max upload: 50 MB
- Allowed formats: PNG, JPG, BMP, TIFF

## 🆘 Need Help?

1. Check SETUP.md for detailed instructions
2. Review browser console (F12) for errors
3. Check terminal output for error messages
4. See CONTRIBUTING.md for development help

---

**Pro Tip**: Keep this file open while setting up! 📝
