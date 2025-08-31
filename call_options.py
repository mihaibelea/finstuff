import numpy as np



def call_payoff(ST,K):
	return np.maximum(ST-K,0.0) 

def call_profit(ST,K,p):
	return call_payoff(ST,K) - p

K = float(input("Value for K strike price"))
p = float(input("Value for p premium price"))

s_max = 200
step=1

S = np.arange(0,s_max+step,step)

payoff = call_payoff(S, K)
profit = call_profit(S,K,p)

import matplotlib.pyplot as plt

'''
plt.plot(S, payoff, label="Payoff")
plt.axvline(K, label=f"Strike={K}")
plt.legend()
plt.show()
'''

#profit plot
plt.figure()
plt.plot(S, profit, label="Profit")
plt.axvline(K, linestyle="--", label=f"Strike={K}")
plt.axvline(K+p, linestyle=":", label=f"Breakeven={K-p}")
plt.legend()
#plt.show()

#seller point of view

def seller_profit(ST,K,p):
    return np.where(ST<=K,p,p-(ST-K))	
seller_profit = seller_profit(S,K,p)

#seller profit plot
plt.figure()
plt.plot(S,seller_profit, label="Profit")
plt.axvline(K, linestyle="--", label=f"Strike={K}")
plt.axvline(K+p, linestyle=":", label=f"Breakeven={K+p}")
plt.show()
