try:
    file=open('sample.txt.','r')
    readfile=file.read()
    print(readfile)
    file.close()
except FileNotFoundError:
       print("error:the file 'sample.txt' was not found.")




