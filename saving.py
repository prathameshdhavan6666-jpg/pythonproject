import matplotlib.pyplot as plt
fig, ax = plt.subplots(1,2, figsize = (10,5))

x = [1,2,3,4]
y = [10,25,30,45]

ax[0].plot(x,y, color = 'green')
ax[0].set_title('Line plot')

ax[1].bar(x,y, color = 'purple')
ax[1].set_title('Bar chart')

fig.suptitle('Comparision of Line and Bar Charts')

plt.savefig('line_plot.png',dpi = 300, bbox_inches='tight')
plt.tight_layout()
plt.show()