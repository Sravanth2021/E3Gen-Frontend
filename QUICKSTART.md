# E3Gen Flask Frontend - Quick Start Guide

## Installation (Windows)

1. **Open PowerShell** and navigate to the project directory:
   ```powershell
   cd C:\Users\Lenovo\E3Gen-Frontend
   ```

2. **Create Virtual Environment**:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install Dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

4. **Run the Application**:
   ```powershell
   python app.py
   ```

5. **Open in Browser**:
   ```
   http://localhost:5000
   ```

## Keyboard Shortcuts

- **Ctrl + G**: Go to generate page
- **Ctrl + L**: Go to gallery

## File Structure

- **app.py** - Main Flask application with all API routes
- **templates/** - HTML pages (6 templates total)
- **static/css/** - Styling (responsive design)
- **static/js/** - Client-side functionality
- **uploads/** - Uploaded images (auto-created)
- **results/** - Generated outputs (auto-created)

## Features Implemented

✅ Homepage with feature showcase
✅ Image upload with drag-and-drop
✅ Preview section for uploaded images
✅ Avatar generation API
✅ Novel view synthesis (36 views)
✅ Clothing attribute transfer
✅ Texture editing interface
✅ Job status tracking
✅ Results gallery
✅ API documentation
✅ Responsive mobile design
✅ Real-time progress monitoring

## Configuration

### Checkpoint Path
The app expects checkpoint files. Update in the UI or set default in `app.py`:

```python
DEFAULT_CHECKPOINT = 'work_dirs/avatar_model.pth'
```

### Upload Directory
Uploaded images are stored in `uploads/` directory (auto-created)

### Results Directory
Generated results are stored in `results/` directory (auto-created)

## Integration with E3Gen Model

To connect with the actual E3Gen model:

1. **Install E3Gen** in the parent directory:
   ```bash
   git clone https://github.com/olivia23333/E3Gen
   cd E3Gen
   pip install -r requirements.txt
   ```

2. **Add E3Gen Integration** to `app.py`:
   ```python
   sys.path.insert(0, '../E3Gen')
   from lib.models import AvatarModel
   ```

3. **Implement Generation** in `/generate` route:
   ```python
   @app.route('/generate', methods=['POST'])
   def generate_avatar():
       # Load model
       model = AvatarModel.load_from_checkpoint(checkpoint_path)
       
       # Generate avatar
       result = model.generate(image_path)
       
       # Save results
       return jsonify({'job_id': job_id, 'status': 'completed'})
   ```

## Production Deployment

### Using Gunicorn

```powershell
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Docker

Create `Dockerfile`:
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

Build and run:
```bash
docker build -t e3gen-frontend .
docker run -p 5000:5000 e3gen-frontend
```

## Troubleshooting

**Port 5000 in use?**
- Edit `app.py` line: `app.run(debug=True, host='0.0.0.0', port=5001)`

**Import errors?**
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt` again

**Images not uploading?**
- Check `uploads/` directory exists
- Verify file is PNG/JPG/BMP/TIFF
- Check file size < 50MB

## Next Steps

1. Test the web interface at `http://localhost:5000`
2. Upload a test image
3. Configure checkpoint paths for your E3Gen model
4. Implement the model integration in `app.py`
5. Deploy to production using Gunicorn/Docker

---

For more details, see [README.md](README.md)
