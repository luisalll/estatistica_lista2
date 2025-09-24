import statistics
import csv
import matplotlib.pyplot as plt

#Questão 3

cursos = ['Ciência da Computação', 'Engenharia da Computação', 
          'Sistemas de Informação', 'Inteligência Artificial']

#Para I. Distribuição de alunos por curso
CC = 0
EC = 0
SI = 0
IA = 0

#Para II. Distribuição percentual de gêneros
generos = ['Feminino', 'Masculino']
feminino = 0
masculino = 0

#Para III. Notas por curso
notas_CC = []
notas_EC = []
notas_SI = []
notas_IA = []

#Para IV. Frequência de idade em intervalos
idades = []

with open("dados_alunos.csv", 'r') as file:
    csvreader = csv.reader(file)

    #Pulando a primeira linha (linha com dados das colunas)
    colunas = next(csvreader)

    for row in csvreader:

        nota = float(row[2])

        #I. Quantidade de alunos por curso / III. Notas por curso
        if (row[0] == 'Ciencia da Computacao'):
            CC = CC + 1
            notas_CC.append(nota)
        elif (row[0] == 'Engenharia da Computacao'):
            EC = EC + 1
            notas_EC.append(nota)
        elif (row[0] == 'Sistemas de Informacao'):
            SI = SI + 1
            notas_SI.append(nota)
        else:
            IA = IA + 1
            notas_IA.append(nota)
        
        #II. Distribuição percentual de gêneros
        if (row[1] == 'F'):
            feminino = feminino + 1
        else:
            masculino = masculino + 1

        #IV. Frequência de idade em intervalos
        idade = int(row[3])
        idades.append(idade)
        
#Gráfico de barras para: I. Distribuição de alunos por curso
quantidade_cursos = [CC, EC, SI, IA]

plt.bar(cursos, quantidade_cursos, color = "red")
plt.xticks(cursos)
plt.ylabel(quantidade_cursos)
plt.title("Distribuição de alunos em cada curso")
plt.show()

#Gráfico de pizza para: II. Distribuição percentual de gêneros
valores = [feminino, masculino]

plt.pie(valores, labels=generos, autopct='%1.1f%%', shadow=False, startangle=90)
plt.title('Distribuição percentual de gêneros')
plt.show()

#Gráfico boxplot para: III. Notas por curso
notas = [notas_CC, notas_EC, notas_SI, notas_IA]
plt.boxplot(notas, labels=cursos, patch_artist=True, boxprops=dict(facecolor='peachpuff'), showmeans=True, meanprops={'marker':'x',
                                                                                                                       'markeredgecolor':'midnightblue',
                                                                                                                       'markersize':'4'})
plt.grid()
plt.title('Representação das notas por curso')
plt.show()

#Gráfico em barras para: IV. Frequência de idade em intervalos
plt.hist(idades, bins=11, color='skyblue', edgecolor='black')
plt.title('Frequência de idade em intervalos')
plt.grid()
plt.ylabel('Quantidade')
plt.ylabel('Idades')
plt.show()