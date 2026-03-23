# AI Customer Support Chatbot

A lightweight AI-powered customer support chatbot built with Python and Flask. Features a modern, responsive chat interface with real-time responses.

## Features

- 🤖 Intelligent keyword-based response engine
- 💬 Real-time chat interface
- ⚡ Quick reply buttons for common questions
- 🌙 Sleek dark UI with smooth animations
- 📱 Fully responsive design
- 🔌 Ready for OpenAI/Claude API integration

## Tech Stack

- **Backend**: Python, Flask
- **Frontend**: HTML, CSS, JavaScript (vanilla)
- **No external dependencies** beyond Flask

## Getting Started

### Prerequisites
- Python 3.8+

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/ai-chatbot.git
cd ai-chatbot

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

Then open your browser at `http://localhost:5000`

## Extending with AI APIs

To connect a real AI model, replace the `get_ai_response()` function in `app.py` with an API call:

```python
# Example with OpenAI
import openai

def get_ai_response(message):
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": message}]
    )
    return response.choices[0].message.content
```

## License

MIT
