# ⚡ Quick Start Guide

Get your Python Code Generator running in **5 minutes**!

## 🎯 What You'll Need

1. **Together AI API Key** - [Get it here](https://api.together.xyz/signup) (Free credits available!)
2. **GitHub Account** - [Sign up](https://github.com/signup)
3. **Streamlit Cloud Account** - [Sign up](https://share.streamlit.io/signup) (Use GitHub to sign in)

---

## 🚀 3-Step Deployment

### Step 1: Get Your API Key (2 minutes)

1. Go to [https://api.together.xyz/signup](https://api.together.xyz/signup)
2. Create account and verify email
3. Go to **Settings** → **API Keys**
4. Click **"Create new API key"**
5. **Copy and save** your API key somewhere safe

### Step 2: Upload to GitHub (2 minutes)

1. Go to [GitHub](https://github.com) and create new repository
   - Name: `together-ai-streamlit-app`
   - Visibility: **Public**
   - Don't initialize with README
2. Click **"uploading an existing file"**
3. Upload these files from your project folder:
   - `app.py`
   - `requirements.txt`
   - `README.md`
   - `.gitignore`
4. Click **"Commit changes"**

### Step 3: Deploy on Streamlit Cloud (1 minute)

1. Go to [https://share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Click **"New app"**
4. Configure:
   - **Repository**: `YOUR_USERNAME/together-ai-streamlit-app`
   - **Branch**: `main`
   - **Main file**: `app.py`
5. Click **"Advanced settings"**
6. In **Secrets**, add:
   ```toml
   TOGETHER_API_KEY = "your_api_key_here"
   ```
7. Click **"Deploy!"**

**Done!** Your app will be live in 2-3 minutes. 🎉

---

## ✅ Quick Test

Once deployed:

1. Open your app URL
2. Type: "Write a function to reverse a string"
3. Click **"Generate Code"**
4. Verify code appears

If it works, you're ready to submit! 🚀

---

## 📝 Submit Your Assignment

1. Copy your Streamlit app URL
2. Go to Canvas
3. Submit the URL

**Example submission:**
```
https://your-app-name.streamlit.app
```

---

## 🆘 Need Help?

**Common Issues:**

- **"API key not found"**: Check secrets in Streamlit Cloud settings
- **"Module not found"**: Verify `requirements.txt` is uploaded
- **App won't load**: Check build logs in Streamlit Cloud

**Full guides available:**
- See `DEPLOYMENT_GUIDE.md` for detailed instructions
- See `TESTING_GUIDE.md` for comprehensive testing
- See `README.md` for complete documentation

---

## 🎓 Grading Checklist

Before submitting, verify:

- [ ] App URL is public and accessible
- [ ] Code generation works (test 3+ prompts)
- [ ] UI looks clean and professional
- [ ] GitHub repo has all files
- [ ] API key is in secrets (not in code)

**Total time:** ~5 minutes  
**Points:** 10/10 if everything works! 🌟

Good luck! 🚀

