# GitHub Repository Analyzer Agent with Voice

A Python AI agent that analyzes GitHub repositories with voice narration and automatic browser walkthrough.

## Features

- 🎤 Voice narration of repository analysis
- 🌐 Automatic browser opening and scrolling
- 📊 Comprehensive repository overview (stars, forks, language, topics)
- 📖 README content analysis
- 🌲 Repository structure visualization
- 💻 Code file analysis with statistics
- 🔄 Smooth scrolling through repository

## Installation

```bash
pip install -r requirements.txt
```

### Additional Requirements

- Chrome browser installed
- ChromeDriver (will be downloaded automatically by selenium)

## Usage

```bash
python github_agent.py
```

Then enter a GitHub URL when prompted (e.g., `https://github.com/facebook/react`)

## What the Agent Does

1. **Asks for GitHub URL** - Prompts you to enter repository link
2. **Repository Overview** - Shows and speaks:
   - Repository name and description
   - Primary programming language
   - Stars, forks, and open issues
   - Topics/tags
3. **README Analysis** - Reads and displays README content
4. **Structure Analysis** - Shows file/folder structure
5. **Code Analysis** - Analyzes code files with:
   - Line counts
   - Functions and classes
   - Imports and comments
   - Code preview
6. **Browser Walkthrough** - Opens Chrome and slowly scrolls through the repository
7. **Voice Narration** - Speaks each step of the analysis

## Voice Control

The agent uses text-to-speech to narrate:
- Repository overview
- File analysis progress
- Summary statistics
- Walkthrough instructions

## Requirements

- Python 3.7+
- Internet connection
- Chrome browser
- Audio output for voice

## Example

```
🤖 GitHub Repository Analyzer Agent
============================================================

🔗 Enter GitHub repository URL: https://github.com/facebook/react

🔊 Starting analysis of react repository
🎯 REPOSITORY OVERVIEW
🔊 Repository name: react
🔊 Description: The library for web and native user interfaces
🔊 Primary language: JavaScript
🔊 This repository has 230000 stars and 47000 forks
...
```
