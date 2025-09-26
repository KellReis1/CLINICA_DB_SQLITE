import sqlite3 as conector

def conectar_banco(nome_banco):
    conexao= conector.connect(nome_banco)
    return conexao

def criar_tabelas(conexao):
    cursor=conexao.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS Pacientes(
                    id INTEGER PRIMARY KEY AUTOINCREMENT UNIQUE,
                    nome TEXT NOT NULL,
                    sexo TEXT NOT NULL,
                    cpf VARCHAR(11) UNIQUE NOT NULL CHECK(LENGTH(cpf)>=11),
                    endereco TEXT NOT NULL,
                    telefone VARCHAR(20) CHECK(LENGTH(telefone)>=10) NOT NULL
                    )
                    ''')


    cursor.execute('''CREATE TABLE IF NOT EXISTS Convenio(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL
                    )''')


    cursor.execute('''CREATE TABLE IF NOT EXISTS Convenio_paciente(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    numero_carteirinha VARCHAR(50) NOT NULL,
                    id_paciente INTEGER NOT NULL,
                    plano TEXT NOT NULL,
                    id_convenio INTEGER NOT NULL,
                    FOREIGN KEY (id_paciente) REFERENCES Pacientes(id),
                    FOREIGN KEY (id_convenio) REFERENCES Convenio(id)
                    )''')


    cursor.execute('''CREATE TABLE IF NOT EXISTS Prontuario(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_paciente INTEGER NOT NULL,
                    FOREIGN KEY(id_paciente) REFERENCES Pacientes(id)
                    )''')


    cursor.execute('''CREATE TABLE IF NOT EXISTS Permissoes(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       permissoes_acesso VARCHAR NOT NULL
                       )''')


    cursor.execute(''' CREATE TABLE IF NOT EXISTS Funcionarios(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    cpf VARCHAR(11) UNIQUE NOT NULL CHECK(LENGTH (cpf)>=11),
                    funcao VARCHAR(50),
                    telefone VARCHAR(20) NOT NULL CHECK(LENGTH (telefone)>=10),
                    email TEXT UNIQUE NOT NULL,
                    senha TEXT NOT NULL,
                    data_adimissao DATE NOT NULL,
                    data_demissao DATE,
                    id_permissoes INTEGER NOT NULL,
                    FOREIGN KEY(id_permissoes) REFERENCES Permissoes(id)       
                    )''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS Atendimentos(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_prontuario INTEGER NOT NULL,
                    id_profissional INTEGER NOT NULL,
                    data TEXT NOT NULL,
                    observacoes TEXT,
                    FOREIGN KEY (id_prontuario) REFERENCES Prontuario(id),
                    FOREIGN KEY (id_profissional) REFERENCES Funcionarios(id)
                    )''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS Evolucoes(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_atendimento INTEGER,
                    data_evolução DATE NOT NULL,
                    descrição TEXT NOT NULL,
                    FOREIGN KEY (id_atendimento) REFERENCES Atendimentos(id)
                    )''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS Prescricao(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_atendimento INTEGER,
                    data_prescricao DATE NOT NULL,
                    descricao TEXT NOT NULL,
                    FOREIGN KEY (id_atendimento) REFERENCES Atendimentos(id)
 
                    )''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS Exames(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_atendimento INTEGER,
                    nome TEXT NOT NULL,
                    descricao TEXT NOT NULL,
                    FOREIGN KEY (id_atendimento) REFERENCES Atendimentos(id)
                    )''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS Procedimentos_Materiais(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tipo TEXT NOT NULL,
                    nome TEXT NOT NULL,
                    descricao TEXT,
                    preco_unitario INTEGER NOT NULL
                    )''')



    cursor.execute('''CREATE TABLE IF NOT EXISTS Atendimentos_procedimentos(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_atendimento INTEGER NOT NULL,
                    id_procedimento_material INTEGER NOT NULL,
                    quantidade INTEGER NOT NULL,
                    FOREIGN KEY(id_atendimento) REFERENCES Atendimentos(id),
                    FOREIGN KEY(id_procedimento_material) REFERENCES Procedimentos_Materiais(id)
                    )''')


    cursor.execute(''' CREATE TABLE IF NOT EXISTS Financeiro(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_atendimento_procedimento INTEGER NOT NULL,
                    pagamento INTEGER,
                    forma_pagamento TEXT,
                    faturamento INTEGER,
                    recibo TEXT,
                    FOREIGN KEY (id_atendimento_procedimento) REFERENCES Atendimentos_procedimentos(id)

                    )''')
    cursor.execute(''' CREATE TABLE IF NOT EXISTS Agendamento(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_paciente INTEGER NOT NULL,
                    id_profissional INTEGER NOT NULL,
                    data DATE NOT NULL,
                    horario TIME NOT NULL,
                    agendamento TEXT,
                    sala_consulta INTEGER NOT NULL,
                    especialidade TEXT NOT NULL,
                    FOREIGN KEY (id_paciente) REFERENCES Pacientes(id),
                    FOREIGN KEY (id_profissional) REFERENCES Funcionarios(id)  
                    )''')



    conexao.commit()

if __name__ == '__main__' :
    conexao=conectar_banco('clinica.db')
    criar_tabelas(conexao)

