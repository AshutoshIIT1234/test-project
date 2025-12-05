# Zoom Presentation Agent Setup

## Overview

Ye agent Zoom meeting me automatically join karke GitHub repository ka presentation dega with voice narration.

## Installation

```bash
pip install pyautogui pyttsx3 requests beautifulsoup4 selenium
```

## Do Scripts Hain

### 1. zoom_presenter.py (Manual - Recommended)
Ye script aapko step-by-step guide karega:
- Zoom meeting khulega
- Aap manually join karoge
- Aap manually screen share karoge
- Fir agent presentation dega

**Kaise chalaye:**
```bash
python zoom_presenter.py
```

### 2. zoom_auto_presenter.py (Semi-Automatic)
Ye script kuch steps automatically karega:
- Zoom meeting khulega
- Auto-join karega (browser version)
- Screen share ke liye guide karega
- Presentation dega

**Kaise chalaye:**
```bash
python zoom_auto_presenter.py
```

## Step-by-Step Process

### Manual Method (zoom_presenter.py)

1. **Script chalao:**
   ```bash
   python zoom_presenter.py
   ```

2. **URLs enter karo:**
   - Zoom meeting URL
   - GitHub repository URL

3. **Zoom join karo:**
   - Browser me Zoom khulega
   - "Join from Browser" click karo
   - Apna naam enter karo
   - "Join" click karo
   - Script me Enter press karo

4. **Screen share karo:**
   - Zoom me "Share Screen" button click karo
   - "Entire Screen" select karo
   - "Share" click karo
   - Script me Enter press karo

5. **Presentation shuru:**
   - Agent automatically GitHub repo analyze karega
   - Voice ke sath sab explain karega
   - Browser me scroll karega
   - Participants ko sab dikhega

### Auto Method (zoom_auto_presenter.py)

1. **Script chalao:**
   ```bash
   python zoom_auto_presenter.py
   ```

2. **Details enter karo:**
   - Zoom meeting URL
   - GitHub repository URL
   - Apna naam

3. **Wait karo:**
   - Script automatically meeting join karega
   - Screen share ke liye manual click karna padega
   - Fir presentation automatically chalega

## Features

✅ Zoom meeting automatically open
✅ Voice narration with presentation
✅ GitHub repository overview
✅ Code analysis with statistics
✅ Automatic browser scrolling
✅ Professional presentation flow

## Tips

1. **Pehle test karo:** Ek test meeting me try karo
2. **Audio check karo:** Make sure speakers/mic working hai
3. **Screen share practice:** Pehle manually screen share karna seekho
4. **Stable internet:** Good internet connection chahiye
5. **Close other apps:** Presentation ke time sirf Zoom aur browser khula rakho

## Troubleshooting

**Problem:** Zoom nahi khul raha
- **Solution:** Meeting URL check karo, valid hona chahiye

**Problem:** Voice nahi aa rahi
- **Solution:** `pip install pyttsx3` fir se run karo

**Problem:** Screen share nahi ho raha
- **Solution:** Manually karo, automatic nahi hoga properly

**Problem:** Browser scroll nahi ho raha
- **Solution:** Chrome install karo aur ChromeDriver automatic download hoga

## Example Usage

```bash
# Start the presenter
python zoom_presenter.py

# Enter meeting URL
🔗 Enter Zoom meeting URL: https://zoom.us/j/123456789

# Enter GitHub URL
🔗 Enter GitHub repository URL: https://github.com/facebook/react

# Follow on-screen instructions
# Agent will present automatically!
```

## Requirements

- Python 3.7+
- Chrome browser
- Zoom account (free bhi chalega)
- Internet connection
- Audio output (speakers)
- Microphone (optional, for Q&A)

## Safety

- Emergency stop: Move mouse to top-left corner
- Keyboard interrupt: Press Ctrl+C
- Zoom controls: You can mute/unmute anytime

## Demo Flow

1. 🎥 Zoom meeting opens
2. 👤 You join the meeting
3. 📺 Screen sharing starts
4. 🔊 Agent speaks: "Starting analysis of repository"
5. 🎯 Shows repository overview (stars, forks, etc.)
6. 📖 Reads README
7. 🌲 Shows file structure
8. 💻 Analyzes code files
9. 🌐 Scrolls through repository in browser
10. ✅ Presentation complete!

## Notes

- Presentation duration: ~5-10 minutes depending on repo size
- Voice speed: 150 words per minute (adjustable)
- Browser: Chrome recommended
- Screen resolution: Any (1920x1080 recommended)
