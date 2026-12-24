# Content Calendar Planner
Generates a weekly social media plan using the Gemini API.

## Setup
1. `pip install google-genai python-dotenv streamlit`
2. Create a `.env` file with `GEMINI_API_KEY=your_key`

## Usage
- Web app: `streamlit run app.py`
- Terminal app: `python cli.py`
- Tests: `python evaluate.py`

## Evaluation
First run: 8/9 passed (the long topic gave text over 280 characters).
Fixed by limiting text length in the prompt.

## Known limitations
- Banned-word check matches exact words only.
- Free-tier rate limits and busy servers can cause failures.
- Tests check format, length and banned words, not writing quality.
- AI output varies between runs.
- Regenerating a day does not enforce the length limit.