class Hangman:

    def __init__(self):

        self.words = {
            "cat": "Pet animal",
            "python": "Programming language",
            "apple": "Fruit"
        }

        print("Choose a word")
        print("1. Word 1")
        print("2. Word 2")
        print("3. Word 3")

        choice = int(input("Enter choice (1-3): "))

        keys = list(self.words.keys())

        self.word = keys[choice - 1]
        self.clue = self.words[self.word]

        self.guessed = []
        self.attempts = 6

        self.stages = [

"""
 -----
 |   |
 |
 |
 |
 |
-------
""",

"""
 -----
 |   |
 |   O
 |
 |
 |
-------
""",

"""
 -----
 |   |
 |   O
 |   |
 |
 |
-------
""",

"""
 -----
 |   |
 |   O
 |  /|
 |
 |
-------
""",

"""
 -----
 |   |
 |   O
 |  /|\\
 |
 |
-------
""",

"""
 -----
 |   |
 |   O
 |  /|\\
 |  /
 |
-------
""",

"""
 -----
 |   |
 |   O
 |  /|\\
 |  / \\
 |
-------
"""
]

    def display_word(self):

        display = ""

        for letter in self.word:

            if letter in self.guessed:
                display += letter + " "
            else:
                display += "_ "

        return display

    def play(self):

        print("\n🎮 HANGMAN GAME")
        print("Clue:", self.clue)

        while self.attempts > 0:

            print(self.stages[6 - self.attempts])

            print("Word:", self.display_word())

            if "_" not in self.display_word():
                print("🎉 You Win!")
                break

            guess = input("Enter a letter: ").lower()

            if guess in self.word:

                if guess not in self.guessed:
                    self.guessed.append(guess)

                else:
                    print("Already guessed!")

            else:

                self.attempts -= 1

                print("❌ Wrong Guess")
                print("Attempts Left:", self.attempts)

        if self.attempts == 0:

            print(self.stages[6])

            print("😢 You Lose!")
            print("Correct Word:", self.word)


# Run Game
game = Hangman()
game.play()