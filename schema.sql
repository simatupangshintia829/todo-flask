-- schema.sql
CREATE TABLE IF NOT EXISTS todos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    category TEXT NOT NULL, -- 'pribadi' atau 'riset'
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

