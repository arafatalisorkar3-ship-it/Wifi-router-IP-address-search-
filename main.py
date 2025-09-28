# N.B (PLEASE ENTER YOUR WIFI NAME IN SMALL LETTER)
# N.B (PLEASE ONLY INPUT ROUTER NAME LIKE tenda, netis, tp-link etc.)
# N.B (DO NOT INPUT WIFI MODEL NAME)
# THIS CODE WAS MADE BY ARAFAT ALI SARKAR

char = input("Please enter the wifi name (small letter) to check: ")

# Dictionary of router names with their default IP addresses
router_ips = {
    # Special IPs
    "sonicwall": "192.168.0.3",
    "amped wireless": "192.168.3.1",
    "jio": "192.168.29.1",
    "huawei": "192.168.8.1",
    "ruijie": "192.168.110.1",
    "wavlink": "192.168.10.1",
    "xiaomi": "192.168.31.1",
    "walton": "10.0.0.2",
    "mikrotik": "192.168.88.1",

    # Group 1
    "arties": "192.168.2.1",
    "airlive": "192.168.2.1",
    "belink": "192.168.2.1",

    # Group 2
    "speed touch": "192.168.1.254",
    "gigabyte": "192.168.1.254",
    "technicolor": "192.168.1.254",

    # Group 3
    "sitecom": "192.168.0.1",
    "ubee": "192.168.0.1",
    "motorola": "192.168.0.1",
    "arris": "192.168.0.1",
    "mt-link": "192.168.0.1",

    # Group 4 (most common routers)
    "smc networks": "192.168.1.1",
    "siemens": "192.168.1.1",
    "draytek": "192.168.1.1",
    "cisco": "192.168.1.1",
    "zte": "192.168.1.1",
    "tenda": "192.168.1.1",
    "asus": "192.168.1.1",
    "netgear": "192.168.1.1",
    "airlink": "192.168.1.1",
    "comtrend": "192.168.1.1",
    "sagemcom": "192.168.1.1",
    "zyxel": "192.168.1.1",
    "totolink": "192.168.1.1",
    "linksys": "192.168.1.1",
    "d-link": "192.168.1.1",
    "tp-link": "192.168.1.1",
    "generic wifi": "192.168.1.1",
    "us robotics": "192.168.1.1",
    "netis": "192.168.1.1",
    "benq": "192.168.1.1",
    "merusys": "192.168.1.1",
}

# Check if router name exists
if char in router_ips:
    print("IP address is", router_ips[char])
else:
    print("Sorry, router not found in database.")

