a=str(input("enter text to write  to the file:",))
file1=open('output.txt','w')
writefile=file1.write(a)
# print(writefile)
print("data succesfully written to output.txt.",)
file1.close()

b=str(input("additional text to append:",))
file1=open('output.txt','a')
appendfile=file1.write('\n'+b)
# print(appendfile)
print("data succesfully appended.",)
file1.close()

file1=open('output.txt','r')
readfile=file1.read()
print("final content of output.txt:")
print(readfile)
file1.close()


