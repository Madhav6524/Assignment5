x={
    "Madhav":65,
    "megh":45,
    "Dev":56,
    "Tirth":90
}

name=input("Enter the student's name:")

if name in x:
    print(f"{name}'s marks :{x[name]}")
else:
    print("student not found")    
