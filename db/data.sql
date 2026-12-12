
TRUNCATE comments, incidents, users RESTART IDENTITY;


INSERT INTO users (name, email) VALUES
    ('user1', 'user1@example.com'),
    ('user2', 'user2@example.com'),
    ('user3', 'user3@example.com'),
    ('user4', 'user4@example.com'),
    ('user5', 'user5@example.com');



INSERT INTO incidents (title, description, priority, status, created_by, assigned_to) VALUES
    ('title1',  'description1',  'low',      'open',        1, NULL),
    ('title2',  'description2',  'medium',   'open',        2, 3),
    ('title3',  'description3',  'high',     'in_progress', 3, 4),
    ('title4',  'description4',  'critical', 'in_progress', 4, 5),
    ('title5',  'description5',  'low',      'resolved',    5, 1),
    ('title6',  'description6',  'medium',   'resolved',    1, 2),
    ('title7',  'description7',  'high',     'closed',      2, 3),
    ('title8',  'description8',  'critical', 'open',        3, NULL),
    ('title9',  NULL,            'medium',   'open',        4, NULL),
    ('title10', 'description10', 'high',     'closed',      5, 4);


INSERT INTO comments (incident_id, user_id, comment) VALUES
    (1, 2, 'comment1'),
    (1, 1, 'comment2'),
    (2, 3, 'comment3'),
    (2, 2, 'comment4'),
    (2, 3, 'comment5'),
    (3, 4, 'comment6'),
    (3, 3, 'comment7'),
    (4, 5, 'comment8'),
    (4, 4, 'comment9'),
    (5, 1, 'comment10'),
    (5, 5, 'comment11'),
    (6, 2, 'comment12'),
    (7, 3, 'comment13'),
    (7, 2, 'comment14'),
    (8, 1, 'comment15');