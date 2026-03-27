import os

# 1. DATA STORAGE FUNCTIONS
def load_progress(filename="mastery_progress.txt"):
    """Reads mastered terms from a file into a set."""
    mastered = set()
    if os.path.exists(filename):
        try:
            with open(filename, "r") as f:
                for line in f:
                    mastered.add(line.strip())
            print(f"📂 Progress loaded: {len(mastered)} terms already mastered.")
        except Exception as e:
            print(f"⚠️ Error loading file: {e}")
    else:
        print("🆕 No existing progress found. Starting fresh!")
    return mastered

def save_progress(mastered_set, filename="mastery_progress.txt"):
    """Writes the current mastered set to a permanent text file."""
    try:
        with open(filename, "w") as f:
            for term in mastered_set:
                f.write(term + "\n")
        print("\n💾 Progress saved successfully.")
    except Exception as e:
        print(f"⚠️ Could not save progress: {e}")

# 2. CORE QUIZ LOGIC
def run_quiz(deck, mastered):
    """The main gameplay loop where the user is quizzed."""
    print("\n--- Welcome to the Master Quiz! ---")
    print("(Type 'hint' for a clue, 'quit' to save & exit)")

    while len(mastered) < len(deck):
        # We iterate through the dictionary
        for term, definition in deck.items():
            if term in mastered:
                continue

            while True:
                print(f"\n❓ Question: {term}")
                user_input = input("Answer: ").strip().lower()

                if user_input == "quit":
                    return mastered # Exit function and return current progress

                elif user_input == "hint":
                    # String slicing for a 5-character hint
                    print(f"💡 Hint: {definition[:8]}...")
                    continue

                elif user_input == definition.lower():
                    print("✨ Correct! Added to mastery.")
                    mastered.add(term)
                    break # Move to the next term in the dictionary
                
                else:
                    print("❌ Not quite. Try again or type 'hint'.")

        print(f"\n📈 Current Mastery: {len(mastered)} / {len(deck)}")
    
    print("\n🎊 Victory! You've mastered the entire deck!")
    return mastered

# 3. MAIN EXECUTION BLOCK

def create_deck():
    python_deck = {
        "Variable": "A name that refers to a value",
        "List": "A mutable ordered sequence",
        "Tuple": "An immutable ordered sequence",
        "Dictionary": "A collection of key-value pairs",
        "Set": "An unordered collection of unique items"
    }  
    return python_deck

def main():

    # Flow: Load -> Play -> Save
    deck = create_deck()
    current_mastery = load_progress()
    final_mastery = run_quiz(deck , current_mastery)
    save_progress(final_mastery)    



if __name__ == "__main__":
    # Your 'Source of Truth' dictionary
    main()
    
