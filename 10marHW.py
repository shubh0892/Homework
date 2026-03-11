marks=[98,92,79,85,90,95,88,92,79,85,90,95,88,92,79,85,90,95,88,92,79,85,90,95]
print("All marks:", marks)
even=[]
odd=[]
for m in marks:
    if m%2==0:
        even.append(m)
    else:
        odd.append(m)
print("Even marks:", even)
print("Odd marks:", odd)