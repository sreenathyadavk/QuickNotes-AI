# QuickNotes AI

Turn chaos into clarity. QuickNotes AI helps you summarize text, extract key points, and ask questions to your documents using a local AI model.

## Features
- **Summarize**: Instantly generate summaries, key points, cheat sheets, and flashcards.
- **Ask Question**: Chat with your content using a local LLM.
- **Local AI**: Powered by Ollama (Llama 3.1) for privacy and speed.

## Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Summarize Mode
![Summarize Result](screenshots/summarize.png)

### Question Mode
![Question Result](screenshots/question.png)

## Prerequisites
1.  **Node.js** (v16+)
2.  **Python** (v3.8+)
3.  **Ollama** installed and running with `llama3.1:8b` model:
    ```bash
    ollama pull llama3.1:8b
    ```

## Installation

1.  **Install Frontend Dependencies**:
    ```bash
    cd frontend
    npm install
    cd ..
    ```

2.  **Install Backend Dependencies**:
    ```bash
    pip install -r backend/requirements.txt
    ```

## Usage

The easiest way to run the app is using the startup script:

```bash
./start.sh
```

This will:
1.  Clean up any conflicting processes.
2.  Start the Python backend on port **8001**.
3.  Start the Vue frontend on port **5173**.

Visit **http://localhost:5173** to use the app.

## Manual Start

**Backend**:
```bash
python3 backend/main.py
```

**Frontend**:
```bash
cd frontend
npm run dev
```
