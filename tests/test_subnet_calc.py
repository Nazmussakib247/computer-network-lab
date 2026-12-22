import ipaddress
import unittest

from tests import paths  # noqa: F401

import subnet_calc


class TestSubnetCalc(unittest.TestCase):
    def test_conversion(self):
        self.assertEqual(subnet_calc.ip_to_int("192.168.1.1"), 3232235777)
        self.assertEqual(subnet_calc.int_to_ip(3232235777), "192.168.1.1")

    def test_invalid_ip(self):
        for bad in ["256.1.1.1", "1.2.3", "a.b.c.d"]:
            with self.assertRaises(ValueError):
                subnet_calc.ip_to_int(bad)

    def test_mask(self):
        self.assertEqual(subnet_calc.int_to_ip(subnet_calc.prefix_to_mask(27)), "255.255.255.224")
        self.assertEqual(subnet_calc.mask_to_prefix("255.255.240.0"), 20)
        with self.assertRaises(ValueError):
            subnet_calc.mask_to_prefix("255.0.255.0")

    def test_known_example(self):
        info = subnet_calc.subnet_info("192.168.10.37/27")
        self.assertEqual(info["network"], "192.168.10.32")
        self.assertEqual(info["broadcast"], "192.168.10.63")
        self.assertEqual(info["first_host"], "192.168.10.33")
        self.assertEqual(info["last_host"], "192.168.10.62")
        self.assertEqual(info["hosts"], 30)
        self.assertEqual(info["wildcard"], "0.0.0.31")
        self.assertEqual(info["class"], "C")

    def test_against_ipaddress_module(self):
        for cidr in ["10.20.30.40/8", "172.16.5.4/12", "192.168.1.200/26",
                     "203.0.113.77/29", "10.1.1.5/30"]:
            info = subnet_calc.subnet_info(cidr)
            net = ipaddress.ip_network(cidr, strict=False)
            self.assertEqual(info["network"], str(net.network_address))
            self.assertEqual(info["broadcast"], str(net.broadcast_address))
            self.assertEqual(info["hosts"], net.num_addresses - 2)

    def test_split(self):
        nets = subnet_calc.split_subnets("192.168.1.0/24", 4)
        self.assertEqual(nets, ["192.168.1.0/26", "192.168.1.64/26",
                                "192.168.1.128/26", "192.168.1.192/26"])

    def test_vlsm(self):
        result = subnet_calc.vlsm("192.168.1.0/24", {"A": 60, "B": 30, "C": 10, "WAN": 2})
        got = [(r["name"], r["network"], r["prefix"]) for r in result]
        self.assertEqual(got, [("A", "192.168.1.0", 26), ("B", "192.168.1.64", 27),
                               ("C", "192.168.1.96", 28), ("WAN", "192.168.1.112", 30)])
        for r in result:
            self.assertGreaterEqual(r["hosts"], r["needed"])

    def test_vlsm_too_big(self):
        with self.assertRaises(ValueError):
            subnet_calc.vlsm("192.168.1.0/26", {"A": 100})


if __name__ == "__main__":
    unittest.main()
