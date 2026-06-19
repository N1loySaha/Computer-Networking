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


msg=f'The hostname of client is {socket.gethostname()} and the IP is {server}'

send(msg)
send(disconnect_msg)






