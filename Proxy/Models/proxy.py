from Models.service_interface import ServiceInterface

class Proxy(ServiceInterface):

    def __init__(self, realService):
        self.realService = realService

    def checkAccess(self):
        print("--------------------")
        print("Proxy: Checking access . . .")
        return True

    def operation(self):
        if self.checkAccess():
            result = self.realService.operation()
            self.logAccess()
            return result
        print("--------------------")
        return "Access denied :("

    def logAccess(self):
        print("--------------------")
        print("Proxy: Logging the time of request . . .")
        print("--------------------")