import struct
import sys


def raw_to_voc(raw_path, voc_path, sample_rate=8000):
    with open(raw_path, 'rb') as f:
        raw_data = f.read()
    
    # Calculate length and time constant
    block_len = len(raw_data) + 2
    time_constant = 256 - int(1000000 / sample_rate)
    
    # Construct 32-byte header
    header = bytearray(b"Creative Voice File\x1a\x1a\x00\x0a\x01\x29\x11")
    header.append(0x01) # Block type 1 (Voice Data)
    
    # 24-bit little-endian block length
    header.append(block_len & 0xFF)
    header.append((block_len >> 8) & 0xFF)
    header.append((block_len >> 16) & 0xFF)
    
    header.append(time_constant & 0xFF) # Sample rate byte
    header.append(0x00)                 # 8-bit unsigned PCM codec
    
    # Write header + raw audio
    with open(voc_path, 'wb') as f:
        f.write(header)
        f.write(raw_data)
        
    print(f"Created {voc_path} successfully!")



if __name__ == "__main__":
    raw_to_voc("input.raw", "output.voc", sample_rate=8000)

