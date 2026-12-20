MASK_32 = 0xFFFFFFFF

H_INIT = [
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
]

K_ROUND = [
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208, 0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
]


def rotr(value, bits):
    value = value & MASK_32
    return ((value >> bits) | (value << (32 - bits))) & MASK_32


def pad_message(data_bytes):
    bit_len = len(data_bytes) * 8
    padded = list(data_bytes)
    padded.append(0x80)

    while (len(padded) % 64) != 56:
        padded.append(0x00)

    for shift in range(56, -1, -8):
        padded.append((bit_len >> shift) & 0xFF)

    return padded


def sha256(data):
    if isinstance(data, str):
        raw_bytes = data.encode("utf-8")
    elif isinstance(data, (bytes, bytearray)):
        raw_bytes = bytes(data)
    else:
        raise TypeError("Input must be str, bytes, or bytearray")

    padded = pad_message(raw_bytes)
    h = list(H_INIT)

    block_start = 0
    while block_start < len(padded):
        w = [0] * 64

        for i in range(16):
            offset = block_start + (i * 4)
            w[i] = (
                (padded[offset] << 24)
                | (padded[offset + 1] << 16)
                | (padded[offset + 2] << 8)
                | padded[offset + 3]
            )

        for i in range(16, 64):
            s0 = (
                rotr(w[i - 15], 7)
                ^ rotr(w[i - 15], 18)
                ^ (w[i - 15] >> 3)
            )
            s1 = (
                rotr(w[i - 2], 17)
                ^ rotr(w[i - 2], 19)
                ^ (w[i - 2] >> 10)
            )
            w[i] = (
                w[i - 16]
                + s0
                + w[i - 7]
                + s1
            ) & MASK_32

        a, b, c, d, e, f, g, h_state = h

        for i in range(64):
            s1_big = (
                rotr(e, 6)
                ^ rotr(e, 11)
                ^ rotr(e, 25)
            )
            ch = (e & f) ^ ((~e) & g)
            temp1 = (
                h_state
                + s1_big
                + ch
                + K_ROUND[i]
                + w[i]
            ) & MASK_32

            s0_big = (
                rotr(a, 2)
                ^ rotr(a, 13)
                ^ rotr(a, 22)
            )
            maj = (a & b) ^ (a & c) ^ (b & c)
            temp2 = (s0_big + maj) & MASK_32

            h_state = g
            g = f
            f = e
            e = (d + temp1) & MASK_32
            d = c
            c = b
            b = a
            a = (temp1 + temp2) & MASK_32

        deltas = [a, b, c, d, e, f, g, h_state]
        for j in range(8):
            h[j] = (h[j] + deltas[j]) & MASK_32

        block_start += 64

    hex_chars = "0123456789abcdef"
    out = []
    for word in h:
        for shift in range(24, -1, -8):
            byte = (word >> shift) & 0xFF
            out.append(hex_chars[(byte >> 4) & 0x0F])
            out.append(hex_chars[byte & 0x0F])

    return "".join(out)


if __name__ == "__main__":
    inputs = [
        ("", "empty string"),
        ("abc", "abc"),
    ]
    print("Input")
    for _, label in inputs:
        print(label)
    print("Expected result")
    for value, _ in inputs:
        print(sha256(value))MASK_32 = 0xFFFFFFFF

H_INIT = [
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
]

K_ROUND = [
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208, 0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
]


def rotr(value, bits):
    value = value & MASK_32
    return ((value >> bits) | (value << (32 - bits))) & MASK_32


def pad_message(data_bytes):
    bit_len = len(data_bytes) * 8
    padded = list(data_bytes)
    padded.append(0x80)

    while (len(padded) % 64) != 56:
        padded.append(0x00)

    for shift in range(56, -1, -8):
        padded.append((bit_len >> shift) & 0xFF)

    return padded


def sha256(data):
    if isinstance(data, str):
        raw_bytes = data.encode("utf-8")
    elif isinstance(data, (bytes, bytearray)):
        raw_bytes = bytes(data)
    else:
        raise TypeError("Input must be str, bytes, or bytearray")

    padded = pad_message(raw_bytes)
    h = list(H_INIT)

    block_start = 0
    while block_start < len(padded):
        w = [0] * 64

        for i in range(16):
            offset = block_start + (i * 4)
            w[i] = (
                (padded[offset] << 24)
                | (padded[offset + 1] << 16)
                | (padded[offset + 2] << 8)
                | padded[offset + 3]
            )

        for i in range(16, 64):
            s0 = (
                rotr(w[i - 15], 7)
                ^ rotr(w[i - 15], 18)
                ^ (w[i - 15] >> 3)
            )
            s1 = (
                rotr(w[i - 2], 17)
                ^ rotr(w[i - 2], 19)
                ^ (w[i - 2] >> 10)
            )
            w[i] = (
                w[i - 16]
                + s0
                + w[i - 7]
                + s1
            ) & MASK_32

        a, b, c, d, e, f, g, h_state = h

        for i in range(64):
            s1_big = (
                rotr(e, 6)
                ^ rotr(e, 11)
                ^ rotr(e, 25)
            )
            ch = (e & f) ^ ((~e) & g)
            temp1 = (
                h_state
                + s1_big
                + ch
                + K_ROUND[i]
                + w[i]
            ) & MASK_32

            s0_big = (
                rotr(a, 2)
                ^ rotr(a, 13)
                ^ rotr(a, 22)
            )
            maj = (a & b) ^ (a & c) ^ (b & c)
            temp2 = (s0_big + maj) & MASK_32

            h_state = g
            g = f
            f = e
            e = (d + temp1) & MASK_32
            d = c
            c = b
            b = a
            a = (temp1 + temp2) & MASK_32

        deltas = [a, b, c, d, e, f, g, h_state]
        for j in range(8):
            h[j] = (h[j] + deltas[j]) & MASK_32

        block_start += 64

    hex_chars = "0123456789abcdef"
    out = []
    for word in h:
        for shift in range(24, -1, -8):
            byte = (word >> shift) & 0xFF
            out.append(hex_chars[(byte >> 4) & 0x0F])
            out.append(hex_chars[byte & 0x0F])

    return "".join(out)


if __name__ == "__main__":
    inputs = [
        ("", "empty string"),
        ("abc", "abc"),
    ]
    print("Input")
    for _, label in inputs:
        print(label)
    print("Expected result")
    for value, _ in inputs:
        print(sha256(value))MASK_32 = 0xFFFFFFFF

H_INIT = [
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
]

K_ROUND = [
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208, 0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
]


def rotr(value, bits):
    value = value & MASK_32
    return ((value >> bits) | (value << (32 - bits))) & MASK_32


def pad_message(data_bytes):
    bit_len = len(data_bytes) * 8
    padded = list(data_bytes)
    padded.append(0x80)

    while (len(padded) % 64) != 56:
        padded.append(0x00)

    for shift in range(56, -1, -8):
        padded.append((bit_len >> shift) & 0xFF)

    return padded


def sha256(data):
    if isinstance(data, str):
        raw_bytes = data.encode("utf-8")
    elif isinstance(data, (bytes, bytearray)):
        raw_bytes = bytes(data)
    else:
        raise TypeError("Input must be str, bytes, or bytearray")

    padded = pad_message(raw_bytes)
    h = list(H_INIT)

    block_start = 0
    while block_start < len(padded):
        w = [0] * 64

        for i in range(16):
            offset = block_start + (i * 4)
            w[i] = (
                (padded[offset] << 24)
                | (padded[offset + 1] << 16)
                | (padded[offset + 2] << 8)
                | padded[offset + 3]
            )

        for i in range(16, 64):
            s0 = (
                rotr(w[i - 15], 7)
                ^ rotr(w[i - 15], 18)
                ^ (w[i - 15] >> 3)
            )
            s1 = (
                rotr(w[i - 2], 17)
                ^ rotr(w[i - 2], 19)
                ^ (w[i - 2] >> 10)
            )
            w[i] = (
                w[i - 16]
                + s0
                + w[i - 7]
                + s1
            ) & MASK_32

        a, b, c, d, e, f, g, h_state = h

        for i in range(64):
            s1_big = (
                rotr(e, 6)
                ^ rotr(e, 11)
                ^ rotr(e, 25)
            )
            ch = (e & f) ^ ((~e) & g)
            temp1 = (
                h_state
                + s1_big
                + ch
                + K_ROUND[i]
                + w[i]
            ) & MASK_32

            s0_big = (
                rotr(a, 2)
                ^ rotr(a, 13)
                ^ rotr(a, 22)
            )
            maj = (a & b) ^ (a & c) ^ (b & c)
            temp2 = (s0_big + maj) & MASK_32

            h_state = g
            g = f
            f = e
            e = (d + temp1) & MASK_32
            d = c
            c = b
            b = a
            a = (temp1 + temp2) & MASK_32

        deltas = [a, b, c, d, e, f, g, h_state]
        for j in range(8):
            h[j] = (h[j] + deltas[j]) & MASK_32

        block_start += 64

    hex_chars = "0123456789abcdef"
    out = []
    for word in h:
        for shift in range(24, -1, -8):
            byte = (word >> shift) & 0xFF
            out.append(hex_chars[(byte >> 4) & 0x0F])
            out.append(hex_chars[byte & 0x0F])

    return "".join(out)


if __name__ == "__main__":
    inputs = [
        ("", "empty string"),
        ("abc", "abc"),
    ]
    print("Input")
    for _, label in inputs:
        print(label)
    print("Expected result")
    for value, _ in inputs:
        print(sha256(value))
