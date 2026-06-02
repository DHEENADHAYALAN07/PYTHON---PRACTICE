
class hangman:
    def __init__(self):

        words = {
            "lion": "The king of the jungle",
            "apple": "A famous fruit",
            "python": "A programming language",
            "tiger": "A wild animal with stripes",
            "india": "A country in Asia"
        }

        import random
        self.word, self.clue_word = random.choice(list(words.items()))

        guess_word = []
        guessed_word = []
        attempts_word = 5
        display_word = " "

        self.guessed_word = guessed_word
        self.attempts_word = attempts_word
        self.display_word = display_word
        self.guess_word = guess_word

    def game_hangman(self):
        print()
        print("The clue is : ", self.clue_word)

        while self.attempts_word > 0:
            self.display_word = " "

            for letter in self.word:
                if letter in self.guessed_word:
                    self.display_word = self.display_word + letter + " "
                else:
                    self.display_word = self.display_word + "_ "

            print(self.display_word)

            if "_" not in self.display_word:
                print("YOU WIN")
                break

            self.guess_word = input("Enter the letter: ")

            if self.guess_word in self.word:
                self.guessed_word.append(self.guess_word)
            else:
                self.attempts_word = self.attempts_word - 1
                print("Wrong attempt, Please try again")
                print("Attempts remaining: ", self.attempts_word)

        if self.attempts_word == 0:
            print("YOU LOSE")
            print("The original word is : ", self.word)


game = hangman()
game.game_hangman()