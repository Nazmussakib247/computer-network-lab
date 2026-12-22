# Error detection and correction methods from the data link layer chapter


def even_parity_bit(bits):
    return "1" if bits.count("1") % 2 == 1 else "0"


def check_even_parity(bits_with_parity):
    return bits_with_parity.count("1") % 2 == 0


def internet_checksum(data):
    # 16 bit one's complement sum, as used in IP, TCP and UDP headers
    if len(data) % 2 == 1:
        data += b"\x00"
    total = 0
    for i in range(0, len(data), 2):
        word = (data[i] << 8) + data[i + 1]
        total += word
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def verify_checksum(data, checksum):
    if len(data) % 2 == 1:
        data += b"\x00"
    return internet_checksum(data + checksum.to_bytes(2, "big")) == 0


def xor(a, b):
    return "".join("0" if x == y else "1" for x, y in zip(a, b))


def mod2_div(dividend, divisor):
    # long division using XOR, returns the remainder
    n = len(divisor)
    tmp = dividend[:n]
    for i in range(n, len(dividend) + 1):
        if tmp[0] == "1":
            tmp = xor(tmp, divisor)
        else:
            tmp = xor(tmp, "0" * n)
        if i < len(dividend):
            tmp = tmp[1:] + dividend[i]
        else:
            tmp = tmp[1:]
    return tmp


def crc_encode(data, generator):
    padded = data + "0" * (len(generator) - 1)
    remainder = mod2_div(padded, generator)
    return data + remainder, remainder


def crc_check(codeword, generator):
    remainder = mod2_div(codeword, generator)
    return "1" not in remainder


def hamming74_encode(data):
    # data is 4 bits d1 d2 d3 d4, output is p1 p2 d1 p3 d2 d3 d4
    d = [int(b) for b in data]
    p1 = d[0] ^ d[1] ^ d[3]
    p2 = d[0] ^ d[2] ^ d[3]
    p3 = d[1] ^ d[2] ^ d[3]
    return "".join(str(b) for b in [p1, p2, d[0], p3, d[1], d[2], d[3]])


def hamming74_decode(code):
    # returns (data bits, position of the error or 0)
    c = [int(b) for b in code]
    s1 = c[0] ^ c[2] ^ c[4] ^ c[6]
    s2 = c[1] ^ c[2] ^ c[5] ^ c[6]
    s3 = c[3] ^ c[4] ^ c[5] ^ c[6]
    error_pos = s1 + 2 * s2 + 4 * s3
    if error_pos:
        c[error_pos - 1] ^= 1
    data = "".join(str(c[i]) for i in (2, 4, 5, 6))
    return data, error_pos


if __name__ == "__main__":
    print("Parity")
    bits = "1011001"
    p = even_parity_bit(bits)
    print("  data", bits, "parity bit", p, "ok:", check_even_parity(bits + p))

    print("Internet checksum")
    msg = b"Computer Networks"
    cs = internet_checksum(msg)
    print("  checksum = 0x{:04x}, verify: {}".format(cs, verify_checksum(msg, cs)))

    print("CRC")
    code, rem = crc_encode("1101011011", "10011")
    print("  codeword", code, "remainder", rem, "check:", crc_check(code, "10011"))
    broken = code[:3] + ("0" if code[3] == "1" else "1") + code[4:]
    print("  after flipping one bit, check:", crc_check(broken, "10011"))

    print("Hamming (7,4)")
    word = hamming74_encode("1011")
    bad = word[:4] + ("0" if word[4] == "1" else "1") + word[5:]
    print("  encoded", word, "received", bad, "decoded", hamming74_decode(bad))
