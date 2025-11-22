import argparse
import sys
from socket import *
import logging

parser = argparse.ArgumentParser()
parser.add_argument("host")
parser.add_argument("port", type=int)
parser.add_argument("-s", action="store_true")
parser.add_argument("-t", action="store_true")
parser.add_argument("-u", action="store_true")
parser.add_argument("-o", action="store_true")
parser.add_argument("-f")

args = parser.parse_args()

if args.t and args.u:
    print("Ошибка. Нельзя использовать одновременно два протокола TCP и UDP")
    exit(1)
if not args.t and not args.u:
    args.t = True

protocol = "TCP" if args.t else "UDP"

logger = logging.getLogger("kmb_logger")
logger.setLevel(logging.INFO)
handlers = []

if args.o or not args.f:
    handlers.append(logging.StreamHandler(sys.stdout))

if args.f:
    handlers.append(logging.FileHandler(args.f))

formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
for h in handlers:
    h.setFormatter(formatter)
    logger.addHandler(h)

if args.u: # работа с протоколом UDP
    if not args.s: # обработка клиентской части
        clientSocket = socket(AF_INET, SOCK_DGRAM)
        logger.info(f"Создан сокет для взаимодействия с сервером {args.host}:{args.port}")
        clientSocket.sendto(b"empty", (args.host, args.port)) # первым аргументом можно отправить любой сообщение, т.к. адрес уже передается
        logger.info("Отправлено сообщение серверу")
        res, serverAddress = clientSocket.recvfrom(2048)
        logger.info("Получено сообщение от сервера")
        print(res.decode())
        clientSocket.close()
        logger.info("Сокет закрыт")
        exit(0)
    else: #обработка серверной части
        serverSocket = socket(AF_INET, SOCK_DGRAM)
        serverSocket.bind(('', args.port))
        logger.info(f"Создан сокет для сервера {args.host}:{args.port}")
        try:
         while 1:
             data, clientAddress = serverSocket.recvfrom(2048)
             logger.info(f"Получено сообщение от клиента {clientAddress[0]}:{clientAddress[1]}")
             message = f"{clientAddress[0]}:{clientAddress[1]}".encode() # превращаем tuple в тип bytes в необходимом формате
             serverSocket.sendto(message, clientAddress)
             logger.info(f"Отправлено сообщение клиенту {clientAddress[0]}:{clientAddress[1]}")
        except KeyboardInterrupt:
            logger.info("Сервер остановлен, сокет закрыт")
            serverSocket.close()

else: # работа с протоколом TCP
    if not args.s: # обработка клиентской части
        clientSocket = socket(AF_INET, SOCK_STREAM)
        clientSocket.connect((args.host, args.port))
        logger.info(f"Создан сокет для взаимодействия с сервером {args.host}:{args.port}")
        clientSocket.send(b"empty")
        logger.info("Отправлено сообщение серверу")
        res = clientSocket.recv(2048)
        logger.info("Получено сообщение от сервера")
        print(res.decode())
        clientSocket.close()
        logger.info("Сокет закрыт")
        exit(0)
    else : # обработка серверной части
        serverSocket = socket(AF_INET, SOCK_STREAM)
        serverSocket.bind(('', args.port))
        logger.info(f"Создан сокет для сервера {args.host}:{args.port}")
        serverSocket.listen(1)
        try:
         while 1:
             connectionSocket, clientAddress = serverSocket.accept()
             data = connectionSocket.recv(2048)
             message = f"{clientAddress[0]}:{clientAddress[1]}".encode()
             logger.info(f"Получено сообщение от клиента {clientAddress[0]}:{clientAddress[1]}")
             connectionSocket.send(message)
             logger.info(f"Отправлено сообщение клиенту {clientAddress[0]}:{clientAddress[1]}")
             connectionSocket.close()
        except KeyboardInterrupt:
            logger.info("Сервер остановлен, сокет закрыт")
            serverSocket.close()