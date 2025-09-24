# Base class
class Bible:
    def __init__(self, name, language):
        self.name = name
        self.language = language

    def read(self):
        print("I am reading a Bible")

    # Change language
    def set_language(self, new_language):
        print(f"Switching {self.name} from {self.language} to {new_language}...")
        self.language = new_language
        print(f"Language updated! {self.name} is now in {self.language}.")


# Child classes
class KingJamesVersion(Bible):
    def __init__(self, language="English"):
        super().__init__("King James Version", language)

    def read(self):
        super().read()
        print(f"This is the {self.name}, Language: {self.language}")


class NewInternationalVersion(Bible):
    def __init__(self, language="English"):
        super().__init__("New International Version", language)

    def read(self):
        super().read()
        print(f"This is the {self.name}, Language: {self.language}")


class GoodNewsVersion(Bible):
    def __init__(self, language="Kiswahili"):
        super().__init__("Good News Version", language)

    def read(self):
        super().read()
        print(f"This is the {self.name}, Language: {self.language}")

        
