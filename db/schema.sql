DROP TABLE IF EXISTS comments;
DROP TABLE IF EXISTS incidents;
DROP TABLE IF EXISTS users;


CREATE TABLE users (
    id    INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name  VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE
);

CREATE TABLE incidents (
    id          INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title       VARCHAR(200) NOT NULL,
    description TEXT,
    priority    VARCHAR(20)  NOT NULL DEFAULT 'medium' CHECK (priority IN ('low', 'medium', 'high', 'critical')),
    status      VARCHAR(20)  NOT NULL DEFAULT 'open'   CHECK (status IN ('open', 'in_progress', 'resolved', 'closed')),
    created_by  INTEGER      NOT NULL REFERENCES users(id) ON DELETE RESTRICT,  -- quien la reporta
    assigned_to INTEGER               REFERENCES users(id) ON DELETE SET NULL,  -- opcional
    created_at  TIMESTAMPTZ  NOT NULL DEFAULT now(),
    updated_at  TIMESTAMPTZ  NOT NULL DEFAULT now()
);


CREATE TABLE comments (
    id          INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    incident_id INTEGER     NOT NULL REFERENCES incidents(id) ON DELETE CASCADE,  -- borrar incidencia => borra sus comentarios
    user_id     INTEGER     NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
    comment     TEXT        NOT NULL,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);