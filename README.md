# 🎥 Multimodal Video Search with LLM Validation

A comprehensive video surveillance search and retrieval system that combines **CLIP embeddings**, **FAISS similarity search**, and **Google Gemini 3.0** LLM to provide intelligent, context-aware video search capabilities.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## ✨ Features

- 🔍 **Semantic Video Search**: Search videos using natural language queries
- 🧠 **Multimodal Embeddings**: Combines visual (CLIP) and semantic (sentence transformers) embeddings
- ⚡ **Fast Retrieval**: FAISS-powered similarity search for efficient video retrieval
- 🤖 **AI-Powered Analysis**: Google Gemini 3.0 provides contextual analysis and threat assessment
- 🎯 **Object Detection**: YOLOv3-based object detection for enhanced video understanding
- 🎨 **User-Friendly UI**: Streamlit-based web interface for easy interaction

## 🏗️ Architecture

### System Components

1. **Video Processing Pipeline**
   - Extracts video clips from full-length videos
   - Detects objects using YOLOv3
   - Extracts keyframes for efficient processing

2. **Embedding Generation**
   - **Visual Embeddings**: CLIP (Contrastive Language-Image Pre-training) for visual semantics
   - **Semantic Embeddings**: Sentence transformers for textual context
   - **Multimodal Fusion**: Combines both embeddings for comprehensive representation

3. **Search & Retrieval**
   - FAISS index for fast similarity search
   - Text-to-embedding conversion using CLIP
   - Top-k video retrieval based on query similarity

4. **LLM Analysis**
   - Google Gemini 3.0 Pro for video analysis
   - Structured output with:
     - Summary of Events
     - Behavioral Patterns
     - Alerts & Notifications
     - Identifications & Profiles
     - Potential Threat Assessment

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- FFmpeg (for video processing)
- Google Gemini API Key ([Get one here](https://makersuite.google.com/app/apikey))

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd videosurveillance-main
   ```

2. **Install dependencies**
   ```powershell
   # Windows
   py -m pip install -r requirements.txt
   
   # Linux/Mac
   pip install -r requirements.txt
   ```

3. **Configure API Key**
   - Open `.env` file in the project root
   - Add your Google Gemini API key:
     ```
     GOOGLE_API_KEY=your_api_key_here
     ```

4. **Prepare Videos**
   - Option A: Place video clips directly in the `clips/` folder
   - Option B: Extract clips from a full video:
     ```powershell
     py utils/load_video_and_extract.py
     ```

5. **Generate Embeddings**
   ```powershell
   # Step 1: Analyze videos for object detection
   py utils/analyze_video_detect_objects.py
   
   # Step 2: Generate embeddings
   py utils/embedding_utils.py
   ```

6. **Run the Application**
   ```powershell
   # Windows
   py -m streamlit run app.py
   
   # Linux/Mac
   streamlit run app.py
   ```

The application will open at `http://localhost:8501`

📖 **For detailed setup instructions, see [SETUP.md](SETUP.md)**

## 💻 Usage

1. **Enter a search query** in natural language:
   - "person walking in parking lot"
   - "car entering the building"
   - "security guard patrolling"
   - "suspicious activity near entrance"

2. **Click "Search"** to retrieve relevant video clips

3. **View Results**:
   - Matching video clips are displayed
   - AI-powered analysis provides insights and threat assessment

## 📁 Project Structure

```
videosurveillance-main/
├── app.py                          # Streamlit main application
├── .env                            # Environment variables (API keys)
├── requirements.txt                # Python dependencies
├── video_embeddings.index          # FAISS index (generated)
├── video_filenames.json            # Video filename mapping (generated)
├── clips/                          # Video clips directory
│   ├── clip_0.mp4
│   ├── clip_0_analysis.json
│   └── clip_0_embedding.json
└── utils/
    ├── analyze_video_detect_objects.py  # YOLOv3 object detection
    ├── embedding_utils.py               # CLIP & sentence transformer embeddings
    ├── faiss_db_utils.py               # FAISS indexing and search
    ├── llm_utils.py                    # Google Gemini 3.0 integration
    └── load_video_and_extract.py       # Video clip extraction
```

## 🔧 Technical Details

### Dependencies

- **Streamlit**: Web interface
- **PyTorch**: Deep learning framework
- **Transformers**: CLIP model and processors
- **Sentence Transformers**: Semantic embeddings
- **FAISS**: Efficient similarity search
- **OpenCV**: Video processing and YOLOv3
- **Google Generative AI**: Gemini 3.0 API
- **Python-dotenv**: Environment variable management

### Models Used

- **CLIP**: `openai/clip-vit-base-patch32` for visual embeddings
- **Sentence Transformers**: `all-MiniLM-L6-v2` for semantic embeddings
- **YOLOv3**: Object detection in video frames
- **Google Gemini**: `gemini-3-pro-preview` for LLM analysis

### Performance

- **Embedding Dimension**: 512 (visual) + 384 (semantic) = 896 combined
- **FAISS Index**: Flat L2 distance for nearest neighbor search
- **GPU Support**: Optional CUDA acceleration for faster processing

## 🛠️ Configuration

### Environment Variables

Create a `.env` file with:
```env
GOOGLE_API_KEY=your_api_key_here
```

### Model Selection

Edit `utils/llm_utils.py` to change the Gemini model:
```python
response = client.models.generate_content(
    model="gemini-3-pro-preview",  # Options: gemini-3-pro, gemini-2.5-flash, etc.
    contents=contents
)
```

### GPU Support

For GPU acceleration, install `faiss-gpu`:
```bash
pip install faiss-gpu
```

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| API key errors | Verify `GOOGLE_API_KEY` is set in `.env` file |
| Video file missing | Ensure video clips exist in `clips/` folder |
| FAISS index errors | Run embedding generation scripts first |
| FFmpeg not found | Install FFmpeg and add to system PATH |
| Import errors | Install all dependencies: `pip install -r requirements.txt` |

For more troubleshooting help, see [SETUP.md](SETUP.md#troubleshooting)

## 📝 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- OpenAI for CLIP model
- Facebook AI Research for FAISS
- Google for Gemini 3.0 API
- Streamlit for the web framework
- YOLOv3 for object detection

## 📚 References

- [CLIP Paper](https://arxiv.org/abs/2103.00020)
- [FAISS Documentation](https://github.com/facebookresearch/faiss)
- [Google Gemini API](https://ai.google.dev/)
- [Streamlit Documentation](https://docs.streamlit.io/)

---

**Made with ❤️ for intelligent video surveillance and analysis**
