class Printer():
    def print_file(self):
        print("Printing...")
        print("Completed.")

class Scanner():
    def scan_file(self):
        print("Scanning...")
        print("Completed.")

class MultifunctionPrinter(Printer, Scanner):
    pass