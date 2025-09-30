import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton
from http.server import HTTPServer, SimpleHTTPRequestHandler
from threading import Thread

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Web Server Example")
        
        # Create a push button
        self.button = QPushButton("Start Web Server", self)
        self.button.clicked.connect(self.start_web_server)
        self.setCentralWidget(self.button)
    
    def start_web_server(self):
        # Start the web server in a separate thread
        server_thread = Thread(target=self.run_web_server)
        server_thread.start()
    
    def run_web_server(self):
        # Define the request handler for the web server
        class RequestHandler(SimpleHTTPRequestHandler):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, directory='.', **kwargs)
        
        # Create the web server
        server_address = ('localhost', 8000)
        httpd = HTTPServer(server_address, RequestHandler)
        print("Web server started at http://{}:{}".format(*server_address))
        
        # Start serving requests
        httpd.serve_forever()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
