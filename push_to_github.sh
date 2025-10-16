#!/bin/bash

# Equipment Disposition Analysis - GitHub Push Script
# This script will push your code to GitHub

echo "================================================"
echo "   GitHub Push Script"
echo "================================================"
echo ""

# Check if GitHub username is provided
if [ -z "$1" ]; then
    echo "❌ Error: GitHub username required!"
    echo ""
    echo "Usage: ./push_to_github.sh YOUR_GITHUB_USERNAME"
    echo ""
    echo "Example: ./push_to_github.sh johndoe"
    echo ""
    exit 1
fi

GITHUB_USERNAME=$1
REPO_NAME="equipment-disposition-analysis"
REPO_URL="https://github.com/${GITHUB_USERNAME}/${REPO_NAME}.git"

echo "📋 Configuration:"
echo "   GitHub Username: ${GITHUB_USERNAME}"
echo "   Repository Name: ${REPO_NAME}"
echo "   Repository URL: ${REPO_URL}"
echo ""

# Check if remote already exists
if git remote | grep -q "origin"; then
    echo "⚠️  Remote 'origin' already exists. Removing..."
    git remote remove origin
fi

# Add remote
echo "🔗 Adding remote repository..."
git remote add origin ${REPO_URL}

if [ $? -ne 0 ]; then
    echo "❌ Failed to add remote. Please check your GitHub username."
    exit 1
fi

echo "✅ Remote added successfully!"
echo ""

# Set main branch
echo "🔄 Setting main branch..."
git branch -M main

echo "✅ Branch set to main"
echo ""

# Push to GitHub
echo "🚀 Pushing to GitHub..."
echo "   (You may be prompted for your GitHub password or token)"
echo ""

git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "================================================"
    echo "   ✅ SUCCESS! Your code is on GitHub!"
    echo "================================================"
    echo ""
    echo "🌐 View your repository at:"
    echo "   https://github.com/${GITHUB_USERNAME}/${REPO_NAME}"
    echo ""
    echo "🚀 Deploy to Streamlit Cloud:"
    echo "   1. Go to https://share.streamlit.io"
    echo "   2. Sign in with GitHub"
    echo "   3. Click 'New app'"
    echo "   4. Select: ${GITHUB_USERNAME}/${REPO_NAME}"
    echo "   5. Main file: app.py"
    echo "   6. Click 'Deploy!'"
    echo ""
    echo "Your app will be live at:"
    echo "   https://${GITHUB_USERNAME}-${REPO_NAME}.streamlit.app"
    echo ""
    echo "================================================"
else
    echo ""
    echo "================================================"
    echo "   ❌ Push Failed"
    echo "================================================"
    echo ""
    echo "This usually happens if:"
    echo "1. Repository doesn't exist on GitHub yet"
    echo "2. Authentication failed"
    echo ""
    echo "📝 To fix:"
    echo "1. Create repository on GitHub:"
    echo "   https://github.com/new"
    echo "   Name: ${REPO_NAME}"
    echo "   DO NOT initialize with README"
    echo ""
    echo "2. Then run this script again:"
    echo "   ./push_to_github.sh ${GITHUB_USERNAME}"
    echo ""
fi

