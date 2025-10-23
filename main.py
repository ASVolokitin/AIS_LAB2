from request_parser import parse_request
from utils import start_text

print(start_text)
while True:
    parse_request(input("Enter command: "))
