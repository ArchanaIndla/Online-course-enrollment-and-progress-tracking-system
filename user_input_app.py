# user_input_app.py
import sqlite3

# Connect to the database (assumes 'online_learning.db' exists from previous setup)
conn = sqlite3.connect('online_learning.db')
cursor = conn.cursor()

def add_student():
    name = input("Enter student name: ")
    email = input("Enter student email: ")
    reg_date = input("Enter registration date (YYYY-MM-DD): ")
    try:
        cursor.execute("INSERT INTO Students (name, email, registration_date) VALUES (?, ?, ?)", (name, email, reg_date))
        conn.commit()
        print("Student added successfully.")
    except sqlite3.IntegrityError:
        print("Error: Email already exists.")

def enroll_student():
    student_id = int(input("Enter student ID: "))
    course_id = int(input("Enter course ID: "))
    enroll_date = input("Enter enrollment date (YYYY-MM-DD): ")
    try:
        cursor.execute("INSERT INTO Enrollments (student_id, course_id, enrollment_date) VALUES (?, ?, ?)", (student_id, course_id, enroll_date))
        conn.commit()
        print("Enrollment added successfully.")
    except sqlite3.IntegrityError:
        print("Error: Student already enrolled in this course.")

def update_progress():
    student_id = int(input("Enter student ID: "))
    lesson_id = int(input("Enter lesson ID: "))
    completion_date = input("Enter completion date (YYYY-MM-DD) or leave blank: ") or None
    score = input("Enter score (optional, e.g., 95.0): ")
    score = float(score) if score else None
    try:
        cursor.execute("INSERT OR REPLACE INTO Progress (student_id, lesson_id, completion_date, score) VALUES (?, ?, ?, ?)", (student_id, lesson_id, completion_date, score))
        conn.commit()
        print("Progress updated successfully.")
    except sqlite3.Error as e:
        print(f"Error: {e}")

def submit_assessment():
    student_id = int(input("Enter student ID: "))
    assessment_id = int(input("Enter assessment ID: "))
    score = float(input("Enter score: "))
    submission_date = input("Enter submission date (YYYY-MM-DD): ")
    try:
        cursor.execute("INSERT OR REPLACE INTO Student_Assessments (student_id, assessment_id, score, submission_date) VALUES (?, ?, ?, ?)", (student_id, assessment_id, score, submission_date))
        conn.commit()
        print("Assessment submitted successfully.")
    except sqlite3.Error as e:
        print(f"Error: {e}")

def view_students():
    cursor.execute("SELECT * FROM Students")
    rows = cursor.fetchall()
    print("\nStudents:")
    for row in rows:
        print(row)

def view_courses():
    cursor.execute("SELECT * FROM Courses")
    rows = cursor.fetchall()
    print("\nCourses:")
    for row in rows:
        print(row)

def main():
    while True:
        print("\n--- Online Learning Platform Menu ---")
        print("1. Add Student")
        print("2. Enroll Student in Course")
        print("3. Update Lesson Progress")
        print("4. Submit Assessment")
        print("5. View Students")
        print("6. View Courses")
        print("7. Exit")
        choice = input("Choose an option: ")
        
        if choice == '1':
            add_student()
        elif choice == '2':
            enroll_student()
        elif choice == '3':
            update_progress()
        elif choice == '4':
            submit_assessment()
        elif choice == '5':
            view_students()
        elif choice == '6':
            view_courses()
        elif choice == '7':
            break
        else:
            print("Invalid choice. Try again.")
    
    conn.close()
    print("Goodbye!")

if __name__ == "__main__":
    main()