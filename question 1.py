records = [
    {'name': "rice", 'price': 120, 'category': "grocery"},
    {'name': "sugar", 'price': 220, 'category': "grocery"},
    {'name': "wheat", 'price': 320, 'category': "grocery"},
    {'name': "rcereal", 'price': 420, 'category': "grocery"},
]

with open("grocery.txt", "w") as f:
    f.write("ID\tNAME\tPRICE\tCATEGORY\n")
    for idx, item in enumerate(records, start=1):
        f.write(f"{idx}\t{item['name']}\t{item['price']}\t{item['category']}\n")


print("Contents of grocery.txt:")
with open("grocery.txt", "r") as f:
    for line in f:
        print(line.strip())   