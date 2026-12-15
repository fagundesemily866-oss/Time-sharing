clock = int(input("Digite o clock do processador (ms):"))

jobs=[
    int(input("Digite o tempo do Job 1 (ms):")),
    int(input("Digite o tempo do Job 2 (ms):"))

]

while sum(jobs) > 0:
    for i in range(2):
        if jobs[i] > 0:
            tempo = min(clock, jobs[i])
            print(f"Job {i + 1} executando por {tempo} ms")
            jobs[i] -=tempo
        
    print("Todos os Jobs foram finalizados!")