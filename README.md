# LinkedIn Post Generator 🚀

A powerful AI-powered web application that helps you create engaging, professional LinkedIn posts using advanced language models.

## 🌐 Live Demo

**Try it now:** [https://linkedin-post-generator-g8q3.onrender.com](https://linkedin-post-generator-g8q3.onrender.com)

## ✨ Features

- **AI-Powered Content Generation**: Uses Groq's LLaMA model to generate authentic, engaging LinkedIn posts
- **Customizable Inputs**: Tailor your posts based on:
  - Role and purpose
  - Tone (Professional, Casual, Inspirational, etc.)
  - Key highlights and announcements
  - Personal reflections and stories
  - Call-to-action elements
- **Smart Formatting**: Generates posts with compelling hooks and skimmable paragraphs
- **No Fluff**: Avoids overused phrases and maintains a professional yet conversational tone
- **Real-time Generation**: Get your LinkedIn post in seconds

## 🖥️ Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: HTML, CSS, Jinja2 Templates
- **AI Model**: Groq API (LLaMA 3.1)
- **Deployment**: Render

## 🚀 How to Run Locally

### Prerequisites

- Python 3.8 or higher
- A Groq API key ([Get one here](https://console.groq.com/))

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/DhanushPadarthi/linkedin-post-generator.git
   cd linkedin-post-generator
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   
   - **Windows (PowerShell)**:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   
   - **Windows (Command Prompt)**:
     ```cmd
     venv\Scripts\activate.bat
     ```
   
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```bash
   GROQ_API_KEY=your_groq_api_key_here
   ```
   
   Replace `your_groq_api_key_here` with your actual Groq API key.

6. **Run the application**
   ```bash
   uvicorn main:app --reload
   ```

7. **Open your browser**
   
   Navigate to: `http://127.0.0.1:8000`

## 📖 Usage

1. Fill in the form with your post details:
   - Select your role
   - Choose the tone
   - Describe your purpose
   - Add any highlights, insights, or reflections
   
2. Click "Generate Post"

3. Copy the generated LinkedIn post and share it on your profile!

## 📁 Project Structure

```
linkedin-post-generator/
├── main.py                 # FastAPI application
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (not in repo)
├── .env.example           # Environment variables template
├── .gitignore             # Git ignore file
├── Procfile               # Render deployment config
├── render.yaml            # Render service config
├── static/
│   └── style.css          # Styling
└── templates/
    └── index.html         # Main HTML template
```

## 🔒 Security Note

Never commit your `.env` file or API keys to the repository. The `.gitignore` file is configured to exclude sensitive files.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**Dhanush Padarthi**
- GitHub: [@DhanushPadarthi](https://github.com/DhanushPadarthi)

## 🙏 Acknowledgments

- [Groq](https://groq.com/) for providing the AI API
- [FastAPI](https://fastapi.tiangolo.com/) for the amazing framework
- [Render](https://render.com/) for hosting

---

⭐ If you find this project helpful, please consider giving it a star on GitHub!
