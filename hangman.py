import random

# ── word list ─────────────────────────────────────────────
WORDS = ['python', 'keyboard', 'function', 'variable', 'algorithm']
MAX_WRONG = 6

# ── gallows stages (0 wrong → 6 wrong) ───────────────────
STAGES = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
""",
]


def display(word, guessed, wrong_letters):
    """Print the current game state."""
    print(STAGES[len(wrong_letters)])
    # word with blanks
    display_word = ' '.join(ch if ch in guessed else '_' for ch in word)
    print('Word:', display_word)
    if wrong_letters:
        print('Wrong letters:', ', '.join(sorted(wrong_letters)).upper())
    remaining = MAX_WRONG - len(wrong_letters)
    print(f'Incorrect guesses left: {remaining}\n')


def get_guess(guessed):
    """Prompt the player for a valid, unused letter."""
    while True:
        guess = input('Guess a letter: ').strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print('Please enter a single letter.')
        elif guess in guessed:
            print(f'You already guessed "{guess}". Try a different letter.')
        else:
            return guess


def play():
    word = random.choice(WORDS)
    guessed = set()        # all guessed letters
    wrong_letters = set()  # only the incorrect ones

    print('\n=== HANGMAN ===')
    print(f'The word has {len(word)} letters. You have {MAX_WRONG} wrong guesses.\n')

    while True:
        display(word, guessed, wrong_letters)

        # ── win check ────────────────────────────────────
        if all(ch in guessed for ch in word):
            print(f'🎉 You win! The word was "{word.upper()}".')
            break

        # ── loss check ───────────────────────────────────
        if len(wrong_letters) >= MAX_WRONG:
            print(f'💀 Game over! The word was "{word.upper()}".')
            break

        # ── get next guess ───────────────────────────────
        letter = get_guess(guessed)
        guessed.add(letter)

        if letter in word:
            print(f'✅ "{letter.upper()}" is in the word!')
        else:
            wrong_letters.add(letter)
            print(f'❌ "{letter.upper()}" is not in the word.')

    # ── play again? ──────────────────────────────────────
    again = input('\nPlay again? (y/n): ').strip().lower()
    if again == 'y':
        play()
    else:
        print('Thanks for playing!')


if __name__ == '__main__':
    play()
