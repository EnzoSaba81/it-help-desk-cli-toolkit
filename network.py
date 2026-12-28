import platform
import socket

def get_os_name():

    """returns the name of the operating system"""
    return platform.system()


def get_hostname():
    """returns the hostname of the machine"""
    return socket.gethostname()

if __name__ == "__main__": 
    print(get_hostname())
    print(get_os_name())