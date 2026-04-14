-- середній бал у групах з певного предмета (g.subject_id = 1)
SELECT gr.group_name, AVG(g.grade) AS avg_grade
FROM grades g
JOIN students s ON g.student_id = s.id
JOIN groups gr ON s.group_id = gr.id
WHERE g.subject_id = 1
GROUP BY gr.id;
