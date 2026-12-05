# Display the welcome banner and instructions for the quiz
print("""=========================================
WELCOME TO THE CS 111 QUIZ!!
==========================================
HOW TO PLAY & WIN:
You will be asked 5 multiple-choice questions one by one.
Type A, B, C, or D (uppercase or lowercase) and press Enter.
Any other letter, number, or symbol counts as an invalid input and will not earn points.
Each correct answer adds to your final percentage score—aim for 50% or higher to pass, and 80%+ for top marks!
--------------------------------------------""")

print()

# Store the 5 quiz questions, multiple-choice options, and correct answer key in tuples
questions = ("1.Which of the following options correctly lists the five major components of an information system, distinguishing technology from non-technology elements? ", 
             "2.What is the primary operational distinction between Random-Access Memory (RAM) and long-term storage devices like Hard Disks or Solid-State Drives? ", 
             "3.Which statement accurately describes the main characteristic and organizational role of an Enterprise Resource Planning (ERP) system? ",
             "4.In a relational database, how is a logical relationship established between two separate tables? ",
             "5.What is the key functional difference between a network switch and a network router? ")

options = (("A.Hardware, Software, Networks, Security, and Cloud", "B.Hardware, Software, Data, People, and Processes", "C.CPU, Memory, Storage, Operating System, and Web Browser", "D.Input, Processing, Output, Storage, and Feedback"), 
           ("A.RAM serves as non-volatile long-term storage, whereas hard disks act as volatile working memory.", "B.RAM is volatile memory that loses all stored data when powered off, whereas hard disks provide non-volatile storage that retains data.", "C.RAM carries out CPU arithmetic operations, whereas hard disks determine the clock speed of motherboard buses.", "D.RAM connects local hosts together across a network, whereas hard disks translate hexadecimal addresses."), 
           ("A.It is an open-source operating system designed to run on personal computers.", "B.It is a single-user spreadsheet application designed for localized financial calculations.", "C.It is an enterprise software application that uses a centralized database to integrate functions across an entire organization.", "D.It is utility software that filters incoming network packets to secure web servers."),
           ("A.By placing a Foreign Key in one table that connects to the Primary Key of another table.", "B.By locking both tables in an unstructured NoSQL document framework.", "C.By storing qualitative metadata inside an isolated data dictionary.", "D.By creating a composite index within a single-user spreadsheet file."),
           ("A.A switch converts analog voice signals into digital packets, whereas a router translates domain names to IP addresses.", "B.A switch connects hosts within a single Local Area Network (LAN), whereas a router directs traffic between different networks.", "C.A switch creates encrypted VPN tunnels, whereas a router manages CPU clock cycles across motherboard traces.", "D.A switch enforces public key cryptography, whereas a router compresses contiguous groups of IPv6 zeroes."))

# Initialize lists to track correct answers and user guesses, plus a counter for the current question index
score = []
answers = ("B", "B", "C", "A", "B")
guesses = []
question_no = 0

while True:
#Input user's preferred username
    user_name = input("Enter your username: ").strip()
#continues to ask user to enter their username if no value is entered
    if user_name == "":
        print("Please enter your username: ")
        continue
#displays text when username is entered and breaks out of the loop
    elif user_name.isalpha():
        print("Nice username!!")
        break
    else:
        print("That is such a cool username!")
        break
    
# Keep prompting until the user enters a valid target percentage between 1 and 100
while True:
    target_grade = float(input("Enter your target score percentage (1-100): "))
# Reject negative numbers or percentages above 100 using 'or'
    if target_grade < 1 or target_grade > 100:
        print("Target grade is out of range")
        continue
    else:
        print("Hope you meet your target score. GOOD LUCK!!")   
        break
        
print()
# Loop through each question and display its four options
for question in questions:
    print(question)

    for option in options[question_no]:
        print(option)
# Ask and Convert input to uppercase so lowercase entries like 'a' still match 'A'
    answer = input("Enter your guess (A, B, C or D): ").upper()
# Validate input using 'and' (must fail all 4 valid choices to be flagged invalid), then check if the answer is correct
    if answer == "":
        print("No option was selected")
    elif answer != "A" and answer != "B" and answer != "C" and answer != "D":
        print("Invalid Option!")
    elif answer == answers[question_no]:
        print("CORRECT!")
        score.append(answer)
    else:
        print("INCORRECT!")
    print()
# Record the user's guess and move to the next question index
    guesses.append(answer)
    question_no += 1
# Calculate the final percentage score based on correct answers out of total questions
grade = ( len(score) / len(answers) ) * 100
# Display all user guesses side by side with the answer key and final percentage
print("----- RESULTS -----")

print("GUESSES:")
for guess in guesses:
    print(guess, end=", ")
print()
print("ANSWERS:")
for answer in answers:
    print(answer, end=", ")

print()
print(f"GRADE: {grade}%")
# Compare the final percentage against the user's target goal to give a final verdict  
if grade < target_grade:
    print(f"Unfortunately {user_name} you couldn't meet your target score :). Better luck next time.")
else:
    print(f"Congratulations {user_name}, target met, WELL DONE!")


