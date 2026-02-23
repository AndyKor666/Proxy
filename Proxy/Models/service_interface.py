from abc import ABC, abstractmethod

class ServiceInterface(ABC):

    @abstractmethod
    def operation(self):
        pass