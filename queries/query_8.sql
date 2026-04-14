-- середній бал, який ставить певний викладач (t.id = 1)
SELECT t.name, AVG(g.grade) AS avg_grade
FROM grades g
JOIN subjects sub ON g.subject_id = sub.id
JOIN teachers t ON sub.teacher_id = t.id
WHERE t.id = 1
GROUP BY t.id;
