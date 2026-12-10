from mac_vendor_lookup import MacLookup
import string

lookup = MacLookup()

def normalize_mac(mac_address:str):
    clean_mac = mac_address.replace(':', '').replace('-', '')

    if len(clean_mac) != 12:
        return 'Invalid Length MacAddress'

    if not all(c in string.hexdigits for c in clean_mac):
        return 'Invalid MacAddress'

    return ':'.join(clean_mac[i:i+2]for i in range(0, 12, 2)).upper()


def analyze_mac(mac_address:str):
    try:
        mac_address = normalize_mac(mac_address)
        if mac_address == 'Invalid Length MacAddress':
            return mac_address
        elif mac_address == 'Invalid MacAddress':
            return mac_address
        else:
            return lookup.lookup(mac_address)
    except KeyError:
        return 'Unknown Vendor'
