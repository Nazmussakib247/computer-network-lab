import sys


def ip_to_int(ip):
    parts = ip.split(".")
    if len(parts) != 4:
        raise ValueError("invalid IPv4 address: " + ip)
    value = 0
    for p in parts:
        if not p.isdigit() or int(p) > 255:
            raise ValueError("invalid IPv4 address: " + ip)
        value = (value << 8) | int(p)
    return value


def int_to_ip(value):
    return ".".join(str((value >> shift) & 255) for shift in (24, 16, 8, 0))


def prefix_to_mask(prefix):
    if not 0 <= prefix <= 32:
        raise ValueError("prefix must be between 0 and 32")
    return (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF


def mask_to_prefix(mask):
    value = ip_to_int(mask)
    prefix = bin(value).count("1")
    if prefix_to_mask(prefix) != value:
        raise ValueError("invalid subnet mask: " + mask)
    return prefix


def ip_class(ip):
    first = ip_to_int(ip) >> 24
    if first < 128:
        return "A"
    if first < 192:
        return "B"
    if first < 224:
        return "C"
    if first < 240:
        return "D"
    return "E"


def subnet_info(cidr):
    ip, prefix = cidr.split("/")
    prefix = int(prefix)
    mask = prefix_to_mask(prefix)
    network = ip_to_int(ip) & mask
    broadcast = network | (~mask & 0xFFFFFFFF)

    if prefix == 32:
        first, last, hosts = network, network, 1
    elif prefix == 31:
        first, last, hosts = network, broadcast, 2
    else:
        first, last, hosts = network + 1, broadcast - 1, 2 ** (32 - prefix) - 2

    return {
        "network": int_to_ip(network),
        "broadcast": int_to_ip(broadcast),
        "mask": int_to_ip(mask),
        "wildcard": int_to_ip(~mask & 0xFFFFFFFF),
        "prefix": prefix,
        "first_host": int_to_ip(first),
        "last_host": int_to_ip(last),
        "hosts": hosts,
        "class": ip_class(ip),
    }


def split_subnets(cidr, count):
    # split a network into `count` equal subnets (FLSM)
    ip, prefix = cidr.split("/")
    prefix = int(prefix)
    bits = 0
    while 2 ** bits < count:
        bits += 1
    new_prefix = prefix + bits
    if new_prefix > 32:
        raise ValueError("not enough addresses for that many subnets")
    base = ip_to_int(ip) & prefix_to_mask(prefix)
    step = 2 ** (32 - new_prefix)
    return ["{}/{}".format(int_to_ip(base + i * step), new_prefix) for i in range(count)]


def vlsm(cidr, needs):
    # needs is a dict like {"LAN-A": 50, "LAN-B": 20}
    ip, prefix = cidr.split("/")
    prefix = int(prefix)
    start = ip_to_int(ip) & prefix_to_mask(prefix)
    end = start + 2 ** (32 - prefix)
    current = start
    result = []

    for name, hosts in sorted(needs.items(), key=lambda x: x[1], reverse=True):
        size = 4
        while size - 2 < hosts:
            size *= 2
        if current % size != 0:
            current += size - (current % size)
        if current + size > end:
            raise ValueError("not enough space for " + name)
        new_prefix = 32 - (size.bit_length() - 1)
        info = subnet_info("{}/{}".format(int_to_ip(current), new_prefix))
        info["name"] = name
        info["needed"] = hosts
        result.append(info)
        current += size
    return result


def print_info(info):
    for key in ("network", "broadcast", "mask", "wildcard", "first_host",
                "last_host", "hosts", "class"):
        print("{:<11} {}".format(key, info[key]))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python subnet_calc.py 192.168.10.37/27")
        print("       python subnet_calc.py 192.168.1.0/24 split 4")
        print("       python subnet_calc.py 192.168.1.0/24 vlsm A=60 B=30 C=10")
        sys.exit(1)

    cidr = sys.argv[1]
    if len(sys.argv) > 3 and sys.argv[2] == "split":
        for net in split_subnets(cidr, int(sys.argv[3])):
            print(net)
    elif len(sys.argv) > 3 and sys.argv[2] == "vlsm":
        needs = {}
        for item in sys.argv[3:]:
            name, hosts = item.split("=")
            needs[name] = int(hosts)
        for s in vlsm(cidr, needs):
            print("{:<8} need {:<4} -> {}/{}  hosts {}-{}  broadcast {}".format(
                s["name"], s["needed"], s["network"], s["prefix"],
                s["first_host"], s["last_host"], s["broadcast"]))
    else:
        print_info(subnet_info(cidr))
