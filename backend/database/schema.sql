CREATE TABLE IF NOT EXISTS administradores (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    usuario VARCHAR(80) NOT NULL UNIQUE,
    senha_hash VARCHAR(255) NOT NULL,
    criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS sessoes (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    administrador_id BIGINT UNSIGNED NOT NULL,
    nome VARCHAR(100) NOT NULL,
    status ENUM('ativa', 'encerrada') NOT NULL DEFAULT 'ativa',
    criada_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    encerrada_em TIMESTAMP NULL DEFAULT NULL,
    CONSTRAINT fk_sessoes_administradores
        FOREIGN KEY (administrador_id) REFERENCES administradores(id)
        ON DELETE RESTRICT,
    INDEX idx_sessoes_administrador (administrador_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS convites (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    sessao_id BIGINT UNSIGNED NOT NULL UNIQUE,
    codigo_hash CHAR(64) NOT NULL UNIQUE,
    validade DATETIME NULL,
    ativo BOOLEAN NOT NULL DEFAULT TRUE,
    criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_convites_sessoes
        FOREIGN KEY (sessao_id) REFERENCES sessoes(id)
        ON DELETE CASCADE,
    UNIQUE KEY uq_convites_id_sessao (id, sessao_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS participantes (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    sessao_id BIGINT UNSIGNED NOT NULL,
    convite_id BIGINT UNSIGNED NOT NULL,
    nome VARCHAR(100) NOT NULL,
    status ENUM('pendente', 'aprovado', 'rejeitado', 'removido')
        NOT NULL DEFAULT 'pendente',
    solicitado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    respondido_em TIMESTAMP NULL DEFAULT NULL,
    CONSTRAINT fk_participantes_convites
        FOREIGN KEY (convite_id, sessao_id)
        REFERENCES convites(id, sessao_id)
        ON DELETE CASCADE,
    INDEX idx_participantes_sessao_status (sessao_id, status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
