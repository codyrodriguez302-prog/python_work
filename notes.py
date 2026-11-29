with open("notes.txt","a") as f:
    f.write("now we are talking ")
with open("notes.txt",) as d:
    print(d.read())
