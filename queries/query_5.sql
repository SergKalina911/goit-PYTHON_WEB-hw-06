-- які курси читає певний викладач (t.id = 1)
SELECT sub.subject_name
FROM subjects sub
JOIN teachers t ON sub.teacher_id = t.id
WHERE t.id = 1;
