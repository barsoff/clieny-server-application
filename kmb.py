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

if args.u: # работа с протоколом YDP
    if not args.s: # обработка клиентской части
        clientSocket = socket(AF_INET, SOCK_DGRAM)
        clientSocket.sendto(b"empty", (args.host, args.port)) # первым аргументом можно отправить любой сообщение, т.к. адрес уже передается
        res, serverAddress = clientSocket.recvfrom(2048)
        print(res.decode())
        clientSocket.close()
        exit(0)
    else: #обработка серверной части
        serverSocket = socket(AF_INET, SOCK_DGRAM)
        serverSocket.bind(('', args.port))
        print("Сервер готов к отправке")
        while 1:
            data, clientAddress = serverSocket.recvfrom(2048)
            message = f"{clientAddress[0]}:{clientAddress[1]}".encode() # превращаем tuple в тип bytes в необходимом формате
            serverSocket.sendto(message, clientAddress)

else: # работа с протоколом TCP
    if not args.s: # обработка клиентской части
        clientSocket = socket(AF_INET, SOCK_STREAM)
        clientSocket.connect((args.host, args.port))
        clientSocket.send(b"empty")
        res = clientSocket.recv(2048)
        print(res.decode())
        clientSocket.close()
        exit(0)
    else : # обработка серверной части
        serverSocket = socket(AF_INET, SOCK_STREAM)
        serverSocket.bind(('', args.port))
        serverSocket.listen(1)
        print("Сервер готов к отправке")
        while 1:
            connectionSocket, clientAddress = serverSocket.accept()
            data = connectionSocket.recv(2048)
            message = f"{clientAddress[0]}:{clientAddress[1]}".encode()
            connectionSocket.send(message)
            connectionSocket.close()