-- Vincula cada conversa a uma tarefa (opcional).
-- ON DELETE SET NULL: apagar a tarefa não apaga a conversa.
ALTER TABLE conversations ADD COLUMN task_id INTEGER REFERENCES tasks(id) ON DELETE SET NULL;
