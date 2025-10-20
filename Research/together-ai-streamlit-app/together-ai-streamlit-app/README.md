# 🐍 Python Code Generator with Together AI

A powerful Streamlit application that generates Python code based on natural language descriptions using Together AI's language models.

## 🌟 Features

- **Multiple AI Models**: Choose from Llama 3.1, CodeLlama, and Mixtral models
- **Customizable Parameters**: Adjust temperature and max tokens for fine-tuned results
- **Example Prompts**: Quick-start with pre-built example prompts
- **Code Download**: Export generated code as `.py` files
- **Clean UI**: Modern, responsive interface with syntax highlighting
- **Session Management**: Maintains conversation history during your session

## 🚀 Live Demo

[Your deployed app URL will go here]

## 📋 Prerequisites

- Python 3.8 or higher
- Together AI API key ([Get one here](https://api.together.xyz/))
- GitHub account
- Streamlit Cloud account (optional, for deployment)

## 🛠️ Local Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/together-ai-streamlit-app.git
cd together-ai-streamlit-app
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables

Create a `.streamlit/secrets.toml` file:

```bash
mkdir .streamlit
```

Add your API key to `.streamlit/secrets.toml`:

```toml
TOGETHER_API_KEY = "your_api_key_here"
```

Or export as environment variable:

```bash
# On macOS/Linux
export TOGETHER_API_KEY="your_api_key_here"

# On Windows
set TOGETHER_API_KEY=your_api_key_here
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## ☁️ Deployment to Streamlit Cloud

### Step 1: Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/together-ai-streamlit-app.git
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud

1. Go to [Streamlit Cloud](https://share.streamlit.io/)
2. Click **"New app"**
3. Select your repository: `together-ai-streamlit-app`
4. Set branch to: `main`
5. Set main file path to: `app.py`
6. Click **"Advanced settings"**
7. Add your secret under **"Secrets"**:

```toml
TOGETHER_API_KEY = "your_api_key_here"
```

8. Click **"Deploy"**

Your app will be live in a few minutes!

## 📖 Usage Guide

### Basic Usage

1. **Enter a description** of the Python code you want in the text area
2. **Click "Generate Code"** button
3. **View the generated code** in the right panel
4. **Download** the code using the download button

### Advanced Settings

- **Model Selection**: Choose different AI models based on your needs
  - Llama 3.1 8B: Fast, good for simple tasks
  - Llama 3.1 70B: More powerful, better for complex code
  - CodeLlama 34B: Specialized for code generation
  - Mixtral 8x7B: Balanced performance

- **Temperature**: Controls randomness (0.0 = deterministic, 1.0 = creative)
- **Max Tokens**: Maximum length of generated code

### Example Prompts

Try these example prompts to get started:

- "Write a function to reverse a string"
- "Create a class for a binary search tree with insert and search methods"
- "Write a script to read a CSV file and calculate statistics"
- "Create a decorator for timing function execution"
- "Write a function to validate email addresses using regex"

## 🧪 Testing

Run the test suite to verify functionality:

```bash
# Install testing dependencies
pip install pytest pytest-mock

# Run tests
pytest test_app.py -v
```

## 📁 Project Structure

```
together-ai-streamlit-app/
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── test_app.py            # Test suite
├── .gitignore             # Git ignore rules
├── README.md              # This file
└── .streamlit/
    └── secrets.toml       # Local secrets (not committed)
```

## 🔧 Configuration

### Available Models

| Model | ID | Best For |
|-------|-----|----------|
| Llama 3.1 8B | `meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo` | Fast responses |
| Llama 3.1 70B | `meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo` | Complex tasks |
| CodeLlama 34B | `codellama/CodeLlama-34b-Instruct-hf` | Code-specific |
| Mixtral 8x7B | `mistralai/Mixtral-8x7B-Instruct-v0.1` | Balanced |

### Environment Variables

- `TOGETHER_API_KEY`: Your Together AI API key (required)

## 🐛 Troubleshooting

### API Key Issues

**Error**: "TOGETHER_API_KEY not found in environment variables"

**Solution**: Make sure you've set the API key in Streamlit Cloud secrets or local environment

### Import Errors

**Error**: "ModuleNotFoundError: No module named 'together'"

**Solution**: Install dependencies with `pip install -r requirements.txt`

### Connection Issues

**Error**: "Connection timeout" or "API error"

**Solution**: Check your internet connection and verify API key is valid

## 📚 Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Together AI Documentation](https://docs.together.ai/)
- [Together AI API Reference](https://docs.together.ai/reference)
- [GitHub Guide](https://docs.github.com/en/get-started)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Created for Module 5 Assignment

## 🙏 Acknowledgments

- Together AI for providing the API
- Streamlit for the amazing framework
- The open-source community

---

**Note**: Remember to never commit your API keys to GitHub. Always use environment variables or Streamlit secrets for sensitive information.

