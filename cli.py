import sys
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt
import speech_engine
from assistant import NovaAssistant

# Initialize Rich Console and Assistant
console = Console()
assistant = NovaAssistant()

def print_welcome_banner():
    """Prints a beautiful welcome banner for the assistant."""
    banner_text = Text()
    banner_text.append("=== NOVA AI PERSONAL ASSISTANT ===\n", style="bold cyan")
    banner_text.append("Your friendly offline system & web assistant\n\n", style="italic green")
    banner_text.append("Capabilities:\n", style="bold white")
    banner_text.append("  • Time & Date\t• Open Applications\t• Open Websites\n", style="yellow")
    banner_text.append("  • Web Search\t• Wikipedia Lookup\t• Solve Math\n", style="yellow")
    banner_text.append("  • System Stats\t• Text or Voice Input\t• Type 'help' for info", style="yellow")
    
    console.print(Panel(banner_text, title="[bold magenta]Nova Initialized[/bold magenta]", border_style="cyan"))
    speech_engine.speak("Hello! I am Nova, your personal assistant. Ready to help.", verbose=False)

def run_cli():
    print_welcome_banner()
    
    while True:
        console.print("\n[bold magenta]Choose input mode:[/bold magenta]")
        console.print("[cyan][1][/cyan] Voice Command")
        console.print("[cyan][2][/cyan] Text Command")
        console.print("[cyan][3][/cyan] Help / Instructions")
        console.print("[red][4][/red] Exit")
        
        choice = Prompt.ask("Select an option", choices=["1", "2", "3", "4"], default="2")
        
        if choice == "1":
            # Voice Mode
            console.print("[yellow]Activating microphone. Please speak your command...[/yellow]")
            command = speech_engine.listen()
            
            if command:
                console.print(f"[bold green]You (Voice):[/bold green] {command}")
                response = assistant.process_command(command)
                # Print response nicely in a Panel and speak it
                console.print(Panel(Text(response, style="cyan"), title="Nova's Response", border_style="green"))
                speech_engine.speak(response, verbose=False)
            else:
                console.print("[red]No voice command received.[/red]")
                
        elif choice == "2":
            # Text Mode
            command = Prompt.ask("[bold green]You[/bold green]")
            if not command.strip():
                continue
                
            # Exit check
            if command.lower().strip() in ["exit", "quit", "goodbye", "bye"]:
                response = assistant.process_command(command)
                console.print(Panel(Text(response, style="cyan"), title="Nova's Response", border_style="green"))
                speech_engine.speak(response, verbose=False)
                break
                
            response = assistant.process_command(command)
            console.print(Panel(Text(response, style="cyan"), title="Nova's Response", border_style="green"))
            speech_engine.speak(response, verbose=False)
            
        elif choice == "3":
            # Show Help
            help_msg = assistant.process_command("help")
            console.print(Panel(Text(help_msg, style="yellow"), title="Nova Commands Help", border_style="yellow"))
            
        elif choice == "4":
            # Exit
            console.print("[yellow]Shutting down Nova. Goodbye![/yellow]")
            speech_engine.speak("Goodbye! Have a great day.", verbose=False)
            break

if __name__ == "__main__":
    try:
        run_cli()
    except KeyboardInterrupt:
        console.print("\n[yellow]Nova terminated by user. Goodbye![/yellow]")
        sys.exit(0)
