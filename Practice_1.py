#print('Hello world!') # Hello world!

#print('Footballers: ' + 'Ronaldo', 'Messi', 'Hazard', 'Kante', 'Okocha', sep=', ')

"""print('Footballers:', end=' ')
print('Ronaldo', end=', ')
print('Messi', end=', ')
print('Hazard', end=', ')
print('Kante', end=', ')
print('Okocha', end='.')"""

"""with open('output.txt', 'w') as f:
   print('Hello world!', file=f)"""

import time

print('Processing...', end=' ', flush=True)
time.sleep(2)
print('Done!')
