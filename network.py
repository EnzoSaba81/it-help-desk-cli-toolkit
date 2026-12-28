import platform
import socket

def get_os_name():

    """returns the name of the operating system"""
    return platform.system()


def get_hostname():
    """returns the hostname of the machine"""
    return socket.gethostname()

def get_local_ip():
    """returns the local ip address of the machine"""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip = s.getsockname()[0]
    s.close()
    return ip
    



if __name__ == "__main__": 
    print(get_hostname())
    print(get_os_name())
    print(get_local_ip())

   