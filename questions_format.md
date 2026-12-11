# questions.json

A list of questions. Each question is an object:

```json
{
  "id": 1,
  "category": "Geography",
  "question": "What is the capital of Australia?",
  "options": ["Sydney", "Melbourne", "Canberra", "Perth"],
  "answer": "Canberra",
  "explain": "Canberra was built as the capital as a compromise between Sydney and Melbourne."
}
```

| Field | Rule |
|---|---|
| question | the text shown to the player |
| options | 2 or more different options (the starter file uses 4) |
| answer | exactly the text of one option, so shuffling the options never breaks it |
| category, explain, id | optional; explain is a nice thing to show after a wrong answer |

## Adding your own
1. Copy one question, change the text, and keep the commas between objects.
2. Check every fact in a reliable source (a textbook, an official site).
3. Run python -m unittest -v test_quiz: load_questions() refuses a question whose answer is not an option.
4. A JSON error like "Expecting ',' delimiter" gives a line number: look just above that line for a missing comma.
