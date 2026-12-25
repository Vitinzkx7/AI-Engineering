def sauda(nome):
    print("Olá," + nome + "!")
    sauda2(nome)
    print("Preparando para dizer tchau...")
    tchau()

def sauda2(nome):
    print("Como vai você," + nome + "?")

def tchau():
    print("Ok, Tchau!")