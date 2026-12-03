class Locker:
    def __init__(self, name, pin):
        self.name = str(name)
        self.__pin = int(pin)
        self.__closed = True
        self.__wrong = 0

    def get_wrong(self):
        return self.__wrong

    def is_closed(self):
        return self.__closed

    def __stuck(self):
        return self.__wrong >= 3

    def is_stuck(self):
        return self.__stuck()

    def close(self):
        if self.__stuck():
            print("Locker stuck.")
        elif self.__closed:
            print("Already closed.")
        else:
            self.__closed = True
            print("Closed.")

    def set_pin(self, pin):
        if self.__stuck() or self.__closed:
            print("Cannot change pin.")
        else:
            self.__pin = int(pin)
            print("Pin changed.")

    def open(self, pin):
        if self.__stuck():
            print("Locker stuck.")
        elif not self.__closed:
            print("Already open.")
        elif int(pin) != self.__pin:
            self.__wrong += 1
            print("Wrong pin.")
            if self.__stuck():
                print("Locker stuck.")
        else:
            self.__closed = False
            self.__wrong = 0
            print("Open.")

    def __str__(self):
        if self.__stuck():
            status = "stuck"
        elif self.__closed:
            status = "closed"
        else:
            status = "open"

        return f"Locker {self.name}: {status}"
