import matplotlib.pyplot as plt
from PIL import Image


original_path = "Lamborghin.jpg"
encrypted_path = "encrypted.png"
decrypted_path = "decrypted.png"


original = Image.open(original_path)
encrypted = Image.open(encrypted_path)
decrypted = Image.open(decrypted_path)


fig, axes = plt.subplots(1, 3, figsize=(15, 5))

axes[0].imshow(original)
axes[0].set_title("Original")
axes[0].axis("off")

axes[1].imshow(encrypted)
axes[1].set_title("Encrypted")
axes[1].axis("off")

axes[2].imshow(decrypted)
axes[2].set_title("Decrypted")
axes[2].axis("off")

plt.tight_layout()
plt.show()
