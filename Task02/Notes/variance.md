variance measures how far data values are spread out from their mean (Average)

two types
1.Low Varience
2.Hign Variance

how calculate the variance

step1->calculate the mean
step2->substract the mean from each value
step3->square each value
step4->add all squared diffrence
step5->divided by the number of values

why do we square the deviation?

consider this deviation

-20,-10,0,+10,+20

if add them is answer is 0

square of each value is 

400,100,0,100,400

now we can measure the magnitude of the diffrence with out negative values cancelling positive values

this is the purpose we squared the deviation





marks = [10, 20, 30, 40, 50]


mean = sum(marks) / len(marks)


total = 0


for mark in marks:
    deviation = mark - mean
    total += deviation ** 2


variance = total / len(marks)

print("Mean:", mean)
print("Variance:", variance)


