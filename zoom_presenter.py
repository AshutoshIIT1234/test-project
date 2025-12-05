import time
import pyautogui
import webbrowser
import subprocess
import pyttsx3
from github_agent import GitHubAgent

class ZoomPresenter:
    def __init__(self):
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', 150)
        self.github_agent = GitHubAgent()
        
    def speak(self, text):
        """Text to speech"""
        print(f"🔊 {text}")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()
    
    def open_zoom_meeting(self, meeting_url):
        """Open Zoom meeting in browser"""
        self.speak("Opening Zoom meeting")
        print("\n🎥 Opening Zoom meeting...")
        
        webbrowser.open(meeting_url)
        time.sleep(5)
        
        self.speak("Please join the meeting and click 'Join from Browser' if needed")
        print("⏳ Waiting for you to join the meeting...")
        print("   1. Click 'Join from Browser' if prompted")
        print("   2. Enter your name")
        print("   3. Click 'Join'")
        
        # Wait for user to join
        input("\n✅ Press Enter once you've joined the meeting...")
        
    def start_screen_share(self):
        """Guide user to start screen sharing"""
        self.speak("Now let's start screen sharing")
        print("\n📺 Starting Screen Share...")
        print("=" * 60)
        print("INSTRUCTIONS:")
        print("1. Look for the 'Share Screen' button at the bottom of Zoom")
        print("2. Click on 'Share Screen'")
        print("3. Select 'Entire Screen' or 'Desktop'")
        print("4. Click 'Share' button")
        print("=" * 60)
        
        self.speak("Please click the Share Screen button in Zoom and select your entire screen")
        
        # Wait for user to start sharing
        input("\n✅ Press Enter once you've started screen sharing...")
        
        self.speak("Great! Screen sharing is now active")
        time.sleep(2)
        
    def present_github_repo(self, github_url):
        """Present GitHub repository analysis"""
        self.speak("Now I will present the GitHub repository analysis")
        print("\n" + "=" * 60)
        print("🎬 STARTING PRESENTATION")
        print("=" * 60)
        
        time.sleep(2)
        
        # Call the GitHub agent to analyze and present
        self.github_agent.analyze_repo(github_url)
        
    def end_presentation(self):
        """End the presentation"""
        print("\n" + "=" * 60)
        print("🎬 PRESENTATION COMPLETE")
        print("=" * 60)
        
        self.speak("Presentation complete. Thank you for watching!")
        
        print("\n💡 Tips:")
        print("   - You can now stop screen sharing in Zoom")
        print("   - The browser will remain open for Q&A")
        print("   - Press Ctrl+C to exit this script")

def main():
    presenter = ZoomPresenter()
    
    print("=" * 60)
    print("🎥 ZOOM PRESENTATION AGENT")
    print("=" * 60)
    print("\nThis agent will:")
    print("1. Open Zoom meeting")
    print("2. Guide you to start screen sharing")
    print("3. Present GitHub repository analysis with voice")
    print("=" * 60)
    
    # Get Zoom meeting URL
    meeting_url = input("\n🔗 Enter Zoom meeting URL: ").strip()
    
    if not meeting_url:
        print("❌ No meeting URL provided")
        return
    
    # Get GitHub repository URL
    github_url = input("🔗 Enter GitHub repository URL to present: ").strip()
    
    if not github_url:
        print("❌ No GitHub URL provided")
        return
    
    print("\n" + "=" * 60)
    print("🚀 STARTING ZOOM PRESENTATION")
    print("=" * 60)
    
    # Step 1: Open Zoom meeting
    presenter.open_zoom_meeting(meeting_url)
    
    # Step 2: Start screen sharing
    presenter.start_screen_share()
    
    # Step 3: Present GitHub repository
    presenter.present_github_repo(github_url)
    
    # Step 4: End presentation
    presenter.end_presentation()

if __name__ == "__main__":
    main()
