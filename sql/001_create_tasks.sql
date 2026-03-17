CREATE TABLE oc_ai_tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    source VARCHAR(32),
    author VARCHAR(255),
    intent VARCHAR(64),
    text TEXT,
    url TEXT,
    status ENUM('new','processing','done','error') DEFAULT 'new',
    result TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);