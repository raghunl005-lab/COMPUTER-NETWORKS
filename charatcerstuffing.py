data=input("ENTER THE DATA:")

flag='F'
esc='E'

stuffed_data=""

for ch in data:
    if ch==flag or ch ==esc:
     stuffed_data+=esc
     
    stuffed_data+=ch

frame=flag+stuffed_data+flag
print("ORIGINAL DATA:",data)
print("STUFFED DATA:",stuffed_data)
print("TRANSMITTED FRAME:",frame)