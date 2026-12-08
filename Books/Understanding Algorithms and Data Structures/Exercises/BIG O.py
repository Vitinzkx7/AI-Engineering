# Agenda usando dicionário (Chave: Nome, Valor: Telefone)
agenda = {
    "Ana": "1198888-1111",
    "Bruno": "2197777-2222",
    "Carlos": "3196666-3333",
    "Diana": "4195555-4444"
}

def buscar_hash(agenda, nome):
    # O método .get() busca a chave diretamente na memória: O(1)
    return agenda.get(nome, "Contato não encontrado")

print(buscar_hash(agenda, "Carlos")) # Saída: 3196666-3333
