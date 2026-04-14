-- Завдання 12: Оцінки студентів у певній групі з певного предмета на останньому занятті
-- Використовуємо параметри: group_id = 1, subject_id = 1
SELECT s.name, g.grade, g.date_of
FROM grades g
JOIN students s ON g.student_id = s.id
WHERE s.group_id = 1 AND g.subject_id = 1
AND g.date_of = (
    SELECT MAX(g2.date_of)
    FROM grades g2
    JOIN students s2 ON g2.student_id = s2.id
    WHERE g2.subject_id = 1 AND s2.group_id = 1
);

