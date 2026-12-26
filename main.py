import numpy as np
f = np.loadtxt("temps_10days.txt", comments="#")

print(f"средняя температура = {f.mean()}")
print(f"минимальная температура = {f.min()}")
print(f"максимальная температура = {f.max()}")

print(f"сколько часов t > 25 && t < 18 = {f[f>25].sum()}, {f[f<18].sum()}")

s = f.reshape(10, 24)

k=1
for i in s.mean(axis=1):
    print(f"средняя температура {k}-го дня = {i}")
    k+=1
k1 = 1
for j in s:
    print(f"индекс самого жаркого часа в {k1}-й день = {j.argmax()} час")
    k1+=1
#dsasadc
