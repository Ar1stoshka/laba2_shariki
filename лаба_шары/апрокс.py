import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy.stats import norm
import matplotlib

# Устанавливаем русские шрифты
matplotlib.rcParams['font.family'] = 'DejaVu Sans'
matplotlib.rcParams['font.sans-serif'] = ['DejaVu Sans']

# Данные из файла
data = open("все_диам.txt").readlines()
data = np.array([float(i.rstrip()) for i in data])


# Функция Гаусса для количества данных
def gaussian_counts(x, A, mu, sigma):
    """Гауссова функция, возвращающая количество данных"""
    return A * np.exp(-(x - mu) ** 2 / (2 * sigma ** 2))


# Создаем фигуру
plt.figure(figsize=(12, 8))

# === ТОЧЕЧНАЯ ГИСТОГРАММА (КОЛИЧЕСТВО ДАННЫХ) ===

# Вычисляем гистограмму с density=False (получаем количество данных)
n_bins = 14
counts, bin_edges = np.histogram(data, bins=n_bins, density=False)
bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2
bin_width = bin_edges[1] - bin_edges[0]

# Строим точечную гистограмму (количество данных)
plt.plot(bin_centers, counts, 'ro', markersize=16, alpha=0.8,
         label=f'Точечная гистограмма (бинов: {n_bins})', color="#99AAE0")

# === АППРОКСИМАЦИЯ ГАУССОВОЙ ФУНКЦИЕЙ ===

try:
    # Аппроксимируем точки гистограммы гауссовой функцией
    # Начальное приближение для амплитуды - максимальное количество в бине
    A0 = np.max(counts)
    mu0 = np.mean(data)
    sigma0 = np.std(data)

    popt, pcov = curve_fit(gaussian_counts, bin_centers, counts,
                           p0=[A0, mu0, sigma0])

    A_fit, mu_fit, sigma_fit = popt
    param_errors = np.sqrt(np.diag(pcov))

    # Строим аппроксимирующую кривую
    x_fit = np.linspace(data.min() - 0.1, data.max() + 0.1, 1000)
    y_fit = gaussian_counts(x_fit, A_fit, mu_fit, sigma_fit)

    plt.plot(x_fit, y_fit, 'b-', linewidth=2, alpha=0.8,
             label='Гауссова аппроксимация', color="black")

except Exception as e:
    print(f"Ошибка при аппроксимации: {e}")

# === НАСТРОЙКИ ГРАФИКА ===
plt.xlabel('D мм (диаметр)', fontsize=12)
plt.ylabel('Количество шариков', fontsize=12)
plt.title('Аппроксимация диаметров всех шаров', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3, linestyle='--')
plt.legend(fontsize=11)

# Выводим статистику и параметры аппроксимации
mean_val = np.mean(data)
std_val = np.std(data)
std_err = std_val / np.sqrt(len(data))

textstr = ""

if 'popt' in locals():
    textstr += '\n'.join((
        f'Аппроксимация:',
        f'$\\mu = {mu_fit:.3f} \\pm {param_errors[1]:.3f}$ мм',
        f'$\\sigma = {sigma_fit:.3f} \\pm {param_errors[2]:.3f}$ мм',
        f'$A = {A_fit:.1f} \\pm {param_errors[0]:.1f}$'))

plt.gca().text(0.02, 0.98, textstr, transform=plt.gca().transAxes, fontsize=10,
               verticalalignment='top', bbox=dict(boxstyle='round',
                                                  facecolor='wheat', alpha=0.9))

plt.tight_layout()
plt.show()



if 'popt' in locals():
    print(f"\nПАРАМЕТРЫ ГАУССОВОЙ АППРОКСИМАЦИИ:")
    print(f"Центр распределения (μ): {mu_fit:.4f} ± {param_errors[1]:.4f} г")
    print(f"Ширина распределения (σ): {sigma_fit:.4f} ± {param_errors[2]:.4f} г")
    print(f"Амплитуда (A): {A_fit:.1f} ± {param_errors[0]:.1f}")

