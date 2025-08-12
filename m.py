dict={'iig':2, 'th':2 , 'fir':2, 'op':7}

k=2

r=0
for keys in dict:
    if dict[keys]==k:
        r= r + 1

print(r)