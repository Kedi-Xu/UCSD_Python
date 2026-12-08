
# KediXu
# Assignment 5: Message Frequency Count



file_name = input('Please enter the file name: ')

try:
    file_handle = open(file_name)

except:
    print('Cannot open file:', file_name)
    exit()

message_counts = dict()

for line in file_handle:

    if line.startswith('From '):

        words = line.split()

        if len(words) > 1:

            email_address = words[1]


            message_counts[email_address] = message_counts.get(email_address, 0) + 1


file_handle.close()

sorted_messages = list()

for email_address, count in message_counts.items():
    sorted_messages.append((count, email_address))

sorted_messages.sort(reverse = True)


if len(sorted_messages) > 0:

    highest_count, highest_email = sorted_messages[0]

    print \
        ('The person with the highest number of sent messages is',
        highest_email, 'with', highest_count, 'messages.
    ')

else:
    print('No messages were found.')
