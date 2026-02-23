class ClientController:

    def __init__(self, service, view):
        self.service = service
        self.view = view

    def run(self):
        result = self.service.operation()
        self.view.show_result(result)