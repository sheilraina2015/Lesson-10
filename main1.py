string = input('enter your own sentence,word,or paragraph     ')
 
string2 = ('')

for i in string:
    string2 = i + string2
print('the thing that you sent me: ',string)
print('abracadabra, and reverse!')
print(string2)