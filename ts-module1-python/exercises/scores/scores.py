# The program will read a file named scores.csv, containing student names and their scores, then calculate: mean, median, top student, and bottom student
import csv
import statistics

with open("scores.csv") as file:
    reader = csv.DictReader(file)
    scores =[]
    students = []
    for row in reader:
        score = row["score"]
        score = int(score)
        scores.append(score)
        students.append({"Name" : row["Name"], "Score" : score})
    mean_score = statistics.mean(scores)
    print("The mean is: ", mean_score)
    median_score = statistics.median(scores)
    print("The median is: ", median_score)
    top_student = max(students, key=lambda student: student["Score"])
    print("The top student is: ", top_student["Name"], "with a score of", top_student["Score"])
    bottom_student = min(students, key=lambda student: student["Score"])
    print("The bottom student is: ", bottom_student["Name"], "with a score of", bottom_student["Score"])