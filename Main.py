from Game import Player

player = Player()
difficulty = input("Enter difficulty: ").lower()
player.set_difficulty(difficulty)
print("Lives:", player.lives)

while not player.game_over() and not player.game_won():
    letter = input("Enter letter: ").lower()
    player.guess(letter)
    player.display()
if player.game_over():
    print("Game Over")
    print("The word was:", player.word.capitalize())
else:
    print("Game won")

