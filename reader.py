class DataReader:
    def __init__(self, filename):
        self.filename = filename

    def read(self, variant):
        with open(self.filename) as file:
            for line in file:
                parts = line.split()
                if not parts or parts[0].startswith("#"):
                    continue

                number, diameter, fmin, fmax = map(float, parts)

                if number == variant:
                    return diameter, fmin, fmax
