# Setup and Running Instructions

## Prerequisites

1. **Python 3.8+** installed on your system
2. **FFmpeg** installed and available in your system PATH
   - Windows: Download from https://ffmpeg.org/download.html and add to PATH
   - Or use: `choco install ffmpeg` (if you have Chocolatey)
3. **Google Gemini API Key** (for LLM functionality)
   - Get your API key from: https://makersuite.google.com/app/apikey

## Installation Steps

### 1. Install Python Dependencies

**Windows (PowerShell):**
```powershell
py -m pip install -r requirements.txt
```

**Linux/Mac:**
```bash
pip install -r requirements.txt
# or
python3 -m pip install -r requirements.txt
```

**Note:** If you have a CUDA-enabled GPU and want to use it for faster processing, you can install `faiss-gpu` instead of `faiss-cpu`:

```bash
pip install faiss-gpu
```

### 2. Configure API Key

**Create a `.env` file in the project root:**

1. The `.env` file has been created for you. Open it and add your Google Gemini API key:
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```
2. Replace `your_api_key_here` with your actual API key from https://makersuite.google.com/app/apikey

**Important:** The `.env` file is already in `.gitignore` to prevent committing your API key to version control.

**Alternative:** You can also set it as a system environment variable:
- Windows PowerShell: `$env:GOOGLE_API_KEY="your_api_key_here"`
- Linux/Mac: `export GOOGLE_API_KEY="your_api_key_here"`

### 3. Prepare Video Files

You have two options:

#### Option A: Use Existing Video Clips
If you already have video clips in the `clips/` folder, skip to step 4.

#### Option B: Extract Clips from a Full Video
1. Place your input video file (e.g., `surveillance1.mp4`) in the project root directory
2. Edit `utils/load_video_and_extract.py` and update the `input_video` variable if needed
3. Run the extraction script:
   ```powershell
   py utils/load_video_and_extract.py
   ```
   This will create video clips in the `clips/` folder.

### 4. Generate Video Embeddings

Before you can search videos, you need to generate embeddings:

1. **Analyze videos for object detection:**
   ```powershell
   py utils/analyze_video_detect_objects.py
   ```
   This will create `*_analysis.json` files in the `clips/` folder.

2. **Generate embeddings:**
   ```powershell
   py utils/embedding_utils.py
   ```
   This will create `*_embedding.json` files in the `clips/` folder.

3. **Create FAISS index:**
   The FAISS index is automatically created when you run `faiss_db_utils.py`. However, you may need to run it once to ensure the index is properly set up:
   ```powershell
   py -c "import utils.faiss_db_utils as faiss; print('FAISS index ready')"
   ```

## Running the Application

Once everything is set up, run the Streamlit application:

**Windows (PowerShell):**
```powershell
py -m streamlit run app.py
```

**Linux/Mac:**
```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`.

## Usage

1. Enter a text query describing what you're looking for in the videos (e.g., "person walking", "car in parking lot", "security guard")
2. Click the "Search" button
3. The system will:
   - Retrieve relevant video clips using FAISS similarity search
   - Display the matching videos
   - Show LLM-powered analysis and insights

## Troubleshooting

### Issue: "Video file missing" error
- Make sure video files exist in the `clips/` folder
- Check that filenames in `video_filenames.json` match actual files in `clips/`

### Issue: FAISS index errors
- Make sure you've generated embeddings first (step 4)
- Check that `video_embeddings.index` and `video_filenames.json` exist in the project root

### Issue: FFmpeg not found
- Install FFmpeg and ensure it's in your system PATH
- Test by running: `ffmpeg -version` in your terminal

### Issue: API key errors
- Verify your Google Gemini API key is correctly set in `utils/llm_utils.py`
- Make sure the API key is active and has proper permissions

### Issue: CUDA/GPU errors
- If you don't have a GPU, the code will automatically fall back to CPU
- For CPU-only installation, use `faiss-cpu` (already in requirements.txt)

