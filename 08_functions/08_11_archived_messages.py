# messages 
# robert pride 
# difficulty 6/10 - had to think about it for a bit



def show_messages(messages):
	for message in messages:
		print(message)


def send_messages(messages, sent_messages):
	while messages:
		message = messages.pop(0)
		print(message)
		sent_messages.append(message)


text_messages = [
	"Hello!",
    "How are you?",
    "See you soon!",
]

show_messages(text_messages)

sent_messages = []
send_messages(text_messages[:], sent_messages)
print(text_messages)
print(sent_messages)



