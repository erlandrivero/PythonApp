# 🚀 Complete Deployment Guide

This comprehensive guide walks you through deploying your Python Code Generator application from start to finish.

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Getting Your Together AI API Key](#getting-your-together-ai-api-key)
3. [Setting Up GitHub Repository](#setting-up-github-repository)
4. [Deploying to Streamlit Cloud](#deploying-to-streamlit-cloud)
5. [Testing Your Deployment](#testing-your-deployment)
6. [Troubleshooting](#troubleshooting)
7. [Submission Checklist](#submission-checklist)

---

## Prerequisites

Before you begin, ensure you have:

- **GitHub Account**: [Sign up here](https://github.com/signup) if you don't have one
- **Together AI Account**: [Sign up here](https://api.together.xyz/signup)
- **Streamlit Cloud Account**: [Sign up here](https://share.streamlit.io/signup) (can use GitHub to sign in)
- **Git installed** on your computer: [Download Git](https://git-scm.com/downloads)

---

## Getting Your Together AI API Key

### Step 1: Create Together AI Account

1. Go to [https://api.together.xyz/signup](https://api.together.xyz/signup)
2. Sign up with your email or GitHub account
3. Verify your email address

### Step 2: Get API Key

1. Log in to [https://api.together.xyz](https://api.together.xyz)
2. Navigate to **Settings** → **API Keys**
3. Click **"Create new API key"**
4. Give it a name (e.g., "Streamlit App")
5. **Copy the API key** and save it securely (you won't be able to see it again!)

**Important**: Together AI provides free credits for new users. Check your balance at [https://api.together.xyz/settings/billing](https://api.together.xyz/settings/billing)

---

## Setting Up GitHub Repository

### Option A: Using GitHub Web Interface (Recommended for Beginners)

#### Step 1: Create Repository

1. Log in to [GitHub](https://github.com)
2. Click the **"+"** icon in the top right
3. Select **"New repository"**
4. Configure your repository:
   - **Repository name**: `together-ai-streamlit-app`
   - **Description**: "Python Code Generator using Together AI and Streamlit"
   - **Visibility**: Choose **Public** (required for free Streamlit Cloud)
   - **Initialize**: Do NOT check "Add a README file" (we already have one)
5. Click **"Create repository"**

#### Step 2: Upload Files

1. On your new repository page, click **"uploading an existing file"**
2. Drag and drop these files:
   - `app.py`
   - `requirements.txt`
   - `README.md`
   - `.gitignore`
   - `test_app.py`
   - `TESTING_GUIDE.md`
   - `DEPLOYMENT_GUIDE.md`
   - `WINDSURF_PROMPTS.md`
3. Add commit message: "Initial commit"
4. Click **"Commit changes"**

### Option B: Using Git Command Line (Advanced)

#### Step 1: Initialize Local Repository

Open your terminal and navigate to the project directory:

```bash
cd /path/to/together-ai-streamlit-app

# Initialize git repository
git init

# Add all files
git add .

# Commit files
git commit -m "Initial commit: Python Code Generator with Together AI"
```

#### Step 2: Create GitHub Repository

1. Go to [GitHub](https://github.com) and create a new repository (as in Option A, Step 1)
2. **Do not initialize** with README, .gitignore, or license

#### Step 3: Push to GitHub

```bash
# Add remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/together-ai-streamlit-app.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

**If prompted for credentials:**
- Username: Your GitHub username
- Password: Use a [Personal Access Token](https://github.com/settings/tokens) (not your password)

---

## Deploying to Streamlit Cloud

### Step 1: Sign In to Streamlit Cloud

1. Go to [https://share.streamlit.io](https://share.streamlit.io)
2. Click **"Sign in"**
3. Choose **"Continue with GitHub"**
4. Authorize Streamlit to access your GitHub account

### Step 2: Deploy New App

1. Click **"New app"** button (top right)
2. Fill in the deployment form:

   **Repository:**
   - Select your repository: `YOUR_USERNAME/together-ai-streamlit-app`
   
   **Branch:**
   - Select: `main`
   
   **Main file path:**
   - Enter: `app.py`
   
   **App URL (optional):**
   - Choose a custom URL or use the auto-generated one
   - Example: `your-code-generator.streamlit.app`

3. Click **"Advanced settings"** (important!)

### Step 3: Configure Secrets

In the **Advanced settings** section:

1. Find the **"Secrets"** text area
2. Add your Together AI API key in TOML format:

```toml
TOGETHER_API_KEY = "your_actual_api_key_here"
```

**Important Notes:**
- Replace `your_actual_api_key_here` with your actual API key
- Keep the quotes around the key
- Use the exact variable name `TOGETHER_API_KEY`
- Do NOT commit this to GitHub!

### Step 4: Deploy

1. Review all settings
2. Click **"Deploy!"**
3. Wait 2-5 minutes for deployment to complete

You'll see a build log showing the deployment progress. Once complete, your app will automatically open!

---

## Testing Your Deployment

### Immediate Tests

Once deployed, perform these quick tests:

#### Test 1: App Loads
- ✅ App URL is accessible
- ✅ UI displays correctly
- ✅ No error messages

#### Test 2: Basic Functionality
1. Enter prompt: "Write a function to reverse a string"
2. Click "Generate Code"
3. Verify:
   - ✅ Code generates successfully
   - ✅ Code is displayed with syntax highlighting
   - ✅ Download button appears

#### Test 3: Example Prompts
1. Click any example prompt in sidebar
2. Generate code
3. Verify it works

#### Test 4: Model Selection
1. Try different models from dropdown
2. Verify each generates code

### Cross-Browser Testing

Test your app in:
- ✅ Chrome
- ✅ Firefox
- ✅ Safari
- ✅ Edge

### Mobile Testing

Open the app on your phone to verify mobile responsiveness.

---

## Troubleshooting

### Common Issues and Solutions

#### Issue 1: "TOGETHER_API_KEY not found"

**Symptoms:** Error message about missing API key

**Solutions:**
1. Check secrets are configured in Streamlit Cloud
2. Verify the variable name is exactly `TOGETHER_API_KEY`
3. Ensure there are no extra spaces in the secrets configuration
4. Try redeploying the app

**How to fix:**
1. Go to your app dashboard on Streamlit Cloud
2. Click the **"⋮"** menu → **"Settings"**
3. Go to **"Secrets"**
4. Update your secrets
5. Click **"Save"**
6. App will automatically redeploy

#### Issue 2: "Module not found" errors

**Symptoms:** Import errors for `streamlit` or `together`

**Solutions:**
1. Verify `requirements.txt` is in your repository
2. Check the file contains:
   ```
   streamlit==1.39.0
   together==1.3.4
   ```
3. Ensure the file is named exactly `requirements.txt` (case-sensitive)
4. Redeploy the app

#### Issue 3: App won't deploy / Build fails

**Symptoms:** Deployment stuck or fails with errors

**Solutions:**
1. Check the build logs for specific errors
2. Verify all files are committed to GitHub
3. Ensure `app.py` is in the root directory
4. Check for Python syntax errors in `app.py`
5. Try redeploying from scratch

#### Issue 4: Slow or no response from API

**Symptoms:** Code generation takes too long or times out

**Solutions:**
1. Check Together AI service status: [https://status.together.ai](https://status.together.ai)
2. Verify your API key is valid and has credits
3. Try a different model (Llama 3.1 8B is fastest)
4. Check your Together AI account for rate limits

#### Issue 5: App shows "This app has gone to sleep"

**Symptoms:** App is inactive after not being used

**Solution:**
- This is normal for free Streamlit Cloud apps
- Simply click to wake it up
- It will restart in a few seconds

### Getting Help

If you encounter issues not covered here:

1. **Check Streamlit Community Forum**: [https://discuss.streamlit.io](https://discuss.streamlit.io)
2. **Together AI Documentation**: [https://docs.together.ai](https://docs.together.ai)
3. **GitHub Issues**: Check if others have similar issues
4. **Streamlit Documentation**: [https://docs.streamlit.io](https://docs.streamlit.io)

---

## Submission Checklist

Before submitting your assignment, verify:

### Repository Setup
- [ ] GitHub repository is created and public
- [ ] All required files are committed:
  - [ ] `app.py`
  - [ ] `requirements.txt`
  - [ ] `README.md`
  - [ ] `.gitignore`
  - [ ] `test_app.py` (optional but recommended)
- [ ] Repository has a clear README with description

### Deployment
- [ ] App is deployed on Streamlit Cloud
- [ ] Public URL is accessible
- [ ] API key is configured in secrets (not in code!)
- [ ] No errors on app load

### Functionality
- [ ] Code generation works with basic prompts
- [ ] Example prompts work correctly
- [ ] Model selection dropdown functions
- [ ] Download button works
- [ ] UI is clean and readable

### Testing
- [ ] Tested on at least 2 different browsers
- [ ] Tested 5+ different prompts successfully
- [ ] Verified generated code is valid Python
- [ ] No console errors in browser

### Documentation
- [ ] README.md explains the project
- [ ] README.md includes the deployed URL
- [ ] Instructions are clear for others to use

### Submission
- [ ] Copied the public Streamlit Cloud URL
- [ ] Submitted URL on Canvas
- [ ] Double-checked URL is accessible in incognito/private mode

---

## Example Submission

When you submit on Canvas, your submission should look like this:

```
Deployed App URL: https://your-code-generator.streamlit.app

GitHub Repository: https://github.com/YOUR_USERNAME/together-ai-streamlit-app

Notes:
- All functionality tested and working
- Used Llama 3.1 8B model as default
- Tested with 10+ different prompts
- Responsive design works on mobile
```

---

## Grading Rubric Reference

Ensure your submission meets these criteria:

| Criteria | Points | How to Verify |
|----------|--------|---------------|
| **Successful deployment and working URL** | 3 | URL opens and app loads without errors |
| **Functionality (input generates code)** | 2 | Test multiple prompts and verify code generation |
| **Properly structured GitHub repository** | 2 | All required files present and organized |
| **Clear and readable user interface** | 2 | UI is professional, easy to use, no layout issues |
| **Appropriate API key management** | 1 | API key in secrets, not hardcoded in files |
| **Total** | **10** | |

---

## Post-Submission

After submitting:

1. **Keep the app running**: Don't delete your Streamlit Cloud app until after grading
2. **Monitor usage**: Check your Together AI credits to ensure you don't run out
3. **Share with friends**: Get feedback on your app!
4. **Enhance further**: Consider adding features like:
   - Code execution and testing
   - Multiple language support
   - Code history/favorites
   - Syntax checking
   - Export to GitHub Gist

---

## Additional Resources

### Documentation
- [Streamlit Documentation](https://docs.streamlit.io)
- [Together AI API Docs](https://docs.together.ai)
- [GitHub Guides](https://guides.github.com)

### Tutorials
- [Streamlit Tutorial](https://docs.streamlit.io/library/get-started)
- [Git Tutorial](https://git-scm.com/docs/gittutorial)
- [Markdown Guide](https://www.markdownguide.org)

### Community
- [Streamlit Community Forum](https://discuss.streamlit.io)
- [Together AI Discord](https://discord.gg/together)
- [GitHub Community](https://github.community)

---

## Congratulations! 🎉

You've successfully deployed a production-ready AI application! This is a valuable skill that demonstrates:

- Full-stack development capabilities
- API integration skills
- Cloud deployment experience
- Modern web application development
- AI/ML application development

**Good luck with your assignment!** 🚀

---

**Last Updated:** October 2025  
**Version:** 1.0

