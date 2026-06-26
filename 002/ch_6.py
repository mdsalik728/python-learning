t="salik"
print(t[2:3])
print(t[2:])
print(t[1::-1])
text="chae`"
encoded=text.encode("utf-8")
decoded=encoded.decode("utf-8") #encoding and decoding are used to convert text to bytes and vice versa. This is important for storing and transmitting data, as bytes are the basic unit of data in computers. The encode() method converts a string into bytes, while the decode() method converts bytes back into a string. In this example, we encode the string "chae`" into bytes using UTF-8 encoding, and then decode it back to the original string.
print(decoded)