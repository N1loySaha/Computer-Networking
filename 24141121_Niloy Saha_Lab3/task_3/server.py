import socket
import threading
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
def handle_clients(conn,addr):   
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
                vowels='AEIOUaeiou'
                count=0
                for i in msg:
                    if i in vowels:
                        count+=1
                if count==0:
                    conn.send('not enough vowels.'.encode(format))
                elif count<=2:
                    conn.send('enough vowels I guess'.encode(format))
                else:
                    conn.send('Too many vowels.'.encode(format))                    


    conn.close()


while True:
    conn,addr=server.accept()
    thread=threading.Thread(target=handle_clients,args=(conn,addr))
    thread.start()

