#Comentários se vocês quiserem

print(10+20)
print(1+1.2)
a = 10
b = 20
print(a+b)

#modo interativo

# O interpretador Python pode executar em modo que possibilite 
# o desenvolvedor a escrever código, e ver o resultado na hora

# Existem duas formas de iniciar o modo interativo:
# 1. chamando apenas o interpretador (python)
# 2. executando o script com a flag -i (python -i app.py)

# dir - sem argumentos, retorna a lista de nomes do escopo local atual.
# com argumentos, retorna uma lista de atributos válidos para o objeto

# help - invoca o sistema de ajuda integrado. É possível fazer buscas em modo interativo
# ou informar por parâmetro qual o nome do módulo, função, classe, método ou variável.

# Variáveis: em linguagens de programação podemos definir valores
# que podem sofrer alterações no decorrer da execução do 
# programa. Esses valores recebem o nome de variáveis, pois
# eles nascem com um valor e não necessariamente dever permanecer
# com o mesmo durante a execução do programa

idade = 15
name = "Vitor"
# print(f'Meu nome é {name} e eu tenho {idade} anos')

idade, name = (14, 'Guilherme')
print(f'Meu nome é {name} e eu tenho {idade} anos')

# Contantes => assim como as variáveis, constantes são utilizadas
# para armazenar valores. Uma constante nasce com um valor e permanece
# com ele até o final da execução do programa, ou seja, o valor é imutável

NUMERO_PI = 3.1415

# boas práticas!
# O padrão de nomes no Python é snake case
# deve escolher nomes sugestivos (ou seja, que lendo o nome da variável,
#                                 sei o que ela significa)
# nome de constantes todo em maiúsculos

# ===== convenções existentes ======

# Camel case 
primeiroNomePessoa = "Nicolas"

# Pascal case
PrimeiroNomePessoa = "Nicolas"

#Snake case
primeiro_nome_pessoa = "Nicolas"

#Screaming snake case
PRIMEIRO_NOME_PESSOA = "Nicolas"

# Kebab case
# primeiro-nome-pessoa = "Nicolas"

# Screaming kebab case
# PRIMEIRO-NOME-PESSOA = "Nicolas"

# Em python
# snake case para variáveis, funções e métodos
# PascalCase para classes
# SCREAMING_SNAKE_CASE para constantes

preco = 10
preco_convertido = float(preco)
preco_dividido = preco/2
print(preco)
print(preco_convertido)
print(preco_dividido)

preco_inteiro = 5.8//2 #2.9
print(preco_inteiro) #2.0
preco_inteirissimo = int(5.9)
print(preco_inteirissimo)

idade_nicolas = "14"
print(type(idade_nicolas))
idade_int = int(idade_nicolas)
print(type(idade_int))

# nome_convertido = float(primeiro_nome_pessoa)
# ValueError: could not convert string to float: 'Nicolas'



