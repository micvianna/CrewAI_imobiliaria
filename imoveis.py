import csv
import random

# Definições para geração de imoveis ficticios

enderecos = [
    "Rua das Flores, 123, São Paulo, SP",
    "Avenida Brasil, 456, Rio de Janeiro, RJ",
    "Praça da Sé, 789, Salvador, BA",
    "Alameda Santos, 101, Belo Horizonte, MG",
    "Rua XV de Novembro, 202, Curitiba, PR",
    "Avenida Paulista, 303, São Paulo, SP",
    "Rua da Praia, 404, Porto Alegre, RS",
    "Avenida Atlântica, 505, Rio de Janeiro, RJ",
    "Rua do Comércio, 606, Recife, PE",
    "Avenida Central, 707, Fortaleza, CE"
    ]

tipos_imoveis = ["Apartamento", "Casa", "Cobertura", "Loft", "Studio"]

# Criando um arquivo CSV e alimentando com dados ficticios

arquivo_csv = "files/imoveis.csv"

with open(arquivo_csv, mode='w', newline="", encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Endereço", "Preço", "Quartos",
                     "Banheiros", "Metragem", "Tipo"])

    for i in range(1, 21): # Gera 20 imoveis ficticios
        endereco = random.choice(enderecos)
        preco = random.randint(200000, 2000000) #  Preço entre 200k e 2M
        quartos = random.randint(1, 5)
        banheiros = random.randint(1, 5)
        metragem = random.randint(40, 300)  #  Metragem entre 40m² e 300m²
        tipo = random.choice(tipos_imoveis)

        writer.writerow([i, endereco, preco, quartos,
                         banheiros, metragem, tipo])


print(f"Arquivo {arquivo_csv} criado com dados sucesso!")

