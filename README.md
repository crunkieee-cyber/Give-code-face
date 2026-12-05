# Give-code-face
## Test Results

| Test Case | Inputs Used | Python (`main.py`) Output | Web App Output |
| :--- | :--- | :--- | :--- |
| **1. Normal (Target Met)** | Username: `Mikel`, Target: `60`, Answers: `B, B, C, A, B` | `"Nice username!!"`, `GRADE: 100.0%`, `"Congratulations Mikel, target met, WELL DONE!"` | *(Fill in after Part 2)* |
| **2. Normal (Target Missed)** | Username: `Mikel1`, Target: `80`, Answers: `B, B, A, D, C` | `"That is such a cool username!"`, `GRADE: 40.0%`, `"Unfortunately Mikel1 you couldn't meet your target score :). Better luck next time."` | *(Fill in after Part 2)* |
| **3. Boundary (Exact Tie)** | Username: `Mikel`, Target: `60`, Answers: `B, B, C, D, C` | `"Nice username!!"`, `GRADE: 60.0%`, `"Congratulations Mikel, target met, WELL DONE!" | *(Fill in after Part 2)* |
| **4. Bad Target Input** | Username: `Mikel`, Target: `0`, then `60` | `"Nice username!!"`, `"Target grade is out of range"` (re-prompts), then `"Hope you meet your target score. GOOD LUCK!!"` after `60` | *(Fill in after Part 2)* |
| **5. Blank & Invalid Quiz Answer** | Username: `Mikel`, Target: `60`, Answers: `[Enter]`, `Z`, `b`, `A`, `B` | `"Nice username!!"`, `"Unfortunately Mikel you couldn't meet your target score :). Better luck next time."`, Q1: `"No option was selected"`, Q2: `"Invalid Option!"`, Q4&5: `"CORRECT!"`, `GRADE: 40.0%` | *(Fill in after Part 2)* |
| **6. Blank Username** | Username: `""` (empty), then `"Mikel"` | Rejects empty username, prints `"Please enter your username:"`, Re-prompted `"Please enter your username: "` then accepts valid username | ` then displayed `"Nice username!!"` | *(Fill in after Part 2)* |
