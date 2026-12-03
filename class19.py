#decoratores - also a function which modifies(adding) the behaviour of another function whth out changing basic functionality 
#wrapper - one userdefine function tht has multiple operations  

#conceptually
# original function
# decorator
# modified/enhanced function

#uppercase change
def casechange(function): #function passes as argument casechange is decorator
    def innerfun():
        return function().upper()
    return innerfun
@casechange
def message():
    return "Namah Shivaya"
print(message())

# #text processing
# method              description
# read()              Reads the entire content of the file and returns it as a string.memory usage can be high for large files.
# read(size)         Reads the specified number of bytes from the file and returns it as a string.bounded by the size parameter. If the size parameter is not specified, it reads the entire content of the file.
# readline()         Reads a single line from the file and returns it as a string.usaually low
# readlines()        Reads all the lines from the file and returns them as a list of strings
# #above time consuming methods are used when we want to read the entire content of the file at once. If the file is large, it may consume a lot of memory and take a long time to read. In such cases, it is better to read the file in smaller chunks using a loop or by specifying a size parameter in the read() method.
# iterating over a file object using a for loop is a more memory-efficient way to read a file line by line. It reads one line at a time and processes it, which is useful for large files. The for loop automatically handles the end of the file and closes the file when done.


#chunks =reading large file in chunks,prevent overloading memory usage,read a file in smaller chunks instead of reading the entire content at once. This is especially useful for large files that may not fit into memory. By reading the file in smaller chunks, we can process the data incrementally without consuming excessive memory.
import resource
from xml.etree.ElementInclude import include


with open("large_file.txt", "r") as file:
    chunk_size = 10  #or we can use as to  Read 1 KB at a time
    while True:
        chunk = file.read(chunk_size)  # Read a chunk of data from the file
        if not chunk:  # If the chunk is empty, we have reached the end of the file
            break
        # Process the chunk (e.g., print it, analyze it, etc.)
        print(chunk)
with open("large_file.txt", "r") as file:
    counter = 0
    for line in file:  # Iterate over the file object to read line by line
        counter += 1
        # Process the line (e.g., print it, analyze it, etc.)
        print(f"Line {counter}: {line.strip()}")  # Use strip() to remove any leading/trailing whitespace

#create a record in a file with id : content
with open("records.txt", "w") as file:
    records = {
        1: "Record 1 content",
        2: "Record 2 content",
        3: "Record 3 content"
    }
    for record_id, content in records.items():
        file.write(f"{record_id}: {content}\n")  # Write each record to the file
#search the record in the file with id
def search_record(record_id):
    with open("records.txt", "r") as file:
        for line in file:  # Iterate over the file object to read line by line
            current_id, content = line.strip().split(": ", 1)  # Split the line into ID and content
            if int(current_id) == record_id:  # Check if the current ID matches the search ID
                return content  # Return the content if found
    return None  # Return None if the record is not found


#character encoding and decoding
# text character encoding is the process of converting characters into a specific format that can be stored or transmitted, while decoding is the reverse process of converting the encoded data back into its original character representation. In Python, we can use the `encode()` method to encode a string into bytes using a specified encoding (e.g., UTF-8, ASCII), and the `decode()` method to convert bytes back into a string.
# text to bytes using UTF-8 encoding
text = "Hello, World!"
bytes_data = text.encode("utf-8")

# bytes to text using UTF-8 decoding
decoded_text = bytes_data.decode("utf-8")
# common encodings include UTF-8, ASCII, and UTF-16. UTF-8 is widely used as it can represent a wide range of characters from different languages, while ASCII is limited to basic English characters. When working with text files or network communication, it's important to ensure that the encoding and decoding processes are consistent to avoid data corruption or loss of information.
#UTF-32 ,Latin ISO-8859-1 ,UTF-8,UTF -16 different encoding schemes that represent characters in different ways. UTF-32 uses 4 bytes for each character, while UTF-16 uses 2 bytes for most characters and 4 bytes for some characters. Latin encoding is a single-byte encoding that can represent a limited set of characters, while UTF-8 is a variable-length encoding that can represent a wide range of characters using 1 to 4 bytes. The choice of encoding scheme depends on the specific requirements of the application and the character set being used.
with open("encoded_file.txt", "w", encoding="utf-8") as file:
    file.write("Hello, World!")  # Write text to the file using UTF-8 encoding
    file.write("Multilingual text: 你好, Привет") 
    file.write("Kannada text: ನಮಸ್ಕಾರ")  # Write multilingual text to the file
with open("encoded_file.txt", "r", encoding="utf-8") as file:
    content = file.read()  # Read the content of the file using UTF-8 decoding
    print(content)  # Print the content of the file
text="hello in kannada: ನಮಸ್ಕಾರ"
with open("encoded_file.txt", "a", encoding="utf-8") as file:#default encoding is UTF-8 in python 3, so we can omit the encoding parameter if we want to use UTF-8 encoding. But it is a good practice to specify the encoding explicitly to avoid any potential issues with different default encodings on different systems.
    file.write(text)  # Append text to the file using UTF-8 encoding



try:
    with open("encoded_file.txt", "a", encoding="ascii") as file:#error text cannot ascii it can be utf 8 or higher format to force the error we can use ascii encoding to write the text in the file. It will raise UnicodeEncodeError because the text contains characters that cannot be represented in ASCII encoding.
        file.write(text)  # Attempt to append text to the file using ASCII encoding
except UnicodeEncodeError as e:
        print(f"Encoding error: {e}")  # Handle the encoding error if it occurs



#encoding and decoding are important concepts in text processing, especially when dealing with multilingual text or different character sets. It is crucial to choose the appropriate encoding scheme based on the requirements of the application and the character set being used. UTF-8 is a widely used encoding scheme that can represent a wide range of characters from different languages, while ASCII is limited to basic English characters. When working with text files or network communication, it is important to ensure that the encoding and decoding processes are consistent to avoid data corruption or loss of information.
# encode=string to bytes using UTF-8 encoding
# decode=bytes to string using UTF-8 decoding
text="hello in kannada: ನಮಸ್ಕಾರ"
encoded_text = text.encode("utf-8")  # Encode the text to bytes using UTF-8 encoding
decoded_text = encoded_text.decode("utf-8")  # Decode the bytes back to text
print(f"Encoded text: {encoded_text}")  # Print the encoded bytes
print(f"Decoded text: {decoded_text}")  # Print the decoded text


#file buffering
# temporary storage area in memory that holds data before it is written to or read from a file. Buffering can improve performance by reducing the number of I/O operations and allowing for more efficient data transfer. In Python, file buffering can be controlled using the `buffering` parameter when opening a file. The `buffering` parameter can take the following values:
#buffering - `0`: No buffering. Data is written or read directly to/from the file.
# - `1`: Line buffering. Data is buffered until a newline character is encountered, at which point it is written to the file.
# - `>1`: Full buffering. Data is buffered until the specified number of bytes is reached, at which point it is written to the file.
# - `-1`: Default buffering. The system decides the buffering strategy based on the file type and other factors. This is the default behavior if the `buffering` parameter is not specified.


#from temporary memory it is written to the file in larger chunks, which can improve performance by reducing the number of I/O operations. However, it can also lead to data loss if the program crashes before the buffer is flushed to the file. Therefore, it is important to choose the appropriate buffering strategy based on the specific requirements of the application and the characteristics of the data being processed. The flush() method can be called to flush the buffer and write any remaining data to the file. This can be useful in situations where you want to ensure that all data is written to the file before closing it or before performing other operations that may depend on the data being written.


# buffering = 1  # Line buffering enable line buffering, data is buffered until a newline character is encountered, at which point it is written to the file.
# buffering = 0  # No buffering, data is written directly to the file without any buffering.
# buffering = -1  # Default buffering, the system decides the buffering strategy based on the file type and other factors.
# buffering=10  # Full buffering, data is buffered until the specified number of bytes is reached, at which point it is written to the file.
with open ("buffered_file.txt", "w",encoding="utf-8", buffering=10) as file:  # Open the file with full buffering
    for i in range(5):
        file.write(f"Line {i+1}: This is a line of text.\n")  # Write lines to the file
        file.flush()  # Flush the buffer to write any remaining data to the file
#flush=release the temp buffer space and write the data to the file. It can be useful in situations where you want to ensure that all data is written to the file before closing it or before performing other operations that may depend on the data being written.

# resource management is the process of acquiring and releasing resources in a controlled manner to ensure that they are used efficiently and safely. In Python, resource management can be achieved using context managers, which provide a convenient way to manage resources such as files, network connections, and database connections. Context managers use the `with` statement to automatically acquire and release resources, ensuring that they are properly cleaned up after use, even if an error occurs. This helps to prevent resource leaks and other issues that can arise from improper resource management.
# resource management =with open()

#fastest processing device =registerc

#decorators function takes another function as input which add or modifyies certain behaviour of existing  function  and returns a new function
#wrapper class nested function 
def changecase(function):
    def innerfunc():
        return function().upper
    return innerfunc
@changecase
def message():
    return "Namah Shivaya"

print(message())

def greet():
    return "hello"
message=greet
print(message())


#closure
def make_mul(factor):
    def mul(number):
        return factor*number
    return mul
doub=make_mul(2)
print(doub(5))

def outer(name):
    def inner():
        print(name)
    inner()
