name = input("enter your name : ")
print(f"Hello {name} , its 6779 AI chatbot model , ready to your help")

response = {
    "hello" : "how are you?" ,
    "i am fine" : "how can i help you ? " ,
    "i want to learn python " : "OOh thats great , i would like to prefer you saymya singhs playlist" ,
    "is it enough ? " : "i think it will be very helpful for you and then your practice will be ensure your perfectance .." ,
    "thank you 6779 model" : "its my pleasure !!!!!!!"
}
def getres(userinput):
    for eachchat in response :
        if userinput == eachchat :
            return response[eachchat]
    return "i keep learning , this message is not suitable for me "

while True :
    msg = input("enter your chat : ")
    msg = msg.lower() 
    if "bye" in msg :
        print("goodbye")
        break 
    else :
        reply = getres(msg)
        print(reply)


