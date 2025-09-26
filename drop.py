import sqlite3
conexao = sqlite3.connect('clinica.db')
cursor = conexao.cursor()


cursor.execute("DROP TABLE Agendamento ")
cursor.close()
conexao.commit()
conexao.close()