import threading
import copy
import time

class ConfigurationManager:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):

        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance.settings = {}
        return cls._instance

    def load_from_file(self, filename):
        try:
            with open(filename, "r") as file:
                for line in file:
                    key, value = line.strip().split("=")
                    self.settings[key] = value
        except FileNotFoundError:
            print("Файл конфигурации не найден.")

    def save_to_file(self, filename):
        with open(filename, "w") as file:
            for key, value in self.settings.items():
                file.write(f"{key}={value}\n")

    def get_setting(self, key):
        if key not in self.settings:
            raise Exception("Настройка не найдена!")
        return self.settings[key]


    def set_setting(self, key, value):
        self.settings[key] = value


# Тест Singleton
def test_singleton():
    def worker():
        config = ConfigurationManager()
        print("ID объекта:", id(config))

    threads = []
    for _ in range(3):
        t = threading.Thread(target=worker)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()



# BUILDER – Reports
class Report:
    def __init__(self):
        self.header = ""
        self.content = ""
        self.footer = ""

    def show(self):
        print(self.header)
        print(self.content)
        print(self.footer)


class IReportBuilder:
    def set_header(self, header):
        pass

    def set_content(self, content):
        pass

    def set_footer(self, footer):
        pass

    def get_report(self):
        pass


class TextReportBuilder(IReportBuilder):
    def __init__(self):
        self.report = Report()

    def set_header(self, header):
        self.report.header = f"=== {header} ==="

    def set_content(self, content):
        self.report.content = content

    def set_footer(self, footer):
        self.report.footer = f"--- {footer} ---"

    def get_report(self):
        return self.report


class HtmlReportBuilder(IReportBuilder):
    def __init__(self):
        self.report = Report()

    def set_header(self, header):
        self.report.header = f"<h1>{header}</h1>"

    def set_content(self, content):
        self.report.content = f"<p>{content}</p>"

    def set_footer(self, footer):
        self.report.footer = f"<footer>{footer}</footer>"

    def get_report(self):
        return self.report


class ReportDirector:
    def construct_report(self, builder):
        builder.set_header("Sales Report")
        builder.set_content("Total sales: 1000$")
        builder.set_footer("2026 Company")
        return builder.get_report()


# PROTOTYPE – Online Store Orders

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def clone(self):
        return copy.deepcopy(self)


class Discount:
    def __init__(self, description, percent):
        self.description = description
        self.percent = percent

    def clone(self):
        return copy.deepcopy(self)


class Order:
    def __init__(self):
        self.products = []
        self.delivery_cost = 0
        self.discounts = []
        self.payment_method = ""

    def add_product(self, product):
        self.products.append(product)

    def add_discount(self, discount):
        self.discounts.append(discount)

    def clone(self):
        return copy.deepcopy(self)

    def show(self):
        print("\n--- ORDER ---")
        total = 0
        for p in self.products:
            print(f"{p.name} - {p.price}$ x {p.quantity}")
            total += p.price * p.quantity

        print("Delivery:", self.delivery_cost)

        for d in self.discounts:
            print(f"Discount: {d.description} ({d.percent}%)")
            total -= total * (d.percent / 100)

        print("Payment:", self.payment_method)
        print("Total:", round(total + self.delivery_cost, 2))



# MAIN TEST
if __name__ == "__main__":

    print("===== SINGLETON TEST =====")
    test_singleton()

    config1 = ConfigurationManager()
    config1.set_setting("theme", "dark")
    config1.save_to_file("config.txt")

    config2 = ConfigurationManager()
    print("Theme:", config2.get_setting("theme"))  # тот же объект

    print("\n===== BUILDER TEST =====")
    director = ReportDirector()

    text_builder = TextReportBuilder()
    text_report = director.construct_report(text_builder)
    text_report.show()

    print("\nHTML VERSION:")
    html_builder = HtmlReportBuilder()
    html_report = director.construct_report(html_builder)
    html_report.show()

    print("\n===== PROTOTYPE TEST =====")

    template_order = Order()
    template_order.add_product(Product("Laptop", 1000, 1))
    template_order.delivery_cost = 50
    template_order.add_discount(Discount("New Year", 10))
    template_order.payment_method = "Card"

    new_order = template_order.clone()
    new_order.products[0].quantity = 2

    template_order.show()
    new_order.show()