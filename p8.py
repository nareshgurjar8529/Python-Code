# a = input("Enter the name : ")
# print("Good Afternoon\n")
# print(a)

letter = '''
Dear <|Name|>,
You are selected!
<|Date|>
'''
name = "Naresh"
date = "22 July 2004"
print(letter.replace("<|Name|>", name) .replace("<|Date|>", date))

# Name = "Naresh  Gurjar"
# print(Name.find("  "))