from reader import DataReader
from calculator import RCSCalculator
from plotter import Plotter
from writer import DocumentWriter

InputFile = "task_rcs_02.txt"
ResultFile = "result.csv"


def main():
    variant = int(input("ВВедите номер варианта:"))

    diameter, fmin, fmax = DataReader(InputFile).read(variant)
    frequencies, rcs = RCSCalculator(diameter).calculate(fmin, fmax)

    data = [
        {"N": n, "frequency": f, "RCS": sigma}
        for n, (f, sigma) in enumerate(zip(frequencies, rcs), start=1)
    ]

    DocumentWriter(data, ResultFile).write_file()
    Plotter().plot(frequencies, rcs)


if __name__ == "__main__":
    main()
