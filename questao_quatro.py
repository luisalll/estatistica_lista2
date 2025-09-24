import statistics
import matplotlib.pyplot as plt

algoritmos = [[12, 15, 18, 22, 25, 26, 28, 30, 32, 35, 38, 40, 42, 45, 50, 52, 55, 60, 65, 70],
              [10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 45, 50, 60, 80]]

nomes_algoritmos = ['Algoritmo A', 'Algoritmo B']

plt.boxplot(algoritmos, labels=nomes_algoritmos, patch_artist=True, boxprops=dict(facecolor='aquamarine'), showmeans=True, 
            flierprops={'markerfacecolor': 'firebrick', 'markersize': 4},
            meanprops={'marker':'x',
                       'markeredgecolor':'firebrick',
                       'markersize':'4'})
plt.title('Representação boxplt para cada algoritmo')
plt.grid()
plt.show()