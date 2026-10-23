
CREATE DATABASE finanzas_db;


CREATE USER 'usuario_finanzas'@'localhost' IDENTIFIED BY 'Finanzas2026.*';


GRANT ALL PRIVILEGES ON finanzas_db.* TO 'usuario_finanzas'@'localhost';


FLUSH PRIVILEGES;