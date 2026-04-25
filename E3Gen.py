from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import os
import json
from datetime import datetime
from pathlib import Path
import subprocess
import numpy as np
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app)

app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp', 'tiff'}
OUTPUT_FOLDER = 'results'

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_upload_history():
    uploads = []
    if os.path.exists(app.config['UPLOAD_FOLDER']):
        for file in os.listdir(app.config['UPLOAD_FOLDER']):
            if allowed_file(file):
                uploads.append({
                    'filename': file,
                    'path': f"/uploads/{file}",
                    'timestamp': os.path.getmtime(os.path.join(app.config['UPLOAD_FOLDER'], file))
                })
    return sorted(uploads, key=lambda x: x['timestamp'], reverse=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Allowed: PNG, JPG, BMP, TIFF'}), 400
        
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
            filename = secure_filename(timestamp + file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            return jsonify({
                'success': True,
                'filename': filename,
                'path': f'/uploads/{filename}',
                'message': 'Image uploaded successfully'
            })
        except Exception as e:
            return jsonify({'error': f'Upload failed: {str(e)}'}), 500
    
    return render_template('upload.html', history=get_upload_history())

@app.route('/generate', methods=['POST'])
def generate_avatar():
    try:
        data = request.get_json()
        image_path = data.get('image_path')
        config_path = data.get('config_path', 'configs/ssdnerf_avatar_uncond_thuman_conv_16bit.py')
        checkpoint_path = data.get('checkpoint_path')
        
        if not image_path or not checkpoint_path:
            return jsonify({'error': 'Missing required parameters'}), 400
        
        full_image_path = os.path.join(app.config['UPLOAD_FOLDER'], os.path.basename(image_path))
        if not os.path.exists(full_image_path):
            return jsonify({'error': 'Image not found'}), 404
        
        job_id = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_dir = os.path.join(OUTPUT_FOLDER, job_id)
        os.makedirs(output_dir, exist_ok=True)
        
        return jsonify({
            'job_id': job_id,
            'status': 'queued',
            'image_path': image_path,
            'message': 'Avatar generation queued. This may take several minutes.'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/novel-view', methods=['POST'])
def novel_view_synthesis():
    try:
        data = request.get_json()
        checkpoint_path = data.get('checkpoint_path')
        config_path = data.get('config_path', 'configs/ssdnerf_avatar_uncond_thuman_conv_16bit.py')
        
        if not checkpoint_path:
            return jsonify({'error': 'Checkpoint path required'}), 400
        
        job_id = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_dir = os.path.join(OUTPUT_FOLDER, job_id)
        os.makedirs(output_dir, exist_ok=True)
        
        return jsonify({
            'job_id': job_id,
            'status': 'queued',
            'message': 'Novel view synthesis queued (36 views will be generated)'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/attribute-transfer', methods=['POST'])
def attribute_transfer():
    try:
        data = request.get_json()
        checkpoint_path = data.get('checkpoint_path')
        upper_cloth = data.get('upper_cloth')
        pants = data.get('pants')
        
        if not checkpoint_path:
            return jsonify({'error': 'Checkpoint path required'}), 400
        
        job_id = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_dir = os.path.join(OUTPUT_FOLDER, job_id)
        os.makedirs(output_dir, exist_ok=True)
        
        return jsonify({
            'job_id': job_id,
            'status': 'queued',
            'attributes': {
                'upper_cloth': upper_cloth,
                'pants': pants
            },
            'message': 'Attribute transfer queued'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/edit', methods=['POST'])
def edit_texture():
    try:
        data = request.get_json()
        checkpoint_path = data.get('checkpoint_path')
        edit_region = data.get('edit_region')
        edit_mask = data.get('edit_mask')
        
        if not checkpoint_path:
            return jsonify({'error': 'Checkpoint path required'}), 400
        
        job_id = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_dir = os.path.join(OUTPUT_FOLDER, job_id)
        os.makedirs(output_dir, exist_ok=True)
        
        return jsonify({
            'job_id': job_id,
            'status': 'queued',
            'edit_region': edit_region,
            'message': 'Texture editing queued'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/status/<job_id>', methods=['GET'])
def get_job_status(job_id):
    try:
        output_dir = os.path.join(OUTPUT_FOLDER, job_id)
        
        if not os.path.exists(output_dir):
            return jsonify({'status': 'not_found'}), 404
        
        status_file = os.path.join(output_dir, 'status.json')
        if os.path.exists(status_file):
            with open(status_file, 'r') as f:
                status_data = json.load(f)
            return jsonify(status_data)
        
        output_files = os.listdir(output_dir)
        
        return jsonify({
            'job_id': job_id,
            'status': 'processing',
            'files_generated': len(output_files)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/results', methods=['GET'])
def results():
    job_ids = []
    if os.path.exists(OUTPUT_FOLDER):
        job_ids = [d for d in os.listdir(OUTPUT_FOLDER) 
                   if os.path.isdir(os.path.join(OUTPUT_FOLDER, d))]
        job_ids.sort(reverse=True)
    
    return render_template('results.html', job_ids=job_ids[:10])

@app.route('/gallery', methods=['GET'])
def gallery():
    results_data = []
    
    if os.path.exists(OUTPUT_FOLDER):
        for job_id in os.listdir(OUTPUT_FOLDER):
            job_path = os.path.join(OUTPUT_FOLDER, job_id)
            if os.path.isdir(job_path):
                files = os.listdir(job_path)
                result_images = [f for f in files if f.endswith(('.png', '.jpg', '.jpeg'))]
                
                if result_images:
                    results_data.append({
                        'job_id': job_id,
                        'images': result_images[:6],
                        'count': len(result_images),
                        'path': f'/results/{job_id}'
                    })
    
    return render_template('gallery.html', results=results_data[:20])

@app.route('/api/config', methods=['GET'])
def get_config():
    return jsonify({
        'configs': [
            'configs/ssdnerf_avatar_uncond_thuman_conv_16bit.py'
        ],
        'sample_checkpoints': [
            'work_dirs/avatar_model.pth'
        ]
    })

@app.route('/docs', methods=['GET'])
def documentation():
    return render_template('docs.html')

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(e):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
