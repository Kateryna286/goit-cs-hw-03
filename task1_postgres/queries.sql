-- 1. Усі завдання певного користувача (за user_id = 1)
SELECT * FROM tasks WHERE user_id = 1;

-- 2. Завдання зі статусом 'new'
SELECT *
FROM tasks
WHERE status_id = (SELECT id FROM status WHERE name = 'new');

-- 3. Оновити статус завдання (id = 5) на 'in progress'
UPDATE tasks
SET status_id = (SELECT id FROM status WHERE name = 'in progress')
WHERE id = 5;

-- 4. Користувачі без завдань
SELECT *
FROM users
WHERE id NOT IN (SELECT DISTINCT user_id FROM tasks);

-- 5. Додати нове завдання користувачу (user_id = 1)
INSERT INTO tasks (title, description, status_id, user_id)
VALUES (
  'New task title',
  'Optional description here',
  (SELECT id FROM status WHERE name = 'new'),
  1
);

-- 6. Усі незавершені завдання
SELECT t.*
FROM tasks t
JOIN status s ON s.id = t.status_id
WHERE s.name <> 'completed';

-- 7. Видалити завдання (id = 10)
DELETE FROM tasks WHERE id = 10;

-- 8. Користувачі з певною частиною email (наприклад, 'example')
SELECT * FROM users WHERE email ILIKE '%example%';

-- 9. Оновити ім’я користувача (id = 3)
UPDATE users SET fullname = 'Updated Name' WHERE id = 3;

-- 10. Кількість завдань за статусами
SELECT s.name AS status, COUNT(t.id) AS task_count
FROM status s
LEFT JOIN tasks t ON t.status_id = s.id
GROUP BY s.name
ORDER BY s.name;

-- 11. Завдання користувачів з певним доменом email ('@example.com')
SELECT t.*
FROM tasks t
JOIN users u ON u.id = t.user_id
WHERE u.email ILIKE '%@example.com';

-- 12. Завдання без опису
SELECT * FROM tasks WHERE description IS NULL OR description = '';

-- 13. Користувачі та їхні завдання у статусі 'in progress'
SELECT u.id AS user_id, u.fullname, t.id AS task_id, t.title
FROM users u
JOIN tasks t ON t.user_id = u.id
JOIN status s ON s.id = t.status_id
WHERE s.name = 'in progress'
ORDER BY u.id;

-- 14. Користувачі + кількість їхніх завдань
SELECT u.id, u.fullname, COUNT(t.id) AS tasks_count
FROM users u
LEFT JOIN tasks t ON t.user_id = u.id
GROUP BY u.id, u.fullname
ORDER BY u.id;
