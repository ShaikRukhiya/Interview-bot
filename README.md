# AI Interview Bot

A modern, AI-powered interview preparation platform built with Flask and OpenAI. Practice technical interviews with instant AI feedback, score evaluation, and improvement suggestions.

## Features

- **Fast AI Evaluation**: Get immediate scoring, detailed feedback, and improvement tips for your answers
- **Modern UI**: Polished, responsive glass-morphism design with smooth animations
- **Multiple Topics**: Practice Python, Java, and Data Science interview questions
- **Smart Parsing**: Robust JSON parsing with fallback handling for API responses
- **Error Handling**: Graceful error handling with user-friendly feedback

## Project Structure

```
ai_interview_bot/
├── app.py                 # Flask application with routes
├── evaluator.py          # OpenAI integration & answer evaluation
├── questions.py          # Question database for topics
├── requirements.txt      # Python dependencies
├── static/
│   └── style.css         # Modern glass-morphism styling
├── templates/
│   ├── index.html        # Home/topic selection page
│   ├── interview.html    # Question display & answer form
│   └── result.html       # Score, feedback & improvement display
└── .gitignore            # Git exclusions
```

## Setup & Installation

### 1. Clone or Initialize Repository
```bash
cd ai_interview_bot
git init  # if starting fresh
```

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure OpenAI API Key
Set your OpenAI API key as an environment variable:

**Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY="your-api-key-here"
```

**Windows (Command Prompt):**
```cmd
set OPENAI_API_KEY=your-api-key-here
```

**macOS/Linux:**
```bash
export OPENAI_API_KEY="your-api-key-here"
```

Or create a `.env` file in the project root:
```
OPENAI_API_KEY=your-api-key-here
```

### 5. Run the Application
```bash
python app.py
```

Visit `http://localhost:5000` in your browser.

## How It Works

1. **Select Topic**: Choose Python, Java, or Data Science from the home page
2. **Read Question**: View the interview question presented to you
3. **Answer**: Type your comprehensive response in the textarea
4. **Get Feedback**: Receive AI-generated scoring, feedback, and improvement suggestions
5. **Practice More**: Return to home and practice additional questions

## API Integration

The app uses OpenAI's `gpt-4.1-mini` model for evaluation. Each evaluation includes:
- **Score**: Numerical rating out of 10
- **Feedback**: Detailed analysis of your answer
- **Improvement**: Specific suggestions for better responses

## Code Highlights

### Error Handling
```python
try:
    result = evaluate_answer(answer, question)
    # Process result safely
except Exception as error:
    # Gracefully handle failures
    feedback = "Unable to evaluate your answer right now."
```

### Smart Response Parsing
```python
def parse_response(text):
    # Attempt JSON parsing
    # Fall back to regex extraction if needed
    # Return structured data regardless
```

### Environment Configuration
```python
def get_openai_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY environment variable required")
    return OpenAI(api_key=api_key)
```

## UI/UX Design

The interface uses modern design principles:
- **Glass Morphism**: Semi-transparent cards with backdrop blur
- **Gradient Accents**: Blue-purple gradient buttons and backgrounds
- **Responsive Layout**: Adapts seamlessly to mobile and desktop
- **Smooth Animations**: Subtle transitions on hover and focus
- **Clear Typography**: Readable hierarchy with proper contrast

## Git Integration

The project is fully version-controlled with git:
```bash
git log --oneline              # View commit history
git status                     # Check working tree status
git add .                      # Stage changes
git commit -m "Your message"   # Create commits
```

## Troubleshooting

### OpenAI API Key Error
```
openai.OpenAIError: The api_key client option must be set...
```
**Solution**: Ensure `OPENAI_API_KEY` environment variable is set before running the app.

### Page Not Found (404)
Make sure the Flask development server is running and templates folder structure is correct.

### Evaluation Timeout
OpenAI API calls can occasionally be slow. Allow up to 30 seconds for response.

## Next Steps & Improvements

- [ ] Add more question topics (System Design, Databases, etc.)
- [ ] Implement user authentication & progress tracking
- [ ] Add question history and performance analytics
- [ ] Support for video responses and real-time evaluation
- [ ] Export evaluation reports as PDF
- [ ] Add difficulty levels for questions
- [ ] Implement spaced repetition for learning optimization

## Technologies Used

- **Backend**: Flask 3.0.0
- **AI**: OpenAI GPT-4 Mini API
- **Frontend**: HTML5, CSS3 (Glass Morphism)
- **Language**: Python 3.8+
- **Version Control**: Git

## License

This project is provided as-is for educational and practice purposes.

## Support

For issues or questions about the AI Interview Bot, ensure:
1. Your OpenAI API key is valid and has sufficient credits
2. Flask is properly installed: `pip install Flask==3.0.0`
3. Python version is 3.8 or higher: `python --version`

---

**Built with modern design principles and AI-powered feedback.**
