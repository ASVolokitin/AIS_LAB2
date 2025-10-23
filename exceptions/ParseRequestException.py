class ParseRequestException(Exception):
    def __init__(self, comment=None):
        super().__init__(f"Sorry, the command cound not be parsed" + ", " + comment if comment else "")
        
    @classmethod
    def add_comment(cls, comment: str):
        return cls(comment)