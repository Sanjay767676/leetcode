s = input("Enter a string: ")

for i in range(len(s)):
    if s.count(s[i]) == 1:
        print(i)
        break
else:
    print(-1)


#You are developing a user registration module for a social platform.
#When a new user signs up, they enter a username. The system must automatically generate a profile avatar badge using a character from the username. To do this, the backend should find the first non-repeating character in the username string s and return its index. This character will be used as the user’s avatar badge in the UI. If no such character exists, return -1 and display a default avatar. 
