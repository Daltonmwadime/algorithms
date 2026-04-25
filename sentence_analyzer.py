def analyze_sentence():
    # Initializing counters as per instructions
    length_counter = 0
    word_counter = 1
    vowel_counter = 0
    
    vowels = "aeiouAEIOU"
    
    print("Enter a sentence ending with a period:")
    
    while True:
        # Read character by character
        char = input("Enter next character (or the full sentence): ")
        
        # If the user enters a full string, we iterate through it 
        # to maintain the "character by character" requirement.
        for c in char:
            length_counter += 1
            
            # 1. Count Vowels
            if c in vowels:
                vowel_counter += 1
                
            # 2. Count Words (based on single space)
            if c == ' ':
                word_counter += 1
                
            # 3. Terminal condition: The Point
            if c == '.':
                print("\n--- Results ---")
                print(f"Total Length: {length_counter}")
                print(f"Word Count:   {word_counter}")
                print(f"Vowel Count:  {vowel_counter}")
                return

# Execute the function
if __name__ == "__main__":
    analyze_sentence()