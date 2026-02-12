// ====================================
// STATE & CONSTANTS
// ====================================
let currentTranscript = '';
let currentFilename = '';

// ====================================
// DOM ELEMENTS
// ====================================
const uploadArea = document.getElementById('uploadArea');
const uploadCard = document.getElementById('uploadCard');
const fileInput = document.getElementById('fileInput');
const loadingState = document.getElementById('loadingState');
const resultsSection = document.getElementById('resultsSection');
const transcriptBox = document.getElementById('transcriptBox');
const fileBadge = document.getElementById('fileBadge');
const copyBtn = document.getElementById('copyBtn');
const downloadBtn = document.getElementById('downloadBtn');
const newTranscriptBtn = document.getElementById('newTranscriptBtn');
const toast = document.getElementById('toast');

// ====================================
// EVENT LISTENERS
// ====================================

// Click to upload
uploadArea.addEventListener('click', () => {
    fileInput.click();
});

// File selection
fileInput.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (file) {
        handleFile(file);
    }
});

// Drag and drop
uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.classList.add('drag-over');
});

uploadArea.addEventListener('dragleave', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('drag-over');
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('drag-over');

    const file = e.dataTransfer.files[0];
    if (file) {
        handleFile(file);
    }
});

// Action buttons
copyBtn.addEventListener('click', copyToClipboard);
downloadBtn.addEventListener('click', downloadTranscript);
newTranscriptBtn.addEventListener('click', resetApp);

// ====================================
// FILE HANDLING
// ====================================
async function handleFile(file) {
    // Validate file type
    const validExtensions = ['.mp3', '.wav', '.m4a', '.mp4', '.ogg', '.webm'];
    const fileExt = '.' + file.name.split('.').pop().toLowerCase();

    if (!validExtensions.includes(fileExt)) {
        showToast('Invalid file format. Please use: MP3, WAV, M4A, MP4, OGG', 'error');
        return;
    }

    // Validate file size (25MB)
    const maxSize = 25 * 1024 * 1024;
    if (file.size > maxSize) {
        showToast('File too large. Maximum size: 25MB', 'error');
        return;
    }

    if (file.size === 0) {
        showToast('File is empty', 'error');
        return;
    }

    // Show loading state
    uploadArea.style.display = 'none';
    loadingState.style.display = 'block';

    // Upload and transcribe
    await transcribeFile(file);
}

async function transcribeFile(file) {
    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch('/transcribe', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || 'Transcription failed');
        }

        if (data.success) {
            // Store transcript
            currentTranscript = data.transcript;
            currentFilename = data.filename;

            // Display results
            showResults(data);

            showToast('Transcription completed successfully! ✨', 'success');
        } else {
            throw new Error('Transcription failed');
        }

    } catch (error) {
        console.error('Error:', error);
        showToast(error.message || 'An error occurred during transcription', 'error');
        resetApp();
    }
}

// ====================================
// DISPLAY RESULTS
// ====================================
function showResults(data) {
    // Hide upload, show results
    uploadCard.style.display = 'none';
    resultsSection.style.display = 'block';

    // Update file badge
    fileBadge.textContent = `${data.filename} • ${data.size_kb} KB`;

    // Display transcript
    transcriptBox.textContent = data.transcript;

    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// ====================================
// ACTION FUNCTIONS
// ====================================
async function copyToClipboard() {
    try {
        await navigator.clipboard.writeText(currentTranscript);
        showToast('Copied to clipboard! 📋', 'success');

        // Visual feedback
        copyBtn.textContent = '✅ Copied!';
        setTimeout(() => {
            copyBtn.innerHTML = '<span class="btn-icon">📋</span> Copy to Clipboard';
        }, 2000);

    } catch (error) {
        showToast('Failed to copy to clipboard', 'error');
    }
}

function downloadTranscript() {
    // Create text file
    const blob = new Blob([currentTranscript], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);

    // Create download link
    const link = document.createElement('a');
    link.href = url;
    link.download = currentFilename.replace(/\.[^/.]+$/, '') + '_transcript.txt';

    // Trigger download
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);

    // Cleanup
    URL.revokeObjectURL(url);

    showToast('Transcript downloaded! 💾', 'success');
}

function resetApp() {
    // Reset state
    currentTranscript = '';
    currentFilename = '';

    // Reset UI
    uploadCard.style.display = 'block';
    uploadArea.style.display = 'block';
    loadingState.style.display = 'none';
    resultsSection.style.display = 'none';

    // Clear file input
    fileInput.value = '';

    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// ====================================
// TOAST NOTIFICATIONS
// ====================================
function showToast(message, type = 'success') {
    toast.textContent = message;
    toast.className = `toast ${type} show`;

    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// ====================================
// INITIALIZATION
// ====================================
console.log('🎙️ Darija Transcribe App loaded');
console.log('Ready to transcribe audio files!');
