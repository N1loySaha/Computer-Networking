import socket
format='utf-8'
header=64
server= socket.gethostbyname(socket.gethostname())
port=6500
disconnect_msg='END'
addr= (server,port)

client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

client.connect(addr)

def send(msg):
    message=msg.encode(format)
    msg_length=len(msg)
    send_length=str(msg_length).encode(format)
    send_length+=b" "*(header-len(send_length))
    
    client.send(send_length)
    client.send(message)
    print(client.recv(2048).decode(format))


while True:
    prompt= input('Enter a message:')
    if prompt==disconnect_msg:
        send(disconnect_msg)
        break
    else:
        send(prompt)





