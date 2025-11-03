class India():
    
    def capital(self):

        print("New Dehli is the capital of India.")

    def language(self):

        print("Hindi is the most widely spoken language in India.")

    def type(self):

        print("India is a developing country.")

class USA():

    def capital(self):
    
        print("Washington D.C is the capital of USA.")

    def language(self):

        print("English is the primary language in the US.")

    def type(self):

        print("The USA is a fullly developed country.")

ind = India()
usa = USA()

for country in (ind, usa):
    country.capital()
    country.language()
    country.type()