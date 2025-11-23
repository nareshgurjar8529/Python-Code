Trans = {
    "Naresh" : "King",
    "Santra" : "Orange",
    "Aaloo"  : "Poatato"
}
print(Trans)

print(Trans["Naresh"])

print(Trans.keys())

print(Trans.values())


print(Trans.items())

Trans["Kela"] = "Banana"

Trans["Aaloo"] = "Potato"

print(Trans)

Trans.pop("Santra")
print(Trans)

print("Santra" in Trans)

print(Trans.get("Naresh"))