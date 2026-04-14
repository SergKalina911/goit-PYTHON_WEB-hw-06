-- список курсів, які відвідує студент (наприклад, g.student_id = 1)
SELECT DISTINCT sub.subject_name
FROM grades g
JOIN subjects sub ON g.subject_id = sub.id
WHERE g.student_id = 1;
