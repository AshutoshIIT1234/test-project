import time
import pyttsx3
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from github_agent import GitHubAgent
import pyautogui

class ZoomFullAutoPresenter:
    def __init__(self):
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', 150)
        self.github_agent = GitHubAgent()
        self.driver = None
        
    def speak(self, text):
        """Text to speech"""
        print(f"🔊 {text}")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()
    
    def setup_browser(self):
        """Setup Chrome browser with options"""
        chrome_options = Options()
        chrome_options.add_argument("--use-fake-ui-for-media-stream")  # Auto-allow camera/mic
        chrome_options.add_argument("--use-fake-device-for-media-stream")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        chrome_options.add_argument("--start-maximized")
        
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        
    def open_and_join_zoom(self, meeting_url, name="AI Presenter"):
        """Automatically open and join Zoom meeting"""
        self.speak("Opening Zoom meeting")
        print("\n🎥 Opening Zoom meeting...")
        
        self.driver.get(meeting_url)
        time.sleep(5)
        
        try:
            # Click "Join from Browser" button
            self.speak("Clicking join from browser")
            print("🔧 Looking for 'Join from Browser' button...")
            
            # Wait for page to load
            time.sleep(3)
            
            # Try multiple selectors for "Join from Browser"
            join_selectors = [
                "//a[contains(text(), 'Join from Your Browser')]",
                "//a[contains(text(), 'join from your browser')]",
                "//a[contains(@class, 'join-from-browser')]",
                "//button[contains(text(), 'Join from Browser')]",
                "//*[contains(text(), 'browser')]"
            ]
            
            clicked = False
            for selector in join_selectors:
                try:
                    element = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    element.click()
                    clicked = True
                    print("✅ Clicked 'Join from Browser'")
                    break
                except:
                    continue
            
            if not clicked:
                # Try scrolling and clicking
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(2)
                for selector in join_selectors:
                    try:
                        element = self.driver.find_element(By.XPATH, selector)
                        self.driver.execute_script("arguments[0].click();", element)
                        clicked = True
                        print("✅ Clicked 'Join from Browser' using JavaScript")
                        break
                    except:
                        continue
            
            time.sleep(5)
            
            # Enter name
            self.speak(f"Entering name as {name}")
            print(f"📝 Entering name: {name}")
            
            name_selectors = [
                "//input[@id='inputname']",
                "//input[@placeholder='Your Name']",
                "//input[@type='text']",
                "//input[contains(@id, 'name')]"
            ]
            
            for selector in name_selectors:
                try:
                    name_input = WebDriverWait(self.driver, 5).until(
                        EC.presence_of_element_located((By.XPATH, selector))
                    )
                    name_input.clear()
                    name_input.send_keys(name)
                    print("✅ Name entered")
                    break
                except:
                    continue
            
            time.sleep(2)
            
            # Click Join button
            self.speak("Joining the meeting")
            print("🔧 Clicking Join button...")
            
            join_button_selectors = [
                "//button[contains(text(), 'Join')]",
                "//button[@id='joinBtn']",
                "//button[contains(@class, 'join')]",
                "//a[contains(text(), 'Join')]"
            ]
            
            for selector in join_button_selectors:
                try:
                    join_button = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    join_button.click()
                    print("✅ Clicked Join button")
                    break
                except:
                    continue
            
            self.speak("Successfully joined the meeting")
            print("✅ Joined Zoom meeting!")
            time.sleep(8)
            
        except Exception as e:
            print(f"⚠️  Error during join: {e}")
            self.speak("There was an issue joining automatically")
    
    def start_screen_share_auto(self):
        """Automatically start screen sharing using PyAutoGUI"""
        self.speak("Starting screen share")
        print("\n📺 Starting Screen Share...")
        
        time.sleep(3)
        
        try:
            # Method 1: Try keyboard shortcut Alt+S
            print("🔧 Trying keyboard shortcut Alt+S...")
            pyautogui.hotkey('alt', 's')
            time.sleep(3)
            
            # Press Enter to select first screen option
            print("🔧 Selecting entire screen...")
            pyautogui.press('enter')
            time.sleep(2)
            
            # Tab to Share button and press Enter
            print("🔧 Clicking Share button...")
            pyautogui.press('tab')
            time.sleep(0.5)
            pyautogui.press('enter')
            time.sleep(3)
            
            self.speak("Screen sharing started successfully")
            print("✅ Screen sharing active!")
            
        except Exception as e:
            print(f"⚠️  Automatic screen share failed: {e}")
            print("\n📺 MANUAL STEP REQUIRED:")
            print("   Please click 'Share Screen' in Zoom")
            print("   Select 'Entire Screen' and click 'Share'")
            self.speak("Please manually start screen sharing")
            input("\n✅ Press Enter once screen sharing is active...")
    
    def click_share_screen_button(self):
        """Try to click Share Screen button using PyAutoGUI"""
        try:
            # Look for green "Share Screen" button at bottom
            print("🔍 Looking for Share Screen button...")
            
            # Get screen size
            screen_width, screen_height = pyautogui.size()
            
            # Share Screen button is usually at bottom center
            # Try clicking at bottom center area
            bottom_center_x = screen_width // 2
            bottom_y = screen_height - 50
            
            print(f"🔧 Clicking at position ({bottom_center_x}, {bottom_y})...")
            pyautogui.click(bottom_center_x, bottom_y)
            time.sleep(2)
            
            # Now select entire screen (usually first option)
            # Click in the center-left area where screen options appear
            pyautogui.click(screen_width // 3, screen_height // 2)
            time.sleep(1)
            
            # Click Share button (bottom right of dialog)
            share_button_x = screen_width // 2 + 200
            share_button_y = screen_height // 2 + 200
            pyautogui.click(share_button_x, share_button_y)
            
            print("✅ Clicked Share Screen sequence")
            return True
            
        except Exception as e:
            print(f"⚠️  Could not click Share Screen: {e}")
            return False
    
    def present_github_repo(self, github_url):
        """Present GitHub repository analysis"""
        self.speak("Now presenting the GitHub repository analysis")
        print("\n" + "=" * 60)
        print("🎬 STARTING PRESENTATION")
        print("=" * 60)
        
        time.sleep(3)
        
        # Close the Zoom browser tab and open new tab for GitHub
        # Keep Zoom running in background
        self.driver.execute_script("window.open('');")
        self.driver.switch_to.window(self.driver.window_handles[-1])
        
        # Now use the GitHub agent but with our driver
        owner, repo = self.github_agent.get_repo_info(github_url)
        
        if not owner or not repo:
            self.speak("Invalid GitHub URL")
            return
        
        self.speak(f"Starting analysis of {repo} repository")
        
        # Get repository overview
        overview = self.github_agent.generate_repo_overview(owner, repo)
        if overview:
            self.github_agent.display_overview(overview)
        
        # Navigate to GitHub repo
        self.driver.get(github_url)
        time.sleep(3)
        
        # Scroll through README
        self.speak("Now showing the repository page")
        time.sleep(2)
        
        # Smooth scroll
        scroll_pause = 3
        for i in range(5):
            self.driver.execute_script("window.scrollBy(0, 400);")
            time.sleep(scroll_pause)
        
        # Get README
        readme = self.github_agent.fetch_readme(owner, repo)
        if readme:
            self.speak("This repository has a detailed README file")
            time.sleep(2)
        
        # Get structure
        structure = self.github_agent.fetch_repo_structure(owner, repo)
        if structure:
            self.speak("Let me show you the repository structure")
            self.github_agent.display_structure(structure)
            time.sleep(3)
        
        # Analyze code files
        self.speak("Now analyzing the code files")
        code_files = self.github_agent.get_code_files(owner, repo)
        
        all_summaries = []
        if code_files:
            for file_info in code_files[:3]:
                content = self.github_agent.fetch_file_content(owner, repo, file_info['path'])
                if content:
                    summary = self.github_agent.summarize_code(content, file_info['name'])
                    all_summaries.append(summary)
                    
                    self.speak(f"Analyzing {summary['filename']}")
                    print(f"📄 {summary['filename']}")
                    print(f"   Lines: {summary['total_lines']}")
                    print(f"   Functions: {summary['functions']}")
                    print(f"   Classes: {summary['classes']}")
                    time.sleep(3)
            
            if all_summaries:
                self.github_agent.generate_overall_summary(all_summaries)
        
        # Final scroll
        self.speak("Let me show you more of the repository")
        for i in range(3):
            self.driver.execute_script("window.scrollBy(0, 500);")
            time.sleep(2)
        
    def end_presentation(self):
        """End the presentation"""
        print("\n" + "=" * 60)
        print("🎬 PRESENTATION COMPLETE")
        print("=" * 60)
        
        self.speak("Presentation complete. Thank you for watching!")
        
        print("\n💡 Browser will remain open")
        print("   You can manually stop screen sharing in Zoom")
        print("   Press Ctrl+C to exit")
        
    def cleanup(self):
        """Cleanup resources"""
        if self.driver:
            print("\n🧹 Keeping browser open for Q&A...")
            # Don't close driver, keep it open

def main():
    presenter = ZoomFullAutoPresenter()
    
    print("=" * 60)
    print("🤖 ZOOM FULLY AUTOMATED PRESENTER")
    print("=" * 60)
    print("\n✨ This agent will do EVERYTHING automatically:")
    print("   ✅ Open Zoom meeting")
    print("   ✅ Click 'Join from Browser'")
    print("   ✅ Enter your name")
    print("   ✅ Click 'Join'")
    print("   ✅ Start screen sharing")
    print("   ✅ Present GitHub repository with voice")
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
    
    presenter_name = input("👤 Enter your name (default: AI Presenter): ").strip() or "AI Presenter"
    
    print("\n" + "=" * 60)
    print("🚀 STARTING FULLY AUTOMATED PRESENTATION")
    print("=" * 60)
    print("\n⏰ Starting in 5 seconds...")
    print("   (Press Ctrl+C to cancel)")
    
    for i in range(5, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    try:
        # Setup browser
        print("\n🌐 Setting up browser...")
        presenter.setup_browser()
        
        # Step 1: Open and join Zoom
        presenter.open_and_join_zoom(meeting_url, presenter_name)
        
        # Step 2: Start screen sharing
        presenter.start_screen_share_auto()
        
        # Step 3: Present repository
        presenter.present_github_repo(github_url)
        
        # Step 4: End
        presenter.end_presentation()
        
        # Keep browser open
        input("\n⏸️  Press Enter to close browser and exit...")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Presentation stopped by user")
        presenter.speak("Presentation stopped")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        presenter.speak("An error occurred during presentation")
    finally:
        presenter.cleanup()

if __name__ == "__main__":
    main()
