import hashlib
def get_file_hash(filename):
    with open(filename,"rb") as file:
        data =file.read()
    hash_value=hashlib.sha256(data)
    return hash_value.hexdigest()
filename = input("Enter file name:")
    
try:
   result = get_file_hash(filename)
   with open("test.txt","w") as file:
       file.write(result)
   print("SHA256 HASH")
   print (result)
except FileNotFoundError:
   print("File not found!")