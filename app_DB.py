import random
import sqlite3 as conector
import sqlite3


from faker import Faker
class AppBD:

    def __init__(self,nome_banco='clinica.db'):

            self.conexao=None
            self.cursor=None
            self.conectar_banco(nome_banco)

    def conectar_banco(self,nome_banco):
        try:
            self.conexao=conector.connect(nome_banco)
            self.cursor=self.conexao.cursor()
            print('Conexão com banco de dados aberta')
        except sqlite3.Error as E:
              print(f'Erro ao conectar ao banco de dados:{E}')



    def inserir_dados(self,nome,sexo,cpf,endereco,telefone):
        try:
            self.cursor.execute('''INSERT INTO Pacientes(nome,sexo,cpf,endereco,telefone)
                                    VALUES(?,?,?,?,?)''',(nome,sexo,cpf,endereco,telefone))
            self.conexao.commit()
            paciente_id= self.cursor.lastrowid
            print(f'Paciente cadastrado com sucesso: {paciente_id}')
            return paciente_id
        except sqlite3.Error as E:
            print(f'Erro ao cadastrar Paciente:{E}')
            return None


    def atualizar_dados(self,nome,sexo,cpf,endereco,telefone,_id):
        try:
            self.cursor.execute('''UPDATE Pacientes SET nome=?, sexo=?, cpf=?,endereco=?,telefone=? WHERE id=?''',
                                (nome,sexo,cpf,endereco,telefone,_id))
            self.conexao.commit()
            print('Dados atualizados com sucesso!')
        except sqlite3.Error as e:
            print(f'Erro ao atualizar dados:{e}')

    def selecionar_dados(self):
        try:
            self.cursor.execute('''SELECT * FROM Pacientes ORDER BY id''')
            pacientes=self.cursor.fetchall()
            return pacientes
        except sqlite3.Error as e:
            print(f'Erro ao selecionar paciente: {e}')

    def excluir_dados(self,_id):
        try:
            self.cursor.execute('''DELETE FROM Pacientes WHERE ID=?''', (_id,))
            self.conexao.commit()
            print('Dados excluidos com sucesso!')
        except sqlite3.Error as e:
            print(f'Erro ao excluir dados: {e}')

    def fechar_conexao(self):
        if self.conexao:
            self.conexao.close()
            print('conexão fechada')



class MultInsercao:
    def __init__(self,nome_banco='clinica.db'):
        self.conn=None
        self.cur=None
        self.conect_banco(nome_banco)

    def conect_banco(self,nome_banco):
        try:
            self.conn=conector.connect(nome_banco)
            self.cur=self.conn.cursor()
            print('Conexão com banco de dados aberta')
        except sqlite3.Error as E:
              print(f'Erro ao conectar ao banco de dados:{E}')


    def inserir(self,tabela,campos,valores):
        try:
            placeholders=','.join(['?']*len(valores))
            campos_str=','.join(campos)
            sql=f'INSERT INTO {tabela} ({campos_str}) VALUES ({placeholders})'
            self.cur.execute(sql,valores)
            self.conn.commit()
            return self.cur.lastrowid
        except sqlite3.Error as e:
            print(f'Erro ao inserir em {tabela}: {e}')

    def closeconn(self):
        if self.conn:
            self.conn.close()




if __name__=='__main__':

    App_BD= AppBD()
    fake=Faker('pt_BR')

    for _ in range(10):
        nome_paciente=fake.name()
        sexo_paciente=random.choice(['M','F'])
        cpf_paciente=fake.cpf()
        endereco_paciente=fake.address()
        telefone_paciente=fake.phone_number()
        App_BD.inserir_dados(nome_paciente,sexo_paciente,cpf_paciente,endereco_paciente,telefone_paciente)

    App_BD.fechar_conexao()