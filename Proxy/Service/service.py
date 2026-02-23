from Models.service_interface import ServiceInterface

class Service(ServiceInterface):

    def operation(self):
        return "Service: Handling request . . ."