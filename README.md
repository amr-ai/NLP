# 🌍 Multilingual Text Preprocessor

A powerful FastAPI-based web application for preprocessing multilingual text (English and Arabic) with advanced NLP techniques. Features a beautiful, responsive web interface and comprehensive text processing capabilities.

## ✨ Features

- **Multilingual Support**: Process both English and Arabic text
- **Advanced NLP Processing**:
  - Text cleaning and normalization
  - Stopword removal
  - Lemmatization and stemming
  - Punctuation removal
  - Number removal
  - Tokenization
- **Beautiful Web Interface**: Modern, responsive UI with dark theme
- **RESTful API**: Well-documented FastAPI endpoints
- **Docker Support**: Easy containerization and deployment
- **Real-time Processing**: Instant text processing with loading states

## 🚀 Quick Start

### Using Docker (Recommended)

1. **Build the Docker image**:
   ```bash
   docker build -t multilingual-nlp .
   ```

2. **Run the container**:
   ```bash
   docker run -p 8000:8000 multilingual-nlp
   ```

3. **Open your browser** and visit `http://localhost:8000`

### Local Development

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd nlp
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   uvicorn src.main:app --reload
   ```

5. **Open your browser** and visit `http://localhost:8000`

## 📖 Usage

### Web Interface

1. **Select Language**: Choose between English 🇺🇸 or Arabic 🇸🇦
2. **Enter Text**: Paste your text in the input area
3. **Configure Options**:
   - Remove Stopwords
   - Lemmatization (English)
   - Stemming (English)
   - Remove Punctuation
   - Remove Numbers
4. **Process Text**: Click the "Process Text" button
5. **View Results**: See original text, processed text, and applied steps
6. **Copy Results**: Use the copy button to copy processed text

### API Usage

The application provides a RESTful API for programmatic access:

#### Endpoint: `POST /api/preprocess`

Process text with specified options.

**Request Body**:
```json
{
  "text": "Your text here",
  "language": "en",  // "en" or "ar"
  "remove_stopwords": true,
  "lemmatize": true,
  "stemming": false,
  "remove_punctuation": true,
  "remove_numbers": true
}
```

**Response**:
```json
{
  "original": "Your text here",
  "processed": "processed text",
  "language": "en",
  "steps_applied": ["clean", "lowercase", "remove_punctuation", "tokenize", "remove_stopwords", "lemmatize"]
}
```

#### Health Check: `GET /api/health`

Returns `{"status": "ok"}`

## 🛠️ Project Structure

```
nlp/
├── src/
│   ├── main.py              # FastAPI application entry point
│   ├── routers/
│   │   ├── preprocess.py    # Text preprocessing endpoints
│   │   └── __init__.py
│   ├── services/
│   │   ├── english_service.py   # English text processing
│   │   ├── arabic_service.py    # Arabic text processing
│   │   └── __init__.py
│   ├── models/
│   │   ├── schemas.py       # Pydantic models
│   │   └── __init__.py
│   ├── config/
│   │   ├── stopwords.py     # Stopwords configuration
│   │   └── __init__.py
│   ├── utils/
│   │   ├── cleaners.py      # Text cleaning utilities
│   │   └── __init__.py
│   └── __init__.py
├── static/
│   ├── index.html           # Main web interface
│   ├── style.css            # Styling
│   └── script.js            # Frontend JavaScript
├── requirements.txt         # Python dependencies
├── Dockerfile              # Docker configuration
├── .dockerignore           # Docker ignore file
└── README.md              # This file
```

## 📋 Requirements

- Python 3.10+
- Docker (optional, for containerized deployment)

### Python Dependencies

- `fastapi==0.110.0` - Web framework
- `uvicorn==0.29.0` - ASGI server
- `nltk==3.8.1` - Natural Language Toolkit
- `pyarabic==0.6.15` - Arabic text processing
- `pydantic==2.6.4` - Data validation

## 🔧 Configuration

The application automatically downloads required NLTK data on startup:
- `stopwords` - Stopword lists
- `punkt` - Sentence tokenizer
- `wordnet` - Lexical database

## 🌐 Supported Languages

### English Processing
- Text cleaning and normalization
- Lowercasing
- Punctuation removal
- Stopword removal
- Lemmatization
- Stemming
- Tokenization

### Arabic Processing
- Tashkeel (diacritic) removal
- Tatweel (elongation) normalization
- Alef normalization
- Stopword removal
- Tokenization

## 🚀 Deployment

### Docker Deployment

1. **Build image**:
   ```bash
   docker build -t nlp-preprocessor .
   ```

2. **Run container**:
   ```bash
   docker run -p 8000:8000 nlp-preprocessor
   ```

3. **Access application** at `http://localhost:8000`

### Production Deployment

For production deployment, consider:

1. **Environment variables** for configuration
2. **Reverse proxy** (nginx) for static file serving
3. **SSL/TLS** certificates
4. **Container orchestration** (Docker Compose, Kubernetes)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) - Modern web framework
- [NLTK](https://www.nltk.org/) - Natural Language Toolkit
- [PyArabic](https://pypi.org/project/PyArabic/) - Arabic text processing
- [Pydantic](https://pydantic-docs.helpmanual.io/) - Data validation

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/your-repo/issues) page
2. Create a new issue with detailed information
3. Contact the maintainers

---

**Made with ❤️ for multilingual text processing**
