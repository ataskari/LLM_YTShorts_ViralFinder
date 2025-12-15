# Step-by-Step Guide: Push to GitHub

## ✅ Pre-Check: Your Project is Ready!

Your project looks good to push:
- ✅ `.gitignore` is properly configured (excludes `.env`, `.venv`, cache files)
- ✅ No sensitive API keys in code (only placeholders)
- ✅ README.md is present
- ✅ All necessary files are in place

---

## Step 1: Initialize Git Repository

Open PowerShell in the project directory and run:

```powershell
cd D:\Hello_World\LLM_YTShorts_ViralFinder
git init
```

---

## Step 2: Configure Git (if not already done)

Set your name and email (only needed once per computer):

```powershell
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

---

## Step 3: Add All Files to Git

```powershell
git add .
```

This will add all files except those in `.gitignore` (like `.venv/`, `.env`, etc.)

---

## Step 4: Create Your First Commit

```powershell
git commit -m "Initial commit: YouTube Viral Finder project"
```

---

## Step 5: Create a GitHub Repository

1. Go to [GitHub.com](https://github.com) and sign in
2. Click the **"+"** icon in the top right → **"New repository"**
3. Fill in:
   - **Repository name**: `LLM_YTShorts_ViralFinder` (or any name you prefer)
   - **Description**: "AI-powered tool to find viral clips from YouTube videos"
   - **Visibility**: Choose Public or Private
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
4. Click **"Create repository"**

---

## Step 6: Connect Local Repository to GitHub

After creating the repository, GitHub will show you commands. Use these:

```powershell
# Add GitHub as remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/LLM_YTShorts_ViralFinder.git

# Rename default branch to main (if needed)
git branch -M main

# Push your code to GitHub
git push -u origin main
```

**Note**: If you're using SSH instead of HTTPS, the URL will look like:
```
git@github.com:YOUR_USERNAME/LLM_YTShorts_ViralFinder.git
```

---

## Step 7: Verify

Go to your GitHub repository page and refresh. You should see all your files!

---

## Troubleshooting

### If you get authentication errors:
- For HTTPS: GitHub may prompt for username/password. Use a **Personal Access Token** instead of password
- To create a token: GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token

### If branch name is different:
```powershell
git branch  # Check current branch name
git branch -M main  # Rename to main if needed
```

### To check remote connection:
```powershell
git remote -v  # Should show your GitHub URL
```

---

## Future Updates

After making changes to your code:

```powershell
git add .
git commit -m "Description of your changes"
git push
```


