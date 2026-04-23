# TITLE : WORD LADDER
"""
In this puzzle, we are given two words, and our task is to find a sequence of words that connects those two words to each other, such that everything in the sequence is a word, and each word in the sequence differs from the one before it and the one after it by exactly one letter.

For example, a puzzle might be given as something like the following (it's common for the starting and ending words to be opposites of each other):

cold
...
warm


And a valid answer to the puzzle is:
cold
cord
card
ward
warm
Note that every element in the sequence is a valid word and that each varies from the words preceding and succeeding it by only a single letter.
"""

# IMPLEMENTED HERE IS A PATH FINDING APPROACH TO SOLVE WORD LADDER. WE MAKE USE OF FUNCTION-BASED GRAPH, 
# SINCE DICTIONARY BASED GRAPH FOR WORD LIST DO NOT FORM INTO A FEASIBLE SOLUTION

# ALL_WORDS is a set containing all strings that should be considered valid words
# words (all in lower-case)

def is_similar(word1:str, word2: str):
    """
    Assumes len(word1) == len(word2)
    Returns true if the words share  at least
    one identical letter at the same position
    """
    return  any(letter1 == letter2 for letter1, letter2 in zip(word1,word2))

def is_neighbor(word1, word2):
    """

    Returns true if the two  words have  
    only one different letter at the same position and identical letters at all other positions

    """
    return sum(letter1 != letter2 for letter1, letter2 in zip(word1,word2)) == 1





def find_path(neighbors_function, start_state, goal_cond):
    if goal_cond(start_state):
        return (start_state, )
    
    agenda = [(start_state, )]
    visited = {start_state}

    while agenda:
        this_path = agenda.pop(0)
        terminal_state = this_path[-1]

        for neighbor in neighbors_function(terminal_state):
            if neighbor not in visited:
                new_path = this_path + (neighbor, )

                if goal_cond(neighbor):
                    return new_path 
                
                agenda.append(new_path)
                visited.add(neighbor)

    return None

def play_word_ladder(starting_word, ending_word, word_list):
    def goal_cond(state):
        return state == ending_word
    
    def word_ladder_neighbors(state):
        return [word for word in word_list if is_neighbor(state, word)]

    return find_path(word_ladder_neighbors, starting_word, goal_cond)

def main():
    # Reducing search space to words with
    # exactly the number of letters as 
    # goal_word and start_word reduces the 
    # search load

    with open('words.txt') as f:
        ALL_WORDS = {i.strip() for i in f}

    while True:
        start_word = input("Enter a valid start word...")
        if start_word in ALL_WORDS:
            break
        print("Invalid word entered...\n")

    while True:
        goal_word = input(f"Enter a valid goal word with same length as {start_word}...")
        if len(goal_word) == len(start_word) and goal_word in ALL_WORDS:
            break
        print("Invalid word entered...\n")

    #Reduce the search space 
    # Search space only includes letters having same length as start and goal words
    # Only letters that have an indentical letter at a corresponding location to either goal or start 
    ALL_WORDS = {word for word in ALL_WORDS if  
                                            len(word) == len(start_word) and 
                                            (is_similar(word, start_word) or is_similar(word, goal_word))}
    ladder = play_word_ladder(start_word, goal_word, ALL_WORDS)
    step_size = len(ladder[0])
    for step in ladder:
        print("| ", "-" * step_size, "|")
        print("  ", step)

if __name__ == "__main__":
    main()
