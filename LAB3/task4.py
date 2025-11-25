#define a function highest_grade that accepts a dictionary with student names as keys and their grades as values.Use  the max() function  to find the student with the highest grade. Test the fiuinctio  with a sample dictionary.

def highest_grade(grades_dict):
    if not grades_dict:
        return None, None
    highest_student = max(grades_dict, key=grades_dict.get)
    highest_score = grades_dict[highest_student]
    return highest_student, highest_score


grades = {
    "Alice": 85,
    "Daniel": 95,
    "Bob": 92,
    "Charlie": 78,
}

student, score = highest_grade(grades)
if student:
    print(f"The highest grade is {score} by {student}.")
else:
    print("No grades available to evaluate.")

sorted_grades = sorted(grades.items())

for student, score in sorted_grades:
    print(f"{student}: {score}")