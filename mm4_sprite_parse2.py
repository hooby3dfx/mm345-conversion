import struct
import os
from PIL import Image

PATTERN_STEPS = [0, 1, 1, 1, 2, 2, 3, 3, 0, -1, -1, -1, -2, -2, -3, -3]

PALETTES = {
    "mm4": "0000003F 3F3F3D3D 3D3B3B3B 39393937 37373535 35333333 3131312F 2F2F2D2D 2D2B2B2B 29292927 27272525 25232323 2121211F 1F1F1D1D 1D1B1B1B 19191917 17171515 15131313 1111110F 0F0F0D0D 0D0B0B0B 09090907 07070505 05030303 383B3F33 393F2D35 3F27303F 212B3F1C 253F161F 3F10183F 0A103F07 0C390509 3404072E 02042901 02230001 1E000018 3E3F303D 3F293D3F 223D3F1B 3B3E133A 3C0F3839 0B363708 3233042F 30012C2B 00272500 2220001C 1A001715 00131000 313A3F2B 373E2534 3D1F313D 192F3C14 2C3B0E29 3B09263A 04243900 2139001E 34001B2F 00172900 14240011 1E000E19 353E3330 3E2D2B3E 27263E21 203D1A1A 3B141538 0E0E3608 0D34060B 3004092C 03072802 05240104 2000031C 00021800 2F3E3F2A 3B3C2638 39223536 1E32331A 3030172D 2D142A2B 1128280F 24250E21 220C1D1F 0B1A1C09 17190814 16071113 3C363F39 2E3E3627 3D33203C 30193C2D 123B2B0B 3A280539 24003722 00341E00 2F1A002A 17002513 00201000 1B0D0016 3F363F3E 2E3E3D27 3D3C203C 3B193C3A 123B3A0B 3A370538 35003633 00342E00 2F29002A 2400251F 00201B00 1B160016 3F3A373D 37343C35 313B332E 3A312B39 2E28372C 25362A23 35282034 261E3324 1B312319 3021172F 1F152E1D 132D1C11 2B1B1029 1A0F2819 0E26180E 24170D23 160C2115 0C20140B 1E130A1C 120A1B11 09191008 170F0816 0E07140D 06130C06 3F35353D 2E2E3B28 283A2222 381C1C36 17173511 11330C0C 32080830 05052E02 022A0000 25000020 00001B00 00160000 3F372F3F 34293F31 233F2E1D 3F2C173F 29113F26 0B3E2305 3B200237 1E01331B 002D1800 27140021 11001B0E 00160B00 313E0D2D 3A0A2A37 08263405 23300320 2D021D2A 001A2700 11240008 2200011F 00001D02 001A0700 180B0015 0E001311 100B070C 09071620 03091002 060F1105 0D0F3B3A 00373400 342F0031 2A002E26 002B2200 271E0024 1A002116 001E1300 3F27003F 2C003F31 003F3600 3F3C003D 3F003F39 003F3200 3F2B003F 23003F1C 003F1500 3F0D003F 06003F00 003F3F3F",
    "dark": "0000003F 3F3F3D3D 3D3B3B3B 39393937 37373535 35333333 3131312F 2F2F2D2D 2D2B2B2B 29292927 27272525 25232323 2121211F 1F1F1D1D 1D1B1B1B 19191917 17171515 15131313 1111110F 0F0F0D0D 0D0B0B0B 09090907 07070505 05030303 383B3F33 393F2D35 3F27303F 212B3F1C 253F161F 3F10183F 0A103F07 0C390509 3404072E 02042901 02230001 1E000018 3E3F303D 3F293D3F 223D3F1B 3B3E133A 3C0F3839 0B363708 3233042F 30012C2B 00272500 2220001C 1A001715 00131000 313A3F2B 373E2534 3D1F313D 192F3C14 2C3B0E29 3B09263A 04243900 2139001E 34001B2F 00172900 14240011 1E000E19 353E3330 3E2D2B3E 27263E21 203D1A1A 3B141538 0E0E3608 0D34060B 3004092C 03072802 05240104 2000031C 00021800 2F3E3F2A 3B3C2638 39223536 1E32331A 3030172D 2D142A2B 1128280F 24250E21 220C1D1F 0B1A1C09 17190814 16071113 3C363F39 2E3E3627 3D33203C 30193C2D 123B2B0B 3A280539 24003722 00341E00 2F1A002A 17002513 00201000 1B0D0016 3F363F3E 2E3E3D27 3D3C203C 3B193C3A 123B3A0B 3A370538 35003633 00342E00 2F29002A 2400251F 00201B00 1B160016 3F3A373D 37343C35 313B332E 3A312B39 2E28372C 25362A23 35282034 261E3324 1B312319 3021172F 1F152E1D 132D1C11 2B1B1029 1A0F2819 0E26180E 24170D23 160C2115 0C20140B 1E130A1C 120A1B11 09191008 170F0816 0E07140D 06130C06 3F35353D 2E2E3B28 283A2222 381C1C36 17173511 11330C0C 32080830 05052E02 022A0000 25000020 00001B00 00160000 3F372F3F 34293F31 233F2E1D 3F2C173F 29113F26 0B3E2305 3B200237 1E01331B 002D1800 27140021 11001B0E 00160B00 313E0D2D 3A0A2A37 08263405 23300320 2D021D2A 001A2700 11240008 2200011F 00001D02 001A0700 180B0015 0E001311 100B070C 09071620 03091002 060F1105 0D0F3F3A 00393300 3F00003F 04003F09 003F0E00 3F13003F 18003F1D 003F2200 3F27003F 2C003F31 003F3600 3F3C003D 3F003F39 003F3200 3F2B003F 23003F1C 003F1500 3F0D003F 06003F00 003F3F3F",
    "mm4e": "0000003F 3F3F3D3D 3D3B3B3B 39393937 37373535 35333333 3131312F 2F2F2D2D 2D2B2B2B 29292927 27272525 25232323 2121211F 1F1F1D1D 1D1B1B1B 19191917 17171515 15131313 1111110F 0F0F0D0D 0D0B0B0B 09090907 07070505 05030303 383B3F33 393F2D35 3F27303F 212B3F1C 253F161F 3F10183F 0A103F07 0C390509 3404072E 02042901 02230001 1E000018 3F3E323E 3D2B3D3C 243D3C1D 3C3B1636 3A0F3538 09343603 33350231 33012E30 012D2C00 29280025 2200201E 001B1900 313A3F2B 373E2534 3D1F313D 192F3C14 2C3B0E29 3B09263A 04243900 2139001E 34001B2F 00172900 14240011 1E000E19 353E3330 3E2D2B3E 27263E21 203D1A1A 3B141538 0E0E3608 0D34060A 31050A2F 04082B02 06260104 2201031E 00021800 2F3E3F27 3B3C2038 3A193638 1333360D 3033082E 31032B2F 00292D01 25290321 25051E21 061B1E07 171A0714 16071113 3C363F39 2E3E3627 3D33203C 30193C2D 123B2B0B 3A280539 24003722 00341E00 2F1A002A 17002513 00201000 1B0D0016 3F363F3E 2E3E3D27 3D3C203C 3B193C3A 123B3A0B 3A370538 35003633 00342E00 2F29002A 2400251F 00201B00 1B160016 3F3A373D 37343C35 313B332E 3A312B39 2E28372C 25362A23 35282034 261E3324 1B312319 3021172F 1F152E1D 132D1C11 2B1B1029 1A0F2819 0E26180E 24170D23 160C2115 0C20140B 1E130A1C 120A1B11 09191008 170F0816 0E07140D 06130C06 3F35353E 2D2D3D26 263C1F1F 3B19193A 1212390C 0C380606 34000031 01012E02 022A0000 25000020 00001B00 00160000 22333A1C 3038182D 36112A35 1128330A 26320724 3009212F 02202C01 1E2A011C 28011A26 00192400 17220015 2000141E 003C3800 38350035 3200322F 002F2C00 2C290029 26002623 00242100 221F0020 1D001E1C 001C1A00 1A180018 16001715 3F3C033F 39033F36 043F3103 3F2B033F 26033F21 033F1B03 3F16033F 11033F18 033F2003 3F28033F 2F033F37 033F3F03 3F2D003B 22003718 01331001 2F09022B 03032F07 02330D01 3714013B 1B003F24 003F2E04 3F36093F 3E0E3F36 063F3F3F",
    "mm3": "0000003F 3F3F3C3C 3C3A3A3A 38383835 35353333 33313131 2F2F2F2C 2C2C2A2A 2A282828 25252523 23232121 211F1F1F 1D1D1D1B 1B1B1919 19171717 15151513 13131111 110F0F0F 0D0D0D0B 0B0B0909 09070707 05050503 03030101 01000000 3F3A3A3E 35353D30 303C2C2C 3B28283A 2323391F 1F391B1B 38171737 13133610 10350C0C 34080833 05053202 02320000 2E00002A 00002600 00210000 1D000019 00001500 00110000 0D00003F 1D003719 00301600 28120021 0F00190B 00120800 3F3F363F 3F2E3E3F 263E3F1E 3E3F163D 3F0E3D3F 063B3D00 3B3B0038 37003533 00322E00 2F2A002C 26002922 00261F00 221A001E 16001A12 00160F00 120B000E 08000A05 00060300 363F1631 3B112D38 0D29340A 25310621 2D031D2A 011A2700 15240013 2100121F 00111D00 101B000E 19000D17 000C1500 0B13002F 3E2F273C 26203A1F 17381710 37100B35 0A0A3209 082F0807 2D07062A 06052704 04240403 2203021F 02021C02 011A0101 17010114 00001100 000F0000 0C000009 00000700 3C3C3F38 383F3333 3F2F2F3F 2B2C3F27 283F2323 3F1F203F 1B1C3F17 183F1314 3F0F103F 0B0C3F07 083F0304 3F00013F 00003F00 003B0000 37000033 00002F00 002B0000 27000024 00002000 001C0000 18000014 00001000 000C0000 08000005 3C363F39 2E3F3627 3F341F3F 32173F2F 103F2D08 3F2A003F 26003920 00321B00 2B150023 0F001B0A 00140600 0C020005 333F3F2D 3B3B2738 38223535 1D323219 2F2F142B 2B112828 0D242409 1F1F071B 1B041717 02131301 0F0F000B 0B000707 3A3C3E36 3A3D3137 3D2D353D 29333C25 313C2130 3C1D2E3B 192C3B15 2B3B1129 3A0D283A 0A263A06 25390224 39012136 011F3300 1D30001B 2D00192B 00172800 15250014 2200121F 00101C00 0E18000C 15000A12 00080F00 060C0005 09000306 3F3A373F 37333F35 303F332C 3F31293F 2F253F2D 223F2B1F 3F291B3F 27183C25 173A2416 38221536 21143420 14321F13 2F1D112C 1B10291A 0E26180D 23160C20 150A1D13 091A1108 170F0714 0D06110C 050E0A03 0B080309 06020604 013F3F3F",
    # "test": "50"*256,
}

def get_palette_bytes(name="mm4"):
    raw = bytes.fromhex(PALETTES[name])
    if max(raw) <= 63:
        raw = bytes([v * 4 for v in raw])
    return raw

def build_palette_lut(src_pal_name="mm4", dst_pal_name="mm3", preserve_zero=True):
    """Creates a 256-byte lookup table mapping src_pal indices to nearest dst_pal indices."""
    src_bytes = get_palette_bytes(src_pal_name)

    if dst_pal_name == "test":
        lut = [100]*256
        lut[0] = 0
        return bytes(lut)

    dst_bytes = get_palette_bytes(dst_pal_name)
    
    src_tuples = [(src_bytes[i*3], src_bytes[i*3+1], src_bytes[i*3+2]) for i in range(256)]
    dst_tuples = [(dst_bytes[i*3], dst_bytes[i*3+1], dst_bytes[i*3+2]) for i in range(256)]
    
    lut = [0] * 256
    for idx_a, (r1, g1, b1) in enumerate(src_tuples):
        if preserve_zero and idx_a == 0:
            lut[0] = 0
            continue
            
        min_dist = float('inf')
        best_idx = 0
        for idx_b, (r2, g2, b2) in enumerate(dst_tuples):
            if preserve_zero and idx_b == 0:
                continue  # Avoid accidentally mapping visible dark colors to transparent index 0
            dr, dg, db = r1 - r2, g1 - g2, b1 - b2
            dist = (2 * dr**2) + (4 * dg**2) + (3 * db**2)
            if dist < min_dist:
                min_dist = dist
                best_idx = idx_b
        lut[idx_a] = best_idx
        
    return bytes(lut)

def process_cell(data, offset, is_mm3=False, lut=None, mutable_data=None):
    """
    Decompresses a cell into a pixel buffer. 
    If `lut` and `mutable_data` are provided, also rewrites color bytes in-place.
    """
    if offset == 0 or offset >= len(data): 
        return None, 0, 0, (0, 0)
    
    x_off, width, y_off, height = struct.unpack("<HHHH", data[offset:offset+8])
    total_w, total_h = x_off + width, y_off + height

    pixels = bytearray([0] * (total_w * total_h))
    dp = offset + 8
    y_pos = y_off

    def remap_byte(pos):
        if lut is not None and mutable_data is not None:
            mutable_data[pos] = lut[data[pos]]

    while y_pos < total_h and dp < len(data):
        if is_mm3:
            line_len = struct.unpack("<H", data[dp:dp+2])[0]
            dp += 2
            if line_len == 0:
                if dp < len(data):
                    y_pos += data[dp]
                    dp += 1
                continue
            line_end = dp + line_len
            x_pos = struct.unpack("<H", data[dp:dp+2])[0] + x_off
            dp += 2
        else:
            line_len = data[dp]
            dp += 1
            if line_len == 0:
                y_pos += data[dp]+1
                dp += 1
                continue
            line_end = dp + line_len
            x_pos = data[dp] + x_off
            dp += 1

        while dp < line_end and dp < len(data):
            opcode = data[dp]
            dp += 1
            cmd = (opcode & 0xE0) >> 5
            length = opcode & 0x1F

            # print(f"processing command on line: y_pos: {y_pos} line_len: {line_len} line_end: {line_end} opcode: {opcode} cmd: {cmd} length: {length} dp: {dp}")
            
            def put(color, count=1):
                nonlocal x_pos
                for _ in range(count):
                    if 0 <= x_pos < total_w and 0 <= y_pos < total_h:
                        pixels[y_pos * total_w + x_pos] = color
                        x_pos += 1

            if cmd == 0 or cmd == 1:
                count = (opcode + 1) #if cmd == 0 else (length + 33)
                for _ in range(count):
                    if dp < len(data):
                        if not dp < line_end:
                            print(f"issue on line: y_pos: {y_pos} line_len: {line_len} opcode: {opcode} cmd: {cmd} length: {length} dp: {dp}")
                        remap_byte(dp)
                        put(data[dp])
                        dp += 1
            elif cmd == 2:
                remap_byte(dp)
                color = data[dp]
                dp += 1
                put(color, length + 3)
            elif cmd == 3:
                # Back-reference copies already-remapped bytes from earlier in the stream
                back_off = struct.unpack("<H", data[dp:dp+2])[0]
                dp += 2
                src = dp - back_off
                for i in range(length + 4):
                    if 0 <= src + i < len(data):
                        put(data[src + i])
            elif cmd == 4:
                remap_byte(dp)
                remap_byte(dp + 1)
                c1, c2 = data[dp], data[dp+1]
                dp += 2
                for _ in range(length + 2):
                    put(c1)
                    put(c2)
            elif cmd == 5:
                x_pos += (length + 1)
            elif cmd == 6 or cmd == 7:
                remap_byte(dp)
                val = data[dp]
                dp += 1
                idx = (opcode >> 2) & 0x0E
                s1, s2 = PATTERN_STEPS[idx], PATTERN_STEPS[(idx+1)%16]
                for i in range((opcode & 0x07) + 3):
                    put(val & 0xFF)
                    val += s1 if (i % 2 == 0) else s2
        
        assert dp == line_end
        y_pos += 1
            
    return pixels, total_w, total_h, (x_off, y_off)

def parse_sprite2(filepath, out_path, src_pal="mm4", dst_pal="mm3", is_mm3=False, remap_output=None):
    """
    Parses a Xeen/MM3 sprite file.
    
    Parameters:
        filepath (str): Path to the input sprite file.
        out_path (str): Directory to save PNGs (when remap_output=None) OR 
                        file path to save the remapped sprite binary.
        src_pal (str): Source palette key ('mm4', 'dark', 'mm4e', 'mm3').
        dst_pal (str): Target palette key used when remapping.
        is_mm3 (bool): True if parsing MM3 16-bit line headers.
        remap_output (str | None): If set to a file path, writes a palette-remapped 
                                   sprite binary instead of exporting PNG frames.
    """
    with open(filepath, "rb") as f:
        data = f.read()
    
    num_f = struct.unpack("<H", data[:2])[0]
    
    if remap_output:
        lut = build_palette_lut(src_pal, dst_pal)
        mutable_data = bytearray(data)
        visited_offsets = set()  # Prevent double-remapping if two frames share a cell!
        
        for i in range(num_f):
            o1, o2 = struct.unpack("<HH", data[2+i*4:6+i*4])
            for offset in (o1, o2):
                if offset != 0 and offset not in visited_offsets:
                    visited_offsets.add(offset)
                    process_cell(data, offset, is_mm3=is_mm3, lut=lut, mutable_data=mutable_data)
                    
        os.makedirs(os.path.dirname(os.path.abspath(remap_output)), exist_ok=True)
        with open(remap_output, "wb") as f:
            f.write(mutable_data)
        print(f"Saved remapped sprite ({src_pal} -> {dst_pal}) to {remap_output}")
        return

    # Standard PNG export mode
    os.makedirs(out_path, exist_ok=True)
    palette = get_palette_bytes(src_pal)

    for i in range(num_f):
        o1, o2 = struct.unpack("<HH", data[2+i*4:6+i*4])
        p1, w1, h1, _ = process_cell(data, o1, is_mm3=is_mm3)
        p2, w2, h2, _ = process_cell(data, o2, is_mm3=is_mm3)
        
        mw, mh = max(w1, w2 if p2 else 0), max(h1, h2 if p2 else 0)
        if mw == 0: 
            continue
        
        img = Image.new("P", (mw, mh), 0)
        img.putpalette(palette)
        if p1: 
            img.putdata(p1)
        if p2:
            ovl = Image.new("P", (w2, h2))
            ovl.putdata(p2)
            mask = Image.new("L", (w2, h2), 0)
            mask.putdata([255 if x != 0 else 0 for x in p2])
            img.paste(ovl, (0, 0), mask)
            
        img.save(os.path.join(out_path, f"frame_{i:02d}.png"))
    print(f"Done! Extracted {num_f} frames to {out_path}")


def convert_palette_raw(in_path, out_path, src_pal="mm4", dst_pal="mm3"):

    with open(in_path, "rb") as f:
        data = f.read()

    lut = build_palette_lut(src_pal, dst_pal)
    mutable_data = bytearray(data)

    for i in range(len(data)):
        mutable_data[i] = lut[mutable_data[i]]

    with open(out_path, "wb") as f:
        f.write(mutable_data)

    return




# --- Usage Examples ---
# 1. Extract PNGs normally:
# parse_sprite("MON001.MON", "./extracted_frames", src_pal="mm4")

# 2. Remap palette in-place and output a new sprite binary:
# parse_sprite("MON001.MON", None, src_pal="mm4", dst_pal="mm3", remap_output="MON001_MM3.MON")



parse_sprite2("ext_cld/d_63857.ccx", "test/44_global", src_pal="mm4", dst_pal="mm4", remap_output=None)
# parse_sprite2("ext_cld/d_63857.ccx", "test/44_global", src_pal="mm4", dst_pal="mm4", remap_output="test/mm44_remap/global.icn")
# parse_sprite2("ext_cld/d_63857.ccx", None, src_pal="mm4", dst_pal="mm3", remap_output="test/mm43_remap/global.icn")


# parse_sprite2("ext_cld/d_45076.ccx", None, src_pal="mm4", dst_pal="mm3", remap_output="test/mm43_remap/bless.icn")
# parse_sprite2("ext_cld/d_35769.ccx", "test/fecp", src_pal="mm4", dst_pal="mm3", remap_output=None)

parse_sprite2("ext_cld/d_35769.ccx", None, src_pal="mm4", dst_pal="mm3", remap_output="test/mm43_remap/fecp.brd")
parse_sprite2("test/mm43_remap/fecp.brd", "test/fecp", src_pal="mm3", dst_pal="mm3", remap_output=None)

