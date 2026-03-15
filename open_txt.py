
MY_PATH = r'C:\Users\Nikita\Desktop\python_learning\Inventory project'


with open (MY_PATH + r'\General Inventory.txt', 'w', encoding= 'utf-8') as file:
    file.write("                          _____Welcome to general inventory logger_____\n")


with open (MY_PATH + r'\Technology Inventory.txt', 'w', encoding= 'utf-8') as file:
    file.write("                          _____Welcome to Technology inventory logger_____\n")


with open (MY_PATH + r'\Extra Inventory.txt', 'w', encoding= 'utf-8') as file:
    file.write("                          _____Welcome to Extra inventory logger_____\n")
