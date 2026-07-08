import hashlib
def get_file_hash(filename):
    with open(filename,"rb") as file:
        data = file.read()
    hash_value =hashlib.sha256(data)
    return hash_value.hexdigest()
filename = input("Enter file name: ")
try:
    current_hash = get_file_hash(filename)
    with open("hash.txt","w") as file:
        saved_hash = file.read()
        if current_hash == saved_hash:
            print("File is save")
        else:
            print("Warning! File has been modified")
except FileNotFoundError:
    print("File not found")