import numpy as np, matplotlib.pyplot as plt
np.random.seed(0)

class TinyIntersection:
    def __init__(self, max_queue=10):
        self.max_q = max_queue
        self.reset()
    def reset(self):
        self.ns = 0; self.ew = 0; self.t = 0
        return (self.ns, self.ew)
    def step(self, action):
        self.ns = min(self.max_q, self.ns + np.random.binomial(1,0.6))
        self.ew = min(self.max_q, self.ew + np.random.binomial(1,0.6))
        if action==0 and self.ns>0: self.ns -= 1
        if action==1 and self.ew>0: self.ew -= 1
        self.t += 1
        reward = -(self.ns + self.ew)
        return (self.ns, self.ew), reward, self.t>=50

Q = np.zeros((11,11,2))
alpha,gamma,eps = 0.1,0.95,0.1
env = TinyIntersection()

def policy(ns,ew):
    return np.random.randint(2) if np.random.rand()<eps else np.argmax(Q[ns,ew])

rewards=[]
for ep in range(300):
    ns,ew = env.reset()
    total=0
    for _ in range(50):
        a = policy(ns,ew)
        (ns2,ew2), r, d = env.step(a)
        total += r
        Q[ns,ew,a] += alpha*(r + gamma*np.max(Q[ns2,ew2]) - Q[ns,ew,a])
        ns,ew = ns2,ew2
        if d: break
    rewards.append(total)

print(f"Training done. Avg reward (last 20): {np.mean(rewards[-20:]):.2f}")
plt.plot(rewards); plt.title('Episode rewards'); plt.xlabel('ep'); plt.ylabel('reward')
plt.savefig('training_rewards.png', dpi=120); print('Saved training_rewards.png')

# Evaluate greedy
env.reset(); ns,ew=0,0; queues=[]
for _ in range(100):
    a = np.argmax(Q[ns,ew])
    (ns,ew), r, d = env.step(a)
    queues.append(ns+ew)
print(f"Avg total queue (greedy): {np.mean(queues):.2f}")
