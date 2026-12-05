## Prompt 1

Build a clean, modern, interactive single-page web application called "CS 111 Quiz" based on my Python quiz logic.

Implement every single rule, validation check, question, option, and message below so the web app produces the exact same outputs as my Python script:

1. **Welcome & Setup Screen:**
   - Show the title "WELCOME TO THE CS 111 QUIZ!" and instructions: "You will be asked 5 multiple-choice questions one by one. Select or type A, B, C, or D. Any other letter, number, or symbol counts as an invalid input and will not earn points. Each correct answer adds to your final percentage score—aim for 50% or higher to pass, and 80%+ for top marks!"
   - **Username Input:** Trim leading/trailing spaces. When submitted:
     - If the username contains only letters (A-Z, a-z, no spaces or numbers), display: "Nice username!!"
     - Otherwise, display: "That is such a cool username!"
   - **Target Score Percentage Input (1-100):**
     - If the entered number is less than 1, greater than 100, or empty, display: "Target grade is out of range" and keep the user on the setup screen until they enter a valid number between 1 and 100.
     - Once valid, display: "Hope you meet your target score. GOOD LUCK!!" and start Question 1.

2. **5-Question Quiz Flow (One Question at a Time):**
   - Display each question with clickable A, B, C, D option buttons AND a text input box + Submit button so users can also submit blank or typed responses (for validation testing):
     - If submitted blank: display "No option was selected", record "" as the guess, award 0 points, and advance to the next question.
     - If submitted with anything other than A, B, C, or D (case-insensitive): display "Invalid Option!", record the uppercase input, award 0 points, and advance to the next question.
     - If the uppercase answer matches the answer key: display "CORRECT!", record the uppercase answer, and add 1 point.
     - Otherwise: display "INCORRECT!", record the uppercase answer, and award 0 points.
   - Show the immediate feedback message briefly (or let the user click "Next Question") before moving to the next question.

3. **Results Screen:**
   - Calculate grade = (correct_count / 5) * 100, formatted to one decimal place (e.g., 100.0%, 60.0%, 40.0%).
   - Display **GUESSES** and **ANSWERS** side by side so the user can compare their 5 guesses against the answer key: B, B, C, A, B.
   - Display: `GRADE: {grade}%`
   - Compare `grade` against `target_grade`:
     - If `grade < target_grade`: display `"Unfortunately {user_name} you couldn't meet your target score :). Better luck next time."`
     - Else (`grade >= target_grade`, including an exact tie): display `"Yayyy, {user_name} target met, WELL DONE!"`
   - Include a "Play Again" button to reset the quiz.

Use these exact 5 questions, options, and answer key:

Question 1: "1. Which of the following options correctly lists the five major components of an information system, distinguishing technology from non-technology elements?"
- A. Hardware, Software, Networks, Security, and Cloud
- B. Hardware, Software, Data, People, and Processes
- C. CPU, Memory, Storage, Operating System, and Web Browser
- D. Input, Processing, Output, Storage, and Feedback
Correct Answer: B

Question 2: "2. What is the primary operational distinction between Random-Access Memory (RAM) and long-term storage devices like Hard Disks or Solid-State Drives?"
- A. RAM serves as non-volatile long-term storage, whereas hard disks act as volatile working memory.
- B. RAM is volatile memory that loses all stored data when powered off, whereas hard disks provide non-volatile storage that retains data.
- C. RAM carries out CPU arithmetic operations, whereas hard disks determine the clock speed of motherboard buses.
- D. RAM connects local hosts together across a network, whereas hard disks translate hexadecimal addresses.
Correct Answer: B

Question 3: "3. Which statement accurately describes the main characteristic and organizational role of an Enterprise Resource Planning (ERP) system?"
- A. It is an open-source operating system designed to run on personal computers.
- B. It is a single-user spreadsheet application designed for localized financial calculations.
- C. It is an enterprise software application that uses a centralized database to integrate functions across an entire organization.
- D. It is utility software that filters incoming network packets to secure web servers.
Correct Answer: C

Question 4: "4. In a relational database, how is a logical relationship established between two separate tables?"
- A. By placing a Foreign Key in one table that connects to the Primary Key of another table.
- B. By locking both tables in an unstructured NoSQL document framework.
- C. By storing qualitative metadata inside an isolated data dictionary.
- D. By creating a composite index within a single-user spreadsheet file.
Correct Answer: A

Question 5: "5. What is the key functional difference between a network switch and a network router?"
- A. A switch converts analog voice signals into digital packets, whereas a router translates domain names to IP addresses.
- B. A switch connects hosts within a single Local Area Network (LAN), whereas a router directs traffic between different networks.
- C. A switch creates encrypted VPN tunnels, whereas a router manages CPU clock cycles across motherboard traces.
- D. A switch enforces public key cryptography, whereas a router compresses contiguous groups of IPv6 zeroes.
Correct Answer: B

**What was genereated:** Lovable generated the initial interactive CS 111 Quiz web app featuring the welcome and setup screen (with username validation and 1–100 target score checks), the 5 one-by-one multiple-choice questions with blank/invalid input handling, and the final results screen comparing guesses against the answer key.
