import sys
from assistant import NovaAssistant

def run_tests():
    print("Initializing NovaAssistant for testing...")
    assistant = NovaAssistant()
    
    test_commands = [
        "hello",
        "what is your name",
        "what time is it",
        "what is today's date",
        "solve (2 + 3) * 5",
        "system status",
        "help",
        "search for python tutorials"
    ]
    
    print("\n--- Running Core Intent Verification ---")
    all_passed = True
    for cmd in test_commands:
        print(f"\nUser Input: '{cmd}'")
        try:
            response = assistant.process_command(cmd)
            print(f"Nova Response:\n{response}")
            if not response:
                print("[FAILED]: Empty response")
                all_passed = False
            else:
                print("[SUCCESS]")
        except Exception as e:
            print(f"[FAILED] with exception: {e}")
            all_passed = False
            
    print("\n---------------------------------------")
    if all_passed:
        print("ALL CORE UNIT TESTS PASSED SUCCESSFULLY!")
        sys.exit(0)
    else:
        print("SOME TESTS FAILED. CHECK LOGS.")
        sys.exit(1)

if __name__ == "__main__":
    run_tests()
