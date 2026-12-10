from modules.system_mac import get_system_mac
from modules.analyze_mac import analyze_mac , normalize_mac

def show_interfaces():
    result = get_system_mac()
    print('-'*50)
    print(f"{'Interface':22} {'Mac Address'}")
    print('-'*50)
    for iface, mac in result.items():
        print(f'{iface:19} {mac}')
    input('\nPress ENTER...')


def lookup_mac_vendor():
    mac_address = input('Mac Address: ')
    vendor_mac = analyze_mac(mac_address)

    if vendor_mac == 'Invalid Length MacAddress':
        print(f'\n{vendor_mac}')
        input('\nPress ENTER...')

    elif vendor_mac == 'Invalid MacAddress':
        print(f'\n{vendor_mac}')
        input('\nPress ENTER...')

    elif vendor_mac == 'Unknown Vendor':
        print(f'\n{vendor_mac}')
        input('\nPress ENTER...')
              
    else:
        print('-'*60)
        print(f"{'Mac Address':39}{'Vendor'}")
        print('-'*60)
        print(f'{normalize_mac(mac_address):28}{vendor_mac}')
        input('\nPress ENTER...')


def main():
    try:
        while True:
            print("\n" + "="*50)
            print("                  MacSuite v0.3")
            print("="*50)
            print("1.Show MacAddress Interface")
            print("2.Lookup MacAddress Vendor")
            print("3.Exit")
            print("="*50)
            
            choice = input('Choice: ').strip()
            match choice:
                case '1':
                    show_interfaces()
                case '2':
                    lookup_mac_vendor()
                case '3':
                    print("\nGoodbye!")
                    break
                case _:
                    print('Invalid Choice!')
    except KeyboardInterrupt:
        print('')
if __name__ == "__main__":
    main()
