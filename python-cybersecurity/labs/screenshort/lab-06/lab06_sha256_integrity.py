import hashlib

def calculate_sha256(filename):
    with open(filename, "rb") as file:
        file_data = file.read()

    return hashlib.sha256(file_data).hexdigest()


filename = "integrity_sample.txt"

# Calculate current hash
current_hash = calculate_sha256(filename)

print("File Integrity Verification")
print("---------------------------")
print("File:", filename)
print("Current SHA-256:", current_hash)

# Compare with original hash
original_hash = input("Enter the original SHA-256 hash: ")

if current_hash == original_hash:
    print("Result: File is unchanged.")
else:
    print("Result: File has been modified!")