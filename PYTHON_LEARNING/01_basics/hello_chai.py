print("Chai aur Python!! ")

def chai(n):
    print(n)
    
chai("Chai is ready!")

chai.one = "lemon chai"    
chai.two = "ginger chai"    
chai.three = "Masala chai"    


# Accessing the attributes after importing one time and if we add any things we 
# need to improt the file again to access the new attribute by the command ((from importlib import reload)) 
# then reload(The file name ) and you can access the new attribute 