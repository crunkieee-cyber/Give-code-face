## AI platforms used
- Google Gemini's Hydrogen model was used in defining the initial prompt for the web app created by lovable
- Google Gemini's Hydrogen model also helped in maneuvering the interface of github and  structuring markdown commands
- Lovable AI was used in vibe coding the web and and adjusting the user interface

## Prompt 1 - From Gemini into Lovable

Build a clean, modern, interactive single-page web application called "CS 111 Quiz" based on my revised Python quiz logic.

**Visual Design & Readability:**
- Use a soft, calm slate-blue/off-white background (`#F8FAFC`) with crisp white elevated cards (`#FFFFFF`), subtle borders, and dark charcoal text (`#0F172A`) so every question, option, and explanation has high contrast and is effortless to read.
- Use clear visual accents: deep navy/indigo primary buttons, emerald green feedback banners for correct answers, soft amber/red banners for incorrect or invalid inputs, and clean spacing between options.

Implement every single rule, validation check, question, option, explanation, and message below so the web app produces the exact same outputs as my Python script:

1. **Welcome & Setup Screen:**
   - Display the title: "WELCOME TO THE CS 111 QUIZ!!"
   - Display the instructions: "HOW TO PLAY & WIN: You will be asked 5 multiple-choice questions one by one. Select or type A, B, C, or D (uppercase or lowercase). Any other letter, number, or symbol counts as an invalid input and will not earn points. Each correct answer adds to your final percentage score—aim for 50% or higher to pass, and 80%+ for top marks!"
   - **Username Input:** Trim leading and trailing spaces. When submitted:
     - If empty (`""`): display "Please enter your username:" and keep the user on the setup screen until a non-empty username is entered.
     - Else if letters only (A–Z, a–z, no spaces or numbers): display "Nice username!!"
     - Else: display "That is such a cool username!"
   - **Target Score Percentage Input (1–100):**
     - If the entered number is less than 1, greater than 100, or empty: display "Target grade is out of range" and keep the user on the setup screen until a valid number between 1 and 100 is entered.
     - Once valid: display "Hope you meet your target score. GOOD LUCK!!" and start Question 1.

2. **5-Question Quiz Flow (One Question at a Time):**
   - Display each question with clickable A, B, C, D option cards AND a text input box + Submit button so users can also submit blank or custom typed responses (for validation testing):
     - If submitted blank: display "No option was selected", record "" as the guess, award 0 points, and show the answer explanation below.
     - If submitted with anything other than A, B, C, or D (case-insensitive): display "Invalid Option!", record the uppercase input, award 0 points, and show the answer explanation below.
     - If the uppercase answer matches the answer key: display "CORRECT!", record the uppercase answer, add 1 point, and show the short explanation below.
     - Otherwise: display "INCORRECT!", record the uppercase answer, award 0 points, and show the short explanation below.
   - After showing the feedback and explanation, let the user click a "Next Question" button (or "View Results" after Question 5).

3. **Results Screen:**
   - Calculate `grade = (correct_count / 5) * 100`, formatted to one decimal place (e.g., `100.0%`, `60.0%`, `40.0%`).
   - Display **GUESSES** and **ANSWERS** side by side so the user can compare their 5 responses against the answer key (`B, B, C, A, B`).
   - Display: `GRADE: {grade}%`
   - Compare `grade` against `target_grade`:
     - If `grade < target_grade`: display `"Unfortunately {user_name} you couldn't meet your target score :). Better luck next time."`
     - Else (`grade >= target_grade`, including an exact tie): display `"Congratulations {user_name}, target met, WELL DONE!"`
   - Include a "Play Again" button to reset the quiz.

Use these exact 5 questions, options, answer key, and short explanations:

Question 1: "1. Which of the following options correctly lists the five major components of an information system, distinguishing technology from non-technology elements?"
- A. Hardware, Software, Networks, Security, and Cloud
- B. Hardware, Software, Data, People, and Processes
- C. CPU, Memory, Storage, Operating System, and Web Browser
- D. Input, Processing, Output, Storage, and Feedback
Correct Answer: B
Explanation: An information system combines three technology components (Hardware, Software, Data) with two non-technology organizational components (People and Processes).

Question 2: "2. What is the primary operational distinction between Random-Access Memory (RAM) and long-term storage devices like Hard Disks or Solid-State Drives?"
- A. RAM serves as non-volatile long-term storage, whereas hard disks act as volatile working memory.
- B. RAM is volatile memory that loses all stored data when powered off, whereas hard disks provide non-volatile storage that retains data.
- C. RAM carries out CPU arithmetic operations, whereas hard disks determine the clock speed of motherboard buses.
- D. RAM connects local hosts together across a network, whereas hard disks translate hexadecimal addresses.
Correct Answer: B
Explanation: RAM provides fast, temporary working memory that clears when power is turned off (volatile), whereas hard disks and SSDs store files permanently even without power (non-volatile).

Question 3: "3. Which statement accurately describes the main characteristic and organizational role of an Enterprise Resource Planning (ERP) system?"
- A. It is an open-source operating system designed to run on personal computers.
- B. It is a single-user spreadsheet application designed for localized financial calculations.
- C. It is an enterprise software application that uses a centralized database to integrate functions across an entire organization.
- D. It is utility software that filters incoming network packets to secure web servers.
Correct Answer: C
Explanation: An ERP system unifies separate departments—such as finance, HR, manufacturing, and supply chain—around one shared central database so real-time data flows across the entire company.

Question 4: "4. In a relational database, how is a logical relationship established between two separate tables?"
- A. By placing a Foreign Key in one table that connects to the Primary Key of another table.
- B. By locking both tables in an unstructured NoSQL document framework.
- C. By storing qualitative metadata inside an isolated data dictionary.
- D. By creating a composite index within a single-user spreadsheet file.
Correct Answer: A
Explanation: A Foreign Key in a child table references the unique Primary Key of a parent table, linking related records together without duplicating data.

Question 5: "5. What is the key functional difference between a network switch and a network router?"
- A. A switch converts analog voice signals into digital packets, whereas a router translates domain names to IP addresses.
- B. A switch connects hosts within a single Local Area Network (LAN), whereas a router directs traffic between different networks.
- C. A switch creates encrypted VPN tunnels, whereas a router manages CPU clock cycles across motherboard traces.
- D. A switch enforces public key cryptography, whereas a router compresses contiguous groups of IPv6 zeroes.
Correct Answer: B
Explanation: A switch forwards frames between devices on the same local network (LAN) using MAC addresses, while a router connects separate networks together (such as your LAN to the internet) using IP addresses.

**Generated Output:** A single-page React web application styled with a high-contrast slate-and-white card layout, interactive A–D option buttons alongside a custom text input for edge-case validation, immediate feedback banners with 1–2 sentence concept explanations, and a side-by-side results comparison screen.

## Prompt 2 - Lovable
Apply these visual text edits:

    Change text from "50%" to "Exceed your target" (on element "strong" at "src/routes/index.tsx:166")
    Change text from "To pass" to "\n" (on element "span" at "src/routes/index.tsx:167")
    Change text from "Top marks" to "Excellent\u00a0\nperformance\n\n" (on element "span" at "src/routes/index.tsx:171")

## Prompt 3 - Lovable

align the text evenly and properly to look more appealing

## Prompt 4 - Lovable

i want this to be shown in the user input section that immediately the user is inputs them in it these statement under the input box and not on this page

## Prompt 5 - Lovable

i don't want the user to be able to click to select the answers but to type

## Prompt 6 - Lovable

i want that when the answer is given, if any spaces are entered before or after the answer it should be taken out

## Prompt 7 - Lovable

i want that when the answer is given, if any spaces are entered before or after the answer it should be taken out


