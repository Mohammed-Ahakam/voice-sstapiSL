# 🚀 Darija Transcribe - Startup Edition

**AI-Powered Moroccan Darija Audio Transcription Web App**

Transform your Moroccan Darija audio files into text with intelligent French/English code-switching support!

## ✨ Features

- 🎨 **Premium UI/UX** - Modern gradient design with glassmorphism
- 📤 **Drag & Drop** - Easy audio file upload
- ⚡ **Instant Transcription** - Powered by Gemini 2.5 Flash
- 🌐 **Multi-Language** - Darija (Arabic script) + French/English (Latin)
- 💾 **Export Options** - Copy to clipboard or download as TXT
- 📱 **Fully Responsive** - Works on desktop and mobile

## 🎯 Supported Formats

- MP3 (`.mp3`)
- WAV (`.wav`)
- M4A (`.m4a`)
- MP4 Audio (`.mp4`)
- OGG (`.ogg`)
- WebM (`.webm`)

**Max file size:** 25MB

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Key

Make sure `.env` file contains your Gemini API key:
```
GEMINI_API=your_api_key_here
```

### 3. Run the Server

```bash
python server.py
```

Or with uvicorn:
```bash
uvicorn server:app --reload
```

### 4. Open in Browser

Navigate to: **http://localhost:8501**

## 🎨 How It Works

1. **Upload Audio** - Drag & drop or click to browse
2. **AI Transcription** - Gemini processes your audio
3. **Get Results** - View, copy, or download your transcript

### Example Output

**Input:** Moroccan Darija audio with mixed French

**Output:**
```
السلام عليكم، كيف داير؟ أنا غادي نمشي للمدينة avec mes amis 
باش نشري quelque chose من le magasin الجديد.
```

## 🛠️ Tech Stack

- **Backend:** FastAPI (Python)
- **AI:** Google Gemini 2.5 Flash
- **Frontend:** Vanilla HTML/CSS/JS
- **Styling:** Custom CSS with glassmorphism & animations

## 📁 Project Structure

```
apitranscribe/
├── server.py           # FastAPI backend
├── requirements.txt    # Python dependencies
├── .env               # API configuration
└── static/
    ├── index.html     # Main web interface
    ├── style.css      # Premium styling
    └── app.js         # Client-side logic
```

## 🎯 API Endpoints

### `POST /transcribe`
Upload and transcribe audio file

**Request:** `multipart/form-data` with audio file

**Response:**
```json
{
  "success": true,
  "transcript": "السلام عليكم...",
  "filename": "audio.mp3",
  "format": ".mp3",
  "size_kb": 245.5
}
```

### `GET /health`
Check API status

## 🔒 Privacy

All audio processing happens in real-time. Files are not stored on the server.

## 💡 Use Cases

- Transcribe Moroccan podcasts
- Convert voice notes to text
- Transcribe meeting recordings
- Create subtitles for videos
- Document interviews

## 🚀 Startup Ready

This is a production-ready MVP for a Darija transcription SaaS!

**Potential features to add:**
- User authentication
- Transcription history
- Batch processing
- Real-time streaming transcription
- Payment integration
- API access for developers

---

Built with ❤️ using Gemini AI
