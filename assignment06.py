# Name: Kedi Xu
# Assignment 6


import urllib.request
import urllib.error

CHUNK_SIZE = 512
PRINT_LIMIT = 3000

url = input("Enter the URL of a web server text file resource: ")

try:
    response = urllib.request.urlopen(url)

    printed_characters = 0
    total_characters = 0

    print("\nDisplaying the first", PRINT_LIMIT, "characters:\n")

    while True:
        chunk = response.read(CHUNK_SIZE)

        if not chunk:
            break

        decoded_chunk = chunk.decode()

        total_characters += len(decoded_chunk)

        if printed_characters < PRINT_LIMIT:
            remaining_characters = PRINT_LIMIT - printed_characters

            printable_chunk = decoded_chunk[:remaining_characters]

            print(printable_chunk, end="")

            printed_characters += len(printable_chunk)

    response.close()

    print("\n\nTotal characters in the document:", total_characters)

except (urllib.error.URLError, ValueError) as error:
    print("Error: Unable to retrieve the URL.")
    print(error)



