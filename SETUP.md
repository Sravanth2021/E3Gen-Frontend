# E3Gen Frontend - Complete Setup Guide

A modern Flask web interface for E3Gen - Efficient, Expressive and Editable Avatars Generation.

## 📋 Prerequisites

- **Python**: 3.7 or higher (Download from [python.org](https://www.python.org/))
- **Git**: (Optional, for cloning the repository)
- **50 MB** disk space minimum
- Any modern web browser (Chrome, Firefox, Edge, Safari)

## 🚀 Quick Start (All Platforms)

### Step 1: Clone or Download the Repository

**Option A: Using Git**
```bash
git clone <repository-url>
cd E3Gen-Frontend
```

**Option B: Download ZIP**
- Download the repository as ZIP
- Extract the folder
- Open terminal/PowerShell in the extracted folder

### Step 2: Create a Virtual Environment

**Windows:**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

Copy the example environment file:
```bash
# Windows
copy .env.example .env

# macOS/Linux
cp .env.example .env
```

Edit `.env` file if needed (optional for development)

### Step 5: Run the Application

```bash
python app.py
```

You'll see output like:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 6: Open in Browser

Go to `http://localhost:5000` in your web browser

## 📁 Project Structure

```
E3Gen-Frontend/
├── app.py                 # Main Flask application
├── E3Gen.py              # Core E3Gen logic
├── config.json           # Project configuration
├── requirements.txt      # Python dependencies
├── .env.example         # Environment variables template
├── .gitignore          # Git ignore rules
│
├── templates/          # HTML templates
│   ├── base.html      # Base layout
│   ├── index.html     # Home page
│   ├── upload.html    # Image upload page
│   ├── docs.html      # Documentation
│   ├── gallery.html   # Results gallery
│   └── results.html   # Result details
│
├── static/            # Frontend assets
│   ├── css/
│   │   └── style.css  # Application styling
│   └── js/
│       └── script.js  # Client-side logic
│
├── uploads/          # User uploaded images (auto-created)
├── results/          # Generated outputs (auto-created)
└── venv/            # Virtual environment (auto-created)
```

## ✨ Features

- ✅ **Image Upload** - Upload photos with drag-and-drop support
- ✅ **Novel View Synthesis** - Generate 36 novel views from different angles
- ✅ **Attribute Transfer** - Change clothing and accessories
- ✅ **Texture Editing** - Edit specific avatar regions
- ✅ **Results Gallery** - Browse and manage generated avatars
- ✅ **Job Status Tracking** - Real-time monitoring of generation progress

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + G` | Go to generate page |
| `Ctrl + L` | Go to gallery |

## 🔧 Troubleshooting

### "Python not found"
- Ensure Python is installed and added to PATH
- On Windows, try `py` instead of `python`
- Try `python --version` to verify installation

### "Module not found" error
- Make sure virtual environment is activated (see Step 2)
- Reinstall dependencies: `pip install -r requirements.txt`

### Port 5000 already in use
- Edit `.env` file and change `FLASK_PORT` to another port (e.g., 5001)
- Or stop the other application using port 5000

### Permission denied (on macOS/Linux)
- Run: `chmod +x app.py`
- Or use: `python3 app.py` instead of `python app.py`

## 🛠️ Development

### Deactivate Virtual Environment
```bash
deactivate
```

### Install Additional Packages
```bash
pip install <package-name>
pip freeze > requirements.txt  # Update requirements
```

### Debug Mode
- Debug mode is enabled by default in `.env` (FLASK_DEBUG=True)
- Application auto-reloads when you save files
- Errors display detailed stack traces in browser

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| Flask | 2.3.0+ | Web framework |
| Flask-CORS | 4.0.0+ | Cross-origin requests |
| Werkzeug | 2.3.0+ | WSGI utilities |
| Pillow | 11.0.0+ | Image processing |
| numpy | 2.1.0+ | Numerical operations |
| python-dotenv | 1.0.0+ | Environment variables |

## 🌐 Deployment

### For Production
1. Set `FLASK_ENV=production` in `.env`
2. Change `SECRET_KEY` to a secure random value
3. Set `FLASK_DEBUG=False`
4. Use a production WSGI server:
   ```bash
   pip install gunicorn
   gunicorn app:app
   ```

### Cloud Platforms
- **Heroku**: Add `Procfile` and `runtime.txt`
- **AWS/Azure/GCP**: Containerize with Docker
- **PythonAnywhere**: Upload files directly

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the logs in the terminal
3. Check browser console for frontend errors (F12)

## 📄 License

This project is part of E3Gen. See LICENSE file for details.

## 🔗 Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [E3Gen Repository](https://github.com/olivia23333/E3Gen)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)

---

**Happy generating! 🎨**
