# ⚡ Quick Start Guide - Python Code Generator

Get your app running in **5 minutes**!

## 🎯 What You Need

1. **Together AI API Key** - [Get free credits here](https://api.together.xyz/signup)
2. Your app files (already created ✅)

---

## 🚀 Option 1: Run Locally (2 minutes)

### Step 1: Get Your API Key
1. Go to https://api.together.xyz/signup
2. Create account and verify email
3. Go to Settings → API Keys
4. Click "Create new API key"
5. Copy and save your key

### Step 2: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 3: Set API Key
```powershell
# In PowerShell
$env:TOGETHER_API_KEY="paste_your_key_here"
```

### Step 4: Run the App
```powershell
streamlit run app.py
```

Your app will open at `http://localhost:8501` 🎉

---

## 🌐 Option 2: Deploy to Streamlit Cloud (5 minutes)

### Step 1: Upload to GitHub (2 min)
1. Go to [GitHub](https://github.com) and create new repository
   - Name: `python-code-generator`
   - Visibility: **Public**
2. Upload these files:
   - `app.py`
   - `requirements.txt`
   - `README.md`
   - `.gitignore`

### Step 2: Deploy on Streamlit Cloud (3 min)
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Click **"New app"**
4. Configure:
   - Repository: `YOUR_USERNAME/python-code-generator`
   - Branch: `main`
   - Main file: `app.py`
5. Click **"Advanced settings"**
6. In **Secrets**, paste:
   ```toml
   TOGETHER_API_KEY = "your_api_key_here"
   ```
7. Click **"Deploy!"**

**Done!** Your app will be live in 2-3 minutes at:
`https://your-app-name.streamlit.app`

---

## ✅ Quick Test

1. Open your app (local or deployed)
2. Type: "Write a function to reverse a string"
3. Click "🚀 Generate Code"
4. Verify code appears

**Success!** ✨

---

## 🎯 Next Steps

### Test Different Features
- Try different AI models (sidebar)
- Adjust temperature and max tokens
- Use example prompts (sidebar)
- Download generated code

### For Assignment Submission
1. Deploy to Streamlit Cloud
2. Copy your public URL
3. Submit on Canvas

---

## 🆘 Troubleshooting

**"API key not found"**
- Local: Make sure you set the environment variable
- Cloud: Check secrets in Streamlit settings

**"Module not found"**
- Run: `pip install -r requirements.txt`

**App won't start**
- Check you're in the correct directory
- Verify all files are present

---

## 📚 More Help

- See `README.md` for full documentation
- Check `Research/` folder for detailed guides
- Together AI Docs: https://docs.together.ai
- Streamlit Docs: https://docs.streamlit.io

---

**Total Time:** 2-5 minutes  
**Difficulty:** Easy  
**Cost:** Free (with Together AI credits)

Good luck! 🚀
