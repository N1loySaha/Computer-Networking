import socket
format='utf-8'
header=64


server= socket.gethostbyname(socket.gethostname())
port=6500
disconnect_msg='END'
addr= (server,port)

server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind(addr)
print("Server is starting.......")


#listening_stage
server.listen()
print('server is listening on', server)

#accepting stage
while True:
    conn,addr=server.accept()
    print('connected to',addr)
    connected=True
    while connected:
        msg_lenth=conn.recv(header).decode(format)
        if msg_lenth:
            msg_length=int(msg_lenth)
            msg=conn.recv(msg_length).decode(format)
            if msg==disconnect_msg:
                connected=False
                conn.send(f'Terminating the connection with {addr}'.encode(format))
            else:
                if int(msg)<=40:
                    salary=int(msg)*200
                elif int(msg)>40:
                    salary=8000+ (int(msg)-40)*300
                conn.send(str(salary).encode(format))                    


    conn.close()

