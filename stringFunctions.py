c = "sargodha"
print(len(c))

print(max(c))
print(min(c))
print(sorted(c))
print(sorted(c,reverse=True))

print(c.capitalize())
print("i am learning python".title())
print(c.upper())
print(c.lower())
print("leARNIng is FUN".swapcase())

print("it is raining".count("i"))

print(c.find("a"))
print(c.index("a"))

print(c.endswith("ing"))
print(c.endswith("dha"))
print(c.startswith("dha"))

print("Hello my name is {} and I am {}".format("Hifza", 22))
print("Hello my name is {1} and I am {0}".format(22, "Hifza"))
print("Hello my name is {name} and I am {age}".format(name="Hifza", age=22))

# isalnum/isalpha/isdecimal/isdigit/isidentifier
print("FLAT20".isalnum())

# split--converts string into list
print("who is the PM of Pakistan".split())
print("who is the PM of Pakistan".split("PM"))
print("who is the PM of Pakistan".split("i"))

#join--reverse of split
print(" ".join(['who', 'is', 'the', 'PM', 'of', 'Pakistan']))

#replace
print("Hi my name is Hifza".replace("Hifza","Ahmad"))

#strip--replaces trailing and leading spaces
name = "   Hifza    "
print(name)
print(name.strip())

