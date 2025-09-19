from PIL import Image
import numpy as np


def encrypt_image(input_path, output_path, key=50):
    img = Image.open(input_path)
    arr = np.array(img)

    
    encrypted_arr = arr ^ key  

    encrypted_img = Image.fromarray(encrypted_arr)
    encrypted_img.save(output_path)
    print(f"Encrypted image saved as {output_path}")


def decrypt_image(input_path, output_path, key=50):
    img = Image.open(input_path)
    arr = np.array(img)

    
    decrypted_arr = arr ^ key  

    decrypted_img = Image.fromarray(decrypted_arr)
    decrypted_img.save(output_path)
    print(f"Decrypted image saved as {output_path}")

if __name__ == "__main__":
    original_path = "Lamborghin.jpg"   # your real image
    encrypted_path = "encrypted.png"
    decrypted_path = "decrypted.png"

    
    encrypt_image(original_path, encrypted_path)

   
    decrypt_image(encrypted_path, decrypted_path)
