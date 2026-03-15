from datetime import datetime
from modules import (
   Inventory,
   InventoryTech,
   InventoryExtra
)

MY_PATH = r'C:\Users\Nikita\Desktop\python_learning\Inventory project'
###note###
###first run open_text file to create the "DBes"###
#--input section general--#

class InventoryManager():
 def __init__ (self):
  self.invertory = []

 def input_to_inventory (self):
  count_item = 0
  while True:
     name = input('Equipment name:')
     SN = input('Serial Number:')
     category = input('Category:')
     

     basic = Inventory(name, SN, category,)
     self.invertory.append(basic)
     basic.status()
     count_item += 1
     answer3 = input('Want to add another general item? ')
     if answer3 == 'yes': 
        pass
     else: 
        print(f'\nYou add {count_item} item\n')
        break
           
#--write file--#

  with open (MY_PATH + r'\General Inventory.txt', 'a', encoding= 'utf-8') as file:
   now = datetime.now()
   x = now.strftime('%d/%m/%Y - %H:%M')
   file.write(x + '\n')
   for i in self.invertory:
      w = i.log_to()
      file.write(w)
                             
#--input section technology--#

class InventoryMangerTech():
  def __init__ (self):
    self.tech_inventory = []

  def input_to_inventory (self):
    count_item = 0
    while True:
       name = input('Equipment name:')
       SN = input('Serial Number:')
       category = input('Category:')
       purpose = input('Purpose:')

       basic = InventoryTech(name, SN, category,purpose)
       self.tech_inventory.append(basic)
       basic.status()
       count_item += 1
       answer4 = input('Do you want to add another technological item? ')
       if answer4 == 'yes':
          pass
       else: 
          print(f'\nYou add {count_item} item\n')
          break

#--write file--#

    with open (MY_PATH + r'\Technology Inventory.txt', 'a', encoding= 'utf-8') as file:
         now = datetime.now()
         x = now.strftime('%d/%m/%Y - %H:%M')
         file.write(x + '\n')
         for i in self.tech_inventory:
            w = i.log_to()
            file.write(w)

#--input section Extra--#

class InventoryManagerExtra():
    def __init__ (self):
        self.extra_inventory = []

    def input_to_inventory (self):
      count_item = 0
      while True:
        name = input('Equipment name:')
        SN = input('Serial Number:')
        category = input('Category:')
        destination = input('Destination:')

        basic = InventoryExtra(name, SN, category,destination)
        self.extra_inventory.append(basic)
        basic.status()
        count_item += 1
        answer5 = input('Do you want to add another extra item? ')
        if answer5 == 'yes':
           pass
        else: 
           print(f'\nYou add {count_item} item\n')
           break

#--write file--#

        with open (MY_PATH + r'\Extra Inventory.txt', 'a', encoding= 'utf-8') as file:
             now = datetime.now()
             x = now.strftime('%d/%m/%Y - %H:%M')
             file.write(x + '\n')
             for i in self.extra_inventory:
                w = i.log_to()
                file.write(w)

#--action--#

def main():

 while True:
    answer = input('To continue write "start"\nto exit write "exit"\n')
    if answer == 'start':
       answer1 = input('To Which saction you want add?\nGeneral / Technology / Extra ?')
       if answer1 == 'general':
         gen = InventoryManager()
         gen.input_to_inventory()
    
       elif answer1 == 'technology':
         tech = InventoryMangerTech()
         tech.input_to_inventory()

       elif answer1 == 'extra':
         extra = InventoryManagerExtra()
         extra.input_to_inventory()
       else:
          print('There is no such catagory!')
    else:
        print('Thank you for wasting my time')
        break

if __name__ == '__main__':
    main()
