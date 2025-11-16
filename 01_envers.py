import socket
import traceback


def reverse(str):
    return str[::-1]


def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(('127.0.0.1', 4000))
    try:
        while True:
            data = sock.recv(1024)
            lines = [line.strip() for line in data.decode().split('\n') if line.strip()]
            if lines:
                print(f"Received {lines}")
            for line in lines:
                if line.startswith('Congratulations!! Here is your'):
                    break
                if line.startswith('>>> '):
                    line = line.lstrip('>>> ').strip()
                    reverse_line = reverse(line) + '\n'
                    sock.sendall(reverse_line.encode())
    except Exception:
        traceback.print_exc()
    sock.close()




if __name__ == "__main__":
    main()