marks = {
    "abhishek": 85,
    "shiva": 99,
    "shubham":55,
      0:"abhi",
}
print(marks , type(marks))
print(marks["abhishek"])
print(marks.values())
print(marks.keys())
marks.update({"abhishek":100})
print(marks)

print(marks.get("abhishek"))
print(marks["abhishek"])

print(marks.get("abhishek2")) #print none
#print(marks["abhishek2"])   # return error