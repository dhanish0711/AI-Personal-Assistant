import re
import actions

class NovaAssistant:
    def __init__(self):
        # Friendly name
        self.name = "Nova"
        
        # Define basic rules/patterns for custom intent matching
        self.intents = [
            {
                "patterns": [r"\b(hello|hi|hey|greetings|washup)\b"],
                "response": "Hello! I am Nova, your AI personal assistant. How can I help you today?"
            },
            {
                "patterns": [r"\b(how are you|how\'s it going|how do you do)\b"],
                "response": "I'm doing great, thank you for asking! Ready to help you with any tasks."
            },
            {
                "patterns": [r"\b(what is your name|who are you|your name)\b"],
                "response": "My name is Nova. I am your AI personal assistant."
            },
            {
                "patterns": [r"\b(thank you|thanks|great job)\b"],
                "response": "You're very welcome! I'm happy to help."
            },
            {
                "patterns": [r"\b(goodbye|bye|see you later|quit|exit)\b"],
                "response": "Goodbye! Have a wonderful day!"
            }
        ]

    def process_command(self, command_text):
        """
        Parses the user command, matches it to the correct action, and returns a response string.
        """
        if not command_text:
            return "I didn't hear anything. Please speak or type a command."

        text = command_text.strip().lower()

        # 1. HELP / COMMANDS
        if re.search(r"\b(help|commands|what can you do)\b", text):
            return (
                "Here are some things I can do:\n"
                "• Tell the time/date: 'what time is it?', 'what is today\'s date?'\n"
                "• Open apps: 'open Notepad', 'open Calculator', 'open Paint', 'open File Explorer'\n"
                "• Open websites: 'open Google', 'open YouTube', 'open GitHub'\n"
                "• Search the web: 'search the web for Python tutorials', 'google artificial intelligence'\n"
                "• Wikipedia queries: 'who is Albert Einstein?', 'what is quantum computing?'\n"
                "• Solve math: 'calculate 45 * 12 + 100', 'solve (15 + 5) / 2'\n"
                "• Check system stats: 'system status', 'cpu usage'\n"
                "• Exit: 'exit', 'goodbye'"
            )

        # 2. CUSTOM INTENT PATTERNS (Greetings, chat, name etc.)
        for intent in self.intents:
            for pattern in intent["patterns"]:
                if re.search(pattern, text):
                    return intent["response"]

        # 3. CURRENT TIME
        if re.search(r"\b(time|what time is it|current time|clock)\b", text):
            current_time = actions.get_current_time()
            return f"The current time is {current_time}."

        # 4. CURRENT DATE
        if re.search(r"\b(date|today\'s date|what day is today|what day is it)\b", text):
            current_date = actions.get_current_date()
            return f"Today is {current_date}."

        # 5. SYSTEM STATS
        if re.search(r"\b(system status|system stats|cpu usage|ram usage|memory usage|pc performance)\b", text):
            stats = actions.get_system_stats()
            return (
                f"System Status:\n"
                f"• CPU Usage: {stats['cpu']}%\n"
                f"• RAM Usage: {stats['memory']}% ({stats['memory_used_gb']} GB used of {stats['memory_total_gb']} GB)\n"
                f"• Disk Usage: {stats['disk']}% (Free: {stats['disk_free_gb']} GB)"
            )

        # 6. OPEN APPLICATIONS
        # Matches: "open notepad", "launch calculator", "run mspaint"
        open_app_match = re.search(r"\b(open|launch|run|start)\s+(notepad|calculator|calc|paint|mspaint|explorer|file explorer|cmd|command prompt|task manager)\b", text)
        if open_app_match:
            app_name = open_app_match.group(2)
            return actions.open_application(app_name)

        # 7. OPEN WEBSITES
        # Matches: "open google.com", "open youtube", "go to github"
        open_web_match = re.search(r"\b(open|go to)\s+([a-z0-9\-\.\s]+)$", text)
        if open_web_match:
            site = open_web_match.group(2).strip()
            # If site looks like a common web site name or domain, open it
            if site in ["google", "youtube", "github", "wikipedia", "stack overflow", "reddit", "gmail"] or "." in site:
                return actions.open_website(site)

        # 8. SOLVE MATH
        # Matches: "solve 5 + 5", "calculate 10 * 3", "what is 20 / 4"
        math_match = re.search(r"\b(solve|calculate|what is)\s+([0-9\+\-\*\/\(\)\.\s]+)$", text)
        if math_match:
            expr = math_match.group(2)
            math_result = actions.solve_math(expr)
            if math_result:
                return math_result

        # 9. SEARCH WEB
        # Matches: "search for python tutorial", "google spaceships", "search the web for apple pie"
        search_match = re.search(r"\b(search for|search the web for|google|find)\s+(.+)$", text)
        if search_match:
            query = search_match.group(2).strip()
            # Make sure it's not a wikipedia query caught here first
            if not query.startswith("wikipedia"):
                return actions.search_web(query)

        # 10. WIKIPEDIA / KNOWLEDGE BASE
        # Matches: "who is ...", "what is ...", "wikipedia ...", "tell me about ..."
        wiki_match = re.search(r"\b(who is|what is|tell me about|wikipedia|search wikipedia for)\s+(.+)$", text)
        if wiki_match:
            query = wiki_match.group(2).strip()
            # If it's a math expression, let it be handled or bypass wiki
            if not re.match(r'^[0-9\+\-\*\/\(\)\.\s]+$', query):
                # Search Wikipedia
                return actions.query_wikipedia(text)

        # 11. DEFAULT FALLBACK
        # If we couldn't match anything, we will try to look it up on Wikipedia as a general query
        # or offer to search the web.
        wiki_fallback = actions.query_wikipedia(text)
        if wiki_fallback and not wiki_fallback.startswith("I couldn't find any Wikipedia article"):
            return wiki_fallback
            
        return f"I'm not sure how to help with '{command_text}'. Try saying 'help' to see what I can do, or ask me to search the web for it."

