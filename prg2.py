s = input("Enter a string to check if it's a palindrome: ")

clean = ""

for ch in s:
    if ch.isalnum():
        clean += ch.lower()

if clean == clean[::-1]:
    print(True)
else:
    print(False)

#When a user enters a status message in a bio/status message feature for a social media web app, the backend must check whether the message is a palindrome after converting all letters to
# lowercase and removing all non-alphanumeric characters. If it is a palindrome, the UI shows a “Palindrome Badge” on the post. 