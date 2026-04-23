# Word Ladder Solver

A friendly word puzzle solver! Can you turn one word into another by changing just one letter at a time? This program finds the shortest sequence for you.

---

## How It Works

You give two words (like `cold` and `warm`). The program will find a ladder of words where each word differs by only one letter, like this:

```
cold
cord
card
ward
warm
```

Every step is a real word from the dictionary.

---

## What You Need

- Python 3
- A file named `words.txt` in the same folder as the program (one word per line, all lowercase – e.g., a standard English word list)

---

## How to Run

1. Make sure `words.txt` is in the same directory.
2. Run the script:

```bash
python word_ladder.py
```

3. Enter a start word that exists in the dictionary.
4. Enter a target word with the same length that also exists in the dictionary.
5. Watch the ladder appear!

---

## Example

```
Enter a valid start word... cold
Enter a valid goal word with same length as cold... warm

|  ----  |
   cold
|  ----  |
   cord
|  ----  |
   card
|  ----  |
   ward
|  ----  |
   warm
```

---

## A Little Behind the Scenes

- The program only looks at words that are the same length as your two words – that speeds things up.
- It uses a simple search (BFS) to find the shortest path from start to goal.
- Two words are "neighbors" if they differ by exactly one letter (same position).

---

Enjoy playing with words! ✨
