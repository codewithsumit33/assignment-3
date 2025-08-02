
with open("example.txt", "w") as f:
    f.write("Hello, this is a file handling example.")

with open("example.txt", "r") as f:
    # Read first 5 characters
    print("Initial read:", f.read(5))
    
    f.seek(0)
    print("After seek(0):", f.read(5))
    
    f.seek(7)
    print("After seek(7):", f.read(4))
