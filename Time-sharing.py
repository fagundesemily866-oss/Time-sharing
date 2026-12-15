
clock = int(input("Digite o clock do processador (ms): "))
quantidade = int(input("Digite a quantidade de Jobs: "))

jobs = []

for i in range(quantidade):
    tempo = int(input(f"Digite o tempo do Job {i + 1} (ms): "))
    jobs.append(tempo)

print("\n===== SIMULAÇÃO TIME-SHARING =====")

while sum(jobs) > 0:
    for i in range(quantidade):
        if jobs[i] > 0:
            execucao = min(clock, jobs[i])

            print(f"Job {i + 1} executando por {execucao} ms")

            jobs[i] -= execucao

            if jobs[i] == 0:
                print(f"Job {i + 1} finalizado!")

print("\nTodos os Jobs foram finalizados!")
