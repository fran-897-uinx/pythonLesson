# while True:
#      name = input("what is your name ",)
#      age =int(input("your age: ",))
#      if age == 18 and age > 18:
#          print("candidate of the year");
#      elif age < 18:
#          print("to young to be a candidate")
#          continue;
     
#      grade = input("what was your last grade: ",).title();
#      grades = ["A","B","C","D","E","F"];
#      for i in grades[:3]:
#          if grade == i:
#              print("congrate");
#          else:
#              continue;

#      if age < 20 and grade == grades[0]:
#          smartkid = [];
#          smartkid.append(name);
#          print("added to smartkids");
#      else:
#          print("thank you");
    
# print(smartkid)


#  class test:
# ...       def __init__(convert, name, lang, content):
# ...             convert.name = name
# ...             convert.lang = lang
# ...             convert.content = content
# ...       def test_proof(convert):
# ...             return f" name: {convert.name} \n lang: {convert.lang} \n content: {convert.content}"
# ...
# >>> net = test("class", "python", "This is to test the proof that self is just a parameter ")
# >>> net.test_proof()
# ' name: class \n lang: python \n content: This is to test the proof that self is just a parameter '
# >>>


# >> class Price:
# ...     def __init__(self, amount, model, km_hr):
# ...         self.amount = 0
# ...         self.model = model
# ...         self.km = km_hr
# ...
# ...     def telprice(self):
# ...         if self.km_hr <= 0:
# >>> class Price:
# ...     def __init__(self, amount, model, km_hr):
# ...         self.amount = 0
# ...         self.model = model
# ...         self.km = km_hr
# ...
# ...     def telprice(self):
# ...         if self.km_hr <= 0:
# ...             self.amount = 20
# ...             print(f"your car price is {self.amount}")
# ...         else:
# ...             self.amount =self.km_hr +20 +(self.km_hr/2)
# ...             print(f"hello your car price is {self.amount}")
# ...
# >>> class BareMetalCar(Cars):
# ...     def __init__(self, year, manufac, model,color, km_hr,):
# ...         """adapting from the previous class"""
# ...         super().__init__(year, manufac, model, color, km_hr)
# ...         self.battery = 0
# ...         self.price = Price()
# ...     def battery_percent(self):
# ...         if self.km_hr <= 0:
# ...             self.battery =0
# ...             print(f"hello please charge your car it is {self.battery}%")
# ...         elif self.km_hr > 0 and self.km_hr < 250:
# ...             self.battery = self.km_hr/10
# ...             print(f"hello your battery is low thats why you slow {self.battery}%")
# ...         else:
# ...              self.battery = self.km_hr/10
# ...              print(f"enjoy your car friend {self.battery}%")
# ...              if self.battery > 100:
# ...                  self.battery = 100
# ...                  print(f"{self.battery}%")
# ...
# >>>
# >>> class Cars:
# ...     def __init__(self, year, manufac, model, color, km_hr):
# ...         self.year = year
# ...         self.manufac = manufac
# ...         self.model = model
# ...         self.color = color
# ...         self.km_hr = km_hr
# ...         self.demometer = 0
# ...     def discribe_car(self):
# ...         carName = f"{self.year} {self.manufac} {self.color} {self.model} {self.demometer}"
# ...         print(carName)
# ...     def demeter(self):
# ...         if self.km_hr > 100:
# ...             self.demometer = (self.km_hr*10)/self.km_hr**self.demometer/60
# ...         else:
# ...             self.demometer = self.demometer + self.km_hr/10*2/self.km_hr
# ...         print(f"{self.manufac} {self.model} has {self.demometer} on milles")
# ...     def change_demo(self, new_demo):
# ...         if self.demometer >= new_demo:
# ...             self.demometer = new_demo
# ...         else:
# ...             self.demometer = self.demometer + 1
# ...
# >>>