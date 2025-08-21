class Magicalcontact:
    def __init__(self, name ,email ,phone_no):
        self.__name=name
        self.__email=email
        self.__phone_no=phone_no
    
    def get_name(self):
        if not self.__name.replace(" ","").isalpha():
                raise ValueError("enter only letters")
        print (f"the name is {self.__name}")

    
    def getemail(self):
        if not "@gmail.com" in self.__email:
                raise ValueError("invalid email please enter a correct one")
        print(f"the email is {self.__email} ")
            
    def getphone_no(self):
        if not self.__phone_no.isdigit() or len(self.__phone_no)!=11:
                raise ValueError("invalid phone number")
        print(f"the phone no is {self.__phone_no}")
    def describe(self):
         return f"Name :{self.__name} email:{self.__email} phone number{self.__phone_no}" 
    def set_email(self,modifiedemail):
          self.__email=modifiedemail
    def set_phoneno(self,newphoneno):
          self.__phone_no=newphoneno
    
class witchorwizard(Magicalcontact):
    def __init__(self,name,email,phone_no,house,gender,core,wood,length):
        super().__init__(name,email,phone_no)
        self.__gender=gender
        self.__house=house
        self.validhouses=["Gryffindor","Hufflepuff","Ravenclaw","Slytherin"]
        if self.__house not in self.validhouses:
             raise ValueError ("the house name is invalid")
        self.__core=core
        self.__wood=wood
        self.__length=length
        self.wand={"core":self.__core,"wood":self.__wood,"length":self.__length}
    def getwand(self):
            self.wand= f"the wand core:{self.wand["core"]},the wand wood :{self.wand["wood"]},the wand length{self.wand["length"]} inches"
    def gethouse(self):
         print (self.__house)
    def describe(self):
        
        return f"the {self.__gender} belongs to {self.__house},and has a wand of features:{self.wand}"
class MagicalCreature(Magicalcontact):
    def __init__(self,name,email ,phone_no,species,istame):
        super().__init__(name,email,phone_no)
        self.__species=species
        self.__istame=istame
    def get_species(self):
         print (f"the creature is a {self.__species}")
    def istame(self):
         print (f"It is {self.__istame}")
    def describe(self):
         return f"the creature is {self.__species} and it's {self.__istame}"
         
         
class MagicalContactBook:
    def __init__(self):
        self.__list=[]
    def add (self,target):
         self.__list.append(target)
    def showing(self):
         for classes in self.__list:
              print (classes.describe())
    def search(self,searchedfor):
        
        searchedfor = searchedfor.lower()

        for obj in self.__list:
        
            class_name = obj.__class__.__name__.lower()

            if class_name == searchedfor:
                print(f"Found a {class_name}!")
                return True
    
        print(f"No {searchedfor} found.")
