import time
import pyautogui
import webbrowser
import pyttsx3
from github_agent import GitHubAgent

class ZoomAutoPresenter:
    def __init__(self):
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', 150)
        self.github_agent = GitHubAgent()
        pyautogui.FAILSAFE = True  # Move mouse to corner to stop
        
    def speak(self, text):
        """Text to speech"""
        print(f"🔊 {text}")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()
    
    def find_and_click(self, image_name, confidence=0.8, timeout=10):
        """Find and click on screen element"""
        start_time = time.time()
        while time.time() - start_time < timeout:
            try:
                location = pyautogui.locateOnScreen(image_name, confidence=confidence)
                if location:
                    x, y = pyautogui.center(location)
                    pyautogui.click(x, y)
                    return True
            except:
                pass
            time.sleep(0.5)
        return False
    
    def open_zoom_meeting(self, meeting_url):
        """Open Zoom meeting"""
        self.speak("Opening Zoom meeting in browser")
        print("\n🎥 Opening Zoom meeting...")
        
        webbrowser.open(meeting_url)
        time.sleep(8)
        
        self.speak("Waiting for meeting page to load")
        time.sleep(5)
        
    def auto_join_meeting(self, name="Presenter"):
        """Automatically join meeting"""
        self.speak("Attempting to join the meeting")
        print("\n🤖 Auto-joining meeting...")
        
        # Try to click "Join from Browser"
        time.sleep(3)
        pyautogui.press('tab', presses=3)
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(3)
        
        # Enter name
        self.speak(f"Entering name as {name}")
        pyautogui.write(name, interval=0.1)
        time.sleep(1)
        
        # Click Join
        pyautogui.press('tab', presses=2)
        time.sleep(0.5)
        pyautogui.press('enter')
        
        self.speak("Joined the meeting")
        time.sleep(5)
        
    def start_screen_share_auto(self):
        """Automatically start screen sharing using keyboard shortcuts"""
        self.speak("Starting screen share")
        print("\n📺 Starting Screen Share...")
        
        time.sleep(2)
        
        # Zoom shortcut for screen share: Alt+S
        print("🔧 Using keyboard shortcut Alt+S to start screen share...")
        pyautogui.hotkey('alt', 's')
        time.sleep(3)
        
        # Select entire screen (usually first option)
        pyautogui.press('enter')
        time.sleep(2)
        
        # Click Share button
        pyautogui.press('tab')
        time.sleep(0.5)
        pyautogui.press('enter')
        
        self.speak("Screen sharing started successfully")
        time.sleep(3)
        
    def present_github_repo(self, github_url):
        """Present GitHub repository analysis"""
        self.speak("Now presenting the GitHub repository analysis")
        print("\n" + "=" * 60)
        print("🎬 STARTING PRESENTATION")
        print("=" * 60)
        
        time.sleep(2)
        
        # Call the GitHub agent
        self.github_agent.analyze_repo(github_url)
        
    def end_presentation(self):
        """End the presentation"""
        print("\n" + "=" * 60)
        print("🎬 PRESENTATION COMPLETE")
        print("=" * 60)
        
        self.speak("Presentation complete. Thank you everyone!")
        
        print("\n💡 The browser will remain open")
        print("   Press Ctrl+C to exit")

def main():
    presenter = ZoomAutoPresenter()
    
    print("=" * 60)
    print("🎥 ZOOM AUTO PRESENTATION AGENT")
    print("=" * 60)
    print("\n⚠️  IMPORTANT:")
    print("   - Make sure Zoom is installed or you'll use browser version")
    print("   - Keep this window visible during presentation")
    print("   - Move mouse to top-left corner to emergency stop")
    print("=" * 60)
    
    # Get inputs
    meeting_url = input("\n🔗 Enter Zoom meeting URL: ").strip()
    if not meeting_url:
        print("❌ No meeting URL provided")
        return
    
    github_url = input("🔗 Enter GitHub repository URL: ").strip()
    if not github_url:
        print("❌ No GitHub URL provided")
        return
    
    presenter_name = input("👤 Enter your name (default: Presenter): ").strip() or "Presenter"
    
    print("\n" + "=" * 60)
    print("🚀 STARTING AUTOMATED PRESENTATION")
    print("=" * 60)
    print("\n⏰ Starting in 5 seconds...")
    print("   (Move mouse to top-left corner to stop)")
    
    for i in range(5, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    try:
        # Step 1: Open Zoom
        presenter.open_zoom_meeting(meeting_url)
        
        # Step 2: Join meeting
        presenter.auto_join_meeting(presenter_name)
        
        # Step 3: Start screen share
        print("\n⚠️  MANUAL STEP REQUIRED:")
        print("   Please click 'Share Screen' button in Zoom")
        print("   Then select 'Entire Screen' and click 'Share'")
        input("\n✅ Press Enter once screen sharing is active...")
        
        # Step 4: Present repository
        presenter.present_github_repo(github_url)
        
        # Step 5: End
        presenter.end_presentation()
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Presentation stopped by user")
        presenter.speak("Presentation stopped")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        presenter.speak("An error occurred during presentation")

if __name__ == "__main__":
    main()
