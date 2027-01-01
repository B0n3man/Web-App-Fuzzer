#Will be used to import all other functions and run the program.
#from extractor import extract_data
from Interceptor.Interceptor import send_post_requests

print("Welcome to the Web App Fuzzer!")


print("Enter the URL you want to fuzz:") #URL input by the user to fuzz
url = input()
send_post_requests(url) #function to send the requests to the url
pass

if __name__ == "__main__":
    pass