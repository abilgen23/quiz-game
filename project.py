import random
import csv

class Question:
    topics:list=["Math","Science","History","Geography","Literature"]
    difficulties:list=["Easy","Medium","Hard"]
    questions:list=list()
    def __init__(self,body:str,answer:str,difficulty:str,point:int,topic:str,answered:bool=False):
        self.body=body
        self.answer=answer
        self.difficulty=difficulty
        self.point=point
        self.topic=topic
        self.answered=answered
        Question.questions.append(self)
    def __str__(self):
        return f"Question: {self.body} | Answer: {self.answer} | Difficulty: {self.difficulty} | Prize: {self.point} | Topic: {self.topic}"
    
class User:
    def __init__(self,username:str,lives:int=3):
        self.username=username
        self.score=0
        self.lives=lives
    def update_score(self,points:int):
        self.score+=points

class Prize:
    prizes:list=[]
    def __init__(self,name:str,cost:int):
        self.name=name
        self.cost=cost
        Prize.prizes.append(self)

def main():
    load_questions("questions.csv")

    #Creating prizes
    prize1=Prize("Laptop",250)
    prize2=Prize("iPad",200)
    prize3=Prize("Smartphone",150)
    prize4=Prize("Earphones",100)
    prize5=Prize("$30 meal voucher",50)
    prize_mystery=Prize("Mystery Box",300)

    name:str=input("Enter your username: ")
    user=User(name)
    round:int=1
    while user.lives>0 and round<=15:
        print(display_status(user,round))
        selected_topic=display_question_menu()
        if selected_topic is None:
            print("Thanks for playing!")
            break
        selected_level=get_level_by_user_input()
        if selected_level is None:
            continue
        for question in Question.questions:
            if question.topic==selected_topic and question.difficulty==selected_level and question.answered==False:
                print(question.body)
                user_answer:str=input("Your answer: ")
                if user_answer.strip().lower()==question.answer.strip().lower():
                    print("Correct!")
                    user.update_score(question.point)
                else:
                    print(f"Wrong! The correct answer is {question.answer}.")
                    user.lives-=1
                question.answered=True
                round+=1
                if user.lives<=0:
                    print("Game Over! You have no lives left.")
                    break
            elif question.topic==selected_topic and question.difficulty==selected_level and question.answered==True:
                print("You already have answered this question.")
    print(display_final_status(user))
    print(display_user_level(user))
    print(choose_prize(user))

def display_status(user:User,round:int):
    return(f"Round {round} - Player: {user.username} | Score: {user.score} | Lives: {user.lives}")

def display_question_menu():
    print("Select a topic to answer questions from:")
    for index,topic in enumerate(Question.topics, start=1):
        print(f"{index}. {topic}")
    print("0. Exit Game")
    choice:str=input("Enter the number corresponding to your choice: ")
    if choice.isdigit() and 1<=int(choice)<=len(Question.topics):
        selected_topic=Question.topics[int(choice)-1]
        print(f"You have selected {selected_topic}.")
        return selected_topic
    elif choice.isdigit() and int(choice) ==0:
        return None
    else:
        print("Invalid choice. Please try again.")
        return display_question_menu()

def get_level_by_user_input():
    print("Select difficulty level:")
    for index,difficulty in enumerate(Question.difficulties, start=1):
        print(f"{index}. {difficulty}")
    print("0. Back to Topics")
    choice:str=input("Enter the number corresponding to your choice: ")
    if choice.isdigit() and 1<=int(choice)<=len(Question.difficulties):
        selected_difficulty=Question.difficulties[int(choice)-1]
        print(f"You have selected {selected_difficulty} difficulty.")
        return selected_difficulty
    elif choice.isdigit() and int(choice)==0:
        return None
    else:
        print("Invalid choice. Please try again.")
        return get_level_by_user_input()
    
def display_final_status(user:User):
    return(f"Game Over! Final Score for {user.username} is {user.score}.")

def display_user_level(user:User):
    if user.score<50:
        level="Beginner"
    elif 50<=user.score<100:
        level="Intermediate"
    else:
        level="Expert"
    return(f"Player Level: {level}")

def choose_prize(user:User):
    print("Available Prizes:")
    for index,prize in enumerate(Prize.prizes, start=1):
        print(f"{index}. {prize.name} - Cost: {prize.cost} points")
    choice:str=input("Enter the number corresponding to the prize you want to redeem: ")
    if choice.isdigit() and 1<=int(choice)<=len(Prize.prizes):
        selected_prize=Prize.prizes[int(choice)-1]
        if user.score>=selected_prize.cost:
            user.score-=selected_prize.cost
            if(selected_prize.name=="Mystery Box"):
                mystery_prizes=["$500 Gift Card","Headphones","Smartwatch","Bluetooth Speaker","E-Reader"]
                won_prize=random.choice(mystery_prizes)
                return(f"Congratulations! You have redeemed a Mystery Box and won a {won_prize}. Remaining score: {user.score}")
            return(f"Congratulations! You have redeemed {selected_prize.name}. Remaining score: {user.score}")
        else:
            return("Insufficient points to redeem this prize.")
    else:
        return("Invalid choice. Please try again.")

def load_questions(filename: str) -> None:
    Question.questions.clear()
    try:
        with open(filename, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                Question(
                    body=row["body"],
                    answer=row["answer"],
                    difficulty=row["difficulty"],
                    point=int(row["point"]),
                    topic=row["topic"]
                )
    except FileNotFoundError:
        print("Questions file not found.")
        exit(1)

if __name__=="__main__":
    main()