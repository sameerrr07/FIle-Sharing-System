import shutil
import ipaddress
import http.server
import socket
import socketserver
import webbrowser
import pyqrcode
from pyqrcode import QRCode
import png
import os
path=input()
PORT = 9898
os.environ['SYSTEMDRIVE']
start = os.path.join(os.path.join(os.environ['SYSTEMDRIVE']),path)
os.chdir(start)
Handler = http.server.SimpleHTTPRequestHandler
hostname = socket.gethostname()
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect(("8.8.8.8", 80))
IP = "http://" + s.getsockname()[0] + ":" + str(PORT)
link = IP
url = pyqrcode.create(link)
url.svg("myqr.svg",scale=10,background='white',title='FILE TRANSFER PROTOCOL')
basedir = os.path.dirname(os.path.abspath(__file__))
file1 = os.path.join(basedir,'index.html')
file2 = os.path.join(basedir,'bg1.jpg')
file3 = os.path.join(basedir,'style.css')
shutil.copy(file1,'file.html')
shutil.copy(file2,'bg1.jpg')
shutil.copy(file3,'style.css')
webbrowser.open('file.html')
with socketserver.TCPServer(("", PORT), Handler) as httpd:
	print("serving at port", PORT)
	print("Type this in your Browser", IP)
	print("or Use the QRCode")
	httpd.serve_forever()
