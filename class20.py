#binary file processing manipulation raw bytes exactly as they sit on disk 
# types of files=text file and binary file
#binary file= any file that is not a text file .jpg, .png, .mp3, .mp4, .pdf, .docx, .xlsx, .exe, .bin
#text file= any file that contains only text data .txt, .csv, .json, .xml, .html, .py, .java, .c, .cpp
#text=modes r,w,a,r+,w+,a+,returns characters interpreted as text,read operation returns string data,write operation expects string data,accepts encoding parameter to specify character encoding,default encoding is platform dependent,example .txt files
#binary=modes rb,wb,ab,rb+,wb+,ab+,return bytes interpreted as binary data,read operation returns bytes data,write operation expects bytes data,accepts encoding parameter to specify character encoding,default encoding is platform dependent,example images,audio,video files
#write and read binary file
from numpy import byte


from numpy import byte


data=bytes([65,66,67,68,69]) #bytes object representing the binary data to be written to the file
with open("binaryfile.bin","wb") as f:
    f.write(data)
print("Binary file written successfully.")

with open("binaryfile.bin","rb") as f:
    read_data=f.read()
print("Binary file read successfully.")
print("Data read from file:", read_data)

#reading binary data in chunks
with open("binaryfile.bin","rb") as f:
    chunk_size=2 #number of bytes to read at a time
    while True:
        chunk=f.read(chunk_size)
        if not chunk:
            break
        print("Chunk read from file:", chunk)

#breaking into chunks and copying binary file not line by line processing
#copying as image file completely in bianry file
#check bytes of image.jpg file 
#Total_bytes_of_image_file=25,46,029 bytes
len_chunk=2546029/4096 
print("Total chunks to be copied:",len_chunk)
with open("image.jpg","rb") as source_file:
    with open("copy_image.jpg","wb") as dest_file:
        chunk_count=1
        while chunk:=source_file.read(): #read 4096 bytes at a time
            dest_file.write(chunk)
            print(f"Chunk {chunk_count} (length: {len(chunk)}) copied successfully.")
            print(f"Byte Preview: {chunk[:50]}") #print first 50 bytes of the chunk
            print("-"*40)
            chunk_count += 1
print("\n file copied successfully as copy_image.jpg,total chunks copied:",chunk_count-1)



#byte Streaming,serailization,deserialization,marshalling,unmarshalling,picle module