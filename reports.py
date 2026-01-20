# reports.py
import sqlite3

# Connect to existing database
conn = sqlite3.connect('online_learning.db')
cursor = conn.cursor()

# Function to run and print reports
def run_report(query, title):
    print(f"\n{title}:")
    cursor.execute(query)
    rows = cursor.fetchall()
    for row in rows:
        print(row)

# Enrollment Summary Report
run_report('''
SELECT 
    c.title AS course_title,
    COUNT(e.enrollment_id) AS total_enrollments,
    SUM(CASE WHEN e.status = 'completed' THEN 1 ELSE 0 END) AS completed,
    SUM(CASE WHEN e.status = 'in_progress' THEN 1 ELSE 0 END) AS in_progress,
    SUM(CASE WHEN e.status = 'enrolled' THEN 1 ELSE 0 END) AS enrolled,
    SUM(CASE WHEN e.status = 'dropped' THEN 1 ELSE 0 END) AS dropped
FROM Courses c
LEFT JOIN Enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id, c.title
ORDER BY total_enrollments DESC;
''', "Enrollment Summary Report")

# Student Progress Report
run_report('''
SELECT 
    s.name AS student_name,
    c.title AS course_title,
    COUNT(DISTINCT l.lesson_id) AS total_lessons,
    COUNT(DISTINCT p.lesson_id) AS completed_lessons,
    ROUND((COUNT(DISTINCT p.lesson_id) * 1.0 / COUNT(DISTINCT l.lesson_id)) * 100, 2) AS completion_percentage
FROM Students s
JOIN Enrollments e ON s.student_id = e.student_id
JOIN Courses c ON e.course_id = c.course_id
LEFT JOIN Modules m ON c.course_id = m.course_id
LEFT JOIN Lessons l ON m.module_id = l.module_id
LEFT JOIN Progress p ON s.student_id = p.student_id AND l.lesson_id = p.lesson_id
GROUP BY s.student_id, s.name, c.course_id, c.title
ORDER BY completion_percentage DESC;
''', "Student Progress Report")

# Assessment Performance Report
run_report('''
SELECT 
    c.title AS course_title,
    a.title AS assessment_title,
    COUNT(sa.student_assessment_id) AS submissions,
    ROUND(AVG(sa.score), 2) AS average_score,
    ROUND((SUM(CASE WHEN sa.score >= 60 THEN 1 ELSE 0 END) * 1.0 / COUNT(sa.student_assessment_id)) * 100, 2) AS pass_rate_percentage
FROM Courses c
JOIN Assessments a ON c.course_id = a.course_id
LEFT JOIN Student_Assessments sa ON a.assessment_id = sa.assessment_id
GROUP BY c.course_id, c.title, a.assessment_id, a.title
ORDER BY average_score DESC;
''', "Assessment Performance Report")

# Overall Student Performance Report
run_report('''
SELECT 
    s.name AS student_name,
    COUNT(DISTINCT e.course_id) AS enrolled_courses,
    ROUND(AVG(p.score), 2) AS avg_lesson_score,
    ROUND(AVG(sa.score), 2) AS avg_assessment_score,
    SUM(CASE WHEN e.status = 'completed' THEN 1 ELSE 0 END) AS completed_courses
FROM Students s
LEFT JOIN Enrollments e ON s.student_id = e.student_id
LEFT JOIN Progress p ON s.student_id = p.student_id
LEFT JOIN Student_Assessments sa ON s.student_id = sa.student_id
GROUP BY s.student_id, s.name
ORDER BY avg_assessment_score DESC;
''', "Overall Student Performance Report")

# Close connection
conn.close()

print("\nAll reports generated.")