country_code = {"India": "0091",
                "Australia": "0025",
                "Nepal": "00977"}

country = input("Enter the name of the country you want to code of: ")

print("The code is: ", country_code.get("country", "Not found"))