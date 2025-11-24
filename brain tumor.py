print("=== Brain Tumor Detection System (Console Version) ===")

# List of symptom questions
questions = [
    "Do you have frequent headaches? (yes/no): ",
    "Do you feel nausea or vomiting? (yes/no): ",
    "Do you have blurry or double vision? (yes/no): ",
    "Are you having memory or speech issues? (yes/no): ",
    "Have you experienced seizures? (yes/no): "
]

# Risk scores for each question
risk_scores = [1, 1, 2, 2, 3]

total_score = 0
index = 0

# Using while loop to ask questions
while index < len(questions):
    answer = input(questions[index]).lower()
    
    # Validate input using loop
    while answer not in ["yes", "no"]:
        print("Invalid input. Please enter YES or NO.")
        answer = input(questions[index]).lower()

    # If answer is yes, add risk score
    if answer == "yes":
        total_score += risk_scores[index]
    
    index += 1

# Display diagnosis result
print("\n=== Diagnosis Result ===")
print(f"Total Risk Score: {total_score}")

if total_score <= 1:
    print("No major symptoms detected. Tumor risk is LOW.")
elif total_score <= 4:
    print("Some symptoms detected. Tumor risk is MODERATE.")
else:
    print("Multiple high-risk symptoms detected! Tumor risk is HIGH.")
    print("Please consult a medical professional immediately.")

print("\nThank you for using the Brain Tumor Detection System.")