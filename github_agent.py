import webbrowser
import time
import requests
from bs4 import BeautifulSoup
import re
import pyttsx3
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class GitHubAgent:
    def __init__(self):
        self.repo_url = None
        self.api_base = "https://api.github.com/repos"
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', 150)  # Speed of speech
        self.driver = None
        
    def get_repo_info(self, github_url):
        """Extract owner and repo name from GitHub URL"""
        pattern = r"github\.com/([^/]+)/([^/]+)"
        match = re.search(pattern, github_url)
        if match:
            return match.group(1), match.group(2).replace('.git', '')
        return None, None
    
    def fetch_readme(self, owner, repo):
        """Fetch README content from GitHub API"""
        url = f"{self.api_base}/{owner}/{repo}/readme"
        headers = {"Accept": "application/vnd.github.v3.raw"}
        
        try:
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                return response.text
            return None
        except Exception as e:
            print(f"Error fetching README: {e}")
            return None
    
    def fetch_repo_structure(self, owner, repo, path=""):
        """Fetch repository structure from GitHub API"""
        url = f"{self.api_base}/{owner}/{repo}/contents/{path}"
        
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            return []
        except Exception as e:
            print(f"Error fetching structure: {e}")
            return []
    
    def display_structure(self, items, indent=0):
        """Display repository structure"""
        for item in items:
            icon = "📁" if item['type'] == 'dir' else "📄"
            print("  " * indent + f"{icon} {item['name']}")
            
            if item['type'] == 'dir' and indent < 2:  # Limit depth
                owner, repo = self.get_repo_info(self.repo_url)
                sub_items = self.fetch_repo_structure(owner, repo, item['path'])
                if sub_items:
                    self.display_structure(sub_items, indent + 1)
    
    def get_code_files(self, owner, repo, path="", max_files=10):
        """Fetch code files from repository"""
        contents = self.fetch_repo_structure(owner, repo, path)
        code_files = []
        
        for item in contents:
            if len(code_files) >= max_files:
                break
                
            if item['type'] == 'file':
                # Check if it's a code file
                code_extensions = ['.py', '.js', '.java', '.cpp', '.c', '.go', '.rs', '.ts', '.jsx', '.tsx']
                if any(item['name'].endswith(ext) for ext in code_extensions):
                    code_files.append(item)
        
        return code_files
    
    def fetch_file_content(self, owner, repo, file_path):
        """Fetch content of a specific file"""
        url = f"{self.api_base}/{owner}/{repo}/contents/{file_path}"
        headers = {"Accept": "application/vnd.github.v3.raw"}
        
        try:
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                return response.text
            return None
        except Exception as e:
            return None
    
    def summarize_code(self, code, filename):
        """Generate a simple summary of code file"""
        lines = code.split('\n')
        total_lines = len(lines)
        non_empty_lines = len([l for l in lines if l.strip()])
        
        # Count functions/classes
        functions = len([l for l in lines if 'def ' in l or 'function ' in l])
        classes = len([l for l in lines if 'class ' in l])
        imports = len([l for l in lines if 'import ' in l or 'from ' in l or 'require(' in l])
        
        # Count comments
        comments = len([l for l in lines if l.strip().startswith('#') or l.strip().startswith('//') or l.strip().startswith('/*')])
        
        # Extract first few lines as preview
        preview_lines = [l for l in lines[:10] if l.strip() and not l.strip().startswith('#') and not l.strip().startswith('//')]
        preview = '\n'.join(preview_lines[:3]) if preview_lines else "No preview available"
        
        summary = {
            'filename': filename,
            'total_lines': total_lines,
            'code_lines': non_empty_lines,
            'functions': functions,
            'classes': classes,
            'imports': imports,
            'comments': comments,
            'preview': preview
        }
        
        return summary
    
    def speak(self, text):
        """Text to speech function"""
        print(f"🔊 {text}")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()
    
    def generate_repo_overview(self, owner, repo):
        """Generate a comprehensive overview of the repository"""
        url = f"{self.api_base}/{owner}/{repo}"
        
        try:
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                
                overview = {
                    'name': data.get('name', 'Unknown'),
                    'description': data.get('description', 'No description'),
                    'language': data.get('language', 'Not specified'),
                    'stars': data.get('stargazers_count', 0),
                    'forks': data.get('forks_count', 0),
                    'open_issues': data.get('open_issues_count', 0),
                    'created_at': data.get('created_at', ''),
                    'updated_at': data.get('updated_at', ''),
                    'topics': data.get('topics', [])
                }
                
                return overview
        except Exception as e:
            print(f"Error fetching overview: {e}")
        
        return None
    
    def display_overview(self, overview):
        """Display repository overview with voice"""
        print("\n" + "=" * 60)
        print("🎯 REPOSITORY OVERVIEW")
        print("=" * 60)
        
        self.speak(f"Repository name: {overview['name']}")
        print(f"📦 Name: {overview['name']}")
        time.sleep(1)
        
        if overview['description']:
            self.speak(f"Description: {overview['description']}")
            print(f"📝 Description: {overview['description']}")
            time.sleep(2)
        
        self.speak(f"Primary language: {overview['language']}")
        print(f"💻 Language: {overview['language']}")
        time.sleep(1)
        
        self.speak(f"This repository has {overview['stars']} stars and {overview['forks']} forks")
        print(f"⭐ Stars: {overview['stars']}")
        print(f"🔱 Forks: {overview['forks']}")
        print(f"🐛 Open Issues: {overview['open_issues']}")
        time.sleep(2)
        
        if overview['topics']:
            topics_text = ", ".join(overview['topics'][:3])
            self.speak(f"Topics include: {topics_text}")
            print(f"🏷️  Topics: {', '.join(overview['topics'])}")
            time.sleep(2)
        
        print("=" * 60)
    
    def generate_overall_summary(self, all_summaries):
        """Generate overall repository code summary"""
        total_files = len(all_summaries)
        total_lines = sum(s['total_lines'] for s in all_summaries)
        total_functions = sum(s['functions'] for s in all_summaries)
        total_classes = sum(s['classes'] for s in all_summaries)
        total_imports = sum(s['imports'] for s in all_summaries)
        
        print("\n" + "=" * 60)
        print("📋 OVERALL REPOSITORY SUMMARY")
        print("=" * 60)
        
        self.speak(f"I analyzed {total_files} files with a total of {total_lines} lines of code")
        print(f"Total Files Analyzed: {total_files}")
        print(f"Total Lines of Code: {total_lines}")
        time.sleep(2)
        
        self.speak(f"Found {total_functions} functions and {total_classes} classes")
        print(f"Total Functions: {total_functions}")
        print(f"Total Classes: {total_classes}")
        print(f"Total Imports: {total_imports}")
        time.sleep(2)
        
        if total_files > 0:
            avg_lines = total_lines // total_files
            print(f"Average Lines per File: {avg_lines}")
        
        print("=" * 60)
    
    def scroll_through_repo(self, github_url):
        """Open browser and slowly scroll through repository"""
        try:
            self.speak("Opening repository in browser for walkthrough")
            
            # Initialize Chrome driver
            self.driver = webdriver.Chrome()
            self.driver.maximize_window()
            self.driver.get(github_url)
            
            time.sleep(3)
            
            self.speak("Starting repository walkthrough")
            
            # Scroll slowly through the page
            scroll_pause = 3
            screen_height = self.driver.execute_script("return window.innerHeight")
            
            for i in range(5):  # Scroll 5 times
                self.driver.execute_script(f"window.scrollBy(0, {screen_height * 0.5});")
                time.sleep(scroll_pause)
            
            self.speak("Walkthrough complete. Browser will remain open for your review")
            
        except Exception as e:
            print(f"Error during browser walkthrough: {e}")
            self.speak("Could not complete browser walkthrough")
    
    def analyze_repo(self, github_url):
        """Main function to analyze repository"""
        self.repo_url = github_url
        owner, repo = self.get_repo_info(github_url)
        
        if not owner or not repo:
            print("❌ Invalid GitHub URL")
            self.speak("Invalid GitHub URL provided")
            return
        
        print(f"\n🔍 Analyzing repository: {owner}/{repo}")
        print("=" * 60)
        
        self.speak(f"Starting analysis of {repo} repository")
        time.sleep(1)
        
        # Get and display repository overview
        overview = self.generate_repo_overview(owner, repo)
        if overview:
            self.display_overview(overview)
        
        time.sleep(2)
        
        # Fetch and display README
        print(f"\n📖 README Content:")
        print("-" * 60)
        self.speak("Now reading the README file")
        readme = self.fetch_readme(owner, repo)
        if readme:
            print(readme[:1000])  # Show first 1000 chars
            if len(readme) > 1000:
                print("\n... (truncated)")
            time.sleep(2)
        else:
            print("No README found")
            self.speak("No README file found in this repository")
        
        # Fetch and display repository structure
        print(f"\n\n🌲 Repository Structure:")
        print("-" * 60)
        self.speak("Analyzing repository structure")
        structure = self.fetch_repo_structure(owner, repo)
        if structure:
            self.display_structure(structure)
            time.sleep(2)
        else:
            print("Could not fetch repository structure")
        
        # Analyze code files
        print(f"\n\n📊 Code Analysis:")
        print("-" * 60)
        self.speak("Now analyzing code files")
        code_files = self.get_code_files(owner, repo)
        
        all_summaries = []
        
        if code_files:
            print(f"Found {len(code_files)} code files. Analyzing...\n")
            
            for file_info in code_files[:5]:  # Analyze first 5 files
                content = self.fetch_file_content(owner, repo, file_info['path'])
                if content:
                    summary = self.summarize_code(content, file_info['name'])
                    all_summaries.append(summary)
                    
                    self.speak(f"Analyzing {summary['filename']}")
                    print(f"📄 {summary['filename']}")
                    print(f"   Total Lines: {summary['total_lines']}")
                    print(f"   Code Lines: {summary['code_lines']}")
                    print(f"   Functions: {summary['functions']}")
                    print(f"   Classes: {summary['classes']}")
                    print(f"   Imports: {summary['imports']}")
                    print(f"   Comments: {summary['comments']}")
                    print(f"\n   Preview:")
                    for line in summary['preview'].split('\n')[:3]:
                        print(f"   {line}")
                    print()
                    time.sleep(2)
            
            # Generate overall summary
            if all_summaries:
                self.generate_overall_summary(all_summaries)
        else:
            print("No code files found")
            self.speak("No code files found in this repository")
        
        # Scroll through repository with voice
        time.sleep(2)
        self.scroll_through_repo(github_url)
        
        print(f"\n✅ Analysis complete!")
        self.speak("Analysis complete. You can now explore the repository")

def main():
    agent = GitHubAgent()
    
    print("=" * 60)
    print("🤖 GitHub Repository Analyzer Agent")
    print("=" * 60)
    
    repo_url = input("\n🔗 Enter GitHub repository URL: ").strip()
    
    if not repo_url:
        print("❌ No URL provided")
        return
    
    agent.analyze_repo(repo_url)

if __name__ == "__main__":
    main()
