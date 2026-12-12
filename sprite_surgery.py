import struct
import os

def get_cell_byte_length(data, num_frames, offset):
    all_offsets = sorted({off for i in range(num_frames) for off in struct.unpack("<HH", data[2+i*4:6+i*4]) if off != 0} | {len(data)})
    next_off = all_offsets[all_offsets.index(offset) + 1]
    # cell_bytes = data[offset:next_off]
    return next_off - offset


def extract_single_frame(input_path, output_path, frame_number):
    """
    Extracts a single frame (Cell 1 and optional Cell 2) from a Xeen/MM3 sprite file
    and writes it as a standalone single-frame sprite binary.
    """
    with open(input_path, "rb") as f:
        data = f.read()

    num_frames = struct.unpack("<H", data[:2])[0]
    if not (0 <= frame_number < num_frames):
        raise IndexError(f"Frame {frame_number} out of range (file has {num_frames} frames: 0..{num_frames - 1}).")

    # Read original Cell 1 and Cell 2 offsets for the requested frame
    table_pos = 2 + (frame_number * 4)
    o1, o2 = struct.unpack("<HH", data[table_pos:table_pos+4])
    

    # Extract Cell 1 bytes
    cell1_bytes = b""
    if o1 != 0:
        len1 = get_cell_byte_length(data, num_frames, o1)
        cell1_bytes = data[o1 : o1 + len1]

    # Extract Cell 2 bytes (only if o2 != 0 and o2 != o1)
    cell2_bytes = b""
    if o2 != 0 and o2 != o1:
        len2 = get_cell_byte_length(data, num_frames, o2)
        cell2_bytes = data[o2 : o2 + len2]

    # New single-frame file header is 6 bytes: [num_frames=1 (2B)] [new_o1 (2B)] [new_o2 (2B)]
    header_size = 6
    current_offset = header_size

    new_o1 = 0
    if cell1_bytes:
        new_o1 = current_offset
        current_offset += len(cell1_bytes)

    new_o2 = 0
    if o2 != 0:
        if o2 == o1:
            new_o2 = new_o1
        elif cell2_bytes:
            new_o2 = current_offset
            current_offset += len(cell2_bytes)

    out_data = bytearray(struct.pack("<HHH", 1, new_o1, new_o2))
    out_data.extend(cell1_bytes)
    out_data.extend(cell2_bytes)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "wb") as f:
        f.write(out_data)

    print(
        f"Extracted frame {frame_number} from {input_path} -> {output_path} "
        f"({len(out_data)} bytes | o1={new_o1}, o2={new_o2})"
    )


# --- Example Usage ---
# extract_single_frame("mm3to4_out/FECP.BRD", frame_number=12, output_path="mm3to4_out/FECP_F12.BRD")