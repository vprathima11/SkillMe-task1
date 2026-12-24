# Caption Generator

A small Python app that writes Instagram captions for any topic using Google's Gemini API.

## Setup

1. Get a free API key from https://aistudio.google.com/apikey
2. Install the libraries:

   ```
   pip install google-genai python-dotenv
   ```

3. Create a file named `.env` in the project folder:

   ```
   GEMINI_API_KEY=your_key_here
   ```

## How to run

```
python app.py
```

Type a topic to get 3 captions. Type `quit` to exit.