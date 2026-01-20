# insert_data.py
import sqlite3

# Connect to existing database
conn = sqlite3.connect('online_learning.db')
cursor = conn.cursor()

# Insert sample data
cursor.executescript('''
INSERT OR IGNORE INTO Students (name, email, registration_date) VALUES
('Alice Johnson', 'alice@example.com', '2023-01-15'),
('Bob Smith', 'bob@example.com', '2023-02-10'),
('Charlie Brown', 'charlie@example.com', '2023-03-05');

INSERT OR IGNORE INTO Courses (title, description, instructor, duration_hours, created_date) VALUES
('Introduction to SQL', 'Learn basics of SQL queries.', 'Dr. Data', 20, '2023-01-01'),
('Advanced Python', 'Deep dive into Python programming.', 'Prof. Code', 30, '2023-01-10');

INSERT OR IGNORE INTO Enrollments (student_id, course_id, enrollment_date, status) VALUES
(1, 1, '2023-01-20', 'completed'),
(2, 1, '2023-02-15', 'in_progress'),
(3, 2, '2023-03-10', 'enrolled');

INSERT OR IGNORE INTO Modules (course_id, title, order_in_course) VALUES
(1, 'Basics of Databases', 1),
(1, 'Writing Queries', 2),
(2, 'Object-Oriented Python', 1);

INSERT OR IGNORE INTO Lessons (module_id, title, content, duration_minutes, order_in_module) VALUES
(1, 'What is a Database?', 'Intro text or URL', 30, 1),
(2, 'SELECT Statements', 'Query examples', 45, 1),
(3, 'Classes and Objects', 'Python code', 60, 1);

INSERT OR IGNORE INTO Progress (student_id, lesson_id, completion_date, score) VALUES
(1, 1, '2023-01-25', 95.0),
(1, 2, '2023-01-30', 88.0),
(2, 1, '2023-02-20', NULL);

INSERT OR IGNORE INTO Assessments (course_id, title, type, max_score, due_date) VALUES
(1, 'SQL Basics Quiz', 'quiz', 100.0, '2023-02-01'),
(2, 'Python Assignment', 'assignment', 50.0, '2023-04-01');

INSERT OR IGNORE INTO Student_Assessments (student_id, assessment_id, score, submission_date) VALUES
(1, 1, 92.0, '2023-01-31'),
(2, 1, 78.0, '2023-02-02');
''')

# Commit and close
conn.commit()
conn.close()

print("Sample data inserted successfully.")