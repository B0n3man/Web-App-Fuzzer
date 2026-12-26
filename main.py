#Will be used to import all other functions and run the program.
from extractor import extract_data
from recursor import send_get_requests
from Interceptor.Interceptor import send_post_requests

print("Welcome to the Web App Fuzzer!")

#===== TEMPORARY CODE =====
switch = input("Do you want to send GET requests or POST requests? ") #Asking the user what type of requests they want to send to the url
if switch.lower() == "get":
    print("Enter the URL you want to fuzz:") #URL input by the user to fuzz
    url = input()

    print("Enter the keyword you want to fuzz:") #Keyword in the url that will be replaced by the payloads from the file
    keyword = input()

    print("Enter the path to payload file:") #The path to payload file given by the user (temporary)
    path = input()

    def get_payload(): #function to get the individual payloads from the file and return them as a list
        payload = extract_data(path)
        return payload
    
    send_get_requests(url, keyword, get_payload()) #function to send the requests to the url
#===== TEMPORARY CODE =====

elif switch.lower() == "post":
    print("Enter the URL you want to fuzz:") #URL input by the user to fuzz
    url = input()
    send_post_requests(url) #function to send the requests to the url
    pass

if __name__ == "__main__":
    get_payload()