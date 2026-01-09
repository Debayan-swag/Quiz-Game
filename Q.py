# This is a game where user will be asked with some questions and the scores will be displayed at the last
import random
print("There will be 10 questions, there will be options")
questions_correct_expectation = int(input("How many questions you think you will get correct ? : "))
print (f"Let's see whether our beloved user be able to fulfill his dream of {questions_correct_expectation} correct answers..")
quiz = [
    {
        "question": "What is the capital of India?",
        "options": {"A": "Mumbai", "B": "New Delhi", "C": "Kolkata", "D": "Chennai"},
        "answer": "B"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": {"A": "Venus", "B": "Jupiter", "C": "Mars", "D": "Saturn"},
        "answer": "C"
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": {"A": "Charles Dickens", "B": "William Shakespeare", "C": "Jane Austen", "D": "Mark Twain"},
        "answer": "B"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": {"A": "Atlantic", "B": "Indian", "C": "Arctic", "D": "Pacific"},
        "answer": "D"
    },
    {
        "question": "Which gas do plants absorb?",
        "options": {"A": "Oxygen", "B": "Nitrogen", "C": "Carbon Dioxide", "D": "Hydrogen"},
        "answer": "C"
    },
    {
        "question": "How many continents are there?",
        "options": {"A": "5", "B": "6", "C": "7", "D": "8"},
        "answer": "C"
    },
    {
        "question": "What is the square root of 81?",
        "options": {"A": "7", "B": "8", "C": "9", "D": "10"},
        "answer": "C"
    },
    {
        "question": "Which animal is the king of the jungle?",
        "options": {"A": "Tiger", "B": "Elephant", "C": "Lion", "D": "Leopard"},
        "answer": "C"
    },
    {
        "question": "Which language is used for AI and ML?",
        "options": {"A": "Java", "B": "C", "C": "Python", "D": "Ruby"},
        "answer": "C"
    },
    {
        "question": "How many sides does a triangle have?",
        "options": {"A": "2", "B": "3", "C": "4", "D": "5"},
        "answer": "B"
    },
    {
        "question": "Which is the smallest prime number?",
        "options": {"A": "0", "B": "1", "C": "2", "D": "3"},
        "answer": "C"
    },
    {
        "question": "Which organ pumps blood in the body?",
        "options": {"A": "Lungs", "B": "Brain", "C": "Heart", "D": "Liver"},
        "answer": "C"
    },
    {
        "question": "What does CPU stand for?",
        "options": {"A": "Central Processing Unit", "B": "Computer Personal Unit", "C": "Central Power Unit", "D": "Core Processing Unit"},
        "answer": "A"
    },
    {
        "question": "Which metal is liquid at room temperature?",
        "options": {"A": "Iron", "B": "Mercury", "C": "Aluminium", "D": "Silver"},
        "answer": "B"
    },
    {
        "question": "What is the national bird of India?",
        "options": {"A": "Peacock", "B": "Eagle", "C": "Parrot", "D": "Sparrow"},
        "answer": "A"
    },
    {
        "question": "Which planet has rings?",
        "options": {"A": "Mars", "B": "Earth", "C": "Saturn", "D": "Venus"},
        "answer": "C"
    },
    {
        "question": "How many days are there in a leap year?",
        "options": {"A": "365", "B": "366", "C": "364", "D": "367"},
        "answer": "B"
    },
    {
        "question": "Which vitamin comes from sunlight?",
        "options": {"A": "Vitamin A", "B": "Vitamin B", "C": "Vitamin C", "D": "Vitamin D"},
        "answer": "D"
    },
    {
        "question": "Which is the fastest land animal?",
        "options": {"A": "Lion", "B": "Cheetah", "C": "Horse", "D": "Tiger"},
        "answer": "B"
    },
    {
        "question": "What is H2O?",
        "options": {"A": "Hydrogen", "B": "Oxygen", "C": "Water", "D": "Salt"},
        "answer": "C"
    },
    {
        "question": "Which shape has four equal sides?",
        "options": {"A": "Rectangle", "B": "Triangle", "C": "Square", "D": "Circle"},
        "answer": "C"
    },
    {
        "question": "Who is known as the father of computers?",
        "options": {"A": "Alan Turing", "B": "Charles Babbage", "C": "Bill Gates", "D": "Steve Jobs"},
        "answer": "B"
    },
    {
        "question": "Which country invented paper?",
        "options": {"A": "India", "B": "China", "C": "Egypt", "D": "Greece"},
        "answer": "B"
    },
    {
        "question": "Which is the longest river in the world?",
        "options": {"A": "Amazon", "B": "Nile", "C": "Ganga", "D": "Yangtze"},
        "answer": "B"
    },
    {
        "question": "What is the boiling point of water (°C)?",
        "options": {"A": "90", "B": "95", "C": "100", "D": "110"},
        "answer": "C"
    },
    {
        "question": "Which device is used to input text?",
        "options": {"A": "Monitor", "B": "Keyboard", "C": "Printer", "D": "Speaker"},
        "answer": "B"
    },
    {
        "question": "Which is not a programming language?",
        "options": {"A": "Python", "B": "Java", "C": "HTML", "D": "C++"},
        "answer": "C"
    },
    {
        "question": "Which planet is closest to the Sun?",
        "options": {"A": "Earth", "B": "Venus", "C": "Mercury", "D": "Mars"},
        "answer": "C"
    },
    {
        "question": "What does RAM stand for?",
        "options": {"A": "Read Access Memory", "B": "Random Access Memory", "C": "Run Access Memory", "D": "Rapid Access Memory"},
        "answer": "B"
    },
    {
        "question": "Which blood group is universal donor?",
        "options": {"A": "A", "B": "B", "C": "AB", "D": "O"},
        "answer": "D"
    },
    {
        "question": "How many players are in a football team?",
        "options": {"A": "9", "B": "10", "C": "11", "D": "12"},
        "answer": "C"
    },
    {
        "question": "Which is the hardest natural substance?",
        "options": {"A": "Gold", "B": "Iron", "C": "Diamond", "D": "Silver"},
        "answer": "C"
    },
    {
        "question": "Which month has 28 days?",
        "options": {"A": "February", "B": "All months", "C": "January", "D": "None"},
        "answer": "B"
    },
    {
        "question": "Which organ helps in breathing?",
        "options": {"A": "Heart", "B": "Liver", "C": "Lungs", "D": "Kidney"},
        "answer": "C"
    },
    {
        "question": "What is the national flower of India?",
        "options": {"A": "Rose", "B": "Lotus", "C": "Sunflower", "D": "Tulip"},
        "answer": "B"
    },
    {
        "question": "Which continent is the largest?",
        "options": {"A": "Africa", "B": "Europe", "C": "Asia", "D": "Australia"},
        "answer": "C"
    },
    {
        "question": "Which planet is known as the Morning Star?",
        "options": {"A": "Mars", "B": "Venus", "C": "Jupiter", "D": "Mercury"},
        "answer": "B"
    },
    {
        "question": "What is 15 x 4?",
        "options": {"A": "50", "B": "55", "C": "60", "D": "65"},
        "answer": "C"
    },
    {
        "question": "Which sense organ is used to see?",
        "options": {"A": "Ear", "B": "Nose", "C": "Eye", "D": "Skin"},
        "answer": "C"
    },
    {
        "question": "Which instrument measures temperature?",
        "options": {"A": "Barometer", "B": "Thermometer", "C": "Hygrometer", "D": "Altimeter"},
        "answer": "B"
    },
    {
        "question": "Which festival is known as the festival of lights?",
        "options": {"A": "Holi", "B": "Eid", "C": "Diwali", "D": "Christmas"},
        "answer": "C"
    },
    {
        "question": "What is the chemical symbol for gold?",
        "options": {"A": "Ag", "B": "Au", "C": "Fe", "D": "Go"},
        "answer": "B"
    },
    {
        "question": "Which planet supports life?",
        "options": {"A": "Mars", "B": "Venus", "C": "Earth", "D": "Jupiter"},
        "answer": "C"
    },
    {
        "question": "How many hours are there in a day?",
        "options": {"A": "12", "B": "18", "C": "24", "D": "36"},
        "answer": "C"
    },
    {
        "question": "Which is the tallest animal?",
        "options": {"A": "Elephant", "B": "Giraffe", "C": "Camel", "D": "Horse"},
        "answer": "B"
    },
    {
        "question": "Which gas is essential for respiration?",
        "options": {"A": "Carbon Dioxide", "B": "Hydrogen", "C": "Oxygen", "D": "Nitrogen"},
        "answer": "C"
    },
    {
        "question": "What is 100 ÷ 10?",
        "options": {"A": "5", "B": "10", "C": "15", "D": "20"},
        "answer": "B"
    }
]
correct_answer_count = 0
random.shuffle(quiz)

for index, questions in enumerate(quiz):
    if(index == 10):
        break
    
    print(f"Q{index + 1}: {questions['question']}\nOptions are:\n")
    
    for key, value in questions["options"].items():
        print(f"({key}) {value}")
        
    answer_of_user = input ("Your answer : ")
    if(answer_of_user.upper() == questions["answer"]):
        correct_answer_count = correct_answer_count + 1
        
print ("Bravo ! The quiz is complete")
print (f"You have scored : {correct_answer_count} / 10")

if questions_correct_expectation > 0:
    percentage = (correct_answer_count / questions_correct_expectation) * 100
else:
    percentage = 0
    
print (f"Your correct to expected percentage is {percentage}")
if(percentage < 100):
    print("You have to lower your expectations..Lol!")
else:
    print("Good one, keep it up..You have exeeded the expected value")