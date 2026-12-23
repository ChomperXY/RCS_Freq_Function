from csv import DictWriter


class DocumentWriter:
    def __init__(self, data, name: str):
        self.data = data
        self.name = name

    def write_file(self):
        with open(self.name, "w", newline="") as file:
            writer = DictWriter(file, ["N", "frequency", "RCS"])
            writer.writerows(self.data)
