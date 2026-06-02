# Natural Language Generator

A modern web application for generating and analyzing natural language text with a beautiful, responsive interface.

## Features

✨ **Text Generation** - Generate contextual text based on your input
📊 **Text Analysis** - Get detailed statistics about your text
🎨 **Beautiful UI** - Modern, responsive design that works on all devices
⚡ **Fast & Efficient** - Instant results with real-time character counting

## Installation

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python app.py
```

### 3. Open in Browser

Navigate to:
```
http://localhost:5000
```

## How to Use

### Generate Text
- Enter any text (greeting, question, or statement)
- Click **Generate Text** button
- The app will create contextual output based on your input

### Analyze Text
- Enter your text
- Click **Analyze Text** button
- View detailed statistics:
  - Character count
  - Word count
  - Sentence count
  - Average word length

### Clear
- Click **Clear** to reset all fields

## Project Structure

```
natural language generator/
├── app.py                 # Flask backend
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main webpage
└── static/
    ├── style.css         # Styling
    └── script.js         # Frontend interactivity
```

## Technologies Used

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Server**: Flask Development Server

## API Endpoints

### POST /generate
Generate contextual text from input.

**Request:**
```json
{
  "text": "Your input text"
}
```

**Response:**
```json
{
  "output": "Generated text here"
}
```

### POST /analyze
Analyze text statistics.

**Request:**
```json
{
  "text": "Your input text"
}
```

**Response:**
```json
{
  "character_count": 20,
  "word_count": 4,
  "sentence_count": 1,
  "average_word_length": 5.0
}
```

## Browser Compatibility

- Chrome/Edge (Latest)
- Firefox (Latest)
- Safari (Latest)

## Future Enhancements

- Integration with advanced NLP models (GPT, BERT, etc.)
- Support for multiple languages
- Custom templates for text generation
- User authentication and history
- Export functionality (PDF, Word)
- API rate limiting

## License

MIT License - Feel free to use this project for personal or commercial purposes.

## Support

For issues or questions, please refer to the Flask documentation at https://flask.palletsprojects.com/
