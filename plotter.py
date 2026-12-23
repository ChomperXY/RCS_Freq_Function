import matplotlib.pyplot as plt


class Plotter:

    def plot(self, frequencies, rcs):
        plt.figure(figsize=(10, 6))
        plt.plot(frequencies / 1e9, rcs)
        plt.title("ЭПР идеально проводящей сферы")
        plt.xlabel("f, ГГц")
        plt.ylabel("ЭПР, м^2")
        plt.grid(True)
        plt.show()
