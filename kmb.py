import argparse

parser = argparse.ArgumentParser()
parser.add_argument("host")
parser.add_argument("port", type=int)
parser.add_argument("-s", action="store_true")
parser.add_argument("-t", action="store_true")
parser.add_argument("-u", action="store_true")
parser.add_argument("-o", action="store_true")
parser.add_argument("-f", action="store_true")

args = parser.parse_args()

if args.t and args.u:
    print("Ошибка. Нельзя использовать одновременно два протокола TCP и UDP")
    exit(1)
if not args.t and not args.u:
    print("Ошибка. Не указан протокол")
    exit(1)

protocol = "TCP" if args.t else "UDP"

