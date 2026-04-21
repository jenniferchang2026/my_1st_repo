def if_pass(score):
    return score >= 60

def get_top_student(students):
    top_name = ""
    top_score = -1

    for student in students:
        if students[student] > top_score:
            top_score = students[student]
            top_name = student
    return top_name, top_score

scores = {}
total = 0
num = 0
while True:
    name = input("Name: ")
    if name == "q":
        break

    score = int(input("Score: "))
    scores[name] = score
    total = total + score
    num = num + 1

    if if_pass(score):
        print(f"{name}...PASS")
    else:
        print(f"{name}...FAILED")

print(f"Total {num} students & Averge={total/num}")

top_student, top_score = get_top_student(scores)
print(f"{top_student} get the highest score {top_score}")