import datetime
import os
import subprocess
import webbrowser
import psutil
import wikipediaapi
import urllib.parse
import re

# Initialize Wikipedia API
# Custom user agent is required by Wikimedia policy
wiki = wikipediaapi.Wikipedia(
    language='en',
    extract_format=wikipediaapi.ExtractFormat.WIKI,
    user_agent="NovaPersonalAssistant/1.0 (contact: admin@example.com)"
)

def get_current_time():
    """Returns the current local time."""
    now = datetime.datetime.now()
    return now.strftime("%I:%M %p")

def get_current_date():
    """Returns the current date."""
    now = datetime.datetime.now()
    return now.strftime("%A, %B %d, %Y")

def open_application(app_name):
    """Opens a system application based on a keyword name."""
    app_name = app_name.lower().strip()
    
    # Mapping friendly names to Windows executables or shell commands
    app_map = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "calc": "calc.exe",
        "paint": "mspaint.exe",
        "mspaint": "mspaint.exe",
        "explorer": "explorer.exe",
        "file explorer": "explorer.exe",
        "cmd": "cmd.exe",
        "command prompt": "cmd.exe",
        "task manager": "taskmgr.exe",
        "browser": "start explorer",  # opens default browser
    }
    
    if app_name in app_map:
        try:
            # Using Popen so it runs asynchronously and doesn't block the Python script
            subprocess.Popen(app_map[app_name], shell=True)
            return f"Opening {app_name.capitalize()}."
        except Exception as e:
            return f"Failed to open {app_name}. Error: {str(e)}"
    else:
        # Fallback to try launching the command directly if it looks like an executable
        if re.match(r'^[a-zA-Z0-9_\-\.]+\.exe$', app_name):
            try:
                subprocess.Popen(app_name, shell=True)
                return f"Attempting to launch {app_name}."
            except Exception as e:
                return f"Could not launch {app_name}. Error: {str(e)}"
        return f"Sorry, I don't know how to open '{app_name}'. You can ask me to open Notepad, Calculator, Paint, Command Prompt, or File Explorer."

def search_web(query):
    """Opens the default browser with a search query."""
    encoded_query = urllib.parse.quote(query)
    url = f"https://www.google.com/search?q={encoded_query}"
    try:
        webbrowser.open(url)
        return f"Searching the web for '{query}'."
    except Exception as e:
        return f"Could not open browser. Error: {str(e)}"

def open_website(site_name):
    """Opens specific common websites."""
    site_name = site_name.lower().strip()
    site_map = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "github": "https://github.com",
        "wikipedia": "https://www.wikipedia.org",
        "stack overflow": "https://stackoverflow.com",
        "reddit": "https://www.reddit.com",
        "gmail": "https://mail.google.com",
    }
    
    if site_name in site_map:
        try:
            webbrowser.open(site_map[site_name])
            return f"Opening {site_name.capitalize()} in your browser."
        except Exception as e:
            return f"Failed to open {site_name}. Error: {str(e)}"
    else:
        # If not in map, assume it might be a domain name
        if "." in site_name:
            url = site_name if site_name.startswith("http") else f"https://{site_name}"
            try:
                webbrowser.open(url)
                return f"Opening {url}."
            except Exception as e:
                return f"Failed to open website. Error: {str(e)}"
        return f"I don't recognize the website '{site_name}'. Try saying 'open google.com' or 'open YouTube'."

def query_wikipedia(query):
    """Queries Wikipedia for a summary of a topic."""
    # Clean query (remove filler words)
    clean_query = re.sub(r'^(who is|what is|search wikipedia for|tell me about)\s+', '', query, flags=re.IGNORECASE)
    page = wiki.page(clean_query)
    
    if page.exists():
        # Return first 3 sentences of the summary
        summary = page.summary
        sentences = re.split(r'(?<=[.!?])\s+', summary)
        short_summary = " ".join(sentences[:3])
        return short_summary
    else:
        return f"I couldn't find any Wikipedia article for '{clean_query}'."

def get_system_stats():
    """Returns basic system performance metrics (CPU, Memory)."""
    cpu_percent = psutil.cpu_percent(interval=0.1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    return {
        "cpu": cpu_percent,
        "memory": memory.percent,
        "memory_used_gb": round(memory.used / (1024**3), 2),
        "memory_total_gb": round(memory.total / (1024**3), 2),
        "disk": disk.percent,
        "disk_free_gb": round(disk.free / (1024**3), 2)
    }

def solve_math(expression):
    """Safely evaluates basic mathematical expressions."""
    # Allow only digits, basic operators, spaces, and parentheses
    clean_expr = re.sub(r'[^0-9\+\-\*\/\(\)\.\s]', '', expression)
    if not clean_expr.strip():
        return None
    try:
        # Use eval safely since we stripped everything else
        result = eval(clean_expr, {"__builtins__": None}, {})
        return f"The answer to {expression} is {result}."
    except Exception:
        return None
