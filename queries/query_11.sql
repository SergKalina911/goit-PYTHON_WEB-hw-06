-- Завдання 11: Середній бал, який певний викладач ставить певному студентові
-- Використовуємо параметри: s.id = 1, t.id = 1
SELECT s.name AS student_name, t.name AS teacher_name, AVG(g.grade) AS avg_grade
FROM grades g
JOIN students s ON g.student_id = s.id
JOIN subjects sub ON g.subject_id = sub.id
JOIN teachers t ON sub.teacher_id = t.id
WHERE s.id = 1 AND t.id = 1
GROUP BY s.id, t.id;

