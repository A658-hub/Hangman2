import random

words = ["Shevchenko", "Cruyff", "Hazard", "Stoichkov", "Lev Yashin"]
class Player:
    def __init__(self):
        self.word = random.choice(words).lower()
        self.guessed = []
        self.guesses = [ "/" if n == " " else "_" for n in self.word]
        self.repeated_attempts = 0
        self.invalid_attempts = 0
        self.score = 0
        self.lives = 5
    def set_difficulty(self, difficulty):
        if difficulty == "easy":
            self.lives += 2
        elif difficulty == "medium":
            self.lives += 0
        elif difficulty == "hard":
            self.lives -= 2
        else:
            print("Invalid difficulty. Defaulting to medium. ")
            self.lives += 0
    def guess(self, letter):
        if not letter.isalpha() or len(letter) != 1:
            print("Invalid input. Guess a letter only")
            self.invalid_attempts += 1
            if self.invalid_attempts == 3:
                print("Penalized for inputting a non-alphabet three times ")
                self.invalid_attempts = 0
                self.lives -= 1
            return
        if letter in self.guessed:
            print("Guessed a letter already. ")
            self.repeated_attempts += 1
            if self.repeated_attempts == 3:
                print("Penalized for guessing a letter already guessed thrice. ")
                self.repeated_attempts = 0
                self.lives -= 1
            return
        self.guessed.append(letter)
        if letter in self.word:
            for index, char in enumerate(self.word):
                if char == letter:
                    self.guesses[index] = letter
        else:
            self.lives -= 1
    def reset_all(self):
        self.score = 0
    def display(self):
        print("Word:", "".join(self.guesses))
        print("Lives:", self.lives)
    def game_over(self):
        return self.lives <= 0
    def game_won(self):
        return "_" not in self.guesses