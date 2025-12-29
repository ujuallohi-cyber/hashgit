import hashlib
import os

def hash_file(filename):
    md5 = hashlib.md5()
    sha256 = hashlib.sha256()

    with open(filename, "rb") as f:
        while True:
            chunk = f.read(8192)
            if not chunk:
                break
            md5.update(chunk)
            sha256.update(chunk)

    return md5.hexdigest(), sha256.hexdigest()


file_path = input("Enter file path: ").strip()

if not os.path.isfile(file_path):
    print("Invalid file path")
else:
    md5_hash, sha256_hash = hash_file(file_path)
    print("MD5 Hash     :", md5_hash)
    print("SHA-256 Hash :", sha256_hash)


