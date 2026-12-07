"""Start the app, on a free address.

Double-click 3-START-APP.bat to run this. It looks at the address the app
normally uses (http://127.0.0.1:8765), and:

  * if it is free, starts the app there, as normal;
  * if something is already using it - almost always the app itself, started
    a second time - it says so and starts this copy on the next free address
    instead, so you never end up with two copies quietly fighting over one
    address and no way to tell which one you are looking at.

Then it hands over to the app's own server, which prints the address and
opens your browser.
"""

import os
import socket
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(HERE, "offinder-web")
FIRST_PORT = 8765


def free(port):
    sock = socket.socket()
    try:
        # Windows lets two servers share a port unless this is off, which is
        # exactly the confusion we are trying to avoid, so ask for exclusive
        # use where the platform offers it.
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        sock.bind(("127.0.0.1", port))
        return True
    except OSError:
        return False
    finally:
        sock.close()


def main():
    server = os.path.join(WEB, "server.py")
    if not os.path.isfile(server):
        print("Could not find the app in %s." % WEB)
        print("Run this from inside the folder you cloned from GitHub.")
        return 1

    port = FIRST_PORT
    if not free(port):
        print("Something is already using http://127.0.0.1:%d - most likely"
              % FIRST_PORT)
        print("the app itself, in another window.")
        print("")
        print("  * If you only want one copy: close this window and look at")
        print("    http://127.0.0.1:%d in your browser." % FIRST_PORT)
        print("  * Otherwise this copy will start on its own address in a")
        print("    moment; watch for the address printed below.")
        print("")
        for candidate in range(FIRST_PORT + 1, FIRST_PORT + 20):
            if free(candidate):
                port = candidate
                break
        else:
            print("No free address could be found. Close the other copies of")
            print("the app and try again.")
            return 1

    os.environ["PORT"] = str(port)
    os.chdir(WEB)
    sys.path.insert(0, WEB)
    with open(server) as fh:
        code = fh.read()
    g = {"__name__": "__main__", "__file__": server}
    exec(compile(code, server, "exec"), g)
    return 0


if __name__ == "__main__":
    sys.exit(main())
