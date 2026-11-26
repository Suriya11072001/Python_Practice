#Excercise:4
#create a list of programming languages

languages=["python","java","c++"]
print(f"Original List:{languages}")
#add an item
languages.append("SQL")
print(f"After Append:{languages}")
#insert an item
languages.insert(1,"JavaScript")
print(f"After Insert:{languages}")
#Remove an item
languages.remove("java")
print(f"After Remove:{languages}")
#count an items
print(f"Total Languages:{len(languages)}")