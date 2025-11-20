# Importa o módulo socket
from socket import *
import sys  # Necessário para encerrar o programa

# Cria o socket TCP (orientado à conexão)
serverSocket = socket(AF_INET, SOCK_STREAM)

# Prepara o socket do servidor
#Fill in start
serverPort = 6789                       # porta do servidor (pode mudar se quiser)
serverSocket.bind(('', serverPort))     # '' = aceita conexões em qualquer interface
serverSocket.listen(1)                  # espera até 1 conexão pendente (fila)
#Fill in end

while True:
    # Estabelece a conexão
    print('Ready to serve...')
    #Fill in start
    connectionSocket, addr = serverSocket.accept()
    #Fill in end

    try:
        # Recebe a mensagem do cliente (requisição HTTP)
        #Fill in start
        message = connectionSocket.recv(1024).decode()
        #Fill in end

        print('Mensagem recebida:\n', message)

        filename = message.split()[1]
        f = open(filename[1:])  # remove a primeira barra '/'
        
        # Lê o conteúdo do arquivo
        #Fill in start
        outputdata = f.read()
        #Fill in end

        # Envia a linha de status do cabeçalho HTTP
        #Fill in start
        # Cabeçalho mínimo: status + linha em branco separando cabeçalho do corpo
        header = "HTTP/1.1 200 OK\r\n"
        header += "Content-Type: text/html\r\n"
        header += "\r\n"
        connectionSocket.send(header.encode())
        #Fill in end

        # Envia o conteúdo do arquivo ao cliente
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        connectionSocket.send("\r\n".encode())

        # Fecha a conexão com o cliente
        connectionSocket.close()

    except IOError:
        # Envia mensagem de erro 404 se o arquivo não for encontrado
        #Fill in start
        error_header = "HTTP/1.1 404 Not Found\r\n"
        error_header += "Content-Type: text/html\r\n"
        error_header += "\r\n"
        error_body = "<html><body><h1>404 Not Found</h1></body></html>\r\n"

        connectionSocket.send(error_header.encode())
        connectionSocket.send(error_body.encode())
        #Fill in end

        # Fecha o socket do cliente
        #Fill in start
        connectionSocket.close()
        #Fill in end

# Fecha o socket do servidor (na prática nunca chega aqui, por causa do while True)
serverSocket.close()
sys.exit()  # Encerra o programa
