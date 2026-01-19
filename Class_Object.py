class person:                      #Class 
    name="Pranjal"
    Age=21
    occup="AI engineer"
    def info(self):           #self : reference to current instance of class and access variables of class.
        print(f"{self.name} is a {self.occup}")
a=person()                       #Object a
a.info()
  

#a=person()
# a.name="Sai"
# print(a.name)                        O/P=sai         