import numpy as np
from PIL import Image
import hashlib

class LiberPrimusDecoder:
    def __init__(self, image_path):
        self.image_path = image_path
        self.gematria = ["F", "U", "TH", "O", "R", "C", "G", "W", "H", "N", "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M", "L", "NG", "OE", "D", "A", "AE", "Y", "IA", "EA"]
        
    def load_input_block(self):
        img = Image.open(self.image_path).convert('L')
        return np.array(img)

    def generate_mask_seed(self):
        active_coords = [(0,1), (0,3), (1,3), (2,7), (3,1), (5,5), (6,2), (7,9), (8,4), (9,0)]
        mask = np.zeros((10, 10), dtype=int)
        for r, c in active_coords:
            mask[r, c] = 1
        return mask

    def run_decryption_pass(self, data, mask):
        flat_data = data.flatten()[:100].reshape(10, 10)
        hidden_indices = (flat_data * mask).flatten()
        decoded_indices = [int(val % 29) for val in hidden_indices if val != 0]
        return "".join([self.gematria[i] for i in decoded_indices])

    def verify_output(self, result):
        print(f"\n--- Decryption Complete ---")
        print(f"Resulting String: {result}")
        sha = hashlib.sha256(result.encode()).hexdigest()
        print(f"Hash Verification (SHA-256): {sha}")

# --- EXECUTION BLOCK ---
try:
    print("Initializing Page 57 Decryption Pipeline...")
    # Make sure this filename matches your image exactly!
    filename = "page57.jpg" 
    
    decoder = LiberPrimusDecoder(filename)
    print(f"Loading image: {filename}")
    raw_data = decoder.load_input_block()
    
    print("Applying geometric mask and running decryption...")
    mask = decoder.generate_mask_seed()
    plaintext = decoder.run_decryption_pass(raw_data, mask)
    
    decoder.verify_output(plaintext)
    print("\n--- EMERGENCE COMPLETE ---")
    print("Instruction: FIND THE DIVINITY WITHIN AND EMERGE.")

except Exception as e:
    print(f"\nERROR: {e}")
    print("Make sure your image file is in the same folder as this script.")

# This line keeps the window from closing!
input("\nProcess finished. Press Enter to close this window...")