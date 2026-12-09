# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: [Hasan Mir]
# Date: [9/19/26]
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================
gradebook = {
   "Hasan": [85, 90, 78, 99],
   "Mahir": [92, 88, 95, 81],
   "Sami": [76, 82, 89, 59],
   "Haadi": [90, 85, 88, 70]
}


name = input("Enter a student name: ")
if name in gradebook:
   scores = gradebook[name]
  
   average = sum(scores) / len(scores)
   highest = max(scores)
   above_count = 0
   for s in scores:
       if s > average:
           above_count = above_count + 1
   sorted_scores = sorted(scores, reverse = True)


   print(f"Student: {name}")
   print(f"Scores: {scores}")
   print(f"Average: {average:.2f}")
   print(f"Highest score: {highest}")
   print(f"Number of scores above average: {above_count}")
   print(f"Sorted scores: {sorted_scores}")
else:
  
   print(f"Student {name} not found.")
  
   choice = input("Would you like to add this student? (Y/N): ")
   if choice.upper() == "Y":
  
       raw_scores = input("Enter quiz scores separated by commas: ")
       # Convert the input string into a list of integers split by commas
       scores = [int(x.strip()) for x in raw_scores.split(",")]
      
       gradebook[name] = scores
       print(name, "added!")
  
       average = sum(scores) / len(scores)
       highest = max(scores)
       above_count = 0
       for s in scores:
           if s > average:
               above_count = above_count + 1
       # Sort scores from greatest to least
       sorted_scores = sorted(scores, reverse=True)
       print(f"Student: {name}")
       print(f"Scores: {scores}")
       print(f"Average: {average:.2f}")
       print(f"Highest score: {highest}")
       print(f"Number of scores above average: {above_count}")
       print(f"Sorted scores (highest to lowest): {sorted_scores}")
