# YT Shorts Viral Finder 🚀

AI-powered tool to find viral clips from YouTube videos. This project is a standalone port of the original LLM Engineering course tool.

## Features
- Transcripts YouTube videos automatically.
- Analyzes content using OpenAI to find potential viral shorts.

## Setup

1. **Install uv** (if not installed):
   ```powershell
   pip install uv
   ```

2. **Install Dependencies**:
   ```powershell
   uv sync
   ```

3. **Set up Environment Variables**:
   Create a `.env` file in the root directory:
   ```
   OPENAI_API_KEY=your_key_here
   ```

## Usage

Run the tool using `uv run`:

```powershell
uv run src/viral_finder.py
```

No manual activation of virtual environments is required!
