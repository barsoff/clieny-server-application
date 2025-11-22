import argparse
from socket import *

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
    args.t = True

protocol = "TCP" if args.t else "UDP"

if args.u: # работа с протоколом udp
    if not args.s: # обработка клиентской части
        clientSocket = socket(AF_INET, SOCK_DGRAM)
        clientSocket.sendto(b"", (args.host, args.port)) # первым аргументом отправляю пустое сообщение, так как адрес клиента уже передается
        res, serverAddress = clientSocket.recvfrom(2048)
        print(res.decode())
        clientSocket.close()
    else: #обработка серверной части
        serverPort = 13000
        serverSocket = socket(AF_INET, SOCK_DGRAM)
        serverSocket.bind(('', serverPort))
        print("Сервер готов к отправке")
        while 1:
            data, clientAddress = serverSocket.recvfrom(2048)
            message = f"{clientAddress[0]}:{clientAddress[1]}".encode() # превращаем tuple в тип bytes в необходимом формате
            serverSocket.sendto(message, clientAddress)
    
