with open("C:\Users\harsh\Downloads\pexels-yudi-ding-2155130552-34857105.jpg","rb") as source_file:
    with open("C:\Users\harsh\Downloads\bird.jpg","wb") as destination_file:
        chunk_count=1
        #read a 4096-byte chunk into memory
        while chunk := source_file.read(4096):
            destination_file.write(chunk)
            print(f"Chunk {chunk_count} (length: {len(chunk)}) copied successfully.")
            print(f"Byte Preview: {chunk[:50]}") #print first 50 bytes of the chunk
            print("-"*40)
            chunk_count += 1
print("\n file copied successfully as copy_image.jpg,total chunks copied:",chunk_count-1)
        