from abc import ABC, abstractmethod

class Remote(ABC):
    @abstractmethod
    def press_button(self):
        pass

class TVRemote(Remote):
    def press_button(self):
        print("TV turns on")

r = TVRemote()
r.press_button()