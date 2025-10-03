# Crie um dicionário chamado notas com as chaves: Matemática, Português, História. Atribua valores (notas) e exiba a média.
notas = {
    "Matemática": 8.5,
    "Português": 7.0,
    "História": 9.0
}
media = sum(notas.values()) / len(notas)
print(f"Média das notas: {media:.2f}")
