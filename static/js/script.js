
function showNotification(message, type = 'info') {
    const div = document.createElement('div');
    div.className = `alert alert-${type}`;
    div.innerHTML = `
        ${message}
        <button type="button" class="close" onclick="this.parentElement.style.display='none';">&times;</button>
    `;
    document.body.insertBefore(div, document.body.firstChild);
    
    // Auto-dismiss after 5 seconds
    setTimeout(() => {
        if (div.parentElement) {
            div.remove();
        }
    }, 5000);
}

/**
 * Format file size to human readable format
 */
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

/**
 * Format timestamp to readable date
 */
function formatDate(timestamp) {
    const date = new Date(timestamp * 1000);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString();
}

/**
 * Validate image file
 */
function validateImageFile(file) {
    const allowedTypes = ['image/png', 'image/jpeg', 'image/bmp', 'image/tiff'];
    const maxSize = 50 * 1024 * 1024; // 50MB

    if (!allowedTypes.includes(file.type)) {
        showNotification('Invalid file type. Supported: PNG, JPG, BMP, TIFF', 'error');
        return false;
    }

    if (file.size > maxSize) {
        showNotification('File size exceeds 50MB limit', 'error');
        return false;
    }

    return true;
}

/**
 * Debounce function for input events
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * Make API request with error handling
 */
async function apiRequest(endpoint, options = {}) {
    const defaultOptions = {
        headers: {
            'Content-Type': 'application/json'
        }
    };

    const mergedOptions = { ...defaultOptions, ...options };

    try {
        const response = await fetch(endpoint, mergedOptions);
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'API request failed');
        }

        return data;
    } catch (error) {
        console.error('API Error:', error);
        showNotification('Error: ' + error.message, 'error');
        throw error;
    }
}

/**
 * Download file from server
 */
function downloadFile(url, filename) {
    const a = document.createElement('a');
    a.href = url;
    a.download = filename || 'download';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
}

/**
 * Get query parameters from URL
 */
function getQueryParams() {
    const params = {};
    const queryString = window.location.search.substring(1);
    const pairs = queryString.split('&');

    for (let i = 0; i < pairs.length; i++) {
        const pair = pairs[i].split('=');
        params[decodeURIComponent(pair[0])] = decodeURIComponent(pair[1]);
    }

    return params;
}

// ==================== Image Upload Handler ====================

function setupImageUpload() {
    const uploadArea = document.getElementById('uploadArea');
    const imageInput = document.getElementById('imageInput');
    const previewSection = document.getElementById('previewSection');
    const imagePreview = document.getElementById('imagePreview');
    const generateBtn = document.getElementById('generateBtn');
    const resetBtn = document.getElementById('resetBtn');

    if (!uploadArea) return; // Exit if not on upload page

    let currentImagePath = '';
    let currentFilename = '';

    // Drag and drop handlers
    if (uploadArea) {
        uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadArea.style.borderColor = '#4CAF50';
            uploadArea.style.backgroundColor = '#f0f8f0';
        });

        uploadArea.addEventListener('dragleave', () => {
            uploadArea.style.borderColor = '#ddd';
            uploadArea.style.backgroundColor = 'transparent';
        });

        uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadArea.style.borderColor = '#ddd';
            uploadArea.style.backgroundColor = 'transparent';
            
            const files = e.dataTransfer.files;
            if (files.length > 0 && validateImageFile(files[0])) {
                handleImageUpload(files[0]);
            }
        });
    }

    // File input handler
    if (imageInput) {
        imageInput.addEventListener('change', (e) => {
            if (e.target.files.length > 0 && validateImageFile(e.target.files[0])) {
                handleImageUpload(e.target.files[0]);
            }
        });
    }

    function handleImageUpload(file) {
        const formData = new FormData();
        formData.append('image', file);

        apiRequest('/upload', {
            method: 'POST',
            headers: {}, // Don't set Content-Type for FormData
            body: formData
        })
        .then(data => {
            currentImagePath = data.path;
            currentFilename = data.filename;
            imagePreview.src = data.path;
            uploadArea.style.display = 'none';
            previewSection.style.display = 'block';
            showNotification('Image uploaded successfully!', 'success');
        })
        .catch(error => {
            showNotification('Upload failed: ' + error.message, 'error');
        });
    }

    if (resetBtn) {
        resetBtn.addEventListener('click', () => {
            imageInput.value = '';
            currentImagePath = '';
            currentFilename = '';
            uploadArea.style.display = 'block';
            previewSection.style.display = 'none';
            imagePreview.src = '';
        });
    }

    if (generateBtn) {
        generateBtn.addEventListener('click', () => {
            const checkpoint = document.getElementById('checkpointPath').value;
            const config = document.getElementById('configSelect').value;

            if (!checkpoint) {
                showNotification('Please enter checkpoint path', 'error');
                return;
            }

            if (!currentImagePath) {
                showNotification('Please upload an image first', 'error');
                return;
            }

            startGeneration(currentImagePath, checkpoint, config);
        });
    }

    // Store in window scope for accessibility
    window.currentImagePath = currentImagePath;
    window.currentFilename = currentFilename;
    window.selectFromHistory = selectFromHistory;
}

function selectFromHistory(imagePath, filename) {
    const uploadArea = document.getElementById('uploadArea');
    const previewSection = document.getElementById('previewSection');
    const imagePreview = document.getElementById('imagePreview');

    window.currentImagePath = imagePath;
    window.currentFilename = filename;
    imagePreview.src = imagePath;
    uploadArea.style.display = 'none';
    previewSection.style.display = 'block';
    showNotification('Image selected!', 'success');
}

// ==================== Generation Functions ====================

function startGeneration(imagePath, checkpoint, config) {
    const modal = document.getElementById('processingModal');
    modal.style.display = 'block';

    apiRequest('/generate', {
        method: 'POST',
        body: JSON.stringify({
            image_path: imagePath,
            checkpoint_path: checkpoint,
            config_path: config
        })
    })
    .then(data => {
        if (data.job_id) {
            pollJobStatus(data.job_id, 'Avatar Generation');
        }
    })
    .catch(error => {
        modal.style.display = 'none';
    });
}

function pollJobStatus(jobId, processType, attempts = 0) {
    const maxAttempts = 300; // 5 minutes
    const modal = document.getElementById('processingModal');
    const progressFill = document.getElementById('progressFill');
    const statusMessage = document.getElementById('statusMessage');

    fetch(`/status/${jobId}`)
        .then(response => response.json())
        .then(data => {
            const progress = Math.min((attempts / maxAttempts) * 100, 90);
            if (progressFill) {
                progressFill.style.width = progress + '%';
            }

            if (statusMessage) {
                statusMessage.textContent = `Status: ${data.status}...`;
            }

            if (data.status === 'completed') {
                if (progressFill) progressFill.style.width = '100%';
                if (statusMessage) statusMessage.textContent = processType + ' completed!';
                
                setTimeout(() => {
                    modal.style.display = 'none';
                    showNotification(processType + ' completed successfully!', 'success');
                    window.location.href = '/gallery';
                }, 2000);
            } else if (attempts < maxAttempts) {
                setTimeout(() => pollJobStatus(jobId, processType, attempts + 1), 1000);
            }
        })
        .catch(error => {
            if (statusMessage) {
                statusMessage.textContent = 'Error checking status';
            }
        });
}

// ==================== Initialize on Page Load ====================

document.addEventListener('DOMContentLoaded', () => {
    setupImageUpload();
});

// ==================== Keyboard Shortcuts ====================

document.addEventListener('keydown', (e) => {
    // Ctrl/Cmd + G to go to generate page
    if ((e.ctrlKey || e.metaKey) && e.key === 'g') {
        e.preventDefault();
        window.location.href = '/upload';
    }

    // Ctrl/Cmd + L to go to gallery
    if ((e.ctrlKey || e.metaKey) && e.key === 'l') {
        e.preventDefault();
        window.location.href = '/gallery';
    }
});

// ==================== Export Functions ====================

window.showNotification = showNotification;
window.formatFileSize = formatFileSize;
window.apiRequest = apiRequest;
window.validateImageFile = validateImageFile;
