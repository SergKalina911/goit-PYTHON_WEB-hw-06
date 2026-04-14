-- список курсів, які певному студенту читає певний викладач 
-- (наприклад, g.student_id = 1 та sub.teacher_id = 1)

SELECT DISTINCT sub.subject_name
FROM grades g
JOIN subjects sub ON g.subject_id = sub.id
WHERE g.student_id = 1 AND sub.teacher_id = 1;
