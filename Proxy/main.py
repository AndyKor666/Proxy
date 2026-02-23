from Service.service import Service
from Models.proxy import Proxy
from Controller.controller import ClientController
from View.view import ConsoleView


def main():
    real_service = Service()
    proxy = Proxy(real_service)
    view = ConsoleView()
    controller = ClientController(proxy, view)
    controller.run()


if __name__ == "__main__":
    main()