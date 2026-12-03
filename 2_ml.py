from scipy import stats
x = [1,2,3,4,5,6,7,8,9,10]
y = [2,4,6,8,10,12,14,16,18,20]
a,b,c,d,e = stats.linregress(x,y)
print(a*30+b)