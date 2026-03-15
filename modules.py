
#--general inventory--#

class Inventory ():
    def __init__ (self, name, SN, category):
        self.name = name
        self.SN = SN
        self.category = category
    
    def status (self):
        print (f'\nName: {self.name} | SN: {self.SN} | Category: {self.category} , was added\n')

    def log_to (self):
        return(f'Name: {self.name} | SN: {self.SN} | Category: {self.category} \n')

#--Technological inventory--#

class InventoryTech(Inventory):
    def __init__ (self,name, SN, category, purpose):
        super().__init__(name, SN, category)
        self.purpose = purpose

    def status (self):
        print (f'\nName: {self.name} | SN: {self.SN} | Category: {self.category} was add | purpose: {self.purpose}, was added\n')
    
    def log_to(self):
        return(f'Name: {self.name} | SN: {self.SN} | Category: {self.category} was add | purpose: {self.purpose}\n')

#--Extra inventory--#

class InventoryExtra(Inventory):
    def __init__ (self,name, SN, category, destination):
        super().__init__(name, SN, category)
        self.destination = destination

    def status (self):
        print (f'\nName: {self.name} | SN: {self.SN} | Category: {self.category} was add | destination: {self.destination}, was added\n')
    
    def log_to(self):
        return (f'Name: {self.name} | SN: {self.SN} | Category: {self.category} was add | destination: {self.destination}\n')












