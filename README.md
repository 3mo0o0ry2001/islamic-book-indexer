# 📚 Islamic Book Indexer AI

An end-to-end AI pipeline that digitizes Arabic book indices using Computer Vision and LLMs.
This tool extracts structured data (titles & page numbers) from raw images and creates a searchable database.

## 🚀 Features
- **AI-Powered OCR:** Uses OpenAI GPT-4o-mini for high-accuracy Arabic text extraction.
- **Full-Stack:** Built with **FastAPI** (Backend) and **Streamlit** (Frontend).
- **Smart Search:** Includes fuzzy search to find topics despite spelling variations.
- **Batch Processing:** Scripts to process folders of images automatically.
- **Export:** Download extracted data as Excel sheets instantly.

## 🛠️ Tech Stack
- Python 3.x
- FastAPI
- Streamlit
- OpenAI API (Vision)
- SQLAlchemy (SQLite)
- Pandas & Tenacity

## 📦 Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/islamic-book-indexer.git](https://github.com/YOUR_USERNAME/islamic-book-indexer.git)

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/Scripts/activate  
   pip install -r requirements.txt

3. Set up your environment variables:
   ```bash
   #Create a .env file.
Add your API key: OPENAI_API_KEY=sk-proj-xxxx

4. Run the application:
```bash
#Backend: uvicorn main:app --reload
#Frontend: streamlit run frontend.py