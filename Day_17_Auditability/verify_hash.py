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


stored_hash = "61c53b4b8abcb84abf3123fbab68b5c6d10851820325260afa04c7f8289a3361"

current_hash = calculate_file_hash("invoice_501.txt")

if current_hash == stored_hash:
    print("✅ File integrity verified.")
else:
    print("⚠️ File has changed!")