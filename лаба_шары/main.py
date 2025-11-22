import matplotlib.pyplot as plt
from math import pi
from scipy.stats import pearsonr

data = open("все_диам.txt").readlines()
data = [float(i.rstrip()) for i in data]
# data_mass = open("белые_масса.txt").readlines()
# data_mass = [float(i.rstrip()) for i in data_mass]
# ro = []
# for i in range(len(data_mass)):
#     ro.append(((6 * data_mass[i]) / (pi * data_diam[i] ** 3)) * 1000000)
# data = []
# for i in range(len(data_mass)):
#     data.append((data_mass[i], data_diam[i]))


# data = sorted(data, key=lambda x: x[0])
# data_mass = [list(i)[0] for i in data]
# data_diam = [list(i)[1] for i in data]
# plt.grid()
# plt.scatter(data_mass, data_diam, color="#E3B24A", s=40, label="данные измерений")
# plt.plot([4.2, 5.4], [14.75, 16.25], color="black", linewidth=4, label="линия тренда (линейная зависимость)")
# plt.legend(loc='lower right')
# plt.xlabel("m г (масса)")
# plt.ylabel("D мм (диаметр)")
# plt.suptitle("D(m)")
# plt.show()



sred = sum(data) / len(data)
summ1 = sum([(i - sred) ** 4 for i in data]) * len(data)
summ2 = sum([(i - sred) ** 2 for i in data]) ** 2
print(summ1 / summ2)




# plt.hist(ro, 18, color="#7D2632")
# plt.grid()
# plt.suptitle("Распределение плотностей всех шаров")
# plt.ylabel("кол-во шариков")
# plt.xlabel("ρ  кг/м³ (плотность)")
# plt.show()