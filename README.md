# Give-code-face

## Details
- **Name:** Mikel Dwaah Boakye
- **Cohort:** CS111 c2030 Cohort D
- **Selected Brief:** Quiz game (Asks five questions on a CS 111 topic, one after another, gives feedback
on each answer, and prints the final score with a message based on it)

## How to Run `main.py`
1. Ensure Python 3 is installed on your computer.
2. Clone or download this repository and open a terminal inside the project folder.
3. Run the script using:
   ```bash
   python main.py

## CS111 Quiz App
**App URL:** https://cs111-quiz-and-why.lovable.app

## Test Results
Both the Python terminal script (`main.py`) and the Lovable web frontend were tested against the same 6 cases to confirm identical validation and scoring behavior:

| Test Case | Inputs Used | Expected Behavior | Python (`main.py`) Output | Web App Output |
| :--- | :--- | :--- | :--- | :--- |
| **1. Blank Username** | Username: `""` (empty), then `"Mikel"` | Rejects empty username, prints `"Please enter your username:"`, then accepts valid username | Re-prompted `"Please enter your username: "` then displayed `"Nice username!!"` | Re-prompted `"Enter your username:"` then displayed `"Nice username!!"` |
| **2. Target Met** | Username: `"Mikel"`, Target: `60`, Answers: `B, B, C, A, B` | Letters-only greeting, calculates `100.0%`, displays target-met message | `"Nice username!!"`, `GRADE: 100.0%`, `"Congratulations Mikel, target met, WELL DONE!"` | `"Nice username!!"`, `GRADE: 100.0%`, `"Congratulations Mikel, target met, WELL DONE!"` |
| **3. Target Missed** | Username: `"Mikel12"`, Target: `80`, Answers: `B, A, D, C, A` | Alphanumeric greeting, calculates `20.0%`, displays target-missed message | `"That is such a cool username!"`, `GRADE: 20.0%`, `"Unfortunately Mikel12 you couldn't meet your target score :). Better luck next time."` | `"That is such a cool username!"`, `GRADE: 20.0%`, `"Unfortunately Mikel12 you couldn't meet your target score :). Better luck next time."` |
| **4. Exact Tie** | Username: `"Ama"`, Target: `60`, Answers: `B, B, C, D, A` | Calculates `60.0%`, counts tie (`grade >= target_grade`) as meeting target | `GRADE: 60.0%`, `"Congratulations Ama, target met, WELL DONE!"` | `GRADE: 60.0%`, `"Congratulations Ama, target met, WELL DONE!"` |
| **5. Out-of-Range Target** | Username: `"Kojo"`, Target: `0` (then `150`, then `50`) | Rejects values `< 1` or `> 100` until a valid percentage is entered | Printed `"Target grade is out of range"` twice, then accepted `50` | Printed `"Target grade is out of range"` twice, then accepted `50` |
| **6. Blank & Invalid Answers** | Username: `"Esi"`, Target: `40`, Answers: `""`, `"E"`, `"9"`, `"A"`, `"B"` | Flags blank as `"No option was selected"` and non-A/B/C/D as `"Invalid Option!"` with `0` points | Flagged `""` and `"E"`/`"9"` without awarding points; scored `40.0%` (`"Congratulations Esi, target met, WELL DONE!"`) | Flagged `""` and `"E"`/`"9"` without awarding points; scored `40.0%` (`"Congratulations Esi, target met, WELL DONE!"`) |

## Reflection





