
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    matricula VARCHAR(30) NOT NULL UNIQUE,
    senha_hash VARCHAR(255) NOT NULL,
    perfil ENUM('ATENDENTE', 'GERENTE') NOT NULL DEFAULT 'ATENDENTE',
    ativo BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS guiches (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS senhas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    numero VARCHAR(30) NOT NULL UNIQUE,
    tipo ENUM('SP', 'SG', 'SE') NOT NULL,
    sequencia_dia INT NOT NULL,
    data_referencia DATE NOT NULL,
    status ENUM(
        'EMITIDA',
        'AGUARDANDO',
        'CHAMADA',
        'CHAMADA_NOVAMENTE',
        'EM_ATENDIMENTO',
        'ATENDIDA',
        'NAO_COMPARECEU',
        'DESCARTADA'
    ) NOT NULL DEFAULT 'EMITIDA',
    data_emissao DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uk_sequencia_tipo_dia (
        data_referencia,
        tipo,
        sequencia_dia
    )
);

CREATE TABLE IF NOT EXISTS atendimentos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    senha_id INT NOT NULL UNIQUE,
    usuario_id INT NOT NULL,
    guiche_id INT NOT NULL,
    primeira_chamada DATETIME,
    segunda_chamada DATETIME,
    inicio_atendimento DATETIME,
    fim_atendimento DATETIME,

    FOREIGN KEY (senha_id) REFERENCES senhas(id),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (guiche_id) REFERENCES guiches(id)
);
