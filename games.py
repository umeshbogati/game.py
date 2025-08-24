import random

class Game:
    def play(self):
        pass

class Quiz(Game):
    def play(self):
        print("\n--- Quiz Game ---")
        
        questions = {
            "What is the capital of Nepal?": "kathmandu",
            "Which planet is known as the Red planet?": "mars",
            "Who wrote 'ramayana'?": "valmiki",
            "What is 5 + 7?": "12",
            "What is the national flower of Nepal?": "rhododendron"
        }
        score = 0
        for q, a in questions.items():
            user_answer = input(f"Q: {q} ").lower().strip()
            if user_answer == a:
                print("Correct!")
                score += 1
            else:
                print(f"Wrong! The answer is {a.capitalize()}.")
        print(f"\nYour final score: {score}/{len(questions)}")

class RockPaperScissors(Game):
    def play(self):
        print("\n--- Rock Paper Scissors ---")
        choices = ["rock", "paper", "Scissors"]
        user_choice = input("Enter rock, paper, or scissors:").lower()
        computer_choice = random.choice(choices)
        
        print(f"Computer chose: {computer_choice}")
        if user_choice == computer_choice:
            print("It's a tie!")
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            print("You win!")
        else:
            print("You Lose!")
            
            
class GuessingGame(Game):
    def play(self):
        print("\n--- Guessing Game ---")
        secret = random.randint(1, 10)
        guess = int(input("Guess a number between 1 and 10: "))
        if guess == secret:
            print("Congratulations! You guessed the right number.")
        else:
            print(f"Sorry, the correct number was {secret}.")
            
            
def main():
    games = {
        "1":Quiz(),
        "2":RockPaperScissors(),
        "3":GuessingGame()
        
    }
    
    while True:
        print("\nChoose a game:")
        print("1. Quiz")
        print("2. Rock Paper Scissors")
        print("3. Guessing Game")
        choice = input("Enter your choice (1-3): ")
        
        if choice in games:
            games[choice].play()
        else:
            print("Invalid choice.")
        
        again = input("\n Do you want to paly again? (yes/no): ").lower()
        if again !="yes":
            print("Thanks for playing!")
            break
if __name__ == "__main__": 
    main()
        
                                                     