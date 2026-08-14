import hashlib


def calculate_file_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            sha256.update(chunk)

    return sha256.hexdigest()


file_hash = calculate_file_hash("invoice_501.txt")

print("SHA-256:")
print(file_hash)