class BlankQueryResponseException(Exception):
    def __init__(self, property, item):
        super().__init__(f"{property} for {item} is not defined")